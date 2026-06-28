/**
 * Monitor Extension
 *
 * Registers a `monitor` tool the LLM can call to spawn a long-lived script
 * (e.g. `python3 watch_bugs.py`) whose stdout lines are injected back into
 * the conversation as new user turns. Also auto-starts the configured
 * AUTO_START command on a fresh session startup.
 *
 *   monitor command  -> monitor/command="python3 watch_bugs.py"
 *
 * Architecture:
 *   - Monitor("python3 watch_bugs.py")
 *       The tool / session_start hook spawns the subprocess with a stdout pipe.
 *   - Background reader
 *       A non-blocking readline loop watches stdout. It yields between events,
 *       so pi stays idle and can run other tool calls.
 *   - Inject as a new conversation turn
 *       Each line is delivered via pi.sendUserMessage(..., { deliverAs: "followUp" }).
 *       When idle this triggers a turn immediately; when the agent is mid-run
 *       it is queued until the current turn's tool calls finish.
 *   - Crash recovery
 *       If the child exits on its own (crash / non-zero exit / OOM-kill), the
 *       extension restarts it with exponential backoff. Crash count is reset
 *       on the first genuine line event proving the new process is producing
 *       output. After MAX_CRASHES consecutive crashes, the watcher is marked
 *       down permanently and the agent is notified.
 *   - Cleanup
 *       The child is killed on session_shutdown (distinguished from a crash
 *       via stoppedIntentionally) and when the tool's abort signal fires
 *       (re-invocation / Esc).
 */

import { spawn, type ChildProcessWithoutNullStreams } from "node:child_process";
import * as readline from "node:readline";
import { Type } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

// Auto-start this command on a fresh session startup.
// Set to "" to disable auto-start and rely on the `monitor` tool instead.
const AUTO_START = "python3 watch_bugs.py";

// Crash recovery ceiling. After this many consecutive crashes without any
// successful stdout line, we give up and notify the agent.
const MAX_CRASHES = 5;

// Max backoff delay between restart attempts (ms).
const MAX_BACKOFF_MS = 30_000;

// Tag prepended to injected messages so the agent/browser can attribute them.
const tagFor = (command: string) => `[monitor: ${command}]`;

export default function (pi: ExtensionAPI) {
	// Holds the currently supervised process for this session.
	let child: ChildProcessWithoutNullStreams | undefined;

	// The readline interface bound to the current child's stdout. Kept so we
	// can close it before re-spawning (avoids leaking listeners on old stdouts).
	let rl: readline.Interface | undefined;

	// True when we killed the child ourselves (clean shutdown / re-spawn).
	// False after a fresh spawn so an `exit` event with this false is a crash.
	let stoppedIntentionally = true;

	// Consecutive crash count since the last successful stdout line. Reset to 0
	// the first time `rl.line` fires after a spawn.
	let crashCount = 0;

	// Whether the auto-start default is the live target. Used so the
	// crash-restart path knows which command to bring back up.
	let currentCommand: string | undefined;

	// Whether we've permanently given up restarting this command.
	let permanentFailure = false;

	const backoffFor = (n: number) => Math.min(2 ** n * 1000, MAX_BACKOFF_MS);

	const closeReader = () => {
		if (rl) {
			rl.removeAllListeners();
			rl.close();
			rl = undefined;
		}
	};

	const killChild = () => {
		if (child) {
			child.removeAllListeners();
			child.kill("SIGTERM");
			child = undefined;
		}
	};

	// Notify the agent (idle → immediate turn, mid-run → queued follow-up).
	const notify = (text: string) => {
		pi.sendUserMessage(text, pi.isIdle?.() ? {} : { deliverAs: "followUp" });
	};

	if (!pi.isIdle) {
		console.warn("[monitor] pi.isIdle unavailable — notify() will always use followUp delivery");
	}

	// Shared spawn path used by manual `monitor` calls, auto-start, and the
	// crash-restart handler. Starts `command`, wires readline, and registers
	// the exit handler that drives crash recovery.
	const startWatcher = (command: string, signal?: AbortSignal) => {
		// Tear down any prior child + reader first (clean slate).
		closeReader();
		killChild();

		// A fresh spawn: an exit before any line output is a crash, not a shutdown.
		stoppedIntentionally = false;
		currentCommand = command;
		permanentFailure = false;

		child = spawn(command, { shell: true });

		// Drain stderr so a large traceback can't fill the pipe and block the child.
		// Notify the agent on the first chunk so tracebacks aren't invisible.
		let stderrNotified = false;
		child.stderr?.on("data", (chunk: Buffer) => {
			if (!stderrNotified) {
				stderrNotified = true;
				notify(`${tagFor(command)} stderr: ${chunk.toString().trim().slice(0, 300)}`);
			}
		});

		rl = readline.createInterface({ input: child.stdout });

		// First genuine line after a (re)spawn proves the process is healthy.
		let healthConfirmed = false;
		rl.on("line", (line: string) => {
			if (!healthConfirmed) {
				healthConfirmed = true;
				crashCount = 0; // reset on proof of life
			}
			const text = line.trim();
			if (!text) return;
			// Inject as a genuine user turn. followUp keeps ordering sane if the
			// agent is mid-fix when a new bug report arrives; when idle the bare
			// call triggers a turn immediately.
			notify(`${tagFor(command)}\n${text}`);
		});

		child.on("error", (err) => {
			// Failed to start at all — treat like a crash so backoff kicks in.
			notify(`${tagFor(command)} failed to start: ${err.message}`);
		});

		// Crash recovery: if the child exits and we did NOT kill it, restart
		// with exponential backoff unless we've exhausted MAX_CRASHES.
		child.on("exit", (_code, _signal) => {
			closeReader(); // old stdout is dead; free its listeners

			if (stoppedIntentionally) return; // clean shutdown / re-spawn
			if (permanentFailure) return; // already gave up

			const attempt = crashCount + 1;
			if (attempt > MAX_CRASHES) {
				permanentFailure = true;
				notify(
					`${tagFor(command)} watcher is DOWN permanently after ${MAX_CRASHES} consecutive ` +
						`crashes. Restart with the \`monitor\` tool once the underlying issue is resolved.`,
				);
				return;
			}

			const delay = backoffFor(crashCount);
			crashCount = attempt;
			notify(
				`${tagFor(command)} exited unexpectedly; restart #${attempt} in ${delay} ms ` +
					`(crashes=${crashCount}/${MAX_CRASHES}).`,
			);
			const timer = setTimeout(() => {
				// Guard against a restart firing after the session was shut down.
				if (stoppedIntentionally) return;
				startWatcher(command, signal);
			}, delay);

			// If the session/tool aborts, don't leave the timer dangling.
			signal?.addEventListener(
				"abort",
				() => {
					clearTimeout(timer);
				},
				{ once: true },
			);
		});

		// Stop the watcher if the owning abort signal fires (tool re-invocation / Esc).
		// Must set stoppedIntentionally before killing so the exit handler doesn't
		// mistake the kill for a crash and trigger restart.
		signal?.addEventListener("abort", () => {
			stoppedIntentionally = true;
			closeReader();
			killChild();
		}, { once: true });

		return child;
	};

	pi.registerTool({
		name: "monitor",
		label: "Monitor",
		description:
			"Spawn a long-lived script and inject each stdout line as a new conversation turn. " +
			"Use for event sources like bug watchers, log tailers, or CI pollers. " +
			"The process stays alive until the session ends or you call monitor again. " +
			"If the watched script exits on its own, it is restarted with exponential backoff " +
			"(up to 5 consecutive crashes before giving up).",
		promptSnippet: "Supervise a long-running script, surfacing stdout lines as turns",
		promptGuidelines: [
			"Use monitor when the user wants the agent to react to a stream of external events (e.g. watch_bugs.py).",
			"monitor returns immediately; subsequent stdout lines arrive as injected user messages.",
			"If a watched process crashes, it auto-restarts with backoff; after 5 crashes it is marked down and you should surface the failure to the user.",
		],
		parameters: Type.Object({
			command: Type.String({
				description: "Shell command to run, e.g. `python3 watch_bugs.py`",
			}),
		}),
		async execute(_toolCallId, params, signal, _onUpdate, _ctx) {
			// A manual `monitor` call re-arms a (possibly failed) target.
			const c = startWatcher(params.command, signal);
			return {
				content: [
					{
						type: "text",
						text: `Process started, watching… (${params.command})`,
					},
				],
				details: { command: params.command, pid: c.pid },
			};
		},
	});

	// Auto-start on a fresh launch. We deliberately skip "resume" / "fork" /
	// "reload" so we don't spawn duplicate watchers behind the user's back;
	// those flows run session_shutdown first (which kills any prior child),
	// so re-arming explicitly via the `monitor` tool is the user's call.
	pi.on("session_start", async (event, ctx) => {
		if (event.reason !== "startup") return;
		if (!AUTO_START) return;
		startWatcher(AUTO_START);
		if (ctx.hasUI) {
			ctx.ui.notify(`Auto-started monitor: ${AUTO_START}`, "info");
		}
	});

	// Process stays alive across turns; tear it down when the session ends.
	// Setting stoppedIntentionally first distinguishes a clean kill from a
	// crash so the child `exit` handler won't try to restart mid-shutdown.
	pi.on("session_shutdown", async () => {
		stoppedIntentionally = true;
		closeReader();
		killChild();
	});
}
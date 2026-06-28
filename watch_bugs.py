#!/usr/bin/env python3
"""
Watches bug_queue.jsonl and error_queue.jsonl and prints new events as they arrive.

Claude Code: each printed line fires a Monitor notification.
OpenCode / any terminal: fires notify-send desktop notifications.

Usage:
  python3 watch_bugs.py          # tail mode (default)
  python3 watch_bugs.py --dump   # print all events and exit (for /bugs slash command)
"""
import json
import os
import subprocess
import sys
import time

QUEUE_DIR   = os.path.dirname(os.path.abspath(__file__))
BUG_QUEUE   = os.path.join(QUEUE_DIR, "bug_queue.jsonl")
ERROR_QUEUE = os.path.join(QUEUE_DIR, "error_queue.jsonl")


def _notify(title: str, body: str) -> None:
    try:
        subprocess.run(
            ["notify-send", "--icon=dialog-warning", "--urgency=critical", title, body],
            timeout=3, capture_output=True,
        )
    except Exception:
        pass


def _format_bug(data: dict) -> tuple[str, str, str]:
    """Returns (stdout_line, notify_title, notify_body)."""
    note = data.get("user_note") or ""
    stdout = f"NEW BUG REPORT: {json.dumps(data)}"
    title  = f"Math Tool — Bug ({data.get('topic_id','?')} {data.get('difficulty','?')})"
    body   = (
        f"{data.get('problem_type','?')} · "
        f"answer: {data.get('user_answer','?')} → correct: {data.get('correct_answer','?')}"
        + (f"\n{note}" if note else "")
    )
    return stdout, title, body


def _format_error(data: dict) -> tuple[str, str, str]:
    kind   = data.get("type", "error")
    stdout = f"NEW API ERROR: {json.dumps(data)}"
    title  = f"Math Tool — API Error ({kind})"
    body   = (
        f"{data.get('method','')} {data.get('path','?')} "
        f"→ {data.get('status_code','')} {data.get('detail','')}"
    ).strip()
    return stdout, title, body


def _file_pos(path: str) -> int:
    return os.path.getsize(path) if os.path.exists(path) else 0


def _read_new_lines(path: str, pos: int) -> tuple[list[str], int]:
    if not os.path.exists(path):
        return [], pos
    size = os.path.getsize(path)
    if size <= pos:
        return [], pos
    lines = []
    with open(path) as f:
        f.seek(pos)
        for line in f:
            line = line.strip()
            if line:
                lines.append(line)
    return lines, size


def dump_pending() -> None:
    """Print all events from both queues without tailing (for OpenCode /bugs command)."""
    for path, kind in [(BUG_QUEUE, "bug"), (ERROR_QUEUE, "error")]:
        if not os.path.exists(path):
            continue
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if kind == "bug":
                    stdout, _, _ = _format_bug(data)
                else:
                    stdout, _, _ = _format_error(data)
                print(stdout)


def tail() -> None:
    positions = {BUG_QUEUE: _file_pos(BUG_QUEUE), ERROR_QUEUE: _file_pos(ERROR_QUEUE)}
    print(f"[watcher] bug queue  → {BUG_QUEUE} (byte {positions[BUG_QUEUE]})", flush=True)
    print(f"[watcher] error queue → {ERROR_QUEUE} (byte {positions[ERROR_QUEUE]})", flush=True)

    while True:
        time.sleep(2)
        for path, kind in [(BUG_QUEUE, "bug"), (ERROR_QUEUE, "error")]:
            lines, new_pos = _read_new_lines(path, positions[path])
            for raw in lines:
                try:
                    data = json.loads(raw)
                except json.JSONDecodeError:
                    continue
                if kind == "bug":
                    stdout, title, body = _format_bug(data)
                else:
                    stdout, title, body = _format_error(data)
                print(stdout, flush=True)
                _notify(title, body)
            positions[path] = new_pos


if __name__ == "__main__":
    if "--dump" in sys.argv:
        dump_pending()
    else:
        try:
            tail()
        except KeyboardInterrupt:
            sys.exit(0)

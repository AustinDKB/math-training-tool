# Agents Guide — Math Training Tool

Instructions for Claude Code (and any AI agent working in this repository) on how to contribute to, maintain, and extend this project correctly.

---

## Project overview

A math practice web app teaching Calculus 1 and Linear Algebra 1 from scratch. Stack: FastAPI (Python) + SQLite backend, Vanilla JS + Tailwind CSS frontend (no build step), KaTeX math rendering, Desmos embed + Three.js for visuals, anime.js for animations, Claude API (claude-sonnet-4-6) for AI grading.

Full details: `plan.html` · Generator architecture: `generator_design.html` · Problem specs: `problems.html` · **History: `logbook.html`** (the canonical record of every decision)

---

## The Logbook — `logbook.html`

`logbook.html` is the single authoritative history of this project. It is a portfolio artifact as much as an internal tool — it will be read by future employers and collaborators on GitHub.

### What belongs in the logbook

| Entry type | When to add it | Tag (`data-tag`) | Dot color |
|---|---|---|---|
| **Architecture Decision (ADR)** | Any choice about how the system is structured — framework, algorithm, data model, API shape, pattern choice. Include what was rejected and why. | `adr` | `bg-indigo-500` |
| **Design** | UX/product decisions — curriculum structure, problem types, feedback mechanics, UI layout choices | `design` | `bg-violet-500` |
| **Feature** | When a significant feature is completed and working | `feature` | `bg-emerald-500` |
| **Planning** | Phase milestones, file structure decisions, roadmap changes | `planning` | `bg-amber-500` |
| **Bug Fix** | Every bug found and fixed — root cause, what changed, file + line number | `bug` | `bg-rose-500` |
| **Documentation** | When a major doc file is created or substantially revised | `doc` | `bg-sky-500` |

**Add an entry whenever:**
- You make a non-trivial architecture or design decision
- You fix any bug (no matter how small — bugs are valuable history)
- You complete a phase or significant milestone
- You create or substantially update a planning document
- You change your mind about something previously decided (log the reversal and why)
- You add a new dependency (always log why and what was rejected)

### What does NOT belong in the logbook

- Routine edits (typo fixes, variable renames, formatting)
- Changes fully described by a well-named function or commit message
- In-progress notes — only log things that are decided or complete

### How to add a logbook entry

1. Open `logbook.html`
2. Find the `ENTRIES` comment block inside `<div class="relative pl-8" id="timeline">`
3. Paste a new entry **immediately below** that comment (newest entries go at the top)
4. Fill in the correct `data-tag`, color, label, title, date (YYYY-MM-DD), and body
5. Update the footer `Last updated:` date

**Entry template** (also shown in the logbook's own "Adding a new entry" section at the bottom of the file):

```html
<!-- ENTRY: [TYPE] — [short description] -->
<div class="entry mb-8 relative" data-tag="[TAG]">
  <div class="absolute -left-[1.4rem] top-1.5 w-4 h-4 rounded-full bg-[COLOR]-500 border-2 border-white shadow-sm"></div>
  <div class="bg-white border border-slate-200 rounded-xl p-5 hover:border-[COLOR]-300 transition-colors">
    <div class="flex items-start justify-between gap-3 mb-3">
      <div class="flex items-center gap-2 flex-wrap">
        <span class="text-xs font-semibold bg-[COLOR]-100 text-[COLOR]-700 px-2.5 py-0.5 rounded-full">[Label]</span>
        <!-- For ADRs, also add: -->
        <span class="text-xs bg-slate-100 text-slate-500 px-2 py-0.5 rounded-full mono">ADR-NNN</span>
        <span class="text-sm font-semibold text-slate-900">[Title]</span>
      </div>
      <time class="text-xs mono text-slate-400 whitespace-nowrap">YYYY-MM-DD</time>
    </div>
    <p class="text-sm text-slate-600 leading-relaxed">[Description — what was decided and what it affects]</p>

    <!-- Include this for any decision that had alternatives: -->
    <div class="mt-3 bg-amber-50 border border-amber-100 rounded-lg p-3 text-xs text-amber-800">
      <strong>Rationale:</strong> [Why this choice over the alternatives]
    </div>

    <!-- Include this for bug fixes: -->
    <div class="mt-3 bg-rose-50 border border-rose-100 rounded-lg p-3 text-xs text-rose-800">
      <strong>Root cause:</strong> [What caused it]<br>
      <strong>Fix:</strong> [What changed]<br>
      <strong>File:</strong> <code class="mono">path/to/file.py:line_number</code>
    </div>

    <div class="mt-3 pt-3 border-t border-slate-100 text-xs text-slate-400 mono">Affects: [files / routes / components]</div>
  </div>
</div>
```

### ADR numbering

ADRs are numbered sequentially (ADR-001, ADR-002, …). The next ADR number to use is **ADR-007**. Increment it each time a new ADR is logged.

---

## Stack constraints

- **No new dependencies without logging an ADR.** If you add a Python package or a JS library, it must be documented as an ADR with the rationale and what was rejected.
- **No framework additions without user agreement.** The stack stays minimal (Vanilla JS, no bundler). Document any proposal as an ADR first.
- **Backend must stay readable Python.** Keep it simple; no clever abstractions beyond what the problem requires.
- **Frontend stays Vanilla JS + Tailwind.** No React, Vue, or equivalent without explicit user sign-off.

---

## Code style

- No comments explaining what the code does — well-named identifiers do that.
- Add a comment only when the WHY is non-obvious (hidden constraint, workaround for a specific bug, subtle invariant).
- No multi-paragraph docstrings. One short line max.
- No unused backwards-compatibility code. Delete cleanly.

---

## File ownership

| File | Purpose |
|---|---|
| `plan.html` | Top-level implementation plan — curriculum, stack, phases, API routes |
| `generator_design.html` | Generator architecture spec — Pydantic model, abstract base class, template |
| `problems.html` | Problem catalog — all 270 variants with exact wording and answer formats |
| `logbook.html` | **Authoritative history** — all decisions, bugs, and milestones |
| `agents.md` | This file — instructions for AI agents working in this repo |

---

## Doc style (for HTML planning files)

All planning HTML files share the same visual language:
- Font: Inter (body) + JetBrains Mono (code/mono)
- Theme: light — `bg-slate-50` body, `bg-white` cards, `border-slate-200` borders
- Accent: indigo-600 for primary actions and headers
- Track colors: amber (Prerequisites), indigo (Calculus), emerald (Linear Algebra)
- Header: sticky, `bg-white border-b border-slate-200`, links to sibling docs

Do not deviate from this visual language in new planning documents.

---

## Portfolio context

This project is public on GitHub and functions as a portfolio piece. The logbook in particular will be read by technical reviewers. Write logbook entries as if explaining decisions to a skilled engineer who wasn't in the room — include the rationale, what was rejected, and what the decision affects.

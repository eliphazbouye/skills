---
name: tidy
description: Audit the project's specs/ and context/ folders so they keep telling the truth. Runs a bundled checker for every Markdown link and heading anchor, cited ids (UC, AC, ADR, F, L) that don't exist, duplicate numbers and items missing from their index; then looks for what a script can't see — documents that contradict each other (spec vs use cases vs architecture vs conventions), stale names, Proposed ADRs waiting for review, accepted ADRs the code no longer follows, roadmap statuses that disagree with build plans, stale or inconsistent plans, briefs with overdue deferred items, real-looking secrets in examples, lessons that are duplicated or already enforced, an oversized memory.md, and CLAUDE.md commands that no longer exist. Reports a fix list grouped by file, applies only the fixes the user picks, and routes the rest to the skill that owns it. Never changes the code. Use after a large doc change, every few weeks, before a large feature, when agents seem to follow outdated guidance, or whenever the user says "tidy", "check the docs", "vérifie les liens", "clean up the context", "range le contexte", "les docs sont-elles à jour", or "audit specs".
---

# Tidy

The failure this prevents: `specs/` and `context/` are what every agent reads first, so when they're wrong, every agent is wrong in the same way. They rot quietly — a link to a section that was renamed, a use case citing `ADR-007` which doesn't exist, a spec saying comments are editable for an hour while the use case says a day, a plan left `in-progress` for a feature merged a month ago, a lesson already caught by the linter still taking up attention. None of it shows up in a diff. This skill looks at both folders at once and finds it.

The goal is not to rewrite the documentation. The goal is **specs that are accurate, consistent and linked, and a context/ that's small — with every correction decided by the user.**

## The rules

1. **Report, then apply only what's picked.** Findings are a fix list. Mechanical fixes (a broken link, a status line, an index row, moving a lesson to *Enforced*) are applied only after the user picks them; anything that's a real decision is routed, not decided.
2. **Accepted ADRs are never edited.** An ADR the code no longer follows is either code drift (a fix list for the code) or an outdated decision (a new ADR that supersedes it, via `/architect`). Only an ADR's *Status* line ever changes.
3. **Never touch the code.** Code that breaks the specs is reported with `file:line`; fixing it is `/build`'s job.
4. **A contradiction is a question.** When two documents disagree, never pick one: show both, say which one the code follows if it's checkable, and route it to the owner.
5. **Route to the owner.** The spec and briefs → `/grill`; architecture drift → `/map`; decisions, use cases and cards → `/architect`; session state → `/remember`; UI patterns → `/imprint`.

## Process

### 1. Inventory

List everything under `specs/` and `context/`, plus `CLAUDE.md`, `CLAUDE.local.md`, the root README, and the ADR folder if it lives elsewhere (`specs/README.md` or `context/README.md` says where). Note each feature folder with its card's *Status*, its plan's `Status:` and `Updated:`, and its row in the roadmap.

### 2. Run the checker

From the repo root:

```bash
python3 <this skill>/scripts/check_specs.py [--stale OLD_NAME ...]
```

It checks every Markdown file of `specs/`, `context/`, `README.md` and `CLAUDE.md` (other roots and `--specs DIR` / `--context DIR` for a project that keeps them elsewhere, `--json` for machine output), skipping code blocks and templates:

- **link** — a relative link to a file that doesn't exist;
- **anchor** — a `#section` that matches no heading of the target (GitHub's rules);
- **id** — a cited `UC-nn`, `ADR-nnn`, `Fnn` or `L-nnn` that doesn't exist; an `AC-n` cited in a feature folder (or as `Fnn/AC-n` anywhere) not defined there as `**AC-n**`;
- **dup** — two use cases, ADRs or features sharing a number;
- **index** — an ADR missing from `decisions/README.md`, a feature from the roadmap or the features index, a use case from the features index;
- **stale** — each `--stale` term still present. Pass the names you know changed (a renamed package, type, file or command — from the recent git log, or from what the user just renamed).

Exit 0 means clean. Its findings are all **mechanical**.

### 3. Read for what a script can't see

**Consistency between documents**
- The same rule stated in two places with different values (a time window, a limit, a status name, who may do what): spec vs use cases vs architecture vs conventions vs glossary.
- A use case whose flow or errors contradict the spec's rules, or the architecture's API table.
- A term used in a sense the glossary doesn't give, or defined twice.
- The architecture's *Who may depend on what* vs the enforcement config, when the project has one (`.go-arch-lint.yml`, `.dependency-cruiser.js`, ArchUnit tests…).
- Example data that looks real: passwords, tokens, keys, real-looking emails or names in request examples — replace with placeholders (`"<password>"`).

**Decisions**
- **Proposed** ADRs: list them, with their age — they wait for the user's review (route to `/architect`).
- Superseded ADRs whose successor doesn't exist or doesn't point back.
- Accepted ADRs vs code: for each checkable claim ("all DB access goes through `internal/db`"), spot-check the code. For many ADRs, fan out read-only `Explore` subagents, a few ADRs each, returning violations with `file:line`. Broader drift between the architecture and the code is `/map`'s job — suggest it.

**Features**
- The roadmap's status, the card's *Status* and the plan's `Status:` disagree (✅ in the roadmap, `in-progress` in the plan…).
- Every step ticked but `Status:` not `done`, or `done` with unticked steps or open (`[ ]` / `[~]`) 🔴/🟡 findings.
- `in-progress` plans with no recent activity (compare `Updated:` with `git log` on the files the plan touches): abandoned, blocked, or finished without an update?
- `done` plans with a `PR:` — merged (`gh pr view`)? Merged but not `shipped` → `/land` to close it out.
- A stale *Acceptance run* on a plan about to ship; open `V` findings; `manual — pending` items.
- `shipped` plans whose *Follow-up* date has passed — was it checked?
- Acceptance criteria no plan step cites; use cases with no acceptance criterion.

**Spec and briefs** (written by `grill`)
- Still `Status: draft` with no recent activity — resume with `/grill` or drop?
- *Deferred* items past their *needed by* date; assumptions still *unverified* or *needs spike* while the feature is being built.
- A use case, criterion or step that covers something marked **Out** — the scope changed (`/grill`) or the plan drifted (`/architect`).

**Worktrees and branches** (`git worktree list`, `feat/*` / `fix/*`)
- Worktrees whose branch is merged or gone → removal via `../feature/worktrees.md` → *Removing* (routed: `/land` or `/endurance`).
- Prunable worktrees (`git worktree prune --dry-run`), branches idle for weeks.
- A `## Worktrees` recipe in CLAUDE.md whose files or commands no longer exist; ports still assigned to features that are gone (`wt.py ports`); mail about features long merged.

**Fix records** (`context/fixes/*.md`)
- Same status checks as build plans.

**Lessons** (`context/lessons.md`)
- Duplicates or overlaps; lessons already enforced by a lint, type, test or architecture rule → *Enforced*; lessons seen 3+ times or born from a 🔴 and still not escalated.

**Memory** (`context/memory.md`)
- Over ~60 lines; *Resume here* disagreeing with git; dead ends whose problem is solved; entries that belong elsewhere (a decision → ADR, a rule → specs).

**Structure and commands**
- Files outside the layout in `specs/README.md` and `context/README.md`; the old layout (`context/project/`, `context/features/`) still present → migration with `/architect`.
- `CLAUDE.md` missing the specs/context pointer, or listing commands that no longer exist (`package.json` scripts, `Makefile` targets…). Don't run anything with side effects to check.

### 4. Report

The fix list, grouped by file, each finding marked:

- **Wrong** — says something false (a broken link or id, a contradiction, an ADR the code violates, a status that lies).
- **Stale** — was true, isn't current (an old name, a finished plan still `in-progress`).
- **Bloat** — true but costs attention for nothing (duplicates, enforced lessons still active, oversized memory).

For each: location, what's off, the proposed fix — **mechanical** (this skill applies it) or **routed** (which skill, and why).

### 5. Apply what's picked

Ask with AskUserQuestion, multiSelect, one option per group of mechanical fixes ("Fix 6 broken links and anchors", "Add 2 features to the roadmap", "Mark 2 finished plans done", "Replace 3 example passwords with placeholders") — recommend the *Wrong* groups. Apply only those, then re-run the checker until it's clean for what was picked. For memory changes, show the entries to be removed first.

Commit what changed in `specs/` on its own (`docs(specs): tidy`), and in `context/` separately (`chore(context): tidy`), if the user commits. End with the routed items as next steps — "`/grill` to settle the edit window (spec says 1 h, UC-25 says 24 h)", "`/architect` to review 4 Proposed ADRs", "`/build` to fix 3 ADR violations" — and one line on what changed.

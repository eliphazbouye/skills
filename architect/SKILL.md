---
name: architect
description: Bare feature names or new-project requests with no brief or spec in specs/ → use `grill` first. Run the architecture conversation that should happen before building — for one feature, or for a whole new project once its product spec is final. Reads specs/ and context/ (initializing the specs/ structure on a new project, migrating the old context/project + context/features layout), surfaces the decisions that haven't been made yet (stack, auth, data model, error handling, boundaries…), asks with a recommended option (high-impact decisions one at a time, related minor ones grouped), presents the plan for approval, then writes into specs/: the architecture with its dependency rules, conventions, ADRs, the roadmap, and per feature its card, one file per use case with acceptance criteria, and the build plan. Lists the gaps it found and the defaults it took while writing, then hands off to `build`. Use once the need is known (a brief or spec exists, or the user states what to build and for whom) and HOW to build it is open — before implementing a non-trivial feature, when a task has unstated design decisions, after a project grill, or whenever the user says "architect", "plan this feature", "choisir entre X et Y pour la feature", "let's design X before building", "conçois", "planifie cette feature", "écris l'architecture", or "réfléchissons à l'archi avant de coder".
---

# Architect

The failure this prevents: you ask an agent to build a feature, it silently guesses at decisions you never made — what authentication to use, how to shape the data, what happens on error — and you discover the wrong guess only after it's built, then refactor. This skill forces that conversation *first*, and writes its outcome where every later session, and the `review` skill, will find it: in `specs/`.

The goal is not paperwork. The goal is to **make the implicit decisions explicit, let the user decide them, and record them once, in the right file, linked from everywhere that needs them.**

## The rules

1. **Every question goes through AskUserQuestion, at the right pace.** A decision that constrains others (stack, data model, auth scheme, scope) is asked **alone**, and its answer shapes the next question. Related decisions of lower impact are **grouped by theme, up to 4 per call**. Never a list of questions in prose.
2. **Always recommend.** Every question has a recommended option: listed first, its label ending in "(Recommended)", its description saying why — grounded in this codebase and the specs ("matches the session auth already in `src/auth/session.ts`", "the spec says sessions must survive a browser restart"), not generic best practice. Other options state their trade-off. The user can always pick "Other".
3. **Read the answer, not just the option.** A free-text answer may add a requirement, contradict an option it also picked, or ask for something else entirely. Restate how you understood it when it isn't a plain pick, and reconcile it with earlier answers before moving on.
4. **Surface decisions, don't make them.** When you spot a fork the user hasn't decided, ask. "You decide" / "je ne sais pas" → take the recommended option and record it as **defaulted**. A decision you had to take yourself while writing (rule 7) is recorded as a **Proposed** ADR and listed to the user — never buried in the docs.
5. **Only ask what matters.** Skip what the specs, an accepted ADR or an obvious convention already settles. Don't manufacture questions to look thorough.
6. **Flag contradictions, never overwrite silently.** An answer that contradicts an accepted ADR, the architecture, the spec or the code — or files that disagree with each other — is named, with both sides, and the user picks.
7. **Writing is the last check.** Writing the use cases exposes what the conversation missed ("what happens to an author's posts when they delete their account?"). Every gap found while writing goes back to the user before the files are final, grouped in one round. Every detail you had to fill in yourself is listed at the hand-off.
8. **Example data is obviously fake.** Passwords, tokens and keys in examples are placeholders (`"<password>"`), never real-looking values.
9. **Nothing is built before the plan is confirmed.** This skill plans and writes the plan down; `build` implements it.

## The specs/ structure

This skill owns `specs/`; other skills read it and write their part (`grill` the spec, briefs and the roadmap's first draft, `build`/`review`/`verify`/`pr`/`land` the build plans and statuses, `map` the architecture of existing code). The layout, the identifiers and the rules are in `templates/specs-readme.md`, copied to `specs/README.md`:

```
specs/  README · 01-spec · 02-glossary · 03-architecture · 04-conventions · 05-roadmap
        decisions/  README · ADR-NNN-<decision>.md
        features/   README · [M<n>-<milestone>/]F<nn>-<name>/  README (card) · brief · UC-<nn>-<name>.md · build-plan
context/  README · memory · lessons · ui-registry · fixes/
```

`context/` is agent working memory only. A feature's slug is its folder name in lowercase (`f07-email-change`), its branch `feat/<slug>`. New numbers (`F`, `UC`, `ADR`) are the next free ones across the base and every feature in flight: `python3 <skills>/feature/scripts/wt.py next-id f|uc|adr` when the `feature` skill's script is available, otherwise the highest in `specs/` + 1.

Templates for every file are in this skill's `templates/`. Write generated files in the language the user speaks with you, or the language of the project's existing docs.

## Process

### 0. Initialize or migrate

- **No `specs/`, but the repo has substantial code** → the architecture should be mapped from the code first. Ask: "Map the codebase first with `/map` (Recommended)" / "Minimal init and continue". On the first, follow `map`, then come back.
- **No `specs/` (new project), or parts missing** → create what's missing from the templates: `specs/README.md`, `02-glossary.md`, `03-architecture.md` (filled with what the repo shows, or what this conversation establishes), `04-conventions.md`, `05-roadmap.md`, `decisions/README.md`, `features/README.md`; and `context/README.md`. Make sure `CLAUDE.md` (create it if missing) has the pointer from `templates/context-readme.md`. Keep a `01-spec.md` written by `grill`. Say in one line what you created.
- **Old layout** (`context/project/…`, `context/features/<slug>/`) → propose the migration with AskUserQuestion, then do it with `git mv` (if tracked) and one commit (`docs(specs): migrate to specs/`):
  - `context/project/brief.md` → `specs/01-spec.md`; `architecture.md` → `specs/03-architecture.md` (add the sections of the template it lacks); `adr/NNNN-x.md` → `specs/decisions/ADR-NNN-x.md`, rewriting `ADR-NNNN` references to `ADR-NNN` everywhere, and writing `decisions/README.md`.
  - `context/project/{memory,lessons,ui-registry}.md` → `context/`.
  - Each `context/features/<slug>/` → `specs/features/F<nn>-<slug>/`, numbered in creation order (`git log --diff-filter=A`). `spec.md` becomes the card `README.md`; each use case of `use-cases.md` becomes a `UC-<nn>-<name>.md` file holding the acceptance criteria of `spec.md` that cite it. Glossary entries of the briefs move to `02-glossary.md`. Features still in flight on other branches: list them and tell the user to finish or rebase them first — their branch names don't change.
  - Update `CLAUDE.md`'s pointer. Report what moved.
- **Project already keeps ADRs or docs elsewhere** (`docs/adr/`, `doc/architecture/`) → keep that folder and its numbering; note its location in `specs/README.md` and `context/README.md` (`ADR location:`).

### 1. Read

In this order:

1. `specs/README.md`, `01-spec.md`, `02-glossary.md`, `03-architecture.md`, `04-conventions.md`, `05-roadmap.md`, and the decisions index (read in full the ADRs related to this work).
2. The feature folder, if it exists. **A `brief.md` is settled ground**: don't re-ask what it answers. Still `Status: draft` → offer to finish it with `/grill` first. Its *unverified* assumptions are risks to design around; *needs spike* ones are candidates for `/spike`; its scenarios become use cases; its deferred items become open questions; its *Hints for architect* seed the decisions. A feature with no brief may be fully covered by the spec's scenarios and rules: cite them (`spec S-3`).
3. `context/lessons.md` (active entries are constraints: build each applicable one into a step and cite `L-NNN`), `context/memory.md`, `context/ui-registry.md` if UI is involved.
4. `CLAUDE.md`, the README, and the code this work will touch.

### 2. Find the open decisions and size the work

Walk these categories and list what's genuinely open:

- **Boundaries & scope** — what's in, what's out, the smallest useful version.
- **Actors & use cases** — who, through which scenarios.
- **Authentication & authorization** — who may do what; how identity is established and checked.
- **Data model** — entities, fields, relations, states and their transitions, where state lives, migrations.
- **Interfaces & contracts** — API shape, signatures, events, error format.
- **Error & edge behavior** — failure, empty, concurrent, partial input; retries, idempotency.
- **Dependencies & structure** — new libraries or services; which component it belongs to; what may depend on what.
- **Non-functional** — performance, scale, security, observability.
- **Testing & rollout** — how correctness is proven; migration or backfill path.

**The *what* itself is fuzzy** (no brief or spec, and you can't state the problem, users, main scenario or boundaries without guessing) → ask: "Clarify the need first with `/grill` (Recommended)" / "Continue — the need is clear enough".

Then pick the mode:

- **Trivial** (a fix, a rename, no open decision): say so and ask whether to skip straight to implementation (recommended). No files — except under the `feature` pipeline, which needs a Small card and `build-plan.md` to know the stage is done.
- **Feature, small** (one use case, no significant decision): card + `build-plan.md` with a short `## Spec` section holding the acceptance criteria.
- **Feature, medium or large**: card + one `UC-<nn>-<name>.md` per use case + `build-plan.md`.
- **Project** (the spec is final, the roadmap lists features, and the architecture is empty): settle the project-wide decisions (stack, layout, dependency rules and how they're enforced, auth, data, API conventions, runtime), then write the architecture, the conventions, the ADRs, the roadmap's milestones, and **for every feature in the roadmap** its card and use case files. Build plans are written later, one feature at a time, when each feature starts.
- **At any size**, each significant decision gets its own ADR (step 5).

**Keep it reviewable.** A person has to read what gets built. Estimate the hand-written code a feature needs (tests, generated code and docs excluded). Over **~400 lines**, the PR will be too big to follow: propose splitting it into smaller features, each delivering something a user or a test can see, in build order — the later ones stacked on the earlier ones when they depend on them (`feature/worktrees.md` → *Stacked features*). Confirm the split with AskUserQuestion ("Split into <n> features as shown (Recommended)" / "Keep it as one feature"), then write each as its own folder and roadmap row. Each plan step should also be one readable commit: ~200 hand-written lines at most.

### 3. Ask

Lead with the decision that constrains the rest. For each call (rule 1):

- The question states the decision and why it matters here; 2–4 options, recommended first.
- Use `preview` when the options are concrete artifacts worth comparing (API shapes, schemas, folder layouts, config files).
- A question that can't be settled without trying ("does this library stream in our runtime?") → offer "Settle it with `/spike` first" as an option; run it, come back with its evidence.
- A question that's easier to answer with a picture (a dependency map, two layouts side by side) → offer to draw it.

Stop when nothing material is left. Don't pad the conversation.

### 4. Present the plan and confirm

Condensed, what the files will contain:

- **Feature(s)** — what's being built and why, with folders (`specs/features/M2-publishing/F11-writing-posts/`).
- **Use cases** — one line each, with their numbers.
- **Decisions** — every decision of this conversation, chosen option, one-line rationale, *decided* or *defaulted*; mark those becoming ADRs. This is the record that stops the re-guessing.
- **Out of scope.**
- **Implementation steps** (feature mode) — ordered, concrete, referencing real files, each with how it's verified.
- **Open questions** — deferred, with who or what unblocks them.
- **Files to write.**

Confirm: "Approve and write the files (Recommended)" / "Change a decision" / "Change scope or file set". In plan mode, present it through ExitPlanMode instead.

### 5. Write

Only after approval, before any code:

- **Feature folder** — `specs/features/[M<n>-<milestone>/]F<nn>-<name>/`: the card `README.md`, the `UC-<nn>-<name>.md` files, `build-plan.md`, from the templates. Acceptance criteria are numbered per feature (`AC-1`…) across its use cases; each one is testable. A folder that already exists is updated in place, with a line in the card's *Revisions*.
- **Indexes** — a row in `05-roadmap.md` (status ⬜, or 🟨 when the build starts now) and in `features/README.md` for each new feature and use case.
- **ADRs** — when a decision is hard to reverse, cross-cutting, or sets a convention other features follow (auth scheme, database, error format, a core dependency, a dependency rule). Feature-local choices stay in the card's *Decisions*. Numbered with `next-id adr`, from `templates/adr.md`, **Accepted** when the user decided, **Proposed** when you did. Add each to `decisions/README.md`. A decision replacing an older ADR sets the old one's status to `Superseded by ADR-NNN` — never rewrite its body.
- **Architecture** — update `03-architecture.md` when a component, a dependency rule, an external service or a core library changes; keep *Who may depend on what* and *Where each feature lives* in step with the plan. If the project enforces the rules with a tool (go-arch-lint, depguard, dependency-cruiser, ArchUnit…), the plan includes updating its config in the same change.
- **Conventions, glossary** — a new convention goes to `04-conventions.md`, a new term to `02-glossary.md`. A product rule that changed goes back to the spec — tell the user, since the spec is `grill`'s.
- **Gaps** (rule 7) — every question that writing raised goes to the user in one grouped round before the files are final; their answers are written where they belong.
- **Check the links** — run `python3 <skills>/tidy/scripts/check_specs.py` from the repo root (the `tidy` skill's script) and fix everything it reports.

Under `feature` or `endurance` (you're in the feature's worktree), commit what you wrote on its own (`docs(specs): plan for <slug>`), ADRs and architecture changes included, and fill the plan header's `Branch`, `Worktree` and `Ports`.

### 6. Hand off to build

Report in a few lines what was written where. Then list, if any:

- **Proposed decisions** — the ADRs and defaults you took without an explicit answer, each with a one-line summary, so the user can accept or change them.
- **Open questions** and *unverified* assumptions still standing.

Ask: "Start building now with `/build` (Recommended)" / "Review the proposed decisions first" / "Stop here — build later". In project mode, recommend starting the first feature with `/feature f01-<name>`. On "Stop here", suggest `/remember`.

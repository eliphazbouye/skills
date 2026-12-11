# Agent context

> Agent working memory for this project. The product and how it's built — spec, glossary, architecture, conventions, roadmap, decisions, features — live in [`../specs/`](../specs/README.md). Read that first.

## Layout

```
context/
├── README.md        ← this file
├── memory.md        ← where the last session stopped, dead ends            (skill: remember)
├── lessons.md       ← mistakes this project already made, as rules         (skill: review)
├── ui-registry.md   ← canonical UI patterns                                (skill: imprint)
└── fixes/
    └── <slug>.md    ← one record per bug fix, playing the build plan's role (skill: fix)
```

## Parallel work

Each feature lives on its own branch (`feat/f<nn>-<name>`, `fix/<slug>`) in its own git worktree, so its files in `specs/features/` and here are committed on that branch. The base branch holds what has merged; features in flight are found with `git worktree list`. See the `feature` skill's `worktrees.md`.

## Rules

- **Lessons are rules.** Read the active entries of `lessons.md` before planning or writing code.
- **Session state stays small.** `memory.md` holds where to resume, not history: decisions go to ADRs, rules to `specs/`.
- ADR location: `specs/decisions/` <!-- or the project's existing ADR folder, e.g. docs/adr/ -->

## CLAUDE.md pointer

Add this to the project's `CLAUDE.md` so every session reads the specs and the context:

```markdown
## Project specs and context
- At the start of a session, read `specs/README.md`, then `context/README.md` and `context/memory.md`.
- Before planning or writing code, read `specs/03-architecture.md`, `specs/04-conventions.md` and `context/lessons.md`.
- Before working on a feature, read its folder in `specs/features/` and follow its `build-plan.md`.
```

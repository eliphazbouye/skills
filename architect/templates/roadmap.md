# Roadmap

The product is built **one feature at a time**. Each feature is a vertical slice: it delivers one working capability from top to bottom (data → logic → interface → tests → docs) and is merged before the next one that depends on it starts. Technical building blocks are built inside the first feature that needs them.

Every feature has a folder in [features/](features/README.md) with its card, use cases and build plan.

## Definition of done

Every feature is done when:

- [ ] Every acceptance criterion of its use cases is covered by a test, and the tests pass
- [ ] The checks pass (format, lint, architecture rules, types)
- [ ] Interfaces it adds or changes are documented
- [ ] Spec, architecture, glossary and use cases match what was built; a new ADR for any new decision
- [ ] Its **Status** is ✅ in its card and in the table below
- [ ] Merged from its branch

## Milestones

| Milestone | Result for users | Features |
|---|---|---|
| **M1 — <name>** | <what users can do at the end> | F01–F0n |

## Features

Status: ⬜ to do · 🟨 in progress · ✅ done

| # | Feature | Milestone | Needs | Status |
|---|---|---|---|---|
| F01 | [<name>](features/<path>/README.md) | M1 | — | ⬜ |

## Later

<!-- Out of scope for now, kept for later. -->
-

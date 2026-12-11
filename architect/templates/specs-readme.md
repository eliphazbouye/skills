# <Project> — specs

> Start here. Read the numbered documents in order the first time, then come back to the one you need.
> Written for humans and agents. Agent working memory (session memory, lessons, UI registry, bug-fix records) lives in [`../context/`](../context/README.md).

## Reading order

| # | Document | Answers | Read it |
|---|---|---|---|
| 1 | [Spec](01-spec.md) | **What** does the product do, for whom, with which rules? | first |
| 2 | [Glossary](02-glossary.md) | What exactly does each word mean here? | when a word is ambiguous |
| 3 | [Architecture](03-architecture.md) | **How** is it built? Which package may depend on which? | before writing code |
| 4 | [Conventions](04-conventions.md) | **How do we write** code, data, APIs and docs? | before your first change |
| 5 | [Roadmap](05-roadmap.md) | **In what order** is it built, and where are we? | when picking the next feature |
| — | [Features](features/README.md) | **What exactly** does each feature do? (use cases, acceptance criteria, plan) | while building a feature |
| — | [Decisions](decisions/README.md) | **Why** was it built this way? | when you question a choice |

## Layout

```
specs/
├── README.md                  ← this file
├── 01-spec.md                 ← product: problem, users, scenarios, rules, scope      (grill)
├── 02-glossary.md             ← every domain word, defined once                       (grill, architect)
├── 03-architecture.md         ← components, layout, dependency rules, data, runtime   (architect, map)
├── 04-conventions.md          ← code, data, API, test and doc rules                   (architect, map)
├── 05-roadmap.md              ← milestones, features in build order, status           (grill, architect; status: build, pr, land)
├── decisions/
│   ├── README.md              ← index of ADRs with their status
│   └── ADR-001-<decision>.md  ← one decision per file                                 (architect, map, build)
└── features/
    ├── README.md              ← index of features and use cases
    └── M1-<milestone>/        ← optional: one folder per milestone
        └── F01-<name>/        ← one folder per feature, stable name
            ├── README.md      ← feature card: goal, scope, decisions, done-when       (architect)
            ├── brief.md       ← what & why, from the interview                         (grill)
            ├── UC-01-<name>.md← one use case, with its acceptance criteria             (architect)
            └── build-plan.md  ← steps, findings, acceptance run, PR                    (architect, build, review, verify, pr, land)
```

## Identifiers

| Id | What | Numbered | Cited from elsewhere as |
|---|---|---|---|
| `M<n>` | milestone | per project | `M2` |
| `F<nn>` | feature; its folder is `F<nn>-<name>`, its slug and branch `f<nn>-<name>` / `feat/f<nn>-<name>` | per project | `F07` |
| `UC-<nn>` | use case, one file each | per project, in reading order | `UC-12` |
| `AC-<n>` | acceptance criterion, inside a use case | per feature | `F07/AC-2` |
| `S-<n>` | scenario in a brief or the spec | per document | `spec S-3`, `F07 S-1` |
| `ADR-<nnn>` | decision | per project | `ADR-004` |
| `L-<nnn>` | lesson (in `context/lessons.md`) | per project | `L-012` |

A new number is the next free one **across the base branch and every feature in flight** (`wt.py next-id f|uc|adr`, from the `feature` skill), so parallel features don't collide.

## Rules

- **One source per fact.** Documents link to each other by id instead of copying. A rule lives in the spec, a word in the glossary, a decision in its ADR.
- **Accepted ADRs are binding.** Changing one means a new ADR that supersedes it. A *Proposed* ADR was decided by an agent and waits for the user's review.
- **One folder per feature, stable name.** Revisiting a feature updates its folder.
- **Every link resolves.** `/tidy` checks every link and heading anchor.

## Where does new information go?

| You want to record… | Put it in |
|---|---|
| A product rule ("comments can be edited for 1 hour") | [Spec](01-spec.md), and the use case it affects |
| A new term | [Glossary](02-glossary.md) |
| How something is built (component, flow, table) | [Architecture](03-architecture.md) |
| A new package or dependency, or an import rule | [Architecture](03-architecture.md) → *Who may depend on what* (a rule change needs an ADR) |
| Why a choice was made | a new ADR in [decisions/](decisions/README.md) |
| A coding, data, API or doc rule | [Conventions](04-conventions.md) |
| A new feature | a folder in [features/](features/README.md) + a line in the [roadmap](05-roadmap.md) |
| A new user action | a use case in its feature folder |
| A mistake not to repeat | `context/lessons.md` (`/review`) |

# <Project> — Conventions

Rules every contribution follows. When a rule here conflicts with habit, this file wins. When it conflicts with the [architecture](03-architecture.md), fix one of the two in the same change.

<!-- Only rules that aren't obvious from the code or enforced by a formatter. Each rule is short and checkable. Delete sections that don't apply. -->

## 1. Code

### Formatting and checks
- <formatter, linters, architecture checks, the one command that runs them all>

### Naming

| Thing | Rule | Example |
|---|---|---|
| | | |

### Structure
- <where things go, how modules talk, what is passed explicitly>

### Errors and logging
- <how errors are wrapped, mapped and reported; what is never logged>

## 2. Data
- <schema, migrations, queries, transactions>

## 3. Security rules (non-negotiable)

1. 

## 4. API or interface conventions
- <URLs, payload shape, error format, pagination, versioning>

## 5. Validation rules (shared)

| Field | Rule |
|---|---|
| | |

## 6. Tests
- <where tests live, what kind, naming, fixtures, coverage target; every acceptance criterion maps to a test>

## 7. Git and workflow
- Branches: `feat/f<nn>-<name>` for a feature, `fix/<slug>` for a bug.
- <commit format, what "ready to merge" means>

## 8. Documentation
- Specs live in [specs/](README.md); see *Where does new information go?* there.
- One file per use case in its feature folder (`UC-<nn>-<name>.md`); one file per decision in `decisions/`.

# <Project> — Architecture

> Last updated: YYYY-MM-DD. Update when a component, a dependency rule, an external service or a core library changes.
> **What** the product does: [spec](01-spec.md) · words: [glossary](02-glossary.md) · **how we write** code: [conventions](04-conventions.md) · **why**: [decisions](decisions/README.md)

<!-- Keep every section that applies, delete the others. Aim for a document readable in 15 minutes. Link ADRs from the sections they explain ("> Decision: ADR-NNN"). -->

## Contents

1. [Overview](#1-overview)
2. [Repository layout](#2-repository-layout) · [dependency rules](#dependency-rules) · [feature → code map](#where-each-feature-lives)
3. [Request or data flow](#3-request-or-data-flow)
4. [Security](#4-security)
5. [Data model](#5-data-model)
6. [Interfaces](#6-interfaces)
7. [Configuration and runtime](#7-configuration-and-runtime)
8. [Testing strategy](#8-testing-strategy)
9. [Known limits and planned upgrades](#9-known-limits-and-planned-upgrades)

---

## 1. Overview

<!-- 2–4 sentences: what the system is, its main runtime pieces, how they talk. Then a small diagram and the stack table. -->

| Concern | Choice | Decided in |
|---|---|---|
| | | ADR-NNN |

## 2. Repository layout

```
<tree, two or three levels, one comment per folder>
```

### Inside a module

<!-- The shape every module/domain repeats: which files or sub-packages, and the role of each. -->

| Part | Role |
|---|---|
| | |

### Dependency rules

<!-- A diagram of allowed dependencies (and the forbidden ones, labelled with their rule). Then the table and the rules. -->

**Who may depend on what** — the source of truth for the architecture checks, one row per component:

| Component | Path | May depend on (project) | May use (libraries) |
|---|---|---|---|
| | | | |

| Rule | What it protects | Checked by | Breaks when… |
|---|---|---|---|
| **R1** | | <tool> / review | |

<!-- How the rules are enforced: which tool, which config file, which make/npm command, in CI or not. A rule checked only in review says so. -->

### Where each feature lives

| Feature | Main component(s) | Building blocks it introduces |
|---|---|---|
| [F01 <name>](features/<path>/README.md) | | |

## 3. Request or data flow

<!-- The path of a typical request or job through the layers, and the cross-cutting steps (middleware, guards, transactions). -->

## 4. Security

<!-- Authentication, sessions, authorization model (a role × action table), secrets, input handling. -->

## 5. Data model

<!-- Entities and relations (diagram), tables with their key columns and constraints, main indexes, state machines. -->

## 6. Interfaces

<!-- The API surface (endpoint table linked to use cases), events, CLI commands, files exchanged. -->

## 7. Configuration and runtime

<!-- Environment variables, processes, deployment, external services. -->

## 8. Testing strategy

| Level | What | How |
|---|---|---|
| | | |

## 9. Known limits and planned upgrades

| Limit | Upgrade path |
|---|---|
| | |

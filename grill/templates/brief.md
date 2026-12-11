# <Spec — Project name | Brief — F<nn> Feature name>

- **Status:** draft <!-- draft (interview in progress) | final -->
- **Created:** YYYY-MM-DD · **Updated:** YYYY-MM-DD
- Written by `grill` · Next: `architect` turns it into the architecture, use cases and plan. Words: [glossary](<relative path>/02-glossary.md)

<!-- Project spec: specs/01-spec.md. Feature brief: specs/features/…/F<nn>-<name>/brief.md — cite the project spec by `spec S-n` and rule instead of copying it; record only what's new for this feature. -->

## Ledger

<!-- Only while Status is draft; removed when final. One line per unknown:
     [open|decided|unverified|defaulted|deferred|out]  high|low  <question or answer> — <source: user | on behalf of <role> | code: `path` | specs: `path`> -->
- [open] high 

## Problem

<!-- What pain or opportunity, for whom, what happens today without it, and why now. For a solution-shaped request, the problem behind it. -->

## Users and roles

| Role | Who they are | What they need |
|---|---|---|
| | | |

## Success

<!-- How we'll know it worked: a behavior, a metric, a date. -->

## Scenarios

### S-1: <Name>

- **Who:** 
- **Walkthrough:** <what they do, what they see, then what>
- **Example:** <a real, concrete case>

## Rules

<!-- The product rules, grouped by area, each one short and testable: limits, time windows, who may do what, what happens to dependent data. Numbers are exact ("editable for 1 hour after posting", not "for a while"). -->

### Permissions

| Action | <role> | <role> | Extra rule |
|---|---|---|---|
| | ✅ / ❌ / own | | |

### <Area>
- 

### Lifecycles
<!-- For each thing with a status: the states, who moves it between them, what each state shows to whom. -->
- 

### Consequences
<!-- For each action that removes, hides, blocks or changes something (delete, ban, demote, expire, unpublish): what happens to everything that depends on it. -->
- 

## Scope

- **In:** 
- **Out:** 
- **Smallest useful version:** 

## Constraints

<!-- Deadline, budget, imposed tech or platform (said by the user, not chosen by us), compliance, languages, accessibility, systems to fit into. -->
-

## Assumptions

| Assumption | Source | Status | How to verify |
|---|---|---|---|
| | user / on behalf of <role> / code | confirmed / unverified / needs spike | |

## To ask others

- **<role>:** 

## Answers

| Question | Answer | How |
|---|---|---|
| | | decided / defaulted / unverified / from code: `path` |

## Deferred

- <Question> — owner: <who> — needed by: <date or step>

## Hints for architect

<!-- Technical points raised during the interview; not decisions. -->
-

## Revisions

- YYYY-MM-DD — initial version.

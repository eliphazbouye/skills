---
name: pr
description: Take a built and reviewed feature (or a fix) to a pull request a person can actually read. Gates on readiness (build plan done, no open critical/important review findings, a review newer than the last code change, a passing acceptance run in the real app, full checks green, no debug leftovers) and on size (a diff too big to follow is sent back to be split), keeps one commit per plan step with generated code and docs apart, writes the changelog entry and migration notes, and drafts a short reader-first description — what changed for users, the few spots that need attention, the files in reading order with what to skip — with everything else folded away. After the user approves the text, pushes, opens the PR and leaves a guided tour of up to 5 comments on the key lines. Use when a feature is ready to go out, or whenever the user says "pr", "open the PR", "ship it", "ouvre la PR", "prépare la PR", or "livre la feature". (Merging an open PR is `land`.)
---

# PR

The failure this prevents: the feature is "done", so it goes out — with a test that was skipped, a `console.log` left in, a new env variable nobody mentioned, commits named "wip", and a PR description that says "adds feature X" while the spec, the decisions and the review that would explain it sit unread in `context/`. This skill is the last gate and the handoff: it checks that the feature is really ready, then writes the PR from what's already been decided and verified.

The second failure: everything was checked, but the PR is a wall — a description listing every criterion, test and review round, over two thousand changed lines where the 150 that matter sit between generated code and docs. The reviewer can't tell what to read, skims, and approves what they didn't understand.

The goal is not to rush the merge. The goal is **a PR a reviewer can understand and trust without asking — read in minutes, in the right order — and nothing going out that wasn't checked.**

## The rules

1. **The gate is real.** A blocker (step 2) stops the PR. The user can override it, but only explicitly — and an override is written into the PR description, not hidden.
2. **Nothing outward-facing without approval.** Pushing, opening a PR, or posting anything happens only after the user has seen and approved the exact text. Rewriting commits that are already pushed happens only if the user explicitly asks.
3. **Write for the reader, not for the record.** The visible part of the description answers three questions — what changed, where to look carefully, what to read in which order — in about 15 lines. Everything else (criteria → tests, review history, decisions, deploy notes) is folded into `<details>` sections. If it can't fit, the PR is too big (step 2).
4. **Write from the record, not from memory.** The PR description comes from the feature card, the use cases and their acceptance criteria, the ADRs, the build plan and the review — cited, not paraphrased into something new. If the record is missing something the PR needs, say so; don't invent it.

## Process

### 1. Identify what's shipping

- The feature: named by the user, or the one this worktree is on, or the one whose `build-plan.md` is `done` (check the plan's *Resume here*, then `context/memory.md`). Several candidates → ask with AskUserQuestion.
- The branch and its base: the default branch — or, when the plan says `**Depends on:** feat/<other>` and that feature isn't merged yet, `feat/<other>` (a stacked PR, see `../feature/worktrees.md` → *Stacked features*); say so in the PR description. The commits and diff between them.
- **A fix** (from `fix`): its record `context/fixes/<slug>.md` plays the role of the build plan — same gate, same fields. The acceptance-run item applies only if the bug is visible to users. The PR description comes from the record: symptom, root cause (and breaking commit), the regression test, other occurrences.

### 2. Readiness gate

**First, sync with the base** (`../feature/worktrees.md` → *Sync with the base*): bring in what merged meanwhile — other features, in parallel worktrees, may have landed — resolve conflicts, and renumber ADRs and lessons that now collide. A PR that conflicts or reuses `ADR-0006` is not ready.

**Stale** is defined in `../feature/worktrees.md` → *Stale*: the code the feature touches changed since the recorded HEAD.

Check each item and show the result as a checklist:

- **Plan complete** — `build-plan.md` has `Status: done` and every step ticked.
- **No open review findings** — no `[ ]` or `[~]` 🔴/🟡 under *Review findings* (`[~]` is a fix nobody confirmed yet). Struck items (won't fix / accepted) don't block; they go in the PR.
- **Review is current** — a review exists and isn't stale against its recorded HEAD. Stale → blocker: recommend a re-review.
- **Checked in the running app** — the plan's *Acceptance run* (written by `verify`) exists, isn't stale against its recorded HEAD, and has no failing scenario and no `manual — pending` item. Failures → blocker (fix with `/build`). No run, or a stale one → recommend `/verify`; it's a blocker unless the change has nothing a user can see or trigger. Manual items the user hasn't confirmed are listed in the PR's *How to test*.
- **Checks green** — run the project's full tests, typecheck, lint and build (commands from CLAUDE.md). Any failure → blocker.
- **Acceptance criteria covered** — every `AC-n` in the feature's use cases maps to a test, per the last build or review report. Uncovered ones are listed.
- **No leftovers in the diff** — scan the *added* lines for debug output (`console.log`, `print(`, `dbg!`, `debugger`), focused or skipped tests (`.only`, `.skip`, `xit`, `@Disabled`), new `TODO`/`FIXME`, commented-out code blocks, and anything that looks like a secret or a local path.
- **Readable size** — classify the diff (`git diff --numstat <base>...HEAD`): **generated** (`git check-attr linguist-generated`, or the generated folders named in the architecture), **docs** (`specs/`, `context/`, `*.md`), **tests**, and **code** (the rest). Over ~600 lines of code → blocker: the PR is too big to review; recommend splitting it (back to `/architect`, which splits it into stacked features). Generated folders not yet in `.gitattributes` → add them (`linguist-generated=true`), so GitHub folds them.
- **Clean working tree** — nothing uncommitted that belongs to the feature. Uncommitted edits to the feature's folder in `specs/` (or its fix record) are committed on their own (`docs(specs): …` / `chore(context): …`), not a blocker.

If there are blockers, ask with AskUserQuestion — the recommended option depends on the blocker: "Fix with `/build` (Recommended)", "Re-review with `/review`", "Split it with `/architect`" (for size), or "Open it anyway (recorded in the PR)". Don't continue until every blocker is fixed or explicitly overridden.

### 3. Commit hygiene

Look at the commits between base and HEAD:

The target is a history the reviewer can read **one commit at a time**: one commit per plan step (or finding), named after it; generated code and docs in their own commits; nothing over ~200 lines of code.

- **Not yet pushed and messy** (`wip`, `fix typo`, `oops`, fixups, a step spread over several commits, generated code or docs mixed into a code commit) → propose a cleaner history: fold each fixup into its step's commit, move generated code and docs into their own commits, reword to the repository's commit style (read `git log` on the base branch). Never squash several steps into one. Ask: "Clean up the commits as shown (Recommended)" / "Keep them as they are".
- **Already pushed** → leave them, unless the user explicitly asks (rule 2).
- **Clean** → say so and move on.

### 4. Release notes

From the diff, detect what someone deploying or upgrading needs to know:

- **Migrations** — new schema migrations, data backfills, and whether they're reversible.
- **Configuration** — new or changed environment variables, config keys, feature flags, with their defaults.
- **Dependencies** — added, removed or major-bumped packages.
- **Breaking changes** — changed public APIs, removed endpoints, changed data formats.

If the project has a `CHANGELOG.md` (or equivalent), draft an entry in *its* existing format and section (usually *Unreleased*). Don't create a changelog the project doesn't keep.

### 5. Draft the PR description

Follow the project's PR template if it has one (`.github/pull_request_template.md` or similar), keeping its visible part short. Otherwise:

**Title** — `F<nn> — <what users can now do>`, plain words.

**Visible part — about 15 lines, no more:**

```markdown
<2–3 sentences: what users (or callers) can do now that they couldn't before. No process, no ids.>

**Needs your attention**
1. `path/file.go:88` — <why this spot matters: a permission check, a migration, a race, a security rule>
2. …  (3 at most; the places where a mistake would hurt, from the review and the risky steps)

**Read in this order** — <n> lines of code to read · <m> generated or docs, skip
| | Files | Lines |
|---|---|---|
| 1. <Logic> | `internal/account/service.go`, `email_change.go` | +180 |
| 2. <Interface> | `internal/account/httpapi/*` | +95 |
| 3. Tests | `*_test.go` | +137 |
| Skip | `internal/db/*` (generated), `specs/**` (docs) | +1,280 |

One commit per step — you can review them one at a time.
```

The reading order starts where the behavior is decided (the core logic), then the edges (interface, wiring), then the tests. Group by role, not by folder, with line counts from step 2.

**Folded part** — each in a `<details><summary>…</summary>` block, omitted when empty:
- **Acceptance criteria → tests** — `AC-n` from the use cases, each with the test that proves it.
- **Steps → commits** — each plan step with its commit sha.
- **Decisions** — ADRs created or relied on, one line each with a link, and the card's feature-level decisions.
- **Deploy notes** — step 4's migrations, config, dependencies and breaking changes. If there's a breaking change or a non-reversible migration, it also goes in *Needs your attention*.
- **Checks** — the acceptance run (what was walked in the running app, what's left to manual checks), the last review's verdict, findings marked won't-fix with the reason, any gate override.
- **How to test** — the commands, and a manual path through the main use case.
- **Out of scope** — from the card, so reviewers don't ask for it.

Link to the feature's `specs/features/…/F<nn>-<name>/` files rather than pasting them. Write in the language the project's PRs use (look at recent merged PRs if possible); default to the user's language.

**Guided tour** — draft up to 5 comments to leave on the diff once the PR is open, anchored to a line of the new code, in reading order: where to start, the key decision in the code and why, the permission or validation check, the tricky part, where the test proving the main criterion is. Each is 1–3 sentences, explains *why* (the diff already shows *what*), and points to the spec, use case or ADR when it helps. Not one per file: only where a reader would otherwise stop and wonder.

### 6. Approve, then publish

Show the final PR title, description (the visible part as it will read, the folded sections by title), the guided-tour comments with their `file:line`, the changelog entry and the target branch. Then ask with AskUserQuestion: "Push, open the PR and post the tour (Recommended)" / "Edit the description or the tour" / "Open the PR without the tour" / "Push only" / "Stop here".

On approval, commit the changelog entry if there is one, push the branch (`git push -u origin <branch>` — feature branches are created without an upstream), and open the PR with `gh pr create` (or the platform's CLI). No CLI available → give the user the title and description to paste.

Then post the guided tour, if approved, as **one** review of type *comment* — never *approve* or *request changes* — so it arrives as a single notification:

```bash
gh api repos/{owner}/{repo}/pulls/<n>/reviews --method POST --input tour.json
# tour.json: {"commit_id": "<head sha>", "event": "COMMENT",
#             "body": "Guided tour — read the comments in order (1/5 → 5/5).",
#             "comments": [{"path": "internal/account/service.go", "line": 88, "side": "RIGHT",
#                           "body": "1/5 — Start here: …"}]}
```

Lines must be on the right side of the diff (added or context lines); a comment the API rejects is moved to the nearest changed line or dropped, and said so. Write `tour.json` in a temporary folder, not in the repo.

### 7. Record

- Fill the `PR:` field in the header of `build-plan.md` (or the fix record), commit it on its own (`docs(specs): PR for <slug>`, or `chore(context): …` for a fix record) and push it — the push approval of step 6 covers it. A session on another branch must see the PR.
- Report the PR link in one line, then ask with AskUserQuestion: "Follow it to the merge with `/land` (Recommended)" — CI, review comments, merge, close-out — / "Stop here" (suggest `/remember` so the next session knows the feature is out for review).

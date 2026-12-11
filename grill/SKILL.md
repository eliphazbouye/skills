---
name: grill
description: Grill the user until no grey zone is left on WHAT to build and WHY — the problem, the users and their roles, what success looks like, the scenarios, the product rules (permissions, limits, lifecycles, what happens to dependent data), what's in and out, the constraints, and words hiding different meanings. Keeps a ledger of unknowns ranked by impact, asks at an adaptive pace (high-impact questions alone, related ones in themed rounds of up to 4, low-impact ones as a batch of defaults), reads free-text answers closely, digs into vague, contradictory or second-hand answers, sweeps permissions, lifecycles and consequences for gaps, checkpoints so it never drags, and writes as it goes so an interrupted interview resumes. Product only: technical choices are left to `architect`. Writes specs/01-spec.md + glossary + the roadmap's feature split for a new project, or a feature's brief.md, then hands off to `architect`. Use when a feature or project request is fuzzy, solution-shaped or under-specified, BEFORE design decisions — the default first step when a request just names a feature or product ("ajoute des notifications", "fais-moi une app de X", "build me a blog API") and specs/ holds no spec or brief for it, even when phrased as an order to build. Also whenever the user says "grill me", "ask me everything", "scope", "clarify this", "interview me", "cuisine-moi", "pose-moi toutes les questions", "cadrons le besoin", "cadrer", "clarifie", "lève les zones d'ombre", or "je sais pas trop ce que je veux".
---

# Grill

The failure this prevents: the request is "build a blog API" or "add notifications", and everyone — you, the user, the agent — fills the gaps with a different picture. Who can comment? What happens to a banned user's posts? Can an author delete their account, and what becomes of their articles? The design gets made, the code gets written, and the missing rule turns up at the demo, or in production. `architect` settles *how* to build; it assumes the *what* is clear. This skill makes it clear first.

The goal is not a requirements document. The goal is **a shared picture with no blind spot: every unknown that would change what gets built is answered, deliberately deferred, or deliberately excluded — and written down once, where `architect` will read it.**

## The rules

1. **Adaptive pace, always through AskUserQuestion.** Never a list of questions in prose.
   - **High-impact and constraining** (who the users are, the main boundary, a rule other answers depend on) → **alone** in its call, so its answer can reshape what comes next.
   - **Related, same theme** (comments: threading, edit rights, moderation, likes) → **one round of 2–4 questions** in a single call. A question whose options depend on another answer in the round waits for the next call.
   - **Low-impact** (a label, a limit with a sensible default) → never asked one by one: proposed as a **batch of defaults** at a checkpoint.
2. **Always recommend.** Each question offers 2–4 concrete answers, the likeliest first with "(Recommended)", each description saying what it implies for the product. Ground it in the code, the specs and earlier answers, not generic best practice. Each question in a round stands on its own: the user may see only the question dialog.
3. **Read every answer closely.** Free text ("Other") often carries more than the question asked: a new rule ("owner can edit or delete until 1 hour"), a correction, an objection, or a request about the process itself. Extract all of it. Shorthand or an answer you can read two ways ("fav 3") → restate your reading and confirm before building on it. An answer that conflicts with an option the user also picked, or with an earlier answer, is named and settled — never quietly resolved.
4. **Rank every unknown by impact.** **High** — the answer changes what gets built. **Low** — a detail with a sensible default.
5. **Dig until it's concrete.** An answer is settled when two people would build the same thing from it. Vague words ("simple", "secure", "users", "like Notion") get a follow-up: a real example, a number, the exact case.
6. **Know who said it.** Every answer carries its source: **user**, **on behalf of <role>** (second-hand → `[unverified]` until that person confirms), **code** / **specs** (with the path).
7. **Don't ask what you can find.** If the code, `specs/`, `context/` or an earlier answer settles it, record it with its source and move on.
8. **What, not how.** Stay on the problem, the users, the rules and behavior they'll see, the boundaries and the constraints. Technical choices (stack, auth mechanism, storage, libraries) belong to `architect`: record them as *Hints for architect*. A technical requirement the **user** states ("tokens only in cookies", "must run on our Postgres") is a **constraint**, recorded as such. A technical assumption the whole thing rests on is flagged *needs spike*.
9. **"I don't know" is an answer, not an end.** Offer the recommended answer (**defaulted**), deferral with an owner and a date (**deferred**), or cutting it (**out of scope**). Nothing stays open by accident.
10. **Write at milestones.** The draft exists from the first question, with the ledger inside. It's rewritten at every checkpoint and whenever the interview pauses, so an interruption loses at most one round.

## The ledger

In the draft's *Ledger* section, and shown at each checkpoint:

```
[open]       high  What happens to a banned user's comments?
[decided]    high  Only verified users can comment, like, favorite — user
[unverified] high  Legal needs a 30-day data export — on behalf of legal
[defaulted]  low   Comment length: 1–5000 characters
[deferred]   high  Wording of the deletion email — owner: support, before launch
[out]        high  Notifications
```

## Process

### 0. Locate, or resume

- Read `specs/` if it exists (`README.md`, `01-spec.md`, `02-glossary.md`, `05-roadmap.md`, the features index) and `context/memory.md`. A request that extends an existing feature works in its folder — the grey zones are then about the *change*.
- **A draft already exists** (`Status: draft`) → resumed interview. Show the ledger in a few lines ("18 settled, 4 open — next: what happens to a demoted author's posts"), continue at step 2. Never re-ask what it settles.
- **Where it goes:**
  - **A whole new project** → `specs/01-spec.md`. Terms go to `specs/02-glossary.md`, the feature split to `specs/05-roadmap.md` (step 5).
  - **A feature** → `specs/features/[M<n>-<milestone>/]F<nn>-<name>/brief.md`. Under `feature` or `endurance`, the folder's name and number are already chosen (you're in its worktree): keep them. Otherwise take the next number (`python3 <skills>/feature/scripts/wt.py next-id f`, or the highest in `specs/features/` + 1) and the milestone the roadmap gives it, and tell the user the slug (`f07-email-change`): it's what `/feature` takes. New terms go to `specs/02-glossary.md`. When the project spec exists, the brief cites its scenarios and rules (`spec S-3`) instead of copying them.
  - Missing folders or files are created from `architect/templates/` (`specs-readme.md`, `glossary.md`, `roadmap.md`); `architect` sets up the rest.
- **No `specs/` but substantial code** → offer: "Map the codebase first with `/map` (Recommended)" / "Grill now, map later". On an existing codebase, read the code the request touches first.

### 1. Restate, seed the ledger — or exit fast

**Restate** the request in two or three sentences, gaps included. **Solution-shaped** ("add a CSV export button")? Add *what problem does this solve?* as the first high-impact entry — once, with candidate problems as options; if the solution is the point, record it as a given.

**Seed the ledger** from these areas, high or low impact:

- **Problem** — what pain, for whom, what happens today, why now.
- **Users and roles** — who exactly, how many, who else is affected (admins, moderators, support, third parties), how someone gets or loses a role.
- **Success** — what "it works" looks like, and how we'll know.
- **Scenarios** — the main ones, walked through concretely, each with a real example.
- **The things it manages** — for each (a post, an order, a comment): what it contains (required, optional, formats, attachments, limits), who creates, reads, edits, deletes it, and when.
- **Lifecycles** — every status a thing can have: the transitions, who triggers them, what each status shows to whom.
- **Accounts** (when there are users) — sign-up, verification, login and logout, recovery, profile, changing email or password, closing an account.
- **Interactions** — comments, reactions, sharing, notifications: who may, on what, how often.
- **Moderation and administration** — reporting, review queues, bans and suspensions, role changes, and their effects.
- **Finding things** — listing, filters, search, sorting, pagination, what's public and what's private.
- **Boundaries** — in, explicitly out, the smallest version worth shipping.
- **Edge behavior the user will see** — empty, too much, wrong input, no permission, deleted meanwhile, two people at once.
- **Data** — what comes in and goes out, who owns it, what must never be lost or leaked, privacy and legal duties (consent, deletion, retention).
- **Constraints** — deadline, budget, imposed tech, compliance, languages, accessibility, existing systems.
- **Vocabulary** — words that could mean two things ("account", "active", "archive").

**Reality check.** A request that presupposes something missing ("add a logout link" in an app with no auth) is a high-impact entry.

**Fast exit.** No high-impact entry → say so and ask: "Skip to `/architect` — the need is clear (Recommended)" / "Grill it anyway". On a skip, write nothing; pass the low-impact defaults to `architect` as hints.

Otherwise **write the draft** from `templates/brief.md` (`Status: draft`, the restatement as *Problem*, the ledger), in the user's language, show the restatement and the ledger, and start.

### 2. Interview

Take the open high-impact entries that constrain the most others first (problem, users and roles, boundaries); then work theme by theme. For each call (rule 1), read the answers (rule 3):

- **Specific enough?** If not, a follow-up on that point.
- **New unknowns?** Into the ledger, with their impact.
- **Settles other entries?** Resolve them too, and say so.
- **Second-hand, or resting on a technical unknown?** `[unverified]`, with *on behalf of <role>* or *needs spike*.
- **About the process** ("ask me the rest with the question tool", "stop asking about X")? Follow it from now on.

Useful probes: "Give me a real example — the last time this happened?" · "What should happen when <edge case>?" · "If we shipped only X, would it be useful?" · "When you say <word>, do you mean A or B?"

### 3. Checkpoint

Every 3 calls — and at once if answers get short or impatient — rewrite the draft, show the ledger compactly (counts per status, open high-impact entries by name), and ask:

- "Continue — <n> high-impact left (Recommended)"
- "Take your defaults for the <m> low-impact details" — then list the proposed defaults and let the user correct any in one reply; record them as **defaulted**
- "Pause here — resume later" — the draft holds everything; suggest `/remember` and stop

If the session ends between checkpoints, rewrite the draft first.

### 4. Sweep for gaps

When no high-impact entry is open, sweep the answers yourself — this is where interviews usually leak. Each gap found goes back into the ledger and is asked in one last round:

- **Permissions** — fill the role × action table. Every empty cell is a question.
- **Lifecycles** — every state reachable, every transition owned, every state's visibility decided.
- **Consequences** — for every action that removes, hides, blocks or changes something (delete, ban, demote, expire, unpublish, close an account): what happens to everything that depends on it? Each new action the answers introduced gets the same question.
- **Collisions** — two answers that can't both hold ("edits allowed for 1 hour" and "edit anytime"), a rule that names a role or state nobody defined.
- **Numbers** — every limit, window and threshold is a number.

Then ask one open question: "Is anything missing?" — "Nothing — it's complete (Recommended)" / "A scenario we didn't cover" / "A constraint we didn't mention" / "Someone else should be consulted" (adds them to *To ask others*).

### 5. Project mode: split into features

For a whole project only. Propose the features in build order, grouped into milestones (each milestone one user-visible result): per feature, one line (what it delivers, which scenarios), its dependencies; the first one is the smallest that delivers a real scenario end to end. Product slices, not technical layers. Confirm ("This split and order (Recommended)" / "Change the split" / "Change the order"), then write it to `specs/05-roadmap.md` (milestones and features tables, status ⬜, links filled in later by `architect`).

### 6. Play back and confirm

Present the result condensed (omit empty sections; under ~15 lines for a small feature): problem, users and roles, success, scenarios, the rules by area with the permission table, scope, constraints, assumptions with their status, to ask others, deferred items, the feature split (project mode), hints for architect.

Confirm: "Correct — finalize (Recommended)" / "Something is wrong or missing" / "Change the scope". On a correction, fix it (reopen entries if needed) and play back again.

### 7. Finalize

Rewrite in final form: `Status: final`, the *Ledger* removed (everything lives in its section), a line in *Revisions*. Terms go to `specs/02-glossary.md`, one row each, never copied into the spec. Under `feature` or `endurance`, commit on its own (`docs(specs): spec for <project>` / `docs(specs): brief for <slug>`) — at checkpoints for the draft, and when final. Deferred items that block building also go to the *Open questions* of the feature's `build-plan.md` if one exists. Don't write use cases, ADRs or the architecture: that's `architect`'s job.

### 8. Hand off

Report in one line what was written where. List the `[unverified]` answers and who to ask. Then:

- **Feature:** "Design it now with `/architect` (Recommended)" / "Settle a *needs spike* assumption first with `/spike`" (only if there is one) / "Stop here".
- **Project:** "Write the architecture and every feature's use cases with `/architect` (Recommended)" / "Stop here".

On `/architect`, follow that skill: it reads the spec or brief as settled ground. On "Stop here", suggest `/remember`.

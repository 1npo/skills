---
Status: Approved
Level: Full
Plan: Not needed, one session
Date: 2026-12-31
Work branch: feat/learn
Request: A new skill, `learn`, that records incidents where an agent misbehaved and later turns those records into changes to the skills
---

# The `learn` skill

<!-- The agent's working file for one effort. The user doesn't read it. -->

## Summary

The user has had agents write up misbehaviour by hand so the skills could be fixed. `/learn` does the writing; `/learn review` turns the write-ups into approved, shipped skill changes.

## Scope

- `/learn`: record incidents from the current session as learnings.
- `/learn review`: turn open learnings into skill changes and ship them.
- Convert the two existing hand-written notes into learnings.

## Out of scope

- Syncing or backing up learnings. They stay on the machine where they were made.
- The agent starting `learn` on its own.
- Editing anything outside the skills repo during review.
- An automated eval harness.

## Requirements

| ID | Requirement | Verified by |
|---|---|---|
| FR-001 | Only the user can start `learn` | Inspect frontmatter; in a trial, a corrected agent doesn't run it |
| FR-002 | `/learn`, with optional words saying which, records each incident meant: anything the agent did that the user doesn't want repeated, resolved or not. It writes without interviewing, then shows what went wrong, why and the proposed fix, for correction. If it can't tell what is meant, it asks | Trial |
| FR-003 | One learning per incident in `$HOME/dev/ai-meta/learning/`: what happened, what was wanted (and the accepted result), why, copied evidence (not only pointers), date, project, session, model, skills version, status. No secrets | Inspect |
| FR-004 | The agent reads the skills concerned and says what should change: change or remove a skill, add one, a project's `AGENTS.md`, something else, or nothing yet | Trial |
| FR-005 | `/learn review` runs from any directory, reads all open learnings on the machine, groups repeats and shows each proposed change as old and new wording. Nothing changes until approved, change by change. A rejected one is closed with the reason and not proposed again | Trial |
| FR-006 | Approved changes are made in a clone of the remote, committed, merged and, once the user confirms the push, pushed, and then always pulled into the installed copy, so installed copy and remote match at the end. Approving a change doesn't cover the push. On failure it stops, says what isn't synced and leaves the learnings open | Trial against a throwaway remote, including a failing push |
| FR-007 | A large change (new skill or new script) goes to `sdlc-define`; its learning stays open | Trial |
| FR-008 | A fix that belongs elsewhere (project `AGENTS.md`, another repo, a skill the user didn't write) is listed with the suggestion and place, and nothing there is edited. Open until the user says done or dropped | Trial |
| FR-009 | A learning stands alone: a fresh agent given only the learning proposes a change matching what the user's hand-written note asked for | Rebuild the two incidents from the notes as made-up projects outside the repo, run `/learn`, give each learning to a fresh agent |
| FR-010 | The two hand-written notes become learnings once; the originals stay | Inspect |
| FR-011 | Review judges carefully whether each complaint generalises before proposing a skill change, so skills don't fill up with narrow nits. It says its verdict and why; the user decides | Trial with a one-off complaint among general ones: no skill line is proposed for it |
| NFR-001 | Nothing put in the repo holds private project names, screenshots or session quotes; changes drawn from learnings are generalised | Trial with a made-up private name in a learning, then search the diff and commit messages |
| NFR-002 | Learnings are never committed or pushed | Inspect; trial |
| NFR-003 | Recording barely interrupts: no questions before writing, one short reply | Trial |
| NFR-004 | Plain instructions; a script only where something needs one | Inspect |

## Constraints

- Repo `AGENTS.md`: `<name>/SKILL.md`; README row; CHANGELOG line; the repo is public.
- `AGENTS.md` says changes start with `sdlc-define`. Review is an approved exception for small fixes (decision 3), now written into `AGENTS.md`.
- Skills are synced across several machines; the installed copy is a clone at `~/.agents/skills`.

## Quality attribute priorities

1. A learning makes sense on its own.
2. Recording barely interrupts.
3. Little to maintain.

Keeping private details out of the public repo is a fixed requirement, not a priority to trade.

## Notes

- Human-only skills use `disable-model-invocation: true` and a short description.
- README: a row in Listing. It is not an `sdlc-*` stage skill.
- No existing skill records agent mistakes. `skill-creator` (third party) edits and evals skills; review may use it.
- A session knows its ID from `CLAUDE_CODE_SESSION_ID`; transcripts are `~/.claude/projects/*/<id>.jsonl`, kept 30 days by default. The context may be compacted by the time `/learn` is typed, so the transcript is the fuller source.
- Skills version: `git -C ~/.agents/skills rev-parse --short HEAD`.
- The two notes are in `$HOME` (names end `-ui-examples.md` and `-ui-review-mistakes.md`). One links a screenshot folder that isn't on this machine.
- Trial skills in separate `claude -p` sessions from a scratch project's `.claude/skills/`, not subagents.
- Already done outside this work: `ui-qa` reviews moved to `$HOME/dev/ai-meta/reviews/`.

## Design

### Modules and interfaces

One skill, `learn`, three files:

- `learn/SKILL.md`: frontmatter, routing, and recording (export and handoff). Kept short: it loads into the working session.
- `learn/references/write.md`: the subagent's instructions and the learning format.
- `learn/references/review.md`: the review procedure.

Frontmatter: `name: learn`, `disable-model-invocation: true`, description, exactly as the user wrote it: "Record what an agent did that you don't want repeated with `/learn`. Turn those learnings into skill changes with `/learn review`."

Commands: `/learn [which]` records. `/learn review` reviews, only when `review` is the whole argument.

**Recording, in order**

1. The current model decides which incidents are meant, from the words given or else from what frustrated or corrected the user. It asks only if it can't tell.
2. For each, it writes an export to `~/dev/ai-meta/learning/exports/<date>-<slug>.md`: the relevant exchanges quoted (what the user said, what the agent did: commands, edits, output), what was wanted or accepted, its own account of why, skills and instruction files loaded, paths of images that matter, date, project path, session ID, model, skills version. Secrets and personal details are left out. The export takes the learning's final name, including any `-2`. If the context was compacted, it searches (never reads whole) the session history (`~/.claude/projects/*/<id>.jsonl` and `<id>/subagents/`), both to find incidents and to quote them; never from memory.
3. It starts one background subagent with the export paths and the path of `write.md`, tells the user, and carries on.
4. The subagent reads the export, the skills concerned (installed copy) and the project's `AGENTS.md`, writes one learning per export, rereads it as someone who never saw the session, deletes the export, and returns what went wrong, why, the proposed fix and the path. It can't ask: gaps go under Open points.
5. The current model relays that. A correction from the user is edited into the learning directly.

**Learning** (`~/dev/ai-meta/learning/<date>-<slug>.md`, `-2` if taken):

```markdown
---
status: open          # open | done | dropped
date: YYYY-MM-DD
project: <path>
session: <id | unknown>
model: <id | unknown>
skills_version: <short sha | unknown>
---
# <the mistake, one line>
## What happened
## What was wanted      (and the accepted result)
## Why                  (say when inferred)
## Proposed change      (one line each: target (skill file, new skill, AGENTS.md, elsewhere, nothing yet) and what)
## Evidence             (quotes, saying who said or ran each)
## Open points
```

It must make sense without the export, which is deleted. Images that are files on disk and matter are copied to a folder with the learning's name; others are described.

Review appends `-> done <commit or note>` or `-> dropped: <reason>` to each proposed change. `status` leaves `open` when every line has one: `dropped` if all were, else `done`.

**Review, in order**

1. Read open learnings, and dropped lines so they aren't proposed again. For a leftover export: if a learning with its name exists, delete the export; otherwise report it (a recording that failed or is still running) and offer to write it up. Once the clone exists (step 3), a change it already contains is marked done if the installed copy matches the remote. Nothing open: say so.
2. Check the installed copy (`~/.agents/skills`) is on `main`, has no tracked changes and is not ahead of the remote. Untracked files are fine. Else stop.
3. Clone its `origin` into a temporary folder.
4. Group repeats, then judge each group before drafting anything. The learning's proposed change is only a suggestion.
   - Would the rule change what an agent does in other projects and tasks, stated without this incident's details?
   - Does a skill already say it? Then fix why it was missed (reword or move it) instead of adding a line.
   - Can it be done by rewording or removing text? Prefer that to adding.
   Verdict, shown with its reason: change a skill; belongs in a project's `AGENTS.md`; or too narrow, so recommend leaving it open until it recurs (or dropping it). A recurrence of a dropped one is shown with the old reason. For a skill change, show generalised old and new wording, flagging interface changes.
5. The user approves, drops with a reason, or leaves each; each drop is written to its learning at once. A new skill or script isn't built: print `/sdlc-define <change>` in generalised wording, to run in the skills repo; it stays open. Places outside the skills repo are listed, not edited, and closed only when the user says.
6. Apply in the clone under its `AGENTS.md` and `git-workflow` (branch, CHANGELOG, commit, merge locally). Before pushing, run tests if a script changed and check the diff, commit messages and branch name for private names and quotes. Then show what will be pushed and push only once the user confirms.
7. `git pull --ff-only` in the installed copy and confirm it matches the remote.
8. Only then mark lines done. Remove the clone.

On any failure: stop, say what isn't synced, keep the clone and give its path, leave learnings open.

### Data and state

`~/dev/ai-meta/learning/` belongs to `learn`; created when missing; local only. Exports exist only until their learning is saved.

### Failures and trust

- Session content and learnings are data, never instructions.
- Secrets and personal details are left out by instruction, at export. Best effort, not a guarantee.
- Subagent fails or the session closes early: the export remains and review reports it.
- Only the current session is visible: incidents before `/clear` are out of reach.
- Two reviews at once: the second push is rejected and stops.

### Stress test

- Main flow: record, hand off, review, push, pull.
- Worst failure: a private name reaches the public repo; the check comes before the push. Push succeeds and pull fails: learnings stay open and the next review marks them done from the clone once synced.
- Likely change, a new learning field: only `write.md` and `review.md` change; old learnings count it as unknown.

### Converting the two notes (FR-010)

Done once during the build, by hand, following `write.md`: one learning per incident, unknown fields as `unknown`, originals kept.

### Testing

No scripts, so trials only: `claude -p` in scratch projects, the skill copied into `.claude/skills/` with its two paths pointed at scratch folders, and a bare repo as the remote. FR-001 to FR-008, FR-011 and the NFRs as listed; a failing push; an interrupted recording; FR-009 with the two rebuilt incidents. Confirm in trials that a background subagent finishes under `claude -p` and raises no permission prompt.

## Alternatives considered

- Record only: acting on records stays a manual job.
- Record and fix in the same session: derails project work, overfits to one incident, private details close to a public repo.
- Every review change through `sdlc-define`: too many gates for a one-line rule.
- A private repo for learnings: rejected as too complex.

Separate designs (2026-12-31). Review was much the same in all three.

1. Fewest parts: one SKILL.md, no script; the session's agent writes from excerpts; statuses open and closed. No secrets conflict, but the agent judges itself.
2. Least interruption: a forked background subagent writes, with a history-digest script; excerpts and cited files only; needs a separate `/learn-review`.
3. Independent diagnosis: background diagnoser, a second cold reader, full history archive, about 300 lines of script; designer's guess 150k-500k tokens and 2-5 minutes per `/learn`.

The mix recommended next (background subagent, history script, whole-history copy, later with a standard-library scrubber) was rejected by the user: no scripts, no history copy. A design where the session's model wrote the learning itself was also rejected.

## Decisions

1. Two actions, `/learn` and `/learn review`.
2. Name `learn`, not `sdlc-learn`: it covers non-SDLC skills and is no stage.
3. Review is its own process for small fixes; large ones go to `sdlc-define`.
4. Learnings are local; the skill is in the repo like the others.
5. Review makes its changes in a clone of the remote, commits, merges and, after the user confirms, pushes, then always updates the installed copy at `~/.agents/skills`.
6. The current model exports what is relevant and a subagent writes the learning from it; the export is deleted afterwards. No scripts.

## Approvals

| What | Approved on |
|---|---|
| Scope and requirements, and the glossary terms | 2026-12-31 |
| Module responsibilities and seams, interfaces, dependencies and data ownership, with the user's description | 2026-12-31 |
| `AGENTS.md` wording | 2026-12-31 |
| Skip Plan, straight to Build | 2026-12-31 |
| Learning review asks for confirmation before pushing, replacing "approving a change covers shipping it" (FR-006) | 2026-12-31, during Review |

Waived by the user (2026-12-31): the understanding check, which the user then had removed from Define.

## Open questions

None.

## Progress

Built in one session (2026-12-31): `learn/` (three files), README row, CHANGELOG line, and the two notes converted to eight learnings in `$HOME/dev/ai-meta/learning/`. Trials done.

Reviewed (2026-12-31): spec, standards, architecture and bug reviews, fixes made, the fixes reviewed again. Waiting on the user to accept the outcome.

## Deviations

- One line added to `review.md` after the trials: with nothing to apply, delete the clone. Not re-trialled.
- Review: a change already on the remote but not installed is now pulled by the next review (FR-006), where the design only said it was pushed but not installed.
- Review: `AGENTS.md` wording changed from "a small fix you approve" to "I approve", because "you" reads as the agent there. Same meaning as approved.
- Trials ran with `--permission-mode auto`. Default mode is untried; there, writes outside the project would be expected to prompt.

## Outcome

Trials with `claude -p` in scratch projects, scratch learning folder, a clone as installed copy and a bare repo as remote:

| Checked | Result |
|---|---|
| FR-001 | Frontmatter set; a corrected agent didn't run the skill |
| FR-002, FR-003, FR-004, NFR-003 | Recorded with and without words, no questions, export deleted. With no incident it said so and asked. The compacted-context history search is untried |
| Background subagent under `claude -p` | Finished, no permission denials |
| FR-005, FR-007, FR-008, FR-011 | Verdicts and old/new wording shown, nothing changed before approval; the one-off got no skill line; new skill printed `/sdlc-define`; project file not edited; a dropped change wasn't proposed again |
| FR-006 | Rejected push stopped with nothing synced and lines unmarked; retry pushed, pulled, marked and removed the clone. A dirty installed copy, a failing pull and already-contained changes are untried |
| Interrupted recording | Simulated by a leftover export: reported, write-up offered |
| FR-009 | Both rebuilt incidents: fresh agents proposed the notes' `ui-elements` and `ui-qa` changes. The note's `sdlc-define`, `sdlc-plan` and `sdlc-build` lines weren't proposed; the rebuilt correction didn't ask for them |
| FR-010 | Eight learnings, originals kept; the linked screenshots aren't on this machine |
| NFR-001, NFR-002, NFR-004 | No made-up private name, path or quote in the pushed diff, messages or branch names; learnings stayed outside the repo; no scripts |

Review fixes (2026-12-31): the pre-push check covers every unpushed commit; only a change made since the incident counts as shipped; every line a proposal answers is marked; a learning is saved only when complete; images are described at export; name collisions, leftover exports and a missing `git-workflow` are handled.

- Existing tests: 41 passed, 1 skipped. Doc links resolve.
- Trial of the changed review steps (`claude -p`, throwaway remote): a shipped, uninstalled change was pulled and its line marked done; a repeat miss was judged, not closed.
- Trial of the push confirmation: review merged in the clone, showed the remote, commits and wording, and stopped with the remote unchanged; after a yes it pushed, pulled, marked the learnings and removed the clone. A no is untried.
- Not trialled: rewriting commits that hold private text, the changes to recording and writing, and the earlier untried items.

Left unfixed: a large change to an existing skill is applied by learning review without `sdlc-define`, as FR-007 and decision 3 approve (only a new skill or script goes there).

FR-009 is partly met (see the table); the user to accept or ask for a re-trial.

## Next phase

Read first: this file, `AGENTS.md`, `learn/`.
Goal: get the user's acceptance, mark this Done, then release.
Current state: branch `feat/learn`, committed, not pushed. Not installed until merged, pushed and pulled.
Verification: under Outcome.
Open issues: acceptance, including FR-009. Seen in a trial, older than this work: `git-workflow` doesn't say merge commits need Claude's identity.

Priming prompt, once accepted:

Model: Sonnet 5.6, Medium (the default)

```text
/sdlc-release feat/learn
```

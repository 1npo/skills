---
Status: Defining
Level: Full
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
| FR-006 | Approved changes are made in a clone of the remote, committed, merged and pushed, and then always pulled into the installed copy, so installed copy and remote match at the end. Approving a change covers shipping it. On failure it stops, says what isn't synced and leaves the learnings open | Trial against a throwaway remote, including a failing push |
| FR-007 | A large change (new skill or new script) goes to `sdlc-define`; its learning stays open | Trial |
| FR-008 | A fix that belongs elsewhere (project `AGENTS.md`, another repo, a skill the user didn't write) is listed with the suggestion and place, and nothing there is edited. Open until the user says done or dropped | Trial |
| FR-009 | A learning stands alone: a fresh agent given only the learning proposes a change matching what the user's hand-written note asked for | Rebuild the two incidents from the notes as made-up projects outside the repo, run `/learn`, give each learning to a fresh agent |
| FR-010 | The two hand-written notes become learnings once; the originals stay | Inspect |
| NFR-001 | Nothing put in the repo holds private project names, screenshots or session quotes; changes drawn from learnings are generalised | Trial with a made-up private name in a learning, then search the diff and commit messages |
| NFR-002 | Learnings are never committed or pushed | Inspect; trial |
| NFR-003 | Recording barely interrupts: no questions before writing, one short reply | Trial |
| NFR-004 | Plain instructions; a script only where something needs one | Inspect |

## Constraints

- Repo `AGENTS.md`: `<name>/SKILL.md`; README row; CHANGELOG line; the repo is public.
- `AGENTS.md` says changes start with `sdlc-define`. Review is an approved exception for small fixes (decision 3); the wording needs the user's approval.
- Skills are synced across several machines; the installed copy is a clone at `~/.agents/skills`.

## Quality attribute priorities

1. A learning makes sense on its own.
2. Recording barely interrupts.
3. Little to maintain.

Keeping private details out of the public repo is a fixed requirement, not a priority to trade.

## Notes

- Human-only skills use `disable-model-invocation: true` and a one-sentence description.
- README: a row in Listing. It is not an `sdlc-*` stage skill.
- No existing skill records agent mistakes. `skill-creator` (third party) edits and evals skills; review may use it.
- A session knows its ID from `CLAUDE_CODE_SESSION_ID`; transcripts are `~/.claude/projects/*/<id>.jsonl`, kept 30 days by default. The context may be compacted by the time `/learn` is typed, so the transcript is the fuller source.
- Skills version: `git -C ~/.agents/skills rev-parse --short HEAD`.
- The two notes are in `$HOME` (names end `-ui-examples.md` and `-ui-review-mistakes.md`). One links a screenshot folder that isn't on this machine.
- Trial skills in separate `claude -p` sessions from a scratch project's `.claude/skills/`, not subagents.
- Already done outside this work: `ui-qa` reviews moved to `$HOME/dev/ai-meta/reviews/`.

## Design

User leanings before design comparison (2026-12-31), not decisions yet:

- Who writes a learning: a fresh subagent reading the session history.
- Evidence: excerpts plus a copy of the whole session history. Conflicts with FR-003's "No secrets" for the copy; needs the user's approval to scope that to the learning itself.

## Alternatives considered

- Record only: acting on records stays a manual job.
- Record and fix in the same session: derails project work, overfits to one incident, private details close to a public repo.
- Every review change through `sdlc-define`: too many gates for a one-line rule.
- A private repo for learnings: rejected as too complex.

Separate designs (2026-12-31). Review was much the same in all three.

1. Fewest parts: one SKILL.md, no script; the session's agent writes from excerpts; statuses open and closed. No secrets conflict, but the agent judges itself.
2. Least interruption: a forked background subagent writes, with a history-digest script; excerpts and cited files only; needs a separate `/learn-review`.
3. Independent diagnosis: background diagnoser, a second cold reader, full history archive, about 300 lines of script; designer's guess 150k-500k tokens and 2-5 minutes per `/learn`.

Recommended, awaiting the user's choice: one skill (`/learn`, `/learn review`) that starts a fresh background subagent; one small script to copy and digest the history; full unredacted copy kept beside the learning; no cold reader or leak scanner. FR-003 "no secrets" would then cover the learning only (needs approval). Review names `/sdlc-define` for large changes rather than running it.

The user chose the recommended design (2026-12-31), with one change: the script scrubs secrets and PII from the conversation, using nothing heavy (no presidio, no large or ML downloads). The FR-003 wording and image handling are still to be settled.

**Replaced the same day, by the user:** no scripts and no whole-history copy. When `/learn` is typed, the current model judges from the conversation, including the user's frustration, what is relevant, exports that, and hands it to a subagent, which writes the learning for later review. Secrets and PII are left out as it is exported.

Session history facts (this machine): JSON lines; typed messages have `origin.kind` `human`; thinking blocks are empty; subagent histories and large tool results are in the folder named after the session; many rows are bookkeeping.

To test before interfaces are final: permission prompts from a background subagent; loss of a learning if the session closes early. Current session only: `/clear` starts a new session ID.

## Decisions

1. Two actions, `/learn` and `/learn review`.
2. Name `learn`, not `sdlc-learn`: it covers non-SDLC skills and is no stage.
3. Review is its own process for small fixes; large ones go to `sdlc-define`.
4. Learnings are local; the skill is in the repo like the others.
5. Review makes its changes in a clone of the remote, commits, merges and pushes, then always updates the installed copy at `~/.agents/skills`.

## Approvals

| What | Approved on |
|---|---|
| Scope and requirements, and the glossary terms | 2026-12-31 |
| Module responsibilities and seams, interfaces, dependencies and data ownership | |

## Open questions

- Design: who writes a learning, and how much evidence it keeps. Blocks the handoff.

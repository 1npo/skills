# Phases and handoffs

How work moves from one session to the next.

## Fresh sessions

Planning always happens in a new session. This tests whether the docs stand on their own. If the planner finds a decision missing or contradictory, it asks you and, with your approval, fixes the doc where the answer belongs, instead of guessing or putting the answer in a prompt.

## Priming prompts

Every phase ends with a priming prompt ([template](../assets/handoff-prompt.md)):

- **one sentence**, ready to copy and paste, that names the phase and what it acts on: a file, a work folder, a branch or a change;
- **starting with the next stage's command**, where there is one;
- with the **model** for that next phase and why ([model-policy.md](model-policy.md)).

| After | The prompt |
|---|---|
| Define | `/sdlc-plan <work>/design.md` |
| Plan, or a build session with more to follow | `/sdlc-build session <n> of <work>/plan.md` |
| The last build session | `/sdlc-review <work>` |
| Review | `/sdlc-release <work branch>` |
| Maintain or a health check, when a software change is needed | `/sdlc-define <the change>` |

`<work>` is the effort's folder under `docs/work/`.

You select the model when you start the session. Naming it doesn't switch it.

- A blocked or incomplete phase hands off **the same work**, not the next phase.
- The last phase says no further prompt is needed.
- A change that needs no work folder is finished in the session that starts it, so it has no handoff.

## What goes in the file, not the prompt

The file the sentence points to holds what to read, the goal, the current state, how to verify and the open issues.

It also holds any team exceptions that apply ([team-processes.md](team-processes.md)), so a new session doesn't depend on a stored project record. If no file can hold this information, it goes in the prompt after the sentence.

## Plans split into phases

A plan with more than one build session is written so that the one sentence is enough to start any of them.

- Give each phase its own heading, `## Session <n>: <title>`, and use the same name everywhere.
- Say which sessions are independent and can run in parallel, and who combines their branches and when.
- Make each phase section self-contained:
  - what to read first, and which skills to load;
  - numbered steps, with any order that matters;
  - the deliverables, and how each is checked;
  - the cut line: what to drop or defer if the session runs out of room;
  - the acceptance criteria;
  - the branch and commit steps.
- Write it as ordinary plan text, not as a block to paste. Don't create separate prompt files or clipboard scripts.
- Put anything every phase shares, such as conventions and constraints, once near the top, and have each phase read it.
- Each phase starts by checking what earlier phases recorded or cut (git log, changelog, the plan) and picks up work moved to it.
- Each phase writes its results (decisions, deviations, what was cut) back into the plan under its heading.

Any request to write such a plan asks for this layout, either in the sentence or in the file it points to.

---
name: sdlc-review
description: Review finished work against its plan file in docs/work/plans/ (spec, standards, architecture and bugs), fix what it finds, reconcile the docs and show the user the outcome. Use after the build of work recorded in docs/work/plans/ is finished. Not for only hunting bugs in a diff, which is code-review.
---

# Review

The procedure is [review.md](references/review.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`. If it is missing or fails to load, **stop** and name it.
2. Read [review.md](references/review.md) in full, and `sdlc`'s vocabulary, design principles, change protocol, project documentation standard, handoffs, model policy and handoff template.
3. If this file, `review.md` or an `sdlc` document disagree, **stop** and report both passages.

## Assessing

- If this session built the work, say that review needs a new session and give the prompt for it.
- Run the project's checks first. Load the language and testing skills that apply, `documentation`, and `ui-elements` when the work changes UI; give them to the standards reviewer and use them when fixing.
- When the work changes UI, load `ui-qa` too and follow it yourself when fixing and reporting. Reviewers don't get it: it changes what it judges.
- Start three subagents at once, each with a fresh context: **spec**, **standards** and **architecture**. Give each the plan file, the base and work branches, and only the documents and skills for its direction. Don't give them your opinion of the work.
- Call the Skill tool with `code-review` on the work branch for bugs. Don't ask for `max` or `ultra` unless the user does. Its findings are for you to act on: whatever it says about reporting them, don't show them to the user or pass them to `ReportFindings`.
- Verify each finding against the code before acting on it, and merge duplicates.

## Fixing and reporting

- When a changed part needs another review, send it to a fresh subagent.
- Commit following `git-workflow`.
- Show no code at any point: not in the report, a question or a progress note.
- After the report, end your turn and wait.
- Once the user accepts and the work is Done, the priming prompt is the last thing in your reply.

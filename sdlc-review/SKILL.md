---
name: sdlc-review
description: Review finished work from a docs/work/ folder against its design and plan (spec, standards, architecture and bugs), then fix what the user approves and reconcile the docs. Use after the last build session of planned work. Not for only hunting bugs in a diff, which is code-review.
---

# Review

The procedure is [review.md](references/review.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`. If it is missing or fails to load, **stop** and name it.
2. Read [review.md](references/review.md) in full, and `sdlc`'s team processes (if one applies), vocabulary, design principles, change protocol, project documentation standard, lifecycle, handoffs, model policy and handoff template.
3. If this file, `review.md` or an `sdlc` document disagree, **stop** and report both passages.

## Assessing

- If this session built the work, say that review needs a new session and give the prompt for it.
- Run the project's checks first. Load the language and testing skills that apply, and `documentation`; give them to the standards reviewer and use them when fixing.
- Start three subagents at once, each with a fresh context: **spec**, **standards** and **architecture**. Give each the work folder, the base and work branches, and only the documents and skills for its direction. Don't give them your opinion of the work.
- Call the Skill tool with `code-review` on the work branch for bugs. Don't ask for `max` or `ultra` unless the user does.
- Verify each finding against the code before reporting it, and merge duplicates.

## Reporting and fixing

- Report the findings most serious first, each with an ID, then end your turn.
- After approval, send the changed parts back to a fresh subagent when they need another review.
- Commit following `git-workflow`.
- The priming prompt is the last thing in your reply.

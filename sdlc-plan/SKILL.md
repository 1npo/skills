---
name: sdlc-plan
description: Turn an approved design.md into an approved delivery plan, plan.md, with slices, sessions that can run in parallel and a priming prompt for the first build session. Use when work defined with sdlc-define is ready to plan, such as a docs/work/ design.md with status Approved. Not for defining a change or for building one.
---

# Plan

The procedure is [plan.md](references/plan.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`. If it is missing or fails to load, **stop** and name it.
2. Read [plan.md](references/plan.md) in full, and `sdlc`'s team processes (if one applies), vocabulary, project documentation standard, handoffs, model policy, plan template and handoff template.
3. If this file, `plan.md` or an `sdlc` document disagree, **stop** and report both passages.

## Running the procedure

- If no `design.md` was named, look in `docs/work/` for approved work without a plan, and confirm which one.
- Send subagents to read the code. Keep their conclusions, not file dumps.
- Ask the delivery round in the question format of `sdlc`'s grilling technique, then end your turn.
- Before marking sessions independent, check which files and interfaces each would change.
- For approval, show the plan's slices and sessions in your reply, then end your turn.
- If there is no work branch yet, create it following `git-workflow`.
- The priming prompt is the last thing in your reply.

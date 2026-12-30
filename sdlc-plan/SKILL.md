---
name: sdlc-plan
description: Add an approved delivery plan to the plan file of a defined change, with slices, sessions that can run in parallel and a priming prompt for the first build session. Use when work defined with sdlc-define is ready to plan, such as a file in docs/work/plans/ with status Approved. Not for defining a change or for building one.
---

# Plan

The procedure is [plan.md](references/plan.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`. If it is missing or fails to load, **stop** and name it.
2. Read [plan.md](references/plan.md) in full, and `sdlc`'s vocabulary, project documentation standard, handoffs, model policy, plan template and handoff template.
3. If this file, `plan.md` or an `sdlc` document disagree, **stop** and report both passages.

## Running the procedure

- If no plan file was named, look in `docs/work/plans/` for one with status Approved and `Plan: Needed`, and confirm which one.
- Send subagents to read the code. Keep their conclusions, not file dumps.
- Ask the delivery round in the question format of `sdlc`'s grilling technique, then end your turn.
- Before marking sessions independent, check which files and interfaces each would change.
- For approval, show the plan's slices and sessions in your reply, then end your turn.
- If there is no work branch yet, create it following `git-workflow`.
- The priming prompt is the last thing in your reply.

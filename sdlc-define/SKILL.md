---
name: sdlc-define
description: Define a change before building it - requirements, design and interfaces, ending in a planning prompt. Use at the start of every change to a project, however small (a new project or app idea, a feature, a fix, a refactor, or "make the changes outlined in docs/requests/..."), before writing any code. Not for questions or investigation that change nothing, or for planning, building or reviewing work that is already defined.
---

# Define

The procedure is [define.md](references/define.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`.
2. Check that the `domain-modeling` skill is in your available skills.
3. If either is missing or fails to load, **stop**: name the missing skill and do nothing else. Don't work from memory of what it says.
4. Read [define.md](references/define.md) in full, and `sdlc`'s team processes (if one applies), vocabulary and project documentation standard.
5. If this file, `define.md` or an `sdlc` document disagree, **stop** and report both passages. Don't pick one.

## Running the procedure

Work through the parts and steps in order. Say which part you are starting. At each gate and each "you choose", end your turn and wait for the answer. A request to hurry or to "just build it" is not an approval: say what is still waiting on the user.

| Where | What to do |
|---|---|
| Part 1 | Look only. Create and edit nothing until the user confirms the level |
| Step 1.2 | Search `docs/work/` for a `design.md` that isn't Done, or the location the user names |
| Step 2.1 | Send subagents to survey. Keep their conclusions, not file dumps |
| Steps 2.4 and 2.7, and any other questioning | Use `sdlc`'s grilling technique |
| Step 2.5 onward | Call the Skill tool with `domain-modeling` when a term is new, vague or conflicting, and at step 3.14 |
| Part 3 | Read `sdlc`'s design principles and change protocol first |
| Step 3.3, Full | Follow [design-it-twice.md](references/design-it-twice.md) |
| Step 3.11 | Give a fresh-context subagent the design and docs, not your reasoning, and ask it to find flaws |
| Part 4 | Read `sdlc`'s handoffs, model policy and handoff template |

## Saving progress

From step 2.9, write to `design.md` after each approval, decision and round of answers, so an interrupted session loses little. Before then, nothing is saved.

## Stopping

- After Skip, say that Define is over and carry on with the change as ordinary work.
- After Light or Full, end with the planning prompt. Don't start planning or building, even if asked in the same session: give the prompt for a new one.

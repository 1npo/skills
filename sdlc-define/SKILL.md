---
name: sdlc-define
description: Define a change before building it - requirements, design and interfaces, ending in a prompt to plan or build it. Use at the start of every change to a project, however small (a new project or app idea, a feature, a fix, a refactor, or "make the changes outlined in docs/requests/..."), before writing any code. Not for questions or investigation that change nothing, or for planning, building or reviewing work that is already defined.
---

# Define

The procedure is [define.md](references/define.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`.
2. Check that the `domain-modeling` skill is in your available skills.
3. If either is missing or fails to load, **stop**: name the missing skill and do nothing else. Don't work from memory of what it says.
4. Read [define.md](references/define.md) in full, and `sdlc`'s vocabulary and project documentation standard.
5. If this file, `define.md` or an `sdlc` document disagree, **stop** and report both passages. Don't pick one.

## Running the procedure

Work through the parts and steps in order. Say which part you are starting. At each gate and each "you choose", end your turn and wait for the answer, saying what is waiting on the user.

| Where | What to do |
|---|---|
| Step 1.2 | Search `docs/work/plans/`, or the location the user names |
| Step 2.1 | Send subagents to survey. Keep their conclusions, not file dumps |
| Steps 2.4 and 2.6, and other interviews (not the check at 3.12) | Use `sdlc`'s grilling technique |
| Step 2.5 onward | Call the Skill tool with `domain-modeling` when a term is new, vague or conflicting |
| Step 2.9 | Give each version to its own subagent, in a worktree or scratch folder outside the main working tree. Say how to run each, then end your turn. Remove them once the requirements are approved |
| Part 3 | Read `sdlc`'s design principles and change protocol first |
| Step 3.3, Full | Follow [design-it-twice.md](references/design-it-twice.md) |
| Step 3.11 | Give a fresh-context subagent the plan file and docs, not your reasoning, and ask it to find flaws |
| Step 3.13 | Call the Skill tool with `ui-qa` and follow its "Look first" and "Before building" |
| Part 4 | Read `sdlc`'s handoffs, model policy and handoff template |

## Saving progress

Once the plan file exists (step 2.8), update it after each approval, decision and round of answers, so an interrupted session loses little.

## Stopping

- After Skip, say that Define is over.
- After Light or Full, the priming prompt is the last thing in your reply.

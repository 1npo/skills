# Build

Build implements an approved plan and verifies it, keeping docs synchronized. It ends with commits on a branch.

The shared rules it uses are in the `sdlc` skill: its lifecycle principles, change protocol, design principles, project documentation standard, team processes, handoffs and model policy. Team processes apply first.

## Inputs

- `plan.md`, with status Approved. Without an approved plan, say so and stop.
- The session's section of the plan, what it says to read, and what earlier sessions recorded.

## How far to go

The agent asks, unless your request already says:

- **One session**, with a report at the end. This is the usual choice.
- **Several sessions**, possibly in parallel, with one report after all of them.

## Running a session

1. Follow the approved plan, on its vertical slices.
2. Implement and verify together.
   - **Tests are required**, including at the agreed seams.
   - The order of tests and code is the agent's choice. Test-driven development isn't required.
3. Keep docs synchronized as you go. The change protocol says what needs your approval first.
4. Run the session's verification and check its acceptance criteria.
5. Record the results under the session's heading in the plan: decisions, deviations and anything cut. Update the plan's progress and next phase. For parallel sessions, whoever combines them does that.
6. Commit on the branch the plan names.

**Build doesn't bump, merge into `main` or push.** Those belong to Release.

## Several sessions

- Only sessions the plan marks independent run in parallel. The rest run in plan order.
- A session marked to run in parallel gets its own worktree and branch, started from the work branch, however it is started.
- Each parallel session writes only under its own heading in the plan.
- The finished branches are combined onto the work branch, by whoever and whenever the plan says, ready for Review. Run the checks again after combining.
- A session that needs an approval stops and waits. Independent sessions carry on, and the report says what is waiting.

## If the plan is wrong

Building can expose a bad plan, requirement or design. Stop, say what you found and take it back to the doc where it belongs, as the lifecycle principles describe for feedback.

## Hand off

Report what was built, how it was verified and anything waiting on you. Then give the priming prompt the handoffs document calls for.

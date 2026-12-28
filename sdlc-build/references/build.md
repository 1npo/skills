# Build

Build implements an approved design, by its plan if it has one, and verifies it, keeping docs synchronized. It ends with commits on a branch.

The shared rules it uses are in the `sdlc` skill: its change protocol, design principles, project documentation standard, handoffs and model policy.

## Inputs

- `design.md`, with status Approved, and either an approved plan in `plan.md` or `Plan: Not needed` in the design. Otherwise say so and stop.
- With a plan: the session's section, what it says to read, and what earlier sessions recorded.

## Without the Plan stage

The whole change is one session.

- If there is no work branch, create one following `git-workflow`, and commit the work folder and doc changes on it first.
- Verify every in-scope requirement and changed behavior as the design says.
- Record progress in `plan.md`, creating it from the template if it is missing.
- If it doesn't fit in one session, or the order of work needs agreeing, stop. Commit what is safe, set `Plan: Needed` and hand off to Plan.

## How far to go

The agent asks, unless your request already says:

- **One session**, with a report at the end. This is the usual choice.
- **Several sessions**, possibly in parallel, with one report after all of them.

## Running a session

1. Follow the approved plan and its vertical slices, or the design when there is no plan.
2. Implement and verify together.
   - **Tests are required**, including at the agreed seams.
   - The order of tests and code is the agent's choice. Test-driven development isn't required.
3. Keep docs synchronized as you go. The change protocol says what needs your approval first.
4. Run the session's verification and check its acceptance criteria.
5. Record the work as the handoffs document says under "Progress across sessions". Do it as you go, not only at the end.
6. Commit on the work branch, or the branch the plan names.

**Build doesn't bump, merge into `main` or push.** Those belong to Release.

## Finishing the build

When the last session is done and any parallel branches are combined, write the Outcome in `design.md`: a few lines on what was produced, how it was verified and where it departs from the design.

## Several sessions

- Only sessions the plan marks independent run in parallel. The rest run in plan order.
- A session marked to run in parallel gets its own worktree and branch, started from the work branch, however it is started.
- Each parallel session writes only under its own heading in the plan.
- The finished branches are combined onto the work branch, by whoever and whenever the plan says, ready for Review. Run the checks again after combining.
- A session that needs an approval stops and waits. Independent sessions carry on, and the report says what is waiting.

## If the plan is wrong

Building can expose a bad plan, requirement or design. Stop, say what you found and take it back to the doc where it belongs.

## Hand off

Report what was built, how it was verified and anything waiting on you. Then give the priming prompt the handoffs document calls for.

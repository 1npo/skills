# Review

Review assesses the finished work, fixes what it finds and reconciles the code with the docs. It ends with a branch that is ready to release.

The shared rules it uses are in the `sdlc` skill: its vocabulary, design principles, change protocol, project documentation standard, team processes and handoffs. Team processes apply first.

## Inputs

- The work folder: `design.md`, `plan.md` and the docs they link.
- The changes on the work branch.

Review runs in a new session, so it doesn't inherit the builder's assumptions. If the plan has unfinished sessions or uncombined branches, say so and hand back to Build.

## Assessment

Each direction is assessed separately, by an agent that didn't build the work:

- **Spec:** the requested behavior was built, without unrequested scope.
- **Standards:** project conventions and code quality are met.
- **Architecture:** interfaces, dependencies and data ownership are respected, and the docs are current.

A separate review looks for **bugs**. If it can't run, say that bugs weren't checked; the branch isn't ready.

## Report

Report the problems, say which fixes need your approval under the change protocol and suggest a course of action. **Change nothing until you approve.**

## Reconciliation

Once you approve, the same session:

1. Fixes the findings you approved.
2. Reconciles the code and docs with the requirements and design, including requirement and module statuses.
3. Records approved deviations in `design.md`, including findings you accept as they are.
4. Rechecks what changed, and reviews it again where needed.
5. When bugs have been checked and no finding is left open, marks `design.md` **Done**, commits on the branch and says it is ready to release.

Review doesn't merge or push.

A mismatch between code and docs may be a bug in either; the change protocol's drift rule applies. A finding that needs new design goes back to Define.

## Hand off

The next phase is Release, which only you can start.

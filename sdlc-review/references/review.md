# Review

Review assesses the finished work, fixes what it finds, reconciles the code with the docs and shows you the outcome. It ends with a branch that is ready to release.

**You review the outcome, not the code.** Nothing Review shows you contains code.

The shared rules it uses are in the `sdlc` skill: its vocabulary, design principles, change protocol, project documentation standard and handoffs.

## Inputs

- The effort's plan file and the docs it links.
- The changes on the work branch.

Review runs in a new session, so it doesn't inherit the builder's assumptions. If the build is unfinished, with sessions left or branches uncombined, say so and hand back to Build.

## Assessment

Each direction is assessed separately, by an agent that didn't build the work:

- **Spec:** the requested behavior was built, without unrequested scope.
- **Standards:** project conventions and code quality are met.
- **Architecture:** interfaces, dependencies and data ownership are respected, and the docs are current.

A separate review looks for **bugs**. If it can't run, say that bugs weren't checked; the branch isn't ready.

Look hardest at **high-impact** code, where a mistake could:

- give access or data to someone who shouldn't have it (authentication, authorization, secrets, untrusted input);
- lose or corrupt data (deletion, overwrites, migrations);
- move money;
- send, publish or deploy something that can't be taken back.

## Fix and reconcile

The same session then does this, without asking first:

1. Fixes the findings.
2. Reconciles the code and docs with the requirements and design, including module statuses.
3. Rechecks what changed, and reviews it again where needed.
4. Brings the Outcome in the plan file up to date, including deviations and any findings left unfixed, with why.
5. Commits on the branch.

**Ask first** when a fix:

- changes an interface, module dependency or data ownership (the change protocol);
- changes an approved requirement, or the meaning of a human-controlled document;
- could go either way, as when code and docs disagree and nothing says which is right (the change protocol's drift rule).

Put each as a question in plain words: what would behave differently, and what you recommend. Carry on with the other fixes meanwhile. A finding that needs new design goes back to Define.

## Report

**Very brief, with no code:** no snippets, diffs, signatures or identifiers, and no list of the findings you fixed. Cover only:

- what the software now does, as you would notice it;
- how it was verified, and what wasn't tested or is uncertain;
- any change to high-impact behavior, and what goes wrong if it is wrong;
- where it departs from what was approved, and anything waiting on you.

### UI

When the work adds or changes UI, the report comes with every changed screen and state, as detailed HTML replicas wherever possible: 1:1, pixel-exact pages built from the project's real markup and styles. Screenshot the running software only where HTML can't reproduce the UI.

- Use fake data.
- Save them outside the repository, give the full path of each and say whether it is a replica or a screenshot.
- If you can make neither, say so. The work isn't ready to accept.

## Acceptance

End the report by asking you to accept the outcome.

- If you want something different, fix it and report again. What needs new design goes back to Define.
- When you accept, bugs have been checked and nothing is waiting on you, mark the plan file **Done**, commit and say the branch is ready to release.

Review doesn't merge or push.

## Hand off

The next phase is Release, which only you can start.

# Release

Release makes accepted work available and verifies that it got there. It comes after Review.

The shared rules it uses are in the `sdlc` skill: its change protocol, project documentation standard and team processes. Team processes apply first: where the team releases its own way, follow theirs. Use the project's own pipeline and runbooks. Branching, merging, bumping and pushing follow `git-workflow`, and the language skill names the bump tool.

## What is released

The version or branch you name. Otherwise the current branch, or what is on `main` since the last release tag. With nothing to release, say so.

## Steps

1. **Check for unreviewed work.** Work from a work folder has passed Review when its `design.md` is Done; look at every work folder that the released commits touch, or whose plan names a released branch. If any of what would be released hasn't, warn loudly, say which work and what is unchecked, and **ask you to confirm a second time**. Changes without a work folder release normally.
2. **Show the version and what will be merged**, then carry straight on without waiting.
3. **Merge, bump and push.** Merge the work into `main`, run the tests, bump the version, and push `main` once the bump is merged.
4. **Watch CI/CD** until it finishes.
5. **Verify that the release was published**: the tag, and the package or build wherever it goes. If nothing was actually published, say so.
6. **Offer to deploy, install or update** on the local machine. Never do it unasked. Release doesn't deploy to other hosts.

A project with no versions or publishing is only merged and pushed, and any CI is still watched.

## When CI or publishing fails

- **Fix what you can**, the way `git-workflow` requires: on a branch, merged into `main`, then pushed. Watch CI again.
- A fix that changes an interface, module dependency or data ownership still needs your approval.
- **If a failure needs action from you**, summarize the problem and give copy and paste commands.

## Finishing

Report the version, what was published and anything left to do. No further prompt is needed.

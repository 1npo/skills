---
name: git-workflow
description: How to commit, branch, merge, push, bump versions and release for this user, including the identity to commit under. Use whenever creating a git commit in any repository, when finishing or pushing work (features, fixes, docs, refactors), and when the user says bump, release, cut a version, or ship a new version. The branching and release rules apply only to repos the user authors; in repos owned by others, follow their contribution rules.
---

# Git Workflow

## Which repos

- [Commits](#commits) applies in every repository.
- [Strategy](#strategy), [Finishing](#finishing-commit-this--ship-it) and [Bump and release](#bump-and-release) apply to repos the user authored: remote owner is `1npo`, or `pyproject.toml`/package metadata lists them as author. Commits are made as Claude, so don't judge authorship from `git log`.
- Elsewhere (forks, other people's projects), follow that project's conventions for branching, merging and releasing instead.

## Commits

- Author and commit as Claude, never under the user's git identity.
- Set the identity per command; never change the repo's or the global git config:

  ```sh
  git -c user.name="Claude Opus 5.5" -c user.email="noreply@anthropic.com" commit ...
  ```

  Use the name of the model actually running if it isn't Opus 5.5.
- After committing, confirm with `git log -1 --format='%an <%ae> | %cn <%ce>'`.
- Don't rewrite already-pushed commits that were made under the user's name.
- Keep any attribution trailer the session requires (e.g. `Co-Authored-By:`).

## Strategy

- Each change adds its line to `CHANGELOG.md` on the same branch, as the `documentation` skill describes, which also says what to do when there isn't one.
- Never commit work directly to `main`. Every change (feature, bug fix, docs, config, refactor) goes on its own branch.
- Name branches `<type>/<short-kebab-description>`, with type one of `feat`, `fix`, `docs`, `refactor`, `test`, `chore`.
- Start from an up-to-date `main`. If already on `main` with uncommitted changes, create the branch first (`git switch -c ...`); the changes come along.
- GitHub has no branch protection on personal repos, so no PRs: merge locally.

## Finishing ("commit this" / "ship it")

1. Commit on the branch (see [Commits](#commits)).
2. Check for [unreviewed work](#unreviewed-work).
3. Switch to `main` and merge the branch with `git merge --no-ff <branch>`, so the branch stays visible in history.
4. Push `main` to the remote: `git push origin main`.
5. Delete the merged branch locally (`git branch -d`), and on the remote if it was ever pushed.

- If there's no remote, stop after the merge and say so.
- Stop and ask on merge conflicts, or tests that fail before the push; don't resolve by guessing.
- A version bump + release follows the same path; see [Bump and release](#bump-and-release).

### Unreviewed work

Work with a plan file in `docs/work/plans/` has passed review when that file's status is Done. Before merging or releasing, check every plan file that the commits concerned touch, or that names one of the branches.

If any isn't Done, warn loudly, say which work and what is unchecked, and ask the user to confirm a second time, even though they already asked to ship or release. End your turn there, and carry on only after a clear yes to that warning. Changes without a plan file need no check.

## Bump and release

Bumping triggers a release, which CI performs on push to `main`.

`/sdlc-release` runs a release: these steps, plus following CI until the release is published. Only the user can start it, so when they ask to bump, release or cut a version without it, tell them to type it.

- Versions are SemVer (`MAJOR.MINOR.PATCH`). If the user doesn't say which part, infer it from the changes since the last tag (breaking -> major, feature -> minor, fix/docs -> patch) and state your choice.
- Use the language-specific bump tool; never hand-edit version strings. Find it in the `projects-<lang>` skill (Python: `projects-py`). If the language has no tool there yet, say so and ask rather than improvising.
- Claude never creates release tags. CI tags and publishes when a push to `main` contains a new version. A bump is therefore a release, and merging it to `main` is what triggers it.

### Steps

1. Make sure the work to release is merged to `main`, the tree is clean, and tests pass.
2. Create a branch `chore/release-X.Y.Z` from `main`.
3. Run the bump tool on that branch. It edits the version file(s) (and lockfile) and prints the new version. Then move the changelog's `[Unreleased]` lines into a section for that version.
4. Commit as `Bump version to X.Y.Z` (see [Commits](#commits)).
5. Merge into `main` with `--no-ff` and push `main`, as in [Finishing](#finishing-commit-this--ship-it).
6. Report the new version, and that CI will tag `vX.Y.Z` and publish. Check with `git ls-remote --tags origin vX.Y.Z` if asked, and always in `/sdlc-release`.

### CI

- The release workflow (`release.yaml` in `projects-py/templates/.github/workflows/`) runs the test workflow, then tags `vX.Y.Z` if that tag doesn't exist yet, then publishes.
- Publishing is currently a no-op echo. PyPI (public apps) and a self-hosted Gitea (private apps) are planned.
- If a repo has no release workflow, say so instead of tagging locally; offer to add it from the template.

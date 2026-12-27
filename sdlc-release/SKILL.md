---
name: sdlc-release
description: Release accepted work - bump, merge, push, watch CI and verify what was published.
disable-model-invocation: true
---

# Release

The procedure is [release.md](references/release.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc` and `git-workflow`, and with the language skill if there is one. If `sdlc` or `git-workflow` is missing or fails to load, **stop** and name it.
2. Read [release.md](references/release.md) in full, and `sdlc`'s team processes (if one applies), change protocol and project documentation standard.
3. If this file, `release.md`, `git-workflow` or an `sdlc` document disagree, **stop** and report both passages.

## Running the procedure

- Take a version or branch from the arguments.
- Find the released commits with `git log`, and read the `design.md` status of each work folder concerned.
- When you warn about unreviewed work, end your turn. Carry on only after a clear yes to that warning.
- Watch the pipeline with `gh run watch`, or what the host offers, in the background if it is slow. Read the failed job's log before fixing anything.
- Check the tag with `git ls-remote --tags origin`, and read the publish job's log to see that it published something.

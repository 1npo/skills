---
name: sdlc-build
description: Build an approved change from a plan file in docs/work/plans/ - sessions of its approved delivery plan, or a one-session change that skips the Plan stage - with tests, docs kept in step and commits on a branch. Use when asked to build a plan file, or a session or slice of one. Not for changes without an approved design, which start with sdlc-define, or for reviewing finished work.
---

# Build

The procedure is [build.md](references/build.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`. If it is missing or fails to load, **stop** and name it.
2. Read [build.md](references/build.md) in full, and `sdlc`'s change protocol, design principles, project documentation standard, handoffs, model policy and handoff template.
3. If this file, `build.md` or an `sdlc` document disagree, **stop** and report both passages.

## Running the procedure

- Load the skills the session's section names, the language and testing skills that apply, `ui-qa` for any UI work, and `documentation` for the changelog and any README or guide changes. Commit following `git-workflow`.
- For a session that needs its own worktree, reuse the one it already has, or create it with `git worktree add -b <branch> <path> <work branch>`, outside the main working tree.
- At "how far to go", end your turn and wait.
- Switch to the session's branch before changing any file. If you can't, stop and say so.
- When something needs approval, end your turn and say what is waiting on the user.

## Several sessions

- Give each parallel session its own subagent: the plan file's path, its session number, its worktree and branch, the skills to load (including `sdlc`, `git-workflow` and, for UI work, `ui-qa`), the documents step 2 lists and `build.md`. For UI work, also give it the effort's one review folder and a `group` of its own. Use the model and effort the approved plan names.
- A subagent can't ask the user anything. Tell it to commit what is safe, stop and return the question. Ask it yourself once the independent sessions have finished.
- Check each branch's results yourself before combining. Remove the worktrees of finished sessions, and keep those of waiting ones.

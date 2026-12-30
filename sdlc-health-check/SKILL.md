---
name: sdlc-health-check
description: Audit a repository against the user's SDLC, documentation, git and language standards.
disable-model-invocation: true
---

# Health check

The procedure is [health-check.md](references/health-check.md). This file says how you carry it out.

## Before anything else

1. Call the Skill tool with `sdlc`, `documentation` and `git-workflow`, and with the language skill if there is one. If `sdlc`, `documentation` or `git-workflow` is missing or fails to load, **stop** and name it.
2. Read [health-check.md](references/health-check.md) in full, and `sdlc`'s vocabulary, design principles, project documentation standard, change protocol, handoffs, model policy, health check template and handoff template.
3. If this file, `health-check.md` or an `sdlc` document disagree, **stop** and report both passages.

## Deciding what to run

- Read the reports in `docs/work/health-checks/`, or in `docs/health-checks/` if the project hasn't been migrated, and the notes in `docs/README.md`.
- A check's standard can include a stage procedure. Read it from that skill's folder without running the skill. Installed skills sit together, so find the folder by the skill's name.
- **Area unchanged:** `git diff --quiet <commit of last run> -- <area paths>` succeeds and `git status --porcelain -- <area paths>` prints nothing. It counts as changed if the commit is gone or the area now covers different paths.
- **Standard unchanged:** the fingerprint matches the last run's. Compute it over every file of the skills the check is judged against, plus this skill's `health-check.md`:

  ```sh
  find -L <skill folders> <health-check.md> -type f -print0 | sort -z | xargs -0 cat | sha256sum | cut -c1-12
  ```

  A skill's folder is the base directory shown when you load it.

## Running the checks

- Group the checks to run into a few subagents with fresh contexts. Give each the area, the standard's paths and what to report: the finding, its location and the rule it breaks.
- Verify each finding before reporting it.
- Don't run commands that send, publish, deploy or change shared data.
- Report, then end your turn.
- After approval, commit following `git-workflow`.

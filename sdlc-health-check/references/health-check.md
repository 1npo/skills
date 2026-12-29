# Health check

A health check looks for documentation gaps, drift between docs and code, and other departures from the standard. It works across the whole lifecycle and isn't a stage.

The shared rules it uses are in the `sdlc` skill: its vocabulary, design principles, project documentation standard, change protocol, handoffs and templates.

## Scope and standard

One run covers one repository: source, tests, project metadata, lockfiles, CI/CD and all documentation.

It judges them against the SDLC skills, `documentation`, `git-workflow` and the language skill, using the same standard files as the stages do. It reports every real gap however it arose, including a requirement added to the standard after the project was set up.

## Checks

| Check | What it looks at | Judged against |
|---|---|---|
| README and license | README, license file and license metadata | `documentation` |
| Guides | User and developer guides, and what they describe | `documentation` |
| Docs layout and index | `docs/` and its index | `sdlc` |
| Language | The glossary, against the code | `sdlc` |
| Architecture | Architecture and module docs, against the code | `sdlc` |
| Records | Work folders and change requests | `sdlc`, `sdlc-define`, `sdlc-plan` |
| Tests | Tests, and the behavior they should cover | `sdlc`, the language skill |
| Code | Source and its conventions | `sdlc`, the language skill |
| Metadata and versions | Manifests, lockfiles and version files | the language skill, `git-workflow` |
| CI/CD and release | Pipelines and release automation | the language skill, `git-workflow`, `sdlc-release` |
| Git practice | Branches and commits | `git-workflow` |
| Agent instructions | `CLAUDE.md` or `AGENTS.md` | `sdlc` |
| Unattended operation | Anything that runs without someone watching | the advice below |

Add a check when the repository has something these don't cover. If there is no skill for the language, say so and judge by the others.

## What the project needs

Work out what the project needs from its content, or from your description: which documents, including guides, and what release automation, such as publishing to crates.io or PyPI.

If you say an inferred document isn't needed, record it in `docs/README.md` as the project documentation standard says, and don't ask again.

For anything that runs unattended, recommend a way for it to report its own failures. This is advice, not a requirement.

## Convert the documentation

A health check's required outcome is that the project's documentation matches the standard. Every documentation gap is converted in the same run: file names and locations, the index, the glossary, the architecture docs, splitting guides that have outgrown one file, missing sections, and moving change requests and plans to where the standard puts them.

- Conversion isn't offered as optional, as a later task or as a choice between keeping the old form and adopting the standard. Only a document you have said isn't needed is left out.
- You still approve before anything changes, and you review the drafts.
- The run isn't finished while a documentation finding is open. If one can't be closed, say which and why, and ask.
- Don't invent what a record would have held, such as a design for work that is already done.

## Past checks

Each run is saved as `docs/health-checks/<date>.md`, starting from the `sdlc` skill's health check template.

Read past reports first. **Skip a check when both of these are unchanged since it last ran:**

- the area of the repository it looks at;
- the standard it is judged against.

The reports themselves aren't part of any area.

A skipped check keeps its earlier result, and its open findings are reported again. Run the check when you can't tell whether something changed.

## Report, then change

1. **Report** the findings. Saving the report and listing it in the index are the only changes made before you agree to more.
2. **Ask** before changing anything.
3. After you agree, on a branch, [convert the documentation](#convert-the-documentation). Edits that need approval under the project documentation standard are drafts until you give it.
4. **Code and CI changes go to Define.** Offer to start it here, or give its priming prompt.
5. Commit the report with the fixes. With nothing to fix, ask whether to commit it.

The branch isn't merged or pushed until you ask for that. Until then, a run from `main` doesn't see the report.

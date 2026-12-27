# README

The README is the front door: concise, impactful, immediately useful. A reader should know within seconds what this is, and within a minute be able to try it.

Someone landing on the repository should find these answers without opening another page:

- What is this, and what problem does it solve?
- What does it look like in use?
- How do I install it and run it?
- Who is it for, and can I rely on it?
- What's the license?
- Where is the rest of the documentation?

## Required order

1. **Title and description.** One or two sentences: what it is, what it does for whom, and where it runs. No slogans.
2. **Visual** (if the project has any UI, TUI, CLI output, or visual result): a screenshot, GIF, or sample output, right below the description. For a CLI, paste real output in a code block, trimmed to about ten lines and marked as an excerpt. If the project has one central concept, define it in the sentence that introduces the visual. Skip for projects with nothing to show; don't add decoration.
3. **Usage examples.** The most common real use, with commands/code and expected output. Up front, before installation details, so the value is visible first. Show one example for each way of running it (CLI, notebook, library), and explain in a line anything a first run needs, such as secrets or prompts.
4. **Install / quick start.** Minimal steps to get running. Exact commands. Prerequisites in one line. With several environments, give each a bold lead-in ("**On Databricks:**", "**On your laptop:**"); link to the user guide for any that take more than a few steps.
5. **Goals and status.** One to three lines of context so the reader can judge whether to rely on this: why the project exists, who uses it, what it deliberately does not try to do, its maintenance status (active, experimental, maintenance-only, archived), and who maintains it (a solo hobby project, a team, an organization). State facts, not aspirations. For an internal tool, title it **Purpose and audience** and say who it is and isn't for.
6. **Documentation links**, split by audience (see [Documentation section](#documentation-section)).
7. **License**, always, as the last section (or nearly): name the license and link the `LICENSE` file. If there is no `LICENSE` file, follow the [License section](../SKILL.md#license) of the shared rules.

Optional, only if useful: a short feature list, supported platforms.

## Rules

- Short. If it's growing past roughly one screen or two, move the detail into the user guide and link to it.
- No full option references, architecture, contribution workflow, or troubleshooting; those belong in the guides.
- Lead with the user's problem and outcome, not the implementation or tech stack (mention the stack only if it affects the reader).
- Goals and status stay brief and honest: no roadmaps or promises. Name non-goals only when readers are likely to expect them. Use a plain status word, not a badge or hedging.
- If the status is a warning (experimental, unmaintained, archived, deprecated), don't wait for the Goals and status section: put a one-line note directly under the description.
- Badges: only ones that carry information (CI status, version). At most a few, below the title.
- Every command and example must be tested; screenshots must match the current version.
- If the usage examples only work after installing, link to the Install section in the sentence before them.
- If the maintenance status is unknown, or the [License section](../SKILL.md#license) doesn't settle the license, ask. If nobody can answer, write only what the repository shows ("No license file is included yet."), and list the question in your report. Never guess either one.
- Update the README when the headline usage, install steps, scope, or maintenance status changes.

## Documentation section

Group links by audience. Each group is a lead-in line linking the guide, then a bulleted list of links to the important top-level sections of that guide (`guide.md#section`), not just the guide itself:

- `For users, in the [user guide](docs/user-guide.md):` getting started, common tasks, scheduling/deployment, troubleshooting, and any detail docs a user needs (configuration reference, supported sites).
- `For contributors, in the [developer guide](docs/developer-guide.md):` getting started, architecture, how to make changes, testing, and release.

Include a group only for a guide the project has. Replace "users" and "contributors" with the real audience when it's known, such as "For the data engineer". For a guide split into pages, link its `index.md` and the pages that matter most.

Link only sections that exist, and check that each anchor resolves. Keep each list to the handful a reader is most likely to want; the guides' tables of contents cover the rest.

## Skeleton

````markdown
# name

One or two sentences: what it is, what it does for you, and where it runs.

![screenshot or demo](docs/images/demo.png)

## Usage

```sh
name do-the-thing input.txt
# expected output
```

## Install

```sh
<exact install command>
```

## Goals and status

Why this exists and what it deliberately doesn't do, in a sentence or two.
Status: active. Maintained by <person, team, or organization>.

## Documentation

For users, in the [user guide](docs/user-guide.md):

- [Getting started](docs/user-guide.md#getting-started)
- [Usage by task](docs/user-guide.md#usage-by-task)
- [Troubleshooting](docs/user-guide.md#troubleshooting)

For contributors, in the [developer guide](docs/developer-guide.md):

- [Getting started](docs/developer-guide.md#getting-started)
- [Architecture](docs/developer-guide.md#architecture)
- [How to make changes](docs/developer-guide.md#how-to-make-changes)
- [Testing](docs/developer-guide.md#testing)
- [Build, release and deploy](docs/developer-guide.md#build-release-and-deploy)

## License

MIT. See [LICENSE](LICENSE).
````

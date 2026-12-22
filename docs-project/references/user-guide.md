# User Guide

A comprehensive, always-current reference and tutorial for people who *use* the project (not those who modify it). Every project has one.

## Currency rule

Any change to user-visible behavior (features, commands, flags, config keys, defaults, output formats, UI, errors, removals) updates the user guide in the same change. A feature isn't done until it's documented here.

## Contents

Include whatever applies, in roughly this order:

1. **Overview**: what the project does, its key concepts and terms, and the ways it takes input, briefly.
2. **Installation**: all supported methods and platforms, prerequisites, upgrade, uninstall, and how to check the installed version. Put one-time setup, such as credentials, in its own section before it. Explain any install step that looks odd or whose order matters.
3. **Getting started**: a tutorial that takes a new user from zero to a first useful result (see [Getting started section](#getting-started-section)).
4. **Running it**: the general form of the command, and every environment it runs in (terminal, notebook, scheduled job, CI, imported as a library), with an example of each and what differs between them.
5. **Usage by task**: a recipe for each common goal (see [Recipes](#recipes)). Organize by what the user wants to do, not by internal modules.
6. **Configuration**: where config lives on each platform, precedence, an annotated example, and how to change or reset a setting.
7. **Secrets**: a table of every one and what it's for, where to set it in each environment, and how to avoid exposing it.
8. **Reference**: every command, option, config key, environment variable, file format, and keybinding, with defaults and types. Complete and scannable (tables). If the tool's own help lists every option accurately, point to it instead of copying it, and use the reference for what help doesn't show: what each command is for, what it needs, and where it runs.
9. **Troubleshooting**: a table of `Message or symptom` and `Cause and fix`. Copy messages word for word so that searching for one finds it. Include messages that look like errors but aren't, and end with how to get more detailed logs.
10. **Limitations and known issues** if any: what doesn't work, where, and why.

## Getting started section

- Use something harmless: no email sent, no shared data changed.
- Number the steps, open each with a bold line saying what it does, and follow the command with what the reader should see.
- Cover each way of running it once, and any first-run behavior such as a prompt or a saved setting.
- End with a link to the recipes.

## Recipes

A recipe takes one real job from start to finish, and ideally fits on one screen:

1. A heading that names the job: "Send the monthly finance reports", not "`finance_report`".
2. The command, with realistic values. If running it for real has consequences, show the test run first.
3. What happens: what it asks for, what it produces, where that goes, and who receives it.
4. The options that matter for this job, and the default for each.
5. What can go wrong, or what to check before anything is sent or changed.

Then, across the recipes:

- Group them by kind of work, with a grouped table of contents.
- Put related commands that work the same way in one table instead of repeating a recipe.
- If the tool sends messages or changes shared data, include a recipe for a safe test run that lists the dry-run or test option of every command that has one.
- If it runs unattended, include a complete, copyable example of the job, with the points to check before scheduling it.
- Skip recipes for things nobody does regularly. A line in the reference is enough.

## Rules

- Comprehensive: if users can do it or see it, it's documented. Completeness matters more here than in the README.
- Task-oriented, with copy-pasteable examples. Include screenshots where visual.
- Document defaults and error behavior, not just the happy path.
- No implementation details unless they change what the user sees; those go in the developer guide.
- Remove documentation for removed features; note renames/removals in the changelog if the project keeps one.
- Large guides: split into `docs/user-guide/` with an `index.md` that links every page and says what each is for. Split when recipes or reference tables start to bury the getting-started material. A split that works well:
  - `index.md`: overview, installation, getting started, running it, configuration, secrets, troubleshooting, limitations
  - `recipes.md`: usage by task
  - a reference page named for what it lists, such as `commands.md` or `workflows.md`, with a table per category and an explanation of its columns

  Each page links back to the index.

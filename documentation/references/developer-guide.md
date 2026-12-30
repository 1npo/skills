# Developer Guide

Everything a developer needs to maintain the project, from clone to release.

## Standard

**Concise, but complete enough that a competent developer with no LLM could navigate, modify, debug, and release the project.** Never assume the reader has an assistant, prior context, or the original author to ask. Prefer exact commands and file paths over explanation; link to code rather than restating it.

## Currency rule

Any change to setup, tooling, structure, architecture, data flow, conventions, or the build/test/release process updates this guide in the same change.

## Contents

Include whatever applies, in roughly this order. Scale it to the project: for a small one, merge sections that would hold only a line or two, and leave out those with nothing to say.

`docs/DEVELOPER_GUIDE.md` is the main guide. Write its key sections there in full: overview, getting started, repository layout, architecture, testing, and build, release and deploy. Larger material that stands alone, such as change recipes, debugging or LLM prompts, gets a page in `docs/developer-guide/`. Where a key section grows large, its essentials stay and the detail moves to a page.

1. **Overview**: purpose in two sentences, tech stack, and supported platforms/versions.
2. **Getting started**: prerequisites, clone, access to private package sources, install dependencies, build, run, run tests; exact commands, verified from a clean checkout. State expected results and roughly how long the slow ones take.
3. **Repository layout**: annotated tree of top-level directories and key files, with a short comment on each; what lives where and why. Mark generated files that nobody should edit by hand.
4. **Architecture**: see [Architecture section](#architecture-section).
5. **How to make changes**: a recipe per common modification (see [Change recipes](#change-recipes)).
6. **Testing**: how to run everything, one module and one test; what the shared fixtures and fakes provide; the naming and layout rules; the coverage gate and what's left out of it, with the reason; what isn't tested automatically and how to check it by hand.
7. **Code conventions**: formatting, linting, naming, error handling, logging; the commands that enforce them, and which conventions nothing enforces.
8. **Configuration and environment**: settings, env vars, secrets handling, local vs. production differences. Link to the user guide's tables instead of repeating them.
9. **Build, release and deploy**: versioning, release steps, a table of CI/CD pipelines (name, trigger, what it does), where artifacts go, and how a release reaches the places it runs.
10. **Debugging**: how to get detailed logs, run one part alone, and reproduce a production failure locally; common failures with causes and fixes; diagnostic scripts and tools, with what each needs.
11. **Gotchas**: things that surprise people: non-obvious behavior, historical quirks, known limitations, tech debt. One bullet each: the surprise in bold, then why it happens and what to do.
12. **LLM prompts** (see below).

## Architecture section

A developer should finish this section knowing where the project sits in its environment and which file to open first. Cover, in subsections:

- **A diagram** of how it is started, its main components, and the systems it talks to. Keep it to about ten boxes and put real file names in them.
- **The main abstraction**: how the pieces plug together, and exactly what a new piece must provide. Say why each requirement exists.
- **Layers or components**: a table of each one and what belongs in it, then the rule for deciding where new code goes and which way imports may point.
- **Inputs**: where flags, settings and secrets come from, their precedence, and how they reach the code.
- **External systems**: every service, database, file store and internal package it reads or writes, the module that wraps it, and a link to its documentation or repository. Include constraints of the environment, such as proxies, certificates, or features missing on one platform.
- **Design decisions**: the choice in bold, then the reason and any drawback. Include rejected alternatives when non-obvious. Take reasons from the code, commits, plans or the owner. If the reason isn't recorded, ask, or leave the decision out.

## Change recipes

Look at the git history, if there is one, to see which changes are common. Typical ones: add a feature/command/endpoint/option, add a setting or secret, change a shared helper, change a data format or schema, move or rename a module, retire something, add a dependency.

Each recipe:

- is a subsection titled with the change ("Add a dependency"), so that it shows in the table of contents,
- lists the files to touch in order, says what to do in each, and marks the ones needed only sometimes ("only if the type needs a new flag"),
- points to a real example to copy: a template, a similar module, or a commit,
- warns about what breaks silently, such as saved settings lost in a rename or a scheduled job that imports a deleted module,
- ends with the tests to add and the command that proves it works.

## LLM prompts section

Include a short set of copy-pasteable prompts for common tasks (troubleshoot a failing test or build, add a feature in the project's style, review a change, update docs after a change, investigate a bug). Each prompt must:

- name the relevant files, docs, or skills to read first,
- state the project's conventions or constraints that matter,
- say what a good result looks like, including the commands that must pass.

Check that every file, section and command a prompt names exists. If you haven't tried a prompt, tell the user so.

This section is a convenience. Nothing else in the guide may depend on it; every task must also be doable from the guide's other sections alone.

## Rules

- Verify instructions by following them literally from a clean state when feasible.
- Document the *why* where code can't (decisions, constraints, trade-offs); don't narrate what the code obviously does.
- Keep it navigable: stable headings, links to files by relative path, and a table of contents on any page with more than a few sections.
- Keep the key sections in `docs/DEVELOPER_GUIDE.md`, as [SKILL.md](../SKILL.md#which-documents-a-project-needs) says.

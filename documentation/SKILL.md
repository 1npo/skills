---
name: documentation
description: How to write and maintain a project's documentation - README, changelog, user guide, developer guide and license - in any language or project type. Covers which documents a project needs, what goes in each, wording, formatting, and how to verify them. Use when creating a project, when writing, rewriting, updating or reviewing any documentation, and whenever a change affects features, options, commands, configuration, output, setup, architecture, conventions, or the build/test/release workflow, even if the user doesn't mention docs. Also use whenever a change needs a CHANGELOG.md line or a project has no changelog.
---

# Project Documentation

This file holds the rules for every document. Before writing or changing one of the documents below, also read its instructions, linked in the last column. Read only the ones you need.

## Which documents a project needs

Every project has a README, a changelog and a license. Create them at project start, not "later".

The two guides depend on the project. Add a user guide when people use it and need more than the README can hold, and a developer guide when maintaining it takes more than the README can hold. Once a guide is needed, write it then, not "later". If the user says a guide isn't needed, don't propose it again; a project that follows the SDLC records that as the `sdlc` project documentation standard says.

| Document | Location | Audience | Instructions |
|---|---|---|---|
| README | `README.md` (repo root) | Anyone landing on the repo | [references/readme.md](references/readme.md) |
| Changelog | `CHANGELOG.md` (repo root) | People using or maintaining the project | [references/changelog.md](references/changelog.md) |
| User guide | `docs/USER_GUIDE.md`, with pages in `docs/user-guide/` | People using the project | [references/user-guide.md](references/user-guide.md) |
| Developer guide | `docs/DEVELOPER_GUIDE.md`, with pages in `docs/developer-guide/` | People maintaining the project | [references/developer-guide.md](references/developer-guide.md) |
| License | `LICENSE` (repo root) | Anyone reusing the code | see [License](#license) |

- **`docs/USER_GUIDE.md` and `docs/DEVELOPER_GUIDE.md` exist under exactly those names, in every project that has these guides.** Never replace, rename or move one into a folder.
- **They are the main guides, not indexes.** The key, most important sections are written out in them in full, so a reader gets what they need most without opening another file.
- **Move a larger section to its own page** when it makes sense to read it by itself, such as a long reference or a set of recipes. It goes in `docs/user-guide/` or `docs/developer-guide/`, named for its subject, and the main guide says what is there and links to it. Each page links back. Shorter sections stay in the main guide.
- A long guide written before this rule is reorganized when the user asks for that or agrees to it.
- Add other documents (such as contributing) only when they have a real purpose. Don't create empty placeholders. A `CONTRIBUTING.md` is a few lines pointing to the developer guide. If the project archives old plans, say in the archive that they are history, not guidance.
- Where a language ecosystem has its own conventional doc tooling or location, follow it in addition to these, not instead of them. The files the project needs still exist. See the relevant language skill.

## License

- Default for every project the user authors: MIT, in a root `LICENSE` file, copyrighted to `Nick OMalley <nickpeteromalley@gmail.com>`.
- Copy `templates/LICENSE` and replace `{{year}}` with the current year (the project's creation year; don't rewrite it later).
- Use a different license only if the user says so. In repos owned by others, follow their license.
- An employer's or client's repo is owned by others, even when the user wrote all of it. Never add the MIT license or the user's personal details there. If it has no `LICENSE` file, ask what the README should say. One line is enough, such as "Proprietary. Internal to <organization>; not licensed for external use."
- The README names the license near the bottom. Package metadata (e.g. `license` in `pyproject.toml`) must match.

## Rules for all documentation

The bar: a reader who has never seen the project finds the answer quickly, understands it on the first read, and can act on it without asking anyone.

- **Keep it in sync.** A change that alters behavior, options, setup, architecture, or workflow updates the affected docs in the same change. Docs that are out of date are bugs. Before finishing any task, ask which docs it touches.
- **One source of truth.** State each fact in one place and link to it from elsewhere. The README links to the guides; it doesn't duplicate them. A one-line summary with a link is fine, and so is repeating a command so that a recipe works on its own. Each guide opens with one sentence on what it covers, then, if there is another guide, a link to it for readers in the wrong place.
- **Concise.** Cut filler, history, and marketing. Prefer a table, list, or command over a paragraph.
- **Show, don't describe.** Prefer a runnable command or example with its expected output over prose about it.
- **Verified.** Commands and examples must work as written. Run them (or the closest equivalent) before documenting them. Take flags, defaults, paths, env vars and error messages from the code or from real output, and copy messages word for word. Never invent any of these, or a number, or a reason for a decision: ask, or leave it out.
- **Safe.** Use fake names, emails and IDs in examples. Never include a real secret, or show readers how to type one into a command: use an environment variable or a secret store.
- **Plain markdown**, ATX headings (`#`), fenced code blocks with a language tag, relative links between docs.
- **Present tense, active voice, second person for instructions** ("Run `x`"), no "simply", "just", "obviously".
- **No stale scaffolding.** Remove TODO and template placeholder text before finishing. If something is genuinely unwritten, say so explicitly in one line rather than leaving boilerplate.
- **Slow to go stale.** Leave out exact counts and version numbers unless the reader needs them. Date a temporary limitation or decision and give its reason: "**Note (2026-11-06):** sending is off until the address data is cleaned up."

## Audience

Before writing, settle who the readers are and what they already know. Get this from the repository, and ask only if it's still unclear.

- Name the real reader ("the data engineer", "the finance team") when "users" would be vague.
- Skip what they already know. Don't teach Python to engineers.
- Write commands for the shell and platform they use (`powershell`, `sh`). Give a second platform's version only if someone uses it.

## Wording

- Use plain English and short sentences. Say what something is or does first, then the detail.
- Define a project-specific term once, in bold, where it first matters. Then use that same word every time.
- Give the reason when a rule would otherwise look arbitrary: "Use names, not IDs: IDs change when workflows are added."
- State the consequence of getting it wrong, next to the step where it can happen: "A misspelled test flag doesn't stop real emails."
- Say plainly what doesn't work, isn't tested, or isn't enforced.

**Before:** "The configuration subsystem provides robust persistence of user-supplied path values, which facilitates a streamlined experience on subsequent executions."

**After:** "The first run asks for a folder and saves your answer in `app.ini`, so the next run doesn't ask."

## Formatting

Pick the form that fits the content:

| Content | Form |
|---|---|
| Steps done in order | Numbered list, one action per step, with details as sub-bullets |
| The same facts about many items (options, env vars, commands, errors) | Table |
| Rules or facts that stand alone | Bullets, opening with the key point in bold when readers will scan for it |
| How something works, or why | Short paragraphs, one idea each |
| How parts connect | Small Mermaid diagram |
| A tip or warning the reader must not miss | GitHub callout (`> [!TIP]`, `> [!IMPORTANT]`), rarely more than one per section |

- Use sentence case for headings, worded as the reader would search: "Add a dependency", not "Dependency management".
- Give any page with more than a few sections a linked table of contents.
- Link the names of external tools and services to their documentation where they're introduced.
- Comment commands briefly where the purpose or result isn't obvious: `uv run pytest -q   # about 2 minutes`.
- Show placeholders as `<name>`.
- Don't hard-wrap prose in new files. In an existing file, follow what it does.

## Updating existing docs

- Change what is wrong or missing, and keep the existing structure and tone. Rewrite only when asked, or when the document can't be fixed by editing.
- Treat a person's wording as deliberate, including notes and TODOs they left. Correct errors, but don't restyle it.
- Work new information in where a reader would look for it, and fix the text around it. Don't append a note at the end.
- Search all the docs for the old name, flag or behavior. One change often touches several pages.

## Finishing

1. Run the documented commands that are safe to run, using a clean checkout for setup steps. Don't run anything that sends messages, publishes, or changes shared data: check those against the code, `--help` and the tests, and tell the user which ones you didn't run.
2. Check links and anchors. The script is in this skill's folder, so use its full path, and run it from the repository root:

   ```sh
   uv run --no-project python <skill folder>/scripts/check_links.py README.md CHANGELOG.md docs
   ```

   Given a folder, it checks every `.md` file inside. Name the files instead if the folder holds old plans or archives.
3. Remove what your checks created, such as sample files and temporary environments. Leave anything that was there before.
4. Re-read changed docs top to bottom as someone new to the project. Cut what they don't need, and split anything they would have to read twice.

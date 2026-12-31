# Agent instructions

- A skill is <name>/SKILL.md with name and description frontmatter; extras go in references/, scripts/ or templates/.
- A new or renamed skill gets a row in README.md, and every change a CHANGELOG.md line.
- Changing what a skill's callers must know, including its description, needs my approval.
- Installed skills are a separate clone in ~/.agents/skills: changes are live only after merge, push and pull.
- This repo is on GitHub: no private project names, screenshots or session quotes.
- Start changes with sdlc-define. The exception is a small fix I approve during `/learn review`, which is made right away. A new skill or script still starts with sdlc-define.
- The version is in VERSION, as MAJOR.MINOR.PATCH. A release is a chore/release-X.Y.Z branch that changes it and moves the Unreleased changelog lines under that version, merged into main with --no-ff and pushed.
- The docs index is docs/README.md.

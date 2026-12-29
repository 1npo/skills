# Project documentation

The standard for the docs of a project that uses this SDLC. Terms are in [vocabulary.md](vocabulary.md). Templates are in [../assets/](../assets/).

## Layout

All standard project docs live in `docs/`, apart from the root `README.md`, `LICENSE`, `AGENTS.md` and `CLAUDE.md`.

```text
docs/
├── README.md              # Index of the docs
├── GLOSSARY.md            # Project language
├── USER_GUIDE.md          # For people using the project (owned by documentation)
├── DEVELOPER_GUIDE.md     # For people maintaining it (owned by documentation)
├── architecture/
│   ├── overview.md        # Modules and how they relate
│   └── modules/
│       └── <module>.md    # One per architectural module
├── requests/
│   └── <date>-<slug>.md   # Your written change requests
├── health-checks/
│   └── <date>.md          # One report per health check
└── work/
    └── <date>-<slug>/
        ├── design.md      # For you: what was asked, designed and produced
        └── plan.md        # For agents: plan, notes and progress
```

`USER_GUIDE.md` and `DEVELOPER_GUIDE.md` are always those files. The `documentation` skill says when an extra page may go in `user-guide/` or `developer-guide/`.

Create a file or folder only when there is something to put in it, and drop the parts of a template that don't apply. Dates are `YYYY-MM-DD`.

## Agent instructions

Instructions for agents go in `AGENTS.md` at the repository root. `CLAUDE.md` beside it contains only `@AGENTS.md`, so that Claude Code reads the same file. Never write instructions into `CLAUDE.md`; if it already holds some, move them to `AGENTS.md`.

## Which documents a project needs

The `documentation` skill covers the root `README.md`, the license and the user and developer guides, including which of them a project needs. Every document in `docs/` that this standard describes depends on the project.

A document you have said isn't needed is noted in one line under "Not needed" in the documentation index, and isn't proposed again.

## Living documents and records

- **Living** documents describe the project as it is now and are kept current.
- **Records** preserve a decision or an individual effort.

## Control

- **Human-controlled:** an agent may draft and edit, but changes in meaning need your approval. Approving a change also approves the matching doc edits.
- **Agent-maintained:** an agent may update it without separate approval. It can't be used to change approved requirements or architecture.

| Document | Kind | Control |
|---|---|---|
| `docs/README.md` | Living | Agent |
| `docs/GLOSSARY.md` | Living | Human |
| `docs/USER_GUIDE.md` | Living | Human |
| `docs/DEVELOPER_GUIDE.md` | Living | Human |
| Extra pages in `docs/user-guide/` and `docs/developer-guide/` | Living | Human |
| `docs/architecture/overview.md` | Living | Human |
| `docs/architecture/modules/<module>.md` | Living | Human |
| Root `README.md` | Living | Human |
| `LICENSE` | Living | Human |
| `AGENTS.md` | Living | Human |
| `CLAUDE.md`, which holds only `@AGENTS.md` | Living | Agent |
| Change requests, `docs/requests/` | Record | Human (the agent never edits them) |
| `design.md` | Record | Human, except its Outcome and High-impact changes sections, which the agent writes |
| `plan.md` | Record | Agent (approving it is a Plan step) |
| Health check reports, `docs/health-checks/` | Record | Agent |

## Documentation index

`docs/README.md` is a **plain-text tree, never a table**, of the actual current documentation folders and files ([template](../assets/documentation-index.md)).

- Each line has a comment describing the file or folder. A comment says what the file holds and nothing else: no status or ownership tags, and no legend.
- No wildcards, placeholder names or files that don't exist.
- Update the tree when docs are added, removed or renamed, and the comments when descriptions or statuses change.
- While a project's conversion to this standard is incomplete, list the uncovered areas in plain text below the tree.

## Architecture overview

`docs/architecture/overview.md` ([template](../assets/architecture-overview.md)) holds the module map, dependencies, data ownership and Mermaid diagrams of important flows. It links to module docs instead of repeating their interfaces.

## Module docs

One doc per architectural module ([template](../assets/module.md)). Modules inside an architectural module are implementation details and need no doc of their own.

- Entries are real headings.
- **Status** is Planned, Partial or Implemented. A new module's doc starts as Planned, and the overview marks it as planned. Partial docs say what is missing.
- Module docs and the overview describe the code as it is. Keep proposed changes to an existing module in `design.md` until they are built.
- **Don't copy signatures or type definitions.** Code is the source of truth for them. Name each operation, link to where it is defined and say what a caller can't learn from the code's types: meaning, units, constraints, ordering, errors and side effects.
- Signatures and types of what isn't built yet stay in `design.md`.
- Where no code defines an interface element, such as a file format, describe it in full.
- Behaviors have stable IDs, such as `INVITES-B001`. They guide test cases, and tests reference them. Expected results come from the approved behavior, not from what the code happens to return.

## Glossary

`docs/GLOSSARY.md` holds the project's own language ([template](../assets/glossary.md)).

- Only terms specific to this project. General programming concepts don't belong.
- One term per concept. List the words to avoid beside it.
- Qualify a generic noun that could mean two things with the concept that owns it: "Message Action", not "Action".
- Define what a term is, in one or two sentences. No implementation details, decisions or notes.
- Group terms under subheadings when natural clusters appear.

## Change requests

When a change is too long to describe in a message, write it in `docs/requests/<date>-<slug>.md` and give that file to Define.

- You own the file. The agent doesn't edit it.
- It stays there afterward as a record, is listed in the index, and is linked from `design.md` when there is a work folder.

## Health checks

`docs/health-checks/` holds the reports of health checks. The `sdlc-health-check` skill says when and how.

## Work records

`docs/work/<date>-<slug>/` holds two files for one effort. They stay editable while the work is active, then become historical. The living docs describe the project afterward.

| File | Written for | Holds |
|---|---|---|
| `design.md` ([template](../assets/design.md)) | You | Summary, outcome, high-impact changes, scope, requirements, design, decisions and approvals |
| `plan.md` ([template](../assets/plan.md)) | Agents | The delivery plan, working notes, progress and what the next session needs |

- **Write `design.md` as a seasoned engineer writes a post-mortem:** clear, concise, relevant and accurate.
- **Keep it short.** It is how you stay in the loop, on a project of any size: after an effort, it says what was asked for and what came out of it.
- **Agents' detail goes in `plan.md`**, however long it gets. You approve a plan from the summary Plan shows you, so you don't need to read the file.
- **Every approved decision is in `design.md`.** A new session can use the notes in `plan.md`, but they don't stand in for the design.
- Every effort with a work folder has both files, including one that skips the Plan stage.

Requirements in `design.md` have IDs, such as `FR-001` and `NFR-001`, so the plan and tests can refer to them.

### High-impact changes

Code is **high-impact** when a mistake in it could:

- give access or data to someone who shouldn't have it (authentication, authorization, secrets, untrusted input);
- lose or corrupt data (deletion, overwrites, migrations);
- move money;
- send, publish or deploy something that can't be taken back.

When an effort changes such code, `design.md` explains it under "High-impact changes", so you can read the parts that matter without reading a diff. Review writes the section from the final code.

- **Write for someone who programs but hasn't seen this code.** Say what the software did before, what it does now and what goes wrong if the code is wrong.
- **Put the code inside the explanation.** Introduce each snippet with what to look at, and follow it with what it means.
- **Show only the lines that carry the risk**, copied exactly from the committed code. Link to the source file for the rest. **Never paste a diff** or a whole file.
- **Say what wasn't tested** or is still uncertain.

For the feel of code placed in readable prose, see Cloudflare's [post-mortem of 18 November 2025](https://blog.cloudflare.com/18-november-2025-outage/).

### When a change needs a work folder

A change needs **no work folder** when it fits in one session and alters no requirement, interface, module dependency or data ownership. Every other change needs one, unless Define's levels allow Skip for another reason.

If a change that started without one turns out to be bigger, the agent stops, explains why and asks you to move to the Light or Full level of Define.

---

The glossary rules are adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT).

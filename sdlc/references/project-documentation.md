# Project documentation

The standard for the docs of a project that uses this SDLC. Terms are in [vocabulary.md](vocabulary.md). Templates are in [../assets/](../assets/).

## Layout

All standard project docs live in `docs/`, apart from the root `README.md`, `CHANGELOG.md`, `LICENSE`, `AGENTS.md` and `CLAUDE.md`.

```text
docs/
├── README.md              # Index of the docs
├── GLOSSARY.md            # Project language
├── USER_GUIDE.md          # For people using the project (owned by documentation)
├── DEVELOPER_GUIDE.md     # For people maintaining it (owned by documentation)
├── user-guide/
│   └── <topic>.md         # A larger section of the user guide
├── developer-guide/
│   └── <topic>.md         # A larger section of the developer guide
├── architecture/
│   ├── overview.md        # Modules and how they relate
│   └── modules/
│       └── <module>.md    # One per architectural module
├── requests/
│   └── <date>-<slug>.md   # Your written change requests
└── work/                  # For agents, not people
    ├── plans/
    │   └── plan-<date>-<slug>.md       # One per work effort
    └── health-checks/
        └── health-check-<date>.md      # One per health check
```

`USER_GUIDE.md` and `DEVELOPER_GUIDE.md` are the main guides and hold their key sections. The `documentation` skill says which those are and when a larger section gets its own page in `user-guide/` or `developer-guide/`.

`docs/work/` holds only files that agents write, read and manage. Nothing in it is written for you, and you're never asked to read it.

Create a file or folder only when there is something to put in it, and drop the parts of a template that don't apply. Dates are `YYYY-MM-DD`.

## Agent instructions

Instructions for agents go in `AGENTS.md` at the repository root. `CLAUDE.md` beside it contains only `@AGENTS.md`, so that Claude Code reads the same file. Never write instructions into `CLAUDE.md`; if it already holds some, move them to `AGENTS.md`.

## Which documents a project needs

The `documentation` skill covers the root `README.md`, the changelog, the license and the user and developer guides, including which of them a project needs. Every document in `docs/` that this standard describes depends on the project.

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
| Pages in `docs/user-guide/` and `docs/developer-guide/` | Living | Human |
| `docs/architecture/overview.md` | Living | Human |
| `docs/architecture/modules/<module>.md` | Living | Human |
| Root `README.md` | Living | Human |
| `CHANGELOG.md` | Living | Agent |
| `LICENSE` | Living | Human |
| `AGENTS.md` | Living | Human |
| `CLAUDE.md`, which holds only `@AGENTS.md` | Living | Agent |
| Change requests, `docs/requests/` | Record | Human (the agent never edits them) |
| Plan files, `docs/work/plans/` | Record | Agent |
| Health check reports, `docs/work/health-checks/` | Record | Agent |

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
- Module docs and the overview describe the code as it is. Keep proposed changes to an existing module in the plan file until they are built.
- **Don't copy signatures or type definitions.** Code is the source of truth for them. Name each operation, link to where it is defined and say what a caller can't learn from the code's types: meaning, units, constraints, ordering, errors and side effects.
- Signatures and types of what isn't built yet stay in the plan file.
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
- It stays there afterward as a record, is listed in the index, and is linked from the effort's plan file when there is one.

## Health checks

`docs/work/health-checks/` holds the reports of health checks, one `health-check-<date>.md` each. The `sdlc-health-check` skill says when and how.

## Work records

Each work effort is one file, `docs/work/plans/plan-<date>-<slug>.md` ([template](../assets/plan.md)). It holds the whole effort: request, requirements, design, decisions, approvals, delivery plan, progress and outcome. It stays editable while the work is active, then becomes historical. The living docs describe the project afterward.

- **It is written for agents:** complete and accurate enough that a new session can carry on from it alone. Long is fine.
- **You don't read it.** Whatever you have to decide or approve is put to you in the reply, briefly and in plain words.
- **Every approved decision is in it,** and recorded under Approvals. Notes and progress don't change what was approved.

Requirements have IDs, such as `FR-001` and `NFR-001`, so slices and tests can refer to them.

### When a change needs a plan file

A change needs **no plan file** when it fits in one session and alters no requirement, interface, module dependency or data ownership. Every other change needs one, unless Define's levels allow Skip for another reason.

If a change that started without one turns out to be bigger, the agent stops, explains why and asks you to move to the Light or Full level of Define.

---

The glossary rules are adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT).

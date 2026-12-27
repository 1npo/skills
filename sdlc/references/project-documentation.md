# Project documentation

The standard for the docs of a project that uses this SDLC. Terms are in [vocabulary.md](vocabulary.md). Templates are in [../assets/](../assets/).

## Layout

All standard project docs live in `docs/`, apart from the root `README.md` and `LICENSE`.

```text
docs/
├── README.md              # Index of the docs
├── PRD.md                 # Product intent and requirements
├── GLOSSARY.md            # Project language
├── user-guide.md          # For people using the project (owned by docs-project)
├── developer-guide.md     # For people maintaining it (owned by docs-project)
├── architecture/
│   ├── overview.md        # Modules and how they relate
│   └── modules/
│       └── <module>.md    # One per architectural module
├── adr/
│   └── NNNN-<slug>.md     # Architectural decision records
├── requests/
│   └── <date>-<slug>.md   # Your written change requests
├── incidents/
│   └── <date>-<slug>.md   # Serious incidents, written when you ask
├── health-checks/
│   └── <date>.md          # One report per health check
└── work/
    └── <date>-<slug>/
        ├── design.md      # Scope, design and approvals for one effort
        └── plan.md        # Slices, sessions and progress
```

Create a file or folder only when there is something to put in it, and drop the parts of a template that don't apply. Dates are `YYYY-MM-DD`.

## Which documents a project needs

The `docs-project` skill covers the root `README.md`, the license and the user and developer guides, including which of them a project needs. Every document in `docs/` that this standard describes depends on the project.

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
| `PRD.md`, `GLOSSARY.md`, architecture docs | Living | Human |
| Root `README.md`, `LICENSE`, user and developer guides | Living | Human |
| ADRs | Record | Human |
| Change requests | Record | Human (the agent never edits them) |
| `design.md` | Record | Human |
| `plan.md` | Record | Agent (approving it is a Plan step) |
| Incident records | Record | Human |
| Health check reports | Record | Agent |

## Documentation index

`docs/README.md` is a **plain-text tree, never a table**, of the actual current documentation folders and files ([template](../assets/documentation-index.md)).

- Each line has a comment describing the file or folder. Files are labeled `[LIVING|RECORD | HUMAN|AGENT]`.
- No wildcards, placeholder names or files that don't exist.
- Update the tree when docs are added, removed or renamed, and the comments when descriptions or statuses change.
- While a project's conversion to this standard is incomplete, list the uncovered areas in plain text below the tree.

## PRD

`docs/PRD.md` covers the whole project and stays current ([template](../assets/prd.md)).

- Requirements have stable IDs, such as `FR-001` and `NFR-001`. Never reuse a retired ID.
- Each requirement has a status: Proposed, Approved, Implemented or Retired.
- Rank the top three to five quality attributes.
- Keep implementation design out, except for real constraints.

## Architecture overview

`docs/architecture/overview.md` ([template](../assets/architecture-overview.md)) holds the module map, dependencies, data ownership and Mermaid diagrams of important flows. It links to module docs instead of repeating their interfaces.

## Module docs

One doc per architectural module ([template](../assets/module.md)). Modules inside an architectural module are implementation details and need no doc of their own.

- Entries are real headings.
- **Status** is Planned, Partial or Implemented. A new module's doc starts as Planned, and the overview marks it as planned. Partial docs say what is missing.
- Module docs and the overview describe the code as it is. Keep proposed changes to an existing module in `design.md` until they are built.
- Include function signatures and the input and output details callers need: nested fields, optional values, units and constraints. For other interface elements, such as events or file formats, adapt the signature heading. Code is the source of truth for implemented types.
- Behaviors have stable IDs, such as `INVITES-B001`. They guide test cases, and tests reference them. Expected results come from the approved behavior, not from what the code happens to return.

## Glossary

`docs/GLOSSARY.md` holds the project's own language ([template](../assets/glossary.md)).

- Only terms specific to this project. General programming concepts don't belong.
- One term per concept. List the words to avoid beside it.
- Qualify a generic noun that could mean two things with the concept that owns it: "Message Action", not "Action".
- Define what a term is, in one or two sentences. No implementation details, decisions or notes.
- Group terms under subheadings when natural clusters appear.

## ADRs

Write an ADR ([template](../assets/adr.md)) only for a decision that is all of:

1. **hard to reverse**,
2. **surprising without context**, and
3. **the result of a real tradeoff**.

The size of the project or change doesn't matter.

- Keep each section to a sentence or two. Say which alternatives were rejected and why, and which consequences aren't obvious.
- Number them in order: `0001-<slug>.md`, `0002-<slug>.md`.
- An ADR stays **Proposed** until you approve the decision. A declined one is marked Rejected.
- **Never delete an ADR.** A changed decision gets a new ADR. Once it is accepted, mark the old one "Superseded by", link them both ways and keep the old reasoning as it was.

## Change requests

When a change is too long to describe in a message, write it in `docs/requests/<date>-<slug>.md` and give that file to Define.

- You own the file. The agent doesn't edit it.
- It stays there afterward as a record, is listed in the index, and is linked from `design.md` when there is a work folder.

## Incident records and health checks

`docs/incidents/` holds records of serious incidents. `docs/health-checks/` holds the reports of health checks. The `sdlc-maintain` and `sdlc-health-check` skills say when and how.

## Work records

`docs/work/<date>-<slug>/` holds one effort's `design.md` ([template](../assets/design.md)) and `plan.md`. They stay editable while the work is active, then become historical. The living docs describe the project afterward.

### When a change needs a work folder

A change needs **no work folder** when it fits in one session and alters no requirement, interface, module dependency or data ownership. Every other change needs one, unless Define's levels allow Skip for another reason.

If a change that started without one turns out to be bigger, the agent stops, explains why and asks you to move to the Light or Full level of Define.

---

The glossary and ADR rules are adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see [LICENSE](../LICENSE)).

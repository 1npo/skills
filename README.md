# skills

My suite of agent skills.

The core is a set of skills that define my agent-assisted software development workflow (**agentic SDLC**). I use these at each stage of the agentic SDLC to define, plan, build, review, release, and make changes to my projects.

The other skills are useful tools or give the model my preferences and conventions.

## Listing

| Type | Invoked by | Skill | What it does |
|---|---|---|---|
| Conventions | Human or agent | [`documentation`](documentation/SKILL.md) | How to write a project's README, guides and license. |
| SDLC | Human or agent | [`domain-modeling`](domain-modeling/SKILL.md) | Keeps the project's glossary and architectural decision records. |
| Conventions | Human or agent | [`git-workflow`](git-workflow/SKILL.md) | How to commit, branch, merge, push and release. |
| Conventions | Human or agent | [`projects-c`](projects-c/SKILL.md) | Conventions for C projects, including Pebble apps. |
| Conventions | Human or agent | [`projects-py`](projects-py/SKILL.md) | Conventions for Python projects, including their test layout. |
| SDLC | Human or agent | [`sdlc`](sdlc/SKILL.md) | Holds the shared rules and templates that the other SDLC skills load. |
| SDLC | Human or agent | [`sdlc-build`](sdlc-build/SKILL.md) | Builds the plan's sessions on a branch, with tests and docs. |
| SDLC | Human or agent | [`sdlc-define`](sdlc-define/SKILL.md) | Agrees requirements, design and interfaces before any code. |
| SDLC | Human | [`sdlc-explore`](sdlc-explore/SKILL.md) | Interviews me about an idea without starting a change. |
| SDLC | Human | [`sdlc-health-check`](sdlc-health-check/SKILL.md) | Audits a repository against these standards. |
| SDLC | Human or agent | [`sdlc-maintain`](sdlc-maintain/SKILL.md) | Looks into problems in running software, then fixes them or sends them to Define. |
| SDLC | Human or agent | [`sdlc-plan`](sdlc-plan/SKILL.md) | Turns an approved design into a delivery plan of slices and build sessions. |
| SDLC | Human | [`sdlc-release`](sdlc-release/SKILL.md) | Bumps, merges, pushes, watches CI and verifies what was published. |
| SDLC | Human or agent | [`sdlc-review`](sdlc-review/SKILL.md) | Checks the work against its spec, standards and architecture, looks for bugs and fixes what I approve. |
| Conventions | Human or agent | [`unit-tests`](unit-tests/SKILL.md) | How to write and run unit tests in any language. |

## Install

You need Claude Code and git.

```sh
git clone https://github.com/1npo/skills.git ~/.agents/skills
ln -s ~/.agents/skills ~/.claude/skills   # only if ~/.claude/skills doesn't exist yet
```

The skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Agentic SDLC

The agentic SDLC (software development lifecycle) is how I build and look after software, in any project, personal or professional. Each change moves through stages in which I make the decisions and an agent carries out the work, and what I learn from running the software starts the next change. Where a team or employer process applies, [it comes first](sdlc/references/team-processes.md).

### Stages

```mermaid
block-beta
    columns 5
    space Define(("&nbsp;&nbsp;Define&nbsp;&nbsp;")) space Plan(("&nbsp;&nbsp;&nbsp;Plan&nbsp;&nbsp;&nbsp;")) space
    space:5
    Maintain(("Maintain")) space space space Build(("&nbsp;&nbsp;&nbsp;Build&nbsp;&nbsp;&nbsp;"))
    space:5
    space Release(("&nbsp;Release&nbsp;")) space Review(("&nbsp;Review&nbsp;")) space

    Define --> Plan
    Plan --> Build
    Build --> Review
    Review --> Release
    Release --> Maintain
    Maintain --> Define
```

| Stage | Skill | Invoked by | Purpose | Ends with | Example |
|---|---|---|---|---|---|
| Define | [`sdlc-define`](sdlc-define/SKILL.md) | Human or agent | Agree what to build and how to structure it, including architecture and interfaces | Approved requirements and design | `/sdlc-define add team invitations` |
| Plan | [`sdlc-plan`](sdlc-plan/SKILL.md) | Human or agent | Decide how to deliver it, as slices and build sessions | An approved plan | `/sdlc-plan <work>/design.md` |
| Build | [`sdlc-build`](sdlc-build/SKILL.md) | Human or agent | Implement and verify it on a branch, keeping docs in step | Working changes that pass checks | `/sdlc-build session 1 of <work>/plan.md` |
| Review | [`sdlc-review`](sdlc-review/SKILL.md) | Human or agent | Check the work against its spec, standards and architecture, look for bugs and fix what I approve | Accepted work with matching docs | `/sdlc-review <work>` |
| Release | [`sdlc-release`](sdlc-release/SKILL.md) | Human | Make it available safely | A verified release | `/sdlc-release 1.4.0` |
| Maintain | [`sdlc-maintain`](sdlc-maintain/SKILL.md) | Human or agent | Keep released software useful and healthy | Needs assessed and routed | `/sdlc-maintain users get invitation emails twice` |
| Before Define | [`sdlc-explore`](sdlc-explore/SKILL.md) | Human | Interview me about an idea without starting a change | - | `/sdlc-explore should this tool use SQLite or flat files?` |
| Design | [`domain-modeling`](domain-modeling/SKILL.md) | Human or agent (mostly agent) | Keep the project's glossary and architectural decision records | - | `/domain-modeling is it "invite" or "invitation"?` |
| Any time | [`sdlc-health-check`](sdlc-health-check/SKILL.md) | Human | Audit a project against the standard | - | `/sdlc-health-check` |
| All | [`sdlc`](sdlc/SKILL.md) | Human or agent (mostly agent) | Hold the shared rules and templates that the other skills load | - | `/sdlc what counts as an interface change?` |

`<work>` is a folder such as `docs/work/2026-12-27-team-invites`.

### Principles

- **I stay the designer.** I approve requirements, design, interfaces and plans, and I should be able to reason about what I approve.
- **Written artifacts carry decisions** between sessions and give reviews something to check against.
- **Every change to a project starts with Define.** Define decides how much process the change needs, which can be none.
- **Feedback goes backward from any stage.** Building or reviewing can expose a bad plan, requirement or design. Changed requirements, design or interfaces need renewed approval.
- **Verification happens throughout Build.** Review is a separate assessment of the result.
- **Every personal project follows the standard at some level.** Not every project needs every document, but what it has conforms to the relevant parts of these skills.
- **Projects are checked against the current standard.** No process versions are tracked.

### Between the stages

- **Define includes design**, not only requirements. It can expose weak assumptions, but it doesn't replace research into whether an idea is worth pursuing.
- **Each stage ends with a priming prompt** for the next: one sentence that I paste into a new session, as [handoffs](sdlc/references/handoffs.md) describes.

### Docs and skills

**Documents own how I work. Skills own how the agent carries it out.** The test: if changing something changes how I work, it belongs in a document; if it changes only agent execution, it belongs in a skill.

| Documents own | Skills own |
|---|---|
| The lifecycle and principles | When and how a skill is invoked |
| Stages, steps and level rules | How the agent performs the steps |
| Inputs, outputs and completion criteria | Tool use and subagent instructions |
| My decisions and approval gates | How to ask questions and handle interruptions |
| Vocabulary, standards and model policy | Which documents and templates to load |

- Skills read the documents instead of restating them.
- If a skill and a document conflict, the skill stops and reports the conflict.
- Shared rules and templates live in the `sdlc` skill. Each stage's procedure lives with its stage skill. The [SDLC index](sdlc/README.md) lists them all.
- All these files, including every `SKILL.md`, are living and controlled by me.

#### Project docs layout

A project that uses the SDLC keeps its standard docs in `docs/`, apart from the root `README.md` and `LICENSE`:

```text
docs/
├── README.md              # Index of the docs
├── PRD.md                 # Product intent and requirements
├── GLOSSARY.md            # Project language
├── user-guide.md          # For people using the project (owned by documentation)
├── developer-guide.md     # For people maintaining it (owned by documentation)
├── architecture/
│   ├── overview.md        # Modules and how they relate
│   └── modules/
│       └── <module>.md    # One per architectural module
├── adr/
│   └── NNNN-<slug>.md     # Architectural decision records
├── requests/
│   └── <date>-<slug>.md   # My written change requests
├── incidents/
│   └── <date>-<slug>.md   # Serious incidents, written when I ask
├── health-checks/
│   └── <date>.md          # One report per health check
└── work/
    └── <date>-<slug>/
        ├── design.md      # Scope, design and approvals for one effort
        └── plan.md        # Slices, sessions and progress
```

- **Create a file or folder only when there is something to put in it.** Dates are `YYYY-MM-DD`.
- **Living documents** describe the project as it is now and are kept current. **Records** preserve a decision or an individual effort.
- **Changes in meaning need my approval**, except in the agent-maintained files: `docs/README.md`, `plan.md` and health check reports. I approve a plan as part of the Plan stage.
- **A work folder is skipped** only when a change fits in one session and alters no requirement, interface, module dependency or data ownership, or when Define's levels allow Skip for another reason.

The [project documentation standard](sdlc/references/project-documentation.md) has the full rules.

## Documentation

- [SDLC index](sdlc/README.md): every SDLC document and template
- [Project documentation standard](sdlc/references/project-documentation.md): what goes in a project's `docs/`
- [Handoffs](sdlc/references/handoffs.md): fresh sessions and priming prompts
- [Model policy](sdlc/references/model-policy.md): which model to use when

## Acknowledgements

- Thank you to [Matt Pocock](https://github.com/mattpocock), whose [skills](https://github.com/mattpocock/skills) gave me three starting points:
  - `grilling`, now the [interview technique](sdlc/references/grilling.md)
  - `codebase-design`, now the [vocabulary](sdlc/references/vocabulary.md), [design principles](sdlc/references/design-principles.md) and [design it twice](sdlc-define/references/design-it-twice.md)
  - [`domain-modeling`](domain-modeling/SKILL.md), still its own skill

## License

MIT. See [LICENSE](LICENSE). Text adapted from Matt Pocock's skills is under [their MIT license](LICENSE-mattpocock).

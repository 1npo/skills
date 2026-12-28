# skills

My suite of agent skills.

The core is a set of skills that define my agent-assisted software development workflow (**agentic SDLC**). I use these skills at each stage of the agentic SDLC to define, plan, build, review, release, and make changes to my personal projects.

The other skills are useful tools or give the agent my preferences and conventions.

## Listing

| Type | Skill | What it does |
|---|---|---|
| Conventions | [`documentation`](documentation/SKILL.md) | How to write a project's README, guides and license. |
| SDLC | [`domain-modeling`](domain-modeling/SKILL.md) | Keeps the project's glossary. |
| Conventions | [`git-workflow`](git-workflow/SKILL.md) | How to commit, branch, merge, push and release. |
| Conventions | [`projects-c`](projects-c/SKILL.md) | Conventions for C projects, including Pebble apps. |
| Conventions | [`projects-py`](projects-py/SKILL.md) | Conventions for Python projects, including their test layout. |
| SDLC | [`sdlc`](sdlc/SKILL.md) | Holds the shared rules and templates that the other SDLC skills load. |
| SDLC | [`sdlc-build`](sdlc-build/SKILL.md) | Builds an approved design or its plan's sessions on a branch, with tests and docs. |
| SDLC | [`sdlc-define`](sdlc-define/SKILL.md) | Agrees requirements, design and interfaces before any code. |
| SDLC | [`sdlc-explore`](sdlc-explore/SKILL.md) | Interviews me about an idea without starting a change. |
| SDLC | [`sdlc-health-check`](sdlc-health-check/SKILL.md) | Audits a repository against these standards. |
| SDLC | [`sdlc-maintain`](sdlc-maintain/SKILL.md) | Looks into problems in running software, then fixes them or sends them to Define. |
| SDLC | [`sdlc-plan`](sdlc-plan/SKILL.md) | Turns an approved design into a delivery plan of slices and build sessions. |
| SDLC | [`sdlc-release`](sdlc-release/SKILL.md) | Bumps, merges, pushes, watches CI and verifies what was published. |
| SDLC | [`sdlc-review`](sdlc-review/SKILL.md) | Checks the work against its spec, standards and architecture, looks for bugs and fixes what I approve. |
| Conventions | [`unit-tests`](unit-tests/SKILL.md) | How to write and run unit tests in any language. |

## Install

You need Claude Code and git.

```sh
git clone https://github.com/1npo/skills.git ~/.agents/skills
ln -s ~/.agents/skills ~/.claude/skills   # only if ~/.claude/skills doesn't exist yet
```

The skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Agentic SDLC

This is my current workflow for agent-assisted software development. It's a traditional SDLC process reshaped to account for the fact that agents now write most code and draft most documentation.

My goals in defining this workflow with agent skills are to:

1. Establish a structured process for shipping personal software with agents
1. Keep consistent human-readable documentation across all my projects
1. Stay in the loop when making changes to any of my projects
1. Stay aware of the design and behavior of my software as it changes

### Stages

```mermaid
block-beta
    columns 5
    Start(["Start"]) Define(("&nbsp;&nbsp;1 · Define&nbsp;&nbsp;")) space Plan(("&nbsp;&nbsp;&nbsp;2 · Plan&nbsp;&nbsp;&nbsp;")) space
    space:5
    Maintain(("6 · Maintain")) space space space Build(("&nbsp;&nbsp;&nbsp;3 · Build&nbsp;&nbsp;&nbsp;"))
    space:5
    space Release(("5 · Release")) space Review(("&nbsp;4 · Review&nbsp;")) space

    Start --> Define
    Define --> Plan
    Define -- "skip Plan if one session" --> Build
    Plan --> Build
    Build --> Review
    Review --> Release
    Release --> Maintain
    Maintain -- "repeat" --> Define

    style Start fill:#1a7f37,stroke:#1a7f37,color:#ffffff
    style Define fill:#1a7f37,stroke:#1a7f37,color:#ffffff
    style Maintain fill:#8250df,stroke:#8250df,color:#ffffff
```

The six main stages, in order:

| Step | Stage | Skill | Invoked by | Purpose | Ends with | Example |
|---|---|---|---|---|---|---|
| 1 | Define | [`sdlc-define`](sdlc-define/SKILL.md) | | Agree what to build and how to structure it, including architecture and interfaces | Approved requirements and design | `/sdlc-define add team invitations` |
| 2 | Plan | [`sdlc-plan`](sdlc-plan/SKILL.md) | | Decide how to deliver it, as slices and build sessions, if the work can't be done in one session | An approved plan | `/sdlc-plan <work>/design.md` |
| 3 | Build | [`sdlc-build`](sdlc-build/SKILL.md) | | Implement it and verify it with tests on a branch, keeping docs in step | Working changes that pass checks | `/sdlc-build session 1 of <work>/plan.md` |
| 4 | Review | [`sdlc-review`](sdlc-review/SKILL.md) | | Check the work against its spec, standards and architecture, look for bugs and fix what I approve | Accepted work with matching docs | `/sdlc-review <work>` |
| 5 | Release | [`sdlc-release`](sdlc-release/SKILL.md) | Human only | Make it available safely | A verified release | `/sdlc-release 1.4.0` |
| 6 | Maintain | [`sdlc-maintain`](sdlc-maintain/SKILL.md) | | Keep released software useful and healthy | Needs assessed and routed | `/sdlc-maintain users get invitation emails twice` |

Skills that support the stages:

| Stage | Skill | Invoked by | Purpose | Example |
|---|---|---|---|---|
| Before Define | [`sdlc-explore`](sdlc-explore/SKILL.md) | Human only | Interview me about an idea without starting a change | `/sdlc-explore should this tool use SQLite or flat files?` |
| Design | [`domain-modeling`](domain-modeling/SKILL.md) | Mostly agent | Keep the project's glossary | `/domain-modeling is it "invite" or "invitation"?` |
| Any time | [`sdlc-health-check`](sdlc-health-check/SKILL.md) | Human only | Audit a project against the standard | `/sdlc-health-check` |
| All | [`sdlc`](sdlc/SKILL.md) | Mostly agent | Hold the shared rules and templates that the other skills load | `/sdlc what counts as an interface change?` |

`<work>` is a folder such as `docs/work/2026-12-27-team-invites`.

### Principles

- **I stay the designer.** I approve requirements, design, interfaces and plans, and I should be able to reason about what I approve.
- **Written artifacts carry decisions** between sessions and give reviews something to check against.
- **Every change to a project starts with Define.** Define decides how much process the change needs, which can be none.
- **Feedback goes backward from any stage.** Building or reviewing can expose a bad plan, requirement or design. Changed requirements, design or interfaces need renewed approval.
- **Verification happens throughout Build.** Review is a separate assessment of the result.
- **I read the design, agents work from the plan.** `design.md` is a short account of what an effort set out to do and what it produced, with the relevant code explained when a change is high-impact. `plan.md` holds the agents' plan, notes and progress.
- **Every personal project follows the standard at some level.** Not every project needs every document, but what it has conforms to the relevant parts of these skills.
- **Projects are checked against the current standard.** No process versions are tracked.

### Between the stages

- **Define includes design**, not only requirements. It can expose weak assumptions, but it doesn't replace research into whether an idea is worth pursuing.
- **Define can prototype.** When I need to use something to say what I want, agents build throwaway versions before I approve the requirements.
- **The Plan stage is skipped** when a change fits in one build session: `/sdlc-build <work>/design.md`. Progress still goes in `plan.md`.
- **Each stage ends with a priming prompt** for the next: one sentence that I paste into a new session, as [handoffs](sdlc/references/handoffs.md) describes.

### Project documentation layout

A project that uses this workflow keeps its standard docs in `docs/`:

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
│   └── <date>-<slug>.md   # My written change requests
├── health-checks/
│   └── <date>.md          # One report per health check
└── work/
    └── <date>-<slug>/
        ├── design.md      # For me: what was asked, designed and produced
        └── plan.md        # For agents: plan, notes and progress
```

- **Living documents** describe the project as it is now and are kept current.
- **Records** preserve a decision or an individual effort.
- **Changes in meaning need my approval**, except in what the agent maintains: `docs/README.md`, `plan.md`, health check reports and the Outcome section of `design.md`. I approve a plan as part of the Plan stage.
- **A work folder is skipped** only when a change fits in one session and alters no requirement, interface, module dependency or data ownership, or when Define's levels allow Skip for another reason.

The [project documentation standard](sdlc/references/project-documentation.md) has the full rules.

## Acknowledgements

- Thank you to [Matt Pocock](https://github.com/mattpocock), whose [skills](https://github.com/mattpocock/skills) gave me three starting points:
  - `grilling`, now the [interview technique](sdlc/references/grilling.md)
  - `codebase-design`, now the [vocabulary](sdlc/references/vocabulary.md), [design principles](sdlc/references/design-principles.md) and [design it twice](sdlc-define/references/design-it-twice.md)
  - [`domain-modeling`](domain-modeling/SKILL.md), still its own skill

## License

MIT. See [LICENSE](LICENSE). Text adapted from Matt Pocock's skills is under [their MIT license](LICENSE-mattpocock).

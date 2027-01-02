# skills

My suite of agent skills.

The core is a set of skills that define my agent-assisted software development workflow (**agentic SDLC**). I use these skills at each stage of the agentic SDLC to define, plan, build, review, release, and make changes to my personal projects.

The other skills are useful tools or give the agent my preferences and conventions.

## Listing

| Type | Skill | What it does |
|---|---|---|
| Conventions | [`documentation`](documentation/SKILL.md) | How to write a project's README, changelog, guides and license. |
| SDLC | [`domain-modeling`](domain-modeling/SKILL.md) | Keeps the project's glossary. |
| Conventions | [`git-workflow`](git-workflow/SKILL.md) | How to commit, branch, merge, push and release. |
| Tools | [`learn`](learn/SKILL.md) | Records what an agent did wrong, then turns those records into skill changes. Human only. |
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
| SDLC | [`sdlc-review`](sdlc-review/SKILL.md) | Checks the work against its spec, standards and architecture, looks for bugs, fixes them and shows me the outcome. |
| Conventions | [`ui-elements`](ui-elements/SKILL.md) | What goes on screen: data as data, and no subtext. |
| Conventions | [`ui-qa`](ui-qa/SKILL.md) | Has the agent judge and fix its UI work, then shows me HTML replicas of it. |
| Conventions | [`unit-tests`](unit-tests/SKILL.md) | How to write and run unit tests in any language. |

## Install

You need Claude Code and git. `ui-qa` also needs Python with [Playwright](https://playwright.dev/python/) and Chromium to make replicas.

```sh
git clone https://github.com/1npo/skills.git ~/.agents/skills
ln -s ~/.agents/skills ~/.claude/skills   # only if ~/.claude/skills doesn't exist yet
```

The skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Agentic SDLC

This is my current workflow for agent-assisted software development. It's a traditional SDLC process reshaped to account for the fact that agents now write most if not all code and draft most of the documentation.

My goals in defining this workflow with agent skills are to:

1. Establish a structured process for shipping personal software with agents
1. Keep consistent human-readable documentation across all my projects
1. Stay in the loop when making changes to any of my projects
1. Stay aware of the design and behavior of my software as it changes
1. Experiment with this workflow and refine it before adopting it at work

It works like this:

* I start each step in this process with a skill using a slash-command
* The agent performs the task for that step and I review its output
  * **If I'm happy with the output**, it starts the next step or gives me a prompt I can use to start the next step myself in a new session
  * **If I'm not happy with the output**, I ask it to try again with some changes, then review its output
  * Repeat until I'm happy with its output
* Completing one cycle of this process produces a new application or a change to an existing application

The hypothesis is that following a structured process like this will help make sure that:

* Change requests are well-thought-out
* Conventions are followed when implementing changes
* Gates, checks, and reviews are performed when and how they should be
* Documentation for human review is clearly defined, concise, relevant, and digestible
* Human- and agent-managed documentation (eg, plan, session, memory, or learning files) are kept separate
* All documentation is maintained and kept current and aligned with the codebase
* All projects following this process are built and documented consistently
* This suite of skills can be modified quickly to account for:
  * Poor agent performance on certain tasks
  * Changes in taste, conventions, toolkit, or SDLC process
  * [The Bitter Lesson](#the-bitter-lesson)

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
| 2 | Plan | [`sdlc-plan`](sdlc-plan/SKILL.md) | | Decide how to deliver it, as slices and build sessions, if the work can't be done in one session | An approved plan | `/sdlc-plan <plan>` |
| 3 | Build | [`sdlc-build`](sdlc-build/SKILL.md) | | Implement it and verify it with tests on a branch, keeping docs in step | Working changes that pass checks | `/sdlc-build session 1 of <plan>` |
| 4 | Review | [`sdlc-review`](sdlc-review/SKILL.md) | | Check the work against its spec, standards and architecture, look for bugs, fix them and show me the outcome | Accepted work with matching docs | `/sdlc-review <plan>` |
| 5 | Release | [`sdlc-release`](sdlc-release/SKILL.md) | Human only | Make it available safely | A verified release | `/sdlc-release 1.4.0` |
| 6 | Maintain | [`sdlc-maintain`](sdlc-maintain/SKILL.md) | | Keep released software useful and healthy | Needs assessed and routed | `/sdlc-maintain users get invitation emails twice` |

Skills that support the stages:

| Stage | Skill | Invoked by | Purpose | Example |
|---|---|---|---|---|
| Before Define | [`sdlc-explore`](sdlc-explore/SKILL.md) | Human only | Interview me about an idea without starting a change | `/sdlc-explore should this tool use SQLite or flat files?` |
| Design | [`domain-modeling`](domain-modeling/SKILL.md) | Mostly agent | Keep the project's glossary | `/domain-modeling is it "invite" or "invitation"?` |
| Any time | [`sdlc-health-check`](sdlc-health-check/SKILL.md) | Human only | Audit a project against the standard | `/sdlc-health-check` |
| All | [`sdlc`](sdlc/SKILL.md) | Mostly agent | Hold the shared rules and templates that the other skills load | `/sdlc what counts as an interface change?` |

`<plan>` is a file such as `docs/work/plans/plan-2026-12-27-team-invites.md`.

### Project documentation layout

A project that uses this workflow keeps its documentation in this layout:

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
│   └── <date>-<slug>.md   # My written change requests
└── work/                  # For agents, not people
    ├── plans/
    │   └── plan-<date>-<slug>.md       # One per work effort
    └── health-checks/
        └── health-check-<date>.md      # One per health check
```

The [project documentation standard](sdlc/references/project-documentation.md) has the full rules.

## The Bitter Lesson

The Bitter Lesson is a brief [essay](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) where Rich Sutton argues that in the long run, general methods that rely on computation will beat methods that rely on human domain knowledge.

When applied to AI agents, this means that hand-coded rules about how an agent should behave (ie, agent skills) will stop being helpful, or even degrade the model's performance, as LLMs get better.

So while skills can be very helpful, they can also become obsolete, so it helps to keep your skill suite flexible and adaptable.

## Acknowledgements

* Thank you to [Matt Pocock](https://github.com/mattpocock), whose [skills](https://github.com/mattpocock/skills) gave me three starting points:
  * `grilling`, now the [interview technique](sdlc/references/grilling.md)
  * `codebase-design`, now the [vocabulary](sdlc/references/vocabulary.md), [design principles](sdlc/references/design-principles.md) and [design it twice](sdlc-define/references/design-it-twice.md)
  * [`domain-modeling`](domain-modeling/SKILL.md), still its own skill

## License

MIT. See [LICENSE](LICENSE). Text adapted from Matt Pocock's skills is under [their MIT license](LICENSE-mattpocock).

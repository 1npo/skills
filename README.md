# skills

My agent skills for [Claude Code](https://code.claude.com/docs). Their core is my software lifecycle (the **SDLC**): the stages a change goes through, what I approve at each one and how the agent carries it out. The other skills cover how I like git, documentation and particular languages handled.

> [!IMPORTANT]
> **Start with [The SDLC](sdlc/references/sdlc.md).** It defines the stages, principles and structure that the skills are built around.

```text
   ┌──→ Define → Plan → Build → Review → Release ──┐
   │                                               │
   └─────────────────  Maintain  ←─────────────────┘
```

## Skills

### SDLC (the core)

| Stage | Skill | What it does |
|---|---|---|
| Define | [`sdlc-define`](sdlc-define/SKILL.md) | Agrees requirements, design and interfaces before any code. Every change starts here. |
| Plan | [`sdlc-plan`](sdlc-plan/SKILL.md) | Turns an approved design into a delivery plan of slices and build sessions. |
| Build | [`sdlc-build`](sdlc-build/SKILL.md) | Builds the plan's sessions on a branch, with tests and docs. |
| Review | [`sdlc-review`](sdlc-review/SKILL.md) | Checks the work against its spec, standards and architecture, looks for bugs and fixes what you approve. |
| Release | [`sdlc-release`](sdlc-release/SKILL.md) | Bumps, merges, pushes, watches CI and verifies what was published. |
| Maintain | [`sdlc-maintain`](sdlc-maintain/SKILL.md) | Looks into problems in running software, then fixes them or sends them to Define. |
| All | [`sdlc`](sdlc/SKILL.md) | Holds the shared rules and templates that the other SDLC skills load. |
| Any time | [`sdlc-health-check`](sdlc-health-check/SKILL.md) | Audits a repository against these standards. |
| Before Define | [`sdlc-explore`](sdlc-explore/SKILL.md) | Interviews you about an idea without starting a change. |
| Design | [`domain-modeling`](domain-modeling/SKILL.md) | Keeps the project's glossary and architectural decision records. |

Only you can start `sdlc-release`, `sdlc-health-check` and `sdlc-explore`; the agent can start the others.

### Supporting

| Skill | What it does |
|---|---|
| [`git-workflow`](git-workflow/SKILL.md) | How to commit, branch, merge, push and release. |
| [`docs-project`](docs-project/SKILL.md) | How to write a project's README, guides and license. |
| [`py-projects`](py-projects/SKILL.md) | Conventions for Python projects. |
| [`py-unit-tests`](py-unit-tests/SKILL.md) | How to write and run Python unit tests. |
| [`c-projects`](c-projects/SKILL.md) | Conventions for C projects, including Pebble apps. |

## Built to outlast model upgrades

Rich Sutton's [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) is that general methods that make use of more computation end up beating methods built on what people think they know. As models improve, much of the harness around them, including some skills, will become obsolete.

Most of these skills try to be resistant to that. They should mostly stay relevant because they are primarily about my workflow and preferences: what I want to approve, how I want work recorded and handed over, and how I like things done. A better model still has to be told those.

## Usage

In Claude Code, start a change by describing it:

```text
/sdlc-define add team invitations
```

Each stage ends with a one-sentence prompt for the next, which you paste into a new session. See the [command table](sdlc/README.md#command-table) for every command with an example.

## Install

You need Claude Code and git.

```sh
git clone https://github.com/1npo/skills.git ~/.agents/skills
ln -s ~/.agents/skills ~/.claude/skills   # only if ~/.claude/skills doesn't exist yet
```

The skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Goals and status

These record how I work, so expect opinions rather than general-purpose defaults. Fork and adapt them.

Status: active, a solo personal project. **Note (2026-12-27):** the SDLC skills are new and have mostly been tried on throwaway projects. Parts of `py-projects` and `c-projects` are still TODO.

## Documentation

- [The SDLC](sdlc/references/sdlc.md): stages, principles and the split between documents and skills
- [SDLC index](sdlc/README.md): every SDLC document and template
- [Project documentation standard](sdlc/references/project-documentation.md): what goes in a project's `docs/`
- [Handoffs](sdlc/references/handoffs.md): fresh sessions and priming prompts
- [Model policy](sdlc/references/model-policy.md): which model to use when

## Acknowledgements

Thank you to [Matt Pocock](https://github.com/mattpocock), whose [skills](https://github.com/mattpocock/skills) gave me three starting points:

- `grilling`, now the [interview technique](sdlc/references/grilling.md)
- `codebase-design`, now the [vocabulary](sdlc/references/vocabulary.md), [design principles](sdlc/references/design-principles.md) and [design it twice](sdlc-define/references/design-it-twice.md)
- [`domain-modeling`](domain-modeling/SKILL.md), still its own skill

## License

MIT. See [LICENSE](LICENSE). Text adapted from Matt Pocock's skills is under [their MIT license](LICENSE-mattpocock).

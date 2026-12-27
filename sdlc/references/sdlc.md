# The SDLC

How you build and look after software, in any project, personal or professional. In these documents "you" is the person who owns the process, and "the agent" is whatever carries it out with you.

Where a team or employer process applies, read [team-processes.md](team-processes.md) first.

## Stages

```text
   ┌──→ Define → Plan → Build → Review → Release ──┐
   │                                               │
   └─────────────────  Maintain  ←─────────────────┘
```

| Stage | Purpose | Ends with | Skill | Status |
|---|---|---|---|---|
| **Define** | Agree what to build and how it should be structured, including architecture and interfaces | Approved requirements and design | `sdlc-define` | Defined |
| **Plan** | Decide how to deliver it | An approved plan | `sdlc-plan` (not built) | Manual |
| **Build** | Implement and verify it, keeping docs synchronized | Working changes that pass checks | `sdlc-build` (not built) | Manual |
| **Review** | Assess, fix and reconcile | Accepted work with matching docs | `sdlc-review` (not built) | Manual |
| **Release** | Make it available safely | A verified release | `sdlc-release` (only if needed) | Manual |
| **Maintain** | Keep released software useful and healthy | Needs assessed and routed | `sdlc-maintain` (not built) | Manual |

**Status** means:

- **Defined:** the procedure is written down and a skill carries it out.
- **Manual:** expectations are described here; you and the agent follow them without a stage skill.
- **Not yet defined:** nothing is settled yet.

A stage gets a skill only when there is a repeatable procedure for it to carry out.

## Principles

- **You stay the designer.** You approve requirements, design, interfaces and plans, and you should be able to reason about what you approve.
- **Written artifacts carry decisions** between sessions and give reviews something to check against.
- **Every change to a project starts with Define.** Define decides how much process the change needs, which can be none.
- **Feedback goes backward from any stage.** Building or reviewing can expose a bad plan, requirement or design. Changed requirements, design or interfaces need renewed approval.
- **Verification happens throughout Build.** Review is a separate assessment of the result.
- **Projects are checked against the current standard.** No process versions are tracked.

## Define

The procedure is in the `sdlc-define` skill. Define includes design, not only requirements. It can expose weak assumptions, but it doesn't replace research into whether an idea is worth pursuing.

## Plan

Start planning as [handoffs.md](handoffs.md) describes. The planner reads the work's `design.md`, the docs it links and the code, and writes `plan.md` in the same work folder. It contains:

- scope and source documents;
- ordered vertical slices and their dependencies;
- acceptance criteria and verification for each slice;
- a coverage table: every in-scope requirement and changed behavior, the slice that delivers it and how it is verified;
- how slices group into sessions, laid out as [handoffs.md](handoffs.md) describes, with a model for each ([model-policy.md](model-policy.md));
- progress, deviations and the latest priming prompt.

**You approve the plan before anything is built.**

- A **walking skeleton** is the thinnest working path through the important parts of the system, such as a request that passes from the UI through a module and storage to a fake email sender and back. Start with one unless an existing proven path already covers it.
- A **vertical slice** produces an observable, testable result ("create and view a pending invite"), rather than one layer ("the whole database"). Group small slices into one session when sensible.
- Some broad refactors need a **staged migration** instead of vertical slices.

| Requirement or behavior | Slice | Verification |
|---|---|---|
| `FR-004`: invite a teammate | 1 | End-to-end test |
| `INVITES-B001`: no duplicate pending invite | 3 | Interface behavior test |
| `NFR-002`: authorized users only | 1 | Permission failure tests |

## Build

- Follow the approved plan, one session at a time, on the plan's vertical slices.
- Implement and verify together.
- Keep docs synchronized as you go, under [change-protocol.md](change-protocol.md).
- Each session records its results and hands off as [handoffs.md](handoffs.md) describes.

## Review

Review assesses the finished work from three directions:

- **Spec:** the requested behavior was built, without unrequested scope.
- **Standards:** project conventions and code quality are met.
- **Architecture:** interfaces, dependencies and data ownership are respected, and the docs are current.

Review also owns **reconciliation**: fix the findings, reconcile the code and docs with the requirements and design, recheck what changed, and review it again where needed. Approved deviations are recorded. Accepted work has its `design.md` marked Done.

## Release

Release depends on the project: deploying a service, publishing a package or delivering an installer. Use the project's own pipeline and runbooks, and verify the result. It stays manual unless a repeatable procedure appears.

## Maintain

Maintain is the junction between the end of one loop and the start of the next. It covers:

- **Support** users and answer questions.
- **Observe** the running or released software.
- **Learn** from how it is used.
- **Assess** the changes that are needed.
- **Route** them. Software changes start at Define, however small.
- **Retire** software, or decide to.

Investigation and operational actions, such as restarting a service, can happen within Maintain. An urgent mitigation, such as a rollback, may follow a release or incident procedure, with deferred checks and docs completed afterward.

## Health check

A health check looks for documentation gaps, drift between docs and code, and other departures from the standard. It works across the whole lifecycle and isn't a stage. It uses the same standard files as the stages do, and reports every real gap however it arose, including a requirement added to the standard after the project was set up. It has no skill yet.

## Exploring an idea

`/sdlc-explore` interviews you about an idea without starting a change. It isn't a stage.

## Docs and skills

**Documents own how you work. Skills own how the agent carries it out.** The test: if changing something changes how you work, it belongs in a document; if it changes only agent execution, it belongs in a skill.

| Documents own | Skills own |
|---|---|
| The lifecycle and principles | When and how a skill is invoked |
| Stages, steps and level rules | How the agent performs the steps |
| Inputs, outputs and completion criteria | Tool use and subagent instructions |
| Your decisions and approval gates | How to ask questions and handle interruptions |
| Vocabulary, standards and model policy | Which documents and templates to load |

- Skills read the documents instead of restating them.
- If a skill and a document conflict, the skill stops and reports the conflict.
- Shared rules and templates live in the `sdlc` skill. Each stage's procedure lives with its stage skill.
- All these files, including every `SKILL.md`, are living and controlled by you.

## Skill structure

- Each skill is a self-contained folder that works when placed directly in a skills folder, with no wrapper folder or plugin.
- The folder name matches the `name` in its `SKILL.md`, and the skill conforms to the [Agent Skills specification](https://agentskills.io/specification).
- Within a skill, use relative paths that stay inside its folder. Between skills, refer to a skill by name, never by path.
- Keep `SKILL.md` short, with detail in `references/` and templates in `assets/`.
- A skill that other skills depend on must stay loadable by the agent.

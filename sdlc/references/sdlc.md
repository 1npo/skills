# The Agentic SDLC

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
| **Plan** | Decide how to deliver it | An approved plan | `sdlc-plan` | Defined |
| **Build** | Implement and verify it, keeping docs synchronized | Working changes that pass checks | `sdlc-build` | Defined |
| **Review** | Assess, fix and reconcile | Accepted work with matching docs | `sdlc-review` | Defined |
| **Release** | Make it available safely | A verified release | `sdlc-release` | Defined |
| **Maintain** | Keep released software useful and healthy | Needs assessed and routed | `sdlc-maintain` | Defined |

**Status** means:

- **Defined:** the procedure is written down and a skill carries it out.
- **Manual:** expectations are described; you and the agent follow them without a stage skill.
- **Not yet defined:** nothing is settled yet.

A stage gets a skill only when there is a repeatable procedure for it to carry out. Each skill holds its stage's procedure.

You and the agent can start Define, Plan, Build, Review and Maintain. **Only you can start Release**, the health check and exploring.

## Principles

- **You stay the designer.** You approve requirements, design, interfaces and plans, and you should be able to reason about what you approve.
- **Written artifacts carry decisions** between sessions and give reviews something to check against.
- **Every change to a project starts with Define.** Define decides how much process the change needs, which can be none.
- **Feedback goes backward from any stage.** Building or reviewing can expose a bad plan, requirement or design. Changed requirements, design or interfaces need renewed approval.
- **Verification happens throughout Build.** Review is a separate assessment of the result.
- **Every personal project follows the standard at some level.** Not every project needs every document, but what it has conforms to the relevant parts of these skills.
- **Projects are checked against the current standard.** No process versions are tracked.

## Between the stages

- **Define** includes design, not only requirements. It can expose weak assumptions, but it doesn't replace research into whether an idea is worth pursuing.
- Each phase ends with a priming prompt for the next, as [handoffs.md](handoffs.md) describes.

## Health check

A health check audits a project against the standard. It works across the whole lifecycle and isn't a stage. The `sdlc-health-check` skill holds its procedure.

## Exploring an idea

Exploring isn't a stage. The `sdlc-explore` skill holds its procedure.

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

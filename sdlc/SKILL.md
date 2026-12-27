---
name: sdlc
description: Shared rules for the user's software lifecycle - stages, vocabulary, design principles, project documentation standard, change protocol, team processes, handoffs, model policy, interview technique and templates. Load before designing or restructuring code, writing or changing a project's docs/ files, changing an interface, module dependency or data ownership, planning or building from a docs/work/ design.md or plan.md, or writing a priming prompt, and whenever another skill says to load sdlc.
---

# SDLC

The documents in this folder say how the work is done. Read the ones the task needs and follow them as written. Don't restate them in your own version.

## First

If a team or employer process applies, or might, read [team-processes.md](references/team-processes.md) before anything else.

## What to read

| Task | Read |
|---|---|
| Understand the stages, or where a request belongs | [sdlc.md](references/sdlc.md) |
| Any discussion that uses design terms | [vocabulary.md](references/vocabulary.md) |
| Any design or restructuring of code, at any size | [vocabulary.md](references/vocabulary.md), [design-principles.md](references/design-principles.md) |
| Read or write a project's `docs/` | [project-documentation.md](references/project-documentation.md) |
| Change an interface, module dependency or data ownership | [change-protocol.md](references/change-protocol.md) |
| End a phase or write a priming prompt | [handoffs.md](references/handoffs.md), [model-policy.md](references/model-policy.md), [handoff-prompt.md](assets/handoff-prompt.md) |
| Interview the user | [grilling.md](references/grilling.md) |

Each procedure is in its own skill: `sdlc-define`, `sdlc-plan`, `sdlc-build`, `sdlc-review`, `sdlc-release`, `sdlc-maintain`, `sdlc-health-check` and `sdlc-explore`. Use that skill when the task is one of them. For `sdlc-release`, `sdlc-health-check` and `sdlc-explore`, ask the user to type the command.

## Templates

Start from the template when you create the matching file.

| File | Template |
|---|---|
| `docs/README.md` | [documentation-index.md](assets/documentation-index.md) |
| `docs/PRD.md` | [prd.md](assets/prd.md) |
| `docs/GLOSSARY.md` | [glossary.md](assets/glossary.md) |
| `docs/architecture/overview.md` | [architecture-overview.md](assets/architecture-overview.md) |
| `docs/architecture/modules/<module>.md` | [module.md](assets/module.md) |
| `docs/adr/NNNN-<slug>.md` | [adr.md](assets/adr.md) |
| `docs/work/<date>-<slug>/design.md` | [design.md](assets/design.md) |
| `docs/work/<date>-<slug>/plan.md` | [plan.md](assets/plan.md) |
| `docs/incidents/<date>-<slug>.md` | [incident.md](assets/incident.md) |
| `docs/health-checks/<date>.md` | [health-check.md](assets/health-check.md) |
| Priming prompt | [handoff-prompt.md](assets/handoff-prompt.md) |

If this file and one of these documents disagree, stop and report both passages to the user.

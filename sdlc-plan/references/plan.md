# Plan

Plan starts from an approved design and ends with an approved `plan.md` and the prompt for the first build session. It builds nothing.

A change that fits in one build session can skip Plan, as Define says. If you start Plan for one anyway, plan it and update the design's `Plan` line.

The shared rules it uses are in the `sdlc` skill: its vocabulary, project documentation standard, handoffs, model policy, grilling question format and templates.

## Inputs

- The work's `design.md`, with status Approved, and the notes in its `plan.md`. Any other status means Define isn't finished: say so and stop.
- The docs it links, and the code.

Start in a new session. The handoffs document says why, and what to do about a missing or contradictory decision.

## Steps

1. **Read** the inputs.
2. **Ask about delivery** in one round, in the grilling question format: the order of the slices and how the sessions split.
3. **Draft the plan in `plan.md`**, following the `sdlc` skill's plan template and keeping the notes already there.
4. **Get your approval.** You approve the plan before anything is built. Its status is Draft until then, and Approved afterward.
5. **Commit** the work folder and any doc fixes on the work branch.
6. **Hand off.** With more than one build session, show them as a table for reference: what each delivers, what it depends on, which others it can run alongside and its model. Then give the priming prompt for session 1. With one session, give its prompt.

## What the plan contains

- Scope and source documents.
- The work branch.
- Ordered slices and their dependencies, with acceptance criteria and verification for each.
- A coverage table: every in-scope requirement and changed behavior, the slice that delivers it and how it is verified.
- How slices group into sessions, laid out as the handoffs document describes, with a model for each under the model policy.
- Progress, deviations and the latest priming prompt.

| Requirement or behavior | Slice | Verification |
|---|---|---|
| `FR-004`: invite a teammate | 1 | End-to-end test |
| `INVITES-B001`: no duplicate pending invite | 3 | Interface behavior test |
| `NFR-002`: authorized users only | 1 | Permission failure tests |

## Slices

- A **walking skeleton** is the thinnest working path through the important parts of the system, such as a request that passes from the UI through a module and storage to a fake email sender and back. Start with one unless an existing proven path already covers it.
- A **vertical slice** produces an observable, testable result ("create and view a pending invite"), rather than one layer ("the whole database"). Group small slices into one session when sensible.
- Some broad refactors need a **staged migration** instead of vertical slices.

## Sessions in parallel

**Design the plan so that as many sessions as possible can run in parallel.**

- Sessions are independent when neither needs the other's results and they don't change the same interfaces or files.
- Put what others depend on, such as the walking skeleton or a shared interface, in an early session, so that later sessions can be independent of each other.

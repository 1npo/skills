# Define

Define starts from an idea, a story or a change request and ends with approved requirements and design and a prompt for planning in a new session. It doesn't write the implementation plan or build production features.

It has four parts: **Choose the level**, **Understand**, **Design** and **Hand off**.

The shared rules it uses are in the `sdlc` skill: its vocabulary, design principles, project documentation standard, change protocol, team processes, handoffs, model policy, grilling technique and templates. Team processes apply first.

## Levels

| Level | When it fits |
|---|---|
| **Skip** | The change needs no work folder (as the project documentation standard defines it). Also vibe-coded apps and personal tools that don't follow the standard, and accidental invocation |
| **Light** | A contained change in an existing project that fits its architecture |
| **Full** | New serious projects, large features, new modules or major architectural changes |

The agent recommends a level and explains why. **You choose.** A request to hurry, or to just build it, isn't an approval of anything that is still waiting on you.

In the tables below, **Yes** means the step runs, **-** means it doesn't and **If** states its condition. A step that runs may only confirm that nothing needs to change.

## Part 1: Choose the level

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 1.1 Capture the request | Identify the idea, story or change, and whether the project is new or existing | Yes | Yes | Yes |
| 1.2 Check for earlier work | Look for unfinished Define work and offer to resume it | Yes | Yes | Yes |
| 1.3 Inspect enough to size | Briefly examine the request and relevant context, changing nothing | Yes | Yes | Yes |
| 1.4 Recommend a level | Explain why Skip, Light or Full fits | Yes | Yes | Yes |
| 1.5 Confirm the level | You make the choice | Yes | Yes | Yes |

The request may be a message or a change request file under `docs/requests/`. Read the whole file and choose the level from it.

Unfinished work is a `design.md` whose status is Exploring or Defining.

**Skip ends Define here, without creating or changing anything.** It doesn't suspend the rules of a project that already follows the standard. The change then goes ahead as ordinary work under those rules. The project documentation standard says what happens if it turns out bigger than it looked.

## Part 2: Understand

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 2.1 Survey the project | Examine code, docs, ADRs, tests, CI and weak spots | - | If existing: the affected area | If existing: relevant system-wide context, and affected areas in depth |
| 2.2 Assess conversion needs | Identify gaps from the standard and recommend changes | - | If gaps affect the work | If existing and gaps are found |
| 2.3 Choose conversion actions | You decide what to adopt, when, or not at all | - | If there are recommendations | If there are recommendations |
| 2.4 Grill the product need | Clarify the problem, users, outcomes, scope and constraints | - | Yes, focused on the change | Yes |
| 2.5 Establish language | Resolve project terms and update the glossary, continuing into Design | - | Yes | Yes |
| 2.6 Create or update the PRD | Draft a new PRD, backfill a missing one or revise it | - | If a PRD exists and product intent changes | Yes |
| 2.7 Grill for testability | Establish how each requirement will be verified | - | Yes, in-scope requirements | Yes: new, changed, inferred and in-scope requirements |
| 2.8 Rank quality attributes | Choose the priorities used to judge designs | - | Confirm those relevant to the work | Yes |
| 2.9 Define this effort | Start `design.md` with scope, exclusions, requirements and constraints | - | Yes | Yes |
| 2.10 Approve understanding | **You approve** scope, requirements and PRD changes | - | Yes | Yes |

**Light without a PRD:** record the requirements in `design.md` and flag the missing PRD as a gap. You can choose to backfill it.

### Survey and conversion

Survey before asking anything the code or docs can answer. Cover current modules, interfaces, dependencies and data ownership, existing docs, ADRs, tests and CI, weak spots that affect the work, and gaps from the standard.

| Gap | Example action |
|---|---|
| **Documentation** | Draft a missing PRD, glossary, architecture docs or index |
| **Enforcement** | Add public entry points, dependency checks or interface checks |
| **Testing** | Capture important existing behavior in tests |
| **Structure** | Move responsibilities, split or combine modules, remove improper dependencies |

Each recommendation states its benefit, risk, rough effort and timing: **before the change, alongside it, later or not recommended**.

- **The survey doesn't restructure code.**
- What goes in living docs and what stays in `design.md` follows the project documentation standard.
- Observed behavior isn't automatically intended. Mark uncertainties for your review, so bugs don't become documented guarantees.
- Inferred requirements need your confirmation.

### Product grilling and testability

Product grilling works toward a PRD: a starter PRD for a new project, and a confirmed, updated or backfilled one for an existing project.

Grill each requirement for testability:

- What observable result shows it is satisfied?
- Under what conditions, such as permissions, data volume or load?
- What are the important failures and boundary cases?
- How will it be verified?

"Search is fast" might become "Search returns within 500 ms for 95% of requests at 50 requests per second with 100,000 records". Numbers need a real product or engineering reason. Don't invent them to make a requirement look testable.

**A requirement isn't approved until it has a credible verification method.** Prefer automated tests where they suit. Some requirements need inspection or user evaluation, and business outcomes may only be measurable after release.

## Part 3: Design

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 3.1 Identify key decisions | Find choices affecting modules, interfaces, data or important qualities | - | Yes | Yes |
| 3.2 State initial leanings | You respond before seeing the agent's recommendation | - | If there is a significant choice | Yes, for the two or three biggest decisions |
| 3.3 Explore alternatives | Produce genuine options, including extending the current design where sensible | - | A brief comparison, if there is a significant choice | Yes: [separate subagents under different constraints](design-it-twice.md) |
| 3.4 Run spikes | Test important unproven assumptions with throwaway code | - | If a specific risk calls for it | If needed |
| 3.5 Compare and choose | Compare options, recommend one and get your tentative choice | - | Yes, confirm the approach | Yes |
| 3.6 Define modules and interfaces | Specify responsibilities, relationships, interfaces and behavior | - | Yes, affected parts | Yes |
| 3.7 Define data and state | Specify ownership, lifecycle and schema changes | - | If affected | Yes |
| 3.8 Address failures and trust | Cover partial failure, retries, concurrency, authorization, untrusted input and observability | - | If affected | Yes, where applicable |
| 3.9 Define testing | Choose test seams and required behavior scenarios | - | Yes | Yes |
| 3.10 Stress test the design | Walk through the main flow, the worst failure and a likely future change | - | If a specific risk calls for it | Yes |
| 3.11 Challenge independently | A fresh-context agent looks for flaws | - | If a specific risk calls for it | Yes |
| 3.12 Check your understanding | Test whether you can reason about the design | - | Yes, one or two scenarios | Yes, covering the major flows and decisions |
| 3.13 Approve the design | **You approve** module responsibilities and seams, interfaces, dependencies and data ownership | - | Yes | Yes |
| 3.14 Record ADRs | Record decisions that meet the ADR criteria | - | If the criteria are met | If the criteria are met |
| 3.15 Update documentation | Finalize `design.md` and update the living docs and index | - | Yes, affected docs | Yes |
| 3.16 Set project rules | Propose documentation and change rules for `CLAUDE.md` or `AGENTS.md` | - | If adopted rules are missing | If rules are missing or need updating |

Major findings send you back to the relevant design step. A changed design gets another understanding check where needed. After step 3.13, adding or changing an interface, module dependency or data ownership, even to fill a gap, stops for your approval again before the docs record it as approved. ADRs may be drafted during design; the project documentation standard says when one becomes accepted.

**Light escalates to Full** when the work needs a new module or changes module responsibilities or data ownership. A change to an existing interface can stay Light, but still needs approval.

### Your leaning comes first

On a major decision, **you state your leaning before seeing a recommendation**, as `sdlc`'s grilling technique describes. Step 3.2 says which decisions get this treatment in Design.

Compare alternatives against the same ranked quality attributes and constraints.

### Understanding check

It comes after design work and any challenge to it, and **before final approval**. Questions test whether you can reason about the design, not recite names:

- **Trace:** "A user accepts an invite. Which modules are involved, in what order?"
- **Predict:** "The email provider times out. What is saved, and what does the caller receive?"
- **Locate:** "Invites now need SMS support. What changes?"
- **Own:** "Which module may change an invite's status?"
- **Justify:** "Why this design instead of the strongest alternative?"

Ask one at a time. You answer in your own words; gaps are explained and then checked with another scenario. Persistent confusion may mean the design or its docs need work.

### Waiving checks

**You can waive a check**: the understanding check, a spike, the stress test or the independent challenge. Say so directly. The agent says once what you lose, records the waiver in `design.md` and carries on. The agent never waives one itself, and hurrying isn't a waiver. Waiving a check doesn't give an approval.

## Part 4: Hand off

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 4.1 Check the handoff | Check requirement coverage, links, consistency, approvals and the documentation index | - | Yes | Yes |
| 4.2 Carry work forward | Record chosen conversion actions, foundation setup and nonblocking questions | - | Yes | Yes |
| 4.3 Recommend a model | Choose the planning model and effort under the model policy | - | Yes | Yes |
| 4.4 Produce the planning prompt | Save it in `design.md`, show it to you and end Define | - | Yes | Yes |

**An unresolved question that affects requirements or architecture blocks the handoff.**

For a new project, foundation setup means type checks, tests and CI before feature work.

The planning prompt must work without a planning skill: it names the `design.md` and asks the planner to plan it following the Plan section of the `sdlc` skill's lifecycle document.

## Saving progress

Throughout Light and Full, save progress, approvals and open questions in `design.md`, so another session can resume. Its status is Defining until the planning prompt is produced, then Approved. Where `design.md` can't be kept in the project, use the location agreed with you. If the level needs to change, explain why and ask.

## Outputs

| Level | Outputs |
|---|---|
| Skip | A level choice, and nothing else |
| Light | `design.md`, affected living docs, ADRs where the criteria are met, an updated index and a planning prompt |
| Full | The same, plus a new or updated PRD, architecture docs and proposed project rules |

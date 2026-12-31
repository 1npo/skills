# Define

Define starts from an idea, a story or a change request and ends with approved requirements and design and a prompt for the next phase in a new session. It doesn't write the implementation plan or build production features.

It has four parts: **Choose the level**, **Understand**, **Design** and **Hand off**.

The shared rules it uses are in the `sdlc` skill: its vocabulary, design principles, project documentation standard, change protocol, handoffs, model policy, grilling technique and templates.

## Levels

| Level | When it fits |
|---|---|
| **Skip** | The change needs no plan file (as the project documentation standard defines it). Also throwaway vibe-coded apps and accidental invocation |
| **Light** | A contained change in an existing project that fits its architecture |
| **Full** | New serious projects, large features, new modules or major architectural changes |

The agent recommends a level and explains why. **You choose.** A request to hurry, or to just build it, isn't an approval of anything that is still waiting on you.

In the tables below, **Yes** means the step runs, **-** means it doesn't and **If** states its condition. A step that runs may only confirm that nothing needs to change.

**Everything you approve is shown in the reply.** You don't read the plan file, so show what is being approved there, briefly and in plain words.

## Part 1: Choose the level

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 1.1 Capture the request | Identify the idea, story or change, and whether the project is new or existing | Yes | Yes | Yes |
| 1.2 Check for earlier work | Look for unfinished Define work and offer to resume it | Yes | Yes | Yes |
| 1.3 Inspect enough to size | Briefly examine the request and relevant context, changing nothing | Yes | Yes | Yes |
| 1.4 Recommend a level | Explain why Skip, Light or Full fits | Yes | Yes | Yes |
| 1.5 Confirm the level | You make the choice | Yes | Yes | Yes |

The request may be a message or a change request file under `docs/requests/`. Read the whole file and choose the level from it.

Unfinished work is a plan file whose status is Exploring or Defining.

**Skip ends Define here, without creating or changing anything.** It doesn't suspend the project's rules. The change then goes ahead as ordinary work under those rules. The project documentation standard says what happens if it turns out bigger than it looked.

## Part 2: Understand

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 2.1 Survey the project | Examine code, docs, tests, CI and weak spots | - | If existing: the affected area | If existing: relevant system-wide context, and affected areas in depth |
| 2.2 Assess conversion needs | Identify gaps from the standard and recommend changes | - | If gaps affect the work | If existing and gaps are found |
| 2.3 Choose conversion actions | You decide what to adopt, when, or not at all | - | If there are recommendations | If there are recommendations |
| 2.4 Grill the product need | Clarify the problem, users, outcomes, scope and constraints | - | Yes, focused on the change | Yes |
| 2.5 Establish language | Resolve project terms and update the glossary, continuing into Design | - | Yes | Yes |
| 2.6 Grill for testability | Establish how each requirement will be verified | - | Yes, in-scope requirements | Yes: new, changed, inferred and in-scope requirements |
| 2.7 Rank quality attributes | Choose the priorities used to judge designs | - | Confirm those relevant to the work | Yes |
| 2.8 Define this effort | Start the plan file with scope, exclusions, requirements, constraints and the survey notes | - | Yes | Yes |
| 2.9 Prototype | Try throwaway versions to find out what you want | - | If you need to use it to say | If you need to use it to say |
| 2.10 Approve understanding | **You approve** scope and requirements | - | Yes | Yes |

### Survey and conversion

Survey before asking anything the code or docs can answer. Cover current modules, interfaces, dependencies and data ownership, existing docs, tests and CI, weak spots that affect the work, and gaps from the standard.

| Gap | Example action |
|---|---|
| **Documentation** | Draft a missing glossary, architecture docs or index |
| **Enforcement** | Add public entry points, dependency checks or interface checks |
| **Testing** | Capture important existing behavior in tests |
| **Structure** | Move responsibilities, split or combine modules, remove improper dependencies |

Each recommendation states its benefit, risk, rough effort and timing: **before the change, alongside it, later or not recommended**.

- **The survey doesn't restructure code.**
- What goes in living docs and what stays in the plan file follows the project documentation standard.
- Observed behavior isn't automatically intended. Mark uncertainties for your review, so bugs don't become documented guarantees.
- Inferred requirements need your confirmation.

### Product grilling and testability

Product grilling works toward requirements in the plan file, each with an ID and a way to verify it.

Grill each requirement for testability:

- What observable result shows it is satisfied?
- Under what conditions, such as permissions, data volume or load?
- What are the important failures and boundary cases?
- How will it be verified?

"Search is fast" might become "Search returns within 500 ms for 95% of requests at 50 requests per second with 100,000 records". Numbers need a real product or engineering reason. Don't invent them to make a requirement look testable.

**A requirement isn't approved until it has a credible verification method.** Prefer automated tests where they suit. Some requirements need inspection or user evaluation, and business outcomes may only be measurable after release.

### Prototypes

A prototype answers a question about what you want, such as how a flow should feel or which of two screens works. A spike (step 3.4) tests whether something technical is possible.

- The agent recommends a prototype when a requirement depends on using it, and says what it should answer. **You choose.**
- When the answer is open, build two or three versions that differ clearly.
- **Prototype code is thrown away and never merged.** Build starts from the approved design, not from the prototype.
- A prototype uses fake data and doesn't send, publish, deploy or change shared data.
- You try it. Record what you learned in the plan file, and revise the requirements and their verification before approval.

## Part 3: Design

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 3.1 Identify key decisions | Find choices affecting modules, interfaces, data or important qualities | - | Yes | Yes |
| 3.2 State initial leanings | You respond before seeing the agent's recommendation | - | If there is a major decision | Yes, for every major decision |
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
| 3.13 Approve new screens | Show each new screen or UI element with the `ui-qa` skill; **you pick a version**, and its path goes in the plan file | - | If it adds one | If it adds one |
| 3.14 Approve the design | **You approve** module responsibilities and seams, interfaces, dependencies and data ownership | - | Yes | Yes |
| 3.15 Update documentation | Finalize the plan file and update the living docs and index | - | Yes, affected docs | Yes |
| 3.16 Set project rules | Propose documentation and change rules for `AGENTS.md`, with a `CLAUDE.md` that contains only `@AGENTS.md` | - | If adopted rules are missing | If rules are missing or need updating |

Major findings send you back to the relevant design step. A changed design gets another understanding check where needed. After step 3.14, filling a gap with a new or changed interface, dependency or data ownership counts as a change under the change protocol.

**Light escalates to Full** when the work needs a new module or changes module responsibilities or data ownership. A change to an existing interface can stay Light, but still needs approval.

### Your leaning comes first

The rule, and how you can adjust it, is in `sdlc`'s grilling technique.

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

**You can waive a check**: the understanding check, a spike, the stress test or the independent challenge. Say so directly. The agent says once what you lose, records the waiver in the plan file and carries on. The agent never waives one itself, and hurrying isn't a waiver. Waiving a check doesn't give an approval.

## Part 4: Hand off

| Step | What happens | Skip | Light | Full |
|---|---|---|---|---|
| 4.1 Check the handoff | Check requirement coverage, links, consistency, approvals and the documentation index | - | Yes | Yes |
| 4.2 Carry work forward | Record chosen conversion actions, foundation setup and nonblocking questions | - | Yes | Yes |
| 4.3 Choose the next phase | Plan, or straight to Build when the change fits in one session | - | Yes | Yes |
| 4.4 Recommend a model | Choose the next phase's model and effort under the model policy | - | Yes | Yes |
| 4.5 Produce the priming prompt | Save it in the plan file, show it to you and end Define | - | Yes | Yes |

**An unresolved question that affects requirements or architecture blocks the handoff.**

For a new project, foundation setup means type checks, tests and CI before feature work.

**Plan is skipped** when the whole change fits in one build session, so there is no order of slices or split of sessions to agree. The agent recommends and **you choose**. Record the choice in the `Plan` field of the plan file.

The prompt follows the handoffs rules.

## Saving progress

Throughout Light and Full, save approvals, decisions, open questions, notes and progress in the plan file, so another session can resume. Its status is Defining until the priming prompt is produced, then Approved. If the level needs to change, explain why and ask.

## Outputs

| Level | Outputs |
|---|---|
| Skip | A level choice, and nothing else |
| Light | The plan file, affected living docs, an updated index and a priming prompt |
| Full | The same, plus architecture docs and proposed project rules |

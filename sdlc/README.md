# SDLC index

```text
sdlc/                                  # Shared rules, templates and this index
├── SKILL.md                           # [LIVING | HUMAN] Which documents the agent reads for each task
├── README.md                          # [LIVING | HUMAN] This index
├── LICENSE                            # [LIVING | HUMAN] MIT license for the adapted text
├── references/                        # How you work
│   ├── sdlc.md                        # [LIVING | HUMAN] Lifecycle, stages, principles and skill structure
│   ├── vocabulary.md                  # [LIVING | HUMAN] Terms, including what an interface is
│   ├── design-principles.md           # [LIVING | HUMAN] Deep modules, seams, deepening and testability
│   ├── project-documentation.md       # [LIVING | HUMAN] A project's docs/ standard and work folders
│   ├── change-protocol.md             # [LIVING | HUMAN] Approvals, synchronization and enforcement
│   ├── team-processes.md              # [LIVING | HUMAN] Team precedence and exceptions
│   ├── handoffs.md                    # [LIVING | HUMAN] Phases, fresh sessions and priming prompts
│   ├── model-policy.md                # [LIVING | HUMAN] Which model to use and when to escalate
│   └── grilling.md                    # [LIVING | HUMAN] How the agent interviews you
└── assets/                            # Templates for project files
    ├── documentation-index.md         # [LIVING | HUMAN] docs/README.md
    ├── prd.md                         # [LIVING | HUMAN] Product requirements
    ├── glossary.md                    # [LIVING | HUMAN] Project glossary
    ├── architecture-overview.md       # [LIVING | HUMAN] Architecture overview
    ├── module.md                      # [LIVING | HUMAN] Module doc
    ├── adr.md                         # [LIVING | HUMAN] Architectural decision record
    ├── design.md                      # [LIVING | HUMAN] Design of one effort
    ├── plan.md                        # [LIVING | HUMAN] Delivery plan of one effort
    ├── incident.md                    # [LIVING | HUMAN] Record of a serious incident
    ├── health-check.md                # [LIVING | HUMAN] Health check report
    └── handoff-prompt.md              # [LIVING | HUMAN] Priming prompt format
sdlc-define/                           # The Define stage
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs Define
├── LICENSE                            # [LIVING | HUMAN] MIT license for the adapted text
└── references/                        # How Define works
    ├── define.md                      # [LIVING | HUMAN] The Define procedure and levels
    └── design-it-twice.md             # [LIVING | HUMAN] Alternative designs from parallel subagents
sdlc-plan/                             # The Plan stage
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs Plan
└── references/                        # How Plan works
    └── plan.md                        # [LIVING | HUMAN] The Plan procedure
sdlc-build/                            # The Build stage
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs Build
└── references/                        # How Build works
    └── build.md                       # [LIVING | HUMAN] The Build procedure and parallel sessions
sdlc-review/                           # The Review stage
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs Review
└── references/                        # How Review works
    └── review.md                      # [LIVING | HUMAN] The Review procedure and reconciliation
sdlc-release/                          # The Release stage
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs Release
└── references/                        # How Release works
    └── release.md                     # [LIVING | HUMAN] The Release procedure
sdlc-maintain/                         # The Maintain stage
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs Maintain
└── references/                        # How Maintain works
    └── maintain.md                    # [LIVING | HUMAN] The Maintain procedure and approvals
sdlc-health-check/                     # An audit of one repository
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs a health check
└── references/                        # What a health check does
    └── health-check.md                # [LIVING | HUMAN] Checks, skipping and reporting
sdlc-explore/                          # An interview about an idea
├── SKILL.md                           # [LIVING | HUMAN] How the agent runs an exploration
└── references/                        # What exploring does
    └── explore.md                     # [LIVING | HUMAN] What an exploration does
domain-modeling/                       # Project language and decisions
├── SKILL.md                           # [LIVING | HUMAN] Glossary and ADR work during design
└── LICENSE                            # [LIVING | HUMAN] MIT license for the adapted text

# LIVING: maintained to reflect the current process
# HUMAN: changes in meaning require your approval
```

## Command table

[sdlc.md](references/sdlc.md#stages) says what each stage is for and which commands only you can start.

`<work>` stands for a folder such as `docs/work/2026-12-27-team-invites`.

| Command | How you'd use it | Practical example |
|---|---|---|
| `/sdlc-define` | **You type it** to start every change | `/sdlc-define add team invitations` |
| `/sdlc-explore` | **Only you type it**, to be interviewed about an idea without starting a change | `/sdlc-explore should this tool store data in SQLite or flat files?` |
| `/sdlc-plan` | **You paste it** from Define's priming prompt, in a new session | `/sdlc-plan <work>/design.md` |
| `/sdlc-build` | **You paste it** once per build session | `/sdlc-build session 1 of <work>/plan.md` |
| `/sdlc-review` | **You paste it** after the last build session | `/sdlc-review <work>` |
| `/sdlc-maintain` | **You type it**, or the agent starts it, for a problem, support question or retirement | `/sdlc-maintain users get invitation emails twice` |
| `/sdlc-health-check` | **Only you type it**, whenever you want to audit a project | `/sdlc-health-check` |
| `/sdlc-release` | **Only you type it**, when you're ready to ship | `/sdlc-release 1.4.0` |
| `/domain-modeling` | **Mostly the agent**, during Define. You'd type it to settle a term or record a decision by itself. | `/domain-modeling is it "invite" or "invitation"?` |
| `/sdlc` | **The agent**, when another command loads the shared rules. You'd rarely type it. | `/sdlc what counts as an interface change?` |

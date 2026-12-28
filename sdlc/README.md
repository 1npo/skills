# SDLC index

```text
sdlc/                                  # Shared rules, templates and this index
├── SKILL.md                           # Which documents the agent reads for each task
├── README.md                          # This index
├── references/                        # How you work
│   ├── vocabulary.md                  # Terms, including what an interface is
│   ├── design-principles.md           # Deep modules, seams, deepening and testability
│   ├── project-documentation.md       # A project's docs/ standard and work folders
│   ├── change-protocol.md             # Approvals, synchronization and enforcement
│   ├── team-processes.md              # Team precedence and exceptions
│   ├── handoffs.md                    # Phases, fresh sessions and priming prompts
│   ├── model-policy.md                # Which model to use and when to escalate
│   └── grilling.md                    # How the agent interviews you
└── assets/                            # Templates for project files
    ├── documentation-index.md         # docs/README.md
    ├── prd.md                         # Product requirements
    ├── glossary.md                    # Project glossary
    ├── architecture-overview.md       # Architecture overview
    ├── module.md                      # Module doc
    ├── adr.md                         # Architectural decision record
    ├── design.md                      # Design of one effort
    ├── plan.md                        # Delivery plan of one effort
    ├── incident.md                    # Record of a serious incident
    ├── health-check.md                # Health check report
    └── handoff-prompt.md              # Priming prompt format
sdlc-define/                           # The Define stage
├── SKILL.md                           # How the agent runs Define
└── references/                        # How Define works
    ├── define.md                      # The Define procedure and levels
    └── design-it-twice.md             # Alternative designs from parallel subagents
sdlc-plan/                             # The Plan stage
├── SKILL.md                           # How the agent runs Plan
└── references/                        # How Plan works
    └── plan.md                        # The Plan procedure
sdlc-build/                            # The Build stage
├── SKILL.md                           # How the agent runs Build
└── references/                        # How Build works
    └── build.md                       # The Build procedure and parallel sessions
sdlc-review/                           # The Review stage
├── SKILL.md                           # How the agent runs Review
└── references/                        # How Review works
    └── review.md                      # The Review procedure and reconciliation
sdlc-release/                          # The Release stage
├── SKILL.md                           # How the agent runs Release
└── references/                        # How Release works
    └── release.md                     # The Release procedure
sdlc-maintain/                         # The Maintain stage
├── SKILL.md                           # How the agent runs Maintain
└── references/                        # How Maintain works
    └── maintain.md                    # The Maintain procedure and approvals
sdlc-health-check/                     # An audit of one repository
├── SKILL.md                           # How the agent runs a health check
└── references/                        # What a health check does
    └── health-check.md                # Checks, skipping and reporting
sdlc-explore/                          # An interview about an idea
├── SKILL.md                           # How the agent runs an exploration
└── references/                        # What exploring does
    └── explore.md                     # What an exploration does
domain-modeling/                       # Project language and decisions
└── SKILL.md                           # Glossary and ADR work during design
```

## Stages and commands

The [root README](../README.md#stages) says what each stage is for, who can start each skill and how.

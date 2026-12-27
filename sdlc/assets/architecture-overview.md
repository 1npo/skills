# Architecture overview

## Module map

```mermaid
flowchart LR
    A[<Module>] --> B[<Module>]
```

| Module | Purpose | Status | Doc |
|---|---|---|---|
| <Module> | <One line> | Planned, Partial or Implemented | <Link to its module doc> |

## Dependencies

<Which modules and external systems depend on which, and why.>

## Data ownership

| Data | Owning module |
|---|---|
| <Data> | <Module> |

## Key flows

### <Flow>

```mermaid
sequenceDiagram
    participant A as <Module>
    participant B as <Module>
    A->>B: <operation>
    B-->>A: <result>
```

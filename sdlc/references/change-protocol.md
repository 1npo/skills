# Change protocol

How approved interfaces, dependencies and data ownership change, and how docs stay in step with code. The doc rules themselves are in [project-documentation.md](project-documentation.md).

## Changes that need approval

An agent changing an **interface**, a **module dependency** or **data ownership**:

1. **Stops** and explains the change and which callers it affects.
2. **Gets your approval.**
3. Updates code, callers, tests and docs **in the same change**.
4. **Verifies** them before calling the work complete.

## Changes that don't

Internal changes that preserve interfaces, dependencies and data ownership proceed without stopping.

## Drift

- Docs are never left to drift from the code.
- A mismatch between them may be a bug in the code. Don't rewrite a doc to match the code without finding out which one is right.

## Enforcement

No single check is enough, so use the layers that apply:

- **Project instructions** (`AGENTS.md`, which `CLAUDE.md` imports) that carry this protocol into every session.
- **CI checks** for public entry points and allowed dependencies.
- **Generated interface reports**, where the language supports them.
- **Review** of behavior, errors, side effects and type meanings, which signature checks can't verify.
- **Reconciliation** during Review.

Behavior still needs tests.

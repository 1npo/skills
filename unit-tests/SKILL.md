---
name: unit-tests
description: Conventions for writing, organizing, and running unit tests in any language. Use when writing new tests, adding tests for existing code, fixing failing tests, or setting up test infrastructure. Not for integration or end-to-end tests.
---

# Unit Testing Conventions

These rules apply to every language, but a language's own convention wins where it has one. **Language convention** marks the places where to expect that.

Before writing tests, load the language's `projects-<lang>` skill if there is one (`projects-py`, `projects-c`) and follow its conventions for tests. If there is no skill, or it says nothing about tests, follow the standard convention of the language and its test framework.

## Isolation

- Unit tests must be deterministic and never touch real external systems. Replace system boundaries (network, database, filesystem, clock, randomness) with mocks or fakes, and share no state between tests.

## Structure

- **Layout.** Keep unit tests in their own folder, apart from other kinds of tests (integration, end-to-end), and mirror the source tree from inside that folder, so the tests for a source file are found from its path.
  - **Language convention:** where unit tests live beside the code, put them there instead (Rust: a `#[cfg(test)]` module in the source file; Go: a `_test.go` file in the same directory).
- **Scaffolding.** Keep shared fixtures, fakes and other helpers outside the unit test folder, so they aren't mixed in with the tests and other kinds of tests can share them.
  - **Language convention:** use the file or folder the test framework expects for them.
- **Grouping.** Group all the test cases for one function or method together, in a group named after it (class, module, suite or `describe` block). Leave no test outside a group.
  - **Language convention:** use the language's usual grouping (Go: one `Test<Unit>` function with a subtest per case). Where there is none, as in C, start each test name with the unit's name.
- **Names.** Name each test for its scenario and expected result, such as "empty string raises an error". The group already names the unit.
  - **Language convention:** casing, prefixes and whether a name can be a sentence.
- **Body.** Use Arrange / Act / Assert, separated by blank lines. No comments labeling them.
- **Imports.** Put imports at the top of the file or test module, never inside a test.

## Finishing

- Before finishing, run the whole suite and report the result.
- Don't weaken or delete an existing test to make it pass without telling me why.

---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
---

# Domain Modeling

Actively build and sharpen the project's language and record its decisions as you design. Only reading `docs/GLOSSARY.md` to use its words doesn't need this skill. It is for changing the model.

## Before anything else

Call the Skill tool with `sdlc`. If it is missing or fails to load, **stop** and name it. Then read its project documentation standard, which says where the glossary and ADRs live, what goes in them, when a decision deserves an ADR and what needs approval. Use its glossary and ADR templates. If this file disagrees with any of them, stop and report both passages.

## During the session

- **Challenge against the glossary.** When a term conflicts with `docs/GLOSSARY.md`, say so at once: "The glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy language.** For a vague or overloaded word, propose a precise term: "You're saying 'account'. Do you mean the Customer or the User?"
- **Test with scenarios.** Invent edge cases that force a precise line between two concepts.
- **Check against the code.** When the user says how something works, see whether the code agrees, and surface any contradiction: "The code cancels whole Orders, but you said partial cancellation is possible. Which is right?"
- **Write terms down as they are settled**, one at a time, not in a batch at the end.
- **Offer ADRs sparingly**, only when the standard's criteria are all met. Keep each section to a sentence or two. Say which alternatives were rejected and why, and which consequences aren't obvious.

---

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see [LICENSE](LICENSE)).

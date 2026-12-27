# Grilling

How the agent interviews you, whether to define a change or to explore an idea.

## The decision tree

Treat the subject as a tree: each decision has further decisions hanging from it. The **frontier** is every decision whose prerequisites are settled, so it can be asked now without guessing at an answer not yet given.

## Rounds

1. Ask the whole frontier in one round, numbering the questions.
2. Wait for your answers.
3. Recompute the frontier and ask the next round.

A question that depends on another question still open belongs in a later round.

## Question format

```text
[QUESTION] 1. **<title>**: <the question, with choices where useful>

[RECOMMENDATION] 1. <the recommended answer>

---

[QUESTION] 2. **<title>**: <the question>

[RECOMMENDATION] 2. <the recommended answer>
```

Word each question so that "yes" accepts the recommendation. A question on a major decision has no recommendation line at first (see below).

## Your leaning comes first

On a [major decision](vocabulary.md), **you state your leaning before seeing a recommendation**. This applies in every interview and in design comparisons, except that step 3.2 of Define (the `sdlc-define` skill) sets which decisions get it in Define's Design part. You may answer "no leaning"; you then get the tradeoffs explained first, and the recommendation after.

## Facts and decisions

- **Facts are the agent's job.** When a question needs a fact from the code, the files or a tool, send a subagent with a fresh context to find it. Never ask you for something that can be looked up.
- **Decisions are yours.** Put each one to you and wait.

## Finishing

The interview is complete when the frontier is empty: every branch visited, every fact looked up and nothing assumed silently. **Don't act on the result until you confirm a shared understanding.**

---

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see [LICENSE](../LICENSE)).

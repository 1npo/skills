# Alternative designs

How the agent produces and compares alternatives when Define calls for separate designs. The first idea is unlikely to be the best, and one agent asked for three options tends to produce a favorite and two strawmen.

The vocabulary and design principles are in the `sdlc` skill.

## 1. Frame the problem

Before starting subagents, explain the problem to you:

- the constraints any design must satisfy;
- the dependencies it would rely on, and their category under the design principles;
- a rough code sketch to make the constraints concrete, marked as not a proposal.

Then carry on to the next step while you read.

## 2. Design in parallel

Start three or more subagents at once, each with a fresh context and a different constraint. Their designs should be **radically different**. For example:

- minimize the interface: one to three entry points, with the most leverage each;
- maximize flexibility for many uses and extension;
- make the most common caller's case trivial;
- extend the current design, when [Define](define.md) calls for that option;
- separate cross-seam dependencies with adapters, where there are any.

Give each its own brief: relevant file paths, coupling, dependency category, what sits behind the seam, the ranked quality attributes and constraints, and the paths of the SDLC vocabulary, the design principles and the project glossary so they name things consistently.

Each returns:

1. the interface, including behavior, ordering and errors;
2. an example of a caller using it;
3. what the implementation hides;
4. dependencies and adapters;
5. tradeoffs: where leverage is high and where it is thin.

## 3. Present and compare

Present the designs one at a time, then compare them in prose by **depth**, **locality** and **seam placement**, and against what [Define](define.md) says alternatives are judged by. Keep the comparison neutral.

On a major decision, **ask your leaning before recommending**.

Then recommend the strongest design and say why. Propose a hybrid if parts combine well. Give a clear view, not a menu.

---

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see [LICENSE](../LICENSE)).

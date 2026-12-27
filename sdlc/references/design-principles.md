# Design principles

Apply these wherever code is designed or restructured. The terms are defined in [vocabulary.md](vocabulary.md). The aim is leverage for callers, locality for maintainers and testability for both.

## Deep modules

Prefer deep modules: a small interface with a lot behind it.

```
Deep module

┌─────────────────────┐
│   Small Interface   │  ← Few methods, simple params
├─────────────────────┤
│                     │
│  Deep Implementation│  ← Complex logic hidden
│                     │
└─────────────────────┘

Shallow module (avoid)

┌─────────────────────────────────┐
│       Large Interface           │  ← Many methods, complex params
├─────────────────────────────────┤
│  Thin Implementation            │  ← Just passes through
└─────────────────────────────────┘
```

When designing an interface, ask:

- Can there be fewer operations?
- Can the parameters be simpler?
- Can more complexity be hidden inside?

Depth belongs to the interface, not to the amount of code. Padding an implementation doesn't make a module deeper. A deep module may be built from small, swappable parts that stay out of its interface.

## The deletion test

Imagine deleting the module. If its complexity disappears, it was only passing things through. If the complexity reappears in every caller, the module was earning its place.

## The interface is the test surface

Callers and tests cross the same seam. A test that needs to reach past the interface suggests the module is the wrong shape.

A module may have **internal seams**, private to its implementation and used by its own tests. Don't expose them through the interface just because tests use them.

## Seams and adapters

**One adapter means a hypothetical seam. Two adapters means a real one.** Don't add a seam unless something actually varies across it, commonly production and test. A seam with one adapter is only indirection.

## Designing for testability

- **Accept dependencies instead of creating them.** `processOrder(order, paymentGateway)` can be tested with a fake gateway. A function that constructs its own gateway can't.
- **Return results instead of causing side effects.** A function that returns a discount is easier to check than one that changes the cart.
- **Keep the surface small.** Fewer operations need fewer tests, and fewer parameters need less setup.

## Deepening shallow modules

To merge a cluster of shallow modules into a deeper one, first classify what it depends on. The category decides how it is tested.

| Dependency | Examples | How to deepen and test |
|---|---|---|
| **In-process** | Pure computation, in-memory state | Merge the modules and test through the new interface. No adapter needed |
| **Local stand-in exists** | An embedded database, an in-memory filesystem | Test with the stand-in running in the test suite. The seam stays internal |
| **Remote and yours** | Your own services across a network | Define the interface at the seam. The deep module owns the logic, with a network adapter in production and an in-memory one in tests |
| **External** | Third-party services such as payments or messaging | Pass the dependency in at a seam and give tests a mock adapter |

**Replace tests, don't stack them.** Once tests exist at the deeper module's interface, delete the old tests on the shallow modules they replace. New tests assert observable results through the interface, so they survive internal refactoring. A test that must change when only the implementation changes is testing past the interface.

Deepening usually changes interfaces or dependencies, so [change-protocol.md](change-protocol.md) applies.

---

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see [LICENSE](../LICENSE)).

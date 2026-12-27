# Vocabulary

The terms used across this SDLC. Use them as written, in docs, designs and conversation.

## Interface

An **interface** is everything a caller must know to use a module correctly. It is the full contract: operations and constants, plus behavior, guarantees, errors, side effects and caller requirements.

```ts
createInvite(teamId: TeamId, email: Email): Promise<Invite>
```

This function signature doesn't say whether calling it twice creates two invites, who checks permissions, which errors can occur or whether an email is sent. Those are part of the interface too. If a second call starts throwing an error instead of returning the existing invite, **the interface has changed even though the function signature hasn't**.

Interfaces aren't only functions. They include HTTP endpoints, CLI commands, events, UI component props, configuration and file formats that others read.

"Function signature" keeps its normal meaning and is only one part of an interface.

## Terms

| Term | Meaning |
|---|---|
| **Major decision** | One that shapes modules, interfaces, data or important qualities and involves a significant choice |
| **System** | The whole application or product software |
| **Module** | Anything with an interface and a hidden implementation, at any scale: a function, a class, a package or a slice through several layers |
| **Architectural module** | A module you design and control, with its own doc |
| **Interface** | Everything a caller must know; the full contract |
| **Behavior** | What a module observably does, including state changes and side effects |
| **Guarantee** | A behavior or property callers can rely on |
| **Implementation** | Internal details callers don't need to know |
| **Dependency** | A module or external system that a module needs |
| **Depth** | How much behavior a caller or test can use for each thing it has to learn about the interface. A **deep** module has a lot of behavior behind a small interface. A **shallow** one has an interface nearly as complex as its implementation |
| **Seam** | A place where behavior can be substituted without editing the code that uses it. An interface lives at a seam (the idea is Michael Feathers') |
| **Adapter** | A concrete implementation plugged in at a seam, such as a real or a fake email sender. It names the role, not the size of what's inside |
| **Leverage** | What callers get from depth: more capability for what they learn |
| **Locality** | What maintainers get from depth: change, bugs, knowledge and verification stay in one place |

## Words to use and avoid

- Say **interface**, not "contract" or "API". Keep "API" for things specifically known that way, such as an HTTP API.
- Say **seam**, not "boundary", which is easily confused with a bounded context. For the limits of a module, name its **responsibilities**: what it owns and does not own.
- Say **module**, not "component", "unit" or "service", as an architecture term.
- A **grey box** isn't another kind of thing. It describes how you treat a module: you control its interface and can inspect its implementation when needed.

## Parts of the process

| Term | Meaning |
|---|---|
| **Stage** | One of the six stages of the SDLC |
| **Part** | A group of steps within a stage |
| **Step** | One action within a part |
| **Phase** | One piece of work done in one session: a stage, or one of the numbered pieces of a plan |

---

Parts of this file are adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see [LICENSE](../LICENSE)).

# Maintain

Maintain keeps released software useful and healthy. It is the junction between the end of one loop and the start of the next.

The shared rules it uses are in the `sdlc` skill: its project documentation standard, team processes, handoffs and templates. Team processes apply first.

## What it covers

- **Support** users and answer questions.
- **Observe** the running or released software.
- **Learn** from how it is used.
- **Assess** the changes that are needed.
- **Route** them.
- **Retire** software, or decide to.

Typical inputs are an alert email, an expected email that didn't arrive and log output.

## Steps

1. **Assess** what is affected and how urgent it is.
2. **Investigate** until the cause is known, or say what is still unknown.
3. **Route** it:
   - A software change starts at Define, however small.
   - An operational action, such as restarting a service, happens within Maintain.
   - A question gets an answer. Some things need no action.
4. **Verify** that an action had the intended effect.
5. **Report** the cause, what was done and what is left.
6. **Hand off.** When a software change is needed, offer to start Define here. If it needs a work folder and you would rather start it later, give the priming prompt. Otherwise no further prompt is needed.

## Approvals

**Read-only checks need no approval, including over SSH. Everything else asks first.** A check is read-only when it changes nothing and sends nothing. When that isn't clear, ask. An approval covers only the action you were shown.

## Urgent mitigation

An urgent mitigation, such as a rollback, may follow a release or incident procedure, with deferred checks and docs completed afterward. It still asks first.

## Incident records

`docs/incidents/<date>-<slug>.md` records a serious incident, starting from the `sdlc` skill's incident template. **Write one only when you ask for it.** Ordinary bugs and issues don't get one, and the agent doesn't create one on its own.

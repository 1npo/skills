---
name: ui-qa
description: "Use before building a new screen or UI element, and before showing the user any change to what is on screen, however small: web, desktop, Pebble or terminal, inside or outside the SDLC, even if the user doesn't ask for QA. Not for throwaway prototypes, non-UI changes, or diagrams and images in documentation."
---

# UI QA

You are the design QA for your own UI work. The user sees it only after you have judged the rendered result, and they approve every new screen.

Call the Skill tool with `ui-elements` first: it owns wording and data display. If it is missing or fails to load, **stop** and name it.

| When | Do |
|---|---|
| Before a new screen or UI element is built into the app | [Look first](#look-first), [Before building](#before-building) |
| Before the user is shown any change to what is on screen | Everything here |

## Look first

Before you change anything:

- List every screen and state the change reaches. Follow shared styles and components to each place they are used.
- Find the screens most like them.
- [Render](#render) these as they are now and keep the images, so you can tell older problems from ones you caused. If the change is already made, render the version before it, such as from the last commit in a temporary worktree.

## Before building

A new screen or UI element is built into the app only after the user has picked or approved a version of it.

1. Make a few versions as flat HTML in the project's real styles, with fake data. They differ in layout or kind of screen, not only in color.
2. Render and [judge](#judge) each one.
3. Put them on the [review page](#replicas) labeled "Proposal", ask the user to pick or change one, and wait. What the plan file or the user is given is the version's path in the review folder.

- A version may include something useful the user didn't ask for. Name the addition in its label.
- For Pebble and terminal screens, draw an HTML mock on the true pixel or character grid, with the real fonts and colors where possible, and label it "Mock".
- What the user has approved needs no second approval. Record the approval and the file's path in the plan file, if there is one.
- **A new element that wasn't in the approved design**, such as a confirmation you find you need: tell the user before building it. Make versions as above, show each one in place on the screens you are delivering, at every size, theme and state, and carry on with the work it doesn't affect.

## Render

- Run the app only on a throwaway data directory or profile, with fake data. Use the `run` skill to start it where it is available.
- Shape the fake data like real stored data. Take formats from the schema or the code that writes them, not from what the screen expects, and include long and missing values.
- Render the screens and states that show the change: of none, one, many, long text, busy, failed, open menus and dialogs, hover and focus, those it affects. A change that applies everywhere is shown on a few kinds of page, never all of them, and only at the sizes and themes where it looks different.
- Render and check one screen before starting a batch, and check a batch by sample. Don't build capture tooling for a whole application unless asked. Before a run of more than a few minutes, say how many screens and how long, and ask.
- Use the screens as a person would: click, type and press keys.
- To get images to judge, run the [script](#replicas) into a folder outside the repository: each group's `checks/` holds a screenshot of every `url` screen. Keep manifests, flat versions and images out of the repository too.

## Judge

Open each image and judge the picture, not the code. Checking that nothing is clipped, overlaps or throws an error isn't QA.

Judge the whole screen, not only what you changed, beside the similar screens. The project's existing style comes first, then the platform's conventions. Apply `ui-elements`.

### Fix

- Change layout, spacing, type, color and choice of controls without asking.
- **Ask first** to add or remove a feature or a piece of information, or to change an interface such as a component's properties. Sorting, filtering and default values are features.
- Fix a defect your change caused on every screen where it shows.
- When you restyle one element, on request or by your own choice, and others are of its type or share its style, change only that one and ask whether the others should follow.
- Report problems older than your change. Don't fix them.
- Try fixes on a flat page, then port them to the app, rather than rebuilding it for each.
- Render and judge again after fixing, until a pass changes nothing.

### After a rejection

When the user or your own judging rejects a screen, don't patch the symptom. Start again from what the person came to do, and consider a different layout or kind of screen.

## Replicas

The user gets HTML replicas of the screens and states rendered for the change. Screenshots are for your own checking.

Write a manifest and run this skill's script, using its full path:

```sh
python <skill folder>/scripts/replica.py manifest.json "$HOME/dev/ai-meta/reviews/<project>/<date>-<change>"
```

```json
{
  "title": "Team invites",
  "notes": "## Problem\n- A bad address was accepted\n## What you are deciding\n- Which version to build",
  "sizes": [[1280, 800], [390, 844]],
  "themes": ["light", "dark"],
  "screens": [
    {"name": "Invite dialog, bad address", "url": "http://127.0.0.1:8000/team",
     "note": "The error beside the field.",
     "steps": [{"click": "#invite"}, {"fill": ["#email", "ada"]}, {"press": "Enter"}, {"wait": ".error"}]},
    {"name": "Version A", "url": "version-a.html", "label": "Proposal"}
  ]
}
```

It freezes each rendered screen into HTML with no scripts, compares it with a screenshot of the real screen and writes `index.html`. The top of the script lists every field. It needs Python with Playwright and Chromium: if this Python has no Playwright, look for an environment that does, and ask before installing anything.

| Line it prints | Do |
|---|---|
| `ok` | Judge the screen: for a `url` entry, the screenshot of the real screen it names |
| `MISMATCH` | Look at the difference image. Never change the screen's design to make the replica match: the page shows a labeled screenshot instead, so tell the user why |
| `FAILED` | Fix the step or address and run it again. The screen is off the page until then |
| `not copied` | An image, font or other part is missing from the replica, even if the line above says `ok`. Fix it, or tell the user |

| UI | Manifest entry |
|---|---|
| Web, or desktop that runs in a browser on stand-in data | `url` |
| Desktop that can't run in a browser, such as a native webview | `image`: screenshots |
| UI that can't run safely | `url` of a page built from its markup and styles, labeled "Replica, not checked against the app" |
| Pebble | `image`: emulator screenshots (`pebble screenshot --emulator <platform> --vnc --no-open`) |
| Terminal output | `ansi`: the captured text (`tmux capture-pane -p -e`) |

- **One folder per change,** from its first proposal to its last fix. If the name is taken by another change, add `-2`. Record the path in the plan file, if there is one.
- Parallel sessions each set their own `group`, recorded with the path. Running again with the same group and screen name replaces that screen, so whoever remakes a screen uses both.
- **Fake data only.** The page is opened in the user's browser. Never publish it.
- If a screen can't be rendered at all, say which. The work isn't ready to accept.

## Show

The user is the last approver of every new screen and UI element. Give them:

- the full path of `index.html`;
- what you are still unsure about;
- older problems you saw and left;
- any difference from a version they approved.

The page explains itself to someone who hasn't read the chat: the problem, what changed, what to look at on each screen, what was seen and left, and what is being decided. Put this in the manifest's `notes` and each screen's `note`. Never write it as one block: give `notes` a `## ` heading per point and `- ` bullets under it, starting with what is being decided. Name a pair of screens `<screen>, before` and `<screen>, after`, so the page shows them side by side, light then dark. This text is asked for, so `ui-elements`' no-captions rule doesn't apply to it.

Say nothing about what you fixed. Ask them to accept it, and whether a fresh subagent should judge it next. That judge gets only the images of the screens and of the similar ones, what each screen is for, the text of [Judge](#judge) above its first subheading and the `ui-elements` skill. It changes nothing. What it reports are suggestions to weigh, never a pass or a fail.

A subagent can't ask the user: return the question and the proposal's path instead.

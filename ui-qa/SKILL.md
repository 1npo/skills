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
- Render these as they are now and keep the images, so you can tell older problems from ones you caused.

## Before building

A new screen or UI element is built into the app only after the user has picked or approved a version of it.

1. Make a few versions as flat HTML in the project's real styles, with fake data. They differ in layout or kind of screen, not only in color.
2. Render and [judge](#judge) each one.
3. Put them on the [review page](#replicas) labeled "Proposal", ask the user to pick or change one, and wait.

- A version may include something useful the user didn't ask for. Name the addition in its label.
- For Pebble and terminal screens, draw an HTML mock on the true pixel or character grid, with the real fonts and colors where possible, and label it "Mock".
- What the user has approved needs no second approval. Record the approval and the file's path in the plan file, if there is one.
- **A new element that wasn't in the approved design**, such as a confirmation you find you need: tell the user before building it. Make versions as above, show each one in place on every version of the screens you are delivering, and carry on with the work it doesn't affect.

## Render

- Run the app only on a throwaway data directory or profile, with fake data. Use the `run` skill to start it where it is available.
- Shape the fake data like real stored data. Take formats from the schema or the code that writes them, not from what the screen expects, and include long and missing values.
- Render every affected screen and state: none, one, many, long text, busy, failed, open menus and dialogs, hover and focus, at each size and theme the app supports.
- Use the screens as a person would: click, type and press keys.

## Judge

Open each image and judge the picture, not the code. Checking that nothing is clipped, overlaps or throws an error isn't QA.

Judge the whole screen, not only what you changed, as the designer whose name goes on it:

1. **Kind of screen.** Say in a sentence what the person came to do or find out, and what they do next. Is this the right thing for that moment: a page, a dialog, a toast, a change in place? If not, change that before polishing anything in it.
2. **Hierarchy.** What does the eye meet first, and is that what matters most? Does anything unimportant weigh as much as what matters? Could a value be read wrongly?
3. **Layout.** Alignment, spacing, margins, widths and sizes: edges line up, like things are spaced alike, and each element and container fits what it holds.
4. **Components.** Is each the best control for its job, placed by what it acts on, with actions grouped by what they do? Do they work together as one screen?
5. **Type and color.** Size, weight, casing and color each mean something and are used the same way throughout. Text reads at the smallest size, in every theme.
6. **Wording.** Apply `ui-elements`.
7. **States.** Can controls and states that only appear on use be found and understood?
8. **Neighbors.** Put it beside the similar screens. The project's existing style comes first, then the platform's conventions.
9. **Weakest part.** Name what a demanding user would reject first. Fix it, or say why it is right.

Polish is part of the job, and plainer isn't the aim. Keep the information and visual touches that help the person, and don't strip a screen only to have less on it.

### Fix

- Change layout, spacing, type, color and choice of controls without asking.
- **Ask first** to add or remove a feature or a piece of information, or to change an interface such as a component's properties. Sorting, filtering and default values are features.
- Fix a defect on every screen that has it.
- When you restyle one element, on request or by your own choice, and others are of its type or share its style, change only that one and ask whether the others should follow.
- Report problems older than your change. Don't fix them.
- Where rebuilding the app is slow, try fixes on a flat page first.
- Render and judge again after fixing, until a pass changes nothing.

### After a rejection

When the user or your own judging rejects a screen, don't patch the symptom. Start again from what the person came to do, and consider a different layout or kind of screen.

## Replicas

The user gets HTML replicas of every changed screen and state. Screenshots are for your own checking.

Write a manifest and run this skill's script, using its full path:

```sh
python <skill folder>/scripts/replica.py manifest.json "$HOME/dev/reviews/<project>/<date>-<change>"
```

```json
{
  "title": "Team invites",
  "sizes": [[1280, 800], [390, 844]],
  "themes": ["light", "dark"],
  "screens": [
    {"name": "Invite dialog, bad address", "url": "http://127.0.0.1:8000/team",
     "steps": [{"click": "#invite"}, {"fill": ["#email", "ada"]}, {"press": "Enter"}, {"wait": ".error"}]},
    {"name": "Version A", "url": "version-a.html", "label": "Proposal"}
  ]
}
```

It freezes each rendered screen into HTML with no scripts, compares it with a screenshot of the real screen and writes `index.html`. The top of the script lists every field. It needs Python with Playwright and Chromium: if this Python has no Playwright, look for an environment that does, and ask before installing anything.

| Line it prints | Do |
|---|---|
| `ok` | Judge the screenshot of the real screen it names |
| `MISMATCH` | Look at the difference image. Never change the screen's design to make the replica match: the page shows a labeled screenshot instead, so tell the user why |
| `FAILED` | Fix the step or address and run it again |

| UI | Manifest entry |
|---|---|
| Web, or desktop that runs in a browser on stand-in data | `url` |
| Desktop that can't run in a browser, such as a native webview | `image`: screenshots |
| UI that can't run safely | `url` of a page built from its markup and styles, labeled "Replica, not checked against the app" |
| Pebble | `image`: emulator screenshots (`pebble screenshot --emulator <platform> --vnc --no-open`) |
| Terminal output | `ansi`: the captured text (`tmux capture-pane -p -e`) |

- **One folder per change.** If the name is taken by another change, add `-2`. Record the path in the plan file, if there is one. Parallel sessions each set their own `group`, and running again replaces only the screens named.
- **Fake data only.** The page is opened in the user's browser. Never publish it.
- If a screen can't be rendered at all, say which. The work isn't ready to accept.

## Show

The user is the last approver of every new screen and UI element. Give them:

- the full path of `index.html`;
- what you are still unsure about;
- older problems you saw and left;
- any difference from a version they approved.

Say nothing about what you fixed. Ask them to accept it, and whether a fresh subagent should judge it next. That judge gets only the images, what each screen is for and the [Judge](#judge) section. What it reports are suggestions to weigh, never a pass or a fail.

A subagent can't ask the user: return the question and the proposal's path instead.

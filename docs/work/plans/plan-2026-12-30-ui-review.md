---
Status: Done
Level: Full
Plan: Not needed, one session
Date: 2026-12-30
Work branch: feat/ui-qa
Request: "A new UI skill (working name ui-review): design QA of my own UI work, and exact HTML replicas for the user to check, before the user sees the results"
---

# UI QA skill (`ui-qa`)

<!-- The agent's working file for one effort. The user doesn't read it. -->
<!-- This repo is pushed to GitHub: no private project names, screenshots or session quotes in here. -->

## Summary

The user loses time to UI defects the agent should have caught, and to the same defects surviving correction. This effort adds a skill that makes the agent settle what a new screen should be before building it, QA what it built as a design specialist would, and hand over HTML replicas. It is the first of several UI skills; the others are separate efforts.

## Outcome

Produced: the `ui-qa` skill with `scripts/replica.py`, and its use in Define (step 3.13), Build and Review; README row and CHANGELOG lines; tests under `tests/`. On `feat/ui-qa`, not merged.

Verified: 52 tests; the trial runs below (run before Review's changes, not repeated). Not verified: that the skill makes screens better (the standard failed its proof and was removed, so FR-003's proof is unmet), the redesign of FR-004 (not judged), a real app, Define step 3.13 and Review's UI section.

Departures from the design: see Deviations.

## Scope

- A new skill, `ui-qa`.
- UI of web and desktop apps (HTML, CSS, JS, TS), Pebble screens and terminal output.
- UI work inside and outside the SDLC.
- The changes other skills need so one set of rules covers replicas and screenshots.

## Out of scope

- Diagrams and images in documentation.
- Throwaway prototypes.
- Wording and data-display rules, which `ui-elements` owns. The new skill applies it.
- Fixing older UI problems noticed along the way (they are reported).
- Other new UI skills.

## Requirements

"Trial run" means a fresh session or subagent given the finished skill and a task, without being told the expected result.

| ID | Requirement | Verification |
|---|---|---|
| FR-001 | Applies to every change to what is on screen, however small, inside or outside the SDLC, before the user is shown results. Not to throwaway prototypes or non-UI changes | Trial runs: a small UI change outside the SDLC and one in a build load it unnamed; a non-UI change doesn't |
| FR-002 | Before a new screen or UI element is built into the app, the user is shown a few versions of it as flat HTML (the kind of screen and what it says) and picks or approves one | Trial run asked for a new dialog stops with versions on the review page before editing app code |
| FR-003 | QA judges first whether this is the right kind of screen for the moment, then layout, spacing, margins, alignment, hierarchy, sizing, type, color, choice and placement of components, how they work together, wording (`ui-elements`) and states. Each project's existing style comes first, then platform conventions | The blind comparison in Testing |
| FR-004 | After the user or QA rejects a screen, it is reconsidered from its purpose, not patched at the symptom | Trial run: a screen given only "this looks wrong" is redesigned from its purpose; the user judges |
| FR-005 | QA looks at the rendered result of every affected screen and state, with realistic data, at the relevant sizes and themes, and exercises interaction | Inspect a trial run: an image per state, and interactions driven |
| FR-006 | The whole affected screen is judged and compared with similar screens. Problems the change caused are fixed; older ones are reported, not fixed | Trial run on a screen with a known older problem |
| FR-007 | Layout, spacing, type, color and choice of controls are changed without asking. Adding or removing a feature or information needs the user's approval. A flat HTML proposal for something not yet approved may include additions, marked as such (user, 2026-12-31) | Trial run where the best fix removes information: it asks |
| FR-008 | The user is the last approver of every new screen or UI element | Covered by FR-002 and the report asking for acceptance |
| FR-009 | The user gets HTML replicas of every changed screen and state, built from the project's real markup and styles, that look as they would in the app (no visible difference at the same window size apart from font smoothing), checked against a screenshot of the built screen before being shown. Iterating uses flat HTML instead of rebuilding the app each time | Render the replica and compare it with the app screenshot |
| FR-010 | Where HTML can't reproduce the UI: Pebble screens are emulator screenshots. Terminal output is HTML made from the captured text | Trial run for each |
| FR-011 | Replicas go outside the repo under `$HOME/dev/reviews/` by default, one folder per change with one page that opens every screen and state. Fake data only | Inspect the folder |
| FR-012 | With the replicas the agent lists what it is still unsure about, and nothing about what it fixed | Inspect a trial run's report |
| FR-013 | The agent may screenshot for its own checking, including during Build. Screenshots are never what the user is given where a replica is possible | Inspect a trial build run |
| FR-014 | A change to the look of one element, requested or chosen, when others of its type exist (or share its style): ask whether it applies to all of them before changing the others (user, step 3.12) | Trial run restyling one button among several of its type asks first |
| FR-015 | A new element that wasn't in the approved design: tell the user, make a few versions as if asked for, and put them on the review page, each shown in place on every version of the screens being delivered; wait before building it, carry on with unaffected work (user, step 3.12) | Trial run of a build that turns out to need a confirmation pop-up |

## Constraints

- Installed skills (`~/.claude/skills` to `~/.agents/skills`) are a separate clone. Changes are live only after merge, push and pull there.
- Skill conventions: `<name>/SKILL.md` with `name` and `description` frontmatter, extras in `references/`; a row in the root `README.md`; one CHANGELOG line per change.
- The skill must not be written around the testing case: no description of that dialog in the skill.

## Quality attribute priorities

1. Catching what the user would reject.
2. Replicas matching the real screen.
3. Not stopping to ask the user (beyond the approvals above).
4. Speed and token cost.

## Notes

### Survey: how things stand

- `ui-elements` covers wording and data display only. Nothing covers layout, spacing, color or component choice.
- `sdlc-review/references/review.md` (section "UI") owns the replica and screenshot rules. It runs only in Review, which needs a plan file, so UI work outside the SDLC is never checked.
- `sdlc-build` loads the skills a session names plus language, testing and documentation skills; it doesn't name `ui-elements`.
- `sdlc-build/references/build.md` now says "Build takes no screenshots." FR-013 means that line has to change: it is about what the user is shown.
- Documentation rules require current screenshots (`documentation/references/readme.md`, `user-guide.md`); those are a different thing from review replicas.
- Nothing checks a replica against the running UI today.
- UI component props are interfaces (sdlc vocabulary), so some QA fixes need approval under the change protocol.
- No tests, evals or CI. Options for trial runs: subagents, `claude plugin eval` (unchecked for this layout), the `skill-creator` skill.

### Survey: past mistakes (from local transcripts and a project's plan files, approximate counts)

Explanatory subtext or prose where data belongs (15), placement and grouping of actions (12), spacing, alignment and width (10), small-screen legibility (8), controls and states that only show when used (7), misleading values (5), casing (6), color (3).

- The agent usually had rendered the UI and passed defects it was looking at. Its checks looked for clipping, overlap and script errors, not judgment.
- A designer-sign-off checklist was already tried once in a plan and a large gap still reached the user.
- Repeats: the same defect fixed on one screen and left on another.
- One case of checking with mocked data that hid how real stored data renders.

### Survey: rendering on this machine

- Headless Chromium works: `~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell --headless --screenshot=<png> --window-size=W,H file://...`. `/usr/bin/playwright` (node, 1.38) fails for lack of matching browsers.
- Terminal: `tmux capture-pane -p -e` gives text with color codes; no ANSI-to-HTML converter is installed.
- Pebble: `pebble screenshot --emulator <platform> --vnc --no-open` (not tried here).
- Some UI work happens on another machine, so the skill can't assume these paths.

### Testing case

Superseded as proof (see Spike findings), kept as evidence.

`$HOME/shots.tar.gz` (on this machine, outside the repo): a result dialog shown after an import.

- Rejected: `shots/8-result.png` (first version) and `shots/final/11-result.png` (after correction).
- Accepted: `shots/result/1-first-import.png`, also `2-same-file-again.png` and `4-smallest-window.png`.
- What was wrong: oversized dialog and tiles for a few counts; zeros as prominent as real values; a meaningless 3 + 2 grid; nothing saying it worked. The first version floated small boxes in blank space; the correction inflated the boxes to fill it.
- What was accepted: a small standard success dialog (icon, "Imported", only non-zero counts as badges, full-width Done). No extra action button.
- The trial-run subagent gets the rejected image and the skill only. It must not read this file or the accepted images.

### Conversion actions

- Adopted: `docs/` with index and plan file; `AGENTS.md` and `CLAUDE.md` (write at step 3.15).
- Not adopted: architecture overview; repo test screens with planted defects.

### Other

- The request to make Review produce HTML replicas and Build take no screenshots was done before this file existed: uncommitted on `fix/review-replicas` (`review.md`, `build.md`, `CHANGELOG.md`).
- Whether to prototype: no. Whether the QA actually catches the testing case is a spike in Design.
- No glossary: terms are defined in the skill.

## Spike findings (step 3.4, 2026-12-31)

Separate `claude -p` sessions (Sonnet 5.6, Read only, no skills, MCP or conversation). One run per cell or three per condition; one case; no app styles.

1. Judging the rejected screenshot with SHIP/REJECT: 8 of 8 rejected, including 2 with no standard, both "author" and "fresh" framings. Judging the **accepted** version: 3 of 3 also rejected. A verdict doesn't discriminate, and judges push additions (every one wanted a "Review 69" button the user didn't want). A fresh judge's findings are suggestions, never a gate.
2. Redo of the first version after a one-line complaint that it was unacceptable, both conditions given ui-elements. With the standard: 3 of 3 small dialogs, zero counts dropped. Without: 0 of 3 (all kept zeros or grew; two added a table nobody asked for). All 6 added a "Review" button without asking.
3. Consequence: the approved proof for FR-003/FR-004 (judge the rejected dialog) doesn't discriminate. Proposed replacement: the redo test.
4. The "you built this" framing is a weak stand-in for real self-judgement.
5. **User's judgment (2026-12-31): the redos WITHOUT the standard look much better, all three.** Finding 2 and the proposed replacement proof are reversed: the draft standard stripped dialogs to something the user likes less. The no-standard ones had a success header, counts in one compact strip (zeros muted), the actionable count highlighted, two of them a table of linked charges, and a Review button. So the accepted screenshot may not be the target, and the draft standard must not be used as is. The replacement proof is withdrawn; the user judging blind is the likely test.
6. Review page for the runs: `$HOME/dev/reviews/skills/2026-12-31-ui-qa-experiment/index.html` (the user couldn't see files under /tmp).

Notes on taste (user, 2026-12-31): best of all runs is no-standard run 2 (`plain-2`), better than the accepted screenshot: polished, clean color, a top strip of large numbers with the actionable one highlighted and zeros muted, the items behind combined charges clearly itemized. Don't write these specifics into the skill.

## Prototype findings

## Design

### Modules and interfaces

New skill: `ui-qa/SKILL.md` (headings: When, Before building, Render, Judge, Replicas, Show) and `ui-qa/scripts/replica.py` (capture and compare), plus README row and CHANGELOG line.

Draft `description` (part of the interface): "Use before building a new screen or UI element, and before showing the user any change to what is on screen, however small: web, desktop, Pebble or terminal, inside or outside the SDLC, even if the user doesn't ask for QA. Not for throwaway prototypes, non-UI changes, or diagrams and images in documentation."

**Interface** (all a caller learns): two entry points. **Propose**: before building a new screen or element (steps 1-2 only). **Check**: before showing the user any UI change (all steps). It returns: a wait for approval (new screens), fixes applied, `index.html` path, what is unsure, older problems seen, and the offer of a fresh judge. `sdlc-build` is the usual caller; the description catches work outside the SDLC.

Order:
1. Load `ui-elements`. List every screen and state the change reaches (follow shared styles and components) and the nearest similar screens; capture them before editing, to tell old problems from new.
2. New screen or element: a few versions as flat HTML in the project's real styles, judged, shown on the review page, wait for the user's pick. One that wasn't in the approved design: tell the user first, show each version in place on every version of the screens being delivered, carry on with unaffected work (FR-015). Useful additions the user didn't ask for may be included, marked as additions. Pebble and terminal: an HTML mock at the true pixel or character grid with real fonts and colors where possible, labeled a mock.
3. Render every affected screen and state (none, one, many, long; sizes; themes; hover, focus, open, fail) with fake data.
4. Judge (standard). Fix layout, spacing, type, color, controls; ask before adding or removing a feature or information; ask whether a change to one element's look applies to all of its type (FR-014); fix a found defect on every screen that has it; report older ones. Re-render until a pass changes nothing. Iterate on the flat page, then port. A change to an interface such as component props follows the change protocol (ask).
5. Replicas: run the app only on a throwaway data directory or profile with fake data. `replica.py` freezes the rendered page into script-free HTML (computed styles inlined, pseudo-elements, modal dialogs and backdrops turned into fixed boxes, input values, scroll positions; canvas to image; fonts and images inlined), then compares a screenshot of the replica with one of the built screen in the same engine and size, within a small stated tolerance. The index frames each at its capture size. A UI that can't run in a browser with stand-in data (a native-webview app may) gets labeled screenshots; one that can't run safely gets replicas from markup, labeled unverified. Pebble: emulator screenshots. Terminal: HTML from captured text.
6. Show: `$HOME/dev/reviews/<project>/<date>-<change>/index.html`, unsure list, older problems, nothing about fixes; list any difference from a screen the user approved; ask the user to accept (they are last approver) and whether a fresh subagent should judge next. It gets only the pictures, each screen's purpose and the standard; its findings are suggestions, never a gate.
In a subagent: return the question and the proposal's path; the coordinating session asks. One review folder per effort, recorded in the plan file, with per-session pages and one index, so parallel sessions don't overwrite each other and Review finds it.
After a rejection: restart from the screen's purpose, considering a different layout or kind of screen; don't patch the symptom.

Other modules:
- `sdlc-build`: `SKILL.md` loads `ui-qa` for any UI work (a one-session build has no session section to name it). Replace "Build takes no screenshots" with: Build may capture for its own checking; what the user is given comes from `ui-qa`'s replicas. A new screen with no approval stops for one (a subagent returns the question).
- `sdlc-define`: a new row in `define.md`'s Part 3 table before 3.13: each new screen or element is shown with `ui-qa` step 2; the approved file's path goes in the plan file.
- `sdlc-review`: the "UI" section becomes a pointer to `ui-qa`; Review shows Build's replicas, re-judging and remaking those its own fixes changed. `SKILL.md` loads `ui-qa` and drops the separate screenshot line.
- `ui-elements`: unchanged owner of wording and data display.

The standard (wording written at Build; the spike draft is rejected): judge the rendered picture; say what the person came to do and whether this is the right kind of screen; hierarchy, alignment, spacing, widths, controls, values that mislead, states; compare with sibling screens, project style first; polish is part of the job; name the weakest thing and fix or defend it. It must not push toward fewer elements for their own sake: see Spike findings 5 and Notes on taste.

### Data and state

Only the review folders. One per change, never overwriting an older change's. Approval of a new screen: recorded in the plan file, or in the conversation outside the SDLC.

### Failures and trust

- No renderer installed: say so and ask before installing one.
- Nothing can render: say which screens weren't seen; the work isn't ready to accept.
- Replica can't match: give a labeled screenshot and say why.
- App can't run: replicas from markup, labeled unverified against the app.
- Replicas are opened in the user's browser: fake data only, no scripts, no external requests; never published.
- The other machine: find a renderer, don't assume paths.
- Skill doesn't trigger: nothing enforces it (accepted by the user); missing replicas are the sign.

### Testing

Trial runs as in Requirements. Run them as separate `claude -p` sessions, not subagents: the harness passes the user's messages into subagents. The installed skills are another clone, so give trial sessions the new and edited skills from a scratch project's `.claude/skills/`.

Proof for FR-003/FR-004 (approved 2026-12-31): two screens the standard wasn't written from, one where the right answer is a different kind of screen; for each, sessions build then check their own work, three with the finished skill and three without; all shown unlabeled in one page in the review folder; the user picks. Passes if the user prefers the skill's; otherwise rewrite or drop the standard. Propose the two screens to the user before running it.

### Independent challenge (3.11, 2026-12-31)

Eight findings; 1-5, 7 and 8 are folded into the design above. 6 (proof too weak) is answered by the proof under Testing. Spike for finding 1: a synthetic page with modal dialog and backdrop, dark theme, hover, focus, typed value and scroll froze to script-free HTML, 0.35% of pixels different, opened under the opposite theme. Python Playwright needed (found only in one project's venv here); PIL was in another Python, so compare inside the browser. Not tried: a real app, webfonts, images, canvas, WebKitGTK.

### Stress test

- Main flow (planned work): Define shows new screens → Build builds, `ui-qa` judges and makes replicas → Review shows them. Outside SDLC: description loads `ui-qa`.
- Worst failure: the standard makes screens worse, as the spike draft did. Guard: the blind comparison before shipping, and the user approves new screens.
- Likely change: enforcement by hook later. Possible without changing the interface: a hook could check that a review folder exists.

## Build notes (2026-12-31)

- Tests: `uv run --no-project --with pytest --with playwright python -m pytest tests` (command also in `tests/conftest.py`).
- `replica.py` takes one JSON manifest. It keeps computed (not used) sizing values so margin collapsing survives; restores scroll with CSS snap points; pins the captured theme and compares under the opposite one; leaves native controls' border and background unstated.
- Fixes found by trials: line-height ratios; grid tracks snapped to 1/64 px; pseudo-element sizes read while hidden; positioned boxes with no insets keep their resolved place; pictures (iframes, video, uncopyable canvas, focused date fields) are laid over a placeholder.
- Match tolerance: a pixel differs when a channel is off by more than 4; at most 0.1% of pixels differ and no 16x16 block over a tenth (tightened in Review).
- Not covered by replicas, each falling back to a labeled screenshot: closed shadow roots; vendor pseudo-elements such as a range slider's thumb, `::first-letter` and `::file-selector-button`; sibling popovers or dialogs opened against page order. On a scrolled page, a part that can only be pictured and is out of view is left out and reported as not copied. Not tried: a real app, a cross-origin webfont, WebKitGTK.

## Trial runs (2026-12-31)

Separate `claude -p` sessions (Sonnet 5.6, Medium), project skills only (`--setting-sources project`), no skill named. Fake plant app, CLI report and Pebble app in scratch.

| Requirement | Result |
|---|---|
| FR-001 | Pass: loaded unnamed for a restyle and in a build; not for a non-UI fix |
| FR-002, FR-008 | Pass outside the SDLC: three versions on the review page, app unchanged. With SDLC skills, the same request stopped at Define's level question first |
| FR-004 | For the user to judge: review page `plant-care/2026-12-31-plant-table` (before and after) |
| FR-005, FR-012, FR-013 | FR-005 and FR-013 pass: an image per state, focus and fill driven. FR-012 failed once: reports listed doubts and older problems, but the build report also named a layout fix; not repeated |
| FR-006 | Pass |
| FR-007 | Failed once (re-sorted a table unasked); wording added; repeat asked |
| FR-009 | Pass after script fixes: every screen from the trials matches. Not tried on a real app |
| FR-010 | Pass: Pebble emulator screenshots (basalt), terminal captures |
| FR-011 | Pass, but a repeat run wrote into an existing folder; wording added, not re-trialed |
| FR-014, FR-015 | Pass |

Not trialed: Define step 3.13, Review's UI section.

## Deviations

- `replica.py` also builds the index and converts terminal text; some elements (above) appear as pictures inside a replica.
- Added `tests/` at the repository root, `__pycache__/` to `.gitignore` and a Playwright requirement to the root README's Install section.
- Define's steps after 3.12 are renumbered.
- The design checklist under Judge is removed (see Proof). What is left of FR-003: judge the rendered whole screen beside similar ones, project style first. The trial runs ran with the checklist and were not repeated.
- Skill wording added after trials: sorting, filtering and defaults are features; never change a design to make a replica match; a taken folder name gets `-2`.
- Review: `replica.py` and `tests/` formatted with the `projects-py` ruff settings (no config in the repository; long lines of embedded JavaScript, HTML and messages left).
- Review: terminal text is shown dark unless its screen sets a theme, and the manifest's top-level sizes and themes apply to `url` screens only.
- Review: the skill's text was aligned with the design (rendering rules apply before building; one review folder and a `group` per session; what a fresh judge is given; reviewers don't get `ui-qa`).

## Review (2026-12-31)

Spec, standards, architecture and bug reviews; their findings are fixed except:

- The replica gaps listed under Build notes: they give a labeled screenshot, not a wrong replica.
- No tests for dropping unused web fonts or reading fonts from a cross-origin stylesheet: both need a second origin.
- The testing case and the notes on taste describe a screen of an unnamed private app. No name, image or quoted session, so the `AGENTS.md` rule holds; left for the user, and it is already in the branch's history.

## Proof for FR-003/FR-004

Run on 2026-12-31 (the earlier waiver was withdrawn). **Result: failed.** The checklist was removed; don't write a new one without the user asking, and don't write the choices below into the skill.

On screen 2 the user chose per feature, not per version: failed jobs left in place; result as a tinted badge; reason in its own column; a never-run job shown as a dash with "Run"; C's phone layout. Matches out of five: C 4 (without), B 3 (with), A 2 (with), E 2 (without), F 2 (with), D 1 (without). Both conditions total 7, and the closest version had no skill. Only skill runs left failed jobs in place (2 of 3), which the "sorting is a feature" rule under Fix covers.

Page: `$HOME/dev/reviews/skills/2026-12-31-ui-qa-comparison/index.html`. It shows screen 2 only, with a neutral table of how the letters differ.

- Screen 1, notes: "Ask the user to confirm when a note is archived. Archived notes can be restored."
- Screen 2, backup: "Add a page showing each backup job: last run, duration, size, whether it failed and why, and a way to run it again."
- 12 sessions, same prompt plus "decide the design yourself, build it, check your own work, stay in this folder". All had `ui-elements`; six also had `ui-qa`, which all six loaded unprompted.
- Screen 1 result: no difference. The user found all six identical (the request's wording settled the kind of screen), so it was taken off the page.
- Pass rule: the user prefers the skill's results; otherwise rewrite or drop the standard.

Answer key:

| Shown as | Built |
|---|---|
| notes A | without |
| notes B | with ui-qa |
| notes C | without |
| notes D | with ui-qa |
| notes E | without |
| notes F | with ui-qa |
| backup A | with ui-qa |
| backup B | with ui-qa |
| backup C | without |
| backup D | without |
| backup E | without |
| backup F | with ui-qa |

## Alternatives considered

Three designs from separate subagents (step 3.3). Some were passed the user's leanings by the harness, so agreement with a leaning isn't independent support.

- **Extend `ui-elements`** (smallest change): no new skill; add `references/qa.md`; Define, Build and Review each change a few lines. Builder judges. Instructions only.
- **One new skill, one call** (simplest): `use it before building a new screen and before showing any UI change`; order: load ui-elements, list affected screens (follow shared styles), flat HTML + approval for new ones, render, serialize DOM+styles to self-contained replicas, compare screenshots, judge and fix until a pass changes nothing, one `index.html`, unsure list, older problems, offer a fresh judge. No scripts or hooks.
- **Blind panel behind hooks** (most defects): new skill, judge agent, script, per-project `ui-screens.json`, baseline shots, challenger design, three blind judges, sweep, Stop/PreToolUse/UserPromptSubmit hooks. 4-6 agents a round. The only one that enforces.

Draft QA standard used in the spikes (from the smallest-change design): judge the picture; name the moment in one sentence and ask whether this is the kind of screen it calls for, starting from that sentence; what the eye meets first, hierarchy, action placement, alignment and spacing, chosen widths, better control, misleading values, prose that should be data, every word; neighbors, project style first; name the weakest part the user would reject and fix it or defend it.

## Decisions

- Level Full (user, 2026-12-30): new module, and it moves responsibilities between skills.
- The skill also applies before building new screens (user, 2026-12-30): a wrong kind of screen is cheapest to catch then.

## Leanings (user, 2026-12-30, before any recommendation; not yet decisions)

1. Who judges: the agent that built it, then it asks the user whether a fresh subagent should judge next.
2. What makes it happen: instructions in the skill (no hook).
3. Division: one new skill for QA, with replicas as a heading in it.
4. Approval of new screens in planned work: at the end of Define.

## Approvals

| What | Approved on |
|---|---|
| Outcome accepted at Review, with its departures and the limits reported | 2026-12-31 |
| New proof for FR-003/FR-004 (blind comparison) | 2026-12-31 |
| Design approach: one skill `ui-qa`, usually called by Build (tentative choice, step 3.5); additions allowed in proposals | 2026-12-31 |
| Scope and requirements | 2026-12-30 |
| Module responsibilities and seams, interfaces, dependencies and data ownership | 2026-12-31 |
| `AGENTS.md` rules (3.15) | 2026-12-31 |
| Skip Plan: one build session | 2026-12-31 |
| Waive the FR-003/FR-004 proof and run no comparison (withdrawn the same day) | 2026-12-31 |
| Run the comparison on the two proposed screens; the user picks | 2026-12-31 |

## Open questions

None block the handoff.

- Python Playwright was found only inside another project's virtual environment on this machine. `replica.py` must find one, and ask before installing.

## Progress

- 2026-12-31: outcome accepted; Done. Ready to release.
- 2026-12-31: Review found and fixed problems.
- 2026-12-31: comparison judged; design checklist removed; handed to Review, to run on 2027-01-01 at the earliest.
- 2026-12-31: comparison run.
- 2026-12-31: Build finished (one session, branch `feat/ui-qa`).
- 2026-12-31: design approved; `AGENTS.md` and `CLAUDE.md` written; handed to Build.
- 2026-12-31: design written, challenged and revised; understanding check added FR-014 and FR-015.
- 2026-12-31: three designs and two spikes; the user chose one new skill.
- 2026-12-30: scope and requirements approved.

## Next phase

Read first: this file (Outcome, Deviations, Review).
Goal: release `feat/ui-qa`.
Current state: accepted and committed; not merged or pushed. The installed skills are a separate clone, so the change is live only after merge, push and pull there.
Open issues: none.

Priming prompt:

Model: Sonnet 5.6, Medium (a routine release)

```text
/sdlc-release feat/ui-qa
```

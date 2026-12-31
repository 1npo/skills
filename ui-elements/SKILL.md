---
name: ui-elements
description: The user's rules for what goes on screen, in any application. Use whenever adding or changing a UI element - a dialog, form, card, page, banner, toast or empty state - including in mockups and prototypes, even if the user doesn't mention wording.
---

# UI elements

## Show data as data

Give each piece of information the form made for it: a field, a labeled value, a count, a table, a list, a badge, an icon or another specific UI element. A sentence is only for what none of these can carry, such as a warning, a consequence or a question put to the user. Write those as full sentences, not as label and value pairs.

For example, "Matches 9 transactions. The rule will apply to new ones..." becomes a "Matches" label with its count, and the matching rows in a table.

## Nothing under an element

A label and its element say what they are. Never put a subtext, hint, caption or explanation below a UI element, a title or a heading. There are two exceptions:

- the user explicitly asks for that text;
- it is a common design pattern or well-established UX convention, such as the greyed placeholder inside a text input or search bar, a validation error beside the field it is about, or a password's requirements.

So keep and write input placeholders: they are inside the element and often show what it is for.

## Errors and warnings

An error is the first thing in its dialog. A warning is an alert above what it is about, never body text under it. An alert's title is a few words, such as "Error"; the sentence goes in its body.

## Check before showing it

Read every line of text on the screen. Each is a title, a label, a value, a control's name, a warning, consequence or question, or one of the two exceptions. Turn anything else into one of those, or remove it.

---
title: Designing for Veya
eyebrow: Design
sidebar: veya
permalink: /design/veya/
summary: People talk to Veya in a sentence and expect the job done. Your app should feel like it was always part of that sentence.
---

## Principles

**One sentence, one job.** People ask for an outcome: "new note", "start a run", "add milk". Each thing
you expose should do exactly one of those, completely.

**Plain words win.** Veya matches what people say. Name things the way someone would ask for them out loud,
not the way your code or menu calls them.

**The phone keeps the secret.** Nothing your app tells Veya leaves the device. Keep it that way: don't
send what people ask to your server just because Veya handed it to you.

**Ask before anything that can't be undone.** Veya opens messages and calls for the user to confirm and
send. Your actions should follow the same rule.

## Naming

Labels, action names and function names become the words people use.

<div class="do"><strong>Do</strong> use a verb and a noun: "New note", "Start run", "Add to list",
"Scan document".</div>
<div class="dont"><strong>Don't</strong> use brand words, menu paths or icons: "Quick Capture Pro",
"Settings › Sync", "＋".</div>

- Keep labels short: two or three words. They're matched whole.
- Use the words of your app's language, not internal ids. `createNote` becomes "create note"; `cn_v2`
  becomes nothing anyone says.
- Give synonyms through the SDK's vocabulary instead of cramming them into one label.
- Avoid names that collide with the phone: "Battery", "Wi-Fi", "Flashlight" and "Timer" belong to Veya
  and win over a label alone.

## Example requests

Actions and custom capabilities carry example requests. Veya's model learns your action from them, so
they matter more than the description.

- Write 3 to 10, the way different people would say it: "add milk to my list", "put eggs on the
  shopping list", "I need bread".
- Vary the verbs and the order. Don't repeat one template with different nouns.
- Mark the parts that change: `add {item} to my list`.

## Replies

Veya may say your reply out loud, so write for the ear.

<div class="do"><strong>Do</strong> answer in one short sentence: "Added milk to Shopping."</div>
<div class="dont"><strong>Don't</strong> return markup, emoji, lists or "Success!". Veya shows and speaks
text as it is.</div>

- Say what happened, with the thing it happened to.
- Numbers with their units: "3 items", "in 10 minutes".
- When something fails, say why in words a person can act on: "Shopping is full: remove an item first."

## Sharing data

- Share the least that answers the question. Titles first; content only when it helps.
- Mark sensitivity honestly. Messages and health data are `SENSITIVE`; a shopping list is `PUBLIC`. The
  user decides the ceiling, and Veya drops anything above it.
- Expire things that stop being true: a delivered parcel, a finished event.

## Signals

Signals tell Veya something just happened. They're how "what's new" knows, and they can raise a quiet
notification.

<div class="do"><strong>Do</strong> send what a person would want to hear about: a message from someone,
a parcel arriving today, a shared list changing.</div>
<div class="dont"><strong>Don't</strong> send sync events, promotions, streak reminders or "we miss
you".</div>

- One signal per real event. Keep the item id for the same thing, so a newer signal replaces its
  notification instead of adding another.
- Titles read on their own: "New message from Sam", not "1 new item".
- Ask to notify only when it can't wait. Most signals are better found when the user asks.

## Actions

- Offer only actions that are safe to run straight from a request, or easy to undo. There's no
  confirmation step inside Veya.
- Anything that sends, pays or deletes should open your app with the details filled in, and let the
  user finish there.
- Keep `perform` fast. People are waiting for the answer.

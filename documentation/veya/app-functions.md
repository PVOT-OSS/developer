---
title: App Functions
eyebrow: Pvot OS
sidebar: veya
permalink: /documentation/veya/app-functions/
summary: On Pvot OS, Veya ships as a privileged system app and runs the app functions your app declares on Android 17.
---

App Functions are Android's way for an app to expose typed functions to system agents. Running another
app's functions needs `EXECUTE_APP_FUNCTIONS`, which only privileged apps get, so this works with the Veya
built into Pvot OS, not the one from a store.

## What Veya picks up

- Functions with **global scope** that are **enabled**. Activity-scoped functions live only while their
  screen does, so Veya leaves them alone.
- The words people say come from the function's identifier: `createNote` or
  `com.example.NoteFunctions#createNote` becomes "create note". A `description` property, if you set
  one, helps the model rank it.
- People can say "create note in Notes", "Notes create note" or just "create note". When two apps offer
  the same function, Veya asks which.

## Running

- Veya calls your function with no parameters for now. A function that needs one should fail with an
  invalid-argument error; Veya tells the user the app needs more than it can give yet.
- Return a short string as the return value and Veya shows it as "Notes: <your text>", put on one line
  and cut to 280 characters. With no text, it says "Done in Notes: create note."
- Errors become plain replies: denied or blocked by policy is "Notes doesn't let Veya do that",
  anything else, a disabled or removed function included, is "Notes couldn't do that". Veya's list
  refreshes when apps change.
- A call that takes longer than 10 seconds is dropped.
- Nothing runs from the lock screen.

## Design

Name functions like commands: `createNote`, `startTimer`, `addToList`. They become the words people
use. See [Designing for Veya](../../../design/veya/).

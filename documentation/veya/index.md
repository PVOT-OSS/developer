---
title: How Veya reaches your app
eyebrow: Veya
sidebar: veya
permalink: /documentation/veya/
summary: Veya understands a request on the phone, picks the app that can do it, and hands it over. Here is how your app gets picked, and what each way in costs you.
---

## What happens when someone asks

1. **Understanding.** Veya matches the request against phrase rules, then a small on-device model for
   anything the rules miss. Both run on the phone in a few milliseconds.
2. **Choosing.** Every way in below turns into an *action card*: a name, a short description and a few
   example requests. Apps installed after Veya are understood from their cards, with no Veya update.
3. **Asking.** When two actions fit about equally, Veya asks which one. When a detail is missing, it asks
   for that.
4. **Doing.** Veya answers itself, opens your app with the request filled in, or calls into your app.

People can name your app ("add milk in Notes") or not ("add milk to my list"). Naming it always wins. Without
a name, Veya uses the app the user picked for that kind of task, then the phone's default.

## Ways in

| | What you write | What people can do |
| --- | --- | --- |
| [App Actions and shortcuts](app-actions/) | Nothing new: the `shortcuts.xml` you may already ship | Open screens and features, search, start workouts, message and call through your app |
| [Veya SDK](../veya-sdk/quickstart/) | A small service and a few declarations | Ask about your data, run your actions, hear about what just happened |
| [App Functions](app-functions/) | Android 17 app functions | The same, on Pvot OS, where Veya is a system app |

Start with the first. Add the SDK when people should be able to ask your app things, not just open it.

## What Veya never does

- Talk to a server. Veya has no internet permission.
- Send, call or buy on its own. Those open in your app for the user to confirm.
- Read your app's data before the user turns your app on.
- Start a screen your app didn't export, or one in another app.

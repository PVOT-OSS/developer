---
title: App Actions and shortcuts
eyebrow: Veya
sidebar: veya
permalink: /documentation/veya/app-actions/
summary: Veya reads the shortcuts.xml your app already declares for launchers and Google Assistant. No library, no new code.
---

When your app is installed or updated, Veya reads the `shortcuts.xml` that your launcher activity points
to, the same file launchers read. It turns each static shortcut and each App Actions capability into
something people can ask for.

## Static shortcuts

Every static shortcut becomes a request by its short label:

```xml
<shortcut
    android:shortcutId="new_note"
    android:shortcutShortLabel="@string/new_note">
  <intent
      android:action="android.intent.action.VIEW"
      android:targetPackage="com.example.notes"
      android:targetClass="com.example.notes.EditActivity" />
</shortcut>
```

People can then say **"new note in Notes"**, **"Notes new note"**, or just **"new note"**. The label alone
ranks below Veya's own phrases, so a shortcut called "Battery" won't take over "battery".

## App Actions

Veya understands these built-in intents and their parameters:

| Built-in intent | Parameters | People say |
| --- | --- | --- |
| `actions.intent.OPEN_APP_FEATURE` | `feature` (with inline inventory) | "open settings in Notes" |
| `actions.intent.GET_THING` | `thing.name` | "search Notes for groceries" |
| `actions.intent.START_EXERCISE` | `exercise.name` | "start a run in Fitness" |
| `actions.intent.STOP_EXERCISE` | `exercise.name` | "stop my run" |
| `actions.intent.PAUSE_EXERCISE` | `exercise.name` | "pause my workout" |
| `actions.intent.CREATE_MESSAGE` | `message.text`, `message.recipient.name`, `.telephone`, `.email` | "text Sam in Chat saying hi" |
| `actions.intent.CREATE_CALL` | `call.participant.name`, `.telephone`, `call.callFormat` | "video call mom on Chat" |

Fulfilment works as you'd expect: an `<intent>` with `<parameter>` mappings, or a `android:targetUrl`
/ `urlTemplate` with RFC 6570 placeholders (`{x}`, `{?a,b}`, `{&a}`). A filled-in value can't add a host,
query or fragment to your link.

Messaging and calling apps get the number too: if your capability asks for
`message.recipient.telephone` or `call.participant.telephone` and the user named a person, Veya looks the
name up in their contacts (with permission) and asks which number when there's more than one.

```xml
<capability android:name="actions.intent.GET_THING">
  <intent
      android:targetPackage="com.example.notes"
      android:targetClass="com.example.notes.SearchActivity">
    <parameter android:name="thing.name" android:key="query" />
  </intent>
</capability>
```

### Your own capabilities

A capability Veya has no built-in phrases for still works if it has `queryPatterns`. Each pattern becomes a
request, with `$name` standing for a parameter:

```xml
<capability
    android:name="custom.actions.intent.ADD_TO_LIST"
    app:queryPatterns="@array/add_to_list_queries">
  <intent android:targetPackage="com.example.notes" android:targetClass="com.example.notes.AddActivity">
    <parameter android:name="item" android:key="item" />
  </intent>
</capability>
```

```xml
<string-array name="add_to_list_queries">
  <item>add $item to my list</item>
  <item>put $item on the list</item>
</string-array>
```

Naming your app after the pattern ("add milk to my list in Notes") ranks it above Veya's own phrases.

## Rules

- Only intents that start **your own** app are kept, and only to activities that are exported and
  resolvable. Anything else in the file is skipped.
- Veya reads the file once per app version, so changes show up when you ship an update.
- Limits per app: 64 shortcuts, 64 capabilities, 512 inventory items, 8 intents per item, 16 parameters
  or extras per intent, and 100 characters per text.
- People see your apps' shortcuts and actions under **Apps** in Veya, and can turn any app off.

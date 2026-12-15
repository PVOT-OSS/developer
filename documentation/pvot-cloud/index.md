---
title: How Pvot Cloud backs up your app
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/
summary: Pvot Cloud makes encrypted backups of a phone to storage the user picks. Apps that add the Pvot Cloud SDK get their own data, sign-ins included, into those backups and back after a restore.
---

## What happens

1. **Your app shows up.** Pvot Cloud finds every installed app that includes the SDK and lists it under
   **Apps using Pvot Cloud**. Nothing is backed up yet.
2. **The user turns it on.** Pvot Cloud opens a dialog that belongs to your app, run by the SDK inside
   your process. It names Pvot Cloud and shows its signing certificate. Only after the user allows it
   does your app hand data to Pvot Cloud.
3. **Backups run.** Pvot Cloud asks your app for each kind of data it offers, streams it into the backup,
   and encrypts it with the user's recovery phrase alongside their photos and everything else.
4. **Restores go back to you.** On the same phone or a new one, Pvot Cloud gives the data back to the same
   app, signed with the same certificate, and your app is restarted with it in place.

Your app needs no account, server or network permission, and never sees the backup or the phrase.

## What your app can offer

| Kind | What you write | What it covers |
| --- | --- | --- |
| App data, zero code | Nothing: add the library | Files, databases, shared preferences, other app folders and external app files, like Android's Auto Backup |
| App data, declared | A small configuration class | Only the databases, preferences, DataStores and files you name |
| Sign-ins | Two functions | Saved accounts and passwords, exported in readable form so they survive a new phone |
| Your own types | An export and an import function | Anything else, in any format, with a schema version |

Start with [Add backups in five minutes](quickstart/).

## What users see

Each app has a switch, the result of its last backup ("Backed up just now", "Skipped: The app turned off
backups.") and **Restore from backup** once there is one. If the user clears your app's data, the
approval goes with it, and Pvot Cloud asks again before restoring.

## Where the data goes

Pvot Cloud writes backups in the [restic](https://restic.net) repository format to a folder, SD card or
USB drive the user chooses. Your app's data sits under `apps/<your package>/` in each snapshot, encrypted
and deduplicated with everything else. With the recovery phrase, the user can open it on a computer
with `restic`. See [Backup formats](formats/).

## Status

The SDK is version 1 of the contract and lives in the
[PvotCloud](https://github.com/PVOT-OSS/PvotCloud) repository (`sdk/api` and `sdk/agent`, Apache-2.0). It
is not on Maven yet; until its first release, build it from source.

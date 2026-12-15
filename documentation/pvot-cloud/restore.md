---
title: How restores work
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/restore/
summary: Pvot Cloud restores app data first, then sign-ins, then your own types, and restarts your app so it starts from the restored state.
---

## Order

1. Pvot Cloud finds the newest snapshot that contains your app and checks the installed app has the
   certificate the backup was made with.
2. It connects to your agent and checks it still trusts Pvot Cloud, asking the user if not.
3. It imports `app-data`, then `credentials`, then your own types. A type the installed app no longer
   declares is skipped.
4. It calls `restoreFinished()`. Your `onRestoreFinished` block runs.
5. Your app's process restarts, unless you set `needsRestart = false` and no shared preferences were
   replaced.

## Why the restart

Your app may already be running, with databases open and settings in memory, when files change under
it. Android caches shared preferences in memory and can't be told to read them again, so the SDK
always restarts the process after it replaced a preferences file, whatever `needsRestart` says.
With `needsRestart = false` and no preferences, reload your state in `onRestoreFinished`.

## What gets replaced

App data restores over what's there: files in the backup replace the same files, and databases lose
their old journals. Files that aren't in the backup are left alone. Paths in a backup can't leave your
app's folders, or reach `cache/`, `code_cache/`, `no_backup/` or `lib/`; a backup that tries is refused.

## When it fails

| Result | What the user sees |
| --- | --- |
| `OK` | "Your app's data is back." |
| `NOT_CONSENTED`, `UNTRUSTED_PEER` | "Your app has not allowed Pvot Cloud to restore its data." |
| `SCHEMA_TOO_NEW` | The restore fails; update the app and try again |
| `IO`, `INTERNAL` | The restore fails, with your app's message |

If your process dies during an import, Pvot Cloud reports the restore as failed, never as an empty
success.

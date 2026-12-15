---
title: Choose what to back up
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/choosing-data/
summary: Name a configuration class in your manifest and list the data that matters. Add your own types with an export and an import.
---

## Name a configuration

```xml
<application>
    <meta-data
        android:name="org.prauga.cloud.sdk.CONFIG"
        android:value="com.example.ledger.LedgerBackup" />
</application>
```

```kotlin
class LedgerBackup : BackupAgentConfigProvider {
    override fun backupAgentConfig(context: Context) = backupAgent {
        schemaVersion = 2
        database("ledger.db")
        sharedPreferences("settings")
        dataStore("prefs")
        files("presets")
    }
}
```

The class needs a public constructor with no arguments. The library's R8 rules keep it in minified
builds. Once a configuration is named, the SDK uses it whether or not `allowBackup` is set.

## What you can declare

| Call | Backs up |
| --- | --- |
| `database("ledger.db")` | That SQLite database, copied consistently while the app may be using it |
| `sharedPreferences("settings")` | `shared_prefs/settings.xml` |
| `dataStore("prefs")` | `files/datastore/prefs.preferences_pb` |
| `files("presets")` | A file or folder under `filesDir` |
| `everything()` | The zero-code set; combine it with your own types |
| `custom(type, export, import)` | Your own data, in your own format |
| `credentials(export, import)` | Sign-ins, see [Back up sign-ins](../sign-ins/) |
| `reEnrolOnRestore("…")` | A note about something that can't be restored |
| `onRestoreFinished { … }` | Code to run after a restore |
| `needsRestart` | Whether to restart your app after a restore (default `true`) |

Anything you don't declare stays out. In the Ledger sample, an unsent draft in `files/` is not declared
and is not restored.

## Your own types

```kotlin
custom(
    "budget",
    export = { out -> out.write(budgetFile.readBytes()) },
    import = { source, fromSchema ->
        val text = source.readBytes().decodeToString()
        budgetFile.writeText(if (fromSchema < 2) "$text EUR" else text)
    },
)
```

- `export` writes to a stream; `import` reads from one. Both run on the SDK's worker thread, never on the
  main thread.
- Type names are yours, except `app-data` and `credentials`.
- Throw `IOException` to fail that backup or restore; the user sees it failed. The SDK also reports
  `IllegalStateException`, `IllegalArgumentException` and `SecurityException` as failures. Anything else
  crashes your process, which Pvot Cloud also reports as a failure.

## Schema versions

`schemaVersion` starts at 1. Raise it when what you export changes shape. On restore your `import`
receives the version the backup was made with, and must accept every version you ever shipped. A backup
from a newer version than the installed app is refused with `SCHEMA_TOO_NEW`, and nothing is written.

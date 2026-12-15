---
title: Add backups in five minutes
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/quickstart/
summary: Add the library, install Pvot Cloud, turn your app on and back it up. No code needed for the default.
---

## 1. Add the library

The SDK isn't published yet. Check out the PvotCloud repository next to your app and depend on the agent
module:

```kotlin
// settings.gradle.kts
include(":sdk:api", ":sdk:agent")
project(":sdk:api").projectDir = file("../PvotCloud/sdk/api")
project(":sdk:agent").projectDir = file("../PvotCloud/sdk/agent")

// app/build.gradle.kts
dependencies { implementation(project(":sdk:agent")) }
```

The library merges an exported agent service and an approval activity into your manifest, and a
`<queries>` entry so your app can see providers. You don't declare them yourself.

## 2. Check your backup flag

With no configuration, the SDK backs up what Android's Auto Backup would:

- `files/`, `databases/` (copied consistently, without journals), `shared_prefs/` and your other app
  folders
- the external files folder
- **not** `cache/`, `code_cache/`, `no_backup/` or symbolic links

It does this only if your app allows backups: `android:allowBackup="true"`, which is Android's default.
An app with `allowBackup="false"` and no configuration is listed in Pvot Cloud but skipped, with "The app
turned off backups." To back it up anyway, [declare what to back up](../choosing-data/).

The SDK does not read your `dataExtractionRules` or `fullBackupContent` files. If you exclude things
there, declare what to back up instead.

## 3. Try it

1. Install Pvot Cloud and set it up: pick a folder and save the recovery phrase.
2. Open **Apps using Pvot Cloud** and turn your app on. Your app's approval dialog opens; allow it.
3. Go back and tap **Back up now**. Your app's row shows "Backed up just now".
4. Clear your app's data (`adb shell pm clear <your package>`), then tap **Restore from backup**. Allow
   Pvot Cloud again in your app's dialog. Your data is back and your app restarts.

[Test on a device](../testing/) covers the sample apps and what to check.

## Next

- [Choose what to back up](../choosing-data/)
- [Back up sign-ins](../sign-ins/)
- [How restores work](../restore/)

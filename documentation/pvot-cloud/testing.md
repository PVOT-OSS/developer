---
title: Test on a device
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/testing/
summary: Four sample apps cover every kind of backup. Run them next to yours and check that what comes back is what went in.
---

## The samples

The PvotCloud repository has four apps in `samples/`, one for each way in:

| Sample | Shows |
| --- | --- |
| `notes` | Zero code: a file, a database and preferences come back with only the library added |
| `ledger` | A declared database and preferences, a custom `budget` type and schema 2; an undeclared draft stays out |
| `vault` | Sign-ins encrypted with a Keystore key, exported in readable form and encrypted again on import |
| `optout` | `allowBackup="false"` and no configuration: listed in Pvot Cloud, skipped with the app's reason |

Build them with Pvot Cloud:

```sh
./gradlew :app:assembleDebug :samples:notes:assembleDebug :samples:ledger:assembleDebug \
    :samples:vault:assembleDebug :samples:optout:assembleDebug
```

## A round trip

1. Add some data in your app.
2. In Pvot Cloud, turn your app on, allow it, and tap **Back up now**.
3. Clear your app's data: `adb shell pm clear <your package>`.
4. Tap **Restore from backup**, allow Pvot Cloud again, and open your app.

Check that:

- files and preferences are identical (`md5sum` them as root on a userdebug build)
- database rows are the same; the file itself differs, because the backup is a compacted copy
- sign-ins decrypt with the new key
- data you didn't declare is not there
- your app starts from the restored state without being restarted by hand

## Automated tests

The SDK's own device tests run the agent against itself: refusing an unapproved caller, an export and
import over a real pipe, a newer schema refused, and paths outside the app rejected. Run them with:

```sh
./gradlew :sdk:agent:connectedDebugAndroidTest :sdk-host:connectedDebugAndroidTest
```

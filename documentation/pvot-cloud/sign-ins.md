---
title: Back up sign-ins
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/sign-ins/
summary: Saved accounts and passwords encrypted with an Android Keystore key can't move as bytes. Export them in readable form and encrypt them again on import.
---

## Why bytes aren't enough

A key in the Android Keystore never leaves the phone, and clearing your app's data deletes it. Data you
encrypted with it is useless on a new phone, or after a reinstall, even if every byte comes back.

So export sign-ins in readable form and let Pvot Cloud protect them: they go into the same backup as
everything else, encrypted with the user's recovery phrase.

## Export and import

```kotlin
class VaultBackup : BackupAgentConfigProvider {
    override fun backupAgentConfig(context: Context): BackupAgentConfig {
        val store = VaultStore(context)
        return backupAgent {
            needsRestart = false
            credentials(export = store::all, import = store::replaceAll)
            reEnrolOnRestore("Turn fingerprint unlock on again")
        }
    }
}
```

`export` returns a list of `Credential(id, label, username, secret, uri, notes)`; `import` receives the
same list and stores it with a new key. `Credential.toString()` leaves the secret out, so it doesn't end
up in logs by accident.

Sign-ins are imported after app data, so `import` can rely on your databases and preferences being back
already.

## What stays on the phone

Some things can't move: biometric unlock, device-bound keys, passkeys. List them with
`reEnrolOnRestore`. Pvot Cloud receives the notes with your app's description; it does not show them to
the user yet.

## Don't mix the two

Leave Keystore-encrypted files out of the app data you back up, or they come back as files no key can
open. In the Vault sample, the encrypted store is not declared as app data at all; only the
`credentials` export carries the sign-ins.

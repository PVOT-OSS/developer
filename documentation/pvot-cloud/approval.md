---
title: Who can read your data
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/approval/
summary: Every call is checked against the caller's signing certificate. A provider gets your data only after your user, or you, allowed it.
---

## On every call

The agent service is exported, because providers are other apps. It checks the signing certificate of
the calling app on every export, import and restore. It accepts a caller when:

- **the user allowed it** in the dialog the SDK shows inside your app, or
- **you pinned it** in your manifest.

Anything else gets `UNTRUSTED_PEER` and no data. A provider may still ask for your app's description;
until it is trusted, the description leaves out data sizes and says `callerTrusted = false`.

## The approval dialog

Pvot Cloud opens it when the user turns your app on, and before a restore if the approval is missing.
It's an activity in your app (`org.prauga.cloud.sdk.TRUST_PROVIDER`) that:

- learns which app called it from Android, so a provider can't pretend to be another one
- shows the provider's name and certificate fingerprint
- ignores taps while another window covers it
- stores the approved certificate in your app's `no_backup` folder

Clearing your app's data removes approvals. A restore onto a fresh install therefore asks the user
again, inside your app, before anything is written.

## Pinning a provider

To trust a provider without asking, list its certificate SHA-256 in your manifest, separated by commas:

```xml
<meta-data
    android:name="org.prauga.cloud.sdk.TRUSTED_PROVIDERS"
    android:value="53a4d16944ecb2a7…,cd34…" />
```

Pvot Cloud's release certificate will be published here when the app ships.

## Taking it back

`TrustedProviders.revokeAll(context)` forgets every approval, for example from your settings screen.
`TrustedProviders.approved(context)` lists the approved certificates.

## What Pvot Cloud checks

Pvot Cloud records your app's certificate when the user turns it on. It skips a backup if the installed
app is signed differently, and restores only to an app with the same package name and certificate.

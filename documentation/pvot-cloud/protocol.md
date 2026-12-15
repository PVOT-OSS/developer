---
title: Binder protocol
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/protocol/
summary: The contract between an app and a backup provider, for anyone writing a provider or checking what the SDK does.
---

Version 1. The SDK implements the app side; Pvot Cloud implements the provider side. Any provider can
implement it.

## Finding each other

| Intent action | Who declares it | What it is |
| --- | --- | --- |
| `org.prauga.cloud.sdk.AGENT` | the app (merged from the SDK) | `IBackupAgent`, a bound service |
| `org.prauga.cloud.sdk.TRUST_PROVIDER` | the app (merged from the SDK) | the approval activity, started for a result |
| `org.prauga.cloud.sdk.PROVIDER` | the provider | `IBackupProvider`, a bound service |

Both sides declare `<queries>` for the other's action, so no `QUERY_ALL_PACKAGES` is needed.

## Interfaces

```aidl
interface IBackupAgent {
    int contractVersion() = 0;
    Bundle describe() = 1;
    oneway void exportData(String type, in ParcelFileDescriptor sink, IResultCallback callback) = 2;
    oneway void importData(String type, int fromSchema, in ParcelFileDescriptor source, IResultCallback callback) = 3;
    oneway void restoreFinished() = 4;
}

oneway interface IResultCallback {
    void onProgress(long bytes) = 0;
    void onResult(int code, String reason) = 1;
}

interface IBackupProvider {
    int contractVersion() = 0;
    Bundle describe() = 1;
}
```

Transaction ids are fixed. Methods are only ever added, never changed.

## Descriptions

Descriptions are `Bundle`s, so fields can be added. Readers ignore keys they don't know.

**Agent:** `contractVersion` (int), `schemaVersion` (int), `types` (list of bundles with `name`, `kind`
`APP_DATA`/`CREDENTIALS`/`CUSTOM`, `estimatedBytes`), `needsRestart` (boolean), `reEnrolOnRestore`
(string list), `skippedReason` (string or absent), `callerTrusted` (boolean).

**Provider:** `contractVersion`, `displayName`, `capabilities` (string list; `BACKUP` in version 1).

## Streams

Data never travels in a Binder call. The provider creates a reliable pipe
(`ParcelFileDescriptor.createReliablePipe()`), passes one end, and closes its own copy of that end. The
app writes or reads on its own worker thread and closes its end with an error if it fails, so the reader
can tell a failure from the end of the data. The result arrives through `onResult`; progress through
`onProgress` about every megabyte.

## Result codes

| Code | Name | Meaning |
| --- | --- | --- |
| 0 | `OK` | Done |
| 1 | `SKIPPED` | The app has nothing for this type, or turned backups off |
| 2 | `NOT_CONSENTED` | The provider found the app has not approved it |
| 3 | `UNTRUSTED_PEER` | The app refused the caller |
| 4 | `SCHEMA_TOO_NEW` | The backup is newer than the app |
| 5 | `BUSY` | Reserved |
| 6 | `IO` | Reading or writing failed |
| 7 | `INTERNAL` | Anything else |

Unknown codes are read as `INTERNAL`.

## Provider rules

Pvot Cloud, and any provider that wants apps to trust it, should:

- encrypt backups end to end
- give the user a switch per app and ask through the app's approval dialog
- restore only to the same package and signing certificate
- treat a dead process, a broken pipe or a missing result as a failure, never as empty data
- give up on a transfer with no progress for 120 seconds
- carry no analytics or third-party SDKs, and publish its source

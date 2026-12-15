---
title: Backup formats
eyebrow: Pvot Cloud
sidebar: cloud
permalink: /documentation/pvot-cloud/formats/
summary: Everything Pvot Cloud writes can be read without Pvot Cloud: a restic repository, a tar archive per app and plain JSON.
---

## In the repository

Pvot Cloud writes restic repository format v2. Each snapshot holds your app under:

```
apps/
  com.example.ledger/
    app.json
    app-data
    budget
```

One file per type your app exports, plus `app.json`.

## app.json

```json
{
  "format": "org.prauga.cloud.app",
  "packageName": "com.example.ledger",
  "label": "Ledger",
  "versionCode": 12,
  "certificate": "53a4d16944ecb2a7…",
  "schemaVersion": 2,
  "types": ["app-data", "budget"]
}
```

## app-data

A POSIX tar archive (ustar). Each entry's path starts with where it came from:

| Folder | Comes from |
| --- | --- |
| `file/` | `filesDir` |
| `db/` | `databases/`, one consistent copy per database |
| `sp/` | `shared_prefs/` |
| `root/` | other folders in the app's data folder |
| `ext/` | the external files folder |

## credentials

```json
{
  "format": "org.prauga.cloud.sdk.credentials",
  "version": 1,
  "credentials": [
    { "id": "1", "label": "Mail", "username": "me@example.org", "secret": "…", "uri": "https://mail.example.org" }
  ]
}
```

`uri` and `notes` are optional. Inside the repository this is encrypted like everything else; once
restored to a computer it is plain text, so treat it like a password export.

## Your own types

Whatever your `export` wrote.

## Opening a backup on a computer

```sh
restic -r /path/to/the/folder restore latest --target restored --include /apps/com.example.ledger
tar -xf restored/apps/com.example.ledger/app-data -C ledger-data
```

restic asks for the password: the user's 12-word recovery phrase, words separated by spaces.

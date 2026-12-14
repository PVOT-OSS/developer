#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Saalim Quadri <danascape@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""Copies the specs that live in each product's repo into this site.

The repos stay the source: a spec changes in the same commit as the code it describes. Run this with
the repos checked out next to this one, then commit what it writes. Each page records the commit it
came from.

    python3 scripts/sync.py            # ../Veya-sdk, ../Veya-model
    python3 scripts/sync.py --check    # exit 1 if a copy is out of date
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
GITHUB = "https://github.com/PVOT-OSS"

SOURCES = [
    {
        "repo": "Veya-sdk",
        "out": "documentation/veya-sdk",
        "eyebrow": "Veya SDK",
        "docs": ["quickstart", "context", "vocabulary", "actions", "signals", "stability", "protocol"],
    },
    {
        "repo": "Veya-model",
        "out": "documentation/veya-model",
        "eyebrow": "Veya model",
        "docs": ["contract"],
    },
]

SPDX = re.compile(r"\A\s*<!--.*?-->\s*", re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def titles(source: dict, repo: Path) -> dict:
    found = {}
    for name in source["docs"]:
        heading = re.search(r"^#\s+(.+)$", (repo / "docs" / f"{name}.md").read_text(), re.M)
        found[name] = heading.group(1).strip() if heading else name
    return found


def page(source: dict, repo: Path, commit: str, name: str, named: dict) -> str:
    text = (repo / "docs" / f"{name}.md").read_text()
    text = SPDX.sub("", text)
    heading = re.match(r"#\s+(.+)\n+", text)
    if not heading:
        sys.exit(f"{source['repo']}/docs/{name}.md has no title heading")
    title = heading.group(1).strip()
    body = text[heading.end():]

    def link(match: re.Match) -> str:
        target = match.group(1)
        if re.match(r"[a-z]+:|#", target):
            return match.group(0)
        path, _, anchor = target.partition("#")
        anchor = f"#{anchor}" if anchor else ""
        if "/" not in path and path.endswith(".md") and path[:-3] in source["docs"]:
            return f"](../{path[:-3]}/{anchor})"
        resolved = (Path("docs") / path).as_posix()
        parts = []
        for part in resolved.split("/"):
            if part == "..":
                parts.pop()
            elif part not in ("", "."):
                parts.append(part)
        kind = "tree" if path.endswith("/") else "blob"
        return f"]({GITHUB}/{source['repo']}/{kind}/{commit}/{'/'.join(parts)}{anchor})"

    body = LINK.sub(link, body)
    # A link that reads as a file name reads as the page's title here.
    body = re.sub(
        r"\[`?(\w+)\.md`?\]\(\.\./(\w+)/",
        lambda m: f"[{named.get(m.group(2), m.group(1))}](../{m.group(2)}/" if m.group(1) == m.group(2) else m.group(0),
        body,
    )
    front = "\n".join(
        [
            "---",
            "# Copied by scripts/sync.py; edit the source instead.",
            f"title: {quote(title)}",
            f"eyebrow: {source['eyebrow']}",
            "sidebar: veya",
            f"permalink: /{source['out']}/{name}/",
            f"source: {GITHUB}/{source['repo']}/blob/{commit}/docs/{name}.md",
            f"source_name: {source['repo']}/docs/{name}.md",
            f"source_commit: {commit}",
            "---",
            "",
        ]
    )
    return front + body.lstrip()


def quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for source in SOURCES:
        repo = SITE.parent / source["repo"]
        commit = git(repo, "rev-parse", "HEAD")
        if git(repo, "status", "--porcelain", "docs"):
            print(f"warning: {source['repo']}/docs has uncommitted changes", file=sys.stderr)
        named = titles(source, repo)
        out = SITE / source["out"]
        out.mkdir(parents=True, exist_ok=True)
        for name in source["docs"]:
            target = out / f"{name}.md"
            content = page(source, repo, commit, name, named)
            if target.exists() and target.read_text() == content:
                continue
            stale.append(target.relative_to(SITE))
            if not args.check:
                target.write_text(content)
    for path in stale:
        print(("stale: " if args.check else "wrote: ") + str(path))
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())

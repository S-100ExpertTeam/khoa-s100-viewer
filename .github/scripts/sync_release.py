#!/usr/bin/env python3
"""Bring README.md and CHANGELOG.md in line with the latest GitHub release.

The installer is published as a release asset, so a new version adds no commit
and the repository looks older than the software. This script copies what the
latest release says into two tracked files:

  README.md     the block between the latest-release markers
  CHANGELOG.md  one section per version, newest first

It needs the GitHub CLI, with GH_REPO and GH_TOKEN set when run outside a clone
that already points at the repository. Running it twice changes nothing.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
CHANGELOG = ROOT / "CHANGELOG.md"

START = "<!-- latest-release:start -->"
END = "<!-- latest-release:end -->"

VERSION_HEADING = re.compile(r"^##\s+v?(\d+(?:\.\d+)+)\b.*$")
NOTES_HEADING = re.compile(r"^#\s+release\s+notes\s*$", re.IGNORECASE)
TOP_HEADING = re.compile(r"^#\s")

CHANGELOG_INTRO = (
    "# Changelog\n"
    "\n"
    "Changes in each version of KHOA S-100 Viewer, newest first.\n"
    "This file is written from the release notes when a release is published.\n"
)


def gh_json(*args):
    out = subprocess.run(
        ["gh", *args], check=True, capture_output=True, text=True, encoding="utf-8"
    ).stdout
    return json.loads(out)


def version_of(tag):
    return tag[1:] if tag[:1] in ("v", "V") else tag


def version_key(version):
    return tuple(int(part) for part in version.split("."))


def release_notes_part(body):
    """The text under a top-level 'Release Notes' heading, or the whole body."""
    lines = body.replace("\r\n", "\n").split("\n")
    for index, line in enumerate(lines):
        if NOTES_HEADING.match(line.strip()):
            rest = lines[index + 1:]
            for end, later in enumerate(rest):
                if TOP_HEADING.match(later):
                    rest = rest[:end]
                    break
            return rest
    return lines


def split_by_version(lines):
    """Map version -> text of its section. Lines before the first heading are dropped."""
    sections = {}
    current = None
    for line in lines:
        match = VERSION_HEADING.match(line)
        if match:
            current = match.group(1)
            sections[current] = []
        elif current is not None:
            sections[current].append(line.rstrip())
    return {version: "\n".join(text).strip() for version, text in sections.items()}


def build_changelog(release, dates):
    notes = release_notes_part(release["body"] or "")
    from_release = split_by_version(notes)
    if not from_release:
        # Notes written for this version only, without a version heading.
        text = "\n".join(line.rstrip() for line in notes).strip()
        if text:
            from_release = {version_of(release["tagName"]): text}

    sections = {}
    if CHANGELOG.exists():
        existing = CHANGELOG.read_text(encoding="utf-8").replace("\r\n", "\n")
        sections = split_by_version(existing.split("\n"))
    sections.update(from_release)

    parts = [CHANGELOG_INTRO]
    for version in sorted(sections, key=version_key, reverse=True):
        date = dates.get(version)
        heading = f"## {version} ({date})" if date else f"## {version}"
        parts.append(f"{heading}\n{sections[version]}\n" if sections[version] else f"{heading}\n")
    return "\n".join(parts)


def build_readme(release, repo):
    with open(README, encoding="utf-8", newline="") as handle:
        text = handle.read()
    newline = "\r\n" if "\r\n" in text else "\n"

    start = text.find(START)
    end = text.find(END)
    if start < 0 or end < start:
        sys.exit(f"README.md must contain {START} and {END}")

    version = version_of(release["tagName"])
    block = [
        START,
        "# Latest release",
        f"**[KHOA S-100 Viewer {version}]({release['url']})** was released on "
        f"{release['publishedAt'][:10]}.",
        "",
        f"Download the installer from the [latest release](https://github.com/{repo}/releases/latest).",
        "Changes in each version are listed in [CHANGELOG.md](CHANGELOG.md).",
        END,
    ]
    return text[:start] + newline.join(block) + text[end + len(END):]


def write_if_changed(path, text):
    if path.exists():
        with open(path, encoding="utf-8", newline="") as handle:
            if handle.read() == text:
                return False
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return True


def main():
    release = gh_json("release", "view", "--json", "tagName,name,publishedAt,body,url")
    listed = gh_json(
        "release", "list", "--limit", "200", "--json", "tagName,publishedAt,isDraft,isPrerelease"
    )
    dates = {
        version_of(item["tagName"]): item["publishedAt"][:10]
        for item in listed
        if not item["isDraft"] and not item["isPrerelease"] and item["publishedAt"]
    }
    repo = os.environ.get("GH_REPO") or gh_json("repo", "view", "--json", "nameWithOwner")["nameWithOwner"]

    changed = [
        path.name
        for path, text in (
            (README, build_readme(release, repo)),
            (CHANGELOG, build_changelog(release, dates)),
        )
        if write_if_changed(path, text)
    ]
    print(f"{release['tagName']}: " + (", ".join(changed) + " updated" if changed else "nothing to update"))

    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            handle.write(f"tag={release['tagName']}\n")


if __name__ == "__main__":
    main()

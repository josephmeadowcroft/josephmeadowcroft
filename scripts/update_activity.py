"""Refresh the "Recent activity" section of README.md from my public GitHub events.

Run by .github/workflows/update-activity.yml every 6 hours. Uses only the
standard library so the workflow needs no dependencies.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from datetime import datetime

USER = os.environ.get("GH_USERNAME", "josephmeadowcroft")
TOKEN = os.environ.get("GITHUB_TOKEN")
README = os.environ.get("README_PATH", "README.md")
MAX_ITEMS = 6

START = "<!--RECENT_ACTIVITY:START-->"
END = "<!--RECENT_ACTIVITY:END-->"


def fetch_events() -> list[dict]:
    """Return recent public events, or read them from EVENTS_FILE when testing."""
    if path := os.environ.get("EVENTS_FILE"):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USER}-profile-readme",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    url = f"https://api.github.com/users/{USER}/events/public?per_page=100"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
        return json.load(resp)


def repo_link(full_name: str) -> str:
    owner, _, name = full_name.partition("/")
    label = name if owner.lower() == USER.lower() else full_name
    return f"[**{label}**](https://github.com/{full_name})"


def describe(event: dict) -> str | None:
    """Turn one event into a line of Markdown, or None if it isn't worth showing."""
    kind = event.get("type")
    repo = event.get("repo", {}).get("name", "")
    payload = event.get("payload") or {}
    link = repo_link(repo)

    if kind == "PushEvent":
        return f"🔨 Pushed code to {link}"
    if kind == "PullRequestEvent":
        pr = payload.get("pull_request") or {}
        number = payload.get("number") or pr.get("number")
        pr_link = f"[#{number}](https://github.com/{repo}/pull/{number})" if number else "a pull request"
        action = payload.get("action")
        if action == "opened":
            return f"🔀 Opened PR {pr_link} in {link}"
        if action == "closed" and pr.get("merged"):
            return f"✅ Merged PR {pr_link} in {link}"
        return None
    if kind == "CreateEvent" and payload.get("ref_type") == "repository":
        return f"✨ Created a new repository {link}"
    if kind == "ReleaseEvent" and payload.get("action") == "published":
        tag = (payload.get("release") or {}).get("tag_name", "a new version")
        return f"🚀 Released `{tag}` of {link}"
    if kind == "IssuesEvent" and payload.get("action") == "opened":
        return f"📝 Opened an issue in {link}"
    return None


def build_lines(events: list[dict]) -> list[str]:
    lines: list[str] = []
    seen: set[tuple[str, str]] = set()
    profile_repo = f"{USER}/{USER}".lower()

    for event in events:  # the API returns newest first
        repo = event.get("repo", {}).get("name", "")
        if repo.lower() == profile_repo:
            continue  # don't report edits to this README itself
        text = describe(event)
        if not text:
            continue
        # One line per repo per kind of action, so a busy day doesn't flood the list.
        key = (repo.lower(), text.split(" ")[0])
        if key in seen:
            continue
        seen.add(key)

        when = datetime.fromisoformat(event["created_at"].replace("Z", "+00:00"))
        lines.append(f"- {text} · <sub>{when.day} {when:%b %Y}</sub>")
        if len(lines) >= MAX_ITEMS:
            break
    return lines


def main() -> int:
    with open(README, encoding="utf-8") as fh:
        readme = fh.read()
    if START not in readme or END not in readme:
        print(f"Markers not found in {README}; nothing to do.", file=sys.stderr)
        return 1

    lines = build_lines(fetch_events()) or ["_No recent public activity. Probably revising._"]
    block = f"{START}\n" + "\n".join(lines) + f"\n{END}"
    updated = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.DOTALL)

    if updated != readme:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(updated)
        print("README updated.")
    else:
        print("No changes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

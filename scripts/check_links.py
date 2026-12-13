"""Fetch every http(s) link in README.md, STATUS.md and docs/**/*.md. Exit 1 on any non-200.

usage: python3 scripts/check_links.py
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>|(?<![\"'(])(https?://[^\s)\]>\"'`]+)")
TIMEOUT = 20
# api endpoints are not web pages; they answer only authenticated calls, so they are not link-checked.
SKIP = {"https://api.meta.ai/v1"}
UA = "meta-muse-link-check/1.0"


def sources() -> list[Path]:
    files = [ROOT / "README.md", ROOT / "STATUS.md"]
    files += sorted((ROOT / "docs").rglob("*.md"))
    return [f for f in files if f.exists()]


def links(path: Path) -> set[str]:
    found: set[str] = set()
    for match in LINK.finditer(path.read_text(encoding="utf-8")):
        url = next(g for g in match.groups() if g)
        url = url.rstrip(".,;:`")
        if url not in SKIP:
            found.add(url)
    return found


def status(url: str) -> int:
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return response.status
        except urllib.error.HTTPError as exc:
            if method == "GET" or exc.code not in (403, 405):
                return exc.code
        except (urllib.error.URLError, TimeoutError, OSError):
            if method == "GET":
                return 0
    return 0


def main() -> int:
    failures = 0
    checked: dict[str, int] = {}
    for path in sources():
        for url in sorted(links(path)):
            if url not in checked:
                checked[url] = status(url)
            code = checked[url]
            if code != 200:
                failures += 1
                print(f"{code} {url} ({path.relative_to(ROOT)})")
    print(f"checked {len(checked)} unique links in {len(sources())} files; failures: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

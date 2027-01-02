"""Check the public preview pointer, release assets, highlights and local guide links."""
import datetime
import json
import os
from pathlib import Path
import re
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com/repos/clarkdickens/canary-support/releases/"
ASSETS = {"Canary-Windows-x64.msi", "Canary-Windows-x64.zip", "Canary-macOS.dmg",
          "Canary-macOS.zip", "appcast-macos.xml", "appcast-windows.xml", "SHA256SUMS.txt",
          "Canary-Enterprise-Deployment-Kit.zip", "Canary-Enterprise-Windows-x64.msi",
          "Canary-Enterprise-Windows-x64.intunewin", "Canary-Enterprise-macOS.pkg",
          "enterprise-example.json"}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def version(value):
    require(re.fullmatch(r"[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[1-9][0-9]?", value), "Invalid version")
    yy, month, day, n = map(int, value.split("."))
    return datetime.date(2000 + yy, month, day), n


def check(pointer, data, release, publishing=False):
    version(pointer)
    require(not release["draft"] and not release["prerelease"], "Expected a public stable release")
    require(release["tag_name"] == "v" + pointer, "Latest release differs from the preview feed")
    missing = ASSETS.difference(a["name"] for a in release["assets"])
    require(not missing, "Missing public downloads: " + ", ".join(sorted(missing)))
    require(data["schema"] == 1 and 1 <= len(data["releases"]) <= 3, "Unexpected catalog")
    rows = data["releases"]
    current = rows[0]["version"] == pointer
    if publishing and not current:
        require(version(rows[0]["version"]) < version(pointer), "Catalog ahead of feed")
        print("::warning::New release detected. Verify the matching documentation PR and rerun after merge.")
    else:
        require(current, "Release highlights do not match the preview feed")
        require(rows[0]["date"] == release["published_at"][:10], "Wrong publication date")
    previous = None
    for item in rows:
        key = version(item["version"])
        require(previous is None or key < previous, "Releases must be unique and newest first")
        previous = key
        datetime.date.fromisoformat(item["date"])
        require(set(item) == {"version", "date", "highlights"}, "Invalid release fields")
        require(isinstance(item["highlights"], list) and len(item["highlights"]) <= 6, "Invalid bullets")
        for point in item["highlights"]:
            require(set(point) == {"title", "text"}, "Invalid highlight fields")
            for field, limit in [("title", 96), ("text", 450)]:
                value = point[field]
                require(isinstance(value, str) and 0 < len(value.strip()) <= limit and
                        not re.search(r"[<>\x00-\x1f]|://|\]\(", value), "Expected short plain text")
    print("Verified public release", pointer)


def guides():
    pages = [ROOT / "README.md", *(ROOT / "docs").rglob("*.md")]
    count = 0
    for page in pages:
        body = page.read_text(encoding="utf-8")
        refs = dict(re.findall(r"^\[([^\]]+)\]: (\S+)", body, re.M))
        for link, label in re.findall(r"\[[^\]\n]+\](?:\(([^)\n]+)\)|\[([^\]\n]+)\])", body):
            target = link or refs.get(label)
            require(target, f"Missing reference in {page.name}: {label}")
            if target.startswith(("https://", "mailto:", "http://")):
                continue
            path, _, anchor = target.partition("#")
            dest = (page.parent / path).resolve() if path else page
            require(ROOT in dest.parents and dest.is_file(), f"Broken link in {page.name}: {target}")
            if anchor:
                titles = re.findall(r"^#+ (.+)$", dest.read_text(encoding="utf-8"), re.M)
                require(anchor in [re.sub("[^a-z0-9 -]", "", t.lower()).replace(" ", "-")
                                   for t in titles], f"Broken heading in {page.name}: {target}")
            count += 1
    print("Verified", count, "internal links across", len(pages), "Markdown files")


if __name__ == "__main__":
    pointer = (ROOT / "updates/preview.txt").read_text().strip()
    data = json.loads((ROOT / "updates/releases.json").read_text(encoding="utf-8"))
    headers = {"User-Agent": "Canary-public-docs"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(API + "latest", headers=headers), timeout=20) as res:
        check(pointer, data, json.load(res), "--publishing" in sys.argv)
    guides()

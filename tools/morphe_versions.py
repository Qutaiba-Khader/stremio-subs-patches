#!/usr/bin/env python3
"""The Morphe versions this bundle is built on, and the newest ones.

  python3 tools/morphe_versions.py                 print what the last release was built on and the newest versions
  python3 tools/morphe_versions.py --apply         also write the newest versions into the build files
  --github-output FILE                             append changed=, released=, target= for GitHub Actions

The newest versions:
  morphe-patcher  what the newest morphe-desktop release is built with: that CLI applies this bundle in morphe-builder,
                  and it warns about a bundle built for an older patcher than its own patches
  smali           what that morphe-patcher release is built with (they must match)
  plugin          the newest stable tag of the Morphe Patches Gradle plugin that is actually published (a tag can come
                  before its upload). From 2.3.0 its id is software.morphe.patches, on the Gradle Plugin Portal; before,
                  app.morphe.patches on GitHub Packages. The id in settings.gradle.kts is written to match the version.

changed=true means the last release (the newest v* tag) was built on other versions, so a new release is due. It is
read from the tag, not from the working tree, so a hand-made upgrade merged into main is released too.
GITHUB_TOKEN is used when set (the API allows 60 calls an hour without it).
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOML = "gradle/libs.versions.toml"
SETTINGS = "settings.gradle.kts"
API = "https://api.github.com/repos/MorpheApp"

PATCHER_RE = re.compile(r'^(morphe-patcher\s*=\s*")([^"]+)(")', re.M)
SMALI_RE = re.compile(r'^(smali\s*=\s*")([^"]+)(")', re.M)
PLUGIN_RE = re.compile(r'id\("((?:app|software)\.morphe\.patches)"\)\s+version\s+"([^"]+)"')
NEW_PLUGIN_ID_FROM = (2, 3, 0)   # the plugin's id became software.morphe.patches in 2.3.0
PORTAL_META = "https://plugins.gradle.org/m2/software/morphe/patches/software.morphe.patches.gradle.plugin/maven-metadata.xml"
REGISTRY_META = "https://maven.pkg.github.com/MorpheApp/registry/app/morphe/patches/app.morphe.patches.gradle.plugin/maven-metadata.xml"
STABLE_TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")


def _get(url, raw=False):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
                                               "User-Agent": "stremio-patches-morphe-versions"})
    token = os.getenv("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read().decode()
    return body if raw else json.loads(body)


def _one(regex, text, what):
    m = regex.search(text)
    if not m:
        sys.exit(f"cannot find the {what} version")
    return m.group(2)


def read(toml_text, settings_text):
    return {"patcher": _one(PATCHER_RE, toml_text, "morphe-patcher"),
            "smali": _one(SMALI_RE, toml_text, "smali"),
            "plugin": _one(PLUGIN_RE, settings_text, "app.morphe.patches plugin")}


def _vtuple_ok(v):
    return re.fullmatch(r"\d+\.\d+\.\d+", v) is not None


def _vtuple(v):
    return tuple(int(x) for x in v.split("."))


def plugin_id(version):
    return "software.morphe.patches" if _vtuple(version) >= NEW_PLUGIN_ID_FROM else "app.morphe.patches"


def _maven_versions(url, auth=False):
    """The versions a maven-metadata.xml lists; empty when it cannot be read."""
    req = urllib.request.Request(url, headers={"User-Agent": "stremio-patches-morphe-versions"})
    token = os.getenv("GITHUB_TOKEN")
    if auth and token:
        user = os.getenv("GITHUB_ACTOR") or "x"
        req.add_header("Authorization", "Basic " + base64.b64encode(f"{user}:{token}".encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return set(re.findall(r"<version>([^<]+)</version>", resp.read().decode()))
    except Exception as e:  # noqa: BLE001 - an unreadable list counts as nothing published there
        print(f"(could not read {url}: {e})", file=sys.stderr)
        return set()


def newest_stable(tags, published=None):
    """The newest vX.Y.Z tag; with published, only one whose version is in it."""
    best = None
    for t in tags:
        m = STABLE_TAG.match(t)
        if not m or (published is not None and t.lstrip("v") not in published):
            continue
        if best is None or tuple(map(int, m.groups())) > best[0]:
            best = (tuple(map(int, m.groups())), t)
    if best is None:
        sys.exit("morphe-patches-gradle-plugin has no stable tag" + (" that is published" if published is not None else ""))
    return best[1].lstrip("v")


def newest():
    cli_tag = _get(f"{API}/morphe-desktop/releases/latest")["tag_name"]
    patcher = _one(PATCHER_RE, _get(f"{API}/morphe-desktop/contents/{TOML}?ref={cli_tag}", raw=True),
                   f"morphe-patcher (morphe-desktop {cli_tag})")
    smali = _one(SMALI_RE, _get(f"{API}/morphe-patcher/contents/{TOML}?ref=v{patcher}", raw=True),
                 f"smali (morphe-patcher v{patcher})")
    published = ({v for v in _maven_versions(PORTAL_META) if _vtuple_ok(v) and _vtuple(v) >= NEW_PLUGIN_ID_FROM}
                 | {v for v in _maven_versions(REGISTRY_META, auth=True) if _vtuple_ok(v) and _vtuple(v) < NEW_PLUGIN_ID_FROM})
    plugin = newest_stable((t["name"] for t in _get(f"{API}/morphe-patches-gradle-plugin/tags?per_page=100")), published)
    return {"patcher": patcher, "smali": smali, "plugin": plugin, "cli": cli_tag.lstrip("v")}


def write(target, root=ROOT):
    path = root / TOML
    text = path.read_text()
    for regex, key in ((PATCHER_RE, "patcher"), (SMALI_RE, "smali")):
        text = regex.sub(lambda m, v=target[key]: m.group(1) + v + m.group(3), text, count=1)
    path.write_text(text)
    path = root / SETTINGS
    v = target["plugin"]
    path.write_text(PLUGIN_RE.sub(lambda m: f'id("{plugin_id(v)}") version "{v}"', path.read_text(), count=1))


def released(root=ROOT):
    """-> (tag, versions) of the newest v* tag, or (None, None) when there is no release yet."""
    run = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True)  # noqa: E731
    tag = run("describe", "--tags", "--abbrev=0", "--match", "v*").stdout.strip()
    if not tag:
        return None, None
    return tag, read(run("show", f"{tag}:{TOML}").stdout, run("show", f"{tag}:{SETTINGS}").stdout)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--github-output")
    args = ap.parse_args(argv)
    tree = read((ROOT / TOML).read_text(), (ROOT / SETTINGS).read_text())
    tag, rel = released()
    target = newest()
    keys = ("patcher", "smali", "plugin")
    changed = rel is None or any(rel[k] != target[k] for k in keys)
    show = lambda v: f"patcher {v['patcher']}, smali {v['smali']}, plugin {v['plugin']}" if v else "none"  # noqa: E731
    print(f"last release {tag or '-'}: {show(rel)}")
    print(f"working tree: {show(tree)}")
    print(f"newest (morphe-desktop {target['cli']}): {show(target)}")
    print("a new release is due" if changed else "the last release is on the newest versions")
    if args.apply and any(tree[k] != target[k] for k in keys):
        write(target)
        print("wrote the newest versions into the build files")
    if args.github_output:
        with open(args.github_output, "a") as out:
            out.write(f"changed={'true' if changed else 'false'}\nreleased={show(rel)}\n"
                      f"target={show(target)}\npatcher={target['patcher']}\ncli={target['cli']}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

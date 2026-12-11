#!/usr/bin/env python3
"""Offline, fail-closed checks for the public profile's motion artifacts.

This verifies a bounded local artifact contract; it does not run CI, Gitleaks,
verify signatures, certify accessibility or approve promotion.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath

MANIFEST = "docs/evidence/profile-motion-20261211-sha256.json"
STEM = "assets/diagrams/castuo-governed-orchestration"
REQUIRED = frozenset({
    "README.md", "README.es.md", "docs/VECTOR-MOTION.md",
    "docs/VECTOR-MOTION.es.md", "scripts/render_profile_motion.py",
    "scripts/verify_profile_motion.py",
    *(STEM + lang + ext for lang in ("", ".es")
      for ext in (".motion-hd.gif", ".motion-still.png")),
})
HEX = re.compile(r"[0-9a-f]{64}")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def unique_json(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def regular(root: Path, name: str) -> Path:
    rel = PurePosixPath(name)
    require(bool(name) and not rel.is_absolute() and rel.as_posix() == name
            and ".." not in rel.parts and "\\" not in name, "unsafe relative path")
    p = root
    for part in rel.parts:
        p = p / part
        require(not p.is_symlink(), "symlink not accepted: " + name)
    require(p.is_file(), "missing regular file: " + name)
    return p


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest(root: Path, required=REQUIRED) -> str:
    m = json.loads(regular(root, MANIFEST).read_text(encoding="utf-8"),
                   object_pairs_hook=unique_json)
    require(isinstance(m, dict) and m.get("scope") == "profile-motion-only"
            and m.get("self_excluded") is True, "invalid manifest scope")
    entries = m.get("files")
    require(isinstance(entries, list) and type(m.get("file_count")) is int
            and m["file_count"] == len(entries), "invalid manifest count")
    names = []
    rows = []
    for entry in entries:
        require(isinstance(entry, dict) and set(entry) == {"path", "sha256"},
                "invalid manifest entry")
        name, sha = entry["path"], entry["sha256"]
        require(isinstance(name, str) and isinstance(sha, str)
                and HEX.fullmatch(sha) is not None, "invalid path or SHA-256")
        require(name in required and name not in names and name != MANIFEST,
                "unexpected or duplicate manifest path: " + name)
        require(digest(regular(root, name)) == sha, "SHA-256 mismatch: " + name)
        names.append(name)
        rows.append(name + "\0" + sha + "\n")
    require(set(names) == set(required) and names == sorted(names),
            "missing or unsorted manifest entries")
    aggregate = hashlib.sha256("".join(rows).encode()).hexdigest()
    require(m.get("aggregate_sha256") == aggregate, "aggregate mismatch")
    return aggregate


class MotionMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pictures = []
        self.current = None
        self.link = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.link = attrs.get("href")
        elif tag == "picture":
            require(self.current is None, "nested picture")
            self.current = {"link": self.link, "images": [], "sources": []}
        elif tag in ("img", "source") and self.current is not None:
            self.current["images" if tag == "img" else "sources"].append(attrs)

    def handle_endtag(self, tag):
        if tag == "picture" and self.current is not None:
            self.pictures.append(self.current)
            self.current = None
        elif tag == "a":
            self.link = None


def verify_readme(text: str, stem: str) -> None:
    parser = MotionMarkup()
    parser.feed(text)
    still, gif = stem + ".motion-still.png", stem + ".motion-hd.gif"
    candidates = [p for p in parser.pictures
                  if any(x.get("src") == gif for x in p["images"])]
    require(parser.current is None and len(candidates) == 1,
            "missing unique animation picture")
    picture = candidates[0]
    images = picture["images"]
    require(len(images) == 1 and images[0].get("src") == gif
            and bool(images[0].get("alt", "").strip()),
            "missing unique animated image or alt text")
    require(picture["link"] == still, "picture must link to static alternative")
    require(any(x.get("media") == "(prefers-reduced-motion: reduce)"
                and x.get("srcset") == still for x in picture["sources"]),
            "missing reduced-motion source")
    require(f"]({still})" in text and f"]({gif})" in text,
            "missing explicit static or animation link")
    require(text.index(f"]({still})") < text.index("<picture>"),
            "static alternative must precede the picture")
    require("castuo-governed-orchestration.es.preview.gif" not in text,
            "obsolete preview linked from README")


def verify_media(root: Path, stem: str) -> None:
    from PIL import Image
    with Image.open(regular(root, stem + ".motion-still.png")) as im:
        require(im.format == "PNG" and im.size == (1280, 800)
                and getattr(im, "n_frames", 1) == 1, "invalid static PNG")
        im.load()
    with Image.open(regular(root, stem + ".motion-hd.gif")) as im:
        require(im.format == "GIF" and im.size == (1280, 800)
                and im.n_frames == 100 and im.info.get("loop") == 0,
                "invalid GIF dimensions, frame count or loop")
        frames = set()
        for index in range(im.n_frames):
            im.seek(index)
            require(im.info.get("duration") == 100, "unexpected frame duration")
            frames.add(hashlib.sha256(im.convert("RGB").tobytes()).digest())
        require(len(frames) == 100, "duplicate rendered GIF frames")


def self_test() -> int:
    import copy
    count = 0

    def rejects(action):
        nonlocal count
        try:
            action()
        except (ValueError, OSError, KeyError, TypeError):
            count += 1
        else:
            raise RuntimeError("negative test unexpectedly accepted")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "a.txt").write_bytes(b"synthetic")
        sha = digest(root / "a.txt")
        mpath = root / MANIFEST
        mpath.parent.mkdir(parents=True)
        valid = {
            "scope": "profile-motion-only", "self_excluded": True, "file_count": 1,
            "files": [{"path": "a.txt", "sha256": sha}],
            "aggregate_sha256": hashlib.sha256(("a.txt\0" + sha + "\n").encode()).hexdigest(),
        }

        def check(m):
            mpath.write_text(json.dumps(m), encoding="utf-8")
            return verify_manifest(root, {"a.txt"})

        require(check(valid) == valid["aggregate_sha256"], "valid fixture rejected")
        count += 1
        for key, val in [("file_count", 0), ("self_excluded", False),
                         ("scope", "other"), ("aggregate_sha256", "0"*64)]:
            obj = copy.deepcopy(valid); obj[key] = val
            rejects(lambda: check(obj))
        for val in ("../a.txt", "/a.txt", MANIFEST, "missing.txt"):
            obj = copy.deepcopy(valid); obj["files"][0]["path"] = val
            rejects(lambda: check(obj))
        obj = copy.deepcopy(valid); obj["files"] *= 2; obj["file_count"] = 2
        rejects(lambda: check(obj))
        obj = copy.deepcopy(valid); obj["files"][0]["sha256"] = "0"*64
        rejects(lambda: check(obj))
        (root / "a.txt").write_bytes(b"changed")
        rejects(lambda: check(valid))
        (root / "a.txt").unlink()
        rejects(lambda: check(valid))
        (root / "target").write_bytes(b"synthetic")
        (root / "a.txt").symlink_to(root / "target")
        rejects(lambda: check(valid))

    stem = STEM
    still, gif = stem + ".motion-still.png", stem + ".motion-hd.gif"
    markup = (f"[static]({still}) [motion]({gif})\n"
              f'<a href="{still}"><picture><source media="(prefers-reduced-motion: reduce)" srcset="{still}">'
              f'<img src="{gif}" alt="Synthetic diagram"></picture></a>')
    verify_readme(markup, stem); count += 1
    rejects(lambda: verify_readme(markup.replace(' alt="Synthetic diagram"', ''), stem))
    rejects(lambda: verify_readme(markup.replace("prefers-reduced-motion: reduce", "print"), stem))
    rejects(lambda: verify_readme(markup.replace(f"[static]({still})", ""), stem))
    rejects(lambda: verify_readme(markup.replace(f'href="{still}"', f'href="{gif}"'), stem))
    rejects(lambda: verify_readme(markup.replace("</picture>", ""), stem))
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        png = root / (stem + ".motion-still.png")
        gif_path = root / (stem + ".motion-hd.gif")
        png.parent.mkdir(parents=True)
        Image.new("RGB", (2, 2)).save(png)
        rejects(lambda: verify_media(root, stem))
        Image.new("RGB", (1280, 800)).save(png)
        Image.new("RGB", (1280, 800)).save(gif_path, format="GIF", duration=100, loop=0)
        rejects(lambda: verify_media(root, stem))
        gif_path.write_bytes(b"not an image")
        rejects(lambda: verify_media(root, stem))
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(f"PASS: {self_test()} synthetic contract tests")
            return 0
        root = args.root.resolve()
        aggregate = verify_manifest(root)
        for lang in ("", ".es"):
            stem = STEM + lang
            verify_readme(regular(root, f"README{lang}.md").read_text(encoding="utf-8"), stem)
            verify_media(root, stem)
        print(f"PASS: {len(REQUIRED)} manifest files; EN/ES README and media; aggregate {aggregate}")
        return 0
    except (ValueError, OSError, KeyError, TypeError, ImportError, EOFError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

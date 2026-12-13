#!/usr/bin/env python3
"""Check every built page in dist/. Must report 0 problems before shipping.

    npm run build && python3 tools/check.py      # or: npm run check
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = "https://renovostudio.co"

BANNED = [r"in today'?s digital", r"\bseamless", r"\belevat", r"\brobust\b", r"\bcomprehensive\b", r"\bjourney\b", r"\bdominat",
          r"\bholistic\b", r"data-driven", r"\bleading\b", r"#1\b", r"guaranteed rank", r"\bunlock", r"\bleverag", r"\bempower",
          r"cutting-edge", r"world-class", r"game-changer", r"\bdelve", r"\blandscape\b", r"reach out", r"one-man", r"one person",
          r"\bsolo\b", r"do it all myself", r"deal with me directly", r"account manager", r"on this page you", r"slots? left",
          r"no contract", r"not just .{1,40} but", r"\bbest\b", r"\bnestled\b", r"\btestament\b", r"\bvibrant\b"]
HIDDEN = re.compile("[​‌‍⁠﻿­    　]")
OLD_URLS = ["index.html", "services.html", "work.html", "blog.html", "contact.html"]


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h, self.imgs, self.links, self.ld, self.text, self.meta = [], [], [], [], [], {}
        self._skip = 0
        self._ld = False
        self.title = ""
        self._t = False
        self.main_text = []
        self._main = 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if re.fullmatch(r"h[1-6]", tag):
            self.h.append(int(tag[1]))
        if tag == "img":
            self.imgs.append(a)
        if tag == "a":
            self.links.append(a)
        if tag == "meta":
            self.meta[a.get("name") or a.get("property")] = a.get("content")
        if tag == "link" and a.get("rel") == "canonical":
            self.meta["canonical"] = a.get("href")
        if tag in ("style", "script"):
            self._skip += 1
            self._ld = a.get("type") == "application/ld+json"
        if tag == "title":
            self._t = True
        if tag == "main":
            self._main = 1

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self._skip -= 1
            self._ld = False
        if tag == "title":
            self._t = False
        if tag == "main":
            self._main = 0

    def handle_data(self, d):
        if self._ld:
            self.ld.append(d)
        if self._t:
            self.title += d
        if not self._skip:
            self.text.append(d)
            if self._main:
                self.main_text.append(d)


def resolve(href: str) -> bool:
    path = href.split("#")[0].split("?")[0]
    if path in ("", "/"):
        return (DIST / "index.html").exists()
    p = DIST / path.lstrip("/")
    return p.exists() or p.with_suffix(".html").exists() or Path(str(p) + ".html").exists()


def keywords() -> dict[str, str]:
    f = ROOT / "content-guide/used-keywords.md"
    out = {}
    for line in f.read_text().splitlines():
        m = re.match(r"\| (.+?) \| (/.*?) \|", line)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def main() -> int:
    problems: list[str] = []
    warns: list[str] = []
    kws = keywords()
    if not (DIST / "index.html").exists():
        print("no dist/: run npm run build first")
        return 1
    files = sorted(DIST.rglob("*.html"))
    titles, descs = {}, {}
    counts = []
    for f in files:
        rel = f.relative_to(DIST).as_posix()
        path = "/" if rel == "index.html" else "/" + rel[:-5]
        src = f.read_text()
        p = P()
        p.feed(src)
        err = lambda m: problems.append(f"{rel}: {m}")
        noindex = 'name="robots" content="noindex"' in src
        if p.h.count(1) != 1:
            err(f"{p.h.count(1)} H1s")
        for a, b in zip(p.h, p.h[1:]):
            if b > a + 1:
                err(f"heading skips h{a}→h{b}")
                break
        t = html.unescape(p.title)
        if not (20 <= len(t) <= 65):
            err(f"title {len(t)} chars: {t}")
        d = p.meta.get("description") or ""
        if not (110 <= len(d) <= 165):
            err(f"description {len(d)} chars")
        if t in titles:
            err(f"duplicate title with {titles[t]}")
        titles[t] = rel
        if d in descs:
            err(f"duplicate description with {descs[d]}")
        descs[d] = rel
        canon = SITE + ("" if path == "/" else path)
        if p.meta.get("canonical") != canon and rel != "404.html":
            err(f"canonical {p.meta.get('canonical')} != {canon}")
        og = p.meta.get("og:image", "")
        if not og.startswith(SITE) or not (DIST / og[len(SITE) + 1:]).exists():
            err(f"og:image missing: {og}")
        for block in p.ld:
            try:
                json.loads(block)
            except Exception as e:  # noqa: BLE001
                err(f"JSON-LD does not parse: {e}")
        for im in p.imgs:
            if "alt" not in im:
                err(f"img without alt: {im.get('src')}")
            if not im.get("width") or not im.get("height"):
                err(f"img without width/height: {im.get('src')}")
            s = im.get("src", "")
            if s.startswith("/") and not (DIST / s.lstrip("/")).exists():
                err(f"missing image {s}")
        for a in p.links:
            h = a.get("href", "")
            if h.startswith("/") and not resolve(h):
                err(f"broken link {h}")
            if a.get("target") == "_blank" and "noopener" not in (a.get("rel") or ""):
                err(f"target=_blank without noopener: {h}")
        text = html.unescape(" ".join(p.text))
        body = html.unescape(" ".join(p.main_text))
        if HIDDEN.search(src):
            err("hidden/odd space characters")
        if "—" in body:
            err("em dash in copy")
        if "!" in re.sub(r"<!--.*?-->", "", body):
            err("exclamation mark in copy")
        for pat in BANNED:
            m = re.search(pat, body, re.I)
            if m:
                err(f"banned phrase “{m.group(0)}”")
        kw = kws.get(path)
        if kw and not noindex:
            first = " ".join(body.split()[:140]).lower()
            if kw.split()[0] not in first:
                err(f"keyword '{kw}' not near the top")
        words = len(body.split())
        counts.append((words, rel))
        landing = (ROOT / "src/content/landing" / (rel[:-5] + ".yaml")).exists()
        if landing and not (1800 <= words <= 2600):
            warns.append(f"{rel}: {words} words (landing pages aim for 1,800–2,500)")

    for u in OLD_URLS:
        if not (DIST / u).exists() and u.replace(".html", "") not in json.dumps(json.loads((ROOT / "vercel.json").read_text())):
            problems.append(f"old URL /{u} has no page and no redirect")
    old_cs = subprocess.run(["git", "ls-tree", "--name-only", "HEAD~0", "case-studies/"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    vj = (ROOT / "vercel.json").read_text()
    if old_cs and "/case-studies/:slug" not in vj:
        problems.append("case-study URLs have no redirect")

    for f in ["robots.txt", "sitemap.xml", "llms.txt", "feed.xml"]:
        if not (DIST / f).exists():
            problems.append(f"missing {f}")

    print("\n".join(f"{w:>5}  {r}" for w, r in sorted(counts, key=lambda x: x[1])))
    for w in warns:
        print("warn:", w)
    for pr in problems:
        print("✘", pr)
    print(f"\n{len(problems)} problem(s), {len(warns)} warning(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

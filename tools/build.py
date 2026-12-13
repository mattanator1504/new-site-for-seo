#!/usr/bin/env python3
"""Build renovostudio.co: every page is generated from the content/ modules.

    python3 tools/build.py          # writes the HTML, sitemap, robots, llms.txt, OG images
    python3 tools/check.py          # SEO + copy checks, must report 0 problems

Facts live in content/offer.py. Anything still unconfirmed is a None there and the
build prints it under "GO-LIVE BLOCKERS" instead of guessing.
"""
from __future__ import annotations

import html
import importlib
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from content import offer as O  # noqa: E402

TODAY = date.today().isoformat()
SITE = O.SITE_URL


# --------------------------------------------------------------------------- markup

def esc(s: str) -> str:
    return html.escape(s, quote=True)


def inline(s: str) -> str:
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

    def link(m):
        text, url = m.group(1), html.unescape(m.group(2))
        ext = url.startswith("http") and not url.startswith(SITE)
        attrs = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{esc(url)}"{attrs}>{text}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)


def md(text: str) -> str:
    """Tiny markup: paragraphs, ### h3, - lists, 1. lists, | tables |."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l.rstrip() for l in block.strip().splitlines()]
        if not lines:
            continue
        first = lines[0]
        if first.startswith("## "):
            out.append(f"<h2>{inline(first[3:])}</h2>")
            if len(lines) > 1:
                out.append(md("\n".join(lines[1:])))
        elif first.startswith("### "):
            out.append(f"<h3>{inline(first[4:])}</h3>")
            if len(lines) > 1:
                out.append(md("\n".join(lines[1:])))
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in lines):
            out.append("<ol>" + "".join(f"<li>{inline(l.split('. ', 1)[1])}</li>" for l in lines) + "</ol>")
        elif first.startswith("|"):
            rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines if not re.match(r"^\|[\s:|-]+\|$", l)]
            head, body = rows[0], rows[1:]
            t = '<div class="table-wrap"><table><thead><tr>' + "".join(f"<th scope=\"col\">{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in body:
                t += "<tr>" + "".join((f'<th scope="row">{inline(c)}</th>' if i == 0 else f"<td>{inline(c)}</td>") for i, c in enumerate(r)) + "</tr>"
            out.append(t + "</tbody></table></div>")
        else:
            out.append("<p>" + inline(" ".join(lines)) + "</p>")
    return "\n".join(out)


def plain(text: str) -> str:
    """Markup to plain text (for schema and word counts)."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    t = re.sub(r"^#{2,3} ", "", t.replace("**", ""), flags=re.M)
    t = re.sub(r"^\s*(- |\d+\. )", "", t, flags=re.M)
    t = re.sub(r"^\|[\s:|-]+\|$", "", t, flags=re.M).replace("|", " ")
    return re.sub(r"\s+", " ", t).strip()


# --------------------------------------------------------------------------- contact

def wa_link(text: str = "Hi Renovo Studio, I'd like to get a website started.") -> str | None:
    if not O.WHATSAPP:
        return None
    from urllib.parse import quote
    return f"https://wa.me/{O.WHATSAPP}?text={quote(text)}"


def cta_buttons(primary_label: str = O.CTA, wa_text: str | None = None, dark: bool = False) -> str:
    wa = wa_link(wa_text) if wa_text else wa_link()
    b2 = "btn-2 on-dark" if dark else "btn-2"
    if wa:
        first = f'<a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{ICON_WA}WhatsApp us</a>'
        second = f'<a class="{b2}" href="/contact">{esc(primary_label)}</a>'
    else:
        first = f'<a class="btn" href="/contact">{esc(primary_label)} {ICON_ARROW}</a>'
        second = f'<a class="{b2}" href="mailto:{O.EMAIL}">Email us</a>'
    return f'<div class="btns">{first}{second}</div>'


ICON_ARROW = '<svg class="ic" aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICON_EXT = '<svg class="ic" aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'
ICON_WA = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'


# --------------------------------------------------------------------------- shared blocks

def person_chip(note: str = "runs Renovo Studio, Cape Town") -> str:
    return (
        '<div class="person"><img src="/assets/img/site/matthew-rissik-sm.webp" width="56" height="75" '
        'alt="Matthew Rissik, founder of Renovo Studio" fetchpriority="high">'
        f'<p><strong>Matthew Rissik</strong><span>{esc(note)}</span></p></div>'
    )


PHONE_SVG = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
PAUSE_BTN = '''<button class="rv-pause" type="button" aria-pressed="false" onclick="var j=this.closest('[data-rv]'),p=j.classList.toggle('paused');this.setAttribute('aria-pressed',p);this.textContent=p?'Play':'Pause'">Pause</button>'''


def _rv_steps(steps: list[tuple[str, str]]) -> str:
    return '<ol class="rv-steps">' + "".join(f'<li style="--i:{i}"><b>{esc(a)}</b><span>{esc(c)}</span></li>' for i, (a, c) in enumerate(steps)) + "</ol>"


def compare_block(h2: str = "The usual way, and the Renovo way") -> str:
    rows = [("Time to launch", "Often weeks or months", "Usually 1–3 days"),
            ("Who writes the words", "Often you", "We do"),
            ("Price", "Can grow as the project goes", "Fixed before we start"),
            ("Hosting", "A separate monthly bill", "Free while your site is with us"),
            ("Who you deal with", "Different people at each stage", "One team, start to finish")]
    body = "".join(f'<tr><th scope="row">{esc(a)}</th><td class="old">{esc(b)}</td><td class="new">{esc(c)}</td></tr>' for a, b, c in rows)
    return (f'<section><div class="wrap narrow"><h2>{esc(h2)}</h2><div class="table-wrap"><table class="compare"><thead><tr><th scope="col"><span class="sr">What</span></th>'
            f'<th scope="col">The usual way</th><th scope="col">With Renovo</th></tr></thead><tbody>{body}</tbody></table></div></div></section>')


def at_a_glance(rows: list[tuple[str, str]], caption: str) -> str:
    body = "".join(f'<tr><th scope="row">{esc(a)}</th><td>{inline(b)}</td></tr>' for a, b in rows)
    return f'<div class="table-wrap glance"><table><caption>{esc(caption)}</caption><tbody>{body}</tbody></table></div>'


def _proj(slug: str) -> dict:
    return next(x for x in O.PROJECTS if x["slug"] == slug)


def _visit(w: dict, label: str = "Visit the site") -> str:
    if not w.get("url"):
        return ""
    return f'<a class="visit" href="{esc(w["url"])}" target="_blank" rel="noopener">{label} {ICON_EXT}<span class="sr"> ({esc(w["name"])}, opens in a new tab)</span></a>'


def search_sketch(query: str, title: str, url: str = "yourbusiness.co.za") -> str:
    """Hero animation, Renovo's own story: day 1 you message us, day 2 we build it,
    day 3 it's live, then the phone rings. Pure CSS, one 14s loop, pause button,
    still frame for reduced motion."""
    head = title.split(" · ")[0]
    extra = title.split(" · ")[1] if " · " in title else "Call today"
    phone_icon = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
    steps = [("Day 1", "You tell us what you do"), ("Day 2", "We build it and write the words"), ("Day 3", "Your new site goes live"), ("After that", "Customers find you and call")]
    steps_html = "".join(f'<li style="--i:{i}"><span class="jr-n">{i + 1}</span><span><b>{esc(a)}</b><small>{esc(c)}</small></span></li>' for i, (a, c) in enumerate(steps))
    site = (f'<div class="jr-addr">{esc(url)}</div><div class="jr-hero jr-b" style="--d:1"><b>{esc(head)}</b><span>{esc(extra)}</span></div>'
            f'<div class="jr-btns jr-b" style="--d:2"><span class="jr-call">{phone_icon}Call now</span><span class="jr-wa">WhatsApp</span></div>'
            f'<div class="jr-ghost jr-b" style="--d:3"><i></i><i></i></div><div class="jr-tiles jr-b" style="--d:4"><i></i><i></i><i></i></div>')
    return f'''<div class="journey" data-journey>
<div class="jr-stage" role="img" aria-label="Animation: on day 1 a business owner sends Renovo Studio a message, on day 2 the website is built, on day 3 it goes live, and then a customer calls.">
 <div class="jr-phone"><div class="jr-notch"></div><div class="jr-screen">
  <div class="jr-scene jr-chat" style="--i:0"><div class="jr-chat-head"><span class="jr-dot">R</span><span><b>Renovo Studio</b><small>Web design and SEO</small></span></div>
   <p class="jr-msg me">Hi. {esc(head)}. Can you build our website?</p>
   <p class="jr-msg">Yes. Send us a few photos and we’ll do the rest.</p>
   <p class="jr-msg me jr-late">Great, sending them now.</p></div>
  <div class="jr-scene jr-site jr-building" style="--i:1">{site}<span class="jr-badge build">Building…</span></div>
  <div class="jr-scene jr-site" style="--i:2">{site}<span class="jr-badge live">Live</span></div>
  <div class="jr-scene jr-calling" style="--i:3"><span class="jr-av">{phone_icon}</span><b>Incoming call</b><span>New customer</span></div>
 </div></div>
 <div class="jr-toast"><span class="jr-av sm">{phone_icon}</span><span><b>New enquiry</b><small>From your website</small></span></div>
</div>
<div class="jr-side"><ol class="jr-steps">{steps_html}</ol>
<button class="jr-pause" type="button" aria-pressed="false" onclick="var j=this.closest('[data-journey]'),p=j.classList.toggle('paused');this.setAttribute('aria-pressed',p);this.textContent=p?'Play':'Pause'">Pause</button></div>
</div>'''


def where_you_show(query: str = "geyser repairs bryanston", url: str = "yourbusiness.co.za", slug: str = "geyser-repairs-bryanston", head: str = "Geyser repairs in Bryanston") -> str:
    """Illustration: the places your business can show up on a Google results page."""
    return f'''<div class="serp" role="img" aria-label="Example Google results page for “{esc(query)}”, showing your business in the map results and in the normal results, linking to a page about that service.">
 <div class="jr-bar serp-bar"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="m15.5 15.5 5 5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span>{esc(query)}</span></div>
 <div class="serp-block"><span class="serp-label">Google Business Profile</span>
  <div class="serp-map"><i class="pin"></i><i class="pin you"></i><i class="pin"></i></div>
  <div class="serp-row"><b>Your Business</b><span class="stars">★★★★★</span><span class="chip">Call</span></div></div>
 <div class="serp-block"><span class="serp-label">A page for that search</span>
  <span class="jr-url">{esc(url)} › {esc(slug)}</span><span class="jr-title">{esc(head)}</span><div class="jr-ghost"><i></i><i></i></div></div>
 <div class="serp-block"><span class="serp-label">Your website</span>
  <div class="serp-site"><b>{esc(head)}</b><div class="jr-btns"><span class="jr-call">Call now</span><span class="jr-wa">WhatsApp</span></div></div></div>
</div>'''


def seo_hero_visual(query: str, title: str, url: str = "yourbusiness.co.za") -> str:
    """SEO pages get their own hero: the results page for one search, not the build story."""
    head = title.split(" · ")[0]
    slug = re.sub(r"[^a-z0-9]+", "-", head.lower()).strip("-")
    return f'<div class="seo-visual">{where_you_show(query, url, slug, head)}</div>'


def _domain(w: dict) -> str:
    return re.sub(r"^https?://(www\.)?", "", w.get("url") or "").rstrip("/") or w["name"]


def _frame(w: dict, eager: bool = False) -> str:
    """A browser frame holding the real site: its scrolling video, or its screenshot."""
    img = f"/assets/img/work/{w['slug']}-preview"
    if w.get("video"):
        media = (f'<video muted loop playsinline preload="none" poster="{img}.webp" data-src="/assets/video/{w["slug"]}.mp4" data-auto '
                 f'width="960" height="600" aria-label="{esc(w["name"])} website, scrolling down the home page"></video>')
    else:
        media = (f'<img src="{img}.webp" srcset="{img}-600.webp 600w, {img}.webp 960w" sizes="(min-width: 900px) 700px, 92vw" '
                 f'width="960" height="600" alt="{esc(w["name"])} website home page" loading="{"eager" if eager else "lazy"}" decoding="async">')
    return f'<div class="frame"><div class="frame-bar" aria-hidden="true"><i></i><i></i><i></i><span>{esc(_domain(w))}</span></div>{media}</div>'


def showcase(slugs: list[str] | None = None, limit: int = 3, heading_level: int = 3) -> str:
    """The work, shown big: the first site full width, the rest beside each other.
    Each frame plays the real site scrolling and links to it."""
    items = [_proj(x) for x in slugs] if slugs else [x for x in O.PROJECTS if x.get("video") and x.get("url")][:limit]
    h = f"h{heading_level}"
    out = []
    for i, w in enumerate(items):
        frame = _frame(w)
        if w.get("url"):
            frame = (f'<a class="show-link" href="{esc(w["url"])}" target="_blank" rel="noopener">{frame}'
                     f'<span class="sr">Visit the {esc(w["name"])} website (opens in a new tab)</span></a>')
        out.append(f'<article class="show{" big" if i == 0 else ""}">{frame}<div class="show-meta"><{h}>{esc(w["name"])}</{h}>'
                   f'<p>{esc(w["note"])}</p></div></article>')
    return f'<div class="shows n{len(items) - 1}">' + "".join(out) + "</div>"


def featured_work(limit: int | None = None, heading_level: int = 3) -> str:
    return showcase(limit=limit or 3, heading_level=heading_level)


def work_tiles(slugs: list[str] | None = None, heading_level: int = 3, exclude: int = 0) -> str:
    """Every project. A site we have footage of shows the site itself (and plays on
    hover, or in view on touch screens); the rest show their logo."""
    items = [_proj(x) for x in slugs] if slugs else O.PROJECTS
    if exclude:  # leave out the ones already shown big in the showcase above
        shown = [x["slug"] for x in O.PROJECTS if x.get("video") and x.get("url")][:exclude]
        items = [x for x in items if x["slug"] not in shown]
    h = f"h{heading_level}"
    out = []
    for w in items:
        if w.get("video"):
            img = f"/assets/img/work/{w['slug']}-preview"
            pic = (f'<img src="{img}-600.webp" srcset="{img}-600.webp 600w, {img}.webp 960w" sizes="(min-width: 900px) 360px, 92vw" '
                   f'width="960" height="600" alt="{esc(w["name"])} website home page" loading="lazy" decoding="async">'
                   f'<video muted loop playsinline preload="none" data-src="/assets/video/{w["slug"]}.mp4" data-hover aria-hidden="true" tabindex="-1"></video>')
        else:
            img = f"/assets/img/work/{w['slug']}-card"
            pic = (f'<img src="{img}.webp" srcset="{img}-480.webp 480w, {img}.webp 800w" sizes="(min-width: 900px) 360px, 92vw" '
                   f'width="800" height="600" alt="{esc(w["name"])} logo" loading="lazy" decoding="async">')
        out.append(f'<li class="tile"><div class="tile-media">{pic}</div>'
                   f'<{h}>{esc(w["name"])}</{h}><p>{esc(w.get("kind", "Website"))} · {esc(w["sector"])}</p>{_visit(w)}</li>')
    return '<ul class="tiles">' + "".join(out) + "</ul>"


def gsc_panel() -> str:
    """Silver Solutions' numbers as Search Console shows them: its three totals in
    Google's own colours. No chart line, because we only hold the totals."""
    s = O.SILVER
    tone = {"Clicks from Google": "clicks", "Times shown on Google": "impr", "Average position": "pos"}
    tiles = "".join(f'<div class="gsc-m {tone.get(k, "")}"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in s["stats"])
    return (f'<figure class="gsc"><div class="gsc-top"><b>Performance on Search results</b><span>{esc(s["name"])} · 16 months from December 2024</span></div>'
            f'<dl class="gsc-row">{tiles}</dl><figcaption>{esc(s["limit"])}</figcaption></figure>')


VIDEO_JS = ("(function(){var rm=matchMedia('(prefers-reduced-motion: reduce)').matches,hov=matchMedia('(hover: hover)').matches;"
            "function play(v){if(rm)return;if(!v.getAttribute('src'))v.src=v.dataset.src;var p=v.play();if(p&&p.catch)p.catch(function(){})}"
            "var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)play(e.target);else e.target.pause()})},{threshold:.5});"
            "document.querySelectorAll('video[data-src]').forEach(function(v){v.addEventListener('playing',function(){v.parentNode.classList.add('on')});"
            "if(v.hasAttribute('data-hover')&&hov){var t=v.closest('.tile');t.addEventListener('mouseenter',function(){play(v)});"
            "t.addEventListener('mouseleave',function(){v.pause();v.parentNode.classList.remove('on')})}else io.observe(v)})})();")


def proof_block(h2: str = "Websites we’ve built, and how one did on Google", intro: str | None = None, work: bool = True) -> str:
    s = O.SILVER
    intro = intro or "Silver Solutions, a logistics company, came to us for a website redesign with SEO built in. This is what Google Search Console showed over the next 16 months."
    show = showcase() if work else ""
    return f'''<section id="proof"><div class="wrap">
<h2>{esc(h2)}</h2>{show}
<div class="result"><div><h3>{esc(s["name"])}</h3><p>{inline(intro)}</p></div>{gsc_panel()}</div>
</div></section>'''


def prices_block(h2: str = "Website prices", note: str | None = None) -> str:
    cards = "".join(
        f'<li class="price{" featured" if p.get("featured") else ""}"><h3>{esc(p["name"])}</h3><p class="amount">{esc(p["price"])}</p>'
        f'<p>{esc(p["what"])}</p><p class="small">{esc(p["time"])}</p></li>'
        for p in O.PACKAGES
    )
    note = note or O.TERMS
    return f'''<section id="prices"><div class="wrap">
<h2>{esc(h2)}</h2><ul class="prices">{cards}</ul><p class="terms">{inline(note)}</p>{cta_buttons()}
</div></section>'''


def steps_block(h2: str | None = None, steps=None) -> str:
    """The process as a planner: tear-off calendar tiles (Day 1, 2, 3 for a website;
    week and month for SEO)."""
    seo = steps is O.SEO_STEPS
    steps = steps or O.STEPS
    tiles = O.SEO_STEP_TILES if seo else O.STEP_TILES
    h2 = h2 or ("How a month of SEO goes" if seo else "How your week goes")
    items = "".join(f'<li><span class="pl-tile" aria-hidden="true"><small>{esc(t[0])}</small><b{' class="word"' if len(t[1]) > 2 else ""}>{esc(t[1])}</b></span>'
                    f'<div><h3><span class="sr">{esc(t[0])} {esc(t[1])}: </span>{esc(a)}</h3><p>{inline(c)}</p></div></li>'
                    for t, (a, c) in zip(tiles, steps))
    after = "" if seo else f'<p class="pl-after">{inline(O.STEP_AFTER)}</p>'
    return f'<section class="planner-sec"><div class="wrap"><h2>{esc(h2)}</h2><ol class="planner">{items}</ol>{after}</div></section>'


def note_block() -> str:
    """A short note on why Renovo exists, signed by the founder."""
    return '''<section class="note"><div class="wrap"><div class="letter">
<h2>Why we started Renovo</h2>
<p>When someone needs a plumber, a builder or a dentist, they look you up, see what you do and decide whether to get in touch. Our job is to make that part easy.</p>
<p>You deal with the same team from the first message until the site is live, and we bring in specialists when a project needs them. You’ll know the price before anything starts and see the site before it goes live.</p>
<p>We’ve built sites for builders, roofers, a dental practice and a logistics company, in South Africa and the US. Have a look at <a href="/work">the work</a>, or <a href="/about">read more about us</a>.</p>
<p class="sign"><img src="/assets/img/site/matthew-rissik.webp" width="56" height="56" alt="" loading="lazy" decoding="async"><span><b>Matthew Rissik</b><small>Founder, Renovo Studio</small></span></p>
</div></div></section>'''


def panels_block(h2: str = "What we can help with") -> str:
    return f'''<section><div class="wrap"><h2>{esc(h2)}</h2><div class="panels">
<a class="panel dark" href="/websites"><h3>Websites</h3><b>A site that says what you do and makes it easy to get in touch</b><span>Live in 1–3 days. We write the words, and hosting is free while your site is with us.</span><span class="panel-go">Small business websites {ICON_ARROW}</span></a>
<a class="panel" href="/seo"><h3>SEO</h3><b>More people finding you on Google, month by month</b><span>New pages for each service and area, fixes to the site and your Google Business Profile, and a report every month.</span><span class="panel-go">SEO for small businesses {ICON_ARROW}</span></a>
</div></div></section>'''


def faq_block(faqs: list[tuple[str, str]], h2: str) -> str:
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{md(a)}</div></details>" for q, a in faqs)
    return f'<section id="faq"><div class="wrap narrow"><h2>{esc(h2)}</h2><div class="faq">{items}</div></div></section>'


def cta_band(h2: str, text: str, label: str = O.CTA) -> str:
    """Close every page with a two-field enquiry, not just a button."""
    wa = wa_link()
    alt = (f'<a href="{wa}">WhatsApp us</a> or email ' if wa else "Or email ") + f'<a href="mailto:{O.EMAIL}">{O.EMAIL}</a>.'
    return f'''<section class="closer" id="enquire"><div class="wrap closer-grid">
<div><h2>{esc(h2)}</h2><p>{inline(text)}</p><p class="small">{alt}</p></div>
<form class="quick" data-quick action="mailto:{O.EMAIL}" method="post" enctype="text/plain">
<label>What you do and where<input name="about" required placeholder="e.g. Electrician in Durbanville"></label>
<label>Your phone or email<input name="reply" required autocomplete="email"></label>
<button class="btn" type="submit">{esc(label)} {ICON_ARROW}</button>
<p class="small">This opens your email app with your message filled in. Nothing is stored on this website.</p>
</form></div></section>'''


QUICK_JS = ("document.querySelectorAll('form[data-quick]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();"
            "var a=f.elements.about.value,r=f.elements.reply.value;"
            f"location.href='mailto:{O.EMAIL}?subject='+encodeURIComponent('Enquiry: '+a)+'&body='+encodeURIComponent('What we do and where: '+a+'\\nReply to: '+r)}})}});")


def related_block(slugs: list[str], h2: str = "Other pages you might want") -> str:
    links = "".join(f'<li><a href="/{s}">{esc(LANDING_NAMES.get(s, s))}</a></li>' for s in slugs if s in LANDING_NAMES)
    return f'<section><div class="wrap"><h2 class="h3">{esc(h2)}</h2><ul class="chips">{links}</ul></div></section>' if links else ""


def section(h2: str, body: str, band: bool = False, id_: str | None = None, narrow: bool = True) -> str:
    cls = ' class="band"' if band else ""
    idattr = f' id="{id_}"' if id_ else ""
    return f'<section{cls}{idattr}><div class="wrap{" narrow" if narrow else ""}"><h2>{esc(h2)}</h2>{md(body)}</div></section>'


# --------------------------------------------------------------------------- layout

NAV = [("/websites", "Websites"), ("/seo", "SEO"), ("/work", "Work"), ("/about", "About"), ("/blog", "Blog")]
LANDING_NAMES: dict[str, str] = {}
CSS = (ROOT / "assets/css/site.css").read_text()


def header(active: str) -> str:
    links = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV
    )
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap head-row">
<a class="logo" href="/" aria-label="Renovo Studio home"><img src="/assets/img/renovo-logo.webp" width="131" height="40" alt="Renovo Studio"></a>
<nav aria-label="Main"><details class="menu"><summary>Menu</summary><ul>{links}</ul></details><ul class="nav-wide">{links}</ul></nav>
<a class="btn btn-sm" href="/contact">{esc(O.CTA)}</a>
</div></header>'''


def footer(updated: str = TODAY) -> str:
    web = "".join(f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in O.FOOTER_WEB)
    seo = "".join(f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in O.FOOTER_SEO)
    wa = wa_link()
    wa_li = f'<li><a href="{esc(wa)}" target="_blank" rel="noopener">WhatsApp</a></li>' if wa else ""
    return f'''<footer class="site-foot"><div class="wrap foot-grid">
<div><img src="/assets/img/renovo-logo.webp" width="131" height="40" alt="Renovo Studio" loading="lazy">
<p>A web design and SEO agency in Cape Town for small businesses in South Africa and abroad. Founded by Matthew Rissik.</p>
<ul class="plain"><li><a href="mailto:{O.EMAIL}">{O.EMAIL}</a></li>{wa_li}</ul></div>
<div><p class="foot-h">Websites</p><ul class="plain">{web}</ul></div>
<div><p class="foot-h">SEO</p><ul class="plain">{seo}</ul></div>
<div><p class="foot-h">Renovo Studio</p><ul class="plain"><li><a href="/work">Work</a></li><li><a href="/about">About us</a></li><li><a href="/blog">Blog</a></li><li><a href="/contact">Get started</a></li><li><a href="/privacy">Privacy</a></li></ul></div>
</div><div class="wrap foot-base"><p>© {date.today().year} Renovo Studio · Written by Matthew Rissik · Page updated <time datetime="{updated}">{fmt_date(updated)}</time></p></div></footer>'''



def url_for(path: str) -> str:
    return SITE + ("" if path == "/" else path)


def schema_graph(page: dict) -> list[dict]:
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "Renovo Studio", "url": SITE + "/",
           "logo": SITE + "/assets/img/renovo-logo.png", "email": O.EMAIL,
           "description": O.ORG_DESCRIPTION, "founder": {"@id": SITE + "/#matthew"},
           "knowsAbout": ["Website design", "Search engine optimisation", "Local SEO", "Google Business Profile"]}
    if O.ORG_SAME_AS:
        org["sameAs"] = O.ORG_SAME_AS
    if O.WHATSAPP:
        org["contactPoint"] = {"@type": "ContactPoint", "contactType": "sales", "telephone": "+" + O.WHATSAPP, "email": O.EMAIL, "availableLanguage": "en"}
    person = {"@type": "Person", "@id": SITE + "/#matthew", "name": "Matthew Rissik", "jobTitle": "Founder",
              "url": SITE + "/about", "image": SITE + "/assets/img/site/matthew-rissik.webp",
              "worksFor": {"@id": SITE + "/#org"}, "homeLocation": {"@type": "Place", "name": "Cape Town, South Africa"},
              "sameAs": O.PERSON_SAME_AS}
    website = {"@type": "WebSite", "@id": SITE + "/#website", "name": "Renovo Studio", "url": SITE + "/",
               "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-ZA"}
    url = url_for(page["path"])
    webpage = {"@type": page.get("page_type", "WebPage"), "@id": url + "#page", "url": url, "name": page["title"],
               "description": page["description"], "isPartOf": {"@id": SITE + "/#website"}, "inLanguage": "en-ZA",
               "about": {"@id": SITE + "/#org"}, "dateModified": page.get("updated", TODAY)}
    graph = [org, person, website, webpage]
    if page.get("faqs"):
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in page["faqs"]]})
    if page.get("service"):
        sv = page["service"]
        s = {"@type": "Service", "@id": url + "#service", "name": sv["name"], "serviceType": sv["type"],
             "provider": {"@id": SITE + "/#org"}, "url": url}
        if sv.get("areas"):
            s["areaServed"] = [{"@type": sv.get("area_type", "City"), "name": a} for a in sv["areas"]]
        if page.get("market", "intl") != "za":   # rand offers only on SA landing pages, which set market="za"
            pass
        elif sv["type"] == "Website design":
            s["offers"] = [{"@type": "Offer", "name": p["name"], "price": str(p["amount"]), "priceCurrency": "ZAR"} for p in O.PACKAGES if p.get("amount")]
        elif O.SEO_PRICE_ZAR:
            s["offers"] = {"@type": "Offer", "priceCurrency": "ZAR", "priceSpecification": {
                "@type": "UnitPriceSpecification", "minPrice": O.SEO_PRICE_ZAR, "priceCurrency": "ZAR", "unitText": "MONTH"}}
        graph.append(s)
    if page.get("post"):
        p = page["post"]
        graph.append({"@type": "BlogPosting", "@id": url + "#post", "headline": page["h1"], "description": page["description"],
                      "author": {"@id": SITE + "/#matthew"}, "publisher": {"@id": SITE + "/#org"},
                      "datePublished": p["published"], "dateModified": p["updated"], "mainEntityOfPage": {"@id": url + "#page"},
                      "image": SITE + page["og"], "inLanguage": "en-ZA"})
    return graph


def render(page: dict) -> str:
    url = url_for(page["path"])
    og = SITE + page["og"]
    graph = json.dumps({"@context": "https://schema.org", "@graph": schema_graph(page)}, ensure_ascii=False).replace("</", "<\\/")
    robots = '<meta name="robots" content="noindex">' if page.get("noindex") else ""
    og_type = "article" if page.get("post") else "website"
    js = f"<script>{page['js']}</script>" if page.get("js") else ""
    if "<video" in page.get("body", ""):
        js += f"<script>{VIDEO_JS}</script>"
    if "data-quick" in page.get("body", ""):
        js += f"<script>{QUICK_JS}</script>"
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page["title"])}</title>
<meta name="description" content="{esc(page["description"])}">
<meta name="author" content="Matthew Rissik">
<link rel="canonical" href="{url}">{robots}
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Renovo Studio"><meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{esc(page.get("og_title", page["title"]))}"><meta property="og:description" content="{esc(page["description"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f5f1">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="alternate" type="application/rss+xml" title="Renovo Studio blog" href="/feed.xml">
<style>{CSS}</style>
<script type="application/ld+json">{graph}</script>
</head>
<body>
{header(page.get("nav", ""))}
<main id="main">
{page["body"]}
</main>
{footer(page.get("updated", TODAY))}
{js}
</body>
</html>
'''


# --------------------------------------------------------------------------- page builders

def landing_body(p: dict) -> str:
    """The anatomy from the brief, section 6."""
    seo = p["kind"] == "seo"
    za = p.get("market", "za") == "za"   # SA prices, hosting and rands only on SA pages
    label = "Ask us about SEO" if seo else O.CTA
    facts = (O.SEO_FACTS if seo else O.WEB_FACTS) if za else p.get("facts", [])
    glance_rows = list(p["glance"]) + ([("Hosting", O.HOSTING)] if za and not seo and not any(r[0] == "Hosting" for r in p["glance"]) else [])
    hero = f'''<section class="hero"><div class="wrap hero-grid"><div>
<h1>{esc(p["h1"])}</h1>
<p class="lede">{inline(p["lede"])}</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in facts)}</ul>
{cta_buttons(label)}
</div>{seo_hero_visual(*p["search"]) if seo else search_sketch(*p["search"])}</div></section>'''
    glance = f'<section class="tight"><div class="wrap narrow">{md(p["answer"])}{at_a_glance(glance_rows, p["glance_caption"])}</div></section>'
    proof = proof_block(intro=p.get("proof_intro")) + f'<div class="wrap after-proof">{cta_buttons(label)}</div>'
    problem = section(p["problem"][0], p["problem"][1])
    if seo:
        money = section(p["monthly"][0], p["monthly"][1], band=True, id_="prices")
    elif not za:
        money = ""
    else:
        money = prices_block(p.get("prices_h2", "Website prices"), p.get("prices_note"))
    extra = "".join(section(h, b, band=(i % 2 == 1)) for i, (h, b) in enumerate(p["sections"]))
    return (hero + glance + proof + problem + money + steps_block(p.get("steps_h2"), O.SEO_STEPS if seo else None) + extra
            + faq_block(p["faqs"], p["faq_h2"]) + related_block(p.get("related", [])) + cta_band(p["cta"][0], p["cta"][1], label))


def landing_page(mod) -> dict:
    p = mod.PAGE
    seo = p["kind"] == "seo"
    parent = ("SEO", "/seo") if seo else ("Websites", "/websites")
    return {
        "path": "/" + p["slug"], "file": p["slug"] + ".html", "title": p["title"], "description": p["description"],
        "h1": p["h1"], "trail": [("Home", "/"), parent, (p["crumb"], "/" + p["slug"])], "faqs": p["faqs"],
        "service": {"name": p["service_name"], "type": "Search engine optimisation" if seo else "Website design",
                    "areas": p["areas"], "area_type": p.get("area_type", "City")},
        "nav": parent[1], "body": landing_body(p), "og_title": p.get("og_title", p["h1"]),
        "keyword": p["keyword"], "priority": "0.9", "updated": p.get("updated", TODAY), "market": p.get("market", "za"),
    }


def post_page(mod) -> dict:
    p = mod.POST
    meta = f'<p class="byline">{person_chip("Renovo Studio, Cape Town")}<span>Published <time datetime="{p["published"]}">{fmt_date(p["published"])}</time> · Updated <time datetime="{p["updated"]}">{fmt_date(p["updated"])}</time></span></p>'
    body = f'''<article class="post"><header class="wrap narrow post-head"><h1>{esc(p["h1"])}</h1>{meta}</header>
<div class="wrap narrow prose">{md(p["answer"])}{md(p["body"])}</div>
{faq_block(p["faqs"], p.get("faq_h2", "Questions people ask"))}
{cta_band(p["cta"][0], p["cta"][1])}</article>'''
    return {"path": "/blog/" + p["slug"], "file": "blog/" + p["slug"] + ".html", "title": p["title"],
            "description": p["description"], "h1": p["h1"], "trail": [("Home", "/"), ("Blog", "/blog"), (p["crumb"], "/blog/" + p["slug"])],
            "faqs": p["faqs"], "post": {"published": p["published"], "updated": p["updated"]}, "nav": "/blog",
            "body": body, "page_type": "WebPage", "keyword": p["keyword"], "priority": "0.7", "updated": p["updated"],
            "summary": p["summary"]}


def fmt_date(d: str) -> str:
    y, m, dd = d.split("-")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    return f"{int(dd)} {months[int(m) - 1]} {y}"


# --------------------------------------------------------------------------- OG images

def og_image(slug: str, title: str, sub: str) -> str:
    from PIL import Image, ImageDraw, ImageFont
    out = ROOT / "assets/img/og" / f"{slug}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (246, 245, 241))
    d = ImageDraw.Draw(im)
    logo = Image.open(ROOT / "assets/img/renovo-logo.png").convert("RGBA")
    logo = logo.resize((230, int(230 * logo.height / logo.width)))
    im.paste(logo, (80, 70), logo)
    big = ImageFont.truetype(str(ROOT / "tools/fonts/schibsted-grotesk-800.ttf"), 76)
    small = ImageFont.truetype(str(ROOT / "tools/fonts/schibsted-grotesk-500.ttf"), 34)
    words, lines, cur = title.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=big) > W - 160:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    y = 210 if len(lines) <= 2 else 180
    for l in lines[:3]:
        d.text((80, y), l, font=big, fill=(11, 11, 11)); y += 92
    d.rectangle([80, 540, 140, 546], fill=(23, 96, 63))
    d.text((160, 522), sub, font=small, fill=(85, 85, 79))
    im.save(out, optimize=True)
    return "/assets/img/og/" + out.name


# --------------------------------------------------------------------------- main

def main() -> None:
    from content import core
    pages: list[dict] = []
    landings = [importlib.import_module(f"content.landing.{m.stem}") for m in sorted((ROOT / "content/landing").glob("*.py")) if not m.stem.startswith("_")]
    for m in landings:
        LANDING_NAMES[m.PAGE["slug"]] = m.PAGE["crumb"]
    posts = [importlib.import_module(f"content.blog.{m.stem}") for m in sorted((ROOT / "content/blog").glob("*.py")) if not m.stem.startswith("_")]

    for m in landings:
        pages.append(landing_page(m))
    post_pages = [post_page(m) for m in posts]
    pages += post_pages
    pages += core.pages(sys.modules[__name__], post_pages)

    used: dict[str, str] = {}
    for p in pages:
        slug = p["path"].strip("/").replace("/", "-") or "home"
        p["og"] = og_image(slug, p.get("og_title", p["h1"]), "Renovo Studio blog · by Matthew Rissik" if p.get("post") else (O.OG_SUB_ZA if p.get("market") == "za" and "seo" not in slug else O.OG_SUB))
        kw = p.get("keyword")
        if kw:
            if kw in used:
                raise SystemExit(f"keyword '{kw}' used twice: {used[kw]} and {p['path']}")
            used[kw] = p["path"]
        f = ROOT / p["file"]
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(render(p))

    # sitemap
    urls = [p for p in pages if not p.get("noindex")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in urls:
        sm.append(f'  <url><loc>{url_for(p["path"])}</loc><lastmod>{p.get("updated", TODAY)}</lastmod><priority>{p.get("priority", "0.6")}</priority></url>')
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n")

    # robots: allow everyone, AI crawlers named so the intent is explicit
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot"]
    robots = "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots)

    # llms.txt
    L = [f"# Renovo Studio", "", f"> {O.ORG_DESCRIPTION}", "",
         "Renovo Studio is a web design and SEO agency in Cape Town, founded by Matthew Rissik. It works remotely with businesses in South Africa and abroad.", "",
         "## Prices for South African businesses", "", "Rand prices for South African clients only. Businesses elsewhere get a fixed quote before any work starts.", ""] + [f"- {p['name']}: {p['price']} ({p['time']})" for p in O.PACKAGES] + [f"- {O.TERMS}", "",
         "## Pages", ""]
    for p in urls:
        L.append(f"- [{p['h1']}]({url_for(p['path'])}): {p['description']}")
    L += ["", "## Contact", "", f"- Email: {O.EMAIL}"] + ([f"- WhatsApp: +{O.WHATSAPP}"] if O.WHATSAPP else [])
    (ROOT / "llms.txt").write_text("\n".join(L) + "\n")

    # RSS
    items = "".join(
        f"<item><title>{esc(p['h1'])}</title><link>{url_for(p['path'])}</link><guid>{url_for(p['path'])}</guid><description>{esc(p['description'])}</description><pubDate>{p['post']['published']}</pubDate></item>"
        for p in post_pages)
    (ROOT / "feed.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Renovo Studio blog</title><link>{SITE}/blog</link><description>Articles for small business owners about websites and Google.</description><language>en-za</language>{items}</channel></rss>\n')

    # keyword log
    kl = ["# Used keywords", "", "One primary keyword per page, never reused. Generated by tools/build.py.", "", "| Keyword | Page |", "|---|---|"]
    kl += [f"| {k} | {v} |" for k, v in sorted(used.items())]
    (ROOT / "content-guide/used-keywords.md").write_text("\n".join(kl) + "\n")

    print(f"built {len(pages)} pages")
    blockers = O.blockers()
    if blockers:
        print("\nGO-LIVE BLOCKERS (facts still to confirm, written around for now):")
        for b in blockers:
            print("  -", b)


if __name__ == "__main__":
    main()

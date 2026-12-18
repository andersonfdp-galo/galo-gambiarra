#!/usr/bin/env python3
"""Build the navigable HTML reading edition of the founding document.

Sources (never edited by this script): FOUNDATION[.pt-BR].md and
docs/vision/WHY_WOULD_I_WANT_THIS[.pt-BR].md. The script only changes
presentation: table of contents, cross-references (F1-F7, section numbers),
numbered reference notes, numbered questions, navigation. No words are added
to the documents themselves; interface labels live in LABELS below.

Usage: python3 tools/reading-edition/build.py [--review OUTDIR]
Without --review it writes docs/foundation/index.html (EN) and
docs/foundation/pt-br.html (PT). With --review it also writes review copies
(with a "not published" banner) to OUTDIR.
Requires: pandoc, beautifulsoup4.
"""
import html, re, subprocess, sys, pathlib
from bs4 import BeautifulSoup, NavigableString

ROOT = pathlib.Path(__file__).resolve().parents[2]
GH = "https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/"

LANGS = {
    "en": {"foundation": "FOUNDATION.md", "why": "docs/vision/WHY_WOULD_I_WANT_THIS.md",
           "out": "docs/foundation/index.html", "other": "pt-br.html", "other_label": "Português"},
    "pt": {"foundation": "FOUNDATION.pt-BR.md", "why": "docs/vision/WHY_WOULD_I_WANT_THIS.pt-BR.md",
           "out": "docs/foundation/pt-br.html", "other": "index.html", "other_label": "English"},
}

LABELS = {
    "en": {"contents": "Contents", "doc": "Founding document", "questions": "Questions to consider",
           "hyps": "Hypotheses", "refs": "References and links", "back": "back to text",
           "random": "A question at random", "print": "Print / PDF", "min": "min read",
           "source": "Source text on GitHub", "top": "Top", "doors": "Find yourself",
           "review": "Review edition · not published · for the holder's approval",
           "q": "question", "menu": "Menu", "theme": "Theme"},
    "pt": {"contents": "Sumário", "doc": "Documento fundador", "questions": "Perguntas para pensar",
           "hyps": "Hipóteses", "refs": "Referências e links", "back": "voltar ao texto",
           "random": "Uma pergunta ao acaso", "print": "Imprimir / PDF", "min": "min de leitura",
           "source": "Texto-fonte no GitHub", "top": "Topo", "doors": "Encontre-se",
           "review": "Edição de revisão · não publicada · para homologação do titular",
           "q": "pergunta", "menu": "Menu", "theme": "Tema"},
}


def pandoc(md: str) -> str:
    return subprocess.run(["pandoc", "-f", "markdown-yaml_metadata_block+raw_html", "-t", "html5",
                           "--wrap=none"], input=md, capture_output=True, text=True, check=True).stdout


def slug(s: str) -> str:
    s = re.sub(r"[^\w\s-]", "", s.lower(), flags=re.U)
    return re.sub(r"\s+", "-", s.strip())[:60]


def fix_link(href: str, lang: str) -> str:
    if href.startswith(("http://", "https://", "mailto:", "#")):
        return href
    path, _, frag = href.partition("#")
    p = path.lstrip("./")
    while p.startswith("../"):
        p = p[3:]
    if p in ("FOUNDATION.md", "FOUNDATION.pt-BR.md"):
        return ("index.html" if p == "FOUNDATION.md" else "pt-br.html") + ("#" + frag if frag else "")
    if p.endswith("WHY_WOULD_I_WANT_THIS.pt-BR.md"):
        return "pt-br.html#perguntas"
    if p.endswith("WHY_WOULD_I_WANT_THIS.md"):
        return "index.html#perguntas"
    if p.startswith("POSSIBILITIES"):
        p = "docs/vision/" + p
    return GH + p + ("#" + frag if frag else "")


def text_words(soup) -> int:
    return len(soup.get_text(" ").split())


def build(lang: str, review: bool) -> str:
    L = LABELS[lang]; cfg = LANGS[lang]
    fmd = (ROOT / cfg["foundation"]).read_text()
    wmd = (ROOT / cfg["why"]).read_text()

    # ---------- foundation ----------
    soup = BeautifulSoup(pandoc(fmd), "html.parser")
    title = soup.find("h1"); title_text = title.get_text(); title.decompose()
    first_p = soup.find("p"); subtitle = first_p.get_text(); first_p.decompose()
    meta_p = soup.find("p")
    for a in meta_p.find_all("a", href=True):
        a["href"] = fix_link(a["href"], lang)
    meta_html = meta_p.decode_contents(); meta_p.decompose()
    hero_quotes = []
    while soup.contents and soup.find(True) is not None and soup.find(True).name == "blockquote":
        bq = soup.find("blockquote"); hero_quotes.append(bq.get_text(" ").strip()); bq.decompose()

    # anchors <a name="x"></a> -> span id
    for a in soup.find_all("a", attrs={"name": True}):
        span = soup.new_tag("span", id=a["name"]); span["class"] = "anchor"; a.replace_with(span)

    # headings
    toc = []
    for h in soup.find_all(["h2", "h3"]):
        t = h.get_text()
        m = re.match(r"(\d+)\.\s+(.*)", t)
        if h.name == "h2" and m:
            h["id"] = f"sec-{m.group(1)}"
            num = soup.new_tag("span"); num["class"] = "secnum"; num.string = m.group(1)
            h.clear(); h.append(num); h.append(" " + m.group(2))
            toc.append({"id": h["id"], "n": m.group(1), "t": m.group(2), "sub": []})
        elif h.name == "h3" and toc:
            h["id"] = f"{toc[-1]['id']}-{slug(t)}"
            toc[-1]["sub"].append({"id": h["id"], "t": t})
        else:
            h["id"] = slug(t)

    # hypothesis cards
    hyps = []
    for p in soup.find_all("p"):
        s = p.find("strong")
        if s and p.contents and p.contents[0] is s:
            m = re.match(r"(F[1-9])\s*·", s.get_text())
            if m:
                p["id"] = m.group(1); p["class"] = "hyp"
                hyps.append((m.group(1), p.get_text()[:140]))

    # cross references in text nodes (not inside links or headings)
    sec_ids = {t["n"] for t in toc}
    hyp_ids = {h[0] for h in hyps}
    rx = re.compile(r"(?<![\w-])(F[1-9])(?![\w-])|§(\d{1,2})(?![\d–-])")
    for node in list(soup.find_all(string=True)):
        if not isinstance(node, NavigableString) or node.find_parent(["a", "h2", "h3", "code", "strong"]):
            continue
        s = str(node)
        if not rx.search(s):
            continue
        out, last = [], 0
        for m in rx.finditer(s):
            target = None
            if m.group(1) and m.group(1) in hyp_ids:
                target = f"#{m.group(1)}"
            elif m.group(2) and m.group(2) in sec_ids:
                target = f"#sec-{m.group(2)}"
            if not target:
                continue
            out.append(html.escape(s[last:m.start()]))
            out.append(f'<a class="xref" href="{target}">{html.escape(m.group(0))}</a>')
            last = m.end()
        if out:
            out.append(html.escape(s[last:]))
            node.replace_with(BeautifulSoup("".join(out), "html.parser"))

    # links: fix relative, number external references
    refs, ref_index = [], {}
    for a in soup.find_all("a", href=True):
        a["href"] = fix_link(a["href"], lang)
        if a["href"].startswith("http"):
            url = a["href"]
            if url not in ref_index:
                ref_index[url] = len(refs) + 1
                refs.append((url, a.get_text(" ").strip()))
                a["id"] = f"cite-{ref_index[url]}"
            sup = soup.new_tag("sup"); sup["class"] = "ref"
            ra = soup.new_tag("a", href=f"#ref-{ref_index[url]}"); ra.string = str(ref_index[url])
            sup.append(ra); a.insert_after(sup)
            a["target"] = "_blank"; a["rel"] = "noopener"

    for t in soup.find_all("table"):
        wrap = soup.new_tag("div"); wrap["class"] = "tablewrap"; t.wrap(wrap)

    # ---------- questions ----------
    wsoup = BeautifulSoup(pandoc(wmd), "html.parser")
    wh1 = wsoup.find("h1"); wh1.name = "h2"; wh1["id"] = "perguntas-titulo"; wh1["class"] = "qtitle"
    first_g = next((h for h in wsoup.find_all("h2") if "qtitle" not in (h.get("class") or [])), None)
    groups, qn = [], 0
    for h in wsoup.find_all("h2"):
        if "qtitle" in (h.get("class") or []):
            continue
        ul = h.find_next_sibling(["ul", "h2"])
        gid = "g-" + slug(h.get_text())
        h["id"] = gid
        if ul is not None and ul.name == "ul":
            items = ul.find_all("li", recursive=False)
            ol = wsoup.new_tag("ol", start=str(qn + 1)); ol["class"] = "questions"
            for li in items:
                qn += 1
                li["id"] = f"q-{qn}"
                link = wsoup.new_tag("a", href=f"#q-{qn}"); link["class"] = "qnum"; link.string = str(qn)
                li.insert(0, link); ol.append(li)
            ul.replace_with(ol)
            badge = wsoup.new_tag("span"); badge["class"] = "badge"; badge.string = str(len(items))
            h.append(" "); h.append(badge)
            groups.append({"id": gid, "t": h.get_text().rsplit(" ", 1)[0], "n": len(items)})
        else:
            groups.append({"id": gid, "t": h.get_text(), "n": 0})
    for a in wsoup.find_all("a", href=True):
        a["href"] = fix_link(a["href"], lang)
    doors_html = ('<div class="doors" aria-label="' + html.escape(L["doors"]) + '">' + "".join(
        f'<a class="door" href="#{g["id"]}">{html.escape(g["t"])}</a>' for g in groups if g["n"])
        + f'</div><button id="random-btn" class="door" type="button" style="cursor:pointer">🎲 {L["random"]}</button>'
        '<div id="random-box" aria-live="polite"></div>')
    if first_g is not None:
        first_g.insert_before(BeautifulSoup(doors_html, "html.parser"))

    # ---------- page ----------
    words = text_words(soup) + text_words(wsoup)
    minutes = round(words / 230)
    toc_html = "".join(
        f'<li><a href="#{t["id"]}"><span class="n">{t["n"]}</span>{html.escape(t["t"])}</a>'
        + ("<ul>" + "".join(f'<li><a href="#{s["id"]}">{html.escape(s["t"])}</a></li>' for s in t["sub"]) + "</ul>" if t["sub"] else "")
        + "</li>" for t in toc)
    q_toc = "".join(f'<li><a href="#{g["id"]}">{html.escape(g["t"])} <span class="c">{g["n"]}</span></a></li>' for g in groups if g["n"])
    hyp_toc = "".join(f'<a class="chip" href="#{h}" title="{html.escape(t)}">{h}</a>' for h, t in hyps)
    doors = "".join(f'<a class="door" href="#{g["id"]}">{html.escape(g["t"])}</a>' for g in groups if g["n"])
    ref_html = "".join(
        f'<li id="ref-{i}"><a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(t) or html.escape(u)}</a>'
        f' <span class="url">{html.escape(u)}</span> <a class="back" href="#cite-{i}" title="{L["back"]}">↩</a></li>'
        for i, (u, t) in enumerate(refs, 1))
    quotes = "".join(f"<blockquote class='hero-q'>{html.escape(q)}</blockquote>" for q in hero_quotes)
    banner = f'<div class="review">{L["review"]}</div>' if review else ""
    src = GH + cfg["foundation"]

    return TEMPLATE.format(
        lang="pt-BR" if lang == "pt" else "en", title=html.escape(title_text), subtitle=html.escape(subtitle),
        meta=meta_html, quotes=quotes, body=str(soup), qhtml=str(wsoup), toc=toc_html, qtoc=q_toc,
        hyptoc=hyp_toc, doorhtml=doors, refhtml=ref_html, banner=banner, minutes=minutes, nq=qn,
        other=cfg["other"], other_label=cfg["other_label"], src=src, why_src=GH + cfg["why"], **L)


TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>{title} · GALO GAMBIARRA</title>
<style>
:root{{--onaccent:#fff;--ink:#1b1d22;--muted:#5d6370;--line:#e4e2dc;--bg:#fbfaf7;--card:#fff;--accent:#b4400f;--soft:#f3efe7;--hyp:#f5efe1;--side:300px}}
:root[data-theme=dark]{{--onaccent:#121418;--ink:#e9eaee;--muted:#a3a9b6;--line:#2c3039;--bg:#121418;--card:#191c22;--accent:#f39a5b;--soft:#1d2027;--hyp:#22211c}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--onaccent:#121418;--ink:#e9eaee;--muted:#a3a9b6;--line:#2c3039;--bg:#121418;--card:#191c22;--accent:#f39a5b;--soft:#1d2027;--hyp:#22211c}}}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth;scroll-padding-top:70px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.7 Charter,"Iowan Old Style",Georgia,serif}}
a{{color:var(--accent);text-underline-offset:2px}}
#progress{{position:fixed;top:0;left:0;height:3px;background:var(--accent);width:0;z-index:20}}
.review{{background:#7c2d12;color:#fff;text-align:center;font:600 14px/1.4 system-ui,sans-serif;padding:8px}}
.topbar{{position:sticky;top:0;z-index:10;display:flex;gap:10px;align-items:center;justify-content:space-between;padding:10px 18px;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);font:14px system-ui,sans-serif}}
.topbar .brand{{font-weight:700;letter-spacing:.08em;color:var(--ink);text-decoration:none}}
.topbar button,.topbar a.btn{{font:inherit;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:5px 10px;cursor:pointer;text-decoration:none}}
.layout{{display:grid;grid-template-columns:var(--side) minmax(0,1fr);max-width:1240px;margin:0 auto}}
nav.side,.subtitle,h1,h2,h3{{hyphens:manual}}nav.side{{position:sticky;top:52px;align-self:start;height:calc(100vh - 52px);overflow:auto;padding:24px 18px 40px;border-right:1px solid var(--line);font:14.5px/1.45 system-ui,sans-serif}}
nav.side .navhead{{display:block;font-weight:700;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:22px 0 8px}}
nav.side ul{{list-style:none;margin:0;padding:0}}nav.side li{{margin:2px 0}}
nav.side a{{display:block;color:var(--ink);text-decoration:none;padding:3px 8px;border-radius:6px;border-left:2px solid transparent}}
nav.side a:hover{{background:var(--soft)}}nav.side a.active{{border-left-color:var(--accent);background:var(--soft);font-weight:600}}
nav.side ul ul{{margin:2px 0 6px 18px;display:none}}nav.side li.open>ul{{display:block}}nav.side ul ul a{{font-size:13.5px;color:var(--muted)}}
nav.side .n{{display:inline-block;width:1.6em;color:var(--muted)}}nav.side .c{{color:var(--muted);font-size:12px}}
nav.side a.chip,.chip{{display:inline-block;margin:2px;padding:2px 9px;border:1px solid var(--line);border-radius:99px;font-size:13px;text-decoration:none;color:var(--ink)}}
main{{padding:0 48px 80px;max-width:820px;width:100%;min-width:0;margin:0 auto}}main img,main pre{{max-width:100%;overflow:auto}}main a{{overflow-wrap:anywhere}}
header.hero{{padding:56px 0 24px}}
.kicker{{font:600 12.5px system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
h1{{font-size:clamp(32px,4.6vw,50px);line-height:1.08;letter-spacing:-.015em;margin:.25em 0 .2em}}
.subtitle{{font-size:21px;color:var(--muted);font-style:italic;margin:0 0 18px}}
.meta{{font:14.5px/1.55 system-ui,sans-serif;color:var(--muted);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:12px 0}}
.hero-q{{font-size:23px;line-height:1.4;border-left:4px solid var(--accent);margin:22px 0;padding:2px 0 2px 18px;color:var(--ink)}}
.readtime{{font:13px system-ui,sans-serif;color:var(--muted)}}
h2{{font-size:29px;line-height:1.2;margin:64px 0 14px;padding-top:12px;border-top:1px solid var(--line)}}
h2 .secnum{{display:inline-flex;align-items:center;justify-content:center;width:1.5em;height:1.5em;margin-right:.35em;border-radius:50%;background:var(--accent);color:var(--onaccent);font:700 .62em system-ui,sans-serif;vertical-align:.25em}}
h3{{font-size:21px;margin:36px 0 8px}}
p,li{{hyphens:auto}}
blockquote{{margin:18px 0;padding:4px 0 4px 18px;border-left:3px solid var(--line);color:var(--muted)}}
.hyp{{background:var(--hyp);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:10px;padding:14px 18px;margin:22px 0}}
.hyp:target,li:target,h2:target,h3:target,.qtitle{{animation:flash 1.6s ease}}
@keyframes flash{{0%{{background:color-mix(in srgb,var(--accent) 22%,transparent)}}100%{{}}}}
a.xref{{text-decoration:none;border-bottom:1px dotted var(--accent);font-variant-numeric:tabular-nums}}
sup.ref{{font:600 11px system-ui,sans-serif;margin-left:1px}}sup.ref a{{text-decoration:none}}
.tablewrap{{overflow-x:auto;margin:18px 0}}table{{border-collapse:collapse;width:100%;font:15px/1.45 system-ui,sans-serif}}
th,td{{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}}th{{background:var(--soft)}}
section.part{{margin-top:80px}}
.part-heading{{font-size:29px;margin:40px 0 14px}}.qtitle{{border-top:0!important;margin-top:10px!important}}.part-title{{font:700 13px system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin-top:90px}}
.doors{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 8px}}
.door{{font:14px system-ui,sans-serif;padding:7px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);text-decoration:none}}
.door:hover{{border-color:var(--accent)}}
.badge{{font:600 12px system-ui,sans-serif;color:var(--muted);border:1px solid var(--line);border-radius:99px;padding:1px 8px;vertical-align:middle}}
ol.questions{{list-style:none;padding:0;margin:8px 0 0}}ol.questions li{{position:relative;padding:9px 0 9px 52px;border-bottom:1px dashed var(--line)}}
a.qnum{{position:absolute;left:0;top:10px;width:40px;text-align:right;font:600 13px system-ui,sans-serif;color:var(--muted);text-decoration:none}}
#random-box{{display:none;background:var(--card);border:1px solid var(--accent);border-radius:12px;padding:18px 20px;margin:16px 0;font-size:22px;line-height:1.4}}
ol.refs{{font:14px/1.5 system-ui,sans-serif;padding-left:28px}}ol.refs .url{{color:var(--muted);word-break:break-all;font-size:12.5px;display:none}}ol.refs .back{{text-decoration:none}}
footer{{margin-top:70px;padding-top:18px;border-top:1px solid var(--line);font:13.5px system-ui,sans-serif;color:var(--muted)}}
#menu-btn{{display:none}}
@media (max-width:980px){{.layout{{grid-template-columns:minmax(0,1fr)}}.topbar{{padding:8px 12px}}.topbar .brand{{display:none}}.hero-q{{font-size:20px}}nav.side{{display:none;position:fixed;top:52px;left:0;right:0;bottom:0;height:auto;background:var(--bg);z-index:9;border:0}}nav.side.show{{display:block}}#menu-btn{{display:inline-block}}main{{padding:0 20px 60px}}}}
@media print{{.topbar,nav.side,#progress,.review,#random-btn,#random-box,.doors{{display:none!important}}.layout{{display:block}}main{{max-width:none;padding:0}}body{{font-size:11.5pt;background:#fff;color:#000}}a{{color:#000}}h2{{break-before:page}}ol.refs .url{{display:inline}}.hyp{{break-inside:avoid}}}}
</style>
</head>
<body>
<div id="progress"></div>
{banner}
<div class="topbar"><span><button id="menu-btn" aria-label="{menu}" aria-controls="side">☰ {menu}</button> <a class="brand" href="#top">GALO GAMBIARRA</a></span>
<span><a class="btn" href="{other}">{other_label}</a> <button id="theme-btn" title="{theme}" aria-label="{theme}">◐</button> <button onclick="window.print()">{print}</button></span></div>
<div class="layout" id="top">
<nav class="side" id="side" aria-label="{contents}">
<div class="navhead">{doc}</div><ul id="toc">{toc}</ul>
<div class="navhead">{hyps}</div><div>{hyptoc}</div>
<div class="navhead"><a href="#perguntas" style="padding:0">{questions}</a></div><ul>{qtoc}</ul>
<div class="navhead"><a href="#referencias" style="padding:0">{refs}</a></div>
</nav>
<main>
<header class="hero">
<div class="kicker">GALO GAMBIARRA</div>
<h1>{title}</h1>
<p class="subtitle">{subtitle}</p>
<div class="meta">{meta}</div>
{quotes}
<div class="readtime">≈ {minutes} {min} · {nq} {q}s</div>
</header>
<article id="documento">
{body}
</article>
<section class="part" id="perguntas">
<div class="part-title">{questions}</div>
{qhtml}
</section>
<section class="part" id="referencias">
<h2 class="part-heading">{refs}</h2>
<ol class="refs">{refhtml}</ol>
</section>
<footer>
<a href="{src}">{source}</a> · <a href="{why_src}">{questions}</a> · CC BY 4.0 · <a href="#top">{top} ↑</a>
</footer>
</main>
</div>
<script>
(function(){{
var root=document.documentElement,tb=document.getElementById('theme-btn');
var saved=null;try{{saved=localStorage.getItem('gg-theme')}}catch(e){{}}
if(saved)root.dataset.theme=saved;
tb.onclick=function(){{var d=root.dataset.theme==='dark'||(!root.dataset.theme&&matchMedia('(prefers-color-scheme:dark)').matches);root.dataset.theme=d?'light':'dark';try{{localStorage.setItem('gg-theme',root.dataset.theme)}}catch(e){{}}}};
var side=document.getElementById('side');document.getElementById('menu-btn').onclick=function(){{side.classList.toggle('show')}};
side.addEventListener('click',function(e){{if(e.target.closest('a')&&innerWidth<=980)side.classList.remove('show')}});
var bar=document.getElementById('progress');
addEventListener('scroll',function(){{var h=document.body.scrollHeight-innerHeight;bar.style.width=(h>0?scrollY/h*100:0)+'%'}},{{passive:true}});
var links={{}};side.querySelectorAll('a[href^="#"]').forEach(function(a){{links[a.getAttribute('href').slice(1)]=a}});
var heads=document.querySelectorAll('#documento h2[id],#documento h3[id],#perguntas h2[id]');
var obs=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var id=e.target.id,a=links[id];if(!a)return;side.querySelectorAll('a.active').forEach(function(x){{x.classList.remove('active')}});side.querySelectorAll('li.open').forEach(function(x){{x.classList.remove('open')}});a.classList.add('active');var li=a.closest('#toc > li');if(li){{li.classList.add('open');li.firstElementChild.classList.add('active')}}}}}})}},{{rootMargin:'-60px 0px -70% 0px'}});
heads.forEach(function(h){{obs.observe(h)}});
var qs=document.querySelectorAll('ol.questions li'),box=document.getElementById('random-box');
document.getElementById('random-btn').onclick=function(){{var li=qs[Math.floor(Math.random()*qs.length)];box.style.display='block';box.innerHTML='';var t=li.cloneNode(true);var n=t.querySelector('.qnum');var num=n?n.textContent:'';if(n)n.remove();box.textContent=t.textContent.trim();var a=document.createElement('a');a.href='#q-'+num;a.textContent=' #'+num;a.style.fontSize='14px';box.appendChild(a)}};
}})();
</script>
</body>
</html>
"""


def main():
    review_dir = None
    if "--review" in sys.argv:
        review_dir = pathlib.Path(sys.argv[sys.argv.index("--review") + 1])
    for lang, cfg in LANGS.items():
        out = ROOT / cfg["out"]; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(lang, review=False))
        print("wrote", out.relative_to(ROOT))
        if review_dir:
            review_dir.mkdir(parents=True, exist_ok=True)
            r = review_dir / pathlib.Path(cfg["out"]).name.replace(".html", "_REVISAO.html")
            r.write_text(build(lang, review=True).replace('href="index.html"', 'href="index_REVISAO.html"').replace('href="pt-br.html"', 'href="pt-br_REVISAO.html"'))
            print("wrote", r)


if __name__ == "__main__":
    main()

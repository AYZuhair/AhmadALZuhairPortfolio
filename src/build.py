#!/usr/bin/env python3
"""Builds the site (English at /, Arabic at /ar/) and src/print.html for the PDF.

    python3 src/build.py          write the pages
    node src/pdf.mjs              turn src/print.html into the PDF
"""
import datetime, html, json, pathlib, sys
from PIL import Image, ImageDraw
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import *
from logo import BOX, CREAM, NIGHT, PARTS, logo, pieces

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = "Ahmad-AL-Zuhair-Portfolio.pdf"
CV = "Ahmad-Al-Zuhair-CV.pdf"
MISSING = set()
# Screens swapped on the Arabic pages.
ARABIC = {**{f"taalomy/glass-{n}": f"taalomy/glass-{n}-ar" for n in "home timetable attendance messages chat profile-light id".split()}, "taalomy/student-home": "taalomy/student-home-ar", "igaim/home": "igaim/home-ar", "igaim/home-ar": "igaim/home"}
e = html.escape
# Decides, before anything is painted, whether the intro plays: home page, first visit of the session or a reload.
START = (ROOT / "src/start.js").read_text(encoding="utf-8").strip()
INTRO = f'''<div class="curtain" aria-hidden="true"><div class="under">{logo("")}</div><div class="sheet"><div class="over">{logo("", drawn=True)}</div></div></div>
<script>{(ROOT / "src/intro.js").read_text(encoding="utf-8").strip()}</script>
'''


def size(p):
    f = ROOT / "media" / p
    if not f.exists():
        MISSING.add(p); return (780, 1688)
    return Image.open(f).size


class Page:
    def __init__(self, lang, path):
        self.i = 0 if lang == "en" else 1
        self.lang, self.path = lang, path            # path inside the language, e.g. "work/gard/"
        full = ("ar/" if self.i else "") + path
        self.full, self.up = full, "../" * full.count("/")

    def t(self, pair): return e(pair[self.i])
    def media(self, p): return self.up + "media/" + p
    def to(self, path="", lang=None):
        ar = (lang or self.lang) == "ar"
        path, _, frag = path.partition("#")
        return (self.up or "./") + ("ar/" if ar else "") + path + ("#" + frag if frag else "")

    def img(self, name, alt="", cls="shot", lazy=True):
        if self.i: name = ARABIC.get(name, name)
        w, h = size(name + ".webp")
        return f'<img class="{cls}" src="{self.media(name)}.webp" width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if lazy else ""} decoding="async">'

    def video(self, name, auto=False):
        w, h = size(f"video/{name}.webp")
        a = " muted loop data-auto" if auto else ""
        return f'<video src="{self.media("video/" + name)}.mp4" poster="{self.media("video/" + name)}.webp" width="{w}" height="{h}" controls playsinline preload="none"{a}></video>'

    def header(self):
        other = "en" if self.i else "ar"
        return f'''<header class="top wrap"><a class="me" href="{self.to()}">{logo()}{self.t(SITE["name"])}</a>
<a href="{self.to("#work")}">{self.t(UI["work"])}</a><a href="{self.to("#about")}">{self.t(UI["about"])}</a><a href="{self.to("#contact")}">{self.t(UI["contact"])}</a>
<a href="{self.up}{PDF}">{self.t(UI["pdf"])}</a><a href="{self.to(self.path, other)}" lang="{other}" hreflang="{other}">{self.t(UI["lang"])}</a></header>'''

    def write(self, title, desc, body, image="media/og.jpg", cls="", graph=None, index=True):
        u = SITE["url"] + "/"
        place = f'''<link rel="canonical" href="{u}{self.full}">
<link rel="alternate" hreflang="en" href="{u}{self.path}"><link rel="alternate" hreflang="ar" href="{u}ar/{self.path}"><link rel="alternate" hreflang="ar-IQ" href="{u}ar/{self.path}"><link rel="alternate" hreflang="x-default" href="{u}{self.path}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1"><meta name="author" content="{self.t(SITE["name"])}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{self.t(SITE["name"])}"><meta property="og:locale" content="{"ar_IQ" if self.i else "en_US"}"><meta property="og:locale:alternate" content="{"en_US" if self.i else "ar_IQ"}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}{self.full}"><meta property="og:image" content="{u}{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}"><meta name="twitter:card" content="summary_large_image">''' if index else '<meta name="robots" content="noindex">'
        if graph: place += f'\n<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>'
        doc = f'''<!doctype html>
<html lang="{self.lang}" dir="{"rtl" if self.i else "ltr"}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{place}
<link rel="icon" href="{self.up}favicon.ico" sizes="48x48"><link rel="icon" href="{self.up}media/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{self.up}media/icon-180.png">
<link rel="preload" href="{self.up}fonts/Alexandria.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{self.up}fonts/IBMPlexSansArabic-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{self.up}site.css">
<script>{START}</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">{self.t(UI["skip"])}</a>
{INTRO if "start" in cls else ""}{body}
<script src="{self.up}site.js" defer></script>
</body></html>
'''
        out = ROOT / self.full / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc, encoding="utf-8")


def alt(p, pg):
    return f"{p['name'][pg.i]}: {p['line'][pg.i]}"


def cover(p, pg, home=False):
    c = p["cover"]
    if c["type"] == "phones":
        return f'<div class="phones n{len(c["imgs"])}">' + "".join(pg.img(x, alt(p, pg), "", home) for x in c["imgs"]) + "</div>"
    if c["type"] == "video":
        return pg.img("sigma/home", alt(p, pg)) if home else pg.video(c["src"], True)
    return pg.img(c["img"], alt(p, pg), "shot", home)


def small(pg, name):
    """A 500px copy for the strip, which shows its screens 250px wide: a third of the pixels to load and draw."""
    if pg.i: name = ARABIC.get(name, name)
    out = ROOT / "media/strip" / (name.replace("/", "-") + ".webp"); src = ROOT / "media" / (name + ".webp")
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        out.parent.mkdir(exist_ok=True); im = Image.open(src).convert("RGB")
        im.resize((500, im.height * 500 // im.width), Image.LANCZOS).save(out, quality=84, method=6)
    return pg.img("strip/" + out.stem, "", "", False)


def home(lang):
    pg = Page(lang, ""); t = pg.t
    strip = "".join(f'<a class="brand t-{p["theme"]}" href="{pg.to("work/" + p["slug"] + "/")}"><span class="pname">{t(p["name"])}</span>{small(pg, p["thumb"])}</a>' for p in PROJECTS)
    shapes = ["tall", "", "flip", "", "tall", "flip"]
    bands = ""
    for n, p in enumerate(PROJECTS):
        shape = shapes[n % len(shapes)]
        url = pg.to("work/" + p["slug"] + "/")
        dev = f'<p class="tagdev">{t(UI["indev"])}</p>' if p.get("indev") else ""
        bands += f'''<article class="brand t-{p["theme"]}"><div class="wrap proj {shape}">
<div class="txt"><div><h2 class="pname">{t(p["name"])}</h2><p class="line">{t(p["line"])}</p></div><div>{dev}<p>{t(p["summary"])}</p><a class="go" href="{url}">{t(UI["read"])}<span class="vh">: {t(p["name"])}</span></a></div></div>
<div class="pic"><a href="{url}" tabindex="-1" aria-hidden="true">{cover(p, pg, True)}</a></div></div></article>
'''
    old = "".join(f'<li><h3>{e(n)}</h3><p>{t(d)}' + (f' <a href="{u}">{t(UI["visit"])} {e(n)}</a>' if u else "") + "</p></li>" for n, d, u in EARLIER)
    skills = "".join(f'<li><h3>{t(h)}</h3><p dir="ltr">{e(x)}</p></li>' for h, x in SKILLS)
    asked = "".join(f"<li><h3>{t(q)}</h3><p>{t(a)}{links(ls, t)}</p></li>" for q, a, ls in ASKED)
    body = f'''{pg.header()}
<main id="main">
<section class="hello wrap"><h1>{t(SITE["headline"])}</h1><div><p>{t(SITE["intro"])}</p><p class="act"><a class="btn" href="mailto:{SITE["email"]}">{t(UI["mail"])}</a><a href="{pg.up}{CV}">{t(UI["cv"])}</a></p></div></section>
<nav class="strip" aria-label="{t(UI["work"])}">{strip}</nav>
<div id="work">{bands}</div>
<section class="plain wrap"><h2>{t(UI["earlier"])}</h2><ul class="old">{old}</ul></section>
<section class="story" id="about"><div class="bio"><figure>{pg.img("about/ahmad", SITE["name"][pg.i], "")}</figure><div class="say"><h2>{"".join(f"<span>{e(x.strip())}.</span> " for x in ABOUT_LINE[pg.i].split(".") if x.strip())}</h2><p>{t(ABOUT)}</p></div></div>
{timeline(t)}</section>
<section class="plain wrap tools"><h2>{t(UI["skills"])}</h2><ul>{skills}</ul></section>
<section class="plain wrap asked"><h2>{t(UI["asked"])}</h2><ul class="old">{asked}</ul></section>
</main>
<footer class="reach" id="contact"><div class="wrap"><div class="call"><h2>{t(UI["contact_h"])}</h2>
<p class="write"><a class="mail" dir="ltr" href="mailto:{SITE["email"]}">{SITE["email"]}</a><button type="button" class="copy" data-copy="{SITE["email"]}" data-done="{t(UI["copied"])}" hidden>{t(UI["copy"])}</button></p>
<p class="clock" hidden>{t(UI["clock"])} <time dir="ltr"></time></p></div>
<ul><li><a href="{SITE["linkedin"]}">LinkedIn</a></li><li><a href="{SITE["github"]}">GitHub</a></li><li><a href="{pg.up}{CV}">{t(UI["cv"])}</a></li><li><a href="{pg.up}{PDF}">{t(UI["pdf"])}</a></li></ul></div>
<div class="giant" aria-hidden="true">{pieces()}</div></footer>'''
    pg.write(SITE["title"][pg.i], SITE["description"][pg.i], body, cls="start", graph=about_me(pg))


def links(pairs, t):
    """Real product addresses after an answer."""
    return " " + t((", ", "، ")).join(f'<a href="{u}">{t(n)}</a>' for n, u in pairs) + "." if pairs else ""


def about_me(pg):
    """What search and answer engines read: who this is, where, and what he made. Facts from content.py only."""
    u = SITE["url"] + "/"; i = pg.i; iraq = {"@type": "Country", "name": ("Iraq", "العراق")[i], "identifier": "IQ"}
    me = {"@type": "Person", "@id": u + "#me", "name": SITE["name"][i], "alternateName": [SITE["name"][1 - i], "Ahmad Yousif Al-Zuhair"], "url": u, "image": u + "media/about/ahmad.webp", "email": "mailto:" + SITE["email"],
          "jobTitle": SITE["job"][i], "description": SITE["description"][i], "homeLocation": iraq, "address": {"@type": "PostalAddress", "addressCountry": "IQ"},
          "hasOccupation": {"@type": "Occupation", "name": SITE["job"][i], "occupationLocation": iraq, "skills": ", ".join(x for _, x in SKILLS)},
          "knowsLanguage": ["ar", "en"], "knowsAbout": [y for _, x in SKILLS for y in x.split(", ")],
          "alumniOf": [{"@type": "CollegeOrUniversity", "name": n} for n in ("Asia Pacific University of Technology & Innovation", "De Montfort University")], "sameAs": [SITE["linkedin"], SITE["github"]]}
    here = u + pg.full
    return [{"@type": "WebSite", "@id": u + "#site", "url": u, "name": SITE["name"][0], "alternateName": SITE["name"][1], "inLanguage": ["en", "ar"], "publisher": {"@id": u + "#me"}},
            {"@type": "ProfilePage", "@id": here, "url": here, "name": SITE["title"][i], "inLanguage": pg.lang, "isPartOf": {"@id": u + "#site"}, "mainEntity": {"@id": u + "#me"}}, me,
            {"@type": "ItemList", "name": UI["work"][i], "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": p["name"][i], "url": f"{here}work/{p['slug']}/"} for n, p in enumerate(PROJECTS)]}]


def about_project(p, pg):
    u = SITE["url"] + "/"; i = pg.i; here = u + pg.full; root = u + ("ar/" if i else "")
    work = {"@type": "CreativeWork", "@id": here + "#work", "name": p["name"][i], "headline": p["line"][i], "description": p["summary"][i], "inLanguage": pg.lang, "image": f"{u}media/og-{p['slug']}.jpg", "mainEntityOfPage": here,
            ("creator" if p["slug"] == "sigma-z-line" else "contributor"): {"@type": "Person", "@id": u + "#me", "name": SITE["name"][i], "url": u}, "sourceOrganization": {"@type": "Organization", "name": "Sigma Z Line", "url": "https://www.sigmaz-line.com"}}
    if p.get("url"): work["sameAs"] = p["url"]
    return [work, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": SITE["name"][i], "item": root}, {"@type": "ListItem", "position": 2, "name": p["name"][i], "item": here}]}]


def timeline(t):
    """Jobs and degrees as bars on one shared scale, so the overlap is visible."""
    total = (YEARS[1] - YEARS[0]) * 12
    pc = lambda m: f"{m / total * 100:.2f}%"
    ticks = "".join(f"<span>{y}</span>" for y in range(*YEARS))
    rows = "".join(f'<li{" class=study" if a == 0 else ""}><div class="job"><h3>{t(title)}</h3><p>{t(where)}</p></div><div class="lane"><i style="inset-inline-start:{pc(a)};width:{pc((b or total) - a)}"{"" if b else " class=on"}></i></div><div class="did"><time>{t(when)}</time><p>{t(did)}</p></div></li>' for (a, b), when, title, where, did in TIMELINE)
    return f'<div class="years wrap"><h2>{t(UI["years"])}</h2><div class="axis" aria-hidden="true">{ticks}</div><ol>{rows}</ol></div>'


def diagram(d, t):
    if not d: return ""
    k = d["kind"]
    if k == "swatches":
        dark = lambda c: sum(int(c[i:i + 2], 16) for i in (1, 3, 5)) < 380
        rows = "".join(f'<li style="background:{c};color:{"#fff" if dark(c) else "#101315"}">{n}<span>{c}</span></li>' for n, c in d["items"]); cls = "sw"
    else:
        rows = "".join(f"<li><h3>{t(h)}</h3><p>{t(b)}</p></li>" for h, b in d["items"]); cls = k
    return f'<section class="how wrap"><h2>{t(d["title"])}</h2><ol class="{cls}">{rows}</ol></section>'


def case(lang, n):
    p, nx = PROJECTS[n], PROJECTS[(n + 1) % len(PROJECTS)]
    pg = Page(lang, f"work/{p['slug']}/"); t = pg.t
    mark = '<gard-logo state="boot" role="img" aria-label="G.A.R.D"></gard-logo>' if p["logo"] == "gard" else f'<p class="pname">{t(p["name"])}</p>'
    facts = [("status", t(p["status"])), ("since", t(p["since"])), ("platforms", t(p["platforms"])), ("stack", f'<bdi>{e(p["stack"])}</bdi>')]
    facts = [("by", "Sigma Z Line")] + list(facts)
    dl = "".join(f"<dt>{t(UI[k])}</dt><dd>{v}</dd>" for k, v in facts if v)
    if p.get("url"):
        host = p["url"].split("//")[1].replace("www.", "")
        dl += f'<dt>{t(UI["visit"])}</dt><dd><a href="{p["url"]}" dir="ltr">{host}</a></dd>'
    feats = ""
    for f in p["features"]:
        ph = "phones" in f
        pic = f'<div class="phones n{len(f["phones"])}">' + "".join(pg.img(x, f["h"][pg.i], "") for x in f["phones"]) + "</div>" if ph else pg.img(f["wide"], f["h"][pg.i])
        feats += f'<section class="feat wrap{" ph" if ph else ""}"><h2>{t(f["h"])}</h2><p>{t(f["p"])}</p><figure>{pic}</figure></section>\n'
    films = "".join(f'<figure{" class=w" if f.get("wide") else ""}>{pg.video(f["src"])}<figcaption>{t(f["cap"])}</figcaption></figure>' for f in (p.get("film"), p.get("film2")) if f)
    films = f'<section class="brand t-{p["theme"]}"><div class="films wrap">{films}</div></section>' if films else ""
    dg = diagram(p["diagram"], t)
    if dg and p["diagram"]["kind"] != "swatches": dg = f'<div class="brand t-{p["theme"]}">{dg}</div>'
    body = f'''<div class="brand t-{p["theme"]}">{pg.header()}
<section id="main" class="open wrap">{mark}<h1>{t(p["line"])}</h1><p>{t(p["summary"])}</p></section>
<div class="cover wrap">{cover(p, pg)}</div></div>
<section class="facts wrap"><div class="why"><h2>{t(p["why"][0])}</h2><p>{t(p["why"][1])}</p><h2>{t(UI["role"])}</h2><p>{t(p["role"])}</p></div><dl>{dl}</dl></section>
{dg}
{feats}{films}
<a class="nextp brand t-{nx["theme"]}" href="{pg.to("work/" + nx["slug"] + "/")}"><div class="wrap"><span>{t(UI["next"])}</span><strong class="pname">{t(nx["name"])}</strong></div></a>
<footer class="foot wrap"><a href="{pg.to("#work")}">{t(UI["back"])}</a><a href="mailto:{SITE["email"]}" dir="ltr">{SITE["email"]}</a></footer>'''
    if p["logo"] == "gard": body += f'<script src="{pg.media("gard/gard-anim.js")}" defer></script>'
    pg.write(f"{p['name'][pg.i]}{', ' if not pg.i else '، '}{p['kind'][pg.i]} | {SITE['name'][pg.i]}", p["summary"][pg.i], body, f"media/og-{p['slug']}.jpg", "case", about_project(p, pg))


def previews():
    """The 1200x630 pictures LinkedIn, WhatsApp and Slack show for a shared link."""
    theme = {"gard": "#05070f", "taalomy": "#2b69dd", "lecturer": "#1b1c1e", "igaim": "#35131b", "sigma": "#d3dee5", "igcenter": "#1d5554"}
    shot = lambda n: Image.open(ROOT / "media" / (n + ".webp")).convert("RGB")
    sheet = Image.new("RGB", (1200, 630))
    for n, p in enumerate(PROJECTS):
        sheet.paste(theme[p["theme"]], (n * 200, 0, n * 200 + 200, 630))
        im = shot(p["thumb"]); im = im.resize((176, im.height * 176 // im.width)); sheet.paste(im, (n * 200 + 12, 120 if n % 2 else 190))
        c = p["cover"]; one = Image.new("RGB", (1200, 630), theme[p["theme"]])
        if c["type"] == "phones":
            for k, x in enumerate(c["imgs"][:3]):
                im = shot(x); im = im.resize((300, im.height * 300 // im.width)); one.paste(im, (120 + k * 330, 110 if k == 1 else 60))
        else:
            im = shot(c["img"] if c["type"] == "wide" else "sigma/home"); im = im.resize((1040, im.height * 1040 // im.width)); one.paste(im, (80, 70))
        one.save(ROOT / f"media/og-{p['slug']}.jpg", quality=86)
    sheet.save(ROOT / "media/og.jpg", quality=86)


def missing():
    pg = Page("en", "")
    pg.write(UI["notfound"][0], "", f'''{pg.header()}<main id="main" class="hello wrap"><h1>{UI["notfound"][0]}</h1><div><p lang="ar" dir="rtl">{UI["notfound"][1]}</p><p class="act"><a class="btn" href="/">{UI["back"][0]}</a></p></div></main>''', index=False)
    f = ROOT / "index.html"; doc = f.read_text(encoding="utf-8")
    doc = doc.replace('href="./', 'href="/')
    for a in ('href="', 'src="'):
        for x in ("site.", "fonts/", "media/", "favicon.ico", "ar/", "Ahmad"): doc = doc.replace(a + x, a + "/" + x)
    (ROOT / "404.html").write_text(doc, encoding="utf-8")


def extras():
    u = SITE["url"] + "/"
    paths = [""] + [f"work/{p['slug']}/" for p in PROJECTS]
    day = datetime.date.fromtimestamp((ROOT / "src/content.py").stat().st_mtime).isoformat()
    alt = lambda x: "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}{l}{x}"/>' for h, l in (("en", ""), ("ar", "ar/"), ("ar-IQ", "ar/"), ("x-default", "")))
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(f"<url><loc>{u}{l}{x}</loc><lastmod>{day}</lastmod>{alt(x)}</url>\n" for x in paths for l in ("", "ar/")) + "</urlset>\n")
    (ROOT / "llms.txt").write_text(plain_text(u), encoding="utf-8")
    css = (ROOT / "src/site.css").read_text(encoding="utf-8")
    (ROOT / "site.css").write_text(css + "\n.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}\n", encoding="utf-8")
    (ROOT / "site.js").write_text((ROOT / "src/site.js").read_text(encoding="utf-8"), encoding="utf-8")
    icons()


def plain_text(u):
    """llms.txt: the same facts as the pages, as plain text for assistants that look for it."""
    out = [f"# {SITE['name'][0]} ({SITE['name'][1]})", "", f"> {SITE['job'][0]} based in Iraq. {SITE['job'][1]} في العراق.", "", SITE["intro"][0], "", SITE["intro"][1], "", "## Projects", ""]
    out += [f"- [{p['name'][0]}]({u}work/{p['slug']}/): {p['summary'][0]}" for p in PROJECTS]
    out += ["", "## المشاريع بالعربية", ""] + [f"- [{p['name'][1]}]({u}ar/work/{p['slug']}/): {p['summary'][1]}" for p in PROJECTS]
    out += ["", "## Questions", ""] + [f"- {q[k]} {a[k]}" + (" " + ", ".join(f"[{n[k]}]({x})" for n, x in ls) if ls else "") for k in (0, 1) for q, a, ls in ASKED]
    out += ["", "## Contact", "", f"- Email: {SITE['email']}", f"- LinkedIn: {SITE['linkedin']}", f"- GitHub: {SITE['github']}", f"- CV: {u}{CV}", ""]
    return "\n".join(out)


def icons():
    """The logo on its dark tile: browser tab, search results and phone home screen."""
    w, h = BOX; side = 1060
    (ROOT / "media/favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}"><rect width="{side}" height="{side}" rx="150" fill="{NIGHT}"/><g fill="{CREAM}" transform="translate({(side - w) / 2} {(side - h) / 2})">' + "".join(f'<path d="{d}"/>' for d in PARTS.values()) + "</g></svg>")
    mark = Image.open(ROOT / "src/logo.png").convert("L")           # the original artwork, as a mask
    big = Image.new("RGB", (side, side), NIGHT); big.paste(CREAM, ((side - mark.width) // 2, (side - mark.height) // 2), mark)
    for n in (180, 512): big.resize((n, n), Image.LANCZOS).save(ROOT / f"media/icon-{n}.png", optimize=True)
    tile = Image.new("L", (side, side), 0); ImageDraw.Draw(tile).rounded_rectangle((0, 0, side - 1, side - 1), 150, 255)
    tab = big.convert("RGBA"); tab.putalpha(tile)
    tab.resize((96, 96), Image.LANCZOS).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


if __name__ == "__main__":
    previews(); missing()
    for lang in ("en", "ar"):
        home(lang)
        for n in range(len(PROJECTS)): case(lang, n)
    extras()
    if (ROOT / "src/printbook.py").exists():
        import printbook; printbook.build()
    print("built", len(PROJECTS), "projects in 2 languages")
    if MISSING: print("missing images:", ", ".join(sorted(MISSING)))

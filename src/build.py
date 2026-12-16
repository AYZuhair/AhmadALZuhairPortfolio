#!/usr/bin/env python3
"""Builds the site (English at /, Arabic at /ar/) and src/print.html for the PDF.

    python3 src/build.py          write the pages
    node src/pdf.mjs              turn src/print.html into the PDF
"""
import html, json, pathlib, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import *

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = "Ahmad-AL-Zuhair-Portfolio.pdf"
CV = "Ahmad-Al-Zuhair-CV.pdf"
MISSING = set()
# Screens swapped on the Arabic pages.
ARABIC = {**{f"taalomy/glass-{n}": f"taalomy/glass-{n}-ar" for n in "home timetable attendance messages chat profile-light id".split()}, "taalomy/student-home": "taalomy/student-home-ar", "igaim/home": "igaim/home-ar", "igaim/home-ar": "igaim/home"}
e = html.escape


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
        return self.up + ("ar/" if ar else "") + path + "index.html" + ("#" + frag if frag else "")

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
        return f'''<header class="top wrap"><a class="me" href="{self.to()}">{self.t(SITE["name"])}</a>
<a href="{self.to("#work")}">{self.t(UI["work"])}</a><a href="{self.to("#about")}">{self.t(UI["about"])}</a><a href="{self.to("#contact")}">{self.t(UI["contact"])}</a>
<a href="{self.up}{PDF}">{self.t(UI["pdf"])}</a><a href="{self.to(self.path, other)}" lang="{other}" hreflang="{other}">{self.t(UI["lang"])}</a></header>'''

    def write(self, title, desc, body, image="media/og.jpg", cls="", head=""):
        u = SITE["url"] + "/"
        doc = f'''<!doctype html>
<html lang="{self.lang}" dir="{"rtl" if self.i else "ltr"}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{u}{self.full}">
<link rel="alternate" hreflang="en" href="{u}{self.path}"><link rel="alternate" hreflang="ar" href="{u}ar/{self.path}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{u}{image}"><meta property="og:url" content="{u}{self.full}"><meta name="twitter:card" content="summary_large_image">{head}
<link rel="icon" href="{self.up}media/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{self.up}fonts/Alexandria.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{self.up}site.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">{self.t(UI["skip"])}</a>
{body}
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


def home(lang):
    pg = Page(lang, ""); t = pg.t
    strip = "".join(f'<a class="brand t-{p["theme"]}" href="{pg.to("work/" + p["slug"] + "/")}"><span class="pname">{t(p["name"])}</span>{pg.img(p["thumb"], "", "", False)}</a>' for p in PROJECTS)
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
    body = f'''{pg.header()}
<main id="main">
<section class="hello wrap"><h1>{t(SITE["headline"])}</h1><div><p>{t(SITE["intro"])}</p><p class="act"><a class="btn" href="mailto:{SITE["email"]}">{t(UI["mail"])}</a><a href="{pg.up}{CV}">{t(UI["cv"])}</a></p></div></section>
<nav class="strip" aria-label="{t(UI["work"])}">{strip}</nav>
<div id="work">{bands}</div>
<section class="plain wrap"><h2>{t(UI["earlier"])}</h2><ul class="old">{old}</ul></section>
<section class="story" id="about"><div class="bio"><figure>{pg.img("about/ahmad", SITE["name"][pg.i], "")}</figure><div class="say"><h2>{"".join(f"<span>{e(x.strip())}.</span> " for x in ABOUT_LINE[pg.i].split(".") if x.strip())}</h2><p>{t(ABOUT)}</p></div></div>
{timeline(t)}</section>
<section class="plain wrap tools"><h2>{t(UI["skills"])}</h2><ul>{skills}</ul></section>
</main>
<footer class="reach" id="contact"><div class="wrap"><h2>{t(UI["contact_h"])}</h2><a class="mail" dir="ltr" href="mailto:{SITE["email"]}">{SITE["email"]}</a>
<ul><li><a href="{SITE["linkedin"]}">LinkedIn</a></li><li><a href="{SITE["github"]}">GitHub</a></li><li><a href="{pg.up}{CV}">{t(UI["cv"])}</a></li><li><a href="{pg.up}{PDF}">{t(UI["pdf"])}</a></li></ul></div></footer>'''
    me = {"@context": "https://schema.org", "@type": "Person", "name": SITE["name"][0], "alternateName": SITE["name"][1], "url": SITE["url"], "email": SITE["email"],
          "jobTitle": "Full Stack Developer", "worksFor": {"@type": "Organization", "name": "Sigma Z Line", "url": "https://sigmaz-line.com"},
          "address": {"@type": "PostalAddress", "addressCountry": "IQ"}, "knowsLanguage": ["ar", "en"], "sameAs": [SITE["linkedin"], SITE["github"]]}
    pg.write(SITE["title"][pg.i], SITE["description"][pg.i], body, head=f'<script type="application/ld+json">{json.dumps(me, ensure_ascii=False)}</script>')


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
    pg.write(f"{p['name'][pg.i]} | {SITE['name'][pg.i]}", p["summary"][pg.i], body, f"media/og-{p['slug']}.jpg", "case")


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
    pg.write(UI["notfound"][0], "", f'''{pg.header()}<main id="main" class="hello wrap"><h1>{UI["notfound"][0]}</h1><div><p lang="ar" dir="rtl">{UI["notfound"][1]}</p><p class="act"><a class="btn" href="/index.html">{UI["back"][0]}</a></p></div></main>''')
    f = ROOT / "index.html"; doc = f.read_text(encoding="utf-8")
    for a in ('href="', 'src="'):
        for x in ("site.", "fonts/", "media/", "index.html", "ar/", "Ahmad"): doc = doc.replace(a + x, a + "/" + x)
    (ROOT / "404.html").write_text(doc.replace("<head>", '<head><meta name="robots" content="noindex">'), encoding="utf-8")


def extras():
    u = SITE["url"] + "/"
    paths = [""] + [f"work/{p['slug']}/" for p in PROJECTS]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}{l}{x}</loc></url>\n" for x in paths for l in ("", "ar/")) + "</urlset>\n")
    css = (ROOT / "src/site.css").read_text(encoding="utf-8")
    (ROOT / "site.css").write_text(css + "\n.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}\n", encoding="utf-8")
    (ROOT / "site.js").write_text((ROOT / "src/site.js").read_text(encoding="utf-8"), encoding="utf-8")
    (ROOT / "media/favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#111214"/><path d="M6 25 14.5 7h3L26 25h-4l-1.7-4h-8.6L10 25zm7.2-7.4h5.6L16 11z" fill="#fff"/></svg>')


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

"""The PDF, as 16:9 pages of HTML built from the same content as the site."""
import html, pathlib
from content import *
import build as site

e = html.escape
M = "../media/"


def img(name, cls=""): 
    w, h = site.size(name + ".webp")
    return f'<img class="{cls}" src="{M}{name}.webp" width="{w}" height="{h}" alt="">'


def page(inner, cls="", foot=""):
    return f'<section class="pg {cls}">{inner}{f"<footer>{foot}</footer>" if foot else ""}</section>'


def phones(names): return '<div class="ph">' + "".join(img(n) for n in names) + "</div>"


def project(p):
    th = "brand t-" + p["theme"]; n = e(p["name"][0]); c = p["cover"]
    pic = phones(c["imgs"]) if c["type"] == "phones" else img(c.get("img", "sigma/home"), "bleed")
    out = [page(f'<div class="l"><p class="pname">{n}</p><h1>{e(p["line"][0])}</h1><p class="sum">{e(p["summary"][0])}</p></div><div class="r {c["type"]}">{pic}</div>', th + " open")]
    facts = [(UI["status"][0], e(p["status"][0])), (UI["since"][0], e(p["since"][0])), (UI["platforms"][0], e(p["platforms"][0])), (UI["stack"][0], e(p["stack"]))]
    if p.get("url"): facts.append((UI["visit"][0], f'<a href="{p["url"]}">{p["url"].split("//")[1].replace("www.", "")}</a>'))
    facts = [(UI["by"][0], "Sigma Z Line")] + list(facts)
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts if v)
    d = p["diagram"]; dg = ""
    if d and d["kind"] == "swatches":
        dark = lambda c: sum(int(c[i:i + 2], 16) for i in (1, 3, 5)) < 380
        dg = '<ol class="sw">' + "".join(f'<li style="background:{c};color:{"#fff" if dark(c) else "#101315"}">{a}<span>{c}</span></li>' for a, c in d["items"]) + "</ol>"
    elif d:
        dg = f'<ol class="{d["kind"]}">' + "".join(f"<li><h3>{e(h[0])}</h3><p>{e(b[0])}</p></li>" for h, b in d["items"]) + "</ol>"
    if dg: dg = f'<div class="dg{"" if d["kind"] == "swatches" else " brand t-" + p["theme"]}"><h2>{e(d["title"][0])}</h2>{dg}</div>'
    out.append(page(f'<div class="two"><div><h2>{e(p["why"][0][0])}</h2><p>{e(p["why"][1][0])}</p></div><div><h2>{UI["role"][0]}</h2><p>{e(p["role"][0])}</p></div><dl>{dl}</dl></div>{dg}', "facts" + ("" if dg else " nodg"), n))
    feats = p["features"]
    for f in feats:
        ph = "phones" in f
        pic = phones(f["phones"]) if ph else img(f["wide"], "wide")
        out.append(page(f'<div class="ft"><h2>{e(f["h"][0])}</h2><p>{e(f["p"][0])}</p></div><div class="fp">{pic}</div>', "feat" + (" phs" if ph else ""), n))
    return "".join(out)


def build():
    cover = page(f'<h1>{e(SITE["name"][0])}</h1><p>Full stack and AI developer, Iraq</p><div class="strip">' + "".join(f'<div class="brand t-{p["theme"]}"><span class="pname">{e(p["name"][0])}</span>{img(p["thumb"])}</div>' for p in PROJECTS) + "</div>", "cov")
    from build import timeline
    en = lambda pair: e(pair[0])
    lines = "".join(f"<span>{e(x.strip())}.</span>" for x in ABOUT_LINE[0].split(".") if x.strip())
    about = page(f'{img("about/ahmad", "me-photo")}<div class="say"><h2>{lines}</h2><p>{e(ABOUT[0])}</p></div>', "story about") + page(timeline(en), "story when")
    old = "".join(f'<li><b>{e(n)}</b><p>{e(d[0])}' + (f' <a href="{u}">{u.split("//")[1]}</a>' if u else "") + "</p></li>" for n, d, u in EARLIER)
    sk = "".join(f"<li><b>{e(h[0])}</b><p>{e(s)}</p></li>" for h, s in SKILLS)
    last = page(f'<div><h2>{UI["earlier"][0]}</h2><ul>{old}</ul></div><div><h2>{UI["skills"][0]}</h2><ul>{sk}</ul></div>', "lists")
    end = page(f'<h1>{UI["contact_h"][0]}</h1><p><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p><p class="sm"><a href="{SITE["linkedin"]}">linkedin.com/in/a-zuhair</a><a href="{SITE["github"]}">github.com/AYZuhair</a></p>', "end")
    (pathlib.Path(__file__).parent / "print.html").write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(SITE["name"][0])}: portfolio</title><link rel="stylesheet" href="../site.css"><link rel="stylesheet" href="print.css"></head><body>{cover}{about}{"".join(project(p) for p in PROJECTS)}{last}{end}</body></html>', encoding="utf-8")

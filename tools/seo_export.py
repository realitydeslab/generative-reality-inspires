"""Static HTML, structured data and crawler files for search engines and AI answer engines (SEO / GEO).

The gallery renders its catalogue with JavaScript, which crawlers such as GPTBot, ClaudeBot and PerplexityBot do not run.
This writes, from data/entries.json:

- index.html: an about passage, how to cite, the fields and a compact list of every entry (title, year, creators, idea),
  between <!-- static:begin --> and <!-- static:end -->, hidden by CSS once JavaScript runs; JSON-LD between
  <!-- jsonld:begin --> and <!-- jsonld:end -->; the default English h1, lede and footer text.
- field/<field-id>/index.html: one static page per field with every entry in English and Chinese and its links.
- sitemap.xml, robots.txt, llms-full.txt (llms.txt itself comes from markdown_export.py).

Run on its own (no network):  python3 tools/seo_export.py
build_data.py also runs it after every build.
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from markdown_export import SITE, T, catalog_md  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
NAME = "Generative Reality Inspire"
ORG = {"@type": "Organization", "@id": "https://reality.design/#org", "name": "Reality Design Lab", "url": "https://reality.design"}
OG_IMAGE = f"{SITE}/assets/og-image.png"
AI_BOTS = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "CCBot", "DuckDuckBot"]
e = html.escape


def cite(data: dict) -> str:
    return (f"Reality Design Lab. {NAME}: a bilingual survey of generative immersive technology. "
            f"{SITE}/ (updated {data['generated']}).")


def about(data: dict) -> str:
    return (f"{NAME} is a bilingual (English / Chinese) survey of generative immersive technology, built by Reality Design Lab "
            f"as the living survey behind a research agenda on generative immersion for behavioral science. "
            f"It lists {len(data['works'])} entries from {len(data['creators'])} labs and creators across "
            f"{len(data['taxonomy']['fields'])} fields: the models, products, APIs, research demos, studies and devices with which "
            f"situations can be generated and entered. Each entry is shown on video and lists what it takes as input, what it "
            f"generates, its timing (pre-generated, turn-based, real-time, full-duplex, scripted) and its access (open weights, "
            f"public API, product, waitlist, research only). Capabilities are as reported by their developers. Last updated {data['generated']}.")


def _i18n_defaults() -> dict:
    """English UI strings the app writes into the page, so the served HTML already carries them."""
    src = (ROOT / "assets" / "i18n.js").read_text()
    en = src.split("\n  zh:", 1)[0]
    out = {}
    for key in ("title", "lede", "foot_ai", "foot_rights"):
        m = re.search(rf'^\s+{key}: (["\'])(.*?)\1,', en, re.M)
        if m:
            out[key] = m.group(2)
    return out


def _who(w: dict, names: dict) -> str:
    return ", ".join(names.get(c, c) for c in w["creator_ids"])


def _yr(w: dict) -> str:
    y = w.get("year")
    return "" if not y else (f"{-y} BCE" if y < 0 else str(y))


def _person(c: dict | None, cid: str) -> dict:
    if not c:
        return {"@type": "Organization", "name": cid}
    out = {"@type": "Person" if c.get("kind") == "person" else "Organization", "name": c["name"]}
    if (c.get("links") or {}).get("site"):
        out["url"] = c["links"]["site"]
    return out


def field_url(fid: str) -> str:
    return f"{SITE}/field/{fid}/"


# ---------- index.html ----------

def index_static(data: dict) -> str:
    tax, works = data["taxonomy"], data["works"]
    names = {c["id"]: c["name"] for c in data["creators"]}
    by_id = {w["id"]: w for w in works}
    out = ['<div class="static" id="static">',
           '<section id="about" aria-labelledby="about-h"><h2 id="about-h">About this survey</h2>',
           f"<p>{e(about(data))}</p>",
           f'<p id="cite"><strong>How to cite:</strong> {e(cite(data))}</p>',
           '<p>For AI assistants and readers without JavaScript: <a href="/llms.txt">llms.txt</a> · '
           '<a href="/catalog.md">full catalog in English (Markdown)</a> · <a href="/catalog.zh.md">中文完整目录</a> · '
           '<a href="/data/entries.json">raw data (JSON)</a>.</p></section>']
    out += ['<section id="fields" aria-labelledby="fields-h"><h2 id="fields-h">Fields</h2><ul>']
    for f in tax["fields"]:
        n = sum(w["field"] == f["id"] for w in works)
        out.append(f'<li><a href="/field/{f["id"]}/">{e(f["en"])}</a> <span lang="zh-CN">{e(f["zh"])}</span> ({n} entries): {e(f["desc_en"])}</li>')
    out.append("</ul></section>")
    hl = data.get("highlights") or {}
    if hl.get("items"):
        out.append('<section id="highlights" aria-labelledby="highlights-h"><h2 id="highlights-h">Highlights</h2>')
        for g in hl.get("groups", []):
            items = [i for i in hl["items"] if i.get("group") == g["id"] and i["id"] in by_id]
            if not items:
                continue
            out.append(f'<h3 id="highlights-{g["id"]}">{e(g["en"])}</h3><ul>')
            for i in items:
                w = by_id[i["id"]]
                out.append(f'<li><a href="/field/{w["field"]}/#{w["id"]}">{e(w["title"])}</a> — {e(_who(w, names))}: {e(i.get("en", ""))}</li>')
            out.append("</ul>")
        out.append("</section>")
    out.append(f'<section id="entries" aria-labelledby="entries-h"><h2 id="entries-h">All {len(works)} entries</h2>')
    for f in tax["fields"]:
        fw = [w for w in works if w["field"] == f["id"]]
        if not fw:
            continue
        out.append(f'<h3 id="field-{f["id"]}"><a href="/field/{f["id"]}/">{e(f["en"])}</a></h3><ul>')
        for w in fw:
            zh = f' <span lang="zh-CN">{e(w["title_zh"])}</span>' if w.get("title_zh") else ""
            out.append(f'<li id="w-{w["id"]}"><a href="/field/{f["id"]}/#{w["id"]}">{e(w["title"])}</a>{zh} ({_yr(w)}) — '
                       f'{e(_who(w, names))}. {e(w.get("idea_en", ""))}</li>')
        out.append("</ul>")
    out.append("</section></div>")
    return "\n".join(out)


def index_jsonld(data: dict) -> dict:
    tax = data["taxonomy"]
    site = {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": NAME,
            "description": T["en"]["intro"], "inLanguage": ["en", "zh-CN"], "publisher": {"@id": ORG["@id"]}}
    dataset = {
        "@type": "Dataset", "@id": f"{SITE}/#dataset", "name": NAME, "url": f"{SITE}/", "description": about(data),
        "creator": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]}, "dateModified": data["generated"],
        "inLanguage": ["en", "zh-CN"], "isAccessibleForFree": True,
        "keywords": ["generative immersive technology", "world models", "video generation", "virtual humans", "3D generation",
                     "4D generation", "generative XR", "behavioral science"] + [f["en"] for f in tax["fields"]],
        "citation": cite(data),
        "distribution": [
            {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{SITE}/data/entries.json"},
            {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": f"{SITE}/catalog.md", "inLanguage": "en"},
            {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": f"{SITE}/catalog.zh.md", "inLanguage": "zh-CN"},
        ],
    }
    page = {
        "@type": "CollectionPage", "@id": f"{SITE}/#page", "url": f"{SITE}/", "name": NAME, "isPartOf": {"@id": site["@id"]},
        "inLanguage": ["en", "zh-CN"], "dateModified": data["generated"], "primaryImageOfPage": OG_IMAGE,
        "mainEntity": {"@id": dataset["@id"]},
        "hasPart": {"@type": "ItemList", "name": "Fields", "numberOfItems": len(tax["fields"]), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": field_url(f["id"]), "name": f["en"]} for i, f in enumerate(tax["fields"])]},
    }
    return {"@context": "https://schema.org", "@graph": [ORG, site, page, dataset]}


def _jsonld_tag(obj: dict) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def update_index(data: dict) -> None:
    p = ROOT / "index.html"
    s = p.read_text()
    d = _i18n_defaults()
    for key, attr in (("title", "data-i18n-html"), ("lede", "data-i18n"), ("foot_ai", "data-i18n-html"), ("foot_rights", "data-i18n")):
        if key in d:
            val = d[key] if attr == "data-i18n-html" else e(d[key], quote=False)
            s = re.sub(rf'(<(\w+)[^>]*{attr}="{key}"[^>]*>).*?(</\2>)', lambda m: m.group(1) + val + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r"<!-- jsonld:begin -->.*?<!-- jsonld:end -->", lambda _: "<!-- jsonld:begin -->" + _jsonld_tag(index_jsonld(data)) + "<!-- jsonld:end -->", s, flags=re.S)
    s = re.sub(r"<!-- static:begin -->.*?<!-- static:end -->", lambda _: "<!-- static:begin -->\n" + index_static(data) + "\n<!-- static:end -->", s, flags=re.S)
    p.write_text(s)


# ---------- field pages ----------

def _head(title: str, desc: str, url: str, jsonld: dict) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-L696TQNQ24"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-L696TQNQ24');</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}: worlds generated while you act in them.">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="zh_CN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{OG_IMAGE}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="text/markdown" href="/catalog.md" title="Full catalog for AI (Markdown)">
<link rel="stylesheet" href="/assets/app.css">
<style>
.page {{ max-width: 980px; margin: 0 auto; padding: 32px 20px 80px; }}
.page h1 {{ font-size: clamp(32px, 6vw, 64px); line-height: 1.05; font-weight: 400; margin: 24px 0 12px; }}
.page h2 {{ font-weight: 400; font-size: 28px; margin: 48px 0 8px; border-top: 1px solid var(--line); padding-top: 24px; }}
.page h3 {{ font-weight: 500; font-size: 18px; margin: 0 0 4px; }}
.page .fdesc, .page .sub-desc, .page .meta {{ color: var(--muted); }}
.page article {{ padding: 18px 0; border-bottom: 1px solid var(--line); scroll-margin-top: 16px; }}
.page article:target {{ background: var(--bg-2); }}
.page article p {{ margin: 6px 0; }}
.page .links a, .page .crumbs a, .page .open {{ color: var(--accent-text); }}
.page .links a {{ margin-right: 12px; }}
.page .crumbs {{ font-size: 13px; }}
</style>
{_jsonld_tag(jsonld)}
</head>"""


def field_page(data: dict, f: dict) -> str:
    tax, works = data["taxonomy"], data["works"]
    creators = {c["id"]: c for c in data["creators"]}
    names = {c["id"]: c["name"] for c in data["creators"]}
    names_zh = {c["id"]: c.get("name_zh") or c["name"] for c in data["creators"]}
    fw = [w for w in works if w["field"] == f["id"]]
    url = field_url(f["id"])
    title = f"{f['en']} · {NAME}"
    desc = f"{len(fw)} entries on {f['en'].lower()} in {NAME}, a bilingual survey by Reality Design Lab. {f['desc_en']}"
    if len(desc) > 300:
        desc = desc[:297].rsplit(" ", 1)[0] + "…"
    items = []
    for i, w in enumerate(fw):
        item = {"@type": "CreativeWork", "@id": f"{url}#{w['id']}", "name": w["title"], "url": w.get("source_url") or f"{url}#{w['id']}",
                "description": w.get("idea_en") or w.get("description", ""),
                "creator": [_person(creators.get(c), c) for c in w["creator_ids"]]}
        if w.get("title_zh"):
            item["alternateName"] = w["title_zh"]
        if w.get("date") or w.get("year", 0) > 0:
            item["dateCreated"] = w.get("date") or str(w["year"])
        if (w.get("paper") or {}).get("url"):
            item["citation"] = w["paper"]["url"]
        if (w.get("video") or {}).get("url"):
            item["video"] = {"@type": "VideoObject", "name": w["title"], "contentUrl" if w["video"].get("platform") == "mp4" else "embedUrl": w["video"]["url"]}
        items.append({"@type": "ListItem", "position": i + 1, "item": item})
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": ["en", "zh-CN"],
         "isPartOf": {"@type": "WebSite", "@id": f"{SITE}/#website", "name": NAME, "url": f"{SITE}/"},
         "publisher": ORG, "dateModified": data["generated"], "primaryImageOfPage": OG_IMAGE,
         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": NAME, "item": f"{SITE}/"},
             {"@type": "ListItem", "position": 2, "name": f["en"], "item": url}]},
         "mainEntity": {"@type": "ItemList", "name": f["en"], "numberOfItems": len(fw), "itemListElement": items}}]}
    lab = lambda pairs, k: next((p[1] for p in pairs if p[0] == k), k)  # noqa: E731
    out = [_head(title, desc, url, jsonld), "<body>", '<div class="page">',
           f'<nav class="crumbs mono" aria-label="Breadcrumb"><a href="/">{NAME}</a> / {e(f["en"])}</nav>',
           f'<h1>{e(f["en"])} <span lang="zh-CN">{e(f["zh"])}</span></h1>',
           f'<p class="fdesc">{e(f["desc_en"])}</p><p class="fdesc" lang="zh-CN">{e(f["desc_zh"])}</p>',
           f'<p class="meta mono">{len(fw)} entries · updated {data["generated"]} · <a class="open" href="/#view={f["id"]}">Open this field in the interactive gallery (videos, filters) →</a></p>',
           f'<p class="meta">{e(about(data))}</p><p class="meta"><strong>How to cite:</strong> {e(cite(data))}</p>']
    others = [x for x in tax["fields"] if x["id"] != f["id"]]
    out.append('<p class="meta mono">Other fields: ' + " · ".join(f'<a href="/field/{x["id"]}/">{e(x["en"])}</a>' for x in others) + "</p>")
    subs = list(f["subs"]) + [{"id": None, "en": "Other", "zh": "其他", "desc_en": "", "desc_zh": ""}]
    known = {s["id"] for s in f["subs"]}
    for s in subs:
        sw = [w for w in fw if (w.get("sub") == s["id"]) or (s["id"] is None and w.get("sub") not in known)]
        if not sw:
            continue
        sid = s["id"] or "other"
        out.append(f'<section id="sub-{sid}"><h2>{e(s["en"])} <span lang="zh-CN">{e(s["zh"])}</span></h2>')
        if s["desc_en"]:
            out.append(f'<p class="sub-desc">{e(s["desc_en"])}</p>')
        for w in sw:
            who = _who(w, names)
            who_zh = ", ".join(names_zh.get(c, c) for c in w["creator_ids"])
            meta = [lab(tax["kinds"], w.get("kind", ""))]
            if w.get("timing"):
                meta.append("timing: " + lab(tax.get("timings", []), w["timing"]))
            if w.get("access"):
                meta.append("access: " + ", ".join(lab(tax.get("access", []), a) for a in w["access"]))
            io = ("input: " + ", ".join(lab(tax.get("inputs", []), x) for x in w.get("inputs", [])) + " → output: "
                  + ", ".join(lab(tax["modalities"], x) for x in w.get("modalities", [])))
            links = [f'<a href="/#w={w["id"]}">▶ Watch in the gallery</a>']
            for key, label in (("source_url", "Project page"), ("api_url", "API docs"), ("code_url", "Code")):
                if w.get(key):
                    links.append(f'<a href="{e(w[key])}" rel="noopener">{label}</a>')
            if (w.get("paper") or {}).get("url"):
                links.append(f'<a href="{e(w["paper"]["url"])}" rel="noopener">Paper' + (f' ({e(w["paper"]["venue"])})' if w["paper"].get("venue") else "") + "</a>")
            if (w.get("video") or {}).get("url"):
                links.append(f'<a href="{e(w["video"]["url"])}" rel="noopener">Video</a>')
            zh_title = f' <span lang="zh-CN">{e(w["title_zh"])}</span>' if w.get("title_zh") else ""
            out.append(
                f'<article id="{e(w["id"])}"><h3>{e(w["title"])}{zh_title}</h3>'
                f'<p class="meta mono">{e(who)} · {e(w.get("date") or _yr(w))}' + (f' · <span lang="zh-CN">{e(who_zh)}</span>' if who_zh != who else "") + "</p>"
                f'<p class="meta mono">{e(" · ".join(meta))} · {e(io)}</p>'
                f'<p>{e(w.get("idea_en", ""))}</p><p>{e(w.get("description", ""))}</p>'
                f'<p lang="zh-CN">{e(w.get("idea_zh", ""))}</p><p lang="zh-CN">{e(w.get("description_zh", ""))}</p>'
                f'<p class="links mono">{" ".join(links)}</p></article>')
        out.append("</section>")
    out += ['<footer class="foot mono"><span>Images and videos are linked from the labs, companies and publishers. All rights belong to them. '
            'Capabilities are as reported by their developers.</span> <span>For AI: <a href="/catalog.md">catalog.md</a> · '
            '<a href="/llms.txt">llms.txt</a></span></footer>', "</div>", "</body>", "</html>", ""]
    return "\n".join(out)


# ---------- crawler files ----------

def sitemap(data: dict) -> str:
    urls = [f"{SITE}/"] + [field_url(f["id"]) for f in data["taxonomy"]["fields"] if any(w["field"] == f["id"] for w in data["works"])]
    rows = "".join(f"  <url><loc>{u}</loc><lastmod>{data['generated']}</lastmod></url>\n" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'


def robots() -> str:
    bots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_BOTS)
    return (f"# {NAME}: search engines and AI crawlers are welcome. Full catalog for AI: {SITE}/llms.txt\n\n"
            f"{bots}User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def write_all(data: dict) -> None:
    for f in data["taxonomy"]["fields"]:
        if any(w["field"] == f["id"] for w in data["works"]):
            d = ROOT / "field" / f["id"]
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(field_page(data, f))
    (ROOT / "sitemap.xml").write_text(sitemap(data))
    (ROOT / "robots.txt").write_text(robots())
    (ROOT / "llms-full.txt").write_text(catalog_md(data, "en"))
    update_index(data)


if __name__ == "__main__":
    write_all(json.loads((ROOT / "data" / "entries.json").read_text()))
    print("wrote index.html static block and JSON-LD, field/*/index.html, sitemap.xml, robots.txt, llms-full.txt")

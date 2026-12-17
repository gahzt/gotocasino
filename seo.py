# Sista steget i bygget: enhetliga SEO-taggar i <head> på alla sidor i sitemap.xml.
# - Kortar titlar över 60 tecken genom att ta bort " | GoToCasino.se" (Google visar sajtnamnet ändå).
# - Open Graph (inkl. bild och sajtnamn) och X/Twitter-kort.
# - Artikelsidor (og:type article): article:published_time/modified_time + Article-schema med datum.
# Kan köras flera gånger (byter ut sina egna taggar). Kör: python3 seo.py (körs också av sidor.py)
import html, json, re, subprocess, datetime

SITE = "https://gotocasino.se"
SUFFIX = " | GoToCasino.se"
IMAGE = SITE + "/img/og.png"
MAX_TITLE = 60
MONTHS = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti",
          "september", "oktober", "november", "december"]
MARK = 'data-seo="1"'


def _git_date(path, first):
    args = ["git", "log", "--format=%cs", "--", path]
    try:
        out = subprocess.run(args, capture_output=True, text=True, check=True).stdout.split()
    except Exception:
        return None
    if not out:
        return None
    return out[-1] if first else out[0]


def _updated(s):
    """Datum från 'Uppdaterad 15 december 2026' i sidans text, som ÅÅÅÅ-MM-DD."""
    body = s.split("<body", 1)[-1]
    m = re.search(r"(?:Uppdaterad|Senast kontrollerad):?\s+(\d{1,2}) (" + "|".join(MONTHS) + r") (\d{4})", body)
    if not m:
        return None
    return f"{m.group(3)}-{MONTHS.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}"


def _meta(s, attr, name):
    m = re.search(rf'<meta {attr}="{re.escape(name)}" content="([^"]*)"', s)
    return html.unescape(m.group(1)) if m else None


def fix(s):
    today = datetime.date.today().isoformat()
    # Ta bort tidigare taggar (gamla og-taggar och det här skriptets egna).
    s = re.sub(r'<meta property="og:[^"]*" content="[^"]*">\n?', "", s)
    s = re.sub(r'<meta (?:name|property)="(?:twitter|article):[^"]*" content="[^"]*">\n?', "", s)
    s = re.sub(rf'<script type="application/ld\+json" {MARK}>.*?</script>\n?', "", s, flags=re.S)

    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1)).strip()
    if len(title) > MAX_TITLE and title.endswith(SUFFIX):
        title = title[: -len(SUFFIX)]
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(title, quote=False)}</title>", s, count=1, flags=re.S)
    return s, title


def run():
    today = datetime.date.today().isoformat()
    locs = re.findall(r"<loc>https://gotocasino\.se(.*?)</loc>", open("sitemap.xml", encoding="utf-8").read())
    for p in locs:
        f = p.lstrip("/")
        f = f + "index.html" if (f == "" or f.endswith("/")) else f
        s = open(f, encoding="utf-8").read()
        old = s
        og_type = _meta(s, "property", "og:type") or ("website" if p in ("/", "/kontakt.html", "/integritetspolicy.html") else "article")
        og_title = _meta(s, "property", "og:title")
        s, title = fix(s)
        desc = _meta(s, "name", "description") or ""
        url = SITE + p
        og_title = og_title or title
        e = lambda x: html.escape(x)
        tags = [
            f'<meta property="og:type" content="{og_type}">',
            f'<meta property="og:site_name" content="GoToCasino.se">',
            f'<meta property="og:locale" content="sv_SE">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:title" content="{e(og_title)}">',
            f'<meta property="og:description" content="{e(desc)}">',
            f'<meta property="og:image" content="{IMAGE}">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            '<meta property="og:image:alt" content="GoToCasino.se – svenska casinon med licens">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{e(og_title)}">',
            f'<meta name="twitter:description" content="{e(desc)}">',
            f'<meta name="twitter:image" content="{IMAGE}">',
        ]
        if og_type == "article":
            published = _git_date(f, True) or today
            modified = _updated(s) or _git_date(f, False) or today
            modified = max(modified, published)
            tags += [f'<meta property="article:published_time" content="{published}">',
                     f'<meta property="article:modified_time" content="{modified}">']
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
            headline = html.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else og_title
            org = {"@type": "Organization", "name": "GoToCasino.se", "url": SITE + "/"}
            art = {"@context": "https://schema.org", "@type": "Article", "headline": headline[:110],
                   "description": desc, "image": IMAGE, "datePublished": published, "dateModified": modified,
                   "inLanguage": "sv-SE", "mainEntityOfPage": url, "author": org,
                   "publisher": {**org, "logo": {"@type": "ImageObject", "url": IMAGE}}}
            tags.append(f'<script type="application/ld+json" {MARK}>{json.dumps(art, ensure_ascii=False)}</script>')
        block = "\n".join(tags) + "\n"
        # Efter canonical-länken (alla sidor har en).
        s, n = re.subn(r'(<link rel="canonical" href="[^"]*">)\n?', lambda m: m.group(1) + "\n" + block, s, count=1)
        assert n == 1, f"ingen canonical i {f}"
        if s != old:
            open(f, "w", encoding="utf-8").write(s)
    print("SEO-taggar uppdaterade:", len(locs), "sidor")


if __name__ == "__main__":
    run()

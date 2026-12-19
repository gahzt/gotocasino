import json, html, re, datetime

_TODAY = datetime.date.today()
# Årtal i titlar och rubriker. Från 15 december visas nästa år, eftersom folk då redan söker på det.
YEAR = _TODAY.year + 1 if (_TODAY.month, _TODAY.day) >= (12, 15) else _TODAY.year
COPY_YEAR = _TODAY.year

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23c8242f'/%3E%3Ctext x='16' y='22' font-size='16' font-family='sans-serif' font-weight='700' fill='white' text-anchor='middle'%3EGT%3C/text%3E%3C/svg%3E"

NAV = '<div class="hdr-r"><a href="/#nya-casinon" style="background:#FF8A00;color:#1a1100;font-weight:800;padding:7px 14px;border-radius:999px;text-decoration:none">Nya casinon</a><a href="/#utforska">Alla kategorier</a><a href="/alla-casinon/">Casinon A–Ö</a></div>'


# Länkar till alla guider i sidfoten på varje sida, så att Google hittar dem från alla sidor.
FOOTLINKS = ('<p class="flinks"><strong>Guider:</strong> <a href="/recensioner/">Alla recensioner</a> · <a href="/mest-googlade-casinon/">Mest googlade casinon</a> · '
             '<a href="/nya-casinon/">Nya casinon</a> · <a href="/kommande-casinon/">Kommande casinon</a> · <a href="/casinolicenser/">Licenstracker</a> · <a href="/casinon-med-samma-agare/">Casinon med samma ägare</a> · '
             '<a href="/casino-med-trustly/">Casino med Trustly</a> · <a href="/casino-med-swish/">Casino med Swish</a> · '
             '<a href="/casino-med-apple-pay/">Casino med Apple Pay</a> · <a href="/casino-bankid/">Casino med BankID</a> · <a href="/casino-utan-konto/">Casino utan konto</a> · <a href="/casino-med-zimpler/">Casino med Zimpler</a> · <a href="/casino-med-paypal/">Casino med PayPal</a> · <a href="/casino-lag-insattning/">Låg insättning</a> · <a href="/casino-med-snabba-uttag/">Snabba uttag</a> · '
             '<a href="/casino-bonus/">Casino bonus</a> · <a href="/omsattningskrav/">Omsättningskrav</a> · <a href="/casino-utan-omsattningskrav/">Utan omsättningskrav</a> · <a href="/betalmetoder/">Betalmetoder</a> · <a href="/vilket-casino-vinner-man-mest-pa/">RTP-guide</a> · <a href="/slots/">Slots och RTP</a> · <a href="/spelleverantorer/">Spelleverantörer</a> · <a href="/free-spins/">Free spins</a> · '
             '<a href="/live-casino/">Live casino</a> · <a href="/casino-skatt/">Casino och skatt</a></p>')
FOOTLINE = ('<p><a href="/alla-casinon/">Alla casinon A–Ö</a> · <a href="/om-oss/">Om oss</a> · <a href="/sa-rankar-vi/">Så rankar vi</a> · '
            '<a href="/ansvarsfullt-spelande/">Ansvarsfullt spelande</a> · <a href="/kontakt.html">Kontakt</a> · '
            f'<a href="/integritetspolicy.html">Integritetspolicy</a> · © {COPY_YEAR} GoToCasino.se</p>')


def add_footlinks(h):
    """Sätter guidelänkarna och en enhetlig sista rad i sidfoten. Kan köras flera gånger."""
    if 'class="flinks"' in h:
        # Byt ut en äldre version av guidelänkarna och sista raden mot den aktuella.
        return re.sub(r'<p class="flinks">.*?</p>\n<p><a href="/alla-casinon/">.*?© \d{4} GoToCasino\.se</p>',
                      lambda m: FOOTLINKS + "\n" + FOOTLINE, h, count=1, flags=re.S)
    h2 = re.sub(r'<p>(<a href="/alla-casinon/">Alla casinon A–Ö</a> · )?<a href="/kontakt\.html">Kontakt</a> · '
                r'<a href="/integritetspolicy\.html">Integritetspolicy</a> · © \d{4} GoToCasino\.se</p>',
                lambda m: FOOTLINKS + "\n" + FOOTLINE, h, count=1)
    assert h2 != h, "hittade inte sidfotsraden"
    return h2


def page(path, title, desc, og_title, h1, meta, body, faq, crumbs=None):
    """path like '/free-spins/'; faq = list of (q, a_plain)."""
    url = "https://gotocasino.se" + path
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": "https://gotocasino.se" + p}
            for i, (n, p) in enumerate(crumbs, 1)]})
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    faq_html = "\n".join(f"<h3>{html.escape(q)}</h3>\n<p>{html.escape(a)}</p>" for q, a in faq)
    crumb_html = ""
    if crumbs:
        parts = [f'<a href="{p}">{html.escape(n)}</a>' for n, p in crumbs[:-1]] + [html.escape(crumbs[-1][0])]
        crumb_html = f'<p class="meta">{" › ".join(parts)}</p>\n'
    return f'''<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(og_title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="article"><meta property="og:locale" content="sv_SE">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="/style.css?v=8">
{ld_html}
</head><body>
<div class="garland" aria-hidden="true"></div>
<div class="ad"><div class="wrap"><strong>Reklam:</strong> <span class="adl">Sidan kan innehålla annonslänkar. Vi kan få ersättning om du registrerar dig via dem.</span><span class="ads" style="display:none">Annonslänkar · 18+ ·</span> <a href="/sa-rankar-vi/">Så rankar vi</a></div></div>
<div class="wrap"><header><a class="logo" href="/">GoTo<span>Casino</span>.se</a>
{NAV}</header>
<main class="text">
{crumb_html}<h1>{html.escape(h1)}</h1>
<p class="meta">{meta}</p>
{body.strip()}

<h2>Vanliga frågor</h2>
{faq_html}
</main></div>
<footer><div class="wrap"><div class="rg"><span class="age" aria-label="Åldersgräns 18 år">18+</span>
<a href="https://www.spelpaus.se/">Spelpaus.se</a><a class="rglogo" href="https://stodlinjen.se/"><img src="/img/stodlinjen.svg" alt="Stödlinjen" width="86" height="28"></a><a class="rglogo" href="https://www.spelinspektionen.se/"><img src="/img/spelinspektionen.svg" alt="Spelinspektionen" width="39" height="28"></a></div>
<p class="rgline"><strong>18+</strong> | Spela ansvarsfullt | <a href="https://stodlinjen.se/">www.stodlinjen.se</a> | <a href="https://www.spelpaus.se/">www.spelpaus.se</a> | Regler och villkor gäller</p>
<p>Spel om pengar kan vara beroendeframkallande. Behöver du stöd? Kontakta Stödlinjen på 020-81 91 00. Du kan stänga av dig från allt licensierat spel på Spelpaus.se.</p>
{FOOTLINKS}
{FOOTLINE}</div></footer>
</body></html>
'''


def write(outdir, path, content):
    import os
    d = os.path.join(outdir, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

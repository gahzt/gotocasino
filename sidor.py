# Bygger alla undersidor. Kör: python3 sidor.py (körs också av build.py)
import json
import re
import listor, recensioner, common, reviews, reviews2, reviews3, reviews4, reviews5, reviews6, leverantorer, nya_trustly, kommande, free_spins, uttag, omsattning, alla_casinon, guider, kategorier
import mest_googlade, licenstracker, guide_omsattning, samma_agare, slots

PAGES = {
    **reviews2.builders(),
    **reviews3.builders(),
    **reviews4.builders(),
    **reviews5.builders(),
    **reviews6.builders(),
    "/nya-casinon/": nya_trustly.build_nya,
    "/casino-med-trustly/": nya_trustly.build_trustly,
    "/kommande-casinon/": kommande.build,
    "/casinolicenser/": licenstracker.build,
    "/casinon-med-samma-agare/": samma_agare.build,
    "/free-spins/": free_spins.build,
    "/casino-med-snabba-uttag/": uttag.build,
    "/casino-utan-omsattningskrav/": omsattning.build,
    "/casino-utan-konto/": kategorier.build_utan_konto,
    "/casino-bankid/": kategorier.build_bankid,
    "/casino-lag-insattning/": kategorier.build_lag,
    "/casino-med-zimpler/": kategorier.build_zimpler,
    "/casino-med-paypal/": kategorier.build_paypal,
    "/casino-bonus/": kategorier.build_bonus,
    "/omsattningskrav/": guide_omsattning.build,
    "/betalmetoder/": kategorier.build_betalmetoder,
    "/vilket-casino-vinner-man-mest-pa/": kategorier.build_rtp,
    **slots.builders(),
    "/spelleverantorer/": leverantorer.build,
    "/alla-casinon/": alla_casinon.build,
    "/om-oss/": guider.build_om,
    "/sa-rankar-vi/": guider.build_metod,
    "/ansvarsfullt-spelande/": guider.build_ansvar,
    "/casino-skatt/": guider.build_skatt,
    "/mest-googlade-casinon/": mest_googlade.build,
    "/recensioner/otto-casino/": reviews.otto,
    "/recensioner/speedy-casino/": reviews.speedy,
    "/recensioner/snurr-casino/": reviews.snurr,
    "/recensioner/svajpa/": reviews.svajpa,
    "/recensioner/1x2/": reviews.x12,
    "/recensioner/mr-vegas/": reviews.mrvegas,
    "/recensioner/paf/": reviews.paf,
    "/recensioner/hajper/": reviews.hajper,
    "/recensioner/casinostugan/": reviews.casinostugan,
    "/recensioner/snabbare/": reviews.snabbare,
}

# Handskrivna sidor utan generator: byt sidhuvud och stilversion så de följer resten av sajten.
STATIC = ["casino-med-swish/index.html", "casino-med-apple-pay/index.html", "live-casino/index.html",
          "kontakt.html", "integritetspolicy.html"]

# Casinolistor överst på de handskrivna guidesidorna (data i fakta.py, byggs av listor.py).
UPDATED = "16 december 2026"
LISTS = {
    "casino-med-swish/index.html": ("swish", "Casinon med Swish att jämföra", "Casinon med Swish",
        "Här är casinona med svensk licens som visar Swish på sin sajt. De som enligt villkoren betalar ut direkt med Swish står först."),
    "casino-med-apple-pay/index.html": ("applepay", "Casinon med svensk licens att jämföra", "Casinon med Apple Pay",
        "Här är casinona med svensk licens som visar Apple Pay som betalmetod på sin sajt."),
    "live-casino/index.html": ("live", "Jämför casinon med svensk licens", "Casinon med live casino",
        "Här är casinona med svensk licens som erbjuder live casino enligt sin egen sajt. Vill du också veta hur snabbt du får ut pengarna, läs vår guide om <a href=\"/casino-med-snabba-uttag/\">casino med snabba uttag</a>."),
}
# Årtal i titlar och rubriker (common.YEAR, byts automatiskt).
YEAR_TITLES = {
    "casino-med-swish/index.html": "Casino med Swish",
    "casino-med-apple-pay/index.html": "Casino med Apple Pay",
    "live-casino/index.html": "Live casino",
}

for path, fn in PAGES.items():
    common.write(".", path, fn())

# Snabbkoll, "Så kommer du igång" och "Liknande casinon" i alla recensioner.
import recension_extra
print("Recensioner påfyllda:", recension_extra.run([p for p in PAGES if p.startswith("/recensioner/")]))

for p in STATIC:
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<nav aria-label=\"Huvudmeny\">.*?</nav>", common.NAV, s, count=1, flags=re.S)
    s = re.sub(r"style\.css\?v=\d+", "style.css?v=8", s)
    s = s.replace('href="/#a-o"', 'href="/alla-casinon/"')
    s = s.replace('href="/#metod">Så rankar vi', 'href="/sa-rankar-vi/">Så rankar vi')
    s = common.add_footlinks(s)
    if p in LISTS:
        key, old, new, intro = LISTS[p]
        s = listor.inject(s, key, old, new, intro)
        s = re.sub(r'<p class="meta">Uppdaterad [^·<]*·', f'<p class="meta">Uppdaterad {UPDATED} ·', s, count=1)
    if p in YEAR_TITLES and "BreadcrumbList" not in s:
        crumbs = [("Start", "/"), (YEAR_TITLES[p], "/" + p.replace("index.html", ""))]
        ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": "https://gotocasino.se" + u} for i, (n, u) in enumerate(crumbs, 1)]}
        s = s.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>', 1)
    if p in YEAR_TITLES:
        s = re.sub(re.escape(YEAR_TITLES[p]) + r" 20\d\d", f"{YEAR_TITLES[p]} {common.YEAR}", s)
    open(p, "w", encoding="utf-8").write(s)

# Översikt över alla recensioner (/recensioner/), byggs av recensionerna ovan.
common.write(".", "/recensioner/", recensioner.build([p for p in PAGES if p.startswith("/recensioner/")]))

print("Undersidor byggda:", len(PAGES), "+", len(STATIC), "uppdaterade")

# Sist: Open Graph, X-kort, Article-schema och titellängd på alla sidor i sitemap.xml.
import seo
seo.run()

# Allra sist: casinolänkar via /go/ för klickmätning.
import golinks
golinks.run()

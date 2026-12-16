# Bygger alla undersidor. Kör: python3 sidor.py (körs också av build.py)
import re
import recensioner, common, reviews, reviews2, reviews3, nya_trustly, kommande, free_spins, uttag, omsattning, alla_casinon
import mest_googlade

PAGES = {
    **reviews2.builders(),
    **reviews3.builders(),
    "/nya-casinon/": nya_trustly.build_nya,
    "/casino-med-trustly/": nya_trustly.build_trustly,
    "/kommande-casinon/": kommande.build,
    "/free-spins/": free_spins.build,
    "/casino-med-snabba-uttag/": uttag.build,
    "/casino-utan-omsattningskrav/": omsattning.build,
    "/alla-casinon/": alla_casinon.build,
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

for path, fn in PAGES.items():
    common.write(".", path, fn())

for p in STATIC:
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<nav aria-label=\"Huvudmeny\">.*?</nav>", common.NAV, s, count=1, flags=re.S)
    s = re.sub(r"style\.css\?v=\d+", "style.css?v=6", s)
    s = s.replace('href="/#a-o"', 'href="/alla-casinon/"')
    s = common.add_footlinks(s)
    open(p, "w", encoding="utf-8").write(s)

# Översikt över alla recensioner (/recensioner/), byggs av recensionerna ovan.
common.write(".", "/recensioner/", recensioner.build([p for p in PAGES if p.startswith("/recensioner/")]))

print("Undersidor byggda:", len(PAGES), "+", len(STATIC), "uppdaterade")

# Bygger startsidan (index.html) från förslag I i forslag.py.
# Kör: python3 startsida.py
#
# Regel: bara uppgifter som är kontrollerade mot casinots egna sidor visas
# (bonus, uttag, betalmetoder). Övriga casinon visas neutralt tills villkoren är lästa.
# Lägg till kontrollerade uppgifter i VERIFIED nedan.
import html
import json
import re

import forslag as f
from fakta import VERIFIED, URLS, SITE, GAMES
from nya_trustly import NYA, NYA_START, NEW_NAMES

e = html.escape
MONTH = f.MONTH
UPDATED = f.UPDATED


# Licensinnehavare och giltighet från build.py (kontrollerat mot Spelinspektionen).
LIC = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
    r'\("([^"]+)", "[\d ]+", "([^"]+)", "(\d{4}-\d{2}-\d{2})"', open("build.py", encoding="utf-8").read())}


# Neutral data för alla som inte är kontrollerade
for c in f.CASINOS:
    v = VERIFIED.get(c["name"])
    c.update(swish=False, nokonto=False, uttag="Ej verifierad", uttag_min=9999, mindep=9999,
             bonus="", fs=False, nowager=False, bonus_kr=None, bsort=1, terms="", pays="", checked="")
    if v:
        c.update(v)
    # Sortering "Högst bonus": kronor först, sedan antal free spins, sedan lägst omsättningskrav.
    if c["bonus_kr"]:
        fs_n = re.search(r"(\d+) free spins", c["bonus"])
        wagers = [int(x) for x in re.findall(r"(\d+)x", c["terms"])]
        spins = int(fs_n.group(1)) if fs_n else 0
        wager = min(max(wagers), 99) if wagers else 99
        c["bsort"] = -(c["bonus_kr"] * 100000 + spins * 100 + (99 - wager))

for c in f.CASINOS:
    sp = SITE.get(c["name"])
    if not sp:
        continue
    pays, bankid, offer = sp
    if pays and not c["pays"]:
        c["pays"] = pays
    if "Swish" in c["pays"]:
        c["swish"] = True
    c["bankid"] = bankid
    c["offer"] = offer



# Trend: placering förra månaden jämfört med nu. rank_history.json sparar varje månads placeringar.
import os
HIST_FILE = "rank_history.json"
hist = json.load(open(HIST_FILE, encoding="utf-8")) if os.path.exists(HIST_FILE) else {}
hist[MONTH] = {c["name"]: c["pop"] for c in f.CASINOS if c["vol"]}
json.dump(hist, open(HIST_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
_months = list(hist)
PREV = hist[_months[_months.index(MONTH) - 1]] if _months.index(MONTH) > 0 else {}


def trend(c):
    if not PREV or not c["vol"]:
        return ""
    old = PREV.get(c["name"])
    if old is None:
        return ' <span class="tr" title="Ny på listan">Ny</span>'
    d = old - c["pop"]
    if d > 0:
        return f' <span class="tr up" title="Upp {d} placeringar sedan förra månaden">↑ {d}</span>'
    if d < 0:
        return f' <span class="tr dn" title="Ned {-d} placeringar sedan förra månaden">↓ {-d}</span>'
    return ' <span class="tr" title="Samma placering som förra månaden">→</span>'


NEW_TAG = ' <span class="nytt">Nytt</span>'


def live_card(c):
    attrs = " ".join(f'data-{k}="{1 if v else 0}"' for k, v in [
        ("swish", c["swish"]), ("fast", c["uttag_min"] <= 15), ("nowager", c["nowager"]), ("fs", c["fs"]),
        ("new", c["new"]), ("nokonto", c["nokonto"]), ("low", False), ("big", bool(c["bonus_kr"]))])
    rank = (f'<span title="Baserat på hur många som googlar casinots namn i Sverige (Semrush, {MONTH})">#{c["pop"]} mest googlade i Sverige*</span>' + trend(c)
            if c["vol"] else "Nytt casino 2026")
    bullets = [rank]
    if c["name"] in GAMES:
        bullets.append(e(GAMES[c["name"]]))
    if c["pays"]:
        bullets.append(e(c["pays"]))
    if c["nokonto"]:
        bullets.append("Konto skapas direkt med BankID")
    elif c.get("bankid"):
        bullets.append("Logga in med BankID")
    if c.get("offer") and len(bullets) < 4:
        bullets.append(e(c["offer"]))
    bullets = bullets[:4]
    offer = (f'<div class="of">{e(c["bonus"])}<small class="tm">{e(c["terms"])}</small></div>' if c["bonus"]
             else '<div class="of muted">Välkomsterbjudande visas när vi har läst villkoren</div>')
    rev = (f'<a class="rev" href="{c["review"]}">Läs recensionen</a>' if c["review"]
           else '<a class="rev" href="/casinolicenser/" title="Licensen är kontrollerad hos Spelinspektionen. Vi har inte kunnat läsa casinots villkor än.">Licens kontrollerad</a>')
    url = URLS.get(c["name"], "#")
    btn = (f'<a class="cta" href="{e(url)}" rel="nofollow noopener" target="_blank"><small>Besök</small><b>{e(c["name"])}</b></a>')
    foot_l = (f'Uttagstid: <b>{e(c["uttag"])}</b>' if c["uttag"] != "Ej verifierad" else
              'Uttagstid: <b title="Vi har inte kunnat läsa en uttagstid hos casinot ännu">Ej verifierad</b>')
    rg = ('<p class="rgl">18+ · Spela ansvarsfullt · <a href="https://stodlinjen.se/">stodlinjen.se</a> · '
          '<a href="https://www.spelpaus.se/">spelpaus.se</a> · Regler och villkor gäller</p>')
    return (f'<li class="card lr" {attrs} data-pop="{c["pop"]}" data-uttag="{c["uttag_min"]}" data-dep="{c["mindep"]}" data-bonus="{c["bsort"]}" data-name="{e(c["name"].lower())}">'
            f'<div class="lg">{e(c["name"])}</div>'
            f'<div class="inf"><h3>{e(c["name"])}{NEW_TAG if (c["new"] or c["name"] in NEW_NAMES) else ""}</h3><ul class="ck">' + "".join(f"<li>{x}</li>" for x in bullets) + '</ul></div>'
            f'{offer}<div class="cw">{btn}{rev}</div><div class="ft"><span>{foot_l}</span>{rg}</div></li>')


# Sektion "Nya casinon" överst (Mannes beslut 16 dec: nya casinon ovanför topplistan)
def nya_sektion():
    out = []
    for name, rev, url, _ in NYA[:6]:
        if name not in NYA_START:
            continue
        lic, offer, terms = NYA_START[name]
        out.append(
            f'<li class="nc"><div class="nch"><b>{e(name)}</b><span class="nytt">Nytt</span></div>'
            f'<small class="lic">{e(lic)}</small>'
            f'<p class="nco">{e(offer)}</p><small class="tm">{e(terms)}</small>'
            f'<div class="ncw"><a class="cta" href="{e(url)}" rel="nofollow noopener" target="_blank">Besök {e(name)}</a>'
            f'<a class="rev" href="{rev}">Recension</a></div>'
            '<p class="rgl">18+ · <a href="https://stodlinjen.se/">stodlinjen.se</a> · <a href="https://www.spelpaus.se/">spelpaus.se</a> · Regler och villkor gäller</p></li>')
    return ('<section class="nyas" id="nya-casinon"><span class="nyeb"><span class="nytt">Nytt</span> Nya casinon</span><div class="nyah"><h2>Nya casinon med svensk licens</h2>'
            '</div>'
            '<p class="nyai">Nyare casinon vi har granskat. Licensen kontrollerad hos Spelinspektionen och villkoren lästa 16 december 2026.</p>'
            '<ul class="ncs">' + "".join(out) + '</ul>'
            f'<a class="cta nyall" href="/nya-casinon/">Se alla {len(NYA)} nya casinon →</a></section>\n')


NYA_CSS = (".nytt{display:inline-block;margin-left:8px;padding:2px 8px;border-radius:999px;background:#16a34a;color:#fff;"
           "font:800 11px/1.5 system-ui;letter-spacing:.05em;text-transform:uppercase;vertical-align:middle}"
           ".hero{position:static}.nyas{position:relative;margin:44px 0 28px;padding:26px 0 30px;scroll-margin-top:16px;background:#0f1f1c;border-top:3px solid #16a34a;box-shadow:0 0 0 100vmax #0f1f1c;clip-path:inset(0 -100vmax)}.nyeb{display:flex;align-items:center;gap:8px;margin:0 0 8px;color:#4ade80;font:800 13px system-ui;letter-spacing:.08em;text-transform:uppercase}.nyeb .nytt{margin:0}.nyah{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap}"
           ".nyah h2{margin:0;font:800 24px system-ui}"
           ".nyall{display:block;max-width:420px;margin:16px auto 0;text-align:center;padding:14px 20px;border-radius:12px;font:800 18px system-ui;text-decoration:none}"
           ".nystrip{display:flex;align-items:center;gap:8px;margin:14px 0 0;padding:12px 16px;border-radius:12px;background:#132a1e;border:2px solid #16a34a;"
           "color:#fff;font:700 16px system-ui;text-decoration:none}.nystrip .nytt{margin:0}.nystrip b{margin-left:auto;color:#4ade80;font-size:20px}.nystrip:hover{background:#173723}"
           ".nyai{color:var(--mut);font-size:14px;margin:4px 0 12px}"
           ".ncs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}"
           ".nc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:4px}"
           ".nch b{font-size:17px}.nc .lic{color:var(--mut);font-size:12px}.nco{margin:6px 0 0;font-weight:700}"
           ".nc .tm{color:var(--mut);font-size:12px;line-height:1.4}"
           ".ncw{display:flex;align-items:center;gap:12px;margin-top:auto;padding-top:10px}.ncw .cta{padding:9px 14px;border-radius:10px;text-decoration:none}"
           ".ncw .rev{font-size:14px}.nc .rgl{margin:6px 0 0;font-size:11px;color:var(--mut)}"
           "@media (max-width:900px){.ncs{grid-template-columns:1fr 1fr}}@media (max-width:600px){.ncs{grid-template-columns:1fr}}")


f.card_i = live_card
f.MENU = [(top, [(n, u) for n, u in items if u in f.LIVE_PAGES or u.startswith("#")]) for top, items in f.MENU]
f.MENU = [(t, i) for t, i in f.MENU if i]
# Recensioner i menyn/Utforska: bara de 8 mest googlade + länk till alla (listan blev för lång)
f.LIVE_PAGES.add("/recensioner/")
_top_rev = [(c["name"], c["review"]) for c in sorted(f.CASINOS, key=lambda c: c["pop"])
            if c["review"] and c["review"] in f.LIVE_PAGES][:8]
f.MENU = [(t, _top_rev + [("Alla recensioner →", "/recensioner/")]) if t == "Recensioner" else (t, i) for t, i in f.MENU]

h = f.build_i()

# Nya casinon överst, före filter och topplista
h = h.replace('<section class="sec" id="utforska">', nya_sektion() + '<section class="sec" id="utforska">', 1)
# Tydlig genväg till nya casinon mellan filtren och topplistan
h = h.replace('<div class="bar" id="topplista">', '<a class="nystrip" href="#nya-casinon"><span class="nytt">Nytt</span> '
              + f'{len(NYA)} nya casinon med svensk licens – se dem här <b>→</b></a>\n<div class="bar" id="topplista">', 1)
h = h.replace("</style>", NYA_CSS + "</style>", 1)

# Bort med förslagsbannern
h = re.sub(r'<div class="demo">.*?</div>\n', "", h, count=1, flags=re.S)

# Head: titel, beskrivning, canonical, OG, schema, Tradedoubler, ingen noindex
ITEMLIST = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Mest googlade svenska casinon {MONTH}",
            "itemListOrder": "https://schema.org/ItemListOrderDescending",
            "itemListElement": [{"@type": "ListItem", "position": c["pop"], "name": c["name"]} for c in f.CASINOS if c["vol"]][:23]}
title = f"Svenska casinon {MONTH} – jämför alla med licens | GoToCasino.se"
desc = (f"Jämför svenska casinon med licens. Filtrera på Swish, snabba uttag och free spins. "
        f"Rangordnat efter hur många som googlar dem. Uppdaterad {UPDATED}.")
head_extra = (f'<meta name="description" content="{e(desc)}">\n<link rel="canonical" href="https://gotocasino.se/">\n'
              f'<meta property="og:title" content="Svenska casinon {MONTH}"><meta property="og:description" content="{e(desc)}">'
              f'<meta property="og:url" content="https://gotocasino.se/"><meta property="og:type" content="website"><meta property="og:locale" content="sv_SE">\n'
              f'<script type="application/ld+json">{json.dumps(ITEMLIST, ensure_ascii=False)}</script>\n<!-- Tradedoubler site verification 3512068 -->\n')
h = h.replace('<meta name="robots" content="noindex, nofollow">\n', "", 1)
h = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>\n" + head_extra.replace("\\", "\\\\"), h, count=1, flags=re.S)

# H1 för Google (liten rad ovanför listan)
h = h.replace('<h1><b id="cnt">', '<h1>Svenska casinon med licens <span class="hc">· <b id="cnt">', 1)
h = h.replace('</b> svenska casinon med licens matchar</h1>', '</b> visas</span></h1>', 1)

# Ingen Månadens casino på startsidan (Mannes beslut 15 dec)
h = re.sub(r'<aside class="motm">.*?</aside>', '', h, count=1, flags=re.S)

# Ta bort "Bäst i varje kategori" (bygger på okontrollerad data)
h = re.sub(r'<h2>Bäst i varje kategori</h2><div class="best">.*?</div></div>\s*', "", h, count=1, flags=re.S)
h = re.sub(r'<h2>Bäst i varje kategori</h2>.*?(?=<section class="sec" id="utforska">)', "", h, count=1, flags=re.S)

h = h.replace('Högst bonus (från 2 000 kr)', 'Högst bonus')
# Filterknappar utan träffar tas bort
counts = {k: sum(1 for c in f.CASINOS if live_card(c).find(f'data-{k}="1"') >= 0) for k in
          ["swish", "fast", "nowager", "fs", "nokonto", "low", "big", "new"]}
for k, n in counts.items():
    if n == 0:
        h = re.sub(rf'<button type="button" class="f" data-f="{k}"[^>]*>.*?</button>', "", h, count=1)

# Annonsrad + stjärnfotnot, kategorietiketter
h = h.replace("<strong>Reklam:</strong> annonslänkar förekommer. Vi kan få ersättning, men det påverkar inte vilka casinon som visas. 18+.",
              '<strong>Reklam:</strong> <span class="adl">Sidan kan innehålla annonslänkar. Vi kan få ersättning om du registrerar dig via dem. Det påverkar inte rangordningen.</span>'
              '<span class="ads">Annonslänkar, påverkar inte rangordningen.</span> 18+.', 1)
h = h.replace("</style>", ".bar h1 .hc{font-weight:600}.lr .of .tm{display:block;font:400 12px/1.4 system-ui;color:var(--mut);margin-top:6px}</style>", 1)

h = h.replace("</style>", ".tr{font-weight:700;margin-left:6px;opacity:.85}.tr.up{color:#4ade80}.tr.dn{color:#f87171}</style>", 1)
# A–Ö-listan ligger på egen sida (/alla-casinon/)
h = re.sub(r'<section class="sec" id="a-o">.*?</section>', '', h, count=1, flags=re.S)
h = h.replace('href="#a-o"', 'href="/alla-casinon/"')
# "Nya casinon" först i menyn
# Startsidan: "Alla kategorier" bort ur toppen (Utforska finns längre ner), "Nya casinon" ser ut som en knapp, inte en vald flik (Manne 17 dec)
h = h.replace('<div class="hdr-r"><a href="#utforska">Alla kategorier</a>', '<div class="hdr-r"><a class="hn" href="#nya-casinon">Se nya casinon <span aria-hidden="true">→</span></a>', 1)
assert 'class="hn"' in h
h = h.replace("</style>", "header{padding-bottom:10px}.hdr-r a.hn{display:inline-flex;align-items:center;gap:6px;background:var(--acc);color:#1a1100;font-weight:800;"
              "padding:8px 14px;border-radius:10px;box-shadow:0 3px 0 #b35f00,0 4px 12px rgba(0,0,0,.35);transition:transform .1s,box-shadow .1s}"
              ".hdr-r a.hn:hover{background:var(--acc2);color:#1a1100;transform:translateY(-1px)}"
              ".hdr-r a.hn:active{transform:translateY(2px);box-shadow:0 1px 0 #b35f00}</style>", 1)
h = h.replace('<a href="/kontakt.html">Kontakt</a>', '<a href="/alla-casinon/">Alla casinon A–Ö</a> · <a href="/kontakt.html">Kontakt</a>', 1)
# Alla casinon visas direkt (ingen "Visa fler"-knapp)
h = h.replace('<button class="showmore" id="more" type="button">Visa fler casinon</button>', '')
h = h.replace("let lim=9;", "let lim=1e9;").replace("lim=9;upd();", "upd();")
h = h.replace("document.getElementById('more').hidden=n<=lim;", "")
h = h.replace("document.getElementById('more').addEventListener('click',()=>{lim+=9;upd();});", "")
assert "'more'" not in h and "showmore\" id" not in h
# Mobil (Manne 16 dec): casinon ska synas på första skärmen. Bara under 600 px, datorn oförändrad.
MOBIL_CSS = """.ads{display:none}
@media (max-width:600px){
.ad{padding:5px 0;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.adl{display:none}.ads{display:inline}
header{flex-wrap:wrap;padding:8px 0 0;gap:6px 10px}.logo{font-size:17px;flex-shrink:0}
.hdr-r{display:flex;gap:10px;width:100%;justify-content:space-between;overflow-x:auto;white-space:nowrap;scrollbar-width:none;font-size:14px;align-items:center}.hdr-r a{margin-left:0}.hdr-r::-webkit-scrollbar{display:none}
.hdr-r a.hn{padding:7px 12px}
.hero{padding:8px 0 0}.filters{flex-wrap:nowrap;overflow-x:auto;gap:8px;margin:0 -20px;padding:2px 20px 6px;scrollbar-width:none;-webkit-overflow-scrolling:touch}.filters::-webkit-scrollbar{display:none}
.f{flex:0 0 auto;font:700 14px system-ui;padding:8px 12px;border-radius:10px;white-space:nowrap}
.nystrip{margin:8px 0 0;padding:8px 12px;font:700 14px/1.3 system-ui;border-width:1.5px}.nystrip .nytt{font-size:11px;padding:1px 7px;margin:0}
.bar{margin:10px 0 8px;flex-wrap:nowrap}.bar h1{font-size:14px;margin:0}.bar label{font-size:13px;white-space:nowrap}.bar select{padding:4px 6px;font-size:13px}
.cards{gap:8px}
.card.lr{grid-template-columns:48px 1fr auto;grid-template-areas:"logo info cta" "offer offer offer" "foot foot foot";gap:4px 10px;padding:10px 12px 0;border-radius:12px}
.lr .lg{height:44px;font-size:9px;border-radius:8px;padding:2px;line-height:1.1;overflow:hidden}
.lr .inf h3{font-size:16px;margin:0 0 1px}.lr .ck{font-size:12px;line-height:1.4}.lr .ck li:nth-child(n+2){display:none}
.lr .cw{gap:3px;align-items:stretch}.lr .cta{padding:9px 14px;text-align:center}.lr .cta small{font:800 15px system-ui;opacity:1}.lr .cta b{display:none}
.lr .rev{font-size:11px;padding:3px;background:none;text-decoration:underline}.lr .rev.muted{display:none}
.lr .of{font-size:15px;line-height:1.3}.lr .of.muted{font-size:12px}.lr .of .tm{font-size:11px;margin-top:2px}
.lr .ft{margin:4px -12px 0;padding:5px 12px;font-size:11px;gap:2px 10px;border-radius:0 0 12px 12px}.lr .ft .rgl{font-size:11px}
}
"""
h = h.replace("</style>", MOBIL_CSS + "</style>", 1)
import common
h = common.add_footlinks(h)
open("index.html", "w", encoding="utf-8").write(h)
print("index.html byggd,", len(h), "tecken; filter:", counts)

# Casinolänkar via /go/ för klickmätning (idempotent).
import golinks
golinks.run()

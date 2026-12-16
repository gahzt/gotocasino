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

e = html.escape
MONTH = f.MONTH
UPDATED = f.UPDATED

# Kontrollerat mot casinots egna sidor (se recensionerna).
VERIFIED = {
    "Otto Casino": dict(
        swish=True, nokonto=True, uttag="Inom minuter enligt casinot", uttag_min=10,
        bonus="10 free spins utan insättning eller 100 % upp till 1 500 kr",
        terms="Free spins: 1x omsättningskrav. Insättningsbonus: 35x omsättningskrav, minsta insättning 200 kr, 60 dagar. Kontrollerat 6 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="6 december 2026", bonus_kr=1500, bsort=-1500),
    "Speedy Casino": dict(
        swish=True, nokonto=False, uttag="Ingen exakt tid anges", uttag_min=9999,
        bonus="100 % upp till 1 000 kr",
        terms="30x omsättningskrav på bonusen, minsta insättning 100 kr. Kontrollerat 6 dec 2026.",
        fs=False, nowager=False, pays="Swish, Trustly, Zimpler & Apple Pay", checked="6 december 2026", bonus_kr=1000, bsort=-1000),
    "Snurr Casino": dict(
        swish=True, nokonto=True, uttag="Direkt med Swish", uttag_min=5, mindep=200,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Snurr har valt bort välkomstbonusen. Minsta insättning och uttag 200 kr. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Zimpler", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Svajpa": dict(
        swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5, mindep=100,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Minsta insättning 100 kr, minsta uttag 200 kr. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish, Trustly, Apple Pay & kort", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Mr Vegas": dict(
        swish=False, nokonto=False, uttag="Inom 48 timmar enligt villkoren", uttag_min=2880, mindep=100,
        bonus="100 % upp till 2 000 kr + 11 free spins",
        terms="Bonusen släpps i 10 delar, totalt 35x insättningen i omsättning, maxinsats 10 kr, 60 dagar. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="", checked="15 december 2026", bonus_kr=2000, bsort=-2000),
    "Paf": dict(
        swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5, mindep=100,
        bonus="99 free spins utan omsättningskrav",
        terms="99 free spins à 1 kr på Golden Joker vid första insättningen, minst 100 kr. Inget omsättningskrav på vinsterna. Kontrollerat 15 dec 2026.",
        fs=True, nowager=True, pays="Swish, Trustly & kort", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Hajper": dict(
        swish=True, nokonto=False, uttag="Inom 15 min enligt casinot", uttag_min=15, mindep=200,
        bonus="300 % upp till 600 kr + 100 free spins",
        terms="20x omsättning på insättning + bonus, minsta insättning 200 kr, maxinsats 50 kr, 60 dagar. Bonusen från 20 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=600, bsort=-600),
    "Casinostugan": dict(
        swish=True, nokonto=False, uttag="Ingen exakt tid anges", uttag_min=9999, mindep=100,
        bonus="100 % upp till 1 000 kr + 100 free spins",
        terms="20x omsättning på insättning + bonus, minsta insättning 100 kr, maxinsats 30 kr, 60 dagar. Bonusen från 20 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly & kort", checked="15 december 2026", bonus_kr=1000, bsort=-1000),
    "Snabbare": dict(
        swish=True, nokonto=False, uttag="Inom 15 min enligt casinot", uttag_min=15, mindep=100,
        bonus="Ingen välkomstbonus just nu",
        terms="Snabbare skriver att ett nytt välkomsterbjudande kommer snart. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Unibet": dict(swish=True, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="50 free spins (1x) eller 100 % upp till 1 000 kr",
        terms="Free spins: sätt in 100 kr, 50 spins à 2 kr, 1x omsättning. Bonus: minsta insättning 200 kr, 30x. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly, Apple Pay & kort", checked="15 december 2026", bonus_kr=1000, bsort=-1000),
    "Maria Casino": dict(swish=True, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=200,
        bonus="10 free spins utan insättning eller 100 % upp till 1 500 kr",
        terms="Free spins: 2 kr/st, 1x omsättning. Bonus: minsta insättning 200 kr, 35x, bara slots, 60 dagar. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly, Apple Pay & kort", checked="15 december 2026", bonus_kr=1500, bsort=-1500),
    "Lucky Casino": dict(swish=True, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Lucky har inga välkomstbonusar och inga avgifter enligt casinot. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Expekt": dict(swish=True, nokonto=False, uttag="Inom några minuter enligt casinot", uttag_min=10, mindep=100,
        bonus="100 % upp till 3 000 kr + 100 free spins",
        terms="Bonusen fås efter 20x omsättning av insättningen inom 60 dagar. Livespel räknas inte. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=3000, bsort=-3000),
    "ComeOn": dict(swish=False, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=250,
        bonus="300 % upp till 750 kr + 100 free spins",
        terms="20x omsättning, minsta insättning 250 kr, 60 dagar. Bonusen från 20 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="", checked="15 december 2026", bonus_kr=750, bsort=-750),
    "Cherry Casino": dict(swish=False, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="200 % upp till 2 000 kr",
        terms="20x omsättning på insättning + bonus, minsta insättning 100 kr, maxinsats 50 kr, 60 dagar. Kontrollerat 15 dec 2026.",
        fs=False, nowager=False, pays="", checked="15 december 2026", bonus_kr=2000, bsort=-2000),
    "Körba": dict(swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5, mindep=9999,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Körba har ingen välkomstbonus. Uttag med Swish direkt, Trustly oftast samma dag. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Reviant": dict(swish=True, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="300 % upp till 750 kr + 25 free spins",
        terms="20x omsättning, maxinsats 30 kr, 60 dagar. Bonusen bara för spelare över 25 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=750, bsort=-750),
    "Lodur": dict(swish=True, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="100 % upp till 2 500 kr",
        terms="20x omsättning på bonus + insättning, minsta insättning 100 kr, 60 dagar. Kontrollerat 15 dec 2026.",
        fs=False, nowager=False, pays="Swish & Zimpler", checked="15 december 2026", bonus_kr=2500, bsort=-2500),
    "GoGo Casino": dict(swish=False, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="100 % upp till 3 000 kr + 150 free spins",
        terms="Bonusen fås efter 15x omsättning av insättningen inom 60 dagar. Livespel räknas inte. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="", checked="15 december 2026", bonus_kr=3000, bsort=-3000),
    "Jalla Casino": dict(swish=True, nokonto=True, uttag="Inom några minuter", uttag_min=5, mindep=200,
        bonus="100 free spins på Pirots 5",
        terms="Vid första insättningen på minst 200 kr. Vinsterna omsätts 20 gånger. Spinnen gäller 60 dagar. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish och Trustly", checked="15 december 2026"),
}

# Licensinnehavare och giltighet från build.py (kontrollerat mot Spelinspektionen).
LIC = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
    r'\("([^"]+)", "[\d ]+", "([^"]+)", "(\d{4}-\d{2}-\d{2})"', open("build.py", encoding="utf-8").read())}

# Licensierade webbadresser (licenskoll 15 dec 2026). Vanliga länkar tills affiliatelänkar finns.
URLS = {
    "Bet365": "https://www.bet365.com/", "LeoVegas": "https://www.leovegas.com/", "Unibet": "https://www.unibet.se/",
    "Lucky Casino": "https://www.luckycasino.com/", "Expekt": "https://www.expekt.se/", "Videoslots": "https://www.videoslots.com/",
    "Casinostugan": "https://www.casinostugan.com/", "Maria Casino": "https://www.mariacasino.se/", "Paf": "https://www.paf.se/",
    "Hajper": "https://www.hajper.com/", "Happy Casino": "https://www.happycasino.com/", "Mr Vegas": "https://www.mrvegas.com/sv/",
    "Snabbare": "https://www.snabbare.com/", "Betsson": "https://www.betsson.com/sv", "ComeOn": "https://www.comeon.com/",
    "Mr Green": "https://www.mrgreen.com/", "Speedy Casino": "https://www.speedycasino.com/", "Cherry Casino": "https://www.cherry.com/",
    "Svenska Spel Casino": "https://spela.svenskaspel.se/", "Bethard": "https://www.bethard.com/", "GoGo Casino": "https://www.gogocasino.com/",
    "Jalla Casino": "https://www.jallacasino.se/", "Otto Casino": "https://www.ottocasino.se/",
    "Körba": "https://körba.se/", "Svajpa": "https://www.svajpa.se/", "FunkySpins": "https://www.funkyspins.com/",
    "Snurr Casino": "https://www.snurrcasino.se/", "Reviant": "https://www.reviant.com/", "Mega Fortune": "https://www.megafortune.com/",
    "PlayKasino": "https://www.playkasino.com/se", "Lodur": "https://www.lodur.se/",
}

# Neutral data för alla som inte är kontrollerade
for c in f.CASINOS:
    v = VERIFIED.get(c["name"])
    c.update(swish=False, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=9999,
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

# Fakta från casinonas egna startsidor (kontrollerat i webbläsare 15 dec 2026):
# betalmetoder (text/logotyper), BankID och utbud. Bara det som syns på sajten.
SITE = {
    "Unibet": ("Swish, Trustly & Apple Pay", False, "Casino, live casino & sport"),
    "Lucky Casino": ("Swish, Trustly & kort", True, "Casino, live casino & sport"),
    "Expekt": ("Swish, Trustly & kort", True, "Casino, live casino & sport"),
    "Casinostugan": ("", True, "Casino, live casino & betting"),
    "Maria Casino": ("Swish, Trustly & Apple Pay", True, "Casino, live casino & bingo"),
    "Paf": ("Swish, Trustly & Apple Pay", True, "Casino, live casino, sport & poker"),
    "Hajper": ("Swish & Trustly", True, "Casino, live casino & betting"),
    "Snabbare": ("Swish & Trustly", True, "Casino, live casino & sport"),
    "ComeOn": ("Swish & Trustly", True, "Casino, live casino & sport"),
    "Speedy Casino": ("", True, "Casino & live casino"),
    "Cherry Casino": ("Swish, Trustly & kort", True, "Casino & live casino"),
    "Svenska Spel Casino": ("", False, "Casino, live casino & sport"),
    "Bethard": ("Swish, Trustly & Apple Pay", False, "Casino, live casino & sport"),
    "Otto Casino": ("", True, "Casino & live casino"),
    "Körba": ("Swish & Trustly", False, "Casino & live casino"),
    "Svajpa": ("", False, "Casino & live casino"),
    "FunkySpins": ("Swish, Trustly & kort", True, "Casino & live casino"),
    "Snurr Casino": ("", False, "Casino & live casino"),
    "Reviant": ("Swish & Trustly", True, "Casino, live casino & betting"),
    "Mr Vegas": ("", False, "Casino & live casino"),
    "Mega Fortune": ("", False, "Slots, live casino & jackpottar"),
    "Lodur": ("Swish & Zimpler", True, "Casino & live casino"),
}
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


# Antal spel: bara uppgifter som casinot själv anger på sin sajt (kontrollerat 15 dec 2026)
GAMES = {
    "Otto Casino": "Över 2 500 spel", "Speedy Casino": "Drygt 7 000 slots", "Mr Vegas": "Över 4 500 spel",
    "Expekt": "Över 2 000 casinospel", "Casinostugan": "Närmare 5 000 slots och bordsspel", "Jalla Casino": "Över 3 000 spel",
}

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
        bullets.append("Spela med BankID utan registrering")
    elif c.get("bankid"):
        bullets.append("Logga in med BankID")
    if c.get("offer") and len(bullets) < 4:
        bullets.append(e(c["offer"]))
    bullets = bullets[:4]
    offer = (f'<div class="of">{e(c["bonus"])}<small class="tm">{e(c["terms"])}</small></div>' if c["bonus"]
             else '<div class="of muted">Välkomsterbjudande visas när vi har läst villkoren</div>')
    rev = (f'<a class="rev" href="{c["review"]}">Läs recensionen</a>' if c["review"]
           else '<span class="rev muted">Recension kommer</span>')
    url = URLS.get(c["name"], "#")
    btn = (f'<a class="cta" href="{e(url)}" rel="nofollow noopener" target="_blank"><small>Besök</small><b>{e(c["name"])}</b></a>')
    foot_l = f'Uttagstid: <b>{e(c["uttag"])}</b>'
    rg = ('<p class="rgl">18+ · Spela ansvarsfullt · <a href="https://stodlinjen.se/">stodlinjen.se</a> · '
          '<a href="https://www.spelpaus.se/">spelpaus.se</a> · Regler och villkor gäller</p>')
    return (f'<li class="card lr" {attrs} data-pop="{c["pop"]}" data-uttag="{c["uttag_min"]}" data-dep="{c["mindep"]}" data-bonus="{c["bsort"]}" data-name="{e(c["name"].lower())}">'
            f'<div class="lg">{e(c["name"])}</div>'
            f'<div class="inf"><h3>{e(c["name"])}</h3><ul class="ck">' + "".join(f"<li>{x}</li>" for x in bullets) + '</ul></div>'
            f'{offer}<div class="cw">{btn}{rev}</div><div class="ft"><span>{foot_l}</span>{rg}</div></li>')


f.card_i = live_card
f.MENU = [(top, [(n, u) for n, u in items if u in f.LIVE_PAGES or u.startswith("#")]) for top, items in f.MENU]
f.MENU = [(t, i) for t, i in f.MENU if i]

h = f.build_i()

# Bort med förslagsbannern
h = re.sub(r'<div class="demo">.*?</div>\n', "", h, count=1, flags=re.S)

# Head: titel, beskrivning, canonical, OG, schema, Tradedoubler, ingen noindex
ITEMLIST = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Mest googlade svenska casinon {MONTH}",
            "itemListOrder": "https://schema.org/ItemListOrderDescending",
            "itemListElement": [{"@type": "ListItem", "position": c["pop"], "name": c["name"]} for c in f.CASINOS if c["vol"]][:23]}
title = f"Svenska casinon {MONTH} – jämför alla med licens | GoToCasino.se"
desc = (f"Jämför svenska casinon med licens från Spelinspektionen. Filtrera på Swish, snabba uttag, free spins och nya casinon. "
        f"Rangordnat efter hur många som googlar casinot i Sverige. Uppdaterad {UPDATED}.")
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
              "<strong>Reklam:</strong> Sidan kan innehålla annonslänkar. Vi kan få ersättning om du registrerar dig via dem. Det påverkar inte rangordningen. 18+.", 1)
h = h.replace("</style>", ".bar h1 .hc{font-weight:600}.lr .of .tm{display:block;font:400 12px/1.4 system-ui;color:var(--mut);margin-top:6px}</style>", 1)

h = h.replace("</style>", ".tr{font-weight:700;margin-left:6px;opacity:.85}.tr.up{color:#4ade80}.tr.dn{color:#f87171}</style>", 1)
# A–Ö-listan ligger på egen sida (/alla-casinon/)
h = re.sub(r'<section class="sec" id="a-o">.*?</section>', '', h, count=1, flags=re.S)
h = h.replace('href="#a-o"', 'href="/alla-casinon/"')
h = h.replace('<a href="/kontakt.html">Kontakt</a>', '<a href="/alla-casinon/">Alla casinon A–Ö</a> · <a href="/kontakt.html">Kontakt</a>', 1)
# Alla casinon visas direkt (ingen "Visa fler"-knapp)
h = h.replace('<button class="showmore" id="more" type="button">Visa fler casinon</button>', '')
h = h.replace("let lim=9;", "let lim=1e9;").replace("lim=9;upd();", "upd();")
h = h.replace("document.getElementById('more').hidden=n<=lim;", "")
h = h.replace("document.getElementById('more').addEventListener('click',()=>{lim+=9;upd();});", "")
assert "'more'" not in h and "showmore\" id" not in h
import common
h = common.add_footlinks(h)
open("index.html", "w", encoding="utf-8").write(h)
print("index.html byggd,", len(h), "tecken; filter:", counts)

# Bygger designförslag för startsidan under /forslag/ (noindex, inte i sitemap).
# Kör: python3 forslag.py
# OBS: bonus, uttagstider och betalmetoder nedan är EXEMPELDATA hämtad från andra
# jämförelsesajter (dec 2026). Kontrollera mot casinots egna villkor innan något går live.
import html
from common import YEAR
import json
import os
import re

e = html.escape
MONTH = "december 2026"
UPDATED = "15 december 2026"

# Befintliga sidor på sajten. Övriga kategorilänkar visas som "kommer".
LIVE_PAGES = {"/free-spins/", "/casino-med-snabba-uttag/", "/casino-med-swish/",
              "/casino-med-apple-pay/", "/live-casino/",
              "/recensioner/otto-casino/", "/recensioner/speedy-casino/",
              "/casino-utan-omsattningskrav/", "/recensioner/snurr-casino/", "/recensioner/svajpa/",
              "/recensioner/1x2/", "/recensioner/mr-vegas/", "/alla-casinon/", "/recensioner/paf/", "/recensioner/hajper/",
              "/recensioner/casinostugan/", "/recensioner/snabbare/",
              "/recensioner/unibet/", "/recensioner/maria-casino/", "/recensioner/lucky-casino/", "/recensioner/expekt/", "/recensioner/comeon/", "/recensioner/cherry-casino/",
              "/recensioner/svenska-spel-casino/", "/recensioner/korba/", "/recensioner/reviant/", "/recensioner/lodur/", "/recensioner/pronto-casino/", "/recensioner/vera-john/", "/recensioner/gogo-casino/", "/recensioner/jalla-casino/", "/recensioner/betmgm/", "/recensioner/golden-bull/", "/recensioner/jubla/", "/recensioner/kungaslottet/", "/recensioner/mega-riches/", "/recensioner/one-rush/", "/recensioner/spelklubben/", "/recensioner/casinolinjen/", "/recensioner/storspelare/", "/recensioner/bingo-com/", "/recensioner/wunderino/", "/nya-casinon/", "/casino-med-trustly/", "/kommande-casinon/", "/casinolicenser/", "/casino-utan-konto/", "/casino-bankid/", "/casino-lag-insattning/", "/casino-med-zimpler/", "/casino-med-paypal/", "/casino-bonus/", "/betalmetoder/", "/vilket-casino-vinner-man-mest-pa/", "/slots/", "/omsattningskrav/", "/casinon-med-samma-agare/", "/recensioner/happy-casino/", "/recensioner/mr-green/", "/recensioner/bethard/", "/recensioner/funkyspins/", "/recensioner/mega-fortune/", "/recensioner/playkasino/", "/recensioner/bet365/", "/recensioner/leovegas/", "/recensioner/videoslots/", "/recensioner/betsson/", "/recensioner/betsafe/", "/recensioner/casino-epic/", "/recensioner/chanz/", "/recensioner/duelz/", "/recensioner/ninja-casino/", "/recensioner/nyspins/", "/recensioner/yeti-casino/", "/spelleverantorer/"}

# name, sökningar/mån, swish, utan konto (Pay N Play/BankID), uttag, uttag_min (för sortering),
# min insättning, bonus (exempel), utan_omsattning, free_spins, nytt (lanseringsår), recension
C = [
    ("Bet365", 246000, True, False, "1–4 tim", 120, 50, "", False, False, None, "/recensioner/bet365/"),
    ("LeoVegas", 246000, True, False, "Inom minuter", 10, 100, "100 % upp till 4 000 kr + 100 free spins", False, True, None, "/recensioner/leovegas/"),
    ("Unibet", 201000, True, False, "Upp till 24 tim", 1440, 100, "", False, False, None, "/recensioner/unibet/"),
    ("Lucky Casino", 110000, True, True, "Direkt", 5, 100, "Ingen bonus, spela utan villkor", True, False, None, "/recensioner/lucky-casino/"),
    ("Expekt", 90500, True, False, "0–15 min", 15, 100, "100 % upp till 3 000 kr + 100 free spins", False, True, None, "/recensioner/expekt/"),
    ("Videoslots", 90500, False, False, "1–5 dagar", 2880, 100, "100 % upp till 2 000 kr + 11 free spins", False, True, None, "/recensioner/videoslots/"),
    ("Casinostugan", 74000, True, False, "0–2 bankdagar", 1440, 100, "100 % upp till 1 000 kr + 100 free spins", False, True, None, "/recensioner/casinostugan/"),
    ("Maria Casino", 74000, True, False, "Upp till 24 tim", 1440, 200, "", False, False, None, "/recensioner/maria-casino/"),
    ("Paf", 74000, True, False, "Max 15 min", 15, 100, "99 free spins utan omsättningskrav", True, True, None, "/recensioner/paf/"),
    ("Hajper", 60500, True, True, "Ca 15 min", 15, 100, "Sätt in 200 kr, spela för 800 kr + 10 free spins", False, True, None, "/recensioner/hajper/"),
    ("Happy Casino", 60500, True, True, "Direkt med Swish", 5, 100, "", False, False, None, "/recensioner/happy-casino/"),
    ("Mr Vegas", 49500, True, False, "Ca 2 min med Swish", 5, 100, "100 % upp till 2 000 kr + 11 free spins", False, True, None, "/recensioner/mr-vegas/"),
    ("Snabbare", 49500, True, True, "Under 5 min", 5, 100, "", False, False, None, "/recensioner/snabbare/"),
    ("Betsson", 40500, True, False, "Okänt", 9999, 100, "100 % upp till 1 000 kr + 50 freespins", False, True, None, "/recensioner/betsson/"),
    ("ComeOn", 40500, True, False, "0–2 bankdagar", 2880, 250, "300 % upp till 750 kr + 100 free spins", False, True, None, "/recensioner/comeon/"),
    ("Mr Green", 40500, False, False, "Okänt", 9999, 500, "Spela för 500 kr, få 50 free spins", False, True, None, "/recensioner/mr-green/"),
    ("Speedy Casino", 40500, True, False, "Direkt med Swish", 5, 100, "100 % upp till 1 000 kr", False, False, None, "/recensioner/speedy-casino/"),
    ("Cherry Casino", 33100, True, False, "Okänt", 9999, 100, "100 % upp till 1 500 kr", False, False, None, "/recensioner/cherry-casino/"),
    ("Svenska Spel Casino", 33100, True, False, "Direkt med Swish", 5, 25, "100 kr att spela för, utan omsättningskrav", True, False, None, "/recensioner/svenska-spel-casino/"),
    ("Bethard", 27100, True, False, "Ca 14 min med Swish", 15, 100, "100 % upp till 1 250 kr", False, False, None, "/recensioner/bethard/"),
    ("GoGo Casino", 27100, True, True, "Några minuter", 10, 100, "100 % upp till 3 000 kr + 150 free spins", False, True, None, "/recensioner/gogo-casino/"),
    ("Jalla Casino", 27100, True, True, "Direkt med Swish", 5, 100, "100 free spins vid insättning av 200 kr", False, True, None, "/recensioner/jalla-casino/"),
    ("Otto Casino", 27100, True, True, "Några minuter", 10, 200, "10 free spins utan insättning", False, True, None, "/recensioner/otto-casino/"),
    # Nya casinon 2026 (licens kontrollerad 15 dec 2026). Sökvolym okänd -> 0.
    ("Körba", 0, True, False, "Okänt", 9999, 100, "", False, False, "sep 2026", "/recensioner/korba/"),
    ("Svajpa", 0, True, False, "Direkt med Swish", 5, 100, "Ingen bonus, spela utan villkor", True, False, "jun 2026", "/recensioner/svajpa/"),
    ("FunkySpins", 0, False, False, "Okänt", 9999, 100, "", False, False, "maj 2026", "/recensioner/funkyspins/"),
    ("Snurr Casino", 0, True, False, "Okänt", 9999, 100, "Ingen bonus, spela utan villkor", True, False, "apr 2026", "/recensioner/snurr-casino/"),
    ("Reviant", 0, True, False, "0–2 bankdagar", 2880, 100, "300 % upp till 750 kr + 25 free spins", False, True, "apr 2026", "/recensioner/reviant/"),
    ("Mega Fortune", 0, False, True, "Okänt", 9999, 100, "", False, False, "apr 2026", "/recensioner/mega-fortune/"),
    ("PlayKasino", 0, False, False, "Okänt", 9999, 100, "Ingen bonus, spela utan villkor", True, False, "mar 2026", "/recensioner/playkasino/"),
    ("Lodur", 0, True, False, "Minuter med Swish", 15, 100, "", False, False, "feb 2026", "/recensioner/lodur/"),
]
KEYS = ["name", "vol", "swish", "nokonto", "uttag", "uttag_min", "mindep", "bonus", "nowager", "fs", "new", "review"]
CASINOS = [dict(zip(KEYS, c)) for c in C]
for i, c in enumerate(CASINOS):
    c["slug"] = re.sub(r"[^a-z0-9]+", "-", c["name"].lower().replace("ö", "o").replace("å", "a").replace("ä", "a")).strip("-")
    c["pop"] = i + 1
    m = re.search(r"upp till ([\d ]+) kr", c["bonus"])
    if m:
        c["bonus_kr"] = int(m.group(1).replace(" ", ""))
    elif "spela för 800 kr" in c["bonus"]:
        c["bonus_kr"] = 600
    elif c["bonus"].startswith("100 kr att spela"):
        c["bonus_kr"] = 100
    elif c["bonus"] and not c["bonus"].startswith("Ingen bonus"):
        c["bonus_kr"] = 0  # bara free spins
    else:
        c["bonus_kr"] = None
    c["bsort"] = -c["bonus_kr"] if c["bonus_kr"] is not None else 1

# Alla licensierade casinon (våra 23 + 85 kandidater i AffiliationCloud, licenskoll 15 dec 2026)
ALL_LICENSED = sorted(set("""10bet 1x2 44Aces|Casinolinjen|Ahti Games|Bacana Play|Betinia|BetMGM|Betsafe|Bingo.com|Campobet|CasinoAndFriends|CasinoCasino|Casino Epic|Casumo|Chanz|Coolbet|DBET|Duelz|EUcasino|Fastbet|Flax|Frank Casino|Frank & Fred|Fun Casino|FunkySpins|Golden Bull|Hyper Casino|Interwetten|Jubla|Klirr Casino|Körba|Kungaslottet|Lodur|Lord Ping|Lottoland|Lucky Louis|LuckyVegas|Luna Casino|Lyllo Casino|Mega Fortune|Megariches|Megaways Casino|Momang Casino|Ninja Casino|No Bonus Casino|NordicBet|NYspins|One Rush|PlayJango|PlayKasino|PlayOJO|Pop Casino|Premier Live Casino|Pronto Casino|ProntoLive|Queen Vegas|Quick Casino|Race Casino|Red Kings|Reviant|Royale500|Slingo|SlotsMagic|Snurr Casino|SpeedyBet|Spelklubben|Spin Genie|Storspelare|Svajpa|Swift Casino|Swiper|Tipwin|Turbonino|Vbet|Vera&John|VoodooDreams|Winlandia|Wunderino|X3000|Yako Casino|Yeti Casino|YoYo Casino""".replace("10bet 1x2 ", "10bet|1x2|").split("|")) | {c["name"] for c in CASINOS[:23]}, key=lambda s: s.lower())

CATS = [  # (namn, url, sökord/mån enligt Semrush, kort text)
    ("Snabba uttag", "/casino-med-snabba-uttag/", "12 100", "Pengarna ute på minuter"),
    ("Casino med Swish", "/casino-med-swish/", "5 400", "Sätt in och ta ut med Swish"),
    ("Live casino", "/live-casino/", "14 800", "Roulette, blackjack, game shows"),
    ("Free spins", "/free-spins/", "", "Gratissnurr, även utan insättning"),
    ("Utan omsättningskrav", "/casino-utan-omsattningskrav/", "2 400", "Vinsten är din direkt"),
    ("Nya casinon 2026", "/nya-casinon/", "4 400", "Nylanserat med svensk licens"),
    ("Utan konto (BankID)", "/casino-utan-konto/", "8 100", "Spela direkt med BankID"),
    ("Casino med Trustly", "/casino-med-trustly/", "", "Direkt från banken"),
    ("Apple Pay", "/casino-med-apple-pay/", "1 900", "Betala med telefonen"),
    ("Låg insättning", "/casino-lag-insattning/", "", "Från 25–100 kr"),
    ("Mobilcasino", "/mobilcasino/", "", "Bäst i mobilen"),
    ("Alla casinon A–Ö", "#a-o", "", f"{len(ALL_LICENSED)} med svensk licens"),
]

TABS = [  # (id, flik, urval, länk till kategorisida)
    ("pop", "Populärast", lambda c: c["vol"] > 0, ("Se hela topplistan", "#topplista")),
    ("swish", "Swish", lambda c: c["swish"], ("Alla casinon med Swish", "/casino-med-swish/")),
    ("fast", "Snabba uttag", lambda c: c["uttag_min"] <= 15, ("Alla casinon med snabba uttag", "/casino-med-snabba-uttag/")),
    ("nowager", "Utan omsättningskrav", lambda c: c["nowager"], ("Alla utan omsättningskrav", "/casino-utan-omsattningskrav/")),
    ("fs", "Free spins", lambda c: c["fs"], ("Alla free spins", "/free-spins/")),
    ("new", "Nya casinon", lambda c: bool(c["new"]), (f"Alla nya casinon {YEAR}", "/nya-casinon/")),
    ("nokonto", "Utan konto", lambda c: c["nokonto"], ("Alla casinon utan konto", "/casino-utan-konto/")),
]


def href(url):
    return url if (url in LIVE_PAGES or url.startswith("#")) else "#kommer"


def soon(url):
    return "" if (url in LIVE_PAGES or url.startswith("#")) else ' <small class="soon">kommer</small>'


def color(name):
    h = sum(ord(ch) * (i + 7) for i, ch in enumerate(name)) % 360
    return f"hsl({h} 55% 38%)"


def mono(c):
    letters = "".join(w[0] for w in c["name"].replace("Casino", "").split()[:2]).upper() or c["name"][:2]
    return f'<span class="logo-m" style="background:{color(c["name"])}" aria-hidden="true">{e(letters[:2])}</span>'


def chips(c):
    out = []
    if c["swish"]:
        out.append('<span class="pm">Swish</span>')
    if c["nokonto"]:
        out.append('<span class="pm">BankID utan konto</span>')
    out.append('<span class="pm">Trustly</span>')
    return "".join(out)


def cta(c, cls="cta"):
    # Platshållare tills affiliatelänk finns. rel=sponsored när riktig länk läggs in.
    return f'<a class="{cls}" href="#kommer" rel="sponsored nofollow noopener" data-casino="{e(c["slug"])}">Till {e(c["name"])}</a>'


RG = ('<p class="rgl">Reklamlänk · 18+ · Spela ansvarsfullt · <a href="https://stodlinjen.se/">stodlinjen.se</a> · '
      '<a href="https://www.spelpaus.se/">spelpaus.se</a> · Regler och villkor gäller</p>')


def bonus_html(c):
    if c["bonus"]:
        return f'<p class="bonus">{e(c["bonus"])}</p>'
    return '<p class="bonus muted">Välkomsterbjudande visas när vi läst villkoren</p>'


def review_link(c):
    if c["review"]:
        return f'<a class="rev" href="{c["review"]}">Läs recension</a>'
    return '<span class="rev muted">Recension kommer</span>'


HEAD = '''<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23c8242f'/%3E%3Ctext x='16' y='22' font-size='16' font-family='sans-serif' font-weight='700' fill='white' text-anchor='middle'%3EGT%3C/text%3E%3C/svg%3E">
<style>{css}</style>
</head><body>
<div class="demo">FÖRSLAG {letter} – bara för granskning, syns inte i Google. Bonusar, uttagstider och betalmetoder är exempeldata som ska kontrolleras mot casinonas villkor. <a href="/forslag/">Alla förslag</a> · <a href="/forslag/a/">A</a> · <a href="/forslag/b/">B</a> · <a href="/forslag/c/">C</a> · <a href="/forslag/d/">D</a> · <a href="/forslag/e/">E</a> · <a href="/forslag/f/">F</a> · <a href="/forslag/g/">G (mörk)</a> · <a href="/forslag/h/">H (ljus)</a> · <a href="/forslag/farg/">10 färger</a> · <a href="/forslag/i/">I (liststil)</a></div>
'''

FOOT = '''<footer><div class="fw">
<div class="rgrow"><span class="age" aria-label="Åldersgräns 18 år">18+</span>
<a class="rglogo" href="https://www.spelpaus.se/">Spelpaus.se</a>
<a class="rglogo img" href="https://stodlinjen.se/"><img src="/img/stodlinjen.svg" alt="Stödlinjen" width="86" height="28"></a>
<a class="rglogo img" href="https://www.spelinspektionen.se/"><img src="/img/spelinspektionen.svg" alt="Spelinspektionen" width="39" height="28"></a></div>
<p><strong>18+</strong> | Spela ansvarsfullt | <a href="https://stodlinjen.se/">www.stodlinjen.se</a> | <a href="https://www.spelpaus.se/">www.spelpaus.se</a> | Regler och villkor gäller</p>
<p>Spel om pengar kan vara beroendeframkallande. Behöver du stöd? Ring Stödlinjen på 020-81 91 00. Du kan stänga av dig från allt licensierat spel i Sverige på Spelpaus.se.</p>
<p>GoToCasino.se är en jämförelsesajt. Länkar till casinon är annonslänkar och vi kan få ersättning om du registrerar dig. Ersättningen påverkar inte rangordningen. Vi listar bara casinon med svensk licens från Spelinspektionen.</p>
<p><a href="/kontakt.html">Kontakt</a> · <a href="/integritetspolicy.html">Integritetspolicy</a> · © 2026 GoToCasino.se</p>
</div></footer>
'''

MENU = [
    ("Casinon", [("Topplista " + MONTH, "#topplista"), (f"Nya casinon {YEAR}", "/nya-casinon/"), ("Kommande casinon", "/kommande-casinon/"), ("Licenstracker", "/casinolicenser/"), ("Samma ägare", "/casinon-med-samma-agare/"), ("Snabba uttag", "/casino-med-snabba-uttag/"),
                 ("Utan konto (BankID)", "/casino-utan-konto/"), ("Låg insättning", "/casino-lag-insattning/"), ("Mobilcasino", "/mobilcasino/"), ("Alla casinon A–Ö", "#a-o")]),
    ("Bonusar", [("Free spins", "/free-spins/"), ("Utan omsättningskrav", "/casino-utan-omsattningskrav/"), ("Casinobonus", "/casino-bonus/"), ("Omsättningskrav", "/omsattningskrav/")]),
    ("Betalning", [("Swish", "/casino-med-swish/"), ("Trustly", "/casino-med-trustly/"), ("Apple Pay", "/casino-med-apple-pay/"), ("BankID", "/casino-bankid/"), ("Zimpler", "/casino-med-zimpler/"), ("PayPal", "/casino-med-paypal/")]),
    ("Spel", [("Live casino", "/live-casino/"), ("Slots och RTP", "/slots/"), ("Spelleverantörer", "/spelleverantorer/")]),
    ("Recensioner", [("1X2", "/recensioner/1x2/"), ("BetMGM", "/recensioner/betmgm/"), ("Betsafe", "/recensioner/betsafe/"), ("Bingo.com", "/recensioner/bingo-com/"), ("Casino Epic", "/recensioner/casino-epic/"), ("Casinolinjen", "/recensioner/casinolinjen/"), ("Casinostugan", "/recensioner/casinostugan/"), ("Chanz", "/recensioner/chanz/"), ("Cherry Casino", "/recensioner/cherry-casino/"), ("ComeOn", "/recensioner/comeon/"), ("Duelz", "/recensioner/duelz/"), ("Expekt", "/recensioner/expekt/"), ("GoGo Casino", "/recensioner/gogo-casino/"), ("Golden Bull", "/recensioner/golden-bull/"), ("Hajper", "/recensioner/hajper/"), ("Jalla Casino", "/recensioner/jalla-casino/"), ("Jubla", "/recensioner/jubla/"), ("Kungaslottet", "/recensioner/kungaslottet/"), ("Körba", "/recensioner/korba/"), ("Lodur", "/recensioner/lodur/"), ("Lucky Casino", "/recensioner/lucky-casino/"), ("Maria Casino", "/recensioner/maria-casino/"), ("Mega Riches", "/recensioner/mega-riches/"), ("Mr Vegas", "/recensioner/mr-vegas/"), ("Ninja Casino", "/recensioner/ninja-casino/"), ("NYspins", "/recensioner/nyspins/"), ("One Rush", "/recensioner/one-rush/"), ("Otto Casino", "/recensioner/otto-casino/"), ("Paf", "/recensioner/paf/"), ("Pronto Casino", "/recensioner/pronto-casino/"), ("Reviant", "/recensioner/reviant/"), ("Snabbare", "/recensioner/snabbare/"), ("Snurr Casino", "/recensioner/snurr-casino/"), ("Speedy Casino", "/recensioner/speedy-casino/"), ("Spelklubben", "/recensioner/spelklubben/"), ("Storspelare", "/recensioner/storspelare/"), ("Svajpa", "/recensioner/svajpa/"), ("Svenska Spel Casino", "/recensioner/svenska-spel-casino/"), ("Unibet", "/recensioner/unibet/"), ("Vera&John", "/recensioner/vera-john/"), ("Wunderino", "/recensioner/wunderino/"), ("Yeti Casino", "/recensioner/yeti-casino/")]),
]


def menu_html():
    out = []
    for top, items in MENU:
        li = "".join(f'<li><a href="{href(u)}">{e(n)}{soon(u)}</a></li>' for n, u in items)
        out.append(f'<li class="dd"><button type="button" aria-expanded="false">{top} ▾</button><ul>{li}</ul></li>')
    return '<nav class="mm" aria-label="Huvudmeny"><ul>' + "".join(out) + '</ul></nav>'


MENU_JS = '''document.querySelectorAll('.mm button').forEach(b=>b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';document.querySelectorAll('.mm button').forEach(x=>x.setAttribute('aria-expanded','false'));b.setAttribute('aria-expanded',String(!o));}));
document.addEventListener('click',ev=>{if(!ev.target.closest('.mm'))document.querySelectorAll('.mm button').forEach(x=>x.setAttribute('aria-expanded','false'));});
document.querySelectorAll('a[href="#kommer"]').forEach(a=>a.addEventListener('click',ev=>{ev.preventDefault();a.classList.add('pulse');setTimeout(()=>a.classList.remove('pulse'),900);}));'''

FAQ = [
    ("Vilket casino är bäst i Sverige?", "Det beror på vad du vill ha. Vill du ha pengarna snabbt, välj ett casino med snabba uttag. Vill du slippa villkor, välj ett utan omsättningskrav. Alla casinon på listan har svensk licens."),
    ("Är vinster från svenska casinon skattefria?", "Ja. Vinster från casinon med svensk licens, eller licens inom EU/EES, är skattefria för dig som spelare i Sverige."),
    ("Hur vet jag att ett casino har svensk licens?", "Kolla Spelinspektionens licensregister. Vi kontrollerar alla casinon på listan där varje månad. Casinon med svensk licens ska också visa Spelpaus, Spelgränser och Självtest överst på sidan."),
    ("Kan jag sätta in pengar med Swish?", "Ja, hos många svenska casinon. Uttag med Swish erbjuds hos färre. Se fliken Swish ovan eller vår guide om casino med Swish."),
    ("Hur många bonusar får man på ett svenskt casino?", "Enligt spellagen får ett casino bara ge dig en bonus, och bara första gången du spelar där. Därför är villkoren för välkomstbonusen viktiga."),
]


def faq_html():
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    body = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    return body + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'


def az_html():
    groups = {}
    for n in ALL_LICENSED:
        k = n[0].upper()
        k = "0–9" if k.isdigit() else k
        groups.setdefault(k, []).append(n)
    jump = "".join(f'<a href="#az-{e(k)}">{e(k)}</a>' for k in groups)
    body = "".join(f'<div class="azg" id="az-{e(k)}"><h3>{e(k)}</h3><ul>' + "".join(f"<li>{e(n)}</li>" for n in v) + "</ul></div>" for k, v in groups.items())
    return f'<div class="azjump">{jump}</div><div class="az">{body}</div>'


# ---------------------------------------------------------------- Förslag A
CSS_COMMON = '''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0}
.demo{background:#ffd84d;color:#222;font:600 13px/1.4 system-ui,sans-serif;padding:8px 16px;text-align:center}.demo a{color:#222}
.soon{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;opacity:.6;margin-left:4px}
.pulse{outline:3px solid #ffd84d!important}
.mm>ul{list-style:none;margin:0;padding:0;display:flex;gap:4px;flex-wrap:wrap}.dd{position:relative}
.dd button{font:inherit;background:none;border:0;color:inherit;padding:8px 12px;border-radius:8px;cursor:pointer;font-weight:600}
.dd ul{display:none;position:absolute;z-index:20;top:100%;left:0;min-width:230px;list-style:none;margin:4px 0 0;padding:8px;border-radius:12px;box-shadow:0 12px 30px rgba(0,0,0,.25)}
.dd button[aria-expanded="true"]+ul{display:block}.dd ul a{display:block;padding:7px 10px;border-radius:8px;text-decoration:none;color:inherit}
footer{padding:28px 0 40px;font:13px/1.6 system-ui,sans-serif}.fw{max-width:1100px;margin:0 auto;padding:0 20px}
.rgrow{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center;margin-bottom:8px}
.age{border:2px solid currentColor;border-radius:50%;width:34px;height:34px;display:inline-grid;place-items:center;font-weight:800}
.rglogo{display:inline-flex;align-items:center;background:#fff;color:#111;border-radius:8px;padding:5px 10px;text-decoration:none;font-weight:700;line-height:1}.rglogo img{height:26px;width:auto}
.logo-m{display:inline-grid;place-items:center;width:56px;height:56px;border-radius:14px;color:#fff;font:800 18px system-ui,sans-serif;flex:none}
.pm{display:inline-block;font-size:11px;font-weight:700;padding:3px 8px;border-radius:999px;margin:0 4px 4px 0}
.rgl{font-size:11px;margin:6px 0 0;opacity:.75}.rgl a{color:inherit}
details{border-radius:10px;padding:12px 16px;margin:8px 0}summary{cursor:pointer;font-weight:700}
.azjump{display:flex;flex-wrap:wrap;gap:4px;margin:8px 0 14px}.azjump a{display:inline-grid;place-items:center;min-width:30px;height:30px;border-radius:6px;text-decoration:none;font-weight:700}
.az{columns:4 180px;column-gap:24px}.azg{break-inside:avoid;margin-bottom:12px}.azg h3{margin:0 0 4px;font-size:15px}.azg ul{list-style:none;margin:0;padding:0;font-size:14px;line-height:1.7}
'''

CSS_A = CSS_COMMON + '''
:root{--bg:#07201a;--s:#0f3329;--s2:#134034;--ink:#f2f7f4;--mut:#a9c2b8;--line:#1f5242;--acc:#c8242f;--gold:#f4c250}
body{background:radial-gradient(1200px 500px at 50% -120px,#134a3a 0,transparent 70%),var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--gold)}.w{max-width:1100px;margin:0 auto;padding:0 20px}
.adbar{background:#2b2410;color:#f3e2a6;font-size:13px;padding:7px 0}
header{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:16px 0}
.logo{font:800 24px "Avenir Next","Segoe UI",system-ui;text-decoration:none;color:var(--ink)}.logo span{color:var(--gold)}
.dd ul{background:#0b2e25;border:1px solid var(--line)}.dd ul a:hover,.dd button:hover{background:var(--s2)}
.hero{display:grid;grid-template-columns:1.4fr 1fr;gap:24px;align-items:center;padding:22px 26px;border:1px solid var(--line);border-radius:18px;background:linear-gradient(135deg,#0f3b2e,#0b2a21 60%,#2a0d12 150%)}
.hero h1{font:800 clamp(28px,4.4vw,44px)/1.1 "Avenir Next","Segoe UI",system-ui;margin:6px 0 10px;letter-spacing:-.02em}.hero h1 em{font-style:normal;color:var(--gold)}
.eb{display:inline-block;background:var(--acc);color:#fff;font-weight:800;font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:4px 10px;border-radius:999px}
.by{font-size:13px;color:var(--mut)}.trust{list-style:none;margin:0;padding:0;display:grid;gap:8px}.trust li{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:10px 12px;font-size:14px}.trust b{color:var(--gold)}
.tiles{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:16px 0}.tiles a{display:block;text-decoration:none;color:var(--ink);background:var(--s);border:1px solid var(--line);border-radius:12px;padding:12px;font-weight:700;font-size:14px}.tiles a small{display:block;color:var(--mut);font-weight:400;font-size:12px}.tiles a:hover{border-color:var(--gold)}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:4px 0 10px;position:sticky;top:0;background:var(--bg);z-index:10}
.tab{font:700 14px system-ui;white-space:nowrap;border:1px solid var(--line);background:var(--s);color:var(--mut);padding:9px 14px;border-radius:999px;cursor:pointer}.tab[aria-selected="true"]{background:var(--gold);color:#2a1d00;border-color:var(--gold)}
.tab .n{opacity:.6;font-weight:600;margin-left:4px}
.panel[hidden]{display:none}.list{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.row{display:grid;grid-template-columns:34px 56px 1.3fr 1.1fr auto;gap:6px 16px;align-items:center;padding:14px 16px;background:var(--s);border:1px solid var(--line);border-radius:14px}
.row.top{background:linear-gradient(135deg,#1a4a3a,var(--s));border-color:#8a6d22}
.rk{font:800 20px system-ui;color:var(--gold);text-align:center}
.nm{font:800 18px system-ui;margin:0}.bonus{margin:2px 0 0;font-size:15px}.muted{color:var(--mut);font-style:italic;font-size:13px}
.facts{font-size:13px;color:var(--mut)}.facts b{color:var(--ink)}
.pm{background:rgba(62,214,163,.14);color:#7ff0c6;border:1px solid rgba(62,214,163,.35)}
.cta{display:inline-block;background:var(--acc);color:#fff;padding:12px 18px;border-radius:10px;text-decoration:none;font-weight:800;white-space:nowrap;box-shadow:0 3px 0 #7d1119;text-align:center}
.rev{display:block;font-size:12px;margin-top:6px;text-align:center}
.row .rgl{grid-column:3/-1}.more{margin:12px 0 0}.more a{font-weight:700}
.badge{display:inline-block;font-size:11px;font-weight:800;color:#2a1d00;background:var(--gold);border-radius:6px;padding:2px 6px;margin-left:6px;vertical-align:middle}
h2{font:800 26px/1.2 "Avenir Next","Segoe UI",system-ui;margin:40px 0 12px}
.box{background:#0b2e25;border:1px solid var(--line);border-radius:14px;padding:6px 22px 18px;margin-top:28px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.grid3 a{display:block;background:var(--s);border:1px solid var(--line);border-radius:12px;padding:14px;text-decoration:none;color:var(--ink)}.grid3 a b{display:block}.grid3 a span{font-size:13px;color:var(--mut)}
details{background:var(--s);border:1px solid var(--line)}.azjump a{background:var(--s);color:var(--ink)}
.sticky{display:none}
footer{background:#041510;color:var(--mut);border-top:1px solid var(--line);margin-top:50px}footer a{color:var(--gold)}
@media (max-width:820px){.hero{grid-template-columns:1fr;padding:16px 18px}.trust{display:none}.tiles{display:flex;overflow-x:auto}.tiles a{min-width:150px}.grid3{grid-template-columns:1fr 1fr}
.row{grid-template-columns:28px 48px 1fr}.row .facts,.row .ctaw,.row .rgl{grid-column:1/-1}.logo-m{width:48px;height:48px}.cta{display:block}
.sticky{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:30;background:#0b2e25;border-top:1px solid var(--line);padding:10px 14px;gap:10px;align-items:center;justify-content:space-between;font-size:13px}.sticky .cta{display:inline-block;padding:10px 14px}body{padding-bottom:70px}}
'''


def row_a(c, i, top):
    facts = (f'<div class="facts">Uttag: <b>{e(c["uttag"])}</b><br>Min. insättning: <b>{c["mindep"]} kr</b><br>{chips(c)}</div>')
    newb = f'<span class="badge">Ny {e(c["new"])}</span>' if c["new"] else ""
    return (f'<li class="row{" top" if top else ""}"><span class="rk">{i}</span>{mono(c)}'
            f'<div><h3 class="nm">{e(c["name"])}{newb}</h3>{bonus_html(c)}</div>{facts}'
            f'<div class="ctaw">{cta(c)}{review_link(c)}</div>{RG}</li>')


def build_a():
    tabs, panels = [], []
    for k, (tid, label, f, (more_t, more_u)) in enumerate(TABS):
        sel = [c for c in CASINOS if f(c)]
        if tid == "fast":
            sel.sort(key=lambda c: c["uttag_min"])
        tabs.append(f'<button class="tab" role="tab" id="t-{tid}" aria-controls="p-{tid}" aria-selected="{"true" if k == 0 else "false"}">{label}<span class="n">{len(sel)}</span></button>')
        rows = "".join(row_a(c, i, i <= 3) for i, c in enumerate(sel[:10], 1))
        panels.append(f'<div class="panel" role="tabpanel" id="p-{tid}" aria-labelledby="t-{tid}"{"" if k == 0 else " hidden"}><ol class="list">{rows}</ol>'
                      f'<p class="more"><a href="{href(more_u)}">{e(more_t)} →</a>{soon(more_u)}</p></div>')
    tiles = "".join(f'<a href="{href(u)}">{e(n)}{soon(u)}<small>{e(t)}</small></a>' for n, u, _, t in CATS[:6])
    grid = "".join(f'<a href="{href(u)}"><b>{e(n)}{soon(u)}</b><span>{e(t)}</span></a>' for n, u, _, t in CATS)
    top10 = "".join(f'<li>{e(c["name"])} – {c["vol"]:,} sökningar/mån</li>'.replace(",", " ") for c in CASINOS[:10])
    first = CASINOS[0]
    body = f'''<div class="adbar"><div class="w"><strong>Reklam:</strong> Sidan innehåller annonslänkar. Vi kan få ersättning om du registrerar dig. Det påverkar inte rangordningen. <a href="#metod">Så rankar vi</a></div></div>
<div class="w"><header><a class="logo" href="/">GoTo<span>Casino</span>.se</a>{menu_html()}</header>
<section class="hero"><div><span class="eb">Topplista {MONTH}</span>
<h1>Bästa <em>svenska casinon</em> 2026</h1>
<p>Jämför {len(ALL_LICENSED)} casinon med svensk licens. Välj flik efter det som är viktigast för dig: Swish, snabba uttag eller inga omsättningskrav.</p>
<p class="by">Av redaktionen · Uppdaterad {UPDATED} · Licenser kontrollerade mot Spelinspektionen</p></div>
<ul class="trust"><li><b>✓ Bara svensk licens.</b> Vinster är skattefria.</li><li><b>✓ Uppdateras varje månad</b> med verklig sökdata.</li><li><b>✓ Ingen köpt placering.</b> Ersättning påverkar inte ordningen.</li></ul></section>
<nav class="tiles" aria-label="Kategorier">{tiles}</nav>
<section id="topplista"><div class="tabs" role="tablist" aria-label="Välj urval">{"".join(tabs)}</div>{"".join(panels)}</section>
<section class="box"><h2>Hitta casino efter kategori</h2><div class="grid3">{grid}</div></section>
<section class="box"><h2>Månadens mest sökta casinon</h2><p>Så här många söker på varje casino per månad i Sverige (Semrush, {MONTH}).</p><ol>{top10}</ol></section>
<section class="box" id="metod"><h2>Så rankar vi</h2><ul><li>Bara casinon med aktiv svensk licens, kontrollerad varje månad.</li><li>Fliken Populärast sorteras efter hur många som söker på casinot i Sverige.</li><li>Övriga flikar visar casinon som har just den egenskapen, t.ex. Swish eller uttag inom 15 minuter.</li><li>Ersättning från casinon påverkar inte ordningen.</li></ul></section>
<section class="box" id="a-o"><h2>Alla casinon med svensk licens A–Ö</h2>{az_html()}</section>
<section class="box"><h2>Vanliga frågor</h2>{faq_html()}</section></div>
<div class="sticky" aria-label="Snabbval"><span>Nr 1 just nu: <b>{e(first["name"])}</b><br><span style="opacity:.7">18+ · Reklamlänk · Regler gäller</span></span>{cta(first)}</div>
{FOOT}
<script>{MENU_JS}
const tabs=[...document.querySelectorAll('.tab')];tabs.forEach(t=>t.addEventListener('click',()=>{{tabs.forEach(x=>{{x.setAttribute('aria-selected','false');document.getElementById(x.getAttribute('aria-controls')).hidden=true;}});t.setAttribute('aria-selected','true');document.getElementById(t.getAttribute('aria-controls')).hidden=false;}}));</script>
</body></html>'''
    return HEAD.format(title="Förslag A – Topplista med flikar | GoToCasino.se", css=CSS_A, letter="A") + body


# ---------------------------------------------------------------- Förslag B
CSS_B = CSS_COMMON + '''
:root{--ink:#14213d;--mut:#5b6785;--line:#e3e8f2;--bg:#f6f8fc;--acc:#0f9d6b;--acc2:#0b7a53;--hi:#ff5a5f}
body{background:var(--bg);color:var(--ink);font:16px/1.6 "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:#1d5bd6}.w{max-width:1100px;margin:0 auto;padding:0 20px}
.top{background:#fff;border-bottom:1px solid var(--line)}header{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:12px 0}
.logo{font:800 22px system-ui;text-decoration:none;color:var(--ink)}.logo span{color:var(--acc)}
.dd ul{background:#fff;border:1px solid var(--line)}.dd ul a:hover,.dd button:hover{background:#eef3fb}
.ad{font-size:12px;color:var(--mut);padding:6px 0;border-bottom:1px solid var(--line);background:#fffbe8}
.hero{text-align:center;padding:40px 0 20px}.hero h1{font:800 clamp(30px,5vw,50px)/1.08 system-ui;letter-spacing:-.03em;margin:0 0 10px}.hero h1 span{color:var(--acc)}
.hero p{color:var(--mut);max-width:60ch;margin:0 auto}.by{font-size:13px;color:var(--mut);margin-top:8px}
.q{font-weight:800;margin:26px 0 10px}.filters{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
.f{font:600 15px system-ui;border:2px solid var(--line);background:#fff;color:var(--ink);border-radius:14px;padding:10px 16px;cursor:pointer}.f[aria-pressed="true"]{border-color:var(--acc);background:#e7f7f0;color:var(--acc2)}
.f::before{content:"＋ ";opacity:.5}.f[aria-pressed="true"]::before{content:"✓ ";opacity:1}
.bar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin:22px 0 10px;font-size:14px;color:var(--mut)}.bar b{color:var(--ink);font-size:18px}
.bar select{font:inherit;padding:6px 10px;border-radius:8px;border:1px solid var(--line);background:#fff}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;list-style:none;margin:0;padding:0}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:8px;box-shadow:0 2px 6px rgba(20,33,61,.04)}
.card[hidden]{display:none}.card .h{display:flex;gap:12px;align-items:center}.card .nm{font:800 18px system-ui;margin:0}.card .pos{font-size:12px;color:var(--mut)}
.bonus{font-weight:700;margin:0;min-height:2.6em}.muted{color:var(--mut);font-weight:400;font-style:italic;font-size:14px}
.kv{display:grid;grid-template-columns:1fr 1fr;gap:6px;font-size:13px}.kv div{background:var(--bg);border-radius:10px;padding:6px 10px}.kv small{display:block;color:var(--mut)}
.pm{background:#eef3fb;color:#2a4a8a}
.cta{display:block;text-align:center;background:var(--acc);color:#fff;padding:12px;border-radius:12px;text-decoration:none;font-weight:800;margin-top:auto}.cta:hover{background:var(--acc2)}
.rev{font-size:13px;text-align:center}.newtag{font-size:11px;font-weight:800;background:var(--hi);color:#fff;border-radius:6px;padding:2px 6px;margin-left:6px}
.showmore{display:block;margin:16px auto 0;font:700 15px system-ui;border:2px solid var(--ink);background:#fff;border-radius:12px;padding:10px 22px;cursor:pointer}
.none{text-align:center;color:var(--mut);padding:30px}
h2{font:800 28px/1.2 system-ui;letter-spacing:-.02em;margin:50px 0 14px}
.best{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.bk{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}.bk h3{margin:0 0 8px;font-size:17px}
.bk ol{margin:0 0 8px;padding-left:20px}.bk li{margin:4px 0}.bk li small{color:var(--mut)}.bk>a{font-weight:700;font-size:14px}
.sec{background:#fff;border:1px solid var(--line);border-radius:18px;padding:6px 24px 20px;margin-top:20px}
details{background:var(--bg)}.azjump a{background:var(--bg);color:var(--ink)}
footer{background:#14213d;color:#c9d3ea;margin-top:50px}footer a{color:#9cc2ff}
@media (max-width:900px){.cards,.best{grid-template-columns:1fr 1fr}}@media (max-width:600px){.cards,.best{grid-template-columns:1fr}.hero{text-align:left}.filters{justify-content:flex-start}}
'''


def card_b(c):
    attrs = " ".join(f'data-{k}="{1 if v else 0}"' for k, v in [("swish", c["swish"]), ("fast", c["uttag_min"] <= 15), ("nowager", c["nowager"]), ("fs", c["fs"]), ("new", c["new"]), ("nokonto", c["nokonto"]), ("low", c["mindep"] < 100), ("big", (c["bonus_kr"] or 0) >= 2000)])
    newb = f'<span class="newtag">NY</span>' if c["new"] else ""
    pos = (f'<span title="Baserat på hur många som googlar casinots namn i Sverige (Semrush, {MONTH})">#{c["pop"]} mest googlade casinot i Sverige*</span>'
           if c["vol"] else f'Nytt casino, lanserat {e(c["new"] or "")}')
    return (f'<li class="card" {attrs} data-pop="{c["pop"]}" data-uttag="{c["uttag_min"]}" data-dep="{c["mindep"]}" data-bonus="{c["bsort"]}" data-name="{e(c["name"].lower())}">'
            f'<div class="h">{mono(c)}<div><h3 class="nm">{e(c["name"])}{newb}</h3><div class="pos">{pos}</div></div></div>'
            f'{bonus_html(c)}<div class="kv"><div><small>Uttag</small>{e(c["uttag"])}</div><div><small>Min. insättning</small>{c["mindep"]} kr</div></div>'
            f'<div>{chips(c)}</div>{cta(c)}{review_link(c)}{RG}</li>')


def build_b(css=None, letter="B", title="Förslag B – Hitta rätt casino (filter) | GoToCasino.se", motm=""):
    flt = [("swish", "Swish"), ("fast", "Snabba uttag"), ("nowager", "Utan omsättningskrav"), ("fs", "Free spins"), ("nokonto", "Utan konto"), ("big", "Högst bonus (från 2 000 kr)"), ("low", "Insättning under 100 kr"), ("new", "Nytt casino")]
    fbtn = "".join(f'<button type="button" class="f" data-f="{k}" data-l="{n}" aria-pressed="false">{n}</button>' for k, n in flt)
    cards = "".join(card_b(c) for c in CASINOS)
    best = []
    for tid, label, f, (more_t, more_u) in TABS[1:]:
        sel = [c for c in CASINOS if f(c)]
        if tid == "fast":
            sel.sort(key=lambda c: c["uttag_min"])
        li = "".join(f'<li><b>{e(c["name"])}</b> <small>{e(c["uttag"] if tid == "fast" else c["bonus"])}</small></li>' for c in sel[:3])
        best.append(f'<div class="bk"><h3>Topp 3: {e(label)}</h3><ol>{li}</ol><a href="{href(more_u)}">{e(more_t)} →</a>{soon(more_u)}</div>')
    grid = "".join(f'<li><a href="{href(u)}">{e(n)}</a>{soon(u)}</li>' for n, u, _, t in CATS)
    body = f'''<div class="ad"><div class="w"><strong>Reklam:</strong> annonslänkar förekommer. Vi kan få ersättning, men det påverkar inte vilka casinon som visas. 18+.</div></div>
<div class="top"><div class="w"><header><a class="logo" href="/">GoTo<span>Casino</span>.se</a>{menu_html()}</header></div></div>
<div class="w">{motm}<section class="hero"><h1>Hitta <span>rätt casino</span> på 10 sekunder</h1>
<p>Alla {len(ALL_LICENSED)} casinon med svensk licens. Välj det som är viktigast för dig så visar vi bara de som passar.</p>
<p class="by">Uppdaterad {UPDATED} · Licenser kontrollerade mot Spelinspektionen</p>
<p class="q">Vad är viktigast för dig?</p><div class="filters" role="group" aria-label="Filter">{fbtn}</div></section>
<div class="bar" id="topplista"><span><b id="cnt">{len(CASINOS)}</b> casinon matchar</span><label>Sortera: <select id="sort"><option value="pop">Populärast</option><option value="uttag">Snabbast uttag</option><option value="dep">Lägst insättning</option><option value="name">Namn A–Ö</option></select></label></div>
<ul class="cards" id="cards">{cards}</ul><p class="note" style="font-size:12px;color:var(--mut);margin:10px 0 0">* Placeringen bygger på hur många som googlar casinots namn i Sverige per månad (Semrush, databas Sverige, {MONTH}, uppdaterad {UPDATED}). Den är inget betyg och betyder inte att casinot är bäst. Ersättning påverkar inte ordningen. <a href="/sa-rankar-vi/">Så rankar vi</a>.</p><p class="none" id="none" hidden>Inget casino matchar alla val. Ta bort ett filter.</p>
<button class="showmore" id="more" type="button">Visa fler casinon</button>
<h2>Bäst i varje kategori</h2><div class="best">{"".join(best)}</div>
<section class="sec"><h2>Alla guider</h2><ul>{grid}</ul></section>
<section class="sec" id="a-o"><h2>Alla casinon med svensk licens A–Ö</h2>{az_html()}</section>
<section class="sec" id="metod"><h2>Så jämför vi</h2><p>Vi listar bara casinon med giltig svensk licens och kontrollerar registret varje månad. Standardordningen är efter hur många som söker på casinot i Sverige (Semrush). Uttagstider och betalmetoder kontrolleras mot casinots egna villkor. Ersättning påverkar inte ordningen. <a href="/sa-rankar-vi/">Läs hela metoden</a>.</p></section>
<section class="sec"><h2>Vanliga frågor</h2>{faq_html()}</section></div>
{FOOT}
<script>{MENU_JS}
const cards=[...document.querySelectorAll('.card')],box=document.getElementById('cards');let lim=9;
function upd(){{const on=[...document.querySelectorAll('.f[aria-pressed="true"]')].map(b=>b.dataset.f);const s=on.includes('big')?'bonus':document.getElementById('sort').value;
const sorted=cards.slice().sort((a,b)=>s==='name'?a.dataset.name.localeCompare(b.dataset.name,'sv'):(+a.dataset[s==='pop'?'pop':s]-+b.dataset[s==='pop'?'pop':s]));
sorted.forEach(c=>box.appendChild(c));let n=0;sorted.forEach(c=>{{const ok=on.every(k=>c.dataset[k]==='1');if(ok)n++;c.hidden=!ok||n>lim;}});
document.getElementById('cnt').textContent=n;document.getElementById('none').hidden=n>0;document.getElementById('more').hidden=n<=lim;
document.querySelectorAll('.f').forEach(b=>{{const ks=on.includes(b.dataset.f)?on:on.concat(b.dataset.f);const m=cards.filter(c=>ks.every(k=>c.dataset[k]==='1')).length;b.textContent=b.dataset.l+' ('+m+')';b.disabled=m===0&&!on.includes(b.dataset.f);}});}}
document.querySelectorAll('.f').forEach(b=>b.addEventListener('click',()=>{{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');lim=9;upd();}}));
document.getElementById('sort').addEventListener('change',upd);document.getElementById('more').addEventListener('click',()=>{{lim+=9;upd();}});upd();</script>
</body></html>'''
    return HEAD.format(title=title, css=css or CSS_B, letter=letter) + body


# ---------------------------------------------------------------- Förslag C
CSS_C = CSS_COMMON + '''
:root{--bg:#0d1226;--s:#151c38;--s2:#1c2548;--ink:#eef1ff;--mut:#9aa3c7;--line:#27315c;--acc:#7c5cff;--acc2:#9b82ff;--gold:#ffc857;--ok:#35d49a}
body{background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--acc2)}.w{max-width:1180px;margin:0 auto;padding:0 20px}
header{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:14px 0;border-bottom:1px solid var(--line)}
.logo{font:800 22px system-ui;text-decoration:none;color:var(--ink)}.logo span{color:var(--gold)}
.dd ul{background:var(--s);border:1px solid var(--line)}.dd ul a:hover,.dd button:hover{background:var(--s2)}
.ad{font-size:12px;color:var(--mut);padding:6px 0;background:#0a0e1e}
.head{display:grid;grid-template-columns:1.5fr 1fr;gap:22px;align-items:stretch;margin:24px 0 18px}
.head h1{font:800 clamp(28px,4vw,42px)/1.1 system-ui;letter-spacing:-.02em;margin:0 0 8px}.head p{color:var(--mut);margin:0 0 8px}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}.stats div{background:var(--s);border:1px solid var(--line);border-radius:12px;padding:8px 14px}.stats b{display:block;font-size:22px;color:var(--gold)}.stats small{color:var(--mut)}
.motm{background:linear-gradient(140deg,#2a1f66,#151c38);border:1px solid #4b3ca8;border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:8px}
.motm .lbl{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);font-weight:800}.motm .h{display:flex;gap:12px;align-items:center}.motm h2{margin:0;font-size:22px}
.bonus{margin:0;font-weight:700}.muted{color:var(--mut);font-weight:400;font-style:italic;font-size:13px}
.cta{display:inline-block;text-align:center;background:var(--acc);color:#fff;padding:9px 14px;border-radius:10px;text-decoration:none;font-weight:800;white-space:nowrap}.cta:hover{background:var(--acc2)}
.motm .cta{display:block;padding:12px}
.ctl{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:8px 0 10px}.ctl input{font:inherit;background:var(--s);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:9px 12px;min-width:220px}
.chip{font:600 13px system-ui;background:var(--s);color:var(--mut);border:1px solid var(--line);border-radius:999px;padding:7px 12px;cursor:pointer}.chip[aria-pressed="true"]{background:var(--acc);color:#fff;border-color:var(--acc)}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:14px}
table{width:100%;border-collapse:collapse;min-width:860px}th,td{padding:10px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:middle}
thead th{background:var(--s2);font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut);position:sticky;top:0}thead th button{all:unset;cursor:pointer}thead th button::after{content:" ↕";opacity:.5}
tbody tr:hover{background:var(--s)}td:nth-child(3),td:nth-child(6){white-space:nowrap}tbody tr[hidden]{display:none}.cn{display:flex;gap:10px;align-items:center;font-weight:800}.cn .logo-m{width:36px;height:36px;font-size:13px;border-radius:9px}
.y{color:var(--ok);font-weight:800}.n{color:#5c6690}.small{font-size:12px;color:var(--mut)}.newtag{font-size:10px;font-weight:800;background:var(--gold);color:#2a1d00;border-radius:5px;padding:1px 5px;margin-left:4px}
.bar{display:inline-block;height:6px;border-radius:3px;background:var(--gold);vertical-align:middle;margin-right:6px}
.rglt{font-size:11px;color:var(--mut);margin:8px 0}.rglt a{color:inherit}
h2{font:800 24px/1.2 system-ui;margin:42px 0 12px}
.cats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.cats a{display:block;background:var(--s);border:1px solid var(--line);border-radius:12px;padding:12px 14px;text-decoration:none;color:var(--ink)}.cats a b{display:block}.cats a small{color:var(--mut)}.cats a:hover{border-color:var(--acc)}
.vol{color:var(--gold);font-size:12px;font-weight:700}
.sec{background:var(--s);border:1px solid var(--line);border-radius:16px;padding:4px 22px 18px;margin-top:22px}
details{background:var(--s2)}.azjump a{background:var(--s2);color:var(--ink)}
.pm{background:rgba(124,92,255,.18);color:#c9bcff}
footer{background:#080b18;color:var(--mut);margin-top:50px;border-top:1px solid var(--line)}footer a{color:var(--gold)}
@media (max-width:860px){.head{grid-template-columns:1fr}.cats{grid-template-columns:1fr 1fr}}
'''


def build_c():
    maxv = max(c["vol"] for c in CASINOS)
    rows = []
    for c in CASINOS:
        attrs = " ".join(f'data-{k}="{1 if v else 0}"' for k, v in [("swish", c["swish"]), ("fast", c["uttag_min"] <= 15), ("nowager", c["nowager"]), ("fs", c["fs"]), ("new", c["new"]), ("nokonto", c["nokonto"])])
        vol = (f'<span class="bar" style="width:{max(4, round(60 * c["vol"] / maxv))}px"></span>{c["vol"]:,}'.replace(",", " ")) if c["vol"] else '<span class="small">Nytt</span>'
        newb = f'<span class="newtag">NY {e(c["new"])}</span>' if c["new"] else ""
        bonus = e(c["bonus"]) if c["bonus"] else '<span class="muted">Läggs till</span>'
        rev = f'<br><a class="small" href="{c["review"]}">Recension</a>' if c["review"] else ""
        rows.append(f'<tr {attrs} data-pop="{c["pop"]}" data-uttag="{c["uttag_min"]}" data-dep="{c["mindep"]}" data-bonus="{c["bsort"]}" data-name="{e(c["name"].lower())}">'
                    f'<td class="small">{c["pop"]}</td><td><div class="cn">{mono(c)}<span>{e(c["name"])}{newb}{rev}</span></div></td>'
                    f'<td>{vol}</td><td>{bonus}</td><td>{e(c["uttag"])}</td><td>{c["mindep"]} kr</td>'
                    f'<td class="{"y" if c["swish"] else "n"}">{"✓" if c["swish"] else "–"}</td><td class="{"y" if c["nokonto"] else "n"}">{"✓" if c["nokonto"] else "–"}</td>'
                    f'<td>{cta(c)}</td></tr>')
    chips_ = "".join(f'<button type="button" class="chip" data-f="{k}" aria-pressed="false">{n}</button>' for k, n in [("swish", "Swish"), ("fast", "Uttag ≤ 15 min"), ("nowager", "Utan omsättningskrav"), ("fs", "Free spins"), ("nokonto", "Utan konto"), ("new", "Nya 2026")])
    m = CASINOS[8]  # Paf som exempel på "Månadens casino"
    cats = "".join(f'<a href="{href(u)}"><b>{e(n)}{soon(u)}</b><small>{e(t)}</small>{f"<div class=vol>{v} sök/mån</div>" if v else ""}</a>' for n, u, v, t in CATS)
    body = f'''<div class="ad"><div class="w"><strong>Reklam</strong> · Annonslänkar förekommer. Ersättning påverkar inte ordningen. 18+ · <a href="https://www.spelpaus.se/">Spelpaus.se</a> · Stödlinjen 020-81 91 00</div></div>
<div class="w"><header><a class="logo" href="/">GoTo<span>Casino</span>.se</a>{menu_html()}</header>
<section class="head"><div><h1>Svenska casinon {MONTH}: jämför alla</h1>
<p>Vi mäter vilka casinon svenskarna söker mest på varje månad och jämför uttagstid, insättning och betalmetoder. Bara casinon med svensk licens.</p>
<p class="small">Uppdaterad {UPDATED} · Data: Semrush och Spelinspektionens licensregister</p>
<div class="stats"><div><b>{len(ALL_LICENSED)}</b><small>licensierade casinon</small></div><div><b>{sum(1 for c in CASINOS if c["swish"])}</b><small>med Swish i tabellen</small></div><div><b>{sum(1 for c in CASINOS if c["uttag_min"] <= 15)}</b><small>uttag inom 15 min</small></div></div></div>
<aside class="motm"><span class="lbl">Månadens casino (exempel)</span><div class="h">{mono(m)}<h2>{e(m["name"])}</h2></div>{bonus_html(m)}<div>{chips(m)}</div><div class="small">Uttag: {e(m["uttag"])} · Min. insättning {m["mindep"]} kr</div>{cta(m)}<p class="rgl">Reklamlänk · 18+ · <a href="https://stodlinjen.se/">stodlinjen.se</a> · Regler och villkor gäller</p></aside></section>
<section id="topplista"><div class="ctl"><input id="q" type="search" placeholder="Sök casino…" aria-label="Sök casino">{chips_}</div>
<div class="tw"><table><thead><tr><th><button data-s="pop">#</button></th><th><button data-s="name">Casino</button></th><th><button data-s="pop">Sökningar/mån</button></th><th>Välkomsterbjudande</th><th><button data-s="uttag">Uttag</button></th><th><button data-s="dep">Min. ins.</button></th><th>Swish</th><th>Utan konto</th><th></th></tr></thead>
<tbody id="tb">{"".join(rows)}</tbody></table></div>
<p class="rglt">Alla länkar är reklamlänkar · 18+ · Spela ansvarsfullt · <a href="https://stodlinjen.se/">stodlinjen.se</a> · <a href="https://www.spelpaus.se/">spelpaus.se</a> · Regler och villkor gäller. Omsättningskrav och villkor finns hos respektive casino.</p></section>
<h2>Kategorier</h2><div class="cats">{cats}</div>
<section class="sec" id="a-o"><h2>Alla {len(ALL_LICENSED)} casinon med svensk licens, A–Ö</h2><p class="small">Kontrollerat mot Spelinspektionens licensregister 15 december 2026.</p>{az_html()}</section>
<section class="sec" id="metod"><h2>Så tar vi fram listan</h2><p>Ordningen bygger på hur många som söker på varje casino i Sverige enligt Semrush. Licensen kontrolleras varje månad. Uttagstid och insättning hämtas från casinots villkor. Ersättning påverkar inte ordningen.</p></section>
<section class="sec"><h2>Vanliga frågor</h2>{faq_html()}</section></div>
{FOOT}
<script>{MENU_JS}
const tb=document.getElementById('tb'),trs=[...tb.rows];let sk='pop';
function upd(){{const on=[...document.querySelectorAll('.chip[aria-pressed="true"]')].map(b=>b.dataset.f);const q=document.getElementById('q').value.trim().toLowerCase();
trs.slice().sort((a,b)=>sk==='name'?a.dataset.name.localeCompare(b.dataset.name,'sv'):(+a.dataset[sk]-+b.dataset[sk])).forEach(r=>{{tb.appendChild(r);r.hidden=!(on.every(k=>r.dataset[k]==='1')&&r.dataset.name.includes(q));}});}}
document.querySelectorAll('.chip').forEach(b=>b.addEventListener('click',()=>{{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');upd();}}));
document.querySelectorAll('th button').forEach(b=>b.addEventListener('click',()=>{{sk=b.dataset.s;upd();}}));document.getElementById('q').addEventListener('input',upd);</script>
</body></html>'''
    return HEAD.format(title="Förslag C – Jämförelsetabell | GoToCasino.se", css=CSS_C, letter="C") + body


# ---------------------------------------------------------------- Förslag D (B + Månadens casino från C, mjukare färger)
CSS_D = CSS_COMMON + """
:root{--ink:#2f3542;--mut:#6b7280;--line:#e8e2d8;--bg:#faf7f2;--card:#fffdf9;--acc:#3f8f75;--acc2:#357a64;--hi:#d98c5f;--soft:#eef5f1}
body{background:var(--bg);color:var(--ink);font:16px/1.65 "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:#2f6f8f}.w{max-width:1100px;margin:0 auto;padding:0 20px}
.demo{background:#f3e3b5}
.top{background:var(--card);border-bottom:1px solid var(--line)}header{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:12px 0}
.logo{font:800 22px system-ui;text-decoration:none;color:var(--ink)}.logo span{color:var(--acc)}
.dd ul{background:var(--card);border:1px solid var(--line)}.dd ul a:hover,.dd button:hover{background:var(--soft)}
.ad{font-size:12px;color:var(--mut);padding:6px 0;border-bottom:1px solid var(--line);background:#f6f1e7}
.herowrap{display:grid;grid-template-columns:1.5fr 1fr;gap:24px;align-items:center;padding:34px 0 10px}
.hero{padding:0}.hero h1{font:800 clamp(30px,4.6vw,46px)/1.1 system-ui;letter-spacing:-.02em;margin:0 0 10px}.hero h1 span{color:var(--acc)}
.hero p{color:var(--mut);max-width:56ch;margin:0}.by{font-size:13px;color:var(--mut);margin-top:8px}
.q{font-weight:800;margin:22px 0 10px}.filters{display:flex;flex-wrap:wrap;gap:8px}
.f{font:600 15px system-ui;border:1.5px solid var(--line);background:var(--card);color:var(--ink);border-radius:12px;padding:9px 14px;cursor:pointer}.f[aria-pressed="true"]{border-color:var(--acc);background:var(--soft);color:var(--acc2)}
.f::before{content:"+ ";opacity:.5}.f[aria-pressed="true"]::before{content:"✓ ";opacity:1}
.motm{background:linear-gradient(150deg,#f1ebfa,#fbf8f2);border:1px solid #ddd3ee;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:9px;box-shadow:0 6px 18px rgba(80,60,120,.08)}
.motm .lbl{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#7a5fb0;font-weight:800}.motm .h{display:flex;gap:12px;align-items:center}.motm h2{margin:0;font-size:24px}
.motm .small{font-size:13px;color:var(--mut)}.motm .cta{padding:12px}
.bar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin:26px 0 10px;font-size:14px;color:var(--mut)}.bar b{color:var(--ink);font-size:18px}
.bar select{font:inherit;padding:6px 10px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;list-style:none;margin:0;padding:0}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:8px}
.card[hidden]{display:none}.card .h{display:flex;gap:12px;align-items:center}.card .nm{font:800 18px system-ui;margin:0}.card .pos{font-size:12px;color:var(--mut)}
.bonus{font-weight:700;margin:0;min-height:2.6em}.muted{color:var(--mut);font-weight:400;font-style:italic;font-size:14px}
.kv{display:grid;grid-template-columns:1fr 1fr;gap:6px;font-size:13px}.kv div{background:var(--bg);border-radius:10px;padding:6px 10px}.kv small{display:block;color:var(--mut)}
.pm{background:var(--soft);color:#3c6b5b}
.logo-m{filter:saturate(.7)}
.cta{display:block;text-align:center;background:var(--acc);color:#fff;padding:12px;border-radius:12px;text-decoration:none;font-weight:700;margin-top:auto}.cta:hover{background:var(--acc2)}
.rev{font-size:13px;text-align:center}.newtag{font-size:11px;font-weight:800;background:var(--hi);color:#fff;border-radius:6px;padding:2px 6px;margin-left:6px}
.showmore{display:block;margin:16px auto 0;font:700 15px system-ui;border:1.5px solid var(--ink);color:var(--ink);background:var(--card);border-radius:12px;padding:10px 22px;cursor:pointer}
.none{text-align:center;color:var(--mut);padding:30px}
h2{font:800 27px/1.2 system-ui;letter-spacing:-.01em;margin:50px 0 14px}
.best{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.bk{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 18px}.bk h3{margin:0 0 8px;font-size:17px}
.bk ol{margin:0 0 8px;padding-left:20px}.bk li{margin:4px 0}.bk li small{color:var(--mut)}.bk>a{font-weight:700;font-size:14px}
.sec{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:6px 24px 20px;margin-top:20px}
details{background:var(--bg)}.azjump a{background:var(--bg);color:var(--ink)}
footer{background:#2f3542;color:#d6d9e0;margin-top:50px}footer a{color:#b9dccd}
@media (max-width:900px){.herowrap{grid-template-columns:1fr}.cards,.best{grid-template-columns:1fr 1fr}}@media (max-width:600px){.cards,.best{grid-template-columns:1fr}}
"""


def build_d():
    m = CASINOS[8]
    motm = (f'<aside class="motm"><span class="lbl">Månadens casino · {MONTH}</span><div class="h">{mono(m)}<h2>{e(m["name"])}</h2></div>'
            f'{bonus_html(m)}<div>{chips(m)}</div><div class="small">Uttag: {e(m["uttag"])} · Min. insättning {m["mindep"]} kr</div>'
            f'{cta(m)}<p class="rgl">Reklamlänk · 18+ · <a href="https://stodlinjen.se/">stodlinjen.se</a> · Regler och villkor gäller</p></aside>')
    h = build_b(css=CSS_D, letter="D", title="Förslag D – Hitta rätt casino + Månadens casino | GoToCasino.se", motm="")
    # Lägg hero och Månadens casino bredvid varandra
    start = h.index('<section class="hero">')
    end = h.index('</section>', start) + len('</section>')
    return h[:start] + '<div class="herowrap">' + h[start:end] + motm + '</div>' + h[end:]


# ---------------------------------------------------------------- Förslag E (D med mörka färger, ingen toppmeny, liten Månadens casino)
CSS_E = CSS_D + """
:root{--ink:#e6e9f5;--mut:#9ea6c4;--line:#2a3256;--bg:#12172b;--card:#1a2140;--acc:#6f8cff;--acc2:#5a78f0;--hi:#e0a458;--soft:#243063}
body{background:var(--bg);color:var(--ink)}a{color:#9fb4ff}
.demo{background:#e9d48a}
.ad{background:#0e1224;color:var(--mut);border-bottom:1px solid var(--line)}
.top{background:transparent;border-bottom:0}header{padding:14px 0 0}
.logo{color:var(--ink)}.logo span{color:var(--hi)}
.hdr-r{font-size:13px;color:var(--mut)}.hdr-r a{color:var(--mut);text-decoration:none;margin-left:14px}.hdr-r a:hover{color:var(--ink)}
.herowrap{display:block;padding:40px 0 4px}.q{margin-top:26px}
.hero h1 span{color:var(--hi)}
.f{background:var(--card);color:var(--ink);border-color:var(--line)}.f[aria-pressed="true"]{background:var(--soft);border-color:var(--acc);color:#fff}
.motm{flex-direction:row;align-items:center;flex-wrap:wrap;gap:10px 16px;padding:10px 14px;margin-top:20px;border-radius:14px;background:linear-gradient(90deg,#2a2457,#1a2140);border:1px solid #3d3478;box-shadow:none}
.motm .logo-m{width:36px;height:36px;font-size:13px;border-radius:9px}.motm .lbl{color:#c7b6ff}.motm b{font-size:16px}.motm .bonus{min-height:0;font-size:14px}
.motm .cta{display:inline-block;padding:8px 14px;margin:0 0 0 auto}.motm .rgl{flex-basis:100%;margin:0}
.bar select{background:var(--card);color:var(--ink);border-color:var(--line)}
.card,.bk,.sec{background:var(--card);border-color:var(--line)}.kv div{background:var(--bg)}
.pm{background:var(--soft);color:#c9d4ff}.logo-m{filter:saturate(.75) brightness(.95)}
.showmore{background:var(--card);color:var(--ink);border-color:var(--mut)}
details{background:var(--bg)}.azjump a{background:var(--bg);color:var(--ink)}
.explore{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}.explore h3{font-size:15px;margin:0 0 8px;color:var(--hi)}.explore ul{list-style:none;margin:0;padding:0;font-size:14px;line-height:1.9}.explore a{color:var(--ink);text-decoration:none}.explore a:hover{color:#9fb4ff}
footer{background:#0c1020;color:var(--mut);border-top:1px solid var(--line)}footer a{color:#9fb4ff}
@media (max-width:800px){.explore{grid-template-columns:1fr 1fr}.motm .cta{margin:0;flex-basis:100%;text-align:center}}
"""


def explore_html():
    cols = "".join(f'<div><h3>{top}</h3><ul>' + "".join(f'<li><a href="{href(u)}">{e(n)}</a>{soon(u)}</li>' for n, u in items) + '</ul></div>' for top, items in MENU)
    return f'<section class="sec" id="utforska"><h2>Utforska</h2><div class="explore">{cols}</div></section>'


def build_e():
    m = CASINOS[8]
    motm = (f'<aside class="motm"><span class="lbl">Månadens casino</span>{mono(m)}<b>{e(m["name"])}</b>'
            f'<span class="bonus">{e(m["bonus"])}</span>{cta(m)}'
            f'<p class="rgl">Reklamlänk · 18+ · <a href="https://stodlinjen.se/">stodlinjen.se</a> · Regler och villkor gäller</p></aside>')
    h = build_b(css=CSS_E, letter="E", title="Förslag E – Hitta rätt casino (mörk) | GoToCasino.se")
    # Ingen meny överst: bara logga + diskreta länkar
    hs = h.index('<nav class="mm"'); he = h.index('</nav>', hs) + len('</nav>')
    h = h[:hs] + '<div class="hdr-r"><a href="#utforska">Alla kategorier</a><a href="#a-o">Casinon A–Ö</a></div>' + h[he:]
    # Liten Månadens casino direkt efter filtren
    i = h.index('<div class="bar" id="topplista">')
    h = h[:i] + motm + h[i:]
    # Kategorierna längre ner (ersätter "Alla guider")
    gs = h.index('<section class="sec"><h2>Alla guider</h2>'); ge = h.index('</section>', gs) + len('</section>')
    h = h[:gs] + explore_html() + h[ge:]
    return h


# ---------------------------------------------------------------- Förslag F (E utan rubriktext, tydligare filter, Månadens casino längre ner)
CSS_F = CSS_E + """
header{padding:10px 0 0}.logo{font-size:18px}
.herowrap{padding:14px 0 0}.q{display:none}
.hero{position:sticky;top:0;z-index:15;background:var(--bg);padding:10px 0}
.filters{gap:10px}
.f{font:700 16px system-ui;padding:12px 18px;border-radius:12px;background:#2a3468;color:#fff;border:2px solid #4a5aa8;box-shadow:0 2px 0 rgba(0,0,0,.35)}
.f:hover{background:#34407c;border-color:#8ea2ff}
.f::before{content:"+ ";opacity:.8}.f:disabled{opacity:.4;cursor:not-allowed}
.f[aria-pressed="true"]{background:var(--hi);border-color:var(--hi);color:#1b1404}
.f[aria-pressed="true"]::before{content:"✓ "}
.bar{margin:12px 0 10px}.bar h1{display:inline;font:700 15px system-ui;color:var(--mut);margin:0}.bar h1 b{color:var(--ink);font-size:18px}
.motm{margin:22px 0 0}
@media (max-width:600px){.f{font-size:15px;padding:10px 14px}.hero{position:static}}
"""


def build_f():
    h = build_e().replace(CSS_E, CSS_F, 1).replace("FÖRSLAG E", "FÖRSLAG F", 1).replace("Förslag E – Hitta rätt casino (mörk)", "Förslag F – Filter först", 1)
    # Ta bort rubrik, ingress, uppdaterad-rad (behåll filtren)
    a = h.index('<section class="hero"><h1>'); b = h.index('<p class="q">', a)
    h = h[:a] + '<section class="hero">' + h[b:]
    # H1 för Google: liten rad ovanför listan
    h = h.replace('<span><b id="cnt">', '<h1><b id="cnt">', 1).replace('</b> casinon matchar</span>', '</b> svenska casinon med licens matchar</h1>', 1)
    # Flytta Månadens casino till efter listan
    ms = h.index('<aside class="motm">'); me = h.index('</aside>', ms) + len('</aside>')
    motm = h[ms:me]; h = h[:ms] + h[me:]
    i = h.index('<button class="showmore"'); j = h.index('</button>', i) + len('</button>')
    h = h[:j] + motm + h[j:]
    return h


# ---------------------------------------------------------------- Förslag G (mörk) och H (ljus): accentfärg bara på det man klickar på
CSS_G = CSS_F + """
:root{--ink:#e8ebf3;--mut:#b4bccf;--line:#2b3347;--bg:#121826;--card:#1a2233;--acc:#FF8A00;--acc2:#ffa133;--hi:#FF8A00;--soft:#242d42}
a{color:#cfd6e6}.logo span{color:var(--ink)}
.motm{background:var(--card);border-color:var(--line)}.motm .lbl{color:var(--mut)}
.f{background:#232c41;border-color:#3e4964;color:#fff;box-shadow:none}.f:hover{background:#2b3550;border-color:#5b6788}
.f[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#1a1100}
.cta{background:var(--acc);color:#1a1100;font-weight:800}.cta:hover{background:var(--acc2)}
.motm .cta{color:#1a1100}
.logo-m{background:#2e3850!important;filter:none;color:#e8ebf3}
.pm{background:var(--soft);color:#d6dcea}.newtag{background:#3a4560;color:#fff}
.rgl,.rgl a{color:#c9d0de;opacity:1;font-size:12px}
.explore h3{color:var(--ink)}
footer{background:#0d121d;color:#c9d0de}footer a{color:#e8ebf3}
"""

CSS_H = CSS_F + """
:root{--ink:#12263F;--mut:#4a5a70;--line:#dfe3ea;--bg:#F7F8FA;--card:#ffffff;--acc:#FF8A00;--acc2:#e67c00;--hi:#FF8A00;--soft:#eaf6ef}
body{background:var(--bg);color:var(--ink)}a{color:#12263F}
.demo{background:#ffe3a8}.ad{background:#eef1f5;color:var(--mut);border-color:var(--line)}
.logo{color:var(--ink)}.logo span{color:#1E9E5A}.hdr-r a{color:var(--mut)}
.hero{background:var(--bg)}
.f{background:#fff;color:var(--ink);border:2px solid #c3cbd8;box-shadow:0 1px 2px rgba(18,38,63,.08)}.f:hover{border-color:#12263F;background:#fff}
.f[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#1a1100}
.bar h1 b{color:var(--ink)}.bar select{background:#fff;color:var(--ink);border-color:var(--line)}
.card,.bk,.sec,.motm{background:#fff;border-color:var(--line);box-shadow:0 1px 3px rgba(18,38,63,.06)}
.motm .lbl{color:var(--mut)}
.kv div{background:#f1f3f7}.logo-m{background:#12263F!important;filter:none}
.pm{background:var(--soft);color:#13693d}.pm::before{content:"✓ ";color:#1E9E5A}
.newtag{background:#1E9E5A;color:#fff}
.cta{background:var(--acc);color:#1a1100;font-weight:800}.cta:hover{background:var(--acc2)}
.rgl,.rgl a{color:#3d4b60;opacity:1;font-size:12px}.muted{color:#5b6a80}
.showmore{background:#fff;color:var(--ink);border-color:var(--ink)}
details{background:#f1f3f7}.azjump a{background:#f1f3f7;color:var(--ink)}
.explore h3{color:var(--ink)}.explore a{color:var(--ink)}
footer{background:#12263F;color:#dbe2ec}footer a{color:#fff}
"""


def build_variant(css, letter, title):
    return (build_f().replace(CSS_F, css, 1).replace("FÖRSLAG F", "FÖRSLAG " + letter, 1)
            .replace("Förslag F – Filter först", title, 1))


# ---------------------------------------------------------------- Färgvarianter av G (samma layout, olika paletter)
# 60/30/10: bakgrund (60) / ytor+text (30) / accent (10) bara på klickbart.
PALETTES = [
    # (nr, namn, motivering, bg, card, line, ink, mut, acc, acc_ink, acc_hover, chip_bg, chip_ink, logo_bg, footer)
    (1, "Midnatt + orange", "Mörkblått ger trygghet, orange knapp syns mest (nuvarande G).", "#121826", "#1a2233", "#2b3347", "#e8ebf3", "#b4bccf", "#FF8A00", "#1a1100", "#ffa133", "#242d42", "#d6dcea", "#2e3850", "#0d121d"),
    (2, "Marin + grön", "Grönt betyder 'kör' och pengar. Lugn marinblå bas.", "#0f1b2d", "#16253b", "#273a55", "#e9eef6", "#aab8cc", "#22C55E", "#062b14", "#3ad270", "#1e3150", "#cfe0f5", "#24385a", "#0a1322"),
    (3, "Grafit + gul", "Neutral grå bas, gul accent drar blicken utan att stressa.", "#17181c", "#202227", "#33363e", "#ececef", "#b5b8c2", "#FFC83D", "#231a00", "#ffd468", "#2a2d34", "#dedfe4", "#30333b", "#101114"),
    (4, "Skogsgrön + guld", "Klassisk casinokänsla men dämpad. Guld känns exklusivt.", "#0e1f19", "#142a22", "#234035", "#eaf3ee", "#a9c3b7", "#E8B54A", "#251a02", "#f0c466", "#1b3a2e", "#d3e8dd", "#1f4133", "#09150f"),
    (5, "Ljus + marin + orange", "Ljust och seriöst. Sticker ut bland mörka casinosajter.", "#F7F8FA", "#ffffff", "#dfe3ea", "#12263F", "#4a5a70", "#FF8A00", "#1a1100", "#e67c00", "#eaf6ef", "#13693d", "#12263F", "#12263F"),
    (6, "Ljus + skogsgrön + korall", "Varm och vänlig. Korall är energisk men mjukare än rött.", "#FBFAF7", "#ffffff", "#e6e2da", "#1d3b2f", "#5a6b62", "#FF6B57", "#2a0b05", "#ff8270", "#edf5ef", "#235c41", "#1d3b2f", "#1d3b2f"),
    (7, "Djuplila + turkos", "Modern spelkänsla. Turkos mot lila ger hög kontrast.", "#17132b", "#201b3a", "#342c58", "#ece9fb", "#b3abd6", "#2EE6D6", "#04302c", "#5cf0e3", "#2a2450", "#d9d3fb", "#2f2858", "#100d1f"),
    (8, "Navy + hallon", "Hallonrött väcker uppmärksamhet. Används bara på knappar.", "#111a2c", "#18233a", "#2a3754", "#e8edf7", "#aeb9cf", "#FF4D6D", "#2a0410", "#ff6b86", "#212e4b", "#d3ddf2", "#26345a", "#0b1220"),
    (9, "Skiffer + lime", "Fräsch och tydlig. Lime syns extremt bra på grå-blått.", "#1c2530", "#243040", "#364457", "#eef2f6", "#b3c0cf", "#A3E635", "#172502", "#b6ef55", "#2c3a4d", "#dbe4ee", "#33445a", "#141b23"),
    (10, "Ljusblå + grön knapp", "Blått bygger förtroende, grön knapp säger 'kör'. Bankkänsla.", "#F1F6FF", "#ffffff", "#d9e3f3", "#0f2a4a", "#4b5f7d", "#16A34A", "#ffffff", "#128a3e", "#e6effc", "#1d4f91", "#0f2a4a", "#0f2a4a"),
]


def palette_css(p):
    nr, name, why, bg, card, line, ink, mut, acc, acc_ink, acc_h, chip_bg, chip_ink, logo_bg, foot = p
    light = bg.upper().startswith("#F")
    fbg = card if light else chip_bg
    return CSS_G + f"""
:root{{--ink:{ink};--mut:{mut};--line:{line};--bg:{bg};--card:{card};--acc:{acc};--acc2:{acc_h};--hi:{acc};--soft:{chip_bg}}}
body{{background:{bg};color:{ink}}}a{{color:{ink}}}.logo,.logo span{{color:{ink}}}.hdr-r a{{color:{mut}}}
.demo{{background:#f3e3b5;color:#222}}.ad{{background:{bg};color:{mut};border-color:{line}}}.hero{{background:{bg}}}
.f{{background:{fbg};color:{ink};border:2px solid {line}}}.f:hover{{border-color:{mut};background:{fbg}}}
.f[aria-pressed="true"]{{background:{acc};border-color:{acc};color:{acc_ink}}}
.card,.bk,.sec,.motm{{background:{card};border-color:{line}}}.kv div{{background:{bg}}}.motm .lbl{{color:{mut}}}
.bar h1{{color:{mut}}}.bar h1 b{{color:{ink}}}.bar select{{background:{card};color:{ink};border-color:{line}}}
.logo-m{{background:{logo_bg}!important;color:#fff}}.pm{{background:{chip_bg};color:{chip_ink}}}.newtag{{background:{logo_bg};color:#fff}}
.cta,.motm .cta{{background:{acc};color:{acc_ink}}}.cta:hover{{background:{acc_h}}}
.rgl,.rgl a{{color:{mut}}}.muted{{color:{mut}}}.showmore{{background:{card};color:{ink};border-color:{mut}}}
details{{background:{bg}}}.azjump a{{background:{bg};color:{ink}}}.explore h3,.explore a{{color:{ink}}}
footer{{background:{foot};color:#d5dbe6}}footer a{{color:#fff}}
.pal{{position:fixed;right:14px;bottom:14px;z-index:50;background:#fff;color:#111;border-radius:12px;padding:8px 12px;font:600 13px system-ui;box-shadow:0 6px 20px rgba(0,0,0,.3)}}.pal a{{color:#111;margin:0 4px}}
"""


def build_palette(p):
    nr, name = p[0], p[1]
    prev_, next_ = (nr - 2) % 10 + 1, nr % 10 + 1
    h = build_variant(palette_css(p), f"G{nr}", f"Färg {nr} – {name}")
    h = h.replace(f"FÖRSLAG G{nr} –", f"FÄRG {nr} av 10: {e(name)} –", 1)
    nav = (f'<div class="pal"><a href="/forslag/farg/{prev_}/">← {prev_}</a> Färg {nr}/10 '
           f'<a href="/forslag/farg/{next_}/">{next_} →</a> · <a href="/forslag/farg/">Alla</a></div>')
    return h.replace("</body>", nav + "</body>", 1)


PAL_INDEX_CSS = CSS_COMMON + """body{background:#eef0f4;color:#14213d;font:16px/1.5 system-ui,sans-serif}.w{max-width:1100px;margin:0 auto;padding:24px 20px}
h1{margin:6px 0}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin-top:16px}
.pc{display:block;background:#fff;border-radius:14px;padding:12px;text-decoration:none;color:inherit;border:1px solid #dde2ea}.pc:hover{border-color:#14213d}
.prev{border-radius:10px;padding:14px 12px;display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}.pf{font:700 12px system-ui;border:2px solid;border-radius:8px;padding:5px 8px}.pf.on{border-color:transparent}
.pb{flex-basis:100%;text-align:center;font:800 13px system-ui;border-radius:8px;padding:8px;margin-top:4px}
.pc b{display:block}.pc small{color:#5b6785}footer{background:#14213d;color:#c9d3ea}footer a{color:#9cc2ff}"""


def build_palette_index():
    cards = "".join(
        f'<a class="pc" href="/forslag/farg/{p[0]}/">'
        f'<div class="prev" style="background:{p[3]};color:{p[6]}"><span class="pf" style="background:{p[4]};border-color:{p[5]}">+ Swish</span>'
        f'<span class="pf on" style="background:{p[8]};color:{p[9]}">✓ Snabba uttag</span><span class="pb" style="background:{p[8]};color:{p[9]}">Till casinot</span></div>'
        f'<b>{p[0]}. {e(p[1])}</b><small>{e(p[2])}</small></a>' for p in PALETTES)
    body = ('<div class="w"><h1>10 färgvarianter av G</h1><p>Samma layout som G, bara färgerna skiljer. Alla följer 60/30/10: '
            'neutral bakgrund, lugn huvudfärg och en accentfärg som bara används på det man klickar på (knappar och valda filter). '
            'Klicka på en ruta. Inne på sidan bläddrar du med pilarna nere till höger.</p>'
            f'<div class="grid">{cards}</div>'
            '<p style="font-size:14px;color:#5b6785;margin-top:18px">När sajten har trafik kan vi A/B-testa de två bästa mot varandra.</p></div>' + FOOT)
    return HEAD.format(title="10 färgvarianter | GoToCasino.se", css=PAL_INDEX_CSS, letter="– färger").replace("FÖRSLAG – färger", "FÄRGVARIANTER", 1) + body


# ---------------------------------------------------------------- Förslag I (G färg 1, liststil med breda rader)
CSS_I = CSS_G + """
.cards{grid-template-columns:1fr;gap:12px}
.card.lr{display:grid;grid-template-columns:150px 1.1fr 1.3fr 230px;grid-template-areas:"logo info offer cta" "foot foot foot foot";gap:12px 22px;align-items:center;padding:18px 20px 0;border-radius:16px}
.card.lr[hidden]{display:none!important}
.lr .lg{grid-area:logo;height:86px;border-radius:12px;display:grid;place-items:center;color:#fff;font:800 20px system-ui;background:#2e3850;text-align:center;padding:6px}
.lr .inf{grid-area:info}.lr .inf h3{margin:0 0 6px;font-size:18px}
.lr .ck{list-style:none;margin:0;padding:0;font-size:14px;color:var(--mut);line-height:1.7}.lr .ck li::before{content:"✓ ";color:#6fcf97;font-weight:800}
.lr .of{grid-area:offer;font:800 20px/1.3 system-ui;color:var(--ink)}.lr .of.muted{font:italic 400 15px system-ui;color:var(--mut)}
.lr .cw{grid-area:cta;display:flex;flex-direction:column;gap:6px}
.lr .cta{padding:10px 14px;line-height:1.2}.lr .cta small{display:block;font-weight:600;font-size:12px;opacity:.85}.lr .cta b{font-size:17px;text-transform:uppercase;letter-spacing:.02em}
.lr .rev{display:block;text-align:center;font-size:13px;font-weight:700;color:var(--ink);background:var(--soft);border-radius:10px;padding:7px;text-decoration:none}.lr .rev.muted{font-weight:400}
.lr .ft{grid-area:foot;display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px 16px;border-top:1px solid var(--line);margin:0 -20px;padding:9px 20px;font-size:13px;color:var(--mut);background:rgba(0,0,0,.15);border-radius:0 0 16px 16px}
.lr .ft b{color:var(--ink)}.lr .ft .rgl{margin:0;font-size:12px}
@media (max-width:860px){.card.lr{grid-template-columns:96px 1fr;grid-template-areas:"logo info" "offer offer" "cta cta" "foot foot"}.lr .lg{height:64px;font-size:15px}}
"""


def card_i(c):
    attrs = " ".join(f'data-{k}="{1 if v else 0}"' for k, v in [("swish", c["swish"]), ("fast", c["uttag_min"] <= 15), ("nowager", c["nowager"]), ("fs", c["fs"]), ("new", c["new"]), ("nokonto", c["nokonto"]), ("low", c["mindep"] < 100), ("big", (c["bonus_kr"] or 0) >= 2000)])
    pays = ["Trustly"] + (["Swish"] if c["swish"] else []) + (["BankID utan konto"] if c["nokonto"] else [])
    b3 = (f'<span title="Baserat på hur många som googlar casinots namn i Sverige (Semrush, {MONTH})">#{c["pop"]} mest googlade i Sverige*</span>'
          if c["vol"] else f'Nytt casino {e(c["new"] or "")}')
    bullets = [b3, " & ".join(pays), f'Insättning från {c["mindep"]} kr']
    offer = f'<div class="of">{e(c["bonus"])}</div>' if c["bonus"] else '<div class="of muted">Välkomsterbjudande visas när vi läst villkoren</div>'
    rev = f'<a class="rev" href="{c["review"]}">Läs recensionen</a>' if c["review"] else '<span class="rev muted">Recension kommer</span>'
    btn = (f'<a class="cta" href="#kommer" rel="sponsored nofollow noopener" data-casino="{e(c["slug"])}"><small>Besök</small><b>{e(c["name"])}</b></a>')
    return (f'<li class="card lr" {attrs} data-pop="{c["pop"]}" data-uttag="{c["uttag_min"]}" data-dep="{c["mindep"]}" data-bonus="{c["bsort"]}" data-name="{e(c["name"].lower())}">'
            f'<div class="lg">{e(c["name"])}</div>'
            f'<div class="inf"><h3>{e(c["name"])}</h3><ul class="ck">' + "".join(f"<li>{x}</li>" for x in bullets) + '</ul></div>'
            f'{offer}<div class="cw">{btn}{rev}</div>'
            f'<div class="ft"><span>Uttagstid: <b>{e(c["uttag"])}</b></span>{RG}</div></li>')


def build_i():
    global card_b
    orig = card_b
    card_b = card_i
    try:
        h = build_variant(CSS_I, "I", "Förslag I – liststil")
    finally:
        card_b = orig
    return h


# ---------------------------------------------------------------- Översikt
def build_index():
    css = CSS_COMMON + '''body{background:#f6f8fc;color:#14213d;font:16px/1.6 system-ui,sans-serif}.w{max-width:960px;margin:0 auto;padding:24px 20px}
h1{font-size:34px;margin:10px 0}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.cards a{display:block;background:#fff;border:1px solid #e3e8f2;border-radius:16px;padding:18px;text-decoration:none;color:inherit}
.cards a:hover{border-color:#0f9d6b}.cards b{font-size:20px;display:block}.cards span{font-size:14px;color:#5b6785}table{border-collapse:collapse;width:100%;background:#fff;font-size:14px}td,th{border:1px solid #e3e8f2;padding:8px 10px;text-align:left}
footer{background:#14213d;color:#c9d3ea}footer a{color:#9cc2ff}@media(max-width:700px){.cards{grid-template-columns:1fr}}'''
    rows = "".join(f'<tr><td>{e(n)}</td><td>{e(u)}</td><td>{e(v) or "–"}</td><td>{"Finns" if u in LIVE_PAGES else ("Startsidan" if u.startswith("#") else "Ny sida")}</td></tr>' for n, u, v, t in CATS)
    body = f'''<div class="w"><h1>Tre förslag till ny startsida</h1>
<p>Alla tre bygger på samma innehåll: flikar eller filter för Populärast, Swish, Snabba uttag, Utan omsättningskrav, Free spins, Nya casinon och Utan konto, en meny med kategorisidor och en A–Ö-lista över alla {len(ALL_LICENSED)} casinon med svensk licens. Skillnaden är upplägget.</p>
<div class="cards">
<a href="/forslag/a/"><b>A – Topplista med flikar</b><span>Nuvarande gröna stil. Flikar överst, kort per casino, stor knapp. Fast knapp i mobilen. Likt Casinofeber/Bonushajen, beprövat.</span></a>
<a href="/forslag/b/"><b>B – Hitta rätt casino</b><span>Ljus och ren stil. Besökaren klickar i det som är viktigt (Swish, snabba uttag …) och ser bara de som passar. Topp 3 per kategori.</span></a>
<a href="/forslag/i/" style="grid-column:1/-1;border-color:#FF8A00"><b>I – G i liststil (nytt)</b><span>Breda rader som på Casinofeber: logga, tre bockar, erbjudandet i mitten, stor knapp till höger.</span></a>
<a href="/forslag/farg/" style="grid-column:1/-1;border-color:#14213d"><b>10 färgvarianter av G</b><span>Samma layout som G i tio olika färgsättningar.</span></a>
<a href="/forslag/g/" style="border-color:#FF8A00"><b>G – mörk (vald)</b><span>Som F, men bara knappar och valda filter är orange.</span></a>
<a href="/forslag/h/" style="border-color:#FF8A00"><b>H – ljus (nytt)</b><span>Som F i ljust: vit/ljusgrå, mörkblå text, orange knappar, gröna bockar.</span></a>
<a href="/forslag/f/"><b>F – filter först</b><span>Filtren överst och tydligare, listan direkt under, Månadens casino efter listan.</span></a>
<a href="/forslag/e/"><b>E – mörk, ingen toppmeny</b><span>Filtren först, mörka färger, liten "Månadens casino", ingen meny överst (kategorierna ligger längre ner).</span></a>
<a href="/forslag/d/"><b>D – B + Månadens casino</b><span>Filtren från B, "Månadens casino" från C och mjukare, varmare färger.</span></a>
<a href="/forslag/c/"><b>C – Jämförelsetabell</b><span>Mörk, datatung. Sorterbar tabell med sökning, "Månadens casino" och sökvolym per casino. Visar flest casinon på minst yta.</span></a></div>
<h2>Föreslagna sidor (en per sökord)</h2><table><tr><th>Sida</th><th>Adress</th><th>Sökningar/mån</th><th>Status</th></tr>{rows}</table>
<p style="font-size:14px;color:#5b6785">Bonusar, uttagstider och betalmetoder i förslagen är exempeldata från andra jämförelsesajter och ska kontrolleras mot varje casinos villkor innan något går live. Knapparna "Till casinot" pekar på platshållare tills affiliatelänkarna är godkända.</p></div>{FOOT}'''
    return HEAD.format(title="Förslag till ny startsida | GoToCasino.se", css=css, letter="– översikt").replace("FÖRSLAG – översikt", "FÖRSLAG") + body


if __name__ == "__main__":
    out = {"forslag/index.html": build_index(), "forslag/a/index.html": build_a(),
           "forslag/b/index.html": build_b(), "forslag/c/index.html": build_c(), "forslag/d/index.html": build_d(), "forslag/e/index.html": build_e(), "forslag/f/index.html": build_f(), "forslag/g/index.html": build_variant(CSS_G, "G", "Förslag G – mörk, orange knappar"), "forslag/h/index.html": build_variant(CSS_H, "H", "Förslag H – ljus, orange knappar")}
    out["forslag/i/index.html"] = build_i()
    out["forslag/farg/index.html"] = build_palette_index()
    for pal in PALETTES:
        out[f"forslag/farg/{pal[0]}/index.html"] = build_palette(pal)
    for p, s in out.items():
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(s)
        print(p, len(s), "tecken")

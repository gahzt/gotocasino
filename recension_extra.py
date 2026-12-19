# Fyller på alla recensioner med tre delar som byggs från recensionens egen faktatabell
# (som redan är kontrollerad mot casinots sajt) och fakta.VERIFIED:
#   1. "Snabbkoll" – bedömning per område (licens, bonusvillkor, uttag, betalningar) enligt fasta regler.
#   2. "Så kommer du igång" – stegen från BankID till första uttaget.
#   3. "Liknande casinon" – tre andra recensioner med mest gemensamt, plus länkar till kategorisidor.
# Körs av sidor.py efter att recensionerna skrivits. Reglerna beskrivs på /sa-rankar-vi/.
import datetime, html, re

import json

import fakta, nya_trustly, kategorier

MARK = "<!-- recension_extra -->"
LICREG = '<a href="https://www.spelinspektionen.se/licens-o-tillstand/licensregister/">Spelinspektionens licensregister</a>'

METHODS = ["Swish", "Trustly", "Apple Pay", "Zimpler", "Brite", "PayPal", "Skrill", "Neteller", "kort", "Visa", "Mastercard"]
FEATURES = {  # nyckel: (vikt, text i "Också ...", kategorisida)
    "ny": (3, "nytt casino", ("Nya casinon", "/nya-casinon/")),
    "nowager": (3, "utan omsättningskrav", ("Casino utan omsättningskrav", "/casino-utan-omsattningskrav/")),
    "fast": (2, "snabba uttag", ("Casino med snabba uttag", "/casino-med-snabba-uttag/")),
    "nokonto": (2, "konto som skapas direkt med BankID", ("Casino utan konto", "/casino-utan-konto/")),
    "bankid": (0, "BankID", ("Casino med BankID", "/casino-bankid/")),
    "fs": (1, "free spins", ("Free spins", "/free-spins/")),
    "swish": (1, "Swish", ("Casino med Swish", "/casino-med-swish/")),
    "applepay": (1, "Apple Pay", ("Casino med Apple Pay", "/casino-med-apple-pay/")),
    "zimpler": (0, "Zimpler", ("Casino med Zimpler", "/casino-med-zimpler/")),
    "trustly": (0.5, "Trustly", ("Casino med Trustly", "/casino-med-trustly/")),
    "paypal": (0, "PayPal", ("Casino med PayPal", "/casino-med-paypal/")),
}
NYA = {name for name, *_ in nya_trustly.NYA}


def _text(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\xa0", " ")


def _rows(h):
    table = re.search(r'<table class="facts">.*?</table>', h, re.S).group(0)
    return {_text(k).strip(): " ".join(_text(v).split())
            for k, v in re.findall(r'<th scope="row">(.*?)</th><td>(.*?)</td>', table, re.S)}


def _find(rows, *keys, skip=()):
    return " · ".join(v for k, v in rows.items() if any(k.startswith(x) for x in keys) and not any(s in k for s in skip))


def analyse(name, h):
    rows = _rows(h)
    v = fakta.VERIFIED.get(name, {})
    lic = rows.get("Svensk licens", "")
    bonus = _find(rows, "Välkomst", "Insättningsbonus", "Free spins", "Bonus")
    uttag = _find(rows, "Uttagstid") or _find(rows, "Uttag") or v.get("uttag", "")
    pays = _find(rows, "Betal", "Insättning") + " " + v.get("pays", "")
    login = _find(rows, "Inloggning")
    mindep = re.search(r"(\d[\d ]*) kr", _find(rows, "Minsta insättning"))
    methods = [m for m in METHODS if re.search(r"\b(betal|bank)?kort\b" if m == "kort" else r"\b" + m + r"\b", pays, re.I)]
    if v.get("swish") and "Swish" not in methods:
        methods.insert(0, "Swish")
    if "Visa" in methods or "Mastercard" in methods:
        methods = [m for m in methods if m not in ("Visa", "Mastercard")] + ([] if "kort" in methods else ["kort"])
    nobonus = bool(re.search(r"^(Ingen|Inget)\b", bonus)) or ("Ingen" in v.get("bonus", "") and not bonus)
    wagers = [int(x) for x in re.findall(r"(\d+)\s?(?:x\b|gånger)", bonus + " " + v.get("terms", ""))]
    if v.get("nowager") and not nobonus and not wagers:
        wagers = [0]
    umin = v.get("uttag_min", 9999)
    fast = umin <= 15 or bool(re.search(r"direkt|minut", uttag, re.I))
    years = [int(y) for y in re.findall(r"\b(20[2-4]\d)\b", lic)]
    return dict(rows=rows, lic=lic, lic_end=max(years) if years else None, bonus=bonus, nobonus=nobonus, wagers=wagers,
                uttag=uttag, fast=fast, slow=bool(re.search(r"timm|bankdag|dagar", uttag)), methods=methods,
                nokonto=v.get("nokonto") or "utan separat" in login or "utan registrering" in login.lower() or "direkt" in login,
                mindep=mindep.group(1).strip() if mindep else (str(v["mindep"]) if v.get("mindep") else None),
                bankid=name in kategorier.BANKID or "BankID" in login, fs="free spins" in (bonus + v.get("bonus", "")).lower(), ny=name in NYA)


def features(a):
    f = {k for k in ("ny", "nokonto", "fs", "bankid") if a[k]}
    if a["fast"]:
        f.add("fast")
    if a["nobonus"] or (a["wagers"] and min(a["wagers"]) == 0):
        f.add("nowager")
    for m, k in (("Swish", "swish"), ("Apple Pay", "applepay"), ("Trustly", "trustly"), ("Zimpler", "zimpler"), ("PayPal", "paypal")):
        if m in a["methods"]:
            f.add(k)
    return f


def _join(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " och " + items[-1]


def grades(name, a):
    today = datetime.date.today().year
    g = []
    if a["lic_end"] and a["lic_end"] - today >= 2:
        g.append(("Licens", "Bra", f"Svensk licens som gäller till {a['lic_end']}."))
    elif a["lic_end"]:
        g.append(("Licens", "Okej", f"Svensk licens, men den går ut {a['lic_end']} och måste förnyas."))
    else:
        g.append(("Licens", "Bra", "Svensk licens från Spelinspektionen."))
    w = a["wagers"]
    if a["nobonus"]:
        g.append(("Bonusvillkor", "Bra", "Ingen välkomstbonus när vi kontrollerade, så dina pengar har inga omsättningskrav."))
    elif not w:
        g.append(("Bonusvillkor", "Okänt", "Vi har inte kunnat läsa omsättningskravet. Kontrollera villkoren hos casinot."))
    elif min(w) == 0:
        g.append(("Bonusvillkor", "Bra", "Erbjudandet har inget omsättningskrav."))
    elif min(w) <= 1:
        extra = f" Insättningsbonusen har {max(w)}x." if max(w) > 1 else ""
        g.append(("Bonusvillkor", "Bra", f"Det finns ett erbjudande med bara {min(w)}x omsättningskrav.{extra}"))
    elif max(w) <= 20:
        g.append(("Bonusvillkor", "Okej", f"{max(w)}x omsättningskrav."))
    else:
        g.append(("Bonusvillkor", "Svagare", f"{max(w)}x omsättningskrav. Det kräver mycket spel innan bonuspengarna kan tas ut."))
    if a["fast"]:
        g.append(("Uttag", "Bra", f"{a['uttag'].rstrip('.')}." if a["uttag"] else "Snabba uttag enligt casinot."))
    elif a["slow"]:
        g.append(("Uttag", "Okej", f"{a['uttag'].rstrip('.')}."))
    else:
        g.append(("Uttag", "Okänt", "Casinot anger ingen exakt uttagstid på de sidor vi har läst."))
    m = a["methods"]
    if "Swish" in m and len(m) >= 3:
        g.append(("Betalningar", "Bra", f"{_join(m)}."))
    elif len(m) >= 2 or "Swish" in m:
        g.append(("Betalningar", "Okej", f"{_join(m)}."))
    elif m:
        g.append(("Betalningar", "Svagare", f"Bara {m[0]} enligt de sidor vi har läst."))
    else:
        g.append(("Betalningar", "Okänt", "Betalmetoderna framgår inte av de sidor vi har läst."))
    return g


def snabbkoll(name, a):
    rows = "".join(f'<tr><th scope="row">{o}<br><span class="grade g-{b.lower()}">{b}</span></th><td>{html.escape(t)}</td></tr>'
                   for o, b, t in grades(name, a))
    return (f'<h2>Snabbkoll: {html.escape(name)} i korthet</h2>\n'
            f'<div class="tablewrap"><table class="facts grades"><thead><tr><th>Område</th><th>Varför</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>\n'
            f'<p class="note">Bedömningen bygger bara på uppgifterna ovan och följer fasta regler, se <a href="/sa-rankar-vi/#snabbkoll">så rankar vi</a>. '
            f'Den påverkar inte topplistan.</p>\n')


def kom_igang(name, a):
    e = html.escape(name)
    login = (f"Hos {e} loggar du in med BankID och kontot skapas direkt, utan formulär."
             if a["nokonto"] else f"Skapa ett konto hos {e}. Du identifierar dig med BankID och fyller i dina uppgifter.")
    if a["nobonus"]:
        bonus = f"{e} har ingen välkomstbonus, så det finns inget att välja och inga omsättningskrav att hålla koll på."
    elif a["wagers"]:
        bonus = ("Bestäm om du vill ha välkomsterbjudandet. Läs omsättningskravet först: ett krav på "
                 f"{max(a['wagers'])}x betyder att du måste spela för {max(a['wagers'])} gånger beloppet innan du kan ta ut det. Du kan alltid tacka nej.")
    else:
        bonus = "Bestäm om du vill ha välkomsterbjudandet. Läs villkoren och omsättningskravet först. Du kan alltid tacka nej."
    pay = f"Sätt in pengar med {_join(a['methods'])}" if a["methods"] else "Sätt in pengar med en av casinots betalmetoder"
    pay += f". Minsta insättning är {a['mindep']} kr." if a["mindep"] else "."
    steps = [
        f"Kontrollera att {e} har svensk licens i {LICREG}.",
        login,
        "Sätt en insättningsgräns per dag, vecka och månad. Alla casinon med svensk licens måste be dig om det innan du kan spela.",
        bonus,
        pay,
        "Vid första uttaget kan casinot be dig bekräfta dina uppgifter. Pengarna betalas ut till samma konto eller betalmetod som du satte in med.",
    ]
    li = "".join(f"<li>{s}</li>" for s in steps)
    return (f"<h2>Så kommer du igång hos {e}</h2>\n<ol>{li}</ol>\n"
            f'<p>Känns spelandet inte bra kan du pausa dig hos {e} eller stänga av dig från allt licensierat spel på '
            f'<a href="https://www.spelpaus.se/">Spelpaus.se</a>. Läs mer i vår guide om <a href="/ansvarsfullt-spelande/">ansvarsfullt spelande</a>.</p>\n')


def liknande(path, name, a, all_):
    mine = a["f"]
    scored = []
    for p, (n, b) in all_.items():
        if p == path:
            continue
        shared = mine & b["f"]
        score = sum(FEATURES[k][0] for k in shared)
        scored.append((-score, n, p, shared))
    scored.sort()
    cards = []
    for _, n, p, shared in scored[:3]:
        top = sorted(shared, key=lambda k: (-FEATURES[k][0], k))[:2]
        why = ("Också " + _join([FEATURES[k][1] for k in top]) + ".") if top else "Också svensk licens."
        cards.append(f'<li><a href="{p}"><strong>{html.escape(n)}</strong></a><br>{why} <a href="{p}">Läs recensionen →</a></li>')
    cats = [FEATURES[k][2] for k in sorted(mine, key=lambda k: (-FEATURES[k][0], k)) if FEATURES[k][2]][:4]
    see = (" · ".join(f'<a href="{u}">{t}</a>' for t, u in cats) + " · ") if cats else ""
    return (f"<h2>Liknande casinon</h2>\n<p>Gillar du {html.escape(name)}? De här casinona har mest gemensamt med det:</p>\n"
            f'<ul class="similar">{"".join(cards)}</ul>\n'
            f'<p class="meta">Se även: {see}<a href="/recensioner/">Alla recensioner</a></p>\n')


POLICY = "/sa-rankar-vi/#redaktionell-policy"
AUTHOR = {"@type": "Organization", "name": "Redaktionen på GoToCasino.se", "url": "https://gotocasino.se" + POLICY}
MONTHS = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september", "oktober", "november", "december"]


def byline(h):
    """Granskare = Redaktionen (inga personnamn på sajten) i raden med kontrolldatum."""
    return re.sub(r'<p class="meta">(Senast kontrollerad )', '<p class="meta">Granskad av <a href="' + POLICY + r'">Redaktionen</a> · \1', h, count=1)


def review_ld(path, name, h):
    """Review-schema utan betyg: vi sätter inga stjärnor, bara Snabbkoll enligt fasta regler."""
    m = re.search(r"Senast kontrollerad (\d{1,2}) (" + "|".join(MONTHS) + r") (\d{4})", h)
    item = {"@type": "Organization", "name": name}
    if fakta.URLS.get(name):
        item["url"] = fakta.URLS[name]
    ld = {"@context": "https://schema.org", "@type": "Review", "name": f"{name} recension",
          "url": "https://gotocasino.se" + path, "itemReviewed": item, "author": AUTHOR,
          "publisher": {"@type": "Organization", "name": "GoToCasino.se", "url": "https://gotocasino.se/"}, "inLanguage": "sv-SE"}
    if m:
        ld["dateModified"] = f"{m.group(3)}-{MONTHS.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}"
    tag = f'<script type="application/ld+json" data-review="1">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    return h.replace("</head>", tag + "</head>", 1)


def run(paths):
    pages = {}
    for p in paths:
        fn = p.strip("/") + "/index.html"
        h = open(fn, encoding="utf-8").read()
        if MARK in h:
            continue
        name = html.unescape(re.search(r"<h1>(.*?) recension</h1>", h).group(1))
        a = analyse(name, h)
        a["f"] = features(a)
        pages[p] = (name, a, fn, h)
    simple = {p: (n, a) for p, (n, a, _, _) in pages.items()}
    for p, (name, a, fn, h) in pages.items():
        # Snabbkollen direkt efter faktatabellens källrad, resten före "Vanliga frågor".
        note_end = h.index("</p>", h.index('<p class="note">')) + 4
        h = h[:note_end] + "\n" + snabbkoll(name, a) + h[note_end:]
        faq = h.index("<h2>Vanliga frågor</h2>")
        h = h[:faq] + kom_igang(name, a) + liknande(p, name, a, simple) + MARK + "\n" + h[faq:]
        h = byline(h)
        h = review_ld(p, name, h)
        open(fn, "w", encoding="utf-8").write(h)
    return len(pages)

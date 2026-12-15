# Bygger index.html från data nedan. Kör: python3 build.py
# Uppdatera MONTH, UPDATED och DATA varje månad. Bara casinon med aktiv svensk licens.
import html

MONTH = "december 2026"
UPDATED = "2 december 2026"
LICENCE_CHECKED = "2 december 2026"

# name, sökningar/mån, licensinnehavare, licens t.o.m., bonus, villkor, affiliatelänk
DATA = [  # sorterat på sökvolym; vid lika volym i bokstavsordning
    ("Bet365", "246 000", "Hillside (Europe) ENC", "2028-12-31", "", "", ""),
    ("LeoVegas", "246 000", "Roar Vegas Ltd", "2028-11-27", "", "", ""),
    ("Unibet", "201 000", "Kaprifol Services Limited", "2030-10-22", "", "", ""),
    ("Lucky Casino", "110 000", "Glitnor Services Limited", "2027-04-14", "", "", ""),
    ("Expekt", "90 500", "LeoEx Ltd", "2028-12-04", "", "", ""),
    ("Videoslots", "90 500", "Videoslots Ltd", "2028-12-31", "", "", ""),
    ("Casinostugan", "74 000", "Casinostugan Ltd", "2030-10-29", "", "", ""),
    ("Maria Casino", "74 000", "Tussilago Limited", "2030-11-23", "", "", ""),
    ("Paf", "74 000", "Paf International p.l.c.", "2030-05-02", "", "", ""),
    ("Hajper", "60 500", "Hajper Ltd", "2030-10-29", "", "", ""),
    ("Happy Casino", "60 500", "Forseti Services Limited", "2027-06-28", "", "", ""),
    ("Mr Vegas", "49 500", "Mr Vegas Ltd", "2031-01-31", "", "", ""),
    ("Snabbare", "49 500", "Snabbare Ltd", "2030-10-29", "", "", ""),
    ("Betsson", "40 500", "Spin Nordic Ltd", "2031-08-23", "", "", ""),
    ("ComeOn", "40 500", "ComeOn Sweden Ltd", "2030-10-29", "", "", ""),
    ("Mr Green", "40 500", "Mr Green Limited", "2029-03-26", "", "", ""),
    ("Speedy Casino", "40 500", "Speedy Originals Ltd", "2031-04-25", "", "", ""),
    ("Cherry Casino", "33 100", "Cherry Online Ltd", "2030-06-16", "", "", ""),
    ("Svenska Spel Casino", "33 100", "Svenska Spel Sport & Casino AB", "2028-12-31", "", "", ""),
    ("Bethard", "27 100", "Bethard Sweden Ltd", "2031-04-29", "", "", ""),
    ("GoGo Casino", "27 100", "Gazelle Co. Limited", "2028-10-31", "", "", ""),
    ("Jalla Casino", "27 100", "Auto Nordic Ltd", "2028-12-31", "", "", ""),
    ("Otto Casino", "27 100", "Gullviva Services Limited", "2030-09-15", "", "", ""),
]

# Casinon med egen recension: namn -> sökväg. Lägg till här när en ny recension publiceras.
REVIEWS = {
    "Otto Casino": "/recensioner/otto-casino/",
    "Speedy Casino": "/recensioner/speedy-casino/",
}

e = html.escape
rows = []
for i, (name, vol, holder, until, bonus, terms, url) in enumerate(DATA, 1):
    bonus_html = f'<div class="bonus">{e(bonus)}</div>' if bonus else '<div class="bonus pending">Välkomsterbjudande läggs till inom kort.</div>'
    terms_html = f'<div class="terms">{e(terms)}</div>' if terms else ""
    review_html = f'\n<div class="meta"><a href="{REVIEWS[name]}">Läs vår recension av {e(name)}</a></div>' if name in REVIEWS else ""
    if url:
        btn = f'<a class="btn" href="{e(url)}" rel="sponsored noopener" target="_blank">Till {e(name)}</a>'
    else:
        btn = '<span class="btn" aria-disabled="true">Länk kommer snart</span>'
    rows.append(f'''<li class="row">
<div class="rank" aria-hidden="true">{i}</div>
<div><h3 class="name">{e(name)}</h3>
<div class="meta">Sökningar per månad i Sverige: {vol}</div>
<div class="meta">Svensk licens: {e(holder)}, giltig t.o.m. {until}</div>{review_html}
{bonus_html}</div>
{btn}
{terms_html}
<div class="rgline">18+ | Spela ansvarsfullt | <a href="https://stodlinjen.se/">www.stodlinjen.se</a> | Regler och villkor gäller</div></li>''')

ITEMLIST = ",".join(
    f'{{"@type":"ListItem","position":{i},"name":"{e(d[0])}"}}' for i, d in enumerate(DATA, 1)
)
REVIEWLIST = "\n".join(
    f'<li><a href="{path}">{e(name)} recension – bonus, uttag och licens</a></li>' for name, path in REVIEWS.items()
)

page = open("template.html", encoding="utf-8").read()
page = (page.replace("{{MONTH}}", MONTH).replace("{{UPDATED}}", UPDATED)
        .replace("{{LICENCE_CHECKED}}", LICENCE_CHECKED)
        .replace("{{ROWS}}", "\n".join(rows[:10])).replace("{{ROWS2}}", "\n".join(rows[10:])).replace("{{N}}", str(len(DATA))).replace("{{ITEMLIST}}", ITEMLIST)
        .replace("{{REVIEWLIST}}", REVIEWLIST))
# Sedan 15 dec 2026 byggs startsidan av startsida.py (design från forslag.py).
# Den gamla mallen skrivs inte längre till index.html.
import runpy
runpy.run_path("startsida.py")
runpy.run_path("sidor.py")

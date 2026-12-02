# Bygger index.html från data nedan. Kör: python3 build.py
# Uppdatera MONTH, UPDATED och DATA varje månad. Bara casinon med aktiv svensk licens.
import html

MONTH = "december 2026"
UPDATED = "2 december 2026"
LICENCE_CHECKED = "2 december 2026"

# name, sökningar/mån, licensinnehavare, licens t.o.m., bonus, villkor, affiliatelänk
DATA = [
    ("LeoVegas", "246 000", "Roar Vegas Ltd", "2028-11-27", "", "", ""),
    ("Bet365", "246 000", "Hillside (Europe) ENC", "2028-12-31", "", "", ""),
    ("Unibet", "201 000", "Kaprifol Services Limited", "2030-10-22", "", "", ""),
    ("Lucky Casino", "110 000", "Glitnor Services Limited", "2027-04-14", "", "", ""),
    ("Videoslots", "90 500", "Videoslots Ltd", "2028-12-31", "", "", ""),
    ("Expekt", "90 500", "LeoEx Ltd", "2028-12-04", "", "", ""),
    ("Maria Casino", "74 000", "Tussilago Limited", "2030-11-23", "", "", ""),
    ("Casinostugan", "74 000", "Casinostugan Ltd", "2030-10-29", "", "", ""),
    ("Paf", "74 000", "Paf International p.l.c.", "2030-05-02", "", "", ""),
    ("Happy Casino", "60 500", "Forseti Services Limited", "2027-06-28", "", "", ""),
]

e = html.escape
rows = []
for i, (name, vol, holder, until, bonus, terms, url) in enumerate(DATA, 1):
    bonus_html = f'<div class="bonus">{e(bonus)}</div>' if bonus else '<div class="bonus pending">Välkomsterbjudande läggs till inom kort.</div>'
    terms_html = f'<div class="terms">{e(terms)}</div>' if terms else ""
    if url:
        btn = f'<a class="btn" href="{e(url)}" rel="sponsored noopener" target="_blank">Till {e(name)}</a>'
    else:
        btn = '<span class="btn" aria-disabled="true">Länk kommer snart</span>'
    rows.append(f'''<li class="row">
<div class="rank" aria-hidden="true">{i}</div>
<div><h3 class="name">{e(name)}</h3>
<div class="meta">Sökningar per månad i Sverige: {vol}</div>
<div class="meta">Svensk licens: {e(holder)}, giltig t.o.m. {until}</div>
{bonus_html}</div>
{btn}
{terms_html}</li>''')

ITEMLIST = ",".join(
    f'{{"@type":"ListItem","position":{i},"name":"{e(d[0])}"}}' for i, d in enumerate(DATA, 1)
)

page = open("template.html", encoding="utf-8").read()
page = (page.replace("{{MONTH}}", MONTH).replace("{{UPDATED}}", UPDATED)
        .replace("{{LICENCE_CHECKED}}", LICENCE_CHECKED)
        .replace("{{ROWS}}", "\n".join(rows)).replace("{{ITEMLIST}}", ITEMLIST))
open("index.html", "w", encoding="utf-8").write(page)
print("index.html byggd,", len(DATA), "rader")

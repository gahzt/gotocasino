# Bygger /recensioner/: en översikt med länk till varje casinorecension.
# Anropas av sidor.py efter att recensionerna är byggda (namn och beskrivning läses ur sidorna).
import html
from common import YEAR
import re
from common import page


def _info(path):
    s = open("." + path + "index.html", encoding="utf-8").read()
    name = html.unescape(re.search(r"<h1>(.*?) recension</h1>", s).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    desc = re.sub(r"^" + re.escape(name) + r" recension:\s*", "", desc)
    return name, desc[:1].upper() + desc[1:]


def build(paths):
    items = sorted((_info(p) + (p,) for p in paths), key=lambda x: x[0].lower())
    rows = "\n".join(f'<li><a href="{p}"><strong>{html.escape(n)}</strong></a> – {html.escape(d)}</li>'
                     for n, d, p in items)
    body = f'''
<p>Här finns alla våra recensioner av casinon med svensk licens från Spelinspektionen, i bokstavsordning. Varje recension bygger på uppgifter från casinots egna sidor och villkor: licens, betalningar, uttagstider, bonusvillkor och spelutbud. Vi skriver bara om casinon som har en aktiv svensk licens.</p>
<p>Vill du se alla licensierade casinon, även de vi inte har recenserat än, finns de på <a href="/alla-casinon/">Alla casinon A–Ö</a>. Månadens lista över de mest sökta casinona finns på <a href="/">startsidan</a>.</p>
<h2>Alla recensioner ({len(items)} st)</h2>
<ul class="revlist">
{rows}
</ul>
<h2>Så skriver vi recensionerna</h2>
<p>Vi läser casinots villkor, hjälpcenter och betalningssidor och kontrollerar licensen i Spelinspektionens register. Bonusar beskrivs bara när vi har läst villkoren, med omsättningskrav och minsta insättning. Uppgifter kan ändras, så läs alltid villkoren hos casinot innan du spelar. Spel om pengar är för dig som är 18 år eller äldre.</p>
'''
    faq = [
        ("Recenserar ni casinon utan svensk licens?",
         "Nej. Vi skriver bara om casinon med aktiv licens från Spelinspektionen."),
        ("Hur ofta uppdateras recensionerna?",
         "Vi går igenom uppgifterna när casinot ändrar villkor och minst varje månad när listan uppdateras. Datumet för senaste kontroll står i varje recension."),
    ]
    return page(
        "/recensioner/",
        f"Casino recensioner {YEAR} – alla svenska casinon vi testat | GoToCasino.se",
        f"Alla våra {len(items)} recensioner av casinon med svensk licens: licens, uttag, betalningar och bonusvillkor kontrollerade mot casinots egna sidor.",
        f"Casino recensioner {YEAR}",
        "Casino recensioner",
        "Uppdaterad 16 december 2026 · Bara casinon med svensk licens",
        body, faq,
        crumbs=[("Start", "/"), ("Recensioner", "/recensioner/")])

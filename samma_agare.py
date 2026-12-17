# Bygger /casinon-med-samma-agare/: casinon som delar licens (samma licensinnehavare) enligt
# Spelinspektionens register (licenser_data.py) och kända koncerner (KONCERNER nedan, med källa).
# Uppdateras automatiskt när licenser_data.py uppdateras. Kör: python3 sidor.py
import datetime
import html
import re

from common import page, YEAR
from licenser_data import SNAPSHOT, LICENSER
import forslag

e = html.escape
MONTHS = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september", "oktober", "november", "december"]

# Koncerner där flera licensinnehavare ingår. Bara uppgifter vi har en källa för.
# (koncern, [licensinnehavare], källa-text, källa-url)
KONCERNER = [
    ("Paf", ["Paf International p.l.c.", "PAF MT Limited", "PAF New Tech Limited", "Speedy Originals Ltd"],
     "casinonas egna sidor och villkor (dec 2026)", None),
    ("ComeOn Group", ["ComeOn Sweden Ltd", "Casinostugan Ltd", "Hajper Ltd", "Snabbare Ltd"],
     "ComeOn Groups pressmeddelanden", "https://www.mynewsdesk.com/comeon-group"),
    ("LeoVegas Group (ägs av MGM Resorts)", ["Roar Vegas Ltd", "LeoEx Ltd", "Mr Green Limited"],
     "LeoVegas pressmeddelande om köpet av Expekt", "https://news.cision.com/leovegas-mobile-gaming-group/r/leovegas-acquires-expekt,c3306122"),
    ("Betsson Group", ["Spin Nordic Ltd", "BS Nordic Ltd", "NGG Nordic Ltd"],
     "Betsson Group", "https://betssongroup.com/"),
    ("FDJ United (tidigare Kindred)", ["Kaprifol Services Limited", "Tussilago Limited"],
     "FDJ United", "https://fdjunited.com/"),
    ("Videoslots", ["Videoslots Ltd", "Mr Vegas Ltd"], "Mr Vegas villkor (dec 2026)", None),
]


def _date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def _slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("&", "-").replace("ö", "o").replace("å", "a").replace("ä", "a")).strip("-")


REVIEWS = {p for p in forslag.LIVE_PAGES if p.startswith("/recensioner/")}


def brand(name):
    p = f"/recensioner/{_slug(name)}/"
    if name == "Vera&John":
        p = "/recensioner/vera-john/"
    if name == "1X2":
        p = "/recensioner/1x2/"
    return f'<a href="{p}">{e(name)}</a>' if p in REVIEWS else e(name)


def delad_licens():
    rows = []
    for holder, start, end, bet, brands in sorted(LICENSER, key=lambda r: (-len(r[4]), r[0].lower())):
        if len(brands) < 2:
            continue
        slut = _date(end) if end else "inget slutdatum i registret"
        rows.append(f'<tr><th scope="row">{e(holder)}</th><td>{", ".join(brand(b) for b in brands)}</td><td>{len(brands)}</td><td>{slut}</td></tr>')
    return ('<div class="tablewrap"><table class="facts"><thead><tr><th scope="col">Licensinnehavare</th><th scope="col">Casinon under samma licens</th>'
            '<th scope="col">Antal</th><th scope="col">Licensen gäller till</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>"), len(rows)


def koncerner():
    lic = {h: b for h, _, _, _, b in LICENSER}
    out = []
    for name, holders, src, url in KONCERNER:
        missing = [h for h in holders if h not in lic]
        assert not missing, missing
        brands = [b for h in holders for b in lic[h]]
        kalla = f'<a href="{url}">{e(src)}</a>' if url else e(src)
        out.append(f'<tr><th scope="row">{e(name)}</th><td>{", ".join(brand(b) for b in brands)}</td>'
                   f'<td>{len(holders)} bolag</td><td>{kalla}</td></tr>')
    return ('<div class="tablewrap"><table class="facts"><thead><tr><th scope="col">Koncern</th><th scope="col">Casinon</th>'
            '<th scope="col">Licenser</th><th scope="col">Källa</th></tr></thead><tbody>' + "".join(out) + "</tbody></table></div>")


def build():
    tbl, n = delad_licens()
    upd = _date(SNAPSHOT)
    body = f'''
<p>Många svenska casinon är systersajter: olika namn och design, men samma bolag och ibland samma licens. Det spelar roll för dig, eftersom en välkomstbonus bara får ges en gång per spelbolag. Här är alla casinon som delar licens enligt Spelinspektionens register, och de största koncernerna bakom svenska casinon.</p>

<h2>Varför det spelar roll att casinon har samma ägare</h2>
<ul class="plain">
<li><strong>Bonus en gång per licens:</strong> Enligt spellagen (14 kap. 9 §) får ett spelbolag bara ge dig bonus första gången du spelar hos det. Har du redan fått välkomstbonus hos ett casino får du alltså normalt ingen ny hos en systersajt med samma licensinnehavare.</li>
<li><strong>Samma villkor och kundtjänst:</strong> Casinon under samma bolag har ofta samma allmänna villkor, uttagsrutiner och hjälpsidor. Ett problem hos det ena finns ofta hos det andra.</li>
<li><strong>Spelgränser och avstängning:</strong> Spelpaus gäller alla casinon med svensk licens. En paus eller gräns du sätter hos ett enskilt casino kan också gälla systersajter hos samma bolag. Fråga kundtjänst om du är osäker.</li>
<li><strong>Sanktioner:</strong> Får ett bolag en varning eller sanktionsavgift från Spelinspektionen gäller beslutet licensen, alltså alla casinon under den.</li>
</ul>

<h2>Casinon som delar samma licens</h2>
<p>{n} licensinnehavare har mer än ett casino eller en spelsajt registrerad under samma svenska licens. Uppgifterna kommer från <a href="https://www.spelinspektionen.se/licens-o-tillstand/licensregister/">Spelinspektionens licensregister</a>, kontrollerat {upd}. Länkade namn har en recension hos oss.</p>
{tbl}
<p class="note">Bara varumärken vi själva har slagit upp i registret är med. Bolag där registret bara visar ett casino står i <a href="/casinolicenser/">licenstrackern</a>.</p>

<h2>Koncerner med flera licenser</h2>
<p>Större koncerner har ofta ett eget bolag och en egen licens per varumärke. Då gäller bonusregeln per bolag, men ägaren och ofta plattformen är densamma.</p>
{koncerner()}
<p class="note">Licensinnehavare och varumärken från Spelinspektionens register. Vilken koncern bolagen tillhör kommer från källan i tabellen. Ägarförhållanden kan ändras.</p>

<h2>Så kollar du själv vem som äger ett casino</h2>
<ol>
<li>Scrolla längst ned på casinots sajt. Där står bolagsnamnet och licensnumret.</li>
<li>Sök bolagsnamnet i <a href="https://www.spelinspektionen.se/licens-o-tillstand/licensregister/">Spelinspektionens licensregister</a>. Där ser du alla webbadresser som hör till licensen och hur länge den gäller.</li>
<li>Saknas svensk licens ska du inte spela där. Casinon utan svensk licens är inte anslutna till Spelpaus.</li>
</ol>
<p>Läs också om <a href="/nya-casinon/">nya casinon</a>, <a href="/kommande-casinon/">kommande casinon</a> och hur vi <a href="/sa-rankar-vi/">rankar casinon</a>. Spel är för dig över 18 år. Behöver du stöd: <a href="https://stodlinjen.se/">Stödlinjen</a> 020-81 91 00.</p>
'''
    faq = [
        ("Vilka casinon har samma ägare?",
         "Till exempel Paf, Svajpa, 1X2, Körba, Golden Bull och Speedy Casino (Paf-koncernen), ComeOn, Casinostugan, Hajper och Snabbare (ComeOn Group) samt LeoVegas, Expekt och Mr Green (LeoVegas Group). Hela listan står på sidan."),
        ("Kan jag få bonus hos två casinon med samma ägare?",
         "Bonus får bara ges första gången du spelar hos ett spelbolag. Har casinona samma licensinnehavare får du normalt bara en välkomstbonus. Har de olika bolag inom samma koncern kan du få bonus hos båda."),
        ("Hur ser jag vem som äger ett casino?",
         "Bolagsnamn och licensnummer står längst ned på casinots sajt. Sök sedan bolaget i Spelinspektionens licensregister."),
        ("Gäller Spelpaus på alla systersajter?",
         "Ja. Spelpaus gäller alla casinon med svensk licens, oavsett ägare."),
    ]
    return page("/casinon-med-samma-agare/", f"Casinon med samma ägare {YEAR} – systersajter och licenser",
                "Vilka svenska casinon har samma ägare och licens? Systersajter enligt Spelinspektionens register, koncernerna bakom och varför bonusen bara gäller en gång.",
                f"Casinon med samma ägare {YEAR}", "Casinon med samma ägare – systersajter och licenser",
                f"Uppdaterad {upd} · Av Redaktionen · Källa: Spelinspektionens licensregister",
                body, faq, crumbs=[("Start", "/"), ("Licenstracker", "/casinolicenser/"), ("Casinon med samma ägare", "/casinon-med-samma-agare/")])

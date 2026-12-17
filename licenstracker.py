# Bygger /casinolicenser/: licenstracker för svenska onlinecasinolicenser.
# Data i licenser_data.py (uppdateras månadsvis). Historik i licens_historik.json skrivs av den här filen.
# Länkar bara till våra egna recensioner och till Spelinspektionen, aldrig till casinona.
import datetime, html, json, os
import common
import alla_casinon
from licenser_data import SNAPSHOT, LICENSER, ATERKALLADE

e = html.escape
PATH = "/casinolicenser/"
HIST = "licens_historik.json"
MANAD = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti",
         "september", "oktober", "november", "december"]

TODAY = datetime.date.fromisoformat(SNAPSHOT)


def d(s):
    return datetime.date.fromisoformat(s)


def sv(s):
    """'2026-12-17' -> '17 december 2026', '2019-06' -> 'juni 2019'."""
    if s is None:
        return "inget slutdatum angivet"
    p = s.split("-")
    if len(p) == 2:
        return f"{MANAD[int(p[1]) - 1]} {p[0]}"
    return f"{int(p[2])} {MANAD[int(p[1]) - 1]} {p[0]}"


def brands(lst):
    """Varumärken som text; länk bara där vi har en egen recension."""
    if not lst:
        return '<span class="lt-m">Inte kopplat än</span>'
    out = []
    for b in lst:
        r = alla_casinon.REVIEWS.get(b.lower())
        out.append(f'<a href="{r}">{e(b)}</a>' if r else e(b))
    return ", ".join(out)


def add_months(dt, n):
    m = dt.month - 1 + n
    y = dt.year + m // 12
    m = m % 12 + 1
    return dt.replace(year=y, month=m, day=min(dt.day, 28))


YEAR_AGO = add_months(TODAY, -12)
IN_12 = add_months(TODAY, 12)

NYA = sorted([x for x in LICENSER if d(x[1]) > YEAR_AGO], key=lambda x: x[1], reverse=True)
UTGAR = sorted([x for x in LICENSER if x[2] and TODAY <= d(x[2]) <= IN_12], key=lambda x: x[2])
ALLA = sorted(LICENSER, key=lambda x: x[0].lower())
N_BRANDS = sum(len(x[4]) for x in LICENSER)


# Historik: spara bolagslistan per månad och jämför med förra sparade månaden.
def history():
    hist = json.load(open(HIST, encoding="utf-8")) if os.path.exists(HIST) else {}
    hist[SNAPSHOT[:7]] = sorted(x[0] for x in LICENSER)
    with open(HIST, "w", encoding="utf-8") as f:
        json.dump(hist, f, ensure_ascii=False, indent=1, sort_keys=True)
    earlier = sorted(k for k in hist if k < SNAPSHOT[:7])
    if not earlier:
        return None
    prev = earlier[-1]
    now, before = set(hist[SNAPSHOT[:7]]), set(hist[prev])
    return prev, sorted(now - before), sorted(before - now)


def table(rows, cols):
    head = "".join(f'<th scope="col">{c}</th>' for c in cols)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tablewrap"><table class="facts lt"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def dagar_kvar(s):
    n = (d(s) - TODAY).days
    return f"{n} dagar"


CSS = ('<style>.lt-nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0 6px;padding:0;list-style:none}'
       '.lt-nums li{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 14px}'
       '.lt-nums b{display:block;font-size:28px;line-height:1.1;color:var(--ink)}.lt-nums span{display:block;font-size:13px;line-height:1.35;color:var(--muted)}'
       '.lt-m{color:var(--muted);font-size:13px}table.lt td{vertical-align:top}table.lt td:first-child{white-space:nowrap}#lt-alla td:nth-child(3),#lt-alla td:nth-child(4){white-space:nowrap}'
       '#lt-sok{width:100%;max-width:420px;padding:10px 12px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink);font-size:15px;margin:8px 0}'
       '</style>')

SOK_JS = ('<script>document.getElementById("lt-sok").addEventListener("input",function(){var q=this.value.toLowerCase();'
          'document.querySelectorAll("#lt-alla tbody tr").forEach(function(r){r.style.display=r.textContent.toLowerCase().indexOf(q)>-1?"":"none"})})</script>')


def build():
    diff = history()
    nya_rows = [(sv(x[1]), e(x[0]), brands(x[4]), sv(x[2])) for x in NYA]
    ut_rows = [(sv(x[2]), e(x[0]), brands(x[4]), dagar_kvar(x[2])) for x in UTGAR]
    all_rows = [(e(x[0]), brands(x[4]), sv(x[1]), sv(x[2]) if x[2] else '<span class="lt-m">Inget slutdatum i registret</span>',
                 "Ja" if x[3] else "Nej") for x in ALLA]
    at_rows = [(sv(x[0]), e(x[1]), e(x[2]), e(x[3])) for x in ATERKALLADE]
    online_at = [x for x in ATERKALLADE if "inte online" not in x[2] and x[0] >= YEAR_AGO.isoformat()[:len(x[0])]]

    if diff:
        prev, added, removed = diff
        diff_html = (f'<p>Jämfört med registret i {sv(prev)} har {len(added)} bolag tillkommit och {len(removed)} försvunnit.</p>'
                     + (f'<p><strong>Nya i registret:</strong> {e(", ".join(added))}</p>' if added else "")
                     + (f'<p><strong>Borta ur registret:</strong> {e(", ".join(removed))}</p>' if removed else ""))
    else:
        diff_html = (f'<p>Den här månaden gjorde vi vår första fullständiga genomgång av registret ({sv(SNAPSHOT)}). '
                     'Från och med nästa månad visar vi här vilka bolag som har tillkommit och vilka som har försvunnit ur registret sedan förra genomgången.</p>')

    body = f'''{CSS}
<p>Licenstrackern visar vilka bolag som har svensk licens för onlinecasino, vilka licenser som är nya och vilka som snart löper ut. Allt kommer från <a href="https://www.spelinspektionen.se/licens-o-tillstand/licensregister/">Spelinspektionens licensregister</a>, som vi går igenom bolag för bolag varje månad. Casinon med en länk har en egen recension hos oss. Vi länkar inte till casinona från den här sidan.</p>
<ul class="lt-nums">
<li><b>{len(LICENSER)}</b><span>bolag med licens för onlinecasino</span></li>
<li><b>{N_BRANDS}</b><span>casinon och spelsajter som vi har kopplat till bolagen</span></li>
<li><b>{len(NYA)}</b><span>licenser som började gälla de senaste 12 månaderna</span></li>
<li><b>{len(UTGAR)}</b><span>licenser som löper ut inom 12 månader</span></li>
<li><b>{len(online_at)}</b><span>återkallade onlinelicenser de senaste 12 månaderna</span></li>
</ul>
<p class="note">Senast kontrollerad {sv(SNAPSHOT)}. Licenstypen vi följer heter "kommersiellt online" och gäller casino på nätet. Ett bolag kan driva flera casinon under samma licens, se <a href="/casinon-med-samma-agare/">casinon med samma ägare</a>.</p>

<h2 id="nya">Nya licenser de senaste 12 månaderna</h2>
<p>Här är licenserna för onlinecasino som började gälla efter {sv(YEAR_AGO.isoformat())}, nyast först. Registret visar bara den licens som gäller nu, så listan innehåller både helt nya bolag och bolag som har fått en ny licensperiod. Vill du veta vilka nya casinon som faktiskt har öppnat, läs <a href="/nya-casinon/">nya casinon {common.YEAR}</a>. Casinon som har licens men inte har öppnat än står under <a href="/kommande-casinon/">kommande casinon</a>.</p>
{table(nya_rows, ["Licens från", "Licensinnehavare", "Casinon", "Giltig till"])}

<h2 id="utgar">Licenser som löper ut inom 12 månader</h2>
<p>En licens gäller i högst fem år. Bolagen brukar söka en ny licens i god tid, så ett slutdatum betyder inte att casinot stänger. Om en licens inte förnyas försvinner bolaget ur registret och får inte längre ta emot svenska spelare. Vi kontrollerar de här bolagen varje månad.</p>
{table(ut_rows, ["Giltig till", "Licensinnehavare", "Casinon", "Kvar"])}

<h2 id="aterkallade">Återkallade licenser</h2>
<p>Spelinspektionen kan återkalla en licens om ett bolag allvarligt bryter mot spellagen. Det är ovanligt. Under de senaste 12 månaderna har ingen licens för onlinecasino återkallats. Så här ser Spelinspektionens lista över återkallade licenser ut:</p>
{table(at_rows, ["Beslut", "Bolag", "Licenstyp", "Vad hände"])}
<p class="note">Källa: Spelinspektionens beslutslista, kategorin återkallande. Varningar och sanktionsavgifter tar vi inte med här.</p>

<h2 id="andringar">Förändringar sedan förra månaden</h2>
{diff_html}

<h2 id="alla">Alla bolag med licens för onlinecasino</h2>
<p>Hela listan över de {len(LICENSER)} bolagen, i bokstavsordning. Sök på ett casino eller ett bolag för att se vem som står bakom och hur länge licensen gäller. Varumärkena är de webbadresser vi själva har slagit upp i registret. Står det "Inte kopplat än" har vi inte hunnit kontrollera vilka sajter bolaget driver.</p>
<label for="lt-sok" class="lt-m">Sök casino eller bolag</label><br><input id="lt-sok" type="search" placeholder="Till exempel Unibet eller Paf" autocomplete="off">
<div id="lt-alla">{table(all_rows, ["Licensinnehavare", "Casinon", "Licens från", "Giltig till", "Även betting"])}</div>
{SOK_JS}

<h2>Så kontrollerar du ett casinos licens själv</h2>
<ul class="plain">
<li><strong>Sök i licensregistret.</strong> Skriv casinots webbadress i sökrutan i Spelinspektionens licensregister. Där ser du vilket bolag som har licensen och hur länge den gäller.</li>
<li><strong>Kolla sidfoten.</strong> Ett casino med svensk licens ska visa bolagsnamn och licens samt länka till Spelpaus och Stödlinjen.</li>
<li><strong>Finns inte adressen i registret, spela inte där.</strong> Casinon utan svensk licens är inte anslutna till Spelpaus, och vinster därifrån kan bli skattepliktiga.</li>
</ul>

<h2>Så gör vi listan</h2>
<p>Varje månad filtrerar vi Spelinspektionens licensregister på licenstypen kommersiellt online och öppnar varje bolag för att läsa licensens datum. Webbadresserna slår vi upp en och en, så att varje casino hamnar under rätt bolag. Återkallade licenser hämtar vi från Spelinspektionens beslutslista. Läs mer om hur vi arbetar under <a href="/sa-rankar-vi/">så rankar vi</a>. Hittar du ett fel, <a href="/kontakt.html">hör av dig</a>.</p>
'''

    nyast = NYA[0] if NYA else None
    faq = [
        ("Hur många bolag har svensk licens för onlinecasino?",
         f"I {sv(SNAPSHOT[:7])} har {len(LICENSER)} bolag licens för kommersiellt onlinespel enligt Spelinspektionens licensregister. Många av dem driver flera casinon under samma licens."),
        ("Vilket casinobolag fick licens senast?",
         f"Senast började licensen för {nyast[0]} gälla, den {sv(nyast[1])}." + (f" Bolaget driver {', '.join(nyast[4])}." if nyast and nyast[4] else "") if nyast else "Ingen ny licens de senaste 12 månaderna."),
        ("Hur länge gäller en casinolicens i Sverige?",
         "En licens för onlinecasino gäller i högst fem år. Därefter måste bolaget söka en ny licens hos Spelinspektionen."),
        ("Vad händer om ett casinos licens går ut?",
         "Om licensen inte förnyas försvinner bolaget ur licensregistret och får inte längre erbjuda spel till svenska spelare. Spelarnas pengar ska betalas ut enligt villkoren."),
        ("Hur ofta uppdateras licenstrackern?",
         "Vi går igenom hela licensregistret en gång i månaden och skriver datumet för senaste kontrollen överst på sidan."),
    ]
    return common.page(
        PATH,
        f"Licenstracker: svenska casinolicenser {common.YEAR} | GoToCasino.se",
        f"Alla {len(LICENSER)} bolag med svensk licens för onlinecasino: nya licenser, licenser som snart löper ut och återkallade licenser. Uppdateras varje månad.",
        f"Licenstracker: svenska casinolicenser {common.YEAR}",
        f"Licenstracker: svenska casinolicenser {common.YEAR}",
        f"Uppdaterad {sv(SNAPSHOT)} · Källa: Spelinspektionens licensregister",
        body, faq,
        crumbs=[("Start", "/"), ("Nya casinon", "/nya-casinon/"), ("Licenstracker", PATH)])

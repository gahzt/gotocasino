# Datasida: Sveriges mest googlade casinon (/mest-googlade-casinon/).
# Källsida för pressmeddelanden. Läser MONTH, UPDATED och C från forslag.py och rank_history.json.
# Inga affiliatelänkar här: sidan ska gå att citera som neutral källa.
import ast, html, json, os
import common

e = html.escape
SRC = open("forslag.py", encoding="utf-8").read()
_vals = {}
for node in ast.parse(SRC).body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("MONTH", "UPDATED", "C"):
        _vals[node.targets[0].id] = ast.literal_eval(node.value)
MONTH, UPDATED = _vals["MONTH"], _vals["UPDATED"]

# Licensinnehavare enligt Spelinspektionens licensregister (kontrollerat december 2026).
HOLDERS = {
    "Bet365": "Hillside (Europe) ENC", "LeoVegas": "Roar Vegas Ltd", "Unibet": "Kaprifol Services Limited",
    "Lucky Casino": "Glitnor Services Limited", "Expekt": "LeoEx Ltd", "Videoslots": "Videoslots Ltd",
    "Casinostugan": "Casinostugan Ltd", "Maria Casino": "Tussilago Limited", "Paf": "Paf International p.l.c.",
    "Hajper": "Hajper Ltd", "Happy Casino": "Forseti Services Limited", "Mr Vegas": "Mr Vegas Ltd",
    "Snabbare": "Snabbare Ltd", "Betsson": "Spin Nordic Ltd", "ComeOn": "ComeOn Sweden Ltd",
    "Mr Green": "Mr Green Limited", "Speedy Casino": "Speedy Originals Ltd", "Cherry Casino": "Cherry Online Ltd",
    "Svenska Spel Casino": "Svenska Spel Sport & Casino AB", "Bethard": "Bethard Sweden Ltd",
    "GoGo Casino": "Gazelle Co. Limited", "Jalla Casino": "Auto Nordic Ltd", "Otto Casino": "Gullviva Services Limited",
}
# Månadens lista (forslag.C): sorterad på sökvolym, vid lika volym i bokstavsordning. Bara casinon med mätt volym.
_top = sorted([c for c in _vals["C"] if c[1] > 0], key=lambda c: (-c[1], c[0].lower()))
DATA = [(c[0], f"{c[1]:,}".replace(",", " "), HOLDERS.get(c[0], "")) for c in _top]

hist = json.load(open("rank_history.json", encoding="utf-8")) if os.path.exists("rank_history.json") else {}
months = list(hist)
PREV = hist[months[months.index(MONTH) - 1]] if MONTH in months and months.index(MONTH) > 0 else {}


def change(name, pos):
    if not PREV:
        return "–"
    old = PREV.get(name)
    if old is None:
        return "Ny"
    d = old - pos
    return f"↑ {d}" if d > 0 else (f"↓ {-d}" if d < 0 else "→")


def build():
    rows = "\n".join(
        f"<tr><td>{i}</td><td>{e(n)}</td><td>{e(v)}</td><td>{change(n, i)}</td><td>{e(h)}</td></tr>"
        for i, (n, v, h, *_rest) in enumerate(DATA, 1))
    first = "Det här är första utgåvan, så kolumnen Förändring fylls i från nästa månad." if not PREV else \
        "Förändring visar placering jämfört med förra månadens lista."
    body = f'''
<p>Varje månad sammanställer GoToCasino.se vilka casinon som svenskarna söker mest efter på Google. Listan tar bara med spelbolag som har aktiv licens från Spelinspektionen. Siffrorna är uppskattade sökningar per månad på casinots namn, enligt Semrush (databas Sverige).</p>
<p><strong>Fritt att använda:</strong> Du får citera och återpublicera siffrorna om du anger källan <em>GoToCasino.se</em> och gärna länkar till den här sidan. Frågor från press: <a href="mailto:admin@gotocasino.se">admin@gotocasino.se</a>.</p>

<h2>Topplistan {e(MONTH)}</h2>
<div class="tablewrap"><table class="facts">
<thead><tr><th>#</th><th>Casino</th><th>Sökningar/mån (uppskattat)</th><th>Förändring</th><th>Licensinnehavare</th></tr></thead>
<tbody>
{rows}
</tbody></table></div>
<p class="meta">{first} Vid lika sökvolym står casinona i bokstavsordning.</p>

<h2>Så tas listan fram</h2>
<ul>
<li>Sökvolym: Semrush, databas Sverige ("se"). Vi mäter sökningar på varumärkets namn, till exempel "leovegas" eller "lucky casino". Semrush redovisar ett uppskattat månadssnitt, så små förändringar mellan månader ska tolkas försiktigt.</li>
<li>Licens: varje casino kontrolleras mot Spelinspektionens licensregister. Casinon utan svensk licens tas aldrig med.</li>
<li>Listan säger hur mycket ett casino söks, inte hur bra det är. Vi rangordnar inte efter bonusar eller ersättning.</li>
<li>Uppdaterad: {e(UPDATED)}.</li>
</ul>

<h2>Spela ansvarsfullt</h2>
<p>Spel om pengar kan vara beroendeframkallande. 18 års åldersgräns gäller. Stödlinjen ger anonymt och kostnadsfritt stöd på 020-81 91 00. På Spelpaus.se kan du stänga av dig från allt spel hos svenska licensinnehavare.</p>
'''
    faq = [
        ("Vilket casino är mest googlat i Sverige?",
         f"I {MONTH} delar {DATA[0][0]} och {DATA[1][0]} förstaplatsen med cirka {DATA[0][1]} uppskattade sökningar per månad var." if DATA[0][1] == DATA[1][1]
         else f"I {MONTH} är {DATA[0][0]} mest googlat med cirka {DATA[0][1]} uppskattade sökningar per månad."),
        ("Får jag använda siffrorna?", "Ja. Ange GoToCasino.se som källa och länka gärna till den här sidan."),
        ("Är casinona på listan rekommendationer?", "Nej. Listan visar sökintresse, inte kvalitet. Alla casinon på listan har svensk licens."),
    ]
    return common.page("/mest-googlade-casinon/",
                       f"Sveriges mest googlade casinon {MONTH} – data | GoToCasino.se",
                       f"Månadens lista över de casinon svenskarna söker mest efter på Google, {MONTH}. Bara spelbolag med svensk licens. Fri att citera med källa.",
                       f"Sveriges mest googlade casinon – {MONTH}",
                       f"Sveriges mest googlade casinon – {MONTH}",
                       f"Uppdaterad {e(UPDATED)} · Källa: Semrush (Sverige), Spelinspektionens licensregister",
                       body, faq, crumbs=[("Start", "/"), ("Mest googlade casinon", "/mest-googlade-casinon/")])

# Bygger /kommande-casinon/: casinon som har svensk licens i Spelinspektionens register men inte har lanserat än.
# Inga länkar till casinona förrän de är live och vi har läst deras villkor.
from common import page
from common import YEAR

# namn, webbadress (text, ingen länk), licenshavare, licens enligt registret, status på sajten
KOMMANDE = [
    ("CasinoFruit", "casinofruit.com", "Casinolinjen Sweden LTD (Malta)",
     "Samma licens som Casinolinjen (nr 26Si612), 17 november 2026 – 16 november 2031",
     "Sajten svarade inte när vi besökte den."),
    ("One Casino", "onecasino.se", "Antenor Services Limited (Malta)",
     "Kommersiellt online och vadhållning, 17 september 2026 – 16 september 2031",
     "Sajten visar ett underhållsmeddelande om att nya funktioner läggs till."),
    ("Los Vegas Casino", "losvegas.bet", "SuprPlay Limited (Malta), som även driver Duelz, Nyspins och Voodoo Dreams",
     "Adressen finns under SuprPlays svenska licens",
     "Sajten visar att casinot snart blir tillgängligt i Sverige."),
]


def rows():
    out = []
    for name, site, holder, lic, status in KOMMANDE:
        out.append(f'<li><h3>{name}</h3><div class="tablewrap"><table class="facts"><tbody>'
                   f'<tr><th scope="row">Webbadress</th><td>{site}</td></tr>'
                   f'<tr><th scope="row">Licenshavare</th><td>{holder}</td></tr>'
                   f'<tr><th scope="row">Svensk licens</th><td>{lic}</td></tr>'
                   f'<tr><th scope="row">Status 17 december</th><td>{status}</td></tr>'
                   f'</tbody></table></div></li>')
    return '<ul class="cards">' + "".join(out) + "</ul>"


BODY = f'''
<p>Här samlar vi casinon som redan har fått svensk licens av Spelinspektionen men ännu inte har öppnat för spelare. Vi bevakar Spelinspektionens licensregister och besöker sajterna själva. Så fort ett casino har lanserat läser vi villkoren och skriver en recension.</p>

<h2>Kommande casinon med svensk licens</h2>
<p>Vi länkar inte till casinona förrän de är öppna och vi har kontrollerat vad de erbjuder.</p>
{rows()}
<p class="note">Licenserna kontrollerade i Spelinspektionens licensregister och sajterna besökta 17 december 2026. Casinon utan svensk licens tar vi aldrig med.</p>

<h2>Nyligen lanserade casinon</h2>
<p>Bland nyare casinon som redan är öppna har vi recenserat <a href="/recensioner/casinolinjen/">Casinolinjen</a> (har nyss öppnat), <a href="/recensioner/storspelare/">Storspelare</a>, <a href="/recensioner/bingo-com/">Bingo.com</a>, <a href="/recensioner/wunderino/">Wunderino</a>, <a href="/recensioner/lodur/">Lodur</a>, <a href="/recensioner/mega-riches/">Mega Riches</a>, <a href="/recensioner/jubla/">Jubla</a>, <a href="/recensioner/snurr-casino/">Snurr Casino</a>, <a href="/recensioner/svajpa/">Svajpa</a>, <a href="/recensioner/korba/">Körba</a> och <a href="/recensioner/reviant/">Reviant</a>. Se hela listan med licensdatum på <a href="/nya-casinon/">nya casinon 2026</a>. Alla nya och utgående licenser finns i vår <a href="/casinolicenser/">licenstracker</a>.</p>

<h2>Hur vet man att ett nytt casino är lagligt?</h2>
<ul class="plain">
<li><strong>Sök i licensregistret.</strong> Alla bolag med svensk licens och deras webbadresser finns i Spelinspektionens licensregister. Finns inte adressen där ska du inte spela.</li>
<li><strong>Titta i sidfoten.</strong> Ett casino med svensk licens ska visa bolagsnamn, licens och länkar till Spelpaus och Stödlinjen.</li>
<li><strong>Var försiktig med nya namn i sociala medier.</strong> Casinon utan svensk licens marknadsförs ofta som nya. De är inte anslutna till Spelpaus och vinsterna kan bli skattepliktiga.</li>
</ul>

<h2>Varför har nya casinon licens innan de öppnar?</h2>
<p>Ett bolag måste ha licens innan det får erbjuda spel till svenska spelare. Det tar ofta några veckor eller månader mellan beslutet och lanseringen, eftersom tekniken, betalningarna och kopplingen till Spelpaus ska vara på plats. Därför kan ett casino finnas i registret långt innan sajten öppnar.</p>
'''

FAQ = [
    ("Vilka nya casinon öppnar snart?",
     "CasinoFruit och One Casino har fått svensk licens under hösten 2026 men har inte öppnat än. Systersajten Casinolinjen öppnade i december. Los Vegas Casino finns under SuprPlays licens och visar att det snart öppnar i Sverige."),
    ("Får jag spela på ett casino som inte har lanserat?",
     "Nej, sajterna tar inte emot spelare än. Vänta tills casinot har öppnat och kontrollera att webbadressen finns i Spelinspektionens licensregister."),
    ("Hur hittar ni kommande casinon?",
     "Vi går igenom nya licensbeslut i Spelinspektionens licensregister och besöker de webbadresser som anges där."),
]


def build():
    return page(
        "/kommande-casinon/",
        "Kommande casinon 2027 – nya licenser som snart öppnar | GoToCasino.se",
        "Kommande casinon med svensk licens: CasinoFruit, One Casino och Los Vegas har fått licens men inte öppnat. Vi bevakar registret.",
        f"Kommande casinon {YEAR}",
        "Kommande casinon",
        "Uppdaterad 17 december 2026 · Kontrollerat mot Spelinspektionens licensregister",
        BODY, FAQ,
        crumbs=[("Start", "/"), ("Nya casinon", "/nya-casinon/"), ("Kommande casinon", "/kommande-casinon/")])

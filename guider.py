# Bygger /om-oss/ (vilka vi är och hur vi granskar) och /casino-skatt/ (skatteregler för spelvinster).
from common import page

OM_BODY = '''
<p>GoToCasino.se är en svensk jämförelsesajt för casinon med licens från Spelinspektionen. Sajten drivs av Emanuel Erim i Sverige. Vi driver inget spel själva, tar inte emot insättningar och listar aldrig casinon utan svensk licens.</p>

<h2>Så tar vi fram listan</h2>
<ul class="plain">
<li><strong>Bara svensk licens.</strong> Varje casino kontrolleras mot <a href="https://www.spelinspektionen.se/">Spelinspektionens</a> licensregister. Vi går igenom registret varje månad och tar bort casinon vars licens har gått ut eller dragits in.</li>
<li><strong>Ordning efter sökintresse.</strong> Topplistan på <a href="/">startsidan</a> rangordnas efter hur många som googlar casinot i Sverige under månaden (Semrush, svensk databas). Det är ett mått på hur kända casinona är, inte ett betyg.</li>
<li><strong>Vi läser villkoren.</strong> Bonusar, omsättningskrav, uttagstider och betalmetoder hämtar vi från casinonas egna villkor och sidor. Vi skriver bara det vi själva har kunnat kontrollera, och datumet för kontrollen står på varje sida.</li>
<li><strong>Nya casinon bevakas.</strong> När Spelinspektionen ger en ny licens följer vi när sajten öppnar. Se <a href="/nya-casinon/">nya casinon</a> och <a href="/kommande-casinon/">kommande casinon</a>.</li>
</ul>

<h2>Så tjänar vi pengar</h2>
<p>Vissa länkar till casinon är annonslänkar. Om du registrerar dig via dem kan vi få ersättning från casinot. Det kostar inget för dig, och ersättningen påverkar inte ordningen i topplistan, som bara bygger på sökdata. Alla sidor med annonslänkar är märkta med "Reklam" högst upp.</p>

<h2>Ansvarsfullt spel</h2>
<p>Spel om pengar kan vara beroendeframkallande. Spela bara för pengar du har råd att förlora och sätt gränser för insättningar och tid, något alla casinon med svensk licens måste erbjuda. Behöver du stöd kan du ringa <a href="https://stodlinjen.se/">Stödlinjen</a> på 020-81 91 00. På <a href="https://www.spelpaus.se/">Spelpaus.se</a> kan du stänga av dig från allt licensierat spel i Sverige.</p>

<h2>Rättelser och kontakt</h2>
<p>Har vi fel om ett villkor, en licens eller en uttagstid? Skriv till <a href="mailto:admin@gotocasino.se">admin@gotocasino.se</a> så rättar vi.</p>
'''

OM_FAQ = [
    ("Vem driver GoToCasino.se?",
     "Sajten drivs av Emanuel Erim i Sverige. Kontakt: admin@gotocasino.se."),
    ("Är GoToCasino.se ett casino?",
     "Nej. Vi jämför casinon med svensk licens men driver inget spel och tar inte emot pengar."),
    ("Påverkar ersättning från casinon er topplista?",
     "Nej. Topplistan rangordnas efter hur många som söker på casinot i Sverige. Ersättning från annonslänkar påverkar inte ordningen."),
    ("Varför listar ni bara casinon med svensk licens?",
     "Casinon med svensk licens följer spellagen, är anslutna till Spelpaus och vinsterna är skattefria. Casinon utan svensk licens får inte marknadsföras i Sverige."),
]


SKATT_BODY = '''
<p>Vinster från casinon med svensk licens är skattefria. Spelar du hos ett casino som riktar sig till Sverige utan att ha svensk licens kan du däremot behöva betala 30 procent i skatt på nettovinsten. Här går vi igenom reglerna enligt Skatteverket.</p>

<h2>När är casinovinster skattefria?</h2>
<p>Enligt <a href="https://www.skatteverket.se/4.dfe345a107ebcc9baf80007325.html">Skatteverket</a> är en spelvinst skattefri om något av följande gäller:</p>
<ul class="plain">
<li>Vinsten är högst 100 kr.</li>
<li>Spelet kräver svensk licens och spelbolaget har det. Det gäller alla casinon på GoToCasino.se.</li>
<li>Spelet kräver inte svensk licens och riktar sig till den svenska marknaden eller till en marknad inom EES.</li>
</ul>

<h2>När måste du betala skatt?</h2>
<p>Vinster över 100 kr är skattepliktiga om:</p>
<ul class="plain">
<li>Spelet riktar sig till Sverige och kräver svensk licens, men spelbolaget saknar licens. Det gäller casinon som marknadsför sig mot svenska spelare utan licens från Spelinspektionen.</li>
<li>Spelet sker på nätet och inte riktar sig till en marknad inom EES.</li>
<li>Du spelar fysiskt utanför EES, till exempel på ett casino i USA.</li>
</ul>
<p>Du tar då upp nettovinsten som inkomst av kapital och betalar 30 procent i skatt. Nettovinsten är dina vinster minus dina insatser under ett kalenderår, räknat per spelbolag. Förluster hos ett bolag kan inte kvittas mot vinster hos ett annat, och förluster är inte avdragsgilla.</p>

<h2>Exempel</h2>
<div class="tablewrap"><table class="facts">
<thead><tr><th scope="col">Situation</th><th scope="col">Skatt</th></tr></thead>
<tbody>
<tr><th scope="row">Du vinner 20 000 kr hos ett casino med svensk licens</th><td>0 kr</td></tr>
<tr><th scope="row">Du vinner 20 000 kr och satsade 5 000 kr under året hos ett casino som riktar sig till Sverige utan svensk licens</th><td>30 % av 15 000 kr = 4 500 kr</td></tr>
<tr><th scope="row">Du vinner 80 kr, oavsett casino</th><td>0 kr</td></tr>
</tbody></table></div>
<p class="note">Exemplen bygger på Skatteverkets regler i december 2026. Kontakta Skatteverket om du är osäker på vad som gäller för dig.</p>

<h2>Varför casinon utan svensk licens inte är ett alternativ</h2>
<p>Utöver skatten saknar casinon utan svensk licens skyddet i spellagen: de är inte anslutna till Spelpaus, du har inte samma krav på tydliga bonusvillkor och det är svårare att få hjälp om ett uttag fastnar. Vi listar därför bara casinon med svensk licens. Se <a href="/">topplistan</a>, <a href="/nya-casinon/">nya casinon</a> eller <a href="/casino-med-snabba-uttag/">casino med snabba uttag</a>.</p>
'''

SKATT_FAQ = [
    ("Är casinovinster skattefria i Sverige?",
     "Ja, om casinot har svensk licens från Spelinspektionen. Vinster upp till 100 kr är alltid skattefria."),
    ("Hur mycket skatt betalar man på casinovinster?",
     "Är vinsten skattepliktig betalar du 30 procent på nettovinsten, alltså vinster minus insatser under året hos samma spelbolag. Den deklareras som inkomst av kapital."),
    ("Är vinster från casinon med licens i Malta skattefria?",
     "Inte om casinot riktar sig till svenska spelare utan att ha svensk licens. Då är vinster över 100 kr skattepliktiga enligt Skatteverket."),
    ("Måste jag deklarera vinster från ett svenskt casino?",
     "Nej. Vinster från casinon med svensk licens är skattefria och ska inte deklareras."),
]


def build_om():
    return page("/om-oss/", "Om GoToCasino.se – vilka vi är och hur vi granskar casinon",
                "Vem som driver GoToCasino.se, hur topplistan tas fram, hur vi kontrollerar licenser och villkor och hur sajten finansieras.",
                "Om GoToCasino.se", "Om GoToCasino.se", "Uppdaterad 16 december 2026",
                OM_BODY, OM_FAQ, crumbs=[("Start", "/"), ("Om oss", "/om-oss/")])


def build_skatt():
    return page("/casino-skatt/", "Casino skatt 2027 – är casinovinster skattefria? | GoToCasino.se",
                "Casino och skatt: vinster från casinon med svensk licens är skattefria. När du ändå måste betala 30 % skatt, hur nettovinsten räknas och exempel.",
                "Casino skatt 2027 – är vinsterna skattefria?", "Casino och skatt – när är vinster skattefria?",
                "Uppdaterad 16 december 2026 · Källa: Skatteverket",
                SKATT_BODY, SKATT_FAQ, crumbs=[("Start", "/"), ("Casino skatt", "/casino-skatt/")])

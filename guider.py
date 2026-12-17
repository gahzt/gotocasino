# Bygger förtroendesidorna /om-oss/, /sa-rankar-vi/, /ansvarsfullt-spelande/ och /casino-skatt/.
from common import page
from common import YEAR

import json

ORG_LD = json.dumps({
    "@context": "https://schema.org", "@type": "Organization", "name": "GoToCasino.se",
    "url": "https://gotocasino.se/", "logo": "https://gotocasino.se/img/og.png", "email": "admin@gotocasino.se",
    "sameAs": ["https://www.linkedin.com/company/gotocasino", "https://se.trustpilot.com/review/gotocasino.se"],
}, ensure_ascii=False)

OM_BODY = f'''
<script type="application/ld+json">{ORG_LD}</script>
<p>GoToCasino.se är en svensk jämförelsesajt för casinon med licens från Spelinspektionen. Vi driver inget spel själva, tar inte emot insättningar och listar aldrig casinon utan svensk licens.</p>

<h2>Vad vi gör</h2>
<p>Varje månad tar vi fram en lista över de casinon med svensk licens som flest googlar i Sverige. Vi skriver också recensioner och guider, till exempel om <a href="/nya-casinon/">nya casinon</a>, <a href="/casino-med-swish/">casino med Swish</a> och <a href="/casino-med-snabba-uttag/">snabba uttag</a>. Uppgifterna hämtar vi från casinonas egna sidor och villkor. Hur listan tas fram beskriver vi i detalj på sidan <a href="/sa-rankar-vi/">Så rankar vi casinon</a>.</p>

<h2>Så tjänar vi pengar</h2>
<p>GoToCasino.se finansieras med affiliate-ersättning. Det betyder att vissa länkar till casinon är annonslänkar, och om du registrerar dig via dem kan vi få ersättning från casinot. Det kostar inget extra för dig. Ersättningen påverkar inte ordningen i topplistan, som bara bygger på sökdata, och ett casino kan inte betala för en bättre plats. Alla sidor med annonslänkar är märkta med "Reklam" högst upp.</p>

<h2>Ansvarsfullt spelande</h2>
<p>Spel om pengar kan vara beroendeframkallande och är bara för dig som har fyllt 18 år. Vi marknadsför bara casinon som är anslutna till Spelpaus. Läs om spelgränser, varningstecken och var du får hjälp på sidan <a href="/ansvarsfullt-spelande/">Ansvarsfullt spelande</a>. Behöver du stöd direkt kan du ringa <a href="https://stodlinjen.se/">Stödlinjen</a> på 020-81 91 00.</p>

<h2>Rättelser och kontakt</h2>
<p>Har vi fel om ett villkor, en licens eller en uttagstid? Skriv till <a href="mailto:admin@gotocasino.se">admin@gotocasino.se</a> så rättar vi. Fler sätt att nå oss finns på <a href="/kontakt.html">kontaktsidan</a>.</p>
'''

OM_FAQ = [
    ("Är GoToCasino.se ett casino?",
     "Nej. Vi jämför casinon med svensk licens men driver inget spel och tar inte emot pengar."),
    ("Hur tjänar GoToCasino.se pengar?",
     "Genom affiliate-ersättning. Registrerar du dig hos ett casino via en annonslänk kan vi få ersättning från casinot. Det kostar inget för dig."),
    ("Påverkar ersättning från casinon er topplista?",
     "Nej. Topplistan rangordnas efter hur många som söker på casinot i Sverige. Ersättning från annonslänkar påverkar inte ordningen."),
    ("Varför listar ni bara casinon med svensk licens?",
     "Casinon med svensk licens följer spellagen, är anslutna till Spelpaus och vinsterna är skattefria. Casinon utan svensk licens får inte marknadsföras i Sverige."),
]


METOD_BODY = '''
<p>Här beskriver vi hur topplistan och övriga listor på GoToCasino.se tas fram. Kort sagt: bara casinon med svensk licens kommer med, och ordningen bygger på sökdata, inte på vem som betalar.</p>

<h2>1. Bara casinon med svensk licens</h2>
<p>Ett casino måste ha en giltig licens för kommersiellt onlinespel från <a href="https://www.spelinspektionen.se/">Spelinspektionen</a> för att synas hos oss. Vi kontrollerar varje casino i Spelinspektionens licensregister när det läggs till och går igenom listan igen varje månad. Har licensen gått ut eller dragits in tas casinot bort. Casinon som fått licens men ännu inte öppnat står under <a href="/kommande-casinon/">kommande casinon</a>, utan länkar.</p>

<h2>2. Ordningen bygger på sökintresse</h2>
<p>Topplistan på <a href="/">startsidan</a> rangordnas efter hur många som googlar casinots namn i Sverige under en månad. Siffrorna hämtar vi från analysverktyget Semrush och dess svenska databas. Det casino som flest söker på hamnar först.</p>
<ul class="plain">
<li><strong>Varför sökdata?</strong> Det är ett mått som går att kontrollera och som visar vilka casinon svenska spelare faktiskt letar efter. Varken vi eller casinona kan påverka det.</li>
<li><strong>Vad det inte är:</strong> Placeringen är inget betyg och säger inte att ett casino är bättre än ett annat. Ett nytt casino kan vara bra även om få söker på det ännu.</li>
<li><strong>Datakälla och datum:</strong> Semrush, databas "se" (Google Sverige), sökvolym per månad för casinots varumärke. Nuvarande lista: __MONTH__, uppdaterad __UPDATED__. Sökningar som "casino" eller "free spins" räknas inte, bara casinots eget namn.</li>
<li><strong>Nya casinon utan sökdata:</strong> Casinon som är för nya för att ha mätbar sökvolym står efter de andra och märks "Nytt casino".</li>
<li><strong>Trendpilar:</strong> Pilarna ↑ och ↓ visar om casinot har klättrat eller tappat jämfört med förra månadens lista.</li>
</ul>

<h2>3. Uppgifter kontrolleras mot casinots egna villkor</h2>
<p>Bonusar, omsättningskrav, uttagstider, betalmetoder och antal spel hämtar vi från casinots egen sajt och allmänna villkor. Vi skriver bara det vi själva har kunnat läsa där. Har vi inte kunnat kontrollera en uppgift skriver vi det rakt ut, till exempel "Uttagstid: Ej verifierad", i stället för att gissa eller ta siffror från andra jämförelsesajter. Datumet för kontrollen står på varje sida.</p>

<h2>4. Filter och kategorisidor</h2>
<p>Filtren och kategorisidorna, som <a href="/casino-med-swish/">casino med Swish</a> eller <a href="/casino-med-snabba-uttag/">snabba uttag</a>, visar casinon som har just den egenskapen enligt sin egen sajt.</p>

<h2>5. Nya casinon</h2>
<p>På sidan <a href="/nya-casinon/">nya casinon</a> står casinon som fått licens eller öppnat under 2025–2026 överst. Etiketter som "Snabba uttag" sätter vi bara när det finns uppgifter som stödjer dem. Vi skriver aldrig att ett casino är "spelarnas favorit" eller liknande utan data bakom.</p>

<h2>6. Ersättning påverkar inte ordningen</h2>
<p>Vi kan få ersättning när du registrerar dig via en annonslänk. Ersättningen påverkar inte var ett casino hamnar i listan, och ett casino kan inte köpa en bättre plats. Läs mer om hur sajten finansieras på sidan <a href="/om-oss/">om oss</a>.</p>

<h2 id="snabbkoll">7. Snabbkoll i recensionerna</h2>
<p>Varje recension har en snabbkoll med fyra områden. Bedömningen bygger bara på uppgifterna i recensionens faktaruta och följer samma regler för alla casinon:</p>
<ul class="plain">
<li><strong>Licens:</strong> Bra om den svenska licensen gäller minst två år till, annars Okej.</li>
<li><strong>Bonusvillkor:</strong> Bra om det inte finns någon bonus, om erbjudandet saknar omsättningskrav eller om det finns ett erbjudande med högst 1x. Okej upp till 20x. Svagare över 20x.</li>
<li><strong>Uttag:</strong> Bra om casinot lovar uttag direkt eller inom minuter, Okej om det anger timmar eller bankdagar, annars Okänt.</li>
<li><strong>Betalningar:</strong> Bra med Swish och minst tre metoder, Okej med Swish eller minst två metoder, Svagare med en metod som inte är Swish.</li>
</ul>
<p>Okänt betyder att vi inte har kunnat läsa uppgiften hos casinot. Snabbkollen påverkar inte topplistan.</p>

<h2 id="redaktionell-policy">8. Redaktionell policy</h2>
<p>Recensioner och guider på GoToCasino.se skrivs och granskas av Redaktionen. Vi publicerar inga personnamn, men samma regler gäller för allt vi skriver:</p>
<ul class="plain">
<li><strong>Egna källor:</strong> Varje recension bygger på minst tre uppgifter som vi själva har läst hos casinot, till exempel licens, betalmetoder, uttagstid eller bonusvillkor. Licensen kontrolleras alltid i Spelinspektionens register.</li>
<li><strong>Datum på allt:</strong> Varje recension visar när den senast kontrollerades. Ändrar casinot sina villkor uppdaterar vi sidan och datumet.</li>
<li><strong>Inga gissningar:</strong> Det vi inte har kunnat läsa själva står som "Ej verifierad" eller "Okänt". Vi hittar inte på betyg, spelarfavoriter eller uttagstider.</li>
<li><strong>Ingen köpt placering:</strong> Casinon kan inte betala för en recension, ett bättre omdöme eller en högre plats. Affiliate-avtal påverkar inte vad vi skriver.</li>
<li><strong>Tester med egna pengar:</strong> Har vi gjort en insättning och ett uttag själva står det tydligt i recensionen, med datum. Annars bygger uppgifterna på casinots villkor och hjälpsidor.</li>
<li><strong>Annonslänkar:</strong> Alla länkar till casinon är märkta som annonslänkar (rel="sponsored") och sidorna har reklammärkning högst upp.</li>
<li><strong>Måttfull marknadsföring:</strong> Vi följer spellagen. Vi lovar aldrig vinster, riktar oss inte till personer under 18 år och visar alltid Spelpaus och Stödlinjen.</li>
</ul>

<h2>9. Uppdateringar och rättelser</h2>
<p>Topplistan uppdateras en gång i månaden med nya sökdata. Recensioner och guider uppdateras när villkor eller betalmetoder ändras. Ser du ett fel? Mejla <a href="mailto:admin@gotocasino.se">admin@gotocasino.se</a> så rättar vi.</p>
'''

METOD_FAQ = [
    ("Hur rankar GoToCasino.se casinon?",
     "Topplistan rangordnas efter hur många som googlar casinots namn i Sverige under månaden, enligt Semrushs svenska databas. Bara casinon med svensk licens kommer med."),
    ("Kan ett casino betala för en bättre placering?",
     "Nej. Ordningen bygger bara på sökdata. Ersättning från annonslänkar påverkar inte placeringen."),
    ("Hur ofta uppdateras topplistan?",
     "En gång i månaden. Licenserna kontrolleras mot Spelinspektionens register vid varje uppdatering."),
    ("Vem skriver recensionerna på GoToCasino.se?",
     "Redaktionen på GoToCasino.se. Varje recension bygger på uppgifter vi själva har läst hos casinot och i Spelinspektionens register, och visar när den senast kontrollerades."),
    ("Betyder förstaplatsen att casinot är bäst?",
     "Nej. Placeringen visar hur många som söker på casinot, inte ett betyg. Läs recensionerna och villkoren innan du väljer."),
]


ANSVAR_BODY = '''
<p>Spel om pengar ska vara underhållning, inte ett sätt att tjäna pengar. Här samlar vi verktygen som finns för att hålla spelandet under kontroll och var du får hjälp om det har gått för långt. Spel är bara tillåtet för dig som har fyllt 18 år.</p>

<h2>Behöver du hjälp nu?</h2>
<ul class="plain">
<li><strong>Stödlinjen:</strong> Ring <a href="tel:020819100">020-81 91 00</a> eller chatta via <a href="https://stodlinjen.se/">stodlinjen.se</a>. Gratis och anonymt, både för dig som spelar och för anhöriga.</li>
<li><strong>Spelpaus:</strong> Stäng av dig från allt spel med svensk licens på <a href="https://www.spelpaus.se/">spelpaus.se</a>. Du loggar in med BankID.</li>
</ul>

<h2>Spelpaus – stäng av dig från allt licensierat spel</h2>
<p>Spelpaus är det nationella avstängningsregistret som Spelinspektionen ansvarar för. När du har stängt av dig kan du inte spela hos något bolag med svensk licens, och de får inte skicka reklam direkt till dig. Du kan välja en avstängning på en, tre eller sex månader, eller tills vidare. Avstängningen kan inte hävas innan tiden har gått ut. Alla casinon på GoToCasino.se har svensk licens och är därför anslutna till Spelpaus.</p>

<h2>Verktyg som alla svenska casinon måste erbjuda</h2>
<ul class="plain">
<li><strong>Insättningsgräns:</strong> Du måste sätta en gräns för hur mycket du får sätta in per dag, vecka eller månad innan du kan spela. En sänkt gräns gäller direkt, en höjning först efter en väntetid.</li>
<li><strong>Tidsgränser:</strong> Du kan begränsa hur länge du får vara inloggad.</li>
<li><strong>Snabbknappar:</strong> Högst upp på sajten finns knappar till Spelpaus, spelgränser och ett självtest.</li>
<li><strong>Bonus bara en gång:</strong> Casinon med svensk licens får bara ge bonus första gången du spelar hos dem.</li>
</ul>

<h2>Tips för att spela med kontroll</h2>
<ul class="plain">
<li>Bestäm en budget innan du börjar och spela bara för pengar du har råd att förlora.</li>
<li>Se förluster som kostnaden för underhållningen. Försök aldrig vinna tillbaka det du har förlorat.</li>
<li>Spela inte när du är nedstämd, stressad eller har druckit alkohol.</li>
<li>Ta pauser och sätt en tidsgräns.</li>
<li>Låna aldrig pengar för att spela.</li>
</ul>

<h2>Varningstecken</h2>
<p>Känner du igen dig i något av det här kan det vara dags att ta en paus eller prata med någon:</p>
<ul class="plain">
<li>Du spelar för mer pengar eller längre tid än du hade tänkt.</li>
<li>Du försöker vinna tillbaka förluster.</li>
<li>Du döljer ditt spelande för familj eller vänner.</li>
<li>Spelandet påverkar din ekonomi, ditt arbete eller dina relationer.</li>
<li>Du blir rastlös eller irriterad när du försöker spela mindre.</li>
</ul>
<p>Du kan göra ett självtest och läsa mer på <a href="https://stodlinjen.se/">stodlinjen.se</a>. Är du orolig för någon annan kan du också ringa Stödlinjen.</p>

<h2>Vårt ansvar</h2>
<p>Vi marknadsför bara casinon med svensk licens och följer spellagens krav på måttfull marknadsföring. Vi riktar oss inte till personer under 18 år, och varje sida har tydlig reklammärkning och information om Spelpaus och Stödlinjen. Läs mer på sidan <a href="/om-oss/">om oss</a>.</p>
'''

ANSVAR_FAQ = [
    ("Hur stänger jag av mig från spel?",
     "Gå till spelpaus.se och logga in med BankID. Du kan stänga av dig i en, tre eller sex månader eller tills vidare. Det gäller allt spel med svensk licens."),
    ("Vart kan jag vända mig om jag har spelproblem?",
     "Ring Stödlinjen på 020-81 91 00 eller chatta via stodlinjen.se. Det är gratis och anonymt, även för anhöriga."),
    ("Kan jag häva Spelpaus i förtid?",
     "Nej. Avstängningen gäller hela den tid du har valt."),
    ("Vilken åldersgräns gäller för casino?",
     "Du måste ha fyllt 18 år för att spela på casino med svensk licens."),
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
                "Vem som driver GoToCasino.se, hur sajten finansieras med affiliate-ersättning och hur du når oss. Vi listar bara casinon med svensk licens.",
                "Om GoToCasino.se", "Om GoToCasino.se", "Uppdaterad 17 december 2026",
                OM_BODY, OM_FAQ, crumbs=[("Start", "/"), ("Om oss", "/om-oss/")])


def build_skatt():
    return page("/casino-skatt/", f"Casino skatt {YEAR} – är casinovinster skattefria? | GoToCasino.se",
                "Casino och skatt: vinster från casinon med svensk licens är skattefria. När du ändå måste betala 30 % skatt, hur nettovinsten räknas och exempel.",
                f"Casino skatt {YEAR} – är vinsterna skattefria?", "Casino och skatt – när är vinster skattefria?",
                "Uppdaterad 16 december 2026 · Källa: Skatteverket",
                SKATT_BODY, SKATT_FAQ, crumbs=[("Start", "/"), ("Casino skatt", "/casino-skatt/")])


def build_metod():
    import forslag
    body = METOD_BODY.replace("__MONTH__", forslag.MONTH).replace("__UPDATED__", forslag.UPDATED)
    return page("/sa-rankar-vi/", "Så rankar vi casinon – vår metod | GoToCasino.se",
                "Så tar GoToCasino.se fram topplistan: bara casinon med svensk licens, ordning efter sökintresse i Sverige (Semrush) och villkor vi läst själva.",
                "Så rankar vi casinon", "Så rankar vi casinon", "Uppdaterad 17 december 2026 · Av Redaktionen",
                body, METOD_FAQ, crumbs=[("Start", "/"), ("Så rankar vi", "/sa-rankar-vi/")])


def build_ansvar():
    return page("/ansvarsfullt-spelande/", "Ansvarsfullt spelande – Spelpaus, spelgränser och hjälp",
                "Spela med kontroll: så fungerar Spelpaus och spelgränser, varningstecken på spelproblem och var du får hjälp. Stödlinjen 020-81 91 00. 18+.",
                "Ansvarsfullt spelande", "Ansvarsfullt spelande", "Uppdaterad 17 december 2026",
                ANSVAR_BODY, ANSVAR_FAQ, crumbs=[("Start", "/"), ("Ansvarsfullt spelande", "/ansvarsfullt-spelande/")])

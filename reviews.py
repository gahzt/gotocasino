from common import page

LICREG = '<a href="https://www.spelinspektionen.se/licensregister/">Spelinspektionens licensregister</a>'

OTTO_BODY = f'''
<p>Otto Casino är ett casino med svensk licens där du loggar in med BankID och kan börja spela utan att fylla i något registreringsformulär. Här går vi igenom licens, välkomsterbjudande, betalningar och spelutbud, med uppgifter hämtade från Ottos egna sidor.</p>

<div class="tablewrap"><table class="facts">
<tbody>
<tr><th scope="row">Licenshavare</th><td>Gullviva Services Limited (Malta)</td></tr>
<tr><th scope="row">Svensk licens</th><td>Ja, nr 25Si951, giltig t.o.m. 15 september 2030</td></tr>
<tr><th scope="row">Inloggning</th><td>BankID, utan separat registrering</td></tr>
<tr><th scope="row">Betalmetoder</th><td>Swish och Trustly</td></tr>
<tr><th scope="row">Uttagstid enligt casinot</th><td>Några minuter till ditt bankkonto</td></tr>
<tr><th scope="row">Välkomsterbjudande</th><td>Välj mellan 10 free spins utan insättning eller 100 % upp till 1 500 kr</td></tr>
<tr><th scope="row">Spelutbud</th><td>Över 2 500 spel, inklusive live casino</td></tr>
<tr><th scope="row">Kontakt</th><td>Hjälpcenter, e-post och telefon</td></tr>
</tbody></table></div>
<p class="note">Kontrollerat mot ottocasino.se 6 december 2026. Kontrollera alltid licensen själv i {LICREG}.</p>

<h2>Licens och säkerhet</h2>
<p>Otto drivs av Gullviva Services Limited, ett bolag registrerat på Malta, under svensk licens från Spelinspektionen. Licensen gäller till 15 september 2030. Det betyder att Otto är anslutet till Spelpaus, måste låta dig sätta insättningsgränser och att dina vinster är skattefria.</p>

<h2>Välkomsterbjudandet</h2>
<p>Nya spelare väljer ett av två erbjudanden:</p>
<ul class="plain">
<li><strong>10 free spins utan insättning</strong> på spelautomaten Otto Fast &amp; Fortunate Dream Drop. Varje snurr är värd 2 kr och vinsterna har 1x omsättningskrav. Bara slots räknas mot omsättningen, och vissa slots är undantagna.</li>
<li><strong>100 % insättningsbonus upp till 1 500 kr.</strong> Minsta insättning är 200 kr och omsättningskravet är 35x. Du har 60 dagar på dig, och bara slots räknas. En lång rad spel är undantagna.</li>
</ul>
<p>Medan en bonus är aktiv får du satsa högst 25 kr per spelomgång. Erbjudandet gäller bara om du inte har varit kund hos Otto tidigare, och det är ett erbjudande per hushåll, IP-adress och betalmetod.</p>
<p><strong>Vår bedömning:</strong> Free spins-alternativet är lågt i värde, 20 kr i insatser, men har mycket lågt omsättningskrav och kräver ingen insättning. Insättningsbonusen är större, men med 35x krav måste en bonus på 1 500 kr spelas om för 52 500 kr, och med 96 % återbetalning är den förväntade förlusten på den omsättningen ungefär 2 100 kr. Vill du kunna ta ut pengar fritt är det bättre att avstå insättningsbonusen. Läs mer i vår guide om <a href="/free-spins/">free spins</a>.</p>

<h2>Insättning och uttag</h2>
<p>Otto är byggt för BankID: du identifierar dig, sätter in och spelar utan att skapa ett konto i förväg. Insättningar och uttag görs med Swish eller Trustly. Otto uppger att uttag når ditt bankkonto inom några minuter, men casinot anger ingen garanterad tid. Vid första uttaget eller vid större belopp kan du behöva visa var pengarna kommer ifrån, vilket kan försena uttaget.</p>
<p>Vi har inte hittat uppgifter om lägsta uttag eller eventuella uttagsavgifter på Ottos webbplats. Läs villkoren i kassan innan du sätter in.</p>

<h2>Spelutbud</h2>
<p>Otto har över 2 500 spel från bland andra Play'n GO, NetEnt, Hacksaw Gaming, ELK Studios, Relax Gaming, Pragmatic Play, Nolimit City, Quickspin, Yggdrasil och Red Tiger. Live casino kommer från Evolution. Utbudet innehåller fler än 180 Megaways-spel, progressiva jackpottar som Mega Moolah och spel med Relax Gamings Dream Drop-jackpottar.</p>

<h2>Kundtjänst</h2>
<p>Otto har ett hjälpcenter och nås via e-post och telefon. Öppettider anges inte på startsidan.</p>

<h2>Fördelar och nackdelar</h2>
<ul class="plain">
<li><strong>+</strong> Svensk licens till 2030</li>
<li><strong>+</strong> Kom igång med BankID utan registreringsformulär</li>
<li><strong>+</strong> Swish och Trustly för både insättning och uttag</li>
<li><strong>+</strong> Free spins utan insättning med bara 1x omsättningskrav</li>
<li><strong>−</strong> Insättningsbonusen har 35x omsättningskrav och många undantagna spel</li>
<li><strong>−</strong> Ingen uppgift om lägsta uttag, avgifter eller kundtjänstens öppettider på startsidan</li>
</ul>

<h2>Sammanfattning</h2>
<p>Otto Casino passar dig som vill komma igång snabbt med BankID och ta ut pengar via Swish eller Trustly. Free spins-erbjudandet är litet men har schyssta villkor. Insättningsbonusen kräver mycket spel innan du kan ta ut något, så fundera på om du vill ha den. Otto finns på plats 23 på vår <a href="/#topplista">topplista</a> över de mest sökta casinona i Sverige.</p>
'''

OTTO_FAQ = [
    ("Har Otto Casino svensk licens?",
     "Ja. Otto Casino drivs av Gullviva Services Limited med svensk licens från Spelinspektionen, giltig till 15 september 2030."),
    ("Hur snabba är uttagen hos Otto Casino?",
     "Otto uppger att uttag når ditt bankkonto inom några minuter. Du tar ut med Swish eller Trustly. Det första uttaget kan ta längre tid om casinot behöver kontrollera dina uppgifter."),
    ("Vilken välkomstbonus har Otto Casino?",
     "Nya spelare väljer mellan 10 free spins utan insättning à 2 kr med 1x omsättningskrav, och en insättningsbonus på 100 procent upp till 1 500 kr med 35x omsättningskrav och minsta insättning 200 kr. Kontrollera aktuella villkor hos Otto."),
    ("Behöver jag registrera mig hos Otto Casino?",
     "Nej, inte med ett formulär. Du identifierar dig med BankID och kan sedan sätta in och spela. Ett spelkonto kopplat till ditt personnummer skapas ändå automatiskt."),
]

SPEEDY_BODY = f'''
<p>Speedy Casino är ett casino med svensk licens som ingår i Paf-koncernen. Du skapar konto med mobilt BankID och sätter in med bland annat Swish och Trustly. Här går vi igenom licens, välkomstbonus, betalningar och spelutbud, med uppgifter hämtade från Speedys egna sidor.</p>

<div class="tablewrap"><table class="facts">
<tbody>
<tr><th scope="row">Licenshavare</th><td>Speedy Originals Ltd (Malta), del av Paf-koncernen</td></tr>
<tr><th scope="row">Svensk licens</th><td>Ja, nr 25Si2605, giltig 26 april 2026 – 25 april 2031</td></tr>
<tr><th scope="row">Inloggning</th><td>Mobilt BankID</td></tr>
<tr><th scope="row">Betalmetoder</th><td>Swish och Trustly, samt Zimpler och Apple Pay för insättning</td></tr>
<tr><th scope="row">Uttagstid enligt casinot</th><td>Ingen exakt tid anges</td></tr>
<tr><th scope="row">Välkomsterbjudande</th><td>100 % upp till 1 000 kr på första insättningen</td></tr>
<tr><th scope="row">Spelutbud</th><td>Drygt 7 000 slots, cirka 355 livespel och 84 bordsspel</td></tr>
<tr><th scope="row">Kundtjänst</th><td>Livechatt och e-post, alla dagar 08–24</td></tr>
</tbody></table></div>
<p class="note">Kontrollerat mot speedycasino.com 6 december 2026. Kontrollera alltid licensen själv i {LICREG}.</p>

<h2>Licens och säkerhet</h2>
<p>Speedy Casino drivs av Speedy Originals Ltd, ett maltesiskt bolag i Paf-koncernen. Den svenska licensen förnyades i april 2026 och gäller till 25 april 2031. Licensen omfattar både casino och betting. Speedy är anslutet till Spelpaus, och vinster är skattefria för dig som spelare.</p>

<h2>Välkomstbonusen</h2>
<p>Nya spelare får 100 % insättningsbonus upp till 1 000 kr på första insättningen. Enligt de bonusvillkor vi har sett är minsta insättning 100 kr och omsättningskravet 30 gånger bonusbeloppet. Free spins ingår inte i erbjudandet. Bonusvinster kan inte tas ut förrän omsättningskravet är uppfyllt.</p>
<p><strong>Vår bedömning:</strong> En full bonus på 1 000 kr ska spelas om för 30 000 kr. Med 96 % återbetalning är den förväntade förlusten på den omsättningen ungefär 1 200 kr, alltså mer än själva bonusen. Bonusen ger mer speltid, men den som vill kunna ta ut pengar fritt bör avstå. Läs villkoren i kassan innan du sätter in, eftersom de kan ändras.</p>

<h2>Insättning och uttag</h2>
<p>Du sätter in med Swish, Trustly, Zimpler eller Apple Pay och tar ut till den betalmetod eller det bankkonto du har registrerat. Speedy lovar snabba utbetalningar men anger ingen exakt tid i sina villkor. Där står också att uttag kan dröja om casinot behöver kontrollera dina uppgifter, till exempel att betalmetoden är din eller var pengarna kommer ifrån.</p>
<p>Enligt villkoren kan transaktionsavgifter dras från spelkontot. Lägsta uttagsbelopp anges inte på de sidor vi har läst. Kontrollera detta i kassan.</p>

<h2>Spelutbud</h2>
<p>Speedy har ett av de större utbuden bland svenska casinon: drygt 7 000 slots, cirka 355 livespel och 84 bordsspel när vi kontrollerade. Spelen kommer från bland andra NetEnt, Play'n GO, Quickspin, ELK Studios, Pragmatic Play, Relax Gaming, Hacksaw Gaming, Yggdrasil, Red Tiger, Playtech och Evolution.</p>

<h2>Kundtjänst</h2>
<p>Kundtjänsten har öppet alla dagar 08.00–00.00 via livechatt och e-post. Det finns också ett hjälpcenter på svenska med svar om bland annat uttag och omsättningskrav.</p>

<h2>Fördelar och nackdelar</h2>
<ul class="plain">
<li><strong>+</strong> Svensk licens förnyad till 2031, del av Paf-koncernen</li>
<li><strong>+</strong> Mycket stort spelutbud</li>
<li><strong>+</strong> Swish och Trustly, kom igång med mobilt BankID</li>
<li><strong>+</strong> Kundtjänst alla dagar till midnatt</li>
<li><strong>−</strong> Bonusen har 30x omsättningskrav</li>
<li><strong>−</strong> Ingen exakt uttagstid eller lägsta uttagsbelopp på de sidor vi har läst</li>
</ul>

<h2>Sammanfattning</h2>
<p>Speedy Casino passar dig som vill ha ett stort spelutbud hos ett etablerat bolag och betala med Swish eller Trustly. Välkomstbonusen är enkel men har ett omsättningskrav som gör den svår att få ut pengar från. Speedy ligger på plats 17 på vår <a href="/#topplista">topplista</a> över de mest sökta casinona i Sverige.</p>
'''

SPEEDY_FAQ = [
    ("Har Speedy Casino svensk licens?",
     "Ja. Speedy Casino drivs av Speedy Originals Ltd med svensk licens från Spelinspektionen, giltig från 26 april 2026 till 25 april 2031."),
    ("Vem äger Speedy Casino?",
     "Speedy Casino drivs av Speedy Originals Ltd, som ingår i den åländska Paf-koncernen."),
    ("Vilken välkomstbonus har Speedy Casino?",
     "Nya spelare får 100 procent upp till 1 000 kr på första insättningen. Enligt bonusvillkoren är minsta insättning 100 kr och omsättningskravet 30 gånger bonusen. Kontrollera aktuella villkor hos Speedy."),
    ("Hur tar jag ut pengar från Speedy Casino?",
     "Du tar ut till den betalmetod eller det bankkonto du har registrerat, till exempel via Swish eller Trustly. Speedy anger ingen exakt uttagstid, och första uttaget kan dröja om casinot behöver kontrollera dina uppgifter."),
    ("När har Speedy Casinos kundtjänst öppet?",
     "Kundtjänsten har öppet alla dagar mellan 08.00 och 00.00 via livechatt och e-post."),
]


def otto():
    return page(
        "/recensioner/otto-casino/",
        "Otto Casino recension 2026 – bonus, uttag och licens | GoToCasino.se",
        "Otto Casino recension: svensk licens till 2030, BankID utan registrering, uttag med Swish och Trustly och val mellan 10 free spins utan insättning eller 100 % bonus.",
        "Otto Casino recension 2026",
        "Otto Casino recension",
        "Uppdaterad 6 december 2026 · Uppgifter kontrollerade mot casinots egna sidor",
        OTTO_BODY, OTTO_FAQ,
        crumbs=[("Start", "/"), ("Recensioner", "/#recensioner"), ("Otto Casino", "/recensioner/otto-casino/")])


def speedy():
    return page(
        "/recensioner/speedy-casino/",
        "Speedy Casino recension 2026 – bonus, uttag och licens | GoToCasino.se",
        "Speedy Casino recension: svensk licens till 2031, del av Paf, över 7 000 slots, Swish och Trustly och 100 % bonus upp till 1 000 kr.",
        "Speedy Casino recension 2026",
        "Speedy Casino recension",
        "Uppdaterad 6 december 2026 · Uppgifter kontrollerade mot casinots egna sidor",
        SPEEDY_BODY, SPEEDY_FAQ,
        crumbs=[("Start", "/"), ("Recensioner", "/#recensioner"), ("Speedy Casino", "/recensioner/speedy-casino/")])

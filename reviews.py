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


# --- Recensioner 15 dec 2026 (uppgifter från casinonas egna sidor och hjälpcenter) ---

def _review(slug, name, title_tail, desc, body, faq):
    path = f"/recensioner/{slug}/"
    return page(
        path,
        f"{name} recension 2026 – {title_tail} | GoToCasino.se",
        desc,
        f"{name} recension 2026",
        f"{name} recension",
        "Uppdaterad 15 december 2026 · Uppgifter hämtade från casinots egna sidor och hjälpcenter",
        body, faq,
        crumbs=[("Start", "/"), ("Recensioner", "/#utforska"), (name, path)])


SNURR_BODY = f'''
<p>Snurr Casino är ett nyare casino med svensk licens som har valt bort välkomstbonusen helt. Du loggar in med BankID, sätter in med Swish eller Zimpler och kan ta ut med Swish direkt. Här går vi igenom licens, betalningar, Snurr Jackpot och spelutbud.</p>

<div class="tablewrap"><table class="facts">
<tbody>
<tr><th scope="row">Licenshavare</th><td>Speedy Ltd (C 90526)</td></tr>
<tr><th scope="row">Svensk licens</th><td>Ja, nr 24Si2150, giltig 1 mars 2025 – 28 februari 2030</td></tr>
<tr><th scope="row">Inloggning</th><td>BankID, kontot skapas direkt</td></tr>
<tr><th scope="row">Välkomsterbjudande</th><td>Inget. Inga bonusar och därmed inga omsättningskrav</td></tr>
<tr><th scope="row">Betalmetoder</th><td>Swish och Zimpler</td></tr>
<tr><th scope="row">Minsta insättning / uttag</th><td>200 kr / 200 kr</td></tr>
<tr><th scope="row">Uttagstid enligt casinot</th><td>Swish: direkt. Zimpler: direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars 1 bankdag</td></tr>
<tr><th scope="row">Kundtjänst</th><td>Alla dagar 08–24, chatt, e-post och telefon</td></tr>
</tbody></table></div>
<p class="note">Hämtat från snurrcasino.se och Snurrs hjälpcenter 15 december 2026. Kontrollera alltid licensen själv i {LICREG}.</p>

<h2>Licens och säkerhet</h2>
<p>Snurr Casino drivs av Speedy Ltd under svensk licens från Spelinspektionen, nr 24Si2150, som gäller till 28 februari 2030. Det betyder att Snurr är anslutet till Spelpaus, att du måste sätta insättningsgränser och att vinster är skattefria för dig som spelare. Du kan också göra ett självtest och sätta gränser under din profil.</p>

<h2>Ingen välkomstbonus</h2>
<p>Snurr skriver i sitt hjälpcenter att de har valt att inte ha något välkomsterbjudande, men att det kan ändras. För dig betyder det att det du sätter in är riktiga pengar som du kan ta ut när du vill, utan omsättningskrav. Läs mer om varför det kan vara ett bra val i vår guide om <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a>.</p>

<h2>Snurr Jackpot</h2>
<p>Snurrs egen jackpott har fyra nivåer: Rapid från 100 kr, Minor från 1 000 kr, Major från 100 000 kr och Mega från 10 miljoner kr. Enligt casinot läggs 0,5 kr extra till din insats för varje spelomgång som deltar i jackpotten. Det låter lite, men på en insats på 2 kr blir det 25 procent dyrare att spela. Läs jackpottvillkoren innan du spelar.</p>

<h2>Insättning och uttag</h2>
<p>Du sätter in och tar ut med Swish eller Zimpler. Minsta insättning och minsta uttag är 200 kr enligt hjälpcentret. Uttag med Swish görs direkt. Med Zimpler går pengarna direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, medan andra banker tar en bankdag. Större uttag kan dröja på grund av säkerhetskontroller, och casinot kan be om underlag om var pengarna kommer ifrån. Enligt villkoren kan transaktionsavgifter dras från spelkontot.</p>

<h2>Spelutbud</h2>
<p>Snurr anger inget totalt antal spel. På sajten finns slots från bland andra Hacksaw Gaming, Play'n GO, Pragmatic Play, NetEnt, Quickspin, Relax Gaming, ELK, Yggdrasil och Octoplay, och live casino från Evolution.</p>

<h2>Fördelar och nackdelar</h2>
<ul class="plain">
<li><strong>+</strong> Svensk licens till 2030</li>
<li><strong>+</strong> Inga bonusar och inga omsättningskrav</li>
<li><strong>+</strong> Uttag med Swish direkt</li>
<li><strong>+</strong> Kundtjänst alla dagar 08–24</li>
<li><strong>−</strong> Minsta insättning är 200 kr, högre än hos många andra</li>
<li><strong>−</strong> Jackpotten gör varje snurr dyrare om du deltar</li>
<li><strong>−</strong> Bara två betalmetoder</li>
</ul>

<h2>Sammanfattning</h2>
<p>Snurr Casino passar dig som vill spela utan bonusvillkor och ta ut pengar snabbt med Swish. Tänk på att minsta insättning är 200 kr och att jackpotten kostar extra per spelomgång. Jämför med andra casinon på vår <a href="/">topplista</a>.</p>
'''

SNURR_FAQ = [
    ("Har Snurr Casino svensk licens?",
     "Ja. Snurr Casino drivs av Speedy Ltd med svensk licens nr 24Si2150 från Spelinspektionen, giltig till 28 februari 2030."),
    ("Har Snurr Casino någon välkomstbonus?",
     "Nej. Snurr har valt att inte ha något välkomsterbjudande, så det finns inga omsättningskrav på dina pengar."),
    ("Hur snabba är uttagen hos Snurr Casino?",
     "Uttag med Swish görs direkt enligt casinot. Med Zimpler går uttaget direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna och tar en bankdag till andra banker. Minsta uttag är 200 kr."),
    ("Vad kostar Snurr Jackpot?",
     "Enligt casinot läggs 0,5 kr till insatsen för varje spelomgång som deltar i jackpotten. Läs jackpottvillkoren hos Snurr innan du spelar."),
]

SVAJPA_BODY = f'''
<p>Svajpa är ett casino med svensk licens från Paf som saknar välkomstbonus. Du kan sätta in med Swish, Trustly, Apple Pay eller kort och ta ut med Swish direkt. Här går vi igenom licens, betalningar, Svajpa Jackpot och spelutbud.</p>

<div class="tablewrap"><table class="facts">
<tbody>
<tr><th scope="row">Licenshavare</th><td>PAF MT Limited (C 109609), del av Paf</td></tr>
<tr><th scope="row">Svensk licens</th><td>Ja, nr 24Si2074, giltig 3 februari 2025 – 2 februari 2030</td></tr>
<tr><th scope="row">Inloggning</th><td>BankID</td></tr>
<tr><th scope="row">Välkomsterbjudande</th><td>Inget. Inga bonusar och därmed inga omsättningskrav</td></tr>
<tr><th scope="row">Insättning</th><td>Swish, Trustly, Apple Pay (debetkort) och kort</td></tr>
<tr><th scope="row">Uttag</th><td>Swish och Trustly</td></tr>
<tr><th scope="row">Minsta insättning / uttag</th><td>100 kr / 200 kr</td></tr>
<tr><th scope="row">Uttagstid enligt casinot</th><td>Swish: direkt. Trustly: direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars 1 bankdag</td></tr>
<tr><th scope="row">Kundtjänst</th><td>Alla dagar 08–24, e-post och telefon</td></tr>
</tbody></table></div>
<p class="note">Hämtat från svajpa.se och Svajpas hjälpcenter 15 december 2026. Kontrollera alltid licensen själv i {LICREG}.</p>

<h2>Licens och säkerhet</h2>
<p>Svajpa ägs och drivs av Paf genom PAF MT Limited, under svensk licens nr 24Si2074 som gäller till 2 februari 2030. Samma licens används av bland andra 1X2 och Casino Epic. Svajpa är anslutet till Spelpaus, och under Inställningar kan du sätta insättningsgränser per dag, vecka eller månad, ta paus och göra ett självtest.</p>

<h2>Ingen välkomstbonus</h2>
<p>Svajpa visar ingen välkomstbonus och har en egen fråga i hjälpcentret om varför de saknar välkomsterbjudande. Det du sätter in kan du alltså ta ut utan omsättningskrav. Läs mer i vår guide om <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a>.</p>

<h2>Svajpa Jackpot</h2>
<p>Svajpa har en egen jackpott med fyra nivåer: Rapid från 100 kr, Minor från 1 000 kr, Major från 100 000 kr och Mega från 10 miljoner kr. Du måste själv välja att gå med, och enligt casinot kostar det 0,5 kr extra per spelomgång. Läs jackpottvillkoren innan du går med.</p>

<h2>Insättning och uttag</h2>
<p>Du sätter in med Swish, Trustly, Apple Pay (bara debetkort) eller kort. Minsta insättning är 100 kr. Uttag görs med Swish eller Trustly, och minsta uttag är 200 kr. Med Swish betalas uttaget ut direkt. Med Trustly går det direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, medan andra banker tar en bankdag. Större uttag kan dröja på grund av säkerhetskontroller. Enligt villkoren kan transaktionsavgifter dras från spelkontot.</p>

<h2>Spelutbud</h2>
<p>Svajpa har tusentals slots från bland andra NetEnt, Play'n GO, Hacksaw Gaming, Pragmatic Play, Quickspin, Red Tiger, Big Time Gaming, Relax Gaming, ELK och Yggdrasil. Live casino med roulette, blackjack, baccarat och poker kommer från Evolution. Sajten fungerar i webbläsaren, så du behöver ingen app.</p>

<h2>Fördelar och nackdelar</h2>
<ul class="plain">
<li><strong>+</strong> Svensk licens till 2030, drivs av Paf</li>
<li><strong>+</strong> Inga bonusar och inga omsättningskrav</li>
<li><strong>+</strong> Fyra sätt att sätta in, uttag med Swish direkt</li>
<li><strong>+</strong> Kundtjänst alla dagar 08–24</li>
<li><strong>−</strong> Minsta uttag är 200 kr</li>
<li><strong>−</strong> Jackpotten kostar 0,5 kr extra per spelomgång om du går med</li>
</ul>

<h2>Sammanfattning</h2>
<p>Svajpa passar dig som vill spela hos ett etablerat bolag utan bonusvillkor och kunna ta ut med Swish direkt. Vill du ha en välkomstbonus behöver du välja ett annat casino. Jämför på vår <a href="/">topplista</a>.</p>
'''

SVAJPA_FAQ = [
    ("Har Svajpa svensk licens?",
     "Ja. Svajpa drivs av PAF MT Limited med svensk licens nr 24Si2074 från Spelinspektionen, giltig till 2 februari 2030."),
    ("Vem äger Svajpa?",
     "Svajpa ägs och drivs av Paf genom bolaget PAF MT Limited."),
    ("Har Svajpa någon välkomstbonus?",
     "Nej. Svajpa har ingen välkomstbonus, så det finns inga omsättningskrav på dina pengar."),
    ("Hur snabba är uttagen hos Svajpa?",
     "Uttag med Swish görs direkt enligt casinot. Med Trustly går uttaget direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna och tar en bankdag till andra banker. Minsta uttag är 200 kr."),
]

X12_BODY = f'''
<p>1X2 är en svensk spelsajt från Paf med både betting och casino. Nya casinospelare får 100 % upp till 500 kr på första insättningen. Här går vi igenom licens, bonusvillkor, betalningar och uttag.</p>

<div class="tablewrap"><table class="facts">
<tbody>
<tr><th scope="row">Licenshavare</th><td>PAF MT Limited (C 109609), del av Paf</td></tr>
<tr><th scope="row">Svensk licens</th><td>Ja, nr 24Si2074, giltig 3 februari 2025 – 2 februari 2030</td></tr>
<tr><th scope="row">Spel</th><td>Casino, live casino och betting</td></tr>
<tr><th scope="row">Välkomsterbjudande casino</th><td>100 % upp till 500 kr, 30x omsättningskrav på bonusen</td></tr>
<tr><th scope="row">Betalmetoder</th><td>Swish och Trustly. Zimpler och Apple Pay visas också på sajten</td></tr>
<tr><th scope="row">Minsta insättning / uttag</th><td>100 kr / 200 kr</td></tr>
<tr><th scope="row">Uttagstid enligt casinot</th><td>Swish: direkt. Bankuttag: direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars 1 bankdag</td></tr>
<tr><th scope="row">Kundtjänst</th><td>Alla dagar 08–24, e-post och telefon</td></tr>
</tbody></table></div>
<p class="note">Hämtat från 1x2.se, bonussidan och 1X2:s hjälpcenter i december 2026. Kontrollera alltid licensen själv i {LICREG}.</p>

<h2>Licens och säkerhet</h2>
<p>1X2 drivs av PAF MT Limited, ett maltesiskt bolag i Paf-koncernen, under svensk licens nr 24Si2074 som gäller till 2 februari 2030. Licensen gäller både casino och betting. 1X2 är anslutet till Spelpaus, och vinster är skattefria för dig som spelare.</p>

<h2>Välkomstbonusen på casino</h2>
<p>Nya spelare får 100 % på första insättningen, upp till 500 kr i bonuspengar. Villkoren på 1X2:s bonussida:</p>
<ul class="plain">
<li>Minsta insättning är 100 kr.</li>
<li>Omsättningskravet är 30 gånger bonusbeloppet, och du har 60 dagar på dig.</li>
<li>Slots räknas till 100 %, live casino och bordsspel till 20 %, övriga spel inte alls.</li>
<li>Högsta insats är 50 kr per spelomgång medan bonusen är aktiv.</li>
<li>Bonusen gäller en gång per personnummer. Gör du ett uttag nollställs bonussaldot.</li>
</ul>
<p><strong>Vår bedömning:</strong> En full bonus på 500 kr ska spelas om för 15 000 kr. Med 96 % återbetalning är den förväntade förlusten på den omsättningen ungefär 600 kr, alltså mer än bonusen. Spelar du mest live casino räknas bara en femtedel av insatserna. Vill du kunna ta ut fritt är det bättre att avstå bonusen. Obs: sajtens sökbeskrivning nämner 1 000 kr, men bonusvillkoren säger 500 kr. Vi utgår från villkoren.</p>

<h2>Insättning och uttag</h2>
<p>Du sätter in med Swish eller Trustly, och sajten visar även Zimpler och Apple Pay. Minsta insättning är 100 kr och minsta uttag 200 kr. Uttag med Swish görs direkt. Bankuttag går direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, medan andra banker tar en bankdag. Större uttag kan dröja på grund av säkerhetskontroller. Enligt villkoren kan transaktionsavgifter dras från spelkontot.</p>

<h2>Spelutbud</h2>
<p>1X2 har tusentals videoslots, live casino och ett sportsbook. Sajten anger inget exakt antal spel eller leverantörer på startsidan.</p>

<h2>Fördelar och nackdelar</h2>
<ul class="plain">
<li><strong>+</strong> Svensk licens till 2030, drivs av Paf</li>
<li><strong>+</strong> Casino och betting på samma konto</li>
<li><strong>+</strong> Uttag med Swish direkt</li>
<li><strong>+</strong> Tydliga bonusvillkor med 50 kr maxinsats</li>
<li><strong>−</strong> 30x omsättningskrav på bonusen</li>
<li><strong>−</strong> Live casino räknas bara till 20 % mot omsättningen</li>
</ul>

<h2>Sammanfattning</h2>
<p>1X2 passar dig som vill ha casino och betting hos samma bolag och ta ut med Swish. Välkomstbonusen är liten och har ett omsättningskrav som gör den svår att få ut pengar från. Jämför med andra casinon på vår <a href="/">topplista</a>.</p>
'''

X12_FAQ = [
    ("Har 1X2 svensk licens?",
     "Ja. 1X2 drivs av PAF MT Limited med svensk licens nr 24Si2074 från Spelinspektionen, giltig till 2 februari 2030."),
    ("Vilken casinobonus har 1X2?",
     "Nya spelare får 100 procent upp till 500 kr på första insättningen. Minsta insättning är 100 kr, omsättningskravet 30 gånger bonusen inom 60 dagar och högsta insats 50 kr. Kontrollera aktuella villkor hos 1X2."),
    ("Hur snabba är uttagen hos 1X2?",
     "Uttag med Swish görs direkt enligt 1X2. Bankuttag går direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna och tar en bankdag till andra banker."),
    ("Vem äger 1X2?",
     "1X2 drivs av PAF MT Limited, som ingår i Paf-koncernen."),
]

MRVEGAS_BODY = f'''
<p>Mr Vegas är ett casino med svensk licens som drivs av samma koncern som Videoslots. Nya spelare får 100 % upp till 2 000 kr och 11 free spins, men bonusen betalas ut i tio delar i takt med att du spelar. Här går vi igenom licens, bonusvillkor, betalningar och uttag.</p>

<div class="tablewrap"><table class="facts">
<tbody>
<tr><th scope="row">Licenshavare</th><td>Mr Vegas Ltd (C93203, Malta)</td></tr>
<tr><th scope="row">Svensk licens</th><td>Ja, nr 25Si1561, giltig 1 februari 2026 – 31 januari 2031</td></tr>
<tr><th scope="row">Välkomsterbjudande</th><td>100 % upp till 2 000 kr + 11 free spins, 35x omsättningskrav</td></tr>
<tr><th scope="row">Minsta insättning / uttag</th><td>100 kr / 200 kr</td></tr>
<tr><th scope="row">Uttagstid enligt villkoren</th><td>Behandlas inom 48 timmar, utan garanti</td></tr>
<tr><th scope="row">Spelutbud</th><td>Över 4 500 spel enligt casinot</td></tr>
<tr><th scope="row">Kundtjänst</th><td>Livechatt dygnet runt, telefon 08-122 57 522</td></tr>
</tbody></table></div>
<p class="note">Hämtat från mrvegas.com/sv och Mr Vegas svenska regler och villkor i december 2026. Kontrollera alltid licensen själv i {LICREG}.</p>

<h2>Licens och säkerhet</h2>
<p>Mr Vegas drivs i Sverige av Mr Vegas Ltd, ett maltesiskt bolag, under svensk licens nr 25Si1561 som gäller till 31 januari 2031. Det betyder att Mr Vegas är anslutet till Spelpaus och att vinster är skattefria för dig som spelare. Du sätter en månatlig insättningsgräns när du registrerar dig. En höjning börjar gälla efter sju dagar, en sänkning direkt.</p>

<h2>Välkomstbonusen</h2>
<p>Enligt Mr Vegas svenska villkor fungerar bonusen så här:</p>
<ul class="plain">
<li>Du får 100 % på första insättningen, högst 2 000 kr. Minsta insättning är 100 kr.</li>
<li>Bonusen betalas ut i tio delar om 10 % av insättningen. Varje del släpps när du har omsatt en viss summa, och hela bonusen kräver omsättning på 35 gånger insättningen.</li>
<li>Bonusen ska aktiveras inom 30 dagar och användas inom 60 dagar.</li>
<li>Högsta insats med bonus är 10 kr eller hälften av bonusbeloppet, det som är lägst.</li>
<li>Roulette, blackjack och videopoker räknas bara till 10 %.</li>
<li>11 free spins får du om du sätter in minst 100 kr inom 24 timmar efter registreringen. De ska användas inom 24 timmar.</li>
</ul>
<p><strong>Vår bedömning:</strong> Eftersom bonusen släpps i delar riskerar du inte att förlora hela bonusen på en gång, men för att få ut alla 2 000 kr behöver du omsätta 70 000 kr. Med 96 % återbetalning är den förväntade förlusten på den omsättningen ungefär 2 800 kr, mer än bonusen. Se bonusen som extra speltid, inte som gratis pengar. Startsidan har på ett ställe angett ett annat maxbelopp, så kontrollera villkoren i kassan innan du sätter in.</p>

<h2>Insättning och uttag</h2>
<p>Minsta insättning är 100 kr och minsta uttag 200 kr. Kreditkort accepteras inte. Enligt villkoren behandlas uttag inom 48 timmar, men det är ingen garanti, och vid större belopp kan casinot göra extra kontroller. Vissa insättningsmetoder, till exempel Zimpler, tar en avgift som visas innan du betalar. Sätter du in pengar som du sedan tar ut utan att ha spelat kan en avgift på upp till 3,95 % dras. Vanliga banköverföringar vid uttag är gratis enligt villkoren.</p>

<h2>Spelutbud och kundtjänst</h2>
<p>Mr Vegas uppger att de har över 4 500 spel, med slots, bordsspel och live casino. Kundtjänsten svarar i livechatt dygnet runt och har telefon.</p>

<h2>Fördelar och nackdelar</h2>
<ul class="plain">
<li><strong>+</strong> Svensk licens till 2031</li>
<li><strong>+</strong> Stort spelutbud</li>
<li><strong>+</strong> Livechatt dygnet runt</li>
<li><strong>+</strong> Bonusen släpps i delar, så du får del av den även om du inte omsätter allt</li>
<li><strong>−</strong> 35x omsättning på insättningen och maxinsats 10 kr med bonus</li>
<li><strong>−</strong> Uttag kan ta upp till 48 timmar</li>
<li><strong>−</strong> Avgifter på vissa insättningsmetoder och på pengar som inte har spelats</li>
</ul>

<h2>Sammanfattning</h2>
<p>Mr Vegas passar dig som vill ha ett stort spelutbud och kundtjänst dygnet runt. Bonusen är generös på papperet men kräver mycket spel, och uttagen är långsammare än hos casinon som betalar ut direkt med Swish. Mr Vegas ligger på plats 12 på vår <a href="/">topplista</a> över de mest sökta casinona i Sverige.</p>
'''

MRVEGAS_FAQ = [
    ("Har Mr Vegas svensk licens?",
     "Ja. Mr Vegas drivs av Mr Vegas Ltd med svensk licens nr 25Si1561 från Spelinspektionen, giltig till 31 januari 2031."),
    ("Vilken välkomstbonus har Mr Vegas?",
     "100 procent upp till 2 000 kr på första insättningen och 11 free spins. Bonusen betalas ut i tio delar och kräver totalt 35 gånger insättningen i omsättning. Högsta insats med bonus är 10 kr. Kontrollera aktuella villkor hos Mr Vegas."),
    ("Hur lång tid tar uttag från Mr Vegas?",
     "Enligt Mr Vegas villkor behandlas uttag inom 48 timmar, men utan garanti. Minsta uttag är 200 kr."),
    ("Vem äger Mr Vegas?",
     "Mr Vegas drivs av Mr Vegas Ltd på Malta och ingår i samma koncern som Videoslots."),
]


def snurr():
    return _review("snurr-casino", "Snurr Casino", "utan bonus, uttag och licens",
                   "Snurr Casino recension: svensk licens till 2030, ingen välkomstbonus och inga omsättningskrav, uttag med Swish direkt och egen jackpott.",
                   SNURR_BODY, SNURR_FAQ)


def svajpa():
    return _review("svajpa", "Svajpa", "utan bonus, uttag och licens",
                   "Svajpa recension: casino från Paf med svensk licens till 2030, ingen välkomstbonus, Swish, Trustly och Apple Pay och uttag med Swish direkt.",
                   SVAJPA_BODY, SVAJPA_FAQ)


def x12():
    return _review("1x2", "1X2", "casinobonus, uttag och licens",
                   "1X2 recension: Paf-ägd spelsajt med svensk licens till 2030, casinobonus 100 % upp till 500 kr med 30x omsättning och uttag med Swish direkt.",
                   X12_BODY, X12_FAQ)


def mrvegas():
    return _review("mr-vegas", "Mr Vegas", "bonus, uttag och licens",
                   "Mr Vegas recension: svensk licens till 2031, 100 % upp till 2 000 kr + 11 free spins med 35x omsättning, över 4 500 spel och uttag inom 48 timmar.",
                   MRVEGAS_BODY, MRVEGAS_FAQ)

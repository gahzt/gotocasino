# Recensioner, omgång 3 (15 dec 2026). Fakta från casinonas egna sidor, lästa via webbläsare i Sverige.
from reviews import _review, LICREG


def body(intro, facts, source, sections, pros, cons, summary):
    rows = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in facts)
    secs = "".join(f"<h2>{h}</h2>\n{t}\n" for h, t in sections)
    pc = "".join(f"<li><strong>+</strong> {p}</li>" for p in pros) + "".join(f"<li><strong>−</strong> {c}</li>" for c in cons)
    return (f"<p>{intro}</p>\n<div class=\"tablewrap\"><table class=\"facts\"><tbody>{rows}</tbody></table></div>\n"
            f"<p class=\"note\">{source} Kontrollera alltid licensen själv i {LICREG}.</p>\n{secs}"
            f"<h2>Fördelar och nackdelar</h2>\n<ul class=\"plain\">{pc}</ul>\n<h2>Sammanfattning</h2>\n<p>{summary}</p>")


def top(n):
    return f'ligger på plats {n} på vår <a href="/">topplista</a> över de mest sökta casinona i Sverige'


SPELPAUS = "är anslutet till Spelpaus, och vinster är skattefria för dig som spelare."

R = {}

R["unibet"] = ("Unibet", "bonus, licens och spel",
 "Unibet recension: ny svensk licens till 2030, välj mellan 50 free spins med 1x omsättning eller 100 % upp till 1 000 kr, Swish, Trustly och Apple Pay.",
 body("Unibet är ett av Sveriges största spelbolag, med casino, live casino, odds, bingo och poker. Sedan Unibet fick en egen svensk licens måste alla spelare skapa ett nytt konto, och nya spelare väljer en välkomstbonus vid registreringen.",
  [("Licenshavare", "Kaprifol Services Limited (C 109228, Malta)"), ("Svensk licens", "Ja, nr 25Si952, giltig t.o.m. 22 oktober 2030"),
   ("Välkomsterbjudande casino", "50 free spins à 2 kr (1x omsättning) eller 100 % upp till 1 000 kr (30x)"),
   ("Betalmetoder", "Swish, Trustly, Apple Pay och kort"), ("Spel", "Casino, live casino, odds, bingo och poker"),
   ("Kundtjänst", "Hjälpcenter, telefon och e-post")],
  "Hämtat från unibet.se och Unibets bonussida 15 december 2026.",
  [("Licens och säkerhet", f"<p>Unibet drivs av Kaprifol Services Limited på Malta under svensk licens nr 25Si952, som gäller till 22 oktober 2030. Licensen är ny, och därför erbjuds även tidigare kunder en ny välkomstbonus när de skapar konto. Unibet {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Du väljer en bonus vid registreringen. På casino finns två alternativ:</p><ul class=\"plain\"><li><strong>50 free spins på Pirots 5</strong> när du sätter in 100 kr. Varje snurr är värd 2 kr och omsättningskravet är 1x.</li><li><strong>100 % upp till 1 000 kr</strong> på första insättningen. Minsta insättning är 200 kr och omsättningskravet 30x.</li></ul><p>Det finns också bonusar för odds och poker, men du får bara en välkomstbonus.</p><p><strong>Vår bedömning:</strong> Free spins-alternativet har nästan inga villkor och är det bästa valet om du vill kunna ta ut fritt. En insättningsbonus på 1 000 kr med 30x krav ska spelas om för 30 000 kr, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 1 200 kr.</p>"),
   ("Insättning och uttag", "<p>Unibet tar emot Swish, Trustly, Apple Pay och kort. Unibet anger ingen uttagstid eller lägsta uttag på de sidor vi har läst, så kontrollera detta i kassan.</p>"),
   ("Spelutbud", "<p>Unibet har tusentals slots, live casino, bingo, poker och odds på hundratals sporter.</p>")],
  ["Ny svensk licens till 2030", "Free spins med bara 1x omsättningskrav", "Swish, Trustly och Apple Pay", "Casino, odds, poker och bingo på samma konto"],
  ["Insättningsbonusen har 30x omsättningskrav", "Ingen uttagstid angiven"],
  f"Unibet passar dig som vill ha allt på ett ställe hos ett stort, etablerat bolag. Välj free spins-bonusen om du vill slippa omsättningskrav. Unibet {top(3)}."),
 [("Har Unibet svensk licens?", "Ja. Unibet drivs av Kaprifol Services Limited med svensk licens nr 25Si952, giltig till 22 oktober 2030."),
  ("Vilken välkomstbonus har Unibet?", "På casino väljer du mellan 50 free spins à 2 kr med 1x omsättningskrav vid insättning av 100 kr, och 100 procent upp till 1 000 kr med 30x omsättningskrav och minsta insättning 200 kr. Kontrollera aktuella villkor hos Unibet."),
  ("Varför måste jag skapa nytt konto hos Unibet?", "Unibet har fått en ny svensk licens genom bolaget Kaprifol Services Limited, och därför måste alla spelare skapa ett nytt konto.")])

R["maria-casino"] = ("Maria Casino", "bonus, licens och spel",
 "Maria Casino recension: ny svensk licens till 2030, 10 free spins utan insättning eller 100 % upp till 1 500 kr, Swish, Trustly och Apple Pay.",
 body("Maria Casino är ett av de mest kända casinona i Sverige, med casino, live casino, bingo och poker. Med en ny svensk licens kan även tidigare spelare skapa ett nytt konto och få välkomstbonus.",
  [("Licenshavare", "Tussilago Limited (C 109233, Malta)"), ("Svensk licens", "Ja, nr 25Si969, giltig t.o.m. 23 november 2030"),
   ("Välkomsterbjudande", "10 free spins utan insättning (1x) eller 100 % upp till 1 500 kr (35x)"),
   ("Betalmetoder", "Swish, Trustly, Apple Pay och kort"), ("Spel", "Tusentals slots, live casino, bingo och poker"),
   ("Kundtjänst", "Hjälpcenter och livechatt")],
  "Hämtat från mariacasino.se och Marias bonussida 15 december 2026.",
  [("Licens och säkerhet", f"<p>Maria Casino drivs av Tussilago Limited på Malta under svensk licens nr 25Si969, som gäller till 23 november 2030. Maria {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Nya spelare väljer ett av två erbjudanden:</p><ul class=\"plain\"><li><strong>10 free spins på Starburst Galaxy</strong> à 2 kr, utan insättning och med 1x omsättningskrav.</li><li><strong>100 % upp till 1 500 kr</strong> när du sätter in minst 200 kr. Omsättningskravet är 35x, bara slots räknas och bonusen gäller i 60 dagar.</li></ul><p><strong>Vår bedömning:</strong> Free spins utan insättning är ett riskfritt sätt att testa. Insättningsbonusen kräver omsättning på 52 500 kr för en full bonus, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 2 100 kr, mer än bonusen.</p>"),
   ("Insättning och uttag", "<p>Maria tar emot Swish, Trustly, Apple Pay och kort. Casinot lovar snabba uttag men anger ingen tid på de sidor vi har läst.</p>")],
  ["Ny svensk licens till 2030", "Free spins utan insättning", "Swish, Trustly och Apple Pay", "Bingo och poker utöver casino"],
  ["Insättningsbonusen har 35x omsättningskrav och bara slots räknas", "Ingen uttagstid angiven"],
  f"Maria Casino passar dig som vill testa riskfritt med free spins utan insättning. Insättningsbonusen kräver mycket spel. Maria {top(8)}."),
 [("Har Maria Casino svensk licens?", "Ja. Maria Casino drivs av Tussilago Limited med svensk licens nr 25Si969, giltig till 23 november 2030."),
  ("Vilken välkomstbonus har Maria Casino?", "Välj mellan 10 free spins à 2 kr utan insättning med 1x omsättningskrav och 100 procent upp till 1 500 kr med 35x omsättningskrav och minsta insättning 200 kr. Kontrollera aktuella villkor hos Maria.")])

R["lucky-casino"] = ("Lucky Casino", "utan bonus, uttag och licens",
 "Lucky Casino recension: svensk licens, ingen välkomstbonus, över 4 000 spel, BankID, Swish och Trustly och kundtjänst dygnet runt.",
 body("Lucky Casino satsar på enkelhet: logga in med BankID, sätt in med Swish eller Trustly och spela utan bonusvillkor. Här går vi igenom licens, betalningar och spelutbud.",
  [("Licenshavare", "Glitnor Services Limited (C 85912)"), ("Svensk licens", "Ja, giltig t.o.m. april 2027"),
   ("Välkomsterbjudande", "Ingen välkomstbonus"), ("Betalmetoder", "Swish och Trustly, inloggning med BankID"),
   ("Minsta insättning", "100 kr"), ("Spelutbud", "Över 4 000 spel, live casino och odds"),
   ("Kundtjänst", "Chatt och e-post dygnet runt")],
  "Hämtat från luckycasino.com/sv 15 december 2026.",
  [("Licens och säkerhet", f"<p>Lucky Casino drivs av Glitnor Services Limited under svensk licens från Spelinspektionen. Enligt casinot gäller licensen till april 2027, alltså relativt snart. Lucky {SPELPAUS}</p>"),
   ("Ingen välkomstbonus", "<p>Lucky skriver att det inte finns några knepiga bonusar och inga dolda avgifter. Det du sätter in kan du ta ut när du vill, utan omsättningskrav. Läs mer i vår guide om <a href=\"/casino-utan-omsattningskrav/\">casino utan omsättningskrav</a>.</p>"),
   ("Insättning och uttag", "<p>Du loggar in med BankID och sätter in med Swish eller Trustly. Minsta insättning är 100 kr. Lucky skriver att du kan begära uttag direkt när du har vunnit, men anger ingen exakt uttagstid.</p>"),
   ("Spelutbud", "<p>Lucky har över 4 000 spel från bland andra NetEnt, Yggdrasil, Play'n GO och Games Global, live casino från Evolution och odds.</p>")],
  ["Inga bonusvillkor och inga avgifter enligt casinot", "BankID, Swish och Trustly", "Kundtjänst dygnet runt", "Över 4 000 spel"],
  ["Licensen går ut i april 2027", "Ingen exakt uttagstid angiven"],
  f"Lucky Casino passar dig som vill spela enkelt utan bonusvillkor. Lucky {top(4)}."),
 [("Har Lucky Casino svensk licens?", "Ja. Lucky Casino drivs av Glitnor Services Limited med svensk licens från Spelinspektionen, enligt casinot giltig till april 2027."),
  ("Har Lucky Casino välkomstbonus?", "Nej. Lucky har ingen välkomstbonus, så dina pengar har inga omsättningskrav."),
  ("När har Lucky Casinos kundtjänst öppet?", "Kundtjänsten är öppen dygnet runt via chatt och e-post.")])

R["expekt"] = ("Expekt", "bonus, uttag och licens",
 "Expekt recension: svensk licens till 2028, 100 % upp till 3 000 kr + 100 free spins efter 20x omsättning av insättningen, uttag inom minuter med Swish och Trustly.",
 body("Expekt har både casino och betting och ingår i LeoVegas-koncernen. Välkomstbonusen fungerar annorlunda än hos de flesta: du omsätter först din insättning och får sedan bonusen.",
  [("Licenshavare", "LeoEx Ltd (C103737, Malta)"), ("Svensk licens", "Ja, nr 23Si807, giltig t.o.m. 4 december 2028"),
   ("Välkomsterbjudande", "100 % upp till 3 000 kr + 100 free spins, efter 20x omsättning av insättningen"),
   ("Betalmetoder", "Swish och Trustly"), ("Uttagstid enligt casinot", "I regel inom några minuter"),
   ("Spelutbud", "Över 2 000 casinospel"), ("Kundtjänst", "Dygnet runt, livechatt, e-post och telefon")],
  "Hämtat från expekt.se och Expekts bonusvillkor 15 december 2026.",
  [("Licens och säkerhet", f"<p>Expekt drivs av LeoEx Ltd på Malta under svensk licens nr 23Si807, som gäller till 4 december 2028. Expekt {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt Expekts villkor:</p><ul class=\"plain\"><li>Minsta första insättning är 100 kr. Du kan tacka nej till bonusen vid registreringen.</li><li>Du omsätter först din insättning 20 gånger inom 60 dagar. Sedan kan du hämta 100 % av insättningen i bonus, högst 3 000 kr, och 100 free spins à 2 kr på Gold Blitz Infinite.</li><li>Du spelar med egna pengar och kan ta ut ditt saldo utan att förlora bonusen.</li><li>Slots räknas till 100 %, bordsspel och videopoker till 10 % och livespel till 0 %.</li><li>Vinster från free spins har inget omsättningskrav.</li></ul><p><strong>Vår bedömning:</strong> Upplägget är ärligare än många andra, eftersom du kan ta ut dina egna pengar när du vill. Men för full bonus ska 3 000 kr omsättas 20 gånger, alltså 60 000 kr, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 2 400 kr. Livespel räknas inte alls.</p>"),
   ("Insättning och uttag", "<p>Du sätter in och tar ut med Swish eller Trustly. Expekt skriver att pengarna i regel finns på ditt bankkonto inom några minuter.</p>")],
  ["Svensk licens till 2028", "Uttag inom några minuter enligt casinot", "Kundtjänst dygnet runt", "Du kan ta ut egna pengar utan att förlora bonusen"],
  ["Hela bonusen kräver 60 000 kr i omsättning", "Livespel räknas inte mot omsättningskravet"],
  f"Expekt passar dig som vill ha snabba uttag och en bonus där du inte låser in dina egna pengar. Expekt {top(5)}."),
 [("Har Expekt svensk licens?", "Ja. Expekt drivs av LeoEx Ltd med svensk licens nr 23Si807, giltig till 4 december 2028."),
  ("Hur fungerar Expekts välkomstbonus?", "Du omsätter din första insättning 20 gånger inom 60 dagar och får sedan 100 procent av insättningen i bonus, högst 3 000 kr, plus 100 free spins à 2 kr. Minsta insättning är 100 kr. Kontrollera aktuella villkor hos Expekt."),
  ("Hur snabba är uttagen hos Expekt?", "Expekt skriver att pengarna i regel finns på ditt bankkonto inom några minuter.")])

R["comeon"] = ("ComeOn", "bonus, licens och spel",
 "ComeOn recension: svensk licens till 2030, 300 % upp till 750 kr + 100 free spins med 20x omsättning, casino, live casino och betting.",
 body("ComeOn är ett svenskt spelbolag med casino, live casino och betting. Nya casinospelare får 300 % upp till 750 kr och 100 free spins.",
  [("Licenshavare", "ComeOn Sweden Ltd (C87779, Malta)"), ("Svensk licens", "Ja, giltig t.o.m. 29 oktober 2030"),
   ("Välkomsterbjudande casino", "300 % upp till 750 kr + 100 free spins, 20x omsättning, minsta insättning 250 kr"),
   ("Spel", "Tusentals casinospel, live casino med svensktalande dealers och betting"),
   ("Inloggning", "BankID")],
  "Hämtat från comeon.com/sv 15 december 2026.",
  [("Licens och säkerhet", f"<p>ComeOn drivs av ComeOn Sweden Ltd på Malta under svensk licens som gäller till 29 oktober 2030. ComeOn {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt villkoren på ComeOns startsida får nya spelare som har fyllt 20 år 300 % upp till 750 kr, med minsta insättning 250 kr och 20x omsättningskrav. Dessutom ingår 100 free spins à 1 kr på Divine Fortune Gold och ett gratisspel på 100 kr på odds. Bonusen gäller i 60 dagar.</p><p><strong>Vår bedömning:</strong> Systerbolagen Hajper och Casinostugan räknar kravet på insättning plus bonus. Gäller samma sak här blir det 1 000 kr × 20 = 20 000 kr i omsättning för 250 kr insatt, med en förväntad förlust på ungefär 800 kr. Läs de fullständiga villkoren innan du sätter in.</p>"),
   ("Spelutbud", "<p>ComeOn har tusentals spel från bland andra Yggdrasil, Evolution och Games Global, en egen progressiv jackpott och live casino med svensktalande dealers.</p>")],
  ["Svensk licens till 2030", "Live casino med svensktalande dealers", "Free spins och gratisspel ingår"],
  ["Minsta insättning för bonusen är 250 kr", "Bonusen kräver att du har fyllt 20 år", "Ingen uttagstid angiven på startsidan"],
  f"ComeOn passar dig som vill ha både casino och betting. ComeOn {top(15)}."),
 [("Har ComeOn svensk licens?", "Ja. ComeOn drivs av ComeOn Sweden Ltd med svensk licens från Spelinspektionen, giltig till 29 oktober 2030."),
  ("Vilken välkomstbonus har ComeOn?", "300 procent upp till 750 kr med 20x omsättningskrav och minsta insättning 250 kr, plus 100 free spins och ett gratisspel på 100 kr. Bonusen gäller nya spelare över 20 år. Kontrollera aktuella villkor hos ComeOn.")])

R["cherry-casino"] = ("Cherry Casino", "bonus, licens och spel",
 "Cherry Casino recension: svensk licens till 2030, 200 % upp till 2 000 kr med 20x omsättning på insättning plus bonus, casino, live casino och odds.",
 body("Cherry är ett av de äldsta namnen i svensk spelbranschen, med rötter i Cherry AB från 1963. Nya spelare får 200 % upp till 2 000 kr, så att 1 000 kr blir 3 000 kr att spela för.",
  [("Licenshavare", "Cherry Online Ltd"), ("Svensk licens", "Ja, nr 24Si2102, giltig t.o.m. 16 juni 2030"),
   ("Välkomsterbjudande", "200 % upp till 2 000 kr, 20x omsättning på insättning plus bonus"),
   ("Minsta insättning", "100 kr"), ("Spel", "Slots, jackpottar, live casino och odds")],
  "Hämtat från cherry.com/sv och Cherrys bonusvillkor 15 december 2026.",
  [("Licens och säkerhet", f"<p>Cherry drivs av Cherry Online Ltd under svensk licens nr 24Si2102. Enligt Spelinspektionens register gäller licensen till 16 juni 2030. Cherry {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt Cherrys villkor:</p><ul class=\"plain\"><li>200 % på första insättningen, högst 2 000 kr. Minsta insättning är 100 kr.</li><li>Insättning plus bonus ska omsättas 20 gånger inom 60 dagar.</li><li>Högsta insats är 50 kr per spelomgång.</li><li>Slots räknas till 100 %, live casino till 20 % och bordsspel, videopoker och jackpottslots till 0 %.</li><li>Du spelar med riktiga pengar först.</li></ul><p><strong>Vår bedömning:</strong> Full bonus innebär 3 000 kr × 20 = 60 000 kr i omsättning, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 2 400 kr, mer än bonusen.</p>"),
   ("Spelutbud", "<p>Cherry har slots från bland andra NetEnt och Play'n GO, egna jackpottar, live casino från Evolution och odds.</p>")],
  ["Svensk licens till 2030", "Låg minsta insättning, 100 kr", "Stort utbud med egna jackpottar"],
  ["Hela bonusen kräver 60 000 kr i omsättning", "Bordsspel räknas inte mot omsättningskravet", "Ingen uttagstid angiven på de sidor vi har läst"],
  f"Cherry passar dig som vill ha ett välkänt svenskt varumärke med stort spelutbud. Bonusen är stor men kräver mycket spel. Cherry {top(18)}."),
 [("Har Cherry Casino svensk licens?", "Ja. Cherry drivs av Cherry Online Ltd med svensk licens nr 24Si2102, giltig till 16 juni 2030."),
  ("Vilken välkomstbonus har Cherry?", "200 procent upp till 2 000 kr på första insättningen. Insättning plus bonus ska omsättas 20 gånger inom 60 dagar, minsta insättning är 100 kr och högsta insats 50 kr. Kontrollera aktuella villkor hos Cherry.")])


def builders():
    return {f"/recensioner/{slug}/": (lambda s=slug: _review(s, R[s][0], R[s][1], R[s][2], R[s][3], R[s][4])) for slug in R}

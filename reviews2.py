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


DATES = {s: "17 december 2026" for s in ("unibet", "maria-casino", "lucky-casino", "expekt", "comeon")}

SPELPAUS = "är anslutet till Spelpaus, och vinster är skattefria för dig som spelare."

R = {}

R["unibet"] = ("Unibet", "bonus, licens och spel",
 "Unibet recension: ny svensk licens till 2030, välj mellan 50 free spins med 1x omsättning eller 100 % upp till 1 000 kr, Swish, Trustly och Apple Pay.",
 body("Unibet är ett av Sveriges största spelbolag, med casino, live casino, odds, bingo och poker. Sedan Unibet fick en egen svensk licens måste alla spelare skapa ett nytt konto, och nya spelare väljer en välkomstbonus vid registreringen.",
  [("Licenshavare", "Kaprifol Services Limited (C 109228, Malta)"), ("Svensk licens", "Ja, nr 25Si952, giltig t.o.m. 22 oktober 2030"),
   ("Välkomsterbjudande casino", "50 free spins à 2 kr (1x omsättning) eller 100 % upp till 1 000 kr (30x)"),
   ("Betalmetoder", "Swish, Trustly, Apple Pay och kort"), ("Uttagstid enligt casinot", "Trustly: upp till 24 timmar. Kort: 1–3 arbetsdagar"),
   ("Minsta / högsta uttag", "100 kr / 1 000 000 kr med Trustly, 100 kr / 390 000 kr till kort"),
   ("Spel", "Casino, live casino, odds, bingo och poker"),
   ("Kundtjänst", "Livechatt 08–24, hjälpcenter, telefon och e-post")],
  "Hämtat från unibet.se, Unibets bonussida och hjälpcenter 15–17 december 2026.",
  [("Licens och säkerhet", f"<p>Unibet drivs av Kaprifol Services Limited på Malta under svensk licens nr 25Si952, som gäller till 22 oktober 2030. Licensen är ny, och därför erbjuds även tidigare kunder en ny välkomstbonus när de skapar konto. Unibet {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Du väljer en bonus vid registreringen. På casino finns två alternativ:</p><ul class=\"plain\"><li><strong>50 free spins på Pirots 5</strong> när du sätter in 100 kr. Varje snurr är värd 2 kr och omsättningskravet är 1x.</li><li><strong>100 % upp till 1 000 kr</strong> på första insättningen. Minsta insättning är 200 kr och omsättningskravet 30x.</li></ul><p>Det finns också bonusar för odds och poker, men du får bara en välkomstbonus.</p><p><strong>Vår bedömning:</strong> Free spins-alternativet har nästan inga villkor och är det bästa valet om du vill kunna ta ut fritt. En insättningsbonus på 1 000 kr med 30x krav ska spelas om för 30 000 kr, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 1 200 kr.</p>"),
   ("Insättning och uttag", "<p>Unibet tar emot Swish, Trustly, Apple Pay och kort. Enligt Unibets hjälpcenter tar du ut pengar med Trustly, kort, Apple Pay eller Google Pay. Swish finns inte bland uttagsmetoderna i hjälpcentret.</p><ul class=\"plain\"><li><strong>Trustly:</strong> behandlas inom upp till 24 timmar, utan avgift. Lägst 100 kr och högst 1 000 000 kr per uttag. Till Forex, Marginalen, Länsförsäkringar, Skandiabanken, Sparbanken och ICA Banken är uttaget inte direkt.</li><li><strong>Kort:</strong> 1–3 arbetsdagar, utan avgift. Lägst 100 kr och högst 390 000 kr. Du måste först ha satt in med samma kort.</li></ul><p>Unibet skriver inte att uttagen går på minuter. Vill du ha pengarna snabbt, jämför med casinona på vår sida om <a href=\"/casino-med-snabba-uttag/\">snabba uttag</a>.</p>"),
   ("Spelutbud", "<p>Unibet har tusentals slots, live casino, bingo, poker och odds på hundratals sporter.</p>")],
  ["Ny svensk licens till 2030", "Free spins med bara 1x omsättningskrav", "Swish, Trustly och Apple Pay", "Casino, odds, poker och bingo på samma konto"],
  ["Insättningsbonusen har 30x omsättningskrav", "Uttag med Trustly kan ta upp till 24 timmar", "Inga uttag med Swish enligt hjälpcentret"],
  f"Unibet passar dig som vill ha allt på ett ställe hos ett stort, etablerat bolag. Välj free spins-bonusen om du vill slippa omsättningskrav. Unibet {top(3)}."),
 [("Har Unibet svensk licens?", "Ja. Unibet drivs av Kaprifol Services Limited med svensk licens nr 25Si952, giltig till 22 oktober 2030."),
  ("Vilken välkomstbonus har Unibet?", "På casino väljer du mellan 50 free spins à 2 kr med 1x omsättningskrav vid insättning av 100 kr, och 100 procent upp till 1 000 kr med 30x omsättningskrav och minsta insättning 200 kr. Kontrollera aktuella villkor hos Unibet."),
  ("Varför måste jag skapa nytt konto hos Unibet?", "Unibet har fått en ny svensk licens genom bolaget Kaprifol Services Limited, och därför måste alla spelare skapa ett nytt konto."),
  ("Hur lång tid tar ett uttag hos Unibet?", "Enligt Unibets hjälpcenter behandlas uttag med Trustly inom upp till 24 timmar och uttag till kort inom 1–3 arbetsdagar. Uttagen är avgiftsfria och minsta uttag är 100 kr."),
  ("Kan jag ta ut pengar med Swish hos Unibet?", "Swish finns inte bland uttagsmetoderna i Unibets hjälpcenter. Där listas Trustly, kort, Apple Pay och Google Pay."),
  ("När har Unibets kundtjänst öppet?", "Livechatten har öppet 08–24 enligt Unibets hjälpcenter.")])

R["maria-casino"] = ("Maria Casino", "bonus, licens och spel",
 "Maria Casino recension: ny svensk licens till 2030, 10 free spins utan insättning eller 100 % upp till 1 500 kr, Swish, Trustly och Apple Pay.",
 body("Maria Casino är ett av de mest kända casinona i Sverige, med casino, live casino, bingo och poker. Med en ny svensk licens kan även tidigare spelare skapa ett nytt konto och få välkomstbonus.",
  [("Licenshavare", "Tussilago Limited (C 109233, Malta)"), ("Svensk licens", "Ja, nr 25Si969, giltig t.o.m. 23 november 2030"),
   ("Välkomsterbjudande", "10 free spins utan insättning (1x) eller 100 % upp till 1 500 kr (35x)"),
   ("Betalmetoder", "Swish, Trustly, Apple Pay och kort"), ("Uttagstid enligt casinot", "Trustly: upp till 24 timmar. Kort: 1–3 arbetsdagar"),
   ("Minsta / högsta uttag", "100 kr / 1 miljon kr med Trustly, 100 kr / 390 000 kr till kort"),
   ("Spel", "Tusentals slots, live casino, bingo och poker"),
   ("Kundtjänst", "Livechatt 08–24 och hjälpcenter")],
  "Hämtat från mariacasino.se, Marias bonussida och hjälpcenter 15–17 december 2026.",
  [("Licens och säkerhet", f"<p>Maria Casino drivs av Tussilago Limited på Malta under svensk licens nr 25Si969, som gäller till 23 november 2030. Maria {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Nya spelare väljer ett av två erbjudanden:</p><ul class=\"plain\"><li><strong>10 free spins på Starburst Galaxy</strong> à 2 kr, utan insättning och med 1x omsättningskrav.</li><li><strong>100 % upp till 1 500 kr</strong> när du sätter in minst 200 kr. Omsättningskravet är 35x, bara slots räknas och bonusen gäller i 60 dagar.</li></ul><p><strong>Vår bedömning:</strong> Free spins utan insättning är ett riskfritt sätt att testa. Insättningsbonusen kräver omsättning på 52 500 kr för en full bonus, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 2 100 kr, mer än bonusen.</p>"),
   ("Insättning och uttag", "<p>Maria tar emot Swish, Trustly, Apple Pay och kort. Enligt Marias hjälpcenter tar du ut pengar med Trustly, Visa/Mastercard, banköverföring, Apple Pay eller Google Pay. Swish finns inte bland uttagsmetoderna där.</p><ul class=\"plain\"><li><strong>Trustly:</strong> behandlas inom upp till 24 timmar, utan avgift. Lägst 100 kr och högst 1 miljon kr. Till Forex, Marginalen, Länsförsäkringar, Skandiabanken, Sparbanken och ICA Banken är uttaget inte direkt.</li><li><strong>Visa/Mastercard:</strong> normalt 1–3 arbetsdagar, utan avgift. Lägst 100 kr och högst 390 000 kr. Du måste först ha satt in med samma kort.</li><li><strong>Google Pay:</strong> upp till 3 arbetsdagar, utan avgift.</li></ul><p>Kundtjänstens livechatt har öppet 08–24.</p>")],
  ["Ny svensk licens till 2030", "Free spins utan insättning", "Swish, Trustly och Apple Pay", "Bingo och poker utöver casino"],
  ["Insättningsbonusen har 35x omsättningskrav och bara slots räknas", "Uttag med Trustly kan ta upp till 24 timmar", "Inga uttag med Swish enligt hjälpcentret"],
  f"Maria Casino passar dig som vill testa riskfritt med free spins utan insättning. Insättningsbonusen kräver mycket spel. Maria {top(8)}."),
 [("Har Maria Casino svensk licens?", "Ja. Maria Casino drivs av Tussilago Limited med svensk licens nr 25Si969, giltig till 23 november 2030."),
  ("Vilken välkomstbonus har Maria Casino?", "Välj mellan 10 free spins à 2 kr utan insättning med 1x omsättningskrav och 100 procent upp till 1 500 kr med 35x omsättningskrav och minsta insättning 200 kr. Kontrollera aktuella villkor hos Maria."),
  ("Hur lång tid tar ett uttag hos Maria Casino?", "Enligt Marias hjälpcenter behandlas uttag med Trustly inom upp till 24 timmar och uttag till kort normalt inom 1–3 arbetsdagar. Uttagen är avgiftsfria och minsta uttag är 100 kr."),
  ("När har Maria Casinos kundtjänst öppet?", "Livechatten har öppet 08–24 enligt Marias hjälpcenter.")])

R["lucky-casino"] = ("Lucky Casino", "utan bonus, uttag och licens",
 "Lucky Casino recension: svensk licens, ingen välkomstbonus, över 4 000 spel, BankID, Swish och Trustly och kundtjänst dygnet runt.",
 body("Lucky Casino satsar på enkelhet: logga in med BankID, sätt in med Swish eller Trustly och spela utan bonusvillkor. Här går vi igenom licens, betalningar och spelutbud.",
  [("Licenshavare", "Glitnor Services Limited (C 85912)"), ("Svensk licens", "Ja, giltig t.o.m. april 2027"),
   ("Välkomsterbjudande", "Ingen välkomstbonus"), ("Betalmetoder", "Swish och Trustly, inloggning med BankID"),
   ("Minsta insättning", "100 kr"), ("Uttagstid enligt casinot", "Direkt: omedelbar handläggning med Swish och Trustly"),
   ("Gränser", "Swish: insättning 100–15 000 kr, uttag 100–50 000 kr. Trustly: 100–50 000 kr"),
   ("Spelutbud", "Över 4 000 spel, live casino och odds"),
   ("Kundtjänst", "Chatt och e-post dygnet runt, telefon 010-808 50 22")],
  "Hämtat från luckycasino.com/sv och Luckys sida om betalningsalternativ 15–17 december 2026.",
  [("Licens och säkerhet", f"<p>Lucky Casino drivs av Glitnor Services Limited under svensk licens från Spelinspektionen. Enligt casinot gäller licensen till april 2027, alltså relativt snart. Lucky {SPELPAUS}</p>"),
   ("Ingen välkomstbonus", "<p>Lucky skriver att det inte finns några knepiga bonusar och inga dolda avgifter. Det du sätter in kan du ta ut när du vill, utan omsättningskrav. Läs mer i vår guide om <a href=\"/casino-utan-omsattningskrav/\">casino utan omsättningskrav</a>.</p>"),
   ("Insättning och uttag", "<p>Du loggar in med BankID och sätter in med Swish eller Trustly. Minsta insättning är 100 kr. Lucky skriver att du kan begära uttag direkt när du har vunnit.</p><p>Enligt Luckys sida om betalningsalternativ har både Swish och Trustly (internetbank) omedelbar handläggningstid och inga avgifter:</p><ul class=\"plain\"><li><strong>Swish:</strong> insättning 100–15 000 kr, uttag 100–50 000 kr.</li><li><strong>Trustly:</strong> insättning och uttag 100–50 000 kr.</li></ul><p>Vill du ta ut mer än 50 000 kr får du alltså dela upp uttaget.</p>"),
   ("Spelutbud", "<p>Lucky har över 4 000 spel från bland andra NetEnt, Yggdrasil, Play'n GO och Games Global, live casino från Evolution och odds.</p>")],
  ["Inga bonusvillkor och inga avgifter enligt casinot", "Omedelbar handläggning av uttag med Swish och Trustly", "Kundtjänst dygnet runt", "Över 4 000 spel"],
  ["Licensen går ut i april 2027", "Högst 15 000 kr per insättning med Swish"],
  f"Lucky Casino passar dig som vill spela enkelt utan bonusvillkor. Lucky {top(4)}."),
 [("Har Lucky Casino svensk licens?", "Ja. Lucky Casino drivs av Glitnor Services Limited med svensk licens från Spelinspektionen, enligt casinot giltig till april 2027."),
  ("Har Lucky Casino välkomstbonus?", "Nej. Lucky har ingen välkomstbonus, så dina pengar har inga omsättningskrav."),
  ("När har Lucky Casinos kundtjänst öppet?", "Kundtjänsten är öppen dygnet runt via chatt och e-post. Det finns också telefon, 010-808 50 22."),
  ("Hur snabba är uttagen hos Lucky Casino?", "Enligt Lucky har uttag med Swish och Trustly omedelbar handläggningstid och ingen avgift. Minsta uttag är 100 kr och högsta 50 000 kr.")])

R["expekt"] = ("Expekt", "bonus, uttag och licens",
 "Expekt recension: licens till 2028, 100 % upp till 3 000 kr + 100 free spins (20x omsättning av insättningen), uttag inom minuter med Swish och Trustly.",
 body("Expekt har både casino och betting och ingår i LeoVegas-koncernen. Välkomstbonusen fungerar annorlunda än hos de flesta: du omsätter först din insättning och får sedan bonusen.",
  [("Licenshavare", "LeoEx Ltd (C103737, Malta)"), ("Svensk licens", "Ja, nr 23Si807, giltig t.o.m. 4 december 2028"),
   ("Välkomsterbjudande", "100 % upp till 3 000 kr + 100 free spins, efter 20x omsättning av insättningen"),
   ("Betalmetoder", "Swish och Trustly"), ("Uttagstid enligt casinot", "I regel inom några minuter"),
   ("Spelutbud", "Över 2 000 casinospel"), ("Kundtjänst", "Dygnet runt, livechatt, e-post och telefon")],
  "Hämtat från expekt.se och Expekts bonusvillkor 15–17 december 2026.",
  [("Licens och säkerhet", f"<p>Expekt drivs av LeoEx Ltd på Malta under svensk licens nr 23Si807, som gäller till 4 december 2028. Expekt {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt Expekts villkor:</p><ul class=\"plain\"><li>Minsta första insättning är 100 kr. Du kan tacka nej till bonusen vid registreringen.</li><li>Du omsätter först din insättning 20 gånger inom 60 dagar. Sedan kan du hämta 100 % av insättningen i bonus, högst 3 000 kr, och 100 free spins à 2 kr på Gold Blitz Infinite.</li><li>Du spelar med egna pengar och kan ta ut ditt saldo utan att förlora bonusen.</li><li>Slots räknas till 100 %, bordsspel och videopoker till 10 % och livespel till 0 %.</li><li>Vinster från free spins har inget omsättningskrav.</li></ul><p><strong>Vår bedömning:</strong> Upplägget är ärligare än många andra, eftersom du kan ta ut dina egna pengar när du vill. Men för full bonus ska 3 000 kr omsättas 20 gånger, alltså 60 000 kr, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 2 400 kr. Livespel räknas inte alls.</p>"),
   ("Insättning och uttag", "<p>Du sätter in och tar ut med Swish eller Trustly. Expekt skriver att pengarna i regel finns på ditt bankkonto inom några minuter.</p>"),
   ("Spelutbud och mobil", "<p>Expekt har över 2 000 casinospel, bland annat slots och Megaways. Med ExpektJackpot kan du aktivera en egen jackpott på tusentals spel. Den har fyra nivåer, Mini, Minor, Major och Mega, och enligt Expekt slår de tillsammans ut flera gånger per dag.</p><p>I live casinot finns svenska dealers, gameshows och Live from Las Vegas, som sänds från Bellagio och MGM Grand. Där finns blackjack, poker, roulette och baccarat. Expekt har även Expekt-Tipset, där du tippar 1X2 på upp till 13 matcher.</p><p>Du kan spela i mobilens webbläsare eller i Expekts egen app.</p>")],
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
   ("Betalmetoder", "Swish, Trustly och kort"), ("Minsta insättning / uttag", "100 kr / 100 kr (250 kr för casinobonusen)"),
   ("Uttagstid enligt casinot", "Behandlas vanligtvis inom 0–2 arbetsdagar"),
   ("Spel", "Tusentals casinospel, live casino med svensktalande dealers och betting"),
   ("Inloggning", "BankID"), ("Kundtjänst", "Chattbot med livechatt och e-post")],
  "Hämtat från comeon.com/sv och ComeOns vanliga frågor 15–17 december 2026.",
  [("Licens och säkerhet", f"<p>ComeOn drivs av ComeOn Sweden Ltd på Malta under svensk licens som gäller till 29 oktober 2030. ComeOn {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt villkoren på ComeOns startsida får nya spelare som har fyllt 20 år 300 % upp till 750 kr, med minsta insättning 250 kr och 20x omsättningskrav. Dessutom ingår 100 free spins à 1 kr på Divine Fortune Gold och ett gratisspel på 100 kr på odds. Bonusen gäller i 60 dagar.</p><p><strong>Vår bedömning:</strong> Systerbolagen Hajper och Casinostugan räknar kravet på insättning plus bonus. Gäller samma sak här blir det 1 000 kr × 20 = 20 000 kr i omsättning för 250 kr insatt, med en förväntad förlust på ungefär 800 kr. Läs de fullständiga villkoren innan du sätter in.</p>"),
   ("Insättning och uttag", "<p>Enligt ComeOns vanliga frågor kan du sätta in med Trustly, Swish eller kort. Minsta insättning är 100 kr, men för casinobonusen krävs 250 kr. Minsta uttag är 100 kr.</p><p>ComeOn skriver att uttag vanligtvis behandlas inom 0–2 arbetsdagar beroende på betalmetod, och att bankens egna rutiner kan påverka tiden. Det är långsammare än casinon som lovar uttag på minuter. Du kan behöva verifiera kontot innan första uttaget.</p><p>Du behöver ingen app: ComeOn fungerar i mobilens webbläsare. Kundtjänsten börjar med en chattbot, och du kan be att bli kopplad till en person.</p>"),
   ("Spelutbud", "<p>ComeOn har tusentals spel från bland andra Yggdrasil, Evolution och Games Global, en egen progressiv jackpott och live casino med svensktalande dealers.</p>")],
  ["Svensk licens till 2030", "Swish, Trustly och kort", "Live casino med svensktalande dealers", "Free spins och gratisspel ingår"],
  ["Minsta insättning för bonusen är 250 kr", "Bonusen kräver att du har fyllt 20 år", "Uttag behandlas på 0–2 arbetsdagar, inte minuter"],
  f"ComeOn passar dig som vill ha både casino och betting. ComeOn {top(15)}."),
 [("Har ComeOn svensk licens?", "Ja. ComeOn drivs av ComeOn Sweden Ltd med svensk licens från Spelinspektionen, giltig till 29 oktober 2030."),
  ("Vilken välkomstbonus har ComeOn?", "300 procent upp till 750 kr med 20x omsättningskrav och minsta insättning 250 kr, plus 100 free spins och ett gratisspel på 100 kr. Bonusen gäller nya spelare över 20 år. Kontrollera aktuella villkor hos ComeOn."),
  ("Hur lång tid tar ett uttag hos ComeOn?", "Enligt ComeOns vanliga frågor behandlas uttag vanligtvis inom 0–2 arbetsdagar, beroende på betalmetod. Minsta uttag är 100 kr."),
  ("Vilka betalmetoder har ComeOn?", "Trustly, Swish och kort. Minsta insättning är 100 kr.")])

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


R["svenska-spel-casino"] = ("Svenska Spel Casino", "licens, uttag och spel",
 "Svenska Spel Casino recension: statliga Svenska Spels casino med svensk licens till 2028, Swish, Apple Pay och kort, uttag med Swish och kundtjänst varje dag.",
 body("Svenska Spel Casino är det statligt ägda Svenska Spels nätcasino, med slots, bordsspel och live casino. Här går vi igenom licens, betalningar och spelansvar.",
  [("Licenshavare", "Svenska Spel Sport & Casino AB"), ("Svensk licens", "Ja, giltig t.o.m. 31 december 2028"),
   ("Välkomsterbjudande", "Inget välkomsterbjudande på casinosidan när vi kontrollerade"),
   ("Insättning", "Swish, Apple Pay, betalkort och banköverföring"), ("Uttag", "Swish eller till bankkonto"),
   ("Spel", "Slots, bordsspel, videopoker och live casino"), ("Kundtjänst", "Varje dag, året runt, från tidig morgon till sen kväll")],
  "Hämtat från spela.svenskaspel.se/casino 15 december 2026.",
  [("Licens och säkerhet", f"<p>Svenska Spel Sport & Casino AB har svensk licens från Spelinspektionen som gäller till 31 december 2028. Bolaget ägs av svenska staten. Svenska Spel {SPELPAUS} Insättningsgränser är obligatoriska, och du kan dessutom sätta förlust- och tidsgränser per dag, vecka och månad.</p>"),
   ("Bonus", "<p>Vi hittade inget välkomsterbjudande på Svenska Spels casinosida när vi kontrollerade. Det betyder att du spelar utan omsättningskrav.</p>"),
   ("Insättning och uttag", "<p>Du sätter in med Swish, Apple Pay, betalkort eller banköverföring och tar ut med Swish eller till ditt bankkonto. Svenska Spel anger ingen exakt uttagstid.</p>"),
   ("Spelutbud", "<p>Svenska Spel har slots, roulette, blackjack, videopoker och live casino, med flera spel från svenska spelutvecklare.</p>")],
  ["Statligt ägt med svensk licens", "Obligatoriska insättningsgränser och frivilliga förlust- och tidsgränser", "Swish och Apple Pay", "Kundtjänst varje dag"],
  ["Inget välkomsterbjudande", "Ingen exakt uttagstid angiven"],
  f"Svenska Spel Casino passar dig som vill spela hos ett statligt ägt bolag med starka verktyg för spelansvar. Svenska Spel Casino {top(19)}."),
 [("Har Svenska Spel Casino svensk licens?", "Ja. Svenska Spel Sport & Casino AB har svensk licens från Spelinspektionen, giltig till 31 december 2028."),
  ("Hur tar jag ut pengar från Svenska Spel Casino?", "Du tar ut med Swish eller till ditt bankkonto. Svenska Spel anger ingen exakt uttagstid.")])

R["korba"] = ("Körba", "utan bonus, uttag och licens",
 "Körba recension: nytt casino från Paf med svensk licens till 2029, ingen välkomstbonus, Swish och Trustly och uttag med Swish direkt.",
 body("Körba är ett nytt casino från Paf som, precis som systrarna Svajpa och Snurr, saknar välkomstbonus. Du sätter in och tar ut med Swish eller Trustly.",
  [("Licenshavare", "PAF New Tech Limited (C 108503)"), ("Svensk licens", "Ja, nr 24Si1125, giltig 1 september 2024 – 31 augusti 2029"),
   ("Välkomsterbjudande", "Inget"), ("Betalmetoder", "Swish och Trustly"),
   ("Uttagstid enligt casinot", "Swish: direkt. Trustly: oftast samma dag, kan ta längre vid helger"),
   ("Spel", "Slots och live casino"), ("Kundtjänst", "Telefon och e-post")],
  "Hämtat från körba.se 15 december 2026.",
  [("Licens och säkerhet", f"<p>Körba drivs av PAF New Tech Limited under svensk licens nr 24Si1125, som gäller till 31 augusti 2029. Körba {SPELPAUS}</p>"),
   ("Ingen välkomstbonus", "<p>Körba har ingen välkomstbonus. Det du sätter in kan du ta ut när du vill, utan omsättningskrav. Läs mer i vår guide om <a href=\"/casino-utan-omsattningskrav/\">casino utan omsättningskrav</a>.</p>"),
   ("Insättning och uttag", "<p>Du sätter in och tar ut med Swish eller Trustly. Uttag med Swish hanteras direkt. Med Trustly kommer pengarna oftast samma dag, men det kan ta längre över helger.</p>"),
   ("Spelutbud", "<p>Slots från bland andra Hacksaw Gaming, Play'n GO, Pragmatic Play, NetEnt, Yggdrasil, ELK, Quickspin, Relax Gaming och Octoplay, med Megaways-, jackpott- och Dream Drop-spel. Live casino kommer från Evolution.</p>")],
  ["Svensk licens till 2029, drivs av Paf", "Inga bonusar och inga omsättningskrav", "Uttag med Swish direkt"],
  ["Ingen välkomstbonus för den som vill ha en", "Ingen lägsta insättning eller öppettid angiven"],
  "Körba passar dig som vill spela enkelt utan bonusvillkor hos ett bolag i Paf-koncernen. Jämför på vår <a href=\"/\">topplista</a>."),
 [("Har Körba svensk licens?", "Ja. Körba drivs av PAF New Tech Limited med svensk licens nr 24Si1125, giltig till 31 augusti 2029."),
  ("Har Körba välkomstbonus?", "Nej. Körba har ingen välkomstbonus, så det finns inga omsättningskrav."),
  ("Hur snabba är uttagen hos Körba?", "Uttag med Swish hanteras direkt. Med Trustly kommer pengarna oftast samma dag.")])

R["reviant"] = ("Reviant", "bonus, licens och spel",
 "Reviant recension: nytt casino med svensk licens till 2031, 300 % upp till 750 kr + 25 free spins med 20x omsättning, bara för spelare över 25 år.",
 body("Reviant är ett nytt casino och spelbolag som fick svensk licens i april 2026. Välkomstbonusen är 300 % upp till 750 kr, men bara för spelare som har fyllt 25 år.",
  [("Licenshavare", "EntBox Limited (C113828, Malta)"), ("Svensk licens", "Ja, nr 26Si303, giltig 2 april 2026 – 1 april 2031"),
   ("Välkomsterbjudande", "300 % upp till 750 kr + 25 free spins, 20x omsättning, från 25 år"),
   ("Betalmetoder", "Swish och Trustly, BankID"), ("Spel", "Casino, live casino och betting"),
   ("Kundtjänst", "Chatt, e-post och telefon")],
  "Hämtat från reviant.com 15 december 2026.",
  [("Licens och säkerhet", f"<p>Reviant drivs av EntBox Limited på Malta under svensk licens nr 26Si303, som gäller casino och betting till 1 april 2031. Reviant {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt villkoren på Reviants sida:</p><ul class=\"plain\"><li>300 % på första insättningen, högst 750 kr. Minsta insättning är 100 kr, och 250 kr ger full bonus.</li><li>25 free spins à 4 kr på Book of Dead Go Collect.</li><li>Omsättningskravet är 20x inom 60 dagar, och högsta insats är 30 kr per spelomgång.</li><li>Bonusen gäller bara nya spelare som har fyllt 25 år.</li><li>De flesta bordsspel och livespel räknas till 10 %.</li></ul><p><strong>Vår bedömning:</strong> Åldersgränsen 25 år är ovanlig och bra ur spelansvarssynpunkt. Villkoren anger inte tydligt om kravet räknas på bonusen eller på insättning plus bonus, så läs de fullständiga villkoren innan du sätter in.</p>"),
   ("Spelutbud", "<p>Spel från bland andra Games Global, Evolution, Pragmatic Play, Play'n GO, NetEnt, Relax Gaming och Hacksaw Gaming, plus live casino och betting.</p>")],
  ["Ny svensk licens till 2031", "Bonus bara för spelare över 25 år", "Swish och Trustly"],
  ["20x omsättningskrav och maxinsats 30 kr", "Ingen uttagstid angiven"],
  "Reviant passar dig som är över 25 och vill ha en tydlig bonus hos ett nytt bolag. Jämför på vår <a href=\"/\">topplista</a>."),
 [("Har Reviant svensk licens?", "Ja. Reviant drivs av EntBox Limited med svensk licens nr 26Si303, giltig till 1 april 2031."),
  ("Vilken välkomstbonus har Reviant?", "300 procent upp till 750 kr och 25 free spins med 20x omsättningskrav. Bonusen gäller bara nya spelare som har fyllt 25 år. Kontrollera aktuella villkor hos Reviant.")])

R["lodur"] = ("Lodur", "bonus, licens och spel",
 "Lodur recension: nytt casino med svensk licens till 2030, 100 % upp till 2 500 kr med 20x omsättning, över 5 600 spel och kundtjänst dygnet runt.",
 body("Lodur är ett nytt casino med nordiskt tema och över 5 600 spel. Nya spelare väljer mellan bonus för casino, live casino eller sport.",
  [("Licenshavare", "Northix Limited (C 110781, Malta)"), ("Svensk licens", "Nr 25Si2007, giltig t.o.m. 17 december 2030 enligt casinot"),
   ("Välkomsterbjudande casino", "100 % upp till 2 500 kr, 20x omsättning på bonus plus insättning"),
   ("Minsta insättning", "100 kr"), ("Betalmetoder", "Swish och Zimpler med flera"),
   ("Spelutbud", "Över 5 600 spel, varav cirka 4 200 slots"), ("Kundtjänst", "Telefon dygnet runt och e-post")],
  "Hämtat från lodur.se 15 december 2026.",
  [("Licens och säkerhet", f"<p>Lodur drivs av Northix Limited på Malta. Casinot anger svensk licens nr 25Si2007 som gäller till 17 december 2030. Lodur {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Nya spelare väljer ett erbjudande, alla med minsta insättning 100 kr och 60 dagars giltighet:</p><ul class=\"plain\"><li><strong>Casino:</strong> 100 % upp till 2 500 kr. Bonus plus insättning ska omsättas 20 gånger.</li><li><strong>Live casino:</strong> 125 % upp till 625 kr, samma omsättningskrav.</li><li><strong>Sport:</strong> 100 % upp till 1 000 kr.</li></ul><p><strong>Vår bedömning:</strong> Full casinobonus innebär 5 000 kr × 20 = 100 000 kr i omsättning, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 4 000 kr, mer än bonusen.</p>"),
   ("Insättning och uttag", "<p>Lodur visar Swish och Zimpler bland betalmetoderna. Minsta insättning är 100 kr. Lodur anger ingen uttagstid och skriver att uttag kan behöva kontrolleras innan de behandlas.</p>")],
  ["Svensk licens till 2030", "Över 5 600 spel", "Kundtjänst dygnet runt", "Separat bonus för live casino"],
  ["Hela casinobonusen kräver 100 000 kr i omsättning", "Ingen uttagstid angiven"],
  "Lodur passar dig som vill ha ett mycket stort spelutbud. Bonusen är stor men kräver mycket spel. Jämför på vår <a href=\"/\">topplista</a>."),
 [("Har Lodur svensk licens?", "Lodur drivs av Northix Limited och anger svensk licens nr 25Si2007, giltig till 17 december 2030."),
  ("Vilken välkomstbonus har Lodur?", "På casino 100 procent upp till 2 500 kr, där bonus plus insättning ska omsättas 20 gånger inom 60 dagar. Minsta insättning är 100 kr. Kontrollera aktuella villkor hos Lodur.")])


R["gogo-casino"] = ("GoGo Casino", "bonus, licens och villkor",
 "GoGo Casino recension: svensk licens till 2028, 100 % upp till 3 000 kr + 150 free spins efter 15x omsättning av insättningen. Livespel räknas inte.",
 body("GoGo Casino ingår i LeoVegas-koncernen och har casino, live casino och sport. Välkomstbonusen fungerar som hos systern Expekt: du omsätter först din insättning och får sedan bonusen.",
  [("Licenshavare", "Gazelle Co. Limited"), ("Svensk licens", "Ja, giltig t.o.m. 31 oktober 2028"),
   ("Välkomsterbjudande", "100 % upp till 3 000 kr + 150 free spins, efter 15x omsättning av insättningen"),
   ("Minsta insättning", "100 kr för bonusen"), ("Spel", "Casino, live casino och sport")],
  "Bonusvillkoren hämtade från gogocasino.com 15 december 2026. Licensen kontrollerad mot Spelinspektionens register.",
  [("Licens och säkerhet", f"<p>GoGo Casino drivs av Gazelle Co. Limited under svensk licens som gäller till 31 oktober 2028. GoGo {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt GoGos villkor:</p><ul class=\"plain\"><li>Gäller nya spelare bosatta i Sverige som registrerar sig från 12 november 2026 och väljer casinobonusen. Minsta första insättning är 100 kr.</li><li>Du omsätter först din insättning 15 gånger. Sedan kan du hämta 100 % av insättningen i bonus, högst 3 000 kr, och 150 free spins à 2 kr på Le Gift Grabber.</li><li>Du spelar med egna pengar och kan ta ut ditt saldo utan att förlora bonusen.</li><li>Omsättningen ska vara klar inom 60 dagar från första insättningen.</li><li>Slots räknas till 100 % utom en lista undantagna spel. Livespel räknas till 0 %, bordsspel och videopoker till 10 %.</li></ul><p><strong>Vår bedömning:</strong> Du låser inte in dina egna pengar, vilket är bra. Men för full bonus ska 3 000 kr omsättas 15 gånger, alltså 45 000 kr, vilket med 96 % återbetalning ger en förväntad förlust på ungefär 1 800 kr. Spelar du mest live casino räknas inget alls.</p>")],
  ["Svensk licens till 2028", "Du kan ta ut egna pengar utan att förlora bonusen", "15x är lägre än många andra", "150 free spins ingår"],
  ["Livespel räknas inte mot omsättningskravet", "Hela bonusen kräver 45 000 kr i omsättning", "Betalmetoder och uttagstid har vi inte kunnat kontrollera"],
  f"GoGo Casino passar dig som spelar slots och vill ha en stor bonus utan att låsa in dina egna pengar. GoGo {top(21)}."),
 [("Har GoGo Casino svensk licens?", "Ja. GoGo Casino drivs av Gazelle Co. Limited med svensk licens från Spelinspektionen, giltig till 31 oktober 2028."),
  ("Hur fungerar GoGo Casinos välkomstbonus?", "Du omsätter din första insättning 15 gånger inom 60 dagar och får sedan 100 procent av insättningen i bonus, högst 3 000 kr, plus 150 free spins à 2 kr. Minsta insättning är 100 kr. Livespel räknas inte. Kontrollera aktuella villkor hos GoGo.")])


R["jalla-casino"] = ("Jalla Casino", "bonus, licens och uttag",
 "Jalla Casino recension: svensk licens till 2028, pay and play med BankID, Swish och Trustly, 100 free spins på Pirots 5 med 20x omsättning på vinsterna.",
 body("Jalla Casino startade 2020 och ägs av Betsson Group. Det är ett pay and play-casino: du loggar in med BankID och betalar med Swish eller Trustly, utan vanlig registrering.",
  [("Licenshavare", "Auto Nordic Ltd"), ("Svensk licens", "Ja, nr 23Si2169, giltig t.o.m. 31 december 2028"),
   ("Välkomsterbjudande", "100 free spins på Pirots 5 vid första insättningen, vinsterna omsätts 20 gånger"),
   ("Minsta insättning", "200 kr för bonusen"), ("Betalning", "Swish och Trustly, inloggning med BankID"),
   ("Spel", "Runt 3 000 spel: slots, live casino och bordsspel")],
  "Uppgifterna hämtade från jallacasino.se 15 december 2026. Licensen kontrollerad mot Spelinspektionens register.",
  [("Licens och säkerhet", f"<p>Jalla Casino drivs av Auto Nordic Ltd på Malta under svensk licens nr 23Si2169, som gäller 1 januari 2024 till 31 december 2028. Jalla {SPELPAUS} Du kan sätta insättnings- och tidsgränser per dag, vecka och månad.</p>"),
   ("Välkomstbonusen", "<p>Enligt Jallas egen sida:</p><ul class=\"plain\"><li>100 free spins på Pirots 5 i samband med första insättningen.</li><li>Minsta insättning är 200 kr.</li><li>Vinsterna från spinnen ska omsättas 20 gånger.</li><li>Spinnen gäller i 60 dagar.</li></ul><p><strong>Vår bedömning:</strong> Ett enkelt erbjudande utan insättningsbonus. Kravet gäller bara vinsterna från spinnen, inte din insättning, så det du riskerar är litet. Värdet per spinn anges inte på sidan, så kontrollera det i villkoren innan du sätter in.</p>"),
   ("Insättning och uttag", "<p>Du betalar och tar ut med Swish eller Trustly. Jalla skriver att uttag i regel når ditt konto inom några minuter, men att en säkerhetskontroll kan göra att det tar längre tid.</p>"),
   ("Kundtjänst", "<p>Svensktalande kundtjänst via livechatt och e-post varje dag 07.45 till 02.00. Övrig tid svarar engelsktalande kundtjänst. Det finns också en app för iOS och Android.</p>")],
  ["Svensk licens till 2028", "Pay and play med BankID, Swish och Trustly", "Uttag i regel inom några minuter", "Omsättningskravet gäller bara spinnvinster"],
  ["Ingen insättningsbonus, bara free spins", "Värdet per free spin anges inte på sidan", "Svensk kundtjänst är inte öppen dygnet runt"],
  f"Jalla Casino passar dig som vill spela snabbt med BankID och Swish och inte bryr dig om stora bonusar. Jalla {top(22)}."),
 [("Har Jalla Casino svensk licens?", "Ja. Jalla Casino drivs av Auto Nordic Ltd med svensk licens nr 23Si2169 från Spelinspektionen, giltig till 31 december 2028."),
  ("Vilken välkomstbonus har Jalla Casino?", "100 free spins på Pirots 5 vid första insättningen på minst 200 kr. Vinsterna ska omsättas 20 gånger och spinnen gäller i 60 dagar. Kontrollera aktuella villkor hos Jalla."),
  ("Hur snabba är uttagen hos Jalla Casino?", "Enligt Jalla når uttag med Swish eller Trustly i regel ditt konto inom några minuter. En säkerhetskontroll kan göra att det tar längre.")])


def builders():
    return {f"/recensioner/{slug}/": (lambda s=slug: _review(s, R[s][0], R[s][1], R[s][2], R[s][3], R[s][4], **({"date": DATES[s]} if s in DATES else {}))) for slug in R}

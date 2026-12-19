# Recensioner, omgång 7 (19 dec 2026): casinon med svensk licens som saknade recension.
# Fakta från casinonas egna svenska sidor, villkor och hjälpcenter, lästa 18 december 2026.
# Licenserna jämförda med Spelinspektionens licensregister (licenser_data.py).
# Regel: det vi inte har kunnat läsa hos casinot, eller där casinots egna sidor säger olika, står som "Ej verifierad".
from reviews import _review
from reviews2 import body, SPELPAUS

DATE = "18 december 2026"
R = {}


def _lic(domain):
    return f'<a href="https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licensurl/?url={domain}">licensregistret</a>'


R["betsafe"] = ("Betsafe", "bonus, licens och uttag",
 "Betsafe recension: svensk licens till 2028, 100 free spins i Pirots 5 med 35x på vinsterna, Swish, Trustly och PayPal, minsta uttag 200 kr.",
 body("Betsafe har casino, live casino, odds och poker och ingår i samma koncern som Betsson och NordicBet. Betalmetoderna är många, även PayPal, och nya spelare får free spins i Pirots 5.",
  [("Licenshavare", "BS Nordic Ltd"), ("Svensk licens", "Ja, giltig 1 januari 2024 – 31 december 2028"),
   ("Välkomsterbjudande", "100 free spins i Pirots 5 à 2 kr. Insättning minst 200 kr och 200 kr omsatt i casinot först. 35x omsättning på vinsterna, 60 dagar"),
   ("Minsta insättning / uttag", "100 kr / 200 kr"),
   ("Maxinsats med bonus", "60 kr per spelomgång eller 5 kr per linje"),
   ("Betalmetoder", "Insättning: Swish, Trustly, Apple Pay, Google Pay, PayPal, Skrill, Neteller och Paysafecard. Uttag: Swish, Trustly, Apple Pay, Google Pay, PayPal, Visa och banköverföring"),
   ("Uttagstid enligt casinot", "Behandlas inom 24 timmar. Sedan e-plånböcker upp till 24 timmar, kort och bank 1–5 bankdagar. Ingen separat tid för Swish eller Trustly"),
   ("Kundtjänst", "Livechatt. Svensk kundtjänst alla dagar 07.45–02.00, annars på engelska")],
  f"Hämtat från Betsafes kampanjsida och villkor för casinobonusen (offers.betsafe.com), de allmänna villkoren och det svenska hjälpcentret (support.betsafe.com) {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('betsafe.com')}.",
  [("Licens och säkerhet", f"<p>Betsafe drivs av BS Nordic Ltd under svensk licens för onlinespel som gäller 1 januari 2024 till 31 december 2028. Betsafe {SPELPAUS} Betsafe, Betsson och NordicBet tillhör samma koncern, se <a href=\"/casinon-med-samma-agare/\">casinon med samma ägare</a>.</p>"),
   ("Välkomsterbjudandet", "<p>Enligt villkoren för casinobonusen {DATE} gäller detta för nya spelare:</p><ul class=\"plain\"><li>100 free spins i Pirots 5, värda 2 kr styck.</li><li>Du väljer casinobonusen vid första insättningen, som ska vara minst 200 kr.</li><li>Innan spinnen delas ut ska du ha spelat för 200 kr i casinot.</li><li>Vinster från spinnen ska omsättas 35 gånger inom 60 dagar.</li><li>Högsta insats med aktiv bonus är 60 kr per spelomgång eller 5 kr per linje.</li><li>Gör du uttag innan kravet är uppfyllt kan bonusen och vinsterna gå förlorade.</li></ul><p>Rubriken på samma sida visade 200 free spins, men villkorstexten anger 100. Vi utgår från villkoren.</p><p><strong>Vår bedömning:</strong> Spinnen är värda 200 kr. Vinner du till exempel 150 kr på dem ska du spela för 5 250 kr innan du kan ta ut, och med 96 % återbetalning är den teoretiska kostnaden för det ungefär 210 kr. Räkna själv i vår guide om <a href=\"/omsattningskrav/\">omsättningskrav</a>.</p>".replace("{DATE}", DATE)),
   ("Insättning och uttag", "<p>Enligt Betsafes svenska hjälpcenter sätter du in med Swish, Trustly, Apple Pay, Google Pay, PayPal, Skrill, Neteller eller Paysafecard. Uttag görs med Swish, Trustly, Apple Pay, Google Pay, PayPal, Visa eller banköverföring. Minsta insättning är 100 kr och minsta uttag 200 kr.</p><p>Uttag behandlas inom 24 timmar. Därefter tar det upp till 24 timmar till e-plånböcker och 1–5 bankdagar till kort och bankkonto. Hjälpcentret anger ingen separat tid för Swish eller Trustly, så räkna inte med uttag på minuter. PayPal-casinon jämför vi på <a href=\"/casino-med-paypal/\">casino med PayPal</a>.</p>"),
   ("Kundtjänst", "<p>Betsafe har livechatt. Enligt hjälpcentret svarar svensk kundtjänst alla dagar 07.45–02.00. Övrig tid svarar kundtjänsten på engelska.</p>")],
  ["Svensk licens till 2028", "Många betalmetoder, även PayPal och Apple Pay", "Svensk kundtjänst nästan hela dygnet", "Casino, odds och poker på samma konto"],
  ["Vinsterna från spinnen kräver 35x omsättning", "Uttag behandlas inom 24 timmar, inte minuter", "Minsta uttag 200 kr", "Kampanjsidan visade olika antal spinn"],
  "Betsafe passar dig som vill ha många betalmetoder och casino och odds på samma konto. Läs villkoren innan du tackar ja till spinnen. Vill du ha pengarna snabbt, jämför med <a href=\"/casino-med-snabba-uttag/\">casinon med snabba uttag</a>."),
 [("Har Betsafe svensk licens?", "Ja. Betsafe drivs av BS Nordic Ltd med svensk licens för onlinespel som gäller till 31 december 2028."),
  ("Vilket välkomsterbjudande har Betsafe?", "Enligt villkoren 100 free spins i Pirots 5 à 2 kr för nya spelare. Första insättningen ska vara minst 200 kr och du ska spela för 200 kr i casinot innan spinnen delas ut. Vinsterna ska omsättas 35 gånger inom 60 dagar. Kontrollera aktuella villkor hos Betsafe."),
  ("Hur lång tid tar uttag hos Betsafe?", "Enligt Betsafes hjälpcenter behandlas uttag inom 24 timmar. Sedan tar e-plånböcker upp till 24 timmar och kort eller bank 1–5 bankdagar. Minsta uttag är 200 kr."),
  ("Har Betsafe PayPal?", "Ja. Enligt Betsafes hjälpcenter kan du både sätta in och ta ut med PayPal.")])

R["casino-epic"] = ("Casino Epic", "free spins, licens och uttag",
 "Casino Epic recension: drivs av Paf med svensk licens till 2030. 200 free spins i Sweet Bonanza vid insättning från 200 kr, 35x på vinsterna. Swish och Trustly.",
 body("Casino Epic drivs av PAF MT Limited, samma bolag som står bakom Svajpa och 1X2. Du betalar med Swish eller Trustly, och nya spelare får free spins i Sweet Bonanza vid första insättningen.",
  [("Licenshavare", "PAF MT Limited (Paf)"), ("Svensk licens", "Ja, nr 24Si2074, giltig 3 februari 2025 – 2 februari 2030"),
   ("Välkomsterbjudande", "200 free spins i Sweet Bonanza à 2 kr. 35x omsättning på vinsterna, 60 dagar"),
   ("Bonusinsättning", "Minst 200 kr"),
   ("Maxinsats med bonus", "50 kr per spel"),
   ("Betalmetoder", "Swish och Trustly"),
   ("Minsta insättning / uttag", "Ej verifierade: anges inte på de sidor vi har läst"),
   ("Uttagstid enligt casinot", "Banköverföring via Trustly 1–2 bankdagar. Tid för Swish ej verifierad"),
   ("Kundtjänst", "Livechatt")],
  f"Hämtat från casinoepic.se, dess bonusvillkor (casinoepic.se/bonus-info) och casinosida {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('casinoepic.se')}.",
  [("Licens och säkerhet", f"<p>Casino Epic drivs av PAF MT Limited, som ägs av Paf. Licensen gäller onlinespel från 3 februari 2025 till 2 februari 2030, och samma licens används av <a href=\"/recensioner/svajpa/\">Svajpa</a> och <a href=\"/recensioner/1x2/\">1X2</a>. Casino Epic {SPELPAUS}</p>"),
   ("Välkomsterbjudandet", "<p>Enligt Casino Epics bonusvillkor:</p><ul class=\"plain\"><li>200 free spins i Sweet Bonanza, värda 2 kr styck, när du sätter in minst 200 kr.</li><li>Vinsterna från spinnen ska omsättas 35 gånger. Slots räknas till 100 %, bordsspel och live casino till 10 %.</li><li>Högsta insats med bonuspengar är 50 kr.</li><li>Erbjudandet kan tas inom 365 dagar efter registreringen, och bonusen ska vara klar inom 60 dagar från första insättningen.</li><li>Gäller bara nya kunder som inte har haft konto hos PAF MT Limited tidigare. Har du spelat hos Svajpa eller 1X2 gäller det alltså troligen inte dig.</li><li>Gör du ett uttag nollställs bonussaldot.</li></ul><p><strong>Vår bedömning:</strong> Spinnen är värda 400 kr. Vinner du 300 kr på dem ska du spela för 10 500 kr innan du kan ta ut, med en teoretisk kostnad på ungefär 420 kr vid 96 % återbetalning. Räkna själv i vår guide om <a href=\"/omsattningskrav/\">omsättningskrav</a>.</p>"),
   ("Insättning och uttag", "<p>Casino Epic tar emot insättningar med Swish och Trustly, och startsidan lovar snabba uttag med båda. Den enda uttagstid casinot anger är för banköverföring via Trustly, som tar 1–2 bankdagar. Någon tid för Swish-uttag har vi inte hittat, och inte heller minsta insättning eller uttag utanför bonusen.</p>")],
  ["Drivs av Paf, med svensk licens till 2030", "Swish och Trustly", "Bonusen är free spins, inte bonuspengar på insättningen"],
  ["35x omsättning på vinsterna från spinnen", "Insättning minst 200 kr för bonusen", "Gäller inte dig som har spelat hos Svajpa eller 1X2", "Uttagstid för Swish anges inte"],
  "Casino Epic passar dig som gillar Sweet Bonanza och vill betala med Swish. Läs villkoren innan du tackar ja till spinnen. Se också fler casinon med <a href=\"/free-spins/\">free spins</a>."),
 [("Har Casino Epic svensk licens?", "Ja. Casino Epic drivs av PAF MT Limited med svensk licens som gäller till 2 februari 2030."),
  ("Vem äger Casino Epic?", "Casino Epic drivs av PAF MT Limited, som ägs av Paf. Samma bolag driver Svajpa och 1X2."),
  ("Vilket välkomsterbjudande har Casino Epic?", "200 free spins i Sweet Bonanza à 2 kr när du sätter in minst 200 kr. Vinsterna ska omsättas 35 gånger och bonusen ska vara klar inom 60 dagar. Kontrollera aktuella villkor hos Casino Epic."),
  ("Vilka betalmetoder har Casino Epic?", "Swish och Trustly.")])

R["chanz"] = ("Chanz", "bonus, licens och villkor",
 "Chanz recension: svensk licens till 2029, 100 % upp till 1 000 kr med 35x på bonusen och högst 5 000 kr i uttag från bonusen. Insättningar ska omsättas före första uttaget.",
 body("Chanz är ett casino från Dreambox Games med svensk licens. Nya spelare får en insättningsbonus på första insättningen. Flera villkor är viktiga att känna till innan du spelar, bland annat ett tak för hur mycket du kan ta ut från bonusen.",
  [("Licenshavare", "Dreambox Games OÜ"), ("Svensk licens", "Ja, giltig 18 januari 2024 – 17 januari 2029"),
   ("Välkomstbonus", "100 % upp till 1 000 kr, minst 100 kr. 35x omsättning på bonusen inom 60 dagar"),
   ("Maxinsats med bonus", "20 kr per spel. Bara spelautomater räknas"),
   ("Högsta uttag från bonusen", "5 000 kr. Vinster över det förverkas"),
   ("Betalmetoder", "Ej verifierade: casinot visar ingen lista utan inloggning"),
   ("Uttagsvillkor", "Summan av dina insättningar ska vara omsatt före första uttaget. Uttagsavgifter kan tas ut"),
   ("Uttagstid enligt casinot", "Ej verifierad"),
   ("Kundtjänst", "Chatt")],
  f"Hämtat från casino.chanz.com/sv, villkoren för välkomstbonusen, de allmänna bonusvillkoren och de allmänna reglerna {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('chanz.com')}.",
  [("Licens och säkerhet", f"<p>Chanz drivs av Dreambox Games OÜ under svensk licens för onlinespel som gäller 18 januari 2024 till 17 januari 2029. Chanz {SPELPAUS}</p>"),
   ("Välkomstbonusen", "<p>Enligt villkoren för välkomstbonusen på Chanz svenska sida:</p><ul class=\"plain\"><li>100 % upp till 1 000 kr på första insättningen, minst 100 kr. Bonusen aktiveras i bonussektionen.</li><li>Bonusbeloppet ska omsättas minst 35 gånger inom 60 dagar.</li><li>Bara spelautomater räknas, och högsta insats är 20 kr medan kravet gäller.</li><li>Du kan ta ut högst 5 000 kr från bonusen. Vinster över det förverkas.</li></ul><p>De allmänna bonusvillkoren anger 200 kr och 30 dagar \"om inget annat anges\". För välkomstbonusen gäller kampanjens egna villkor ovan.</p><p><strong>Vår bedömning:</strong> 35x på bara bonusen är vanligt, men taket på 5 000 kr begränsar vad du kan vinna med bonusen. Full bonus på 1 000 kr ger 35 000 kr i omsättning och en teoretisk kostnad på ungefär 1 400 kr vid 96 % återbetalning, mer än bonusen. Räkna själv i vår guide om <a href=\"/omsattningskrav/\">omsättningskrav</a>.</p>"),
   ("Insättning och uttag", "<p>Enligt Chanz allmänna regler ska pengarna komma från ett konto eller betalkort i ditt eget namn, och uttag går tillbaka till samma ägare. Innan ditt första uttag ska summan av alla dina insättningar ha omsatts minst en gång. Sätter du in 500 kr måste du alltså spela för 500 kr innan du kan ta ut.</p><p>Reglerna tillåter också att casinot tar ut administrativa avgifter för uttag, men vi har inte hittat några belopp. Vilka betalmetoder som finns och hur lång tid uttag tar har vi inte kunnat läsa utan inloggning.</p>")],
  ["Svensk licens till 2029", "Bonusen ges på första insättningen från 100 kr", "Chatt med kundtjänst"],
  ["Högst 5 000 kr kan tas ut från bonusen", "Insättningar ska omsättas innan första uttaget", "Uttagsavgifter kan tas ut", "Betalmetoder och uttagstid inte verifierade"],
  "Chanz kan passa dig som spelar slots och vill ha en insättningsbonus, men läs villkoren noga. Taket för uttag från bonusen och kravet att omsätta insättningen gör det svårare att ta ut pengar. Jämför med <a href=\"/casino-utan-omsattningskrav/\">casinon utan omsättningskrav</a>."),
 [("Har Chanz svensk licens?", "Ja. Chanz drivs av Dreambox Games OÜ med svensk licens för onlinespel som gäller till 17 januari 2029."),
  ("Vilken välkomstbonus har Chanz?", "100 procent upp till 1 000 kr på första insättningen, minst 100 kr. Bonusen ska omsättas 35 gånger inom 60 dagar, högsta insats är 20 kr och du kan ta ut högst 5 000 kr från bonusen. Kontrollera aktuella villkor hos Chanz."),
  ("Kan jag ta ut min insättning direkt hos Chanz?", "Nej. Enligt Chanz regler ska summan av dina insättningar vara omsatt innan ditt första uttag.")])


def _suprplay(name, other, mail):
    return (f"{name} drivs av SuprPlay Limited, som också driver <a href=\"/recensioner/{other[1]}/\">{other[0]}</a>. De två casinona har gemensamma svenska villkor. "
            f"Vi har inte kunnat läsa välkomsterbjudande, betalmetoder eller uttagstider utan inloggning, och redovisar därför bara det som står i villkoren.",
            [("Licenshavare", "SuprPlay Limited"), ("Svensk licens", "Ja, giltig 6 mars 2024 – 5 mars 2029"),
             ("Välkomsterbjudande", "Ej verifierat: inga villkor att läsa utan inloggning"),
             ("Betalmetoder", "Ej verifierade"),
             ("Uttag", "Till samma metod som insättningen, när det går"),
             ("Avgifter", "Villkoren tillåter insättningsavgifter. Belopp ej verifierade"),
             ("Uttagstid enligt casinot", "Ej verifierad"),
             ("Kundtjänst", f"Livechatt dygnet runt, e-post {mail}")])


_n, _f = _suprplay("Duelz", ("NYspins", "nyspins"), "support-sv@duelz.com")
R["duelz"] = ("Duelz", "licens och villkor",
 "Duelz recension: drivs av SuprPlay Limited med svensk licens till 2029. Livechatt dygnet runt. Bonus, betalmetoder och uttagstid har vi inte kunnat verifiera.",
 body(_n, _f,
  f"Hämtat från duelz.com/sv och SuprPlays gemensamma svenska villkor för Duelz och NYspins {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('duelz.com')}.",
  [("Licens och säkerhet", f"<p>Duelz drivs av SuprPlay Limited under svensk licens för onlinespel som gäller 6 mars 2024 till 5 mars 2029. Samma bolag driver <a href=\"/recensioner/nyspins/\">NYspins</a>. Duelz {SPELPAUS}</p>"),
   ("Det här säger villkoren", "<p>Duelz och NYspins har gemensamma allmänna villkor för svenska spelare. De viktigaste punkterna för dig som spelare:</p><ul class=\"plain\"><li>Uttag görs om möjligt till samma metod som du satte in med.</li><li>Casinot får ta ut fastställda avgifter för insättningar. Vi har inte hittat någon lista över avgifterna.</li><li>Kundtjänsten har livechatt som är öppen dygnet runt alla dagar.</li></ul>"),
   ("Det vi inte har kunnat verifiera", "<p>Välkomsterbjudande, betalmetoder, minsta insättning och uttagstider visas inte på de sidor som går att läsa utan konto. Vi skriver därför \"Ej verifierad\" i stället för att gissa. Kontrollera villkoren hos Duelz innan du sätter in, och läs om <a href=\"/omsattningskrav/\">omsättningskrav</a> om du erbjuds en bonus.</p>")],
  ["Svensk licens till 2029", "Livechatt dygnet runt", "Uttag till samma metod som insättningen"],
  ["Bonus, betalmetoder och uttagstid inte verifierade", "Villkoren tillåter insättningsavgifter"],
  "Vi har för lite verifierad information för att kunna rekommendera Duelz framför andra casinon. Jämför med casinona på vår <a href=\"/\">topplista</a>, där vi har läst villkoren."),
 [("Har Duelz svensk licens?", "Ja. Duelz drivs av SuprPlay Limited med svensk licens för onlinespel som gäller till 5 mars 2029."),
  ("Vem äger Duelz?", "Duelz drivs av SuprPlay Limited, som också driver NYspins."),
  ("Har Duelz någon välkomstbonus?", "Det har vi inte kunnat verifiera. Erbjudandet och villkoren visas inte utan inloggning.")])

_n, _f = _suprplay("NYspins", ("Duelz", "duelz"), "support-se@nyspins.com")
R["nyspins"] = ("NYspins", "licens och villkor",
 "NYspins recension: drivs av SuprPlay Limited med svensk licens till 2029, samma villkor som Duelz. Bonus, betalmetoder och uttagstid har vi inte kunnat verifiera.",
 body(_n, _f,
  f"Hämtat från nyspins.com/sv och SuprPlays gemensamma svenska villkor för NYspins och Duelz {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('nyspins.com')}.",
  [("Licens och säkerhet", f"<p>NYspins drivs av SuprPlay Limited under svensk licens för onlinespel som gäller 6 mars 2024 till 5 mars 2029. Samma bolag driver <a href=\"/recensioner/duelz/\">Duelz</a>. NYspins {SPELPAUS}</p>"),
   ("Det här säger villkoren", "<p>NYspins och Duelz har gemensamma allmänna villkor för svenska spelare:</p><ul class=\"plain\"><li>Uttag görs om möjligt till samma metod som du satte in med.</li><li>Casinot får ta ut fastställda avgifter för insättningar. Någon lista över avgifterna har vi inte hittat.</li><li>Livechatten är öppen dygnet runt alla dagar, och du når kundtjänsten på support-se@nyspins.com.</li></ul>"),
   ("Det vi inte har kunnat verifiera", "<p>Välkomsterbjudande, betalmetoder, minsta insättning och uttagstider visas inte på de sidor som går att läsa utan konto. Därför står de som \"Ej verifierad\". Kontrollera villkoren hos NYspins innan du sätter in, och läs om <a href=\"/omsattningskrav/\">omsättningskrav</a> om du erbjuds en bonus.</p>")],
  ["Svensk licens till 2029", "Livechatt dygnet runt", "Uttag till samma metod som insättningen"],
  ["Bonus, betalmetoder och uttagstid inte verifierade", "Villkoren tillåter insättningsavgifter"],
  "Vi har för lite verifierad information för att kunna rekommendera NYspins framför andra casinon. Jämför med casinona på vår <a href=\"/\">topplista</a>, där vi har läst villkoren."),
 [("Har NYspins svensk licens?", "Ja. NYspins drivs av SuprPlay Limited med svensk licens för onlinespel som gäller till 5 mars 2029."),
  ("Vem äger NYspins?", "NYspins drivs av SuprPlay Limited, som också driver Duelz. De två casinona har gemensamma svenska villkor."),
  ("Har NYspins någon välkomstbonus?", "Det har vi inte kunnat verifiera. Erbjudandet och villkoren visas inte utan inloggning.")])

R["ninja-casino"] = ("Ninja Casino", "licens och insättning",
 "Ninja Casino recension: svensk licens till 2029, insättning med Swish eller Zimpler från 100 kr och bekräftelse med Mobilt BankID. Bonus och uttagstid ej verifierade.",
 body("Ninja Casino drivs av Enlabs Nordics, som också har bland andra Nano Casino och Boost Casino. Du sätter in med Swish eller Zimpler och bekräftar med Mobilt BankID.",
  [("Licenshavare", "Enlabs Nordics OÜ"), ("Svensk licens", "Ja, giltig 28 maj 2024 – 27 maj 2029"),
   ("Insättning", "Swish eller Zimpler, bekräftas med Mobilt BankID"),
   ("Minsta insättning", "100 kr"),
   ("Välkomsterbjudande", "Ej verifierat"),
   ("Uttagstid enligt casinot", "Ej verifierad"),
   ("Kundtjänst", "Ej verifierad")],
  f"Hämtat från ninjacasino.se {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('ninjacasino.se')}.",
  [("Licens och säkerhet", f"<p>Ninja Casino drivs av Enlabs Nordics OÜ under svensk licens för onlinespel som gäller 28 maj 2024 till 27 maj 2029. Samma bolag har licens för bland andra Nano Casino, Boost Casino, Optibet och Superbet, se <a href=\"/casinon-med-samma-agare/\">casinon med samma ägare</a>. Ninja Casino {SPELPAUS}</p>"),
   ("Insättning", "<p>Enligt Ninja Casinos startsida väljer du Swish eller Zimpler, och du bekräftar insättningen med Mobilt BankID. Minsta insättning är 100 kr. Läs mer om betaltjänsten i vår guide om <a href=\"/casino-med-zimpler/\">casino med Zimpler</a>.</p>"),
   ("Det vi inte har kunnat verifiera", "<p>Uttagsmetoder, uttagstider, minsta uttag, välkomsterbjudande och kundtjänstens öppettider står inte på de sidor vi har läst. Vi skriver därför \"Ej verifierad\" i stället för att gissa. Kontrollera villkoren hos Ninja Casino innan du sätter in.</p>")],
  ["Svensk licens till 2029", "Swish och Zimpler med Mobilt BankID", "Minsta insättning 100 kr"],
  ["Uttagstid inte verifierad", "Bonus och kundtjänst inte verifierade"],
  "Ninja Casino är enkelt att sätta in pengar hos med Swish eller Zimpler, men vi har inte kunnat verifiera hur uttagen fungerar. Vill du veta hur snabbt du får ut pengarna, jämför med <a href=\"/casino-med-snabba-uttag/\">casinon med snabba uttag</a>."),
 [("Har Ninja Casino svensk licens?", "Ja. Ninja Casino drivs av Enlabs Nordics OÜ med svensk licens för onlinespel som gäller till 27 maj 2029."),
  ("Hur sätter jag in pengar hos Ninja Casino?", "Med Swish eller Zimpler. Du bekräftar insättningen med Mobilt BankID och minsta insättning är 100 kr."),
  ("Har Ninja Casino någon välkomstbonus?", "Det har vi inte kunnat verifiera på de sidor vi har läst.")])

R["yeti-casino"] = ("Yeti Casino", "licens och kundtjänst",
 "Yeti Casino recension: drivs av L&L Europe Limited med svensk licens till 2028. Kundtjänst på svenskt telefonnummer. Bonus och betalmetoder har vi inte kunnat verifiera.",
 body("Yeti Casino drivs av L&L Europe Limited, som också har bland andra Hyper Casino, Fun Casino och No Bonus Casino. Vi har bara kunnat verifiera licens och kundtjänst, och redovisar det vi inte har kunnat kontrollera.",
  [("Licenshavare", "L&L Europe Limited"), ("Svensk licens", "Ja, giltig 1 januari 2024 – 31 december 2028"),
   ("Välkomsterbjudande", "Ej verifierat: villkor saknas"),
   ("Betalmetoder", "Ej verifierade"),
   ("Uttagstid enligt casinot", "Ej verifierad"),
   ("Kundtjänst", "Livechatt, e-post support@yeticasino.com och telefon +46 10 750 2791")],
  f"Hämtat från yeticasino.com/sv och sidan Om oss {DATE}. Licensen kontrollerad i Spelinspektionens {_lic('yeticasino.com')}.",
  [("Licens och säkerhet", f"<p>Yeti Casino drivs av L&amp;L Europe Limited under svensk licens för onlinespel som gäller 1 januari 2024 till 31 december 2028. Samma bolag har licens för bland andra Casino Casino, Hyper Casino, Fun Casino och No Bonus Casino, se <a href=\"/casinon-med-samma-agare/\">casinon med samma ägare</a>. Yeti Casino {SPELPAUS}</p>"),
   ("Bonus", "<p>En del spelsidor hos Yeti Casino nämner en bonus på 1 000 kr i sidtiteln, men vi har inte hittat några svenska bonusvillkor till den. Därför skriver vi inte ut något erbjudande. Läs alltid villkoren och omsättningskravet innan du tackar ja till en bonus, se vår guide om <a href=\"/omsattningskrav/\">omsättningskrav</a>.</p>"),
   ("Kundtjänst", "<p>Enligt sidan Om oss når du kundtjänsten på telefon +46 10 750 2791 eller e-post support@yeticasino.com. Det finns också livechatt. Öppettiderna anges inte.</p>"),
   ("Det vi inte har kunnat verifiera", "<p>Betalmetoder, minsta insättning, uttagstider och bonusvillkor står inte på de sidor vi har läst. Kontrollera dem hos Yeti Casino innan du sätter in.</p>")],
  ["Svensk licens till 2028", "Kundtjänst med svenskt telefonnummer", "Livechatt och e-post"],
  ["Bonusvillkor saknas", "Betalmetoder och uttagstid inte verifierade"],
  "Vi har för lite verifierad information för att kunna rekommendera Yeti Casino framför andra casinon. Jämför med casinona på vår <a href=\"/\">topplista</a>, där vi har läst villkoren."),
 [("Har Yeti Casino svensk licens?", "Ja. Yeti Casino drivs av L&L Europe Limited med svensk licens för onlinespel som gäller till 31 december 2028."),
  ("Hur når jag Yeti Casinos kundtjänst?", "På telefon +46 10 750 2791, e-post support@yeticasino.com eller livechatt."),
  ("Har Yeti Casino någon välkomstbonus?", "Vi har inte hittat några svenska bonusvillkor och skriver därför inte ut något erbjudande.")])


def builders():
    return {f"/recensioner/{slug}/": (lambda s=slug: _review(s, R[s][0], R[s][1], R[s][2], R[s][3], R[s][4], DATE)) for slug in R}

# Bygger /casino-utan-konto/ och /casino-bankid/.
# Bara casinon med svensk licens, och bara uppgifter vi har sett på casinots egen sajt eller i vår recension.
import html

from common import page, YEAR
from listor import links, table, pays

e = html.escape
UPDATED = "17 december 2026"

# Casinon där du loggar in med BankID och spelar utan vanlig registrering (Pay N Play).
# Källa: casinots egen sajt (kontrollerat 15–17 dec 2026) och våra recensioner.
UTAN_KONTO = [
    ("Otto Casino", "BankID skapar kontot åt dig, inget formulär. 10 free spins utan insättning (1x omsättning)."),
    ("Snurr Casino", "BankID, kontot skapas direkt. Ingen välkomstbonus. Uttag med Swish direkt."),
    ("Jalla Casino", "Pay and play: BankID och Swish eller Trustly, inget registreringsformulär."),
    ("Hajper", "Casinot beskriver sig som Pay and Play: kontot skapas via BankID."),
    ("Snabbare", "Du loggar in med BankID, sätter in med Swish eller Trustly och spelar direkt enligt casinot."),
    ("Pronto Casino", "Sätt in med Swish eller Trustly och BankID, hämta saldot med BankID. Uttag normalt inom fem minuter enligt casinot."),
    ("Happy Casino", "Pay N Play: logga in med BankID och sätt in med Swish eller Trustly, inget registreringsformulär."),
]

# Casinon som visar inloggning eller registrering med BankID på sin sajt (startsidor 15 dec 2026)
# eller enligt vår recension (16–17 dec 2026).
BANKID = sorted([
    "Lucky Casino", "Expekt", "Casinostugan", "Maria Casino", "Paf", "Hajper", "Snabbare", "ComeOn",
    "Speedy Casino", "Cherry Casino", "Otto Casino", "FunkySpins", "Reviant", "Lodur",
    "Bingo.com", "Casinolinjen", "Golden Bull", "Jalla Casino", "Jubla", "One Rush", "Snurr Casino",
    "Storspelare", "Svajpa", "Wunderino", "Pronto Casino", "Vera&John", "Happy Casino", "LeoVegas",
], key=str.lower)
UTAN_KONTO_NAMN = {n for n, _ in UTAN_KONTO}


def lista_utan_konto():
    rows = [(e(n), e(t), e(pays(n) or "Se casinots sajt"), links(n)) for n, t in UTAN_KONTO]
    note = (f"{len(rows)} casinon med svensk licens där vi har sett att du kommer igång med BankID utan att fylla i formulär. "
            f"Kontrollerat på casinonas egna sajter 15–17 december 2026. Vi fyller på när vi har kontrollerat fler.")
    return table(["Casino", "Så fungerar det", "Betalmetoder", ""], rows, note)


def lista_bankid():
    rows = [(e(n), "Ja, konto skapas automatiskt" if n in UTAN_KONTO_NAMN else "Ja", e(pays(n) or "Se casinots sajt"), links(n))
            for n in BANKID]
    note = (f"{len(rows)} casinon med svensk licens som visar BankID på sin sajt eller där vi har sett det i vår granskning, "
            f"december 2026. Listan är inte komplett: nästan alla svenska casinon använder BankID, men vi listar bara det vi har kontrollerat.")
    return table(["Casino", "BankID", "Betalmetoder", ""], rows, note)


def build_utan_konto():
    body = f'''
<p>På ett casino utan konto loggar du in med BankID och kan sätta in och spela direkt, utan att fylla i ett registreringsformulär. Det kallas ofta Pay N Play eller casino utan registrering. Du slipper fylla i formulär, men BankID skapar ett konto åt dig automatiskt, med uppgifterna från BankID och din bank.</p>

<h2>Casinon utan konto med svensk licens</h2>
<p>Här är casinona där vi själva har sett att du kommer igång direkt med BankID. Alla har licens från Spelinspektionen.</p>
{lista_utan_konto()}

<h2>Så fungerar casino utan konto</h2>
<ul class="plain">
<li><strong>Logga in med BankID.</strong> Casinot hämtar namn, personnummer och adress, och kontrollerar att du är över 18 år och inte avstängd via Spelpaus.</li>
<li><strong>Sätt in pengar.</strong> Oftast med Swish eller Trustly direkt från banken. Hos vissa casinon görs inloggning och första insättning i samma steg.</li>
<li><strong>Sätt dina spelgränser.</strong> Alla casinon med svensk licens måste be dig ange gränser för insättningar innan du spelar.</li>
<li><strong>Ta ut vinster.</strong> Pengarna går tillbaka till det bankkonto du satte in från. Med Swish kan uttaget gå på några minuter. Jämför i vår guide om <a href="/casino-med-snabba-uttag/">snabba uttag</a>.</li>
</ul>

<h2>Fördelar och nackdelar</h2>
<p><strong>Fördelar:</strong> du kommer igång på någon minut, du behöver inget lösenord, och eftersom BankID redan har bekräftat vem du är behöver du sällan skicka in ID-handlingar innan uttag.</p>
<p><strong>Nackdelar:</strong> det är lätt att komma igång, och därför också lätt att spela mer än man tänkt. Bestäm en budget innan du loggar in, och använd spelgränserna. Kontoinställningar som gränser och spelhistorik finns kvar även om du aldrig skapade ett konto med formulär.</p>

<h2>Bonus på casino utan konto</h2>
<p>Casinon utan konto får ge välkomstbonus precis som andra svenska casinon, men bara första gången du spelar hos dem. Flera av dem har i stället valt bort bonusen helt. Läs mer om <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a> och <a href="/free-spins/">free spins</a>.</p>

<h2>BankID, Swish och Trustly</h2>
<p>Nästan alla svenska casinon använder BankID för att logga in, även de som har vanlig registrering. Se alla casinon vi har kontrollerat på sidan <a href="/casino-bankid/">casino med BankID</a>. Vill du betala med en viss metod, se <a href="/casino-med-swish/">casino med Swish</a> och <a href="/casino-med-trustly/">casino med Trustly</a>.</p>
'''
    faq = [
        ("Vad är ett casino utan konto?",
         "Ett casino där du loggar in med BankID och kan spela direkt, utan registreringsformulär. Kallas ofta casino utan registrering. Du slipper fylla i formulär, men BankID skapar ett konto åt dig automatiskt."),
        ("Finns det casinon utan konto och utan omsättningskrav?",
         "Ja. Snurr Casino har ingen välkomstbonus alls och därmed inga omsättningskrav. Otto Casino har free spins utan insättning med bara 1x omsättning på vinsterna."),
        ("Är casino utan konto lagligt i Sverige?",
         "Ja, om casinot har licens från Spelinspektionen. Alla casinon på den här sidan har svensk licens och är anslutna till Spelpaus."),
        ("Måste jag skicka in ID-handlingar?",
         "Oftast inte, eftersom BankID redan har bekräftat vem du är. Casinot kan ändå be om mer underlag, till exempel om var pengarna kommer ifrån vid större insättningar."),
        ("Hur snabbt får jag ut pengar?",
         "Det beror på casinot och betalmetoden. Med Swish kan uttag gå på några minuter. Snurr Casino betalar enligt sina villkor ut direkt med Swish."),
    ]
    return page("/casino-utan-konto/",
                f"Casino utan konto {YEAR} – spela direkt med BankID | GoToCasino.se",
                "Casino utan konto (Pay N Play): casinon med svensk licens där du loggar in med BankID och spelar direkt. BankID skapar kontot åt dig, utan formulär.",
                f"Casino utan konto {YEAR}", f"Casino utan konto {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino utan konto", "/casino-utan-konto/")])


def build_bankid():
    body = f'''
<p>BankID är det vanligaste sättet att logga in på ett svenskt casino. Du identifierar dig med appen i mobilen, och casinot får direkt veta vem du är och att du är över 18 år. Här är casinona med svensk licens där vi har kontrollerat att BankID används.</p>

<h2>Casinon med BankID</h2>
{lista_bankid()}

<h2>Därför använder svenska casinon BankID</h2>
<p>Ett casino med svensk licens måste kontrollera vem du är, att du är minst 18 år och att du inte har stängt av dig via Spelpaus. Med BankID går det på några sekunder. Därför har i stort sett alla svenska casinon BankID, medan casinon utan svensk licens ofta saknar det.</p>

<h2>BankID med eller utan formulär</h2>
<p>Hos vissa casinon räcker BankID: kontot skapas automatiskt och du kan sätta in direkt. Det kallas casino utan konto eller Pay N Play. Hos andra loggar du in med BankID men fyller också i e-post och telefonnummer första gången. Se vilka som skapar kontot automatiskt på sidan <a href="/casino-utan-konto/">casino utan konto</a>.</p>

<h2>Så kommer du igång</h2>
<ul class="plain">
<li><strong>Välj ett casino med svensk licens.</strong> Kontrollera licensen i Spelinspektionens licensregister om du är osäker.</li>
<li><strong>Logga in med BankID.</strong> Öppna appen och godkänn inloggningen.</li>
<li><strong>Sätt gränser och sätt in pengar.</strong> Du måste ange insättningsgränser innan du spelar. Insättningar görs oftast med <a href="/casino-med-swish/">Swish</a> eller <a href="/casino-med-trustly/">Trustly</a>.</li>
<li><strong>Ta ut vinster.</strong> Uttaget går till ditt bankkonto. Se vilka som är snabbast i guiden om <a href="/casino-med-snabba-uttag/">snabba uttag</a>.</li>
</ul>

<h2>Är det säkert?</h2>
<p>BankID är samma inloggning som du använder hos banken och myndigheter. Godkänn bara en inloggning som du själv har startat, och lämna aldrig ut dina BankID-uppgifter till någon som ringer eller skriver till dig. Vinster hos casinon med svensk licens är skattefria, läs mer om <a href="/casino-skatt/">casino och skatt</a>.</p>
'''
    faq = [
        ("Vilka casinon har BankID?",
         f"Nästan alla casinon med svensk licens. På den här sidan listar vi {len(BANKID)} som vi själva har kontrollerat, bland annat Lucky Casino, Paf, Speedy Casino och Otto Casino."),
        ("Kan jag spela casino utan BankID?",
         "Ja, en del svenska casinon tillåter också registrering med e-post och ID-handlingar, men de flesta använder BankID. Casinon utan svensk licens saknar oftast BankID, och dem bör du undvika."),
        ("Vad är skillnaden mellan casino med BankID och casino utan konto?",
         "Hos ett casino utan konto räcker BankID för att komma igång, och kontot skapas automatiskt. Hos andra casinon loggar du in med BankID men fyller också i några uppgifter första gången."),
        ("Behöver jag skicka in ID-handlingar om jag har BankID?",
         "Oftast inte. Casinot kan ändå be om underlag, till exempel om var pengarna kommer ifrån vid större insättningar."),
    ]
    return page("/casino-bankid/",
                f"Casino med BankID {YEAR} – logga in snabbt och säkert | GoToCasino.se",
                "Casino med BankID: casinon med svensk licens där du loggar in med BankID, vilka som skapar kontot automatiskt och hur du kommer igång.",
                f"Casino med BankID {YEAR}", f"Casino med BankID {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med BankID", "/casino-bankid/")])


# Minsta insättning enligt faktatabellen i våra recensioner (kontrollerat mot casinonas sajter 15–17 dec 2026).
# namn: (minsta insättning, minsta uttag eller "")
LAG_INSATTNING = {
    "1X2": ("100 kr", "200 kr"), "BetMGM": ("100 kr", ""), "Casinolinjen": ("100 kr", "100 kr"),
    "Cherry Casino": ("100 kr", ""), "ComeOn": ("100 kr", "100 kr"), "Kungaslottet": ("100 kr", ""),
    "Lodur": ("100 kr", ""), "Lucky Casino": ("100 kr", ""), "Mega Riches": ("100 kr", ""),
    "Mr Vegas": ("100 kr", "200 kr"), "Paf": ("100 kr", "200 kr"), "Snabbare": ("100 kr", ""),
    "Spelklubben": ("100 kr", ""), "Svajpa": ("100 kr", "200 kr"), "Wunderino": ("100 kr", ""),
    "Pronto Casino": ("50 kr", ""), "Vera&John": ("100 kr", "100 kr"),
    "Happy Casino": ("100 kr", "100 kr"), "Bet365": ("50 kr", "50 kr"), "Mega Fortune": ("100 kr", ""), "Mr Green": ("50 kr", ""),
}

# Zimpler enligt casinots sajt eller vår recension (december 2026).
# (casino, Zimpler enligt casinot, uttagstid med Zimpler enligt casinot, minsta uttag) – från recensionernas faktatabeller, dec 2026.
ZIMPLER = [
    ("1X2", "Visas på sajten bredvid Swish, Trustly och Apple Pay", "Bankuttag direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars 1 bankdag", "200 kr"),
    ("Lodur", "Insättning och uttag, bredvid Swish, Trustly, kort och banköverföring", "Upp till 72 timmar", "200 kr"),
    ("One Rush", "Insättning och uttag, bredvid Swish och Trustly. Inga avgifter", "Villkoren: behandlas inom 72 timmar, senast 5 bankdagar", "Visas i kassan"),
    ("Snurr Casino", "Insättning och uttag. Enda alternativet till Swish", "Direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars 1 bankdag", "200 kr"),
    ("Speedy Casino", "Insättning och uttag. Apple Pay bara för insättning", "Direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars 1 bankdag", "200 kr"),
]


def lista_lag():
    rows = [(e(n), d, u or "Ej verifierad", e(pays(n) or "Se casinots sajt"), links(n))
            for n, (d, u) in sorted(LAG_INSATTNING.items(), key=lambda x: x[0].lower())]
    note = (f"{len(rows)} casinon med svensk licens där vi har sett att minsta insättning är 100 kr, enligt casinots egna villkor "
            "(december 2026). Bonusar kräver ofta en högre insättning, till exempel 200 kr.")
    return table(["Casino", "Minsta insättning", "Minsta uttag", "Betalmetoder", ""], rows, note)


def lista_zimpler():
    rows = [(e(n), e(t), e("Uttag: " + u), e("Minsta uttag: " + m), links(n)) for n, t, u, m in ZIMPLER]
    note = (f"{len(rows)} casinon med svensk licens som visar Zimpler på sin sajt, i sina villkor eller i hjälpcentret. "
            "Uttagstiderna är casinonas egna uppgifter, kontrollerade 15–17 december 2026.")
    return table(["Casino", "Zimpler enligt casinot", "Uttag med Zimpler", "Minsta uttag", ""], rows, note)


def build_lag():
    body = f'''
<p>Vill du testa ett casino utan att sätta in mycket? Hos de flesta svenska casinon är minsta insättning 100 kr. Här är casinona med svensk licens där vi har kontrollerat att du kan börja från 100 kr, och vad du ska tänka på med bonus och uttag.</p>

<h2>Casinon med insättning från 100 kr</h2>
{lista_lag()}

<h2>Finns det casinon med insättning under 100 kr?</h2>
<p>Ja, några. Hos <a href="/recensioner/bet365/">Bet365</a> och <a href="/recensioner/pronto-casino/">Pronto Casino</a> kan du sätta in från 50 kr enligt casinonas egna sidor. Hos övriga casinon vi har granskat är 100 kr det lägsta. Casinon som lovar 10 kr eller mindre saknar ofta svensk licens. Spela bara hos casinon med licens från Spelinspektionen: där är du ansluten till Spelpaus och vinsterna är skattefria.</p>

<h2>Låg insättning och bonus</h2>
<p>Välkomstbonusen kräver ofta en högre första insättning än casinots minsta belopp, till exempel 200 eller 250 kr hos ComeOn. Sätter du bara in 100 kr kan du alltså gå miste om bonusen, men slipper också omsättningskraven. Paf ger 99 free spins redan från 100 kr, utan omsättningskrav. Läs mer om <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a> och <a href="/free-spins/">free spins</a>.</p>

<h2>Tänk på minsta uttag</h2>
<p>Minsta uttag är ofta högre än minsta insättning, till exempel 200 kr hos Paf, Svajpa och Mr Vegas. Har du mindre än så på kontot kan du inte ta ut pengarna förrän saldot når gränsen. Kolla också uttagstiden i vår guide om <a href="/casino-med-snabba-uttag/">snabba uttag</a>.</p>

<h2>Betala med Swish</h2>
<p>De flesta casinon med låg insättning tar emot <a href="/casino-med-swish/">Swish</a> och <a href="/casino-med-trustly/">Trustly</a>, och du loggar in med <a href="/casino-bankid/">BankID</a>.</p>
'''
    faq = [
        ("Vilket casino har lägst insättning?",
         "Bland casinona med svensk licens som vi har granskat är 100 kr den lägsta insättningen, till exempel hos Lucky Casino, Paf, Svajpa och ComeOn."),
        ("Kan jag få bonus med en låg insättning?",
         "Ibland. Paf ger 99 free spins från 100 kr. Många andra kräver 200 kr eller mer för välkomstbonusen, så läs villkoren innan du sätter in."),
        ("Varför är minsta uttag högre än minsta insättning?",
         "Det bestämmer casinot själv. Hos till exempel Paf, Svajpa och Mr Vegas är minsta uttag 200 kr, medan minsta insättning är 100 kr."),
        ("Är casinon med insättning under 100 kr säkra?",
         "Ja, om casinot har svensk licens. Bet365 och Pronto Casino tar emot 50 kr. Casinon utan svensk licens saknar skydd som Spelpaus, och vinsterna kan vara skattepliktiga."),
    ]
    return page("/casino-lag-insattning/",
                f"Casino med låg insättning {YEAR} – börja från 100 kr | GoToCasino.se",
                "Casino med låg insättning: svenska licensierade casinon där du kan sätta in från 100 kr, minsta uttag och vad som gäller för bonusen.",
                f"Casino med låg insättning {YEAR}", f"Casino med låg insättning {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med låg insättning", "/casino-lag-insattning/")])


def build_zimpler():
    body = f'''
<p>Zimpler är en svensk betaltjänst där du betalar direkt från banken och identifierar dig med BankID. Den används av flera casinon med svensk licens, ofta som ett alternativ till Swish och Trustly. Här är casinona där vi har sett Zimpler, och hur snabbt de själva säger att uttag med Zimpler går.</p>

<h2>Casinon med Zimpler</h2>
{lista_zimpler()}

<h2>Vad vi ser i jämförelsen</h2>
<ul class="plain">
<li><strong>Uttagstiden beror på din bank.</strong> Hos 1X2, Snurr Casino och Speedy Casino går uttag direkt om du har Swedbank, Nordea, Handelsbanken eller Sparbankerna. Med andra banker tar det en bankdag.</li>
<li><strong>Samma betaltjänst, olika löften.</strong> Lodur anger upp till 72 timmar för Zimpler-uttag, och One Rush lovar i sina villkor bara att behandla uttaget inom 72 timmar. Det är casinots handläggning som skiljer, inte Zimpler.</li>
<li><strong>Minsta uttag är 200 kr</strong> hos alla casinon i listan som anger det, fast flera tar emot insättningar från 100 kr. Se <a href="/casino-lag-insattning/">casino med låg insättning</a>.</li>
</ul>

<h2>Vem är Zimpler?</h2>
<p>Bakom tjänsten står Zimpler AB (org.nr 556887-9984) i Stockholm. Enligt bolagets egen webbplats är Zimpler ett auktoriserat betalningsinstitut under tillsyn av Finansinspektionen enligt lagen om betaltjänster. Zimpler gör kontoöverföringar direkt mellan bankkonton med hjälp av öppna bankgränssnitt (open banking), så du behöver inget kort. Uppgifterna är hämtade från zimpler.com 17 december 2026.</p>

<h2>Så fungerar Zimpler på casino</h2>
<ul class="plain">
<li><strong>Välj Zimpler vid insättning.</strong> Ange beloppet och välj din bank.</li>
<li><strong>Godkänn med BankID.</strong> Pengarna dras direkt från ditt bankkonto, utan kort.</li>
<li><strong>Ta ut vinster.</strong> Hos casinona i listan kan du ta ut med Zimpler, men många casinon kräver att uttaget går tillbaka via samma metod som du satte in med. Ta bara ut till ett bankkonto i ditt eget namn.</li>
</ul>

<h2>Zimpler, Swish eller Trustly?</h2>
<p>Alla tre betalar direkt från banken och fungerar med BankID. Swish är vanligast och ger ofta snabbast uttag. Trustly finns hos nästan alla svenska casinon. Zimpler är ett bra alternativ om casinot erbjuder det. Jämför på sidorna <a href="/casino-med-swish/">casino med Swish</a> och <a href="/casino-med-trustly/">casino med Trustly</a>.</p>

<h2>Kostar det något?</h2>
<p>Det beror på casinot. One Rush skriver att de inte tar några avgifter för insättning eller uttag. Kontrollera betalningsvillkoren hos casinot, och sätt dina insättningsgränser innan du spelar.</p>
'''
    faq = [
        ("Vilka casinon har Zimpler?",
         "Bland de casinon med svensk licens vi har granskat har 1X2, Lodur, One Rush, Snurr Casino och Speedy Casino Zimpler."),
        ("Kan jag ta ut vinster med Zimpler?",
         "Ja, hos casinona i vår lista. Hos Snurr Casino och Speedy Casino går uttag med Zimpler direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna, annars tar det en bankdag. Lodur anger upp till 72 timmar."),
        ("Hur snabbt går uttag med Zimpler?",
         "Det beror på casinot och din bank. Från direkt till de fyra stora bankerna hos Snurr, Speedy och 1X2, till upp till 72 timmar hos Lodur, enligt casinonas egna uppgifter."),
        ("Behöver jag ett konto hos Zimpler?",
         "Nej, du identifierar dig med BankID och betalar direkt från din bank."),
        ("Är Zimpler säkert?",
         "Zimpler AB är enligt bolaget ett auktoriserat betalningsinstitut under tillsyn av Finansinspektionen, och du godkänner betalningar med BankID. Betala bara hos casinon med svensk licens."),
    ]
    return page("/casino-med-zimpler/",
                f"Casino med Zimpler {YEAR} – betala direkt med BankID | GoToCasino.se",
                "Casino med Zimpler: svenska licensierade casinon som tar emot Zimpler, hur det fungerar och vilka som också betalar ut med Zimpler.",
                f"Casino med Zimpler {YEAR}", f"Casino med Zimpler {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med Zimpler", "/casino-med-zimpler/")])


# ---------- /casino-bonus/ ----------
from fakta import VERIFIED


def bonus_rows():
    out = []
    for n in sorted(VERIFIED, key=str.lower):
        v = VERIFIED[n]
        if not v.get("bonus") or v["bonus"].startswith("Ingen"):
            continue
        out.append((e(n), e(v["bonus"]), e(v["terms"].split(" Kontrollerat")[0]), "Kontrollerat " + e(v["checked"]), links(n)))
    return out


def build_bonus():
    rows = bonus_rows()
    tbl = table(["Casino", "Välkomsterbjudande", "Viktiga villkor", "Kontrollerat", ""], rows,
                f"{len(rows)} välkomsterbjudanden hos casinon med svensk licens där vi har läst villkoren på casinots egen sajt. "
                "Bara för nya spelare, en gång per spelbolag. Erbjudanden ändras ofta, så läs alltid villkoren hos casinot innan du sätter in.")
    body = f'''
<p>En casinobonus är ett erbjudande till nya spelare, oftast en insättningsbonus eller free spins. Här är välkomsterbjudandena hos casinon med svensk licens där vi själva har läst villkoren, med omsättningskrav, minsta insättning och tidsgräns direkt i tabellen.</p>

<h2>Välkomstbonusar vi har kontrollerat</h2>
{tbl}

<h2>Så läser du bonusvillkoren</h2>
<ul class="plain">
<li><strong>Omsättningskrav.</strong> Hur många gånger bonusen, eller bonus plus insättning, måste spelas om innan du kan ta ut. 20x på 1 000 kr betyder att du måste satsa 20 000 kr.</li>
<li><strong>Minsta insättning.</strong> Ofta högre för bonusen än casinots vanliga minsta insättning.</li>
<li><strong>Maxinsats.</strong> Den högsta insatsen per spelomgång medan bonusen är aktiv, till exempel 30 eller 50 kr.</li>
<li><strong>Tidsgräns.</strong> Hur länge du har på dig att uppfylla kravet, oftast 60 dagar hos svenska casinon.</li>
<li><strong>Spel som räknas.</strong> Live casino och bordsspel räknas ofta lägre eller inte alls.</li>
<li><strong>Åldersgräns.</strong> Några casinon ger bara bonus till spelare över 20 eller 25 år.</li>
</ul>
<p>Räkna med att en bonus med högt omsättningskrav i snitt kostar mer än den ger. Räkna på erbjudandena ovan i vår guide om <a href="/omsattningskrav/">omsättningskrav</a>, eller hitta casinon <a href="/casino-utan-omsattningskrav/">utan omsättningskrav</a>.</p>

<h2>Regler för bonus i Sverige</h2>
<p>Enligt spellagen (14 kap. 9 §) får ett casino med svensk licens bara erbjuda bonus första gången du spelar hos dem. Det finns alltså inga lojalitetsbonusar, cashback eller veckobonusar hos svenska casinon. Bonusen får inte vara villkorad på ett otydligt sätt, och du ska alltid kunna tacka nej.</p>

<h2>Bonus eller ingen bonus?</h2>
<p>Flera casinon har valt bort välkomstbonusen helt, och då kan du ta ut dina pengar när du vill. Vill du ha en bonus kan <a href="/free-spins/">free spins</a> med lågt omsättningskrav vara enklare att förstå än en stor insättningsbonus. Bestäm alltid en budget innan du spelar, och se bonusen som mer speltid, inte som pengar du kommer att vinna.</p>
'''
    faq = [
        ("Vilken casinobonus är bäst?",
         "Det beror på hur du spelar. En bonus med lågt omsättningskrav är lättare att omsätta än en större bonus med högt krav. Jämför omsättningskrav, maxinsats och tidsgräns i tabellen ovan."),
        ("Kan jag få bonus flera gånger?",
         "Nej. Ett casino med svensk licens får bara ge bonus första gången du spelar hos dem. Bolag med flera sajter räknar ofta alla sajter som en."),
        ("Måste jag ta emot bonusen?",
         "Nej. Bonusen är frivillig. Tackar du nej gäller inga omsättningskrav på dina insatta pengar."),
        ("Vad är ett omsättningskrav?",
         "Hur många gånger du måste spela om bonusen innan den och vinsterna kan tas ut. 30x på en bonus på 500 kr betyder att du måste satsa 15 000 kr."),
    ]
    return page("/casino-bonus/",
                f"Casino bonus {YEAR} – välkomstbonusar med svensk licens | GoToCasino.se",
                "Casino bonus: välkomstbonusar hos svenska licensierade casinon med omsättningskrav, minsta insättning och tidsgräns. Villkoren lästa på casinonas egna sajter.",
                f"Casino bonus {YEAR}", f"Casino bonus {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens · 18+",
                body, faq, crumbs=[("Start", "/"), ("Casino bonus", "/casino-bonus/")])


# ---------- /betalmetoder/ ----------
# Betalmetoder per casino enligt recensionernas faktatabeller och casinonas hjälpsidor (december 2026).
KORT = ["Bet365", "Casinostugan", "ComeOn", "Mr Green", "Lodur", "Maria Casino", "Paf", "Svajpa", "Svenska Spel Casino", "Unibet"]
BANK = ["Bet365", "Golden Bull", "Mr Green", "Lodur", "Maria Casino", "Mr Vegas", "Paf", "Svenska Spel Casino"]


def _count(word):
    import listor
    return len([n for n in listor.names() if word in listor.pays(n)])


def build_betalmetoder():
    import listor
    zim = len(ZIMPLER)
    methods = [
        ("Swish", f'<a href="/casino-med-swish/">Casino med Swish</a>', "Ja, hos många", "Vanligast. Uttag på några minuter hos flera casinon.", _count("Swish")),
        ("Trustly", f'<a href="/casino-med-trustly/">Casino med Trustly</a>', "Ja", "Direkt från banken, finns hos nästan alla.", _count("Trustly")),
        ("Zimpler", f'<a href="/casino-med-zimpler/">Casino med Zimpler</a>', "Hos vissa", "Bankbetalning med BankID.", zim),
        ("Apple Pay", f'<a href="/casino-med-apple-pay/">Casino med Apple Pay</a>', "Sällan", "Oftast bara insättning.", _count("Apple Pay")),
        ("Kort (Visa/Mastercard)", "", "Hos vissa", "Använd debetkort: spel på kredit är förbjudet i Sverige.", len(KORT)),
        ("Banköverföring", "", "Ja", "Långsammare, men fungerar för större uttag.", len(BANK)),
        ("PayPal", f'<a href="/casino-med-paypal/">Casino med PayPal</a>', "Hos vissa", "Ovanligt, främst hos stora internationella bolag.", len(PAYPAL)),
    ]
    rows = [(e(m), str(c), u, e(t), l) for m, l, u, t, c in methods]
    tbl = table(["Betalmetod", "Casinon i vår granskning", "Uttag", "Bra att veta", "Guide"], rows,
                "Antal casinon med svensk licens där vi har sett metoden på sajten, i villkoren eller i hjälpcentret, december 2026. "
                "Fler casinon kan ha metoden, vi räknar bara det vi har kontrollerat.")
    kort = ", ".join(KORT); bank = ", ".join(BANK)
    body = f'''
<p>Hos svenska casinon betalar du nästan alltid direkt från banken: med Swish, Trustly eller Zimpler, och du loggar in med BankID. Här jämför vi betalmetoderna, hur snabba uttagen är och var de finns.</p>

<h2>Betalmetoderna jämförda</h2>
{tbl}

<h2>Swish, Trustly och Zimpler</h2>
<p>De tre vanligaste metoderna drar pengarna direkt från ditt bankkonto och godkänns med BankID. Swish ger ofta snabbast uttag, ibland inom några minuter. Trustly finns hos nästan alla casinon. Zimpler är ett alternativ hos vissa. Se listorna på <a href="/casino-med-swish/">Swish</a>, <a href="/casino-med-trustly/">Trustly</a> och <a href="/casino-med-zimpler/">Zimpler</a>.</p>

<h2>Casino med Visa och Mastercard</h2>
<p>Använd debetkort. Spel på kredit är förbjudet i Sverige enligt spellagen. Bland casinona vi har granskat tar {kort} emot kort. Uttag till kort kan ta några bankdagar.</p>

<h2>Banköverföring</h2>
<p>Vanlig banköverföring finns hos bland annat {bank}. Det tar längre tid än Swish och Trustly men kan passa för större uttag.</p>

<h2>Paysafecard, PayPal och e-plånböcker</h2>
<p>Paysafecard har vi inte sett hos något av de svenska casinon vi har granskat. PayPal har vi sett hos {len(PAYPAL)} casinon med svensk licens, främst stora internationella bolag. Se <a href="/casino-med-paypal/">casino med PayPal</a>. E-plånböcker som Skrill och Neteller är ovanliga hos casinon med svensk licens.</p>

<h2>Tänk på det här</h2>
<ul class="plain">
<li>Uttag går oftast tillbaka till samma metod eller bankkonto som du satte in från.</li>
<li>Uttagstiden räknas från att casinot har godkänt uttaget. Det första uttaget kan ta längre tid. Jämför i guiden om <a href="/casino-med-snabba-uttag/">snabba uttag</a>.</li>
<li>Minsta insättning är ofta 100 kr. Se <a href="/casino-lag-insattning/">casino med låg insättning</a>.</li>
<li>Sätt insättningsgränser innan du spelar. Alla casinon med svensk licens måste fråga om dem.</li>
</ul>
'''
    faq = [
        ("Vilken betalmetod är snabbast på casino?",
         "Swish ger ofta snabbast uttag, hos flera casinon inom några minuter enligt deras villkor. Trustly är också snabbt men kan ta upp till ett dygn hos vissa."),
        ("Kan jag använda kreditkort på casino?",
         "Nej, spel på kredit är förbjudet i Sverige. Använd debetkort hos de casinon som tar emot kort."),
        ("Finns det casinon med Paysafecard?",
         "Vi har inte sett Paysafecard hos något av de casinon med svensk licens som vi har granskat."),
        ("Vilka casinon har PayPal?",
         "Bland casinon med svensk licens har vi sett PayPal för insättning och uttag hos " + _join_names(PAYPAL) + "."),
    ]
    return page("/betalmetoder/",
                f"Betalmetoder på casino {YEAR} – Swish, Trustly, kort och mer | GoToCasino.se",
                "Betalmetoder på svenska casinon: Swish, Trustly, Zimpler, Apple Pay, kort, banköverföring och PayPal jämförda. Vilka casinon har vilken metod, kontrollerat december 2026.",
                f"Betalmetoder på casino {YEAR}", f"Betalmetoder på casino {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Betalmetoder", "/betalmetoder/")])


# ---------- /casino-med-paypal/ ----------
# Bara casinon med svensk licens där casinots egen svenska sida visar PayPal för både insättning och uttag.
# (casino, licens enligt Spelinspektionen, uttag med PayPal enligt casinot, källa hos casinot, egen url om casinot saknas i fakta.URLS)
PAYPAL_UPDATED = "19 december 2026"
PAYPAL_CASINON = [
    ("888casino", "888 Sweden Limited, till 31 dec 2028",
     "Uttaget behandlas inom ungefär en bankdag. Totalt 2–3 dagar till PayPal",
     "https://www.888.se/real-money/uttag/tidsramar/", "https://www.888casino.se/"),
    ("Bet365", "Hillside (Europe) ENC, till 31 dec 2028",
     "Behandlas inom 1–4 timmar. Pengar som satts in med PayPal betalas tillbaka till samma PayPal-konto. Insättning från 330 kr",
     "https://help.bet365.com/s/sv-se/payments/withdrawal-methods", ""),
    ("Betsafe", "BS Nordic Ltd, till 31 dec 2028",
     "PayPal finns bland uttagsmetoderna. Separat uttagstid anges inte",
     "https://support.betsafe.com/sv.html?faq=7900", "https://www.betsafe.com/sv"),
    ("Betsson", "Spin Nordic Ltd, till 23 aug 2031",
     "Behandlas inom 24 timmar. Separat tid för PayPal anges inte",
     "https://support.betsson.com/sv.html?category=payment-methods", ""),
    ("Golden Bull", "PAF New Tech Limited, till 31 aug 2029",
     "Casinot nämner PayPal för överföringar. Uttagstid anges inte",
     "https://www.goldenbull.se/", ""),
    ("Mr Green", "Mr Green Limited, till 26 mar 2029",
     "Hjälpsidan om PayPal säger att uttag är möjliga. Uttagstid för Mr Green anges inte",
     "https://www.mrgreen.se/betalning/paypal/", ""),
    ("NordicBet", "NGG Nordic Ltd, till 31 dec 2028",
     "PayPal finns bland uttagsmetoderna. Separat uttagstid anges inte",
     "https://support.nordicbet.com/sv.html", "https://www.nordicbet.com/sv"),
    ("PokerStars", "TSG Interactive PLC, till 31 dec 2028",
     "Uttag till PayPal om du har satt in med PayPal de senaste 12 månaderna",
     "https://www.pokerstars.se/real-money/paypal/", "https://www.pokerstars.se/"),
]
PAYPAL = sorted([n for n, *_ in PAYPAL_CASINON], key=str.lower)


def _paypal_links(name, own):
    l = links(name)
    if not l and own:
        l = f'<a href="{own}" rel="nofollow noopener" target="_blank">Till {e(name)}</a>'
    return l


def lista_paypal():
    rows = [(e(n), e(lic), e(u), f'<a href="{src}" rel="noopener" target="_blank">Casinots sida</a>', _paypal_links(n, own))
            for n, lic, u, src, own in PAYPAL_CASINON]
    note = (f"{len(rows)} casinon med svensk licens som visar PayPal för både insättning och uttag på sina svenska hjälp- eller betalsidor, "
            "kontrollerat 18–19 december 2026. Licensuppgifterna kommer från Spelinspektionens licensregister. "
            "Vi har inte testat PayPal på ett eget konto. Metoderna kan ändras, så kontrollera i kassan innan du sätter in.")
    return table(["Casino", "Licens", "Uttag med PayPal enligt casinot", "Källa", ""], rows, note)


def build_paypal():
    body = f'''
<p>PayPal är ovanligt hos casinon med svensk licens. De flesta betalar med Swish, Trustly eller Zimpler direkt från banken. Men några stora spelbolag tar emot PayPal, och hos dem kan du också ta ut vinster till ditt PayPal-konto. Här är casinona där vi har sett det på casinots egen svenska sida.</p>

<h2>Casinon med PayPal och svensk licens</h2>
{lista_paypal()}

<h2>Vad vi ser i jämförelsen</h2>
<ul class="plain">
<li><strong>Främst stora, internationella bolag.</strong> Betsson, Betsafe och NordicBet tillhör samma koncern och har samma lista över betalmetoder. Bet365, 888casino och PokerStars är också stora internationella spelbolag.</li>
<li><strong>Uttaget går tillbaka till PayPal.</strong> Bet365 skriver att pengar som satts in med PayPal betalas tillbaka till samma PayPal-konto. Hos PokerStars kan du bara ta ut till PayPal om du har satt in med PayPal de senaste 12 månaderna.</li>
<li><strong>Uttagstiden skiljer.</strong> Bet365 anger 1–4 timmars behandling. 888casino anger 2–3 dagar totalt. Flera casinon anger ingen egen tid för PayPal.</li>
<li><strong>Högre minsta insättning hos vissa.</strong> Hos Bet365 är minsta insättning med PayPal 330 kr, mot 50 kr med Swish.</li>
</ul>

<h2>Så fungerar PayPal på casino</h2>
<ul class="plain">
<li><strong>Välj PayPal i kassan.</strong> Ange beloppet och logga in på ditt PayPal-konto.</li>
<li><strong>Godkänn betalningen.</strong> Insättningen syns oftast direkt på spelkontot.</li>
<li><strong>Ta ut vinster.</strong> Välj PayPal vid uttag. Casinot behandlar uttaget först, sedan förs pengarna över till PayPal. Därifrån kan du flytta dem till ditt bankkonto.</li>
</ul>
<p>Du behöver ett PayPal-konto i ditt eget namn. Använd bara betalmetoder som tillhör dig: casinon med svensk licens får inte ta emot pengar från någon annans konto.</p>

<h2>PayPal och kredit</h2>
<p>Spel på kredit är förbjudet i Sverige. Om ditt PayPal-konto är kopplat till ett kreditkort kan casinot neka insättningen. Koppla PayPal till ditt bankkonto eller ett debetkort.</p>

<h2>PayPal, Swish eller Trustly?</h2>
<p>PayPal passar om du redan använder det och vill hålla spelpengarna åtskilda från bankkontot. Swish och Trustly finns hos betydligt fler casinon och ger ofta snabbare uttag direkt till banken. Jämför på sidorna <a href="/casino-med-swish/">casino med Swish</a>, <a href="/casino-med-trustly/">casino med Trustly</a> och <a href="/betalmetoder/">alla betalmetoder</a>.</p>

<h2>Se upp med PayPal-casinon utan svensk licens</h2>
<p>Många listor med "PayPal-casinon" handlar om casinon utan svensk licens. Spela bara hos casinon med licens från Spelinspektionen. Där är du ansluten till <a href="https://www.spelpaus.se/">Spelpaus</a>, casinot måste fråga om insättningsgränser och vinsterna är skattefria. Läs mer om <a href="/casino-skatt/">casino och skatt</a>.</p>
'''
    faq = [
        ("Vilka svenska casinon har PayPal?",
         "Bland casinon med svensk licens har vi sett PayPal för både insättning och uttag hos " + _join_names(PAYPAL) + ", enligt casinonas egna sidor i december 2026."),
        ("Kan jag ta ut vinster med PayPal?",
         "Ja, hos casinona i vår lista. Hos Bet365 betalas pengar som satts in med PayPal tillbaka till samma PayPal-konto. Hos PokerStars krävs att du har satt in med PayPal de senaste 12 månaderna."),
        ("Hur snabbt går uttag med PayPal?",
         "Det beror på casinot. Bet365 anger 1–4 timmars behandling och 888casino 2–3 dagar totalt. Betsson behandlar uttag inom 24 timmar. Flera casinon anger ingen separat tid för PayPal."),
        ("Varför har så få svenska casinon PayPal?",
         "De flesta svenska casinon använder betalningar direkt från banken med BankID, som Swish och Trustly. PayPal finns främst hos stora internationella spelbolag med svensk licens."),
        ("Kan jag använda PayPal med kreditkort på casino?",
         "Nej. Spel på kredit är förbjudet i Sverige. Koppla PayPal till ditt bankkonto eller ett debetkort."),
    ]
    return page("/casino-med-paypal/",
                f"Casino med PayPal {YEAR} – svenska casinon med PayPal | GoToCasino.se",
                "Casino med PayPal: svenska licensierade casinon där du kan sätta in och ta ut med PayPal, uttagstider enligt casinona och vad du ska tänka på.",
                f"Casino med PayPal {YEAR}", f"Casino med PayPal {YEAR}",
                f"Uppdaterad {PAYPAL_UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med PayPal", "/casino-med-paypal/")])


def _join_names(items):
    return ", ".join(items[:-1]) + " och " + items[-1]


# ---------- RTP-guide ----------
def build_rtp():
    body = f'''
<p>Kort svar: inget casino gör att du vinner mer i längden. Alla casinospel är byggda så att casinot tjänar pengar över tid. Det som skiljer är <strong>RTP</strong>, alltså hur stor del av insatserna ett spel betalar tillbaka i genomsnitt, och den kan skilja sig mellan spel och ibland mellan casinon för samma spel. Här förklarar vi hur du jämför.</p>

<h2>Vad är RTP?</h2>
<p>RTP står för Return to Player, återbetalning till spelaren. Ett spel med 96 % RTP betalar i genomsnitt tillbaka 96 kr per 100 kr som satsas, räknat över miljontals spelomgångar. De resterande 4 % är casinots marginal, husfördelen. För dig som spelar ett kortare pass säger RTP lite om resultatet: du kan vinna eller förlora mycket mer än genomsnittet.</p>

<h2>Samma spel, olika RTP</h2>
<p>Många spelutvecklare erbjuder samma slot i flera versioner med olika RTP, till exempel 96 %, 94 % eller lägre. Det är casinot som väljer version. Därför kan samma spel ha olika återbetalning hos två casinon. Du ser vilken version som gäller i spelets informationsruta (ofta ett "i" eller "?" i spelet), där RTP ska stå.</p>

<h2>Husfördel i vanliga spel</h2>
<div class="tablewrap"><table class="facts">
<thead><tr><th scope="col">Spel</th><th scope="col">Husfördel</th><th scope="col">Kommentar</th></tr></thead>
<tbody>
<tr><th scope="row">Europeisk roulette (ett nollfack)</th><td>2,7 %</td><td>1 av 37 fack ger casinot fördelen</td></tr>
<tr><th scope="row">Amerikansk roulette (två nollfack)</th><td>5,26 %</td><td>Nästan dubbelt så hög som europeisk</td></tr>
<tr><th scope="row">Slots</th><td>Varierar</td><td>Se spelets RTP i informationsrutan</td></tr>
<tr><th scope="row">Blackjack</th><td>Beror på reglerna</td><td>Lägst om du följer grundstrategi</td></tr>
</tbody></table></div>
<p>Siffrorna för roulette är ren matematik och gäller alla casinon. För slots och blackjack beror husfördelen på spelets version och regler.</p>

<h2>Så jämför du casinon</h2>
<ul class="plain">
<li><strong>Kolla RTP i spelet</strong> innan du spelar, särskilt om du byter casino. I vår <a href="/slots/">slotsdatabas</a> ser du RTP för populära slots hos Paf och Svenska Spel Casino.</li>
<li><strong>Välj europeisk roulette</strong> framför amerikansk om båda finns.</li>
<li><strong>Räkna med bonusvillkoren.</strong> Ett högt omsättningskrav kostar mer än skillnaden mellan två RTP-versioner. Se <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a>.</li>
<li><strong>Snabba uttag hjälper dig att sluta.</strong> Pengar som ligger kvar på spelkontot blir lätt spelade igen. Se <a href="/casino-med-snabba-uttag/">casino med snabba uttag</a>.</li>
<li><strong>Spela bara med svensk licens.</strong> Då är vinsterna skattefria och spelen kontrollerade. Läs om <a href="/casino-skatt/">casino och skatt</a>.</li>
</ul>

<h2>Det viktigaste: spela för nöjes skull</h2>
<p>Det finns inget system, casino eller spel som gör att du vinner över tid. Bestäm en budget innan du börjar, använd spelgränserna och se förlusterna som kostnaden för underhållningen. Känner du att spelandet tar över kan du stänga av dig på <a href="https://www.spelpaus.se/">Spelpaus.se</a> och få stöd av Stödlinjen på 020-81 91 00. Läs mer om <a href="/ansvarsfullt-spelande/">ansvarsfullt spelande</a>.</p>
'''
    faq = [
        ("Vilket casino vinner man mest på?",
         "Inget casino gör att du vinner över tid. Alla spel har en husfördel. Det som skiljer är RTP, som kan variera mellan spel och mellan casinon för samma spel. Kontrollera RTP i spelets informationsruta."),
        ("Vad är en bra RTP?",
         "Många slots ligger runt 96 %. Ju högre RTP, desto mindre är casinots marginal i genomsnitt. Men RTP gäller över väldigt många spelomgångar och säger lite om ett enskilt spelpass."),
        ("Varför har samma spel olika RTP på olika casinon?",
         "Spelutvecklare erbjuder ofta flera RTP-versioner av samma spel, och casinot väljer vilken det använder. Versionen ska framgå i spelets information."),
        ("Vilket casinospel har lägst husfördel?",
         "Blackjack med bra regler och grundstrategi har ofta lägst husfördel. Europeisk roulette har 2,7 %, vilket är lägre än amerikansk roulette med 5,26 %."),
    ]
    return page("/vilket-casino-vinner-man-mest-pa/",
                f"Vilket casino vinner man mest på? RTP förklarat {YEAR} | GoToCasino.se",
                "Vilket casino vinner man mest på? Inget casino gör att du vinner över tid, men RTP skiljer mellan spel och casinon. Så jämför du återbetalning och husfördel.",
                "Vilket casino vinner man mest på?", "Vilket casino vinner man mest på?",
                f"Uppdaterad {UPDATED} · Guide om RTP och husfördel",
                body, faq, crumbs=[("Start", "/"), ("Vilket casino vinner man mest på?", "/vilket-casino-vinner-man-mest-pa/")])

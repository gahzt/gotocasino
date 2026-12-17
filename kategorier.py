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
]

# Casinon som visar inloggning eller registrering med BankID på sin sajt (startsidor 15 dec 2026)
# eller enligt vår recension (16–17 dec 2026).
BANKID = sorted([
    "Lucky Casino", "Expekt", "Casinostugan", "Maria Casino", "Paf", "Hajper", "Snabbare", "ComeOn",
    "Speedy Casino", "Cherry Casino", "Otto Casino", "FunkySpins", "Reviant", "Lodur",
    "Bingo.com", "Casinolinjen", "Golden Bull", "Jalla Casino", "Jubla", "One Rush", "Snurr Casino",
    "Storspelare", "Svajpa", "Wunderino", "Pronto Casino", "Vera&John",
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
}

# Zimpler enligt casinots sajt eller vår recension (december 2026).
ZIMPLER = [
    ("1X2", "Zimpler visas på sajten, bredvid Swish och Trustly."),
    ("Lodur", "Swish och Zimpler."),
    ("One Rush", "Swish, Trustly och Zimpler."),
    ("Snurr Casino", "Swish och Zimpler. Uttag med Zimpler direkt till Swedbank, Nordea, Handelsbanken och Sparbankerna enligt casinot."),
    ("Speedy Casino", "Zimpler för insättning, uttag med Swish eller Trustly."),
]


def lista_lag():
    rows = [(e(n), d, u or "Se casinots villkor", e(pays(n) or "Se casinots sajt"), links(n))
            for n, (d, u) in sorted(LAG_INSATTNING.items(), key=lambda x: x[0].lower())]
    note = (f"{len(rows)} casinon med svensk licens där vi har sett att minsta insättning är 100 kr, enligt casinots egna villkor "
            "(december 2026). Bonusar kräver ofta en högre insättning, till exempel 200 kr.")
    return table(["Casino", "Minsta insättning", "Minsta uttag", "Betalmetoder", ""], rows, note)


def lista_zimpler():
    rows = [(e(n), e(t), links(n)) for n, t in ZIMPLER]
    note = f"{len(rows)} casinon med svensk licens som visar Zimpler på sin sajt eller i sina villkor, kontrollerat december 2026."
    return table(["Casino", "Zimpler enligt casinot", ""], rows, note)


def build_lag():
    body = f'''
<p>Vill du testa ett casino utan att sätta in mycket? Hos de flesta svenska casinon är minsta insättning 100 kr. Här är casinona med svensk licens där vi har kontrollerat att du kan börja från 100 kr, och vad du ska tänka på med bonus och uttag.</p>

<h2>Casinon med insättning från 100 kr</h2>
{lista_lag()}

<h2>Finns det casinon med insättning under 100 kr?</h2>
<p>Bland de casinon vi har granskat är 100 kr det lägsta. Casinon som skriver ut lägre belopp, till exempel 10 eller 50 kr, har oftast inte svensk licens. Spela bara hos casinon med licens från Spelinspektionen: där är du ansluten till Spelpaus och vinsterna är skattefria.</p>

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
         "Vi har inte hittat något casino med svensk licens som tar emot under 100 kr. Casinon utan svensk licens saknar skydd som Spelpaus, och vinsterna kan vara skattepliktiga."),
    ]
    return page("/casino-lag-insattning/",
                f"Casino med låg insättning {YEAR} – börja från 100 kr | GoToCasino.se",
                "Casino med låg insättning: svenska licensierade casinon där du kan sätta in från 100 kr, minsta uttag och vad som gäller för bonusen.",
                f"Casino med låg insättning {YEAR}", f"Casino med låg insättning {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med låg insättning", "/casino-lag-insattning/")])


def build_zimpler():
    body = f'''
<p>Zimpler är en svensk betaltjänst där du betalar direkt från banken och identifierar dig med BankID. Den används av flera casinon med svensk licens, ofta som ett alternativ till Swish och Trustly. Här är casinona där vi har sett Zimpler.</p>

<h2>Casinon med Zimpler</h2>
{lista_zimpler()}

<h2>Så fungerar Zimpler på casino</h2>
<ul class="plain">
<li><strong>Välj Zimpler vid insättning.</strong> Ange beloppet och välj din bank.</li>
<li><strong>Godkänn med BankID.</strong> Pengarna dras direkt från ditt bankkonto, utan kort.</li>
<li><strong>Ta ut vinster.</strong> Hos vissa casinon kan du ta ut med Zimpler, hos andra bara sätta in. Snurr Casino betalar enligt sina villkor ut direkt med Zimpler till Swedbank, Nordea, Handelsbanken och Sparbankerna.</li>
</ul>

<h2>Zimpler, Swish eller Trustly?</h2>
<p>Alla tre betalar direkt från banken och fungerar med BankID. Swish är vanligast och ger ofta snabbast uttag. Trustly finns hos nästan alla svenska casinon. Zimpler är ett bra alternativ om casinot erbjuder det. Jämför på sidorna <a href="/casino-med-swish/">casino med Swish</a> och <a href="/casino-med-trustly/">casino med Trustly</a>.</p>

<h2>Kostar det något?</h2>
<p>Det beror på casinot. Speedy Casino skriver till exempel i sina villkor att transaktionsavgifter kan dras från spelkontot. Kontrollera betalningsvillkoren hos casinot, och sätt dina insättningsgränser innan du spelar.</p>
'''
    faq = [
        ("Vilka casinon har Zimpler?",
         "Bland de casinon med svensk licens vi har granskat har 1X2, Lodur, One Rush, Snurr Casino och Speedy Casino Zimpler."),
        ("Kan jag ta ut vinster med Zimpler?",
         "Det beror på casinot. Hos Snurr Casino går uttag med Zimpler direkt till de stora bankerna. Hos Speedy Casino används Zimpler bara för insättning."),
        ("Behöver jag ett konto hos Zimpler?",
         "Nej, du identifierar dig med BankID och betalar direkt från din bank."),
        ("Är Zimpler säkert?",
         "Zimpler är en svensk betaltjänst som använder BankID. Betala bara hos casinon med svensk licens."),
    ]
    return page("/casino-med-zimpler/",
                f"Casino med Zimpler {YEAR} – betala direkt med BankID | GoToCasino.se",
                "Casino med Zimpler: svenska licensierade casinon som tar emot Zimpler, hur det fungerar och vilka som också betalar ut med Zimpler.",
                f"Casino med Zimpler {YEAR}", f"Casino med Zimpler {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med Zimpler", "/casino-med-zimpler/")])

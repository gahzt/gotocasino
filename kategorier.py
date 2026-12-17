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
    ("Otto Casino", "BankID, utan separat registrering. 10 free spins utan insättning (1x omsättning)."),
    ("Snurr Casino", "BankID, kontot skapas direkt. Ingen välkomstbonus. Uttag med Swish direkt."),
    ("Jalla Casino", "Pay and play: BankID och Swish eller Trustly, utan vanlig registrering."),
    ("Hajper", "Casinot beskriver sig som Pay and Play med registrering via BankID."),
    ("Snabbare", "Du loggar in med BankID, sätter in med Swish eller Trustly och spelar direkt enligt casinot."),
]

# Casinon som visar inloggning eller registrering med BankID på sin sajt (startsidor 15 dec 2026)
# eller enligt vår recension (16–17 dec 2026).
BANKID = sorted([
    "Lucky Casino", "Expekt", "Casinostugan", "Maria Casino", "Paf", "Hajper", "Snabbare", "ComeOn",
    "Speedy Casino", "Cherry Casino", "Otto Casino", "FunkySpins", "Reviant", "Lodur",
    "Bingo.com", "Casinolinjen", "Golden Bull", "Jalla Casino", "Jubla", "One Rush", "Snurr Casino",
    "Storspelare", "Svajpa", "Wunderino",
], key=str.lower)
UTAN_KONTO_NAMN = {n for n, _ in UTAN_KONTO}


def lista_utan_konto():
    rows = [(e(n), e(t), e(pays(n) or "Se casinots sajt"), links(n)) for n, t in UTAN_KONTO]
    note = (f"{len(rows)} casinon med svensk licens där vi har sett att du kommer igång med BankID utan vanlig registrering. "
            f"Kontrollerat på casinonas egna sajter 15–17 december 2026. Vi fyller på när vi har kontrollerat fler.")
    return table(["Casino", "Så fungerar det", "Betalmetoder", ""], rows, note)


def lista_bankid():
    rows = [(e(n), "Ja, utan registrering" if n in UTAN_KONTO_NAMN else "Ja", e(pays(n) or "Se casinots sajt"), links(n))
            for n in BANKID]
    note = (f"{len(rows)} casinon med svensk licens som visar BankID på sin sajt eller där vi har sett det i vår granskning, "
            f"december 2026. Listan är inte komplett: nästan alla svenska casinon använder BankID, men vi listar bara det vi har kontrollerat.")
    return table(["Casino", "BankID", "Betalmetoder", ""], rows, note)


def build_utan_konto():
    body = f'''
<p>På ett casino utan konto loggar du in med BankID och kan sätta in och spela direkt, utan att fylla i ett registreringsformulär. Det kallas ofta Pay N Play. Du har ändå ett spelkonto hos casinot, men det skapas automatiskt med uppgifterna från BankID och din bank.</p>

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
         "Ett casino där du loggar in med BankID och kan spela direkt, utan registreringsformulär. Ett spelkonto skapas automatiskt med uppgifterna från BankID. Det kallas ofta Pay N Play."),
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
                "Casino utan konto (Pay N Play): casinon med svensk licens där du loggar in med BankID och spelar direkt, utan registrering. Kontrollerade på casinonas egna sajter.",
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

<h2>BankID med eller utan registrering</h2>
<p>Hos vissa casinon räcker BankID: kontot skapas automatiskt och du kan sätta in direkt. Det kallas casino utan konto eller Pay N Play. Hos andra loggar du in med BankID men fyller också i e-post och telefonnummer första gången. Se vilka som fungerar utan registrering på sidan <a href="/casino-utan-konto/">casino utan konto</a>.</p>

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
                "Casino med BankID: casinon med svensk licens där du loggar in med BankID, vilka som fungerar utan registrering och hur du kommer igång.",
                f"Casino med BankID {YEAR}", f"Casino med BankID {YEAR}",
                f"Uppdaterad {UPDATED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Casino med BankID", "/casino-bankid/")])

# Bygger /casino-utan-omsattningskrav/. Bara casinon vars villkor vi har läst listas.
from common import page
from common import YEAR

RG = ('<p class="rgline">18+ | Spela ansvarsfullt | <a href="https://stodlinjen.se/">www.stodlinjen.se</a> | '
      'Regler och villkor gäller</p>')

# namn, recension, casinots sida, vad som gäller, kontrollerat
CASINOS = [
    ("Snurr Casino", "/recensioner/snurr-casino/", "https://www.snurrcasino.se/",
     "Ingen välkomstbonus alls, alltså inga omsättningskrav. Uttag med Swish direkt. Minsta insättning 200 kr."),
    ("Svajpa", "/recensioner/svajpa/", "https://www.svajpa.se/",
     "Ingen välkomstbonus, inga omsättningskrav. Drivs av Paf. Uttag med Swish direkt. Minsta insättning 100 kr."),
    ("Paf", "/recensioner/paf/", "https://www.paf.se/",
     "99 free spins à 1 kr vid första insättningen (minst 100 kr). Vinsterna är dina direkt, utan omsättningskrav."),
    ("Snabbare", "/recensioner/snabbare/", "https://www.snabbare.com/",
     "Ingen välkomstbonus just nu, alltså inga omsättningskrav. Uttag inom 15 minuter enligt casinot."),
    ("Körba", "/recensioner/korba/", "https://körba.se/",
     "Ingen välkomstbonus, inga omsättningskrav. Drivs av Paf. Uttag med Swish direkt."),
    ("Lucky Casino", "/recensioner/lucky-casino/", "https://www.luckycasino.com/",
     "Ingen välkomstbonus och inga avgifter enligt casinot. Över 4 000 spel."),
    ("Otto Casino", "/recensioner/otto-casino/", "https://www.ottocasino.se/",
     "Välj 10 free spins utan insättning med bara 1x omsättningskrav på vinsterna. Avstå insättningsbonusen (35x) om du vill spela fritt."),
    ("FunkySpins", "/recensioner/funkyspins/", "https://www.funkyspins.com/",
     "Ingen välkomstbonus och ingen bonuskod. Swish och Trustly med BankID. Insättningen ska spelas igenom en gång före uttag."),
]


def cards():
    out = []
    for name, rev, url, txt in CASINOS:
        out.append(f'<li><h3>{name}</h3><p>{txt}</p>'
                   f'<p><a href="{rev}">Läs recensionen</a> · <a href="{url}" rel="nofollow noopener" target="_blank">Till {name}</a></p>{RG}</li>')
    return '<ul class="cards">' + "".join(out) + "</ul>"


BODY = f'''
<p>Ett casino utan omsättningskrav låter dig ta ut det du vinner direkt, utan att först spela om en bonus många gånger. Här förklarar vi hur omsättningskrav fungerar, vad de kostar dig och vilka casinon med svensk licens som helt saknar bonusvillkor.</p>

<h2>Casinon utan omsättningskrav</h2>
<p>Listan innehåller bara casinon med svensk licens där vi själva har läst villkoren. Vi fyller på när vi har granskat fler.</p>
{cards()}
<p class="note">Villkoren kontrollerade mot casinonas egna sidor i december 2026. Erbjudanden kan ändras, så läs alltid villkoren hos casinot.</p>

<h2>Vad är ett omsättningskrav?</h2>
<p>Ett omsättningskrav anger hur många gånger du måste spela om en bonus innan bonuspengarna och vinsterna kan tas ut. Får du 1 000 kr i bonus med 30x omsättningskrav måste du satsa sammanlagt 30 000 kr. Tar du ut pengar innan dess försvinner bonusen, och ofta även vinsterna från den.</p>
<p>Kravet kan räknas på bara bonusen eller på bonus plus insättning. Det senare blir dubbelt så dyrt. Många casinon räknar dessutom bordsspel och live casino lägre, till exempel 10 eller 20 procent, så att en insats på 100 kr bara räknas som 10–20 kr.</p>

<h2>Vad kostar ett omsättningskrav?</h2>
<p>Varje spelomgång har en förväntad förlust. Med en återbetalning (RTP) på 96 procent förlorar du i snitt 4 kr per 100 kr du satsar. Så här ser det ut för en bonus på 1 000 kr:</p>
<div class="tablewrap"><table class="facts">
<thead><tr><th scope="col">Omsättningskrav</th><th scope="col">Du måste satsa</th><th scope="col">Förväntad förlust vid 96 % RTP</th></tr></thead>
<tbody>
<tr><th scope="row">1x</th><td>1 000 kr</td><td>ca 40 kr</td></tr>
<tr><th scope="row">10x</th><td>10 000 kr</td><td>ca 400 kr</td></tr>
<tr><th scope="row">30x</th><td>30 000 kr</td><td>ca 1 200 kr</td></tr>
<tr><th scope="row">35x</th><td>35 000 kr</td><td>ca 1 400 kr</td></tr>
</tbody></table></div>
<p>Vid 30x eller mer är den förväntade förlusten större än själva bonusen. Bonusen ger mer speltid, men räkna inte med att den är gratis pengar. Siffrorna är genomsnitt, och ett enskilt spelpass kan gå både bättre och sämre. Vill du räkna på ett visst erbjudande, använd räknaren i vår guide om <a href="/omsattningskrav/">omsättningskrav</a>.</p>

<h2>Tre sätt att spela utan omsättningskrav</h2>
<ul class="plain">
<li><strong>Välj ett casino utan bonus.</strong> Snurr och Svajpa har valt bort välkomstbonusen helt, och Snabbare har ingen just nu. Det du sätter in är riktiga pengar som du kan ta ut när du vill.</li>
<li><strong>Tacka nej till bonusen.</strong> På de flesta casinon är välkomstbonusen frivillig. Hoppar du över den gäller inga omsättningskrav på dina pengar. Läs hur du väljer bort den innan du sätter in.</li>
<li><strong>Välj free spins med lågt krav.</strong> Otto ger 10 free spins utan insättning där vinsterna bara ska omsättas en gång. Läs mer i vår guide om <a href="/free-spins/">free spins</a>.</li>
</ul>

<h2>Vad säger spellagen?</h2>
<p>Enligt spellagen (14 kap. 9 §) får ett casino med svensk licens bara ge dig en bonus första gången du spelar hos dem. Därför finns inga reload-bonusar eller lojalitetsbonusar hos svenska casinon. Bonusvillkoren ska vara tydliga, och casinot måste vara anslutet till Spelpaus. Vinster hos casinon med svensk licens är skattefria.</p>

<h2>Så hittar du rätt casino</h2>
<p>Om du vill kunna ta ut pengar snabbt spelar uttagstiden lika stor roll som bonusvillkoren. Jämför i vår guide om <a href="/casino-med-snabba-uttag/">casino med snabba uttag</a>, eller se alla casinon med svensk licens på <a href="/">startsidan</a>.</p>
'''

FAQ = [
    ("Vad betyder casino utan omsättningskrav?",
     "Att du kan ta ut dina pengar och vinster direkt, utan att först spela om en bonus ett visst antal gånger. Det gäller casinon som saknar bonus, och bonusar eller free spins där vinsterna betalas ut som riktiga pengar."),
    ("Vilka casinon har inga omsättningskrav?",
     "Bland de casinon vi har granskat saknar Snurr Casino, Svajpa och just nu Snabbare välkomstbonus, och därmed omsättningskrav. Paf ger 99 free spins där vinsterna är dina direkt. Alla har svensk licens. Vi fyller på listan när vi har läst fler casinons villkor."),
    ("Kan jag tacka nej till en casinobonus?",
     "Ja, på de flesta casinon är välkomstbonusen frivillig. Då gäller inga omsättningskrav på dina insatta pengar. Kontrollera hur du väljer bort bonusen innan du gör din första insättning."),
    ("Hur räknar man ut omsättningskravet?",
     "Multiplicera bonusbeloppet med kravet. En bonus på 500 kr med 30x omsättningskrav kräver att du satsar 15 000 kr. Räknas kravet på bonus plus insättning blir summan dubbelt så stor."),
    ("Får svenska casinon ge bonus flera gånger?",
     "Nej. Enligt spellagen får ett casino med svensk licens bara erbjuda bonus första gången du spelar hos dem."),
]


def build():
    return page(
        "/casino-utan-omsattningskrav/",
        f"Casino utan omsättningskrav {YEAR} – spela utan bonusvillkor | GoToCasino.se",
        "Casino utan omsättningskrav: casinon med svensk licens utan bonusvillkor, vad omsättningskrav kostar dig och tre sätt att spela och ta ut pengar fritt.",
        f"Casino utan omsättningskrav {YEAR}",
        "Casino utan omsättningskrav",
        "Uppdaterad 15 december 2026 · Bara casinon med svensk licens",
        BODY, FAQ,
        crumbs=[("Start", "/"), ("Casino utan omsättningskrav", "/casino-utan-omsattningskrav/")])

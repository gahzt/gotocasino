# Bygger /nya-casinon/ och /casino-med-trustly/. Bara casinon med svensk licens vars sidor vi själva har läst.
from common import page

RG = ('<p class="rgline">18+ | Spela ansvarsfullt | <a href="https://stodlinjen.se/">www.stodlinjen.se</a> | '
      'Regler och villkor gäller</p>')


def cards(rows):
    out = []
    for name, rev, url, txt in rows:
        links = (f'<a href="{rev}">Läs recensionen</a> · ' if rev else "") + \
                f'<a href="{url}" rel="nofollow noopener" target="_blank">Till {name}</a>'
        out.append(f'<li><h3>{name}</h3><p>{txt}</p><p>{links}</p>{RG}</li>')
    return '<ul class="cards">' + "".join(out) + "</ul>"


# ---------- Nya casinon ----------
# Sorterade efter när licensen går ut (senast först). Svenska licenser gäller i högst fem år.
NYA = [
    ("Lodur", "/recensioner/lodur/", "https://www.lodur.se/",
     "Licens nr 25Si2007 till 17 december 2030. Nordiskt tema och över 5 600 spel. 100 % upp till 2 500 kr med 20x omsättning på bonus plus insättning."),
    ("Mega Riches", "/recensioner/mega-riches/", "https://www.megariches.com/",
     "Licens nr 24Si2361 utfärdad 1 april 2025. 150 free spins över fem veckor och en bonus som betalas ut 25 kr i taget utan att låsa dina pengar."),
    ("Jubla", "/recensioner/jubla/", "https://jubla.se/",
     "Licens till 3 mars 2030. Casino och betting med BankID, Swish och Trustly. Ingen välkomstbonus och inga avgifter. Åldersgräns 21 år."),
    ("Snurr Casino", "/recensioner/snurr-casino/", "https://www.snurrcasino.se/",
     "Licens nr 24Si2150 från 1 mars 2025. Ingen bonus alls, BankID-inloggning och uttag direkt med Swish."),
    ("BetMGM", "/recensioner/betmgm/", "https://www.betmgm.se/",
     "Licens nr 24Si1633 från 16 oktober 2024. 100 % upp till 4 000 kr + 200 free spins efter 20x omsättning av insättningen."),
    ("Golden Bull", "/recensioner/golden-bull/", "https://www.goldenbull.se/",
     "Licens nr 24Si1125 från 1 september 2024. Drivs av Paf-koncernen. Swish, Trustly och PayPal, 100 % upp till 500 kr med 30x krav."),
    ("Kungaslottet", "/recensioner/kungaslottet/", "https://www.kungaslottet.se/",
     "Licens nr 23Si1998 från 5 december 2023. 150 free spins och en bonus som betalas ut 25 kr per 3 125 kr i insatser."),
    ("One Rush", "/recensioner/one-rush/", "https://onerush.com/se",
     "Licens till 2 oktober 2028. Casino och betting med Swish, Trustly och Zimpler. Ingen välkomstbonus. Åldersgräns 21 år."),
]

# Kort version för startsidans sektion "Nya casinon" (de sex första i NYA).
# (namn, licensrad, erbjudande, villkor) – samma kontrollerade uppgifter som ovan.
NYA_START = {
    "Lodur": ("Licens till 17 dec 2030", "100 % upp till 2 500 kr",
              "20x omsättning på bonus + insättning. Över 5 600 spel."),
    "Mega Riches": ("Licens sedan 1 apr 2025", "150 free spins över fem veckor",
                    "Bonusen betalas ut 25 kr i taget och kräver höga insatser. Läs villkoren."),
    "Jubla": ("Licens till 3 mar 2030", "Ingen välkomstbonus",
              "BankID, Swish och Trustly utan avgifter. Från 21 år."),
    "Snurr Casino": ("Licens sedan 1 mar 2025", "Ingen bonus – inga omsättningskrav",
                     "BankID-inloggning och uttag direkt med Swish."),
    "BetMGM": ("Licens sedan 16 okt 2024", "100 % upp till 4 000 kr + 200 free spins",
               "Bonusen fås efter 20x omsättning av insättningen."),
    "Golden Bull": ("Licens sedan 1 sep 2024", "100 % upp till 500 kr",
                    "30x omsättningskrav. Swish, Trustly och PayPal."),
}
NEW_NAMES = {n for n, *_ in NYA}


NYA_BODY = f'''
<p>Här listar vi nyare casinon med svensk licens från Spelinspektionen. Vi har själva läst varje casinos sajt och bonusvillkor, och kontrollerat licensen mot Spelinspektionens register. Casinon utan svensk licens tar vi aldrig med.</p>

<h2>Nya casinon med svensk licens</h2>
<p>En svensk spellicens gäller i högst fem år. Därför sorterar vi efter när licensen går ut: ju senare, desto nyare är licensen oftast.</p>
{cards(NYA)}
<p class="note">Kontrollerat mot casinonas egna sidor och Spelinspektionens licensregister 16 december 2026. Erbjudanden kan ändras, så läs alltid villkoren hos casinot.</p>

<p>Vill du veta vilka casinon som har fått licens men inte öppnat än? Se <a href="/kommande-casinon/">kommande casinon</a>.</p>

<h2>Vad ska man tänka på med ett nytt casino?</h2>
<ul class="plain">
<li><strong>Kontrollera licensen.</strong> Ett nytt casino ska ha svensk licens och visa licensnummer och bolag längst ner på sidan. Du kan själv söka på webbadressen i Spelinspektionens licensregister.</li>
<li><strong>Läs bonusvillkoren.</strong> Nya casinon lockar ofta med stora belopp. Kungaslottet och Mega Riches har bonusar på 20 000–25 000 kr, men de betalas ut 25 kr i taget och kräver miljontals kronor i insatser. Räkna alltid ut vad kravet kostar.</li>
<li><strong>Se på åldersgränsen.</strong> Jubla och One Rush släpper bara in spelare över 21 år, och Spelklubbens bonus kräver 25 år.</li>
<li><strong>Kolla betalningarna.</strong> De flesta nya casinon har Swish och Trustly och låter dig logga in med BankID. Läs mer om <a href="/casino-med-trustly/">casino med Trustly</a> och <a href="/casino-med-swish/">casino med Swish</a>.</li>
</ul>

<h2>Får nya casinon ge bonus?</h2>
<p>Ja, men enligt spellagen bara första gången du spelar hos dem. Det gäller per licens, så ett nytt casino från ett bolag där du redan har spelat kan ibland säga nej till en ny bonus. Vinster hos casinon med svensk licens är skattefria, och alla måste vara anslutna till Spelpaus.</p>
'''

NYA_FAQ = [
    ("Vilka är de nyaste casinona i Sverige?",
     "Bland de casinon vi har granskat har Lodur, Mega Riches, Jubla och Snurr Casino licenser som gäller till 2030. Mega Riches fick sin licens 1 april 2025 och Snurr 1 mars 2025. Alla har svensk licens från Spelinspektionen."),
    ("Är nya casinon säkra?",
     "Ett nytt casino med svensk licens följer samma regler som de stora: Spelpaus, insättningsgränser och skattefria vinster. Kontrollera alltid licensen i Spelinspektionens register innan du spelar."),
    ("Har nya casinon bättre bonusar?",
     "Inte alltid. Stora belopp kan ha höga krav. Kungaslottets bonus på 20 000 kr kräver till exempel 2,5 miljoner kr i insatser. Jubla och One Rush har ingen bonus alls."),
]


def build_nya():
    return page(
        "/nya-casinon/",
        "Nya casinon 2027 – med svensk licens och granskade villkor | GoToCasino.se",
        "Nya casinon 2027 med svensk licens: Lodur, Mega Riches, Jubla, BetMGM, Golden Bull och fler. Vi har läst villkoren och kontrollerat licensen.",
        "Nya casinon 2027",
        "Nya casinon 2027",
        "Uppdaterad 16 december 2026 · Bara casinon med svensk licens",
        NYA_BODY, NYA_FAQ,
        crumbs=[("Start", "/"), ("Nya casinon", "/nya-casinon/")])


# ---------- Trustly ----------
TRUSTLY = [
    ("Jalla Casino", "/recensioner/jalla-casino/", "https://www.jallacasino.se/",
     "Pay and play med BankID. Swish och Trustly, uttag i regel inom några minuter enligt casinot. 100 free spins på Pirots 5."),
    ("Golden Bull", "/recensioner/golden-bull/", "https://www.goldenbull.se/",
     "Paf-ägt. Registrering med BankID, Trustly, Swish och PayPal. 100 % upp till 500 kr med 30x krav."),
    ("Jubla", "/recensioner/jubla/", "https://jubla.se/",
     "BankID, Swish och Trustly utan avgifter. Ingen bonus och normalt ingen extra verifiering före uttag. Från 21 år."),
    ("One Rush", "/recensioner/one-rush/", "https://onerush.com/se",
     "BankID, Swish, Trustly och Zimpler. Ingen bonus. Från 21 år."),
    ("BetMGM", "/recensioner/betmgm/", "https://www.betmgm.se/",
     "Swish och Trustly. 100 % upp till 4 000 kr + 200 free spins efter 20x omsättning av insättningen."),
    ("Unibet", "/recensioner/unibet/", "https://www.unibet.se/",
     "Trustly, Swish, Apple Pay och kort. 50 free spins med 1x omsättning eller 100 % upp till 1 000 kr."),
    ("Paf", "/recensioner/paf/", "https://www.paf.se/",
     "Trustly, Swish och Apple Pay. 99 free spins där vinsterna är dina direkt."),
    ("Maria Casino", "/recensioner/maria-casino/", "https://www.mariacasino.se/",
     "Trustly, Swish och Apple Pay. Casino, live casino och bingo."),
    ("Expekt", "/recensioner/expekt/", "https://www.expekt.se/",
     "Trustly, Swish och kort. Uttag inom några minuter enligt casinot."),
    ("Lucky Casino", "/recensioner/lucky-casino/", "https://www.luckycasino.com/",
     "Trustly, Swish och kort. Ingen bonus och över 4 000 spel."),
    ("Hajper", "/recensioner/hajper/", "https://www.hajper.com/", "Trustly och Swish. Casino, live casino och betting."),
    ("Snabbare", "/recensioner/snabbare/", "https://www.snabbare.com/", "Trustly och Swish. Uttag inom 15 minuter enligt casinot."),
    ("ComeOn", "/recensioner/comeon/", "https://www.comeon.com/", "Trustly och Swish. Casino, live casino och sport."),
    ("Körba", "/recensioner/korba/", "https://körba.se/", "Trustly och Swish. Ingen bonus, drivs av Paf."),
    ("Reviant", "/recensioner/reviant/", "https://www.reviant.com/", "Trustly och Swish. Casino, live casino och betting."),
    ("Cherry Casino", "/recensioner/cherry-casino/", "https://www.cherry.com/", "Trustly, Swish och kort."),
]

TRUSTLY_BODY = f'''
<p>Trustly är en svensk betaltjänst som flyttar pengar direkt mellan ditt bankkonto och casinot. Du loggar in i din egen bank med BankID, och pengarna går över utan kort eller e-plånbok. Här listar vi casinon med svensk licens som tar emot Trustly, enligt deras egna sidor.</p>

<h2>Casinon med Trustly</h2>
<p>De första fyra är nyare casinon där du skapar konto med BankID. Längre ner finns de större, etablerade casinona.</p>
{cards(TRUSTLY)}
<p class="note">Betalmetoderna kontrollerade på casinonas egna sidor i december 2026. Utbudet kan ändras, så kontrollera i kassan innan du sätter in.</p>

<h2>Så fungerar Trustly på casino</h2>
<ol>
<li>Välj Trustly i casinots kassa och ange belopp.</li>
<li>Välj din bank och logga in med BankID.</li>
<li>Godkänn betalningen. Pengarna syns på ditt spelkonto direkt.</li>
</ol>
<p>Vid uttag går pengarna samma väg tillbaka till ditt bankkonto. Hur snabbt det går beror på casinots handläggning och din bank. Flera casinon anger uttag inom minuter, men kontrollera alltid vad just ditt casino lovar.</p>

<h2>Trustly och pay and play</h2>
<p>Många casinon använder Trustly för att skapa ditt konto automatiskt. När du gör din första insättning hämtar casinot dina uppgifter från banken, så du slipper fylla i formulär. Det kallas ofta pay and play eller casino utan konto. Du har ändå ett konto med insättningsgränser och Spelpaus, eftersom svensk lag kräver det.</p>

<h2>Fördelar och nackdelar med Trustly</h2>
<ul class="plain">
<li><strong>+</strong> Inget kort eller e-plånbok behövs, bara bankkonto och BankID.</li>
<li><strong>+</strong> Fungerar med de flesta svenska banker.</li>
<li><strong>+</strong> Samma metod för insättning och uttag.</li>
<li><strong>−</strong> Uttagstiden beror på casinot och banken, och kan ta längre tid än Swish.</li>
<li><strong>−</strong> Kräver att du loggar in i din bank vid varje insättning.</li>
</ul>

<h2>Trustly eller Swish?</h2>
<p>Båda är snabba och kräver BankID. Swish är oftast enklast i mobilen, medan Trustly fungerar på fler casinon och för större belopp. Se vår lista över <a href="/casino-med-swish/">casino med Swish</a> eller jämför uttagstider i guiden om <a href="/casino-med-snabba-uttag/">casino med snabba uttag</a>.</p>
'''

TRUSTLY_FAQ = [
    ("Vilka casinon har Trustly?",
     "Bland de casinon vi har granskat tar bland annat Unibet, Paf, Maria Casino, Expekt, Lucky Casino, BetMGM, Golden Bull, Jalla Casino, Jubla och One Rush emot Trustly. Alla har svensk licens."),
    ("Kostar det något att betala med Trustly på casino?",
     "Trustly tar normalt ingen avgift av dig. Vissa casinon kan ha egna avgifter, så kontrollera casinots villkor. Jubla anger till exempel att de inte tar några avgifter alls."),
    ("Är Trustly säkert?",
     "Du loggar in i din egen bank med BankID, och casinot får aldrig dina bankuppgifter. Trustly står under tillsyn som betalningsinstitut."),
    ("Kan jag ta ut vinster med Trustly?",
     "Ja. Uttag går tillbaka till samma bankkonto. Tiden beror på casinots handläggning och din bank."),
]


def build_trustly():
    return page(
        "/casino-med-trustly/",
        "Casino med Trustly 2027 – insättning och uttag via banken | GoToCasino.se",
        "Casino med Trustly: casinon med svensk licens som tar Trustly, hur insättning och uttag fungerar och skillnaden mot Swish. Kontrollerat december 2026.",
        "Casino med Trustly 2027",
        "Casino med Trustly",
        "Uppdaterad 16 december 2026 · Bara casinon med svensk licens",
        TRUSTLY_BODY, TRUSTLY_FAQ,
        crumbs=[("Start", "/"), ("Casino med Trustly", "/casino-med-trustly/")])

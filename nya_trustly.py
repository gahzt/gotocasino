# Bygger /nya-casinon/ och /casino-med-trustly/. Bara casinon med svensk licens vars sidor vi själva har läst.
from common import page
from common import YEAR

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
    ("Casinolinjen", "/recensioner/casinolinjen/", "https://www.casinolinjen.se/",
     "Licens nr 26Si612 från 17 november 2026, nyast av alla vi har granskat. BankID, Swish och Trustly, uttag med Swish direkt och minsta uttag 100 kr."),
    ("Reviant", "/recensioner/reviant/", "https://www.reviant.com/",
     "Licens nr 26Si303 från 2 april 2026. 300 % upp till 750 kr + 25 free spins med 20x omsättning, bara för spelare över 25 år."),
    ("Storspelare", "/recensioner/storspelare/", "https://www.storspelare.se/",
     "Ny licens nr 25Si938 från 20 januari 2026. Casino, live casino och poker. 10 free spins på Book of Dead utan insättning, 1x omsättning."),
    ("Bingo.com", "/recensioner/bingo-com/", "https://se.bingo.com/",
     "Ny licens nr 25Si940 från 20 januari 2026. Bingo, casino och poker. 10 free spins på Starburst utan insättning, 1x omsättning."),
    ("Lodur", "/recensioner/lodur/", "https://www.lodur.se/",
     "Licens nr 25Si2007 från 18 december 2025, lanserades i februari 2026. Nordiskt tema och över 5 600 spel. 100 % upp till 2 500 kr med 20x omsättning på bonus plus insättning."),
    ("Mega Riches", "/recensioner/mega-riches/", "https://www.megariches.com/",
     "Licens nr 24Si2361 utfärdad 1 april 2025. 150 free spins över fem veckor och en bonus som betalas ut 25 kr i taget utan att låsa dina pengar."),
    ("Jubla", "/recensioner/jubla/", "https://jubla.se/",
     "Licens till 3 mars 2030. Casino och betting med BankID, Swish och Trustly. Ingen välkomstbonus och inga avgifter. Åldersgräns 21 år."),
    ("Snurr Casino", "/recensioner/snurr-casino/", "https://www.snurrcasino.se/",
     "Licens nr 24Si2150 från 1 mars 2025. Ingen bonus alls, BankID-inloggning och uttag direkt med Swish."),
    ("Wunderino", "/recensioner/wunderino/", "https://www.wunderino.se/",
     "Licens nr 24Si2404 från 20 februari 2025. Över 4 000 spel, Swish och Trustly. 100 % upp till 2 000 kr med 35x omsättning på bonusen."),
    ("Körba", "/recensioner/korba/", "https://körba.se/",
     "Ny sajt från Paf på Pafs licens. Ingen välkomstbonus, Swish och Trustly och uttag med Swish direkt."),
    ("Svajpa", "/recensioner/svajpa/", "https://www.svajpa.se/",
     "Ny sajt från Paf på Pafs licens. Ingen välkomstbonus, Swish, Trustly, Apple Pay och kort, uttag med Swish direkt."),
]

# Casinon som öppnade 2023–2024. Visas längre ner, utan Nytt-etikett (Manne 16 dec: känns inte nya).
ALDRE = [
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
    "Casinolinjen": ("Licens sedan 17 nov 2026", "Ingen bonus visas än",
                     "Uttag med Swish direkt. Minsta insättning och uttag 100 kr."),
    "Storspelare": ("Ny licens sedan 20 jan 2026", "10 free spins utan insättning",
                    "1x omsättning på vinsterna, 60 dagar. Book of Dead, 2 kr per spinn."),
    "Bingo.com": ("Ny licens sedan 20 jan 2026", "10 free spins utan insättning",
                  "1x omsättning, maxinsats 25 kr, 60 dagar. Starburst, 2 kr per spinn."),
    "Wunderino": ("Licens sedan 20 feb 2025", "100 % upp till 2 000 kr",
                  "35x omsättning på bonusen inom 60 dagar. Minsta insättning 100 kr."),
    "Reviant": ("Licens sedan 2 apr 2026", "300 % upp till 750 kr + 25 free spins",
                "20x omsättning, maxinsats 30 kr, 60 dagar. Bonusen bara för spelare över 25 år."),
    "Körba": ("Ny sajt från Paf", "Ingen bonus – inga omsättningskrav",
              "Uttag med Swish direkt, Trustly oftast samma dag."),
    "Svajpa": ("Ny sajt från Paf", "Ingen bonus – inga omsättningskrav",
               "Minsta insättning 100 kr, minsta uttag 200 kr."),
    "Lodur": ("Öppnade feb 2026", "100 % upp till 2 500 kr",
              "20x omsättning på bonus + insättning. Minsta insättning 100 kr."),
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
    "Kungaslottet": ("Licens sedan 5 dec 2023", "150 free spins",
                     "Vinsterna omsätts 35x inom 60 dagar. Bonusen upp till 20 000 kr betalas ut 25 kr per 3 125 kr i insatser."),
    "One Rush": ("Licens till 2 okt 2028", "Ingen välkomstbonus",
                 "Inga bonusvillkor att uppfylla. Från 21 år."),
}

# Punkter på /nya-casinon/ (från våra recensioner, lästa på casinonas egna sidor 15–16 dec 2026).
NYA_PUNKTER = {
    "Casinolinjen": ["BankID, Swish och Trustly", "Över 3 500 spel", "Egen jackpott, Miljonstationen"],
    "Storspelare": ["Logga in med BankID", "Casino, live casino och poker", "Chatt 08–24"],
    "Bingo.com": ["Bingo, casino och poker", "Logga in med BankID", "Swish-uttag oftast inom minuter"],
    "Wunderino": ["Över 4 000 spel", "Swish och Trustly", "App för iPhone och Android"],
    "Reviant": ["BankID, Swish och Trustly", "Casino, live casino och betting", "Kundtjänst via chatt, e-post och telefon"],
    "Körba": ["Swish och Trustly", "Uttag direkt med Swish", "Slots och live casino"],
    "Svajpa": ["Swish, Trustly, Apple Pay och kort", "Uttag direkt med Swish", "Egen jackpott, Svajpa Jackpot"],
    "Lodur": ["Över 5 600 spel, varav cirka 4 200 slots", "Swish och Zimpler", "Kundtjänst på telefon dygnet runt"],
    "Mega Riches": ["Casino, live casino, jackpottar och sport", "Free spins på Ancient Fortunes Poseidon Megaways", "Minsta insättning 100 kr"],
    "Jubla": ["BankID, Swish och Trustly", "Inga avgifter enligt Jubla", "Casino, live casino och betting"],
    "Snurr Casino": ["Logga in med BankID", "Uttag direkt med Swish", "Egen jackpott i fyra nivåer"],
    "BetMGM": ["200 free spins på Pirots 5", "Swish och Trustly", "Casino, live casino och sport"],
    "Golden Bull": ["Drivs av Paf-koncernen", "Swish, Trustly och PayPal", "Casino, live casino och betting"],
    "Kungaslottet": ["Free spins på Deeper Money Bass", "Minsta insättning 100 kr", "Casino, live casino och betting"],
    "One Rush": ["Swish, Trustly och Zimpler", "Casino, live casino och betting", "Från 21 år"],
}


# Etikett per casino: bara sådant vi kan belägga (licensregistret, casinots egna sidor).
NYA_ETIKETT = {"Casinolinjen": "Nyast licens", "Storspelare": "Gratis free spins", "Bingo.com": "Gratis free spins",
               "Wunderino": "Över 4 000 spel", "Reviant": "Licens april 2026", "Lodur": "Över 5 600 spel", "Mega Riches": "Bonusen låser inte dina pengar",
               "Jubla": "Inga avgifter", "Snurr Casino": "Direktuttag med Swish", "Körba": "Direktuttag med Swish",
               "Svajpa": "Utan omsättningskrav"}
NYA_AR = {"Casinolinjen": "Nytt 2026", "Storspelare": "Ny licens 2026", "Bingo.com": "Ny licens 2026", "Wunderino": "Nytt 2025", "Reviant": "Nytt 2026", "Lodur": "Nytt 2026", "Mega Riches": "Nytt 2025", "Jubla": "Nytt 2025",
          "Snurr Casino": "Nytt 2025", "Körba": "Ny sajt", "Svajpa": "Ny sajt"}


def rika_kort(rows):
    """Inbjudande kort för /nya-casinon/: namn, Nytt, licens, punkter, erbjudande, stor knapp."""
    from html import escape as e
    out = []
    for i, (name, rev, url, _) in enumerate(rows, 1):
        lic, offer, terms = NYA_START[name]
        ini = "".join(w[0] for w in name.split()[:2]).upper()
        pts = "".join(f"<li>{e(x)}</li>" for x in NYA_PUNKTER[name])
        out.append(
            f'<li class="nk" id="{rev.strip("/").split("/")[-1]}">' +
            (f'<span class="nk-et">★ {e(NYA_ETIKETT[name])}</span>' if name in NYA_ETIKETT else '') +
            f'<div class="nk-top"><div class="nk-lg" aria-hidden="true">{e(ini)}</div>'
            f'<div class="nk-inf"><h3>{e(name)} <span class="nytt">{e(NYA_AR.get(name, "Nytt"))}</span></h3><p class="nk-lic">{e(lic)}<span class="nk-sv"> · Svensk licens</span></p>'
            f'<ul class="nk-ck">{pts}</ul></div>'
            f'<div class="nk-of"><p class="nk-bon">{e(offer)}</p><p class="nk-tm">{e(terms)}</p>'
            f'<a class="nk-cta" href="{e(url)}" rel="nofollow noopener" target="_blank">Till {e(name)} <b>→</b></a>'
            f'<a class="nk-rev" href="{rev}">Läs recensionen</a></div></div>'
            f'<p class="nk-rg">18+ · Spela ansvarsfullt · <a href="https://stodlinjen.se/">stodlinjen.se</a> · '
            f'<a href="https://www.spelpaus.se/">spelpaus.se</a> · Regler och villkor gäller</p></li>')
    return '<ol class="nks">' + "".join(out) + "</ol>"


NK_CSS = """<style>
main.text{max-width:none}
.nytt{display:inline-block;margin-left:6px;padding:2px 8px;border-radius:999px;background:#16a34a;color:#fff;font:800 11px/1.5 system-ui;letter-spacing:.05em;text-transform:uppercase;vertical-align:middle}
.nyhero{background:linear-gradient(135deg,#1d2a4a,#141b2e);border:1px solid #2b3347;border-radius:16px;padding:18px 20px;margin:10px 0 18px}
.nyhero p{margin:0 0 12px;font-size:16px}
.nyfakta{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.nyfakta li{background:#132a1e;border:1px solid #16a34a;color:#d9fbe5;border-radius:999px;padding:6px 12px;font:700 13px system-ui}
.nyhopp{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}
.nyhopp a{background:#232c41;border:1px solid #3e4964;color:#fff;border-radius:10px;padding:8px 12px;font:700 14px system-ui;text-decoration:none}
.nyhopp a:hover{border-color:#FF8A00}
.nks{list-style:none;margin:16px 0;padding:0;display:grid;gap:24px;counter-reset:nk}
.nk-et{position:absolute;top:-11px;left:16px;background:#facc15;color:#1a1100;font:800 12px/1 system-ui;padding:6px 10px;border-radius:999px;box-shadow:0 2px 0 rgba(0,0,0,.35)}
.nks{margin-top:22px}.nk{background:#1a2233;border:1px solid #2b3347;border-radius:16px;padding:18px;position:relative;scroll-margin-top:16px}
.nk:hover{border-color:#5b6788}
.nk-top{display:grid;grid-template-columns:84px 1fr 260px;gap:18px;align-items:center}
.nk-lg{width:84px;height:84px;border-radius:16px;background:linear-gradient(135deg,#FF8A00,#c2410c);color:#1a1100;display:grid;place-items:center;font:900 30px system-ui}
.nk-inf h3{margin:0;font-size:22px}
.nk-lic{margin:4px 0 8px;color:#b4bccf;font-size:13px}
.nk-ck{list-style:none;margin:0;padding:0;font-size:14px;line-height:1.7}
.nk-ck li::before{content:"✓ ";color:#4ade80;font-weight:800}
.nk-bon{margin:0;font:800 20px/1.25 system-ui;color:#fff}
.nk-tm{margin:6px 0 10px;font-size:12px;line-height:1.45;color:#b4bccf}
.nk-cta{display:block;text-align:center;background:#FF8A00;color:#1a1100 !important;font:800 17px system-ui;padding:13px 16px;border-radius:12px;text-decoration:none !important}
.nk-cta:hover{background:#ffa133}
.nk-rev{display:block;text-align:center;margin-top:8px;font-size:14px}
.nk-rg{margin:14px 0 0;padding-top:10px;border-top:1px solid #2b3347;font-size:12px;color:#b4bccf}
.nk-rg a{color:inherit}
@media (max-width:760px){.nk-top{grid-template-columns:60px 1fr}.nk-lg{width:60px;height:60px;font-size:22px}.nk-of{grid-column:1/-1}.nk-inf h3{font-size:20px}}
@media (max-width:600px){
.ad{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:5px 0}.ad .adl{display:none}.ad .ads{display:inline!important}
header{flex-wrap:nowrap;gap:10px;padding:8px 0 0}.logo{font-size:18px;flex-shrink:0}
.hdr-r{display:flex;gap:12px;overflow-x:auto;white-space:nowrap;scrollbar-width:none;font-size:14px;align-items:center}.hdr-r::-webkit-scrollbar{display:none}.hdr-r a:first-child{padding:5px 11px!important}
main.text{padding-top:4px}main.text .meta{margin:4px 0}main.text h1{font-size:26px;margin:6px 0 2px}
.nyhero{padding:10px 12px;margin:8px 0 10px;border-radius:12px}.nyhero p{font-size:13px;line-height:1.45;margin:0 0 8px}
.nyfakta{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;gap:6px;margin:0 -12px;padding:0 12px}.nyfakta::-webkit-scrollbar{display:none}
.nyfakta li{flex:0 0 auto;white-space:nowrap;font-size:12px;padding:4px 10px}
.nks{margin-top:18px;gap:18px}.nk{padding:20px 12px 10px;border-radius:12px}
.nk-top{grid-template-columns:44px 1fr;gap:8px 10px;align-items:start}.nk-lg{width:44px;height:44px;font-size:18px;border-radius:10px}
.nk-inf h3{font-size:18px}.nk-lic{font-size:12px;margin:2px 0 4px}.nk-ck{font-size:13px;line-height:1.5}.nk-ck li:nth-child(n+3){display:none}
.nk-bon{font-size:17px}.nk-tm{font-size:11px;margin:3px 0 8px}.nk-cta{padding:10px 14px;font-size:16px}.nk-rev{font-size:13px;margin-top:5px}
.nk-rg{margin-top:8px;padding-top:6px;font-size:11px}
.nyhero{background:none;border:0;padding:0;margin:8px 0 6px}.nyhero p{display:none}.nyfakta{margin:0;padding:0}.nyfakta .nf-lic{display:none}.nk-sv{display:none}
}
</style>"""

NEW_NAMES = {n for n, *_ in NYA}


NYA_BODY = f'''
{NK_CSS}
<div class="nyhero"><p>Här är de nyare casinona med svensk licens som vi har granskat. Vi har läst varje casinos egen sajt och bonusvillkor, och kontrollerat licensen hos Spelinspektionen.</p>
<ul class="nyfakta"><li>✓ {len(NYA)} nya casinon</li><li class="nf-lic">✓ Alla med svensk licens</li><li class="nf-lic">✓ Licens eller lansering 2025–2026</li><li>✓ Villkoren lästa 16–17 dec 2026</li><li>✓ Skattefria vinster</li></ul></div>

{rika_kort(NYA)}
<p class="note">Sorterade efter hur ny licensen är. Storspelare och Bingo.com är äldre varumärken som fick en ny svensk licens i januari 2026. Körba och Svajpa är nya sajter som drivs på Pafs befintliga licens. Erbjudanden kan ändras, så läs alltid villkoren hos casinot.</p>

<h2 id="snabbguide">Nya casinon efter vad du letar efter</h2>
<p>Snabb sortering av de nya casinona ovan. Uppgifterna kommer från casinonas egna sajter och villkor, kontrollerade i december 2026.</p>
<h3 id="swish">Nya casinon med Swish</h3>
<p><a href="/recensioner/casinolinjen/">Casinolinjen</a>, <a href="/recensioner/reviant/">Reviant</a>, <a href="/recensioner/storspelare/">Storspelare</a>, <a href="/recensioner/lodur/">Lodur</a>, <a href="/recensioner/jubla/">Jubla</a>, <a href="/recensioner/snurr-casino/">Snurr Casino</a>, <a href="/recensioner/wunderino/">Wunderino</a>, <a href="/recensioner/korba/">Körba</a> och <a href="/recensioner/svajpa/">Svajpa</a>. Casinolinjen, Snurr, Körba och Svajpa betalar dessutom ut direkt med Swish. Fler casinon med Swish finns i guiden <a href="/casino-med-swish/">casino med Swish</a>.</p>
<h3 id="utan-bonus">Nya casinon utan bonus och omsättningskrav</h3>
<p><a href="/recensioner/jubla/">Jubla</a>, <a href="/recensioner/snurr-casino/">Snurr Casino</a>, <a href="/recensioner/korba/">Körba</a> och <a href="/recensioner/svajpa/">Svajpa</a> har ingen välkomstbonus, och <a href="/recensioner/casinolinjen/">Casinolinjen</a> visar inget erbjudande än. Det du sätter in kan du ta ut när du vill. Läs mer om <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a>.</p>
<h3 id="bankid">Nya casinon med BankID</h3>
<p><a href="/recensioner/casinolinjen/">Casinolinjen</a>, <a href="/recensioner/reviant/">Reviant</a>, <a href="/recensioner/storspelare/">Storspelare</a>, <a href="/recensioner/bingo-com/">Bingo.com</a>, <a href="/recensioner/lodur/">Lodur</a>, <a href="/recensioner/jubla/">Jubla</a>, <a href="/recensioner/snurr-casino/">Snurr Casino</a> och <a href="/recensioner/wunderino/">Wunderino</a> visar inloggning eller registrering med BankID på sin sajt.</p>
<h3 id="med-bonus">Nya casinon med välkomstbonus</h3>
<p><a href="/recensioner/reviant/">Reviant</a> (300 % upp till 750 kr + 25 free spins, 20x, bara över 25 år), <a href="/recensioner/lodur/">Lodur</a> (100 % upp till 2 500 kr, 20x på bonus plus insättning) , <a href="/recensioner/mega-riches/">Mega Riches</a> (150 free spins över fem veckor) och <a href="/recensioner/wunderino/">Wunderino</a> (100 % upp till 2 000 kr, 35x). <a href="/recensioner/storspelare/">Storspelare</a> och <a href="/recensioner/bingo-com/">Bingo.com</a> ger 10 free spins utan insättning med bara 1x omsättning. Räkna alltid ut vad omsättningskravet kostar innan du tackar ja.</p>

<h2>Öppnade 2023–2024</h2>
<p>De här casinona är inte helt nya längre, men få jämförelsesajter har granskat dem.</p>
{cards(ALDRE)}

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
     "Bland de casinon vi har granskat är Casinolinjen nyast, med licens från 17 november 2026. Reviant fick licens i april 2026 och Storspelare och Bingo.com en ny licens i januari 2026. Lodur fick licens i december 2025 och öppnade i februari 2026. Mega Riches, Jubla, Snurr Casino och Wunderino fick licens 2025, och Körba och Svajpa är nya sajter från Paf. Alla har svensk licens från Spelinspektionen."),
    ("Är nya casinon säkra?",
     "Ett nytt casino med svensk licens följer samma regler som de stora: Spelpaus, insättningsgränser och skattefria vinster. Kontrollera alltid licensen i Spelinspektionens register innan du spelar."),
    ("Vilka nya casinon har Swish?",
     "Casinolinjen, Reviant, Storspelare, Lodur, Jubla, Snurr Casino, Wunderino, Körba och Svajpa har Swish enligt sina egna sajter. Casinolinjen, Snurr, Körba och Svajpa betalar också ut direkt med Swish."),
    ("Finns det nya casinon utan bonus?",
     "Ja. Jubla, Snurr Casino, Körba och Svajpa har ingen välkomstbonus och därmed inga omsättningskrav."),
    ("Har nya casinon bättre bonusar?",
     "Inte alltid. Stora belopp kan ha höga krav. Kungaslottets bonus på 20 000 kr kräver till exempel 2,5 miljoner kr i insatser. Jubla och One Rush har ingen bonus alls."),
]


def build_nya():
    return page(
        "/nya-casinon/",
        "Nya casinon 2027 – med svensk licens och granskade villkor | GoToCasino.se",
        "Nya casinon 2027 med svensk licens: Casinolinjen, Reviant, Storspelare, Lodur, Wunderino, Jubla och fler. Vi har läst villkoren och kontrollerat licensen.",
        f"Nya casinon {YEAR}",
        f"Nya casinon {YEAR}",
        "Uppdaterad 17 december 2026 · Bara casinon med svensk licens",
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
        f"Casino med Trustly {YEAR} – insättning och uttag via banken | GoToCasino.se",
        "Casino med Trustly: casinon med svensk licens som tar Trustly, hur insättning och uttag fungerar och skillnaden mot Swish. Kontrollerat december 2026.",
        f"Casino med Trustly {YEAR}",
        "Casino med Trustly",
        "Uppdaterad 16 december 2026 · Bara casinon med svensk licens",
        TRUSTLY_BODY, TRUSTLY_FAQ,
        crumbs=[("Start", "/"), ("Casino med Trustly", "/casino-med-trustly/")])

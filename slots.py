# Bygger /slots/ (översikt) och en sida per slot med RTP per casino.
# Regler: bara RTP som Paf och Svenska Spel Casino visar öppet på sina egna spelsidor. Allt annat = "oklar".
# Casinon i tabellerna står i bokstavsordning, oavsett ersättning. Skriv aldrig att högre RTP gör att man vinner mer.
# Spelfakta från leverantörernas egna sidor. Kontrollerat 18 december 2026.
import html

from common import page, YEAR
from listor import links, table

e = html.escape
UPDATED = "19 december 2026"
CHECKED = "18 december 2026"

PAF_RTP = "https://support.paf.se/hc/sv/articles/15720308018844-Vad-%C3%A4r-Return-To-Player-RTP-och-hur-hittar-jag-det"
LICENS = {
    "Betsson": "https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licensurl/?url=betsson.com",
    "LeoVegas": "https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licensurl/?url=leovegas.com",
    "Paf": "https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licensurl/?url=paf.se",
    "Svenska Spel Casino": "https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licensurl/?url=svenskaspel.se",
    "Videoslots": "https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licensurl/?url=videoslots.com",
}
SVS = "https://spela.svenskaspel.se/casino/info/"
BETSSON = "https://www.betsson.com/sv/casino/online-spelautomater/"
LEO = "https://www.leovegas.com/sv-se/spel/"


def g(slug, name, provider, desc, facts, casinos, sources):
    """facts: [(uppgift, värde)], casinos: [(casino, rtp eller None, spelsida)], sources: [(text, url)]."""
    return dict(slug=slug, name=name, provider=provider, desc=desc, facts=facts,
                casinos=sorted(casinos, key=lambda c: c[0].lower()), sources=sources)


GAMES = [
    g("book-of-dead", "Book of Dead", "Play'n GO",
      ["Book of Dead är en spelautomat med egyptiskt tema där du följer äventyraren Rich Wilde. Spelet har fem hjul, tre rader och upp till tio vinstlinjer.",
       "Boken är både wild och scatter. Tre böcker eller fler ger tio frispinn. Innan frispinnen börjar väljs en symbol slumpvis, och den kan växa och täcka hela hjul under frispinnen."],
      [("Spelplan", "5 hjul, 3 rader, upp till 10 linjer"), ("Volatilitet", "Hög enligt Paf"), ("Maxvinst", "5 000 × insatsen enligt Play'n GO")],
      [("Betsson", None, BETSSON + "book-of-dead"), ("LeoVegas", None, LEO + "book-of-dead"),
       ("Paf", "ca 96,20 %", "https://www.paf.se/sv/slots/game/book-of-dead"),
       ("Svenska Spel Casino", "94,25 %", SVS + "book-of-dead"),
       ("Videoslots", None, "https://www.videoslots.com/sv/play/book-of-dead-playngo/")],
      [("Play'n GO: guide till Book of Dead", "https://www.playngo.com/post/a-complete-guide-on-how-to-play-book-of-dead"),
       ("Play'n GO: spelets funktioner", "https://www.playngo.com/games/rich-wilde-and-the-book-of-dead")]),
    g("starburst", "Starburst", "NetEnt",
      ["Starburst är en enkel och snabb slot med fem hjul, tre rader och tio vinstlinjer som betalar åt båda hållen, från vänster och från höger.",
       "Stjärnan är wild. När den landar på något av de tre mittersta hjulen växer den och täcker hela hjulet, och du får ett omspinn med stjärnan kvar."],
      [("Spelplan", "5 hjul, 3 rader, 10 linjer åt båda hållen"), ("Volatilitet", "Låg till medelhög enligt Paf"), ("Maxvinst", "800 × insatsen enligt NetEnt")],
      [("Betsson", None, BETSSON + "starburst"), ("LeoVegas", None, LEO + "starburst"),
       ("Paf", "ca 96,09 %", "https://www.paf.se/sv/slots/game/starburst"),
       ("Svenska Spel Casino", "94 %", SVS + "starburst")],
      [("NetEnt: Starburst", "https://games.netent.com/games/starburst"),
       ("Evolution: Starburst", "https://games.evolution.com/sv/slots/starburst/")]),
    g("mega-fortune", "Mega Fortune", "NetEnt",
      ["Mega Fortune är en jackpottslot med lyxtema, fem hjul och 25 vinstlinjer. Spelet har tre progressiva jackpottar som växer med insatserna i spelet.",
       "Jackpottarna vinns i ett eget bonushjul. Sannolikheten att vinna den största jackpotten är mycket liten. Mega Fortune på den här sidan är spelet från NetEnt, inte casinot med samma namn."],
      [("Spelplan", "5 hjul, 25 linjer"), ("Jackpottar", "3 progressiva enligt NetEnt"), ("Volatilitet", "Låg enligt Evolution")],
      [("Betsson", None, BETSSON + "mega-fortune"),
       ("Paf", None, "https://www.paf.se/sv/slots/game/mega-fortune"),
       ("Svenska Spel Casino", "96,6 %", SVS + "mega-fortune")],
      [("NetEnt: Mega Fortune", "https://netent.com/games/mega-fortune"),
       ("Evolution: Mega Fortune", "https://games.evolution.com/slots/mega-fortune/")]),
    g("reactoonz", "Reactoonz", "Play'n GO",
      ["Reactoonz spelas på ett rutnät med 7 × 7 rutor. Du vinner när fem eller fler likadana figurer sitter ihop, och vinnande figurer försvinner så att nya faller ner.",
       "Varje vinst laddar en mätare. När den är full startar större funktioner, bland annat Quantum Leap som kan förvandla och ta bort symboler på spelplanen."],
      [("Spelplan", "7 × 7, klustervinster med 5 eller fler"), ("Volatilitet", "Mycket hög enligt Paf")],
      [("Betsson", None, BETSSON + "reactoonz"), ("LeoVegas", None, LEO + "reactoonz"),
       ("Paf", "96,51 %", "https://www.paf.se/sv/slots/game/reactoonz"),
       ("Svenska Spel Casino", "94,51 %", SVS + "reactoonz")],
      [("Play'n GO: Reactoonz", "https://www.playngo.com/games/reactoonz")]),
    g("gates-of-olympus", "Gates of Olympus", "Pragmatic Play",
      ["I Gates of Olympus finns inga vanliga vinstlinjer. Spelplanen har sex hjul och du vinner när 8 eller fler likadana symboler landar var som helst. Vinnande symboler försvinner och nya faller ner.",
       "Zeus kan släppa multiplikatorer på upp till 500 gånger. Spelet har också en frispinnsfunktion med 15 frispinn."],
      [("Spelplan", "6 hjul, vinst med 8+ symboler var som helst"), ("Multiplikator", "Upp till 500× enligt Pragmatic Play"), ("Volatilitet", "Mycket hög enligt Paf")],
      [("Betsson", None, BETSSON + "gates-of-olympus"), ("LeoVegas", None, LEO + "gates-of-olympus"),
       ("Paf", "ca 96,5 %", "https://www.paf.se/sv/slots/game/gates-of-olympus"),
       ("Svenska Spel Casino", "94,5 %", SVS + "gates-of-olympus")],
      [("Pragmatic Play: Gates of Olympus", "https://www.pragmaticplay.com/en/games/gates-of-olympus/")]),
    g("money-train-2", "Money Train 2", "Relax Gaming",
      ["Money Train 2 är en västernslot från Relax Gaming. Tre eller fler scatters startar bonusspelet, där du får tre snurr som börjar om varje gång en ny symbol landar.",
       "I bonusspelet finns specialsymboler som samlar ihop eller multiplicerar värden på spelplanen."],
      [("Bonus", "3 scatters eller fler, 3 snurr som börjar om"), ("Maxvinst", "50 000 × insatsen enligt Relax Gaming")],
      [("Betsson", None, BETSSON + "money-train-2"), ("LeoVegas", None, LEO + "money-train-2"),
       ("Svenska Spel Casino", "96,4 %", SVS + "money-train-2")],
      [("Relax Gaming: Money Train 2", "https://www.relax-gaming.com/products/casino/moneytrain2"),
       ("Relax Gaming: lansering", "https://www.relax-gaming.com/news/2020/08/relax-gaming-to-roll-out-biggest-release-of-the-year-with-money-train-2")]),
    g("wild-north", "Wild North", "Play'n GO",
      ["Wild North har ett nordiskt tema med djur från skogen och norrsken. Lodjuret är spelets wild.",
       "Tre bonussymboler startar en funktion, och spelet har sju olika bonusfunktioner som kan dyka upp."],
      [("Bonus", "3 bonussymboler, 7 olika funktioner enligt Play'n GO"), ("Volatilitet", "Medelhög enligt Paf")],
      [("Betsson", None, BETSSON + "wild-north"), ("LeoVegas", None, LEO + "wild-north"),
       ("Paf", "96,55 %", "https://www.paf.se/sv/slots/game/wild-north"),
       ("Svenska Spel Casino", "94,57 %", SVS + "wild-north")],
      [("Play'n GO: Wild North", "https://www.playngo.com/games/wild-north")]),
    g("le-pharaoh", "Le Pharaoh", "Hacksaw Gaming",
      ["Le Pharaoh är en egyptisk slot från Hacksaw Gaming. Vinnande symboler kan låsas fast medan resten av spelplanen snurrar om (Sticky Re-Drops).",
       "Gyllene rutor och gröna klöversymboler ger extra funktioner, och tre frispinnsymboler startar frispinn."],
      [("Funktioner", "Sticky Re-Drops, Golden Squares, klöversymboler"), ("Volatilitet", "Medel enligt Paf")],
      [("Betsson", None, BETSSON + "le-pharaoh"), ("LeoVegas", None, LEO + "le-pharaoh"),
       ("Paf", "upp till 94,45 %", "https://www.paf.se/sv/slots/game/le-pharaoh"),
       ("Svenska Spel Casino", "96,18 %", SVS + "le-pharaoh")],
      [("Hacksaw Gaming: Le Pharaoh", "https://www.hacksawgaming.com/games/le-pharaoh")]),
    g("sugar-rush-1000", "Sugar Rush 1000", "Pragmatic Play",
      ["Sugar Rush 1000 spelas på ett rutnät med 7 × 7 rutor. Du vinner när fem eller fler likadana godisbitar sitter ihop.",
       "Där en vinst försvinner markeras rutan, och om det blir en ny vinst på samma ruta får den en multiplikator som kan växa upp till 1 024×. Frispinnen är minst tio."],
      [("Spelplan", "7 × 7, klustervinster med 5 eller fler"), ("Multiplikator", "Upp till 1 024× per ruta"), ("Maxvinst", "25 000 × insatsen enligt Pragmatic Play"), ("Volatilitet", "Mycket hög enligt Paf")],
      [("Betsson", None, BETSSON + "sugar-rush-1000"), ("LeoVegas", None, LEO + "sugar-rush-1000"),
       ("Paf", "ca 96,50 %", "https://www.paf.se/sv/slots/game/sugar-rush-1000"),
       ("Svenska Spel Casino", "94,5 %", SVS + "sugar-rush-1000")],
      [("Pragmatic Play: Sugar Rush 1000", "https://www.pragmaticplay.com/en/games/sugar-rush-1000/"),
       ("Pragmatic Play: lansering", "https://www.pragmaticplay.com/en/news/pragmatic-play-adds-to-sweet-sensation-in-sugar-rush-1000/")]),
    g("moon-princess-100", "Moon Princess 100", "Play'n GO",
      ["Moon Princess 100 är en ny version av Moon Princess. Vinnande symboler försvinner och nya faller ner.",
       "Tre prinsessor, Love, Storm och Star, har var sin funktion som ändrar spelplanen. Under frispinn kan en multiplikator växa, med ett tak på 100 enligt Play'n GO."],
      [("Funktioner", "Tre prinsessor med egna funktioner"), ("Volatilitet", "Hög enligt Paf")],
      [("Betsson", None, BETSSON + "moon-princess-100"), ("LeoVegas", None, LEO + "moon-princess-100"),
       ("Paf", "96,20 %", "https://www.paf.se/sv/slots/game/moon-princess-100"),
       ("Svenska Spel Casino", "94,2 %", SVS + "moon-princess-100")],
      [("Play'n GO: Moon Princess 100", "https://www.playngo.com/games/moon-princess-100")]),
    g("big-bass-bonanza", "Big Bass Bonanza", "Reel Kingdom (Pragmatic Play)",
      ["Big Bass Bonanza är en fiskeslot från Reel Kingdom, utgiven via Pragmatic Play 2020. Spelet har fem hjul, tre rader och tio vinstlinjer.",
       "Under frispinnen är fiskaren wild och samlar in värdena från fiskarna på hjulen. Spelet har också en dynamitfunktion."],
      [("Släppt", "2020"), ("Spelplan", "5 hjul, 3 rader, 10 linjer"), ("RTP hos leverantören", "96,71 % enligt Reel Kingdom")],
      [("Svenska Spel Casino", "94,02 %", SVS + "big-bass-bonanza")],
      [("Reel Kingdom: Big Bass Bonanza", "https://reelkingdom.com/games/big-bass-slot"),
       ("Pragmatic Play: lansering", "https://www.pragmaticplay.com/en/news/pragmatic-play-turns-fishing-to-spins-in-big-bass-bonanza/")]),
    g("bonanza", "Bonanza", "Big Time Gaming",
      ["Bonanza från 2016 var en av de första slotarna med Megaways, där antalet symboler på varje hjul ändras för varje snurr. Därför varierar antalet sätt att vinna.",
       "Vinnande symboler försvinner och nya faller in. Under frispinnen växer en multiplikator för varje sådan omgång."],
      [("Släppt", "2016"), ("Funktion", "Megaways"), ("RTP hos leverantören", "96,00 % enligt Big Time Gaming"), ("Volatilitet", "Hög enligt Big Time Gaming"), ("Maxvinst", "26 000 × insatsen enligt Big Time Gaming")],
      [("Paf", None, "https://www.paf.se/slots/game/bonanza-evo"),
       ("Svenska Spel Casino", "96 %", SVS + "bonanza")],
      [("Big Time Gaming: Bonanza", "https://www.bigtimegaming.com/games/bonanza/"),
       ("Big Time Gaming: produktblad", "https://beta.bigtimegaming.com/games/bonanza")]),
    g("dead-or-alive-2", "Dead or Alive 2", "NetEnt",
      ["Dead or Alive 2 är uppföljaren till NetEnts klassiska västernslot. Spelet har fem hjul, tre rader och nio vinstlinjer.",
       "Wilds kan bli kvar på hjulen (Sticky Wild). Du väljer mellan flera frispinnsfunktioner, bland annat Train Heist."],
      [("Släppt", "2019"), ("Spelplan", "5 hjul, 3 rader, 9 linjer"), ("RTP hos leverantören", "96,80 % enligt NetEnt"), ("Volatilitet", "Hög enligt NetEnt")],
      [("Svenska Spel Casino", "96,8 %", SVS + "dead-or-alive-ii")],
      [("NetEnt: Dead or Alive 2", "https://games.netent.com/games/dead-or-alive-2")]),
    g("fire-joker", "Fire Joker", "Play'n GO",
      ["Fire Joker är en klassisk fruktautomat med tre hjul. Jokern är wild.",
       "Om två hjul fylls med samma symbol utan att du vinner, snurrar det tredje hjulet om (Respin of Fire). Fylls hela spelplanen med samma symbol snurrar ett hjul med multiplikatorer upp till 10×."],
      [("Släppt", "2016"), ("Spelplan", "3 hjul"), ("Maxvinst", "800 × insatsen enligt Play'n GO")],
      [("Paf", "96,15 %", "https://www.paf.se/slots/game/fire-joker"),
       ("Svenska Spel Casino", "94,23 %", SVS + "fire-joker")],
      [("Play'n GO: Fire Joker", "https://www.playngo.com/games/fire-joker")]),
    g("gonzos-quest", "Gonzo's Quest", "NetEnt",
      ["I Gonzo's Quest faller symbolerna ner som stenblock i stället för att snurra (Avalanche). Spelplanen har fem hjul, tre rader och 20 vinstlinjer.",
       "Varje ny vinst i samma omgång höjer multiplikatorn, upp till 5× i grundspelet. Tre Free Fall-symboler ger tio frispinn med högre multiplikatorer, upp till 15×."],
      [("Släppt", "2010 enligt NetEnt"), ("Spelplan", "5 hjul, 3 rader, 20 linjer"), ("RTP hos leverantören", "95,97 % enligt NetEnt"), ("Volatilitet", "Medel enligt Evolution")],
      [("Svenska Spel Casino", "95,97 %", SVS + "gonzos-quest")],
      [("NetEnt: Gonzo's Quest", "https://games.netent.com/games/gonzos-quest"),
       ("Evolution: Gonzo's Quest", "https://games.evolution.com/slots/gonzos-quest/")]),
    g("jammin-jars", "Jammin' Jars", "Push Gaming",
      ["Jammin' Jars spelas på ett rutnät med 8 × 8 rutor där fem eller fler likadana frukter som sitter ihop ger vinst.",
       "Syltburken är både wild och scatter. Tre burkar ger frispinn, och regnbågsfunktionen kan lägga till stora fruktsymboler."],
      [("Släppt", "2018"), ("Spelplan", "8 × 8, klustervinster med 5 eller fler"), ("RTP hos leverantören", "96,83 % och 94,25 % enligt Push Gaming"), ("Volatilitet", "Hög enligt Push Gaming")],
      [("Svenska Spel Casino", "94,25 %", SVS + "jammin--jars")],
      [("Push Gaming: Jammin' Jars", "https://www.pushgaming.com/games/jammin-jars.html")]),
    g("legacy-of-dead", "Legacy of Dead", "Play'n GO",
      ["Legacy of Dead är en egyptisk slot från Play'n GO, i samma stil som Book of Dead. Gravsymbolen är både wild och scatter.",
       "Under frispinnen väljs en symbol slumpvis som kan växa och täcka hela hjul. Flera expanderande symboler kan vara aktiva samtidigt."],
      [("Släppt", "2020"), ("Funktion", "Expanderande symboler i frispinn")],
      [("Paf", "ca 96,50 %", "https://www.paf.se/sv/slots/game/legacy-of-dead"),
       ("Svenska Spel Casino", "94,51 %", SVS + "legacy-of-dead")],
      [("Play'n GO: Legacy of Dead", "https://www.playngo.com/games/legacy-of-dead")]),
    g("razor-shark", "Razor Shark", "Push Gaming",
      ["Razor Shark är en undervattensslot med 20 vinstlinjer. Mystiska staplar med fyra symboler kan öppnas och visa samma symbol eller en funktion.",
       "Tre scatters ger frispinn där de mystiska staplarna kan ge mer."],
      [("Släppt", "2019"), ("Spelplan", "20 linjer"), ("RTP hos leverantören", "96,70 % och 94,06 % enligt Push Gaming"), ("Volatilitet", "Hög enligt Push Gaming")],
      [("Paf", None, "https://www.paf.se/sv/slots/game/razor-shark"),
       ("Svenska Spel Casino", "94,06 %", SVS + "razor-shark")],
      [("Push Gaming: Razor Shark", "https://www.pushgaming.com/games/razor-shark.html")]),
    g("sweet-bonanza", "Sweet Bonanza", "Pragmatic Play",
      ["Sweet Bonanza har en spelplan med sex hjul och fem rader utan vanliga vinstlinjer. Du vinner när 8 eller fler likadana symboler landar var som helst, och vinnande symboler försvinner så att nya faller ner.",
       "Fyra scatters eller fler ger tio frispinn. Under frispinnen kan multiplikatorsymboler landa, och deras värden läggs ihop."],
      [("Släppt", "2019"), ("Spelplan", "6 hjul, 5 rader, vinst med 8+ symboler"), ("Volatilitet", "Hög enligt Pragmatic Play"), ("Maxvinst", "21 175 × insatsen enligt Pragmatic Play")],
      [("Paf", None, "https://www.paf.se/sv/slots/game/sweet-bonanza"),
       ("Svenska Spel Casino", "95,45 %", SVS + "sweet-bonanza")],
      [("Pragmatic Play: lansering", "https://www.pragmaticplay.com/en/news/pragmatic-play-launches-sweet-bonanza/"),
       ("Pragmatic Play: Sweet Bonanza", "https://www.pragmaticplay.com/en/games/sweet-bonanza-slot/")]),
    g("wanted-dead-or-a-wild", "Wanted Dead or a Wild", "Hacksaw Gaming",
      ["Wanted Dead or a Wild är en västernslot från Hacksaw Gaming med fem hjul, fem rader och 15 vinstlinjer.",
       "Spelet har flera bonusfunktioner, bland annat DuelReels där multiplikatorer läggs ihop och fasta wilds som stannar kvar."],
      [("Släppt", "2021"), ("Spelplan", "5 hjul, 5 rader, 15 linjer"), ("RTP hos leverantören", "96,38 %, 94,55 %, 92,33 % och 88,42 % enligt Hacksaw Gaming"), ("Volatilitet", "4 av 5 enligt Hacksaw Gaming"), ("Maxvinst", "12 500 × insatsen enligt Hacksaw Gaming")],
      [("Paf", None, "https://www.paf.se/slots/game/wanted-dead-or-a-wild"),
       ("Svenska Spel Casino", "94,55 %", SVS + "wanted-dead-or-a-wild")],
      [("Hacksaw Gaming: Wanted Dead or a Wild", "https://www.hacksawgaming.com/games/wanted-dead-or-a-wild")]),
]
GAMES.sort(key=lambda x: x["name"].lower())


def rtp_of(game, casino):
    for c, rtp, _ in game["casinos"]:
        if c == casino:
            return rtp or "oklar"
    return "–"


AD = ('<div class="note" style="border:1px solid #e5c07b;background:#fff8e6;border-radius:8px;padding:10px 14px;margin:12px 0">'
      '<strong>Reklam · 18+.</strong> Länkarna till casinon är annonslänkar från GoToCasino.se: vi kan få ersättning om du registrerar dig via dem. '
      'Ersättningen påverkar inte ordningen, som är i bokstavsordning. Spel om pengar kan vara beroendeframkallande. '
      'Stödlinjen: <a href="tel:020819100">020-81 91 00</a>, <a href="https://stodlinjen.se/">stodlinjen.se</a>. '
      'Stäng av dig från allt licensierat spel på <a href="https://www.spelpaus.se/">Spelpaus.se</a>.</div>')

RTP_EXPLAIN = ('<p><strong>RTP</strong> (Return to Player, återbetalning till spelare) är den andel av alla insatser som spelet enligt sin matematiska modell betalar tillbaka i genomsnitt, '
               'räknat över ett mycket stort antal spelomgångar. Det säger ingenting om vad som händer under ditt spelpass. En högre RTP betyder inte att du vinner, och hela insatsen kan gå förlorad.</p>\n'
               '<p>Många leverantörer erbjuder samma spel i flera versioner med olika RTP, och det är casinot som väljer version. Därför kan samma spel ha olika RTP hos två casinon. '
               'Den version som gäller när du spelar ska stå i spelets informationsruta, ofta under "i" eller "?" inne i spelet.</p>')


ML = '<style>.ml{display:none}@media(max-width:640px){.ml{display:inline;opacity:.7}}</style>'


def ml(label, value):
    """Etikett som bara syns på mobil, där tabellens rubrikrad är dold."""
    return f'<span class="ml">{label}: </span>{value}'


def _src(url, text="Casinots spelsida"):
    return f'<a href="{url}" rel="noopener" target="_blank">{e(text)}</a>'


def lista(game):
    rows = []
    for c, rtp, url in game["casinos"]:
        status = "Publik uppgift på casinots spelsida" if rtp else "Oklar, ingen RTP att läsa öppet"
        rows.append((e(c), ml("RTP", e(rtp or "oklar")), status, _src(url), links(c)))
    note = (f"Kontrollerat {CHECKED} på casinonas egna svenska spelsidor, utan inloggning. Alla casinon i tabellen har licens från Spelinspektionen. "
            "Vi visar bara RTP som Paf och Svenska Spel Casino anger öppet. \"Oklar\" betyder att vi inte kunde läsa RTP, inte att spelet saknas. "
            "Paf anger ibland ett ungefärligt värde (\"ca\") från sin spelguide. Kontrollera alltid RTP i spelets informationsruta innan du spelar.")
    return table(["Casino", "RTP enligt casinot", "Status", "Källa", ""], rows, note)


def _compare(game):
    paf, svs = rtp_of(game, "Paf"), rtp_of(game, "Svenska Spel Casino")
    if paf not in ("oklar", "–") and svs not in ("oklar", "–") and paf != svs:
        return (f"<p>För {e(game['name'])} anger Paf {e(paf)} och Svenska Spel Casino {e(svs)}. Skillnaden visar att casinona har valt olika versioner av spelet. "
                "Det är fortfarande samma spel med samma funktioner.</p>")
    return ""


def build_game(game):
    name, prov = game["name"], game["provider"]
    path = f"/slots/{game['slug']}/"
    facts = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in [("Leverantör", prov)] + game["facts"])
    srcs = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in game["sources"])
    srcs += "".join(f'<li>{_src(u, c + ": spelsida")}</li>' for c, _, u in game["casinos"])
    lic = " · ".join(f'<a href="{LICENS[c]}" rel="noopener" target="_blank">{e(c)}</a>' for c, _, _ in game["casinos"])
    body = f'''
{ML}{AD}
<p>{e(game["desc"][0])}</p>
<p>{e(game["desc"][1])}</p>

<div class="tablewrap"><table class="facts"><tbody>{facts}</tbody></table></div>

<h2>Vad är RTP?</h2>
{RTP_EXPLAIN}
{_compare(game)}
<h2 id="har-finns-spelet">Här finns {e(name)}</h2>
<p>Casinona står i bokstavsordning. Alla har svensk licens.</p>
{lista(game)}

<h2>RTP-historik</h2>
<p>{CHECKED}: första kontrollen. Vi kontrollerar RTP igen varje månad och skriver här om ett casino byter version.</p>

<h2>Källor och senaste kontroll</h2>
<p>Senast kontrollerad {CHECKED}. Spelfakta kommer från leverantören, RTP från casinonas egna spelsidor.</p>
<ul class="plain">{srcs}
<li><a href="{PAF_RTP}" rel="noopener" target="_blank">Paf: vad är RTP och var hittar jag det?</a></li>
<li>Licenser enligt Spelinspektionen: {lic}</li></ul>
<p>Fler spel finns i <a href="/slots/">vår slotsdatabas</a>. Läs också <a href="/vilket-casino-vinner-man-mest-pa/">vilket casino vinner man mest på?</a> om RTP och husfördel.</p>
'''
    paf, svs = rtp_of(game, "Paf"), rtp_of(game, "Svenska Spel Casino")
    where = ", ".join(c for c, _, _ in game["casinos"])
    known = [f"{c} {r}" for c, r, _ in game["casinos"] if r]
    faq = [
        (f"Vad är RTP i {name}?",
         f"Det beror på vilken version casinot använder. Enligt casinonas egna spelsidor {CHECKED}: " + "; ".join(known) +
         ". Kontrollera alltid RTP i spelets informationsruta."),
        (f"Var kan jag spela {name}?",
         f"Vi har sett {name} hos {where}, som alla har svensk licens. Listan är inte komplett."),
        (f"Vinner jag mer om RTP är högre?",
         "Nej, inte under ett enskilt spelpass. RTP är ett genomsnitt över ett mycket stort antal omgångar. Utfallet varierar kraftigt och hela insatsen kan gå förlorad."),
    ]
    return page(path,
                f"{name} RTP {YEAR} – var spelet finns och vilken RTP | GoToCasino.se",
                f"{name} från {prov}: hur spelet fungerar, RTP hos svenska casinon enligt deras egna spelsidor och var du hittar spelet. Kontrollerat {CHECKED}.",
                f"{name} – RTP hos svenska casinon", f"{name} – RTP och var spelet finns",
                f"Uppdaterad {UPDATED} · {e(prov)} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Slots", "/slots/"), (name, path)])


def build_index():
    rows = [(f'<a href="/slots/{x["slug"]}/">{e(x["name"])}</a>', e(x["provider"]),
             ml("Paf", e(rtp_of(x, "Paf"))), ml("Svenska Spel", e(rtp_of(x, "Svenska Spel Casino"))))
            for x in GAMES]
    note = (f"{len(rows)} slots. RTP enligt Pafs och Svenska Spel Casinos egna spelsidor, kontrollerat {CHECKED}. "
            "\"oklar\" = ingen RTP att läsa öppet, \"–\" = vi har inte kontrollerat spelet hos casinot. Klicka på ett spel för fler casinon och källor.")
    tbl = table(["Spel", "Leverantör", "Paf", "Svenska Spel Casino"], rows, note)
    body = f'''
{ML}{AD}
<p>Här jämför vi RTP för populära slots hos casinon med svensk licens. Samma spel kan ha olika RTP beroende på vilket casino du spelar hos, eftersom casinot väljer vilken version av spelet det använder. Vi visar bara siffror som casinot själv anger öppet på sin spelsida, och skriver "oklar" när vi inte kan läsa dem.</p>

<h2 id="rtp-tabell">RTP för {len(GAMES)} populära slots</h2>
{tbl}

<h2>Vad är RTP?</h2>
{RTP_EXPLAIN}

<h2>Varför bara Paf och Svenska Spel?</h2>
<p>Av de svenska casinon vi har kontrollerat är det bara Paf och Svenska Spel Casino som visar RTP öppet på sina spelsidor, utan inloggning. Hos Betsson, LeoVegas och Videoslots kunde vi inte läsa RTP utan att starta spelet. Där skriver vi "oklar". Det betyder inte att RTP är lägre eller högre, bara att vi inte har kunnat se den.</p>
<p>Ser du en annan RTP i spelet än i vår tabell är det spelets egen information som gäller. Hör gärna av dig via <a href="/kontakt.html">kontakt</a>.</p>

<h2>Så kontrollerar vi</h2>
<ul class="plain">
<li><strong>Casinots egen sida.</strong> Vi läser RTP på casinots svenska spelsida och sparar datum och länk.</li>
<li><strong>Leverantörens sida.</strong> Spelplan, funktioner och maxvinst kommer från spelleverantören.</li>
<li><strong>Varje månad.</strong> Vi kontrollerar igen och skriver i RTP-historiken på spelets sida om något ändras.</li>
<li><strong>Bokstavsordning.</strong> Casinona står i bokstavsordning, oavsett om vi får ersättning.</li>
</ul>
<p>Läs mer om husfördel och RTP i guiden <a href="/vilket-casino-vinner-man-mest-pa/">vilket casino vinner man mest på?</a></p>
<p>Vill du veta mer om bolagen bakom spelen? Se <a href="/spelleverantorer/">spelleverantörer</a> och deras svenska tillstånd.</p>
'''
    faq = [
        ("Vad betyder RTP på slots?",
         "RTP står för Return to Player och är den andel av alla insatser som spelet i genomsnitt betalar tillbaka över ett mycket stort antal omgångar. Det säger inget om ett enskilt spelpass."),
        ("Varför har samma slot olika RTP på olika casinon?",
         "Leverantörerna erbjuder ofta flera versioner av samma spel med olika RTP, och casinot väljer version. Till exempel anger Paf ca 96,20 % och Svenska Spel Casino 94,25 % för Book of Dead."),
        ("Var ser jag RTP för ett spel?",
         "I spelets informationsruta, ofta under \"i\" eller \"?\" inne i spelet. Paf och Svenska Spel Casino visar den också på sina spelsidor."),
        ("Vinner jag mer på en slot med hög RTP?",
         "Nej, inte under ett enskilt spelpass. RTP är ett genomsnitt över väldigt många omgångar, och hela insatsen kan gå förlorad."),
    ]
    return page("/slots/",
                f"Slots och RTP {YEAR} – jämför RTP hos svenska casinon | GoToCasino.se",
                f"RTP för {len(GAMES)} populära slots hos svenska casinon, enligt casinonas egna spelsidor. Se varför samma spel kan ha olika RTP och var spelen finns.",
                f"Slots och RTP {YEAR}", f"Slots och RTP {YEAR}",
                f"Uppdaterad {UPDATED} · RTP kontrollerad {CHECKED} · Bara casinon med svensk licens",
                body, faq, crumbs=[("Start", "/"), ("Slots", "/slots/")])


def builders():
    out = {"/slots/": build_index}
    for x in GAMES:
        out[f"/slots/{x['slug']}/"] = (lambda x=x: build_game(x))
    return out

# Bygger /spelleverantorer/: spelleverantörer bakom populära slots och deras svenska tillstånd för spelprogramvara.
# Uppgifter från leverantörernas egna sidor och Spelinspektionens licensregister, kontrollerat 18 december 2026.
# Regel: tillstånd som inte går att knyta till leverantören i registret = "Ej verifierat".
import html

from common import page, YEAR
import slots

e = html.escape
UPDATED = "19 december 2026"
CHECKED = "18 december 2026"
REG = "https://www.spelinspektionen.se/licens-o-tillstand/licensregister/licenshallare/?id="

# (anchor, namn, [(uppgift, värde-html)], text, [(källtext, url)], namn i slots.GAMES)
PROVIDERS = [
    ("hacksaw-gaming", "Hacksaw Gaming",
     [("Grundat", "2018"), ("Hemvist", "Moderbolaget Hacksaw AB har sitt säte i Stockholm"),
      ("Svenskt tillstånd", f'Ja. <a href="{REG}B997D71EA83FE72EE68504AC21AC0F9F56CF5D313F73319059E768F3AB3D8E91">Hacksaw Operations Ltd</a> och <a href="{REG}9DCA6F36031E789CD1D2AB89EFBFA7B1E9E2B308307038C28F69BE961CDC71C1">Hacksaw Studios AB</a>, båda 1 juli 2023 – 30 juni 2028'),
      ("Kända spel", "Wanted Dead or a Wild, Le Bandit, Le Pharaoh")],
     "Hacksaw Gaming är en av de yngre leverantörerna och har gjort sig känd för slots med hög volatilitet. Två bolag i koncernen har var sitt svenskt tillstånd för spelprogramvara. Registret visar inte vilket av dem som levererar ett visst spel.",
     [("Hacksaw Group: om bolaget", "https://www.hacksawgroup.com/en/about/"),
      ("Hacksaw Gaming: Wanted Dead or a Wild", "https://www.hacksawgaming.com/games/wanted-dead-or-a-wild")],
     "Hacksaw Gaming"),
    ("netent", "NetEnt",
     [("Grundat", "1996, av svenska grundare"), ("Ägare", "Ingår i Evolution"),
      ("Svenskt tillstånd", f'Ej verifierat för NetEnt separat. <a href="{REG}738F0E860D1474BF7CC753777D90CD284F57CA8B0EC77052F8CD82BB46001FD4">Evolution Malta Limited</a> i samma koncern har tillstånd 1 juli 2023 – 30 juni 2028'),
      ("Kända spel", "Starburst, Gonzo's Quest, Dead or Alive 2, Mega Fortune")],
     "NetEnt är en av de äldsta slotleverantörerna och grundades i Sverige. I dag ingår NetEnt i Evolution, som anger att koncernen har svenskt tillstånd för spelprogramvara. Någon egen registerpost för NetEnt har vi inte hittat, och registret visar inte vilka spel Evolutions tillstånd omfattar.",
     [("NetEnt: 30 år", "https://games.netent.com/netent30"),
      ("Evolution: varumärken", "https://www.evolution.com/brands"),
      ("Evolution: licenser", "https://www.evolution.com/about/licences")],
     "NetEnt"),
    ("play-n-go", "Play'n GO",
     [("Grundat", "2005 i Växjö"), ("Bolag", "Play'n GO Malta Limited"),
      ("Svenskt tillstånd", f'Ja. <a href="{REG}0BE59772DB3FA3E957CBACFB5E2A7FF17DCC93AE3C2BF6EE6865ABDC06498D4E">Play´n GO Malta Limited</a>, 1 juli 2023 – 30 juni 2028'),
      ("Kända spel", "Book of Dead, Reactoonz, Fire Joker, Legacy of Dead, Moon Princess 100")],
     "Play'n GO grundades i Växjö och ligger bakom Book of Dead, en av de mest spelade slotsen i Sverige. Bolagsnamnet på Play'n GO:s kontaktsida är detsamma som tillståndshavaren i Spelinspektionens register.",
     [("Play'n GO: kontakt", "https://www.playngo.com/contact"),
      ("Play'n GO: Växjö", "https://www.playngo.com/posts/play-n-go-and-vaxjo-lakers-partnership")],
     "Play'n GO"),
    ("pragmatic-play", "Pragmatic Play",
     [("Grundat", "2015"), ("Adress", "Malta enligt användarvillkoren"),
      ("Svenskt tillstånd", "Ej verifierat. Vi har inte kunnat bekräfta vilket bolag som har tillståndet för Pragmatic Plays spel"),
      ("Kända spel", "Sweet Bonanza, Gates of Olympus, Sugar Rush 1000")],
     "Pragmatic Play har några av de mest spelade slotsen just nu, som Sweet Bonanza och Gates of Olympus. Spelen finns hos casinon med svensk licens, men i Spelinspektionens register har vi inte hittat något tillstånd som tydligt står på Pragmatic Play. Leverantören beskriver bolaget Arrise som partner, och Arrise Solutions (Malta) Limited har ett tillstånd, men registret visar inte att det gäller Pragmatic Plays spel. Vi uppdaterar när vi har kunnat bekräfta det.",
     [("Pragmatic Play: användarvillkor", "https://www.pragmaticplay.com/en/terms-of-use/"),
      ("Pragmatic Play: Sweet Bonanza", "https://www.pragmaticplay.com/en/games/sweet-bonanza-slot/")],
     "Pragmatic Play"),
    ("relax-gaming", "Relax Gaming",
     [("Grundat", "Mars 2010"), ("Ägare", "Ej verifierad. Kindred tecknade 2021 avtal om att köpa resterande aktier, men vem som äger bolaget i dag har vi inte kunnat bekräfta"),
      ("Svenskt tillstånd", f'Ja. <a href="{REG}2A31ED78FC46642813BBED354D884831793C40D5AE75AE18926F3ACC43E386C6">Relax Gaming Limited</a> (Malta), 1 juli 2023 – 30 juni 2028'),
      ("Kända spel", "Money Train 2, Temple Tumble")],
     "Relax Gaming är känt för Money Train-serien och levererar också spel från andra studior till casinon. Bolaget har ett eget svenskt tillstånd för spelprogramvara.",
     [("Relax Gaming: Money Train", "https://www.relax-gaming.com/news/2020/10/relax-gaming-boards-the-money-train"),
      ("Relax Gaming: Kindred-avtalet 2021", "https://www.relax-gaming.com/news/2021/07/kindred-acquires-relax-gaming-to-strengthen-its-focus-on-product-differentiation-and-customer-experience")],
     "Relax Gaming"),
]


def _games(prov):
    gs = [g for g in slots.GAMES if g["provider"] == prov]
    return ", ".join(f'<a href="/slots/{g["slug"]}/">{e(g["name"])}</a>' for g in gs)


def build():
    toc = " · ".join(f'<a href="#{a}">{e(n)}</a>' for a, n, *_ in PROVIDERS)
    secs = []
    for a, name, facts, text, sources, prov in PROVIDERS:
        rows = "".join(f'<tr><th scope="row">{e(k)}</th><td>{v if "<a " in v else e(v)}</td></tr>' for k, v in facts)
        g = _games(prov)
        rtp = f"<p>RTP hos svenska casinon: {g}.</p>" if g else ""
        src = " · ".join(f'<a href="{u}" rel="noopener">{e(t)}</a>' for t, u in sources)
        secs.append(f'<h2 id="{a}">{e(name)}</h2>\n<p>{e(text)}</p>\n<div class="tablewrap"><table class="facts"><tbody>{rows}</tbody></table></div>\n'
                    f'{rtp}\n<p class="note">Källor: {src}. Tillståndet kontrollerat i Spelinspektionens licensregister {CHECKED}.</p>')
    body = f'''
<p>Bakom varje slot finns en spelleverantör som har gjort spelet. Casinot väljer vilka spel det vill ha, men det är leverantören som bestämmer hur spelet fungerar och vilka RTP-versioner som finns. Här går vi igenom fem av de största leverantörerna hos svenska casinon: var de kommer ifrån, vilka spel de har gjort och om de har svenskt tillstånd för spelprogramvara.</p>
<p>{toc}</p>

<h2>Svenskt tillstånd för spelprogramvara</h2>
<p>Sedan 1 juli 2023 måste den som tillverkar eller levererar spelprogramvara till spelbolag med svensk licens ha ett eget tillstånd från Spelinspektionen. Alla tillstånd vi har kontrollerat gäller från 1 juli 2023 till 30 juni 2028. Du kan själv söka på bolagsnamnet i <a href="https://www.spelinspektionen.se/licens-o-tillstand/licensregister/">Spelinspektionens licensregister</a> och välja Spelprogramvara.</p>
<p>Registret visar bolag, inte varumärken eller enskilda spel. När vi inte kan knyta ett tillstånd till leverantören skriver vi \"Ej verifierat\" i stället för att gissa.</p>

{"".join(secs)}

<h2>Spelar leverantören någon roll för dig?</h2>
<p>Leverantören avgör spelets regler, volatilitet och vilka RTP-versioner som finns. Samma spel kan därför ha olika RTP hos två casinon, beroende på vilken version casinot har valt. Jämför i vår <a href="/slots/">slotsdatabas med RTP per casino</a> och läs mer i guiden <a href="/vilket-casino-vinner-man-mest-pa/">vilket casino vinner man mest på?</a>.</p>
<p>Oavsett leverantör är spel om pengar för dig som är 18 år eller äldre, och hela insatsen kan gå förlorad. Behöver du prata med någon finns <a href="https://stodlinjen.se/">Stödlinjen</a> på 020-81 91 00.</p>
'''
    faq = [
        ("Måste spelleverantörer ha svensk licens?",
         "Ja. Sedan 1 juli 2023 måste den som tillverkar eller levererar spelprogramvara till spelbolag med svensk licens ha ett tillstånd för spelprogramvara från Spelinspektionen."),
        ("Har Pragmatic Play svensk licens?",
         "Det har vi inte kunnat verifiera. Pragmatic Plays spel finns hos svenska licensierade casinon, men vi har inte hittat något tillstånd i Spelinspektionens register som tydligt står på Pragmatic Play."),
        ("Vilka spelleverantörer är svenska?",
         "Play'n GO grundades i Växjö 2005 och NetEnt grundades av svenska grundare 1996. Hacksaw Gamings moderbolag Hacksaw AB har sitt säte i Stockholm."),
        ("Vem äger NetEnt?",
         "NetEnt ingår i Evolution, som listar NetEnt bland sina varumärken."),
    ]
    return page("/spelleverantorer/",
                f"Spelleverantörer {YEAR} – NetEnt, Play'n GO, Pragmatic m.fl. | GoToCasino.se",
                "Spelleverantörerna bakom de populäraste slotsen: Play'n GO, NetEnt, Pragmatic Play, Hacksaw Gaming och Relax Gaming. Ursprung, spel och svenskt tillstånd.",
                f"Spelleverantörer {YEAR}", f"Spelleverantörer {YEAR}",
                f"Uppdaterad {UPDATED} · Tillstånd kontrollerade {CHECKED}",
                body, faq, crumbs=[("Start", "/"), ("Slots", "/slots/"), ("Spelleverantörer", "/spelleverantorer/")])

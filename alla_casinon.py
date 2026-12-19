# Bygger /alla-casinon/: alla casinon med svensk licens A–Ö, med länk till recensionen där en finns.
import html
from common import page
import forslag as f

e = html.escape

# Recensioner som finns: namn (gemener) -> sökväg
REVIEWS = {n.lower(): p for n, p in [
    ("1x2", "/recensioner/1x2/"), ("Mr Vegas", "/recensioner/mr-vegas/"), ("Otto Casino", "/recensioner/otto-casino/"),
    ("Snurr Casino", "/recensioner/snurr-casino/"), ("Speedy Casino", "/recensioner/speedy-casino/"), ("Svajpa", "/recensioner/svajpa/"),
    ("Paf", "/recensioner/paf/"), ("Hajper", "/recensioner/hajper/"), ("Casinostugan", "/recensioner/casinostugan/"), ("Snabbare", "/recensioner/snabbare/"),
    ("Unibet", "/recensioner/unibet/"), ("Maria Casino", "/recensioner/maria-casino/"), ("Lucky Casino", "/recensioner/lucky-casino/"), ("Expekt", "/recensioner/expekt/"), ("ComeOn", "/recensioner/comeon/"), ("Cherry Casino", "/recensioner/cherry-casino/"),
    ("Svenska Spel Casino", "/recensioner/svenska-spel-casino/"), ("Körba", "/recensioner/korba/"), ("Reviant", "/recensioner/reviant/"), ("Lodur", "/recensioner/lodur/"), ("GoGo Casino", "/recensioner/gogo-casino/"), ("Jalla Casino", "/recensioner/jalla-casino/"),
    ("BetMGM", "/recensioner/betmgm/"), ("Happy Casino", "/recensioner/happy-casino/"), ("Mr Green", "/recensioner/mr-green/"), ("Bethard", "/recensioner/bethard/"), ("FunkySpins", "/recensioner/funkyspins/"), ("Mega Fortune", "/recensioner/mega-fortune/"), ("PlayKasino", "/recensioner/playkasino/"), ("Bet365", "/recensioner/bet365/"), ("LeoVegas", "/recensioner/leovegas/"), ("Videoslots", "/recensioner/videoslots/"), ("Betsson", "/recensioner/betsson/"), ("Golden Bull", "/recensioner/golden-bull/"), ("Jubla", "/recensioner/jubla/"), ("Kungaslottet", "/recensioner/kungaslottet/"), ("Mega Riches", "/recensioner/mega-riches/"), ("One Rush", "/recensioner/one-rush/"), ("Spelklubben", "/recensioner/spelklubben/"), ("Casinolinjen", "/recensioner/casinolinjen/"), ("Pronto Casino", "/recensioner/pronto-casino/"), ("Vera&John", "/recensioner/vera-john/"), ("Storspelare", "/recensioner/storspelare/"), ("Bingo.com", "/recensioner/bingo-com/"), ("Wunderino", "/recensioner/wunderino/"), ("Megariches", "/recensioner/mega-riches/"), ("Betsafe", "/recensioner/betsafe/"), ("Casino Epic", "/recensioner/casino-epic/"), ("Chanz", "/recensioner/chanz/"), ("Duelz", "/recensioner/duelz/"), ("Ninja Casino", "/recensioner/ninja-casino/"), ("NYspins", "/recensioner/nyspins/"), ("Yeti Casino", "/recensioner/yeti-casino/"),
]}

CSS = ('<style>.azjump{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 18px}.azjump a{padding:4px 9px;border-radius:8px;'
       'background:rgba(255,255,255,.07);text-decoration:none}.az{columns:3 200px;column-gap:28px}.azg{break-inside:avoid;margin-bottom:14px}'
       '.azg h2{margin:0 0 4px;font-size:18px}.azg ul{list-style:none;margin:0;padding:0;line-height:1.8}.azg small{opacity:.75}</style>')


def az():
    groups = {}
    for n in f.ALL_LICENSED:
        k = n[0].upper()
        k = "0–9" if k.isdigit() else k
        groups.setdefault(k, []).append(n)
    jump = "".join(f'<a href="#az-{e(k)}">{e(k)}</a>' for k in groups)

    def item(n):
        r = REVIEWS.get(n.lower())
        return f'<li><a href="{r}">{e(n)}</a> <small>recension</small></li>' if r else f"<li>{e(n)}</li>"
    body = "".join(f'<div class="azg" id="az-{e(k)}"><h2>{e(k)}</h2><ul>' + "".join(item(n) for n in v) + "</ul></div>"
                   for k, v in groups.items())
    return f'<div class="azjump">{jump}</div><div class="az">{body}</div>'


def build():
    n = len(f.ALL_LICENSED)
    body = f'''{CSS}
<p>Här är alla {n} casinon som har svensk licens från Spelinspektionen, i bokstavsordning. Listan är kontrollerad mot Spelinspektionens licensregister i december 2026. Casinon med en länk har en egen recension hos oss.</p>
<p>Vill du jämföra i stället? Se <a href="/">topplistan över de mest googlade casinona</a> med filter för Swish, snabba uttag och mer.</p>
{az()}
<p class="note">Ett casino utan svensk licens får inte rikta sig till svenska spelare. Spela bara hos casinon med licens, så omfattas du av Spelpaus och dina vinster är skattefria.</p>'''
    faq = [
        ("Hur många casinon har svensk licens?", f"I december 2026 listar vi {n} casinovarumärken med giltig svensk licens från Spelinspektionen."),
        ("Hur vet jag att ett casino har svensk licens?", "Sök på casinots namn eller webbadress i Spelinspektionens licensregister på spelinspektionen.se. Casinon med licens visar också Spelinspektionens logga och länkar till Spelpaus."),
    ]
    return page("/alla-casinon/", f"Alla svenska casinon med licens A–Ö ({f.MONTH}) | GoToCasino.se",
                f"Alla {n} casinon med svensk licens från Spelinspektionen i bokstavsordning, med länk till våra recensioner. Uppdaterad {f.MONTH}.",
                "Alla svenska casinon med licens A–Ö", "Alla svenska casinon med licens A–Ö",
                f"Kontrollerat mot Spelinspektionens licensregister · {f.MONTH}", body, faq,
                crumbs=[("Startsida", "/"), ("Alla casinon A–Ö", "/alla-casinon/")])

# Casinolistor för guidesidorna (Swish, Apple Pay, snabba uttag, live casino).
# Bygger bara på kontrollerade uppgifter i fakta.py (casinonas egna sidor och villkor).
import html

from alla_casinon import REVIEWS
from fakta import VERIFIED, URLS, SITE

e = html.escape

# Nyare casinon som inte finns på topplistan men har recension (uppgifter från recensionerna, 16 dec 2026).
EXTRA = {
    "Golden Bull": dict(url="https://www.goldenbull.se/", pays="Swish, Trustly & PayPal"),
    "Jubla": dict(url="https://jubla.se/", pays="Swish & Trustly"),
    "One Rush": dict(url="https://onerush.com/se", pays="Swish, Trustly & Zimpler"),
}

RG = ('<p class="rgline">18+ | Spela ansvarsfullt | <a href="https://stodlinjen.se/">www.stodlinjen.se</a> | '
      'Regler och villkor gäller</p>')

CSS = ('<style>.clist td,.clist th{vertical-align:top}.clist small{opacity:.75}'
       '@media(max-width:640px){.clist thead{display:none}.clist tr{display:block;padding:10px 14px;border-bottom:1px solid var(--line)}'
       '.clist th,.clist td{display:block;border:0!important;padding:2px 0!important}.clist th{font-size:16px}}</style>')


def pays(name):
    v = VERIFIED.get(name, {}).get("pays") or ""
    if not v and name in SITE:
        v = SITE[name][0]
    if not v and name in EXTRA:
        v = EXTRA[name]["pays"]
    return v.replace(" och ", " & ")


def url(name):
    return URLS.get(name) or EXTRA.get(name, {}).get("url", "")


def links(name):
    r = REVIEWS.get(name.lower())
    out = [f'<a href="{r}">Recension</a>'] if r else []
    if url(name):
        out.append(f'<a href="{url(name)}" rel="nofollow noopener" target="_blank">Till {e(name)}</a>')
    return " · ".join(out)


def names():
    seen = []
    for n in list(VERIFIED) + list(SITE) + list(EXTRA):
        if n not in seen:
            seen.append(n)
    return seen


def table(head, rows, note):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    tr = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in rows)
    return (f'{CSS}<div class="tablewrap"><table class="facts clist"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p class="note">{note}</p>{RG}')


def is_swish_uttag(name):
    return "Swish" in VERIFIED.get(name, {}).get("uttag", "")


def swish():
    rows = []
    sw = [n for n in names() if "Swish" in pays(n) or VERIFIED.get(n, {}).get("swish")]
    sw.sort(key=lambda n: (not is_swish_uttag(n), n))
    for n in sw:
        u = VERIFIED.get(n, {}).get("uttag", "")
        if not is_swish_uttag(n):
            ut = "Uttag: se casinots villkor"
        elif "direkt" in u.lower():
            ut = "Uttag direkt med Swish enligt casinot"
        else:
            ut = "Uttag: " + u.replace("Swish: ", "Swish ")
        rows.append((e(n), e(pays(n) or "Swish"), ut, links(n)))
    note = (f"{len(rows)} casinon med svensk licens som visar Swish på sin sajt eller i sina villkor. "
            "Kontrollerat på casinonas egna sidor 15–16 december 2026. Att ett casino tar emot Swish-insättningar betyder "
            "inte alltid att du kan ta ut med Swish, så läs uttagsvillkoren.")
    return table(["Casino", "Betalmetoder", "Uttag med Swish", ""], rows, note)


def applepay():
    ap = [n for n in names() if "Apple Pay" in pays(n)]
    rows = [(e(n), e(pays(n)), links(n)) for n in sorted(ap)]
    note = (f"{len(rows)} casinon med svensk licens som visar Apple Pay på sin sajt eller i sina villkor, kontrollerat 15 december 2026. "
            "Apple Pay används oftast bara för insättningar. Uttag görs då till bankkonto eller kort.")
    return table(["Casino", "Betalmetoder", ""], rows, note)


def uttag():
    ut = [n for n, v in VERIFIED.items() if v.get("uttag_min", 9999) < 9999]
    ut.sort(key=lambda n: (VERIFIED[n]["uttag_min"], n))
    rows = [(e(n), e(VERIFIED[n]["uttag"]), e(pays(n) or "Se casinots villkor"),
             "Kontrollerat " + e(VERIFIED[n]["checked"]), links(n)) for n in ut]
    note = ("Bara casinon där vi har hittat en uttagstid i casinots egna villkor eller på dess sajt. Tiden räknas från att casinot "
            "har godkänt uttaget, och det första uttaget kan ta längre tid om casinot behöver kontrollera dina uppgifter.")
    return table(["Casino", "Uttagstid enligt casinot", "Betalmetoder", "Datum", ""], rows, note)


def live():
    lv = [n for n in SITE if "live casino" in SITE[n][2]]
    rows = [(e(n), e(SITE[n][2]), links(n)) for n in sorted(lv)]
    note = (f"{len(rows)} casinon med svensk licens som visar live casino på sin startsida, kontrollerat 15 december 2026. "
            "Vilka bord och insatsgränser som finns skiljer sig mellan casinon, så titta i lobbyn innan du sätter in.")
    return table(["Casino", "Utbud enligt casinot", ""], rows, note)


MARK = "<!--lista:{k}-->"


def inject(s, key, old_heading, new_heading, intro):
    """Lägg listan överst i texten (före första h2) på en handskriven sida och ta bort den gamla
    platshållarsektionen old_heading. Idempotent via markörer."""
    import re
    start, end = MARK.format(k=key), MARK.format(k=key + "-slut")
    block = f"{start}<h2>{new_heading}</h2>\n<p>{intro}</p>\n{BUILD[key]()}{end}\n"
    if start in s:
        return re.sub(re.escape(start) + ".*?" + re.escape(end) + "\n?", lambda m: block, s, count=1, flags=re.S)
    s, n = re.subn(r"<h2[^>]*>" + re.escape(old_heading) + r"</h2>\s*<p>.*?</p>\s*", "", s, count=1, flags=re.S)
    if not n:
        raise SystemExit(f"Hittade inte rubriken '{old_heading}' för {key}")
    i = s.index("<h2", s.index("<h1"))
    return s[:i] + block + s[i:]


BUILD = {"swish": swish, "applepay": applepay, "uttag": uttag, "live": live}

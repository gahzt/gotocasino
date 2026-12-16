# Klickmätning: gör om alla utgående casinolänkar till /go/<casino>/ och bygger go-links.php.
# Körs sist av sidor.py och build.py. Kan köras flera gånger. Kör: python3 golinks.py
#
# En länk räknas som casinolänk om den går till en extern sajt och har rel="nofollow"/"sponsored"
# (stodlinjen, spelpaus m.fl. har inte det). Varje länk får:
#   src = sidan (t.ex. "nya-casinon", "start" för startsidan)
#   sec = närmaste id ovanför länken (t.ex. "cards" = topplistan, "nya-casinon")
#   pos = casinots plats i den delen (1 = först)
#   el  = knappens klass (cta, nk-cta, btn) eller "text"
# go.php loggar klicket utan cookies och utan IP och skickar vidare till casinot.
# Affiliatelänkar läggs in i AFFILIATE nedan. {subid} byts mot src_sec_pos så att nätverkets
# rapport visar vilken sida och plats som gav registreringen.
import html
import os
import re
import unicodedata
from urllib.parse import urlsplit, quote

# Casino-slug -> affiliatelänk. Lägg till när ett program godkänt oss. Exempel:
#   "luckycasino": "https://track.example.com/c?a=123&subid={subid}",
AFFILIATE = {
}

NOT_CASINO = ("stodlinjen.se", "spelpaus.se", "spelinspektionen.se", "skatteverket.se", "gotocasino.se")
A_RE = re.compile(r'<a\s[^>]*>', re.I)
ID_RE = re.compile(r'\sid="([^"]+)"')


def attr(tag, name):
    m = re.search(r'\s' + name + r'="([^"]*)"', tag)
    return html.unescape(m.group(1)) if m else ""


def set_attr(tag, name, value):
    if re.search(r'\s' + name + r'="', tag):
        return re.sub(r'(\s' + name + r'=")[^"]*(")', lambda m: m.group(1) + value + m.group(2), tag, count=1)
    return tag[:-1] + f' {name}="{value}">'


def slug_for(url):
    host = urlsplit(url).hostname or ""
    host = unicodedata.normalize("NFKD", host).encode("ascii", "ignore").decode()
    host = re.sub(r'^(www|spela)\.', "", host)
    base = host.rsplit(".", 1)[0]
    return re.sub(r'[^a-z0-9]+', "-", base.lower()).strip("-") or "okand"


def ascii_url(url):
    p = urlsplit(url)
    host = p.hostname or ""
    if host.isascii():
        return url
    return url.replace(host, host.encode("idna").decode(), 1)


def page_key(path):
    rel = os.path.relpath(path, ".").replace(os.sep, "/")
    rel = re.sub(r'(^|/)index\.html$', "", rel).replace(".html", "")
    return rel.strip("/").replace("/", "-") or "start"


def is_casino(tag):
    href, rel = attr(tag, "href"), attr(tag, "rel")
    if not href.startswith(("http://", "https://")):
        return False
    host = urlsplit(href).hostname or ""
    if any(host == d or host.endswith("." + d) for d in NOT_CASINO):
        return False
    return "nofollow" in rel or "sponsored" in rel


def rewrite(s, src, targets):
    # id:n som bara är ett casinos namn (t.ex. kort på /nya-casinon/) räknas inte som egen del
    names = {slug_for(attr(t, "href")).replace("-", "") for t in A_RE.findall(s) if is_casino(t)}
    out, last, sec, seen = [], 0, "top", {}
    for m in A_RE.finditer(s):
        # närmaste id före länken
        for idm in ID_RE.finditer(s, last, m.start()):
            if idm.group(1).replace("-", "") not in names:
                sec = idm.group(1)
        tag = m.group(0)
        if is_casino(tag):
            href = attr(tag, "href")
            slug = slug_for(href)
            targets.setdefault(slug, ascii_url(href))
            order = seen.setdefault(sec, [])
            if slug not in order:
                order.append(slug)
            pos = order.index(slug) + 1
            cls = (attr(tag, "class").split() or ["text"])[0]
            go = f"/go/{slug}/?src={quote(src)}&amp;sec={quote(sec)}&amp;pos={pos}&amp;el={quote(cls)}"
            new = set_attr(tag, "href", go)
            new = set_attr(new, "rel", "sponsored nofollow noopener")
            new = set_attr(new, "data-casino", slug)
            out.append(s[last:m.start()] + new)
        else:
            out.append(s[last:m.end()])
        last = m.end()
    out.append(s[last:])
    return "".join(out)


def php_str(v):
    return "'" + v.replace("\\", "\\\\").replace("'", "\\'") + "'"


def run(root="."):
    targets = {}
    # Befintliga /go/-länkar: läs gamla go-links.php så att mål inte försvinner vid omkörning.
    old = os.path.join(root, "go-links.php")
    if os.path.exists(old):
        for k, v in re.findall(r"'([a-z0-9-]+)' => \['((?:[^'\\]|\\.)*)'", open(old, encoding="utf-8").read()):
            targets[k] = re.sub(r"\\(.)", r"\1", v)
    n = 0
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("forslag", "go", "img", "__pycache__")]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dirpath, f)
            s = open(p, encoding="utf-8").read()
            new = rewrite(s, page_key(p), targets)
            if new != s:
                open(p, "w", encoding="utf-8").write(new)
                n += 1
    lines = ["<?php", "// Genereras av golinks.py. Ändra inte här: ändra AFFILIATE i golinks.py.",
             "// slug => [vanlig länk, affiliatelänk med {subid} eller tom]", "return ["]
    for slug in sorted(targets):
        lines.append(f"  {php_str(slug)} => [{php_str(targets[slug])}, {php_str(AFFILIATE.get(slug, ''))}],")
    lines.append("];")
    open(os.path.join(root, "go-links.php"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    missing = sorted(set(AFFILIATE) - set(targets))
    print(f"Klicklänkar: {n} sidor ändrade, {len(targets)} casinon, {len(AFFILIATE)} med affiliatelänk")
    if missing:
        print("VARNING: AFFILIATE-slug saknas på sajten:", ", ".join(missing))


if __name__ == "__main__":
    run()

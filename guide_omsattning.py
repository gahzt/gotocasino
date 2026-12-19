# Bygger guiden /omsattningskrav/: vad omsättningskrav är, hur de räknas och vad de kostar i teorin.
# Räkneexemplen bygger på riktiga erbjudanden ur fakta.VERIFIED (villkor vi har läst själva).
# Uppdatera EXEMPEL när villkoren ändras. Kör: python3 sidor.py
import html

from common import page, YEAR
from fakta import VERIFIED

e = html.escape
UPDATED = "17 december 2026"
INSATS = 200      # insättning i alla exempel (minsta insättning är högst 200 kr hos alla nedan)
HOUSE = 0.04      # teoretisk kostnad per omsatt krona vid 96 % RTP

# namn, procent, maxbonus, krav (x), bas: "bonus", "ins+bonus" eller "ins" (bonusen släpps efter omsättning av insättningen)
EXEMPEL = [
    ("Speedy Casino", 100, 1000, 30, "bonus", "/recensioner/speedy-casino/"),
    ("GoGo Casino", 100, 3000, 15, "ins", "/recensioner/gogo-casino/"),
    ("Expekt", 100, 3000, 20, "ins", "/recensioner/expekt/"),
    ("Mr Vegas", 100, 2000, 35, "ins", "/recensioner/mr-vegas/"),
    ("Casinostugan", 100, 1000, 20, "ins+bonus", "/recensioner/casinostugan/"),
    ("Lodur", 100, 2500, 20, "ins+bonus", "/recensioner/lodur/"),
    ("Cherry Casino", 200, 2000, 20, "ins+bonus", "/recensioner/cherry-casino/"),
    ("Vera&John", 100, 1000, 30, "ins+bonus", "/recensioner/vera-john/"),
    ("Hajper", 300, 600, 20, "ins+bonus", "/recensioner/hajper/"),
    ("Mega Fortune", 100, 1000, 10, "ins", "/recensioner/mega-fortune/"),
    ("Mr Green", 100, 500, 10, "bonus", "/recensioner/mr-green/"),
    ("Betsson", 100, 1000, 30, "ins+bonus", "/recensioner/betsson/"),
    ("Happy Casino", 100, 1000, 30, "ins+bonus", "/recensioner/happy-casino/"),
]
BAS = {"bonus": "bonusen", "ins": "insättningen", "ins+bonus": "insättning + bonus"}


def kr(n):
    return f"{round(n):,}".replace(",", " ") + " kr"


def rader():
    out = []
    for name, pct, cap, x, bas, rev in EXEMPEL:
        assert name in VERIFIED, name
        bonus = min(INSATS * pct / 100, cap)
        base = {"bonus": bonus, "ins": INSATS, "ins+bonus": INSATS + bonus}[bas]
        oms = base * x
        cost = oms * HOUSE
        out.append((oms, f'<tr><th scope="row"><a href="{rev}">{e(name)}</a></th><td>{pct} % upp till {kr(cap)}</td>'
                         f'<td>{x}x {BAS[bas]}</td><td>{kr(bonus)}</td><td>{kr(oms)}</td><td>{kr(cost)}</td></tr>'))
    out.sort(key=lambda t: t[0])
    return "".join(r for _, r in out)


CALC = '''
<div class="calc" id="raknare">
<p><label>Insättning (kr) <input id="c-ins" type="number" min="0" step="50" value="200"></label>
<label>Bonus (%) <input id="c-pct" type="number" min="0" step="25" value="100"></label>
<label>Maxbonus (kr) <input id="c-max" type="number" min="0" step="100" value="1000"></label>
<label>Omsättningskrav (x) <input id="c-x" type="number" min="0" step="1" value="20"></label>
<label>Kravet gäller <select id="c-bas"><option value="ib">insättning + bonus</option><option value="b">bara bonusen</option><option value="i">bara insättningen</option></select></label>
<label>Spelets RTP (%) <input id="c-rtp" type="number" min="80" max="99.9" step="0.1" value="96"></label>
<label>Insats per snurr (kr) <input id="c-bet" type="number" min="1" step="1" value="5"></label></p>
<p class="calc-out" id="c-out" aria-live="polite"></p>
</div>
<script>
(function(){
  var ids=["ins","pct","max","x","bas","rtp","bet"], f=function(i){return document.getElementById("c-"+i)};
  function fmt(n){return Math.round(n).toLocaleString("sv-SE")+" kr"}
  function run(){
    var ins=+f("ins").value||0, b=Math.min(ins*(+f("pct").value||0)/100, +f("max").value||0), x=+f("x").value||0,
        bas=f("bas").value, base=bas==="b"?b:(bas==="i"?ins:ins+b), oms=base*x, cost=oms*(1-(+f("rtp").value||96)/100),
        bet=+f("bet").value||1;
    f("out").innerHTML="Bonus: <b>"+fmt(b)+"</b> · Du måste spela för: <b>"+fmt(oms)+"</b> (ca "+Math.ceil(oms/bet).toLocaleString("sv-SE")+
      " snurr à "+bet+" kr) · Teoretisk kostnad: <b>"+fmt(cost)+"</b>"+(cost>b?" · <b>Kostnaden är större än bonusen.</b>":"");
  }
  ids.forEach(function(i){f(i).addEventListener("input",run)}); run();
})();
</script>
<style>.calc{background:#141c2e;border:1px solid #2a3552;border-radius:12px;padding:14px 16px;margin:12px 0}.calc label{display:inline-block;margin:0 14px 10px 0;font-size:14px}.calc input,.calc select{display:block;margin-top:4px;width:190px;max-width:100%;padding:6px 8px;border-radius:8px;border:1px solid #2a3552;background:#0f1522;color:inherit;font:inherit}.calc-out{margin:6px 0 0;font-size:15px}</style>
'''

BODY = f'''
<p>Omsättningskrav är det villkor som avgör om en casinobonus är värd något. Kravet anger hur många gånger du måste spela för pengarna innan du kan ta ut dem. Här visar vi hur du räknar, vad kravet kostar i teorin och hur riktiga erbjudanden från casinon med svensk licens står sig mot varandra.</p>

<h2>Vad är ett omsättningskrav?</h2>
<p>Får du en bonus på 200 kr med 30x omsättningskrav måste du lägga spel för 30 × 200 kr = 6 000 kr innan bonusen och vinsterna blir uttagsbara. Det betyder inte att du förlorar 6 000 kr. Pengarna går runt: du satsar, vinner en del tillbaka och satsar igen. Men varje insats kostar i snitt en liten del, och det är den kostnaden som avgör om bonusen lönar sig.</p>

<h2>Tre sätt att räkna, och därför är 20x inte alltid 20x</h2>
<p>Det viktigaste i villkoren är <strong>vad</strong> kravet gäller. Samma siffra kan betyda helt olika mycket spel. Exempel med 200 kr insättning och 100 % bonus (200 kr):</p>
<div class="tablewrap"><table class="facts">
<thead><tr><th scope="col">Kravet gäller</th><th scope="col">Uträkning</th><th scope="col">Du spelar för</th></tr></thead>
<tbody>
<tr><th scope="row">Bara bonusen, 20x</th><td>20 × 200 kr</td><td>4 000 kr</td></tr>
<tr><th scope="row">Insättning + bonus, 20x</th><td>20 × (200 + 200) kr</td><td>8 000 kr</td></tr>
<tr><th scope="row">Insättningen, 20x, bonusen släpps efteråt</th><td>20 × 200 kr</td><td>4 000 kr</td></tr>
</tbody></table></div>
<p>Krav på insättning + bonus är alltså dubbelt så tungt som samma siffra på bara bonusen. Läs alltid den meningen i villkoren.</p>

<h2>Vad kostar ett omsättningskrav i teorin?</h2>
<p>Varje spel har en återbetalning (RTP). En slot med 96 % RTP betalar i snitt tillbaka 96 kr per 100 kr du satsar, över väldigt många spel. Den teoretiska kostnaden är alltså 4 % av allt du omsätter:</p>
<p><strong>Teoretisk kostnad = det du måste spela för × (100 % − RTP)</strong></p>
<p>Räkneexempel: 8 000 kr i omsättning × 4 % = 320 kr. Är bonusen 200 kr kostar kravet i snitt mer än bonusen är värd. Är bonusen 400 kr och omsättningen 4 000 kr blir kostnaden 160 kr, och då är kravet i teorin mindre än bonusen.</p>
<p>Det här är ett genomsnitt. I verkligheten kan du förlora hela saldot innan kravet är uppfyllt, eller vinna mer. Spelen ger ingen garanterad återbetalning på kort sikt, och de flesta spelare förlorar pengar över tid.</p>

<h2>Riktiga erbjudanden räknade på samma sätt</h2>
<p>Tabellen räknar välkomstbonusar vi själva har läst villkoren för, med {INSATS} kr insättning och 96 % RTP. Sorterad efter hur mycket du måste spela för. Kontrollerat 15–17 december 2026, villkoren kan ändras.</p>
<div class="tablewrap"><table class="facts">
<thead><tr><th scope="col">Casino</th><th scope="col">Bonus</th><th scope="col">Krav</th><th scope="col">Bonus vid {INSATS} kr</th><th scope="col">Spela för</th><th scope="col">Teoretisk kostnad</th></tr></thead>
<tbody>{rader()}</tbody></table></div>
<p class="note">Teoretisk kostnad = omsättning × 4 %. Den visar hur tungt kravet är, inte vad du kommer att vinna eller förlora. Maxinsats, spel som inte räknas och tidsgräns (oftast 60 dagar) står i varje recension.</p>

<h2>Räkna själv</h2>
<p>Fyll i villkoren från ett erbjudande du funderar på:</p>
{CALC}

<h2>Fem saker att kolla i villkoren</h2>
<ol>
<li><strong>Vad kravet gäller:</strong> bonusen, insättning + bonus eller bara insättningen.</li>
<li><strong>Tidsgräns:</strong> hos svenska casinon oftast 60 dagar. Hinner du inte förfaller bonusen.</li>
<li><strong>Maxinsats:</strong> ofta 30–50 kr per spel medan bonusen är aktiv. Satsar du mer kan vinsten tas bort.</li>
<li><strong>Vilka spel som räknas:</strong> livecasino och bordsspel räknas ofta inte, eller bara till en del.</li>
<li><strong>Åldersgräns för bonusen:</strong> vissa casinon ger bara bonus till spelare över 20 eller 25 år.</li>
</ol>

<h2>Slippa omsättningskrav helt</h2>
<p>Du kan alltid tacka nej till bonusen och spela med dina egna pengar. Då kan du ta ut när du vill. Flera casinon har ingen välkomstbonus alls, eller free spins där vinsterna är dina direkt. De står på sidan <a href="/casino-utan-omsattningskrav/">casino utan omsättningskrav</a>. Jämför fler erbjudanden på <a href="/casino-bonus/">casino bonus</a> och läs om återbetalning i vår <a href="/vilket-casino-vinner-man-mest-pa/">RTP-guide</a>.</p>
<p>Spela bara för pengar du har råd att förlora, och se aldrig en bonus som ett sätt att tjäna pengar. Behöver du stöd: <a href="https://stodlinjen.se/">Stödlinjen</a> 020-81 91 00. Stäng av dig från allt licensierat spel på <a href="https://www.spelpaus.se/">Spelpaus.se</a>.</p>
'''

FAQ = [
    ("Vad betyder 30x omsättningskrav?",
     "Att du måste spela för 30 gånger beloppet kravet gäller innan du kan ta ut bonusen och vinsterna. Med 200 kr bonus och krav på bonusen blir det 6 000 kr."),
    ("Hur räknar man ut omsättningskrav?",
     "Multiplicera kravet med det belopp det gäller: bonusen, insättning plus bonus eller insättningen. 20x på 200 kr insättning plus 200 kr bonus blir 20 × 400 = 8 000 kr."),
    ("Vad är ett bra omsättningskrav?",
     "Ju lägre desto bättre. Inget krav eller 1x är bäst. Räkna ut den teoretiska kostnaden, omsättning × (100 % − RTP), och jämför med bonusens storlek."),
    ("Kan jag ta ut pengar innan omsättningskravet är uppfyllt?",
     "Dina egna insatta pengar kan du ofta ta ut, men då försvinner bonusen och vinster från den. Läs casinots villkor, reglerna skiljer sig."),
    ("Måste jag ta emot bonusen?",
     "Nej. Du kan tacka nej och spela med egna pengar utan omsättningskrav."),
]


def build():
    return page("/omsattningskrav/", f"Omsättningskrav – så räknar du (med exempel) {YEAR}",
                "Så räknar du ut omsättningskrav: bonus, insättning + bonus eller insättning. Räkneexempel, teoretisk kostnad och riktiga erbjudanden från svenska casinon.",
                "Omsättningskrav – så räknar du", "Omsättningskrav – så räknar du ut vad en bonus kostar",
                f"Uppdaterad {UPDATED} · Av Redaktionen · Villkor kontrollerade hos casinona",
                BODY, FAQ, crumbs=[("Start", "/"), ("Casino bonus", "/casino-bonus/"), ("Omsättningskrav", "/omsattningskrav/")])

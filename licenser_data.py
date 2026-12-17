# Data till licenstrackern (/casinolicenser/). Uppdateras en gång i månaden.
#
# Så uppdaterar du (ca 30 min):
# 1. Öppna Spelinspektionens licensregister, välj licenstyp "Kommersiellt online" och "Visa alla".
#    Jämför bolagslistan med LICENSER nedan. Nytt bolag: öppna det och skriv in datum. Försvunnet bolag: ta bort raden.
#    Ändrade datum (förnyad licens): öppna bolag vars licens låg nära slutdatum och skriv in de nya datumen.
# 2. Nya webbadresser: sök adressen i registret (licensurl-sidan visar licensinnehavaren) och lägg till varumärket.
# 3. Återkallade licenser: Spelinspektionens beslutslista, filter "Återkallande". Lägg nya beslut i ATERKALLADE.
# 4. Ändra SNAPSHOT till dagens datum och kör python3 build.py. Förra månadens bolagslista sparas i
#    licens_historik.json, och sidan visar själv vilka bolag som tillkommit eller försvunnit sedan dess.
# Ring aldrig registrets JSON-API direkt, använd sidorna.

SNAPSHOT = "2026-12-17"

# (licensinnehavare, onlinelicens från, onlinelicens till (None = inget slutdatum i registret),
#  har även vadhållningslicens, [casinon och spelsajter som registret listar under bolaget])
# Varumärken är bara de vi själva har slagit upp i registret. Tom lista = inte kontrollerat än.
LICENSER = [
    ("888 Sweden Limited", "2024-01-01", "2028-12-31", True, ["888 Casino"]),
    ("AB Trav och Galopp", "2024-01-01", "2028-12-31", True, ["ATG"]),
    ("Alpix Limited", "2024-12-01", "2029-11-30", True, ["Swiper"]),
    ("Antenor Services Limited", "2026-09-17", "2031-09-16", True, ["One Casino"]),
    ("Anthium Technologies Limited", "2025-02-20", "2030-02-19", False, ["Wunderino"]),
    ("Auto Nordic Ltd", "2024-01-01", "2028-12-31", False, ["Jalla Casino"]),
    ("Avento MT Limited", "2023-01-31", "2028-01-31", True, ["Frank Casino", "Mr Bit", "SlotV"]),
    ("Betcentury Sweden Ltd", "2026-02-17", "2031-02-16", False, ["FunkySpins"]),
    ("Bethard Sweden Ltd", "2026-04-30", "2031-04-29", True, ["Bethard"]),
    ("Blue Star Planet Limited", "2023-01-01", "2027-12-31", True, []),
    ("BRAGI SERVICES LIMITED", "2025-06-10", "2030-06-09", True, ["Vera&John"]),
    ("BS Nordic Ltd", "2024-01-01", "2028-12-31", True, ["Betsafe"]),
    ("Buccone Trading Limited", "2025-10-03", "2028-10-02", True, ["One Rush"]),
    ("Casinolinjen Sweden LTD", "2026-11-17", "2031-11-16", True, ["Casinolinjen", "CasinoFruit"]),
    ("Casinostugan Ltd", "2025-10-30", "2030-10-29", True, ["Casinostugan"]),
    ("Cherry Online Ltd", "2025-06-17", "2030-06-16", True, ["Cherry Casino"]),
    ("CoinToss Limited", "2025-03-04", "2030-03-03", True, ["Jubla"]),
    ("ComeOn Sweden Ltd", "2025-10-30", "2030-10-29", True, ["ComeOn"]),
    ("DBET Ltd", "2025-04-01", "2030-03-31", True, ["DBET"]),
    ("Domherre Limited", "2026-01-20", "2031-01-19", False, ["Bingo.com"]),
    ("Dreambox Games OÜ", "2024-01-18", "2029-01-17", False, ["Chanz"]),
    ("Enlabs Nordics OÜ", "2024-05-28", "2029-05-27", True, ["Ninja Casino", "Nano Casino", "Boost Casino", "Optibet", "Superbet"]),
    ("EntBox Limited", "2026-04-02", "2031-04-01", True, ["Reviant"]),
    ("Forseti Services Limited", "2022-06-29", "2027-06-28", True, ["Happy Casino"]),
    ("Gazelle Co. Limited", "2023-10-31", "2028-10-31", True, ["GoGo Casino"]),
    ("Glitnor Services Limited", "2024-04-15", "2027-04-14", True, ["Lucky Casino"]),
    ("Glitstar Limited", "2024-06-20", "2027-06-19", True, ["Flax Casino"]),
    ("Greven Limited", "2026-01-20", "2031-01-19", True, ["Storspelare"]),
    ("Gullviva Services Limited", "2025-09-16", "2030-09-15", False, ["Otto Casino"]),
    ("Hajper Ltd", "2025-10-30", "2030-10-29", True, ["Hajper"]),
    ("Hillside (Europe) ENC", "2024-01-01", "2028-12-31", True, ["bet365"]),
    ("Interwetten Gaming Ltd", "2024-01-01", "2028-12-31", True, ["Interwetten"]),
    ("Isix Limited", "2024-12-01", "2029-11-30", True, ["YoYo Casino"]),
    ("Kaprifol Services Limited", "2025-10-23", "2030-10-22", True, ["Unibet"]),
    ("Kungaslottet Ltd", "2023-12-05", "2028-12-04", True, ["Kungaslottet"]),
    ("L&L Europe Limited", "2024-01-01", "2028-12-31", True, ["Casino Casino", "Fun Casino", "Hyper Casino", "Karl Casino", "No Bonus Casino", "Race Casino", "Yako Casino", "Yeti Casino"]),
    ("LeoEx Ltd", "2023-12-05", "2028-12-04", True, ["Expekt"]),
    ("Megafortune Ltd", "2025-04-01", "2030-03-31", True, ["Mega Fortune"]),
    ("Megariches Ltd", "2025-04-01", "2030-03-31", True, ["Mega Riches"]),
    ("MGMNordic Ltd", "2024-10-16", "2029-10-15", True, ["BetMGM"]),
    ("MOA Gaming Sweden Ltd", "2025-10-30", "2030-10-29", True, ["Lyllo Casino"]),
    ("Mr Green Limited", "2024-03-27", "2029-03-26", True, ["Mr Green"]),
    ("Mr Vegas Ltd", "2026-02-01", "2031-01-31", True, ["Mr Vegas"]),
    ("Myntet Limited", "2024-07-02", "2029-07-01", False, ["Klirr"]),
    ("NGG Nordic Ltd", "2024-01-01", "2028-12-31", True, ["NordicBet"]),
    ("Northix Limited", "2025-12-18", "2030-12-17", True, ["Lodur"]),
    ("NSUS Malta Limited", "2026-04-30", "2029-04-29", False, []),
    ("Oddit Limited", "2023-11-21", "2028-11-21", True, ["Casumo"]),
    ("Paf International p.l.c.", "2025-05-03", "2030-05-02", True, ["Paf"]),
    ("PAF MT Limited", "2025-02-03", "2030-02-02", True, ["1X2", "Casino Epic", "Svajpa"]),
    ("PAF New Tech Limited", "2024-09-01", "2029-08-31", True, ["Golden Bull", "Körba"]),
    ("Polar Limited", "2024-01-01", "2028-12-31", True, ["Coolbet"]),
    ("Premiergaming Ltd", "2024-01-29", "2027-01-28", True, ["Pronto Casino"]),
    ("Prozone Limited", "2022-09-13", "2027-09-12", True, ["Fastbet", "Supersnabbt", "Turbovegas"]),
    ("Roar Vegas Ltd", "2023-11-28", "2028-11-27", True, ["LeoVegas"]),
    ("Roi Roger Limited", "2024-03-06", "2029-03-05", False, ["Pop Casino"]),
    ("Romix Limited", "2022-11-22", "2027-11-21", True, ["Campobet"]),
    ("Scandix Limited", "2024-12-01", "2029-11-30", True, ["Betinia"]),
    ("SCGO Limited", "2023-12-20", "2028-12-19", True, ["Vbet"]),
    ("Skill On Net Ltd", "2025-03-21", None, False, ["PlayOJO", "Red Kings", "Genting Casino", "Metal Casino", "Regency Casino", "Megaways Casino", "GeckoPlay", "Lord Ping", "Swift Casino", "PlayKasino", "Spin Genie", "Winlandia", "Luna Casino"]),
    ("Snabbare Ltd", "2025-10-30", "2030-10-29", True, ["Snabbare"]),
    ("Speedy Ltd", "2025-03-01", "2030-02-28", True, ["Snurr Casino", "X3000"]),
    ("Speedy Originals Ltd", "2026-04-26", "2031-04-25", True, ["Speedy Casino", "SpeedyBet"]),
    ("Spin Nordic Ltd", "2026-08-24", "2031-08-23", True, ["Betsson"]),
    ("SuprPlay Limited", "2024-03-06", "2029-03-05", False, ["Duelz", "Nyspins", "Byt Casino"]),
    ("Svenska Spel Sport & Casino AB", "2024-01-01", "2028-12-31", True, ["Svenska Spel Casino", "Momang Casino"]),
    ("SverigeCasino Limited", "2023-03-08", "2028-03-07", True, ["Spelklubben"]),
    ("Swedix Limited", "2026-01-15", "2031-01-14", True, ["Quick Casino"]),
    ("Tipwin Limited", "2024-01-01", "2028-12-31", True, ["Tipwin"]),
    ("Tombola International PLC", "2024-01-01", "2028-12-31", False, ["Tombola"]),
    ("TSG Interactive PLC", "2024-01-01", "2028-12-31", True, ["PokerStars"]),
    ("Tussilago Limited", "2025-11-24", "2030-11-23", False, ["Maria Casino"]),
    ("UnionJack Limited", "2024-12-03", "2029-12-02", True, ["Frank & Fred"]),
    ("United Lottery Solutions Ltd", "2026-02-04", "2029-02-03", True, ["Lottoland"]),
    ("Videoslots Ltd", "2024-01-01", "2028-12-31", False, ["Videoslots"]),
]

# Återkallade licenser enligt Spelinspektionens beslutslista (filter "Återkallande").
# (beslutsdatum, bolag, licenstyp, kort förklaring)
ATERKALLADE = [
    ("2026-10-01", "Charm Entertainment AB", "Landbaserat kasinospel (inte online)",
     "Interimistiskt beslut. Spelinspektionen bedömde att bolaget sannolikt inte längre uppfyller kraven för licens. Beslutet är överklagat."),
    ("2019-06", "SafeEnt Limited", "Kommersiellt online och vadhållning",
     "Licensen återkallades för brister i spelansvar och åtgärder mot penningtvätt."),
]

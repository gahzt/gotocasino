# Kontrollerade fakta om casinona. Används av startsida.py och listor.py (Swish, Apple Pay, uttag, live casino).
# Regel: bara uppgifter som är kontrollerade mot casinots egna sidor.

# Kontrollerat mot casinots egna sidor (se recensionerna).
VERIFIED = {
    "Otto Casino": dict(
        swish=True, nokonto=True, uttag="Inom minuter enligt casinot", uttag_min=10,
        bonus="10 free spins utan insättning eller 100 % upp till 1 500 kr",
        terms="Free spins: 1x omsättningskrav. Insättningsbonus: 35x omsättningskrav, minsta insättning 200 kr, 60 dagar. Kontrollerat 6 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="6 december 2026", bonus_kr=1500, bsort=-1500),
    "Speedy Casino": dict(
        swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5,
        bonus="100 % upp till 1 000 kr",
        terms="30x omsättningskrav på bonusen, minsta insättning 100 kr. Kontrollerat 6 dec 2026.",
        fs=False, nowager=False, pays="Swish, Zimpler & Apple Pay", checked="17 december 2026", bonus_kr=1000, bsort=-1000),
    "Snurr Casino": dict(
        swish=True, nokonto=True, uttag="Direkt med Swish", uttag_min=5, mindep=200,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Snurr har valt bort välkomstbonusen. Minsta insättning och uttag 200 kr. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Zimpler", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Svajpa": dict(
        swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5, mindep=100,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Minsta insättning 100 kr, minsta uttag 200 kr. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish, Trustly, Apple Pay & kort", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Mr Vegas": dict(
        swish=False, nokonto=False, uttag="Inom 48 timmar enligt villkoren", uttag_min=2880, mindep=100,
        bonus="100 % upp till 2 000 kr + 11 free spins",
        terms="Bonusen släpps i 10 delar, totalt 35x insättningen i omsättning, maxinsats 10 kr, 60 dagar. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="", checked="15 december 2026", bonus_kr=2000, bsort=-2000),
    "Paf": dict(
        swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5, mindep=100,
        bonus="99 free spins utan omsättningskrav",
        terms="99 free spins à 1 kr på Golden Joker vid första insättningen, minst 100 kr. Inget omsättningskrav på vinsterna. Kontrollerat 15 dec 2026.",
        fs=True, nowager=True, pays="Swish, Trustly & kort", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Hajper": dict(
        swish=True, nokonto=True, uttag="Inom 15 min enligt casinot", uttag_min=15, mindep=200,
        bonus="300 % upp till 600 kr + 100 free spins",
        terms="20x omsättning på insättning + bonus, minsta insättning 200 kr, maxinsats 50 kr, 60 dagar. Bonusen från 20 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=600, bsort=-600),
    "Casinostugan": dict(
        swish=True, nokonto=False, uttag="0–2 arbetsdagar enligt casinot", uttag_min=2880, mindep=100,
        bonus="100 % upp till 1 000 kr + 100 free spins",
        terms="20x omsättning på insättning + bonus, minsta insättning 100 kr, maxinsats 30 kr, 60 dagar. Bonusen från 20 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly & kort", checked="15 december 2026", bonus_kr=1000, bsort=-1000),
    "Snabbare": dict(
        swish=True, nokonto=True, uttag="Inom 15 min enligt casinot", uttag_min=15, mindep=100,
        bonus="Ingen välkomstbonus just nu",
        terms="Snabbare skriver att ett nytt välkomsterbjudande kommer snart. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Unibet": dict(swish=True, nokonto=False, uttag="Upp till 24 timmar med Trustly", uttag_min=1440, mindep=100,
        bonus="50 free spins (1x) eller 100 % upp till 1 000 kr",
        terms="Free spins: sätt in 100 kr, 50 spins à 2 kr, 1x omsättning. Bonus: minsta insättning 200 kr, 30x. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly, Apple Pay & kort", checked="15 december 2026", bonus_kr=1000, bsort=-1000),
    "Maria Casino": dict(swish=True, nokonto=False, uttag="Upp till 24 timmar med Trustly", uttag_min=1440, mindep=200,
        bonus="10 free spins utan insättning eller 100 % upp till 1 500 kr",
        terms="Free spins: 2 kr/st, 1x omsättning. Bonus: minsta insättning 200 kr, 35x, bara slots, 60 dagar. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly, Apple Pay & kort", checked="15 december 2026", bonus_kr=1500, bsort=-1500),
    "Lucky Casino": dict(swish=True, nokonto=False, uttag="Direkt enligt casinot", uttag_min=5, mindep=100,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Lucky har inga välkomstbonusar och inga avgifter enligt casinot. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Expekt": dict(swish=True, nokonto=False, uttag="Inom några minuter enligt casinot", uttag_min=10, mindep=100,
        bonus="100 % upp till 3 000 kr + 100 free spins",
        terms="Bonusen fås efter 20x omsättning av insättningen inom 60 dagar. Livespel räknas inte. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=3000, bsort=-3000),
    "ComeOn": dict(swish=True, nokonto=False, uttag="0–2 arbetsdagar enligt casinot", uttag_min=2880, mindep=250,
        bonus="300 % upp till 750 kr + 100 free spins",
        terms="20x omsättning, minsta insättning 250 kr, 60 dagar. Bonusen från 20 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish, Trustly & kort", checked="17 december 2026", bonus_kr=750, bsort=-750),
    "Cherry Casino": dict(swish=True, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="200 % upp till 2 000 kr",
        terms="20x omsättning på insättning + bonus, minsta insättning 100 kr, maxinsats 50 kr, 60 dagar. Kontrollerat 15 dec 2026.",
        fs=False, nowager=False, pays="", checked="15 december 2026", bonus_kr=2000, bsort=-2000),
    "Körba": dict(swish=True, nokonto=False, uttag="Direkt med Swish", uttag_min=5, mindep=9999,
        bonus="Ingen välkomstbonus – inga omsättningskrav",
        terms="Körba har ingen välkomstbonus. Uttag med Swish direkt, Trustly oftast samma dag. Kontrollerat 15 dec 2026.",
        fs=False, nowager=True, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=None, bsort=1),
    "Reviant": dict(swish=True, nokonto=False, uttag="0–2 arbetsdagar enligt casinot", uttag_min=2880, mindep=100,
        bonus="300 % upp till 750 kr + 25 free spins",
        terms="20x omsättning, maxinsats 30 kr, 60 dagar. Bonusen bara för spelare över 25 år. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish & Trustly", checked="15 december 2026", bonus_kr=750, bsort=-750),
    "Lodur": dict(swish=True, nokonto=False, uttag="Swish: normalt inom minuter enligt casinot", uttag_min=15, mindep=100,
        bonus="100 % upp till 2 500 kr",
        terms="20x omsättning på bonus + insättning, minsta insättning 100 kr, 60 dagar. Kontrollerat 15 dec 2026.",
        fs=False, nowager=False, pays="Swish & Zimpler", checked="15 december 2026", bonus_kr=2500, bsort=-2500),
    "GoGo Casino": dict(swish=False, nokonto=False, uttag="Se casinots villkor", uttag_min=9999, mindep=100,
        bonus="100 % upp till 3 000 kr + 150 free spins",
        terms="Bonusen fås efter 15x omsättning av insättningen inom 60 dagar. Livespel räknas inte. Minsta insättning 100 kr. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="", checked="15 december 2026", bonus_kr=3000, bsort=-3000),
    "Jalla Casino": dict(swish=True, nokonto=True, uttag="Inom några minuter", uttag_min=5, mindep=200,
        bonus="100 free spins på Pirots 5",
        terms="Vid första insättningen på minst 200 kr. Vinsterna omsätts 20 gånger. Spinnen gäller 60 dagar. Kontrollerat 15 dec 2026.",
        fs=True, nowager=False, pays="Swish och Trustly", checked="15 december 2026"),
}

# Licensierade webbadresser (licenskoll 15 dec 2026). Vanliga länkar tills affiliatelänkar finns.
URLS = {
    "Bet365": "https://www.bet365.com/", "LeoVegas": "https://www.leovegas.com/", "Unibet": "https://www.unibet.se/",
    "Lucky Casino": "https://www.luckycasino.com/", "Expekt": "https://www.expekt.se/", "Videoslots": "https://www.videoslots.com/",
    "Casinostugan": "https://www.casinostugan.com/", "Maria Casino": "https://www.mariacasino.se/", "Paf": "https://www.paf.se/",
    "Hajper": "https://www.hajper.com/", "Happy Casino": "https://www.happycasino.com/", "Mr Vegas": "https://www.mrvegas.com/sv/",
    "Snabbare": "https://www.snabbare.com/", "Betsson": "https://www.betsson.com/sv", "ComeOn": "https://www.comeon.com/",
    "Mr Green": "https://www.mrgreen.com/", "Speedy Casino": "https://www.speedycasino.com/", "Cherry Casino": "https://www.cherry.com/",
    "Svenska Spel Casino": "https://spela.svenskaspel.se/", "Bethard": "https://www.bethard.com/", "GoGo Casino": "https://www.gogocasino.com/",
    "Jalla Casino": "https://www.jallacasino.se/", "Otto Casino": "https://www.ottocasino.se/",
    "Körba": "https://körba.se/", "Svajpa": "https://www.svajpa.se/", "FunkySpins": "https://www.funkyspins.com/",
    "Snurr Casino": "https://www.snurrcasino.se/", "Reviant": "https://www.reviant.com/", "Mega Fortune": "https://www.megafortune.com/",
    "PlayKasino": "https://www.playkasino.com/se", "Lodur": "https://www.lodur.se/",
}

# Fakta från casinonas egna startsidor (kontrollerat i webbläsare 15 dec 2026):
# betalmetoder (text/logotyper), BankID och utbud. Bara det som syns på sajten.
SITE = {
    "Unibet": ("Swish, Trustly & Apple Pay", False, "Casino, live casino & sport"),
    "Lucky Casino": ("Swish, Trustly & kort", True, "Casino, live casino & sport"),
    "Expekt": ("Swish, Trustly & kort", True, "Casino, live casino & sport"),
    "Casinostugan": ("", True, "Casino, live casino & betting"),
    "Maria Casino": ("Swish, Trustly & Apple Pay", True, "Casino, live casino & bingo"),
    "Paf": ("Swish, Trustly & Apple Pay", True, "Casino, live casino, sport & poker"),
    "Hajper": ("Swish & Trustly", True, "Casino, live casino & betting"),
    "Snabbare": ("Swish & Trustly", True, "Casino, live casino & sport"),
    "ComeOn": ("Swish & Trustly", True, "Casino, live casino & sport"),
    "Speedy Casino": ("", True, "Casino & live casino"),
    "Cherry Casino": ("Swish, Trustly & kort", True, "Casino & live casino"),
    "Svenska Spel Casino": ("", False, "Casino, live casino & sport"),
    "Bethard": ("Swish, Trustly & Apple Pay", False, "Casino, live casino & sport"),
    "Otto Casino": ("", True, "Casino & live casino"),
    "Körba": ("Swish & Trustly", False, "Casino & live casino"),
    "Svajpa": ("", False, "Casino & live casino"),
    "FunkySpins": ("Swish, Trustly & kort", True, "Casino & live casino"),
    "Snurr Casino": ("", False, "Casino & live casino"),
    "Reviant": ("Swish & Trustly", True, "Casino, live casino & betting"),
    "Mr Vegas": ("", False, "Casino & live casino"),
    "Mega Fortune": ("", False, "Slots, live casino & jackpottar"),
    "Lodur": ("Swish & Zimpler", True, "Casino & live casino"),
}

# Antal spel: bara uppgifter som casinot själv anger på sin sajt (kontrollerat 15 dec 2026)
GAMES = {
    "Otto Casino": "Över 2 500 spel", "Speedy Casino": "Drygt 7 000 slots", "Mr Vegas": "Över 4 500 spel",
    "Expekt": "Över 2 000 casinospel", "Casinostugan": "Närmare 5 000 slots och bordsspel", "Jalla Casino": "Över 3 000 spel",
}

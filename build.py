# Bygger hela sajten till statisk HTML. Kör: python3 build.py
# Månadens topplista (MONTH, UPDATED och sökdata) finns i forslag.py, verifierade casinouppgifter i fakta.py.
# Bara casinon med aktiv svensk licens.
import runpy

runpy.run_path("startsida.py")  # startsidan (design och data från forslag.py)
runpy.run_path("sidor.py")      # alla undersidor, recensioner, SEO-taggar och /go/-länkar

"""Baut plan.json aus den Übungen (exercises.py, exercises2.py) und den Workouts unten.

Ein Eintrag: it("kniebeuge", sets, reps=12 | time=30, rest=Pause, side=True (pro Seite), kb=it(...))
kb = Zusatz-Übung, die ab dem Kettlebell-Datum automatisch direkt nach dieser Übung dazukommt (nichts wird ersetzt).
Blöcke mit "rounds": n laufen als Zirkel n-mal durch.
"""
import json, math, sys
sys.path.insert(0, ".")
import exercises2  # noqa: F401  (registriert die zusätzlichen Übungen)
import exercises3  # Neues Equipment: Gleitscheiben, Manschetten, Tube-Expander, Powerband, Mini-/Stoffbänder
import exercises4  # noqa: F401  (Kettlebell-Abläufe)
from exercises import E

KB_FROM = "2026-12-26"
TIMING = {"perRep": 3, "setup": 5, "min": 20, "switch": 5, "prep": 10}


def it(ex, sets=1, reps=None, time=None, rest=20, side=False, kb=None, dur=None):
    d = {"ex": ex, "sets": sets}
    if reps is not None: d["reps"] = reps
    if time is not None: d["time"] = time
    if rest: d["rest"] = rest
    if side: d["side"] = True
    if dur: d["dur"] = dur
    if kb: d["kb"] = kb
    return d


def B(name, *items, rounds=1):
    # Kettlebell-Übungen sind ein Zusatz: sie kommen ab KB_FROM direkt NACH der Übung dazu, nichts wird entfernt
    flat = []
    for x in items:
        kb = x.pop("kb", None)
        flat.append(x)
        if kb: flat.append({**kb, "kbOnly": True})
    b = {"name": name, "items": flat}
    if rounds > 1: b["rounds"] = rounds
    return b


def W(cat, focus, goal, *blocks):
    return {"cat": cat, "focus": focus, "title": f"{cat} – {focus}", "goal": goal, "blocks": list(blocks)}


CATS = {
    "Explosivkraft": {"color": "#fb923c", "emoji": "⚡"},
    "BodyHealth": {"color": "#2dd4bf", "emoji": "🌿"},
    "Looks": {"color": "#f472b6", "emoji": "✨"},
    "Kondition": {"color": "#f87171", "emoji": "🔥"},
    "Maximalkraft": {"color": "#60a5fa", "emoji": "🏋️"},
    "Komplett": {"color": "#a78bfa", "emoji": "★"},
    "Tabata": {"color": "#f43f5e", "emoji": "⏱️"},
}

W_ = {}

# =====================================================================
# SMALL: 20 Min, Zuhause (Klimmzugstange, TRX, Therabänder; ab 26.12. Kettlebells)
# =====================================================================
W_["s-sprung"] = W("Explosivkraft", "Sprungkraft",
  "Kraft für höhere Sprünge bei Angriff und Block, ganz ohne Springen. Die Sprünge selbst trainierst du im Gym.",
  B("Aufwärmen", it("hampelmann", time=60, rest=10), it("worldsgreatest", reps=3, side=True, rest=10), it("kniebeuge", reps=12, rest=15)),
  B("Sprungkraft", it("squattoe", 3, reps=6, rest=40, kb=it("kbswing", 3, reps=10, rest=35)), it("hipthrustbw", 3, reps=10, rest=30),
    it("kneedrive", 2, reps=5, side=True, rest=25), it("trxpistol", 2, reps=5, side=True, rest=30), it("stepdown", 2, reps=5, side=True, rest=15)),
  B("Sehnen & Prävention", it("calfraise", 2, reps=10, side=True, rest=15), it("tibraise", 2, reps=15, rest=15, kb=it("kbcalf", 2, reps=10, side=True, rest=15)),
    it("calfstretch", time=30, side=True, rest=0)),
)
W_["s-schulter"] = W("Explosivkraft", "Schulter & Schlagarm",
  "Härterer Angriffsschlag und Aufschlag: schnelle Kraft in Schulter, Rücken und Rumpf, mit Schutz für die Rotatorenmanschette.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("scappull", 2, reps=6, rest=15), it("bander", reps=12, side=True, rest=15)),
  B("Schnellkraft", it("explpush", 3, reps=8, rest=30), it("trxpowerrow", 3, reps=8, rest=40, kb=it("kbclean", 3, reps=5, side=True, rest=40)),
    it("bandthrow", 2, reps=10, side=True, rest=30), it("klimmzugexp", 3, reps=3, rest=40), it("russiantwist", 2, time=30, rest=20, kb=it("kbrussian", 2, time=30, rest=20))),
  B("Schulterschutz", it("trxy", 2, reps=10, rest=20, kb=it("kbhalo", 2, reps=6, rest=20)), it("pecstretch", time=30, side=True, rest=0)),
)
W_["s-speed"] = W("Explosivkraft", "Schnelligkeit & Antritt",
  "Schneller erster Schritt, schnelle Füße und Richtungswechsel für Abwehr und Annahme.",
  B("Aufwärmen", it("hampelmann", time=45, rest=10), it("bootyabduct", reps=8, side=True, rest=15), it("worldsgreatest", reps=3, side=True, rest=10)),
  B("Antritt", it("sliderclimber", 4, time=15, rest=25), it("awkneedrive", 3, reps=5, side=True, rest=30), it("tubewoodchop", 3, time=20, rest=30),
    it("sliderlateral", 3, time=20, rest=30), it("monsterwalk", 2, time=30, rest=20)),
  B("Hüftkraft", it("glutebridge", 2, reps=15, rest=20, kb=it("kbswing", 2, reps=15, rest=30)),
    it("sidelunge", 2, reps=6, side=True, rest=20, kb=it("kbcossack", 2, reps=5, side=True, rest=20)), it("balance", time=30, side=True, rest=0)),
)
W_["s-huefte"] = W("BodyHealth", "Hüfte/Pelvis & Rücken",
  "Weniger Hohlkreuz und Rückenspannung: Becken kontrollieren, Po und tiefe Rumpfmuskeln stärken, Hüfte beweglich machen.",
  B("Mobilisieren", it("catcow", reps=8, rest=10), it("pelvictilt", reps=10, rest=10), it("hip9090", time=45, rest=10)),
  B("Stabilität", it("birddog", 2, reps=6, side=True, rest=20), it("deadbug", 2, reps=8, side=True, rest=20),
    it("bootybridge", 3, reps=15, rest=20, kb=it("kbdeadlift", 3, reps=10, rest=30)), it("clamshell", 2, reps=12, side=True, rest=15),
    it("sideplank", time=30, side=True, rest=15), it("bandrdl", 2, reps=12, rest=20, kb=it("kbslrdl", 2, reps=6, side=True, rest=20))),
  B("Entspannen", it("hipflexor", time=40, side=True, rest=10), it("childpose", time=45, rest=0)),
)
W_["s-schulterhealth"] = W("BodyHealth", "Schulter & Nacken",
  "Gegen Impingement, Supraspinatus-Verspannung und Geiernacken: Rotatorenmanschette und Schulterblätter stärken, Brust öffnen.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("chintuck", reps=10, rest=10), it("wallangel", reps=10, rest=10)),
  B("Schulter stärken", it("scappull", 2, reps=8, rest=20), it("bander", 3, reps=12, side=True, rest=20), it("trxy", 2, reps=10, rest=20),
    it("trxfacepull", 3, reps=12, rest=20, kb=it("kbbottomsup", 2, reps=6, side=True, rest=30)), it("scappush", 2, reps=10, rest=20),
    it("awytw", 2, reps=6, rest=20, kb=it("kbhalo", 2, reps=6, rest=20))),
  B("Dehnen", it("deadhang", time=30, rest=10), it("pecstretch", time=30, side=True, rest=5), it("crossbody", time=30, side=True, rest=0)),
)
W_["s-knie"] = W("BodyHealth", "Knie & Schienbein",
  "Stabile Knie bei Landungen und weniger Shin Splints: Schienbein, Waden und seitliche Hüfte kräftigen.",
  B("Aufwärmen", it("hampelmann", time=45, rest=10), it("awtib", reps=12, rest=10), it("calfraise", reps=12, rest=15)),
  B("Kniestabilität", it("spanishsquat", 3, time=30, rest=30), it("stepdown", 2, reps=8, side=True, rest=20), it("monsterwalk", 2, reps=12, rest=15),
    it("wallsit", 2, time=40, rest=20, kb=it("kbgoblet", 2, reps=10, rest=30)), it("balance", time=30, side=True, rest=15)),
  B("Schienbein & Waden", it("tibraise", 3, reps=15, rest=15), it("soleusraise", 2, reps=12, rest=15, kb=it("kbcalf", 2, reps=10, side=True, rest=15)),
    it("calfstretch", time=30, side=True, rest=0)),
)
W_["s-arme"] = W("Looks", "Bizeps & Brust",
  "Sichtbar stärkere Arme und Brust: Muskelaufbau für Bizeps, Brust und Trizeps.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("pullapart", reps=15, rest=10), it("liegestuetz", reps=8, rest=20)),
  B("Muskelaufbau", it("chinup", 3, reps=5, rest=45), it("trxpress", 3, reps=10, rest=30, kb=it("kbfloorpress", 3, reps=10, rest=30)),
    it("trxbiceps", 3, reps=10, rest=30, kb=it("kbcurl", 2, reps=8, side=True, rest=30)), it("declinepush", 2, reps=8, rest=30),
    it("bandcurl", 2, reps=12, rest=20), it("trxtriceps", 2, reps=10, rest=20)),
  B("Abschluss", it("diamondpush", reps=8, rest=15), it("pecstretch", time=30, side=True, rest=0)),
)
W_["s-ruecken"] = W("Looks", "Rücken & Schultern",
  "Breiterer Rücken (V-Form) und gerade Haltung: Klimmzüge, Rudern und schonendes Seitheben.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("scappull", 2, reps=6, rest=15), it("bandfacepull", reps=12, rest=15)),
  B("Muskelaufbau", it("klimmzug", 3, reps=5, rest=40), it("trxrow", 3, reps=12, rest=30, kb=it("kbrow", 2, reps=10, side=True, rest=30)),
    it("bandlateral", 3, reps=12, rest=20), it("trxwiderow", 2, reps=12, rest=30), it("negklimmzug", reps=3, rest=30),
    it("superman", 2, reps=10, rest=15, kb=it("kbpullover", 2, reps=10, rest=20))),
  B("Abschluss", it("pullapart", reps=15, rest=10), it("deadhang", time=30, rest=0)),
)
W_["s-core"] = W("Looks", "Bauch & Core",
  "Flacher, sichtbarer Bauch und ein starker Rumpf für Sprung und Schlag.",
  B("Aufwärmen", it("catcow", reps=8, rest=10), it("deadbug", reps=6, side=True, rest=10), it("plank", time=30, rest=15)),
  B("Bauch", it("hanglegraise", 3, reps=8, rest=30), it("trxknee", 3, reps=10, rest=30), it("hollow", 3, time=25, rest=20),
    it("russiantwist", 2, time=30, rest=20, kb=it("kbrussian", 2, time=30, rest=20)), it("bicycle", 2, time=30, rest=20),
    it("reversecrunch", 2, reps=12, rest=20), it("trxpike", 2, reps=8, rest=25, kb=it("kbsuitcase", 2, time=30, side=True, rest=20))),
  B("Abschluss", it("sideplank", time=30, side=True, rest=10), it("childpose", time=40, rest=0)),
)
W_["s-beine"] = W("Looks", "Beine & Po",
  "Straffe, kräftige Beine und ein runder Po, nebenbei mehr Sprungkraft.",
  B("Aufwärmen", it("hampelmann", time=45, rest=10), it("worldsgreatest", reps=3, side=True, rest=10), it("monsterwalk", reps=12, rest=15)),
  B("Muskelaufbau", it("bandsquat", 3, reps=15, rest=30, kb=it("kbgoblet", 3, reps=12, rest=30)), it("hipthrustbw", 3, reps=12, rest=30),
    it("sliderlunge", 2, reps=10, side=True, rest=30, kb=it("kblunge", 2, reps=8, side=True, rest=30)), it("sidelunge", 2, reps=8, side=True, rest=20),
    it("stepup", 2, reps=10, side=True, rest=20, kb=it("kbstepup", 2, reps=8, side=True, rest=20))),
  B("Abschluss", it("slbridge", reps=10, side=True, rest=10), it("hipflexor", time=30, side=True, rest=0)),
)
W_["s-cardio"] = W("Kondition", "Fettverbrennung",
  "Kalorien verbrennen und Ausdauer für lange Ballwechsel: Intervalle mit kurzen Pausen.",
  B("Aufwärmen", it("hampelmann", time=60, rest=10), it("bootyabduct", reps=8, side=True, rest=10), it("worldsgreatest", reps=3, side=True, rest=15)),
  B("Zirkel (3 Runden)", it("sliderburpee", time=30, rest=15), it("sliderclimber", time=30, rest=15), it("sliderlateral", time=30, rest=15),
    it("squattoe", time=30, rest=15, kb=it("kbswing", time=30, rest=15)), it("shouldertap", time=30, rest=15),
    it("bearcrawl", time=30, rest=40, kb=it("kbgoblet", time=30, rest=40)), rounds=3),
  B("Abschluss", it("calfstretch", time=30, side=True, rest=5), it("hipflexor", time=30, side=True, rest=0)),
)

W_["s-baender"] = W("Looks", "Ganzkörper mit Bändern",
  "Brust, Rücken und Po mit Tube-Expander und Powerband: Muskelaufbau ganz leise, ideal für abends.",
  B("Aufwärmen", it("inchworm", reps=5, rest=10), it("pullapart", reps=15, rest=10), it("monsterwalk", reps=12, rest=15)),
  B("Muskelaufbau", it("tubepress", 3, reps=12, rest=30), it("tuberow", 3, reps=12, rest=30), it("pbdeadlift", 3, reps=12, rest=30),
    it("bootykick", 2, reps=12, side=True, rest=20), it("tubewoodchop", 2, reps=10, side=True, rest=20)),
  B("Abschluss", it("pecstretch", time=30, side=True, rest=5), it("hipflexor", time=30, side=True, rest=0)),
)

# =====================================================================
# SMALL KETTLEBELL: 20 Min, nur Kettlebell (+ Körpergewicht zum Aufwärmen)
# =====================================================================
W_["k-power"] = W("Explosivkraft", "Hüfte & Sprung (KB)",
  "Explosive Hüftstreckung wie beim Absprung: Swings und Cleans machen Sprung und Angriff kräftiger.",
  B("Aufwärmen", it("hampelmann", time=60, rest=10), it("worldsgreatest", reps=3, side=True, rest=10), it("kbdeadlift", reps=10, rest=20)),
  B("Explosiv", it("kbswing", 3, reps=12, rest=40), it("kbclean", 3, reps=5, side=True, rest=40), it("kbgoblet", 3, reps=8, rest=40),
    it("kbslrdl", 2, reps=6, side=True, rest=30)),
  B("Abschluss", it("kbsuitcase", 2, time=30, side=True, rest=20), it("calfstretch", time=30, side=True, rest=0)),
)
W_["k-schulter"] = W("BodyHealth", "Schulter & Haltung (KB)",
  "Stabile, gesunde Schultern gegen Impingement und Geiernacken: Rotatorenmanschette und Schulterblatt stärken, ohne Drücken über Kopf.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("chintuck", reps=10, rest=10), it("kbhalo", 2, reps=6, rest=20)),
  B("Schulterstabilität", it("kbtgu", 3, reps=2, side=True, rest=40), it("scappush", 3, reps=10, rest=30),
    it("kbsuitcase", 2, time=30, side=True, rest=20), it("kbrow", 2, reps=10, side=True, rest=30), it("kbpullover", 2, reps=10, rest=20)),
  B("Dehnen", it("pecstretch", time=30, side=True, rest=5), it("crossbody", time=30, side=True, rest=0)),
)
W_["k-huefte"] = W("BodyHealth", "Hüfte/Pelvis & Rücken (KB)",
  "Starker unterer Rücken, bewegliche Hüfte, weniger Hohlkreuz: Kreuzheben, Cossack Squats und einseitiges Tragen.",
  B("Mobilisieren", it("catcow", reps=8, rest=10), it("hip9090", time=45, rest=10), it("birddog", reps=5, side=True, rest=10)),
  B("Kraft & Stabilität", it("kbdeadlift", 3, reps=10, rest=30), it("kbswing", 2, reps=12, rest=30), it("kbcossack", 2, reps=5, side=True, rest=30), it("kbslrdl", 2, reps=6, side=True, rest=30),
    it("kbsuitcase", 2, time=30, side=True, rest=20), it("copenhagen", 2, time=20, side=True, rest=20)),
  B("Entspannen", it("hipflexor", time=30, side=True, rest=10), it("childpose", time=40, rest=0)),
)
W_["k-oberkoerper"] = W("Looks", "Oberkörper (KB)",
  "Brust, Rücken und Arme mit der Kettlebell aufbauen, schulterschonend vom Boden aus gedrückt.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("liegestuetz", reps=8, rest=15), it("kbhalo", reps=6, rest=15)),
  B("Muskelaufbau", it("kbfloorpress", 3, reps=10, rest=30), it("kbrow", 3, reps=10, side=True, rest=30), it("kbcurl", 3, reps=8, side=True, rest=20),
    it("kbpullover", 2, reps=10, rest=20), it("diamondpush", 2, reps=8, rest=20)),
  B("Abschluss", it("pecstretch", time=30, side=True, rest=0)),
)
W_["k-beine"] = W("Looks", "Beine & Po (KB)",
  "Kräftige Beine und Po mit Kettlebell, dazu mehr Kraft für den Absprung.",
  B("Aufwärmen", it("hampelmann", time=45, rest=10), it("worldsgreatest", reps=3, side=True, rest=10), it("kniebeuge", reps=12, rest=15)),
  B("Muskelaufbau", it("kbgoblet", 3, reps=12, rest=30), it("kblunge", 3, reps=8, side=True, rest=30), it("kbswing", 3, reps=15, rest=30),
    it("kbstepup", 2, reps=8, side=True, rest=20), it("kbcalf", 2, reps=10, side=True, rest=15)),
  B("Abschluss", it("hipflexor", time=30, side=True, rest=0)),
)
W_["k-zirkel"] = W("Kondition", "Kettlebell-Zirkel",
  "Fettverbrennung und Ausdauer: schneller Ganzkörper-Zirkel mit der Kettlebell.",
  B("Aufwärmen", it("hampelmann", time=60, rest=10), it("worldsgreatest", reps=3, side=True, rest=10), it("kbdeadlift", reps=10, rest=20)),
  B("Zirkel (3 Runden)", it("kbswing", time=30, rest=15), it("kbgoblet", time=30, rest=15), it("kbrussian", time=30, rest=15),
    it("kblunge", time=30, rest=15), it("sliderclimber", time=30, rest=15), it("kbdeadlift", time=30, rest=40), rounds=3),
  B("Abschluss", it("calfstretch", time=30, side=True, rest=5), it("hipflexor", time=30, side=True, rest=0)),
)

# =====================================================================
# MINI: 5 Min, überall
# =====================================================================
W_["x-haltung"] = W("BodyHealth", "Haltung kurz",
  "Fünf Minuten gegen Geiernacken und verspannte Schultern, z. B. nach dem Lernen.",
  B("Mini", it("chintuck", reps=10, rest=5), it("wallangel", reps=10, rest=5), it("pullapart", reps=15, rest=5, kb=it("kbhalo", reps=6, rest=5)),
    it("bander", reps=10, side=True, rest=5), it("pecstretch", time=30, side=True, rest=0)),
)
W_["x-ruecken"] = W("BodyHealth", "Rücken & Hüfte kurz",
  "Fünf Minuten für einen entspannten unteren Rücken und ein kontrolliertes Becken.",
  B("Mini", it("catcow", reps=8, rest=5), it("deadbug", reps=6, side=True, rest=5), it("birddog", reps=5, side=True, rest=5), it("glutebridge", reps=15, rest=5, kb=it("kbdeadlift", reps=10, rest=5)),
    it("hipflexor", time=30, side=True, rest=0)),
)
W_["x-core"] = W("Looks", "Core kurz",
  "Fünf Minuten Bauch, wenn sonst keine Zeit ist.",
  B("Mini", it("plank", time=30, rest=10), it("deadbug", reps=6, side=True, rest=10), it("hollow", time=20, rest=10),
    it("russiantwist", time=30, rest=10, kb=it("kbrussian", time=30, rest=10)), it("sideplank", time=20, side=True, rest=0)),
)
W_["x-fuss"] = W("BodyHealth", "Fußgewölbe & Großzehe",
  "Barfuß: Kraft für Fußgewölbe und Großzehe. Stabilere Landungen, entlastet Schienbein und Knie.",
  B("Kraft", it("shortfoot", reps=6, side=True, rest=5, dur=75), it("toeyoga", reps=10, rest=5), it("bigtoepress", reps=5, side=True, rest=5, dur=60),
    it("toespread", reps=8, rest=5, dur=35), it("towelcurl", time=25, side=True, rest=5)),
  B("Belastung", it("archcalf", reps=10, rest=10, dur=60, kb=it("kbcalf", reps=8, side=True, rest=10)), it("shortfootbalance", time=30, side=True, rest=5), it("toestretch", time=40, rest=0)),
)
W_["x-knie"] = W("BodyHealth", "Knie & Schienbein kurz",
  "Fünf Minuten Vorbeugung gegen Shin Splints und für stabile Knie.",
  B("Mini", it("tibraise", reps=15, rest=5), it("calfraise", reps=10, side=True, rest=5, kb=it("kbcalf", reps=10, side=True, rest=5)),
    it("monsterwalk", reps=12, rest=5), it("balance", time=25, side=True, rest=0)),
)

W_["x-po"] = W("Looks", "Po & Hüfte mit Bändern",
  "Fünf Minuten mit Stoffband, Mini-Band und Manschetten: runder Po und stabile Knie, komplett leise.",
  B("Mini", it("bootyabduct", reps=10, side=True, rest=5), it("bootykick", reps=10, side=True, rest=5), it("bootybridge", reps=15, rest=5),
    it("awsideleg", reps=10, side=True, rest=0)),
)

W_["x-slider"] = W("Looks", "Core mit Gleitscheiben",
  "Fünf Minuten Bauch und Rumpf mit Gleitscheiben, Manschetten und Tube-Expander, ganz leise.",
  B("Mini", it("sliderreach", reps=6, side=True, rest=5), it("sliderbodysaw", reps=8, rest=5), it("awflutter", time=25, rest=5),
    it("tubepallof", reps=8, side=True, rest=0)),
)
W_["x-beine"] = W("Looks", "Beine & Po leise",
  "Fünf Minuten Beine und Po mit Powerband, Gleitscheibe und Manschetten, ohne Trampeln.",
  B("Mini", it("pbsquat", reps=12, rest=5), it("slidercurtsy", reps=6, side=True, rest=5), it("pbgoodmorning", reps=12, rest=5),
    it("awfirehydrant", reps=8, side=True, rest=0)),
)

# =====================================================================
# MEDIUM ZUHAUSE: ca. 45 Min
# =====================================================================
W_["mh-explosiv"] = W("Explosivkraft", "Sprungkraft & Schlag",
  "Die lange Variante für Volleyball-Power: Kraft für Absprung und Schlagarm, ohne Sprünge. Gesprungen wird im Gym.",
  B("Aufwärmen", it("hampelmann", time=60, rest=10), it("worldsgreatest", reps=4, side=True, rest=10), it("scappull", 2, reps=6, rest=15),
    it("calfraise", reps=10, side=True, rest=10)),
  B("Sprungkraft", it("stepup", 3, reps=8, side=True, rest=40), it("hipthrustbw", 3, reps=10, rest=30), it("kneedrive", 2, reps=5, side=True, rest=30),
    it("squattoe", 2, reps=6, rest=30, kb=it("kbswing", 4, reps=15, rest=45))),
  B("Schlagkraft", it("explpush", 3, reps=8, rest=40), it("klimmzugexp", 4, reps=3, rest=60), it("bandthrow", 3, reps=10, side=True, rest=30),
    it("trxpowerrow", 3, reps=8, rest=40, kb=it("kbclean", 3, reps=5, side=True, rest=45))),
  B("Kraft & Prävention", it("trxpistol", 3, reps=6, side=True, rest=40), it("nordic", 3, reps=4, rest=60), it("bander", 2, reps=12, side=True, rest=20),
    it("tibraise", 2, reps=20, rest=15), it("calfstretch", time=30, side=True, rest=0)),
)
W_["mh-oberkoerper"] = W("Looks", "Oberkörper komplett",
  "Muskelaufbau für Brust, Rücken, Arme und Schultern mit dem Equipment zuhause.",
  B("Aufwärmen", it("armkreisen", time=45, rest=10), it("pullapart", 2, reps=15, rest=15), it("scappull", 2, reps=6, rest=15)),
  B("Drücken & Ziehen", it("klimmzug", 4, reps=6, rest=75), it("trxpress", 4, reps=10, rest=45, kb=it("kbfloorpress", 4, reps=10, rest=45)),
    it("trxrow", 4, reps=12, rest=45, kb=it("kbrow", 4, reps=10, side=True, rest=40)), it("declinepush", 3, reps=10, rest=45)),
  B("Arme & Schultern", it("chinup", 3, reps=5, rest=60), it("trxbiceps", 3, reps=10, rest=30, kb=it("kbcurl", 3, reps=8, side=True, rest=30)),
    it("trxtriceps", 3, reps=12, rest=30), it("bandlateral", 3, reps=15, rest=20), it("trxfacepull", 3, reps=12, rest=20)),
  B("Bauch", it("hanglegraise", 3, reps=10, rest=30), it("pecstretch", time=30, side=True, rest=0)),
)
W_["mh-health"] = W("BodyHealth", "Schulter, Hüfte & Knie",
  "Der große Gesundheits-Check: Schulter gegen Impingement, Rücken gegen Hohlkreuz, Knie und Schienbein für Landungen.",
  B("Mobilisieren", it("catcow", reps=8, rest=10), it("hip9090", time=45, rest=10), it("openbook", reps=5, side=True, rest=10), it("wallangel", reps=10, rest=10)),
  B("Schulter", it("scappull", 3, reps=8, rest=20), it("bander", 3, reps=12, side=True, rest=20), it("trxy", 3, reps=10, rest=20),
    it("scappush", 2, reps=12, rest=20, kb=it("kbtgu", 3, reps=2, side=True, rest=40)), it("trxfacepull", 3, reps=12, rest=20, kb=it("kbbottomsup", 3, reps=6, side=True, rest=30))),
  B("Hüfte & Rücken", it("birddog", 2, reps=8, side=True, rest=20), it("bootybridge", 3, reps=15, rest=20, kb=it("kbswing", 3, reps=15, rest=40)),
    it("copenhagen", 2, time=20, side=True, rest=20), it("clamshell", 2, reps=15, side=True, rest=15), it("sideplank", 2, time=30, side=True, rest=15)),
  B("Knie & Schienbein", it("spanishsquat", 3, time=30, rest=30), it("stepdown", 3, reps=8, side=True, rest=20), it("tibraise", 3, reps=15, rest=15),
    it("soleusraise", 2, reps=15, rest=15, kb=it("kbsuitcase", 2, time=40, side=True, rest=20)), it("calfstretch", time=30, side=True, rest=0)),
)
W_["mh-beine"] = W("Looks", "Beine, Po & Core",
  "Kräftige Beine, runder Po und ein fester Bauch, mit Extra-Kraft für den Absprung.",
  B("Aufwärmen", it("hampelmann", time=60, rest=10), it("worldsgreatest", reps=4, side=True, rest=10), it("bootyabduct", 2, reps=10, side=True, rest=15)),
  B("Beine & Po", it("bandsquat", 4, reps=15, rest=45, kb=it("kbgoblet", 4, reps=12, rest=45)), it("hipthrustbw", 4, reps=12, rest=45),
    it("sliderlunge", 3, reps=10, side=True, rest=40, kb=it("kblunge", 3, reps=8, side=True, rest=40)),
    it("stepup", 3, reps=10, side=True, rest=30, kb=it("kbstepup", 3, reps=8, side=True, rest=30)), it("sliderhamcurl", 3, reps=8, rest=45),
    it("sidelunge", 2, reps=8, side=True, rest=30, kb=it("kbcossack", 2, reps=6, side=True, rest=30))),
  B("Core", it("trxknee", 3, reps=10, rest=30), it("hollow", 3, time=25, rest=20), it("russiantwist", 2, time=30, rest=20, kb=it("kbrussian", 2, time=30, rest=20)),
    it("hipflexor", time=30, side=True, rest=0)),
)

W_["mh-baender"] = W("Looks", "Ganzkörper mit Bändern & Slidern",
  "Die lange leise Einheit: Beine, Rücken, Arme und Bauch mit Powerband, Tube-Expander und Gleitscheiben.",
  B("Aufwärmen", it("inchworm", reps=5, rest=10), it("pullapart", 2, reps=15, rest=10), it("awfirehydrant", reps=10, side=True, rest=15)),
  B("Kraft", it("pbsquat", 4, reps=12, rest=60), it("pbpullup", 4, reps=6, rest=75), it("slidercurtsy", 4, reps=8, side=True, rest=45)),
  B("Arme", it("pbpushdown", 4, reps=12, rest=45), it("tubecurl", 4, reps=12, rest=45)),
  B("Bauch", it("sliderbodysaw", 4, reps=8, rest=45), it("tubepallof", 3, reps=10, side=True, rest=30)),
  B("Abschluss", it("pecstretch", time=30, side=True, rest=5), it("hipflexor", time=30, side=True, rest=0)),
)

# =====================================================================
# MEDIUM GYM: trainiert, was zuhause nicht geht (schwere Lasten, Geräte, Box, Medizinball, Sprint)
# =====================================================================
W_["m-sprung"] = W("Explosivkraft", "Sprung (Gym)",
  "Was zuhause fehlt: schwere Kniebeugen und echte Plyometrie mit Niedersprüngen, Hürdensprüngen und Box Jumps für maximale Sprunghöhe.",
  B("Aufwärmen", it("cardio", time=300, rest=30), it("worldsgreatest", reps=4, side=True, rest=10), it("pogo", 2, time=20, rest=20)),
  B("Plyometrie", it("depthjump", 4, reps=4, rest=90), it("hurdlehop", 4, reps=5, rest=75), it("boxjump", 3, reps=4, rest=75)),
  B("Schwere Kraft", it("backsquat", 4, reps=5, rest=120), it("hipthrust", 3, reps=8, rest=90), it("seatedcalf", 3, reps=12, rest=45),
    it("tibweighted", 2, reps=15, rest=30)),
)
W_["m-schulter"] = W("Explosivkraft", "Schulter & Rumpf (Gym)",
  "Schlagkraft mit Medizinball, Landmine und Kabel, Geräte, die zuhause fehlen, plus Schulterschutz.",
  B("Aufwärmen", it("rudern", time=300, rest=30), it("pullapart", 2, reps=15, rest=20), it("cableer", reps=12, side=True, rest=20)),
  B("Explosiv", it("medslam", 4, reps=8, rest=45), it("medrotate", 3, reps=6, side=True, rest=45), it("medwall", 3, reps=8, rest=45),
    it("landminepp", 3, reps=5, side=True, rest=60)),
  B("Kraft & Schutz", it("weightedpull", 4, reps=4, rest=90), it("woodchop", 3, reps=8, side=True, rest=30), it("facepull", 3, reps=15, rest=30),
    it("cableer", 2, reps=12, side=True, rest=0)),
)
W_["m-maxkraft"] = W("Maximalkraft", "Beine & Hüfte (Gym)",
  "Schwere Grundkraft für Sprung und Haltung, die nur mit Langhantel und Maschinen geht.",
  B("Aufwärmen", it("cardio", time=300, rest=30), it("worldsgreatest", reps=4, side=True, rest=10), it("glutebridge", reps=15, rest=20)),
  B("Schwere Kraft", it("trapdl", 4, reps=5, rest=150), it("legpress", 3, reps=8, rest=90), it("stepupbox", 3, reps=8, side=True, rest=60)),
  B("Rückseite & Rumpf", it("nordic", 3, reps=4, rest=60), it("backext", 3, reps=10, rest=45), it("seatedcalf", 3, reps=12, rest=45),
    it("pallof", 2, reps=10, side=True, rest=0)),
)
W_["m-brust"] = W("Looks", "Brust & Arme (Gym)",
  "Schwerer Muskelaufbau für Brust, Bizeps und Trizeps, mit Lasten, die zuhause nicht gehen.",
  B("Aufwärmen", it("rudern", time=300, rest=30), it("pullapart", 2, reps=15, rest=20)),
  B("Brust", it("benchpress", 4, reps=6, rest=120), it("inclinedb", 3, reps=10, rest=75), it("cablefly", 3, reps=12, rest=45)),
  B("Arme", it("ezcurl", 3, reps=10, rest=60), it("hammercurl", 3, reps=10, rest=45), it("tricepspush", 3, reps=12, rest=45),
    it("facepull", 2, reps=15, rest=0)),
)
W_["m-ruecken"] = W("Looks", "Rücken & Schultern (Gym)",
  "Breiter Rücken und runde Schultern mit Maschinen und Gewichten, schulterschonend ausgewählt.",
  B("Aufwärmen", it("rudern", time=300, rest=30), it("facepull", reps=15, rest=20), it("cableer", reps=12, side=True, rest=20)),
  B("Rücken", it("latpull", 4, reps=8, rest=75), it("chestrow", 4, reps=10, rest=60), it("row", 3, reps=10, rest=60)),
  B("Schultern", it("lateralraise", 4, reps=12, rest=40), it("reversefly", 3, reps=15, rest=40), it("landmine", 3, reps=8, side=True, rest=45),
    it("farmer", 3, time=40, rest=0)),
)
W_["m-sprint"] = W("Kondition", "Sprint & Antritt (Gym)",
  "Sprints, Schlitten und Intervalle: Schnelligkeit und Fettverbrennung mit Geräten, die zuhause fehlen.",
  B("Aufwärmen", it("cardio", time=300, rest=30), it("askip", 2, time=20, rest=20), it("worldsgreatest", reps=3, side=True, rest=10)),
  B("Schnelligkeit", it("sprint", 6, time=15, rest=60), it("bounding", 3, time=15, rest=60), it("sledpush", 4, time=15, rest=75)),
  B("Intervalle", it("airbike", 6, time=20, rest=40), it("rowsprint", 3, time=60, rest=60)),
  B("Bauch", it("abwheel", 3, reps=8, rest=40), it("cablecrunch", 3, reps=12, rest=0)),
)

# =====================================================================
# LARGE: ca. 2 Std, Gym
# =====================================================================
W_["l-athletik"] = W("Komplett", "Athletik",
  "Die große Volleyball-Einheit: Sprung, Sprint, schwere Kraft, Schulterschutz und lockere Ausdauer.",
  B("Aufwärmen", it("cardio", time=480, rest=30), it("worldsgreatest", reps=5, side=True, rest=10), it("pullapart", 2, reps=15, rest=20), it("pogo", 2, time=20, rest=20)),
  B("Sprung & Schnelligkeit", it("boxjump", 4, reps=4, rest=75), it("depthjump", 3, reps=4, rest=90), it("lateralbound", 3, reps=5, side=True, rest=60),
    it("sprint", 6, time=15, rest=60)),
  B("Kraft Beine", it("backsquat", 4, reps=5, rest=120), it("hipthrust", 3, reps=8, rest=90), it("nordic", 3, reps=4, rest=60), it("seatedcalf", 3, reps=12, rest=45)),
  B("Kraft Oberkörper", it("weightedpull", 4, reps=5, rest=90), it("landminepp", 3, reps=5, side=True, rest=60), it("chestrow", 3, reps=10, rest=60),
    it("medrotate", 3, reps=6, side=True, rest=45)),
  B("Prävention", it("cableer", 2, reps=12, side=True, rest=30), it("facepull", 2, reps=15, rest=30), it("pallof", 2, reps=10, side=True, rest=30),
    it("tibweighted", 2, reps=15, rest=30)),
  B("Ausdauer & Dehnen", it("zone2", time=1200, rest=30), it("hipflexor", time=40, side=True, rest=10), it("pecstretch", time=40, side=True, rest=0)),
)
W_["l-looks"] = W("Komplett", "Kraft & Looks",
  "Die große Aufbau-Einheit: Brust, Rücken, Beine, Arme und Bauch, danach lockeres Ausdauertraining zum Abnehmen.",
  B("Aufwärmen", it("rudern", time=480, rest=30), it("worldsgreatest", reps=4, side=True, rest=10), it("pullapart", 2, reps=15, rest=20)),
  B("Oberkörper", it("benchpress", 4, reps=6, rest=120), it("latpull", 4, reps=8, rest=75), it("inclinedb", 3, reps=10, rest=75), it("chestrow", 3, reps=10, rest=60),
    it("lateralraise", 3, reps=12, rest=40)),
  B("Beine & Po", it("trapdl", 4, reps=5, rest=150), it("hipthrust", 3, reps=10, rest=90), it("legpress", 3, reps=10, rest=90)),
  B("Arme & Bauch", it("ezcurl", 3, reps=10, rest=45), it("tricepspush", 3, reps=12, rest=45), it("cablecrunch", 3, reps=12, rest=40), it("abwheel", 3, reps=8, rest=40)),
  B("Ausdauer & Dehnen", it("zone2", time=1200, rest=30), it("hipflexor", time=40, side=True, rest=10), it("pecstretch", time=40, side=True, rest=0)),
)

SIZES = {
    "XS": {"label": "Mini", "duration": "5 Min", "where": "Überall", "workouts": [k for k in W_ if k.startswith("x-")]},
    "S": {"label": "Small", "duration": "20 Min", "where": "Zuhause", "workouts": [k for k in W_ if k.startswith("s-")],
          "kb": [k for k in W_ if k.startswith("k-")]},
    "M": {"label": "Medium", "duration": "45–60 Min", "where": "Gym oder Zuhause",
          "workouts": [k for k in W_ if k.startswith("m-")], "home": [k for k in W_ if k.startswith("mh-")]},
    "L": {"label": "Large", "duration": "2 Std", "where": "Gym", "workouts": [k for k in W_ if k.startswith("l-")]},
}
LEGACY = {"S1": "Beine & Sprungkraft", "S2": "Oberkörper & Haltung", "S3": "Kondition & Schnelligkeit", "X1": "Haltung & Mobilität",
          "X2": "Ganzkörper kurz", "M1": "Beine & Sprung", "M2": "Oberkörper & Schulter", "MH1": "Zug & Beine", "MH2": "Oberkörper & Schulter",
          "L1": "Komplette Einheit"}


# ---------- Kettlebell-Zusätze begrenzen, damit Small bei ca. 20 Min bleibt ----------
# Sprung-, Lauf- und Trampelübungen sind laut (Nachbarn unten): zuhause gar keine (Dez. 2026).
LOUD = {"hampelmann", "amarch", "quickfeet", "skaterstep", "stepburpee", "mountainclimber", "heelwalk", "kneedrive", "bearcrawl",
        "pogo", "singlepogo", "squatjump", "tuckjump", "splitjump", "blockjump", "approachjump", "dropstick", "lateralhop",
        "skater", "lateralbound", "broadjump", "boxjump", "trxjump", "plyopush", "highknees", "askip", "quickfeet", "wallsprint",
        "shuffle", "burpees", "plankjack", "sprint", "jumpsquatdb", "depthjump", "medslam", "hurdlehop", "bounding"}
MAX_LOUD_HOME = 0
# Sprünge gehören ins Gym: zuhause gar keine (Hampelmann zählt als Aufwärmen, nicht als Sprung)
JUMPS = {"pogo", "singlepogo", "squatjump", "tuckjump", "splitjump", "blockjump", "approachjump", "dropstick", "lateralhop", "skater",
         "lateralbound", "broadjump", "boxjump", "trxjump", "depthjump", "hurdlehop", "bounding", "jumpsquatdb", "burpees", "plankjack"}

KB_LIMIT = {"x": (1, 1), "s": (1, 2), "mh": (2, 3)}  # (max. Zusatz-Übungen, max. Sätze)
for k, w in W_.items():
    lim = KB_LIMIT.get(k.split("-")[0])
    if not lim: continue
    n = 0
    for b in w["blocks"]:
        keep = []
        for x in b["items"]:
            if x.get("kbOnly"):
                if n >= lim[0]: continue
                n += 1; x["sets"] = min(x["sets"], lim[1])
            keep.append(x)
        b["items"] = keep


# ---------- Zeitmodell (identisch in index.html und widget.js) ----------
def work_dur(x):
    if x.get("dur"): return x["dur"]
    if x.get("time"): return x["time"]
    n = x["reps"] * (2 if x.get("side") else 1)
    return max(TIMING["min"], math.ceil((n * TIMING["perRep"] + TIMING["setup"]) / 5) * 5)


def resolve(w, kb):
    # kbAlt: mit Kettlebell wird die Übung durch ihre Kettlebell-Variante ersetzt
    return [{**b, "items": [({**x["kbAlt"], "rest": x["kbAlt"].get("rest", x.get("rest"))} if kb and x.get("kbAlt") else x) for x in b["items"] if kb or not x.get("kbOnly")]} for b in w["blocks"]]


def total_seconds(w, kb):
    t, steps = TIMING["prep"], []
    for b in resolve(w, kb):
        for _ in range(b.get("rounds", 1)):
            for x in b["items"]:
                for _s in range(x["sets"]):
                    if x.get("time") and x.get("side"): steps += [x["time"], TIMING["switch"], x["time"]]
                    else: steps.append(work_dur(x))
                    if x.get("rest"): steps.append(x["rest"])
    # letzte Pause fällt weg
    last = resolve(w, kb)[-1]["items"][-1]
    if last.get("rest"): steps.pop()
    return t + sum(steps)


errors = []
def w_where_home(k): return k.split('-')[0] in ('s', 'k', 'mh', 'x')
# Körperbereiche pro Workout (für die Fortschritt-Seite; Zeit wird gleichmäßig aufgeteilt)
AREAS = ["Beine & Po", "Hüfte & unterer Rücken", "Knie & Schienbein", "Core", "Oberer Rücken", "Schultern", "Brust & Arme", "Ausdauer"]
_A = dict(B="Beine & Po", H="Hüfte & unterer Rücken", K="Knie & Schienbein", C="Core", R="Oberer Rücken", S="Schultern", A="Brust & Arme", X="Ausdauer")
WORKOUT_AREAS = {
    "s-sprung": "BK", "s-schulter": "SRC", "s-speed": "BK", "s-huefte": "HC", "s-schulterhealth": "SR", "s-knie": "KB",
    "s-arme": "A", "s-ruecken": "RS", "s-core": "C", "s-beine": "B", "s-cardio": "XB", "s-baender": "ARB",
    "k-power": "BH", "k-schulter": "SR", "k-huefte": "HB", "k-oberkoerper": "AR", "k-beine": "B", "k-zirkel": "XB",
    "x-haltung": "RS", "x-ruecken": "HC", "x-core": "C", "x-knie": "K", "x-fuss": "K", "x-po": "BK", "x-slider": "C", "x-beine": "B",
    "mh-explosiv": "BSK", "mh-oberkoerper": "ARS", "mh-health": "SHK", "mh-beine": "BC", "mh-baender": "BRAC",
    "m-sprung": "BK", "m-schulter": "SRC", "m-maxkraft": "BH", "m-brust": "A", "m-ruecken": "RS", "m-sprint": "XBC",
    "l-athletik": "BSCX", "l-looks": "ARBC",
}
for k, w in W_.items():
    if k not in WORKOUT_AREAS: errors.append(f"{k}: keine Körperbereiche")
    else: w["areas"] = [_A[c] for c in WORKOUT_AREAS[k]]


# ---------- Weniger Übungen, dafür ausführlicher (Dez. 2026) ----------
# Pro Workout fallen die weniger wichtigen Übungen weg; die übrigen Hauptübungen bekommen dafür mehr Sätze
# (bzw. der Zirkel eine Runde mehr), bis die alte Dauer wieder erreicht ist.
# Hampelmann (Sprung) fliegt zuhause raus und wird durch den A-Marsch ersetzt (Schienbeine schonen).
SLIM = {
    "s-sprung": ["kneedrive", "stepdown"], "s-schulter": ["scappull", "russiantwist"], "s-speed": ["monsterwalk", "balance"],
    "s-huefte": ["clamshell", "sideplank"], "s-schulterhealth": ["scappush", "crossbody"], "s-knie": ["balance"],
    "s-arme": ["declinepush", "bandcurl"], "s-ruecken": ["trxwiderow", "superman"], "s-core": ["bicycle", "trxpike"],
    "s-beine": ["sidelunge"], "s-cardio": ["shouldertap"],
    "k-schulter": ["kbpullover"], "k-huefte": ["kbslrdl"], "k-oberkoerper": ["diamondpush"], "k-zirkel": ["sliderclimber"],
    "mh-explosiv": ["kneedrive", "bandthrow", "bander"], "mh-oberkoerper": ["declinepush", "bandlateral"],
    "mh-health": ["wallangel", "scappush", "clamshell", "soleusraise"], "mh-beine": ["stepup", "sidelunge", "russiantwist"],
    "m-schulter": ["medwall"], "m-ruecken": ["landmine"],
    "l-athletik": ["pogo", "lateralbound", "medrotate", "tibweighted"], "l-looks": ["inclinedb", "cablecrunch"],
}
EASY_BLOCKS = {"Aufwärmen", "Mobilisieren", "Abschluss", "Dehnen", "Entspannen", "Mini", "Ausdauer & Dehnen"}
REMAP = {}
for k, w in W_.items():
    if k.startswith("x-"): continue
    drop = set(SLIM.get(k, []))
    before = total_seconds(w, False)
    old_keys, new_blocks, changed = {}, [], bool(drop)
    for bi, b in enumerate(w["blocks"]):
        items, skip_kb = [], False
        for ii, x in enumerate(b["items"]):
            key = f"{bi}.{ii}"
            if x.get("kbOnly") and skip_kb: old_keys[key] = None; continue
            skip_kb = False
            if x["ex"] == "hampelmann" and w_where_home(k):
                # Dez. 2026: statt A-Marsch (Laufen am Stand) leise Inchworms – Nachbarn unten.
                # In s-speed/s-cardio stand früher ein eigener A-Marsch daneben, dort fällt der Hampelmann weg (Positionen bleiben gleich).
                changed = True
                if k in ("s-speed", "s-cardio"): old_keys[key] = None; continue
                x = {**x, "ex": "inchworm"}
            if x["ex"] in drop and not x.get("kbOnly"): old_keys[key] = None; skip_kb = True; continue
            old_keys[key] = (len(new_blocks), len(items)); items.append(dict(x))
        if items: new_blocks.append({**b, "items": items})
    if not changed: continue
    w["blocks"] = new_blocks
    # Zeit auffüllen: Sätze der Hauptübungen reihum erhöhen, Zirkel bekommen eine Runde mehr
    for _pass in range(3):
        for b in w["blocks"]:
            if b["name"] in EASY_BLOCKS: continue
            if b.get("rounds", 1) > 1:
                b["rounds"] += 1
                if total_seconds(w, False) > before + 90: b["rounds"] -= 1
                continue
            for x in b["items"]:
                if x["sets"] < 2 or x["sets"] >= 4 or x.get("kbOnly"): continue
                x["sets"] += 1
                if total_seconds(w, False) > before + 45: x["sets"] -= 1
    REMAP[k] = {o: (f"{n[0]}.{n[1]}" if n else None) for o, n in old_keys.items() if n != tuple(map(int, o.split(".")))}


# ---------- Plan v5 (Dez. 2026): wenige Hauptübungen, dafür ausführlicher ----------
# Hauptteil (ohne Aufwärmen): Small max. 3, Medium max. 5, Large 6–7. Cooldown bis zu 3 Dehn-Übungen.
# Kettlebell-Zusätze werden zur Kettlebell-Variante (kbAlt) der Übung davor – ab dem KB-Datum wird getauscht statt ergänzt.
WARM_BLOCKS = {"Aufwärmen", "Mobilisieren"}
STRETCH = {"calfstretch", "hipflexor", "pecstretch", "childpose", "crossbody", "hip9090", "openbook", "toestretch", "deadhang", "catcow"}
KEEP = {
    "s-sprung": (["squattoe", "trxpistol", "tibraise"], ["calfstretch", "hipflexor"]),
    "s-schulter": (["explpush", "trxpowerrow", "klimmzugexp"], ["pecstretch", "crossbody"]),
    "s-speed": (["sliderclimber", "awkneedrive", "sliderlateral"], ["hipflexor", "calfstretch"]),
    "s-huefte": (["bootybridge", "birddog", "deadbug"], ["hipflexor", "childpose"]),
    "s-schulterhealth": (["bander", "trxfacepull", "awytw"], ["deadhang", "pecstretch"]),
    "s-knie": (["spanishsquat", "stepdown", "tibraise"], ["calfstretch", "hipflexor"]),
    "s-arme": (["chinup", "trxpress", "trxbiceps"], ["pecstretch", "crossbody"]),
    "s-ruecken": (["klimmzug", "trxrow", "bandlateral"], ["deadhang", "childpose"]),
    "s-core": (["hanglegraise", "hollow", "russiantwist"], ["childpose", "hipflexor"]),
    "s-beine": (["bandsquat", "hipthrustbw", "sliderlunge"], ["hipflexor", "calfstretch"]),
    "s-baender": (["tubepress", "tuberow", "pbdeadlift"], ["pecstretch", "hipflexor"]),
    "s-cardio": (["sliderburpee", "sliderclimber", "sliderlateral"], ["calfstretch", "hipflexor"]),
    "k-power": (["kbswing", "kbclean", "kbgoblet"], ["calfstretch", "hipflexor"]),
    "k-schulter": (["kbtgu", "kbrow", "scappush"], ["pecstretch", "crossbody"]),
    "k-huefte": (["kbdeadlift", "kbcossack", "copenhagen"], ["hipflexor", "childpose"]),
    "k-oberkoerper": (["kbfloorpress", "kbrow", "kbcurl"], ["pecstretch", "crossbody"]),
    "k-beine": (["kbgoblet", "kblunge", "kbswing"], ["hipflexor", "calfstretch"]),
    "k-zirkel": (["kbswing", "kbgoblet", "kbrussian"], ["calfstretch", "hipflexor"]),
    "mh-explosiv": (["squattoe", "explpush", "trxpowerrow", "trxpistol", "nordic"], ["calfstretch", "hipflexor"]),
    "mh-oberkoerper": (["klimmzug", "trxpress", "trxrow", "trxtriceps", "trxfacepull"], ["pecstretch", "deadhang"]),
    "mh-health": (["bander", "trxfacepull", "bootybridge", "copenhagen", "spanishsquat"], ["calfstretch", "hip9090", "pecstretch"]),
    "mh-beine": (["bandsquat", "hipthrustbw", "sliderlunge", "sliderhamcurl", "hollow"], ["hipflexor", "calfstretch"]),
    "mh-baender": (["pbsquat", "pbpullup", "pbpushdown", "tubecurl", "sliderbodysaw"], ["pecstretch", "hipflexor"]),
    "m-sprung": (["depthjump", "boxjump", "backsquat", "hipthrust", "seatedcalf"], ["calfstretch", "hipflexor"]),
    "m-schulter": (["medslam", "landminepp", "weightedpull", "facepull", "cableer"], ["pecstretch", "crossbody"]),
    "m-maxkraft": (["trapdl", "legpress", "nordic", "backext", "pallof"], ["hipflexor", "calfstretch"]),
    "m-brust": (["benchpress", "inclinedb", "ezcurl", "tricepspush", "facepull"], ["pecstretch", "crossbody"]),
    "m-ruecken": (["latpull", "chestrow", "row", "lateralraise", "reversefly"], ["deadhang", "childpose"]),
    "m-sprint": (["sprint", "bounding", "sledpush", "airbike", "abwheel"], ["hipflexor", "calfstretch"]),
    "l-athletik": (["boxjump", "sprint", "backsquat", "nordic", "weightedpull", "landminepp", "facepull"], ["zone2", "hipflexor", "pecstretch"]),
    "l-looks": (["benchpress", "latpull", "chestrow", "lateralraise", "trapdl", "hipthrust", "ezcurl"], ["zone2", "hipflexor", "pecstretch"]),
}
STRETCH_DEF = {"calfstretch": dict(time=30, side=True), "hipflexor": dict(time=30, side=True), "pecstretch": dict(time=40), "childpose": dict(time=45),
               "crossbody": dict(time=30, side=True), "hip9090": dict(reps=6), "deadhang": dict(time=30), "zone2": dict(time=600)}
# ---------- Supersätze: gegensätzliche Übungen (Drücken ↔ Ziehen, Trizeps ↔ Bizeps) direkt hintereinander ----------
SUPERSET_PAIRS = [
    ("explpush", "klimmzugexp"), ("plyopush", "klimmzugexp"), ("explpush", "trxpowerrow"), ("plyopush", "trxpowerrow"),
    ("benchpress", "weightedpull"), ("benchpress", "klimmzug"), ("benchpress", "latpull"), ("benchpress", "chestrow"), ("benchpress", "row"),
    ("inclinedb", "chestrow"), ("inclinedb", "latpull"), ("inclinedb", "row"), ("inclinedb", "klimmzug"), ("inclinedb", "chinup"),
    ("landminepp", "weightedpull"), ("landminepp", "latpull"), ("landminepp", "chinup"), ("landminepp", "klimmzug"),
    ("liegestuetz", "klimmzug"), ("liegestuetz", "chinup"), ("liegestuetz", "trxrow"), ("liegestuetz", "kbrow"),
    ("trxpress", "trxrow"), ("tubepress", "tuberow"), ("pbpushdown", "tubecurl"), ("trxpress", "klimmzug"), ("kbfloorpress", "kbrow"), ("kbfloorpress", "trxrow"), ("kbbottomsup", "kbrow"),
    ("tricepspush", "ezcurl"), ("trxtriceps", "trxbiceps"), ("tricepspush", "trxbiceps"), ("trxtriceps", "ezcurl"),
]
SS_SWITCH = 15  # Sekunden Wechsel von A zu B


def make_supersets(k, blocks):
    """Paare im Hauptteil (keine Zirkel, kein Aufwärmen/Cooldown) zu Supersatz-Blöcken zusammenlegen.
    Die Items werden direkt verändert (gleiche Objekte), damit die Umzugstabellen stimmen."""
    used, n = set(), 0
    def find(ex):
        for b in blocks:
            if b["name"] in WARM_BLOCKS or b["name"] == "Cooldown" or b.get("rounds", 1) > 1: continue
            for x in b["items"]:
                if x["ex"] == ex and id(x) not in used: return b, x
        return None, None
    for a, c in SUPERSET_PAIRS:
        ba, xa = find(a); bc, xc = find(c)
        if not xa or not xc: continue
        used |= {id(xa), id(xc)}; n += 1
        rounds, rest = max(xa["sets"], xc["sets"]), max(xa.get("rest", 0), xc.get("rest", 0))
        rest = max(rest, 90 if k.split("-")[0] in ("m", "l") else 60)
        xa["sets"] = xc["sets"] = 1; xa["rest"] = SS_SWITCH; xc["rest"] = rest
        for x, r in ((xa, SS_SWITCH), (xc, rest)):
            if x.get("kbAlt"): x["kbAlt"]["sets"] = 1; x["kbAlt"]["rest"] = r
        ia = blocks.index(ba)
        ba["items"].remove(xa); bc["items"].remove(xc)
        blocks.insert(ia, {"name": "Supersatz", "superset": True, "rounds": rounds, "items": [xa, xc]})
    if n > 1:
        i = 0
        for b in blocks:
            if b.get("superset"): i += 1; b["name"] = f"Supersatz {i}"


REMAP2, REMAP56 = {}, {}
for k, (main, cool) in KEEP.items():
    w = W_[k]
    before = total_seconds(w, False)
    old_keys, blocks, cool_items, found = {}, [], [], set()
    for bi, b in enumerate(w["blocks"]):
        items, last = [], None
        for ii, x in enumerate(b["items"]):
            key = f"{bi}.{ii}"
            if x.get("kbOnly"):
                if last is not None and not last.get("kbAlt"):
                    last["kbAlt"] = {kk: vv for kk, vv in x.items() if kk != "kbOnly"}
                    old_keys[key] = old_keys.get(f"{bi}.{ii-1}")
                else: old_keys[key] = None
                continue
            last = None
            if b["name"] in WARM_BLOCKS:
                x = dict(x); old_keys[key] = ("i", x); items.append(x); last = x; continue
            if x["ex"] in main and x["ex"] not in found:
                found.add(x["ex"]); x = dict(x); old_keys[key] = ("i", x); items.append(x); last = x; continue
            if x["ex"] in cool and x["ex"] not in {c["ex"] for c in cool_items}:
                x = dict(x); old_keys[key] = ("c", 0, len(cool_items)); cool_items.append(x); continue
            old_keys[key] = None
        if items: blocks.append({**b, "items": items})
    missing = [m for m in main if m not in found]
    if missing: errors.append(f"{k}: Hauptübung fehlt {missing}")
    for c in cool:
        if c not in {x["ex"] for x in cool_items}:
            cool_items.append({"ex": c, "sets": 1, **STRETCH_DEF.get(c, dict(time=30)), "rest": 5})
    for x in cool_items: x["sets"] = 1; x["rest"] = 5
    blocks.append({"name": "Cooldown", "items": cool_items})
    w["blocks"] = blocks
    # v5-Positionen merken (für die Umzugstabelle v5 → v6)
    v5pos = {id(x): f"{bi}.{ii}" for bi, b in enumerate(blocks) for ii, x in enumerate(b["items"])}
    make_supersets(k, blocks)
    blocks = w["blocks"] = [b for b in blocks if b["items"]]
    newpos = {id(x): (bi, ii) for bi, b in enumerate(blocks) for ii, x in enumerate(b["items"])}
    REMAP56[k] = {v5pos[i]: f"{p[0]}.{p[1]}" for i, p in newpos.items() if i in v5pos and v5pos[i] != f"{p[0]}.{p[1]}"}
    nb = len(blocks) - 1
    # Zeit auffüllen: erst Sätze (max. 4), dann Pausen, dann Wiederholungen/Zeit – bis die alte Dauer erreicht ist
    mains = [x for b in blocks[:-1] if b["name"] not in WARM_BLOCKS for x in b["items"]]
    circuits = [b for b in blocks[:-1] if b.get("rounds", 1) > 1]
    gym = k.split("-")[0] in ("m", "l")
    orig = {id(x): (x.get("reps"), x.get("time")) for x in mains}
    def fits(): return total_seconds(w, False) <= before + 30
    for _ in range(8):
        changed = False
        for b in circuits:
            if b.get("superset") and b["rounds"] >= 4: continue
            b["rounds"] += 1
            if fits(): changed = True
            else: b["rounds"] -= 1
        for x in mains:
            if any(x in b["items"] for b in circuits): continue
            if x["sets"] < 4:
                x["sets"] += 1
                if fits(): changed = True
                else: x["sets"] -= 1
        for x in mains:
            if any(x in b["items"] for b in circuits if b.get("superset")): continue  # Supersatz: Pausen fix
            if x.get("rest", 0) < (120 if gym else 75):
                x["rest"] = x.get("rest", 0) + 15
                if fits(): changed = True
                else: x["rest"] -= 15
        for x in mains:
            r0, t0 = orig[id(x)]
            if r0 and r0 >= 8 and x["reps"] < min(15, r0 + 4):
                x["reps"] += 2
                if fits(): changed = True
                else: x["reps"] -= 2
            elif t0 and not r0 and t0 <= 45 and x["time"] < t0 + 15:
                x["time"] += 5
                if fits(): changed = True
                else: x["time"] -= 5
        if not changed: break
    for x in mains:
        if x.get("kbAlt"): x["kbAlt"]["sets"] = x["sets"]; x["kbAlt"]["rest"] = x.get("rest")
    def nk(v):
        if v is None: return None
        if v[0] == "c": return f"{nb}.{v[2]}"
        p = newpos.get(id(v[1])); return f"{p[0]}.{p[1]}" if p else None
    REMAP2[k] = {o: nk(v) for o, v in old_keys.items() if nk(v) != o}

# ---------- Tabata Core: 20 s Arbeit / 10 s Pause, 4 Blöcke × 8 Intervalle (zwei Übungen im Wechsel) ----------
def TB(name, a, b): return B(name, it(a, time=20, rest=10), it(b, time=20, rest=10), rounds=4)
W_["t-core"] = W("Tabata", "Core vorne",
  "Klassisches Tabata für den Bauch: 20 Sekunden Vollgas, 10 Sekunden Pause, 8 Intervalle pro Block. Ohne Sprünge.",
  B("Aufwärmen", it("catcow", time=30, rest=5), it("deadbug", time=40, rest=5), it("plank", time=30, rest=15)),
  TB("Tabata 1", "sliderclimber", "hollow"), TB("Tabata 2", "bicycle", "reversecrunch"),
  TB("Tabata 3", "slidertuck", "deadbug"), TB("Tabata 4", "russiantwist", "plank"),
  B("Cooldown", it("childpose", time=45, rest=5), it("hipflexor", time=30, side=True, rest=5), it("catcow", time=30, rest=0)))
W_["t-core2"] = W("Tabata", "Core seitlich & Rotation",
  "Tabata mit Fokus auf schräge Bauchmuskeln und Rumpfstabilität: 20/10, 8 Intervalle pro Block.",
  B("Aufwärmen", it("catcow", time=30, rest=5), it("birddog", time=40, rest=5), it("deadbug", time=30, rest=15)),
  TB("Tabata 1", "tubewoodchop", "sliderclimber"), TB("Tabata 2", "bicycle", "hollow"),
  TB("Tabata 3", "sliderpike", "reversecrunch"), TB("Tabata 4", "deadbug", "plank"),
  B("Cooldown", it("childpose", time=45, rest=5), it("hipflexor", time=30, side=True, rest=5), it("catcow", time=30, rest=0)))
WORKOUT_AREAS["t-core"] = "CX"; WORKOUT_AREAS["t-core2"] = "CX"
for k in ("t-core", "t-core2"): W_[k]["areas"] = [_A[c] for c in WORKOUT_AREAS[k]]
SIZES["T"] = {"label": "Tabata Core", "duration": "20 Min", "where": "Überall", "workouts": ["t-core", "t-core2"]}

# ---------- Kettlebell: oberste Karte auf der Startseite, 5 Workouts (20–30 Min), je 1–2 Kategorien ----------
# Aufbau (Recherche 26.12.2026, Quellen im README): Explosives zuerst (frisch), Zirkel wechseln Hüfte/Drücken/Beine/Ziehen/Rumpf,
# Kraft bekommt Sätze am Stück bzw. Gegenspieler-Paare mit längerer Pause, Technik/Health läuft langsam.
def KB(key, short, cats, focus, goal, areas, *blocks):
    w = W(cats[0], focus, goal, *blocks)
    w["cats"], w["short"], w["title"] = cats, short, f"{' + '.join(cats)} – {focus}"
    WORKOUT_AREAS[key] = areas; w["areas"] = [_A[c] for c in areas]
    W_[key] = w
def SS(name, rounds, a, b): return {**B(name, a, b, rounds=rounds), "superset": True}

KB("kb-zirkel", "Zirkel", ["Kondition", "Looks"], "Ganzkörper-Zirkel",
  "Fettverbrennung und Muskeln für den ganzen Körper. Fünf Abläufe mit mehreren Bewegungen am Stück, das Programm gehst du 3-mal durch.",
  "BARCX",
  B("Aufwärmen", it("worldsgreatest", reps=3, side=True, rest=10), it("kbhalo", reps=6, rest=10), it("kbdeadlift", reps=10, rest=20)),
  B("Zirkel", it("kbswingflow", time=30, side=True, rest=30), it("kbbridgepress", time=30, side=True, rest=20), it("kbslrow", time=30, side=True, rest=20),
    it("kbplankpull", time=30, rest=20), it("kbflow", time=30, side=True, rest=60), rounds=3),
  B("Cooldown", it("hipflexor", time=30, side=True, rest=5), it("childpose", time=45, rest=0)))
KB("kb-sprung", "Sprungkraft", ["Explosivkraft", "Kondition"], "Sprungkraft & Swings",
  "Explosive Hüfte für Absprung und Antritt, ohne zu springen. Erst Doppel-Cleans mit Kniebeuge (beide Kettlebells, 28 kg), solange du frisch bist, dann Swings mit 16 kg und ein Bein-Ablauf.",
  "BHX",
  B("Aufwärmen", it("worldsgreatest", reps=3, side=True, rest=10), it("kniebeuge", reps=10, rest=10), it("kbdeadlift", reps=10, rest=30)),
  B("Schnellkraft", it("kbdblclean", 4, reps=5, rest=75, dur=35)),
  B("Swing-Intervalle", it("kbswing", time=30, rest=30), rounds=8),
  B("Sprungbasis", it("kbflow", time=30, side=True, rest=20), it("kbcalf", time=25, side=True, rest=40), rounds=2),
  B("Cooldown", it("calfstretch", time=30, side=True, rest=5), it("hipflexor", time=30, side=True, rest=0)))
KB("kb-ober", "Oberkörper", ["Looks", "Maximalkraft"], "Brust, Rücken & Arme",
  "Mehr Kraft und Muskeln am Oberkörper. Drücken in der Brücke und ein Zug-Ablauf laufen als Paar, so arbeitet der Rumpf immer mit. Kein Drücken über Kopf.",
  "ARC",
  B("Aufwärmen", it("armkreisen", time=30, rest=10), it("kbhalo", reps=6, rest=10), it("liegestuetz", reps=8, rest=30)),
  SS("Supersatz 1", 4, it("kbbridgepress", reps=6, side=True, rest=15, dur=60), it("kbdrc", reps=4, side=True, rest=75, dur=65)),
  SS("Supersatz 2", 3, it("kbcurl", reps=8, side=True, rest=15), it("diamondpush", reps=8, rest=60)),
  B("Cooldown", it("pecstretch", time=30, side=True, rest=5), it("crossbody", time=30, side=True, rest=0)))
KB("kb-beine", "Beine & Po", ["Maximalkraft", "Looks"], "Beine & Po schwer",
  "Kraft und Form für Beine und Po. Beide Kettlebells zusammen und einbeinige Abläufe machen 12 und 16 kg fordernd. Sätze am Stück mit langer Pause.",
  "BH",
  B("Aufwärmen", it("worldsgreatest", reps=3, side=True, rest=10), it("kniebeuge", reps=10, rest=10), it("kbdeadlift", reps=8, rest=30)),
  B("Kraft", it("kbdblclean", 4, reps=6, rest=90, dur=40), it("kbslrow", 3, reps=5, side=True, rest=75, dur=65), it("kbflow", 3, reps=4, side=True, rest=75, dur=70)),
  B("Cooldown", it("hipflexor", time=30, side=True, rest=5), it("childpose", time=45, rest=0)))
KB("kb-health", "Health", ["BodyHealth"], "Schulter, Hüfte & Rumpf",
  "Stabile Schultern, bewegliche Hüfte und ein Rumpf, der gegenhält. Leichtes Gewicht, langsam und sauber, nie bis zur Erschöpfung.",
  "SHC",
  B("Mobilisieren", it("catcow", reps=8, rest=10), it("kbhalo", reps=6, rest=20)),
  B("Get-ups", it("kbgetup", 4, reps=1, side=True, rest=45, dur=80)),
  B("Zirkel", it("kbcossack", reps=8, rest=30), it("kbsuitcase", time=30, side=True, rest=30), it("kbplankpull", time=30, rest=45), rounds=3),
  B("Cooldown", it("hipflexor", time=30, side=True, rest=5), it("pecstretch", time=30, side=True, rest=5), it("childpose", time=45, rest=0)))
# v7: Hauptteil auf Abläufe umgestellt. Eigene Anpassungen an ersetzten Positionen entfallen.
REMAP67 = {k: {p: None for p in ps} for k, ps in {
    "kb-zirkel": ["1.0", "1.1", "1.2", "1.3", "1.4", "1.5"], "kb-sprung": ["1.0", "3.0"], "kb-ober": ["1.0", "1.1"],
    "kb-beine": ["1.0", "1.1", "1.2"], "kb-health": ["1.0", "2.2"]}.items()}
SIZES["K"] = {"label": "Kettlebell", "duration": "20–30 Min", "where": "Zuhause", "workouts": ["kb-zirkel", "kb-ober", "kb-sprung", "kb-beine", "kb-health"]}
# waren am 26.12.2026 kurz online, nur noch für alte Log-Einträge
LEGACY["tk-ganz"] = "Tabata – Ganzkörper (KB)"
LEGACY["kb-ganz"] = "Komplett – Ganzkörper mit Kettlebell"

for k, w in W_.items():
    w["where"] = {"x": "Überall", "t": "Überall", "kb": "Zuhause", "s": "Zuhause", "k": "Zuhause", "mh": "Zuhause", "m": "Gym", "l": "Gym"}[k.split("-")[0]]
    has_kb = any(x.get("kbOnly") or x.get("kbAlt") for b in w["blocks"] for x in b["items"])
    for b in w["blocks"]:
        for x in b["items"]:
            if x["ex"] not in E: errors.append(f"{k}: unbekannte Übung {x['ex']}")
            if x.get("kbAlt") and x["kbAlt"]["ex"] not in E: errors.append(f"{k}: unbekannte Übung {x['kbAlt']['ex']}")
    if w["where"] != "Gym":
        loud = [x["ex"] for b in w["blocks"] for x in b["items"] for _ in range(1 if b.get("superset") else b.get("rounds", 1)) if x["ex"] in LOUD]
        if len(loud) > MAX_LOUD_HOME: errors.append(f"{k}: zu viele laute Sprung-/Laufübungen {loud}")
        jumps = [y["ex"] for b in w["blocks"] for x in b["items"] for y in [x] + ([x["kbAlt"]] if x.get("kbAlt") else []) if y["ex"] in JUMPS]
        if jumps: errors.append(f"{k}: Sprünge zuhause {jumps}")
    w["minutes"] = math.floor(total_seconds(w, False) / 60 + 0.5)
    if has_kb: w["minutesKB"] = math.floor(total_seconds(w, True) / 60 + 0.5)
    print(f"{k:18} {w['title']:45} {w['minutes']:4} Min" + (f"  (KB {w['minutesKB']})" if has_kb else ""))
if errors:
    print("\n".join(errors)); sys.exit(1)

used = {y["ex"] for w in W_.values() for b in w["blocks"] for x in b["items"] for y in [x] + ([x["kbAlt"]] if x.get("kbAlt") else [])}
import stats_map
for k in used:
    if k not in stats_map.MAP: errors.append(f"{k}: keine Körperteile/Fähigkeiten in stats_map.py")
    else: E[k]["mu"], E[k]["at"] = stats_map.parse(stats_map.MAP[k])
for k in E:  # Equipment pro Übung (Anzeige "Du brauchst" in der Vorschau)
    eq = exercises3.equip_of(k)
    if eq: E[k]["eq"] = eq
import os
for k in E:  # Übungs-Animation aus ChatGPT (gifs/<id>.webp: 3 Phasen nebeneinander)
    if os.path.exists(f"gifs/{k}.webp"): E[k]["gif"] = 1
    if os.path.exists(f"anim/{k}.gif") and os.path.exists(f"anim/{k}.png"): E[k]["g3"] = 1  # 3D-GIF nach GIF-Standard (README)
if errors:
    print("\n".join(errors)); sys.exit(1)
plan = {
    "version": 7,
    "remaps": [{"from": 4, "to": 5, "mods": REMAP2}, {"from": 5, "to": 6, "mods": REMAP56}, {"from": 6, "to": 7, "mods": REMAP67}],
    "sizes": SIZES,
    "workouts": W_,
    "cats": CATS,
    "areas": AREAS,
    "equipment": {"kb": {"from": KB_FROM, "name": "Kettlebells"}, "items": exercises3.EQUIP},
    "timing": TIMING,
    "legacy": LEGACY,
    "schedule": {"1": ["Volleyball"], "2": ["Volleyball"], "4": ["Tennis"], "5": ["Volleyball"]},
    "sports": {"Volleyball": "🏐", "Tennis": "🎾"},
    "goals": {"workoutsPerWeek": 3},
    "exercises": {k: v for k, v in E.items() if k in used},
}
json.dump(plan, open("plan.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(plan["exercises"]), "Übungen im Plan,", len(W_), "Workouts")

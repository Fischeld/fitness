# Neues Equipment (Dez. 2026): Gleitscheiben, Gewichtsmanschetten 0,5 kg, Tube-Expander mit Griffen,
# langes Powerband, Mini-Bänder und Stoff-Booty-Band. Alle Übungen sind leise (kein Springen, kein Trampeln).
from exercises import E, ex, A, P, STAND, PLANK
from exercises2 import like, QUAD

# Requisiten in der Skizze: "sl" = Gleitscheiben unter den Füßen, "aw" = Manschetten an den Knöcheln,
# "awh" = Manschetten an den Handgelenken (Zeichnung in sketch.js)

# Equipment, das die App kennt (Anzeige "Du brauchst" in der Vorschau)
EQUIP = {
    "sliders": {"name": "Gleitscheiben", "emoji": "🥏", "desc": "Die runden Floor Slider. Auf Teppich die glatte, auf Parkett die Stoffseite nach unten."},
    "ankle": {"name": "Gewichtsmanschetten 0,5 kg", "emoji": "🦶", "desc": "An Knöchel oder Handgelenk."},
    "tube": {"name": "Tube-Expander mit Griffen", "emoji": "🪢", "desc": "Das schwere Band mit Griffen und Karabinern. In der Tür eingeklemmt oder unter den Füßen."},
    "powerband": {"name": "Powerband (lang)", "emoji": "➰", "desc": "Das lange türkise Loop-Band, z. B. an der Klimmzugstange."},
    "miniband": {"name": "Mini-Band", "emoji": "⭕", "desc": "Kurze Loop-Bänder (blau = leicht, hellblau/türkis = mittel)."},
    "bootyband": {"name": "Stoff-Booty-Band", "emoji": "🟤", "desc": "Das braune Stoffband über den Knien, rutscht nicht."},
    "theraband": {"name": "Theraband", "emoji": "🎗️", "desc": "Ein leichtes Band, alternativ der Tube-Expander."},
    "trx": {"name": "TRX", "emoji": "🔗", "desc": ""},
    "bar": {"name": "Klimmzugstange", "emoji": "🪜", "desc": ""},
    "kb": {"name": "Kettlebell", "emoji": "🔔", "desc": ""},
    "kb2": {"name": "Beide Kettlebells", "emoji": "🔔", "desc": "12 und 16 kg gleichzeitig."},
    "chair": {"name": "Stuhl, Sofa oder Stufe", "emoji": "🪑", "desc": ""},
}

# ---------------- Leises Aufwärmen (ersetzt Hampelmann / A-Marsch zuhause) ----------------
ex("inchworm", "Inchworm (Raupe)", "Hände nach vorn laufen bis in den Stütz, zurück und aufrichten.",
   ["Aufrecht stehen, mit fast gestreckten Beinen nach vorn beugen, Hände auf den Boden.", "Mit den Händen nach vorn laufen bis in den hohen Stütz.", "Hände zurück zu den Füßen laufen und langsam aufrichten."],
   "Leises Ganzkörper-Aufwärmen: Füße bleiben die ganze Zeit am Boden.",
   A(P(x=100, b=35, l1=(0, 0), l2=(0, 0), a1=(0, 0), a2=(0, 0)), P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), per=3))

# ---------------- Gleitscheiben ----------------
ex("sliderclimber", "Mountain Climber mit Gleitscheiben", "Füße gleiten, nichts wird aufgesetzt.",
   ["Gleitscheiben unter die Fußballen, hoher Stütz.", "Abwechselnd ein Knie Richtung Brust gleiten lassen.", "Zügig wechseln, Hüfte bleibt auf Schulterhöhe."],
   "Ganz leise: die Füße verlassen nie den Boden. Schultern über den Händen.",
   like("mountainclimber", p=["sl"], per=1.0))
ex("sliderlateral", "Seitlicher Ausfallschritt mit Gleitscheibe", "Ein Fuß gleitet zur Seite, Hüfte nach hinten.",
   ["Eine Gleitscheibe unter einen Fuß, Gewicht auf dem anderen Bein.", "Fuß auf der Scheibe weit zur Seite gleiten lassen, Standbein beugen, Hüfte nach hinten.", "Fuß kraftvoll zurückziehen. Nach der Hälfte Seite wechseln."],
   "Knie über dem Fuß. Seitliche Kraft für Abwehr und Block, ohne Trampeln.",
   like("sidelunge", p=["sl"]))
ex("sliderburpee", "Burpee mit Gleitscheiben", "Füße gleiten nach hinten und wieder vor.",
   ["Gleitscheiben unter die Füße, in die Hocke, Hände auf den Boden.", "Beide Füße gleichzeitig nach hinten in den Stütz gleiten lassen.", "Füße zurück zu den Händen ziehen und aufrichten, Arme hoch."],
   "Burpee ohne Springen und ohne Aufsetzen: leise, aber anstrengend.",
   like("stepburpee", p=["sl"]))
ex("sliderlunge", "Ausfallschritt rückwärts mit Gleitscheibe", "Hinterer Fuß gleitet nach hinten.",
   ["Gleitscheibe unter einen Fuß, Hände an der Hüfte.", "Fuß nach hinten gleiten lassen, vorderes Knie beugen, bis das hintere Knie knapp über dem Boden ist.", "Über die vordere Ferse hochdrücken und den Fuß zurückziehen. Seite wechseln."],
   "Vorderes Knie bleibt über dem Fuß. Mehr Spannung als ein normaler Ausfallschritt und leise.",
   like("reverselunge", p=["sl"]))
ex("sliderhamcurl", "Beinbeuger-Curl mit Gleitscheiben", "Becken oben lassen, Fersen heranziehen.",
   ["Rückenlage, Fersen auf den Gleitscheiben, Becken hochdrücken (Brücke).", "Beine langsam lang gleiten lassen, Becken bleibt oben.", "Fersen kraftvoll zurück zum Po ziehen."],
   "Hinten am Oberschenkel muss es brennen, nicht im Rücken. Schützt Knie und Oberschenkel beim Sprinten.",
   A(P(x=110, b=-62, l1=(115, 5), l2=(115, 5), a1=(80, 88), a2=(80, 88)), P(x=104, b=-78, l1=(98, 88), l2=(98, 88), a1=(80, 88), a2=(80, 88)), p=["sl"], per=3))
ex("slidertuck", "Knee Tuck mit Gleitscheiben", "Beide Knie zur Brust gleiten lassen.",
   ["Gleitscheiben unter die Füße, hoher Stütz.", "Beide Knie gleichzeitig zur Brust ziehen, Hüfte bleibt tief.", "Langsam wieder strecken."],
   "Schultern über den Händen, kein Hohlkreuz beim Strecken.",
   like("trxknee", p=["sl"]))
ex("sliderpike", "Pike mit Gleitscheiben", "Beine gestreckt, Hüfte zum Dach.",
   ["Gleitscheiben unter die Füße, hoher Stütz.", "Beine gestreckt lassen und die Füße zu den Händen ziehen, Hüfte geht hoch.", "Langsam zurück in den Stütz."],
   "Fortgeschritten. Zu schwer? Stattdessen Knee Tuck.",
   like("trxpike", p=["sl"]))

# ---------------- Gewichtsmanschetten 0,5 kg ----------------
ex("awkneedrive", "Knieheber mit Manschetten", "Auf einem Bein, Knie explosiv hoch, Fuß setzt nicht auf.",
   ["Manschetten an die Knöchel, auf einem Bein stehen, freier Fuß knapp hinter dir.", "Knie explosiv auf Hüfthöhe reißen, Arme schwingen gegengleich mit.", "Langsam zurückführen, Fuß tippt nicht auf. Seite wechseln."],
   "Trainiert den ersten Schritt, aber leise: kein Aufstampfen, das Standbein bleibt ruhig.",
   A(P(l1=(0, 0), l2=(-25, -10), a1=(30, 70), a2=(-30, -10)), P(l1=(0, 0), l2=(90, 0), a1=(-35, 60), a2=(40, 110)), p=["aw"], per=1.4))
ex("awsideleg", "Seitliches Beinheben mit Manschetten", "Seitlage, oberes Bein gestreckt anheben.",
   ["Manschetten an die Knöchel, auf die Seite legen, unteres Knie leicht gebeugt.", "Oberes Bein gestreckt und mit der Ferse voran anheben.", "Langsam senken, nicht ablegen. Seite wechseln."],
   "Zehen zeigen nach vorn, nicht zur Decke. Stärkt die seitliche Hüfte für stabile Knie.",
   A(P(x=120, b=-90, l1=(90, 90), l2=(110, 60), a1=(-100, -100), a2=(-100, -100)), P(x=120, b=-90, l1=(60, 60), l2=(110, 60), a1=(-100, -100), a2=(-100, -100)), p=["aw"], per=2.2))
ex("awytw", "Y-T-W mit Manschetten", "Manschetten an den Handgelenken, langsam heben.",
   ["Manschetten an die Handgelenke, Bauchlage, Stirn auf einem Handtuch.", "Arme in Y-Form anheben, dann T-Form, dann W-Form.", "Jede Position kurz halten, Schulterblätter nach hinten-unten."],
   "Das kleine Zusatzgewicht reicht völlig. Stärkt die Schulterstabilisatoren gegen Impingement.",
   like("pronetyw", p=["awh"]))
ex("awtib", "Schienbeinheben mit Manschette", "Sitzen, Fußspitze mit Gewicht hochziehen.",
   ["Auf einen Stuhl setzen, Manschette über den Vorfuß legen.", "Ferse bleibt am Boden, Fußspitze so weit wie möglich hochziehen.", "Langsam senken. Seite wechseln oder beide Füße zusammen."],
   "Leise Alternative zum Fersengang. Stärkt den Schienbeinmuskel gegen Shin Splints.",
   A(P(x=95, b=180, l1=(90, 0), l2=(90, 0), a1=(10, 70), a2=(10, 70), ft=0), P(x=95, b=180, l1=(90, 0), l2=(90, 0), a1=(10, 70), a2=(10, 70), ft=40), p=["aw"], per=1.8))

# ---------------- Stoff-Booty-Band / Mini-Band ----------------
ex("bootybridge", "Glute Bridge mit Stoffband", "Band über den Knien, Knie drücken nach außen.",
   ["Stoffband knapp über die Knie, Rückenlage, Füße hüftbreit.", "Knie aktiv nach außen gegen das Band drücken.", "Becken hochdrücken, oben 2 Sekunden halten, langsam absenken."],
   "Kraft kommt aus dem Po, nicht aus dem Rücken. Das Band weckt die seitliche Hüfte mit.",
   like("glutebridge", p=[{"loop": 1}]))
ex("bootyabduct", "Abduktion im Stand mit Stoffband", "Bein gestreckt zur Seite, Oberkörper ruhig.",
   ["Stoffband über die Knie oder Knöchel, auf einem Bein stehen (Hand an der Wand).", "Freies Bein gestreckt zur Seite heben, Zehen zeigen nach vorn.", "Langsam zurück, Fuß tippt nur leicht. Seite wechseln."],
   "Nicht zur Seite kippen. Stärkt den mittleren Po-Muskel für stabile Knie.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), a1=(20, 20), a2=(-20, -20)), P(f=1, l1=(35, 35), l2=(-5, -5), a1=(20, 20), a2=(-20, -20)), p=[{"loop": 1}], per=2))
ex("bootykick", "Donkey Kick mit Band", "Vierfüßler, Ferse zur Decke drücken.",
   ["Mini- oder Stoffband über die Knie, Vierfüßlerstand.", "Ein Bein angewinkelt nach hinten-oben drücken, Ferse zur Decke.", "Langsam zurück. Seite wechseln."],
   "Kein Hohlkreuz, die Bewegung kommt nur aus der Hüfte.",
   A(P(**QUAD), P(**QUAD | dict(l2=(-115, 175))), p=[{"loop": 1}], per=2.2))

# ---------------- Tube-Expander mit Griffen / Powerband ----------------
ex("tuberow", "Rudern mit Tube-Expander", "Ellbogen nach hinten, Schulterblätter zusammen.",
   ["Tube-Expander mittig in der Tür auf Brusthöhe einklemmen (Tür zu!), Griffe fassen.", "Einen Schritt zurück, bis das Band spannt, Arme gestreckt.", "Griffe zur unteren Brust ziehen, kurz halten, langsam zurück."],
   "Schultern weg von den Ohren. Gegen Rundrücken und für einen breiteren Rücken.",
   A(P(l1=(15, 0), l2=(-15, -5), a1=(92, 92), a2=(92, 92)), P(l1=(15, 0), l2=(-15, -5), a1=(-55, 95), a2=(-55, 95)), p=[{"tband": [175, 80], "both": 1}], per=2.4))
ex("tubepress", "Brustdrücken mit Tube-Expander", "Band hinter dir, Griffe nach vorn drücken.",
   ["Tube-Expander hinter dir in der Tür auf Brusthöhe einklemmen, Griffe fassen, Schrittstellung.", "Griffe von der Brust nach vorn drücken, bis die Arme fast gestreckt sind.", "Langsam zurück."],
   "Rumpf fest, nicht ins Hohlkreuz. Schwerer: einen Schritt weiter nach vorn.",
   like("bandpress"))
ex("tubewoodchop", "Holzhacker mit Tube-Expander", "Diagonal von oben nach unten ziehen.",
   ["Tube-Expander oben in der Tür einklemmen, beide Hände an einen Griff, seitlich hinstellen.", "Diagonal nach unten zur gegenüberliegenden Hüfte ziehen, Rumpf dreht mit.", "Langsam zurück. Seite wechseln."],
   "Kraft kommt aus Beinen und Rumpf, nicht nur aus den Armen. Gut für den Angriffsschlag.",
   like("woodchop", p=[{"tband": [25, 20]}]))
ex("pbdeadlift", "Kreuzheben mit Powerband", "Hüfte nach hinten, Rücken gerade, Po fest.",
   ["Mittig auf das lange Powerband stellen, die Schlaufe mit beiden Händen greifen.", "Hüfte nach hinten schieben, Rücken gerade, bis die Hände unter den Knien sind.", "Po anspannen und aufrichten, oben kurz halten."],
   "Rücken bleibt gerade. Stärkt Po, Beinbeuger und unteren Rücken.",
   like("kbdeadlift", p=[{"tband": [100, 127], "both": 1}]))


# ---------------- Weitere Übungen (Dez. 2026, Runde 2) ----------------
ex("tubecurl", "Bizeps-Curl mit Tube-Expander", "Ellbogen am Körper, langsam ablassen.",
   ["Mittig auf den Tube-Expander stellen, Griffe mit Untergriff.", "Hände zu den Schultern beugen, Ellbogen bleiben am Körper.", "3 Sekunden langsam ablassen."],
   "Nicht mit dem Oberkörper schwingen. Schwerer: breiter stehen.",
   like("bandcurl"))
ex("pbpushdown", "Trizepsdrücken mit Powerband", "Ellbogen fest an der Seite, Hände nach unten strecken.",
   ["Powerband über die Klimmzugstange hängen, Schlaufe mit beiden Händen greifen.", "Ellbogen an den Körper, Unterarme waagrecht.", "Hände nach unten strecken, bis die Arme gestreckt sind, langsam zurück."],
   "Nur die Unterarme bewegen sich. Gut für den Schlagarm.",
   A(P(l1=(10, -5), l2=(-10, -5), a1=(5, 100), a2=(5, 100)), P(l1=(10, -5), l2=(-10, -5), a1=(5, 8), a2=(5, 8)), p=[{"tband": [112, 12], "both": 1}], per=2.2))
ex("pbpullup", "Klimmzug mit Powerband-Hilfe", "Knie oder Fuß in die Schlaufe, sauber hochziehen.",
   ["Powerband an der Stange befestigen, ein Knie oder einen Fuß in die Schlaufe.", "Aus dem gestreckten Hang die Brust zur Stange ziehen.", "Langsam ganz ablassen."],
   "Mehr saubere Wiederholungen als ohne Band. Nicht mit den Beinen schwingen.",
   like("klimmzug", p=["bar", {"loop": 1}]))
ex("pbsquat", "Kniebeuge mit Powerband", "Band unter den Füßen, Schlaufe auf den Schultern.",
   ["Mittig auf das Powerband stellen, die Schlaufe hinter dem Nacken über die Schultern legen.", "Hüfte nach hinten-unten setzen, bis die Oberschenkel waagrecht sind.", "Gegen das Band kraftvoll hochdrücken."],
   "Oben wird es am schwersten. Brust aufrecht, Knie zeigen über die Zehen.",
   like("kniebeuge", p=[{"tband": [100, 127], "both": 1}]))
ex("pbgoodmorning", "Good Morning mit Powerband", "Rücken gerade, Hüfte weit nach hinten.",
   ["Mittig auf das Powerband stellen, Schlaufe hinter dem Nacken.", "Knie leicht gebeugt, mit geradem Rücken aus der Hüfte nach vorn neigen.", "Po anspannen und aufrichten."],
   "Rücken bleibt gerade. Stärkt Beinbeuger und unteren Rücken gegen Hohlkreuz.",
   like("bandrdl"))
ex("tubepallof", "Pallof Press mit Tube-Expander", "Arme nach vorn strecken, Rumpf dreht nicht mit.",
   ["Tube-Expander seitlich in der Tür auf Brusthöhe einklemmen, beide Hände an einen Griff.", "Seitlich zur Tür stellen, Griff vor die Brust.", "Arme nach vorn strecken, 2 Sekunden halten, zurück. Seite wechseln."],
   "Der Rumpf hält gegen den Zug. Stabilität für Schlag und Landung.",
   like("pallof", p=[{"tband": [25, 80]}]))
ex("sliderbodysaw", "Body Saw mit Gleitscheiben", "Unterarmstütz, Körper vor und zurück schieben.",
   ["Unterarmstütz, Füße auf den Gleitscheiben.", "Mit den Unterarmen den Körper langsam nach hinten schieben.", "Wieder nach vorn ziehen, Hüfte bleibt in einer Linie."],
   "Kein Hohlkreuz. Je weiter nach hinten, desto schwerer.",
   A(P(b=103, l1=(-78, -78), l2=(-78, -78), a1=(0, 90), a2=(0, 90)), P(x=112, b=103, l1=(-78, -78), l2=(-78, -78), a1=(-30, 75), a2=(-30, 75)), p=["sl"], per=3))
ex("sliderreach", "Plank mit Arm-Gleiten", "Hoher Stütz, eine Hand gleitet nach vorn.",
   ["Hoher Stütz, unter jeder Hand eine Gleitscheibe.", "Eine Hand langsam nach vorn gleiten lassen, Hüfte bleibt ruhig.", "Zurückziehen, Seite wechseln."],
   "Füße etwas breiter für mehr Stabilität. Stärkt Bauch und Schultern.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(**PLANK | dict(a1=(55, 70), a2=(0, 0))), per=2.6))
ex("slidercurtsy", "Hofknicks-Ausfallschritt mit Gleitscheibe", "Fuß gleitet diagonal hinter das Standbein.",
   ["Gleitscheibe unter einen Fuß, Gewicht auf dem anderen Bein.", "Fuß diagonal hinter das Standbein gleiten lassen und tief gehen.", "Über das Standbein hochdrücken. Seite wechseln."],
   "Knie des Standbeins zeigt nach vorn. Trainiert die seitliche Hüfte und den Po.",
   like("reverselunge", p=["sl"]))
ex("awfirehydrant", "Fire Hydrant mit Manschetten", "Vierfüßler, Knie zur Seite heben.",
   ["Manschetten an die Knöchel, Vierfüßlerstand.", "Ein Bein angewinkelt zur Seite heben, bis der Oberschenkel waagrecht ist.", "Langsam senken. Seite wechseln."],
   "Becken bleibt gerade, nicht zur Seite kippen. Stärkt die seitliche Hüfte.",
   A(P(**QUAD), P(**QUAD | dict(l2=(-40, -100))), p=["aw"], per=2.2))
ex("awflutter", "Flutter Kicks mit Manschetten", "Rücken am Boden, Beine wechseln klein und schnell.",
   ["Manschetten an die Knöchel, Rückenlage, Hände unter dem Po.", "Gestreckte Beine knapp über dem Boden abheben.", "Abwechselnd klein auf und ab bewegen."],
   "Unterer Rücken bleibt am Boden. Zu schwer? Beine höher halten.",
   A(P(x=100, b=-90, l1=(100, 100), l2=(80, 80), a1=(-95, -95), a2=(-95, -95)), P(x=100, b=-90, l1=(80, 80), l2=(100, 100), a1=(-95, -95), a2=(-95, -95)), p=["aw"], per=0.8))

# Welches Equipment braucht welche Übung (nur Zuhause-Übungen; Gym-Geräte stehen im Namen)
EQ = {
    "inchworm": [],
    "sliderclimber": ["sliders"], "sliderlateral": ["sliders"], "sliderburpee": ["sliders"], "sliderlunge": ["sliders"],
    "sliderhamcurl": ["sliders"], "slidertuck": ["sliders"], "sliderpike": ["sliders"],
    "awkneedrive": ["ankle"], "awsideleg": ["ankle"], "awytw": ["ankle"], "awtib": ["ankle", "chair"],
    "bootybridge": ["bootyband"], "bootyabduct": ["bootyband"], "bootykick": ["miniband"],
    "tuberow": ["tube"], "tubecurl": ["tube"], "pbpushdown": ["powerband", "bar"], "pbpullup": ["powerband", "bar"],
    "pbsquat": ["powerband"], "pbgoodmorning": ["powerband"], "tubepallof": ["tube"], "sliderbodysaw": ["sliders"], "sliderreach": ["sliders"],
    "slidercurtsy": ["sliders"], "awfirehydrant": ["ankle"], "awflutter": ["ankle"], "tubepress": ["tube"], "tubewoodchop": ["tube"], "pbdeadlift": ["powerband"],
    # bestehende Band-Übungen: welches Band passt jetzt am besten
    "bander": ["tube"], "pullapart": ["theraband"], "bandfacepull": ["tube"], "bandthrow": ["tube"], "bandpress": ["tube"],
    "bandcurl": ["tube"], "bandlateral": ["tube"], "bandscaption": ["theraband"], "bandrdl": ["powerband"],
    "monsterwalk": ["miniband"], "clamshell": ["miniband"], "bandsquat": ["bootyband"], "spanishsquat": ["powerband"],
    "klimmzug": ["bar"], "chinup": ["bar"], "negklimmzug": ["bar"], "klimmzugexp": ["bar"], "scappull": ["bar"],
    "hanglegraise": ["bar"], "deadhang": ["bar"],
    "copenhagen": ["chair"], "stepup": ["chair"], "stepdown": ["chair"], "nordic": ["chair"],
    "kbcalf": ["kb", "chair"], "kbstepup": ["kb", "chair"], "kbdblclean": ["kb2"],
}

# Texte bestehender Übungen an das neue Equipment anpassen
E["klimmzug"]["steps"][2] = E["klimmzug"]["steps"][2].replace("Mit Theraband unter den Knien", "Mit dem langen Powerband unter den Knien")
E["bandrdl"]["name"] = "Hüftbeuge mit Powerband"
E["bandrdl"]["steps"][0] = "Mittig auf das lange Powerband stellen, Schlaufe mit beiden Händen greifen."
E["stepup"]["tip"] += " Leise wieder absteigen, nicht runterplumpsen."


def equip_of(k):
    if k in EQ: return EQ[k]
    if k.startswith("trx"): return ["trx"]
    if k.startswith("kb"): return ["kb"]
    return []

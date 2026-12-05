# Übungen: Name, Kurz-Hinweis, Anleitung (Schritte), Darauf achten, Skizze (Posen A/B)
# Pose: P(x, y, b, l1, l2, a1, a2, h, lift, ft, f) – Winkel: 0 unten, 90 vorn/rechts, 180 oben, -90 hinten/links
def P(x=100, y=70, b=180, l1=(0, 0), l2=(0, 0), a1=(0, 0), a2=(0, 0), h=0, lift=0, ft=0, f=0):
    return [x, y, b, l1[0], l1[1], l2[0], l2[1], a1[0], a1[1], a2[0], a2[1], h, lift, ft, f]

def A(a, b=None, p=None, an=None, per=None):
    d = {"A": a}
    if b is not None: d["B"] = b
    if p: d["p"] = p
    if an is not None: d["an"] = an
    if per: d["per"] = per
    return d

STAND = dict(b=180, l1=(0, 0), l2=(0, 0), a1=(0, 0), a2=(0, 0))
PLANK = dict(b=104, l1=(-76, -76), l2=(-76, -76))

E = {}
def ex(id, name, cue, steps, tip, anim):
    E[id] = {"name": name, "cue": cue, "steps": steps, "tip": tip, "anim": anim}

# ---------------- Aufwärmen / Mobilität ----------------
ex("hampelmann", "Hampelmann", "Locker, weich auf dem Vorfuß landen.",
   ["Aufrecht stehen, Arme seitlich am Körper.", "Springen: Beine auseinander, Arme über den Kopf.", "Zurückspringen in die Ausgangsposition."],
   "Leise landen, Knie leicht gebeugt.",
   A(P(f=1, l1=(6, 6), l2=(-6, -6), a1=(20, 15), a2=(-20, -15)), P(f=1, l1=(22, 22), l2=(-22, -22), a1=(150, 165), a2=(-150, -165), lift=4), per=0.9))
ex("armkreisen", "Armkreisen", "Große Kreise, vorwärts und rückwärts.",
   ["Schulterbreit stehen, Arme seitlich ausstrecken.", "Große, langsame Kreise mit beiden Armen.", "Nach der Hälfte der Zeit die Richtung wechseln."],
   "Schultern locker lassen, nicht hochziehen.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), a1=(70, 70), a2=(-70, -70)), P(f=1, l1=(5, 5), l2=(-5, -5), a1=(165, 165), a2=(-165, -165)), per=1.6))
ex("catcow", "Katze-Kuh", "Langsam, Wirbel für Wirbel bewegen.",
   ["Vierfüßlerstand: Hände unter den Schultern, Knie unter der Hüfte.", "Ausatmen: Rücken rund machen, Kinn zur Brust.", "Einatmen: Brust nach vorn, Blick leicht nach oben."],
   "Bewegung kommt aus der Wirbelsäule, Arme bleiben gestreckt.",
   A(P(x=80, b=100, l1=(0, -90), l2=(0, -90), a1=(0, 0), a2=(0, 0), h=-4), P(x=80, b=82, l1=(0, -90), l2=(0, -90), a1=(-8, -8), a2=(-8, -8), h=4), per=3))
ex("worldsgreatest", "Ausfallschritt mit Rotation", "Ellbogen Richtung Fuß, dann Arm zur Decke.",
   ["Großer Ausfallschritt nach vorn, hinteres Bein lang.", "Beide Hände innen neben den vorderen Fuß.", "Den Arm auf Seite des vorderen Beins zur Decke drehen, Blick folgt. Seite wechseln."],
   "Hinteres Knie bleibt vom Boden weg, Hüfte tief.",
   A(P(x=90, b=125, l1=(80, 0), l2=(-60, -75), a1=(20, 10), a2=(20, 10)), P(x=90, b=140, l1=(80, 0), l2=(-60, -75), a1=(175, 180), a2=(20, 10)), per=3))
ex("highknees", "Skippings", "Knie hoch, schnelle Füße.",
   ["Aufrecht stehen.", "Abwechselnd die Knie schnell auf Hüfthöhe ziehen.", "Arme schwingen gegengleich mit."],
   "Auf dem Vorfuß bleiben, Oberkörper aufrecht.",
   A(P(l1=(85, 0), l2=(0, 0), a1=(-35, 60), a2=(40, 110), lift=3), P(l1=(0, 0), l2=(85, 0), a1=(40, 110), a2=(-35, 60), lift=3), per=0.6))
ex("pogo", "Pogo-Sprünge", "Kleine, schnelle Sprünge nur aus dem Sprunggelenk.",
   ["Hüftbreit stehen, Knie fast gestreckt.", "Klein und schnell auf der Stelle springen.", "Nur aus den Sprunggelenken federn, Fersen berühren kaum den Boden."],
   "Trainiert Waden und Achillessehne. Bei Schienbeinschmerzen langsamer.",
   A(P(l1=(4, -4), l2=(4, -4), a1=(15, 60), a2=(15, 60), ft=0), P(l1=(0, 0), l2=(0, 0), a1=(15, 60), a2=(15, 60), lift=7, ft=-30), per=0.5))
ex("hipflexor", "Hüftbeuger-Dehnung", "Kniestand, Gesäß anspannen, Becken leicht nach vorn.",
   ["Halber Kniestand: ein Fuß vorn, hinteres Knie am Boden (Polster unterlegen).", "Gesäß des hinteren Beins fest anspannen.", "Becken langsam nach vorn schieben, bis vorne an der Hüfte ein Ziehen kommt. Seite wechseln."],
   "Kein Hohlkreuz, Rumpf bleibt aufrecht. Hilft gegen Hohlkreuz-Haltung.",
   A(P(x=95, b=180, l1=(80, 0), l2=(-15, -88), a1=(20, -150), a2=(20, -150)), P(x=101, b=186, l1=(70, -8), l2=(-30, -95), a1=(178, 180), a2=(20, -150)), per=3.5))
ex("openbook", "Open Book", "Seitlage, oberen Arm nach hinten öffnen, Blick folgt.",
   ["Auf die Seite legen, Knie angewinkelt übereinander.", "Arme gestreckt vor der Brust aufeinanderlegen.", "Oberen Arm in einem Bogen zur anderen Seite öffnen, Blick folgt. Langsam zurück."],
   "Knie bleiben zusammen am Boden. Mobilisiert die Brustwirbelsäule.",
   A(P(x=120, b=-90, l1=(150, 60), l2=(150, 60), a1=(180, 180), a2=(180, 180)), P(x=120, b=-90, l1=(150, 60), l2=(150, 60), a1=(-110, -110), a2=(180, 180)), per=3.2))
ex("pecstretch", "Brustdehnung im Türrahmen", "Unterarm an den Rahmen, sanft nach vorn lehnen.",
   ["Unterarm senkrecht an den Türrahmen legen, Ellbogen auf Schulterhöhe.", "Mit dem Bein auf der gleichen Seite einen kleinen Schritt nach vorn.", "Oberkörper sanft nach vorn lehnen, bis die Brust dehnt. Seite wechseln."],
   "Schulter bleibt unten. Öffnet die Brust gegen den Geiernacken und für die Schulter.",
   A(P(x=112, b=180, l1=(15, 0), l2=(-12, -4), a1=(-92, 180), a2=(5, 5)), P(x=118, b=170, l1=(22, -5), l2=(-18, -6), a1=(-100, 178), a2=(5, 5)), p=[{"l": [88, 30, 88, 128]}], per=3.5))
ex("calfstretch", "Wadendehnung an der Wand", "Ferse am Boden, Knie gestreckt.",
   ["Hände an die Wand, ein Bein weit nach hinten.", "Hintere Ferse fest am Boden, Knie gestreckt.", "Hüfte Richtung Wand schieben, bis die Wade dehnt. Seite wechseln."],
   "Wichtig gegen Schienbeinkantensyndrom (Shin Splints).",
   A(P(x=100, b=160, l1=(30, -8), l2=(-28, -28), a1=(105, 100), a2=(105, 100)), P(x=104, b=156, l1=(36, -10), l2=(-30, -30), a1=(102, 98), a2=(102, 98)), p=[{"wall": 150}], per=3.5))

# ---------------- Beine / Sprung ----------------
ex("kniebeuge", "Kniebeuge", "Knie zeigen über die Zehen, Brust aufrecht.",
   ["Füße schulterbreit, Zehen leicht nach außen.", "Hüfte nach hinten-unten setzen, als würdest du dich auf einen Stuhl setzen.", "Bis die Oberschenkel etwa waagrecht sind, dann kraftvoll hochdrücken."],
   "Gewicht auf der ganzen Fußsohle, Knie nicht nach innen fallen lassen.",
   A(P(**STAND | dict(a1=(85, 90), a2=(85, 90))), P(x=92, b=148, l1=(85, -22), l2=(85, -22), a1=(95, 95), a2=(95, 95)), per=2.4))
ex("squatjump", "Squat Jump", "Explosiv nach oben, leise landen.",
   ["Tief in die Kniebeuge, Arme hinten.", "Explosiv nach oben springen, Arme schwingen mit.", "Weich in der Kniebeuge landen und kurz stabilisieren."],
   "Knie zeigen bei der Landung nach vorn, nicht nach innen.",
   A(P(x=92, b=145, l1=(85, -22), l2=(85, -22), a1=(-40, -30), a2=(-40, -30)), P(l1=(0, 0), l2=(0, 0), a1=(170, 175), a2=(170, 175), lift=18, ft=-35), per=1.1))
ex("reverselunge", "Ausfallschritt rückwärts", "Vorderes Knie bleibt über dem Fuß.",
   ["Aufrecht stehen, Hände an die Hüfte.", "Großer Schritt nach hinten, hinteres Knie Richtung Boden.", "Über die vordere Ferse zurück in den Stand drücken. Seiten abwechseln."],
   "Oberkörper aufrecht, vorderes Knie stabil über dem Fuß.",
   A(P(**STAND | dict(a1=(25, -150), a2=(25, -150))), P(x=96, b=180, l1=(85, -2), l2=(-25, -88), a1=(25, -150), a2=(25, -150)), per=2.4))
ex("slbridge", "Einbeinige Glute Bridge", "Becken gerade halten, Gesäß fest.",
   ["Rückenlage, ein Fuß aufgestellt, anderes Bein gestreckt in der Luft.", "Über die Ferse das Becken nach oben drücken.", "Oben kurz halten, langsam absenken. Seite wechseln."],
   "Becken kippt nicht zur Seite. Stärkt Gesäß und schützt die Knie.",
   A(P(x=110, b=-88, l1=(140, 12), l2=(110, 110), a1=(85, 90), a2=(85, 90)), P(x=110, b=-62, l1=(115, 5), l2=(100, 100), a1=(80, 88), a2=(80, 88)), per=2.4))
ex("glutebridge", "Glute Bridge", "Becken hoch, oben kurz halten.",
   ["Rückenlage, Füße hüftbreit aufgestellt.", "Gesäß anspannen und Becken hochdrücken, bis Knie, Hüfte und Schultern eine Linie bilden.", "Oben 1 Sekunde halten, langsam absenken."],
   "Nicht ins Hohlkreuz drücken, die Kraft kommt aus dem Gesäß.",
   A(P(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(85, 90), a2=(85, 90)), P(x=110, b=-62, l1=(115, 5), l2=(115, 5), a1=(80, 88), a2=(80, 88)), per=2.4))
ex("tibraise", "Tibialis Raise", "Rücken an die Wand, Fußspitzen hochziehen.",
   ["Mit dem Rücken an eine Wand lehnen, Füße ca. 30 cm vor der Wand.", "Fersen bleiben am Boden, Fußspitzen so weit wie möglich hochziehen.", "Langsam wieder absenken."],
   "Stärkt den Schienbeinmuskel. Sehr wirksam gegen Shin Splints.",
   A(P(x=100, b=192, l1=(18, 18), l2=(18, 18), a1=(0, 0), a2=(0, 0), ft=0), P(x=100, b=192, l1=(18, 18), l2=(18, 18), a1=(0, 0), a2=(0, 0), ft=42), p=[{"wall": 84}], per=1.6))
ex("calfraise", "Einbeiniges Wadenheben", "Langsam runter, ganz hoch.",
   ["Mit dem Vorfuß auf eine Stufe stellen, anderes Bein anwinkeln.", "Ganz auf die Zehenspitzen hochdrücken.", "Langsam (3 Sekunden) absenken, bis die Ferse unter der Stufe ist."],
   "Mit einer Hand an der Wand festhalten. Gut für Achillessehne und Schienbein.",
   A(P(l1=(0, 0), l2=(-5, -85), a1=(30, 40), a2=(0, 0), ft=18), P(l1=(0, 0), l2=(-5, -85), a1=(30, 40), a2=(0, 0), ft=-40, lift=8), p=[{"r": [92, 118, 34, 10]}], an=118, per=2.2))
ex("balance", "Einbeinstand", "Knie leicht gebeugt, Knie nicht nach innen.",
   ["Auf einem Bein stehen, Knie leicht gebeugt.", "Anderes Bein leicht anheben, Arme locker.", "Ruhig halten. Schwerer: Augen schließen."],
   "Trainiert Knie- und Sprunggelenksstabilität, wichtig für Landungen im Volleyball.",
   A(P(l1=(5, -6), l2=(45, -50), a1=(25, 25), a2=(25, 25)), P(l1=(6, -7), l2=(50, -45), a1=(20, 20), a2=(30, 30), b=176), per=3))
ex("skater", "Skater Jumps", "Seitlich springen, auf einem Bein stabil landen.",
   ["Auf einem Bein leicht in die Knie gehen.", "Kräftig zur Seite abspringen und auf dem anderen Bein landen.", "Landung kurz halten, dann zurückspringen."],
   "Knie bleibt bei der Landung über dem Fuß. Trainiert seitliche Schnelligkeit.",
   A(P(f=1, x=75, b=168, l1=(12, -8), l2=(-30, -55), a1=(140, 150), a2=(-40, -30)), P(f=1, x=125, b=192, l1=(30, 55), l2=(-12, 8), a1=(40, 30), a2=(-140, -150)), per=1.2))
ex("shuffle", "Seitliches Shuffle", "Tief bleiben, schnelle kleine Schritte.",
   ["Leicht in die Knie, Gewicht auf dem Vorfuß.", "Schnelle Seitwärtsschritte, Füße kreuzen nicht.", "Nach ein paar Schritten Richtung wechseln."],
   "Wie die Abwehrbewegung im Volleyball: tief und schnell.",
   A(P(f=1, x=85, l1=(25, -10), l2=(-25, 10), a1=(30, 60), a2=(-30, -60)), P(f=1, x=115, l1=(15, -5), l2=(-15, 5), a1=(30, 60), a2=(-30, -60)), per=0.8))
ex("broadjump", "Standweitsprung", "Weit springen, stabil landen.",
   ["Hüftbreit stehen, Arme nach hinten schwingen, in die Knie gehen.", "Explosiv nach vorn-oben springen.", "Weich in der Hocke landen und stabil halten."],
   "Erst landen und stabilisieren, dann zurückgehen.",
   A(P(x=60, b=140, l1=(80, -20), l2=(80, -20), a1=(-50, -40), a2=(-50, -40)), P(x=140, b=150, l1=(85, -15), l2=(85, -15), a1=(95, 95), a2=(95, 95)), per=1.6))
ex("boxjump", "Box Jump", "Explosiv hoch, leise landen, runtersteigen.",
   ["Vor die Box stellen, Arme nach hinten, in die Knie.", "Explosiv auf die Box springen.", "Leise in der Hocke landen, aufrichten und runtersteigen (nicht springen)."],
   "Niedrige Box wählen. Technik vor Höhe.",
   A(P(x=85, b=142, l1=(82, -20), l2=(82, -20), a1=(-50, -40), a2=(-50, -40)), P(x=145, b=150, l1=(85, -18), l2=(85, -18), a1=(95, 95), a2=(95, 95), lift=28), p=[{"r": [128, 100, 46, 28]}], per=1.6))
ex("lateralbound", "Seitliche Sprünge", "Seitlich abspringen, auf einem Bein halten.",
   ["Auf einem Bein stehen, leicht in die Knie.", "Weit zur Seite springen und auf dem anderen Bein landen.", "2 Sekunden stabil halten, dann zurück."],
   "Landung leise, Knie über dem Fuß.",
   A(P(f=1, x=70, b=168, l1=(12, -8), l2=(-30, -55), a1=(140, 150), a2=(-40, -30)), P(f=1, x=130, b=192, l1=(30, 55), l2=(-12, 8), a1=(40, 30), a2=(-140, -150)), per=1.5))
ex("sprint", "Sprint", "Laufband oder Halle, kurz und schnell.",
   ["Kurz und mit voller Geschwindigkeit laufen.", "Arme kräftig mitschwingen.", "In der Pause locker gehen."],
   "Vorher gut aufwärmen.",
   A(P(b=165, l1=(70, -20), l2=(-35, -100), a1=(-50, 40), a2=(50, 120), lift=3), P(b=165, l1=(-35, -100), l2=(70, -20), a1=(50, 120), a2=(-50, 40), lift=3), per=0.5))
ex("zone2", "Ausdauer locker", "Tempo, bei dem du noch sprechen kannst.",
   ["Laufen, Rad oder Crosstrainer.", "Gleichmäßiges, lockeres Tempo.", "Du solltest dich noch in ganzen Sätzen unterhalten können."],
   "Verbrennt Fett und stärkt die Ausdauer, ohne zu ermüden.",
   A(P(b=172, l1=(40, -20), l2=(-20, -60), a1=(-30, 70), a2=(30, 110), lift=2), P(b=172, l1=(-20, -60), l2=(40, -20), a1=(30, 110), a2=(-30, 70), lift=2), per=0.8))

# ---------------- Oberkörper / Haltung (Boden) ----------------
ex("liegestuetz", "Liegestütz", "Körper gerade, Ellbogen ca. 45° vom Körper.",
   ["Hände etwas breiter als schulterbreit, Körper in einer Linie.", "Brust kontrolliert bis knapp über den Boden senken.", "Kraftvoll hochdrücken. Zu schwer? Knie aufstellen."],
   "Bauch und Gesäß fest, Hüfte nicht durchhängen lassen.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(b=97, l1=(-83, -83), l2=(-83, -83), a1=(-55, 5), a2=(-55, 5)), per=2.2))
ex("plank", "Unterarmstütz", "Bauch und Gesäß fest, kein Hohlkreuz.",
   ["Unterarme unter den Schultern, Beine lang.", "Körper bildet eine gerade Linie von Kopf bis Ferse.", "Ruhig atmen und halten."],
   "Becken leicht einrollen, damit kein Hohlkreuz entsteht.",
   A(P(b=100, l1=(-80, -80), l2=(-80, -80), a1=(0, 90), a2=(0, 90)), P(b=101, l1=(-80, -80), l2=(-80, -80), a1=(0, 90), a2=(0, 90)), per=3))
ex("sideplank", "Seitstütz", "Hüfte oben, Körper gerade.",
   ["Seitlich auf den Unterarm, Ellbogen unter der Schulter.", "Hüfte anheben, Körper in einer Linie.", "Oberen Arm zur Decke strecken und halten. Seite wechseln."],
   "Hüfte nicht absinken lassen.",
   A(P(b=103, l1=(-78, -78), l2=(-78, -78), a1=(0, 90), a2=(180, 180)), P(b=106, l1=(-76, -76), l2=(-76, -76), a1=(0, 90), a2=(180, 180)), per=3))
ex("shouldertaps", "Plank mit Schultertippen", "Hüfte ruhig halten.",
   ["Hoher Stütz, Hände unter den Schultern, Füße etwas breiter.", "Eine Hand tippt die gegenüberliegende Schulter.", "Abwechseln, ohne dass die Hüfte wackelt."],
   "Langsam ist besser als schnell.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(**PLANK | dict(a1=(125, -120), a2=(0, 0))), per=1.4))
ex("mountainclimber", "Mountain Climber", "Hüfte tief, Knie zügig, Füße leise aufsetzen.",
   ["Hoher Stütz, Hände unter den Schultern.", "Abwechselnd die Knie zügig Richtung Brust ziehen.", "Hüfte bleibt auf Schulterhöhe."],
   "Schultern über den Händen halten.",
   A(P(**PLANK | dict(l1=(-76, -76), l2=(35, -70), a1=(0, 0), a2=(0, 0))), P(**PLANK | dict(l1=(35, -70), l2=(-76, -76), a1=(0, 0), a2=(0, 0))), per=0.7))
ex("burpees", "Burpees", "Eigenes Tempo, sauber vor schnell.",
   ["Aus dem Stand in die Hocke, Hände auf den Boden.", "Füße nach hinten in den Stütz springen.", "Füße zurück zu den Händen und mit Strecksprung hoch."],
   "Leichtere Variante: ohne Sprung, Füße nacheinander nach hinten.",
   A(P(**STAND | dict(a1=(170, 175), a2=(170, 175), lift=10)), P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), per=1.6))
ex("deadbug", "Dead Bug", "Unterer Rücken bleibt am Boden.",
   ["Rückenlage, Arme zur Decke, Beine im 90°-Winkel angehoben.", "Einen Arm nach hinten und das gegenüberliegende Bein nach vorn strecken.", "Zurück zur Mitte, dann Seite wechseln."],
   "Unterer Rücken bleibt fest am Boden. Wichtig gegen Hohlkreuz.",
   A(P(x=105, b=-90, l1=(180, 90), l2=(180, 90), a1=(180, 180), a2=(180, 180)), P(x=105, b=-90, l1=(180, 90), l2=(100, 100), a1=(-100, -98), a2=(180, 180)), per=2.6))
ex("superman", "Superman", "Arme und Beine leicht anheben, Blick zum Boden.",
   ["Bauchlage, Arme nach vorn gestreckt.", "Arme, Brust und Beine gleichzeitig leicht anheben.", "1–2 Sekunden halten, langsam ablegen."],
   "Blick bleibt zum Boden, Nacken lang.",
   A(P(x=95, b=90, l1=(-90, -90), l2=(-90, -90), a1=(92, 90), a2=(92, 90)), P(x=95, b=97, l1=(-100, -100), l2=(-100, -100), a1=(108, 108), a2=(108, 108)), per=2.2))
ex("pronetyw", "Y-T-W in Bauchlage", "Daumen nach oben, Schulterblätter nach hinten-unten.",
   ["Bauchlage, Stirn auf einem Handtuch.", "Arme in Y-Form anheben, dann T-Form, dann W-Form (Ellbogen gebeugt).", "Jede Position kurz halten, Schulterblätter zusammen und nach unten."],
   "Kleine, langsame Bewegungen. Stärkt die Schulterstabilisatoren gegen Impingement.",
   A(P(x=95, b=90, l1=(-90, -90), l2=(-90, -90), a1=(95, 95), a2=(95, 95)), P(x=95, b=93, l1=(-90, -90), l2=(-90, -90), a1=(125, 125), a2=(125, 125)), per=2.2))
ex("extrot", "Außenrotation in Seitlage", "Ellbogen am Körper, langsam drehen.",
   ["Auf die Seite legen, oberer Ellbogen 90° gebeugt am Körper (Handtuch dazwischen).", "Unterarm langsam nach oben drehen, Ellbogen bleibt am Körper.", "Langsam zurück. Wasserflasche als Gewicht optional."],
   "Kleine Bewegung, kein Schwung. Stärkt die Rotatorenmanschette.",
   A(P(x=110, b=-90, l1=(80, 95), l2=(80, 95), a1=(90, 0), a2=(-60, -90)), P(x=110, b=-90, l1=(80, 95), l2=(80, 95), a1=(90, 175), a2=(-60, -90)), per=2.2))
ex("chintuck", "Chin Tucks", "Kinn gerade nach hinten ziehen, kurz halten.",
   ["Aufrecht sitzen oder stehen, Blick geradeaus.", "Kinn waagrecht nach hinten schieben (Doppelkinn).", "3–5 Sekunden halten, lösen."],
   "Nicht nach unten nicken. Wirkt direkt gegen den Geiernacken.",
   A(P(**STAND | dict(h=6)), P(**STAND | dict(h=-3)), per=2.4))
ex("wallangel", "Wall Angels", "Rücken und Arme an der Wand nach oben schieben.",
   ["Mit Rücken, Kopf und Gesäß an die Wand lehnen.", "Arme in U-Form an die Wand, Ellbogen auf Schulterhöhe.", "Arme langsam nach oben schieben und zurück, ohne die Wand zu verlassen."],
   "Unterer Rücken bleibt nah an der Wand. Gegen Rundrücken und Geiernacken.",
   A(P(f=1, l1=(6, 6), l2=(-6, -6), a1=(90, 180), a2=(-90, -180)), P(f=1, l1=(6, 6), l2=(-6, -6), a1=(155, 172), a2=(-155, -172)), per=2.6))

# ---------------- Klimmzugstange ----------------
ex("klimmzug", "Klimmzug", "Brust zur Stange, Schultern weg von den Ohren.",
   ["Stange schulterbreit greifen, Arme gestreckt hängen.", "Schulterblätter nach unten ziehen, dann Brust Richtung Stange ziehen.", "Langsam ganz ablassen. Zu schwer? Mit Theraband unter den Knien oder nur langsam ablassen (negativ)."],
   "Nicht schwingen. Bei Schulterschmerzen auslassen.",
   A(P(l1=(15, -75), l2=(15, -75), a1=(180, 180), a2=(180, 180)), P(l1=(30, -80), l2=(30, -80), a1=(25, 175), a2=(25, 175)), p=["bar"], an="bar", per=2.6))
ex("scappull", "Schulterblatt-Klimmzug", "Arme gestreckt, nur Schulterblätter bewegen.",
   ["An der Stange hängen, Arme gestreckt.", "Nur die Schulterblätter nach unten ziehen, der Körper hebt sich ein paar Zentimeter.", "Langsam lösen."],
   "Arme bleiben gestreckt. Perfekt zur Schulterstabilisierung.",
   A(P(l1=(15, -75), l2=(15, -75), a1=(180, 180), a2=(180, 180), h=-2), P(l1=(15, -75), l2=(15, -75), a1=(176, 176), a2=(176, 176), h=2), p=["bar"], an="bar", per=2))
ex("deadhang", "Hängen an der Stange", "Locker hängen, ruhig atmen.",
   ["Stange schulterbreit greifen.", "Füße vom Boden nehmen und locker hängen.", "Ruhig atmen, Schultern leicht aktiv halten."],
   "Dehnt die Schulter. Bei Schmerzen sofort aufhören.",
   A(P(l1=(15, -70), l2=(15, -70), a1=(180, 180), a2=(180, 180), b=178), P(l1=(15, -70), l2=(15, -70), a1=(180, 180), a2=(180, 180), b=182), p=["bar"], an="bar", per=3))
ex("hangknee", "Knieheben hängend", "Kontrolliert, nicht schwingen.",
   ["An der Stange hängen, Schultern aktiv.", "Knie Richtung Brust ziehen.", "Langsam absenken, ohne zu schwingen."],
   "Stärkt den unteren Bauch, hilft gegen Hohlkreuz.",
   A(P(l1=(10, -60), l2=(10, -60), a1=(180, 180), a2=(180, 180)), P(l1=(105, 0), l2=(105, 0), a1=(180, 180), a2=(180, 180), b=176), p=["bar"], an="bar", per=2.2))

# ---------------- TRX ----------------
ex("trxrow", "TRX Rudern", "Körper gerade, Brust zu den Griffen.",
   ["Griffe fassen, nach hinten lehnen, Arme gestreckt, Körper gerade.", "Brust zu den Griffen ziehen, Schulterblätter zusammen.", "Langsam wieder ablassen. Schwerer: Füße weiter nach vorn."],
   "Hüfte nicht durchhängen lassen. Gegen Rundrücken.",
   A(P(x=100, b=218, l1=(38, 38), l2=(38, 38), a1=(142, 142), a2=(142, 142)), P(x=100, b=200, l1=(26, 26), l2=(26, 26), a1=(-15, 135), a2=(-15, 135)), p=[{"trx": 175}], per=2.4))
ex("trxy", "TRX Y-Raise", "Arme gestreckt, Daumen nach oben.",
   ["Griffe fassen, leicht nach hinten lehnen, Arme gestreckt nach vorn.", "Arme in Y-Form über den Kopf führen, Körper kommt nach vorn.", "Langsam zurück."],
   "Kleine Neigung reicht. Stärkt die untere Schulterblattmuskulatur.",
   A(P(x=100, b=212, l1=(32, 32), l2=(32, 32), a1=(145, 145), a2=(145, 145)), P(x=100, b=198, l1=(22, 22), l2=(22, 22), a1=(178, 178), a2=(178, 178)), p=[{"trx": 165}], per=2.4))
ex("trxfacepull", "TRX Face Pull", "Ellbogen hoch, Hände Richtung Stirn.",
   ["Griffe fassen, nach hinten lehnen.", "Griffe Richtung Stirn ziehen, Ellbogen hoch und weit.", "Kurz halten, langsam zurück."],
   "Daumen zeigen nach hinten. Sehr gut für Schulter und Haltung.",
   A(P(x=100, b=214, l1=(34, 34), l2=(34, 34), a1=(145, 145), a2=(145, 145)), P(x=100, b=200, l1=(24, 24), l2=(24, 24), a1=(125, -150), a2=(125, -150)), p=[{"trx": 175}], per=2.4))
ex("trxpistol", "TRX Einbeinige Kniebeuge", "Griffe nur zur Unterstützung.",
   ["Griffe fassen, auf einem Bein stehen, anderes Bein nach vorn.", "Langsam auf einem Bein in die Kniebeuge, Griffe helfen beim Gleichgewicht.", "Über die Ferse hochdrücken. Seite wechseln."],
   "Knie bleibt über dem Fuß. Stärkt Kniestabilität und Sprungkraft.",
   A(P(x=95, l1=(0, 0), l2=(55, 55), a1=(110, 110), a2=(110, 110)), P(x=88, b=150, l1=(92, -28), l2=(95, 95), a1=(105, 105), a2=(105, 105)), p=[{"trx": 185}], per=2.6))
ex("trxcurl", "TRX Beinbeuger", "Becken oben halten, Fersen ziehen.",
   ["Rückenlage, Fersen in den Schlaufen, Becken anheben.", "Fersen zum Gesäß ziehen, Becken bleibt oben.", "Langsam strecken."],
   "Stärkt die hintere Oberschenkelmuskulatur, schützt die Knie.",
   A(P(x=95, b=-80, l1=(98, 98), l2=(98, 98), a1=(80, 88), a2=(80, 88)), P(x=95, b=-62, l1=(150, 40), l2=(150, 40), a1=(80, 88), a2=(80, 88)), p=[{"trxf": 170}], per=2.4))

# ---------------- Theraband ----------------
ex("bander", "Außenrotation mit Theraband", "Ellbogen am Körper, Unterarm nach außen.",
   ["Band an einer Türklinke auf Ellbogenhöhe befestigen, seitlich hinstellen.", "Ellbogen 90° gebeugt am Körper (Handtuch dazwischen).", "Unterarm langsam nach außen drehen, langsam zurück. Seite wechseln."],
   "Kein Schwung, Schulter bleibt unten. Kernübung gegen Impingement.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), a1=(8, -60), a2=(0, 0)), P(f=1, l1=(5, 5), l2=(-5, -5), a1=(8, 75), a2=(0, 0)), p=[{"tband": [30, 88]}], per=2.2))
ex("pullapart", "Band Pull-Aparts", "Arme gestreckt, Schulterblätter zusammen.",
   ["Theraband schulterbreit greifen, Arme gestreckt vor der Brust.", "Band auseinanderziehen, bis es die Brust berührt.", "Langsam zurück."],
   "Schultern unten lassen. Stärkt den oberen Rücken.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), a1=(75, 75), a2=(-75, -75)), P(f=1, l1=(5, 5), l2=(-5, -5), a1=(95, 95), a2=(-95, -95)), p=["band"], per=2.2))
ex("bandfacepull", "Face Pull mit Theraband", "Ellbogen hoch, Hände zur Stirn.",
   ["Band auf Kopfhöhe befestigen (z. B. Klimmzugstange), Enden greifen.", "Hände Richtung Stirn ziehen, Ellbogen hoch und weit.", "Kurz halten, langsam zurück."],
   "Daumen zeigen nach hinten. Für Haltung und Schulter.",
   A(P(x=90, l1=(12, -5), l2=(-10, -5), a1=(115, 115), a2=(115, 115)), P(x=90, l1=(12, -5), l2=(-10, -5), a1=(110, -150), a2=(110, -150)), p=[{"tband": [180, 40], "both": 1}], per=2.4))
ex("monsterwalk", "Monster Walk", "Band über den Knien, Knie drücken nach außen.",
   ["Theraband als Schlaufe über den Knien, leicht in die Knie gehen.", "Kleine Schritte seitwärts, Band bleibt gespannt.", "Gleich viele Schritte in beide Richtungen."],
   "Knie drücken nach außen. Stärkt die seitliche Hüfte für stabile Knie.",
   A(P(f=1, x=90, l1=(18, -8), l2=(-14, 8), a1=(15, 60), a2=(-15, -60)), P(f=1, x=110, l1=(14, -8), l2=(-18, 8), a1=(15, 60), a2=(-15, -60)), p=[{"loop": 1}], per=1.2))

# ---------------- Gym ----------------
ex("cardio", "Rad oder Crosstrainer", "Locker warm werden.",
   ["Rad oder Crosstrainer locker einstellen.", "Gleichmäßiges Tempo, du kommst leicht ins Schwitzen.", "Puls langsam steigern."],
   "Nicht zu schnell starten.",
   A(P(x=85, y=72, b=165, l1=(95, -20), l2=(30, 20), a1=(110, 100), a2=(110, 100)), P(x=85, y=72, b=165, l1=(30, 20), l2=(95, -20), a1=(110, 100), a2=(110, 100)), p=[{"r": [72, 74, 26, 6]}, {"l": [85, 80, 95, 128]}, {"c": [112, 112, 14]}, {"l": [128, 60, 135, 90]}], an="none", per=1))
ex("rudern", "Rudergerät", "Beine, dann Rücken, dann Arme.",
   ["Füße festschnallen, Griff fassen.", "Erst Beine strecken, dann leicht zurücklehnen, dann Griff zum Bauch ziehen.", "In umgekehrter Reihenfolge zurück."],
   "Rücken gerade, nicht rund ziehen.",
   A(P(x=95, y=108, b=158, l1=(140, 25), l2=(140, 25), a1=(100, 95), a2=(100, 95)), P(x=60, y=108, b=195, l1=(92, 92), l2=(92, 92), a1=(-25, 115), a2=(-25, 115)), p=[{"l": [20, 118, 190, 118]}, {"r": [150, 100, 8, 18]}], an="none", per=2.2))
ex("gobletsquat", "Goblet Squat", "Kurzhantel vor der Brust, tief und kontrolliert.",
   ["Kurzhantel senkrecht vor der Brust halten.", "Tief in die Kniebeuge, Ellbogen zwischen den Knien.", "Über die ganze Fußsohle hochdrücken."],
   "Brust aufrecht, Knie über den Zehen.",
   A(P(**STAND | dict(a1=(15, 150), a2=(15, 150))), P(x=92, b=150, l1=(88, -22), l2=(88, -22), a1=(35, 160), a2=(35, 160)), p=["db"], per=2.4))
ex("rdl", "Rumänisches Kreuzheben", "Hüfte nach hinten, Rücken gerade.",
   ["Hanteln vor den Oberschenkeln, Knie leicht gebeugt.", "Hüfte nach hinten schieben, Oberkörper neigt sich, Hanteln gleiten an den Beinen entlang.", "Wenn die Rückseite der Beine spannt: Hüfte nach vorn, aufrichten."],
   "Rücken bleibt gerade. Stärkt hintere Kette gegen Hohlkreuz.",
   A(P(**STAND | dict(l1=(4, -4), l2=(4, -4))), P(x=88, b=105, l1=(14, -4), l2=(14, -4), a1=(2, 0), a2=(2, 0)), p=["db"], per=2.6))
ex("bulgarian", "Bulgarian Split Squat", "Hinterer Fuß auf Bank oder Stuhl, Knie stabil.",
   ["Hinteren Fuß auf eine Bank oder einen Stuhl legen.", "Senkrecht nach unten gehen, bis das hintere Knie fast den Boden berührt.", "Über die vordere Ferse hochdrücken. Seite wechseln."],
   "Vorderes Knie bleibt über dem Fuß.",
   A(P(x=105, l1=(20, -12), l2=(-22, -118), a1=(0, 0), a2=(0, 0)), P(x=103, b=172, l1=(78, -5), l2=(-6, -112), a1=(0, 0), a2=(0, 0)), p=[{"r": [42, 98, 34, 30]}], per=2.6))
ex("legcurl", "Beinbeuger-Maschine", "Langsam ablassen.",
   ["Bauchlage an der Maschine, Polster über den Fersen.", "Fersen zum Gesäß ziehen.", "Langsam (3 Sekunden) zurück."],
   "Hüfte bleibt auf dem Polster.",
   A(P(x=95, y=86, b=90, l1=(-90, -90), l2=(-90, -90), a1=(10, 90), a2=(10, 90)), P(x=95, y=86, b=90, l1=(-90, 172), l2=(-90, 172), a1=(10, 90), a2=(10, 90)), p=[{"r": [40, 92, 120, 8]}, {"l": [100, 100, 100, 128]}], an="none", per=2.2))
ex("calfraisegym", "Wadenheben mit Gewicht", "Volle Bewegung, oben kurz halten.",
   ["Mit dem Vorfuß auf eine Stufe, Hanteln in den Händen.", "Ganz auf die Zehenspitzen hochdrücken.", "Langsam absenken, Ferse unter Stufenhöhe."],
   "Langsam ablassen bringt am meisten.",
   A(P(l1=(0, 0), l2=(0, 0), a1=(0, 0), a2=(0, 0), ft=18), P(l1=(0, 0), l2=(0, 0), a1=(0, 0), a2=(0, 0), ft=-40, lift=8), p=[{"r": [92, 118, 34, 10]}, "db"], an=118, per=2.2))
ex("pallof", "Pallof Press", "Kabel seitlich, Arme strecken, nicht mitdrehen.",
   ["Seitlich zum Kabelzug (oder Theraband) stellen, Griff vor der Brust.", "Arme langsam nach vorn strecken, Rumpf dreht nicht mit.", "2 Sekunden halten, zurück. Seite wechseln."],
   "Bauch fest. Trainiert Rumpfstabilität.",
   A(P(l1=(10, -5), l2=(-10, -5), a1=(30, 120), a2=(30, 120)), P(l1=(10, -5), l2=(-10, -5), a1=(92, 92), a2=(92, 92)), p=[{"cable": [25, 80]}], per=2.6))
ex("facepull", "Face Pulls", "Seil zur Stirn, Ellbogen hoch, Daumen nach hinten.",
   ["Kabelzug auf Kopfhöhe, Seil mit beiden Händen greifen.", "Seil Richtung Stirn ziehen, Ellbogen hoch und weit.", "Kurz halten, langsam zurück."],
   "Leichtes Gewicht. Eine der besten Übungen für gesunde Schultern.",
   A(P(x=90, l1=(12, -5), l2=(-10, -5), a1=(115, 115), a2=(115, 115)), P(x=90, l1=(12, -5), l2=(-10, -5), a1=(110, -150), a2=(110, -150)), p=[{"cable": [185, 40]}], per=2.4))
ex("latpull", "Latzug", "Zur oberen Brust ziehen, Schultern unten.",
   ["Stange etwas breiter als schulterbreit greifen, Knie unter dem Polster.", "Stange zur oberen Brust ziehen, leicht zurücklehnen.", "Langsam nach oben führen."],
   "Nicht hinter den Kopf ziehen.",
   A(P(x=95, y=86, b=184, l1=(90, 0), l2=(90, 0), a1=(178, 180), a2=(178, 180)), P(x=95, y=86, b=192, l1=(90, 0), l2=(90, 0), a1=(-10, 168), a2=(-10, 168)), p=[{"r": [80, 88, 30, 6]}, {"l": [95, 94, 95, 128]}, {"l": [75, 6, 125, 6]}], an="none", per=2.4))
ex("row", "Rudern am Kabel", "Brust raus, Schulterblätter zusammen.",
   ["Aufrecht sitzen, Griff mit gestreckten Armen.", "Griff zum Bauch ziehen, Schulterblätter zusammen.", "Langsam zurück, Rücken bleibt gerade."],
   "Nicht mit dem Oberkörper schwingen.",
   A(P(x=70, y=106, b=172, l1=(85, 85), l2=(85, 85), a1=(95, 92), a2=(95, 92)), P(x=70, y=106, b=184, l1=(85, 85), l2=(85, 85), a1=(-40, 92), a2=(-40, 92)), p=[{"cable": [185, 100]}, {"r": [50, 108, 40, 20]}], an="none", per=2.4))
ex("dbbench", "Kurzhantel-Bankdrücken", "Neutraler Griff, Handflächen zueinander.",
   ["Rückenlage auf der Bank, Füße am Boden, Hanteln über der Brust.", "Hanteln kontrolliert seitlich zur Brust senken.", "Kraftvoll nach oben drücken."],
   "Neutraler Griff schont die Schulter.",
   A(P(x=115, y=90, b=-90, l1=(100, 5), l2=(100, 5), a1=(180, 180), a2=(180, 180)), P(x=115, y=90, b=-90, l1=(100, 5), l2=(100, 5), a1=(20, 175), a2=(20, 175)), p=[{"r": [55, 96, 80, 8]}, {"l": [70, 104, 70, 128]}, {"l": [120, 104, 120, 128]}, "db"], an="none", per=2.4))
ex("cableer", "Außenrotation am Kabel", "Ellbogen am Körper, langsam.",
   ["Seitlich zum Kabelzug, Griff auf Ellbogenhöhe.", "Ellbogen 90° gebeugt am Körper.", "Unterarm nach außen drehen, langsam zurück. Seite wechseln."],
   "Leichtes Gewicht, saubere Bewegung.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), a1=(8, -60), a2=(0, 0)), P(f=1, l1=(5, 5), l2=(-5, -5), a1=(8, 75), a2=(0, 0)), p=[{"cable": [25, 88]}], per=2.2))
ex("landmine", "Landmine Press", "Einarmig schräg nach oben drücken.",
   ["Ende der Langhantel auf Schulterhöhe halten, Schrittstellung.", "Schräg nach vorn-oben drücken, bis der Arm gestreckt ist.", "Langsam zurück. Seite wechseln."],
   "Schulterfreundliche Alternative zum Drücken über Kopf.",
   A(P(l1=(15, 0), l2=(-15, -5), a1=(10, 160), a2=(0, 0)), P(x=104, b=172, l1=(20, 0), l2=(-15, -5), a1=(140, 140), a2=(0, 0)), p=[{"land": [20, 128]}], per=2.4))
ex("farmer", "Farmer's Walk", "Schwer tragen, aufrecht gehen.",
   ["Schwere Hanteln seitlich greifen.", "Aufrecht mit kleinen Schritten gehen.", "Schultern nach hinten-unten, Bauch fest."],
   "Stärkt Griff, Rumpf und Haltung.",
   A(P(l1=(18, -5), l2=(-15, -10), a1=(0, 0), a2=(0, 0)), P(l1=(-15, -10), l2=(18, -5), a1=(0, 0), a2=(0, 0)), p=["db"], per=1))

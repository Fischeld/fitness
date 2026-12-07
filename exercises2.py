# Zusätzliche Übungen (Dezember 2026): Zuhause, Kettlebell (ab 26.12.), Gym
from exercises import E, P, A, STAND, PLANK, ex

def like(src, p=None, per=None, **pose):
    """Animation einer bestehenden Übung übernehmen, optional mit anderen Requisiten."""
    a = dict(E[src]["anim"])
    if p is not None: a["p"] = p
    if per is not None: a["per"] = per
    return a

QUAD = dict(x=80, b=100, l1=(0, -90), l2=(0, -90), a1=(0, 0), a2=(0, 0))
SUP = dict(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(85, 90), a2=(85, 90))  # Rückenlage, Beine aufgestellt
KNEEL = dict(l1=(0, -90), l2=(0, -90))  # Kniestand

# ================= Explosivkraft Sprung (Zuhause) =================
ex("tuckjump", "Reaktive Hocksprünge", "Knie zur Brust, landen und sofort wieder hoch.",
   ["Hüftbreit stehen, Arme bereit.", "Explosiv hochspringen und die Knie Richtung Brust ziehen.", "Auf dem Vorfuß landen und ohne Pause direkt in den nächsten Sprung."],
   "Kurzer, federnder Bodenkontakt, Fersen bleiben oben. Bei Schienbeinschmerzen Satz abbrechen.",
   A(P(x=94, b=150, l1=(80, -20), l2=(80, -20), a1=(-40, -30), a2=(-40, -30)), P(b=176, l1=(118, 8), l2=(118, 8), a1=(75, 110), a2=(75, 110), lift=20), per=1.0))
ex("splitjump", "Ausfallschritt-Sprung", "Im Sprung die Beine wechseln, tief landen.",
   ["Ausfallschritt-Position, beide Knie gebeugt.", "Explosiv hochspringen und in der Luft die Beine wechseln.", "Weich im Ausfallschritt landen, vorderes Knie über dem Fuß."],
   "Landung leise und kontrolliert. Trainiert einbeinige Sprungkraft für den Absprung.",
   A(P(x=96, b=178, l1=(80, -5), l2=(-25, -85), a1=(-30, 40), a2=(40, 110)), P(x=100, b=180, l1=(-20, -60), l2=(55, -5), a1=(40, 110), a2=(-30, 40), lift=16), per=1.1))
ex("blockjump", "Blocksprung", "Aus dem Stand hoch, Arme gestreckt über das Netz.",
   ["Hüftbreit stehen, Hände vor den Schultern wie beim Block.", "Kurz in die Knie und explosiv senkrecht hochspringen.", "Arme oben gestreckt nach vorn drücken, weich landen."],
   "Senkrecht springen, nicht nach vorn. Volleyball-Blockbewegung.",
   A(P(x=96, b=160, l1=(70, -25), l2=(70, -25), a1=(40, 170), a2=(40, 170)), P(l1=(0, 0), l2=(0, 0), a1=(172, 176), a2=(172, 176), lift=18, ft=-35), per=1.2))
ex("approachjump", "Anlaufsprung (Angriff)", "Arme weit nach hinten, dann explosiv hoch.",
   ["Zwei bis drei Schritte Anlauf (oder aus dem Stand), letzter Schritt lang.", "Arme weit nach hinten schwingen, tief absetzen.", "Beide Arme kraftvoll nach oben reißen und abspringen, Schlagarm oben."],
   "Ohne Ball: auf maximale Höhe konzentrieren. Weich auf beiden Beinen landen.",
   A(P(x=90, b=138, l1=(78, -25), l2=(60, -35), a1=(-70, -60), a2=(-70, -60)), P(x=110, b=186, l1=(10, -10), l2=(20, -30), a1=(172, -150), a2=(120, 140), lift=24), per=1.5))
ex("dropstick", "Landung halten (Drop and Stick)", "Vom Stuhl steigen, landen, 2 Sekunden stabil.",
   ["Auf eine stabile, niedrige Erhöhung stellen (Stufe, Hocker).", "Nach vorn heruntersteigen (nicht springen) und auf beiden Beinen landen.", "Sofort in der halben Kniebeuge stoppen und 2 Sekunden halten."],
   "Knie zeigen nach vorn, nicht nach innen. Bringt dem Körper sichere Landungen bei.",
   A(P(x=64, l1=(2, -2), l2=(2, -2), a1=(10, 20), a2=(10, 20), lift=28), P(x=112, b=150, l1=(80, -22), l2=(80, -22), a1=(80, 90), a2=(80, 90)), p=[{"r": [36, 100, 50, 28]}], per=1.8))
ex("lateralhop", "Seitliche Hops", "Füße zusammen, schnell über eine Linie.",
   ["Neben eine gedachte Linie stellen, Füße zusammen.", "Schnell und flach seitlich über die Linie hüpfen.", "Nur aus den Sprunggelenken, Oberkörper bleibt ruhig."],
   "Kurzer Bodenkontakt. Trainiert Sprunggelenke und schnelle Füße.",
   A(P(f=1, x=86, l1=(4, -4), l2=(-4, 4), a1=(20, 70), a2=(-20, -70)), P(f=1, x=114, l1=(4, -4), l2=(-4, 4), a1=(20, 70), a2=(-20, -70), lift=8), p=[{"l": [100, 124, 100, 132]}], per=0.6))
ex("singlepogo", "Einbeinige Pogo-Sprünge", "Kleine, schnelle Sprünge auf einem Bein.",
   ["Auf einem Bein stehen, Knie fast gestreckt.", "Klein und schnell nur aus dem Sprunggelenk springen.", "Nach der Zeit Bein wechseln."],
   "Erst wenn beidbeinige Pogos schmerzfrei gehen. Stärkt Achillessehne für den Absprung.",
   A(P(l1=(3, -3), l2=(-5, -85), a1=(15, 60), a2=(15, 60)), P(l1=(0, 0), l2=(-5, -85), a1=(15, 60), a2=(15, 60), lift=7, ft=-30), per=0.5))
ex("trxjump", "TRX Sprungkniebeuge", "Griffe festhalten, explosiv hoch, weich landen.",
   ["Griffe auf Brusthöhe halten, Arme leicht gebeugt.", "Tief in die Kniebeuge, dann explosiv hochspringen.", "Die Griffe helfen bei einer weichen, kontrollierten Landung."],
   "Gute Einsteiger-Variante für mehr Sprungkraft ohne Stoß auf die Knie.",
   A(P(x=96, b=150, l1=(82, -22), l2=(82, -22), a1=(100, 110), a2=(100, 110)), P(x=100, l1=(0, 0), l2=(0, 0), a1=(125, 140), a2=(125, 140), lift=14, ft=-35), p=[{"trx": 165}], per=1.2))

# ================= Explosivkraft Schulter / Arm (Zuhause) =================
ex("plyopush", "Explosiver Liegestütz", "Kraftvoll hochdrücken, Hände lösen sich kurz.",
   ["Liegestützposition, Körper gerade.", "Kontrolliert absenken.", "So explosiv hochdrücken, dass die Hände kurz abheben. Weich landen."],
   "Zu schwer? Auf den Knien oder mit Händen auf einer Erhöhung.",
   A(P(b=97, l1=(-83, -83), l2=(-83, -83), a1=(-55, 5), a2=(-55, 5)), P(b=112, l1=(-70, -70), l2=(-70, -70), a1=(10, 15), a2=(10, 15), lift=6), per=1.3))
ex("bandthrow", "Schlagarm mit Theraband", "Ausholen wie beim Angriff, schnell durchziehen.",
   ["Band hinter dir hoch befestigen (z. B. Klimmzugstange), Ende in die Schlaghand.", "Arm wie beim Angriffsschlag hinter den Kopf führen, Ellbogen hoch.", "Schnell nach vorn-unten durchziehen, langsam zurück. Seite wechseln."],
   "Leichtes Band, Tempo statt Kraft. Bei Schulterschmerzen auslassen.",
   A(P(l1=(15, 0), l2=(-15, -5), a1=(-160, 140), a2=(110, 120), b=184), P(x=104, l1=(18, 0), l2=(-15, -5), a1=(100, 95), a2=(20, 10), b=172), p=[{"tband": [25, 30]}], per=1.0))
ex("trxpowerrow", "TRX Explosives Rudern", "Schnell hochziehen, 3 Sekunden ablassen.",
   ["Griffe fassen, nach hinten lehnen, Körper gerade.", "Brust explosiv zu den Griffen ziehen.", "Langsam in 3 Sekunden zurück."],
   "Schnell nach oben, langsam nach unten. Kraft für Schlag und Block.",
   like("trxrow", per=1.5))
ex("klimmzugexp", "Explosiver Klimmzug", "So schnell wie möglich hoch, langsam runter.",
   ["Stange schulterbreit greifen, aus dem ruhigen Hang starten.", "Explosiv hochziehen, Brust Richtung Stange.", "Langsam (3 Sekunden) ganz ablassen."],
   "Lieber 3 schnelle als 6 langsame. Nicht schwingen.",
   like("klimmzug", per=1.8))

# ================= Schnelligkeit (Zuhause) =================
ex("quickfeet", "Schnelle Füße", "Winzige, blitzschnelle Schritte auf der Stelle.",
   ["Leicht in die Knie, Gewicht auf dem Vorfuß.", "So schnell wie möglich auf der Stelle trippeln.", "Arme locker mitbewegen."],
   "Füße nur knapp vom Boden. Trainiert Reaktion und Antritt.",
   A(P(f=1, l1=(8, -8), l2=(-6, 6), a1=(25, 80), a2=(-25, -80), lift=2), P(f=1, l1=(6, -6), l2=(-8, 8), a1=(25, 80), a2=(-25, -80), lift=4), per=0.3))
ex("askip", "A-Skips", "Knie hoch, kurzer kräftiger Bodenkontakt.",
   ["Aufrecht stehen.", "Rhythmisch hüpfen und abwechselnd ein Knie auf Hüfthöhe ziehen.", "Fuß aktiv unter den Körper zurück auf den Boden."],
   "Lauftechnik-Übung. Macht den ersten Schritt schneller.",
   A(P(b=178, l1=(90, -10), l2=(0, 0), a1=(-40, 60), a2=(45, 120), lift=5), P(b=178, l1=(0, 0), l2=(90, -10), a1=(45, 120), a2=(-40, 60), lift=5), per=0.7))
ex("wallsprint", "Wand-Sprint", "Hände an die Wand, Knie schnell nach vorn.",
   ["Hände auf Schulterhöhe an die Wand, schräge Körperlinie.", "Abwechselnd die Knie schnell nach vorn-oben ziehen.", "Hüfte bleibt gestreckt, Körper bleibt in Linie."],
   "Wie die Startphase eines Sprints. Schnell und kraftvoll.",
   A(P(x=96, b=140, l1=(-40, -40), l2=(55, -35), a1=(118, 108), a2=(118, 108)), P(x=96, b=140, l1=(55, -35), l2=(-40, -40), a1=(118, 108), a2=(118, 108)), p=[{"wall": 150}], per=0.5))
ex("sidelunge", "Seitlicher Ausfallschritt", "Hüfte nach hinten, anderes Bein gestreckt.",
   ["Breit stehen, Zehen zeigen nach vorn.", "Gewicht auf ein Bein verlagern, Hüfte nach hinten setzen, anderes Bein bleibt gestreckt.", "Kraftvoll zurück in die Mitte. Seiten abwechseln."],
   "Knie über dem Fuß. Trainiert seitliche Kraft für Abwehr und Block.",
   A(P(f=1, l1=(16, 16), l2=(-16, -16), a1=(10, 60), a2=(-10, -60)), P(f=1, x=86, b=176, l1=(48, 48), l2=(-35, 5), a1=(30, 100), a2=(-30, -100)), per=2.2))

# ================= BodyHealth Hüfte, Becken, Rücken =================
ex("birddog", "Bird Dog (Vierfüßler diagonal)", "Gegenüberliegenden Arm und Bein lang machen.",
   ["Vierfüßlerstand, Rücken gerade.", "Einen Arm nach vorn und das gegenüberliegende Bein nach hinten strecken.", "2 Sekunden halten, zurück, Seite wechseln."],
   "Becken bleibt waagrecht, kein Hohlkreuz. Stabilisiert die Lendenwirbelsäule.",
   A(P(**QUAD), P(**QUAD | dict(l2=(-92, -92), a1=(94, 94))), per=3))
ex("pelvictilt", "Beckenkippen", "Unteren Rücken sanft in den Boden drücken.",
   ["Rückenlage, Füße aufgestellt.", "Becken einrollen: unterer Rücken drückt in den Boden.", "Lösen und leicht ins Hohlkreuz, langsam wechseln."],
   "Kleine Bewegung. Lernt das Becken zu kontrollieren, hilft gegen Hohlkreuz.",
   A(P(**SUP), P(**SUP | dict(b=-84)), per=3))
ex("clamshell", "Clamshell mit Band", "Füße zusammen, oberes Knie öffnen.",
   ["Seitlage, Knie gebeugt, Band über den Knien.", "Füße bleiben zusammen, oberes Knie nach oben öffnen.", "Langsam schließen. Seite wechseln."],
   "Becken kippt nicht nach hinten. Stärkt die seitliche Hüfte für stabile Knie.",
   A(P(x=120, b=-90, l1=(140, 60), l2=(140, 60), a1=(-100, -100), a2=(-100, -100)), P(x=120, b=-90, l1=(168, 62), l2=(140, 60), a1=(-100, -100), a2=(-100, -100)), p=[{"loop": 1}], per=2.2))
ex("copenhagen", "Copenhagen Plank (Knie)", "Oberes Knie auf dem Stuhl, Hüfte heben.",
   ["Seitstütz, das obere Knie liegt auf einem Stuhl oder Sofa.", "Hüfte anheben, bis der Körper gerade ist.", "Halten. Seite wechseln."],
   "Stärkt die Adduktoren (Innenseite Oberschenkel). Schützt Leiste und Knie.",
   A(P(b=102, l1=(-78, -78), l2=(-90, -100), a1=(0, 90), a2=(180, 180)), P(b=106, l1=(-76, -76), l2=(-90, -100), a1=(0, 90), a2=(180, 180)), p=[{"r": [14, 100, 34, 28]}], per=3))
ex("hip9090", "90/90 Hüftwechsel", "Sitzend die Knie von Seite zu Seite drehen.",
   ["Auf den Boden setzen, beide Knie 90° gebeugt, zur selben Seite gelegt.", "Aufrecht bleiben und beide Knie langsam zur anderen Seite drehen.", "Hände hinter dir aufstützen, wenn nötig."],
   "Mobilisiert die Hüftrotation. Gut gegen enge Hüften und Hohlkreuz.",
   A(P(x=90, b=176, l1=(118, 15), l2=(118, 15), a1=(-25, -25), a2=(-25, -25)), P(x=90, b=176, l1=(92, 8), l2=(150, 30), a1=(-25, -25), a2=(-25, -25)), per=3.2))
ex("childpose", "Kindhaltung", "Gesäß zu den Fersen, Arme weit nach vorn.",
   ["Kniestand, Gesäß Richtung Fersen setzen.", "Oberkörper ablegen, Arme weit nach vorn strecken.", "Ruhig in den unteren Rücken atmen."],
   "Entspannt den unteren Rücken. Kopf darf schwer werden.",
   A(P(x=70, b=78, l1=(70, -90), l2=(70, -90), a1=(95, 92), a2=(95, 92)), P(x=72, b=82, l1=(72, -90), l2=(72, -90), a1=(97, 92), a2=(97, 92)), per=4))
ex("hamstretch", "Beinrückseite dehnen", "Ferse vorn auf die Stufe, Rücken gerade nach vorn.",
   ["Eine Ferse auf eine niedrige Erhöhung legen, Bein gestreckt.", "Mit geradem Rücken aus der Hüfte nach vorn neigen.", "Halten, bis die Oberschenkelrückseite zieht. Seite wechseln."],
   "Rücken nicht rund machen. Entlastet den unteren Rücken.",
   A(P(x=96, b=165, l1=(68, 68), l2=(0, 0), a1=(40, 40), a2=(40, 40)), P(x=96, b=140, l1=(68, 68), l2=(0, 0), a1=(30, 30), a2=(30, 30)), p=[{"r": [128, 114, 34, 14]}], per=4))
ex("bandrdl", "Hüftbeuge mit Theraband", "Hüfte nach hinten, Rücken gerade, Gesäß fest.",
   ["Mittig auf das Band stellen, Enden in den Händen.", "Hüfte nach hinten schieben, Oberkörper neigt sich mit geradem Rücken.", "Gesäß anspannen und aufrichten."],
   "Bewegung kommt aus der Hüfte. Stärkt Gesäß und Rücken gegen Hohlkreuz.",
   A(P(**STAND | dict(l1=(4, -4), l2=(4, -4))), P(x=88, b=105, l1=(14, -4), l2=(14, -4), a1=(2, 0), a2=(2, 0)), p=[{"tband": [100, 127], "both": 1}], per=2.6))
ex("sidelegraise", "Seitliches Beinheben", "Oberes Bein gestreckt anheben, Zehen nach vorn.",
   ["Seitlage, Beine gestreckt übereinander.", "Oberes Bein langsam anheben, Fußspitze zeigt nach vorn.", "Langsam senken. Seite wechseln."],
   "Nicht nach hinten kippen. Stärkt den mittleren Gesäßmuskel.",
   A(P(x=100, b=-90, l1=(90, 90), l2=(90, 90), a1=(-150, -150), a2=(0, 0)), P(x=100, b=-90, l1=(118, 118), l2=(90, 90), a1=(-150, -150), a2=(0, 0)), per=2.2))

# ================= BodyHealth Schulter, Nacken =================
ex("trxt", "TRX T-Raise", "Arme gestreckt seitlich öffnen.",
   ["Griffe fassen, leicht nach hinten lehnen, Arme nach vorn.", "Arme gestreckt seitlich zum T öffnen, Körper kommt nach vorn.", "Langsam zurück."],
   "Schulterblätter zusammen und nach unten. Stärkt hintere Schulter.",
   A(P(x=100, b=212, l1=(32, 32), l2=(32, 32), a1=(145, 145), a2=(145, 145)), P(x=100, b=198, l1=(22, 22), l2=(22, 22), a1=(112, 112), a2=(-120, -120)), p=[{"trx": 165}], per=2.4))
ex("scappush", "Schulterblatt-Liegestütz", "Arme gestreckt, nur Schulterblätter bewegen.",
   ["Hoher Stütz, Arme gestreckt.", "Schulterblätter zusammensinken lassen.", "Dann Boden wegdrücken, oberer Rücken wird rund."],
   "Kleine Bewegung. Stärkt den Sägezahnmuskel, wichtig gegen Impingement.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0), b=102)), P(**PLANK | dict(a1=(0, 0), a2=(0, 0), b=107)), per=2))
ex("bandscaption", "Scaption mit Theraband (leicht)", "Arme schräg nach vorn bis Schulterhöhe.",
   ["Auf das Band stellen, Enden greifen, Daumen zeigen nach oben.", "Arme gestreckt schräg nach vorn (V-Form) bis Schulterhöhe heben.", "Langsam senken."],
   "Nur bis Schulterhöhe, leichtes Band. Stärkt den Supraspinatus schonend.",
   A(P(**STAND | dict(a1=(15, 15), a2=(15, 15))), P(**STAND | dict(a1=(92, 92), a2=(92, 92))), p=[{"tband": [100, 127], "both": 1}], per=2.6))
ex("crossbody", "Schulter-Querdehnung", "Arm über die Brust ziehen, Schulter unten.",
   ["Einen Arm gestreckt vor die Brust führen.", "Mit der anderen Hand am Oberarm sanft heranziehen.", "Halten. Seite wechseln."],
   "Schulter nicht hochziehen. Dehnt die hintere Schulterkapsel.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), a1=(-80, -85), a2=(-30, 60)), P(f=1, l1=(5, 5), l2=(-5, -5), a1=(-90, -92), a2=(-35, 65)), per=3.5))
ex("neckstretch", "Nackendehnung seitlich", "Ohr zur Schulter, andere Schulter tief.",
   ["Aufrecht sitzen oder stehen.", "Kopf langsam zur Seite neigen, Ohr Richtung Schulter.", "Gegenüberliegende Schulter aktiv nach unten. Halten, Seite wechseln."],
   "Sanft, nicht ziehen. Löst den oberen Trapezmuskel.",
   A(P(f=1, l1=(5, 5), l2=(-5, -5), h=0), P(f=1, l1=(5, 5), l2=(-5, -5), h=-6), per=4))

# ================= BodyHealth Knie, Schienbein =================
ex("spanishsquat", "Spanish Squat mit Band", "Band hinter den Knien, Schienbeine senkrecht.",
   ["Band vor dir unten befestigen, Schlaufe hinter beide Knie.", "Nach hinten lehnen, bis das Band spannt.", "Mit senkrechten Schienbeinen tief setzen, halten oder langsam auf und ab."],
   "Sehr knieschonend, kräftigt die Patellasehne.",
   A(P(**STAND | dict(a1=(90, 90), a2=(90, 90))), P(x=88, b=172, l1=(85, 2), l2=(85, 2), a1=(95, 95), a2=(95, 95)), p=[{"kband": [170, 112]}], per=3))
ex("wallsit", "Wandsitzen", "Rücken an die Wand, Knie 90°.",
   ["Mit dem Rücken an die Wand lehnen.", "Herunterrutschen, bis die Knie etwa 90° gebeugt sind.", "Halten, ruhig atmen."],
   "Knie über den Fersen, nicht weiter vorn. Stärkt die Oberschenkel ohne Stoß.",
   A(P(x=72, b=180, l1=(90, 0), l2=(90, 0), a1=(10, 10), a2=(10, 10)), P(x=72, b=181, l1=(90, 0), l2=(90, 0), a1=(10, 10), a2=(10, 10)), p=[{"wall": 64}], per=3))
ex("stepdown", "Step-Down langsam", "Auf einem Bein langsam absenken, Ferse tippt.",
   ["Mit einem Fuß auf eine Stufe stellen, anderes Bein hängt vorn.", "Auf dem Standbein langsam (3 Sekunden) beugen, bis die Ferse den Boden tippt.", "Hochdrücken. Seite wechseln."],
   "Knie bleibt über dem Fuß, nicht nach innen. Kniestabilität für Landungen.",
   A(P(x=100, y=51, b=180, l1=(0, 0), l2=(25, 10), a1=(80, 85), a2=(80, 85)), P(x=94, y=60, b=165, l1=(40, -25), l2=(25, 5), a1=(90, 95), a2=(90, 95)), p=[{"r": [70, 100, 46, 28]}], an="none", per=3))
ex("nordic", "Nordic Curl", "Füße fixiert, langsam nach vorn kippen.",
   ["Kniestand, Fersen unter Sofa fixieren oder festhalten lassen.", "Körper gerade halten und so langsam wie möglich nach vorn sinken.", "Mit den Händen abfangen, mit Hilfe zurückdrücken."],
   "Nur so weit, wie du kontrolliert bleibst. Beste Übung gegen Zerrungen der Beinrückseite.",
   A(P(x=96, b=180, l1=(0, -90), l2=(0, -90), a1=(20, 60), a2=(20, 60)), P(x=110, b=138, l1=(-42, -90), l2=(-42, -90), a1=(60, 50), a2=(60, 50)), p=[{"r": [32, 118, 30, 10]}], per=3.2))
ex("heelwalk", "Fersengang", "Auf den Fersen gehen, Zehen hoch.",
   ["Aufrecht stehen, Fußspitzen hochziehen.", "Nur auf den Fersen kleine Schritte gehen.", "Zehen bleiben die ganze Zeit oben."],
   "Kräftigt den Schienbeinmuskel, beugt Shin Splints vor.",
   A(P(l1=(15, 15), l2=(-12, -12), a1=(-15, 30), a2=(15, 40), ft=40), P(l1=(-12, -12), l2=(15, 15), a1=(15, 40), a2=(-15, 30), ft=40), per=1))
ex("slrdl", "Einbeiniges Kreuzheben", "Auf einem Bein nach vorn kippen wie eine Waage.",
   ["Auf einem Bein stehen, Knie leicht gebeugt.", "Oberkörper nach vorn, anderes Bein gestreckt nach hinten, bis beides waagrecht ist.", "Aufrichten. Seite wechseln."],
   "Hüfte bleibt gerade, nicht aufdrehen. Balance, Gesäß und Kniestabilität.",
   A(P(**STAND | dict(l1=(3, -3), l2=(-5, -5))), P(x=96, b=95, l1=(8, -6), l2=(-88, -88), a1=(0, 0), a2=(0, 0)), per=2.8))
ex("soleusraise", "Wadenheben mit gebeugtem Knie", "Knie gebeugt lassen, ganz hoch, langsam runter.",
   ["Mit dem Vorfuß auf eine Stufe, Knie leicht gebeugt.", "Ganz auf die Zehenspitzen hochdrücken, Knie bleiben gebeugt.", "Langsam absenken."],
   "Trainiert den Schollenmuskel. Wichtig gegen Shin Splints und für Landungen.",
   A(P(l1=(25, -15), l2=(25, -15), a1=(30, 40), a2=(30, 40), ft=18), P(l1=(25, -15), l2=(25, -15), a1=(30, 40), a2=(30, 40), ft=-40, lift=8), p=[{"r": [92, 118, 34, 10]}], an=118, per=2.2))

# ================= Looks Bizeps, Brust, Arme =================
ex("trxbiceps", "TRX Bizeps-Curl", "Ellbogen bleiben oben, Hände zur Stirn.",
   ["Griffe mit Untergriff fassen, nach hinten lehnen, Arme gestreckt nach vorn-oben.", "Nur die Unterarme beugen und die Hände zur Stirn ziehen.", "Langsam strecken."],
   "Ellbogen bleiben auf gleicher Höhe. Schwerer: Füße weiter nach vorn.",
   A(P(x=100, b=212, l1=(32, 32), l2=(32, 32), a1=(142, 142), a2=(142, 142)), P(x=100, b=198, l1=(24, 24), l2=(24, 24), a1=(135, -150), a2=(135, -150)), p=[{"trx": 170}], per=2.4))
ex("bandcurl", "Bizeps-Curl mit Theraband", "Ellbogen am Körper, langsam ablassen.",
   ["Mittig auf das Band stellen, Enden mit Untergriff.", "Hände zu den Schultern beugen, Ellbogen bleiben am Körper.", "Langsam (3 Sekunden) ablassen."],
   "Kein Schwung aus dem Rücken.",
   A(P(**STAND | dict(a1=(3, 5), a2=(3, 5))), P(**STAND | dict(a1=(5, 165), a2=(5, 165))), p=[{"tband": [100, 127], "both": 1}], per=2.2))
ex("chinup", "Klimmzug Untergriff (Chin-up)", "Handflächen zu dir, Brust zur Stange.",
   ["Stange schulterbreit mit Untergriff fassen.", "Schulterblätter runter, dann hochziehen, bis das Kinn über der Stange ist.", "Langsam ganz ablassen."],
   "Trainiert Bizeps und Rücken zugleich. Nicht schwingen.",
   like("klimmzug"))
ex("trxpress", "TRX Brustdrücken", "Nach vorn lehnen, wie ein Liegestütz im Stehen.",
   ["Mit dem Rücken zum Anker, Griffe vor der Brust, nach vorn lehnen.", "Körper gerade, Brust zwischen die Hände senken.", "Kraftvoll zurückdrücken. Schwerer: Füße weiter nach hinten."],
   "Schultern weg von den Ohren, Bauch fest.",
   A(P(x=100, b=150, l1=(-30, -30), l2=(-30, -30), a1=(98, 98), a2=(98, 98)), P(x=104, b=138, l1=(-42, -42), l2=(-42, -42), a1=(-45, 100), a2=(-45, 100)), p=[{"trx": 40}], per=2.4))
ex("trxfly", "TRX Butterfly", "Arme leicht gebeugt weit öffnen und zusammenführen.",
   ["Mit dem Rücken zum Anker nach vorn lehnen, Arme vor der Brust.", "Arme mit leicht gebeugten Ellbogen weit öffnen, Brust sinkt nach vorn.", "Arme vor der Brust zusammenführen."],
   "Nur so tief, wie es angenehm dehnt. Nicht in die Schulter fallen.",
   A(P(x=100, b=150, l1=(-30, -30), l2=(-30, -30), a1=(98, 98), a2=(98, 98)), P(x=104, b=140, l1=(-40, -40), l2=(-40, -40), a1=(40, 70), a2=(150, 120)), p=[{"trx": 40}], per=2.6))
ex("declinepush", "Liegestütz mit erhöhten Füßen", "Füße auf dem Stuhl, Körper gerade.",
   ["Füße auf einen Stuhl, Hände etwas breiter als schulterbreit am Boden.", "Kontrolliert absenken.", "Kraftvoll hochdrücken."],
   "Trainiert die obere Brust. Hüfte nicht abknicken.",
   A(P(x=90, y=92, b=80, l1=(-100, -100), l2=(-100, -100), a1=(0, 0), a2=(0, 0)), P(x=88, y=97, b=74, l1=(-103, -103), l2=(-103, -103), a1=(-55, 5), a2=(-55, 5)), p=[{"r": [10, 84, 34, 44]}], an="none", per=2.2))
ex("diamondpush", "Enge Liegestütze", "Hände eng, Ellbogen nah am Körper.",
   ["Hände unter der Brust eng zusammen.", "Absenken, Ellbogen streifen am Körper entlang nach hinten.", "Hochdrücken. Zu schwer? Auf den Knien."],
   "Trizeps und innere Brust. Körper bleibt gerade.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(b=97, l1=(-83, -83), l2=(-83, -83), a1=(-40, 5), a2=(-40, 5)), per=2.2))
ex("trxtriceps", "TRX Trizeps-Strecken", "Ellbogen zeigen nach vorn, Arme strecken.",
   ["Mit dem Rücken zum Anker, Griffe über dem Kopf, nach vorn lehnen.", "Ellbogen beugen, Kopf sinkt zwischen die Hände.", "Arme kraftvoll strecken."],
   "Oberarme bleiben ruhig. Für straffe Arme.",
   A(P(x=100, b=152, l1=(-28, -28), l2=(-28, -28), a1=(150, 150), a2=(150, 150)), P(x=104, b=140, l1=(-40, -40), l2=(-40, -40), a1=(145, -130), a2=(145, -130)), p=[{"trx": 40}], per=2.2))
ex("bandpress", "Brustdrücken mit Theraband", "Band hinter dir, Arme nach vorn strecken.",
   ["Band hinter dir auf Brusthöhe befestigen, Schrittstellung.", "Hände von der Brust nach vorn drücken.", "Langsam zurück."],
   "Ellbogen etwa 45° vom Körper. Schulterfreundlich.",
   A(P(l1=(15, 0), l2=(-15, -5), a1=(-45, 100), a2=(-45, 100)), P(l1=(15, 0), l2=(-15, -5), a1=(92, 92), a2=(92, 92)), p=[{"tband": [25, 80], "both": 1}], per=2.2))

# ================= Looks Rücken, Schultern =================
ex("negklimmzug", "Negativer Klimmzug", "Oben starten, ganz langsam ablassen.",
   ["Mit Sprung oder Stuhl in die obere Position (Kinn über der Stange).", "In 4–5 Sekunden langsam ganz ablassen.", "Wieder hoch springen und wiederholen."],
   "Baut Kraft für den ersten echten Klimmzug auf.",
   A(E["klimmzug"]["anim"]["B"], E["klimmzug"]["anim"]["A"], p=["bar"], an="bar", per=4.5))
ex("bandlateral", "Seitheben mit Theraband", "Arme seitlich bis Schulterhöhe, nicht höher.",
   ["Mittig auf das Band stellen, Enden greifen.", "Arme leicht gebeugt seitlich bis Schulterhöhe heben.", "Langsam senken."],
   "Nur bis Schulterhöhe, Daumen leicht nach oben. Schulterschonend für breitere Schultern.",
   A(P(f=1, l1=(6, 6), l2=(-6, -6), a1=(10, 8), a2=(-10, -8)), P(f=1, l1=(6, 6), l2=(-6, -6), a1=(82, 86), a2=(-82, -86)), p=[{"tband": [100, 127], "both": 1}], per=2.4))
ex("trxwiderow", "TRX Rudern breit", "Ellbogen weit nach außen ziehen.",
   ["Griffe im Obergriff, nach hinten lehnen.", "Ellbogen breit nach außen ziehen, Hände Richtung Brust.", "Langsam zurück."],
   "Trainiert oberen Rücken und hintere Schulter.",
   A(P(x=100, b=218, l1=(38, 38), l2=(38, 38), a1=(142, 142), a2=(142, 142)), P(x=100, b=200, l1=(26, 26), l2=(26, 26), a1=(-60, 130), a2=(-60, 130)), p=[{"trx": 175}], per=2.4))

# ================= Looks Bauch, Core =================
ex("hanglegraise", "Beinheben hängend", "Beine gestreckt nach vorn heben.",
   ["An der Stange hängen, Schultern aktiv.", "Beine gestreckt nach vorn heben, so hoch es kontrolliert geht.", "Langsam absenken, nicht schwingen."],
   "Schwerer als Knieheben. Für einen sichtbaren unteren Bauch.",
   A(P(l1=(10, 10), l2=(10, 10), a1=(180, 180), a2=(180, 180)), P(l1=(92, 92), l2=(92, 92), a1=(180, 180), a2=(180, 180), b=175), p=["bar"], an="bar", per=2.4))
ex("trxknee", "TRX Knee Tuck", "Füße in den Schlaufen, Knie zur Brust.",
   ["Füße in die Schlaufen, hoher Stütz.", "Beide Knie zur Brust ziehen, Hüfte bleibt tief.", "Langsam strecken."],
   "Schultern über den Händen. Bauch und Schulterstabilität.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(b=112, l1=(45, -80), l2=(45, -80), a1=(5, 5), a2=(5, 5)), p=[{"trxf": 20}], per=2))
ex("trxpike", "TRX Pike", "Hüfte hoch zum Dach, Beine gestreckt.",
   ["Füße in den Schlaufen, hoher Stütz.", "Beine gestreckt lassen und die Hüfte nach oben ziehen.", "Langsam zurück in den Stütz."],
   "Fortgeschritten. Rücken nicht durchhängen lassen.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(x=108, b=40, l1=(-45, -45), l2=(-45, -45), a1=(0, 0), a2=(0, 0)), p=[{"trxf": 30}], per=2.4))
ex("hollow", "Hollow Hold", "Rücken am Boden, Arme und Beine lang und tief.",
   ["Rückenlage, unteren Rücken in den Boden drücken.", "Schultern, Arme und gestreckte Beine leicht anheben.", "Halten. Leichter: Knie anwinkeln."],
   "Unterer Rücken bleibt am Boden. Turner-Grundlage für einen starken Bauch.",
   A(P(x=100, b=-80, l1=(100, 100), l2=(100, 100), a1=(-100, -100), a2=(-100, -100)), P(x=100, b=-78, l1=(102, 102), l2=(102, 102), a1=(-102, -102), a2=(-102, -102)), per=3))
ex("russiantwist", "Russian Twist", "Leicht zurücklehnen, Oberkörper von Seite zu Seite drehen.",
   ["Sitzen, Knie gebeugt, Oberkörper leicht zurück, Rücken gerade.", "Hände zusammen vor der Brust.", "Oberkörper abwechselnd nach links und rechts drehen."],
   "Bewegung aus dem Brustkorb, nicht nur die Arme. Schwerer: Füße anheben.",
   A(P(x=100, b=-155, l1=(120, 70), l2=(120, 70), a1=(110, 150), a2=(110, 150)), P(x=100, b=-155, l1=(120, 70), l2=(120, 70), a1=(60, 120), a2=(60, 120)), per=1.4))
ex("bicycle", "Fahrrad-Crunch", "Ellbogen zum gegenüberliegenden Knie.",
   ["Rückenlage, Hände locker am Kopf, Schultern leicht angehoben.", "Ein Knie zur Brust, anderes Bein strecken.", "Oberkörper zum angezogenen Knie drehen, Seiten wechseln."],
   "Langsam und kontrolliert. Nicht am Kopf ziehen.",
   A(P(x=100, b=-75, l1=(150, 80), l2=(100, 100), a1=(-150, 60), a2=(-150, 60)), P(x=100, b=-75, l1=(100, 100), l2=(150, 80), a1=(-150, 60), a2=(-150, 60)), per=1.4))
ex("reversecrunch", "Reverse Crunch", "Becken einrollen, Knie zur Brust.",
   ["Rückenlage, Beine angewinkelt angehoben, Arme neben dem Körper.", "Becken vom Boden einrollen, Knie zur Brust.", "Langsam ablegen."],
   "Kein Schwung. Trainiert den unteren Bauch.",
   A(P(x=105, b=-90, l1=(150, 90), l2=(150, 90), a1=(-90, -90), a2=(-90, -90)), P(x=105, b=-78, l1=(175, 115), l2=(175, 115), a1=(-90, -90), a2=(-90, -90)), per=2.2))
ex("trxrollout", "TRX Rollout", "Arme nach vorn-oben, Körper bleibt gerade.",
   ["Griffe fassen, Gesicht zum Anker, nach vorn lehnen, Arme gestreckt.", "Arme gestreckt nach vorn-oben führen, Körper sinkt nach vorn.", "Mit festem Bauch zurückziehen."],
   "Kein Hohlkreuz. Nur so weit, wie der Rücken gerade bleibt.",
   A(P(x=96, b=158, l1=(-22, -22), l2=(-22, -22), a1=(100, 100), a2=(100, 100)), P(x=104, b=130, l1=(-50, -50), l2=(-50, -50), a1=(158, 158), a2=(158, 158)), p=[{"trx": 150}], per=2.6))
ex("plankjack", "Plank Jacks", "Im Stütz die Füße auf und zu springen.",
   ["Hoher Stütz, Hände unter den Schultern.", "Füße auseinander und wieder zusammen springen.", "Hüfte bleibt ruhig auf Schulterhöhe."],
   "Kondition plus Core. Leichter: Füße abwechselnd seitlich setzen.",
   A(P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), P(**PLANK | dict(a1=(0, 0), a2=(0, 0), b=102, lift=3)), per=0.6))
ex("bearcrawl", "Bärengang", "Knie knapp über dem Boden, kleine Schritte.",
   ["Vierfüßlerstand, Knie heben ein paar Zentimeter ab.", "Diagonal Hand und Fuß gleichzeitig kleine Schritte vor setzen.", "Rücken flach wie ein Tisch."],
   "Ganzkörper und Kondition. Knie bleiben tief.",
   A(P(x=82, b=96, l1=(25, -72), l2=(-10, -86), a1=(10, 0), a2=(-8, 0)), P(x=86, b=96, l1=(-10, -86), l2=(25, -72), a1=(-8, 0), a2=(10, 0)), per=0.9))

# ================= Looks Beine, Po =================
ex("trxlunge", "TRX Ausfallschritt", "Hinterer Fuß in der Schlaufe, vorne tief.",
   ["Einen Fuß hinten in die Schlaufe legen.", "Vorderes Bein beugen, hinteres Knie sinkt Richtung Boden.", "Über die vordere Ferse hochdrücken. Seite wechseln."],
   "Vorderes Knie über dem Fuß. Po und Oberschenkel.",
   A(P(x=105, l1=(20, -12), l2=(-40, -100), a1=(0, 0), a2=(0, 0)), P(x=103, b=172, l1=(78, -5), l2=(-30, -112), a1=(0, 0), a2=(0, 0)), p=[{"trxb": 30}], per=2.6))
ex("hipthrustbw", "Hip Thrust am Sofa", "Schultern auf dem Sofa, Becken hoch.",
   ["Schulterblätter an die Sofakante, Füße hüftbreit aufgestellt.", "Gesäß anspannen und Becken hochdrücken, bis der Oberkörper waagrecht ist.", "Oben 2 Sekunden halten, langsam senken. Schwerer: einbeinig."],
   "Kinn leicht zur Brust, kein Hohlkreuz. Beste Übung für den Po.",
   A(P(x=96, y=108, b=-122, l1=(118, 10), l2=(118, 10), a1=(-100, -100), a2=(-100, -100)), P(x=100, y=90, b=-92, l1=(90, 2), l2=(90, 2), a1=(-100, -100), a2=(-100, -100)), p=[{"r": [22, 92, 42, 36]}], an="none", per=2.4))
ex("bandsquat", "Kniebeuge mit Band", "Band über den Knien, Knie drücken nach außen.",
   ["Band als Schlaufe knapp über die Knie.", "Kniebeuge, Knie drücken aktiv gegen das Band.", "Hochdrücken und oben das Gesäß anspannen."],
   "Trainiert Po und stabile Knie gleichzeitig.",
   like("kniebeuge", p=[{"loop": 1}]))
ex("curtsy", "Curtsy Lunge", "Bein schräg hinter das Standbein setzen.",
   ["Aufrecht stehen, Hände an der Hüfte.", "Ein Bein schräg hinter das andere setzen und tief gehen.", "Zurück in den Stand. Seiten abwechseln."],
   "Vorderes Knie bleibt über dem Fuß. Für den seitlichen Po.",
   like("reverselunge"))
ex("stepup", "Step-up auf den Stuhl", "Ganzer Fuß auf den Stuhl, über die Ferse hoch.",
   ["Einen Fuß komplett auf einen stabilen Stuhl oder eine Stufe.", "Über die Ferse hochdrücken, bis das Bein gestreckt ist.", "Langsam zurück. Seite wechseln."],
   "Nicht mit dem hinteren Bein abstoßen. Beine, Po und Kniestabilität.",
   A(P(x=90, y=80, b=176, l1=(88, -2), l2=(-12, -12), a1=(5, 5), a2=(5, 5)), P(x=114, y=55, b=180, l1=(0, 0), l2=(90, 0), a1=(-20, 20), a2=(20, 40)), p=[{"r": [100, 104, 56, 24]}], an="none", per=2.4))

# ================= Kettlebell (ab 26.12.) =================
ex("kbswing", "Kettlebell Swing", "Kraft aus der Hüfte, Arme sind nur Seile.",
   ["Füße schulterbreit, Kettlebell vor dir, Hüfte nach hinten, Rücken gerade.", "Kettlebell zwischen den Beinen nach hinten schwingen.", "Hüfte explosiv nach vorn strecken, Kettlebell schwingt bis Brusthöhe."],
   "Kein Kniebeugen-Swing, sondern Hüftbeuge. Oben Po und Bauch fest. Explosive Hüfte für den Sprung.",
   A(P(x=90, b=112, l1=(18, -10), l2=(18, -10), a1=(-20, -25), a2=(-20, -25)), P(l1=(2, -2), l2=(2, -2), a1=(92, 92), a2=(92, 92)), p=["kb"], per=1.3))
ex("kbgoblet", "Kettlebell Goblet Squat", "Kettlebell vor der Brust, tief und aufrecht.",
   ["Kettlebell an den Griffen vor der Brust halten.", "Tief in die Kniebeuge, Ellbogen zwischen den Knien.", "Über die ganze Fußsohle hochdrücken."],
   "Brust aufrecht, Knie folgen den Zehen.",
   like("gobletsquat", p=["kb"]))
ex("kbdeadlift", "Kettlebell Kreuzheben", "Rücken gerade, aus der Hüfte aufrichten.",
   ["Kettlebell zwischen den Füßen, Hüfte nach hinten, Griff fassen.", "Rücken gerade, Bauch fest, aufrichten.", "Kontrolliert wieder absetzen."],
   "Rücken bleibt gerade. Stärkt Rücken und Po, gut gegen Hohlkreuz.",
   A(P(**STAND | dict(l1=(3, -3), l2=(3, -3))), P(x=90, b=118, l1=(42, -18), l2=(42, -18), a1=(2, 0), a2=(2, 0)), p=["kb"], per=2.6))
ex("kbrow", "Kettlebell Rudern einarmig", "Ellbogen zur Hüfte ziehen, Rücken gerade.",
   ["Schrittstellung, eine Hand auf dem Knie oder Stuhl, Oberkörper vorgeneigt.", "Kettlebell mit dem Ellbogen Richtung Hüfte ziehen.", "Langsam ablassen. Seite wechseln."],
   "Schulter nicht zum Ohr ziehen. Rücken und Haltung.",
   A(P(x=96, b=112, l1=(25, -5), l2=(-18, -18), a1=(0, 0), a2=(40, 40)), P(x=96, b=112, l1=(25, -5), l2=(-18, -18), a1=(-140, 0), a2=(40, 40)), p=["kb"], per=2.4))
ex("kbfloorpress", "Kettlebell Bodendrücken", "Rückenlage, Ellbogen tippen den Boden.",
   ["Rückenlage, Knie aufgestellt, Kettlebell in einer oder beiden Händen über der Brust.", "Langsam senken, bis die Oberarme den Boden berühren.", "Kraftvoll hochdrücken."],
   "Der Boden begrenzt die Bewegung, das schont die Schulter.",
   A(P(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(180, 180), a2=(180, 180)), P(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(5, 180), a2=(5, 180)), p=["kb"], per=2.2))
ex("kbclean", "Kettlebell Clean", "Aus der Hüfte in die Ablage an der Schulter.",
   ["Kettlebell zwischen den Beinen, Hüfte nach hinten.", "Hüfte explosiv strecken, Kettlebell eng am Körper nach oben führen.", "Weich an der Schulter ablegen (Ellbogen unten), wieder absenken. Seite wechseln."],
   "Kettlebell dreht sich um die Hand, sie schlägt nicht aufs Handgelenk. Explosivkraft.",
   A(P(x=90, b=112, l1=(18, -10), l2=(18, -10), a1=(-20, -25), a2=(30, 30)), P(l1=(2, -2), l2=(2, -2), a1=(15, 162), a2=(10, 10)), p=["kb"], per=1.6))
ex("kbhalo", "Kettlebell Halo", "Kettlebell eng um den Kopf kreisen.",
   ["Kettlebell verkehrt herum am Griff vor der Brust halten.", "Eng um den Kopf führen, Ellbogen nah am Kopf.", "Richtung wechseln. Bauch fest, kein Hohlkreuz."],
   "Leichtes Gewicht. Mobilisiert die Schulter und stärkt den oberen Rücken.",
   A(P(f=1, l1=(6, 6), l2=(-6, -6), a1=(40, 170), a2=(-40, -170)), P(f=1, l1=(6, 6), l2=(-6, -6), a1=(150, -150), a2=(-150, 150)), p=["kb"], per=2.4))
ex("kbtgu", "Turkish Get-up (Teil 1)", "Arm senkrecht, Blick zur Kettlebell, auf den Ellbogen.",
   ["Rückenlage, Kettlebell mit gestrecktem Arm senkrecht über der Schulter.", "Gleiches Knie aufgestellt, über den anderen Ellbogen zur Hand hochrollen.", "Langsam zurück. Seite wechseln."],
   "Arm bleibt senkrecht, Blick auf die Kettlebell. Sehr gut für Schulterstabilität.",
   A(P(x=110, b=-90, l1=(140, 12), l2=(90, 90), a1=(180, 180), a2=(-120, -120)), P(x=110, b=-140, l1=(140, 12), l2=(90, 90), a1=(178, 178), a2=(-20, -20)), p=["kb"], per=3.2))
ex("kbsuitcase", "Suitcase Carry", "Kettlebell einseitig tragen, gerade bleiben.",
   ["Kettlebell in einer Hand seitlich tragen.", "Aufrecht gehen, nicht zur Seite kippen.", "Nach der Hälfte der Zeit Hand wechseln."],
   "Rumpf hält gegen. Stärkt die seitliche Bauch- und Rückenmuskulatur.",
   A(P(l1=(18, -5), l2=(-15, -10), a1=(0, 0), a2=(-15, 30)), P(l1=(-15, -10), l2=(18, -5), a1=(0, 0), a2=(15, 40)), p=["kb"], per=1))
ex("kbbottomsup", "Bottoms-up Press halbkniend", "Kettlebell kopfüber halten, langsam drücken.",
   ["Halber Kniestand, Kettlebell kopfüber (Boden nach oben) an der Schulter.", "Fest greifen und langsam schräg nach oben drücken.", "Langsam zurück. Seite wechseln."],
   "Sehr leicht wählen. Zwingt die Rotatorenmanschette zu arbeiten, schonend für die Schulter.",
   A(P(x=95, b=180, l1=(80, 0), l2=(-15, -88), a1=(10, 165), a2=(20, 20)), P(x=95, b=180, l1=(80, 0), l2=(-15, -88), a1=(165, 172), a2=(20, 20)), p=["kb"], per=2.8))
ex("kbcurl", "Kettlebell Curl", "Ellbogen am Körper, langsam ablassen.",
   ["Kettlebell am Griff, Arm gestreckt.", "Zur Schulter beugen, Ellbogen bleibt am Körper.", "Langsam ablassen. Seite wechseln."],
   "Kein Schwung aus dem Rücken.",
   like("bandcurl", p=["kb"]))
ex("kbslrdl", "Einbeiniges Kreuzheben mit Kettlebell", "Wie eine Waage nach vorn, Rücken gerade.",
   ["Kettlebell in der Hand gegenüber dem Standbein.", "Oberkörper nach vorn, freies Bein nach hinten strecken.", "Aufrichten. Seite wechseln."],
   "Hüfte bleibt gerade. Po, Balance und Kniestabilität.",
   like("slrdl", p=["kb"]))
ex("kblunge", "Ausfallschritt rückwärts mit Kettlebell", "Kettlebell vor der Brust, hinteres Knie tief.",
   ["Kettlebell vor der Brust halten.", "Großer Schritt nach hinten, hinteres Knie Richtung Boden.", "Über die vordere Ferse hochdrücken. Seiten abwechseln."],
   "Oberkörper aufrecht. Beine und Po.",
   A(P(**STAND | dict(a1=(15, 150), a2=(15, 150))), P(x=96, b=180, l1=(85, -2), l2=(-25, -88), a1=(15, 150), a2=(15, 150)), p=["kb"], per=2.4))
ex("kbrussian", "Russian Twist mit Kettlebell", "Kettlebell von Seite zu Seite.",
   ["Sitzen, Knie gebeugt, leicht zurücklehnen, Kettlebell vor der Brust.", "Oberkörper nach links und rechts drehen.", "Rücken bleibt gerade."],
   "Leichtes Gewicht, langsam. Seitliche Bauchmuskeln.",
   like("russiantwist", p=["kb"]))
ex("kbpullover", "Kettlebell Pullover", "Arme lang hinter den Kopf, Rippen unten.",
   ["Rückenlage, Knie aufgestellt, Kettlebell mit beiden Händen über der Brust.", "Arme fast gestreckt langsam hinter den Kopf senken.", "Zurück über die Brust ziehen."],
   "Rippen bleiben unten, kein Hohlkreuz. Brust, Rücken und Schultermobilität.",
   A(P(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(180, 180), a2=(180, 180)), P(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(-110, -105), a2=(-110, -105)), p=["kb"], per=2.8))
ex("kbwindmill", "Kettlebell Windmill", "Arm oben senkrecht, seitlich nach unten neigen.",
   ["Kettlebell mit gestrecktem Arm über dem Kopf, Füße leicht gedreht.", "Hüfte zur Seite schieben, Oberkörper neigt sich, freie Hand gleitet am Bein nach unten.", "Langsam aufrichten. Seite wechseln."],
   "Blick zur Kettlebell, Arm bleibt senkrecht. Schulterstabilität und Hüftmobilität.",
   A(P(f=1, l1=(14, 14), l2=(-14, -14), a1=(176, 178), a2=(-10, -8)), P(f=1, x=106, b=215, l1=(14, 14), l2=(-14, -14), a1=(178, 180), a2=(-20, -20)), p=["kb"], per=3.2))
ex("kbcalf", "Wadenheben mit Kettlebell", "Einbeinig, langsam runter, ganz hoch.",
   ["Kettlebell in einer Hand, mit dem Vorfuß auf einer Stufe.", "Auf einem Bein ganz hochdrücken.", "Langsam absenken. Seite wechseln."],
   "Kräftigt Wade und Achillessehne. Gut gegen Shin Splints.",
   A(P(l1=(0, 0), l2=(-5, -85), a1=(0, 0), a2=(30, 40), ft=18), P(l1=(0, 0), l2=(-5, -85), a1=(0, 0), a2=(30, 40), ft=-40, lift=8), p=[{"r": [92, 118, 34, 10]}, "kb"], an=118, per=2.2))
ex("kbcossack", "Cossack Squat mit Kettlebell", "Breit stehen, tief zu einer Seite.",
   ["Sehr breit stehen, Kettlebell vor der Brust.", "Zu einer Seite tief setzen, anderes Bein gestreckt, Zehen hoch.", "Zur anderen Seite wechseln."],
   "Nur so tief, wie es angenehm geht. Hüftmobilität und Adduktoren.",
   A(P(f=1, l1=(22, 22), l2=(-22, -22), a1=(-15, 150), a2=(15, -150)), P(f=1, x=84, b=172, l1=(58, 58), l2=(-50, 0), a1=(-10, 160), a2=(20, -160)), p=["kb"], per=2.8))
ex("kbstepup", "Step-up mit Kettlebell", "Ganzer Fuß auf die Stufe, Kettlebells seitlich.",
   ["Kettlebell in einer oder beiden Händen, Fuß auf Stuhl oder Stufe.", "Über die Ferse hochdrücken, bis das Bein gestreckt ist.", "Langsam zurück. Seite wechseln."],
   "Nicht mit dem hinteren Bein abstoßen.",
   A(P(x=90, y=80, b=176, l1=(88, -2), l2=(-12, -12), a1=(2, 2), a2=(2, 2)), P(x=114, y=55, b=180, l1=(0, 0), l2=(90, 0), a1=(2, 2), a2=(2, 2)), p=[{"r": [100, 104, 56, 24]}, "kb"], an="none", per=2.4))

# ================= Gym =================
ex("backsquat", "Kniebeuge mit Langhantel", "Stange auf dem oberen Rücken, tief und aufrecht.",
   ["Stange im Rack auf den oberen Rücken legen, Hände breit.", "Hüfte nach hinten-unten, so tief es sauber geht.", "Kraftvoll über die ganze Fußsohle hochdrücken."],
   "Schweres Gewicht, das es zuhause nicht gibt. Sicherheitsablagen einstellen.",
   A(P(**STAND | dict(a1=(-40, 160), a2=(-40, 160))), P(x=92, b=145, l1=(85, -22), l2=(85, -22), a1=(-55, 170), a2=(-55, 170)), p=["bbneck"], per=2.6))
ex("jumpsquatdb", "Sprungkniebeuge mit Kurzhanteln", "Leichte Hanteln, maximal hoch springen.",
   ["Leichte Kurzhanteln seitlich halten.", "Kurz in die halbe Kniebeuge, explosiv hochspringen.", "Weich landen und neu ansetzen."],
   "Leicht wählen (10–20 % Körpergewicht). Sprungkraft mit Zusatzlast.",
   A(P(x=94, b=150, l1=(80, -20), l2=(80, -20), a1=(10, 10), a2=(10, 10)), P(l1=(0, 0), l2=(0, 0), a1=(0, 0), a2=(0, 0), lift=16, ft=-35), p=["db"], per=1.2))
ex("depthjump", "Niedersprung (Depth Jump)", "Von der Stufe fallen lassen, sofort hoch springen.",
   ["Auf eine niedrige Box oder stabile Stufe (30–40 cm) stellen.", "Nach vorn herunterfallen lassen und beidbeinig landen.", "Ohne Pause sofort so hoch wie möglich springen."],
   "Echtes Plyometrie-Training: so kurzer Bodenkontakt wie möglich, wie von einer heißen Herdplatte. Wenige Wiederholungen, volle Pause.",
   A(P(x=60, l1=(2, -2), l2=(2, -2), a1=(10, 20), a2=(10, 20), lift=28), P(x=130, l1=(0, 0), l2=(0, 0), a1=(172, 176), a2=(172, 176), lift=22, ft=-35), p=[{"r": [36, 100, 46, 28]}], per=1.6))
ex("hipthrust", "Hip Thrust mit Langhantel", "Schultern auf der Bank, Stange auf der Hüfte.",
   ["Schulterblätter an die Bank, Langhantel gepolstert auf der Hüfte.", "Becken hochdrücken, bis der Oberkörper waagrecht ist.", "Oben 1 Sekunde halten, kontrolliert senken."],
   "Kinn zur Brust, kein Hohlkreuz. Stärkste Übung für Po und Sprungkraft.",
   A(P(x=96, y=108, b=-122, l1=(118, 10), l2=(118, 10), a1=(10, 10), a2=(10, 10)), P(x=100, y=90, b=-92, l1=(90, 2), l2=(90, 2), a1=(30, 30), a2=(30, 30)), p=[{"r": [22, 92, 42, 36]}, "bbhip"], an="none", per=2.4))
ex("legpress", "Beinpresse", "Füße schulterbreit, Knie nicht ganz durchstrecken.",
   ["Rücken fest an die Lehne, Füße schulterbreit auf der Platte.", "Platte kontrolliert zu dir lassen, bis die Knie etwa 90° gebeugt sind.", "Kraftvoll wegdrücken, Knie oben leicht gebeugt."],
   "Unterer Rücken bleibt an der Lehne. Viel Last ohne Balance.",
   A(P(x=80, y=100, b=-140, l1=(158, 70), l2=(158, 70), a1=(-20, 10), a2=(-20, 10)), P(x=80, y=100, b=-140, l1=(130, 130), l2=(130, 130), a1=(-20, 10), a2=(-20, 10)), p=[{"l": [40, 70, 80, 106]}], an="none", per=2.4))
ex("seatedcalf", "Wadenheben sitzend", "Knie unter dem Polster, langsam runter.",
   ["An die Maschine setzen, Polster auf den Oberschenkeln, Vorfuß auf der Stufe.", "Fersen so hoch wie möglich drücken.", "Langsam (3 Sekunden) tief absenken."],
   "Trainiert den Schollenmuskel schwer. Wichtig gegen Shin Splints.",
   A(P(x=90, b=180, l1=(90, 0), l2=(90, 0), a1=(20, 70), a2=(20, 70), ft=18), P(x=90, b=180, l1=(90, 0), l2=(90, 0), a1=(20, 70), a2=(20, 70), ft=-35, lift=6), p=[{"r": [100, 80, 30, 8]}, {"r": [62, 104, 34, 8]}], per=2.2))
ex("tibweighted", "Tibialis Raise mit Gewicht", "Gewicht auf den Füßen, Zehen hochziehen.",
   ["Auf eine Bank setzen, Gewicht (Scheibe oder Tib-Bar) über den Vorfüßen.", "Fußspitzen so hoch wie möglich ziehen.", "Langsam absenken."],
   "Mehr Last als zuhause. Sehr wirksam gegen Shin Splints.",
   like("tibraise"))
ex("trapdl", "Kreuzheben mit Trap Bar", "Hüfte und Knie gleichzeitig strecken.",
   ["In die Trap Bar stellen, Griffe seitlich fassen, Rücken gerade.", "Hüfte und Knie gleichzeitig strecken, aufrichten.", "Kontrolliert absetzen."],
   "Rücken gerade, Stange nah am Körper. Schwere Kraft für Sprung und Haltung.",
   A(P(x=90, b=125, l1=(55, -25), l2=(55, -25), a1=(0, 0), a2=(0, 0)), P(**STAND | dict(l1=(2, -2), l2=(2, -2))), p=["plate"], per=2.6))
ex("benchpress", "Bankdrücken Langhantel", "Schulterblätter zusammen, Stange zur unteren Brust.",
   ["Rückenlage, Augen unter der Stange, Schulterblätter zusammen.", "Stange kontrolliert zur unteren Brust senken.", "Kraftvoll nach oben drücken."],
   "Ellbogen etwa 45°, nicht 90°. Mit Partner oder Ablagen sichern.",
   A(P(x=115, y=90, b=-90, l1=(100, 5), l2=(100, 5), a1=(180, 180), a2=(180, 180)), P(x=115, y=90, b=-90, l1=(100, 5), l2=(100, 5), a1=(20, 175), a2=(20, 175)), p=[{"r": [55, 96, 80, 8]}, {"l": [70, 104, 70, 128]}, {"l": [120, 104, 120, 128]}, "plate"], an="none", per=2.4))
ex("inclinedb", "Schrägbankdrücken Kurzhantel", "Bank 30°, Hanteln über die obere Brust.",
   ["Bank auf etwa 30° stellen, Hanteln über der oberen Brust.", "Langsam seitlich zur Brust senken.", "Nach oben drücken."],
   "Neutraler Griff schont die Schulter. Obere Brust.",
   A(P(x=105, y=96, b=-120, l1=(100, 5), l2=(100, 5), a1=(150, 150), a2=(150, 150)), P(x=105, y=96, b=-120, l1=(100, 5), l2=(100, 5), a1=(0, 150), a2=(0, 150)), p=[{"l": [60, 70, 105, 100]}, {"l": [90, 100, 90, 128]}, "db"], an="none", per=2.4))
ex("cablefly", "Kabel-Butterfly", "Arme leicht gebeugt vor der Brust zusammen.",
   ["Zwischen zwei Kabelzüge stellen, Griffe auf Schulterhöhe.", "Arme mit leicht gebeugten Ellbogen vor der Brust zusammenführen.", "Langsam öffnen, bis die Brust dehnt."],
   "Nicht zu weit nach hinten öffnen. Formt die Brust.",
   A(P(f=1, l1=(8, 8), l2=(-8, -8), a1=(100, 95), a2=(-100, -95)), P(f=1, l1=(8, 8), l2=(-8, -8), a1=(-10, -40), a2=(10, 40)), p=["cab2"], per=2.4))
ex("ezcurl", "SZ-Curl", "Ellbogen am Körper, ohne Schwung.",
   ["SZ-Stange schulterbreit greifen.", "Zu den Schultern beugen, Ellbogen bleiben am Körper.", "Langsam ablassen."],
   "Kontrolliert ablassen bringt am meisten.",
   like("bandcurl", p=["plate"]))
ex("hammercurl", "Hammer-Curl", "Daumen zeigen nach oben.",
   ["Kurzhanteln seitlich, Daumen nach oben.", "Abwechselnd oder gleichzeitig zur Schulter beugen.", "Langsam ablassen."],
   "Für den Oberarm und starke Unterarme.",
   like("bandcurl", p=["db"]))
ex("tricepspush", "Trizepsdrücken am Kabel", "Oberarme am Körper, nur Unterarme bewegen.",
   ["Am oberen Kabelzug Seil oder Stange greifen.", "Ellbogen am Körper, Unterarme nach unten strecken.", "Langsam zurück bis 90°."],
   "Oberkörper ruhig. Straffe Rückseite der Arme.",
   A(P(x=96, b=172, l1=(6, -4), l2=(-6, -4), a1=(5, 150), a2=(5, 150)), P(x=96, b=172, l1=(6, -4), l2=(-6, -4), a1=(5, 5), a2=(5, 5)), p=[{"cable": [140, 16]}], per=2.2))
ex("chestrow", "Brustgestütztes Rudern", "Brust auf der Schrägbank, Ellbogen nach hinten.",
   ["Mit der Brust auf eine Schrägbank legen, Hanteln hängen.", "Ellbogen nach hinten ziehen, Schulterblätter zusammen.", "Langsam ablassen."],
   "Kein Schwung möglich, der Rücken arbeitet sauber. Für Haltung und V-Form.",
   A(P(x=80, y=86, b=130, l1=(-5, -5), l2=(-5, -5), a1=(0, 0), a2=(0, 0)), P(x=80, y=86, b=130, l1=(-5, -5), l2=(-5, -5), a1=(-120, 0), a2=(-120, 0)), p=[{"l": [80, 100, 130, 50]}, {"l": [100, 80, 100, 128]}, "db"], an="none", per=2.4))
ex("lateralraise", "Seitheben Kurzhantel", "Bis Schulterhöhe, Daumen leicht nach oben.",
   ["Leichte Kurzhanteln seitlich halten.", "Arme leicht gebeugt seitlich bis Schulterhöhe heben.", "Langsam senken."],
   "Nicht über Schulterhöhe, leicht wählen. Breitere Schultern ohne Impingement-Risiko.",
   A(P(f=1, l1=(6, 6), l2=(-6, -6), a1=(10, 8), a2=(-10, -8)), P(f=1, l1=(6, 6), l2=(-6, -6), a1=(82, 86), a2=(-82, -86)), p=["db"], per=2.4))
ex("reversefly", "Reverse Butterfly", "Arme weit nach hinten öffnen, Schultern unten.",
   ["An der Butterfly-Maschine mit Brust zum Polster sitzen.", "Arme gestreckt weit nach hinten führen.", "Langsam zurück."],
   "Hintere Schulter und Haltung. Leichtes Gewicht.",
   A(P(f=1, l1=(8, 8), l2=(-8, -8), a1=(-10, -40), a2=(10, 40)), P(f=1, l1=(8, 8), l2=(-8, -8), a1=(95, 92), a2=(-95, -92)), per=2.4))
ex("medslam", "Medizinball-Slam", "Ball über den Kopf, mit voller Kraft auf den Boden.",
   ["Medizinball (ohne Sprung) über den Kopf heben, auf die Zehen.", "Mit Bauch und Armen explosiv auf den Boden werfen.", "Ball aufnehmen und wiederholen."],
   "Ganzkörper-Explosivkraft wie beim Angriffsschlag.",
   A(P(l1=(0, 0), l2=(0, 0), a1=(175, 178), a2=(175, 178), ft=-20, lift=3), P(x=96, b=125, l1=(45, -20), l2=(45, -20), a1=(20, 20), a2=(20, 20)), p=["mb"], per=1.1))
ex("medrotate", "Rotationswurf an die Wand", "Seitlich zur Wand, aus der Hüfte drehen.",
   ["Seitlich zur Wand stellen, Medizinball auf Hüfthöhe.", "Ausholen, Hüfte und Oberkörper explosiv drehen und gegen die Wand werfen.", "Ball fangen. Seite wechseln."],
   "Kraft kommt aus Beinen und Hüfte. Rotation für Schlag und Aufschlag.",
   A(P(b=186, l1=(10, -5), l2=(-15, -5), a1=(-70, -60), a2=(-70, -60)), P(x=104, b=176, l1=(15, -5), l2=(-10, -5), a1=(95, 95), a2=(95, 95)), p=["mb", {"wall": 175}], per=1.2))
ex("medwall", "Überkopfwurf an die Wand", "Ball hinter den Kopf, explosiv werfen.",
   ["Mit Blick zur Wand, Schrittstellung, Ball über dem Kopf.", "Ball hinter den Kopf führen, Bauch fest.", "Explosiv gegen die Wand werfen und fangen."],
   "Leichter Ball (2–3 kg). Bei Schulterschmerzen durch Medizinball-Slam ersetzen.",
   A(P(x=96, b=188, l1=(15, 0), l2=(-15, -5), a1=(170, -140), a2=(170, -140)), P(x=104, b=172, l1=(18, 0), l2=(-15, -5), a1=(110, 110), a2=(110, 110)), p=["mb", {"wall": 178}], per=1.1))
ex("woodchop", "Holzhacker am Kabel", "Diagonal von oben nach unten ziehen.",
   ["Seitlich zum Kabelzug, Griff oben mit beiden Händen.", "Diagonal nach unten zur gegenüberliegenden Hüfte ziehen, Rumpf dreht mit.", "Langsam zurück. Seite wechseln."],
   "Kraftübertragung von Beinen über Rumpf in die Arme.",
   A(P(b=184, l1=(10, -5), l2=(-15, -5), a1=(-150, -150), a2=(-150, -150)), P(x=104, b=172, l1=(25, -10), l2=(-10, -5), a1=(50, 40), a2=(50, 40)), p=[{"cable": [25, 20]}], per=2))
ex("sledpush", "Schlitten schieben", "Tief nach vorn lehnen, kräftige Schritte.",
   ["Hände an die Griffe, Körper stark nach vorn geneigt.", "Mit kräftigen Schritten schieben, Knie vor.", "Kurze Strecke, volle Kraft."],
   "Beschleunigungskraft, die es zuhause nicht gibt.",
   A(P(x=96, b=128, l1=(55, -25), l2=(-35, -40), a1=(110, 100), a2=(110, 100)), P(x=100, b=128, l1=(-35, -40), l2=(55, -25), a1=(110, 100), a2=(110, 100)), p=[{"r": [142, 96, 40, 30]}], per=0.9))
ex("airbike", "Air Bike Intervalle", "Volle Kraft mit Armen und Beinen.",
   ["Auf das Air Bike setzen, Griffe fassen.", "In der Belastungszeit mit voller Kraft treten und drücken.", "In der Pause locker weiter."],
   "Sehr effektiv zum Abnehmen. Erst gut aufwärmen.",
   like("cardio", per=0.6))
ex("rowsprint", "Rudergerät Intervalle", "Kurze, kraftvolle Züge.",
   ["Füße festschnallen, Griff fassen.", "In der Belastungszeit so kräftig wie möglich rudern.", "In der Pause locker weiter."],
   "Beine zuerst, Rücken gerade.",
   like("rudern", per=1.3))
ex("abwheel", "Ab Roller", "Aus den Knien nach vorn rollen, Bauch fest.",
   ["Im Kniestand den Roller vor den Knien greifen.", "Langsam nach vorn rollen, Körper bleibt gerade.", "Mit festem Bauch zurückrollen."],
   "Nur so weit, wie kein Hohlkreuz entsteht.",
   A(P(x=96, b=140, l1=(0, -90), l2=(0, -90), a1=(30, 30), a2=(30, 30)), P(x=110, b=100, l1=(-55, -90), l2=(-55, -90), a1=(130, 130), a2=(130, 130)), p=["wheel"], per=2.8))
ex("cablecrunch", "Kabel-Crunch", "Kniend, Rippen zum Becken rollen.",
   ["Am oberen Kabel Seil greifen, hinknien, Hände neben dem Kopf.", "Oberkörper einrollen, Rippen Richtung Becken.", "Langsam aufrichten."],
   "Hüfte bleibt ruhig, Bewegung aus dem Bauch. Mit Gewicht für sichtbare Bauchmuskeln.",
   A(P(x=90, b=168, l1=(0, -90), l2=(0, -90), a1=(150, -160), a2=(150, -160)), P(x=92, b=118, l1=(10, -90), l2=(10, -90), a1=(120, -170), a2=(120, -170)), p=[{"cable": [110, 10]}], per=2.2))
ex("backext", "Rückenstrecker (Hyperextension)", "Hüfte am Polster, Rücken gerade aufrichten.",
   ["Hüfte auf das Polster, Füße fixiert.", "Oberkörper mit geradem Rücken absenken.", "Mit Po und Rücken aufrichten bis zur Linie, nicht weiter."],
   "Nicht überstrecken. Stärkt Rücken und Po gegen Hohlkreuz.",
   A(P(x=96, y=70, b=20, l1=(-62, -62), l2=(-62, -62), a1=(-160, 40), a2=(-160, 40)), P(x=96, y=70, b=98, l1=(-62, -62), l2=(-62, -62), a1=(-160, 40), a2=(-160, 40)), p=[{"r": [86, 72, 28, 10]}, {"l": [100, 82, 100, 128]}], an="none", per=2.6))
ex("stepupbox", "Step-up mit Kurzhanteln", "Ganzer Fuß auf die Box, über die Ferse hoch.",
   ["Kurzhanteln seitlich, ganzer Fuß auf eine kniehohe Box.", "Über die Ferse hochdrücken, ohne mit dem hinteren Bein abzustoßen.", "Langsam zurück. Seite wechseln."],
   "Schwerer als zuhause. Beine, Po, Kniestabilität.",
   A(P(x=90, y=80, b=176, l1=(88, -2), l2=(-12, -12), a1=(2, 2), a2=(2, 2)), P(x=114, y=55, b=180, l1=(0, 0), l2=(90, 0), a1=(2, 2), a2=(2, 2)), p=[{"r": [100, 104, 56, 24]}, "db"], an="none", per=2.4))
ex("landminepp", "Landmine Push Press", "Aus den Beinen Schwung holen, explosiv drücken.",
   ["Ende der Langhantel an der Schulter, Schrittstellung.", "Kurz in die Knie, dann Beine und Arm explosiv strecken.", "Kontrolliert zurück. Seite wechseln."],
   "Schulterfreundliche Explosivkraft für den Schlagarm.",
   A(P(x=98, b=176, l1=(30, -12), l2=(-15, -15), a1=(10, 160), a2=(0, 0)), P(x=106, b=170, l1=(15, 0), l2=(-15, -5), a1=(140, 140), a2=(0, 0)), p=[{"land": [20, 128]}], per=1.4))
ex("weightedpull", "Klimmzug mit Zusatzgewicht", "Gewicht am Gürtel, saubere Wiederholungen.",
   ["Gewicht am Dip-Gürtel oder Kurzhantel zwischen den Füßen.", "Schulterblätter runter, Brust zur Stange.", "Langsam ganz ablassen."],
   "Nur wenn 8 saubere Klimmzüge gehen. Sonst Latzug.",
   like("klimmzug"))

# ================= Leise Alternativen (Nachbarn unten) =================
ex("amarch", "A-Marsch", "Knie hoch, aktiv aufsetzen, ohne Hüpfen.",
   ["Aufrecht stehen, auf dem Vorfuß.", "Ein Knie auf Hüfthöhe ziehen, Fuß aktiv unter der Hüfte aufsetzen.", "Zügig abwechseln, Arme schwingen gegengleich mit."],
   "Leise Variante von Skippings: ein Fuß bleibt immer am Boden.",
   A(P(l1=(85, 0), l2=(0, 0), a1=(-35, 60), a2=(40, 110)), P(l1=(0, 0), l2=(85, 0), a1=(40, 110), a2=(-35, 60)), per=1.3))
ex("kneedrive", "Knieheber-Antritt", "Aus dem Ausfallschritt explosiv das Knie hochreißen.",
   ["Ausfallschritt rückwärts, hinteres Knie knapp über dem Boden.", "Explosiv über das vordere Bein hochdrücken und das hintere Knie nach vorn-oben reißen.", "Kurz auf einem Bein stabil stehen, dann zurück. Seite wechseln."],
   "Trainiert den ersten Schritt wie ein Sprint, aber ohne Sprung und leise.",
   A(P(x=96, b=180, l1=(85, -2), l2=(-25, -88), a1=(-35, 60), a2=(40, 110)), P(l1=(0, 0), l2=(85, 0), a1=(40, 110), a2=(-35, 60)), per=1.6))
ex("squattoe", "Explosive Kniebeuge auf die Zehen", "Tief runter, explosiv hoch bis auf die Zehen, nicht abheben.",
   ["Tief in die Kniebeuge, Arme hinten.", "So schnell wie möglich hochdrücken, Arme nach oben schwingen.", "Oben auf die Zehenspitzen, ohne abzuspringen. Kontrolliert zurück."],
   "Gleiche Bewegung wie ein Sprung, nur ohne Landung: leise und schont die Schienbeine.",
   A(P(x=92, b=148, l1=(85, -22), l2=(85, -22), a1=(-40, -30), a2=(-40, -30)), P(l1=(0, 0), l2=(0, 0), a1=(170, 175), a2=(170, 175), ft=-35), per=1.4))
ex("stepburpee", "Burpee ohne Sprung", "Füße nacheinander nach hinten und vorn setzen.",
   ["Aus dem Stand in die Hocke, Hände auf den Boden.", "Füße nacheinander nach hinten in den Stütz setzen.", "Füße nacheinander zurück zu den Händen und aufrichten, Arme hoch."],
   "Leise Burpee-Variante. Zügig, aber ohne Springen.",
   A(P(**STAND | dict(a1=(170, 175), a2=(170, 175))), P(**PLANK | dict(a1=(0, 0), a2=(0, 0))), per=2.2))
ex("shouldertap", "Plank Schulter-Tippen", "Im Stütz abwechselnd die Gegenschulter antippen.",
   ["Hoher Stütz, Füße etwas breiter als hüftbreit.", "Eine Hand tippt die gegenüberliegende Schulter an.", "Hüfte bleibt ruhig, Seiten abwechseln."],
   "Leise Alternative zu Plank Jacks: Core und Schultern.",
   like("plank"))
ex("explpush", "Explosiver Liegestütz (leise)", "Langsam runter, so schnell wie möglich hoch, Hände bleiben am Boden.",
   ["Liegestützposition, Körper gerade.", "Kontrolliert absenken.", "Maximal schnell hochdrücken, ohne dass die Hände abheben."],
   "Schnellkraft für den Schlagarm, ohne Aufprall.",
   like("liegestuetz", per=1.4))
ex("skaterstep", "Skater-Schritt ohne Sprung", "Seitlich weit raus, tief, ohne Abheben.",
   ["Auf einem Bein leicht in die Knie gehen.", "Mit einem weiten Schritt seitlich auf das andere Bein verlagern, tief bleiben.", "Hinteres Bein schräg hinter das Standbein setzen, zügig zur anderen Seite."],
   "Leise Variante von Skater Jumps: Seitwärtsbewegung für die Abwehr.",
   like("curtsy"))

# ================= Echte Plyometrie (Gym) =================
ex("hurdlehop", "Hürdensprünge", "Beidbeinig über eine Reihe Hürden, ohne Zwischenhüpfer.",
   ["4–6 niedrige Hürden (30–50 cm) mit etwa 1 m Abstand aufstellen.", "Beidbeinig über die erste Hürde springen.", "Kurz auf dem Vorfuß landen und sofort über die nächste springen."],
   "Bodenkontakt so kurz wie möglich. Erst niedrige Hürden, dann höher.",
   like("tuckjump", per=0.9))
ex("bounding", "Sprunglauf (Bounding)", "Weite, kraftvolle Sprungschritte von Bein zu Bein.",
   ["Locker anlaufen.", "Mit jedem Schritt kraftvoll nach vorn-oben abspringen, Knie hoch.", "Auf dem anderen Bein landen und sofort weiter, 20–30 m."],
   "Nur auf Hallenboden oder Rasen. Qualität vor Tempo.",
   like("skater"))

# ================= Fußgesundheit: Fußgewölbe & Großzehe (barfuß) =================
SIT = like("seatedcalf", p=[])
ex("shortfoot", "Short Foot", "Fußgewölbe hochziehen, Zehen bleiben lang.",
   ["Barfuß hinsetzen, Fuß flach am Boden.", "Großzehenballen Richtung Ferse ziehen, ohne die Zehen einzukrallen. Das Gewölbe hebt sich.", "5 Sekunden halten, lösen. Das ist 1 Wiederholung."],
   "Zehen bleiben entspannt und lang am Boden, Ballen und Ferse bleiben unten. Klein anfangen, die Bewegung ist winzig.",
   SIT)
ex("toeyoga", "Zehen-Yoga", "Großzehe hoch, die anderen unten – dann umgekehrt.",
   ["Barfuß sitzen oder stehen, Fuß flach.", "Nur die Großzehe heben, die anderen vier Zehen drücken in den Boden.", "Wechseln: Großzehe in den Boden drücken, die anderen vier heben. Das ist 1 Wiederholung."],
   "Am Anfang mit der Hand helfen, die anderen Zehen festzuhalten. Fuß nicht nach außen kippen.",
   SIT)
ex("bigtoepress", "Großzehe in den Boden drücken", "Großzehe fest runter, 5 Sekunden halten.",
   ["Barfuß stehen, Gewicht gleichmäßig auf beiden Füßen.", "Die Großzehe kräftig in den Boden drücken, die anderen Zehen bleiben locker.", "5 Sekunden halten, lösen. Das ist 1 Wiederholung."],
   "Das Gewölbe soll sich dabei leicht heben. Nicht die Zehe einkrallen, sondern flach drücken.",
   like("balance"))
ex("toespread", "Zehen spreizen", "Alle Zehen auseinander, kurz halten.",
   ["Barfuß sitzen, Fuß flach am Boden.", "Zehen anheben, so weit wie möglich auseinanderspreizen.", "Gespreizt wieder ablegen, 3 Sekunden halten, lösen."],
   "Vor allem die Großzehe nach innen weg von den anderen bewegen. Hilft gegen eingeengte Zehen durch Schuhe.",
   SIT)
ex("towelcurl", "Handtuch greifen", "Mit den Zehen das Handtuch zu dir ziehen.",
   ["Sitzen, ein Handtuch flach vor den Fuß legen.", "Mit den Zehen das Handtuch greifen und Stück für Stück zu dir ziehen.", "Ferse bleibt dabei am Boden."],
   "Wird es leicht, ein Buch oder eine Wasserflasche ans Handtuchende legen.",
   SIT)
ex("archcalf", "Wadenheben über die Großzehe", "Hoch über den Großzehenballen, Gewölbe halten.",
   ["Barfuß stehen, Fersen zusammen, einen kleinen Ball oder ein zusammengerolltes Handtuch zwischen die Fersen klemmen.", "Langsam auf die Zehen hochdrücken. Das Gewicht geht über den Großzehenballen, nicht über die Außenkante.", "Oben 2 Sekunden halten, in 3 Sekunden absenken."],
   "Ball nicht fallen lassen, Fersen bleiben zusammen. Kräftigt den hinteren Schienbeinmuskel, der das Gewölbe trägt.",
   like("calfraise", p=[]))
ex("shortfootbalance", "Einbeinstand mit Short Foot", "Auf einem Bein stehen, Gewölbe aktiv halten.",
   ["Barfuß auf ein Bein stellen, Knie leicht gebeugt.", "Short Foot machen: Gewölbe hochziehen, Großzehe drückt in den Boden.", "Gewölbe die ganze Zeit halten. Schwerer: Augen schließen."],
   "Knie zeigt über die zweite Zehe und knickt nicht nach innen.",
   like("balance"))
ex("toestretch", "Zehen-Dehnung im Kniestand", "Auf den aufgestellten Zehen sitzen.",
   ["Hinknien, Zehen aufstellen, sodass die Fußsohle gedehnt wird.", "Langsam mit dem Gesäß Richtung Fersen sitzen.", "Ruhig atmen, bei Bedarf mit den Händen am Boden abstützen."],
   "Dehnt Fußsohle und Großzehengrundgelenk. Nur so weit, wie es angenehm zieht.",
   like("calfstretch", p=[]))

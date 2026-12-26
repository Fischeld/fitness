# Kettlebell-Abläufe (26.12.2026): mehrere Bewegungen am Stück, damit 12 und 16 kg fordern.
# Kein Drücken über Kopf (Schulter), nichts Lautes. Skizze: flow(...) = Liste von Posen, die nacheinander durchlaufen.
from exercises import ex, P, PLANK

RACK = (15, 162)                     # Kettlebell an der Schulter
STEH = dict(l1=(2, -2), l2=(2, -2))


def flow(*poses, p=("kb",), per=5, still=1):
    """still = Pose, die in Listen als Standbild steht."""
    return {"A": poses[0], "B": poses[still], "S": list(poses), "still": still, "p": list(p), "per": per}


def hinge(a1=(-20, -25), a2=(30, 30)): return P(x=90, b=112, l1=(18, -10), l2=(18, -10), a1=a1, a2=a2)
def tief(a1=(2, 0), a2=(2, 0)): return P(x=90, b=118, l1=(42, -18), l2=(42, -18), a1=a1, a2=a2)
def steh(a1=RACK, a2=(10, 10)): return P(**STEH, a1=a1, a2=a2)
def hocke(a1=RACK, a2=(60, 80)): return P(x=92, b=150, l1=(85, -22), l2=(85, -22), a1=a1, a2=a2)
def lunge(a1=RACK, a2=(20, 20)): return P(x=96, b=180, l1=(85, -2), l2=(-25, -88), a1=a1, a2=a2)


ex("kbflow", "Clean, Squat & Ausfallschritt", "Clean, Kniebeuge, Ausfallschritt: eine Wiederholung.",
   ["Kettlebell zwischen den Beinen, mit der Hüfte an die Schulter bringen (Clean).", "Mit der Kettlebell an der Schulter tief in die Kniebeuge, wieder aufstehen.", "Bein auf der Kettlebell-Seite nach hinten in den Ausfallschritt, aufstehen.", "Kettlebell kontrolliert absenken. Das war 1 Wiederholung. Nach allen Wiederholungen Seite wechseln."],
   "Kettlebell dicht am Körper, Oberkörper aufrecht, nicht zur Seite kippen. Mit 12 kg lernen, dann 16 kg.",
   flow(hinge(), steh(), hocke(), steh(), lunge(), steh(), per=7, still=4))
ex("kbswingflow", "Swing, Clean & Squat", "Ein Swing, ein Clean, eine Kniebeuge, ohne Absetzen.",
   ["Einarmiger Swing: Hüfte explosiv strecken, Kettlebell bis Brusthöhe.", "Nach dem Rückschwung direkt in den Clean, Kettlebell an der Schulter.", "Tiefe Kniebeuge, aufstehen und ohne Pause in den nächsten Swing."],
   "Kraft kommt aus der Hüfte, nicht aus dem Arm. Wird die Technik unsauber, kurz absetzen.",
   flow(hinge(), steh((92, 92)), hinge(), steh(), hocke(), steh(), per=6, still=1))
ex("kbdrc", "Kreuzheben, Rudern & Clean", "Heben, vorgebeugt rudern, Clean: eine Wiederholung.",
   ["Einarmig greifen und mit geradem Rücken aufrichten.", "Hüfte nach hinten, Oberkörper vor, Kettlebell zur Hüfte rudern.", "Aus der Hüftbeuge explosiv in den Clean an die Schulter.", "Kontrolliert absenken. Nach allen Wiederholungen Seite wechseln."],
   "Rücken bleibt die ganze Zeit gerade, Schulter weg vom Ohr. Rudern langsam, Clean schnell.",
   flow(tief(), steh((0, 0)), hinge((0, 0)), hinge((-140, 0)), hinge((0, 0)), steh(), per=7, still=3))
ex("kbdblclean", "Doppel-Clean & Kniebeuge", "Beide Kettlebells an die Schultern, dann tief in die Hocke.",
   ["12 und 16 kg zwischen die Füße, Stand etwas breiter als die Schultern.", "Beide zusammen aus der Hüfte an die Schultern bringen.", "Tief in die Kniebeuge, kraftvoll aufstehen, beide absenken.", "Nach jedem Satz die Gewichte zwischen den Händen tauschen."],
   "Zusammen 28 kg und ungleich verteilt: Bauch fest, nicht zur schweren Seite kippen. Leise absetzen.",
   flow(hinge((-15, -20), (-15, -20)), steh(RACK, RACK), hocke(RACK, RACK), steh(RACK, RACK), p=("kb2",), per=5, still=2))
ex("kbslrow", "Einbeinige Waage mit Rudern", "Auf einem Bein vorbeugen, unten rudern, aufrichten.",
   ["Kettlebell in der Hand gegenüber dem Standbein.", "Oberkörper vor, freies Bein lang nach hinten.", "Unten bleiben und die Kettlebell einmal zur Hüfte rudern.", "Absenken und aufrichten. Nach allen Wiederholungen Seite wechseln."],
   "Hüfte bleibt waagrecht, Standknie leicht gebeugt. Zum Lernen die Fußspitze hinten leicht aufsetzen.",
   flow(P(l1=(3, -3), l2=(-5, -5)), P(x=96, b=95, l1=(8, -6), l2=(-88, -88)), P(x=96, b=95, l1=(8, -6), l2=(-88, -88), a1=(-125, 0)), P(x=96, b=95, l1=(8, -6), l2=(-88, -88)), per=6, still=2))
ex("kbplankpull", "Stütz mit Kettlebell-Zug", "Kettlebell unter dem Körper durchziehen, Hüfte bleibt still.",
   ["Hoher Stütz, Füße breit, Kettlebell neben einer Hand.", "Mit der gegenüberliegenden Hand unter dem Körper durchgreifen und die Kettlebell herüberziehen.", "Hand wieder aufsetzen und mit der anderen Hand zurückziehen."],
   "Hüfte dreht sich nicht mit. Auf Matte oder Teppich ziehen, dann bleibt es leise.",
   flow(P(**PLANK, a1=(-35, -20), a2=(0, 0)), P(**PLANK, a1=(28, 12), a2=(0, 0)), per=3.2, still=0))
ex("kbbridgepress", "Bodendrücken in der Brücke", "Hüfte oben halten und einarmig drücken.",
   ["Rückenlage, Füße aufgestellt, Kettlebell in einer Hand über der Brust.", "Hüfte hoch in die Brücke und dort halten.", "Einarmig langsam senken (3 Sekunden), bis der Oberarm den Boden berührt, dann drücken.", "Nach allen Wiederholungen Hüfte ablegen und Seite wechseln."],
   "Hüfte bleibt oben und gerade. Der Boden begrenzt die Bewegung, das schont die Schulter.",
   flow(P(x=110, b=-88, l1=(140, 12), l2=(140, 12), a1=(180, 180), a2=(85, 90)), P(x=110, b=-62, l1=(115, 5), l2=(115, 5), a1=(180, 180), a2=(80, 88)),
        P(x=110, b=-62, l1=(115, 5), l2=(115, 5), a1=(80, 180), a2=(80, 88)), P(x=110, b=-62, l1=(115, 5), l2=(115, 5), a1=(180, 180), a2=(80, 88)), per=6, still=1))
ex("kbgetup", "Turkish Get-up komplett", "Vom Liegen bis in den Stand, Arm immer senkrecht.",
   ["Rückenlage, Kettlebell mit gestrecktem Arm über der Schulter, gleiches Knie aufgestellt.", "Auf den freien Ellbogen, dann auf die Hand hochrollen.", "Hüfte heben, das gestreckte Bein nach hinten durchziehen, halber Kniestand.", "Aufstehen. Dann in umgekehrter Reihenfolge langsam zurück. Seite wechseln."],
   "Der Arm hält nur, er drückt nicht. Blick bis zum Kniestand auf die Kettlebell. Zuerst ohne Gewicht, dann 12 kg. Zwickt die Schulter, nur bis zum Sitz gehen.",
   flow(P(x=110, b=-90, l1=(140, 12), l2=(90, 90), a1=(180, 180), a2=(-120, -120)), P(x=110, b=-140, l1=(140, 12), l2=(90, 90), a1=(178, 178), a2=(-20, -20)),
        P(x=95, b=180, l1=(80, 0), l2=(-15, -88), a1=(180, 180), a2=(20, 20)), P(**STEH, a1=(180, 180), a2=(10, 10)),
        P(x=95, b=180, l1=(80, 0), l2=(-15, -88), a1=(180, 180), a2=(20, 20)), P(x=110, b=-140, l1=(140, 12), l2=(90, 90), a1=(178, 178), a2=(-20, -20)), per=11, still=2))

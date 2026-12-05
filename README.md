# Fitness

Web-App: https://fischeld.github.io/fitness/

## iPhone
Adresse in Safari öffnen → Teilen → "Zum Home-Bildschirm" → Hinzufügen. Immer über dieses Icon öffnen.

## Widget (Scriptable)
Inhalt von `widget-loader.js` einmal als Skript in Scriptable einfügen. Das eigentliche Widget (`widget.js`) wird automatisch von hier geladen.

## Widget bedienen
Das Widget zeigt nur das heutige Small-Workout („Starte dein 20-Min-Workout: …“). Tippen öffnet die Web-App direkt bei diesem Workout (`webapp://…?w=<id>`).
Klappt das auf dem iPhone nicht, in `widget.js` `open: "safari"` setzen (öffnet dann Safari mit eigenen Daten).
Die App startet ohnehin beim heutigen Workout, solange heute noch nichts trainiert wurde.

## Trainingsplan
`build_plan.py` erzeugt `plan.json` (Übungen in `exercises.py` und `exercises2.py`).
Größen: Mini (5 Min), Small (20 Min, Zuhause), Medium (Gym oder Zuhause), Large (Gym). Jedes Workout hat Kategorie, Fokus und „Wofür gut“.
Ein Eintrag: `it("kniebeuge", 3, reps=12, rest=30, kb=it("kbgoblet", 3, reps=10))` – `kb` kommt ab `KB_FROM` (Kettlebells, 26.12.2026) automatisch als Zusatz direkt danach dazu, nichts wird ersetzt.
Alles läuft auf Zeit: Wiederholungen bekommen ein Zeitfenster (3 s pro Wiederholung + 5 s, mindestens 20 s).

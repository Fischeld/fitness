# Fitness

Web-App: https://fischeld.github.io/fitness/

## iPhone
Adresse in Safari öffnen → Teilen → "Zum Home-Bildschirm" → Hinzufügen. Immer über dieses Icon öffnen.

## Widget (Scriptable)
Inhalt von `widget-loader.js` einmal als Skript in Scriptable einfügen. Das eigentliche Widget (`widget.js`) wird automatisch von hier geladen.

## Widget bedienen
Ruhezustand: „Starte jetzt dein Workout:“ mit Play-Knopf. Antippen startet das heutige Small-Workout (20 Min) und öffnet die Timer-Ansicht in Scriptable.
Läuft ein Workout, zeigt das Widget links den Gesamt-Timer und rechts den Übungs-Timer (blau) bzw. Pausen-Timer (grün) mit der aktuellen Übung.

## Trainingsplan
`build_plan.py` erzeugt `plan.json` (Übungen in `exercises.py` und `exercises2.py`).
Größen: Mini (5 Min), Small (20 Min, Zuhause), Medium (Gym oder Zuhause), Large (Gym). Jedes Workout hat Kategorie, Fokus und „Wofür gut“.
Ein Eintrag: `it("kniebeuge", 3, reps=12, rest=30, kb=it("kbgoblet", 3, reps=10))` – `kb` ersetzt die Übung automatisch ab `KB_FROM` (Kettlebells, 26.12.2026).
Alles läuft auf Zeit: Wiederholungen bekommen ein Zeitfenster (3 s pro Wiederholung + 5 s, mindestens 20 s).

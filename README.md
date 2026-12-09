# Fitness

Web-App: https://fischeld.github.io/fitness/

## iPhone
Adresse in Safari öffnen → Teilen → "Zum Home-Bildschirm" → Hinzufügen. Immer über dieses Icon öffnen.

## Widget (Scriptable)
Inhalt von `widget-loader.js` einmal als Skript in Scriptable einfügen. Das eigentliche Widget (`widget.js`) wird automatisch von hier geladen.

## Widget bedienen
Das Widget zeigt nur das heutige Small-Workout („Starte dein 20-Min-Workout: …“), ab 26.12. zusätzlich die Kettlebell-Variante.
Tippen öffnet Scriptable mit der Übungsliste; iOS lässt Scriptable die Home-Bildschirm-Web-App nicht öffnen.
Optional: Kurzbefehl „Fitness öffnen“ mit Aktion „URL öffnen: `webapp://fischeld.github.io/fitness/`“ anlegen und in `widget.js` `shortcut: "Fitness öffnen"` setzen (nicht garantiert, je nach iOS-Version).
Die App startet immer im Auswahlmenü.

## Trainingsplan
`build_plan.py` erzeugt `plan.json` (Übungen in `exercises.py` und `exercises2.py`).
Größen: Mini (5 Min), Small (20 Min, Mixed oder Kettlebell `k-*`), Medium (Gym oder Zuhause), Large (Gym). Jedes Workout hat Kategorie, Fokus und „Wofür gut“.
Ein Eintrag: `it("kniebeuge", 3, reps=12, rest=30, kb=it("kbgoblet", 3, reps=10))` – `kb` kommt ab `KB_FROM` (Kettlebells, 26.12.2026) automatisch als Zusatz direkt danach dazu, nichts wird ersetzt.
Zuhause höchstens 2 laute Sprung-/Laufübungen pro Workout (`LOUD` in `build_plan.py`, Runden zählen mit); Hampelmann und Mountain Climber gelten als leise.
Alles läuft auf Zeit: Wiederholungen bekommen ein Zeitfenster (3 s pro Wiederholung + 5 s, mindestens 20 s).

## Fortschritt
Tab „Fortschritt“: Monat oder Jahr. Balken = Workouts pro Gruppe von maximal möglich (Ziel pro Woche × Wochen). Gruppen: Looks (Looks, Large Looks), Health (BodyHealth), Funktionalität (Explosivkraft, Kondition, Maximalkraft, Athletik). Diagramm = Anteil an der Trainingszeit.

## Sprachansagen
Die App spielt Schnipsel aus `voice.wav` (16 kHz, funktioniert auch auf iPhone/iPad) (Positionen in `voice.json`, Satz → [Start, Dauer] in Sekunden). Erzeugt mit Piper TTS (gratis, ohne Konto), Stimme de_DE-kerstin (weiblich). Alle nötigen Sätze liefert `voiceLines()` in der App. Fehlt ein Satz, spricht die Systemstimme.


- **Übungen anpassen:** In der Vorschau oder im laufenden Workout „✎ Übungen anpassen“ → ⇄ tauschen oder ✕ löschen. Die Zeit wird neu berechnet. Änderungen bleiben pro Workout gespeichert (nur lokal), „↺ Original“ setzt zurück.

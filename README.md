# Fitness

Web-App: https://fischeld.github.io/fitness/

## iPhone
Adresse in Safari öffnen → Teilen → "Zum Home-Bildschirm" → Hinzufügen. Immer über dieses Icon öffnen.

## Widget (Scriptable)
Inhalt von `widget-loader.js` einmal als Skript in Scriptable einfügen. Das eigentliche Widget (`widget.js`) wird automatisch von hier geladen.

## Trainingsplan
`plan.json`: Größen S/M/L mit Varianten. Small wechselt täglich, Medium/Large rotieren.
Ein Eintrag: `{"ex": "kniebeuge", "sets": 3, "reps": 12, "rest": 30}` oder mit `"time": 30` (Sekunden), `"side": true` = pro Seite.

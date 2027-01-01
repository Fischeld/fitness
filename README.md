# Fitness

Live: https://fischeld.github.io/fitness/

Training mit Plan, geführten Workouts, Stats und Scriptable-Widget. Statische PWA.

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
Zuhause keine lauten Übungen (Springen, Laufen am Stand, Trampeln): `LOUD` in `build_plan.py`, `MAX_LOUD_HOME = 0`. Hampelmann wird zuhause zum Inchworm.
Alles läuft auf Zeit: Wiederholungen bekommen ein Zeitfenster (3 s pro Wiederholung + 5 s, mindestens 20 s).

## Stats (ersetzt „Fortschritt“)
Tab „Stats“ (`stats.js`): Gesamt-Level mit Titel (12 Titel von Rookie bis Olymp, gleichmäßig verteilt über ca. 1,5 Jahre), Wochen-Serie (Wochen mit mind. 3 Einheiten), Körperkarte vorne/hinten, 18 Körperteile und 9 Fähigkeiten (Maximalkraft, Explosivkraft, Muskelaufbau, Kraftausdauer, Kondition, Schnelligkeit, Stabilität & Balance, Mobilität, Gelenkschutz) mit Rängen Eisen → Bronze → Silber → Gold → Platin → Diamant → Meister → Legende → Valhalla (je III, II, I), 27 Erfolge und Rekorde.
- XP: 4 Sekunden echte Arbeit = 1 XP, komplett durchgezogen +15 %. Spielsport zählt pauschal mit.
- Welche Übung welche Körperteile/Fähigkeiten trainiert, steht in `stats_map.py` (Gewicht 1–3) und landet über `build_plan.py` als `mu`/`at` in `plan.json`.
- Neue Workouts speichern pro Übung die echten Arbeitssekunden (`ex` im Log); ältere Einträge werden aus dem Plan geschätzt.
- Rang-Embleme: von ChatGPT erzeugt (`ranks.webp`, 9 Embleme in einer Reihe, höchster Rang Valhalla), Stufe III/II/I als Plakette. Übersichten „Level & Titel“ und „Rang-Übersicht“ zeigen, wo du stehst.
- Nach jedem Workout: XP-Zähler, Level-Balken, Rang-Aufstiege, neue Erfolge, Konfetti und Fanfare.

## Sprachansagen
Eine einzige Stimme: ElevenLabs „Mary K. – Clear & Captivating“ (Modell Eleven v4, Stabilität 75 %). Die App spielt Schnipsel aus `voice.mp3` (Positionen in `voice.json`, Satz → [Start, Dauer] in Sekunden). Keine Systemstimmen mehr.
- Countdown als Paket: Übungen ab 20 s bekommen „Zehn … eins“ ab 10 s Rest, kürzere Übungen und Pausen „Fünf … eins“ ab 5 s Rest (eine Aufnahme, auf 1 Zahl pro Sekunde ausgerichtet). Dabei kein Piepen.
- Motivation: Übungen ab 40 s bekommen zur Halbzeit einen zufälligen Spruch (`MOTIVATION`).
- Übungsnamen ohne Aufnahme (v. a. Gym/neuere Band-Übungen, um Credits zu sparen) werden übersprungen; die Pause sagt dann nur „Pause.“, der Start „Gleich geht es los.“.
- Erzeugen: Sätze aus `voiceLines()` in ElevenLabs mit `[long pause]` zwischen den Zeilen eingeben, MP3 laden, an den Pausen schneiden. 1 Credit pro Zeichen.


- **Übungen anpassen:** In der Vorschau oder im laufenden Workout „✎ Übungen anpassen“ → ⇄ tauschen oder ✕ löschen. Die Zeit wird neu berechnet. Änderungen bleiben pro Workout gespeichert (nur lokal), „↺ Original“ setzt zurück.

## Plan v4 (Dez. 2026)
Weniger Übungen pro Workout, dafür mehr Sätze der Hauptübungen (gleiche Dauer). Hampelmann zuhause durch A-Marsch ersetzt. Eigene Anpassungen (getauscht/gelöscht) werden über `plan.remap` automatisch auf die neuen Positionen umgezogen.

## Leistung & Aufstiegs-Bedingungen
Körperteil-Ränge: bis Bronze zählen nur XP, ab Silber braucht jeder Aufstieg zusätzlich eine Kraft-Bedingung (`GATES` in `stats.js`): z. B. Bankdrücken 1RM ≥ x × Körpergewicht **oder** Kettlebell-Bodendrücken **oder** y Liegestütz am Stück. Reichen die XP, aber die Bedingung fehlt, bleibt der Rang auf Stufe I stehen (🔒).
- Im Workout erscheint bei messbaren Übungen „Satz eintragen“ (Gewicht + Wiederholungen; Gym in 2,5-kg-Schritten, Kettlebell in Standardgrößen, Körpergewicht optional mit Zusatzgewicht).
- Von Hand: Übung → „📈 Leistung eintragen“ oder im Körperteil-Detail bei jeder Bedingung „Eintragen“ (auch Haltezeiten).
- 1RM wird geschätzt: kg × (1 + Wdh./30). Körpergewicht (Standard 75 kg) unter Stats änderbar, nur lokal gespeichert.

## Plan v5 (Dez. 2026)
Hauptteil ohne Aufwärmen: Small max. 3, Medium max. 5, Large 6–7 Übungen, dazu bis zu 3 Cooldown-Dehnungen. Die Hauptübungen haben dafür mehr Sätze, längere Pausen bzw. etwas mehr Wiederholungen (gleiche Dauer). Kettlebell-Varianten ersetzen ab dem KB-Datum die Übung (`kbAlt`) statt zusätzlich dazuzukommen. Neue Workout-Art **Tabata Core** (20 s / 10 s, 4 Blöcke × 8 Intervalle, ohne Sprünge).

**Kettlebell** (Größe `K`, `kb-*`): oberste Karte auf der Startseite, 5 Workouts mit 20–30 Min, nur Kettlebell. `cats` = mehrere Kategorien pro Workout (Stats teilen den Bonus auf), `short` = Name im Umschalter der Vorschau.
- Zirkel (3 Runden), Oberkörper (Drücken/Ziehen als Supersatz), Sprungkraft (Doppel-Cleans, dann Swings 8 × 30/30 s), Beine & Po (Sätze am Stück, 75–90 s Pause), Health (Get-ups, langsamer Zirkel).
- Plan v7: Elias hat 12 und 16 kg, für einfache Übungen zu leicht. Deshalb Abläufe mit mehreren Bewegungen am Stück (`exercises4.py`). Skizze dafür: `anim.S` = Posenliste, `still` = Standbild.
- Grundlagen: [Swings 12 × 30/30 s verbesserten Maximal- und Sprungkraft](https://www.ideafit.com/kettlebells-improve-strength-power), [Supersätze: ähnlicher Zuwachs in weniger Zeit](https://pmc.ncbi.nlm.nih.gov/articles/PMC12011898/), [40/20-Intervalle, YouTube Nourish Move Love](https://www.nourishmovelove.com/beginner-kettlebell-workout-20-minutes/), [Get-ups einzeln mit Pause, Simple & Sinister](https://liftvault.com/programs/strength/simple-sinister-kettlebell-program-spreadsheet-pavel/).

## Stimmen
Die Stimmenauswahl unter Aktivität ist entfernt; es gibt nur noch die ElevenLabs-Stimme (an/aus über das Lautsprecher-Symbol im Training).

## Übungs-Animationen
- Jede Übung hat eine Animation aus ChatGPT: `gifs/<id>.webp` = 3 Bewegungsphasen nebeneinander (je 340 × 170).
- Die App spielt sie per CSS (Phase 1 → 2 → 3 → 2) in der Übungsbeschreibung und im laufenden Training ab; in Listen steht das Mittelbild.
- `build_plan.py` setzt `"gif": 1` für jede Übung, zu der eine Datei existiert. Fehlt sie, zeichnet die App wie bisher die Strichfigur.

## Körperkarte
- `body.webp` (ChatGPT, vorne + hinten). Die Muskeln werden in der Rang-Farbe darübergetönt (`BODY` in `stats.js`).

## Supersätze (Plan v6)
- Gegensätzliche Übungen (Drücken ↔ Ziehen, Trizeps ↔ Bizeps) laufen als Supersatz: A, 15 s Wechsel, B, dann Pause. Paare in `SUPERSET_PAIRS` (build_plan.py).
- Eigene Anpassungen ziehen über `plan.remaps` (v4 → v5 → v6) automatisch mit.

## Gewichtstracker
- Stats-Seite → Karte „Körpergewicht“: Eintrag pro Tag, Verlauf mit 7-Tage-Schnitt, Veränderung 30 Tage / seit Start, Liste mit Löschen.
- Gespeichert in `data.bwlog` (nur lokal); der neueste Wert gilt auch als Körpergewicht für die Kraft-Ziele.

## Equipment (Dez. 2026)
- Neu: Gleitscheiben, Gewichtsmanschetten 0,5 kg, Tube-Expander mit Griffen, langes Powerband, Mini-Bänder, Stoff-Booty-Band. Übungen dazu in `exercises3.py`.
- `EQUIP` (Name, Emoji, Hinweis) und `EQ` (Übung → Equipment) in `exercises3.py`; landet als `plan.equipment.items` und `eq` pro Übung in `plan.json`.
- Vorschau vor jedem Workout (auch „Nur 5 Min“): Karte „Du brauchst“ plus „Übungen im Überblick“; die Workout-Auswahl zeigt das Equipment je Workout, die Übungsbeschreibung als Chip.
- Neue Workouts: Small „Ganzkörper mit Bändern“ (`s-baender`), Mini „Po & Hüfte mit Bändern“ (`x-po`).
- Skizzen-Requisiten: `sl` (Gleitscheiben), `aw`/`awh` (Manschetten an Knöchel/Handgelenk) in `sketch.js`.

## GIF-Standard für Übungsanimationen (ab 20.12.2026, gilt für alle neuen GIFs)
Gerendert aus einem echten 3D-Modell mit Skelett (nicht KI-generiert), damit alles Unbewegte pixelgenau gleich bleibt.
- Stil: realistische, athletische männliche 3D-Figur, grau und matt, weiche Beleuchtung, immer dasselbe Modell. Hintergrund #000000, dünne graue Bodenlinie, Geräte in Grautönen. Keine Texte, Pfeile, Wasserzeichen oder Farbmarkierungen.
- Animation: 640 × 320 px, genau 14 Frames à 200 ms, Endlosschleife, eine Wiederholung: Frame 1 Start, 2–7 hin (mit Ease), 8 Endposition, 9–14 zurück, nahtlos zu Frame 1.
- Stabilität: nur die arbeitenden Körperteile und Geräte bewegen sich; Kontaktpunkte (Füße/Hände am Boden, Hände am Griff) sind fest verankert. Keine Kopf-, Atem- oder Körperverschiebung, kein Clipping.
- Kamera fest, seitlich oder Dreiviertel (Front, wenn verständlicher), Figur mittig, 85–90 % der Bildhöhe, Abstand zu allen Rändern auch in der Endposition.
- Dateien: `anim/<übungs-id>.gif` plus Standbild der Endposition `anim/<übungs-id>.png`. `build_plan.py` setzt dann `"g3": 1`; die App zeigt in Listen das Standbild und in Beschreibung/Training das GIF. Vorrang vor den alten `gifs/*.webp`.
- Vor dem Einchecken jedes GIF prüfen: Anatomie, ungewollte Bewegung, Proportionen, Clipping, Loop-Übergang.

## Workout rückgängig machen
- Über „↺ Rückgängig“ auf der Startseite und auf der Abschluss-Seite, durch Antippen in „Woche“ oder über ✕ in Aktivität → Einheiten (auch ältere Einträge und Spielsport).
- Entfernt den Eintrag samt XP, Serie, Rängen und Erfolgen (`undoEntry` in `index.html`). Sätze, die im Workout eingetragen wurden, gehen mit: Eintrag und Satz tragen dieselbe `sid` (erst ab Cache v36). 5 s lang lässt sich das Entfernen zurücknehmen.

## Deploy
Push auf `main` → GitHub Pages. Bei jeder Änderung in `sw.js` die Cache-Version (`fitness-vNN`) hochzählen.

# Changelog

Alle relevanten Änderungen an diesem Projekt. Format nach
[Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionierung nach
[SemVer](https://semver.org/lang/de/).

## [Unreleased]

### Hinzugefügt
- Stopp bei Fokusverlust: Mit der neuen Profiloption „Laufende Makros stoppen, wenn das
  Zielfenster den Fokus verliert“ (`stop_on_focus_loss`) beendet InputForge alle laufenden
  Makros – auch Schleifen – und lässt gehaltene Tasten los, sobald das Zielfenster nicht mehr
  im Vordergrund ist (z. B. nach Alt+Tab). Profil-Schema-Version 3; ältere Profile werden
  automatisch übernommen (Option aus).

## [0.2.0] – 2026-11-29

### Hinzugefügt
- Englische Oberfläche. Die Sprache folgt der Systemsprache und lässt sich über das Menü
  „Sprache / Language“ festlegen (wirksam nach Neustart). Auch CLI-, Protokoll- und
  Validierungsmeldungen sowie die Qt-Standardknöpfe sind übersetzt.
- Englischsprachiges Beispiel `examples/cli_quickstart/` für die Nutzung ohne GUI
  (`validate`, `keys`, `run`), ohne Bild-Assets; wird in der CI mitvalidiert.
- Englische Projektdokumentation: `README.md` ist jetzt Englisch (deutsche Fassung in
  `README.de.md`), dazu `CONTRIBUTING.md`, `SECURITY.md`, Issue- und PR-Vorlagen sowie
  eine englische Anleitung zum Grim-Dawn-Beispiel.
- Doppelklick: Überall, wo ein Linksklick wählbar ist (*Mausklick*, *Bild suchen &
  klicken*), gibt es jetzt „Doppelklick links“ (Feld `double_click`).
- Multi-Monitor: Die Bildsuche kann auf einen bestimmten Monitor beschränkt werden
  (Suchbereich „Bestimmter Monitor“, `area: "monitor"` + `monitor`). Der Bildschirm-Picker
  zeichnet die Monitore mit Nummer ein und zeigt Monitor-Koordinaten, die Treffer-Meldung
  nennt den Monitor, und `inputforge-cli monitors` listet alle erkannten Monitore auf.

### Behoben
- Strg/Alt/Shift/Win, die der Nutzer vom Trigger noch hält (z. B. bei `ctrl+f1`), wirken
  nicht mehr auf gesendete Tasten, getippten Text und Klicks. Vorher kam etwa ein getipptes
  `w` als Strg+W an und schloss das Fenster, oder Alt+Leertaste öffnete das Fenstermenü.
  Die Modifier werden während des Sendens losgelassen und danach wiederhergestellt, bei
  Alt/Win ohne dass ein Menü aufgeht.
- Windows: Zeichen auf der AltGr-Ebene (`@`, `€`, `{`, `}`, `[`, `]`, `\`, `|`, `~` auf
  QWERTZ) werden wie von einer echten Tastatur mit rechtem Alt gesendet. Vorher kamen sie als
  Strg+Alt+Taste an, was manche Programme als Strg-Kürzel werteten (`@` → Strg+Q = Beenden).

### Geändert
- Profil-Schema-Version 2 (neue Felder `double_click` und `monitor`). Ältere Profile werden
  beim Laden automatisch migriert; mit dieser Version gespeicherte Profile lassen sich in
  älteren Versionen nicht mehr öffnen.
- „Jetzt testen“ in der Bildsuche verwendet bei *Bereich* ohne Zielfenster nun – wie zur
  Laufzeit – absolute Bildschirmkoordinaten statt des ganzen Bildschirms.
- Eindeutige Beschriftungen: „Neu“ in der Werkzeugleiste heißt jetzt „Neues Profil“
  (dazu „Profil öffnen…“), der Knopf unter der Makroliste „+ Neues Makro“. Die Knöpfe zum
  Duplizieren und Löschen von Makros und Schritten haben Tooltips.

## [0.1.0] – 2026-11-24

### Hinzugefügt
- Engine mit den Laufmodi Einmal, Toggle, Halten und Wiederholen (Anzahl/Dauer), Intervall
  und Mehrfachbelegung.
- Aktionen: Taste/Chord, Tastenfolge, Mausklick, Maus bewegen (absolut/relativ), Warten
  (mit Zufallsanteil), Bild suchen und klicken, Fenster aktivieren, Makro ausführen.
- Windows-Backend: SendInput mit Scancodes, Low-Level-Tastatur-/Maus-Hooks mit
  Unterdrückung, DPI-Awareness, 1-ms-Timer.
- Linux/X11-Backend ohne Root: XTest (Senden), XRecord (Hotkeys, mit Echo-Filter und
  Autorepeat-Entprellung), EWMH (Fenster). Einschränkungen in `docs/SPEC.md` §5.3.
- Startprüfung unter Linux auf `libxcb-cursor0` mit klarer Fehlermeldung.
- Bildsuche mit OpenCV (Graustufen, Alpha-Maske, Suchregion, Warten bis sichtbar).
- Qt-Oberfläche: Makro-Editor, Schritt-Dialoge, Hotkey-Aufnahme, Bildschirm-Picker zum
  Ausschneiden von Vorlagen, Live-Test, Tray, Toasts, Protokoll.
- Profile als versioniertes JSON mit Validierung und atomarem Speichern.
- CLI (`validate`, `run`, `keys`), PyInstaller-Builds für Windows und Linux, CI (inkl. Xvfb) und Release-Workflow.
- Beispielprofil: Grim Dawn (Übersetzung des ursprünglichen AHK-Skripts).

# Notenrechner Diplomstudium gD Polizei (Saarland)

Installierbare Web-App zur Berechnung von Studienzielen, Vornote und Abschlussnote im Diplomstudium gehobener Polizeivollzugsdienst an der FHSV Saarland, nach der APO g. D. Pol. vom 13.09.2024 (ab Jahrgang P46).

App öffnen: https://jupa65.github.io/notenrechner-gd-pol-SL/

<img src="qr/qr-app.png" alt="QR-Code zur App" width="220">

Am Handy die Seite öffnen und „Zum Startbildschirm hinzufügen“ wählen. Danach startet der Rechner wie eine App, auch offline.

## In ILIAS (FHoeD)

Der Rechner steht zusätzlich als HTML-Lernmodul in ILIAS bereit: https://fhoed.iliasnet.de/goto.php/htlm/7107315 (sichtbar, sobald das Modul freigeschaltet ist und Leserecht besteht).

<img src="qr/qr-ilias.png" alt="QR-Code zum Notenrechner in ILIAS" width="180">

Das fertige Paket zum Hochladen liegt unter `ilias/Notenrechner_ILIAS-Lernmodul.zip` (in ILIAS als „Lernmodul HTML“ anlegen, ZIP im Dateiverzeichnis hochladen und entpacken, Startdatei `index.html`). Die ILIAS-Fassung arbeitet ohne Service Worker; Rechnung, Datenschutz und Export sind identisch.

Nach jeder Änderung an `index.html`, `app.js` oder `vendor/docx.umd.js` das Paket neu bauen (im Projektordner):

```
python werkzeuge/ilias_paket_bauen.py
```

## Funktionen

- Grundstudium, Hauptstudium I und II mit Studienziel-Prüfung nach § 13
- Vornote nach § 29 I Nr. 1 (Aufsichtsarbeiten GS ×1, HS I ×2, HS II ×3, weitere Leistungsnachweise ×1)
- Laufbahnprüfung mit Bestehensregeln nach §§ 21, 25, 27
- Abschlussnote: Vornote 20 %, Diplomarbeit 10 %, schriftlich 40 %, mündlich 30 %
- Kaufmännische Rundung auf zwei Stellen (§ 28 II), Notengrenzen nach § 29 II
- Zielrechner: aus der Zielnote ein gleicher Mindestschnitt für jeden noch offenen Studienabschnitt; Wunschschnitte je Abschnitt änderbar, die übrigen werden ausgeglichen; je Abschnitt steht, wie viele Punkte in den offenen Arbeiten nötig sind (bewusst ohne Anzeige, wie viel ein Punkt je Klausur bringt)
- Export als PDF-Bericht (Noten je Studienabschnitt, Rechenwege, Studienziele, Vornote, Laufbahnprüfung, Abschlussnote, Erläuterungen) oder als Word-Datei

## Datenschutz

Voreinstellung: Der Rechner speichert nichts. Eingaben stehen nur im Arbeitsspeicher und sind beim Schließen der Seite weg. Erst mit dem Häkchen „Eingaben auf diesem Gerät speichern“ legt der Browser einen einzigen Eintrag (`notenrechner-gd-pol-apo2024`) im lokalen Speicher (localStorage) ab; ohne Häkchen wird er sofort gelöscht. Der Knopf „Alle Daten von diesem Gerät löschen“ entfernt Eintrag, Offline-Kopie und Service Worker.

Es werden keine Noten an einen Server übertragen, und dieses Repository enthält keine Noten. Die App lädt keine Inhalte von Drittanbietern (Schriften und Bibliotheken liegen im Repository), nutzt eine Content-Security-Policy und prüft gespeicherte Daten beim Laden. PDF und Word werden lokal im Browser erzeugt.

## Gewichtung im Hauptstudium (Auskunft Prüfungsamt, Oktober 2026)

Für das Bestehen eines Studienabschnitts (HS I und HS II) zählen die 2 Aufsichtsarbeiten und die 3 Leistungsnachweise je einfach. In der Vornote zählen die Aufsichtsarbeiten HS I zweifach und HS II dreifach, die Leistungsnachweise einfach.

Diese private Modellrechnung ist ohne Gewähr und rechtliche Bindung. Maßgeblich ist die Festsetzung durch den Fachbereich und das Prüfungsamt.

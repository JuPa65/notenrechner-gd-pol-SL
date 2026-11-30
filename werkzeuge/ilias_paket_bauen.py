"""Baut das ILIAS-Paket (ilias/Notenrechner_ILIAS-Lernmodul.zip) aus der aktuellen App neu.

Aufruf im Projektordner:  python werkzeuge/ilias_paket_bauen.py

Die ILIAS-Fassung ist die normale App mit diesen Abweichungen:
- index.html ohne Manifest und App-Symbole (keine Installation als App)
- app.js ohne Service Worker (kein Offline-Speicher)
- zwei Datenschutzsaetze ohne Hinweis auf die Offline-Kopie
Ersetzt werden im Paket index.html, app.js und vendor/docx.umd.js; alle anderen Eintraege
(Schriften, Symbol, jsPDF) bleiben unveraendert. Findet das Programm eine Stelle nicht
eindeutig, bricht es ab und laesst das Paket unangetastet.
"""
import os
import zipfile

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIP_ALT = os.path.join(PROJEKT, "ilias", "Notenrechner_ILIAS-Lernmodul.zip")
ZIP_NEU = ZIP_ALT + ".neu"


def lies(name):
    with open(os.path.join(PROJEKT, name), encoding="utf-8") as f:
        return f.read()


def ersetze(text, alt, neu, wo):
    if text.count(alt) != 1:
        raise SystemExit("Stelle nicht eindeutig gefunden in " + wo + ": " + alt[:60])
    return text.replace(alt, neu)


html = lies("index.html")
for zeile in ('<meta name="apple-mobile-web-app-capable" content="yes">\n',
              '<meta name="mobile-web-app-capable" content="yes">\n',
              '<meta name="apple-mobile-web-app-title" content="Notenrechner">\n',
              '<link rel="manifest" href="manifest.webmanifest">\n',
              '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n'):
    html = ersetze(html, zeile, "", "index.html")
html = ersetze(html, "abgelegt hat: deine Eingaben und die Offline-Kopie der App.</p>",
               "abgelegt hat: deine Eingaben.</p>", "index.html")
html = ersetze(html, " Die Offline-Kopie im Cache-Speicher enth&#228;lt nur die Programmdateien, keine Noten.</p>",
               "</p>", "index.html")

app = lies("app.js")
app = ersetze(app, 'if("serviceWorker" in navigator){addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));}',
              "/* ILIAS-Fassung: ohne Service Worker */", "app.js")

with open(os.path.join(PROJEKT, "vendor", "docx.umd.js"), "rb") as f:
    docx = f.read()
NEU = {"index.html": html.encode("utf-8"), "app.js": app.encode("utf-8"), "vendor/docx.umd.js": docx}

gefunden = set()
with zipfile.ZipFile(ZIP_ALT) as alt, zipfile.ZipFile(ZIP_NEU, "w") as ziel:
    for info in alt.infolist():
        daten = NEU.get(info.filename)
        if daten is None:
            daten = alt.read(info.filename)
        else:
            gefunden.add(info.filename)
        ziel.writestr(info, daten, compress_type=info.compress_type)
if gefunden != set(NEU):
    os.remove(ZIP_NEU)
    raise SystemExit("Nicht alle Dateien im Paket gefunden: " + str(set(NEU) - gefunden))

with zipfile.ZipFile(ZIP_NEU) as z:
    assert z.testzip() is None
    for n, d in NEU.items():
        assert z.read(n) == d
    print("Eintraege:", len(z.infolist()))
os.replace(ZIP_NEU, ZIP_ALT)
print("ILIAS-Paket neu gebaut:", ZIP_ALT)

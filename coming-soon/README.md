# Coming-Soon-Seite

Die Seite selbst ist eine einzige HTML-Datei: `dist/index.html`. Daneben liegen nur Dateien für Suchmaschinen und geteilte Links. Schriften, Bilder und Töne stecken darin, die Seite lädt nichts von anderen Servern, setzt keine Cookies und speichert nichts.

**Ansehen:** `dist/index.html` im Browser öffnen.
**Online stellen:** alle Dateien aus `dist/` in den Ordner `LNDNR` auf dem Strato-Webspace laden.

## Ändern

1. `src/seite.html` bearbeiten.
2. Neu bauen: `python3 build.py` (braucht nur Python 3).
3. `dist/index.html` prüfen und mit einchecken.

`dist/index.html` nicht direkt bearbeiten, der nächste Build überschreibt sie.

| Das soll sich ändern | Hier in `src/seite.html` suchen |
| --- | --- |
| Getippte Sätze | `const ZEILEN=` |
| Mailadresse und Links | `<nav` |
| Imprint und Datenschutzerklärung | `<dialog id="impressum"` |
| Titel und Beschreibung für Google | `<title>` und `name="description"` |
| Zeile mit den Leistungen | `class="angebot"` |
| Vorschau beim Teilen (LinkedIn, WhatsApp) | `og:` |
| Strukturierte Daten (Studio, Person, Leistungen, Profile) | `application/ld+json` |
| Farben | `:root{` |
| Lautstärke und Dumpfheit im Hintergrund | `const HINTERGRUND=` |
| Reihenfolge der Hintergrundszenen | `const SZENEN=` |

Zu den Sätzen: Der erste und der letzte müssen „Multimediale Wunderwaffe.“ bleiben, damit der Übergang in der Schleife stimmt. `\uE000` steht für das Bitcoin-Zeichen. Sätze ab 35 Zeichen laufen am Handy automatisch etwas kleiner; viel länger als der Bitcoin-Satz sollten sie nicht werden.

## Dateien in `src/`

- `seite.html`: Aufbau, Gestaltung und Programm der Seite. Platzhalter wie `@@GEO@@` füllt `build.py`.
- `logo.json`: Umrisse des Logos für die Animation
- `szenen/`: Bildreihen für Bühne, Code, Kamera und Regie. Workflow und Schnitt zeichnet die Seite selbst.
- `klang.json`: Töne als MP3, erzeugt mit ElevenLabs
- `statisch/`: Vorschaubild für geteilte Links, Logo, `robots.txt` und `sitemap.xml`. `build.py` kopiert sie nach `dist/`.
- `schriften/`: Space Grotesk und Space Mono. Die `kurz`-Dateien enthalten nur die nötigen Zeichen. Braucht ein neuer Satz mehr, nimmt `build.py` von selbst die vollständige Space Mono.

## Vor dem Livegang

- Mit dem Hoster einen Vertrag zur Auftragsverarbeitung abschließen und den Hosting-Absatz der Datenschutzerklärung prüfen.
- Kommen Statistik, Formulare oder eingebettete Videos dazu, muss die Datenschutzerklärung ergänzt werden.
- Auf einem echten iPhone in Safari testen, auch mit Ton.

#!/usr/bin/env python3
"""Baut aus src/ die fertige Seite in dist/. Braucht nur Python 3, keine Pakete."""
import base64
import json
import re
import shutil
from pathlib import Path

HIER = Path(__file__).resolve().parent
SRC = HIER / "src"

# Zeichen, die in der verkleinerten Space Mono stecken (\ue000 steht für das Bitcoin-Zeichen)
KURZ = set(" !,-./0123456789:<>?@ABCDEFGIKLMNOPTWZ_abcdefghiklmnoprstuvwxzÄÖÜßäöü\ue000")


def b64(pfad):
    return base64.b64encode((SRC / pfad).read_bytes()).decode()


seite = (SRC / "seite.html").read_text(encoding="utf-8")
saetze = json.loads(re.search(r"const ZEILEN=(\[.*?\]);", seite)[1])
fehlend = set("".join(saetze)) - KURZ
mono = "space-mono-400.woff2" if fehlend else "space-mono-400-kurz.woff2"

teile = {
    "@@GEO@@": json.dumps(json.loads((SRC / "logo.json").read_text()), separators=(",", ":")),
    "@@FONT@@": b64("schriften/space-grotesk-300-kurz.woff2"),
    "@@MONO@@": b64(f"schriften/{mono}"),
    "@@KLANG@@": (SRC / "klang.json").read_text(),
    **{f"@@{n}@@": b64(f"szenen/{n}.jpg") for n in ("stage", "code", "kamera", "regie")},
}
for marke, inhalt in teile.items():
    assert marke in seite, f"{marke} fehlt in seite.html"
    seite = seite.replace(marke, inhalt)

ziel = HIER / "dist" / "index.html"
ziel.parent.mkdir(exist_ok=True)
ziel.write_text(seite, encoding="utf-8")
# Vorschaubild, Logo, robots.txt und sitemap.xml unverändert übernehmen
for datei in sorted((SRC / "statisch").iterdir()):
    shutil.copyfile(datei, ziel.parent / datei.name)
print(f"{ziel.relative_to(HIER)}: {len(seite.encode()) // 1024} KB, {len(saetze)} Sätze, Schrift {mono}")

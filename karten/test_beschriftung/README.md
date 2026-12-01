# Testkarte «TEST Beschriftung» (Edge 1040)

Kleine Testkarte (32 KB), die **in einem einzigen Gerätetest** klären soll, welche Beschriftungen das Edge 1040 zeigt und ob es Schriftgrössen aus der TYP-Datei übernimmt. Anlass: Gerätetest der Edge-Karte vom 2026-12-01 (Gipfelnamen unsichtbar, Ortsnamen alle gleich gross, Bern erscheint nicht früher als andere Orte). Die Karte ist **durchsichtig** und liegt über der Hauptkarte «SwissTOPO Vector Edge»; sie enthält nur Testobjekte.

| Datei | Grösse | SHA-256 |
|---|---|---|
| `test_beschriftung.img` | 32'768 Byte | `b5a6dfdcf5a1ad1e8cc92145a276e0d844229eab39fba007a6fa4a3a73220a3d` |

Die Datei enthält **zwei Karten**, die im Gerätemenü getrennt erscheinen:

| Menüname | Family-ID | Kartennummern | Inhalt |
|---|---|---|---|
| «TEST Beschriftung A» | 3909 | 63990001 (Grindelwald), 63990002 (Bern) | Varianten **mit** TYP-Eintrag (Schriftgrösse, Farbe, Symbol), Ebenen-Anzeiger E0–E4, Gletscher G1/G2 |
| «TEST Beschriftung B» | 3908 | 63990011 (Grindelwald), 63990012 (Bern) | Varianten **ohne** TYP (Garmin-Standarddarstellung je Typ, z. B. Punkt-Symbole der Orte) |

Zwei Karten sind nötig, weil ein Typ (z. B. Stadttyp 0x0400) in einer Karte nur eine TYP-Definition haben kann und mkgmap bei Stadttypen keine Untertypen erlaubt. Die Family-IDs 3908/3909 kommen sonst nirgends vor; die Hauptkarte (3900) bleibt unberührt.

## Installieren und wieder entfernen

1. `test_beschriftung.img` nach `Garmin/` auf das Edge kopieren (Name egal, Endung `.img`).
2. Am Edge unter Karte → Karteninformationen/Kartenauswahl «TEST Beschriftung A» **und** «TEST Beschriftung B» einschalten. «SwissTOPO Vector Edge» eingeschaltet lassen.
3. **Höhenlinien-Overlay für den ersten Durchgang ausschalten** (seine Zahlen konkurrieren um den Platz; wer Zeit hat, prüft am Ende mit Overlay noch einmal Spalte 1 und 3).
4. Einstellungen notieren: Kartentext/Textgrösse und Kartendetail (am besten «Normal»/«Standard»), Positionsformat.
5. Nach dem Test die Datei **löschen** (sie gehört nicht in die endgültige Kartensammlung).

## Wo und wie schauen

Zwei gleich aufgebaute Raster: **Grindelwald** (Nordwestecke 7.880 °E / 46.680 °N, zwischen Lauterbrunnen, Männlichen und Grindelwald) und **Bern** (Nordwestecke 7.360 °E / 46.975 °N, über Bümpliz bis Bern Mitte). Lageplan: `docs/vergleich/test_beschriftung.png`. Sieben Spalten im Abstand von 1,8 km, Zeilen 450 m; jede Beschriftung beginnt mit der Variantennummer («V20 Eiger 3967», «V44 Bern»). Grindelwald testet die Lage im Gebirge (wie die Gipfel), Bern die Lage zwischen echten Ortsnamen.

- **Spalte 1 (V1–V12)** und **Spalte 2 (V13–V23):** Text «Vn Eiger 3967» auf verschiedenen Punkttypen (POI, Region, Stadttyp, mit/ohne TYP).
- **Spalte 3 (V24–V31):** derselbe Text auf unsichtbaren Linien (1,2 km waagrecht, V27 nur 250 m) und fast durchsichtigen Flächen (graues Punktraster, V29/V30 klein, V31 grösser).
- **Spalten 4 und 5 (V41–V57):** «Vn Bern» auf allen Stadttypen 0x0100–0x1100 **ohne TYP** (Karte B): zeigt, ob das Edge je Typ eine eigene Grösse oder Mindest-Zoomstufe hat. Ein kleines Garmin-Ortssymbol neben dem Text ist normal.
- **Spalte 6 (V61–V68):** «Vn Bern» auf Stadttypen **mit TYP-Schrift** Large/Normal/Small/ohne; **V66 und V67 sind rot**: Erscheinen sie rot, liest das Edge die TYP-Schriftangaben überhaupt.
- **Spalte 7 (V71–V78):** «Vn Bern» als Linienbeschriftung mit verschiedenen TYP-Schriften (V75 rot) und auf Strassentypen 0x01/0x04/0x06 (unsichtbar).
- **Ebenen-Anzeiger E0–E4** (violett, zwei Zeilen über Spalte 1, jeweils 2,4 km lang): je Zoomstufe ist genau **eine** Zeile sichtbar, «E0 Ebene 0 Aufl 24» bis «E4 Ebene 4 Aufl 18». Damit lässt sich ablesen, welche Kartenebene das Edge bei welchem Massstab zeichnet (die Hauptkarte hat dieselben Ebenen 24/22/21/20/18; Bern steht dort ab Ebene 4, Orte ab 10'000 Einwohnern ab Ebene 3). Ist auch weit herausgezoomt nie «E4» zu sehen, zeichnet das Gerät die gröbste Ebene nicht, und «Bern früher» ist mit Ebenen nicht erreichbar.
- **G1/G2 (nur Grindelwald, am Oberen Grindelwaldgletscher östlich von Grindelwald, um 8.10–8.14 °E / 46.60–46.64 °N):** echter Gletschername als Flächenbeschriftung (G1, Umriss der Namensfläche aus swissTLM3D, fast durchsichtig) und als Linienbeschriftung (G2, 1,4 km waagrecht).

Alle Testobjekte stehen in allen Ebenen (Auflösung 18), ausser E0–E4. **Zoomstufen** zum Durchgehen (Massstabsbalken unten rechts): 5 km, 3 km, 2 km, 1,2 km, 800 m, 500 m, 300 m, 200 m, 120 m. Bei jeder Stufe notieren: welche E-Zeile, welche V-Nummern lesbar sind. Zusätzlich je eine Variante pro Gruppe **antippen**: zeigt das Edge den Namen (oder wie beim Gletscher am 2026-12-01 nur Koordinaten)?

## Checkliste (ausgefüllt nach dem Gerätetest vom 2026-12-01, 24 Bildschirmfotos)

Ebenen-Anzeiger:

| Massstabsbalken | 5 km | 3 km | 2 km | 1,2 km | 800 m | 500 m | 300 m | 200 m | 120 m |
|---|---|---|---|---|---|---|---|---|---|
| sichtbare E-Zeile (Grindelwald) | – | – | – | – | – | – | – | – | – |
| sichtbare E-Zeile (Bern) | nicht gesehen | nicht gesehen | nicht gesehen | nicht gesehen | nicht gesehen | nicht gesehen | – | – | – |

Varianten: «sichtbar» = ja/nein je Gebiet; «ab» = grösster Massstabsbalken, bei dem der Text erscheint; «Grösse» = klein/mittel/gross im Vergleich zu den Ortsnamen der Hauptkarte; Bemerkung z. B. Farbe, Symbol, abgeschnitten, Antippen zeigt Namen.

| V | Karte | Typ | Text | Was | sichtbar Grindelwald | sichtbar Bern | ab | Grösse / Bemerkung |
|---|---|---|---|---|---|---|---|---|
| V1 | B | `0x6616` | V1 Eiger 3967 | POI Gipfel 0x6616 ohne TYP (Garmin-Gipfelsymbol) | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V2 | B | `0x6616` | V2 Eiger | POI Gipfel 0x6616 ohne TYP, Höhe mit Garmin-Höhencode (mkgmap height-Filter, Gerät rechnet in m/ft um) | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V3 | A | `0x6614` | V3 Eiger 3967 | POI 0x6614 mit TYP: Kreuz und SmallFont (wie Gipfel der Hauptkarte) | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V4 | A | `0x6613` | V4 Eiger 3967 | POI 0x6613 mit TYP: durchsichtig, LargeFont | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V5 | B | `0x6600` | V5 Eiger 3967 | POI 0x6600 ohne TYP (Typ der Flur- und Gletschernamen der Hauptkarte) | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V6 | B | `0x6300` | V6 Eiger 3967 | POI Höhenkote 0x6300 ohne TYP | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V7 | B | `0x6400` | V7 Eiger 3967 | POI 0x6400 ohne TYP | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V8 | A | `0x6408` | V8 Eiger 3967 | POI 0x6408 mit TYP: rotes Quadrat, NormalFont | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V9 | B | `0x2f06` | V9 Eiger 3967 | POI 0x2f06 ohne TYP | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V10 | A | `0x2f08` | V10 Eiger 3967 | POI 0x2f08 mit TYP: rotes Quadrat, NormalFont | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V11 | B | `0x2800` | V11 Eiger 3967 | POI 0x2800 ohne TYP (Garmin-Typ «Beschriftung») | nicht im Bild | nein | – | Spalte 1 bei 2 km und 1,2 km im Bild, nur V12 beschriftet |
| V12 | A | `0x2801` | V12 Eiger 3967 | POI 0x2801 mit TYP: durchsichtig, LargeFont | ja? | ja | 5 km | klein, **dunkelblau** (TYP sagt schwarz/LargeFont); bis 1,2 km gesehen; Grindelwald: dunkelblaues «…ger 3967» bei 5 km, vermutlich V12 |
| V13 | B | `0x1e00` | V13 Eiger 3967 | 0x1e00 ohne TYP (Region; laut mkgmap-Liste auf vielen neuen Geräten grosse Schrift) | nicht im Bild | **ja** | 5 km | gross wie die Ortsnamen, schwarz; 5 km bis 300 m |
| V14 | A | `0x1e01` | V14 Eiger 3967 | 0x1e01 mit TYP: durchsichtig, LargeFont | nicht im Bild | **ja** | 2 km | wie V13 (TYP-LargeFont ohne sichtbaren Unterschied); 2 km bis 300 m |
| V15 | B | `0x1c00` | V15 Eiger 3967 | 0x1c00 ohne TYP (Region) | nicht im Bild | nein | – | Zeile zwischen V14 und V17 bei 3 km bis 300 m im Bild |
| V16 | B | `0x1d00` | V16 Eiger 3967 | 0x1d00 ohne TYP (Region) | nicht im Bild | nein | – | wie V15 |
| V17 | B | `0x1f00` | V17 Eiger 3967 | 0x1f00 ohne TYP (Region) | nicht im Bild | **ja** | 3 km | wie V13; 3 km bis 300 m |
| V18 | A | `0x11400` | V18 Eiger 3967 | erweiterter Punkt 0x11400 mit TYP: durchsichtig, LargeFont (wie Gebietsnamen der Hauptkarte) | nicht im Bild | nein | – |  |
| V19 | B | `0x0c00` | V19 Eiger 3967 | Stadttyp 0x0c00 ohne TYP (Typ der kleinen Orte der Hauptkarte, dort mit TYP sichtbar) | nicht im Bild | **ja** | 2 km | wie V13; 2 km bis 800 m |
| V20 | B | `0x0f00` | V20 Eiger 3967 | Stadttyp 0x0f00 ohne TYP (Typ der Gipfelnamen der Hauptkarte, dort mit TYP unsichtbar) | nicht im Bild | nein | – | Zeilen zwischen V19 und V12 bei 2 km und 1,2 km im Bild |
| V21 | A | `0x0f00` | V21 Eiger 3967 | 0x0f00 mit TYP genau wie in der Hauptkarte (9x2 durchsichtig, NormalFont) | nicht im Bild | nein | – | Zeilen zwischen V19 und V12 bei 2 km und 1,2 km im Bild |
| V22 | A | `0x1000` | V22 Eiger 3967 | 0x1000 mit TYP: 2x2 durchsichtig, NormalFont | nicht im Bild | nein | – | Zeilen zwischen V19 und V12 bei 2 km und 1,2 km im Bild |
| V23 | A | `0x0c00` | V23 Eiger 3967 | 0x0c00 mit TYP genau wie in der Hauptkarte (2x2 durchsichtig, SmallFont) | nicht im Bild | nein | – | Zeilen zwischen V19 und V12 bei 2 km und 1,2 km im Bild |
| V24 | A | `0x10f00` | V24 Eiger 3967 | unsichtbare Linie 0x10f00 (1,2 km waagrecht), Schrift Standard | nicht im Bild | unklar | – | 500 m: am rechten Rand ein angeschnittenes, von Symbolen verdecktes «V… Eige…» auf Höhe der Zeile V24 |
| V25 | A | `0x10f01` | V25 Eiger 3967 | unsichtbare Linie 0x10f01, LargeFont | nicht im Bild | nein | – | bei 800 m im Bild, keine Schrift |
| V26 | A | `0x1f` | V26 Eiger 3967 | unsichtbare Standardlinie 0x1f (Fluss), NormalFont | nicht im Bild | nein | – | bei 800 m im Bild, keine Schrift |
| V27 | A | `0x10f00` | V27 Eiger 3967 | unsichtbare Linie 0x10f00, nur 250 m lang (kürzer als der Text) | nicht im Bild | nein | – | bei 800 m im Bild, keine Schrift |
| V28 | A | `0x10f02` | V28 Eiger 3967 | unsichtbare Linie 0x10f02, SmallFont blau (Gewässer-/Gletscherschrift) | nicht im Bild | **ja** | 3 km | Linienschrift; bei 1,2 km **blau** (TYP-Farbe greift), bei 800/500 m dunkel (unklar) |
| V29 | A | `0x10f00` | V29 Eiger 3967 | kleine Fläche 0x10f00 (400 x 200 m, fast durchsichtiges Punktmuster), NormalFont blau | nicht im Bild | nein | – | 500 m: Stelle im Bild, keine Schrift |
| V30 | A | `0x3c` | V30 Eiger 3967 | kleine Standardfläche 0x3c (See), fast durchsichtig, Schrift Standard | nicht im Bild | **ja** | 500 m | Standardfläche 0x3c, am Rand angeschnitten |
| V31 | A | `0x10f01` | V31 Eiger 3967 | grössere Fläche 0x10f01 (1,5 km x 400 m), fast durchsichtig, LargeFont blau | nicht im Bild | nicht im Bild | – |  |
| V41 | B | `0x0100` | V41 Bern | Stadttyp 0x0100 ohne TYP | Punkt | **ja** | 1,2 km | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V42 | B | `0x0200` | V42 Bern | Stadttyp 0x0200 ohne TYP | Punkt | **ja** | 500 m | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V43 | B | `0x0300` | V43 Bern | Stadttyp 0x0300 ohne TYP | Punkt | **ja** | 500 m | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V44 | B | `0x0400` | V44 Bern | Stadttyp 0x0400 ohne TYP | Punkt | **ja** | 500 m | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V45 | B | `0x0500` | V45 Bern | Stadttyp 0x0500 ohne TYP | Punkt | **ja** | 2 km | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V46 | B | `0x0600` | V46 Bern | Stadttyp 0x0600 ohne TYP | Punkt | **ja** | 500 m | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V47 | B | `0x0700` | V47 Bern | Stadttyp 0x0700 ohne TYP | Punkt | **ja** | 500 m | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V48 | B | `0x0800` | V48 Bern | Stadttyp 0x0800 ohne TYP | Punkt | **ja** | 500 m | V41–V48 **gleich gross** (200 m, 500 m); bei 2 km und gröber meist nur grüner Punkt (Kollision); V41–V44 grosse, ab V45 kleine grüne Punkte |
| V49 | B | `0x0900` | V49 Bern | Stadttyp 0x0900 ohne TYP | Punkt | **ja** | 2 km | **kleiner** als V41–V48 (200 m, 500 m, 2 km) |
| V50 | B | `0x0a00` | V50 Bern | Stadttyp 0x0a00 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V51 | B | `0x0b00` | V51 Bern | Stadttyp 0x0b00 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V52 | B | `0x0c00` | V52 Bern | Stadttyp 0x0c00 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V53 | B | `0x0d00` | V53 Bern | Stadttyp 0x0d00 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V54 | B | `0x0e00` | V54 Bern | Stadttyp 0x0e00 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V55 | B | `0x0f00` | V55 Bern | Stadttyp 0x0f00 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V56 | B | `0x1000` | V56 Bern | Stadttyp 0x1000 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V57 | B | `0x1100` | V57 Bern | Stadttyp 0x1100 ohne TYP | Punkt | unklar | – | nur am rechten Bildrand angeschnitten («V5…»), Grösse nicht ablesbar |
| V61 | A | `0x0100` | V61 Bern | 0x0100 mit TYP: LargeFont | ja | **ja** | 5 km | wie die grossen Ortsnamen; Grindelwald bei 5 km «V61 Bern» |
| V62 | A | `0x0400` | V62 Bern | 0x0400 mit TYP: LargeFont (wie Bern/Zürich der Hauptkarte) | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild |
| V63 | A | `0x0800` | V63 Bern | 0x0800 mit TYP: NormalFont (wie Hauptkarte) | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild |
| V64 | A | `0x0a00` | V64 Bern | 0x0a00 mit TYP: SmallFont (wie Hauptkarte) | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild |
| V65 | A | `0x0b00` | V65 Bern | 0x0b00 mit TYP ohne FontStyle (Gerät wählt) | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild |
| V66 | A | `0x0d00` | V66 Bern | 0x0d00 mit TYP: LargeFont ROT (zeigt, ob das Gerät die TYP-Schrift überhaupt liest) | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild; **rot nie gesehen** |
| V67 | A | `0x0e00` | V67 Bern | 0x0e00 mit TYP: SmallFont ROT | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild; **rot nie gesehen** |
| V68 | A | `0x1100` | V68 Bern | 0x1100 mit TYP: LargeFont | nicht im Bild | nicht gesehen | – | Spalte 6 nie bei feinem Massstab im Bild |
| V71 | A | `0x10f03` | V71 Bern | unsichtbare Linie 0x10f03: SmallFont | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V72 | A | `0x10f04` | V72 Bern | unsichtbare Linie 0x10f04: NormalFont | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V73 | A | `0x10f05` | V73 Bern | unsichtbare Linie 0x10f05: LargeFont | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V74 | A | `0x10f06` | V74 Bern | unsichtbare Linie 0x10f06: ohne FontStyle | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V75 | A | `0x10f07` | V75 Bern | unsichtbare Linie 0x10f07: LargeFont ROT | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V76 | A | `0x01` | V76 Bern | unsichtbare Standardlinie 0x01 (Autobahn), ohne FontStyle | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V77 | A | `0x04` | V77 Bern | unsichtbare Standardlinie 0x04 (Hauptstrasse), ohne FontStyle | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| V78 | A | `0x06` | V78 Bern | unsichtbare Standardlinie 0x06 (Wohnstrasse), ohne FontStyle | nicht im Bild | nicht im Bild | – | Spalte 7 nie im Bild |
| G1 | A | `0x10f00` Fläche | G1 Ober Grindelwaldgletscher | echter Gletschername auf der Namensfläche (fast durchsichtig, NormalFont blau) | nicht im Bild | – | – | Grindelwald nur bei 5 km angesehen |
| G2 | A | `0x10f02` Linie | G2 Ober Grindelwaldgletscher | echter Gletschername auf unsichtbarer Linie (SmallFont blau) | nicht im Bild | – | – | wie G1 |

## Auswertung des Gerätetests vom 2026-12-01 (Edge 1040)

24 Bildschirmfotos des Nutzers (Bern bei 5 km bis 200 m, Berner Oberland bei 5 km bis 80 m), **Garmin TopoActive war parallel eingeschaltet** (vom Nutzer bestätigt). Ablesung aus den Fotos; «nein» heisst: die Stelle war im Bild, aber ohne Schrift (Kollisionsvermeidung des Geräts ist nicht auszuschliessen).

- **Beschriftet:** in grosser Schrift (wie die Ortsnamen V41–V48) V13 (0x1e00), V14 (0x1e01 mit TYP), V17 (0x1f00); in kleiner Schrift V19 (Stadttyp 0x0c00 ohne TYP) und V12 (0x2801 mit TYP, dunkelblau); die Ortsnamen V41–V49 und V61, die Linienschrift V28 (0x10f02, blau) und die Standardfläche V30 (0x3c). [Sicher]
- **Nicht beschriftet**, obwohl im Bild: die POI-Typen V1–V11 (0x6616, 0x6614, 0x6613, 0x6600, 0x6300, 0x6400, 0x6408, 0x2f06, 0x2f08, 0x2800), V15/V16 (0x1c00, 0x1d00), V18 (0x11400), **V20–V23 (0x0f00, 0x1000, 0x0c00 mit TYP)**, die Linien V25–V27 und die erweiterte Fläche V29. [Wahrscheinlich] – das erklärt die unsichtbaren Gipfelnamen der Hauptkarte (408c4d0: 0x0f00/0x1000).
- **Ortsgrössen:** V41–V48 (0x0100–0x0800) gleich gross, **V49 (0x0900) kleiner** (200 m, 500 m, 2 km). [Sicher] Ob 0x0a00–0x1100 (V50–V57) noch kleiner sind, ist nicht ablesbar (nur angeschnitten) – offen. Die grünen Punkte sind das Garmin-Ortssymbol (V41–V44 gross, ab V45 klein); bei 2 km und gröber bleiben die dicht stehenden Testorte meist nur Punkt (Kollision). V62–V68 (TYP-Schrift, V66/V67 rot) und V71–V78 waren nie bei feinem Massstab im Bild: **ob das Edge TYP-Schriftgrösse und -farbe bei Punkten übernimmt, bleibt offen**; V12 erschien dunkelblau statt TYP-schwarz [Wahrscheinlich: Punkt-Schriftfarbe aus der TYP-Datei wird nicht übernommen].
- **Ebenen-Anzeiger E0–E4: nie gesehen** (die Mitte der 2,4-km-Linien lag in keinem Foto bei passendem Massstab im Bild). Welche Kartenebene das Edge bei welchem Massstab zeichnet, ist damit **nicht geklärt**.
- **Testfeld Grindelwald «ohne Testschriften»:** Es ist in keinem Foto bei feinem Massstab zu sehen; nur bei 5 km (16:08:11) liegt es am oberen linken Rand, teilweise unter der Kopfzeile, und dort erscheinen «V61 Bern», zweimal «…Eiger 3967» (eines dunkelblau, vermutlich V12) und die Punktspalten der Stadttypen. Das Testfeld funktioniert also; es wurde nur nicht aus der Nähe angesehen. [Wahrscheinlich] G1/G2 deshalb ungeprüft.
- **Gletschernamen am Gerät stammen aus TopoActive:** sichtbar waren u. a. «Ewigschneefeld», «Kalligletscher», «Grindelwald-Fiescherfirn», «Oberes Eismeer», «Oberer Grindelwaldgletscher», «Rosenlauigletscher», «Driestgletscher» (alle türkis, mit Trennstrich); diese Schreibweisen gibt es in swissTLM3D nicht (dort «Ewigschneefäld», «Ischmeer \| Eismeer», «Fieschergletscher», «Ober Grindelwaldgletscher»). [Sicher] für diese Namen. Unsere 0x6600-Gletschernamen sind damit weiterhin nicht als sichtbar belegt.
- **«Eiger, 3970 M»** (Dreieck beim Antippen) stammt aus TopoActive: in der Edge-IMG steht beim Eiger nur der unbenannte Gipfelpunkt 0x6616 und «Eiger 3967» auf 0x0f00; «3970» kommt dort nur bei «Rottalhorn 3970» vor (rund 6 km entfernt). [Sicher]
- **Rote Bergsymbole** ohne Text: es gab sie schon vor der Testkarte (Bildschirmfotos vom 24.11., Baden, und vom 2026-12-01 14:18, Könizberg); sie gehören also nicht zu den Testvarianten. Herkunft nicht bestimmt ([Vermutung]: Garmin-Symbol für POI 0x66xx, aus unserer Karte oder aus TopoActive).

**Übernommen in die Edge-Karte (Neubau 2026-12-01 abends):** Gipfelnamen gross auf 0x1e00 (Alpiner Gipfel ab Auflösung 20, Hauptgipfel ab 21; ohne TYP wie V13) und klein auf 0x2801 (Gipfel, Haupthügel ab 22, Hügel und Felskopf 24, Strassenpässe ab 21, übrige Pässe ab 22; TYP wie V12); Gletschernamen (GELAENDENAME «Gletscher») ebenfalls 0x1f00; Stadttypen ohne TYP-Schrift (Grösse nach Typ wie V41–V49); Gemeinden ab 10'000 Einwohnern in Grossbuchstaben. Siehe README der Edge-Karte. **Nachtrag (2026-12-01 nachts, nach «TEST Schriften Baden»):** Hügel und Felskopf stehen jetzt auf Auflösung 22 (Ebene 24 erscheint am Edge erst ab 120 m), und die Grossbuchstaben der Gemeinden sind wieder entfernt (das Gerät zeigt sie ohnehin klein geschrieben).

## Was die Ergebnisse für die Hauptkarte bedeuten

- **Gipfelnamen:** Die erste sichtbare Variante aus Spalte 1–3 wird der Typ für «Eiger 3967» in der Edge-Karte. Sind nur Linien (V24–V28) lesbar, bekommen die Gipfel eine kurze unsichtbare Linie mit dem Namen. V20/V21 trennt «Stadttyp 0x0f00 geht nicht» von «die TYP-Definition (9 × 2 px durchsichtig) stört».
- **Ortsgrössen:** Unterscheiden sich V41–V57 in der Grösse, wählt das Edge die Grösse nach Typ und die Klassen werden auf diese Typen gelegt (ohne FontStyle in der TYP-Datei). Unterscheiden sich nur V61–V68, gilt die TYP-Schrift. Sind alle gleich, bleibt nur die Linienbeschriftung (V71–V75, falls sich dort die Grösse ändert) oder keine Grössenstufung.
- **Gletschernamen:** G1/V29–V31 (Fläche) oder G2/V28 (Linie). Die Hauptkarte schreibt seit diesem Stand den Gletschernamen auf die Gletscherfläche selbst (Vollbau steht aus); zeigt das Edge Flächenbeschriftungen nicht, bleibt davon wenigstens der Name beim Antippen.

Bau: `scripts/build_testkarte_beschriftung.sh <mkgmap.jar> <arbeitsordner> <swissTLM3D-Ordner>` (Sekunden; Varianten in `scripts/make_testkarte_beschriftung.py`). mkgmap r4924, MapFailedExceptions 0, kein SEVERE; Inhalt mit eigenem RGN/LBL-Leser geprüft (Labels aller 64 Varianten und von G1/G2 in der richtigen Karte A/B, Punkte in allen fünf Ebenen; E0–E4 liegen je genau in ihrer Ebene, nachgeprüft in einem Probebau mit Standardlinientyp, weil der Leser erweiterte Linien nicht liest). Am Edge 1040 getestet am 2026-12-01 (siehe Auswertung oben). Daten der Gletscherfläche: © swisstopo (swissTLM3D).

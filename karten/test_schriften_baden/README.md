# TEST Schriften Baden

Kleine Testkarte für das Edge 1040: zeigt **nur Schriften**, mit denselben Punkttypen, Auflösungen und TYP-Einstellungen wie die
Edge-Hauptkarte (Stand Commit 28a7c3a). Damit lässt sich am Gerät ablesen, ab welchem Massstabsbalken welche Schrift erscheint und
wie gross sie ist.

- Datei: `test_schriften_baden.img` (Karte «TEST Schriften Baden», Family-ID 3907, Kartennummer 63980001, durchsichtig)
- Lageplan: [`docs/vergleich/test_schriften_baden.png`](../../docs/vergleich/test_schriften_baden.png) (Position jeder Schrift, Spaltenüberschriften)
- Bau: `scripts/build_testkarte_schriften.sh <mkgmap.jar> <Arbeitsordner> <swissTLM3D-Ordner> <swissBOUNDARIES3D.gpkg>`
  (Generator `scripts/make_testkarte_schriften.py`)

## Installation

1. `test_schriften_baden.img` nach `/Garmin` auf das Edge kopieren (neben die anderen Karten, Dateiname nicht ändern).
2. Am Gerät unter Karteneinstellungen **Hauptkarte und TopoActive ausschalten**, nur «TEST Schriften Baden» einschalten.
3. Karte im Raum Baden öffnen (ca. 8.25-8.41 °E, 47.43-47.52 °N), mit dem Lageplan vergleichen, hinein- und herauszoomen und in der
   Tabelle unten eintragen, ab welchem Massstabsbalken (z. B. 2 km, 1 km, 500 m) jede Schrift erscheint und ob sie gross oder klein ist.
4. Danach die Datei wieder aus `/Garmin` löschen und die Hauptkarte wieder einschalten.

## Aufbau

Die Schriften stehen an künstlichen Positionen in einem weiten Raster (Spalten ca. 2,8 km, Zeilen 0,7-1,7 km), damit sie sich bei
2 km Massstab nicht gegenseitig verdrängen. Die Spalten von links nach rechts, innerhalb jeder Spalte von oben nach unten von gross nach klein:

| Spalte | Inhalt |
|---|---|
| Orte 1: gross | Städte und Gemeinden ab 10'000 Einwohnern (Gemeinden in Grossbuchstaben, Stand vor dem vierten Neubau; die Hauptkarte schreibt sie jetzt normal), Quartier ab 10'000 |
| Orte 2: klein | Dörfer 2'000 bis unter 20 Einwohner, Quartier und Quartierteil |
| Berge | Gipfelklassen mit «Name Höhe» und Kreuz × |
| Pässe und Gletscher | Strassenpass, Fusspass, Gletschername (Punkt), Gletscherfläche mit Namen (zum Antippen) |
| Ebenen | Zoomstufen-Anzeiger: ein Text «Ebene 24 / 22 / 21 / 20 / 18», je Zoomstufe genau einer sichtbar (auf 0x1e00) |

Namen, Einwohnerklassen und Höhen stammen aus swissTLM3D (nur die Positionen sind künstlich). Die Objekte tragen dieselben Tags wie die
Ausgabe von `vector2mkgmap.py` und laufen durch den unveränderten Hauptkarten-Style (`mkgmap/vector/style`, Variante edge); nur die
Zoomstufen-Anzeiger sind eine zusätzliche Regel in einer Kopie des Styles. Die TYP-Datei wird mit `make_vector_typ.py edge --routing`
erzeugt (nur die Family-ID ist 3907 statt 3900). Kartenebenen wie die Hauptkarte: Auflösungen 24/22/21/20/18. «Ebene» in der Tabelle
meint die Auflösung, ab der die Schrift in der Karte steht (18 = gröbste Ebene, in allen Ebenen vorhanden; 24 = nur feinste Ebene).

## Checkliste

Spalten «sichtbar ab Massstab» und «Grösse» am Gerät ausfüllen.

| Spalte | Klasse | Beispiel | Typ | in Karte ab Ebene | sichtbar ab Massstab | Grösse gross/klein |
|---|---|---|---|---|---|---|
| Orte 1: gross | Ort > 100'000 | ZÜRICH | 0x0400 | 18 |  |  |
| Orte 1: gross | Ort > 100'000 | BASEL | 0x0400 | 18 |  |  |
| Orte 1: gross | Ort 50'000 bis 100'000 | LUZERN | 0x0500 | 18 |  |  |
| Orte 1: gross | Ort 50'000 bis 100'000 | ST. GALLEN | 0x0500 | 18 |  |  |
| Orte 1: gross | Ort 10'000 bis 49'999 | BADEN | 0x0700 | 20 |  |  |
| Orte 1: gross | Ort 10'000 bis 49'999 | WETTINGEN | 0x0700 | 20 |  |  |
| Orte 1: gross | Quartier 10'000 bis 49'999 | Oerlikon | 0x0d00 | 21 |  |  |
| Orte 2: klein | Ort 2'000 bis 9'999 | Fislisbach | 0x0800 | 20 |  |  |
| Orte 2: klein | Ort 2'000 bis 9'999 | Gebenstorf | 0x0800 | 20 |  |  |
| Orte 2: klein | Ort 1'000 bis 1'999 | Wohlenschwil | 0x0900 | 21 |  |  |
| Orte 2: klein | Ort 1'000 bis 1'999 | Boppelsen | 0x0900 | 21 |  |  |
| Orte 2: klein | Ort 100 bis 999 | Unterendingen | 0x0a00 | 21 |  |  |
| Orte 2: klein | Ort 100 bis 999 | Baldingen | 0x0a00 | 21 |  |  |
| Orte 2: klein | Ort 50 bis 99 | Vogelsang | 0x0b00 | 22 |  |  |
| Orte 2: klein | Ort 50 bis 99 | Tromsberg | 0x0b00 | 22 |  |  |
| Orte 2: klein | Ort 20 bis 49 | Vogelrüti | 0x0c00 | 22 |  |  |
| Orte 2: klein | Ort 20 bis 49 | Holzrüti | 0x0c00 | 22 |  |  |
| Orte 2: klein | Ort < 20 | Oedhus | 0x0c00 | 24 |  |  |
| Orte 2: klein | Ort < 20 | Chlosterschür | 0x0c00 | 24 |  |  |
| Orte 2: klein | Quartier 1'000 bis 1'999 | Limmat rechts | 0x0e00 | 22 |  |  |
| Orte 2: klein | Quartierteil 100 bis 999 | Oberstadt | 0x0e00 | 22 |  |  |
| Berge | Alpiner Gipfel | Eiger 3967 | 0x1e00 | 20 |  |  |
| Berge | Hauptgipfel | Rigi Kulm 1797 | 0x1e00 | 21 |  |  |
| Berge | Gipfel | Wildspitz 1580 | 0x2801 | 22 |  |  |
| Berge | Haupthuegel | Albishorn 909 | 0x2801 | 22 |  |  |
| Berge | Huegel | Lägern 866 | 0x2801 | 24 |  |  |
| Berge | Huegel | Burghorn 859 | 0x2801 | 24 |  |  |
| Berge | Felskopf | Chrinneflue 725 | 0x2801 | 24 |  |  |
| Paesse und Gletscher | Strassenpass | Grimselpass 2164 | 0x2801 | 21 |  |  |
| Paesse und Gletscher | Pass | Lägernsattel 774 | 0x2801 | 22 |  |  |
| Paesse und Gletscher | Gletschername (Punkt) | Alpligletscher | 0x1f00 | 22 |  |  |
| Paesse und Gletscher | Gletscherflaeche (Name zum Antippen) | Titlisgletscher (0.57 km2) | 0x10e00 | 20 |  |  |
| Ebenen | Zoomstufen-Anzeiger | Ebene 24 | 0x1e00 | 24 (nur dort) |  |  |
| Ebenen | Zoomstufen-Anzeiger | Ebene 22 | 0x1e00 | 22 (nur dort) |  |  |
| Ebenen | Zoomstufen-Anzeiger | Ebene 21 | 0x1e00 | 21 (nur dort) |  |  |
| Ebenen | Zoomstufen-Anzeiger | Ebene 20 | 0x1e00 | 20 (nur dort) |  |  |
| Ebenen | Zoomstufen-Anzeiger | Ebene 18 | 0x1e00 | 18 (nur dort) |  |  |
| Berge | Kreuz zu Alpiner Gipfel | × | 0x6616 | 20 |  |  |
| Berge | Kreuz zu Hauptgipfel | × | 0x6616 | 21 |  |  |
| Berge | Kreuz zu Gipfel, Haupthügel, Hügel, Felskopf | × | 0x6616 | 22 |  |  |
| Pässe und Gletscher | Kreuz zu Strassenpass | × | 0x6615 | 21 |  |  |
| Pässe und Gletscher | Kreuz zu Pass (Fusspass) | × | 0x6615 | 22 |  |  |

Hinweise: «in Karte ab Ebene» ist der Stand der Datei (mit `imgpts.py` aus der IMG gelesen; die Fläche nach der Style-Regel); ab welchem
Massstabsbalken das Gerät eine Ebene tatsächlich zeichnet, zeigen die Ebenen-Anzeiger. Das Kreuz × steht auf demselben Punkt wie der
Name (wie in der Hauptkarte); Schrift am Kreuz hat die TYP-Datei (SmallFont), die Namen auf 0x1e00 und 0x1f00 haben keinen TYP-Eintrag.

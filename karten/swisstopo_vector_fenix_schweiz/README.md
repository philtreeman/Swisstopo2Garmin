# SwissTOPO Vector Fenix, ganze Schweiz

**Blockfelder** (swissTLM3D «Felsbloecke» 0x10e10, «Felsbloecke locker» 0x10e11) haben seit dem Neubau vom 2026-11-25 ein eigenes 32 × 32-Muster aus kleinen schwarzen Blockumrissen (ca. 9 % bzw. 5 %, wie die Landeskarte 1:25 000) und sind nicht mehr mit Fels (0x52) zusammengelegt. Das Muster ist **nicht lagetreu** (Zufallsverteilung je Kachel, keine einzelnen Blöcke) und **auf dem Gerät ungeprüft**; Vorschau `../../docs/vergleich/legende_vorschau_bloecke.png`.

`swisstopo_vector_fenix_schweiz.img` (291'209'216 Byte = 278 MiB, Family-ID 3901, Name im Gerätemenü **«SwissTOPO Vector Fenix»**) aus swissTLM3D 2026-02. Neu gebaut am 2026-12-01 abends (Gletscherfarbe `#F2F9FE`; Grösse wieder byte-gleich wie bei den Bauten vom 2026-12-01 mittags und 2026-11-25, Inhalt neu; 2026-11-24: 291'241'984 Byte) mit `VARIANT=fenix ROUTING=1 scripts/build_vector.sh` (153 Kacheln à 6 × 4 Blöcke ≈ 20 × 19,5 km im WGS84-Raster, Kartennummern 6391NNNN, eine TYP-Datei; Bauzeit 24 Minuten mit 3 Prozessen; MapFailedExceptions 0, kein SEVERE, TRE, NET und NOD in jeder Kachel). **Darstellung nach der swisstopo-Zeichenerklärung** (gleiche Farben und Symbole wie die Edge-Variante), aber **Details weggelassen statt vereinfachte Stile zu erfinden**; die frühere Garmin-Darstellung ist ersetzt. **Auf keinem Gerät geprüft.**

**Routingfähig** (Technik im README der Wurzel, Abschnitt «Routing»): jede Kachel enthält NET und NOD. Strassen, Wege und Autostrassen sind routbar. **Ob das Gerät die Karte routet, ist ungeprüft**, ebenso ob die Fenix 5S Plus mit der Dateigrösse und den Routing-Profilen zurechtkommt. swissTLM3D enthält **keine Einbahnstrassen** (nur richtungsgetrennte Fahrbahnen, Rampen und Kreisel) und **keine Abbiegeverbote**; Fahrverbote sperren nur Motorfahrzeuge, nicht Velo und Fussgänger.

Reduziert gegenüber der Edge-Variante: keine Gebäudeuntertypen (offene Gebäude wie Gebäude, schwarz), keine Punktsymbole (nur Höhenkoten an Gipfeln und Pässen), Fels, Geröll, Wald offen und Gebüschwald erst ab Auflösung 22, keine Namen ausser der Höhe an Gipfeln und Pässen, keine Grenzen, keine Strassenschilder, keine Sportbauten, Fähren, Hafenstege, Durchfahrtssperren. Enthalten sind Gletscher, Bahn rot, Seilbahnen, Gewässer, Hochspannungsleitung, Staumauern und Flugplatzpisten sowie die Einzelbäume (grünes Plus 3 × 3, eine pro 70-m-Zelle, **in der feinsten Zoomstufe**; wie im Edge ausgedünnt); Schutzverbauungen und Treppen ebenfalls nur in der feinsten Stufe.

## Wegen der Grösse in vier Teile zerlegt
GitHub erlaubt höchstens 100 MB je Datei. Zusammensetzen:
```
cat swisstopo_vector_fenix_schweiz.img.part_* > swisstopo_vector_fenix_schweiz.img
shasum -a 256 -c --ignore-missing SHA256SUMS   # Linux: sha256sum -c --ignore-missing SHA256SUMS
```
`SHA256SUMS` enthält die Teile **und** die zusammengesetzte IMG; jede Zeile muss `OK` melden. `--ignore-missing` überspringt Dateien, die (noch) nicht da sind, z. B. die ganze IMG vor dem `cat`. Windows: `certutil -hashfile <datei>.img SHA256` und mit dem Eintrag in `SHA256SUMS` vergleichen. Neu schreiben nach einem Bau: `scripts/sha256sums.sh <kartenordner>`.
Danach nach `Garmin/` auf das Gerät kopieren (280 MB freier Platz nötig). Höhenlinien und Routen-Overlays (`../overlay_hoehenlinien_schweiz/`, `../overlays_schweiz/`) lassen sich darüber legen. Daten: © swisstopo, Lizenz laut STAC «proprietär».

Gletscher und Schneefeld/Toteis sind einfarbig hellblau **`#F2F9FE`** ohne Muster (0x10e00, heller als Seen `#D4EDFC`; Nutzerwunsch nach den Edge-Tests vom 2026-12-01, davor `#E3F3FD`; gilt für beide Karten; am Fenix-Display ungeprüft). Gipfel und Pässe zeigen weiterhin nur die Höhe (keine Namen, Nutzerentscheid); die Gipfel-, Pass-, Gletscher- und Ortsnamen-Typen nach der Testkarte gibt es nur in der Edge-Karte. **Ohne Reliefschattierung (DEM)**: Die Unterstützung auf der Fenix 5S Plus ist ungeprüft, und das DEM würde rund +117 MB bringen; wer es testen will, nimmt `../relief_test/`.

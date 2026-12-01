#!/bin/bash
# Baut die Testkarte «TEST Beschriftung» (Family-ID 3909, 63990001 Grindelwald, 63990002 Bern), siehe karten/test_beschriftung/README.md
#   scripts/build_testkarte_beschriftung.sh <mkgmap.jar> <arbeitsordner> [<swissTLM3D-Ordner>]
# Ergebnis: karten/test_beschriftung/test_beschriftung.img und docs/vergleich/test_beschriftung.png (Lage der Varianten)
set -e
JAR=$(realpath "$1"); W=$(realpath -m "$2"); TLM=${3:+--tlm $(realpath "$3")}
S=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$S")
rm -rf "$W"; mkdir -p "$W/out"
python3 "$S/make_testkarte_beschriftung.py" "$W" $TLM --png "$R/docs/vergleich/test_beschriftung.png"
# je Karte ein mkgmap-Lauf (eigene Family-ID), dann beide Karten und die TYP-Datei von A in eine IMG
O="--style-file=$W/style --product-id=1 --code-page=1252 --lower-case --transparent --draw-priority=30 --keep-going"
java -Xmx1g -jar "$JAR" $O --output-dir="$W/a" --family-id=3909 --mapname=63990001 --description="TEST Beschriftung A" \
  "$W/A_63990001.osm" "$W/A_63990002.osm" > "$W/mkgmap_a.log" 2>&1 || true
java -Xmx1g -jar "$JAR" $O --output-dir="$W/b" --family-id=3908 --mapname=63990011 --description="TEST Beschriftung B" \
  "$W/B_63990011.osm" "$W/B_63990012.osm" > "$W/mkgmap_b.log" 2>&1 || true
java -Xmx1g -jar "$JAR" --output-dir="$W/out" --product-id=1 --code-page=1252 --lower-case \
  --family-id=3909 --family-name="TEST Beschriftung A" --series-name="TEST Beschriftung A" --description="TEST Beschriftung A" "$W"/a/6399000?.img "$W/test_beschriftung.txt" \
  --family-id=3908 --family-name="TEST Beschriftung B" --series-name="TEST Beschriftung B" --description="TEST Beschriftung B" "$W"/b/6399001?.img \
  --gmapsupp > "$W/mkgmap.log" 2>&1 || true
cat "$W/mkgmap_a.log" "$W/mkgmap_b.log" >> "$W/mkgmap.log"
grep -E "Exception|SEVERE" "$W/mkgmap.log" | grep -v "Exceptions: 0" || true
ls "$W/out"/*.typ >/dev/null 2>&1 || { echo "TYP-Datei fehlt (TYP-Compiler gescheitert?)"; exit 1; }
mkdir -p "$R/karten/test_beschriftung"
cp "$W/out/gmapsupp.img" "$R/karten/test_beschriftung/test_beschriftung.img"
ls -la "$R/karten/test_beschriftung/test_beschriftung.img"

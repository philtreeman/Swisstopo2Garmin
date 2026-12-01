#!/bin/bash
# Baut die Testkarte «TEST Schriften Baden» (Family-ID 3907, Kartennummer 63980001), siehe karten/test_schriften_baden/README.md
#   scripts/build_testkarte_schriften.sh <mkgmap.jar> <arbeitsordner> <swissTLM3D-Ordner> <swissBOUNDARIES3D.gpkg>
# Ergebnis: karten/test_schriften_baden/test_schriften_baden.img und docs/vergleich/test_schriften_baden.png (Lageplan)
# Optionen wie der Kachelbau der Edge-Hauptkarte (scripts/build_vector.sh), TYP aus make_vector_typ.py edge --routing mit eigener FID
set -e
JAR=$(realpath "$1"); W=$(realpath -m "$2"); TLM=$(realpath "$3"); GR=$(realpath "$4")
S=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$S")
FID=3907; NR=63980001; NAME="TEST Schriften Baden"
rm -rf "$W"; mkdir -p "$W/out"
python3 "$S/make_testkarte_schriften.py" "$W" --tlm "$TLM" --grenzen "$GR" --png "$R/docs/vergleich/test_schriften_baden.png"
python3 "$S/make_vector_typ.py" edge --fid $FID --routing --out "$W/test_schriften.txt" > /dev/null
java -Xmx1g -jar "$JAR" --style-file="$W/style" --style-option="variant=edge;routing=1" --output-dir="$W/tile" \
  --family-id=$FID --product-id=1 --mapname=$NR --description="$NAME" --code-page=1252 --lower-case --merge-lines \
  --transparent --draw-priority=30 --remove-short-arcs --reduce-point-density=3 --reduce-point-density-polygon=4 \
  --min-size-polygon=8 --keep-going "$W/test.osm" > "$W/mkgmap_tile.log" 2>&1 || true
java -Xmx1g -jar "$JAR" --output-dir="$W/out" --family-id=$FID --product-id=1 \
  --family-name="$NAME" --series-name="$NAME" --description="$NAME" \
  --code-page=1252 --lower-case --gmapsupp "$W/tile/$NR.img" "$W/test_schriften.txt" > "$W/mkgmap.log" 2>&1 || true
cat "$W/mkgmap_tile.log" >> "$W/mkgmap.log"
grep -E "Exception|SEVERE" "$W/mkgmap.log" | grep -v "Exceptions: 0" || true
ls "$W/out"/*.typ >/dev/null 2>&1 || { echo "TYP-Datei fehlt (TYP-Compiler gescheitert?)"; exit 1; }
mkdir -p "$R/karten/test_schriften_baden"
cp "$W/out/gmapsupp.img" "$R/karten/test_schriften_baden/test_schriften_baden.img"
ls -la "$R/karten/test_schriften_baden/test_schriften_baden.img"

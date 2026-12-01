#!/usr/bin/env python3
"""Testkarte «TEST Schriften Baden» (Family-ID 3907, Kartennummer 63980001): zeigt NUR Schriften, mit den Punkttypen, Aufloesungen
und TYP-Einstellungen der Edge-Hauptkarte (Commit 28a7c3a), an kuenstlichen Positionen in einem weiten Raster im Raum Baden.
Der Nutzer blendet am Edge 1040 nur diese Karte ein und notiert, ab welchem Massstab welche Schrift erscheint und wie gross sie ist.

  make_testkarte_schriften.py <ausgabeordner> --tlm <swissTLM3D-Ordner> --grenzen <swissBOUNDARIES3D.gpkg> [--png <lageplan.png>]

Nichts wird neu erfunden: die Objekte tragen dieselben Tags wie die Ausgabe von vector2mkgmap.py (tlm_layer, tlm_type, tlm_einwk,
name) und werden vom unveraenderten Hauptkarten-Style (mkgmap/vector/style, Variante edge) in Typen und Aufloesungen uebersetzt;
nur die Zoomstufen-Anzeiger (Ebene 24 ... 18) kommen als zusaetzliche Regel in eine Kopie des Styles. Namen, Einwohnerklassen und
Hoehen stammen aus swissTLM3D, Grossbuchstaben fuer Gemeinden ab 10'000 Einwohnern nach derselben Regel wie vector2mkgmap.py.
Schreibt in den Ausgabeordner: style/ (Kopie des Hauptkarten-Styles plus Ebenen-Regel), test.osm, schriften.tsv, ebenen.tsv.
"""
import argparse, math, os, re, shutil, sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import shapely
import pyogrio
from pyproj import Transformer
from mkgmap_xml_writer import Writer
import vector2mkgmap as v2m

REPO = os.path.dirname(HIER)
LON0, DLON = 8.250, 0.0375        # 5 Spalten: 8.250 8.2875 8.325 8.3625 8.400 (je ca. 2.8 km)
LAT0 = 47.515                      # oberste Zeile
SPALTEN = ["Orte 1: gross", "Orte 2: klein", "Berge", "Paesse und Gletscher", "Ebenen"]
EBENEN = [("Ebene 24", "24-24"), ("Ebene 22", "22-23"), ("Ebene 21", "21-21"), ("Ebene 20", "20-20"), ("Ebene 18", "18-19")]
EBENEN_TYP = "0x1e00"

# Ortsnamen: (Objektart, Name in swissTLM3D, erwartete Klasse, Klassenbezeichnung fuer die Tabelle)
ORTE_1 = [
    ("Ort", "Zürich", "100k"), ("Ort", "Basel", "100k"),
    ("Ort", "Luzern", "50k"), ("Ort", "St. Gallen", "50k"),
    ("Ort", "Baden", "10k"), ("Ort", "Wettingen", "10k"),
    ("Quartier", "Oerlikon", "10k"),          # Ortsteil/Quartier ab 10'000 (0x0d00)
]
ORTE_2 = [
    ("Ort", "Fislisbach", "2k"), ("Ort", "Gebenstorf", "2k"),
    ("Ort", "Wohlenschwil", "1k"), ("Ort", "Boppelsen", "1k"),
    ("Ort", "Unterendingen", "100"), ("Ort", "Baldingen", "100"),
    ("Ort", "Vogelsang", "50"), ("Ort", "Tromsberg", "50"),
    ("Ort", "Vogelrüti", "20"), ("Ort", "Holzrüti", "20"),
    ("Ort", "Oedhus", "0"), ("Ort", "Chlosterschür", "0"),
    ("Quartier", "Limmat rechts", "1k"),      # Quartier unter 10'000 (0x0e00)
    ("Quartierteil", "Oberstadt", "100"),     # Quartierteil (0x0e00)
]
# Berge: (Objektart, Name, Klassenbezeichnung)
BERGE = [("Alpiner Gipfel", "Eiger"), ("Hauptgipfel", "Rigi Kulm"), ("Gipfel", "Wildspitz"), ("Haupthuegel", "Albishorn"),
         ("Huegel", "Lägern"), ("Huegel", "Burghorn"), ("Felskopf", "Chrinneflue")]
PAESSE = [("Strassenpass", "Grimselpass"), ("Pass", "Lägernsattel")]
GLETSCHER_PUNKT = "Alpligletscher"      # Gletschername als Punkt (GELAENDENAME «Gletscher»)
GLETSCHER_FLAECHE = "Titlisgletscher"   # echte Gletscherflaeche (Form aus GELAENDENAME), um den Mittelpunkt verschoben


def erste(name):
    return name.split(" | ")[0].strip()


def lies(tlm, ebene):
    df = pyogrio.read_dataframe(os.path.join(tlm, f"swissTLM3D_TLM_{ebene}.shp"))
    t = Transformer.from_crs(2056, 4326, always_xy=True)
    pts = []
    for g in df.geometry:
        g = shapely.force_2d(g)
        p = g if g.geom_type == "Point" else g.representative_point()
        pts.append(t.transform(p.x, p.y))
    df["lon"] = [a for a, _ in pts]
    df["lat"] = [b for _, b in pts]
    return df


def waehle(df, obj, name, ok=lambda r: True):
    """Zeile mit Objektart und erstem Namensteil; bei Mehrfachtreffern die naechste zu Baden"""
    r = df[(df.OBJEKTART == obj) & (df.NAME.fillna("").map(erste) == name)]
    r = r[[ok(x) for x in r.itertuples()]]
    if not len(r):
        sys.exit(f"{obj} {name} fehlt in swissTLM3D")
    r = r.assign(d=(r.lon - 8.32) ** 2 + (r.lat - 47.47) ** 2).sort_values("d")
    return r.iloc[0]


def pos(spalte, zeile, dlat):
    return LON0 + spalte * DLON, LAT0 - zeile * dlat


def main():
    a = argparse.ArgumentParser()
    a.add_argument("out")
    a.add_argument("--tlm", required=True)
    a.add_argument("--grenzen", required=True)
    a.add_argument("--png")
    o = a.parse_args()
    os.makedirs(o.out, exist_ok=True)
    # Style: Kopie des Hauptkarten-Styles, nur die Zoomstufen-Anzeiger kommen dazu (nach der Namensregel, vor allen anderen)
    sd = os.path.join(o.out, "style")
    shutil.rmtree(sd, ignore_errors=True)
    shutil.copytree(os.path.join(REPO, "mkgmap", "vector", "style"), sd)
    pf = os.path.join(sd, "points")
    zeilen = open(pf, encoding="utf-8").read().split("\n")
    i = next(k for k, z in enumerate(zeilen) if z.startswith("name=*"))
    extra = ["# nur Testkarte: Zoomstufen-Anzeiger, je Kartenebene (Aufloesung) ein Text, nur in genau dieser Ebene"]
    extra += [f"tlm_layer=ebene & tlm_type={n.replace(' ', '_')} [{EBENEN_TYP} resolution {res}]" for n, res in EBENEN]
    zeilen[i + 1:i + 1] = extra
    open(pf, "w", encoding="utf-8").write("\n".join(zeilen))

    w = Writer(os.path.join(o.out, "test.osm"))
    tab = []        # (spalte, klasse, beispiel, einw/hoehe, typ-hinweis, lon, lat)
    obj = []        # fuer den Lageplan: (spalte, lon, lat, text, art)
    siedl = lies(o.tlm, "SIEDLUNGSNAME")
    gem = v2m.gemeindenamen(os.path.abspath(o.grenzen))

    def ort(spalte, zeile, dlat, o_art, nm, erw):
        r = waehle(siedl, o_art, nm)
        kl = v2m.einw_klasse(r.EINWOHNERK)
        if kl != erw:
            sys.exit(f"{nm}: Klasse {kl} statt {erw} ({r.EINWOHNERK})")
        name = erste(r.NAME)
        if (o_art == "Ort" and kl in v2m.GROSS_KLASSEN and (name in gem or re.sub(r" [A-Z]{2}$", "", name) in gem)):
            name = name.upper()           # Regel aus vector2mkgmap.py: Gemeinden ab 10'000 Einwohnern in Grossbuchstaben
        x, y = pos(spalte, zeile, dlat)
        w.node(x, y, {"tlm_layer": "ort", "tlm_type": o_art, "tlm_einwk": kl, "name": name})
        tab.append((spalte, f"{o_art} {r.EINWOHNERK}", name, r.EINWOHNERK, x, y))
        obj.append((spalte, x, y, name, "pt"))

    for k, (oa, nm, erw) in enumerate(ORTE_1):
        ort(0, k, 0.0125, oa, nm, erw)
    for k, (oa, nm, erw) in enumerate(ORTE_2):
        ort(1, k, 0.0065, oa, nm, erw)

    namen = lies(o.tlm, "NAME_PKT")
    def berg(spalte, zeile, dlat, art, nm):
        r = waehle(namen, art, nm)
        h = str(int(round(float(r.HOEHE))))
        text = f"{erste(r.NAME)} {h}"
        x, y = pos(spalte, zeile, dlat)
        w.node(x, y, {"tlm_layer": "namepkt", "tlm_type": art})                                  # Kreuz (0x6616/0x6615), ohne Namen
        w.node(x, y, {"tlm_layer": "gipfelname", "tlm_type": art, "name": text})                 # Name und Hoehe als Textpunkt
        tab.append((spalte, art, text, h, x, y))
        obj.append((spalte, x, y, text, "pt"))

    for k, (art, nm) in enumerate(BERGE):
        berg(2, k, 0.0125, art, nm)
    for k, (art, nm) in enumerate(PAESSE):
        berg(3, k, 0.015, art, nm)

    # Gletscher: Name als Punkt (0x1f00) und echte kleine Gletscherflaeche mit Namen (0x10e00)
    gel = lies(o.tlm, "GELAENDENAME")
    x, y = pos(3, 2, 0.015)
    w.node(x, y, {"tlm_layer": "gelaende", "tlm_type": "Gletscher", "name": GLETSCHER_PUNKT})
    tab.append((3, "Gletschername (Punkt)", GLETSCHER_PUNKT, "", x, y))
    obj.append((3, x, y, GLETSCHER_PUNKT, "pt"))
    r = waehle(gel, "Gletscher", GLETSCHER_FLAECHE)
    g = shapely.force_2d(r.geometry)
    g = max(shapely.get_parts(g), key=lambda p: p.area).simplify(10)
    cx, cy = g.centroid.x, g.centroid.y
    tw = Transformer.from_crs(2056, 4326, always_xy=True)
    xc, yc = pos(3, 3.6, 0.015)
    m_lon = 1 / (111320 * math.cos(math.radians(yc)))
    ring = [(xc + (px - cx) * m_lon, yc + (py - cy) / 111320) for px, py in g.exterior.coords]
    w.way(ring, {"tlm_layer": "bb", "tlm_type": "Gletscher", "name": GLETSCHER_FLAECHE}, closed=True)
    tab.append((3, "Gletscherflaeche (Name zum Antippen)", GLETSCHER_FLAECHE, f"{g.area / 1e6:.2f} km2", xc, yc))
    obj.append((3, xc, yc, GLETSCHER_FLAECHE, "poly"))
    flaeche = [(a_, b_) for a_, b_ in ring]

    # Zoomstufen-Anzeiger: gleiche Stelle, je Ebene ein Text
    x, y = pos(4, 3, 0.015)
    for nm, res in EBENEN:
        w.node(x, y, {"tlm_layer": "ebene", "tlm_type": nm.replace(" ", "_"), "name": nm})
        tab.append((4, "Zoomstufen-Anzeiger", nm, res, x, y))
    obj.append((4, x, y, "Ebene 24 / 22 / 21 / 20 / 18\n(je Zoomstufe genau einer)", "pt"))
    w.close()

    with open(os.path.join(o.out, "schriften.tsv"), "w", encoding="utf-8") as f:
        for sp, kl, bsp, zahl, x, y in tab:
            f.write(f"{SPALTEN[sp]}\t{kl}\t{bsp}\t{zahl}\t{x:.5f}\t{y:.5f}\n")
    if o.png:
        vorschau(obj, flaeche, o.png)
    print(len(tab), "Schriften")


def vorschau(obj, flaeche, png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(16, 11))
    k = math.cos(math.radians(47.47))
    ax.fill([p[0] for p in flaeche], [p[1] for p in flaeche], color="#CFE8FA", ec="#008AD2", lw=1)
    for sp, x, y, text, art in obj:
        if art == "pt":
            ax.plot([x], [y], "o", color="#C00000", ms=4)
            ax.text(x + 0.0012, y, text, fontsize=9, va="center")
        else:
            ax.text(x, y - 0.0065, text + " (Fläche)", fontsize=9, ha="center", va="top", color="#0060A0")
    for sp, t in enumerate(SPALTEN):
        ax.text(LON0 + sp * DLON, LAT0 + 0.0075, t, fontsize=11, weight="bold", va="bottom")
        ax.axvline(LON0 + sp * DLON, color="#BBBBBB", lw=0.5, zorder=0)
    ax.set_xlim(LON0 - 0.006, LON0 + 4 * DLON + 0.034)
    ax.set_ylim(47.422, 47.535)
    ax.set_aspect(1 / k)
    ax.set_xlabel("Länge E (Grad), Spaltenabstand je ca. 2,8 km")
    ax.set_ylabel("Breite N (Grad)")
    ax.set_title("TEST Schriften Baden: Lageplan (Position der Schriften, schematisch). Reihenfolge je Spalte von oben nach unten: gross nach klein", fontsize=11)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(png, dpi=100)


if __name__ == "__main__":
    main()

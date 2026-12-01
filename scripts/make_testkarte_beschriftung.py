#!/usr/bin/env python3
"""Testkarte «TEST Beschriftung» (Family-ID 3909, Kartennummern 6399NNNN): zeigt viele Beschriftungs-Varianten nebeneinander,
damit EIN Gerätetest am Edge 1040 klärt, welche Punkt-, Linien- und Flächentypen das Gerät beschriftet und ob es TYP-Schriftgrössen
übernimmt. Durchsichtige Karte (mkgmap --transparent) über der Hauptkarte, zwei Gebiete (Grindelwald und Bern, gleiche Anordnung).

  make_testkarte_beschriftung.py <ausgabeordner> [--tlm <swissTLM3D-Ordner>] [--png <vorschau.png>]

Zwei Karten in einer IMG: A «TEST Beschriftung A» (Family-ID 3909, mit TYP: alle Varianten mit TYP-Eintrag, Ebenen-Anzeiger,
Gletscher) und B «TEST Beschriftung B» (3908, ohne TYP-Datei: die Varianten «ohne TYP», Garmin-Standarddarstellung je Typ). Zwei Karten
sind nötig, weil derselbe Typ (z. B. Stadttyp 0x0400) in einer Karte nur eine TYP-Definition haben kann und mkgmap bei Stadttypen keine
Untertypen erlaubt. Schreibt in den Ausgabeordner: style/ (mkgmap-Style), test_beschriftung.txt (TYP der Karte A),
A_63990001.osm, A_63990002.osm, B_63990011.osm, B_63990012.osm (Grindelwald, Bern), varianten.tsv (Tabelle für das README). Gebaut wird mit scripts/build_testkarte_beschriftung.sh.
Varianten-Kennung im Label: V<n> (Punkte/Linien/Flächen), E<n> (Ebenen-Anzeiger: genau eine Zeile ist je Zoomstufe sichtbar).
"""
import argparse, math, os, sys

FID = 3909          # Karte A (mit TYP); Karte B ohne TYP hat 3908
FID_B = 3908
GEBIETE = {   # Name -> (Kartennummer, NW-Ecke lon, lat)
    "Grindelwald": ("63990001", 7.880, 46.680),
    "Bern": ("63990002", 7.360, 46.975),
}
SPALTE_M, ZEILE_M = 1800.0, 450.0   # Abstand der Spalten und Zeilen
LINIE_M = 1200.0                     # Länge der Linien mit Beschriftung
TRANSP2 = '"2 2 1 1"\n"1 c none"\n"11"\n"11"\n'   # 2x2 durchsichtiges Symbol (wie die Ortsnamen der Hauptkarte)
TRANSP9 = '"9 2 1 1"\n"1 c none"\n"111111111"\n"111111111"\n'   # 9x2 durchsichtig (wie die Gipfelnamen der Hauptkarte)
KREUZ = '"5 5 2 1"\n"1 c none"\n"2 c #000000"\n"21112"\n"12121"\n"11211"\n"12121"\n"21112"\n'
QUADRAT = '"5 5 2 1"\n"1 c none"\n"2 c #E3000B"\n"22222"\n"21112"\n"21112"\n"21112"\n"22222"\n'

# Varianten: (id, Gruppe, Geometrie, Typ, TYP-Eintrag oder None, Text, Beschreibung)
# Geometrie: pt, line (LINIE_M), short (250 m), poly (400 x 200 m), bigpoly (1500 x 400 m)
# TYP-Eintrag: dict(font=None|Small|Normal|Large, farbe, symbol) ; None = Typ fehlt in der TYP-Datei (Garmin-Standard)
E = "Eiger 3967"
VARIANTEN = [
    # Spalte 0/1: Gipfelname auf Punkttypen
    ("V1", 0, "pt", "0x6616", None, E, "POI Gipfel 0x6616 ohne TYP (Garmin-Gipfelsymbol)"),
    ("V2", 0, "pt", "0x6616", None, "Eiger", "POI Gipfel 0x6616 ohne TYP, Höhe mit Garmin-Höhencode (mkgmap height-Filter, Gerät rechnet in m/ft um)"),
    ("V3", 0, "pt", "0x6614", dict(font="SmallFont", symbol=KREUZ), E, "POI 0x6614 mit TYP: Kreuz und SmallFont (wie Gipfel der Hauptkarte)"),
    ("V4", 0, "pt", "0x6613", dict(font="LargeFont", symbol=TRANSP2), E, "POI 0x6613 mit TYP: durchsichtig, LargeFont"),
    ("V5", 0, "pt", "0x6600", None, E, "POI 0x6600 ohne TYP (Typ der Flur- und Gletschernamen der Hauptkarte)"),
    ("V6", 0, "pt", "0x6300", None, E, "POI Höhenkote 0x6300 ohne TYP"),
    ("V7", 0, "pt", "0x6400", None, E, "POI 0x6400 ohne TYP"),
    ("V8", 0, "pt", "0x6408", dict(font="NormalFont", symbol=QUADRAT), E, "POI 0x6408 mit TYP: rotes Quadrat, NormalFont"),
    ("V9", 0, "pt", "0x2f06", None, E, "POI 0x2f06 ohne TYP"),
    ("V10", 0, "pt", "0x2f08", dict(font="NormalFont", symbol=QUADRAT), E, "POI 0x2f08 mit TYP: rotes Quadrat, NormalFont"),
    ("V11", 0, "pt", "0x2800", None, E, "POI 0x2800 ohne TYP (Garmin-Typ «Beschriftung»)"),
    ("V12", 0, "pt", "0x2801", dict(font="LargeFont", symbol=TRANSP2), E, "POI 0x2801 mit TYP: durchsichtig, LargeFont"),
    ("V13", 1, "pt", "0x1e00", None, E, "0x1e00 ohne TYP (Region; laut mkgmap-Liste auf vielen neuen Geräten grosse Schrift)"),
    ("V14", 1, "pt", "0x1e01", dict(font="LargeFont", symbol=TRANSP2), E, "0x1e01 mit TYP: durchsichtig, LargeFont"),
    ("V15", 1, "pt", "0x1c00", None, E, "0x1c00 ohne TYP (Region)"),
    ("V16", 1, "pt", "0x1d00", None, E, "0x1d00 ohne TYP (Region)"),
    ("V17", 1, "pt", "0x1f00", None, E, "0x1f00 ohne TYP (Region)"),
    ("V18", 1, "pt", "0x11400", dict(font="LargeFont", symbol=TRANSP2), E, "erweiterter Punkt 0x11400 mit TYP: durchsichtig, LargeFont (wie Gebietsnamen der Hauptkarte)"),
    ("V19", 1, "pt", "0x0c00", None, E, "Stadttyp 0x0c00 ohne TYP (Typ der kleinen Orte der Hauptkarte, dort mit TYP sichtbar)"),
    ("V20", 1, "pt", "0x0f00", None, E, "Stadttyp 0x0f00 ohne TYP (Typ der Gipfelnamen der Hauptkarte, dort mit TYP unsichtbar)"),
    ("V21", 1, "pt", "0x0f00", dict(font="NormalFont", symbol=TRANSP9), E, "0x0f00 mit TYP genau wie in der Hauptkarte (9x2 durchsichtig, NormalFont)"),
    ("V22", 1, "pt", "0x1000", dict(font="NormalFont", symbol=TRANSP2), E, "0x1000 mit TYP: 2x2 durchsichtig, NormalFont"),
    ("V23", 1, "pt", "0x0c00", dict(font="SmallFont", symbol=TRANSP2), E, "0x0c00 mit TYP genau wie in der Hauptkarte (2x2 durchsichtig, SmallFont)"),
    # Spalte 2: Gipfelname auf Linien und Flächen
    ("V24", 2, "line", "0x10f00", dict(font=None), E, "unsichtbare Linie 0x10f00 (1,2 km waagrecht), Schrift Standard"),
    ("V25", 2, "line", "0x10f01", dict(font="LargeFont"), E, "unsichtbare Linie 0x10f01, LargeFont"),
    ("V26", 2, "line", "0x1f", dict(font="NormalFont"), E, "unsichtbare Standardlinie 0x1f (Fluss), NormalFont"),
    ("V27", 2, "short", "0x10f00", dict(font=None), E, "unsichtbare Linie 0x10f00, nur 250 m lang (kürzer als der Text)"),
    ("V28", 2, "line", "0x10f02", dict(font="SmallFont", farbe="#008AD2"), E, "unsichtbare Linie 0x10f02, SmallFont blau (Gewässer-/Gletscherschrift)"),
    ("V29", 2, "poly", "0x10f00", dict(font="NormalFont", farbe="#008AD2"), E, "kleine Fläche 0x10f00 (400 x 200 m, fast durchsichtiges Punktmuster), NormalFont blau"),
    ("V30", 2, "poly", "0x3c", dict(font=None), E, "kleine Standardfläche 0x3c (See), fast durchsichtig, Schrift Standard"),
    ("V31", 2, "bigpoly", "0x10f01", dict(font="LargeFont", farbe="#008AD2"), E, "grössere Fläche 0x10f01 (1,5 km x 400 m), fast durchsichtig, LargeFont blau"),
    # Spalte 3/4: Ortsname auf allen Stadttypen ohne TYP (Garmin-Standardgrösse je Typ)
] + [(f"V{41 + k}", 3 if k < 9 else 4, "pt", f"0x{k + 1:02x}00", None, "Bern", f"Stadttyp 0x{k + 1:02x}00 ohne TYP")
     for k in range(17)] + [
    # Spalte 5: Ortsname mit TYP-Schriftgrösse auf Stadttypen (Karte A; mkgmap erlaubt bei Stadttypen keine Untertypen)
    ("V61", 5, "pt", "0x0100", dict(font="LargeFont", symbol=TRANSP2), "Bern", "0x0100 mit TYP: LargeFont"),
    ("V62", 5, "pt", "0x0400", dict(font="LargeFont", symbol=TRANSP2), "Bern", "0x0400 mit TYP: LargeFont (wie Bern/Zürich der Hauptkarte)"),
    ("V63", 5, "pt", "0x0800", dict(font="NormalFont", symbol=TRANSP2), "Bern", "0x0800 mit TYP: NormalFont (wie Hauptkarte)"),
    ("V64", 5, "pt", "0x0a00", dict(font="SmallFont", symbol=TRANSP2), "Bern", "0x0a00 mit TYP: SmallFont (wie Hauptkarte)"),
    ("V65", 5, "pt", "0x0b00", dict(font=None, symbol=TRANSP2), "Bern", "0x0b00 mit TYP ohne FontStyle (Gerät wählt)"),
    ("V66", 5, "pt", "0x0d00", dict(font="LargeFont", farbe="#E3000B", symbol=TRANSP2), "Bern", "0x0d00 mit TYP: LargeFont ROT (zeigt, ob das Gerät die TYP-Schrift überhaupt liest)"),
    ("V67", 5, "pt", "0x0e00", dict(font="SmallFont", farbe="#E3000B", symbol=TRANSP2), "Bern", "0x0e00 mit TYP: SmallFont ROT"),
    ("V68", 5, "pt", "0x1100", dict(font="LargeFont", symbol=TRANSP2), "Bern", "0x1100 mit TYP: LargeFont"),
    # Spalte 6: Ortsname als Linienbeschriftung
    ("V71", 6, "line", "0x10f03", dict(font="SmallFont"), "Bern", "unsichtbare Linie 0x10f03: SmallFont"),
    ("V72", 6, "line", "0x10f04", dict(font="NormalFont"), "Bern", "unsichtbare Linie 0x10f04: NormalFont"),
    ("V73", 6, "line", "0x10f05", dict(font="LargeFont"), "Bern", "unsichtbare Linie 0x10f05: LargeFont"),
    ("V74", 6, "line", "0x10f06", dict(font=None), "Bern", "unsichtbare Linie 0x10f06: ohne FontStyle"),
    ("V75", 6, "line", "0x10f07", dict(font="LargeFont", farbe="#E3000B"), "Bern", "unsichtbare Linie 0x10f07: LargeFont ROT"),
    ("V76", 6, "line", "0x01", dict(font=None), "Bern", "unsichtbare Standardlinie 0x01 (Autobahn), ohne FontStyle"),
    ("V77", 6, "line", "0x04", dict(font=None), "Bern", "unsichtbare Standardlinie 0x04 (Hauptstrasse), ohne FontStyle"),
    ("V78", 6, "line", "0x06", dict(font=None), "Bern", "unsichtbare Standardlinie 0x06 (Wohnstrasse), ohne FontStyle"),
]
# Ebenen-Anzeiger: gleiche Stelle, je Kartenebene eine Zeile (Auflösungsbereich), Ebenen wie die Hauptkarte (options)
EBENEN = [("E0", "24-24", 0, 24), ("E1", "22-23", 1, 22), ("E2", "21-21", 2, 21), ("E3", "20-20", 3, 20), ("E4", "18-19", 4, 18)]
LEVELS = "0:24, 1:22, 2:21, 3:20, 4:18"
EBENEN_TYP = "0x10f08"
# echte Gletscherfläche (nur Grindelwald): Name auf der Fläche bzw. auf einer Linie
GLETSCHER = "Ober Grindelwaldgletscher"


def kartennummer(nr, karte):
    """Karte A (FID 3909): 6399000N, Karte B (FID 3908): 6399001N"""
    return nr if karte == "A" else str(int(nr) + 10)


def pos(gebiet, spalte, zeile):
    _, lon0, lat0 = GEBIETE[gebiet]
    m_lon = 1 / (111320 * math.cos(math.radians(lat0)))
    return lon0 + spalte * SPALTE_M * m_lon, lat0 - zeile * ZEILE_M / 111320, m_lon


def typ_text():
    out = [f"""; -*- coding: cp1252 -*-
; TYP der Testkarte TEST Beschriftung (Family-ID {FID}), erzeugt von scripts/make_testkarte_beschriftung.py
[_id]
ProductCode=1
FID={FID}
CodePage=1252
[end]

[_drawOrder]
Type=0x10f00,3
Type=0x10f01,3
Type=0x3c,3
[end]

"""]
    def fnt(d):
        s = f"FontStyle={d['font']}\n" if d.get("font") else ""
        if d.get("farbe") or d.get("font"):
            s += f"CustomColor=Day\nDayCustomColor={d.get('farbe', '#000000')}\n"
        return s
    seen = {}
    for vid, _, geo, t, d, _, desc in VARIANTEN:
        if d is None:
            continue
        kind = {"pt": "point", "line": "line", "short": "line", "poly": "polygon", "bigpoly": "polygon"}[geo]
        if (kind, t) in seen:
            if seen[(kind, t)] != d:
                sys.exit(f"TYP-Konflikt {kind} {t}: {vid}")
            continue
        seen[(kind, t)] = d
        if kind == "point":
            out.append(f"[_point]\nType={t}\nString1=0x04,{vid}\n{fnt(d)}DayXpm={d['symbol']}[end]\n")
        elif kind == "line":   # unsichtbar: 1 px hoch, alle Pixel durchsichtig (wie die Routing-Linien der Hauptkarte)
            out.append(f'[_line]\nType={t}\nString1=0x04,{vid}\n{fnt(d)}Xpm="32 1 2 1"\n"3 c none"\n"1 c #000000"\n"' + "3" * 32 + '"\n[end]\n')
        else:                  # fast durchsichtig: 1 graues Pixel je 8 x 8
            rows = "\n".join('"' + ("1" + "3" * 7) * 4 + '"' if r % 8 == 0 else '"' + "3" * 32 + '"' for r in range(32))
            out.append(f'[_polygon]\nType={t}\nString1=0x04,{vid}\n{fnt(d)}Xpm="32 32 2 1"\n"3 c none"\n"1 c #808080"\n{rows}\n[end]\n')
    out.append(f'[_line]\nType={EBENEN_TYP}\nString1=0x04,Ebenen-Anzeiger\nFontStyle=LargeFont\nCustomColor=Day\nDayCustomColor=#7A00CC\n'
               f'Xpm="32 1 2 1"\n"3 c none"\n"1 c #000000"\n"' + "3" * 32 + '"\n[end]\n')
    return "".join(out)


def style_dateien(d):
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "version"), "w").write("1\n")
    open(os.path.join(d, "info"), "w").write("version 1\nsummary TEST Beschriftung\n")
    open(os.path.join(d, "options"), "w").write(f"levels = {LEVELS}\n")
    pts, lns, pgs = [], [], []
    for vid, _, geo, t, _, _, _ in VARIANTEN:
        nm = "${name}${ele|height:m=>ft}" if vid == "V2" else "${name}"
        regel = f"tv={vid} {{ name '{nm}' }} [{t} resolution 18]\n"
        {"pt": pts, "line": lns, "short": lns, "poly": pgs, "bigpoly": pgs}[geo].append(regel)
    for eid, res, _, _ in EBENEN:
        lns.append(f"tv={eid} {{ name '${{name}}' }} [{EBENEN_TYP} resolution {res}]\n")
    lns.append("tv=G2 { name '${name}' } [0x10f02 resolution 18]\n")
    pgs.append("tv=G1 { name '${name}' } [0x10f00 resolution 18]\n")
    for fn, rules in (("points", pts), ("lines", lns), ("polygons", pgs)):
        open(os.path.join(d, fn), "w").write("# erzeugt von scripts/make_testkarte_beschriftung.py\n" + "".join(rules))


def osm(gebiet, karte, path, tlm, objekte):
    """karte A: Varianten mit TYP-Eintrag, Ebenen-Anzeiger, Gletscher; karte B: Varianten ohne TYP-Eintrag (eigene Family-ID 3908)"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from mkgmap_xml_writer import Writer
    w = Writer(path)
    zeilen = {}
    for vid, sp, geo, t, d, text, _ in VARIANTEN:
        z = zeilen.get(sp, 0) + (1 if geo == "bigpoly" else 0)
        zeilen[sp] = z + (2 if geo == "bigpoly" else 1)
        x, y, m = pos(gebiet, sp, z)
        if (karte == "A") != (d is not None):
            continue
        tags = {"tv": vid, "name": f"{vid} {text}"}
        if vid == "V2":
            tags["ele"] = "3967"
        if geo == "pt":
            w.node(x, y, tags); objekte.append((gebiet, vid, "pt", [(x, y)], tags["name"] + ("" if karte == "A" else " (B)")))
        elif geo in ("line", "short"):
            L = LINIE_M if geo == "line" else 250.0
            c = [(x, y), (x + L * m / 2, y), (x + L * m, y)]
            w.way(c, tags); objekte.append((gebiet, vid, "line", c, tags["name"]))
        else:
            bw, bh = (400, 200) if geo == "poly" else (1500, 400)
            dy = bh / 111320
            c = [(x, y + dy / 2), (x + bw * m, y + dy / 2), (x + bw * m, y - dy / 2), (x, y - dy / 2), (x, y + dy / 2)]
            w.way(c, tags, closed=True); objekte.append((gebiet, vid, "poly", c, tags["name"]))
    if karte == "B":
        w.close(); return
    # Ebenen-Anzeiger über Spalte 0 (zwei Zeilen über dem Raster)
    x, y, m = pos(gebiet, 0, -2)
    for eid, _, lvl, res in EBENEN:
        c = [(x, y), (x + 2 * LINIE_M * m, y)]
        nm = f"{eid} Ebene {lvl} Aufl {res}"
        w.way(c, {"tv": eid, "name": nm}); objekte.append((gebiet, eid, "line", c, nm))
    if gebiet == "Grindelwald" and tlm:
        import pyogrio, shapely
        from pyproj import Transformer
        tw = Transformer.from_crs(2056, 4326, always_xy=True)
        df = pyogrio.read_dataframe(os.path.join(tlm, "swissTLM3D_TLM_GELAENDENAME.shp"), where=f"NAME = '{GLETSCHER}'")
        if len(df):
            g = shapely.force_2d(df.geometry.iloc[0])
            g = max(shapely.get_parts(g), key=lambda p: p.area).simplify(10)
            ring = [tw.transform(px, py) for px, py in g.exterior.coords]
            w.way(ring, {"tv": "G1", "name": f"G1 {GLETSCHER}"}, closed=True)
            objekte.append((gebiet, "G1", "poly", ring, f"G1 {GLETSCHER}"))
            rp = g.representative_point()
            lo, la = tw.transform(rp.x, rp.y - 300)
            mm = 1 / (111320 * math.cos(math.radians(la)))
            c = [(lo - 700 * mm, la), (lo + 700 * mm, la)]
            w.way(c, {"tv": "G2", "name": f"G2 {GLETSCHER}"}); objekte.append((gebiet, "G2", "line", c, f"G2 {GLETSCHER}"))
        else:
            sys.exit(f"{GLETSCHER} fehlt in GELAENDENAME")
    w.close()


def vorschau(objekte, png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 1, figsize=(16, 15))
    farbe = {"pt": "#C00000", "line": "#0060C0", "poly": "#208020"}
    for ax, gebiet in zip(axs, GEBIETE):
        for g, vid, art, c, nm in objekte:
            if g != gebiet:
                continue
            xs, ys = zip(*c)
            if art == "pt":
                ax.plot(xs, ys, "o", color=farbe[art], ms=4)
                ax.text(xs[0] + 0.0005, ys[0], nm, fontsize=7, va="center")
            else:
                ax.plot(xs, ys, "-", color=farbe[art], lw=1.5 if art == "line" else 1)
                if vid.startswith("E"):
                    if vid == "E0":
                        ax.text(xs[0], ys[0] + 0.0012, "E0 … E4 Ebenen-Anzeiger (je Zoomstufe genau eine Zeile)", fontsize=7, color="#7A00CC")
                else:
                    ax.text(xs[0], max(ys) + 0.0006, nm, fontsize=7, color=farbe[art])
        _, lon0, lat0 = GEBIETE[gebiet]
        for sp, titel in enumerate(["Gipfel auf\nPOI-Typen", "Gipfel auf Region-\nund Stadttypen", "Gipfel auf\nLinie/Fläche",
                                    "Stadttypen\nohne TYP (1)", "Stadttypen\nohne TYP (2)", "Stadttypen mit\nTYP-Schrift", "Ortsname\nals Linie"]):
            x, y, _ = pos(gebiet, sp, -0.7)
            ax.text(x, y, titel, fontsize=7, weight="bold", va="bottom")
        ax.set_title(f"TEST Beschriftung: {gebiet} (Kartennummer {GEBIETE[gebiet][0]}), Lage der Varianten (WGS84; rot Punkt, blau Linie, grün Fläche; (B) = Karte B ohne TYP, sonst Karte A)", fontsize=10)
        ax.set_aspect(1 / math.cos(math.radians(lat0)))
        ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(png, dpi=110)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("out")
    a.add_argument("--tlm", help="swissTLM3D-Ordner (für die echte Gletscherfläche G1/G2)")
    a.add_argument("--png", help="Vorschau-PNG der Lage")
    o = a.parse_args()
    os.makedirs(o.out, exist_ok=True)
    style_dateien(os.path.join(o.out, "style"))
    open(os.path.join(o.out, "test_beschriftung.txt"), "w", encoding="cp1252").write(typ_text())
    objekte = []
    for gebiet, (nr, _, _) in GEBIETE.items():
        for karte in ("A", "B"):
            osm(gebiet, karte, os.path.join(o.out, f"{karte}_{kartennummer(nr, karte)}.osm"), o.tlm, objekte)
    with open(os.path.join(o.out, "varianten.tsv"), "w") as f:
        for vid, _, geo, t, d, text, desc in VARIANTEN:
            f.write(f"{vid}\t{'B' if d is None else 'A'}\t{t}\t{'ohne' if d is None else 'mit'}\t{vid} {text}\t{desc}\n")
    if o.png:
        vorschau(objekte, o.png)
    print(len(VARIANTEN), "Varianten,", len(objekte), "Objekte")


if __name__ == "__main__":
    main()

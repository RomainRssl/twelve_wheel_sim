"""Export CAO -> KiCad : contour du PCB, trous de fixation, positions des composants.
Entrées : PCB_esquisse (sketch 87) recopiée ci-dessous, pcb_parts.json (bbox des corps SolidCraft).
Sorties dans hardware/cao/ : contour_pcb.dxf, placement.csv, twelve_wheel_cao.kicad_pcb, place_composants.py
"""
import json, math, csv, os, uuid
import ezdxf
from kiutils.board import Board
from kiutils.items.gritems import GrLine, GrText, GrRect
from kiutils.items.common import Position, Stroke, Effects, Font
from kiutils.footprint import Footprint, Pad, DrillDefinition
from kiutils.items.fpitems import FpText, FpCircle

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
X0, Y0 = 150.0, 100.0          # origine KiCad du centre du volant
def kx(x): return round(x + X0, 4)
def ky(y): return round(Y0 - y, 4)

OUTLINE = [(-63.0,67.5),(-51.0,71.0),(-40.0,73.8),(40.0,73.8),(51.0,71.0),(63.0,67.5),(70.184,66.482),(70.441,66.317),
(72.419,65.775),(74.798,65.829),(105.954,65.443),(108.647,62.962),(111.918,61.716),(130.0,62.123),(130.0,46.0),
(120.0,44.9),(110.0,42.5),(102.5,40.5),(92.0,38.0),(85.5,36.2),(81.2,31.9),(79.2,27.5),(78.0,23.2),(77.5,18.9),
(77.8,14.5),(80.472,6.841),(80.472,5.785),(81.415,1.755),(82.0,0.666),(82.0,-41.8),(80.0,-46.2),(77.3,-54.8),
(75.5,-59.2),(73.0,-63.5),(70.0,-67.8),(66.0,-72.2),(61.0,-80.0),(-61.0,-80.0),(-66.0,-72.2),(-70.0,-67.8),
(-73.0,-63.5),(-75.5,-59.2),(-77.3,-54.8),(-80.0,-46.2),(-82.0,-41.8),(-82.0,0.666),(-81.455,1.682),(-80.705,4.141),
(-80.472,5.909),(-80.472,6.841),(-77.8,14.5),(-77.5,18.9),(-78.0,23.2),(-79.2,27.5),(-81.2,31.9),(-85.5,36.2),
(-92.0,38.0),(-102.5,40.5),(-110.0,42.5),(-120.0,44.9),(-130.0,46.0),(-130.0,62.123),(-111.918,61.716),
(-108.647,62.962),(-105.954,65.443),(-74.798,65.829),(-72.419,65.775),(-70.441,66.317),(-70.184,66.482)]

from shapely.geometry import Polygon, box
from shapely.ops import unary_union
_tabs=[box(-94.8,-23,-82.0,-9), box(82.0,-23,94.8,-9), box(-141.1,46,-129.9,60), box(129.9,46,141.1,60)]
_slots=[box(-92.4,-21,-83.6,-11), box(83.6,-21,92.4,-11)]
PCBPOLY=unary_union([Polygon(OUTLINE)]+_tabs).difference(unary_union(_slots)).simplify(1e-6)
assert PCBPOLY.geom_type=="Polygon"
LOOPS=[list(PCBPOLY.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in PCBPOLY.interiors]
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pcb_parts.json")))
def C(n): return P[n]["c"]
def S(n): return [P[n]["max"][i]-P[n]["min"][i] for i in range(3)]

rows = []   # ref, valeur, mpn, lcsc, empreinte, x, y, rot, face, corps CAO, note
def add(ref, val, mpn, lcsc, fp, body, rot=0, face="Dessus", note=""):
    c = C(body); rows.append(dict(ref=ref, valeur=val, mpn=mpn, lcsc=lcsc, empreinte=fp, x=c[0], y=c[1], rot=rot,
                                  face=face, corps=body, note=note, taille=S(body)))

# Boutons tactiles
for i, n in enumerate([f"Sw_G{k}" for k in range(1,7)] + [f"Sw_D{k}" for k in range(1,7)], 1):
    add(f"SW{i}", f"BTN_{n[3:]}", "SKRPACE010", "C139797", "(à vérifier : empreinte SKRPACE010, 4,2 × 3,2 mm)", n,
        note="Sous le capuchon ; le téton du capuchon appuie au centre")
# Switchs 7 directions
for i, n in enumerate(["Switch7_FUEL", "Switch7_OPT", "Switch7_MULTI"], 13):
    add(f"SW{i}", n.split("_")[1], "RKJXT1F42001", "C160841", "(à créer : RKJXT1F42001)", n,
        note="Centre = axe de la tige ; capuchon Ø 13 au-dessus")
# Encodeurs des potards
for i, n in enumerate(["Enc_BIAS", "Enc_BBOX", "Enc_SCRL", "Enc_TC1", "Enc_TC2"], 1):
    add(f"ENC{i}", n.split("_")[1], "EC11E15244G1", "C370970", "Rotary_Encoder:RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm", n,
        note="Centre = axe ; anneau de 12 LEDs autour (rayon 11)")
# Encodeurs des molettes
for i, n in enumerate(["Encodeur_SET", "Encodeur_PAGE", "Encodeur_MAP", "Encodeur_CRTL"], 6):
    add(f"ENC{i}", n.split("_")[1], "EC10E1220501", "C160889", "(à créer : EC10E1220501)", n, rot=90,
        note="Axe de la roue parallèle à X ; la roue passe dans une fente du PCB (SET / PAGE) ou au-dessus de la languette (MAP / CRTL)")
# Prise USB-C
add("J1", "USB_C_VERTICALE", "à choisir", "", "(prise USB-C verticale, montée dessous)", "Prise_USB_C", face="Dessous",
    note="Ouverture vers l'arrière (vers la plaque), en face du passage 16 × 8 de la plaque et du dos")

# LEDs : groupes selon la position
leds = sorted([n for n in P if n.startswith("LEDs")], key=lambda s: (0 if s == "LEDs" else int(s.split("(")[1][:-1])))
ENC = {n.split("_")[1]: C(n)[:2] for n in ["Enc_BIAS", "Enc_BBOX", "Enc_SCRL", "Enc_TC1", "Enc_TC2"]}
BTN = {n: C(n)[:2] for n in P if n.startswith("Sw_")}
grp_count = {}
for k, n in enumerate(leds, 1):
    x, y = C(n)[:2]; rot = 0; grp = None
    for e, (ex, ey) in ENC.items():
        r = math.hypot(x-ex, y-ey)
        if 9 < r < 13:
            grp = f"Anneau {e}"; rot = round(math.degrees(math.atan2(y-ey, x-ex)) - 90, 1) % 360
    if grp is None:
        for b, (bx, by) in BTN.items():
            if math.hypot(x-bx, y-by) < 5: grp = f"Bouton {b[3:]}"
    if grp is None:
        grp = "Rev / shift" if y > 60 and abs(x) < 50 else "Drapeau " + ("G" if x < 0 else "D")
    rows.append(dict(ref=f"D{k}", valeur="SK6812MINI-E", mpn="SK6812MINI-E", lcsc="C5149201",
                     empreinte="(à vérifier : SK6812MINI-E montage inversé, avec découpe dans le PCB)",
                     x=x, y=y, rot=rot, face="Dessous", corps=n, note=grp, taille=S(n)))
# Trous de fixation (entretoises)
ent = sorted([n for n in P if n.startswith("Entretoise")], key=lambda s: (C(s)[1], C(s)[0]), reverse=True)
for i, n in enumerate(ent, 1):
    add(f"H{i}", "M3", "Trou Ø 3,2", "", "MountingHole:MountingHole_3.2mm_M3", n, note="Entretoise 8 mm vers la plaque alu")
# Paliers des molettes (mécanique)
for i, n in enumerate(["Palier_SET", "Palier_PAGE", "Palier_MAP", "Palier_CRTL"], 1):
    add(f"MECH{i}", "PALIER", "Pièce imprimée", "", "(zone libre 2 × 10 mm, sans composant)", n,
        note="Flasque de palier posé sur la languette du PCB : zone sans composant ni piste en surface")

# ---------- CSV ----------
with open(f"{OUT}/placement.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Ref", "Valeur", "Référence fabricant", "LCSC", "Empreinte conseillée", "X CAO (mm)", "Y CAO (mm)",
                "X KiCad (mm)", "Y KiCad (mm)", "Rotation (°)", "Face", "Encombrement X × Y × Z (mm)", "Corps SolidCraft", "Remarque"])
    for r in rows:
        w.writerow([r["ref"], r["valeur"], r["mpn"], r["lcsc"], r["empreinte"], f"{r['x']:.3f}", f"{r['y']:.3f}",
                    f"{kx(r['x']):.3f}", f"{ky(r['y']):.3f}", r["rot"], r["face"],
                    " × ".join(f"{v:.1f}" for v in r["taille"]), r["corps"], r["note"]])

# ---------- DXF (coordonnées CAO, origine au centre du volant) ----------
doc = ezdxf.new("R2010"); doc.units = ezdxf.units.MM
doc.layers.add("Edge.Cuts", color=2); doc.layers.add("Trous", color=1); doc.layers.add("Composants", color=8)
msp = doc.modelspace()
for L in LOOPS:
    msp.add_lwpolyline(L, close=True, dxfattribs={"layer": "Edge.Cuts"})
for r in rows:
    if r["ref"].startswith("H"):
        msp.add_circle((r["x"], r["y"]), 1.6, dxfattribs={"layer": "Trous"})
    else:
        sx, sy = r["taille"][:2]
        msp.add_lwpolyline([(r["x"]-sx/2, r["y"]-sy/2), (r["x"]+sx/2, r["y"]-sy/2), (r["x"]+sx/2, r["y"]+sy/2),
                            (r["x"]-sx/2, r["y"]+sy/2)], close=True, dxfattribs={"layer": "Composants"})
doc.saveas(f"{OUT}/contour_pcb.dxf")

# ---------- Carte KiCad de départ ----------
b = Board.create_new()
b.general.thickness = 1.6
st = lambda w: Stroke(width=w, type="default")
for L in LOOPS:
  for i in range(len(L)):
    (x1, y1), (x2, y2) = L[i], L[(i+1) % len(L)]
    b.graphicItems.append(GrLine(start=Position(kx(x1), ky(y1)), end=Position(kx(x2), ky(y2)), layer="Edge.Cuts", width=0.1, tstamp=str(uuid.uuid4())))
fnt = lambda s: Effects(font=Font(height=s, width=s, thickness=s*0.15))
for r in rows:
    if r["ref"].startswith("H"):
        fp = Footprint(libraryNickname="MountingHole", entryName="MountingHole_3.2mm_M3", layer="F.Cu", position=Position(kx(r["x"]), ky(r["y"])), tstamp=str(uuid.uuid4()))
        fp.graphicItems.append(FpText(type="reference", text=r["ref"], position=Position(0, -4.2), layer="F.SilkS", effects=fnt(1), tstamp=str(uuid.uuid4())))
        fp.graphicItems.append(FpText(type="value", text="MountingHole_3.2mm_M3", position=Position(0, 4.2), layer="F.Fab", effects=fnt(1), tstamp=str(uuid.uuid4())))
        fp.graphicItems.append(FpCircle(center=Position(0, 0), end=Position(3.2, 0), layer="Cmts.User", width=0.15, tstamp=str(uuid.uuid4())))
        fp.graphicItems.append(FpCircle(center=Position(0, 0), end=Position(3.45, 0), layer="F.CrtYd", width=0.05, tstamp=str(uuid.uuid4())))
        fp.pads.append(Pad(number="", type="np_thru_hole", shape="circle", position=Position(0, 0), size=Position(3.2, 3.2),
                           drill=DrillDefinition(diameter=3.2), layers=["*.Cu", "*.Mask"], tstamp=str(uuid.uuid4())))
        b.footprints.append(fp)
    else:
        sx, sy = r["taille"][:2]; lay = "User.1" if r["face"] == "Dessus" else "User.2"
        b.graphicItems.append(GrRect(start=Position(kx(r["x"]-sx/2), ky(r["y"]+sy/2)), end=Position(kx(r["x"]+sx/2), ky(r["y"]-sy/2)),
                                     layer=lay, width=0.1, tstamp=str(uuid.uuid4())))
        b.graphicItems.append(GrText(text=r["ref"], position=Position(kx(r["x"]), ky(r["y"]), 0), layer=lay, effects=fnt(0.8), tstamp=str(uuid.uuid4())))
b.graphicItems.append(GrText(text="Twelve Wheel Sim - contour et positions issus de la CAO (User.1 = dessus, User.2 = dessous)",
                             position=Position(X0, Y0+95, 0), layer="Cmts.User", effects=fnt(2), tstamp=str(uuid.uuid4())))
b.to_file(f"{OUT}/twelve_wheel_cao.kicad_pcb")
print(len(rows), "lignes ;", sum(r['ref'].startswith('D') for r in rows), "LEDs")
from collections import Counter
print(Counter(r["note"].split(" ")[0] for r in rows if r["ref"].startswith("D")))

# ---------- Vérification et aperçu ----------
from shapely.geometry import Polygon, box, Point
poly = PCBPOLY
hors = []
for r in rows:
    sx, sy = r["taille"][:2]
    if r["ref"].startswith("H"):
        g = Point(r["x"], r["y"]).buffer(3.0)
    else:
        g = box(r["x"]-sx/2, r["y"]-sy/2, r["x"]+sx/2, r["y"]+sy/2)
    if not poly.contains(g):
        hors.append((r["ref"], r["corps"], round(g.difference(poly).area, 2)))
print("Hors contour :", hors)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
fig, ax = plt.subplots(figsize=(16, 9.6), dpi=110)
xs, ys = PCBPOLY.exterior.xy; ax.fill(xs, ys, color="#1f5f3a", alpha=0.25); ax.plot(xs, ys, color="#1f5f3a", lw=1.5)
for I in PCBPOLY.interiors:
    xs, ys = I.xy; ax.fill(xs, ys, color="white"); ax.plot(xs, ys, color="#1f5f3a", lw=1.2)
col = {"SW": "#2b6cb0", "EN": "#c05621", "D": "#d69e2e", "J": "#6b46c1", "H": "#444444", "ME": "#888888"}
for r in rows:
    k = "ME" if r["ref"].startswith("MECH") else ("EN" if r["ref"].startswith("ENC") else r["ref"][:2] if r["ref"][:2] == "SW" else r["ref"][0])
    c = col.get(k, "#000")
    if r["ref"].startswith("H"):
        ax.add_patch(Circle((r["x"], r["y"]), 1.6, fill=False, ec=c, lw=1.2)); ax.add_patch(Circle((r["x"], r["y"]), 3, fill=False, ec=c, lw=0.5, ls="--"))
        ax.text(r["x"], r["y"]-5, r["ref"], ha="center", fontsize=7, color=c)
        continue
    sx, sy = r["taille"][:2]
    ax.add_patch(Rectangle((r["x"]-sx/2, r["y"]-sy/2), sx, sy, fc=c, ec=c, alpha=0.35 if r["face"] == "Dessus" else 0.15, lw=0.8, ls="-" if r["face"] == "Dessus" else "--"))
    if not r["ref"].startswith("D"):
        ax.text(r["x"], r["y"], r["ref"], ha="center", va="center", fontsize=6.5, color="black")
ax.set_aspect("equal"); ax.set_xlim(-146, 146); ax.set_ylim(-88, 82); ax.grid(alpha=0.2)
ax.set_title("PCB principal : contour et positions issus de la CAO (vue de dessus, mm, origine au centre du volant)", fontsize=11)
from matplotlib.lines import Line2D
leg = [Line2D([0], [0], color=col[k], lw=6, alpha=0.5, label=l) for k, l in
       [("SW", "Boutons et switchs 7 directions (SW)"), ("EN", "Encodeurs (ENC)"), ("D", "LEDs SK6812MINI-E (D, dessous)"), ("J", "Prise USB-C (J1, dessous)"), ("H", "Trous de fixation M3 (H)"), ("ME", "Zones des paliers (MECH)")]]
ax.legend(handles=leg, loc="lower center", ncol=3, fontsize=8, frameon=False, bbox_to_anchor=(0.5, -0.12))
plt.tight_layout(); plt.savefig(f"{OUT}/apercu_placement.png")

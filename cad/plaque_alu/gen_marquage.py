"""Variante « trous marqués » de la plaque : les 26 trous Ø 2,5 deviennent des croix à graver.
Dépendances : ezdxf, matplotlib."""
from pathlib import Path
import ezdxf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

ICI = Path(__file__).resolve().parent
doc = ezdxf.readfile(ICI / "plaque_alu_4mm.dxf")
msp = doc.modelspace()
doc.layers.add("DECOUPE", color=7)
doc.layers.add("MARQUAGE", color=1)
centres = []
for e in list(msp):
    if e.dxftype() == "CIRCLE" and abs(e.dxf.radius - 1.25) < 0.01:
        centres.append((e.dxf.center.x, e.dxf.center.y))
        msp.delete_entity(e)
    else:
        e.dxf.layer = "DECOUPE"
assert len(centres) == 26
for x, y in centres:  # croix de 2 mm : disparaît au perçage Ø 2,5
    msp.add_line((x - 1, y), (x + 1, y), dxfattribs={"layer": "MARQUAGE"})
    msp.add_line((x, y - 1), (x, y + 1), dxfattribs={"layer": "MARQUAGE"})
doc.saveas(ICI / "plaque_alu_4mm_marquage.dxf")

fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))  # A3 paysage, échelle 1:1
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(-210, 210), ylim=(-175, 122))
ax.axis("off")
for e in msp:
    c, d = ("red", e.dxf) if e.dxf.layer == "MARQUAGE" else ("black", e.dxf)
    if e.dxftype() == "LINE":
        ax.plot([d.start.x, d.end.x], [d.start.y, d.end.y], color=c, lw=0.9)
    elif e.dxftype() == "CIRCLE":
        ax.add_patch(Circle((d.center.x, d.center.y), d.radius, fill=False, lw=0.9))
    elif e.dxftype() == "ARC":
        ax.add_patch(Arc((d.center.x, d.center.y), 2 * d.radius, 2 * d.radius, theta1=d.start_angle, theta2=d.end_angle, lw=0.9))
for x, y in centres:
    ax.add_patch(Circle((x, y), 2.6, fill=False, color="red", lw=0.5, ls="--"))
ax.text(-200, 105, "Twelve Wheel Sim : plaque aluminium 4 mm, version « trous marqués »", fontsize=17, weight="bold")
ax.text(-200, 95, "293,5 × 161,7 mm, aluminium 5052, 5754 ou 6061, quantité 2, ébavurée, sans finition", fontsize=12)
ax.text(-200, -158,
        "NOIR (calque DECOUPE) : à découper. Trous : 19 × Ø 3,4   6 × Ø 3,2   6 × Ø 5,5   2 × Ø 6.\n"
        "ROUGE (calque MARQUAGE) : 26 croix de 2 mm à GRAVER en surface, NE PAS DÉCOUPER, ne pas tarauder.\n"
        "Cercles rouges en pointillés : repères du plan, absents du DXF.\n"
        "Tolérances : contour ± 0,2 mm, trous ± 0,1 mm, position des croix ± 0,1 mm. Cotes en mm, échelle 1:1 en A3.",
        fontsize=11, linespacing=1.6)
fig.savefig(ICI / "plaque_alu_4mm_marquage.pdf")

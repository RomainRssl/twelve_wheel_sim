"""Génère le schéma de câblage du prototype phase 2 (SVG)."""
import sys

W, H = 1560, 1210
out = []
def add(s): out.append(s)

INK = "#1d2430"; QUIET = "#5b6472"; LINE = "#2b3442"
NET = {"3V3": "#c0392b", "5V": "#d35400", "GND": "#1d2430"}
ACC = "#1f6feb"

def text(x, y, s, size=13, weight="normal", anchor="start", fill=INK, mono=False):
    fam = "DejaVu Sans Mono, monospace" if mono else "DejaVu Sans, Arial, sans-serif"
    add(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{s}</text>')

def rect(x, y, w, h, fill="none", stroke=LINE, sw=1.5, rx=6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

def line(x1, y1, x2, y2, stroke=LINE, sw=1.5):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>')

def netlabel(x, y, name, side="right"):
    """Étiquette de net (drapeau). side = côté où part l'étiquette."""
    col = NET.get(name, ACC)
    w = 8 + 7.6 * len(name)
    if side == "right":
        pts = f"{x},{y} {x+8},{y-9} {x+8+w},{y-9} {x+8+w},{y+9} {x+8},{y+9}"
        tx = x + 8 + w / 2
    else:
        pts = f"{x},{y} {x-8},{y-9} {x-8-w},{y-9} {x-8-w},{y+9} {x-8},{y+9}"
        tx = x - 8 - w / 2
    add(f'<polygon points="{pts}" fill="white" stroke="{col}" stroke-width="1.4"/>')
    text(tx, y + 4.5, name, 11.5, "bold", "middle", col, mono=True)

def gnd(x, y):
    line(x, y, x, y + 8)
    line(x - 9, y + 8, x + 9, y + 8, sw=2); line(x - 5.5, y + 12, x + 5.5, y + 12, sw=2); line(x - 2, y + 16, x + 2, y + 16, sw=2)

def resistor(x1, y, x2, label):
    mid = (x1 + x2) / 2
    line(x1, y, mid - 16, y); line(mid + 16, y, x2, y)
    rect(mid - 16, y - 6, 32, 12, "white", LINE, 1.5, 1)
    text(mid, y - 11, label, 11, anchor="middle", fill=QUIET)

def vres(x, y1, y2, label):
    mid = (y1 + y2) / 2
    line(x, y1, x, mid - 16); line(x, mid + 16, x, y2)
    rect(x - 6, mid - 16, 12, 32, "white", LINE, 1.5, 1)
    text(x + 10, mid + 4, label, 11, fill=QUIET)

def cap(x, y1, y2, label, polar=False):
    mid = (y1 + y2) / 2
    line(x, y1, x, mid - 4); line(x, mid + 4, x, y2)
    line(x - 10, mid - 4, x + 10, mid - 4, sw=2.2)
    if polar:
        add(f'<path d="M{x-10} {mid+7} Q{x} {mid+1} {x+10} {mid+7}" fill="none" stroke="{LINE}" stroke-width="2.2"/>')
        text(x - 16, mid - 6, "+", 11, anchor="middle", fill=QUIET)
    else:
        line(x - 10, mid + 4, x + 10, mid + 4, sw=2.2)
    text(x + 14, mid + 4, label, 11, fill=QUIET)

def section(x, y, w, h, title, sub=None):
    rect(x, y, w, h, "#f6f8fa", "#d0d7de", 1.2, 10)
    text(x + 14, y + 24, title, 15, "bold")
    if sub:
        text(x + 14, y + 42, sub, 11.5, fill=QUIET)

# ---------- fond + titre ----------
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
add(f'<rect width="{W}" height="{H}" fill="white"/>')
text(30, 42, "Twelve Wheel Sim — câblage du prototype (phase 2)", 22, "bold")
text(30, 66, "ESP32-S3-DevKitC-1 sur breadboard · les connexions se font par nom de net (étiquettes) · rev. 17/12/2026", 13, fill=QUIET)

# ---------- ESP32 ----------
ex, ey, ew, eh = 690, 110, 240, 560
section(ex - 20, ey - 20, ew + 40, eh + 40, "")
rect(ex, ey, ew, eh, "#eaf2ff", ACC, 2.2, 8)
text(ex + ew / 2, ey + 34, "ESP32-S3-DevKitC-1", 16, "bold", "middle")
text(ex + ew / 2, ey + 54, "(module WROOM-1-N8)", 12, anchor="middle", fill=QUIET)
text(ex + ew / 2, eh + ey - 18, "USB-C « USB » → PC (alim + HID)", 12, anchor="middle", fill=QUIET)
left = [("3V3", "3V3"), ("5V", "5V"), ("GND", "GND"), ("GPIO1", "HALL1"), ("GPIO2", "HALL2"), ("GPIO4", "HALL3"),
        ("GPIO8", "LED_A"), ("GPIO9", "LED_B")]
right = [("GPIO10", "ENC1_A"), ("GPIO11", "ENC1_B"), ("GPIO12", "ENC2_A"), ("GPIO13", "ENC2_B"), ("GPIO14", "ENC3_A"),
         ("GPIO15", "ENC3_B"), ("GPIO21", "MCP_INT"), ("GPIO47", "SDA"), ("GPIO48", "SCL")]
for i, (pin, net) in enumerate(left):
    y = ey + 100 + i * 50
    line(ex - 40, y, ex, y); text(ex + 10, y + 4.5, pin, 12.5, mono=True)
    netlabel(ex - 40, y, net, "left")
for i, (pin, net) in enumerate(right):
    y = ey + 100 + i * 46
    line(ex + ew, y, ex + ew + 40, y); text(ex + ew - 10, y + 4.5, pin, 12.5, anchor="end", mono=True)
    netlabel(ex + ew + 40, y, net, "right")

# ---------- Capteurs Hall ----------
hx, hy = 30, 110
section(hx, hy, 470, 230, "Palettes — capteurs Hall ×3", "TI DRV5055A1QLPG (TO-92), alimentés en 3,3 V · aimant néodyme 5×2 mm")
for i in range(3):
    cx = hx + 80 + i * 140; top = hy + 70
    rect(cx - 34, top + 30, 68, 70, "white", LINE, 1.5, 4)
    text(cx, top + 62, "DRV5055", 11.5, "bold", "middle")
    text(cx, top + 78, f"H{i+1}", 11.5, anchor="middle", fill=QUIET)
    # VCC
    line(cx - 20, top + 30, cx - 20, top + 12); netlabel(cx - 20, top + 12, "3V3", "left")
    # OUT
    line(cx, top + 100, cx, top + 112)
    netlabel(cx, top + 112 + 10, f"HALL{i+1}", "right") if False else None
    # sortie vers le bas avec étiquette
    line(cx + 20, top + 100, cx + 20, top + 130); netlabel(cx + 20, top + 130, f"HALL{i+1}", "right")
    line(cx - 20, top + 100, cx - 20, top + 118); gnd(cx - 20, top + 118)
add('')

# ---------- LED ----------
lx, ly = 30, 360
section(lx, ly, 530, 310, "LED — adaptateur de niveau 3,3 V → 5 V", "SN74AHCT125N alimenté en 5 V · 1OE et 2OE à la masse · LED à faible luminosité en test")
bx, by = lx + 110, ly + 90
rect(bx, by, 120, 150, "white", LINE, 1.5, 4)
text(bx + 60, by + 20, "74AHCT125", 12, "bold", "middle")
for j, (pn, net) in enumerate([("1A", "LED_A"), ("2A", "LED_B")]):
    y = by + 55 + j * 60
    text(bx + 8, y + 4, pn, 11.5, mono=True); line(bx - 20, y, bx, y)
for j, pn in enumerate(["1Y", "2Y"]):
    y = by + 55 + j * 60
    text(bx + 112, y + 4, pn, 11.5, anchor="end", mono=True)
text(bx + 8, by + 140, "VCC=5V xOE=GND", 10.5, fill=QUIET, mono=True)
netlabel(bx - 20, by + 55, "LED_A", "left"); netlabel(bx - 20, by + 115, "LED_B", "left")
# résistances + modules
for j, (name, sub) in enumerate([("Non câblée en phase 2", "régime + drapeaux : sur le PCB"), ("Anneau 12 (Adafruit 1643)", "simule un anneau de potard")]):
    y = by + 55 + j * 60
    resistor(bx + 120, y, bx + 185, "330 Ω")
    rect(bx + 185, y - 24, 220, 48, "white", LINE, 1.5, 6)
    text(bx + 195, y - 6, name, 12, "bold")
    text(bx + 195, y + 8, "DIN · 5V · GND", 10, fill=QUIET)
    text(bx + 195, y + 20, sub, 10, fill=QUIET)
# condensateur
cx0 = lx + 470
netlabel(cx0, ly + 255, "5V", "left") if False else None
line(lx + 330, ly + 262, lx + 420, ly + 262)
netlabel(lx + 330, ly + 262, "5V", "left")
cap(lx + 420, ly + 262, ly + 292, "1000 µF 10 V", True)
text(lx + 14, ly + 300, "Condensateur au plus près des LED", 11, fill=QUIET)
gnd(lx + 420, ly + 292)

# ---------- Encodeurs ----------
ox, oy = 1080, 110
section(ox, oy, 450, 275, "Encodeurs à clic ×3", "Bourns PEC11R-4220F-S0024 · pull-ups internes de l'ESP32 activés")
for i in range(3):
    cx = ox + 80 + i * 140; top = oy + 70
    add(f'<circle cx="{cx}" cy="{top+60}" r="30" fill="white" stroke="{LINE}" stroke-width="1.5"/>')
    text(cx, top + 56, f"ENC{i+1}", 12, "bold", "middle")
    text(cx, top + 72, ["MGU", "ERS", "MIX"][i], 10.5, anchor="middle", fill=QUIET)
    # A, C, B en bas
    for k, (lab, xo) in enumerate([("A", -18), ("C", 0), ("B", 18)]):
        line(cx + xo, top + 88, cx + xo, top + 110)
        text(cx + xo, top + 106 - 22, "", 10)
    text(cx - 18, top + 123, "A", 10.5, anchor="middle", fill=QUIET); text(cx, top + 123, "C", 10.5, anchor="middle", fill=QUIET); text(cx + 18, top + 123, "B", 10.5, anchor="middle", fill=QUIET)
    gnd(cx, top + 128)
    # étiquettes A/B à côté
    text(cx - 44, top - 4, f"A→ENC{i+1}_A", 10.5, fill=ACC, mono=True)
    text(cx - 44, top + 10, f"B→ENC{i+1}_B", 10.5, fill=ACC, mono=True)
    text(cx - 30, top + 172, f"clic→SW_E{i+1}", 10.5, fill=QUIET, mono=True)
text(ox + 14, oy + 262, "Clic de chaque encodeur = un contact de la matrice (voir plus bas)", 11, fill=QUIET)

# ---------- MCP23017 ----------
mx, my = 1080, 400
section(mx, my, 450, 310, "Expandeur MCP23017-E/SP (adresse 0x20)", "VDD 3V3 · VSS GND · A0, A1, A2 à GND · RESET à 3V3")
bx, by = mx + 130, my + 60
rect(bx, by, 170, 210, "white", LINE, 1.5, 4)
text(bx + 85, by + 22, "MCP23017", 12.5, "bold", "middle")
lp = [("SDA", "SDA"), ("SCL", "SCL"), ("INTA", "MCP_INT"), ("VDD", "3V3"), ("VSS", "GND")]
for i, (pn, net) in enumerate(lp):
    y = by + 50 + i * 34
    line(bx - 30, y, bx, y); text(bx + 8, y + 4, pn, 11.5, mono=True); netlabel(bx - 30, y, net, "left")
rp = [("GPA0–4", "ROW0..4"), ("GPB0–5", "COL0..5"), ("GPA5", "RKJ_ENC_A"), ("GPA6", "RKJ_ENC_B"), ("GPB6, 7", "libres")]
for i, (pn, net) in enumerate(rp):
    y = by + 50 + i * 34
    text(bx + 162, y + 4, pn, 11.5, anchor="end", mono=True)
    if net != "libres":
        line(bx + 170, y, bx + 190, y); netlabel(bx + 190, y, net, "right")
    else:
        text(bx + 180, y + 4, "libres", 11, fill=QUIET)
# pull-ups I2C
text(mx + 14, my + 296, "Pull-ups I2C : 4,7 kΩ de SDA et SCL vers 3V3 · 100 nF entre VDD et VSS", 11, fill=QUIET)

# ---------- Matrice ----------
gx, gy = 30, 730
section(gx, gy, 1500, 450, "Matrice de contacts 5 × 6 (lue par le MCP23017)", "Lignes ROW = sorties mises à 0 tour à tour · colonnes COL = entrées avec pull-up · une diode 1N4148 par contact, cathode côté ligne")
# détail d'un contact
dx, dy = gx + 30, gy + 110
text(dx, dy - 20, "Détail d'un contact", 12.5, "bold")
line(dx, dy + 40, dx + 40, dy + 40)
netlabel(dx, dy + 40, "COLc", "left") if False else None
text(dx, dy + 30, "COL c", 11, fill=ACC, mono=True)
# switch
line(dx + 40, dy + 40, dx + 55, dy + 40)
add(f'<circle cx="{dx+55}" cy="{dy+40}" r="3" fill="white" stroke="{LINE}" stroke-width="1.5"/>')
line(dx + 57, dy + 38, dx + 85, dy + 26, sw=1.8)
add(f'<circle cx="{dx+88}" cy="{dy+40}" r="3" fill="white" stroke="{LINE}" stroke-width="1.5"/>')
text(dx + 70, dy + 64, "contact", 10.5, anchor="middle", fill=QUIET)
line(dx + 91, dy + 40, dx + 120, dy + 40)
# diode (anode gauche, cathode droite)
add(f'<polygon points="{dx+120},{dy+30} {dx+120},{dy+50} {dx+138},{dy+40}" fill="white" stroke="{LINE}" stroke-width="1.6"/>')
line(dx + 138, dy + 29, dx + 138, dy + 51, sw=2.2)
text(dx + 129, dy + 64, "1N4148", 10.5, anchor="middle", fill=QUIET)
line(dx + 138, dy + 40, dx + 175, dy + 40)
text(dx + 150, dy + 30, "ROW r", 11, fill=ACC, mono=True)
text(dx, dy + 96, "La bague (cathode) de la", 11, fill=QUIET)
text(dx, dy + 111, "diode va vers la ligne.", 11, fill=QUIET)
text(dx, dy + 140, "18 contacts sur 30 câblés", 11.5, "bold")
text(dx, dy + 156, "en phase 2 ; les 27 du volant", 11, fill=QUIET)
text(dx, dy + 171, "final tiennent dans la même", 11, fill=QUIET)
text(dx, dy + 186, "matrice.", 11, fill=QUIET)

# grille
cells = {
    (0, 0): "B1 DRS", (0, 1): "B2 BOX", (0, 2): "B3 S1", (0, 3): "B4 K", (0, 4): "B5 R", (0, 5): "B6 N",
    (1, 0): "B7 S2", (1, 1): "B8 PL", (1, 2): "B9 P", (1, 3): "B10 TR", (1, 4): "", (1, 5): "",
    (2, 0): "7DIR haut", (2, 1): "7DIR bas", (2, 2): "7DIR gauche", (2, 3): "7DIR droite", (2, 4): "7DIR appui", (2, 5): "",
    (3, 0): "clic ENC1", (3, 1): "clic ENC2", (3, 2): "clic ENC3", (3, 3): "", (3, 4): "", (3, 5): "",
    (4, 0): "", (4, 1): "", (4, 2): "", (4, 3): "", (4, 4): "", (4, 5): "",
}
x0, y0, cw, ch = gx + 330, gy + 90, 190, 62
for c in range(6):
    text(x0 + c * cw + cw / 2, y0 - 10, f"COL{c} (GPB{c})", 11.5, "bold", "middle", ACC, mono=True)
for r in range(5):
    text(x0 - 12, y0 + r * ch + ch / 2 + 4, f"ROW{r} (GPA{r})", 11.5, "bold", "end", ACC, mono=True)
    for c in range(6):
        lab = cells[(r, c)]
        used = bool(lab)
        rect(x0 + c * cw + 4, y0 + r * ch + 4, cw - 8, ch - 8,
             "#eaf2ff" if used else "white", ACC if used else "#c9d1d9", 1.4 if used else 1, 6, None if used else "4 4")
        text(x0 + c * cw + cw / 2, y0 + r * ch + ch / 2 + 5, lab if used else "libre (final)", 12.5 if used else 11,
             "bold" if used else "normal", "middle", INK if used else "#9aa4b0")
text(x0, y0 + 5 * ch + 22, "7DIR = switch 7 directions ALPS RKJXT1F42001 : commun des 5 contacts → ROW2, chaque contact → sa colonne via sa diode ; molette A/B → RKJ_ENC_A/B (GPA5/GPA6), commun → GND.", 11.5, fill=QUIET)

add('</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "schema-prototype.svg", "w").write("\n".join(o for o in out if o))

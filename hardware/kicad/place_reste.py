# Place les composants électroniques (hors commandes et LEDs déjà placées) sur la face arrière du PCB.
# Dans l'éditeur de PCB : Outils > Console de scripts, puis :
#   exec(open(r"F:\CLAUDE\VOLANT\twelve_wheel\twelve_wheel\place_reste.py", encoding="utf-8").read())
import math, pcbnew
b = pcbnew.GetBoard(); mm = pcbnew.FromMM; manq = []

def flip(fp):
    for args in ((fp.GetPosition(), getattr(pcbnew, "FLIP_DIRECTION_TOP_BOTTOM", None)), (fp.GetPosition(), False)):
        if args[1] is None: continue
        try: fp.Flip(*args); return
        except Exception: pass
    raise RuntimeError("Flip impossible")

def P(ref, x, y, rot=0, dessous=True):
    fp = b.FindFootprintByReference(ref)
    if fp is None: manq.append(ref); return
    if dessous != fp.IsFlipped(): flip(fp)
    fp.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y))); fp.SetOrientationDegrees(rot)

# Alimentation et USB (autour de J1, prise USB-C en 150 ; 45)
P("R1", 143, 41, 90); P("R2", 146, 41, 90)
P("U1", 141, 49); P("F1", 160, 42)
P("C1", 160, 47); P("C2", 163, 47)
P("U2", 170, 44); P("C3", 170, 50); P("C4", 177, 44, 90); P("C5", 177, 48)
P("U3", 132, 56); P("Y1", 126, 56, 90)
P("C6", 132, 51); P("C7", 135, 51); P("C8", 129, 51)
P("U4", 140, 104); P("R3", 144, 104, 90); P("R4", 147, 104, 90)
P("J2", 150, 107, 180, dessous=False)          # USB-C vers l'écran VoCore, côté écran
# ESP32-S3 et palettes
P("U5", 150, 76)
P("C9", 163, 64); P("C10", 163, 67)
P("R5", 137, 64, 90); P("C11", 137, 68)
P("SW16", 136, 90); P("SW17", 164, 90)
for i, r in enumerate(("C12", "C13", "C14")): P(r, 137, 72 + 3 * i)
for i, r in enumerate(("C15", "C16", "C17")): P(r, 163, 72 + 3 * i)
P("J3", 95, 100, 90); P("J4", 205, 100, 270)
# Commandes
P("U6", 122, 80, 90); P("U7", 178, 80, 90)
P("R6", 127, 68); P("R7", 127, 71); P("R8", 127, 74)
P("C18", 122, 70); P("C19", 178, 70)
sw = b.FindFootprintByReference
for k in range(12):                              # diode sous chaque bouton
    f = sw(f"SW{k+1}"); p = f.GetPosition()
    P(f"D{101+k}", pcbnew.ToMM(p.x), pcbnew.ToMM(p.y) + 0.5)
for s, dx in ((13, 12), (14, -12)):              # diodes des switchs 7 directions gauche / droite
    p = sw(f"SW{s}").GetPosition(); base = 113 + 5 * (s - 13)
    for k in range(5): P(f"D{base+k}", pcbnew.ToMM(p.x) + dx, pcbnew.ToMM(p.y) - 6 + 3 * k)
p = sw("SW15").GetPosition()
for k in range(5): P(f"D{123+k}", pcbnew.ToMM(p.x) - 6 + 3 * k, pcbnew.ToMM(p.y) + 11.5, 90)
centres = [(114, 121.6), (150, 131.4), (186, 121.6), (126.5, 155.7), (173.5, 155.7)]
for k, (x, y) in enumerate(centres): P(f"D{128+k}", x, y + 17.5)   # clics des encodeurs
# Adaptateurs de niveau et réservoirs des LEDs
P("U8", 100, 38); P("R9", 104, 38, 90); P("C20", 97, 38, 90)
P("U9", 104, 104); P("R10", 108, 104, 90); P("C21", 101, 104, 90)
P("C22", 112, 40); P("C23", 188, 40)
# Un 100 nF par LED (C101 pour D1 ... C192 pour D92)
for n in range(1, 93):
    d = sw(f"D{n}"); p = d.GetPosition(); x, y = pcbnew.ToMM(p.x), pcbnew.ToMM(p.y); c = f"C{100+n}"
    if n <= 14: P(c, x, y + 3.0)
    elif n <= 17: P(c, x + 3.2, y, 90)
    elif n <= 20: P(c, x - 3.2, y, 90)
    elif n <= 80:
        cx, cy = centres[(n - 21) // 12]; a = math.atan2(y - cy, x - cx)
        P(c, cx + 14.2 * math.cos(a), cy + 14.2 * math.sin(a), 90 if abs(math.cos(a)) > 0.7 else 0)
    else: P(c, x + 3.2, y, 90)
pcbnew.Refresh()
print("Placement terminé." + (" Absents : " + ", ".join(manq) if manq else ""))

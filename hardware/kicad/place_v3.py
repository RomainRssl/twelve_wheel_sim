# Corrections v3 : retire les 12 micro-vias de l'ESP32 (perçage 0,2 mm hors capacités JLCPCB 2 couches),
# marque les trous de fixation H1-H6 "carte seulement" et masque les repères sérigraphiés des LEDs
# et de leurs condensateurs (trop serrés, illisibles). Console de scripts :
#   exec(open(r"F:\CLAUDE\VOLANT\twelve_wheel\twelve_wheel\place_v3.py", encoding="utf-8").read())
import pcbnew
b = pcbnew.GetBoard(); n = 0
u5 = b.FindFootprintByReference("U5")
for p in list(u5.Pads()):
    if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH and p.GetDrillSize().x < pcbnew.FromMM(0.3):
        u5.Remove(p); n += 1
for i in range(1, 7):
    h = b.FindFootprintByReference("H%d" % i)
    if h: h.SetBoardOnly(True)
for fp in b.GetFootprints():
    r = fp.GetReference()
    if (r.startswith("D") and r[1:].isdigit() and int(r[1:]) <= 92) or (r.startswith("C") and r[1:].isdigit() and 101 <= int(r[1:]) <= 192):
        fp.Reference().SetVisible(False)
pcbnew.Refresh()
print("v3 terminé : %d vias retirés sous l'ESP32." % n)

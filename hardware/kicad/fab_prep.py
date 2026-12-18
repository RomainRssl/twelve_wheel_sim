# Exclut les trous de fixation H1-H6 du fichier de placement et de la nomenclature (JLCPCB).
#   exec(open(r"F:\CLAUDE\VOLANT\twelve_wheel\twelve_wheel\fab_prep.py", encoding="utf-8").read())
import pcbnew
b = pcbnew.GetBoard()
for i in range(1, 7):
    h = b.FindFootprintByReference("H%d" % i)
    if h:
        h.SetExcludedFromPosFiles(True); h.SetExcludedFromBOM(True)
pcbnew.Refresh(); print("H1-H6 exclus. Enregistre le PCB (Ctrl+S).")

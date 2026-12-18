# Place les composants du PCB aux positions de la CAO (placement.csv).
#
# Utilisation, dans KiCad 7, 8 ou 9 :
#   1. Saisir le schéma avec les mêmes repères que placement.csv (SW1…SW15, ENC1…ENC9, D1…D92, J1, H1…H6),
#      puis « Mettre à jour le PCB depuis le schéma ».
#   2. Dans l'éditeur de PCB : Outils > Console de scripts, puis :
#         exec(open(r"CHEMIN/VERS/hardware/cao/place_composants.py", encoding="utf-8").read())
#   3. Le contour Edge.Cuts est ajouté s'il n'existe pas encore (importer sinon contour_pcb.dxf).
#
# Repère : centre du volant en (150 ; 100) mm dans KiCad, Y vers le bas (déjà converti dans le CSV).
import csv, os
import pcbnew

ICI = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
CSV = os.path.join(ICI, "placement.csv")
board = pcbnew.GetBoard()
mm = pcbnew.FromMM

def vec(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))

places, absents = 0, []
with open(CSV, encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter=";"):
        ref = r["Ref"]
        if ref.startswith("MECH"):
            continue                      # zones de palier : simple repère, pas de composant
        fp = board.FindFootprintByReference(ref)
        if fp is None:
            absents.append(ref)
            continue
        dessous = r["Face"] == "Dessous"
        if dessous != fp.IsFlipped():
            fp.Flip(fp.GetPosition(), False)
        fp.SetPosition(vec(float(r["X KiCad (mm)"]), float(r["Y KiCad (mm)"])))
        fp.SetOrientationDegrees(float(r["Rotation (°)"]))
        places += 1

# Contour du PCB (Edge.Cuts) s'il manque
if not any(d.GetLayer() == pcbnew.Edge_Cuts for d in board.GetDrawings()):
    src = pcbnew.LoadBoard(os.path.join(ICI, "twelve_wheel_cao.kicad_pcb"))
    for d in src.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts:
            board.Add(d.Duplicate())
    print("Contour Edge.Cuts ajouté depuis twelve_wheel_cao.kicad_pcb")

pcbnew.Refresh()
print(f"{places} composants placés.")
if absents:
    print("Absents du PCB (à créer dans le schéma) :", ", ".join(absents))

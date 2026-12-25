"""Génère la demande de devis des cartes (PDF FR + EN) et le zip à envoyer. Dépendance : reportlab."""
import zipfile
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
PDF = ICI / "demande_devis_cartes_2_volants.pdf"
ZIP = ICI / "demande_devis_cartes_2_volants.zip"
A = RACINE / "hardware/fabrication/jlcpcb"
B = RACINE / "hardware/carte_hall/fabrication/jlcpcb"

FR = dict(
    titre="Demande de devis : cartes électroniques pour 2 volants",
    intro="Projet Twelve Wheel Sim, 25/12/2026. Merci de chiffrer les deux cartes ci-dessous, "
          "fabrication, composants et assemblage compris, livrées en un seul colis en France.",
    tete=["", "A. PCB principal", "B. Carte capteur Hall"],
    lignes=[
        ["Besoin pour 2 volants", "2 cartes assemblées (1 par volant)", "12 cartes assemblées (6 par volant)"],
        ["Quantité à chiffrer", "5 PCB, dont 2 assemblés", "5 panneaux de 6 cartes (30 PCB), dont 2 panneaux assemblés"],
        ["Dimensions", "282,3 × 153,9 mm (contour découpé)", "11 × 10 mm la carte ; panneau 3 × 2 de 73 × 70 mm"],
        ["Panneau", "Bords techniques ajoutés par le fabricant", "Fait par le fabricant : 10 mm entre les 2 rangées, bords de 20 mm sur 4 côtés, découpe en V"],
        ["PCB", "FR-4, 2 couches, 1,6 mm, cuivre 1 oz", "FR-4, 2 couches, 1,6 mm, cuivre 1 oz"],
        ["Couleur / finition", "Vert / OSP", "Vert / OSP ou HASL sans plomb"],
        ["Assemblage", "2 faces : 117 composants dessus, 173 dessous", "1 face (dessus) : 2 composants par carte"],
        ["Composants", "290 par carte, 34 lignes de BOM", "U1 DRV5055A4QDBZR et C1 100 nF"],
        ["À ne pas poser", "Rien : tout est à poser", "J1 (3 pastilles pour les fils)"],
        ["Fichiers", "A_pcb_principal/ : Gerber, BOM, CPL", "B_carte_hall/ : Gerber, BOM, CPL"],
    ],
    t2="Points à respecter",
    points=[
        "Pièces traversantes à poser sur le PCB principal : ENC1 à ENC5 (EC11E), ENC6 à ENC9 (EC10E), SW13 à SW15 (RKJXT1F42001).",
        "92 LEDs SK6812MINI-B : orientation à contrôler une par une avant production (LEDs des anneaux tournées, angles dans le CPL).",
        "Ne remplacer aucune référence sans accord écrit.",
        "Si un prix pour 1 panneau Hall assemblé de plus (18 cartes au lieu de 12) est possible, l'indiquer en option.",
    ],
    t3="Réponse attendue",
    rep=[
        "Prix séparés pour A et B : PCB, composants, frais fixes, assemblage.",
        "Port vers la France, avec et sans taxes réglées d'avance (DDP).",
        "Délai de fabrication, disponibilité des composants et durée de validité du devis.",
    ],
)
EN = dict(
    titre="Request for quotation: assembled PCBs for 2 steering wheels",
    intro="Twelve Wheel Sim project, 25 December 2026. Please quote both boards below, including fabrication, "
          "components and assembly, shipped to France in one parcel.",
    tete=["", "A. Main PCB", "B. Hall sensor board"],
    lignes=[
        ["Needed for 2 wheels", "2 assembled boards (1 per wheel)", "12 assembled boards (6 per wheel)"],
        ["Quantity to quote", "5 PCBs, 2 of them assembled", "5 panels of 6 boards (30 PCBs), 2 panels assembled"],
        ["Dimensions", "282.3 × 153.9 mm (irregular outline)", "11 × 10 mm per board; 3 × 2 panel, 73 × 70 mm"],
        ["Panel", "Edge rails added by the manufacturer", "By the manufacturer: 10 mm between the 2 rows, 20 mm rails on 4 sides, V-cut"],
        ["PCB", "FR-4, 2 layers, 1.6 mm, 1 oz copper", "FR-4, 2 layers, 1.6 mm, 1 oz copper"],
        ["Colour / finish", "Green / OSP", "Green / OSP or lead-free HASL"],
        ["Assembly", "Both sides: 117 parts on top, 173 on bottom", "One side (top): 2 parts per board"],
        ["Components", "290 per board, 34 BOM lines", "U1 DRV5055A4QDBZR and C1 100 nF"],
        ["Do not place", "None: place all parts", "J1 (3 wire pads)"],
        ["Files", "A_pcb_principal/: Gerber, BOM, CPL", "B_carte_hall/: Gerber, BOM, CPL"],
    ],
    t2="Requirements",
    points=[
        "Through-hole parts to be fitted on the main PCB: ENC1 to ENC5 (EC11E), ENC6 to ENC9 (EC10E), SW13 to SW15 (RKJXT1F42001).",
        "92 SK6812MINI-B LEDs: check each orientation before production (ring LEDs are rotated, angles in the CPL file).",
        "No part substitution without written approval.",
        "If possible, quote one more assembled Hall panel as an option (18 boards instead of 12).",
    ],
    t3="Please include",
    rep=[
        "Separate prices for A and B: PCB, components, fixed fees, assembly.",
        "Shipping to France, with and without prepaid duties and taxes (DDP).",
        "Lead time, component availability and quotation validity.",
    ],
)

S = getSampleStyleSheet()
S["Title"].fontSize, S["Title"].leading, S["Title"].alignment = 16, 20, 0
S["Normal"].fontSize, S["Normal"].leading = 9.5, 13


def page(d):
    p = lambda t, s="Normal": Paragraph(t, S[s])
    data = [[p(f"<b>{c}</b>") for c in d["tete"]]]
    data += [[p(f"<b>{a}</b>"), p(b), p(c)] for a, b, c in d["lignes"]]
    t = Table(data, colWidths=[36 * mm, 67 * mm, 71 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#b8bec6")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6eaef")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    puces = lambda l: [Paragraph(x, S["Normal"], bulletText="•") for x in l]
    return [p(d["titre"], "Title"), p(d["intro"]), Spacer(1, 4 * mm), t,
            p(d["t2"], "Heading3"), *puces(d["points"]), p(d["t3"], "Heading3"), *puces(d["rep"])]


SimpleDocTemplate(str(PDF), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm,
                  bottomMargin=16 * mm, title=FR["titre"], author="Twelve Wheel Sim").build(
    page(FR) + [PageBreak()] + page(EN))
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(PDF, PDF.name)
    for dossier, src, nom in (("A_pcb_principal", A, "twelve_wheel"), ("B_carte_hall", B, "carte_hall")):
        for f in (f"{nom}_gerbers.zip", f"BOM-{nom}.csv", f"CPL-{nom}.csv"):
            z.write(src / f, f"{dossier}/{f}")

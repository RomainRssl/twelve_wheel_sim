# Fabrication JLCPCB

Généré le 18/12/2026 depuis KiCad 10 (export vérifié : BOM et CPL cohérents, 34 lignes de BOM, 290 composants placés).

| Fichier | À envoyer où |
|---|---|
| `jlcpcb/twelve_wheel_gerbers.zip` | Commande du PCB (Gerber + perçages) |
| `jlcpcb/BOM-twelve_wheel.csv` | Assemblage : nomenclature |
| `jlcpcb/CPL-twelve_wheel.csv` | Assemblage : placement |

Options de commande : 2 couches, 1,6 mm, cuivre 1 oz, assemblage des deux faces (LEDs, J2 et commandes dessus, électronique dessous).

À vérifier dans l'aperçu « Component Placements » de JLCPCB avant de payer :
- l'orientation des 92 LEDs SK6812MINI-B (repère de la broche 1), surtout celles des anneaux tournées de 15° en 15° ;
- J1, J2, U3 (QFN), U5, U6/U7 ;
- les pièces traversantes (encodeurs EC11 et EC10E, RKJXT) : assemblage traversant JLCPCB en option, ou soudure à la main.

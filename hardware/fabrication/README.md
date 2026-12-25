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

## Devis du 18/12/2026

Projet enregistré sur le compte JLCPCB sous le nom « twelve_wheel_gerbers ». Options : 2 couches, 1,6 mm, vert, OSP, assemblage standard des deux faces, rails ajoutés par JLCPCB.

| Poste | 2 cartes assemblées | 5 cartes assemblées |
|---|---|---|
| PCB nus (5 cartes) | 26,30 $ | 26,30 $ |
| Composants | 95,93 $ | 218,94 $ |
| Frais fixes (mise en route, bobines, pochoir, gabarit) | 123,33 $ | 123,33 $ |
| Soudure, assemblage manuel, radiographie, emballage | 14,17 $ | 27,97 $ |
| **Total hors livraison** | **259,73 $** | **396,54 $** |

Délais : PCB 2 jours, assemblage 4 à 5 jours. Livraison UPS en plus (colis de 2,5 à 2,7 kg).

Tous les composants étaient en stock. Lors de l'import, JLCPCB décoche les lignes de la BOM qui pointent vers la même pièce (molettes EC10E, J3/J4, RESET/BOOT, MCP23017) et les LEDs (« assemblage difficile ») : il faut les recocher à la main.


Demande de devis groupée pour 2 volants (PCB principal + cartes Hall) : [`docs/devis/`](../../docs/devis/README.md).

## Choix retenu

Le 18/12/2026 : **2 cartes assemblées + 3 PCB nus**, 259,73 $ hors livraison. Pas de commande passée à ce jour.

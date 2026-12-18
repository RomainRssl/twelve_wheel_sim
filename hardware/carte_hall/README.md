# Carte capteur Hall des palettes

Petite carte de 11 × 10 × 1,6 mm, une par palette (6 par volant : 2 vitesses, 2 embrayages, 2 fonctions). Elle est collée sous la tablette du support de palette, composants côté aimant.

## Schéma

| Repère | Pièce | Rôle |
|---|---|---|
| U1 | DRV5055A4QDBZR (SOT-23, LCSC C266123) | Capteur Hall linéaire, sortie analogique proportionnelle au champ de l'aimant Ø 5 × 2 |
| C1 | 100 nF 0603 (LCSC C14663) | Découplage de l'alimentation au plus près du capteur |
| J1 | 3 pastilles CMS 1,8 × 2,2 mm | Soudure directe des 3 fils vers le PCB principal (non posé par JLCPCB) |

Pastilles de J1, de gauche à droite (marquage sur la sérigraphie) :

| Pastille | Signal | Côté PCB principal (JST J3 / J4) |
|---|---|---|
| `+` | 3V3 | broche 1 |
| milieu | GND | broche 2 |
| `S` | Sortie Hall | broches 3, 4 ou 5 selon la palette |

ERC : 0 erreur. DRC : 0 erreur, 0 liaison manquante (seulement des avertissements de sérigraphie).

## Fichiers

- `carte_hall.kicad_pro`, `.kicad_sch`, `.kicad_pcb` et la bibliothèque `carte_hall.pretty/` (empreinte `Fils_3_SMD`).
- `fabrication/jlcpcb/` : Gerber (`carte_hall_gerbers.zip`), BOM et CPL pour l'assemblage JLCPCB.

## Fabrication (devis refait le 18/12/2026, aucune commande passée)

- Mise en panneau par JLCPCB : 3 colonnes × 2 rangées = 6 cartes par panneau, 10 mm entre les rangées, bords de 20 mm sur les 4 côtés (panneau de 73 × 70 mm : l'assemblage exige au moins 70 × 70 mm).
- 5 panneaux (minimum de commande, 30 PCB), dont 2 assemblés : 12 cartes avec U1 et C1 soudés, de quoi faire 2 volants. Les 18 autres sont livrées nues.
- PCB : 21,54 $ (dont 15,04 $ de frais de découpe en V pour petites cartes).
- Assemblage « Standard » : 46,86 $ (mise en route 25,75 $, pochoir 8,27 $, composants 9,09 $, chargement 3,10 $, soudure 0,15 $, emballage 0,50 $).
- **Total : 68,40 $ hors livraison**, expédié dans le même colis que le PCB principal.

Premier devis (panneaux de 30, 60 cartes assemblées) : 99,22 $, abandonné car trop de cartes pour 2 volants.

Variante moins chère si on soude soi-même : PCB nus seulement (21,64 $) + 30 capteurs et 30 condensateurs achetés chez LCSC (environ 18 $), mais le SOT-23 se soude à la loupe.

À la commande : vérifier dans « Component Placements » que le point de la broche 1 du SOT-23 tombe bien sur la pastille du +3V3.

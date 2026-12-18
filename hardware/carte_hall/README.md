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

## Fabrication (devis du 18/12/2026, aucune commande passée)

- Mise en panneau par JLCPCB : 5 colonnes × 6 rangées = 30 cartes par panneau, découpe en V, bords de 8 mm sur les 4 côtés (panneau d'environ 70 × 75 mm, le minimum pour l'assemblage est 70 × 70 mm).
- 5 panneaux (minimum de commande, 150 PCB), dont 2 assemblés (60 cartes avec U1 et C1 soudés).
- PCB : 21,64 $ (dont 15,04 $ de frais de découpe en V pour petites cartes).
- Assemblage « Standard » : 77,58 $ (mise en route 25,75 $, pochoir 8,27 $, composants 39,40 $, chargement 3,10 $, soudure 0,56 $, emballage 0,50 $).
- **Total : 99,22 $ hors livraison**, soit environ 19,84 $ par volant si on en fait 5. Livraison à part (environ 22 $ en DHL, ou groupée avec la commande du PCB principal).

Variante moins chère si on soude soi-même : PCB nus seulement (21,64 $) + 30 capteurs et 30 condensateurs achetés chez LCSC (environ 18 $), mais le SOT-23 se soude à la loupe.

À la commande : vérifier dans « Component Placements » que le point de la broche 1 du SOT-23 tombe bien sur la pastille du +3V3.

# Fichiers STL à imprimer

Exportés de `twelve_wheel_gsi.sc` le 18/12/2026, avec une tolérance de maillage de 0,02 mm. Tous les maillages sont fermés (étanches).

Avant l'export, le contrôle d'interférences a porté sur l'assemblage complet (231 corps). Il n'a trouvé qu'un défaut : les cloisons des anneaux de LEDs du panneau des encodeurs touchaient les coins des LEDs du PCB, sur quelques centièmes de mm³. Ce défaut est corrigé (dégagement de 0,2 mm autour de chaque LED) : il ne reste aucune interférence.

Les pièces sont exportées dans leur position de montage : le slicer les pose sur le plateau, il faut ensuite les tourner comme indiqué dans la colonne « Orientation ». Un fichier suffixé `_xN` s'imprime N fois.

- **PETG-CF** (buse acier trempé 0,4 ou 0,6) : coques, poignées, palettes, molettes et petites pièces noires.
- **PETG transparent** : capuchons de boutons, diffuseurs et pastilles des LEDs.

| Fichier | Qté | Matière | Orientation sur le plateau | Supports |
|---|---|---|---|---|
| `facade_centrale.stl` | 1 | PETG-CF | Telle quelle : dessous des parois sur le plateau, face visible en haut | Oui, arborescents, sous le dessus de la façade (cachés à l'intérieur) |
| `facade_oreille_G.stl` / `_D` | 1 + 1 | PETG-CF | Comme la façade centrale, pour que les surfaces soient identiques au raccord | Oui, à l'intérieur |
| `panneau_encodeurs.stl` | 1 | PETG-CF (ou autre couleur) | Retourné, face visible sur le plateau | Peu (cloisons des anneaux) |
| `cadre_ecran.stl` | 1 | PETG-CF | Tel quel, à plat | Non |
| `dos_central.stl` | 1 | PETG-CF | Tel quel, fond sur le plateau | Non |
| `dos_oreille_G.stl` / `_D` | 1 + 1 | PETG-CF | Tel quel | Non |
| `poignee_G.stl` / `_D` | 1 + 1 | PETG-CF | Couchée sur sa face arrière (telle quelle) | Oui, sous le repose-pouce |
| `support_palettes_G.stl` / `_D` | 1 + 1 | PETG-CF | Debout, posé sur le bout de la semelle (côté haut du volant) | Peu |
| `palette_vitesse_G.stl` / `_D` | 1 + 1 | PETG-CF | À plat (telle quelle), pour la solidité en flexion | Oui, arborescents |
| `palette_embrayage_G.stl` / `_D` | 1 + 1 | PETG-CF | À plat (telle quelle) | Très peu |
| `palette_fonction_G.stl` / `_D` | 1 + 1 | PETG-CF | À plat (telle quelle) | Oui, quelques-uns |
| `potard_x5.stl` | 5 | PETG-CF | Retourné, dessus sur le plateau | Peu (au fond du creux) |
| `roue_SET_PAGE_x2.stl` | 2 | PETG-CF | Couchée sur une face plate | Non |
| `roue_MAP_CRTL_x2.stl` | 2 | PETG-CF | Couchée sur une face plate | Non |
| `palier_molette_x4.stl` | 4 | PETG-CF | Couché sur sa grande face | Non |
| `capuchon_switch_7dir_x3.stl` | 3 | PETG-CF | Retourné, tête sur le plateau | Peu |
| `bride_ecran.stl` | 1 | PETG-CF | Telle quelle, à plat | Non |
| `serre_cable.stl` | 1 | PETG-CF | Couché sur son flanc fermé, ouverture vers le haut | Non |
| `capuchon_bouton_x12.stl` | 12 | PETG transparent | Retourné, tête sur le plateau | Peu (sous la collerette) |
| `diffuseur_encodeur_x5.stl` | 5 | PETG transparent | Retourné | Non |
| `pastille_LED_x20.stl` | 20 | PETG transparent | Telle quelle | Non |

L'orientation a été choisie en calculant, pour chaque pièce et chacune des 6 faces possibles, la surface en surplomb de plus de 45°. Pour les palettes, l'impression à plat est gardée malgré quelques supports, parce qu'elle est bien plus solide en flexion. La façade a de toute façon un surplomb important (le dessus au-dessus de la cavité) : la face visible en haut donne le plus bel aspect, et les supports restent cachés à l'intérieur.

**Pièces non imprimées** : plaque alu (découpe laser), PCB, écran, aimants, ressorts, axes, vis et inserts. Voir [docs/nomenclature.xlsx](../../docs/nomenclature.xlsx).

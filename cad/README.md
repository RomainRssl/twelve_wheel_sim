# CAO mécanique

Pièces mécaniques du volant (phase 4 du projet). **Style retenu le 17/12/2026 : type GSI Hyper P1** (volant endurance / Hypercar, poignées séparées, pas d'ouvertures dans la façade). L'ancienne étude façon Moza FSR V2 est archivée dans `archive_fsr/`.

## Fichiers

| Fichier | Contenu |
|---|---|
| `twelve_wheel_gsi.sc` | Design SolidCraft paramétrique : plaque alu, entretoises, PCB principal d'une seule pièce, écran VoCore 5″, toutes les commandes en volumes de repère, photo de référence en canevas |
| `gsi_hyper_p1_face.png` | Photo de face de référence (923 px = 300 mm) |
| `archive_fsr/` | Étude précédente façon FSR V2 |

## Paramètres principaux

| Paramètre | Valeur | Rôle |
|---|---|---|
| `T` | 4 mm | Épaisseur de la plaque alu |
| `qr_pcd`, `qr_d`, `qr_n` | 70 mm, 5,5 mm, 6 | Trous du QR Moza RS07 (diamètre de vis à confirmer : M5 ou M6) |
| `h_entretoise` | 8 mm | Hauteur des entretoises plaque → PCB |
| `t_pcb` | 1,6 mm | Épaisseur du PCB |

Plaque : 300 × 164 mm hors tout (oreilles comprises). Les poignées ASA se vissent sur les côtés, sous les oreilles.

## Empilement (de l'avant vers l'arrière)

Façade ASA → PCB principal (une seule carte, qui monte dans les oreilles jusqu'aux molettes MAP / CRTL et contourne les passages des doigts) → entretoises → plaque alu 4 mm → quick release Moza RS07.

Les positions données sont celles des **composants électriques** (encodeurs, switchs), pas des molettes qu'on touche.

## Disposition (mesurée sur `gsi_hyper_p1_face.png`, centre du volant = origine)

| Commande | X, Y (mm) — gauche / droite symétriques |
|---|---|
| Écran VoCore 5″ (module 119,3 × 68,7) | 0, 31 |
| Boutons G1 / D1 | ∓101, 54 |
| Boutons G2 / D2 | ∓80,5, 48 |
| Boutons G3 / D3 | ∓71, 30,4 |
| Switch 7 directions FUEL / OPT (à la place des molettes du GSI) | ∓68, 8,6 |
| Molettes au pouce SET / PAGE (position du composant électrique) | ∓72, −15 |
| Molettes des oreilles MAP / CRTL (position du composant électrique) | ∓119,5, 54 |
| Boutons G4 / D4 | ∓66, −34,6 |
| Boutons G5 / D5 | ∓64, −54 |
| Boutons G6 / D6 | ∓54, −72 |
| Encodeurs BIAS / SCRL | ∓36, −21,6 |
| Encodeur B BOX | 0, −31,4 |
| Encodeurs TC1 / TC2 | ∓23,5, −55,7 |
| Switch 7 directions MULTI | 0, −62,2 |

## LEDs sur le PCB (92 × SK6812 MINI-E, repères 3,2 × 2,8 mm)

| Groupe | Nombre | Position |
|---|---|---|
| Rev / shift au-dessus de l'écran | 14 | Y = 68,5, X de −45,5 à +45,5 (pas de 7 mm) |
| Drapeaux de chaque côté de l'écran | 3 + 3 | X = ±64, Y = 41 / 47 / 53 |
| Anneaux des 5 encodeurs | 5 × 12 | cercle de rayon 11 mm autour de chaque encodeur |
| Rétroéclairage des boutons | 12 | 4 mm au-dessus du centre de chaque bouton, sous le capuchon |

Entretoises déplacées pour rester sous le PCB redécoupé : (±90, 58), (±72, −3), (±38, −72).

## Boutons

Capuchon Ø 12 mm en PETG transparent (hauteur 9 mm, posé sur le poussoir), petit interrupteur CMS d'environ 4,2 × 3,2 mm au centre, LED à 4 mm du centre sous le capuchon.

## Façade ASA (corps `Facade`)

- Contour relevé sur la photo du GSI Hyper P1 : bosse au-dessus de l'écran (Y = 79), oreilles jusqu'à X = ±149,5 (Y 35 → 69), corps central ±84,5, logements latéraux pour les molettes SET / PAGE (jusqu'à ±97).
- Coque fermée posée sur la plaque alu (même contour) : paroi 2 mm, dessus 3 mm (z 21 → 24).
- Ouvertures : écran 109,6 × 61,6, Ø 26 encodeurs, Ø 12,4 boutons, 13,5 × 13,5 switchs 7 directions, fentes rev et drapeaux, fentes des roues (SET/PAGE 10 × 17 à X = ±90, MAP/CRTL 9 × 16 à X = ±135).
- Roues des molettes (axe X) : SET/PAGE Ø 16 × 10 à (±89,5 ; −16), MAP/CRTL Ø 15 × 8 à (±135 ; 52,7), reliées par un axe aux encodeurs posés sur le PCB.
- Anneaux diffuseurs PETG transparent (Ø 18 → 26, ép. 3 mm) dans les ouvertures des encodeurs.

## Poignées (provisoire)

Silhouette relevée sur la photo, extrudée sur 44 mm (z −20 → 24). Forme ergonomique et fixation sur la plaque à faire.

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

## Façade ASA (corps `Facade` + `Panneau_encodeurs` + `Cadre_ecran`)

- Contour repris d'une réplique imprimable du GSI Hyper P1 (STL), mis à l'échelle × 1,078 pour loger l'écran 5″ (≈ 301 × 170 mm). Plaque alu noyée dans l'impression : contour réduit de 4 mm, logée dans le `Dos_imprime` (ASA, z −2 → 4, fond de 2 mm percé pour les 6 vis du QR Ø 5,5 sur Ø 70, les 6 vis d'entretoises Ø 3,2 et le passage du câble).
- Coque fermée posée sur le dos imprimé : paroi 2 mm, dessus 3 mm (z 21 → 24).
- Pastilles PETG transparent Ø 3,2 × 3 mm dans les 20 trous de LEDs (rev + drapeaux).
- Contour lissé (coins arrondis tangents) et congé de 1,2 mm sur l'arête extérieure du dessus.
- Panneau central séparé (zone des 5 encodeurs + MULTI), comme le panneau carbone du GSI, entouré d'un liseré de façade de 3 mm.
- Cadre d'écran en relief de 2 mm autour de la fenêtre 109,6 × 61,6.
- Ouvertures : Ø 26 encodeurs, Ø 12,4 boutons, 13,5 × 13,5 switchs 7 directions, 14 trous Ø 3,2 pour les LEDs rev, 3 + 3 trous Ø 3,2 pour les drapeaux, fentes des roues SET/PAGE (X = ±90) et MAP/CRTL (X = ±135).
- Boutons repositionnés sur les trous de la réplique : (∓102,1 ; 51,9), (∓81,7 ; 46,9), (∓71,5 ; 28,8), (∓70,1 ; −36,2), (∓65,7 ; −58,1), (∓52,1 ; −75,5).
- PCB rogné de ~2 mm en haut des oreilles pour rester dans la coque.

## Poignées

Poignées de la réplique (deux demi-coques assemblées, échelle × 1,078), réparées et rognées à 0,3 mm du corps du volant, importées comme maillages. Les fichiers de la réplique ne sont pas dans ce dépôt (licence inconnue) ; le fichier `.sc` qui les contient reste en local.

## Potards des encodeurs

5 boutons (`Potard_BIAS`, `_BBOX`, `_SCRL`, `_TC1`, `_TC2`) : Ø 17 × 14 mm (z 22 → 36), 24 stries verticales Ø 1,6, chanfrein 1 mm sur le dessus, creux Ø 11 × 0,8 et repère de position, axe Ø 6 vers l'encodeur. Ils dépassent de 12 mm au-dessus de la façade, avec 0,5 mm de jeu dans les anneaux diffuseurs (Ø 18).

## Matériau et impression

- Coques en **PETG-CF** (au lieu de l'ASA) ; les efforts du retour de force passent par la plaque alu (vis traversantes métal contre métal), bossages renforcés autour des inserts.
- Buse : hotend Anycubic acier trempé pour **Kobra S1** (pas S1 Max) — S010362 en 0,6 mm (conseillé pour le CF) ou S010361 en 0,4 mm.
- Potards en plastique pour l'instant (version alu à étudier).

## Reste à faire en CAO

1. ~~Palettes~~ : fait (voir plus bas). Reste à vérifier le dégagement avec le moyeu du QR RS07 et dessiner les cartes Hall dans KiCad.
2. Fixations : façade ↔ dos (inserts M3), poignées ↔ dos/plaque (conversion des maillages en solides).
3. Molettes MAP/CRTL et SET/PAGE : roues crantées, axes, support des encodeurs couchés.
4. Capuchons des switchs 7 directions (FUEL, OPT, MULTI).
5. Capuchons des boutons : forme finale, pictogrammes, guidage.
6. Maintien de l'écran 5″.
7. Arrière : sortie du câble spiralé + serre-câble, encombrement du moyeu QR Moza RS07.
8. Découpe pour l'impression (volant ≈ 301 mm > plateau 250 × 250 de la Kobra S1).
9. Contrôle des interférences, surplombs, export STL par pièce.
10. Export vers KiCad : contour du PCB et positions des composants.

## Cloisonnement des LEDs (contre la diffusion d'une LED sur ses voisines)

- **Anneaux des encodeurs** : sous le panneau central, un fût intérieur (Ø 17–18), un fût extérieur (Ø 26–28) et 12 cloisons radiales de 1 mm entre les LEDs, du PCB (+0,2 mm) jusqu'au panneau. Les cloisons montent dans les diffuseurs, fendus par en dessous : il ne reste que 0,6 mm de PETG continu sur le dessus.
- **LEDs rev et drapeaux** : un puits de 5,2 mm (intérieur 3,8 mm) par LED, sous la façade.
- **Boutons** : une jupe Ø 14,8 (intérieur 12,8) autour de chaque capuchon, sous la façade.

## Palettes (6, capteur Hall)

![Palettes vues de l'arrière](palettes_vue.png)

Chaque côté porte 3 palettes sur un même support imprimé et un même axe :

| Palette | Usage | Envergure (Y) | Bout de palette |
|---|---|---|---|
| `Palette_Vit_*` | Vitesses (montée à droite, descente à gauche) | y 0 → 30 au pivot, −6 → 38 au bout | x ±146, derrière le haut de la poignée |
| `Palette_Emb_*` | Embrayages (lecture analogique) | y −52 → −20 au pivot | x ±140, derrière le bas de la poignée |
| `Palette_FN_*` | Fonction (au choix dans SimHub) | y 44 → 60 au pivot | x ±112, derrière la corne haute |

- **Pivot** : axe parallèle à Y en x = ±60, z = −28. Une tige filetée M3 inox de 125 mm par côté (trou Ø 3,1 dans le support, Ø 3,2 dans les palettes), tenue par des écrous nylstop.
- **Support** (`Support_palettes_G/D`) : semelle 26 × 120 × 4 mm et âme de 10 mm. 8 vis M3 × 10 traversent le dos imprimé et se vissent dans la plaque alu, taraudée M3 (perçage Ø 2,5). Des fentes de 0,4 mm de jeu par côté logent les moyeux Ø 10.
- **Rappel et butées** : un ressort Ø 5 × 6 mm entre la tablette du support et la palette (logé dans un lamage de chaque côté). Au repos, un ergot sur le moyeu appuie contre le plafond de la fente. En tirant, la palette vient sur une butée de la tablette : 0,7 mm de course à la butée, soit environ 2,4 mm en bout de palette.
- **Capteur** : aimant Ø 5 × 2 N52 noyé dans la palette à x ±71,5. DRV5055 sur une petite carte 11 × 10 mm collée sous la tablette. Écart de 1,3 mm au repos, qui se réduit quand on tire. Un passage de fils Ø 6 dans le dos et la plaque, en (±79, 38), rejoint le PCB principal.
- **Dégagements vérifiés** : aucune interférence avec les autres corps solides. Palette en butée, il reste ≥ 0,8 mm avec le maillage des poignées (3,3 mm au repos pour l'embrayage, 5,2 mm pour les vitesses).
- **Impression** : palettes à plat (face arrière sur le plateau), supports debout sur la semelle. PETG-CF.

À valider au premier essai : la sensibilité des embrayages (course de l'aimant ≈ 0,35 mm). Si la plage est trop courte, on peut rapprocher la butée du bout ou éloigner l'aimant du pivot.

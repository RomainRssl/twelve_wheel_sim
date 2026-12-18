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
| `qr_pcd`, `qr_d`, `qr_n` | 70 mm, 5,5 mm, 6 | Trous du QR Moza 70 mm (diamètre de vis à confirmer : M5 ou M6) |
| `h_entretoise` | 8 mm | Hauteur des entretoises plaque → PCB |
| `t_pcb` | 1,6 mm | Épaisseur du PCB |

Plaque : 300 × 164 mm hors tout (oreilles comprises). Les poignées se vissent sur 4 languettes de la plaque.

## Empilement (de l'avant vers l'arrière)

Façade ASA → PCB principal (une seule carte, qui monte dans les oreilles jusqu'aux molettes MAP / CRTL et contourne les passages des doigts) → entretoises → plaque alu 4 mm → QR Moza 70 mm.

Les positions données sont celles des **composants électriques** (encodeurs, switchs), pas des molettes qu'on touche.

## Disposition (mesurée sur `gsi_hyper_p1_face.png`, centre du volant = origine)

| Commande | X, Y (mm) — gauche / droite symétriques |
|---|---|
| Écran VoCore 5″ (module 119,3 × 68,7) | 0, 31 |
| Boutons G1 / D1 | ∓101, 54 |
| Boutons G2 / D2 | ∓80,5, 48 |
| Boutons G3 / D3 | ∓71, 30,4 |
| Switch 7 directions FUEL / OPT (à la place des molettes du GSI) | ∓68, 8,6 |
| Molettes au pouce SET / PAGE (encodeur EC10E, axe de la roue) | ∓81,3, −16 (axe ∓88, −16) |
| Molettes des oreilles MAP / CRTL (encodeur EC10E, axe de la roue) | ∓127,8, 52,7 (axe ∓134, 52,7) |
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
- Ouvertures : Ø 26 encodeurs, Ø 11,6 boutons (chanfrein 0,4), Ø 10 switchs 7 directions (trous ronds, pour l'inclinaison et la rotation), 14 trous Ø 3,2 pour les LEDs rev, 3 + 3 trous Ø 3,2 pour les drapeaux, fentes des roues SET/PAGE (X = ±90) et MAP/CRTL (X = ±135).
- Boutons repositionnés sur les trous de la réplique : (∓102,1 ; 51,9), (∓81,7 ; 46,9), (∓71,5 ; 28,8), (∓70,1 ; −36,2), (∓65,7 ; −58,1), (∓52,1 ; −75,5).
- PCB rogné de ~2 mm en haut des oreilles pour rester dans la coque.

## Poignées

![Vue de face](vue_face.png)

![Profil d'une poignée](poignee_profil.png)

Poignées dessinées pour ce projet (elles remplacent les maillages de la réplique, supprimés du modèle) :

- **Forme** : contour en arcs tangents, extrudé sur 32 mm (z −8 → 24, le dessus affleure la façade, l'arrière dépasse de 6 mm derrière le dos), 27 à 34 mm de large selon la hauteur. Congés de 8,4 mm devant et derrière, d'où une section presque ovale. Le tour fait environ 118 mm, l'équivalent d'un cylindre de Ø 37 mm.
- **Ergonomie** : une étude du NIOSH sur des poignées cylindriques donne 30 à 40 mm comme diamètres les plus confortables, avec un optimum à 19,7 % de la longueur de la main (Kong & Lowe, 2005). Pour une main de 175 à 190 mm, cela fait Ø 34 à 37. Historique : 43 mm d'épaisseur (≈ Ø 47), puis 36 mm (≈ Ø 42), puis 32 mm (≈ Ø 37) le 18/12.
- **Conseil** : imprimer d'abord une poignée seule pour l'essayer en main avant de lancer tout le volant.
- **Jeu** de 0,3 mm avec la caisse, au contact du flanc (x ±97,4, y −30 → −6,7) et sous la corne (y ≈ 31 → 33).
- **Fixation** : la plaque alu est prolongée par 2 languettes par côté (26 × 19 mm le long du flanc, 22 × 25 mm sous la corne). Elles traversent le rebord du dos et s'emboîtent dans un logement de la poignée (jeu de 0,2 mm). 4 vis M3 × 8 par poignée, par l'arrière (lamages Ø 6,5 profonds de 4 mm), se vissent dans les languettes taraudées M3. La poignée tient donc directement sur l'alu.
- **Ordre de montage** : visser les poignées avant de poser les palettes, car les lames cachent certaines vis.
- **Dégagements** : aucune interférence ; palettes en butée, 14 mm de marge pour les vitesses et 15 mm pour les embrayages.
- **Impression** : une pièce par poignée, à découper pour le plateau avec le reste (point 8).

## Potards des encodeurs

5 boutons (`Potard_BIAS`, `_BBOX`, `_SCRL`, `_TC1`, `_TC2`) : Ø 17 × 14 mm (z 22 → 36), 24 stries verticales Ø 1,6, chanfrein 1 mm sur le dessus, creux Ø 11 × 0,8 et repère de position, axe Ø 6 vers l'encodeur. Ils dépassent de 12 mm au-dessus de la façade, avec 0,5 mm de jeu dans les anneaux diffuseurs (Ø 18).

## Matériau et impression

- Coques en **PETG-CF** (au lieu de l'ASA) ; les efforts du retour de force passent par la plaque alu (vis traversantes métal contre métal), bossages renforcés autour des inserts.
- Buse : hotend Anycubic acier trempé pour **Kobra S1** (pas S1 Max) — S010362 en 0,6 mm (conseillé pour le CF) ou S010361 en 0,4 mm.
- Potards en plastique pour l'instant (version alu à étudier).

## Reste à faire en CAO

1. ~~Palettes~~ : fait (voir plus bas). Reste à vérifier le dégagement avec le QR Moza et dessiner les cartes Hall dans KiCad.
2. ~~Fixations~~ : façade ↔ dos et poignées ↔ plaque faites (voir plus bas).
3. ~~Molettes~~ : faites (voir plus bas). Cotes de l'encodeur EC10E à vérifier sur pièce.
4. ~~Capuchons des switchs 7 directions~~ : faits (voir plus bas).
5. ~~Capuchons des boutons~~ : faits (voir plus bas). Pictogrammes encore à définir.
6. ~~Maintien de l'écran 5″~~ : fait (voir plus bas).
7. ~~Arrière~~ : fait (voir plus bas).
8. ~~Découpe pour l'impression~~ : fait (voir plus bas).
9. ~~Contrôle des interférences, surplombs, export STL~~ : fait, voir [stl/README.md](stl/README.md).
10. ~~Export vers KiCad~~ : fait, voir [hardware/cao](../hardware/cao/README.md). Le PCB a reçu 4 languettes sous les encodeurs et les paliers des molettes.

## Cloisonnement des LEDs (contre la diffusion d'une LED sur ses voisines)

- **Anneaux des encodeurs** : sous le panneau central, un fût intérieur (Ø 17–18), un fût extérieur (Ø 26–28) et 12 cloisons radiales de 1 mm entre les LEDs, du PCB (+0,2 mm) jusqu'au panneau. Les cloisons montent dans les diffuseurs, fendus par en dessous : il ne reste que 0,6 mm de PETG continu sur le dessus.
- **LEDs rev et drapeaux** : un puits de 5,2 mm (intérieur 3,8 mm) par LED, sous la façade.
- **Boutons** : une jupe Ø 14,8 (intérieur 12,8) autour de chaque capuchon, sous la façade.

## Palettes (6, capteur Hall)

![Palettes vues de l'arrière](palettes_vue.png)

Chaque côté porte 3 palettes sur un même support imprimé et un même axe (x = ±60, z = −30).

| Palette | Usage | Plan de la lame | Bout de palette | Course en bout |
|---|---|---|---|---|
| `Palette_Vit_*` | Vitesses (contour en arcs, arêtes arrondies R1,5) | z −32 → −27 | x ±146 | **5 mm** |
| `Palette_Emb_*` | Embrayages (analogiques) | z −38 → −33 | x ±140 | **10 mm** |
| `Palette_FN_*` | Fonction | z −32 → −27 | x ±112 | **4 mm** |

Aucun fabricant (Fanatec, Simagic, Asetek, Ascher) ne publie la course de ses palettes : ces valeurs sont des cibles. Les butées sont imprimées dans le support, donc il suffit de les limer ou de les recharger pour ajuster.

- **Pivot** : une tige filetée M3 inox de 125 mm par côté (trou Ø 3,1 dans le support, Ø 3,2 dans les moyeux Ø 10), tenue par des écrous nylstop.
- **Support** (`Support_palettes_G/D`) : une âme profilée (semelle 28 mm, transitions arrondies, bas en demi-cercle autour de l'axe), un toit continu à coins arrondis R5 au-dessus des vitesses et de la fonction, une tablette arrondie pour l'embrayage, des ponts en U pour le clac. Congés de 1 à 1,5 mm sur les arêtes visibles et sur les bords des fentes. Fixation : 8 vis M3 × 8, posées sur des lamages plats, qui se vissent dans la plaque alu taraudée M3 (perçage Ø 2,5).
- **Repos** : embrayages poussés par leur ressort jusqu'à ce que l'ergot du moyeu touche le plafond de la fente ; vitesses et fonction tenues par le clac magnétique (voir plus bas).
- **Ressorts** : seulement sur les embrayages. Ø 5 mm, longueur libre 14 mm, logés à 11,6 mm.
- **Capteurs** : **DRV5055A4** (±169 mT) sur une carte de 11 × 10 mm collée sous la tablette, aimant Ø 5 × 2 N52 noyé dans la palette. La version A1 saturait à ces distances.
  - Vitesses et fonction : aimant à 11,5 mm du pivot, 3,3 mm sous le capteur au repos. Environ 80 → 110 mT, à lire par seuil.
  - Embrayages : aimant à 35 mm du pivot, 6,9 mm sous le capteur au repos, 2,5 mm en fin de course. Environ 17 → 120 mT, soit à peu près 1 000 pas d'ADC exploitables.
- **Fils** : un passage Ø 6 dans le dos et la plaque, en (±79, 38).
- **Dégagements vérifiés** : aucune interférence entre corps solides. Palette en butée, il reste 14 mm avec la poignée pour les vitesses et 15 mm pour les embrayages.
- **Impression** : palettes à plat, supports debout sur la semelle. PETG-CF.

### « Clac » magnétique (vitesses et fonction)

Le principe est celui des modules du commerce : une paire d'aimants Ø 8 × 3 N52 se colle au repos, on sent le décrochage quand on tire, et l'attraction ramène la palette.

- **Aimant mobile** (`Aimant_clac_*`) : noyé par-dessous dans la palette, à x ±80, soit 20 mm du pivot.
- **Aimant fixe** (`Aimant_clac_fixe_*`) : dans un pont du support sous la palette, relié à l'âme par deux bras. Les pôles des deux aimants sont opposés : ils s'attirent.
- **Repos** : la palette vient sur le pont, avec 0,5 mm entre les faces. On y colle un patin silicone ou feutre de 0,5 mm, qui sert de butée et coupe le bruit.
- **En butée de fin de course** : l'écart entre aimants monte à environ 1,7 mm pour les vitesses et 2 mm pour la fonction. L'attraction chute nettement, d'où l'effet « clac », mais reste assez forte pour ramener la palette.
- **Ressort** : aucun sur ces palettes, le retour est entièrement magnétique.
- **Réglage** : si c'est trop dur, patin plus épais ou aimants Ø 6. Si c'est trop mou, patin plus fin ou aimants Ø 8 × 4.
- **Capteur Hall** : les aimants du clac ajoutent un champ fixe près du capteur. Ce n'est pas gênant, puisque les vitesses et la fonction sont lues par seuil, mais il faudra calibrer le seuil une fois monté.

## Fixation façade ↔ dos

![Positions des 17 bossages](bossages_facade.png)

- 17 bossages Ø 10 × 7,5 mm sous la façade (z 4 → 11,5), accolés à la paroi de 2 mm, à 6,5 mm du bord. Ils sont répartis tous les 50 mm environ, en évitant les entretoises, les LEDs montées sous le PCB, les passages de fils et la sortie du câble. Le haut des bossages reste à 0,5 mm sous le PCB.
- Chaque bossage reçoit un insert laiton M3 × 5,7 (trou Ø 4,0 × 6), posé au fer par le dessous avant le montage.
- Les vis M3 × 10 à tête bombée (ISO 7380) arrivent par l'arrière. Elles passent un lamage Ø 6,5 dans le dos, puis un trou Ø 3,4 dans la plaque alu. La tête appuie sur l'alu : la plaque est serrée entre la façade et le dos.
- Contrôle d'interférences : rien de nouveau (le contact des roues SET/PAGE avec la façade est corrigé avec les molettes).

## Molettes au pouce (SET, PAGE, MAP, CRTL)

![Molettes et capots](molettes_vue.png)

- **Encodeur** : Alps EC10E1220501 (LCSC C160889), un encodeur de molette de souris à axe creux. Il a 12 impulsions et 24 crans, et son axe est à 9 mm du PCB (z 22,6). Un EC11 couché ne tient pas : il n'y a que 7,4 mm entre le PCB et le dessous de la façade.
- **Roues** : SET/PAGE Ø 18 × 8 mm avec 30 stries, MAP/CRTL Ø 17 × 7 mm avec 28 stries. Chanfreins de 0,6 mm. Alésage Ø 3,05 pour un axe acier Ø 3 qui traverse le palier, la roue et l'encodeur.
- **Paliers** (`Palier_*`) : flasques de 2 mm côté extérieur, posés sur le PCB, avec un trou Ø 3,2.
- **Capots** : la façade est surélevée de 4 mm (z 24 → 28) au-dessus de chaque molette. Coins R4, congé R2 sur le dessus. Une fenêtre laisse passer la roue, et des logements par-dessous reçoivent l'encodeur et le palier. Les roues dépassent du capot d'environ 3,5 mm (SET/PAGE) et 3 mm (MAP/CRTL).
- **Position des axes** : SET/PAGE en (±88 ; −16), MAP/CRTL en (±134 ; 52,7).
- **À vérifier à la réception des encodeurs** : la hauteur et l'épaisseur du boîtier (modélisé 9,8 × 4,4 × 13 mm), et la forme du trou de l'axe (Ø 3,6 annoncé : rond, à méplat ou cannelé ?). Il faudra peut-être un axe à méplat ou une petite douille d'adaptation.

## Capuchons des switchs 7 directions (FUEL, OPT, MULTI)

![Capuchons des switchs](capuchons_switchs.png)

- **Switch** : Alps RKJXT1F42001. Une seule tige gère les 4 directions, la poussée centrale et l'encodeur (30 crans). La tige s'incline de 9° maximum par direction.
- **Tête** : Ø 13 × 5 mm (z 28 → 33), 20 stries pour la rotation, congé R1,2 sur le dessus, chanfrein de 0,4 mm dessous. Une cuvette Ø 8,6 de 0,5 mm accueille le pouce. 4 repères de direction et un point central sont gravés.
- **Tige** : Ø 6, visible sur 4 mm entre la façade et la tête, avec un congé R1 sous la tête. Elle traverse un trou rond Ø 10 avec 2 mm de jeu radial, assez pour l'inclinaison de 9°.
- **Façade** : les anciennes découpes carrées de 13,5 mm sont rebouchées, il ne reste que le trou rond (dans le panneau des encodeurs pour MULTI).
- **Fixation** : alésage Ø 2,5 × 6 mm. La forme exacte de la tige du RKJXT (méplat, cannelures) n'est pas lisible sur la fiche technique ; l'alésage est à caler à la réception, comme pour les EC10E.

## Capuchons des boutons (G1 à G6, D1 à D6)

![Capuchons des boutons](capuchons_boutons.png)

Capuchons en PETG transparent, rétroéclairés par la LED SK6812 placée sous chacun.

- **Tête** : Ø 11 × 5,2 mm (z 20,8 → 26), soit 2 mm au-dessus de la façade. Congé R1 sur le dessus et cuvette Ø 8 de 0,4 mm pour le doigt.
- **Collerette** : Ø 12,4 × 4,2 mm (z 16,6 → 20,8), guidée dans la jupe Ø 12,8 de la façade. Elle bute 0,2 mm sous la façade, ce qui retient le capuchon : il se monte par l'arrière, avant de fermer la façade.
- **Poussoir** : téton central Ø 2,5 qui appuie sur le bouton tactile SKRPACE010.
- **Façade** : trous ramenés de Ø 12,4 à Ø 11,6 (0,3 mm de jeu par côté), avec un chanfrein de 0,4 mm.
- **Pictogrammes** : à définir. Ils peuvent être gravés dans la cuvette, ou peints puis grattés pour laisser passer la lumière.

## Maintien de l'écran VoCore 5″

![Maintien de l'écran, vu de dessous](maintien_ecran.png)

L'écran (119,3 × 68,7 × 3,6) a une dalle en verre de 0,2 mm très fragile, sans trou de fixation. VoCore recommande de ne jamais appuyer sur la dalle : il est donc pris en sandwich entre deux cadres de mousse.

- **Fenêtre** : 109,6 × 61,6 dans la façade, exactement la zone active annoncée par VoCore.
- **Position** : écran remonté à z 16,9 → 20,5, contre la façade.
- **Joint avant** (`Joint_ecran`) : mousse adhésive de 0,5 mm (z 20,5 → 21), cadre de 119,3 × 68,7 avec une fenêtre de 111,6 × 63,6. Il cache le bord de la dalle et amortit.
- **Centrage** : 3 rebords de 1,3 mm sous la façade (haut, gauche, droite) avec 0,3 mm de jeu. En bas, c'est le bord du panneau des encodeurs qui tient l'écran.
- **Bride arrière** (`Bride_ecran`, PETG-CF) : cadre de 1,5 mm (z 14,9 → 16,4) avec une fenêtre de 113 × 60. Ses 4 oreilles sont vissées en M2 × 6 autotaraudeuses dans 4 bossages Ø 6 de la façade, en (±63,5 ; −1,5) et (±63,5 ; 65,5). Une mousse de 0,5 mm (`Mousse_ecran`) fait le ressort entre la bride et l'écran. La bride est dégagée sur 98 mm en haut pour laisser passer les cloisons des LEDs rev.
- **Carte et câble** : la fenêtre de la bride laisse la place à la carte MPRO et à la sortie USB-C. La position exacte du connecteur reste à vérifier sur la pièce ou sur le STEP de VoCore.
- **Switchs 7 directions** : leurs volumes de repère ont été corrigés (boîtier 13 × 13 × 6 et tige Ø 4) pour ne plus traverser la façade.
- **Montage** : façade retournée, poser le joint avant, l'écran, la mousse arrière, puis visser la bride, avant de mettre le PCB.

## Arrière : QR Moza, prise USB-C et serre-câble

![Arrière du volant](arriere_serre_cable.png)

- **QR Moza 70 mm** (`QR_Moza`) : il est fixé par 6 vis M5 sur le cercle de 70 mm, au centre (0 ; 0). Le volume dessiné n'est qu'un encombrement approximatif (collerette Ø 80 × 8, corps Ø 56 × 28), en attendant les vraies cotes : à mesurer à la réception. Il ne touche ni les palettes, ni leurs supports, ni le dos.
- **Prise USB-C** (`Prise_USB_C`) : prise verticale montée sous le PCB en (0 ; 55), avec l'ouverture vers l'arrière, entre la plaque et le PCB (z 4,5 → 12). Elle est en face du passage de câble existant (16 × 8 dans la plaque et le dos). La référence exacte sera choisie dans KiCad.
- **Fiche** (`Fiche_USB_C`) : fiche droite du câble spiralé. Le surmoulage de 12,3 × 6,5 × 20 arrive au ras du dos.
- **Serre-câble** (`Serre_cable`, PETG-CF) : un capot de 18 × 13 × 24 mm, avec une semelle de 34 × 13 et des congés partout. Il coiffe le surmoulage et le câble sort par un trou Ø 4,8 au fond. Il est ouvert côté QR, pour l'enfiler une fois la fiche branchée, puis il est vissé par 2 vis M3 × 10 en (±13 ; 55), à travers le dos, dans la plaque alu taraudée. Une traction sur le câble est reprise par le capot et la plaque, pas par la prise soudée au PCB.
- **À vérifier** : le surmoulage du câble choisi doit faire au plus 12,3 × 6,5 mm. Sinon, il suffit d'agrandir le logement du capot (13,3 × 7,3).

## Vue éclatée

![Vue éclatée, de face](vue_eclatee_avant.png)
![Vue éclatée, de l'autre côté](vue_eclatee_arriere.png)

De haut en bas :
- potards, cadre d'écran, capuchons et diffuseurs ;
- panneau des encodeurs, puis façade ;
- joint, écran VoCore, mousse et bride ;
- PCB avec ses composants et les paliers des molettes ;
- entretoises, plaque alu, dos imprimé ;
- fiche USB-C et serre-câble, puis QR Moza.

Les poignées sont écartées sur les côtés et les ensembles de palettes en dessous.

La vue est obtenue en déplaçant temporairement les corps (`solid.move`), puis en supprimant ces déplacements : le fichier `.sc` reste assemblé.

## Découpe pour le plateau 250 × 250

![Pièces découpées (oreilles en couleur)](decoupe_impression.png)

Seules la façade et le dos dépassent du plateau de la Kobra S1 (301 mm de large). Ils sont coupés par 2 plans verticaux en X = ±118 :

| Pièce | Taille | Contenu |
|---|---|---|
| `Facade` (centrale) | 236 × 170 × 24 mm | Écran, boutons G2 à G6 / D2 à D6, switchs, molettes SET / PAGE, 17 bossages |
| `Facade_oreille_G` / `_D` | 33 × 35 mm environ | Molette MAP / CRTL, 2 bossages |
| `Dos_imprime` (central) | 236 × 170 × 6 mm | Logement de la plaque, passage du câble |
| `Dos_oreille_G` / `_D` | 33 × 35 mm environ | Bout du logement de la plaque |

- **Pourquoi X = ±118** : c'est le seul endroit où la coupe ne traverse aucune commande. Elle passe entre le bouton G1 / D1 et le bossage en (±110 ; 58) d'un côté, et la molette MAP / CRTL de l'autre.
- **Tenue** : la plaque alu reste d'une seule pièce (découpe laser), c'est elle qui porte tout. Chaque oreille de façade est vissée dessus par 2 vis M3 : le bossage existant en (±144,2 ; 45,7) et un nouveau en (±144 ; 57), avec un trou Ø 3,4 ajouté dans la plaque et un lamage dans le dos. Les oreilles du dos sont serrées par les mêmes vis. Le joint de la façade est en plus collé (époxy ou cyanoacrylate) pour un raccord propre.
- **Autres pièces** : elles tiennent toutes sur le plateau (la plus grande, une poignée, fait 58 × 136 mm).

![Fixation d'une oreille : oreille de façade en haut, plaque alu, oreille du dos, 2 vis M3](fixation_oreille.png)

Empilement d'une oreille, de haut en bas : l'oreille de façade (avec ses 2 bossages et leurs inserts), la languette de la plaque alu qui dépasse sous l'oreille, l'oreille du dos, puis les 2 vis M3 × 10 qui remontent de l'arrière.

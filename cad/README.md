# CAO mécanique

Pièces mécaniques du volant (phase 4 du projet).

- Plaque structurelle alu 4 mm, perçage du QR Moza RS07 (6 vis, entraxe 70 mm)
- Coque, poignées et habillages imprimés en ASA, fixés avec des inserts laiton
- Diffuseurs translucides des anneaux de LED

À venir : sources CAO, `stl/` (pièces à imprimer), `dxf/` (découpe de la plaque et contour du PCB).

## Fichiers

| Fichier | Contenu |
|---|---|
| `twelve_wheel_sim.sc` | Design SolidCraft paramétrique (v0, 17/12/2026) : plaque alu, entretoises, PCB principal, 2 cartes filles, écran VoCore 5″, 5 encodeurs, 10 boutons, 2 switchs 7 directions, molettes BB/DIFF en volumes de repère |

### Paramètres principaux

| Paramètre | Valeur | Rôle |
|---|---|---|
| `W` × `H` | 280 × 150 mm | Contour de la plaque alu |
| `T` | 4 mm | Épaisseur de la plaque |
| `qr_pcd`, `qr_d`, `qr_n` | 70 mm, 5,5 mm, 6 | Trous du QR (diamètre de vis à confirmer : M5 ou M6) |
| `ouvH_int`, `ouvH_ext`, `ouvH_y1`, `ouvH_y2`, `ouvH_r` | 73, 111, 7,5, 42,5, 10 mm | Ouverture haute des doigts (bords X intérieur/extérieur, bas/haut, rayon) |
| `ouvB_int`, `ouvB_ext`, `ouvB_y1`, `ouvB_y2`, `ouvB_r` | 74,5, 108, −64,5, −20,7, 12 mm | Ouverture basse des doigts |
| `h_entretoise` | 8 mm | Hauteur des entretoises plaque → PCB |
| `t_pcb` | 1,6 mm | Épaisseur du PCB |

### Empilement (de l'avant vers l'arrière)

Façade ASA → PCB principal (+ 2 cartes filles latérales pour les boutons des côtés et les switchs 7 directions) → entretoises → plaque alu → quick release Moza RS07.

### Disposition (mesurée au pixel sur `fsr_v2_face.png`, 851 px = 280 mm, centre du volant = origine)

| Commande | X, Y (mm) — côté gauche, le droit est symétrique | Support |
|---|---|---|
| DRS / P | ∓120, 42 | carte fille |
| BOX / PL | ∓97,5, 56 | carte fille |
| S1 / S2 | ∓74, 59 | PCB principal |
| K / TR | ∓63, 14 | PCB principal |
| Molette BB / DIFF | ∓76, 30 (en haut à l'intérieur de l'ouverture haute) | PCB principal (bord) |
| Switch 7 directions | ∓77, −3 (traverse entre les 2 ouvertures) | PCB principal (bord) |
| R / N | ∓25,5, −24 | PCB principal |
| MGU / MIX | ∓52, −33 | PCB principal |
| ERS | 0, −43 | PCB principal |
| TC / ABS | ∓33, −58 | PCB principal |
| Écran VoCore 5″ | 0, 25 (centre) | PCB principal |

La photo de référence est insérée dans le design SolidCraft (canevas `Reference_FSR_V2`, semi-transparent, devant le modèle).

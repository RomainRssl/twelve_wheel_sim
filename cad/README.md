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
| `doigt_x`, `doigt_haut`, `doigt_bas`, `doigt_l` | 95, 17, 22, 36 mm | Ouvertures des doigts (centre X, centres d'arc haut/bas, largeur) |
| `h_entretoise` | 8 mm | Hauteur des entretoises plaque → PCB |
| `t_pcb` | 1,6 mm | Épaisseur du PCB |

### Empilement (de l'avant vers l'arrière)

Façade ASA → PCB principal (+ 2 cartes filles latérales pour les boutons des côtés et les switchs 7 directions) → entretoises → plaque alu → quick release Moza RS07.

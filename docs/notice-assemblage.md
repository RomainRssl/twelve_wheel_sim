# Notice d'assemblage — Twelve Wheel Sim

> **Statut : trame.** Les étapes marquées 🚧 dépendent de la CAO ou du PCB, qui ne sont pas encore terminés. Elles seront complétées, avec photos et schémas, au fur et à mesure.

Volant de simracing style endurance (inspiré du GSI Hyper P1), écran 5″, 12 boutons rétroéclairés, 5 potards avec anneau de LEDs, 3 switchs 7 directions, 4 molettes, 6 palettes à capteur Hall. Montage sur base Moza par le QR Moza 70 mm.

## 0. Avant de commencer

### Ce qu'il faut acheter

Toute la liste, avec références, quantités et prix : [nomenclature.xlsx](nomenclature.xlsx).

### Outillage

- Imprimante 3D capable d'imprimer du PETG-CF (buse en acier trempé obligatoire, 0,6 mm conseillée)
- Fer à souder fin et soudure
- Fer à souder avec panne pour inserts (ou fer classique + embout) pour les inserts laiton
- Clés Allen / tournevis pour vis M3 et M5
- Multimètre (contrôles avant mise sous tension)
- PC Windows avec SimHub

### Niveau requis

- Soudure de composants traversants (encodeurs) et de fils
- Impression de pièces techniques (PETG-CF, supports)
- Pose d'inserts laiton à chaud

## 1. Commander les pièces

1. Commander le PCB principal et les cartes des palettes chez JLCPCB avec l'assemblage CMS, à partir des fichiers du dossier [`hardware/production/`](../hardware/) (Gerber, BOM, CPL). 🚧
2. Commander les composants traversants (encodeurs, switchs 7 directions s'ils ne sont pas posés par JLCPCB).
3. Commander l'écran VoCore 5″, le QR Moza 70 mm (réf. RS07), le câble USB-C spiralé.
4. Faire découper la plaque alu 4 mm à partir du fichier DXF du dossier [`cad/`](../cad/). 🚧
5. Quincaillerie : inserts laiton M3, vis M3 et M5, aimants, ressorts, axes des palettes.

## 2. Imprimer les pièces

Liste des pièces : onglet « Pièces imprimées » de la [nomenclature](nomenclature.xlsx). Fichiers STL : dossier [`cad/`](../cad/). 🚧

| Matériau | Pièces |
|---|---|
| PETG-CF | Façade, dos, panneau des encodeurs, cadre d'écran, poignées, palettes, potards, roues des molettes, capuchons des switchs |
| PETG transparent | Capuchons de boutons, anneaux diffuseurs, pastilles des LEDs |

Conseils :

- Sécher le PETG-CF avant impression (il reprend vite l'humidité).
- Buse acier trempé : le carbone use une buse laiton en quelques heures.
- La façade et le dos font environ 301 mm de large : ils sont livrés découpés en plusieurs morceaux pour un plateau de 250 × 250 mm. 🚧
- Paramètres d'impression recommandés (température, remplissage, orientation, supports) : 🚧

## 3. Préparer les pièces imprimées

1. Retirer les supports, ébavurer.
2. Poser les inserts laiton M3 à chaud (température d'impression + 10 à 20 °C), bien perpendiculaires. Emplacements : 🚧
3. Assembler les morceaux de la façade et du dos (tenons ou vis). 🚧

## 4. Préparer l'électronique

1. Contrôler visuellement le PCB assemblé par JLCPCB.
2. Souder les composants traversants : 5 encodeurs des potards (EC11), 4 encodeurs des molettes (EC10E). 🚧
3. Contrôler au multimètre l'absence de court-circuit entre 5 V, 3,3 V et la masse.
4. Brancher le PCB seul au PC et flasher le firmware (voir [firmware/](../firmware/README.md)). 🚧
5. Tester chaque commande et chaque LED avant de fermer le volant (outil de test : 🚧).

## 5. Assembler le volant

1. **Plaque alu dans le dos imprimé** : la plaque arrive avec 26 croix gravées. Avant tout montage, pointer chaque croix, percer à Ø 2,5, tarauder M3 de part en part, ébavurer et enlever les copeaux. Poser ensuite la plaque dans son logement.
2. **Quick release** : fixer le QR Moza à l'arrière par les 6 vis M5 (cercle de 70 mm), qui traversent le dos et la plaque.
3. **Entretoises** : visser les 6 entretoises sur la plaque.
4. **Écran** : mettre en place l'écran VoCore 5″ et son maintien. 🚧
5. **PCB** : poser le PCB sur les entretoises, raccorder l'écran au port USB du hub. 🚧
6. **Façade** : la façade et le dos sont en 3 morceaux chacun (partie centrale + 2 oreilles). Poser les 19 inserts M3 au fer dans les bossages sous la façade (2 dans chaque oreille). Coller les oreilles de façade sur la partie centrale (époxy ou cyanoacrylate), en les alignant sur la plaque alu. Poser la façade sur le dos, puis visser par l'arrière avec 19 vis M3 × 10 à tête bombée : elles traversent le dos et la plaque alu.
7. **Panneau des encodeurs, cadre d'écran** : mettre en place. 🚧
8. **Diffuseurs et pastilles** : insérer les anneaux diffuseurs autour des encodeurs et les pastilles dans les trous de LEDs.
9. **Capuchons et potards** : clipser les 12 capuchons de boutons, monter les 5 potards sur les axes des encodeurs, les capuchons des switchs 7 directions.
10. **Molettes** : coller ou visser les 4 paliers sur le PCB. Enfiler l'axe Ø 3 dans le palier, la roue puis l'encodeur. Vérifier que la roue tourne librement dans la fenêtre du capot une fois la façade posée.
11. **Poignées** : engager chaque poignée sur ses 2 languettes alu et la visser par l'arrière avec 4 vis M3 × 8. À faire avant les palettes.
12. **Palettes** :
    - Coller un aimant Ø 5 × 2 dans chaque palette, toujours le même pôle vers le capteur.
    - Clac magnétique (vitesses et fonction) : coller un aimant Ø 8 × 3 sous chaque palette et un autre dans le pont du support, pôles opposés (ils doivent s'attirer). Coller un patin de 0,5 mm sur le pont.
    - Coller les 6 cartes Hall sous les tablettes des supports et passer les fils par les trous Ø 6 du dos.
    - Visser chaque support avec 8 vis M3 × 8.
    - Placer le ressort des embrayages, présenter les 3 palettes dans leurs fentes, enfiler la tige M3 et serrer les écrous nylstop sans bloquer la rotation. Vis des supports : M3 × 8.
13. **Câble** : brancher la fiche du câble USB-C spiralé dans la prise, au-dessus du QR. Enfiler le serre-câble par le côté du QR (le câble passe dans la fente), puis le visser avec 2 vis M3 × 10.

## 6. Mise en route

1. Brancher le câble sur un hub USB alimenté côté rig (les LEDs peuvent consommer jusqu'à environ 1 A).
2. Vérifier dans Windows que la manette et l'écran sont reconnus.
3. SimHub :
   - écran : ajouter un écran « VoCore » et choisir un dashboard ;
   - LEDs : protocole série `NAME=VALUE` (voir [firmware/](../firmware/README.md)) ; profil SimHub 🚧
4. Calibrer les palettes d'embrayage (course min/max). 🚧
5. Monter le volant sur la base Moza.

## 7. Dépannage

🚧 À rédiger avec les premiers retours de montage.

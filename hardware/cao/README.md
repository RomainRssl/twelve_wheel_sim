# Passage CAO → KiCad

Ces fichiers relient le design SolidCraft (`cad/twelve_wheel_gsi.sc`) au futur projet KiCad. Ils donnent le contour exact du PCB principal et la position de tous les composants qui doivent tomber pile sous la façade.

![Aperçu du placement](apercu_placement.png)

## Fichiers

| Fichier | Contenu |
|---|---|
| `twelve_wheel_cao.kicad_pcb` | Carte de départ à ouvrir dans KiCad. Elle contient le contour sur Edge.Cuts (avec les 2 fentes des molettes), les 6 trous de fixation M3, et le rectangle d'encombrement de chaque composant avec son repère : sur User.1 pour le dessus, sur User.2 pour le dessous. |
| `placement.csv` | Un composant par ligne (séparateur `;`) : repère, référence fabricant, code LCSC, empreinte conseillée, X / Y dans le repère de la CAO et dans celui de KiCad, rotation, face, encombrement, remarque. |
| `place_composants.py` | Script pour la console Python de KiCad (7, 8 ou 9). Il place chaque empreinte du PCB à sa position du CSV (position, rotation, face) et ajoute le contour s'il manque. |
| `contour_pcb.dxf` | Le même contour en DXF, dans le repère de la CAO (origine au centre du volant, en mm), avec les trous et les encombrements sur des calques séparés. |
| `kicad_export.py`, `pcb_parts.json` | Script qui régénère tout ça, et positions des corps extraites de SolidCraft. |

## Repères

- **CAO** : origine au centre du volant (axe du QR), X vers la droite, Y vers le haut, vue de face.
- **KiCad** : centre du volant en (150 ; 100) mm sur une feuille A4, Y vers le bas. Le CSV donne les deux.
- **Faces** : les composants qu'on actionne sont sur le dessus du PCB (côté façade). Les LEDs SK6812MINI-B sont sur le dessus, côté façade, sans découpe dans le PCB (choix fait au placement KiCad, à la place des SK6812MINI-E montées à l'envers). Dans les anneaux, chaque LED est tournée pour laisser au moins 0,9 mm entre les pastilles et dégager les broches des EC11. La prise USB-C est aussi sur le dessous, tournée vers la plaque alu.

## Composants (127 lignes)

| Repères | Composant | Nombre |
|---|---|---|
| SW1 à SW12 | Boutons tactiles SKRPACE010 (G1 à G6, puis D1 à D6) | 12 |
| SW13 à SW15 | Switchs 7 directions RKJXT1F42001 (FUEL, OPT, MULTI) | 3 |
| ENC1 à ENC5 | Encodeurs EC11 des potards (BIAS, B BOX, SCRL, TC1, TC2) | 5 |
| ENC6 à ENC9 | Encodeurs EC10E des molettes (SET, PAGE, MAP, CRTL), axe parallèle à X | 4 |
| D1 à D92 | LEDs SK6812MINI-B (dessus) : 14 rev, 6 drapeaux, 5 anneaux de 12 (tournées pour suivre le cercle), 12 sous les boutons | 92 |
| J1 | Prise USB-C verticale (référence à choisir) | 1 |
| H1 à H6 | Trous M3 des entretoises | 6 |
| MECH1 à MECH4 | Zones des paliers des molettes (pas de composant) | 4 |

Les autres composants (ESP32-S3, hub USB, MCP23017, alimentation, etc.) n'ont pas de contrainte mécanique : ils se placent librement dans KiCad, en évitant les zones occupées.

## Démarche conseillée dans KiCad

1. Créer le projet `twelve_wheel` et dessiner le schéma, en reprenant exactement les repères du CSV.
2. Ouvrir `twelve_wheel_cao.kicad_pcb` et l'enregistrer sous `twelve_wheel.kicad_pcb` : c'est la carte du projet, avec le contour déjà en place.
3. Associer les empreintes, puis « Mettre à jour le PCB depuis le schéma » (F8).
4. Lancer `place_composants.py` depuis la console de scripts : toutes les commandes se mettent à leur place.
5. Verrouiller ces composants, puis router.

## Modifications de la CAO faites pour KiCad

En sortant les positions, j'ai trouvé que les encodeurs des molettes SET / PAGE dépassaient de 1,5 mm du bord du PCB, et que les 4 paliers n'avaient pas de PCB dessous. Le PCB a reçu 4 languettes :

- **SET / PAGE** : 12,8 × 14 mm, jusqu'à X = ±94,8. Une fente de 8,8 × 10 mm laisse passer la roue, avec au moins 0,9 mm de jeu.
- **MAP / CRTL** : 11,2 × 14 mm, jusqu'à X = ±141,1.

Le contrôle d'interférences du PCB avec tout le reste est propre.

## Points à vérifier sur les vraies pièces

- Les empreintes des EC10E et des RKJXT ne sont pas dans les bibliothèques standard : il faut les dessiner depuis les fiches techniques (et vérifier les cotes sur pièce, comme noté pour la CAO).
- Choisir la prise USB-C verticale. Son ouverture doit tomber en (0 ; 55), en face du passage de câble.
- Les 6 petites cartes des capteurs Hall des palettes sont des PCB séparés : elles ne sont pas dans ce placement.

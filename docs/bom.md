# Liste du matériel

La liste complète et à jour est dans le fichier Excel **[nomenclature.xlsx](nomenclature.xlsx)** :

| Onglet | Contenu |
|---|---|
| Résumé | Coût total par catégorie, taux de change USD → EUR à ajuster, légende |
| Nomenclature | Chaque composant : référence fabricant, référence fournisseur (LCSC…), quantité par volant, quantité à commander, prix, statut, lien |
| Pièces imprimées | Liste des pièces à imprimer et leur matériau |
| Outillage | Buse acier trempé, fer à inserts, carte de dev… (non compté dans le total) |

Chaque ligne a un statut : **Validé** (référence et prix vérifiés), **À confirmer** (référence choisie, à valider avec le schéma KiCad ou la CAO), **Estimation** (pas encore de référence précise).

Prix relevés le 18/12/2026 : environ **341 € pour un volant** (les frais JLCPCB répartis sur les 5 cartes : ≈ 79 $ la carte principale assemblée, ≈ 20 $ le jeu de 6 cartes de palettes), et **708 € pour la commande complète** (5 PCB principaux et 30 cartes de palettes assemblés, donc de quoi faire 5 volants électroniquement), hors frais de port, hors outillage. La partie électronique vient du devis JLCPCB réel du 18/12/2026 : 396,54 $ hors livraison pour 5 cartes assemblées des deux côtés.

La liste détaillée des composants posés sur le PCB (BOM et CPL pour JLCPCB) est dans [`hardware/fabrication/jlcpcb/`](../hardware/fabrication/).

Les petites cartes des capteurs Hall des palettes sont un projet KiCad à part : [`hardware/carte_hall/`](../hardware/carte_hall/README.md). Devis JLCPCB du 18/12/2026 : 99,22 $ hors livraison pour 5 panneaux de 30 cartes, dont 2 panneaux assemblés (60 cartes prêtes, 30 nécessaires), soit environ 19,84 $ par volant. Le capteur DRV5055 est compté dans ce prix.

## Mécanique et quincaillerie : à quoi sert chaque pièce

Environ 134 € pour un volant (145 € à la commande, à cause des sachets et des lots).

| Pièce | Où elle va | Prix | Statut |
|---|---|---|---|
| QR Moza 70 mm (RS07) | Sous la plaque alu, 6 vis M5 : fixe le volant sur la base R25 Ultra | 59 € | Prix réel |
| Plaque alu 4 mm | Squelette du volant : reçoit le QR, les poignées, les supports de palettes et la façade | ≈ 42 $ (≈ 38 €) port compris | Prix approximatif JLCCNC |
| Vis M3 inox (assortiment) | Façade, supports de palettes, poignées, serre-câble | 12 € | Estimation |
| Inserts laiton M3 | Noyés à chaud dans les pièces imprimées démontables | 3 € (sachet de 100 : 11 $) | Prix réel |
| Vis M5 | Plaque ↔ QR Moza | 1,80 € | Peut-être fournies avec le QR |
| Aimants Ø 5 × 2 | Un par palette, face au capteur Hall | 1,80 € | Estimation |
| Aimants Ø 8 × 3 | « Clac » des palettes de vitesses et de fonction | 4 € | Estimation |
| Ressorts Ø 5 | Rappel des 2 embrayages | 1 € | Estimation |
| Tiges M3 + écrous nylstop | Axes des palettes (un par côté) | 3 € | Estimation |
| Axes Ø 3 | Axes des 4 molettes | 0,80 € | Estimation |
| Vis M2 (sachet) | Bride de l'écran | 3 € | Estimation |
| Mousse adhésive 0,5 mm | Cadres autour de l'écran | 4 € | Estimation |
| Patins silicone / feutre | Arrêt silencieux des palettes à clac | 3 € | Estimation |

### Plaque alu

Fichiers dans [`cad/plaque_alu/`](../cad/plaque_alu/) : `plaque_alu_4mm.step` (pour le devis), `plaque_alu_4mm.dxf` (contour 1:1) et `plaque_alu_4mm_taraudages.pdf` (plan des 26 taraudages M3).

- 293,5 × 161,7 × 4 mm, environ 325 g en aluminium.
- Trous : 26 × Ø 2,5 à tarauder M3 (supports de palettes, poignées, serre-câble), 19 × Ø 3,4 (vis de façade), 6 × Ø 3,2, 6 × Ø 5,5 (QR Moza), 2 × Ø 6, et les lumières de 8 mm.
- Prix approximatif relevé sur JLCCNC le 18/12/2026, aluminium 5052 brut : 10,89 $ la découpe, taraudage estimé à environ 5 $ (JLCCNC ne le chiffre qu'après commande), port DHL 25,90 $. Aucune commande passée.

# Liste du matériel

La liste complète et à jour est dans le fichier Excel **[nomenclature.xlsx](nomenclature.xlsx)** :

| Onglet | Contenu |
|---|---|
| Résumé | Coût par volant pour 1 à 5 volants, dépense totale, infos importantes (minimums, frais fixes, taxes), taux de change USD → EUR à ajuster, légende |
| Nomenclature | Chaque composant : références, quantité par volant, lot, commande minimum, prix, frais fixes, statut, coût par volant pour 1 à 5 volants, lien |
| Quantités à acheter | Nombre de pièces à commander pour 1 à 5 volants (minimums et lots compris) |
| Pièces imprimées | Liste des pièces à imprimer et leur matériau |
| Outillage | Buse acier trempé, fer à inserts, carte de dev… (non compté dans le total) |

Chaque ligne a un statut : **Validé** (référence et prix vérifiés), **À confirmer** (référence choisie, à valider avec le schéma KiCad ou la CAO), **Estimation** (pas encore de référence précise).

Le coût dépend du nombre de volants fabriqués d'un coup, à cause des minimums de commande et des frais fixes (prix au 18/12/2026, hors TVA et dédouanement, hors outillage) :

| Volants fabriqués | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Coût par volant | ≈ 582 € | ≈ 386 € | ≈ 383 € | ≈ 338 € | ≈ 321 € |
| Dépense totale | ≈ 582 € | ≈ 772 € | ≈ 1 149 € | ≈ 1 352 € | ≈ 1 606 € |

**Choix retenu (18/12/2026) : 2 cartes principales assemblées + 3 nues, 259,73 $ hors port.** Ça couvre 1 ou 2 volants ; les 3 PCB nus restent en réserve.

Ce qui pèse pour un seul volant :

- Les PCB principaux se commandent par 5 chez JLCPCB, avec ≈ 169 $ de frais fixes par commande (ingénierie, pochoir, mise en route). Deux devis réels : 2 assemblés + 3 nus pour 259,73 $ (pour 1 ou 2 volants) et 5 assemblés pour 396,54 $ (pour 3, 4 ou 5 volants). La dépense PCB est donc la même pour 1 et 2 volants, et la même pour 3, 4 et 5.
- Cartes des palettes : 68,40 $ pour 12 cartes assemblées + 18 nues (panneaux de 6), de quoi équiper 2 volants. Au-delà, à rechiffrer.
- Ports à payer une fois par commande : JLCPCB (≈ 41 $ en FedEx pour ≈ 2,9 kg), plaque alu (12,02 $ en envoi standard 10-12 jours), écran VoCore (10 $).
- Lots : inserts M3 et vis M2 par 100, filament par bobine.

L'onglet « Quantités à acheter » du fichier Excel donne, pour 1 à 5 volants, le nombre exact de chaque pièce à commander.

La liste détaillée des composants posés sur le PCB (BOM et CPL pour JLCPCB) est dans [`hardware/fabrication/jlcpcb/`](../hardware/fabrication/).

Les petites cartes des capteurs Hall des palettes sont un projet KiCad à part : [`hardware/carte_hall/`](../hardware/carte_hall/README.md). Devis JLCPCB refait le 18/12/2026 : 68,40 $ hors livraison pour 5 panneaux de 6 cartes, dont 2 panneaux assemblés (12 cartes prêtes, de quoi faire 2 volants). Le capteur DRV5055 est compté dans ce prix.

## Mécanique et quincaillerie : à quoi sert chaque pièce

Environ 145 € pour un seul volant, 114 € par volant si on en fait 5 (port de la plaque et sachets partagés).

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

**Choix du 25/12/2026 : 26 trous seulement marqués par l'atelier**, percés à Ø 2,5 et taraudés M3 à la main. Fichiers à envoyer : `plaque_alu_4mm_marquage.dxf` et `plaque_alu_4mm_marquage.pdf` (pas le STEP, qui contient les trous).

- 293,5 × 161,7 × 4 mm, environ 325 g en aluminium.
- Trous : 26 × Ø 2,5 à tarauder M3 (supports de palettes, poignées, serre-câble), 19 × Ø 3,4 (vis de façade), 6 × Ø 3,2, 6 × Ø 5,5 (QR Moza), 2 × Ø 6, et les lumières de 8 mm.
- Prix approximatif relevé sur JLCCNC le 18/12/2026, aluminium 5052 brut : 10,89 $ la découpe, taraudage estimé à environ 5 $ (JLCCNC ne le chiffre qu'après commande), port DHL 25,90 $. Aucune commande passée.

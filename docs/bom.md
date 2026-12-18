# Liste du matériel

La liste complète et à jour est dans le fichier Excel **[nomenclature.xlsx](nomenclature.xlsx)** :

| Onglet | Contenu |
|---|---|
| Résumé | Coût total par catégorie, taux de change USD → EUR à ajuster, légende |
| Nomenclature | Chaque composant : référence fabricant, référence fournisseur (LCSC…), quantité par volant, quantité à commander, prix, statut, lien |
| Pièces imprimées | Liste des pièces à imprimer et leur matériau |
| Outillage | Buse acier trempé, fer à inserts, carte de dev… (non compté dans le total) |

Chaque ligne a un statut : **Validé** (référence et prix vérifiés), **À confirmer** (référence choisie, à valider avec le schéma KiCad ou la CAO), **Estimation** (pas encore de référence précise).

Prix relevés le 18/12/2026 : environ **470 € pour un volant**, et **630 € pour la commande complète** (5 PCB assemblés chez JLCPCB, donc 4 de rechange), hors frais de port, hors outillage. La partie électronique vient du devis JLCPCB réel du 18/12/2026 : 396,54 $ hors livraison pour 5 cartes assemblées des deux côtés.

La liste détaillée des composants posés sur le PCB (BOM et CPL pour JLCPCB) est dans [`hardware/fabrication/jlcpcb/`](../hardware/fabrication/).

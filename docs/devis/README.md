# Demande de devis : cartes pour 2 volants

Préparée le 25/12/2026. **Pas encore envoyée, aucune commande passée.**

| Fichier | Contenu |
|---|---|
| `demande_devis_cartes_2_volants.zip` | Tout ce qu'il faut envoyer : la demande, les Gerber, les BOM et les CPL des 2 cartes |
| `demande_devis_cartes_2_volants.pdf` | La demande seule (page 1 en français, page 2 en anglais) |
| `gen_demande_devis.py` | Régénère le PDF et le zip si les fichiers de fabrication changent |

## Quantités et prix de référence

Prix du devis JLCPCB du 18/12/2026, **non réactualisés** :

| Poste | Besoin | À commander | Prix |
|---|---|---|---|
| PCB principal | 2 | 5 PCB, dont 2 assemblés | 259,73 $ |
| Carte capteur Hall | 12 | 5 panneaux de 6, dont 2 assemblés | 68,40 $ |
| Port FedEx (estimation) | | 1 colis d'environ 2,9 kg | ≈ 41 $ |
| **Total hors taxes** | | | **≈ 369 $** |

Il n'y a aucune carte assemblée de rechange. Restent 3 PCB principaux nus et 18 cartes Hall nues.

## Plaque alu : pistes en France

La plaque n'est pas dans cette demande. Pages non lues en entier, informations tirées de résultats de recherche : prix et faisabilité à confirmer.

| Atelier | Aluminium 4 mm | Taraudage M3 |
|---|---|---|
| [Tolery](https://www.tolery.io/expertise/decoupe-laser-tole) (usines partenaires en France) | Oui (0,6 à 15 mm) | Proposé, de M3 à M24 |
| [Golfe Laser](https://www.golfe-laser.com/decoupe-laser/aluminium/) (Morbihan) | Oui (1 à 6 mm) | À demander |
| [Laserkit](https://laserkit.fr/19-tole-aluminium) (Var) | Sur demande | À demander |

**Choix du 25/12/2026 : l'atelier grave seulement le centre des 26 trous**, qui sont ensuite percés à Ø 2,5 et taraudés M3 à la main. Le taraudage n'est donc plus à demander, mais la gravure l'est. À envoyer, quantité 2 : `plaque_alu_4mm_marquage.dxf` et `plaque_alu_4mm_marquage.pdf`, dans [`cad/plaque_alu/`](../../cad/plaque_alu/). Ne pas envoyer le STEP, qui contient les trous.

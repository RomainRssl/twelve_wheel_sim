# Hardware — KiCad

Projet KiCad 10 du PCB principal du volant : `kicad/twelve_wheel.kicad_pro`.

## Schéma (fait le 18/12/2026)

PDF complet : [kicad/schema/twelve_wheel_schema.pdf](kicad/schema/twelve_wheel_schema.pdf). ERC : 0 erreur, 0 avertissement.

| Feuille | Contenu | Rendu |
|---|---|---|
| Alimentation et USB | USB-C d'entrée 5 V / 3 A, fusible, ESD, LDO 3,3 V, hub CH334P, USB-C de l'écran VoCore | [1_alimentation_usb.png](kicad/schema/1_alimentation_usb.png) |
| ESP32-S3 et palettes | Module N8, RESET / BOOT, 2 connecteurs JST-SH 5 broches pour les palettes Hall | [2_esp32.png](kicad/schema/2_esp32.png) |
| Commandes | 2 × MCP23017, matrice 6 × 6 à diodes, 9 encodeurs, 3 switchs 7 directions | [3_commandes.png](kicad/schema/3_commandes.png) |
| LEDs | 92 SK6812MINI-B-012 (montées sur le dessus) en 2 chaînes, adaptateurs de niveau, découplage | [4_leds.png](kicad/schema/4_leds.png) |

Brochage détaillé : [docs/architecture.md](../docs/architecture.md). Les composants portent leur référence LCSC (champ `LCSC`) pour l'assemblage JLCPCB.

Symboles maison dans `kicad/twelve_wheel.kicad_sym` : CH334P et RKJXT1F42001.

## Empreintes maison (`kicad/twelve_wheel.pretty`)

Aperçu : [kicad/schema/empreintes.png](kicad/schema/empreintes.png). Cotes reprises des plans Alps (« Mounting Hole / Land Dimensions ») et du plan Bossie.

| Empreinte | Pièce | À vérifier sur la pièce reçue |
|---|---|---|
| `ALPS_RKJXT1F42001` | switch 7 directions (10 broches + ergot non métallisé) | correspondance A / B / C / D avec le sens du capuchon |
| `ALPS_EC10E1220501` | molettes SET, PAGE, MAP, CRTL (sans clic) | ordre A-B-C et côté de la roue |
| `ALPS_SKRPACE010` | 12 boutons CMS (pastilles 1-2 et 3-4 reliées) | — |
| `BOSSIE_BX-TYPE-C-MLT16P_Vertical` | USB-C d'entrée vertical (J1) | pattes de blindage prévues pour un PCB de 0,8 mm : elles ne traversent pas un 1,6 mm, à souder côté pastilles |

## Reste à faire

- ~~Mise à jour du PCB depuis le schéma, placement~~ : fait le 18/12/2026 ([rendu](kicad/schema/pcb_placement.png)). Le DRC ne montre plus de conflit de placement, à part 2 courtyards qui se touchent (trous H3/H4 et switchs SW13/SW14, 0,35 mm de jeu réel).
- ~~Routage~~ : fait le 18/12/2026 avec Freerouting 2.6 ([rendu](kicad/schema/pcb_routage.png)). Sortie de la prise USB-C J1 (VBUS, masse, CC1/CC2) tracée et figée à la main, le reste en automatique. Plan GND sur le dessous, plan +5V sur le dessus. DRC : 0 liaison manquante, 0 erreur d'isolation ; restent les 2 courtyards H3/H4–SW13/SW14 acceptés.
- ~~Dossier JLCPCB~~ : fait le 18/12/2026, dans [`fabrication/`](fabrication/README.md) (Gerber, BOM, CPL). Devis obtenu : 396,54 $ hors livraison pour 5 cartes assemblées.
- ~~Vérifications sur fiches techniques~~ : brochage du CH334P et empreinte des EC10E (ordre A-B-C, perçages) conformes.
- Commander, en activant « Confirm Parts Placement » pour valider l'orientation des LEDs avant soudure.
- ~~Dessiner les 6 petites cartes des capteurs Hall des palettes~~ : fait le 18/12/2026, voir [carte_hall/](carte_hall/README.md). Devis : 99,22 $ pour 60 cartes assemblées (2 panneaux de 30) + 90 cartes nues. Aucune commande passée.

Le contour du PCB et la position des commandes viennent de la CAO (`cad/`) : voir [cao/README.md](cao/README.md). On y trouve une carte KiCad de départ, le CSV de placement, un script de placement automatique et le DXF du contour.

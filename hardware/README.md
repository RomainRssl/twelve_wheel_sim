# Hardware — KiCad

Projet KiCad 10 du PCB principal du volant : `kicad/twelve_wheel.kicad_pro`.

## Schéma (fait le 18/12/2026)

PDF complet : [kicad/schema/twelve_wheel_schema.pdf](kicad/schema/twelve_wheel_schema.pdf). ERC : 0 erreur, 0 avertissement.

| Feuille | Contenu | Rendu |
|---|---|---|
| Alimentation et USB | USB-C d'entrée 5 V / 3 A, fusible, ESD, LDO 3,3 V, hub CH334P, USB-C de l'écran VoCore | [1_alimentation_usb.png](kicad/schema/1_alimentation_usb.png) |
| ESP32-S3 et palettes | Module N8, RESET / BOOT, 2 connecteurs JST-SH 5 broches pour les palettes Hall | [2_esp32.png](kicad/schema/2_esp32.png) |
| Commandes | 2 × MCP23017, matrice 6 × 6 à diodes, 9 encodeurs, 3 switchs 7 directions | [3_commandes.png](kicad/schema/3_commandes.png) |
| LEDs | 92 SK6812MINI-E en 2 chaînes, adaptateurs de niveau, découplage | [4_leds.png](kicad/schema/4_leds.png) |

Brochage détaillé : [docs/architecture.md](../docs/architecture.md). Les composants portent leur référence LCSC (champ `LCSC`) pour l'assemblage JLCPCB.

Symboles maison dans `kicad/twelve_wheel.kicad_sym` : CH334P et RKJXT1F42001.

## Reste à faire

- Empreintes à créer : RKJXT1F42001, EC10E1220501, SKRPACE010, USB-C vertical BX-TYPE-C-MLT16P.
- Mise à jour du PCB depuis le schéma, placement (voir `cao/`), routage, DRC.
- `production/` : Gerber, BOM et CPL pour JLCPCB.

Le contour du PCB et la position des commandes viennent de la CAO (`cad/`) : voir [cao/README.md](cao/README.md). On y trouve une carte KiCad de départ, le CSV de placement, un script de placement automatique et le DXF du contour.

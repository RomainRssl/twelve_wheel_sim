# Twelve Wheel Sim

![Visuel conceptuel du volant Twelve Wheel Sim](docs/images/visuel-concept.jpg)

*Visuel conceptuel généré par IA (Gemini) à partir du cahier des charges : ce n'est pas encore le volant réel.*

Volant de simracing type formule, fait maison : PCB KiCad assemblé par JLCPCB, coque imprimée en 3D (ASA), plaque structurelle en aluminium, firmware ESP32-S3, intégration SimHub.

Inspiré du Moza FSR V2 (mêmes commandes), avec un écran plus grand et des anneaux de LED autour des potards.

## Objectifs de la v1

- Commandes identiques au FSR V2 : 10 boutons rétroéclairés, 2 switchs 7 directions, 5 encodeurs à clic en façade, 2 molettes à clic au pouce (BB, DIFF), 6 palettes à capteur Hall
- Anneau de 12 LED RGB autour de chaque encodeur de façade, affiché en jauge (TC, ABS, ERS, MGU, MIX)
- 10 shift lights + 6 LED de drapeaux
- Écran VoCore 5″ non tactile piloté par SimHub
- Liaison PC par un seul câble USB-C spiralé (hub USB intégré au PCB)
- Montage sur base Moza R25 Ultra via l'adaptateur quick release Moza RS07

## Décisions prises

| Sujet | Choix | Date |
|---|---|---|
| Liaison PC | Câble USB-C spiralé (pas de protocole Moza natif) | 17/12/2026 |
| Structure | Plaque alu 4 mm + coque et poignées imprimées en ASA, inserts laiton | 17/12/2026 |
| Commandes | Identiques au FSR V2 | 17/12/2026 |
| Écran | VoCore 5″, non tactile | 17/12/2026 |
| LED des potards | Anneau de 12 LED autour de chaque encodeur | 17/12/2026 |
| Quick release | Moza RS07 (compatible R25 Ultra) | 17/12/2026 |
| Microcontrôleur | ESP32-S3-WROOM-1-N8 | 17/12/2026 |

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `docs/` | Architecture, liste de composants, cotes de référence |
| `hardware/` | Projet KiCad (schéma, PCB, exports Gerber/BOM/CPL) |
| `cad/` | CAO mécanique, STL à imprimer, DXF de découpe |
| `firmware/` | Code ESP32-S3 (PlatformIO) |

## Documentation

- [Architecture électronique](docs/architecture.md)
- [Liste de composants](docs/bom.md)
- [Cotes de référence du FSR V2](docs/cotes-fsr-v2.md)
- [Commande de test de la phase 2](docs/commande-phase2.md)
- [Simulation Wokwi du prototype](firmware/simulation/README.md)
- [Schéma de câblage du prototype](docs/schema-prototype.png) (source : `docs/gen_schema_prototype.py`)

## Avancement

1. Cadrage et validations — en cours
2. Architecture électronique — proposition v1 faite
3. Prototype sur breadboard
4. Firmware
5. Conception mécanique (CAO)
6. PCB KiCad + JLCPCB
7. Impression, assemblage et tests
8. Logiciel PC, SimHub et écran
9. Finitions

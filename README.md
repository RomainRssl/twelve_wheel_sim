# Twelve Wheel Sim

![Visuel conceptuel du volant Twelve Wheel Sim](docs/images/visuel-concept.jpg)

*Visuel conceptuel généré par IA (Gemini) à partir du cahier des charges : ce n'est pas encore le volant réel.*

Volant de simracing type formule, fait maison : PCB KiCad assemblé par JLCPCB, coque imprimée en 3D (PETG-CF), plaque structurelle en aluminium noyée dans l'impression, firmware ESP32-S3, intégration SimHub.

Style volant d'endurance inspiré du GSI Hyper P1 (choix du 17/12/2026, après une première étude façon Moza FSR V2), avec un écran 5″ et des anneaux de LED autour des encodeurs.

## Aperçu

![Volant Twelve Wheel Sim, vue de face](images/apercu_face.png)

| Vue 3/4 | Vue éclatée |
|---|---|
| ![Vue 3/4](images/apercu_iso.png) | ![Vue éclatée de face](images/vue_eclatee_avant.png) |

<details>
<summary>Vue éclatée de l'autre côté</summary>

![Vue éclatée, de l'autre côté](images/vue_eclatee_arriere.png)

</details>

*Rendus de la CAO SolidCraft du 18/12/2026, susceptibles d'évoluer. Le détail de chaque pièce est dans [cad/README.md](cad/README.md).*

## Objectifs de la v1

- Commandes du GSI Hyper P1 : 12 boutons rétroéclairés, 5 encodeurs à clic (BIAS, B BOX, SCRL, TC1, TC2), 3 switchs 7 directions (FUEL, OPT, MULTI), 4 molettes au pouce (MAP, CRTL, SET, PAGE), 6 palettes à capteur Hall
- Anneau de 12 LED RGB autour de chaque encodeur, affiché en jauge
- 14 LED de régime au-dessus de l'écran + 3 LED de chaque côté
- Écran VoCore 5″ non tactile piloté par SimHub
- Liaison PC par un seul câble USB-C spiralé (hub USB intégré au PCB)
- Montage sur base Moza R25 Ultra via le quick release Moza 70 mm (QR Moza, réf. constructeur RS07)

## Décisions prises

| Sujet | Choix | Date |
|---|---|---|
| Liaison PC | Câble USB-C spiralé (pas de protocole Moza natif) | 17/12/2026 |
| Structure | Plaque alu 4 mm noyée dans un dos imprimé + coque et poignées imprimées, inserts laiton | 17/12/2026 |
| Matériau | PETG-CF (buse acier trempé), PETG transparent pour capuchons, diffuseurs et pastilles | 18/12/2026 |
| Style | Volant d'endurance façon GSI Hyper P1 (au lieu du FSR V2) | 17/12/2026 |
| Commandes | Celles du GSI ; switchs 7 directions à la place des molettes FUEL et OPT | 17/12/2026 |
| Écran | VoCore 5″, non tactile | 17/12/2026 |
| LED des potards | Anneau de 12 LED autour de chaque encodeur | 17/12/2026 |
| Quick release | QR Moza 70 mm, réf. RS07 (compatible toutes bases Moza) | 17/12/2026 |
| Microcontrôleur | ESP32-S3-WROOM-1U-N8 (sans antenne intégrée, le Wi-Fi ne sert pas) | 18/12/2026 |

## Construire le volant

- **[Liste du matériel (Excel)](docs/nomenclature.xlsx)** — références, quantités, prix, liens ([explications](docs/bom.md))
- **[Notice d'assemblage](docs/notice-assemblage.md)** — de la commande à la mise en route dans SimHub (en cours de rédaction)
- Pièces à imprimer : dossier [`cad/`](cad/) (STL à venir)
- PCB : dossier [`hardware/`](hardware/) (Gerber, BOM et CPL JLCPCB à venir)
- Firmware : dossier [`firmware/`](firmware/)

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `docs/` | Architecture, liste de composants, cotes de référence |
| `hardware/` | Projet KiCad (schéma, PCB, exports Gerber/BOM/CPL) |
| `cad/` | CAO mécanique, STL à imprimer, DXF de découpe |
| `firmware/` | Code ESP32-S3 (PlatformIO) |

## Documentation

- [Architecture électronique](docs/architecture.md)
- [Liste du matériel](docs/bom.md) et [fichier Excel](docs/nomenclature.xlsx)
- [Notice d'assemblage](docs/notice-assemblage.md)
- [CAO : positions, dimensions, reste à faire](cad/README.md)
- [Cotes de référence du FSR V2](docs/cotes-fsr-v2.md) (première étude, archivée)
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

## Licence

- **Matériel et documentation** (CAO, impression 3D, PCB, notice) : [CC BY-NC-SA 4.0](LICENSE). Vous pouvez fabriquer, modifier et partager le volant en citant l'auteur et en partageant vos modifications sous la même licence ; **pas d'usage commercial** sans accord.
- **Firmware** : [GNU GPL v3](firmware/LICENSE).
- Projet inspiré du GSI Hyper P1, sans lien avec GSI ni avec les autres marques citées.

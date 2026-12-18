# Architecture électronique — v1

> **Mise à jour du 17/12/2026 (style GSI) :** 12 boutons, 5 encodeurs, 3 switchs 7 directions, 4 molettes au pouce. La matrice passe à 6 × 6 (36 contacts : 12 boutons, 3 × 5 contacts des switchs, 5 clics d'encodeurs, 4 clics de molettes) sur un premier MCP23017. Un **second MCP23017** (adresse 0x21, interruption partagée) lit les rotations des 3 switchs 7 directions et des 2 molettes des oreilles (MAP, CRTL). Les 5 encodeurs et les molettes SET / PAGE restent en direct sur l'ESP32 (14 GPIO, inchangé). LED : 14 + 3 + 3 de régime/drapeaux, 12 boutons, 5 anneaux × 12 = 92 LED. Le détail ci-dessous date de l'étude FSR et sera mis à jour avec le schéma KiCad.

Un ESP32-S3 gère toutes les commandes et les LED. Un hub USB sur le PCB fait passer la manette et l'écran VoCore par le même câble spiralé.

## Schéma-bloc

```
PC + SimHub
   │  USB-C spiralé
   ▼
Hub USB 2.0 (sur le PCB) ──USB──► Écran VoCore 5″ (non tactile)
   │ USB
   ▼
ESP32-S3-WROOM-1-N8  (manette USB HID + LED pilotées par SimHub)
   ├── I2C ────► MCP23017 : matrice 5×6 (27 contacts) + molettes des 2 switchs 7 directions
   ├── 14 GPIO ► 7 encodeurs à clic : MGU, ERS, MIX, TC, ABS, BB, DIFF
   ├── 6 ADC ──► 6 palettes à capteur Hall
   ├── GPIO 8 ─► LED chaîne A : 10 shift, 6 drapeaux, 10 boutons (26 LED)
   └── GPIO 9 ─► LED chaîne B : 5 anneaux × 12 LED (60 LED)
```

## Choix techniques

- **Hub USB intégré** : l'écran VoCore est lui-même un périphérique USB ; le hub évite un deuxième câble.
- **Alimentation** : brancher le câble sur un hub USB alimenté côté rig. Le firmware plafonne la consommation des LED à environ 1 A.
- **LED** : 86 LED SK6812 MINI-E en 2 chaînes, via un adaptateur de niveau 3,3 V → 5 V (SN74AHCT1G125). Diffuseurs imprimés translucides avec cloisons entre les segments des anneaux.
- **Encodeurs** : les 7 encodeurs sont en direct sur l'ESP32 pour la réactivité. La matrice et les molettes des switchs 7 directions passent par le MCP23017 (interruption sur GPIO21).
- **Palettes** : 6 capteurs Hall linéaires lus en analogique (embrayages en axe, autres palettes par seuil).
- **Switchs 7 directions** : ALPS RKJXT1F42001 (4 directions + appui central + molette), comme sur le FSR V2.

## Affectation des broches (ESP32-S3-WROOM-1-N8) — schéma KiCad du 18/12/2026

Schéma complet : `hardware/kicad/` (PDF et rendus dans `hardware/kicad/schema/`).

| Fonction | Broches | Remarque |
|---|---|---|
| USB vers le hub CH334P (port 1) | GPIO19, GPIO20 | USB natif |
| Palettes gauche (J3) | GPIO1, 2, 4 | ADC1, 100 nF par entrée |
| Palettes droite (J4) | GPIO5, 6, 7 | ADC1, 100 nF par entrée |
| LED chaîne A : 14 régime, 6 drapeaux, 12 boutons (D1-D20 puis D81-D92) | GPIO8 | SN74AHCT1G125 + 33 Ω |
| LED chaîne B : 5 anneaux × 12 LED (D21-D80) | GPIO9 | SN74AHCT1G125 + 33 Ω |
| I2C vers les 2 MCP23017 | GPIO47 (SDA), GPIO48 (SCL) | pull-ups 4,7 kΩ |
| Interruption MCP23017 (INTA des deux puces) | GPIO21 | drain ouvert, pull-up 10 kΩ |
| ENC1 (BIAS) | GPIO10, 11 | |
| ENC2 (BBOX) | GPIO12, 13 | |
| ENC3 (SCRL) | GPIO14, 15 | |
| ENC4 (TC1) | GPIO16, 17 | |
| ENC5 (TC2) | GPIO18, 38 | |
| Molette SET (ENC6) | GPIO39, 40 | |
| Molette PAGE (ENC7) | GPIO41, 42 | |
| En réserve | GPIO35, 36, 37 | |
| Non utilisées | GPIO0 (BOOT), 3, 45, 46 (démarrage), 43, 44 (série) | |

### MCP23017 n° 1 (U6, adresse 0x20) : matrice 6 × 6

Lignes ROW0-5 = GPA0-5 (sorties), colonnes COL0-5 = GPB0-5 (entrées, pull-ups internes), une diode 1N4148W par contact.

| Ligne | COL0 | COL1 | COL2 | COL3 | COL4 | COL5 |
|---|---|---|---|---|---|---|
| ROW0 | SW1 | SW2 | SW3 | SW4 | SW5 | SW6 |
| ROW1 | SW7 | SW8 | SW9 | SW10 | SW11 | SW12 |
| ROW2 | FUEL (SW13) A | B | C | D | appui | clic ENC1 |
| ROW3 | OPT (SW14) A | B | C | D | appui | clic ENC2 |
| ROW4 | MULTI (SW15) A | B | C | D | appui | clic ENC3 |
| ROW5 | clic ENC4 | clic ENC5 | clic SET (SW18) | clic PAGE (SW19) | clic MAP (SW20) | clic CRTL (SW21) |

Les molettes SET, PAGE, MAP et CRTL (Alps EC10E1220501) n'ont pas de poussoir intégré : le clic se fait comme sur une molette de souris. L'axe de la roue traverse l'encodeur (axe creux) d'un côté et repose de l'autre dans un berceau à ressort qui appuie sur un bouton SKRPACE010 (SW18-21) quand on enfonce la roue.

### MCP23017 n° 2 (U7, adresse 0x21) : molettes

GPA0-1 molette de FUEL, GPA2-3 molette d'OPT, GPA4-5 molette de MULTI, GPB0-1 MAP (ENC8), GPB2-3 CRTL (ENC9). GPA7 et GPB7 ne sont pas utilisés (sorties seules sur les MCP23017 récents).

### Alimentation

Entrée USB-C 5 V / 3 A (J1, vertical), fusible réarmable 3 A, ESD USBLC6. LDO AMS1117-3.3 pour l'ESP32, les MCP et les capteurs Hall. Hub CH334P alimenté en 5 V (quartz 12 MHz), port 2 vers la prise USB-C de l'écran VoCore (J2, Rp 56 kΩ). LEDs : 92 × SK6812MINI-E, 100 nF par LED, 2 × 47 µF, courant plafonné à 2 A par le firmware.

## Écran

VoCore Screen 5″ : module 119,3 × 68,7 × 3,6 mm, zone visible 109,6 × 61,6 mm. Reconnu nativement par SimHub (Generic VoCore Screen).

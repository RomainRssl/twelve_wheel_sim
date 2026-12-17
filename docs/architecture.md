# Architecture électronique — v1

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
- **LED** : 86 LED SK6812 MINI-E en 2 chaînes, via un adaptateur de niveau 3,3 V → 5 V (74AHCT1T125). Diffuseurs imprimés translucides avec cloisons entre les segments des anneaux.
- **Encodeurs** : les 7 encodeurs sont en direct sur l'ESP32 pour la réactivité. La matrice et les molettes des switchs 7 directions passent par le MCP23017 (interruption sur GPIO21).
- **Palettes** : 6 capteurs Hall linéaires lus en analogique (embrayages en axe, autres palettes par seuil).
- **Switchs 7 directions** : ALPS RKJXT1F42001 (4 directions + appui central + molette), comme sur le FSR V2.

## Affectation des broches (ESP32-S3-WROOM-1-N8)

| Fonction | Broches | Remarque |
|---|---|---|
| USB vers le hub | GPIO19, GPIO20 | USB natif |
| 6 palettes à capteur Hall | GPIO1, 2, 4, 5, 6, 7 | ADC1 |
| LED chaîne A : 10 shift, 6 drapeaux, 10 boutons | GPIO8 | via 74AHCT1T125 |
| LED chaîne B : 5 anneaux × 12 LED | GPIO9 | via 74AHCT1T125 |
| I2C vers MCP23017 | GPIO47 (SDA), GPIO48 (SCL) | 400 kHz |
| Interruption MCP23017 | GPIO21 | |
| Encodeur MGU | GPIO10, 11 | |
| Encodeur ERS | GPIO12, 13 | |
| Encodeur MIX | GPIO14, 15 | |
| Encodeur TC | GPIO16, 17 | |
| Encodeur ABS | GPIO18, 38 | |
| Molette BB | GPIO39, 40 | |
| Molette DIFF | GPIO41, 42 | |
| En réserve | GPIO35, 36, 37 | |
| Évitées | GPIO0, 3, 45, 46 (démarrage), 43, 44 (debug série) | |

### MCP23017

- Matrice 5 × 6 sur 11 broches. 27 contacts utilisés : 10 boutons, 2 × 5 contacts des switchs 7 directions (4 directions + appui), 7 clics d'encodeurs. 3 emplacements libres.
- 4 broches pour les molettes des 2 switchs 7 directions.
- 1 broche libre.

## Écran

VoCore Screen 5″ : module 119,3 × 68,7 × 3,6 mm, zone visible 109,6 × 61,6 mm. Reconnu nativement par SimHub (Generic VoCore Screen).

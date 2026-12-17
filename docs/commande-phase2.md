# Commande de test — phase 2

> **Décision du 17/12/2026 : pas de prototype sur breadboard.** La logique du firmware a été validée en simulation Wokwi ([firmware/simulation](../firmware/simulation/README.md)). Seule la carte **ESP32-S3-DevKitC-1-N8** est commandée, pour valider sur un vrai PC les deux points que la simulation ne couvre pas : la manette USB reconnue par Windows et la liaison avec SimHub. Le premier PCB sert de prototype (rév. A).
>
> La liste ci-dessous est conservée pour mémoire, si un test sur breadboard redevient nécessaire.

Objectif : valider chaque bloc électronique sur breadboard avant de dessiner le PCB. Câblage : voir le [schéma du prototype](schema-prototype.png).

## Chez Mouser

| # | Composant | Référence fabricant | Qté | Rôle dans les tests | Réutilisé sur le volant final ? |
|---|---|---|---|---|---|
| 1 | Carte de dev ESP32-S3 | ESP32-S3-DevKitC-1-N8 | 1 | Cerveau du prototype | Non — reste comme banc de test firmware |
| 2 | Anneau 12 LED RGB | Adafruit 1643 (NeoPixel Ring 12) | 1 | Simuler un anneau de potard | Non |
| 3 | Encodeur à clic | Bourns PEC11R-4220F-S0024 | 3 | Lecture, anti-rebond, clic | Oui — soudés à la main sur le PCB final |
| 4 | Switch 7 directions | ALPS RKJXT1F42001 | 1 | 4 directions, appui, molette | Oui, si dessoudé proprement |
| 5 | Capteur Hall linéaire 3,3 V | TI DRV5055A1QLPG (TO-92) | 3 | Palettes et embrayage analogique | Possible, sur les cartes de palettes |
| 6 | Expandeur d'E/S | Microchip MCP23017-E/SP (DIP-28) | 1 | Matrice en I2C | Non — version CMS sur le PCB |
| 7 | Adaptateur de niveau | TI SN74AHCT125N (DIP-14) | 1 | Signal 3,3 V → 5 V vers les LED | Non — version CMS sur le PCB |
| 8 | Diode | 1N4148 | 20 | Matrice de contacts | Non |
| 9 | Résistance 330 Ω | traversante 1/4 W | 10 | Ligne de données LED | Non |
| 10 | Résistance 4,7 kΩ | traversante 1/4 W | 10 | Pull-ups I2C | Non |
| 11 | Condensateur 100 nF | céramique traversant | 10 | Découplage MCP23017, capteurs Hall | Non |
| 12 | Condensateur 1000 µF 10 V | électrolytique | 2 | Protection des LED au branchement | Non |
| 13 | Bouton poussoir 12 mm | traversant, au choix | 10 | Simuler les 10 boutons | Non |
| 14 | Breadboard + fils Dupont | au choix | 1 kit | Câblage | Non |

### Import rapide dans le BOM Tool de Mouser

```
ESP32-S3-DevKitC-1-N8,1
1643,1
PEC11R-4220F-S0024,3
RKJXT1F42001,1
DRV5055A1QLPG,3
MCP23017-E/SP,1
SN74AHCT125N,1
1N4148,20
```

Résistances, condensateurs, boutons et breadboard : choisir dans les filtres Mouser, ou prendre un assortiment.

## Hors Mouser

| Composant | Où | Qté |
|---|---|---|
| Aimants néodyme ≈ 5 × 2 mm | Amazon | 10 |
| Switch Kailh Choc v1 | boutiques de claviers, AliExpress | 3 |

## Points d'attention

- **Capteurs Hall** : DRV5055 et non A1324. L'A1324 demande 5 V et sa sortie dépasserait les 3,3 V tolérés par l'ESP32.
- **RKJXT1F42001** : référence Mouser 688-RKJXT1F42001, délai de fabrication parfois long ; vérifier le stock immédiat, sinon LCSC (C160841). Pattes hors pas breadboard : souder des fils.
- **Adafruit 1643** : LED WS2812, plus grandes que les SK6812 MINI-E du volant final ; même pilotage, donc équivalent pour le firmware. Le test de diffusion à travers une pièce imprimée se fera sur le premier PCB.
- **Alimentation** : tout est alimenté par l'USB du PC ; garder les LED à faible luminosité pendant les tests.
- **Alternative à la carte de dev** : ESP32-S3-DevKitC-1 N8 chez Go Tronic (23,90 € TTC), ou N8R8 chez Mouser (sa PSRAM occupe GPIO35–37, nos broches en réserve).
- Prix et stocks à vérifier au moment de la commande.

# Commande de test — phase 2 (prototype sur breadboard)

Objectif : valider chaque bloc électronique sur breadboard avant de dessiner le PCB. Quantités avec un peu de rab sur les pièces fragiles ou les plus utilisées.

| Composant | Référence fabricant | Qté | Rôle dans les tests |
|---|---|---|---|
| Carte de dev ESP32-S3 | ESP32-S3-DevKitC-1-N8 | 1 | Cerveau du prototype |
| Anneau 12 LED RGB | Adafruit 1643 (NeoPixel Ring 12) | 1 | Tester la jauge et le firmware SimHub |
| Encodeur à clic | Bourns PEC11R-4220F-S0024 | 3 | Tester la lecture et l'anti-rebond |
| Switch 7 directions | ALPS RKJXT1F42001 | 1 | Tester les 4 directions, l'appui et la molette |
| Capteur Hall linéaire | Allegro A1324LUA-T | 3 | Tester palettes et embrayage analogique |
| Expandeur d'E/S | Microchip MCP23017-E/SP (DIP-28) | 1 | Tester la matrice en I2C |
| Adaptateur de niveau 3,3 V → 5 V | TI SN74AHCT125N (DIP-14) | 2 | Signal propre vers les LED |
| Diodes de matrice | 1N4148 | 20 | Matrice de boutons |
| Boutons poussoirs 12 mm | au choix, pattes traversantes | 10 | Simuler les boutons |
| Résistances 330 Ω et 10 kΩ | au choix | 10 de chaque | Ligne de données LED, pull-ups |
| Condensateur 1000 µF 10 V | au choix | 2 | Protéger les LED au branchement |
| Breadboard + fils Dupont | au choix | 1 kit | Câblage |

## Import rapide dans le BOM Tool de Mouser

```
ESP32-S3-DevKitC-1-N8,1
1643,1
PEC11R-4220F-S0024,3
RKJXT1F42001,1
A1324LUA-T,3
MCP23017-E/SP,1
SN74AHCT125N,2
1N4148,20
```

## Points d'attention

- **RKJXT1F42001** : référence Mouser 688-RKJXT1F42001, délai de fabrication parfois long ; vérifier le stock immédiat, sinon LCSC (C160841). Pattes hors pas breadboard : souder des fils.
- **Adafruit 1643** : anneau plus grand que les futurs anneaux et LED WS2812 au lieu de SK6812 ; équivalent pour le firmware. Le test de diffusion à travers une pièce imprimée se fera sur le premier PCB.
- **Alternative à la carte de dev** : ESP32-S3-DevKitC-1 N8 chez Go Tronic (23,90 € TTC), ou N8R8 chez Mouser (la PSRAM occupe GPIO35–37, nos broches en réserve).
- Prix et stocks à vérifier au moment de la commande.

## Hors Mouser

- Aimants néodyme ≈ 5 × 2 mm pour les capteurs Hall (Amazon)
- 2–3 switchs Kailh Choc v1 pour valider le toucher des boutons (boutiques de claviers, AliExpress)

# Firmware — ESP32-S3

Firmware du volant (phase 3 du projet), projet PlatformIO.

Fonctions prévues :
- Manette USB HID : boutons, encodeurs, axes d'embrayage
- Lecture de la matrice et des molettes via MCP23017
- Pilotage des LED compatible SimHub (shift lights, drapeaux, anneaux en jauge)
- Plafond de courant des LED, mode nuit
- Mise à jour par USB

Affectation des broches : voir [docs/architecture.md](../docs/architecture.md).

## Simulation

Avant d'avoir les composants, la logique du firmware se teste dans le navigateur avec Wokwi : voir [simulation/](simulation/README.md).

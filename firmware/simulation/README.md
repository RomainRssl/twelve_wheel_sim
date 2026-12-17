# Simulation Wokwi — phase 2

Simulation dans le navigateur du prototype de la phase 2, pour tester la logique du firmware avant d'avoir les composants.

## Ce qui est simulé

| Composant simulé | Représente sur le volant | Broches ESP32-S3 |
|---|---|---|
| 3 encodeurs KY-040 | Encodeurs MGU, ERS, MIX | A/B : 10/11, 12/13, 14/15 · clic : 16, 17, 18 |
| 3 anneaux de 12 LED en série | Anneaux autour des potards (chaîne B) | 9 |
| Curseur 1 (haut) | Palette d'embrayage gauche (axe 0–100 %) | 1 |
| Curseur 2 (milieu) | Palette d'embrayage droite (axe 0–100 %) | 2 |
| Curseur 3 (bas) | Palette de vitesse + (tout-ou-rien) | 4 |
| 5 boutons | DRS, BOX, PIT, R, N | 38 à 42 |

## Comportement attendu

- **Tourner un encodeur** : le réglage passe de 1 à 12 et l'anneau correspondant s'allume en jauge (vert → orange → rouge).
- **Cliquer sur un encodeur** : le réglage revient à sa valeur par défaut, l'anneau flashe en blanc.
- **Appuyer sur un bouton** : « Bouton DRS appuyé / relâché » dans la console, sans rebond.
- **Bouger un curseur** : pourcentage de l'embrayage dans la console ; la palette de vitesse s'active au-delà de 60 % et se relâche sous 40 %.

## Envoyer des données « jeu » (comme SimHub)

Dans la zone de saisie en bas de la console série, taper une commande puis **Entrée** :

| Commande | Effet |
|---|---|
| `MGU=7`, `ERS=5`, `MIX=2` | Valeur envoyée par le jeu (1 à 12) : l'anneau correspondant la suit |
| `RPM=80` | Régime moteur en % du maximum |
| `RPM=96` | À partir de 95 % : les 3 anneaux clignotent en rouge (passage de rapport) |
| `RPM=50` | Repasse sous 95 % : les jauges reviennent |
| `BRIGHT=80` | Luminosité des LED (0 à 255) |
| `STATUS` | Affiche l'état complet (réglages, régime, palettes) |
| `HELP` | Affiche l'aide |

Les commandes ne tiennent pas compte des majuscules ni des espaces. Le firmware répond `OK ...` ou `ERR ...`.

Ce format `NOM=VALEUR` est celui que le plugin « Custom serial devices » de SimHub pourra envoyer sur le vrai volant (par exemple `RPM=` suivi d'une formule sur le régime du jeu).

## Lancer la simulation sur wokwi.com

1. Ouvrir [wokwi.com/projects/new/esp32-s3](https://wokwi.com/projects/new/esp32-s3) (compte gratuit conseillé pour sauvegarder).
2. Onglet `sketch.ino` : tout remplacer par le contenu de [sketch.ino](sketch.ino).
3. Onglet `diagram.json` : tout remplacer par le contenu de [diagram.json](diagram.json). Les composants et les fils apparaissent.
4. Ajouter la bibliothèque : bouton **Library Manager** (icône livre) → **+** → `Adafruit NeoPixel`.
5. Cliquer sur le bouton vert **▶** pour démarrer. La console série s'ouvre en bas.
6. Si tous les composants ne sont pas visibles : cliquer dans la zone de simulation puis appuyer sur **F** (ou menu ⋮ → **Fit**) pour tout afficher.

Les 3 anneaux s'allument dès le démarrage, en jauge (MGU = 4, ERS = 3, MIX = 8). En simulation, la luminosité est au maximum pour qu'ils soient bien visibles ; sur le volant, elle sera plafonnée.

Pour interagir : cliquer sur les flèches qui apparaissent au survol d’un encodeur pour le tourner, sur son axe pour le clic ; glisser les curseurs ; cliquer sur les boutons.

Si un fil apparaît non connecté après le collage du `diagram.json`, il suffit de le retracer à la main dans l'éditeur.

## Limites de la simulation

- **Pas de MCP23017** : pas de composant officiel dans Wokwi ; les clics et boutons sont câblés en direct. La matrice sera testée sur breadboard.
- **Pas de liaison USB vers le PC** : ni manette Windows ni SimHub. Les états s'affichent dans la console.
- **Rien de physique** : toucher, diffusion de la lumière, bruit des vrais capteurs Hall.

## Fichiers

| Fichier | Rôle |
|---|---|
| `sketch.ino` | Firmware de test |
| `diagram.json` | Câblage Wokwi |
| `libraries.txt` | Bibliothèques (Adafruit NeoPixel) |

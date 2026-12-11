# Validation des cinq niveaux

## Modifications

- Les trois premières cartes viennent du collègue. On a retiré uniquement les rangées et colonnes extérieures entièrement murées, en gardant un mur autour de toutes les cases jouables. Les positions relatives et les parcours restent identiques.
- Deux nouvelles cartes ajoutent des obstacles et des caisses. Le fichier 05.txt d'exemple n'a pas été retrouvé dans les fichiers disponibles : les nouvelles cartes sont des créations distinctes, pas des adaptations de ce fichier.
- Les fichiers game.py et logic.py restent identiques à la version fusionnée : le nombre de niveaux dépend déjà des fichiers TXT présents dans levels/.
- Le README, le parcours de démonstration et les tests ont été adaptés. Aucun dossier de soutenance ni environnement virtuel n'est inclus.

## Contrôles

Les cinq cartes ont été résolues par exploration en largeur des états (position du joueur et ensemble des caisses), avec élimination des cases où une caisse ne peut atteindre aucune cible même sans les autres caisses. Chaque solution a ensuite été rejouée avec le vrai moteur logique du jeu et par l'interface simulée.

| Niveau | Dimensions (colonnes × lignes) | Caisses | Coups minimum |
| --- | --- | ---: | ---: |
| 1 | 7 × 5 | 1 | 1 |
| 2 | 7 × 6 | 2 | 2 |
| 3 | 8 × 7 | 3 | 20 |
| 4 | 9 × 7 | 3 | 28 |
| 5 | 9 × 8 | 4 | 40 |

Les cinq grilles tiennent dans la fenêtre existante de 240 × 208 pixels, avec des cases de 16 pixels et un HUD de 32 pixels. Les tests existants couvrent les collisions, les bords, les cibles, le compteur, le reset, la lecture et la progression. Le test d'interface utilise un module Pyxel simulé. Le moteur graphique réel et le clavier sur macOS restent à vérifier.

La version fusionnée et les nouvelles cartes ont été réalisées avec assistance IA. Le sujet interdit l'IA : demander l'accord du formateur avant tout usage comme rendu évalué. Les fichiers sources restent inchangés. Aucune intervention sur le Mac ni publication.

Résultat : 11/11 tests automatisés réussis sous Python 3.13.5.

# Pyxel-push
bknechems
Pyxel-push
Navigation du dépôt
Code
Problèmes
Demandes d'extraction
Agents
Actions
Projets
Wiki
Sécurité et qualité
Perspectives
Paramètres
Fichiers
Aller au fichier
t
T
Pyxel Push - 5 niveaux/Pyxel Push/Jeu
__pycache__
levels
tests
Mode d’emploi.md
README.md
Validation.md
game.py
logic.py
requirements.txt
README.md
Pyxel-push/ Pyxel Push - 5 niveaux/ Pyxel Push/ Jeu
/
README.md
dans
principal

Modifier

Aperçu
Mode d'indentation

Espaces
Taille du retrait

2
Mode de retour à la ligne

Enveloppe souple
Modification du contenu du fichier README.md
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
# Pyxel Push

Chems Edine Berkane, Uchenna Samuel Ogu Libomo et Djibril Coulibaly.

Un petit jeu de réflexion inspiré du Sokoban. Le but est de ranger les caisses sur les cibles en les poussant une par une. Cinq niveaux sont proposés, avec une difficulté croissante.

## Lancer le jeu

Consulter `Mode d’emploi.md` pour les étapes dans VS Code. Depuis le dossier `Jeu`, si l'environnement virtuel est déjà dans le dossier parent `Pyxel Push` :

```bash
../.venv/bin/python game.py
```

Si l'environnement virtuel se trouve dans `Jeu`, utiliser `.venv/bin/python game.py` à la place.

## Commandes

- Entrée ou Espace : démarrer ou passer au niveau suivant après une victoire.
- Flèches : se déplacer ou pousser une caisse.
- R : recommencer le niveau, ou relancer une partie depuis l'écran final.
- Échap : quitter.

## Organisation

`game.py` contient l'interface Pyxel : `init()` prépare le jeu, `update()` lit les touches, `draw()` dessine et `main()` lance la boucle.

`logic.py` contient la lecture des fichiers, les déplacements, les collisions, la victoire et la progression. Ce fichier peut être testé sans installer Pyxel.

`levels/` contient cinq niveaux : les trois cartes du collègue, dans leur ordre d'origine, avec les bordures de murs inutiles retirées, puis deux cartes supplémentaires. Le sol est représenté par un espace, comme dans le sujet. Les trois premières cartes gardent exactement leurs cases jouables.

## Représentation du jeu

La grille est une liste de listes de caractères. On accède à une case avec `grille[y][x]` (ligne puis colonne). Une liste de couples `(x, y)` garde les positions fixes des cibles ; un couple garde la position du joueur. Un dictionnaire `etat` rassemble la grille, ces données, le compteur, le numéro du niveau, l'écran courant et le délai de victoire. L'interface lit directement cette grille, sans reconstruire un second tableau de positions.

| Symbole | Signification |
| --- | --- |
| `#` | Mur |
| espace | Sol |
| `.` | Cible |
| `$` | Caisse |
| `*` | Caisse sur une cible |
| `@` | Joueur |
| `+` | Joueur sur une cible |

Le fichier est lu en UTF-8. `splitlines()` conserve les espaces des rangées. Quand une caisse ou le joueur quitte une cible, les symboles sont mis à jour en tenant compte de la liste des cibles. Le nombre de coups augmente seulement si le joueur change de position.

## Tests et provenance

Voir `Validation.md` pour les tests réalisés et les limites, notamment le lancement graphique réel encore à vérifier. Le classement permanent n'est pas implémenté.

Cette version fusionne le code transmis par le collègue et une version de référence antérieure générée avec assistance IA. La fusion, les commentaires et les deux nouvelles cartes ont aussi été assistés par IA. Les contributions personnelles restent à confirmer par le groupe. Le cahier des charges interdit l'IA : demander l'accord du formateur avant tout usage comme rendu évalué, et ne pas présenter cette version comme une réalisation autonome.

Utilisez cette touche Control + Shift + mpour activer ou désactiver le focus. Vous pouvez également l'utiliser pour passer à l'élément interactif suivant sur la page.tabesctab
Aucun fichier choisi
Joignez des fichiers par glisser-déposer, sélection ou collage.

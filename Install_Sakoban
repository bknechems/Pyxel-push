# Faire fonctionner Pyxel Push dans VS Code

## 1. Décompresser et ouvrir le jeu

Décompresser l'archive dans un emplacement scolaire, sans remplacer le dossier existant. Ouvrir le dossier `Jeu` dans VS Code (Fichier > Ouvrir un dossier). Ouvrir Terminal > Nouveau terminal. Vérifier :

```bash
pwd -P
ls -a
```

Le chemin doit se terminer par `Jeu` et la liste doit contenir `game.py`, `logic.py`, `requirements.txt` et `levels`. Ne poursuivre que si le dossier est correct. Si nécessaire, glisser le dossier Jeu du Finder dans le terminal après avoir saisi `cd `.

## 2. Choisir l'environnement Python

Le Mac dispose déjà de Python 3.12. Aucun changement de Python global, de Homebrew ou de FLOKYN n'est nécessaire.

**Cas A :** le dossier parent de ce jeu possède déjà un `.venv` scolaire, par exemple dans Downloads/Pyxel Push. Depuis Jeu, vérifier :

```bash
../.venv/bin/python -c "import sys; print(sys.executable); print(sys.prefix)"
cat ../.venv/pyvenv.cfg
```

Le chemin doit correspondre au dossier Pyxel Push voulu, avec `include-system-site-packages = false`. Si le nouveau ZIP est extrait à côté d'un autre projet, ne pas réutiliser aveuglément son environnement.

**Cas B :** si aucun environnement propre à ce projet n'existe dans Jeu ou son parent, créer le `.venv` dans Jeu après avoir vérifié `pwd -P` :

```bash
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3 -m venv .venv
.venv/bin/python -c "import sys; print(sys.executable); print(sys.prefix)"
cat .venv/pyvenv.cfg
```

Dans les commandes suivantes, utiliser `.venv/bin/python` au lieu de `../.venv/bin/python` pour le cas B. Si un environnement existe mais ne fonctionne pas, diagnostiquer avant de le recréer.

## 3. Installer Pyxel si nécessaire

Depuis Jeu, vérifier d'abord :

```bash
../.venv/bin/python -c "import pyxel; print('Pyxel OK')"
../.venv/bin/python -m pip show pyxel
```

Si Pyxel manque ou ne correspond pas à `requirements.txt`, installer uniquement dans l'environnement scolaire vérifié :

```bash
../.venv/bin/python -m pip --isolated install --no-cache-dir --only-binary=:all: -r requirements.txt
../.venv/bin/python -c "import pyxel; print('Pyxel OK')"
../.venv/bin/python -m pip check
```

Si une commande échoue, lire l'erreur avant de poursuivre. Pas de `sudo`, pas de mise à jour globale de pip.

## 4. Lancer

```bash
../.venv/bin/python game.py
```

Entrée ou Espace pour jouer ; flèches pour bouger ; R pour recommencer ; Échap pour quitter. Ne pas lancer deux fenêtres à la fois pour la démonstration.

## 5. Vérifier les règles

Après avoir quitté le jeu :

```bash
../.venv/bin/python -m unittest discover -s tests -v
```

Résultat attendu : 11 tests, OK. Le test graphique simule Pyxel, il ne dispense pas de jouer sur le Mac.

## 6. Parcours de contrôle

- Niveau 1 : droite (1 coup). R sur l'écran de victoire remet le compteur à zéro. Refaire droite, puis Entrée ou attendre deux secondes.
- Niveau 2 : pour montrer deux caisses bloquées, faire bas, gauche, puis haut. Le dernier appui ne doit rien déplacer ni ajouter de coup. R, puis gauche, haut pour gagner en 2 coups. Entrée pour continuer.
- Niveaux 3 à 5 : les parcours ci-dessous permettent de finir les cartes sans hésiter. U = haut, D = bas, L = gauche, R = droite (flèche, pas la touche R). Faire Entrée après chaque victoire.

| Niveau | Parcours (flèches) | Coups |
| --- | --- | ---: |
| 1 | `R` | 1 |
| 2 | `LU` | 2 |
| 3 | `RUURUULLDLRRURDDLDLL` | 20 |
| 4 | `URRDLUULLLDDDUULULDDDRDRRRUU` | 28 |
| 5 | `LUUUUURRRRDULLDRRDURURDDLLDUULLLULDRDDRR` | 40 |

- R sur l'écran final relance le premier niveau. Échap ferme la fenêtre.

Les trois premiers parcours sont inchangés malgré le retrait des murs superflus. Le HUD s'adapte automatiquement aux cinq niveaux.

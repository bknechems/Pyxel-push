import unittest
from copy import deepcopy
from logic import (NIVEAUX, FPS, lire_niveau, charger, deplacer, gagne,
                   nouvelle_partie, recommencer, avancer)

DIRECTIONS = {"u": "haut", "d": "bas", "l": "gauche", "r": "droite"}
PARCOURS = ['r', 'lu', 'ruuruulldlrrurddldll', 'urrdluulllddduululdddrdrrruu', 'luuuuurrrrdulldrrdururddllduullluldrddrr']


class Regles(unittest.TestCase):
    def test_cinq_niveaux(self):
        etat = nouvelle_partie()
        avancer(etat, "entree")
        self.assertEqual(len(NIVEAUX), 5)
        for numero, chemin in enumerate(PARCOURS):
            self.assertEqual(etat["niveau"], numero)
            for lettre in chemin:
                avant = etat["coups"]
                avancer(etat, DIRECTIONS[lettre])
                self.assertEqual(etat["coups"], avant + 1)
            self.assertTrue(gagne(etat["grille"], etat["cibles"]))
            self.assertEqual(etat["ecran"], "victoire")
            avancer(etat, "entree")
        self.assertEqual(etat["ecran"], "fin")
        avancer(etat, "r")
        self.assertEqual((etat["niveau"], etat["coups"], etat["ecran"]), (0, 0, "jeu"))

    def test_dimensions_des_niveaux(self):
        # Chaque carte doit tenir sous le compteur et rester fermée.
        for numero in range(len(NIVEAUX)):
            grille, cibles, joueur = charger(numero)
            self.assertLessEqual(len(grille) * 16, 208 - 32)
            self.assertLessEqual(len(grille[0]) * 16, 240)
            self.assertTrue(all(case == "#" for case in grille[0] + grille[-1]))
            self.assertTrue(all(ligne[0] == ligne[-1] == "#" for ligne in grille))

    def test_collisions(self):
        # Mur devant le joueur, caisse contre un mur, deux caisses.
        for texte in ["#####\n#@$##\n# . #\n#####",
                      "#######\n#@$$..#\n#######",
                      "#####\n#@# #\n# $.#\n#####"]:
            grille, cibles, joueur = lire_niveau(texte)
            avant = deepcopy(grille)
            self.assertEqual(deplacer(grille, cibles, joueur, "droite"), joueur)
            self.assertEqual(grille, avant)

    def test_bords(self):
        grille, cibles, joueur = lire_niveau("@$. ")
        avant = deepcopy(grille)
        for direction in ("haut", "gauche", "bas", "inconnue"):
            self.assertEqual(deplacer(grille, cibles, joueur, direction), joueur)
        self.assertEqual(grille, avant)
        grille, cibles, joueur = lire_niveau(".@$")
        avant = deepcopy(grille)
        self.assertEqual(deplacer(grille, cibles, joueur, "droite"), joueur)
        self.assertEqual(grille, avant)

    def test_cibles(self):
        grille, cibles, joueur = lire_niveau("########\n# @*   #\n########")
        self.assertTrue(gagne(grille, cibles))
        joueur = deplacer(grille, cibles, joueur, "droite")
        self.assertEqual(grille[1][3], "+")
        self.assertFalse(gagne(grille, cibles))
        joueur = deplacer(grille, cibles, joueur, "gauche")
        self.assertEqual(grille[1][3], ".")
        self.assertEqual(grille[1][4], "$")
        grille, cibles, joueur = lire_niveau("#+ $  #")
        deplacer(grille, cibles, joueur, "droite")
        self.assertEqual(grille[0][1], ".")

    def test_niveaux_invalides(self):
        for texte in ["", "###\n#.#\n###", "#@?$.", "@@$.", "@$.."]:
            with self.subTest(texte=texte):
                with self.assertRaises(ValueError):
                    lire_niveau(texte)

    def test_espaces_et_lignes_courtes(self):
        grille, _, _ = lire_niveau(" @$. \n#")
        self.assertEqual(grille[0], list(" @$. "))
        self.assertEqual(grille[1], list("#####"))

    def test_recommencer_et_attendre(self):
        etat = nouvelle_partie()
        avancer(etat, "entree")
        avancer(etat, "droite")
        self.assertEqual(etat["ecran"], "victoire")
        avancer(etat, "r")
        self.assertEqual(etat["grille"], charger(0)[0])
        self.assertEqual(etat["coups"], 0)
        avancer(etat, "droite")
        for _ in range(2 * FPS - 1):
            avancer(etat)
        self.assertEqual(etat["ecran"], "victoire")
        avancer(etat)
        self.assertEqual((etat["niveau"], etat["ecran"]), (1, "jeu"))

    def test_deux_caisses_demo(self):
        etat = nouvelle_partie()
        etat["niveau"] = 1
        recommencer(etat)
        for lettre in "dl":
            avancer(etat, DIRECTIONS[lettre])
        avant = deepcopy(etat)
        avancer(etat, "haut")
        self.assertEqual(etat, avant)
        avancer(etat, "r")
        self.assertEqual(etat["grille"], charger(1)[0])
        self.assertEqual(etat["coups"], 0)

    def test_compteur_bloque(self):
        etat = nouvelle_partie()
        avancer(etat, "entree")
        avancer(etat, "gauche")
        self.assertEqual(etat["coups"], 1)
        avant = deepcopy(etat)
        avancer(etat, "gauche")
        self.assertEqual(etat, avant)

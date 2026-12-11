import sys
import unittest
from copy import deepcopy
from unittest.mock import patch
from fakegraphics import fake_pyxel
from testlogic import PARCOURS


class Interface(unittest.TestCase):
    def test_partie_complete(self):
        # On simule le clavier et le dessin sans ouvrir de fenêtre.
        fake = fake_pyxel()
        with patch.dict(sys.modules, {"pyxel": fake}):
            import game
            game.pyxel = fake
            game.main()
            self.assertEqual(game.etat["ecran"], "titre")
            touches = {"u": "UP", "d": "DOWN", "l": "LEFT", "r": "RIGHT"}

            def appuyer(touche):
                fake.pressed = {touche}
                game.update()
                avant = deepcopy(game.etat)
                game.draw()
                self.assertEqual(game.etat, avant)

            appuyer("RETURN")
            for numero, chemin in enumerate(PARCOURS):
                self.assertEqual(game.etat["niveau"], numero)
                for lettre in chemin:
                    appuyer(touches[lettre])
                self.assertEqual(game.etat["ecran"], "victoire")
                appuyer("RETURN")
            self.assertEqual(game.etat["ecran"], "fin")
            appuyer("R")
            self.assertEqual(game.etat["niveau"], 0)
            self.assertEqual(game.etat["coups"], 0)
            appuyer("ESCAPE")
            self.assertIn(("quit", ()), fake.calls)

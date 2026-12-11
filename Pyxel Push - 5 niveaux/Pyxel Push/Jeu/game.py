import pyxel
from logic import NIVEAUX, FPS, nouvelle_partie, avancer

TAILLE = 16
LARGEUR, HAUTEUR = 240, 208
HUD = 32
etat = None


def update():
    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()
        return

    # btnp permet de faire un seul pas par appui.
    touches = [(pyxel.KEY_R, "r"), (pyxel.KEY_RETURN, "entree"),
               (pyxel.KEY_SPACE, "entree"), (pyxel.KEY_UP, "haut"),
               (pyxel.KEY_DOWN, "bas"), (pyxel.KEY_LEFT, "gauche"),
               (pyxel.KEY_RIGHT, "droite")]
    action = None
    for touche, nom in touches:
        if pyxel.btnp(touche):
            action = nom
            break
    avancer(etat, action)


def dessiner_case(x, y, mur, cible, caisse, joueur):
    # On dessine le sol avant les objets.
    pyxel.rect(x, y, TAILLE, TAILLE, 1 if mur else 5)
    pyxel.rectb(x, y, TAILLE, TAILLE, 0)
    if mur:
        pyxel.rect(x + 1, y + 1, 14, 14, 13)
        pyxel.line(x + 1, y + 8, x + 14, y + 8, 5)
        pyxel.line(x + 7, y + 1, x + 7, y + 7, 5)
    if cible:
        pyxel.circb(x + 8, y + 8, 5, 11)
        pyxel.circ(x + 8, y + 8, 2, 11)
    if caisse:
        pyxel.rect(x + 2, y + 2, 12, 12, 11 if cible else 9)
        pyxel.rectb(x + 2, y + 2, 12, 12, 7 if cible else 4)
        pyxel.line(x + 3, y + 3, x + 12, y + 12, 3 if cible else 4)
        pyxel.line(x + 12, y + 3, x + 3, y + 12, 3 if cible else 4)
    if joueur:
        pyxel.circ(x + 8, y + 6, 4, 15)
        pyxel.rect(x + 4, y + 9, 8, 5, 10)
        pyxel.pset(x + 7, y + 6, 0)
        pyxel.pset(x + 9, y + 6, 0)


def draw():
    # L'affichage ne change jamais les données du jeu.
    pyxel.cls(1)
    ecran = etat["ecran"]
    if ecran == "titre":
        pyxel.text(92, 54, "PYXEL PUSH", 10)
        pyxel.text(44, 80, "Range toutes les caisses sur les cibles.", 7)
        pyxel.text(64, 106, "ENTREE / ESPACE : jouer", 11)
        pyxel.text(78, 126, "ECHAP : quitter", 6)
        return
    if ecran == "fin":
        pyxel.text(74, 62, f"BRAVO ! {len(NIVEAUX)}/{len(NIVEAUX)} NIVEAUX", 11)
        pyxel.text(72, 90, "R : nouvelle partie", 7)
        pyxel.text(78, 106, "ECHAP : quitter", 6)
        return

    grille = etat["grille"]
    pyxel.text(8, 5, f"Niveau {etat['niveau'] + 1}/{len(NIVEAUX)}   Coups : {etat['coups']}", 7)
    pyxel.text(8, 16, "Fleches : bouger | R : reset | Echap : quitter", 6)

    # On centre la grille et on passe des cases aux pixels.
    ox = (LARGEUR - len(grille[0]) * TAILLE) // 2
    oy = HUD + (HAUTEUR - HUD - len(grille) * TAILLE) // 2
    for y, ligne in enumerate(grille):
        for x, case in enumerate(ligne):
            dessiner_case(ox + x * TAILLE, oy + y * TAILLE,
                          case == "#", case in ".*+",
                          case in "$*", case in "@+")
    if ecran == "victoire":
        pyxel.rect(30, 82, 180, 34, 0)
        pyxel.rectb(30, 82, 180, 34, 11)
        pyxel.text(88, 88, "NIVEAU REUSSI !", 11)
        pyxel.text(42, 101, "Fleche/Entree ou attendre 2 sec.", 7)


def init():
    # On prépare le premier niveau avant d'ouvrir la fenêtre.
    global etat
    etat = nouvelle_partie()
    pyxel.init(LARGEUR, HAUTEUR, title="Pyxel Push", fps=FPS)


def main():
    init()
    pyxel.run(update, draw)


if __name__ == "__main__":
    main()

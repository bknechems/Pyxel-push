from pathlib import Path

# On garde les coordonnées (x, y) : colonne, puis ligne.
DIRECTIONS = {
    "haut": (0, -1),
    "bas": (0, 1),
    "gauche": (-1, 0),
    "droite": (1, 0),
}
FPS = 30
NIVEAUX = sorted((Path(__file__).resolve().parent / "levels").glob("*.txt"))


def lire_niveau(texte):
    # Les espaces représentent le sol : surtout ne pas les enlever.
    lignes = texte.splitlines()
    if not lignes or not any(lignes):
        raise ValueError("Niveau vide")
    largeur = max(len(ligne) for ligne in lignes)
    grille = []
    cibles = []
    joueurs = []
    caisses = 0

    for y, ligne in enumerate(lignes):
        # Une ligne trop courte est complétée par des murs.
        grille.append(list(ligne.ljust(largeur, "#")))
        for x, case in enumerate(grille[y]):
            if case not in "# .$*@+":
                raise ValueError(f"Caractère inconnu : {case!r}")
            if case in ".*+":
                cibles.append((x, y))
            if case in "$*":
                caisses += 1
            if case in "@+":
                joueurs.append((x, y))

    if len(joueurs) != 1 or not cibles or caisses != len(cibles):
        raise ValueError("Il faut un joueur et autant de caisses que de cibles.")
    return grille, cibles, joueurs[0]


def charger(numero):
    texte = NIVEAUX[numero].read_text(encoding="utf-8")
    return lire_niveau(texte)


def dans_grille(grille, x, y):
    return 0 <= y < len(grille) and 0 <= x < len(grille[y])


def deplacer(grille, cibles, joueur, direction):
    if direction not in DIRECTIONS:
        return joueur
    x, y = joueur
    dx, dy = DIRECTIONS[direction]
    nx, ny = x + dx, y + dy

    # On vérifie les bords avant de lire la case.
    if not dans_grille(grille, nx, ny) or grille[ny][nx] == "#":
        return joueur

    # Pour pousser une caisse, il faut une case libre derrière elle.
    if grille[ny][nx] in "$*":
        cx, cy = nx + dx, ny + dy
        if not dans_grille(grille, cx, cy) or grille[cy][cx] in "#$*":
            return joueur
        grille[cy][cx] = "*" if (cx, cy) in cibles else "$"

    # On retrouve le sol ou la cible quand le joueur quitte une case.
    grille[y][x] = "." if (x, y) in cibles else " "
    grille[ny][nx] = "+" if (nx, ny) in cibles else "@"
    return (nx, ny)


def gagne(grille, cibles):
    # Toutes les cibles doivent être recouvertes par une caisse.
    for x, y in cibles:
        if grille[y][x] != "*":
            return False
    return True


def recommencer(etat):
    grille, cibles, joueur = charger(etat["niveau"])
    etat["grille"] = grille
    etat["cibles"] = cibles
    etat["joueur"] = joueur
    etat["coups"] = 0
    etat["attente"] = 0
    etat["ecran"] = "victoire" if gagne(grille, cibles) else "jeu"


def nouvelle_partie():
    if not NIVEAUX:
        raise ValueError("Aucun fichier de niveau dans levels/")
    etat = {"niveau": 0}
    recommencer(etat)
    etat["ecran"] = "titre"
    return etat


def niveau_suivant(etat):
    if etat["niveau"] + 1 == len(NIVEAUX):
        etat["ecran"] = "fin"
    else:
        etat["niveau"] += 1
        recommencer(etat)


def avancer(etat, action=None):
    ecran = etat["ecran"]
    if ecran == "titre":
        if action == "entree":
            recommencer(etat)
        return
    if ecran == "fin":
        if action == "r":
            etat["niveau"] = 0
            recommencer(etat)
        return
    if action == "r":
        recommencer(etat)
        return
    if ecran == "victoire":
        # Deux secondes de pause avant le niveau suivant.
        etat["attente"] += 1
        if action == "entree" or action in DIRECTIONS or etat["attente"] >= 2 * FPS:
            niveau_suivant(etat)
        return

    if action in DIRECTIONS:
        ancien = etat["joueur"]
        etat["joueur"] = deplacer(etat["grille"], etat["cibles"], ancien, action)
        # Un mouvement bloqué ne compte pas comme un coup.
        if etat["joueur"] != ancien:
            etat["coups"] += 1
    if gagne(etat["grille"], etat["cibles"]):
        etat["ecran"] = "victoire"
        etat["attente"] = 0

import time
import random
import json
import os

# ===== Paramètres du jeu =====
LARGEUR = 10            # nombre de colonnes du cadre
HAUTEUR = 10           # nombre de lignes du cadre
LIGNE_AVION = HAUTEUR - 1   # l'avion est sur la dernière ligne
SEUIL_NIVEAU = 5       # nombre de missiles à éviter pour passer au niveau suivant
FICHIER_SCORES = "scores.json"

# Vitesse (lignes par tour) selon le niveau
VITESSES = {1: 1.0, 2: 1.5, 3: 2.0}
# Accélération à chaque missile évité au niveau 3
ACCEL_NIVEAU_3 = 0.25


# Classe pour représenter le joueur
class Joueur:
    def __init__(self, prenom):
        self.prenom = prenom
        self.score = 0          # nombre total de missiles évités
        self.niveau = 1


# Classe pour représenter l'avion du joueur
class Avion:
    def __init__(self):
        self.position_x = LARGEUR // 2  # position de départ (au milieu)

    def deplacement_horizontal(self, direction):
        if direction == "gauche":
            self.position_x = max(1, self.position_x - 1)
        elif direction == "droite":
            self.position_x = min(LARGEUR - 2, self.position_x + 1)


# Classe pour représenter les missiles ennemis
class Missile:
    def __init__(self, vitesse=1.0):
        self.position_x = random.randint(0, LARGEUR - 1)
        self.position_y = 0
        self.vitesse = vitesse

    def deplacement_vertical(self):
        self.position_y += self.vitesse


# Fonction pour afficher le cadre de jeu
def afficher_cadre_de_jeu(avion, missile):
    cadre = [[' ' for _ in range(LARGEUR)] for _ in range(HAUTEUR)]

    # Avion : _^_ centré sur position_x, sur la dernière ligne
    cadre[LIGNE_AVION][avion.position_x] = '^'
    if avion.position_x > 0:
        cadre[LIGNE_AVION][avion.position_x - 1] = '_'
    if avion.position_x < LARGEUR - 1:
        cadre[LIGNE_AVION][avion.position_x + 1] = '_'

    # Missile
    ligne_missile = int(missile.position_y)
    if 0 <= ligne_missile < HAUTEUR:
        cadre[ligne_missile][int(missile.position_x)] = 'o'

    for ligne in cadre:
        print(' '.join(ligne))
    print("-" * (LARGEUR * 2 - 1))


# Fonction pour afficher le menu principal
def afficher_menu():
    print("=== JEU DU MISSILE ===")
    print("1. Commencer le jeu")
    print("2. Quitter")


# Fonction pour demander le nom du joueur
def nom_du_joueur():
    return input("Entrez votre prénom: ")


# Détermine si le missile touche l'avion (uniquement quand il atteint la ligne de l'avion)
def gestion_des_collisions(avion, missile):
    if missile.position_y >= LIGNE_AVION:
        return avion.position_x - 1 <= missile.position_x <= avion.position_x + 1
    return False


# Fonction pour effacer le cadre de jeu
def effacer_cadre_de_jeu():
    os.system('cls' if os.name == 'nt' else 'clear')


# ===== Sauvegarde des parties (format par joueur) =====
def charger_parties(fichier=FICHIER_SCORES):
    try:
        with open(fichier, 'r', encoding='utf-8') as f:
            data = json.load(f)
        # On n'accepte que le nouveau format (dictionnaire par joueur)
        return data if isinstance(data, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def enregistrer_defaite(parties, prenom, niveau, temps=None):
    joueur = parties.setdefault(prenom, {})
    if niveau == 3:
        joueur.setdefault("DefaiteNiveau3", []).append(round(temps, 2))
    else:
        cle = f"DefaiteNiveau{niveau}"
        joueur[cle] = joueur.get(cle, 0) + 1


def sauvegarder_parties(parties, fichier=FICHIER_SCORES):
    with open(fichier, 'w', encoding='utf-8') as f:
        json.dump(parties, f, indent=4, ensure_ascii=False)


# ===== Déroulé d'une partie =====
# Renvoie (niveau_de_defaite, temps_niveau3) ou None si la partie est abandonnée
def jouer_partie(joueur):
    avion = Avion()
    vitesse = VITESSES[1]
    missile = Missile(vitesse)
    evites_niveau = 0           # missiles évités dans le niveau courant
    debut_niveau_3 = None       # horodatage d'entrée au niveau 3

    while True:
        effacer_cadre_de_jeu()
        afficher_cadre_de_jeu(avion, missile)
        print(f"Joueur: {joueur.prenom} | Niveau: {joueur.niveau} | Évités: {joueur.score}")
        print("1. Gauche   2. Droite   3. Quitter")
        choix = input("Votre choix: ")

        if choix == "1":
            avion.deplacement_horizontal("gauche")
        elif choix == "2":
            avion.deplacement_horizontal("droite")
        elif choix == "3":
            return None  # abandon -> retour menu

        missile.deplacement_vertical()

        # Le missile a atteint la ligne de l'avion
        if missile.position_y >= LIGNE_AVION:
            if gestion_des_collisions(avion, missile):
                # Défaite
                effacer_cadre_de_jeu()
                afficher_cadre_de_jeu(avion, missile)
                print("*** GAME OVER ***")
                if joueur.niveau == 3:
                    temps = time.time() - debut_niveau_3
                    print(f"Vous avez tenu {round(temps, 2)} s au niveau 3.")
                    return (3, temps)
                return (joueur.niveau, None)

            # Missile évité
            joueur.score += 1
            evites_niveau += 1

            if joueur.niveau < 3:
                if evites_niveau >= SEUIL_NIVEAU:
                    joueur.niveau += 1
                    evites_niveau = 0
                    vitesse = VITESSES[joueur.niveau]
                    if joueur.niveau == 3:
                        debut_niveau_3 = time.time()
                        print("Niveau 3 ! Tenez le plus longtemps possible...")
                        time.sleep(1)
            else:
                # Niveau 3 : accélération continue
                vitesse += ACCEL_NIVEAU_3

            missile = Missile(vitesse)


# Fonction principale
def main():
    parties = charger_parties()

    while True:
        effacer_cadre_de_jeu()
        afficher_menu()
        choix = input("Entrez votre choix: ")

        if choix == "1":
            prenom = nom_du_joueur()
            joueur = Joueur(prenom)
            resultat = jouer_partie(joueur)
            if resultat is not None:
                niveau, temps = resultat
                enregistrer_defaite(parties, prenom, niveau, temps)
                sauvegarder_parties(parties)
                time.sleep(2)  # laisse le temps de lire le game over
        elif choix == "2":
            # Génère le fichier des parties de la séquence avant de quitter
            sauvegarder_parties(parties)
            print(f"Parties enregistrées dans {FICHIER_SCORES}. À bientôt !")
            return
        else:
            print("Choix invalide")
            time.sleep(1)


if __name__ == "__main__":
    main()

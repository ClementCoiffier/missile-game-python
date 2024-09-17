import time
import random
import json
import os

# Classe pour représenter le joueur
class Joueur:
    def __init__(self, prenom):
        self.prenom = prenom
        self.score = 0

# Classe pour représenter l'avion du joueur
class Avion:
    def __init__(self):
        self.position_x = 4  # Position de départ de l'avion (au milieu de la largeur du cadre)

    def deplacement_horizontal(self, direction):
        if direction == "gauche":
            self.position_x = max(0, self.position_x - 1)
        elif direction == "droite":
            self.position_x = min(9, self.position_x + 1)

# Classe pour représenter les missiles ennemis
class Missile:
    def __init__(self):
        self.position_x = random.randint(0, 9)
        self.position_y = 0
        self.vitesse = 1

    def deplacement_vertical(self):
        self.position_y += self.vitesse

# Fonction pour afficher le cadre de jeu
def afficher_cadre_de_jeu(avion, missile):
    cadre = [[' ' for _ in range(10)] for _ in range(10)]
    # Placer l'avion dans le cadre
    avion_start = max(0, avion.position_x - 1)
    avion_end = min(9, avion.position_x + 1)
    for i in range(avion_start, avion_end + 1):
        cadre[9][i] = '_'
    cadre[9][avion.position_x] = '^'

    # Placer le missile dans le cadre
    if 0 <= missile.position_y < 10:
        cadre[int(missile.position_y)][int(missile.position_x)] = 'o'

    for ligne in cadre:
        print(' '.join(ligne))
    print("-" * 28)

# Fonction pour gérer les collisions entre l'avion et les missiles
def gestion_des_collisions(avion, missile):
    # Collision si le missile est dans la plage de l'avion
    if missile.position_y == 9 and avion.position_x - 3 <= missile.position_x <= avion.position_x + 3:
        return True
    return False


# Fonction pour afficher le menu principal
def afficher_menu():
    print("1. Commencer le jeu")
    print("2. Quitter")

# Fonction pour demander le nom du joueur
def nom_du_joueur():
    prenom = input("Entrez votre prénom: ")
    return prenom

# Fonction pour effacer le cadre de jeu
def effacer_cadre_de_jeu():
    os.system('cls' if os.name == 'nt' else 'clear')

# Fonction pour sauvegarder le score du joueur
def sauvegarder_score(joueur, start_time):
    try:
        with open('scores.json', 'r') as file:
            scores = json.load(file)
    except FileNotFoundError:
        scores = []
    scores.append({"prenom": joueur.prenom, "score": joueur.score, "temps_de_jeu": round(time.time() - start_time, 2)})
    with open('scores.json', 'w') as file:
        json.dump(scores, file, indent=4)
# ... [les autres classes et fonctions restent inchangées] ...

# Fonction pour demander au joueur s'il souhaite rejouer
def demander_rejouer():
    choix = input("Voulez-vous rejouer ? (oui/non): ")
    return choix.lower() == "oui"

# Fonction principale du jeu
def main():
    while True:  # Boucle pour permettre de rejouer
        effacer_cadre_de_jeu()
        afficher_menu()
        choix = input("Entrez votre choix: ")
        if choix == "1":
            prenom = nom_du_joueur()
            joueur = Joueur(prenom)
        elif choix == "2":
            return
        else:
            print("Choix invalide")
            time.sleep(1)
            continue

        avion = Avion()
        missile = Missile()
        start_time = time.time()

        while True:
            effacer_cadre_de_jeu()
            afficher_cadre_de_jeu(avion, missile)
            print("1. Déplacer l'avion à gauche")
            print("2. Déplacer l'avion à droite")
            print("3. Quitter le jeu")
            choix = input("Entrez votre choix: ")
            
            if choix == "1":
                avion.deplacement_horizontal("gauche")
            elif choix == "2":
                avion.deplacement_horizontal("droite")
            elif choix == "3":
                break

            time.sleep(0.1)
            
            missile.deplacement_vertical()
            if missile.position_y >= 10:
                missile = Missile()
                joueur.score += 1
            if gestion_des_collisions(avion, missile):
                print("Game over")
                sauvegarder_score(joueur, start_time)
                time.sleep(2)
                if demander_rejouer():
                    break  # Sort de la boucle de jeu actuelle pour redémarrer
                else:
                    return  # Quitte le jeu

if __name__ == "__main__":
    main()

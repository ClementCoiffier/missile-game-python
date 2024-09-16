# Jeu du Missile — Python (console)

Petit jeu en **Python**, jouable directement dans le terminal. Tu pilotes un avion
qui doit **esquiver des missiles** tombant sur une grille ASCII 10×10. Le jeu
propose **3 niveaux** de difficulté croissante et sauvegarde les scores par joueur.

Réalisé en **Python pur** (bibliothèque standard uniquement : `time`, `random`,
`json`, `os`) — aucune dépendance à installer.

## Le jeu

- L'avion (`_^_`) est sur la ligne du bas ; les missiles (`o`) tombent depuis le haut.
- À chaque tour, tu choisis de te déplacer à **gauche**, à **droite**, ou de **quitter**.
- Tu marques un point pour **chaque missile évité**. Au bout de **5 missiles évités**,
  tu passes au niveau suivant.
- **3 niveaux** de vitesse croissante (×1.0, ×1.5, ×2.0) ; au **niveau 3**, la vitesse
  **accélère** encore à chaque missile évité.
- Une **collision** (un missile atteint l'avion) met fin à la partie.
- Les résultats sont **sauvegardés par prénom** dans `scores.json`.

## Lancer le jeu

Prérequis : **Python 3**.

```bash
python main.py
```

Entre ton prénom, puis joue au tour par tour via le menu (`1` Gauche, `2` Droite, `3` Quitter).

## Structure

```
.
├── main.py        # version finale (3 niveaux, accélération, scores par joueur)
├── main 1.py      # première version jouable (étape intermédiaire)
├── scores.json    # scores sauvegardés
├── Eval2.pdf      # sujet de l'évaluation
└── ExamPython_ClementCoiffierAbeille.docx   # document de conception
```

## Contexte

Projet réalisé dans le cadre d'une évaluation de Python, en trois étapes :
conception, première version jouable, puis version finale conforme au sujet.

---

*Auteur : Clément Coiffier*

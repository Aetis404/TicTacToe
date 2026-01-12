# Tic-Tac-Toe - Projet Application Génie Logiciel

Un jeu de morpion (Tic-Tac-Toe) avancé développé en Python avec interface graphique Tkinter.

## 🎮 Fonctionnalités

- **Grille personnalisable** : Choisissez la taille de la grille (3x3 à 7x7)
- **Nombre de jetons à aligner** : Définissez combien de jetons doivent être alignés pour gagner (3 à 7)
- **Modes de jeu** :
  - Mode alignement classique (le premier à aligner N jetons gagne)
  - Mode anti-alignement (le premier à ne PAS aligner N jetons gagne)
- **Intelligence artificielle** avec 3 niveaux de difficulté :
  - Facile
  - Moyen
  - Difficile (algorithme Minimax)
- **Cases grises** : Ajoutez des cases inaccessibles pour plus de challenge
  - Mode aléatoire
  - Mode pyramidal
- **Bonus de jeu** :
  - 💣 Bombe : Détruit une case jouée
  - ↩️ Annuler : Annule le dernier coup
  - 💡 Indice : Suggère le meilleur coup à jouer

## 📋 Prérequis

- Python 3.x
- tkinter (généralement inclus avec Python)
- Pillow (PIL) pour la gestion des images

## 🚀 Installation

1. Clonez ou téléchargez ce dépôt
2. Installez les dépendances nécessaires :

```bash
pip install pillow
```

## ▶️ Lancement du jeu

**Important** : Pour démarrer le jeu, exécutez le fichier `interface_accueil.py` :

```bash
python interface_accueil.py
```

## 🎯 Comment jouer

1. Lancez le jeu en exécutant `interface_accueil.py`
2. Configurez les paramètres de la partie :
   - Taille de la grille (longueur et largeur)
   - Nombre de jetons à aligner pour gagner
   - Mode de jeu (alignement ou anti-alignement)
   - Difficulté de l'IA
   - Options de cases grises
3. Choisissez qui commence (vous ou l'IA)
4. Jouez en cliquant sur les cases du plateau
5. Utilisez les bonus stratégiquement pour prendre l'avantage

## 📁 Structure du projet

- `interface_accueil.py` - **Point d'entrée principal** : Interface de configuration et lancement du jeu
- `interface_jeu.py` - Interface graphique du plateau de jeu
- `partie.py` - Gestion de la logique de la partie (vérification des gagnants, etc.)
- `plateau.py` - Représentation du plateau de jeu
- `action.py` - Gestion des actions de jeu (coups, bonus)
- `minmax.py` - Algorithme Minimax pour l'intelligence artificielle
- `main.py` - Fonctions utilitaires

## 🎨 Aperçu

Le jeu propose une interface graphique intuitive avec :
- Un plateau de jeu visuel
- Des boutons pour les bonus
- Des indicateurs de tour
- Des pop-ups pour les choix stratégiques

## 👥 Auteur

Aetis404

## 📝 Licence

Ce projet est développé dans un cadre éducatif.

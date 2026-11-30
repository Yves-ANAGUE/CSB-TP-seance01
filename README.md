# TP Séance 1 — Premiers programmes en Python

## Informations

- **Étudiant :** ANAGUE Yves
- **Classe :** Master 1 Data Science
- **École :** Institut Universitaire Saint Jean Ingénieur
- **Enseignant encadrant :** Ing. BOBIONGONO
- **Matière :** Computer Science Basics

## Contenu du travail

Ce dépôt contient le travail réalisé lors du TP de la séance 1, portant sur les
premiers programmes Python : variables, types, opérateurs, conditions, fonctions
et manipulation de listes et de fichiers.

### Niveau 1 — Socle

Implémentation de fonctions de base en Python :

- conversion d'un montant de FCFA en euros (avec arrondi) ;
- test de parité d'un entier ;
- détermination de la mention correspondant à une note ;
- génération d'une salutation selon l'heure.

### Niveau 2 — Approfondissement

Traitement de listes à l'aide de boucles écrites manuellement :

- calcul de la moyenne et recherche de la meilleure note ;
- comptage des étudiants admis ;
- détection de palindromes ;
- comptage de la fréquence des voyelles dans un texte.

### Niveau 3 — Défi

Exploration du fichier `donnees/notes_promo.csv` (notes fictives d'une
promotion dans trois matières) :

- lecture et conversion des données CSV ;
- calcul des moyennes par étudiant ;
- classement de la promotion ;
- statistiques par matière (minimum, maximum, moyenne) ;
- affichage d'un bulletin et d'un histogramme des mentions.

## Structure du dépôt

```
TP_seance01/
├── 01_premier_programme.ipynb   # notebook du cours
├── donnees/
│   └── notes_promo.csv          # données du niveau 3
└── exercices/
    ├── _verif.py                # script de vérification
    ├── niveau1_socle.py
    ├── niveau2_approfondissement.py
    └── niveau3_defi.py
```

## Exécution

Depuis le dossier `exercices/` ou la racine du dépôt :

```bash
python exercices/niveau1_socle.py
python exercices/niveau2_approfondissement.py
python exercices/niveau3_defi.py
```

Chaque script vérifie automatiquement les fonctions implémentées et affiche le
nombre de tests réussis.

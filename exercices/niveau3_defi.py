"""NIVEAU 3 — DÉFI : le bulletin de la promotion

Le fichier donnees/notes_promo.csv contient les notes (fictives) d'une
promotion dans trois matières : algo, python, uml.

Consigne : complétez les fonctions ci-dessous. Vous pouvez utiliser tout ce
que propose Python (module csv, sorted, sum, etc.). Lisez la documentation :
    https://docs.python.org/fr/3/library/csv.html  (si vous avez Internet)
    ou dans le terminal : python -m pydoc csv.DictReader

Vérification :
    python exercices/niveau3_defi.py
"""

import csv
from pathlib import Path

from niveau1_socle import mention

FICHIER_NOTES = Path(__file__).parent.parent / "donnees" / "notes_promo.csv"
MATIERES = ["algo", "python", "uml"]


def charger_notes(p=FICHIER_NOTES):
    """Lit le fichier CSV et renvoie une liste de dictionnaires, un par étudiant :
        {"matricule": "M1-001", "nom": "Abena", "prenom": "Christelle",
         "algo": 14.5, "python": 16.0, "uml": 12.0}
    ATTENTION : les notes doivent être des nombres (float), pas du texte.
    Indice : csv.DictReader, et ouvrez le fichier avec encoding="utf-8".
    """

    etudiants = []

    with open(p, encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f):
            for m in MATIERES:
                ligne[m] = float(ligne[m])
            etudiants.append(ligne)

    return etudiants


def moyenne_etudiant(etudiant):
    """Renvoie la moyenne des trois matières d'un étudiant, arrondie à 2 décimales."""

    return round(sum(etudiant[m] for m in MATIERES) / len(MATIERES), 2)


def classement(etudiants):
    """Renvoie la liste des (prenom nom, moyenne) triée de la meilleure
    à la moins bonne moyenne.

    Exemple de premier élément : ("Carine Djoumessi", 17.0)
    Indice : sorted(..., key=..., reverse=True)
    """

    res = [(f"{e['prenom']} {e['nom']}", moyenne_etudiant(e)) for e in etudiants]
    return sorted(res, key=lambda x: x[1], reverse=True)


def statistiques_matiere(etudiants, matiere):
    """Renvoie un dictionnaire {"min": ..., "max": ..., "moyenne": ...}
    pour la matière demandée (moyenne arrondie à 2 décimales)."""

    ns = [e[matiere] for e in etudiants]
    return {"min": min(ns), "max": max(ns), "moyenne": round(sum(ns) / len(ns), 2)}


def afficher_bulletin(etudiants):
    """BONUS (non vérifié automatiquement) : affichez un joli tableau, par exemple

    Rang  Étudiant                 Algo  Python  UML   Moyenne
    1     Carine Djoumessi         18.0  17.0    16.0  17.00
    ...

    puis un histogramme texte du nombre d'étudiants par mention :
    Très bien  : ##
    Bien       : ####
    ...
    Indice : les f-strings savent aligner : f"{texte:<20}" ou f"{nombre:6.2f}"
    """

    print(f"{'Rang':<6}{'Étudiant':<24}{'Algo':>6}{'Python':>8}{'UML':>6}{'Moyenne':>9}")
    d = {f"{e['prenom']} {e['nom']}": e for e in etudiants}

    for r, (n, moy) in enumerate(classement(etudiants), start=1):
        e = d[n]
        print(f"{r:<6}{n:<24}{e['algo']:>6.1f}{e['python']:>8.1f}{e['uml']:>6.1f}{moy:>9.2f}")
    print()

    c = {}
    
    for e in etudiants:
        m = mention(moyenne_etudiant(e))
        c[m] = c.get(m, 0) + 1

    for m in ["Très bien", "Bien", "Assez bien", "Passable", "Ajourné"]:
        print(f"{m:<11}: {'#' * c.get(m, 0)}")


if __name__ == "__main__":
    from _verif import verifier

    def _promo():
        return charger_notes()

    verifier("Niveau 3 — Défi", [
        ("charger_notes : 12 étudiants", lambda: len(_promo()), 12),
        ("charger_notes : premier étudiant",
         lambda: _promo()[0],
         {"matricule": "M1-001", "nom": "Abena", "prenom": "Christelle",
          "algo": 14.5, "python": 16.0, "uml": 12.0}),
        ("moyenne_etudiant (Christelle Abena)",
         lambda: moyenne_etudiant(_promo()[0]), 14.17),
        ("classement : premier", lambda: classement(_promo())[0], ("Carine Djoumessi", 17.0)),
        ("classement : dernier", lambda: classement(_promo())[-1], ("Patrick Ndongo", 7.83)),
        ("statistiques algo",
         lambda: statistiques_matiere(_promo(), "algo"),
         {"min": 6.5, "max": 18.0, "moyenne": 12.54}),
        ("statistiques uml",
         lambda: statistiques_matiere(_promo(), "uml"),
         {"min": 8.0, "max": 17.0, "moyenne": 12.67}),
    ])

    try:
        afficher_bulletin(charger_notes())
    except NotImplementedError:
        print("  (Bonus afficher_bulletin pas encore fait.)")

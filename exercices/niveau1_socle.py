"""NIVEAU 1 — SOCLE (pour tout le monde)

Consigne : complétez chaque fonction en remplaçant la ligne
    raise NotImplementedError
par votre code.

Pour vérifier votre travail, lancez dans le terminal :
    python exercices/niveau1_socle.py
(sur macOS : python3 exercices/niveau1_socle.py)
"""

TAUX_EURO = 655.957  # 1 euro = 655,957 FCFA (parité fixe)


def convertir_fcfa_en_euros(montant_fcfa):
    """Convertit un montant en FCFA vers des euros, arrondi à 2 décimales.

    Exemple : convertir_fcfa_en_euros(655957) renvoie 1000.0
    Indice : la fonction round(nombre, 2) arrondit à 2 décimales.
    """
    return round(montant_fcfa / TAUX_EURO, 2)


def est_pair(n):
    """Renvoie True si n est pair, False sinon.

    Exemple : est_pair(4) renvoie True, est_pair(7) renvoie False
    Indice : l'opérateur % donne le reste d'une division.
    """
    return n % 2 == 0


def mention(note):
    """Renvoie la mention correspondant à une note sur 20.

    - 16 ou plus      : "Très bien"
    - 14 ou plus      : "Bien"
    - 12 ou plus      : "Assez bien"
    - 10 ou plus      : "Passable"
    - moins de 10     : "Ajourné"
    """
    if note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    elif note >= 10:
        return "Passable"
    else:
        return "Ajourné"


def saluer(prenom, heure):
    """Renvoie "Bonjour <prenom> !" si heure < 18, sinon "Bonsoir <prenom> !".

    Exemple : saluer("Awa", 9) renvoie "Bonjour Awa !"
    Indice : utilisez une f-string : f"Bonjour {prenom} !"
    """
    if heure < 18:
        return f"Bonjour {prenom} !"
    else:
        return f"Bonsoir {prenom} !"


if __name__ == "__main__":
    from _verif import verifier

    verifier("Niveau 1 — Socle", [
        ("convertir 655 957 FCFA", lambda: convertir_fcfa_en_euros(655957), 1000.0),
        ("convertir 10 000 FCFA", lambda: convertir_fcfa_en_euros(10000), 15.24),
        ("est_pair(4)", lambda: est_pair(4), True),
        ("est_pair(7)", lambda: est_pair(7), False),
        ("est_pair(0)", lambda: est_pair(0), True),
        ("mention(17)", lambda: mention(17), "Très bien"),
        ("mention(14)", lambda: mention(14), "Bien"),
        ("mention(12.5)", lambda: mention(12.5), "Assez bien"),
        ("mention(10)", lambda: mention(10), "Passable"),
        ("mention(9.99)", lambda: mention(9.99), "Ajourné"),
        ("saluer le matin", lambda: saluer("Awa", 9), "Bonjour Awa !"),
        ("saluer le soir", lambda: saluer("Ben", 19), "Bonsoir Ben !"),
    ])

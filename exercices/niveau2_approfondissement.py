"""NIVEAU 2 — APPROFONDISSEMENT

Consigne : complétez chaque fonction. RÈGLE DU JEU : n'utilisez pas les
fonctions toutes faites sum(), max(), min() ni sorted(). Écrivez vos propres
boucles : c'est exactement ce qu'on fera en algorithmique.

Vérification :
    python exercices/niveau2_approfondissement.py
"""


def moyenne(notes):
    """Renvoie la moyenne d'une liste de notes, arrondie à 2 décimales.
    Si la liste est vide, renvoie None.

    Exemple : moyenne([12, 15, 9]) renvoie 12.0
    """

    if not notes:
        return None

    total = 0
    for note in notes:
        total += note
    return round(total / len(notes), 2)


def meilleure_note(notes):
    """Renvoie la plus grande note de la liste (sans utiliser max()).
    Si la liste est vide, renvoie None.
    """

    if not notes:
        return None

    best_notes = notes[0]
    for note in notes:
        if note > best_notes:
            best_notes = note

    return best_notes


def compter_admis(notes, seuil=10):
    """Renvoie le nombre de notes supérieures ou égales au seuil."""

    i = 0
    for note in notes:
        if note >= seuil:
            i += 1

    return i


def est_palindrome(texte):
    """Renvoie True si le texte se lit pareil dans les deux sens,
    en ignorant les majuscules et les espaces.

    Exemples : "Kayak" -> True, "Esope reste ici et se repose" -> True,
               "Python" -> False
    Indice : texte.lower(), texte.replace(" ", ""), et texte[::-1]
    """

    text = texte.lower().replace(" ", "")
    return text == text[::-1]


def compter_voyelles(texte):
    """Renvoie un dictionnaire {voyelle: nombre d'apparitions} pour les
    voyelles a, e, i, o, u, y (en minuscules), en ignorant les majuscules.
    Seules les voyelles présentes apparaissent dans le dictionnaire.

    Exemple : compter_voyelles("Yaoundé") renvoie {"y": 1, "a": 1, "o": 1, "u": 1}
    (le "é" accentué n'est pas compté)
    """


    dictio = {}
    voyelle = "aeiouy"
    
    for i in texte.lower():
        if i in voyelle:
            if i in dictio:
                dictio[i] += 1
            else:
                dictio[i] = 1

    return dictio


if __name__ == "__main__":
    from _verif import verifier

    verifier("Niveau 2 — Approfondissement", [
        ("moyenne([12, 15, 9])", lambda: moyenne([12, 15, 9]), 12.0),
        ("moyenne([10, 11])", lambda: moyenne([10, 11]), 10.5),
        ("moyenne([]) (liste vide)", lambda: moyenne([]), None),
        ("meilleure_note([8, 17, 12])", lambda: meilleure_note([8, 17, 12]), 17),
        ("meilleure_note([5])", lambda: meilleure_note([5]), 5),
        ("meilleure_note([])", lambda: meilleure_note([]), None),
        ("compter_admis([8, 10, 15, 9.5])", lambda: compter_admis([8, 10, 15, 9.5]), 2),
        ("compter_admis(..., seuil=12)", lambda: compter_admis([8, 10, 15, 12], seuil=12), 2),
        ("est_palindrome('Kayak')", lambda: est_palindrome("Kayak"), True),
        ("est_palindrome('Esope reste ici et se repose')",
         lambda: est_palindrome("Esope reste ici et se repose"), True),
        ("est_palindrome('Python')", lambda: est_palindrome("Python"), False),
        ("compter_voyelles('Yaoundé')", lambda: compter_voyelles("Yaoundé"),
         {"y": 1, "a": 1, "o": 1, "u": 1}),
        ("compter_voyelles('Data Science')", lambda: compter_voyelles("Data Science"),
         {"a": 2, "i": 1, "e": 2}),
    ])

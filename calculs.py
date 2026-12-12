def moyenne(valeurs):
    if len(valeurs) == 0:
        raise ValueError("La liste est vide : impossible de calculer une moyenne")
    return sum(valeurs) / len(valeurs)

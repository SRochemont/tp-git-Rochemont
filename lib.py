"""Small helper library used in TP1 (exercise 3)."""


def saluer(nom: str) -> str:
    """Return a greeting message for the given name.

    :param nom: name of the person to greet
    :return: the greeting, e.g. "Bonjour Alice !"
    """
    if not nom or not nom.strip():
        raise ValueError("Le nom ne peut pas être vide")
    return f"Bonjour {nom.strip()} !"


if __name__ == "__main__":
    # Quick manual check: python lib.py
    print(saluer("Alice"))

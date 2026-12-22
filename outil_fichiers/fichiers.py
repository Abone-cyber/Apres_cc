from pathlib import Path

def lister_fichiers(chemin):
    dossier = Path(chemin)

    if not dossier.exists():
        return None

    if not dossier.is_dir():
        return None

    fichiers = []

    for element in dossier.iterdir():
        if element.is_file():
            fichiers.append(element.name)

    return fichiers

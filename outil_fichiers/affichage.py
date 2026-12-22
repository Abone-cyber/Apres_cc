def afficher_fichiers(fichiers):

    if fichiers is None:
        print("Erreur: le dossier indiqué est invalide.")
        return
    
# Une liste vide est considérée comme fausse en python.

    if not fichiers:
        print("Aucun fichier trouvé.")

    print("\n Fichiers trouvés :")

    for fichier in fichiers:
        print("-", fichier)

    print(f"\nNombre total de fichiers : {len(fichiers)}")

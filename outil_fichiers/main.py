from fichiers import lister_fichiers
from affichage import afficher_fichiers

def main():

    chemin = input("Entrez le chemin du dossier à analyser : ")

    fichier = lister_fichiers(chemin)

    afficher_fichiers(fichier)

if __name__ == "__main__":
    main()
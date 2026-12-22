import unittest
import tempfile
from pathlib import Path
from fichiers import lister_fichiers

class TestListerFIchiers(unittest.TestCase):

    def test_chemin_inexistant(self):
        resultat = lister_fichiers("dossier_qui_n_existe_pas_12345"
        )

        self.assertIsNone(resultat)


    def test_dossier_vide(self):
        
        with tempfile.TemporaryDirectory() as dossier:
            resultat = lister_fichiers(dossier)

            self.assertEqual(resultat, [])

    def test_dosier_avec_fichier(self):

        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier)

#.touch() crée un fichier vide.
            (chemin / "rapport.txt").touch()
            (chemin / "notes.py").touch()

            resultat = lister_fichiers(chemin)

#Vérifie que les deux fichiers sont bien présents dans le résultat, et qu'aucun autre fichier n'a été ajouté.
            self.assertEqual(
            
#set(resultat) pour comparer les éléments sans nous soucier de leur ordre.
                set(resultat),
                {"rapport.txt", "notes.py"}
            )


    def test_chemin_vers_un_fichier(self):

        with tempfile.TemporaryDirectory() as dossier:

            chemin_fichier = Path(dossier) / "rapport.txt"
            chemin_fichier.touch()

            resultat = lister_fichiers(chemin_fichier)

            self.assertIsNone(resultat)

            
if __name__ == "__main__":
    unittest.main()

#à la place de dossier on aurait pu mettre chemin.asposix()  dans la ligne resultat = lister_fichiers(dossier)?
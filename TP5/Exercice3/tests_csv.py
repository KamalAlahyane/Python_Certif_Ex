import unittest
import os

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

class TestCsvReader(unittest.TestCase):
    def setUp(self):
        self.fichier = "test_articles.csv"
    
    def tearDown(self):
        if os.path.exists(self.fichier):
            os.remove(self.fichier)
    
    def creer_fichier(self, contenu):
        with open(self.fichier, "w", encoding="utf-8") as f:
            f.write(contenu)
    
    def test_fichier_introuvable(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")
    
    def test_importation_reussie(self):
        self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;150\n"
            "2;Souris;80\n"
        )
        articles = charger_csv(self.fichier)
        self.assertEqual(len(articles), 2)
        self.assertEqual(articles[0]["nom"], "Clavier")
        self.assertEqual(articles[0]["prix"], 150.0)
        
    def test_nombre_colonnes_incorrect(self):
        self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier\n"
        )
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier)

    def test_prix_non_numerique(self):
        self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;abc\n"
        )
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier)

    def test_prix_negatif(self):
        self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;-50\n"
        )
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier)

    def test_prix_zero(self):
        self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;0\n"
        )
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier)

if __name__ == "__main__":
    unittest.main()
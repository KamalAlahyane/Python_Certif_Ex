import unittest
from Film import Film, favoris_to_json, favoris_from_json

class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Inception", "Christopher Nolan", 2010, 9.0)

    def test_creation_film(self):
        self.assertEqual(self.film.titre, "Inception")
        self.assertEqual(self.film.note, 9.0)

    def test_to_json(self):
        resultat = self.film.to_json()
        self.assertIn('"titre": "Inception"', resultat)

    def test_est_classique(self):
        film = Film("Titanic", "James Cameron", 1997, 8.5)
        self.assertTrue(film.est_classique())

    def test_film_recent(self):
        self.assertFalse(self.film.est_classique())

    def test_immutabilite(self):
        with self.assertRaises(AttributeError):
            self.film.note = 8.0

    def test_note_negative(self):
        with self.assertRaises(ValueError):
            Film("Film", "Auteur", 2020, -1)

    def test_note_superieure(self):
        with self.assertRaises(ValueError):
            Film("Film", "Auteur", 2020, 11)

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Film("", "Auteur", 2020, 8.0)

    def test_note_invalide(self):
        with self.assertRaises(TypeError):
            Film("Film", "Auteur", 2020, "excellent")

    def test_annee_invalide(self):
        with self.assertRaises(TypeError):
            Film("Film", "Auteur", "2020", 8.0)

    def test_from_json(self):
        film = Film.from_json(self.film.to_json())
        self.assertEqual(film, self.film)

    def test_comparaison(self):
        film1 = Film("A", "Auteur A", 2020, 7.0)
        film2 = Film("B", "Auteur B", 2021, 9.0)
        self.assertLess(film1, film2)

    def test_favoris(self):
        favoris = [
            Film("A", "Auteur A", 2020, 7.0),
            Film("B", "Auteur B", 2021, 9.0)
        ]
        json_data = favoris_to_json(favoris)
        favoris_restaures = favoris_from_json(json_data)
        self.assertEqual(favoris, favoris_restaures)

    def test_note_zero(self):
        film = Film("Film", "Auteur", 2020, 0)
        self.assertEqual(film.note, 0)

    def test_note_dix(self):
        film = Film("Film", "Auteur", 2020, 10)
        self.assertEqual(film.note, 10)

if __name__ == "__main__":
    unittest.main()
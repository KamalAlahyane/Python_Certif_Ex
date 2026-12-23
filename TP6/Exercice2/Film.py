from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float
    
    def __post_init__(self):
        # Vérification des types
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")

        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur doit être une chaîne non vide.")

        if type(self.annee) is not int:
            raise TypeError("L'année doit être un entier.")

        if type(self.note) not in (int, float):
            raise TypeError("La note doit être numérique.")

        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être comprise entre 0 et 10.")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    @classmethod
    def from_json(cls, chaine_json):
        donnees = json.loads(chaine_json)
        return cls(**donnees)

    # Comparaison naturelle selon la note
    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

def favoris_to_json(favoris):
    return json.dumps(
        [asdict(film) for film in favoris],
        ensure_ascii=False
    )

# Chargement d'une liste de favoris
def favoris_from_json(chaine_json):
    donnees = json.loads(chaine_json)
    return [Film(**film) for film in donnees]

if __name__ == "__main__":
    film1 = Film("Inception", "Christopher Nolan", 2010, 9.0)
    film2 = Film("Titanic", "James Cameron", 1997, 8.5)
    film3 = Film("Interstellar", "Christopher Nolan", 2014, 9.5)

    print("=== Informations du film ===")
    print(film1.to_json())

    print("\n=== Film classique ===")
    print(film2.titre, ":", film2.est_classique())

    print("\n=== Classement par note croissante ===")
    films = sorted([film1, film2, film3])

    for film in films:
        print(film.titre, "-", film.note)

    print("\n=== Chargement JSON ===")
    film_restaure = Film.from_json(film1.to_json())
    print(film_restaure)

    print("\n=== Liste des favoris ===")
    favoris = [film1, film2, film3]

    json_favoris = favoris_to_json(favoris)
    print(json_favoris)

    print("\n=== Restauration des favoris ===")
    favoris_restaures = favoris_from_json(json_favoris)

    for film in favoris_restaures:
        print(film.titre)
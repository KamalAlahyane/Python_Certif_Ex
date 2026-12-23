from dataclasses import dataclass, asdict, replace
import json

@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit):
        if prix_reduit <= 0 or prix_reduit >= self.prix:
            raise ValueError("Le prix réduit doit être positif et inférieur au prix initial.")
        return replace(self, prix=prix_reduit)

def charger_livre(chaine_json):
    donnees = json.loads(chaine_json)
    return Livre(**donnees)

def comparer_livres(livres):
    return sorted(livres, key=lambda livre: livre.prix)

if __name__ == "__main__":
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    livre2 = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 12.50)
    livre3 = Livre("L'Étranger", "Albert Camus", 1942, 8.50)

    print("=== Informations du livre ===")
    print(livre1.to_json())

    print("\n=== Promotion ===")
    livre_promo = livre1.promo(7.90)

    print("Prix original :", livre1.prix)
    print("Prix promotionnel :", livre_promo.prix)

    print("\n=== Chargement JSON ===")
    livre_restaure = charger_livre(livre1.to_json())
    print(livre_restaure)

    print("\n=== Classement par prix croissant ===")
    livres = [livre1, livre2, livre3]

    for livre in comparer_livres(livres):
        print(livre.titre, "-", livre.prix, "DH")
class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")

    def est_recent(self):
        return self.annee >= 2020


class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")


class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")


class Bibliotheque:
    def __init__(self):
        self.documents = []

    def ajouter(self, document):
        self.documents.append(document)

    def rechercher(self, titre):
        for document in self.documents:
            if document.titre.lower() == titre.lower():
                document.afficher()
                return

        print("Document introuvable.")


if __name__ == "__main__":
    biblio = Bibliotheque()

    biblio.ajouter(Livre("1984", 1949, "George Orwell"))
    biblio.ajouter(Magazine("Science & Vie", 2023, 456))
    biblio.ajouter(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))

    # Afficher tous les documents
    for d in biblio.documents:
        d.afficher()

    # Rechercher un document
    print("\n--- Recherche ---")
    biblio.rechercher("1984")

    # Vérifier si un document est récent
    print("\n--- Documents récents ---")
    for d in biblio.documents:
        if d.est_recent():
            d.afficher()
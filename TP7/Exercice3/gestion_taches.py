from datetime import datetime
import copy

class ValidationMixin:
    def valider(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre est obligatoire et ne doit pas être vide.")

class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_historique(self):
        ancienne_version = {
            "description": self.description,
            "date": datetime.now()
        }
        self.historique.append(copy.deepcopy(ancienne_version))

    def afficher_historique(self):
        if not self.historique:
            print("Aucun historique disponible.")
            return
        print("\n=== Historique des modifications ===")
        for i, version in enumerate(self.historique, start=1):
            print(f"Version {i} : {version['description']}")
            print(f"Date : {version['date']}")

class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

class Tache(
    ValidationMixin,
    HistoriqueMixin,
    JournalisationMixin
):

    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.valider()

        HistoriqueMixin.__init__(self)
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, nouvelle_description):
        self.enregistrer_historique()
        self.description = nouvelle_description
        self.journaliser(
            f"Modification de la tâche '{self.titre}'"
        )

    def __str__(self):
        return (
            f"Tâche : {self.titre}\n"
            f"Description : {self.description}\n"
            f"Date de création : {self.date_creation}"
        )
        
if __name__ == "__main__":
    tache = Tache(
        "Projet Python",
        "Créer une application de gestion."
    )

    print("\n=== Informations initiales ===")
    print(tache)

    tache.mettre_a_jour(
        "Ajouter une interface graphique."
    )

    tache.mettre_a_jour(
        "Ajouter une base de données."
    )

    print("\n=== Informations finales ===")
    print(tache)

    tache.afficher_historique()
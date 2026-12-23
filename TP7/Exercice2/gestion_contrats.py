import json
import csv
from datetime import datetime
from dataclasses import dataclass

class Serializable:
    def to_json(self):
        donnees = {
            key: value
            for key, value in self.__dict__.items()
            if key != "historique"
        }
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        donnees.pop("date_creation", None)
        return cls(**donnees)

class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        etat = {
            key: value
            for key, value in self.__dict__.items()
            if key != "historique"
        }
        self.historique.append({
            "date": datetime.now().isoformat(),
            "etat": etat.copy()
        })

class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

class Horodatable:
    def horodater(self):
        return datetime.now().isoformat()

class ExportableCSV:
    def to_csv(self, chemin):
        donnees = {
            key: value
            for key, value in self.__dict__.items()
            if key != "historique"
        }
        with open(chemin, "w", newline="", encoding="utf-8") as fichier:
            writer = csv.DictWriter(
                fichier,
                fieldnames=donnees.keys()
            )
            writer.writeheader()
            writer.writerow(donnees)

class Contrat(
    Serializable,
    Historisable,
    Journalisable,
    Horodatable,
    ExportableCSV
):

    def __init__(self, id, description):
        self.id = id
        self.description = description
        self.date_creation = self.horodater()
        Historisable.__init__(self)

    def modifier(self, nouvelle_desc):
        self.enregistrer_etat()
        self.journaliser(
            f"Modification du contrat {self.id}"
        )
        self.description = nouvelle_desc

class Commande(
    Serializable,
    Historisable,
    Journalisable,
    Horodatable,
    ExportableCSV
):

    def __init__(self, id, montant):
        self.id = id
        self.montant = montant
        self.date_creation = self.horodater()
        Historisable.__init__(self)

    def modifier_montant(self, nouveau_montant):
        self.enregistrer_etat()

        self.journaliser(
            f"Modification de la commande {self.id}"
        )
        self.montant = nouveau_montant

class Client(
    Serializable,
    Historisable,
    Journalisable,
    Horodatable,
    ExportableCSV
):

    def __init__(self, id, nom):
        self.id = id
        self.nom = nom
        self.date_creation = self.horodater()
        Historisable.__init__(self)

    def modifier_nom(self, nouveau_nom):
        self.enregistrer_etat()
        self.journaliser(
            f"Modification du client {self.id}"
        )
        self.nom = nouveau_nom

if __name__ == "__main__":
    print("=== CONTRAT ===")

    contrat = Contrat(1, "Initial")
    contrat.modifier("Révisé")

    print("JSON :", contrat.to_json())

    print("\n=== HISTORIQUE ===")
    for operation in contrat.historique:
        print(operation)

    print("\n=== EXPORT CSV ===")
    contrat.to_csv("contrat.csv")
    print("Fichier contrat.csv créé.")

    print("\n=== COMMANDE ===")
    commande = Commande(101, 500)
    commande.modifier_montant(750)
    print(commande.to_json())

    print("\n=== CLIENT ===")
    client = Client(1, "Kamal")
    client.modifier_nom("Ahmed")
    print(client.to_json())

    print("\n=== RECONSTRUCTION JSON ===")
    contrat_restaure = Contrat.from_json(
        contrat.to_json()
    )
    print(contrat_restaure.to_json())
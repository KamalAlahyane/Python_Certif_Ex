from datetime import datetime
from abc import ABC, abstractmethod
import json

class Horodatable:
    def horodatage(self):
        date = datetime.now()
        print(f"[LOG] Action à {date}")

class Validable:
    def valider(self):
        if not self.titre:
            raise ValueError("Titre manquant")
        if not self.contenu:
            raise ValueError("Contenu manquant")
        print("Validation OK")

class Serializable:
    def to_json(self):
        donnees = {
            "titre": self.titre,
            "contenu": self.contenu
        }
        return json.dumps(donnees, ensure_ascii=False)

class Historisable:
    def __init__(self):
        self.historique = []
    def ajouter_action(self, action):
        date = datetime.now()
        self.historique.append({
            "action": action,
            "date": str(date)
        })
    def afficher_historique(self):
        for element in self.historique:
            print(element)

class DocumentBase(ABC):
    @abstractmethod
    def sauvegarder(self):
        pass

class Document(
    DocumentBase,
    Horodatable,
    Validable,
    Serializable,
    Historisable
):

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

        Historisable.__init__(self)

    def sauvegarder(self):
        self.valider()
        self.horodatage()
        self.ajouter_action("Document sauvegardé")
        print(f"Document '{self.titre}' sauvegardé.")

if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")

    print("=== Sauvegarde ===")
    doc.sauvegarder()

    print("\n=== Conversion JSON ===")
    print(doc.to_json())

    print("\n=== Historique ===")
    doc.afficher_historique()
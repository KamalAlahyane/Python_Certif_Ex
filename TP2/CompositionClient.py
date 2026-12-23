from datetime import datetime


class CompteBancaire:

    compteur = 0

    def __init__(self, solde_initial=0.0):
        CompteBancaire.compteur += 1
        self.identifiant = CompteBancaire.compteur
        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(
                f"{datetime.now()} - Dépôt : +{montant} €"
            )
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(
                f"{datetime.now()} - Retrait : -{montant} €"
            )
        else:
            print("Fonds insuffisants ou montant invalide.")

    def get_solde(self):
        return self.__solde

    def afficher_operations(self):
        print(f"Historique du compte {self.identifiant} :")
        for operation in self._operations:
            print(operation)


class Client:

    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher(self):
        print(f"Client : {self.nom}")

        for compte in self.comptes:
            print(f"Compte N° {compte.identifiant}")
            print(f"Solde : {compte.get_solde()} €")

    def afficher_releves(self):
        for compte in self.comptes:
            compte.afficher_operations()


if __name__ == "__main__":

    cli = Client("Kamal")

    compte1 = CompteBancaire()
    compte2 = CompteBancaire(500)

    cli.ajouter_compte(compte1)
    cli.ajouter_compte(compte2)

    compte1.deposer(300)
    compte1.retirer(50)

    compte2.deposer(200)

    cli.afficher()

    print("\n--- Relevé des opérations ---")
    cli.afficher_releves()
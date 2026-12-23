class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError("Solde initial invalide.")

        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Dépôt : +{montant} €")
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} €")
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    def afficher_operations(self):
        for operation in self._operations:
            print(operation)

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux_interet=0.03):
        super().__init__(titulaire, solde_initial)
        self.taux_interet = taux_interet

    def calculer_interet(self):
        interet = self.solde * self.taux_interet
        self.deposer(interet)
        return interet


if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)

    compte.deposer(200)
    compte.retirer(150)

    print(compte)
    print("Solde accessible (lecture) :", compte.solde)

    compte.afficher_operations()
    
    # Compte épargne
    epargne = CompteEpargne("Ahmed", 5000, 0.05)
    print("\n", epargne)

    interet = epargne.calculer_interet()
    print("Intérêt annuel :", interet, "€")
    print("Nouveau solde :", epargne.solde, "€")
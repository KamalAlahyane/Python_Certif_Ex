from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")

        self._montant = montant

    @abstractmethod
    def payer(self):
        pass

class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)

        if not numero.isdigit() or len(numero) != 16:
            raise ValueError("Numéro de carte invalide.")

        if not cvv.isdigit() or len(cvv) != 3:
            raise ValueError("CVV invalide.")

        self.numero = numero
        self.cvv = cvv

    def payer(self):
        return f"Paiement par Carte Bancaire de {self._montant} € confirmé."

class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Email invalide.")

        self.email = email
        self.token = token

    def payer(self):
        return f"Paiement par PayPal de {self._montant} € confirmé."

class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self):
        return f"Paiement Crypto de {self._montant} € via {self.reseau} confirmé."

def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())

if __name__ == "__main__":
    paiements = [
        CarteBancaire(100, "1234567890123456", "123"),
        CarteBancaire(250, "9876543210987654", "456"),

        PayPal(150, "client1@gmail.com", "TOKEN123"),
        PayPal(300, "client2@gmail.com", "TOKEN456"),

        Crypto(500, "WALLET001", "BTC"),
        Crypto(750, "WALLET002", "ETH")
    ]
    traiter_paiements(paiements)
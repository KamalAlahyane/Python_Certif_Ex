from models import Produit, Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO

def menu():
    print("\n===== GESTION DE LA BOUTIQUE =====")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Modifier le prix d'un produit")
    print("4. Ajouter un client")
    print("5. Lister les clients")
    print("6. Rechercher un client par email")
    print("0. Quitter")

def main():
    print("===== CHOIX DE LA BASE DE DONNEES =====")
    print("1. SQLite")
    print("2. MySQL")

    choix = input("Votre choix : ")
    try:
        if choix == "1":
            dao = SQLiteDAO()
            print("Connexion SQLite réussie.")
        elif choix == "2":
            dao = MySQLDAO()
            print("Connexion MySQL réussie.")
        else:
            print("Choix invalide.")
            return
        while True:
            menu()
            choix = input("Votre choix : ")
            try:
                if choix == "1":
                    nom = input("Nom du produit : ")
                    prix = float(input("Prix du produit : "))
                    produit = Produit(None, nom, prix)
                    dao.ajouter_produit(produit)
                elif choix == "2":
                    produits = dao.lister_produits()
                    if not produits:
                        print("Aucun produit trouvé.")
                    else:
                        for produit in produits:
                            print(produit)
                elif choix == "3":
                    id = int(input("ID du produit : "))
                    prix = float(input("Nouveau prix : "))
                    if prix < 0:
                        print("Le prix ne peut pas être négatif.")
                    else:
                        dao.modifier_prix_produit(id, prix)
                elif choix == "4":
                    nom = input("Nom du client : ")
                    email = input("Email du client : ")
                    client = Client(None, nom, email)
                    dao.ajouter_client(client)
                elif choix == "5":
                    clients = dao.lister_clients()
                    if not clients:
                        print("Aucun client trouvé.")
                    else:
                        for client in clients:
                            print(client)
                elif choix == "6":
                    email = input("Email à rechercher : ")
                    client = dao.rechercher_client_par_email(email)
                    if client:
                        print("Client trouvé :")
                        print(client)
                    else:
                        print("Client introuvable.")
                elif choix == "0":
                    print("Fermeture du programme.")
                    break
                else:
                    print("Choix invalide.")
            except ValueError:
                print("Erreur : veuillez saisir une valeur numérique valide.")
            except Exception as e:
                print("Erreur lors de l'opération :", e)
    except Exception as e:
        print("Impossible de se connecter à la base de données :", e)

if __name__ == "__main__":
    main()
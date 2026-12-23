import mysql.connector
from contextlib import contextmanager
from models import Produit, Client

class MySQLDAO:
    def __init__(self, host="localhost", user="root",
                 password="Kml.13.Alh",
                 database="boutique"):

        self.config = {
            "host": host,
            "user": user,
            "password": password
        }
        conn = mysql.connector.connect(**self.config)
        cursor = conn.cursor()
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {database}"
        )
        cursor.close()
        conn.close()
        self.config["database"] = database
        self.creer_tables()

    @contextmanager
    def connexion(self):
        conn = mysql.connector.connect(**self.config)
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def creer_tables(self):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    prix DECIMAL(10,2) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    email VARCHAR(150) NOT NULL UNIQUE
                )
            """)
            cursor.close()

    def ajouter_produit(self, produit):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )
            produit.id = cursor.lastrowid
            cursor.close()
            print("Produit ajouté avec succès.")

    def lister_produits(self):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM produits")
            lignes = cursor.fetchall()
            cursor.close()
            return [
                Produit(id, nom, float(prix))
                for id, nom, prix in lignes
            ]

    def modifier_prix_produit(self, id, nouveau_prix):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (nouveau_prix, id)
            )
            if cursor.rowcount == 0:
                print("Produit introuvable.")
            else:
                print("Prix modifié avec succès.")
            cursor.close()

    def ajouter_client(self, client):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )
            client.id = cursor.lastrowid
            cursor.close()
            print("Client ajouté avec succès.")

    def lister_clients(self):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM clients")
            lignes = cursor.fetchall()
            cursor.close()
            return [
                Client(id, nom, email)
                for id, nom, email in lignes
            ]

    def rechercher_client_par_email(self, email):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM clients WHERE email = %s",
                (email,)
            )
            ligne = cursor.fetchone()
            cursor.close()
            if ligne:
                return Client(*ligne)
            return None
import sqlite3
from contextlib import contextmanager
from models import Produit, Client

class SQLiteDAO:
    def __init__(self, database="boutique.db"):
        self.database = database
        self.creer_tables()

    @contextmanager
    def connexion(self):
        conn = sqlite3.connect(self.database)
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
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prix REAL NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)

    def ajouter_produit(self, produit):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )
            produit.id = cursor.lastrowid
            print("Produit ajouté avec succès.")

    def lister_produits(self):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM produits")
            lignes = cursor.fetchall()

            return [
                Produit(id, nom, prix)
                for id, nom, prix in lignes
            ]

    def modifier_prix_produit(self, id, nouveau_prix):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (nouveau_prix, id)
            )
            if cursor.rowcount == 0:
                print("Produit introuvable.")
            else:
                print("Prix modifié avec succès.")

    def ajouter_client(self, client):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )
            client.id = cursor.lastrowid
            print("Client ajouté avec succès.")

    def lister_clients(self):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM clients")
            lignes = cursor.fetchall()

            return [
                Client(id, nom, email)
                for id, nom, email in lignes
            ]

    def rechercher_client_par_email(self, email):
        with self.connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM clients WHERE email = ?",
                (email,)
            )
            ligne = cursor.fetchone()
            if ligne:
                return Client(*ligne)
            return None
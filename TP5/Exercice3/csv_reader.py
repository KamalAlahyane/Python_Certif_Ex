import os
import csv

# Exceptions personnalisées
class CsvException(Exception):
    pass

class FichierIntrouvableException(CsvException):
    pass

class LigneInvalideException(CsvException):
    pass

class PrixNegatifException(CsvException):
    pass

def charger_csv(chemin):
    articles = []
    # Vérifier si le fichier existe
    if not os.path.isfile(chemin):
        raise FichierIntrouvableException(
            f"Le fichier '{chemin}' est introuvable."
        )
    with open(chemin, "r", encoding="utf-8") as fichier:
        lecteur = csv.reader(fichier, delimiter=";")
        # Ignorer la première ligne (en-tête)
        next(lecteur, None)
        for numero, ligne in enumerate(lecteur, start=2):
            # Ignorer les lignes vides
            if not ligne or all(colonne.strip() == "" for colonne in ligne):
                continue
            # Vérifier le nombre de colonnes
            if len(ligne) != 3:
                raise LigneInvalideException(
                    f"Ligne {numero} : exactement 3 colonnes sont requises."
                )
            identifiant, nom, prix = [col.strip() for col in ligne]
            # Vérifier les champs obligatoires
            if not identifiant or not nom:
                raise LigneInvalideException(
                    f"Ligne {numero} : ID et nom sont obligatoires."
                )
            # Vérifier que le prix est numérique
            try:
                prix = float(prix)
            except ValueError:
                raise LigneInvalideException(
                    f"Ligne {numero} : le prix doit être numérique."
                )
            # Vérifier que le prix est strictement positif
            if prix <= 0:
                raise PrixNegatifException(
                    f"Ligne {numero} : le prix doit être supérieur à zéro."
                )
            article = {
                "id": identifiant,
                "nom": nom,
                "prix": prix
            }
            articles.append(article)
    return articles
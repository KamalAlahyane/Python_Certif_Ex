import logging

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

# Configuration du fichier de journalisation
logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    chemin = "articles.csv"
    try:
        articles = charger_csv(chemin)
        print("Importation réussie !")
        print("\nListe des articles :")
        for article in articles:
            print(article)
    except FichierIntrouvableException as e:
        print("Erreur :", e)
        logging.error(e)
    except LigneInvalideException as e:
        print("Erreur :", e)
        logging.error(e)
    except PrixNegatifException as e:
        print("Erreur :", e)
        logging.error(e)
    except CsvException as e:
        print("Erreur CSV :", e)
        logging.error(e)

if __name__ == "__main__":
    main()
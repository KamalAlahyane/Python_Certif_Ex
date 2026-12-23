import csv
from datetime import datetime

class BatchProcessor:
    def __init__(self, fichier_csv, fichier_log="journal.log"):
        self.fichier_csv = fichier_csv
        self.fichier_log = fichier_log
        self.csv_file = None
        self.log_file = None
        self.reader = None

    def journaliser(self, message):
        # Écrire un message dans le journal.
        try:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.log_file.write(f"[{date}] {message}\n")
            self.log_file.flush()
        except OSError as e:
            raise OSError(f"Erreur d'écriture dans le journal : {e}")

    def __enter__(self):
        # Ouverture des deux fichiers
        try:
            self.csv_file = open(
                self.fichier_csv, "r", encoding="utf-8", newline=""
            )
            self.log_file = open(
                self.fichier_log, "a", encoding="utf-8"
            )
            self.reader = csv.reader(self.csv_file)
            self.journaliser("Début du traitement CSV")
            return self
        except (OSError, csv.Error) as e:
            # Fermer les fichiers déjà ouverts si une erreur survient.
            self.__exit__(None, None, None)
            raise RuntimeError(f"Erreur lors de l'ouverture : {e}") from e

    def traiter(self):
        try:
            for numero, ligne in enumerate(self.reader, start=1):
                if not ligne:
                    continue
                operation = ligne[0].strip()
                self.journaliser(
                    f"Début de l'opération {numero} : {operation}"
                )
                resultat = operation.upper()
                print(f"Opération {numero} : {resultat}")
                self.journaliser(
                    f"Fin de l'opération {numero} : {resultat}"
                )
        except (OSError, csv.Error) as e:
            self.journaliser(f"Erreur de lecture CSV : {e}")
            raise

    def __exit__(self, exc_type, exc_value, traceback):
        if self.log_file is not None:
            try:
                if exc_type:
                    self.journaliser(
                        f"Traitement interrompu : {exc_value}"
                    )
                else:
                    self.journaliser("Fin du traitement CSV")
            finally:
                self.log_file.close()
                print("Fichier journal.log fermé.")
        if self.csv_file is not None:
            self.csv_file.close()
            print("Fichier CSV fermé.")

        return False
    
if __name__ == "__main__":
    try:
        with BatchProcessor("operations.csv") as batch:
            batch.traiter()
    except (RuntimeError, OSError, csv.Error) as e:
        print(f"Erreur : {e}")
    print("Programme terminé.")
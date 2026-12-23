from datetime import datetime
from contextlib import ExitStack

class ConnectionManager:
    def __init__(self, service_name):
        self.service_name = service_name
        self.connected = False

    def __enter__(self):
        self.connected = True
        print(
            f"[{datetime.now()}] "
            f"Connexion à {self.service_name} établie."
        )
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connected = False
        print(
            f"[{datetime.now()}] "
            f"Déconnexion de {self.service_name}."
        )
        if exc_type:
            print(
                f"Erreur détectée : "
                f"{exc_type.__name__} — {exc_value}"
            )
        return False

class Logger:
    def __init__(self, chemin="log.txt"):
        self.chemin = chemin
        self.fichier = None

    def __enter__(self):
        self.fichier = open(
            self.chemin,
            "a",
            encoding="utf-8"
        )
        print("[LOG] Fichier de journal ouvert.")
        return self
    
    def ecrire(self, message):
        timestamp = datetime.now()
        self.fichier.write(
            f"[{timestamp}] {message}\n"
        )
        self.fichier.flush()

    def __exit__(self, exc_type, exc_value, traceback):
        self.fichier.close()
        print("[LOG] Fichier de journal fermé.")
        return False

def simuler_erreur():
    try:
        with ExitStack() as stack:
            logger = stack.enter_context(Logger())
            conn = stack.enter_context(
                ConnectionManager("Base Y")
            )
            logger.ecrire(
                f"Connexion à {conn.service_name} effectuée."
            )
            print("Exécution du traitement...")
            raise RuntimeError("Erreur de traitement")
    except RuntimeError as erreur:
        print(f"Exception capturée : {erreur}")

if __name__ == "__main__":
    print("\n========== PARTIE 1 ==========")
    with ConnectionManager("Serveur X") as conn:
        print("Traitement en cours sur", conn.service_name)

    print("\n========== PARTIE 2 ==========")
    with ExitStack() as stack:
        logger = stack.enter_context(Logger())
        conn = stack.enter_context(
            ConnectionManager("Serveur X")
        )
        logger.ecrire(
            f"Tâche effectuée sur {conn.service_name}"
        )
        print("Tâche effectuée avec succès.")
    print("\n========== PARTIE 3 ==========")
    simuler_erreur()
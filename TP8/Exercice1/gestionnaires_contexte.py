from pathlib import Path
from contextlib import contextmanager, ExitStack
from datetime import datetime

class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w", encoding="utf-8")
        print("[LOG] Ouverture du fichier temporaire")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        print("[LOG] Fermeture du fichier temporaire")
        if self.filepath.exists():
            self.filepath.unlink()
            print("[LOG] Suppression du fichier temporaire")
        return False

@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w", encoding="utf-8")
    print("[LOG] Ouverture du fichier avec contextmanager")
    try:
        yield f
    finally:
        f.close()
        print("[LOG] Fermeture du fichier")
        if path.exists():
            path.unlink()
            print("[LOG] Suppression du fichier")

def gerer_plusieurs_fichiers():
    paths = ["a.txt", "b.txt", "c.txt"]
    with ExitStack() as stack:
        files = [
            stack.enter_context(
                open(p, "w", encoding="utf-8")
            )
            for p in paths
        ]
        for f in files:
            f.write("test\n")
        print("[LOG] Tous les fichiers sont ouverts")
    print("[LOG] Tous les fichiers sont fermés")

if __name__ == "__main__":
    print("\n========== PARTIE 1 ==========")
    with TempFileWriter() as f:
        f.write("Contenu temporaire\n")
    print("\n========== PARTIE 2 ==========")
    with temp_file() as f:
        f.write("Autre test\n")
    print("\n========== PARTIE 3 ==========")
    gerer_plusieurs_fichiers()
# tools.py
"""Les fonctions exposées par le serveur MCP.

Ce sont de simples fonctions Python. server.py les "branche" sur MCP
avec quelques lignes de glue par-dessus.
"""

from pathlib import Path
from datetime import datetime


# --- Outil 1 : info système (taille d'un dossier) ----------------------

def get_disk_usage(path: str) -> str:
    """Calcule la taille totale d'un dossier (en Mo)."""
    p = Path(path).expanduser()
    if not p.exists():
        return f"Erreur : le chemin {path} n'existe pas."
    if not p.is_dir():
        return f"Erreur : {path} n'est pas un dossier."
    total_bytes = sum(
        f.stat().st_size
        for f in p.rglob("*")
        if f.is_file()
    )
    return f"{path} pèse {total_bytes / 1024 / 1024:.1f} Mo"


# --- Outil 2 : personnel (recherche dans un dossier de travail) --------

def search_my_files(directory: str, keyword: str) -> str:
    """Cherche, dans un dossier, les fichiers dont le nom contient un
    mot-clé. Renvoie nom, taille et date de modification (20 max)."""
    base = Path(directory).expanduser()
    if not base.is_dir():
        return f"Erreur : {directory} n'est pas un dossier."

    matches = [
        f for f in base.rglob("*")
        if f.is_file() and keyword.lower() in f.name.lower()
    ]
    if not matches:
        return f"Aucun fichier contenant « {keyword} » dans {directory}."

    lines = []
    for f in matches[:20]:
        size_kb = f.stat().st_size / 1024
        modif = datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        lines.append(f"- {f.name} ({size_kb:.0f} Ko, modifié le {modif})")

    header = f"{len(matches)} fichier(s) trouvé(s) (20 max affichés) :"
    return header + "\n" + "\n".join(lines)

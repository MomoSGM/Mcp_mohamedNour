# server.py
"""Serveur MCP minimal avec FastMCP (interface simplifiée du SDK `mcp`).

Chaque fonction décorée par @mcp.tool() devient un outil exposé au client
(Claude Desktop, Cursor...). FastMCP génère automatiquement le schéma JSON
à partir de la signature et de la docstring : pas de boilerplate à écrire.
"""

from mcp.server.fastmcp import FastMCP

from tools import get_disk_usage, search_my_files

mcp = FastMCP("mon-serveur-mcp")


@mcp.tool()
def disk_usage(path: str) -> str:
    """Calcule la taille totale d'un dossier en mégaoctets.

    Args:
        path: chemin local du dossier, ex: ~/Downloads
    """
    return get_disk_usage(path)


@mcp.tool()
def find_files(directory: str, keyword: str) -> str:
    """Cherche dans un dossier les fichiers dont le nom contient un mot-clé.

    Args:
        directory: dossier où chercher, ex: ~/Documents
        keyword: mot à trouver dans les noms de fichiers, ex: rapport
    """
    return search_my_files(directory, keyword)


if __name__ == "__main__":
    # Transport stdio par défaut : c'est ce qu'attend Claude Desktop / Cursor
    mcp.run()

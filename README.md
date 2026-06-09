# mon_serveur_mcp

Serveur MCP local exposant deux outils :

- `disk_usage(path)` — taille totale d'un dossier (info système)
- `find_files(directory, keyword)` — recherche de fichiers par mot-clé (outil personnel)

## Installation (macOS)

```bash
cd mon_serveur_mcp
python3 -m venv .venv
source .venv/bin/activate
pip install mcp
```

## Vérifier que le serveur démarre

```bash
python server.py
```

(Le serveur attend des messages sur l'entrée standard : il semble "ne rien
faire", c'est normal. Aucune erreur = démarrage OK. Ctrl+C pour quitter.)

## Brancher dans Claude Desktop

Éditer le fichier :
`~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "mon-serveur": {
      "command": "/CHEMIN/ABSOLU/mon_serveur_mcp/.venv/bin/python",
      "args": ["/CHEMIN/ABSOLU/mon_serveur_mcp/server.py"]
    }
  }
}
```

IMPORTANT : `command` doit pointer vers le **python du venv** (où `mcp`
est installé), pas vers un `python` générique — sinon Claude Desktop ne
trouvera pas le module `mcp`.

Puis quitter complètement Claude Desktop (Cmd+Q) et le relancer.

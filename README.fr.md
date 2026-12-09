# MCPHub Integrations

Catalogue communautaire d'intégrations facultatives pour [MCPHub officiel](https://github.com/samanhappy/mcphub). Chaque connecteur peut évoluer indépendamment. Le [fork du cœur](https://github.com/Estcool9/mcphub) est réservé aux correctifs moteur et aux contributions amont. L'image officielle reste le choix par défaut.

**État : développement, pas encore une distribution stable.** Le planificateur fonctionne hors ligne. L'installation de GitHub crée uniquement une entrée privée et désactivée; l'authentification et l'activation restent explicites. Google Workspace et Overleaf ont des procédures dédiées.

## Installation native (sans script)

Dans MCPHub, ouvre **Market → Registry (Official)** et cherche `io.github.github/github-mcp-server`, `io.github.mhmdaskari/overleaf-web-mcp` ou `io.github.taylorwilsdon/workspace-mcp`. [Guide détaillé et limites](docs/marketplace.md).

Pour GitHub : [télécharger le modèle JSON](templates/github-personal.json), puis **Groups → Import template**. Le serveur est privé et désactivé ; configure OAuth personnel puis active-le. Google et Overleaf multi-utilisateurs gardent leurs procédures séparées. Aucun fork n'est nécessaire pour installer les connecteurs personnels du Registry. La [connexion automatique à Overleaf auto-hébergé](integrations/overleaf/README.md) utilise en revanche le fork communautaire compatible.

## CLI facultative

```sh
git clone https://github.com/Estcool9/mcphub-integrations.git
cd mcphub-integrations
python3 scripts/catalog.py validate
python3 scripts/catalog.py list
python3 scripts/catalog.py plan github
python3 scripts/catalog.py plan google-workspace
python3 scripts/catalog.py plan overleaf
python3 -m unittest discover -s tests -v
```

- [Installation](docs/installation.md), [architecture](docs/architecture.md), [authentification](docs/authentication.md), [maintenance](docs/maintenance.md).
- [Google Workspace](integrations/google-workspace/README.md), [Overleaf](integrations/overleaf/README.md), [GitHub](integrations/github/README.md).
- [Guide des agents](AGENTS.md), [feuille de route](ROADMAP.md), [compatibilité](docs/compatibility.md) et [sécurité](SECURITY.md).

Ne jamais publier de configuration réelle, de cookies, de jetons, d'adresse d'infrastructure privée ni de sauvegarde. Aucun accès au socket Docker n'est requis par le Hub. Les comptes OAuth sont personnels. Chaque composant amont conserve sa licence.

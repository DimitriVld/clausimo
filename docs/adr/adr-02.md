# ADR 002 : séparer les variables d'environnement par rôle

Contexte : Clausimo a plusieurs boîtes (base de données, API, puis le front)
qui n'ont pas besoin des mêmes secrets. Le projet doit être mis en ligne :
la configuration doit marcher pareil en local et en production.

Décision : deux fichiers en local, chacun avec un seul rôle.
- `.env` à la racine : lu par Docker Compose pour remplir les `${...}`
  du `docker-compose.yml` (utilisateur et mot de passe de la base).
- `backend/.env` : envoyé dans la boîte de l'API via `env_file`
  (clé Anthropic).
Le code Python lit seulement des variables d'environnement, jamais un
fichier `.env`. Les `.env.example` sont commités, les `.env` jamais.

En une phrase : un fichier par rôle plutôt qu'un seul `.env` partagé,
parce que chaque boîte ne doit recevoir que ses propres secrets, en
acceptant d'avoir deux fichiers à tenir à jour en local.

Plus :
- Chaque boîte ne reçoit que ce dont elle a besoin : Postgres ne voit
  jamais la clé Anthropic (principe du moindre privilège).
- Le passage en production est direct : l'hébergeur fournit les mêmes
  variables par service, et le code ne change pas.
- Un nouveau venu sait quoi remplir grâce aux `.env.example`.

Moins :
- Deux fichiers `.env` à créer et à garder cohérents en local.
- En local, le gain de sécurité est faible : la vraie protection
  compte en production.
ADR 001 : une seule API plutôt que plusieurs services
Contexte : je suis seul sur le projet, avec une fonctionnalité principale.
Décision : une seule API FastAPI, rangée en couches.
Plus : un seul service à déployer, à tester et à surveiller.
Moins : En cas de panne de l'API, l'ensemble du projet sera impacté.
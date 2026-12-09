ADR 003 : Un .env par service et un pour le docker
Contexte : je suis découvre docker sur un projet que je souhaite mettre en ligne
Décision : Un .env spécial pour le docker en pensant à la mise en production.
Plus : ça limite les risques de hack en production.
Moins : il va falloir gérer chaque .env.
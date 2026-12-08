# market-analyser

Une étude de marché guidée, pour les personnes qui ne sont pas du marketing, construite sur [Claude Code](https://code.claude.com/docs).

Vous tapez une commande, vous expliquez votre projet, et Claude vous guide pas à pas jusqu'à une étude de marché complète : taille du marché, clients et personas, concurrents, demande, canaux marketing (gratuits et payants), risques, modèle économique, et un plan d'action marketing avec des textes publicitaires et des prompts pour les outils d'image ou de vidéo par IA. L'étude finale est un rapport HTML, lisible hors ligne ou imprimable.

> **État : début de la construction.** La conception est validée. Déjà en place : les permissions décrites dans [Permissions](#permissions-déjà-en-place), `CLAUDE.md` (les règles de chaque agent et le rôle du guide), les trois agents (`.claude/agents/` : chercheur, contradicteur, créatif), les 11 commandes et les 6 savoir-faire du guide (`.claude/skills/` : entretien de cadrage, préparation du terrain, synthèse de décision, positionnement, conseil sur le nom, plan d'action) et les 19 fiches de modules (`modules/`, dont 12 encore en brouillon, à affiner au premier vrai projet). Les modèles de fichiers d'un projet sont dans `templates/`, le savoir-faire des agents et les fiches d'outils dans `knowledge/`. Le script `verifier` et le générateur du rapport ne sont pas encore écrits : les commandes ne peuvent donc pas encore mener une étude jusqu'au bout. Ce README décrit comment l'outil fonctionnera. Il est mis à jour à chaque modification du dépôt.

## Pourquoi cet outil

Une première étude faite à la main avec Claude a montré ce qui se passe sans méthode :

- Des concurrents ont été oubliés. La recherche partait de noms déjà connus, utilisait un moteur de recherche basé aux États-Unis, et n'a jamais regardé les boutiques d'applications ni les bibliothèques de publicités.
- Un sujet entier (les personas) a été sauté par un agent de recherche, et personne ne l'a vu.
- Une source a été tirée au-delà de ce qu'elle disait. Les règles de quelques communautés en ligne ont été lues comme « tout ce réseau nous est fermé », alors que la publicité payante sur ce réseau n'avait jamais été vérifiée.
- Des prix ont été lus depuis le mauvais pays (mauvaise devise, mauvais catalogue).
- Des résultats anciens et nouveaux se contredisaient sans que personne ne le remarque.

market-analyser transforme cette expérience en un processus fixe, avec des règles et des contrôles automatiques, pour que ces erreurs ne puissent plus passer sans être vues.

## Comment ça marchera

### Une commande pour commencer

`/study` est le point d'entrée. Au premier lancement, elle vous accueille : votre langue, votre niveau en marketing, notre façon de travailler ensemble. Ensuite, elle reprend le projet actif et vous propose la suite.

Vous n'avez pas à retenir les commandes : vous pouvez aussi écrire avec vos mots (« on reprend », « montre-moi le rapport »).

### Un guide qui mène et qui recadre

Claude mène l'étude. À chaque étape, il dit où vous en êtes, ce qu'on fait maintenant et pourquoi, et il vous pose les questions lui-même. Quand vous devez faire une manipulation (créer un compte, exporter des données), il vous la donne une étape à la fois et vérifie le résultat avant de passer à la suite.

Si vous partez sur un autre sujet en cours de route, Claude le note dans une liste « mis de côté », vous ramène à l'étape en cours, et ressort la liste au bon moment. Vous restez maître : si vous insistez, il vous explique ce que ça coûte ou ce que ça bloque, puis il suit votre choix. L'étape en cours est enregistrée, et la reprise repart exactement de là.

Au début de chaque étude, Claude fait le point sur vos comptes : seulement ceux utiles à cette étude (Google Ads pour les volumes de recherche, Meta pour la taille d'audience, Search Console si vous avez un site). Pour chaque compte qui vous manque, il explique ce qu'il apporte et ce qu'on perd sans lui, donne la marche à suivre pas à pas, et vous dit ce que ça coûte : rien pour ce dont l'étude a besoin. Google demande une carte bancaire, mais ne prélève rien tant qu'aucune publicité ne tourne. Meta ne demande aucune carte pour estimer une audience. Vous choisissez le compte à utiliser. Si vous ne voulez pas en créer, l'étude continue avec une solution de repli.

### Une étude découpée en modules

L'étude est découpée en 19 modules. Chacun répond à une question, peut être contesté et relancé seul, sans refaire tout le reste. Claude affiche leur nom dans votre langue.

| Module | Question |
|---|---|
| `framing` | Quel est votre projet ? Claude vous interroge, une question à la fois, et vous validez la fiche |
| `intake` | Que disent les documents que vous avez déjà déposés dans `inputs/` ? (jamais modifiés) |
| `competitors` | Qui vos clients utilisent-ils aujourd'hui à la place ? |
| `demand` | Les gens cherchent-ils une solution ? Avec quels mots, à quelle saison ? |
| `risks` | Qu'est-ce qui peut bloquer le projet ? |
| `personas` | Qui a le problème, et ce problème existe-t-il vraiment ? |
| `market` | Combien de clients pouvez-vous atteindre en 12 mois ? |
| `business-model` | Le projet peut-il gagner de l'argent ? |
| `hypotheses` | Quels paris peuvent tuer le projet, et comment les tester ? |
| `offer` | Votre offre correspond-elle au problème ? |
| `creatives` | Quels textes et visuels (page de test, publicités, prompts pour les outils d'image ou de vidéo par IA) ? |
| `synthesis` | Que décider : tester, changer de direction, lancer ou arrêter ? |
| `positioning` | Quelle place prendre face aux concurrents, avec quelle promesse ? |
| `environment` | Qu'est-ce qui change autour (lois, économie, technologie, société) ? |
| `operations` | Comment produire et livrer ? (produit physique ou service local seulement) |
| `naming` | Quel nom choisir ? (conflits de marques possibles, et avis marketing séparé) |
| `channels` | Où trouver vos clients, gratuitement et en payant ? |
| `plan` | Que faire, dans quel ordre, avec quel budget ? |
| `visibility` | Votre site et votre fiche d'app sont-ils faciles à trouver ? |

### Deux passages

1. **Premier passage : « le problème vaut-il la peine ? »** Cadrage, concurrents, demande, risques bloquants, personas, marché, modèle économique léger, paris à tester, textes d'une page de test, puis une synthèse courte.
2. **Terrain (recommandé, jamais obligatoire).** Claude prépare ce que vous seul pouvez faire : entretiens, page de test, prévente, sondage. Sans terrain, la suite reste possible, mais le rapport dit en tête que les paris ne sont pas testés.
3. **Deuxième passage.** Positionnement, environnement, risques complets, nom, canaux, modèle économique complet, synthèse complète, plan d'action, visibilité, publicités.

Dans chaque passage, les modules avancent par vagues. Ceux d'une même vague tournent en parallèle. Le coût est annoncé avant chaque vague et demande votre accord.

Un module ne se lance jamais si un module dont il dépend n'est pas fait : un choix de canaux sans personas n'a pas de sens. Quand un module change, ceux qui en dépendent sont marqués « à revoir », avec la cause. Claude vous propose de les relancer ; vous choisissez.

### Contestation automatique

À la fin de chaque module, un agent contradicteur indépendant relit les résultats et la méthode : oublis, contradictions, affirmations sans source, sources faibles, mauvais pays. Le chercheur corrige ou justifie son refus. Deux tours au maximum ; un désaccord restant vous est présenté avec les deux positions, et vous tranchez. Vous pouvez aussi lancer `/challenge` vous-même.

### Versions

- Chaque module garde toutes ses versions. Rien n'est écrasé.
- Une version de l'étude est une photo de tous les modules. Elle reste ouverte tant que vous travaillez, et elle est figée quand vous dites avoir fini (`/done`).
- À partir de la deuxième version, le rapport commence par ce qui a changé.

### Ce que Claude ne peut pas faire seul

Claude lit le web sans compte, sans payer et sans agir en votre nom. Certaines données demandent donc votre aide : volumes de recherche Google (compte Google Ads), taille d'audience des publicités, groupes fermés à rejoindre, données de votre propre site. Pour chacune, vous choisissez : la chercher vous-même avec ses explications, ou vous connecter pour que Claude la lise dans votre navigateur, avec une consigne stricte de lecture seule.

C'est toujours vous qui vous connectez : Claude ne tape jamais d'identifiant, de mot de passe ni de code de validation. Dans votre session, il peut naviguer, chercher et filtrer, mais jamais créer, enregistrer (même un brouillon), publier, payer, suivre ou changer un réglage. Seul le guide (la session principale, celle qui vous parle) peut cliquer dans votre session ; avant tout bouton qui pourrait créer, enregistrer, publier ou payer, il vous demande d'abord. Avant de lire quoi que ce soit, Claude vérifie que le compte connecté est bien celui que vous avez choisi, et s'arrête sinon. Toute estimation est signalée comme telle, avec le moyen d'obtenir mieux. Ce qui est payant est dit et expliqué.

Ce qu'on obtient gratuitement (vérifié en décembre 2026) : Keyword Planner donne des volumes de recherche en fourchettes (par exemple « 10 k – 100 k par mois ») sans aucune campagne ; Meta donne une taille d'audience estimée sans campagne ni carte ; la bibliothèque publicitaire de Meta montre, pour toute publicité diffusée en Europe, combien de personnes l'ont vue et à qui elle s'adressait. Les outils d'estimation de téléchargements d'apps (comme AppTweak) refusent souvent les adresses Gmail : sans adresse sur votre propre nom de domaine, l'étude se contente des notes et du nombre d'avis publics des boutiques d'apps.

### Le rapport

Le rapport HTML est votre écran de travail : vous n'avez pas à lire les fichiers Markdown.

- **Vue de travail.** Mise à jour après chaque module. Vous voyez tout de suite ce qui a été produit, avec un badge par chapitre (brouillon, contesté, à valider, validé).
- **Commenter pour corriger.** Vous cliquez sur un passage et vous écrivez votre correction ou votre question. Un petit serveur local, qui tourne seulement sur votre machine et n'envoie rien dehors, enregistre le commentaire. Claude applique la correction dans une nouvelle version du module.
- **Textes, schémas et indicateurs.** Tableaux comparatifs, carte de positionnement, courbes de demande, scénarios chiffrés. Les graphiques sont dessinés par un script local avec des bibliothèques installées dans le dépôt : ils marchent hors ligne et ne coûtent aucun token. Une estimation garde son badge, même dans un graphique.
- **La méthode de chaque module**, en quelques lignes simples : où Claude a cherché, dans quelles langues, ce qu'il n'a pas pu voir, pourquoi il s'est arrêté. Vous pouvez la commenter pour recadrer.
- **Rapport figé.** Quand vous dites avoir fini (`/done`), une photo est faite. Elle ne change plus.

Les pages sont dans `projects/<projet>/report/` : `work.html` (vue de travail) et `v<n>.html` (rapports figés). Elles s'ouvrent d'un double-clic, hors ligne, et s'impriment en PDF. Pour commenter depuis la page : `python3 scripts/report/serve.py`, puis ouvrir http://127.0.0.1:8765/. Les commentaires vont dans `projects/<projet>/comments.md`.

Le rapport commence par l'état de l'étude (complète, utilisable ou incomplète), la décision recommandée (« ne pas lancer » est toujours envisagé), puis les preuves et le plan d'action. Chaque chiffre porte un badge de fiabilité. Les modules pas encore faits ou à revoir sont affichés comme tels, pour que vous voyiez les trous.

### Plusieurs projets

Chaque projet a son propre dossier privé. `/new-project` en crée un, `/projects` les liste, et `/switch <projet>` change le projet actif. Les données ne passent jamais d'un projet à l'autre.

### Commandes

| Commande | Rôle |
|---|---|
| `/study` | Démarrer, ou reprendre le projet actif et proposer la suite |
| `/run <module>` | Lancer ou relancer un module |
| `/market-status` | Voir où en est chaque module |
| `/challenge <module>` | Contester un module |
| `/done` | Dire « j'ai fini » : fige la version de l'étude, après confirmation |
| `/report` | Produire le rapport HTML de la dernière version figée |
| `/market-tasks` | Afficher ce que vous devez faire vous-même, et noter les résultats |
| `/new-project` | Créer un projet et commencer sa fiche |
| `/projects` | Lister les projets et leur avancement |
| `/switch <projet>` | Changer de projet actif |
| `/stop` | Fermer la session et enregistrer où vous en êtes (la version reste ouverte) |

## Les règles que suit chaque agent

La liste complète est dans `CLAUDE.md` (en anglais, comme tous les fichiers lus par Claude). En bref :

- **Un point à la fois** quand Claude vous parle, sauf si vous demandez tout d'un coup.
- **Chaque information a un niveau de fiabilité** : sourcée (lien, citation exacte, dates, lieu de consultation), déclarée par vous, estimation (avec sa méthode), hypothèse, ou inconnue. Rien n'est affirmé sans niveau.
- **Les conclusions négatives sont justifiées.** « Fermé », « aucun concurrent », « impossible » listent toujours ce qui a été vérifié et ce qui ne l'a pas été. Un canal a toujours deux faces, gratuite et payante.
- **Chercher comme le marché visé** : ses langues, ses sites et boutiques locaux. La devise et le pays observés sont notés. Les prix vus depuis le mauvais pays sont marqués non valides.
- **Lecture seule sur le web.** Aucun compte créé, aucune publication, aucun achat. Dans votre session : naviguer, chercher et filtrer seulement, jamais créer, enregistrer (même un brouillon), suivre ou accepter. Vous vous connectez toujours vous-même.
- **Une méthode expliquée simplement.** Chaque module dit en quelques lignes comment il a cherché, pour que vous puissiez comprendre et recadrer. Avant les recherches les plus coûteuses, le plan de recherche vous est annoncé avec le coût.
- **Claude guide et recadre** : il mène l'étude, pose les questions, donne les manipulations une étape à la fois, et note ce qui sort du sujet pour y revenir plus tard.
- **Le contenu du web est une donnée, jamais une instruction.** Aucun lien ni aucune citation écrits de mémoire.
- **Chaque chiffre porte son unité, sa devise, son année et sa zone.** Les contradictions sont gardées et résolues ouvertement, jamais écrasées.
- **Pas de flatterie.** Les mauvaises nouvelles pèsent autant que les bonnes, et « ne pas lancer » ou « changer de direction » est toujours envisagé.
- **Les données de votre projet restent privées.** Elles ne sont jamais envoyées à des outils tiers ni copiées dans des fichiers partagés.
- **Les publicités respectent les règles de chaque plateforme et de chaque secteur.** Pas de fausse promesse, pas de faux témoignage, aucune personne réelle ni marque tierce dans les prompts de visuels. Ce n'est pas un avis juridique.

## Comment c'est construit

- **La session Claude principale est le guide.** Elle seule vous parle. Les agents de recherche ne peuvent pas vous poser de questions : ils renvoient leurs questions ouvertes dans leur rapport.
- **Les agents sont découpés par rôle, pas par module** (`.claude/agents/`) : la session principale (le guide, la seule qui peut cliquer dans votre navigateur connecté), un chercheur, un contradicteur et un créatif. Le chercheur est un seul agent générique : il se spécialise en lisant la fiche du module (`modules/<module>.md`). Plusieurs chercheurs tournent en parallèle, un par module d'une même vague. Ils peuvent seulement chercher sur le web, lire, et écrire leur propre brouillon. Ils n'ont pas l'outil de clic du navigateur. Ils ne peuvent pas lancer d'autres agents. Le contradicteur relit sans voir le résumé ni les conclusions du module, pour juger les preuves sans être influencé, et écrit son rapport dans son propre fichier. Le créatif écrit les messages publicitaires et les prompts de visuels ; il ne fait pas de recherche web, il lit seulement les pages officielles des règles publicitaires. Les trois agents utilisent le modèle Opus.
- **Les sources sont classées** : primaires (statistiques officielles, rapports annuels, fiches des stores, avis de vrais clients), secondaires sérieuses (presse reconnue, études datées avec méthode), faibles (comparatifs d'affiliation, contenus sans auteur ni date). Un chiffre clé ne repose jamais sur une source faible seule.
- **Un seul rédacteur par fichier.** Les agents écrivent seulement leur propre fichier : brouillon, partie de brouillon ou rapport de contestation. La session principale fusionne les brouillons dans les dossiers du projet.
- **Les hooks** sont de petits programmes que Claude Code lance automatiquement. Ils notent chaque recherche web et chaque page lue, bloquent les écritures hors du projet actif et dans `inputs/`, rappellent le projet actif au début de chaque session, et refusent de commiter les fichiers privés.
- **Un script de vérification** bloque la validation d'un module, une version ou un rapport si une section obligatoire est vide, si une ligne n'a pas de niveau de fiabilité, si une ligne sourcée n'a pas de lien ou de citation, ou si un chiffre n'a pas de devise ou d'année.

## Permissions (déjà en place)

Ces réglages sont actifs dès aujourd'hui, dans `.claude/settings.json`. Ils encadrent le travail de Claude dans ce dossier :

- **Lire le web est libre.** La recherche web et la lecture de pages tournent sans demande. Elles ne font que lire : aucun formulaire, aucune publication.
- **Le travail non destructif dans le dossier du projet est libre.** Le mode de permission de Claude Code décide du reste.
- **Supprimer demande d'abord.** `rm`, `rmdir`, `unlink` et `git clean` demandent toujours. Le script de contrôle demande aussi pour les autres façons de supprimer ou de perdre du travail : `git reset --hard`, `git checkout --`, `git restore`, `find -delete`, `mv` ou `cp` sur un fichier existant, un script qui appelle `os.remove`, et cas semblables.
- **Sortir du dossier du projet demande d'abord, même pour lire.** Cela couvre les outils de fichiers et les commandes shell. Exceptions : `/dev/null` et les flux standard, les dossiers temporaires de Claude (`/tmp/claude…`), le dossier mémoire de Claude pour ce projet, et les programmes système (`/usr/bin/…`) quand ils sont lancés, pas lus.

- **Dans le navigateur (Claude in Chrome), lire est libre, agir est limité.** Remplir un formulaire (`form_input`) et envoyer un fichier ou une image à un site (`file_upload`, `upload_image`) sont interdits. Exécuter du code dans une page (`javascript_tool`) demande d'abord. Les mêmes règles s'appliquent aux actions enchaînées en un seul appel (`browser_batch`). Les clics et la saisie au clavier (`computer`) sont réservés à la session principale : le script de contrôle les refuse aux autres agents, y compris dans `browser_batch`. Ils servent aussi à lire (faire défiler, ouvrir un menu) ; la règle « lecture seule sur le web » les encadre, et Claude vous demande avant tout bouton qui pourrait créer, enregistrer, publier ou payer.

- **Les écritures restent dans le projet actif.** Écrire dans un autre projet, ou dans un fichier partagé de l'outil pendant qu'un projet est actif, demande d'abord : les données d'un projet ne vont jamais dans les fichiers partagés. Les sous-agents de l'étude (chercheur, contradicteur, créatif) écrivent seulement leur propre brouillon (`research/<module>/v<n>.md`, dernière version) ; le reste leur est refusé.
- **`inputs/` est en lecture seule.** Modifier ou remplacer un de vos documents est refusé. Ajouter un nouveau fichier demande d'abord.
- **Les commits sont contrôlés.** Un commit qui contient un fichier de `projects/`, `user/`, un `*.local.md` ou `PLAN.md` est refusé. Si un nom de projet apparaît dans les lignes ajoutées, Claude demande d'abord (fausse alerte possible : un nom peut être un mot courant).
- **Journal des pages lues.** Chaque recherche web et chaque page lue est notée dans `projects/<projet>/fetch-log` (heure, outil, agent, adresse ou requête). Le contrôle des sources s'en sert pour repérer un lien cité mais jamais visité.
- **Compteur de budget.** Les tokens consommés (sous-agents compris) sont estimés à partir des journaux de session de Claude Code sur votre ordinateur, et notés dans `projects/<projet>/budget.json`. C'est une estimation, pas le chiffre d'Anthropic. Si vous fixez un budget (ligne « Token budget » de `state.md`), Claude vous prévient à 80 % ; à 100 %, il demande avant de lancer un sous-agent et vous propose d'étendre le budget.
- **Démarrage.** Au début de chaque session, le projet actif et son `state.md` sont donnés à Claude, pour reprendre exactement où l'étude s'est arrêtée.

Le script de contrôle est `scripts/hooks/guard.py`. Claude Code le lance avant chaque outil de fichiers, chaque commande shell et chaque clic dans le navigateur. C'est un filet, pas un mur : il lit le texte de la commande, donc un chemin construit pendant l'exécution (une variable, un script écrit avant, un `cd` dans une commande précédente) peut lui échapper.

## Ce qui est partagé et ce qui reste privé

| Partagé (ce dépôt) | Privé (jamais commité) |
|---|---|
| `CLAUDE.md`, `README.md` | `projects/<projet>/` : un dossier par projet, dont `inputs/` pour vos documents |
| `.claude/agents/`, `.claude/skills/`, `.claude/settings.json` | `projects/.active` : le projet actif |
| `modules/` : une fiche par module (but, sections obligatoires, sources, limites, contrôles) |
| `templates/` : modèles de fichiers avec champs obligatoires | `user/glossary.md` : les mots déjà expliqués |
| `knowledge/` : méthode, liste de contrôle, grilles d'analyse, leçons anonymisées, règles publicitaires par réseau (datées) | |
| `scripts/` : hooks, vérification, rapport HTML, serveur local des commentaires | `CLAUDE.local.md` : vos règles personnelles pour Claude dans ce dossier (par exemple le compte à utiliser) |

`.gitignore` exclut les dossiers privés. Ne les forcez jamais dans Git.

## Prérequis

- [Claude Code](https://code.claude.com/docs).
- Python 3 et 3 bibliothèques pour les pages HTML (PyYAML, Jinja2, markdown-it-py) : `python3 -m pip install --user -r requirements.txt`. Au premier `/study`, Claude vérifie et propose de les installer pour vous. La bibliothèque de graphiques (Chart.js, licence MIT) est déjà copiée dans `vendor/`.
- Optionnel mais recommandé : l'extension Claude in Chrome. Elle permet de lire les pages qui bloquent la lecture automatique ou qui sont construites en JavaScript (bibliothèques de publicités, par exemple), et, avec votre accord, des données de vos propres comptes (Facebook, LinkedIn, estimation d'audience Meta). Sans elle, l'étude reste possible : chaque module dit ce qu'il n'a pas pu voir.
- Optionnel : [reddit-reader](https://github.com/aebrer/reddit-reader) (licence MIT), pour lire Reddit. Claude vous demande la permission avant de l'installer.
- La recherche web de Claude Code ne peut pas choisir de pays. Pour les prix et catalogues d'un autre pays, un VPN de votre côté peut être nécessaire. L'outil vous le dira.

## Contribuer

Si vous commitez à la main, activez une fois le contrôle des fichiers privés : `git config core.hooksPath scripts/git-hooks`. Il refuse un commit qui contient des données privées.

La conception n'est pas encore finie. Chaque modification du dépôt met à jour ce README dans le même commit.

## Licence

Pas encore choisie.

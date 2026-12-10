# market-analyser

**De l'idée à la feuille de route : une étude de marché guidée pour votre projet d'entreprise.**

## Pourquoi cet outil

Vous avez une idée de projet : réparer des vélos à domicile, ouvrir une boutique en ligne, lancer une application, proposer un service à des entreprises. Avant d'y mettre du temps et de l'argent, quelques questions comptent :

- Des clients existent-ils vraiment, et où sont-ils ?
- Qui fait déjà la même chose, et à quel prix ?
- Combien vous restera-t-il vraiment en fin de mois, une fois toutes les charges payées ?
- Que faire d'abord, et dans quel ordre ?

market-analyser vous accompagne de l'idée jusqu'à une feuille de route, que vous soyez débutant ou déjà du métier. Des agents d'intelligence artificielle font les recherches, vous prenez les décisions.

## Ce que l'outil ne fait pas

- Il ne garantit pas le succès de votre projet. Il réduit les zones d'ombre avant que vous vous lanciez.
- Il ne remplace pas le terrain. Parler à de vrais clients reste la meilleure preuve, et l'outil vous aide à le préparer.
- Il ne donne pas de conseil juridique ou fiscal. Il vous signale les points à faire vérifier par un professionnel.

## Fonctionnalités

- **Étude de marché** : concurrents, demande, clients types, taille du marché et risques, pour votre zone.
- **Business model** : offre, prix, charges et revenu estimé, en trois scénarios (prudent, central, favorable).
- **Feuille de route** : une page de suivi du projet, avec les étapes, les prochaines actions et les chiffres clés.
- **Accompagnement pas à pas** : questions à choix multiples, avec la possibilité d'ajouter une précision. Les termes techniques sont expliqués.
- **Recherches sourcées** : chaque résultat indique ses sources.
- **Relecture contradictoire** : un second agent relit chaque résultat et signale ses points faibles.
- **Rapport complet** : sur demande, en fin d'étude.

## Comment ça marche

### Le parcours

L'étude se déroule en six étapes. Les étapes 2, 3 et 5 sont découpées en **modules** : un module est une recherche qui répond à une question précise. Les étapes 0 et 1 sont des questions, l'étape 4 des tests.

```mermaid
flowchart TD
    E0["0. Réglages<br/>une seule fois, pour tous vos projets"]
    E1["1. Cadrage du projet"]
    E2["2. Étude de marché"]
    E3["3. Business model"]
    D{"Votre décision"}
    E4["4. Test sur le terrain<br/>(facultatif)"]
    E5["5. Lancement"]
    STOP(["Arrêter"])

    E0 --> E1 --> E2 --> E3 --> D
    D -- "Tester" --> E4
    E4 --> D
    D -- "Lancer" --> E5
    D -- "Modifier le projet" --> E1
    D -- "Arrêter" --> STOP
```

| Étape | Ce qu'on y fait | Contenu |
|---|---|---|
| 0. Réglages | Vos préférences, communes à tous vos projets (`/setup`) | Questions : langue de travail, niveau en marketing, façon de recevoir les informations, explication des mots techniques |
| 1. Cadrage du projet | Décrire votre projet | Questions : idée, zone, clients visés, prix envisagé, temps disponible, budget |
| 2. Étude de marché | Comprendre le marché, sans rien supposer sur votre projet | Modules, dans l'ordre : 1. concurrents, 2. demande, 3. clients types, 4. taille du marché, 5. risques bloquants |
| 3. Business model | Voir comment votre projet gagnerait de l'argent sur ce marché | Modules, dans l'ordre : 1. offre et prix, 2. charges, 3. revenu estimé en trois scénarios |
| 4. Test sur le terrain | Vérifier les hypothèses les plus risquées auprès de vrais clients | Tests au choix : entretiens, page de test, prévente |
| 5. Lancement | Préparer le démarrage | Modules, dans l'ordre : 1. positionnement, 2. nom, 3. canaux de communication, 4. plan d'action, 5. visibilité en ligne, 6. messages publicitaires |

Le parcours est linéaire : un module ne démarre que lorsque le précédent est validé. Si vous modifiez plus tard un module déjà validé, les modules qui le suivent passent « à revoir » et l'outil vous propose de les relancer.

Après l'étape 3, vous choisissez la suite : tester sur le terrain, lancer, modifier le projet (par exemple un autre prix ou une autre zone) ou arrêter.

### Le cycle d'un module

Chaque module suit le même cycle.

```mermaid
flowchart TD
    A["Lancement du module"]
    R["Le chercheur fait les recherches<br/>sources et citations"]
    C["Le contradicteur relit<br/>et liste les points faibles"]
    K{"Points à corriger ?"}
    F["Le chercheur corrige"]
    V["L'agent principal vérifie les chiffres<br/>et enregistre le résultat"]
    M["La feuille de route se met à jour"]
    P["Présentation du résultat"]
    U{"Votre choix"}
    OK(["Module validé"])

    A --> R --> C --> K
    K -- "Oui, 2 allers-retours au plus" --> F --> C
    K -- "Non" --> V
    V --> M --> P --> U
    U -- "Valider" --> OK
    U -- "Corriger un résultat" --> V
    U -- "Relancer la recherche" --> R
```

Trois agents interviennent :

- **L'agent principal** est le seul à vous parler. Il vous guide, lance les modules, vérifie les résultats et vous les présente.
- **Le chercheur** fait les recherches sur le web et cite ses sources.
- **Le contradicteur** relit le travail du chercheur sans connaître ses conclusions, et cherche ses points faibles.

Si le chercheur et le contradicteur restent en désaccord après deux allers-retours, l'agent principal vous présente les deux positions et vous tranchez.

Quand un résultat vous est présenté, vous avez trois choix :

- **Valider** : le module est terminé et le suivant peut démarrer.
- **Corriger un résultat** : vous connaissez une information que la recherche a mal trouvée. Votre correction est enregistrée tout de suite, marquée « déclaré par vous », sans nouvelle recherche.
- **Relancer la recherche** : il faut aller chercher des informations nouvelles, par exemple un concurrent oublié. Le cycle repart du chercheur.

### Paramètres du projet et résultats de recherche

L'outil distingue deux sortes d'informations :

- **Les paramètres du projet** sont vos choix : prix, zone, clients visés, temps disponible, budget. Vous les fixez au cadrage et vous pouvez les changer à tout moment. Changer un paramètre ne relance aucune recherche : les calculs qui l'utilisent sont refaits. Seuls la zone et les clients visés changent ce qu'il faut chercher : les modules concernés passent alors « à revoir ».
- **Les résultats de recherche** sont ce que les agents trouvent : concurrents, volumes de recherche, prix pratiqués. Ils viennent de sources, et vous pouvez les corriger comme décrit plus haut.

## Installation

### Ce qu'il vous faut

- **[Claude Code](https://code.claude.com/docs)**, avec un abonnement Claude, dans le terminal ou dans l'app de bureau.
- **Python 3**, pour la feuille de route et le rapport. Ils sont produits sur votre ordinateur, sans frais.
- **Recommandé : Google Chrome et l'extension Claude in Chrome.** Elle permet de lire les pages que la recherche automatique ne voit pas, et, avec votre accord, des outils comme le planificateur de mots-clés de Google. Sans elle, l'étude reste possible : chaque module indique ce qu'il n'a pas pu consulter.

Vous n'avez pas à vérifier tout cela vous-même : la commande `/setup` s'en charge (voir plus bas).

### Installer

1. Installez Claude Code.
2. Récupérez le dossier de l'outil :

   ```bash
   git clone https://github.com/Ali-Lamhene/market-analyser.git
   ```

3. Ouvrez Claude Code dans le dossier `market-analyser` : dans le terminal, `cd market-analyser` puis `claude` ; dans l'app de bureau, choisissez ce dossier.
4. Tapez `/setup`.

`/setup` est obligatoire à la première utilisation. Si vous écrivez autre chose, l'outil vous y ramène. Il :

1. pose les questions des réglages : langue de travail, niveau en marketing, façon de recevoir les informations, explication des mots techniques ;
2. présente les prérequis, vérifie ce qui est déjà installé et propose d'installer ce qui manque. Ce qui demande votre mot de passe ou un clic de votre part vous est expliqué pas à pas ;
3. vous fait choisir ce que les agents peuvent faire sans vous demander (voir « Permissions »).

Les comptes (Google, Meta…) ne sont pas demandés ici : un module vous demande un compte seulement quand votre projet en a besoin, et explique pourquoi.

Vous pouvez relancer `/setup` à tout moment pour changer de profil de permissions ou vérifier à nouveau les prérequis. La langue et les autres préférences ne se modifient pas encore une fois choisies.

### Permissions

Pendant `/setup`, vous choisissez un profil. Vous pourrez en changer plus tard.

| Profil | L'agent vous demande avant de… |
|---|---|
| Prudent | faire toute action autre que lire |
| Équilibré (par défaut) | supprimer un fichier, écrire hors du dossier de l'outil ou envoyer des données |
| Autonome | supprimer un fichier |

Quel que soit le profil, certaines règles s'appliquent toujours : les agents ne publient, n'achètent et ne modifient jamais rien dans vos comptes, ne tapent jamais un mot de passe et n'envoient jamais les informations de votre projet à un outil extérieur.

## Démarrer

Une fois `/setup` terminé, tapez `/start`. L'outil commence le cadrage de votre premier projet. Il ouvre aussi votre feuille de route sur votre ordinateur et vous donne son lien, à ouvrir dans votre navigateur. La page reste disponible tant que la séance est ouverte.

Ensuite, l'outil se souvient de l'endroit où vous en êtes et vous propose la suite. Cinq commandes suffisent :

| Commande | Rôle |
|---|---|
| `/setup` | Installer et régler l'outil (première utilisation), puis changer de profil de permissions |
| `/start` | Démarrer, ou reprendre votre projet là où vous l'avez laissé |
| `/stop` | Arrêter la séance et fermer la feuille de route ; tout est enregistré pour la prochaine fois |
| `/new-project` | Commencer un nouveau projet |
| `/switch` | Passer à un autre de vos projets |

Le reste du temps, vous répondez aux questions de l'outil, ou vous écrivez avec vos propres mots, par exemple « montre-moi ma feuille de route ».

## Vos données

Tout reste sur votre ordinateur, dans le dossier `projects/` de l'outil. Ce dossier n'est jamais envoyé sur GitHub.

- **Un dossier par projet** : `projects/<nom-du-projet>/`. Il contient la base du projet (`project.db`) : chiffres, sources, listes et suivi. Il contient aussi le texte détaillé de chaque module.
- **Rien n'est effacé** : quand un chiffre change, l'ancienne valeur est gardée, avec la date, l'auteur et la raison. Si deux valeurs se contredisent, la feuille de route vous le signale et vous demande de choisir.
- **La feuille de route se met à jour seule** pendant que l'outil travaille. Vous pouvez y modifier vos paramètres (prix, heures, budget) : les calculs sont refaits tout de suite.
- **Copies de sécurité** : avant une mise à jour de l'outil qui change la structure de la base, une copie de la base est faite dans le dossier du projet. Les 3 dernières copies sont gardées.
- **Archiver ou supprimer un projet** : fermez d'abord l'outil, puis déplacez ou supprimez le dossier du projet.
- **À éviter** : un dossier synchronisé (Dropbox, OneDrive, iCloud Drive) pour l'outil. La synchronisation peut abîmer une base ouverte.

# robot-companion

Six petits compagnons animés en SVG pour une application : un robot, un chat, un castor, un petit dragon (Tison), un petit orignal et un panda. Fond transparent, animations CSS en boucle, aucune dépendance.

| Personnage | Un fichier par action | Toutes les actions, avec transitions | Classe CSS |
| --- | --- | --- | --- |
| Robot | `svg/robot-<data-state>.svg` | `svg/robot-complet.svg` | `.rbt` |
| Chat | `svg/chat/chat-<data-state>.svg` | `svg/chat/chat-complet.svg` | `.cht` |
| Castor | `svg/castor/castor-<data-state>.svg` | `svg/castor/castor-complet.svg` | `.cst` |
| Dragon | `svg/dragon/dragon-<data-state>.svg` | `svg/dragon/dragon-complet.svg` | `.drg` |
| Orignal | `svg/orignal/orignal-<data-state>.svg` | `svg/orignal/orignal-complet.svg` | `.ong` |
| Panda | `svg/panda/panda-<data-state>.svg` | `svg/panda/panda-complet.svg` | `.pnd` |

Tous partagent les mêmes `data-state`, sauf la rubrique « Exclusivités ». Chacun a son préfixe CSS : ils peuvent cohabiter dans une même page. Tous portent aussi la classe `.companion`.

Démo en ligne : <https://olive2bx.github.io/robot-companion/> (ou ouvrir `index.html` dans un navigateur).

## Utilisation

Un fichier par action :

```html
<img src="svg/robot-dormir.svg" alt="">
```

Ou `robot-complet.svg` collé directement dans la page, piloté par `data-state` (valeurs dans la liste des actions) :

```js
document.querySelector('.companion').dataset.state = 'travailler';
```

### Écrire sur les pancartes

`pancarte` et `grand-panneau` sont vides : le texte s'ajoute dans `.companion-texte`. Le SVG doit être collé dans la page (pas dans une balise `<img>`).

```js
document.querySelectorAll('.companion-texte').forEach(t => {
  t.textContent = '+42 %';
  t.setAttribute('font-size', t.dataset.z);
  // réduit le texte s'il dépasse (le personnage doit déjà afficher la pancarte)
  const l = t.getComputedTextLength();
  if (l > t.dataset.l) t.setAttribute('font-size', t.dataset.z * t.dataset.l / l);
});
```

### .NET

- **Blazor / MAUI Blazor Hybrid** : coller le SVG dans un composant, déplacer le contenu de `<style>` dans un fichier CSS global (Razor interprète `@keyframes`), puis lier `data-state="@State"`.
- **WPF / WinForms / WinUI** : charger une page contenant le SVG dans WebView2, puis :

  ```csharp
  await webView.ExecuteScriptAsync(
      "document.querySelector('.companion').dataset.state='dormir'");
  ```

- Les moteurs SVG natifs (Svg.Skia, SharpVectors) ne jouent pas les animations CSS.

## Couleurs

Quand le SVG est intégré dans la page, ces variables CSS changent ses couleurs :
`--rbt-shell`, `--rbt-shade`, `--rbt-limb`, `--rbt-screen`, `--rbt-glow`, `--rbt-accent`, `--rbt-prop`.
Pour les autres personnages, remplacer `rbt` par `cht`, `cst`, `drg`, `ong` ou `pnd` ; ils ont en plus `--cht-main` (pattes) et `--cht-ink` (traits du visage).

Les animations sont coupées si `prefers-reduced-motion` est actif.

## Modifier les personnages

Les SVG, la démo et la liste ci-dessous sont générés : modifier `tools/build.py` (robot et actions) ou `tools/page.html` (page de démo), puis lancer (Python 3, sans paquet) :

```sh
python3 tools/build.py
```

### Fichier allégé

`robot-complet.svg` contient toutes les actions (environ 1,5 Mo). Pour ne garder que celles de l'application :

```sh
python3 tools/build.py --seulement attendre,dormir,alarme
```

Le résultat est `svg/robot-leger.svg`, qui s'utilise comme le fichier complet. Ajouter `--perso chat`, `castor`, `dragon`, `orignal` ou `panda` pour les autres personnages (`svg/chat/chat-leger.svg`, `svg/castor/castor-leger.svg`, `svg/dragon/dragon-leger.svg`, `svg/orignal/orignal-leger.svg`).

## Liste des actions

Les animations Docker, Kubernetes, Azure et AWS citent le nom des services, qui appartiennent à leurs propriétaires. Aucun logo officiel n'est reproduit.

<!-- actions -->

### Quotidien

| Action | `data-state` | Description |
| --- | --- | --- |
| Attendre | `attendre` | respire, cligne des yeux, tape du pied |
| Dormir | `dormir` | assis, tête penchée, « Z » |
| Travailler | `travailler` | tape sur un portable |
| Lire | `lire` | lunettes et livre, tourne les pages |
| Écrire | `ecrire` | prend des notes au crayon |
| Pause café | `pause-cafe` | boit une tasse fumante |
| Téléphoner | `telephoner` | parle au combiné |
| Bâiller | `bailler` | s'étire, grand bâillement |
| Patienter | `patienter` | sablier qui se retourne |
| Nettoyer | `nettoyer` | passe le balai |
| Bain | `bain` | mousse, canard et bonnet |
| Brosse à dents | `brosser-dents` | mousse et sourire éclatant |
| Douche | `douche` | le concert du matin |
| Lessive | `lessive` | il manquera une chaussette |
| Repasser | `repasser` | un pli de fait, deux de défaits |
| Vaisselle | `vaisselle` | qui essuie, au fait ? |
| Aspirateur | `aspirateur` | il a mangé une chaussette |
| Faire les courses | `courses` | juste du lait, avait-il dit |
| Se coiffer | `se-coiffer` | une mèche résiste |
| Se regarder | `miroir` | oh, bonjour toi |
| Bricoler | `bricoler` | il reste toujours une vis |
| Canapé | `canape` | encore un épisode |
| Faire sa valise | `valise` | si on s'assoit dessus, ça passe |

### Émotions

| Action | `data-state` | Description |
| --- | --- | --- |
| Aimer | `aimer` | yeux en cœur |
| Triste | `triste` | larme, nuage de pluie |
| Colère | `colere` | tape des pieds, vapeur aux oreilles |
| Surpris | `surpris` | sursaute, bouche bée |
| Rire | `rire` | éclate de rire, larmes de joie |
| Timide | `timide` | joues roses, regarde ses pieds |
| Fier | `fier` | bombe le torse, médaille d'or |
| Perplexe | `perplexe` | hausse les épaules, « ? » |
| Peur | `peur` | tremble devant un petit fantôme |
| Ennui | `ennui` | soupire, tête dans la main |
| Malade | `malade` | thermomètre et poche de glace |
| Étourdi | `etourdi` | yeux en spirale, étoiles qui tournent |
| Dépité | `depite` | se cache le visage dans la main |
| Cool | `cool` | lunettes de soleil, bras croisés |
| Câlin | `calin` | ouvre grand les bras |
| Bisou | `bisou` | souffle un cœur |
| Soulagé | `soulage` | ouf… |
| Gêné | `gene` | petit rire, grosse goutte |
| Déterminé | `determine` | cette fois, c'est la bonne |
| Concentré | `concentre` | ne pas déranger |
| Épuisé | `epuise` | plus une goutte d'énergie |
| Sceptique | `sceptique` | mouais… |
| Curieux | `curieux` | c'est quoi, ça ? |
| Impatient | `impatient` | ça vient ? |

### Gestes et réactions

| Action | `data-state` | Description |
| --- | --- | --- |
| Interpeller | `interpeller` | sautille, fait signe, bulle « ! » |
| Saluer | `saluer` | fait coucou, yeux souriants |
| Montrer | `montrer` | pointe du doigt vers la droite |
| Valider | `valider` | pouce levé, clin d'œil, coche |
| Refuser | `refuser` | bras croisés, fait non de la tête |
| Réfléchir | `reflechir` | main au menton, bulle « … » |
| Idée | `idee` | ampoule qui s'allume, doigt levé |
| Écouter | `ecouter` | main à l'oreille, ondes sonores |
| Parler | `parler` | bouche en égaliseur, bulle de texte |
| Applaudir | `applaudir` | bat des mains |
| Silence | `silence` | doigt sur la bouche |
| Supplier | `supplier` | grands yeux, mains jointes |
| Révérence | `reverence` | s'incline poliment |
| Garde-à-vous | `garde-a-vous` | salut réglementaire |
| Dab | `dab` | bras tendus, tête baissée |
| Tope là | `tope-la` | high five |
| Victoire | `victoire` | double V de la victoire |
| Clin d'œil | `clin-oeil` | entre nous |
| Compter | `compter` | un, deux, trois… |
| Croiser les doigts | `croiser-les-doigts` | pourvu que ça passe |

### Présentation

| Action | `data-state` | Description |
| --- | --- | --- |
| Bienvenue | `bienvenue` | le rideau s'écarte |
| Sommaire | `sommaire` | les points s'affichent un à un |
| Conférence | `conference` | au pupitre, micro ouvert |
| Sous les projecteurs | `projecteurs` | la scène est à lui |
| Compte à rebours | `compte-a-rebours` | trois, deux, un… |
| Pancarte | `pancarte` | vide : écris-y ce que tu veux |
| Grand panneau | `grand-panneau` | vide lui aussi, pour un chiffre ou un mot |
| Montrer à gauche | `montrer-gauche` | regardez par ici |
| Montrer en haut | `montrer-haut` | levez les yeux |
| Montrer en bas | `montrer-bas` | c'est juste en dessous |
| Des questions ? | `question` | grand point d'interrogation |
| Sondage | `sondage` | les votes montent en direct |
| Citation | `citation` | entre deux guillemets |
| Annonce | `annoncer` | oyez, oyez ! |
| À retenir | `post-it` | les idées importantes au mur |
| Démonstration | `demo` | place à la démo |
| Pause | `pause` | on souffle dix minutes |
| Merci | `merci` | une banderole et des cœurs |
| Clap de fin | `clap-de-fin` | et… coupez ! |
| Comparer | `comparer` | la balance hésite |
| Avant / après | `avant-apres` | du désordre à l'ordre |
| Croissance | `croissance` | la flèche grimpe |
| Baisse | `baisse` | aïe, ça descend |
| Étape par étape | `escalier` | une marche après l'autre |
| Feuille de route | `feuille-de-route` | le chemin et ses jalons |
| Au sommet | `sommet` | drapeau planté, vue imprenable |
| Stratégie | `strategie` | le plan de jeu se dessine |
| Rouages | `engrenages` | tout s'entraîne |
| L'équipe | `equipe` | photo de groupe |
| Partenariat | `partenariat` | marché conclu |
| Faire le pont | `pont` | planche après planche |
| Iceberg | `iceberg` | le plus gros est sous l'eau |
| Labyrinthe | `labyrinthe` | la sortie finit par se montrer |
| Effet domino | `dominos` | un seul suffit |
| Inauguration | `inaugurer` | c'est ouvert ! |

### États d'application

| Action | `data-state` | Description |
| --- | --- | --- |
| Erreur | `erreur` | yeux en croix, fumée, alerte |
| Chercher | `chercher` | balaie avec une loupe |
| Recharger | `recharger` | branché, batterie qui se remplit |
| Courrier | `courrier` | apporte une enveloppe avec pastille |
| Notifier | `notifier` | cloche qui sonne |
| Alarme | `alarme` | réveil qui sonne |
| Télécharger | `telecharger` | écran avec barre de progression |
| Synchroniser | `synchroniser` | nuage et flèches qui tournent |
| Envoyer | `envoyer` | lance un avion en papier |
| Sauvegarder | `sauvegarder` | disquette et coche |
| Supprimer | `supprimer` | jette une feuille à la corbeille |
| Calendrier | `calendrier` | tourne les pages, jour coché |
| Noter | `noter` | cinq étoiles |
| Acheter | `acheter` | deux sacs bien remplis |
| Payer | `payer` | carte sans contact et coche |
| Localiser | `localiser` | repère sur une carte |
| Traduire | `traduire` | bulles en deux langues |
| Scanner | `scanner` | faisceau de haut en bas |

### Code

| Action | `data-state` | Description |
| --- | --- | --- |
| Programmer | `programmer` | accolades et chevrons qui fusent |
| Compiler | `compiler` | terminal qui défile |
| Déboguer | `deboguer` | filet contre insecte |
| Canard en plastique | `canard` | débogage au canard en plastique |
| Tester | `tester` | les tests passent au vert un à un |
| Refactoriser | `refactoriser` | remet les blocs de code en ordre |
| Commit | `commit` | ajoute un point à l'historique |
| Branche Git | `git-branche` | graphe de commits qui bifurque |
| Fusionner | `fusionner` | deux branches qui se rejoignent |
| Conflit | `conflit` | deux versions qui s'entrechoquent |
| Revue de code | `revue-code` | lignes ajoutées et supprimées, à la loupe |
| API | `api` | requêtes et réponses entre deux systèmes |
| Documenter | `documenter` | rédige une page bien structurée |
| Pair programming | `pair-programming` | un petit collègue à côté de lui |
| Copier-coller | `copier-coller` | une feuille devient deux |
| Dépendances | `dependances` | l'arbre des paquets se déploie |
| Publier une version | `publier` | le paquet part, étiquette au vent |
| Code spaghetti | `spaghetti` | démêle un plat de code emmêlé |
| Code legacy | `legacy` | époussette un ordinateur antique |
| Boucle infinie | `boucle-infinie` | un point qui tourne sans fin |
| Débordement de pile | `debordement` | la pile vacille et perd des blocs |
| Plantage | `plantage` | écran figé, main sur le visage |
| Expression régulière | `regex` | des symboles plein la tête |
| Trier | `trier` | les barres se rangent par taille |
| Récursivité | `recursivite` | un écran dans un écran dans un écran |
| Algorithme | `algorithme` | le schéma se parcourt pas à pas |
| Open source | `open-source` | un grand cœur de code |
| Nuit blanche | `nuit-blanche` | trop de code, trop de café |
| Hello, world ! | `hello-world` | le tout premier programme |
| Pas à pas | `pas-a-pas` | point d'arrêt, puis ligne par ligne |
| Autocomplétion | `autocompletion` | la bonne suggestion apparaît |
| Tabulation ou espaces | `indentation` | tabulation ou espaces ? |
| Dette technique | `dette-technique` | un boulet bien lourd |
| Correctif d'urgence | `hotfix` | un pansement sur le serveur |
| C'est une fonctionnalité | `bug-cravate` | « ce n'est pas un bug » |
| Monolithe | `monolithe` | un seul bloc, rien ne bouge |
| Bac à sable | `bac-a-sable` | un environnement sans danger |
| Terminal | `terminal` | la commande part, le curseur clignote |
| Webhook | `webhook` | ça mord ! |
| WebSocket | `websocket` | ça circule dans les deux sens |
| Mise en cache | `cache` | déjà prêt, servi tout de suite |
| JSON | `json` | des clés, des valeurs, des accolades |
| Typage | `typage` | chaque valeur dans sa case |
| Asynchrone | `asynchrone` | tout avance en même temps |
| Accès concurrent | `concurrence` | qui a écrit en dernier ? |
| Interblocage | `interblocage` | après vous. Non, après vous… |
| Référence nulle | `null` | il n'y a… rien |
| Linter | `linter` | plus aucun soulignement rouge |
| Couverture de tests | `couverture` | de plus en plus de vert |
| Composants | `composants` | des blocs réutilisables |
| Bissection | `bissection` | on coupe en deux, encore et encore |
| Rebase | `rebase` | la branche repart du bon endroit |
| Versions | `semver` | majeure, mineure, correctif |
| TODO | `todo` | on s'en occupera… un jour |
| Ça marche chez moi | `chez-moi` | sur son poste, oui… |
| Heisenbug | `heisenbug` | il file dès qu'on le regarde |
| Complexité | `complexite` | celle-là, il vaut mieux l'éviter |
| Accessibilité | `accessibilite` | utilisable par tout le monde |
| Regrouper les commits | `squash` | douze « wip » deviennent un seul commit |
| Cueillir un commit | `cherry-pick` | juste celui-là, merci |
| Remiser | `stash` | ni vu ni connu |
| Forker un projet | `fork` | une copie, trois chemins |
| Sous-modules | `sous-modules` | un dépôt dans un dépôt dans un dépôt |
| Test instable | `test-instable` | vert, rouge, vert… on relance ? |
| Doublure de test | `mock` | je suis tout à fait la vraie API |
| Encodage | `encodage` | les accents ont mal voyagé |
| Fuseaux horaires | `fuseaux` | quelle heure est-il chez eux ? |

### DevOps et infrastructure

| Action | `data-state` | Description |
| --- | --- | --- |
| Pipeline CI/CD | `pipeline` | étapes validées l'une après l'autre |
| Déployer | `deployer` | fait décoller une fusée |
| Rollback | `rollback` | la flèche remonte le temps |
| Conteneurs | `conteneur` | un nouveau conteneur sur la pile |
| Orchestrer | `orchestrer` | dirige les conteneurs à la baguette |
| Mise à l'échelle | `echelle` | des répliques apparaissent |
| Répartition de charge | `repartir` | envoie les requêtes à gauche, à droite |
| Héberger | `heberger` | baie de serveurs qui clignote |
| Migrer vers le cloud | `migrer` | les serveurs montent dans le nuage |
| Monitorer | `monitorer` | courbe en direct et voyants |
| Incident | `incident` | serveur en feu, gyrophare et extincteur |
| Astreinte | `astreinte` | réveillé par une alerte en pleine nuit |
| Tâche planifiée | `planifier` | horloge qui déclenche un engrenage |
| File d'attente | `file-attente` | traite les colis sur un tapis roulant |
| Journaux | `logs` | les lignes de log défilent |
| Feature flag | `feature-flag` | active une fonctionnalité, drapeau levé |
| Déploiement canari | `canari` | le canari teste en premier |
| Infra as code | `infra-code` | le plan se trace tout seul |
| Coût du cloud | `budget` | il pleut des pièces |
| Microservices | `microservices` | de petits modules qui se parlent |
| Restaurer | `restaurer` | la base de données est repêchée |
| Déployer un vendredi | `vendredi` | le doigt au-dessus du bouton rouge |
| Performance | `performance` | le compteur s'emballe |
| Latence | `latence` | le paquet arrive à dos d'escargot |
| Mise à jour | `mise-a-jour` | la flèche monte, l'anneau se remplit |
| Déploiement bleu-vert | `bleu-vert` | du bleu au vert, sans coupure |
| Ingénierie du chaos | `chaos` | coupe un câble, juste pour voir |
| 99,9 % | `sla` | trois neuf, et ça tient |
| Coffre à secrets | `coffre-fort` | les mots de passe sous clé |
| Post-mortem | `post-mortem` | srv-01, parti trop tôt |
| Multicloud | `multi-cloud` | trois nuages, deux mains |
| Processus zombie | `zombie` | il refuse de mourir |
| Fuite de mémoire | `fuite-memoire` | les octets s'échappent goutte à goutte |
| /dev/null | `dev-null` | tout ce qui entre disparaît |
| Réconciliation | `reconciliation` | il en manque un ? Il revient |
| Side-car | `sidecar` | un petit compagnon collé au grand |
| Vider un nœud | `vider-noeud` | tout le monde déménage avant la maintenance |
| Sonde de santé | `sonde-sante` | respirez… ne respirez plus |
| Disjoncteur | `disjoncteur` | on coupe avant que tout saute |
| Réessayer | `reessayer` | raté, raté… réussi |
| Test de charge | `test-charge` | encore, encore, encore |

### Docker

| Action | `data-state` | Description |
| --- | --- | --- |
| Image Docker | `docker-image` | une couche après l'autre |
| Construire une image | `docker-build` | cuisson : quarante secondes, sans cache |
| Dockerfile | `docker-dockerfile` | la recette de l'image |
| Lancer un conteneur | `docker-run` | et il part en courant |
| Arrêter un conteneur | `docker-stop` | dix secondes pour sortir proprement |
| Entrer dans un conteneur | `docker-exec` | juste pour regarder, promis |
| Docker Compose | `docker-compose` | web, api et base jouent ensemble |
| Volume | `docker-volume` | le conteneur passe, les données restent |
| Publier un port | `docker-port` | 8080 dehors, 80 dedans |
| Réseau de conteneurs | `docker-reseau` | ils s'appellent par leur nom |
| Registre d'images | `docker-registre` | chaque image à sa place, ou presque |
| Pousser une image | `docker-push` | vers le registre, couche par couche |
| Tirer une image | `docker-pull` | déjà là, déjà là, téléchargement… |
| Étiqueter une image | `docker-tag` | v1.4.2, clair et net |
| Le tag latest | `docker-latest` | laquelle, au juste ? |
| Build multi-étapes | `docker-multi-etape` | on garde le binaire, pas l'atelier |
| Cache des couches | `docker-couches-cache` | trois couches sur quatre déjà prêtes |
| Faire le ménage | `docker-prune` | douze gigaoctets de libérés |
| Image trop lourde | `docker-image-lourde` | qui a mis tout un système là-dedans ? |
| Dockerignore | `docker-ignore` | ça, ça reste dehors |
| Sans root | `docker-sans-root` | pas besoin d'être roi pour servir une page |
| Scanner une image | `docker-scan` | deux critiques, douze moyennes |
| Signer une image | `docker-signature` | authentique, cachet faisant foi |
| Conteneur orphelin | `docker-orphelin` | personne ne se souvient de lui |
| Image multi-architecture | `docker-multi-arch` | la même, pour les deux puces |

### Kubernetes

| Action | `data-state` | Description |
| --- | --- | --- |
| Pod | `k8s-pod` | deux conteneurs dans la même cosse |
| Deployment | `k8s-deployment` | trois demandés, trois livrés |
| Mise à l'échelle automatique | `k8s-autoscaling` | la charge monte, les pods aussi |
| Service | `k8s-service` | une seule adresse, trois pods derrière |
| Ingress | `k8s-ingress` | /api à gauche, /web à droite |
| Namespace | `k8s-namespace` | chacun chez soi |
| Nœud | `k8s-noeud` | encore une petite place ? |
| Plan de contrôle | `k8s-plan-controle` | tout le trafic passe par elle |
| etcd | `k8s-etcd` | s'il l'oublie, tout le monde oublie |
| Ordonnanceur | `k8s-ordonnanceur` | ça rentre, si on tourne un peu |
| ConfigMap | `k8s-configmap` | changer le réglage, pas l'image |
| Secret Kubernetes | `k8s-secret` | encodé, pas chiffré… |
| YAML sans fin | `k8s-yaml` | deux espaces, pas trois |
| kubectl | `k8s-kubectl` | get pods, encore et encore |
| CrashLoopBackOff | `k8s-crashloop` | tombé, relevé, tombé… |
| ImagePullBackOff | `k8s-image-pull` | le nom est bon ? Vraiment ? |
| OOMKilled | `k8s-oomkilled` | un peu trop gourmand en mémoire |
| Pod en attente | `k8s-pending` | plus de place nulle part |
| Pod évincé | `k8s-evince` | le nœud manquait d'air |
| Mise à jour progressive | `k8s-mise-a-jour-continue` | personne ne remarque rien |
| Chart Helm | `k8s-helm` | un seul coup de barre pour tout installer |
| Opérateur | `k8s-operateur` | il s'en occupe jour et nuit |
| Ressource personnalisée | `k8s-crd` | le cluster apprend un nouveau mot |
| DaemonSet | `k8s-daemonset` | un petit gardien sur chaque machine |
| StatefulSet | `k8s-statefulset` | chacun son numéro, chacun son disque |
| CronJob | `k8s-cronjob` | trois heures du matin, pile |
| Demande de volume | `k8s-pvc` | dix gigas, s'il vous plaît |
| Politique réseau | `k8s-network-policy` | toi oui, toi non |
| Contrôle d'accès RBAC | `k8s-rbac` | puis-je supprimer ? Non. |
| Maillage de services | `k8s-service-mesh` | chaque appel passe par un petit filtre |
| Taints et tolérances | `k8s-taint` | réservé à ceux qui supportent |
| Affinité | `k8s-affinite` | toujours sur le même nœud |
| Redirection de port | `k8s-port-forward` | le cluster, comme en local |
| Mise à niveau du cluster | `k8s-version` | une version à la fois, en serrant les dents |
| GitOps | `k8s-gitops` | le dépôt a toujours raison |

### Azure

| Action | `data-state` | Description |
| --- | --- | --- |
| Portail Azure | `azure-portail` | un panneau en ouvre un autre, qui en ouvre un autre |
| AKS | `azure-aks` | Kubernetes, le plan de contrôle en moins |
| Azure Container Registry | `azure-acr` | la porte se lève, l'image sort |
| Azure DevOps | `azure-devops` | tableau, dépôt, pipeline, livraison |
| Entra ID | `azure-entra-id` | c'est bien vous, sur la photo ? |
| Key Vault | `azure-key-vault` | secrets, clés, certificats : tout est là |
| Azure Functions | `azure-functions` | elle dort, un événement, et hop |
| Stockage Blob | `azure-blob` | il avale tous les fichiers |
| Cosmos DB | `azure-cosmos-db` | répliqué dans toute la galaxie |
| Bicep | `azure-bicep` | l'infrastructure en pleine forme |
| Requête KQL | `azure-monitor-kql` | une barre verticale après l'autre |
| Groupe de ressources | `azure-groupe-ressources` | supprimer le groupe, c'est tout supprimer |
| Abonnements Azure | `azure-abonnement` | qui dépend de qui, et qui paie |
| Azure Policy | `azure-policy` | pas d'étiquette, pas de création |
| App Service | `azure-app-service` | le site est ouvert, entrez |
| Service Bus | `azure-service-bus` | les messages montent, dans l'ordre |
| Front Door | `azure-front-door` | le monde entier passe par ici |
| Identité managée | `azure-identite-geree` | plus aucun secret à retenir |
| Facture cloud | `azure-facture` | et ce n'est que la première page |
| Régions jumelées | `azure-regions` | si l'une tousse, l'autre prend le relais |

### AWS

| Action | `data-state` | Description |
| --- | --- | --- |
| EC2 | `aws-ec2` | petite, moyenne ou déraisonnable ? |
| S3 | `aws-s3` | onze neuf de durabilité |
| Lambda | `aws-lambda` | elle vit trois cents millisecondes |
| EKS | `aws-eks` | les nœuds arrivent, le cluster grandit |
| Fargate | `aws-fargate` | aucun serveur en vue. Ils flottent. |
| Politique IAM | `aws-iam` | autoriser peu, refuser le reste |
| Endosser un rôle | `aws-role` | une casquette pour une heure |
| VPC | `aws-vpc` | un jardin public, un jardin privé |
| CloudWatch | `aws-cloudwatch` | il ne cligne presque jamais |
| DynamoDB | `aws-dynamodb` | des millisecondes, même en plein pic |
| SQS | `aws-sqs` | chacun son tour, sans se bousculer |
| SNS | `aws-sns` | un message, trois destinataires |
| Route 53 | `aws-route-53` | à cette adresse, tournez à droite |
| CloudFormation | `aws-cloudformation` | CREATE_COMPLETE, enfin |
| Instance Spot | `aws-spot` | pas chère, mais on peut la reprendre |
| Glacier | `aws-glacier` | comptez quelques heures pour les revoir |
| Bedrock | `aws-bedrock` | une fondation, et plusieurs modèles dessus |
| Passerelle NAT | `aws-nat` | chaque gigaoctet laisse une pièce |
| Zones de disponibilité | `aws-zones` | une zone tombe, les deux autres tiennent |
| us-east-1 | `aws-us-east-1` | la moitié d'Internet vient d'éternuer |

### Intelligence artificielle

| Action | `data-state` | Description |
| --- | --- | --- |
| Chatbot | `chatbot` | messages et points de suspension |
| Rédiger un prompt | `prompt` | quelques mots et la magie opère |
| Générer | `generer` | une image naît d'une étincelle |
| Réseau de neurones | `reseau-neurones` | les neurones s'activent couche par couche |
| Hallucination | `hallucination` | un poisson à pattes, évidemment |
| Carte graphique | `gpu` | deux ventilateurs à plein régime |
| Agent autonome | `agent-ia` | réfléchir, agir, observer, recommencer |
| Équipe d'agents | `multi-agents` | chacun sa mission |
| Appeler un outil | `appel-outils` | le bon outil au bon moment |
| Recherche augmentée (RAG) | `rag` | il vérifie dans ses documents avant de répondre |
| Chaîne de pensée | `chaine-pensee` | une idée en amène une autre |
| Mémoire à long terme | `memoire-agent` | c'est noté, pour de bon |
| Découper en tokens | `tokens` | la phrase devient des petits morceaux |
| Fenêtre de contexte | `fenetre-contexte` | les vieux messages sortent du cadre |
| Mécanisme d'attention | `attention` | chaque mot regarde les autres |
| Vecteurs | `embeddings` | les idées proches se regroupent |
| Température du modèle | `temperature-ia` | de sage à très créatif |
| Entraîner un modèle | `entrainer-modele` | allez, encore une époque ! |
| Ajustement fin | `ajustement-fin` | un poil plus à gauche… |
| Surapprentissage | `surapprentissage` | la courbe passe par tous les points, même les faux |
| Évaluer un modèle | `evaluer-modele` | fort ici, un peu moins là |
| Compresser un modèle | `compresser-modele` | presque aussi malin, deux fois plus petit |
| Étiqueter les données | `etiqueter` | une par une, avec patience |
| Vision par ordinateur | `vision-ia` | pomme, sûr à 98 % |
| Reconnaissance vocale | `commande-vocale` | la voix devient du texte |
| Garde-fous | `garde-fous` | ça, ça ne passera pas |
| Injection de prompt | `injection-prompt` | bien essayé |
| Validation humaine | `humain-boucle` | il attend ton feu vert |
| Boîte noire | `boite-noire` | ça marche, mais comment ? |
| IA locale | `ia-locale` | elle tourne à la maison, sans nuage |
| Coder au feeling | `vibe-coding` | casque sur les oreilles, le code s'écrit tout seul |
| Distiller un modèle | `distillation` | l'essentiel du grand, dans un petit |
| Apprentissage par récompense | `recompense` | bien joué, un biscuit ! |
| Résumer | `resumer` | douze pages en trois lignes |

### Données

| Action | `data-state` | Description |
| --- | --- | --- |
| Base de données | `base-donnees` | disques empilés, voyants |
| Requête | `requete` | lignes sélectionnées dans une table |
| Statistiques | `statistiques` | courbe et camembert animés |
| Présenter | `presenter` | graphique au tableau |
| Filtrer | `filtrer` | entonnoir qui trie des données |
| ETL | `etl` | du vrac entre, du propre ressort |
| Big data | `big-data` | une montagne de données |
| Partitionner | `partitionner` | A à H ici, le reste là |
| Réplication | `repliquer` | trois copies valent mieux qu'une |
| Transaction | `transaction` | les deux, ou rien du tout |
| Lac de données | `lac-donnees` | tout y est… quelque part |

### Réseau, sécurité et matériel

| Action | `data-state` | Description |
| --- | --- | --- |
| Connecter | `connecter` | prise mâle et femelle |
| Wi-Fi | `wifi` | capte le réseau, bras ouverts |
| Hors ligne | `hors-ligne` | nuage barré, mine déconfite |
| VPN | `vpn` | globe verrouillé dans un tunnel |
| Pare-feu | `pare-feu` | mur enflammé qui bloque les intrus |
| Antivirus | `antivirus` | pulvérise un vilain virus |
| Chiffrer | `chiffrer` | pluie de 0 et de 1, clé en main |
| S'authentifier | `authentifier` | lecture d'empreinte puis accès accordé |
| Verrouiller | `verrouiller` | cadenas qui se ferme |
| Protéger | `proteger` | bouclier qui repousse des attaques |
| Redémarrer | `redemarrer` | s'éteint puis se rallume |
| Réparer | `reparer` | casque de chantier, coups de marteau |
| Hacker éthique | `hacker` | pianote dans la pénombre verte |
| Hameçonnage | `hameconnage` | un courriel au bout d'un hameçon |
| Mot de passe | `mot-de-passe` | des points, puis c'est bon |
| Câbler | `cabler` | branche un commutateur |
| Imprimer | `imprimer` | la feuille sort de l'imprimante |
| Certificat | `certificat` | document scellé et valide |
| DNS | `dns` | quel chemin mène au bon serveur ? |
| Barrette de mémoire | `memoire` | la barrette se clipse sur la carte |
| Surchauffe | `surchauffe` | puce brûlante et gouttes de sueur |
| Impression 3D | `impression-3d` | sa propre figurine, couche par couche |
| Réalité virtuelle | `realite-virtuelle` | attrape des formes imaginaires |
| Drone | `drone` | manette en main, les yeux au ciel |
| Déni de service | `deni-de-service` | erreur 503, revenez plus tard |
| Proxy | `proxy` | fait passer le message sans dire d'où |
| Double authentification | `double-facteur` | le code arrive sur le téléphone |
| Code QR | `code-qr` | bip, c'est lu |
| Clé USB | `cle-usb` | jamais dans le bon sens du premier coup |
| Écrans multiples | `ecrans-multiples` | il en manque sûrement un |
| Liaison satellite | `satellite` | la parabole accroche le signal |
| Informatique quantique | `quantique` | ici et là à la fois |
| Secret exposé | `fuite-secret` | la clé était dans le dépôt |
| Pot de miel | `pot-de-miel` | venez, c'est grand ouvert… |
| Moindre privilège | `moindre-privilege` | cette clé, et pas une de plus |
| Maison connectée | `domotique` | lumière, volets, chauffage : tout répond |
| Batterie faible | `batterie-faible` | plus que 2 %… |

### Équipe et design

| Action | `data-state` | Description |
| --- | --- | --- |
| Kanban | `kanban` | un ticket passe de colonne en colonne |
| Mêlée quotidienne | `daily` | chacun son tour de parole |
| Estimer | `estimer` | cartes de planning poker |
| Ticket | `ticket` | tamponné, réglé |
| Pomodoro | `pomodoro` | vingt-cinq minutes de concentration |
| Visioconférence | `visio` | toute l'équipe à l'écran |
| Maquette | `maquette` | la maquette se compose, palette en main |
| Responsive | `responsive` | téléphone, tablette, ordinateur |
| Mode sombre | `mode-sombre` | un clic et la nuit tombe |
| Bandeau de cookies | `cookies` | accepter ? refuser ? grignoter ! |
| Test anti-robot | `captcha` | moment de malaise |
| Pixel art | `pixel-art` | un cœur, carré par carré |
| Backlog | `backlog` | et un petit dernier par-dessus |
| Rétrospective | `retro` | ce qui va, ce qu'on change |

### Métiers

| Action | `data-state` | Description |
| --- | --- | --- |
| Cuisiner | `cuisiner` | toque, fait sauter une crêpe |
| Servir | `servir` | plateau et cloche, nœud papillon |
| Pompier | `pompier` | casque, lance à eau, petit feu |
| Médecin | `medecin` | stéthoscope, miroir et mallette |
| Scientifique | `scientifique` | fiole qui bouillonne |
| Détective | `detective` | suit des traces à la loupe |
| Mineur | `mineur` | pioche, casque et cristaux |
| Astronaute | `astronaute` | flotte en apesanteur |
| Photographier | `photographier` | appareil photo et flash |
| Facteur | `facteur` | une lettre pour vous ! |
| Professeur | `professeur` | deux et deux font quatre |
| Juge | `juge` | silence dans la salle ! |
| Plombier | `plombier` | ça goutte encore un peu |
| Électricien | `electricien` | le courant est revenu |
| Coiffeur | `coiffeur` | on rafraîchit un peu ? |
| Architecte | `architecte` | le plan est presque droit |
| Journaliste | `journaliste` | une petite question ! |
| Fermier | `fermier` | bonne récolte cette année |
| Apiculteur | `apiculteur` | doucement, elles travaillent |
| Archéologue | `archeologue` | un os ! Peut-être un très vieil os |
| Boulanger | `boulanger` | tout juste sorties du four |

### Personnages et costumes

| Action | `data-state` | Description |
| --- | --- | --- |
| Super-héros | `super-heros` | cape au vent, poing levé |
| Magie | `magie` | haut-de-forme, baguette, étoiles |
| Pirate | `pirate` | tricorne, cache-œil et sabre |
| Ninja | `ninja` | cagoule, sabre au dos, shurikens |
| Roi | `roi` | couronne, sceptre et cape |
| Chevalier | `chevalier` | armure, épée et écu |
| Viking | `viking` | casque à cornes, barbe et hache |
| Cowboy | `cowboy` | chapeau, foulard et lasso |
| Clown | `clown` | perruque, nez rouge et fleur |
| Vampire | `vampire` | cape, crocs et chauves-souris |
| Chat | `chat` | oreilles, moustaches et pelote |
| Fantôme | `fantome` | drap blanc, « bouh » |
| Extraterrestre | `extraterrestre` | nous venons en paix |
| Mousquetaire | `mousquetaire` | en garde, et avec panache |
| Momie | `momie` | trois mille ans, et mal coiffé |
| Pharaon | `pharaon` | la pyramide avance bien |
| Licorne | `licorne` | une corne, des paillettes |
| Dinosaure | `dinosaure` | un rugissement très poli |
| Explorateur | `explorateur` | la jungle, à la machette |

### Sports

| Action | `data-state` | Description |
| --- | --- | --- |
| Courir | `courir` | court sur place, traits de vitesse |
| Muscler | `muscler` | haltères, bandeau, sueur |
| Skate | `skate` | roule et tente un ollie |
| Surf | `surf` | en équilibre sur la vague |
| Basket | `basket` | dribble |
| Football | `football` | jongle du pied |
| Tennis | `tennis` | coup droit |
| Boxe | `boxe` | enchaîne les coups dans un sac |
| Ski | `ski` | descend une piste enneigée |
| Golf | `golf` | swing vers le drapeau |
| Hockey | `hockey` | crosse et rondelle sur la glace |
| Nager | `nager` | bouée canard et vagues |
| Yoga | `yoga` | posture de l'arbre |
| Hula-hoop | `hula-hoop` | cerceau autour de la taille |
| Corde à sauter | `corde` | bondit en rythme |
| Viser | `viser` | fléchette au centre de la cible |
| Vélo | `velo` | ça monte un peu, là |
| Trottinette | `trottinette` | cheveux au vent, enfin presque |
| Patiner | `patiner` | une grande courbe sur la glace |
| Escalade | `escalade` | la prise verte, puis la bleue |
| Ping-pong | `ping-pong` | ping… pong… ping… |
| Bowling | `bowling` | strike ! |
| Baseball | `baseball` | elle est partie très loin |
| Plongée | `plongee` | bonjour les poissons |
| Karaté | `karate` | la planche n'a rien vu venir |
| Planche à neige | `snowboard` | virage à gauche, poudreuse à droite |

### Musique et arts

| Action | `data-state` | Description |
| --- | --- | --- |
| Danser | `danser` | se balance, notes de musique |
| Guitare | `guitare` | joue, notes de musique |
| Chanter | `chanter` | micro et notes de musique |
| Batterie | `batterie` | joue de la batterie |
| Piano | `piano` | joue du clavier |
| Trompette | `trompette` | fanfare et notes |
| Maracas | `maracas` | secoue en rythme |
| Musique | `casque` | casque audio, égaliseur |
| DJ | `dj` | platines et projecteurs |
| Peindre | `peindre` | béret, palette et chevalet |
| Violon | `violon` | une corde un peu sensible |
| Accordéon | `accordeon` | une valse sur le trottoir |
| Xylophone | `xylophone` | do, ré, mi… oups |
| Saxophone | `saxophone` | du jazz, tard le soir |
| Chef d'orchestre | `chef-orchestre` | et… tous ensemble ! |
| Poterie | `poterie` | ça devait être un bol |
| Théâtre | `theatre` | tantôt rire, tantôt pleurer |
| Origami | `origami` | un pli, puis un autre |
| Coudre | `coudre` | un point à la fois |

### Loisirs

| Action | `data-state` | Description |
| --- | --- | --- |
| Jouer | `jouer` | manette de jeu |
| Méditer | `mediter` | lévite, halo |
| Jongler | `jongler` | trois balles en l'air |
| Pêcher | `pecher` | bob, canne à pêche, ça mord |
| Camping | `camping` | guimauve au feu de camp |
| Selfie | `selfie` | sourire et flash |
| Cinéma | `cinema` | lunettes 3D et popcorn |
| Bulles | `bulles` | bulles de savon |
| Puzzle | `puzzle` | les deux pièces s'emboîtent |
| Échecs | `echecs` | avance sa dame, mûrement réfléchie |
| Yoyo | `yoyo` | descend, remonte, recommence |
| Observer les étoiles | `telescope` | celle-là n'est pas sur la carte |
| Jouer aux cartes | `cartes` | visage impassible… ou presque |
| Marionnettes | `marionnettes` | tout tient à un fil |
| Balançoire | `balancoire` | plus haut ! |
| Billard | `billard` | la huit dans le coin… en théorie |
| Petit train | `petit-train` | tchou tchou, il fait le tour |
| Lancer les dés | `des` | un double six, s'il vous plaît |

### Gourmandises

| Action | `data-state` | Description |
| --- | --- | --- |
| Glace | `glace` | se régale |
| Pizza | `pizza` | croque une part |
| Jus de fruits | `jus` | verre, paille et tranche d'orange |
| Barbecue | `barbecue` | grillades, tablier et fumée |
| Sushi | `sushi` | baguettes et plateau |
| Soupe | `soupe` | bol fumant et cuillère |
| Biscuit | `biscuit` | croque et fait des miettes |
| Hamburger | `hamburger` | plus haut que la bouche |
| Pastèque | `pasteque` | et on compte les pépins |
| Barbe à papa | `barbe-a-papa` | un nuage, mais en sucre |
| Chocolat chaud | `chocolat-chaud` | avec trois guimauves, minimum |
| Beigne | `donut` | le trou ne compte pas |
| Sucette | `sucette` | elle durera bien l'après-midi |
| Poutine | `poutine` | frites, fromage en grains, sauce brune |
| Taco | `taco` | penche la tête, pas le taco |
| Œuf au plat | `oeuf-au-plat` | et hop, côté soleil |

### Nature et météo

| Action | `data-state` | Description |
| --- | --- | --- |
| Arroser | `arroser` | fait pousser une fleur |
| Papillon | `papillon` | suit un papillon du regard |
| Parapluie | `parapluie` | s'abrite de la pluie |
| Froid | `froid` | écharpe, grelotte sous la neige |
| Canicule | `canicule` | soleil, éventail et sueur |
| Vent | `vent` | feuilles emportées, écharpe au vent |
| Orage | `orage` | éclair et gros nuage |
| Arc-en-ciel | `arc-en-ciel` | l'arc se dessine derrière lui |
| Bonhomme de neige | `bonhomme-neige` | termine son bonhomme |
| Étoile filante | `etoile-filante` | vite, un vœu ! |
| Pelleter la neige | `pelleter` | il en retombe déjà |
| Tornade | `tornade` | accroche-toi ! |
| Planter un arbre | `planter` | rendez-vous dans vingt ans |
| Bouquet | `bouquet` | c'est pour toi |
| Champignons | `champignons` | celui-là, on le laisse |
| Feuilles mortes | `feuilles-mortes` | elles choisissent toujours la terrasse |
| Volcan | `volcan` | il ronfle un peu fort |
| Recycler | `recycler` | le verre avec le verre |

### Voyages

| Action | `data-state` | Description |
| --- | --- | --- |
| Voler | `voler` | jetpack et nuages |
| Voyager | `voyager` | valise à roulettes, avion qui passe |
| Conduire | `conduire` | petite voiture à toute allure |
| Bateau | `bateau` | capitaine sur les vagues |
| Hélice | `helice` | casquette-hélice qui le soulève |
| Ballon | `ballon` | emporté par un ballon rouge |
| Parachute | `parachute` | descend doucement |
| Train | `train` | locomotive qui fume |
| Randonnée | `randonnee` | sac à dos, bâton et montagnes |
| Moto | `moto` | le vent, la route, le phare |
| Sous-marin | `sous-marin` | tout au fond, il y a un câble |
| Montagnes russes | `montagnes-russes` | les mains en l'air ! |
| Hamac | `hamac` | la réunion ? Quelle réunion ? |
| Tapis volant | `tapis-volant` | prochaine escale : la lune |
| Boussole | `boussole` | le nord est… par là-bas |
| Fusée | `fusee` | cinq, quatre, trois… oups, déjà |

### Fêtes

| Action | `data-state` | Description |
| --- | --- | --- |
| Fêter | `feter` | saute bras en l'air, confettis |
| Anniversaire | `anniversaire` | souffle les bougies, confettis |
| Noël | `noel` | bonnet, cadeau, neige |
| Halloween | `halloween` | chapeau de sorcière et citrouille |
| Diplôme | `diplome` | toque carrée et confettis |
| Trophée | `trophee` | brandit sa coupe |
| Trinquer | `trinquer` | lève son verre pétillant |
| Feu d'artifice | `feu-artifice` | bouquets colorés |
| Ouvrir un cadeau | `cadeau` | ce n'est pas une chaussette ! |
| Pâques | `paques` | ils sont cachés… pas très bien |
| Saint-Valentin | `saint-valentin` | une lettre, un ballon, un cœur qui bat |
| Poisson d'avril | `poisson-avril` | pourquoi tout le monde rit ? |
| Nouvel An | `nouvel-an` | cinq, quatre, trois… bonne année ! |
| Piñata | `pinata` | un peu plus à droite… non, l'autre droite |
| Traîneau | `traineau` | livraison en cours |

### Exclusivités

| Action | `data-state` | Description |
| --- | --- | --- |
| Danse du robot | `danse-robot` | des gestes carrés, évidemment (robot seulement) |
| Poisson rouge | `poisson-rouge` | il regarde, c'est tout. Promis (chat seulement) |
| Faire ses griffes | `griffer` | s'attaque au griffoir (chat seulement) |
| Dans le carton | `carton` | surgit de sa boîte préférée (chat seulement) |
| Pelote de laine | `pelote` | patte levée, la pelote roule (chat seulement) |
| Ronger | `ronger` | grignote, les copeaux volent (castor seulement) |
| Construire un barrage | `barrage` | empile les rondins face au courant (castor seulement) |
| Cracher du feu | `cracher-feu` | un grand jet de flammes (dragon seulement) |
| Garder son trésor | `tresor` | veille sur un tas d'or (dragon seulement) |
| Griller une guimauve | `guimauve` | à la flamme de son propre souffle (dragon seulement) |
| À l'érablière | `erabliere` | l'eau d'érable coule goutte à goutte (orignal seulement) |
| Patauger | `patauger` | broute des plantes aquatiques (orignal seulement) |
| Passage d'orignal | `panneau` | attention, ralentissez ! (orignal seulement) |
| Se huiler | `huiler` | une goutte dans les rouages (robot seulement) |
| Tête volante | `tete-volante` | elle décolle sur son ressort (robot seulement) |
| Hologramme | `hologramme` | un cube bleu jaillit de son plastron (robot seulement) |
| Aimant | `aimant` | attire boulons et écrous (robot seulement) |
| Sur ressort | `ressort` | boing, boing (robot seulement) |
| Énergie solaire | `solaire` | panneau déployé, plein d'énergie (robot seulement) |
| Mode disco | `disco` | boule à facettes et pas de danse (robot seulement) |
| Chasser la souris | `souris` | d'ordinateur, évidemment (chat seulement) |
| Dormir sur le clavier | `clavier` | « jjjjjjjjjj » envoyé en production (chat seulement) |
| Point laser | `laser` | impossible à attraper (chat seulement) |
| Pousser la tasse | `renverser` | sans la quitter des yeux (chat seulement) |
| Ronronner | `ronronner` | moteur de tendresse (chat seulement) |
| Claquer de la queue | `claquer-queue` | le signal d'alerte des castors (castor seulement) |
| Abattre un arbre | `abattre` | quelques coups de dents, et timber ! (castor seulement) |
| Dans sa hutte | `hutte` | pointe le bout du museau (castor seulement) |
| Flotter | `flotter` | fait la planche avec son rondin (castor seulement) |
| Plan du barrage | `plan-barrage` | casque et plans, tout est calculé (castor seulement) |
| Faire ses provisions | `provisions` | des branches plein les bras (castor seulement) |
| Prendre son envol | `envol` | grands battements d'ailes (dragon seulement) |
| L'œuf éclot | `oeuf` | un petit pointe le museau (dragon seulement) |
| Ronds de fumée | `ronds-de-fumee` | pause bien méritée (dragon seulement) |
| À la forge | `forge` | martèle une lame rougeoyante (dragon seulement) |
| Sur le donjon | `chateau` | veille sur son royaume (dragon seulement) |
| Crêpes au sirop | `crepes` | une bonne coulée de sirop d'érable (orignal seulement) |
| Aurore boréale | `aurore` | le ciel danse au-dessus de lui (orignal seulement) |
| Bois illuminés | `guirlande` | une guirlande dans les bois (orignal seulement) |
| Perchoir à oiseaux | `perchoir` | ses bois affichent complet (orignal seulement) |
| En canot | `canot` | pagaie sur le lac (orignal seulement) |
| Croquer du bambou | `bambou` | une tige après l'autre (panda seulement) |
| Roulade | `roulade` | et une de plus pour la route (panda seulement) |
| Balançoire | `pneu` | un vieux pneu, une corde, le bonheur (panda seulement) |
| L'heure du thé | `the` | versé doucement, sans rien renverser (panda seulement) |
| Cerf-volant | `cerf-volant` | le vent est parfait (panda seulement) |
| Peinture à l'encre | `calligraphie` | un bambou, en quelques traits (panda seulement) |
| Fête des lanternes | `lanternes` | elles montent dans la nuit (panda seulement) |
| Sieste | `sieste` | affalé sur le côté, sans remords (panda seulement) |

<!-- /actions -->

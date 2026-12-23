# robot-companion

Petit robot animé en SVG pour une application companion. Fond transparent, animations CSS en boucle, aucune dépendance.

| Action | `data-state` | Fichier | Description |
| --- | --- | --- | --- |
| Attendre | `attendre` | `svg/robot-attendre.svg` | respire, cligne des yeux, tape du pied |
| Dormir | `dormir` | `svg/robot-dormir.svg` | assis, tête penchée, « Z » |
| Interpeller | `interpeller` | `svg/robot-interpeller.svg` | sautille, fait signe, bulle « ! » |
| Travailler | `travailler` | `svg/robot-travailler.svg` | tape sur un portable |
| Saluer | `saluer` | `svg/robot-saluer.svg` | fait coucou, yeux souriants |
| Fêter | `feter` | `svg/robot-feter.svg` | saute bras en l'air, confettis |
| Réfléchir | `reflechir` | `svg/robot-reflechir.svg` | main au menton, bulle « … » |
| Écouter | `ecouter` | `svg/robot-ecouter.svg` | main à l'oreille, ondes sonores |
| Parler | `parler` | `svg/robot-parler.svg` | bouche en égaliseur, bulle de texte |
| Chercher | `chercher` | `svg/robot-chercher.svg` | balaie avec une loupe |
| Danser | `danser` | `svg/robot-danser.svg` | se balance, notes de musique |
| Pause café | `pause-cafe` | `svg/robot-pause-cafe.svg` | boit une tasse fumante |
| Aimer | `aimer` | `svg/robot-aimer.svg` | yeux en cœur |
| Erreur | `erreur` | `svg/robot-erreur.svg` | yeux en croix, fumée, alerte |
| Triste | `triste` | `svg/robot-triste.svg` | larme, nuage de pluie |
| Colère | `colere` | `svg/robot-colere.svg` | tape des pieds, vapeur aux oreilles |
| Surpris | `surpris` | `svg/robot-surpris.svg` | sursaute, bouche bée |
| Valider | `valider` | `svg/robot-valider.svg` | pouce levé, clin d'œil, coche |
| Refuser | `refuser` | `svg/robot-refuser.svg` | bras croisés, fait non de la tête |
| Lire | `lire` | `svg/robot-lire.svg` | lunettes et livre, tourne les pages |
| Jouer | `jouer` | `svg/robot-jouer.svg` | manette de jeu |
| Recharger | `recharger` | `svg/robot-recharger.svg` | branché, batterie qui se remplit |
| Courir | `courir` | `svg/robot-courir.svg` | court sur place, traits de vitesse |
| Méditer | `mediter` | `svg/robot-mediter.svg` | lévite, halo |
| Courrier | `courrier` | `svg/robot-courrier.svg` | apporte une enveloppe avec pastille |
| Téléphoner | `telephoner` | `svg/robot-telephoner.svg` | parle au combiné |
| Photographier | `photographier` | `svg/robot-photographier.svg` | appareil photo et flash |
| Réparer | `reparer` | `svg/robot-reparer.svg` | casque de chantier, coups de marteau |
| Montrer | `montrer` | `svg/robot-montrer.svg` | pointe du doigt vers la droite |
| Magie | `magie` | `svg/robot-magie.svg` | haut-de-forme, baguette, étoiles |
| Voler | `voler` | `svg/robot-voler.svg` | jetpack et nuages |
| Noël | `noel` | `svg/robot-noel.svg` | bonnet, cadeau, neige |
| Muscler | `muscler` | `svg/robot-muscler.svg` | haltères, bandeau, sueur |
| Rire | `rire` | `svg/robot-rire.svg` | éclate de rire, larmes de joie |
| Télécharger | `telecharger` | `svg/robot-telecharger.svg` | écran avec barre de progression |
| Alarme | `alarme` | `svg/robot-alarme.svg` | réveil qui sonne |
| Protéger | `proteger` | `svg/robot-proteger.svg` | bouclier qui repousse des attaques |
| Présenter | `presenter` | `svg/robot-presenter.svg` | graphique au tableau |
| Cuisiner | `cuisiner` | `svg/robot-cuisiner.svg` | toque, fait sauter une crêpe |
| Arroser | `arroser` | `svg/robot-arroser.svg` | fait pousser une fleur |
| Guitare | `guitare` | `svg/robot-guitare.svg` | joue, notes de musique |
| Parapluie | `parapluie` | `svg/robot-parapluie.svg` | s'abrite de la pluie |
| Froid | `froid` | `svg/robot-froid.svg` | écharpe, grelotte sous la neige |
| Anniversaire | `anniversaire` | `svg/robot-anniversaire.svg` | souffle les bougies, confettis |

`svg/robot-complet.svg` réunit les 44 actions, avec transitions.

Ouvrir `apercu.html` dans un navigateur pour voir le robot changer d'action.

## Utilisation

Un fichier par action :

```html
<img src="svg/robot-dormir.svg" alt="">
```

Ou `robot-complet.svg` collé directement dans la page, piloté par `data-state` (valeurs dans le tableau) :

```js
document.querySelector('.rbt').dataset.state = 'travailler';
```

### .NET

- **Blazor / MAUI Blazor Hybrid** : coller le SVG dans un composant, déplacer le contenu de `<style>` dans un fichier CSS global (Razor interprète `@keyframes`), puis lier `data-state="@State"`.
- **WPF / WinForms / WinUI** : charger une page contenant le SVG dans WebView2, puis :

  ```csharp
  await webView.ExecuteScriptAsync(
      "document.querySelector('.rbt').dataset.state='dormir'");
  ```

- Les moteurs SVG natifs (Svg.Skia, SharpVectors) ne jouent pas les animations CSS.

## Couleurs

Quand le SVG est intégré dans la page, ces variables CSS changent ses couleurs :
`--rbt-shell`, `--rbt-shade`, `--rbt-limb`, `--rbt-screen`, `--rbt-glow`, `--rbt-accent`, `--rbt-prop`.

Les animations sont coupées si `prefers-reduced-motion` est actif.

## Modifier le robot

Les SVG et l'aperçu sont générés : modifier `tools/build.py`, puis lancer (Python 3, sans paquet) :

```sh
python3 tools/build.py
```

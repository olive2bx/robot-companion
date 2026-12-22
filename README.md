# robot-companion

Petit robot animé en SVG pour une application companion. Fond transparent, animations CSS en boucle, aucune dépendance.

| Action | Fichier |
| --- | --- |
| Attendre | `svg/robot-attendre.svg` |
| Dormir | `svg/robot-dormir.svg` |
| Interpeller | `svg/robot-interpeller.svg` |
| Travailler | `svg/robot-travailler.svg` |
| Les quatre, avec transitions | `svg/robot-complet.svg` |

Ouvrir `apercu.html` dans un navigateur pour voir le robot changer d'action.

## Utilisation

Un fichier par action :

```html
<img src="svg/robot-dormir.svg" alt="">
```

Ou `robot-complet.svg` collé directement dans la page, piloté par `data-state` (`attendre`, `dormir`, `interpeller`, `travailler`) :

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

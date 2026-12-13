# Publier le site sur GitHub Pages

Le site est publié **depuis la branche `main`, dossier `/docs`** : Quarto rend le site dans `docs/` sur ta machine,
et `docs/` est commité et poussé avec les sources (GitHub Desktop suffit, pas de git en ligne de commande).
Pas de branche `gh-pages`, pas de `quarto publish`, pas de GitHub Actions.

- Dépôt : `https://github.com/tcherrie/teaching-power-electronics` (public).
- Adresses :
  - `https://tcherrie.github.io/teaching-power-electronics/` (redirige vers la présentation française)
  - `https://tcherrie.github.io/teaching-power-electronics/presentation.html` (français)
  - `https://tcherrie.github.io/teaching-power-electronics/presentation-en.html` (anglais, aussi par le bouton FR/EN)
- `docs/.nojekyll` est créé à chaque rendu (déclaré dans `_quarto.yml`) : il ne faut pas le supprimer.

## 1. Réglage GitHub Pages (une seule fois)

Sur GitHub, dépôt → **Settings → Pages** :

- Source : **Deploy from a branch** ;
- Branch : **main**, dossier **/docs** → Save.

Le site est en ligne une à deux minutes après chaque push.

## 2. Mettre à jour le site

1. Modifier le français (`presentation.qmd`, `widgets/animations.html`, …).
2. Régénérer l'anglais (détails dans `AGENTS.md`, § 4) :
   ```powershell
   python outils/traduire_presentation.py --renumeroter   # si presentation.qmd a changé ; traduire les lignes listées
   python outils/traduire_presentation.py
   python outils/traduire_animations.py
   ```
3. Rendre **tout** le site (dans ce dossier) :
   ```powershell
   quarto render
   ```
   Pour regarder en local : `quarto preview` (Ctrl+C pour l'arrêter). Toujours finir par un `quarto render`
   complet avant de commiter : `preview` peut laisser `docs/` incomplet.
4. Dans **GitHub Desktop** : vérifier que les changements incluent `docs/`, écrire un message, **Commit to main**,
   puis **Push origin**.

## 3. En cas de problème

- Le site n'a pas changé : attendre deux minutes, vider le cache du navigateur (Ctrl+F5) ; vérifier dans l'onglet
  **Actions** du dépôt que « pages build and deployment » est vert.
- Page 404 : vérifier Settings → Pages (main, /docs) et que `docs/index.html` est bien sur GitHub.
- Widgets absents : vérifier que `docs/site_libs/` et `docs/.nojekyll` sont bien poussés.
- Retirer le site : Settings → Pages → désactiver.

Remarque OneDrive : si OneDrive signale des conflits dans `.git/`, mettre la synchronisation en pause pendant
les commits.

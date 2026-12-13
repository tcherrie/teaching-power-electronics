# Publier le site sur GitHub Pages

Le site (présentation FR, présentation EN, polycopié) est publié avec `quarto publish gh-pages` :
Quarto rend le projet sur ta machine et pousse `_site/` sur la branche `gh-pages` du dépôt.
Pas de GitHub Actions : rien n'est calculé côté GitHub.

- Sources : branche `main` (ce dossier, sans `_site/`, voir `.gitignore`).
- `_quarto.yml` déclare un projet `type: website` : c'est obligatoire pour `quarto publish`.
- Site : branche `gh-pages`, gérée uniquement par Quarto (ne jamais la modifier à la main).
- Adresses une fois publié :
  - `https://tcherrie.github.io/teaching-power-electronics/` (redirige vers la présentation française)
  - `https://tcherrie.github.io/teaching-power-electronics/presentation.html` (français)
  - `https://tcherrie.github.io/teaching-power-electronics/presentation-en.html` (anglais)
  - `https://tcherrie.github.io/teaching-power-electronics/cours.html` (polycopié)

Prérequis : `git` et `quarto` (≥ 1.6) installés, compte GitHub connecté (Git Credential Manager sous Windows).

## 1. Créer le dépôt (une seule fois)

Sur https://github.com/new :

- nom : `teaching-power-electronics` (fait) ;
- **Public** (GitHub Pages est gratuit pour un dépôt public ; un dépôt privé demande un compte payant).

## 2. Relier ce dossier au dépôt et pousser les sources (une seule fois)

Dans PowerShell (fait : le dépôt local est déjà relié à GitHub) :

```powershell
cd "C:\Users\theodore\OneDrive - CentraleSupelec\Travail\Enseignement\2026-2027\2A\SG6\SITE\teaching-power-electronics"
git add .
git status            # vérifier : pas de _site/, ni .quarto/, ni _site.zip
git commit -m "Cours onduleurs et redresseurs : présentation FR/EN, widgets, polycopié"
git push -u origin main
```

Remarque OneDrive : git fonctionne dans un dossier OneDrive, mais évite de travailler sur deux machines à la fois
sans `git pull` ; si OneDrive signale des conflits dans `.git/`, mettre la synchronisation en pause pendant les
commandes git.

## 3. Première publication

```powershell
quarto publish gh-pages
```

Quarto demande confirmation, rend tout le projet, crée la branche `gh-pages`, y pousse le site et écrit
`_publish.yml` : le versionner.

```powershell
git add _publish.yml
git commit -m "Configuration de publication"
git push
```

Puis sur GitHub : **Settings → Pages** : vérifier « Deploy from a branch », branche `gh-pages`, dossier `/ (root)`.
Le site est en ligne après une à deux minutes.

## 4. Mettre à jour le site

1. Modifier le français (`presentation.qmd`, `widgets/animations.html`, …).
2. Régénérer l'anglais (détails dans `AGENTS.md`, § 4) :
   ```powershell
   python outils/traduire_presentation.py --renumeroter   # si presentation.qmd a changé ; traduire les lignes listées
   python outils/traduire_presentation.py
   python outils/traduire_animations.py
   ```
3. Vérifier en local : `quarto preview presentation.qmd` (et `presentation-en.qmd`).
4. Versionner et publier :
   ```powershell
   git add -A
   git commit -m "Description de la modification"
   git push
   quarto publish gh-pages --no-prompt
   ```

## 5. En cas de problème

- « is not a website, manuscript or book project » : `_quarto.yml` doit contenir `type: website` (pas `default`).
- `quarto publish` refuse car des fichiers ne sont pas versionnés : faire le `git commit` avant.
- Page blanche ou widgets absents en ligne : vider le cache du navigateur ; vérifier que `site_libs/`
  est bien présent sur la branche `gh-pages`.
- Retirer le site : Settings → Pages → désactiver, ou supprimer la branche `gh-pages`.

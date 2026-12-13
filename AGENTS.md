# AGENTS.md : modifier et traduire la présentation

Guide destiné aux agents (et aux humains) qui reprennent ce dossier : cours d'électronique de puissance
« Conversion DC-AC : onduleurs, redresseurs » (CentraleSupélec, 2A, SG6, T. Cherrière).
Tout le contenu source est en **français** ; la version anglaise est **générée** par script.

## 1. Ce qu'il y a dans le dossier

| Chemin | Rôle |
|---|---|
| `presentation.qmd` | **Source principale** : diapos reveal.js en français (≈ 71 diapos) |
| `presentation-en.qmd` | **Généré**, ne pas modifier à la main (voir § 4) |
| `cours.qmd` | Polycopié HTML (ancienne version, widgets OJS de `widgets/_*.qmd`) |
| `animations_reserve.qmd` | Animations mises de côté pour d'autres cours |
| `widgets/animations.html` | **Tout le JavaScript des diapos** (animations, widgets interactifs, barre de navigation, bouton FR/EN), injecté par `include-after-body` |
| `widgets/animations-en.html` | **Généré** depuis `animations.html` (voir § 4) |
| `widgets/_groupe_dc.qmd` / `_groupe_dc-en.qmd` | Figure incluse dans la présentation (la version `-en` est générée) |
| `widgets/_helpers.qmd`, `widgets/_*.qmd` | Anciens widgets OJS (utilisés surtout par `cours.qmd`) |
| `charte/cs-revealjs.scss` | Thème des diapos (charte CentraleSupélec) + **tout le CSS des widgets** |
| `charte/` (autres) | Charte graphique, logos : voir `charte/README.md` |
| `figures/` | SVG exportés du polycopié LaTeX |
| `outils/traduire_presentation.py` | Génère `presentation-en.qmd` et `widgets/_groupe_dc-en.qmd` |
| `outils/trad/t1.py … t5.py` | Traductions ligne par ligne de `presentation.qmd` |
| `outils/trad/source.qmd` | Copie de `presentation.qmd` au moment de la dernière traduction (référence pour les décalages de lignes) |
| `outils/traduire_animations.py` | Génère `widgets/animations-en.html` (liste de paires fr → en) |
| `_quarto.yml` | Projet Quarto `type: website` ; sortie dans `docs/` |
| `index.qmd` | Racine du site : redirige vers `presentation.html` (page de garde) |
| `docs/` | Rendu HTML publié par GitHub Pages (branche `main`, dossier `/docs`) : **versionné**, ne pas éditer à la main |

## 2. Rendu

Quarto ≥ 1.6 (testé avec 1.6.39), Python 3 pour les scripts de traduction.

```bash
quarto render                          # tout le projet → docs/
quarto render presentation.qmd         # une seule version
quarto preview presentation.qmd        # aperçu avec rechargement
```

Ouvrir `docs/presentation.html` **via un serveur HTTP** (`python3 -m http.server` dans `docs/`), pas en `file://`
(MathJax et les widgets OJS viennent d'un CDN).
Une erreur console « Cannot read properties of undefined (reading 'Config') » est connue et sans effet.

## 3. Modifier la présentation (français)

Règles de rédaction voulues par l'auteur :

- Français, phrases complètes, décimales avec virgule (`0{,}955` en LaTeX, `nb(x, n)` dans les widgets).
- **Titres de diapos : ne pas commencer par un article** (« Le », « La », « Les », « L' ») ; uniquement dans les titres.
- Chaque sous-partie commence par une diapo d'annonce : `## Titre {.annonce rubrique="Titre"}` ; son sommaire et la
  barre de navigation du bas se remplissent tout seuls (fonctions `annonces()` et `reperes()` de `animations.html`).
  Sections : `# I. Onduleurs {background-color="#B51227"}`, `# II. Redresseurs {background-color="#63003C"}`,
  `# Annexe {background-color="#4a4a4a"}`, conclusion `## À retenir {partie="Conclusion"}`.
- Liens internes : `[texte](#id)` vers une diapo qui porte `{#id}`. Les annexes ont un lien `[↩ retour](#id){.retour}`
  vers la diapo d'origine, et la diapo d'origine un lien `[…]{.lien-annexe}`.
- Animations pas à pas : `::: {.fragment fragment-index=N}` ; dans un SVG, `<g class="fragment" data-fragment-index="N">`.
- Notes de l'orateur : `::: {.notes}` (traduites aussi).
- **Place** : la diapo fait 1280 × 760 ; le bas est occupé par la barre de navigation. Tout texte qui déborde
  doit être raccourci (c'est la correction la plus fréquente, en français comme en anglais).

Widgets (`widgets/animations.html`) :

- Une classe JS par widget (`Pont`, `Chronogramme`, `DemiPont`, `OnduleurTri`, `SpectreMLI`, `MLITri`, `ReseauPQ`,
  `PD3`, `PD3T`, `Mixte`, `Dodeca`, …), instanciée dans `demarrer()` sur un conteneur de la diapo,
  par exemple `<div class="reseau-pq" data-prevent-swipe></div>`.
- Aides communes : `bouton(parent, texte, action)`, `nb(x, n)` (nombre formaté), motif `curseur(nom, clé, min, max, pas)`.
- Les widgets animés exposent `section` et `avancer(dt)` et sont ajoutés à `suivis` : seule la diapo courante est animée.
- Le CSS correspondant est dans `charte/cs-revealjs.scss` (chercher le nom de classe du widget).
- Le logo et le bouton FR/EN sont déplacés dans `.reveal .slides` pour suivre l'échelle des diapos
  (`.slides` a `pointer-events: none` : tout élément cliquable qu'on y ajoute doit remettre `pointer-events: auto`).

## 4. Traduire en anglais (après toute modification)

La version anglaise n'est **jamais** éditée directement : on modifie le français puis on régénère.

### 4.1 Diapos : `outils/traduire_presentation.py`

Les traductions sont des dictionnaires `T` dans `outils/trad/t*.py` : clé = numéro de ligne de `presentation.qmd`,
valeur = soit la **ligne anglaise complète**, soit une **liste de paires** `(fr, en)` remplacées dans la ligne
(pratique pour les longues lignes SVG : on ne remplace que les textes).

```bash
python3 outils/traduire_presentation.py                # génère ; refuse si presentation.qmd a changé
python3 outils/traduire_presentation.py --renumeroter  # après une modification du français
```

Procédure après une modification de `presentation.qmd` :

1. `--renumeroter` : les clés des lignes inchangées sont décalées automatiquement, celles des lignes modifiées
   sont supprimées, `source.qmd` est mis à jour, et le script **liste les lignes à (re)traduire** avec leur numéro.
2. Ajouter ces traductions dans un des `outils/trad/t*.py` (n'importe lequel ; numéros de la version actuelle).
3. Relancer sans option : 0 erreur attendue. Le script signale aussi les lignes qui contiennent encore des accents
   (hors commentaires) ; les seules attendues sont le nom de l'auteur, « CentraleSupélec » et un commentaire HTML.
4. `quarto render presentation-en.qmd`, puis vérifier visuellement (l'anglais est souvent plus long, § 6).

Le script applique aussi des remplacements globaux (`G` dans le script) : titre, sous-titre, `lang: en`,
`include-after-body: widgets/animations-en.html`, include de `_groupe_dc-en.qmd`, `{,}` → `.`, textes `aria-label`.
Un nouveau `aria-label` ou une nouvelle figure incluse doivent y être ajoutés.

### 4.2 Widgets : `outils/traduire_animations.py`

Liste `P` de paires `(fr, en)` appliquées dans l'ordre à `widgets/animations.html` ; supprime aussi le
`.replace(".", ",")` des nombres (point décimal en anglais).

```bash
python3 outils/traduire_animations.py
```

- « Paires introuvables » : le texte français a changé, corriger la paire.
- « lignes à vérifier » : lignes avec des accents encore présentes (les 2 restantes sont un commentaire et le
  titre du bouton FR/EN, normales). **Les textes sans accent ne sont pas détectés** : après l'ajout d'un widget,
  chercher aussi les libellés (`bouton(`, `curseur(`, `append("`, `textContent =`, `aria-label`, `" : "`).
- Une paire doit être **unique et assez longue** pour ne pas toucher le code (noms de classes et variables sont
  en français : ne jamais traduire un mot isolé comme `charge` ou `onde`).

### 4.3 Bouton FR/EN

Créé par `langue()` dans `animations.html`, à gauche du logo, sur toutes les diapos des deux versions.
La langue est lue dans `<html lang>`. Il garde la diapo courante **par ses indices** (`#/h/v`), car les identifiants
générés par Quarto à partir des titres diffèrent entre les langues. Les deux versions doivent donc garder
**exactement la même structure de diapos** (même nombre, même ordre, mêmes piles verticales) : c'est le cas
tant qu'on ne traduit que le texte.

## 5. Publication

Voir `PUBLIER.md` : `quarto render` complet, puis commit et push de `docs/` avec les sources (GitHub Desktop).
Ne pas utiliser `quarto publish`.

## 6. Vérifier et pièges connus

- **Débordements** : après rendu, parcourir les diapos dans les deux langues (toutes les étapes de fragments).
  Avec Playwright : `Reveal.getSlides()`, `Reveal.getIndices(s)`, puis `Reveal.slide(h, v, 99)` ; attention,
  les diapos de section forment des **piles verticales** (`v` ≠ 0), il faut passer `v`.
- Le thème est recompilé à chaque rendu dans `docs/site_libs/revealjs/dist/theme/quarto-<hash>.css`
  (le hash change avec le SCSS).
- `outils/trad/t*.py` : chaînes Python normales, donc **doubler les antislashs** LaTeX (`\\frac`, `\\;`).
- Les clés de `T` sont des numéros de ligne : ne pas éditer `outils/trad/source.qmd` à la main.
- Vocabulaire retenu en anglais : onduleur assisté → *line-commutated inverter*, pont mixte → *half-controlled bridge*,
  dodécaphasé → *12-pulse*, gradateur → *AC controller*, hacheur → *DC-DC converter*, MLI → *PWM*,
  bande morte → *dead time*, tension simple / composée → *phase / line-to-line voltage*, roue libre → *freewheeling*.
- Les noms de fichiers, classes CSS, identifiants de diapos et variables JS restent en français dans les deux versions.

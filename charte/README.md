# Charte graphique CentraleSupélec pour Quarto

D'après le Brandbook CentraleSupélec 2025.

| Fichier | Rôle |
|---|---|
| `cs-html.scss` | Thème Quarto pour le format `html` (à combiner avec `cosmo`) |
| `cs-revealjs.scss` | Thème Quarto pour les diapos `revealjs` |
| `cs.css` | CSS autonome : variables `--cs-*`, polices, classes utilitaires |
| `logo-cs-horizontal.png`, `logo-cs-vertical.png` | Logos co-brandés CentraleSupélec / Université Paris-Saclay (extraits du brandbook, fond transparent) |

## Activation

Polycopié HTML (`cours.qmd`) :

```yaml
format:
  html:
    theme: [cosmo, charte/cs-html.scss]
```

Diapos (`presentation.qmd`) :

```yaml
format:
  revealjs:
    theme: [default, charte/cs-revealjs.scss]
    logo: charte/logo-cs-horizontal.png
```

Diapo de section : `# I. Onduleurs {background-color="#B51227"}` (rouge) ou `#63003C` (prune).

CSS seul (autre page HTML, ou en complément) : `css: charte/cs.css`.

## Palette

Principales : rouge `#B51227`, prune `#63003C`, lavande `#967DAB`.
Secondaires : rose `#F5B5D2`, mauve `#BB7CB3`, turquoise clair `#88CDD3`, turquoise `#00ACA9`,
jaune `#FBBC43`, or `#F7A600`, orange clair `#F07F3C`, orange `#E84E0F`.

Règle du brandbook : garder le rouge et l'associer à une autre teinte principale.

## Typographies (web)

Titres : **Aleo** ; texte : **Open Sans** (Google Fonts, chargées automatiquement).
Hors ligne, repli sur Times New Roman / Arial (versions « bureautique » de la charte).

## Classes utilitaires

`.alert`, `.result`, `.small`, `.cs-dot` (pastille or), `.text-cs-<teinte>`, `.bg-cs-<teinte>`
(teintes : rouge, prune, lavande, rose, mauve, turquoise-cl, turquoise, jaune, or, orange-cl, orange).

## Logo

Ne pas déformer ni recolorer. Taille minimale : 3 cm de large (vertical), 5,6 cm (horizontal).
Diapos : logo centré sur la page de titre, en haut à droite ensuite (numéro en bas à droite) ;
le thème le masque sur les diapos à fond de couleur.

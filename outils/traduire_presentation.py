"""Génère presentation-en.qmd (et widgets/_groupe_dc-en.qmd) à partir de la version française.

Les traductions sont dans outils/trad/t*.py : dictionnaire T, clé = numéro de ligne de
outils/trad/source.qmd (copie de presentation.qmd au moment de la dernière traduction),
valeur = ligne anglaise complète ou liste de paires (fr, en) remplacées dans la ligne.

Usage :
  python3 outils/traduire_presentation.py               génère, ou s'arrête si presentation.qmd a changé
  python3 outils/traduire_presentation.py --renumeroter  après une modification de presentation.qmd :
      renumérote les clés de outils/trad/t*.py (lignes inchangées), supprime celles des lignes modifiées,
      met à jour source.qmd et liste les lignes à (re)traduire ; ajouter ensuite leurs traductions
      (numéros de la NOUVELLE version) dans outils/trad/t*.py puis relancer sans option.
"""
import re, sys, difflib
from pathlib import Path

racine = Path(__file__).resolve().parent.parent
src = (racine / "presentation.qmd").read_text(encoding="utf-8").split("\n")
ref_f = racine / "outils/trad/source.qmd"
if not ref_f.exists():
    ref_f.write_text("\n".join(src), encoding="utf-8")
ref = ref_f.read_text(encoding="utf-8").split("\n")

fichiers = sorted((racine / "outils/trad").glob("t*.py"))
def charger(f):
    # exec du source (pas d'import) : évite un cache __pycache__ périmé après --renumeroter
    d = {}; exec(f.read_text(encoding="utf-8"), d)
    return d["T"]
TT = {f: charger(f) for f in fichiers}

def a_traduire(l):
    """Ligne qui contient du texte (hors balises, maths, commentaires) : candidate à la traduction."""
    t = re.sub(r"<!--.*?-->|<[^>]*>|\$[^$]*\$|\{[^}]*\}", " ", l)
    return re.search(r"[A-Za-zÀ-ÿ]{3,}", t) and not re.fullmatch(r"\s*(:::|```).*", l)

if ref != src:
    sm = difflib.SequenceMatcher(None, ref, src, autojunk=False)
    corresp, nouvelles = {}, []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): corresp[i1 + k + 1] = j1 + k + 1
        elif op in ("replace", "insert"):
            nouvelles += [j + 1 for j in range(j1, j2) if a_traduire(src[j])]
    if "--renumeroter" not in sys.argv:
        print("presentation.qmd a changé depuis la dernière traduction : lancer avec --renumeroter")
        sys.exit(1)
    perdues = 0
    for f, T in TT.items():
        T2 = {corresp[n]: v for n, v in T.items() if n in corresp}
        perdues += len(T) - len(T2)
        lignes = ["T = {"] + [f"{n}: {v!r}," for n, v in sorted(T2.items())] + ["}", ""]
        f.write_text("\n".join(lignes), encoding="utf-8")
    ref_f.write_text("\n".join(src), encoding="utf-8")
    print(f"Clés renumérotées ; {perdues} traduction(s) de lignes modifiées supprimée(s).")
    print("Lignes à (re)traduire (numéros de presentation.qmd actuel) :")
    for n in nouvelles: print(f"{n}: {src[n - 1]}")
    sys.exit(0)

T = {}
for t in TT.values(): T.update(t)

out = list(src)
erreurs = []
for n, v in T.items():
    l = out[n - 1]
    if isinstance(v, str):
        out[n - 1] = v
    else:
        for fr, en in v:
            if fr not in l: erreurs.append(f"{n}: « {fr} » introuvable")
            l = l.replace(fr, en, 1)
        out[n - 1] = l

txt = "\n".join(out)

# en-tête, inclusions, attributs
G = [
    ('title: "Électronique de puissance"', 'title: "Power electronics"'),
    ('subtitle: "Conversion DC-AC : onduleurs, redresseurs"', 'subtitle: "DC-AC conversion: inverters, rectifiers"'),
    ("lang: fr", "lang: en"),
    ("include-after-body: widgets/animations.html", "include-after-body: widgets/animations-en.html"),
    ("{{< include widgets/_groupe_dc.qmd >}}", "{{< include widgets/_groupe_dc-en.qmd >}}"),
    ("{,}", "."),
    (">1,35 U<", ">1.35 U<"), (">−1,35 U<", ">−1.35 U<"),
    # textes alternatifs des figures
    ('aria-label="Boucle des conversions : hacheur (DC vers DC), onduleur (DC vers AC), gradateur et cyclo-convertisseur (AC vers AC), redresseur (AC vers DC)"', 'aria-label="Conversion loop: DC-DC converter (DC to DC), inverter (DC to AC), AC voltage controller and cycloconverter (AC to AC), rectifier (AC to DC)"'),
    ('aria-label="Sources de tension : source idéale, batterie, condensateur, réseau alternatif"', 'aria-label="Voltage sources: ideal source, battery, capacitor, AC grid"'),
    ('aria-label="Sources de courant : source idéale, inductance, charge R-L"', 'aria-label="Current sources: ideal source, inductor, R-L load"'),
    ('aria-label="Symbole et caractéristique idéale de la diode"', 'aria-label="Symbol and ideal characteristic of the diode"'),
    ('aria-label="Symbole et caractéristique idéale du thyristor"', 'aria-label="Symbol and ideal characteristic of the thyristor"'),
    ('aria-label="Symbole et caractéristique idéale de l\'IGBT"', 'aria-label="Symbol and ideal characteristic of the IGBT"'),
    ('aria-label="Symbole et caractéristique idéale du MOSFET à canal N"', 'aria-label="Symbol and ideal characteristic of the N-channel MOSFET"'),
    ('aria-label="Symbole et caractéristique idéale de l\'IGBT avec diode antiparallèle"', 'aria-label="Symbol and ideal characteristic of the IGBT with antiparallel diode"'),
    ('aria-label="Chaîne de conversion d\'un véhicule électrique : batterie, hacheur, onduleur triphasé, machine"', 'aria-label="Electric vehicle conversion chain: battery, DC-DC converter, three-phase inverter, machine"'),
    ('aria-label="Voiture électrique : batterie dans le plancher, onduleur et machine à l\'avant"', 'aria-label="Electric car: battery in the floor, inverter and machine at the front"'),
    ('aria-label="Panneau photovoltaïque, hacheur MPPT, bus continu, onduleur, réseau"', 'aria-label="Photovoltaic panel, MPPT DC-DC converter, DC bus, inverter, grid"'),
    ('aria-label="Pont en H interactif : cliquer sur les interrupteurs pour les ouvrir ou les fermer"', 'aria-label="Interactive H bridge: click the switches to turn them on or off"'),
    ('aria-label="Créneau plus ou moins E et son carré, constant et égal à E au carré"', 'aria-label="Square wave plus or minus E and its square, constant and equal to E squared"'),
    ('aria-label="Fonction impaire, symétrique par rapport à l’origine"', 'aria-label="Odd function, symmetric about the origin"'),
    ('aria-label="Fonction paire, symétrique par rapport à l’axe vertical"', 'aria-label="Even function, symmetric about the vertical axis"'),
    ('aria-label="Symétrie de glissement : opposé après une demi-période"', 'aria-label="Half-wave symmetry: opposite after half a period"'),
    ('aria-label="Fonction symétrique par rapport au quart de période"', 'aria-label="Function symmetric about the quarter period"'),
    ('aria-label="Créneau plus ou moins E et son fondamental d\'amplitude 4E sur pi"', 'aria-label="Square wave plus or minus E and its fundamental of amplitude 4E over pi"'),
    ('aria-label="Spectres de la tension et du courant, en pleine onde et en MLI, avec le gain de la charge R-L, en échelle linéaire ou en décibels"', 'aria-label="Voltage and current spectra, full-wave and PWM, with the R-L load gain, on a linear or decibel scale"'),
    ('aria-label="Schéma bloc : la modulante et la porteuse entrent dans un comparateur, dont la sortie commande K1 et K2, et son complément K3 et K4"', 'aria-label="Block diagram: the modulating wave and the carrier enter a comparator, whose output drives K1 and K2, and its complement K3 and K4"'),
    ('aria-label="Tension composée à trois niveaux, origine au centre du palier positif, et son fondamental d\'amplitude 2 racine de 3 E sur pi"', 'aria-label="Three-level line-to-line voltage, origin at the centre of the positive step, and its fundamental of amplitude 2 root 3 E over pi"'),
    ('aria-label="Tension simple à quatre niveaux, origine au centre du palier 2E/3, et son fondamental d\'amplitude 2E sur pi"', 'aria-label="Four-level phase voltage, origin at the centre of the 2E/3 step, and its fundamental of amplitude 2E over pi"'),
    ('aria-label="Le réseau alternatif alimente, par un redresseur, un téléphone, un ordinateur et un électrolyseur"', 'aria-label="The AC grid supplies, through a rectifier, a phone, a computer and an electrolyser"'),
    ('aria-label="Éolienne : chaîne alternatif, continu, alternatif"', 'aria-label="Wind turbine: AC, DC, AC chain"'),
    ('aria-label="Éolienne à machine asynchrone à double alimentation : stator relié au réseau, rotor relié par deux convertisseurs"', 'aria-label="Wind turbine with doubly fed induction generator: stator connected to the grid, rotor connected through two converters"'),
    ('aria-label="Éolienne à machine synchrone : toute la puissance du stator passe par deux convertisseurs"', 'aria-label="Wind turbine with synchronous machine: all the stator power flows through two converters"'),
    ('aria-label="Signal périodique et sa moyenne : les aires au-dessus et au-dessous de la moyenne sont égales"', 'aria-label="Periodic signal and its average: the areas above and below the average are equal"'),
    ('aria-label="Tension de sortie du pont de Graetz et sa valeur moyenne"', 'aria-label="Output voltage of the Graetz bridge and its average value"'),
    ('aria-label="Tension de sortie du pont triphasé sur le canevas des tensions simples et composées, intervalle de calcul de la moyenne"', 'aria-label="Output voltage of the three-phase bridge over the phase and line-to-line voltages, interval used to compute the average"'),
    ('aria-label="Tension de sortie du pont à thyristors sur le canevas, intervalle de calcul de la moyenne décalé du retard"', 'aria-label="Output voltage of the thyristor bridge over the voltages, averaging interval shifted by the delay"'),
    ('aria-label="Tension moyenne en fonction du retard à l\'amorçage : positive avant 90 degrés, négative ensuite"', 'aria-label="Average voltage versus firing delay: positive before 90 degrees, negative after"'),
    ('aria-label="Onduleur, source de tension Vac, relié au réseau, source de tension Vgrid, par une inductance de ligne de réactance X"', 'aria-label="Inverter, voltage source Vac, connected to the grid, voltage source Vgrid, through a line inductor of reactance X"'),
]
for fr, en in G:
    if fr not in txt: erreurs.append(f"global : « {fr[:70]} » introuvable")
    txt = txt.replace(fr, en)
# aria-labels longs (coupés à l'affichage) : HVDC
txt = re.sub(r'aria-label="Liaison HVDC : [^"]*"', 'aria-label="HVDC link: grid, transformer, thyristor bridge, DC cables, thyristor bridge, transformer, grid"', txt)
txt = re.sub(r'aria-label="Coût d\'une liaison en fonction de la distance[^"]*"', 'aria-label="Cost of a link versus distance: DC becomes cheaper beyond a break-even distance"', txt)
(racine / "presentation-en.qmd").write_text(txt, encoding="utf-8")

# groupe moteur-génératrice
g = (racine / "widgets/_groupe_dc.qmd").read_text(encoding="utf-8")
for fr, en in [
    ('aria-label="Réseau continu U1, machine à courant continu en moteur, arbre, machine à courant continu en génératrice, réseau continu U2"', 'aria-label="DC network U1, DC machine as motor, shaft, DC machine as generator, DC network U2"'),
    (">réseau 1<", ">grid 1<"), (">réseau 2<", ">grid 2<"), (">moteur<", ">motor<"), (">génératrice<", ">generator<"),
    (">électrique<", ">electrical<"), (">liaison mécanique<", ">mechanical link<")]:
    if fr not in g: erreurs.append(f"_groupe_dc : « {fr[:60]} » introuvable")
    g = g.replace(fr, en)
(racine / "widgets/_groupe_dc-en.qmd").write_text(g, encoding="utf-8")

for e in erreurs: print(e)
# lignes encore en français (heuristique : accents hors commentaires HTML et notes déjà traduites)
reste = [f"{i}: {l.strip()[:150]}" for i, l in enumerate(txt.split("\n"), 1)
         if re.search(r"[éèàùçêâîôûÉÀ]", re.sub(r"<!--.*?-->", "", l)) and not l.strip().startswith("<!--")]
print(f"{len(erreurs)} erreurs, {len(reste)} lignes avec accents")
for r in reste: print(r)

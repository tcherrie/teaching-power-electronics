#!/usr/bin/env python3
"""Génère widgets/animations-en.html à partir de widgets/animations.html.

Chaque paire (fr, en) remplace un texte affiché. Après une modification des textes
français, relancer :  python3 outils/traduire_animations.py
Le script signale les paires introuvables et les textes à accents restants.
"""
import re, sys, pathlib
racine = pathlib.Path(__file__).resolve().parent.parent
src = (racine / "widgets/animations.html").read_text(encoding="utf-8")

P = [
# --- composants (diode, thyristor, IGBT, MOSFET) ---
("La diode est bloquée : elle supporte v < 0.", "The diode is blocking: it withstands v < 0."),
('"La diode conduit."', '"The diode conducts."'),
("Point d'origine.", "Origin."),
("Amorcé : il reste fermé sans impulsion, jusqu'à i = 0.", "Triggered: it stays on without a pulse, until i = 0."),
("Bloqué avec v > 0 : il attend une impulsion.", "Blocking with v > 0: it waits for a pulse."),
("Bloqué : avec v ≤ 0, l'impulsion est sans effet.", "Blocking: with v ≤ 0, the pulse has no effect."),
("Claquage inverse : l'IGBT est détruit !", "Reverse breakdown: the IGBT is destroyed!"),
("v < 0 : il ne conduit pas, même commandé.", "v < 0: it does not conduct, even when driven."),
("Fermé : le courant passe de C vers E.", "On: current flows from C to E."),
("Ouvert : il supporte v > 0.", "Off: it withstands v > 0."),
("Fermé : le canal conduit aussi en inverse.", "On: the channel also conducts in reverse."),
("Fermé : le courant passe par le canal.", "On: current flows through the channel."),
("Grille à 0, mais i < 0 : la diode parasite conduit.", "Gate at 0, but i < 0: the body diode conducts."),
("i < 0 : la diode conduit, quelle que soit la commande.", "i < 0: the diode conducts, whatever the command."),
("i > 0 : l'IGBT conduit.", "i > 0: the IGBT conducts."),
("BOUM !", "BANG!"),
('lab.append("Source ");', 'lab.append("Source ");'),
("Tension de la source extérieure", "External source voltage"),
("Impulsion de gâchette", "Gate pulse"),
("Remplacer l'IGBT", "Replace the IGBT"),
('"Ouvrir"', '"Turn off"'),
('"Fermer"', '"Turn on"'),
("Composant hors service", "Component destroyed"),
# --- pont en H et véhicule ---
("Cliquer sur K. ", "Click on K. "),
("Bras complémentaires", "Complementary legs"),
('"Courant : i > 0"', '"Current: i > 0"'),
('"Courant : i < 0"', '"Current: i < 0"'),
("COURT-CIRCUIT = INTERDIT", "SHORT CIRCUIT = FORBIDDEN"),
("les deux bras court-circuitent E", "both legs short-circuit E"),
('"K₁ et K₄" : "K₃ et K₂"} fermés : E en court-circuit', '"K₁ and K₄" : "K₃ and K₂"} on: E short-circuited'),
("CIRCUIT OUVERT = INTERDIT", "OPEN CIRCUIT = FORBIDDEN"),
("le courant de la charge n'a plus de chemin", "the load current has no path left"),
("la source fournit de l'énergie à la charge", "the source supplies energy to the load"),
("la charge renvoie de l'énergie à la source", "the load returns energy to the source"),
("roue libre : la source ne débite pas", "freewheeling: the source delivers no current"),
('["Traction", 1], ["Freinage récupératif", -1], ["Arrêt", 0]', '["Traction", 1], ["Regenerative braking", -1], ["Stop", 0]'),
('"moteur" : s < 0 ? "génératrice" : "à l\'arrêt"', '"motor" : s < 0 ? "generator" : "stopped"'),
("énergie : batterie → roues", "energy: battery → wheels"),
("énergie : roues → batterie", "energy: wheels → battery"),
("pas d'échange d'énergie\"", "no energy exchange\""),
# --- chronogramme pleine onde (diapo commande pleine onde) ---
("harmoniques de ${ind(\"v\", \"s\")}", "harmonics of ${ind(\"v\", \"s\")}"),
("Points de fonctionnement des interrupteurs et harmoniques de la tension", "Switch operating points and voltage harmonics"),
('"Lecture"', '"Play"'),
("fermé</text>`", "on</text>`"),
("charge <b>résistive</b> : i et v en phase", "<b>resistive</b> load: i and v in phase"),
("charge plutôt <b>inductive</b> : i en retard sur v", "rather <b>inductive</b> load: i lags v"),
("charge plutôt <b>capacitive</b> : i en avance sur v", "rather <b>capacitive</b> load: i leads v"),
("i<sub>K</sub> &gt; 0 dans les interrupteurs fermés", "i<sub>K</sub> &gt; 0 in the on-state switches"),
("i<sub>K</sub> &gt; 0 dans l'interrupteur fermé", "i<sub>K</sub> &gt; 0 in the on-state switch"),
("</span> roue libre'", "</span> freewheeling'"),
('e = ferme ? "fermé" : "ouvert"', 'e = ferme ? "on" : "off"'),
# --- charge R-L, bandes mortes, récapitulatif ---
("Chronogramme de la commande, de la tension et du courant dans la charge R-L", "Timing diagram of the command, voltage and current in the R-L load"),
("Pont complet à IGBT et diodes antiparallèles, chemin du courant", "IGBT full bridge with antiparallel diodes, current path"),
("Spectres de la tension et du courant, en pourcentage du fondamental", "Voltage and current spectra, as a percentage of the fundamental"),
('"Bande morte"', '"Dead time"'),
('"Charge : Lω/R"', '"Load: Lω/R"'),
(">fermés</text>", ">on</text>"),
("Tension (% du fondamental)", "Voltage (% of fundamental)"),
("Courant (% du fondamental)", "Current (% of fundamental)"),
("courant crête", "peak current"),
("</b> en tension → <b>", "</b> in voltage → <b>"),
("</b> en courant (pointillés : spectre de la tension, avant filtrage)", "</b> in current (dotted: voltage spectrum, before filtering)"),
("conduisent` : \"aucun composant ne conduit\"", "conduct` : \"no component conducts\""),
(", l'énergie revient vers la source", ", energy flows back to the source"),
(", la source alimente la charge", ", the source supplies the load"),
("Sans bande morte : risque de court-circuit à chaque commutation", "No dead time: risk of short circuit at each switching"),
("% de T : le courant s'annule pendant t<sub>m</sub>, <b>tension déformée</b>", "% of T: the current vanishes during t<sub>m</sub>, <b>distorted voltage</b>"),
("% de T : les diodes maintiennent v<sub>s</sub>, <b>aucun effet</b> sur la tension ni sur le courant", "% of T: the diodes hold v<sub>s</sub>, <b>no effect</b> on voltage or current"),
("les diodes conduisent ${nb(this.r.t0 * 180 / P, 0)}° par demi-période", "the diodes conduct ${nb(this.r.t0 * 180 / P, 0)}° per half period"),
# --- MLI ---
("Porteuse et modulante, tension et courant de la charge", "Carrier and modulating wave, load voltage and current"),
("Spectres de la tension et du courant", "Voltage and current spectra"),
('"Voir la pleine onde"', '"Show full wave"'),
('"Voir la MLI"', '"Show PWM"'),
('"Tension", r.thdv', '"Voltage", r.thdv'),
('"Courant", r.thdi', '"Current", r.thdi'),
("<b>MLI</b> : m =", "<b>PWM</b>: m ="),
('"<b>Pleine onde</b>"', '"<b>Full wave</b>"'),
(" · fondamental ${nb(r.V1, 2)} E · THD du courant : <b>", " · fundamental ${nb(r.V1, 2)} E · current THD: <b>"),
(" (pleine onde : ${pc(pleine.thdi)})", " (full wave: ${pc(pleine.thdi)})"),
('groupe("Afficher", [["tension", false], ["courant", true]], "courant");', 'groupe("Show", [["voltage", false], ["current", true]], "courant");'),
('groupe("Échelles", [["linéaires", false], ["log (dB)", true]], "echelle");', 'groupe("Scales", [["linear", false], ["log (dB)", true]], "echelle");'),
('THD ${this.courant ? "courant" : "tension"} =', 'THD ${this.courant ? "current" : "voltage"} ='),
(">gain charge R-L</text>", ">R-L load gain</text>"),
('panneau(0, "Pleine onde", this.po)', 'panneau(0, "Full wave", this.po)'),
("`MLI (f<tspan", "`PWM (f<tspan"),
("m = 0,8)</tspan>", "m = 0.8)</tspan>"),
("barres pleines : courant · pointillés : tension (avant filtrage)", "solid bars: current · dotted: voltage (before filtering)"),
("amplitudes rapportées au fondamental de la pleine onde, 4E/π", "amplitudes relative to the full-wave fundamental, 4E/π"),
# --- MLI triphasée ---
("MLI triphasée : porteuse et trois modulantes, tension composée, tension simple et courant de ligne", "Three-phase PWM: carrier and three modulating waves, line-to-line voltage, phase voltage and line current"),
("Spectres de la tension simple et du courant de ligne", "Phase voltage and line current spectra"),
(">mod. A</text>", ">mod. A</text>"),
("k (harm. 3)", "k (3rd harm.)"),
('"Tension simple", r.thdv', '"Phase voltage", r.thdv'),
('"Courant de ligne", r.thdi', '"Line current", r.thdi'),
("· crête des modulantes", "· modulating peak"),
('<b style="color:#B51227">surmodulation</b>', '<b style="color:#B51227">overmodulation</b>'),
(" · fondamental <b>${nb(r.V1, 3)} E</b> (pleine onde ${nb(pleine.V1, 3)} E) · THD du courant <b>${pc(r.thdi)}</b> (pleine onde ${pc(pleine.thdi)})",
 " · fundamental <b>${nb(r.V1, 3)} E</b> (full wave ${nb(pleine.V1, 3)} E) · current THD <b>${pc(r.thdi)}</b> (full wave ${pc(pleine.thdi)})"),
# --- réseau ---
("Diagramme de Fresnel : tension du réseau, tension de l'onduleur, chute jXI, courant, angles δ et φ, images de P et de Q", "Phasor diagram: grid voltage, inverter voltage, jXI drop, current, angles δ and φ, images of P and Q"),
('modes.append("Régler : ");', 'modes.append("Set: ");'),
('[["δ et V_ac / V_grid", "dv"], ["P et Q", "pq"]]', '[["δ and V_ac / V_grid", "dv"], ["P and Q", "pq"]]'),
("<b>P &gt; 0</b> : l'onduleur fournit de l'énergie au réseau", "<b>P &gt; 0</b>: the inverter supplies energy to the grid"),
("<b>P &lt; 0</b> : le convertisseur prélève de l'énergie (redresseur)", "<b>P &lt; 0</b>: the converter draws energy (rectifier)"),
("P = 0 : pas d'échange d'énergie active", "P = 0: no active energy exchange"),
("<b>Q &gt; 0</b> : il fournit du réactif (<i>I</i> en retard sur <i>V</i><sub>grid</sub>)", "<b>Q &gt; 0</b>: it supplies reactive power (<i>I</i> lags <i>V</i><sub>grid</sub>)"),
("<b>Q &lt; 0</b> : il absorbe du réactif (<i>I</i> en avance sur <i>V</i><sub>grid</sub>)", "<b>Q &lt; 0</b>: it absorbs reactive power (<i>I</i> leads <i>V</i><sub>grid</sub>)"),
("Q = 0 : facteur de puissance unitaire", "Q = 0: unity power factor"),
("grandeurs réduites : V<sub>grid</sub> = 1, X = 0,5", "per-unit values: V<sub>grid</sub> = 1, X = 0.5"),
# --- demi-pont et onduleur triphasé ---
("Demi-pont : deux sources E/2 de point milieu M, un bras K1 K4, chemin du courant", "Half bridge: two E/2 sources with midpoint M, one leg K1 K4, current path"),
(">charge</text>", ">load</text>"),
(" fermé</b> : v<sub>s</sub> = ", " on</b>: v<sub>s</sub> = "),
('E/2, la source du ${haut ? "haut" : "bas"} ${p ? "alimente la charge" : "récupère de l\'énergie"}', 'E/2, the ${haut ? "upper" : "lower"} source ${p ? "supplies the load" : "recovers energy"}'),
(">bras ${nom}</text>", ">leg ${nom}</text>"),
("Onduleur triphasé : trois demi-ponts sur la même source à point milieu M, charge formée de trois sources de courant couplées en étoile de neutre N", "Three-phase inverter: three half bridges on the same midpoint source M, load made of three star-connected current sources with neutral N"),
("Chronogramme : interrupteurs fermés de chaque bras, tensions et courants de phase", "Timing diagram: on-state switches of each leg, phase voltages and currents"),
('s2.textContent = "Afficher : ";', 's2.textContent = "Show: ";'),
('["fond", "fondamental"]', '["fond", "fundamental"]'),
("Fermés : <b>${fermes}</b>", "On: <b>${fermes}</b>"),
("bras A : i<sub>K</sub> &gt; 0", "leg A: i<sub>K</sub> &gt; 0"),
# --- redresseurs ---
('"Charge :"', '"Load:"'),
('aria-label="Pulsation normalisée"', 'aria-label="Normalized angular frequency"'),
('"Pulsation ω" : RC ? "Pulsation ω / (1/RC) =" : "Pulsation ω / (R/L) ="', '"Angular frequency ω" : RC ? "Angular frequency ω / (1/RC) =" : "Angular frequency ω / (R/L) ="'),
(">D conduit</text>", ">D on</text>"),
("`D conduit pendant ${nb((r.b - r.a) * 180 / P, 0)}° sur 360°`", "`D conducts for ${nb((r.b - r.a) * 180 / P, 0)}° out of 360°`"),
(" · ondulation de u : ", " · ripple of u: "),
('"<b>D conduit</b> : u = v, " : "<b>D bloquée</b> : i = 0, "', '"<b>D on</b>: u = v, " : "<b>D off</b>: i = 0, "'),
('"le courant suit la tension" : "u = 0, la diode supporte v < 0"', '"the current follows the voltage" : "u = 0, the diode withstands v < 0"'),
('"u = 0, la diode supporte v < 0" : t < P ? "la source alimente la charge" : "L maintient le courant alors que v < 0 : <b>u est négative</b>"', '"u = 0, the diode withstands v < 0" : t < P ? "the source supplies the load" : "L keeps the current flowing while v < 0: <b>u is negative</b>"'),
('"C se décharge dans R, u > v" : e.iC > 0 ? "la source alimente R et recharge C" : "C commence à se décharger dans R"', '"C discharges into R, u > v" : e.iC > 0 ? "the source supplies R and recharges C" : "C starts discharging into R"'),
("Pont de Graetz monophasé : quatre diodes, source alternative, charge, chemin du courant", "Single-phase Graetz bridge: four diodes, AC source, load, current path"),
("Chronogramme gradué en angle", "Timing diagram graduated in angle"),
(">cathodes communes</text>", ">common cathodes</text>"),
(">anodes communes</text>", ">common anodes</text>"),
('"Fondamental"', '"Fundamental"'),
('"D₁ et D₂" : "D₃ et D₄"} conduisent', '"D₁ and D₂" : "D₃ and D₄"} conduct'),
('</span>conduit <span class="cle-d non"></span>bloquée', '</span>on <span class="cle-d non"></span>off'),
("Pont de diodes triphasé : trois sources, six diodes, charge, chemin du courant", "Three-phase diode bridge: three sources, six diodes, load, current path"),
("Chronogramme : tensions simples et leurs opposées en traits pleins, tensions composées en pointillés, tension de sortie", "Timing diagram: phase voltages and their opposites (solid), line-to-line voltages (dotted), output voltage"),
("Chronogramme : diodes qui conduisent, tension simple et courant d'entrée d'une phase", "Timing diagram: conducting diodes, phase voltage and input current of one phase"),
('l.textContent = "Phase :";', 'l.textContent = "Phase:";'),
('["Simples (traits pleins)", ".c-simples"], ["Composées (pointillés)", ".c-composees"], ["Sortie u", ".c-sortie"]', '["Phase (solid)", ".c-simples"], ["Line-to-line (dotted)", ".c-composees"], ["Output u", ".c-sortie"]'),
("`la plus haute : ${D(dh)} conduit,", "`the highest: ${D(dh)} conducts,"),
("`la plus basse : ${D(db)} conduit,", "`the lowest: ${D(db)} conducts,"),
("`entre les deux autres : ${D(this.HAUT[k])} et ${D(this.BAS[k])} bloquées,", "`between the other two: ${D(this.HAUT[k])} and ${D(this.BAS[k])} off,"),
(" la plus haute : <b>D<sub>${dh}</sub></b> conduit · ${i(l)} la plus basse : <b>D<sub>${db}</sub></b> conduit", " the highest: <b>D<sub>${dh}</sub></b> conducts · ${i(l)} the lowest: <b>D<sub>${db}</sub></b> conducts"),
("Pont triphasé à thyristors : trois sources, six thyristors avec leur gâchette, circuit d'amorçage, charge, chemin du courant", "Three-phase thyristor bridge: three sources, six thyristors with their gate, firing circuit, load, current path"),
(">Circuit d'amorçage</text>", ">Firing circuit</text>"),
("Chronogramme : canevas des tensions simples et composées, tension de sortie du pont à thyristors, tension du pont à diodes, angle de retard à l'amorçage", "Timing diagram: phase and line-to-line voltages, thyristor bridge output voltage, diode bridge voltage, firing delay angle"),
(">naturelle</text>", ">natural</text>"),
('"Pont à diodes et ψ"', '"Diode bridge and ψ"'),
("Chronogramme : thyristors qui conduisent, tension simple, courant d'entrée d'une phase et son fondamental", "Timing diagram: conducting thyristors, phase voltage, input current of one phase and its fundamental"),
("`${T(dh)} conduit,", "`${T(dh)} conducts,"),
("`${T(db)} conduit,", "`${T(db)} conducts,"),
("`${T(this.HAUT[k])} et ${T(this.BAS[k])} bloqués,", "`${T(this.HAUT[k])} and ${T(this.BAS[k])} off,"),
("<b>T<sub>${dh}</sub></b> et <b>T<sub>${db}</sub></b> conduisent ·", "<b>T<sub>${dh}</sub></b> and <b>T<sub>${db}</sub></b> conduct ·"),
("impulsion sur G<sub>${imp}</sub> : T<sub>${imp}</sub> s'amorce", "pulse on G<sub>${imp}</sub>: T<sub>${imp}</sub> turns on"),
("prochaine impulsion : G<sub>", "next pulse: G<sub>"),
("⟨u⟩ = 1,35 U × cos", "⟨u⟩ = 1.35 U × cos"),
("Pont mixte : trois thyristors à cathodes communes en haut, trois diodes à anodes communes en bas, charge, chemin du courant", "Half-controlled bridge: three common-cathode thyristors at the top, three common-anode diodes at the bottom, load, current path"),
("Chronogramme : potentiels des bornes POS et NEG sur les tensions simples, tension de sortie sur les tensions composées, courant de la phase A", "Timing diagram: POS and NEG potentials over the phase voltages, output voltage over the line-to-line voltages, phase A current"),
('["Composées (pointillés)", ".c-comp"], ["Courbes de sortie", ".c-sorties"]', '["Line-to-line (dotted)", ".c-comp"], ["Output curves", ".c-sorties"]'),
("<b>T<sub>${n}</sub></b> et <b>D<sub>${m}</sub></b> conduisent ·", "<b>T<sub>${n}</sub></b> and <b>D<sub>${m}</sub></b> conduct ·"),
('`même bras : <b style="color:#E84E0F">roue libre, u = 0</b>`', '`same leg: <b style="color:#E84E0F">freewheeling, u = 0</b>`'),
("Deux transformateurs Yy0 et Yd11 alimentant deux ponts de diodes triphasés en série, charge, chemin du courant", "Two transformers Yy0 and Yd11 feeding two three-phase diode bridges in series, load, current path"),
("Chronogramme : douze tensions composées, tensions de sortie des deux ponts et leur somme, courant d'entrée en escalier", "Timing diagram: twelve line-to-line voltages, output voltages of both bridges and their sum, staircase input current"),
('<text x="0" y="180">réseau</text>', '<text x="0" y="180">grid</text>'),
('["Composées (pointillés)", ".c-comp", true], ["Ponts 1 et 2", ".c-ponts", true], ["Total u et i", ".c-total", true], ["Fondamental de i", ".c-fond", false]', '["Line-to-line (dotted)", ".c-comp", true], ["Bridges 1 and 2", ".c-ponts", true], ["Total u and i", ".c-total", true], ["Fundamental of i", ".c-fond", false]'),
# --- machine à courant continu ---
("Coupe d'une machine à courant continu : stator à deux pôles, rotor, collecteur et balais, alimentation continue", "Cross-section of a DC machine: two-pole stator, rotor, commutator and brushes, DC supply"),
(">inducteur</text>", ">field</text>"),
(">induit</text>", ">armature</text>"),
(">Collecteur</text>", ">Commutator</text>"),
(">et balais</text>", ">and brushes</text>"),
("K₁ fermé</text>", "K₁ on</text>"),
("K₄ fermé</text>", "K₄ on</text>"),
('bs[1].textContent = "Simples"; bs[2].textContent = "Composées";', 'bs[1].textContent = "Phase"; bs[2].textContent = "Line-to-line";'),
("Chronogramme de la commande, de la tension et du courant", "Timing diagram of the switching pattern, voltage and current"),
("Chronogramme des commandes, de la tension et du courant de la charge", "Timing diagram of the switching signals, load voltage and load current"),
("Redresseur simple alternance : source alternative, diode et charge, chemin du courant", "Half-wave rectifier: AC source, diode and load, current path"),
("Chronogrammes de la tension de la source, de la tension de la charge et du courant", "Timing diagrams of the source voltage, load voltage and current"),
('[["D₁ et D₂", 0], ["D₃ et D₄", P]]', '[["D₁ and D₂", 0], ["D₃ and D₄", P]]'),
('curseur("Courant : φ"', 'curseur("Current: φ"'),
('curseur("Commandes : β"', 'curseur("Switching: β"'),
('l.append("Courant : φ")', 'l.append("Current: φ")'),
('l.append("Charge : φ")', 'l.append("Load: φ")'),
('l.append("Retard ψ")', 'l.append("Delay ψ")'),
("E/R · THD : <b>", "E/R · THD: <b>"),
("${n[0]} et ${e.qui}${n[1]} conduct` : \"no component conducts\"}</b> : v", "${n[0]} and ${e.qui}${n[1]} conduct` : \"no component conducts\"}</b>: v"),
('0</b> : ${plus ? "D₁ and D₂" : "D₃ and D₄"}', '0</b>: ${plus ? "D₁ and D₂" : "D₃ and D₄"}'),
# --- navigation ---
("Progression dans la présentation", "Progress through the presentation"),
]

out = src
manquantes = []
for fr, en in P:
    n = out.count(fr)
    if n == 0:
        manquantes.append(fr)
    out = out.replace(fr, en)
# nombres décimaux : point au lieu de virgule
out = out.replace('.replace(".", ",")', '')
(racine / "widgets/animations-en.html").write_text(out, encoding="utf-8")

if manquantes:
    print("Paires introuvables :")
    for m in manquantes: print("  -", m[:100])
# textes affichés restés en français (heuristique)
reste = []
for i, l in enumerate(out.split("\n"), 1):
    code = re.sub(r"//.*$", "", l) if not l.strip().startswith("<") else l
    if i > 30 and re.search(r"[\"'`>][^\"'`<]*[éèàùçÉ][^\"'`<]*[\"'`<]", code):
        reste.append(f"{i}: {l.strip()[:140]}")
print(f"{len(reste)} lignes à vérifier")
for r in reste: print(r)

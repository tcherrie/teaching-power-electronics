"""Régénère les SVG de ce dossier à partir des figures TikZ des chapitres LaTeX.
Usage : python _regenerer_svg.py   (nécessite pdflatex et pdftocairo dans le PATH)"""
import re, os, subprocess, tempfile, shutil
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, '..', '..', 'latex')
names = {'00': ['conversions'],
 '01': ['chaine_VE','pont_complet','pleine_onde','interrupteur_bidir','caract_interrupteur','pleine_onde_RL','commande_decalee','demi_pont','onduleur_triphase','triphase_formes_onde','mli_intersective','schema_reseau','fresnel_reseau'],
 '02': ['diode','caract_diode','simple_alternance','simple_alternance_formes','pd2','pd3','pd3_formes_onde','thyristor','caract_thyristor','pd3_commande'],
 '03': ['spectres']}
pre = open(os.path.join(src, 'preambule.tex'), encoding='utf8').read()
pre = re.sub(r'\\usepackage\{hyperref\}|\\hypersetup\{[^\n]*\}|\\usepackage\[a4paper[^\n]*', '', pre)
pat = re.compile(r'\\begin\{(circuitikz|tikzpicture)\}(.*?)\\end\{\1\}', re.S)
tmp = tempfile.mkdtemp()
for ch in ['00_introduction', '01_onduleurs', '02_redresseurs', '03_annexes']:
    s = open(os.path.join(src, 'chapitres', ch + '.tex'), encoding='utf8').read()
    for name, m in zip(names[ch[:2]], pat.finditer(s)):
        doc = '\\documentclass[border=4pt,11pt]{standalone}\n' + pre + '\n\\begin{document}\n' + m.group(0) + '\n\\end{document}\n'
        open(os.path.join(tmp, name + '.tex'), 'w', encoding='utf8').write(doc)
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'], cwd=tmp, capture_output=True)
        if r.returncode: print('ÉCHEC', name); continue
        subprocess.run(['pdftocairo', '-svg', name + '.pdf', os.path.join(here, name + '.svg')], cwd=tmp)
        print('ok', name)
shutil.rmtree(tmp, ignore_errors=True)

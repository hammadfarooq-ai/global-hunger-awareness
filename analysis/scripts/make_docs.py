"""Research files, notebook and documentation."""
import re, sys, shutil, importlib.metadata as im, nbformat as nb, contextlib, io
from registry import SRC, STATS, ROOT, write
write(); C = ROOT/'report/source/content'; R = ROOT/'research'
def w(p, t): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t.rstrip() + '\n', encoding='utf-8')
def conv(t, depth):
    used = []; up = '../' * depth; o = []
    def c(m):
        ks = [k.strip().lstrip('@') for k in re.split('[;,]', m[1])]; used.extend(k for k in ks if k not in used); return '[' + ', '.join(f"[{SRC[k]['n']}]({SRC[k]['url']})" for k in ks) + ']'
    for l in t.split('\n'):
        if l.startswith(('@photo', '@credits')): continue
        if l.startswith('@lead '): l = '*' + l[6:] + '*'
        elif l.startswith('@country '): l = f'Data for {l[9:]}: `data/processed/ghi_scores_2026_edition.csv`'
        elif l == '@roadmap': l = f'![Roadmap]({up}visualizations/infographics/roadmap_food_security_action.png)'
        elif l.startswith('!! '): l = '> **' + l[3:] + '**'
        elif l.startswith('!['):
            n = l[2:-1]; d = 'maps' if n.startswith('map') else 'charts'; l = f'![{n}]({up}visualizations/{d}/{n}.png)'
        elif l.startswith('::'): l = '\n'.join('- **{}** {} [@{}]'.format(*[y.strip() for y in x.split('|')]) for x in l.split('::') if x.strip())
        elif l.startswith('%%'): p = [x.strip() for x in l[2:].split('|')]; l = f'### {p[0]}\n\n' + '\n'.join('- **' + x.replace(':', ':**', 1) for x in p[1:]) + '\n'
        o.append(re.sub(r'\[(@[^\]]+)\]', c, l))
    r = '\n'.join(o)
    if used: r += '\n\n## Sources used here\n\n' + '\n'.join(f"- [{SRC[k]['n']}] {SRC[k]['org']}. {SRC[k]['title']} ({SRC[k]['pub']}). {SRC[k]['url']}" + ('' if SRC[k]['access'] == 'read' else ' † search extract only') for k in used)
    return r
for src, dst in {'01_intro': 'historical_analysis/introduction_and_measures', '02_trends': 'historical_analysis/global_trends_2000_2026', '03_regions': 'regional_analysis/regional_comparisons', '04_countries': 'country_analysis/country_profiles', '09_pakistan': 'country_analysis/pakistan', '05_causes': 'root_causes/root_causes', '06_solutions_a': 'solutions/agriculture_technology_distribution_economy', '07_solutions_b': 'solutions/climate_nutrition_policy_community', '10_roadmap': 'solutions/global_action_plan', '08_cases': 'case_studies/case_studies'}.items(): w(R/f'{dst}.md', conv((C/f'{src}.md').read_text(encoding='utf8'), 2))
D = ROOT/'documentation'
w(D/'METHODOLOGY.md', (D/'_methodology_intro.md').read_text(encoding='utf8') + conv((C/'11_appendix.md').read_text(encoding='utf8'), 1) + '\n\n## Photo credits\n\nSee `report/assets/photos/CREDITS.md`.')
s = [r for r in SRC.values() if r['access'] != 'read']
w(D/'research_notes.md', f"""# Research notes

Research closed on 22 December 2026.

## Working rules

- The 2026 Global Hunger Index PDF is the only source for GHI scores. Scores from older editions were not used.
- Missing values stay missing. South Sudan, Sudan and Yemen have no published 2026 score.
- Figures from different measures are never added.
- Every statistic has a type in `research/source_registry.csv`: fact, estimate or projection.

## Access limits

Some sites blocked automated access, including OECD, UNICEF and UNHCR pages. We did not bypass any block. {len(s)} of {len(SRC)} sources were therefore seen only in search extracts:

""" + '\n'.join(f"- [{r['n']}] {r['org']}: {r['title']} ({r['url']})" for r in s) + """

Open these pages before you quote their figures on their own.

## Assumptions

- "57 countries not on track" and "20 countries stalled" are quoted from the GHI report. We did not recalculate them.
- Undernourishment values given as "below 2.5" are stored as 2.5 for calculations.
- We count 25 countries in Europe and Central Asia. The GHI text counts 26.
- Cost levels without a source (low, medium, high) are our judgement.
- Targets in the action plan and the monitoring chapter are our proposals.

## Evidence that needs care

- Benazir Nashonuma: matched comparison, not randomized, and published by its partners.
- WFP SCOUT savings, food bank totals and monsoon forecast reach: reported by the organisations themselves.
- Nuru accuracy: cassava only.
- Niger tree restoration: older estimates.
- Kenya cash and infant deaths: working paper, one setting.
""")
# README.md, SOURCES.md and the other guides in documentation/ are edited by hand.
pk = ['reportlab', 'matplotlib', 'pandas', 'numpy', 'scipy', 'Pillow', 'PyMuPDF', 'nbformat', 'requests', 'pyspellchecker']; w(ROOT/'requirements.txt', '\n'.join(f'{p}=={im.version(p)}' for p in pk))
cells = [('m', '# Global Hunger Index: main calculations\n\nRun from `analysis/notebooks/`. Data: 2026 Global Hunger Index.'), ('c', "import pandas as pd\nd = pd.read_csv(r'../../data/processed/ghi_scores_2026_edition.csv', encoding='utf-8-sig')\nY = [2000, 2006, 2012, 2018, 2026]\nprint(len(d), 'countries')"), ('m', '## Spread of scores\n\nOnly countries with a numeric score.'), ('c', "print(d[[f'ghi_{y}_num' for y in Y]].describe().round(1).to_string())"), ('m', '## How many countries improved?'), ('c', "for a in (2000, 2018):\n    x = d[[f'ghi_{a}_num', 'ghi_2026_num']].dropna(); c = x['ghi_2026_num'] - x[f'ghi_{a}_num']\n    print(a, 'to 2026:', len(x), 'countries,', (c < 0).sum(), 'fell,', (c == 0).sum(), 'same,', (c > 0).sum(), 'rose, median change', round(c.median(), 1))"), ('m', '## Largest increases since 2018'), ('c', "d['change'] = (d.ghi_2026_num - d.ghi_2018_num).round(1)\nprint(d.nlargest(10, 'change')[['country', 'ghi_2018_num', 'ghi_2026_num', 'change']].to_string(index=False))")]
import os; os.chdir(ROOT/'analysis/notebooks'); g = {}; N = nb.v4.new_notebook(); i = 0
for k, t in cells:
    if k == 'm': N.cells.append(nb.v4.new_markdown_cell(t)); continue
    b = io.StringIO(); i += 1
    with contextlib.redirect_stdout(b): exec(t, g)
    N.cells.append(nb.v4.new_code_cell(t, execution_count=i, outputs=[nb.v4.new_output('stream', name='stdout', text=b.getvalue())])); print(b.getvalue()[:420])
nb.write(N, 'ghi_analysis.ipynb')

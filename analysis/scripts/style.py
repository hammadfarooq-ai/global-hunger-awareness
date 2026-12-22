import pathlib, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[2]
CH, MP, DS = ROOT/'visualizations/charts', ROOT/'visualizations/maps', ROOT/'data/datasets'
INK, MUTE, GRID, NAVY, GREEN, AMBER, RED = '#14213D', '#5B6475', '#E3E7EC', '#14213D', '#00875A', '#D97706', '#B23A1E'
SEV = {'Low': '#BFD8CF', 'Moderate': '#F0C36A', 'Serious': '#E08A2E', 'Alarming': '#B23A1E', 'Extremely alarming': '#5C1010', 'Not designated': '#A3ADBA'}
REG = {'Africa South of the Sahara': '#B8336A', 'South Asia': '#D97706', 'West Asia & North Africa': '#3565B5', 'Latin America & Caribbean': '#00875A', 'East & Southeast Asia': '#6B8E23', 'Europe & Central Asia': '#7A5BB0', 'World': INK}
plt.rcParams.update({'font.family': 'Segoe UI', 'text.color': INK, 'axes.labelcolor': MUTE, 'xtick.color': MUTE, 'ytick.color': MUTE, 'axes.edgecolor': '#B8C0CC', 'font.size': 10,
  'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'axes.axisbelow': True, 'grid.color': GRID, 'grid.linewidth': .7, 'xtick.major.size': 0, 'ytick.major.size': 0, 'figure.facecolor': 'white', 'savefig.facecolor': 'white'})
Y = [2000, 2006, 2012, 2018, 2026]
GHI = 'Source: 2026 Global Hunger Index (WHH, IFHV, Helvetas). '
def fig(w=8, h=4.6, **k): return plt.subplots(figsize=(w, h), **k)
def done(f, name, title, sub, src, out=CH, top=None, bottom=None, left=None, right=.97, data=None, **adj):
    import textwrap
    w, h = f.get_size_inches()
    t = textwrap.wrap(title, int(w * 9.6)); s = textwrap.wrap(sub, int(w * 15.5)); c = textwrap.wrap(src, int(w * 19))
    y = 1 - .12 / h
    for l in t: f.text(.012, y, l, fontsize=13.5, fontweight='bold', va='top'); y -= .25 / h
    y -= .03 / h
    for l in s: f.text(.012, y, l, fontsize=9.5, color=MUTE, va='top'); y -= .18 / h
    f.text(.012, .08 / h, '\n'.join(c), fontsize=7.6, color=MUTE, va='bottom')
    f.subplots_adjust(top=top or y - .16 / h, bottom=bottom or (.45 + .13 * len(c) + (.2 if any(x.get_xlabel() for x in f.axes) else 0)) / h, left=left or .09, right=right, **adj)
    f.savefig(out / f'{name}.png', dpi=220); plt.close(f)
    if data is not None: data.to_csv(DS / f'{name}.csv', index=False, encoding='utf-8-sig')
def load():
    d = pd.read_csv(ROOT/'data/processed/ghi_scores_2026_edition.csv', encoding='utf-8-sig')
    i = pd.read_csv(ROOT/'data/processed/ghi_indicators_long.csv', encoding='utf-8-sig')
    r = pd.read_csv(ROOT/'data/processed/ghi_regional_scores.csv', encoding='utf-8-sig').set_index('region'); r.columns = [int(c) for c in r.columns]
    return d, i, r
def short(n): return {'Dem. Rep. of the Congo': 'DR Congo', 'Syrian Arab Republic': 'Syria', 'Tanzania (United Rep. of)': 'Tanzania', 'Venezuela (Boliv. Rep. of)': 'Venezuela', 'Bolivia (Plurinat. State of)': 'Bolivia', 'Congo (Republic of)': 'Congo Rep.'}.get(n, n)

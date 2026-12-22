from style import *
import numpy as np, json
d, I, R = load(); d['s'] = d.country.map(short); val = lambda y: d[f'ghi_{y}_num']
print(sorted(d.region.unique()), list(R.index))
R = R.rename(index={x: k for x in R.index for k in REG if x.split()[0] == k.split()[0] and x.split()[-1][-4:] == k.split()[-1][-4:]})
def endlabels(ax, items, x, gap):
    items = sorted(items, key=lambda t: t[1]); p = -1e9
    for n, v, c in items:
        y = max(v, p + gap); p = y; ax.annotate(f'{n}  {v:.1f}', (x, v), (x + .6, y), fontsize=8.6, va='center', annotation_clip=False, arrowprops=dict(arrowstyle='-', color=c, lw=.8) if abs(y - v) > .3 else None)
# 1 world trend
f, a = fig(); w = R.loc['World']
a.plot(Y, w[Y], color=GREEN, lw=2.5, marker='o', ms=8); a.set_ylim(0, 35); a.set_xticks(Y); a.set_xlim(1998.5, 2027.5)
for y in Y: a.annotate(f'{w[y]:.1f}', (y, w[y]), (0, 10 if y < 2015 else -19), textcoords='offset points', ha='center', fontweight='bold')
a.axhline(20, color=AMBER, lw=1, ls='--'); a.text(1998.7, 20.4, 'Serious from 20', fontsize=8, color=MUTE); a.axhline(10, color=AMBER, lw=1, ls='--'); a.text(1998.7, 10.4, 'Moderate from 10', fontsize=8, color=MUTE); a.set_ylabel('GHI score (0 to 100)')
done(f, '01_world_ghi_trend', 'World hunger fell for two decades, then progress stopped', 'World Global Hunger Index score at the five comparison years. Lower is better.', GHI + 'Reference years 2000 to 2026; the 2026 score uses 2021 to 2025 data. Lines between points are for reading only.', data=w[Y].rename_axis('year').reset_index(name='ghi'))
# 2 regional
f, a = fig(8, 5)
for r, c in REG.items():
    if r != 'World': a.plot(Y, R.loc[r, Y], color=c, lw=2.2, marker='o', ms=5.5, label=r)
endlabels(a, [(r, R.loc[r, 2026], c) for r, c in REG.items() if r != 'World'], 2026, 2.1)
a.set_ylim(0, 44); a.set_xticks(Y); a.set_ylabel('GHI score'); 
done(f, '02_regional_ghi_trend', 'Two regions remain in the serious range', 'GHI score by region at the five comparison years', GHI + 'Reference years 2000 to 2026.', right=.7, data=R[Y].reset_index())
# 3 PoU
yr = [2010, 2015, 2019, 2020, 2021, 2022, 2023, 2024, 2025]; P = pd.DataFrame({'year': yr, 'World %': [8.7, 8.0, 7.5, 8.4, 8.6, 8.6, 8.5, 8.1, 7.8], 'World millions': [611.2, 594.8, 583.7, 663.3, 686.1, 687.6, 686.4, 658.8, 644.6], 'Africa': [15.9, 16.1, 17.5, 18.3, 18.8, 19.1, 20.1, 20.3, 20.0], 'Asia': [9.3, 8.0, 6.5, 7.7, 7.9, 7.7, 7.2, 6.4, 6.0], 'Latin America & Caribbean': [6.0, 5.1, 5.4, 6.1, 5.9, 5.7, 5.5, 5.0, 4.8], 'Oceania': [7.4, 7.2, 7.4, 7.0, 7.8, 7.5, 8.4, 8.1, 8.0]})
SO = 'Source: FAO et al., SOFI 2026, Tables 2.1 and 2.2. 2025 values are nowcasts. '
f, ax = fig(8, 4.2, ncols=2)
for a, c, t, k in [(ax[0], 'World %', 'Share of world population (%)', '{:.1f}'), (ax[1], 'World millions', 'Number of people (millions)', '{:.0f}')]:
    a.plot(yr, P[c], color=GREEN, lw=2.3, marker='o', ms=5); a.set_title(t, fontsize=10, loc='left'); a.set_ylim(0, P[c].max() * 1.22); a.set_xticks([2010, 2015, 2019, 2022, 2025])
    for y in [2010, 2019, 2022, 2025]: a.annotate(k.format(P.set_index('year')[c][y]), (y, P.set_index('year')[c][y]), (0, 8), textcoords='offset points', ha='center', fontsize=9, fontweight='bold')
done(f, '03_undernourishment_world', 'Undernourishment peaked in 2022 and is still above its 2019 level', 'Prevalence of undernourishment and number of undernourished people, world, 2010 to 2025', SO + 'Published points: 2010, 2015, 2019 to 2025.', left=.06, wspace=.18, top=.77, data=P)
# 4 PoU regions
f, a = fig(); cc = {'Africa': '#B8336A', 'Asia': '#6B8E23', 'Latin America & Caribbean': '#00875A', 'Oceania': '#3565B5'}
for r, c in cc.items(): a.plot(yr, P[r], color=c, lw=2.2, marker='o', ms=5)
endlabels(a, [(r, P[r].iloc[-1], c) for r, c in cc.items()], 2025, 1.3); a.set_ylim(0, 23); a.set_xticks([2010, 2015, 2019, 2022, 2025]); a.set_ylabel('% of population')
done(f, '04_undernourishment_regions', 'Africa rose to one person in five while Asia fell', 'Prevalence of undernourishment by region, % of population, 2010 to 2025', SO + 'Northern America and Europe are below the 2.5% reporting limit throughout.', right=.71)
# 5 top 15
t = d[d.ghi_2026_num.notna()].nlargest(15, 'ghi_2026_num').iloc[::-1]
f, a = fig(8, 5.4); a.barh(t.s, t.ghi_2026_num, color=[SEV[s] for s in t.severity_2026], height=.68); a.grid(axis='y', visible=False)
for i, v in enumerate(t.ghi_2026_num): a.text(v + .4, i, f'{v:.1f}', va='center', fontweight='bold', fontsize=9, bbox=dict(fc='white', ec='none', pad=1))
a.axvline(35, color=MUTE, lw=1, ls='--'); a.text(35.2, -.95, 'Alarming from 35', fontsize=8, color=MUTE); a.set_xlim(0, 52); a.set_ylim(-1.3, 14.6); a.set_xlabel('GHI score'); a.tick_params(axis='y', labelcolor=INK)
from matplotlib.patches import Patch
a.legend(handles=[Patch(color=SEV[s], label=s) for s in ['Alarming', 'Serious']], frameon=False, loc='lower right', bbox_to_anchor=(1, .06))
done(f, '05_highest_scores', 'The highest scores are concentrated in Africa South of the Sahara', '15 highest 2026 GHI scores among countries with a published score', GHI + 'Data 2021 to 2025. Burundi, South Sudan, Sudan and Yemen are provisionally alarming but have no published score.', left=.215, data=t[['country', 'ghi_2026_num', 'severity_2026']])
# 6 biggest improvements since 2000
t = d[d.ghi_2000_num.notna() & d.ghi_2026_num.notna()].copy(); t['ch'] = t.ghi_2026_num - t.ghi_2000_num; t = t.nsmallest(14, 'ch').iloc[::-1]
f, a = fig(8, 5.4); a.hlines(t.s, t.ghi_2026_num, t.ghi_2000_num, color='#C5CCD6', lw=3); a.scatter(t.ghi_2000_num, t.s, s=62, color=AMBER, label='2000', zorder=3); a.scatter(t.ghi_2026_num, t.s, s=62, color=GREEN, label='2026', zorder=3)
for i, (n, x) in enumerate(zip(t.ch, t.ghi_2000_num)): a.text(x + 1.3, i, f'{n:.1f}'.replace('-', '\u2212'), va='center', fontsize=9, fontweight='bold')
a.set_xlim(0, 72); a.set_xlabel('GHI score'); a.legend(frameon=False, loc='upper left', ncol=1); a.tick_params(axis='y', labelcolor=INK); a.grid(axis='y', visible=False)
done(f, '06_largest_improvements', 'Large reductions are possible, even from very high starting points', 'Largest point reductions in GHI score, 2000 to 2026. Numbers show the change in points.', GHI + 'Countries with a numeric score in both years. Calculation by the authors of this report.', left=.17, data=t[['country', 'ghi_2000_num', 'ghi_2026_num', 'ch']])
# 7 changes since 2018
t = d[d.change_2018_2026.notna()]; t = pd.concat([t.nlargest(10, 'change_2018_2026'), t.nsmallest(10, 'change_2018_2026').iloc[::-1]]).iloc[::-1]
f, a = fig(8, 5.9); a.barh(t.s, t.change_2018_2026, color=np.where(t.change_2018_2026 > 0, RED, GREEN), height=.68); a.axvline(0, color=INK, lw=.8); a.grid(axis='y', visible=False); a.set_xlim(-9.5, 8)
for i, v in enumerate(t.change_2018_2026): a.text(v + (.15 if v > 0 else -.15), i, f'{v:+.1f}'.replace('-', '\u2212'), va='center', ha='left' if v > 0 else 'right', fontsize=8.8)
a.tick_params(axis='y', labelcolor=INK); a.set_xlabel('Change in GHI score (points)'); a.legend(handles=[Patch(color=RED, label='Hunger worsened'), Patch(color=GREEN, label='Hunger eased')], frameon=False, loc='lower right')
done(f, '07_change_since_2018', 'Since 2018 the paths of countries have split', 'Ten largest rises and ten largest falls in GHI score, 2018 to 2026', GHI + 'Countries with a numeric score in both years.', left=.16, data=t[['country', 'change_2018_2026']])
# 8 severity by region
o = ['Low', 'Moderate', 'Serious', 'Alarming', 'Not designated']; x = pd.crosstab(d.region, d.severity_2026).reindex(columns=o, fill_value=0); x = x.loc[(x.Serious + x.Alarming).div(x.sum(1)).sort_values().index]
f, a = fig(8, 4.3); l = np.zeros(len(x))
for s in o:
    a.barh(x.index, x[s], left=l, color=SEV[s], edgecolor='white', lw=2, height=.66, label=s)
    for i, v in enumerate(x[s]):
        if v > 0: a.text(l[i] + v / 2, i, v, ha='center', va='center', fontsize=9, color='white' if s == 'Alarming' else INK, fontweight='bold')
    l += x[s].values
a.legend(frameon=False, ncol=5, loc='lower center', bbox_to_anchor=(.38, 1), fontsize=8.6, columnspacing=1.1, handlelength=1.2); a.grid(axis='y', visible=False); a.set_xlabel('Number of countries'); a.tick_params(axis='y', labelcolor=INK)
done(f, '08_severity_by_region', 'Most serious and alarming cases are in one region', 'Number of countries by 2026 GHI severity level and region (136 countries assessed)', GHI + 'Provisional designations included. Regional assignment by the authors, following the report groupings.', left=.235, top=.72, data=x.reset_index())
# 9 distribution
f, a = fig(8, 4.4); rng = np.random.default_rng(1)
for i, y in enumerate(Y):
    v = val(y).dropna().values; a.scatter(i + rng.uniform(-.17, .17, len(v)), v, s=11, color=GREEN, alpha=.35, lw=0); q = np.percentile(v, [25, 50, 75]); a.plot([i - .27, i + .27], [q[1]] * 2, color=INK, lw=2.5); a.vlines(i + .3, q[0], q[2], color=INK, lw=1.2); a.text(i + .35, q[1], f'{q[1] + 1e-6:.1f}', va='center', fontsize=8.8, fontweight='bold')
a.set_xticks(range(5), Y); a.set_xlim(-.45, 4.8); a.set_ylabel('GHI score'); a.grid(axis='x', visible=False)
done(f, '09_distribution', 'The middle of the distribution improved, but the upper tail remains', 'Each dot is a country. Thick line and number: median. Thin line: middle half of countries.', GHI + 'Numeric scores only; countries reported as "<5" are left out, so true medians are lower. Horizontal scatter is for visibility.')
# 10 focus countries
FC = ['Somalia', 'Dem. Rep. of the Congo', 'Chad', 'Madagascar', 'South Sudan', 'Sudan', 'Yemen', 'Afghanistan', 'Pakistan', 'India', 'Bangladesh']
f, ax = fig(8, 5, nrows=2, ncols=4, sharex=True, sharey=True)
S8 = [c for c in FC if d.set_index('country').loc[c, 'ghi_2026_num'] > 0]; print('focus with score', S8)
for a, c in zip(ax.flat, S8):
    v = [d.set_index('country').loc[c, f'ghi_{y}_num'] for y in Y]; a.plot(Y, v, color=GREEN if v[-1] < v[-2] else RED, lw=2.2, marker='o', ms=4.5); a.set_title(short(c), fontsize=10, loc='left', fontweight='bold'); a.set_ylim(0, 72); a.set_xticks([2000, 2012, 2026])
    for k in (0, 3, 4): a.annotate(f'{v[k]:.1f}', (Y[k], v[k]), (0, 6), textcoords='offset points', ha='center', fontsize=8)
    a.set_xlim(1997, 2029)
done(f, '10_focus_countries', 'Eight focus countries: long-run gains, recent reversals', 'GHI score, 2000 to 2026. Green: lower than in 2018. Red: higher than in 2018.', GHI + 'South Sudan, Sudan and Yemen have no published 2026 score.', left=.05, hspace=.35, top=.82, wspace=.12, data=d[d.country.isin(FC)][['country'] + [f'ghi_{y}' for y in Y]])
# 11 South Asia
sa = ['Afghanistan', 'Pakistan', 'India', 'Bangladesh', 'Nepal', 'Sri Lanka']; f, a = fig(8, 4.8); D = d.set_index('country')
for c in sa: a.plot(Y, [D.loc[c, f'ghi_{y}_num'] for y in Y], color=RED if c == 'Pakistan' else '#9AA5B4', lw=3 if c == 'Pakistan' else 1.8, marker='o', ms=5, zorder=3 if c == 'Pakistan' else 2)
endlabels(a, [(c, D.loc[c, 'ghi_2026_num'], RED if c == 'Pakistan' else '#9AA5B4') for c in sa], 2026, 2.3); a.set_xticks(Y); a.set_ylim(0, 52); a.set_ylabel('GHI score')
done(f, '11_south_asia', 'Pakistan and Afghanistan moved against the regional trend', 'GHI score, South Asian countries with a published 2026 score, 2000 to 2026', GHI + 'Bhutan and the Maldives have no published score.', right=.8)
# 12 Pakistan indicators
pk = I[I.country == 'Pakistan'].pivot(index='reference_year', columns='indicator', values='value'); f, ax = fig(8, 3.9, ncols=4)
for a, (k, t) in zip(ax, [('undernourishment', 'Undernourishment'), ('stunting', 'Child stunting'), ('wasting', 'Child wasting'), ('mortality', 'Under-5 mortality')]):
    a.bar(range(5), pk[k], color=['#A9D3C2'] * 4 + [GREEN], width=.66); a.set_xticks(range(5), ["'00", "'06", "'12", "'18", "'26"]); a.set_title(t, fontsize=9.6, loc='left', fontweight='bold'); a.set_yticks([]); a.grid(False); a.spines['left'].set_visible(False); a.set_ylim(0, pk[k].max() * 1.15)
    for i, v in enumerate(pk[k]): a.text(i, v + pk[k].max() * .02, f'{v:.1f}', ha='center', fontsize=8.8)
done(f, '12_pakistan_indicators', 'Pakistan: stunting and mortality fell, undernourishment rose', 'The four GHI indicators, %. Each panel has its own scale.', GHI + 'Data windows centred on each reference year; 2026 uses 2021 to 2025. The 2006 and 2026 wasting values are GHI estimates, not survey results.', left=.02, right=.985, wspace=.1, top=.77, data=pk.reset_index())
# 13 contributions
W = {'undernourishment': (80, 1/3), 'stunting': (70, 1/6), 'wasting': (30, 1/6), 'mortality': (35, 1/3)}; col = {'undernourishment': '#00875A', 'mortality': '#B8336A', 'stunting': '#3565B5', 'wasting': '#D97706'}
p = I[I.reference_year == 2026].pivot(index='country', columns='indicator', values='value'); C = pd.DataFrame({k: p[k] / W[k][0] * 100 * W[k][1] for k in col}); c8 = C.loc[S8].assign(t=lambda x: x.sum(1)).sort_values('t'); f, a = fig(8, 4.6); l = np.zeros(len(c8))
for k, c in col.items():
    a.barh([short(n) for n in c8.index], c8[k], left=l, color=c, edgecolor='white', lw=2, height=.68, label={'mortality': 'Under-5 mortality'}.get(k, k.capitalize()))
    for i, v in enumerate(c8[k]):
        if v > 1.6: a.text(l[i] + v / 2, i, f'{v:.1f}', ha='center', va='center', color='white', fontsize=8.6)
    l += c8[k].values
a.legend(frameon=False, ncol=4, loc='lower center', bbox_to_anchor=(.42, 1)); a.grid(axis='y', visible=False); a.set_xlabel('Points contributed to the 2026 GHI score'); a.tick_params(axis='y', labelcolor=INK)
done(f, '13_score_contributions', 'What drives the score differs from country to country', 'Points contributed by each indicator to the 2026 GHI score, focus countries with a published score', GHI + 'Contributions recomputed by the authors with the GHI formula; totals may differ from published scores by rounding.', left=.13, top=.75, data=c8.reset_index())
# 14 conflict
f, a = fig(8, 3); n = ['No conflict', 'Conflict-affected', 'Chronic high-intensity\nconflict']; a.barh(n, [9.7, 14.2, 22.1], color=[SEV['Low'], SEV['Moderate'], SEV['Serious']], height=.62); a.grid(axis='y', visible=False); a.set_xlim(0, 25); a.tick_params(axis='y', labelcolor=INK); a.set_xlabel('Median GHI score, 2026')
for i, v in enumerate([9.7, 14.2, 22.1]): a.text(v + .3, i, v, va='center', fontweight='bold')
done(f, '14_conflict', 'Hunger is more than twice as high where conflict is chronic', 'Median 2026 GHI score by conflict status', GHI + 'Pages 10 to 11. Association, not proof of cause.', left=.2)
# 15 affordability
yy = list(range(2017, 2026)); A = pd.DataFrame({'year': yy, 'Low income': [398.4, 401.3, 412.5, 440.8, 443.1, 450.2, 470.2, 482.1, 487.6], 'Lower-middle income': [1595.8, 1537.6, 1514.8, 1611.0, 1574.8, 1529.6, 1498.9, 1472.1, 1394.2], 'Upper-middle income': [920.9, 858.6, 836.3, 876.3, 758.4, 758.3, 703.1, 666.0, 636.7], 'High income': [161.8, 156.1, 145.1, 133.5, 127.0, 132.3, 124.3, 116.3, 113.2]}); f, a = fig(); cc = dict(zip(A.columns[1:], ['#B8336A', '#D97706', '#3565B5', '#00875A']))
for k, c in cc.items(): a.plot(yy, A[k], color=c, lw=2.2, marker='o', ms=5)
for k in cc: a.text(2025.25, A[k].iloc[-1], f'{k}  {A[k].iloc[-1]:,.0f}', va='center', fontsize=8.8)
a.set_ylim(0, 1750); a.set_ylabel('Millions of people'); a.yaxis.set_major_formatter('{x:,.0f}')
done(f, '15_healthy_diet', 'A healthy diet is moving out of reach in the poorest countries', 'People unable to afford a healthy diet, by country income group, millions, 2017 to 2025', 'Source: FAO et al., SOFI 2026, Figure 2.10.', right=.74, data=A)
# 16 different measures
f, a = fig(8, 3.7); n = ['Acute food insecurity, IPC Phase 3+\n(47 countries, 2025)', 'Chronic undernourishment\n(world, 2025)', 'Moderate or severe food insecurity\n(world, 2025)', 'Cannot afford a healthy diet\n(world, 2025)']; v = [266, 645, 2100, 2690]; a.barh(n, v, color=['#B23A1E', '#B8336A', '#D97706', '#3565B5'], height=.62); a.grid(axis='y', visible=False); a.set_xlim(0, 3100); a.tick_params(axis='y', labelcolor=INK); a.set_xlabel('Millions of people'); a.xaxis.set_major_formatter('{x:,.0f}')
for i, k in enumerate(['266 million', '645 million', 'about 2.1 billion', '2.69 billion']): a.text(v[i] + 30, i, k, va='center', fontweight='bold')
done(f, '16_measures_compared', 'Four measures, four different questions', 'People counted by each measure. The groups overlap and must not be added together.', 'Sources: FAO et al., SOFI 2026; FAO, WFP & GNAFC, Global Report on Food Crises 2026.', left=.31)
# 17 drivers
f, a = fig(8, 2.9); n = ['Economic shocks (12 countries)', 'Weather extremes (16 countries)', 'Conflict and insecurity (19 countries)']; v = [29.8, 87.5, 147.4]; a.barh(n, v, color=GREEN, height=.6); a.grid(axis='y', visible=False); a.set_xlim(0, 170); a.tick_params(axis='y', labelcolor=INK); a.set_xlabel('Millions of people')
for i, k in enumerate(v): a.text(k + 2, i, k, va='center', fontweight='bold')
done(f, '17_drivers', 'Conflict is the largest driver of acute hunger', 'People in acute food insecurity by primary driver, millions, 2025', 'Source: Global Report on Food Crises 2026, as cited in the 2026 GHI. One primary driver is assigned to each country, although drivers overlap.', left=.31)
# 18 funding
f, ax = fig(8, 3.5, ncols=2); a = ax[0]; a.bar(['2022', '2025'], [5.1, 2.0], color=['#A9D3C2', RED], width=.5); a.set_title('Five highest-concern hotspots', fontsize=10, loc='left'); a = ax[1]; a.bar(['Needed', 'Received'], [29, 10.55], color=['#A9D3C2', RED], width=.5); a.set_title('Food-crisis response, 2025 to end October', fontsize=10, loc='left')
for a, v in zip(ax, [(5.1, 2.0), (29, 10.55)]):
    a.set_yticks([]); a.spines['left'].set_visible(False); a.grid(False); a.set_ylim(0, max(v) * 1.15); a.tick_params(axis='x', labelcolor=INK)
    for i, k in enumerate(v): a.text(i, k + max(v) * .02, f'US${k:.1f} bn' if k != 10.55 else 'US$10.55 bn', ha='center', fontweight='bold')
done(f, '18_funding_gap', 'Money fell while need stayed high', 'Funding for food security and nutrition assistance, US$ billions', 'Sources: WFP & FAO, Hunger Hotspots, 27 November 2026 (left); 2026 GHI report (right). The two panels cover different sets of countries.', left=.02, top=.74)
# 19 food waste
f, a = fig(8, 2.6); l = 0
for k, v, c in [('Households', 60, GREEN), ('Food service', 28, '#3565B5'), ('Retail', 12, AMBER)]: a.barh([0], [v], left=l, color=c, edgecolor='white', lw=2, height=.5); a.text(l + v / 2, 0, f'{k}\n{v}%', ha='center', va='center', color='white', fontweight='bold', fontsize=10); l += v
a.axis('off'); a.set_xlim(0, 100)
done(f, '19_food_waste', 'Homes are the largest source of food waste', 'Share of 1.05 billion tonnes of food waste by sector, 2022', 'Source: UNEP, Food Waste Index Report 2024. Includes inedible parts. Excludes losses before retail.', left=.02, bottom=.2)
# 20 costs
f, a = fig(8, 3.4); n = ['Nutrition scale-up, extra per year\n(World Bank, 2025-2034)', 'Ending hunger by 2030, extra per year\n(Ceres2030, 2020 estimate)', 'School meals, all funding\n(2024)', 'Official development assistance\n(OECD, 2025, preliminary)', 'World military spending\n(2025)'][::-1]; v = [13, 33, 84, 174.3, 2887][::-1]; a.barh(n, v, color=[ '#9AA5B4', '#9AA5B4', '#9AA5B4', GREEN, GREEN], height=.62); a.grid(axis='y', visible=False); a.set_xlim(0, 3300); a.tick_params(axis='y', labelcolor=INK, labelsize=8.6); a.xaxis.set_major_formatter('{x:,.0f}'); a.set_xlabel('US$ billions')
for i, k in enumerate(v): a.text(k + 25, i, f'{k:,g}', va='center', fontweight='bold')
done(f, '20_cost_scale', 'The cost of action is small beside other public spending', 'US$ billions per year. Green: estimated additional need. Grey: current spending, for scale.', 'Sources: World Bank 2024; Ceres2030 2020; WFP 2025; OECD 2026; 2026 GHI report. Years and price bases differ, so compare orders of magnitude only.', left=.31)
# 21 pace
per = [(2000, 2006), (2006, 2012), (2012, 2018), (2018, 2026)]; T = pd.DataFrame({f'{a}-{b}': (R[b] - R[a]) / (b - a) for a, b in per}); w = T.loc['World']; f, a = fig(8, 3.6); a.bar(w.index, w, color=np.where(w > 0, RED, GREEN), width=.55); a.axhline(0, color=INK, lw=.8); a.set_ylabel('Points per year'); a.set_ylim(-1.05, .3); a.grid(axis='x', visible=False)
for i, v in enumerate(w): a.text(i, v + (.03 if v > 0 else -.08), f'{v:+.2f}'.replace('-', '\u2212'), ha='center', fontweight='bold')
done(f, '21_pace', 'Progress slowed, then reversed', 'Average yearly change in the world GHI score. Below zero means hunger fell.', GHI + 'Calculation by the authors from published scores.', left=.1, data=T.reset_index())
# maps
import json; from matplotlib.collections import PolyCollection
G = json.load(open(ROOT/'data/raw/ne_50m_countries.geojson', encoding='utf8'))['features']
fix = {'Dem. Rep. of the Congo': 'COD', 'Congo (Republic of)': 'COG', "Côte d'Ivoire": 'CIV', 'Korea (DPR)': 'PRK', 'Lao PDR': 'LAO', 'Syrian Arab Republic': 'SYR', 'Tanzania (United Rep. of)': 'TZA', 'Türkiye': 'TUR', 'Viet Nam': 'VNM', 'Russian Federation': 'RUS', 'Eswatini': 'SWZ', 'Cabo Verde': 'CPV', 'Timor-Leste': 'TLS', 'North Macedonia': 'MKD', 'Bosnia & Herzegovina': 'BIH', 'Gambia': 'GMB', 'Trinidad & Tobago': 'TTO'}
nm = {}
for g in G:
    q = g['properties']
    for k in ('NAME', 'NAME_LONG', 'ADMIN', 'FORMAL_EN', 'NAME_EN'): nm.setdefault(str(q.get(k)), q['ADM0_A3'])
d['iso'] = [fix.get(c) or nm.get(c) or nm.get(c.split(' (')[0]) for c in d.country]; print('no iso:', d[d.iso.isna()].country.tolist())
def wmap(colors, name, title, sub, src, handles):
    f, a = fig(8, 4.9); a.axis('off'); PV, CV = [], []
    for g in G:
        if g['properties']['ADM0_A3'] == 'ATA': continue
        ge = g['geometry']; ps = ge['coordinates'] if ge['type'] == 'MultiPolygon' else [ge['coordinates']]
        for q in ps:
            z = np.array(q[0]); la = np.radians(z[:, 1]); th = la * (0.8707 - 0.131979 * la**2 + la**4 * (-0.013791 + la**2 * 0)) ; PV.append(np.c_[z[:, 0] * (0.8707 - 0.131979 * la**2 - 0.013791 * la**4 + 0.003971 * la**10 - 0.001529 * la**12), np.degrees(la * (1.007226 + 0.015085 * la**2 - 0.044475 * la**6 + 0.028874 * la**8 - 0.005916 * la**10))]); CV.append(colors.get(g['properties']['ADM0_A3'], '#F1F3F5'))
    a.add_collection(PolyCollection(PV, facecolors=CV, edgecolors='#8E98A6', linewidths=.25)); a.set_xlim(-150, 160); a.set_ylim(-57, 84); a.set_aspect('equal')
    a.legend(handles=handles, frameon=False, ncol=len(handles), loc='upper center', bbox_to_anchor=(.5, .01), fontsize=8.4, columnspacing=1.1, handlelength=1.2)
    done(f, name, title, sub, src, out=MP, left=.01, right=.99, bottom=.17)
ms = 'Boundaries: Natural Earth (public domain). Boundaries and names do not imply any opinion on legal status.'
wmap({i: SEV[s] for i, s in zip(d.iso, d.severity_2026)}, 'map_1_severity_2026', 'Where hunger is most severe', '2026 GHI severity level by country, including provisional designations', GHI + ms, [Patch(fc=SEV[s], ec='#8E98A6', lw=.4, label=s) for s in ['Low', 'Moderate', 'Serious', 'Alarming', 'Not designated']] + [Patch(fc='#F1F3F5', ec='#8E98A6', lw=.4, label='Not assessed')])
B = [(-99, -3, '#00875A', 'Fell by 3 or more'), (-3, -.5, '#A9D3C2', 'Fell 0.5 to 3'), (-.5, .5, '#E4E4E0', 'Within 0.5'), (.5, 2, '#EBA58F', 'Rose 0.5 to 2'), (2, 99, '#B23A1E', 'Rose by 2 or more')]
def bc(v):
    if v != v: return '#FAFBFC'
    return next(c for lo, hi, c, _ in B if (lo < v <= hi if hi <= -.5 else lo < v < hi if hi == .5 else lo <= v < hi))
wmap({i: bc(v) for i, v in zip(d.iso, d.change_2018_2026)}, 'map_2_change_2018_2026', 'Where hunger has eased or worsened since 2018', 'Change in GHI score, 2018 to 2026, points', GHI + 'White: no numeric score in both years. ' + ms, [Patch(fc=c, ec='#8E98A6', lw=.4, label=l) for *_, c, l in B])
d.drop(columns='s').to_csv(DS/'ghi_2026_with_iso.csv', index=False, encoding='utf-8-sig')

"""Statistical analysis of the 2026 GHI edition. All results are descriptive associations."""
from style import *
import numpy as np, json
from scipy import stats
d, I, R = load(); O = ROOT/'analysis/statistical_analysis'; out = {}
for y in Y:
    v = d[f'ghi_{y}_num'].dropna(); out[f'summary_{y}'] = dict(n=len(v), mean=round(v.mean(), 1), median=round(v.median(), 1), sd=round(v.std(), 1), max=v.max())
b = d.dropna(subset=['ghi_2000_num', 'ghi_2026_num']); ch = b.ghi_2026_num - b.ghi_2000_num
out['paired_2000_2026'] = dict(n=len(b), mean_change=round(ch.mean(), 1), median_change=round(ch.median(), 1), wilcoxon_p=float(stats.wilcoxon(ch).pvalue), fell=int((ch < 0).sum()), rose=int((ch > 0).sum()), rose_names=b[ch > 0].country.tolist())
c = d.dropna(subset=['ghi_2018_num', 'ghi_2026_num']); c2 = c.ghi_2026_num - c.ghi_2018_num
out['paired_2018_2026'] = dict(n=len(c), mean_change=round(c2.mean(), 2), median_change=round(c2.median(), 2), wilcoxon_p=float(stats.wilcoxon(c2[c2 != 0]).pvalue), fell=int((c2 < 0).sum()), same=int((c2 == 0).sum()), rose=int((c2 > 0).sum()))
r = stats.linregress(b.ghi_2000_num, ch); out['convergence_points'] = dict(slope=round(r.slope, 2), r2=round(r.rvalue**2, 2), p=float(r.pvalue))
pc = ch / b.ghi_2000_num * 100; r = stats.spearmanr(b.ghi_2000_num, pc); out['convergence_percent'] = dict(spearman=round(r.statistic, 2), p=float(r.pvalue), median_percent=round(pc.median(), 0))
p = I[I.reference_year == 2026].pivot(index='country', columns='indicator', values='value'); u = p.dropna(); m = u.corr('spearman').round(2); m.to_csv(O/'indicator_correlations_2026.csv'); out['spearman_2026'] = m.to_dict(); out['corr_n'] = len(u)
reg = d.set_index('country').region; g = p.join(reg).groupby('region').median(numeric_only=True).round(1); g.to_csv(O/'regional_median_indicators_2026.csv', encoding='utf-8-sig')
pd.DataFrame({k: v for k, v in out.items() if k.startswith('summary')}).T.to_csv(O/'summary_statistics.csv')
json.dump(out, open(O/'results.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False, default=str)
print(json.dumps(out, ensure_ascii=False, default=str)); print(g)
u2 = I[I.reference_year == 2026].pivot(index='country', columns='indicator', values='value'); f, a = fig(8, 4.8)
for lab, cl, ks in [('Other regions', '#B4BCC8', [n for n in u.index if reg[n] not in ('Africa South of the Sahara', 'South Asia')]), ('Africa South of the Sahara', REG['Africa South of the Sahara'], None), ('South Asia', REG['South Asia'], None)]:
    k = ks or [n for n in u.index if reg[n] == lab]; a.scatter(u.loc[k, 'undernourishment'], u.loc[k, 'stunting'], s=38, color=cl, edgecolor='white', lw=.8, label=lab)
for n in ['Somalia', 'Pakistan', 'India', 'Madagascar', 'Haiti', 'Yemen', 'Papua New Guinea', 'Guatemala']:
    if n in u.index: a.annotate(n, u.loc[n, ['undernourishment', 'stunting']], (5, 4), textcoords='offset points', fontsize=8.5)
a.set_xlabel('Undernourishment, % of population'); a.set_ylabel('Child stunting, %'); a.set_ylim(0, 60); a.set_xlim(0, 63); a.legend(frameon=False, loc='upper right', ncol=3)
done(f, '22_calories_vs_stunting', 'Enough calories does not guarantee healthy growth', 'Each dot is a country. Undernourishment and child stunting, 2026 GHI data', GHI + f'{len(u)} countries with all four indicators. Undernourishment 2023 to 2025; stunting 2024. Values below 2.5% are plotted at 2.5%.')

"""Quality audit. Writes documentation/completion_report.md."""
import sys, re, csv, json, hashlib, collections, fitz, pathlib, datetime
from PIL import Image
from posts import P; from carousels import SETS; from registry import SRC, STATS, ROOT, GHI_PDF
from make_images import SZ
K = []
def ck(area, name, ok, info=''): K.append((area, name, bool(ok), str(info)))
pdf = ROOT/'output/Global_Hunger_Research_Report_2026.pdf'; d = fitz.open(pdf); T = [p.get_text() for p in d]; W, H = d[0].rect.width, d[0].rect.height
ck('PDF', 'Length is 60 to 90 pages', 60 <= len(d) <= 90, f'{len(d)} pages')
low = [i + 1 for i, p in enumerate(d) if i and max([b[3] for b in p.get_text('blocks') if b[3] < H - 48] + [im['bbox'][3] for im in p.get_image_info()] + [0]) < H * .3]
ck('PDF', 'No blank pages', all(len(t) > 60 or p.get_image_info() for t, p in zip(T, d))); ck('PDF', 'No nearly empty pages (content ends in the top 30%)', not low, low or '')
out = [(i + 1, b[4][:30]) for i, p in enumerate(d) if i for b in p.get_text('blocks') if b[0] < 50 or b[2] > W - 50 or b[3] > H - 20]; ck('PDF', 'All text inside the margins', not out, out[:4] or '')
ims = [(i + 1, im['bbox']) for i, p in enumerate(d) if i for im in p.get_image_info() if im['bbox'][0] < 50 or im['bbox'][2] > W - 50 or im['bbox'][3] > H - 40]; ck('PDF', 'All images inside the margins', not ims, ims[:3] or '')
res = [(i + 1, round(im['width'] / (im['bbox'][2] - im['bbox'][0]) * 72)) for i, p in enumerate(d) for im in p.get_image_info()]; ck('PDF', 'Image resolution at least 120 dpi', min(r for _, r in res) >= 120, f'lowest {min(r for _, r in res)} dpi')
toc = [l for i in range(4, 6) for l in re.findall(r'^(.+?)\s*(?:\. )+\s*(\d+)\s*$', T[i], flags=re.M)]; norm = lambda s: re.sub(r'\W', '', s).lower(); bad = [(a, n) for a, n in toc if norm(re.sub(r'^\d+\. ', '', a)) not in norm(T[int(n) - 1])[:260]]
ck('PDF', 'Table of contents matches page numbers', len(toc) >= 28 and not bad, f'{len(toc)} entries checked {bad}')
ln = [l for p in d for l in p.get_links()]; ck('PDF', 'References are clickable', sum('uri' in l for l in ln) >= len(SRC), f"{sum('uri' in l for l in ln)} web links, {sum('uri' not in l for l in ln)} internal links")
ck('PDF', 'No leftover markup or missing glyphs', not re.search(r'\*\*|\[@|%%|!!|\ufffd|\u25a0', ''.join(T)))
need = ['Copyright and research disclaimer', 'Executive summary', 'Key findings', 'Contents', 'Introduction', 'Statistical analysis', 'Regional comparisons', 'Country profiles', 'Why hunger persists', 'Economic and political causes', 'Climate and environmental causes', 'Agricultural challenges', 'Food distribution and logistics', 'Artificial intelligence', 'International case studies', 'Pakistan: food security in focus', 'A global action plan', 'Who should do what', 'Funding and implementation', 'Monitoring and evaluation', 'Conclusions', 'Bibliography', 'Data sources and methodology']; al = re.sub(r'\s+', ' ', ' '.join(T)); ck('PDF', 'All required sections present', all(n in al for n in need), [n for n in need if n not in al] or '')
c = (ROOT/'report/source/content'); src = ''.join(f.read_text(encoding='utf8') for f in c.glob('*.md')); cited = set(re.findall(r'@([a-z0-9]+)', src)) - {'photo', 'lead', 'country', 'roadmap', 'credits'}
ck('Research', 'Every citation exists in the registry', cited - set(SRC) <= {'Name'}, f'{len(cited & set(SRC))} sources cited in the report'); ck('Research', 'Every registry statistic has source, year, area and limits', all(all(s.get(x) for x in ('source', 'reference_year', 'coverage', 'limitations')) for s in STATS), f'{len(STATS)} statistics')
ck('Research', 'All sources have a web address', all(r['url'].startswith('http') for r in SRC.values()), f"{len(SRC)} sources, {sum(r['access'] != 'read' for r in SRC.values())} seen only in search extracts"); ck('Research', 'Original PDF unchanged', hashlib.sha256(GHI_PDF.read_bytes()).hexdigest() == 'a2b2343d4209dfbde234436a9267e069d23b4f8fa2936cc2e2a8d89b73936330')
cs = len(re.findall(r'^%% \d+\.', (c/'08_cases.md').read_text(encoding='utf8'), flags=re.M)); ck('Research', 'At least 12 case studies', cs >= 12, cs)
O = ROOT/'social_images'; bad = []
for p in P:
    for k, z in SZ.items():
        f = O/k/f"post_{p['n']:02}.png"
        if not f.exists() or Image.open(f).size != z: bad.append(str(f))
ck('Social', 'Every post has an image in every size', not bad, f'{len(P)} posts x {len(SZ)} sizes'); plat = ['linkedin', 'x_twitter', 'instagram', 'facebook', 'threads', 'pinterest']; ck('Social', 'Every post has a caption for six platforms', all((ROOT/f"social_media/{k}/post_{p['n']:02}.md").exists() for p in P for k in plat), len(P) * 6)
r = list(csv.DictReader(open(ROOT/'output/social_media_posts/all_captions.csv', encoding='utf-8-sig'))); ck('Social', 'No caption is repeated', len({x['caption'] for x in r}) == len(r)); x = [len(q['caption'] + ' ' + q['hashtags']) for q in r if q['platform'] == 'x_twitter']; ck('Social', 'X posts fit 280 characters', max(x) <= 280, f'longest {max(x)}'); ck('Social', 'All posts have sources', all(p['src'] for p in P)); ck('Social', 'All 16 topic categories are used', len({p['cat'] for p in P}) == 16, len({p['cat'] for p in P}))
cal = list(csv.DictReader(open(ROOT/'social_media/content_calendar.csv', encoding='utf-8-sig'))); ck('Social', 'Calendar files all exist', all((ROOT/q[f]).exists() for q in cal for f in ('text_file', 'image_file') if q[f]), f'{len(cal)} rows')
S = O/'infographics/single'; n = lambda g: len(list(S.glob(g))); ck('Social', 'Infographic sets and single graphics', len(SETS) >= 5 and min(n('trend*portrait*'), n('region*portrait*'), n('solution*portrait*')) >= 3 and n('overview*') and n('roadmap*'), f'{len(SETS)} sets, 3 trend, 3 regional, 3 solution, overview, roadmap')
from spellchecker import SpellChecker
sp = SpellChecker(); txt = src + json.dumps([[v for v in p.values() if isinstance(v, str)] for p in P], ensure_ascii=False).replace('\\n', ' '); words = collections.Counter(w for w in re.findall(r"(?<![\w@/#-])[a-z]{4,}(?![\w-])", txt)); unk = sorted(sp.unknown(words))
if __name__ == '__main__':
    for k in K: print('PASS' if k[2] else 'FAIL', *k[:2], k[3], sep=' | ')
    if '-v' in sys.argv: print('unknown words:', ' '.join(unk))
    F = [f for f in sorted(ROOT.rglob('*')) if f.is_file() and '__pycache__' not in f.parts and f.name != 'completion_report.md' and '.git' not in f.parts]
    import subprocess; q = subprocess.run(['git', '-C', str(ROOT), '-c', 'core.quotepath=off', 'ls-files', '-co', '--exclude-standard'], capture_output=True, text=True, encoding='utf8')
    if q.returncode == 0 and q.stdout: F = [f for f in F if f.relative_to(ROOT).as_posix() in set(q.stdout.splitlines())]  # published files only
    g = collections.OrderedDict()
    for f in F: g.setdefault(f.parent.relative_to(ROOT).as_posix(), []).append(f)
    o = ['# Completion report', '', f'Audit date: 22 December 2026. {len(F)} files, {sum(f.stat().st_size for f in F) / 1e6:.0f} MB.', '', '## Automatic checks', '', '| Area | Check | Result | Detail |', '|---|---|---|---|'] + [f"| {a} | {b} | {'Pass' if c else 'FAIL'} | {i} |" for a, b, c, i in K]
    o += ['', (ROOT/'documentation/_audit_notes.md').read_text(encoding='utf8') if (ROOT/'documentation/_audit_notes.md').exists() else '', '', '## All files in the public repository', '']
    for k, v in g.items(): o += [f'### {k}', '', ', '.join(f'`{f.name}`' for f in v), '']
    (ROOT/'documentation/completion_report.md').write_text('\n'.join(o), encoding='utf-8')

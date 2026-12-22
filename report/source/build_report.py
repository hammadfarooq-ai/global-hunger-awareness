"""Builds output/Global_Hunger_Research_Report_2026.pdf from report/source/content/*.md"""
import sys, re, pathlib, html
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'analysis/scripts'))
from registry import SRC
import pandas as pd
from PIL import Image as PI
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.pdfbase import pdfmetrics; from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import *
from reportlab.platypus.tableofcontents import TableOfContents
F = 'C:/Windows/Fonts/'
for n, f in [('S', 'segoeui'), ('SB', 'segoeuib'), ('SI', 'segoeuii'), ('SBI', 'segoeuiz'), ('G', 'georgia'), ('GB', 'georgiab')]: pdfmetrics.registerFont(TTFont(n, F + f + '.ttf'))
pdfmetrics.registerFontFamily('S', normal='S', bold='SB', italic='SI', boldItalic='SBI')
NAVY, GREEN, AMBER, INK, MUTE, TINT, LINE = map(HexColor, ['#14213D', '#00875A', '#D97706', '#1E293B', '#5B6475', '#F1F6F4', '#D5DBE3'])
W, H = A4; M = 2 * cm; TW = W - 2 * M
def P(n, **k): return PS(n, **{**dict(fontName='S', fontSize=10, leading=14.6, textColor=INK, spaceAfter=7), **k})
ST = dict(b=P('b'), lead=P('lead', fontName='G', fontSize=13, leading=19, textColor=NAVY, spaceAfter=12), h2=P('h2', fontName='GB', fontSize=15, leading=19, textColor=NAVY, spaceBefore=12, spaceAfter=6, keepWithNext=1),
  h3=P('h3', fontName='SB', fontSize=11.2, leading=15, textColor=GREEN, spaceBefore=7, spaceAfter=3, keepWithNext=1), li=P('li', leftIndent=13, bulletIndent=2, spaceAfter=4), call=P('call', fontName='SB', fontSize=10.6, leading=15.4, textColor=NAVY, spaceAfter=0),
  th=P('th', fontName='SB', fontSize=8.6, leading=11.4, textColor=white, spaceAfter=0), td=P('td', fontSize=8.6, leading=11.6, spaceAfter=0), ct=P('ct', fontName='SB', fontSize=10.4, leading=13, textColor=NAVY, spaceAfter=0), chip=P('chip', fontName='SB', fontSize=7.8, leading=10, textColor=GREEN, alignment=2, spaceAfter=0),
  cf=P('cf', fontSize=8.7, leading=11.9, spaceAfter=0), num=P('num', fontName='GB', fontSize=19, leading=23, textColor=GREEN, spaceAfter=2), nl=P('nl', fontSize=8.6, leading=11.4, spaceAfter=0), cr=P('cr', fontSize=7.4, leading=9.5, textColor=MUTE, spaceAfter=8), bib=P('bib', fontSize=8, leading=10.3, leftIndent=22, firstLineIndent=-22, spaceAfter=2.6))
missing = set()
def inl(t):
    t = html.escape(t, quote=False)
    def cite(m):
        o = []
        for k in re.split(r'[;,]\s*', m[1]):
            k = k.strip().lstrip('@')
            if k not in SRC: missing.add(k); continue
            o.append(f'<a href="#ref_{SRC[k]["n"]}" color="#00875A">{SRC[k]["n"]}</a>')
        return '<font size="7.4" color="#00875A">[' + ', '.join(o) + ']</font>'
    t = re.sub(r'\[@([^\]]+)\]', cite, t); t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t); return re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
def tbl(rows, widths=None):
    n = len(rows[0])
    if not widths:
        L = [max(8, min(46, max(len(re.sub(r'\[@.*?\]', '', r[i])) for r in rows))) ** .72 for i in range(n)]
        lw = [max(max(pdfmetrics.stringWidth(w, 'SB', 8.8) for r in rows for w in re.sub(r'\[@.*?\]|\*', '', r[i]).split() or ['x']) + 13, 0) for i in range(n)]
        widths = [TW * x / sum(L) for x in L]
        for _ in range(6):
            d = [max(0, a - b) for a, b in zip(lw, widths)]; s = sum(d)
            if s < .5: break
            sp = [max(0, b - a) for a, b in zip(lw, widths)]; widths = [w + x - s * y / (sum(sp) or 1) for w, x, y in zip(widths, d, sp)]
    full = rows; t = Table([[Paragraph(inl(c), ST['th' if i == 0 else 'td']) for c in r] for i, r in enumerate(rows)], colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, TINT]), ('LINEBELOW', (0, 0), (-1, -1), .4, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6), ('TOPPADDING', (0, 0), (-1, -1), 4.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    return [KeepTogether([t, Spacer(1, 10)])] if len(rows) <= 11 else [t, Spacer(1, 10)]
def card(line):
    p = [x.strip() for x in line[2:].split('|')]; fs = [x.split(':', 1) for x in p[1:]]; chip = ''
    if fs[0][0] in ('Status',): chip = fs[0][1].strip(); fs = fs[1:]
    cells = [Paragraph(f'<font name="SB" color="#00875A">{a.strip()}.</font> ' + inl(b.strip()), ST['cf']) for a, b in fs]
    rows = [[Paragraph(inl(p[0]), ST['ct']), Paragraph(chip, ST['chip'])]] + [cells[i:i + 2] + [''] * (2 - len(cells[i:i + 2])) for i in range(0, len(cells), 2)]
    s = [('BACKGROUND', (0, 0), (-1, 0), TINT), ('LINEBEFORE', (0, 0), (0, -1), 2.4, GREEN), ('LINEBELOW', (0, -1), (-1, -1), .5, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8)]
    if len(cells) % 2: s.append(('SPAN', (0, len(rows) - 1), (1, len(rows) - 1)))
    if not chip: s.append(('SPAN', (0, 0), (1, 0)))
    t = Table(rows, colWidths=[TW / 2] * 2); t.setStyle(TableStyle(s)); return KeepTogether([t, Spacer(1, 9)])
def stats(line):
    c = [x.strip().split('|') for x in line.split('::') if x.strip()]; w = TW / len(c)
    t = Table([[[Paragraph(a, ST['num']), Paragraph(inl(f'{b} [@{k}]'), ST['nl'])] for a, b, k in c]], colWidths=[w] * len(c))
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), TINT), ('LINEABOVE', (0, 0), (-1, 0), 2, GREEN), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 11), ('TOPPADDING', (0, 0), (-1, -1), 9), ('BOTTOMPADDING', (0, 0), (-1, -1), 11)])); return [Spacer(1, 4), t, Spacer(1, 12)]
def callout(t):
    x = Table([[Paragraph(inl(t), ST['call'])]], colWidths=[TW]); x.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), HexColor('#FDF3E3')), ('LINEBEFORE', (0, 0), (0, -1), 3, AMBER), ('LEFTPADDING', (0, 0), (-1, -1), 13), ('RIGHTPADDING', (0, 0), (-1, -1), 12), ('TOPPADDING', (0, 0), (-1, -1), 9), ('BOTTOMPADDING', (0, 0), (-1, -1), 10)])); return KeepTogether([Spacer(1, 5), x, Spacer(1, 11)])
OPT = ROOT/'report/assets/charts_pdf'; OPT.mkdir(exist_ok=True)
figs = []
def chart(n):
    f = next((ROOT/d/f'{n}.png' for d in ('visualizations/charts', 'visualizations/maps') if (ROOT/d/f'{n}.png').exists())); im = PI.open(f); w = TW * SCALE.get(n, 1); h = w * im.height / im.width; figs.append(n)
    o = OPT/f'{n}.png'
    if not o.exists() or o.stat().st_mtime < f.stat().st_mtime: im.convert('RGB').quantize(200, dither=0).save(o, optimize=True)
    return KeepTogether([Spacer(1, 4), Image(str(o), w, h), Spacer(1, 10)])
D = pd.read_csv(ROOT/'data/processed/ghi_scores_2026_edition.csv', encoding='utf-8-sig').set_index('country'); IL = pd.read_csv(ROOT/'data/processed/ghi_indicators_long.csv', encoding='utf-8-sig')
def country(c):
    r = D.loc[c]; i = IL[(IL.country == c) & (IL.reference_year == 2026)].set_index('indicator'); v = lambda k: ('n.a.' if k not in i.index or pd.isna(i.value[k]) else f'{i.value[k]:.1f}%' + ('*' if str(i.flag.get(k)) == 'GHI estimate' else ''))
    s = [str(r[f'ghi_{y}']).replace('nan', 'n.a.') for y in (2000, 2006, 2012, 2018, 2026)]; s = ['n.a.' if x in ('—', '-') else x.rstrip('*') for x in s]
    rk = 'Not ranked' if pd.isna(r.rank_2026) else str(r.rank_2026).replace('.0', ''); sev = r.severity_2026 + (' (provisional)' if r.provisional else '')
    rows = [['GHI 2000', '2006', '2012', '2018', '2026', 'Rank', 'Severity'], s + [rk, sev], ['Under-nourishment', '', 'Stunting', '', 'Wasting', '', 'Under-5 mortality'], [v('undernourishment'), '', v('stunting'), '', v('wasting'), '', v('mortality')]]
    big = P('x', fontName='SB', fontSize=10.5, leading=13, textColor=NAVY, spaceAfter=0); sm = P('y', fontSize=7.8, leading=10, textColor=MUTE, spaceAfter=0)
    rows[2][0] = 'Undernourishment'; t = Table([[Paragraph(x, big if j % 2 else sm) for x in r] for j, r in enumerate(rows)], colWidths=[TW * k for k in (.13, .11, .13, .11, .13, .13, .26)])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), TINT), ('LINEABOVE', (0, 0), (-1, 0), 1.5, GREEN), ('LINEABOVE', (0, 2), (-1, 2), .4, LINE), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3), ('SPAN', (0, 2), (1, 2)), ('SPAN', (0, 3), (1, 3)), ('SPAN', (2, 2), (3, 2)), ('SPAN', (2, 3), (3, 3)), ('SPAN', (4, 2), (5, 2)), ('SPAN', (4, 3), (5, 3))]))
    est = '* Estimate by the GHI authors, not a survey value. ' if any('*' in v(k) for k in ('undernourishment', 'stunting', 'wasting', 'mortality')) else ''
    return [t, Paragraph(est + 'Source: 2026 GHI. Indicator values use 2021 to 2025 data.', ST['cr'])]
def roadmap():
    c = [('0 to 2 years', 'Save lives', '#B23A1E', ['Emergency food access', 'Child wasting treatment', 'Faster, early aid', 'Less food waste', 'Protected monitoring']), ('3 to 5 years', 'Repair systems', '#B85F00', ['Modern small farms', 'Rural infrastructure', 'Farmer finance', 'School meals', 'Supply chains', 'Climate adaptation']), ('5 to 15 years', 'Remove root causes', '#00704A', ['Sustainable farming', 'Poverty reduction', 'International cooperation', 'Resilient food systems', 'Universal nutrition'])]
    hd = P('rh', fontName='SB', fontSize=9, leading=12, textColor=white, spaceAfter=1); ht = P('rt', fontName='GB', fontSize=15, leading=19, textColor=white, spaceAfter=0); n = 0; r1, r2 = [], []
    for a, b, k, it in c:
        r1.append([Paragraph(a, hd), Paragraph(b, ht)]); q = []
        for x in it: n += 1; q.append(Paragraph(f'<b>{n}</b>&nbsp;&nbsp;{x}', P('ri', fontSize=9.6, leading=13, spaceAfter=6)))
        r2.append(q)
    t = Table([r1, r2], colWidths=[TW / 3] * 3); t.setStyle(TableStyle([('BACKGROUND', (i, 0), (i, 0), HexColor(c[i][2])) for i in range(3)] + [('BACKGROUND', (0, 1), (-1, 1), TINT), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEAFTER', (0, 0), (1, -1), 4, white), ('LEFTPADDING', (0, 0), (-1, -1), 11), ('TOPPADDING', (0, 0), (-1, -1), 10), ('BOTTOMPADDING', (0, 0), (-1, -1), 10)])); return [Spacer(1, 4), t, Spacer(1, 12)]
PHH = {'Introduction': 2.2, 'Why hunger persists': 1.9, 'Climate and environmental causes': 2.6}  # smaller photo bands keep chapters from spilling onto an almost empty page
SCALE = {'03_undernourishment_world': .86, '04_undernourishment_regions': .84, 'map_1_severity_2026': .84, '05_highest_scores': .8, '08_severity_by_region': .84, '21_pace': .84, '01_world_ghi_trend': .9, '10_focus_countries': .82, '17_drivers': .84, '20_cost_scale': .84, '19_food_waste': .8}
class Opener(Flowable):
    def __init__(s, num, title, photo=None): super().__init__(); s.num, s.t, s.photo = num, title, photo; s.p = Paragraph(title, P('ot', fontName='GB', fontSize=27, leading=33, textColor=NAVY, spaceAfter=0))
    def wrap(s, w, h): s.w = w; _, s.ph = s.p.wrap(w, h); s.ih = PHH.get(s.t, 4.7) * cm if s.photo else 0; return w, s.ph + 34 + s.ih + (12 if s.photo else 0)
    def draw(s):
        c = s.canv; y = s.ph + 34 + (s.ih + 12 if s.photo else 0)
        if s.photo:
            im = PI.open(ROOT/f'report/assets/photos/{s.photo}.jpg'); r = s.w / s.ih; h = im.width / r; t = (im.height - h) * (.12 if s.photo == 'farmer' else .45); o = OPT/f'ph_{s.photo}_band.jpg'; im.crop((0, int(t), im.width, int(t + h))).resize((1500, int(1500 / r))).save(o, quality=86); c.drawImage(str(o), 0, y - s.ih, s.w, s.ih); y -= s.ih + 12
        c.setFillColor(GREEN); c.setFont('SB', 9.5); c.drawString(0, y - 11, f'CHAPTER {s.num}' if s.num else 'OVERVIEW'); c.setFillColor(AMBER); c.rect(0, y - 20, 42, 2.4, 0, 1); s.p.drawOn(c, 0, y - 24 - s.ph)
class Doc(BaseDocTemplate):
    chap = ''
    def beforeDocument(s): s.chap = ''
    def afterFlowable(s, f):
        if isinstance(f, Opener):
            k = 'c_' + re.sub(r'\W+', '', f.t); s.canv.bookmarkPage(k); s.canv.addOutlineEntry(f.t, k, 0); s.notify('TOCEntry', (0, (f'{f.num}. ' if f.num else '') + f.t, s.page, k)); s.chap = f.t; s.canv._doc_chap = f.t
        elif isinstance(f, Paragraph) and f.style.name == 'h2':
            k = f'h_{s.page}_{abs(hash(f.getPlainText()))}'; s.canv.bookmarkPage(k); s.canv.addOutlineEntry(f.getPlainText(), k, 1)
def body(c, d):
    c.setStrokeColor(LINE); c.setLineWidth(.5); c.line(M, H - 1.35 * cm, W - M, H - 1.35 * cm); c.setFont('S', 7.8); c.setFillColor(MUTE); c.drawString(M, H - 1.15 * cm, 'GLOBAL HUNGER: FROM CRISIS TO SOLUTIONS'); c.drawRightString(W - M, 1.05 * cm, str(d.page)); c.drawString(M, 1.05 * cm, 'December 2026')
def cover(c, d):
    im = PI.open(ROOT/'report/assets/photos/terraces.jpg'); h = H * .56; r = W / h; w = min(im.width, int(im.height * r)); hh = int(w / r); o = OPT/'cover.jpg'; x = (im.width - w) // 2; im.crop((x, im.height - hh, x + w, im.height)).save(o, quality=90); c.drawImage(str(o), 0, H - h, W, h)
    c.setFillColor(NAVY); c.rect(0, 0, W, H - h, 0, 1); c.setFillColor(AMBER); c.rect(0, H - h - 5, W, 5, 0, 1); y = H - h - 62; c.setFillColor(white); c.setFont('GB', 39); c.drawString(M, y, 'Global Hunger'); c.setFont('G', 28); c.drawString(M, y - 37, 'From Crisis to Solutions'); c.setFillColor(HexColor('#D8E2EE')); c.setFont('S', 12.2)
    for i, l in enumerate(['Understanding 2000\u20132026 Trends, Root Causes, Global Inequality,', 'and a Roadmap Toward a Hunger-Free World']): c.drawString(M, y - 70 - i * 17, l)
    c.setFont('SB', 10); c.setFillColor(HexColor('#F0C36A')); c.drawString(M, 2.5 * cm, 'RESEARCH REPORT  |  DECEMBER 2026'); c.setFont('S', 7.4); c.setFillColor(HexColor('#9FB0C6')); c.drawString(M, 1.4 * cm, 'Cover photo: Hapao rice terraces, Philippines. Arian Zwegers, CC BY 2.0 (cropped).')
S = []; num = [0]; front = {'Executive summary', 'Key findings'}
def parse(text):
    L = text.split('\n'); i = 0; pend = None
    while i < len(L):
        l = L[i].rstrip(); i += 1
        if not l: continue
        if l.startswith('# '):
            t = l[2:]; ph = cr = None
            if i < len(L) and L[i].startswith('@photo '): ph, cr = L[i][7:].split('|', 1); i += 1
            if t not in front: num[0] += 1
            S.extend([PageBreak(), Opener(None if t in front else num[0], t, ph)]); S.append(Paragraph(inl(cr) + ' (cropped).' if cr else '&nbsp;', ST['cr']))
        elif l.startswith('## '): S.append(Paragraph(inl(l[3:]), ST['h2']))
        elif l.startswith('### '): S.append(Paragraph(inl(l[4:]), ST['h3']))
        elif l.startswith('@lead '): S.append(Paragraph(inl(l[6:]), ST['lead']))
        elif l.startswith('@country '): S.extend(country(l[9:]))
        elif l == '@roadmap': S.extend(roadmap())
        elif l == '@credits':
            rows = [[c.strip() for c in x.strip('| ').split(' | ')] for x in (ROOT/'report/assets/photos/CREDITS.md').read_text(encoding='utf8').splitlines() if x.startswith('|') and '---' not in x]; S.extend(tbl([r[1:4] for r in rows]))
        elif l.startswith('!! '): S.append(callout(l[3:]))
        elif l.startswith('!['): S.append(chart(l[2:-1]))
        elif l.startswith('::'): S.extend(stats(l))
        elif l.startswith('%%'):
            k = card(l)
            if S and isinstance(S[-1], Paragraph) and S[-1].style.name == 'h2': S.append(KeepTogether([S.pop()] + list(k._content)))
            else: S.append(k)
        elif l.startswith('|'):
            r = [l]
            while i < len(L) and L[i].startswith('|'): r.append(L[i]); i += 1
            S.extend(tbl([[c.strip() for c in x.strip().strip('|').split('|')] for x in r if not re.match(r'^\|[-| ]+\|$', x)]))
        elif l.startswith('- '): S.append(Paragraph(inl(l[2:]), ST['li'], bulletText='\u2022'))
        elif re.match(r'\d+\. ', l): n, t = l.split('. ', 1); S.append(Paragraph(inl(t), PS('ln', parent=ST['li'], leftIndent=22), bulletText=n + '.'))
        else: S.append(Paragraph(inl(l), ST['b']))
toc = TableOfContents(); toc.levelStyles = [P('t0', fontSize=10, leading=12.4, spaceBefore=0, spaceAfter=0, textColor=NAVY)]; toc.dotsMinLevel = 0; toc.tableStyle = TableStyle([('TOPPADDING', (0, 0), (-1, -1), 1.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 3.4), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0)])
legal = [Spacer(1, 1), Paragraph('Copyright and research disclaimer', PS('q', parent=ST['h2'], fontSize=20, leading=26))] + [Paragraph(inl(x), ST['b']) for x in [
 '© 2026 Global Hunger Research, Solutions & Awareness Initiative. The original text, charts and graphics are licensed under CC BY-NC 4.0: you may share and adapt them for non-commercial use if you give credit. The code is under the MIT License. Third-party data and photographs keep their own licences.',
 '**Suggested citation.** Global Hunger Research, Solutions & Awareness Initiative (2026). *Global Hunger: From Crisis to Solutions.* December 2026.',
 '**Independence.** This is an independent desk study. It is not published, endorsed or reviewed by the United Nations, the publishers of the Global Hunger Index or any other organisation cited in it.',
 '**How it was made.** The research, analysis, writing and design were carried out with the help of an AI system, using published sources. It has not been peer reviewed. An expert should review it before it is used for policy, funding or medical decisions.',
 '**Accuracy.** Figures were checked against the source text where it could be opened. Sources that could be seen only in search extracts are marked † in the bibliography. Hunger data are revised often, so please check the latest releases.',
 '**No professional advice.** Nothing in this report is medical, legal or investment advice. A child who may be severely malnourished needs a health worker at once.',
 '**Maps.** Boundaries and names on maps do not imply any opinion on the legal status of a country or territory.',
 '**Images.** Photographs show places and farming, not people in distress. Credits are listed in the methodology appendix.',
 '**Data date.** Information was collected up to 22 December 2026.']]
def merge():
    i = 0
    while i < len(S) - 1:
        a, b = S[i], S[i + 1]
        if isinstance(a, Paragraph) and a.style.name in ('h2', 'h3') and isinstance(b, KeepTogether): S[i:i + 2] = [KeepTogether([a] + list(b._content))]
        i += 1
def main():
    out = ROOT/'output/Global_Hunger_Research_Report_2026.pdf'
    d = Doc(str(out), pagesize=A4, title='Global Hunger: From Crisis to Solutions', author='Global Hunger Research, Solutions & Awareness Initiative', subject='Global hunger 2000-2026: trends, causes, solutions and roadmap', lang='en')
    fr = Frame(M, 1.55 * cm, TW, H - 3.2 * cm, 0, 0, 0, 0); d.addPageTemplates([PageTemplate('cover', [fr], onPage=cover), PageTemplate('body', [fr], onPage=body)])
    S.extend([NextPageTemplate('body'), PageBreak()] + legal); C = ROOT/'report/source/content'; parse((C/'00_front.md').read_text(encoding='utf8')); S.extend([PageBreak(), Paragraph('Contents', PS('ch', parent=ST['h2'], fontSize=26, leading=34)), Spacer(1, 6), toc])
    for f in sorted(C.glob('*.md'))[1:-1]: parse(f.read_text(encoding='utf8'))
    num[0] += 1; S.extend([PageBreak(), Opener(num[0], 'Bibliography'), Paragraph('&nbsp;', ST['cr']), Paragraph('Numbers match the references in the text. All links were accessed on 22 December 2026. † Seen only in search extracts; check before quoting on its own.', ST['b'])])
    def brk(u):
        if len(u) < 92: return html.escape(u)
        i = max(u.rfind(c, 40, 90) for c in '/-') + 1; return html.escape(u[:i]) + '<br/>' + brk(u[i:])
    for r in SRC.values(): S.append(Paragraph(f'<a name="ref_{r["n"]}"/><b>{r["n"]}.</b>&nbsp;&nbsp;{html.escape(r["org"])}. <i>{html.escape(r["title"])}</i>. {r["pub"].rstrip(".")}.{" †" if r["access"] != "read" else ""} <a href="{html.escape(r["url"])}" color="#00704A">{brk(r["url"])}</a>', ST['bib']))
    parse((C/'11_appendix.md').read_text(encoding='utf8')); merge(); d.multiBuild(S); print('missing keys', missing, '| charts', len(figs)); 
    import fitz, shutil; (ROOT/'report/generated').mkdir(exist_ok=True); shutil.copy2(out, ROOT/'report/generated'/out.name); print('pages', len(fitz.open(out)), round(out.stat().st_size / 1e6, 1), 'MB')
if __name__ == '__main__': main()

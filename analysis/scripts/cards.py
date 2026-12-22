"""Pillow layout engine for every campaign graphic."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
from registry import SRC
ROOT = pathlib.Path(__file__).resolve().parents[2]; F = 'C:/Windows/Fonts/'; _c = {}
def font(n, s):
    k = (n, int(s))
    if k not in _c: _c[k] = ImageFont.truetype(F + {'R': 'segoeui', 'B': 'segoeuib', 'S': 'seguisb', 'G': 'georgiab'}[n] + '.ttf', int(s))
    return _c[k]
THEME = {'light': dict(bg='#FFFFFF', ink='#14213D', mute='#4B5563', acc='#00794F', tint='#EFF5F3', line='#D5DBE3', bar='#00875A'), 'navy': dict(bg='#14213D', ink='#FFFFFF', mute='#CBD5E3', acc='#F2B84B', tint='#1F3056', line='#3A4D77', bar='#F2B84B'), 'sand': dict(bg='#FBF3E4', ink='#14213D', mute='#55503F', acc='#9A4A00', tint='#F3E4C8', line='#DCC9A3', bar='#C2610C')}
def wrap(d, t, f, w):
    o = []
    for para in t.split('\n'):
        l = ''
        for x in para.split(' '):
            if l and d.textlength(l + ' ' + x, font=f) > w: o.append(l); l = x
            else: l = (l + ' ' + x).strip()
        o.append(l)
    return o
def fit(d, t, n, w, h, hi, lo, lh=1.2):
    s = hi
    while s > lo:
        f = font(n, s); L = wrap(d, t, f, w)
        if len(L) * s * lh <= h and max(d.textlength(x, font=f) for x in L) <= w: break
        s -= 2
    f = font(n, s); return f, wrap(d, t, f, w), s * lh
def put(d, x, y, L, f, lh, c):
    for l in L: d.text((x, y), l, font=f, fill=c); y += lh
    return y
SHORT = {'sofi26': 'FAO et al., SOFI 2026', 'sofipr': 'FAO, SOFI 2026', 'ghi26': '2026 Global Hunger Index', 'grfc26': 'Global Report on Food Crises 2026', 'ipcsdn': 'WFP, FAO and UNICEF, 2026', 'unsdn': 'UN News, Nov 2026', 'women': 'FAO, 2023', 'fwi': 'UNEP Food Waste Index 2024', 'faoloss': 'FAO, 2025', 'cold': 'UNEP and FAO, 2022', 'bags': 'Brander et al., Food Policy, 2020', 'dtmaize': 'Lunduka et al., 2017', 'oneacre': 'NBER Working Paper 26054, 2019', 'monsoon': 'University of Chicago, 2025', 'nuru': 'Mrisho et al., 2020', 'scout': 'WFP Innovation Accelerator, 2026', 'ortiz': 'Ortiz-Bobea et al., Nature Climate Change, 2021', 'disaster': 'FAO, 2025', 'niger': 'World Resources Institute', 'nutri': 'World Bank, 2024', 'school': 'WFP, 2025', 'wbcash': 'Jeong and Trako, World Bank, 2022', 'bgdwb': 'World Bank Economic Review, 2026', 'nepal': 'Conway et al., 2020', 'brazil': 'FAO Brazil, 2025', 'nasho': 'Aga Khan University, WHO, BISP and WFP, 2026', 'ilo': 'ILO, 2024', 'gfn': 'Global FoodBanking Network, 2026', 'ceres': 'Ceres2030, 2020', 'ipcpak': 'WFP and FAO, Dec 2026', 'pakwater': 'Ministry of Water Resources via ProPakistani, 2026', 'pakflood': 'Profit, Pakistan Today, 2025', 'exports': 'IFPRI', 'wbpov': 'World Bank, 2026', 'sudkitchen': 'Islamic Relief, 2025', 'oecd': 'OECD, 2026', 'kenya': 'NBER, 2025'}
def srcline(keys): return 'Source: ' + '; '.join(SHORT[k] for k in keys)
PAL = ['#B8336A', '#D97706', '#3565B5', '#00875A']
def visual(im, d, box, vis, T, s):
    x, y, w, h = box; k = vis[0]
    if k == 'num':
        f, L, lh = fit(d, vis[1], 'G', w, h * .62, 190 * s, 50 * s, 1.12); g, M, gl = fit(d, vis[2], 'S', w, h * .34, 46 * s, 26 * s, 1.28); t = len(L) * lh + 14 * s + len(M) * gl; yy = y + max(0, (h - t) / 2); yy = put(d, x, yy, L, f, lh, T['acc']); put(d, x, yy + 14 * s, M, g, gl, T['ink'])
    elif k == 'vs':
        n = 2; col = w / h > 1.05; g = 22 * s; bw, bh = ((w - g) / 2, min(h, 400 * s)) if col else (w, (h - g) / 2); yo = y + (h - bh) / 2 if col else y
        fs = min(118 * s, bh * .45, min(100 * (bw - 62 * s) / d.textlength(a[0], font=font('G', 100)) for a in vis[1:]))
        for i, (a, b) in enumerate(vis[1:]):
            bx, by = (x + i * (bw + g), yo) if col else (x, y + i * (bh + g)); d.rounded_rectangle((bx, by, bx + bw, by + bh), 14 * s, fill=T['tint']); d.rectangle((bx, by + 14 * s, bx + 7 * s, by + bh - 14 * s), fill=T['bar']); f = font('G', fs); m, M, ml = fit(d, b, 'R', bw - 56 * s, bh - fs * 1.2 - 46 * s, 38 * s, 22 * s, 1.26); t = fs * 1.2 + 10 * s + len(M) * ml; yy = by + (bh - t) / 2; d.text((bx + 30 * s, yy), a, font=f, fill=T['acc']); put(d, bx + 30 * s, yy + fs * 1.2 + 10 * s, M, m, ml, T['ink'])
    elif k == 'bars':
        R = vis[1]; rh = min(h / len(R), 150 * s); mx = max(r[1] for r in R); yy = y + (h - rh * len(R)) / 2; fs = min(36 * s, rh * .3); f = font('S', fs); b = font('B', fs * 1.1); vw = max(d.textlength(r[2], font=b) for r in R) + 16 * s
        for n, v, l in R:
            d.text((x, yy), n, font=f, fill=T['ink']); bh = rh * .32; by = yy + fs * 1.45; bl = max(6 * s, (w - vw) * v / mx); d.rounded_rectangle((x, by, x + bl, by + bh), 4 * s, fill=T['bar']); d.text((x + bl + 12 * s, by + bh / 2), l, font=b, fill=T['ink'], anchor='lm'); yy += rh
    elif k == 'rows':
        R = vis[1]; rh = min(h / len(R), 128 * s); yy = y + (h - rh * len(R)) / 2; b = font('B', min(44 * s, rh * .42)); vw = max(d.textlength(r[1], font=b) for r in R) + 26 * s
        for i, (n, v) in enumerate(R):
            if i: d.line((x, yy, x + w, yy), fill=T['line'], width=max(1, int(2 * s)))
            f, L, lh = fit(d, n, 'S', w - vw, rh * .86, min(36 * s, rh * .36), 19 * s, 1.18); put(d, x, yy + (rh - len(L) * lh) / 2, L, f, lh, T['ink']); d.text((x + w, yy + rh / 2), v, font=b, fill=T['acc'], anchor='rm'); yy += rh
    elif k == 'steps':
        R = vis[1]; rh = min(h / len(R), 138 * s); yy = y + (h - rh * len(R)) / 2; r = min(31 * s, rh * .36); fs = min(fit(d, t, 'S', w - r * 2 - 26 * s, rh * .92, min(42 * s, rh * .42), 20 * s, 1.18)[0].size for t in R); f = font('S', fs); b = font('B', r * .98)
        for i, t in enumerate(R):
            cy = yy + rh / 2; d.ellipse((x, cy - r, x + 2 * r, cy + r), fill=T['bar']); d.text((x + r, cy - 1), str(i + 1), font=b, fill='#14213D' if T is THEME['navy'] else '#FFFFFF', anchor='mm'); L = wrap(d, t, f, w - 2 * r - 26 * s); put(d, x + 2 * r + 24 * s, cy - len(L) * fs * 1.18 / 2 - fs * .08, L, f, fs * 1.18, T['ink']); yy += rh
    elif k in ('line', 'lines'):
        ser = [('', vis[2])] if k == 'line' else vis[2]; X = vis[1]; h2 = min(h, w * .72); y += (h - h2) / 2; h = h2; mx = max(max(v) for _, v in ser) * 1.12; f = font('S', 27 * s); b = font('B', 34 * s); names = k == 'lines'; r = max([d.textlength(n, font=f) for n, _ in ser]) + 20 * s if names else 46 * s; L0 = 34 * s; pw = w - L0 - r; ph = h - 60 * s; px = lambda q: x + L0 + pw * (q - X[0]) / (X[-1] - X[0]); py = lambda v: y + 14 * s + (ph - 14 * s) * (1 - v / mx); step = 10 if mx > 24 else 5
        for g in range(0, int(mx) + 1, step): d.line((x + L0, py(g), x + L0 + pw, py(g)), fill=T['line'], width=max(1, int((3 if g == 0 else 1.5) * s)))
        lab = X if len(X) <= 6 else [q for q in X if q in (X[0], 2015, 2020, X[-1])]
        for q in lab: d.text((px(q), y + ph + 14 * s), str(q), font=font('R', 26 * s), fill=T['mute'], anchor='ma')
        for i, (n, V) in enumerate(ser):
            c = PAL[i] if names else T['bar']; P = [(px(a), py(v)) for a, v in zip(X, V)]; d.line(P, fill=c, width=max(3, int(6 * s)), joint='curve')
            for j, (p, v) in enumerate(zip(P, V)):
                if len(X) <= 6 or j in (0, len(X) - 1): d.ellipse((p[0] - 9 * s, p[1] - 9 * s, p[0] + 9 * s, p[1] + 9 * s), fill=c, outline=T['bg'], width=max(1, int(2 * s)))
                low = 0 < j < len(X) - 1 and v < V[j - 1] and v < V[j + 1]; dx = 22 * s if 0 < j and V[j - 1] > v and not low else 0
                if not names: d.text((p[0] + dx, p[1] + (16 * s if low else -16 * s)), f'{v:.1f}', font=b, fill=T['ink'], anchor='mt' if low else 'mb')
                elif j in (0, len(X) - 1):
                    dn = any(o[j] > v and o[j] - v < mx * .15 for _, o in ser); d.text((p[0], p[1] + (16 * s if dn else -14 * s)), f'{v:.1f}', font=font('B', 27 * s), fill=T['ink'], anchor='mt' if dn else 'mb')
            if names: d.text((P[-1][0] + 16 * s, P[-1][1]), n, font=f, fill=T['ink'], anchor='lm')
def card(path, size, tag, head, vis, note, src, theme='light', photo=None, page=None, cover=False):
    W, H = size; T = THEME[theme]; im = Image.new('RGB', size, T['bg']); d = ImageDraw.Draw(im); wide = W / H > 1.2; s = H / 760 if wide else W / 1080; m = (54 if wide else 72) * s; top = m; safe = H > W * 1.7
    if safe: top = 250 * s
    pw = 0; cr = ''
    if photo:
        n, cr = photo; ph = Image.open(ROOT/f'report/assets/photos/{n}.jpg').convert('RGB')
        bx = (int(W * .7), 0, W, H) if wide else (0, 0, W, int(H * (.5 if cover else .3 if not safe else .34))); bw, bh = bx[2] - bx[0], bx[3] - bx[1]; r = max(bw / ph.width, bh / ph.height); ph = ph.resize((round(ph.width * r), round(ph.height * r)), Image.LANCZOS); a, b = (ph.width - bw) // 2, int((ph.height - bh) * .4); im.paste(ph.crop((a, b, a + bw, b + bh)), bx[:2])
        if wide: pw = W * .3
        else: top = bh + 46 * s
    x = m; w = W - pw - 2 * m; bot = H - (150 * s if safe else 0) - m * .8
    ff = font('R', 21 * s if not wide else 18.5 * s); st = srcline(src) + ('. Photo: ' + cr if cr else ''); L = wrap(d, st, ff, w); lh = ff.size * 1.32; fy = bot - lh * (len(L) + 1) - 6 * s; d.line((x, fy - 16 * s, x + w, fy - 16 * s), fill=T['line'], width=max(1, int(2 * s))); yy = put(d, x, fy, L, ff, lh, T['mute']); d.text((x, yy + 4 * s), 'Global Hunger: From Crisis to Solutions', font=font('B', ff.size), fill=T['ink'])
    if page: d.text((x + w, yy + 4 * s), page, font=font('B', ff.size), fill=T['ink'], anchor='ra')
    d.rectangle((x, top, x + 56 * s, top + 7 * s), fill=T['bar']); d.text((x, top + 18 * s), tag, font=font('B', (26 if not wide else 22) * s), fill=T['acc']); y = top + 66 * s; end = fy - 40 * s
    if wide:
        cw = w * .44 if vis else w; f, HL, l = fit(d, head, 'G', cw, (end - y) * .72, 62 * s, 30 * s, 1.18); y2 = put(d, x, y, HL, f, l, T['ink']) + 18 * s; nf, N, nl = fit(d, note, 'R', cw, end - y2, 29 * s, 19 * s, 1.34); put(d, x, y2, N, nf, nl, T['mute'])
        if vis: visual(im, d, (x + cw + w * .06, m + 10 * s, w * .5, end - m - 10 * s), vis, T, s * .92)
    else:
        f, HL, l = fit(d, head, 'G', w, (end - y) * (.5 if cover else .3), (82 if cover else 68) * s, 38 * s, 1.17); y = put(d, x, y, HL, f, l, T['ink']) + 22 * s; nf, N, nl = fit(d, note, 'R', w, 200 * s, 33 * s, 25 * s, 1.34)
        if not vis: put(d, x, y, N, nf, nl, T['mute'])
        else: ny = end - len(N) * nl; put(d, x, ny, N, nf, nl, T['mute']); visual(im, d, (x, y + 8 * s, w, ny - y - 36 * s), vis, T, s)
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True); im.save(path, optimize=True); return path

"""Creates all campaign images. Run: python -X utf8 make_images.py"""
import sys, shutil, pathlib
from concurrent.futures import ProcessPoolExecutor
from cards import *; import cards
from posts import P; from carousels import SETS, SPECIAL
O = ROOT/'social_images'
SZ = {'instagram/square': (1080, 1080), 'instagram/portrait': (1080, 1350), 'instagram/story': (1080, 1920), 'linkedin': (1200, 627), 'x_twitter': (1600, 900), 'facebook': (1200, 630), 'pinterest': (1000, 1500)}
CR = {'drought': 'rawpixel, CC0', 'maize': 'Ramadhani Mushi, CC BY 4.0, cropped', 'irrigation': 'Todd Huffman, CC BY 2.0, cropped', 'ricefield': 'shankar s., CC BY 2.0, cropped', 'terraces': 'Arian Zwegers, CC BY 2.0, cropped'}
PH = {12: 'maize', 18: 'drought'}
def slug(p): return f"post_{p['n']:02}"
def theme(p): return ['light', 'navy', 'sand'][p['n'] % 3]
def job(a): return str(card(*a[0], **a[1]))
def jobs():
    J = []
    for p in P:
        ph = PH.get(p['n']); ph = (ph, CR[ph]) if ph else None
        for k, z in SZ.items(): J.append(((O/k/f'{slug(p)}.png', z, p['cat'].upper(), p['head'], p['vis'], p['note'], p['src'], theme(p), None if k == 'instagram/square' else ph), {}))
    for n, (t, ph, S) in SETS.items():
        for i, (h, v, note, src) in enumerate(S): J.append(((O/'infographics'/n/f'slide_{i + 1:02}.png', (1080, 1350), t.upper(), h, v, note, src, 'navy' if i in (0, len(S) - 1) else 'light', (ph, CR[ph]) if i == 0 else None), dict(page=f'{i + 1}/{len(S)}', cover=i == 0)))
    for n, (t, h, v, note, src, th) in SPECIAL.items():
        for z, x in (((1080, 1350), 'portrait'), ((1600, 900), 'landscape')): J.append(((O/'infographics/single'/f'{n}_{x}.png', z, t, h, v, note, src, th), {}))
    return J
def block(d, x, y, w, t, T, s=1): d.rectangle((x, y, x + 60, y + 8), fill=T['bar']); f, L, lh = fit(d, t, 'G', w, 130, 46, 32); return put(d, x, y + 22, L, f, lh, T['ink']) + 18
def foot(im, d, W, H, src):
    T = THEME['light']; f = font('R', 24); L = wrap(d, src, f, W - 160); y = H - 70 - 32 * (len(L) + 1); d.line((80, y - 20, W - 80, y - 20), fill=T['line'], width=2); y = put(d, 80, y, L, f, 32, T['mute']); d.text((80, y + 4), 'Global Hunger: From Crisis to Solutions', font=font('B', 24), fill=T['ink'])
def overview():
    W, H = 1600, 3000; T = THEME['light']; im = Image.new('RGB', (W, H), '#FFFFFF'); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 430), fill='#14213D'); d.text((80, 80), 'Global hunger in 2026', font=font('G', 92), fill='#FFFFFF'); put(d, 80, 215, wrap(d, 'Hunger fell for almost two decades. Since 2018 progress has stalled. Here is the picture, and what can change it.', font('R', 40), 1400), font('R', 40), 56, '#CBD5E3')
    for i, (a, b) in enumerate([('645 million', 'people undernourished, 2025'), ('266 million', 'in acute food insecurity, 47 countries, 2025'), ('2.69 billion', 'cannot afford a healthy diet, 2025')]): x = 80 + i * 490; d.rounded_rectangle((x, 490, x + 460, 720), 14, fill=T['tint']); d.text((x + 30, 520), a, font=font('G', 60), fill=T['acc']); put(d, x + 30, 612, wrap(d, b, font('S', 31), 400), font('S', 31), 40, T['ink'])
    y = block(d, 80, 790, 700, 'The long fall, then the stall', T); visual(im, d, (80, y, 690, 480), v3, T, .82); d.text((80, y + 500), 'World GHI score. Lower is better.', font=font('R', 27), fill=T['mute'])
    y = block(d, 840, 790, 680, 'Where scores are highest', T); visual(im, d, (840, y, 680, 480), SPECIAL['region_1_ghi_scores'][2], T, .8); d.text((840, y + 500), 'Regional GHI score, 2026.', font=font('R', 27), fill=T['mute'])
    y = block(d, 80, 1500, 700, 'What drives acute hunger', T); visual(im, d, (80, y, 690, 420), P[7]['vis'], T, .95); d.text((80, y + 440), 'People by main driver, 2025.', font=font('R', 27), fill=T['mute'])
    y = block(d, 840, 1500, 680, 'Children under five, 2024', T); visual(im, d, (840, y, 680, 420), P[20]['vis'], T, .85)
    d.rectangle((0, 2140, W, 2760), fill='#EFF5F3'); y = block(d, 80, 2190, 1400, 'What works', T)
    A = ['Treat and prevent child malnutrition', 'Give cash early, before shocks hit', 'Support small farmers with a package', 'Store and move food better', 'Expand school meals', 'Protect aid access and peace']
    for i, t in enumerate(A): x = 80 + (i % 2) * 740; yy = y + 10 + (i // 2) * 135; d.ellipse((x, yy, x + 72, yy + 72), fill=T['bar']); d.text((x + 36, yy + 35), str(i + 1), font=font('B', 36), fill='#FFFFFF', anchor='mm'); L = wrap(d, t, font('S', 37), 600); put(d, x + 96, yy + 36 - len(L) * 23, L, font('S', 37), 46, T['ink'])
    foot(im, d, W, H, 'Sources: 2026 Global Hunger Index; FAO et al., SOFI 2026; Global Report on Food Crises 2026. The groups counted overlap and must not be added.'); p = O/'infographics/single/overview_global_hunger.png'; im.save(p, optimize=True); return p
def roadmap():
    W, H = 1600, 2400; T = THEME['light']; im = Image.new('RGB', (W, H), '#FFFFFF'); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 400), fill='#14213D'); d.text((80, 75), 'A roadmap to end hunger', font=font('G', 88), fill='#FFFFFF'); put(d, 80, 205, wrap(d, 'Three stages that overlap. Each action needs an owner, a budget and a public result.', font('R', 40), 1400), font('R', 40), 56, '#CBD5E3'); y = 460
    for t, n, c, L in [('0 to 2 years', 'Save lives', '#B23A1E', ['Emergency food access', 'Child wasting treatment', 'Faster, early aid', 'Less food waste', 'Protected crisis monitoring']), ('3 to 5 years', 'Repair systems', '#B85F00', ['Modern small farms', 'Rural roads and power', 'Farmer finance', 'School meals', 'Better supply chains', 'Climate adaptation']), ('5 to 15 years', 'Remove root causes', '#00704A', ['Sustainable farming', 'Poverty reduction', 'International cooperation', 'Resilient food systems', 'Good nutrition for everyone'])]:
        d.rectangle((80, y, 560, y + 500), fill=c); d.text((120, y + 50), t, font=font('B', 38), fill='#FFFFFF'); put(d, 120, y + 115, wrap(d, n, font('G', 62), 400), font('G', 62), 74, '#FFFFFF'); d.rectangle((560, y, 1520, y + 500), fill='#F6F8FA'); rh = 460 / len(L)
        for i, a in enumerate(L): cy = y + 20 + rh * (i + .5); d.ellipse((610, cy - 13, 636, cy + 13), fill=c); d.text((670, cy), a, font=font('S', 40), fill=T['ink'], anchor='lm')
        y += 540
    d.text((80, y + 6), 'How we will know:', font=font('B', 34), fill=T['ink']); put(d, 80, y + 56, wrap(d, 'No area in famine by 2028. World GHI score below 17.6 by 2031. No country at a serious level by 2041. These are our proposed targets, not forecasts.', font('R', 34), 1440), font('R', 34), 46, T['mute'])
    foot(im, d, W, H, 'Source: recommendations of this report. Baseline: 2026 Global Hunger Index.'); p = O/'infographics/single/roadmap_food_security_action.png'; im.save(p, optimize=True); return p
v3 = P[2]['vis']
if __name__ == '__main__':
    J = jobs(); only = sys.argv[1] if len(sys.argv) > 1 else ''; J = [j for j in J if only in str(j[0][0]).replace('\\', '/')]
    with ProcessPoolExecutor(4) as ex: n = len(list(ex.map(job, J, chunksize=6)))
    if not only: (O/'infographics/single').mkdir(parents=True, exist_ok=True); overview(); roadmap(); n += 2
    print(n, 'images')

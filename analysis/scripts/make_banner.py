"""Creates assets/github-banner.png (README hero) and assets/social-preview.png (1280 x 640)."""
from PIL import Image, ImageDraw
from cards import font, wrap, put, ROOT
def make(W, H, out, title):
    s = W / 1600; NAVY = (20, 33, 61); im = Image.new('RGB', (W, H), NAVY); ph = Image.open(ROOT/'report/assets/photos/terraces.jpg').convert('RGB'); pw = int(W * .5); r = max(pw / ph.width, H / ph.height); ph = ph.resize((round(ph.width * r), round(ph.height * r)), Image.LANCZOS); a, b = (ph.width - pw) // 2, int((ph.height - H) * .7); ph = ph.crop((a, b, a + pw, b + H)); m = Image.new('L', (pw, 1)); m.putdata([int(255 * min(1, max(0, (i / pw - .02) / .5)) ** 1.3) for i in range(pw)]); im.paste(ph, (W - pw, 0), m.resize((pw, H)))
    d = ImageDraw.Draw(im); x = 80 * s; y = H * .115; d.rectangle((x, y, x + 72 * s, y + 8 * s), fill='#F2B84B'); d.text((x, y + 24 * s), 'RESEARCH AND AWARENESS INITIATIVE  |  2026', font=font('B', 23 * s), fill='#F2B84B'); y += 68 * s
    d.text((x, y), 'Global Hunger', font=font('G', title * s), fill='#FFFFFF'); y += title * 1.16 * s; d.text((x, y), 'From Crisis to Solutions', font=font('G', title * .56 * s), fill='#FFFFFF'); y += title * .92 * s
    f = font('R', 29 * s); y = put(d, x, y, wrap(d, 'Hunger trends from 2000 to 2026, their root causes, and a realistic roadmap toward a hunger-free world.', f, 760 * s), f, 41 * s, '#D8E2EE') + 30 * s
    for i, (n, t) in enumerate([('28.2 to 18.1', 'world hunger score, 2000 to 2026'), ('645 million', 'people undernourished, 2025')]): q = x + i * 395 * s; d.rectangle((q, y, q + 5 * s, y + 88 * s), fill='#F2B84B'); d.text((q + 20 * s, y - 6 * s), n, font=font('G', 46 * s), fill='#FFFFFF'); d.text((q + 20 * s, y + 58 * s), t, font=font('S', 22 * s), fill='#D8E2EE')
    im.save(ROOT/'assets'/out, optimize=True)
if __name__ == '__main__': make(1600, 640, 'github-banner.png', 108); make(1280, 640, 'social-preview.png', 112)

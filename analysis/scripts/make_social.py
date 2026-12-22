"""Writes every caption, thread, script, calendar row and documentation file."""
import csv, json, re, pathlib, shutil, datetime as dt
from posts import P; from carousels import SETS, SPECIAL; from registry import SRC, ROOT
S = ROOT/'social_media'; I = ROOT/'social_images'; SITE = 'Full report: Global Hunger: From Crisis to Solutions (2026). [add your public link]'
TAG = {'Global hunger statistics': 'DataLiteracy', 'Historical hunger trends': 'HungerTrends', 'Countries most affected': 'HumanitarianCrisis', 'Hidden causes of hunger': 'RootCauses', 'Food waste': 'FoodWaste', 'Agricultural innovation': 'AgInnovation', 'AI and technology': 'AIForGood', 'Climate change': 'ClimateAction', 'Child malnutrition': 'ChildNutrition', 'Successful solutions': 'WhatWorks', 'Global case studies': 'CaseStudy', "Pakistan's situation": 'Pakistan', 'What governments can do': 'PublicPolicy', 'What businesses can do': 'ResponsibleBusiness', 'What individuals can do': 'TakeAction', 'Future of global food security': 'ZeroHunger2030'}
H = {'linkedin': '#FoodSecurity #GlobalDevelopment #SDG2 #{t}', 'x_twitter': '#ZeroHunger #{t}', 'instagram': '#ZeroHunger #FoodSecurity #EndHunger #SDG2 #LearnOnInstagram #{t}', 'facebook': '#ZeroHunger #{t}', 'threads': '#{t}', 'pinterest': '#FoodSecurity #Infographic #{t}'}
IMG = {'linkedin': 'linkedin', 'x_twitter': 'x_twitter', 'instagram': 'instagram/portrait', 'facebook': 'facebook', 'threads': 'instagram/square', 'pinterest': 'pinterest'}
def tags(k, p): return H[k].format(t=TAG[p['cat']])
def cap(k, p):
    if k == 'linkedin': return '\n\n'.join(x for x in [p['hook'], p['msg'], 'The evidence: ' + p['stat'], p['story'], 'What to do: ' + p['sol'], p['close'], p['cta']] if x)
    if k == 'pinterest': t, d = p['pin'].split('|'); return f'Title: {t}\n\nDescription: {d}'
    return p[{'x_twitter': 'x', 'instagram': 'ig', 'facebook': 'fb', 'threads': 'th'}[k]]
def refs(ks): return '\n'.join(f"- {SRC[k]['org']}. {SRC[k]['title']} ({SRC[k]['pub']}). {SRC[k]['url']}" + ('' if SRC[k]['access'] == 'read' else ' (seen in search extracts only; open before quoting)') for k in ks)
def w(p, t): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t.rstrip() + '\n', encoding='utf-8')
rows = []
for p in P:
    n = f"{p['n']:02}"
    core = f"""## Content\n\n1. **Post number:** {p['n']}\n2. **Topic:** {p['topic']} ({p['cat']})\n3. **Opening:** {p['hook']}\n4. **Main message:** {p['msg']}\n5. **Verified statistics:** {p['stat']}\n6. **Human context:** {p['story'] or 'Not used. This post is about data or policy.'}\n7. **Practical insight:** {p['sol']}\n8. **Closing statement:** {p['close']}\n9. **Call to action:** {p['cta']}\n10. **Hashtags:** see each platform below\n11. **Sources:**\n\n{refs(p['src'])}\n"""
    full = f"# Post {p['n']}: {p['topic']}\n\n{core}\n"
    for k in IMG:
        im = f"social_images/{IMG[k]}/post_{n}.png"; c = cap(k, p); full += f"## {k.replace('x_twitter', 'X (Twitter)').title() if k != 'x_twitter' else 'X (Twitter)'}\n\nImage: `{im}`\n\n{c}\n\n{tags(k, p)}\n\n"
        w(S/k/f'post_{n}.md', f"# Post {p['n']}: {p['topic']}\n\n**Image:** `{im}`\n\n**Alt text:** {p['head']}. {p['note']}\n\n## Caption\n\n{c}\n\n{tags(k, p)}\n\n## Sources\n\n{refs(p['src'])}")
        rows.append([p['n'], p['cat'], p['topic'], k, c, tags(k, p), im, '; '.join(SRC[s]['url'] for s in p['src'])])
    w(ROOT/f'output/social_media_posts/post_{n}.md', full)
    w(S/'stories'/f'story_{n}.md', f"# Story {p['n']}: {p['topic']}\n\n**Image:** `social_images/instagram/story/post_{n}.png`\n\n**Sticker idea:** {['Poll: Did you know this? Yes / No', 'Question box: What would you add?', 'Link sticker: Read the report'][p['n'] % 3]}\n\n**Reply text:** {p['cta']}\n\n## Sources\n\n{refs(p['src'])}")
with open(ROOT/'output/social_media_posts/all_captions.csv', 'w', newline='', encoding='utf-8-sig') as f: c = csv.writer(f); c.writerow(['post', 'category', 'topic', 'platform', 'caption', 'hashtags', 'image', 'source_urls']); c.writerows(rows)
# carousels and LinkedIn documents
from PIL import Image
CAP = {'set1_understanding_hunger_numbers': 'Five hunger measures, explained in seven slides. Save it for the next time you see a hunger headline.', 'set2_why_hunger_persists': 'The world grows enough food. So why are people hungry? Five causes, and one place to act on each.', 'set3_food_loss_and_waste': 'Follow our food from field to bin, then try the weekly plan on the last slide.', 'set4_first_1000_days': 'What happens between pregnancy and a second birthday lasts a lifetime. Here is what helps.', 'set5_solutions_that_work': 'Not promises. Tested ideas, with their limits. Which one could work where you live?', 'set6_pakistan_food_security': 'Pakistan has made real progress on hunger, and has lost some of it. Here are the facts and three priorities.'}
(ROOT/'output/campaign_assets/linkedin_documents').mkdir(parents=True, exist_ok=True)
for n, (t, _, sl) in SETS.items():
    b = '\n'.join(f"{i}. `slide_{i:02}.png`: {h}" + (f" ({v[1]} {v[2]})" if v and v[0] == 'num' else '') + f". {note}" for i, (h, v, note, s) in enumerate(sl, 1)); ks = list(dict.fromkeys(k for x in sl for k in x[3]))
    w(S/'carousels'/f'{n}.md', f"# Carousel: {t}\n\n**Images:** `social_images/infographics/{n}/`\n\n**LinkedIn document:** `output/campaign_assets/linkedin_documents/{n}.pdf`\n\n## Instagram caption\n\n{CAP[n]}\n\n#ZeroHunger #FoodSecurity #EndHunger #SDG2\n\n## LinkedIn document caption\n\n{t}: a short briefing for people who work in policy, business or education. Every figure names its source and year.\n\nWhich slide is most relevant to your work?\n\n#FoodSecurity #GlobalDevelopment #SDG2\n\n## Slides\n\n{b}\n\n## Sources\n\n{refs(ks)}")
    im = [Image.open(I/'infographics'/n/f'slide_{i + 1:02}.png').convert('RGB') for i in range(len(sl))]; im[0].save(ROOT/f'output/campaign_assets/linkedin_documents/{n}.pdf', save_all=True, append_images=im[1:], resolution=144, quality=93, title=t)
# X threads
TH = {'thread_1_state_of_hunger': ('The state of world hunger', [1, 3, 4, 5, 8, 33]), 'thread_2_solutions': ('What works against hunger', [12, 14, 20, 23, 25, 22]), 'thread_3_ai_and_hunger': ('AI and hunger, without the hype', [15, 16, 17]), 'thread_4_climate': ('Climate change and food', [18, 19, 13, 25]), 'thread_5_pakistan': ('Food security in Pakistan', [28, 29])}
XTRA = {'thread_5_pakistan': [('Acute hunger, October to December 2026: 14.7 million people in crisis or worse in 71 rural districts. This covers the districts analysed, not the whole country.', ['ipcpak']), ('Water: 899 cubic metres per person a year. Below 1,000 is often called water scarcity.', ['pakwater'])]}
for n, (t, ids) in TH.items():
    x = [(P[i - 1]['x'], P[i - 1]['src'], f'post_{i:02}.png') for i in ids] + [(a, b, None) for a, b in XTRA.get(n, [])]; N = len(x) + 2; L = [f'1/{N} {t}. A short thread with sources.'] + [f'{i}/{N} {a}' for i, (a, _, _) in enumerate(x, 2)] + [f'{N}/{N} Ending hunger is not just a humanitarian responsibility. It is a global priority. Read, share and choose one action. #ZeroHunger']
    assert max(map(len, L)) <= 280, (n, max(map(len, L))); w(S/'x_twitter/threads'/f'{n}.md', f"# X thread: {t}\n\n" + '\n\n'.join(l + (f"\n\n`social_images/x_twitter/{x[i - 1][2]}`" if 0 < i <= len(x) and x[i - 1][2] else '') for i, l in enumerate(L)) + f"\n\n## Sources\n\n{refs(dict.fromkeys(k for _, b, _ in x for k in b))}")
# video scripts
V = [('Why the hunger numbers differ', 'short video', 45, 2, ['Three different numbers: 266 million, 645 million, 2.69 billion.', 'The first is acute crisis. The second is not enough calories. The third is not enough money for a healthy diet.', 'They overlap, so never add them.', 'Next time you see a number, ask: which measure, which year?']),
 ('One in thirteen', 'YouTube Short', 30, 1, ['Count to thirteen.', 'One person in thirteen does not get enough calories.', 'That is 645 million people. Fewer than in 2022. More than in 2019.', 'Follow along for solutions that work.']),
 ('The bag that fights hunger', 'YouTube Short', 40, 12, ['This is one of the best tools against seasonal hunger. It is a bag.', 'Without air, insects in the grain die, and the harvest lasts longer.', 'In a trial in Tanzania, severe hunger in the lean season fell by 38 percent.', 'Simple tools count. Share this with a farmers\' group.']),
 ('Conflict and hunger', 'short video', 45, 8, ['The biggest driver of acute hunger is not drought.', 'It is conflict: 147 million people in 19 countries.', 'War stops planting, closes markets and blocks aid.', 'That is why peace is food policy.']),
 ('Fridge check', 'YouTube Short', 30, 10, ['Open your fridge. What needs eating today?', 'Sixty percent of the food wasted by shops, restaurants and homes is wasted at home.', 'Look first. Plan three meals. Freeze the rest.', 'Weigh your waste for a week and post the result.']),
 ('AI and the monsoon', 'short video', 45, 15, ['When should I plant? For a farmer, that question can decide the year.', 'In 2025, AI-based forecasts reached 38 million farmers in India.', 'We still need independent studies of the effect on income.', 'Good AI starts with a real question.']),
 ('Help before the flood', 'YouTube Short', 45, 25, ['Imagine knowing about a flood five days early, and having cash in hand.', 'In Bangladesh, that is what happened.', 'Families lost fewer assets, and were better off three months later.', 'Early help should be normal.']),
 ('Stunting or wasting?', 'short video', 40, 21, ['Two words that people often mix up.', 'Stunting: too short for age. It builds up slowly. 150 million children.', 'Wasting: too thin for height. It can be an emergency. 43 million children.', 'If you are worried about a child, see a health worker today.']),
 ('Pakistan in one minute', 'short video', 60, 28, ['Pakistan cut its hunger score from 36.2 to 24.0 between 2000 and 2018.', 'Since then it has gone up to 25.5.', 'Fewer children are stunted. More people lack calories.', 'The systems exist: BISP and Nashonuma. They need reach and protection.']),
 ('Six conditions', 'short video', 60, 34, ['What would it take to end hunger?', 'Peace. Purchasing power. Healthy mothers and children.', 'Sustainable farms. Systems that absorb shocks. Accountability.', 'We have the knowledge, technology and resources. The challenge is turning them into action.'])]
SHOT = ['Text on screen with the opening line. Speaker or voice-over.', 'Show the graphic. Highlight each number as it is spoken.', 'Hands, tools, markets or landscapes. No images of suffering.', 'End card with the report title and call to action.']
for i, (t, k, s, n, L) in enumerate(V, 1):
    q = s / 4; w(S/'video_scripts'/f'video_{i:02}.md', f"# {t}\n\n**Format:** {k}, vertical 1080 × 1920, about {s} seconds\n\n**End card image:** `social_images/instagram/story/post_{n:02}.png`\n\n| Time | Voice-over | Picture |\n|---|---|---|\n" + '\n'.join(f'| {int(j * q)} to {int((j + 1) * q)} s | {l} | {SHOT[j]} |' for j, l in enumerate(L)) + f"\n\n**Subtitles:** use the voice-over text word for word.\n\n## Sources\n\n{refs(P[n - 1]['src'])}")
# calendar: Mon, Wed, Fri from 4 January 2027; extra formats on Tue, Thu
d = dt.date(2027, 1, 4); C = []; T9 = {'linkedin': '09:00', 'x_twitter': '12:00', 'facebook': '13:00', 'instagram': '18:00', 'threads': '19:00', 'pinterest': '20:00'}; i = 0
ex = [('instagram + linkedin', 'carousel / document', n, f'social_media/carousels/{n}.md') for n in SETS] + [('x_twitter', 'thread', n, f'social_media/x_twitter/threads/{n}.md') for n in TH] + [('instagram + youtube shorts', 'video script', v[0], f'social_media/video_scripts/video_{j:02}.md') for j, v in enumerate(V, 1)] + [('instagram + linkedin + x_twitter', 'special graphic', n, f'social_images/infographics/single/{n}_portrait.png') for n in SPECIAL] + [('pinterest + linkedin', 'infographic', 'overview', 'social_images/infographics/single/overview_global_hunger.png'), ('pinterest + linkedin', 'infographic', 'roadmap', 'social_images/infographics/single/roadmap_food_security_action.png')]
while i < len(P) or ex:
    if d.weekday() in (0, 2, 4) and i < len(P):
        p = P[i]; i += 1
        for k, h in T9.items(): C.append([d, h, k, 'post', p['n'], p['topic'], f"social_media/{k}/post_{p['n']:02}.md", f"social_images/{IMG[k]}/post_{p['n']:02}.png", 'draft'])
        C.append([d, '17:00', 'instagram story', 'story', p['n'], p['topic'], f"social_media/stories/story_{p['n']:02}.md", f"social_images/instagram/story/post_{p['n']:02}.png", 'draft'])
    elif d.weekday() in (1, 3) and ex: a = ex.pop(0); C.append([d, '17:00', a[0], a[1], '', a[2], a[3], a[3] if a[3].endswith('png') else '', 'draft'])
    elif d.weekday() < 5 and i >= len(P) and ex: a = ex.pop(0); C.append([d, '17:00', a[0], a[1], '', a[2], a[3], a[3] if a[3].endswith('png') else '', 'draft'])
    d += dt.timedelta(1)
with open(S/'content_calendar.csv', 'w', newline='', encoding='utf-8-sig') as f: c = csv.writer(f); c.writerow(['date', 'local_time', 'platform', 'format', 'post', 'topic', 'text_file', 'image_file', 'status']); c.writerows(C)
A = ROOT/'output/campaign_assets'
for s in ('infographics',): shutil.copytree(I/s, A/s, dirs_exist_ok=True)
(ROOT/'visualizations/infographics').mkdir(exist_ok=True)
for f in (I/'infographics/single').glob('*.png'): shutil.copy2(f, ROOT/'visualizations/infographics')
(I/'source_files').mkdir(exist_ok=True)
for f in ('cards.py', 'make_images.py', 'posts.py', 'carousels.py'): shutil.copy2(ROOT/'analysis/scripts'/f, I/'source_files')
shutil.copy2(ROOT/'report/assets/photos/CREDITS.md', I/'PHOTO_CREDITS.md')
w(A/'README.md', '# Campaign assets\n\nInfographic sets, single infographics and LinkedIn documents, ready to upload.\n\nThe 34 posts in seven sizes stay in `social_images/`, so there is only one master copy. Captions are in `output/social_media_posts/`.\n')
print(len(P), 'posts', len(rows), 'captions', len(C), 'calendar rows, last date', C[-1][0])

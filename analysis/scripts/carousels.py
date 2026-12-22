"""Educational carousel sets and special graphics. Slide = (head, visual, note, sources)."""
import csv, pathlib
from posts import P
R = pathlib.Path(__file__).resolve().parents[2]
_u = list(csv.DictReader(open(R/'data/datasets/03_undernourishment_world.csv', encoding='utf-8-sig'))); UY = [int(r['year']) for r in _u]
_g = {r['region']: float(r['2026']) for r in csv.DictReader(open(R/'data/datasets/02_regional_ghi_trend.csv', encoding='utf-8-sig'))}
REG26 = sorted([(k.replace('&', 'and'), x, f'{x:.1f}') for k, x in _g.items() if k != 'World'], key=lambda q: -q[1])
def v(n): return P[n - 1]['vis']
SETS = {
 'set1_understanding_hunger_numbers': ('Understanding hunger numbers', 'maize', [
  ('Hunger has many numbers. Here is what they mean.', None, 'Five measures in one minute.', ['sofi26', 'grfc26', 'ghi26']),
  ('Undernourishment', ('num', '645 million', 'people without enough calories'), 'An estimate for a whole population. It cannot show who is hungry inside a family.', ['sofi26']),
  ('Acute food insecurity', ('num', '266 million', 'people in crisis or worse, in 47 countries'), 'A current emergency that threatens lives or livelihoods. Used to plan aid.', ['grfc26']),
  ('Food insecurity', ('num', '2.1 billion', 'people without steady access to food'), 'Based on a survey of people\'s own experience. Moderate and severe levels together.', ['sofi26']),
  ('Healthy diet out of reach', ('num', '2.69 billion', 'people cannot afford one'), 'Compares local food prices with income.', ['sofi26']),
  ('Global Hunger Index', ('num', '18.1', 'world score in 2026, on a scale from 0 to 100'), 'Combines undernourishment, child stunting, child wasting and child deaths.', ['ghi26']),
  ('How to use these numbers well', ('steps', ['Name the measure', 'Give the year', 'Give the source', 'Never add overlapping groups']), 'Save this checklist.', ['sofi26', 'grfc26'])]),
 'set2_why_hunger_persists': ('Why hunger persists', 'drought', [
  ('The world grows enough food. Why are people still hungry?', None, 'Five causes, and where each one can be stopped.', ['ghi26', 'sofi26']),
  ('1. Conflict', ('num', '147.4 million', 'people in acute hunger mainly because of conflict'), 'What helps: ceasefires, safe access for aid, and protected farms and markets.', ['ghi26']),
  ('2. Low income and high prices', ('num', '1 in 3', 'people cannot afford a healthy diet'), 'What helps: jobs, cash support and lower transport and storage costs.', ['sofi26']),
  ('3. Climate', ('num', '\u221221%', 'farm productivity lost to climate change'), 'What helps: adapted seed, water storage and early warning.', ['ortiz']),
  ('4. Inequality', ('num', '24%', 'lower output on women\'s farms of equal size, because access is unequal'), 'What helps: land rights, credit and tools for women.', ['women']),
  ('5. Weak protection', ('num', '9.7%', 'of people in low-income countries have any social protection'), 'What helps: one register, regular payments and protected budgets.', ['ilo']),
  ('Hunger is a chain. Break it early.', ('steps', ['Invest before the crisis', 'Act on the first warning', 'Protect what families own', 'Support recovery']), 'Our recommendation.', ['ghi26'])]),
 'set3_food_loss_and_waste': ('Food loss and waste', 'ricefield', [
  ('From field to bin: where our food goes', None, 'What is lost, what is wasted and what you can do.', ['fwi', 'faoloss']),
  ('Lost before the shop', ('num', '13.3%', 'of food lost after harvest and before retail'), 'Damp stores, pests, poor roads and no cooling. Data: 2023.', ['faoloss']),
  ('Wasted at the end', ('num', '1.05 billion tonnes', 'wasted in homes, food services and shops'), 'Includes inedible parts such as peels and bones. Data: 2022.', ['fwi']),
  ('Who wastes the most?', v(10), 'Share of food waste, 2022.', ['fwi']),
  ('Fixes that work', ('steps', ['Airtight bags for grain', 'Crates for fruit and vegetables', 'Shared solar cold rooms', 'Donation of safe surplus']), 'Match the tool to the crop and the market.', ['bags', 'cold']),
  ('Your weekly plan', ('steps', ['Look in the fridge first', 'Plan three meals', 'Store food correctly', 'Freeze leftovers', 'Weigh your waste']), 'Start with one step.', ['fwi'])]),
 'set4_first_1000_days': ('The first 1,000 days', 'terraces', [
  ('The first 1,000 days shape a lifetime', None, 'From pregnancy to a child\'s second birthday.', ['sofi26', 'nutri']),
  ('Too short for age: stunting', ('num', '150.2 million', 'children under five, 2024'), 'Builds up slowly, often starting in pregnancy.', ['sofi26']),
  ('Too thin for height: wasting', ('num', '42.8 million', 'children under five, 2024'), 'Can be deadly. It needs treatment now.', ['sofi26']),
  ('Mothers\' health comes first', ('num', '30.7%', 'of women aged 15 to 49 have anaemia'), 'Good food and supplements protect mother and baby. Data: 2023.', ['sofi26']),
  ('What works', ('steps', ['Care and supplements in pregnancy', 'Breastfeeding support', 'Varied food from six months', 'Early treatment of wasting', 'Clean water and vaccines']), 'Together they work better than alone.', ['nutri']),
  ('A strong investment', v(22), 'World Bank estimate for 2025 to 2034.', ['nutri'])]),
 'set5_solutions_that_work': ('Solutions that work', 'irrigation', [
  ('Solutions with evidence behind them', None, 'Five tested ideas against hunger.', ['bags', 'oneacre', 'school']),
  ('Better storage', v(12), 'Airtight bags, Tanzania. Randomized trial.', ['bags']),
  ('A complete farm package', v(14), 'Seed, credit, training and market advice, Kenya. Randomized trial.', ['oneacre']),
  ('Cash before the flood', ('num', '5 days', 'before the flood peak, families receive cash'), 'Better welfare and fewer lost assets, Bangladesh.', ['bgdwb']),
  ('Meals at school', v(23), 'Almost 80 million more than in 2020.', ['school']),
  ('Trees that farmers protect', v(20), 'Niger. Restored area is an estimate.', ['niger']),
  ('What they share', ('steps', ['A clear problem', 'A simple tool', 'Local ownership', 'Money that arrives on time', 'Honest measurement']), 'Our reading of 18 case studies.', ['ghi26'])]),
 'set6_pakistan_food_security': ('Food security in Pakistan', 'irrigation', [
  ('Pakistan: progress, setback and a way forward', None, 'Key facts for 2026.', ['ghi26']),
  ('The long trend', v(28), 'Global Hunger Index score. Lower is better.', ['ghi26']),
  ('Acute hunger now', ('num', '14.7 million', 'people in crisis or worse in 71 rural districts'), 'October to December 2026. Not a national total.', ['ipcpak']),
  ('Water is running short', ('num', '899 m\u00b3', 'of water per person a year'), 'Below 1,000 m\u00b3 is often called water scarcity. Data: 2025.', ['pakwater']),
  ('A programme that gives hope', v(29), 'Benazir Nashonuma, compared with a similar group. Not a randomized trial.', ['nasho']),
  ('Three priorities', ('steps', ['Link BISP cash to food prices', 'Take Nashonuma to every high-need district', 'Pay cash before floods and droughts']), 'Our recommendations.', ['nasho', 'ghi26'])])}
SPECIAL = {
 'trend_1_world_ghi': ('HISTORICAL TREND', P[2]['head'], v(3), 'World Global Hunger Index score. Lower is better.', ['ghi26'], 'light'),
 'trend_2_undernourishment': ('HISTORICAL TREND', 'Undernourishment peaked and is falling again, slowly', ('lines', UY, [('World', [float(r['World %']) for r in _u])]), 'Percent of the world population, 2010 to 2025. Still above the 2019 level.', ['sofi26'], 'light'),
 'trend_3_africa_asia': ('HISTORICAL TREND', 'Africa and Asia have moved in opposite directions', ('lines', UY, [('Africa', [float(r['Africa']) for r in _u]), ('Asia', [float(r['Asia']) for r in _u])]), 'Undernourished share of the population, percent, 2010 to 2025.', ['sofi26'], 'light'),
 'region_1_ghi_scores': ('REGIONAL COMPARISON', 'Two regions remain at a serious level', ('bars', REG26), '2026 Global Hunger Index score. Serious means 20 to 34.9.', ['ghi26'], 'light'),
 'region_2_undernourished_people': ('REGIONAL COMPARISON', 'One in five people in Africa is undernourished', ('bars', [('Africa', 20.0, '20.0%'), ('Oceania', 8.0, '8.0%'), ('Asia', 6.0, '6.0%'), ('Latin America and Caribbean', 4.8, '4.8%')]), 'Share of population, 2025. Northern America and Europe is below 2.5%.', ['sofi26'], 'light'),
 'region_3_long_run_change': ('REGIONAL COMPARISON', 'South Asia kept improving. Africa South of the Sahara stalled.', ('lines', [2000, 2006, 2012, 2018, 2026], [('Africa S.S.', [40.7, 35.5, 29.0, 26.9, 27.5]), ('South Asia', [37.5, 34.2, 29.0, 24.7, 23.5])]), 'Global Hunger Index score. Africa S.S. means Africa South of the Sahara.', ['ghi26'], 'light'),
 'solution_1_tested_results': ('SOLUTIONS', 'Four solutions with measured results', ('rows', [('Airtight bags, Tanzania: severe lean-season hunger', '\u221238%'), ('Farm package, Kenya: maize output', '+26%'), ('Drought-tolerant maize, Zimbabwe: kg per hectare', '+617'), ('Nashonuma, Pakistan: stunting at six months', '\u221222%')]), 'The first two are randomized trials. The others compare similar groups.', ['bags', 'oneacre', 'dtmaize', 'nasho'], 'sand'),
 'solution_2_cash_or_food': ('SOLUTIONS', 'Cash or food? Ask three questions', v(24), 'Three times yes: start with cash. If not, consider food or vouchers.', ['wbcash'], 'sand'),
 'solution_3_early_action': ('SOLUTIONS', 'Act before the disaster, not after it', v(25), 'Anticipatory cash in Bangladesh. Study published in 2026.', ['bgdwb'], 'sand')}

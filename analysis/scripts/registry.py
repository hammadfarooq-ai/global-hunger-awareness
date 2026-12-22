"""Single source of truth for every external source and headline statistic.
Run directly to write research/source_registry.csv and documentation/source_log.md.
access: 'read' = text of the page, document or abstract was retrieved and the figure checked in it;
        'search' = figure seen only in search-engine extracts (site blocked or not retrieved): verify before quoting on its own."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
GHI_PDF = next((p for p in (ROOT/'data/raw/ghi_2026/2026.pdf', ROOT.parent/'2026.pdf') if p.exists()), None)  # unmodified original, CC BY-NC-ND 4.0
_S = """
ghi26|Welthungerhilfe, IFHV & Helvetas|2026 Global Hunger Index: No Security Without Food Security|Oct 2026|https://www.globalhungerindex.org|read
sofi26|FAO, IFAD, UNICEF, WFP & WHO|The State of Food Security and Nutrition in the World 2026|21 Jul 2026|https://doi.org/10.4060/cd8306en|read
sofipr|FAO|Press release on SOFI 2026|21 Jul 2026|https://www.who.int/news|read
grfc26|FAO, WFP & GNAFC|2026 Global Report on Food Crises|2026|https://doi.org/10.4060/cd9424en|read
hotspots|WFP & FAO|Hunger Hotspots: early warnings, December 2026 to May 2027 (news release)|27 Nov 2026|https://www.wfp.org/news|read
ipcpak|WFP & FAO|IPC acute food insecurity analysis for Pakistan (news release)|14 Dec 2026|https://www.wfp.org/news|read
arabpak|Arab News|Report on the Pakistan IPC analysis and its wider district coverage|Dec 2026|https://www.arabnews.com|read
ipcbgd|IPC partners, Bangladesh|IPC acute food insecurity analysis, Bangladesh|2026|https://www.ipcinfo.org|read
ipcsdn|WFP, FAO & UNICEF|Risk of famine persists as nearly 19.5 million people face acute food insecurity in Sudan|May 2026|https://www.wfp.org/news/joint-news-release-wfpfaounicef-risk-famine-persists-nearly-195-million-people-face-acute-food|read
unsdn|UN News|Aid is the 'only hope' for millions in Sudan, WFP chief warns|Nov 2026|https://news.un.org/en/story/2026/11/1168793|read
ipcoth|IPC|Country snapshots: DRC, Madagascar, Afghanistan, Yemen, Chad|2026|https://www.ipcinfo.org|search
wbpak|World Bank|Pakistan Poverty and Equity Brief, October 2026|Oct 2026|https://documents.worldbank.org/en/publication/documents-reports/documentdetail/099255104222573036|read
pakrural|Press coverage of World Bank brief|Rural and urban poverty rates, Pakistan 2024-25|Oct 2026|https://asiadaily.org/news/23339/|search
pakflood|Profit, Pakistan Today|Pakistan's flood-related economic loss revised to Rs822 billion|17 Oct 2025|https://profit.pakistantoday.com.pk/2025/10/17/pakistans-flood-related-economic-loss-revised-to-rs822-billion/|read
ochapak|UN OCHA|Pakistan 2025 Monsoon Floods Support Plan|Oct 2025|https://www.unocha.org/publications/report/pakistan/pakistan-2025-monsoon-floods-support-plan-relief-and-early-recovery-october-2025-april-2026|read
pakwater|ProPakistani, citing Ministry of Water Resources|Every Pakistani now has less than 900 cubic metres of water a year|14 Dec 2026|https://propakistani.pk/2026/12/14/every-pakistani-now-has-less-than-900-cubic-metres-of-water-a-year-and-falling/|read
pakagri|The Express Tribune|Agriculture grows 2.89% despite devastating floods|2026|https://tribune.com.pk/story/2612721/agriculture-grows-289-despite-devastating-floods-1|read
pakcpi|Dawn, citing Pakistan Bureau of Statistics|Inflation rises to 9.7pc in November|Dec 2026|https://www.dawn.com/news/2048476/inflation-rises-to-97pc-in-november|read
aqua|World Bank / FAO AQUASTAT|Agricultural share of freshwater withdrawals|2017 data|https://data.worldbank.org/indicator/ER.H2O.FWAG.ZS|search
nasho|Aga Khan University, WHO, BISP & WFP|Benazir Nashonuma Programme results|May 2026|https://www.emro.who.int/images/stories/pakistan/Benazir-Nashonuma-Programme-Results-260526.pdf|read
wbpov|World Bank|Poverty, Prosperity, and Planet (2026 overview)|Oct 2026|https://www.worldbank.org/en/publication/poverty-prosperity-and-planet|read
unhcr|UNHCR|Global Trends: Forced Displacement in 2025|Jun 2026|https://www.unhcr.org/global-trends|search
fwi|UNEP|Food Waste Index Report 2024 (press release)|27 Mar 2024|https://www.unep.org/resources/publication/food-waste-index-report-2024|read
faoloss|FAO|SDG indicator 12.3.1: food loss|2025|https://www.fao.org/sustainable-development-goals-data-portal|read
cold|UNEP & FAO|Sustainable Food Cold Chains (press release)|12 Nov 2022|https://www.unep.org/news-and-stories/press-release/amid-food-and-climate-crises-investing-sustainable-food-cold-chains|read
disaster|FAO|The Impact of Disasters on Agriculture and Food Security 2025|14 Nov 2025|https://www.fao.org/newsroom/detail/disasters-cost-global-agriculture--3.26-trillion-over-three-decades--fao-report-reveals/en|read
ortiz|Ortiz-Bobea et al., Nature Climate Change|Anthropogenic climate change has slowed global agricultural productivity growth|2021|https://doi.org/10.1038/s41558-021-01000-1|read
landdeg|FAO|The State of Food and Agriculture 2025 (press release on land degradation)|Nov 2025|https://www.fao.org/publications/sofa|read
women|FAO|The Status of Women in Agrifood Systems (press release)|13 Apr 2023|https://www.fao.org/newsroom|read
small|FAO|Small family farmers produce a third of the world's food|2021|https://www.fao.org/newsroom/detail/small-family-farmers-produce-a-third-of-the-world-s-food/en|read
fert|International Fertilizer Association|Food systems in Africa|2021|https://www.fertilizer.org/wp-content/uploads/2023/01/2021_IFA_Food_Systems_Africa.pdf|search
sofia|FAO, as summarised by MSC|The State of World Fisheries and Aquaculture 2026|Jun 2026|https://www.msc.org/media-centre/news-opinion/news/2026/06/19/five-takeaways-from-the-fao-sofia-report-2026|search
ilo|ILO|World Social Protection Report 2024-26|2024|https://www.ilo.org/resource/article/world-social-protection-report-2024-26-figures|search
exports|IFPRI|Food export restrictions have eased as Russia-Ukraine war continues|Jan 2023|https://www.ifpri.org/blog/food-export-restrictions-have-eased-russia-ukraine-war-continues-concerns-remain-key/|search
sanct|Afesorgbor, Kornher & Santeramo, The World Economy|The impacts of economic sanctions on food (prices) security|2025|https://doi.org/10.1111/twec.13739|read
school|WFP|The State of School Feeding Worldwide 2024 (news release)|Sep 2025|https://www.wfp.org/school-meals|read
nutri|World Bank|Investment Framework for Nutrition 2024 (release)|2024|https://www.worldbank.org/en/topic/nutrition|read
ceres|Ceres2030 (Cornell, IFPRI, IISD)|Ending Hunger, Increasing Incomes, and Protecting the Climate|2020|https://ceres2030.iisd.org|read
wfp27|WFP|4 things to know about WFP's 2027 Global Outlook|Nov 2026|https://www.wfp.org/stories/4-things-know-about-wfps-2027-global-outlook|read
oecd|OECD|Preliminary official development assistance, 2025|Apr 2026|https://www.oecd.org/en/data/insights/data-explainers/2026/04/a-historic-decline-in-foreign-aid-preliminary-2025-oda-data.html|search
wbcash|World Bank|Review of impact evaluations of cash and other humanitarian assistance|2020s|https://openknowledge.worldbank.org|read
manley|Manley et al., BMJ Global Health|Cash transfers and child nutritional outcomes: systematic review and meta-analysis|Dec 2020|https://doi.org/10.1136/bmjgh-2020-003621|read
kenya|NBER Working Paper 34152|Unconditional cash transfers and infant and child survival in Kenya|2025|https://www.nber.org/papers/w34152|read
mms|Cochrane Database of Systematic Reviews|Multiple micronutrient supplementation for women during pregnancy|18 Dec 2026|https://doi.org/10.1002/14651858.CD004905.pub7|read
rutf|Schoonees et al., Cochrane Database of Systematic Reviews|Ready-to-use therapeutic food for home-based rehabilitation of severe acute malnutrition|May 2019|https://doi.org/10.1002/14651858.CD009000.pub3|read
puett|Puett et al., Health Policy and Planning|Cost-effectiveness of community-based management of severe acute malnutrition, Bangladesh|2013|https://doi.org/10.1093/heapol/czs070|read
bf|The Lancet Breastfeeding Series|Key messages|2016|https://www.uib.no/sites/w3.uib.no/files/attachments/lancet_breastfeeding_series_key_messages.pdf|search
digital|Fabregas, Kremer & Schilbach, Science|Realizing the potential of digital development: the case of agricultural advice|13 Dec 2019|https://doi.org/10.1126/science.aay3038|read
nuru|Mrisho et al., Frontiers in Plant Science|Accuracy of PlantVillage Nuru in identifying cassava diseases|18 Dec 2020|https://doi.org/10.3389/fpls.2020.590889|read
monsoon|University of Chicago|AI monsoon forecasts reached 38 million Indian farmers|2025|https://climate.uchicago.edu|read
hmap|WFP|HungerMap LIVE release|Apr 2026|https://www.wfp.org/news/wfp-releases-hungermap-live-modernized-intelligence-platform-turns-data-global-hunger-early|search
scout|WFP Innovation Accelerator|SCOUT project overview|2026|https://innovation.wfp.org/node/526|read
vf|Agronomy for Sustainable Development|Vertical farming: productivity, environmental impact, and resource use. A review|2025|https://doi.org/10.1007/s13593-025-01055-w|read
solar|FAO|Positive prospects for solar-powered irrigation systems|2018|https://www.fao.org/newsroom/detail/Positive-prospects-for-solar-powered-irrigation-systems/en|search
brazil|FAO Brazil|Brasil voltou a sair do Mapa da Fome|13 Aug 2025|https://www.fao.org/brasil|read
nepal|Conway et al., American Journal of Clinical Nutrition|Drivers of stunting reduction in Nepal: a country case study|Sep 2020|https://doi.org/10.1093/ajcn/nqaa218|read
peru|Huicho et al., American Journal of Clinical Nutrition|Drivers of stunting reduction in Peru: a country case study|Sep 2020|https://doi.org/10.1093/ajcn/nqaa164|read
perublog|World Bank Development Impact blog|Did Peru's CCT program halve its stunting rate?|17 Oct 2016|https://blogs.worldbank.org/en/impactevaluations/did-peru-s-cct-program-halve-its-stunting-rate|read
ghana|Gelli et al., The Journal of Nutrition|A school meals program implemented at scale in Ghana: cluster randomized trial|Aug 2019|https://doi.org/10.1093/jn/nxz079|read
psnp|Berhane et al., Economic Development and Cultural Change|Can social protection work in Africa? Ethiopia's Productive Safety Net Programme|2014|https://doi.org/10.1086/677753|read
oneacre|NBER working paper|One Acre Fund small farmer program, western Kenya: randomized trial|n.d.|https://www.nber.org|read
dtmaize|Lunduka et al., Climate and Development|Impact of adoption of drought-tolerant maize varieties in south-eastern Zimbabwe|2017|https://doi.org/10.1080/17565529.2017.1372269|read
gfn|The Global FoodBanking Network|Annual network impact, 2025|2026|https://www.foodbanking.org|read
wings|IFPRI|Women's groups and nutrition in India (WINGS evaluation)|n.d.|https://www.ifpri.org|read
korea|Sustainability (MDPI)|The management of food waste recycling: a case study on South Korea|2024|https://doi.org/10.3390/su16020854|read
niger|World Resources Institute|Restoring Africa's degraded lands by improving farmers' rights|n.d.|https://www.wri.org/insights/restoring-africas-degraded-lands-improving-farmers-rights|read
ibli|Janzen & Carter|After the Drought: the impact of microinsurance on consumption smoothing and asset protection|2013|https://www.nber.org/papers/w19702|read
bgdaa|Climate and flood assistance study, Hydrology Research|Effects of anticipatory humanitarian cash assistance, Bangladesh|2023|https://doi.org/10.2166/nh.2023.111|read
bgdwb|The World Bank Economic Review|The importance of being early? Anticipatory cash transfers for flood-affected households|2026|https://doi.org/10.1093/wber/lhag016|read
bags|Brander, Bernauer & Huss, Food Policy|Improved on-farm storage reduces seasonal food insecurity: randomized trial in Tanzania|2020|https://doi.org/10.1016/j.foodpol.2020.101891|read
pmgkay|PRS Legislative Research|Demand for Grants 2026-27: Food and Public Distribution (India)|2026|https://prsindia.org/budgets/parliament/demand-for-grants-2026-27-analysis-food-and-public-distribution|search
usda|USDA Economic Research Service|Household Food Security in the United States in 2024|Dec 2025|https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us|read
proof|PROOF, University of Toronto|New data on household food insecurity in 2025|29 Apr 2026|https://proof.utoronto.ca|read
kerala|Agarwal, World Development|Can group farms outperform individual family farms? Empirical insights from India|2018|https://doi.org/10.1016/j.worlddev.2018.03.010|read
jpal|J-PAL|Mobile phone marketplace for agricultural trade in Uganda: evaluation summary|n.d.|https://www.povertyactionlab.org/print/pdf/node/8136361?lang=en|search
sudkitchen|Islamic Relief|Hundreds of Sudan's community kitchens forced to shut in the last six months|2025|https://reliefweb.int/report/sudan/hundreds-sudans-community-kitchens-forced-shut-last-six-months-new-islamic-relief-research-finds|search
usdaend|U.S. Department of Agriculture|USDA terminates future Household Food Security Reports (press release 0219.25)|20 Sep 2025|https://www.usda.gov/node/65839|search
rutfcost|UNICEF|What is RUTF? Five things to know|2025|https://www.unicef.org/gulf/what-rutf-five-things-know-about-ready-use-therapeutic-food|search
"""
SRC = {}
for i, l in enumerate(x for x in _S.strip().splitlines()):
    k, org, title, pub, url, acc = l.split('|')
    SRC[k] = dict(n=i + 1, org=org, title=title, pub=pub, url=url, access=acc)
_U = {
'sofipr':'https://www.fao.org/newsroom/detail/un-report--global-hunger-levels-ease-for-third-consecutive-year-as-regional-disparities-persist/en',
'hotspots':'https://www.wfp.org/news/el-nino-adds-new-hunger-hotspots-conflict-continues-drive-risk-famine-warn-fao-and-wfp',
'ipcpak':'https://www.wfp.org/news/food-insecurity-remains-major-concern-pakistan-fao-and-wfp-warn',
'arabpak':'https://www.arabnews.pk/pakistan/nearly-15-million-pakistanis-face-crisis-level-food-insecurity-as-prices-conflict-and-drought-bite-report-3010063',
'ipcbgd':'https://reliefweb.int/report/bangladesh/more-15-million-people-facing-acute-food-insecurity-bangladesh-ministry-food-un-agencies-and-partners-launch-new-national-food-security-analysis',
'fwi':'https://www.unep.org/news-and-stories/press-release/world-squanders-over-1-billion-meals-day-un-report',
'school':'https://www.wfp.org/news/wfp-report-finds-80-million-more-children-now-supported-national-school-meal-programmes',
'nutri':'https://www.worldbank.org/en/topic/nutrition/publication/investment-framework-nutrition',
'women':'https://www.fao.org/newsroom/detail/women-s-equality-in-agrifood-systems-could-boost-the-global-economy-by-1-trillion-reduce-food-insecurity-by-45-million-new-fao-report/en',
'landdeg':'https://www.fao.org/newsroom/detail/fao-report--1.7-billion-people-experience-lower-crop-yields-due-to-land-degradation/en',
'faoloss':'https://www.fao.org/sustainable-development-goals-data-portal/data/indicators/1231-global-food-losses',
'monsoon':'https://climate.uchicago.edu/news/artificial-intelligence-is-helping-indian-farmers-adapt-to-climate-change-forecast-accurately-predicting-an-unusual-monsoon-season-reached-38-million/',
'oneacre':'https://www.nber.org/papers/w26054','gfn':'https://www.foodbanking.org/news/global-food-banks-deliver-2-billion-meals-as-hunger-rises-amid-aid-cuts/',
'usda':'https://ers.usda.gov/publications/113622','wings':'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11535312/',
'brazil':'https://www.fao.org/brasil/news/detail/Brasil-voltou-a-sair-do-Mapa-da-Fome/pt','proof':'https://proof.utoronto.ca/?p=8132'}
for k, u in _U.items(): SRC[k]['url'] = u
SRC['wbcash'].update(org='Jeong & Trako, World Bank Policy Research Working Paper 10026', title='Cash and In-Kind Transfers in Humanitarian Settings: A Review of Evidence and Knowledge Gaps', pub='Apr 2022')
SRC['bgdaa']['org'] = 'Gros et al., Hydrology Research'
SRC['oneacre'].update(org='NBER Working Paper 26054', pub='2019'); SRC['vf']['org'] = 'Pennisi et al., Agronomy for Sustainable Development'
SRC['wings'].update(org='WINGS evaluation, open-access article (PMC11535312)', title="Women improving nutrition through self-help groups in India: does nutrition information help?")
SRC['usda']['pub'] = 'Dec 2025'

# statistic | reference year | coverage | source | type | methodology / limitation
_T = """
World GHI score 18.1 (moderate); 28.2 in 2000, 25.1 in 2006, 20.1 in 2012, 17.6 in 2018|2026 score uses 2021-2025 data|World|ghi26|estimate|Composite index; compare only within the 2026 edition
8 countries alarming (4 provisional) and 36 serious|2026 score (2021-2025 data)|136 countries|ghi26|estimate|4 of the alarming designations are provisional because data are incomplete
57 countries not on track to reach low hunger by 2030|2026|136 countries|ghi26|projection|Linear trend projection by the GHI authors
Median GHI 22.1 in countries with chronic high-intensity conflict vs 9.7 without conflict|2026|GHI countries|ghi26|estimate|Association, not proof of cause
Global military spending US$2.887 trillion|2025|World|ghi26|fact|As cited in the GHI report
US$10.55 billion received of US$29 billion food-crisis need|to end Oct 2025|Food-crisis countries|ghi26|fact|As cited in the GHI report
645 million undernourished (7.8%)|2025|World|sofi26|estimate|Nowcast with uncertainty range; chronic calorie deficit only
World PoU 8.7% in 2010, 7.5% in 2019, 8.6% in 2022|2010-2022|World|sofi26|estimate|Series is revised every year; use one edition only
Africa 309 million undernourished (20.0%); Asia 292 million (6.0%)|2025|Africa, Asia|sofi26|estimate|Nowcast
510-520 million projected hungry in 2030 (503 million before the Middle East conflict)|2030|World|sofi26|projection|Scenario depends on length of crisis
2.69 billion people (32.7%) cannot afford a healthy diet|2025|World|sofi26|estimate|Modelled from prices and income distributions
Moderate or severe food insecurity: Africa 56.6%, Latin America & Caribbean 22.9%, Asia 20.3%, Northern America & Europe 8.7%|2025|Regions|sofipr|estimate|FIES experience-based survey scale
150.2 million children under 5 stunted (23.2%); 42.8 million wasted|2024|World|sofi26|estimate|UNICEF-WHO-World Bank joint estimates; wasting is a point-in-time count
Anaemia 30.7% of women aged 15-49, up from 27.6% in 2012|2023|World|sofi26|estimate|Modelled
Exclusive breastfeeding 47.4%, up from 37.0% in 2012|2024|World|sofi26|estimate|Infants under six months
Post-farmgate activities are 70-75% of consumer food price|2026 report|World|sofipr|estimate|Varies by food and country
266 million in acute food insecurity (22.9% of analysed population)|2025|47 countries/territories|grfc26|estimate|Coverage changes each year; not a global count
1.4 million in IPC Phase 5; over 39 million in Phase 4|2025|6 and 32 countries|grfc26|estimate|Limited to accessible, analysed areas
35.5 million children acutely malnourished; just under 10 million severely|2025|23 nutrition-crisis countries|grfc26|estimate|Annual burden, not comparable with 42.8 million prevalence
Conflict primary driver for 147.4 million people in 19 countries|2025|Food-crisis countries|grfc26|estimate|One main driver assigned per country
Funding in five highest-concern hotspots fell 62%, US$5.1bn to US$2.0bn|2022-2025|5 hotspots|hotspots|fact|Food security and nutrition assistance only
Risk of famine in 13 areas of North Darfur and South Kordofan|to Jan 2027|Sudan|hotspots|projection|Reasonable worst-case scenario
19.5 million acutely food insecure in Sudan|2026|Sudan|ipcsdn|estimate|IPC Phase 3 or above
WFP reaches just over 3 million in Sudan; about 900,000 lost assistance|Nov 2026|Sudan|unsdn|fact|Agency-reported
14.7 million in IPC Phase 3+, incl. 1.6 million in Phase 4|Oct-Dec 2026|71 rural districts of Pakistan|ipcpak|estimate|Not national; rise from 10.6 million mainly reflects wider coverage
Pakistan GHI 25.5, rank 106 of 122; stunting 33.6%, wasting 9.8%, PoU 16.1%, child mortality 5.6%|2026 score|Pakistan|ghi26|estimate|Wasting is a GHI estimate, not a new survey
Pakistan national poverty 22% (2018-19) to 29% (2024-25)|2024-25|Pakistan|wbpak|estimate|National poverty line
Rural poverty 36.2%, urban 17.4%|2024-25|Pakistan|pakrural|estimate|Press extract of the World Bank brief
2025 floods: Rs822bn damage, Rs430bn of it in agriculture|2025|Pakistan|pakflood|estimate|Government estimate reported by press
Over 6.9 million affected; 2.2 million ha cropland destroyed|2025|Pakistan|ochapak|estimate|Rapid assessment
Water availability 899 m3 per person vs 5,260 in 1951|2025|Pakistan|pakwater|estimate|Ministry figure reported by press
Agriculture grew 2.89%; wheat 29.61 million tonnes|FY2025-26|Pakistan|pakagri|fact|Provisional national accounts reported by press
Food and non-alcoholic beverage prices up 9.55%|Nov 2026|Pakistan|pakcpi|fact|Year on year, CPI group
Agriculture takes about 94% of freshwater withdrawals|2017|Pakistan|aqua|estimate|Older reference year
Nashonuma: stunting 22% lower at 6 months (9.4 points), 18% lower at 12 months (10.1 points)|May 2026|Pakistan|nasho|estimate|Cohort comparison, not randomized; released by programme partners
Malnutrition costs Pakistan US$17bn a year, 6.4% of GNI|2026 document|Pakistan|nasho|estimate|Modelled
811 million people below US$3.00 a day, 1 in 10|2026|World|wbpov|estimate|2021 PPP line
117.8 million forcibly displaced|end 2025|World|unhcr|fact|Search extract; page blocked
1.05 billion tonnes of food waste, 132 kg per person|2022|World|fwi|estimate|Includes inedible parts; retail, food service, household
13.3% of food lost between harvest and wholesale|2023|World|faoloss|estimate|Different stage from food waste: do not add without care
526 million tonnes (12%) lost for lack of refrigeration|2017 data|World|cold|estimate|Older data
US$3.26 trillion agricultural disaster losses, about US$99bn a year|1991-2023|World|disaster|estimate|Modelled
Climate change has reduced agricultural total factor productivity by about 21% since 1961; 26-34% in warmer regions|1961-2020|World|ortiz|estimate|Econometric counterfactual
1.7 billion people live where yields are 10% lower from land degradation|2025 report|World|landdeg|estimate|Human-induced degradation
Closing gender gaps: +US$1tn GDP, 45 million fewer food insecure|2023 report|World|women|projection|Simulation
Fertilizer about 17 kg/ha in Sub-Saharan Africa vs 135 kg/ha world|2021 report|SSA, World|fert|estimate|Industry source; search extract
Social protection covers 9.7% in low-income countries vs 52.4% worldwide|2023|World|ilo|estimate|At least one benefit; search extract
17% of traded calories under export restrictions at 2022 peak, about 7.3% from July|2022|World|exports|estimate|Search extract
PoU 2.1 percentage points higher during sanctions|2000s-2022|Developing countries|sanct|estimate|Econometric; average effect
62.4% of assessed marine stocks sustainably fished|2026 report|World|sofia|estimate|Secondary summary
School meals reach 466 million children; US$84bn funding, 99% domestic; US$7-35 return per US$1|2024|World|school|estimate|Return is a modelled range
US$13bn a year extra for nutrition 2025-2034; US$23 return per US$1; 6.2 million child deaths averted|2025-2034|Low- and middle-income|nutri|projection|Modelled
US$33bn a year extra public spending to end hunger by 2030|2020 prices|Low- and middle-income|ceres|projection|2020 model, before later shocks
WFP needs US$12.15bn to reach 91 million people|2027|WFP operations|wfp27|fact|Budget requirement
ODA fell 23.1% to US$174.3bn|2025|OECD DAC|oecd|estimate|Preliminary; page blocked, search extract
Cash transfers cut stunting by 2.1 points on average; no significant effect on wasting|1997-2018 studies|LMICs|manley|fact|Meta-analysis of 74 articles
US$1,000 transfers: 48% fewer infant deaths|2025 paper|Kenya|kenya|fact|Randomized; working paper
Multiple micronutrients in pregnancy: low birthweight RR 0.88|2026 update|LMICs|mms|fact|20 trials, moderate certainty
Therapeutic food: recovery RR 1.33|2019 review|Mostly Malawi, India|rutf|fact|Moderate certainty
Community treatment US$26 per DALY averted vs US$1,344 inpatient|2013|Bangladesh|puett|fact|One setting
Digital advice: yields +4%, input adoption odds +22%|2019|LMICs|digital|fact|Meta-analysis
Nuru app 65% accurate vs extension agents 40-58%, farmers 18-31%|2020|East Africa|nuru|fact|Cassava only; 74-88% with six leaves
Vertical farms: 0.08-0.13 kg lettuce per kWh|2025 review|World|vf|fact|Leafy greens only
Global FoodBanking Network: 40.5 million people served, 534 million kg kept from waste|2025|Member network|gfn|fact|Network-reported
13.7% of US households food insecure|2024|United States|usda|fact|Households, own survey scale
24.0% of people in Canada in food-insecure households, about 9.8 million|2025|Canada|proof|fact|People, different scale from USDA
"""
STATS = [dict(zip(['statistic', 'reference_year', 'coverage', 'source', 'type', 'limitations'], l.split('|'))) for l in _T.strip().splitlines()]

def write():
    p = ROOT / 'research/source_registry.csv'
    with open(p, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['id', 'statistic', 'type', 'data_reference_year', 'geographic_coverage', 'source_organisation', 'source_title', 'publication_date', 'url', 'verification', 'methodology_limitations'])
        for i, s in enumerate(STATS, 1):
            r = SRC[s['source']]
            w.writerow([f'S{i:03}', s['statistic'], s['type'], s['reference_year'], s['coverage'], r['org'], r['title'], r['pub'], r['url'],
                        'checked in source text' if r['access'] == 'read' else 'search extract only: verify before standalone use', s['limitations']])
    o = ['# Source log', '', 'Access date for all web sources: 22 December 2026.', '', '| No. | Source | Published | Verification | Link |', '|---|---|---|---|---|']
    for r in SRC.values():
        o.append(f"| {r['n']} | {r['org']}. {r['title']} | {r['pub']} | {'text read' if r['access']=='read' else 'search extract only'} | {r['url']} |")
    (ROOT / 'documentation/source_log.md').write_text('\n'.join(o) + '\n', encoding='utf-8')
    return len(STATS), len(SRC)
if __name__ == '__main__': print(write())

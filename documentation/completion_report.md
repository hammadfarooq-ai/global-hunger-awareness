# Completion report

Audit date: 22 December 2026. 800 files, 90 MB.

## Automatic checks

| Area | Check | Result | Detail |
|---|---|---|---|
| PDF | Length is 60 to 90 pages | Pass | 78 pages |
| PDF | No blank pages | Pass |  |
| PDF | No nearly empty pages (content ends in the top 30%) | Pass |  |
| PDF | All text inside the margins | Pass |  |
| PDF | All images inside the margins | Pass |  |
| PDF | Image resolution at least 120 dpi | Pass | lowest 224 dpi |
| PDF | Table of contents matches page numbers | Pass | 31 entries checked [] |
| PDF | References are clickable | Pass | 109 web links, 279 internal links |
| PDF | No leftover markup or missing glyphs | Pass |  |
| PDF | All required sections present | Pass |  |
| Research | Every citation exists in the registry | Pass | 76 sources cited in the report |
| Research | Every registry statistic has source, year, area and limits | Pass | 66 statistics |
| Research | All sources have a web address | Pass | 78 sources, 17 seen only in search extracts |
| Research | Original PDF unchanged | Pass |  |
| Research | At least 12 case studies | Pass | 18 |
| Social | Every post has an image in every size | Pass | 34 posts x 7 sizes |
| Social | Every post has a caption for six platforms | Pass | 204 |
| Social | No caption is repeated | Pass |  |
| Social | X posts fit 280 characters | Pass | longest 224 |
| Social | All posts have sources | Pass |  |
| Social | All 16 topic categories are used | Pass | 16 |
| Social | Calendar files all exist | Pass | 270 rows |
| Social | Infographic sets and single graphics | Pass | 6 sets, 3 trend, 3 regional, 3 solution, overview, roadmap |

## Manual checks

- All 78 PDF pages were rendered to images and viewed, most at small size and 24 or more at reading size.
- All post designs were viewed in Instagram portrait, X and LinkedIn format. Square, story, Facebook and Pinterest formats were viewed as samples.
- Spelling was checked with a word list. No errors were found. A person should still proofread.
- 78 source links were tested. 56 opened normally. 22 did not give a normal reply to a script (most of them block scripts). None was reported as "not found". Run `analysis/scripts/check_links.py` to repeat the test.
- Most figures were checked in the source text. Sources marked † were seen only in search extracts.

## Incomplete or limited

| Item | Status |
|---|---|
| Expert or peer review | Not done. Needed before policy or medical use |
| Sources seen only in search extracts | Must be opened by a person, see `research_notes.md` |
| Two sources link to a home page, not the exact document | World Bank Paper 10026 and the IPC country snapshots |
| Videos | Ten scripts are ready. No video was filmed or edited |
| Public report link in posts | Posts say "read the report" without a link. Add the repository link when you post |
| Interactive charts and GeoPandas | Not used. Maps were drawn with Matplotlib |
| Corruption, unemployment and equipment | No reliable global hunger estimate was found, so none is given |
| Posting | Nothing was published. All calendar entries are drafts |


## All files in the public repository

### .

`.gitattributes`, `.gitignore`, `CITATION.cff`, `CONTRIBUTING.md`, `LICENSE`, `LICENSE-CONTENT`, `README.md`, `requirements.txt`

### analysis/notebooks

`ghi_analysis.ipynb`

### analysis/scripts

`00_fetch_sources.py`, `01_extract_ghi.py`, `02_charts.py`, `03_statistics.py`, `audit.py`, `cards.py`, `carousels.py`, `check_links.py`, `make_banner.py`, `make_docs.py`, `make_images.py`, `make_social.py`, `posts.py`, `registry.py`, `style.py`

### analysis/statistical_analysis

`indicator_correlations_2026.csv`, `regional_median_indicators_2026.csv`, `results.json`, `summary_statistics.csv`

### assets

`github-banner.png`, `social-preview.png`

### assets/readme

`report_page_01.jpg`, `report_page_04.png`, `report_page_21.png`, `report_page_62.png`

### data/datasets

`01_world_ghi_trend.csv`, `02_regional_ghi_trend.csv`, `03_undernourishment_world.csv`, `05_highest_scores.csv`, `06_largest_improvements.csv`, `07_change_since_2018.csv`, `08_severity_by_region.csv`, `10_focus_countries.csv`, `12_pakistan_indicators.csv`, `13_score_contributions.csv`, `15_healthy_diet.csv`, `21_pace.csv`

### data/processed

`README.md`

### data/raw/ghi_2026

`2026.pdf`, `README.md`

### data/raw

`ne_50m_countries.geojson`

### data/raw/sources

`urls.json`

### documentation

`_audit_notes.md`, `_methodology_intro.md`, `CONTENT_GUIDELINES.md`, `DATA_DICTIONARY.md`, `LICENSING.md`, `METHODOLOGY.md`, `README.md`, `research_notes.md`, `source_log.md`, `SOURCES.md`

### output/campaign_assets/infographics/set1_understanding_hunger_numbers

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`, `slide_07.png`

### output/campaign_assets/infographics/set2_why_hunger_persists

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`, `slide_07.png`

### output/campaign_assets/infographics/set3_food_loss_and_waste

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`

### output/campaign_assets/infographics/set4_first_1000_days

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`

### output/campaign_assets/infographics/set5_solutions_that_work

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`, `slide_07.png`

### output/campaign_assets/infographics/set6_pakistan_food_security

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`

### output/campaign_assets/infographics/single

`overview_global_hunger.png`, `region_1_ghi_scores_landscape.png`, `region_1_ghi_scores_portrait.png`, `region_2_undernourished_people_landscape.png`, `region_2_undernourished_people_portrait.png`, `region_3_long_run_change_landscape.png`, `region_3_long_run_change_portrait.png`, `roadmap_food_security_action.png`, `solution_1_tested_results_landscape.png`, `solution_1_tested_results_portrait.png`, `solution_2_cash_or_food_landscape.png`, `solution_2_cash_or_food_portrait.png`, `solution_3_early_action_landscape.png`, `solution_3_early_action_portrait.png`, `trend_1_world_ghi_landscape.png`, `trend_1_world_ghi_portrait.png`, `trend_2_undernourishment_landscape.png`, `trend_2_undernourishment_portrait.png`, `trend_3_africa_asia_landscape.png`, `trend_3_africa_asia_portrait.png`

### output/campaign_assets/linkedin_documents

`set1_understanding_hunger_numbers.pdf`, `set2_why_hunger_persists.pdf`, `set3_food_loss_and_waste.pdf`, `set4_first_1000_days.pdf`, `set5_solutions_that_work.pdf`, `set6_pakistan_food_security.pdf`

### output/campaign_assets

`README.md`

### output

`Global_Hunger_Research_Report_2026.pdf`

### output/social_media_posts

`all_captions.csv`, `post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### report/assets/photos

`CREDITS.md`, `drought.jpg`, `farmer.jpg`, `irrigation.jpg`, `maize.jpg`, `ricefield.jpg`, `terraces.jpg`

### report/source

`build_report.py`

### report/source/content

`00_front.md`, `01_intro.md`, `02_trends.md`, `03_regions.md`, `04_countries.md`, `05_causes.md`, `06_solutions_a.md`, `07_solutions_b.md`, `08_cases.md`, `09_pakistan.md`, `10_roadmap.md`, `11_appendix.md`

### research/case_studies

`case_studies.md`

### research/country_analysis

`country_profiles.md`, `pakistan.md`

### research/historical_analysis

`global_trends_2000_2026.md`, `introduction_and_measures.md`

### research/regional_analysis

`regional_comparisons.md`

### research/root_causes

`root_causes.md`

### research/solutions

`agriculture_technology_distribution_economy.md`, `climate_nutrition_policy_community.md`, `global_action_plan.md`

### research

`source_registry.csv`

### social_images/facebook

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_images/infographics/set1_understanding_hunger_numbers

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`, `slide_07.png`

### social_images/infographics/set2_why_hunger_persists

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`, `slide_07.png`

### social_images/infographics/set3_food_loss_and_waste

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`

### social_images/infographics/set4_first_1000_days

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`

### social_images/infographics/set5_solutions_that_work

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`, `slide_07.png`

### social_images/infographics/set6_pakistan_food_security

`slide_01.png`, `slide_02.png`, `slide_03.png`, `slide_04.png`, `slide_05.png`, `slide_06.png`

### social_images/infographics/single

`overview_global_hunger.png`, `region_1_ghi_scores_landscape.png`, `region_1_ghi_scores_portrait.png`, `region_2_undernourished_people_landscape.png`, `region_2_undernourished_people_portrait.png`, `region_3_long_run_change_landscape.png`, `region_3_long_run_change_portrait.png`, `roadmap_food_security_action.png`, `solution_1_tested_results_landscape.png`, `solution_1_tested_results_portrait.png`, `solution_2_cash_or_food_landscape.png`, `solution_2_cash_or_food_portrait.png`, `solution_3_early_action_landscape.png`, `solution_3_early_action_portrait.png`, `trend_1_world_ghi_landscape.png`, `trend_1_world_ghi_portrait.png`, `trend_2_undernourishment_landscape.png`, `trend_2_undernourishment_portrait.png`, `trend_3_africa_asia_landscape.png`, `trend_3_africa_asia_portrait.png`

### social_images/instagram/portrait

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_images/instagram/square

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_images/instagram/story

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_images/linkedin

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_images

`PHOTO_CREDITS.md`

### social_images/pinterest

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_images/source_files

`cards.py`, `carousels.py`, `make_images.py`, `posts.py`

### social_images/x_twitter

`post_01.png`, `post_02.png`, `post_03.png`, `post_04.png`, `post_05.png`, `post_06.png`, `post_07.png`, `post_08.png`, `post_09.png`, `post_10.png`, `post_11.png`, `post_12.png`, `post_13.png`, `post_14.png`, `post_15.png`, `post_16.png`, `post_17.png`, `post_18.png`, `post_19.png`, `post_20.png`, `post_21.png`, `post_22.png`, `post_23.png`, `post_24.png`, `post_25.png`, `post_26.png`, `post_27.png`, `post_28.png`, `post_29.png`, `post_30.png`, `post_31.png`, `post_32.png`, `post_33.png`, `post_34.png`

### social_media/carousels

`set1_understanding_hunger_numbers.md`, `set2_why_hunger_persists.md`, `set3_food_loss_and_waste.md`, `set4_first_1000_days.md`, `set5_solutions_that_work.md`, `set6_pakistan_food_security.md`

### social_media

`content_calendar.csv`

### social_media/facebook

`post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### social_media/instagram

`post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### social_media/linkedin

`post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### social_media/pinterest

`post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### social_media/stories

`story_01.md`, `story_02.md`, `story_03.md`, `story_04.md`, `story_05.md`, `story_06.md`, `story_07.md`, `story_08.md`, `story_09.md`, `story_10.md`, `story_11.md`, `story_12.md`, `story_13.md`, `story_14.md`, `story_15.md`, `story_16.md`, `story_17.md`, `story_18.md`, `story_19.md`, `story_20.md`, `story_21.md`, `story_22.md`, `story_23.md`, `story_24.md`, `story_25.md`, `story_26.md`, `story_27.md`, `story_28.md`, `story_29.md`, `story_30.md`, `story_31.md`, `story_32.md`, `story_33.md`, `story_34.md`

### social_media/threads

`post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### social_media/video_scripts

`video_01.md`, `video_02.md`, `video_03.md`, `video_04.md`, `video_05.md`, `video_06.md`, `video_07.md`, `video_08.md`, `video_09.md`, `video_10.md`

### social_media/x_twitter

`post_01.md`, `post_02.md`, `post_03.md`, `post_04.md`, `post_05.md`, `post_06.md`, `post_07.md`, `post_08.md`, `post_09.md`, `post_10.md`, `post_11.md`, `post_12.md`, `post_13.md`, `post_14.md`, `post_15.md`, `post_16.md`, `post_17.md`, `post_18.md`, `post_19.md`, `post_20.md`, `post_21.md`, `post_22.md`, `post_23.md`, `post_24.md`, `post_25.md`, `post_26.md`, `post_27.md`, `post_28.md`, `post_29.md`, `post_30.md`, `post_31.md`, `post_32.md`, `post_33.md`, `post_34.md`

### social_media/x_twitter/threads

`thread_1_state_of_hunger.md`, `thread_2_solutions.md`, `thread_3_ai_and_hunger.md`, `thread_4_climate.md`, `thread_5_pakistan.md`

### visualizations/charts

`01_world_ghi_trend.png`, `02_regional_ghi_trend.png`, `03_undernourishment_world.png`, `04_undernourishment_regions.png`, `05_highest_scores.png`, `06_largest_improvements.png`, `07_change_since_2018.png`, `08_severity_by_region.png`, `09_distribution.png`, `10_focus_countries.png`, `11_south_asia.png`, `12_pakistan_indicators.png`, `13_score_contributions.png`, `14_conflict.png`, `15_healthy_diet.png`, `16_measures_compared.png`, `17_drivers.png`, `18_funding_gap.png`, `19_food_waste.png`, `20_cost_scale.png`, `21_pace.png`, `22_calories_vs_stunting.png`

### visualizations/infographics

`overview_global_hunger.png`, `region_1_ghi_scores_landscape.png`, `region_1_ghi_scores_portrait.png`, `region_2_undernourished_people_landscape.png`, `region_2_undernourished_people_portrait.png`, `region_3_long_run_change_landscape.png`, `region_3_long_run_change_portrait.png`, `roadmap_food_security_action.png`, `solution_1_tested_results_landscape.png`, `solution_1_tested_results_portrait.png`, `solution_2_cash_or_food_landscape.png`, `solution_2_cash_or_food_portrait.png`, `solution_3_early_action_landscape.png`, `solution_3_early_action_portrait.png`, `trend_1_world_ghi_landscape.png`, `trend_1_world_ghi_portrait.png`, `trend_2_undernourishment_landscape.png`, `trend_2_undernourishment_portrait.png`, `trend_3_africa_asia_landscape.png`, `trend_3_africa_asia_portrait.png`

### visualizations/maps

`map_1_severity_2026.png`, `map_2_change_2018_2026.png`

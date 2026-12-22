# Data dictionary

All CSV files use UTF-8. **In repo** shows whether the file is published here or must be rebuilt (see [LICENSING.md](LICENSING.md)).

## Research and campaign

### `research/source_registry.csv` (in repo)

| Column | Meaning |
|---|---|
| `id` | Statistic number, S001 to S066 |
| `statistic` | The exact figure |
| `type` | `fact`, `estimate` or `projection` |
| `data_reference_year` | Year or period the figure describes |
| `geographic_coverage` | World, region or country |
| `source_organisation`, `source_title`, `publication_date`, `url` | Where it comes from |
| `verification` | Read in the source text, or seen in a search extract only |
| `methodology_limitations` | What to be careful about |

### `social_media/content_calendar.csv` (in repo)

`date`, `local_time`, `platform`, `format`, `post`, `topic`, `text_file`, `image_file`, `status`. All rows are drafts.

### `output/social_media_posts/all_captions.csv` (in repo)

`post`, `category`, `topic`, `platform`, `caption`, `hashtags`, `image`, `source_urls`. One row per post and platform.

## Figure data: `data/datasets/` (in repo)

These small files hold the values shown in the charts. The number matches the chart file name.

| File | Contents | Unit | Source |
|---|---|---|---|
| `01_world_ghi_trend.csv` | World score, five years | GHI score | GHI 2026 |
| `02_regional_ghi_trend.csv` | Regional scores, five years | GHI score | GHI 2026 |
| `03_undernourishment_world.csv` | Undernourishment, 2010 to 2025. `World millions` is people, other columns are shares | %, millions | SOFI 2026 |
| `05_highest_scores.csv` | 15 highest published scores | GHI score | GHI 2026 |
| `06_largest_improvements.csv` | Largest falls since 2000. `ch` is the change | Points | GHI 2026, our calculation |
| `07_change_since_2018.csv` | Ten largest rises and falls | Points | GHI 2026, our calculation |
| `08_severity_by_region.csv` | Countries by severity level | Count | GHI 2026, our count |
| `10_focus_countries.csv` | Eight focus countries, five years | GHI score | GHI 2026 |
| `12_pakistan_indicators.csv` | Four indicators for Pakistan | % | GHI 2026 |
| `13_score_contributions.csv` | Points from each indicator. `t` is the total | Points | Our calculation |
| `15_healthy_diet.csv` | People who cannot afford a healthy diet, by income group | Millions | SOFI 2026 |
| `21_pace.csv` | Average yearly change | Points per year | Our calculation |
| `ghi_2026_with_iso.csv` | All countries with ISO code | GHI score | **Rebuild** with `02_charts.py` |

## Full tables: `data/processed/` (rebuild with `01_extract_ghi.py`)

### `ghi_scores_2026_edition.csv`

| Column | Meaning |
|---|---|
| `country`, `region` | Names as published. Region groups follow the GHI |
| `rank_2026` | Rank among 122 countries. Empty if not ranked |
| `ghi_YYYY` | Score as printed. It can be `<5`, a range such as `35–49.9*`, or `—` |
| `ghi_YYYY_num` | Number only. Empty if no exact score was published |
| `severity_2026` | Low, Moderate, Serious or Alarming |
| `provisional` | `True` if the level is provisional |
| `change_2018_2026`, `change_2000_2026` | Difference in points, our calculation |

### `ghi_indicators_long.csv`

`country`, `region`, `indicator` (undernourishment, stunting, wasting or mortality), `reference_year`, `value` (%), `flag` (notes such as `GHI estimate`).

### `ghi_regional_scores.csv`

`region` and one column for each year.

## Statistical results: `analysis/statistical_analysis/`

| File | Contents | In repo |
|---|---|---|
| `summary_statistics.csv` | Count, mean, median, spread and highest score by year | Yes |
| `indicator_correlations_2026.csv` | Spearman correlations | Yes |
| `regional_median_indicators_2026.csv` | Regional medians | Yes |
| `results.json` | All test results | Yes |
| `ghi_recomputed_scores.csv` | Scores recalculated as a check | Rebuild |

**Note:** undernourishment printed as "<2.5" is stored as 2.5.

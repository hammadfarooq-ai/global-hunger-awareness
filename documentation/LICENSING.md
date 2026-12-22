# Licensing

*This page is a summary, not legal advice.*

## Our original work

| Part | Licence | Covers |
|---|---|---|
| Code | [MIT](../LICENSE) | Python files in `analysis/scripts` and `report/source`, and the code in `analysis/notebooks` |
| Content | [CC BY-NC 4.0](../LICENSE-CONTENT) | Our report, research pages, documentation, captions, scripts for videos, charts, maps, infographics and social images |

**Code:** you may use, change and share it, including commercially. Keep the licence notice.

**Content:** you may share and adapt it for non-commercial use. Give credit, link to the licence and say what you changed. For commercial use, please open an issue and ask.

Suggested credit:

> *Global Hunger: From Crisis to Solutions* (2026), Global Hunger Research, Solutions & Awareness Initiative. CC BY-NC 4.0. https://github.com/hammadfarooq-ai/global-hunger-awareness

These licences cover only what we made. They give no rights to the third-party material below, even where it appears inside our work. For example, a social image that contains a CC BY photo must keep the photo credit.

## Third-party material keeps its own licence

| Material | Licence | What it means |
|---|---|---|
| `data/raw/ghi_2026/2026.pdf` | CC BY-NC-ND 4.0 | Share it unmodified, with credit, for non-commercial use |
| Figures from SOFI 2026 and the Global Report on Food Crises 2026 | CC BY 4.0 | Reuse with credit |
| Map boundaries (Natural Earth) | Public domain | Free to use |
| Photos: maize | CC BY 4.0 | Credit needed |
| Photos: irrigation, rice field, terraces | CC BY 2.0 | Credit needed |
| Photos: cracked ground, farmer | CC0 1.0 | No condition. We still give credit |

Photo details are in [CREDITS.md](../report/assets/photos/CREDITS.md). The banner uses the terraces photo.

## Not in the repository

| Left out | Reason | How to get it |
|---|---|---|
| Full tables extracted from the GHI | The licence does not allow adapted versions to be shared | Run `01_extract_ghi.py` |
| `ghi_2026_with_iso.csv`, `ghi_recomputed_scores.csv` | Contain or closely follow the same tables | Run `01_extract_ghi.py`, then `02_charts.py` |
| Saved web pages and PDFs in `data/raw/sources` | Copyright of their publishers | Run `00_fetch_sources.py`, or open the links |
| `report/generated`, `report/assets/charts_pdf` | Copies made by the build | Run `build_report.py` |

The small files in `data/datasets` hold only the values shown in our charts, with the source named. Our charts and maps are original drawings of published facts. No figure or photo was copied from the GHI report.

If you own material used here and see a problem, please open an issue.

# Methodology

*This is a desk study. It has not been peer reviewed.*

## Summary

| Topic | Our approach |
|---|---|
| Main dataset | 2026 Global Hunger Index (GHI), one edition only |
| Comparison years | 2000, 2006, 2012, 2018 and 2026, as published |
| Data behind the 2026 score | 2021 to 2025, so most events of 2026 are not included |
| Missing values | Left empty. South Sudan, Sudan and Yemen have no exact 2026 score |
| Annual trend | Undernourishment, 2010 to 2025, from SOFI 2026 |
| Verification | 61 of 78 sources read directly. 17 seen only in search extracts, marked † |

## Indicators that are easy to confuse

| Indicator | What it measures | Unit |
|---|---|---|
| Global Hunger Index | Undernourishment, child stunting, child wasting and child mortality combined | Score, 0 to 100 |
| Undernourishment | Long-term lack of calories in a population | % of people |
| Food insecurity | People's own experience of poor access to food | % of people |
| Acute food insecurity | A current crisis that threatens lives or livelihoods | Phase 1 to 5 |
| Stunting | Too short for age | % of children under 5 |
| Wasting | Too thin for height | % of children under 5 |

These groups overlap. Never add them.

GHI score = 100 × (⅓ × undernourishment ÷ 80 + ⅙ × stunting ÷ 70 + ⅙ × wasting ÷ 30 + ⅓ × child mortality ÷ 35)

---

# Data sources and methodology
*How this report was made, what we assumed, and where the evidence is weak.*

## Main datasets
| Dataset | Used for | Reference years | Notes |
|---|---|---|---|
| 2026 Global Hunger Index | Scores, indicators, ranks | 2000, 2006, 2012, 2018, 2026 | Extracted from the PDF; one edition only |
| SOFI 2026 (FAO and others) | Undernourishment, diet cost, nutrition | 2010 to 2025 | 2025 values are nowcasts |
| Global Report on Food Crises 2026 | Acute food insecurity | 2025 | 47 countries and territories |
| Hunger Hotspots and IPC releases | Current crises | 2026 to 2027 | Partial coverage |
| Natural Earth | Map boundaries | n.a. | Public domain |

## How the GHI data were extracted and checked
1. Text was read from the original PDF by script. The PDF was not changed.
2. The score of each country was calculated again from its four indicators.
3. All recalculated scores were within 0.5 points of the published ones, and most within 0.2. The remaining gaps mostly involve undernourishment values reported only as "below 2.5 percent".
4. The number of serious, alarming and ranked countries matched the report text, as did the 32 countries with higher scores than in 2018 and the five with higher scores than in 2000.

## Calculations by the authors
- Average yearly change in the world score between published years.
- Medians, spread and paired comparisons for countries with numeric scores.
- Spearman correlations between indicators. Values "below 2.5 percent" were set to 2.5 percent.
- Points contributed by each indicator, using the published GHI formula.
- Assignment of countries to six regions, following the groups in the report. One country may be placed differently from the GHI text, which counts 26 countries in Europe and Central Asia, while we count 25.

## Known conflicts between sources
| Topic | Figures | How we handled it |
|---|---|---|
| Cost of a healthy diet | GHI text and SOFI give slightly different world averages | We do not quote a world average |
| Stunting in Pakistan | 33.6% (GHI, modelled) and about 40% (older survey) | Both shown and explained |
| Poverty in Pakistan | 22.2% (projection) and 29% (survey for 2024-25) | Latest survey estimate used |
| Acute hunger in Chad | About 3.0 and 3.5 million | Range shown |
| Wasted children | 42.8 million (at one time, world) and 35.5 million (over a year, 23 countries) | Never compared directly |
| Share of food from small farms | About one third (FAO 2021), lower in later work | Limits stated |

## Limits of this report
- Some websites blocked automated access. Sources marked † were seen only in search extracts.
- Several results come from the organisations that ran the programmes. We say so in the text.
- Costs come from different years and price levels, and should not be added together.
- Country data for South Sudan, Sudan, Yemen and other crisis areas are incomplete, so hunger there may be worse than shown.
- Recommendations, priority rankings and proposed targets are the authors' judgement.
- Hunger data change quickly. Check the latest IPC and UN releases before using figures for operations.

## Licences
Our original text, charts and graphics are licensed under CC BY-NC 4.0, and our code under the MIT License. These licences do not cover third-party material.

The 2026 GHI report is published under CC BY-NC-ND 4.0. We did not copy its figures, map or photographs. All charts here are original and were drawn from cited numbers. Anyone planning commercial use, or wishing to publish the full extracted dataset, should first contact the GHI publishers. SOFI 2026 and the Global Report on Food Crises 2026 are published under CC BY 4.0.

## Photo credits

## Glossary
| Term | Meaning |
|---|---|
| Acute food insecurity | Lack of food so severe that it threatens lives or livelihoods now |
| Anticipatory action | Help given after a forecast and before the shock |
| Conditional cash transfer | Money paid when a family meets agreed conditions, such as clinic visits |
| Famine | IPC Phase 5 area classification with strict thresholds for hunger, malnutrition and deaths |
| FIES | Food Insecurity Experience Scale, a survey of people's own experience |
| IPC / CH | Integrated Food Security Phase Classification / Cadre Harmonisé |
| Lean season | The months before harvest, when stores are low |
| Nowcast | An estimate of the present, made before full data arrive |
| PPP dollar | A currency unit adjusted for price differences between countries |
| Risk ratio | Risk in one group divided by risk in another; 1.0 means no difference |
| Stunting | Low height for age |
| Undernourishment | Regular intake of too few calories for a normal, active life |
| Wasting | Low weight for height |


## Photo credits

See `report/assets/photos/CREDITS.md`.

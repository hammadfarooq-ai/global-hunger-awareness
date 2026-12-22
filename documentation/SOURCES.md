# Sources

The report uses **78 sources** and documents **66 key statistics**.

- [source_log.md](source_log.md): every source, with link and verification status
- [source_registry.csv](../research/source_registry.csv): every key statistic, with year, area, source, link and limits
- The bibliography is chapter 28 of the [report](../output/Global_Hunger_Research_Report_2026.pdf)

## Order of preference

1. UN agencies and official data: FAO, WFP, UNICEF, WHO, World Bank, IFAD, ILO, UNHCR
2. The Global Hunger Index and its publishers
3. Peer-reviewed studies and systematic reviews
4. Research institutes, such as IFPRI and WRI
5. News reports, only when they quote an official source we could not open

## Verification levels

| Level | Meaning | Number |
|---|---|---|
| Read | We opened the page, document or abstract and looked for the figure | 61 |
| † Search extract only | The site blocked automated access, so the figure was seen only in search results | 17 |

**Please check † sources by hand before quoting them.** They are listed in [research_notes.md](research_notes.md).

## Core sources

| Source | Used for | Licence stated by the publisher |
|---|---|---|
| [2026 Global Hunger Index](https://www.globalhungerindex.org) | Scores, ranks, indicators | CC BY-NC-ND 4.0 |
| [SOFI 2026](https://doi.org/10.4060/cd8306en) (FAO, IFAD, UNICEF, WFP, WHO) | Undernourishment, diet cost, child nutrition | CC BY 4.0 |
| [Global Report on Food Crises 2026](https://doi.org/10.4060/cd9424en) | Acute food insecurity | CC BY 4.0 |
| [Natural Earth](https://www.naturalearthdata.com) | Map boundaries | Public domain |

## Check the links

```bash
cd analysis/scripts
python -X utf8 check_links.py
```

A 403 result usually means that the site blocks scripts, not that the link is dead.

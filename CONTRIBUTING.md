# Contributing

Thank you for helping. Researchers, developers, NGOs, students and volunteers are all welcome.

## Ways to help

| You want to | Do this |
|---|---|
| Report a wrong number | Open an issue. Give the file or page, the figure, and a link to the correct source |
| Check a † source | Open the link, compare the figure, and tell us what you found |
| Suggest an improvement | Open an issue and explain who would benefit |
| Add a dataset | Give the source, year, coverage, licence and a description of each column |
| Propose a solution | Include evidence, cost, limits and where it has worked |
| Translate | Start with one post or one page. Keep numbers and sources the same |
| Review as an expert | Tell us your field. This is the help we need most |

## Evidence rules

- Use the original source where you can.
- Give the year of the data, not only the year of publication.
- Never estimate a missing value without saying so.
- Do not combine GHI scores from different editions.
- Say whether a study shows a cause or only a link.
- Do not upload material you have no right to share.

## Send a pull request

1. Fork the repository and create a branch.
2. Set up Python (see the [README](README.md#installation)).
3. Edit the source file, not the generated file:

| To change | Edit | Then run |
|---|---|---|
| Report text | `report/source/content/*.md` | `make_docs.py`, `build_report.py` |
| A source or statistic | `analysis/scripts/registry.py` | `registry.py`, `make_docs.py` |
| A post | `analysis/scripts/posts.py` | `make_images.py`, `make_social.py` |
| A chart | `analysis/scripts/02_charts.py` | `02_charts.py` |

4. Run `python -X utf8 audit.py` in `analysis/scripts`. All checks should pass.
5. Open the pull request. Explain what changed and give your sources.

By contributing, you confirm that you have the right to share the material. You also agree that your code is released under the [MIT License](LICENSE), and your text and graphics under [CC BY-NC 4.0](LICENSE-CONTENT). See [LICENSING.md](documentation/LICENSING.md).

## Conduct

Be respectful. Discuss evidence, not people. Write about people who face hunger with dignity.

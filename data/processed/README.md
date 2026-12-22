# Processed data

This folder is empty on purpose. The full country tables come from the 2026 Global Hunger Index, which is licensed [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). That licence does not allow adapted versions to be shared.

Create the files on your own computer:

```bash
cd analysis/scripts
python -X utf8 01_extract_ghi.py
```

This makes `ghi_scores_2026_edition.csv`, `ghi_indicators_long.csv` and `ghi_regional_scores.csv`. Columns are described in the [data dictionary](../../documentation/DATA_DICTIONARY.md).

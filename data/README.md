# Data dictionary

Japan-only CSV extracts for **Why Lung Cancer Hits Older Japanese Women Who Never Smoked**. Files are UTF-8, comma-separated, and have no byte-order mark. Percentages are the published values used on the article page unless a column is a calculated share.

The women’s 2024 age bands and the 2018–2024 annual series were read from the National Cancer Center Japan workbook *Cancer mortality from Vital Statistics in Japan, 1958–2024* (sheet `number`, site `Lung, trachea`, sex `Female`). Age-adjusted rates used in the article text (women 8.4 to 6.6 per 100,000 from 2000 to 2024, down 21.4%; men down 31.9%) are the rounded world-standard rates from the same workbook’s `asr` sheet.

No comparison group outside Japan is included.

## Files

### `women_lung_age_2024.csv`

Female lung cancer deaths in Japan, 2024 final, by age band.

| Column | Meaning |
| --- | --- |
| `age_band` | Age band. `<40` sums ages 0–39. `40–49` sums 40–44 and 45–49. `85+` is the registry’s single oldest band. |
| `deaths` | Number of deaths |
| `share_of_women_lung_deaths_pct` | Share of the 23,236 all-ages female lung cancer deaths, two decimals |
| `age_group_note` | Grouping note, blank when the band is a single registry band |

The ten age bands plus 0 unknown-age deaths sum to 23,236. Under 50 is 29 + 167 = 196. Age 75+ is 4,111 + 4,684 + 8,918 = 17,713 (76.2%). Age 85+ is 8,918 (38.4%).

The age chart `charts/women_lung_age_2024.svg` plots the bands from 50–54 through 85+, matching the editorial chart. The younger bands stay in this file.

### `women_lung_7yr_2018_2024.csv`

Annual female lung cancer deaths, 2018–2024.

| Column | Meaning |
| --- | --- |
| `year` | Year at death |
| `annual_total` | All-ages deaths, including unknown age |
| `under_50` | Deaths under age 50 |
| `age_50_plus` | Deaths at age 50 and older |
| `age_75_plus` | Deaths at age 75 and older |
| `age_85_plus` | Deaths at age 85 and older |
| `unknown_age` | Deaths with unknown age. 2019, 2021, 2022, and 2023 include 1, 3, 1, and 1 |
| `pct_under_50` | `under_50` divided by `annual_total`, two decimals |
| `pct_75_plus` | `age_75_plus` divided by `annual_total`, two decimals |
| `pct_change_since_2018_under_50` | Percent change in `under_50` versus 2018, one decimal |
| `pct_change_since_2018_75_plus` | Percent change in `age_75_plus` versus 2018, one decimal |

From 2018 to 2024, under-50 deaths fell from 285 to 196 (−31.2%), and deaths at 75+ rose from 15,329 to 17,713 (+15.6%). `under_50` + `age_50_plus` + `unknown_age` equals `annual_total` in every year.

### `women_vs_men_pct_comparison.csv`

Japanese women compared with men, percentages only. This is the comparison table in section 2.

| Column | Meaning |
| --- | --- |
| `measure` | Measure label, including the source tag used in the article |
| `japanese_women_pct` | Women’s percentage |
| `men_pct_comparison` | Men’s percentage, shown only as a comparison |

The asterisk on 5-year relative survival marks 2018 National Cancer Registry diagnoses.

### `lung_cancer_never_smokers_japan.csv`

Never-smokers among lung cancer patients in BioBank Japan (PMC5350589).

| Column | Meaning |
| --- | --- |
| `group` | Japanese women or Japanese men |
| `never_smoker_pct` | Share who never smoked: 74.1% of women, 11.7% of men |
| `notes` | Short note |
| `source` | BioBank Japan (PMC5350589) |

Only these two Japanese rows are kept.

### `lung_cancer_non_smoking_estimates_japan.csv`

Separate published estimates for Japan. **Do not sum these rows.** Reference years differ (2012–2015) and the exposures overlap. PM2.5 and radon are overall Japan estimates.

| Column | Meaning |
| --- | --- |
| `factor` | Exposure |
| `scope` | Japan overall, Japanese women, or Japanese men |
| `pct_estimate` | Published percentage |
| `detail` | Model or comparison note |
| `reference_year` | Year of the estimate |
| `source` | Citation |

Values: ambient PM2.5 9.8% (Japan overall), secondhand smoke 9.1% (Japanese women) and 1.4% (Japanese men), residential radon 4.2% (Japan overall; 95% CI 0.9–11.7%).

### `egfr_never_smoking_women_japan_hmg2017.csv`

EGFR status among never-smoking women with lung adenocarcinoma in five Japanese hospitals (Human Molecular Genetics, January 2017).

| Column | Meaning |
| --- | --- |
| `hospital` | Hospital, plus the five-hospital total |
| `egfr_pos` | EGFR-positive |
| `egfr_wt` | Wild-type |
| `known_tested` | Cases with known EGFR status |
| `egfr_pct` | `egfr_pos` / `known_tested`, one decimal |
| `not_examined` | Cases not examined |

Total: 1,489 / 2,379 = 62.6%. Another 406 cases were not examined. 298 unexamined BioBank Japan cases are excluded. The article also reports 637 exon 19 deletions, 743 exon 21 L858R, and 109 with an unknown exon subtype among the 1,489 EGFR-positive cases.

### `lung_cancer_survival_japan.csv`

Survival figures in section 4.

| Column | Meaning |
| --- | --- |
| `group` | Group label |
| `measure` | Survival measure |
| `result` | Published result |
| `scope` | Japan, women; Japan, both sexes; Japan trial; or Japan, selected |

Stage-specific 5-year relative survival is both sexes combined, because the national registry file does not split stage by sex. Women’s all-stages 5-year relative survival for 2018 diagnoses is 48.8%. NEJ009 median overall survival is 38.5 months with gefitinib and 49.0 months with gefitinib plus chemotherapy. Best supportive care median overall survival is 88 days in a selected group of 75 patients.

### `early_onset_factors_japan.csv`

The eight-row table in “Factors linked to earlier development”.

| Column | Meaning |
| --- | --- |
| `factor` | Factor |
| `what_research_shows` | Finding, copied from the article |
| `population_strength` | Population and how strongly the finding speaks to earlier onset |

One row, “PM2.5 over 3 years”, is an international biological finding from Hill et al. (Nature 2023), and the table says so. It is not a Japan-only estimate.

### `sources.csv`

The 30 sources cited in the article, in the same order.

| Column | Meaning |
| --- | --- |
| `id` | Source number, 1–30 |
| `title` | Source title |
| `site` | Publisher or site label |
| `year` | Date label from the article source list; blank when the article list has no date |
| `url` | Source URL |

Mortality, cohort, doubling-time, and survival figures are Japan-only unless the article marks them international. Evolutionary timing from Gerstung et al. and healthy-lung EGFR clones from Hill et al. are international biological findings.

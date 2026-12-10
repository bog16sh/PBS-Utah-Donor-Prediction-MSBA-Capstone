# Reproducibility and data provenance

The selected presentation is [pres_pbs_utah.pdf](../Presentation/visuals/pres_pbs_utah.pdf). The primary analysis is [group_modeling.qmd](../group_modeling.qmd), which executes [donation_value_modeling.py](../donation_value_modeling.py) through a shared report body. Original individual notebooks are retained in [Individual modeling](../Individual%20modeling/).

## Data included in Git

- Saved synthetic household review/ranking/history snapshots in `outputs/donation_value/`, used by the dashboard and presentation.
- Aggregate model comparisons, per-fold results, conditional bootstrap intervals and forecast-error summaries.
- Input identifiers and hashes in the analysis manifests; small preparation/audit summaries in `outputs/modeling_v1/`.
- A portable synthetic demo ZIP with a freshly initialized seed database and no local staff notes, imported gifts or experiment assignments.

## Data that stays local

`Data/` contains the original supplied exports. The audited pipeline uses nine synthetic tables in `donor_prediction_capstone_project/tables/`. Both locations are ignored by Git. Prepared person-level ledgers, feature panels, detailed exclusion rows and large forecast-row exports are also ignored, as are local workspaces, backups and cache files.

The large sponsor source PowerPoint is kept locally in `docs/reference/` and ignored. Smaller business-brief/reference documents and the data dictionaries remain in the project.

## Obtain matching source tables

The EDA identifies `jefftwebb/donor_prediction_capstone_project` as the synthetic source. [data_sources.json](data_sources.json) records the nine filenames, source URLs and SHA-256 hashes of the analyzed local version. No dataset was downloaded or changed during repository cleanup.

```sh
python scripts/fetch_synthetic_data.py --check
python scripts/fetch_synthetic_data.py --download
```

The download command requests approximately 1 GB only when tables are missing, uses GitHub's LFS media endpoint for the large tables, and verifies every hash. It preserves any existing mismatched local file. If upstream contents no longer match, supply the original analyzed tables; do not silently replace the frozen source version or interpret changed results as a reproduction.

## Prepare, fit and evaluate

Install [requirements.txt](../requirements.txt) in a Python 3.13 virtual environment. The recorded core package versions are NumPy 2.3.5, pandas 2.3.3 and scikit-learn 1.7.2.

```sh
python modeling_pipeline.py --tables-dir donor_prediction_capstone_project/tables --output-dir outputs/modeling_v1
python donation_value_modeling.py
python prediction_accuracy.py
```

Training examples use score-year information and completed next-year outcomes. Expanding validation scores FY2022, FY2023 and FY2024; the final historical preview scores FY2025. No future outcome or household ID is a predictor. Older legacy records contribute history/tenure rather than person-level dollar totals.

The selected model targets signed next-year direct-giving change, including decreases and lapses. Model choice is exploratory on previously examined years, not independently confirmed on a new untouched test set. Conditional household bootstrap intervals hold models fixed and exclude training/selection uncertainty.

## Render reports and slides

Install Quarto separately, then use the analysis environment's Python kernel:

```sh
QUARTO_PYTHON=.venv/bin/python quarto render group_modeling.qmd
QUARTO_PYTHON=.venv/bin/python quarto render eda_group.qmd
python Presentation/build_pbs_pdf.py
```

The presentation builder reads saved analysis outputs; it does not refit models. The chosen final PDF is protected by [its manifest](../Presentation/final_presentation.json). A deliberate default rebuild updates that manifest and can change PDF metadata/hashes even when slide content is equivalent. Review the output before committing it; use `--output` for a separate preview. Repository cleanup preserved the team's chosen PDF byte for byte.

The EDA and original individual analyses document earlier targets and source-specific observations. They are preserved for research provenance and do not override the current household dollar-growth policy.

## Dashboard state and sharing

The root launcher uses the reviewed demo ZIP and saves its own state in ignored `.demo/`. The full-source app's `donor_ops_hub/local/` remains separate and ignored. Existing assignments, consent settings, passwords and activity records are never copied into Git.

The demo is local, synthetic and independent per extraction. It has no shared hosting, live PBS CRM connection, unattended update scheduler or outreach sender. A future experiment would need frozen household assignment, verified eligibility and a common outcome window, analyzed by original assigned group.

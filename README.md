# PBS Utah Donor Prediction, MSBA Capstone

MSBA Capstone by **Bogdan Shalimov, Chance Hansen, Anna Reimers and Matthew Lebrecht**.

A reproducible household donor-ranking analysis and a local fundraising workspace. The current review list contains **1,000 unique households**, ranked by estimated next-year change in direct giving. All donor records, cultivation fields and analytical outcomes are **synthetic**. Historical growth is not revenue caused by outreach.

## Open the final work

- **[Final presentation](Presentation/visuals/pres_pbs_utah.pdf)** - the presentation used by the team; 15 slides in PBS Utah colors.
- **[Group modeling report](group_modeling.html)** and [executable source](group_modeling.qmd).
- **[EDA report](eda_group.html)** and [source](eda_group.qmd).
- **[Current findings](outputs/donation_value/FINDINGS.md)** and [prediction-error diagnostic](outputs/prediction_accuracy/FINDINGS.md).
- **[Dashboard documentation](donor_ops_hub/README.md)**, [presentation notes](Presentation/PRESENTATION_GUIDE.md) and [three-minute demo route](Presentation/DASHBOARD_DEMO_PLAN.md).

## Run the dashboard

Python 3.10+ is sufficient; no data download, API key, Node build or pip installation is needed.

```sh
python3 start_dashboard.py
```

Open the local address printed in the terminal. Sign in as `bogdan` with the public synthetic-demo password `Demo-Only-2026!`. Other demonstration roles are described in the app documentation. These credentials are for the bundled synthetic demo only.

The launcher extracts the reviewed [team package](deliverables/PBS_Giving_360_Team.zip) into ignored `.demo/`. Each clone has its own local notes and assignments; copies do not synchronize. Restarting preserves that workspace. Your existing full-project database in `donor_ops_hub/local/` is separate and is not published.

```sh
python3 start_dashboard.py --check
python3 start_dashboard.py --port 8522 --no-browser
```

Optional local AI uses an installed Ollama model, default `llama3.2:latest`. Without it, the app provides a labeled rules-based brief. No donor facts are sent to an external AI provider. The assistant drafts internal preparation; no outreach-sending service is connected.

## Reproduce the analysis

Use Python 3.13 to match the saved analysis. Quarto is needed to render the notebooks; the dashboard does not require it.

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Check locally available synthetic source tables; downloading is optional.
python scripts/fetch_synthetic_data.py --check
# If the tables are missing:
python scripts/fetch_synthetic_data.py --download

python modeling_pipeline.py --tables-dir donor_prediction_capstone_project/tables --output-dir outputs/modeling_v1
python donation_value_modeling.py
python prediction_accuracy.py
QUARTO_PYTHON=.venv/bin/python quarto render group_modeling.qmd
```

See [reproducibility and data provenance](docs/REPRODUCIBILITY.md). Large source datasets and intermediate person-level tables stay local; the repository includes the selected synthetic review snapshot and aggregate results. Rebuilding the report executes the analysis again. Rebuilding figures alone uses saved outputs:

```sh
python Presentation/build_pbs_pdf.py
```

## Project layout

| Location | Purpose |
|---|---|
| `modeling_pipeline.py` | Payment validation, deduplication and historical feature preparation |
| `donation_value_modeling.py`, `giving_growth_modeling.py`, `review_policy.py` | Current household ranking and shared policy |
| `prediction_accuracy.py` | Dollar-error comparisons with simple forecast benchmarks |
| `group_modeling.qmd`, `_donation_value_body.qmd` | Executable group report with visible code |
| `Individual modeling/` | Original individual analyses; their historical targets can differ from the final group target |
| `donor_ops_hub/` | Giving 360 server, domain logic, local AI, frontend and tests |
| `Presentation/` | Final PDF, its visual assets and speaking notes |
| `outputs/` | Saved synthetic results, provenance and audit summaries |
| `deliverables/` | Reviewed portable synthetic dashboard release |
| `docs/`, `Metadata/` | Reproduction notes, project references and data dictionaries |
| `scripts/` | Source-data checks and repository checks |

## Verify

```sh
python -m unittest test_giving_growth test_donation_value test_prediction_accuracy
python -m unittest discover -s donor_ops_hub -p 'test_*.py'
node donor_ops_hub/verify_workspace_js.cjs
node donor_ops_hub/verify_analytics_js.cjs
python scripts/check_repository.py
```

## Interpretation and deployment

The selected regression ranks signed next-year **hard-credit dollar change**, using three expanding historical validation folds. The observed mean selected-list change is about **+$34.3k**; recognized giving on that list falls about **$14.0k**. Direct giving is a positive-payment proxy, and changes can reflect credit attribution. It is not audited net receipts, a minimum expected return or a causal outreach estimate. Forecast accuracy is mixed against no change; use scores to guide review.

Consent, preferred channel, opt-outs, household cooldowns and holdouts are checked independently of rank. A real rollout requires approved data mappings, shared hosting/storage, verified preferences, scheduled live-year scoring and a valid prospective experiment. A 1,000-household review capacity is a planning choice, not a proven optimum.

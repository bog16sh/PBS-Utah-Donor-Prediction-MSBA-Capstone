# Reproducing individual work within our team project

This is a team project by Bogdan Shalimov, Chance Hansen, Anna Reimers and Matthew Lebrecht. The repository retains our team version and Bogdan’s individual modeling version. The project owner confirmed that the instructor allows synthetic case data, so selected synthetic team results and the clean demo ZIP remain included. This curated individual notebook displays only aggregate results; its larger historical input files remain local. See DATA_POLICY.md.

## Read without project data

Open [the executed individual notebook](../notebooks/bogdan_individual_modeling.ipynb). GitHub displays its saved aggregate tables and charts. The [extended QMD](../Individual%20modeling/modeling_report_bogdan_shalimov.qmd) contains the longer analytical record. The [group report](../group_modeling.html), [group source](../group_modeling.qmd) and [final presentation](../Presentation/visuals/pres_pbs_utah.pdf) retain their team attribution.

## Execute with approved local inputs

Use Python 3.13 and the pinned analysis dependencies:

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The individual analysis predates the final group objective. It uses historical individual-analysis inputs listed in [input_manifest.json](../Individual%20modeling/input_manifest.json), not the later group review list. Obtain the matching, authorized course/project inputs from the project owner or the course-provided source. They are not bundled in this repository.

The curated inputs can be rebuilt from the matching prepared panel and historical individual-model outputs:

```sh
python scripts/prepare_individual_inputs.py
```

This reproduces the 32-column feature input and three aggregate tables and verifies their historical hashes. The group-context cell requires the locally computed `outputs/donation_value/cv_average.csv` from `donation_value_modeling.py`.

Place those local analytical inputs in `Individual modeling/local_inputs/` with the relative filenames recorded in the manifest, or set `PBS_INDIVIDUAL_INPUTS` to another local folder. The curated notebook needs `growth_cv_features.csv`, `modeling_cohort_summary.csv`, and the two `model_comparison/` aggregate result tables it reads; it also checks the locally reproduced group summary when showing the team handoff. Each individual input is checked against its recorded SHA-256 before use. No record preview is published.

The original audited preparation and individual model scripts remain available for rebuilding inputs from approved source tables: `modeling_pipeline.py`, `model_comparison.py`, `small_donor_growth_model.py`, and `donor_tier_growth_models.py`. The later experiments and their exact feature transformations are visible in the extended QMD. A few historical derived inputs were saved during individual experimentation; a raw-data rerun must rebuild or obtain those matching derived files rather than silently substitute the final group's feature set.

Run the curated notebook from a Jupyter kernel using the analysis environment, or use nbconvert:

```sh
python -m ipykernel install --user --name pbs-portfolio --display-name "PBS Portfolio"
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=pbs-portfolio notebooks/bogdan_individual_modeling.ipynb
QUARTO_PYTHON=.venv/bin/python quarto render 'Individual modeling/modeling_report_bogdan_shalimov.qmd'
```

The extended render may show record-level tables and must stay local. Publish only the curated notebook's aggregate outputs after checking them. Missing inputs should produce a clear access/setup error; they should not trigger fabricated data or display canned metrics as a fresh model fit.

## Reproduce the group context

The group workflow is documented separately in [REPRODUCIBILITY.md](REPRODUCIBILITY.md). Selected synthetic rankings, reports and the demo are retained; large raw inputs and private operational state remain local. The final PDF was preserved unchanged.

## Check publication boundaries

`python scripts/check_repository.py` checks the explicit synthetic-artifact allowlist, local/private-state exclusions, the clean demo seed, individual notebook outputs, credential patterns, links and final-PDF integrity. Unit tests use small fixtures defined in code.

The owner approved retaining the synthetic data and existing team version. The portfolio is added through a normal commit; no published-history rewrite is needed.

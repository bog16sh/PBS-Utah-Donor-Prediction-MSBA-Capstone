# PBS Utah Donor Prediction, MSBA Capstone

**A team project by Bogdan Shalimov, Chance Hansen, Anna Reimers and Matthew Lebrecht.**

This repository contains **our team's analysis and approved final deliverables**, alongside **Bogdan Shalimov's individual modeling work**. Bogdan proposed the prioritized donor-outreach-list approach, built the Giving 360 dashboard and created the final presentation; the team reviewed and approved those deliverables. Individual experiments are labeled separately from the group's final solution. All donor records and outcomes are synthetic; the project owner confirmed that the instructor permits sharing the synthetic case data.

## The business problem

PBS Utah needed a repeatable way to identify promising donor relationships while fundraisers had limited review time. The project brief describes an approximately **$2 million annual funding gap**. We investigated how historical giving could support a prioritized household review process.

| Team deliverables | Bogdan's individual work |
|---|---|
| [Group modeling report](group_modeling.html) / [source](group_modeling.qmd) | [Executed individual notebook](notebooks/bogdan_individual_modeling.ipynb) |
| [Final presentation: created by Bogdan, team-approved](Presentation/visuals/pres_pbs_utah.pdf) | [Extended individual source](Individual%20modeling/modeling_report_bogdan_shalimov.qmd) |
| [Giving 360: built by Bogdan, team-approved](donor_ops_hub/README.md) | [Individual experiments and original team notebooks](Individual%20modeling/README.md) |
| [Shared EDA](eda_group.html) / [source](eda_group.qmd) | [Contribution and scope notes](docs/CONTRIBUTIONS.md) |

## Our group's solution

Our final group approach selects **1,000 households ranked by predicted direct-giving dollar growth**. Giving 360 turns that saved ranking into household context, assignments, contact checks and activity logging. Contact permission is checked separately from priority; linked people share one household plan.

Across three historical evaluations, the selected lists averaged **+$34.3k in observed direct-giving change**, while recognized giving fell about **$14.0k**. That accounting disagreement is a material limitation. Neither result is a future revenue promise or money caused by outreach. Review capacity is a planning choice, not a proven optimum.

## My individual contribution and findings - Bogdan Shalimov

My responsibilities extended from analysis into the product and presentation:

- **Outreach-list concept:** I proposed turning the findings into a prioritized donor outreach list.
- **Dashboard development:** I designed and built Giving 360 as the sole student developer, with AI-assisted development. My teammates reviewed and approved the product.
- **Presentation:** I created the final slide deck and its visualizations; my teammates reviewed and approved it.
- **Individual modeling:** I developed the experiments documented in my individual notebooks, building on our shared EDA and prepared inputs.

My individual notebook compares a giving rule, amount-only logistic regression, behavioral logistic regression and restricted boosting across three expanding time-based folds. It also investigates household coordination, legacy history, pooling and calibration, building on our shared EDA and prepared inputs.

- For the **$150–$299 to $500+** transition, mean household precision among the top 20 was **26.7%**, versus **4.7%** for the giving rule. These are retrospective capture rates, not outreach response rates.
- In the original **$2,000-upgrade** validation, the simple rule captured about **14.34 of 17** events at 1,000 households, versus **12** for logistic regression and **13** for boosting. Fractional counts reflect score ties.
- My historical individual proposal was a provisional **165-household tier portfolio**. It is distinct from our later **1,000-household group dollar-growth list**; the targets and evaluation definitions differ.

## Business value, difficulties and lessons

The workflow provides consistent triage, helps prevent duplicate outreach and makes decisions traceable. A transparent rule remains useful when additional complexity does not improve the operating decision. Additional donations and cost-effectiveness require real-world validation and a properly designed household holdout.

Our challenges included rare upgrades, different legacy/current record structures, household linkage, hard/soft-credit attribution and reused historical validation years. The synthetic data also provided limited donor context beyond giving history, making it harder to identify distinctive characteristics associated with higher giving. This limited what we could learn about why some households give more and reinforced the need to validate the approach with real PBS data.

In my analysis, I learned to benchmark at the actual review capacity, fit preprocessing inside each training fold, and distinguish **ranking quality, calibrated probabilities and causal impact**. The target must come before the algorithm: larger future giving, dollar growth and reaching a tier can select different households. These are useful interview discussion points.

## Run and reproduce

```sh
python3 start_dashboard.py
```

Python 3.10+ opens the included clean synthetic team demo; no data download or pip installation is required for that demo. Sign in as `bogdan` with `Demo-Only-2026!`. Notes stay in ignored `.demo/` and do not synchronize across copies. No outreach is sent.

[Individual reproduction instructions](docs/PORTFOLIO_REPRODUCIBILITY.md) explain the pinned environment and local historical inputs. [Group reproduction](docs/REPRODUCIBILITY.md), [data policy](docs/DATA_POLICY.md) and [rubric map](docs/PORTFOLIO_RUBRIC.md) provide further context. Selected synthetic outputs and a fresh demo seed are included; large raw datasets, local notes and operational databases remain excluded.

OpenAI Codex assisted with code, debugging, documentation and this portfolio refactor. This is a **team project**, with individual authorship retained for the separately identified notebooks.

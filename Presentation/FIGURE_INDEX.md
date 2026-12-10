# Visuals for the presentation

Each exhibit includes its takeaway headline, units, source and relevant limitation. PNG files are 1920 × 1080; SVG files retain vector marks and text.

## Slide 01 — PBS Utah: donor outreach priorities
[PNG](visuals/pbs_utah/slide_01_introduction.png) · [SVG](visuals/pbs_utah/slide_01_introduction.svg)
Opening slide with the project team and a clearly labeled synthetic historical result. The $34.3k is average observed direct-giving growth in selected validation lists; it is not predicted outreach revenue.
**Source:** `outputs/donation_value/cv_average.csv`, `User-specified team names`

## Slide 02 — One household receives one coordinated outreach plan
[PNG](visuals/pbs_utah/slide_02_household_outreach.png) · [SVG](visuals/pbs_utah/slide_02_household_outreach.svg)
Giving and context are combined across available linked members before household review. This prevents separate outreach plans for linked people.
**Source:** `giving_growth_modeling.py`, `donor_ops_hub/store.py`

## Slide 03 — Models learn from completed outcomes before scoring
[PNG](visuals/pbs_utah/slide_03_temporal_validation.png) · [SVG](visuals/pbs_utah/slide_03_temporal_validation.svg)
Training includes only outcomes completed by each June 30 scoring date. The later shock period stays separate from model selection.
**Source:** `donation_value_modeling.py`, `outputs/donation_value/fold_metrics.csv`

## Slide 04 — Dollar-growth list averages +$34.3k in hard-credit growth
[PNG](visuals/pbs_utah/slide_04_dollar_growth_comparison.png) · [SVG](visuals/pbs_utah/slide_04_dollar_growth_comparison.svg)
The selected ranking averages $34.3k in hard-credit growth versus $10.4k for the any-increase list. These are observed synthetic changes, not contact effects.
**Source:** `outputs/donation_value/cv_average.csv`

## Slide 05 — Dollar-growth ranking leads in all three validation years
[PNG](visuals/pbs_utah/slide_05_growth_by_validation_year.png) · [SVG](visuals/pbs_utah/slide_05_growth_by_validation_year.svg)
The dollar-growth ranking exceeds the any-increase ranking in every validation year. The selected ranking’s gain declines across these three years, so stability remains a limitation.
**Source:** `outputs/donation_value/fold_metrics.csv`

## Slide 06 — Historical advantage over any-increase ranking is $23.9k
[PNG](visuals/pbs_utah/slide_06_conditional_uncertainty.png) · [SVG](visuals/pbs_utah/slide_06_conditional_uncertainty.svg)
The conditional 95% interval for the historical difference is $20.2k to $28.1k. It excludes training and model-selection uncertainty and cannot establish real-world fundraising lift.
**Source:** `outputs/donation_value/bootstrap_intervals.csv`, `outputs/donation_value/cv_average.csv`

## Slide 06A — Average forecast miss is $51 versus $44 for no change
[PNG](visuals/pbs_utah/slide_06a_prediction_accuracy.png) · [SVG](visuals/pbs_utah/slide_06a_prediction_accuracy.svg)
The model has higher average absolute error than no change ($51 versus $44), but lower RMSE ($108 versus $120). These are dollar-change forecast errors on the same selected households, not a percent-accuracy or outreach-effect measure.
**Source:** `outputs/prediction_accuracy/average_errors.csv`, `outputs/prediction_accuracy/fold_errors.csv`

## Slide 07 — Hard-credit giving rises while recognized giving falls
[PNG](visuals/pbs_utah/slide_07_credit_mix_caveat.png) · [SVG](visuals/pbs_utah/slide_07_credit_mix_caveat.svg)
The selected list has +$34.3k hard-credit change alongside −$14.0k recognized change. Credit allocation must be reviewed before interpreting this as station revenue growth.
**Source:** `outputs/donation_value/cv_average.csv`

## Slide 08 — Only 31 of 1,000 households give $150+ directly
[PNG](visuals/pbs_utah/slide_08_actual_list_credit_composition.png) · [SVG](visuals/pbs_utah/slide_08_actual_list_credit_composition.svg)
The saved list contains 210 households with $150+ recognized giving but 31 with $150+ hard credit. The list should not be described as 1,000 established major direct donors.
**Source:** `outputs/donation_value/household_review_list.csv`

## Slide 09 — The larger-total-giving list declines by $49.2k
[PNG](visuals/pbs_utah/slide_09_growth_and_retention.png) · [SVG](visuals/pbs_utah/slide_09_growth_and_retention.svg)
The next-year-dollar list contains $230.6k of next-year hard credit, versus $56.6k in the growth list. Its higher starting level means that total still represents a decline.
**Source:** `outputs/donation_value/cv_average.csv`

## Slide 10 — One priority list connects staff to household context
[PNG](visuals/pbs_utah/slide_10_staff_demo_navigation.png) · [SVG](visuals/pbs_utah/slide_10_staff_demo_navigation.svg)
The staff workflow centers on priorities, household context and the next action. Model evaluation and system history stay in separate reference tools.
**Source:** `donor_ops_hub/web/workspace.js`, `donor_ops_hub/web/app.js`

## Slide 11 — Gift and preference updates can pause outreach
[PNG](visuals/pbs_utah/slide_11_updates_and_contact_rules.png) · [SVG](visuals/pbs_utah/slide_11_updates_and_contact_rules.svg)
A payment or preference change can restrict contact immediately while preserving list order. This separation supports a stable review process without ignoring new donor information.
**Source:** `donor_ops_hub/store.py`, `donor_ops_hub/jobs.py`

## Slide 12 — A household holdout can measure outreach’s added effect
[PNG](visuals/pbs_utah/slide_12_household_holdout_plan.png) · [SVG](visuals/pbs_utah/slide_12_household_holdout_plan.svg)
Randomizing whole households would support a contacted-versus-holdout comparison over the same follow-up window. The current synthetic results do not supply that causal estimate.
**Source:** `Project measurement proposal`, `donor_ops_hub/store.py`

## Slide 14 — Dollar-growth ranking leads the six primary policies
[PNG](visuals/pbs_utah/slide_14_all_primary_policies.png) · [SVG](visuals/pbs_utah/slide_14_all_primary_policies.svg)
The dollar-growth ranking has the highest mean hard-credit change among the six primary policies. This same validation evidence selected the policy; it is not an independent confirmation of its performance.
**Source:** `outputs/donation_value/cv_average.csv`, `donation_value_modeling.py`

## Slide 15 — Thank you / Q&A
[PNG](visuals/pbs_utah/slide_15_thank_you.png) · [SVG](visuals/pbs_utah/slide_15_thank_you.svg)
Closing slide for questions and discussion, with the corrected team names.
**Source:** `Project presentation team`

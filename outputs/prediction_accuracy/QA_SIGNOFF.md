# Prediction-error audit QA record

**Date:** November 24, 2026  
**Author/reviewer:** Codex, automated checks and self-review; not independent human sign-off  
**Audience:** Capstone team, instructor and PBS demonstration reviewers  
**Decision:** Approved for presentation with the limitations below. Not a production validation.

## Automated checks

| Check | Result |
|---|---|
| Standard QA runner: `average_errors.csv` | PASS: 8 rows, zero failed checks and zero flagged warnings |
| Standard QA runner: `fold_errors.csv` | PASS: 24 rows, zero failed checks and zero flagged warnings |
| Analytical unit tests | PASS: 6 tests |
| Independent error reconciliation | PASS: all 24 fold/scope/forecast rows match scikit-learn MAE and MSE-based RMSE |
| Household/year uniqueness | PASS: 95,897 validation household-years; repeated household IDs across years are intentional |
| Temporal separation | PASS: each training score year + 1 is no later than the evaluation cutoff year |
| Prepared source hashes | PASS: both match the original modeling manifest |
| Frozen fit reproduction | PASS: all three selected-list validation outcomes and FY2025 saved ranking scores reproduce |
| Preservation | PASS: every pre-existing file in `outputs/donation_value/` is byte-identical after execution/rendering |
| Rerunnable report | PASS: `group_modeling.qmd` executes and renders the accuracy audit, tables and visible source code |
| Presentation | PASS: updated deck executes; added error-comparison slide visually reviewed in Chrome |

The generic QA runner emitted pandas date-format inference messages while
examining text columns. It reported no data FAIL/WARN flags. Quarto execution
required local notebook-kernel sockets. The original modeling environment was
used: Python 3.13.9, NumPy 2.3.5, pandas 2.3.3 and scikit-learn 1.7.2.

## Logic checklist

| Section | Assessment |
|---|---|
| Question framing | Checked individual dollar-change errors separately from the usefulness of the ranked list. No unsupported percent-accuracy claim. |
| Data sourcing | Only saved, hash-verified synthetic modeling outputs were read. Historical cutoff and cohort remain the original project's. No new raw donor records were processed. |
| Grain and joins | Existing household feature builder reused; household/year keys are unique. All four forecasts use the same rows and scope weights. No person-level duplication introduced. |
| Missing values | Original training-only median imputation reused. Outcomes must be finite. Missing target values are not silently discarded or replaced. |
| Timing | FY2022–FY2024 folds use earlier completed examples. FY2025→FY2026 shock is separate. Benchmarks use no evaluation outcomes to create forecasts. |
| Denominators | Both full eligible cohorts and the same model-selected 1,000-weight list are reported. Fractional ties match the original evaluation. |
| Aggregation | Equal year weights; combined RMSE is sqrt(mean yearly MSE), not mean yearly RMSE. Bias is predicted minus actual. |
| Spot checks | Twelve household-year target/error calculations checked, three in each evaluation year including stress. All fold-level MAE/RMSE values also independently reconciled. |
| Uncertainty | 1,000 paired household resamples jointly across years. Fits and list weights fixed; training and selection uncertainty excluded and disclosed. No confirmatory hypothesis test or new winner selection performed. |
| Outliers | No trimming/winsorization. Maximum validation absolute miss is about $2,233; largest misses are saved separately. |
| Findings | Mixed results disclosed: worse MAE, lower RMSE than no change in both scopes. No claim of accurate individual forecasts or causal revenue. |
| Communication | Dollars per household, definitions, scope and no-change meaning are explicit. Table and note titles state the adverse MAE finding. |

## Issues resolved

1. **Missing dollar-error evaluation:** added MAE, MSE/RMSE, bias, simple forecasts,
   yearly results, household-year predictions and conditional error-difference intervals.
2. **Risk of treating ranking outcomes as forecast accuracy:** separated the two
   questions in the executable report, presentation, Q&A and speaking notes.
3. **Reproducibility:** default system Python used newer scikit-learn. The audit
   requires the original version and reproduced the existing fits in that environment.
4. **Original artifact preservation:** rendering refreshed only the assumptions
   JSON's `created` date. Its original provenance date was restored; all original
   analysis files, including every ranking and the model manifest, remain identical.

## Delivery limitations

- This is an additional diagnostic on the model-selection folds, not a new
  independent test. It supports a synthetic exploratory demonstration only.
- Original active-cohort scope and available retrospective household links remain
  limitations of the underlying analysis; this audit does not expand the population.
- Hard-credit growth is a positive-payment proxy. It is not audited station
  receipts, and changing credit mix can differ from recognized-giving growth.
- Fixed-fit bootstrap intervals exclude model training, selection and real-world
  deployment uncertainty. They are not individual prediction intervals.
- No model/feature tuning, list replacement, household activity write or contact
  experiment was performed. No incremental fundraising revenue is established.

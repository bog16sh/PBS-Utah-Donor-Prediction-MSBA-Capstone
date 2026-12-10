# Household dollar prediction accuracy

Run `python prediction_accuracy.py` from the Capstone directory in the original
modeling environment (scikit-learn 1.7.2). On the project computer, use
`python3.13 prediction_accuracy.py`. The version guard rejects a different
scikit-learn version rather than silently evaluating different fits.

This audit reads only the two prepared modeling outputs identified and hashed in
`outputs/donation_value/manifest.json`. It reuses the frozen household feature
builder, model parameters and FY2022–FY2024 expanding temporal folds. It verifies
that selected-list outcomes reproduce and that the FY2025 saved ranking scores
reproduce. The selected analysis artifacts are hashed before and after execution
and must remain unchanged. There is no model search, retuning, roster update,
activity write or raw-source processing.

| File | Purpose |
|---|---|
| `FINDINGS.md` | Main conclusion, scope-specific forecast errors and caveats |
| `average_errors.csv` | Equal-year MAE, RMSE and bias for the model and three simple forecasts |
| `fold_errors.csv` | Separate errors for each validation year |
| `stress_errors.csv` | Previously examined FY2025 → FY2026 shock, excluded from validation averages |
| `household_predictions.csv` | Traceable household-year predictions and actual outcomes; analysis only, not an operational donor export |
| `paired_error_intervals.csv` | Conditional paired-household bootstrap differences from no change |
| `largest_errors.csv` | Largest untrimmed validation prediction misses |
| `manifest.json` | Sources, versions, definitions, code hashes, spot checks and preservation check |
| `QA_SIGNOFF.md` | Automated and manual QA record |

MAE measures the average absolute error in dollars per household. RMSE gives
larger errors more weight. Bias is prediction minus actual. A no-change forecast
means repeating current-year giving, not predicting zero donations. Training
mean/median forecasts are calculated only from earlier completed outcomes.

Two scopes are reported: all eligible household-years, and the same
model-selected list for every forecast method. The latter uses the frozen
1,000-capacity fractional-tie convention. Every year receives equal weight;
combined RMSE is the square root of mean yearly MSE. It is not the average of
yearly RMSE values. Percentage improvements compare errors, not percent accuracy.
MAPE is not used because actual giving changes can be zero or negative, making
percentage-error interpretations misleading or undefined.

The paired bootstrap resamples household IDs jointly across years, keeping fits
and list weights fixed. It excludes retraining and model-selection uncertainty.
This post-selection diagnostic does not create an independent test set. All
data are synthetic; hard-credit changes are not causal outreach revenue.

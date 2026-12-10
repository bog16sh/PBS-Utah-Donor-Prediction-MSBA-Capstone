# Dollar prediction accuracy audit

Synthetic data only. Frozen model, same prepared household features and FY2022–FY2024 temporal folds. This is a diagnostic added after model selection, not an untouched final test. No model, ranking, dashboard roster or operational record is changed.

## Conclusion

On the selected list, average absolute error is $50.89 per household, versus $44.40 for no change. RMSE is $108.14 versus $120.49. The model improves the large-error-sensitive metric but does not beat the simple no-change forecast on average absolute error.

Across all eligible households, model MAE is $29.47 versus $28.97; model RMSE is $60.09 versus $71.83.

**Use as an exploratory review ranking, not a reliable individual dollar forecast.** Do not describe these results with a single percent-accuracy claim. The frozen ranking is retained for comparability; this audit does not establish production readiness.

## All eligible households

| Forecast | MAE / household | RMSE / household | Bias / household |
|---|---:|---:|---:|
| Selected growth model | $29.47 | $60.09 | $-0.68 |
| No change | $28.97 | $71.83 | $13.45 |
| Training mean change | $35.46 | $70.60 | $-1.58 |
| Training median change | $28.97 | $71.83 | $13.45 |

Model change versus no change: MAE -1.7%; RMSE +16.3%. Positive is better; negative is worse.

## Same model-selected 1000

| Forecast | MAE / household | RMSE / household | Bias / household |
|---|---:|---:|---:|
| Selected growth model | $50.89 | $108.14 | $-4.95 |
| No change | $44.40 | $120.49 | $-34.30 |
| Training mean change | $54.73 | $125.65 | $-49.33 |
| Training median change | $44.40 | $120.49 | $-34.30 |

Model change versus no change: MAE -14.6%; RMSE +10.3%. Positive is better; negative is worse.

## Conditional error differences versus no change

Negative differences favor the model; positive differences favor no change. Households are resampled jointly across years. Fits and selected list weights stay fixed.

| Scope | Metric | 95% low, dollars | 95% high, dollars |
|---|---|---:|---:|
| All eligible households | MAE | 0.22 | 0.73 |
| All eligible households | RMSE | -12.46 | -11.03 |
| Same model-selected 1000 | MAE | 4.94 | 8.07 |
| Same model-selected 1000 | RMSE | -15.11 | -9.66 |

## Interpretation

- MAE is the average absolute dollar miss per household. RMSE gives large misses more weight.
- Bias is predicted minus actual change. These are errors in dollar change, not probabilities or percent accuracy.
- The no-change forecast is zero growth, not zero donations. Training constants use no evaluation outcomes.
- Benchmarks are evaluated on the same households, including the same model-selected list weights.
- Every validation year receives equal weight. RMSE is the square root of mean yearly MSE.
- Headline errors include outliers. `largest_errors.csv` discloses the largest validation misses.
- `household_predictions.csv` contains each scored household-year, predicted change and actual change for rerun checks.
- The FY2025 → FY2026 synthetic shock is in `stress_errors.csv`, never mixed into validation averages.
- Choosing the model on these same folds makes the evidence exploratory. There is no new independent test.
- Hard credit is a positive-payment proxy; changing credit attribution can affect growth without equivalent recognized-giving growth.
- No causal outreach effect, model retuning, optimal capacity claim or exact gift forecast is established.

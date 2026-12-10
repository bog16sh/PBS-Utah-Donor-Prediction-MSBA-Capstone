# Assumptions log

**Analysis:** Household donation value comparison
**Analyst:** Capstone reproducible analysis
**Review status:** Pending stakeholder review

## 1. business_logic
Primary comparison is mean observed net hard-credit growth at 1000 households.

Rationale: User prioritizes overall donation dollars; hard credit avoids treating soft credits as cash.
Confidence: medium; impact: high.
Validation plan: Show next-year gift totals, credit mix and larger-gift outcomes at the chosen capacity.

## 2. business_logic
Larger gifts and faster growth can favor different households.

Rationale: A retained $600 gift can exceed a growing $5 gift but have zero growth.
Confidence: high; impact: high.
Validation plan: Compare expected next-year dollars and signed net growth as separate fixed candidates.

## 3. data
Analysis is limited to the existing active-person synthetic cohort and available spouse links.

Rationale: No new data are available. Household sums include linked members outside the person cap.
Confidence: high; impact: high.
Validation plan: Report scope; do not generalize to the complete PBS donor population.

## 4. data
Absent positive giving in a fully observed outcome year is treated as zero.

Rationale: Reuse the existing audited annual ledger and observed-year boundary.
Confidence: medium; impact: high.
Validation plan: Check available outcome years; never label a missing future year as zero.

## 5. statistical
Three historical temporal folds support an exploratory comparison.

Rationale: All years have been observed previously; there is no untouched new test set.
Confidence: medium; impact: high.
Validation plan: Report each fold, the known shock stress period, and fixed-fit paired household intervals.

## 6. statistical
Fixed-fit resampling measures conditional evaluation uncertainty.

Rationale: Repeated households are resampled jointly across folds; models are not refitted in bootstrap.
Confidence: high; impact: high.
Validation plan: Disclose excluded training and model-selection uncertainty; check single-household sensitivity.

## 7. technical
The value comparison has no operational enrollment or scoring side effects.

Rationale: Outputs use a separate directory and do not replace original notebooks, rankings or app membership.
Confidence: high; impact: high.
Validation plan: Verify output paths and ranking export has no future outcome columns.

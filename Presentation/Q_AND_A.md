# Presentation Q&A

## Why 1,000 households?

It is the team's chosen review capacity and the common denominator used to compare rankings. We have not estimated an optimal contact budget. Actual outreach depends on staff capacity, consent, contact restrictions, costs and a measurement plan. It is not permission to contact all 1,000.

## Are these the households most likely to make large donations?

The selected target is signed growth in hard-credit dollars, not the probability of any gift, a guaranteed major gift, or the highest absolute next-year total. The historical growth comparison favored this target. The current saved list still contains many households with small direct gifts. Larger established donors remain important for retention; their value cannot be inferred solely from a growth ranking. The product exposes direct giving so staff can review the distinction.

## Why did the original project favor a simple giving rule?

That earlier task focused on a particular major-upgrade threshold. We subsequently changed the business objective to donation-dollar growth. A method that performs best for a threshold event need not perform best for signed dollar change. We reran the comparison under the new objective rather than carrying the old winner across without checking it. Earlier results remain historical evidence for their original question.

## Does the $34.3k mean contacting the list raises $34.3k?

No. It is the mean observed current-to-next-year hard-credit change of synthetic validation lists, including declines and lapses. It is not a forecast or a causal outreach estimate. Outreach value would require a prospective contacted-versus-holdout comparison with consistent follow-up, uncertainty and costs.

## Did we measure how accurate the predicted dollar changes were?

Yes. The November 24 diagnostic reused the frozen model, the same three temporal
folds and the same selected households. On the selected 1,000-household lists,
average absolute error was **$50.89 per household**, versus **$44.40** for assuming
giving stayed unchanged. RMSE, which gives large errors more weight, improved to
**$108.14**, versus **$120.49**. Across all eligible households, MAE was $29.47
versus $28.97, and RMSE was $60.09 versus $71.83. These are equal-year averages;
combined RMSE is calculated from mean yearly squared errors.

This is mixed evidence: the model reduces large misses but does not beat no
change on average absolute error. The no-change forecast means repeating this
year's donations, not predicting zero donations. Do not call the model “90%
accurate,” treat its scores as exact gift forecasts, or interpret lower RMSE as
proof of incremental revenue. These are post-selection diagnostics, not a new
independent test. See [the complete audit](../outputs/prediction_accuracy/FINDINGS.md).

## How can hard-credit growth be positive while recognized growth is negative?

Hard credit is our positive-payment direct-giving proxy. Recognized giving also includes attributed soft credits. Changing credit allocation can move those measures differently, and may explain part of the apparent hard-credit gain. The selected list averages +$34.3k in hard-credit change and −$14.0k in recognized change. Confirming transaction and recognition rules is necessary before translating this result into a station-revenue interpretation. Neither measure is audited net receipts; refunds and contact costs are absent.

## What does the bootstrap establish?

It quantifies household evaluation variability conditional on fixed fitted models. Repeated households are resampled jointly across folds. The selected model's absolute hard-credit change has a conditional 95% interval of $30.3k–$38.3k. Its difference from the any-increase ranking has a conditional interval of $20.2k–$28.1k. These exclude model-training and model-selection uncertainty, and say nothing causal about contact.

## Is there an independent final test?

The three historical folds supplied the selection evidence, so they are not an independent final confirmation. The later FY2025→FY2026 synthetic shock was previously observed and is explicitly treated as stress evidence. We do not describe it as untouched. Prospective evidence remains a next step.

## Did one unusually large donor drive the finding?

The saved fold table includes a sensitivity removing the largest positive growth contribution. The selected ranking remains positive in each validation year under that calculation. That is a useful diagnostic, not proof against all concentration risk or synthetic-data artifacts. The full values are in [data/fold_metrics.csv](data/fold_metrics.csv).

## Why no separate reactivation quota?

Former-major status is useful context for a fundraiser and appears as a tag. The current policy does not reserve a separate quota or claim that splitting the list increases donations. A separate service workflow could be justified by relationship history or staff specialization, but its benefit would need evaluation. The current saved review snapshot contains 52 former-major-tagged households.

## What about the contact-versus-no-contact findings in earlier notebooks?

The cultivation tables were invented for this project. Earlier small contact-group differences are not evidence of a real PBS campaign effect. We do not use them to claim incrementality. The proposed household holdout is future measurement work; no replacement experiment has been enrolled.

## What works now, and what still needs deployment work?

| Available in the local demo | Still needed for real operation |
|---|---|
| Household review workspace, notes, assignments and role restrictions | Approved real-data mapping and operating governance |
| Prepared CSV validation and operational update commands | Adapter from PBS's actual exports and authoritative transaction keys |
| Consent, opt-out and cooldown checks | Verified preferences and real contact channels |
| Verified historical ranking snapshot and run history | Configurable live-year feature refresh/scoring and annual trainer |
| Local persistence per extracted copy | Shared hosting, operational monitoring and an unattended schedule |

Weekly imports do not automatically rebuild historical features. Monthly processing currently preserves the verified snapshot. Do not describe the prototype as already running weekly in PBS's environment.

## Can teammates share work using their ZIP copies?

They can open the same dashboard product, but each extraction has its own local database. Notes and assignments persist locally and do not sync. A shared hosted server/database is separate deployment work. The package is a synthetic snapshot; it does not require teammates to rerun modeling.

## Can a model score be read as an exact donation probability?

No. The active regression score is a ranking signal, not a calibrated probability or guaranteed donation amount. Daily staff screens show the review priority and household context rather than technical model scores. Historical giving is labeled as historical.

## What do we deliver when no more data can be obtained for this project?

A worked, reproducible method; explicit assumptions and limitations; a verified synthetic household review snapshot; CSV contracts; and a usable local staff workflow. We can demonstrate the full research and operational logic without inventing real donor evidence. The institution can validate the mappings within its own environment later; the academic project does not require us to obtain its private donor records.

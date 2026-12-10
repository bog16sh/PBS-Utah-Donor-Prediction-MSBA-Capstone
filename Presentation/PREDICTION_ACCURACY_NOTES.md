# What to say about prediction accuracy

Updated November 25, 2026. Use this with
[slide_06a_prediction_accuracy.png](visuals/pbs_utah/slide_06a_prediction_accuracy.png)
or the [editable SVG](visuals/pbs_utah/slide_06a_prediction_accuracy.svg).
Insert it **after slide 6 and before slide 7** in the image-based presentation.
Allow about 40 seconds; it is outside the five-minute dashboard demonstration.

## Show

**Average forecast miss is $51 versus $44 for no change**

Same model-selected 1,000-household lists, averaged equally across the three
historical validation years:

| Forecast | Average absolute dollar miss per household | RMSE per household |
|---|---:|---:|
| Selected growth model | $51 | $108 |
| Assume giving stays unchanged | $44 | $120 |

RMSE gives large misses more weight. The original unrounded numbers and
definitions are in [the audit findings](../outputs/prediction_accuracy/FINDINGS.md).

## Say

“We also checked how close the predicted dollar changes were to what actually
happened.

For the selected households, the model was off by about $51 per household on
average. Simply assuming giving stayed the same was off by about $44.

The model did better on a second measure that puts more weight on large errors.
So the results are mixed: it helps reduce large misses, but it is not better on
every measure.

That is why we use it to help order household reviews, rather than promise how
much a particular household will donate. All these checks use synthetic data.”

## If asked whether we changed the model after seeing this

“No. We kept the same model and list so the comparison stayed fair. We added
checks rather than tuning the model to make this result look better. A future
model change would need another evaluation.”

## Keep the two findings separate

- **Ranking comparison:** selected lists averaged about $34,300 in observed
  direct-giving growth. That is an observed list outcome, not prediction error.
- **Dollar prediction accuracy:** individual predicted changes had mixed error
  results against simple forecasts.
- Neither finding proves what contacting these households would cause. There
  is no new independent final test; these diagnostics use the selection years.

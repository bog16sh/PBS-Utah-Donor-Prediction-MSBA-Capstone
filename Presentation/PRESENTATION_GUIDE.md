# PBS Utah: from donor analysis to a household review workspace

**Run of show:** follow the final PDF pages listed below. Page 7 is the accuracy exhibit, page 14 is the optional methods appendix, and page 15 closes with Thank you / Q&A. Use the three-minute dashboard demo at page 11.

**Team:** Bogdan Shalimov, Chance Hansen, Anna Reimers, Matthew Lebrecht. Assign speaking parts during rehearsal.

**Basis:** Current saved analysis and software as of November 16, 2026. Every donor record, cultivation field and result is synthetic. The historical scoring snapshot is June 30, 2025. It is not a current PBS donor list.

Use each visualization at full slide size: its heading already states the takeaway. PNGs are 1920 × 1080; SVGs are editable vector versions. Keep the source and limitation text visible. Slide 1 now has a designed cover; slide 13 remains a simple text layout. Slide 10 includes a live demo. Open the [visual gallery](VISUAL_GALLERY.html) to review all exhibits together.

**November 24 addition:** include the new dollar-error slide and
[simple accuracy speaking notes](PREDICTION_ACCURACY_NOTES.md) before the product
demo. The model reduced large misses but did not beat no change on average
absolute error. This additional check is part of the presentation, not a claim
of precise forecasts. Use the separate [three-minute dashboard plan](DASHBOARD_DEMO_PLAN.md)
for the current interface and rehearse the overall timing accordingly.

## Slide 1 — Help staff decide which households to review first

**Time:** about 45 seconds. **Visual:** Designed cover with the project team and a labeled historical result.

### What we show

![PBS Utah: donor outreach priorities](visuals/pbs_utah/slide_01_introduction.png)

[Editable SVG](visuals/pbs_utah/slide_01_introduction.svg)

- PBS Utah, project title and all four names.
- Average observed direct-giving growth of **+$34.3k** in synthetic validation lists.
- This is a historical result, not a prediction of revenue caused by outreach.

### What we say

“Hi everyone, we’re Bogdan, Chance, Anna and Matthew. Our goal is to help PBS staff decide which households to review first when fundraising time is limited.

We used past giving information to build a list of 1,000 households, ranked by predicted growth in donation dollars. Then we built a dashboard where staff can review those households, assign an owner and keep shared notes.

All the data you’ll see today is synthetic. We’re demonstrating our approach and the working product, not actual PBS donor results.”

**Optional line about the number:** “In our synthetic historical tests, the
selected lists averaged $34,300 in direct-giving growth. That is an observed
comparison, not a promise of what PBS would raise by contacting these households.”

**Transition:** “First, let’s explain why we organize the list by household.”

## Slide 2 — One household receives one coordinated outreach plan

**Time:** 50 seconds.

### What we show

![One household receives one coordinated outreach plan](visuals/pbs_utah/slide_02_household_outreach.png)

[Editable SVG](visuals/pbs_utah/slide_02_household_outreach.svg)

- Linked people and their gifts feed one household record.
- One household has one priority, an assigned owner and shared outreach history.

### What we say

“More than one person in a household may donate. If we treat them as unrelated people, different staff members could contact the same household without knowing about each other.

We bring linked people and their giving into one household record. Staff can still see the individual members, but they share one owner and one outreach history.

This helps the team understand the whole relationship and coordinate the next step. Our list covers the donor group available in the project, rather than every PBS donor.”

**Transition:** “Next, we checked how well different approaches worked using past years.”

## Slide 3 — Models learn from completed outcomes before scoring

**Time:** 60 seconds.

### What we show

![Models learn from completed outcomes before scoring](visuals/pbs_utah/slide_03_temporal_validation.png)

[Editable SVG](visuals/pbs_utah/slide_03_temporal_validation.svg)

- Three expanding temporal evaluations, with score cutoffs in FY2022, FY2023 and FY2024.
- Each list contains 1,000 households; giving is checked in the following fiscal year.

### What we say

“To compare approaches, we recreated decisions from past years. For each year, we used only information available at that time to rank households. Then we checked how their giving actually changed the following year.

We repeated this across three years and compared the average dollar change for lists of 1,000 households. Decreases and stopped giving counted too.

This gives us a stronger comparison than using just one year. It is still an exploratory result from synthetic data, not proof that contacting these households will raise more money.”

**Transition:** “Here is what we found when we focused on growth in donation dollars.”

## Slide 4 — Dollar-growth list averages +$34.3k in hard-credit growth

**Time:** 70 seconds.

### What we show

![Dollar-growth list averages +$34.3k in hard-credit growth](visuals/pbs_utah/slide_04_dollar_growth_comparison.png)

[Editable SVG](visuals/pbs_utah/slide_04_dollar_growth_comparison.svg)

- Selected dollar-growth ranking: **+$34.3k** mean observed hard-credit change.
- Any-increase ranking: **+$10.4k**; meaningful-increase ranking: **+$2.2k**.
- These are synthetic historical changes across 1,000-household lists, including declines.

### What we say

“Here we compare three ways to choose the same number of households.

The first looks for any increase in giving. The second looks for an increase of at least $25 and 10%. The third focuses on growth in donation dollars.

Across the three historical years, the dollar-growth list had an average increase of about $34,300 in direct giving. That compares with $10,400 for the any-increase approach and $2,200 for the minimum-increase approach.

That is why we chose the dollar-growth ranking: it better matches our goal of increasing total donation dollars.

These are historical changes in synthetic data, not money raised by our outreach.”

**Accuracy qualification:** this slide compares observed outcomes of ranked
lists. It does not measure how close individual dollar forecasts were. The new
error-comparison slide and [speaking notes](PREDICTION_ACCURACY_NOTES.md) address
that separately; do not describe $34,300 as prediction accuracy.

**Presenter cue:** “Hard credit” is the project's direct-giving proxy. Explain the accounting limitation fully on slide 7.

**Transition:** “Next, we checked whether this pattern held in each of the three years.”

## Slide 5 — Dollar-growth ranking leads in all three validation years

**Time:** 55 seconds.

### What we show

![Dollar-growth ranking leads in all three validation years](visuals/pbs_utah/slide_05_growth_by_validation_year.png)

[Editable SVG](visuals/pbs_utah/slide_05_growth_by_validation_year.svg)

- Selected ranking: **+$41.2k → +$33.5k → +$28.3k**.
- Any-increase ranking: **+$9.1k → +$10.8k → +$11.4k**.

### What we say

“The selected ranking has higher observed dollar growth than the any-increase ranking in all three validation years. Its result ranges from 28.3 to 41.2 thousand dollars, while the comparison ranges from 9.1 to 11.4 thousand. That is more informative than relying on one year. It also shows a limitation: the selected ranking's result falls over these three observations. Three years cannot establish that this advantage would persist in PBS's actual donor population. We should describe this as a consistent pattern within our synthetic validation evidence, with a need for further verification.”

**Transition:** “We also quantify how much the evaluation result varies when households are resampled.”

## Slide 6 — Historical advantage over any-increase ranking is $23.9k

**Time:** 55 seconds.

### What we show

![Historical advantage over any-increase ranking is $23.9k](visuals/pbs_utah/slide_06_conditional_uncertainty.png)

[Editable SVG](visuals/pbs_utah/slide_06_conditional_uncertainty.svg)

- Difference in mean observed hard-credit change: **+$23.9k**.
- Conditional 95% paired household-bootstrap interval: **+$20.2k to +$28.1k**.
- The zero line represents no historical advantage over the comparison.

### What we say

“The average difference is 23.9 thousand dollars. Across 1,000 paired household resamples, the conditional 95-percent interval runs from 20.2 to 28.1 thousand. The same household is resampled jointly across years, which respects its repeated appearance. This interval describes evaluation uncertainty with the fitted models held fixed. It does not include uncertainty from retraining or choosing a winning model on these same validation results. It also does not measure an outreach effect. The positive interval strengthens the historical comparison, but it is not a confidence interval for extra money PBS would raise.”

**Transition:** “There is a more fundamental accounting issue we need to show openly.”

## Slide 7 — Average forecast miss is $51 versus $44 for no change

**Time:** about 40 seconds. Insert after slide 6, before slide 7. Existing slide
filenames stay unchanged.

### What we show

![Average forecast miss is $51 versus $44 for no change](visuals/pbs_utah/slide_06a_prediction_accuracy.png)

[Editable SVG](visuals/pbs_utah/slide_06a_prediction_accuracy.svg) · [Detailed notes](PREDICTION_ACCURACY_NOTES.md)

- Average absolute dollar miss: model **$51** versus no change **$44** per household.
- RMSE, which gives large misses more weight: model **$108** versus **$120**.
- Same selected 1,000-household lists and three validation years. Lower errors are better.

### What we say

“We also checked how close the predicted dollar changes were to what actually
happened. For the selected households, the model was off by about $51 per household
on average. Assuming giving stayed the same was off by about $44.

The model did better on the measure that puts more weight on large errors. So the
results are mixed. We use it to guide household reviews, rather than promise how
much a particular household will donate. These checks use synthetic data.”

**Transition:** “We also need to explain how direct giving differs from recognized giving.”

## Slide 8 — Hard-credit giving rises while recognized giving falls

**Time:** 80 seconds. **Keep this in the main presentation.**

### What we show

![Hard-credit giving rises while recognized giving falls](visuals/pbs_utah/slide_07_credit_mix_caveat.png)

[Editable SVG](visuals/pbs_utah/slide_07_credit_mix_caveat.svg)

- Selected list's hard-credit change: **+$34.3k**.
- The same list's recognized-giving change: **−$14.0k**.
- Hard credit and recognized credit answer different accounting questions.

### What we say

“This is the main reason we cannot turn the result into a revenue promise. For the selected list, hard-credit giving rises by 34.3 thousand dollars, but recognized giving falls by 14.0 thousand. Recognized giving includes soft credits, which attribute a gift without necessarily representing another cash payment. Hard credit is our positive-payment ledger proxy; it is not audited net receipts, and we do not model refunds or outreach costs. A shift in who receives credit may explain part of the apparent gain. Before using this financially, PBS would need to confirm how its transaction and recognition rules map into the pipeline.”

**Transition:** “The current review list shows why distinguishing those types of giving matters.”

## Slide 9 — Only 31 of 1,000 households give $150+ directly

**Time:** 55 seconds.

### What we show

![Only 31 of 1,000 households give $150+ directly](visuals/pbs_utah/slide_08_actual_list_credit_composition.png)

[Editable SVG](visuals/pbs_utah/slide_08_actual_list_credit_composition.svg)

- **210 households** have at least $150 in recognized giving.
- **31 households** have at least $150 in direct hard-credit giving.
- Both use the same current 1,000-household denominator; the groups overlap.

### What we say

“These counts describe the actual saved review list at the June 2025 snapshot, rather than the validation-year averages. Two hundred ten households have at least 150 dollars in recognized giving, but only 31 meet that level in direct hard-credit giving. So we should not call this a list of 1,000 established major cash donors. It is a growth-review list within our study population. A desire to prioritize larger donations does not guarantee that the selected households already give large direct gifts. The workspace makes direct giving visible, so staff can review that context rather than infer it from rank.”

**Transition:** “We also compared growth with a ranking focused on larger next-year totals.”

## Slide 10 — The larger-total-giving list declines by $49.2k

**Time:** 65 seconds.

### What we show

![The larger-total-giving list declines by $49.2k](visuals/pbs_utah/slide_09_growth_and_retention.png)

[Editable SVG](visuals/pbs_utah/slide_09_growth_and_retention.svg)

- Growth ranking: **$22.3k current → $56.6k next year**, a **+$34.3k** change.
- Next-year-dollar ranking: **$279.8k → $230.6k**, a **−$49.2k** change.
- All values are cross-validation means at the same list size.

### What we say

“A list with larger future giving can still decline from a much larger starting point. The next-year-dollar ranking has 230.6 thousand dollars of observed next-year hard credit, far more than the growth list's 56.6 thousand. But its starting level is 279.8 thousand, so it loses 49.2 thousand. This separates two fundraising needs: finding growth opportunities and maintaining valuable existing relationships. It does not prove that larger donors should receive less attention, or that outreach would fail to retain them. Our chosen ranking addresses growth review; the alternative is useful retention context, not a second quota we have validated.”

**Transition:** “Now we can show how this evidence becomes a tool staff can actually use.”

## Slide 11 — One priority list connects staff to household context

**Time:** 2 minutes 30 seconds, including the demo.

### What we show

![One priority list connects staff to household context](visuals/pbs_utah/slide_10_staff_demo_navigation.png)

[Editable SVG](visuals/pbs_utah/slide_10_staff_demo_navigation.svg) · [Full live-demo instructions](LIVE_DEMO.md)

Show the navigation diagram briefly, then switch to the local dashboard:

1. **Today:** show the next households to review and current household readiness.
2. **Households:** show one rehearsed household's priority, direct giving and owner, then open its record.
3. Open a **household record**: show direct versus other credited giving, linked people, history, preferences and notes.
4. Save an **Add a note** update: “Review giving history before planning outreach.”
5. Briefly open **Team** as a manager to show assignment management.

### What we say

“A fundraiser should not have to interpret validation charts to decide what to review today. The workspace opens with priorities and next steps. Each row is one household, with direct annual giving, an owner and a status. We can narrow the list by giving or assignment and open the complete household context. Here we can see the giving history, linked people and contact restrictions, then save a note for the next review. Managers can coordinate assignments. The current demo deliberately blocks contact actions, contains no real contact details, and sends no messages. This is a review workflow using synthetic records.”

**During the demo:** Narrate the household and next action; avoid reading source paths, model names or system logs. A saved note is a workflow demonstration, not evidence of a donor response. If the local app fails, use the diagram and describe the same path. It is explicitly a navigation guide, not a screenshot.

**Transition:** “Keeping this useful also means keeping contact restrictions current.”

## Slide 12 — Gift and preference updates can pause outreach

**Time:** 50 seconds.

### What we show

![Gift and preference updates can pause outreach](visuals/pbs_utah/slide_11_updates_and_contact_rules.png)

[Editable SVG](visuals/pbs_utah/slide_11_updates_and_contact_rules.svg)

- Stable ranked review list plus updated operational eligibility.
- Prepared CSV updates cover payments, preferences and activity.
- Distinguish implemented commands from future unattended operation.

### What we say

“Ranking and permission to contact are separate. A new donation, an opt-out or a recent contact can pause outreach without reshuffling the list. The app accepts prepared CSV updates and applies validation and contact rules. Our intended cadence is weekly operational updates, a stable monthly review cycle, and annual model review once fiscal-year outcomes are complete. The local weekly and monthly commands exist, but we have not installed an unattended scheduler. Monthly processing currently records the verified snapshot; automatic rescoring on a new real fiscal year still needs an adapter. That is deployment work, not a feature we are claiming is already connected.”

**Transition:** “And before claiming that outreach raises more money, we need a different kind of evidence.”

## Slide 13 — A household holdout can measure outreach's added effect

**Time:** 55 seconds.

### What we show

![A household holdout can measure outreach's added effect](visuals/pbs_utah/slide_12_household_holdout_plan.png)

[Editable SVG](visuals/pbs_utah/slide_12_household_holdout_plan.svg)

- Proposed design: eligible households → random assignment → campaign outreach or holdout.
- Compare giving, retention, costs and donor experience over the same follow-up period.
- No replacement experiment is enrolled; do not show simulated conversions as campaign evidence.

### What we say

“Historical giving changes tell us how a ranking performed as a prediction, not what contact caused. To measure added fundraising value, we propose random assignment of eligible whole households to campaign outreach or a holdout, with a common follow-up window. We would analyze outcomes by assignment, including people staff did not successfully reach, and report uncertainty and costs. The project's cultivation tables were invented to illustrate possible inputs; they are not observed PBS engagement evidence. No replacement experiment has been enrolled. The design, permissions, sample size and accounting definition need to be agreed before such a study starts.”

**Transition:** “That leads to a concrete handoff and a clear boundary around what we have shown.”

## Slide 14 — Optional appendix: dollar-growth ranking leads the six primary policies

**Use only if asked about the full comparison; excluded from the core timing.**

### What we show

![Dollar-growth ranking leads the six primary policies](visuals/pbs_utah/slide_14_all_primary_policies.png)

[Editable SVG](visuals/pbs_utah/slide_14_all_primary_policies.svg) · [Unrounded model table](data/model_comparison.csv)

### What we say

“These are the six primary policies at the same 1,000-household capacity. The comparison includes two simple current-giving rules, two increase classifiers, a signed dollar-growth model and a next-year-dollar model. The selected growth model has the highest mean observed hard-credit change. These are the validation results used for selection, not an independent confirmation afterward. Two recognized-credit sensitivity specifications were added after the accounting issue was noticed; they remain labeled separately in the analysis and are not part of this primary-policy chart. Earlier major-upgrade results answer a different target question.”

## Slide 15 — Thank you / Q&A

### What we show

![Thank you / Q&A](visuals/pbs_utah/slide_15_thank_you.png)

[Editable SVG](visuals/pbs_utah/slide_15_thank_you.svg)

### What we say

“Thank you for your time. We’re happy to take your questions.”

Leave this slide on screen during questions. The team names are Bogdan Shalimov, Chance Hansen, Anna Reimers and Matthew Lebrecht.

## Rehearsal reminders

- Say **“observed synthetic giving change”**, rather than “money we raised” or “expected revenue.”
- The 1,000 records form a **review list**. Consent and other restrictions govern contact.
- Hard credit is a **direct-giving proxy**; recognized giving includes soft credits. Neither result is an audited statement about PBS donors.
- Slide 8 describes the **current saved roster**; slides 4–7 and 9 describe **validation averages**.
- Keep the credit-mix slide, even when shortening the talk. If necessary, move the all-year curve or interval discussion to Q&A rather than omit the limitation.
- Use the [Q&A notes](Q_AND_A.md) for capacity, larger donors, model selection, uncertainty and deployment questions.

## Traceability

All chart values are recomputed by [build_visuals.py](build_visuals.py) from saved project outputs, with no refitting or raw-data changes. Unrounded aggregates are in [data/](data/), rounded presentation facts in the figures are traceable through [presentation_facts.json](presentation_facts.json), and [visuals_manifest.json](visuals_manifest.json) records each chart's inputs and plotted values. The source hashes and analysis manifest are in [data/sources.json](data/sources.json). This guide describes the November 16 snapshot; recheck its numerical text if analysis artifacts are changed later.

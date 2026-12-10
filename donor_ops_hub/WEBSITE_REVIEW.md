# PBS Giving 360 website review

**Subsequent update:** At the project owner's request, the global demo outreach pause and its repeated banner were removed from the synthetic workspace. Consent, preferred channel, opt-out/DNC, household status, cooldown and holdout checks remain active. The earlier pause-related observations below describe the reviewed state before this update. The updated suite passes 60 tests, including coverage of the enabled demo workflow and retained household restrictions.

**Reviewer:** Codex, code/automated checks and native Chrome walkthrough. Human staff acceptance testing remains pending.  
**Author:** Capstone project team.  
**Date reviewed:** November 22, 2026.  
**Audience:** Project team and fundraising staff reviewing a synthetic demonstration.  
**Decision:** Suitable for a capstone demonstration with the limitations below. This is not a sign-off for real donor outreach or demonstrated donation lift.

## Main assessment

The workflow is coherent: review priorities → household context → shared owner/notes → contact checks. Unique-household counts, giving totals, filters, role visibility and historical/operational distinctions reconcile. No additional chart is essential to explain that workflow.

The principal unresolved question is business validity of the ranking for increasing donation dollars. Five of the first ten saved review records have zero current direct giving, and 31 of the 1,000 households have at least $150 in current direct giving. Zero current direct giving does not rule out future growth or prior recognized giving, but the list is not a ranking of established large direct donors. The selected policy's historical hard-credit change is positive while its recognized-giving change is negative. That existing accounting limitation prevents interpreting the historical result as proven station revenue growth. The website cannot resolve it through presentation alone.

## Fixes made in this review

| Issue | Resolution | Verification |
|---|---|---|
| Filters disappeared on browser reload; chart/action navigation could leave the wrong view in the URL | Save the view, household and global filters in the URL and restore them on load | Native Chrome: a $150–<$300 view retained 29 households after reload; household drill-down retained the same filter |
| Pause/exclude controls were available in the backend but absent from the new household form | Added Pause household, Exclude from outreach and Return to review to the record-type choices | Choices inspected in Chrome; existing domain service exercised with a temporary synthetic database; global contact hold remained active |
| A fundraiser with no assignments was told to clear filters | Explain that no households are assigned and offer refresh after a manager assigns records | UI logic inspected; empty-role aggregate behavior already covered by automated checks |
| Saving preferences claimed they had been verified | Changed the confirmation to “Preferences saved. Contact rules still apply.” | Source and syntax checked; no implication of an independent consent verification |
| Rank could be mistaken for current donor size | Added a plain-language explanation beside household giving context | Native Chrome: explanation visible in the household record |

No model, research artifact, ranking, real household preference or assignment was changed by these fixes. Browser inspection used a separate tab; no household update was submitted. Status-write checks used a temporary database.

## Remaining work, in priority order

1. **Improve or keep AI secondary.** The current assistant still uses local Llama. Its aggregate context includes metrics and action checks, rather than full analytical retrieval. Numerical prose is intentionally rejected in favor of computed evidence cards, and a failed generation can fall back to a generic rules brief. These protections do not make qualitative answers useful or correct. Do not present it as Codex, web search or a validated fundraising adviser. A replacement provider has not been selected or connected.
2. **Clarify what “priority” means in the business story.** Explain the growth target, study-population scope, historical cutoff and hard-versus-recognized credit limitation. Context tags are not individualized model feature explanations. No guaranteed large gift, calibrated donation probability or incremental revenue is supported.
3. **Add dated follow-up tasks for daily use.** A follow-up/meeting status exists, but there is no scheduled follow-up or meeting date. `pause_until` is a contact cooldown, not a task due date. Daily task management needs a due date, an assigned owner and an overdue view before it can function as a complete working calendar.
4. **Rehearse a short end-to-end story with teammates.** Open a household, interpret direct and recognized giving, assign an owner, save a useful internal note and find it again. Let a manager assign records to the new Matthew account before demonstrating that account in the existing workspace; it currently has no assignments. Do not fabricate successful contacts or donations just to fill charts.

For real operations later: verified source/consent mappings, shared persistence, live-year scoring, an unattended update schedule and a valid prospective outcome comparison remain deployment work. No additional private data is required to finish and explain the current academic demonstration.

## Automated QA

| Check | Result |
|---|---|
| Analysis QA runner on the saved review CSV | 4 checks, 0 FAIL, 0 WARN; [machine report](review_data_qa.json). The generic date-inference routine emitted a pandas parsing warning, not a data failure; fiscal-year cutoffs were checked separately. |
| Existing automated suite | 56 tests passed |
| JavaScript syntax | `node --check donor_ops_hub/web/giving360.js` passed |
| Running-app HTTP checks | Authentication, CSRF, role scope, read-only analyst, scoped review export, blocked donor-message drafting and retained demo hold passed |
| Source reconciliation | Exactly 1,000 unique households; full direct-giving sum reconciled; first/middle/last records matched saved giving values; bands and owner counts each sum to the same scope |
| History chart | Same 480 complete-history households across displayed years; full-view coverage remains disclosed |

No fresh language-model generation was graded in this review. Prior successful generation proves connectivity, not answer quality. Historical model comparisons were not rerun or treated as a new independent test.

## Analytical checklist

### Question and scope

- [x] Review answers website coherence and readiness, rather than treating visual polish as a new model evaluation.
- [x] Scope remains the chosen 1,000-household synthetic review list; no full-PBS population claim.
- [x] Historical giving through June 30, 2025 is distinguished from current operational activity.
- [x] Direct giving, recognized credit, review priority and contact permission have distinct definitions.

### Sources

- [x] Source lineage: saved donation-value artifacts → scoped workspace service → Giving 360 metrics/interface.
- [x] Historical cutoff is explicit; the date on an operational refresh does not imply fresh historical features.
- [x] Person/household links and review uniqueness use the existing verified pipeline.
- [x] Tests use authorized demo accounts; no raw source files or external donor sources were accessed.
- [x] Synthetic cultivation, limited study population and credit-accounting issues remain documented.

### Calculations

- [x] Aggregation stays at one record per household; no many-person join multiplies giving.
- [x] Unique counts, exclusive giving bands and owner-group counts reconcile.
- [x] Unknown direct amounts remain unknown; missing history is excluded from the balanced comparison.
- [x] Date-only contact checks use the local date; timestamped audit events use the existing UTC convention. No new daily conversion metric was introduced.
- [x] Empty views give zero counts and undefined rates rather than division errors.
- [x] Percentages use the selected authorized household denominator.
- [x] First, middle and last records spot-checked against saved review amounts.

### Statistical interpretation

- [x] Counts describe the selected roster, not an estimate about all PBS donors.
- [x] No new significance test was needed for deterministic operational counts.
- [x] Model uncertainty remains in the analytical reference; no interval is presented as outreach-caused revenue.
- [x] Model comparison/selection remains exploratory; no new independent confirmation or multiple-test claim was made.
- [x] No contacted-versus-holdout causal effect is claimed.
- [x] High-value/concentrated outcomes and the accounting limitation remain reasons to limit business claims, not to hide unfavorable results.

### Findings and communication

- [x] Operational conclusions follow from reconciled fields and running-app checks.
- [x] Revenue and production-readiness conclusions stay within the evidence.
- [x] Unexpected zero-direct high-priority records and negative recognized change are surfaced.
- [x] Limitations are explicit and paired with next actions.
- [x] Charts distinguish current snapshot, balanced historical cohort and current assignments.
- [x] Labels and money/percentage formats are consistent; no capacity alternative was added.
- [x] New messages use staff language; source-level technical details remain in documentation.
- [x] Product names/accounts are deliberate team-demo labels; no invented PBS staff identity is implied.

## Sign-off

- [x] **Approved with caveats for synthetic demonstration and team review.**
- [ ] Approved for real donor operations or proven fundraising impact.

Reviewer record: Codex automated/code/UI review, November 22, 2026. A fundraiser or project teammate should perform the remaining human acceptance rehearsal.
# Household member visibility — November 24, 2026

The current roster has 134 households with multiple linked people. List/header
badges and individual member cards now expose those links without duplicating
household rows or changing the saved ranking. Verified, score-date-safe prepared
person giving distinguishes direct donors from credited-only or unknown history.
Person-specific notes use validated household membership and remain part of the
shared activity log; household restrictions and cooldowns remain in force.

Validation: 68 unit tests passed; JavaScript syntax and Python compilation passed;
the existing HTTP authentication/scope/filter checks passed. A separate clean
extracted package was launched with standard-library Python, and Chrome checks
confirmed two donor cards, second-member note selection, save and persistence
after reload. Test notes were saved only in the disposable package copy. The
working roster's assignments, preferences and notes were preserved. The team ZIP
was rebuilt from a fresh demo database and checked against runtime source files.

Individual phone/email details and verified individual contact preferences are
still absent. A linked member is not automatically an authorized alternate contact.

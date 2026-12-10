# Staff outreach workspace specification

**Owner:** Capstone product team; proposed operational owner: PBS fundraising manager.
**Status:** Implemented synthetic MVP; staff acceptance and browser visual review pending.

## Purpose and audience

This dashboard answers “What should I work on next?” for nontechnical fundraising
staff who review and manage household outreach. Staff use it daily. Managers
review assignments and workload; analysts inspect research in separate tools.
The policy remains one ranked list of 1,000 households. UI changes do not retrain
models, change priority order, enroll contacts or lift the demo outreach hold.

## Metric hierarchy

| Metric | Definition | Source | Refresh |
|---|---|---|---|
| My households / Households in review | Number of role-accessible selected households | Current ranked list + owner scope | Page load, manual refresh, after saves |
| Follow-ups | Status follow-up needed or meeting scheduled | Household operational status | Same |
| Ready for outreach | Authoritative domain eligibility, including global contact hold | Domain service | Same; rechecked on action |
| Unassigned (managers) | Selected households without an owner | Household assignment | Same |
| Needs contact details (staff) | Permission/preference missing among active households without opt-out/DNC | Preferences | Same |
| Activity this week | Household has a note/outcome activity timestamp in last seven days | Last recorded activity | Same |

Activity is not a count of calls or conversations. Workload bars show each
household's latest recorded status. No fabricated activity, conversion, revenue,
or savings is displayed.

## Screens and interactions

**Today:** four work counters, five highest-priority review households, a simple
status breakdown and recent recorded activity. Counters/status bars open matching
lists. No model charts or financial forecasts.

**Households:** search, owner filter (managers), status, minimum direct giving and
sort order. One row per household. Row content: priority, household, annual direct
giving, owner where useful, status, next step and last activity. No list-size or
model selector. The fixed policy is managed outside the daily interface.

**Follow-ups:** only follow-up-needed and meeting-booked households. It does not
invent due dates. Contact cooldowns are shown as pause dates, not meeting dates.

**Household:** historical direct giving and other credited giving separated;
credited giving history; brief review context; notes/outcomes; owner/preferences;
people in a collapsed section. Missing phone/email data is stated. Notes and
preference forms stay visible according to role. Contact outcomes are unavailable
while blocked. Opt-out, DNC and pauses are never hidden for simplification.

**Team (managers):** owner workloads, unassigned households, follow-ups, readiness
and recent activity. Open an owner’s list, then assign from the household record.

**Manager tools (collapsed):** prepared CSV uploads and readable activity log.
**Administrator/analyst reference tools:** model comparisons, system run history,
archived experiments. These are separate from ordinary fundraiser navigation.

## Data and permissions

`GET /api/workspace` supplies only role-scoped daily fields and contact blockers.
The default browser load requests workspace and staff data; research data is
loaded on demand. Fundraisers receive their assigned records only; managers and
analysts retain their existing roles. Mutations and eligibility are checked on
the server. UI hiding is not used as a substitute for authorization.

Annual giving remains frozen at the historical score date, with fiscal year
shown. Imported gifts appear separately. Credited amounts include gifts attributed
through another source; they are not labeled as direct payments. No model score
is presented as a donation probability or household revenue forecast.

All records remain labeled synthetic/demo. Phone numbers and emails are absent
from the demo. Roster assignments/preferences/notes remain persistent; the current
outreach pause is preserved. New data connections and production readiness remain
separate deployment work.

## Acceptance checks

- Daily UI and payload exclude CV metrics, intervals, model specifications and
  source manifests.
- Today and lists are consistent with role scope; filters and follow-up membership
  use the same underlying records.
- Contact blockers override work status; unknown direct giving is not substituted
  with credited totals.
- Notes/preferences use existing protected APIs; analyst controls are read-only;
  unescaped donor text cannot inject markup.
- No real outreach, list-policy change or model refresh occurs during the redesign.
- Automated payload, filter, role, rendering and safe-note checks pass.
- Browser visual acceptance is pending because native browser control is unavailable.

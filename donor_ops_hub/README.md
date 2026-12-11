# PBS Giving 360 / Donor Operations Hub

**Created by Bogdan Shalimov as part of our team capstone with Chance Hansen, Anna Reimers and Matthew Lebrecht.** Bogdan designed and built the dashboard as the sole student developer, with Codex assistance. His teammates reviewed and approved it. The shared analysis remains team work.

The December 2 color update applies the PBS Utah/PBS blue-and-white palette to
the landing page, staff workspace, charts and classic views. The shared palette
reference is [pbs_utah_brand.json](../pbs_utah_brand.json); see the
[brand update](../Presentation/BRAND_UPDATE.md). This is a visual update only.

The default web app is now **PBS Giving 360**, inspired by the Layton Safety 360
project: a landing page, Giving Pulse, Priority Actions, Giving Insights,
household records and Team coordination. The earlier staff workspace remains at
`/classic`, with its existing reference tools and workflow.

Giving 360 adds computed, filtered business metrics and **Ask Giving 360**, a
local assistant for weekly briefs, scoped questions, household context and editable
internal review plans. The saved ranking and contact guards are reused. A modern
browser and Python 3.10+ run the app; no frontend build or external model key is
required. See [the product and metric specification](GIVING_360_SPEC.md).

The [website readiness review](WEBSITE_REVIEW.md) records the latest checks,
small usability fixes and remaining priorities. Global filters now survive a
reload; household updates include pause/exclude/return-to-review choices. The
current app supports a synthetic demonstration; dated follow-up scheduling and
stronger assistant answers remain product work.

## Giving 360 quick start

From a fresh clone, run `python3 start_dashboard.py` at the project root. This uses the bundled clean synthetic release without raw data or analysis dependencies. State is saved under ignored `.demo/`, separately from the full-source workspace.

The ready-to-run release is
[`PBS_Giving_360_Team.zip`](../deliverables/PBS_Giving_360_Team.zip).
Extract it, run the Mac/Windows launcher, and sign in as `bogdan` with
`Demo-Only-2026!`. Each extraction has an independent local database. Existing
notes are preserved on restart; they do not sync between teammates.

From the full project, start with `python3 donor_ops_hub/server.py --port 8522`
after the existing synthetic roster has been seeded. The home page opens at
`http://127.0.0.1:8522`. The original startup instructions below also work.

The assistant uses an installed local Ollama model at `127.0.0.1:11434`.
Default model: `llama3.2:latest`. `PBS_AI_MODEL` selects another installed model;
`PBS_AI_ENABLED=0` disables generation. Without a running model, a clearly labeled
rules-based evidence brief is returned. The package downloads no model and never
sends donor data to an external AI provider. Local model generation was exercised
on this machine; teammates need their own local Ollama installation for generation.

Only authorized filtered aggregates or structured facts for one authorized
household go to the model. Staff notes and raw source files are excluded.
Numerical facts appear in computed cards; generated prose containing digits,
money/percentage symbols or URLs is rejected and replaced with a labeled rules
brief. This limits numerical fabrication; qualitative text still needs review.
Donor-message drafting checks contact permission before calling the model.
Demo workflow actions are enabled. Donor-message drafting still requires the
household contact checks to pass; internal preparation and note saving remain available. No AI task sends outreach or changes household settings.

Primary metrics: unique households, historical direct giving with amount coverage,
ownership coverage, permission gaps and outreach readiness. Supporting charts show
direct-giving bands, recognized giving for the **same complete-history cohort**
across displayed fiscal years, current owner workload and contact restrictions.
The historical chart discloses the complete-cohort denominator and full-view
per-year coverage. New donations stay separate from frozen historical features.
There are no invented campaign conversions or causal revenue estimates.

## Giving 360 verification

```sh
python3 -m unittest discover -s donor_ops_hub -p 'test_*.py' -v
node --check donor_ops_hub/web/giving360.js
python3 donor_ops_hub/verify_giving360.py --url http://127.0.0.1:8522 --ai
```

The HTTP check is intended for a clean extracted demo. It tests authentication,
CSRF, role scope, aggregates, scoped review downloads, blocked donor messages and
optional actual local generation. It does not change household records. Export
and assistant requests create audit events. New source modules are `giving360.py`
(metric/filter/export service), `assistant.py` (local-only drafting), and
`web/giving360.html` / `.css` / `.js` (interface). The existing SQLite data model
and domain service remain shared with `/classic`.

Current policy: **one ranked review list of 1,000 households**, prioritized for
**net hard-credit dollar growth**. Rank guides review order. The chosen capacity
is not proof of an optimal contact budget or permission to contact every record.
All records, cultivation fields and results are synthetic.

## Multiple people in one household

Multi-person households show a **linked people** badge in the list and individual
member cards in the household record. Cards distinguish recorded direct donors
from credited-only or unconfirmed giving. Historical direct giving stays separate
from later imported gifts. Linking a spouse never creates donor status or
individual contact permission.

Use **Add a note about this person** to select a member in **Person discussed**.
Saved notes/outcomes retain that person in the shared household history.
Ownership, contact restrictions and cooldowns remain household-wide. Before
approaching a different member, verify that person's preferences in approved
records. The demo has no real phones, emails or verified individual consent and
does not send outreach.

The `member_giving` snapshot comes from the already analyzed
`outputs/modeling_v1/recognized_giving_person_fy.csv`, verified against its hash
in the selected analysis manifest. Only fiscal years through the scoring cutoff
are included. `python3 donor_ops_hub/seed.py` refreshes this evidence and preserves
staff notes, assignments and preferences; it does not refit the model. The team
package includes only selected members' summarized evidence in its fresh
synthetic database, not the underlying person ledger or local staff work.

## Start locally

From the Capstone directory:

```sh
python3 -m pip install -r donor_ops_hub/requirements.txt
quarto render group_modeling.qmd
python3 donor_ops_hub/seed.py
python3 donor_ops_hub/server.py --port 8510
```

Open http://127.0.0.1:8510. The current app uses the Python HTTP server, SQLite
and local JavaScript/SVG. It needs no external chart service or Node build.
The earlier Streamlit files are historical prototypes.

Project-team demo accounts: `bogdan` (Bogdan Shalimov, manager),
`chance` (Chance Hansen), `anna` (Anna Reimers), `matthew` (Matthew Lebrecht).
The latter three are example fundraisers. Support accounts: `admin`, `analyst`.
Earlier logins `manager`, `avery`, `jordan` remain compatible; internal IDs stay
stable so existing assignments and activity ownership are preserved. These are
project-team demonstration roles, not names drawn from PBS donor data.
Password: **Demo-Only-2026!**. These accounts are for synthetic local use only.
Administrators manage rules; managers assign and review; fundraisers access only
their assigned households; analysts are read-only.

## Earlier staff workspace (`/classic`)

The earlier interface opens on **Today**, designed for nontechnical fundraising staff.

- **Today:** next households to review, follow-ups, readiness checks, workload
  and recent recorded activity.
- **Households:** one priority list, with search, owner/status/giving filters,
  and direct annual giving clearly labeled by fiscal year.
- **Follow-ups:** households marked for follow-up or a meeting.
- **Household record:** direct and other credited giving, giving history,
  plain-language review context, people, notes, outcomes, owner and preferences.
- **Team** (managers): assignments, unassigned households and workload.

**Manager tools** is collapsed by default and contains uploads and a readable
team activity log. Analysis reference, system history and archived experiments
are available to administrators/analysts separately. They are not everyday
fundraiser navigation. Model names, scores, CV results, uncertainty intervals,
source paths and capacity controls are absent from staff screens.

The default page loads only `/api/workspace` and `/api/staff`. Research artifacts
load only when an authorized reference view is opened. The daily API returns
scoped operational records without model specifications or evaluation tables.

Contact actions still respect existing eligibility checks. The global demo pause is removed. Staff can add notes, change preferences and
review assignments without activating an experiment. New contact
outcomes stay disabled while contact is blocked; restrictions are rechecked on
the server. Gift-reported status is an outcome note, not a payment entry.

Phone numbers and emails are not included in the demo records. Historical direct
giving is separate from other credited giving, and neither is shown as a forecast.
The scoring policy and 1,000-household review list are unchanged by this UI update.

## Share the dashboard with teammates

The current Giving 360 release is `deliverables/PBS_Giving_360_Team.zip`.
It contains the current dashboard and computed snapshot plus a newly initialized
synthetic database. Raw data, training notebooks, local notes, saved preferences,
private passwords and experiment records are not copied from this computer.

Teammates extract the full ZIP and open the Mac/Windows launcher, or run
`python3 start_dashboard.py` in the extracted folder. Python 3.10+ is the only
requirement; no pip/modeling setup is needed. `START_HERE.md` includes demo logins
and saving instructions. Each copy is local and independent, with its own notes.

To build a new release from the full project:

```sh
python3 donor_ops_hub/package_dashboard.py --output deliverables/new-dashboard-release.zip
```

The builder refuses to overwrite an existing release. The portable launcher
checks artifact hashes, preserves an existing local workspace, and opens a free
localhost port. Verify an extracted release with `python3 -S start_dashboard.py
--check`. The delivered package was extracted and tested without site packages,
including authenticated role checks and saved-note persistence.

## Model and findings

`review_policy.py` defines the shared capacity and policy version.
`donation_value_modeling.py` compares six fixed primary policies and two clearly
labeled post-comparison accounting sensitivities. Selection uses mean observed
signed hard-credit change across expanding-window score FY2022–FY2024 folds.
Declines and lapses are included. Known FY2025→FY2026 outcomes are stress evidence,
not an untouched test. Repeated households are bootstrapped jointly across folds;
fits remain fixed and training/selection uncertainty is excluded.

The selected model is **Net hard-credit growth**. Its observed cross-validation
hard-credit growth is about **$34,300**, versus **$10,394** for the any-increase
ranking. Its recognized giving change is about **−$14,044**. Credit mix is a
material caveat, prominently shown in the app and report. Positive-payment hard
credit is a proxy, not audited net receipts; refunds and contact costs are absent.
These are not estimates of revenue caused by contacting donors.

Current sources and deliverables:

- `group_modeling.qmd` / `.html`: primary executable report with visible code.
- `donation_value_analysis.qmd`: alternate report entry point using the same shared body.
- `_donation_value_body.qmd`: shared report sections, tables and figures.
- `outputs/donation_value/FINDINGS.md`: computed current findings.
- `outputs/donation_value/household_review_list.csv`: exactly 1,000 unique
  score-date-safe review records; not an approved outreach export.
- `Presentation/visuals/pres_pbs_utah.pdf`: final 15-slide presentation used by the team.

Original individual notebooks remain in `Individual modeling/`. Their earlier targets and conclusions are research history; the selected group model and final PDF define the current deliverable.

## Shared data and roster

The current model reuses the existing audited annual giving and score-date-safe
feature builder. Scope is households represented by the original active
$1–$1,199 person panel; all linked members' giving is summed. It does not cover
the full PBS donor universe. IDs and future outcomes are not predictors.

`seed.py` verifies current artifacts and synchronizes all selected demo households
and available connected-person links. It preserves existing staff accounts,
assignments, notes and preferences. New records have unknown consent, channel
`none`, and no assignment. Conflicting person-to-household links are rejected
before writes. Existing databases are backed up before the roster migration.
Repeated seeds with unchanged artifacts preserve the current roster.

The historical cutoff is June 30, 2025. Financial charts and features remain
frozen at that date. Later CSV gifts stay in the operational ledger and can
trigger flags and cooldowns; they are not silently added to historical features.

## CSV contracts

Imports accept UTF-8 CSVs up to 50,000 rows / 8 MB. Any invalid row rolls back the
request. Templates are downloadable in the app. Only synthetic files belong in
this local demo.

```csv
payment_id,person_id,date,amount,kind,recurring
```

Payments need a linked person, positive finite amount, nonfuture date, kind
`hard`/`soft`, recurring `0`/`1`, and stable payment ID. Conflicting IDs fail;
identical events are skipped. The demo's conservative person/date/amount/kind
signature can collapse distinct equal gifts; real adapters need authoritative
transaction/credit keys and confirmed recognition rules.

```csv
activity_id,household_id,date,outcome,note
```

Activity outcomes: note, contacted, meeting scheduled, declined, donated,
follow-up needed, paused, excluded, ready. A donated outcome is not a payment;
import its gift separately. Historical or current contact restrictions apply.

```csv
household_id,consent,opt_out,dnc,channel
```

Flags are `0`/`1`; channels are phone, email, mail, none. Unknown consent, opt-out,
DNC and channel none suppress contact. Households are the outreach unit.

## Refresh and review policy

```sh
python3 donor_ops_hub/jobs.py weekly --inbox /absolute/path/to/synthetic-inbox
python3 donor_ops_hub/jobs.py monthly
```

Weekly imports apply payments, preferences, activity, donation/contact cooldowns
and major-gift/recurring-signup flags. Monthly processing records the verified
current review policy and preserves unchanged ranking artifacts. No unattended
OS scheduler is installed. A live fiscal-year feature adapter is still required
before weekly data can feed a fresh real-world scoring cycle.

Annual model review should follow completed fiscal-year outcomes. The legacy
tier-model annual command is blocked under the current policy so it cannot
silently retrain the superseded objective. Regenerate the historical comparison
with `quarto render group_modeling.qmd`; a configurable live-year trainer remains
future deployment work.

The capacity decision is recorded as chosen. The previous experiment is archived.
Replacement experiment enrollment remains held for protocol review. Demo contact
workflow actions and eligible exports follow the household consent, opt-out,
exclusion, holdout and cooldown checks. Review CSV generation
is separate from contact eligibility. No email or SMS sending is connected.

## Architecture and security

Browser: `web/index.html`, `app.js`, `workspace.js` / `.css` and local styles.
Analytical reference helpers remain in `analytics.js` and `donation-value.js`. Server: `server.py`. Domain/SQLite: `store.py`. Verified analysis readers:
`analytics.py` and `donation_value_bridge.py`. `workspace.py` supplies the minimal
daily staff API. Main data tables cover users,
households, people, gifts, activities, runs, memberships, experiments, arms,
settings and audit events. Legacy memberships stay in the audit database.

The server binds to localhost. It uses salted PBKDF2 passwords, HttpOnly
SameSite cookies, CSRF verification, role checks, server-side fundraiser row
scoping, transactional writes and audit logging. Ranking hashes are checked.
Sessions are in memory and reset on restart. This is not production hosting.
Real use needs PBS-approved identity, HTTPS, managed hosting/database, encrypted
storage/backups, retention controls, monitoring and recovery testing.

## Verify

```sh
python3 -m unittest test_giving_growth test_donation_value
python3 -m unittest discover -s donor_ops_hub -p 'test_*.py'
node donor_ops_hub/verify_workspace_js.cjs
node donor_ops_hub/verify_analytics_js.cjs
python3 donor_ops_hub/verify_http.py  # running server required
```

Tests cover ranking targets and timing, signed dollar changes, credit types,
fixed policy, artifact integrity, roles, transactional imports, duplicates,
household links, roster migration, consent, cooldowns and archived experiment
behavior. Script checks use a DOM double, not a rendered browser. Manual browser acceptance should accompany any real deployment.

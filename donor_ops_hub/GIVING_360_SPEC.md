# PBS Giving 360

This workspace helps fundraising staff decide which households to review next, understand their giving context, and coordinate a permitted next action.

## Architecture and delivery

Reuse the existing localhost Python HTTP server, SQLite domain services, authenticated sessions, CSRF checks, audit history and score-date-safe saved ranking. Add a dependency-free HTML/CSS/JavaScript front end at `/`; preserve the earlier workspace at `/classic`. Add an aggregate service over the role-scoped household workspace and a separate local-only assistant service. Do not refit models or change the chosen 1,000-household policy.

Build in three phases: (1) computed metric/filter service and guardrail tests, (2) Layton-style landing, pulse, actions, insights, household and team screens, (3) local assistant, end-to-end checks, portable package and documentation. No new third-party runtime dependencies are required. Generative features optionally use an already installed Ollama model at `127.0.0.1:11434`; deterministic evidence briefs remain usable when it is absent.

## People and screens

- Fundraiser, daily: review assigned households, prepare a conversation, leave context. Main screens are Giving Pulse, Priority Actions and Households.
- Manager, daily/weekly: coordinate ownership, review permission gaps, interpret historical giving. Also has Team and prepared CSV imports.
- Analyst, periodically: read-only household and aggregate review. No notes, preferences or assignments can be saved.
- Administrator: manager capabilities plus the existing system settings and analysis reference through the classic tools.

Navigation: Home → Giving Pulse → Priority Actions / Giving Insights / Households → household record. An assistant drawer supports scoped questions, weekly briefs, household briefs and internal review plans. Assistant drafts never send outreach or modify rank, consent, assignment or status.

## Data model

Keep existing users, households, people, gifts, activities, runs, memberships, settings and audits. There is no new donor table or duplicated ranking. Historical giving comes from the verified saved household features/history through June 30, 2025; recent imported payments stay in the separate operational ledger. Generated text is transient until a permitted user explicitly saves an edited internal note via the existing activity endpoint.

## Metric contract

All metrics below apply to the same server-filtered, role-scoped set of unique current-review households. An empty set gives count zero and undefined percentages, never a fabricated conversion rate.

| Metric | Definition | Refresh / interpretation |
|---|---|---|
| Households in view | Distinct household records after filters | Every request; maximum 1,000 across the team |
| Annual direct giving | Sum of known `current_hard` in scope | Historical score-date proxy; not a forecast or audited receipts; show known-amount coverage |
| Ownership coverage | Assigned households / households in scope | Current operations; its complement is unassigned workload |
| Permission gaps | Household missing consent or preferred channel | Current operations; excludes any inference of consent from gifts |
| Ready for outreach | Existing domain `can_contact` true / households in scope | Current operations; household consent, preference, status, holdout and cooldown checks apply |
| Follow-ups | Status follow-up needed or meeting scheduled | Current operations; a note is not a contact or conversion |
| Recurring households | Saved score-date recurring flag count / households in scope | Historical indicator, not verified current subscription status |
| Former-major households | Saved former-major tag count | Historical context; overlapping tag, not a separate quota |
| Direct-giving mix | Counts in $0–<$50, $50–<$150, $150–<$300, $300–<$600, $600+, unknown | Historical annual direct giving; mutually exclusive bands |
| Recognized giving over time | Sum by fiscal year for the subset with observed history in every displayed year | Historical attributed credit, not cash; disclose complete-cohort size and full-view per-year coverage; no missing-value imputation |
| Workload by owner | Current household counts by assigned owner, with unassigned separate | Assigned records only for fundraiser role |
| Preference restrictions | Counts with opt-out/DNC, missing permission/channel, or a current cooldown | Overlapping reasons; never sum into a total |

Hero cards use at most four metrics per screen; charts and details carry the remaining context. All giving visuals have a finding headline, direct labels and a source/denominator note. Navy/blue is the PBS workspace accent, teal marks the focal series, amber marks review needs; labels and position carry meaning as well as color.

## Filters and interaction

Household rows and headers show a linked-person count when there is more than one
member. Individual member cards show confirmed direct-gift evidence, score-year
direct giving, total direct giving in saved history, and the latest direct-giving
fiscal year. Soft credit alone is labeled credited giving, not proof of a direct
donor; missing history remains unknown. Primary record is not a preferred-contact
designation. Names are demo labels; no real contact details or verified individual
permissions are supplied.

Staff can select a member when saving a note or outcome. The selection is checked
against the authorized household and appears in its shared activity history.
Ownership, exclusions, consent, holdouts and cooldowns stay at household level;
choosing another member does not bypass them. Staff must verify a different
member's own permission and preferred channel before a later outreach attempt.
No automatic alternate-contact sequence or sending is implemented.

Owner, annual direct-giving band and household status are global filters. The household table also supports search, rank/direct-giving/recent-activity sorting, and former-major/recurring tags. The backend validates filter values, recalculates aggregates on exactly the returned set and returns the selected scope. Table drill-down retains the filters; an empty state offers reset. Rankings remain stable unless the underlying verified artifact changes.

## Assistant boundaries

The assistant receives only the requester's authorized, filtered aggregates or one authorized current-review household. No raw source files, passwords, phone/email fields, hidden households, future outcomes or free-text staff notes are sent. Only a local loopback Ollama endpoint is supported. Structured evidence cards contain authoritative numerical facts; generated narrative is instructed to avoid numerical claims and is rejected in favor of a labeled rules brief if it invents numerical text. Human review remains necessary for qualitative language.

Assistant requests are rate/concurrency limited. Audit only task, provider, household target when applicable and scoped record count, not questions or generated prose. Household contact restrictions block donor-message generation before a model call; internal review plans remain available. A missing/unresponsive model returns an explicitly labeled rules-based brief, never fake AI. No contact API is invoked by assistant code.

## Success and verification

Success is a staff member finding a household, understanding direct versus credited giving, saving a useful internal note, and seeing the same update after reload. Managers can assign without bypassing restrictions. Test scope/privacy, metric denominators, filter validation, unknown values, opt-outs, fallbacks and local-model output validation. Check HTTP authentication and CSRF, actual local generation, desktop/mobile layout where available, and a clean portable package. No causal revenue or conversion KPI is presented without a valid experiment.

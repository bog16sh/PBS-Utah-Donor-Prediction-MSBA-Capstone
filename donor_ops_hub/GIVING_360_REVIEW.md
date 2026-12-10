# Giving 360 delivery checks

**Later update:** The project owner removed the global synthetic-demo outreach pause. The current app uses individual household contact checks; it no longer shows the repeated pause banner. Subsequent tests cover consent, opt-outs/DNC, exclusions, cooldowns and holdouts with the demo workflow enabled. Earlier hold-related observations below are historical.

Reviewed November 22, 2026. The Layton reference informed the landing → pulse → actions → insights → record-review pattern. Its rule-based briefs were adapted to household workflows; PBS additionally has an optional real local language-model service.

## Verified

- **56 automated tests passed**, including 16 Giving 360 tests for metric denominators, unknown direct amounts, complete-history cohorts, owner filters, role boundaries, review exports and search, blocked donor messages, read-only analysts, AI context privacy, numerical-output rejection and honest offline fallback.
- JavaScript syntax check passed for `web/giving360.js`.
- The authenticated HTTP check passed against an extracted synthetic release: anonymous API access denied, missing-CSRF writes denied, managers see the full review list, fundraisers receive only assigned records, other households cannot be sent to the assistant, analyst mutations are denied, and review CSVs retain scope and contact restrictions.
- **Actual local generation succeeded** with the installed `llama3.2:latest` model through Ollama. Both the browser and HTTP checks returned `mode: local_ai`; these were not simulated model responses.
- Native Chrome walkthrough: landing, sign-in, Giving Pulse, Giving Insights, household table/detail, persisted staff note, AI review-plan generation, editing and explicit note saving, and manager owner selection/save. Contact and donor-message controls remained blocked. The tests used an independent extracted demo database, not the project's working notes.
- Desktop and 400-pixel responsive layouts were visually inspected. Responsive navigation scrolls horizontally; cards and filters reflow. The browser console showed the expected unauthenticated `/api/me` rejection, with no JavaScript exception during the walkthrough.
- The history chart was corrected during review to compare the **same observed households** across every displayed fiscal year. In the clean full roster that is 480 households; per-year full-roster coverage is disclosed alongside the chart. The source records and models were not changed.
- Portable ZIP integrity, artifact hashes and runtime source equality were checked. Its database has exactly 1,000 households, zero staff notes, zero imported payments, zero experiment arms and unknown contact consent. Sender/rehearsal notes are not included.

## Files and runtime

`giving360.py`: filtered business metrics, complete-history aggregate, workflow checks and scoped review download.

`assistant.py`: loopback-only Ollama requests, explicitly disabled proxy routing, role/household scope checks, concurrency/rate limits, a labeled deterministic fallback, and audit events without prompt/output text. Generated prose is not a factual authority; computed evidence cards carry numerical facts.

`web/giving360.html`, `.css`, `.js`: new default interface. `/classic` retains the earlier workspace and reference tools. Existing domain checks are shared, not duplicated in the browser.

`verify_giving360.py`: reusable running-app check; use a clean extracted demo and `--ai` to exercise an installed local model. The check creates export/assistant audit events but does not alter household records.

## Deployment boundary

This remains a local synthetic demonstration. Team copies do not synchronize. Real CSV mapping, confirmed recognition rules and consent, shared hosting, unattended scheduling, live-year scoring and prospective outreach measurement remain deployment work. The app neither sends messages nor estimates causal donation lift. Teammates without Ollama can use the app and clearly labeled rules briefs; generative features require their own installed local model.

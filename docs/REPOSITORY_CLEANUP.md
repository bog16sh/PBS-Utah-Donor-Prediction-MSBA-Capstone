> Current portfolio update: the owner confirmed instructor permission for synthetic data. The team version and selected synthetic outputs/demo are retained; Bogdan’s individual notebook is added alongside them. See [data policy](DATA_POLICY.md).

# Repository cleanup - December 9, 2026

The final selected presentation is `Presentation/visuals/pres_pbs_utah.pdf`. Cleanup preserves its exact SHA-256, the current model code and output files, and the pre-existing full-project staff database.

## Changes

- Removed the unused December 7 presentation revision, alternative HTML/green decks, old dashboard ZIP, build previews and obsolete runtime/archive copies from the working project. A recoverable backup was kept outside the repository.
- Retained the final PDF, corresponding PNG/SVG assets, original individual notebooks, group analysis, EDA, current findings and the reviewed synthetic demo ZIP.
- Organized business briefs/reference documents under `docs/reference/`.
- Added root documentation, pinned core analysis dependencies, a standard-library demo launcher, Git ignore rules, source-data hashes/check/download tooling, repository checks and a GitHub Actions workflow.
- Aligned README links and speaking-note page numbers with the selected presentation. The three-minute demo plan remains available independently of the discarded revised deck.
- Updated presentation rebuild tooling to work without discarded decks. A separately rebuilt preview matched all 15 selected PDF pages' extracted text; the selected PDF was not replaced.

## Files excluded from Git

Original source datasets, large prepared person-level tables, local staff databases and backups, imports, Python/Quarto caches and the oversized sponsor source PowerPoint stay local. The included demo ZIP contains a fresh synthetic seed with no local activities, imported gifts or experiment assignments. Its public demo password is intentional.

## Validation

- 19 core modeling/forecast tests and 68 dashboard tests passed, both in the working project and an isolated copy containing only the publishable files.
- Frontend script checks passed.
- A clean copy launched without site packages or raw datasets; authenticated HTTP checks passed for 1,000 households, CSRF, role scoping, exports and contact restrictions.
- All nine source-table hashes matched the analyzed local version; no source dataset was downloaded or edited.
- Repository checks passed for file sizes, credential patterns, local Markdown links, final-PDF integrity and clean demo contents.

These checks prepare the files for review and commit. They do not publish a GitHub repository, certify production deployment or change the analytical conclusions. No model was retrained, no real outreach was sent and the existing staff workspace was not reset.

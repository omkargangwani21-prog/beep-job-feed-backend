# Beep backend working notes

Assessment commit [`650c098`](https://github.com/omkargangwani21-prog/beep-job-feed-backend/commit/650c0981e4342bb258137856ae69f610985fc423) · 325 fictional listings in `data/jobs.json`

## Baseline and fixes

Read `ISSUE.md` and ran `python -m pytest -q` on the starter. All three supplied tests failed.

| Check | Starter result | Change in `jobfeed/feed.py` |
| --- | --- | --- |
| `test_city_aliases_ignore_case` | `Bangalore` stayed `Bangalore`. | Normalize case and whitespace before looking up the alias. |
| `test_min_years_takes_the_lowest_number` | `0-2 yrs` returned 2. | Use the minimum. Both `0-2 yrs` and `1-3 years` qualify under the 0-or-1-year fresher rule. |
| `test_dedupe_ignores_case_and_tracking_params` | Both copies survived. | Compare normalized company, title, and city. Keep the first row and its original URL. |

The starter deduplicated before checking experience. I kept that order, so the first listing determines eligibility when otherwise matching rows disagree on experience.

## Search experiments

| Check | Observed result |
| --- | --- |
| `search(jobs)` | 164 listings after deduplication and fresher filtering, newest first. |
| `search(jobs, fresher_only=False)` | 231 listings after deduplication. |
| `search(jobs, city="Pune", role_contains="analyst")` | One match, `J156`, Data Analyst at Acme Labs, `0-2 yrs`, posted 2026-11-13. |
| `search(jobs, role_contains="astronaut")` | Empty list. |

`jobfeed/api.py` maps `city` and `q` to the search function and loads the bundled data using a path relative to the source file.

## Verification and limits

- The supplied tests passed after the fixes and again when preparing these notes. The test directory matches the starter commit.
- Windows blocked the localhost connection during implementation. In-process HTTP checks returned `200` for the example query and `200` with `[]` for the no-match query.
- The deployed [Pune analyst query](https://beep-job-feed-backend-nine.vercel.app/jobs?city=Pune&q=analyst) was verified after publishing and returned `200` with `J156`. Vercel was deployed from source, so future GitHub changes require a separate deployment.

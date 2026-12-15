# Council Dashboard Summary

## Current daily source from November 5 2026

CAC and Unit-Level Detail use Ranger’s receipt-verified `CAC_Dashboard_Working_Copy.xlsx`. Its native refresh, 23 independent checks, closed ownership, exact workbook/source hashes and ten same-day source dates must pass before capture. Metrics, training and renewal detail share that captured generation. Unmatched renewal keys remain unassigned; coverage is reported separately. OneDrive remains authorized for CST7 only. Earlier dated workbook/scorecard examples below describe the previous acquisition path.


Static web dashboard for Capitol Area Council summary metrics, monday.com operating snapshots, CST comparison data, and source workbook links.

The GitHub Pages entry point is `index.html`.

The masthead master filter (`Council / Packs / Troops / Crews / Ships / Posts`) persists across the main dashboard and linked detail pages. Program views use direct unit-type fields where available, parse standardized unit names for renewal rows, and estimate program-specific TAY from each school's total TAY plus its published grade or age span. Visible cautions explain the equal-allocation assumption, eligibility exceptions, overlapping program populations, and limited school-source coverage above grade 12. Units-Youth history and most CST comparisons remain council-only.

Public URLs:

- Council Dashboard Summary: https://pbsargent.github.io/council-dashboard-summary/
- Commissioner Dashboard portal: https://pbsargent.github.io/council-commissioner-dashboard/

Data sources and calculations are documented in `DASHBOARD_DATA_DICTIONARY.md`.

Technical setup, data acquisition, automation, validation, and rebuild guidance are documented in `IMPLEMENTATION_RUNBOOK.md`.

Freshness timestamps shown in the dashboard are rendered in the viewer browser's local timezone. No-offset Council dashboard timestamps are interpreted as America/Chicago source time before display.

The scheduled daily updater runs from the active working copy at `/Users/petersargent/CACDashboardPlatform/sites/council-dashboard-summary`, orchestrated by `/Users/petersargent/CACDashboardPlatform/tools/daily_build_publish.zsh`. Older checkouts are retained only for reference and must not be used for production edits.

The normal web refresh builds Cub Scout Joins and Scouts BSA Joins from the newest same-day dated CAC-Published-Reports workbooks through `tools/build_join_dashboards.py`. The validated unit-aggregate pair is published in `data/joins-latest.js`.

Global navigation is defined once in `site-navigation.js`. Major navigation selections open focused summary pages: `index.html` (Overview), `comparison.html`, `districts.html`, `membership.html`, `unit-health.html`, `people.html`, and `sources.html`. `pin-status.html` is the PIN Status & Completeness child page under District Performance. `key3-status.html` is the Unit Key 4 Coverage child page under Unit Health & Renewal. Existing operational detail pages remain indented beneath their parent summaries. CAC typography, color tokens, approved logo treatment, topo pattern usage, responsive navigation, and Overview action-path styling are defined in `cac-theme.css`.

Reader help is layered across the panel-level `?` controls, the print-friendly `help.html` dashboard guide, and the deeper source and calculation material linked from `sources.html`. The guide reads current refresh metadata from the published JSON bundles so its freshness label advances with the normal daily data deployment.

The approved Overview navigation contract places Commissioner Portal, Council Comparison, and Council School Atlas under Overview, in that order. Council School Atlas also appears in the Overview action banner and opens in a new tab. The approved People & Readiness navigation contract is: Training, SYT, Pack Camping Readiness, and Troop Camping Readiness. Pack Camping Readiness must remain at `camping-readiness.html`; Troop Camping Readiness must remain at `troop-camping-readiness.html`. Both pages read the daily `dashboard.training_people` data, use the shared `outdoor-readiness.js` Gap / Fragile / Preferred Depth / Unknown model, show all reviewed units, and filter leadership-depth status independently from Hazardous Weather coverage. Unit-Level Detail uses the same shared classification for its Pack/Troop Camping Readiness KPI and Training Readiness row. These behaviors must survive data-only refreshes and all future site publishes.

The scheduled updater runs `tools/validate_site_structure.py` after synchronizing with GitHub and again immediately before publication. The refresh fails closed if a required summary/detail page, discrete route, parent/child hierarchy, page identity, shared branded asset, or cache-versioned navigation/theme reference is missing, or if legacy in-page hash navigation returns.

Membership Intelligence uses the Council dashboard workbook `Units-Youth` tab for councilwide Unit & Youth Trends. The daily updater injects this tab into `dashboard.unit_youth_trends` through `tools/inject_unit_youth_trends.py` after the external workbook builder writes JSON.

The Unit Level Dashboard uses the latest dated Unit Level Metrics workbook, stored as `CAC - Unit Metric Scorecard.xlsx` and captured by `CACDashboardAutomation`. The daily publisher rebuilds `data/unit-level-latest.json` and `data/unit-level-latest.js` through `tools/build_unit_level_dashboard.py` before publishing.

Unit Key 4 Coverage uses the complete tracked-unit population and current registrations from the Training roster. Each `dashboard.unit_key3_statuses` row reports whether the unit has a program-specific Unit Leader, Committee Chair, and third Key 3 position. Either a current COR or CUR satisfies that third position. A registration is current when its expiration is on or after the report date. The page supports the master program filter, Service Area, District, Status, follow-up Focus, and search. Status offers All statuses, Complete, Missing 1, Missing 2, Missing 3, Missing 4, 1 or more expired SYTs, and 1 or more SYTs expiring within 90 days. The two SYT choices evaluate every displayed holder against the viewer's current date, and all Status choices combine with Focus and the other filters. The page summarizes completion by unit type and organizes missing-first detail in collapsible Service Area and District groups. The detail table shows the SYT expiration date beneath each holder instead of the position title. A date due within 90 days is yellow, while an expired date is red, based on the viewer's current date. Public names are reduced to first name plus last initial, and no contact fields are published in this dataset.

BeAScout PIN follow-up uses the main dashboard workbook's `Pin` tab. A matched PIN is `Stale` when more than 12 months have passed since its last update, or its update date is blank or unusable; otherwise its source `Active` or `Inactive` state is retained. The same state appears in every Unit Follow-up metric band and in the first Unit-Level Detail KPI. The Unit Health Funnel combines `Inactive` and `Stale` matched PINs, then divides by all membership-dashboard units in the selected program view. A unit without a matched PIN displays `n/a` and remains in that funnel denominator.

The daily intake downloads the complete dated `Dashboard - CAC.xlsx` OneDrive workbook, so its `Pin` tab is refreshed through the same source path as the rest of the Council snapshot. Before publication, the staged-data validator requires the Council/PIN and Unit-Level bundles to share one report date, rejects an empty PIN population when Unit-Level units exist, and rejects duplicate, extraneous, malformed, or privacy-unsafe PIN rows. Legitimately unmatched units remain supported and display `n/a`.

The District Performance scorecard uses the same classification for `PIN Currency`: matched current `Active` or `Inactive` PIN rows divided by all tracked units in the selected district/program view. `Stale` and unmatched `n/a` units remain in the denominator and do not count as current.

Operational Detail district rows expand to an individual-unit table beneath the selected district. The unit rows inherit the master program filter, sort lowest unit metrics first, summarize health, youth movement, retention, PIN status, commissioner assignment, SYT, and training, and link directly to the selected Unit-Level Detail record. Service Area and district rollups remain compact until opened.

Operational Detail keeps the unit headings visible below the district headings during both outer-panel and inner-unit scrolling, including Safari. Header positions adapt to resizing and wrapped headings without changing the underlying measures.

PIN Status & Completeness separates freshness from field completeness. A matched PIN has `Required PIN Details` only when status, contact name plus at least one contact method (email or phone), meeting location, and meeting details are present. Website, fee, fundraising, and availability fields are not counted. The percentage divides complete matched PINs by all tracked units; unmatched units stay in the denominator. Public `unit_pin_statuses` rows contain the privacy-safe `pin_last_updated` calendar date and Boolean completion flags, never the raw timestamp, contact names, email addresses, phone numbers, or meeting values.

District PIN Detail includes an expandable individual-unit drill-down. Expanded rows respect the master program, Service Area, District, and follow-up focus filters; prioritize unmatched, Stale, Inactive, and incomplete units; show Last Updated between PIN Status and Required PIN Details; expose only privacy-safe status, calendar-date, completion, and missing-category indicators; and link to the selected Unit-Level Detail record.

Expanded PIN unit tables preserve their own sticky headings beneath the district headings during both levels of scrolling, including Safari; status/completeness values must not appear labeled by district-only columns.

Overview includes PIN state in Signals to Watch and links directly to PIN Status & Completeness from Explore. Unit-Level Detail keeps the existing PIN Status KPI. Its Unit Profile shows PIN status and freshness, Last Updated directly beneath that line, overall Required PIN Details, and separate privacy-safe indicators for the status, contact, and meeting completion categories. Last Updated uses the shared privacy-safe calendar date, `Not recorded` for a matched PIN without a usable date, and `n/a` for an unmatched unit. These surfaces reuse the shared `unit_pin_statuses` classification, date, and completion flags rather than recalculating PIN state or exposing private values.

The scheduled Council Summary publisher uses the `CACDashboardAutomation/.venv` Python environment and does not require the Codex application or a Codex-managed runtime to be running.

Both the Council Summary and Commissioner portal deploy daily data as verified
GitHub Pages artifacts. Their repositories retain ordinary linear history for
source changes only. The consolidated platform is their sole production
deployer; force pushes and parentless commits are prohibited.

All person names in public Council Summary and Commissioner portal data are
published as first name plus last initial (for example, `Alex R.`). The
publication sanitizer covers the shared Council snapshot, Unit Level bundles,
and Renewal Board bundle without modifying the private source workbooks.

For manual site-only publishing after HTML/CSS/JS/data edits, use `publish_site_only.zsh` or double-click `Publish Council Dashboard.command`. This path does not rebuild source workbooks.

Service Area filtering and district volunteer leadership are refreshed from the authoritative monday.com `Field Service / Service Areas` board. The run-specific hierarchy is applied during JSON generation and is available alongside District filters across the major dashboard pages; board leadership values, including intentional blanks, override workbook values.


Both workbook and API paths publish full public prospect, renewal, and school rows, including school TAY, Grades, and Scouting District. `tools/validate_monday_snapshot.py` rejects missing detail, count mismatches, duplicate identities, invalid TAY, and a missing/zero council TAY denominator before output replacement. The daily publisher stops on refresh failure and runs the structural validator with `--require-data` before deployment. Run `tools/test_monday_tay.py` for the regression checks.

For a more shareable reader-facing guide, see:

- `docs/Council-Dashboard-Summary-Source-and-Calculation-Guide.docx`
- `docs/Council-Dashboard-Summary-Source-and-Calculation-Guide.pdf`


## Membership Follow-up (2026-10-05)

`membership-followup.html` publishes `dashboard.membership_operations` from the same Dashboard workbook as the Council snapshot. Its Units population retains every source unit (298 on October 5; never a fixed count). Missing Key 3 uses the Units `Missing Key3` Yes/blank flag, matching the workbook Training Dive queue; it is distinct from training-derived Unit Key 4 Coverage. Zero Total Youth means the recorded Units count equals zero, not missing information.

Renewal Prep is scoped to the workbook renewal window or grace period. Units absent from it are not classified as ready. `Fix before Renewal` must reconcile to Youth and all R/S/N role flags. Only unit identities and Boolean issue flags are published; names, member IDs, registration dates, and PIN values are excluded from this feature. All unit renewal cohorts reconcile to the filtered Units population, including unknown dates. Program, Service Area, District, and Search filters combine across all four panels.

The October 31, November 30, and December 31, 2026 expiration cohorts have two months, one month, and zero grace, respectively. All three must renew by December 31, 2026. Unrenewed registrations drop on January 1, 2027. Later expirations have zero grace. Unit charters and individual memberships renew separately. Recruiting YTD compares the same period in both years; year-end comparisons use the December membership population. These councilwide manual trends are not recalculated by district/program filters.

## New-youth joins pages (October 26, 2026)

Cub Scout Joins (`cubs-joins.html`) and Scouts BSA Joins (`scouts-bsa-joins.html`) replace Cub Scout JSN and its event-planning board view. Earlier JSN sections describe the retired page only.

The daily updater selects the newest filename date independently for the Cub Pack and Scout Troop joins workbooks in CAC-Published-Reports, requires a same-day pair, and validates all unit, district, age and coverage totals before atomically writing `data/joins-latest.js`. Missing or invalid latest files block publication; no stale fallback is allowed. Source filenames, report dates and SHA-256 hashes accompany the unit aggregates. No youth names or member IDs are published.

The inclusive period starts September 1, 2026. Counts are distinct New Youth Member IDs per unit, excluding transfers and re-registrations; summing units does not deduplicate people across units. Roster ages are measured at the report date. Zero joins, unavailable ages and coverage-review units are retained. Council rank and tied ranks match the workbook. Blank unit details are unavailable. District, search and unit-view filters apply together to every KPI, district/age bar chart, complete unit table and CSV export. Reset restores the full population.

Run `tools/test_join_dashboards.py`, syntax checks, the site validator with `--require-data`, and the public-name sanitizer before deployment. Verify rendered filters, empty states, scrolling and live data equality. Generated bundles remain in the isolated Pages artifact, outside source commits.


Unit joins now groups every matching unit in collapsible Service Area → District sections. Both headings show filtered unit and new-join totals. Expand all and Collapse all control the hierarchy; district, search or unit-view filters automatically reveal matching units. Collapsing a section does not remove its units from counts or CSV exports. Service-area assignments come from the same-day council snapshot using validated district labels; missing or ambiguous assignments block a new bundle.


The Service Area filter narrows the District choices to that area. Changing areas clears a selected district only when it no longer belongs; All service areas restores every district. Service Area combines with District, search and unit view across all counts, charts, hierarchy totals and CSV exports. Reset filters restores both selectors and the full population.


Adult joins: New adults to unit and Adults new to Scouting (reported) are distinct people per unit, not position counts. New to unit includes transfers/additional unit registrations but excludes known earlier registration in that unit. Reported New to Scouting uses New status and no earlier registration evidence in the supplied council files; it does not prove first-ever national membership. The overlapping adult measures must not be added to one another or to youth counts. Both adult measures appear in KPI cards, service-area/district totals, unit tables and filtered CSV exports. Youth age charts and zero-youth-join filters retain their youth-only scope. Council rank, Unit ID and District are omitted from the displayed unit columns; grouping supplies District. Newest-file selection supports date-only names and generation-time suffixes such as _165231_CDT, always preferring the latest generation and never silently using older valid files.

Joins input selection accepts published Central generation suffixes `_HHMMSS-CT.xlsx` as well as `_HHMMSS_CDT.xlsx` and `_HHMMSS_CST.xlsx`, selecting the latest same-day generation before validating the complete pair.


## Renewal Outreach — October 31, 2026

District Performance → Renewal Outreach uses the daily Movo cohort summary. The existing Google Sheet is captured privately by the platform's `tools/refresh_movo_source.py` using existing authorized Drive credentials, then validated by `tools/build_renewal_outreach.py`. Sheet updated means Drive modification time. Movo checked and Data through come from a hash-bound Tracker daily verification receipt. Require a same-Central-day Movo observation, receipt and platform capture with all five tables matching the raw-observation evidence and Sheet readback, stable metadata across a complete export, valid cohort month-end dates, unique district/cohort identities, reconciled council totals, integer counts, renewal-state partitions, and consistent supplied rates. Failed reads or validation preserve prior publication.

Only aggregate fields are public. No member rows, names, IDs, contacts, credentials, source paths or private receipts belong in public bundles. Cohort/District filter renewal cards, comparisons, adult/youth counts, reasons, history and CSV. Both-cohort outreach follows District only and is labeled accordingly; not reached differs from not yet messaged. Missing age-renewal counts and reason coverage remain unavailable. Rate = renewed / members due; outstanding = due minus renewed, including said no. Zero denominators are undefined. Message timing is not evidence of causal effect. Counts are source-reported aggregates; distinct-person and concurrent-registration treatment cannot be audited from this source. These are renewal measures, not annual retention. No program filter is offered.

Private immutable daily source captures live in the canonical Scout project’s `Evidence/movo-daily-snapshots` directory; the public `data/renewal-outreach-latest.js` contains the latest validated snapshot per source day, up to 90 days. History begins at first capture; no fabricated backfill or interpolation. The renderer checks current America/Chicago date and visibly labels stale data. Generated bundles remain outside Git history. Retain Python/parser and JavaScript/filter tests in daily preflight and the site updater, structural validation, release parity, guide content and navigation cache versions.


## Movo outreach population scope — October 31, 2026 clarification

Movo clarified that its performance dashboard counts members due in a month whom it has messaged, not the full council renewal population. Household-wide contact can include later-month renewals before that month’s dedicated campaign starts. The daily extract also explicitly includes Not yet messaged records: preserve those counts and distinguish them; never label every extract member as contacted. Treat all displayed totals and renewal-rate denominators as the source-reported **Movo outreach extract** population. Do not substitute a council-wide denominator, filter out source rows, recalculate counts, infer campaign activation, or invent council totals to change the wording.

Preserve the prominent scope disclosure before filters/KPIs, explicitly scoped KPI/table/history labels and CSV population column, household explanation, and separate messaging states. Keep the exact full-logo heading, existing filters, field identifiers, source freshness, optional-data states and privacy unchanged. The October 31 statement that December outreach had not started is dated context only, never a hard-coded current campaign status or a fixed future count of 52. Keep the browser asset cache versions, render regressions, structural validator, Dashboard Guide, generated guide, documentation, release parity and installed daily-refresh copies synchronized.


Logo treatment update, October 31, 2026: Peter requested white artwork with a transparent background. The heading uses `assets/movo-logo-white.svg`, preserving the full logomark plus wordmark, original proportions and accessible alt text. Keep `assets/movo-logo.svg` as the original source. This supersedes the earlier original-color/light-background treatment. Daily refresh must preserve the transparent white variant.


## Cohort filtering for all Movo data panels — October 31, 2026

Peter requested Cohort filtering for every data panel. This supersedes the earlier rule that outreach remains fixed to both cohorts. Cohort and District now apply to outreach messaging cards and district rows as well as renewal progress, reasons, history and CSV. For a selected cohort with All districts, messaging cards use the source’s cohort total; never distribute that total across districts. Show district/cohort messaging counts only where explicitly supplied. Not yet messaged is due minus messaged within that same scope when both counts exist.

The source’s before/after message timing has no cohort breakdown. For a single cohort show Unavailable, never leave combined timing visible, apportion it, or infer campaign activation. Both cohorts restores original combined outreach/timing values. Missing messaging/reply breakdowns and empty selections stay unavailable rather than being replaced with combined or partial totals. Preserve the Movo-extract population disclosure, unchanged source counts, transparent white full logo, filters and privacy. Retain the focused all-panel cohort/empty/missing/CSV render tests, structural validator, browser asset cache version, help, generated guide and scoped release parity in the daily refresh.


Unit Key 4 Detail adds IH/Executive Officer from the same-day dated council roster, joined by authoritative Unit ID with effective and expiration dates covering the report date. MISSING is used for all four positions when no qualifying current holder is found in the available source; it does not prove an actual vacancy. Key 4 KPIs, Summary by Unit Type, hierarchy totals, completion rates, Status and Focus filters include all four roles. The summary includes Missing IH / Executive Officer, and Status includes Missing 4. IH holder names use First Name, Last Initial; no IH SYT eligibility conclusion is made.


## November 4 renewal-page visibility

Peter asked to hide the 2026 Renewal Status page while the 2027 Unit Registration Review replacement remains an unpublished local draft. Remove the 2026 navigation item and links from Unit Health, Unit Metrics and Dashboard Guide. Preserve the existing 2026 URL and sources for bookmarks; do not publish the 2027 draft or change other monday.com renewal metrics. Keep cache versions and the structural visibility guard synchronized.

### BeAScout unit listing links

Unit Profile includes an Open BeAScout listing link when its public unit page has been verified. Links are resolved using the same-day raw PIN report’s internal unit ID and ZIP code, with unit identity and council checked on the returned page. Units without an authoritative PIN match display Link unavailable; this does not change PIN status or completeness. PIN measures continue to use the dashboard workbook’s Pin tab.


Link publication reuses a prior verified canonical listing only when the current public unit identity is unchanged. New or changed identities attempt the official endpoint; a failed individual lookup is retained in the private audit and appears publicly as Link unavailable, not a dashboard blocker. A deterministic bounded health sample observes cached listings each day. Invalid source identity, ambiguous links, duplicate destinations, or source-coverage mismatch still block publication. `source.beascout_links` records live versus reused coverage, health-sample and unresolved counts, the prior-bundle digest, a timezone-aware verification timestamp, and the current source SHA-256; these reconcile with the unit links and report date. CSV mtime is only an intake-date check, not proof of the report’s generation date.

## New-youth joins pages (October 26, 2026)

Cub Scout Joins (`cubs-joins.html`) and Scouts BSA Joins (`scouts-bsa-joins.html`) replace Cub Scout JSN and its event-planning board view. Earlier JSN sections describe the retired page only.

The daily updater selects the newest filename date independently for the Cub Pack and Scout Troop joins workbooks in CAC-Published-Reports, requires a same-day pair, and validates all unit, district, age and coverage totals before atomically writing `data/joins-latest.js`. Missing or invalid latest files block publication; no stale fallback is allowed. Source filenames, report dates and SHA-256 hashes accompany the unit aggregates. No youth names or member IDs are published.

The inclusive period starts September 1, 2026. Counts are distinct New Youth Member IDs per unit, excluding transfers and re-registrations; summing units does not deduplicate people across units. Roster ages are measured at the report date. Zero joins, unavailable ages and coverage-review units are retained. Council rank and tied ranks match the workbook. Blank unit details are unavailable. District, search and unit-view filters apply together to every KPI, district/age bar chart, complete unit table and CSV export. Reset restores the full population.

Run `tools/test_join_dashboards.py`, syntax checks, the site validator with `--require-data`, and the public-name sanitizer before deployment. Verify rendered filters, empty states, scrolling and live data equality. Generated bundles remain in the isolated Pages artifact, outside source commits.


Unit joins now groups every matching unit in collapsible Service Area → District sections. Both headings show filtered unit and new-join totals. Expand all and Collapse all control the hierarchy; district, search or unit-view filters automatically reveal matching units. Collapsing a section does not remove its units from counts or CSV exports. Service-area assignments come from the same-day council snapshot using validated district labels; missing or ambiguous assignments block a new bundle.


The Service Area filter narrows the District choices to that area. Changing areas clears a selected district only when it no longer belongs; All service areas restores every district. Service Area combines with District, search and unit view across all counts, charts, hierarchy totals and CSV exports. Reset filters restores both selectors and the full population.


Adult joins: New adults to unit and Adults new to Scouting (reported) are distinct people per unit, not position counts. New to unit includes transfers/additional unit registrations but excludes known earlier registration in that unit. Reported New to Scouting uses New status and no earlier registration evidence in the supplied council files; it does not prove first-ever national membership. The overlapping adult measures must not be added to one another or to youth counts. Both adult measures appear in KPI cards, service-area/district totals, unit tables and filtered CSV exports. Youth age charts and zero-youth-join filters retain their youth-only scope. Council rank, Unit ID and District are omitted from the displayed unit columns; grouping supplies District. Newest-file selection supports date-only names and generation-time suffixes such as _165231_CDT, always preferring the latest generation and never silently using older valid files.

Joins input selection accepts published Central generation suffixes `_HHMMSS-CT.xlsx` as well as `_HHMMSS_CDT.xlsx` and `_HHMMSS_CST.xlsx`, selecting the latest same-day generation before validating the complete pair.


## Renewal Outreach — October 31, 2026

District Performance → Renewal Outreach uses the daily Movo cohort summary. The existing Google Sheet is captured privately by the platform's `tools/refresh_movo_source.py` using existing authorized Drive credentials, then validated by `tools/build_renewal_outreach.py`. Sheet updated means Drive modification time. Movo checked and Data through come from a hash-bound Tracker daily verification receipt. Require a same-Central-day Movo observation, receipt and platform capture with all five tables matching the raw-observation evidence and Sheet readback, stable metadata across a complete export, valid cohort month-end dates, unique district/cohort identities, reconciled council totals, integer counts, renewal-state partitions, and consistent supplied rates. Failed reads or validation preserve prior publication.

Only aggregate fields are public. No member rows, names, IDs, contacts, credentials, source paths or private receipts belong in public bundles. Cohort/District filter renewal cards, comparisons, adult/youth counts, reasons, history and CSV. Both-cohort outreach follows District only and is labeled accordingly; not reached differs from not yet messaged. Missing age-renewal counts and reason coverage remain unavailable. Rate = renewed / members due; outstanding = due minus renewed, including said no. Zero denominators are undefined. Message timing is not evidence of causal effect. Counts are source-reported aggregates; distinct-person and concurrent-registration treatment cannot be audited from this source. These are renewal measures, not annual retention. No program filter is offered.

Private immutable daily source captures live in the canonical Scout project’s `Evidence/movo-daily-snapshots` directory; the public `data/renewal-outreach-latest.js` contains the latest validated snapshot per source day, up to 90 days. History begins at first capture; no fabricated backfill or interpolation. The renderer checks current America/Chicago date and visibly labels stale data. Generated bundles remain outside Git history. Retain Python/parser and JavaScript/filter tests in daily preflight and the site updater, structural validation, release parity, guide content and navigation cache versions.


## Movo outreach population scope — October 31, 2026 clarification

Movo clarified that its performance dashboard counts members due in a month whom it has messaged, not the full council renewal population. Household-wide contact can include later-month renewals before that month’s dedicated campaign starts. The daily extract also explicitly includes Not yet messaged records: preserve those counts and distinguish them; never label every extract member as contacted. Treat all displayed totals and renewal-rate denominators as the source-reported **Movo outreach extract** population. Do not substitute a council-wide denominator, filter out source rows, recalculate counts, infer campaign activation, or invent council totals to change the wording.

Preserve the prominent scope disclosure before filters/KPIs, explicitly scoped KPI/table/history labels and CSV population column, household explanation, and separate messaging states. Keep the exact full-logo heading, existing filters, field identifiers, source freshness, optional-data states and privacy unchanged. The October 31 statement that December outreach had not started is dated context only, never a hard-coded current campaign status or a fixed future count of 52. Keep the browser asset cache versions, render regressions, structural validator, Dashboard Guide, generated guide, documentation, release parity and installed daily-refresh copies synchronized.


Logo treatment update, October 31, 2026: Peter requested white artwork with a transparent background. The heading uses `assets/movo-logo-white.svg`, preserving the full logomark plus wordmark, original proportions and accessible alt text. Keep `assets/movo-logo.svg` as the original source. This supersedes the earlier original-color/light-background treatment. Daily refresh must preserve the transparent white variant.


## Cohort filtering for all Movo data panels — October 31, 2026

Peter requested Cohort filtering for every data panel. This supersedes the earlier rule that outreach remains fixed to both cohorts. Cohort and District now apply to outreach messaging cards and district rows as well as renewal progress, reasons, history and CSV. For a selected cohort with All districts, messaging cards use the source’s cohort total; never distribute that total across districts. Show district/cohort messaging counts only where explicitly supplied. Not yet messaged is due minus messaged within that same scope when both counts exist.

The source’s before/after message timing has no cohort breakdown. For a single cohort show Unavailable, never leave combined timing visible, apportion it, or infer campaign activation. Both cohorts restores original combined outreach/timing values. Missing messaging/reply breakdowns and empty selections stay unavailable rather than being replaced with combined or partial totals. Preserve the Movo-extract population disclosure, unchanged source counts, transparent white full logo, filters and privacy. Retain the focused all-panel cohort/empty/missing/CSV render tests, structural validator, browser asset cache version, help, generated guide and scoped release parity in the daily refresh.


Unit Key 4 Detail adds IH/Executive Officer from the same-day dated council roster, joined by authoritative Unit ID with effective and expiration dates covering the report date. MISSING is used for all four positions when no qualifying current holder is found in the available source; it does not prove an actual vacancy. Key 4 KPIs, Summary by Unit Type, hierarchy totals, completion rates, Status and Focus filters include all four roles. The summary includes Missing IH / Executive Officer, and Status includes Missing 4. IH holder names use First Name, Last Initial; no IH SYT eligibility conclusion is made.


## November 4 renewal-page visibility

Peter asked to hide the 2026 Renewal Status page while the 2027 Unit Registration Review replacement remains an unpublished local draft. Remove the 2026 navigation item and links from Unit Health, Unit Metrics and Dashboard Guide. Preserve the existing 2026 URL and sources for bookmarks; do not publish the 2027 draft or change other monday.com renewal metrics. Keep cache versions and the structural visibility guard synchronized.

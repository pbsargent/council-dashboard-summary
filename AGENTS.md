# Council Dashboard Summary project instructions

## November 5 verified Ranger workbook source

The configured CAC daily source is Ranger's receipt-verified working copy.
Use its exact original identity and validated report date, never mtime or a
renamed alias. Unit-Level metrics, training readiness and renewal rows must
come from that same frozen workbook. Preserve exact unit-key joins, duplicate
rejection, unmatched coverage, all tracked units, PIN privacy and completion
rules. Require the working-copy regression in the read-only daily preflight.
OneDrive remains authorized for CST7 only in this mode; never fall back to a
OneDrive CAC dashboard/scorecard after failed Ranger acceptance.

## New-youth joins pages — October 26, 2026 replacement

Peter replaced Cub Scout JSN with `cubs-joins.html` (Cub Scout Joins) and
`scouts-bsa-joins.html` (Scouts BSA Joins). This supersedes the former JSN
widget parity and monday-board refresh requirements for that page only.
Keep other monday.com inputs and School Market Context unchanged.

`tools/build_join_dashboards.py` selects the newest date in each
`CAC_All_Cub_Pack_Joins_Sept1_2026_to_YYYY-MM-DD.xlsx` and
`CAC_All_Scout_Troop_Joins_Sept1_2026_to_YYYY-MM-DD.xlsx` filename in
CAC-Published-Reports. Require both newest files to match the Central run date;
never fall back to an older valid workbook. Validate periods, schemas, unit and
age totals, review flags, district-sheet equality, unique available unit IDs,
and unchanged hashes across the pair read. Publish a single atomic
`data/joins-latest.js` bundle only after both pass.

Preserve zero-join units, workbook council ranks and ties, unavailable ages,
and units flagged for missing current unit-report coverage. Flagged units may
have unavailable unit IDs and organizations; do not fabricate them or drop
their joins. Counts are distinct new youth per unit, not deduplicated council
people. Ages describe the current roster date, not age at joining. Exclude
transfers and re-registrations. Publish unit aggregates only, never youth names,
member IDs or raw join records. Unit IDs are organizational identifiers.

Keep both pages under Membership & Growth, redirect old JSN bookmarks to Cubs,
apply district/search/unit-view filters to all charts, KPIs, rows and exports,
and retain bounded two-axis table scrolling at mobile widths. Keep navigation
cache versions, Dashboard Guide, data dictionary, updater, validator, sanitizer,
release manifest and `tools/test_join_dashboards.py` synchronized. Daily data
belongs only in the isolated Pages payload; do not commit generated bundles.
Source changes use linear source commits and the normal validated artifact
publisher. Verify both live pages and exact public bundle after deployment.

## School Market Context unit-affiliation contract

Preserve **Recruitment Pipeline → School Market Context → Schools with Unit Affiliation / Total** as the verified affiliated-school count alongside the total school count for every Service Area and district rollup.

- Determine affiliation from the live monday.com Unit Associated board relation's linked item IDs, not from workbook relation text, which may be blank even when a link exists.
- Verify a privacy-safe Boolean affiliation flag for every exported school on every daily refresh. Missing, duplicate, partial, or non-Boolean relationship coverage must fail closed.
- Pin the published verification metadata to `monday.com BoardRelationValue.linked_item_ids` and the approved Unit Associated relation-column ID. Require a parseable, timezone-aware verification timestamp that does not predate the snapshot, and reconcile the published affiliated and verified counts to the Boolean rows.
- Keep the affiliated and total counts on the same active school, district, status, search, program-eligibility, and usable-TAY scope. Preserve the existing multi-district attribution behavior.
- Keep the affiliated, total, and verified school counts in the daily refresh summary so a scheduled run leaves auditable evidence of relationship coverage.
- Keep the panel help, Dashboard Guide, data dictionary, generated calculation guide, cache-busted JavaScript, focused monday/TAY tests, and structural validator synchronized.

## Scrollable dashboard tables

Preserve the nested scrolling behavior added on 2026-08-21. Long tables must remain fully available inside bounded dashboard blocks instead of making the panel grow indefinitely or clipping rows.

- `.panel.detail-table` must not own the height limit. Its direct `.table-wrap` child owns the viewport-aware height and both-axis scroll region.
- Keep `overflow: auto`, `overscroll-behavior: contain`, `scrollbar-gutter: stable`, and sticky table headers on scrollable table containers.
- Do not remove the table height limit at the mobile breakpoint. Mobile tables must retain internal vertical and horizontal scrolling.
- Unit-level member tables must use the same contained scrolling pattern, except in print styles where the full table is intentionally visible.
- Renewal workflow rows must scroll inside `.board-scroll`; renewal event tables must scroll inside `.event-table-wrap` and render all rows rather than an arbitrary first-row subset.
- Training person-level detail, SYT expiration detail, Outdoor Safety Readiness, and monday.com Operating Detail tables must render every row matching the active filters. Do not restore fixed `slice()` row caps; use the bounded scroll containers to manage their on-screen size.
- When shared table CSS or renewal table JavaScript changes, bump the corresponding cache-busting query string on every page that loads the asset.

`tools/validate_site_structure.py` fails closed on these requirements. Before publishing, run that validator, exercise a genuinely long table at desktop and mobile widths, and verify the cache-busted assets on the live GitHub Pages site after the consolidated daily build.

## Renewal Status expanded-unit column contract

Preserve the clarified **Renewal Status → District Renewal Workflow** hierarchy
and expanded-unit layout published on 2026-09-04.

- Keep Service Area, district, and expanded unit rows on the same seven-column
  workflow grid: hierarchy identity, Workflow Progress, Drop/Renew, Initiated,
  Submitted, Pending Acceptance, and Posted. Do not restore the former
  eight-cell unit layout, which shifted unit values beneath unrelated district
  headings and left support and match fields unlabeled.
- Every expanded district must render its own unit-level heading row with the
  exact fields **Unit · Dashboard Match · Support**, **Workflow Progress**,
  **Drop/Renew**, **Initiated**, **Submitted**, **Pending Acceptance**, and
  **Posted**. The heading cells and unit-row cells must use the same grid and
  remain exactly aligned.
- Calculate each unit's Workflow Progress through the same five-stage logic
  used by district and Service Area progress. Keep dashboard-match state and
  support ownership beneath the unit name, with dashboard match first so the
  state remains visible when a long support name is truncated.
- Preserve explicit accessible unit-row labels that identify every workflow
  value, progress, support owner, and dashboard-match state. Continue applying
  the public First Name, Last Initial privacy rule to support names.
- Keep the full hierarchy inside `.board-scroll` with bounded two-axis
  scrolling at desktop and mobile widths. Do not hide the unit header at the
  mobile breakpoint or remove horizontal access to later workflow stages.
- When the renewal CSS or JavaScript changes, bump both cache-busting query
  strings in `renewal-board/index.html`. Keep the Dashboard Guide and the
  fail-closed Renewal Status checks in `tools/validate_site_structure.py`
  synchronized.
- Before publishing, expand a district with a genuinely long unit list at
  desktop and narrow/mobile widths, verify exact unit-header/cell alignment,
  confirm the live cache versions and abbreviated public names, and check the
  browser console for warnings or errors.

The public implementation baseline is commit `3885181`.

## Dashboard help guide maintenance

Treat `help.html` as part of the public product contract. Whenever the website's navigation, page structure, page purpose, filters, controls, metric names or definitions, status language, source behavior, privacy guidance, or troubleshooting behavior changes, review and update the corresponding help content in the same source change.

Use the dashboard's page names precisely in implementation and handoff notes:

- **Data & Help** means `sources.html`, the page for source workbooks, references, methodology, and support links.
- **Dashboard Guide** means `help.html`, the separate reader guide linked from Data & Help.
- When reporting a published change to either page, identify the exact page and public URL so “help page” is not ambiguous.

- Keep the page directory in `help.html` aligned with `site-navigation.js`, including parent/child placement and user-facing labels.
- Keep Quick Start, controls, measures, responsible-use guidance, and troubleshooting text consistent with actual dashboard behavior.
- Preserve live freshness rendering through `help.js`, responsive and print behavior through `help.css`, and the link from `sources.html`.
- Update the help asset cache-busting versions whenever `help.css` or `help.js` changes, and update every navigation cache-busting reference whenever `site-navigation.js` changes.
- Extend `tools/validate_site_structure.py` when a structural help requirement changes so scheduled publication fails closed on regressions.
- Before publishing any structural or content change, include `help.html` in the review and verify the live help page after deployment.

## Priority Units metric-band contract

Preserve the Metric selector in the **Priority Units** block on `unit-health.html`. It must offer exactly these operational bands: `0–2`, `3`, and `4–5`, with `0–2` selected by default.

- Populate the table from the complete unit-level dataset so all three bands return the full matching unit list; do not fall back to the legacy capped `dashboard.priority_units` list as the primary source.
- Preserve commissioner and PIN details from `dashboard.priority_units` when matching records are available, and use the unit-level assignment data for the remaining units.
- Publish complete matched PIN enrichment through `dashboard.unit_pin_statuses` so every Metric band can display its BeAScout PIN state. Show `Stale` when `lastmodifieddate` is blank or earlier than the same calendar date one year before publication; otherwise retain `Active` or `Inactive`. An unmatched PIN record remains `n/a`.
- Keep the Unit-Level Detail PIN Status KPI on the same `dashboard.unit_pin_statuses` join and the same `Active`, `Inactive`, `Stale`, and `n/a` semantics.
- Keep the Unit Health Funnel's `Inactive + stale PINs` measure on the complete matched `dashboard.unit_pin_statuses` dataset. Count both states together, filter by the master program view, and divide by all membership-dashboard units in that view for the displayed rate. Units without a matched PIN remain in the denominator, so the rate can differ from a percentage calculated only over PIN-status rows.
- In all reader-facing descriptions, express `Stale` as **more than 12 months since the last update** or a grammatically equivalent sentence. Do not say that a PIN or update date is **over 12 months old**. Preserve the exact calendar-date boundary in technical documentation and keep the structural validator's deprecated-wording guard active.
- Keep the selector compatible with the master program filter and any district or search filters present on the page.
- Keep `help.html` aligned with this control, retain the validator checks for all three options and their JavaScript binding, and bump the page's JavaScript cache-busting query whenever the implementation changes.
- Before publishing changes to this block, verify each band on the live page and confirm that the rendered Metric values remain within the selected band.

## Public person-name privacy contract

Every public Council Dashboard Summary and Commissioner portal page and data
bundle must publish person names as **First Name, Last Initial** (for example,
`Alex R.`). Apply the rule at the publication-data layer so visible tables,
searchable values, fetched JSON, and JavaScript data bundles all use the same
privacy-safe value while private source workbooks remain unchanged.

- Preserve `tools/sanitize_public_person_names.py` in both production deployment paths.
- Keep the shared Council snapshot, Unit Level bundles, and Renewal Board bundle covered.
- When a new public bundle or person-name field is added, extend the sanitizer and its tests before publishing.
- Run the sanitizer's check mode immediately before deploying either public site; fail closed if a full person name remains in a covered field.

## Outdoor leadership readiness contract

Preserve the shared readiness model established on 2026-08-30 across People &
Readiness, Training, SYT, Pack Camping Readiness, Troop Camping Readiness, and
Unit-Level Detail.

- Leadership depth is **Gap** for zero qualified leaders, **Fragile** for one,
  **Preferred Depth** for two or more, and **Unknown** when the published data
  cannot support a classification. Never convert Unknown to Gap.
- Pack readiness uses BALOO-qualified leaders. Troop readiness uses IOLS-trained
  Scoutmasters and Assistant Scoutmasters. Hazardous Weather remains a
  separate filter and signal rather than part of the depth classification.
- Pack and Troop readiness tables include every reviewed unit matching the
  active filters, including Preferred Depth units. Do not revert to gap-only or
  action-only lists.
- Preserve the exact Status choices `All statuses`, `Gap`, `Fragile`,
  `Preferred Depth`, and `Unknown`, and keep Unit-Level Detail on the same
  shared classification.
- Keep `outdoor-readiness.js`, its focused test, the site validator, public help,
  data dictionary, runbook, README, and generated calculation guide aligned.

## District Operational Detail contract

Preserve the compact scorecard table in **District Performance → District
scorecard → Operational Detail**.

- Show **PIN Currency** and **Assigned** as plain numeric percentages. PIN
  Currency is the number of matched PIN rows in current `Active` or `Inactive`
  display states divided by all tracked units in the selected district/program
  view. `Stale` and unmatched `n/a` units remain in the denominator and do not
  count as current. Do not restore mini-meters, progress bars, or other
  decorative bars inside these table cells.
- Keep the **Retention** column immediately after **Avg Metric** for both
  district and Service Area rows. District values come from the workbook's
  `retention_rate`; the master program filter does not recalculate that source
  metric.
- Display retention rounded to the nearest whole percent and allow valid values
  above 100%. Service Area retention is the unit-weighted average of districts
  that have both a reported retention value and a nonzero unit count.
- Keep the header and every rendered row at the same column count. Whenever the
  shared dashboard JavaScript changes, bump its cache-busting query on every
  page that loads it.
- Preserve the Service Area to district hierarchy and the expandable district
  rows that reveal every matching unit in the active master program view. Unit
  detail rows show unit health, youth, YoY, metric, retention, PIN status,
  assignment presence, SYT, and training; sort lowest metrics first; and link
  directly to the selected Unit-Level Detail record. Keep the nested unit table
  bounded and scrollable and do not expose private PIN contact or meeting data.
- Preserve the District Operational Detail assertions in
  `tools/validate_site_structure.py`, render `districts.html`, and confirm zero
  `.mini-meter` elements in `#districtRows` before publishing.
- Keep expanded Operational Detail unit headings visible below the district
  headings during both scroll levels, including Safari. Preserve measured
  offsets, resize handling, scoped header stacking, and regression coverage.

## PIN Status & Completeness page contract

Preserve `pin-status.html` as the **PIN Status & Completeness** child page under
District Performance.

- The normal daily source is the `Pin` tab inside that day's downloaded
  `YYYY-MM-DD_Dashboard - CAC.xlsx` OneDrive workbook. Do not introduce a
  separate PIN file into the Council Summary publication path or substitute
  the Unit Level Metrics workbook for this source.
- A daily Pages payload must stage `data/latest.json` and
  `data/unit-level-latest.json` from the same report date. The PIN rows must be
  nonempty when Unit-Level units exist, contain one privacy-safe row per
  matched identity, have no duplicate or extraneous unit identities, and use
  the privacy-safe `pin_last_updated` calendar date plus Boolean completion
  flags. Never publish the raw timestamp. Preserve the fail-closed checks in
  `validate_unit_pin_snapshot` and their focused tests.
- Keep freshness and field completeness separate. PIN Currency uses matched
  current `Active` or `Inactive` rows divided by all tracked units. Required
  PIN Details uses matched rows where `pin_details_complete` is true divided
  by all tracked units. Stale and unmatched units remain in both denominators.
- Do not source the public `pin_pct` field from the Membership worksheet's
  `Pin`, `Pin Meeting`, or any later renamed summary column. Reconcile council
  and district `pin_pct` to the shared privacy-safe PIN rows before deployment;
  the structural validator must reject a mismatch.
- A PIN has Required PIN Details only when status, contact name plus at least
  one contact method (email or phone), meeting location, and meeting details
  are present. Website, fee, fundraising, and availability fields are not
  counted unless this product definition is explicitly revised.
- Publish only the privacy-safe `pin_last_updated` calendar date and the Boolean flags `pin_status_complete`,
  `pin_contact_complete`, `pin_meeting_complete`, and
  `pin_details_complete`. Never publish the raw source timestamp or underlying
  PIN contact names, email addresses, phone numbers, meeting locations, or
  meeting details.
- Preserve the master program filter, Service Area and District filters,
  Stale/Inactive/details-gap/no-PIN focuses, district aggregates, and the
  approved reader wording for Stale.
- Preserve expandable District PIN Detail rows that list every unit matching
  the active filters, prioritize follow-up units, and show Last Updated between
  PIN Status and Required PIN Details. Show only privacy-safe status, calendar
  date, completeness, and missing-category indicators, and deep-link to the
  selected Unit-Level Detail record.
- Preserve PIN state in Overview Signals to Watch, the direct PIN Status &
  Completeness link in Overview Explore, and the PIN indicators in Unit-Level
  Detail's Unit Profile. All three reuse the shared privacy-safe row and
  established denominators.
- Unit-Level Detail's Unit Profile must show Last Updated immediately below PIN
  status and freshness, followed by overall Required PIN Details and separate
  privacy-safe indicators for the status, contact, and meeting completion
  categories. Last Updated uses the published `pin_last_updated` calendar date,
  displays `Not recorded` for a matched PIN without a usable date, and displays
  `n/a` for an unmatched unit. These indicators must use the shared published
  PIN row and must not expose the raw timestamp or underlying private values.
- Keep the builder, focused tests, validator, Dashboard Guide, README, data
  dictionary, runbook, generated calculation guide, cache-busting strings, and
  live page synchronized. The daily publisher must execute the focused
  Unit-Level PIN rendering test before staging a release; a missing label,
  incorrect row order, invalid date-state display, or exposed private PIN value
  must fail closed.
- Keep the expanded unit column headings visible below the district headings
  during both outer-table and inner-unit scrolling, including Safari. Preserve
  the measured header offset, resize handling, and scoped stacking safeguards;
  district-only headings must not appear to label unit status/completeness cells.

## Data & Help training-reference contract

Keep the official Scouting America Training Codes workbook and Position Trained
Requirements PDF linked from `sources.html`. Preserve the corresponding
fail-closed checks in `tools/validate_site_structure.py` and keep the public
Dashboard Guide and generated calculation guide synchronized with metric and
control changes.

## Unit Key 3 hierarchy contract

Preserve Unit Key 3 Detail as a two-level collapsible Service Area → District
hierarchy. Service Area rows summarize all filtered units beneath them; district
rows summarize their own filtered units and expand to the missing-first unit
table. Keep accessible disclosure state, Expand all and Collapse all controls,
automatic expansion for searches and exact district selections, bounded outer
and unit-table scrolling, public person-name abbreviation, and direct Unit-Level
Detail links. Filters, Unit Key 3 definitions, COR/CUR substitution, privacy,
and denominators must not change as a side effect of the hierarchy.

In every expanded Unit Key 3 row, the line beneath a holder's public name must
show that person's SYT expiration date instead of their position title. Render
dates due within 90 days of the viewer's current date in yellow and render
expired dates in red. A missing or unusable SYT date displays as unavailable
and does not change whether the qualifying Key 3 position is present. Keep
`syt_expires` privacy-safe and do not add contact or meeting values to the
public holder objects.

Keep `key3-status.html`, `key3-status.js`, `key3-status.css`, the focused page
test, structural validator, Dashboard Guide, Markdown documentation, generated
calculation guide, and cache-busted asset versions synchronized. Verify the live
two-level disclosure behavior after publication.

The Unit Key 3 Status filter must offer exactly All statuses, Complete, Missing
1, Missing 2, Missing 3, 1 or more expired SYTs, and 1 or more SYTs expiring
within 90 days. Coverage statuses filter the exact published `status` value.
The two SYT statuses evaluate every displayed holder against the viewer's
current date; a unit with both states matches either filter. All choices combine
with the master program, Service Area, District, Focus, and Search filters
without changing Key 3 definitions or denominators.


## November 18, 2026 BeAScout publication exception

Peter authorized publishing the November 18 dashboard despite intermittent official BeAScout redirects. Apply this exception only to the November 18 report from the receipt-verified working copy. Preserve every unit, publish only independently validated canonical links, leave unresolved links unavailable, and reconcile the explicit unresolved matched count. Continue all other build, publication and verification gates.

## BeAScout unit listing publication contract

- Preserve `tools/beascout_links.py`, its offline regression suite, the Unit Profile link, cache versions, and `update_daily.zsh` integration as one release. Resolve numeric internal unit IDs plus ZIP through the official BeAScout resolver; publish only verified canonical `/units/UUID` URLs. Never guess UUIDs or substitute registration/search URLs.
- The raw PIN CSV supplies link identity/ZIP only. PIN status, freshness, completeness, and denominators remain sourced from the dashboard workbook's `Pin` tab. CSV mtime is an intake-date check, not proof of report-generation freshness. Require its matched ID population to equal the authoritative workbook PIN population, validate identity/council/gender where supplied, reject normalized duplicate IDs, and verify source fingerprint/hash across the complete lookup.
- Reuse an already verified canonical listing only when the current authoritative public identity (unit ID, program/name, district, and gender) is unchanged. New or changed identities attempt the official resolver before publication; a failed individual lookup is recorded privately and publishes as Link unavailable, not a dashboard blocker. Source mutation, ambiguous identity, duplicate destination URL, or source-coverage mismatch still fails closed. A deterministic bounded daily health sample observes cached links but an unavailable health probe must not discard an unchanged, previously verified canonical link.
- Keep HTTPS-only redirects, per-request total limits, a five-minute overall lookup budget, modest concurrency and one reduced-concurrency retry. Private audits contain unit IDs and safe outcome codes; never record source contacts, addresses, server response bodies or arbitrary exception text. Public metadata distinguishes live verification, reused prior verification, health-sample coverage, and the prior bundle digest.
- Require strict public verification metadata, a same-report-date timezone-aware verification timestamp, reconciled coverage and source digest. Validate that the JSON and JavaScript browser bundles represent exactly the same complete generation before publication. Preserve the prior published bundle on failures.
- Run the BeAScout and Unit Profile regressions in the read-only daily preflight before intake/report artifacts, as well as at site publication. Keep release parity, source-cleanliness gates, reader documentation, daily coverage logging, and production source copies synchronized. Test live matched/unmatched units, guide freshness, browser cache versions, staged/live payload equality, and core presentation parity after a site release.


Unit joins now groups every matching unit in collapsible Service Area → District sections. Both headings show filtered unit and new-join totals. Expand all and Collapse all control the hierarchy; district, search or unit-view filters automatically reveal matching units. Collapsing a section does not remove its units from counts or CSV exports. Service-area assignments come from the same-day council snapshot using validated district labels; missing or ambiguous assignments block a new bundle.


The Service Area filter narrows the District choices to that area. Changing areas clears a selected district only when it no longer belongs; All service areas restores every district. Service Area combines with District, search and unit view across all counts, charts, hierarchy totals and CSV exports. Reset filters restores both selectors and the full population.


Adult joins: New adults to unit and Adults new to Scouting (reported) are distinct people per unit, not position counts. New to unit includes transfers/additional unit registrations but excludes known earlier registration in that unit. Reported New to Scouting uses New status and no earlier registration evidence in the supplied council files; it does not prove first-ever national membership. The overlapping adult measures must not be added to one another or to youth counts. Both adult measures appear in KPI cards, service-area/district totals, unit tables and filtered CSV exports. Youth age charts and zero-youth-join filters retain their youth-only scope. Council rank, Unit ID and District are omitted from the displayed unit columns; grouping supplies District. Newest-file selection supports date-only names and generation-time suffixes such as _165231_CDT, always preferring the latest generation and never silently using older valid files.


## Durable joins dashboard contract — October 26, 2026

- Preserve Cub Scout Joins and Scouts BSA Joins under Membership & Growth. Their inclusive reporting period starts September 1, 2026. Adult counts are distinct people per unit, never counts of positions held. New adults to unit and Adults new to Scouting (reported) overlap and must not be summed. Reported New status does not prove first-ever national membership. Youth ages and zero-youth filters remain youth-only. Preserve those definitions in user-facing summaries and emails.
- Use the newest same-day workbook for each program, supporting date-only and timestamped filenames. Validate both adult columns, youth/age/summary totals, district sheets, unique identities and the same-day authoritative service-area mapping. No fallback to older valid files or youth-only files for current publication. Recheck generation selection and source hashes immediately before installing a validated, private candidate atomically; failures retain the prior bundle.
- Preserve cascading Service Area → District filters, all matching units including zero joins and coverage-review units, bounded scrolling, filtered adult/youth totals and CSV exports, and accessible Service Area → District disclosures. Display Unit, youth joins, both adult measures, chartered organization, youth age counts and review status; do not restore Council rank, Unit ID or District columns in the unit tables.
- Require tools/test_join_dashboards.py and tools/test_joins_page.js in the read-only daily preflight before intake/report changes and again in the normal site publisher. Missing or failed tests must fail the job and its status mirror. Keep strict public field whitelists; never publish member names, member IDs, contacts or raw youth/adult source rows.
- Synchronize source, updater, validator, regression tests, documentation and release parity into maintained and production checkouts. Keep source-cleanliness guards, same-day markers, live/payload verification and presentation parity. Runtime receipts and generated data remain outside source commits.


## Joins input readiness and local snapshots — October 28, 2026

Before generating any report, after verified same-day intake, run the joins builder with --prepare-stage in a new private per-run directory under outputs/joins-source-stage. Fully read both newest same-day files, verify XLSX ZIP integrity, all source totals and required adult measures, then re-read original hashes and selections across the pair. Retry only transient EAGAIN/EDEADLK/EBUSY/ETIMEDOUT access errors with 2-second exponential backoff capped at 30 seconds, within a shared five-minute access budget. Missing, stale, malformed, changed or unreadable inputs fail the mirrored daily status before report artifacts change.

Write a receipt last containing date, original filenames, SHA-256 hashes and byte sizes; keep workbooks and receipts private (directory 0700, files 0600). The daily child receives CAC_JOINS_STAGE_RECEIPT and parses only its verified local copies. Verify the receipt and local hashes again before atomic output installation. This pins the run to a verified snapshot; original mirror changes after readiness belong to a new run, rather than causing late mirror reads. A standalone site refresh must prepare and verify its own private snapshot before artifact staging. Never place input copies or receipts in a Pages payload, Git history, or public metadata. Preserve failed private stages for diagnosis; do not use a partial or prior-day receipt. Keep source identity, current-day mapping, public-schema checks, regression gates and release parity intact.

Published joins generation names also use `_HHMMSS-CT.xlsx`. Treat that exact Central-time suffix like `_HHMMSS_CDT.xlsx` or `_HHMMSS_CST.xlsx` when selecting the newest same-day pair; preserve all source validation and no-fallback rules.


## Daily Movo Renewal Outreach — October 31, 2026

Preserve Renewal Outreach under District Performance, the Overview link, cohort/district filters, explicit both-cohort outreach scope, source-updated timestamp and current Central-date stale notice. Require complete, stable daily Google Sheet acquisition and reconciled integer aggregates before atomic bundle replacement. Keep missing optional age/reason coverage unavailable, zero denominators undefined, source member-count grain disclosed, and timing separate from causal claims. Retain private daily source snapshots and publish only approved aggregate fields; no member rows, names, IDs, contacts, credential paths or receipts. Keep parser/render tests in preflight and updater, source-cleanliness gates, the public validator, guide/docs, all navigation cache references, release parity and maintained/production copies synchronized. No scheduler changes or generated-data commits.


## Peter’s durable Movo page requirements — October 31, 2026

Peter explicitly asked that these changes be remembered and handled by the daily refresh. Preserve the exact page name **Renewal Outreach by Movo**, the full original `assets/movo-logo.svg` (logomark plus wordmark) in the visible heading after “Renewal Outreach by”, accessible alt text `Movo`, and the text browser title. Use the full white logo on a transparent background as Peter subsequently requested on October 31; preserve the original SVG separately. Do not substitute the standalone logomark or plain “Movo” heading text. Preserve District Performance placement beside PIN Status & Completeness and the Overview Explore link.

`update_daily.zsh` must run the Movo parser/render regressions, capture the complete configured daily Sheet with the platform reader, validate counts/source stability/freshness, build the aggregate bundle, copy it into the isolated Pages staging tree, and run data/privacy validation before normal deployment. Keep the read-only daily preflight and 105-file-or-later release manifest coverage intact. Do not change schedules or publish generated data through Git.

Private daily snapshots default to `/Volumes/MacProData/Patrol/Scout/CAC-Dashboard-Platform/Evidence/movo-daily-snapshots`, with the explicit `CAC_MOVO_HISTORY_DIR` override supported. Require the canonical volume to be mounted and its parent evidence directory available; never create a substitute location when it is absent. Preserve the last valid publication on failures. Keep cohort/District filtering, explicitly both-cohort outreach scope, unavailable optional data, undefined zero-denominator rates, source-updated timestamp, Central-date stale notice, filtered CSV and honest daily history. Only aggregates are public. Retain the current terminology and causality safeguards.


## Movo outreach population scope — October 31, 2026 clarification

Movo clarified that its performance dashboard counts members due in a month whom it has messaged, not the full council renewal population. Household-wide contact can include later-month renewals before that month’s dedicated campaign starts. The daily extract also explicitly includes Not yet messaged records: preserve those counts and distinguish them; never label every extract member as contacted. Treat all displayed totals and renewal-rate denominators as the source-reported **Movo outreach extract** population. Do not substitute a council-wide denominator, filter out source rows, recalculate counts, infer campaign activation, or invent council totals to change the wording.

Preserve the prominent scope disclosure before filters/KPIs, explicitly scoped KPI/table/history labels and CSV population column, household explanation, and separate messaging states. Keep the exact full-logo heading, existing filters, field identifiers, source freshness, optional-data states and privacy unchanged. The October 31 statement that December outreach had not started is dated context only, never a hard-coded current campaign status or a fixed future count of 52. Keep the browser asset cache versions, render regressions, structural validator, Dashboard Guide, generated guide, documentation, release parity and installed daily-refresh copies synchronized.


Logo treatment update, October 31, 2026: Peter requested white artwork with a transparent background. The heading uses `assets/movo-logo-white.svg`, preserving the full logomark plus wordmark, original proportions and accessible alt text. Keep `assets/movo-logo.svg` as the original source. This supersedes the earlier original-color/light-background treatment. Daily refresh must preserve the transparent white variant.


## Cohort filtering for all Movo data panels — October 31, 2026

Peter requested Cohort filtering for every data panel. This supersedes the earlier rule that outreach remains fixed to both cohorts. Cohort and District now apply to outreach messaging cards and district rows as well as renewal progress, reasons, history and CSV. For a selected cohort with All districts, messaging cards use the source’s cohort total; never distribute that total across districts. Show district/cohort messaging counts only where explicitly supplied. Not yet messaged is due minus messaged within that same scope when both counts exist.

The source’s before/after message timing has no cohort breakdown. For a single cohort show Unavailable, never leave combined timing visible, apportion it, or infer campaign activation. Both cohorts restores original combined outreach/timing values. Missing messaging/reply breakdowns and empty selections stay unavailable rather than being replaced with combined or partial totals. Preserve the Movo-extract population disclosure, unchanged source counts, transparent white full logo, filters and privacy. Retain the focused all-panel cohort/empty/missing/CSV render tests, structural validator, browser asset cache version, help, generated guide and scoped release parity in the daily refresh.


## November 1 verified daily Movo no-change checks
Peter authorized hash-bound same-day Movo observation receipts in place of requiring the Sheet itself to be modified today. Require the dated Tracker receipt and immutable raw observation, five-table JSON and subsequent Sheet readback; exact Sheet/parent identity, reconciled counts, same-day timezone-aware check, data-through date, all matching table/evidence hashes and final unchanged-source checks before atomic publication. Missing/stale/future/tampered/mismatched evidence fails closed. Never rewrite unchanged Sheet contents to fake freshness. Preserve the 7AM upstream routine and all downstream schedules. Public payload exposes only verified_at and data_through, never evidence paths or raw data. Display Movo checked, Data through and Sheet updated separately; a prior-day check is stale. Keep producer, parser, renderer, tests, updater, validator, cache versions, guide and release parity synchronized. This supersedes only the earlier same-day Sheet modification requirement; all other Movo scope/privacy/count safeguards remain.

## November 4 web-first frozen daily publication

The guarded daily platform now supplies CAC_FROZEN_BUNDLE and captured source
directories. In that mode use the frozen joins/Movo/workbooks and per-run staging,
retain all parser/renderer/schema/privacy gates and approved live enrichment, and
seal validated public/derived data before Pages deployment. Do not fetch/advance
source inside this frozen run or update shared preview data. The same snapshot
feeds later presentations and the existing full live/PPTX parity checks. Standalone
normal updater synchronization is unchanged. No raw copies, receipts or private
bundle paths may enter public payloads. Cleanup is owned by the platform after
all final checks: exact successful staging only; preserve immutable bundles,
source/audit evidence, logs, failed runs and user work. Keep the helper/updater/
consumers/tests and release-parity coverage synchronized. The sole 08:00 platform
start and separate stable-PDF publisher remain under their existing owners.


## November 4 renewal-page visibility

Peter asked to hide the 2026 Renewal Status page while the 2027 Unit Registration Review replacement remains an unpublished local draft. Remove the 2026 navigation item and links from Unit Health, Unit Metrics and Dashboard Guide. Preserve the existing 2026 URL and sources for bookmarks; do not publish the 2027 draft or change other monday.com renewal metrics. Keep cache versions and the structural visibility guard synchronized.


## November 5 Unit Key 4 page name

Use **Unit Key 4 Coverage** for the page title, heading, navigation, entry links and Dashboard Guide. Keep existing `key3-status.html`, CSS/JavaScript filenames and `dashboard.unit_key3_statuses` identifiers for compatibility. The workbook's distinct `Missing Key3` queue and imported Key 3 terminology remain unchanged. Retain the hidden 2026 navigation and unpublished 2027 draft contract.


## November 5 consistent missing-position label

On Unit Key 4 Coverage, display **MISSING** for every position without a qualifying holder, including IH/Executive Officer. Keep unavailable source coverage distinct as **Unavailable**. Missing source evidence alone does not prove a vacancy. Preserve calculations, source fields, qualifying rules, the hidden 2026 page and the unpublished 2027 draft.

## November 9 paired Movo renewal publication

Tracker's existing morning Movo routine supplies the same-day, hash-bound
outreach Sheet receipt and the dated aggregate council-wide readback pair.
The daily Council Summary publisher requires both before deploying. Compare
the council-wide due and renewed integers to the Total due Sheet readback,
recompute its reported rate and reconcile both-month totals. Tracker's
`cac-movo-council-due-sheet-v1` receipt binds the Council 564 Performance
cohorts and their observation clocks to that dedicated tab. Historical
board-based receipts remain readable. Preserve the existing outreach
district/Sheet count checks. Require matching cohort months and an outreach
denominator no larger than the council denominator for each cohort. A missing,
stale or mismatched handoff must leave the previous site live. Keep both
sources, their observation times and their population definitions separate.

## November 15 Movo Performance KPI display

Use the validated Movo Performance snapshot on Renewal Outreach by Movo.
Show Due, Renewed, Renewal rate and Outstanding above the comparison table.
Each card shows the Movo renewal audience alongside the council-wide count
for the selected November, December or combined deadlines. Calculate rates
and outstanding from the same counts as the comparison. Keep the original
outreach extract in the existing evidence and remove its display from this
page. Keep internal evidence validation and publication source checks.

### Daily Movo Performance workbook handoff

The November 15 Performance model supplies the published Movo page. Tracker
refreshes the pinned workbook in place and marks About → Website handoff
verified after full readback. Require the same Central day, stable export
metadata, reconciled populations and trend endpoints. Freeze the validated
Performance asset before publication and retain it only after live readback.
Unavailable or invalid new input retains the last live-verified snapshot and
its original date. The archived Ask-based extract remains historical evidence.


## November 21 Movo source wording and missing numbers

Peter authorized automatic acceptance of observed Movo wording/layout changes.
Unprinted numeric values and unreadable individual history days remain not stated,
never zero or invented estimates. Dependent arithmetic is not checkable; other
verified figures still publish. Preserve recorded history, actual observation
clocks, source-page dates, distinct populations, council identity, complete
section coverage, printed-number contradiction, privacy and access checks.
The current-day verified trend endpoint and required population totals remain
validated. Preserve the existing acquisition owner/schedule and no duplicate
downloads/emails. Keep parser, null-aware rendering, guide, regression tests
and maintained/production copies synchronized.


## November 23 approved Movo file-source release

The approved file model is a distinct source type alongside the Performance-page model. Preserve the installed v3 verifier/parser hashes bound by Tracker’s acceptance receipt, the original posted workbook bytes and separate observation/post/data-through clocks. Missing fields remain unavailable, not zero; source-type-specific missing coverage and not-checkable labels are explicit. Preserve stated-count reconciliation and original historical dates; never relabel a retained snapshot current. The approved history policy and Post/Exploring coverage treatment must remain explicit in the guide and tests. No private rows, receipt paths or posted-file contents enter public bundles.

Release the reader, null-aware renderer, cache version, source guide, v3 helper/parser, tests and parity coverage together in maintained and production copies. A passing old release manifest does not cover a new unlisted dependency. Both website source checkouts must also have no tracked changes before the daily build. Preserve approved edits as binary patches and named stashes, review against upstream in an isolated checkout and install the same ordinary source commit; do not bypass source cleanliness or commit runtime data. The standalone v3 file helper is for Tracker’s hash-bound Sheet evidence; the web’s frozen Performance asset remains its existing authoritative presentation path. All previous source, privacy, no-replay and publication checks remain.


## November 25 Movo dual-source page repair

Peter requested both Performance and the Renewals Sheet on the live page. This supersedes the November15 removal of the original extract from display only. Performance figures remain authoritative in their existing cards; the Sheet's outreach/district/said-no counts and Total due rows are a separately labeled population, never silently reconciled with Performance. Preserve each source's observed/update/post/data-through clocks and independently carry its last verified data with a visible notice. Missing stays not stated. Accept the dated performance filename with or without _extended; retain date/post/council/privacy guards and strict capture-window grammar (notes belong outside that field).

The existing Performance asset freezes both sanitized aggregate models. Verify the six-tab Sheet against Tracker's unchanged receipt and pinned v3 verifier/parser, and validate Total due separately. Do not change Tracker routines or helper pins. Retain source, renderer, cache versions, guide, frozen bundle and release-parity coverage together. No rerun or publication is authorized by source installation.

## December 16 Movo history populations

For verified Movo files, a capture-day trend count must match the same deadline's council tile or the verified outreach district total. Preserve both measures and the reported history independently. Keep the council total due as the progress denominator. Refuse an unexplained third count. The original page source still requires the council endpoint. Missing dates, unavailable values, clocks and freshness checks remain unchanged.

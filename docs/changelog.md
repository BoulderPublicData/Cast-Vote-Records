# Changelog

Per-vintage notes on the underlying CVR files and any pipeline changes required to handle them.

## 0.7.0: saved UMAP coordinates, one figure per election

* **UMAP coordinates are saved and reused.** `clusters.ipynb` writes `data/processed/clusters/<election>-umap-embeddings.csv` for each clustered election: `_ID/voter_id`, the 10-D clustering coordinates (`cluster_umap_0`…`cluster_umap_9`) and the 2-D plot coordinates (`umap_x`, `umap_y`). Values are float32 at shortest exact precision, and the notebook checks that each file reads back bit for bit before going on (10 files, 54 MB, LFS). On the next run it reuses a file when its `umap_cache_key` in `provenance.csv` still matches. The key is a SHA-256 over the vote matrix's own hash, the seed, the UMAP parameters and the numpy, scikit-learn, umap-learn, pynndescent and numba versions. Otherwise it re-embeds that election. `CVR_RECOMPUTE_UMAP=1` forces a re-embed of every election. HDBSCAN, the profiles and the figures are always recomputed. A rerun with nothing changed now takes about 1 minute instead of 27.
* **One PNG per election.** `data/processed/clusters/<election>-umap-clusters.png` is each small-multiples panel on its own, larger, with the same colors, cluster ids and legend (10 files).
* **Provenance** gains rows for both new file types and two columns, `umap_cache_key` and `umap_source` (`computed` or `reused`).
* **Checks:**
  * A full run (1,639 s) computed all ten embeddings. Every `-ballots-with-clusters.csv`, `-cluster-profiles.csv` and the small-multiples PNG are byte-identical to 0.6.0.
  * A second run reused all ten (58 s), and every output was byte-identical to the first run's; in `provenance.csv` only `generated_at` and `umap_source` changed.
  * The committed provenance is from the first run, so it says `computed`.

## 0.6.0: the 2026 General CVR

* **New election: 2026 General** (`2026-General-CVR.xlsx`, posted on the County's [results page](https://bouldercounty.gov/elections/results/) as `Redacted-2026G-CVR-Public.xlsx`, December 2026; 98.4 MB).
  * **Rows:** 354,314 rows → 354,305 ballot sheets after 9 aggregate rows → **183,568 per-voter rows**.
  * **Sheets:** a two-sheet ballot in 28 of 29 styles: 170,737 two-sheet voters, 461 of them merged back page first.
  * **Clusters:** 48,935 City of Boulder voters in 9 clusters; the figure now has ten panels.
* **Redacted sheets in a two-sheet election.** The County redacted 12,236 sheets (`Redacted`). 12,187 of them are in two-sheet styles. They have no scan position, so they cannot be paired with the voter's other sheet and each stays a one-sheet row. The per-voter row count therefore overstates voters by roughly 6,100 (the County's Summary of Votes reports 177,316 ballots in the U.S. Senate race). `n_redacted_in_multisheet_styles`, 0 in every earlier file, is 12,187 here. README, AGENTS and methodology say to treat these rows as sheets.
* **New aggregate labels**, "Redacted and Consolidated N Ballot Cards", were added to `AGGREGATE_SENTINELS`. Their `n_ballots` is a count of ballot cards (sheets), 97 in all, not of ballots.
* **Checks:**
  * `reconcile` is ok for all fourteen elections.
  * Against Election-Results' 2026 General Statement of Votes, kept plus aggregate marks are exact on all 101 matched choices, and the 11 existing exceptions still apply.
  * An independent recount of the raw file gives the same rows, aggregates, redacted sheets, two-sheet voters and back-first merges.
  * No contest in any of the fourteen files exceeds its Vote For limit (47.7 million contest-ballots).
  * The thirteen earlier per-voter CSVs, side tables and cluster files are byte-identical.

## 0.5.0: aggregate side tables, a failing SoV check, three more County files

* **Aggregate rows are published, not discarded (#33).** The rows in which the County summed several ballots for privacy stay out of the per-voter CSVs (a row is not a voter), but are now written to `data/processed/cast-vote-records/<election>-aggregate-rows.csv`: 330 rows across twelve elections (none in the 2024 Presidential Primary). Each keeps its marks as counts, the same contest columns as the per-voter CSV, its `CvrNumber` label, `_ID/n_ballots` when the label gives a count (2017: 249 ballots in 23 rows; 2018 Primary: 374 in 27; 2025: 48 in 3; 2026 Primary: 68 in 5), `_ID/aggregate_rule` and `_ID/aggregate = True`. `_summary.csv` gains `n_aggregate_rows_with_count`, `n_aggregate_ballots_labelled` and `n_aggregate_marks`; `provenance.csv` gains `aggregate_rows_path`. Without them, per-contest totals sit 1–3% under the official count.
* **`reconcile --sov` fails on a mismatch.** It was informational. For every contest-choice that matches the Election-Results Statement of Votes by normalized name, kept + aggregate marks must equal the SoV exactly. Known differences live in the reviewed file `data/lookups/sov-exceptions.csv` (election, contest, choice, exact Δ, reason, evidence, when to remove): the 2024 General recounts (4 choices, ±1: this CVR is pre-recount, the SoV for those contests is the amended file), the 2023 City of Boulder council recount (7 choices; they apply once Election-Results PR #47 uses the recount SoV), and the Louisville Ward 2 double count in Election-Results (2 choices; #47 fixes it). An exception whose Δ is now 0 or that matches nothing is reported as stale without failing, so an upstream fix never breaks CI. `reconcile` also checks every aggregate side table (rows, labelled ballot counts, per-column totals) against the raw file. The reconcile workflow now also runs when `data/lookups/` changes.
* **2024 Presidential Primary** (`2024-Presidential-Primary-CVR.xlsx`, posted as `CVR-2024PPE-Final.xlsx` on 2024-03-22; #34): keyed `2024-presidential-primary`, with `presidential_primary` added to `ELECTION_TYPES` (as in Election-Results). 94,038 rows → 94,038 voters × 19 choice columns, one sheet per ballot, 38 single redacted ballots (`Redacted`), no aggregates. Two contests (President, DEM and REP); `BallotType` is the party; no `CountingGroup` column.
* **2026 Primary** (`2026-Primary-CVR.xlsx`, posted as `2026P-Redacted-CVR-Public.xlsx` on 2026-07-23; #34): 100,360 rows → 5 aggregate rows (`Redacted and Consolidated 9/18/23 Ballots`, 68 ballots, 478 marks) → 100,355 voters × 52 choice columns, one sheet per ballot, 2,898 single redacted ballots. The new labels are added to `AGGREGATE_SENTINELS`.
* **2024 General post-recount CVR archived** (`2024-General-Recount-CVR.xlsx`; #34). It holds only the 25,438 sheets in the December 2024 recounts, so it is in `ARCHIVED_ORIGINALS`, not processed; `2024-general` stays the countywide pre-recount CVR. Its kept + aggregate marks equal the County's amended SoV for every name-matched choice of Erie Council District 1 and Superior Trustee. `ArchivedOriginal` gains `public_url` and `source_page`, and `fetch` downloads archived files with a URL.
* **Provenance.** All three files were downloaded by `fetch` on 2026-11-10 (`retrieved_at`, `source_last_modified`); sizes (8,552,404; 14,532,823; 9,156,211 bytes) and SHA-256 match an independent download.
* **Checks.** Reconcile is ok for all thirteen elections against Election-Results main and against PR #47's branch. Independent openpyxl recounts of the new files give the same rows, aggregates, ballot counts, redacted rows, voters and mark totals. Neither new primary has City of Boulder contests, so `clusters.ipynb` skips them: the load cells were run as a smoke test, and the figure and every cluster file are unchanged. The eleven earlier per-voter CSVs are byte-identical. No contest in the two new files has more marks than its Vote For limit.

## New vintages: 2017 Coordinated, 2018 Primary (CSV) and 2018 General

* **2018 General** (`2018-CVR.xlsx`, CORA request C000636-102626, released 2026-10-30): 349,870 rows → 349,795 ballot sheets after 75 aggregate rows (blank `CvrNumber`, as in 2019–2022) → **176,545 voters**, a two-sheet ballot in 46 styles (173,250 two-sheet voters, 3,295 one-sheet). 157 ballots were scanned back page first and merged by the complementary pass; an independent recount of the raw sheets gives the same 157. As in 2022, 2,864 rows are whole ballots on one row (a rare fingerprint filling every contest of the style), kept as one-sheet voters. The workbook's second sheet, `Supplemental Info`, is not read.
* **Two CORA releases added**, the first in CSV rather than XLSX: `2017_Coordinated_Election_Public_CVR.csv` (94,503 rows → 94,480 voters, 23 aggregate rows dropped) and `2018_Primary_Election_Public_CVR.csv` (85,004 rows → 84,977 voters, 27 aggregate rows dropped). Both have one sheet per ballot and no single redacted ballots. The 2018 Primary came from request C000518-121923 (2023-12-19); the 2017 Coordinated from request C000636-102626 (released 2026-10-30).
* **Same export, new file type.** Both use the four-row Dominion header, so `load_raw_cvr` reads CSV by extension and everything downstream is shared. `reconcile` reads CSV with the standard-library `csv` module, independently of the loader's pandas reader. Neither file has a `CountingGroup` column; `PrecinctPortion` is present.
* **A new aggregate label.** Aggregate rows put the comma-separated list of summed CVR numbers in `CvrNumber` (`81883,81886,…`), which is now an explicit aggregate rule (`AGGREGATE_CVR_LIST_RE`) in the cleaner and in reconcile. Most of these rows also have a cell > 1, but the label rule doesn't depend on that.
* **Checks.** Reconcile is ok for all eleven elections. Kept marks plus aggregate marks equal the Boulder County Statement of Votes exactly for every matched contest-choice: 67 in 2017, 63 in the 2018 General. No contest in any of the eleven files has more marks than its Vote For limit (37.2 million contest-ballots). The eight earlier per-voter CSVs and their cluster files rebuild byte-identically. Election-Results has no 2018 Primary SoV, so the 2018 Primary is reconciled against its original only.
* **Storage.** The two CSVs were committed as ordinary git files. `.gitattributes` now stores `data/original/**/*.csv` in Git LFS like the XLSX originals; the bytes are unchanged.
* **Clusters.** `clusters.ipynb` adds 2017 Coordinated (31,755 City of Boulder voters, 7 clusters) and 2018 General (57,214 voters, 11 clusters) panels; the 2018 Primary has no City of Boulder contests and is not clustered. The figure has nine panels in a 3×3 grid: elections with no City of Boulder contests (the 2018 and 2024 Primaries) get no panel instead of an empty one.

## Long runs outside the working tree; checks by change type

* **`CVR_DATA_DIR`** points every path in `scripts/config.py`, and `clusters.ipynb`, at a copy of `data/`, so the 15-minute pipeline and the 20–30 minute notebook can run outside the repo and be committed once. Provenance still records `data/...` paths. From the 2026-10-26 AAR (P0-1).
* **AGENTS.md** gains "Checks by change type" (which check each kind of change needs, with run times) and "Long runs" (P0-2, P0-1).

## Provenance and CI: County source pages, posted dates, cheaper reconcile

* **Source pages.** `sources.py` records each public CVR's `source_page` on [bouldercounty.gov/elections/by-year](https://bouldercounty.gov/elections/by-year/). The 2023, 2024 Primary, 2024 General and 2025 files were downloaded again on 2026-10-26 and are byte-identical to the committed originals. The manifest and `provenance.csv` now have `retrieved_at` for them and a new `source_last_modified` (the server's `Last-Modified`, i.e. when the County posted the file): 2023-11-30, 2024-07-22, 2025-01-07 and 2025-12-02. The 2019–2022 pages list no CVR, so those stay CORA-only; they now record their CORA request (C000518-121923) and release date (`obtained_at` = 2023-12-19).
* **`fetch`** records `source_last_modified` on every download.
* **Reconcile CI** moved to its own workflow (`reconcile.yml`). It runs only when data or pipeline code changes (or by hand), pulls only the LFS files it reads, and caches them, instead of downloading about 800 MB on every push and PR.

## Pipeline change: keys, layout and tooling aligned with Election-Results

* **Election keys** are lowercase `{year}-{type}` with type ∈ {`general`, `primary`, `coordinated`} everywhere: `election_key` values, output filenames, the CLI (`-e 2024-general`, plus `--year 2024`), `_summary.csv`, `provenance.csv` and the Datasette table names (`2024_general`). An old-style key (`2024-General`) is rejected with a hint naming the new one. `data/original/` filenames are unchanged (immutable) and mapped in `scripts/sources.py`.
* **Layout:** one subfolder per dataset under `data/processed/`, as in Election-Results. `cast-vote-records/` holds the per-voter CSVs, `_summary.csv` and `provenance.csv`; `clusters/` holds the notebook outputs and their `provenance.csv` (was `cluster-provenance.csv`). Files were moved with `git mv`, so `git log --follow` still shows their history.
* **Tooling** (uv, `uv.lock`, Python ≥ 3.11, ruff config, CI) was aligned in the previous change.

## Pipeline change: verified manifest, header text repair, reproducible clusters

* **Manifest verification.** `fetch` now checks every original against `manifest.json` and fails on a mismatch, and stops early on Git LFS pointer files. The manifest drops `mtime_iso`, which recorded checkout time (`2026-05-24T11:34:33Z` for every file, years after the CORA releases). In its place are `retrieved_at`, `obtained_at`, `first_committed_at` and the workbooks' own `xlsx_created` / `xlsx_modified` timestamps. `provenance.csv` carries the same fields.
* **Mojibake repaired in headers.** The County's exports double-encoded a few accented names. The loader now repairs them with `ftfy.fix_encoding` and turns non-breaking spaces into spaces, which renames these columns:
  * 2021: `LaurenÂ Folkerts`, `DavidÂ Takahashi`, `JacquesÂ Decalo` → `Lauren Folkerts`, `David Takahashi`, `Jacques Decalo`
  * 2022: `Paul NoÃ«l Fiorino` → `Paul Noël Fiorino`
  * 2023: `Jorge ChÃ¡vez` → `Jorge Chávez`
  * 2024 General: `Karina GarcÃ­a` → `Karina García`
* **Partial runs no longer truncate bookkeeping.** `clean --election X` upserts `_summary.csv` and `provenance.csv` by `election_key` instead of overwriting them with only `X`.
* **Reproducible clusters.** `clusters.ipynb` seeds UMAP, has no cross-run cache, leaves redacted ballots out of the clustering, and writes `data/processed/clusters/provenance.csv`. All cluster CSVs and the small-multiples PNG were regenerated by a top-to-bottom run.

## Pipeline change: keep redacted ballots, merge out-of-order sheets, typed output

Three fixes that change published counts (issues #6, #7, #18):

* **Single redacted ballots are kept.** Previously every row with a non-numeric `CvrNumber`/`TabulatorNum` was dropped as a "privacy aggregate". Many are individual ballots with their identifiers blanked. They are now kept and flagged `_ID/redacted = True`. Only rows that sum several ballots (label contains "Consolidated"/"Aggregated", or a cell > 1) are dropped. See `methodology.md` § Redaction.
* **Back-first two-sheet ballots are merged.** A voter whose sheet 2 was scanned directly before sheet 1 used to become two one-sheet "voters". A second, complementary-sheet pass now merges them (233 voters in 2024 General, 330 in 2022 General).
* **Types.** `_ID/BallotType` is always text with numeric codes zero-padded (`"04"`, `"10"`), and contest cells are written as `1`/`0` (nullable `Int8`) instead of `1.0`/`0.0`.

| Election | voters before | voters after | redacted ballots kept | aggregate rows dropped | out-of-order merges |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2019 Coordinated | 115,056 | 115,056 | 0 | 12 | 0 |
| 2020 General | 205,796 | 205,796 | 0 | 49 | 0 |
| 2021 Coordinated | 108,363 | 108,363 | 0 | 18 | 0 |
| 2022 General | 163,043 | 162,714 | 1 | 37 | 330 |
| 2023 Coordinated | 118,669 | 118,769 | 100 | 18 | 0 |
| 2024 Primary | 64,775 | 65,787 | 1,012 | 3 | 0 |
| 2024 General | 193,238 | 193,005 | 0 | 60 | 233 |
| 2025 Coordinated | 120,529 | 121,537 | 1,008 | 3 | 0 |

`_summary.csv` replaces `n_redacted_dropped` with `n_aggregate_rows_dropped` and `n_redacted_kept`, and adds `n_redacted_in_multisheet_styles`, `n_out_of_order_merges`, `n_rare_fingerprint_sheets` and `n_rare_fingerprint_full_ballot`. `scripts.reconcile` now re-derives row counts and per-column mark totals from the originals with a second parser, so a regression like either of the first two fails the run.

## Pipeline change: per-voter (not per-sheet) outputs

Originally, the pipeline emitted one row per ballot **sheet** — and Dominion CVRs really do export one row per sheet ([NIST SP 1500-103 §3.5.2](https://doi.org/10.6028/NIST.SP.1500-103)). For multi-sheet ballots (the 2024 General used a two-sheet ballot for nearly every style), this over-counted voters by the average sheet-count, roughly 2× for 2024G.

The pipeline now merges consecutive sheets from the same voter into a single per-voter row. The output filename is `<election>-county-wide-by-voter.csv` (was `-city-of-boulder-wide.csv`). City-of-Boulder filtering moved into the analysis layer (`clusters.ipynb` filters by checking for any non-null `City of Boulder::*` column).

See `methodology.md` § Multi-sheet merge for the merging rules. The new bookkeeping columns `_ID/n_sheets` and `_ID/voter_id` carry merge metadata.

## 2025 Coordinated

* Source: [Redacted-CVR-PUBLIC.xlsx](https://assets.bouldercounty.gov/wp-content/uploads/2025/12/Redacted-CVR-PUBLIC.xlsx).
* Dominion software version 5.17.17.1.
* Ballot styles coded as zero-padded numeric strings (stored by Excel as a mix of text and numbers; the cleaner normalizes them to text).
* Redaction: 1,007 `Redacted` single ballots and 1 `NaN`-label single ballot (a lone Coal Creek Canyon Fire 7B vote with no `BallotType`) are kept; 3 `Redacted and Consolidated N Ballots` aggregates (48 ballots) are dropped.

## 2024 General (pre-recount)

* Source: [2024-Boulder-County-General-Redacted-Cast-Vote-Record.xlsx](https://assets.bouldercounty.gov/wp-content/uploads/2025/01/2024-Boulder-County-General-Redacted-Cast-Vote-Record.xlsx).
* High-turnout presidential cycle; largest CVR by row count (**384,384 ballot sheets** county-wide).
* **Two-sheet ballot for every BallotType** — the multi-sheet merger collapses this to **193,005 voters** (191,379 two-sheet voters + 1,626 single-sheet voters whose other sheet was not returned or rejected). 233 of the two-sheet voters had sheet 2 scanned directly before sheet 1; before the complementary-sheet pass they were counted twice (193,238 voters).
* All 60 redacted rows are aggregates (`Redacted and Aggregated - A cards` / `- B cards` / `- B cards or Property Owner Ballot`) and are dropped; no single redacted ballots. Sheet 1 carries presidential + congressional + judicial retentions + state amendments; sheet 2 carries City of Boulder ballot questions (2C/2D/2E) + state propositions.
* Partisan presidential and congressional contests include a third header row with party abbreviations (`DEM`/`REP`/`APV`/`LBR`/`GRN`).
* A post-recount CVR was published separately — would correspond to the NIST "modified" snapshot. Excluded by design.

## 2024 Primary

* Source: [2024-Boulder-County-June-Primary-Election-CVR.xlsx](https://assets.bouldercounty.gov/wp-content/uploads/2024/07/2024-Boulder-County-June-Primary-Election-CVR.xlsx).
* Partisan state primary with no City of Boulder municipal contests. The countywide per-voter CSV keeps every ballot (65,787 voters × 30 contest columns); City-level analyses such as `clusters.ipynb` skip it.
* Redaction: 1,012 `Redacted` single ballots are kept (Joe Neguse's DEM marks rise from 50,738 to 51,310); 3 `Redacted and Consolidated` aggregates (about 157 more Neguse marks) are dropped.

## 2023 Coordinated

* Source: [Redacted-2023Coordinated-CVR.xlsx](https://assets.bouldercounty.gov/wp-content/uploads/2023/11/Redacted-2023Coordinated-CVR.xlsx).
* First publicly posted Boulder County CVR.
* Includes Boulder's first ranked-choice mayoral election: four candidates × four ranks = sixteen columns named `Aaron Brockett(1)`, etc. The `(N)` suffix is the rank the voter gave that candidate, not an RCV tabulation round.
* Privacy redaction switched to sentinel strings in `CvrNumber`: 18 `Redacted & Aggregated` aggregate rows (dropped) and 100 `RCV Redacted & Randomly Sorted` rows (kept as redacted ballots). Each RCV row holds one voter's mayoral ranking only; the rest of those ballots is inside the aggregates.
* Ballot styles still coded `DS-NN`. No `CountingGroup`.

## 2022 General (CORA)

* Obtained via Colorado Open Records Act disclosure.
* Largest pre-2024 CVR by row count (**320,580 rows**; 320,543 sheets after dropping aggregates) — but the **two-sheet ballot** halves that to **162,714 voters** (157,829 two-sheet + 4,885 single-sheet). 330 voters had their sheets scanned back page first and were previously counted twice (163,043 voters).
* Privacy-aggregated rows carry `NaN` in `CvrNumber` (one row per ballot style; 37 dropped). One `NaN`-label row (DS-38) sums to at most 1 everywhere, so it is kept as a single redacted ballot, but it fills every county contest with 0 like an aggregate does.
* **Initial pipeline bug**: without the NaN-CvrNumber redaction rule, those aggregate rows were each detected as "voting on a City of Boulder contest" and flipped 37 ballot styles into the "city" set — producing a falsely inflated city-ballot count of 320k. Fixed with the NaN-redaction rule plus a `min_ballots=5` threshold on city detection.
* The 2022 cleaner also logs 18 warnings for BallotTypes with a rare third contest-fill fingerprint (3,319 sheets total, mostly from tabulators 101 and 108). Every one fills exactly the union of its style's two sheets, i.e. a whole ballot recorded on one row (likely duplicated or remade ballots), so treating each as a one-sheet voter is correct; they are not halves of split voters. `_summary.csv` reports them as `n_rare_fingerprint_sheets` / `n_rare_fingerprint_full_ballot`.

## 2021 Coordinated (CORA)

* Obtained via CORA disclosure.
* ID columns include `PrecinctPortion`. No `CountingGroup`.
* **Pipeline note**: 2021 also has per-ballot-style summary rows where `TabulatorNum` is `NaN` and the ballot-style code is stuffed into `CvrNumber`. The cleaner drops rows with `NaN` `TabulatorNum`.

## 2020 General (CORA)

* Obtained via CORA disclosure.
* High-turnout presidential cycle.
* Partisan contests include third-row party abbreviations.

## 2019 Coordinated (CORA)

* Obtained via CORA disclosure.
* ID columns include `PrecinctPortion`. Earliest vintage in the archive.

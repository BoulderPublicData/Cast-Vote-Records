# Boulder County Cast Vote Records, 2017–2026

A liberated, documented, reproducible archive of ballot-level Cast Vote Records (CVRs) from Boulder County, Colorado. It covers **every general and coordinated election from the 2017 Coordinated through the 2026 General, plus the 2018, 2024 and 2026 June Primaries and the 2024 Presidential Primary**. The 2020 and 2022 primaries are not included. The wide-format CSVs in `data/processed/cast-vote-records/` (one per election, named by the same lowercase `{year}-{type}` key as [Election-Results](https://github.com/BoulderPublicData/Election-Results), e.g. `2024-general` or `2024-presidential-primary`) are ready for pandas, R, or any tool that reads CSVs. The source files in `data/original/` (XLSX, and CSV for 2017 and 2018) are the unmodified originals, released by the Boulder County Clerk and Recorder or obtained through Colorado Open Records Act (CORA) requests.

Architecture, design decisions, and contribution guidelines live in [`AGENTS.md`](AGENTS.md).

## What is a Cast Vote Record?

When a paper ballot goes through the County's scanner, the voting system records which bubbles it detected. That electronic record, for one ballot sheet, is a **Cast Vote Record**. A CVR file lists every ballot in an election, one row per sheet, with a 1 or 0 for every choice in every contest on that ballot.

A **Statement of Votes** (SoV) is the official results report: vote totals per contest, candidate and precinct. It tells you *how many* people voted for each choice. A CVR tells you *which choices were made together on the same ballot*: how many voters who chose X also chose Y, how often people skip down-ballot races, how ranked-choice rankings combine. The SoV is the official count. Treat the CVRs as a research dataset that should, and here does, add up to it (see [Accuracy checks](#accuracy-checks)).

## What's in here

Fourteen processed per-voter CSVs, one per election, built from fourteen of the sixteen original files (the other two, a CORA copy of the 2023 file and the 2024 General post-recount CVR, are archived but not processed; see below). **Each row is one voter**: when a ballot had two sheets, both rows of the original are merged into one. Beside each per-voter CSV, an **aggregate side table** (`<election>-aggregate-rows.csv`; every election except the 2024 Presidential Primary, which has none) holds the rows in which the County summed several ballots for privacy; per-voter plus aggregate marks give the official totals.

| Per-voter CSV | Source | Rows in original | Aggregate rows (side table) | Ballot sheets kept | Voters | Redacted ballots kept | Sheets per ballot |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [2017 Coordinated per-voter CSV](data/processed/cast-vote-records/2017-coordinated-county-wide-by-voter.csv) | CORA (CSV) | 94,503 | [23](data/processed/cast-vote-records/2017-coordinated-aggregate-rows.csv) | 94,480 | 94,480 | 0 | one |
| [2018 Primary per-voter CSV](data/processed/cast-vote-records/2018-primary-county-wide-by-voter.csv) | CORA (CSV) | 85,004 | [27](data/processed/cast-vote-records/2018-primary-aggregate-rows.csv) | 84,977 | 84,977 | 0 | one; no City of Boulder contests |
| [2018 General per-voter CSV](data/processed/cast-vote-records/2018-general-county-wide-by-voter.csv) | CORA | 349,870 | [75](data/processed/cast-vote-records/2018-general-aggregate-rows.csv) | 349,795 | **176,545** | 0 | **two** for nearly every style |
| [2019 Coordinated per-voter CSV](data/processed/cast-vote-records/2019-coordinated-county-wide-by-voter.csv) | CORA | 115,068 | [12](data/processed/cast-vote-records/2019-coordinated-aggregate-rows.csv) | 115,056 | 115,056 | 0 | one |
| [2020 General per-voter CSV](data/processed/cast-vote-records/2020-general-county-wide-by-voter.csv) | CORA | 205,845 | [49](data/processed/cast-vote-records/2020-general-aggregate-rows.csv) | 205,796 | 205,796 | 0 | one |
| [2021 Coordinated per-voter CSV](data/processed/cast-vote-records/2021-coordinated-county-wide-by-voter.csv) | CORA | 108,381 | [18](data/processed/cast-vote-records/2021-coordinated-aggregate-rows.csv) | 108,363 | 108,363 | 0 | one |
| [2022 General per-voter CSV](data/processed/cast-vote-records/2022-general-county-wide-by-voter.csv) | CORA | 320,580 | [37](data/processed/cast-vote-records/2022-general-aggregate-rows.csv) | 320,543 | **162,714** | 1 | **two** for nearly every style |
| [2023 Coordinated per-voter CSV](data/processed/cast-vote-records/2023-coordinated-county-wide-by-voter.csv) | [2023 County download](https://assets.bouldercounty.gov/wp-content/uploads/2023/11/Redacted-2023Coordinated-CVR.xlsx) | 118,787 | [18](data/processed/cast-vote-records/2023-coordinated-aggregate-rows.csv) | 118,769 | 118,769 | 100 | one |
| [2024 Presidential Primary per-voter CSV](data/processed/cast-vote-records/2024-presidential-primary-county-wide-by-voter.csv) | [2024 Presidential Primary County download](https://assets.bouldercounty.gov/wp-content/uploads/2024/03/CVR-2024PPE-Final.xlsx) | 94,038 | 0 | 94,038 | 94,038 | 38 | one; no City of Boulder contests |
| [2024 Primary per-voter CSV](data/processed/cast-vote-records/2024-primary-county-wide-by-voter.csv) | [2024 Primary County download](https://assets.bouldercounty.gov/wp-content/uploads/2024/07/2024-Boulder-County-June-Primary-Election-CVR.xlsx) | 65,790 | [3](data/processed/cast-vote-records/2024-primary-aggregate-rows.csv) | 65,787 | 65,787 | 1,012 | one; no City of Boulder contests |
| [2024 General per-voter CSV](data/processed/cast-vote-records/2024-general-county-wide-by-voter.csv) | [2024 General County download](https://assets.bouldercounty.gov/wp-content/uploads/2025/01/2024-Boulder-County-General-Redacted-Cast-Vote-Record.xlsx) | 384,444 | [60](data/processed/cast-vote-records/2024-general-aggregate-rows.csv) | 384,384 | **193,005** | 0 | **two** for every style |
| [2025 Coordinated per-voter CSV](data/processed/cast-vote-records/2025-coordinated-county-wide-by-voter.csv) | [2025 County download](https://assets.bouldercounty.gov/wp-content/uploads/2025/12/Redacted-CVR-PUBLIC.xlsx) | 121,540 | [3](data/processed/cast-vote-records/2025-coordinated-aggregate-rows.csv) | 121,537 | 121,537 | 1,008 | one |
| [2026 Primary per-voter CSV](data/processed/cast-vote-records/2026-primary-county-wide-by-voter.csv) | [2026 Primary County download](https://assets.bouldercounty.gov/wp-content/uploads/2026/07/2026P-Redacted-CVR-Public.xlsx) | 100,360 | [5](data/processed/cast-vote-records/2026-primary-aggregate-rows.csv) | 100,355 | 100,355 | 2,898 | one; no City of Boulder contests |
| [2026 General per-voter CSV](data/processed/cast-vote-records/2026-general-county-wide-by-voter.csv) | [2026 General County download](https://assets.bouldercounty.gov/wp-content/uploads/2026/12/Redacted-2026G-CVR-Public.xlsx) | 354,314 | [9](data/processed/cast-vote-records/2026-general-aggregate-rows.csv) | 354,305 | **183,568** | 12,236 | **two** in 28 of 29 styles; 12,187 redacted sheets stay unpaired (see [Privacy and redaction](#privacy-and-redaction)) |

How to read the columns:

* **Rows in original**: rows in the County's file, below its header.
* **Aggregate rows (side table)**: rows that sum several ballots for privacy (see below). They are not voters, so they are left out of the per-voter CSV and published in the side table the number links to.
* **Ballot sheets kept**: the rows that remain after setting aside aggregates.
* **Voters**: sheets merged per voter.

Every file covers the whole county; filter to a jurisdiction yourself (recipe below). The 2018, 2024 and 2026 Primaries are partisan state primaries, and the 2024 Presidential Primary has only the two party presidential contests; none has City of Boulder municipal contests. Their countywide rows are all retained.

Exact counts, including the sheet-count distribution and merge diagnostics, are in [`data/processed/cast-vote-records/_summary.csv`](data/processed/cast-vote-records/_summary.csv) and the latest [audit summary](data/audit/summary.md). `data/original/2023-CVR.xlsx` is the CORA copy of the 2023 file. It holds the same ballots in a different row order, so it is archived but not processed. `data/original/2024-General-Recount-CVR.xlsx` is the County's post-recount CVR for the 2024 General: only the 25,438 sheets in the December 2024 recounts (Erie Council District 1, Superior Trustee), so it is archived too, and `2024-general` stays the countywide pre-recount file ([details](docs/methodology.md#sources)).

A sample of the 2023 Coordinated: four City of Boulder voters and one redacted ballot (most contest columns omitted):

| `_ID/CvrNumber` | `_ID/TabulatorNum` | `_ID/BallotType` | `_ID/n_sheets` | `_ID/voter_id` | `_ID/redacted` | `City of Boulder Mayoral Candidates (…)::Aaron Brockett(1)` | `City of Boulder Ballot Issue 2A (…)::Yes/For` |
| --- | ---: | --- | ---: | --- | --- | ---: | ---: |
| 1492 | 101 | DS-01 | 1 | 101-4-1 | False | 0 | 1 |
| 1573 | 101 | DS-01 | 1 | 101-4-2 | False | 0 | 1 |
| 1516 | 101 | DS-01 | 1 | 101-4-3 | False | 0 | 1 |
| 1592 | 101 | DS-01 | 1 | 101-4-4 | False | 0 | 1 |
| RCV Redacted & Randomly Sorted | (blank) | DS-01 | 1 | redacted-00001 | True | 0 | (blank) |

Cell values: `1` = the scanner detected a mark in the bubble; `0` = the bubble was on the ballot for this style and was not marked; blank = the contest was not on this voter's ballot style. Read `_ID/BallotType` as text (`dtype={"_ID/BallotType": str}`) or `"01"` becomes `1`. The full data dictionary is in [`docs/data-dictionary.md`](docs/data-dictionary.md); pandas, R and SQL slicing recipes are in [`docs/filter-pivot-recipes.md`](docs/filter-pivot-recipes.md).

### Derived files (cluster analysis)

[`clusters.ipynb`](clusters.ipynb) groups City of Boulder voters with similar ballots (UMAP + HDBSCAN) and writes:

* `data/processed/clusters/<election>-ballots-with-clusters.csv`: the City of Boulder voters of that election, with a `cluster` column (`-1` = noise, i.e. not in any cluster) and the 2-D plot coordinates `umap_x`, `umap_y`. Join to the per-voter CSV on `_ID/voter_id`.
* `data/processed/clusters/<election>-cluster-profiles.csv`: one row per cluster; `n_ballots` (the number of voters in the cluster), then the share of the cluster's eligible voters who marked each choice.
* `data/processed/clusters/city-of-boulder-cluster-smallmultiples.png`: the figure below.
* `data/processed/clusters/<election>-umap-embeddings.csv`: every voter's UMAP coordinates, both the 10-D ones HDBSCAN clusters (`cluster_umap_0`…`cluster_umap_9`) and the 2-D plot ones (`umap_x`, `umap_y`). The notebook reuses them instead of re-running UMAP when its input, seed, parameters and packages are unchanged.
* `data/processed/clusters/<election>-umap-clusters.png`: one panel of that figure on its own, larger, with the same colors, cluster ids and legend (one per clustered election).
* `data/processed/clusters/provenance.csv`: for every derived file, the SHA-256 of the input CSV and of the output, the random seed, the parameters, and the package versions.

The primaries (2018, 2024 Presidential, 2024 and 2026) have no City of Boulder contests, so they have no cluster files. Redacted ballots are left out of the clustering.

![Ten scatter-plot panels in a four-column grid, one per Boulder County general or coordinated election from 2017 to 2026, each showing City of Boulder voters projected to two dimensions with UMAP. Points are colored by HDBSCAN cluster, with each cluster's id printed at its center and noise shown as hollow rings. The 2018, 2024 and 2026 Primaries and the 2024 Presidential Primary are not shown because they had no City of Boulder contests.](data/processed/clusters/city-of-boulder-cluster-smallmultiples.png)

*Figure: City of Boulder voter clusters by election. Colors mark each election's eight largest clusters in size order (blue = largest); smaller clusters are black; hollow rings are noise. Numbers are cluster ids, matching the `cluster` column. Positions are only meaningful within a panel.*

## Privacy and redaction

To protect ballot secrecy, the County alters some rows before publishing a CVR:

* **Redacted single ballots.** For ballots in small ballot styles, the County blanks the identifiers that locate a ballot in the scanning sequence (`TabulatorNum`, `BatchId`, `RecordId`, `ImprintedId`). It writes `Redacted` or `RCV Redacted & Randomly Sorted` in `CvrNumber`, but leaves the marks. These rows are **kept** and flagged `_ID/redacted = True`: 17,293 across all elections (12,236 of them in the 2026 General, 2,898 in the 2026 Primary). In 2023, the 100 redacted rows hold only the mayoral ranked-choice contest. **In the 2026 General, a two-sheet election, 12,187 redacted sheets can't be paired with the same voter's other sheet** (they have no scan position), so each stays its own row: the 183,568 per-voter rows overstate the number of voters by roughly 6,100. Treat redacted rows there as sheets, not voters.
* **Aggregate rows.** For the smallest groups, the County sums several ballots into one row. Such a row is not one voter, so it is **left out of the per-voter CSV** and published in the election's **aggregate side table**, `<election>-aggregate-rows.csv`: 339 rows across all elections, with their marks as counts, their `CvrNumber` label, `_ID/n_ballots` when the label says how many ballots were summed, and `_ID/aggregate = True`. Their marks are in the official results, so analyses of vote totals should add them. In 2017 and the 2018 Primary, `CvrNumber` lists the CVR numbers of the ballots summed into the row (23 rows holding 249 ballots, and 27 holding 374); 2025 and 2026 Primary labels say "Consolidated N Ballots" (2026 Primary: 5 rows holding 68 ballots); the 2026 General's say "Consolidated N Ballot Cards" (9 rows holding 97 cards, i.e. sheets, not ballots); the other years give no count.

This repository republishes only what the County released. It never re-creates a blanked identifier and never restores the scan order of redacted ballots. **Re-identification caveat:** a ballot style used by only a few voters is, by definition, a small group. Combining `_ID/BallotType`, `_ID/PrecinctPortion`, a voter's full pattern of choices, and outside knowledge could narrow a row to a handful of people, and `_ID/ImprintedId` (also `_ID/voter_id`) is the number printed on the paper ballot. **Do not use this data to try to identify voters.** Details are in [`docs/methodology.md` § Redaction](docs/methodology.md#redaction).

## Glossary

* **Cast Vote Record (CVR)**: the voting system's record of the marks it read on one ballot sheet.
* **Sheet (card)**: one physical piece of paper. Long ballots use two sheets (the 2022 and 2024 Generals), and Dominion exports one row per sheet. This dataset merges them into one row per voter (`_ID/n_sheets`).
* **Ballot style** (`_ID/BallotType`): which set of contests a ballot contains, determined by where the voter lives (city, school district, special districts). Dominion calls it "BallotType"; standards documents call it ballot style.
* **Voter row**: one row of a processed CSV, i.e. all the sheets of one returned ballot.
* **RCV (ranked-choice voting)**: voters rank candidates instead of choosing one. Each candidate × rank is its own column, e.g. `Aaron Brockett(2)` = Brockett ranked second. The 2023 City of Boulder mayoral race is the only RCV contest here.
* **Undervote**: a voter left a contest on their ballot blank, or marked fewer choices than allowed. All of that contest's cells are `0`, and that is different from blank cells (contest not on the ballot).
* **Overvote**: more choices marked than allowed (e.g. two candidates in a vote-for-one race). In these exports **no contest ever has more marks than its limit**, so an overvoted contest appears to have been recorded as all `0`s. It cannot be told apart from an undervote here.
* **Redacted ballot / aggregate row**: see [Privacy and redaction](#privacy-and-redaction).
* **Statement of Votes (SoV)**: the official per-precinct results report.
* **CORA**: the Colorado Open Records Act, the public-records law under which the 2017–2022 files were obtained.

## Movement context

Boulder County publishes its CVRs because Colorado statute requires risk-limiting audits (RLAs) of every machine-tabulated election. The General Assembly authorized RLAs in 2009 under [C.R.S. § 1-7-515 (Secretary of State RLA FAQ)](https://www.coloradosos.gov/pubs/elections/RLA/faqs.html). The [2017 Coordinated Election (NPR coverage)](https://www.npr.org/2017/11/22/566039611/colorado-launches-first-in-the-nation-post-election-audits) was the first statewide RLA anywhere in the United States. The Colorado Department of State's [`cdos-rla/colorado-rla` audit software](https://github.com/cdos-rla/colorado-rla) ingests these same Dominion XLSX exports. In the civic-data tradition, this is a public dataset that exists *because* an open-government law required it.

## Load

### pandas

```python
import pandas as pd

df = pd.read_csv(
    "data/processed/cast-vote-records/2023-coordinated-county-wide-by-voter.csv",
    dtype={"_ID/BallotType": str},
    low_memory=False,
)
# Filter to City of Boulder voters: any contest column that names the city is non-blank
city_cols = [c for c in df.columns if "City of Boulder" in c]
city = df[df[city_cols].notna().any(axis=1)]
```

### R / tidyverse

```r
library(readr); library(dplyr)
df <- read_csv("data/processed/cast-vote-records/2023-coordinated-county-wide-by-voter.csv",
               col_types = cols(`_ID/BallotType` = col_character()),
               show_col_types = FALSE)
city_cols <- grep("City of Boulder", names(df), value = TRUE)
city <- df |> filter(if_any(all_of(city_cols), \(x) !is.na(x)))
```

### DuckDB

```sql
SELECT * FROM read_csv('data/processed/cast-vote-records/2023-coordinated-county-wide-by-voter.csv',
                       types = {'_ID/BallotType': 'VARCHAR'}) LIMIT 5;
```

More recipes, including wide→long pivots, cross-election pools, and undervote-vs-ineligible, are in [`docs/filter-pivot-recipes.md`](docs/filter-pivot-recipes.md).

## Accuracy checks

`python -m scripts.reconcile` re-reads every original with an independent parser and checks the published files against it. It fails if any of these differ: row counts, aggregate counts, Σ `n_sheets`, unique `voter_id`, the mark total of every contest-choice column, or the aggregate side table's rows, ballot counts and column totals.

With `--sov` it also checks against the official Boulder County Statement of Votes, using the CSVs in [BoulderPublicData/Election-Results](https://github.com/BoulderPublicData/Election-Results), and **fails on any difference**. For every contest-choice whose name matches (after dropping `(Vote For=N)`, normalizing hyphens and spaces, and ignoring case), the marks in the per-voter CSV plus the marks in the aggregate side table must equal the SoV votes summed over precincts. About half of each election's choices match by name; `Yes/For` vs `Yes`, write-ins and RCV rank columns are not compared. The per-voter rows alone come to about 96–99.98% of the SoV; with the aggregates, every matched choice in 2017, 2018 General, 2019, 2020, 2021, 2022, 2025 and 2026 General (101 choices) is exact.

The only allowed differences are listed, with the exact difference, a reason and evidence, in [`data/lookups/sov-exceptions.csv`](data/lookups/sov-exceptions.csv). Today they are recounts and one upstream double count: the 2024 General CVR is from before the December 2024 recounts, while the SoV for Erie Council District 1 and Superior Trustee is the County's amended post-recount count (four choices off by one); the 2023 City of Boulder council CVR is from before the 2023 recount (seven choices off by one or two, once Election-Results uses the recount SoV); and Election-Results counts one Louisville Ward 2 precinct group twice (two choices, until its fix merges). An exception that no longer applies is reported and does not fail the run. The primaries have no Statement of Votes in Election-Results yet, so they are checked only against their own originals. The latest report is [`data/audit/reconcile.md`](data/audit/reconcile.md).

## Provenance and refresh

Every file in `data/original/` is hashed in [`data/original/manifest.json`](data/original/manifest.json) with a SHA-256 and byte count, plus when it was retrieved or obtained and when the County saved the workbook. `fetch` verifies the hashes on every run. [`data/processed/cast-vote-records/provenance.csv`](data/processed/cast-vote-records/provenance.csv) joins each processed CSV back to its source file (URL, hash, dates). The audit report in [`data/audit/summary.md`](data/audit/summary.md) is regenerated on every `python -m scripts.audit` run.

The Boulder County Clerk publishes a new CVR within about two months of every election. To pull the latest:

```bash
git lfs pull                       # originals + processed CSVs are Git LFS objects
uv sync                            # core pipeline (uv.lock pins every version)
uv run python -m scripts.pipeline  # fetch (verify hashes) → clean → audit
uv run python -m scripts.pipeline reconcile
```

To opt into scheduled refresh PRs via GitHub Actions, rename [the disabled refresh workflow](.github/workflows/refresh.yml.disabled) to `refresh.yml`.

## Quickstart for analysts

```bash
git clone https://github.com/BoulderPublicData/Cast-Vote-Records
cd Cast-Vote-Records
git lfs pull                            # fetch the xlsx + processed CSVs
uv sync --extra analysis                # or: pip install -r requirements.txt
uv run jupyter notebook clusters.ipynb  # twin-path UMAP + HDBSCAN small-multiples
```

The analysis notebook ([`clusters.ipynb`](clusters.ipynb)) runs the McInnes two-pass UMAP + HDBSCAN pipeline on every processed CSV and renders the small-multiples figure above.

## Citation

Please cite the release or commit you used. Machine-readable citation metadata is in [`CITATION.cff`](CITATION.cff); GitHub's "Cite this repository" button reads it.

```bibtex
@misc{keegan_boulder_cvr,
  author  = {Keegan, Brian C.},
  title   = {Boulder County Cast Vote Records, 2017--2026},
  year    = {2026},
  version = {0.7.0},
  url     = {https://github.com/BoulderPublicData/Cast-Vote-Records},
  note    = {Compiled from publicly posted and CORA-disclosed Dominion CVR exports by the Boulder County Clerk and Recorder. Cite the commit hash you used.}
}
```

## License

* **Code** (pipeline, tests, notebook, docs prose): [MIT](LICENSE).
* **Data** (xlsx originals + processed CSVs): public-record release by the Boulder County Clerk and Recorder; redistributed here under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) with attribution to the County.

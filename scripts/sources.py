"""Manifest of every CVR processed by the pipeline.

Each :class:`CvrSource` names one election's CVR file in ``data/original/``
and records its provenance (CORA disclosure or public URL). When a new
election becomes available, append a new entry; the CLI picks it up
automatically.
"""

from __future__ import annotations

from dataclasses import dataclass

ELECTION_TYPES: tuple[str, ...] = ("general", "primary", "coordinated", "presidential_primary")
"""Shared election-type vocabulary with Election-Results. ``presidential_primary``
is the March presidential preference primary (2024), distinct from the June
state ``primary``."""


def election_key_for(year: int, election_type: str) -> str:
    """``{year}-{type}`` with underscores as hyphens: ``2024-general``,
    ``2024-presidential-primary``."""
    return f"{year}-{election_type.replace('_', '-')}"


@dataclass(frozen=True)
class CvrSource:
    """One election's CVR file and provenance."""

    election_key: str
    """``{year}-{election_type}``, lowercase, underscores as hyphens (e.g.
    ``2023-coordinated``, ``2024-presidential-primary``; see
    :func:`election_key_for`): the same key format as
    BoulderPublicData/Election-Results. Used in output
    filenames, ``_summary.csv``/``provenance.csv`` and the CLI ``-e`` flag."""

    year: int
    election_type: str
    """One of :data:`ELECTION_TYPES`: ``coordinated`` (odd-year, municipal),
    ``general``, ``primary`` or ``presidential_primary``."""

    filename: str
    """Filename inside ``data/original/`` (not a path)."""

    public_url: str | None
    """Direct download URL on ``assets.bouldercounty.gov`` if the County has
    posted this CVR publicly; ``None`` if the file came from a Colorado Open
    Records Act (CORA) disclosure and is not on the County website."""

    source_page: str | None = None
    """The County's ``bouldercounty.gov/elections/by-year/<year>-election/``
    page that links ``public_url``; ``None`` for CORA files."""

    notes: str = ""

    obtained_at: str = ""
    """For CORA disclosures: the date the County released the file, entered by
    hand from the CORA response (ISO 8601). Blank when not recorded; the
    manifest's ``first_committed_at`` is then the best available upper bound."""


CORA_REQUEST = "C000518-121923"
"""Boulder County Open Records Center request that released the 2018 Primary
and 2019–2022 CVRs on 2023-12-19. It asked for the 2018 General; the County
released the 2018 Primary instead."""

CORA_REQUEST_2026 = "C000636-102626"
"""Boulder County Open Records Center request (made 2026-10-26, released
2026-10-30) for the 2017 Coordinated CVR (CSV) and the 2018 General CVR."""


@dataclass(frozen=True)
class ArchivedOriginal:
    """A file kept in ``data/original/`` for provenance but not processed."""

    filename: str
    notes: str
    obtained_at: str = ""
    public_url: str | None = None
    """Direct download URL if the County posted the file; ``scripts.fetch``
    downloads it when missing, as for :class:`CvrSource`."""
    source_page: str | None = None


ARCHIVED_ORIGINALS: tuple[ArchivedOriginal, ...] = (
    ArchivedOriginal(
        "2023-CVR.xlsx",
        notes=(
            "CORA copy of the 2023 Coordinated CVR. Same 118,787 rows, columns "
            "and ballots as the public 2023-Coordinated-CVR.xlsx: the two files "
            "hold an identical multiset of rows once CvrNumber (a row sequence "
            "number) is ignored, but in a different row order, and the workbook "
            "was re-saved 2023-12-01 (public copy: 2023-11-28). Not processed, "
            "because it would duplicate the public file; kept so the CORA "
            "release is archived."
        ),
    ),
    ArchivedOriginal(
        "2024-General-Recount-CVR.xlsx",
        notes=(
            "2024 General post-recount CVR, posted by the County as "
            "2024-Boulder-County-General-Recount-Redacted-Cast-Vote-Record.xlsx "
            '(workbook title "2024 Boulder County GE Recounts"). 25,438 sheets '
            '(8 "Redacted and Aggregated" rows): only the ballots included in the '
            "2024-12-03/04 recounts (Town of Erie Council Member District 1, Town "
            "of Superior Trustee; State House District 19 did not change), not the "
            "whole county. In NIST CDF terms "
            "(SP 1500-103 §3.3) it corresponds to the *modified* snapshot. Not "
            "processed: 2024-general is the pre-recount countywide CVR. Its kept "
            "plus aggregate marks equal the County's amended Statement of Votes "
            "for every name-matched choice of both recounted contests (see "
            "data/lookups/sov-exceptions.csv)."
        ),
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2025/01/2024-Boulder-County-General-Recount-Redacted-Cast-Vote-Record.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2024-election/",
    ),
)
"""Originals that are archived but deliberately not in :data:`SOURCES`."""


SOURCES: tuple[CvrSource, ...] = (
    CvrSource(
        "2017-coordinated",
        2017,
        "coordinated",
        "2017_Coordinated_Election_Public_CVR.csv",
        public_url=None,
        notes=(
            "CORA request C000636-102626 (Boulder County Open Records Center, "
            "requested 2026-10-26, released 2026-10-30) as CSV (the same four-row Dominion "
            "export as the xlsx files). The bouldercounty.gov 2017 by-year page lists no CVR "
            "(checked 2026-10-30). Aggregate rows list their summed CVR numbers "
            "in CvrNumber."
        ),
        obtained_at="2026-10-30",
    ),
    CvrSource(
        "2018-primary",
        2018,
        "primary",
        "2018_Primary_Election_Public_CVR.csv",
        public_url=None,
        notes=(
            "CORA request C000518-121923 (Boulder County Open Records Center), "
            "released 2023-12-19 as 2018_Primary_Election_Public_CVR.csv in place "
            "of the requested 2018 General. Partisan state primary; no City of "
            "Boulder contests. Countywide rows retained. Aggregate rows list their "
            "summed CVR numbers in CvrNumber."
        ),
        obtained_at="2023-12-19",
    ),
    CvrSource(
        "2018-general",
        2018,
        "general",
        "2018-CVR.xlsx",
        public_url=None,
        notes=(
            "CORA request C000636-102626 (Boulder County Open Records Center, "
            "requested 2026-10-26, released 2026-10-30). "
            "The bouldercounty.gov 2018 by-year page lists no CVR (checked "
            "2026-10-30). The workbook's second sheet (Supplemental Info) is "
            "not read."
        ),
        obtained_at="2026-10-30",
    ),
    CvrSource(
        "2019-coordinated",
        2019,
        "coordinated",
        "2019-CVR.xlsx",
        public_url=None,
        notes=(
            "CORA request C000518-121923 (Boulder County Open Records Center), "
            "released 2023-12-19 as 2019_Coordinated_Election_Public_CVR.xlsx. The bouldercounty.gov by-year pages "
            "list no CVR for 2019–2022 (checked 2026-10-26)."
        ),
        obtained_at="2023-12-19",
    ),
    CvrSource(
        "2020-general",
        2020,
        "general",
        "2020-CVR.xlsx",
        public_url=None,
        notes=(
            "CORA request C000518-121923 (Boulder County Open Records Center), "
            "released 2023-12-19 as 2020_General_Election_Public_CVR.xlsx. The bouldercounty.gov by-year pages "
            "list no CVR for 2019–2022 (checked 2026-10-26)."
        ),
        obtained_at="2023-12-19",
    ),
    CvrSource(
        "2021-coordinated",
        2021,
        "coordinated",
        "2021-CVR.xlsx",
        public_url=None,
        notes=(
            "CORA request C000518-121923 (Boulder County Open Records Center), "
            "released 2023-12-19 as 2021_Coordinated_Election_Public_CVR.xlsx. The bouldercounty.gov by-year pages "
            "list no CVR for 2019–2022 (checked 2026-10-26)."
        ),
        obtained_at="2023-12-19",
    ),
    CvrSource(
        "2022-general",
        2022,
        "general",
        "2022-CVR.xlsx",
        public_url=None,
        notes=(
            "CORA request C000518-121923 (Boulder County Open Records Center), "
            "released 2023-12-19 as 2022_General_Election_Public_CVR.xlsx. The bouldercounty.gov by-year pages "
            "list no CVR for 2019–2022 (checked 2026-10-26)."
        ),
        obtained_at="2023-12-19",
    ),
    CvrSource(
        "2023-coordinated",
        2023,
        "coordinated",
        "2023-Coordinated-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2023/11/Redacted-2023Coordinated-CVR.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2023-election/",
        notes="First publicly posted Boulder County CVR.",
    ),
    CvrSource(
        "2024-presidential-primary",
        2024,
        "presidential_primary",
        "2024-Presidential-Primary-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2024/03/CVR-2024PPE-Final.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2024-election/",
        notes=(
            "Presidential primary (2024-03-05), posted as CVR-2024PPE-Final.xlsx. "
            "Two contests (President of the United States, DEM and REP); no City "
            "of Boulder contests (City-level analyses skip it). Countywide rows "
            "retained. BallotType is the party (DEM/REP)."
        ),
    ),
    CvrSource(
        "2024-primary",
        2024,
        "primary",
        "2024-Primary-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2024/07/2024-Boulder-County-June-Primary-Election-CVR.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2024-election/",
        notes=(
            "Partisan state primary; no City of Boulder contests (City-level "
            "analyses skip it). Countywide rows retained."
        ),
    ),
    CvrSource(
        "2024-general",
        2024,
        "general",
        "2024-General-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2025/01/2024-Boulder-County-General-Redacted-Cast-Vote-Record.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2024-election/",
        notes=(
            "Pre-recount version. In NIST CDF terms (SP 1500-103 §3.3) this is "
            "the *interpreted* snapshot; the County also published a separate "
            "post-recount CVR that would correspond to the *modified* snapshot "
            "(adjudication-driven changes). The pre-recount version is the input "
            "most other published analyses use; the post-recount file is archived "
            "unprocessed as 2024-General-Recount-CVR.xlsx."
        ),
    ),
    CvrSource(
        "2025-coordinated",
        2025,
        "coordinated",
        "2025-Coordinated-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2025/12/Redacted-CVR-PUBLIC.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2025-election/",
        notes="",
    ),
    CvrSource(
        "2026-primary",
        2026,
        "primary",
        "2026-Primary-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2026/07/2026P-Redacted-CVR-Public.xlsx",
        source_page="https://bouldercounty.gov/elections/by-year/2026-election/",
        notes=(
            "Partisan state primary (2026-06-30), posted 2026-07-23 as "
            "2026P-Redacted-CVR-Public.xlsx; no City of Boulder contests (City-level "
            "analyses skip it). Countywide rows retained."
        ),
    ),
    CvrSource(
        "2026-general",
        2026,
        "general",
        "2026-General-CVR.xlsx",
        public_url="https://assets.bouldercounty.gov/wp-content/uploads/2026/12/Redacted-2026G-CVR-Public.xlsx",
        source_page="https://bouldercounty.gov/elections/results/",
        notes=(
            "General election (2026-11-03), posted December 2026 as "
            "Redacted-2026G-CVR-Public.xlsx on the County's current results page. "
            "Includes the ranked-choice City of Boulder mayoral race."
        ),
    ),
)


def get_source(election_key: str) -> CvrSource:
    """Return the :class:`CvrSource` for ``election_key`` or raise ``KeyError``.

    An old-style key (``2024-General``) raises with a hint naming the new one.
    """
    for src in SOURCES:
        if src.election_key == election_key:
            return src
    lowered = election_key.lower()
    if any(src.election_key == lowered for src in SOURCES):
        raise KeyError(f"{election_key!r}: election keys are lowercase now; use {lowered!r}")
    known = ", ".join(s.election_key for s in SOURCES)
    raise KeyError(f"{election_key!r} is not a known election ({known})")


def sources_for_years(years) -> tuple[CvrSource, ...]:
    """Every source whose ``year`` is in ``years``."""
    years = {int(y) for y in years}
    return tuple(s for s in SOURCES if s.year in years)

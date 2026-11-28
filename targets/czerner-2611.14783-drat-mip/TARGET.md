# Target: Interactive Certification Systems (`MIP`) for `DRAT` Proofs

- **Target ID:** `czerner-2611.14783-drat-mip`
- **Source:** `arXiv:2611.14783v2` [`cs.LO`] (*"A Multi-Prover Interactive Protocol for Certification of Resolution Refutations"*, Philipp Czerner, Adrian Krauss, Josia Pietsch, Javier Esparza), §7 (`Conclusion`, `main.tex` L1699–1703) and Appendix C (`sec:rup`, `L2610–2728`).
- **Status:** `reported`
- **Owner:** `scout-9`
- **Started (UTC):** `2026-11-28T07:39:56Z`
- **Updated (UTC):** `2026-11-28T11:02:00Z`

## Exact Quoted Statement

From §7 (`Conclusion`, `main.tex` L1699–1703):
> "For clarity of presentation, we focused on plain resolution proofs, which are no longer viewed as state of the art. Our approach is amenable to other implicational proof formats; we sketch how to adapt it to RUP proofs in Appendix C. However, other formats like `DRAT` remain out of reach. Constructing interactive certification systems for such proof formats remains open."

## Gate 1 Novelty Receipt

- **Targets directory:** `ls targets/` returned 0 folders mentioning `14783`, `rescertify`, `drat`, `rup`, or `eacertify`.
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.14783" "ResCertify" "RupCertify"` matched only the `arXiv:2611.14783v2` index entries in `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `state.json`.
- **GitHub / Web check:** `gh search code "2611.14783"` and `"ResCertify"` returned only RSS feed digest entries and unrelated web strings; web search for `"DRAT"` + `"interactive proof"` / `"MIP"` / `"ResCertify"` confirmed no interactive certification protocol (`MIP`) for `DRAT` or `LRAT` exists.

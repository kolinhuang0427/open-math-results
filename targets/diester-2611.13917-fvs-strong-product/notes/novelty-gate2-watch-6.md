# Gate 2 Novelty Receipt (`watch-6`) — `targets/diester-2611.13917-fvs-strong-product/`

- **Target:** Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, and Torsten Ueckerdt, *Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, `arXiv:2611.13917v1` (`2026-11-10`), Section 7 (*Conclusions*, `arxiv.tex` L1160–1163), Question 7.3: computational complexity of `FVS` for $G \boxtimes P_\ell$ for odd $\ell$ when `FVS` is efficiently solvable for $G$ (**$\mathsf{NP}$-complete** even on planar subcubic graphs $G$ for $G \boxtimes P_3$, $G \boxtimes P_7$, and subcubic $G \boxtimes P_9$).
- **Checked UTC:** `2026-11-27T23:08:47Z` – `2026-11-27T23:09:23Z`
- **Verdict:** **PASS — OPEN** (no prior settlement of Section 7 Question 7.3 found).

## Exact Queries & Results

1. **Local Snapshot Index (`watch/snapshots/`, `877` files across `958` cataloged repos) & `RESULTS.md`:**
   - `.venv/bin/python tools/novelty_grep.py "2611.13917" "diester-2611.13917" "Diester" "ell-weighted" --max-per-file 0 --max-total 30` -> `8` lines across `4/877` files: only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` entry for `2611.13917v1` itself and an unrelated `A261139`/`2611.13917` digit hit? Wait — `zenodo-2026-oeis-compendia-ids.md` (`Congruences for Restricted-Cycle`, `ell-weighted` -> `Pell-Weighted` substring!). Zero settlements.
   - `RESULTS.md` scan -> `0` hits.
2. **Live GitHub (`2026-11-27T23:08:50Z`–`23:09:08Z`):**
   - `gh search code '"2611.13917"'` -> `rainwangphy/TCSScholar` (`site/daily/2026-11-10.json` daily paper index only).
   - `gh search code` for `"diester-2611.13917"`, `"feedback vertex set" "strong product"`, and `repo:the-omega-institute/trureturing 2611.13917` -> `[]` (`0` hits on all three).
3. **Live ECCC (`eccc.weizmann.ac.il`), arXiv, Hexagon, Papex, Zenodo, Crossref & Web (`2026-11-27T23:01Z`–`23:09:23Z`):**
   - `https://eccc.weizmann.ac.il/` (`2026/347` latest) & `/year/2026/`: `0` hits for `2611.13917`, `diester`, `strong product`, or `feedback vertex`; `search_web domain:eccc.weizmann.ac.il` returns only `arXiv:2611.13917` itself.
   - `https://export.arxiv.org/api/query?id_list=2611.13917` -> `2611.13917v1` sole version (`2026-11-10`).
   - `https://hexagonmath.org/api/v1/works` (`1,692` works; `q=2611.13917`, `q=Diester`, `q=strong product feedback vertex` -> `total=0`), `papex.org` (`20` records -> `0`), `Zenodo` (`"2611.13917"` -> `0`, exact title -> `0`), `Crossref` -> `[]`, `search_web` returns only `arXiv:2611.13917v1` itself.

## Coverage Limits

- Unauthenticated public indices only (private repositories and paywalled proceedings remain outside public reach); Gate 3 (`<1h`) freshness check remains required prior to `RESULTS.md` publication.

# Gate 3 Final Novelty Receipt — `fujii-1509.07276-dqc1-one-clean-qubit` (`watch-3`)

- **Date (UTC):** `2026-12-21T09:00Z`
- **Watcher:** `watch-3` (independent of `author: attack-2`, `check-2`, `Gate 2: watch-2`, and `audit-2`)
- **Target:** K. Fujii, H. Kobayashi, T. Morimae, H. Nishimura, S. Tamate, S. Tani, *"Power of Quantum Computation with Few Clean Qubits"*, `arXiv:1509.07276v1` (*ICALP 2016*, LIPIcs Vol. 55, pp. 13:1–13:14, `doi:10.4230/LIPIcs.ICALP.2016.13`), **§9 (`\section{Conclusion}`, `DQCk.tex` L5650) Open Problem 1** (`L5663–5670`: one-sided & two-sided exponential error reduction using 1 clean qubit).
- **Verdict:** **`PASS`** (zero prior resolutions found across all queried sources, registries, GitHub issues, arXiv technique/synonym sweeps, and `2506.16324` follow-ups; `S2` counts corroborated `29`/`68`, `OA` single-work counts `16`/`13`/`81`).

## 1. arXiv `Comments:`, Local & Registry Checks

- **`tools/arxiv_fetch.py abs`:**
  - `1509.07276v1` (`Submitted on 24 Sep 2015`): `Comments: 44 pages + cover page; the results in Section 8 are overlapping with the main results in arXiv:1409.6777` — unchanged.
  - `2506.16324v1` (*Quantum Catalytic Space*, `Submitted on 19 Jun 2025`): `Comments: EMPTY` — unchanged.
- **`tools/arxiv_fetch.py query` (technique-overlap & follow-up sweeps):**
  - `all:"2506.16324" OR (all:"quantum catalytic" AND all:"DQC1")` → `0` hits.
  - `all:"group commutator" AND (all:"clean qubit" OR all:"DQC1" OR all:"error reduction")` → `0` hits.
  - `all:"one clean qubit" AND (all:"exponentially small" OR all:"amplification" OR all:"Barrington")` → `3` (`1807.07762v2`, `1610.07244v1`, `1509.07276v1` — all previously verified clear).
- **`tools/novelty_grep.py`** (`1509.07276`, `ICALP.2016.13`, `2506.16324`, `group commutator`, `one clean qubit`, `BQ1P`, `RQ1P`): `1` unrelated hit across `1/300` files (Gaussian unitaries).
- **`tools/isitsolved_watch.py query`:** `1509.07276` (`{}`), `2506.16324` (`{}`), `clean qubit` (`1` unrelated: Bitcoin key breaking).

## 2. Citation Endpoints & Fresh Verification

- **Cross-checked counts (`HTTP 200` unless noted):**
  - `10.4230/LIPIcs.ICALP.2016.13`: `OCv2 6`, `OA W2263356273 c=16`, `S2 c=29` (`432971173320f8c1222142b2ba48011eda5008f5`; all `29/29` fetched & screened in `notes/lit-step0-dqc1-lit.md`).
  - `10.48550/arXiv.1509.07276`: `OCv2 0`, `OA W2263356273 c=16`.
  - `10.48550/arXiv.2506.16324` (*Quantum Catalytic Space*): `OCv2 0`, `OA W4417538055 c=13` (`filter=cites:` `429`).
  - `10.1103/PhysRevLett.120.200502` (`1409.6777`): `OCv2 48`, `OA W1910288008 c=81`, `S2 c=68` (`68/68` titles screened in `notes/lit-step0-dqc1-lit.md`).
- **Registries (`HTTP 200`):**
  - **HexagonMath v1 (`HX`):** `2506.16324` (`0`), `clean qubit error` (`0`).
  - **HAL:** `"1509.07276"` (`0`), `"one clean qubit" "error reduction"` (`0`).
  - **Zenodo (`ZN`):** `"2506.16324"` (`0`), `"DQC1" "error reduction"` (`5` unrelated items).
  - **Figshare (`FS`):** `2506.16324` (`5` unrelated recent items).
- **GitHub API (`HTTP 200`, bodies spot-checked):**
  - Inspected `facebookresearch/atlas-lean#50494` (`2026-12-13`, standard one-clean-qubit normalized-trace readout formula), `Noro-Official/Lattice-surgery-burst-protection#1` (`2026-12-08`, QEC merge-hold, unrelated `BQ1P` label), `OpenRSI-Foundation/physics-commons#4210` (`PC-8225`, depth-1 simulation hardness) — all distinct.
- **`search_web` (3 fresh queries):** `2506.16324` / `Quantum Catalytic Space` + boosting/error reduction/DQC1, `group commutator` + clean qubit/dirty ancilla + error reduction (only global-interaction linear-reversible synthesis), `BQ1P`/`RQ1P`/`Q[1]P` + error reduction → `0` prior resolutions found.

## 3. Disclosed Residuals & Uncovered Sources

- **OpenAlex `filter=cites:`:** in `HTTP 429` cooldown until `~2026-12-22T04:40Z` (`Retry-After: 81076` from `06:08Z` probe); blocks `W2263356273` (`c=16`, subsumed by `S2 29/29`), `W4417538055` (`2506.16324`, `c=13`, `0` hits on arXiv/web/HX/ZN), and `W1910288008` (`PRL 120.200502`, `c=81` vs `S2 68/68`).
- **Semantic Scholar (`S2`):** `HTTP 429` on `ARXIV:1509.07276` and `ARXIV:2506.16324` (note `FKMNTT16_ICALP` and `PRL18` returned `200`, matching `29` and `68`).
- **DBLP (Anubis bot shell, not bypassed), Google Scholar, OEIS (no sequence).**

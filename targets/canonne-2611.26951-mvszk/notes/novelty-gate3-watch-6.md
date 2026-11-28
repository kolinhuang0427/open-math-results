# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/canonne-2611.26951-mvszk/`

- **Checked UTC:** `2026-11-28T13:17:12Z–13:17:53Z`
- **Target:** `arXiv:2611.26951v1` (*Verification of Statistical Properties: Redefining the Possible*, Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, Joy Qiping Yang; submitted `2026-11-20`; `[cs.CC]`), §2.1 (`main.tex` L253–255 Open Problem 2 — unconditional impossibility of a general $\mathsf{HVSZK} \to \mathsf{MVSZK}$ compiler, generic MVSZK-to-standalone tester reductions, and characterizations of silent-prover and round-causal public-coin sample-independent protocols).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`13:17:12Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Pass 2 PASS, `"written proof, internally audited"`], `notes/check-check-2.py`).
- Executed `.venv/bin/python -u targets/canonne-2611.26951-mvszk/notes/check-check-2.py` -> exit `0`, raw output:
  - `SOURCE_NUMBERING_CHECK: PASS (Definitions 1.3/1.4/1.6, Theorem 4.1/5.2, round-causal, zero private macros)`
  - `Theorem 1 exact check PASS: D1/D0 formulas, TV=1-(1-2/n)^q_sim, and telescoping verified.`
  - `Theorem 2 exact check PASS: Chebyshev bound <= 1/3 verified.`
  - `Theorem 3(2) round-causal & 2-round counterexample regression PASS: non-causal=1, causal <= s+delta=5/8.`
  - `Post-audit PASS checks: Defect 1 (silent vs leak), Defect 2 (Corollary 1 MIP), Defect 3 (threshold amp) verified.`
  - `PASS` (`MVSZK_EXIT:0`)
- Verified `RESULTS.md` (`0` overlapping claims — only `canonne-2611.26951-parallel-repetition` Open Problem 6 & `yamakami-2611.20999-1p-vs-1npd` Open Problem 2), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,511` entries / `1,243` snapshots; `0` relevant hits — regex hit only `"Open Problem 2"` on `green24-lower-hl-palomar`), and `watch/snapshots/hexagonmath-index.md` (`0`).

## Fresh `<1h` Live Registry & GitHub Checks (`13:17:13Z–13:17:53Z`)
- **arXiv API (`id_list=2611.26951`, `search_query=all:2611.26951`):** Sole version `http://arxiv.org/abs/2611.26951v1` (`2026-11-20T01:04:11Z`), no citing preprints.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.26951`):** `https://openalex.org/W7238771209`, `cited_by_count: 0` (`arXiv:2604.10819v3` on Semantic Scholar verified earlier at `12:57Z` as differentially private distribution verification only).
- **Zenodo / DataCite:** `0` hits (`2611.26951`).
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.26951`, `mvszk`) `[]`; `gh search code` (`2611.26951` — daily arXiv/RSS digests + unrelated load-test log only; `openproblem:mvszk` `[]`).
- **Sweep 53 external trackers (`12:49:57Z`):** `arr-research/arr-research.github.io`, `joshlf/pnp`, `lluiseriksson/*` — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items), Papex sitemap (`20` records):** `0` overlapping hits (`2611.26951` `0`).

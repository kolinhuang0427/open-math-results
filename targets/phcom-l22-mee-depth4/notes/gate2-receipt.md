# Gate 2 Novelty Receipt — `targets/phcom-l22-mee-depth4`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T06:55:00Z` (searches executed `2026-12-17T06:52:54Z–06:54:01Z`)
- **Target statement:** Schaefer & Umans `phcom.pdf` (Oct 5, 2008), §2.1 `[*L22]` (pp. 8–9) / Buchfuhrer & Umans (*JCSS* 77(1):142–153, 2011, `doi:10.1016/j.jcss.2010.06.011`): $\Sigma_2^p$-completeness of bounded-depth Boolean formula minimization $\mathrm{MEE}_d$ under polynomial-time **many-one** reductions for every fixed $d \ge 4$ (free top gate, top $\lor$, and top $\land$; both $\le k$ and $< k$ thresholds; leaving only $d = 3$).
- **Verdict:** **PASS** — 0 prior proofs, preprints, competing claims, or formalizations found establishing many-one $\Sigma_2^p$-completeness of $\mathrm{MEE}_d$ for $d \ge 4$.

## Sources Queried & Exact Queries

1. **Local repo & watch snapshots (`tools/novelty_grep.py`):**
   - Query: `"2610.34516"`, `"MEE_4"`, `"MEE_d"`, `"minimum equivalent expression"`, `"Buchfuhrer"` across `944` snapshot files → **0 hits**.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query` + direct claim check):**
   - `"2610.34516"` → `{}`; `"MEE_4"` → `{}`; `"minimum equivalent expression"` → `21` unrelated reports.
   - `"formula minimization"` → `open=2, outclaim=9, report=124`; `IIS-C-2459` verified via `/api/claims/2459` to be our own repo (`kolinhuang0427/open-math-results`, `hemaspaandra-1104.2312-mee-conp-classification`, different problem).

3. **`lefttosolve.com` live API:**
   - `q=2610.34516` (`total=127`), `q=minimum equivalent` (`total=41`), `q=formula minimization` (`total=5`) → **0 exact matches**.

4. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=2610.34516` → confirms `2610.34516v1` (`2026-10-25`, latest version, no v2).
   - `all:"2610.34516"` → 0 citing preprints.
   - `all:"minimum equivalent expression"` → 2 hits (`2610.34516v1`, `9907039v1` Umans 1999).
   - `all:"formula minimization" AND all:"depth"` → 0 hits.
   - `all:"minimum equivalent formula"` → 0 hits.
   - `id_list=2302.12783` (from BU11 OC citers) → *"Set-theoretic Types for Erlang"* (unrelated).

5. **OpenCitations v2 + Crossref:**
   - `doi:10.48550/arXiv.2610.34516` → **0 citations**.
   - `doi:10.1016/j.jcss.2010.06.011` (Buchfuhrer–Umans 2011) → **49 citations**; **10/10** most recent (2022–2026) resolved via Crossref (`10.1088/1742-5468/ae4588` gene regulatory networks, `10.1145/3744557` comprehension, `10.1137/22m1481579` & `10.1109/focs52979.2021.00050` MFSP ETH-hard, `10.1613/jair.1.17422` Jaakkola et al. 2025 explainability, `10.1007/s10472-024-09955-5` & `10.1016/j.apal.2024.103456` forgetting, `10.1145/3654995` SQL hints, `10.1145/3651605` provenance, `10.1137/20m1383562` constant-depth truth-table MCSP) — **0** settle many-one $\mathrm{MEE}_d$ ($d \ge 4$).

6. **GitHub live search (`gh search`):**
   - `code/issues/prs` for `"2610.34516"` → only our own `kolinhuang0427/open-math-results` (`hemaspaandra-1104.2312-mee-conp-classification/notes/novelty-gate3-watch-2.md`) and `Charlie-Wang-03/ai4math-radar` PRs `#115`/`#120` (listing dates).
   - `code/issues/prs` for `"MEE_4"` and `"MEE_d" "many-one"` → 0 relevant hits.

7. **Google Search (8 targeted queries):**
   - `"minimum equivalent expression" ("depth 4" OR "depth-4" OR "depth d" OR "bounded depth" OR "bounded-depth") "Sigma" OR "complete"`
   - `"Buchfuhrer" "Umans" "depth 4" OR "depth 3" OR "depth d" "MEE" OR "minimum equivalent" OR "formula minimization"`
   - `"2610.34516" OR ("Jaakkola" "minimum equivalent expression" OR "formula minimization")`
   - `"minimum equivalent formula" OR "MEE_d" OR "MEE_4" "depth" ("many-one" OR "Sigma_2" OR "Σ_2" OR "completeness" OR "complete")`
   - `"MEE_4" OR "MEE_d" OR "MEEd" "Sigma" OR "complete" OR "many-one"`
   - `"depth-3" OR "depth-4" "minimum equivalent" ("many-one" OR "Umans" OR "Buchfuhrer")`
   - `"SHORTEST IMPLICANT CORE" "minimum equivalent" OR "MEE" OR "formula minimization"`
   - `"Reijo Jaakkola" "minimum equivalent" OR "formula minimization" "depth"`
   - Result: 0 prior proofs of many-one $\Sigma_2^p$-completeness of $\mathrm{MEE}_d$ for $d \ge 4$.

## Near Misses

- **Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026, credited in `PROOF.md`):** Proves unbounded-depth `MEE` is $\Sigma_2^p$-complete under many-one reductions via `SSC` (depth-6 formula); does **not** address $\mathrm{MEE}_d$ for $d \le 5$.
- **Buchfuhrer–Umans (*ICALP* 2008 / *JCSS* 2011):** Proves $\mathrm{MEE}_d$ ($d \ge 3$) and `MEE` are $\Sigma_2^p$-complete under **Turing** reductions (using `log |D_0|` adaptive calls for `u`).
- **Umans (*FOCS* 1998 / *JCSS* 2001):** Proves depth-2 (`Min-DNF` / `SHORTEST IMPLICANT CORE`) is $\Sigma_2^p$-complete under many-one reductions (note: `PROOF.md` reduces *from* `SHORTEST IMPLICANT CORE`, and depth-2 DNF does not imply depth-4 alternating formulas because minimizing depth-4 allows deeper subformulas!).
- **Ilango (*FOCS* 2021 / *SICOMP* 2022, 2025):** Truth-table versions (`MFSP`, constant-depth `MCSP`), different input encoding.

## Coverage Gaps / Limitations (for Gate 3)

- `OpenAlex` / `Semantic Scholar` APIs were rate-limited (HTTP 429) this session; only the 10 most recent of 49 OpenCitations citers of `BU11` were fetched via Crossref (check remaining 2011–2021 `BU11` citers + `Umans 2001` `10.1006/jcss.2001.1775` citers + any Nov–Dec 2026 Jaakkola blog/repo notes during Gate 3).
- Note for auditor (`CHARTER.md` L15): carefully check scope — settles `MEE_d` for all fixed $d \ge 4$ (free top, top $\lor$, top $\land$); leaves only $d = 3$ open!

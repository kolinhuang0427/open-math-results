# Gate 2 Novelty Audit — `gwynne-1309.3060-xor-pc-tw` (`watch-6`)

- **Target:** `targets/gwynne-1309.3060-xor-pc-tw/`
- **Paper:** Matthew Gwynne & Oliver Kullmann, *"On SAT Representations of XOR Constraints"*, `arXiv:1309.3060v2` (`main.tex` `L2483–2485`, `L2667–2669`); *LATA 2014* LNCS **8370**:409–420 (`doi:10.1007/978-3-319-04921-2_33`); extended `arXiv:1406.7398v2` (`L3116–3118`, `L3297–3299`).
- **Question & Result:** Conjecture `con:relxorcnfp` ($2^{O(c(F))}\ell(F)^{O(1)}$) and Conjecture `con:relxorcnfptw` ($2^{O(\operatorname{tw}(F))}\ell(F)^{O(1)}$ propagation-complete CNF representation, incl. absolute forcing condition in `1406.7398v2`) — **PROVED TRUE (`+`) for both**: Korhonen (2021) computes a width-$\le 2\operatorname{tw}(F)+1$ incidence tree decomposition, bottom-up DP (`Lemmas 1–2`) builds a smooth d-DNNF $D^0$ of size $2^{O(\operatorname{tw}(F))}\ell(F)$, and Kučera–Savický-style `Level_1` compilation (`Lemmas 3–6`) yields a $\mathcal{PC}$ CNF (while direct width-$c(F)$ layered parity OBDD proves `con:relxorcnfp` without Korhonen's theorem).
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/gwynne-1309.3060-xor-pc-tw/verify.py` (`813` lines): Suites `0–2` all passed (`PASS: all verification suites succeeded (Suites 0-2).`, `exit 0`); AST check confirmed `floats=[] divs=[] rands=[]`.

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1309.3060"`, `"1406.7398"`, `"relxorcnfptw"`, `"relxorcnfp"`, `"propagation-complete"` across `2,407` indexed files — only `watch/snapshots/arxiv/citing_papers.*` entries citing `beyersdorff-1310.7627` / `kullmann-tr99-041` (`0` overlapping settlements; sibling `targets/gwynne-1406.7398-xor-pc-awid/` `screened` reaches only $2^{O(2^{c(F)})}$ and explicitly leaves single-exponential open).
- `tools/isitsolved_watch.py query`: `"1309.3060"` and `"1406.7398"` returned `counts={}`; `"propagation-complete"` yielded only unrelated entries.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1309.3060" "XOR"'` and `'"propagation-complete" "treewidth" "XOR"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`"1309.3060" OR "1406.7398" OR "propagation-complete" "XOR"` returned `25` unrelated records).
- **Crossref / OpenCitations / Semantic Scholar Citation Trail:**
  - `doi:10.1007/978-3-319-04921-2_33` (*LATA 2014* LNCS **8370**): Crossref `cited_by=8`, OpenCitations `9` citers.
  - `doi:10.1007/s10601-022-09331-2` (Kučera–Savický *Constraints* 2022, smooth DNNF to PC CNF): Crossref `cited_by=1`, OpenCitations `0`.
  - Semantic Scholar: `19` citers on `ARXIV:1309.3060` (incl. citation contexts across `2506.00674`, `2501.14740`, `CodelAH23`, `2006.02081`, `1708.01745`, `PhilippR16`, `BrainHKM16`, `1311.4289`, `Kullmann13`, `NawrockiLFHB21`, etc.) and `6` citers on `ARXIV:1406.7398` (incl. `AbioGMS16` CPAIOR 2016) + `search_web`: `0` prior proofs of single-exponential $2^{O(\operatorname{tw}(F))}$ or $2^{O(c(F))}$ propagation-complete CNF encodings for XOR systems (`LaitinenJN13` `1311.4289` gives primal-treewidth GAC only).
- **Disclosure:** Paywalled Springer *LATA 2014* (`10.1007/978-3-319-04921-2_33`), *Constraints* 2022 (`10.1007/s10601-022-09331-2`), and non-arXiv hardware papers (`10.1145/3773040`, `10.1109/iccad57390.2023.10323876`) were not bypassed; open-access `arXiv:1309.3060v2`, `arXiv:1406.7398v2`, `arXiv:1909.06673`, and `arXiv:1311.4289` cover the full source and nearest prior art.

# Gate 2 Novelty Receipt — `tosic-tr05-051-sym-sds-deg3-fp`

- **Checked UTC:** `2026-12-12T00:20:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions found across checked sources; **note real *UC 2005* DOI is `10.1007/11560319_18`**, NOT `_15` which is Kobayashi–Goldstein; flag `Tošić (AUTOMATA 2010)` full text as near miss/uncovered)
- **Exact Target:** Predrag T. Tošić (`ECCC TR05-051` Rev #2, Aug 25, 2005, §4.3 p. 14; *UC 2005*, *LNCS* 3699:191–205, **`DOI:10.1007/11560319_18`**): `#P`-completeness of counting fixed points in symmetric Boolean SDS/SyDS of maximum degree $\le 3$ with 2 symmetric update rules (parsimonious reductions from `#IS` on 3-regular graphs via `AND_4`+`EXACTLY-2-of-5` diamond gadget and `AND_4`+`NAND_3` bipartite subdivision).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR05-051" "11560319_15" "Tosic" "Tošić" "SyDS" "2015.01.040" "2007.04.026" --max-per-file 5 --max-total 20`
   - Result: `2` lines (`Ivan Stošić`, unrelated). **0 hits for `TR05-051` or degree-3 symmetric SDS.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR05-051"`, `"Tosic"`, `"fixed points SDS"`, `"SyDS"`.
   - Result: `TR05-051`, `Tosic`, `SyDS` all `0`; `fixed points SDS` returned 4 unrelated items.
3. **ECCC Primary Report Page:**
   - URL: `https://eccc.weizmann.ac.il/report/2005/051/` (Rev #2, Aug 25, 2005; no later revisions).
4. **DOI Disambiguation & Full Forward Citation Scans:**
   - **Real *UC 2005* DOI (`10.1007/11560319_18`, *Tošić & Agha*, *LNCS* 3699:191–205):**
     - `CR cited=14`, `OA W1552994311 c=25`, `OC n=13` (all `13/13` resolved), **S2 `23/23` citers retrieved** (`paperId=b71099b7f2696573fe45a02e39c520ddf132665d`):
       - `2026` `10.1016/j.ins.2026.123709` (MAX/MIN multivalued networks), `2025` `arXiv:2506.06013` (ASP/ApproxMC counting in BNs), `2025` `10.1016/j.cnsns.2025.108672` (MAX/MIN multi-state), `2023` `arXiv:2312.13769` / `2024 LNCS` (trees), `2022` `10.1016/j.cam.2021.114070` (minterm/maxterm), `2021` `10.1016/j.cnsns.2021.105966`, `2020` `10.3390/math8091611` (AND-OR algorithms), `2020/2022` `10.1016/j.cam.2020.113084`, `2018` `10.1016/j.ins.2018.08.041`, `2017` `10.1016/j.ins.2017.05.002`, `2017` Tošić–O / Tošić (`holomas`/`atal`), `2016` Tošić (`brain`), `2015/2017` `arXiv:1509.03907` (period-2 orbits), `2011` `10.1016/j.tcs.2011.02.027` (stochastic GDS), `2008` `arXiv:0801.3802` (Kosub, FPE dichotomy), `2007` `10.1016/j.tcs.2007.04.026` (predecessor existence), `2007/2015` `arXiv:0812.0283` / `10.1016/j.tcs.2015.01.040` (Homan–Kosub, full abstract verified — minor-closed graphs + Post clones, non-symmetric), `2007` `ijcai`, `2006` `10.1007/11758532_38` (Tošić ICCS), `2021` `10.1007/978-3-030-67318-5_23`, `2010` `conf/automata/Tosic10` (see Near Misses below).
       - Note: `10.1007/11560319_15` is Kobayashi–Goldstein (*Firing Squad Synchronization*), NOT Tošić.
   - **Homan & Kosub (*TCS* 2015, `10.1016/j.tcs.2015.01.040` / `arXiv:0812.0283`):** `OA c=5`, `OC n=1` (`2025 10.1007/s11784-025-01209-z`, Tanaka Lefschetz integral), **S2 `18/18` citers retrieved** (incl. `2026 arXiv:2606.30270`, cyclic attractor detection — abstract verified). **0 hits for degree-3 symmetric 2-rule `#FP`.**
   - **Tošić (*IJFCS* 2006, `10.1142/s0129054106004339`):** **S2 `16/16` citers retrieved.** **0 hits for degree-3 symmetric 2-rule `#FP`.**
   - **Barrett et al. (*TCS* 2007, `10.1016/j.tcs.2007.04.026`):** `OA c=68`, `OC n=43` (checked top 25 DOIs; 2025 citer `10.1016/j.tcs.2025.115176` is Bayesian network parent divorcing).
5. **GitHub (`gh search code`):** `"TR05-051"`, `"11560319_15"` -> DBLP/Wikipedia/ICCS references only.
6. **Web Search (`google_search`, 11 queries):** `"Predrag" "Tosic" "fixed points" "degree 3" OR "cubic" OR "maximum degree" "SDS" OR "SyDS"`, `"counting fixed points" "symmetric" "sequential dynamical systems" "degree" "#P"`, `"EXACTLY-2-of-5" OR "AND_4" "NAND_3" "sequential dynamical"`, `"10.1007/11560319_15" OR "TR05-051" "Tosic"`, `"2015.01.040" "fixed points" OR "degree" "SDS"`, `"2007.04.026" "fixed points" OR "degree" "SDS"`, `"independent set" "symmetric" "SDS" OR "SyDS" "fixed point" "#P"`, `"degree 3" OR "cubic" "AND" "NAND" "fixed points" "SDS" OR "SyDS"`, `"Tosic" "On Computational Complexity of Counting Fixed Points" "cited" OR "degree 3" OR "degree three"`, `"counting fixed points" "maximum degree 3" OR "degree at most 3" "Boolean" "dynamical"`, `"Dichotomy results for fixed point counting in boolean dynamical systems" "symmetric" OR "degree"` -> **0 prior proofs.**

## Near Misses & Uncovered Gaps

- **`Tošić (AUTOMATA 2010)`** (*On the complexity of enumerating possible dynamics of sparsely connected Boolean network automata with simple update rules*, SciSpace snippet): proves `#FP` `#P`-completeness on 3-regular graphs for **two monotone linear threshold functions** (with self-state weight distinct from neighbor weight — NOT symmetric Boolean rules). Full text not read in full; flagged as uncovered just in case it contains a symmetric remark.
- **Homan & Kosub (`arXiv:0812.0283`, *TCS* 2015)**: full abstract verified — classifies `(F, G)` for composition-closed Post clones `F` and **minor-closed** graph classes `G` (bounded-degree $\Delta \le 3$ is not minor-closed, and rules are not restricted to 2 symmetric rules).
- `2` of `OA`'s `25` citers of `10.1007/11560319_18` may lie outside S2's `23`.
- Also check `TR05-051` note on **exact degree 3** vs **max degree `<= 3`**: Theorem 1 achieves 3-regular AND Theorem 2 achieves bipartite `{2,3}` (both strictly settle max degree $\le 3$!).

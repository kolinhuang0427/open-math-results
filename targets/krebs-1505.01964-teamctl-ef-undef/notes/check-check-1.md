# Gate 1 Independent Check — `krebs-1505.01964-teamctl-ef-undef` (`check-1`, Round 2)

**Verdict: `PASS`** (all 3 Round 1 blocking defects closed; zero regressions; 1 tiny harmless doc nit below).

## Round 2 Verification (`2026-12-22T03:58Z`)
1. **Defect 1 closed (`TARGET.md` L30 & `PROOF.md` L13, L60):** Removed false attribution of support-set multiset irrelevance to `[2]` `content.tex` L1173; accurately cites L1173 as permutation invariance ($T \meq S$) and L1337–1340 as disproving support-set irrelevance; explicitly never invokes `[1]` Corollary 7; formulates the Main Lemma directly for **multiplicity-1 set-teams** on the deterministic bijective structure $K_N$.
2. **Defect 2 closed (`TARGET.md` L26, L30, L40 & `PROOF.md` L9, L11, L60, L80, L102, L105, L109):** All printed theorem numbers match the `.tex` counters: `1505.01964v2` (`Lemma 6`, `Corollary 7`, `Corollary 9`, `Conjecture 13`) and `2409.18667v3` (`Proposition 7.7`, `Theorem 8.3`).
3. **Defect 3 closed (`PROOF.md` Ref [3] L127):** Updated to *FoIKS 2016*, *LNCS* **9616**:271–291 (`doi:10.1007/978-3-319-30024-5_15`), matching `doi.org` CSL-JSON and `doi-teamltl.bib`.
4. **Verification unchanged:** `verify.py` unchanged since R1 (exit `0`, `AST_BAD: []`, `EXT_OPS: []`, `ALL SUITES PASS`); clean-room `scratch/clean_check_krebs.py` (`CLEANROOM_KREBS_PASS formulas=300 pairs=1408`, exit `0`).
5. **Tiny harmless doc nit:** `PROOF.md` L118 mentions `dep, inc, NE` under `suite_1_main_lemma_exhaustive`; in `verify.py`, `suite_1` runs with `include_atoms=False` while `suite_3_theorem_2_and_cor1b` tests all 6 atoms (`NE, dep_pq, const_p, inc_pq, exc_pq, ind_pq`).

---
## Round 1 Archive (all defects resolved above)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance
- **arXiv fetches (`tools/arxiv_fetch.py`):** Fetched `1505.01964v2` (`abs` + `eprint`, `dctl.tex`, `dctl.sty`) and `2409.18667v3` (`abs` + `eprint`, `content.tex`, `arXiv-teamltl.tex`, `doi-teamltl.bib`, `acmart.cls`).
- **Verbatim statement matches:**
  - `1505.01964v2` `dctl.tex` L360–364 (`a`/`s` swap), L371–373 (`conj:asynch`), and L720 (Future Work): **verbatim match**.
  - `2409.18667v3` `content.tex` L1401–1412 (`thm:undef`) and L1418 (open conjecture): **verbatim match**.
  - `dctl.tex` L214, L220 async quantifier display note (`PROOF.md` L11): **verified verbatim**.
- **DOI CSL-JSON (`doi.org`):** All 4 DOIs returned HTTP `200`:
  - `10.1109/time.2015.11`: Krebs, Meier, Virtema, *TIME 2015*, pp. `140-149` (`2015-09`).
  - `10.1145/3834561`: Krebs, Meier, Virtema, Zimmermann, *ACM TOCL* **27**(4):`1-36` (`2026-09-26`).
  - `10.1007/978-3-319-30024-5_15`: Durand, Hannula, Kontinen, Meier, Virtema, *Approximation and Dependence via Multiteam Semantics*, pp. **`271-291`** (`2016`), ***FoIKS 2016*, LNCS `9616`** (mismatch with Ref [3]; see Defect 3).
  - `10.1016/j.ic.2025.105299`: Kontinen, Sandström, Virtema, *Inf. Comput.* **304**:`105299` (`2025-05`).
- **`isitsolved_watch.py query --no-fail`:** `"1505.01964"` → `{}`, `"2409.18667"` → `{}`.
- **`CHARTER.md` L15 scope:** **Full statements settled** — both `2409.18667v3` L1418 / intended `1505.01964v2` L361 (`Theorem 1`, incl. $\mathbf{U}/\mathbf{W}$, $\mathbf{U}/\mathbf{R}$, $\varovee$, $\top/\bot$, extra props, sharpness Prop. 1a, set-based atoms Cor. 1b, $\sim$ non-claim) and literal `conj:asynch` (`Theorem 2`, incl. $k$-undefinability for $k > 1$).

## 2. Core Mathematics Audit & Verification (100% SOUND)
- **Main Lemma (Sink-Absorption), Theorem 1, Prop. 1a, Cor. 1b, $\sim$ non-claim, Theorem 2:** All mathematically **sound** when quantified over **multiplicity-1 set-teams** on $K_N$ (since $\sigma : W_N \to W_N$ is deterministic and bijective, multiplicity-1 teams stay multiplicity-1 under $\sigma^k$ and under all multiset splits $S = S_1 \sqcup S_2$, so general multiset irrelevance is never needed!). Cases 1–11 (incl. `U`, `W`, `R`, `k=0`, `C(\lor)=C_1+C_2`, `bor`), Prop. 1a sharpness, Cor. 1b valuation-set equality for $|S| \ge 2$, $\sim$ flatness of $\mathbf{AG}\,\neg p$, and Theorem 2 4-state model all hold.
- **Clean-room verifier (`scratch/clean_check_krebs.py`, prior to reading `verify.py`):** `.venv/bin/python -B -W error -u` → `CLEANROOM_KREBS_PASS formulas=300 pairs=1408` (exit `0`, zero floats; also verified Prop. 1a for `N=1..6`, Theorem 2 on 4-state model, and $\sim$ non-claim on all $2^{N+1}$ subsets of $K_N$ for `N=1..4`).
- **Author `verify.py` (read all 702 lines after clean-room PASS):** `.venv/bin/python -B -W error -u targets/krebs-1505.01964-teamctl-ef-undef/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (`suite_1: formulas=600 checked_pairs=2622 sat_true=1063`, `suite_3: t2_checked=176 cor1b_formulas=600 cor1b_pairs=600`, `suite_4: dc_checks=5112`). External AST audit: `IMPORTS: ast, os, random`; `EXT_OPS: []` (zero `Div`/`FloorDiv`/`Pow`/`Mod`/`float`/`complex`/`eval`/`exec`); only `open` at L26 for `suite_0_ast_audit` self-read.

## 3. Blocking Defects to Fix Before Gate 1 PASS (R2)
1. **False multiset-irrelevance premise (`TARGET.md` L30 & `PROOF.md` L13):** Both claim `both [1] (dctl.tex L310–312) and [2] (content.tex L1173) establish multiset irrelevance`. In fact, `[2]` `content.tex` L1173 states only **permutation invariance** ($T \meq S$), and `[2]` `content.tex` L1337–1340 (`\begin{proposition}`) **explicitly disproves** support-set irrelevance on general Kripke structures (Fig. `fig:async-vs-synch`, right: multiplicity of `w` matters for $\mathbf{AF}\, p$!). Fix both files by removing the false attribution to `[2]` and formulating the Main Lemma directly for **multiplicity-1 set-teams** on the deterministic bijective structure $K_N$ (where every multiset split of a multiplicity-1 team $S$ is already a disjoint multiplicity-1 partition $S = S_1 \sqcup S_2$, and $\sigma^k(S), \sigma^k(S \cup \{b\})$ remain multiplicity-1 — no general multiset irrelevance is ever used!).
2. **Incorrect printed theorem/lemma/corollary numbers (`TARGET.md` L26, L30 & `PROOF.md` L9, L11, L60, L80, L105, L109):**
   - In `1505.01964v2` (`dctl.sty` L39–57 uses a **single global counter** `theorem`): `lem:dwclos` (L282) is **Lemma 6** (not `Proposition 3.3`), L310 is **Corollary 7**, `cor:asynch-single` (L332) is **Corollary 9** (not `Corollary 3.5`), and `conj:asynch` (L371) is **Conjecture 13**.
   - In `2409.18667v3` (`acmart.cls` L3409–3428 uses a **per-section counter** `theorem`): `prop:dwclos` (L1231) is **Proposition 7.7** (not `Proposition 6.3`), and `thm:undef` (L1401) is **Theorem 8.3** (not `Theorem 6.6`).
3. **Wrong venue, LNCS volume, and pages in `PROOF.md` Ref [3] (`L127`):** `doi:10.1007/978-3-319-30024-5_15` is ***FoIKS 2016*, *LNCS* 9616, pp. 271–291** (confirmed via `doi.org` CSL-JSON and `2409.18667v3`'s `doi-teamltl.bib` L1237–1259), NOT *WoLLIC 2016*, *LNCS* 9803, pp. 180–194.

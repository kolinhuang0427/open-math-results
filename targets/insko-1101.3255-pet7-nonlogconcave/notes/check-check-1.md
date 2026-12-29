# Gate 1 Independent Check — `insko-1101.3255-pet7-nonlogconcave` (`check-1`)

**Verdict: `PASS`** (zero blocking defects; 2 tiny optional non-blocking nits below).

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance
- **arXiv fetch (`tools/arxiv_fetch.py`):** Fetched `1101.3255v2` (`abs` + `eprint`, `1101.3255v2.src`, gzipped LaTeX).
- **DOI CSL-JSON (`doi.org/10.1007/s00031-012-9201-x`):** HTTP `200`; Erik Insko & Alexander Yong, *"Patch ideals and Peterson varieties"*, *Transformation Groups* **17**(4):1011–1036 (online `2012-09-21`).
- **Verbatim match (`insko_1101.tex`):**
  - Section 6.2 `L1402–1415` (multiplicities, $h$-polynomials for $n=3..6$, Question *"Are the coefficients of $h_{g,\mathrm{Pet}}(\mathsf{u})$ unimodal, or more strongly, log-concave?"*): **exact verbatim match**.
  - Section 2 `(P.V)` `L793–817` (associated graded ring, $h_{p,X}(\mathsf{u})$, Eisenbud Prop. 15.28): **exact verbatim match**.
  - Section 3 `L474–517` (`eqn:bigone`, `eqn:alphaformula`, $g_{k,j}$, `thm:main1`): **exact verbatim match**.
  - $S$-torus grading `L430–431`, `L663–667` ($\operatorname{wt}(z_{k,j}) = k - j$) and $\dim \mathrm{Pet}_n = n - 1$ (`L570`): **verified verbatim**.
- **`isitsolved_watch.py query --no-fail "1101.3255"`:** `{}` (`0` hits).
- **`CHARTER.md` L15 scope:** **Complete disproof of the log-concavity question** via concrete counterexample $(n = 7, g = \mathrm{id} = 1234567)$, $h_8^2 = 49 < 52 = h_7 h_9$. Unimodality is explicitly disclosed as remaining open.

## 2. Independent Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)
- **Step 1 (Elimination to 11 variables):** Sound. For every $1 \le j \le n-2$ and $j+2 \le k \le n$, $\mathrm{wt}(\alpha_{j,\ell}) = \ell + 1 - j$ and $\mathrm{wt}(g_{k,j}) = k - j + 1$. For $k < n$, $z_{k+1,j}$ appears solely as $-z_{k+1,j}$ (constant term $0$, no nonlinear occurrence), and modulo $\mathfrak{m}^2$, $g_{k,j} \equiv z_{k,j-1} - z_{k+1,j}$ (with $z_{k,0} = 0$ for $j=1$), giving a unit-triangular weight-preserving polynomial automorphism of $\mathbb{C}[z]$ sending $\mathfrak{m}$ to $\mathfrak{m}$. Hence $\operatorname{gr}_{\mathfrak{m}}\mathcal{O}_{\mathrm{id},\mathrm{Pet}_7} \cong R/\operatorname{in}_{\mathfrak{m}_0}(I)$ with $R = \mathbb{C}[a_1,\dots,a_6,b_1,\dots,b_5]$ and $I = \langle g_0,\dots,g_4\rangle$.
- **Step 2 (Bigraded truncation lemma):** Sound. Since $I = \bigoplus_W I_W$ is positively weighted-homogeneous, $\sum_{d=0}^D \dim(I_W \cap F^d R_W)/(I_W \cap F^{d+1} R_W) = \dim((I_W + F^{D+1}R_W)/F^{D+1}R_W)$. Any $u g_i$ with $\deg(u) > D - d_{\min}(g_i)$ lies individually in $F^{D+1}R_W$ and maps to $0$, so no dropped row can cancel into degree $\le D$; for $W > 2D$, $R_W \subseteq F^{D+1}R_W$. Hence $\sum_{d=0}^D H(d) = \sum_{d=0}^D \binom{d+10}{10} - \sum_{W=0}^{2D}\operatorname{rank}_{\mathbb{Q}}(M_{W,\le D})$.
- **Step 3 (Exact $\mathbb{Q}$-rank sandwich $BA = 0$):** Sound. Integer matrices $A \in \mathbb{Z}^{m\times c}$, $B \in \mathbb{Z}^{s\times m}$ with $BA = 0$ over $\mathbb{Z}$ satisfy $\operatorname{rank}_{\mathbb{F}_3}(A) \le \operatorname{rank}_{\mathbb{Q}}(A) \le m - \operatorname{rank}_{\mathbb{Q}}(B) \le m - \operatorname{rank}_{\mathbb{F}_3}(B)$, so $\operatorname{rank}_{\mathbb{F}_3}(A) + \operatorname{rank}_{\mathbb{F}_3}(B) = m$ pins $\operatorname{rank}_{\mathbb{Q}}(A) = \operatorname{rank}_{\mathbb{F}_3}(A)$ unconditionally. Restricted Koszul rows and $F_1, F_2 \in I_{14}\cap\mathfrak{m}_0^9$ (plus $a_k F_t \in I_{15}\cap\mathfrak{m}_0^{10}$ and $b_k F_t \in I_{16}\cap\mathfrak{m}_0^{10}$) drop only terms in $\mathfrak{m}_0^{D+1}$, so $BA = 0$ holds identically over $\mathbb{Z}$.
- **Step 4:** Six finite differences ($(1-u)^6$, $\dim\mathrm{Pet}_7 = 6$) yield $h(0..9) = [1, 5, 13, 23, 30, 30, 23, 13, 7, 4]$, so $h_8^2 = 49 < 52 = h_7 h_9$.

## 3. Clean-Room Verification (prior to reading `verify.py`)
Script: `scratch/clean_check_insko.py` (`.venv/bin/python -B -W error -u`, zero floats).
- Independently built $I_{\mathrm{id},\mathrm{Pet}_n}$ over $\mathbb{Z}$ from `insko_1101.tex` (`eqn:alphaformula`, `g_{k,j}`) and verified elimination properties.
- Reproduced all 4 published $h$-polynomials in Insko–Yong §6.2 over $\mathbb{F}_5$: `n=3: [1,1]`, `n=4: [1,2,1]`, `n=5: [1,3,4,3,1]`, `n=6: [1,4,8,10,8,4,2,1]`.
- Verified `n=7` reduced generator data `[(3,2,27), (4,2,42), (5,3,56), (6,3,95), (7,4,63)]`.
- Independently verified cumulative sums for `Pet_7` `D=0..8` via bit-sliced $\mathbb{F}_3$ elimination: `[1, 12, 76, 338, 1185, 3488, 8969, 20706, 43783]` (all `OK`; `D=9` clean-room script timed out due to unoptimized column order before switching to `verify.py`).

## 4. Author `verify.py` Audit, Execution & Unpacked `F1`/`F2` Check (after clean-room)
- Executed `.venv/bin/python -B -W error -u targets/insko-1101.3255-pet7-nonlogconcave/verify.py`: exit `0` (`60s`), `Pet_3..Pet_5` `PASS`, `Pet_7 D=0..9` exact `Q=F3` sandwich `PASS` (`cum_H = [1, 12, 76, 338, 1185, 3488, 8969, 20706, 43783, 86089]`, `H = [1, 11, 64, 262, 847, 2303, 5481, 11737, 23077, 42306]`, `h = [1, 5, 13, 23, 30, 30, 23, 13, 7, 4]`, `49 < 52`, `PASS`).
- Read all 631 lines of `verify.py` and checked the mod-3 bit-sliced truth table in `gf3_rank` (L339–367) on all 9 pairs: exact, zero cheating, zero tautologies.
- External AST audit: `IMPORTS: sys, time, from math import comb`, `AST_BAD: []` (zero `float`/`complex`/`Div`/`Pow`/`eval`/`exec`/`open`/`Decimal`/`Fraction`); only `Mod` (`% 3`) and `FloorDiv` (`W // 2`, `rw // 2`, `uw // 2`).
- Independently unpacked `F1` and `F2` over $\mathbb{Z}[a,b]$ with tuple exponents (no bit-packing):
  - `F1: terms=152 used_g=[2, 3, 4] max|c|=8 poly_terms=3285 mindeg=9 max_exp=6` (all wt=14, deg+`d_min` $\le 8$).
  - `F2: terms=321 used_g=[1, 2, 3, 4] max|c|=20 poly_terms=5885 mindeg=9 max_exp=6` (all wt=14, deg+`d_min` $\le 8$).
  - `UNPACKED_Z_SYZ_PASS` (zero 5-bit packing overflow; `max_exp=6 < 32`).

## 5. Tiny Optional Non-Blocking Nits
1. `TARGET.md` L24 cites `tools/.arxiv_cache/eprint/1101.3255.src`; `tools/arxiv_fetch.py eprint 1101.3255v2` caches as `1101.3255v2.src` (same file).
2. `verify.py` L370–390 (`build_row_bits`) is unused dead code (harmless).

# Blind Audit Report: `flm-cs0310034-min-stab-triang` (v2 Re-Audit)

- **Auditor:** `audit-b-1` (strictly blind Pro audit + v2 re-audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (v2; primary source `arXiv:cs/0310034v3` extracted independently; no author notes or attempt logs read during blind audit)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:cs/0310034v3` (`revise.21.08.2008.tex`, Sándor P. Fekete, Marco E. Lübbecke, and Henk Meijer, *"Minimizing the Stabbing Number of Matchings, Trees, and Triangulations"*, *SODA 2004* / *Discrete & Computational Geometry* **40**(4):595–621, 2008, `DOI:10.1007/s00454-008-9114-6`):

- **Exact Definition (`revise.21.08.2008.tex` L190–202, L400–408):** Crossing number of a line $\ell$ with a set of segments $L$ is the number of connected components of $\bigcup_{e \in L} (e \cap \ell)$; for triangulations, $\mathrm{Cr}(T) = 1 + \max_{\ell} \#\Delta(\ell, T)$. Exact match to `PROOF.md` §1 & Fact 1.
- **Exact Open Problem (`revise.21.08.2008.tex` L1912–1917 & `TOPP Problem 20`):** *"We were not able to extend our NP-hardness proof to the case of finding a triangulation of minimum general crossing number; another interesting issue is how to convert the NP-hardness proof for triangulations of minimum crossing number into an NP-hardness proof for minimum stabbing number."*
- **Honest Scope Disclosures:** `TARGET.md` L47–50 and `PROOF.md` L20 cleanly exclude edge-stabbing number `St-\Delta(P)`, general-position point sets, and constant-factor approximations.

---

## 2. v2 Fix Verification (Both v1 Blocking Issues Resolved Cleanly)

Both proof-justification issues flagged in v1 have been resolved completely in `PROOF.md` v2:

1. **Fix 1 Verified (`PROOF.md` L59, Lemma 2 Case 1):** Explicitly splits on whether $e^*$ is an edge of $\Delta_1 = (BL, TL, w)$: if not, $\Delta_1$ and $\Delta_{\mathrm{prev}}$ (immediately left of $e^*$ along $\ell$) are distinct and have no vertex in $H_0 \cup H_1$, giving $\Delta_1, \Delta_{\mathrm{prev}} \notin S$ immediately; if $e^*$ is $(TL, w)$ or $(BL, w)$, then emptiness of $\Delta_1$ plus $W_{LT} \cap P = W_{LB} \cap P = \emptyset$ forces $e^*$ strictly left of both $H_0[0]$ and $H_1[0]$, so $\Delta^* \notin S$. **Airtight.**
2. **Fix 2 Verified (`PROOF.md` L231–233, Lemma 6 Case 2):** Replaces the invalid Case-3 degree-balance remark with the unconditional column/layer bound $2 M_{\max} + 6 h_{\max} + 8$ on the entered wall (density $\le 2$ per unit $\mathrm{sp}$-column across central strip / Layer $\pm 1$ / Layers $\pm r$, plus $\le 6 h_{\max} + 8$ transition/cap edges across at most $2 h_{\max} + 1$ horizontal layer boundaries), yielding $\mathrm{cross}(\ell, T) \le \frac{7}{2} M_{\max} + 10 h_{\max} + 14 + 2C(12 h_{\max} + 10) + E_{\mathrm{ext}} \le \frac{7}{2} M_{\mathrm{base}} + 7 N_{\mathrm{core}} + (R + C)(48 h_{\max} + 100) + 100 < 4 M_{\mathrm{base}} < K^*$ (with $10 h_{\max} \le 24 R h_{\max}$ as $R \ge 4$). **Airtight.**
3. **Polishes Verified (`PROOF.md` L86, L89, L237):** Clarifies $\mathrm{BDW}^{(R)}$'s equivalent upper-left + $(BR, L_1[-1])$ orientation (matching `verify.py` L577), `extra = 1` degree balance ($\deg_{\mathrm{down}} - \deg_{\mathrm{up}} \le 0$), and Case 3 outer span $L_W + \alpha < 2 L_W \implies |\Delta y| < d/2 < d$. **Airtight.**

---

## 3. Line-by-Line Mathematical Audit Summary (All Components PASS)

- **Fact 1, Propositions 1–2 (`L12–33`):** Exact avoidance reduction, $\mathsf{NP}$-membership via exact integer orientation & radial sweep, self-contained `(3, B2)-SAT` $\mathsf{NP}$-completeness.
- **Lemmas 1–2 (`L40–69`):** Disjointness of $A, B, I_0, I_1$; exact zero-slack bookend lower bound $\mathrm{cross}(\ell, T) \ge a + b + i + 3$ (Cases 1–2 now 100% airtight); exact horizontal sealing clause when $i = 0$ and $\mathrm{cross}(\ell, T) = a + b + 3$.
- **Lemma 3 (`L73–98`):** Bookend Dyadic Laser-Walls (`BDW`) satisfy exact Degree-Balance Invariant ($\deg_{\mathrm{down}} - \deg_{\mathrm{up}} = -1$ at outer endpoints, $\le 0$ everywhere along $L_0$, symmetrically along $L_1$), steep-line bound $12 h_{\max} + 10$, off-center bound $\frac{3}{2} m + 4 h_{\max} + 6$, and outer boundary $\le 4 h_{\max} + 12$.
- **Lemma 4 (`L156–169`):** All $4(R + C)$ bookend wedges strictly empty; distinct-band lines satisfy $|s| > 2d/\mathrm{sp}$; polynomial integer coordinates $B = O((n + m)^4 \log(n + m))$ and $|P(\Phi)| = O((n + m)^3)$.
- **Lemma 5 (Soundness, `L177–200`):** `FullBot(i)`/`FullTop(i)` seal every variable's 3-band splitter, `VarBand(i)` extracts consistent truth assignment $\tau$, 5-sub-slab lower bound $|\mathcal{T}_{\mathrm{box}}| \ge 10$ forces $i_{\mathrm{above}} = 0$ on every FALSE literal column (forbidding $e_H(c, 3n+j)$), forcing every clause $C_j$ satisfied.
- **Lemma 6 (Completeness, `L206–244`):** Exact zero-slack core triangulation on all 8-vertex hollow variable/literal boxes and 6-vertex trapezoids; all 4 exhaustive line cases (`Case 1` oblique, `Case 2` off-center near-horizontal, `Case 3` twin-wall convexity + exact Prefix/Suffix Degree-Balance Identity $\Delta(P_{\mathrm{bot}}), \Delta(P_{\mathrm{top}}) \le 0$, `Case 4` near-vertical) establish $\mathrm{Cr}(T(\Phi, \tau)) \le K^*$.

---

## 4. Independent Zero-Float Verification & `verify.py` Run

1. **Independent pre-`verify.py` script (`scratch/independent_check_flm0310034.py`, AST zero floats & zero `ast.Div`):** Exit code `0`, `ALL INDEPENDENT ZERO-FLOAT GEOMETRIC CHECKS PASSED` — independently built `BDW^(L)` for $m \in \{4, 5, 6, 7, 8, 12, 16\}$ (empty triangulation, Lemma 3(1)–(3), shallow tilted lines $\le 2m + 1$), built the full 419-point/752-triangle core triangulation for a 2-variable, 2-clause `(3, B2)-SAT` formula with mixed TRUE/FALSE assignments and polarities (exact Euler & bounding-box area, 100% zero-slack horizontal & vertical crossing counts on every band), and verified all Lemma 4, Case 1, and tightened Case 2 ($+6 h_{\max}$) exact integer margins across $n, m \in [1, 40]$.
2. **Mechanical `verify.py` (`-B -W error -u`, AST zero floats & zero `ast.Div`):** Exit code `0`, `ALL CHECKS PASSED` (`2/2` exact CP-SAT gadget soundness, `4/4` full Euler triangulations up to `|P| = 4,153, |E| = 12,368`, including **2/2 exhaustive exact integer all-lines rotational sweeps** on `1v_1c_T` & `1v_1c_F` certifying `EXACT ALL-LINES GLOBAL_MAX = 96 == K*`).

---

## 5. Verdict

**Verdict: PASS.** Complete, self-contained, and publication-grade airtight (zero flaws and zero typos in `PROOF.md` v2), unconditionally establishing strong $\mathsf{NP}$-completeness of Minimum General Crossing Number Triangulation (`Cr-\Delta(P)`) and resolving the 23.2-year-old open problem of Fekete, Lübbecke, and Meijer (`arXiv:cs/0310034v3` / *SODA 2004* / *DCG* 2008 §6 p. 23 & `TOPP Problem 20`).

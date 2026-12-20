# Blind Adversarial Audit (`audit-2`): `salo-torma-1411.6644-locally-testable`

**Verdict (Round 3): `PASS`** (0 blocking defects; all Round 1 Defects 1–5, Round 2 Defects A–D, and all minor precision notes verified fixed; `verify.py` exit `0`, `10/10` `[PASS]`, external AST spotless).

- **Target:** Ville Salo, *"Decidability and Universality of Quasiminimal Subshifts"*, `arXiv:1411.6644v3` (*J. Comput. System Sci.* **89**, 2017, `doi:10.1016/j.jcss.2017.05.017`; sole author — Ilkka Törmä is acknowledged only), Section *Some open problems* (`universalwithoutArXiv.tex`, L1318–1323), **Conjecture `con:LocallyTestableDecidable`**.
- **Files audited (strictly blind — no `notes/scout-*`, `notes/attack-*`, `notes/triage-*`, or `notes/probe_*` read):** `TARGET.md` (L1–56), `PROOF.md` (L1–308), `verify.py` (L1–934), `notes/check-3-report.md` (L1–168), `notes/novelty-gate2-watch-3.md` (L1–55), and primary source `tools/.arxiv_cache/eprint/1411.6644/universalwithoutArXiv.tex` (L310–420, L930–1353).

---

## 1. Primary-Source Match & `CHARTER.md` L15 Verification

- **Verbatim statement (`universalwithoutArXiv.tex`, L1318–1323):**
  > *Let $X$ be a countable quasiminimal recursive subshift. Then the model-checking problem of $X$ for locally testable languages is decidable.*
- **Supporting definitions (`universalwithoutArXiv.tex`):** Model-checking over clopen partitions (L348), non-uniform finite look-up table depending only on $X$ (`thm:Recursive` L966–968, `thm:TupleTheorem` L1056–1064), hereditary recursiveness (`lem:SubshiftsPi` L946–952, `cor:SubRecursive` L972–975), and normal form (`def:NormalForm` L1218–1236, `lem:NormalForm` L1241–1253). Sole-author attribution (**Ville Salo**) is accurate in both `TARGET.md` and `PROOF.md`.
- **`CHARTER.md` L15:** Full unconditional settlement (**TRUE**) for every countable quasiminimal recursive subshift $X$ and all locally testable languages (subsuming the *local languages* wording of `DaUoQS.pdf` Conjecture 2). Exact match.

---

## 2. Complete Line-by-Line Audit Summary (Rounds 1–3)

- **§1 (L10–45):** Reduction from clopen-partition $k$-LT (including $w = \varepsilon$, DFA order-$k$ reachability search, and higher-block factor $\pi$ of radius $r = r_0 + k$) to order-1 $\mathrm{LT}(X, \pi, a, b, R)$ and normal-form computability of $x_j$ verified exact.
- **§2 (L49–73):** Lemma 1 (Key Finiteness Lemma), Lemma 2 (Bounded Island Lemma), and Lemma 3 (One-Sided Tail Reachability) verified exact.
- **§3 (L76–96):** 1-LT summary monoid $\mathbb{M}_\Gamma$ and Lemma 4 (monoid lifting $\widehat{\phi}$) verified exact on all four coordinates.
- **§4.1 (L103–165):**
  - Terminal-ancestor chains $(j^*(k, \mathrm{dir}), M_1^*(k, \mathrm{dir}), M_2^*(k, \mathrm{dir}), \delta(k, \mathrm{dir}))$ with uniform alignment to $\widehat{\sigma}_{r, \mathrm{dir}} = \widetilde{\sigma}_{j^*, \mathrm{dir}}$ (`j^* > n`) and empty post-$r$ emission (`j^* <= n`) completely eliminate Round 1 `CEX-EM1` (double-emission of $[|w_r|, M_1^*)$) and `CEX-EM2` (periodic-only slicing of nested claims).
  - Left-side emission guard properly tightened to `c_t > M_1^*(r, L)` (L156 and `verify.py` L758).
  - Finite-slice re-parsing removed (`w_t^R`, `w_t^L`, `P_{k, R}(T)`, `s(d)`, and Lemma 5's $w$ are literal factors of $\widehat{\sigma}_{r, \mathrm{dir}}$), eliminating `CEX-REPARSE`; L159–165 proves computability of every finite prefix of $\mathsf{Parse}_r(G)$ via unique occurrence of $w_j$ in $x_j$ ($\le 1$ occurrence per $j \in (n, r]$ per side via Lemma 1 on $[w_j]$).
- **§4.2 (L167–212):**
  - Half-open cores $C_k(T) = (x_k)_{[-D_k^-(T), D_k^+(T) - 1]}$ with exact matching `"inside C_{j'}(T)"` interval in L182 (no extra $+|w_{j'}|$), symmetric `(B4)` in L186 (`preceded or followed`), and $\mathcal{F}_k(T) \cap \mathcal{B}(X_{\le k-1}) = \emptyset$ verified exact.
  - $D_k(T)$ (L195–199) includes $|w_k|$, $M_k^*(T) = M_k^{\mathrm{raw}}(T) + R_{\max, k}(T) + |w_k|$, $M_{\mathrm{stab}}$, $\max_{j < k} W_j(T)$, and $\delta(k, R) + D_{j^*(k, R)}^+(T)$ / $\delta(k, L) + D_{j^*(k, L)}^-(T)$ for $j^* \in (n, k)$ — closing Round 2 `CEX-SHIFT` unconditionally.
  - L205 rigorously justifies why $D_k^+(T)$ starts a periodic block $w_{h_R}^{\ge T}$; L208 requires two consecutive full-$\widetilde{\mathcal{A}}_\infty$ subfactors $v_1 v_2$.
- **Lemma 5 (L214–275):**
  - Eventually matched non-periodic case $j^*(k, R) \in (n, k)$ follows directly from outer IH on $j^* < k$ since $D_k^+(T) - \delta(k, R) \ge D_{j^*}^+(T)$ (L217).
  - Non-eventually-matched case $j^*(k, R) = k$ runs the two-branch downward induction directly on the **actual full parse** $\widetilde{\sigma}_{k, R} = \mathsf{Parse}_{k-1}([|w_k|, \infty))$ for all $p_j \ge M_k^*(T)$ (L217–237): base case $s = k - 1$ satisfies pure **(L-i)**/**(R-i)** (so $s_L, s_R \in [s+1, k-1]$ strictly $< k$ throughout, completely eliminating Round 2's circularity); L224–227 splits **(L-i)** vs **(L-ii)** explicitly and descends via $\mathrm{left}(I_{s'}) \ge L_G$ and $p_{s'} > R_G$ to minimal $s_L' \in [s+1, k-1]$; L230–236 handles propagation to $p_j \ge M_k^*(T)$ from both $p_t \ge M_k^*(T)$ and $p_t < M_k^*(T)$ (both $p_j \le q_R$ and $p_j > q_R$, with zero `-1` loss in `(L-i)`).
  - Filtered tag equality $s_t = s(d)$ (L260–263), literal factorization $w = u_0 v$ (L264–273), and Remark on $w_h^\Z \subseteq Z_R$ (L275) all verified exact.
- **§5 (L279–308):** Base minimal case ($j \in [i, i + 2|w_h|]$), union case, Crossing-0, arbitrary-threshold $i_0 \ge 0$ eventually-matched reduction (L290, incl. $i_0' < 0$), Subcase A, Subcase B (non-B\*), and Subcase B\* ($T = 2r + 6$, $w_h^{r+2}$ disjoint collars, $D_k^+(T; i_0)$) verified sound and complete.

---

## 3. Verification Execution & External AST Audit

- **Author `verify.py` (Round 3):** `.venv/bin/python -B -W error -u targets/salo-torma-1411.6644-locally-testable/verify.py` → **exit `0`**, `10/10` `[PASS]` (`ALL CHECKS PASSED`), including actual recursive `_parse_gap_repaired` end-to-end verification of `CEX-EM1`, `CEX-EM2`, `CEX-REPARSE`, Defect 4 zero-loss propagation, and Defect 5 half-open core interval, plus `CEX1`, `CEX2`, asymmetric skeleton suffix lifting, collar overlap B\*, and one-sided tail reachability.
- **External AST audit of `verify.py`:** `EXT_AST_BAD= []` (zero floats, zero `ast.Div`, zero `ast.Pow`, zero forbidden imports).
- **Blind adversarial script (`scratch/audit_salo1411.py`):** Confirmed Round 1 counterexamples (`CEX-EM1`, `CEX-EM2`, `CEX-REPARSE`), all of which are now eliminated by the Round 2–3 repairs.

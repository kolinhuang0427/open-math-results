# Blind Adversarial Audit — `diaz-banez-1211.1490-max-stab-noncross-clusters`

## Pass-2 Sign-Off (`PASS`)

- **Pass-2 date (UTC):** `2026-12-31`
- **Final Verdict:** **`PASS`** (strictly blind; `notes/` neither listed nor read)
- **Diff verification against Pass-1 findings:**
  - **Blocking 1 (`PROOF.md` L63–64) — RESOLVED:** Both $m = 1$ ($r = 4$, $\frac{1}{2}r = 2$) inequalities corrected to `$S - 2 - \frac{1}{2}r \le S - 4$` and `$\frac{1}{2}r \ge 2$`.
  - **Polish 1 (`PROOF.md` L126–135, L347) — RESOLVED:** Renamed Lemma 1(2), Lemma 1(4), and §4's separating tangent midpoint consistently to `$\bar{c}_i := L_i + \frac{7}{4}r$` and `$\tau_{\bar{c}_i}$`; zero remaining clashes with Lemma 2's local `$c_i := \frac{a_i+b_i}{2}$`.
  - **Polish 2 (`PROOF.md` L152) — RESOLVED:** Explicitly defined `$\Delta P_t(\emptyset) := 0$` and restricted `$\mathrm{Perim}(\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t)) - 2|w_t w_{t+1}|$` to `$Q_t \neq \emptyset$`.
  - **Polish 3 (`PROOF.md` L135) — RESOLVED:** Added explicit 1-line proof that `$w_t \notin \mathrm{CH}(J)$` for every cluster `$J \neq W_t$` (covering `$W_{t'}$`, `$V_i$` via `$\tau_{\bar{c}_i}$`, and `$K_j$` via `$y \ge \varepsilon x^2 + \alpha_j$`), securing the collinear-inclusive boundary hull claim.
  - **Polish 4 (`verify.py` & `PROOF.md` L359) — RESOLVED:** Added `2var_1cl_SAT` (`$m = 1, r = 4$`, both `singleton-frame` and `size>=2`, `RAW_BRUTE_FORCE(148)`) and direct literal SAT witness hull verification (`poly_area2(h_wit) == tau_area2` and `wlo * tpd > tpn * prec`) on every SAT instance.
- **Re-verification:**
  - `.venv/bin/python -B -W error -u targets/diaz-banez-1211.1490-max-stab-noncross-clusters/verify.py`: **`RC=0`, `PASS`** (`18s`, all `10/10` test instances).
  - Independent AST scan on updated `verify.py`: `divs=[]`, `floats=[]`, `evals=[]` (strictly zero-float, zero-`/`).
  - Hygiene check on `PROOF.md` & `verify.py`: `0` hits (`file://`, worker names). Ready for Gate 3 novelty check.

---

## Pass-1 Blind Adversarial Audit (Preserved)

- **Audit date (UTC):** `2026-12-31`
- **Pass-1 Verdict:** **`FAIL`** *(resolved in Pass-2 above)* *(Core theorem, construction, Lemmas 1–4, SAT/UNSAT reduction for both `MaxAreaSPP` and `MaxPerSPP`, non-singleton variant, and `verify.py` are mathematically sound and independently verified from scratch; **1 surgical blocking fix** is required for two literally false arithmetic inequalities at $m = 1$ in `PROOF.md` L62–63, plus 4 minor polish items.)*
- **Blindness compliance:** Strictly blind. Inspected only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1211.1490.src` (`segments_discrete-arxiv.tex`, `segments_discrete-arxiv.bbl`). Directory `notes/` was neither listed nor read.

---

## 1. Primary-Source & Definition Verification (`arXiv:1211.1490v3`)

Checked directly against `segments_discrete-arxiv.tex` and `segments_discrete-arxiv.bbl`:

1. **Verbatim Open Problem 1 (`segments_discrete-arxiv.tex` L1530–1533):** Exact match in both `TARGET.md` (L17) and `PROOF.md` (L7). Paywalled *Comput. Geom.* **48**(1):14–29 (2015) VoR is properly disclosed as unread in both `TARGET.md` (L2, L19) and `PROOF.md` (L5).
2. **Exact problem formulation (`segments_discrete-arxiv.tex` L192, L983–984, L1105–1119, L1491, L1525–1533):**
   - `MaxAreaSPP` and `MaxPerSPP` are explicitly defined as selecting one point from each segment/cluster to maximize the area/perimeter of the **convex hull** of the selected points (following Löffler & van Kreveld, *Algorithmica* 56(2):235–269, 2010, `\bibitem{LK}`). `PROOF.md` L14–15 accurately states this definition, proves equivalence with convex rainbow stabbing polygons ($V(\mathcal{P}) \subseteq P$, $|V(\mathcal{P}) \cap J_a| \le 1$, stabbing every cluster), and correctly notes that for `MaxAreaSPP` allowing non-convex simple rainbow stabbing polygons gives the same maximum.
   - Non-crossing clusters (`segments_discrete-arxiv.tex` L1491, citing Papadopoulou *Algorithmica* 40(2):63–82, 2004, `\bibitem{clusters}`): $\partial\mathrm{CH}(J_1 \cup J_2)$ has at most two segments with one endpoint in $J_1$ and the other in $J_2$. Exact match in `PROOF.md` L13.
   - Section references (`§1.2`, `§4.2`, Proposition `prop_cluster_hull`) and Sum-of-Square-Roots remark for `MaxPerSPP` (`§1.2`, citing Blömer) all match `segments_discrete-arxiv.tex` exactly.

---

## 2. Blocking Issue (Surgical Fix Required)

### Blocking 1 — Literally false arithmetic inequalities at $m = 1$ (`PROOF.md` L62–63)

`PROOF.md` L31 explicitly quantifies the reduction over *"a `3-SAT` formula with $n \ge 1$ Boolean variables $x_1, \dots, x_n$ and $m \ge 1$ clauses $C_1, \dots, C_m$"*, with $r := 2m + 2$. At $m = 1$, we have $r = 4$ and $\frac{1}{2}r = 2$, which falsifies **both** inequalities stated on L62–63:

- **L62:** States `$L_{n-1} + \frac{7}{2}r = 2nr - \frac{1}{2}r = S - 2 - \frac{1}{2}r \le S - 5$`. At $m = 1$, $S - 2 - \frac{1}{2}r = S - 4 > S - 5$ (e.g., for $n = 1, m = 1$, $S = 10$ and $L_0 + \frac{7}{2}r = 6 > 5 = S - 5$; for $n = 2, m = 1$, $S = 18$ and $L_1 + \frac{7}{2}r = 14 > 13 = S - 5$). **Fix:** change `$\le S - 5$` to `$\le S - 4$`.
- **L63:** States `$L_{i+1} - \big(L_i + \frac{7}{2}r\big) = \frac{1}{2}r \ge 3$ for all $0 \le i \le n - 2$`. At $m = 1, n \ge 2$, $\frac{1}{2}r = 2 < 3$. **Fix:** change `$\ge 3$` to `$\ge 2$`.

*(Note: All downstream uses in Lemma 1 and Lemma 2 still hold at $m = 1$ — specifically $|x(p_{j,k})| \le S - 4.5 < S - 2$, $L_{i+1} + r - (L_i + \frac{7}{2}r + 1) = \frac{3}{2}r - 1 = 3m + 2 \ge 5 > 0$, and $a_{i+1} - b_i \ge \frac{1}{2}r \ge 2 > 0$ — as confirmed by independent exact-`Fraction` testing on $n = 1, m = 1$ and $n = 2, m = 1$. Still, the proof must not state false inequalities over its declared domain $m \ge 1$.)*

---

## 3. Non-Blocking Polish Items

1. **Symbol reuse clash on $c_i$ (`PROOF.md` L126, L161, L347):** Lemma 1(2) (L126) defines $c_i := L_i + \frac{7}{4}r$ (the midpoint between $T_i$ and $F_i$). Lemma 2 (L161) locally redefines $c_i := \frac{a_i + b_i}{2} \in \{c_i^T, c_i^F\}$. Section 4 (L347) then writes *"each $W'_t$ lies on or above $\tau_{c_i}$ while $V_i$ lies strictly below $\tau_{c_i}$"*, which is true for Lemma 1's $c_i = L_i + \frac{7}{4}r$ and **false** for Lemma 2's $c_i$ (e.g., $F_i$ lies strictly above $\tau_{c_i^T}$). Rename Lemma 1 / §4's midpoint to $\bar{c}_i := L_i + \frac{7}{4}r$ (or state $c_i = L_i + \frac{7}{4}r$ explicitly at L347).
2. **Degenerate-segment convention for $\Delta P_t(\emptyset)$ (`PROOF.md` L152–154):** In Lemma 2(3), $\Delta P_t(Q_t) := \mathrm{Perim}(\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t)) - 2|w_t w_{t+1}|$ requires the convention $\mathrm{Perim}(\text{segment } AB) = 2|AB|$ when $Q_t = \emptyset$. Explicitly state $\Delta P_t(\emptyset) := 0$ (or sum over unshadowed $t$ with $Q_t \neq \emptyset$) to remove any ambiguity.
3. **Collinear-inclusive singleton check (`PROOF.md` L135):** Lemma 1 claims $\le 2$ cross-edges even counting collinear boundary points. For a singleton $W_t = \{w_t\}$ and a 2-point cluster $J$, $w_t$ lying in the open segment $\mathrm{CH}(J)$ would produce $4$ directed collinear cross-edges; add a one-line remark that $w_t \notin \mathrm{CH}(J)$ for every $J \neq W_t$ (since $V_i$ lies strictly below $\tau_{\bar{c}_i}$ while $w_t$ is on/above it, and $\mathrm{CH}(K_j) \subset \{y \ge \varepsilon x^2 + \alpha_j\}$).
4. **Verifier edge-case coverage (`verify.py`, optional):** Add an $m = 1$ instance (e.g., `2var_1cl_SAT`, both singleton and `size>=2`) to cover the $r = 4$ boundary case, and on `EXACT_TANGENT_DECOMP` SAT cases optionally assert the literal SAT witness hull directly (in addition to the per-clause sum).

---

## 4. Independent Mathematical & Computational Verification Summary

Every core step of `PROOF.md` was checked line by line and independently recomputed from scratch:

- **Algebraic audit of Lemmas 1–4 & §§3–4:**
  - Denominator divisibility by $M = 3200\, m^2 K^2 D_\varepsilon = O(n^4 m^8)$ (and $4SM$ for the non-singleton variant), polynomial unary coordinate bounds, $G_j \subseteq \operatorname{ext}(\mathrm{CH}(G_j \cup D_j)) = K_j$, and strict nesting $K_{j'} \subset \operatorname{int}(\mathrm{CH}(D_j)) \subseteq \operatorname{int}(\mathrm{CH}(K_j))$ for $j < j'$ all check out identically.
  - Exact Tangent Separation Lemma (Lemma 2), trapezoid containment $Z(h^*)$ and strict single-edge subadditivity for Area and Perimeter (Lemma 3, including the $\sqrt{U+V} \le \sqrt{U} + \frac{V}{2\sqrt{U}}$ cancellation and $(1-z)^2 \le 1 - 4u^2$ bound), exact area shear and $c, c^2$ cancellation in perimeter (Lemma 4), all three $\varepsilon^4/\varepsilon^2$ error ratios ($< \frac{1}{100} \cdot \frac{H^2}{4m}$), $\mathsf{NP}$ membership for `MaxAreaSPP`, and non-singleton frame separation ($W'_t$ in disjoint strips $(t-\frac{1}{2}, t+\frac{1}{2})$, separated from $V_i$ by shifted $\tau_{\bar{c}_i}$ and from $K_j$ by $\ell_t$ with $\ell_{\pm S}(x(w'_{\pm S})) = \varepsilon S^2 + \frac{1}{4}\alpha_1 > \varepsilon S^2$, and $w'_t \in W \implies$ unchanged optima) are **100% rigorous**.
- **`verify.py` execution & AST check:**
  - Ran `.venv/bin/python -B -W error -u targets/diaz-banez-1211.1490-max-stab-noncross-clusters/verify.py`: **`RC=0`, `PASS`** (`19s`).
  - Independent AST scan: `divs=[]`, `floats=[]`, `evals=[]` (strictly zero-float, zero-`/`).
  - Checked `verify.py`'s interval enclosure `[best_plo, best_phi]` and `Q_per = 3(1600 m D_\varepsilon)^2` threshold formula: mathematically sound.
  - Hygiene grep on `PROOF.md` and `verify.py`: `0` hits (`file://`, worker names). `TARGET.md` has `0` `file://` hits and only standard YAML `owner:` metadata.
- **Independent from-scratch `Fraction` probe:** Built the entire construction directly from `PROOF.md` equations in `fractions.Fraction` (outside the repository), independently verifying:
  - `1var_1cl_SAT_m1` and `2var_1cl_SAT_m1` (both singleton-frame and `size>=2` non-singleton): confirmed L62–63 fail at $m = 1$ (`6 > 5`, `14 > 13`, `gap = 2 < 3`), while all `253` / `780` cluster pairs remain non-crossing (`max_ext=2, max_col=2`), exact integer scaling holds, literal SAT witness hulls achieve `Area == tau_area` and `Perim_lo > tau_per`, and adversarial $w'_t$ substitutions never exceed the $W_{\mathrm{pts}}$ hull.
  - `2var_3cl_SAT` and `3var_4cl_SAT`: verified literal SAT witness hulls directly AND checked $k = 3$ same-edge triple subadditivity on `27` and `45` triples (Area and Perimeter strictly below Lemma 3 sums).

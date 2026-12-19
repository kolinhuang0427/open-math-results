# `check-1` Independent Verification Report — `lingas-persson-2305.07364-semidisjoint-bilinear-omega-p`

- **Verifier:** `check-1` (Flash, independent mechanical & statement verification)
- **Date (UTC):** `2026-12-19`
- **Target:** `targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p`
- **Primary source:** A. Lingas and M. Persson, *"Improved Lower Bounds for Monotone $q$-Multilinear Boolean Circuits"*, `arXiv:2305.07364v1` (May 2023), §1 (L282–299) and §2 (L318–348, L413–435).
- **Verdict:** **`PASS`** — every lemma (Lemmas 1–6), Theorem 1, and Corollaries 1–2 verified line-by-line and independently via exact zero-float computation with **zero mathematical defects found** (1 tiny `p = 0` strict-inequality note logged in §4).

---

## 1. Statement, Primary-Source & `CHARTER.md` L15 Compliance

1. **Direct Check of `tools/.arxiv_cache/eprint/2305.07364.src` (`paper.tex`):**
   - Verbatim open problem (§1, L286–288): *"A central challenge here is to show that any monotone Boolean circuit computing a semi-disjoint bilinear Boolean form with $p$ prime implicants has $\Omega(p)$ size."*
   - Verbatim monotone Boolean circuit definition (§2, L319–347) and semi-disjoint bilinear form definition (§2, L413–432): exact match with `TARGET.md` and `PROOF.md` §1 (including constants `{0, 1}`, unlimited fan-out, and arbitrary-fan-in OR gates allowed at zero cost).
2. **`CHARTER.md` L15:** Complete, unconditional, exact-statement settlement — proves $C_m(F) \ge C_\wedge^+(F) \ge \frac{31250}{780201} p > p/25$ for **every** semi-disjoint bilinear Boolean form $F$ with $p \ge 1$ prime implicants (yielding $C_m(\mathrm{Conv}_n) \ge C_\wedge^+(\mathrm{Conv}_n) > n^2/25$ and $C_m(\mathrm{CyclicConv}_n) \ge C_\wedge^+(\mathrm{CyclicConv}_n) > n^2/25$). Not a partial case.
3. **Adversarial Line-by-Line Audit of `PROOF.md`:**
   - **§2 (`D_{i,j}`, `P̂_{i,j}`, `Ψ^*`):** Prime-implicant characterization $g(e_{x_i} \vee e_{y_j}) = 1, g(e_{x_i}) = g(e_{y_j}) = 0$ is exact for monotone $g$. For $c = 4/5$ and $\theta \in [4/5, 1]$, $(1-\theta) + \theta/2 + \theta/2 = 1$ with all probabilities nonnegative; $m_k = 1$ point mass valid; $f_k(w^{00}) = f_k(w^{10}) = f_k(w^{01}) = 0$ on all $w \in \mathrm{supp}(D_{i,j})$.
   - **Lemma 1 (endpoints):** $\Psi^*(G_0) = 0$ (no input/constant has a degree-2 PI) and $\Psi^*(G_T) = p$ ($f_k \in (G_T)_{i,j}$ vanishes on $w^{10}, w^{01}$). Exact.
   - **Lemma 2 (OR-invariance, arbitrary fan-in $s \ge 1$):** $x_i y_j \in \mathrm{PI}(\bigvee_\ell g^{(\ell)})$ implies some $g^{(\ell^*)} \in G_{i,j}$ with $p_{i,j}(g^{(\ell^*)}) \le p_{i,j}(g^\dagger)$, leaving $\widehat{P}_{i,j}$ identically unchanged. Exact.
   - **Lemma 3 (AND-gate universal characterization & $E$-avoidance):** Checked all 16 bit-tuples $(u_1, v_1, u_2, v_2)$, constant `0`/`1` inputs, self-AND $g' = g''$, and Case `QQ` ($x_i y_j \in \mathrm{PI}(g') \cap \mathrm{PI}(g'')$): only $(1,0,0,1)$ and $(0,1,1,0)$ survive, forcing $h(w^{00}) = 0, h(w^{10}) = h(w^{01}) = 1$, and forbidding $E$-edges in $(X(w)\times Y(w)) \cup (\{i\}\times Y(w)) \cup (X(w)\times\{j\})$. Exact.
   - **Lemma 4 (single-output maximal-chain bound):** Checked poset $\mathcal{P}_k = \{0,1,2\}^{E_k}$, maximal-chain count $m_k! 2^{m_k}$, event probability $\Pr_\Gamma[\mathcal{T}_{e,w}] = t!(m_k-1-t)!/(m_k! 2^t)$ (incl. $m_k = 1, t = 0$), Beta integral dominance $\Pr_{D_{i,j}}[w] \le \frac{1}{1-c}\Pr_\Gamma[\mathcal{T}_{e,w}]$, and pairwise disjointness via monotonicity of $h_k$ along $\Gamma$ (unique $0 \to 1$ jump index $t$ determines $W_t, W_{t+1}, e, w$). Exact, and asymptotically tight to $1/(1-c) = 5$ on the top slice.
   - **Lemma 5 (König + block-matching independence):** Checked $|U_X|+|U_Y| = \nu$, heavy-output exclusion $|M \setminus E_k| \ge \nu/2$ for all $k \neq k^*$ (incl. $\nu = 1$), block partition properties (1)–(3) (incl. $U_k$ one-variable blocks), $|\mathcal{F}| = d_i$ (incl. neighbors of $i$ in $E_{k^*}$), $|M'| \ge \nu/2 - 2d_i$, looplessness and $\Delta(H) \le 2$ of auxiliary multigraph $H$ (incl. 2-cycles of parallel edges and 3-cycles, $\lfloor \ell/2 \rfloor \ge \ell/3$ for $\ell \ge 2$, $\lceil \ell/2 \rceil \ge \ell/3$ for $\ell \ge 1$), $|M'| \le 0$ case where $M'' = \emptyset$ and $(21/25)^0 = 1 \le (21/25)^{(\nu/2-2d_i)/3}$, mutual independence across pairwise disjoint blocks conditioned on $\theta$, marginal bounds $1-c/2 = 3/5$ and $1-c^2/4 = 21/25$, and $X \leftrightarrow Y$ symmetry. Exact.
   - **Lemma 6 (explicit rational bound):** Verified factorization, $(3/5)^3(25/21)^2 = 15/49 < (17/25)^3$, decrease for $d \ge 3$ with max $14739/15625$ at $d = 3$, $\ln(1+x) \ge 2x/(2+x)$ (derivative $x^2/((1+x)(2+x)^2) > 0$), $u e^{-u} \le e^{-1}$, $e > 1957/720 > 1359/500$, $5750/453 < 127/10$, discrete peak at $\nu = 34$, and $5 + \frac{5}{3}\cdot\frac{14739}{15625}\cdot\frac{127}{10} = \frac{780201}{31250} < 25$. Exact.
   - **Theorem 1 & Corollaries 1–2:** Telescoping yields $A(\mathcal{C}) \ge \frac{31250}{780201} p > p/25$ (for $p \ge 1$); `Conv_n` and `CyclicConv_n` are pairwise disjoint matchings totaling $p = n^2$ (naive `Conv_n` size $n^2 + (n^2 - 2n + 1) = 2n^2 - 2n + 1$ verified).

---

## 2. Independent Zero-Float Verification

Script written **before** reading `verify.py`, purely from `PROOF.md` definitions:
- **Path:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_semidisjoint.py`
- **AST check:** Passed (`self_ast_check()` — zero float constants, zero `/` true division, zero `float` refs outside checker).
- **Results (exit code `0`):**
  - `[1] Lemma 6 exact rational & 6th-power grid check: PASS (nu=1..50, d=1..15, const=780201/31250 < 25)`
  - `[2] Lemma 4 Beta dominance, chain disjointness & tight top-slice: PASS (mk=1..4, incl. (1-c^m)/(1-c))`
  - `[3] Lemma 3(2) exhaustive 16-tuple check: PASS`
  - `[4] End-to-end Lemmas 1-5 & Theorem 1 circuits (incl. G_2n, QQ, constants, 12 random): PASS` — verified `Conv_1`, `Conv_2`, `Conv_3`, `Cyclic_2`, `Cyclic_3`, non-square `NS_2x3`, `QQ_Conv_3`, `QQ_Cyclic_3` (explicit `Case QQ` gates, constants `0`/`1`, self-AND, arbitrary fan-in ORs, Paterson `G_{2n}` barrier gates), and 12 random semi-disjoint bilinear forms with random extra AND/OR gates.
  - `[5] Lemma 5 multigraph H (parallel edges, no loops, Delta<=2, |M''|>=|M'|/3): PASS (100 random forms)` — exact augmenting-path max matching, block-partition invariants, no self-loops, $\Delta(H) \le 2$, explicit component matching of size $\ge |M'|/3$, and pairwise block disjointness.

---

## 3. Author `verify.py` Audit & Run

- **AST zero-float audit:** `lines=722, floats=0, divs=0, float_names=0`.
- **Command:** `.venv/bin/python -W error targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p/verify.py`
- **Result:** **Exit code `0`**:
  ```
  [PASS] Suite 1: Lemma 6 exact rational inequalities verified (C <= 780201/31250 < 25, discrete peak at nu=34).
  [PASS] Suite 2: Beta integral identity, D_{i,j} normalization, and chain dominance verified for m_k=1..6.
  [PASS] Suite 3: Lemma 3 16-case logic and Lemma 4 single-output bound (incl. exact top-slice parity) verified.
  [PASS] Suite 4: End-to-end exact rational circuit verification passed on all 7 instances (incl. G_{2n} & 3-way ORs).
  [PASS] Suite 5: Lemma 5 König + block-matching + exact E-avoidance verified across 200 random SDBFs (1398 edge instances).

  ALL 5 EXACT ZERO-FLOAT VERIFICATION SUITES PASSED!
  ```

---

## 4. Minor Non-Blocking Note

1. **`PROOF.md` L17 & L19 (`Theorem 1`):** Strict inequality $C_\wedge^+(F) > p / 25$ requires $p \ge 1$ (for $p = 0$, $C_\wedge^+(F) \ge 0 = p/25$; L40 already notes the $p = 0$ vacuous case).

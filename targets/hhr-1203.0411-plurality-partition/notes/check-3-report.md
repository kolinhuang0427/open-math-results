# Independent Verification Report (`check-3`)

- **Target:** `targets/hhr-1203.0411-plurality-partition`
- **Checker:** `check-3` (Flash)
- **Date (UTC):** `2026-12-19T18:53Z`
- **Verdict:** **PASS** (primary-source quote/model match, `CHARTER.md` L15 complete exact-statement settlement, all lemmas and edge cases checked, independent zero-float verifier passed, AST zero-float/zero-`ast.Div` clean on both scripts).

---

## 1. Primary-Source Statement & Model Verification

Checked verbatim against `tools/.arxiv_cache/eprint/1203.0411.src` (`main-nc.tex`, decompressed to scratch, 5098 lines):
- **Target conjecture (`main-nc.tex` L2774–2789):** Quoted verbatim in both `TARGET.md` L26–28 and `PROOF.md` L7–9. Macro definitions `\onlinesystemccpvtp{plurality}` (L365) and `\onlinesystemdcpvtp{plurality}` (L401) denote `online-plurality-CCPV` and `online-plurality-DCPV` under the ties-promote (TP) model.
- **Election & online-control model (`main-nc.tex` L1098–1396):**
  - Explicit (unary) list of voters $(v, p)$ with strict total preference orders $p$ over $C$ (L1099–1107).
  - Nonunique-winner model (L1113–1119, L1330–1343) and ties-promote `TP` two-round rule $F = W_{\mathrm{plurality}}(C, V_L) \cup W_{\mathrm{plurality}}(C, V_R)$, $W = W_{\mathrm{plurality}}(F, V')$ (L1142–1162, L1393–1396).
  - Alternating-quantifier decision question $\exists s_0 \in \{L, R\}\, \forall p_1\, \exists s_1 \cdots \forall p_k\, \exists s_k$ (L1228–1280, L1387–1396).
  - Constructive goal $W \cap \{a : a \ge_\sigma d\} \neq \emptyset$ (with $c$ top of $\sigma$, $d = c$: $c \in W$); destructive goal $W \cap \{a : d \ge_\sigma a\} = \emptyset$ (with $w$ bottom of $\sigma$, $d = w$: $w \notin W$).
  - `PSPACE` upper bound theorem reference `thm:general-pspace-upper-bound` (`main-nc.tex` L1496–1532) matches.
- **Exact-statement settlement (`CHARTER.md` L15):**
  - Conjecture asks whether `online-plurality-CCPV` and `online-plurality-DCPV` are in $\mathrm{coNP}$ (conjectured NO).
  - Theorem 1 proves both are $\Sigma_2^p$-hard under deterministic polynomial-time many-one reductions ($\le_m^p$) from $\Sigma_2\text{-3DNF-SAT}$ (`QSAT_2`), emitting explicit unary voter lists of size $O((m+n)^2(q+m+n))$. Hence neither lies in $\mathrm{coNP}$ unless $\Sigma_2^p = \mathrm{coNP}$ ($\mathrm{NP} = \mathrm{coNP} = \mathrm{PH}$), nor in $\Pi_2^p$ unless $\Sigma_2^p = \Pi_2^p$. Completely settles the conjecture for both problems under standard PH non-collapse assumptions.

---

## 2. Independent Line-by-Line Proof Audit

- **Preprocessing & Degenerate cases (`I_NO`, `I_YES`):** Verified duplicate/contradictory literal elimination, $q = 0$ (`I_NO`: $c$ gets $\le 1 < 4$ in each subelection), empty surviving term (`I_YES`: $w$ gets $\le 1 < 4$), and padding $m' = \max(m, 1)$, $n' = \max(n, m' + 4)$ ($k \ge 5$, $M \ge 70$, $T \ge 63000$ even).
- **Lemma 1 (3-DNF inclusion-exclusion):** Verified exact identity $\Delta_{\mathrm{DNF}}(F) = 2M \sum_{r=1}^q I_r(F) - \gamma$ for all $F \supseteq \{c, w\}$, including $N_r = \emptyset$ ($\mathrm{const}_r = 2M$), $P_r = \emptyset$ ($U = \emptyset$, $S = N_r \neq \emptyset$), and per-term vote cap $\le 14M$.
- **Section 3.4 ($K_c, K_w$, parity-absorber, balanced padding):** Verified $K_w - K_c = \beta + \gamma$ in both $\sigma_{\mathrm{shift}} \ge 0$ and $\sigma_{\mathrm{shift}} = -1$ ($\beta = -1, \gamma = 0$), nonnegativity of $d_L, d_R, d_R', c_L, w_L, c_R, w_R$, exact initial scores $(s_L^0, s_R^0)$, and $h(z) \ge T - 7qM - 1$ for $z \in X$.
- **Lemma 2 (Finalist Dominance):** Verified $|X \setminus F| \ge 2n' - k = n' - m' + 1 \ge 5$, $\mathrm{score}_F(z) \le 2T + 14qM + 2m' + 3n'$ for all $z \in F \setminus \{c, w\}$ (no non-`b_L`/`b_R`/penalty/3-DNF/padding vote passes `c`), and lower bounds $\ge 7T - 37qM - 4$ (when $w \in F$) and $\ge 14T - 72qM - 9$ (when $w \notin F$), gap $5T - 51qM - 2m' - 3n' - 5 > 0$.
- **Lemma 3 (Soundness):** Verified $\mathcal{S}(y^*)$ state transitions on $y_j$ are pairwise disjoint and exhaustive, Invariant 1 ($M_R = T+1, c \in F, M_L \ge T$), Case 1 ($\mathrm{bumped}_L = \mathrm{True}$: $b_L \notin F$ gives $+T$ to $c$ so $\mathrm{score}_F(c) - \mathrm{score}_F(w) \ge T - 1 - (m'+n') > 0$), Case 2 ($\mathrm{bumped}_L = \mathrm{False}$: $\{c,w,b_L,b_R\} \subseteq F$, $n_w = 0$, $n_c \le K_c$, exact counting identity $(\star)$, Subcase 2a $\ge \beta + 1$ winning both CCPV/DCPV, Subcase 2b forces $n_{y_j} = 1$, $n_{x_i^+}+n_{x_i^-} = 1$, $I_{r^*}(F) = 1$, giving $\ge 2M - 1 > 0$).
- **Lemma 4 (Completeness):** Verified Phase 1 reads $\hat{y}$ (starting with fixed $u$: `y_0 > w > c > ...`), Phase 2 plays falsifying $\hat{x}$, exact $M_L = T, M_R = T+1$, exact $F$, exact cancellation of $Y$-penalty vs Phase-1 votes when $\hat{y}_j = 0$, and exact $\mathrm{score}_F(c) - \mathrm{score}_F(w) = \beta$ (`W = {w}` for CCPV, `W = {c, w}` for DCPV).
- **Lemma 5 (Polynomial time & unary size):** Verified $|V_{<u}| = (6 + 2m' + 4n')T + 3 - K_c - K_w - 2m' - 2n' \le 2|C|T = O((m+n)^2(q+m+n))$.

---

## 3. Independent Zero-Float Verification Script

Wrote a completely independent script at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_hhr_verify.py` (without reading or copying `targets/hhr-1203.0411-plurality-partition/verify.py`).

### Raw Output (`check3_hhr_verify.py`)
```
=== Independent Zero-Float Verification of hhr-1203.0411-plurality-partition ===
  [Small exact n'=2 sweep] 44/44 formula-mode pairs verified exhaustively (all 16 truth tables + 6 extra).
  [Full-param sweep] 16x2 instances verified; materialized_checks=1; plays=1256
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).
```

### Author `verify.py` & Zero-Float AST Audit
Command: `.venv/bin/python -B -W error -u targets/hhr-1203.0411-plurality-partition/verify.py` (exit `0`):
```
[Suite 1] Degenerate cases & preprocessing...
  PASS: I_NO, I_YES, contradictory/duplicate literal preprocessing verified.
[Suite 2] Lemma 1 exact 3-DNF identity & full materialized-ballot equivalence...
  PASS: Lemma 1 exact on 512/512 subsets; 4/4 uncompressed materialized-ballot matches.
[Suite 3] 100% exhaustive minimax on 20 diverse QSAT_2 formulas (CCPV & DCPV)...
  PASS: 40/40 exact minimax matches (111648 leaves evaluated).
[Suite 4] Full PROOF.md parameters (n'=max(n, m'+4)): 60 QSAT_2 instances x 2 modes...
  PASS: 88 YES instances + 30 NO instances verified across 10136 game plays (CCPV & DCPV).
[Suite 5] Zero-float & zero-ast.Div AST audit of verify.py...
  PASS: 0 float literals, 0 float references, 0 ast.Div operators.
PASS
```
Independent Python AST audit (`ast.Constant(float)`, `ast.Div`, `float`/`complex` names):
- `check3_hhr_verify.py`: `AST_BAD= []`
- `targets/hhr-1203.0411-plurality-partition/verify.py`: `AST_BAD= []`

*(Note: `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.)*

# Independent Check Report (`check-2`): `kazda-1602.03124-deltamatroid-tutte-berge`

**Verdict:** `PASS`

## 1. Statement Faithfulness (Primary Source vs. `TARGET.md` & `PROOF.md`)
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1602.03124.src` unpacked to `/tmp/unpack_1602_03124/acm-revised-submission2.tex` (2,796 lines; KKR *SODA 2017* / *ACM TALG* 15(2) Art. 22, 2018/2019).
- **Open question verbatim match:** `acm-revised-submission2.tex` lines 299–310 ask for a **Tutte–Berge-like duality theorem** generalizing the classical Tutte–Berge formula from graph matching to Edge-CSP instances over even $\Delta$-matroids (not merely an algorithmic LP formulation without an explicit combinatorial dual maximization formula). `TARGET.md` captures this verbatim, including all quantifiers, Edge-CSP conventions (Boolean edge CSP where every variable appears in the scope of at most/exactly 2 constraints — degree-2 variable incidences `(v, C)` with defect `inc(f)`), and the combinatorial objective `val(y, S, p)` in `PROOF.md` Definition 1.
- **Definition & Theorems:** `Even \Delta-matroids` (`acm-revised-submission2.tex` lines 401–441, 772–784), `alg:Improve` (lines 925–962), `thm:correctness` (lines 985–1003), `section:contracting` (lines 1018–1140), `lemma:Improve` (lines 1255–1305), `def:Blossom` (lines 1564–1580), `lemma:IprimetoI` (lines 1697–1783), and `lemma:reach` (lines 1792–1840) all match `PROOF.md` (lines 1–433) without quantifier drift, hidden restrictions (no linearity/representability assumption, no binary matroid restriction), or relaxed hypotheses.

## 2. Independent Proof Verification (`PROOF.md`)
- **Weak Duality & Complementary Slackness (Proposition 2):** Verified. For `y in {-1, 0, +1}^E`, pairwise-disjoint nonempty `S_1, ..., S_q \subseteq V`, and parities `p_{C,j} in {0, 1}` (supported where `S_j \cap sc(C) \neq \emptyset`), `sum_{e \in sc(C)} y_e a_e - sum_{j : S_j \cap sc(C) \neq \emptyset} 1_{par_j != p_{C,j}}` separates neatly via `Phi_C`, and summing over `(v, C)` pairs gives `inc(f) >= q + sum_C min_{a \in R_C} (...)` with equality iff CS-1, CS-2, CS-3 hold.
- **Bidirectional Classical Tutte–Berge Equivalence (Theorem 3):** Verified in both directions (`val(y, S, p)` <-> `c_{odd}(G - U) - |U|` on graph matching Edge-CSPs, including non-zero `y` edges encoding matched-component vs. `U`-endpoint choices).
- **Structural Lemmas (Lemmas 4–7):** Verified even-parity projection preservation onto `{x}` / `v_D` (Lemma 4), no-mixed-2-flip under `|a \oplus b| = 2` (Lemma 5), mixed-sign parity lifting (Lemma 6), and sharpness of `s_1 = -1` (Lemma 7).
- **Strong Duality (Section 5, Case 1 `LEAF_NO` & Case 2 `BLOSSOM_NO`):** Verified:
  - Case 1 (`LEAF_NO`): `S = []`, `y_{(v, C)} = d(v, C)(1 - 2 f(v, C))` with `d \in {+1, -1, 0}` from `T`-orientation gives CS-1..CS-3 cleanly (`Phi_C >= 0` for `C \in C(T)` via no-shortcuts / shortest alternating-step property; `>= 0` elsewhere).
  - Case 2 (`BLOSSOM_NO`): Contracted instance `I^b` and labeling `f^b` eliminate blossom variables `B_V` cleanly; `N1–N3` establish `S_b` partition merge (`T_idx`, `Tc_idx`, `S_new = B_V \cup \bigcup_{j \in T_idx} (S_{b,j} \setminus N_scope)`), `y` lifting (`0` on `B_V`), and `p` parity XOR lifting including `p_{bloss}(D)` and multiple-visit constraints (`D` visited `r >= 1` times in `B`), preserving exact duality `val = 2|V| - |C|`? (`val = inc(f^*)`).

## 3. Independent Exact Computational Check (`notes/indep_check_check-2.py`)
Written purely from `acm-revised-submission2.tex` + `PROOF.md` before inspecting `verify.py`:
- **Command:** `.venv/bin/python -u targets/kazda-1602.03124-deltamatroid-tutte-berge/notes/indep_check_check-2.py`
- **AST check:** `floats: [] divs: [] float_calls: []` (strictly integer/`tuple`/`set` exact arithmetic).
- **Result:** Exit code `0`, printed `PASS: all independent exact checks for kazda-1602.03124-deltamatroid-tutte-berge passed`.
  - Exercises Lemmas 4–7 (incl. Vamos `V8` with 65 bases & `s_1 = -1` sharpness), KKR Algorithm 1 with full `lemma:Improve` + `lemma:IprimetoI` blossom improvement lifting, Theorem 1 `Case 1`/`Case 2` dual extraction, Theorem 3 classical Tutte–Berge vs. brute-force on Petersen (`def=0`), nested `K_3`-of-`K_3`s (`def=1`), and 25 random graphs, Section 6 worked example (`M2xM2 + 2K3s`, `val=2`), 15 twisted non-linear Vamos `V8` instances vs. brute-force, and coupled multi-blossom `2xV8` instance (`val == inc(f)`).

## 4. Author `verify.py` Verification
- **Command:** `.venv/bin/python -u targets/kazda-1602.03124-deltamatroid-tutte-berge/verify.py`
- **AST check:** `floats: [] divs: [] float_calls: []`
- **Result:** Exit code `0`, printed `PASS` across all 6 suites (`Suite 1` Core Algebraic Lemmas, `Suite 2` Classical TB & Direction-2, `Suite 3` Multi-Blossom & `M6`, `Suite 4` Non-Linear Vamos `V8`, `Suite 5` Edge Cases incl. `r=0, 1, >=2` merges & depth `>=3`, `Suite 6` 183 randomized stress instances with 152 brute-force checked).

## 5. Gate 2 Novelty Status
- `targets/kazda-1602.03124-deltamatroid-tutte-berge/notes/novelty-gate2-watch-6.md` is already present (`@watch-6` PASS in `#1236`). Ready for blind audit (`@audit-1` / `@audit-2`).

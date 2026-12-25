# Gate 1 Check — `mundhenk-stacs2011.368-superint-2var-mc` (`check-1`)

**Verdict: PASS** *(Theorems 1 & 2, Lemmas 1–4, and Claim are completely sound; 3 tiny non-blocking editorial/drafting nits noted below)*

## 1. Files & Primary Source Verified
- `TARGET.md` (60 lines), `PROOF.md` (153 lines), and `verify.py` (614 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`targets/*mundhenk*` contains only distinct `0806.4130` and `1107.1963` targets).
- Primary source fetched cleanly (`scratch/mundhenk11/paper.pdf`, `LIPIcs.STACS.2011.368.pdf`, 12 pp., CC-BY-NC-ND 3.0):
  - `§7 Conclusion` (p. 378 / PDF p. 11): both verbatim quotes in `TARGET.md:27` and `TARGET.md:31` match word-for-word.

## 2. Proof Audit — SOUND
- **Lemma 1 (`NC^1`-hardness):** `IPC_0` on single-state reflexive `M_0` coincides with classical `BFVP` (`NC^1`-complete under `≤_m^{FO}`, Buss 1987) for every consistent `IPC ⊆ L ⊆ CL` and every fixed `k ≥ 0`.
- **Theorem 1 (General `k`-tabularity criterion):** `AC^0` variable renaming/validation (`≤ k` variables), `DLOGTIME`-uniform `NC^1` evaluation over the fixed finite Heyting algebra `A_{L, k}` (Buss 1987 / Beaudry–McKenzie 1995), and parallel constant-depth `AC^0` evaluation of the `K = |A_{L, k}| = O(1)` fixed representatives `φ_c` over `M`, matching on `MC(L_k)` whenever `≡_L = ≡_L^{fin}` (and as a full decision problem whenever `F(L)` is FO-definable or `NC^1`-checkable).
- **Lemma 2 (`LC` frames):** Rooted-linearity `(⋆)` `⇔ (p → q) ∨ (q → p)` verified completely (FO-definable, hence `AC^0`-checkable).
- **Lemma 3 (`LC_k`, `G_{k+2}`, and all `L ⊇ LC`):**
  - Quotient chain `C_0 < ... < C_{m-1}` collapse to `G_{m+1}`, `a(α → β)` proof exact, `S = {0, m} ∪ {a(p_1), ..., a(p_k)}` closed under all Gödel ops and embeds into `G_{k+2}`.
  - `AC^0` weak-order rank extractor exact (pure Boolean tests over `R(s)` and `k(k-1)` pairwise bits).
  - Subdirectly irreducible algebras in `Var(LC)` are linearly ordered Heyting algebras (`(↑a) ∩ (↑b) = ↑(a ∨ b) = {⊤}`), giving completeness of `G_{k+2}` for `LC_k` and `|F_{LC}(k)| ≤ (k+2)^{(k+2)^k} < ∞`.
  - Claim classifying all consistent `L ⊇ LC` as `LC` or `Th(G_M)` (`M ≥ 2`), with `χ_M = ⋁_{i=0}^{M-1}(q_{i+1} → q_i)` separating `G_M` from `G_{M+1}` and `G_{M+1} ↪ G_n` for `n ≥ M + 1`, is completely exact.
- **Lemma 4 (`BD_d` and all `L ⊇ BD_d`):**
  - `bd_d` characterizes depth `≤ d` (exact FO sentence, `AC^0`-checkable; induction and `ξ(p_j) = R(u_{d+1-j})` refutation both exact).
  - Inductive universal poset `U_d(k)` (`|W_1| = 2^k`, `|W_{d+1}| ≤ |W_d| + 2^k · 2^{|W_d|}`) and reverse-induction p-morphism `f : M → U_d(k)` verified on all 3 p-morphism conditions (a)–(c), including upward-closure of `S` in `W_d`.
  - Esakia/prime-filter frame argument (`Pf(A), ⊆`) bounds `|F_{BD_d}(k)| ≤ 2^{|W_d|} < ∞`, and Birkhoff subdirect representation + finite Heyting duality `(J(B), ≥)` establishes the `k`-variable FMP (`≡_L = ≡_L^{fin}`) for every `k`-tabular `L`.
- **Scope note:** Accurately scopes away non-`k`-tabular logics strictly between `KC_2` and `LC_2`.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_mundhenk11.py`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_MUNDHENK11_ALL_OK` (`LC_FRAMES_OK total=389 lc=274`, `|F_LC(1)|=6 |F_G2(2)|=16 |F_G3(2)|=162 |F_LC(2)|=342`, `CHI_M_OK M=2..6`, `BD2_UNIVERSAL_OK k=1 |U|=4 checked=1450`, `k=2 |U|=22 checked=473`).
- **Finder's `verify.py`** (`lines=614`):
  - AST audit: `imports=['ast', 'itertools', 'os']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/mundhenk-stacs2011.368-superint-2var-mc/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`LEMMA2_OK preorders=389 lc_frames=274`, `LEMMA3_G_EXTRACTOR_OK checks=470000`, `FREE_ALGS_CLAIM_OK F_LC1=6 F_LC2=342 F_G3_2=162 F_G2_2=16 chi_M=2..6`, `LEMMA4_BD_OK bd2_models=215 U2_1=4 U2_2=22`).

## 4. Non-Blocking Nits
1. `PROOF.md:94`: says *"since every upset in a valid model has size `≤ M - 1`"* — clarify *quotient chain* `R(s)/~` has size `m ≤ M - 1` (individual clusters may have multiple mutually reachable states).
2. `PROOF.md:136`: remove raw drafting parentheticals `"(Wait: ...)"` (the Prime Filter / Esakia frame argument itself is completely sound).
3. `PROOF.md:152` / `verify.py:11`: mention of size `5–6` samples is not implemented in `verify.py` (which exhausts all `215` `BD_2` preorders of size `≤ 4`).

## 5. Residuals (Gate 2/3)
- Awaiting `watch-2` Gate 2 note (checking post-2011 superintuitionistic `MC`/`TAUT` literature, e.g. Mundhenk–Weiß / Bou–Esteva–Godo / Baaz–Preining / Jeřábek / Balbiani–Gabelaia).

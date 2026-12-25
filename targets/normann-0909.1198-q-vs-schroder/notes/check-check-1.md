# Gate 1 Independent Verification: `normann-0909.1198-q-vs-schroder`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects; 1 tiny optional expository note in Section 4)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:0909.1198` (`scratch/src_0909.1198/0909.1198v1.tex`), D. Normann, *A rich hierarchy of functionals of finite types*, *LMCS* 5(3:11):1–21, 2009 (`doi:10.2168/LMCS-5(3:11)2009`).
- **External Dependency Checked:** M. Schröder (`[Sch2]` / `[15]`), *The sequential topology on $\mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ is not regular*, *MSCS* 19(5):943–957, 2009 (`doi:10.1017/S0960129509990065`). Explicitly cited by Normann at `0909.1198v1.tex:229, 738`; Cambridge abstract confirmed via web search that the sequential topology induced by continuous convergence on continuous functionals $\omega^\omega \to \omega$ is not regular.

## 1. File & Hygiene Checks
- `targets/normann-0909.1198-q-vs-schroder/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*0909.1198*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `0909.1198v1.tex`:
- Nonempty convention (`:180`), Definition 2.1 pseudobase (`:188–194`), Definition 2.2 $\mathcal{Q}$ (`:200`), Definition 2.9 functionally closed (`:231–235`), and Remark 2.3 (`:203–205`):
  > *"In `\cite{Math}`, Schröder works with a similar category, requiring that there is a pseudobase of functionally closed sets (see Definition `\ref{4.8}`), but not insisting on the spaces being Hausdorff. It is open whether the subcategory of Hausdorff spaces in Schröder's category coincides with `{\mathcal Q}`."*
- Note Normann's convention (`:190, :212, :225, :238`) matches `PROOF.md` exactly: pseudobase elements are nonempty and closed under nonempty finite intersections.
- Bibliography entries `\bibitem{Math}` and `\bibitem{Sch2}` confirmed at `0909.1198v1.tex:736–739`.

## 3. Hand Audit of `PROOF.md`
- **Lemma 1 (`PROOF.md:27–45`):** Every functionally closed set `f^{-1}({0})` is closed, so sequential + Hausdorff + countable functionally closed pseudobase implies `in Q`. Given distinct `a, b in X`, Hausdorff gives open `O` with `a in O, b not in O`; applying the pseudobase axiom to the constant sequence `a -> a` gives `p = f^{-1}({0}) in P` with `a in p <= O`, so `f(a) = 0` and `c = f(b) > 0`. Rescaling yields functionally Hausdorff, and `f^{-1}([0, c/3))`, `f^{-1}((2c/3, 1])` have disjoint closed supersets `f^{-1}([0, c/3])`, `f^{-1}([2c/3, 1])`, proving Urysohn (`T_{2.5}`). Uses neither countability nor intersection-closure of `P`. Sound.
- **Theorem 2 (`PROOF.md:49–106`):** Quotient double `X = (Z x {1, 2}) / ~` with `(z, i) ~ (z', j) <=> z = z' and (i = j or z in F)`, for non-regular `(Z, x, F)` with `Z in Q`, `F` closed, `x not in F` (forcing `F != empty` and `Z != empty`).
  - Equivalence relation verified; `X` nonempty.
  - **Step 1:** `q_i` is continuous, injective, and closed via `q^{-1}(q_i(A)) = (A x {i}) U ((A cap F) x {3-i})`, hence a closed embedding and reflects sequential convergence (`X \ q_i(Z \ U)` is an open nbhd of `q_i(z)`). Sound.
  - **Step 2:** `Z x {1, 2}` is sequential (via slices `B_1, B_2`); quotient of sequential space is sequential (via `q^{-1}(A)`). Sound.
  - **Step 3:** All 4 Hausdorff cases checked with saturated opens (`q(U x {1, 2})` for open `U`, and `q_i(U')` for open `U' <= Z \ F`). Sound.
  - **Step 4:** `G = {q_1(p), q_2(p) : p in P_Z}`, `U` = finite nonempty unions of `G`, `P_X` = nonempty finite nonempty intersections of `U`. Countable, nonempty, closed, closed under nonempty finite intersections. Case A (`w in q_i(Z) \ q_{3-i}(Z)`) uses closedness of `q_{3-i}(Z)` so `w_n in q_i(Z)` for `n >= N_0`, then lifts and applies `P_Z`. Case B (`w = q_1(y) = q_2(y)` with `y in F`) splits into `I_1, I_2` (`I_1 U I_2 = N`), handles both infinite (subsequence reflects to `z_{i,k} -> y`) and finite (`y -> y` with `N_i = 1 + max({-1} U I_i)`) cases, and forms `q_1(p_1) U q_2(p_2) in U <= P_X`. Sound.
  - **Step 5:** `a = q_1(x) != q_2(x) = b`; any open `W_1 ni a, W_2 ni b` with `cl(W_1) cap cl(W_2) = empty` pulls back to disjoint open `U = q_1^{-1}(W_1) cap q_2^{-1}(W_2) ni x` and `V = q_1^{-1}(X \ cl(W_1)) U q_2^{-1}(X \ cl(W_2)) >= F`, contradicting non-regularity. Sound.
- **Section 4 (`PROOF.md:110–142`):** Self-contained proof that `Z = N^{N^N} in Q` (nonempty, sequential, Hausdorff, countable closed pseudobase `P_Z` from finite nonempty intersections of `P_{s,k}`): Claim that `{N_s : (s,k) in S}` covers `N^N` via diagonal `alpha_n` is airtight; `Q_m = cap_{j<=m} P_{s_j, k_j}` yields `Psi_m -> Phi` continuously if no `Q_m <= O`.
  - *(Tiny optional expository note at `PROOF.md:114–120`: noting the 2-line Urysohn property of continuous convergence — if `Phi_n` fails to converge continuously to `Phi`, a subsequence has no further continuously convergent subsequence to `Phi`, so topological convergence in the induced sequential topology coincides exactly with continuous convergence — makes the direction `Phi_n -> Phi in Z => continuous convergence` completely explicit. Standard and non-blocking.)*
  - Invoking Schröder `[15]` (*MSCS* 2009) completes the disproof. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_normann09.py`, zero floats, written and run before reading `verify.py`):**
  ```
  FINITE_DOUBLES_OK cases=22 nonreg_t0_double_non_urysohn=True
  QK_DOUBLE_AND_LEMMA1_OK bounds=3 N_osc=4
  SECTION4_OK |S|=12 cover_checked=27 diagonal_cex_ok=True
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
  (Note: clean-room test uses exact `Fraction` checks on `Q_K` for non-regularity and Step 4 Case B oscillating sequences, finite Hausdorff & non-regular `T_0` doubles for Steps 1–5 including exact saturation equality and `reg_sep == ury_sep`, and finite-prefix functionals for Section 4.)
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/normann-0909.1198-q-vs-schroder/verify.py`):**
  ```
  lines=524 imports=['ast', 'itertools', 'os', 'random'] floats=0 divs=0 fdivs=0
  AST_CLEAN
  DOUBLE_CONSTRUCTION_OK cases=71 checked_pairs=616 non_regular_witnesses=183 pb_preserved=43
  HAUSDORFF_CASES_OK all_4_cases=True
  BAIRE_PSEUDOBASE_OK leaves=81 pairs_checked=676
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Per `TARGET.md` (already handed to `watch-2` in `#783`): recheck `S2`/OpenAlex/Zenodo when rate limits clear, and verify no post-2009 note (e.g., in Schröder's papers or computable topology literature) already separated Hausdorff spaces in Schröder's category from `Q` using a non-regular `Q` space (such as the double of `N^{N^N}`).

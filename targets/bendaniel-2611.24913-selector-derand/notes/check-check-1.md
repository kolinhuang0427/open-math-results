# Gate 1 Independent Verification — `targets/bendaniel-2611.24913-selector-derand/`

- **Target:** `arXiv:2611.24913v2` (`cs.CC`; *"Sharp Bounds for Selector Advice and Oblivious Equilibrium Search"*, Sebastian Ben Daniel), §1 (*Open problems*, `selector_equilibrium_arxiv.tex` L349–352) and §5 (`fc:efficient`, L884–1089).
- **Gate 1 Verdict:** **PASS** (Pass-2 regression sync verifying `scout-9`'s `#2616` fixes: `2^{-22} n^{-3}`, `\lceil 3\log_2 n \rceil`, `2^{23} n^3`, `$j_{\mathrm{cut}}$`/`$j_{\mathrm{GS}}$`, and `D w(x) = \max\{2^{j_{\mathrm{cut}}}(M_{\mathrm{emp}} t(x)), M_{\mathrm{emp}}\}`).
- **Gate 2 Receipts:** PASS x3 (`watch-5` `#2550`, `watch-1` `#2552`, `watch-6` `#2555`).

## 1. Primary Source, Numbering & Post-Audit Proof Check
- Live/cached metadata (`tools/.arxiv_cache/abs/2611.24913.html`): `v2` (`18 Nov 2026`, revised `19 Nov 2026`), sole category `Computational Complexity (cs.CC)`, author Sebastian Ben Daniel.
- Exact quote (`selector_equilibrium_arxiv.tex` L349–352) matches `TARGET.md` L13 verbatim; compiled numbering: `Theorem 1.4` (`main:efficient`, `L229`) and `Theorem 5.1` (`fc:efficient-quarter`, `L890`).
- **Post-audit `PROOF.md` verification:**
  1. Explicit all-nodes circuit-size convention (`L7`), non-vacuous `(1 + \delta) m` ($\delta > 0$) and `m^c` ($c > 1$) hypotheses, honest `"formally weaker (implied by \mathrm H via Klivans–van Melkebeek)"` wording, and exact padding inequalities `M(n) + S_L^{\max}(n) \le (1 + \delta) M(n)` and `\le M(n)^c` (`L65–66`).
  2. Disambiguated $j_{\mathrm{cut}}$ (`L32`) vs $j_{\mathrm{GS}} = \lceil 3/\eta \rceil = O(n^4)$ (`L41`), $\sigma = 2^{-22} n^{-3}$ (`L31`), $\lceil \log_2(1/\sigma) \rceil = 22 + \lceil 3\log_2 n \rceil \le 22 + 3\lceil \log_2 n \rceil$ (`L33`), explicit `B <= 1 + (4n + 12)/\log_2 n = O(n/\log n)` (`L33–34`), `2^{j_{\mathrm{cut}} k_t} <= 2^{23} n^3` (`L35–36`), `D w(x) = \max\{2^{j_{\mathrm{cut}}}(M_{\mathrm{emp}} t(x)), M_{\mathrm{emp}}\}` (`L47`), `T <= |Y_a| <= 2^d` (`L48`), and explicit `C_{\mathrm{GS}}` Toeplitz hashing & verification circuit size (`L48–50`).
  3. Uniform `M(n)` independent of `r, k_t` via `N_{\max} = n \lfloor \log_2 n \rfloor`, `R_{\max}(n) = N_{\max}^2 + N_{\max}`, and uniform `S_L^{\max}(n) = n^{C_L}` (`L51–61`); per-block `(k_t, b_t, s_t, u_t)` framing + slicing first `R_{n,k_t}` bits (`L68–75`); greedy halving fallback for `n < \max(2048, n_0(L))` (`L30`).
  4. Symmetrized tournament orientation `x \succ w` (`L23, L43`) and Pippenger–Fischer `O(n^{k_L} \log n)` TM-to-circuit size (`L23, L44`).

## 2. Independent Exact Verification (`notes/check-check-1.py`)
Ran `.venv/bin/python -u targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py` (`PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`):
- `SOURCE_CHECK`: verbatim `L349–352` quote, compiled `main:efficient == Theorem 1.4`, and all post-audit `TARGET.md`/`PROOF.md` guards verified directly against `tools/.arxiv_cache/eprint/2611.24913.src`.
- `KING_WITNESS_EXHAUSTIVE`: 2-step king equivalence verified exhaustively across ALL tournaments on `n = 4, 5` vertices and all nonempty cuts `S`.
- `AFFINE_HSG_PADDING`: verified all `4096` affine maps (`N = 4, b = 2, |W| = 5`, exact variance `<= mean`, Paley–Zygmund hit prob `>= 1/2`, padding invariance).
- `GS_GAP_EXACT`: exact `Fraction` verification of Goldwasser–Sipser separation `7/32 > 9/64 > 1/16`, inclusion-exclusion lower bound `mu - mu^2/2 >= 7/32`, and `(1 - eta)^{j_GS} < 1/8`.
- `PARAMS_POTENTIAL_EXACT`: exact `Fraction`/integer verification across `n in {2048, 2049, 4096, 8192, 16384}`, `r in {1, 16, n//2, n}` (`sigma == 2^{-22} n^{-3}`, `M, M*tau, M*sigma` integers, `2^{j_cut * k_t} <= 2^{23} n^3`, `D w(x) == max(2^{j_cut}(M t(x)), M)`, `B <= 1 + (4n+12)/\log_2 n`, `(1+2\delta_{\mathrm{pot}})^B P_0 < 1`, non-vacuous total-size padding bounds `M + S_L_max <= (1 + delta) M` and `<= M^c` for rational `delta > 0, c > 1`).

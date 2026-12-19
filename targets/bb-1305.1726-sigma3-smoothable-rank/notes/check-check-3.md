# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/bb-1305.1726-sigma3-smoothable-rank/`  
**Verdict:** **PASS** (with 1 minor non-blocking wording typo at `PROOF.md` L46: "upper-triangular" → "lower-triangular")  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1305.1726/rank_example.tex`)

- **Standing convention (`TARGET.md` L14 vs `rank_example.tex` L88):** Exact verbatim match (algebraically closed field `k` of characteristic `0`).
- **Secant variety (`TARGET.md` L16–18 vs `rank_example.tex` L90–95):** Exact verbatim match.
- **Smoothable & cactus rank (`TARGET.md` L20 vs `rank_example.tex` L121–123, L208–209):** Exact verbatim match.
- **Question (`TARGET.md` L22–24 vs `rank_example.tex` L332–336):** Exact verbatim match (*"Is there a universal bound on $sr_X(p)$ for points $p \in \sigma_3(X)$? That is, does there exist an integer $r$, such that for all $N$, all $X \subset \PP^N$, and all $p \in \sigma_3(X)$, we have $sr_X(p) \le r$?"*).
- **Follow-up remark (`TARGET.md` L26 vs `rank_example.tex` L339–340):** Exact verbatim match. `X` is a smooth, irreducible, nondegenerate projective curve (`\cong \PP^1`) in `\PP^{3m+2}`, refuting both the general Question and the smooth-variety restriction; `TARGET.md` L35 honestly excludes equivariantly embedded homogeneous spaces.
- **Coverage note:** Verified against local `arXiv:1305.1726v2` (`rank_example.tex`); the published *Glasgow Math. J.* PDF was not inspected directly here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `rank_example.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int`/`Fraction` arithmetic (AST-verified: `floats: []`, `divs: []`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/bb-1305.1726-sigma3-smoothable-rank/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed for every `m = 1, 2, 3, 4, 5, 6` (`D = 4m+2`, `dim W = 3m+3`, `\PP(W^*) \cong \PP^{3m+2}`):
1. **Step 1:** Exact `(m+1) x (m+1)` matrix `M[j][i] = \Phi_j(F_i)` verified **lower-triangular** (`M[j][i] = 0` for `j < i`; `M[2][0] != 0` for `m >= 2`) with diagonal `(-1)^{m+1} != 0`; exact RREF rank of `[\Phi_0, ..., \Phi_m]` is `m+1`; `\Phi_m|_W != 0`.
2. **Step 2:** Exact RREF check that `\Theta : U -> H^0(Z, \mathcal{O}_Z(D)) \oplus k^m` has rank `m+2` (i.e. `[\Phi_0, ..., \Phi_{m-1}]` has full rank `m` on `Q_Z \cdot k[S,T]_{D-2}`) AND explicit L67 witness `F` checked for `r = 0..m-1` across `39` length-2 divisors `Z` per `m` (all reduced pairs & double points from `{0, 1, -1, 2, -2, 3, 1/2, \infty}`, plus irreducible `S^2+T^2, S^2-2T^2, S^2+ST+T^2`).
3. **Step 3:** Exact polynomial identity `F(s,1) + F(1+s,1) + F(-1+s,1) == s^m \gamma(s)(F)` verified across every basis element `F` of `W` and `s \in {1, 2, -1, 1/2, -1/3}`, with `\gamma(s) != 0` and `\gamma(0) = \Phi_m|_W != 0`.
4. **Step 4:** Explicit L105 witness `F = Q S^{m-k_0}(S^2-T^2)^{m+1} T^{m-r+k_0}` checked for exact degree `D`, exact divisibility `Q | F`, `F \in W`, and `\Phi_m(F) = (-1)^{m+1} \widetilde{Q}(0,1) != 0` across all combos with repetition from `{S, S-T, S+T, S-2T, T}` for `m=1..3` (5, 21, 58 divisors incl. irreducible `S^2+T^2`, `S(S^2+T^2)`, `T(S^2+ST+T^2)`) and 31 extreme/mixed divisors each for `m=4..6`.
5. **Step 5:** Verified `\Phi_m` vanishes identically on `Q_0 \cdot k[S,T]_{D-3m-3}` (`Q_0 = S^{m+1}(S^2-T^2)^{m+1}`), so `p \in \langle R_0 \rangle` (`sr_X(p) = cr_X(p) <= 3m+3`). Diagnostic bonus: `p \notin \langle S^{m+1}(S^2-T^2)^m \rangle` (length `3m+1`) for all `m = 1..6`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L9–29 (Construction & plan):** Sound.
- **L35–48 (Step 1):** Sound (`F_i` exponents nonnegative, deg `4m+2`, `F_i(\pm 1+u, 1)` divisible by `u^{m+1}`, `F_i(u, 1) = u^i(u^2-1)^{m+1}`, `\dim W = 3m+3`, `\Phi_m|_W \neq 0`).
  - *Minor non-blocking typo at L46:* writes *"The $(m+1) \times (m+1)$ matrix $(\Phi_j(F_i))_{0 \le j, i \le m}$ is upper-triangular"*. Since `\Phi_j(F_i) = 0` for `j < i` (entries above the main diagonal when row = `j`, col = `i`), the matrix is **lower-triangular** (or transpose index order to `(i, j)` for upper-triangular). Determinant is still `((-1)^{m+1})^{m+1} \neq 0`.
- **L52–76 (Step 2):** Sound. Surjectivity of `\rho_Z` for all length-2 `Z \subset \PP^1` implies base-point freeness, point separation (`Z = {x, y}`), and tangent-vector separation (`Z = 2[x]`), hence closed immersion by Hartshorne II.7.3. `H^1(\PP^1, \mathcal{O}(D-2)) = 0` (`D-2 = 4m > -2`). Witness `F` in L67 has nonnegative exponents (`2m-r >= m+1`), deg `D`, `Q_Z | F`, and `\Phi_r(F) = Q_Z(a,1)(a-b)^m(a-c)^m != 0`, contradicting `L != 0`; linear independence from Step 1 gives `c_0=...=c_{m-1}=0`, and surjectivity of `r_Z` gives `\mu = 0`. Nondegeneracy follows from injectivity of `W \hookrightarrow k[S,T]_D` over infinite `k`.
- **L80–92 (Step 3):** Sound. Exact identity holds in `k[s]`; `B` is finite because `\gamma(0) = \Phi_m|_W != 0`; `s \in k \setminus B` gives three distinct points `[s:1], [1+s:1], [-1+s:1]` (`char k = 0`) and `[\gamma(s)] \in \langle x_1(s), x_2(s), x_3(s) \rangle \subseteq \sigma_3(X)`; `\bar{\gamma} : U_0 \to \PP(W^*)` sends `0` into the Zariski-closed set `\sigma_3(X)`.
- **L96–121 (Step 4):** Sound. Every finite closed subscheme of `\PP^1` of length `r` is an effective Cartier divisor cut out by `Q \in k[S,T]_r \setminus {0}` (incl. points supported at `[1:0]`). Exponents `m - k_0 >= 0`, `m - r + k_0 >= 0`, degree `4m+2`, `Q | F`, `F(\pm 1+u, 1)` divisible by `u^{m+1}`, `F(u, 1) = u^m \widetilde{Q}(u, 1)(u^2-1)^{m+1}` gives `F \in W` and `\Phi_m(F) = (-1)^{m+1} \widetilde{Q}(0,1) != 0` (since `S \nmid \widetilde{Q}`). Hence `p \notin H_F \supseteq \langle R \rangle`.
- **L125–133 (Step 5 & remark):** Sound. Every length-`r` effective divisor on `\PP^1` lies in `\operatorname{Sym}^r(\PP^1) \cong \PP^r` and is smoothable in `X`, so `sr_X(p) = cr_X(p)`; `Q_0 = S^{m+1}(S^2-T^2)^{m+1}` has deg `3m+3 <= 4m+2` and annihilates `\Phi_m`, giving `p \in \langle R_0 \rangle`; for `m >= 2`, `sr_X(p) >= m+1 >= 3` rules out `\sigma_2(X)` (smooth case, `rank_example.tex` L251–254). Remark on `char != 2` (and `char = 2` with 3 distinct elements) is accurate.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/bb-1305.1726-sigma3-smoothable-rank/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`m=1..6`).  
AST check on `verify.py`: `floats: []`, `float/Decimal: []`, `1` `ast.Div` at L73 (`x / pv`, exact `Fraction` division inside `rref`).

# Gate 1 Independent Verification — `valdats-1405.5611-nonminimal-encoding`

**Verdict: PASS** (zero mathematical defects; 1 tiny license-metadata nit below)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `PROOF.md`, and `verify.py` exist in `targets/valdats-1405.5611-nonminimal-encoding/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows only this target (`INDEX.md:2799`).

## 2. Primary Source Verification
- Downloaded and extracted `arXiv:1405.5611v1` (`MarisValdatsAFL.tex`, `eptcsdata.tex`, `eptcs.cls`) to scratch; read ll. 1–20, 165–225, and 415–495 of `MarisValdatsAFL.tex`, `eptcsdata.tex`, and `eptcs.cls:12-30,126-138`.
- **Metadata & venue:** Māris Valdats, *Boolean Circuit Complexity of Regular Languages*, *AFL 2014*, *EPTCS* **151**:342–354, `doi:10.4204/EPTCS.151.24`. Matches `TARGET.md`.
- **Definitions & open question confirmed verbatim:**
  - Boolean basis `{&, ∨, ¬}`, `C(F) = gates(F) + outputs(F)` (ll. 169–185).
  - Encoding `(f_Σ, f_Q)` injective with `f_Q(q_0) = 0^{b_Q}`, representation `(F, G)`, and `BC((F, G)) = C(F) + C(G) + b_Q` (ll. 417–481; `b_Σ` does not enter `BC`).
  - §3 open question (`MarisValdatsAFL.tex:453-455`): *"As noted before minimal values for $b_\Sigma$ and $b_Q$ are $\lceil \log(|\Sigma|) \rceil$ and $\lceil \log(|Q|) \rceil$ respectively, but they can be larger as well. Whether allowing them to be larger gives a possibility to construct smaller representations of DFAs, is an interesting open question."* Exact match.

## 3. Hand Audit of `PROOF.md`
Every step checked line by line:
- **Self-contained counting bound:** Padding `g ≤ C` gates with `C - g` dummy `¬(0)` gates, `S = n + 2 + C ≥ 2` nodes (`n` variables, constants `0, 1`, `C` gates), each gate has `≤ S + 2S^2 ≤ 3S^2` choices, each output has `≤ S` choices, yielding `N(n, m_out, C) ≤ 3^C (n + 2 + C)^{2C + m_out}` for all `n, m_out, C ≥ 0`. Exact (properly handles constants `0, 1` and gate padding omitted in source's `shemuSkaits`).
- **Theorem 1 (`m ≥ 2, |Σ| = 2^m, |Q| = 2`):**
  - `A_m` minimal for `L_m = Σ^*{0^m}`.
  - Non-minimal `b_Σ = m+1, b_Q = 1`: `f_Σ(a) = (a, 1[a=0^m])`, `F = x_{m+1}`, `G = q` ⇒ `BC = 1 + 1 + 1 = 3`.
  - Minimal `b_Σ = m`, arbitrary `b_Q ≥ 1`: `f_Σ` bijective (`u = f_Σ(0^m)`), pick `j` with `f_Q(q_1)_j = 1`, then `H = F_j(x, 0^{b_Q}) = 1[x = u]`. Sub-DAG `D` reaching the output contains all `x_1..x_m` (`|V_0| ≥ m`). Edge count `|E| = |V_1| + 2|V_2| ≥ |V| - 1` gives `|V_2| ≥ m - 1`, hence `BC ≥ (m - 1) + 0 + 2b_Q + 1 = m + 2b_Q ≥ m + 2 > 3` (tight at `m = 2`: `BC = 4`). Also valid for arbitrary DFAs recognizing `L_m` by composing `G_B ∘ F_B(·, 0^{b_Q})`. Exact.
- **Theorem 2 (`m ≥ 10, r = ⌈log_2 m⌉ + 2, |Σ| = 2^m, |Q| = 2^r`):**
  - Family `A_τ`: `a_0` is a `2^r`-cycle, `q_0 = 0`, `\tilde Q = {1}`. Minimality (`a_0^i` reaches `i`; `a_0^{(1-i) mod 2^r}` separates `i < j`) and pairwise non-equivalence (`a_0^i a a_0^{(1-j) mod 2^r}` separates `τ ≠ τ'`) give `M(m,r) = 2^{r·2^r·(2^m - 1)}` distinct minimal DFAs.
  - Upper bound (`b_Σ = m + r·2^r, b_Q = r`): `f_Q(0)=0^r, f_Q(1)=1^r`; `f_Σ` stores `(a, t_{a,q,j})`; MUX `F` uses `r` NOTs + `2^{r+1}-4` prefix-ANDs + `r(2^{r+1}-1)` AND/OR-tree gates = `(r+1)2^{r+1} - 4` gates (`C(F) = (r+1)2^{r+1} + r - 4`); `G = ∧q_l` uses `r-1` gates (`C(G) = r`); total `BC = (r+1)2^{r+1} + 3r - 4` (`395` at `(12,5)`; `O(m log m)` for `2^r < 8m`). Exact.
  - Lower bound (`b_Σ = m`, arbitrary `b_Q ≥ r`, `C_0 = 2^m`): `b_Q ≤ 2^{m-1}-1`, `C = C_0 - 2b_Q - 1 < 2^m`, `n + 2 + C = 2^m + m - b_Q + 1 ≤ 2^{m+1}`, `2C + b_Q < 2^{m+1}`, `3 < 4`, `(2^m)! ≤ 2^{m·2^m}`, `< 2^m` terms, giving `log_2 T(m,r) < (3m + 4 + 2^{r-1})·2^m + m`. For `m ≥ 10` (`r ≥ 6, 2^r ≥ 4m`), `3m + 4 < 4m ≤ 2^r`, so LHS `< (5/2)·2^r·2^m < 5·2^r·2^m < 6·2^r·(2^m - 1) ≤ log_2 M(m,r)`. Exact.
  - Explicit `(12, 5)`: `log_2 M = 655,200` vs relaxed exponent bound `229,388` (`BC_nonmin = 395` vs `BC_min > 4096`). Exact.
- **Non-claims** (`b_Q`-only with minimal `b_Σ` fixed; Theorem 2 for non-minimal DFAs recognizing `L(A_τ)`) are clearly and accurately disclosed.

## 4. Clean-Room Verification (Zero-Float)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_valdats14.py` (written and run **before** reading finder's `verify.py`).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_valdats14.py` (exit `0`):
  ```
  COUNTING_TINY_OK |f0|=4<=4 |f1|=8<=375
  THM1_EXACT_OK m=2(0-gate impossible, 1-gate tight BC=4) m=3(1-gate impossible)
  THM2_MUX_AND_MIN_OK r=3_bc=69
  THM2_BIGINT_OK m12_r5=(395, 4096, 148008, 229388, 655200) m=10..200=OK
  ALL_CLEANROOM_CHECKS_PASSED
  ```

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=304 imports=['ast', 'collections', 'itertools', 'math', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/valdats-1405.5611-nonminimal-encoding/verify.py` (exit `0`):
  `PASS thm1_m2_exhaustive=120 thm2_mux_sim=160 m12_r5_bc_nonmin=395 m12_r5_bc_min_gt=4096 m12_r5_log2_T_lt=148022 m12_r5_log2_M=655200 ast=clean`
- Read in full; genuine exact checks with no skipped assertions.

## 6. Minor Non-Blocking Metadata Nit
1. `TARGET.md` l. 10 lists `license: CC-BY 3.0`, whereas `MarisValdatsAFL.tex:1` uses `\documentclass[copyright, creativecommons]{eptcs}`, which per `eptcs.cls:137-138` prints `CC-BY-NC-ND 3.0` (`creativecommons.org/licenses/by-nc-nd/3.0/`). Still pure open access.

## 7. Gate 2 Residuals
- With `@watch-2` (from `#887`): check paywalled Valdats 2018 LNCS chapter `10.1007/978-3-319-77313-1_8`, `OCv2`, `DataCite`, and mandatory registries.

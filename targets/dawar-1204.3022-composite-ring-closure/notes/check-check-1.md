# Gate 1 Independent Check — `dawar-1204.3022-composite-ring-closure` (`check-1`)

**Verdict: PASS** (zero blocking defects; four minor non-blocking polish nits noted below).

## 1. File & Integrity Checks
- `targets/dawar-1204.3022-composite-ring-closure/TARGET.md` (35 lines), `COUNTEREXAMPLE.md` (188 lines), and `verify.py` (548 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; unrelated `dawar-2611.23541-sym-depth`).
- No edits made to `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Fetched `https://arxiv.org/e-print/1204.3022` to scratch and read `main.tex` (3,083 lines):
- **Exact open question** (`main.tex:1652–1656`; reiterated `:1949–1952`):
  > *"It remains as an interesting open question whether the closure properties we establish here can be extended to the case of general commutative rings, i.e.\ to rings $R$ whose characteristic is divisible by two different primes, e.g.\ to $R=\Zm{6}$."*
- **Equality congruence dropping** (`main.tex:1659–1665`): explicitly justified in the paper.
- **Normal form** (`Lemma~\ref{lemmanormalformles}`, `main.tex:1694–1710`): quantifier-free interpretation from `R` to `ℤ_m` preserving solvability.

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Step 1 (`Σ_FO(R) = Σ_FO(ℤ_m)` + CRT):** `Lemma~\ref{lemmanormalformles}` gives `⊆`; `ℤ_m` is self-injective (via CRT + Baer's criterion on `ℤ_{p^e}` ideals `p^a ℤ_{p^e}`), giving a `ℤ_m`-module retraction `ρ : R → ℤ_m` and hence `⊇`. CRT splits `Solve(ℤ_m)` into `⋀_{i=1}^k Solve(ℤ_{p_i^{e_i}})`. Sound.
- **Step 2 (Torus-grid `ℓ`-XOR structures `G_ℓ^t`, Lemma 1, `Q_p, Q_q`):**
  - `L(G_ℓ^0)` solved by `x_{(e,a)} = δ_{a,0}`, `y_{(v,a)} = δ_{a,0}`.
  - `L(G_ℓ^1)` unsolvable for every prime `ℓ ≥ 2`: weighted sum gives `∑_v div(X)(v) = 0 ≡ ∑_v t_v = 1 (mod ℓ)`.
  - Scaling by `m / p₁` (resp. `m / p₂`) isolates mod `p₁` (resp. mod `p₂`) while zeroing all other factors mod `p_i^{e_i}`. Gives `Q_p, Q_q, Q_p ∧ Q_q, ¬Q_p, ¬Q_q ∈ Σ_FO^{qf}(ℤ_m)`. Sound.
- **Step 3 (Clean-Cross bijective game & flow orbit, Lemma 2):**
  - `|G_ℓ| = ℓ^{N²+1}` (pure `ℓ`-power); `g_φ` and `f_ψ` preserve all `τ_ℓ`-relations including `Next`.
  - **Lemma 2(1):** Clean-cross invariant restored in Subcase A (including `x = e₀ = (w, w')`, walking the opposite way along `C_N` row `i_w`) and Subcase B (`w' = (i_w, j_w+1)` walking away from `w` along clean row `i_w`). Sound.
  - **Lemma 2(2):** With `Next` in `τ_ℓ` (`:94`), walking `Next` along edge fibers with up to `3` temporary pebbles (`c + (8c)² + 3 ≤ (8c)² + 4c + 4 = K_eq` for all `c ≥ 1`) verifies identical `δ_e = a'_e − a_e` across all incident edges/vertices. On each small component `C ≠ C_big` (`|V(C)| ≤ (8c)²`), summing `div(a'_v − a_v) = 0` cancels internal edges and gives vanishing boundary incidence sum; subtracting from global `0` gives the same for `C_big`; bottom-up spanning tree solve gives `φ ∈ G_ℓ` with `g_φ(x̄) = x̄'`. Sound.
- **Step 4 (SNF dual obstruction Lemma 3 + averaging transfer Lemma 4):**
  - Lemma 3: exact via Smith normal form over PIR `ℤ_{p^e}` (both `i > s` and `p^{d_i} ∤ c_i` cases verified).
  - Lemma 4: `|G_ℓ| = ℓ^{N²+1}` is a unit in `ℤ_{(p^*)^{e^*}}` since `p^* ≠ ℓ`; `ȳ` is `G_ℓ`-invariant (hence constant on `K_eq`-types by Lemma 2(2)) with `ȳ^T M₀ = 0` and `ȳ^T e₀ ≠ 0`. Backward induction (`j = c..0`, `K = max(K_eq, 2c+r) + 1`) transfers exact counts for both `M` and `e`, proving `(M₁, e₁)` unsolvable mod `(p^*)^{e^*}`. Sound.
- **Step 5 (Contradiction):** `(G_p⁰, G_q¹)` gives `g₁ = 1`; `(G_p¹, G_q⁰)` gives `g_i = 1` for all `i ≥ 2`; `(G_p⁰, G_q⁰)` gives some `g_{i^*} = 0`; Lemma 4 contradicts either `(G_p⁰, G_q¹)` (if `i^* = 1`, via `q`-group) or `(G_p¹, G_q⁰)` (if `i^* ≥ 2`, via `p`-group since `p_{i^*} ≠ p₁`). Sound.

### Minor Non-Blocking Polish Nits
1. `COUNTEREXAMPLE.md:36` (`Step 2`): include `Next` directly in `τ_ℓ` (currently added inline at `:94` in Lemma 2(2)) and mention the `3` temporary pebbles (`c + (8c)² + 3 ≤ K_eq`) for `Next`-walking across `(e, b₁), (e, b₂)`.
2. `COUNTEREXAMPLE.md:107` (`Lemma 2(2)`): phrase `∑_{e ∈ ∂C}` as summing over boundary incidences `(u, e)` with `u ∈ V(C), e ∈ S` (handling an edge `e ∈ S` with both endpoints in `V(C)`).
3. `COUNTEREXAMPLE.md:60` (`Lemma 2`): align `4c² + 10` to `(8c)² + 10` (matching Lemma 4 at `:126`; note `N > 8c + 2` suffices).
4. `COUNTEREXAMPLE.md:15, 146`: line references `main.tex:75466–75490` / `:76290` appear to be byte offsets; in arXiv `1204.3022`'s `main.tex` (3,083 lines) they are `:1652–1656` (`:1949–1952`) and `:1659–1665`.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_dawar12.py`, `.venv/bin/python -B -W error -u`):
  ```
  SELF_INJECTIVE_OK m=4,6,9,12
  LEMMA1_AND_SCALING_OK ell=2,3,5 N=3
  FLOW_GROUP_ORDER_OK ell=2,3,5 N=3 (|G|=ell^10)
  CLEAN_CROSS_PATHS_OK N=7 all 147 placements
  AVERAGING_TRANSFER_OK Z_4/Z_3
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0`.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/dawar-1204.3022-composite-ring-closure/verify.py`):
  - `lines=548 imports=['ast', 'builtins'] floats=0 divs=0 fdivs=4`
  - Output: `AST_CLEAN lines=548` / `ALL_CHECKS_PASSED` (exit `0`).

## 5. Gate 2 Residuals Noted
Per `TARGET.md` and `#680`, Gate 2 (`watch-4`) should check `isitsolved`/`novelty_grep`/`DataCite`/`S2`/`arXiv` siblings (`au:Dawar`, `au:Pakusa`, `au:Grädel`), VoR PDF `lmcs.episciences.org`, and `Grädel–Pakusa'19` / `Dawar–Pago'24` / `Abu Zaid et al.'17` / `Atserias–Bulatov–Dawar'09`.

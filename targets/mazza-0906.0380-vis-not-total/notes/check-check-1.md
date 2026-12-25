# Gate 1 Independent Check — `mazza-0906.0380-vis-not-total` (`check-1`)

**Verdict: PASS** (zero blocking defects; two minor wording nits on `Lemma 3` prose in `COUNTEREXAMPLE.md:108–120` noted below).

## 1. File & Integrity Checks
- `targets/mazza-0906.0380-vis-not-total/TARGET.md` (42 lines), `COUNTEREXAMPLE.md` (180 lines), and `verify.py` (955 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; only `targets/mazza-0906.0380-vis-not-total` matched).
- No edits made to `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Fetched `https://arxiv.org/e-print/0906.0380` to scratch and read `Edifices.tex` (1,674 lines):
- **Nets, loops, vicious circles, trees, cut-free** (`Edifices.tex:182–225`): loops allowed (`|wire| = 1`); vicious circles are loops or binary cycles `p_0 → aux`; trees defined inductively from `ε`, `•`, `α(τ₁, τ₂)` (root = `p_0`).
- **Totality & `∼_t`** (`Edifices.tex:349–351, 1548–1550`): total iff `β`-reduces to a cut-free net; `μ ∼_t ν` iff `∀C, C[μ]` total `⇔ C[ν]` total.
- **Visible port & `≈`** (`Edifices.tex:1371–1390`, `Def. 5.1`, `Prop. 5.4`): no constructors in symmetric interaction combinators; `μ ≈ ν` iff `∀i, ∀C, C[μ] ~⇓_i ⇔ C[ν] ~⇓_i` (equivalently `∀C, C[μ] ~⇓ ⇔ C[ν] ~⇓`).
- **Exact open question** (`Edifices.tex:1565`, §5.4 Q2; also `:1550`):
  > *"Is $\FMEq$ included in $\TotEq$? (We know that the converse does not hold)."*

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Main counterexample (`μ` vs `E₁`, connected, loop-free, vicious-circle-free, 1 free port):**
  - **Lemma 1 (`μ →¹ δ(ε, μ₁) →³⁹ δ(ε, μ)`):** Matches Mazza's Fig. 9 (`Edifices.tex:380–420`) and verified exactly by `verify.py` (`phi=11`, `§phi=13`, `!§phi=19`, `mu=31`, `mu1=27`, `p1=27`, `p2=12`, `total=40`). Thus `μ` diverges and is not total (by strong confluence, `Prop. 1.8`), while `E₁` is cut-free (total) under `id₁`, proving `μ ≁_t E₁`.
  - **Lemma 2 (5-color, 9-tag outer certificate):** Independently verified exhaustively (`19` compatible principal-port pairs, `COMPAT` symmetry, `(m, w), (m, m), (s, w), (s, s) ∉ COMPAT`, `(o, w), (s, o) ∈ COMPAT`, black–black DAG orientation `OUT = {o, r}` → `IN = {s, m}`, and boundary `nb(w) = {w, o, r}` disjoint from `IN`). Acyclicity of the black-only DAG is strictly preserved by every rule (including `O_δ + W_δ`, `O_δ + W_ζ`, `O_δ + O_δ`, `O_δ + Z_in`, `O_ε + Z_in`, `W_ε + O_δ`, `E_in + O_δ`, and `M` unfolding).
  - **Lemma 3 (No black `ζ` principal port on white/free boundary):** Checked conceptually and via colored BFS (`W_e[μ₁]`, `W_d[μ₁]`, `W_z[μ₁]`, `45,001` total states, `0` violations).
  - **Theorem 1 (`μ ≈ E₁`):**
    - `(⇐)` (`C[μ] ~⇓_i ⇒ C[E₁] ~⇓_i`): `col(ρ)` simulates every black–black (`0`), white–white (`1` + optional `ε–ε`), and white–black (`1` + optional `ε–ε`, since Lemma 3 rules out black `ζ` at boundary) step. Both visibility cases (Left and Right, using `ε`-eating on `τ_sub` if the path crosses a black region) hold cleanly.
    - `(⇒)` (`C[E₁] ~⇓_i ⇒ C[μ] ~⇓_i`): Acyclicity of the black-only DAG guarantees recursive exposure of `O_δ.p₀` or `O_ε.p₀` on any white–black boundary wire (or both sides of a boundary `ε–ε` sink wire), lifting every step of `C[E₁] →* ρ_E` to `C[μ] →* ρ` with `col(ρ) = ρ_E` and preserving both visibility cases.
- **Secondary remark (§5):** Both `E₀ ≈ o_loop` (`n = 0`) and `ω ≈ ω • o_vc` (`n = 2`, loop-free 2-cell vicious circle) are 100% sound and independently refute `≈ ⊆ ∼_t` under Mazza's verbatim definitions (`Def. 1.1, 5.1`, `Prop. 5.4`, `§5.3`).

### Minor Non-Blocking Wording Nits
1. `COUNTEREXAMPLE.md:113`: writes *"If `z_top` commutes with `d'`"*; more precisely, `d'.p₀` faces `C18.p₀` (`z_bot`), so `d'` commutes with `C18` first, and then `z_top.p₀` annihilates with `C18^(1).p₀`, exposing `d₁.p₁` (still an auxiliary port of `δ`) on `p`.
2. `COUNTEREXAMPLE.md:108–120`: logical cell labels `C18..C29` differ from `verify.py`'s internal `build_mu()` dict keys (`lp` has IDs `1..21` skipping deleted `δ` IDs); the graph topology itself matches identically. Also in `:119`, `d_dup` pushing `d_e` into `C23.l₀ = e_ν.p₀` is erased directly by `e_ν` to `O_ε` facing `ζ₁.p₀` (and similarly `ζ₁` is erased to `O_ε` on `d_ν.p₁`), keeping all tags inside Lemma 2.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_mazza09.py`, `.venv/bin/python -B -W error -u`):
  ```
  LEMMA2_CERT_OK checked_pairs=19 dag_invariants=OK
  SECONDARY_VC_OK loop_free=True active_pairs=0 free_ports=0
  ALL_CLEANROOM_LEMMA2_PASSED
  ```
  Exit `0`.
- **Additional colored BFS check on `W_e[μ₁]`, `W_d[μ₁]`, `W_z[μ₁]`** (via `verify.py`'s `build_mu()` + `ColoredNet`):
  ```
  COLORED_BFS wsym=e: states=15001 queue_left=135 bad=0
  COLORED_BFS wsym=d: states=15000 queue_left=5547 bad=0
  COLORED_BFS wsym=z: states=15000 queue_left=5547 bad=0
  ```
  Exit `0` (12s).
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/mazza-0906.0380-vis-not-total/verify.py`):
  - `lines=955 imports=['ast', 'collections', 'pathlib', 'random', 'sys'] floats=0 divs=0 fdivs=0`
  - Output:
    ```
    AST_CLEAN
    UNFOLDING_OK phi=11 §phi=13 !§phi=19 mu=31 mu1=27 p1=27 p2=12 total=40
    OUTER_CERT_OK rules_checked=13 colors=5 tags=9
    MU1_AND_CONTEXTS_OK fuzz=2000 bfs=3000 colored=400 vis_tests=5
    SECONDARY_REMARK_OK o_loop_vc=True o_vc_loop_free=True o_vc_vc=True
    ALL_CHECKS_PASSED
    ```
    Exit `0`.

## 5. Gate 2 Residuals Noted
Per `TARGET.md` and `#662`, Gate 2 (`watch-4`) should check `Mazza–Ross 2012` (`10.1007/978-3-642-28729-9_21`), `Perrinel 2014` (`10.1145/2603088.2603155`), and `FM03` (`TCS 297:157–181`).

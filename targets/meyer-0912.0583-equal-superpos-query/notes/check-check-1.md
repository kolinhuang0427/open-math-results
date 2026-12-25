# Gate 1 Check — `meyer-0912.0583-equal-superpos-query`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 blocking defects, 1 tiny sign typo nit in `PROOF.md:112`)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/meyer-0912.0583-equal-superpos-query/TARGET.md) (52 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/meyer-0912.0583-equal-superpos-query/PROOF.md) (132 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/meyer-0912.0583-equal-superpos-query/verify.py) (258 lines); no `CONTESTED.md`; local dedup clean.
- **Primary source:** `arXiv:0912.0583v1` ([hamming091202.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/meyer09/hamming091202.tex), 62,846 B, 1,470 lines; *CJTCS* 2010 Art. 13, `doi:10.4086/cjtcs.2010.013`, CC-BY 3.0).

## Source & Statement Audit
- Footnote 4 (`hamming091202.tex:582–584`) matches verbatim: *"In fact, we conjecture that for problems with transitive group actions and uniform priors, the optimal solutions always include one that begins with an equal superposition query."*
- Group-action equivariance `(g · c)(g · x) = c(x)` (`:546–548`) and oracle model (`:489–495`) match. Scope cleanly covers arbitrary finite transitive actions (abelian or non-abelian, non-regular, arbitrary rank, arbitrary POVMs, general unitary families `{U_y}`).

## Proof Audit
- **Lemma 1 (Gram-matrix invariance):** Exact. Isometry `V : S_1 -> S_2` between finite-dimensional spans transports any POVM `{M_c}` via `Π_{S_1} M_c Π_{S_1}` and pads `N_{c_0}` with `I - Π_{S_2}` (works even for infinite-dimensional separable `H_1, H_2`).
- **Lemma 2 (concavity of `P_opt(K)`):** Exact. Direct-sum realization `|u_c> = ∑ √p_i |i> ⊗ |v_c^{(i)}>` and block-diagonal POVM `M_c = ∑ |i><i| ⊗ M_c^{(i)}` achieve `∑ p_i P_opt(K_i)`.
- **Theorem 1 (Proof of Footnote 4):** Equivariance `(g^{-1} · c)(g^{-1} · y) = c(y)` plus Orbit–Stabilizer (`|{g : g·x = y}| = |G| / |X|`) yield `K_bar = (1/|X|) ∑_y Tr(ρ_bar P(σ_{c(y)})† P(σ_{c'(y)}))`, with `ρ_bar = ∑_x ρ_x` a density matrix on `C^R`. Concavity gives `P_opt(K_bar) >= P_opt(K(Φ))`. Unentangled case sets `ρ_bar = |ψ><ψ|`; entangled case purifies `ρ_bar` on `C^R ⊗ C^r`. Exact.
- **Corollary (`r = 2`):** In `{|+>, |->}`, both `S_2` matrices are diagonal, so `K_bar` depends only on `p = <+|ρ_bar|+>` and is matched by `|ψ> = √p |+> + √(1-p) |->`. Checked `Z_3` example (`p = 1/4 => K = I_3`). Exact.
- **Theorem 2 (`Z_7`, `S_3`-oracle separation):** Exact `Q(√3)` computation confirms `M_0..M_6`, block-diagonality on `u ⊕ V`, `Tr(M_0) = 14`, `Tr(M_d) = 0` (`d = 1..6`) => `K = I_7` (`P = 1`), quadratic sum `147t^2 + 6(s_x^2 + s_y^2 + s_z^2) + 3s_y^2 >= 153(t - 2/51)^2 + 98/17 >= 98/17`, `|G_{d^*}|^2 >= 2/51`, self-contained Helstrom bound `1 + √(1 - |G_{d^*}|^2)`, and `49·51 = 2499 < 2500 = 50^2 => P_opt <= 356/357 < 1`.

## Non-Blocking Nit
1. `PROOF.md:112`: `s_y` is written `-2 Im(conj(c_1) c_2)`, whereas `ρ_V = [[|c_1|^2, c_1 conj(c_2)], [conj(c_1) c_2, |c_2|^2]] = (1/2)(w I_2 + s_x σ_x + s_y σ_y + s_z σ_z)` has `(ρ_V)_{12} = (s_x - i s_y)/2`, giving `s_y = -2 Im(c_1 conj(c_2)) = +2 Im(conj(c_1) c_2)` (matching `verify.py:165` and the `7 G_d` equations at `PROOF.md:117–119`). Harmless because `s_y` only enters the lower bound as `3 s_y^2 >= 0`.

## Independent Clean-Room Verification
- Script: [check_meyer09.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_meyer09.py) (zero-float).
- Exit code `0`:
  - `Z7_S3_MATRICES_AND_K_EQ_I7_OK`
  - `Z7_S3_PRODUCT_BOUND_356_357_OK`
  - `R2_COROLLARY_Z3_EXAMPLE_OK`
  - `NONABELIAN_S3_TWIRL_IDENTITY_OK`
  - `CLEANROOM_MEYER09_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (258 lines). AST audit clean:
  - `imports: []`
  - `floats: [] float_calls: [] divs: [] fdivs: []`
- Executed with `.venv/bin/python -B -W error -u targets/meyer-0912.0583-equal-superpos-query/verify.py`, exit code `0`:
  - `test_z7_exact_matrices PASS: all 7 M_d matrices & K = I_7 verified exactly in Z[sqrt(3)]`
  - `test_exact_separation_bound PASS: exact polynomial & integer bound 356/357 < 1 verified`
  - `test_transitive_averaging PASS: Z_7 (regular) and S_3 (non-regular) averaging exact`
  - `ALL VERIFICATION CHECKS PASSED`

## Residuals
- Gate 2 novelty check (`watch-4`) pending (note `S2 429` & `OA $0`, check `10.1016/j.tcs.2011.06.037` and post-2010 citations).

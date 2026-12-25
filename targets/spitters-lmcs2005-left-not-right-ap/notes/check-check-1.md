# Gate 1 Independent Verification — `spitters-lmcs2005-left-not-right-ap`

**Verdict: PASS** (zero blocking defects; 3 minor non-blocking presentation nits noted below)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (57 lines), `PROOF.md` (156 lines), `verify.py` (560 lines); no `CONTESTED.md`.
- Local dedup clean across `targets/`, `INDEX.md`, and `RESULTS.md` (no prior target for Spitters / `cs/0512009` / Loomis 41B / almost periodic functions).
- Primary source: downloaded `arXiv:cs/0512009v3` PDF (`141K`, 7 pp., `scratch/spitters05/paper.pdf`; cached `.src` also present at `tools/.arxiv_cache/eprint/cs0512009.src`).
- Verbatim definitions (§3–§4, pp. 4, 6) and open question (§5 *Conclusions*, p. 7) match `TARGET.md` and `PROOF.md`:
  - Total boundedness in a quasi-normed space requires a finitely enumerable net `f_1, ..., f_n ∈ A` (inside `A`, not ambient) such that `∀f ∈ A ∃i ∀j ∈ I, ||f - f_i||_j < ε`.
  - `T_s := λgλx.g(sx)`, `T^s := λgλx.g(xs)`; `S_f = {T_s f : s ∈ G}`, `S^f = {T^s f : s ∈ G}`.
  - Open question on p. 7: Loomis's Lemma 41B ("every left almost periodic function is also right almost periodic") — *"It is unclear to me whether this can be proved constructively."*

## 2. Line-by-Line Constructive Proof Audit

All arguments verified purely constructively (zero LEM, zero Markov's principle, zero AC/CC/DC):

- **Section 2 (`G = F_ω`):** Sound. Reduced words over `ℤ \ {0}` have decidable equality, primitive-recursive stack reduction, and strictly injective prefix-free binary encoding `enc : F_ω → ℕ_{≥1}` with decidable partial decoder `dec` (`enc(e) = 1`, `enc(x_0) = 6`, `enc(x_0^2) = 26`). Metric `d(u, v) = |enc(u) - enc(v)|` is discrete (so `d(u, v) < 1 ⇒ u = v`), complete (Cauchy sequences are eventually constant), separable, Bishop-locally-compact (bounded sets lie in inhabited decidable finite balls `K_M`), has uniformly continuous group operations on compact sets (`δ = 1/2`), and admits constructive counting Haar integral.
- **Section 3 (Lemma 1, `ρ_α` and `f_α`):** Sound. Composition `(pq)(i) = p(q(i))`, `c = (1,2,0)`, `t = (1,0,2)`. Canceling `(ℓ, -ℓ)` multiplies by `id`, so `ρ_α : F_ω → S_3` is a group homomorphism. `f_α(w) = ρ_α(w)^{-1}(2) ∈ {0, 1, 2} ⊆ ℝ ⊆ ℂ` is bounded, normable (`||f_α||_∞ = 2` at `e`), and uniformly continuous on discrete `F_ω` (hence in `C_b(F_ω, 𝔽)` for both `𝔽 = ℝ, ℂ`). `a_0 = x_0^2, a_1 = x_0, a_2 = e` satisfy `ρ_α(a_j)^{-1}(2) = j` for all `j ∈ {0, 1, 2}`.
- **Theorem 1(1) (Uniform left AP):** Sound. For any `s ∈ F_ω` and `ε > 0`, letting `j = ρ_α(s)^{-1}(2) ∈ {0, 1, 2}` explicitly (no choice), `(T_s f_α)(w) = ρ_α(w)^{-1}(ρ_α(s)^{-1}(2)) = ρ_α(w)^{-1}(j) = (T_{a_j} f_α)(w)` pointwise (error `0 < ε`). Left Bohr-AP decomposition `p = b_r^{-1} s` with `b_0 = x_0, b_1 = x_0^2, b_2 = e` gives `T_p f_α = f_α`. Span of `{T_{a_0} f_α, T_{a_1} f_α, T_{a_2} f_α}` has dimension 3 (`det = -9`).
- **Theorem 1(2) `(ii) ⇒ (i)` (`∀α, RAP(f_α) ⇒ LPO`):** Sound and choice-free. Instantiating total boundedness of `S^{f_α}` at `ε = 1` gives a finite list `g_1, ..., g_m ∈ S^{f_α}`; finite induction on `m` (zero choice) extracts words `u_1, ..., u_m ∈ F_ω` with `m ≥ 1` (using `s = e`). Because `f_α` takes values in `{0, 1, 2}`, `|y - z| < 1 ⇒ y = z` constructively. Setting `K = max({0} ∪ {k+1 : ±(k+2) occurs in some u_i})`, bounded search decides `∃k < K, α(k) = 1` vs `∀k < K, α(k) = 0`. In the latter case, every `ρ_α(u_i)^{-1} ∈ A_3`; for any `k ∈ ℕ`, `α(k) = 1` would yield `s = x_{k+1}` matching some `u_i` on `{a_0, a_1, a_2}`, forcing `t = ρ_α(u_i)^{-1} ∈ A_3`, contradiction; by decidability of `α(k) ∈ {0, 1}`, `α(k) = 0`.
- **Theorem 1(2) `(i) ⇒ (ii)` (`LPO ⇒ ∀α, RAP(f_α)`):** Sound. If `∀k, α(k) = 0`, `{T^{a_0} f_α, T^{a_1} f_α, T^{a_2} f_α}` covers with error `0`. If `∃k_0, α(k_0) = 1`, existential elimination into a proposition (zero choice) yields 6 words `{e, x_0, x_0^2, x_{k_0+1}, x_0 x_{k_0+1}, x_0^2 x_{k_0+1}}` mapping bijectively onto `S_3`, covering with error `0`.
- **Theorem 1(2) `(ii) ⇔ (iii)` (Isometry with `(F_ω, d_{f_α})`):** Sound. `d_{f_α}(u, v) = max_{j ∈ {0,1,2}} |ρ_α(u)^{-1}(j) - ρ_α(v)^{-1}(j)| = ||T^u f_α - T^v f_α||_∞`, with `d_{f_α}` taking values in `{0, 1, 2}`.
- **Corollary 2 (Decidable subgroups `G_α ≤ S_3`):** Sound. Reduction `α̃(n) = β(n) ∏_{j<n}(1 - β(j))` yields at most one `1` and preserves `LPO`; group ops on `G_α` are constructively definable (odd products extract unique `k` from `max(x, y) ≥ 3`, and every odd element of `S_3` has order 2 so `x^{-1} = x`); right net `{T^{u_1} f_α, ..., T^{u_m} f_α}` decides `∃k, α(k) = 1` by checking whether any `u_i ≥ 3`.
- **Scope boundaries & constructive status (§6):** Accurately notes ambient-precompactness distinction, fixed non-amenable discrete group `F_ω` vs abelian/compact/amenable/connected Lie groups, and exact constructive reading (`BISH` cannot prove `LAP ⇒ RAP`; `INT`/`RUSS`/realizability with `¬LPO` refute `∀α, RAP(f_α)`).

## 3. Clean-Room Zero-Float Verification

Wrote and ran independent verifier `scratch/check_spitters05.py` **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`):
- `S3_CLEAN_OK`: all `216` associativity triples, inverses, `A_3` closure, odd involutions, `min sep ≥ 1`.
- `FREE_GROUP_CLEAN_OK k512=26`: `c` bijection, `enc`/`dec` round-trip on `K_512`, `enc(e)=1, enc(x_0)=6, enc(x_0^2)=26`, group axioms, metric discreteness.
- `THEOREM1_CLEAN_OK`: homomorphism, exact 3-element left-AP net, left Bohr-AP decomposition, evaluation matrix & `det = -9`, exact `d_{f_α}` isometry, 6-function ambient cover, converse right-AP net (`3` or `6` elements), and finite-prefix adversary `LPO` extraction across 6 sequences `α`.
- `COROLLARY2_CLEAN_OK`: `β → α̃` first-one reduction, full group axioms/homomorphism/left-AP/right-AP-obstruction for `G_α` with `k_0 ∈ {None, 0, 2}`.
- `CLEANROOM_SPITTERS05_ALL_OK`.

## 4. Audit of Finder's `verify.py`

- AST check: `lines=560`, `imports=['__future__', 'itertools']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
- Executed `.venv/bin/python -B -W error -u targets/spitters-lmcs2005-left-not-right-ap/verify.py` (exit `0`):
  `S3_OK order=6 assoc_triples=216 even_odd_min_sep=1`, `FREE_GROUP_OK universe=471 ball_256=16 enc_e=1 enc_x0=6 enc_x0sq=26`, `ALPHA_FAMILY_OK cases=9 hom_pairs=129600 left_pairs=508680 iso_pairs=14400 det3_span=-9`, `ADVERSARY_AND_SUBGROUP_OK nets=6 subgroup_cases=3`, `ALL_OK`.
- Read in full (lines 1–560); matches `PROOF.md`.

## 5. Non-Blocking Nits

1. **`PROOF.md:94` (matrix entry order):** States that evaluating `(T_{a_0} f_α, T_{a_1} f_α, T_{a_2} f_α)` on `(a_0, a_1, a_2)` gives `[[0, 1, 2], [1, 2, 0], [2, 0, 1]]` (`det = -9`). Evaluating on `(a_0, a_1, a_2)` actually gives `[[1, 2, 0], [2, 0, 1], [0, 1, 2]]` (same `det = -9`); `[[0, 1, 2], [1, 2, 0], [2, 0, 1]]` corresponds to evaluating on `(a_2, a_0, a_1)`. (`verify.py:421` checked `det3(mat) == -9` only.)
2. **`PROOF.md:94` (notation):** Uses `P^L_ε` without explicitly writing `P^L_ε := {p ∈ F_ω : ∀x, |f_α(px) - f_α(x)| < ε}`.
3. **`PROOF.md:124` (edge wording):** In `(ii) ⇔ (iii)`, for arbitrary `ε > 0` (including `ε > 1`), instantiate the hypothesis with `ε' = min(ε, 1) ≤ 1` to get exact equality on `{a_0, a_1, a_2}` and hence a `0`-error net in both topologies.
4. **Minor `verify.py:25` comment:** Docstring mentions span dimension check for both `S_{f_α}` and `S^{f_α}`, while code checks `S_{f_α}` (`det3`).

## 6. Residuals

- Gate 2 (`watch-3`, `#1088`) in progress; verify no post-2005 constructive proof or Brouwerian counterexample to Spitters (2005) §5 / Loomis Lemma 41B exists.

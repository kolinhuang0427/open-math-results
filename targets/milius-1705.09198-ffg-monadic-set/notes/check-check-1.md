# Gate 1 Check — `milius-1705.09198-ffg-monadic-set`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 blocking defects, 2 tiny parenthetical nits)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/milius-1705.09198-ffg-monadic-set/TARGET.md) (72 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/milius-1705.09198-ffg-monadic-set/PROOF.md) (233 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/milius-1705.09198-ffg-monadic-set/verify.py) (575 lines); no `CONTESTED.md`; local dedup clean (distinct from `milius-1307.2538-arbitrary-cia`).
- **Primary sources audited:**
  - `arXiv:1705.09198v4` ([proper_functors.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/milius17/proper_functors.tex), 163,840 B; *LMCS* 14(3:22)2018, CC-BY-4.0): standing assumptions (`:1135–1141, :1543–1546`), Prop. 4.5 (`:1709–1712`), and open question (`:2525–2527`) verbatim.
  - Companion `arXiv:1911.06346v2` ([ffg-elgot_journal.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/milius17/c1911/ffg-elgot_journal.tex), *JLC* 2021): standing assumptions (`:1379–1388`), Def. `\ref{def:eqsol}` (`:1554–1567`), and open question (`:3705–3707`) verbatim.

## Proof Audit
- **Facts `(F1)`–`(F2)`:** Exact (`ε_R` is reflexive coequalizer via `Lη_{UR}` by triangle identities; `U` preserves reflexive coequalizers since `T` is finitary; surjective `T`-algebra morphisms are coequalizers of their reflexive kernel pairs, incl. empty carrier since `T∅ = ∅`).
- **Part 1 (`Alg(F) -> Set` strictly monadic):** Left adjoint via Barr (1970) (finitary `F` on lfp `C`). Strict creation of split coequalizers via `t̃ : L(UB) -> A`, `s̃ : LC -> B`, verifying `g·t̃ = ε_B`, `f·t̃ = s̃·Lc_0`, `c·b·Fε_B = c·b·F s̃·F(Lc_0)`, kernel-pair descent canceling reflexive coequalizer `Fε_R`, unique `γ : FC -> C` from `Fc = coeq(Fp_1, Fp_2)`, and coequalizer UP canceling epi `Fc`. Exact.
- **Part 2 (`Bloom^{ffg}(F) -> Set` strictly monadic):** Uses `Bloom^{ffg}(F) ≅ (φF, ζ^{-1})/Alg(F)` (`proper_functors.tex:1710`), free object `(φF, ζ^{-1}) + L_1 X` (`Alg(F)` is lfp since `U ∘ V_F` creates filtered colimits), unique `h_C := c · h_B`, and coslice coequalizer UP. Exact.
- **Key Lemma (finite-chain congruence for `W + B -> W + C`):** `(1)` `id_W + c = coeq(u, v)` is reflexive (hence `U(id_W + c)` surjective); `(2)` `S^+ = ⋃_{k >= 1} S^k` is reflexive, symmetric (`swap_B`), transitive, and a `T`-subalgebra (split mono `S^k ↪ S^+` when `U(W + B) ≠ ∅`, directed colimit preserved by finitary `T`, surjective `q_k : P_k ↠ S^k` split in `Set`, exact `a_j = ρ(Tπ_j(w̃))` equations, well-defined monad laws on `α_Q`). Exact.
- **Part 3 (`Elg^{ffg}(F) -> Set` strictly monadic):** Left adjoint from `1911.06346v2`. Lift `ê` along `U(id_{FX} + c)`; independence via `α̃, β̃ : L(UR) ⇒ A` (note `L(UR)` is a valid non-ffg parameter object in `def:eqsol`), finite max chain length `K = max_{x ∈ X_0} k_x`, lifting `ẑ_i` along surjective `U(id_{FX} + ε_R)`, and exact 16-step chain `c·(e^{(i)})^‡ = c·(e^{(i+1)})^‡` (incl. `X_0 = ∅`). Checked Solution, Weak Functoriality (projective ffg `Z`), Compositionality (`P1`, `P2`, `X + Y` ffg), uniqueness, and coequalizer UP. Exact.
- **Remarks 1–3:** Many-sorted `Set^S`, `Ann_2` non-monadicity witness (coequalizer collapses to `Z/2` of size `2 ≠ 4 = |C|`), and free ffg-Bloom algebra formula all verified exact.

## Non-Blocking Nits
1. `PROOF.md:44`: minor parenthetical inaccuracy — `t : ∅ -> UA` does not force `UA = ∅` when `UB = ∅` (empty map always exists); only `UB = ∅ => T∅ = ∅` and uniqueness of `ξ = id_∅` are needed.
2. `PROOF.md:196`: in the first sentence of the `X ≅ LX_0` parenthetical, Weak Functoriality requires `Z` ffg (whereas `B` need not be ffg); the second sentence (using generating set `φ(η_{X_0}(X_0))` directly) is exact and avoids it.

## Independent Clean-Room Verification
- Script: [check_milius17.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_milius17.py) (zero-float).
- Exit code `0`:
  - `ANN2_NONMONADIC_OK coeq_size=2 split_size=4`
  - `S_STRICT_SUBSET_S2_OK (xbx -> x^2=y^2 -> yby in S^2 \ S)`
  - `PART1_TENSOR_SPLIT_COEQ_OK`
  - `CLEANROOM_MILIUS17_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (575 lines). AST audit clean (`imports: ['itertools.product']`, `floats: [] float_calls: [] divs: [] fdivs: []`).
- Executed with `.venv/bin/python -B -W error -u targets/milius-1705.09198-ffg-monadic-set/verify.py`, exit code `0`:
  - `PASS part1_tensor: |R|=8, unique gamma(1,1)=1, s/t non-hom, free lifts exact`
  - `PASS part3_ffg_elgot: lift_pairs=384, comp=256, wf=16`
  - `PASS key_lemma_s_ne_s2: (xbx, yby) in S^2 \ S, both map to x^2 = y^2`
  - `PASS ann2_nonmonadic: |C2|=4, coeq in Alg(Ann_2) has size 2 (not monadic)`
  - `ALL CHECKS PASSED`

## Residuals
- Gate 2 novelty check (`watch-2`) pending (note `OCv2` indexes both `lmcs-14(3:22)2018` and alias `14(4:22)2018`, plus `1911.06346v2` / `exab049`).

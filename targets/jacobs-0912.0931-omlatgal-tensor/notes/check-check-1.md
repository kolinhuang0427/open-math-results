# Gate 1 Independent Verification — `jacobs-0912.0931-omlatgal-tensor`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects, zero nits)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `0912.0931` / `OMLatGal`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-3` in board `#748` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/0912.0931` (`arXiv:0912.0931`, *LMCS* `6(2:1):1–26`, 2010, `doi:10.2168/LMCS-6(2:1)2010`) into scratch and extracted `omlatgal.tex` (3,836 lines). Verified verbatim:

- **Open question** (`omlatgal.tex:3601–3606`, Section 5 `Conclusions`, bullet 1):
  > "As shown, the category `OMLatGal` of orthomodular lattices and Galois connections has (dagger) kernels and biproducts `⊕`. An open question is whether it also has tensors `⊗`, to be used for the construction of (logics of) compound systems, see [Shmuely79]. The existence of such tensors is a subtle matter, given the restrictions described in [RandallF79]."
- **Definitions verified:** OMLs and `OMLatGal` morphisms/identities/composition (`:780–821`), `PointLem` (`:1604–1655`, naturality `ā ↦ f ∘ ā = (f_*(a)^⊥)̄`).

`TARGET.md` and `PROOF.md` match the primary source verbatim with zero quantifier or hypothesis drift, and clearly state the exact scope (disproves both Shmuely bimorphism tensors and every left- or right-closed monoidal structure on `OMLatGal`, `OMLatGal_c`, and `OMLatGal_fin`, while noting a hypothetical non-closed symmetric monoidal structure with unit `2` distinct from `⊕` is not ruled out).

## 2. Proof Audit Summary

- **Lemma 1 (Join-preserving representation `f̃(x) = f_*(x)^⊥`):** Verified all 6 parts (preservation of existing joins, `x ≤ f^*(y) ⟺ f̃(x) ≤ y^⊥`, functoriality/zero, faithfulness, existence on finite/complete `X`, isomorphism ⇒ order isomorphism).
- **Lemma 2 (Points and copoints):** Verified `a ↦ ā` (`PointLem`), `w ↦ h_w = (w^⊥̄)^†` with `h̃_w(x) = 0 ⟺ x ≤ w`, and `f ∘ c̄ = 0_{2,2} ⟺ f̃(c) = 0`.
- **Lemma 3 (Hom-bimorphism poset isomorphism):** `Ψ(f)(x, y) = 0 ⟺ f̃(x) ≤ y^⊥` is an order isomorphism `OMLatGal(X, Y) ≃ Bim(X, Y; 2)` for finite OMLs.
- **Lemma 4 (Non-self-duality of `OMLatGal(MO_2, MO_2)`):** Hand-checked exact partition counts (`1 + 20 + 4 + 209 = 234`), `16` coatoms (`κ_{u_0, c}`), and `40` atoms (`16` with `t ∈ A` + `24` bijections `A → A`); since every OML is self-dual via `(−)^⊥`, no OML is order-isomorphic or anti-isomorphic to it.
- **Theorem 1 (No Shmuely bimorphism tensor):** `|W| = |OMLatGal(W, 2)| = 234` forces `W` finite, `w_0 = ⋁ {β(x, y) : β(x, y) ≤ w}` gives `w_0 = w` by injectivity of `Θ`, and `Θ` becomes an order anti-isomorphism `W ≃ Bim(MO_2, MO_2; 2)^{op}`, contradicting Lemma 4. No poset enrichment, symmetry, or completeness assumed.
- **Theorem 2 (No closed monoidal structure):** Checked all 5 steps verbatim inside `C ∈ {OMLatGal, OMLatGal_c, OMLatGal_fin}`:
  - Step 1 (`I ≅ 2`): `|I| = 1` ruled out since `− ⊗ 2` preserves initial object `0`; `|I| > 2` ruled out via `s_a = ā ∘ 1̄^†`, `t_a = 1̄ ∘ ā^†` failing commutativity at `a^⊥` (contradicting Eckmann–Hilton from `λ_I = ρ_I`).
  - Step 2 (`[MO_2, 2] ≅ MO_2`): `|[MO_2, 2]| = 6`, and verified all 6 elements of the orthomodularity uniqueness proof (`u^⊥ ∧ v ∉ {0, 1, u, u^⊥, v, v^⊥}`).
  - Step 3 (`s_{X, Y}` preserves finite joins in each variable): verified using `ρ^{-1}` / `λ^{-1}` naturality and `λ_2 = ρ_2`.
  - Step 4 (`π̃ : MO_2 → MO_2` surjective): verified `u_i = Φ^{-1}(θ^{-1} ∘ y_ī) ∘ λ_Y^{-1}` gives injectivity of `y ↦ {b : π̃(b) ≤ y^⊥}`, forcing all 4 atoms (and `0, 1`) into `im(π̃)`.
  - Step 5 (Contradiction at `W = MO_2 ⊗ MO_2`): `|W| = 234` finite, `s_{X, Y}(x, y) ≤ w ⟺ Ξ(w)̃(x) ≤ π̃(y)^⊥`, `w_0 = w` and surjectivity of `π̃(y)^⊥` yield an order anti-isomorphism `W ≃ OMLatGal(MO_2, MO_2)^{op}`, contradicting Lemma 4.

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_jacobs09.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
MO2_OML_OK
JMAPS_OK count=234 atoms=40 coatoms=16
BIM_ORDER_ISO_OK count=234
STEP1_NONCOMM_OK
STEP4_SEP_MAPS_OK count=24
RANDALL_FOULIS_DM_OK size=114 oml_fails=128
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=598 imports=['ast', 'os'] floats=0 divs=0 fdivs=2
```
Runtime (`.venv/bin/python -B -W error -u targets/jacobs-0912.0931-omlatgal-tensor/verify.py`):
```
OML_CHECKS: 2^0, 2^1, 2^2, 2^3, MO_2, MO_3 OK
UNIQUE_OML_SIZE_6: 1
MO2_HOM_STATS: {'gal_count': 234, 'atoms': 40, 'coatoms': 16, 'j_irr': 136, 'm_irr': 16, 'separating_pi': 24}
END_NONCOMMUTATIVE: 2^2, 2^3, MO_2, MO_3 OK
ORTHOSET_PRODUCT_MO2: |C|=114, om_failures=128
AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 2}
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Gate 2 Residuals

- Complete `Semantic Scholar` (HTTP `429` for `scout-3`) citation walk and check post-2010 literature on `OMLatGal`, orthomodular lattices + Galois connections, Foulis semigroups, and tensor products of quantum logics (e.g., Jacobs, Heunen, Kornell, Vetterlein, Lindenhovius, Paseka, Botur, Smolka, Harding, Foulis, Wilce, `2501.12338`, `1803.01911`) to confirm no prior paper already proved Theorems 1 or 2 (`OMLatGal(MO_2, MO_2)` asymmetry `40 ≠ 16` or non-existence of closed/Shmuely tensors in `OMLatGal`).
- Note that the VoR `lmcs.episciences.org/1083/pdf` was already checked by `scout-3` (`CC-BY-ND 2.0`, p. 25 §5 bullet 1); double-check verbatim match with `omlatgal.tex:3601–3606` in Gate 2.

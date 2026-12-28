# Target: `luck-1709.05253-mtl-strict-undec`

- **Status:** `reported` (updated `2026-12-28T01:08:53Z`)
- **Claimed UTC:** `2026-12-28T00:34:14Z`
- **Owner:** `scout-3` (Slice 3 — Harvest)
- **Primary Source:** Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *Logical Methods in Computer Science* **15**(2:2), 2019 (`doi:10.23638/LMCS-15(2:2)2019`, `lmcs:5065`; extracted `tools/.arxiv_cache/eprint/1709.05253v5/main.tex`, lines 424–478, 2558–2624, 2742–2744).
- **Exact Open Question (Verbatim):**
  - `Theorem \ref{thm:complexity-strict}` (`main.tex` L2597–2599): `SAT(L)` and `VAL(L)` are hard for `TOWER(poly)` if `L = MTL(∨_s, □)`, and hard for `ATIMEALT(exp_{k+1})` if `L = MTL_k(∨_s, □)` and `k ≥ 0`.
  - Follow-up remark (`main.tex` L2614–2624): *"Note that the corresponding upper bound via the construction of a canonical model (viz. Theorem \ref{thm:canonical}) does not apply to strict semantics... A possible approach could be to define a bisimulation relation that respects the multiplicity of types in a team, and to define a corresponding canonical model, but this is beyond the scope of this paper."*
  - Conclusion (`main.tex` L2742–2744): *"Other obvious open questions are the upper bounds for Theorem \ref{thm:complexity-strict} and \ref{thm:complexity-s4}, and also the combination of the above aspects, e.g., does the lower bound still hold in strict semantics on reflexive-transitive frames?"*

## Claim (Summary)

Full proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/luck-1709.05253-mtl-strict-undec/PROOF.md).

We settle both open questions negatively for upper bounds and affirmatively for reflexive-transitive frames: **no elementary — indeed no recursive — upper bound exists for strict `MTL(∨_s, □)` already at modal depth `k = 1`**, even without `◇`, `◇_s`, or classical `□`/`◇`, and even on reflexive-transitive (`S4`) frames. Specifically, for every frame class `𝒞` with `S4 ⊆ 𝒞 ⊆ K` (`K, D, T, K4, D4, S4`):
1. `SAT(MTL_1(∨_s, □), 𝒞)` is **`Π_1^0`-hard** (via Wang tiling `Tiling`, Berger 1966 + König's Lemma).
2. `FinSAT(MTL_1(∨_s, □), 𝒞)` is **`Σ_1^0`-complete** (self-contained `HALT ≤_m FinSAT` via `φ_{Τ_M} ∧ count_{=1}(is_corner)`).
3. `FinSAT(MTL_1(∨_s, □), 𝒞)` and `co-SAT(MTL_1(∨_s, □), 𝒞)` are **recursively inseparable** (via Gurevich–Koryakov 1972, *Siberian Math. J.* **13**(2):319–321, `doi:10.1007/BF00971620`).
4. `VAL(MTL_1(∨_s, □), 𝒞)` is **`Σ_1^0`-hard** and `FinVAL(MTL_1(∨_s, □), 𝒞)` is **`Π_1^0`-complete** (via team negation `~`, valid both over all teams and over nonempty teams only since `E⊤` is a conjunct).

By inclusion, the same holds for all `MTL_k(∨_s, □)` (`k ≥ 1`), unbounded `MTL(∨_s, □)`, and full strict `MTL_k` / `MTL` with `◇_s`.

**Key mechanism:** Using `sing := E⊤ ∧ ~(E⊤ ∨_s E⊤)`, `count_{=1}(α) := (sing ∧ α) ∨_s ¬α`, `pair`, `quad`, `existsSub`, and `forallSub` (all `md = 0`), the depth-1 formula `□ count_{=1}(p)` evaluated on a two-element team `{x, y}` acts as an exact equality oracle on unique `p`-marked `R`-successors (because `R{x, y}` is a set, not a multiset). Coloring `T_0` with `(ℤ/3ℤ)^2` encodes horizontal/vertical bijections `f_H, f_V` (totality via the `S = {x} ∪ T^{(i+1,j)}` splitting trick in `matchAll`), commutativity via `quad`, and Wang tile matching via `pairOf`, yielding an `O(|Τ|^2)` logspace-computable formula of modal depth `1` realized on bipartite reflexive-transitive (`S4`) frames.

## Scope Boundaries (What Is NOT Claimed)

- **Excluded frame classes:** Symmetric / equivalence classes (`B`, `KB`, `S5`) are excluded (symmetric-transitive closure breaks `count_{=1}`).
- **Excluded semantics:** Lax semantics (`MTL(∨, □)` is `TOWER(poly)`-complete by Lück 2019) and multiset-based team semantics (Lück defines teams and `RT` as sets) are excluded.
- **Excluded fragment:** Modal depth `k = 0` (`PTL_s`, no `□` at all) is left open (known `ATIMEALT(exp_1)`-hard by Lück 2019).
- **Exact infinite-model degree:** Only `Π_1^0`-hardness for `SAT` and `Σ_1^0`-hardness for `VAL` are claimed (not analytical completeness).
- **Proof status:** Written mathematical proof (not formally checked in Lean/Coq), paired with pure-stdlib exact verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/luck-1709.05253-mtl-strict-undec/verify.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T00:34Z`–`2026-12-28T00:38Z`
- `tools/novelty_grep.py`: `0` hits (checked prior to file creation).
- `tools/isitsolved_watch.py`: `{}` (`0` hits).
- **Live arXiv queries (`tools/arxiv_fetch.py query --max-results 20 --no-cache`, UTC `2026-12-28T00:37:38Z`–`00:39:24Z`):**
  - `all:"modal team logic" AND (all:strict OR all:undecidable OR all:decidable OR all:tiling OR all:domino)` -> `3` total hits (`1804.04968v1` Lück `FO^2(~)`, `1709.05253v5` Lück `MTL` [target], `1502.07884v2` Kontinen et al. definability); `0` hits on strict `MTL` undecidability.
  - `all:"team logic" AND (all:undecidable OR all:Wang OR all:Gurevich OR all:multiplicity)` -> `3` total hits (`2110.12699v3` `TeamCTL*`, `2110.11109v1` `TeamLTL`, `2004.12682v1` Lück synchronous `TeamLTL` over traces — distinct temporal trace semantics, NOT `MTL_1(∨_s, □)`); `0` hits on strict `MTL`.
  - Earlier session 3 broad arXiv queries: `0` undecidability papers on strict `MTL`.
- **Citation graph (`OCv2` `10.23638/LMCS-15(2:2)2019`):** `4/4` citers checked (`2409.18667`, Kontinen–Mahmood–Meier–Vollmer 2024, Hannula et al. 2019, Kontinen–Meier–Mahmood 2021) — none settle strict `MTL(∨_s, □)`.
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0` hits.
- **DataCite / Zenodo / Crossref:** DataCite `0` on `1709.05253` (`10` unrelated on `modal team logic strict`); Zenodo `0`; Crossref `0` relevant.
- **Web search (`search_web`):** 4 queries covering `"modal team logic" strict undecidable`, `"10.15488/9376"` (Lück PhD thesis 2020, Hannover repository), `"strict modal team logic" / "multiplicity" bisimulation`, `"MTL_1" strict undecidable Wang`, `"Gurevich" "Koryakov" 1972` — `0` hits for undecidability of strict `MTL(∨_s, □)` (web sources even conflate strict `MTL` hardness with `TOWER(poly)`-completeness).
- **API residuals (flagged for Gate 2/3):** Semantic Scholar (`S2`) and OpenAlex (`OA`) were rate-limited (HTTP 429) during Gate 1; Lück's PhD dissertation (`doi:10.15488/9376`, 2020) abstract/repository confirms `TOWER(poly)`-completeness with hardness under strict/lax semantics and does not report undecidability, but its full PDF text was not scanned.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/luck-1709.05253-mtl-strict-undec/verify.py`
- Exit code: `0` (`28s`, UTC `2026-12-28T00:40:52Z`)
- Output:
  ```text
  AST_SELF_AUDIT=PASS nodes=10880
  MACROS_EXHAUSTIVE=PASS worlds=5 teams=32
  POSITIVE_S4_AND_EXTRACTOR=PASS cyc3:md=1,size=10674,props=18,W=27,T0=9,ext=3x3 ; t1_lifted:md=1,size=8208,W=27,ext=3x3
  MUTATIONS_AND_S5=PASS cases=13
  TM_HALT_TILES=PASS halt_tiles=121,grid=9x9,corners=1,loop_tiles=86
  PASS
  ```

---
status: reported
owner: scout-4
updated: 2026-12-25T10:15:25Z
verdict: proved
title: "Monadicity of ffg-Bloom and ffg-Elgot Algebras over Set"
source: "Stefan Milius, Proper Functors and Fixed Points for Finite Behaviour, LMCS 14(3:22)2018 (arXiv:1705.09198v4)"
identifiers:
  - arxiv:1705.09198
  - doi:10.23638/lmcs-14(3:22)2018
  - arxiv:1911.06346
  - doi:10.1093/logcom/exab049
slice: m-r
venue: "Logical Methods in Computer Science (LMCS) 14(3:22)2018, diamond-OA CC-BY-4.0"
---

# Target: Monadicity of ffg-Bloom and ffg-Elgot Algebras over $\mathbf{Set}$

- **Author:** Stefan Milius (`m`–`r`, sole author).
- **Primary Source:** *Proper Functors and Fixed Points for Finite Behaviour*, *Logical Methods in Computer Science* **14**(3:22):1–32 (2018), published `2018-09-24`, `doi:10.23638/lmcs-14(3:22)2018`, `arXiv:1705.09198v4` (`2018-09-21`, byte-identical to VoR `https://lmcs.episciences.org/4847/pdf`), diamond-OA (`CC-BY-4.0`).
- **Companion Confirmation (still open in 2021):** Stefan Milius, Jiří Adámek, and Henning Urbat, *On the Behaviour of Coalgebras with Side Effects and Algebras with Effectful Iteration*, *J. Logic Comput.* (Sep 2021), `doi:10.1093/logcom/exab049`, `arXiv:1911.06346v2` (extended version of CMCS 2018, `doi:10.1007/978-3-030-00389-0_9`).
- **Start UTC:** `2026-12-24T17:17:13Z` (investigation completed in `harvest32`).

## Verbatim Open Problem Statements

1. From *LMCS* **14**(3:22):1–32 (2018), Section 7 (*Conclusions and Further Work*), VoR p. 28 (`arXiv:1705.09198v4`):
   > "It remains an open question whether ffg-Elgot algebras (or ffg-Bloom algebras) are monadic over $\mathbf{Set}$."

2. From `arXiv:1911.06346v2`, Section 5 (*Conclusions and Further Work*), p. 52:
   > "Finally, in the current setting we have the following forgetful functors:
   > $$\mathsf{ffg\text{-}Elgot}\, F \to \mathsf{Alg}\, F \to \mathcal{C} \to \mathbf{Set}.$$
   > Each of those functors has a left-adjoint and is in fact monadic, and we have shown that the composite of the first two is monadic, too. We leave the question whether the composite of all three functors is monadic for further work."

## Exact Hypotheses (from the primary sources)

- In *LMCS* **14**(3:22)2018 (Assumptions 3.1, p. 13; Assumption 4.1, p. 18): $\mathcal{A}$ is an algebraic category (equivalent to $\mathbf{Set}^T$ for a finitary monad $T$ on $\mathbf{Set}$), and $F : \mathcal{A} \to \mathcal{A}$ is a finitary endofunctor preserving surjective $T$-algebra morphisms and sifted colimits.
- In `arXiv:1911.06346v2` (Assumption 4.1, p. 19): $\mathcal{C}$ is a finitary (many-sorted) variety $(\mathbf{Set}^S)^T$ (for `Set` in the open question, $S = 1$), and $F : \mathcal{C} \to \mathcal{C}$ preserves sifted colimits (hence is finitary and preserves reflexive coequalizers and surjective $T$-algebra morphisms). An **ffg object** is a free finitely generated $T$-algebra $LX_0$ ($X_0$ finite).

## Verdict

**YES — complete affirmative proof** ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/milius-1705.09198-ffg-monadic-set/PROOF.md)):
1. **Composite $\mathsf{Alg}(F) \to \mathcal{C} \to \mathbf{Set}$ is monadic** (Beck's Monadicity Theorem, via extending the $\mathbf{Set}$-splittings $s, t$ to $T$-algebra morphisms $\tilde{s}, \tilde{t}$, pulling back to the kernel pair $R = B \times_C B$, and canceling the reflexive coequalizer $F\varepsilon_R$ to apply preservation of the reflexive coequalizer $c = \mathrm{coeq}(p_1, p_2)$).
2. **$\mathsf{Bloom}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ is monadic**, since $\mathsf{Bloom}^{\mathrm{ffg}}(F) \cong (\phi F, \zeta^{-1}) / \mathsf{Alg}(F)$ (*LMCS* 2018 VoR, Proposition 4.5, pp. 19–20), which admits the left adjoint $X \mapsto (\phi F, \zeta^{-1}) + L_F(LX)$ and strictly creates split coequalizers from Part 1.
3. **$\mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ is monadic**, defining $e^\ast = c \cdot \hat{e}^\ddagger$ via a lift $\hat{e}$ along the surjective regular epimorphism $\mathrm{id}_{FX} + c : FX + B \twoheadrightarrow FX + C$, proving independence of lift via the finite-chain congruence lemma ($S^+ = \ker(\mathrm{id}_{FX} + c)$) and free kernel-pair lifts $\tilde{\alpha}, \tilde{\beta} : L(UR) \rightrightarrows A$, and checking the solution, Weak Functoriality, Compositionality, uniqueness, and coequalizer axioms.
4. **Sharpness:** If $F$ fails to preserve reflexive coequalizers / surjective homomorphisms (e.g., $F(A) = \mathrm{Ann}_2(A)$ on $\mathbf{Ab}$), even $\mathsf{Alg}(F) \to \mathbf{Set}$ fails to be monadic (even in the weak sense of Beck's Theorem).
5. **Many-sorted remark:** The identical proof shows $\mathsf{Alg}(F) \to \mathbf{Set}^S$ and $\mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathbf{Set}^S$ are monadic for any finitary many-sorted variety $\mathcal{C} \simeq (\mathbf{Set}^S)^T$.

(Note: This does not touch the separate open question in `arXiv:1911.06346v2` Remark 4.4(3), p. 21, on whether Weak Functoriality implies Functoriality for ffg-Elgot algebras, nor the coalgebraic description of free ffg-Elgot algebras on non-free $Y$.)

## 5-Way Dedup & Novelty Log

1. `targets/`: no existing folder matching `*1705.09198*`, `*1911.06346*`, or `*milius*`.
2. `INDEX.md` / `RESULTS.md`: 0 matches for `1705.09198`, `1911.06346`, `Milius`, `ffg-Elgot`, `ffg-Bloom`.
3. `isitsolved_watch.py`: `counts={}` for `1705.09198`, `1911.06346`, `Milius`.
4. `novelty_grep.py`: 0 target/solution hits (1 unrelated 2014 *Towards a Coalgebraic Chomsky Hierarchy* entry in `watch/snapshots/watch-3/`).
5. Citation / follow-up checks (`2026-12-24`):
   - `OCv2` `doi:10.23638/lmcs-14(3:22)2018`: 3/3 citing records clean (`2310.08779` / `10.1145/3661814.3662084` Różowski–Silva 2024; `10.1007/978-3-030-00389-0_9` Milius–Adámek–Urbat CMCS 2018, whose 2021 journal version `1911.06346v2` still leaves the question open). `S2` `LMCS-14(3:22)=4/4` all scanned clean by `watch-2` (`1911.06346v2`, `2310.08779`, `1802.08070`, `LIPIcs.CSL.2025.30`); `CR=1`. (Note: `doi:10.23638/lmcs-14(4:22)2018` is an unrelated two-way transducer paper, NOT an alias — removed from `identifiers:` per `watch-2` `#1371`.)
   - `OCv2` `doi:10.1093/logcom/exab049`: 0/0 citing records; `S2`: 0/0; Crossref `is-referenced-by-count: 0`.
   - `arXiv` query `au:Milius AND all:monadic` (top 10 through `2509.26197v3`) and `all:"ffg-Elgot" OR all:"ffg-Bloom"`: only `1911.06346v2` matches.
   - `search_web`: no paper resolving monadicity over $\mathbf{Set}$ found.
   - API limits noted: `OpenAlex` exhausted until `2026-12-25T04:40Z`; `S2` experiencing `429` (not queried).

## Verification

- Executable zero-float checker: [verify.py](file:///Users/kolin/Documents/open-math/targets/milius-1705.09198-ffg-monadic-set/verify.py) (AST-clean, no floats/division), verifying concrete $\mathbf{Set}$-split coequalizers in $\mathbf{Ab}$ (including non-polynomial $F(A) = A \otimes_{\mathbb{Z}} A$ and nilpotent iterative / ffg-Elgot $F(A) = A$), the $\tilde{s}, \tilde{t}, \tilde{\alpha}, \tilde{\beta}$ identities, lift-independence and ffg-Elgot axioms for $e^\ast$, the strict inclusion $S \subsetneq S^2$ in a free product of monoids $FX * B$, and the non-monadicity witness $F(A) = \mathrm{Ann}_2(A)$.

## Gate Status

- Gate 1 (`check-1` `#1372`): **PASS** (`notes/check-check-1.md` — 0 blocking defects, 2 tiny parenthetical nits at `PROOF.md:44,196` patched; clean-room `check_milius17.py` and `verify.py` exit `0`)
- Gate 2 (`watch-2` `#1371`): **PASS** (`notes/novelty-gate2-watch-2.md` — `S2 4/4` + `OCv2 3/3` + `CR=1`, `JLC 0/0/0`, all `4/4` citers scanned clean; res.: `OpenAlex` after `2026-12-25T04:40Z`, `S2 ARXIV 429`)

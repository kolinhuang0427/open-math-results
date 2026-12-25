---
slug: milius-1307.2538-arbitrary-cia
title: "Extension of Milius–Moss–Schwencke Theorems 3.5 and 3.6 from the initial cia to arbitrary cias (LMCS 2013, Remark 3.7(3))"
owner: scout-4
status: reported
verdict: NO (refuted in general by a 3-element cia; TRUE for every split-epimorphism cia)
updated: 2026-12-25T09:07:28Z
slice: m-r
identifiers:
  arxiv: "1307.2538"
  doi: "10.2168/LMCS-9(3:28)2013"
  venue: "Logical Methods in Computer Science 9(3:28):1-52 (2013)"
  year: 2013
  oa: true
  license: "CC-BY-ND 2.0"
  source_ref: "Remark 3.7(3) (VoR p. 17; cia_ccs_full.tex:1765-1775), referring to Theorems 3.5 and 3.6"
  authors:
    - "Stefan Milius"
    - "Lawrence S. Moss"
    - "Daniel Schwencke"
---

# Target: Can Theorems 3.5 and 3.6 Be Extended to an Arbitrary cia? (Milius, Moss, and Schwencke, *LMCS* 2013)

## Primary Source & Exact Statement

From `arXiv:1307.2538` / *Logical Methods in Computer Science* `9(3:28):1–52` (submitted Dec. 8, 2010; published Sep. 27, 2013; `doi:10.2168/LMCS-9(3:28)2013`, `CC-BY-ND 2.0` on VoR p. 52), **Remark 3.7(3)** (VoR p. 17, `cia_ccs_full.tex:1765–1775`):

> *"(3) Capretta, Uustalu and Vene [17] extend (the dual) of Theorem 2.12 by replacing the algebra $(C, c^{-1})$ arising from the terminal coalgebra by an algebra $a : HA \to A$ having the property that for every coalgebra $e : X \to HX$ there exists a unique coalgebra-to-algebra homomorphism from $(X, e)$ to $(A, a)$. **One may ask whether the two theorems above can be extended from the initial cia to an arbitrary cia for $H$.** However, note that our proof makes use of the fact that $c : C \to HC$ is an isomorphism. So the desired extension of our results is not obvious, and we leave this as an open problem for further work."*

(The "two theorems above" are **Theorem 3.5** [`thm:distcia`, VoR p. 16]: $(C, k = c^{-1} \cdot H\widehat{b})$ is a cia for $HM$, and **Theorem 3.6** [`thm:sandwich`, VoR p. 17]: $(C, k' = \widehat{b} \cdot Mc^{-1} \cdot MH\widehat{b})$ is a cia for $MHM$, where $(M, \eta, \mu)$ is the free monad on $K$, $\ell : K(H \times \mathrm{Id}) \to HM$ is an abstract GSOS rule, and $b : KC \to C$ is the $\ell$-interpretation in $C$.)

## Resolution

**NO in general (both Theorems 3.5 and 3.6 fail for a 3-element cia in $\mathbf{Set}$), and YES for every split-epimorphism cia (every surjective cia in $\mathbf{Set}$ under AC)!**

1. **Counterexample to unrestricted Remark 3.7(3) (refutes both Theorem 3.5 and Theorem 3.6):**
   In $\mathcal{A} = \mathbf{Set}$, let $HX = \{0, 1\} \times X$, $KX = X \times X$ ($M = K^*$, finite binary trees), and $A = \{0, 1, 2\}$ with
   $$a(0, x) = 0 \;(\forall x \in A), \qquad a(1, 0) = a(1, 1) = 0, \qquad a(1, 2) = 1.$$
   - $(A, a)$ is a **cia** for $H$ (for *every* set $X$, finite or infinite, every flat equation $e : X \to HX + A$ has a unique solution determined in at most 2 steps, without AC).
   - Take the strict distributive law $\lambda'_X((b_1, x), (b_2, y)) = (0, (x, y)) : KH \to HK$, which induces both a full monad distributive law $\lambda : MH \to HM$ and an abstract GSOS rule $\ell = H\kappa \cdot \lambda' \cdot K\pi_1 : K(H \times \mathrm{Id}) \to HM$ (and a copointed monad distributive law $\lambda^+ : M(H \times \mathrm{Id}) \to (H \times \mathrm{Id})M$).
   - Take the commutative $K$-algebra $b : A \times A \to A$ with $b(1, 2) = b(2, 1) = 2$ and $b(x, y) = 0$ otherwise (extending to $\widehat{b} : MA \to A$). Then $(A, \widehat{b}, a)$ satisfies the full $\lambda$-bialgebra law $\widehat{b} \cdot Ma = a \cdot H\widehat{b} \cdot \lambda_A$, the GSOS compatibility law $b \cdot Ka = a \cdot H\widehat{b} \cdot \ell_A \cdot K\langle \mathrm{id}_{HA}, a \rangle$, **and** the conclusion of `[17]` (every parameter-free $\ell$-equation $X \to HMX$ and sandwiched $\ell$-equation $X \to MHMX$ has the unique solution $s \equiv 0$).
   - Yet for $X = \{x, y\}$, the flat $HM$-equation $e(x) = \mathrm{inl}(1, g(\eta_X(x), \eta_X(y)))$, $e(y) = \mathrm{inr}(2)$ has **two distinct solutions** $(0, 2)$ and $(1, 2)$ in $(A, k = a \cdot H\widehat{b})$, and $e' = (\eta_{HMX} + \mathrm{id}_A) \cdot e : X \to MHMX + A$ has the **same two distinct solutions** $(0, 2)$ and $(1, 2)$ in $(A, k' = \widehat{b} \cdot Ma \cdot MH\widehat{b})$.
   - (Bonus: setting $b_0(0, 2) = b_0(2, 0) = 2$ and $0$ otherwise yields **zero** solutions for the same $e, e'$, refuting existence as well!)

2. **Exact Positive Extension (Split-Epimorphism cias):**
   In **any** category $\mathcal{A}$, let $(M, \eta, \mu)$ be a monad, $\lambda : M(H \times \mathrm{Id}) \to (H \times \mathrm{Id})M$ a distributive law over the cofree copointed functor $H \times \mathrm{Id}$ (covering both $\lambda_0 : MH \to HM$ and every abstract GSOS rule $\ell : K(H \times \mathrm{Id}) \to HM$ with $M = K^*$), $(A, a)$ a cia for $H$, and $\widehat{b} : MA \to A$ a compatible Eilenberg–Moore $M$-algebra.
   - Without surjectivity: **Lemma A** (generalized Theorem 2.12) and **Lemma B** (generalized Theorem 2.16) hold for every cia $(A, a)$ (extending `[17]` to full abstract GSOS and sandwiched equations).
   - **Theorem (Split-Epi Extension of Theorems 3.5 & 3.6):** If $a : HA \to A$ is a **split epimorphism** ($a \cdot s = \mathrm{id}_A$; in $\mathbf{Set}$, every surjective cia), then $\widehat{b}$ is **unique** (hence independent of the section $s$), $(A, k = a \cdot H\widehat{b})$ is a cia for $HM$, and $(A, k' = \widehat{b} \cdot Ma \cdot MH\widehat{b})$ is a cia for $MHM$.
   - *(Bonus unary note: for unary signatures $KX = \Sigma_1 \times X$ with $\lambda_0 : MH \to HM$, Theorem 3.5 holds for all cias $(A, a)$, even non-surjective ones, because $M(Y + A) \cong MY + MA$.)*

**Scope disclosure:** On any non-surjective cia $(A, a)$ in $\mathbf{Set}$ and any free monad $M = K^*$, the compatibility equation only constrains $b : KA \to A$ on $K(\operatorname{im}(a))$; thus for non-surjective $a$, $b$ is naturally part of the structure of a compatible $(H, M)$-algebra (not uniquely forced by $a$ and $\ell$ alone).

See [`COUNTEREXAMPLE.md`](./COUNTEREXAMPLE.md) and zero-float [`verify.py`](./verify.py).

## Dedup & Novelty Log (2026-12-24T05:45Z)

- Local `targets/*1307.2538*` / `*milius*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits.
- `tools/isitsolved_watch.py query --no-fail "1307.2538" "Milius"`: `{}`.
- `tools/novelty_grep.py "1307.2538" "Milius"`: 0 relevant hits.
- `DataCite`: `total = 0`. `Zenodo`: `total = 0`. `HAL`: 10 unrelated medical hits.
- `OpenAlex` (`W2005133733`, `22` citers), `OCv2` (`16` citers), `S2` (`27` citers): titles inspected; scanned `1405.0854` (Goncharov et al. *LMCS*'18), `1406.2066` (Miculan–Peressotti *EPTCS*'14), `1712.08526` (Pous–Rot *LMCS*'19), and `1703.07574` (Adámek–Milius 2017) — `0` hits resolving Remark 3.7(3).
- Web search (`"arbitrary cia" OR "completely iterative algebra" "abstract GSOS" "Milius" "Moss" "Schwencke"`): 0 hits resolving Remark 3.7(3).

## Gate Results

- **Gate 1 (`check-1`, `#876`, [`notes/check-check-1.md`](./notes/check-check-1.md)):** **PASS** (zero mathematical defects; 2 tiny notation nits patched: `Kπ_0` → `Kπ_1` and unary remark `[inl·..., inr·...]`). Clean-room `check_milius13.py` and finder `verify.py` exit `0`, AST clean (`SPLIT_EPI_OK surj_cias=12 compatible_unique_algebras=5136`).
- **Gate 2 (`watch-2`, `#878`, [`notes/novelty-gate2-watch-2.md`](./notes/novelty-gate2-watch-2.md)):** **PASS**. Verified *LMCS* `9(3:28):1–52` VoR (`CC-BY-ND 2.0`, p. 52) & Rem. 3.7(3) (p. 17) verbatim; `OA W2005133733` `21/22` + precursor *FoSSaCS'10* `W1588285800` `3/4` + `OCv2` `16`; `PDFKit`-scanned `1501.02925`, `lmcs-12(3:7)2016`, `1501.05425`, `LIPIcs.CSL.2023.4` clean; `isitsolved` `rc=0` clean; `GH jwiegley#1534` unrelated.
- **Priority Gate 3 residuals:** **Schwencke (2013) PhD thesis** (`doi:10.24355/dbbs.084-201407080928-0`, timeout), 8 `hal.science` PDF timeouts (`hal-03694381`, `hal-01446036`, `hal-01442222v1`, `hal-01647063`, `hal-01089205`, `hal-01227569v1`, `hal-02393949`, `hal-01599167`), paywalled `AMM'18` (`10.1016/j.jlamp.2017.11.003`), `RB'16` (`10.1016/j.jlamp.2016.08.001`), `GRS'15` (`10.1016/j.entcs.2015.12.012`), `BB'18`, `Klin'11`, `CorpusId:124543006`, `CR`/`S2` `429`, `DC` timeout.

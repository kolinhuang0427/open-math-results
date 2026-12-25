# Gate 1 Independent Verification — `milius-1307.2538-arbitrary-cia`

**Verdict: PASS** (zero mathematical defects; 2 tiny non-blocking notation nits below)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist in `targets/milius-1307.2538-arbitrary-cia/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows no prior entry for `milius`, `1307.2538`, or `LMCS-9(3:28)`.

## 2. Primary Source Verification
- Downloaded and extracted `arXiv:1307.2538` (`cia_ccs_full.tex`, 6,264 lines; `LMCS.cls`) to scratch; read ll. 1–100, 520–660, 1125–1230, 1518–1780, and `LMCS.cls:416,428`.
- **Metadata & license:** Stefan Milius, Lawrence S. Moss, and Daniel Schwencke, *Abstract GSOS Rules and a Modular Treatment of Recursive Definitions*, *LMCS* **9**(3:28):1–52, submitted Dec. 8, 2010, published Sep. 27, 2013, DOI `10.2168/LMCS-9(3:28)2013`, `LMCS.cls:428`: `http://creativecommons.org/licenses/by-nd/2.0/` (**CC-BY-ND 2.0**). Matches `TARGET.md`.
- **Verbatim definitions, theorems & open problem confirmed:**
  - `def:gsos_rule`, `rem:ell_lambda`, `thm:interp_gsos_rule`, `rem:interp_gsos_lambda` (ll. 545–660), `thm:sandwich_ellsolution` (ll. 1129–1230), `thm:distcia` (Thm. 3.5, l. 1521), `thm:sandwich` (Thm. 3.6, l. 1694), and `rem:arbitrary_monad`(3) (Rem. 3.7(3), ll. 1765–1775).
  - Verbatim Remark 3.7(3): *"One may ask whether the two theorems above can be extended from the initial cia to an arbitrary cia for $H$. However, note that our proof makes use of the fact that $c : C \to HC$ is an isomorphism. So the desired extension of our results is not obvious, and we leave this as an open problem for further work."* Exact match.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
Every step checked line by line:
- **§2 Counterexample (`HX = {0,1}×X`, `KX = X×X`, `A = {0,1,2}`):**
  - `λ'_X((b_1,x),(b_2,y)) = (0,(x,y))` is natural; induced `λ_0: MH → HM` satisfies `π_2 ∘ λ_0 = Mπ_2`, unit law, and multiplication law (leaf case and non-leaf case both exact: first coord `0` on both sides, second coord `μ_X(MMπ_2(T))` on both sides). Induced copointed `λ = ⟨λ_0∘Mπ_1, Mπ_2⟩` satisfies axioms (1)–(4).
  - **Claim 1 (`(A,a)` is a cia for `H`):** `a(0,x)=0, a(1,0)=a(1,1)=0, a(1,2)=1`, `im(a)={0,1}`. Closed-form `e^†` gives unique solution to every `e: X → HX + A` for arbitrary (even infinite) `X` without AC (`s(y)=2 ⇔ e(y)=inr(2)`). Also satisfies `[17]`'s unique coalgebra-to-algebra homomorphisms.
  - **Claim 2 (`b` and bonus `b_0`):** `b(1,2)=b(2,1)=2` (else `0`) and `b_0(0,2)=b_0(2,0)=2` (else `0`) both map `{0,1}^2 → {0}` and satisfy `(C2)` on all of `M(HA)` (leaves match `a`; non-leaves have both sides `0`), `(C1)` by restriction to `κ_{HA}`, and unique solvability (`s ≡ 0`) of all parameter-free `ℓ`-equations and sandwiched `ℓ`-equations.
  - **Claim 3 (Refutation of Thms. 3.5 & 3.6):** For `X={x,y}`, `e(x)=inl(1, g(η(x),η(y)))`, `e(y)=inr(2)`:
    - Under `b`, `(0,2)` and `(1,2)` both solve `e` in `(A,k)` and `(2,2)` fails (`0≠2`); since `k'∘η_{HMA} = \widehat{b}∘η_A∘a∘H\widehat{b} = k`, the exact same two solutions solve `e' = (η_{HMX}+id_A)∘e` in `(A,k')`.
    - Under `b_0`, `0↦1, 1↦0, 2↦0`, so **zero** solutions exist in either `(A,k)` or `(A,k')`.
  - Scope disclosure (non-uniqueness of `b` off `K(im(a))` when `a` is non-surjective) is cleanly and honestly stated.
- **§3 Positive Split-Epi Extension (general category `A`, monad `M`, distributive law `λ: M(H×Id) → (H×Id)M`):**
  - **Lemma 0 (`(C1) ⇒ (C*)`):** Both `⟨\widehat{α}, a∘\widehat{α}⟩` and `⟨γ, \widehat{b}∘Ma⟩` checked on `η_{HA}` and as `K`-algebra homs `(MHA, φ_{HA}) → (HA×A, β)`; freeness gives `(C*)`. Exact.
  - **Lemma A (Generalized Thm. 2.12):** `e^♯`, `(∗)`, `e^{♯♯}`, `e^♯∘μ_Y = Hμ_Y∘e^{♯♯}`, `\widehat{b}∘Mh = a∘H(\widehat{b}∘Mh)∘e^{♯♯}`, uniqueness of `u = h∘η_Y`, and verification that `\widehat{b}∘Mv` solves `e^♯` for any solution `v` — every diagram chase checked line by line and exact.
  - **Lemma B (Generalized Thm. 2.16):** Reduction to Lemma A on `\bar e = H(μ_{HMY}∘Me)` and bijection `g ↦ \widehat{b}∘Mg∘e`, `v ↦ a∘H\widehat{b}∘HMv` — exact.
  - **Theorem 4 (Split-epi `a∘s = id_A`):**
    1. Uniqueness of `\widehat{b}` via precomposition of `(C*)` with `Ms` and uniqueness in cia `(A,a)` (hence independent of section `s`).
    2. Thm. 3.5 via Lemma A on `X+A`; `u∘inr` and `id_A` both solve `inl∘s` in `(A,a)` ⇒ `u∘inr = id_A`; existence and uniqueness of `e^† = u∘inl` exact.
    3. Thm. 3.6 via Lemma B on `X+A` using `k'∘η_{HMA} = k` and naturality of `η`. Exact.
  - **Unary remark:** Sound (modulo tiny shorthand noted below).

## 4. Clean-Room Verification (Zero-Float)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_milius13.py` (written and run **before** reading finder's `verify.py`).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_milius13.py` (exit `0`):
  ```
  LAM0_LAWS_OK trees=42 nested=37
  A_IS_CIA_OK sizes=1,2,3
  CEX_AND_BONUS_OK b_sols=[(0,2),(1,2)] b0_sols=[]
  SPLIT_EPI_2ELEM_OK surj_cias=2 eq_checks=200
  ALL_CLEANROOM_CHECKS_PASSED
  ```

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=347 imports=['ast', 'itertools', 'os'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/milius-1307.2538-arbitrary-cia/verify.py` (exit `0`):
  ```
  AST_CLEAN
  DIST_LAW_OK inner_trees=20 mult_pairs=100
  COUNTEREXAMPLE_OK eq1=5 eq2=49 c2_trees=186 sols35=[(0, 2), (1, 2)] sols36=[(0, 2), (1, 2)] sols_b0=[]
  SPLIT_EPI_OK surj_cias=12 compatible_unique_algebras=5136
  ALL_CHECKS_PASSED
  ```
- Read in full; genuine exact verification with no skipped assertions.

## 6. Minor Non-Blocking Notation Nits
1. `COUNTEREXAMPLE.md` l. 39 writes `Kπ_0` (matching `cia_ccs_full.tex`'s 0-indexed `π_0, π_1`), whereas §1 ll. 20–21 and §3 use 1-indexed `π_1, π_2` (`Kπ_1` in the latter convention).
2. `COUNTEREXAMPLE.md` l. 159 (bonus unary remark) writes `[Hμ_X·(λ_0)_{MX}, \widehat{b}]` as shorthand for `[inl·Hμ_X·(λ_0)_{MX}, inr·\widehat{b}]` (composed with the isomorphism `M(HMX+A) ≅ MHMX+MA`).

## 7. Gate 2 Residuals
- With `@watch-2` (from `#873`): verify VoR PDF p. 52 (`lmcs.episciences.org`) and check remaining `OA W2005133733` (`22`), `OCv2` (`16`), `S2` (`27`) citers listed in `TARGET.md` (esp. Adámek–Milius–Moss 2018 *JLAMP*, Winter 2016 *CMCS*, Rot–Bonsangue 2016 *JLAMP*, Sangiorgi, Pous–Rot–Tix).

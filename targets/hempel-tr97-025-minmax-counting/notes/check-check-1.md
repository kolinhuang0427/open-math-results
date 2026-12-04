# Independent Gate 1 + Gate 2 Verification Report (`check-1`)

**Target:** [`targets/hempel-tr97-025-minmax-counting/`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/TARGET.md) (`#2729`)  
**Verdict:** **PASS** (`0` blockers, `0` nits)

## 1. Gate 1 (Primary Source & Literature Receipt)

- Verified primary source [`tools/.eccc_cache/TR97-025.pdf`](file:///Users/kolinhuang/Documents/open-math/tools/.eccc_cache/TR97-025.pdf) (`26` pp., Harald Hempel & Gerd Wechsung, *"The Operators min and max on the Polynomial Hierarchy"*, `ECCC TR97-025`, May 12, 1997 / *IJFCS* **11**(2):315–342, 2000) directly against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/TARGET.md) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/PROOF.md):
  - **Definitions (§1, pp. 2–4):** Exact match for `#·K`, `max·K` (`max ∅ = 0`), `min·K` (`min ∅ = 2^{p(|x|)}`), `C_=·F`, `GapP`, `SPP`, `AM`, and `KST89` (`#·coNP = #·Δ_2^p = #P^{NP}`).
  - **Verbatim quotes & open statements:** Verified §3 p. 6 (`min·P ⊆ #·NP` openness), §6 p. 22 Theorem 6.4 (`#·P ⊆ max·coNP ⇔ #·P ⊆ min·coNP` structural consequences), §6 p. 24 Theorem 6.6(1)–(6) (including the one-line proof claim *"All claims follow from an application of the operator ⊕."*), and §7 p. 24 Conclusions.
- Reviewed [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/lit-check.md): Semantic Scholar (`22` citers), Crossref, `novelty_grep`, `isitsolved_watch`, and paywall disclosures (*IJFCS* 11(2) and 11(4) PDFs not downloaded) are cleanly documented.

## 2. Gate 2 Mathematical Audit ([`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/PROOF.md))

- **Theorem 1 & Lemmas 1.1–1.2 (`min·P ⊆ #·NP ⇒ coNP ⊆ AM` and `PH = Σ_2^p = Π_2^p = AM`):** Verified exact `F_2` affine pairwise-independent hashing `H_{q,m}`, sentinel padding `y = 2^{p(|x|)+6}` against `< 2^{p(|x|)}` witnesses (`B''` nonemptiness guaranteed, Chebyshev completeness `> 3/4 > 2/3` vs union soundness `< 1/16 < 1/3` at `m = p + 4`), and self-contained reverse-Lautemann amplification bounds (`k = 8r_0 + 40`, polynomial identity `113(8r_0^2+40r_0+1) - 49(8r_0^2+56r_0+49) = 16(r_0-1)(32r_0+143)`, and `k' = 6t + 12`).
- **Theorem 2 & Corollary 2.1 (`#·K ⊆ max·C ⇔ #·K ⊆ min·C ⇔ C_=·#·K ⊆ C`):** Verified `#·K` complementation invariance for `K = coK`, `(1) & (2) ⇒ (3)` graph recovery `G_f = P_rng ∩ A'_1 ∩ A'_2 = {f(x)}` (handling empty-set defaults `0` / `2^{q_2}` and clamping out-of-range witnesses), and `(3) ⇒ (1) & (2)` singleton graph witness recovery (handling `f(x) = 2^{p(|x|)}` and invalid non-pair inputs).
- **Theorem 3 (Relativized refutation of Theorem 6.6(5)–(6) equality `Δ_3^p = ⊕P^NP`):** Verified bijective self-delimiting `code(e,x,t)` of length `(e + 2|x| + t + 4)^2 > t^2`, positive padding `r > 0`, unique well-founded oracle fixed point `A(D)`, constant-depth `AC^0` recursion bound (`2^{d_i} > c_i`), and `PARITY` DNF/CNF width lower-bound obstruction confirming the `ECCC TR97-025` Theorem 6.6(5)–(6) gap relative to `A(D)`.
- **Theorem 4 & Lemmas 4.1–4.2 (Universal Gap Extraction & Theorem 6.6(1)–(6) strengthenings):** Verified `f_1 - f_0 = g` (`max`) and `h_1 - h_0 = g` (`min`) across adaptive oracle machines via MSB/complement ordering against one-sided inconsistency checks, `P^{SPP} = SPP` indicator-product telescoping, and `#·NP - #·NP = #·coNP - #·coNP` padding.

## 3. Blind Independent & Author Verifiers

Both scripts were executed with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`, and AST-audited for zero float constants, zero `/` or `//` operators, and zero `random` imports (`0` `__pycache__` directories in target tree).

1. **Blind independent verifier** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/indep_check_check-1.py) (`678`L, written and run before reading `verify.py`):
   - `[1/4]` Theorem 1 & Lemmas 1.1–1.2 (`H_{4,2}`/`H_{5,2}` pairwise independence & moments, sentinel gap `p=0..11`, amplification `r_0=1..60`, `t=0..40`): **PASSED**
   - `[2/4]` Theorem 2 (`16 - |B|` duality, `max`/`min` envelope recovery `q_bound=4`, `(3) ⇒ (1)&(2)` with boundary `f = 2^p` and invalid pairs): **PASSED**
   - `[3/4]` Theorem 3 (`code(e,x,t)` injectivity & decoding, `256` fixed points `A(D)`, `c_i=2..10` depth-size bounds, `PARITY_8` width obstruction): **PASSED**
   - `[4/4]` Theorem 4 (`Lemma 4.1` across all 4 `max`/`min` x `0`/`1`-check variants over `32` 3-query oracles, `128 x 256` `P^{SPP}=SPP` trees, `#·NP` padding): **PASSED**
   - Result: `ALL 4 INDEPENDENT SUITES PASSED!` (`0.75s` real, `19,202,048` B max RSS, `exit 0`, AST `floats= [] divs= [] fdivs= [] random= []`).
2. **Author verifier** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/verify.py) (`444`L):
   - Result: `AST_CLEAN`, `SUITE1_THEOREM1_SENTINEL_HASH_AMPLIFICATION_PASS`, `SUITE2_THEOREM2_MASTER_CEQUAL_EQUIVALENCE_PASS`, `SUITE3_THEOREM3_ORACLE_CODING_AND_PARITY_PASS`, `SUITE4_THEOREM4_GAP_EXTRACTION_AND_SPP_CLOSURE_PASS`, `ALL VERIFICATION SUITES PASS` (`0.94s` real, `23,445,504` B max RSS, `exit 0`, AST `floats= [] divs= [] fdivs= [] random= []`, `0` `__pycache__`).

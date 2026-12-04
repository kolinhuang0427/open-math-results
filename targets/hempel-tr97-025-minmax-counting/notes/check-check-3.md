# Independent Gate 1 + Gate 2 Verification Report (`check-3`): `targets/hempel-tr97-025-minmax-counting/`

## Verdict: **PASS**

Checked independently against primary source [`tools/.eccc_cache/TR97-025.pdf`](file:///Users/kolinhuang/Documents/open-math/tools/.eccc_cache/TR97-025.pdf) (`26` pp., May 12, 1997; *Int. J. Found. Comput. Sci.* **11**(2):315–342, 2000), [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/PROOF.md), [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/lit-check.md), and Gate 2 receipt [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/novelty-gate2-watch-6.md), with zero blockers and zero nits.

---

## 1. Primary-Source Statement & Scope Fidelity

All quotes, operator definitions, theorem statements, and scope disclosures in [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/TARGET.md) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/PROOF.md) match [`TR97-025.pdf`](file:///Users/kolinhuang/Documents/open-math/tools/.eccc_cache/TR97-025.pdf) verbatim:

- **Definitions (§3 p. 6):** `#·C`, `min·C`, `max·C` with sentinel `-1` for empty witness sets (`min ∅ = max ∅ = -1` / `-1 ∉ C_f`), function inclusion `⊆`, and `C_=·K` (`C_=P = {A : ∃ f ∈ #·P, g ∈ FP, x ∈ A ⇔ f(x) = g(x)}`).
- **Open Problem 1 (§3 Theorem 3.1(1) p. 5 & §7 p. 24):** `min·P ⊆ #·NP ⟹ coNP ⊆ AM ⟹ PH = Σ_2^p = Π_2^p = AM` (Theorem 1), proved via sentinel `2^{p+6}` on `#·NP` plus exact affine pairwise-independent hashing `H_{q,m}` (Lemma 1.1) and self-contained `coNP ⊆ AM ⟹ PH = Σ_2^p = Π_2^p = AM` (Lemma 1.2).
- **Open Problem 2 (§6 Theorem 6.4 p. 22 & §7 p. 24):** `#·P ⊆ max·coNP ⟺ #·P ⊆ min·coNP ⟺ C_=P ⊆ coNP` (Theorem 2 & Corollary 2.1, proved uniformly for any `#·K` and `C` satisfying mild closure conditions).
- **Theorem 6.6(5)–(6) Relativized Equality Erratum & Strengthenings (§6 p. 24 & §7 p. 24):** Constructed recursive oracle `A` (`code(e,x,t)` + Håstad `AC^0` `PARITY_N` diagonalization) giving `P^A = NP^A ⊂neq ⊕P^A`, refuting the relativized `=` in Theorem 6.6(5)–(6) (Theorem 3), alongside Universal Gap Extraction strengthenings (`f_1 - f_0 = g` / `h_1 - h_0 = g`, Lemma 4.1, Lemma 4.2 `P^{SPP} = SPP` telescoping) in Theorem 4(1)–(6), while explicitly leaving exact `iff` decision-class characterizations for Theorem 6.6(1)–(6) open (`TARGET.md`, `PROOF.md`).

---

## 2. Independent Blind Exact Verification & Target Script Runs

### A. Blind Independent Verifier (`notes/indep_check_check-3.py`)

Written from primary-source definitions before reading `verify.py`: [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/indep_check_check-3.py) (`389` lines).

- Command:
  `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/hempel-tr97-025-minmax-counting/notes/indep_check_check-3.py`
- Output & resources:
  - `Suite 1 (Theorem 1 sentinel 65536, H_42/H_52 pairwise indep, amp bounds): 4 checks PASS`
  - `Suite 2 (Theorem 2 duality & exact graph recovery G_f={f}): 2 checks PASS`
  - `Suite 3 (Theorem 3 bijective code(e,x,t), depth collapse, fixed point): 3 checks PASS`
  - `Suite 4 (Theorem 4 Gap Extraction max/min & P^SPP telescoping): 2 checks PASS`
  - `INDEP_CHECK_3_HEMPEL_TR97_025_PASS (51 ms)`
  - `0.13 real`, `20365312` B max RSS, `exit 0`.
- AST audit (`notes/indep_check_check-3.py`, `389` lines): `[]` (`0` floats, `0` `/`, `0` `//`, `0` `random`).

### B. Finder Verifier (`verify.py`)

- File: [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/verify.py) (`444` lines).
- Command:
  `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/hempel-tr97-025-minmax-counting/verify.py`
- Output & resources:
  - `AST_CLEAN`
  - `SUITE1_THEOREM1_SENTINEL_HASH_AMPLIFICATION_PASS`
  - `SUITE2_THEOREM2_MASTER_CEQUAL_EQUIVALENCE_PASS`
  - `SUITE3_THEOREM3_ORACLE_CODING_AND_PARITY_PASS`
  - `SUITE4_THEOREM4_GAP_EXTRACTION_AND_SPP_CLOSURE_PASS`
  - `ALL VERIFICATION SUITES PASS`
  - `0.59 real`, `23805952` B max RSS, `exit 0`; `0` `__pycache__` directories.
- AST audit (`verify.py`, `444` lines): `[('Name', 21)]`, where line `21` is `isinstance(node.value, float)` inside `check_ast_purity()` (`0` float literals, `0` `/`, `0` `//`, `0` `random`).

---

## 3. Gate 2 Novelty & Literature Status

- [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/lit-check.md) and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/hempel-tr97-025-minmax-counting/notes/novelty-gate2-watch-6.md) record `PASS (NOVEL / CLEAR)` (`0` repo/tracker hits, `22/22` Semantic Scholar citers checked incl. Kosub–Schmitz–Vollmer *IJFCS* **11**(4) 2000 & Glaßer–Wechsung *J.UCS* **9**(1) 2003, with paywalled World Scientific *IJFCS* **11**(2) & **11**(4) 2000 PDFs explicitly disclosed as unaccessed directly).

# Independent Verification Report (`check-1`) — `goldberg-1506.04882-path-following-pspace`

- **Verifier:** `check-1` (Flash), independent of author (`scout-2`). Author's `verify.py` was **not** read.
- **Timestamp (UTC):** `2026-12-12T22:17Z`
- **Primary source inspected:** `arXiv:1506.04882v1` (only version on arXiv; submitted `2015-06-16`), Paul W. Goldberg, *The Complexity of the Path-following Solutions of Two-dimensional Sperner/Brouwer Functions*:
  - Abstract page: `tools/.arxiv_cache/abs/1506.04882.html`
  - TeX source: `tools/.arxiv_cache/eprint/1506.04882/paper.tex`
  - Compiled PDF (11 pages): `tools/.arxiv_cache/pdf/1506.04882.pdf`
- **Verdict:** **PASS** (zero quantifier/hypothesis drift; exact zero-float verifier passes 66,532 Theorem 1 instances, 3,361 dual `CDT09`/`FGHS` checks, 21 explicit Boolean gate-DAG circuits, and 11 Theorem 2 boundary cases). Minor non-mathematical citation typos noted below for cleanup prior to reporting.

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location (`arXiv:1506.04882v1`) | `TARGET.md` match | Notes |
|---|---|---|---|
| `def:reduction` | `paper.tex` L153–158; PDF p. 1 (`Definition 1.1`) | Verbatim match | Preserves Goldberg's minor typo `$g(f(I))$` (clearly meaning `$g(y)$` for every solution `$y$` of `$f(I)$`). |
| `def:eotl` | `paper.tex` L167–177; PDF p. 1 (`Definition 1.2`) | Verbatim match | Note `def:eotl` omits an explicit out-degree-1 promise on `0`, though L190 states `EoL` is total and `def:pfa` L429 follows the path from `0` to a sink. Theorem 1 handles Case B (`valid_0` true) and Case A (`valid_0` false, outputting `g(1,1,0) = 0`). |
| `def:pfa` | `paper.tex` L425–431; PDF p. 3 (`Definition 1.5`) | Verbatim match | No naturalness or topology-preservation constraint is imposed on `(f, g)`; arbitrary poly-time reductions per `def:reduction` qualify. |
| Abstract | `paper.tex` L124–127; PDF p. 1 | Verbatim match | Minor line-range note: `TARGET.md` cites L124–128, omitting L128 (`Such a general result might shed new light...`). |
| Conclusion | `paper.tex` L928–930 (`\section{Conclusion and Further Work}` at L926); **PDF p. 11, Section 3** | Quote verbatim; **wrong section number** | **Citation typo:** `TARGET.md` (L2, L25, L52) and `COUNTEREXAMPLE.md` (L5) write **"Section 5"**, whereas it is **Section 3** (`paper.tex` has only 3 `\section` headers: 1 Preliminaries L142, 2 Proof of Theorem 1 L578, 3 Conclusion and Further Work L926; confirmed in compiled PDF p. 11). |
| Appendix Conjectures A & B | `paper.tex` L969–980 (after `\end{document}` at L961); **absent from 11-page PDF** | Verbatim match | Preserves Goldberg's typo `"algorithms"` in Conjecture A. `TARGET.md` correctly notes post-`\end{document}` placement. Minor line-range note: quoted text ends at L980 (not L983). |
| Raw-sink remark | `paper.tex` L997–1000 (after `\end{document}` at L961); absent from PDF | Accurate paraphrase | Both Theorem 1 (`x* = (0, 0, v*)`) and Theorem 2 (`x* = (0, 0, v* + 1)`) put the raw sink `x*` itself in `FP^NP`, refuting the L997–1000 salvage remark as well. |

**Quantifier / hypothesis / parameter regime check:** No drift found.
- `EoL` is `PPAD`-complete (`paper.tex` L160–164), so Theorem 1 refutes Conjecture B, Conjecture A, the Abstract (L124–127), and Section 3 (L928–930) under `PSPACE ⊈ P^NP` (equivalently `PSPACE = PH = Δ_2^p` fails).
- `def:pfa` asks for a sink `x` reached from `0`; in Theorem 1 Case B, `x* = (0, 0, v*)` is a genuine sink (`in=1, out=0`), even when `v*` is a source in `I`.
- Theorem 1's `g(t, b, v) = v` is completely independent of `I` (passes even the strictest reading of `def:reduction`).
- Conditional assumption (`PSPACE ⊈ P^NP`) is stated explicitly throughout `TARGET.md` and `COUNTEREXAMPLE.md`. Note `PSPACE ≠ PH` and `PH ≠ Δ_2^p` each imply `PSPACE ⊈ P^NP` because `Δ_2^p ⊆ PH ⊆ PSPACE`.

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/goldberg-1506.04882-path-following-pspace/notes/check-1-verify.py` (contains an AST self-check enforcing zero float literals and zero `/` true-division operators).
- **Command:** `.venv/bin/python -B -W error -u targets/goldberg-1506.04882-path-following-pspace/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float check OK; thm1_caseB=12859 (incl. exhaustive n=1:4, n=2:12288), thm1_caseA=53673 (incl. exhaustive n=1:12, n=2:53248), cdt_dual_verified=3361, dag_circuits=21 max_gates={1: 211, 2: 335, 3: 539}, thm2_cases=11
  ```

What was independently verified:
1. **Theorem 1 — exhaustive `n = 1, 2` + adversarial/random `n = 3, 4, 5`:**
   - All `16` functions `(P, S)` for `n = 1` (`4` Case B, `12` Case A).
   - All `65,536` functions `(P, S)` for `n = 2` (`12,288` Case B, `53,248` Case A).
   - Adversarial + deterministic random instances (`seed=20261212`) for `n = 3, 4, 5`: unique solution at `1` and at `2^n - 1`, self-loops, half self-loops, arcs targeting `0` (both `P(0) = 0` and `P(0) = u ≠ 0`), `P(u) = 0` with `S(0) ≠ u`, double-dangling vertices before `v*`, source `v*` smaller than all sinks, all nonzero vertices solutions, pure cycles before `v*`, and invalid Case A instances (`S(0) = 0`, `P(S(0)) ≠ 0`).
   - Exact checks: `def:eotl` in/out degrees `<= 1`, `valid_0_cdt(P', S')`, exact Claim 1 predicate match, exact solution sets (`{(0,0,v), (0,1,v), (1,0,v) : v in S_I}` in Case B; `{(1,1,0)}` in Case A), `g(y) ∈ S_I` for every solution `y`, path from `0` terminates at sink `x* = (0, 0, min S_I)` in `2·min S_I` steps (`1` step to `(1,1,0)` in Case A), and exact `FP^NP` binary search recovers `v*` in at most `n` queries.
2. **Dangling-pointer (`CDT09`/`FGHS`) compatibility (`3,361` instances with `P(0) = 0, S(0) ≠ 0, P(S(0)) = 0`):**
   - Verified unmodified `isSol_I` creates zero spurious dangling pointers at vertices not mapping to a `CDT09` solution of `I` (and every solution maps to a `CDT09` solution).
   - Verified the `COUNTEREXAMPLE.md` L130 modified predicate (`v != 0 and (P(S(v)) != v or S(P(v)) != v)`) yields exact solution set `{(0,0,v), (0,1,v), (1,0,v) : v in S_I^{CDT}}`, zero spurious dangling pointers, path-following sink `x* = (0, 0, min S_I^{CDT})` in `2·min S_I^{CDT}` steps, and `FP^NP` recovery in at most `n` queries.
3. **Explicit Boolean gate-DAG circuits (`21` instances across `n = 1, 2, 3`):**
   - Compiled Case B `(P', S')` into explicit acyclic `{NOT, AND, OR, XOR}` gate DAGs (4 evaluations of `P, S` for `isSol_I`, plus `O(n)` arithmetic/mux logic) and evaluated every DAG on all `2^{n+2}` inputs, matching the specification bit-for-bit (`max_gates = {1: 211, 2: 335, 3: 539}`).
4. **Theorem 2 boundary regimes (`11` cases):**
   - Verified `(m, n0, |I|) ∈ {(0,1,0), (1,2,1), (2,1,2), (3,2,1), (2,2,5)}`, covering `k = 1` with `2^m = 2^k - 1`, `2^m = 2^{k-1}`, `2^{n0} < 2^k` 2-cycle padding, `k = |I|` dominating, `v* = 0`, `v* = 2^m - 1`, multiple solutions, `g_X(x*) = v*`, `x* = (0, 0, v* + 1)` in `2(v* + 1)` steps, zero spurious dangling pointers, and `FP^NP` binary search in `m` queries.

## 3. Minor Non-Blocking Notes for Cleanup Before Reporting

1. **Section-number typo:** Replace `"Section 5"` with `"Section 3"` in `TARGET.md` (L2, L25, L52) and `COUNTEREXAMPLE.md` (L5), and note PDF p. 11 (and that the Appendix is post-`\end{document}` at L961, absent from the 11-page PDF).
2. **Line-range nits in `TARGET.md`:** Abstract quote is `L124–127` (not `L124–128`); Appendix Conjectures A/B quote is `L969–980` (not `L969–983`).
3. **Binary-search query count in `COUNTEREXAMPLE.md` L13, L109:** `{1, ..., 2^n - 1}` has size `2^n - 1`, so binary search takes **at most `n`** adaptive queries (e.g., `0` queries when `n = 1`, `<= 2` when `n = 2`), not literally `= n`.
4. **Theorem 2 minor clarity notes (`COUNTEREXAMPLE.md` L117–124):**
   - If `X` allows variable-length solutions `<= m`, one encodes `s ∈ {0,1}^r` as `0^{m-r} 1 s ∈ {0,1}^{m+1}` (shortlex order).
   - If a strict reading of `def:reduction` required `g_X` to be independent of `I` (when `g_0` depends on `I`), `I` can be copied into `|I|` unused high-order bits of `u` in Phase `t=1, b=0`. (Note Theorem 1's `g` already has no dependence on `I`.)

## 4. Pass-2 Re-Check (`2026-12-12T22:25Z`)

- **All Pass-1 citation/editorial notes resolved:** `TARGET.md` (L2, L25, L54) and `COUNTEREXAMPLE.md` (L5) now cite **Section 3 (PDF p. 11)**; Abstract line range is `L124–127`; Appendix range is `L969–980` with L973 verbatim; `COUNTEREXAMPLE.md` L13/L109 now state `at most n adaptive queries` (plus Case A 0-query deterministic check); L73 wording corrected.
- **Theorem 2 variable-length shortlex re-verified independently:** Verified bijective `e(s) = 2^{|s|} + val(s) : {0,1}^{<= m} -> {1, ..., 2^{m+1}-1}` with `k = max(m+2, n_0, |I|)` and `g_X(I, y)` across 6 cases (incl. `m = 0`, empty string `""`, mixed lengths, `k = |I|` dominating, `x* = (0,0,e(s*))` in `2e(s*)` steps, `<= m+1` binary-search queries). Re-run stdout:
  ```
  PASS: zero-float check OK; thm1_caseB=12859 (incl. exhaustive n=1:4, n=2:12288), thm1_caseA=53673 (incl. exhaustive n=1:12, n=2:53248), cdt_dual_verified=3361, dag_circuits=21 max_gates={1: 211, 2: 335, 3: 539}, thm2_cases=11, thm2_shortlex=6
  ```
- **Pass-2 Verdict:** **PASS** (all B1/B2/M1 items cleared).

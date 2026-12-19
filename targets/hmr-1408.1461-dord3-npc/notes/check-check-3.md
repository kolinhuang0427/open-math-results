# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/hmr-1408.1461-dord3-npc/`  
**Verdict:** **PASS** (zero gaps, zero typos)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1408.1461/main.tex`)

- **Open problem (`TARGET.md` L18–20, `PROOF.md` L5 vs `main.tex` L1473–1490):** Exact verbatim match (modulo `main.tex` macro `\DORD` = `\textsc{DiOrd}` and source's harmless typo `\mathcal{D} \in \mathcal{D}_3`).
- **Digraphs with digons & induced ordered subgraphs (`main.tex` L293, L305, L1517, L1556):** Confirmed verbatim — `main.tex` L305 explicitly distinguishes general *"digraph"* from *"digraph without digons"*, and L293 confirms forbidden patterns are induced ordered subgraphs.
- **Scope exclusions (`TARGET.md` L42):** Honestly discloses that digons are used (does not settle the strictly narrower oriented-graph / digon-free variant, nor the undirected dichotomy conjecture at L1492).
- **Coverage note:** Verified locally against `arXiv:1408.1461v1` (`main.tex`, latin-1 encoded); *ESA 2014* LNCS 8737 PDF not inspected here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `main.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/hmr-1408.1461-dord3-npc/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **`|\mathcal{F}| = 13`:** Verified `|\mathcal{F}_1| = 9` (digon `{1,3}`, non-digon `{1,2},{2,3}`), `|\mathcal{F}_2| = 4` (exact match to all 4 non-monotone orderings of pure directed `2`-path `x -> y -> z` with `y != middle`), disjoint, all loopless.
2. **Exhaustive `6! = 720` orderings on `(3, [(0, 1, 2)])`:** Exact `16` valid orderings (`2 * 2^3`), every block contiguous, `B(1)` strictly between `B(0)` and `B(2)`, interleaving trap `(0, 1, 3, 4, 2, 5)` rejected.
3. **Fixed 9-vertex no-instance `H_0` (`V_0={0,1,2}`, `T_0={(0,1,2),(1,0,2)}`):** Confirmed `None` by exact forward-checking DFS (zero reduction assumptions).
4. **`Betweenness -> DORD` exact suite (`13/13`, `7` YES, `6` NO, `N <= 18`):** Covers `m=0`, repeated triple element, reversed triple, duplicate triple, `H_0`, `n=4, m=2/3` YES/NO, `n=5, m=3` YES/NO, `n=6, m=4` YES — exact match with brute-force `Betweenness`, plus completeness construction (ground vertex first) and soundness restriction checked on every YES instance.
5. **Cyclic `(n=5, m=4, N=17)` `Betweenness` NO check:** Exact `5! = 120` permutation check confirms no `Betweenness` solution.

## 3. Line-by-Line Audit of `PROOF.md`

- **L11–30 (Definition of `\mathcal{F}`):** Exact (`|\mathcal{F}_1| = 9`, `|\mathcal{F}_2| = 4`, disjoint, `|\mathcal{F}| = 13`).
- **L42–43 (`\mathsf{NP}` membership):** Exact (`O(N^3)` triple check against fixed 13-pattern `\mathcal{F}`).
- **L45–60 (Reduction from `Betweenness`):** Exact (`|V(H)| = n + 3m`, `|A(H)| = 8m`, loopless, poly-time, repeated-element edge case routed to 9-vertex `H_0`).
- **L64–67 (Structural Observation):** Exact (digons iff `{v, c}` with `c in C(v)`; single arcs form `m` vertex-disjoint pure directed `2`-paths).
- **L75–80 (Completeness):** Exact (`v` placed first in contiguous `B(v)` ensures any `x \prec y \prec z` with `{x, z}` a digon has `x = v, y, z in C(v)`, so `{x, y}` is a digon; `\mathcal{F}_2` preserved by block ordering).
- **L82–96 (Soundness):** Exact (`B(v)` contiguity proved cleanly across `v in {x, z}` and `v not in {x, z}` with `y \prec v` vs `v \prec y`; `\mathcal{F}_2` enforces `b_j` strictly between `a_j, c_j` in `u <_\pi v :\iff u \prec v`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/hmr-1408.1461-dord3-npc/verify.py` -> **exit 0, `PASS`**.  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.

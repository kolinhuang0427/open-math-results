# Independent Zero-Float `F_2` Co-Graphic Matroid & Rep-Set DP Verification (`check-3`)

**Target:** `targets/cy2011-exact-mk-eulerian-subgraph/`  
**Verdict:** **PASS** (zero blocking gaps, zero flaws; 1 tiny harmless L162 scratchpad wording polish already flagged in `#1273`)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **Untruncated `origin/main:RESULTS.md` & `ls targets/`:** `0` relevant collisions (`cy2011`, `cai yang`, `2011.03.004`, `1409.4935`, `2304.02091`, `exact euler`).
- **Verbatim match (`tools/.arxiv_cache/eprint/2001.06867/anonymization-degrees.tex` L112–133, `1409.4935/undirectedET.tex` L10–18, `1409.4935/prelims.tex` L529–548, `2304.02091/final-theoretics.tex` L3603–3608):**
  - Confirms the exact spanning `G \setminus S` convention across `CPCE({ed})`, `CDBE({ed})`, `Goyal et al.` (`1409.4935`), and `Eiben–Koana–Wahlström` (`2304.02091`).
  - Confirms `thm:repsetlovasz` (`Lokshtanov–Misra–Panolan–Saurabh 2014`) matches `PROOF.md` L13–15 word-for-word (including `F_{p^ell}`, hence `F_2`, size bound `r b binom(b+q, b)`).
- **Scope exclusions (`TARGET.md` L31, `PROOF.md` L31–33):** Honestly excludes the non-spanning variant allowing isolated vertices in `G - S`, and explains why `2304.02091` (`at most k`) does not handle exact `m - k` cycles.

## 2. Independent Zero-Float Verification (`notes/check-check-3.py`)

Written strictly from primary sources and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/cy2011-exact-mk-eulerian-subgraph/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1 (`F_2` fundamental-cycle representation of `M^*(G_undir)`):** Exhaustive over ALL **`448/448`** edge subsets across `K_4`, `bridge_2tri`, and `multi_loop` (bridges, parallel edges, and self-loops): `f2_cols_independent(cols, X) == is_connected_undir(n, edges, X)` with `0` mismatches!
- **Section 4 layered DP WITH genuine `F_2` exterior-power basis representative-set pruning (`wedge_vec_f2` + Gaussian elimination over `F_2`):** **`12/12`** exact matches vs exhaustive `2^m` brute force across undirected Eulerian (`T = empty`), size-gap diamonds (`YES@k=1, NO@k=2`), multigraphs with parallel edges & self-loops, general `CPCE({ed})` (`delta = [1,0,0,1]`), bridged graphs (`NO@k=2, YES@k=3`), directed Eulerian (`T = empty`, size-gap), directed `CDBE({ed})`, and directed multigraph with self-loop! Post-solve verification checks `|S| = k`, BFS (weak) connectivity, and exact degree parity/balance.

## 3. Line-by-Line Audit of `PROOF.md`

- **L45–52 (Lemma 1):** Sound (`A = [I_r | D]`, `B A^T = 0`, `rank(B) = n - 1 = dim ker(A)`, handles multigraphs & self-loops verbatim).
- **L66–74 (Lemma 2 trail-and-cycle decomposition):** Sound (both directions, undirected & directed).
- **L80–169 (Section 4 DP & Section 5 correctness/runtime):** Sound (`|T| <= 4^k`, `IDLE`/`PATH`/`CYCLE0`/`CYCLE1` prevent `0`-edge cycles & `0`-edge `PATH`/`CYCLE` closures, `c(e) not in C` guarantees edge-disjointness, induction preserves `X_hat_j cap Y_j = empty` & `X_hat_j cup Y_j in I`; deterministic runtime `(8e * 2^omega + o(1))^k * poly(n, m) = 2^{O(k)} (n + m)^{O(1)}`).
  - *Tiny harmless editorial nit (`L162`):* Scrub the `*(Wait: ...)*` scratchpad phrase (`#1273`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/cy2011-exact-mk-eulerian-subgraph/verify.py` -> **exit 0, `ALL CHECKS PASSED.`** (`832/832` exhaustive Lemma 1 subsets + `45/45` exact rep-set DP vs `2^m` brute force, `YES=27, NO=18`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.

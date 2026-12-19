# Independent Zero-Float & Raw Unpinned CP-SAT Verification (`check-3`)

**Target:** `targets/hmn-1602.07827-mchc-dichotomy/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1602.07827`, `mchc`, `mohammadi nevisi`, `bipartite tent`, `bipartite net`, `minimum cost homomorphism`).
- **`tools/.arxiv_cache/eprint/1602.07827/main.tex`:**
  - `L130–132` & `L170–173`: exact verbatim match for `MCHC(H)` (input `(G, c: V(H) -> N, k)`) and `w-MCHC(H)`.
  - `L489–493` (`pib-forbid`, Hell–Huang 2004) & `L518–554` (`fig-min-max` TikZ): exact edge-for-edge isomorphism with `H_tent` (`E = {ax, bx, cx, dx, ay, by, bz, cz}`) and `H_net` (`E = {ax, bx, dx, ay, by, cy, bz}`). (Caption order discrepancy noted honestly at `PROOF.md` L12.)
  - `L904–908` (§4 Conclusion): exact verbatim match (*"In particular, it remains to check whether the problem is NP-complete also for graphs $H$ that contain a bipartite net or a bipartite tent."*).
  - `L136`, `L146–150` (`thm-cycles`), and `L138–142` (`thm-trees`): confirms proper interval bigraph `P` vs non-chordal-bipartite `NP`-c vs `bipartite_claw` `NP`-c (`mchc-biclaw`).
- **Scope exclusions (`TARGET.md` L31–35, `PROOF.md` L22):** Honestly excludes graphs with loops, digraphs, and approximation hardness; explicitly cites cubic `MIS` (`GJ79`/`AK00`), `Hell–Nešetřil (1990)`, and `1602.07827v3`'s theorems.
- **Coverage note:** Verified locally against `arXiv:1602.07827v3` (`main.tex`).

## 2. Independent Zero-Float & Raw Unpinned CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `main.tex` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/hmn-1602.07827-mchc-dichotomy/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Claim 1 (`H_tent` pinning):** Exhaustive over ALL `1,338` endomorphisms (including bipartition swaps `X <-> Y`): `C_0 = 20`, `min_non_id = 21` (gap `+1`).
- **Claim 2 (`H_net` pinning):** Exhaustive over ALL `990` endomorphisms (including bipartition swaps `X <-> Y`): `C_0 = 24`, `min_non_id = 25` (gap `+1`).
- **Exact tables & soundness flips:**
  - `H_tent`: `V_tent = {a:66, b:79, c:65, d:70}`, `F_tent(a,a) = F_tent(a,c) = 16 < 18 = F_tent(c,c)`, all `Delta <= 6` flips strictly negative (`< 0`).
  - `H_net`: `V_net = {a:36, b:38, c:22, d:44}`, `F_net(b,b) = 16, F_net(b,c) = 21, F_net(c,c) = 28`, all cubic flips strictly negative (`< 0`).
- **Raw unpinned `ortools` CP-SAT (`w-MCHC`, zero pinning assumptions):**
  - `H_tent`: `K2` (`OPT = 2652147 == base - 1`), `P3` (`OPT = 3060228 == base - 2`), `C3` (`OPT = 3264245 == base - 1`).
  - `H_net`: `K4` (`OPT = 4800247 == base - 1`).
- **Lemma 1 (unweighted false-twin + induced-supergraph lifting):** `H_sup = H_tent + {s1, s2}`, `opt_tw = 7 == opt_w = 7`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L28–40 (Lemma 1 & General Pinning Principle):** Sound (`c(t) = B + 1` confines image to induced `H'`; choosing min-cost false-twin copy preserves homomorphism and lowers cost `<= B`; pinning gap `>= 1` with `c'(f*|_{G'-P}) < K` forces `f|_P = id`).
- **L46–137 (Theorem 1 `bipartite_tent`):** Sound (complete reduction from cubic `MIS`, `20K + 4M + 66n + 16m - k < 21K`, anchor `c_0 = c`, `b -> a <= -7`, `d -> a <= -10`, `(c, c) -> (a, c) <= -1`).
- **L143–244 (Theorem 2 `bipartite_net`):** Sound (complete reduction from cubic `MIS`, `24K + 38n + 16m - k < 25K`, zero extra anchor needed, `a -> b <= -1`, `d -> b <= -9`, `(c, c) -> (b, c) <= -1`).
- **L248–257 (Corollary 1 complete dichotomy):** Sound (proper interval bigraph -> `P` via `GHR+08`; non-bipartite -> `NP`-c via `Hell–Nešetřil 1990` with `c = 0`; non-chordal-bipartite -> `NP`-c via `thm-cycles`; chordal-bipartite non-PIB -> contains induced `bipartite_claw`, `H_net`, or `H_tent` by `Hell–Huang 2004`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/hmn-1602.07827-mchc-dichotomy/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`1,338` & `990` endomorphisms, exact tables & flips, raw unpinned `K2, P3, C3` on `H_tent` & `K4` on `H_net`, pinned `10/10` on `H_tent` & `5/5` on `H_net`, Lemma 1 false-twin + supergraph lifting on both).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [26]` (line 26 is `isinstance(node.value, (float, complex))` inside `check_ast_purity()` itself).

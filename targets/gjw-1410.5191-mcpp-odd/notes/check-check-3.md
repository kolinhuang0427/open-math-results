# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/gjw-1410.5191-mcpp-odd/`  
**Verdict:** **PASS** (zero mathematical gaps, zero flaws; 1 tiny non-blocking line-ref nit: `TARGET.md` L2/L13 writes `L1043` instead of `L1041–1042`, matching `PROOF.md` L7)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (only unrelated `gutin-kim-0805.3901-xp-gadget`).
- **`tools/.arxiv_cache/eprint/1410.5191/main.tex` L94–106:** Exact match (`simple mixed graph` = no self-loops, at most one arc or edge between any pair; `strongly connected`; `MCPP` with nonnegative integer weights).
- **`main.tex` L1041–1042:** Exact verbatim match (*"We call a vertex $v$ of $G$ even if the total number of arcs and edges incident to $v$ is even. ... van Bevern et al. ask whether MCPP parameterized by the number of non-even vertices is FPT."*).
- **Scope exclusions (`PROOF.md` L221):** Honestly notes the reduction is non-planar and has max degree `8` (planar / max-degree-`3` `MCPP` parameterized by `k = |S|` remains open).
- **Coverage note:** Verified locally against `arXiv:1410.5191v3` (`main.tex`); *SIDMA* 2016 PDF not inspected here.

## 2. Independent Zero-Float & Z3 Exact Verification (`notes/check-check-3.py`)

Written strictly from `main.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. `notes/check-check-3.py` uses pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

1. **Lemma 3 (literal `\widetilde{G}_{\varphi, k}` construction):** Verified simplicity (zero self-loops, `<= 1` edge/arc per unordered pair), strong connectivity (forward & reverse BFS), exact odd-degree set `S = {s, t} \cup {u_1^{(r)}, u_2^{(r)}}` of size `k`, exact `max deg == 8`, and exact closed-form vertex/arc/edge formulas across `k in {2, 4, 6}` on all `6` suite instances (up to `3-var 8-clause UNSAT`, `|\widetilde{V}| = 7,682, |\widetilde{A}| = 5,215, |\widetilde{E}| = 2,664`).
2. **Lemma 4 (literal Hierholzer single Eulerian closed walk):** For every SAT instance across `k in {2, 4, 6}` (`1v-SAT`, `2v-SAT-unused`, `3v-SAT-mixed`), expanded the Lemma 4 circulation onto `\widetilde{G}_{\varphi, k}`, ran iterative Hierholzer's algorithm, and verified a single closed walk traversing every arc & edge `>= 1` time with length exactly `W_{\varphi, k}`.
3. **Zero-assumption soundness:**
   - Pure-Python MRV circulation backtracking (`notes/check-check-3.py`): verified `k=2` `1v-UNSAT` (`False`, `2.15s`), `1v-SAT` (`True`, `0.09s`), `2v-SAT-unused` (`True`, `0.07s`).
   - Independent exact **Z3 SMT (`Int`/`Bool`, zero floats, zero reduction shortcuts beyond `w > B_k` forcing `z = 1, f+g = 1`)** across **`15/15`** instances (`k = 2, 4, 6` x `{1v-UNSAT, 1v-SAT, 2v-SAT-unused, 2v-UNSAT, 3v-SAT-mixed}`): `100%` exact `sat`/`unsat` match in `0.24s–5.51s` per instance!

## 3. Line-by-Line Audit of `PROOF.md`

- **L36–52 (Lemma 1):** Sound (`H_{ex}` DAG decomposition bounds multiplicities by `|E| + |A| + 1`, `\phi(y_e)` exact).
- **L54–63 (Lemma 2):** Sound (subdivision preserves `S(G)`, strong connectivity, `W_{base}`, and `\Delta_{min}`).
- **L69–139 (Construction & Lemma 3):** Sound (`3m <= 2Q`, `M_k = B_k + 1 >= 4`, repeated variables/literals in a clause get distinct slots, all 13 rows of the degree/parity table exact, size formulas exact, `O((m+k)(n+m+k))` poly-time).
- **L143–172 (Lemma 4 completeness):** Sound (all 3 `DA` cases, extra cost `B_0 + p = B_k`, flow conservation checked at every vertex type).
- **L176–210 (Lemma 5 soundness):** Sound (Step 1 heavy rigidity, Step 2 leaf-padding `>= p`, Step 3 mod-2 `{s, t}`-join forces `J = P` with `z = 2` on `P` and `z = 1` outside `P`, Step 4 `c_j` forces unique `d_{r^*} = 1` and `b_{j, r^*}` forces light outflow `>= 4`, i.e., `\ell_{j, r^*}` true).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/gjw-1410.5191-mcpp-odd/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`12` adversarial + `20` random `3-SAT` instances for `k in {2, 4, 6}` + literal `517`-vertex simple unweighted `1-var UNSAT` soundness check: zero valid walks of length `<= 577`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.

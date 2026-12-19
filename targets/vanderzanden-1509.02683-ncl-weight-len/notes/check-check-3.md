# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/vanderzanden-1509.02683-ncl-weight-len/`  
**Verdict:** **PASS** (with 2 minor non-blocking editorial notes, including 1 inaccurate parenthetical remark at `PROOF.md` L39)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1509.02683/arxiv-versie.tex`)

- **Open problem (`TARGET.md` L17, `PROOF.md` L5 vs `arxiv-versie.tex` L850):** **EXACT verbatim match** (*"We note that hardness is in the strong sense, since the weights of the edges and vertices are polynomial in the input size. However, the problems may become fixed parameter tractable if we include the maximum weight of an edge or vertex as parameter. This is an open problem."*).
- **Theorem 12 (`TARGET.md` L14 vs `arxiv-versie.tex` L825):** **EXACT verbatim match** (`(Unbounded) C2E, C2C and bounded C2E \textsc{Nondeterministic Constraint Logic} are $\W[1]$-hard with respect to $l$.`).
- **Problem definitions (`TARGET.md` L20–23 vs `arxiv-versie.tex` L205–207, L259–265, L822):** Consistent. Note `arxiv-versie.tex` L206 does not explicitly write "nonnegative integer" for weights, and L831 of van der Zanden's own proof uses minimum inflow `0` (`W` has minimum inflow `0`). In our reduction, all edge weights are positive integers in `{1, 2, k-1, k(k-1)}` and all vertex minimum inflows are nonnegative integers in `{0, 2, k-1, k(k-1)}` (with `max_e w(e) = max_v W(v) = k(k-1)`).
- **Quantifier/parameter scope (`PROOF.md` L7, L9, L139):** Matches "include the maximum weight of an edge or vertex as parameter" = `l + W_max` (analogous to `l + \Delta` in Table 1 / L862). Also holds separately for `l + max_e w(e)` and `l + max_v W(v)`. `PROOF.md` honestly notes it does not settle fixed constant `W_max` independent of `l`.
- **Coverage note:** Local source verified against `arXiv:1509.02683v1` (`arxiv-versie.tex`); the LIPIcs proceedings PDF itself was not inspected here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `arxiv-versie.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `divs: []`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-ncl-weight-len/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **Exhaustive 4-vertex scaled latch (`k = 3..10`, `M = C(k,2)`):** Enumerated all `2^6 = 64` orientations of `(L, e1, e2, a, e3, e4)`. For every `k = 3..10`, exactly `10/64` orientations satisfy `{LA, LT, LB, LE}` inflows; from both `C1` and `C2`, the **only** legal single-edge flip is `L`; exact BFS confirms shortest toggle `C1 -> C2` has length `7` (`L`, `e2`, `a`, `e4`, `e3`, `e1`, `L`).
2. **Simplicity, weights, exact counts, and completeness simulation (`C2E`, `bC2E`, `C2C`):** Verified `K_3`, `K_4-e+iso (k=3)`, `K_4`, `K_5-e (k=4)`, `K_5`, `K_6`: simple graphs, `|V|=3+n+m`/`6+n+m`, `|E|=1+n+3m`/`6+n+3m`, `max_e w(e) = max_v W(v) = k(k-1)`, `l = (3k^2-k+2)/2`, `l' = 2l+5 = 3k^2-k+7`, every intermediate inflow legal, `bC2E` flips each edge at most once, C2C ends identically at `C_2`.
3. **Exhaustive `C^*` soundness (`e^* = 1`, `d_H(C_1, C^*) <= l`):** Verified exact counts match `k`-clique existence on `empty3 (m=0, k=3)` (`0`), `P_3` (`0`), `K_3` (`1`), `K_{1,3}` (`0`), `C_4` (`0`), `K_3+iso` (`1`), `C_5` (`0`), `K_4-e (k=4)` (`0`), `K_{2,3} (k=3)` (`0`).
4. **Exact unpruned BFS on C2E:** `empty3` (`visited=1, hit=None`), `P_3` (`visited=29, hit=None`), `K_3` (`visited=199, hit=13=l`), `K_{1,3}` (`visited=169, hit=None`).
5. **Exact unpruned / meet-in-the-middle BFS on C2C** (exact by move reversibility): `empty3` (`visited=1, hit=None`), `P_3` (`visited=29, hit=None`), `K_3` (`|F|=202, |B|=204, hit=31=l'`).

## 3. Line-by-Line Audit of `PROOF.md`

- **L15 (`k >= 3`), L21–L37 (C2E/bC2E construction):** Sound. All vertices/edges distinct (no self-loops or parallel edges for simple `G`), edge weights positive integers, vertex weights nonnegative integers, `W_max = k(k-1)`, `l = (3k^2-k+2)/2`, `l + W_max = (5/2)k^2 - (3/2)k + 1`. (Edge cases `k <= 2` or `k > n` are poly-time solvable trivial instances; `m = 0` and isolated vertices work cleanly.)
- **L41–L50 (`C_1` validity):** Exact.
- **L52–L61 (Completeness):** Exact; Phase 1 `C(k,2)` + Phase 2 `k(k-1)` + Phase 3 `k` + Phase 4 `1` = `l`, distinct edges, every intermediate inflow >= minimum. Works for both `at most l` and `exactly l`.
- **L63–L88 (Soundness):** Exact. Sets `{e^*}`, `A`, `D`, `F` partition `E(G')` (for simple `G`), so `d_H(C_1, C^*) = 1 + |A| + |D| + |F| <= l`. Inequalities (2)–(4) hold without gaps (including `(u, e) in D` with `u not in A` ruled out at equality); `D subseteq {(u, e) : e in F, u in e}` of size `2|F|` forces equality, so `A` is a `k`-clique.
- **L92–L106 (C2C construction):** Exact. Latch on `{LA, LT, LB, LE}` is `K_4 - {LA, LE}` (simple, 5 edges), `M = C(k,2) >= 3` integer, `|V|=6+n+m`, `|E|=6+n+3m`, `W_max = 2M = k(k-1)`, `l' = 2l+5 = 3k^2-k+7`, both `C_1` and `C_2` satisfy all inflows.
- **L108–L116 (C2C completeness):** Exact; `\sigma` (`l`) + `(e2, a, e4, e3, e1)` (`5`) + `\sigma^rev` (`l`) = `2l+5`, every step legal (`LA` drops `4M->2M`, `LB` `4M->3M->2M`, `LE` `M->2M->M`, `LT` `2M->3M->4M->2M`, `LA` `2M->4M->2M`).
- **L118–L125 (C2C soundness):** Exact. All 5 edges in `\Lambda` are blocked when `\Lambda` is in `C_1` and `L = (L_A -> T)` (`in(LT)=0<2M`, `in(LA)=0<2M`, `in(LB)=M<2M`, `in(LE)=0<M`). At `t_0 = t_first - 1`, `\Lambda` is in `C_1`, so `L` must be `(T -> L_A)`, giving `|X| >= l`. Disjointness of `[1, t_0]` and `[t_0+1, N]` and of `X` and `\Lambda` yields `2l+5 >= N >= |X| + (|X|+5) >= 2l+5`, forcing `|X|=l` and hence a `k`-clique.

### Minor Non-Blocking Editorial Notes (for author/auditor awareness)
1. **`PROOF.md` L39 (inaccurate parenthetical remark, not used in proof):** *"attach a single dummy edge of weight $1$ pointing into `S` and set $W(S) = 1$, and similarly for `sink`, without changing $W_{\max}$, $l$, or any legal move."* Attaching a single dummy edge `(d_S -> S)` leaves the new vertex `d_S` with `in(d_S) = 0` (so `W(d_S) = 0`, failing the goal of strictly positive inflows on all vertices) and adds a reversible move (`d_S -> S` whenever `in(S) >= 1`). Note `W(v) = 0` is already permitted in the primary source (`arxiv-versie.tex` L831). To genuinely make all inflows `>= 1` while keeping `W_max = k(k-1)`, one would instead attach a locked triangle `x -> y (wt 2), y -> z (wt 2), z -> x (wt 1)` with `W(x)=1, W(y)=W(z)=2` and edge `x -> S (wt 1)` (verified in `check-check-3.py`).
2. **`PROOF.md` L86 (tiny phrasing precision):** *"both endpoints of every $e \in F$ belong to $D$, and hence to $A$"* means both pairs `(u, e)` and `(v, e)` belong to `D`, and hence both endpoints `u, v` belong to `A`.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-ncl-weight-len/verify.py` -> **exit 0, `PASS (all C2E/bC2E/C2C reduction invariants, latch checks, NO-cases, and exact BFS passed)`**.  
AST check on `verify.py`: `floats: []`, `divs: []`, `float/Decimal: []`.

# Gate 1 Independent Check — `sun-1803.00284-strong-subgraph-kconn-npc`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; 4 minor optional nits, non-blocking)
- **Checked at:** `2026-12-23T00:13:51Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary sources (extracted from `tools/.arxiv_cache/eprint/`):**
  - `1803.00284v1` (`1803.00284.src`): Section `Open Problems` (`\label{sec:openq}`, `L1000`) matches `TARGET.md` L28 verbatim:
    `We conjecture that it is NP-complete to decide for fixed integers $k\ge 2$ and $\ell\ge 2$ and a given digraph $D$ whether $\kappa_k(D)\ge \ell$.`
  - Section 1 (`L202–204`) matches `TARGET.md` L30 verbatim; definitions (`L147–157`) match `TARGET.md` L34–37 verbatim; `L353` confirms simple digraphs (no parallel arcs).
  - `1808.02740v1` (`1808.02740.src`): Conjecture `\ref{conj1}` (`L272–275`) confirms the conjecture restated open.
- **CrossRef DOIs:**
  - `10.1002/jgt.22437`: *Journal of Graph Theory* `92(1):5-18`, issued `2018-11-28`, authors `['Sun', 'Gutin', 'Yeo', 'Zhang']`, `cites=17` — match.
  - `10.1142/S0219265921420044`: *Journal of Interconnection Networks* `21(04)`, issued `2021-06-12`, authors `['Sun', 'Gutin']`, `cites=2` — match.
- **`isitsolved_watch.py query --no-fail` (incl. closing `scout-3`'s `"Gutin"` residual):** `1803.00284` (`0`), `1808.02740` (`0`), `Sun` (`0` relevant), `Gutin` (`0` relevant: 3 unrelated outclaims + 1 report), `Yeo` (`0` relevant), `Zhang` (`0` relevant), `strong subgraph` (`0` relevant).
- **`CHARTER.md` L15/L48 compliance:** Full statement settled: proves deciding `κ_k(D) ≥ ℓ` is `NP`-complete for **all** fixed integers `k ≥ 2` and `ℓ ≥ 2` on simple digraphs (and holds even if parallel arcs are allowed or arc-disjointness is omitted).

## 2. Proof Audit (`PROOF.md`)
- **§1 (`NP` membership):** Airtight (`C(n, k) = O(n^k)` `k`-subsets for fixed `k`, `ℓ` strong subdigraphs checked via BFS and disjointness).
- **§2 (Reduction from `Directed 2-Linkage`):** Airtight. `W` (`ℓ-2`), `Z` (`m = k + 2 + (ℓ-2)^2`), `{x, y}`, 4 arc families producing strictly simple `D'` with `|V(D')| = |V(D_0)| + k + (ℓ-2)^2 + ℓ + 2` (so `≥ k + (ℓ-2)^2 + ℓ + 6 > max(k, ℓ+1)` for `|V(D_0)| ≥ 4`).
- **§3 Soundness (`⇐`):** Airtight. `S_0 = {x, y, z_1, ..., z_{k-2}}` (`m > k - 2`); exact neighborhoods `N^-(x)={t_1,s_2}∪W`, `N^+(x)={s_1,s_2}∪W`, `N^-(y)={t_1,t_2}∪W`, `N^+(y)={t_1,s_2}∪W`, `N^-(z)={t_1,t_2}∪W` all have size `ℓ` and miss `S_0`; forces `s_1,t_1∈V(H_1)`, `s_2,t_2∈V(H_2)`, `w_r∈V(H_r)`; unique in-neighbor `t_1` for `{x,y}∪Z` in `H_1`, unique in-neighbor `t_2` for `{y}∪Z` in `H_2`, unique in/out-neighbor `s_2` for `x` in `H_2`; shortest simple paths `P_1, P_2` avoid `{x,y}∪Z∪W`, avoid family-2 arcs, and are vertex-disjoint since `S_0 ∩ V(D_0) = ∅`.
- **§3 Completeness (`⇒`):** Airtight. `|Z \ S| ≥ 2 + (ℓ-2)^2 ≥ 2 + (ℓ-2)(ℓ-3)` supplies pairwise distinct `a_1, a_2, z_{r,t} ∈ Z \ S`; every arc listed lies in `A(D')` with no self-loops; `a_1, a_2` omitted when unused so `H_1, H_2` stay strong; every `H_i` (`1 ≤ i ≤ ℓ`) is strongly connected (explicit cycles through `C_1`, `C_2`, or `w_r`); external sets `V(H_i) \ S` are pairwise disjoint; pairwise arc-disjointness checked for `(H_1, H_2)`, `(H_b, H_r)`, and `(H_r, H_{r'})` (including `w_r, w_{r'} ∈ S`, using ordered-pair indices `z_{r,t}`).

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_sun_1803.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_SUN_1803_PASS subsets_verified=2426` (exhaustive completeness over all `C(|V|, k)` subsets for 2 YES-instances across `(2,2)..(4,3)`, plus exact neighborhoods and full brute-force partition soundness checks on 2 NO-instances across `(2,2),(3,2),(2,3)`).
- **Author `verify.py` (read & run only after clean-room PASS):**
  - External AST check: `IMPORTS: ['import itertools']`, `BAD: [('binop', 31, 'Pow')]` (exact integer square `(ell - 2) ** 2` at L31; zero floats/complex/`Div`/`Mod`/`FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/sun-1803.00284-strong-subgraph-kconn-npc/verify.py`): exit `0`, printed:
    - `Suite 1 PASS (completeness: 4507 k-subsets exhaustively verified across 3 YES-instances and (k,ell) in (2,2)..(4,3))`
    - `Suite 2 PASS (soundness: 12 NO-instance (k,ell) checks verified exact neighborhoods, unique in-neighbors, and 2-linkage obstruction)`
    - `Suite 3 PASS (brute-force verified kappa_{S0}(D') < 2 over ALL maximal vertex partitions on cross4 for k=2,3)`
    - `ALL SUITES PASS`
  - No `__pycache__/` or stray `.src` files in `targets/sun-1803.00284-strong-subgraph-kconn-npc/`.

## 4. Optional Minor Nits (Non-Blocking)
1. `PROOF.md` L148: heading says `"Unordered vs. parallel arcs"` (should be `"Simple vs. parallel arcs"`).
2. `verify.py` L31: `(ell - 2) ** 2` triggers `Pow` (exact int, harmless; `(ell - 2) * (ell - 2)` keeps AST `Pow`-free).
3. `verify.py` L314–321: comments say `"up to 4000 stratified subsets"` and `"min4 (4,3) |V|=13 => C(13,4)=715"`, while code actually checks all `all_S` and `|V|=14 => C(14,4)=1001`.
4. `TARGET.md` L50: states undirected `κ_k(G) ≥ ℓ` is in `P` for fixed `k, ℓ` by Li–Li 2014, while `1803.00284` `L1001` describes it as open (non-claim, does not affect the directed theorem).

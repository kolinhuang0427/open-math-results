# Blind Adversarial Audit: `bodlaender-dmtcs256-domino-tw-linear`

- **Verdict:** **`PASS`** (0 blocking defects in the mathematical proof; 11 minor non-blocking nits/precision items recorded below, including 3 recommended before publication)
- **Auditor:** `n2-audit-4` (temporary Neon blind auditor; board `#1531`)
- **Timestamp (UTC):** `2026-12-29T00:36:51Z`
- **Target:** `targets/bodlaender-dmtcs256-domino-tw-linear/` (owner: `scout-4`)
- **Blindness note:** None of the prior check/watch notes in `notes/` were read prior to forming this audit or verdict. All primary-source checks, proof-step checks, `verify.py` inspection, and clean-room sanity checks were performed independently from scratch.
- **Label (per `CHARTER.md`):** Written proof, internally audited (with exact-integer sanity script + independent clean-room verification; not formalized in Lean 4, not externally peer-reviewed).

---

## 1. Audited Artifact SHA-256 Hashes

```text
af319e40252644797b4db781bed6c1db51329492660daff101fa7b6c699b959a  targets/bodlaender-dmtcs256-domino-tw-linear/TARGET.md
4116026fc74f4b855ec55a7298d2bcfc86e13b833883bf0da49cd80147469004  targets/bodlaender-dmtcs256-domino-tw-linear/PROOF.md
a15ba2d2cfce11880b8fc1f0d9ebc576d4e7cab4a89cef8b7ef55adf676b366e  targets/bodlaender-dmtcs256-domino-tw-linear/verify.py
```

Primary/reference PDFs fetched independently to verify provenance and verbatim statements:

```text
f562c2395d5915fce713ebc20aba4f4924949029fd8c41e91916ef59b7c5660a  bodlaender1999.pdf (https://dmtcs.episciences.org/256/pdf, 135,998 bytes, 10 pages)
7d4dba82a8141931153f71b65f45ae606877d0e1de846355b9bb1404be4e811e  dkkw26.pdf (https://arxiv.org/pdf/2604.05690v1, 539,660 bytes, 26 pages)
```

Both PDF byte counts and SHA-256 hashes match `TARGET.md` exactly.

---

## 2. Verbatim Primary Source & Prior-Art Check

- **Primary source (`bodlaender1999.pdf`, DMTCS Vol. 3 (1999), pp. 141–150):**
  - Visually inspected rendered page images of PDF pp. 1–2 and p. 8 (published pp. 141–142, 148).
  - Bibliographic metadata verified: received August 11, 1998; revised May 14, 1999; accepted May 27, 1999; p. 150 is blank.
  - Both quoted paragraphs in `TARGET.md` ll. 31–33 (and paragraph 1 in `PROOF.md` l. 13) match published p. 148 (Section 5, *Final remarks*) **verbatim**, including the ASCII hyphen `-` in paragraph 1 and the printed `O(k^2 d)` typo in paragraph 2.
  - Definitions of tree decomposition, width (`max_i |X_i| - 1`), domino tree decomposition (`|{i : v in X_i}| <= 2`), and domino treewidth match p. 142.
  - Bodlaender's upper bound `(9k + 7)d(d + 1) - 1` (p. 141, Thm. 3.1 / Cor. 3.2) and lower bound `(1/12)dk - 2` (Lemma 4.3, pp. 147–148) are confirmed (note Bodlaender's abstract/§1 print `(1/12)kd - 1` while Lemma 4.3 proves `(1/12)dk - 2`).
- **Extremal-bound & recent-citer spot check:**
  - Read all 26 pages of `arXiv:2604.05690v1` (Distel–Kaul–Kaul–Wood, Apr. 2026): confirms Thm. 2 (`tpw(G) <= (k+1)(8d-3)`), eq. (1) (`dtw(G) <= tpw(G)(d+1) - 1`), eq. (2) (`dtw(G) <= (k+1)(d+1)(8d-3) - 1`), and Thms. 4/17/19 (`dtw(G) = Omega(k d^2)` for `k >= 2`). `arXiv:2604.05690v1` is purely combinatorial and makes no algorithmic runtime claims.
  - Checked abstracts/relevant sections of recent arXiv citers `2612.16985v1` (still calls Bodlaender 1999 Cor. 3.2 in FPT time), `2605.27780`, `2601.04040`, `2509.01140`, and `2502.11674v1`: none give a linear-time `O(kd^2)`-width domino tree-decomposition algorithm.
  - Confirmed `[Bod96]` runtime `2^{O(k^3)} n` (exact width `<= k`) and `[Kor21]` (`arXiv:2104.07463`) runtime `2^{O(k)} n` (width `<= 2k + 1`).

---

## 3. Step-by-Step Mathematical Audit of `PROOF.md`

Every theorem, lemma, invariant, edge case, and complexity bound in `PROOF.md` was checked independently:

- **Theorem 1 & Width Bound (ll. 17–21, 176):**
  - For all integers `k, d >= 1`, setting `K = k + 1 >= 2`:
    `(9k + 7)d - (k + 1)(8d - 3) = (k - 1)d + 3k + 3 >= 6 > 0`,
    so `W(k, d) = (k + 1)(8d - 3)(d + 1) - 1` is strictly smaller than Bodlaender's `(9k + 7)d(d + 1) - 1` for every `k, d >= 1` (and matches `arXiv:2604.05690v1` eq. (2)).
  - Edge cases: `n = 0` returns empty decomposition; `k = 0` or `d = 0` implies `E = empty` for simple graphs `G`, and chaining singleton bags `{v}` yields a valid domino TD of width `0` and spread `1` in `O(n)` time.
- **Corollary 2 (ll. 23–25):**
  - `[Bod96]` produces width `<= k` and `|V(T_0)| <= n` in `2^{O(k^3)} n` time (even if `O(n)` bags were returned, redundant-bag contraction takes `O(k m_T)` time). Combined with Theorem 1: `2^{O(k^3)} n + O(n d log((k + 1)d))`, which is `O(n)` for fixed `k` and `d`.
  - `[Kor21]` produces width `<= 2k + 1` in `2^{O(k)} n` time; contracting edges `st` with `X_s subseteq X_t` reduces bag count to `<= n` in `O(k m_T) = 2^{O(k)} n` time (or Theorem 1's `m_T` parenthetical applies directly, as output bags of `P` are nonempty and disjoint so `|V(P)| <= n` still holds). With `K' = 2k + 2`, width is `<= (2k + 2)(8d - 3)(d + 1) - 1`.
- **Lemma 1 (ll. 48–59):** Sound. Binarization replaces each node `u` of out-degree `c >= 3` by a chain of `c - 1` copies of `X_u`, preserving bag sizes, edge coverage, and subtree connectedness, with `N <= max(1, 2m_T - 2) <= 2n` (see minor nit M5 on the parenthetical justification). DFS `tin`/`tout`/`depth` satisfy the ancestor characterization and `[BFC00]` `+-1`-RMQ gives `O(N)` preprocessing and `O(1)` deterministic LCA queries on a `Theta(log n)`-bit word-RAM (including `N = 1`, where `b = 1`).
- **Lemma 2 (ll. 61–73):** Sound. Euler-walk RMQ partitioning proves `cl(A) = A union {LCA_T(a_i, a_{i+1})}` and `|cl(A)| <= 2|A| - 1`; pairwise-LCA closure holds by `LCA_T(u, v) = LCA_T(A_u union A_v) = LCA_T(a_min, a_max) in cl(A)` (see minor nit M6 on exposition); containment in connected `C`, virtual-tree ancestor-stack construction in `O(|A| log |A|)`, and the two-neighbor property `|N_T(C') cap Y| <= 2` (checked including `p_2` strict descendant of `y_1` since `p_2 not in Y`, and `p_1 = p_2`) are all valid.
- **Lemma 3 (ll. 75–89):** Sound. Both directions of `key_Y(u) = key_Y(v) <=> same component of C \ Y` hold for all `u, v in C \ Y`. In the interval sweep, all child nodes `c_b` are distinct (hence push `tin` coordinates are distinct and `>= 2`), pops (`tp = 0`) precede pushes (`tp = 1`) at equal coordinates, and deeper nested intervals pop first (`-depth[y_2] < -depth[y_1]`), yielding `<= 4|Y| + 1` intervals in `O(|Y| log |Y|)` time and `O(log |Y|)` binary-search lookup. Every component of `C \ Y` is hit by `R_cand` (`|R_cand| <= 3|Y|`).
- **Lemma 4 (ll. 91–100):** Sound. Reverse-`tin` order is a valid bottom-up order on `V_S`. Since `|S| > 2K`, `|X_nodes| >= 1`; disjoint zeroed weights give `(2K + 1)|X_nodes| <= |S| <= 4Kd < 2d(2K + 1)`, so `|X_nodes| <= 2d - 1`. Closure gives `Y_nodes = cl(X_nodes) subseteq V_S subseteq C` with `|Y_nodes| <= 4d - 3`. For every component `C'` of `C \ Y_nodes`, `u_0 = LCA_T(A cap C')` lies in `C' cap V_S` and receives full weight from all `a in A cap C'`, giving count `<= 2K`.
- **Lemma 5 (ll. 102–112):** Sound. Vertex cover, edge cover, spread `<= 2` (each `w in B_y` lies only in `B'_y` and possibly `B'_{parent_P(y)}`), bag size `<= (d + 1)|B_x| <= W(d + 1)`, and `O(|V(P)| + n + |E|)` time via stamp deduplication all hold (with `parent_P[root] = -1` never matching `x >= 0`).
- **Algorithm `BUILD` & Invariants (I1)–(I3) (§§4–5, ll. 118–176):** Sound.
  - Checked subtle point: *other* triples on the stack remain unaffected by an iteration because every deleted node lies in `C` and every placed vertex lies in `V_C` (if unplaced `v in X_t` with `t in C`, (I1) forces `T_v subseteq C` so `rep[v] in C`), and no edge joins `V_C` to unplaced vertices outside `V_C`.
  - Checked subtle point: in Case 3 Step 5, `{z in N_T(y) : y in Y_nodes, not deleted[z]}` (after marking `Y_nodes` deleted) equals `R_cand = {z in N_T(y) : y in Y_nodes, z in C \ Y_nodes}` exactly, because `Y_nodes subseteq C` and every neighbor of `C` outside `C` is already in `D`.
  - Checked subtle point: `r_C` need not be the minimum-depth node of `C` (e.g., an upper component `C_top` above `Y_nodes` gets `parent_T(y_0)` as `r_C`), and `C` need not contain the root of `T` (so `(-1, 0)` keys are only queried on nodes provably inside `C \ Y_nodes`, never leaking outside `C`).
  - Checked subtle point: Case 3 `|S_{C'}| <= 4Kd` bound holds because `B_x subseteq S union Y` splits cleanly into `S \ Y` (connectedness of `T_u` puts `rep[u] in C'`, `<= 2K` vertices) and `Y` (path in `T_u cap C` exits `C'` through `N_T(C') cap Y_nodes`, `<= 2K` vertices), totaling `<= 4K` vertices of `B_x` adjacent to `V_{C'}`.
  - Checked subtle point: `par_P[x_id]` is always `-1` or `< x_id`, so the pre-linking graph is an acyclic rooted forest, and every edge between `B_x` and earlier bags goes to `B_{parent_bag}` by (I3).
- **Running-Time Analysis (§6, ll. 180–202):** Sound. No `O(n)` or `O(N)` allocation occurs inside `BUILD` in `PROOF.md`'s algorithm. At most `N <= 2n` Case 1 calls, `<= n` Case 2+3 calls, and `<= floor(n / (2K + 1))` Case 3 calls (since the sets `S` across Case 3 calls are pairwise disjoint of size `>= 2K + 1`). Summing `O((K + d)n)` (preprocessing + Case 1 + Case 2 + post-processing) and `(n / (2K + 1)) * O(Kd log(Kd)) + O(nd(1 + log d)) = O(nd log(Kd))` (Case 3) gives `O(n(k + 1 + d log((k + 1)d)))` deterministic worst-case word-RAM time. (Note: the bound is in fact slightly conservative in `d`, since `sum_{Case 3} |S| <= n` and `|E| <= kn` give `O(n(k + 1) log((k + 1)d))`.)

---

## 4. Blocking Defects

**None.** No gap or counterexample was found in the statements, lemmas, invariants, algorithm, or asymptotic bounds of `PROOF.md`.

---

## 5. Minor Non-Blocking Nits

### Recommended to polish before external publication
1. **M1 (`PROOF.md` l. 209 — stale description of `verify.py`):** Claims `verify.py` checks `DKKW26 outerplanar graphs $H_{d, m}$, disconnected/edge-case instances, and $80$ deterministic partial $k$-trees`. In the actual `verify.py`, DKKW26 `H_{d, m}` graphs are **absent**, and it runs **`120`** partial `k`-trees (not `80`). (`TARGET.md` l. 75 is accurate.)
2. **M2 (`verify.py` ll. 460–462 & ll. 876–887 — dead `O(N)` allocation inside Case 3 and untested Case 3 scaling):** Line 460 allocates `vs_pos = [-1 for _ in range(N)]` inside Case 3 and populates it on ll. 461–462, but `vs_pos` is **never read** anywhere (the stack indexes `VS` directly). Consequently, even with `strict_bfs_check=False`, `verify.py` runs in `Theta(n^2)` wall-clock time on graphs with `Theta(n)` Case 3 calls (measured on spider chains below: `60.1 ms` -> `225.6 ms` -> `837.1 ms` -> `3168.2 ms` for `n = 1480 -> 2960 -> 5920 -> 11840`, `c3 = 120 -> 960`). Meanwhile `work_ops` stays flat at `7.62 * n` because it omits `vs_pos`, sorting, binary search, and LCA, and `verify.py`'s grid/king-grid linearity checks (`3 x L` and `4 x L`) all execute **`c3 == 0`** Case 3 calls. Note this does **not** affect `PROOF.md` (which does not allocate `vs_pos`), and our clean-room implementation without `vs_pos` confirms exact linear scaling.
3. **M3 (`TARGET.md` l. 39 — `[BE97]` vs `[DO95]` width-bound slip):** Line 39 writes `Bodlaender–Engelfriet 1997 achieves linear time only for the larger O(k^2 d^3) width bound`, contradicting `TARGET.md` l. 54 and Bodlaender 1999 p. 141: `[BE97]` gives an **exponential** width bound in `k` and `d`, whereas `max(600 k^2 d^3, 5400 d^3)` is Ding–Oporowski `[DO95]` (whose running time Bodlaender 1999 p. 148 calls unknown).

### Smaller exposition & harness nits
4. **M4 (`PROOF.md` l. 124 — missing `y_stamp` in global-state list):** Section 4.1 lists `seen`, `wt`, `wt_stamp`, `vs_stamp`, omitting `y_stamp` used to deduplicate `Y_nodes` in Case 3 Step 3. Trivially resolved by listing `y_stamp[0..N-1]` or reusing `vs_stamp` with a fresh epoch (verified in clean-room code).
5. **M5 (`PROOF.md` l. 56 — slightly loose parenthetical inequality):** For `m_T >= 2`, the bound `sum_u max(0, deg^+(u) - 2) <= m_T - 2` is true, but the argument is cleaner as: if some `u` has `deg^+(u) >= 3`, the sum is at most `(sum_u deg^+(u)) - 2 = m_T - 3 <= m_T - 2`; otherwise it is `0 <= m_T - 2`.
6. **M6 (`PROOF.md` l. 70 — unused variables in closure proof):** Introduces `a_i, a_j in A` in the subtrees of `u, v` without referencing them again, and writes `a_min, a_max` without explicitly defining them as the min/max-`tin` elements of `{a in A : a below u or v}`. The conclusion `LCA_T(u, v) = LCA_T(a_min, a_max) in cl(A)` is completely correct.
7. **M7 (`PROOF.md` l. 175 — tree-partition width convention):** Writes "tree-partition of `G` of width at most `K(8d - 3) - 1`", whereas standard convention (Seese 1985, Wood 2009, `DKKW26`) defines tree-partition width as `max_x |B_x|` (no `- 1`). Does not affect Lemma 5 (which takes `|B_x| <= W` directly) or the domino TD width `(k + 1)(8d - 3)(d + 1) - 1`.
8. **M8 (`PROOF.md` ll. 27, 33, 161/169, 191–197 — minor notation/citation polish):**
   - Line 27 cites `arXiv:2604.05690v1` eq. (1) and calls the map `NewMakeDomino` (unnamed in `DKKW26` pp. 4–5); the resulting width `(k + 1)(8d - 3)(d + 1) - 1` also matches `DKKW26` eq. (2).
   - Line 33 says `MAKEDEC` runs in `O(n^2)` (or `O(n log n)`); strictly, `MAKEDEC` is `O(n^2)` (Cor. 3.2) while §5 remarks a *modified* version gives `O(n log n)` with somewhat larger `O(kd^2)` width.
   - Lines 161 and 169 write "bag `B_{uv} in V(T)`" (clashing with tree-partition bags `B_x`); better written as "node `t_{uv} in V(T)`".
   - Lines 191–197 write `O(log d)` / `O(d log d)` with the implicit convention `log 1 -> 1` when `d = 1` (the final formula `O(n(k + 1 + d log((k + 1)d)))` has `(k + 1)d >= 2` for `k, d >= 1`, so `log_2((k + 1)d) >= 1`; at `d = 0`, `0 log 0 = 0` is implicit).
   - Theorem 1's arbitrary-`m_T` parenthetical implicitly assumes `Theta(log(n + m_T))`-bit words if `m_T` is super-polynomial in `n` (or redundant-bag contraction first).
   - Dynamic arrays in §4.1 give deterministic worst-case *total* time via doubling (and all lengths are statically bounded by `n`, `K(8d - 3)`, or `4Kd`, so fixed preallocation also works).
   - Preservation of (I1)–(I3) for *remaining* (unpopped) stack entries is left implicit in §5 (verified valid in §3 above).
9. **M9 (`TARGET.md` l. 58 & `PROOF.md` l. 209 — "zero hash tables"):** True of the core algorithm (`BUILD` and `NewMakeDomino`) in `verify.py`, though `verify.py`'s input/output assertion harnesses use Python `set()` at ll. 181, 208, 702, 714.
10. **M10 (`verify.py` ll. 238 vs 247, 553, 568, 734–735 — harness details):**
    - `verify_td_input` (asserting `m >= 1`) executes before `if n == 0:` (l. 247), so `(n=0, bags0=[])` raises `AssertionError` while `(n=0, bags0=[[]])` returns cleanly; `main()` does not invoke `n = 0`, `(k >= 1, d = 0)`, or `(k = 0, d >= 1)`.
    - Line 553 creates unused `old_nodes_c`.
    - Line 568 guards `if bfs_c[rs] != -1:` rather than `assert bfs_c[rs] != -1` (though `comp_rep[cid] != -1` is asserted at l. 633 for neighbors).
    - `make_grid(..., king=True)` (ll. 734–735) adds only one diagonal `(r, c)-(r + 1, c + 1)` (triangular grid), not both diagonals of a king's graph.
    - `mergesort_by_key` and `bisect_right_int` call `int_half` (`O(log x)` using only `+`, `-`, `*` due to the AST whitelist banning `//` and `>>`), and binary-lifting LCA is used as a documented stand-in for `[BFC00]`.
11. **M11 (`TARGET.md` l. 47 vs `verify.py` l. 939 — `strict_improvement_over_bod99`):** `verify.py` only checks `1 <= k, d <= 9`; the algebraic proof for *all* `k, d >= 1` is immediate (see §3 above) and worth noting.

---

## 6. Verification Command, Verbatim Output & Exit Code

Command:
```bash
.venv/bin/python -B -W error -u targets/bodlaender-dmtcs256-domino-tw-linear/verify.py
```

Exit code: **`0`**

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=9051
GRIDS_3XL_LINEAR_OK samples=[(15, 104, 7), (30, 229, 7), (60, 479, 7), (120, 979, 7), (240, 1979, 7), (480, 3979, 7)]
STAR_TREE_OK n=530 k=1 d=17 cases=(774, 124, 4) max3=(31, 3, 3, 4) maxD=32
BOD43_OK stats=[(2, 4, 33, 16), (4, 5, 202, 40), (6, 5, 291, 51)]
EDGE_CASES_OK count=6
PARTIAL_KTREES_OK trials=120 total_case3=136 max_X=2 max_Y=3
WIDTH_BOUND_OK checked=81 strict_improvement_over_bod99=True
ALL_CHECKS_PASSED
```

---

## 7. Independent Clean-Room Sanity Checks

An independent script was written from scratch directly from `PROOF.md` (with no dead `vs_pos` allocation, reusing `vs_stamp` for `Y_nodes`, implementing **true** Bender–Farach-Colton `+-1`-RMQ LCA with padded final block and `lg` lookup table, counting every elementary operation including preprocessing/LCA/mergesort/bisect/allocations, and verifying invariants (I1)–(I3) on every stack entry at every iteration via independent BFS). All checks passed:

1. **True `[BFC00]` `+-1`-RMQ LCA:** Exact match against brute-force LCA on all vertex pairs across 75 random binary trees covering block-boundary sizes `N in {1, 2, 3, 4, 5, 7, 8, 15, 16, 17, 31, 32, 33, 60, 100}`.
2. **Edge cases:** `n = 0` (`bags0 = []`), `n = 1` (`(k, d) = (0, 0)` and `(5, 3)`), `(n = 10, k = 0, d = 5)`, `(n = 10, k = 3, d = 0)`, matching `d = 1` (`n = 20`), cycle `C_100` (`k = 2, d = 2`), star `T_0` with empty root splitting into 6 disconnected components (`forest_roots = 6`).
3. **Full king grids (both diagonals):** `(H, L) in {(2, 10), (3, 15), (4, 20), (5, 25)}`.
4. **DKKW26 outerplanar graphs `G_{d, depth}` (`tw <= 2`):** `(2, 1..4)`, `(3, 1..3)`, `(4, 2)` (up to `n = 107, d = 10, c3 = 5`); all outputs valid and well within `(k + 1)(8d - 3)(d + 1)`.
5. **Adversarial random partial `k`-trees (300 trials):** `k in [1, 5]`, `n in [k + 2, 120]`, `d_cap in [1, 18]`, redundant/empty bag rate up to `50%`, adversarial `rep[v]` choices (`first`, `last`, `random`), with full (I1)–(I3) verification at **every** iteration (`c3 = 427`, `non_root_rC = 14`, `non_root_C_top_hit = 228`, `merged_intervals = 336`, `adj_Y_pair = 30`, `max_X = 3`, `max_Y = 4`).
6. **Exact maximal LCA-closure (`|Y| = 2|X| - 1`):** Forced `max_X = 8, max_Y = 15, adj_Y_pair = 28` on a balanced-binary-tree TD (`n = 161, k = 1, d = 80`); passed both clean-room full-invariant check and `verify.py` (`strict_bfs_check=True`).
7. **True all-op linear scaling with `Theta(n)` Case 3 calls (spider chains, `k = 1, d = 13`):**
   ```text
   (n=740,   c3=60,   ops/n=105.58)
   (n=1480,  c3=120,  ops/n=106.48)
   (n=2960,  c3=240,  ops/n=105.51)
   (n=5920,  c3=480,  ops/n=106.27)
   (n=11840, c3=960,  ops/n=105.44)
   (n=23680, c3=1920, ops/n=106.11)
   ```
   Flat `~106 ops/n` across a `32x` growth in `n` with `1,920` Case 3 calls. (Also tested `branches = 15, 25, 40` reaching `max_X = max_Y = 8` with `27` Case 3 calls.)

---

## 8. Scope and Non-Claims

- **Fixed `k` and `d` vs. unbounded `d`:** Theorem 1 achieves deterministic worst-case word-RAM time `O(n(k + 1 + d log((k + 1)d)))` (and Corollary 2 achieves `2^{O(k^3)} n + O(n d log((k + 1)d))` via `[Bod96]`, or `2^{O(k)} n + O(n d log((k + 1)d))` via `[Kor21]`). This is `O(n)` linear time **for fixed `k` and `d`** (matching the parameter regime of `[BE97]` cited on p. 148 of Bodlaender 1999). It does **not** claim `f(k) * n` linear time when `k` is fixed and `d` grows with `n` (a `log d` factor remains).
- **Extremal width bound not claimed:** The second paragraph of Bodlaender 1999 §5 (whether `O(kd^2)` improves to `O(kd)`) was already resolved as `Theta(k d^2)` for `k >= 2` by Distel–Kaul–Kaul–Wood (`arXiv:2604.05690v1`, Apr. 2026) and is properly excluded from the claim.
- **External black boxes not re-proved or formalized:** Relies on `[Bod96]` (and `[Kor21]` for the single-exponential 2-approximation variant) and `[BFC00]` `O(1)`-query LCA in the standard deterministic word-RAM model with `Theta(log n)`-bit words. Not formalized in Lean 4 and not externally peer-reviewed.
- **Novelty scope:** This audit performed a targeted check of `arXiv:2604.05690v1` and five recent citing arXiv papers (`2612.16985`, `2605.27780`, `2601.04040`, `2509.01140`, `2502.11674`), plus web searches; it is a bounded check and does not replace Gate 3 watch clearance across all venues/repositories.
- **No modifications & no publication:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified, and this result has not been published to `RESULTS.md` or pushed.

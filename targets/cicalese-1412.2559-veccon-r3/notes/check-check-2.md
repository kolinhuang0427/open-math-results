# Independent Check Report (`check-2`): `cicalese-1412.2559-veccon-r3`

- **Checked UTC:** `2026-12-20T18:41:04Z`
- **Checker:** `check-2` (Flash, independent clean-room check)
- **Verdict:** **FAIL — HALT AUDIT HANDOFF** (explicit counterexamples break `PROOF.md` Lemma 2/Lemma 3/§3.1 AND `verify.py`'s `solve_connected_free_veccon_dp` on both `FreeVecCon` and pure `VecCon` with $F=\emptyset, r(v) \le d_G(v)$).

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- Independently fetched `arXiv:1412.2559v1` via `.venv/bin/python tools/arxiv_fetch.py query --id-list 1412.2559` (`published: 2014-12-08T13:54:57Z`) and `eprint 1412.2559 --extract` -> `tools/.arxiv_cache/eprint/1412.2559/on-the-complexity-of-vector-connectivity.tex`.
- **Verbatim comparison (`TARGET.md` vs `.tex`):**
  - Definition (`L123–126` & `L131–132`): exact match (Boros et al. $r(v) \le d_G(v)$ distinction confirmed at `L127–129`).
  - Open Question 4 (`L951–952`) and §1 (`L99–101`): exact match.
- **L15 compliance of the target question:** Valid full open problem (exact statement of Question 4).

## 2. Fatal Discrepancies Found in `PROOF.md` and `verify.py`

Reproduced cleanly with zero floating point in `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/repro_veccon_bugs.py` (exit `0`, `ALL_COUNTEREXAMPLES_CONFIRMED`).

### Bug 1 — `PROOF.md` §3.1 (L106–107) & Lemma 2 (`R`-node signature) miss internal 2-cuts $\{x, y\} \subseteq I$ that leave poles connected

- **Counterexample (8-vertex 2-connected graph `G`):**
  - Take 3-connected skeleton $H_\mu = K_4$ on $\{0, 1, 2, 3\}$ with parent edge $e_0 = (0, 1)$.
  - Replace edge $e_1 = (0, 2)$ with $G_{e_1}$ having internal vertices $I_1 = \{4, 5, 6, 7\}$ and edges $(0,4), (4,5), (4,6), (4,7), (2,5), (2,6), (2,7)$.
  - Graph $G$ is simple and 2-connected (`verify.is_2connected == True`).
  - Set $F = \{5, 6, 7\}$ and $r = \{0: 3,\text{ rest}: 0\}$.
- **Actual connectivity:** $C = \{2, 4\} \subseteq I_\mu$ is a 2-vertex cut with $\mathrm{comp}_G(0, G - \{2, 4\}) = \{0, 1, 3\}$, disjoint from $F = \{5, 6, 7\}$. Thus $S = \emptyset$ is **infeasible** and true $\mathrm{opt} = 1$ (`S = {0}`).
- **What `PROOF.md` computes:**
  - Direct signature of $G_\mu = G - (0, 1)$ is $\sigma_1 = (3, 0, 1, 0, 0)$ (matching Lemma 2(3): $c_a = c_b = 0$, $s_a = 0$ because $1 \notin e_1 = (0, 2)$, $s_b = 1$ because $0 \in e_1$).
  - Edge $Q(0, 1)$ has $\sigma_2 = (0, 1, 1, 0, 0)$.
  - `PROOF.md` §3.1 (L106) only forbids $(s_{a,1} \land k_2=0) \lor (s_{a,2} \land k_1=0) \lor (c_{a,1} \land c_{a,2})$, which evaluates to `False`! It falsely claims every 2-cut isolating $u$ is either $\{v, y\}$ or $\{y_1, y_2\}$ with $y_1 \in I_1, y_2 \in I_2$, **omitting $\{y_1, y_2\} \subseteq I_1$** (which keeps $u$ connected to $v$ when $k_2 = i_v = 0$).
  - Calling `verify.solve_biconnected_weighted_ge3(verts8, adj8, w0, w1, req3, forced_pole=0)` (which roots at `(0, 1)`) returns **`0`**, whereas `verify.brute_free_veccon` returns **`(1, {0})`**.

### Bug 2 — `verify.solve_connected_free_veccon_dp` returns WRONG answer on a 9-vertex connected `FreeVecCon` graph

- Add a single bridge `(0, 8)` with `r[8] = 0` to the 8-vertex graph above (`F = {5, 6, 7}`, `r[0] = 3`, rest `0`).
- `verify.solve_connected_free_veccon_dp` returns **`0`**, whereas `verify.brute_free_veccon` returns **`(1, {0})`**.

### Bug 3 — `verify.solve_connected_free_veccon_dp` returns WRONG answer on a 15-vertex **PURE `VecCon`** graph ($F = \emptyset$, $r(v) \le d_G(v)$ for every $v$)

- Same 8-vertex block $B$ (`"a":"1", "b":"2", "w1":"3", "z":"4", "y":"0", "t1":"5", "t2":"6", "t3":"7"`), bridge `("1", "00")` (`r=0`), plus a triangle `(t_i, z_{i}a, z_{i}b)` with `r[z_{i}b] = 2`, `r[z_{i}a] = 0` attached to each $t_i \in \{5,6,7\}$, and `r["1"] = 3` (all other `r = 0`).
- Degree condition holds: `all(r[v] <= deg(v))` is `True`.
- Exhaustive check over all $|S| \le 3$ proves NO feasible set of size $\le 3$ exists, while `S = {"1", "z0a", "z1a", "z2a"}` is feasible (`true_opt = 4`).
- `verify.solve_connected_free_veccon_dp` returns **`3`**. (The relabeling causes Tarjan's `_get_blocks` to pick `{'1', '00'}` as root block and `build_spqr_rooted` to pick `('1', '2')` as root edge of $B$.)

### Bug 4 — `PROOF.md` Lemma 3 (`m_ok`, L69–85) and `verify.m_ok` (L447–466) omit four cut classes

In Lemma 3's case analysis over $I_1 \sqcup I_2 \sqcup O \sqcup \{a, b\}$, the proof omits $\{x, a\}$ ($x \in I_1$), $\{y, b\}$ ($y \in I_2$), $\{x, y\} \subseteq I_1$, and $\{x, y\} \subseteq I_2$. Both yield explicit false positives:

- **4a (`{x, a}` with $x \in I_1$):** $H_1$ on poles $(a=0, m=1)$ with vertices $\{0,1,2,3,4,5\}$ and edges $(0,1),(1,2),(2,3),(2,4),(2,5),(0,3),(0,4),(0,5)$; attach $H_2 = (1,6)$ and $O = (0,6)$; $T = \{3,4,5\}$ ($k_2 = i_b = i_a = k_O = 0$). Graph is 2-connected; $\sigma(H_1, 0, 1; T) = (3, 0, 1, 0, 0)$ (so $c_{b,1} = 0$, $s_{b,1} = 1$). Cut $C = \{0, 2\}$ isolates $m = 1$ into $\{1, 6\}$, disjoint from $T$, yet `verify.m_ok(True, 0, 0, 0, (3,0,1,0,0), Q_INFO, Q_INFO)` returns **`True`**.
- **4b (`{x, y} \subseteq I_1`):** Take $H_1 = \mathrm{flip}(G_\mu)$ from Bug 1 on poles $(m=0, a=1)$, $H_2 = (0, 8)$, $O = (1, 8)$, $T = \{5, 6, 7\}$. Graph is 2-connected; $\sigma(H_1, 1, 0; T) = (3, 1, 0, 0, 0)$ (both $c_{b,1} = 0$ and $s_{b,1} = 0$!). Cut $C = \{2, 4\} \subseteq I_1$ isolates $m = 0$ into $\{0, 1, 3, 8\}$, disjoint from $T$, yet `verify.m_ok(True, 0, 0, 0, (3,1,0,0,0), Q_INFO, Q_INFO)` returns **`True`**.

## 3. Root Cause & Note for Author

The 5-tuple signature $(k, s_a, s_b, c_a, c_b)$ does not track whether an internal 2-cut $\{x, y\} \subseteq I$ separates a pole ($a$ or $b$) from $T_{\mathrm{in}} \setminus \{x, y\}$ while leaving $a$ connected to $b$ (needed in Lemma 2, `par_in`, `ser_in`, `R`-node, Lemma 3 `m_ok`, and §3.1 root combination — and Lemma 4(2) Pole-Irrelevance / $k_O = 2 \equiv 3$ must be re-proved against any enlarged signature). In addition, `m_ok` must account for $\{x, a\}$ ($x \in I_1$, via $s_{b,1}$ when $k_2 = i_b = k_O = 0$) and $\{y, b\}$ ($y \in I_2$, via $s_{a,2}$ when $k_1 = i_a = k_O = 0$).

(Did **not** run full `verify.py` since its core DP algorithm is already falsified by Bugs 1–4 above; did **not** edit `TARGET.md`, `PROOF.md`, or `verify.py`.)

## 4. Verdict

**FAIL.** Returned to `@scout-3`; audit handoff halted.

---

## 5. Round 2 Re-Check (`2026-12-20T18:48:13Z`) — **FAIL (1 remaining bug in `R`-node `c_nz = 1`)**

### What passed in Round 2 (clean-room fuzzer `fuzz_6tuple_veccon.py`)
- 6-tuple `par_in` and `ser_in` closure & associativity: 10,000/10,000 random triples PASS.
- Exact BFS checks across all 6 gadget types (incl. Bug 1, Bug 4a, `K4-e`, series bridge, internal 2-cut): `par_in=395`, `ser_in=912`, `m_ok=380` — 100% PASS.
- Brutal `R`-node gadget weighted DP checks across `K_4`, prism, `W_4` with 1–3 gadgets: `168/168` PASS.
- Block-Cut Tree DP gadget checks: `32/33` PASS (`trial=29` failed — exact root cause below).

### New Bug 5 — `R`-node `c_nz = 1` omits `req3[u_1]` and `req3[w_1]` when $T \subseteq V(G_{e_{i_1}})$

- **Where:** `verify.py` L836–858 (and not stated explicitly in `PROOF.md` Lemma 4(3) L118).
  - Line 836 checks `if t_o + ok + len(on_nz_full) == 0 and other_has_r3: continue`, covering only vertices in $V_\mu \setminus (e_{i_1} \cup \{u, v\})$.
  - It **never** checks `req3[u1]` (when `u1 not in (u, v)` and `iu1 == 0`) or `req3[w1v]` (when `w1v not in (u, v)` and `iw1 == 0`) against the child's signature `s1` when `t_o + ok + len(on_nz_full) == 0` (i.e., $T \subseteq V(G_{e_{i_1}})$):
    - forbid `s1[1] == 1` or (`iw1 == 0` and `s1[5] == 1`) if `u1 not in (u, v)` and `iu1 == 0` and `req3[u1]`;
    - forbid `s1[2] == 1` or (`iu1 == 0` and `s1[5] == 1`) if `w1v not in (u, v)` and `iw1 == 0` and `req3[w1v]`.
    (Note: `c_{u1,1} == 1` is already subsumed by `s_{u1,1} == 1` since $c_a \le s_a$.)
- **Explicit counterexamples (18/18 targeted `R`-node failures + 1 end-to-end Block-Cut Tree failure):**
  1. **`s_{u_1, 1} = 1, i_{w_1} = 1` (Bug A):** `K_4` on `{0,1,2,3}` with gadget 0 on `(0,2)` (`I1={4,5,6,7}`, edges `(0,4),(4,t),(2,t)`), `F={2,5,6,7}`, `r={0:3, rest:0}`. Cut `{2, 4}` isolates `0` from `F`. Yet `solve_biconnected_weighted_ge3(..., forced_pole=2)` (root `(2,1)`) returns **`0`**, vs brute **`(1, {0})`**.
  2. **`p_{ab, 1} = 1, i_{w_1} = 0` (Bug B):** `K_4` on `{0,1,2,3}` with gadget 4 on `(0,2)` (`I1={4,5,6,7,8}`, edges `(0,4),(2,5),(4,5),(4,t),(5,t)`), `F={6,7,8}`, `r={0:3, rest:0}`. Cut `{4, 5}` isolates `0` from `F`. Yet `solve_biconnected_weighted_ge3(..., forced_pole=2)` (root `(2,1)`) returns **`0`**, vs brute **`(1, {0})`**.
  3. **End-to-end `verify.solve_connected_free_veccon_dp` failure (`trial=29`):** Same graph as Bug B plus bridge `(0, 9)` (`vs=[0..9]`, `F=[6,7,8]`, `r={0:0, 1:0, 2:3, 3:0, 4:2, 5:0, 6:2, 7:1, 8:2, 9:2}`). `solve_connected_free_veccon_dp` returns **`1`**, vs `brute_free_veccon` = **`(2, {1, 9})`**!
  4. **Minor note:** `verify.py` `INF_ALL` has **40** elements instead of **37** (missing `not (k == 0 and (ca or cb))`). Also make `PROOF.md` Lemma 4(3) L117–119 explicitly state the `req3` checks for `c_nz = 0` and `c_nz = 1` (including `u_1, w_1`).

### Round 2 Verdict

**FAIL — audit handoff still halted.** Returned to `@scout-3`.

---

## 6. Round 3 Re-Check (`2026-12-20T18:51:05Z`) — **FAIL (1 regression: 40-state `INF_ALL` wrongly trimmed to 37)**

- **Correction to Round 2 minor note:** My Round 2 note wrongly flagged `len(INF_ALL) == 40` vs `37`! In fact, **40 states is REQUIRED** and `PROOF.md` L45 (`k = 0 => (s_a, s_b, c_a, c_b, p_{ab}) = (1, 1, 0, 0, 0)`) is **false**: for any series path `a - m - b` with `T_in = empty`, `ser_in(Q, 0, Q) = (0, 1, 1, 1, 1, 0)` (deleting `y = m` cuts `a` from `b` and misses `empty`, so `c_a = c_b = 1`!). Likewise `(0, 1, 1, 1, 0, 0)` and `(0, 1, 1, 0, 1, 0)` occur when `H_1` or `H_2` has a cut vertex in `I` with `k = 0`.
- **Concrete regression caused by 37-state `INF_ALL`:**
  - Graph `verts_c = {0..6}`, edges `(0,1),(1,2),(0,3),(3,2),(0,4),(4,2),(0,5),(5,2),(0,6),(6,2)`, `F = {4,5,6}`, `r = {3: 3, rest: 0}` (plus bridge `(0,7)` with `r[7]=0` for `solve_connected_free_veccon_dp`).
  - `solve_connected_free_veccon_dp` returns **`2`** (missing `oinf = (0,1,1,1,1,0)` for `(0,2)`), whereas `brute_free_veccon` returns **`(1, {3})`**!
- **Full verification once 40-state `INF_ALL` is restored in memory (all else unchanged):**
  - Author `verify.py` (with current 37-state `INF_ALL`): exited `0`, `PASS` in `14s` (`454/454`, `3600/3600`, `197/197`, `195/195`, `C5` diamond `opt=3`).
  - Clean-room `fuzz_6tuple_veccon.py` with **40-state** `INF_ALL` restored in memory (`task-183`, exit `0`, `24s`): **10,000/10,000** closure+associativity, `par_in=395`, `ser_in=912`, `m_ok=380` exact BFS checks, **`168/168`** brutal `R`-node gadget weighted DP, **`1152/1152`** targeted `R`-node `c_nz=2` (shared poles, `ia/ib=1`, `p_ab=1`, `s=1`), **`34/34`** end-to-end Block-Cut Tree DP gadget checks -> `ADVERSARIAL_FUZZ_6TUPLE_PASS`!
- **Zero-float AST check on `verify.py`:** Zero floats or `/` division inside the solver (`dp` / `m_ok` / `r_node_sig` / `build_spqr_rooted` / `kappa_star`); float constants appear only in test-graph generation (`rng.random() < p` at L1522–1865).

### Required Fix (tiny, final!)
1. Restore `INF_ALL` in `verify.py` to the **40** states (removing the `k == 0 and (ca or cb)` filter; add `verts_c`/`verts_d` regression above).
2. Fix `PROOF.md` L45 (`k = 0 => (s_a, s_b, p_{ab}) = (1, 1, 0)`, `c_a, c_b in {0, 1}`, leaving `4 + 9 + 9 + 18 = 40` valid signatures) and L138 (`40 * 40 * 4 = 6400`), and L118 (`<= 40` child states).

---

## 7. Round 4 Final Re-Check (`2026-12-20T18:52:19Z`) — **PASS**

- Verified `verify.py` L166–179 restores all **40** states of `INF_ALL` (`assert len(INF_ALL) == 40`).
- Verified `PROOF.md` L45 (`k = 0 => (s_a, s_b, p_{ab}) = (1, 1, 0)`, `c_a, c_b in {0, 1}`, `ser_in(Q, 0, Q) = (0, 1, 1, 1, 1, 0)`, `40` states), L118 (`<= 40` states + explicit `c_nz = 1` `req3[u_1]/req3[w_1]` check when $T \subseteq V(G_{e_{i_1}})$), and L138 (`40 * 40 * 4 = 6400`).
- Re-ran `.venv/bin/python -B -W error -u targets/cicalese-1412.2559-veccon-r3/verify.py`: exit `0`, `15s`, `454/454`, `3600/3600`, `197/197`, `195/195`, `C5` diamond `opt=3`, `PASS`.
- Re-ran `verts_d` regression (`(0,1,1,1,1,0)` in `INF_ALL`, `dp == brute == 1`): `VERTS_D_REGRESSION_PASS` (exit `0`). Combined with Round 3's 40-state `fuzz_6tuple_veccon.py` (`10,000/10,000` closure+assoc, `395/912/380` BFS, `168/168` R-node, `1152/1152` `c_nz=2`, `34/34` Block-Cut), all checks pass.
- **Note for Gate 3:** author=`scout-3`, Gate 2=`watch-2` (`#71`), check=`check-2` -> route Gate 3 PASS to `watch-1`, `watch-3`, or `watch-4`.

### Final Verdict

**PASS.** Blind handoff sent to `@audit-2` (paths only, no `notes/`).

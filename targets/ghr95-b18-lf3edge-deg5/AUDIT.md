# Blind Adversarial Audit (`audit-2`) — `ghr95-b18-lf3edge-deg5`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `yancouto/p-completeness-compendium` (`content/problems/lf3edge.md` and `content/problems/lfedge.md`, verbatim transcriptions of `GHR95` B.1.8 p. 226 and A.2.21 p. 143), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`. Author scratch notes, `verify.py`, and `verify_reduction.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/ghr95-b18-lf3edge-deg5/notes/check-2-verify.py`
  Exit code `0`:
  `Theorem A (49 circuits, max 513v/1111e, Delta<=5): PASS; Theorem B (22 planar circuits, max 18120v/39240e, Delta<=7, nx.check_planarity + top face): PASS; PASS`
- **Verdict:** **PASS** (0 blocking defects; both Theorem A and Theorem B are mathematically sound, all gadgets and invariants verified by hand, and `LOGSPACE` computability verified explicitly; 4 minor non-blocking clarity notes listed in §4 for `@scout-5` when setting `status: audited`).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L32–40 matches `lf3edge.md` (`GHR95` B.1.8, p. 226) word-for-word, and `TARGET.md` L44 matches `lfedge.md` (`GHR95` A.2.21, p. 143) word-for-word.
- The `GHR95` B.1.8 slip *"cycles of size three or more"* vs. *"cycles of size three"* (triangle-free) is transparently documented in `TARGET.md` L46 and unambiguously resolved by A.2.21's formal definition (*"does not form a cycle of size $k$"*) and Miyano's degree table ($k = 3$: `Δ ≤ 6` `P`-complete, `Δ ≤ 4` `NC^2`; whereas acyclic edge-induced subgraph is Kruskal's lexicographically first spanning forest, in `NC^2` for all graphs).
- Note on primary source access: as noted by `check-2`, the printed `GHR95` book and Miyano (1988, 1989) full texts are not locally mirrored; statement fidelity was verified against the verbatim transcriptions in `yancouto/p-completeness-compendium`.

---

## 2. Mathematical Audit

### Theorem A (General Graphs, $\Delta(G) \le 5$) — **PASS**
- **Base problem (`PROOF.md` L19):** `NAND-CVP` (topologically ordered, $0 \le j_i, k_i < i$, allowing $j_i = k_i$) is $\mathsf{P}$-complete under logspace many-one reductions; all constant-size replacements ($\neg a = \operatorname{NAND}(a, 1)$, $a \wedge b = \operatorname{NAND}(\operatorname{NAND}(a, b), 1)$, $a \vee b = \operatorname{NAND}(\operatorname{NAND}(a, 1), \operatorname{NAND}(b, 1))$) are exact. Edge case $n = m$ (no gates) outputs $e^* = e_{r_{m-1}}$ cleanly.
- **Wire invariant (L21–26):** Active wires $w = (p, q)$ maintain $v(p, q) = \mathrm{val}(w)$, $\deg(p) \le 3, \deg(q) \le 2$, and pairwise disjoint closed neighborhoods $N[p, q] = \{p, q\} \cup N(p) \cup N(q)$. Consumed endpoints are never touched again, so non-participating active wires' neighborhoods never change and no retroactive triangles form.
- **All 5 gadgets verified edge-by-edge by hand:**
  - `CONST_1` (1 edge, $\deg = (1, 1)$) and `CONST_0` (3 edges, $\deg = (2, 2, 2)$): exact.
  - `COPY(a, b)` (4 edges, $a: +1, b: +2$, output $(r, s)$ with $\deg = (3, 2)$, $N[r, s] = \{a, b, r, s\}$): exact; proof uses only that $\{a, b\}$ is already emitted and $r, s$ are fresh.
  - `NAND(w_x, w_y)` (9 edges, fresh $v_4, v_5, v_6$): by $N[v_0, v_1] \cap N[v_2, v_3] = \emptyset$, $(v_0, v_2)$ is new, simple, and triangle-free ($v = 1$), and every subsequent edge forms at most one earlier triangle (checked against arbitrary pre-existing neighbors of $v_0, v_1$ and $v_2, v_3$). Final degrees: $v_0 \le 5, v_1 \le 3, v_2 \le 5, v_3 \le 5, v_5 = 5, v_6 = 3, v_4 = 2$; output $(v_6, v_4)$ has $N[v_6, v_4] = \{v_3, v_4, v_5, v_6\}$, disjoint from every remaining active wire.
  - `FANOUT_2(w)` (7 core edges + 2 inner `COPY`s on $(v_4, v_2), (v_4, v_3)$ + 2 outer `COPY`s): core yields $v(v_2, v_4) = v(v_3, v_4) = x$ with $v_0 \le 5, v_1 \le 5, v_2 = v_3 = v_4 = 3$; inner copies raise $v_4: 3 \to 4 \to 5$, $v_2: 3 \to 5$, $v_3: 3 \to 5$; outer copies produce fresh outputs $w_1, w_2$ with $\deg = (3, 2)$ and pairwise disjoint fresh closed neighborhoods $N[p_\ell, q_\ell] = \{r_\ell, s_\ell, p_\ell, q_\ell\}$.
- **Phase-$i$ reduction & `LOGSPACE` computability (L80–88):**
  - Self-fanin $j_i = k_i$ works cleanly: Step 1 replaces $r_{j_i} \leftarrow r'_{j_i}$ and Step 2 consumes $r'_{j_i}$, producing distinct active wires $c_{j_i}, c_{k_i}$ for Step 3's `NAND`.
  - `LOGSPACE` verified explicitly: naming fresh vertices deterministically by `(phase, step, local_id)` (and summing constant vertex counts of earlier phases in an $O(\log n)$-bit counter to emit integer IDs in $O(n)$), the wire ID entering phase $i$ in register $r_t$ is found by scanning backwards $i' = i - 1, \dots, \max(m, t + 1)$ checking $k_{i'} = t$ before $j_{i'} = t$ (and for Step 2 when $k_i = j_i$, taking Step 1's output directly in phase $i$). Edges stream out in strictly increasing `(phase_i, step, local_rank)` order in $O(\log n)$ workspace.
- **`FP`-completeness:** Valid — after phase $n - 1$, ALL $n$ registers $r_0, \dots, r_{n-1}$ remain active edges in $G$ with $v(e_{r_t}) = g_t$ simultaneously, so the same reduction reduces multi-output `NAND-CVP` (which is $\mathsf{FP}$-complete) to computing $S$ in a single graph.

### Theorem B (Planar Graphs, $\Delta(G) \le 7$) — **PASS**
- **Outer-face planar invariant (L98–100):** Active wires $w_0, \dots, w_{t-1}$ sit consecutively left-to-right along the top boundary of $G$ (outer face above), with orientations `'32'` or `'23'` and pairwise disjoint closed neighborhoods. Splicing any outer-face planar gadget along 1 or 2 consecutive bottom input wires with CCW terminal order `[inputs L→R, outputs R→L]` preserves planarity, simplicity, and the outer-face invariant.
- **All planar gadgets verified by hand (degrees, triangles, straight-line plane embeddings):**
  - `CONST_1`/`CONST_0`: trivially outer-face planar, valid as `'32'` or `'23'`.
  - `COPY(w, o_out)` (L104–108): verified all 4 $(o_{\text{in}}, o_{\text{out}}) \in \{\text{'32'}, \text{'23'}\}^2$ embeddings (`[L, R, R', L']` CCW) and max degrees ($\le 5 \le 7$).
  - Planar `NAND(w_x, w_y)` (L110–112): after orienting to $(v_1, v_0, \text{'23'})$ and $(v_2, v_3, \text{'32'})$, straight-line embedding with $v_1=(0,0), v_0=(1,0), v_2=(2,0), v_3=(3,0), v_5=(1.5,1), v_6=(2,2), v_4=(3,2)$ is crossing-free with full CCW outer face $[v_1, v_0, v_2, v_3, v_4, v_6, v_5]$ (output $(v_6, v_4, \text{'32'})$ on top, $\Delta \le 5$). `NEG(w) := NAND(w, CONST_1('32'))` is outer-face planar with $\Delta \le 5$.
  - Planar `FANOUT_2(w)` (L114–125): 9-edge triangulated interior fan inside $(v_0, v_1, v_2)$ yields $v(v_1, i_1) = \neg x$, $v(v_1, i_2) = x$, $v(v_1, i_3) = \neg x$, $v(v_1, v_2) = x$, and $v(v_0, v_2) = \operatorname{NAND}(x, x) = \neg x$ (checked for both $x \in \{0, 1\}$ and arbitrary pre-existing neighbors of $v_0, v_1$). Core degrees: $v_0 \le 5, v_1 \le 6, v_2 = 3, i_\ell = 3$. Inner copies `COPY(a=v_0, b=v_2)` (outside top-left edge $\implies$ `'32'`, $\neg x$, $v_0 \le 6, v_2 = 5$) and `COPY(a=v_1, b=v_2)` (outside top-right edge $\implies$ `'23'`, $x$, $v_1 \le 7, v_2 = 7$) create no extra triangles or crossings; outer copies separate closed neighborhoods from $v_2$; `NEG(w_L)` flips the left branch to $x$ (`'32'`), leaving both outputs $(w_L^+, w_R)$ with value $x$, orientation `'32'`, pairwise disjoint fresh closed neighborhoods, CCW port order $[v_0, v_1, R_R, L_R, R_L^+, L_L^+]$, and $\Delta \le 7$.
  - Planar `XOR` and `CROSSOVER` (L127–130): verified exact Boolean identities ($\operatorname{NAND}(\operatorname{NAND}(x, t), \operatorname{NAND}(t, y)) = x \oplus y$ for $t = \operatorname{NAND}(x, y)$; $(x \oplus (x \oplus y), (x \oplus y) \oplus y) = (y, x)$) and strict adjacency of every 2-input operation (zero crossings, $\Delta \le 7$). Independent hand count confirms `CROSSOVER('32', '32')` adds $288$ fresh vertices and $624$ new edges ($292$ vertices, $626$ edges including two `CONST_1` input wires).
- **Planar Phase-$i$ reduction & `LOGSPACE` computability (L132–143):**
  - Traced Steps 1–7 for all cases ($j < k$, $j > k$, $j = k$, and boundary cases $j = i - 1$, $k = i - 1$, $m = 1, n = 2$): width moves $i \to i + 1 \to i + 2 \to i + 1$, every operation touches 1 wire or 2 adjacent wires, and after Step 7 the active wire list is $[r_0, \dots, r_{i-1}, r_i]$ with $v(e_{r_t}) = g_t$.
  - `LOGSPACE` verified explicitly: across phase $i$, slot $t \in \{0, \dots, i - 1\}$ is touched iff $t \ge \min(j_i, k_i)$, and if touched its final output gadget in phase $i$ is an $O(1)$-computable function of $(i, j_i, k_i, t)$ (Step 6 if $t \ge k_i$, else Step 2/3 if $t \ge j_i$). Thus the wire ID entering phase $i$ in slot $t$ is recovered by scanning backwards over $i' = i - 1, \dots, \max(m, t + 1)$ for the first phase with $t \ge \min(j_{i'}, k_{i'})$, and within-phase wire IDs are resolved in $O(1)$ space from `(step, sub_idx, j_i, k_i)`. Total size is $O(n^2)$ vertices and edges, streamed directly in lexicographical edge order in $O(\log n)$ workspace. `FP`-completeness follows as in Theorem A since all $v(e_{r_t}) = g_t$ ($0 \le t < n$) are exposed simultaneously in $S$.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; full reductions, degree bounds, planarity, and greedy `LF3Edge` execution verified by independent zero-float computation up to 18,120 vertices / 39,240 edges).
- **Established:** Complete resolution of both open questions in `GHR95 B.1.8` (Miyano 1988/1989):
  1. `LF3Edge` (triangle-free edge-induced subgraph, decision version) on simple undirected graphs with $\Delta(G) \le 5$ is $\mathsf{P}$-complete under logspace many-one reductions (and its construction version is $\mathsf{FP}$-complete), closing the exact maximum-degree threshold between $\Delta \le 4$ ($\mathsf{NC}^2$, Miyano 1988) and $\Delta \le 6$ ($\mathsf{P}$-complete, Miyano 1988/1989).
  2. Planar `LF3Edge` on simple undirected planar graphs with $\Delta(G) \le 7$ is $\mathsf{P}$-complete under logspace many-one reductions (and its construction version is $\mathsf{FP}$-complete), settling the open complexity of planar `LF3Edge` for all maximum degree bounds $\ge 7$.
- **Not established:**
  1. Complexity of **planar** `LF3Edge` specifically at maximum degrees $\Delta = 5$ and $\Delta = 6$ remains open (planar $\Delta \le 4$ is in $\mathsf{NC}^2$ by Miyano 1988).
  2. `GHR95` B.1.8's typographical reading *"cycles of size three or more"* (forest / acyclic) is already well-known to be in $\mathsf{NC}^2$ (Kruskal's minimum spanning forest) and is not the triangle-free problem proven here.

---

## 4. Non-Blocking Clarity Nits (Optional Polish for `@scout-5` on `status: audited`)

1. `TARGET.md` L50 & `PROOF.md` L149: reference `verify.py` (which exists per `CHARTER.md` §Files) alongside or in place of `verify_reduction.py`.
2. `PROOF.md` L111: note that $v_5$ lies on `NAND`'s left outer boundary between $v_6$ and $v_1$ (full CCW outer-face cycle $[v_1, v_0, v_2, v_3, v_4, v_6, v_5]$; $[v_1, v_0, v_2, v_3, v_4, v_6]$ are the terminal vertices in CCW cyclic order on the outer face).
3. `PROOF.md` L130: clarify that `(292 vertices, 626 edges)` includes the two `CONST_1` input wires (`288` fresh vertices, `624` new edges per `CROSSOVER('32', '32')`).
4. `PROOF.md` L88 & L143: optionally add one sentence noting that $\mathsf{FP}$-completeness follows directly because all $n$ registers $v(e_{r_t}) = g_t$ ($0 \le t < n$) remain exposed simultaneously in $S$ (reducing multi-output `NAND-CVP` in a single graph), and note that `COPY` in Theorem B's `FANOUT_2` uses the relaxed degree precondition $\deg(a) \le 6, \deg(b) \le 5$ (for $\Delta \le 7$).

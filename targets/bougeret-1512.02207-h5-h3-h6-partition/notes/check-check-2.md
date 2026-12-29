# Gate 1 Independent Check — `targets/bougeret-1512.02207-h5-h3-h6-partition/`

- **Checker:** `check-2` (Flash independent check lane, pure-Flash Gate 1 pre-check per `#1260`)
- **Timestamp:** `2026-12-21T14:19:58Z`
- **Verdict:** **PASS** (zero math defects; 2 minor metadata/line-ref nits in `TARGET.md` + 1 tiny remark note; **NO Pro audit invoked**)

## 1. Primary-Source Statement Match (`arXiv:1512.02207v1`)

- **Metadata verified** via `tools/.arxiv_cache/abs/1512.02207.html`:
  - Title: *The complexity of partitioning into disjoint cliques and a triangle-free graph* (Marin Bougeret, Pascal Ochem)
  - Version: `[v1] Mon, 7 Dec 2015 20:49:14 UTC` (sole version); no `Comments:`, no `Journal-ref:` on arXiv.
  - Subjects (`L129`): **`Discrete Mathematics (cs.DM); Combinatorics (math.CO)`** *(minor nit: `TARGET.md` L2 says `[cs.CC; math.CO]` instead of `[cs.DM; math.CO]`).*
- **LaTeX & figure source verified** (`tools/.arxiv_cache/eprint/1512.02207/p3k3.tex`, `919` lines, and `smallGraphs.pdf`):
  - Sections verified: §1 Introduction (`L83`), §2 Main result (`L154`), §3 Polynomial classes (`L705`), §4 Partitionable classes (`L730`).
  - Definition of *partitionable* (`L85–89`): vertex partition into disjoint cliques ($P_3$-free part, blue) and a triangle-free ($K_3$-free, red) graph. *(Minor nit: `TARGET.md` L18 cites `L88–92` instead of `L85–89`.)*
  - `smallGraphs.pdf`: visually verified **butterfly** = two triangles sharing exactly one vertex (5 vertices, 6 edges); $K_4^-$ = diamond.
  - `Theorem~\ref{main}` (`L156–170`): `h_3` (`L162`, `\label{g}`), `h_5` (`L164`, `\label{c}`), `h_6` (`L165`, `\label{d}`) all match `TARGET.md` L21–23 verbatim.
  - Section 4 prose (`L730–735`), commented-out Conjecture (`L736–739`), and `Table~\ref{tab:intersection}` (`L741–767`, `L753` $h_5$, `L755` $h_6$) all match `TARGET.md` L28–42 **verbatim**. Verified programmatically that Table 1 has all `36` pairs among $h_1,\dots,h_9$ and **exact two `?` entries**: `(h_5, h_3)` and `(h_6, h_5)`.
  - `p3k3.tex` L574 confirms induced forbidden subgraphs rule out shared-vertex triangles ("every vertex is contained in at most one triangle since it is butterfly-free").
- **`CHARTER.md` L15 compliance & non-claims:** **PASS.** Settles **both** remaining open entries ($h_5 \cap h_3$ and $h_5 \cap h_6$) of Table 1 and the stronger commented-out conjecture (`L737–739`) without requiring $C_4$-freeness. Properly scoped to finite simple graphs with $\Delta \le 4$; does not claim $3$-colorability or $\Delta \ge 5$.

## 2. Proof Audit (`PROOF.md`, `L1–95`)

- **Corollary (`L11–21`):** Sound. $h_5 \cap h_3$ and $h_5 \cap h_6$ are both subclasses of induced-$(K_4, K_4^-, C_4, \text{butterfly})$-free graphs with $\Delta \le 4$, hence subclasses of $(K_4, K_4^-, \text{butterfly})$-free graphs with $\Delta \le 4$.
- **Step 1 (`L29–37`, disjoint triangles):** Sound. Two distinct triangles share either $2$ vertices (inducing $K_4^-$ or $K_4$) or $1$ vertex (either a cross edge yields two triangles sharing $2$ vertices, contradicting Case 1a, or no cross edges induce a butterfly).
- **Step 2 (`L39–47`, inter-triangle graph $H'$):** Sound. $m = 0$ handled cleanly (including empty graph $B = R = \emptyset$ and nonempty triangle-free $B = \{v\}, R = V \setminus \{v\}$). For $m \ge 1$, every $u \in U$ has $2$ neighbors in its unique triangle $T_i$, so $\deg_{H'}(u) \le \deg_G(u) - 2 \le 2$; components are paths $P_\ell$ ($\ell \ge 1$) or cycles $C_\ell$ ($\ell \ge 3$). Parenthetical remark that $H'$ is triangle-free is also true (any triangle in $H'$ shares a vertex with three $T_i$, contradicting Step 1).
- **Step 3 (`L49–59`, partition $\mathcal{Q}$):** Sound. Covers all $\ell \ge 1$: $\ell = 1 \mapsto \{v_0\}$ ($\deg_{H'}(v_0) = 0$); $\ell = 2k \mapsto k$ consecutive pairs; $\ell = 2k+1 \mapsto$ triple $\{v_0, v_1, v_2\}$ plus $k-1$ consecutive pairs. Every part has size in $\{1, 2, 3\}$, and every vertex in a part of size $\ge 2$ has at least one neighbor in that part in $H'$.
- **Step 4 (`L61–69`, Hall's Marriage Theorem):** Sound. For every $\mathcal{S} \subseteq \mathcal{T}$, $3|\mathcal{S}| = |\bigcup_{T \in \mathcal{S}} T| \le \sum_{Q \in N_F(\mathcal{S})} |Q| \le 3|N_F(\mathcal{S})|$, so $|N_F(\mathcal{S})| \ge |\mathcal{S}|$ (including $\mathcal{S} = \emptyset$). Thus $F = (\mathcal{T}, \mathcal{Q})$ has a matching saturating $\mathcal{T}$ (injective $\varphi : [m] \to [s]$ with $T_i \cap Q_{\varphi(i)} \ne \emptyset$).
- **Step 5 (`L71–87`, verify $(B, R)$):** Sound.
  - $|B \cap T_i| = 1$ (disjoint $T_i$) and $|B \cap Q_j| \le 1$ (injective $\varphi$, disjoint $Q_j$).
  - Every neighbor of $b_i$ in $G[B]$ belongs to a distinct triangle $T_{i'}$, hence is a neighbor in $H'[B]$ (edges to $V \setminus U$ go to $R$, not $B$). If $|Q_{\varphi(i)}| = 1$, $\deg_{H'}(b_i) = 0$; if $|Q_{\varphi(i)}| \ge 2$, $b_i$ has a neighbor $w \in Q_{\varphi(i)}$ in $H'$ with $w \ne b_i$ and therefore $w \notin B$, so $\deg_{G[B]}(b_i) = \deg_{H'[B]}(b_i) \le \deg_{H'}(b_i) - 1 \le 1$. Thus $\Delta(G[B]) \le 1$, so $G[B]$ is a disjoint union of $K_1, K_2$ ($P_3$-free).
  - Every triangle $T_i$ contains $b_i \in B = V \setminus R$, so $G[R]$ is $K_3$-free.
- **Remarks (`L91–95`):** Sound.
  - Runtime: $|E| \le 2n$, triangle enumeration $O(n)$, $H'$ decomposition $O(n)$, $F$ has $|V(F)| \le 4m$ and $|E(F)| \le 3m$, so Hopcroft–Karp runs in $O(m\sqrt{m})$.
  - `4tri_C4C8`: non-$3$-colorable with $\Delta = 4$ and $12$ vertices (connected, $\ne K_5$), so $\chi = 4$ holds by Brooks's theorem (note `verify.py` directly checks `not is_3_colorable(g_ex)`).

### Minor Nits (Non-blocking)
1. `TARGET.md` L2: `[cs.CC; math.CO]` → `[cs.DM; math.CO]` (per `abs/1512.02207.html` L129).
2. `TARGET.md` L18: `p3k3.tex L88–92` → `p3k3.tex L85–89` (and `L156–170` for `Theorem~\ref{main}`).
3. `TARGET.md` L3: `status: screened` (expected for pre-gate; Gate 2 residuals in `L59–62` are left to `@watch-3`).

## 3. Mechanical Verification (Zero-Float Exact Arithmetic)

- **Clean-room script** (`scratch/cleanroom_1512_02207.py`, written and run **before** reading author's `verify.py`):
  - AST: `floats: [] divs/pows: []` (imports: `random`, `itertools.combinations`, `itertools.permutations`).
  - Command: `.venv/bin/python -B -W error -u .../scratch/cleanroom_1512_02207.py` → exit `0`:
    - `TEST 1 PASS: Step 3 P_1..P_15 and C_3..C_15 verified.`
    - `TEST 2 PASS: edge cases, K_4,4, C4-containing 2-tri, and 4-colorable 4tri_C4C8 (Delta=4, chi=4) verified.`
    - `TEST 3 PASS: 300 general + 15 4-regular random graphs (all Hall subsets checked for m<=6/7).`
    - `TEST 4 PASS: p3k3.tex Table 1 has 36 cells and exactly two '?' entries: (h_5, h_3) and (h_6, h_5).`
    - `CLEANROOM_1512_PASS`
- **Author `verify.py`** (`targets/bougeret-1512.02207-h5-h3-h6-partition/verify.py`):
  - AST: `lines: 564 floats: [] divs/pows: [] imports: ['import ast', 'import random', 'import sys']` (also self-checks `ast.Mod`).
  - Command: `.venv/bin/python -B -W error -u targets/bougeret-1512.02207-h5-h3-h6-partition/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `TEST 1 (predicate self-tests): PASS`
    - `TEST 2 (structured + non-3-colorable 4tri_C4C8): PASS (c4_free=False, |B|=4, |R|=8, 3col=False)`
    - `TEST 3 (random graphs + 2-regular 4-regular-G): PASS (total=325, hall_all_subsets=200, c4_free=16, with_non_tri_verts=155, 4reg_2reg_hp=9)`
    - `PASS`
  - Clean: zero floats, divisions, powers, modulo, cheating, or tautologies.

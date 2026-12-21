# Proof — Bend Minimization in the Kandinsky Model is $\mathsf{W}[1]$-Hard Parameterized by Branch Width Only

**Target:** `targets/blasius-1405.2300-kandinsky-branchwidth/`  
**Primary source:** T. Bläsius, G. Brückner, and I. Rutter, *"Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model"*, `arXiv:1405.2300v1` (`kandinsky.tex`, *ESA 2014*, `doi:10.1007/978-3-662-44777-2_14`), Section `Conclusion`, L2299–2310.  
**Answer:** **YES — $\mathsf{W}[1]$-hard** when parameterized by branch width $k$ only (in fact, even for fixed maximum bends per edge $b = 1$ and constant maximum degree $\Delta \le 38$, both with and without empty faces).

---

## 1. Main Theorem

> **Theorem.** Given a connected simple plane graph $G' = (V', E')$ with a fixed combinatorial embedding and an integer budget $\beta \ge 0$, deciding whether $G'$ admits a Kandinsky representation with at most $\beta$ bends is $\mathsf{W}[1]$-hard when parameterized by the branch width $\mathrm{bw}(G')$ only. Moreover, this holds even if every edge is restricted to have at most $b = 1$ bend, every vertex has degree at most $38$, and regardless of whether empty faces are forbidden or allowed.

(Combined with Theorem~\ref{thm:kandinsky-general-running-time} of `1405.2300v1` at `kandinsky.tex` L2170–2175, the problem is $\mathsf{W}[1]$-hard and in $\mathsf{XP}$ parameterized by $\mathrm{bw}(G')$, and even dropping $\Delta_F$ alone — parameterizing by $\mathrm{bw}(G') + b$ with $b = 1$ fixed — remains $\mathsf{W}[1]$-hard. **Non-claim:** this does *not* settle whether parameterizing by $\mathrm{bw}(G') + \Delta_F$ with unbounded $b$ is $\mathsf{FPT}$.)

---

## 2. Source Problem and Conventions

We give a polynomial-time parameterized ($\mathsf{FPT}$) reduction from **Unary Bin Packing** parameterized by the number of bins $k$:
- **Input:** Positive integers $k, B$, and item sizes $a_1, \dots, a_n \in \mathbb{Z}_{\ge 1}$ encoded in unary (so the input size is $\Theta(k + B + \sum_{j=1}^n a_j)$).
- **Question:** Is there an assignment $b : \{1, \dots, n\} \to \{1, \dots, k\}$ such that $\sum_{j : b(j) = i} a_j \le B$ for every $i \in \{1, \dots, k\}$?
- **Hardness:** Proven $\mathsf{W}[1]$-hard parameterized by $k$ by Jansen, Kratsch, Marx, and Schlotter, *"Bin packing with fixed number of bins revisited"*, *J. Comput. Syst. Sci.* **79**(1):39–49 (2013), `doi:10.1016/j.jcss.2012.04.004`.

**Normalization.** If $k = 1$, decide $\sum_j a_j \le B$ in polynomial time and output a trivial constant-size YES/NO instance. If $\sum_j a_j > kB$, output a trivial NO instance. If $\sum_j a_j < kB$, append $kB - \sum_j a_j$ items of size $1$ (polynomial in the unary input size; $k$ is unchanged). Thus we assume without loss of generality that
$$k \ge 2, \quad B \ge 1, \quad n \ge 1, \quad a_1, \dots, a_n \ge 1, \quad \sum_{j=1}^n a_j = kB,$$
and ask for an exact partition into $k$ bins each of sum exactly $B$.

**Rotation convention.** We follow `kandinsky.tex` L252–318 verbatim:
- Inner face boundary walks are traversed **clockwise** (face on the **right** of each dart); the outer face boundary walk is traversed **counter-clockwise** (face on the **right** of each dart).
- For an edge $e = (u, v)$ traversed from $u$ to $v$ with face $f$ on its right, $\mathrm{rot}_f(e) = (\text{\# right bends}) - (\text{\# left bends})$, and $\mathrm{rot}_f(v) = 2 - \alpha_f(v)/90^\circ \in [-2, 2]$.
- Properties (1)–(5): (1) face rotation sum is $+4$ (inner) or $-4$ (outer); (2) opposite darts have negated edge and end-bend rotations; (3) vertex rotation sum around $v$ is $2\deg(v) - 4$; (4) vertex rotations lie in $[-2, 2]$; (5) bend-or-end: if $\mathrm{rot}_f(uv, vw) = 2$ then $\mathrm{rot}_f(uv[v]) = -1$ or $\mathrm{rot}_f(vw[v]) = -1$.

We construct an intermediate **Orthogonal $01$-Embeddability** plane graph $G$ (with fixed vertex angles at all non-tendril vertices, using `0`-, `1`-, `01`-, `10`-edges, and interval gadgets $G[0, M], G[M, M]$), then expand every `01`-/`10`-edge and interval gadget into pure `0`-edges with atomic tendrils and apply the corner-blocker / one-bend-gadget transformation of `kandinsky.tex` L1486–1625 to obtain $G'$.

---

## 3. Construction of $G(k, B, a_1, \dots, a_n)$

Think of a $k \times n$ grid of cells $(i, j)$ ($1 \le i \le k$ bins, $1 \le j \le n$ items). Horizontal walls carry binary prefix indicators $x_{i, j} \in \{0, 1\}$ (with $x_{0, j} = 0$, $x_{k, j} = 1$, and $x_{i-1, j} \le x_{i, j}$ so item $j$ enters the unique bin $i$ with $x_{i, j} - x_{i-1, j} = 1$). Vertical walls carry remaining bin capacities $r_{i, j} \in \{0, \dots, B\}$ (with $r_{i, 0} = B$, $r_{i, n} = 0$, and $r_{i, j} = r_{i, j-1} - a_j (x_{i, j} - x_{i-1, j})$).

### 3.1. Atomic Gadgets (Exact Rotation Characterization)

In every right-angled building block below, all inner-face vertex angles are fixed to $90^\circ$ ($\mathrm{rot} = +1$). By `kandinsky.tex` `Lemma~\ref{lem:building-block-properties}` (and exhaustively verified in `verify.py` Suite 1):

1. **Mirrored literal duplicator $D$** (3 inner faces: splitter $S$, mergers $M_1, M_2$; 7 vertices $s, s', t, u_1, v_1, u_2, v_2$; 9 edges):
   - Edges: $e_{\mathrm{in}} = (s \to s')$ (`1`), $e_{ts} = (t \to s)$ (`01`), $e_{s't} = (s' \to t)$ (`01`), $e_{o_1} = (u_1 \to v_1)$ (`1`), $e_{tu_1} = (t \to u_1)$ (`0`), $e_{v_1s} = (v_1 \to s)$ (`01`), $e_{o_2} = (u_2 \to v_2)$ (`1`), $e_{s'u_2} = (s' \to u_2)$ (`0`), $e_{v_2t} = (v_2 \to t)$ (`01`).
   - Inner faces (CW): $S = (e_{s't}, e_{ts}, e_{\mathrm{in}})$, $M_1 = (e_{v_1s}, \overline{e_{ts}}, e_{tu_1}, e_{o_1})$, $M_2 = (e_{v_2t}, \overline{e_{s't}}, e_{s'u_2}, e_{o_2})$.
   - **Exact solutions:** Parameterized by a unique bit $x \in \{0, 1\}$:
     $$e_{\mathrm{in}} = 2x - 1, \quad e_{o_1} = e_{o_2} = 1 - 2x, \quad e_{ts} = e_{s't} = 1 - x, \quad e_{v_1s} = e_{v_2t} = x.$$
   - Outer gap rotations (traversing $\partial D$ with outer face on right, i.e., reverse of inner darts):
     - top-right ($\overline{e_{v_1s}}: s \to v_1$): $-x$;
     - bottom-right ($\overline{e_{tu_1}}, \overline{e_{v_2t}}: u_1 \to t \to v_2$): $0$ and $-x$;
     - left ($\overline{e_{s'u_2}}: u_2 \to s'$): $0$.

2. **Weight-multiplier wall unit $U_1$** (2 inner faces: splitter $S$, merger $M$; adds 3 vertices $a, b, c$ and 5 edges onto an incoming left `1`-edge $e_L = (v_{\mathrm{top}} \to v_{\mathrm{bot}})$ traversed downward in $S$):
   - Inner faces (CW): $S = (\overline{e_L}, e_{ua}, e_{av})$ with `01`-edges $e_{ua} = (v_{\mathrm{bot}} \to a)$, $e_{av} = (a \to v_{\mathrm{top}})$; and $M = (\overline{e_{ua}}, e_{ub}, e_{bc}, e_{ca})$ with `01`-edge $e_{ub} = (v_{\mathrm{bot}} \to b)$, `1`-edge $e_{bc} = (b \to c)$, `0`-edge $e_{ca} = (c \to a)$.
   - **Exact solutions:** Parameterized by $x \in \{0, 1\}$ with $\mathrm{rot}_S(\overline{e_L}) = 2x - 1$ (matching $D$'s $\overline{e_{o_1}}$):
     $$e_{ua} = e_{av} = 1 - x, \quad e_{ub} = x, \quad e_{bc} = 1 - 2x, \quad e_{ca} = 0.$$
   - Thus the next left edge $\overline{e_{bc}} = (c \to b)$ again has rotation $2x - 1$, so units chain seamlessly!
   - Outer rotations per copy: top path ($\overline{e_{av}}, \overline{e_{ca}}$) contributes $x - 1$; bottom edge ($\overline{e_{ub}}$) contributes $-x$.

3. **Right wall cap $S_{\mathrm{cap}}$** (1 splitter face on the final $\overline{e_{bc}}$; adds 1 vertex $p$ and 2 `01`-edges $e_{bp} = (v_{\mathrm{bot}} \to p)$, $e_{pt} = (p \to v_{\mathrm{top}})$):
   - **Exact solutions:** $e_{bp} = e_{pt} = 1 - x$; top outer ($\overline{e_{pt}}$) contributes $x - 1$, bottom outer ($\overline{e_{bp}}$) contributes $x - 1$.

4. **Boundary caps $\mathrm{fix}_0, \mathrm{fix}_1$** (1 triangle each using 1 new vertex and 2 `0`-edges; zero parallel edges!):
   - $\mathrm{fix}_0$ on $\overline{e_{\mathrm{in}}}$ of $D_{0, j}$: $-(2x - 1) + 0 + 0 = 1 \iff x_{0, j} = 0$.
   - $\mathrm{fix}_1$ on $\overline{e_{o_2}}$ of $D_{k, j}$: $(2x - 1) + 0 + 0 = 1 \iff x_{k, j} = 1$.

5. **$K$-bendable pipe $P$** (`kandinsky.tex` `Lemma~\ref{lem:1-bendable-pipe-is-pipe}`, L708–755; chain of $K = B + 2$ zig-zags, each 2 bendable boxes $B_1, B_2$ adding 4 vertices $a, b, c, d$ and 6 edges):
   - Given top edge $\overline{e_{\mathrm{top}}}$ with rotation $2x - 1$: $B_1 = (\overline{e_{\mathrm{top}}}, e_{la}, e_{ab}, e_{br})$ (`01`, `1`, `10`) and $B_2 = (\overline{e_{ab}}, e_{ac}, e_{cd}, e_{db})$ (`10`, `1`, `01`).
   - **Exact solutions:** Each zig-zag propagates $\mathrm{rot}_{B_1}(\overline{e_{\mathrm{top}}}) = \mathrm{rot}_{\mathrm{next}}(\overline{e_{cd}}) = 2x - 1$ and allows left-wall rotation $\rho_z = \mathrm{rot}(\overline{e_{ac}}) + \mathrm{rot}(\overline{e_{la}}) \in \{-1, 0, +1\}$ with right-wall rotation $-\rho_z$. Chaining $K = B + 2$ zig-zags achieves exactly $\rho_P \in [-K, K]$ on the left wall and $-\rho_P$ on the right wall, preserving $x$ independently of $\rho_P$.

6. **Monotone comparator $C_{i, j}$** (4-cycle connecting the bottom edge $\overline{e_{cd}}$ of $P_{i, j}$ to $\overline{e_{\mathrm{in}}}$ of $D_{i, j}$):
   - Edges (CW): top $\overline{e_{cd}}$ (rotation $2x_{i-1, j} - 1$), left $e_{CL} = (p_L \to D_{i,j}.s')$ (interval gadget $G[0, 2]$), bottom $\overline{e_{\mathrm{in}}}$ (rotation $1 - 2x_{i, j}$), right $e_{CR} = (D_{i,j}.s \to p_R)$ (`0`-edge).
   - **Exact solutions:** $(2x_{i-1,j} - 1) + r_{CL} + (1 - 2x_{i,j}) + 0 = 0 \iff r_{CL} = 2(x_{i, j} - x_{i-1, j}) \in [0, 2] \iff x_{i-1, j} \le x_{i, j}$.

7. **Interval gadgets $G[0, M]$, $G[M, M]$, and `01`-/`10`-edge expansion** (pure `0`-edges, zero `1`-edges):
   - An atomic `G[0, 1]` tendril replaces an edge $(u \to v)$ by a path $u - w - v$ of two `0`-edges plus a degree-1 leaf $\ell$ attached to $w$ on the *left* of $u \to v$. When all 3 corner angles $\alpha_R, \alpha_1, \alpha_2$ around $w$ are $\ge 90^\circ$, $\alpha_R + \alpha_1 + \alpha_2 = 360^\circ$ forces $\alpha_R \in \{90^\circ, 180^\circ\}$ (i.e., $\mathrm{rot}_R(w) \in \{0, 1\}$), and the opposite side receives $(2 - \alpha_1/90) + (-2) + (2 - \alpha_2/90) = -\mathrm{rot}_R(w) \in \{-1, 0\}$.
   - $G[0, M]$ chains $M$ atomic tendrils in series, giving rotation $r \in [0, M]$ on the right of $u \to v$ and $-r$ on the left.
   - $G[M, M]$ is a path of $M$ degree-2 vertices each with fixed angle $90^\circ$ ($\mathrm{rot} = +1$) on the right of $u \to v$ and $270^\circ$ ($\mathrm{rot} = -1$) on the left.
   - $G[0, 0]$ is a single `0`-edge.
   - Every `01`-edge is an atomic $G[0, 1]$ tendril; every `10`-edge is a reversed atomic $G[0, 1]$ tendril.

### 3.2. Global Grid Assembly

Create grid vertices $q_{i, j}$ ($0 \le i \le k$, $0 \le j \le n$).
- For each column $j \in \{1, \dots, n\}$ and row $i \in \{0, \dots, k\}$:
  - Place duplicator $D_{i, j}$, attach wall $W_{i, j}$ of $m_j = a_j + 2$ copies of $U_1$ followed by $S_{\mathrm{cap}}$ (ending at vertex $p_{i, j}$), and connect `0`-edges $h_{i, j}^L = (p_{i, j}, q_{i, j})$ and $h_{i, j}^R = (q_{i, j-1}, D_{i, j}.u_2)$.
  - Attach $\mathrm{fix}_0$ to $D_{0, j}.e_{\mathrm{in}}$ and $\mathrm{fix}_1$ to $D_{k, j}.e_{o_2}$.
- For each $i \in \{1, \dots, k\}$ and $j \in \{0, \dots, n\}$:
  - Place vertical interval edge $r_{i, j} = (q_{i, j} \to q_{i-1, j})$: type $G[B, B]$ for $j = 0$, $G[0, B]$ for $1 \le j \le n - 1$, and $G[0, 0]$ for $j = n$.
- For each cell $(i, j) \in \{1, \dots, k\} \times \{1, \dots, n\}$:
  - Place a $(B + 2)$-bendable pipe $P_{i, j}$ below $D_{i-1, j}.e_{o_2}$ and a comparator $C_{i, j}$ joining $P_{i, j}$'s bottom edge to $D_{i, j}.e_{\mathrm{in}}$.
  - This splits cell $(i, j)$ into two inner faces: $F^L_{i, j}$ (between $r_{i, j-1}$ and $P_{i, j} \cup C_{i, j}$) and $F^R_{i, j}$ (between $P_{i, j} \cup C_{i, j}$ and $r_{i, j}$).
- All vertices outside the atomic tendrils have fixed angles matching their grid incidence (all $90^\circ$ or $180^\circ$ inside inner faces, and $90^\circ/180^\circ/270^\circ$ on the outer face; exact corner rotations listed in `verify.py` and verified to satisfy $\sum \mathrm{rot}_f(v) = 2\deg(v) - 4$ at every vertex and $V - E + F = 2$).

### 3.3. Reduction to Kandinsky Bend Minimization ($G'$)

Let $G$ denote the fully expanded simple plane graph (only `0`-edges and `1`-edges, where every `01`-/`10`-edge and $G[0, M]$ is expanded into atomic tendrils with degree-3 vertices $W_{\mathrm{tend}}$ and degree-1 leaves $L_{\mathrm{tend}}$, and all other vertices form $V_{\mathrm{fix}}$). Notice by direct inspection of Section 3.1–3.2:
- **Every vertex of $G$ is incident to at most one `1`-edge**, and **no vertex in $W_{\mathrm{tend}} \cup L_{\mathrm{tend}}$ is incident to any `1`-edge**.

Construct $G'$ from $G$ (following `kandinsky.tex` L1486–1625):
1. For each $v \in V_{\mathrm{fix}}$ and each incident face corner of fixed angle $\alpha \in \{90^\circ, 180^\circ, 270^\circ, 360^\circ\}$, attach $\alpha / 90^\circ$ nested corner blockers $B_4$ of depth $4$ side-by-side inside that corner (total depth $16$ at $v$).
2. For each $w \in W_{\mathrm{tend}}$ (degree $3$, three corners), attach one $B_4$ in each of its three corners (total depth $12$ at $w$).
3. For each $\ell \in L_{\mathrm{tend}}$ (degree $1$, one $360^\circ$ corner), attach one $B_4$ (total depth $4$ at $\ell$, ensuring $\delta(G') \ge 2$).
4. Replace every `1`-edge $e = (u, v) \in E_1(G)$ by the one-bend gadget $\Gamma$ (`kandinsky.tex` L1360–1368).

Let $D_{\mathrm{tot}} = 16|V_{\mathrm{fix}}| + 12|W_{\mathrm{tend}}| + 4|L_{\mathrm{tend}}|$ be the total depth of all nested corner blockers, and set the bend budget to
$$\beta = 2 D_{\mathrm{tot}} + 3 |E_1(G)|.$$

**Size and running time.** Each column $j$ has $O(k(a_j + B))$ vertices and edges, so $|V(G)| + |E(G)| = O(k(nB + \sum_j a_j)) = O(k^2 B)$, and each $B_4$ and $\Gamma$ has constant size, so $|V(G')| + |E(G')| = O(k^2 B)$ — strictly polynomial in the unary input size. Notice $\max_v \deg_{G'}(v) \le 4 + 2 + 32 = 38$ (a fixed-angle degree-4 vertex of $G$ has no `1`-edge, while a degree-4 vertex in $D_{i,j}$ or $C_{i,j}$ with one `1`-edge gets $+2$ from $\Gamma$ and $+32$ from its four $B_4$ blockers).

---

## 4. Exact Correctness Proof

### 4.1. Face Equations in $G$

In any orthogonal $01$-representation of $G$:
- By Section 3.1 (1)–(4), every row $i \in \{0, \dots, k\}$ and column $j \in \{1, \dots, n\}$ encodes a single bit $x_{i, j} \in \{0, 1\}$, with $x_{0, j} = 0$ and $x_{k, j} = 1$.
- By Section 3.1 (6), $x_{i-1, j} \le x_{i, j}$ and $r_{CL}(i, j) = 2(x_{i, j} - x_{i-1, j}) \in [0, 2]$ for all $1 \le i \le k, 1 \le j \le n$.
- By Section 3.1 (7), each vertical edge $r_{i, j}$ has rotation $r_{i, j} \in [0, B]$ on its right ($F^R_{i, j}$), with $r_{i, 0} = B$ and $r_{i, n} = 0$.
- **Left cell face $F^L_{i, j}$:** Boundary walk (CW) traverses $\overline{r_{i, j-1}}$ ($-r_{i, j-1}$), $h_{i, j}^R$ ($0$), $\overline{e_{s'u_2}}$ ($0$), $\overline{e_{CL}}$ ($-2(x_{i, j} - x_{i-1, j})$), left wall of $P_{i, j}$ ($+\rho_{i, j}$), $\overline{h_{i-1, j}^R}$ ($0$). Its six vertex corner rotations are $q_{i, j-1}(+1)$, $D_{i, j}.u_2(+1)$, $D_{i, j}.s'(+1)$, $p_L(0)$, $D_{i-1, j}.u_2(+1)$, $q_{i-1, j-1}(+1)$ (sum $= 5$, all internal pipe corners $0$). Setting total rotation $= 4$ yields:
  $$\rho_{i, j} = r_{i, j-1} + 2(x_{i, j} - x_{i-1, j}) - 1.$$
  Since $r_{i, j-1} \in [0, B]$ and $x_{i, j} - x_{i-1, j} \in \{0, 1\}$, we always have $\rho_{i, j} \in [-1, B + 1] \subseteq [-(B + 2), B + 2]$, so $P_{i, j}$ admits a valid representation iff $\rho_{i, j}$ satisfies this equation (Section 3.1 (5)).
- **Right cell face $F^R_{i, j}$:** Boundary walk (CW) traverses:
  - right wall of $P_{i, j}$: $-\rho_{i, j} = -r_{i, j-1} - 2(x_{i, j} - x_{i-1, j}) + 1$;
  - $\overline{e_{CR}}$ ($0$) and $\overline{e_{v_1s}}$ of $D_{i, j}$ ($-x_{i, j}$);
  - top of $W_{i, j}$ ($m_j$ copies of $U_1$ plus $S_{\mathrm{cap}}$): $m_j(x_{i, j} - 1) + (x_{i, j} - 1) = (m_j + 1)x_{i, j} - (m_j + 1)$;
  - $h_{i, j}^L$ ($0$), $r_{i, j}$ ($+r_{i, j}$), $\overline{h_{i-1, j}^L}$ ($0$);
  - bottom of $W_{i-1, j}$ ($S_{\mathrm{cap}}$ plus $m_j$ copies of $U_1$): $(x_{i-1, j} - 1) - m_j x_{i-1, j} = -(m_j - 1)x_{i-1, j} - 1$;
  - $\overline{e_{tu_1}}$ ($0$) and $\overline{e_{v_2t}}$ of $D_{i-1, j}$ ($-x_{i-1, j}$).
  Its vertex corner rotations sum to $5 + m_j$ (from $D_{i,j}.s(+1)$, $q_{i,j}(+1)$, $q_{i-1,j}(+1)$, $p_{i-1,j}(+1)$, $D_{i-1,j}.t(+1)$, and $m_j$ copies of $+1$ at each $U_1$'s `cur_bot` vertex on the bottom of $W_{i-1,j}$; all remaining corners are $0$). Summing edges and vertices:
  - Coefficient of $x_{i, j}$: $-2 - 1 + (m_j + 1) = m_j - 2 = a_j$.
  - Coefficient of $x_{i-1, j}$: $+2 - (m_j - 1) - 1 = -(m_j - 2) = -a_j$.
  - Constant term: $+1 - (m_j + 1) - 1 + (5 + m_j) = 4$.
  Setting total rotation $= 4$ cancels the $4$ identically and leaves:
  $$r_{i, j} - r_{i, j-1} + a_j(x_{i, j} - x_{i-1, j}) = 0 \iff r_{i, j} = r_{i, j-1} - a_j(x_{i, j} - x_{i-1, j}).$$
- **Outer face:** By the combinatorial Euler identity, since all inner faces sum to $+4$, every edge has opposite rotations on its two sides, and every vertex satisfies $\sum \mathrm{rot}_f(v) = 2\deg(v) - 4$, the outer face rotation sum equals $4(F - 1) - \sum_v (2\deg(v) - 4) = 4(V - E + F - 1) - 4 \cdot 2 = -4$ automatically! (Wait: check sign: $\sum_{\text{all } f} \mathrm{rot}(f) = \sum_v (2\deg(v) - 4) = 4E - 4V$. Since $V - E + F = 2$, $4E - 4V = 4(F - 2) = 4(F - 1) - 4$. Subtracting $4(F - 1)$ for all inner faces gives exactly $-4$ for the outer face!)

### 4.2. Equivalence for $G$

- **($\Rightarrow$ Completeness):** Given a packing $b : \{1, \dots, n\} \to \{1, \dots, k\}$ with $\sum_{j: b(j)=i} a_j = B$, set $x_{i, j} = \mathbf{1}[i \ge b(j)]$ and $r_{i, j} = B - \sum_{t \le j : b(t) = i} a_t \in [0, B]$. Then $x_{0, j} = 0$, $x_{k, j} = 1$, $x_{i-1, j} \le x_{i, j}$, $r_{i, 0} = B$, $r_{i, n} = 0$, $r_{i, j} = r_{i, j-1} - a_j(x_{i, j} - x_{i-1, j})$, and $\rho_{i, j} = r_{i, j-1} + 2(x_{i, j} - x_{i-1, j}) - 1 \in [-1, B + 1] \subseteq [-(B + 2), B + 2]$. By Section 3.1 (1)–(7) and Section 4.1, every gadget and face realizes a valid orthogonal $01$-representation of $G$ (with every `01`-/`10`-edge and interval gadget expanded into `0`-bend atomic tendrils).
- **($\Leftarrow$ Soundness):** Given any valid orthogonal $01$-representation of $G$, extract $x_{i, j} \in \{0, 1\}$ from $D_{i, j}$ and $r_{i, j} \in [0, B]$ from the vertical interval edges. By $\mathrm{fix}_0, \mathrm{fix}_1$, and $C_{i, j}$, we have $0 = x_{0, j} \le x_{1, j} \le \dots \le x_{k, j} = 1$ for every $j$, so there is a unique bin $b(j) \in \{1, \dots, k\}$ with $x_{i, j} - x_{i-1, j} = \mathbf{1}[i = b(j)]$. By Section 4.1, telescoping $r_{i, j} - r_{i, j-1} = -a_j(x_{i, j} - x_{i-1, j})$ from $j = 1$ to $n$ gives
  $$0 = r_{i, n} = r_{i, 0} - \sum_{j : b(j) = i} a_j = B - \sum_{j : b(j) = i} a_j \implies \sum_{j : b(j) = i} a_j = B$$
  for every $i \in \{1, \dots, k\}$.

### 4.3. Equivalence for Kandinsky Bend Minimization ($G'$, Budget $\beta = 2 D_{\mathrm{tot}} + 3|E_1(G)|$)

- **($\Rightarrow$ Completeness):** Given an orthogonal $01$-representation of $G$, draw each depth-$4$ nested corner blocker $B_4$ blocking one $90^\circ$ corner with $2 \cdot 4 = 8$ bends (at most $1$ bend per edge; `kandinsky.tex` L1346–1350), replace each `1`-edge by the $3$-bend drawing of $\Gamma$ blocking no corner of its degree-3 endvertex (`kandinsky.tex` `fig/one-bend-gadget`a, at most $1$ bend per edge), and keep all `0`-edges at $0$ bends. At every $v \in V_{\mathrm{fix}}$, the $\alpha/90^\circ$ nested blockers fill each fixed corner of angle $\alpha$ (using $0^\circ$ gaps satisfied by the end-bends of the outermost $B_1$ layers); at every $w \in W_{\mathrm{tend}}$, one $B_4$ blocks one corner in each of its three angles $\alpha_R, \alpha_1, \alpha_2 \in \{90^\circ, 180^\circ\}$; at every $\ell \in L_{\mathrm{tend}}$, one $B_4$ blocks one corner of its $360^\circ$ angle (leaving a $270^\circ$ gap and a $0^\circ$ gap satisfied by $B_4$'s end-bend). Total bends $= 2 D_{\mathrm{tot}} + 3|E_1(G)| = \beta$, with $b = 1$ bend per edge and no empty faces.
- **($\Leftarrow$ Soundness):** Consider any Kandinsky representation $\mathcal{K}$ of $G'$ with at most $\beta = 2 D_{\mathrm{tot}} + 3|E_1(G)|$ bends (whether $b = 1$ or unbounded, and whether empty faces are forbidden or allowed). Apply the charging argument of `kandinsky.tex` L1558–1595:
  - For each nested corner blocker $B_d$ ($d = 4$) that blocks a corner of its attachment vertex, charge $2d = 8$ (at most its bend count by `Lemma~\ref{lem:corner-blocker-lower-bound}` + L1346–1350).
  - For each $B_d$ ($d = 4$) that blocks no corner of its attachment vertex, all $4$ nested layers fail to block a corner, so it has at least $3d = 12$ bends (`Lemma~\ref{lem:corner-blockers-no-corner-three-bends}` + L1346–1350). Charge $2d + 1 = 9$ to $B_d$, reserving $d - 1 = 3$ spare bends.
  - For each one-bend gadget $\Gamma$: if it has $\ge 4$ bends, charge $4$; if it blocks no corner of its degree-3 endvertex $v$, it has at least $3$ bends (`Lemma~\ref{lem:one-bend-gadget-3-bends}`, and by `kandinsky.tex` L1619–1625 even if empty faces are allowed) and we charge $3$; if it blocks at least one corner of $v$, then since $v \in V_{\mathrm{fix}}$ has $4$ corners and $4$ attached $B_4$ blockers (in disjoint face slots around $v$), at least one $B_4$ at $v$ blocks no corner and contributes its $3$ spare bends to pay charge $3$ for $\Gamma$. Because every vertex of $G$ is incident to at most one `1`-edge, no two gadgets $\Gamma$ share $v$, so spare bends are never double-counted.
  - For each remaining `0`-edge, charge its exact number of bends.
  Since every $B_d$ is charged $\ge 2d$, every $\Gamma$ is charged $\ge 3$, and the budget is $2 D_{\mathrm{tot}} + 3|E_1(G)|$, equality holds everywhere:
  1. Every $B_4$ blocks a corner of its attachment vertex. Thus every fixed-angle vertex $v \in V_{\mathrm{fix}}$ satisfies $\alpha_{\mathrm{actual}} \ge \alpha_{\mathrm{fixed}}$ in every corner, and since the angles sum to $360^\circ$, every angle equals its fixed value (no $0^\circ$ angles); and every tendril vertex $w \in W_{\mathrm{tend}}$ has all three angles $\ge 90^\circ$, hence $\alpha_R \in \{90^\circ, 180^\circ\}$ and $\mathrm{rot}_R(w) \in \{0, 1\}$.
  2. Every $\Gamma$ blocks no corner of its degree-3 endvertex, has exactly $3$ bends, and has bending path rotation $|\mathrm{rot}(\pi)| = 1$ (by `Lemma~\ref{lem:one-bend-gadget-3-bends}`).
  3. Every `0`-edge has $0$ bends.
  Removing all $B_4$ blockers and replacing each $\Gamma$ by a single `1`-bend edge recovers a valid orthogonal $01$-representation of $G$, hence by Section 4.2 a valid packing of $(k, B, a_1, \dots, a_n)$.

---

## 5. Branchwidth Proof: $\mathrm{bw}(G') \le k + 7$

A branch decomposition of a graph $H$ is a subcubic tree $T$ whose leaves are in bijection with $E(H)$; the order of a tree edge $e$ splitting $E(H) = A \sqcup B$ is $|V(A) \cap V(B)|$, and $\mathrm{bw}(H)$ is the minimum max-order over all $T$.

**Block sequence.** Decompose $G$ (before expanding `01`-/`10`-edges, `1`-edges, and attaching $B_4$'s) as a caterpillar spine over the following ordered sequence of edge blocks:
$$r_{1,0}, \dots, r_{k,0}, \quad \text{then for } j = 1, \dots, n \text{ and } i = 0, \dots, k: \quad \bigl(\mathrm{row}_{i,j},\; [P_{i,j},\; C_{i,j},\; r_{i,j}]_{i \ge 1}\bigr),$$
where $\mathrm{row}_{i,j}$ consists of the $9$ edges of $D_{i,j}$, followed by the $m_j$ wall units of $W_{i,j}$ left-to-right plus $S_{\mathrm{cap}}$, followed by $h_{i,j}^L$ and $h_{i,j}^R$ (and $\mathrm{fix}_0$ / $\mathrm{fix}_1$ when $i = 0$ / $i = k$). Each block is hung off the main caterpillar spine as its own left-deep caterpillar subtree.

**Spine cut sizes (every edge of the main spine):**
- After $r_{1..i, 0}$: $\{q_{0,0}, \dots, q_{i,0}\}$ — size $i + 1 \le k + 1$.
- Before $\mathrm{row}_{0, j}$: $\{q_{0, j-1}, \dots, q_{k, j-1}\}$ — size $k + 1$.
- Before $\mathrm{row}_{i, j}$ ($i \ge 1$): $\{q_{0, j}, \dots, q_{i-1, j}\} \cup \{q_{i, j-1}, \dots, q_{k, j-1}\} \cup \{D_{i-1, j}.u_2, D_{i-1, j}.v_2\}$ — size $i + (k - i + 1) + 2 = k + 3$ (note $q_{i-1, j-1}$ was already retired by $h_{i-1, j}^R$ inside $\mathrm{row}_{i-1, j}$!).
- After $\mathrm{row}_{0, j}$: $\{q_{0, j}, q_{1, j-1}, \dots, q_{k, j-1}, D_{0, j}.u_2, D_{0, j}.v_2\}$ — size $k + 3$.
- After $\mathrm{row}_{i, j}$ ($i \ge 1$): $\{q_{0, j}, \dots, q_{i, j}\} \cup \{q_{i+1, j-1}, \dots, q_{k, j-1}\} \cup \{D_{i-1, j}.u_2, D_{i-1, j}.v_2, D_{i, j}.s, D_{i, j}.s'\} \cup (\{D_{i, j}.u_2, D_{i, j}.v_2\} \text{ if } i < k)$ — size $\le (i+1) + (k-i) + 6 = k + 7$.
- After $P_{i, j}$ ($i \ge 1$): replaces $\{D_{i-1, j}.u_2, D_{i-1, j}.v_2\}$ by $\{p_L, p_R\}$ — size $\le k + 7$.
- After $C_{i, j}$ or $r_{i, j}$ ($i \ge 1$): retires $\{p_L, p_R, D_{i, j}.s, D_{i, j}.s'\}$ — size $\le k + 3$.

**Internal cut sizes inside each block subtree** (separating a prefix of the block from its suffix union its external attachment vertices):
- Inside $\mathrm{row}_{i, j}$: external boundary is $\{q_{i, j-1}, q_{i, j}, s, s', u_2, v_2\}$ (plus $u_2, v_2$ of $D_{i-1,j}$ are strictly outside!). During $D_{i,j}$ (9 edges), only the 7 vertices of $D_{i,j}$ appear ($\le 7$); during wall unit $U_1$, only $\{s, s', u_2, v_2\}$ plus at most $4$ wall-frontier vertices appear ($\le 8$); at $h_{i,j}^L$, $\{s, s', u_2, v_2, q_{i,j}\}$ ($5$); at $h_{i,j}^R$, $\{q_{i,j-1}, u_2\}$ ($2$). Total $\le 8 \le k + 7$ (for $k \ge 2$).
- Inside $P_{i, j}$: $\{u_2, v_2\}$ plus at most $4$ zig-zag frontier vertices $\le 6 \le k + 7$.
- Inside $C_{i, j}$: $\{p_L, p_R, s, s'\}$ plus at most $2$ tendril path vertices $\le 6 \le k + 7$.
- Inside $r_{i, j}$: $\{q_{i-1, j}, q_{i, j}\}$ plus at most $2$ path vertices $\le 4 \le k + 7$.

**Splicing gadget replacements and corner blockers.**
- Each atomic `G[0, 1]` tendril with fake edge $uv$ has $\mathrm{bw}(G[0, 1] + uv) = 2$ (verified in `verify.py` Suite 3).
- Each one-bend gadget $\Gamma$ with fake edge $uv$ has $\mathrm{bw}(\Gamma + uv) = 3$ (explicit caterpillar of width $3$ verified in `verify.py` Suite 3).
- Replacing a leaf edge $uv$ in $T$ by $T_{H + uv} \setminus \{uv\}$ keeps every existing cut order unchanged and introduces only internal cuts of order $\le \mathrm{bw}(H + uv) \le 3$.
- Each elementary corner blocker $B_1$ (5 vertices $\{v, s, t, u, w\}$, 6 edges — isomorphic to $K_{2,3}$) has $\mathrm{bw}(B_1) = 2$, and hanging any $B_1$ off an edge incident to its attachment vertex $v$ adds a bridge cut $\{v\}$ of order $1$ and internal cuts of order $\le 3$ (at most $\{v, s, t\}$).

Therefore, for **every** normalized instance $(k, B, a_1, \dots, a_n)$ with $k \ge 2$,
$$\mathrm{bw}(G') \le \max(k + 7, 3) = k + 7.$$
Hence any $\mathsf{FPT}$ algorithm running in $f(\mathrm{bw}(G')) \cdot |G'|^{O(1)}$ time would solve Unary Bin Packing in $f(k + 7) \cdot (kB)^{O(1)}$ time, contradicting $\mathsf{W}[1]$-hardness of Unary Bin Packing (Jansen–Kratsch–Marx–Schlotter 2013). $\square$

---

## 6. Verification Receipt

Exact pure-stdlib, zero-float, zero-true-div, zero-pow script: [`verify.py`](verify.py). (Uses exact `//` only on integers known to be even or multiples of `90`.)

Command: `.venv/bin/python -B -W error -u targets/blasius-1405.2300-kandinsky-branchwidth/verify.py` (exit `0`, `AST_BAD=[]`):
- **Suite 1 (PASS):** Exhaustive integer enumeration confirms the exact solution sets of all $7$ gadgets ($D$, $U_1$, $S_{\mathrm{cap}}$, $\mathrm{fix}_0/\mathrm{fix}_1$, zig-zag, $C_{i, j}$, expanded $G[0, 1]$).
- **Suite 2 (PASS):** Fully expanded simple plane graph $G$ passes Euler $V - E + F = 2$, vertex angle sums, $\max_{v} \#\{\text{incident } 1\text{-edges}\} = 1$, and all Kandinsky properties (1)–(5) on $5$ YES instances (`(2,3,[1,2,3])`, `(2,4,[1,3,2,2])`, `(3,3,[1,1,1,2,2,2])`, `(3,5,[1,2,3,4,5])`, `(3,5,[3,3,3,2,2,2])`), while $4$ NO instances (`(2,3,[2,2,2])`, `(2,5,[3,3,4])`, `(3,4,[3,3,3,3])`, `(3,7,[5,5,5,3,3])`) have $0$ solutions.
- **Suite 3 (PASS):** Explicit subcubic branch decompositions verify $\mathrm{bw}(B_1) = 2$, $\mathrm{bw}(G[0,1]+uv) = 2$, $\mathrm{bw}(\Gamma+uv) = 3$, and exact $\mathrm{bw}(G) \le k + 7$ for $k = 2$ ($9$), $k = 3$ ($10$), $k = 4$ ($11$), $k = 5$ ($12$).
- **Suite 4 (PASS):** Fully expanded Kandinsky graph $G'$ for `(2, 3, [1, 2, 3])` ($V' = 41\,994$, $E' = 62\,837$, $F' = 20\,845$, $\delta \ge 2$, $\Delta = 38$, $b = 1$) satisfies all properties (1)–(5) with exactly $20\,529 = 2 \cdot 10\,080 + 3 \cdot 123 = 2 D_{\mathrm{tot}} + 3 |E_1(G)|$ bends.
- **Suite 5 (PASS):** `AST_BAD=[]` (pure exact integer arithmetic).

## References

1. T. Bläsius, G. Brückner, and I. Rutter, *"Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model"*, `arXiv:1405.2300v1` (*ESA 2014*, `doi:10.1007/978-3-662-44777-2_14`).
2. K. Jansen, S. Kratsch, D. Marx, and I. Schlotter, *"Bin packing with fixed number of bins revisited"*, *Journal of Computer and System Sciences* **79**(1):39–49 (2013), `doi:10.1016/j.jcss.2012.04.004`.

# General (DAG-like) Resolution Complexity of `ARROWS` ($\psi_n$)

**Primary Source:** Dmitry Itsykson, Anna Malova, Vsevolod Oparin, and Dmitry Sokolov, *Tree-like resolution complexity of two planar problems*, `arXiv:1412.1124v1` (December 2014), §1 (`parts/intro.tex`, lines 12–23), §2 (`parts/prelim.tex`), §3.2 (`parts/arrows.tex`), §4 (`parts/ppad.tex`, lines 29–44), and Appendix A (`parts/appendix.tex`).

**Scope & Prior-Art Disclosure:** `arXiv:1412.1124v1` introduced two planar $\mathsf{PPAD}$-related CSP contradictions—`2D-SPERNER` ($\phi_n$) and `ARROWS` ($\psi_n$)—proved tree-like resolution bounds $S_T(\phi_n) = 2^{\Theta(n)}$ and $S_T(\psi_n) = 2^{\Theta(n)}$, and left open their general (DAG-like) resolution complexity. On 2026-11-07, `jscul/knotlab` (`COUNT-NOTE-20261107-001A`, `https://github.com/jscul/knotlab/blob/main/proofs/COUNT-NOTE-20261107-001A/COUNT-NOTE-20261107-001A-P001_the_spheres_count_written_out/proof.md`, Theorem C) proved general resolution lower bounds (width $\Omega(n)$ and size $2^{\Omega(n)}$) for `2D-SPERNER` ($\phi_n$), while not addressing `ARROWS` ($\psi_n$) at all. Moreover, `2D-SPERNER` lower bounds do not imply `ARROWS` lower bounds (Lemma 4.1 of `arXiv:1412.1124v1` reduces `ARROWS` $\to$ `2D-BROUWER` in the opposite direction). Accordingly, **we make no novelty claim for `2D-SPERNER` ($\phi_n$)**; Theorems 1 and 2 below apply strictly to **`ARROWS` ($\psi_n$)**, settling its unconditional general (DAG-like) resolution width $\Theta(n)$ and size $2^{\Theta(n)}$.

---

## 1. Exact Definitions and Main Theorems

### 1.1 The `ARROWS` CSP ($\psi_n$)

For an integer $n \ge 2$, let $B_n = \{0, 1, \dots, n-1\}^2$ be the $n \times n$ grid of cells, and let $G_n = (B_n, E_n)$ be the 4-connected grid graph with edges $E_n = \{\{u, v\} \subset B_n : \|u - v\|_1 = 1\}$. Let $\partial B_n = \{(x, y) \in B_n : x \in \{0, n-1\} \text{ or } y \in \{0, n-1\}\}$ denote the boundary of $B_n$.

Identify the 8-direction arrow alphabet $W = \{\rightarrow, \nearrow, \uparrow, \nwarrow, \leftarrow, \swarrow, \downarrow, \searrow\}$ with $\mathbb{Z}_8 = \{0, 1, 2, 3, 4, 5, 6, 7\}$ in counter-clockwise $45^\circ$ order ($0 = \rightarrow$, $1 = \nearrow$, $2 = \uparrow$, $3 = \nwarrow$, $4 = \leftarrow$, $5 = \swarrow$, $6 = \downarrow$, $7 = \searrow$). The constraints of `ARROWS` ($\psi_n$) are:

1. **Adjacency constraints:** For every edge $\{u, v\} \in E_n$, the arrows at $u$ and $v$ differ by at most $45^\circ$:
   $$(f(u) - f(v)) \bmod 8 \in \{0, 1, 7\}.$$
2. **Boundary constraints:** `arXiv:1412.1124v1` uses two closely related boundary conventions:
   - **Strict-inward boundary** $\psi_n^{\mathrm{strict}}$ (§4, `parts/ppad.tex` lines 34–39): for every $v = (x, y) \in B_n$, $f(v) \in A^{\mathrm{strict}}(v)$, where $A^{\mathrm{strict}}(v) \subseteq \mathbb{Z}_8$ is the intersection of:
     - $\{1, 2, 3\}$ if $y = 0$ (bottom),
     - $\{3, 4, 5\}$ if $x = n - 1$ (right),
     - $\{5, 6, 7\}$ if $y = n - 1$ (top),
     - $\{7, 0, 1\}$ if $x = 0$ (left),
     and $\mathbb{Z}_8$ for interior cells. (At the four corners, $A^{\mathrm{strict}}$ is the singleton $\{1\}$ at $(0,0)$, $\{3\}$ at $(n-1,0)$, $\{5\}$ at $(n-1,n-1)$, and $\{7\}$ at $(0,n-1)$.)
   - **Weak non-outward boundary** $\psi_n^{\mathrm{weak}}$ (§3.2, `parts/arrows.tex` line 10 and Appendix A, `parts/appendix.tex` line 37): arrows on $\partial B_n$ do not point outside the square, so $A^{\mathrm{weak}}(v)$ is the intersection of $\{0,1,2,3,4\}$ if $y = 0$, $\{2,3,4,5,6\}$ if $x = n-1$, $\{4,5,6,7,0\}$ if $y = n-1$, and $\{6,7,0,1,2\}$ if $x = 0$.

Notice that $A^{\mathrm{strict}}(v) \subseteq A^{\mathrm{weak}}(v)$ for every $v \in B_n$. Our lower bounds hold simultaneously for **any** boundary specification $A(v)$ satisfying $A^{\mathrm{strict}}(v) \subseteq A(v) \subseteq A^{\mathrm{weak}}(v)$ for all $v \in B_n$ (in particular, both $\psi_n^{\mathrm{strict}}$ and $\psi_n^{\mathrm{weak}}$).

### 1.2 General (DAG-like) Resolution over Arbitrary Per-Cell Encodings

Our lower bounds hold simultaneously for **Baker's CSP nogood resolution** (`arXiv:1412.1124v1` §2) and for **Boolean DAG-like Resolution** (with or without weakening) over **any per-cell Boolean encoding** of $\psi_n$:

- **Per-cell Boolean encoding:** Each cell $v \in B_n$ owns a disjoint finite set of Boolean variables $X_v$ and an encoding map $\alpha_v : \mathbb{Z}_8 \to \{0, 1\}^{X_v}$. Standard instances include:
  - *Unary (direct) encoding:* $|X_v| = 8$, with $\alpha_v(a)_b = \mathbf{1}[a = b]$ ($8n^2$ variables).
  - *3-bit binary encoding:* $|X_v| = 3$, with $\alpha_v(a)$ the 3-bit binary representation of $a \in \{0,\dots,7\}$ ($3n^2$ variables).
  Every full arrow assignment $f : B_n \to \mathbb{Z}_8$ induces the Boolean assignment $\alpha(f) \in \{0, 1\}^{\bigcup_v X_v}$ given by $\alpha(f)|_{X_v} = \alpha_v(f(v))$.
- **Axioms:** A CNF encoding of $\psi_n$ consists of clauses of two types:
  - *Single-cell axioms* on a cell $v \in B_n$: clauses $C$ over $X_v$ satisfied by $\alpha_v(a)$ for every $a \in A(v)$ (this covers domain clauses $\bigvee_{a=0}^7 x_{v,a}$, at-most-one clauses $\neg x_{v,a} \lor \neg x_{v,b}$, and boundary clauses).
  - *Edge axioms* on an edge $\{u, v\} \in E_n$: clauses $C$ over $X_u \cup X_v$ satisfied by $(\alpha_u(a), \alpha_v(b))$ for every $(a, b) \in A(u) \times A(v)$ with $(a - b) \bmod 8 \in \{0, 1, 7\}$.
- **Baker's CSP nogood resolution** (`arXiv:1412.1124v1` §2): Clauses are nogoods $\neg(v_1 = a_1 \land \dots \land v_\ell = a_\ell) \equiv \bigvee_{i=1}^\ell [f(v_i) \neq a_i]$; axioms are boundary nogoods $\neg(v = a)$ ($a \notin A(v)$) and edge nogoods $\neg(u = a \land v = b)$ ($\{u,v\} \in E_n$, $(a-b)\bmod 8 \notin \{0,1,7\}$); the resolution rule derives $\neg(\bigwedge_{a \in \mathbb{Z}_8} \beta_a)$ from $\{\neg(v^* = a \land \beta_a)\}_{a \in \mathbb{Z}_8}$. (We identify a nogood with the corresponding negative-literal clause over the unary encoding $X_v$.)
- **Refutation, size, and width:** A general (DAG-like) resolution refutation $\Pi = (C_1, \dots, C_S)$ ends with $C_S = \bot$, where each $C_i$ is an axiom, a weakening of an earlier clause ($C_j \subseteq C_i$, $j < i$), a binary Boolean resolvent of two earlier clauses on a variable in $X_{v^*}$ for a single cell $v^*$, or (in Baker's CSP resolution) an 8-ary CSP resolvent of 8 earlier nogoods on a single cell $v^*$. The **size** is $S(\Pi) = S$. The **vertex-width** $w_{\mathrm{cell}}(C)$ of a clause $C$ is the number of distinct cells $v \in B_n$ for which $C$ contains at least one literal from $X_v$; clearly the standard literal-width satisfies $w_{\mathrm{lit}}(C) \ge w_{\mathrm{cell}}(C)$.

### 1.3 Main Theorems

**Theorem 1 (Optimal General Resolution Width of `ARROWS`).** *Let $\psi_n$ be `ARROWS` on the $n \times n$ grid (under $\psi_n^{\mathrm{strict}}$, $\psi_n^{\mathrm{weak}}$, or any intermediate boundary $A^{\mathrm{strict}} \subseteq A \subseteq A^{\mathrm{weak}}$) in Baker's CSP resolution or any per-cell Boolean CNF encoding. For every $n \ge 72$, every general (DAG-like) resolution refutation $\Pi$ of $\psi_n$ contains a clause of vertex-width (and hence literal-width) at least*
$$w_{\mathrm{cell}}(\Pi) \ge \left\lfloor \frac{n}{72} \right\rfloor = \Omega(n).$$
*Combined with the $O(n)$ depth upper bound of `arXiv:1412.1124v1` Corollary 3.1 (for Baker's CSP, unary CNF, and 3-bit binary CNF), the general resolution width satisfies $W(\psi_n) = \Theta(n)$.*

**Theorem 2 (Tight Exponential General DAG-like Resolution Size of `ARROWS`).** *Under the same hypotheses as Theorem 1, for every $n \ge 600$, every general (DAG-like) resolution refutation $\Pi$ of $\psi_n$ (with or without weakening) has size at least*
$$S(\Pi) \ge \left(\frac{22200}{22199}\right)^{\max\!\left(0,\; \left\lceil \frac{\lfloor n/600 \rfloor - 576}{3613} \right\rceil\right)}.$$
*In particular, for all $n \ge 346{,}200$,*
$$S(\Pi) \ge 2^{\frac{\lfloor n/600 \rfloor - 576}{55{,}640{,}200}} = 2^{\Omega(n)}.$$
*Combined with the $2^{O(n)}$ tree-like upper bound of `arXiv:1412.1124v1` Corollary 3.1, the general DAG-like resolution size satisfies $S(\psi_n) = 2^{\Theta(n)}$.*

**Proof Architecture:** Our proof is 100% hand-proved and elementary, requiring **zero trigonometry, zero floating-point arithmetic, and zero computer-assisted geometry**. It combines four ingredients: (i) an exact axis-aligned 8-ray cut system around a single-cell vortex $z$ on $G_n - z$, yielding a 6-line algebraic exact slope-1 distance bound $d_z(p, q) \ge \|p - q\|_1 - 4$; (ii) a forced common boundary sheet $s_\partial$ with gauge-invariant boundary windows $W_z(b) \subseteq [-2, 2]$ and explicit integer single-step gauge shifts $\psi \in \{-1, 0, +1\}$; (iii) semantic projection onto the product space $\mathcal{A}^{\mathrm{strict}} = \prod_{v \in B_n} A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ that automatically eliminates dead boundary-adjacent literals across all encodings and both boundary conventions; and (iv) 1-vertex islands with Dantchev–Riis local random restrictions and Atserias–Dalmau existential pebble games.

---

## 2. Axis-Aligned 8-Ray Cut System and Exact Distance Lemmas

Fix $n \ge 30$ and an interior vortex cell $z = (x_z, y_z) \in B_n$ with $1 \le x_z, y_z \le n - 2$. Write $g(t) := \max(-1, \min(1, t)) \in \{-1, 0, +1\}$ for $t \in \mathbb{Z}$.

### 2.1 Developed Frame $\phi_z$ and Edge Shifts $\tau_z$

Define the **developed frame** $\phi_z : B_n \setminus \{z\} \to \mathbb{Z}_8$ according to the signs of $(\Delta x, \Delta y) = (x - x_z, y - y_z)$:

| Sector of $(x, y) \in B_n \setminus \{z\}$ | $\phi_z(x, y) \in \mathbb{Z}_8$ | Arrow |
|---|---|---|
| $\Delta x > 0,\ \Delta y < 0$ (SE quadrant) | $3$ | $\nwarrow$ |
| $\Delta x > 0,\ \Delta y = 0$ (East ray) | $4$ | $\leftarrow$ |
| $\Delta x > 0,\ \Delta y > 0$ (NE quadrant) | $5$ | $\swarrow$ |
| $\Delta x = 0,\ \Delta y > 0$ (North ray) | $6$ | $\downarrow$ |
| $\Delta x < 0,\ \Delta y > 0$ (NW quadrant) | $7$ | $\searrow$ |
| $\Delta x < 0,\ \Delta y = 0$ (West ray) | $0$ | $\rightarrow$ |
| $\Delta x < 0,\ \Delta y < 0$ (SW quadrant) | $1$ | $\nearrow$ |
| $\Delta x = 0,\ \Delta y < 0$ (South ray) | $2$ | $\uparrow$ |

Define the **cut shift** $\tau_z(u \to v) \in \{-1, 0, +1\}$ on every directed edge $(u \to v)$ of $G_n - z$ by the eight axis-aligned dual rays emanating from the 8-cycle around $z$:

- **East rays 1, 2 ($x \ge x_z + 1$, vertical):** $\tau_z((x, y_z-1) \to (x, y_z)) = \tau_z((x, y_z) \to (x, y_z+1)) = +1$, and $-1$ on the reverse edges.
- **North rays 3, 4 ($y \ge y_z + 1$, horizontal):** $\tau_z((x_z+1, y) \to (x_z, y)) = \tau_z((x_z, y) \to (x_z-1, y)) = +1$, and $-1$ on the reverse edges.
- **West rays 5, 6 ($x \le x_z - 1$, vertical):** $\tau_z((x, y_z+1) \to (x, y_z)) = \tau_z((x, y_z) \to (x, y_z-1)) = +1$, and $-1$ on the reverse edges.
- **South rays 7, 8 ($y \le y_z - 1$, horizontal):** $\tau_z((x_z-1, y) \to (x_z, y)) = \tau_z((x_z, y) \to (x_z+1, y)) = +1$, and $-1$ on the reverse edges.
- **All other edges of $G_n - z$:** $\tau_z(u \to v) = 0$.

Define the nonnegative directed edge weight $w_z(u \to v) := 1 - \tau_z(u \to v) \in \{0, 1, 2\}$, and let $d_z(p, q)$ be the minimum weight $w_z(\beta) = \sum_{e \in \beta} w_z(e)$ of a directed walk $\beta$ from $p$ to $q$ in $G_n - z$.

**Lemma 2.1 (Frame Compatibility).** *For every directed edge $(u \to v)$ of $G_n - z$, $\tau_z(v \to u) = -\tau_z(u \to v)$ and*
$$\phi_z(v) - \phi_z(u) \equiv \tau_z(u \to v) \pmod 8.$$

*Proof.* Antisymmetry holds by definition. Two adjacent vertices in $G_n - z$ lie in distinct sectors of the table above if and only if the edge crosses one of the eight rays. On each of the eight rays, moving in the $+1$ direction advances the table row cyclically by $+1 \pmod 8$: $3 \to 4 \to 5$ (East rays 1, 2), $5 \to 6 \to 7$ (North rays 3, 4), $7 \to 0 \to 1$ (West rays 5, 6), and $1 \to 2 \to 3$ (South rays 7, 8). On all other edges $\phi_z(u) = \phi_z(v)$ and $\tau_z(u \to v) = 0$. $\blacksquare$

### 2.2 Exact Slope-1 Distance Lemma

**Lemma 2.2 (Exact Distance Lemma).** *For every $z = (x_z, y_z)$ with $1 \le x_z, y_z \le n - 2$ and all $p, q \in B_n \setminus \{z\}$,*
$$d_z(p, q) \ge \|p - q\|_1 - 4.$$

*Proof.* For each sign pair $(\sigma_x, \sigma_y) \in \{-1, +1\}^2$, define the bounded potential $\Phi_{\sigma_x, \sigma_y} : B_n \to [-2, 2]$ by
$$\Phi_{\sigma_x, \sigma_y}(x, y) := \sigma_x g(x - x_z) + \sigma_y g(y - y_z).$$
We claim that every directed edge $e = (u \to v)$ of $G_n - z$, with $u = (x_u, y_u)$, $v = (x_v, y_v)$, $\Delta x = x_v - x_u$, $\Delta y = y_v - y_u$, satisfies
$$Q_{\sigma_x, \sigma_y}(e) := w_z(e) - \sigma_x \Delta x - \sigma_y \Delta y + \Phi_{\sigma_x, \sigma_y}(v) - \Phi_{\sigma_x, \sigma_y}(u) \ge 0.$$
Check the two orientations:

- **Horizontal edge ($\Delta x \in \{-1, +1\}$, $\Delta y = 0$):** Here $Q_{\sigma_x, \sigma_y}(e) = 1 - \tau_z(e) - \sigma_x \Delta x + \sigma_x (g(x_v - x_z) - g(x_u - x_z))$.
  - If $\sigma_x \Delta x = -1$, then $1 - \sigma_x \Delta x = 2$, while $\tau_z(e) \le 1$ and $|g(x_v - x_z) - g(x_u - x_z)| \le 1$, so $Q_{\sigma_x, \sigma_y}(e) \ge 2 - 1 - 1 = 0$.
  - If $\sigma_x \Delta x = +1$, then $1 - \sigma_x \Delta x = 0$, and because $g$ is non-decreasing, $\Delta_{\sigma_x} g := \sigma_x(g(x_v - x_z) - g(x_u - x_z)) \in \{0, +1\}$. Moreover, $\tau_z(e) = +1$ occurs on a horizontal edge with $\Delta x = \sigma_x$ only on South rays 7, 8 (when $\sigma_x = +1$, where $x_u - x_z \in \{-1, 0\}$ steps to $x_v - x_z = x_u - x_z + 1$, giving $\Delta_{+1} g = +1$) or on North rays 3, 4 (when $\sigma_x = -1$, where $x_u - x_z \in \{1, 0\}$ steps to $x_v - x_z = x_u - x_z - 1$, giving $\Delta_{-1} g = +1$). Hence $-\tau_z(e) + \Delta_{\sigma_x} g \ge 0$ in every case.
- **Vertical edge ($\Delta x = 0$, $\Delta y \in \{-1, +1\}$):** Identical: if $\sigma_y \Delta y = -1$, then $Q \ge 2 - 1 - 1 = 0$; if $\sigma_y \Delta y = +1$, then $\sigma_y (g(y_v - y_z) - g(y_u - y_z)) \in \{0, +1\}$ and equals $+1$ whenever $\tau_z(e) = +1$ (East rays 1, 2 for $\sigma_y = +1$; West rays 5, 6 for $\sigma_y = -1$).

Summing $Q_{\sigma_x, \sigma_y}(e) \ge 0$ over any directed walk $\beta$ from $p = (x_p, y_p)$ to $q = (x_q, y_q)$ in $G_n - z$ telescopes $\Phi_{\sigma_x, \sigma_y}$:
$$w_z(\beta) \ge \sigma_x(x_q - x_p) + \sigma_y(y_q - y_p) + \Phi_{\sigma_x, \sigma_y}(p) - \Phi_{\sigma_x, \sigma_y}(q) \ge \sigma_x(x_q - x_p) + \sigma_y(y_q - y_p) - 4,$$
since $\Phi_{\sigma_x, \sigma_y}(p) - \Phi_{\sigma_x, \sigma_y}(q) \ge -2 - 2 = -4$. Taking the maximum over $(\sigma_x, \sigma_y) \in \{-1, +1\}^2$ gives $w_z(\beta) \ge |x_q - x_p| + |y_q - y_p| - 4 = \|p - q\|_1 - 4$. $\blacksquare$

### 2.3 Half-Plane Distance Refinement Near the Boundary

For each of the four sides of $B_n$, define the side-depth $\mathrm{dep}_{\mathrm{side}}(x, y)$ and lifted frame $\widetilde{\phi}_z^{\mathrm{side}}(x, y) \in \mathbb{Z}$ (which agrees with $\phi_z(x, y) \pmod 8$ on the corresponding half-plane strictly between the side and $z$):

- **Bottom** ($y \le y_z - 1$): $\mathrm{dep}_{\mathrm{bot}}(x, y) = y$, $\widetilde{\phi}_z^{\mathrm{bot}}(x, y) = 2 + g(x - x_z) \in \{1, 2, 3\}$.
- **Right** ($x \ge x_z + 1$): $\mathrm{dep}_{\mathrm{right}}(x, y) = n - 1 - x$, $\widetilde{\phi}_z^{\mathrm{right}}(x, y) = 4 + g(y - y_z) \in \{3, 4, 5\}$.
- **Top** ($y \ge y_z + 1$): $\mathrm{dep}_{\mathrm{top}}(x, y) = n - 1 - y$, $\widetilde{\phi}_z^{\mathrm{top}}(x, y) = 6 - g(x - x_z) \in \{5, 6, 7\}$.
- **Left** ($x \le x_z - 1$): $\mathrm{dep}_{\mathrm{left}}(x, y) = x$, $\widetilde{\phi}_z^{\mathrm{left}}(x, y) = 8 - g(y - y_z) \in \{7, 8, 9\}$.

**Lemma 2.3 (Half-Plane Refinement).** *Fix one of the four sides, and suppose $\mathrm{dep}_{\mathrm{side}}(z) \ge 15$. For any two vertices $u_1, u_2 \in B_n$ with $0 \le \mathrm{dep}_{\mathrm{side}}(u_1), \mathrm{dep}_{\mathrm{side}}(u_2) \le 10$,*
$$d_z(u_1, u_2) \ge |\mathrm{dep}_{\mathrm{side}}(u_2) - \mathrm{dep}_{\mathrm{side}}(u_1)| + \widetilde{\phi}_z^{\mathrm{side}}(u_1) - \widetilde{\phi}_z^{\mathrm{side}}(u_2).$$

*Proof.* By 4-fold rotational symmetry of the grid and 8-ray system, it suffices to verify the bottom side ($\mathrm{dep}_{\mathrm{bot}}(x, y) = y$, $y_z \ge 15$, $0 \le y_1, y_2 \le 10$, $\widetilde{\phi}_z^{\mathrm{bot}}(x, y) = 2 + g(x - x_z)$). Let $\beta$ be any directed walk from $u_1 = (x_1, y_1)$ to $u_2 = (x_2, y_2)$ in $G_n - z$.

- **Case 1: $\beta$ stays inside the lower half-plane $\{y \le y_z - 1\}$.** On every directed edge $e = (u \to v)$ in $\{y \le y_z - 1\}$:
  - If $e$ is vertical ($x_v = x_u$), then $\tau_z(e) = 0$ and $\widetilde{\phi}_z^{\mathrm{bot}}(v) = \widetilde{\phi}_z^{\mathrm{bot}}(u)$, so $w_z(e) = 1 = |y_v - y_u| - (\widetilde{\phi}_z^{\mathrm{bot}}(v) - \widetilde{\phi}_z^{\mathrm{bot}}(u))$.
  - If $e$ is horizontal ($y_v = y_u$), then $\tau_z(e) = g(x_v - x_z) - g(x_u - x_z) = \widetilde{\phi}_z^{\mathrm{bot}}(v) - \widetilde{\phi}_z^{\mathrm{bot}}(u)$ (only South rays 7, 8 lie in $\{y \le y_z - 1\}$), so $w_z(e) = 1 - (\widetilde{\phi}_z^{\mathrm{bot}}(v) - \widetilde{\phi}_z^{\mathrm{bot}}(u)) \ge |y_v - y_u| - (\widetilde{\phi}_z^{\mathrm{bot}}(v) - \widetilde{\phi}_z^{\mathrm{bot}}(u))$.
  Summing along $\beta$ gives $w_z(\beta) \ge \sum_{e \in \beta} |y_v - y_u| + \widetilde{\phi}_z^{\mathrm{bot}}(u_1) - \widetilde{\phi}_z^{\mathrm{bot}}(u_2) \ge |y_2 - y_1| + \widetilde{\phi}_z^{\mathrm{bot}}(u_1) - \widetilde{\phi}_z^{\mathrm{bot}}(u_2)$.

- **Case 2: $\beta$ visits some vertex $q = (x_q, y_q)$ with $y_q \ge y_z$.** Splitting $\beta$ at $q$ and applying Lemma 2.2 to both parts gives
  $$w_z(\beta) \ge d_z(u_1, q) + d_z(q, u_2) \ge (y_z - y_1 - 4) + (y_z - y_2 - 4) = 2 y_z - y_1 - y_2 - 8.$$
  Since $y_1 + y_2 + |y_2 - y_1| = 2 \max(y_1, y_2) \le 20$ and $\widetilde{\phi}_z^{\mathrm{bot}}(u_1) - \widetilde{\phi}_z^{\mathrm{bot}}(u_2) \le 2$, we obtain
  $$w_z(\beta) - \bigl(|y_2 - y_1| + \widetilde{\phi}_z^{\mathrm{bot}}(u_1) - \widetilde{\phi}_z^{\mathrm{bot}}(u_2)\bigr) \ge 2 y_z - 20 - 8 - 2 = 2 y_z - 30 \ge 0. \qquad \blacksquare$$

---

## 3. Label States, Forced Boundary Sheet, and Window Criterion

Fix $n \ge 30$ and a vortex $z = (x_z, y_z)$ with $2 \le x_z, y_z \le n - 3$. For every boundary cell $b \in \partial B_n$, define its **boundary window**
$$W_z(b) = [lo_z(b), hi_z(b)] := \bigl\{ a \in \{-2, -1, 0, 1, 2\} : (a + \phi_z(b)) \bmod 8 \in A^{\mathrm{strict}}(b) \bigr\}.$$
Inspecting $\phi_z$ on $\partial B_n$ shows explicitly:

- At the four corners $(0,0), (n-1,0), (n-1,n-1), (0,n-1)$: $\phi_z(b)$ equals the unique element of $A^{\mathrm{strict}}(b)$ ($1, 3, 5, 7$ respectively), so $W_z(b) = [0, 0]$.
- On each side (e.g., bottom $y = 0$, $1 \le x \le n - 2$, where $A^{\mathrm{strict}}(b) = \{1, 2, 3\}$):
  - $W_z(x, 0) = [0, 2]$ for $x < x_z$ ($\phi_z = 1$),
  - $W_z(x_z, 0) = [-1, 1]$ ($\phi_z = 2$),
  - $W_z(x, 0) = [-2, 0]$ for $x > x_z$ ($\phi_z = 3$).
  The other three sides are identical by $90^\circ$ rotation.

In every case, $W_z(b)$ is a contiguous integer interval satisfying
$$-2 \le lo_z(b) \le 0 \le hi_z(b) \le 2.$$

### 3.1 Label States and Forced Common Boundary Sheet

A **label state with vortex $z$** is an integer function $h : B_n \setminus \{z\} \to \mathbb{Z}$ satisfying:

- **(L1) Edge potential:** $h(v) - h(u) \le w_z(u \to v) = 1 - \tau_z(u \to v)$ for every directed edge $(u \to v)$ of $G_n - z$ (equivalently, $|h(v) - h(u) + \tau_z(u \to v)| \le 1$).
- **(L2) Strict boundary:** Its induced arrow assignment $f_h : B_n \setminus \{z\} \to \mathbb{Z}_8$, defined by $f_h(v) := (h(v) + \phi_z(v)) \bmod 8$, satisfies $f_h(b) \in A^{\mathrm{strict}}(b)$ for every $b \in \partial B_n$.

By Lemma 2.1, on every edge $\{u, v\}$ of $G_n - z$, $f_h(v) - f_h(u) \equiv h(v) - h(u) + \tau_z(u \to v) \pmod 8$, so (L1) ensures that $f_h$ satisfies **every** adjacency constraint of $\psi_n$ on $G_n - z$, while (L2) ensures that $f_h$ satisfies every boundary constraint of $\psi_n^{\mathrm{strict}}$ (and hence also of $\psi_n^{\mathrm{weak}}$). In particular, the flat state $h \equiv 0$ is a valid label state with vortex $z$.

**Lemma 3.1 (Forced Common Boundary Sheet).** *For every label state $h$ with vortex $z$ ($2 \le x_z, y_z \le n-3$), there exists a unique integer $s_\partial \in \mathbb{Z}$ such that $h(b) \in W_z(b) + 8 s_\partial$ for all $b \in \partial B_n$.*

*Proof.* For each $b \in \partial B_n$, since $f_h(b) \in A^{\mathrm{strict}}(b)$ and the values in $W_z(b)$ are distinct mod 8 and hit every element of $A^{\mathrm{strict}}(b)$, there exist unique integers $a_b \in W_z(b)$ and $s_b \in \mathbb{Z}$ with $h(b) = a_b + 8 s_b$. Consider any directed edge $(u \to v)$ along $\partial B_n$:

- If $u, v$ are on the same side with $\tau_z(u \to v) = 0$ (including a corner edge, since $2 \le x_z, y_z \le n - 3$), then $a_u, a_v$ both lie in an interval of diameter $2$ ($[0,2]$ or $[-2,0]$), so $|a_v - a_u + \tau_z(u \to v)| \le 2$.
- If $(u \to v)$ crosses a ray on $\partial B_n$ (e.g., $(x_z-1, 0) \to (x_z, 0)$ with $W_z(u)=[0,2]$, $W_z(v)=[-1,1]$, $\tau_z=+1$; or $(x_z, 0) \to (x_z+1, 0)$ with $W_z(u)=[-1,1]$, $W_z(v)=[-2,0]$, $\tau_z=+1$), then $a_v - a_u + \tau_z(u \to v) \in [-2, 2]$.

By (L1), $|h(v) - h(u) + \tau_z(u \to v)| \le 1$, whence
$$8 |s_v - s_u| \le |h(v) - h(u) + \tau_z(u \to v)| + |a_v - a_u + \tau_z(u \to v)| \le 1 + 2 = 3.$$
Thus $s_v = s_u$ on every edge of $\partial B_n$. Since $\partial B_n$ is connected, $s_b$ is constant across $\partial B_n$. $\blacksquare$

### 3.2 Window Criterion

Let $S \subseteq B_n \setminus \{z\}$ (the fixed islands) and $P \subseteq B_n \setminus (S \cup \{z\})$ (the pebbles) be disjoint sets, with prescribed arrow assignments $\rho : S \to \mathbb{Z}_8$ and $g : P \to \mathbb{Z}_8$ satisfying $\rho(c) \in A^{\mathrm{strict}}(c)$ for $c \in S \cap \partial B_n$ and $g(p) \in A^{\mathrm{strict}}(p)$ for $p \in P \cap \partial B_n$. We say that $(P, g; S, \rho)$ **admits a label state with vortex $z$** if there exists a label state $h$ with vortex $z$ whose arrow coloring $f_h$ agrees with $g$ on $P$ and $\rho$ on $S$.

To test feasibility, form the node set
$$U := \{\partial\} \cup \bigl((P \cup S) \setminus \partial B_n\bigr)$$
with one integer sheet variable $s_\nu \in \mathbb{Z}$ per node $\nu \in U$. Set $V_{\mathrm{con}} := \partial B_n \cup P \cup S$, and map each $v \in V_{\mathrm{con}}$ to its sheet node $\nu(v) \in U$ and base interval $[lo_v, hi_v] \subseteq \mathbb{Z}$:

- If $v \in \partial B_n \setminus (P \cup S)$: $\nu(v) = \partial$, $[lo_v, hi_v] = W_z(v)$.
- If $v \in P \cap \partial B_n$: $\nu(v) = \partial$, $lo_v = hi_v = a_v$, the unique element of $W_z(v)$ with $(a_v + \phi_z(v)) \bmod 8 = g(v)$.
- If $v \in S \cap \partial B_n$: $\nu(v) = \partial$, $lo_v = hi_v = a_v$, the unique element of $W_z(v)$ with $(a_v + \phi_z(v)) \bmod 8 = \rho(v)$.
- If $v \in P \setminus \partial B_n$: $\nu(v) = v$, $lo_v = hi_v = a_v$, any chosen integer representative with $(a_v + \phi_z(v)) \bmod 8 = g(v)$ (by default $a_v \in \{0, 1, \dots, 7\}$).
- If $v \in S \setminus \partial B_n$: $\nu(v) = v$, $lo_v = hi_v = a_v$, any chosen integer representative with $(a_v + \phi_z(v)) \bmod 8 = \rho(v)$ (in §6 we choose canonical $a_v \in [-5, 4]$).

Define the **difference system** $\mathcal{D}_z(P, g; S, \rho)$ on $U$ by the directed inequalities (one for every ordered pair $(u, v) \in V_{\mathrm{con}}^2$):
$$s_{\nu(v)} - s_{\nu(u)} \le \tau_z(u \to v) := \left\lfloor \frac{d_z(u, v) + hi_u - lo_v}{8} \right\rfloor.$$

**Lemma 3.2 (Window Criterion).** *$(P, g; S, \rho)$ admits a label state with vortex $z$ if and only if the directed multigraph of $\mathcal{D}_z(P, g; S, \rho)$ on $U$ has no directed negative cycle (where a cycle of length $1$ at $\partial$ means $\tau_z(u \to v) \le -1$, i.e., $d_z(u, v) + hi_u - lo_v < 0$, for some $u, v \in \partial B_n$).*

*Proof.*
- **($\Rightarrow$)** Let $h$ be a label state agreeing with $g$ on $P$ and $\rho$ on $S$. By Lemma 3.1, there exist integers $\{s_\nu : \nu \in U\}$ such that $lo_v + 8 s_{\nu(v)} \le h(v) \le hi_v + 8 s_{\nu(v)}$ for every $v \in V_{\mathrm{con}}$. For any $u, v \in V_{\mathrm{con}}$, summing (L1) along a $d_z$-shortest path gives $h(v) - h(u) \le d_z(u, v)$, whence $8(s_{\nu(v)} - s_{\nu(u)}) \le d_z(u, v) + hi_u - lo_v$, so $s_{\nu(v)} - s_{\nu(u)} \le \tau_z(u \to v)$. Hence $\{s_\nu\}$ satisfies $\mathcal{D}_z$, and no negative cycle can exist.
- **($\Leftarrow$)** Retain the minimum-weight edge between each ordered pair $(\mu, \nu) \in U^2$. Because no directed negative cycle exists (in particular, all self-loops have weight $\ge 0$), Bellman–Ford yields an integer solution $\{s_\nu : \nu \in U\}$ satisfying $s_{\nu(v)} - s_{\nu(u)} \le \tau_z(u \to v)$ for all $u, v \in V_{\mathrm{con}}$. Multiplying by $8$ and using $8 \lfloor x / 8 \rfloor \le x$ gives
  $$(lo_v + 8 s_{\nu(v)}) - (hi_u + 8 s_{\nu(u)}) \le d_z(u, v) \qquad (\forall u, v \in V_{\mathrm{con}}).$$
  Define $h : B_n \setminus \{z\} \to \mathbb{Z}$ by the McShane–Whitney formula
  $$h(x) := \min_{u \in V_{\mathrm{con}}} \bigl( hi_u + 8 s_{\nu(u)} + d_z(u, x) \bigr).$$
  1. For every directed edge $(x \to y)$ of $G_n - z$ and every $u \in V_{\mathrm{con}}$, $d_z(u, y) \le d_z(u, x) + w_z(x \to y)$, so taking $\min_u$ gives $h(y) - h(x) \le w_z(x \to y)$, establishing (L1).
  2. For every $v \in V_{\mathrm{con}}$, taking $u = v$ (using $d_z(v, v) = 0$, valid since $w_z \ge 0$) gives $h(v) \le hi_v + 8 s_{\nu(v)}$; and for every $u \in V_{\mathrm{con}}$, $hi_u + 8 s_{\nu(u)} + d_z(u, v) \ge lo_v + 8 s_{\nu(v)}$, so taking $\min_u$ gives $h(v) \ge lo_v + 8 s_{\nu(v)}$.
  Thus $h(v) \in [lo_v + 8 s_{\nu(v)}, hi_v + 8 s_{\nu(v)}]$ for all $v \in V_{\mathrm{con}}$, establishing (L2) and exact agreement with $g$ on $P$ and $\rho$ on $S$. $\blacksquare$

*(Remark: changing any interior node's integer representative $a_v$ by $8 k_v$ ($k_v \in \mathbb{Z}$) shifts $s_v$ by $-k_v$ and leaves the feasibility of $\mathcal{D}_z$—and the sum of $\tau_z$ around every cycle—unchanged.)*

---

## 4. Explicit Gauge Transformation and Single-Step Vortex Moves

**Lemma 4.1 (Gauge Equivalence off $\{z, z'\}$).** *Let $z, z' \in B_n$ be adjacent interior vertices with $\mathrm{dist}_1(\{z, z'\}, \partial B_n) \ge 2$. There exists an explicit integer potential $\psi : B_n \setminus \{z, z'\} \to \{-1, 0, +1\}$ such that:*
1. *For every directed edge $(u \to v)$ of $G_n - \{z, z'\}$, $\tau_{z'}(u \to v) - \tau_z(u \to v) = \psi(v) - \psi(u)$, and hence $w_z(u \to v) = w_{z'}(u \to v) + \psi(v) - \psi(u)$.*
2. *For every $v \in B_n \setminus \{z, z'\}$, $\phi_{z'}(v) \equiv \phi_z(v) + \psi(v) \pmod 8$.*
3. *For every boundary vertex $b \in \partial B_n$, $W_{z'}(b) = W_z(b) - \psi(b)$ as an exact equality of integer intervals in $\mathbb{Z}$.*

*Proof.* For a rightward step $z = (x_z, y_z) \to z' = (x_z + 1, y_z)$, define
$$\psi(x, y) := \begin{cases} +1 & \text{if } x \in \{x_z, x_z + 1\} \text{ and } y \ge y_z + 1, \\ -1 & \text{if } x \in \{x_z, x_z + 1\} \text{ and } y \le y_z - 1, \\ 0 & \text{otherwise.} \end{cases}$$
Check (2): outside $x \in \{x_z, x_z + 1\}$, the sector of $(x, y)$ relative to $z'$ equals its sector relative to $z$, so $\phi_{z'} = \phi_z$. For $y \ge y_z + 1$: at $x = x_z$, $\phi_z = 6$ and $\phi_{z'} = 7 = 6 + 1$; at $x = x_z + 1$, $\phi_z = 5$ and $\phi_{z'} = 6 = 5 + 1$. For $y \le y_z - 1$: at $x = x_z$, $\phi_z = 2$ and $\phi_{z'} = 1 = 2 - 1$; at $x = x_z + 1$, $\phi_z = 3$ and $\phi_{z'} = 2 = 3 - 1$.

Check (1): all vertical edges in $G_n - \{z, z'\}$ have $\psi(u) = \psi(v)$ (note $(x_z, y_z) = z$ and $(x_z+1, y_z) = z'$ are deleted, so no vertical edge connects $y \le y_z - 1$ to $y \ge y_z + 1$ in columns $x_z, x_z + 1$), and East/West rays are unchanged on $G_n - \{z, z'\}$, so $\tau_{z'} - \tau_z = 0 = \psi(v) - \psi(u)$. For horizontal edges with $y \ge y_z + 1$ directed left:
- $(x_z+2, y) \to (x_z+1, y)$: $\tau_z = 0$, $\tau_{z'} = +1$, $\psi(v) - \psi(u) = 1 - 0 = +1$.
- $(x_z+1, y) \to (x_z, y)$: $\tau_z = +1$, $\tau_{z'} = +1$, $\psi(v) - \psi(u) = 1 - 1 = 0$.
- $(x_z, y) \to (x_z-1, y)$: $\tau_z = +1$, $\tau_{z'} = 0$, $\psi(v) - \psi(u) = 0 - 1 = -1$.
For horizontal edges with $y \le y_z - 1$ directed right:
- $(x_z-1, y) \to (x_z, y)$: $\tau_z = +1$, $\tau_{z'} = 0$, $\psi(v) - \psi(u) = -1 - 0 = -1$.
- $(x_z, y) \to (x_z+1, y)$: $\tau_z = +1$, $\tau_{z'} = +1$, $\psi(v) - \psi(u) = -1 - (-1) = 0$.
- $(x_z+1, y) \to (x_z+2, y)$: $\tau_z = 0$, $\tau_{z'} = +1$, $\psi(v) - \psi(u) = 0 - (-1) = +1$.
All other horizontal edges have $\tau_z = \tau_{z'} = 0$ and $\psi(u) = \psi(v) = 0$.

Check (3): only four boundary cells have $\psi(b) \neq 0$:
- $(x_z, 0)$: $W_z = [-1, 1]$, $\psi = -1$, $W_{z'} = [0, 2] = W_z - (-1)$.
- $(x_z+1, 0)$: $W_z = [-2, 0]$, $\psi = -1$, $W_{z'} = [-1, 1] = W_z - (-1)$.
- $(x_z, n-1)$: $W_z = [-1, 1]$, $\psi = +1$, $W_{z'} = [-2, 0] = W_z - (+1)$.
- $(x_z+1, n-1)$: $W_z = [0, 2]$, $\psi = +1$, $W_{z'} = [-1, 1] = W_z - (+1)$.

For an upward step $z = (x_z, y_z) \to z' = (x_z, y_z + 1)$, the rotated potential
$$\psi(x, y) := \begin{cases} -1 & \text{if } y \in \{y_z, y_z + 1\} \text{ and } x \ge x_z + 1, \\ +1 & \text{if } y \in \{y_z, y_z + 1\} \text{ and } x \le x_z - 1, \\ 0 & \text{otherwise} \end{cases}$$
satisfies (1)–(3) identically by $90^\circ$ rotation. Leftward and downward steps use $-\psi$ for the reversed pair. $\blacksquare$

**Lemma 4.2 (Single-Step Certificate).** *Suppose $z, z' \in B_n \setminus (P \cup S)$ are adjacent interior vertices with $\mathrm{dist}_1(\{z, z'\}, \partial B_n) \ge 2$, and suppose $(P, g; S, \rho)$ admits a label state with vortex $z$ but none with vortex $z'$. Then $\mathcal{D}_{z'}(P, g; S, \rho)$ contains a simple directed negative cycle $C$ on $U$ of length $m \ge 1$, realized by vertex pairs $(u_1, v_1), \dots, (u_m, v_m) \in V_{\mathrm{con}}^2$ (with $\nu(v_j) = \nu(u_{j+1})$, indices mod $m$) and $d_{z'}$-shortest paths $\beta_1, \dots, \beta_m$ in $G_n - z'$, such that:*
1. *At least one path $\beta_{j^*}$ passes through $z$.*
2. *Let $b := \mathbf{1}[\partial \in C] \in \{0, 1\}$. Then*
   $$\sum_{j=1}^m d_{z'}(\beta_j) \le 7m + 4b - 8,$$
   *and the $L_1$-perimeter of the closed polygonal tour through the endpoints of $\beta_1, \dots, \beta_m$ with $z$ inserted on $\beta_{j^*}$ satisfies*
   $$L_{\mathrm{perim}} := \sum_{j \neq j^*} \|v_j - u_j\|_1 + \|z - u_{j^*}\|_1 + \|v_{j^*} - z\|_1 \le 11m + 4b - 4.$$

*Proof.* By Lemma 3.2, $\mathcal{D}_{z'}$ contains a simple directed negative cycle $C$ of length $m \ge 1$:
$$\sum_{j=1}^m \left\lfloor \frac{d_{z'}(\beta_j) + hi'_{u_j} - lo'_{v_j}}{8} \right\rfloor \le -1.$$
1. **Must pass through $z$:** Suppose for contradiction that no $\beta_j$ passes through $z$. Then every $\beta_j$ lies in $G_n - \{z, z'\}$. By Lemma 4.1(1),
   $$d_z(u_j, v_j) \le w_z(\beta_j) = w_{z'}(\beta_j) + \psi(v_j) - \psi(u_j) = d_{z'}(\beta_j) + \psi(v_j) - \psi(u_j).$$
   For each $v \in V_{\mathrm{con}}$, set $\widehat{lo}_v := lo'_v + \psi(v)$ and $\widehat{hi}_v := hi'_v + \psi(v)$. By Lemma 4.1(3), for every $v \in \partial B_n$ (whether free, pebbled, or an island), $[\widehat{lo}_v, \widehat{hi}_v] = [lo_v, hi_v]$ identically in $\mathbb{Z}$ (so $k_\partial := 0$). For every interior node $v \in U \setminus \{\partial\}$, by Lemma 4.1(2) we have $\widehat{lo}_v = \widehat{hi}_v = a'_v + \psi(v) \equiv a_v \pmod 8$, so $k_v := (\widehat{lo}_v - a_v)/8 \in \mathbb{Z}$. Hence for every $j \in \{1, \dots, m\}$,
   $$\tau_z(u_j \to v_j) + k_{\nu(u_j)} - k_{\nu(v_j)} = \left\lfloor \frac{d_z(u_j, v_j) + \widehat{hi}_{u_j} - \widehat{lo}_{v_j}}{8} \right\rfloor \le \left\lfloor \frac{d_{z'}(\beta_j) + hi'_{u_j} - lo'_{v_j}}{8} \right\rfloor.$$
   Summing over $j = 1, \dots, m$ telescopes $\sum_j (k_{\nu(u_j)} - k_{\nu(v_j)}) = 0$, giving $\sum_{j=1}^m \tau_z(u_j \to v_j) \le -1$, contradicting Lemma 3.2 at $z$.
2. **Distance and perimeter bounds:** Using $\lfloor x / 8 \rfloor \ge (x - 7) / 8$ for all integers $x$,
   $$\sum_{j=1}^m \bigl(d_{z'}(\beta_j) + hi'_{u_j} - lo'_{v_j} - 7\bigr) \le -8.$$
   For every node $\nu \in C \setminus \{\partial\}$, $u_{\mathrm{out}}(\nu) = v_{\mathrm{in}}(\nu) = \nu$ has $hi'_\nu = lo'_\nu = a'_\nu$, so its contributions cancel identically. If $b = 1$, the single visit to $\partial$ contributes $hi'_{u_{\mathrm{out}}} - lo'_{v_{\mathrm{in}}} \ge -2 - 2 = -4$ (since $W_{z'}(v) \subseteq [-2, 2]$ for all $v \in \partial B_n$). Thus
   $$\sum_{j=1}^m d_{z'}(\beta_j) \le 7m + 4b - 8.$$
   (Note that for $m = 1, b = 1$, the self-loop condition $d_{z'}(\beta_1) + hi'_{u_1} - lo'_{v_1} \le -1$ gives $d_{z'}(\beta_1) \le 3 = 7(1) + 4(1) - 8$, so the formula holds for $m = 1$ as well.)
   Finally, apply Lemma 2.2 to each $\beta_j$ ($j \neq j^*$) and to the two sub-paths of $\beta_{j^*}$ from $u_{j^*}$ to $z$ and from $z$ to $v_{j^*}$ (whose weights sum to $d_{z'}(\beta_{j^*})$ because $\beta_{j^*}$ is $d_{z'}$-shortest):
   $$L_{\mathrm{perim}} \le \sum_{j=1}^m d_{z'}(\beta_j) + 4(m + 1) \le (7m + 4b - 8) + 4m + 4 = 11m + 4b - 4. \qquad \blacksquare$$

---

## 5. Warm-Up: Unconditional Width Lower Bound (No Islands)

Fix $n \ge 72$, set $D_0 := \lfloor n / 4 \rfloor \ge 18$, and define the **core**
$$\Omega := \{ (x, y) \in B_n : D_0 \le x \le n - 1 - D_0,\; D_0 \le y \le n - 1 - D_0 \},$$
a square of side length $N_\Omega := n - 2 D_0 \ge n / 2 \ge 36$. Set $w := \lfloor n / 72 \rfloor \ge 1$, and take $S = \emptyset$. For any pebble set $P \subseteq B_n$, define the **bad set**
$$D(P) := \bigl\{ x \in B_n : \exists s \in \mathbb{Z}_{\ge 1} \text{ such that } |P \cap B_1(x, s)| \ge s / 6 \bigr\},$$
where $B_1(x, s) := \{y \in B_n : \|y - x\|_1 \le s\}$. Notice $P \subseteq B_1(P, 6) \subseteq D(P)$.

**Lemma 5.1 (No-Island Single-Step Move).** *Let $|P| \le w = \lfloor n / 72 \rfloor$, let $z, z' \in \Omega \setminus P$ be adjacent, and suppose $z \notin D(P)$. If $(P, g; \emptyset, \emptyset)$ admits a label state with vortex $z$, then it admits one with vortex $z'$.*

*Proof.* Suppose not, and let $C$ be the simple negative cycle of length $m$ from Lemma 4.2, with $r := |C \setminus \{\partial\}| \le |P| \le w$ and $m = r + b$.

- **If $b = 1$:** Since $u_{\mathrm{out}}, v_{\mathrm{in}} \in \partial B_n$ and $z \in \Omega$ lies at $L_1$-distance at least $D_0$ from $\partial B_n$, the triangle inequality gives $2 D_0 \le \|z - u_{\mathrm{out}}\|_1 + \|v_{\mathrm{in}} - z\|_1 \le L_{\mathrm{perim}}$. By Lemma 4.2(2), $L_{\mathrm{perim}} \le 11(r + 1) + 4 - 4 = 11r + 11 \le 11w + 11$. However, for all $n \ge 72$,
  $$2 D_0 = 2\lfloor n / 4 \rfloor \ge \frac{n - 3}{2}, \qquad 11 w + 11 \le \frac{11 n}{72} + 11,$$
  and $\frac{n - 3}{2} - \left(\frac{11n}{72} + 11\right) = \frac{25(n - 36)}{72} > 0$, a contradiction.
- **Hence $b = 0$:** Every node of $C$ lies in $P \setminus \partial B_n$, so $r = m \ge 2$ (as any $m = 1$ self-loop on $p \in P \setminus \partial B_n$ has $\tau_{z'}(p \to p) = 0$). By Lemma 4.2(2), $L_{\mathrm{perim}} \le 11r - 4$. For every $p \in C$, the two paths from $z$ to $p$ along the closed tour sum to at most $L_{\mathrm{perim}} \le 11r - 4$, so the shorter path gives $\|p - z\|_1 \le \lfloor (11r - 4)/2 \rfloor \le 6r - 2 < 6r$. Hence $|P \cap B_1(z, 6r)| \ge r = (6r)/6$, implying $z \in D(P)$, a contradiction. $\blacksquare$

**Lemma 5.2 (No-Island Giant Free Component).** *For $n \ge 72$ and $|P| \le w = \lfloor n / 72 \rfloor$, $\mathrm{Fr}(P) := \Omega \setminus D(P)$ has a unique connected component $M(P)$ with $|M(P)| > |\Omega| / 2$. Moreover, $P \subseteq P' \implies M(P') \subseteq M(P)$.*

*Proof.* Every $x \in D(P) \cap \Omega$ has a witness radius $s_x \ge 1$ with $|P \cap B_1(x, s_x)| \ge s_x / 6$ (so $s_x \le 6w$). Greedily choose a maximal family of pairwise disjoint witness balls $B_1(x_1, s_1), \dots, B_1(x_t, s_t)$ in non-increasing order of radius. Then $t \le |P| \le w$ and $\sum_{i=1}^t s_i \le 6 |P| \le 6 w$. Every $x \in D(P) \cap \Omega$ has $B_1(x, s_x)$ meeting some $B_1(x_i, s_i)$ with $s_i \ge s_x$, so $\|x - x_i\|_1 \le s_x + s_i \le 2 s_i$, giving $D(P) \cap \Omega \subseteq \bigcup_{i=1}^t B_1(x_i, 2 s_i)$.

Each ball $B_1(x_i, 2 s_i)$ intersects at most $4 s_i + 1$ rows and $4 s_i + 1$ columns of $\Omega$, so at most $\sum_{i=1}^t (4 s_i + 1) \le 24w + w = 25w$ rows and at most $25w$ columns of $\Omega$ meet $D(P)$. Since $25w \le 25n/72 < n/2 \le N_\Omega$, there is at least one free row and one free column; every free row meets every free column inside $\mathrm{Fr}(P)$, so all free rows and free columns lie in a single connected component $M(P)$ of $\mathrm{Fr}(P)$. Every point of $\Omega \setminus M(P)$ lies on both a blocked row and a blocked column, so $|\Omega \setminus M(P)| \le (25w)^2$. Since $w / N_\Omega \le (n/72)/(n/2) = 1/36$ and $2 \cdot 25^2 = 1250 < 1296 = 36^2$, we have $(25w)^2 < N_\Omega^2 / 2 = |\Omega| / 2$, so $|M(P)| > |\Omega| / 2$. Uniqueness is immediate, and if $P \subseteq P'$ then $\mathrm{Fr}(P') \subseteq \mathrm{Fr}(P)$, so $M(P')$ is a connected subset of $\mathrm{Fr}(P)$ of size $> |\Omega| / 2$ and must lie in $M(P)$. $\blacksquare$

---

## 6. 1-Vertex Islands, Alive Sets, and Island Terms

### 6.1 Alive Arrow Sets and Corner Exclusion

For each cell $v = (x, y) \in B_n$, define its **alive arrow set** $A_{\mathrm{alive}}^{\mathrm{strict}}(v) \subseteq \mathbb{Z}_8$ as the intersection of the four boundary-propagated sets:
- Bottom ($d = y$): $\{ (1 + k) \bmod 8 : -d \le k \le 2 + d \}$ if $d \le 2$, else $\mathbb{Z}_8$;
- Right ($d = n - 1 - x$): $\{ (3 + k) \bmod 8 : -d \le k \le 2 + d \}$ if $d \le 2$, else $\mathbb{Z}_8$;
- Top ($d = n - 1 - y$): $\{ (5 + k) \bmod 8 : -d \le k \le 2 + d \}$ if $d \le 2$, else $\mathbb{Z}_8$;
- Left ($d = x$): $\{ (7 + k) \bmod 8 : -d \le k \le 2 + d \}$ if $d \le 2$, else $\mathbb{Z}_8$.

Let $\mathcal{A}^{\mathrm{strict}} := \prod_{v \in B_n} A_{\mathrm{alive}}^{\mathrm{strict}}(v)$. Observe that:
1. $A_{\mathrm{alive}}^{\mathrm{strict}}(v) \subseteq A^{\mathrm{strict}}(v) \subseteq A^{\mathrm{weak}}(v)$ for all $v \in B_n$.
2. Every $A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ is nonempty (it contains $\phi_z(v)$ for any core $z$).
3. For any label state $h$ with core vortex $z \in \Omega$ ($D_0 \ge 18$), $f_h(v) \in A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ for **all** $v \in B_n \setminus \{z\}$: if $v$ lies at distance $d \le 2$ from a side of $\partial B_n$, the straight path of length $d$ from $v$ to that side stays within distance $2$ of $\partial B_n$, hence avoids $z$, so $d$ steps of (L1) force $f_h(v)$ into that side's distance-$d$ set.

Define the **corner exclusion set** (for $n \ge 30$, the four $12 \times 12$ corner blocks are pairwise disjoint):
$$B_{\mathrm{corners}} := \bigcup_{q \in \{(0,0),\, (n-1,0),\, (n-1,n-1),\, (0,n-1)\}} \bigl\{ v \in B_n : \|v - q\|_\infty \le 11 \bigr\}, \qquad |B_{\mathrm{corners}}| = 4 \cdot 12^2 = 576.$$
An **island packing** is any subset $S \subseteq B_n \setminus B_{\mathrm{corners}}$ such that $\|c - c'\|_1 \ge 22$ for all distinct $c, c' \in S$. An **island assignment** is any map $\rho : S \to \mathbb{Z}_8$ with $\rho(c) \in A_{\mathrm{alive}}^{\mathrm{strict}}(c)$ for every $c \in S$.

### 6.2 Canonical Island Representatives and Term Bounds

Fix $n \ge 72$, a core vortex $z \in \Omega$ ($D_0 \ge 18 > 15$), and an island packing $(S, \rho)$. For each island $c \in S$, define its **canonical integer representative** $a_c \in [-5, 4]$ relative to $z$ as follows:

- **Near-boundary island ($\mathrm{dist}_1(c, \partial B_n) \le 10$):** Because $c \notin B_{\mathrm{corners}}$ and $n \ge 30$, $c$ lies within distance $10$ of a **unique** side of $\partial B_n$, and at distance at least $12$ from the other three sides. Let $d = \mathrm{dep}_{\mathrm{side}}(c) \in \{0, 1, \dots, 10\}$ and let $b_{\mathrm{side}} \in \{1, 3, 5, 7\}$ be the starting arrow of that side ($1$ bottom, $3$ right, $5$ top, $7$ left).
  - If $d \in \{0, 1, 2\}$, since $\rho(c) \in A_{\mathrm{alive}}^{\mathrm{strict}}(c)$, there is a unique integer lift $\widetilde{f}(c) \in [b_{\mathrm{side}} - d, \; b_{\mathrm{side}} + 2 + d]$ with $\widetilde{f}(c) \equiv \rho(c) \pmod 8$.
  - If $d \in \{3, \dots, 10\}$, let $\widetilde{f}(c)$ be the unique integer in the 8-element block $[b_{\mathrm{side}} - 3, \; b_{\mathrm{side}} + 4] \subseteq [b_{\mathrm{side}} - d, \; b_{\mathrm{side}} + 2 + d]$ with $\widetilde{f}(c) \equiv \rho(c) \pmod 8$.
  Set $a_c := \widetilde{f}(c) - \widetilde{\phi}_z^{\mathrm{side}}(c)$. Since $\widetilde{\phi}_z^{\mathrm{side}}(c) \in [b_{\mathrm{side}}, \; b_{\mathrm{side}} + 2]$, we have $a_c \in [-4, 4]$ for $d \le 2$ and $a_c \in [-5, 4]$ for $3 \le d \le 10$; moreover, when $d = 0$ ($c \in S \cap \partial B_n$), $a_c \in W_z(c) \subseteq [-2, 2]$.
- **Deep-interior island ($\mathrm{dist}_1(c, \partial B_n) \ge 11$):** Let $a_c$ be the unique integer in $[-3, 4]$ such that $(a_c + \phi_z(c)) \bmod 8 = \rho(c)$.

In every case, $a_c \in [-5, 4]$ and $(a_c + \phi_z(c)) \bmod 8 = \rho(c)$.

**Lemma 6.1 (Island Term Bounds).** *For every $n \ge 72$, core vortex $z \in \Omega$, island packing $(S, \rho)$, and pebble assignment $(P, g)$ with $z \notin P \cup S$, the inequalities of $\mathcal{D}_z(P, g; S, \rho)$ (using canonical $a_c \in [-5, 4]$ for $c \in S$ and $a_p \in [0, 7]$ for $p \in P \setminus \partial B_n$) satisfy:*
1. *(Unpebbled boundary $\leftrightarrow$ island):* For every $c \in S$ and every $b \in \partial B_n \setminus P$,
   $$d_z(c, b) + a_c - lo_z(b) \ge 0 \qquad \text{and} \qquad d_z(b, c) + hi_z(b) - a_c \ge 0$$
   *(in particular, $\tau_z(c \to b) \ge 0$ and $\tau_z(b \to c) \ge 0$).*
2. *(Distinct islands):* For all distinct $c, c' \in S$, $\tau_z(c \to c') \ge +1$ (and if both $c, c' \in S \cap \partial B_n$, $d_z(c, c') + a_c - a_{c'} \ge 14 > 0$).
3. *(Edges touching an interior real pebble):* Every edge of $\mathcal{D}_z$ incident to any $p \in P \setminus \partial B_n$ has $\tau_z \ge -2$.
4. *(Any boundary $\leftrightarrow$ interior island):* For every $c \in S \setminus \partial B_n$ and every $b \in \partial B_n$ (including pebbled boundary cells $b \in P \cap \partial B_n$), $\tau_z(c \to b) \ge -1$ and $\tau_z(b \to c) \ge -1$.

*Proof.*
1. **Unpebbled boundary $\leftrightarrow$ island:**
   - If $\mathrm{dist}_1(c, \partial B_n) \ge 11$, then $a_c \in [-3, 4]$, $lo_z(b), hi_z(b) \in [-2, 2]$, and Lemma 2.2 gives $d_z(c, b), d_z(b, c) \ge 11 - 4 = 7$. Thus $d_z(c, b) + a_c - lo_z(b) \ge 7 - 3 - 2 = 2 \ge 0$ and $d_z(b, c) + hi_z(b) - a_c \ge 7 - 2 - 4 = 1 \ge 0$.
   - If $\mathrm{dist}_1(c, \partial B_n) \le 10$, let $d = \mathrm{dep}_{\mathrm{side}}(c) \le 10$ for $c$'s unique closest side.
     - If $b$ lies on one of the other three sides, then $\|c - b\|_1 \ge 12$ (since $c \notin B_{\mathrm{corners}}$ and $n \ge 72$), so Lemma 2.2 gives $d_z(c, b), d_z(b, c) \ge 12 - 4 = 8$. With $a_c \in [-5, 4]$ and $lo_z(b), hi_z(b) \in [-2, 2]$, both sums are at least $8 - 5 - 2 = 1 \ge 0$.
     - If $b$ is one of the two corners of $c$'s side, then $\|c - b\|_1 \ge 12$ because $c \notin B_{\mathrm{corners}}$, so Lemma 2.2 gives $d_z(c, b), d_z(b, c) \ge 8$, while $lo_z(b) = hi_z(b) = 0$ and $a_c \in [-5, 4]$, making both sums at least $8 - 5 = 3 \ge 0$.
     - If $b$ is a non-corner vertex on $c$'s side ($\mathrm{dep}_{\mathrm{side}}(b) = 0$), then $lo_z(b) = b_{\mathrm{side}} - \widetilde{\phi}_z^{\mathrm{side}}(b)$ and $hi_z(b) = b_{\mathrm{side}} + 2 - \widetilde{\phi}_z^{\mathrm{side}}(b)$ hold identically on all four sides. By construction, $b_{\mathrm{side}} - d \le \widetilde{f}(c) \le b_{\mathrm{side}} + 2 + d$, so $\widetilde{f}(c) - b_{\mathrm{side}} \ge -d$ and $b_{\mathrm{side}} + 2 - \widetilde{f}(c) \ge -d$. Applying Lemma 2.3 (valid since $\mathrm{dep}_{\mathrm{side}}(z) \ge D_0 \ge 18 > 15$):
       $$d_z(c, b) + a_c - lo_z(b) = d_z(c, b) + (\widetilde{f}(c) - b_{\mathrm{side}}) - \bigl(\widetilde{\phi}_z^{\mathrm{side}}(c) - \widetilde{\phi}_z^{\mathrm{side}}(b)\bigr) \ge d + (-d) = 0,$$
       $$d_z(b, c) + hi_z(b) - a_c = d_z(b, c) + (b_{\mathrm{side}} + 2 - \widetilde{f}(c)) - \bigl(\widetilde{\phi}_z^{\mathrm{side}}(b) - \widetilde{\phi}_z^{\mathrm{side}}(c)\bigr) \ge d + (-d) = 0.$$
2. **Distinct islands:** $\|c - c'\|_1 \ge 22 \implies d_z(c, c') \ge 22 - 4 = 18$ (Lemma 2.2). Since $a_c, a_{c'} \in [-5, 4]$, $a_c - a_{c'} \ge -9$, so $\tau_z(c \to c') = \lfloor (d_z(c, c') + a_c - a_{c'}) / 8 \rfloor \ge \lfloor (18 - 9)/8 \rfloor = +1$. If both lie on $\partial B_n$, $a_c, a_{c'} \in [-2, 2]$, so $d_z(c, c') + a_c - a_{c'} \ge 18 - 4 = 14 > 0$.
3. **Edges touching $p \in P \setminus \partial B_n$:** Since $a_p \in [0, 7]$, $a_c \in [-5, 4]$, $lo_b, hi_b \in [-2, 2]$, and $d_z \ge 0$, every difference $hi_u - lo_v$ on an edge incident to $p$ is at least $\min(0 - 7, 0 - 4, -5 - 7, 0 - 2, -2 - 7) = -12$, so $\tau_z \ge \lfloor -12 / 8 \rfloor = -2$.
4. **Any boundary $\leftrightarrow$ interior island:** With $a_c \in [-5, 4]$ and $lo_b, hi_b \in [-2, 2]$, $a_c - lo_b \ge -7$ and $hi_b - a_c \ge -6$, so $\tau_z \ge \lfloor -7 / 8 \rfloor = -1$. $\blacksquare$

### 6.3 Single-Step Vortex Move with Islands

Fix $n \ge 600$, $D_0 = \lfloor n / 4 \rfloor \ge 150$, $N_\Omega = n - 2 D_0 \ge n / 2 \ge 300$, and $W_0 := \lfloor n / 600 \rfloor \ge 1$. For any pebble set $P \subseteq B_n$, define the **island bad set**
$$D_I(P) := \bigl\{ x \in B_n : \exists s \in \mathbb{Z}_{\ge 1} \text{ such that } |P \cap B_1(x, s)| \ge s / 33 \bigr\}.$$
Note $P \subseteq B_1(P, 33) \subseteq D_I(P)$.

**Lemma 6.2 (Islands Alone & Single-Step Move with Islands).** *Let $n \ge 600$ and let $(S, \rho)$ be any island packing.*
- **(a) Base ($P = \emptyset$):** *For every $z \in \Omega \setminus S$, $(\emptyset, \emptyset; S, \rho)$ admits a label state with vortex $z$.*
- **(b) Single step:** *Suppose $|P| \le W_0 = \lfloor n / 600 \rfloor$, $z, z' \in \Omega \setminus (P \cup S)$ are adjacent, and $z \notin D_I(P)$. If $(P, g; S, \rho)$ admits a label state with vortex $z$, then it admits one with vortex $z'$.*

*Proof.*
- **(a)** When $P = \emptyset$, every boundary cell lies in $(\partial B_n \setminus S) \cup (S \cap \partial B_n)$. For all $u, v \in \partial B_n$:
  - if $u, v \in \partial B_n \setminus S$, $lo_z(v) \le 0 \le hi_z(u) \implies d_z(u, v) + hi_z(u) - lo_z(v) \ge 0$;
  - if one is in $S \cap \partial B_n$ and the other in $\partial B_n \setminus S$, $d_z(u, v) + hi_z(u) - lo_z(v) \ge 0$ by Lemma 6.1(1);
  - if both are in $S \cap \partial B_n$, either $u = v$ (sum $= 0$) or $u \neq v$ (sum $\ge 14 > 0$ by Lemma 6.1(2)).
  Thus no negative self-loop exists at $\partial$. Every edge of $\mathcal{D}_z(\emptyset; S, \rho)$ between distinct nodes of $U = \{\partial\} \cup (S \setminus \partial B_n)$ has $\tau_z \ge 0$ by Lemma 6.1(1)–(2). Hence no negative cycle exists, and Lemma 3.2 yields a label state with vortex $z$.

- **(b)** Suppose for contradiction that $(P, g; S, \rho)$ admits no label state with vortex $z'$. Lemma 4.2 supplies a simple negative cycle $C$ of length $m = r_{\mathrm{int}} + k_{\mathrm{int}} + b$ through $z$, where $r_{\mathrm{int}} = |C \cap (P \setminus \partial B_n)| \le W_0$, $k_{\mathrm{int}} = |C \cap (S \setminus \partial B_n)|$, and $b = \mathbf{1}[\partial \in C] \in \{0, 1\}$.
  - **Case $b = 1$:** If $m = 1$ (self-loop at $\partial$), Lemma 4.2(2) gives $2 D_0 \le L_{\mathrm{perim}} \le 11(1) + 4 - 4 = 11$, contradicting $2 D_0 \ge 300$. If $m \ge 2$, removing the $r_{\mathrm{int}} + 1$ vertices of $C \setminus (S \setminus \partial B_n)$ splits the $k_{\mathrm{int}}$ interior islands of $C$ into at most $r_{\mathrm{int}} + 1$ contiguous runs, leaving at least $k_{\mathrm{int}} - (r_{\mathrm{int}} + 1)$ island-to-island edges (each $\tau_{z'} \ge +1$ by Lemma 6.1(2)). At most $2 r_{\mathrm{int}}$ edges are incident to interior real pebbles (each $\tau_{z'} \ge -2$ by Lemma 6.1(3)), and at most $2$ remaining edges are incident to $\partial$ (each $\tau_{z'} \ge -1$ by Lemma 6.1(4)). Since $C$ is negative,
    $$-1 \ge -4 r_{\mathrm{int}} - 2 + (k_{\mathrm{int}} - r_{\mathrm{int}} - 1) \implies k_{\mathrm{int}} \le 5 r_{\mathrm{int}} + 2,$$
    so $m = 1 + r_{\mathrm{int}} + k_{\mathrm{int}} \le 6 r_{\mathrm{int}} + 3$. By Lemma 4.2(2),
    $$2 D_0 \le L_{\mathrm{perim}} \le 11m + 4 - 4 = 11m \le 66 r_{\mathrm{int}} + 33 \le 66 W_0 + 33.$$
    However, for all $n \ge 600$, $2 D_0 = 2\lfloor n / 4 \rfloor \ge (n - 3)/2$, while $66 W_0 + 33 \le 66 n / 600 + 33 = 11n/100 + 33$, so
    $$2 D_0 - (66 W_0 + 33) \ge \frac{39 n}{100} - \frac{69}{2} \ge 234 - \frac{69}{2} > 0,$$
    a contradiction.
  - **Case $b = 0$:** All vertices of $C$ lie in $(P \cup S) \setminus \partial B_n$. If $r_{\mathrm{int}} = 0$, every edge of $C$ is island-to-island ($\tau_{z'} \ge +1$), contradicting negativity; hence $r_{\mathrm{int}} \ge 1$. At most $2 r_{\mathrm{int}}$ edges touch real pebbles ($\tau_{z'} \ge -2$), and at least $k_{\mathrm{int}} - r_{\mathrm{int}}$ edges are island-to-island ($\tau_{z'} \ge +1$), so
    $$-1 \ge -4 r_{\mathrm{int}} + (k_{\mathrm{int}} - r_{\mathrm{int}}) \implies k_{\mathrm{int}} \le 5 r_{\mathrm{int}} - 1,$$
    giving $m = r_{\mathrm{int}} + k_{\mathrm{int}} \le 6 r_{\mathrm{int}} - 1$. By Lemma 4.2(2), $L_{\mathrm{perim}} \le 11m - 4 \le 66 r_{\mathrm{int}} - 15$. Every real pebble $p \in C$ therefore lies within $\|p - z\|_1 \le \lfloor (66 r_{\mathrm{int}} - 15)/2 \rfloor < 33 r_{\mathrm{int}}$ of $z$, so $|P \cap B_1(z, 33 r_{\mathrm{int}})| \ge r_{\mathrm{int}} = (33 r_{\mathrm{int}})/33$, contradicting $z \notin D_I(P)$. $\blacksquare$

---

## 7. Giant Free Component with Islands

**Lemma 7.1 (Giant Free Component with Islands).** *Let $n \ge 600$, $W_0 = \lfloor n / 600 \rfloor$, $|P| \le W_0$, and let $S$ be any island packing. Then $\mathrm{Fr}_I(P) := \Omega \setminus (D_I(P) \cup S)$ has a unique connected component $M_I(P)$ containing strictly more than $|\Omega| / 2$ vertices. Moreover, $P \subseteq P' \implies M_I(P') \subseteq M_I(P)$.*

*Proof.* As in Lemma 5.2, Vitali covering gives disjoint witness balls $B_1(x_1, s_1), \dots, B_1(x_t, s_t)$ with $t \le W_0$, $\sum_{i=1}^t s_i \le 33 W_0$, and $D_I(P) \cap \Omega \subseteq \bigcup_{i=1}^t B_1(x_i, 2 s_i)$.

Let $\Omega^- := \{ (x, y) : D_0 + 1 \le x \le n - 2 - D_0,\; D_0 + 1 \le y \le n - 2 - D_0 \}$ be the interior of $\Omega$ (side length $N_\Omega - 2 \ge 298$). Call a row $y \in [D_0 + 1, n - 2 - D_0]$ **very free** if no covering ball $B_1(x_i, 2 s_i)$ intersects any of the three rows $\{y - 1, y, y + 1\}$, and call a column $x \in [D_0 + 1, n - 2 - D_0]$ **very free** if no $B_1(x_i, 2 s_i)$ intersects $\{x - 1, x, x + 1\}$. Each ball $B_1(x_i, 2 s_i)$ blocks at most $(4 s_i + 1) + 2 = 4 s_i + 3$ rows (and columns) from being very free, so at most
$$\sum_{i=1}^t (4 s_i + 3) \le 4(33 W_0) + 3 W_0 = 135 W_0$$
rows and at most $135 W_0$ columns in $\Omega^-$ fail to be very free. Since $N_\Omega \ge n/2 \ge 300 W_0$ and $N_\Omega \ge 300$, we have $N_\Omega - 2 > 135 W_0$, so very-free rows and very-free columns exist.

1. **Connectivity along each very-free row and column:** Let $y$ be a very-free row. Every vertex in $[D_0, n - 1 - D_0] \times \{y - 1, y, y + 1\}$ lies in $\Omega \setminus D_I(P)$. Whenever row $y$ meets an island $c = (x_c, y) \in S$ with $x_c \in [D_0 + 2, n - 3 - D_0]$, the 4-step detour
   $$(x_c - 1, y) \to (x_c - 1, y + 1) \to (x_c, y + 1) \to (x_c + 1, y + 1) \to (x_c + 1, y)$$
   stays in $\Omega \setminus D_I(P)$ and avoids every island in $S$ (each vertex of the detour lies within $L_1$-distance $2 < 22$ of $c$). Hence all vertices of $([D_0 + 1, n - 2 - D_0] \times \{y\}) \setminus S$ lie in one connected component of $\mathrm{Fr}_I(P)$. Symmetrically, all vertices of $(\{x\} \times [D_0 + 1, n - 2 - D_0]) \setminus S$ for a very-free column $x$ lie in one connected component of $\mathrm{Fr}_I(P)$.
2. **All very-free rows and columns merge into one component $M_I(P)$:** Let $y$ be any very-free row and $x$ any very-free column, and set $q = (x, y) \in \Omega^-$. If $q \notin S$, then $q \in \mathrm{Fr}_I(P)$ joins row $y$ and column $x$. If $q \in S$, choose $s_x, s_y \in \{-1, +1\}$ with $x + s_x, y + s_y \in [D_0 + 1, n - 2 - D_0]$ (possible since $N_\Omega - 2 \ge 2$). Then $(x + s_x, y) \to (x + s_x, y + s_y) \to (x, y + s_y)$ is a 2-step path in $\mathrm{Fr}_I(P)$ joining row $y$ and column $x$ (each vertex lies within $L_1$-distance $2 < 22$ of $q$, so none lies in $S$, and all lie in $\{y - 1, y, y + 1\}$, avoiding $D_I(P)$).
3. **Size count:** Every vertex of $\Omega^- \setminus S$ lying on a very-free row or a very-free column belongs to $M_I(P)$. Vertices of $\Omega$ excluded from $M_I(P)$ are:
   - Border $\Omega \setminus \Omega^-$: $4 N_\Omega - 4$ vertices;
   - Vertices of $\Omega^-$ on neither a very-free row nor a very-free column: at most $(135 W_0)^2$;
   - Islands in $S \cap \Omega^-$: each $c \in S \cap \Omega^-$ owns a pairwise disjoint $L_1$-ball $B_1(c, 10)$ of size $1 + 2 \cdot 10 \cdot 11 = 221$ contained in the $(N_\Omega + 20) \times (N_\Omega + 20)$ square around $\Omega$, so $|S \cap \Omega^-| \le (N_\Omega + 20)^2 / 221$.
   Using $W_0 \le N_\Omega / 300$, we obtain $|M_I(P)| / |\Omega| \ge F(N_\Omega)$, where
   $$F(N) := 1 - \frac{4}{N} + \frac{4}{N^2} - \left(\frac{135}{300}\right)^2 - \frac{(1 + 20/N)^2}{221} = \frac{70{,}099}{88{,}400} - \frac{924}{221 N} + \frac{484}{221 N^2}.$$
   Since $F'(N) = (924 N - 968) / (221 N^3) > 0$ for all $N \ge 2$, $F$ is strictly increasing on $[2, \infty)$; as $N_\Omega \ge 300 > 100$,
   $$\frac{|M_I(P)|}{|\Omega|} \ge F(N_\Omega) > F(100) = \frac{1{,}660{,}559}{2{,}210{,}000} > \frac{1}{2}.$$
Uniqueness and monotonicity $P \subseteq P' \implies M_I(P') \subseteq M_I(P)$ follow as in Lemma 5.2. $\blacksquare$

---

## 8. Semantic Projection and the Existential Pebble Game

Let $\Pi = (C_1, \dots, C_S)$ be any general (DAG-like) resolution refutation of $\psi_n$ (in Baker's CSP resolution or any per-cell Boolean encoding, under any boundary $A^{\mathrm{strict}} \subseteq A \subseteq A^{\mathrm{weak}}$). For every clause $C$ in $\Pi$, define its **semantic clause** $\widetilde{C}$ over the product space $\mathcal{A}^{\mathrm{strict}} = \prod_{v \in B_n} A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ as follows: for each cell $v \in B_n$, let $S_{C, v} \subseteq A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ be the set of arrows $a \in A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ such that $\alpha_v(a)$ satisfies at least one literal of $C$ in $X_v$. Then for every $f \in \mathcal{A}^{\mathrm{strict}}$,
$$C(\alpha(f)) = 1 \iff \exists v \in B_n \text{ such that } f(v) \in S_{C, v}.$$
Set $\mathrm{vars}(\widetilde{C}) := \{ v \in B_n : S_{C, v} \neq \emptyset \}$. Clearly $|\mathrm{vars}(\widetilde{C})| \le w_{\mathrm{cell}}(C)$. If $S_{C, v} = A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ for some $v$, then $\widetilde{C} \equiv \top$ on $\mathcal{A}^{\mathrm{strict}}$.

Given an island packing $(S, \rho)$ (possibly $S = \emptyset$), define the restricted semantic clause $\widetilde{C}|_\rho$:
- If $\widetilde{C} \equiv \top$ or $\rho(c) \in S_{C, c}$ for some $c \in S$, set $\widetilde{C}|_\rho \equiv \top$.
- Otherwise, $\widetilde{C}|_\rho$ is the disjunction $\bigvee_{v \in U} [f(v) \in S_{C, v}]$ on $U = \mathrm{vars}(\widetilde{C}|_\rho) := \mathrm{vars}(\widetilde{C}) \setminus S$.

**Theorem 8.1 (Unified Restricted-Width Lower Bound).** *Let either:*
- *(Case I, No Islands): $n \ge 72$, $S = \emptyset$, $w = \lfloor n / 72 \rfloor$, and $M^* = M$ (Lemma 5.2); or*
- *(Case II, With Islands): $n \ge 600$, $(S, \rho)$ any island packing, $w = W_0 = \lfloor n / 600 \rfloor$, and $M^* = M_I$ (Lemma 7.1).*

*Then in every general resolution refutation $\Pi = (C_1, \dots, C_S)$ of $\psi_n$, there exists a line $C_i$ such that $\widetilde{C}_i|_\rho \not\equiv \top$ and $|\mathrm{vars}(\widetilde{C}_i|_\rho)| \ge w$.*

*Proof.* Assume for contradiction that every line $C_i$ of $\Pi$ with $\widetilde{C}_i|_\rho \not\equiv \top$ satisfies $|\mathrm{vars}(\widetilde{C}_i|_\rho)| < w$. Define the family $\mathcal{H}$ of partial assignments $g : P \to \mathbb{Z}_8$ with $P \subseteq B_n \setminus S$ and $|P| \le w$ such that there exist a vortex $y \in M^*(P)$ and a label state $h$ for $(P, g; S, \rho)$ with vortex $y$.

Verify the four Atserias–Dalmau properties of $\mathcal{H}$:

- **(H1) Nonempty:** $\emptyset \in \mathcal{H}$ by Lemma 6.2(a) (or $h \equiv 0$ in Case I) and $|M^*(\emptyset)| > |\Omega| / 2 > 0$.
- **(H2) Axiom satisfaction:** Every $g \in \mathcal{H}$ (witnessed by $y \in M^*(P)$ and label state $h$) has $g(v) = f_h(v) \in A_{\mathrm{alive}}^{\mathrm{strict}}(v) \subseteq A(v)$ for all $v \in P$. Let $C$ be any axiom of $\psi_n$ with $\widetilde{C}|_\rho \not\equiv \top$ and $\mathrm{vars}(\widetilde{C}|_\rho) = P$:
  - If $C$ is a single-cell axiom on $v$, then $C(\alpha(f)) = 1$ for every $f \in \mathcal{A}^{\mathrm{strict}}$, so $\widetilde{C} \equiv \top$, impossible.
  - If $C$ is an edge axiom on $\{u, v\} \in E_n$, then $P \subseteq \{u, v\} \setminus S$. We claim $y \notin \{u, v\}$. Suppose for contradiction that $y \in \{u, v\}$, without loss of generality $v = y$.
    1. For every $p \in P$, $B_1(p, 6) \subseteq D^*(P)$ whereas $y \notin D^*(P)$, so $\|y - p\|_1 > 6 > 1$. Hence neither $u$ nor $v = y$ can lie in $P$, forcing $P = \emptyset$.
    2. Since $y \notin S$ and $y \notin P = \mathrm{vars}(\widetilde{C}) \setminus S$, we have $y \notin \mathrm{vars}(\widetilde{C})$, i.e., $S_{C, y} = \emptyset$.
    3. Because $y \in \Omega$ lies at distance $D_0 \ge 18 > 3$ from $\partial B_n$, both $y$ and its neighbor $u$ satisfy $A_{\mathrm{alive}}^{\mathrm{strict}}(u) = A_{\mathrm{alive}}^{\mathrm{strict}}(y) = \mathbb{Z}_8$.
    4. Set $a := \rho(u) \in \mathbb{Z}_8$ if $u \in S$, and $a := 0$ if $u \notin S$ (in which case $S_{C, u} = \emptyset$). Since $|a - a| = 0 \le 1$, the pair $(a, a) \in A(u) \times A(y)$ is valid for the edge $\{u, y\}$, so $(\alpha_u(a), \alpha_y(a))$ must satisfy $C$. Because $S_{C, y} = \emptyset$, $\alpha_y(a)$ falsifies every literal of $C$ in $X_y$; hence $\alpha_u(a)$ must satisfy some literal of $C$ in $X_u$, meaning $a \in S_{C, u}$. If $u \in S$, this means $\rho(u) \in S_{C, u}$, forcing $\widetilde{C}|_\rho \equiv \top$; if $u \notin S$, this contradicts $S_{C, u} = \emptyset$.
    Thus $y \notin \{u, v\}$. Consequently $\{u, v\}$ is an edge of $G_n - y$, so $(f_h(u), f_h(v)) \in A_{\mathrm{alive}}^{\mathrm{strict}}(u) \times A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ satisfies $|f_h(u) - f_h(v)| \le 1 \pmod 8$ and agrees with $g$ on $P$ and $\rho$ on $S$. Extending $f_h|_{P \cup S \cup \{u, v\}}$ arbitrarily to $f \in \mathcal{A}^{\mathrm{strict}}$ yields $C(\alpha(f)) = 1$, so $g$ satisfies $\widetilde{C}|_\rho$.
- **(H3) Closure under restriction:** If $g \in \mathcal{H}$ on $P$ and $P' \subseteq P$, then $M^*(P) \subseteq M^*(P')$ (Lemma 5.2 / Lemma 7.1), so the same $(y, h)$ witnesses $g|_{P'} \in \mathcal{H}$.
- **(H4) Extension:** If $g \in \mathcal{H}$ has $|P| < w$ and $v^* \in B_n \setminus (P \cup S)$, set $P' := P \cup \{v^*\}$ ($|P'| \le w$). Choose $y' \in M^*(P') \subseteq M^*(P)$. Since $M^*(P)$ is connected in $\mathrm{Fr}^*(P)$, take a path $y = y_0, y_1, \dots, y_\ell = y'$ in $M^*(P)$. Repeatedly applying Lemma 5.1 (Case I) or Lemma 6.2(b) (Case II) moves the vortex along this path, producing a label state $h'$ for $(P, g; S, \rho)$ with vortex $y'$. Since $y' \in M^*(P') \implies y' \notin P'$, we have $y' \neq v^*$; extending $g$ by $g'(v^*) := f_{h'}(v^*)$ gives $g' \in \mathcal{H}$ witnessed by $(y', h')$.

**Induction along $\Pi$:** We prove by induction on $i = 1, \dots, S$ that if $\widetilde{C}_i|_\rho \not\equiv \top$, then every $g \in \mathcal{H}$ with $\mathrm{dom}(g) = \mathrm{vars}(\widetilde{C}_i|_\rho)$ satisfies $\widetilde{C}_i|_\rho$.

- *Base (axiom):* Holds by (H2).
- *Weakening ($C_j \subseteq C_i$):* If $\widetilde{C}_i|_\rho \not\equiv \top$, then $S_{C_j, v} \subseteq S_{C_i, v}$ for all $v \in B_n$, so either $\widetilde{C}_j|_\rho \equiv \top$ (impossible, as $S_{C_j, v} \subseteq S_{C_i, v}$ would force $\widetilde{C}_i|_\rho \equiv \top$) or $\mathrm{vars}(\widetilde{C}_j|_\rho) \subseteq \mathrm{vars}(\widetilde{C}_i|_\rho) = P$. By (H3) and the induction hypothesis, $g|_{\mathrm{vars}(\widetilde{C}_j|_\rho)}$ satisfies $\widetilde{C}_j|_\rho$, so $g$ satisfies $\widetilde{C}_i|_\rho$.
- *Resolution step (binary Boolean or 8-ary Baker CSP) on a single cell $v^*$:* Let $C_i$ be derived from earlier premises $C_{p_1}, \dots, C_{p_k}$ by resolving on a variable of $X_{v^*}$ (or on cell $v^*$), with $\widetilde{C}_i|_\rho \not\equiv \top$ and $P := \mathrm{vars}(\widetilde{C}_i|_\rho)$ ($|P| < w$). For every cell $u \neq v^*$, every literal of every premise $C_{p_r}$ in $X_u$ is retained in $C_i$, so $S_{C_{p_r}, u} \subseteq S_{C_i, u}$. Hence every premise with $\widetilde{C}_{p_r}|_\rho \not\equiv \top$ satisfies $\mathrm{vars}(\widetilde{C}_{p_r}|_\rho) \subseteq P \cup (\{v^*\} \setminus S)$. Let $g \in \mathcal{H}$ with $\mathrm{dom}(g) = P$.
  - If $v^* \in P \cup S$, set $g' := g$; otherwise ($v^* \notin P \cup S$), since $|P| < w$, use (H4) to extend $g$ to $g' \in \mathcal{H}$ with $\mathrm{dom}(g') = P \cup \{v^*\}$.
  - Extend $g' \cup \rho$ arbitrarily (choosing any value in $A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ for unassigned cells $v$) to a full assignment $f \in \mathcal{A}^{\mathrm{strict}}$.
  - For each premise $C_{p_r}$: if $\widetilde{C}_{p_r}|_\rho \equiv \top$, then $C_{p_r}(\alpha(f)) = 1$ automatically; otherwise $\mathrm{vars}(\widetilde{C}_{p_r}|_\rho) \subseteq \mathrm{dom}(g')$, so by (H3) and the induction hypothesis, $g'|_{\mathrm{vars}(\widetilde{C}_{p_r}|_\rho)}$ satisfies $\widetilde{C}_{p_r}|_\rho$, hence $C_{p_r}(\alpha(f)) = 1$.
  - By soundness of the resolution step on $\alpha(f)$, $C_i(\alpha(f)) = 1$, i.e., $f$ satisfies $\widetilde{C}_i$. Since $f$ agrees with $g$ on $P$ and $\rho$ on $S$, $g$ satisfies $\widetilde{C}_i|_\rho$.

At the final line $C_S = \bot$, $\widetilde{\bot}|_\rho = \bot \not\equiv \top$ has $\mathrm{vars}(\bot) = \emptyset$, so the empty assignment $\emptyset \in \mathcal{H}$ (from (H1)) must satisfy $\bot$, a contradiction. $\blacksquare$

*Proof of Theorem 1.* Take Case I of Theorem 8.1 ($S = \emptyset$): every general resolution refutation $\Pi$ of $\psi_n$ ($n \ge 72$) contains a clause $C_i$ with $w_{\mathrm{lit}}(C_i) \ge w_{\mathrm{cell}}(C_i) \ge |\mathrm{vars}(\widetilde{C}_i)| \ge \lfloor n / 72 \rfloor$. Conversely, Corollary 3.1 of `arXiv:1412.1124v1` constructs a contradiction search tree of depth $O(n)$ and size $2^{O(n)}$ for $\psi_n^{\mathrm{weak}}$ (hence also for $\psi_n^{\mathrm{strict}}$), translating directly into a tree-like (hence general) resolution refutation of width $O(n)$ in Baker's CSP, unary CNF, and 3-bit binary CNF. $\blacksquare$

---

## 9. Local Random Restrictions and Proof of Theorem 2

Let $n \ge 600$, $W_0 := \lfloor n / 600 \rfloor$, and let $\Pi = (C_1, \dots, C_S)$ be any general resolution refutation of $\psi_n$. Define the following probability distribution over island packings $(S, \rho)$:

1. **Proposals:** Set $M := |B_1(21)| = 1 + 2 \cdot 21 \cdot 22 = 925$ (the maximum size of a radius-21 $L_1$-ball in $\mathbb{Z}^2$). Independently for each $c \in B_n \setminus B_{\mathrm{corners}}$, include $c$ in a proposal set $Q$ with probability $p = 1 / M = 1 / 925$.
2. **Contention resolution:** Define
   $$S := \bigl\{ c \in Q : Q \cap \bigl(B_1(c, 21) \setminus \{c\}\bigr) = \emptyset \bigr\}.$$
   Clearly $S \subseteq B_n \setminus B_{\mathrm{corners}}$, and any two distinct $c, c' \in S$ satisfy $\|c - c'\|_1 \ge 22$. Thus $S$ is always a valid island packing.
3. **Random alive arrows:** Conditioned on $S$, independently for each $c \in S$, draw $\rho(c)$ uniformly at random from $A_{\mathrm{alive}}^{\mathrm{strict}}(c)$.

**Lemma 9.1 (Per-Cell Hit Probability and Locality).** *For any clause $C$ with $\widetilde{C} \not\equiv \top$ and every cell $v \in \mathrm{vars}(\widetilde{C}) \setminus B_{\mathrm{corners}}$, let $E_v$ be the event that $v \in S$ and $\rho(v) \in S_{C, v}$. Then:*
1. $\Pr[E_v] > q := \dfrac{1}{22200}$.
2. *The event $E_v$ depends only on the random proposals $Q \cap B_1(v, 21)$ and the uniform draw $\rho(v)$. In particular, if $v_1, \dots, v_K \in \mathrm{vars}(\widetilde{C}) \setminus B_{\mathrm{corners}}$ satisfy $\|v_i - v_j\|_1 \ge 43$ for all $i \neq j$, then the events $E_{v_1}, \dots, E_{v_K}$ are mutually independent.*

*Proof.*
1. For any $v \in B_n \setminus B_{\mathrm{corners}}$, $|(B_1(v, 21) \setminus \{v\}) \cap (B_n \setminus B_{\mathrm{corners}})| \le M - 1 = 924$, so
   $$\Pr[v \in S] \ge \frac{1}{925} \left(1 - \frac{1}{925}\right)^{924} = \frac{924^{924}}{925^{925}} > \frac{1}{3 \cdot 925} = \frac{1}{2775},$$
   where the strict inequality $3 \cdot 924^{924} > 925^{924}$ holds by elementary analysis ($(1 - 1/M)^{M-1} > e^{-1} > 1/3$ for all $M \ge 2$) and exact integer verification. Since $v \in \mathrm{vars}(\widetilde{C})$, $S_{C, v}$ is a nonempty subset of $A_{\mathrm{alive}}^{\mathrm{strict}}(v)$ (whose size is at most $8$), so $\Pr[\rho(v) \in S_{C, v} \mid v \in S] = |S_{C, v}| / |A_{\mathrm{alive}}^{\mathrm{strict}}(v)| \ge 1 / 8$. Hence $\Pr[E_v] > \frac{1}{8 \cdot 2775} = \frac{1}{22200}$.
2. By definition of $S$ and $\rho$, $E_v$ is determined by $\{ \mathbf{1}[u \in Q] : u \in B_1(v, 21) \}$ and $\rho(v)$. If $\|v_i - v_j\|_1 \ge 43 > 21 + 21$, the balls $B_1(v_i, 21)$ and $B_1(v_j, 21)$ are disjoint, so the events $E_{v_1}, \dots, E_{v_K}$ depend on disjoint sets of independent random variables. $\blacksquare$

*Proof of Theorem 2.* Let $K := \max\!\left(0,\; \left\lceil \frac{W_0 - 576}{3613} \right\rceil\right)$, where $N_c = |B_{\mathrm{corners}}| = 576$ and $V := |B_1(42)| = 1 + 2 \cdot 42 \cdot 43 = 3613$. If $K = 0$, the claimed bound is $1$, which holds trivially since every refutation has $S(\Pi) \ge 1$. Assume $K \ge 1$.

Consider any clause $C_i$ of $\Pi$ with $\widetilde{C}_i \not\equiv \top$ and $|\mathrm{vars}(\widetilde{C}_i)| \ge W_0$. Removing $B_{\mathrm{corners}}$ leaves at least $W_0 - 576$ vertices in $\mathrm{vars}(\widetilde{C}_i) \setminus B_{\mathrm{corners}}$. Greedily pick a maximal subset $\{v_1, \dots, v_r\} \subseteq \mathrm{vars}(\widetilde{C}_i) \setminus B_{\mathrm{corners}}$ pairwise at $L_1$-distance at least $43$; each chosen vertex eliminates at most $|B_1(42)| = 3613$ vertices, so $r \ge \lceil (W_0 - 576) / 3613 \rceil = K$. By Lemma 9.1,
$$\Pr\bigl[\widetilde{C}_i|_\rho \not\equiv \top\bigr] \le \Pr\left[\bigcap_{j=1}^K \neg E_{v_j}\right] = \prod_{j=1}^K (1 - \Pr[E_{v_j}]) < (1 - q)^K = \left(\frac{22199}{22200}\right)^K.$$
By the union bound over all at most $S(\Pi)$ wide clauses in $\Pi$,
$$\Pr\bigl[\exists i \in \{1, \dots, S(\Pi)\} : |\mathrm{vars}(\widetilde{C}_i)| \ge W_0 \text{ and } \widetilde{C}_i|_\rho \not\equiv \top\bigr] < S(\Pi) \cdot \left(\frac{22199}{22200}\right)^K.$$
If $S(\Pi) \le (22200 / 22199)^K$, this probability is strictly less than $1$, so there exists a realization $(S, \rho)$ such that every clause $C_i$ of $\Pi$ with $|\mathrm{vars}(\widetilde{C}_i)| \ge W_0$ satisfies $\widetilde{C}_i|_\rho \equiv \top$. Consequently, every clause with $\widetilde{C}_i|_\rho \not\equiv \top$ has $|\mathrm{vars}(\widetilde{C}_i|_\rho)| \le |\mathrm{vars}(\widetilde{C}_i)| < W_0$, contradicting Case II of Theorem 8.1!

Therefore,
$$S(\Pi) > \left(\frac{22200}{22199}\right)^K.$$
Finally, by exact integer exponentiation, $22200^{15400} > 2 \cdot 22199^{15400}$ (since $\ln(22200/22199) > 1/22200 > \ln(2)/15400$), so $(22200/22199)^K \ge 2^{K / 15400} \ge 2^{(\lfloor n/600 \rfloor - 576) / (3613 \cdot 15400)} = 2^{(\lfloor n/600 \rfloor - 576) / 55640200} = 2^{\Omega(n)}$ for all $n \ge 346{,}200$. The matching $2^{O(n)}$ upper bound follows from `arXiv:1412.1124v1` Corollary 3.1. $\blacksquare$

---

## 10. Mechanical Verification Summary

The accompanying pure-stdlib exact-arithmetic script `verify.py` (zero `float`, zero `complex`, zero `/` division, zero negative powers, passing `.venv/bin/python -B -W error -u`) independently verifies every finite lemma and numerical inequality of the proof:

1. **Frame compatibility & 4-potential inequality (Lemmas 2.1–2.2):** Exhaustively checked on every directed edge of $G_n - z$ across multiple grid sizes ($n \in \{20, 32, 44\}$) and vortices, plus exact Dial shortest-path verification of $d_z(p, q) \ge \|p - q\|_1 - 4$ and tightness ($d_z = \|p - q\|_1 - 4$).
2. **Half-plane distance refinement (Lemma 2.3):** Verified on all four sides (bottom, right, top, left) for $y_z, x_z \ge 15$ against exact Dijkstra distances.
3. **Forced boundary sheet & exact gauge transformation (Lemmas 3.1, 4.1):** Verified exhaustively on every edge and boundary cell for all four single-step vortex directions ($\pm e_1, \pm e_2$).
4. **Canonical island representatives, term bounds, and explicit McShane–Whitney label states (Lemmas 3.2, 6.1, 6.2(a)):** Verified on dense island packings covering boundary layers $0, 1, 2, 3..10$ and deep interior (including islands directly on rays and on $\partial B_n$), constructing explicit valid `ARROWS` colorings of $G_n - z$ and verifying zero violations.
5. **Adversarial single-step vortex moves & negative-cycle certificates (Lemmas 4.2, 5.1, 6.2(b)):** Verified across adversarial pebble+island configurations (including boundary pebbles), confirming exact Bellman–Ford negative-cycle certificates obey the exact perimeter ($7m + 4b - 8$) and $6r$/$33r$/$2D_0$ radius bounds (with $\{z\}$-deleted cycle passage independently verified in `notes/check-58-verify.py` and `AUDIT.md`).
6. **Giant free component & exact size-bound arithmetic (Lemmas 5.2, 7.1, 9.1, Theorems 1–2):** All rational/integer inequalities ($2 \cdot 25^2 < 36^2$, $1{,}660{,}559/2{,}210{,}000 > 1/2$, $3 \cdot 924^{924} > 925^{924}$, $22200^{15400} > 2 \cdot 22199^{15400}$, ball sizes $221, 925, 3613, 576$, and boundary exclusion for $n = 72$ and $n = 600$) verified in exact integer/`Fraction` arithmetic, plus AST self-audit confirming zero prohibited operations.

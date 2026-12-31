# Counterexample to the Lubiw–O'Rourke Convex-Cap Edge-Unfolding Conjecture

## 1. Conjecture Statement and Verdict

In *Angle-monotone Paths in Non-obtuse Triangulations* (*CCCG 2017*, `arXiv:1707.00219v1`, Section 5, `AngMono.tex` L777–781), Anna Lubiw and Joseph O'Rourke conjecture:

> **Conjecture (Lubiw–O'Rourke, 2017).** *For an acutely triangulated convex cap $C$ with sufficiently small $\Phi$ bounding face normals, the spanning forest $\mathcal{F}_\bot$ resulting from Algorithm 1 lifts to a cut forest $\mathcal{F}$ that edge-unfolds $C$ without overlap.*

**Verdict: FALSE (Disproved for every $\Phi > 0$, even on a single fixed strictly acute combinatorial triangulation).**

Specifically, we construct an explicit 58-vertex, 94-triangle one-parameter family of strictly convex, strictly acutely triangulated polyhedral caps $C(\varepsilon)$ ($\varepsilon \in (0, 10^{-3}]$) whose horizontal boundary in $\{z = 0\}$ is a strictly convex 20-gon inscribed in a circle, maximum face-normal deviation $\Phi(\varepsilon) \le \arctan(130\,\varepsilon) \to 0^+$ as $\varepsilon \to 0^+$, and a valid Algorithm 1 boundary-rooted spanning forest $\mathcal{F}_\bot$ (independent of $\varepsilon$) whose lifted cut forest $\mathcal{F}$ produces a **strict positive-area 2D triangle-triangle overlap** in the planar edge-unfolding of $C(\varepsilon)$ for **every** $\varepsilon \in (0, 10^{-3}]$.

### Scope and Relationship to O'Rourke (*SoCG 2018*)

- **Literal conjecture (refuted here):** Algorithm 1 (`AngMono.tex` L640–675) grows $\beta_j$-monotone paths in four disjoint quadrants $Q_0, Q_1, Q_2, Q_3$ around an interior origin vertex $s$ using the **closed** $90^\circ$ wedges $W(\beta_j, v)$ (`AngMono.tex` L176–181: *"$W$ is closed along (i.e., includes) both rays"*; L617–622: *"$Q_0$ is the quadrant coincident with $W(\beta, s)$ when $\beta = 45^\circ$, closed along the $x$-axis and open along the $y$-axis, and includes the origin $s$"*), with no tie-breaking restriction forbidding edges along wedge boundaries. As shown below, any run of Algorithm 1 on our fixed mesh starting at $s = v_0 \in Q_0$ with initial path $v_0 \to v_1 \to v_2$ overlaps for every $\varepsilon \in (0, 10^{-3}]$.
- **Exact mechanism of failure:** The authors' heuristic argument (`AngMono.tex` L768–770) asserts that choosing $\Phi$ small enough ensures *"without any turn angle in any path in any tree of $\mathcal{F}$ exceeding $90^\circ$."* Because $W(45^\circ, v)$ is closed on both boundary rays, a $45^\circ$-monotone path in $C_\bot$ can make an exact $90^\circ$ left turn ($v_0 \to v_1 \to v_2$, stepping at $0^\circ$ then $90^\circ$). Lifting $C_\bot$ to $z = \varepsilon h(x,y)$ expands the 3D right-hand fan angle around $v_1$ from $\frac{3\pi}{2}$ to $\rho_1(\varepsilon) = \frac{3\pi}{2} + \delta_1(\varepsilon)$ with $\delta_1(\varepsilon) = \Theta(\varepsilon^2) > 0$, while simultaneously creating Gaussian curvature $\omega_0(\varepsilon) = \Theta(\varepsilon^2) > 0$ at $v_0$. Because **both** effects scale as $\Theta(\varepsilon^2) = \Theta(\Phi^2)$, making $\Phi \to 0^+$ does not eliminate the overlap whenever $\frac{1}{2}\omega_0(\varepsilon) < \delta_1(\varepsilon)$.
- **Positive complementary result:** In *Edge-Unfolding Nearly Flat Convex Caps* (*SoCG 2018*, `doi:10.4230/LIPIcs.SoCG.2018.64`, `arXiv:1707.01006`), O'Rourke proved that every nearly flat acutely triangulated convex cap *does* admit a non-overlapping edge-unfolding if Algorithm 1 is **replaced** by paths confined to strictly narrower wedges of width $\theta = 90^\circ - \alpha' < 90^\circ$ (with $\Phi \approx 0.36\sqrt{\alpha}$ in the abstract), preventing exact $90^\circ$ turns so that $O(\Phi^2)$ 3D distortion cannot overcome the $\alpha' > 0$ angular slack. Our construction demonstrates that this modification is **necessary**: Algorithm 1 as literally stated in `arXiv:1707.00219v1` fails down to $\Phi \to 0^+$.

---

## 2. Explicit Construction of the Cap Family $C(\varepsilon)$

### 2.1 Planar Triangulation $C_\bot$

Let $(c_x, c_y) = (-25, 25)$ and $R = 65$ ($R^2 = 4225$). The vertex set $V = \{p_0, \dots, p_{57}\} \subset \mathbb{Z}^2$ consists of 38 interior vertices ($0 \le i \le 37$) and 20 boundary vertices ($38 \le i \le 57$) lying exactly on the Pythagorean circle $(x + 25)^2 + (y - 25)^2 = 65^2$. In particular:
$$p_0 = (0, 0), \qquad p_1 = (14, 0), \qquad p_2 = (14, 14), \qquad p_3 = (3, 11), \qquad p_4 = (31, 11), \qquad p_5 = (9, -9).$$
The complete list of all 58 exact integer coordinates `PTS` and all 94 counter-clockwise triangles `TRIS` is stored verbatim in [verify.py](verify.py). All 58 vertices are distinct, the 20 boundary vertices $p_{38}, \dots, p_{57}$ form a strictly convex 20-gon in counter-clockwise order, all 38 interior vertices lie strictly inside this 20-gon, and the 94 triangles form a valid planar manifold triangulation $C_\bot$ of this 20-gon with $V = 58$, $E = 151$ ($20$ boundary, $131$ interior), $F = 94$, Euler characteristic $\chi = 58 - 151 + 94 = 1$, and exact doubled area $2\,\operatorname{Area}(C_\bot) = 26052$.

### 2.2 Paraboloid Lifting $C(\varepsilon)$

Define the exact integer height function
$$h(x, y) := 65^2 - (x + 25)^2 - (y - 25)^2 \in \mathbb{Z}, \qquad h_i := h(p_i).$$
For every $\varepsilon > 0$, define the 3D vertex coordinates
$$V_i(\varepsilon) := \bigl(x_i,\; y_i,\; \varepsilon h_i\bigr) \in \mathbb{R}^3 \qquad (0 \le i \le 57),$$
and let $C(\varepsilon)$ be the piecewise-linear triangulated surface with face set `TRIS` on vertices $\{V_i(\varepsilon)\}$.

**Lemma 1 (Exact Convex Cap Geometry and $\Phi(\varepsilon) \to 0^+$).** *For every $\varepsilon \in (0, 10^{-3}]$:*
1. *(Horizontal base)* $h_i = 0$ for all $20$ boundary vertices $i \in \{38, \dots, 57\}$, and $h_i > 0$ for all $38$ interior vertices $i \in \{0, \dots, 37\}$.
2. *(Strict convexity across every interior edge)* Writing $\det_3(p_u, p_v, p_w) := (x_v - x_u)(y_w - y_u) - (y_v - y_u)(x_w - x_u)$ for the signed doubled area, for every one of the $131$ interior edges $e = (a, b)$ shared by CCW triangles $(a, b, c)$ and $(b, a, d)$, the exact orientation determinant
   $$\operatorname{fold}(a,b;c,d) := h_d\det_3(p_a,p_b,p_c) - h_c\det_3(p_a,p_b,p_d) + h_b\det_3(p_a,p_c,p_d) - h_a\det_3(p_b,p_c,p_d)$$
   satisfies $\operatorname{fold}(a,b;c,d) \le -12936 < 0$. Hence $C(\varepsilon)$ is strictly concave as a graph over $C_\bot$ with no coplanar adjacent faces; extending its $20$ boundary face planes slightly below $z = 0$ and capping at $z = -1$ produces a convex polyhedron $P(\varepsilon)$ with $C(\varepsilon) = P(\varepsilon) \cap \{z \ge 0\}$.
3. *(Vanishing face-normal bound)* Every triangle $T \in \text{TRIS}$ has linear slope vector $g_T = (g_{T,x}, g_{T,y})$ satisfying $\|g_T\|^2 \le 130^2 = 16900$. Therefore every upward unit face normal $n_T(\varepsilon) = (-\varepsilon g_{T,x}, -\varepsilon g_{T,y}, 1)/\sqrt{1 + \varepsilon^2 \|g_T\|^2}$ makes angle $\phi_T(\varepsilon) = \arctan(\varepsilon\|g_T\|) \le 130\,\varepsilon$ with $(0, 0, 1)$, so $\Phi(\varepsilon) := \max_T \phi_T(\varepsilon) \le 130\,\varepsilon \to 0^+$ as $\varepsilon \to 0^+$.
4. *(Strict acuteness in both 2D and 3D)* Every one of the $282$ triangle corners $(i; j, k)$ satisfies $(p_j - p_i)\cdot(p_k - p_i) > 0$ (in fact $\cos^2\theta_{i;j,k}(0) > \frac{1}{81}$, so all 2D angles are strictly below $\arccos(\frac{1}{9}) < 83.63^\circ$) and
   $$(V_j(\varepsilon) - V_i(\varepsilon))\cdot(V_k(\varepsilon) - V_i(\varepsilon)) = C + a b\,\varepsilon^2 > 0 \qquad \forall\,\varepsilon \in (0, 10^{-3}],$$
   where $C = (p_j - p_i)\cdot(p_k - p_i)$, $a = h_j - h_i$, $b = h_k - h_i$.

*Proof.* Items (1)–(3) are finite exact integer identities verified directly across all 58 vertices, 131 interior edges, and 94 triangles in [verify.py](verify.py). For item (4), the 3D dot product $C + a b t$ is affine in $t := \varepsilon^2 \in [0, 10^{-6}]$, so it is strictly positive on $[0, 10^{-6}]$ if and only if it is strictly positive at both endpoints $t = 0$ ($C > 0$) and $t = 10^{-6}$ ($10^6 C + a b > 0$), both certified in pure exact integer arithmetic in [verify.py](verify.py). $\square$

---

## 3. Execution of Literal Algorithm 1

Place the Cartesian coordinate origin at the interior vertex $s := p_0 = (0, 0)$. Following `AngMono.tex` L617–622 verbatim, partition the plane into four pairwise disjoint quadrants:
$$Q_0 = \{x \ge 0,\; y \ge 0\} \setminus \{x = 0,\; y > 0\}, \quad Q_1 = \{x \le 0,\; y > 0\}, \quad Q_2 = \{x < 0,\; y \le 0\}, \quad Q_3 = \{x \ge 0,\; y < 0\},$$
with corresponding closed $90^\circ$ wedges $W(\beta_j, u)$ ($\beta_j = 45^\circ + j\cdot 90^\circ$):
$$W(\beta_0, u) = u + \mathbb{R}_{\ge 0}^2, \quad W(\beta_1, u) = u + (\mathbb{R}_{\le 0}\times\mathbb{R}_{\ge 0}), \quad W(\beta_2, u) = u + \mathbb{R}_{\le 0}^2, \quad W(\beta_3, u) = u + (\mathbb{R}_{\ge 0}\times\mathbb{R}_{\le 0}).$$

Observe that $p_0 = (0,0)$, $p_1 = (14,0)$, and $p_2 = (14,14)$ all lie in $Q_0$, and both mesh edges $p_0 \to p_1 = (14, 0)$ and $p_1 \to p_2 = (0, 14)$ lie in the closed wedge $W(45^\circ, \cdot)$.

**Lemma 2 (Valid Algorithm 1 Cut Forest and Forced Local Degrees).** *Running Algorithm 1 from $s = p_0$, starting the path from $p_0$ in $Q_0$ via $p_0 \to p_1 \to p_2$ and growing any valid $\beta_j$-monotone paths from all remaining interior vertices (e.g., choosing the smallest-index neighbor in $W(\beta_j, u)$, as executed in [verify.py](verify.py)), outputs a boundary-rooted spanning forest $\mathcal{F}_\bot = F_0 \cup F_1 \cup F_2 \cup F_3$ such that:*
1. *Every directed step $u \to w$ in $F_j$ is an edge of $C_\bot$ lying in $W(\beta_j, u)$ with both $u, w \in Q_j$.*
2. *$F_0, F_1, F_2, F_3$ are pairwise vertex-disjoint (even at their boundary roots), acyclic, span all $38$ interior vertices with $|\mathcal{F}_\bot| = 38$, and each component has a unique root on $\partial C_\bot$.*
3. *The dual graph of $C(\varepsilon) \setminus \mathcal{F}$ is a spanning tree of all $94$ triangles ($93$ uncut interior edges).*
4. *Regardless of how the remaining paths are chosen, **no** vertex $u \in Q_0 \setminus \{p_0, p_1\}$ satisfies $p_0 \in W(45^\circ, u)$ or $p_1 \in W(45^\circ, u)$. Consequently, $\deg_{\mathcal{F}}(p_0) = 1$ (incident solely to $(0, 1)$) and $\deg_{\mathcal{F}}(p_1) = 2$ (incident solely to $(0, 1)$ and $(1, 2)$).*

*Proof.* For (4), any $u = (x, y) \in Q_0$ has $x \ge 0$ and $y \ge 0$; thus $p_0 = (0,0) \in W(45^\circ, u)$ forces $x \le 0, y \le 0 \implies u = p_0$, and $p_1 = (14,0) \in W(45^\circ, u)$ forces $0 \le x \le 14$ and $y = 0$, which holds on $V$ only for $u \in \{p_0, p_1\}$. Since $F_1, F_2, F_3$ remain entirely within $Q_1, Q_2, Q_3$ respectively (disjoint from $Q_0$), no other forest path can ever enter $p_0$ or $p_1$. Properties (1)–(3) are directly verified in exact integer arithmetic by [verify.py](verify.py). $\square$

---

## 4. Analytic Proof of Strict Overlap for All $\varepsilon \in (0, 10^{-3}]$

### 4.1 Local Unfolding Geometry Around $v_0$ and $v_1$

Consider the planar edge-unfolding $\mathcal{U}(\varepsilon)$ obtained by cutting $\mathcal{F}$ and developing the 94 faces of $C(\varepsilon)$ along the dual spanning tree of Lemma 2(3).

Because $\deg_{\mathcal{F}}(p_0) = 1$ (only edge $(0, 1)$ is cut), all six triangles incident to $p_0$ remain glued across the five uncut interior edges $(0,3), (0,12), (0,22), (0,37), (0,5)$ in counter-clockwise cyclic order:
$$\text{Fan}_0 := \bigl[(0,1,3),\; (0,3,12),\; (0,12,22),\; (0,22,37),\; (0,37,5),\; (0,5,1)\bigr].$$
Let $T_L := (1, 3, 0) = (0, 1, 3)$ denote the triangle on the left side of directed edge $p_0 \to p_1$, and let $\omega_0(\varepsilon) := 2\pi - \sum_{T \in \text{Fan}_0} \theta_{0, T}(\varepsilon)$ be the discrete Gaussian curvature (angle deficit) of $C(\varepsilon)$ at $p_0$. Place the unfolded image $u_0$ of $p_0$ at $(0, 0)$ and the right copy $r_1$ of $p_1$ (vertex $1$ of $(0, 5, 1)$) at $(L_{01}(\varepsilon), 0)$, where $L_{01}(\varepsilon) := \|V_1(\varepsilon) - V_0(\varepsilon)\|$. Sweeping clockwise around $u_0$ through all six glued faces of $\text{Fan}_0$ covers total angle $2\pi - \omega_0(\varepsilon)$, placing the left copy $\ell_1$ of $p_1$ (vertex $1$ of $T_L$) at
$$\ell_1 = \bigl(L_{01}(\varepsilon)\cos\omega_0(\varepsilon),\; L_{01}(\varepsilon)\sin\omega_0(\varepsilon)\bigr).$$
Whenever $0 < \omega_0(\varepsilon) < 2\pi$, the displacement vector from $r_1$ to $\ell_1$ has exact length and polar angle
$$\|\ell_1 - r_1\| = 2 L_{01}(\varepsilon)\sin\frac{\omega_0(\varepsilon)}{2}, \qquad \arg(\ell_1 - r_1) = \frac{\pi}{2} + \frac{\omega_0(\varepsilon)}{2}. \tag{1}$$

Next, because $\deg_{\mathcal{F}}(p_1) = 2$ (only edges $(0,1)$ and $(1,2)$ are cut), the four triangles incident to $p_1$ on the **right** side of the directed cut chain $p_0 \to p_1 \to p_2$ remain glued across the three uncut interior edges $(1,5), (1,45), (1,4)$ in counter-clockwise order:
$$\text{Fan}_1^+ := \bigl[(1,0,5),\; (1,5,45),\; (1,45,4),\; (1,4,2)\bigr],$$
ending with triangle $T_R := (1, 4, 2)$. Let
$$\rho_1(\varepsilon) := \sum_{T \in \text{Fan}_1^+} \theta_{1, T}(\varepsilon), \qquad \delta_1(\varepsilon) := \rho_1(\varepsilon) - \frac{3\pi}{2},$$
and let $\theta_R(\varepsilon) := \theta_{1, T_R}(\varepsilon)$ be the 3D interior angle of $T_R$ at $p_1$. Starting from edge $r_1 \to u_0$ (polar angle $\pi$) and sweeping counter-clockwise around $r_1$ through $\text{Fan}_1^+$, the two sides of $T_R$ incident to $r_1$ — namely $r_1 \to r_4$ and $r_1 \to r_2$ (the right copy of $p_1 p_2$) — lie at polar angles
$$\arg(r_4 - r_1) \equiv \frac{\pi}{2} + \delta_1(\varepsilon) - \theta_R(\varepsilon), \qquad \arg(r_2 - r_1) \equiv \frac{\pi}{2} + \delta_1(\varepsilon) \pmod{2\pi}. \tag{2}$$

Let $h_R(\varepsilon)$ denote the altitude of triangle $T_R$ from vertex $V_1(\varepsilon)$ to opposite edge $V_4(\varepsilon)V_2(\varepsilon)$. In the plane of $\mathcal{U}(\varepsilon)$, the open triangle $\operatorname{int}(T_R)$ contains the intersection of the open angular sector between rays $r_1 \to r_4$ and $r_1 \to r_2$ with the open disk $B(r_1, h_R(\varepsilon))$ (since every point within distance $h_R(\varepsilon)$ of $r_1$ lies strictly on the $r_1$-side of line $r_4 r_2$). Comparing (1) and (2), the vertex $\ell_1$ of $T_L$ lies strictly inside $\operatorname{int}(T_R)$ whenever
$$\delta_1(\varepsilon) - \theta_R(\varepsilon) \;<\; \frac{\omega_0(\varepsilon)}{2} \;<\; \delta_1(\varepsilon) \qquad\text{and}\qquad 0 \;<\; 2 L_{01}(\varepsilon)\sin\frac{\omega_0(\varepsilon)}{2} \;<\; h_R(\varepsilon). \tag{3}$$

### 4.2 Exact Closed-Form Corner-Angle Derivative Lemma

To certify (3) rigorously across the **entire continuum** $\varepsilon \in (0, 10^{-3}]$ with pure exact integer arithmetic, consider any acute CCW triangle corner $(i; j, k)$ with 2D edge vectors $u = p_j - p_i$, $v = p_k - p_i$, exact integer quantities
$$A := \|u\|^2 > 0, \quad B := \|v\|^2 > 0, \quad C := u \cdot v > 0, \quad S := u \times v > 0 \quad (AB = C^2 + S^2),$$
height differences $a := h_j - h_i$, $b := h_k - h_i$, and $D := A b^2 + B a^2 - 2 C a b = \|b u - a v\|^2 \ge 0$. Parameterize by $t := \varepsilon^2 \in [0, T_0]$ with $T_0 := 10^{-6}$.

**Lemma 3 (Exact Corner-Angle Derivative and Rational Bounds).** *Let $\theta(t) := \arccos\!\bigl((C + abt)/\sqrt{(A + a^2 t)(B + b^2 t)}\bigr) \in (0, \frac{\pi}{2})$ for $t \in [0, T_0]$. Then:*
1. *For every $t \in [0, T_0]$,*
   $$\theta'(t) = \frac{N_0 - N_1 t}{(A + a^2 t)(B + b^2 t)\sqrt{S^2 + D t}}, \qquad N_0 := \frac{C(Ba^2 + Ab^2) - 2 A B a b}{2}, \quad N_1 := \frac{a b D}{2}. \tag{4}$$
2. *The denominator $W(t) := (A + a^2 t)(B + b^2 t)\sqrt{S^2 + D t}$ is non-decreasing on $[0, T_0]$ and satisfies $W_0 \le W(t) \le W_{\mathrm{hi}}$, where $W_0 := A B S$ and $W_{\mathrm{hi}} := (A + a^2 T_0)(B + b^2 T_0)\bigl(S + \frac{D T_0}{2 S}\bigr)$.*
3. *With $M_{\min} := \min(N_0, N_0 - N_1 T_0)$ and $M_{\max} := \max(N_0, N_0 - N_1 T_0)$, every $t \in (0, T_0]$ satisfies $L \cdot t \le \theta(t) - \theta(0) \le U \cdot t$, where*
   $$L := \begin{cases} M_{\min}/W_{\mathrm{hi}} & \text{if } M_{\min} \ge 0, \\ M_{\min}/W_0 & \text{if } M_{\min} < 0, \end{cases} \qquad U := \begin{cases} M_{\max}/W_0 & \text{if } M_{\max} \ge 0, \\ M_{\max}/W_{\mathrm{hi}} & \text{if } M_{\max} < 0. \end{cases}$$

*Proof.* Set $P := A + a^2 t$ and $Q := B + b^2 t$. Direct expansion yields
$$P Q - (C + a b t)^2 = (AB - C^2) + (Ab^2 + Ba^2 - 2Cab)t = S^2 + D t > 0,$$
so $\sin\theta(t) = \sqrt{S^2 + D t}/\sqrt{P Q}$. Differentiating $\cos\theta(t) = (C + abt)/\sqrt{P Q}$ gives
$$-\sin\theta(t)\,\theta'(t) = \frac{2ab P Q - (C + abt)(a^2 Q + b^2 P)}{2 (P Q)^{3/2}}.$$
Expanding the numerator, the $t^2$ terms $2a^3 b^3 t^2 - 2a^3 b^3 t^2$ cancel identically, leaving
$$2 A B a b - C(Ba^2 + Ab^2) + a b(Ab^2 + Ba^2 - 2Cab)\,t = -2 N_0 + 2 N_1 t.$$
Dividing by $-\sin\theta(t)$ yields (4). Since $A, B, S > 0$ and $a^2, b^2, D \ge 0$, $W(t)$ is non-decreasing on $[0, T_0]$, and $(S + \frac{D T_0}{2 S})^2 = S^2 + D T_0 + (\frac{D T_0}{2 S})^2 \ge S^2 + D T_0$ yields $W(t) \le W_{\mathrm{hi}}$. Since $N_0 - N_1 s \in [M_{\min}, M_{\max}]$ for all $s \in [0, T_0]$, we have $L \le \theta'(s) \le U$ on $[0, T_0]$; integrating from $0$ to $t$ gives (3). $\square$

### 4.3 Main Disproof Theorem

**Theorem 4.** *For every $\varepsilon \in (0, 10^{-3}]$, the acutely triangulated convex cap $C(\varepsilon)$ with Algorithm 1 cut forest $\mathcal{F}$ of Lemma 2 unfolds in the plane with $\ell_1 \in \operatorname{int}(T_R)$. In particular, triangles $T_L = (1, 3, 0)$ and $T_R = (1, 4, 2)$ overlap in a region of strictly positive 2D area, while $\Phi(\varepsilon) \le 130\,\varepsilon \to 0^+$ as $\varepsilon \to 0^+$.*

*Proof.* At $t = 0$ (the 2D projection $C_\bot$), the six consecutive CCW acute wedges of $\text{Fan}_0$ complete one full turn around $p_0$, so $\sum_{T \in \text{Fan}_0} \theta_{0, T}(0) = 2\pi$; similarly, the four consecutive CCW acute wedges of $\text{Fan}_1^+$ sweep from $p_0 - p_1 = (-14, 0)$ (angle $\pi$) through the third, fourth, and first quadrants to $p_2 - p_1 = (0, 14)$ (angle $\frac{5\pi}{2}$), so $\sum_{T \in \text{Fan}_1^+} \theta_{1, T}(0) = \frac{3\pi}{2}$. (Both topological angle sums are certified directly by exact integer quadrant/cross-product transitions in [verify.py](verify.py).)

Applying Lemma 3 with $T_0 = 10^{-6}$ to each of the six corners of $\text{Fan}_0$ and each of the four corners of $\text{Fan}_1^+$ yields exact rational sums (computed in exact integer arithmetic by [verify.py](verify.py)):

| Corner | $\theta'(0)$ (approx.) | Exact $L$ bound (approx.) | Exact $U$ bound (approx.) |
| :--- | ---: | ---: | ---: |
| $\text{Fan}_0$: $(0, 1, 3)$ | $+2205.92$ | $+2189.28$ | $+2210.21$ |
| $\text{Fan}_0$: $(0, 3, 12)$ | $-667.82$ | $-669.52$ | $-664.56$ |
| $\text{Fan}_0$: $(0, 12, 22)$ | $+207.39$ | $+205.48$ | $+207.39$ |
| $\text{Fan}_0$: $(0, 22, 37)$ | $+1799.53$ | $+1790.28$ | $+1800.79$ |
| $\text{Fan}_0$: $(0, 37, 5)$ | $-2322.44$ | $-2335.59$ | $-2292.87$ |
| $\text{Fan}_0$: $(0, 5, 1)$ | $-2023.00$ | $-2036.24$ | $-1993.83$ |
| **$\omega_0(\varepsilon)/\varepsilon^2 = -\sum (\theta - \theta_0)/\varepsilon^2$** | **$+800.42$** | **$+732.87 > 732$** | **$+856.31 < 857$** |
| $\text{Fan}_1^+$: $(1, 0, 5)$ | $+2390.43$ | $+2371.75$ | $+2393.60$ |
| $\text{Fan}_1^+$: $(1, 5, 45)$ | $+128.28$ | $+116.00$ | $+128.28$ |
| $\text{Fan}_1^+$: $(1, 45, 4)$ | $-5128.78$ | $-5171.06$ | $-5017.64$ |
| $\text{Fan}_1^+$: $(1, 4, 2)$ ($= T_R$) | $+4040.76$ | $+4001.81$ | $+4049.58$ |
| **$\delta_1(\varepsilon)/\varepsilon^2 = \sum (\theta - \theta_0)/\varepsilon^2$** | **$+1430.70$** | **$+1318.50 > 1318$** | **$+1553.81 < 1554$** |

Therefore, for **every** $\varepsilon \in (0, 10^{-3}]$:
1. **Strict upper angular inequality ($\frac{1}{2}\omega_0 < \delta_1$ with $>3\times$ margin):**
   $$366\,\varepsilon^2 \;<\; \frac{\omega_0(\varepsilon)}{2} \;<\; \frac{857}{2}\,\varepsilon^2 \;=\; 428.5\,\varepsilon^2 \;<\; 1318\,\varepsilon^2 \;<\; \delta_1(\varepsilon) \;<\; 1554\,\varepsilon^2.$$
2. **Strict lower angular inequality ($\delta_1 - \theta_R < 0 < \frac{1}{2}\omega_0$):**
   For $T_R = (1, 4, 2)$, we have $L_{T_R} > 4001 > 0$, so $\theta_R(\varepsilon) \ge \theta_R(0)$. At $\varepsilon = 0$, $u_R = (17, 11)$ and $v_R = (0, 14)$ satisfy $A_R = 410$, $B_R = 196$, $C_R = 154$, and $2 C_R^2 = 47432 < 80360 = A_R B_R$, hence $\cos^2\theta_R(0) < \frac{1}{2}$ and $\theta_R(\varepsilon) \ge \theta_R(0) > \frac{\pi}{4} > \frac{3}{4}$. Meanwhile $\delta_1(\varepsilon) < 1554 \cdot 10^{-6} < \frac{3}{4}$, so $\delta_1(\varepsilon) - \theta_R(\varepsilon) < 0 < \frac{1}{2}\omega_0(\varepsilon)$.
3. **Strict radial altitude containment ($0 < 2 L_{01}\sin\frac{\omega_0}{2} < h_R$):**
   Since $h_1 - h_0 = -896$, we have $L_{01}(\varepsilon)^2 = 14^2 + 896^2 \varepsilon^2 \le 196 + 802816 \cdot 10^{-6} < 225 = 15^2$, so $L_{01}(\varepsilon) < 15$. Hence
   $$0 \;<\; 2 L_{01}(\varepsilon)\sin\frac{\omega_0(\varepsilon)}{2} \;<\; L_{01}(\varepsilon)\,\omega_0(\varepsilon) \;<\; 15 \cdot 857 \cdot 10^{-6} \;<\; 1.$$
   On the other hand, the 3D cross-product norm $\|(V_4(\varepsilon) - V_1(\varepsilon)) \times (V_2(\varepsilon) - V_1(\varepsilon))\|$ is at least the magnitude of its $z$-component, namely $S_R = |(p_4 - p_1) \times (p_2 - p_1)| = 238$, while $\|V_2(\varepsilon) - V_4(\varepsilon)\|^2 = \|(-17, 3)\|^2 + (h_2 - h_4)^2 \varepsilon^2 = 298 + (h_2 - h_4)^2 \varepsilon^2$. Since $100\bigl(298 + (h_2 - h_4)^2 \cdot 10^{-6}\bigr) < 238^2 = 56644$ (verified in exact integer arithmetic in [verify.py](verify.py)), we obtain $h_R(\varepsilon) > 10 > 1 > \|\ell_1 - r_1\|$.

Thus both inequalities of (3) hold for every $\varepsilon \in (0, 10^{-3}]$, so $\ell_1 \in \operatorname{int}(T_R)$. Since $T_L$ and $T_R$ are distinct non-degenerate closed triangles and vertex $\ell_1$ of $T_L$ lies strictly in the interior of $T_R$, their intersection $T_L \cap T_R$ contains an open disk sector around $\ell_1$ of strictly positive 2D area. Since $\Phi(\varepsilon) \le 130\,\varepsilon \to 0^+$ as $\varepsilon \to 0^+$, no threshold $\Phi_0 > 0$ suffices for the conjecture. $\square$

---

## 5. Independent Computational Verification

The standalone script [verify.py](verify.py) certifies every geometric, topological, combinatorial, and analytic step of Lemmas 1–3 and Theorem 4 using **100% exact arbitrary-precision integer arithmetic** (zero floating-point operations, zero `/` divisions, zero trigonometric calls):

1. **Planar manifold triangulation check** (`V=58, E=151, F=94, chi=1`, exact boundary 20-gon convexity and shoelace area match `2*Area = 26052`).
2. **Exact horizontal circle base, strict 3D convexity across all 131 interior edges** (`max fold_det = -12936 < 0`), and exact slope bound `||g_T||^2 <= 130^2`.
3. **Exact 2D and all-$\varepsilon \in (0, 10^{-3}]$ 3D strict acuteness** across all 282 triangle corners (`cos^2 > 1/81` in 2D and `10^6 C + a b > 0`).
4. **Literal Algorithm 1 execution & uniqueness check**: pairwise disjoint $F_0, \dots, F_3$, 38 boundary-rooted forest edges, forced $\deg_{\mathcal{F}}(p_0) = 1$ and $\deg_{\mathcal{F}}(p_1) = 2$, and connected dual spanning tree of all 94 triangles.
5. **Zero-trig fan-angle identities** ($\sum_{\text{Fan}_0} \theta(0) = 2\pi$ and $\sum_{\text{Fan}_1^+} \theta(0) = \frac{3\pi}{2}$).
6. **Exact rational Lemma 3 MVT derivative bounds** certifying $\frac{1}{2}\omega_0(\varepsilon) < 428.5\,\varepsilon^2 < 1318\,\varepsilon^2 < \delta_1(\varepsilon)$ uniformly for all $\varepsilon \in (0, 10^{-3}]$.
7. **Exact strict containment $\ell_1 \in \operatorname{int}(T_R)$** via $\theta_R(\varepsilon) > \frac{\pi}{4} > \frac{3}{4} > \delta_1(\varepsilon)$ and $\|\ell_1 - r_1\| < 1 < 10 < h_R(\varepsilon)$.

---

## References

- Anna Lubiw and Joseph O'Rourke, *Angle-monotone Paths in Non-obtuse Triangulations*, Proceedings of the 29th Canadian Conference on Computational Geometry (CCCG 2017), Ottawa, 2017 (`arXiv:1707.00219v1`).
- Joseph O'Rourke, *Edge-Unfolding Nearly Flat Convex Caps*, 34th International Symposium on Computational Geometry (SoCG 2018), LIPIcs vol. 99, 64:1–64:14, Schloss Dagstuhl, 2018 (`doi:10.4230/LIPIcs.SoCG.2018.64`, `arXiv:1707.01006`).

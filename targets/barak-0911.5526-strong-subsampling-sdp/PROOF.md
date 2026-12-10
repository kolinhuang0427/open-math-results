# Refutation of Strong Subsampling for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$ and a Sharp Density Dichotomy for Reasonable SDP Relaxations

**Target:** Boaz Barak, Moritz Hardt, Thomas Holenstein, and David Steurer, *"Subsampling Mathematical Relaxations and Average-case Complexity"*, *Proc. 22nd Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2011)*, pp. 512–531 (`DOI:10.1137/1.9781611973082.41`; full version `arXiv:0911.5526v2`, `propsdp.tex`, §1.2 L838–843 & §7 `Theorem \ref{thm:subsample-ug}` L2026–2038).

---

## 1. Exact Problem Statement and Summary of Results

In `[BHHS11]` (`propsdp.tex`, §1.2 *"Subsampling mathematical relaxations"*, L838–843), Barak, Hardt, Holenstein, and Steurer posed the following open problem:

> *"See Figure~\ref{fig:subsampling} for an overview of our positive and negative results on subsampling mathematical relaxations. As one can see, we cover most of the cases, with the most interesting (in our opinion) open question is whether strong semidefinite programs for unique CSPs such as $\mathrm{Max Cut}$ actually have **strong** subsampling, in the sense that the value of the program on a subsample approximates the value on the original instance with arbitrary accuracy. We suspect that the answer is 'no', though have no proof of that."*

Specifically, for a $\Delta$-regular Unique Game $\mathcal{G}$ on $n$ vertices over alphabet $[R]$ (in particular $\mathrm{Max Cut}$, where $R = 2$ and every edge constraint is the bit-flip permutation $a \mapsto 1 - a$), `[BHHS11]` (`Theorem \ref{thm:subsample-ug}`, L2026–2039) proved **weak subsampling** for every *reasonable* SDP relaxation $\mathrm{sdp}_{\mathcal{M}}$ (`Definition \ref{def:reasonable}`, L1971–2014): for $\delta = \Delta^{-1}\cdot \mathrm{poly}(1/\varepsilon)$ and a uniformly random induced sub-instance $\mathcal{G}[V_\delta]$ on $|V_\delta| = \delta n$ vertices,
$$\tfrac{1}{9}\,\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) - \varepsilon \;\le\; \mathbb{E}\bigl[\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[V_\delta])\bigr] \;\le\; \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) + \varepsilon$$
(in minimization form; equivalently, in maximization form for $\mathrm{Max Cut}$ with $\gamma = 1 - \Pi(G)$, $1 - \gamma - \varepsilon \le \mathbb{E}[\Pi(G[V_\delta])] \le 1 - \gamma/9 + \varepsilon$). The canonical strong SDP for $\mathrm{Max Cut}$ analyzed throughout `[BHHS11]` (§1.3 L865–873 and §5 L1564–1585, denoted $\mathrm{BasicSDP}_3$ / $\mathrm{sdp}_3$) is the Goemans–Williamson SDP `[GW95]` augmented with all $\ell_2^2$ triangle inequalities.

We resolve this open question in the **negative** for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$ (and hence for the general class of reasonable SDP relaxations in `[BHHS11]`, `Theorem \ref{thm:subsample-ug}`), confirming the authors' suspicion, and we establish a **sharp density dichotomy** separating sublinear density $\Delta = N/\omega(1)$ (where strong subsampling fails unconditionally for $\mathrm{sdp}_3$) from linear density $\Delta = \Theta(N)$ (where strong subsampling holds for *every* reasonable SDP relaxation, including all levels of the Lasserre hierarchy):

- **Theorem 1 (Unconditional Refutation of Strong Subsampling for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$):** On the explicit, finite, simple, vertex- and edge-transitive $\Delta_m$-regular Johnson graphs $G_m = J(15m, 6m, m)$ ($m \ge 1$), $\mathrm{opt}(G_m) = \mathrm{Las}_k(G_m) = \mathrm{sdp}_3(G_m) = \frac{2}{3}$ **exactly** for every $m \ge 1$ and every Lasserre level $k \ge 2$ (equivalently $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m) = \frac{1}{3}$ in the Unique Games minimization formulation). Yet for *any* sample size $M_m$ satisfying $2\,(n_m/\Delta_m) \le M_m \le (n_m/\Delta_m)^{21/20}$ (arbitrary constant expected degree $d = f(\varepsilon)$, and even polynomially growing degree $(n_m/\Delta_m)^{1/20}$), a uniformly random $M_m$-vertex or $\mathrm{Bernoulli}(M_m/n_m)$ induced subgraph $G_m[U]$ is nonempty and satisfies $\mathrm{sdp}_3(G_m[U]) \ge \frac{25}{36} = \frac{2}{3} + \frac{1}{36}$ (equivalently $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m[U]) \le \frac{11}{36} = \frac{11}{12}\,\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m)$) with probability $1 - e^{-\Omega(m)}$. Thus strong subsampling fails for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$, and the multiplicative factor $c$ in `[BHHS11]` `Theorem \ref{thm:subsample-ug}` cannot exceed $\frac{11}{12}$ for $\mathrm{sdp}_3$.
- **Corollary 1 (Failure at Every Sublinear Density $\Delta = N/\omega(1)$):** Taking balanced blow-ups $H_m = G_m^{(B_m)}$ preserves both $\mathrm{opt}(H_m) = \mathrm{sdp}_3(H_m) = \frac{2}{3}$ and the exact triple-violation bound (the $B_m^3$ factor cancels identically), refuting strong subsampling for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$ at every sublinear density $\Delta = N/g(N)$ with $g(N) \to \infty$ arbitrarily slowly.
- **Theorem 2 (Sharp Density Threshold: Positive Strong Subsampling at $\Delta = \alpha N$):** Conversely, for any fixed $\alpha \in (0,1]$, $\varepsilon > 0$, alphabet size $R \ge 2$, and *any* reasonable SDP relaxation $\mathrm{sdp}_{\mathcal{M}}$ (including $\mathrm{sdp}_3$ and $\mathrm{Las}_k$ for every $k \ge 1$), there exists $M_0 = \exp\bigl(O((R!)^3/(\alpha\varepsilon)^2)\bigr)$ (and $M_0 = \exp\bigl(O(1/(\alpha\varepsilon)^2)\bigr)$ for $\mathrm{Max Cut}$) such that for every $\Delta$-regular Unique Game $\mathcal{G}$ on $N \ge M \ge M_0$ vertices with $\Delta \ge \alpha N$, a uniformly random $M$-vertex induced sub-instance $\mathcal{G}[U]$ satisfies $\mathbb{E}\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[U]) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G})\bigr| \le \varepsilon$.

**Explicit Scope Boundary:** Theorem 1 refutes strong subsampling for $\mathrm{sdp}_3$ (Goemans–Williamson SDP augmented with all $\ell_2^2$ triangle inequalities, i.e., `[BHHS11]`'s $\mathrm{BasicSDP}_3$ / $\mathrm{sdp}_3$) and therefore rules out upgrading `[BHHS11]` `Theorem \ref{thm:subsample-ug}` to strong subsampling for general reasonable SDP relaxations on $\mathrm{Max Cut}$ and Unique Games. Whether strong subsampling also fails for higher constant-round Lasserre relaxations $\mathrm{Las}_k$ ($k \ge 2$, e.g. degree-$4$ Sum-of-Squares) on $\mathrm{Max Cut}$ remains **open**: since $\mathrm{opt}(G[U]) = \mathrm{opt}(G) \pm o(1)$ by `[ADKK03]` / `[BHHS11]`, refuting strong subsampling for $\mathrm{Las}_2$ on $\mathrm{Max Cut}$ at arbitrarily large expected degree $d$ would in particular yield a constant additive integrality gap for degree-$4$ Sum-of-Squares on $\mathrm{Max Cut}$ at arbitrarily large average degree (cf. `[MRX20]`).

**Key Attributions:** Johnson graphs $J(D, k, t)$ as extremal $\mathrm{Max Cut}$ SDP instances originate with Karloff `[Kar99]` (and spherical geometric graphs with Feige–Schechtman `[FS02]`, whose sphere-graph triangle-inequality analysis motivated `[BHHS11]`). Theorem 2 builds directly on Frieze–Kannan weak regularity `[FK99]`, matrix cut-norm subsampling of Alon–Fernandez de la Vega–Kannan–Karpinski `[ADKK03]` and Rudelson–Vershynin `[RV07]`, Grothendieck's inequality `[Gro53]` (as formulated for cut-norm via Alon–Naor `[AN06]` and `[BHHS11]` `Lemma \ref{lem:LipschitzSDP}`), and our blow-up invariance lemma for reasonable relaxations.

---

## 2. Formal Preliminaries and Exact Equivalence of Formulations

### 2.1 Graphs, Normalized Objectives, and Subsampling

Following `[BHHS11]` (`propsdp.tex`, §3 L1079–1104 and §5 L1564–1585):
- Let $G = (V, E)$ be a finite simple graph (no self-loops or parallel edges) with $|V| = n$ and $E \neq \emptyset$. For any cut $x \in \{-1, +1\}^V$, the normalized cut value is $\frac{1}{|E|} \sum_{\{u, v\} \in E} \frac{1 - x_u x_v}{2}$, and $\mathrm{opt}(G) := \max_{x \in \{-1, +1\}^V} \frac{1}{|E|} \sum_{\{u, v\} \in E} \frac{1 - x_u x_v}{2}$.
- The Goemans–Williamson SDP `[GW95]` augmented with all $\ell_2^2$ triangle inequalities (`propsdp.tex`, L1568–1585) is
  $$\mathrm{sdp}_3(G) := \max\left\{ \frac{1}{|E|} \sum_{\{u,v\} \in E} \frac{1 - X_{uv}}{2} \;\middle|\; X \in \mathcal{M}_{\triangle}(V) \right\},$$
  where $\mathcal{M}_{\triangle}(V)$ is the set of all real symmetric $V \times V$ matrices $X$ satisfying:
  1. $X \succeq 0$ and $X_{uu} = 1$ for all $u \in V$ (equivalently, $X_{uv} = \langle w_u, w_v \rangle$ for unit vectors $\{w_u\}_{u \in V}$ in a real Euclidean space);
  2. For all $u, v, z \in V$, all four $\ell_2^2$ triangle inequalities hold:
     $$X_{uv} + X_{vz} - X_{uz} \le 1, \quad X_{uv} - X_{vz} + X_{uz} \le 1, \quad -X_{uv} + X_{vz} + X_{uz} \le 1, \quad X_{uv} + X_{vz} + X_{uz} \ge -1.$$
  Note that $X_{uv} + X_{vz} - X_{uz} \le 1 \iff \|w_u - w_z\|^2 \le \|w_u - w_v\|^2 + \|w_v - w_z\|^2$, and $X_{uv} + X_{vz} + X_{uz} \ge -1 \iff \|w_u - w_z\|^2 \le \|w_u + w_v\|^2 + \|w_v + w_z\|^2$.
- For an integer $k \ge 1$, the $k$-round Lasserre / degree-$2k$ Sum-of-Squares relaxation `[Las01]` for $\mathrm{Max Cut}$, denoted $\mathrm{Las}_k(G)$, maximizes $\frac{1}{|E|}\sum_{\{u,v\} \in E} \frac{1 - \widetilde{\mathbb{E}}[x_u x_v]}{2}$ over all linear functionals $\widetilde{\mathbb{E}} : \mathbb{R}[x_V]_{\le 2k} \to \mathbb{R}$ satisfying $\widetilde{\mathbb{E}}[1] = 1$, $\widetilde{\mathbb{E}}[(x_u^2 - 1) q(x)] = 0$ for $\deg(q) \le 2k - 2$, and $\widetilde{\mathbb{E}}[p(x)^2] \ge 0$ for $\deg(p) \le k$. Note that for every $k \ge 2$,
  $$\mathrm{opt}(G) \le \mathrm{Las}_k(G) \le \mathrm{Las}_2(G) \le \mathrm{sdp}_3(G).$$
  Indeed, modulo the Boolean relations $x_u^2 = x_v^2 = x_z^2 = 1$, we have the exact degree-$4$ sum-of-squares identities
  $$1 + x_u x_v + x_v x_z + x_u x_z = \left(\frac{1 + x_u x_v + x_v x_z + x_u x_z}{2}\right)^2, \qquad 1 - x_u x_v - x_v x_z + x_u x_z = \left(\frac{1 - x_u x_v - x_v x_z + x_u x_z}{2}\right)^2$$
  (and similarly for the other two sign patterns), since $(x_u x_v)(x_v x_z) = x_u x_z$ modulo $x_v^2 = 1$. Thus every degree-$4$ pseudo-expectation automatically satisfies all four triangle inequalities on $X_{uv} = \widetilde{\mathbb{E}}[x_u x_v]$.
- If $U \subseteq V$ induces an empty edge set ($E(G[U]) = \emptyset$), we adopt the convention $\mathrm{sdp}_3(G[U]) = 0$ and $\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[U]) = 1$ (or any fixed value in $[0, 4]$) for every reasonable relaxation $\mathcal{M}$; in Theorem 1, $\Pr[E(G[U]) = \emptyset] = e^{-\Omega(m)}$, and in Theorem 2, $\{E(G[U]) = \emptyset\} \subseteq \mathcal{E}^c$ has probability $\le \varepsilon/32$, so the empty-graph convention is harmless throughout.

### 2.2 Reasonable SDP Relaxations for Unique Games and Exact Equivalence for $\mathrm{Max Cut}$

Following `[BHHS11]` (`propsdp.tex`, §3 L1138–1159 and §7 `Definition \ref{def:reasonable}` L1971–2014):
- A (weighted, normalized, loop-free) Unique Game $\mathcal{G} = (V, \{A^{(\pi)}\}_{\pi \in S_R})$ on finite vertex set $V$ ($|V| = N$) over alphabet $[R]$ is specified by nonnegative $N \times N$ matrices $A^{(\pi)}$ ($\pi \in S_R$) with zero diagonal ($A^{(\pi)}_{uu} = 0$), symmetry $(A^{(\pi)})^T = A^{(\pi^{-1})}$, and total weight $Z(\mathcal{G}) := \sum_{\pi \in S_R} \sum_{u,v \in V} A^{(\pi)}_{uv} > 0$. Setting $\bar{A}^{(\pi)} := A^{(\pi)} / Z(\mathcal{G})$ and $\bar{d}_u := \sum_{\pi \in S_R} \sum_{v \in V} \bar{A}^{(\pi)}_{uv}$, for an unweighted $\Delta$-regular Unique Game each undirected edge $\{u, v\}$ with constraint $\pi_{v \leftarrow u}$ contributes $1$ to $A^{(\pi_{v \leftarrow u})}_{uv}$ and $1$ to $A^{(\pi_{v \leftarrow u}^{-1})}_{vu}$, so $Z(\mathcal{G}) = N\Delta$, $\sum_{\pi \in S_R} A^{(\pi)}_{uv} \in \{0, 1\}$, and $\bar{d}_u = 1/N$.
- Define $\mathcal{M}_1(N, R) := \{X \in \mathbb{R}^{(V \times [R]) \times (V \times [R])} : X \succeq 0,\; \forall u \in V,\, a \in [R],\; X_{ua, ua} \le 1\}$. Writing $X_{ua, vb} = \langle u_a, v_b \rangle$ for vectors $u_a$ in a real Hilbert space, the Unique Games SDP objective (`propsdp.tex`, L1148 & L1989) is
  $$\mathrm{sdp}(\mathcal{G})[X] := \sum_{\pi \in S_R} \sum_{u, v \in V} \bar{A}^{(\pi)}_{uv}\,\frac{1}{R} \sum_{a \in [R]} \|u_a - v_{\pi(a)}\|^2.$$
- A **reasonable SDP relaxation** for Unique Games over alphabet $[R]$ is a family $\mathcal{M} = \{\mathcal{M}_N\}_{N \ge 1}$ of nonempty convex subsets $\mathcal{M}_N \subseteq \mathcal{M}_1(N, R)$ closed under all vertex-renaming/identification maps $F : [N'] \to [N]$ and all label permutations $\pi_1, \dots, \pi_{N'} \in S_R$: for every $X \in \mathcal{M}_N$,
  $$\bigl(X_{F(i)\pi_i(a),\, F(j)\pi_j(b)}\bigr)_{i,j \in [N'],\, a,b \in [R]} \;\in\; \mathcal{M}_{N'}.$$
  We set $\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) := \inf_{X \in \mathcal{M}_N} \mathrm{sdp}(\mathcal{G})[X]$. (Notice that `[BHHS11]` `Lemma \ref{lem:second-third-step-3}` already uses pullback closure across differing vertex sizes $F : V \to V_\delta$; all standard relaxations — including $\mathrm{BasicSDP}$, $\mathrm{sdp}_3$, and every Lasserre level $\mathrm{Las}_k$ — satisfy this uniform family property, as pullback of a degree-$2k$ pseudo-expectation along $y_i := x_{F(i)}$ preserves linearity, normalization, Booleanity, and positivity on squares.)

For $\mathrm{Max Cut}$ viewed as a Unique Game $\mathcal{G}$ on $G = (V, E)$ with $R = 2$ and flip constraints $\pi_{v \leftarrow u}(a) = 1 - a$ on every edge, let $\mathcal{M}_{\triangle}^{\mathrm{UG}}(V)$ be the set of matrices $X \in \mathcal{M}_1(N, 2)$ representing vectors $\{u_0, u_1\}_{u \in V}$ satisfying:
1. $\|u_0\|^2 + \|u_1\|^2 = 1$ and $\langle u_0, u_1 \rangle = 0$ for all $u \in V$;
2. $\ell_2^2$ triangle inequalities $\|u_a - z_c\|^2 \le \|u_a - v_b\|^2 + \|v_b - z_c\|^2$ for all $u, v, z \in V$ and $a, b, c \in \{0, 1\}$.

Let $\mathcal{M}_{\triangle,+}^{\mathrm{UG}}(V) \subseteq \mathcal{M}_{\triangle}^{\mathrm{UG}}(V)$ be the even tighter relaxation additionally imposing nonnegativity $\langle u_a, v_b \rangle \ge 0$, origin-included $\ell_2^2$ triangle inequalities ($\|u_a - v_b\|^2 \le \|u_a\|^2 + \|v_b\|^2$ and $\|u_a\|^2 \le \|v_b\|^2 + \|u_a - v_b\|^2$), and constant vector sum $u_0 + u_1 = v_0 + v_1$ for all $u, v \in V$. Let $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G})$ (resp. $\mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G})$) denote the corresponding minima.

**Lemma 2.1 (Equivalence of Max-Cut and Unique Games $\mathrm{sdp}_3$ and $\mathrm{Las}_k$ Formulations).**
*For every nonempty graph $G = (V, E)$ and its $\mathrm{Max Cut}$ Unique Game $\mathcal{G}$:*
1. *Both $\mathcal{M}_{\triangle}^{\mathrm{UG}}$ and $\mathcal{M}_{\triangle,+}^{\mathrm{UG}}$ are reasonable SDP relaxations in the sense of `[BHHS11]` `Definition \ref{def:reasonable}`.*
2. *The map $\{w_u\}_{u \in V} \mapsto \bigl(u_0 = \frac{e + w_u}{2},\, u_1 = \frac{e - w_u}{2}\bigr)$ (with unit $e \perp \mathrm{span}\{w_u\}$) sends every feasible solution of $\mathrm{sdp}_3(G)$ with objective $\tau$ to a feasible solution in $\mathcal{M}_{\triangle,+}^{\mathrm{UG}}(V)$ with Unique Games objective $1 - \tau$. Conversely, given any $\{u_0, u_1\}_{u \in V} \in \mathcal{M}_{\triangle,+}^{\mathrm{UG}}(V)$, setting $w_u := u_0 - u_1$ yields a feasible solution $W_{uv} = \langle w_u, w_v \rangle \in \mathcal{M}_{\triangle}(V)$ with $\mathrm{Max Cut}$ objective $1 - \mathrm{sdp}(\mathcal{G})[X]$. Consequently,*
   $$\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}) \;\le\; \mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}) \;=\; 1 - \mathrm{sdp}_3(G),$$
   *and identically $\mathrm{Las}_k^{\mathrm{UG}}(\mathcal{G}) = 1 - \mathrm{Las}_k(G)$ for every Lasserre level $k \ge 1$ via the linear variable bijection $x_{u,0} = \frac{1 + z_u}{2}$, $x_{u,1} = \frac{1 - z_u}{2}$.*
3. *For any triangle $(u, v, z)$ in $G$ and any feasible solution in $\mathcal{M}_{\triangle}^{\mathrm{UG}}(V)$,*
   $$\mathbb{E}_{a \in \{0,1\}}\|u_a - v_{1-a}\|^2 + \mathbb{E}_{a \in \{0,1\}}\|v_a - z_{1-a}\|^2 + \mathbb{E}_{a \in \{0,1\}}\|z_a - u_{1-a}\|^2 \;\ge\; 1.$$

*Proof.*
(1) All defining constraints are linear equations, linear inequalities, and PSD constraints on the Gram matrix $X$, so both sets are convex. Under any map $F : [N'] \to [N]$ and label permutations $\pi_i \in S_2$, the pullback Gram matrix corresponds to assigning vertex $i \in [N']$ the vector pair $(u'_{i,0}, u'_{i,1}) := (u_{F(i), \pi_i(0)}, u_{F(i), \pi_i(1)})$. Since every defining constraint is symmetric in the two labels $\{0, 1\}$ and holds for arbitrary (not necessarily distinct) vertex triples, pullback preserves membership in both $\mathcal{M}_{\triangle}^{\mathrm{UG}}$ and $\mathcal{M}_{\triangle,+}^{\mathrm{UG}}$.

(2) *Forward direction ($\mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}) \le 1 - \mathrm{sdp}_3(G)$):* For $u_0 = \frac{e + w_u}{2}$ and $u_1 = \frac{e - w_u}{2}$ with $e \perp w_u$ and $\|e\| = \|w_u\| = 1$:
- $\|u_0\|^2 = \|u_1\|^2 = \frac{1}{2}$, so $\|u_0\|^2 + \|u_1\|^2 = 1$;
- $\langle u_0, u_1 \rangle = \frac{1 - \|w_u\|^2}{4} = 0$, and $u_0 + u_1 = e$ for all $u \in V$;
- $\langle u_a, v_b \rangle = \frac{1 + (-1)^{a+b}\langle w_u, w_v \rangle}{4} \ge 0$ since $|\langle w_u, w_v \rangle| \le 1$;
- $\|u_a - v_b\|^2 = \frac{1}{4}\|(-1)^a w_u - (-1)^b w_v\|^2 = \frac{1 - (-1)^{a+b} X_{uv}}{2} \in [0, 1]$;
- The origin triangle inequalities hold since $\|u_a\|^2 = \|v_b\|^2 = \frac{1}{2}$ and $\|u_a - v_b\|^2 \in [0, 1]$;
- For all $u, v, z \in V$ and $a, b, c \in \{0, 1\}$, $\|u_a - z_c\|^2 \le \|u_a - v_b\|^2 + \|v_b - z_c\|^2$ is equivalent to
  $$(-1)^{a+b} X_{uv} + (-1)^{b+c} X_{vz} - (-1)^{a+c} X_{uz} \le 1,$$
  which as $(a+b, b+c) \bmod 2$ ranges over $\{0,1\}^2$ reproduces exactly the four inequalities defining $\mathcal{M}_{\triangle}(V)$;
- On every edge $\{u, v\} \in E$, $\mathbb{E}_{a \in \{0,1\}} \|u_a - v_{1-a}\|^2 = \frac{1 + X_{uv}}{2} = 1 - \frac{1 - X_{uv}}{2}$, so averaging over $E$ yields $1 - \tau$.

*Converse ($\mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}) \ge 1 - \mathrm{sdp}_3(G)$):* Given any $\{u_0, u_1\}_{u \in V} \in \mathcal{M}_{\triangle,+}^{\mathrm{UG}}(V)$, define $w_u := u_0 - u_1$ and $W_{uv} := \langle w_u, w_v \rangle$. Then $W \succeq 0$ and $\|w_u\|^2 = \|u_0\|^2 + \|u_1\|^2 - 2\langle u_0, u_1 \rangle = 1$. Since $u_0 + u_1 = v_0 + v_1 =: e$ is constant across all $u, v \in V$, we have $u_a = \frac{e + (-1)^a w_u}{2}$ and therefore $u_a - v_b = \frac{(-1)^a w_u - (-1)^b w_v}{2}$ (the vector $e$ cancels identically without assuming $e \perp w_u$), yielding $\|u_a - v_b\|^2 = \frac{1 - (-1)^{a+b} W_{uv}}{2}$. Hence the $\ell_2^2$ triangle inequalities $\|u_a - z_c\|^2 \le \|u_a - v_b\|^2 + \|v_b - z_c\|^2$ reproduce all four defining inequalities of $\mathcal{M}_{\triangle}(V)$ for $W$, and on every edge $\{u, v\} \in E$, $\mathbb{E}_{a \in \{0,1\}}\|u_a - v_{1-a}\|^2 = \frac{1 + W_{uv}}{2} = 1 - \frac{1 - W_{uv}}{2}$, giving $\mathrm{sdp}(\mathcal{G})[X] = 1 - \frac{1}{|E|}\sum_{\{u,v\} \in E}\frac{1 - W_{uv}}{2} \ge 1 - \mathrm{sdp}_3(G)$.

*Lasserre equivalence:* For any $k \ge 1$, the degree-$1$ algebra isomorphism $x_{u,0} = \frac{1 + z_u}{2}$, $x_{u,1} = \frac{1 - z_u}{2}$ identifies the Boolean ideal $\langle z_u^2 - 1 \rangle$ with the $2$-label indicator ideal $\langle x_{u,0}^2 - x_{u,0},\, x_{u,1}^2 - x_{u,1},\, x_{u,0} x_{u,1},\, x_{u,0} + x_{u,1} - 1 \rangle$, preserves polynomial degree and sums of squares, and maps $\frac{1}{2}\sum_{a \in \{0,1\}} (x_{u,a} - x_{v,1-a})^2 = \frac{1 + z_u z_v}{2} = 1 - \frac{1 - z_u z_v}{2}$ modulo the ideal, yielding $\mathrm{Las}_k^{\mathrm{UG}}(\mathcal{G}) = 1 - \mathrm{Las}_k(G)$ (with $\mathrm{Las}_k^{\mathrm{UG}}$ a reasonable SDP relaxation over $[2]$).

(3) Applying the $\ell_2^2$ triangle inequality twice to the 3-step paths $u_0 \to v_1 \to z_0 \to u_1$ and $u_1 \to v_0 \to z_1 \to u_0$ gives
$$\|u_0 - u_1\|^2 \le \|u_0 - v_1\|^2 + \|v_1 - z_0\|^2 + \|z_0 - u_1\|^2, \qquad \|u_1 - u_0\|^2 \le \|u_1 - v_0\|^2 + \|v_0 - z_1\|^2 + \|z_1 - u_0\|^2.$$
Since $\langle u_0, u_1 \rangle = 0$ and $\|u_0\|^2 + \|u_1\|^2 = 1$, we have $\|u_0 - u_1\|^2 = \|u_0\|^2 + \|u_1\|^2 = 1$. Averaging the two inequalities yields $\mathbb{E}_a \|u_a - v_{1-a}\|^2 + \mathbb{E}_a \|v_a - z_{1-a}\|^2 + \mathbb{E}_a \|z_a - u_{1-a}\|^2 \ge 1$. $\blacksquare$

---

## 3. Theorem 1: Unconditional Refutation of Strong Subsampling for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$

For every integer $m \ge 1$, define the graph $G_m := J(15m, 6m, m)$ as follows:
- **Vertex set:** $V_m := \binom{[15m]}{6m}$, the set of all $6m$-element subsets of $[15m] = \{1, 2, \dots, 15m\}$, of cardinality
  $$n_m := |V_m| = \binom{15m}{6m}.$$
- **Edge set:** $E_m := \bigl\{\{A, B\} \subseteq V_m : |A \cap B| = m\bigr\}$.

Since $|A \cap A| = 6m \neq m$, $G_m$ is simple (no self-loops or parallel edges). The symmetric group $S_{15m}$ acts transitively on $V_m$ and also transitively on ordered edges $(A, B)$ with $|A \cap B| = m$ (since the four Venn cells $A \cap B$, $A \setminus B$, $B \setminus A$, $[15m] \setminus (A \cup B)$ always have sizes $(m, 5m, 5m, 4m)$). Hence $G_m$ is vertex-transitive, edge-transitive, and **exactly $\Delta_m$-regular** with
$$\Delta_m = \binom{6m}{m}\binom{9m}{5m}.$$

**Theorem 1 (Main Refutation).**
*Let $G_m = J(15m, 6m, m)$ ($m \ge 1$) and let $\mathcal{G}_m$ be its $\mathrm{Max Cut}$ Unique Game instance.*
1. *(Exact full-graph value.) For every integer $m \ge 1$ and every Lasserre level $k \ge 2$,*
   $$\mathrm{opt}(G_m) \;=\; \mathrm{Las}_k(G_m) \;=\; \mathrm{sdp}_3(G_m) \;=\; \frac{2}{3}, \qquad \mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m) \;=\; \mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}_m) \;=\; \frac{1}{3}.$$
2. *(Subsample separation up to growing average degree $(n_m/\Delta_m)^{1/20}$.) For every integer $m \ge 11$, we have $2^{20} \le n_m/\Delta_m \le \Delta_m^{20}$ and $(n_m/\Delta_m)^{21/20} - 2\,(n_m/\Delta_m) > 1$, so the interval $\bigl[2\,(n_m/\Delta_m),\,(n_m/\Delta_m)^{21/20}\bigr]$ contains at least one integer and lies in $[2, n_m]$. Let $\{M_m\}_{m \ge 11}$ be any sequence of integers satisfying*
   $$2 \cdot \frac{n_m}{\Delta_m} \;\le\; M_m \;\le\; \left(\frac{n_m}{\Delta_m}\right)^{21/20}$$
   *(for instance $M_m = \lceil d \cdot n_m/\Delta_m \rceil$ for any constant $d \ge 2$ and $m$ large enough that $d + \Delta_m/n_m \le (n_m/\Delta_m)^{1/20}$, or $M_m = \lfloor (n_m/\Delta_m)^{1 + \eta} \rfloor$ for any $0 < \eta \le \frac{1}{20}$ and sufficiently large $m$). Let $U \subseteq V_m$ be chosen either uniformly at random among all subsets of size $M_m$ (without replacement), or by including each vertex independently with probability $\delta_m := M_m / n_m$. Then there exists an absolute constant $C > 0$ such that for every integer $m \ge 11$, with probability at least $1 - C m^{63/10} (3/4)^{m/20} - C m / 3^m = 1 - e^{-\Omega(m)}$, the induced subgraph $G_m[U]$ is nonempty and satisfies*
   $$\mathrm{sdp}_3(G_m[U]) \;\ge\; \frac{25}{36} \;=\; \frac{2}{3} + \frac{1}{36}, \qquad \mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m[U]) \;\le\; \mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}_m[U]) \;\le\; \frac{11}{36} \;=\; \frac{11}{12}\,\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m).$$
   *Consequently,*
   $$\liminf_{m \to \infty} \mathbb{E}\bigl[\mathrm{sdp}_3(G_m[U])\bigr] \;\ge\; \frac{25}{36} \;>\; \frac{2}{3} \;=\; \mathrm{sdp}_3(G_m), \qquad \limsup_{m \to \infty} \mathbb{E}\bigl[\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m[U])\bigr] \;\le\; \frac{11}{36} \;<\; \frac{1}{3} \;=\; \mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m).$$

In particular, strong subsampling fails unconditionally for $\mathrm{sdp}_3$ on $\mathrm{Max Cut}$ (for every sample-size multiplier $f(\varepsilon)$, and even up to expected degree $(n_m/\Delta_m)^{1/20} \to \infty$), and the multiplicative factor $\frac{1}{9}$ in `[BHHS11]` `Theorem \ref{thm:subsample-ug}` cannot be improved beyond $\frac{11}{12}$ for $\mathrm{sdp}_3$.

### 3.1 Proof of Part 1: Exact Full-Graph Value $\mathrm{opt}(G_m) = \mathrm{Las}_k(G_m) = \mathrm{sdp}_3(G_m) = \frac{2}{3}$

**Lower bound ($\mathrm{opt}(G_m) \ge \frac{2}{3}$):** For each coordinate $r \in [15m]$, consider the $1$-junta cut $S_r := \{A \in V_m : r \in A\}$. Because $S_{15m}$ acts transitively on $[15m]$ and preserves $E_m$, every $S_r$ cuts the exact same fraction $\mathrm{cut}(S_r) = \mathrm{cut}(S_1)$ of edges in $G_m$. For every edge $\{A, B\} \in E_m$, the number of coordinates $r \in [15m]$ separating $A$ from $B$ is $|A \triangle B| = |A| + |B| - 2|A \cap B| = 6m + 6m - 2m = 10m$. Averaging over $r \in [15m]$ yields
$$\mathrm{opt}(G_m) \;\ge\; \mathrm{cut}(S_1) \;=\; \frac{1}{15m}\sum_{r=1}^{15m} \mathrm{cut}(S_r) \;=\; \frac{1}{|E_m|}\sum_{\{A, B\} \in E_m} \frac{|A \triangle B|}{15m} \;=\; \frac{10m}{15m} \;=\; \frac{2}{3}.$$

**Upper bound ($\mathrm{sdp}_3(G_m) \le \frac{2}{3}$ and $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m) \ge \frac{1}{3}$):** Partition $[15m]$ into six pairwise disjoint blocks: $P_{AB}, P_{BC}, P_{CA}$ each of size $m$, and $P_A, P_B, P_C$ each of size $4m$ (total size $3m + 12m = 15m$). Define
$$A_0 := P_A \cup P_{AB} \cup P_{CA}, \qquad B_0 := P_B \cup P_{AB} \cup P_{BC}, \qquad C_0 := P_C \cup P_{BC} \cup P_{CA}.$$
Then $|A_0| = |B_0| = |C_0| = 6m$ and $|A_0 \cap B_0| = |B_0 \cap C_0| = |C_0 \cap A_0| = m$, so $(A_0, B_0, C_0)$ is a triangle in $G_m$.

Let $X \in \mathcal{M}_{\triangle}(V_m)$ be any feasible $\mathrm{sdp}_3(G_m)$ solution. For every permutation $\sigma \in S_{15m}$, the triple $(\sigma(A_0), \sigma(B_0), \sigma(C_0))$ is a triangle in $G_m$, and the triangle inequality gives
$$X_{\sigma(A_0), \sigma(B_0)} + X_{\sigma(B_0), \sigma(C_0)} + X_{\sigma(C_0), \sigma(A_0)} \;\ge\; -1.$$
Taking expectation over a uniformly random $\sigma \in S_{15m}$ and using the edge-transitivity of $S_{15m}$ on $E_m$, each of the three random edges $\{\sigma(A_0), \sigma(B_0)\}$, $\{\sigma(B_0), \sigma(C_0)\}$, $\{\sigma(C_0), \sigma(A_0)\}$ is uniformly distributed over $E_m$. Hence
$$3\,\mathbb{E}_{\{A, B\} \sim E_m}[X_{AB}] \;\ge\; -1 \;\implies\; \mathbb{E}_{\{A, B\} \sim E_m}\!\left[\frac{1 - X_{AB}}{2}\right] \;\le\; \frac{1 - (-1/3)}{2} \;=\; \frac{2}{3}.$$
Thus $\mathrm{sdp}_3(G_m) \le \frac{2}{3}$. Since $\frac{2}{3} \le \mathrm{opt}(G_m) \le \mathrm{Las}_k(G_m) \le \mathrm{sdp}_3(G_m) \le \frac{2}{3}$ for every $k \ge 2$, equality holds throughout.

For the Unique Games formulation $\mathcal{G}_m$, averaging Lemma 2.1(3) over the random triangle $(\sigma(A_0), \sigma(B_0), \sigma(C_0))$ for any feasible solution in $\mathcal{M}_{\triangle}^{\mathrm{UG}}(V_m)$ immediately gives $3\,\mathrm{sdp}(\mathcal{G}_m)[X] \ge 1$, i.e., $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m) \ge \frac{1}{3}$. Combining with Lemma 2.1(2) yields $\frac{1}{3} \le \mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m) \le \mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}_m) = 1 - \mathrm{sdp}_3(G_m) = \frac{1}{3}$. $\blacksquare$

### 3.2 Proof of Part 2: Primal Embedding, Deterministic 3-of-4 Triangle Identity, and Exact Generating-Polynomial Counting

#### Step 1: The Centered Unit-Vector Embedding and Exact Classification of Violated Triples

For each vertex $A \in V_m = \binom{[15m]}{6m}$, define the vector $v_A \in \mathbb{R}^{15m}$ coordinatewise by
$$(v_A)_r := \frac{\mathbf{1}_{r \in A} - \frac{2}{5}}{\sqrt{\frac{18}{5}\,m}} \qquad (r \in [15m]).$$
For any $A, B \in V_m$, since $|A| = |B| = 6m$, the inner product $X_{AB} := \langle v_A, v_B \rangle$ evaluates to
$$X_{AB} \;=\; \frac{1}{\frac{18}{5}\,m} \sum_{r=1}^{15m} \left(\mathbf{1}_{r \in A} - \frac{2}{5}\right)\left(\mathbf{1}_{r \in B} - \frac{2}{5}\right) \;=\; \frac{|A \cap B| - \frac{2}{5}(6m) - \frac{2}{5}(6m) + 15m \cdot \frac{4}{25}}{\frac{18}{5}\,m} \;=\; \frac{5|A \cap B| - 12m}{18m}.$$
In particular:
- **Unit norm:** For $A = B$, $|A \cap A| = 6m$, so $X_{AA} = \frac{30m - 12m}{18m} = 1$. The Gram matrix $X = (X_{AB})_{A,B \in V_m}$ is PSD with unit diagonal.
- **Constant edge cut value:** For every edge $\{A, B\} \in E_m$, $|A \cap B| = m$, so $X_{AB} = \frac{5m - 12m}{18m} = -\frac{7}{18}$, and the $\mathrm{Max Cut}$ contribution of **every single edge** is
  $$\frac{1 - X_{AB}}{2} \;=\; \frac{1 + 7/18}{2} \;=\; \frac{25}{36}.$$

**Lemma 3.1 (Deterministic 3-of-4 Triangle Inequalities and Exact 4th-Inequality Threshold).**
*For the Gram matrix $X_{AB} = \langle v_A, v_B \rangle$ on $V_m$:*
1. *For **every** triple $(A, B, C) \in V_m^3$, all three inequalities $X_{AB} + X_{BC} - X_{AC} \le 1$, $X_{AB} - X_{BC} + X_{AC} \le 1$, and $-X_{AB} + X_{BC} + X_{AC} \le 1$ hold deterministically.*
2. *A triple $(A, B, C) \in V_m^3$ violates the fourth triangle inequality $X_{AB} + X_{BC} + X_{CA} \ge -1$ if and only if*
   $$5\bigl(|A \cap B| + |B \cap C| + |C \cap A|\bigr) \;<\; 18m.$$
   *In particular, any violating triple $(A, B, C)$ consists of three pairwise distinct vertices.*

*Proof.*
(1) Substituting $X_{AB} = \frac{5|A \cap B| - 12m}{18m}$, the inequality $X_{AB} + X_{BC} - X_{AC} \le 1$ is equivalent to
$$\frac{5(|A \cap B| + |B \cap C| - |A \cap C|) - 12m}{18m} \le 1 \;\iff\; |A \cap B| + |B \cap C| - |A \cap C| \le 6m = |B|.$$
For every coordinate $r \in [15m]$, writing $a = \mathbf{1}_{r \in A}$, $b = \mathbf{1}_{r \in B}$, $c = \mathbf{1}_{r \in C} \in \{0, 1\}$, we have the exact algebraic identity
$$b - (ab + bc - ac) \;=\; b(1 - a)(1 - c) + ac(1 - b) \;\ge\; 0.$$
Summing over $r \in [15m]$ gives $|A \cap B| + |B \cap C| - |A \cap C| \le |B| = 6m$. The other two inequalities follow by permuting $(A, B, C)$.

(2) Substituting the formula for $X$, we have
$$X_{AB} + X_{BC} + X_{CA} < -1 \;\iff\; \frac{5(|A \cap B| + |B \cap C| + |C \cap A|) - 36m}{18m} < -1 \;\iff\; 5(|A \cap B| + |B \cap C| + |C \cap A|) < 18m.$$
If any two of $A, B, C$ coincide (say $A = B$), then $|A \cap B| = 6m$, so $5(|A \cap B| + |B \cap C| + |C \cap A|) \ge 30m > 18m$, hence no degenerate triple violates the inequality. $\blacksquare$

#### Step 2: Elementary Binomial Bounds and Exact Generating-Polynomial Count of Violated Triples

**Lemma 3.2 (Elementary Binomial Bounds).**
*For all integers $a, b \ge 1$,*
$$\frac{1}{a + b + 1} \cdot \frac{(a + b)^{a + b}}{a^a b^b} \;\le\; \binom{a + b}{a} \;\le\; \frac{(a + b)^{a + b}}{a^a b^b}.$$

*Proof.* Set $p := \frac{a}{a+b} \in (0, 1)$. By the binomial theorem, $\sum_{j=0}^{a+b} \binom{a+b}{j} p^j (1-p)^{a+b-j} = 1$. For $0 \le j < a + b$, the ratio of term $j + 1$ to term $j$ is $\frac{a+b-j}{j+1} \cdot \frac{a}{b}$, which is $\ge 1$ iff $j \le a - 1$ and $\le 1$ iff $j \ge a$. Hence the term at $j = a$ is the maximum among the $a + b + 1$ nonnegative terms summing to $1$, yielding $\frac{1}{a+b+1} \le \binom{a+b}{a} p^a (1-p)^b \le 1$. Dividing by $p^a (1-p)^b = \frac{a^a b^b}{(a+b)^{a+b}}$ gives both bounds. $\blacksquare$

Applying Lemma 3.2 to $n_m = \binom{15m}{6m}$ and $\Delta_m = \binom{6m}{m}\binom{9m}{5m}$ immediately gives, for every integer $m \ge 1$:
$$\frac{1}{(6m+1)(9m+1)}\left(\frac{3^{24}}{2^2 \cdot 5^{10}}\right)^m \;\le\; \Delta_m \;\le\; \left(\frac{3^{24}}{2^2 \cdot 5^{10}}\right)^m,$$
since $\frac{6^6 \cdot 9^9}{1^1 \cdot 5^5 \cdot 5^5 \cdot 4^4} = \frac{2^6 \cdot 3^6 \cdot 3^{18}}{5^{10} \cdot 2^8} = \frac{3^{24}}{2^2 \cdot 5^{10}}$, and similarly
$$\frac{1}{15m+1}\left(\frac{5^{25}}{2^4 \cdot 3^{33}}\right)^m \;\le\; \frac{n_m}{\Delta_m} \;\le\; (6m+1)(9m+1)\left(\frac{5^{25}}{2^4 \cdot 3^{33}}\right)^m,$$
since $\frac{15^{15}}{6^6 \cdot 9^9} \cdot \frac{2^2 \cdot 5^{10}}{3^{24}} = \frac{3^{15}\cdot 5^{15}\cdot 2^2\cdot 5^{10}}{2^6\cdot 3^6\cdot 3^{18}\cdot 3^{24}} = \frac{5^{25}}{2^4 \cdot 3^{33}}$. Notice the exact integer inequality
$$5^{25} \;=\; 298{,}023{,}223{,}876{,}953{,}125 \;>\; 266{,}834{,}907{,}194{,}665{,}104 \;=\; 3 \cdot 2^4 \cdot 3^{33},$$
which proves
$$\frac{n_m}{\Delta_m} \;\ge\; \frac{3^m}{15m + 1} \;\longrightarrow\; \infty \qquad \text{as } m \to \infty.$$

Now define the set of violating ordered triples
$$\mathcal{T}_m \;:=\; \bigl\{(A, B, C) \in V_m^3 : 5(|A \cap B| + |B \cap C| + |C \cap A|) < 18m\bigr\}.$$

**Lemma 3.3 (Exact Generating-Polynomial Upper Bound on $|\mathcal{T}_m|$).**
*For every integer $m \ge 1$,*
$$\left(\frac{|\mathcal{T}_m|}{\Delta_m^3}\right)^5 \;<\; (6m+1)^{15}(9m+1)^{15}\left(\frac{2^{108} \cdot 65^{150}}{3^{639}}\right)^m \;<\; (6m+1)^{15}(9m+1)^{15}\left(\frac{37}{100}\right)^m.$$

*Proof.* For any positive real numbers $u > 0$ and $v \in (0, 1)$, consider the generating sum over all ordered triples of subsets $(A, B, C)$ of $[15m]$:
$$\sum_{A, B, C \subseteq [15m]} u^{|A| + |B| + |C|} \, v^{|A \cap B| + |B \cap C| + |C \cap A|} \;=\; \prod_{r=1}^{15m} \left(\sum_{(a, b, c) \in \{0, 1\}^3} u^{a + b + c}\, v^{ab + bc + ca}\right) \;=\; \bigl(1 + 3u + 3u^2 v + u^3 v^3\bigr)^{15m}.$$
(Each of the $8$ patterns $(a, b, c) \in \{0, 1\}^3$ contributes $1$ for $(0,0,0)$, $u$ for each of the three weight-$1$ patterns, $u^2 v$ for each of the three weight-$2$ patterns, and $u^3 v^3$ for $(1,1,1)$.)

Choose the explicit rational point $u := 6$ and $v := \frac{1}{18} \in (0, 1)$. Then
$$1 + 3u + 3u^2 v + u^3 v^3 \;=\; 1 + 18 + 6 + \frac{1}{27} \;=\; \frac{676}{27} \;=\; \frac{26^2}{3^3}.$$
Every triple $(A, B, C) \in \mathcal{T}_m$ satisfies $|A| + |B| + |C| = 18m$ and $|A \cap B| + |B \cap C| + |C \cap A| < \frac{18}{5} m$; since $0 < v < 1$, we have $v^{|A \cap B| + |B \cap C| + |C \cap A|} > v^{18m/5}$. Because all terms of the generating sum are strictly positive, restricting to $\mathcal{T}_m$ yields
$$|\mathcal{T}_m| \cdot 6^{18m} \cdot \left(\frac{1}{18}\right)^{18m/5} \;<\; \left(\frac{26^2}{3^3}\right)^{15m}.$$
Raising both sides to the $5$-th power clears all fractional exponents and simplifies via $26 = 2 \cdot 13$, $18 = 2 \cdot 3^2$, $6 = 2 \cdot 3$:
$$|\mathcal{T}_m|^5 \;<\; \left(\frac{26^{150} \cdot 18^{18}}{3^{225} \cdot 6^{90}}\right)^m \;=\; \left(\frac{2^{150 + 18 - 90} \cdot 13^{150}}{3^{225 + 90 - 36}}\right)^m \;=\; \left(\frac{2^{78} \cdot 13^{150}}{3^{279}}\right)^m.$$
Dividing by the $15$-th power of our lower bound $\Delta_m \ge \frac{1}{(6m+1)(9m+1)}\left(\frac{3^{24}}{2^2 \cdot 5^{10}}\right)^m$ gives
$$\left(\frac{|\mathcal{T}_m|}{\Delta_m^3}\right)^5 \;<\; (6m+1)^{15}(9m+1)^{15}\left(\frac{2^{78} \cdot 13^{150}}{3^{279}} \cdot \frac{2^{30} \cdot 5^{150}}{3^{360}}\right)^m \;=\; (6m+1)^{15}(9m+1)^{15}\left(\frac{2^{108} \cdot 65^{150}}{3^{639}}\right)^m.$$
Finally, exact integer multiplication (verified in `verify.py`) confirms
$$100 \cdot 2^{108} \cdot 65^{150} \;<\; 37 \cdot 3^{639}$$
(their ratio is $\approx 0.369625 < 0.37$), completing the proof. $\blacksquare$

#### Step 3: Expected Violated Triples and Nonempty Edge Set under Both Sampling Models

Let $m \ge 11$ and let $M_m$ be any integer satisfying $2\,(n_m/\Delta_m) \le M_m \le (n_m/\Delta_m)^{21/20}$, and set $\delta_m := M_m / n_m$. To see that this interval contains an integer and satisfies $M_m \le n_m$ (so $\delta_m \le 1$) for all $m \ge 11$:
- For $11 \le m \le 17$, direct exact binomial evaluation (verified in `verify.py`) confirms $n_m/\Delta_m > 3.59 \times 10^6 > 2^{20}$, and for every $m \ge 18$ we have $n_m/\Delta_m \ge 3^m/(15m+1) \ge 3^{18}/271 > 1.42 \times 10^6 > 2^{20}$ (since $3^{18} = 387{,}420{,}489 > 271 \cdot 2^{20} = 284{,}164{,}096$ and $3^m/(15m+1)$ is strictly increasing for $m \ge 1$). Since $(1.42 \times 10^6)^{1/20} > 2.03$, the interval width satisfies $(n_m/\Delta_m)^{21/20} - 2(n_m/\Delta_m) > 0.03 \cdot (1.42 \times 10^6) > 10^4 > 1$, guaranteeing that $\bigl[2\,(n_m/\Delta_m),\,(n_m/\Delta_m)^{21/20}\bigr]$ contains an integer $M_m$ for every $m \ge 11$.
- Moreover, since $\frac{3^{24}}{2^2 \cdot 5^{10}} = \frac{282{,}429{,}536{,}481}{39{,}062{,}500} > 7230$ and $\frac{5^{25}}{2^4 \cdot 3^{33}} < 4$, for every $m \ge 1$ we have $(6m+1)(9m+1) \le 70 m^2$ and therefore $\Delta_m \ge \frac{7230^m}{70 m^2} > 100^m$ (as $7230 > 7000$ and $(7230/100)^m / m^2$ is strictly increasing for $m \ge 1$), whereas $n_m/\Delta_m \le 70 m^2 \cdot 4^m < 100^{20m} < \Delta_m^{20}$; thus $(n_m/\Delta_m)^{21/20} < n_m$ for every $m \ge 1$.

Let $U \subseteq V_m$ be sampled either:
- **(Model A — Fixed-size uniform subset):** uniformly among all subsets of $V_m$ of size $M_m$; or
- **(Model B — Independent Bernoulli($\delta_m$) subset):** each vertex of $V_m$ included independently with probability $\delta_m = M_m/n_m$.

**Bound on violated triples:** By Lemma 3.1(2), every triple in $\mathcal{T}_m$ consists of three pairwise distinct vertices, so there are $|\mathcal{T}_m|/6$ unordered violating triples in $V_m$. In Model B, each unordered triple lies in $U$ with probability $\delta_m^3 = (M_m/n_m)^3$. In Model A, each unordered triple lies in $U$ with probability $\frac{M_m(M_m-1)(M_m-2)}{n_m(n_m-1)(n_m-2)} \le \left(\frac{M_m}{n_m}\right)^3 = \delta_m^3$ (since $0 \le M_m \le n_m \implies \frac{M_m - j}{n_m - j} \le \frac{M_m}{n_m}$ for $j = 1, 2$). Letting $Z_{\mathrm{bad}}$ be the number of unordered violating triples contained in $U$, in **both** models:
$$\Pr[Z_{\mathrm{bad}} \ge 1] \;\le\; \mathbb{E}[Z_{\mathrm{bad}}] \;\le\; \frac{1}{6}\left(\frac{M_m}{n_m}\right)^3 |\mathcal{T}_m| \;=\; \frac{1}{6}\left(\frac{M_m \Delta_m}{n_m}\right)^3 \cdot \frac{|\mathcal{T}_m|}{\Delta_m^3}.$$
Since $M_m \le (n_m/\Delta_m)^{21/20}$, we have $(M_m \Delta_m / n_m)^3 \le (n_m/\Delta_m)^{3/20}$. Raising both sides to the $20$-th power and applying Lemma 3.3 and our upper bound on $n_m/\Delta_m$:
$$\bigl(\mathbb{E}[Z_{\mathrm{bad}}]\bigr)^{20} \;\le\; \left(\frac{n_m}{\Delta_m}\right)^3 \left(\frac{|\mathcal{T}_m|}{\Delta_m^3}\right)^{20} \;<\; (6m+1)^{63}(9m+1)^{63} \left[\left(\frac{2^{108}\cdot 65^{150}}{3^{639}}\right)^4 \cdot \left(\frac{5^{25}}{2^4 \cdot 3^{33}}\right)^3\right]^m.$$
The bracketed rational base simplifies identically to
$$\left(\frac{2^{108}\cdot 65^{150}}{3^{639}}\right)^4 \cdot \left(\frac{5^{25}}{2^4 \cdot 3^{33}}\right)^3 \;=\; \frac{2^{420} \cdot 5^{675} \cdot 13^{600}}{3^{2655}},$$
and exact integer arithmetic (verified in `verify.py`) confirms
$$4 \cdot 2^{420} \cdot 5^{675} \cdot 13^{600} \;<\; 3 \cdot 3^{2655}$$
(ratio $\approx 0.7022 < 3/4$). Taking $20$-th roots gives, for every $m \ge 11$,
$$\Pr[Z_{\mathrm{bad}} \ge 1] \;\le\; \mathbb{E}[Z_{\mathrm{bad}}] \;<\; (6m+1)^{63/20}(9m+1)^{63/20}\left(\frac{3}{4}\right)^{m/20} \;=\; O\!\left(m^{63/10}\left(\frac{3}{4}\right)^{m/20}\right) \;=\; e^{-\Omega(m)}.$$
(In the constant-degree case $M_m = \lceil d \cdot n_m/\Delta_m \rceil$, $M_m \Delta_m / n_m \le d + 1$, giving directly the even faster bound $\mathbb{E}[Z_{\mathrm{bad}}] \le \frac{(d+1)^3}{6}(6m+1)^3(9m+1)^3(37/100)^{m/5}$.)

**Bound on the empty-subgraph event $E(G_m[U]) = \emptyset$:** Let $Y := |E(G_m[U])| = \sum_{e \in E_m} \mathbf{1}_{e \subseteq U}$, and put $d_m := M_m \Delta_m / n_m \ge 2$.
- *In Model B ($\mathrm{Bernoulli}(\delta_m)$):* $\mathbb{E}[Y] = \delta_m^2 |E_m| = \frac{1}{2} \delta_m^2 n_m \Delta_m = \frac{1}{2} d_m^2 (n_m/\Delta_m)$. Disjoint edges are independent, and each edge shares an endpoint with $2(\Delta_m - 1)$ other edges, each pair contributing covariance $\delta_m^3 - \delta_m^4 \le \delta_m^3$. Hence
  $$\mathrm{Var}(Y) \;\le\; \mathbb{E}[Y] + 2|E_m|\Delta_m \delta_m^3 \;=\; \mathbb{E}[Y] + n_m \Delta_m^2 \delta_m^3 \;=\; \mathbb{E}[Y] + d_m^3 \frac{n_m}{\Delta_m}.$$
- *In Model A (uniform $M_m$-subset):* Since $M_m \ge 2(n_m/\Delta_m) \ge 2$, $\mathbb{E}[Y] = |E_m| \frac{M_m(M_m-1)}{n_m(n_m-1)} \ge \frac{1}{4}\delta_m^2 n_m \Delta_m = \frac{1}{4} d_m^2 (n_m/\Delta_m)$ (using $\frac{M_m-1}{M_m} \ge \frac{1}{2}$ and $\frac{n_m}{n_m-1} > 1$). For two disjoint edges $e, e'$, $\Pr[e, e' \subseteq U] = \frac{M_m(M_m-1)(M_m-2)(M_m-3)}{n_m(n_m-1)(n_m-2)(n_m-3)} \le \left(\frac{M_m(M_m-1)}{n_m(n_m-1)}\right)^2$ (negative correlation, since $\frac{M_m-2}{n_m-2} \le \frac{M_m}{n_m}$ and $\frac{M_m-3}{n_m-3} \le \frac{M_m-1}{n_m-1}$). For two adjacent edges $e \sim e'$, $\Pr[e, e' \subseteq U] = \frac{M_m(M_m-1)(M_m-2)}{n_m(n_m-1)(n_m-2)} \le \delta_m^3$. Hence again $\mathrm{Var}(Y) \le \mathbb{E}[Y] + d_m^3 (n_m/\Delta_m)$.

By Chebyshev's inequality, in **both** models (using $d_m \ge 2$ and $n_m/\Delta_m \ge 3^m/(15m+1)$):
$$\Pr[Y = 0] \;\le\; \frac{\mathrm{Var}(Y)}{(\mathbb{E}[Y])^2} \;\le\; \frac{4}{d_m^2 (n_m/\Delta_m)} + \frac{16}{d_m (n_m/\Delta_m)} \;\le\; \frac{9}{n_m/\Delta_m} \;\le\; \frac{9(15m + 1)}{3^m} \;=\; e^{-\Omega(m)}.$$

#### Step 4: Conclusion of Theorem 1

Let $\mathcal{G}_{\mathrm{good}} := \{Z_{\mathrm{bad}} = 0\} \cap \{Y \ge 1\}$. By the union bound, $\Pr[\mathcal{G}_{\mathrm{good}}] \ge 1 - e^{-\Omega(m)}$. On the event $\mathcal{G}_{\mathrm{good}}$:
1. $G_m[U]$ has at least one edge ($Y \ge 1$).
2. The principal submatrix $X|_U = (\langle v_A, v_B \rangle)_{A, B \in U}$ is PSD, has unit diagonal, satisfies all three difference triangle inequalities by Lemma 3.1(1), and satisfies the sum triangle inequality on every triple in $U^3$ because $Z_{\mathrm{bad}} = 0$. Hence $X|_U \in \mathcal{M}_{\triangle}(U)$.
3. Every single edge $\{A, B\} \in E(G_m[U])$ satisfies $\frac{1 - X_{AB}}{2} = \frac{25}{36}$, so the normalized objective value of $X|_U$ on $G_m[U]$ is **identically $\frac{25}{36}$** (independent of the edge count $Y$).

Therefore $\mathrm{sdp}_3(G_m[U]) \ge \frac{25}{36}$ on $\mathcal{G}_{\mathrm{good}}$, and by Lemma 2.1(2), $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m[U]) \le \mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}_m[U]) \le 1 - \frac{25}{36} = \frac{11}{36}$ on $\mathcal{G}_{\mathrm{good}}$. Taking expectations yields $\mathbb{E}[\mathrm{sdp}_3(G_m[U])] \ge \frac{25}{36}\Pr[\mathcal{G}_{\mathrm{good}}] = \frac{25}{36} - e^{-\Omega(m)}$ and $\mathbb{E}[\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{G}_m[U])] \le \frac{11}{36} + \Pr[\mathcal{G}_{\mathrm{good}}^c] = \frac{11}{36} + e^{-\Omega(m)}$. $\blacksquare$

---

## 4. Corollary 1: Refutation at Every Sublinear Density $\Delta = N / \omega(1)$

For any simple graph $G = (V, E)$ and integer $B \ge 1$, its **balanced $B$-blow-up** $G^{(B)}$ is the simple graph on vertex set $V \times [B]$ where $\{(u, a), (v, b)\}$ is an edge iff $\{u, v\} \in E$ (no edges inside twin classes $\{u\} \times [B]$). If $G$ is $\Delta$-regular on $n$ vertices, then $G^{(B)}$ is $(B\Delta)$-regular on $Bn$ vertices, preserving the ratio $(Bn)/(B\Delta) = n/\Delta$.

**Corollary 1 (Arbitrarily Slow Sublinear Density).**
*Let $g : \mathbb{N} \to \mathbb{R}_{>0}$ be any function with $\lim_{N \to \infty} g(N) = \infty$. Then there exists an infinite family of finite, simple, vertex- and edge-transitive $\Delta'_m$-regular graphs $\{H_m\}_{m \ge 11}$ on $N_m \to \infty$ vertices satisfying $\Delta'_m \ge N_m / g(N_m)$ such that:*
1. *$\mathrm{opt}(H_m) = \mathrm{Las}_k(H_m) = \mathrm{sdp}_3(H_m) = \frac{2}{3}$ exactly for every $m \ge 11$ and $k \ge 2$ ($\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{H}_m) = \frac{1}{3}$);*
2. *For any $M_m$ with $2(N_m/\Delta'_m) \le M_m \le (N_m/\Delta'_m)^{21/20}$, under either uniform $M_m$-subset or $\mathrm{Bernoulli}(M_m/N_m)$ subsampling, with probability $1 - e^{-\Omega(m)}$ the induced subgraph $H_m[U]$ is nonempty and satisfies $\mathrm{sdp}_3(H_m[U]) \ge \frac{25}{36}$ ($\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{H}_m[U]) \le \frac{11}{36}$).*

*Proof.* Since $g(N) \to \infty$, for each $m \ge 11$ we may choose an integer $B_m \ge 1$ large enough that $N_m := B_m n_m$ is strictly increasing and $g(N_m) \ge n_m / \Delta_m$. Set $H_m := G_m^{(B_m)}$ with $\Delta'_m := B_m \Delta_m$, so $N_m / \Delta'_m = n_m / \Delta_m \le g(N_m)$ and hence $\Delta'_m \ge N_m / g(N_m)$.

1. *Full-graph value:* The cut $\{(A, a) : 1 \in A\}$ cuts $\frac{2}{3}$ of all edges of $H_m$. Conversely, $H_m$ is edge-transitive under $S_{B_m} \wr S_{15m}$ and contains the lifted triangle $((A_0, 1), (B_0, 1), (C_0, 1))$, so the exact averaging proof of Section 3.1 gives $\mathrm{sdp}_3(H_m) \le \frac{2}{3}$ and $\mathrm{sdp}_3^{\mathrm{UG}}(\mathcal{H}_m) \ge \frac{1}{3}$.
2. *Subsample bound:* Assign each vertex $(A, a) \in V_m \times [B_m]$ the unit vector $v_A \in S^{15m-1}$ from Section 3.2. Every edge $\{(A, a), (B, b)\}$ of $H_m[U]$ has $|A \cap B| = m$ and thus cut value $\frac{25}{36}$. For any triple $((A_1, a_1), (A_2, a_2), (A_3, a_3)) \in (V_m \times [B_m])^3$, all three difference triangle inequalities hold deterministically by Lemma 3.1(1) (even if some $A_i = A_j$), and the fourth inequality fails iff $(A_1, A_2, A_3) \in \mathcal{T}_m$ (in which case $A_1, A_2, A_3$ are distinct, so the three vertices are distinct). Hence the number of violating ordered triples in $V(H_m)$ is **exactly** $B_m^3 |\mathcal{T}_m|$. Setting $\delta_m := M_m / N_m = M_m / (B_m n_m)$, in both sampling models the expected number of violating unordered triples in $U$ is at most
   $$\frac{1}{6}\,\delta_m^3 \cdot B_m^3 |\mathcal{T}_m| \;=\; \frac{1}{6}\left(\frac{M_m}{B_m n_m}\right)^3 B_m^3 |\mathcal{T}_m| \;=\; \frac{1}{6}\left(\frac{M_m}{n_m}\right)^3 |\mathcal{T}_m|,$$
   where $B_m^3$ **cancels identically**! Likewise, the Chebyshev bound for $Y = |E(H_m[U])|$ depends only on $d_m = M_m \Delta'_m / N_m$ and $N_m / \Delta'_m = n_m / \Delta_m$, giving $\Pr[Y = 0] \le 9(15m+1)/3^m$. Thus every bound of Theorem 1 transfers verbatim to $H_m$. $\blacksquare$

---

## 5. Theorem 2: Sharp Density Threshold — Positive Strong Subsampling in the Linearly Dense Regime $\Delta = \alpha N$

To show that the density threshold $\Delta = N / \omega(1)$ of Corollary 1 cannot be improved to linear density $\Delta = \Theta(N)$, we prove that strong subsampling **holds** for **every** reasonable SDP relaxation (including $\mathrm{sdp}_3$ and every Lasserre level $\mathrm{Las}_k$) on linearly dense regular Unique Games, with sample size depending only on $\alpha, \varepsilon, R$ (independent of $N$).

**Theorem 2 (Strong Subsampling for All Reasonable SDPs on Linearly Dense Unique Games).**
*Fix $\alpha \in (0, 1]$, $\varepsilon \in (0, 1)$, and alphabet size $R \ge 2$. Let $\mathcal{M} = \{\mathcal{M}_n\}_{n \ge 1}$ be **any** reasonable SDP relaxation for Unique Games over $[R]$ (Section 2.2; in particular $\mathrm{sdp}_3$, $\mathrm{sdp}_3^{\mathrm{UG}}$, and $\mathrm{Las}_k$ for every $k \ge 1$, via Lemma 2.1(2)). Then there exists $M_0 = M_0(\alpha, \varepsilon, R) = \exp\!\bigl(O((R!)^3/(\alpha\varepsilon)^2)\bigr)$ (and $M_0(\alpha, \varepsilon, 2) = \exp\!\bigl(O(1/(\alpha\varepsilon)^2)\bigr)$ for $\mathrm{Max Cut}$) such that for every $\Delta$-regular unweighted Unique Game $\mathcal{G}$ on $N$ vertices with $\Delta \ge \alpha N$ and every integer $M$ with $M_0 \le M \le N$, a uniformly random $M$-vertex induced sub-instance $\mathcal{G}[U]$ satisfies*
$$\mathbb{E}\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[U]) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G})\bigr| \;\le\; \varepsilon.$$

*(Remark: In `[BHHS11]` Footnote 3, `propsdp.tex` L793–795, the authors noted that their negative examples rule out constant-size subsampling even at $\Delta = \Omega(n)$; however, their negative constructions in §6 all have sublinear density — e.g. $\Delta = \Theta(n^{2/3})$ for non-unique $2$-CSPs and $D = o(n)$ for Sherali–Adams on $G_{n,p}$ so that $m = (n/D)^{1+\varepsilon} \to \infty$ — and Theorem 2 proves that for reasonable SDPs on Unique Games (unique $2$-CSPs) at $\Delta = \alpha N$, constant-size subsamples of size $M_0(\alpha, \varepsilon, R)$ do preserve the SDP value arbitrarily accurately. Whether $M_0$ can be reduced from exponential to $\mathrm{poly}(1/(\alpha\varepsilon))$ at $\Delta = \alpha N$ remains an interesting separate question.)*

We assemble Theorem 2 from four completely self-contained lemmas plus Rudelson–Vershynin's cut-norm submatrix theorem `[RV07]` and Grothendieck's inequality `[Gro53]`, `[AN06]`.

### 5.1 Four Structural Lemmas

Recall the cut norm $\|B\|_C := \max_{S, T \subseteq [N]} \bigl|\sum_{u \in S, v \in T} B_{uv}\bigr|$ and the $\infty \to 1$ norm $\|B\|_{\infty \to 1} := \max_{x, y \in \{-1, 1\}^N} |x^T B y|$ of a real $N \times N$ matrix $B$.

**Lemma 5.1 (Blow-Up Invariance of Reasonable SDPs).**
*Let $\mathcal{G} = (V, \{A^{(\pi)}\}_{\pi \in S_R})$ be any weighted, loop-free Unique Game on $|V| = N$ vertices (with $A^{(\pi)}_{uu} = 0$ and $Z(\mathcal{G}) > 0$), let $r \ge 1$ be an integer, and let $\mathcal{G}^{(r)}$ be its balanced $r$-blow-up on $V \times [r]$ with edge weight $A^{(\pi)}_{(u,a),(v,b)} := A^{(\pi)}_{uv}$ (still loop-free and with zero weight within twin classes $\{u\} \times [r]$ since $A^{(\pi)}_{uu} = 0$). Then for every reasonable SDP relaxation $\mathcal{M}$,*
$$\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}^{(r)}) \;=\; \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}).$$

*Proof.*
*($\le$):* Given any $X \in \mathcal{M}_N$, define $Y \in \mathcal{M}_{rN}$ by pulling back along the projection $F : V \times [r] \to V$, $F(u, a) = u$, with identity label permutations. Then $Y_{(u,a)c, (v,b)d} = X_{uc, vd}$. Since $Z(\mathcal{G}^{(r)}) = r^2 Z(\mathcal{G})$, each pair $(u, v)$ occurs $r^2$ times with identical contribution, so $\mathrm{sdp}(\mathcal{G}^{(r)})[Y] = \mathrm{sdp}(\mathcal{G})[X]$. Taking the infimum over $X \in \mathcal{M}_N$ gives $\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}^{(r)}) \le \mathrm{sdp}_{\mathcal{M}}(\mathcal{G})$.

*($\ge$):* Conversely, let $Y \in \mathcal{M}_{rN}$ be any feasible solution for $\mathcal{G}^{(r)}$. The finite group $\Gamma := (S_r)^N$ acts on $V \times [r]$ by permuting each twin block $\{u\} \times [r]$ independently via bijections $\sigma \in \Gamma$. Each $\sigma \in \Gamma$ is an automorphism of $\mathcal{G}^{(r)}$, so the pullback $Y^\sigma$ lies in $\mathcal{M}_{rN}$ and has $\mathrm{sdp}(\mathcal{G}^{(r)})[Y^\sigma] = \mathrm{sdp}(\mathcal{G}^{(r)})[Y]$. By convexity of $\mathcal{M}_{rN}$, the group average $\bar{Y} := \frac{1}{|\Gamma|} \sum_{\sigma \in \Gamma} Y^\sigma$ belongs to $\mathcal{M}_{rN}$ and satisfies $\mathrm{sdp}(\mathcal{G}^{(r)})[\bar{Y}] = \mathrm{sdp}(\mathcal{G}^{(r)})[Y]$. By transitivity of $S_r$ on each block and independence across blocks:
- for all $u \neq v \in V$, $a, b \in [r]$, and $c, d \in [R]$, $\bar{Y}_{(u,a)c, (v,b)d} = \bar{Y}_{(u,1)c, (v,1)d}$;
- for all $u \in V$, $a \in [r]$, and $c \in [R]$, $\bar{Y}_{(u,a)c, (u,a)c} = \bar{Y}_{(u,1)c, (u,1)c}$.

Now pull $\bar{Y}$ back along the inclusion $F : V \to V \times [r]$, $F(u) = (u, 1)$, obtaining $X \in \mathcal{M}_N$ with $X_{uc, vd} = \bar{Y}_{(u,1)c, (v,1)d}$. Because $\mathcal{G}$ is loop-free ($A^{(\pi)}_{uu} = 0$), the objective $\mathrm{sdp}(\mathcal{G}^{(r)})[\bar{Y}]$ depends *only* on diagonal entries $\bar{Y}_{(u,a)c, (u,a)c}$ and inter-block entries $\bar{Y}_{(u,a)c, (v,b)d}$ with $u \neq v$ — never on intra-block off-diagonal entries $(u, a) \neq (u, b)$. Hence $\mathrm{sdp}(\mathcal{G})[X] = \mathrm{sdp}(\mathcal{G}^{(r)})[\bar{Y}] = \mathrm{sdp}(\mathcal{G}^{(r)})[Y]$. Taking the infimum over $Y \in \mathcal{M}_{rN}$ gives $\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) \le \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}^{(r)})$. $\blacksquare$

**Lemma 5.2 (Grothendieck Lipschitz Continuity and Normalization Stability).**
*Let $\mathcal{G}_1 = (V, \{A_1^{(\pi)}\})$ and $\mathcal{G}_2 = (V, \{A_2^{(\pi)}\})$ be two loop-free weighted Unique Games on the same vertex set $V$ ($|V| = N$) with total weights $Z_1 = Z(\mathcal{G}_1) > 0$ and $Z_2 = Z(\mathcal{G}_2) > 0$, and normalized matrices $\bar{A}_s^{(\pi)} = A_s^{(\pi)} / Z_s$ ($s \in \{1, 2\}$). Then for any subset $\mathcal{M}_N \subseteq \mathcal{M}_1(N, R)$:*
$$\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_1) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_2)\bigr| \;\le\; 8(1 + K_G)\sum_{\pi \in S_R} \left\|\bar{A}_1^{(\pi)} - \bar{A}_2^{(\pi)}\right\|_C \;\le\; \frac{16(1 + K_G)}{Z_1} \sum_{\pi \in S_R} \left\|A_1^{(\pi)} - A_2^{(\pi)}\right\|_C,$$
*where $K_G < 1.8$ is the real Grothendieck constant `[Gro53]`.*

*Proof.* First, for any real matrix $B \in \mathbb{R}^{N \times N}$ and $x, y \in \{-1, 1\}^N$, writing $x = \mathbf{1}_{S_+} - \mathbf{1}_{S_-}$ and $y = \mathbf{1}_{T_+} - \mathbf{1}_{T_-}$ gives $|x^T B y| = |B(S_+, T_+) - B(S_+, T_-) - B(S_-, T_+) + B(S_-, T_-)| \le 4\|B\|_C$, so $\|B\|_{\infty \to 1} \le 4\|B\|_C$ (`[AN06]`, Lemma 2.1).

Now let $X \in \mathcal{M}_1(N, R)$ represent vectors $\{u_a\}$ with $\|u_a\| \le 1$. Expanding $\|u_a - v_{\pi(a)}\|^2 = X_{ua, ua} + X_{v\pi(a), v\pi(a)} - 2\langle u_a, v_{\pi(a)} \rangle$ and using $(\bar{A}_s^{(\pi)})^T = \bar{A}_s^{(\pi^{-1})}$ and bijectivity of $\pi$ on $[R]$ yields
$$\mathrm{sdp}(\mathcal{G}_s)[X] \;=\; 2\sum_{u \in V} \bar{d}_u^{(s)} \left(\frac{1}{R}\sum_{a \in [R]} X_{ua, ua}\right) - \frac{2}{R}\sum_{\pi \in S_R} \sum_{a \in [R]} \sum_{u, v \in V} (\bar{A}_s^{(\pi)})_{uv}\,\langle u_a, v_{\pi(a)} \rangle.$$
Put $\Delta^{(\pi)} := \bar{A}_1^{(\pi)} - \bar{A}_2^{(\pi)}$. For the degree term, since $0 \le \frac{1}{R}\sum_a X_{ua, ua} \le 1$,
$$2\sum_{u \in V} |\bar{d}_u^{(1)} - \bar{d}_u^{(2)}| \;\le\; 2\sum_{\pi \in S_R} \sum_{u \in V} \left|\sum_{v \in V} \Delta^{(\pi)}_{uv}\right| \;=\; 2\sum_{\pi \in S_R} \max_{x \in \{\pm 1\}^N} x^T \Delta^{(\pi)} \mathbf{1} \;\le\; 2\sum_{\pi \in S_R} \|\Delta^{(\pi)}\|_{\infty \to 1} \;\le\; 8\sum_{\pi \in S_R} \|\Delta^{(\pi)}\|_C.$$
For the off-diagonal term, for each fixed $\pi \in S_R$ and $a \in [R]$, the vectors $u_a$ and $v_{\pi(a)}$ lie in the unit ball, so Grothendieck's inequality `[Gro53]`, `[AN06]` gives
$$\left|\sum_{u, v \in V} \Delta^{(\pi)}_{uv}\,\langle u_a, v_{\pi(a)} \rangle\right| \;\le\; K_G \|\Delta^{(\pi)}\|_{\infty \to 1} \;\le\; 4 K_G \|\Delta^{(\pi)}\|_C.$$
Averaging over $a \in [R]$, multiplying by $2$, and summing over $\pi \in S_R$ yields $|\mathrm{sdp}(\mathcal{G}_1)[X] - \mathrm{sdp}(\mathcal{G}_2)[X]| \le 8(1 + K_G)\sum_{\pi \in S_R} \|\Delta^{(\pi)}\|_C$ uniformly over $X \in \mathcal{M}_1(N, R)$, which proves the first inequality.

For the second inequality (normalization stability), write $\frac{A_1^{(\pi)}}{Z_1} - \frac{A_2^{(\pi)}}{Z_2} = \frac{A_1^{(\pi)} - A_2^{(\pi)}}{Z_1} + A_2^{(\pi)}\bigl(\frac{1}{Z_1} - \frac{1}{Z_2}\bigr)$. Since $A_2^{(\pi)}$ is entrywise nonnegative, $\|A_2^{(\pi)}\|_C = \sum_{u,v} (A_2^{(\pi)})_{uv}$, so $\sum_{\pi \in S_R} \|A_2^{(\pi)}\|_C = Z_2$. Also $|Z_1 - Z_2| = \bigl|\sum_\pi \sum_{u,v} (A_1^{(\pi)} - A_2^{(\pi)})_{uv}\bigr| \le \sum_\pi \|A_1^{(\pi)} - A_2^{(\pi)}\|_C$. By the triangle inequality,
$$\sum_{\pi \in S_R} \left\|\frac{A_1^{(\pi)}}{Z_1} - \frac{A_2^{(\pi)}}{Z_2}\right\|_C \;\le\; \frac{1}{Z_1}\sum_{\pi \in S_R} \|A_1^{(\pi)} - A_2^{(\pi)}\|_C + \frac{|Z_1 - Z_2|}{Z_1}\sum_{\pi \in S_R}\frac{\|A_2^{(\pi)}\|_C}{Z_2} \;\le\; \frac{2}{Z_1}\sum_{\pi \in S_R} \|A_1^{(\pi)} - A_2^{(\pi)}\|_C. \quad \blacksquare$$

**Lemma 5.3 (Simultaneous Frieze–Kannan Weak Regularity `[FK99]`).**
*Let $A^{(1)}, \dots, A^{(r)} \in [0, 1]^{N \times N}$ be any $r$ matrices and let $\eta > 0$. Then there exists a partition $\mathcal{P} = (V_1, \dots, V_q)$ of $[N]$ into $q \le 4^{\lfloor r/\eta^2 \rfloor}$ nonempty parts such that the block-averaged matrices $(A^{(\ell)}_{\mathcal{P}})_{uv} := \frac{1}{|V_a|\,|V_b|}\sum_{x \in V_a, y \in V_b} A^{(\ell)}_{xy}$ ($u \in V_a, v \in V_b$) satisfy*
$$\bigl\|A^{(\ell)} - A^{(\ell)}_{\mathcal{P}}\bigr\|_C \;\le\; \eta N^2 \qquad \text{for every } \ell \in \{1, \dots, r\}.$$

*Proof.* Define the potential $\Phi(\mathcal{P}) := \sum_{\ell=1}^r \frac{1}{N^2}\|A^{(\ell)}_{\mathcal{P}}\|_F^2$. Since every entry of $A^{(\ell)}_{\mathcal{P}}$ lies in $[0, 1]$, $0 \le \Phi(\mathcal{P}) \le r$. Starting from the trivial $1$-part partition $\mathcal{P}_0 = \{[N]\}$, suppose at step $t$ there exist $\ell \in [r]$ and $S, T \subseteq [N]$ with $\bigl|\langle A^{(\ell)} - A^{(\ell)}_{\mathcal{P}_t}, \mathbf{1}_{S \times T} \rangle\bigr| > \eta N^2$. Let $\mathcal{P}_{t+1}$ be the common refinement of $\mathcal{P}_t$ with $\{S, S^c\}$ and $\{T, T^c\}$ (dropping any empty parts), so $|\mathcal{P}_{t+1}| \le 4|\mathcal{P}_t|$. Because $A^{(j)}_{\mathcal{P}_{t+1}}$ is the orthogonal projection of $A^{(j)}$ onto the subspace of $\mathcal{P}_{t+1} \times \mathcal{P}_{t+1}$-constant matrices, which contains the $\mathcal{P}_t \times \mathcal{P}_t$-constant matrices, Pythagoras gives $\|A^{(j)}_{\mathcal{P}_{t+1}}\|_F^2 = \|A^{(j)}_{\mathcal{P}_t}\|_F^2 + \|A^{(j)}_{\mathcal{P}_{t+1}} - A^{(j)}_{\mathcal{P}_t}\|_F^2 \ge \|A^{(j)}_{\mathcal{P}_t}\|_F^2$ for all $j \in [r]$. Moreover, $\mathbf{1}_{S \times T}$ is $\mathcal{P}_{t+1} \times \mathcal{P}_{t+1}$-constant, so $\langle A^{(\ell)} - A^{(\ell)}_{\mathcal{P}_{t+1}}, \mathbf{1}_{S \times T} \rangle = 0$; by Cauchy–Schwarz,
$$\eta N^2 \;<\; \bigl|\langle A^{(\ell)}_{\mathcal{P}_{t+1}} - A^{(\ell)}_{\mathcal{P}_t}, \mathbf{1}_{S \times T} \rangle\bigr| \;\le\; \|A^{(\ell)}_{\mathcal{P}_{t+1}} - A^{(\ell)}_{\mathcal{P}_t}\|_F \cdot \sqrt{|S|\,|T|} \;\le\; \|A^{(\ell)}_{\mathcal{P}_{t+1}} - A^{(\ell)}_{\mathcal{P}_t}\|_F \cdot N.$$
Thus $\Phi(\mathcal{P}_{t+1}) - \Phi(\mathcal{P}_t) > \eta^2$. Since $\Phi \in [0, r]$, the iteration terminates in at most $\lfloor r/\eta^2 \rfloor$ steps with $q \le 4^{\lfloor r/\eta^2 \rfloor}$ parts. $\blacksquare$

**Lemma 5.4 (Fixed-Size Cut-Norm Subsampling via `[RV07]`).**
*There is an absolute constant $C_0 > 0$ such that for every real $N \times N$ matrix $B$ with zero diagonal and $\|B\|_\infty \le 1$, and every integer $1 \le M \le N$, a uniformly random $M$-element subset $U \in \binom{[N]}{M}$ satisfies*
$$\mathbb{E}\bigl[\|B[U]\|_C\bigr] \;\le\; C_0\left(\frac{M^2}{N^2}\,\|B\|_C + M^{3/2}\right).$$

*Proof.* Let $Q \subseteq [N]$ include each coordinate independently with probability $p := M/N$. By Rudelson–Vershynin (`[RV07]`, Theorem 1.5; cf. `[ADKK03]`), since $B$ has zero diagonal and $\|B\|_\infty \le 1$ (hence column-sum norms $\|B\|_{\mathrm{Col}} \le N^{3/2}$ and $\|B^T\|_{\mathrm{Col}} \le N^{3/2}$), there is an absolute constant $C_{\mathrm{RV}} > 0$ such that
$$\mathbb{E}\bigl[\|B[Q]\|_C\bigr] \;\le\; C_{\mathrm{RV}}\!\left(p^2 \|B\|_C + 2 p^{3/2} N^{3/2}\right) \;=\; C_{\mathrm{RV}}\!\left(\frac{M^2}{N^2}\|B\|_C + 2 M^{3/2}\right).$$
Couple $U$ and $Q$ by drawing a uniformly random permutation $\tau \in S_N$ and an independent $K \sim \mathrm{Bin}(N, M/N)$, and setting $U := \{\tau(1), \dots, \tau(M)\}$ and $Q := \{\tau(1), \dots, \tau(K)\}$. Putting $A_- := U \cap Q$ and $A_+ := U \cup Q$, the symmetric difference $(A_+ \times A_+) \setminus (A_- \times A_-)$ has size $|A_+|^2 - |A_-|^2 = |K - M|(K + M) \le |K - M|(2M + |K - M|)$. Since $\|B\|_\infty \le 1$, we have $\bigl|\|B[U]\|_C - \|B[Q]\|_C\bigr| \le 2M|K - M| + (K - M)^2$. Since $\mathrm{Var}(K) = M(1 - M/N) \le M$ and $\mathbb{E}|K - M| \le \sqrt{M}$, taking expectations yields
$$\mathbb{E}\bigl|\|B[U]\|_C - \|B[Q]\|_C\bigr| \;\le\; 2 M^{3/2} + M \;\le\; 3 M^{3/2},$$
giving the lemma with $C_0 := 2 C_{\mathrm{RV}} + 3$. $\blacksquare$

### 5.2 Proof of Theorem 2

Let $\mathcal{G} = (V, \{A^{(\pi)}\}_{\pi \in S_R})$ be a $\Delta$-regular unweighted Unique Game on $N$ vertices with $\Delta \ge \alpha N$, so $Z(\mathcal{G}) = N\Delta \ge \alpha N^2$ and $\sum_{\pi \in S_R} A^{(\pi)}_{uv} \in \{0, 1\}$ for all $u, v$. Let $r$ denote the number of distinct permutations $\pi \in S_R$ appearing in $\mathcal{G}$ (so $r \le R!$, and for $\mathrm{Max Cut}$, $r = 1$). Let $C_1 := 16(1 + K_G)$ (from Lemma 5.2) and $C_0$ be the constant of Lemma 5.4. Set
$$\eta \;:=\; \frac{\alpha \varepsilon}{64\, C_1 (C_0 + 1)\, r}, \qquad q_{\max} \;:=\; 4^{\lfloor r/\eta^2 \rfloor}.$$
Notice $q_{\max} = \exp\bigl(O(r^3 / (\alpha\varepsilon)^2)\bigr)$ (hence $\exp\bigl(O(1/(\alpha\varepsilon)^2)\bigr)$ for $\mathrm{Max Cut}$ where $r = 1$, and $\exp\bigl(O((R!)^3 / (\alpha\varepsilon)^2)\bigr)$ for general Unique Games). Choose
$$M_0 \;:=\; \max\!\left\{\left\lceil \frac{64\, C_1^2\, q_{\max}}{\alpha^2 \varepsilon^2} \right\rceil,\; \left\lceil \frac{16384\, C_1^2 C_0^2\, r^2}{\alpha^2 \varepsilon^2} \right\rceil,\; \left\lceil \frac{10000}{\alpha \varepsilon} \right\rceil\right\} \;=\; \exp\!\left(O\!\left(\frac{r^3}{\alpha^2 \varepsilon^2}\right)\right),$$
and let $N \ge M \ge M_0$.

**Step 1 (Approximating $\mathcal{G}$ by its Weak-Regularity Model $\mathcal{G}_{\mathcal{P}}$):**
Apply Lemma 5.3 with parameter $\eta$ to the $r$ matrices $\{A^{(\pi)}\}$ (only the $r$ active permutations; inactive ones remain identically zero) to obtain a partition $\mathcal{P} = (V_1, \dots, V_q)$ with $q \le q_{\max}$ parts and $\|A^{(\pi)} - A^{(\pi)}_{\mathcal{P}}\|_C \le \eta N^2$. Define the loop-free weighted Unique Game $\mathcal{G}_{\mathcal{P}} = (V, \{\widetilde{A}^{(\pi)}_{\mathcal{P}}\})$ by zeroing out the diagonal of $A^{(\pi)}_{\mathcal{P}}$: $(\widetilde{A}^{(\pi)}_{\mathcal{P}})_{uv} := (A^{(\pi)}_{\mathcal{P}})_{uv}$ for $u \neq v$ and $0$ for $u = v$. Note $(\widetilde{A}^{(\pi)}_{\mathcal{P}})^T = \widetilde{A}^{(\pi^{-1})}_{\mathcal{P}}$. Put $B^{(\pi)} := A^{(\pi)} - \widetilde{A}^{(\pi)}_{\mathcal{P}}$ (which has zero diagonal and $\|B^{(\pi)}\|_\infty \le 1$). Since $0 \le (A^{(\pi)}_{\mathcal{P}})_{uu} \le 1$, zeroing the diagonal changes the cut norm by at most $N$, so $\|B^{(\pi)}\|_C \le \eta N^2 + N$. Moreover, since $\sum_{\pi} A^{(\pi)}_{xy} \le 1$ for all $x, y$, we have $\sum_\pi (A^{(\pi)}_{\mathcal{P}})_{uu} \le 1$ for every $u \in V$, hence $Z(\mathcal{G}_{\mathcal{P}}) \ge Z(\mathcal{G}) - N \ge \alpha N^2 - N \ge \frac{1}{2}\alpha N^2 > 0$ (as $N \ge M_0 > 2/\alpha$). By Lemma 5.2 (with $Z_1 = Z(\mathcal{G}) \ge \alpha N^2$),
$$\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}})\bigr| \;\le\; \frac{C_1}{\alpha N^2}\sum_{\pi} \|B^{(\pi)}\|_C \;\le\; \frac{C_1\, r}{\alpha}\left(\eta + \frac{1}{N}\right) \;\le\; \frac{\varepsilon}{16}.$$

**Step 2 (Concentration of Subsample Edge Mass and Cut-Norm Error on $U$):**
Let $U \in \binom{[N]}{M}$ be uniformly random. By Lemma 5.4 applied to each active matrix $B^{(\pi)}$:
$$\mathbb{E}\!\left[\sum_{\pi} \|B^{(\pi)}[U]\|_C\right] \;\le\; C_0\, r\left(\left(\eta + \frac{1}{N}\right) M^2 + M^{3/2}\right) \;\le\; \frac{\alpha \varepsilon}{32\, C_1}\, M^2$$
(since $C_0 r \eta \le \frac{\alpha \varepsilon}{64 C_1}$ and $C_0 r (\frac{1}{N} + \frac{1}{\sqrt{M}}) \le \frac{2 C_0 r}{\sqrt{M_0}} \le \frac{\alpha \varepsilon}{64 C_1}$).

Next, let $Z_U := Z(\mathcal{G}[U]) = 2|E(G[U])|$. Since $G$ is $\Delta$-regular with $\Delta \ge \alpha N$ and $M \ge 4$, we have $\mathbb{E}[Z_U] = \frac{M(M-1)}{N-1}\Delta \ge \frac{3}{4}\alpha M^2$. By the exact negative-correlation variance bound from Section 3.2 (Model A), $\mathrm{Var}(|E(G[U])|) \le \mathbb{E}[|E(G[U])|] + \frac{M^3 \Delta^2}{N^2}$, whence
$$\frac{\mathrm{Var}(Z_U)}{(\mathbb{E}[Z_U])^2} \;=\; \frac{\mathrm{Var}(|E(G[U])|)}{(\mathbb{E}[|E(G[U])|])^2} \;\le\; \frac{4}{\alpha M^2} + \frac{16}{M} \;\le\; \frac{20}{M}$$
(using $M \ge 1/\alpha$). Consider the good event
$$\mathcal{E} \;:=\; \left\{Z_U \ge \frac{1}{2}\alpha M^2\right\} \;\cap\; \left\{\sum_{\pi} \|B^{(\pi)}[U]\|_C \le \frac{1}{4}\alpha M^2\right\}.$$
By Chebyshev's inequality (since $\mathbb{E}[Z_U] - \frac{1}{2}\alpha M^2 \ge \frac{1}{3}\mathbb{E}[Z_U]$) and Markov's inequality,
$$\Pr[\mathcal{E}^c] \;\le\; 9 \cdot \frac{20}{M} + \frac{4}{\alpha M^2} \cdot \frac{\alpha \varepsilon}{32\, C_1} M^2 \;=\; \frac{180}{M} + \frac{\varepsilon}{8\, C_1} \;\le\; \frac{\varepsilon}{32}$$
(since $M \ge M_0 \ge \frac{10000}{\varepsilon}$ and $C_1 \ge 16$). On the event $\mathcal{E}$, we have both $Z(\mathcal{G}[U]) \ge \frac{1}{2}\alpha M^2 > 0$ and $Z(\mathcal{G}_{\mathcal{P}}[U]) \ge Z(\mathcal{G}[U]) - \sum_\pi \|B^{(\pi)}[U]\|_C \ge \frac{1}{4}\alpha M^2 > 0$. Applying Lemma 5.2 on $\mathcal{E}$ (with $Z_1 = Z(\mathcal{G}[U]) \ge \frac{1}{2}\alpha M^2$) yields
$$\mathbb{E}\!\left[\mathbf{1}_{\mathcal{E}}\,\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[U]) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}[U])\bigr|\right] \;\le\; \frac{2 C_1}{\alpha M^2}\,\mathbb{E}\!\left[\sum_\pi \|B^{(\pi)}[U]\|_C\right] \;\le\; \frac{\varepsilon}{16}.$$

**Step 3 (Comparing $\mathcal{G}_{\mathcal{P}}$ and $\mathcal{G}_{\mathcal{P}}[U]$ via Common Balanced Blow-Up):**
Set $L := MN$, and consider the balanced blow-ups $\widetilde{\mathcal{G}}_1 := \mathcal{G}_{\mathcal{P}}^{(M)}$ and $\widetilde{\mathcal{G}}_2 := (\mathcal{G}_{\mathcal{P}}[U])^{(N)}$ (defined on $\mathcal{E}$, where $Z(\mathcal{G}_{\mathcal{P}}[U]) > 0$). Both $\widetilde{\mathcal{G}}_1$ and $\widetilde{\mathcal{G}}_2$ are loop-free weighted Unique Games on $L$ vertices, and by Lemma 5.1,
$$\mathrm{sdp}_{\mathcal{M}}(\widetilde{\mathcal{G}}_1) \;=\; \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}), \qquad \mathrm{sdp}_{\mathcal{M}}(\widetilde{\mathcal{G}}_2) \;=\; \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}[U]).$$
Let $w_a := |V_a|/N$ and $\hat{w}_a := |U \cap V_a|/M$ ($a \in [q]$). Identify the vertex sets of $\widetilde{\mathcal{G}}_1$ and $\widetilde{\mathcal{G}}_2$ with $[L]$ by matching $\min(M|V_a|, N|U \cap V_a|)$ vertices from part $a$ of $\widetilde{\mathcal{G}}_1$ to part $a$ of $\widetilde{\mathcal{G}}_2$ for each $a \in [q]$, and matching the remaining unmatched vertices arbitrarily. The set $S_{\mathrm{bad}} \subseteq [L]$ of vertices whose part labels disagree has size
$$|S_{\mathrm{bad}}| \;=\; \frac{1}{2}\sum_{a=1}^q \bigl|M|V_a| - N|U \cap V_a|\bigr| \;=\; \frac{L}{2}\sum_{a=1}^q |w_a - \hat{w}_a|.$$
Let $W_1^{(\pi)}$ and $W_2^{(\pi)}$ be the unnormalized weight matrices of $\widetilde{\mathcal{G}}_1$ and $\widetilde{\mathcal{G}}_2$ under this identification. For any $(x, y) \in [L] \times [L]$, $(W_1^{(\pi)})_{xy}$ and $(W_2^{(\pi)})_{xy}$ can differ only if:
- (i) $x \in S_{\mathrm{bad}}$ or $y \in S_{\mathrm{bad}}$ (at most $2L|S_{\mathrm{bad}}| = L^2 \sum_{a=1}^q |w_a - \hat{w}_a|$ pairs), where $\sum_\pi |(W_1^{(\pi)})_{xy} - (W_2^{(\pi)})_{xy}| \le \sum_\pi (W_1^{(\pi)})_{xy} + \sum_\pi (W_2^{(\pi)})_{xy} \le 2$;
- (ii) $x, y$ are twins of the same vertex $u \in V$ in $\widetilde{\mathcal{G}}_1$ (exactly $N M^2 = L^2/N$ pairs), where $\sum_\pi |(W_1^{(\pi)})_{xy} - (W_2^{(\pi)})_{xy}| \le 1$;
- (iii) $x, y$ are twins of the same vertex $u \in U$ in $\widetilde{\mathcal{G}}_2$ (exactly $M N^2 = L^2/M$ pairs), where $\sum_\pi |(W_1^{(\pi)})_{xy} - (W_2^{(\pi)})_{xy}| \le 1$.

Summing over all $(x, y) \in [L]^2$ bounds the cut norms by the $\ell_1$ norm:
$$\sum_{\pi \in S_R} \left\|W_1^{(\pi)} - W_2^{(\pi)}\right\|_C \;\le\; L^2\!\left(2\sum_{a=1}^q |w_a - \hat{w}_a| + \frac{1}{N} + \frac{1}{M}\right) \;\le\; 2 L^2\!\left(\sum_{a=1}^q |w_a - \hat{w}_a| + \frac{1}{M}\right).$$
Since $Z(\widetilde{\mathcal{G}}_1) = M^2 Z(\mathcal{G}_{\mathcal{P}}) \ge \frac{1}{2}\alpha L^2$, Lemma 5.2 yields on the event $\mathcal{E}$:
$$\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}[U])\bigr| \;\le\; \frac{4 C_1}{\alpha}\!\left(\sum_{a=1}^q |w_a - \hat{w}_a| + \frac{1}{M}\right).$$
For each $a \in [q]$, $|U \cap V_a|$ is hypergeometric with mean $M w_a$ and variance $M w_a (1 - w_a)\frac{N - M}{N - 1} \le M w_a$, so by Jensen's inequality and Cauchy–Schwarz,
$$\mathbb{E}\!\left[\sum_{a=1}^q |w_a - \hat{w}_a|\right] \;\le\; \sum_{a=1}^q \sqrt{\frac{w_a}{M}} \;\le\; \sqrt{\frac{q}{M}} \;\le\; \sqrt{\frac{q_{\max}}{M_0}} \;\le\; \frac{\alpha \varepsilon}{8\, C_1}.$$
Hence (using $\frac{4 C_1}{\alpha M_0} \le \frac{\varepsilon}{16}$)
$$\mathbb{E}\!\left[\mathbf{1}_{\mathcal{E}}\,\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G}_{\mathcal{P}}[U])\bigr|\right] \;\le\; \frac{\varepsilon}{2} + \frac{\varepsilon}{16}.$$

**Step 4 (Combining All Terms):**
For any $X \in \mathcal{M}_1$, $\|u_a - v_{\pi(a)}\|^2 \le 2(\|u_a\|^2 + \|v_{\pi(a)}\|^2) \le 4$, so every $\mathrm{sdp}_{\mathcal{M}}$ value lies in $[0, 4]$ and $|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[U]) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G})| \le 4$ always. Combining Steps 1, 2, and 3 by the triangle inequality gives
$$\mathbb{E}\bigl|\mathrm{sdp}_{\mathcal{M}}(\mathcal{G}[U]) - \mathrm{sdp}_{\mathcal{M}}(\mathcal{G})\bigr| \;\le\; 4\Pr[\mathcal{E}^c] + \frac{\varepsilon}{16} + \frac{\varepsilon}{16} + \frac{\varepsilon}{2} + \frac{\varepsilon}{16} \;\le\; \frac{\varepsilon}{8} + \frac{11\varepsilon}{16} \;=\; \frac{13\varepsilon}{16} \;<\; \varepsilon. \qquad \blacksquare$$

---

## 6. Exact Verification

The companion verification script `verify.py` (pure Python standard library, exact `int` and `Fraction` arithmetic only, zero floating-point operations, passing `.venv/bin/python -B -W error -u`) independently verifies:
1. Concrete parameters, explicit triangle $(A_0, B_0, C_0)$, exact $1$-junta cut fraction $\frac{2}{3}$, centered Gram matrix values $-\frac{7}{18}$ / $\frac{25}{36}$, and the Unique Games $2$-vector lift $\mathcal{M}_{\triangle,+}^{\mathrm{UG}}$ on $G_1 = J(15, 6, 1)$ (plus concrete finite graph checks);
2. Exhaustive verification on $\{0, 1\}^3$ of the $3$-of-$4$ triangle identity $b - (ab + bc - ac) = b(1-a)(1-c) + ac(1-b) \ge 0$, exact equivalence of the $4$-th triangle violation with $5(|A\cap B|+|B\cap C|+|C\cap A|) < 18m$, and exhaustive verification on $\{-1, +1\}^3$ of the degree-$4$ SoS identity confirming $\mathrm{Las}_2 \le \mathrm{sdp}_3$;
3. Exact multinomial enumeration of $|\mathcal{T}_m|$ for $m = 1, \dots, 6$, verifying $|\mathcal{T}_m|^5 < (2^{78}\cdot 13^{150}/3^{279})^m$, Lemma 3.3's exact $R_5$ and $(37/100)^m$ bounds, and strict decay along both parity subsequences;
4. Exact rational evaluation $(1 + 3u + 3u^2 v + u^3 v^3)|_{(6, 1/18)} = \frac{676}{27} = \frac{26^2}{3^3}$ and all three exact integer inequalities $100 \cdot 2^{108}\cdot 65^{150} < 37 \cdot 3^{639}$, $5^{25} > 3 \cdot 2^4 \cdot 3^{33}$, and $4 \cdot 2^{420}\cdot 5^{675}\cdot 13^{600} < 3 \cdot 3^{2655}$, plus direct checks of Lemma 3.2 for $m = 1, \dots, 10$;
5. Exact blow-up invariance on concrete graphs ($C_3, K_4$ with $r = 2, 3$), exact $B_m^3$ cancellation in Corollary 1, and exact algebraic verification of the Theorem 2 cut-norm / normalization-stability / Pythagorean projection identities;
6. Strict self-AST purity audit confirming zero `float`, zero `complex`, zero `ast.Div`, zero negative exponents, and zero `random`.

---

## References

- `[ADKK03]` N. Alon, W. Fernandez de la Vega, R. Kannan, and M. Karpinski, *"Random Sampling and Approximation of MAX-CSPs"*, *J. Comput. System Sci.* **67**(2):212–243, 2003. `DOI:10.1016/S0022-0000(03)00008-4`.
- `[AN06]` N. Alon and A. Naor, *"Approximating the Cut-Norm via Grothendieck's Inequality"*, *SIAM J. Comput.* **35**(4):787–803, 2006. `DOI:10.1137/S0097539704441629`.
- `[BHHS11]` B. Barak, M. Hardt, T. Holenstein, and D. Steurer, *"Subsampling Mathematical Relaxations and Average-case Complexity"*, in *Proc. 22nd Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2011)*, SIAM, 2011, pp. 512–531. `DOI:10.1137/1.9781611973082.41` (full version `arXiv:0911.5526v2`).
- `[FK99]` A. Frieze and R. Kannan, *"Quick Approximation to Matrices and Applications"*, *Combinatorica* **19**(2):175–220, 1999. `DOI:10.1007/s004930050052`.
- `[FS02]` U. Feige and G. Schechtman, *"On the Optimality of the Random Hyperplane Rounding Technique for MAX CUT"*, *Random Structures & Algorithms* **20**(3):403–440, 2002. `DOI:10.1002/rsa.10036`.
- `[Gro53]` A. Grothendieck, *"Résumé de la théorie métrique des produits tensoriels topologiques"*, *Bol. Soc. Mat. São Paulo* **8**:1–79, 1953.
- `[GW95]` M. X. Goemans and D. P. Williamson, *"Improved Approximation Algorithms for Maximum Cut and Satisfiability Problems Using Semidefinite Programming"*, *J. ACM* **42**(6):1115–1145, 1995. `DOI:10.1145/227683.227684`.
- `[Kar99]` H. Karloff, *"How Good is the Goemans–Williamson MAX CUT Algorithm?"*, *SIAM J. Comput.* **29**(1):336–350, 1999. `DOI:10.1137/S0097539797321481`.
- `[Las01]` J. B. Lasserre, *"Global Optimization with Polynomials and the Problem of Moments"*, *SIAM J. Optim.* **11**(3):796–817, 2001. `DOI:10.1137/S1052623400366802`.
- `[MRX20]` S. Mohanty, P. Raghavendra, and J. Xu, *"Lifting Sum-of-Squares Lower Bounds: Degree-2 to Degree-4"*, `arXiv:1911.01411`, 2019 (*STOC 2020*).
- `[Rag08]` P. Raghavendra, *"Optimal Algorithms and Inapproximability Results for Every CSP?"*, in *Proc. 40th Annual ACM Symposium on Theory of Computing (STOC 2008)*, ACM, 2008, pp. 245–254. `DOI:10.1145/1374376.1374414`.
- `[RV07]` M. Rudelson and R. Vershynin, *"Sampling from Large Matrices: An Approach through Geometric Functional Analysis"*, *J. ACM* **54**(4), Article 21, 2007. `DOI:10.1145/1255443.1255449` (`arXiv:math/0503442`).

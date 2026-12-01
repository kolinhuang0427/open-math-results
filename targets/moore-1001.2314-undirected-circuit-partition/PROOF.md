# Proof: Computational Complexity of the Undirected Circuit Partition Polynomial $j_{\mathrm{undirected}}(G; z)$

We settle the open problem stated in Moore and Russell (`arXiv:1001.2314v1`, `nump-complete-integrals.tex`, Section 4, line 319) by characterizing the fixed-point computational complexity of $j_{\mathrm{undirected}}(G; z)$ (and hence of the real spherical and Gaussian inner-product expectations $q(G; k)$ in `Theorem \ref{thm:q-j-real}` and `Eq. \ref{eq:q-j-real-gaussian}`). Throughout, graphs may be multigraphs with self-loops, and our hardness reductions output **connected strictly simple $4$-regular graphs** (no self-loops, no multiple edges).

---

## 1. Preliminaries

Let $G = (V, E)$ be an undirected graph in which every vertex $v \in V$ has even degree $d_v \ge 2$. Each edge $e \in E$ has two distinct half-edges (stubs) $e^+, e^-$ incident to its endpoints (even if $e$ is a self-loop at $v$, it contributes two distinct stubs at $v$). Let $M_s$ denote the set of $(2s-1)!!$ pairings (perfect matchings) of $2s$ elements. A *circuit partition* $\mu = (\mu_v)_{v \in V}$ chooses a local pairing $\mu_v \in M_{d_v/2}$ of the $d_v$ stubs incident to $v$ for each $v \in V$. Together with the edge matching $\{ \{e^+, e^-\} : e \in E \}$, the involution $\mu$ decomposes the $2|E|$ stubs into $c(\mu)$ disjoint alternating cycles. Defining $r_t(G) = |\{ \mu \in \prod_{v \in V} M_{d_v/2} : c(\mu) = t \}|$, the undirected circuit partition polynomial is
$$j_{\mathrm{undirected}}(G; z) = \sum_{t=1}^{|E|} r_t(G)\, z^t = \sum_{\mu \in \prod_{v \in V} M_{d_v/2}} z^{c(\mu)}.$$

For an Eulerian digraph $\vec{D} = (V, A)$ with $\mathrm{deg}_{\mathrm{in}}(v) = \mathrm{deg}_{\mathrm{out}}(v) = 2$ at every $v \in V$, each vertex has two directed pairings (matching each incoming arc to one outgoing arc), and $j(\vec{D}; z) = \sum_{\vec{\mu}} z^{c(\vec{\mu})}$ is the directed cycle partition polynomial (`arXiv:1001.2314v1`, Section 2, `L105-109`).

---

## 2. $4$-Terminal Gadgets and Elimination of Forbidden Pairings

Consider an undirected graph gadget $H$ with $4$ labeled external stubs $\{0, 1, 2, 3\}$ (where every internal vertex has degree $4$). There are $3$ ways in which a local pairing choice inside $H$ can connect the $4$ external stubs into $2$ pairs:
- $C = \{(0, 2), (1, 3)\}$ (*forbidden / crossing pairing*),
- $T_1 = \{(0, 1), (2, 3)\}$ (*first directed pairing*),
- $T_2 = \{(0, 3), (2, 1)\}$ (*second directed pairing*).

For $P \in \{C, T_1, T_2\}$, define the gadget weight
$$W_P(H; z) = \sum_{\substack{\mu \text{ on } V(H) \\ \text{inducing } P}} z^{\mathrm{cyc}_{\mathrm{int}}(\mu)},$$
where $\mathrm{cyc}_{\mathrm{int}}(\mu)$ is the number of closed cycles strictly inside $H$ (disjoint from the two paths connecting the $4$ external stubs).

### Lemma 1 (The $r$-Rung Digon Chain $D_r$)
For $r \ge 1$, let $D_r$ be the $4$-terminal multigraph on vertices $w_1, \dots, w_r$ where for each $j \in \{1, \dots, r-1\}$ there are $2$ parallel edges between $w_j$ and $w_{j+1}$, vertex $w_1$ holds external stubs $\{0, 2\}$, and vertex $w_r$ holds external stubs $\{1, 3\}$ (every $w_j$ has degree $4$). Then for all $r \ge 1$ and all $z \in \mathbb{C}$:
$$W_{T_1}(D_r; z) = W_{T_2}(D_r; z) = 2^{r-1}, \qquad W_C(D_r; z) = C_r(z),$$
where $C_1(z) = 1$, $C_{r+1}(z) = (z+2) C_r(z) + 2^r$, and for $z \neq 0$,
$$C_r(z) = \frac{(z+2)^r - 2^r}{z}, \qquad \alpha_r(z) := \frac{W_C(D_r; z)}{2^{r-1}} = \frac{2}{z}\left(\left(1 + \frac{z}{2}\right)^r - 1\right).$$

*Proof.* We induct on $r \ge 1$. For $r = 1$, $D_1$ is a single degree-$4$ vertex with no internal edges, so each of the $3$ pairings $C, T_1, T_2$ occurs once with $0$ internal cycles: $W_{T_1} = W_{T_2} = C_1(z) = 1 = 2^0$.

For $r \ge 1$, obtain $D_{r+1}$ by joining the right external stubs $(a, b)$ of $D_r$ to two stubs $(0', 2')$ of a new degree-$4$ vertex $w_{r+1}$ whose remaining two stubs are the new right external stubs $(1, 3)$. Inspect the $3$ local pairings at $w_{r+1}$:
1. Pairing $(0', 2')(1, 3)$ closes $(a, b)$ internally and pairs $(1, 3)$ externally. If $D_r$ induced $C = (0, 2)(a, b)$, closing $(a, b)$ creates one internal cycle (factor $z$) and leaves $(0, 2)(1, 3)$ (type $C$); if $D_r$ induced $T_1 = (0, a)(2, b)$ or $T_2 = (0, b)(2, a)$, closing $(a, b)$ joins $0$ to $2$ (type $C$, factor $1$). Thus this choice contributes $z W_C(D_r) + W_{T_1}(D_r) + W_{T_2}(D_r) = z C_r(z) + 2^r$ to $W_C(D_{r+1})$ and $0$ to $W_{T_1}, W_{T_2}$.
2. Pairing $(0', 1)(2', 3)$ extends $a \to 1, b \to 3$, preserving each external type $(C \mapsto C, T_1 \mapsto T_1, T_2 \mapsto T_2)$ with factor $1$.
3. Pairing $(0', 3)(2', 1)$ extends $a \to 3, b \to 1$, preserving $C \mapsto C$ and swapping $T_1 \leftrightarrow T_2$ with factor $1$.

Summing the three cases yields $W_{T_1}(D_{r+1}) = W_{T_2}(D_{r+1}) = 2^{r-1} + 2^{r-1} = 2^r$ and
$$C_{r+1}(z) = (z C_r(z) + 2^r) + C_r(z) + C_r(z) = (z+2) C_r(z) + 2^r.$$
Multiplying by $z$ gives $z C_{r+1}(z) + 2^{r+1} = (z+2)(z C_r(z) + 2^r)$, which solves by induction from $z C_1(z) + 2 = z + 2$ to $z C_r(z) = (z+2)^r - 2^r$. $\square$

### Lemma 2 (Simplicity Conversion via $2$-Terminal Edge Gadgets)
Let $E_2$ be an undirected graph with two labeled external stubs $\{a, b\}$ attached to distinct vertices, every vertex having degree $4$ (including stubs). If $G'$ is formed by replacing any edge $e$ of an even-degree graph $G$ with a copy of $E_2$ (joining $e$'s endpoints to $a, b$), then
$$j_{\mathrm{undirected}}(G'; z) = W_{E_2}(z) \cdot j_{\mathrm{undirected}}(G; z),$$
where $W_{E_2}(z)$ is the single-pair weight polynomial of $E_2$. In particular:
- $E_2^{(1)} = K_5 - (0, 1)$ ($5$ vertices, external stubs at $0$ and $1$) satisfies $W_{E_2^{(1)}}(z) = j_{\mathrm{undirected}}(K_5; z)/z = 3(z+2)(5z+22)$.
- $E_2^{(2)} = \mathrm{Oct} - (0, 2)$ ($6$ vertices, external stubs at $0$ and $2$, where $\mathrm{Oct} = K_{2,2,2}$) satisfies $W_{E_2^{(2)}}(z) = j_{\mathrm{undirected}}(\mathrm{Oct}; z)/z = (z+2)(2z^2 + 55z + 186)$.

The only common root of $W_{E_2^{(1)}}(z)$ and $W_{E_2^{(2)}}(z)$ is $z = -2$.

*Proof.* Every local pairing choice inside $E_2$ pairs $a$ to $b$ along a single path plus $\mathrm{cyc}_{\mathrm{int}}$ closed internal cycles, so $E_2$ acts identically to a single edge $e$ scaled by the scalar $W_{E_2}(z)$. Closing $(a, b)$ into edge $e$ turns the $(a, b)$-path into one cycle, giving $z \cdot W_{H - e}(z) = j_{\mathrm{undirected}}(H; z)$ for $H \in \{K_5, \mathrm{Oct}\}$ (`K_5` and `Oct` evaluated explicitly: $\gcd(5z+22, 2z^2+55z+186) = 1$ since $2(-22/5)^2 + 55(-22/5) + 186 = -432/25 \neq 0$). $\square$

### Lemma 3 (Interpolation-Free Simple $4$-Regular Gadget at $z = -4$)
Let $T^{\mathrm{simple}}$ be the $8$-vertex strictly simple $4$-terminal graph on vertices $\{u, v, w\} \cup \{k_0, \dots, k_4\}$, where $\{u, v, w\}$ forms a triangle, $\{k_0, \dots, k_4\}$ forms $K_5 - (k_0, k_1)$, vertex $w$ is joined to $k_0$ and $k_1$, vertex $u$ holds external stubs $\{0, 2\}$, and vertex $v$ holds external stubs $\{1, 3\}$ (every vertex has degree $4$, with no self-loops and no parallel edges). Then:
$$W_C(T^{\mathrm{simple}}; z) = 3(z+2)^2 (z+4)(5z+22), \qquad W_{T_1}(T^{\mathrm{simple}}; z) = W_{T_2}(T^{\mathrm{simple}}; z) = 6(z+2)^2 (5z+22).$$
In particular, at $z = -4$, $W_C(T^{\mathrm{simple}}; -4) = 0$ and $W_{T_1}(T^{\mathrm{simple}}; -4) = W_{T_2}(T^{\mathrm{simple}}; -4) = 48 \neq 0$.

*Proof.* By Lemma 2, replacing the self-loop $\{s_1, s_2\}$ at $w$ in the $3$-vertex triangle-with-self-loop $T^\triangle$ on $\{u, v, w\}$ with the $2$-terminal gadget $E_2^{(1)} = K_5 - (k_0, k_1)$ multiplies every pairing polynomial by the scalar $W_{E_2^{(1)}}(z) = 3(z+2)(5z+22)$. It therefore suffices to compute $(W_C, W_{T_1}, W_{T_2})$ for $T^\triangle$.

At vertex $w$ (stubs $\{uw, vw, s_1, s_2\}$), the pairing $(uw, vw)(s_1, s_2)$ connects $uw$ to $vw$ while closing the self-loop $s_1$–$s_2$ as a separate cycle (factor $z$), whereas the two cross-pairings $(uw, s_1)(vw, s_2)$ and $(uw, s_2)(vw, s_1)$ thread the self-loop directly into the $uw$–$vw$ path (factor $1 + 1 = 2$ without creating an extra cycle). Thus, whether $uw$–$vw$ is closed into a cycle at $(u, v)$ (contributing $z^2 + 2z = z(z+2)$) or remains an open path between $u$ and $v$ (contributing $z + 2$), vertex $w$ behaves identically to a simple $uw$–$vw$ edge scaled by $(z+2)$.

Now list the $3$ pairings at $u$ ($P_C = (0, 2)(uv, uw)$, $P_+ = (0, uv)(2, uw)$, $P_- = (0, uw)(2, uv)$) and the $3$ pairings at $v$ ($Q_C = (1, 3)(uv, vw)$, $Q_+ = (1, uv)(3, vw)$, $Q_- = (1, vw)(3, uv)$):
- $(P_C, Q_C)$ connects $(0, 2)(1, 3)$ ($C$) and closes the triangle $uv$–$vw$–$uw$ into $1$ cycle, contributing $z(z+2)$ to $W_C(T^\triangle; z)$.
- $(P_C, Q_\pm)$ and $(P_\pm, Q_C)$ connect $(0, 2)(1, 3)$ ($C$) with $0$ closed cycles, contributing $4(z+2)$ to $W_C(T^\triangle; z)$.
- $(P_+, Q_+)$ and $(P_-, Q_-)$ connect $(0, 1)(2, 3)$ ($T_1$) with $0$ cycles, contributing $2(z+2)$ to $W_{T_1}(T^\triangle; z)$.
- $(P_+, Q_-)$ and $(P_-, Q_+)$ connect $(0, 3)(2, 1)$ ($T_2$) with $0$ cycles, contributing $2(z+2)$ to $W_{T_2}(T^\triangle; z)$.

Hence $W_C(T^\triangle; z) = (z+2)(z+4)$ and $W_{T_1}(T^\triangle; z) = W_{T_2}(T^\triangle; z) = 2(z+2)$. Multiplying by $W_{E_2^{(1)}}(z) = 3(z+2)(5z+22)$ yields the claimed polynomials (and evaluating at $z = -4$ gives $(0, 48, 48)$). $\square$

---

## 3. Main Theorems

### Theorem 1 (Reduction from Directed $j(\vec{D}; z)$ and Fixed-Point `#P`-Hardness)
1. **General Reduction:** For any fixed algebraic number $z \in \overline{\mathbb{Q}}$ such that either $z = -4$ or ($z \notin \{0, -2\}$ and $1 + z/2$ is not a root of unity) — in particular, for **every real algebraic $z \in \mathbb{R} \setminus \{-2, 0\}$** — evaluating $j(\vec{D}; z)$ on any $2$-in-$2$-out Eulerian digraph $\vec{D}$ reduces in polynomial time (Turing reduction) to evaluating $j_{\mathrm{undirected}}(G; z)$ on connected strictly simple $4$-regular undirected graphs $G$.
2. **Fixed-Point `#P`-Hardness:** For every fixed algebraic number $z \in \overline{\mathbb{Q}} \setminus \{-2, -1, 0, 1, \pm\sqrt{2}\}$ such that either $z = -4$ or $1 + z/2$ is not a root of unity — in particular, for **every real algebraic $z \in \mathbb{R} \setminus \{-2, -1, 0, 1, \pm\sqrt{2}\}$** — computing $j_{\mathrm{undirected}}(G; z)$ on connected strictly simple $4$-regular undirected graphs $G$ is **`#P`-hard** under polynomial-time Turing reductions.

*Proof.* Let $\vec{D} = (V_{\vec{D}}, A_{\vec{D}})$ be a connected $2$-in-$2$-out Eulerian digraph with $N = |V_{\vec{D}}|$ vertices and $2N$ directed edges (if disconnected, $j(\vec{D}; z)$ factors as the product over its connected components). Fix at each vertex $v \in V_{\vec{D}}$ an ordering of its two incoming arcs as $(0, 2)$ and its two outgoing arcs as $(1, 3)$. Then the two directed Eulerian pairings at $v$ are $T_1 = (0, 1)(2, 3)$ and $T_2 = (0, 3)(2, 1)$, while $C = (0, 2)(1, 3)$ is the non-Eulerian pairing.

*Case 1 ($z \neq -4$, $z \notin \{0, -2\}$, $1 + z/2$ not a root of unity):* Choose $E_2 \in \{E_2^{(1)}, E_2^{(2)}\}$ from Lemma 2 with $W_{E_2}(z) \neq 0$ (e.g. $E_2^{(1)}$ if $z \neq -22/5$, else $E_2^{(2)}$). For each $r \in \{1, \dots, N+1\}$, form the undirected graph $\vec{D}^{(r)}$ by replacing every vertex $v \in V_{\vec{D}}$ with a copy of $D_r$ (attaching incoming stubs $0, 2$ to $D_r$'s left ports and outgoing stubs $1, 3$ to $D_r$'s right ports), and then form the **strictly simple $4$-regular connected graph** $\vec{D}^{(r)}_{\mathrm{simp}}$ by replacing all $2N$ arcs of $\vec{D}$ and one edge from each of the $N(r-1)$ parallel edge pairs inside the $N$ copies of $D_r$ with fresh copies of $E_2$ ($p(r) = N(r+1)$ replacements total). By Lemmas 1 and 2, grouping global pairings by the set $S \subseteq V_{\vec{D}}$ of gadgets inducing external pairing $C$ (and setting $A_k(\vec{D}; z)$ to be the sum over $|S| = k$ of $z^{c(\mu)}$ when the remaining $N-k$ vertices use $T_1$ or $T_2$) yields:
$$\frac{j_{\mathrm{undirected}}(\vec{D}^{(r)}_{\mathrm{simp}}; z)}{W_{E_2}(z)^{N(r+1)}\, 2^{(r-1)N}} = \sum_{k=0}^{N} A_k(\vec{D}; z)\, \alpha_r(z)^k, \qquad \text{with } A_0(\vec{D}; z) = j(\vec{D}; z).$$
Because $z \neq 0$, $1 + z/2 \neq 0$, and $1 + z/2$ is not a root of unity, $(1 + z/2)^a \neq (1 + z/2)^b$ for all $1 \le a < b \le N+1$, so $\alpha_1(z), \dots, \alpha_{N+1}(z)$ are pairwise distinct elements of the fixed algebraic number field $K = \mathbb{Q}(z)$ (of constant degree $d = [K:\mathbb{Q}] = O(1)$). Each $\vec{D}^{(r)}_{\mathrm{simp}}$ has $O(N^2)$ vertices and $O(N^2)$ edges, and each $\alpha_r(z)$ has rational coordinates in a fixed $\mathbb{Q}$-basis of $K$ of bit-length $O(r) = O(N)$. Solving the $(N+1) \times (N+1)$ Vandermonde system over $K$ via Lagrange interpolation (or fraction-free Gaussian elimination) performs $\mathrm{poly}(N)$ field operations on numbers of bit-size $O(N^2)$, recovering $A_0(\vec{D}; z) = j(\vec{D}; z)$ in polynomial time.

*Case 2 ($z = -4$):* Form the strictly simple $4$-regular connected graph $\widetilde{\vec{D}}$ by replacing every vertex of $\vec{D}$ with $T^{\mathrm{simple}}$ (Lemma 3) and every arc of $\vec{D}$ with $E_2^{(1)}$ ($W_{E_2^{(1)}}(-4) = -12$). Because $W_C(T^{\mathrm{simple}}; -4) = 0$ and $W_{T_1} = W_{T_2} = 48$, every term with at least one vertex in $C$ vanishes and a single oracle query recovers
$$j(\vec{D}; -4) = \frac{j_{\mathrm{undirected}}(\widetilde{\vec{D}}; -4)}{(-12)^{2N} \cdot 48^N}.$$
This proves part (1).

For part (2), let $H = (V_H, E_H)$ be any connected planar graph with $m = |E_H| \ge 1$ edges, and let $\vec{D} = \vec{H}_m$ be its oriented planar medial digraph (`arXiv:1001.2314v1`, `L233-240`, connected $2$-in-$2$-out with $N = m$ vertices), constructed in polynomial time from a planar embedding of $H$. By Martin's identity (`Eq. \ref{eq:martin}`, `L238`),
$$j(\vec{H}_m; z) = z^{c(H)}\, T(H; z+1, z+1).$$
By Vertigan's theorem (quoted in `1001.2314v1`, `L242`), evaluating $T(H; x, y)$ on planar graphs $H$ is `#P`-hard under Turing reductions except when $(x-1)(y-1) \in \{1, 2\}$ or $(x, y) \in \{(1,1), (-1,-1), (\omega, \omega^*), (\omega^*, \omega)\}$. Along the diagonal $(x, y) = (z+1, z+1)$, these exceptional points are precisely $z^2 \in \{1, 2\}$ and $z \in \{0, -2\}$, i.e. $z \in \{-2, -1, 0, 1, \pm\sqrt{2}\}$. (Note that for real $z$, $|1 + z/2| = 1$ holds only at $z \in \{0, -4\}$, so every $z \in \mathbb{R} \setminus \{-4, 0\}$ automatically satisfies that $1+z/2$ is not $0$ or a root of unity; and $z=-4$ is handled by Case 2.) Applying part (1) to $\vec{H}_m$ yields `#P`-hardness of $j_{\mathrm{undirected}}(G; z)$ on connected strictly simple $4$-regular graphs for all claimed $z$. $\square$

---

### Theorem 2 (`#P`-Completeness at Integers $k \ge 2$ and Complexity of $q(G; k)$)
1. For every integer $k \ge 2$, evaluating $j_{\mathrm{undirected}}(G; k)$ on connected strictly simple $4$-regular graphs (and on general even-degree multigraphs) is **`#P`-complete** under polynomial-time Turing reductions. In particular, on any $4$-regular graph $G = (V, E)$, $j_{\mathrm{undirected}}(G; 2) = 2^{|V|} \#\mathrm{EO}(G)$, where $\#\mathrm{EO}(G)$ is the number of Eulerian orientations of $G$.
2. For every integer $k \ge 2$, computing the expected product of inner products $q(G; k)$ (`arXiv:1001.2314v1`, `Theorem \ref{thm:q-j-real}`, `Eq. \ref{eq:q-j-real}` for uniform $x_v \in S^{k-1} \subset \mathbb{R}^k$, and `Eq. \ref{eq:q-j-real-gaussian}` for Gaussian $x_v \sim \mathcal{N}(0, I_k / k)$) on connected strictly simple $4$-regular graphs is **`#P`-hard** under polynomial-time Turing reductions.

*Proof.* For $k \in \mathbb{Z}_{\ge 2}$, $j_{\mathrm{undirected}}(G; k) = \sum_{\mu} k^{c(\mu)}$ counts pairs $(\mu, \chi)$ where $\mu = (\mu_v)_{v \in V}$ chooses a local edge pairing at each vertex and $\chi : \{1, \dots, c(\mu)\} \to \{1, \dots, k\}$ colors each cycle in $\{1, \dots, k\}$; verifying a witness takes linear time, placing $j_{\mathrm{undirected}}(G; k) \in \#\mathbf{P}$. Every integer $k \ge 2$ satisfies $k \notin \{-2, -1, 0, 1, \pm\sqrt{2}\}$ and $|1 + k/2| \ge 2 > 1$, so Theorem 1 gives `#P`-hardness.

For the $k = 2$ identity on a $4$-regular graph $G = (V, E)$ ($|E| = 2|V|$): by `Eq. \ref{eq:q-j-real}` at $k = 2$,
$$q(G; 2) = \left(\prod_{v \in V} \frac{0!!}{4!!}\right) j_{\mathrm{undirected}}(G; 2) = \frac{1}{8^{|V|}} j_{\mathrm{undirected}}(G; 2),$$
whereas writing each unit vector $x_v = (\cos \theta_v, \sin \theta_v) \in S^1$ gives $\langle x_u, x_v \rangle = \cos(\theta_u - \theta_v) = \frac{1}{2}(e^{i(\theta_u - \theta_v)} + e^{-i(\theta_u - \theta_v)})$; expanding $\prod_{(u,v) \in E} \langle x_u, x_v \rangle$ over all $2^{|E|}$ orientations of $E$ and taking expectation over independent $\theta_v \sim \mathrm{Unif}[0, 2\pi)$ leaves $1$ for every Eulerian orientation (net exponent $0$ at every $v$) and $0$ otherwise, so $q(G; 2) = 2^{-|E|} \#\mathrm{EO}(G) = 4^{-|V|} \#\mathrm{EO}(G)$. Equating the two yields $j_{\mathrm{undirected}}(G; 2) = 2^{|V|} \#\mathrm{EO}(G)$.

Finally, for any fixed $k \ge 2$ and any even-degree graph $G$, the prefactors $\prod_{v \in V} \frac{(k-2)!!}{(k+d_v-2)!!}$ (`Eq. \ref{eq:q-j-real}`) and $k^{-|E|}$ (`Eq. \ref{eq:q-j-real-gaussian}`) are nonzero rationals computable in polynomial time (on $4$-regular graphs they equal $(k(k+2))^{-|V|}$ and $k^{-2|V|}$), so `Theorem \ref{thm:q-j-real}` and `Eq. \ref{eq:q-j-real-gaussian}` make $q(G; k)$ `#P`-hard for all $k \ge 2$. $\square$

---

### Theorem 3 (Tractability Boundary at $z \in \{-2, 0, 1\}$ via Pairing Contraction)
Evaluating $j_{\mathrm{undirected}}(G; z)$ on all even-degree multigraphs $G = (V, E)$ ($d_v \ge 2$) belongs to $\mathbf{FP}$ at $z \in \{-2, 0, 1\}$:
1. $j_{\mathrm{undirected}}(G; 0) = 0$ (when $E \neq \emptyset$).
2. $j_{\mathrm{undirected}}(G; 1) = \prod_{v \in V} (d_v - 1)!!$.
3. $j_{\mathrm{undirected}}(G; -2) = (-2)^{c(G)}$ if every vertex has $d_v = 2$ (a disjoint union of $c(G)$ cycles), and $j_{\mathrm{undirected}}(G; -2) = 0$ identically whenever $G$ contains at least one vertex of even degree $d_v \ge 4$. More generally, for any integer $m \ge 1$, $j_{\mathrm{undirected}}(G; -2m) = 0$ whenever $\Delta(G) \ge 2m + 2$.

*Proof.* Parts (1) and (2) follow immediately from $c(\mu) \ge 1$ (when $E \neq \emptyset$) and $|M_{d_v/2}| = (d_v - 1)!!$.

For part (3), we first prove by induction on $s \ge 1$ that for any fixed pairing $\pi_0 \in M_s$ on $2s$ labeled stubs,
$$\sum_{\sigma \in M_s} z^{c(\pi_0 \cup \sigma)} = \prod_{j=0}^{s-1} (z + 2j).$$
For $s = 1$, $|M_1| = 1$ and $\pi_0 = \sigma$ forms $1$ cycle, giving $z$. For $s \ge 2$, pick one pair $\{a, b\} \in \pi_0$ and set $\pi_0' = \pi_0 \setminus \{\{a, b\}\}$ on the remaining $2s-2$ stubs. Partition $\sigma \in M_s$ according to whether $\{a, b\} \in \sigma$:
- If $\{a, b\} \in \sigma$, then $\{a, b\}$ closes $1$ cycle (factor $z$) and $\sigma' = \sigma \setminus \{\{a, b\}\}$ ranges over $M_{s-1}$, contributing $z \sum_{\sigma' \in M_{s-1}} z^{c(\pi_0' \cup \sigma')}$.
- If $\{a, b\} \notin \sigma$, then $a$ is paired with some $x$ and $b$ with some $y \neq x$; contracting $x - a - b - y$ to $\{x, y\}$ yields a pairing $\tau \in M_{s-1}$ on the remaining $2s-2$ stubs with $c(\pi_0 \cup \sigma) = c(\pi_0' \cup \tau)$. Conversely, each $\tau \in M_{s-1}$ has $s-1$ pairs $\{x, y\}$, and each pair can be split into either $\{a, x\}, \{b, y\}$ or $\{a, y\}, \{b, x\}$, giving $2(s-1)$ preimages $\sigma \in M_s$ per $\tau \in M_{s-1}$. Thus this case contributes $2(s-1) \sum_{\tau \in M_{s-1}} z^{c(\pi_0' \cup \tau)}$.

Adding both cases and applying the inductive hypothesis completes the induction:
$$\sum_{\sigma \in M_s} z^{c(\pi_0 \cup \sigma)} = (z + 2(s-1)) \prod_{j=0}^{s-2} (z + 2j) = \prod_{j=0}^{s-1} (z + 2j).$$
Now let $G$ contain a vertex $v$ of even degree $d_v = 2s \ge 4$. Fix any choice of local pairings $(\mu_u)_{u \neq v}$ at all other vertices. Following edge paths outside $v$ (including any self-loops directly pairing two stubs at $v$) partitions the $2s$ stubs at $v$ into some pairing $\pi_0 \in M_s$, alongside some number $L \ge 0$ of closed cycles disjoint from $v$. Summing over $\mu_v \in M_s$ multiplies $z^L$ by $\prod_{j=0}^{s-1} (z + 2j)$. Since $s = d_v/2$, setting $d_v \ge 2m + 2$ gives $s \ge m + 1$, so $(z + 2m)$ divides $j_{\mathrm{undirected}}(G; z)$ identically. In particular, at $m = 1$ ($z = -2$), $j_{\mathrm{undirected}}(G; -2) = 0$ whenever any vertex has $d_v \ge 4$, whereas $2$-regular graphs have only $1$ pairing per vertex and give $(-2)^{c(G)}$. $\square$

---

### Remark on Remaining Isolated Points ($z \in \{-1, \pm\sqrt{2}\}$)
Just as in `Theorem \ref{thm:nump}` of `arXiv:1001.2314v1` (whose proof via Vertigan's theorem on planar $T(H; z+1, z+1)$ leaves out the Ising locus $z = \sqrt{2}$ where $(x-1)(y-1) = 2$), the three points $z \in \{-1, \pm\sqrt{2}\}$ are precisely those algebraic reals where planar $T(H; z+1, z+1)$ lies in $\mathbf{FP}$. By Theorem 1(1), any `#P`-hardness (or `#P`-hardness vs `FP`) resolution for directed $j(\vec{D}; z)$ on general non-planar $2$-in-$2$-out Eulerian digraphs at $z \in \{-1, \pm\sqrt{2}\}$ immediately transfers to $j_{\mathrm{undirected}}(G; z)$ on strictly simple $4$-regular graphs.

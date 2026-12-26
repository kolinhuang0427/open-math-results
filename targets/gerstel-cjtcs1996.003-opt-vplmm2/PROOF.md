# NP-Completeness of `OPT-VPLm-m(2)`

## Problem Statement and Main Result

We resolve the open problem posed by Ornan Gerstel, Israel Cidon, and Shmuel Zaks, *"Optimal Virtual Path Layout in ATM Networks with Shared Routing Table Switches"*, *Chicago Journal of Theoretical Computer Science* **1996**, Article 3, pp. 1–36 (`doi:10.4086/cjtcs.1996.003`), Appendix A.2, p. 32:

> *"We first reduce the `OPT-VPLm-m(1)` problem to `SFI`, and then reduce `OPT-VPLm-m(h+2)` to `OPT-VPLm-m(h)` for every `h`, by this proving that `OPT-VPLm-m(h)` is `NP`-complete for every odd `h`. A proof that `OPT-VPLm-m(2)` is `NP`-complete would suffice to extend this result to every `h > 0`."*

### Exact Definitions (Gerstel–Cidon–Zaks, 1996, §2 and Appendix A.2)

Let $G = (V, E)$ be a finite undirected graph, and let $\mathcal{P}(G)$ denote the set of all simple paths in $G$.

- A **virtual path layout (VPL)** on $G$ is a pair $\Psi = (G_\Psi, I)$, where $G_\Psi = (V, E_\Psi)$ is a virtual graph on the same vertex set $V$ and $I : E_\Psi \to \mathcal{P}(G)$ maps each virtual path (VP) $\psi = (a, b) \in E_\Psi$ to a simple path $I(\psi)$ in $G$ with endpoints $a$ and $b$.
- The **(shared vertex) load** of a vertex $v \in V$ under $\Psi$ is
  $$L_\Psi(v) := \bigl|\{\psi \in E_\Psi : v \in V(I(\psi))\}\bigr|,$$
  counting every VP whose induced path contains $v$ (either as an endpoint or as an internal vertex). The load of $\Psi$ is $L(\Psi) := \max_{v \in V} L_\Psi(v)$.
- For stretch factor $\mu = \infty$ (unbounded stretch), the hop count $H_\infty(v, w)$ between $v, w \in V$ is the minimum number of virtual edges in a path between $v$ and $w$ in $G_\Psi$ (with $H_\infty(v, w) = \infty$ if $v$ and $w$ lie in different connected components of $G_\Psi$, and $H_\infty(v, v) = 0$). A VPL $\Psi$ is **$h$-feasible** (for many-to-many access, `VPLm-m`) if $\max_{v, w \in V} H_\infty(v, w) \le h$, i.e., if the graph diameter satisfies $\mathrm{diam}(G_\Psi) \le h$.
- **Decision problem `OPT-VPLm-m(h)`** (Appendix A.2, p. 32): Given an undirected graph $G = (V, E)$ and a positive integer $L > 0$ (assuming $\mu = \infty$), does there exist an $h$-feasible VPL $\Psi$ on $G$ such that $L(\Psi) \le L$?

### Main Theorem

**Theorem 1.** *`OPT-VPLm-m(2)` is `NP`-complete.*

**Remark (Extension to all $h > 0$).** As noted in Gerstel, Cidon, and Zaks (1996, Appendix A.2, p. 32), combining Theorem 1 with their reduction from `OPT-VPLm-m(h)` to `OPT-VPLm-m(h + 2)` (Lemma 14) and their proof for odd $h$ (Lemma 13 and Theorem 5) supplies the missing $h = 2$ base case extending `NP`-completeness of `OPT-VPLm-m(h)` to every integer $h > 0$.

---

## Proof Overview

The central difficulty in reducing a combinatorial problem to `OPT-VPLm-m(2)` is the interaction between virtual-path **transit** (a single virtual edge routed along a multi-edge physical path, consuming load at internal vertices) and the uniform load bound $L$: standard gadget reductions using pendant vertices or low-degree switches fail because diameter $2$ forbids high-degree/low-degree asymmetry without routing through shared hubs.

We overcome this obstruction in four steps:

1. **Zero-Transit Rigidity (Lemma 1):** On any graph $G$ of order $N = L^2 - L + 2$ ($L \ge 2$) — one vertex above the Moore-like threshold $1 + L(L - 1)$ for a vertex of degree $L - 1$ — every $2$-feasible VPL of load $\le L$ is forced to have degree **exactly** $L$ and **zero transit load** at every vertex. Thus $(G, L)$ is a YES-instance if and only if $G$ contains an $L$-regular spanning subgraph $H \subseteq G$ of diameter $2$, and every such $H$ has an exact local slack budget of $L - 1$ at every vertex.
2. **Rigid Algebraic Host $ER^+(q)$ (Lemma 2):** For $q = 2^r$ ($r \ge 3$), $L = q + 1$, $N = q^2 + q + 2 = L^2 - L + 2$, we augment the orthogonal polarity graph of $PG(2, q)$ with one vertex $v_\infty$ adjacent to all $q + 1$ absolute points (portals). The remaining $q^2 - 1$ affine points partition into $q + 1$ independent blocks $B_p$ of odd size $m = q - 1$, indexed by $\mathbb{Z}_m$ via discrete logarithms, with a single perfect matching $M_{p, p'}$ between every pair of distinct blocks.
3. **Sidon Shift Sets and Coset Cross-Ratio Gadgets (Lemmas 3–4):** Starting from a `3-COLORING` instance $F = ([n_0], E_F)$, we assign each vertex $v \in [n_0]$ a $4$-portal additive coset of $\{0, 1, g, 1 + g\} \subset \mathbb{F}_q$ (giving $n = 4n_0$ variable blocks) and keep the remaining $f = q + 1 - n$ portals **frozen** (with unmodified single matchings $M_{k, k'}$). On variable blocks, we superpose shifted matchings using base-$K$ Sidon shift sets $\{0, i, K i + K^2\} \subset \mathbb{Z}_m$ whose $9$ pairwise sums are distinct modulo $m$. Equality constraints around each $4$-portal coset retain only the $3$ diagonal matchings, while edges of $F$ retain only the $6$ off-diagonal matchings.
4. **Slack-Based Soundness (Propositions 6–9):** For $q = \Theta(n_0^2)$ sufficiently large relative to $n$, the exact slack budget $q$ at every variable vertex forces (i) every vertex in a variable block to use a **single** shift colour toward all $f$ frozen blocks, (ii) every variable–variable edge of $H$ to respect the induced block bijections, and (iii) the pulled-back colour function around each $4$-portal coset to satisfy $\tilde{c}_{v, 1}(a) = \tilde{c}_{v, 1}(a - 2 \bmod m)$. Because $m = 2^r - 1$ is odd, $\gcd(2, m) = 1$, forcing $\tilde{c}_{v, 1}$ to be constant on the entire block and extracting a proper $3$-coloring of $F$.

---

## 1. Membership in `NP`

**Proposition 1.** *`OPT-VPLm-m(2)` belongs to `NP`.*

*Proof.* Let $(G, L)$ be an instance with $G = (V, E)$ and $L > 0$ (encoded in binary).

- If $G$ is disconnected, no VPL can connect vertices in distinct connected components of $G$, so $(G, L)$ is a NO-instance.
- If $G$ is connected and $|V| \le 1$, the empty VPL $\Psi = \emptyset$ certifies a YES-instance.
- If $G$ is connected and $L \ge |V| - 1$, fix a spanning tree $T$ of $G$ and a root $r \in V$. Taking one VP $\psi_v$ between $r$ and each $v \in V \setminus \{r\}$ routed along the unique simple path in $T$ gives a star virtual graph $G_\Psi$ of diameter $\le 2$ with total number of VPs $|E_\Psi| = |V| - 1 \le L$, hence $L_\Psi(v) \le |E_\Psi| \le L$ for all $v \in V$. Thus $(G, L)$ is unconditionally a YES-instance, verifiable in polynomial time by checking connectivity and comparing $L$ with $|V| - 1$.
- Otherwise, $G$ is connected and $1 \le L < |V| - 1$. Because $\mu = \infty$, the stretch condition in the definition of $H_\infty$ is vacuous, so $H_\infty(v, w) = \mathrm{dist}_{G_\Psi}(v, w)$. Deleting any self-loop and retaining at most one VP per unordered pair of distinct endpoints cannot increase $L_\Psi(v)$ for any $v \in V$ and preserves all pairwise distances in $G_\Psi$. Therefore $(G, L)$ is a YES-instance if and only if there exists a $2$-feasible VPL $\Psi = (G_\Psi, I)$ with simple virtual graph $G_\Psi$ and $L(\Psi) \le L$. Since every VP in a simple $G_\Psi$ contains at least its two distinct endpoints,
  $$2|E_\Psi| \le \sum_{\psi \in E_\Psi} |V(I(\psi))| = \sum_{v \in V} L_\Psi(v) \le |V| \cdot L < |V|^2.$$
  Each $I(\psi)$ is a simple path in $G$ of at most $|V|$ vertices, so $\Psi$ has polynomial encoding size $O(|V|^3 \log |V|)$. A deterministic verifier checks in polynomial time that each $I(\psi)$ is a simple path in $G$ connecting the endpoints of $\psi$, that $L_\Psi(v) \le L$ for all $v \in V$, and that $\mathrm{diam}(G_\Psi) \le 2$. $\square$

---

## 2. Zero-Transit Rigidity and the Exact Slack Identity

**Lemma 1 (Zero-Transit Lemma and Slack Identity).** *Let $L \ge 2$ and let $G = (V, E)$ be a simple undirected graph on $N = L^2 - L + 2$ vertices.*

1. *$(G, L)$ is a YES-instance of `OPT-VPLm-m(2)` if and only if $G$ contains an $L$-regular spanning subgraph $H = (V, E_H) \subseteq G$ of diameter $2$.*
2. *Every $L$-regular graph $H = (V, E_H)$ on $N = L^2 - L + 2$ vertices with $\mathrm{diam}(H) = 2$ satisfies, at every vertex $x \in V$, the exact slack identity*
   $$2\bigl|E\bigl(H[N_H(x)]\bigr)\bigr| + \sum_{w \in V \setminus N_H[x]} \bigl(|N_H(x) \cap N_H(w)| - 1\bigr) = L - 1,$$
   *where $N_H(x)$ is the open neighborhood of $x$ in $H$, $N_H[x] := \{x\} \cup N_H(x)$, and every summand on the left-hand side is a non-negative integer.*

*Proof.* (1) Suppose first that $H = (V, E_H) \subseteq G$ is an $L$-regular spanning subgraph of diameter $2$. Defining $\Psi = (H, \mathrm{id})$, where each virtual edge $e \in E_H$ is mapped to the single-edge path $e \in E$, yields a $2$-feasible VPL with $L_\Psi(v) = \deg_H(v) = L$ for every $v \in V$.

Conversely, suppose $\Psi$ is a $2$-feasible VPL on $G$ with $L(\Psi) \le L$. As in Proposition 1, eliminating self-loops and parallel virtual edges yields a $2$-feasible VPL $\Psi' = (H, I)$ with simple virtual graph $H = (V, E_H)$ and $L_{\Psi'}(v) \le L$ for all $v \in V$. Because each induced path $I(\psi)$ is simple with distinct endpoints, every vertex $v \in V$ satisfies
$$L_{\Psi'}(v) = \deg_H(v) + \mathrm{transit}_{\Psi'}(v) \le L,$$
where $\mathrm{transit}_{\Psi'}(v)$ is the number of VPs $\psi \in E_H$ containing $v$ as an internal vertex. In particular, $\deg_H(u) \le L$ for all $u \in V$.

Fix any $v \in V$. Since $\mathrm{diam}(H) \le 2$, every vertex in $V$ is either $v$, a neighbor of $v$, or adjacent to some $u \in N_H(v)$ via one of the $\deg_H(u) - 1 \le L - 1$ edges at $u$ other than $\{u, v\}$. Therefore
$$L^2 - L + 2 = N \le 1 + \deg_H(v) + \sum_{u \in N_H(v)} (\deg_H(u) - 1) \le 1 + \deg_H(v) + \deg_H(v)(L - 1) = 1 + L \cdot \deg_H(v),$$
which rearranges to $L \cdot \deg_H(v) \ge L(L - 1) + 1$. Since $L \ge 2$ and $\deg_H(v) \in \mathbb{Z}$, this forces $\deg_H(v) \ge L$. Combined with $\deg_H(v) + \mathrm{transit}_{\Psi'}(v) \le L$ and $\mathrm{transit}_{\Psi'}(v) \ge 0$, we obtain
$$\deg_H(v) = L \qquad \text{and} \qquad \mathrm{transit}_{\Psi'}(v) = 0 \qquad \forall v \in V.$$
Because no vertex acts as an internal vertex of any VP, every $I(\psi)$ has length $1$, i.e., every edge of $H$ is a physical edge of $G$. Hence $H \subseteq G$ is an $L$-regular spanning subgraph of diameter $\le 2$; since $L < L^2 - L + 1 = N - 1$ for $L \ge 2$, $\mathrm{diam}(H) = 2$.

(2) Let $H$ be any $L$-regular graph on $N = L^2 - L + 2$ vertices with $\mathrm{diam}(H) = 2$, and fix $x \in V$. Count the ordered non-backtracking walks $(x, u, w)$ of length $2$ in $H$ (so $u \in N_H(x)$ and $w \in N_H(u) \setminus \{x\}$). On one hand, there are $\sum_{u \in N_H(x)} (\deg_H(u) - 1) = L(L - 1)$ such walks. On the other hand, partitioning by whether $w \in N_H(x)$ or $w \in V \setminus N_H[x]$ yields
$$L(L - 1) = 2\bigl|E\bigl(H[N_H(x)]\bigr)\bigr| + \sum_{w \in V \setminus N_H[x]} |N_H(x) \cap N_H(w)|.$$
Since $|V \setminus N_H[x]| = N - 1 - L = L^2 - 2L + 1$ and $\mathrm{diam}(H) = 2$ ensures $|N_H(x) \cap N_H(w)| \ge 1$ for every $w \in V \setminus N_H[x]$, subtracting $|V \setminus N_H[x]|$ from both sides gives
$$2\bigl|E\bigl(H[N_H(x)]\bigr)\bigr| + \sum_{w \in V \setminus N_H[x]} \bigl(|N_H(x) \cap N_H(w)| - 1\bigr) = L(L - 1) - (L^2 - 2L + 1) = L - 1. \quad \square$$

---

## 3. The Augmented Orthogonal Polarity Graph $ER^+(q)$

Let $q = 2^r$ with $r \ge 3$, $m := q - 1$ (an odd integer), $L := q + 1$, and $N := q^2 + q + 2 = L^2 - L + 2$. Fix a primitive element $g \in \mathbb{F}_q^*$, so $\mathbb{F}_q^* = \{g^a : a \in \mathbb{Z}_m\}$ with discrete logarithm $\log_g : \mathbb{F}_q^* \to \mathbb{Z}_m$.

Equip the projective plane $PG(2, q) = (\mathbb{F}_q^3 \setminus \{0\}) / \mathbb{F}_q^*$ with the non-degenerate symmetric bilinear form
$$u \cdot v := u_0 v_0 + u_1 v_1 + u_2 v_2.$$
Because $\mathrm{char}(\mathbb{F}_q) = 2$, $u \cdot u = (u_0 + u_1 + u_2)^2$, so the set of **absolute points** ($u \cdot u = 0$) is the projective line
$$\ell_\infty := \bigl\{[u_0 : u_1 : u_2] \in PG(2, q) : u_0 + u_1 + u_2 = 0\bigr\}$$
of $q + 1$ points (hereafter called **portals**), explicitly represented by the canonical vectors
$$p_\infty := (0, 1, 1), \qquad p(t) := (1, t, 1 + t) \quad (t \in \mathbb{F}_q).$$
Let $c_{\mathrm{hub}} := (1, 1, 1) \in PG(2, q) \setminus \ell_\infty$ (note $c_{\mathrm{hub}} \cdot c_{\mathrm{hub}} = 1 \neq 0$, and $c_{\mathrm{hub}}^\perp = \ell_\infty$).

The **orthogonal polarity graph** $ER(q)$ has vertex set $PG(2, q)$ and edges $\{u, v\}$ for distinct $u, v \in PG(2, q)$ with $u \cdot v = 0$. The **augmented orthogonal polarity graph** $ER^+(q)$ is obtained from $ER(q)$ by adding one new vertex $v_\infty$ adjacent precisely to the $q + 1$ portals in $\ell_\infty$.

**Lemma 2 (Structure of $ER^+(q)$).** *For every $q = 2^r$ ($r \ge 3$), the graph $ER^+(q)$ has $N = q^2 + q + 2 = L^2 - L + 2$ vertices ($L = q + 1$) and satisfies the following properties:*

1. *(Regularity and diameter.) $ER^+(q)$ is $L$-regular and has diameter $2$.*
2. *(Portal dot products.) Distinct portals $p, p' \in \ell_\infty$ are never orthogonal: for all $t \neq s \in \mathbb{F}_q$,*
   $$p(t) \cdot p(s) = t + s \neq 0, \qquad p(t) \cdot p_\infty = 1 \neq 0.$$
   *In particular, $\ell_{p, p'} := \log_g\bigl((p \cdot p')^{-1}\bigr) \in \mathbb{Z}_m$ is well-defined and symmetric ($\ell_{p, p'} = \ell_{p', p}$) for all distinct $p, p' \in \ell_\infty$.*
3. *(Affine block decomposition.) The set $A := PG(2, q) \setminus (\ell_\infty \cup \{c_{\mathrm{hub}}\})$ of $q^2 - 1$ vertices partitions into $q + 1$ independent blocks $B_p$ ($p \in \ell_\infty$) of size $m = q - 1$, where*
   $$B_p := \bigl\{x(p, a) := c_{\mathrm{hub}} + g^a p \;:\; a \in \mathbb{Z}_m\bigr\}.$$
   *For each $p \in \ell_\infty$, $N_{ER^+(q)}(p) = \{v_\infty, c_{\mathrm{hub}}\} \cup B_p$, while $N_{ER^+(q)}(v_\infty) = N_{ER^+(q)}(c_{\mathrm{hub}}) = \ell_\infty$.*
4. *(Inter-block perfect matchings.) For all distinct $p, p' \in \ell_\infty$, the edges of $ER^+(q)$ between $B_p$ and $B_{p'}$ form the perfect matching*
   $$M_{p, p'} := \bigl\{\{x(p, a), x(p', b)\} \;:\; a + b \equiv \ell_{p, p'} \pmod m\bigr\}.$$
   *(We also write $M_{p, p'} : B_p \to B_{p'}$ for the corresponding bijection $M_{p, p'}(x(p, a)) = x(p', \ell_{p, p'} - a \bmod m)$.)*
5. *(Unique common neighbors in $A$.)*
   - *For any two distinct portals $p \neq p' \in \ell_\infty$ and any $x \in B_p$, $y \in B_{p'}$ (whether adjacent or not), $x$ and $y$ have a **unique** common neighbor $z = x^\perp \cap y^\perp$ in $ER^+(q)$, and $z \in B_{p''}$ for a third portal $p'' \in \ell_\infty \setminus \{p, p'\}$.*
   - *In particular, for every $x \in B_p$, the induced subgraph $ER^+(q)[N_{ER^+(q)}(x) \cap A]$ is a perfect matching of $q/2$ edges on its $q$ vertices.*
   - *For any two distinct vertices $x, y \in B_p$ in the **same** block, their unique common neighbor in $ER^+(q)$ is the portal $p \in \ell_\infty$ (hence they have no common neighbor in $A$).*

*Proof.* (2) Direct computation in characteristic $2$:
$$p(t) \cdot p(s) = 1 \cdot 1 + ts + (1 + t)(1 + s) = 1 + ts + 1 + t + s + ts = t + s,$$
and $p(t) \cdot p_\infty = 0 + t + (1 + t) = 1$.

(3) Every point $x \in PG(2, q) \setminus \ell_\infty$ has $x_0 + x_1 + x_2 \neq 0$, hence a unique normalized vector representative with $x_0 + x_1 + x_2 = 1$. For $x \in A$, the nonzero vector $x + c_{\mathrm{hub}}$ has coordinate sum $1 + 1 = 0$, so $x + c_{\mathrm{hub}} = g^a p$ for a unique portal $p \in \ell_\infty$ and unique $a \in \mathbb{Z}_m$, giving the partition $A = \bigsqcup_{p \in \ell_\infty} B_p$. Since $c_{\mathrm{hub}} \cdot c_{\mathrm{hub}} = 1$, $c_{\mathrm{hub}} \cdot p = 0$, and $p \cdot p = 0$, we compute for $x(p, a) \in B_p$:
- $x(p, a) \cdot c_{\mathrm{hub}} = 1 \neq 0$,
- $x(p, a) \cdot p' = g^a(p \cdot p')$, which is $0$ if and only if $p' = p$,
- $x(p, a) \cdot x(p, b) = 1 + g^{a+b}(p \cdot p) = 1 \neq 0$ (so each $B_p$ is an independent set).

Thus $N_{ER^+(q)}(p) = \{v_\infty, c_{\mathrm{hub}}\} \cup B_p$ and $N_{ER^+(q)}(c_{\mathrm{hub}}) = N_{ER^+(q)}(v_\infty) = \ell_\infty$.

(4) For $p \neq p' \in \ell_\infty$,
$$x(p, a) \cdot x(p', b) = (c_{\mathrm{hub}} + g^a p) \cdot (c_{\mathrm{hub}} + g^b p') = 1 + g^{a + b}(p \cdot p'),$$
which vanishes in characteristic $2$ if and only if $g^{a + b} = (p \cdot p')^{-1}$, i.e., $a + b \equiv \ell_{p, p'} \pmod m$.

(1) From (3) and (4), every vertex in $\{v_\infty, c_{\mathrm{hub}}\} \cup \ell_\infty \cup A$ has degree $q + 1 = L$. Because $\cdot$ is non-degenerate, any two distinct points $u, v \in PG(2, q)$ satisfy $|u^\perp \cap v^\perp| = 1$; writing $\{z\} = u^\perp \cap v^\perp$, if $z \in \{u, v\}$ then $u \cdot v = 0$ so $\mathrm{dist}(u, v) = 1$, while if $z \notin \{u, v\}$ then $z$ is a common neighbor so $\mathrm{dist}(u, v) \le 2$. Finally, $v_\infty$ is adjacent to $\ell_\infty$ and at distance $2$ from $c_{\mathrm{hub}}$ and every $x \in B_p$ (via $p$). Thus $\mathrm{diam}(ER^+(q)) = 2$.

(5) Let $x \in B_p$ and $y \in B_{p'}$ with $p \neq p'$. Neither $x$ nor $y$ is absolute ($x \cdot x = y \cdot y = 1$), so the unique point $z \in x^\perp \cap y^\perp$ satisfies $z \notin \{x, y\}$. Furthermore, $z \neq v_\infty$ (as $v_\infty$ has no neighbors in $A$), $z \neq c_{\mathrm{hub}}$ (as $c_{\mathrm{hub}} \cdot x = 1$), $z \notin \ell_\infty$ (as $x$ is orthogonal only to $p$ in $\ell_\infty$ and $y$ only to $p' \neq p$), and $z \notin B_p \cup B_{p'}$ (as $B_p$ and $B_{p'}$ are independent sets). Hence $z \in B_{p''}$ for a unique $p'' \in \ell_\infty \setminus \{p, p'\}$. In particular, for fixed $x \in B_p$, each $y \in N_{ER^+(q)}(x) \cap A$ has a unique neighbor $z = x^\perp \cap y^\perp$ inside $N_{ER^+(q)}(x) \cap A$, partitioning the $q$ vertices of $N_{ER^+(q)}(x) \cap A$ into $q/2$ disjoint edges. Finally, for distinct $x, y \in B_p$, we have $p \in x^\perp \cap y^\perp$, so $x^\perp \cap y^\perp = \{p\} \subset \ell_\infty$, giving no common neighbor in $A$. $\square$

---

## 4. Sidon Shift Sets and the Coset Cross-Ratio Gadget

For a positive integer $n_0 \ge 1$, set $n := 4n_0$ and $K := 2n + 1$, and choose the smallest integer $r \ge 3$ such that
$$q := 2^r \ge \max\bigl(3K^2 + 1,\; 16n + 30\bigr).$$
(Note that $3K^2 + 1 = 12n^2 + 12n + 4 > 16n + 30$ for all $n = 4n_0 \ge 4$, and $q < 2(3K^2 + 1) = O(n_0^2)$.) Set $m := q - 1 \ge 3K^2$.

### Lemma 3 (Base-$K$ Sidon Shift Sets)

*For each index $i \in \{1, \dots, n\}$, define*
$$\delta_i(0) := 0, \qquad \delta_i(1) := i, \qquad \delta_i(2) := K i + K^2.$$
*Then:*

1. *For every $i \in \{1, \dots, n\}$, the three integers $0 = \delta_i(0) < \delta_i(1) < \delta_i(2) < m$ are pairwise distinct modulo $m$.*
2. *For every pair $1 \le i < j \le n$, the nine sums $\delta_i(c_1) + \delta_j(c_2)$ ($(c_1, c_2) \in \{0, 1, 2\}^2$) lie in $[0, m - 1]$ and are pairwise distinct modulo $m$.*

*Proof.* (1) Since $1 \le i \le n$ and $K = 2n + 1$, we have $0 < i < K i + K^2 \le K n + K^2 < 3K^2 \le m$.

(2) For any $1 \le i < j \le n$ and $(c_1, c_2) \in \{0, 1, 2\}^2$, write
$$\delta_i(c_1) + \delta_j(c_2) = t_2 K^2 + r_1 K + r_0,$$
where
$$t_2 := \mathbf{1}[c_1 = 2] + \mathbf{1}[c_2 = 2] \in \{0, 1, 2\}, \quad r_1 := i \cdot \mathbf{1}[c_1 = 2] + j \cdot \mathbf{1}[c_2 = 2], \quad r_0 := i \cdot \mathbf{1}[c_1 = 1] + j \cdot \mathbf{1}[c_2 = 1].$$
Because $1 \le i < j \le n$, we have $0 \le r_0, r_1 \le i + j \le 2n < K$. Hence
$$0 \le \delta_i(c_1) + \delta_j(c_2) \le 2K^2 + (K - 1)K + (K - 1) = 3K^2 - 1 < m,$$
so equality modulo $m$ coincides with equality in $\mathbb{Z}$, and $(t_2, r_1, r_0)$ are the unique base-$K$ digits of $\delta_i(c_1) + \delta_j(c_2)$. Because $0 < i < j < i + j$, the four integers $\{0, i, j, i + j\}$ are pairwise distinct; therefore $r_1$ uniquely determines $\{a \in \{1, 2\} : c_a = 2\}$ and $r_0$ uniquely determines $\{a \in \{1, 2\} : c_a = 1\}$, uniquely determining $(c_1, c_2)$. $\square$

### Lemma 4 (Coset Cross-Ratio Gadget)

*Let $q = 2^r$ ($r \ge 3$) with primitive element $g \in \mathbb{F}_q^*$. Then $V_0 := \{0, 1, g, 1 + g\}$ is a $2$-dimensional $\mathbb{F}_2$-linear subspace of $\mathbb{F}_q$, partitioning $\mathbb{F}_q$ into $q/4$ pairwise disjoint cosets of size $4$. For any coset representative $\alpha \in \mathbb{F}_q$, ordering the four portals*
$$p_1 := p(\alpha), \quad p_2 := p(\alpha + 1), \quad p_3 := p(\alpha + 1 + g), \quad p_4 := p(\alpha + g)$$
*yields*
$$\ell_{p_1, p_2} = \ell_{p_3, p_4} \equiv 0 \pmod m, \qquad \ell_{p_2, p_3} = \ell_{p_4, p_1} \equiv -1 \pmod m.$$
*Consequently, if four functions $\tilde{c}_1, \tilde{c}_2, \tilde{c}_3, \tilde{c}_4 : \mathbb{Z}_m \to \{0, 1, 2\}$ satisfy $\tilde{c}_s(a) = \tilde{c}_{s+1}(\ell_{p_s, p_{s+1}} - a \bmod m)$ for every $s \in \mathbb{Z}_4$ and $a \in \mathbb{Z}_m$, then $\tilde{c}_1$ (and each $\tilde{c}_s$) is constant on $\mathbb{Z}_m$.*

*Proof.* Since $g$ has multiplicative order $q - 1 \ge 7 > 1$, $g \notin \{0, 1\}$, so $\{1, g\}$ is linearly independent over $\mathbb{F}_2$ and $|V_0| = 4$. By Lemma 2(2), in characteristic $2$,
$$p_1 \cdot p_2 = p_3 \cdot p_4 = 1 = g^0, \qquad p_2 \cdot p_3 = p_4 \cdot p_1 = g = g^1,$$
whence $\ell_{p_1, p_2} = \ell_{p_3, p_4} = \log_g(1) = 0$ and $\ell_{p_2, p_3} = \ell_{p_4, p_1} = \log_g(g^{-1}) \equiv -1 \pmod m$. Composing the four transition equations around the $4$-cycle gives, for every $a \in \mathbb{Z}_m$:
$$\tilde{c}_1(a) = \tilde{c}_2(-a) = \tilde{c}_3(a - 1) = \tilde{c}_4(1 - a) = \tilde{c}_1(a - 2 \bmod m).$$
Because $m = 2^r - 1$ is odd, $\gcd(2, m) = 1$, so $-2$ generates $\mathbb{Z}_m$. Hence $\tilde{c}_1(a) = \tilde{c}_1(0)$ for all $a \in \mathbb{Z}_m$, and consequently $\tilde{c}_2, \tilde{c}_3, \tilde{c}_4$ take the same constant value. $\square$

---

## 5. Polynomial-Time Reduction from `3-COLORING`

We reduce from the classical `NP`-complete problem `3-COLORING`: given a finite undirected graph $F = ([n_0], E_F)$, decide whether there exists $c : [n_0] \to \{0, 1, 2\}$ such that $c(u) \neq c(v)$ for all $\{u, v\} \in E_F$.

If $n_0 = 0$, output the trivial YES-instance $(K_2, 1)$; if $F$ contains a self-loop, output the trivial NO-instance $(C_4, 1)$. Assume henceforth that $F = ([n_0], E_F)$ is simple with $n_0 \ge 1$.

**Step 1 (Field and primitive root construction).** Set $n := 4n_0$, $K := 2n + 1$, and pick the smallest integer $r \ge 3$ with $q := 2^r \ge \max(3K^2 + 1, 16n + 30)$. Set $m := q - 1$, $L := q + 1$, and $N := q^2 + q + 2 = L^2 - L + 2$.

Deterministically construct $\mathbb{F}_q$ by testing all $2^r = q$ monic degree-$r$ polynomials over $\mathbb{F}_2$ for irreducibility via polynomial division by all nonzero polynomials of degree at most $\lfloor r/2 \rfloor$ (at most $O(\sqrt{q})$ divisors), selecting the lexicographically first irreducible polynomial $P(X)$ in time $O(q^{3/2} r^2)$. Build the addition and multiplication tables of $\mathbb{F}_q = \mathbb{F}_2[X]/(P(X))$ in time $O(q^2 r^2)$, and find the lexicographically first primitive element $g \in \mathbb{F}_q^*$ by computing the multiplicative order of each nonzero element in time $O(q^2)$.

**Step 2 (Portal assignment).** Since $q/4 \ge (3K^2 + 1)/4 > 4n_0 > n_0$, deterministically choose $n_0$ distinct cosets $\alpha_1 + V_0, \dots, \alpha_{n_0} + V_0$ of $V_0 = \{0, 1, g, 1 + g\}$ in $\mathbb{F}_q$. For each vertex $v \in [n_0]$, label its four portals as in Lemma 4:
$$(v, 1) \leftrightarrow p(\alpha_v), \quad (v, 2) \leftrightarrow p(\alpha_v + 1), \quad (v, 3) \leftrightarrow p(\alpha_v + 1 + g), \quad (v, 4) \leftrightarrow p(\alpha_v + g).$$
Let $\mathcal{V}$ be the set of these $n = 4n_0$ **variable portals**, indexed arbitrarily by $\{1, \dots, n\}$ for assigning shifts $\delta_i(c)$ from Lemma 3. Let $F_0 := \ell_\infty \setminus \mathcal{V}$ be the remaining $f := q + 1 - n$ **frozen portals** (which include $p_\infty$).

**Step 3 (Shifted matchings and edge set of $G$).** For distinct $i, j \in \ell_\infty$ and shifts $d_i, d_j \in \mathbb{Z}_m$, define the shifted matching between $B_i$ and $B_j$:
$$M_{i, j}[d_i, d_j] := \bigl\{\{x(i, u), x(j, w)\} \;:\; u + w \equiv \ell_{i, j} + d_i + d_j \pmod m\bigr\}.$$
For variable portals $i, j \in \mathcal{V}$, frozen portal $k \in F_0$, and colours $c_1, c_2 \in \{0, 1, 2\}$, abbreviate
$$M_{i, k}^{(c_1)} := M_{i, k}[\delta_i(c_1), 0], \qquad M_{i, j}^{(c_1, c_2)} := M_{i, j}[\delta_i(c_1), \delta_j(c_2)],$$
writing also $M_{i, k}^{(c_1)} : B_i \to B_k$ for the associated bijection $x(i, u) \mapsto x(k, \ell_{i, k} + \delta_i(c_1) - u \bmod m)$.
By Lemma 3, for each $i \in \mathcal{V}$ and $k \in F_0$ the three matchings $M_{i, k}^{(c)}$ ($c \in \{0, 1, 2\}$) are pairwise edge-disjoint; and for each distinct $i, j \in \mathcal{V}$ the nine matchings $M_{i, j}^{(c_1, c_2)}$ ($(c_1, c_2) \in \{0, 1, 2\}^2$) are pairwise edge-disjoint.

Construct the simple undirected graph $G = (V, E)$ on the $N = q^2 + q + 2$ vertices of $ER^+(q)$ with the following edges:
1. **Hub and portal edges:** All edges of $ER^+(q)$ incident to $v_\infty$, $c_{\mathrm{hub}}$, or any portal $p \in \ell_\infty$. (Thus $\deg_G(v_\infty) = \deg_G(c_{\mathrm{hub}}) = \deg_G(p) = L$ for every $p \in \ell_\infty$.)
2. **Frozen–frozen edges:** Between distinct $k, k' \in F_0$, include ONLY the base matching $M_{k, k'}$.
3. **Variable–frozen edges:** Between $i \in \mathcal{V}$ and $k \in F_0$, include the $3$ matchings $\bigcup_{c = 0}^2 M_{i, k}^{(c)}$.
4. **Coset equality edges:** For each $v \in [n_0]$ and each $s \in \mathbb{Z}_4$, between $i = (v, s)$ and $j = (v, s + 1)$, include ONLY the $3$ diagonal matchings $\bigcup_{c = 0}^2 M_{i, j}^{(c, c)}$.
5. **Coloring constraint edges:** For each $\{u, v\} \in E_F$ ($u \neq v$), between $i = (u, 1)$ and $j = (v, 1)$, include ONLY the $6$ off-diagonal matchings $\bigcup_{c_1 \neq c_2} M_{i, j}^{(c_1, c_2)}$.
6. **Unconstrained variable–variable edges:** For every other unordered pair of distinct variable portals $\{i, j\} \subset \mathcal{V}$, include all $9$ matchings $\bigcup_{c_1, c_2 \in \{0, 1, 2\}} M_{i, j}^{(c_1, c_2)}$.

(Note that the pairs in (4) lie within individual cosets while the pairs in (5) connect distinct cosets, so categories (4) and (5) are disjoint.) Output the `OPT-VPLm-m(2)` instance $(G, L)$.

**Runtime.** Since $q = O(n_0^2)$, we have $N = q^2 + q + 2 = O(n_0^4)$ and $|E(G)| = O(N \cdot q) = O(n_0^6)$. Every step is deterministic and runs in time $\mathrm{poly}(n_0)$.

---

## 6. Completeness

**Proposition 5.** *If $F$ admits a proper $3$-coloring $c : [n_0] \to \{0, 1, 2\}$, then $(G, L)$ is a YES-instance of `OPT-VPLm-m(2)`.*

*Proof.* Define a portal shift $\sigma : \ell_\infty \to \mathbb{Z}_m$ by $\sigma((v, s)) := \delta_{(v, s)}(c(v))$ for each variable portal $(v, s) \in \mathcal{V}$, and $\sigma(k) := 0$ for each frozen portal $k \in F_0$. Let $\Phi : V \to V$ be the bijection fixing $v_\infty$, $c_{\mathrm{hub}}$, and every $p \in \ell_\infty$, and mapping
$$\Phi\bigl(x(i, a)\bigr) := x\bigl(i,\; (a + \sigma(i)) \bmod m\bigr) \qquad (i \in \ell_\infty,\; a \in \mathbb{Z}_m).$$
Let $H := \Phi(ER^+(q))$ be the image of $ER^+(q)$ under $\Phi$. Since $\Phi$ is a bijection, $H$ is isomorphic to $ER^+(q)$, hence $L$-regular and of diameter $2$ by Lemma 2(1).

We verify that $H \subseteq G$. Every edge of $ER^+(q)$ incident to $v_\infty$, $c_{\mathrm{hub}}$, or a portal $p_i$ maps under $\Phi$ to an edge incident to the same hub or portal in $B_i$, hence belongs to $G$ by Rule (1). For any distinct $i, j \in \ell_\infty$, an edge $\{x(i, a), x(j, b)\} \in M_{i, j}$ (with $a + b \equiv \ell_{i, j} \pmod m$) maps to $\{x(i, u), x(j, w)\}$ where $u \equiv a + \sigma(i)$ and $w \equiv b + \sigma(j) \pmod m$, so
$$u + w \equiv \ell_{i, j} + \sigma(i) + \sigma(j) \pmod m,$$
meaning $\Phi(M_{i, j}) = M_{i, j}[\sigma(i), \sigma(j)]$. Checking each pair $\{i, j\}$:
- $i, j \in F_0$: $\sigma(i) = \sigma(j) = 0$, giving $M_{i, j} \subseteq E(G)$ by Rule (2).
- $i = (v, s) \in \mathcal{V}$, $j \in F_0$: $\sigma(i) = \delta_i(c(v))$ and $\sigma(j) = 0$, giving $M_{i, j}^{(c(v))} \subseteq E(G)$ by Rule (3).
- $i = (v, s)$, $j = (v, s + 1)$: both share colour $c(v)$, giving $M_{i, j}^{(c(v), c(v))} \subseteq E(G)$ by Rule (4).
- $i = (u, 1)$, $j = (v, 1)$ with $\{u, v\} \in E_F$: since $c$ is proper, $c(u) \neq c(v)$, giving $M_{i, j}^{(c(u), c(v))} \subseteq E(G)$ by Rule (5).
- All other variable pairs: contained in $E(G)$ by Rule (6).

Thus $H \subseteq G$ is an $L$-regular spanning subgraph of diameter $2$, so $(G, L)$ is a YES-instance of `OPT-VPLm-m(2)` by Lemma 1(1). $\square$

---

## 7. Soundness

Assume throughout this section that $(G, L)$ is a YES-instance of `OPT-VPLm-m(2)`. By Lemma 1, $G$ contains an $L$-regular spanning subgraph $H = (V, E_H) \subseteq G$ of diameter $2$, satisfying the exact slack identity at every vertex $x \in V$:
$$2\bigl|E\bigl(H[N_H(x)]\bigr)\bigr| + \sum_{w \in V \setminus N_H[x]} \bigl(|N_H(x) \cap N_H(w)| - 1\bigr) = L - 1 = q. \tag{S}$$

### Proposition 6 (Block Matchings and Frozen Rigidity)

*For every pair of distinct portals $i \neq j \in \ell_\infty$, the edges of $H$ between $B_i$ and $B_j$ form a perfect matching $\pi_{i, j} : B_i \to B_j$ (with $\pi_{j, i} = \pi_{i, j}^{-1}$). Moreover, $\pi_{k, k'} = M_{k, k'}$ for all distinct frozen portals $k, k' \in F_0$.*

*Proof.* Every vertex in $\{v_\infty, c_{\mathrm{hub}}\} \cup \ell_\infty$ has degree exactly $L$ in $G$ (Rule (1)), so $L$-regularity of $H \subseteq G$ forces $H$ to contain all edges of $G$ incident to $\{v_\infty, c_{\mathrm{hub}}\} \cup \ell_\infty$. In particular, $N_H(p_j) = \{v_\infty, c_{\mathrm{hub}}\} \cup B_j$ for every $j \in \ell_\infty$, and every $x \in B_i$ has $p_i$ as its unique neighbor outside $A \setminus B_i$ (as $B_i$ is an independent set in $G$ and has no edges to $\{v_\infty, c_{\mathrm{hub}}\} \cup (\ell_\infty \setminus \{p_i\})$).

For every $x \in B_i$ and every $j \in \ell_\infty \setminus \{i\}$, since $x$ is not adjacent to $p_j$ in $H$, $\mathrm{diam}(H) = 2$ requires $N_H(x) \cap N_H(p_j) \neq \emptyset$. Because $N_H(x) \cap \{v_\infty, c_{\mathrm{hub}}\} = \emptyset$, this implies $|N_H(x) \cap B_j| \ge 1$ for each of the $q$ blocks $B_j$ ($j \neq i$). Since $\deg_H(x) = q + 1$ and $p_i \in N_H(x)$, equality holds everywhere: $|N_H(x) \cap B_j| = 1$ for all $x \in B_i$ and $j \neq i$. By symmetry between $i$ and $j$, the edges of $H$ between $B_i$ and $B_j$ form a perfect matching $\pi_{i, j}$. Finally, for distinct $k, k' \in F_0$, $G$ contains only the matching $M_{k, k'}$ between $B_k$ and $B_{k'}$ (Rule (2)), so $\pi_{k, k'} = M_{k, k'}$. $\square$

### Proposition 7 (Uniform Shift Colour on Variable-to-Frozen Edges)

*For every variable portal $i \in \mathcal{V}$ and every vertex $x = x(i, u) \in B_i$, there exists a unique colour $c_i(x) \in \{0, 1, 2\}$ such that*
$$\pi_{i, k}(x) = M_{i, k}^{(c_i(x))}(x) = M_{i, k}\bigl(g_i(x)\bigr) \qquad \forall k \in F_0,$$
*where $g_i : B_i \to B_i$ defined by $g_i(x(i, u)) := x\bigl(i,\; u - \delta_i(c_i(x(i, u))) \bmod m\bigr)$ is a bijection.*

*Proof.* Fix $i \in \mathcal{V}$ and $x = x(i, u) \in B_i$. For each frozen portal $k \in F_0$, Rule (3) and Lemma 3(1) yield a unique colour $c(x, k) \in \{0, 1, 2\}$ such that $\pi_{i, k}(x) = M_{i, k}^{(c(x, k))}(x)$. Defining the three pairwise distinct anchor points
$$x_c := x\bigl(i,\; u - \delta_i(c) \bmod m\bigr) \in B_i \qquad (c \in \{0, 1, 2\}),$$
we have $\pi_{i, k}(x) = x(k, \ell_{i, k} + \delta_i(c) - u \bmod m) = M_{i, k}(x_c)$ whenever $c(x, k) = c$.

Partition $F_0 = S_0 \sqcup S_1 \sqcup S_2$ by $S_c := \{k \in F_0 : c(x, k) = c\}$, and let $U_c := \{\pi_{i, k}(x) : k \in S_c\} \subseteq N_H(x) \cap N_{ER^+(q)}(x_c)$. Choose a majority colour $c^* \in \{0, 1, 2\}$ maximizing $|S_c|$, denote the other two colours by $c', c''$, and set
$$S_{\mathrm{maj}} := S_{c^*}, \quad U_{\mathrm{maj}} := U_{c^*}, \quad f_0 := |S_{\mathrm{maj}}|, \qquad S_{\mathrm{rem}} := S_{c'} \sqcup S_{c''}, \quad U_{\mathrm{rem}} := U_{c'} \sqcup U_{c''}, \quad r := |S_{\mathrm{rem}}|.$$
Then $f_0 + r = f = q + 1 - n$ and $3f_0 \ge f$. We will prove $r = 0$.

First, observe a **unique-neighbor property** for every vertex $w \in B_m$ ($m \in F_0$) and every $c \in \{0, 1, 2\}$: setting $d_c(w) := |N_H(w) \cap U_c|$, we claim
$$d_c(w) \le 1. \tag{U}$$
Indeed, any $y \in N_H(w) \cap U_c$ lies in $B_k$ for some $k \in S_c \subseteq F_0$ with $k \neq m$ (as $B_m$ is independent), so $\{w, y\} \in \pi_{m, k} = M_{m, k}$ by Proposition 6, while $y = M_{i, k}(x_c) \in N_{ER^+(q)}(x_c)$. Thus $y$ is a common neighbor of $w \in B_m$ and $x_c \in B_i$ in $ER^+(q)$. Because $m \in F_0$ and $i \in \mathcal{V}$ are distinct, Lemma 2(5) implies that $y = w^\perp \cap x_c^\perp$ is uniquely determined, establishing (U).

Now set $E_{00} := E(H[U_{\mathrm{maj}}])$, $E_{0, \mathrm{rem}} := E_H(U_{\mathrm{maj}}, U_{\mathrm{rem}})$, and $W_{\mathrm{frz}} := \bigl(\bigcup_{m \in F_0} B_m\bigr) \setminus N_H(x) \subseteq V \setminus N_H[x]$. Since $E_{00}$ and $E_{0, \mathrm{rem}}$ are disjoint subsets of $E(H[N_H(x)])$, the exact slack identity (S) at $x$ gives
$$2|E_{00}| + 2|E_{0, \mathrm{rem}}| + \sum_{w \in W_{\mathrm{frz}}} \bigl(|N_H(x) \cap N_H(w)| - 1\bigr) \le q. \tag{1}$$

*Step 1 (Lower bound on $2|E_{00}|$).* By Lemma 2(5), $ER^+(q)[N_{ER^+(q)}(x_{c^*}) \cap A]$ is a perfect matching of $q/2$ edges on $q$ vertices (one in each $B_j$, $j \neq i$). Exactly $(n - 1) + r$ of those $q$ vertices lie outside $U_{\mathrm{maj}}$ (one in each of the $n - 1$ portals of $\mathcal{V} \setminus \{i\}$ and $r$ portals of $S_{\mathrm{rem}}$). Deleting $(n - 1) + r$ vertices from a matching of $q/2$ edges leaves at least $q/2 - (n - 1) - r$ edges with both endpoints in $U_{\mathrm{maj}}$. By Proposition 6, every $ER^+(q)$-edge between distinct frozen blocks belongs to $H$, hence to $E_{00}$. Therefore
$$2|E_{00}| \ge q - 2(n - 1) - 2r. \tag{2}$$

*Step 2 (Lower bound from cross-colour pairs).* Consider the set $\mathcal{P} := U_{\mathrm{maj}} \times U_{\mathrm{rem}}$ of $f_0 r$ pairs. For each $(u_a, u_b) \in \mathcal{P}$ with $u_a \in B_{k_a}$ ($k_a \in S_{\mathrm{maj}}$) and $u_b \in B_{k_b}$ ($k_b \in S_c$, $c \in \{c', c''\}$), we have $k_a \neq k_b$, so by Lemma 2(5) the unique common neighbor $w(u_a, u_b) := u_a^\perp \cap u_b^\perp$ in $ER^+(q)$ lies in $B_m$ for a unique third portal $m \in \ell_\infty \setminus \{k_a, k_b\}$. Partition $\mathcal{P}$ by the location of $w = w(u_a, u_b)$:

- **Case A ($m \in \mathcal{V}$):** Note first that $m \neq i$: the unique $ER^+(q)$-neighbor of $u_a$ in $B_i$ is $x_{c^*}$, whereas the unique $ER^+(q)$-neighbor of $u_b$ in $B_i$ is $x_c \neq x_{c^*}$. Thus $m \in \mathcal{V} \setminus \{i\}$. For any fixed choice of $u_b \in U_{\mathrm{rem}}$ ($r$ choices) and $m \in \mathcal{V} \setminus \{i\}$ ($n - 1$ choices), the vertex $w = M_{k_b, m}(u_b) \in B_m$ is uniquely determined, and since $m \neq i$, $u_a \in N_{ER^+(q)}(w) \cap N_{ER^+(q)}(x_{c^*})$ is uniquely determined by Lemma 2(5) ($u_a = w^\perp \cap x_{c^*}^\perp$). Hence
  $$|\mathcal{P}_{\mathrm{A}}| \le r(n - 1).$$

- **Case B ($m \in F_0$):** At least $|\mathcal{P}_{\mathrm{B}}| \ge f_0 r - r(n - 1) = r(f_0 - n + 1)$ pairs fall in Case B. Because $k_a, k_b, m \in F_0$ are pairwise distinct frozen portals, Proposition 6 ensures that $w$ is adjacent in $H$ to both $u_a \in U_{\mathrm{maj}}$ and $u_b \in U_{\mathrm{rem}}$. Split $\mathcal{P}_{\mathrm{B}} = \mathcal{P}_{\mathrm{B1}} \sqcup \mathcal{P}_{\mathrm{B2}}$:
  - *Subcase B1 ($w \notin N_H(x)$, so $w \in W_{\mathrm{frz}}$):* Fix $w \in W_{\mathrm{frz}}$ and let $t(w) := d_{c'}(w) + d_{c''}(w) \in \{0, 1, 2\}$. If $d_{c^*}(w) = 0$, no pair in $\mathcal{P}_{\mathrm{B1}}$ maps to $w$. If $d_{c^*}(w) = 1$, at most $d_{c^*}(w) \cdot t(w) = t(w)$ pairs in $\mathcal{P}_{\mathrm{B1}}$ map to $w$, while $|N_H(x) \cap N_H(w)| \ge d_{c^*}(w) + t(w) = 1 + t(w)$, so $|N_H(x) \cap N_H(w)| - 1 \ge t(w)$. Summing over $w \in W_{\mathrm{frz}}$ gives
    $$|\mathcal{P}_{\mathrm{B1}}| \le \sum_{w \in W_{\mathrm{frz}}} \bigl(|N_H(x) \cap N_H(w)| - 1\bigr). \tag{3}$$
  - *Subcase B2 ($w \in N_H(x)$):* Since $w \in B_m$ ($m \in F_0$), we have $w = \pi_{i, m}(x) \in U_{\mathrm{maj}} \sqcup U_{\mathrm{rem}}$. Assign to $(u_a, u_b)$ the edge $e \in E_{0, \mathrm{rem}}$ defined by $e := \{w, u_b\}$ if $w \in U_{\mathrm{maj}}$, and $e := \{u_a, w\}$ if $w \in U_{\mathrm{rem}}$. For any fixed edge $e = \{v_0, v_1\} \in E_{0, \mathrm{rem}}$ ($v_0 \in U_{\mathrm{maj}}$, $v_1 \in U_{\mathrm{rem}}$):
    - if $w = v_0$ and $u_b = v_1$, then $u_a \in N_H(v_0) \cap U_{\mathrm{maj}}$, leaving at most $d_{c^*}(v_0) \le 1$ choice by (U);
    - if $w = v_1$ and $u_a = v_0$, then $u_b \in N_H(v_1) \cap U_{\mathrm{rem}}$, leaving at most $d_{c'}(v_1) + d_{c''}(v_1) \le 2$ choices by (U).
    Thus at most $3$ pairs in $\mathcal{P}_{\mathrm{B2}}$ map to each edge $e \in E_{0, \mathrm{rem}}$, yielding
    $$2|E_{0, \mathrm{rem}}| \ge \frac{2}{3}|\mathcal{P}_{\mathrm{B2}}|. \tag{4}$$

*Step 3 (Conclusion $r = 0$).* Combining (1)–(4) gives
$$q \ge \bigl(q - 2(n - 1) - 2r\bigr) + \frac{2}{3}|\mathcal{P}_{\mathrm{B2}}| + |\mathcal{P}_{\mathrm{B1}}| \ge q - 2(n - 1) - 2r + \frac{2}{3} r(f_0 - n + 1).$$
Subtracting $q$ and multiplying by $3$ yields
$$2r(f_0 - n - 2) \le 6(n - 1).$$
Since $q \ge 16n + 30$, we have $3f_0 \ge q + 1 - n \ge 15n + 31 > 12n - 3$, so $f_0 \ge 4n$. In particular $f_0 - n - 2 \ge 3n - 2 > 0$. If $r \ge 1$, then
$$2(f_0 - n - 2) \le 2r(f_0 - n - 2) \le 6(n - 1) \implies f_0 \le 4n - 1,$$
contradicting $f_0 \ge 4n$. Hence $r = 0$.

Thus $c_i(x) := c^*$ satisfies $\pi_{i, k}(x) = M_{i, k}(g_i(x))$ for every $k \in F_0$. Choosing any single frozen portal $k_0 \in F_0$ (which exists since $f = q + 1 - n > 0$), we obtain $g_i = M_{i, k_0}^{-1} \circ \pi_{i, k_0}$, a composition of two bijections, so $g_i : B_i \to B_i$ is a bijection. $\square$

### Proposition 8 (Variable–Variable Edges Respect the Induced Bijections)

*For all distinct variable portals $i \neq j \in \mathcal{V}$ and every $x \in B_i$, setting $y := \pi_{i, j}(x) \in B_j$, we have*
$$\bigl\{g_i(x),\; g_j(y)\bigr\} \in M_{i, j}.$$

*Proof.* Suppose for contradiction that $\{a, b\} \notin M_{i, j}$, where $a := g_i(x) \in B_i$ and $b := g_j(y) \in B_j$. By Proposition 7, $\pi_{i, k}(x) = M_{i, k}(a)$ and $\pi_{j, k}(y) = M_{j, k}(b)$ for every frozen portal $k \in F_0$. Let $U := \{\pi_{i, k}(x) : k \in F_0\} \subseteq N_H(x)$. Applying (2) from Proposition 7 with $r = 0$ gives
$$2\bigl|E\bigl(H[U]\bigr)\bigr| \ge q - 2(n - 1). \tag{5}$$

For each $k \in F_0$, define $w_k := \pi_{j, k}(y) = M_{j, k}(b) \in B_k$. Note that $w_k \in N_H(y)$ and the vertices $w_k$ ($k \in F_0$) are pairwise distinct (lying in distinct blocks $B_k$). Consider the unique common neighbor $u_k := a^\perp \cap w_k^\perp$ of $a \in B_i$ and $w_k \in B_k$ in $ER^+(q)$, which by Lemma 2(5) lies in $B_{m_k}$ for a unique portal $m_k \in \ell_\infty \setminus \{i, k\}$. We count the "bad" frozen portals $k \in F_0$:

1. *Portals with $w_k \in N_H[x]$:* Since $k \neq i$, $w_k \neq x$, and $w_k \in N_H(x)$ occurs if and only if $w_k = \pi_{i, k}(x) = M_{i, k}(a)$, i.e., $w_k$ is a common neighbor of $a \in B_i$ and $b \in B_j$ in $ER^+(q)$. By Lemma 2(5), $a$ and $b$ have a unique common neighbor $a^\perp \cap b^\perp$ in $ER^+(q)$, so this happens for at most **$1$** portal $k \in F_0$.
2. *Portals with $m_k \in \mathcal{V} \setminus \{i\}$:* Fix any $m \in \mathcal{V} \setminus \{i\}$. Then $u_k = M_{i, m}(a) =: u^{(m)} \in B_m$ depends only on $m$, and $w_k = M_{j, k}(b)$ must be a common neighbor of $b \in B_j$ and $u^{(m)} \in B_m$ in $ER^+(q)$.
   - If $m = j$: since $\{a, b\} \notin M_{i, j}$, we have $u^{(j)} = M_{i, j}(a) \neq b$. By Lemma 2(5), the two distinct points $u^{(j)}, b \in B_j$ have no common neighbor in $A$, so $m_k = j$ occurs for **$0$** portals $k \in F_0$.
   - If $m \in \mathcal{V} \setminus \{i, j\}$ ($n - 2$ choices): by Lemma 2(5), $u^{(m)} \in B_m$ and $b \in B_j$ have a unique common neighbor in $ER^+(q)$, which lies in at most **$1$** frozen block $B_k$.
   Hence $m_k \in \mathcal{V} \setminus \{i\}$ holds for at most $n - 2$ portals $k \in F_0$.

Thus, for at least $f - 1 - (n - 2) = (q + 1 - n) - (n - 1) = q - 2n + 2$ frozen portals $k \in F_0$, we have both $w_k \in V \setminus N_H[x]$ and $m_k \in F_0$. For every such $k$:
- $u_k = M_{i, m_k}(a) = \pi_{i, m_k}(x) \in N_H(x)$ (by Proposition 7);
- $u_k = M_{k, m_k}(w_k) = \pi_{k, m_k}(w_k) \in N_H(w_k)$ (by Proposition 6, since $m_k, k \in F_0$ are distinct);
- $u_k \in B_{m_k}$ is distinct from $y \in B_j$ (since $m_k \in F_0$ and $j \in \mathcal{V}$).

Hence $\{y, u_k\} \subseteq N_H(x) \cap N_H(w_k)$, giving $|N_H(x) \cap N_H(w_k)| - 1 \ge 1$ for at least $q - 2n + 2$ distinct vertices $w_k \in V \setminus N_H[x]$. Substituting this and (5) into the exact slack identity (S) at $x$ yields
$$q \ge (q - 2n + 2) + (q - 2n + 2) = 2q - 4n + 4,$$
contradicting $q \ge 16n + 30 > 4n - 4$. Therefore $\{g_i(x), g_j(y)\} \in M_{i, j}$. $\square$

### Proposition 9 (Extraction of a Proper $3$-Coloring)

*If $(G, L)$ is a YES-instance of `OPT-VPLm-m(2)`, then $F$ admits a proper $3$-coloring.*

*Proof.* For each variable portal $i \in \mathcal{V}$ and each $a \in \mathbb{Z}_m$, define the pulled-back colour
$$\tilde{c}_i(a) := c_i\bigl(g_i^{-1}(x(i, a))\bigr) \in \{0, 1, 2\}.$$
Setting $x(i, u) := g_i^{-1}(x(i, a))$, the definition of $g_i$ in Proposition 7 gives $u - \delta_i(\tilde{c}_i(a)) \equiv a \pmod m$, i.e.,
$$g_i^{-1}\bigl(x(i, a)\bigr) = x\bigl(i,\; a + \delta_i(\tilde{c}_i(a)) \bmod m\bigr).$$

Now let $i \neq j \in \mathcal{V}$ be any two distinct variable portals and let $a \in \mathbb{Z}_m$. Set $b := (\ell_{i, j} - a) \bmod m$, so $\{x(i, a), x(j, b)\} \in M_{i, j}$. Putting $x := g_i^{-1}(x(i, a))$ and $y := \pi_{i, j}(x)$, Proposition 8 gives $\{g_i(x), g_j(y)\} \in M_{i, j}$. Since $g_i(x) = x(i, a)$ and $M_{i, j}$ is a matching, $g_j(y) = x(j, b)$ and thus $y = g_j^{-1}(x(j, b))$. Consequently, the edge $\{x, y\} \in E(H) \subseteq E(G)$ is
$$\Bigl\{x\bigl(i,\; a + \delta_i(\tilde{c}_i(a)) \bmod m\bigr),\; x\bigl(j,\; b + \delta_j(\tilde{c}_j(b)) \bmod m\bigr)\Bigr\} \in M_{i, j}^{(\tilde{c}_i(a),\; \tilde{c}_j(b))}.$$
Because the nine shifted matchings $M_{i, j}^{(c_1, c_2)}$ are pairwise edge-disjoint by Lemma 3(2), the pair $(\tilde{c}_i(a), \tilde{c}_j(\ell_{i, j} - a \bmod m))$ must be among the allowed colour pairs included in $E(G)$ between $B_i$ and $B_j$:

1. For each vertex $v \in [n_0]$ and each $s \in \mathbb{Z}_4$, Rule (4) includes only diagonal matchings between $(v, s)$ and $(v, s + 1)$, so
   $$\tilde{c}_{v, s}(a) = \tilde{c}_{v, s+1}\bigl(\ell_{(v, s), (v, s+1)} - a \bmod m\bigr) \qquad \forall a \in \mathbb{Z}_m.$$
   By Lemma 4, $\tilde{c}_{v, 1}$ is constant on $\mathbb{Z}_m$; denote its constant value by $c(v) \in \{0, 1, 2\}$.
2. For each edge $\{u, v\} \in E_F$, Rule (5) includes only off-diagonal matchings between $i = (u, 1)$ and $j = (v, 1)$. Evaluating at $a = 0$ yields
   $$c(u) = \tilde{c}_{u, 1}(0) \neq \tilde{c}_{v, 1}(\ell_{i, j} \bmod m) = c(v).$$

Hence $c : [n_0] \to \{0, 1, 2\}$ is a proper $3$-coloring of $F$. $\square$

*Proof of Theorem 1.* Combine Proposition 1 (`OPT-VPLm-m(2)` $\in$ `NP`), the deterministic polynomial-time reduction of Section 5, Proposition 5 (completeness), and Proposition 9 (soundness), using `NP`-completeness of `3-COLORING`. $\square$

---

## Scope and Non-Claims

- **Exact problem proved:** Theorem 1 proves `NP`-completeness of the exact decision problem `OPT-VPLm-m(2)` of Gerstel, Cidon, and Zaks (*CJTCS* 1996, Article 3, Appendix A.2, p. 32), with unbounded stretch factor ($\mu = \infty$) and shared per-vertex routing-table load $L(v) = |\{\psi \in E_\Psi : v \in V(I(\psi))\}|$.
- **Extension to $h > 2$:** The remark extending `NP`-completeness to all integers $h > 0$ invokes Lemma 13 and Lemma 14 of Gerstel, Cidon, and Zaks (1996) without independently re-proving their $h \to h + 2$ reduction.
- **Excluded models and classes:** We make no claim regarding bounded-stretch variants ($\mu < \infty$), the separate per-link **edge-load** VPL model studied in Gerstel, Cidon, and Zaks (*IEEE/ACM Trans. Networking* 4(6):873–884, 1996), or restricted physical topologies (such as trees, rings, grids, or planar graphs — our reduction graphs are dense of order $N = \Theta(n_0^4)$ and degree $\Theta(n_0^2)$).
- **Verification status:** The proof is a self-contained mathematical argument supported by exact pure-integer computational checks of all finite-field, projective-geometry, coset, Sidon-shift, and concrete-completeness components; it has not been formally mechanized in Lean 4 or subjected to external peer review.

---

## Computational Verification

The standalone pure-integer verification script [verify.py](verify.py) (importing only `ast` and `sys`, with an internal AST audit enforcing zero floating-point/complex constants and zero division/modulo/power/bitwise operators) independently verifies the structural lemmas of the proof:

1. **Augmented polarity graph $ER^+(q)$ (Lemma 2):** Exact construction of $ER^+(q)$ via bit-tuple $\mathbb{F}_{2^r}$ arithmetic for $q \in \{2, 4, 8, 16\}$ ($N \in \{8, 22, 74, 274\}$, $L = q + 1$), verifying $L$-regularity, diameter $2$, the exact slack identity $q$ at every vertex, projective-to-affine matching equivalence, and unique common neighbors in third blocks for all inter-block pairs ($q \le 8$).
2. **Coset cross-ratio gadget (Lemma 4):** Exact verification over $q \in \{8, 16, 32, 64\}$ that $\mathbb{F}_q$ partitions into $q/4$ disjoint cosets of $V_0 = \{0, 1, g, 1 + g\}$, that every coset satisfies $\ell_{4, 1} - \ell_{3, 4} + \ell_{2, 3} - \ell_{1, 2} \equiv -2 \pmod m$, and that $a \mapsto a - 2 \pmod m$ traverses all $m$ elements of $\mathbb{Z}_m$ in a single cycle.
3. **Sidon shift sets and soundness bounds (Lemma 3, Propositions 7–8):** Exhaustive check across $n_0 \in \{1, \dots, 8\}$ ($n \in \{4, \dots, 32\}$, $q \in \{256, \dots, 16384\}$) that all $9$ pairwise sums $\delta_i(c_1) + \delta_j(c_2) \bmod m$ are distinct for every $1 \le i < j \le n$, together with the exact integer soundness inequalities $2(q + 1 - n) > 24n - 6$ and $q > 4n - 4$.
4. **Concrete completeness and adversarial mutations:** Explicit construction of the reduction graph $G$ for $K_2$ on $ER^+(16)$ ($N = 274$, $L = 17$), verifying that all $6$ proper $3$-colorings produce $L$-regular diameter-$2$ spanning subgraphs $H(c) \subseteq G$, that improper colourings are blocked, and that $2$ adversarial mutations (a single matching swap and a single edge deletion) violate diameter $2$.

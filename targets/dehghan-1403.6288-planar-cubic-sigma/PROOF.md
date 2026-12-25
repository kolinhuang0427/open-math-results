# Complexity of Sigma Partitioning for Planar 3-Regular Graphs

**Target:** `arXiv:1403.6288v7` (*Discrete Mathematics & Theoretical Computer Science* **20**(2):19, 2018, pp. 1–14, `doi:10.23638/dmtcs-20-2-19`, Section 4, p. 13).

## Main Theorem

**Theorem 1.** *Let $G$ be a simple, connected, planar $3$-regular graph.*
1. *Deciding whether $\sigma(G) = 2$ (equivalently, whether $\eta(G) = 2$) is $\mathbf{NP}$-complete.*
2. *Computing $\sigma(G)$ is $\mathbf{NP}$-hard (in fact $\mathbf{NP}$-equivalent, since $\sigma(K_4) = 4$ and $\sigma(G) \in \{2, 3\}$ for every connected planar $3$-regular graph $G \ne K_4$).*
3. *Deciding whether $\sigma(G) = \chi(G)$ is $\mathbf{coNP}$-complete.*

*(Explicit non-claims: our constructed graphs are simple, connected, planar, $3$-regular, and contain triangles; we do not assert hardness for $2$-connected, $3$-connected, or triangle-free planar $3$-regular graphs, nor for bipartite planar $3$-regular graphs.)*

---

## 1. Preliminaries and Bounds for $3$-Regular Graphs

Throughout, all graphs are finite, simple, and undirected. For a vertex coloring $c : V(G) \to \{0, 1\}$, write
$$s_c(v) := \sum_{w \in N_G(v)} c(w) \in \{0, 1, 2, 3\}.$$
We call $c$ *valid* if $s_c(u) \ne s_c(v)$ for every edge $uv \in E(G)$.

**Lemma 1 (Equivalence and Brooks bound).** *Let $G$ be a simple $3$-regular graph with at least one edge.*
1. *$\sigma(G) \ge 2$.*
2. *$\sigma(G) = 2 \iff \eta(G) = 2 \iff$ there exists a valid coloring $c : V(G) \to \{0, 1\}$.*
3. *If $c : V(G) \to \{0, 1\}$ is valid, then its complement $\bar{c}(v) := 1 - c(v)$ is also valid.*
4. *$\sigma(G) \le \chi(G)$. Hence if $G$ is connected, $\sigma(K_4) = 4$, and for every connected $G \ne K_4$ we have $\sigma(G) \in \{2, 3\}$.*

*Proof.*
(1) Under a $1$-part partition $\{V(G)\}$, every vertex has $3$ neighbors in $V(G)$, so no edge is distinguished.
(2) A $2$-partition $P_0 \sqcup P_1 = V(G)$ corresponds to $c : V(G) \to \{0, 1\}$ via $P_i = c^{-1}(i)$. Since every vertex has degree $3$, $|N(u) \cap P_0| = 3 - s_c(u)$, so $u$ and $v$ differ in neighbor count in at least one of $P_0, P_1$ iff $s_c(u) \ne s_c(v)$. In any valid $c$, neither $P_0$ nor $P_1$ can be empty (otherwise $s_c$ is constant on all vertices, contradicting the existence of an edge). Setting $\ell(v) = 1 + c(v) \in \{1, 2\}$ gives $\sum_{w \sim v} \ell(w) = 3 + s_c(v)$, so $\ell$ is a lucky $2$-labeling iff $c$ is valid.
(3) Since $G$ is $3$-regular, $s_{\bar{c}}(v) = 3 - s_c(v)$, so $s_{\bar{c}}(u) \ne s_{\bar{c}}(v) \iff s_c(u) \ne s_c(v)$.
(4) In any proper coloring, adjacent vertices $u, v$ have distinct colors; $u$ has $0$ neighbors of color $c(u)$ while $v$ has at least $1$ (namely $u$), so the color classes form a sigma partitioning, giving $\sigma(G) \le \chi(G)$. For $K_4$, any two distinct vertices share the same remaining two neighbors, so they must lie in different parts of any sigma partitioning, giving $\sigma(K_4) = 4$. For connected $3$-regular $G \ne K_4$, Brooks' theorem gives $\chi(G) \le 3$, so $2 \le \sigma(G) \le 3$. $\square$

In particular, deciding $\sigma(G) = 2$ (and $\eta(G) = 2$) is in $\mathbf{NP}$: a witness $c : V(G) \to \{0, 1\}$ can be checked in $O(|V(G)| + |E(G)|)$ time.

---

## 2. Planar Subcubic Gadgets

Each gadget is a planar graph in which every *internal* vertex has degree $3$ and every *port* vertex has degree $2$ (lying on the outer face), designed to receive exactly one external edge belonging to a *D-wire* (defined in Lemma 2). For a port vertex $p$ attached to a D-wire carrying color $c(p)$, the external neighbor has color $1 - c(p)$ and neighbor sum $1 + c(p)$. We therefore say that a $2$-coloring $c$ of a gadget $H$ with port set $P$ is *port-valid* if:
- setting $s_c^{\mathrm{ext}}(v) := \sum_{w \in N_H(v)} c(w) + \mathbf{1}_{v \in P}(1 - c(v))$, we have $s_c^{\mathrm{ext}}(u) \ne s_c^{\mathrm{ext}}(v)$ for every edge $uv \in E(H)$, and
- $s_c^{\mathrm{ext}}(p) \ne 1 + c(p)$ for every port $p \in P$.

### Lemma 2 (D-wire $D(u, v)$)
Form the *diamond* $D(u, v)$ on four fresh vertices $a, b, c, d$ with edges $\{ua, ab, ac, bc, bd, cd, dv\}$ (so $a, d$ join to the external endpoints $u, v$).
1. $D(u, v)$ is simple and planar; the rotation system $a:[u,b,c]$, $b:[a,d,c]$, $c:[a,b,d]$, $d:[b,v,c]$ embeds it in a disk with $u, v$ on the outer boundary, and $a, b, c, d$ all have degree $3$.
2. In any $2$-coloring of $G$ containing $D(u, v)$ such that the five internal edges $\{ab, ac, bc, bd, cd\}$ are distinguished, the tuple $(c(u), c(v), c(a), c(d), s_c(a), s_c(d))$ belongs to
   $$\{(0, 0, 1, 1, 1, 1),\; (1, 1, 0, 0, 2, 2)\}.$$
   Conversely, for each $z \in \{0, 1\}$, setting $c(u) = c(v) = z$, $c(a) = c(d) = 1 - z$, $c(b) = 0$, $c(c) = 1$ distinguishes all five internal edges and yields $s_c(a) = s_c(d) = 1 + z$.

*Proof.* Note that $s_c(b) = c(a) + c(d) + c(c)$ and $s_c(c) = c(a) + c(d) + c(b)$. Since $bc$ is an edge, $s_c(b) \ne s_c(c)$, hence $c(b) \ne c(c)$, so $\{c(b), c(c)\} = \{0, 1\}$ and $c(b) + c(c) = 1$. Consequently,
$$s_c(a) = c(u) + 1, \qquad s_c(d) = c(v) + 1, \qquad \{s_c(b), s_c(c)\} = \{c(a) + c(d),\; c(a) + c(d) + 1\}.$$
The four edges $ab, ac, bd, cd$ forbid both $s_c(a)$ and $s_c(d)$ from lying in $\{c(a) + c(d),\; c(a) + c(d) + 1\}$. Since all sums lie in $\{0, 1, 2, 3\}$:
- If $c(a) + c(d) = 0$ (i.e., $c(a) = c(d) = 0$), the forbidden set is $\{0, 1\}$, forcing $s_c(a) = s_c(d) = 2$ and hence $c(u) = c(v) = 1$.
- If $c(a) + c(d) = 1$, the forbidden set is $\{1, 2\}$, which contains $c(u) + 1 \in \{1, 2\}$ — impossible!
- If $c(a) + c(d) = 2$ (i.e., $c(a) = c(d) = 1$), the forbidden set is $\{2, 3\}$, forcing $s_c(a) = s_c(d) = 1$ and hence $c(u) = c(v) = 0$.

Conversely, for $z \in \{0, 1\}$, $c(u)=c(v)=z$, $c(a)=c(d)=1-z$, $c(b)=0$, $c(c)=1$ gives $s_c(a)=s_c(d)=1+z$ and $\{s_c(b), s_c(c)\}=\{2-2z, 3-2z\}$ ($z=0$: $1$ vs $\{2,3\}$; $z=1$: $2$ vs $\{0,1\}$), distinguishing all five internal edges. $\square$

In particular, attaching a D-wire to a degree-$2$ port $p$ of a gadget $H$ (replacing the external edge at $p$ with the endpoint $a$ of $D(p, w)$) imposes **exactly** the port-validity conditions $c(w) = c(p)$ and $s_c^{\mathrm{ext}}(p) \ne 1 + c(p)$. Note also that replacing a single edge between two vertices by a D-wire preserves simplicity, planarity, and all existing vertex degrees, and we may connect **two parallel D-wires** between the same pair of vertices without creating parallel edges or crossings.

### Lemma 3 (3-way splitter and NOT-module $N(p, t)$)
1. **3-way splitter:** A vertex $x$ incident to three D-wires carrying values $z_1, z_2, z_3$ has degree $3$ and is valid iff $z_1 = z_2 = z_3 = c(x)$. Indeed, Lemma 2 forces $z_i = c(x)$ and gives each D-wire neighbor $a_i$ color $1 - c(x)$ and sum $1 + c(x)$, while $s_c(x) = 3(1 - c(x)) \ne 1 + c(x)$ holds for both $c(x) = 0$ ($3 \ne 1$) and $c(x) = 1$ ($0 \ne 2$).
2. **NOT-core:** If vertices $u, v$ are joined by an edge $uv$ and each is incident to two D-wires carrying $x = c(u)$ and $y = c(v)$ respectively, then all incident edges are distinguished iff $y = 1 - x$. Indeed, $s_c(u) = 2(1-x) + y$ and $s_c(v) = 2(1-y) + x$:
   - if $x = y$, then $s_c(u) = s_c(v) = 2 - x$, violating edge $uv$;
   - if $x \ne y$ (so $y = 1 - x$), then $s_c(u) = 3(1-x) \ne 3x = s_c(v)$ and $s_c(u) = 3(1-x) \ne 1+x$ (and symmetrically for $v$), satisfying every incident edge.
3. **NOT-module $N(p, t)$:** Given a port $p$ (degree $2$ inside a gadget $H$), introduce four fresh vertices $s, u, v, t$ and five D-wires: $D(p, s)$, two parallel D-wires $D_1(s, u), D_2(s, u)$, the edge $uv$, and two parallel D-wires $D_1(v, t), D_2(v, t)$. (Total: $24$ fresh vertices.) Then:
   - $N(p, t)$ is simple and planar (the two parallel D-wires enclose empty-interior faces), every vertex in $\{s, u, v\}$ and every diamond vertex has degree $3$, $p$ receives $1$ edge (making its degree $3$), and $t$ has degree $2$ (on the outer boundary, ready for $1$ external D-wire).
   - Assuming $t$ receives one external D-wire carrying value $w$, the internal edges of $N(p, t)$ (together with its boundary edges at $p, t$) are valid iff $w = c(t) = 1 - c(p)$ (with $s_c(p) \ne 1 + c(p)$ and $s_c(t) = 3(1 - c(t)) \ne 1 + c(t)$).

*Proof of (3).* Immediate from Lemma 2 and parts (1)–(2): $D(p,s), D_1(s,u), D_2(s,u)$ force $c(p) = c(s) = c(u)$ with $s_c(s) = 3(1-c(s)) \ne 1+c(s)$; $D_1(v,t), D_2(v,t)$ and the external D-wire at $t$ force $c(v) = c(t) = w$ with $s_c(t) = 3(1-c(t)) \ne 1+c(t)$; the NOT-core edge $uv$ enforces $c(v) = 1 - c(u)$, i.e., $w = 1 - c(p)$. (Verified exhaustively in `verify.py`.) $\square$

### Lemma 4 (Free $1$-port cap $K_4^-$)
Subdivide one outer edge $(0, 1)$ of $K_4$ on $\{0, 1, 2, 3\}$ with a port vertex $4$, giving $K_4^-$ on $\{0, 1, 2, 3, 4\}$ with edges $\{40, 41, 02, 03, 12, 13, 23\}$. Then $K_4^-$ is simple, planar with port $4$ on the outer face, has degrees $\deg(4)=2$ and $\deg(0)=\deg(1)=\deg(2)=\deg(3)=3$, and admits a port-valid $2$-coloring for **both** $c(4) = 0$ and $c(4) = 1$.

*Proof.* Concrete port-valid colorings (with external D-wire neighbor having color $1 - c(4)$ and sum $1 + c(4)$):
- $c(4) = 0$: set $(c_0, c_1, c_2, c_3, c_4) = (1, 1, 0, 1, 0)$. This gives $(s^{\mathrm{ext}}_0, s^{\mathrm{ext}}_1, s^{\mathrm{ext}}_2, s^{\mathrm{ext}}_3, s^{\mathrm{ext}}_4) = (1, 1, 3, 2, 3)$, so port $4$ satisfies $s^{\mathrm{ext}}_4 = 3 \ne 1 = 1 + c_4$, and every edge is distinguished ($40, 41: 3 \ne 1$; $02, 12: 1 \ne 3$; $03, 13: 1 \ne 2$; $23: 3 \ne 2$).
- $c(4) = 1$: take the complement $\bar{c} = (0, 0, 1, 0, 1)$, which gives $s^{\mathrm{ext}}_{\bar{c}} = (2, 2, 0, 1, 0)$, port $4$ satisfies $0 \ne 2$, and every edge is distinguished since $s^{\mathrm{ext}}_{\bar{c}}(v) = 3 - s^{\mathrm{ext}}_c(v)$. $\square$

### Lemma 5 (Core $8$-vertex gadget $T_{139}$)
Let $T_{139}$ be the graph on vertex set $\{0, 1, 2, 3, 4, 5, 6, 7\}$ with edge set
$$E(T_{139}) = \{06, 07, 15, 16, 24, 25, 34, 37, 45, 67\}$$
and port set $P = \{0, 1, 2, 3\}$.
1. $T_{139}$ is simple, has degrees $\deg(0)=\deg(1)=\deg(2)=\deg(3)=2$ and $\deg(4)=\deg(5)=\deg(6)=\deg(7)=3$, and is planar with rotation system
   $$0:[7,6],\; 6:[0,7,1],\; 1:[6,5],\; 5:[1,4,2],\; 2:[5,4],\; 4:[2,5,3],\; 3:[4,7],\; 7:[3,6,0],$$
   whose $4$ faces are $[0,7,3,4,2,5,1,6]$ (outer face, containing the ports in cyclic order $(0,3,2,1)$), $[0,6,7]$, $[6,1,5,4,3,7]$, and $[5,2,4]$ ($V - E + F = 8 - 10 + 4 = 2$).
2. A port assignment $(p_0, p_1, p_2, p_3) \in \{0, 1\}^4$ extends to a port-valid $2$-coloring of $T_{139}$ if and only if
   $$p_0 + p_2 = p_1 + p_3,$$
   i.e., $(p_0, p_1, p_2, p_3) \in \{(0,0,0,0),\; (0,0,1,1),\; (0,1,1,0),\; (1,0,0,1),\; (1,1,0,0),\; (1,1,1,1)\}$.

*Proof.* (1) Immediate by inspection (an $8$-cycle $0\text{-}6\text{-}1\text{-}5\text{-}2\text{-}4\text{-}3\text{-}7\text{-}0$ with two non-crossing interior chords $45$ and $67$).
(2) Denote $a = c(4)$, $b = c(5)$, $d = c(6)$, $e = c(7)$, and let $p_i = c(i)$ for $i \in \{0,1,2,3\}$. The external sums are:
- Ports: $s_0 = d + e + (1-p_0)$, $s_1 = b + d + (1-p_1)$, $s_2 = a + b + (1-p_2)$, $s_3 = a + e + (1-p_3)$. The port conditions $s_i \ne 1 + p_i$ are equivalent to $d + e \ne 2p_0$, $b + d \ne 2p_1$, $a + b \ne 2p_2$, and $a + e \ne 2p_3$.
- Internals: $s_4 = b + p_2 + p_3$, $s_5 = a + p_1 + p_2$, $s_6 = e + p_0 + p_1$, $s_7 = d + p_0 + p_3$.

The automorphism group of $T_{139}$ fixing $\{0,1,2,3\}$ setwise is the Klein-$4$ group
$$\langle (1\,3)(4\,5)(6\,7),\; (0\,2)(4\,7)(5\,6) \rangle.$$
Together with global complement $c \mapsto 1 - c$, it partitions the $10$ tuples violating $p_0 + p_2 = p_1 + p_3$ into exactly $3$ orbits: $\{(0,0,0,1), (0,1,0,0), (1,0,1,1), (1,1,1,0)\}$, $\{(0,0,1,0), (0,1,1,1), (1,0,0,0), (1,1,0,1)\}$, and $\{(0,1,0,1), (1,0,1,0)\}$. All three representatives are impossible:
1. **$(p_0, p_1, p_2, p_3) = (0, 0, 0, 1)$:** Port conditions give $d+e \ge 1$, $a+e \le 1$, and $s_0 = d+e+1$, $s_2 = a+b+1$, $s_4 = b+1$, $s_7 = d+1$. Edge $24$ forces $a+b+1 \ne b+1$, so $a = 1$. Then $a+e \le 1$ forces $e = 0$, and $d+e \ge 1$ forces $d = 1$. Hence $s_0 = 2 = s_7$, violating edge $07$.
2. **$(p_0, p_1, p_2, p_3) = (0, 0, 1, 0)$:** Port conditions give $b+d \ge 1$, $a+e \ge 1$, and $s_2 = a+b$, $s_4 = b+1$, $s_5 = a+1$. Edge $25$ forces $a+b \ne a+1$, so $b = 0$. Then $b+d \ge 1$ forces $d = 1$; edge $15$ ($b+d+1 \ne a+1$) then forces $a = 0$. Hence $s_4 = 1 = s_5$, violating edge $45$.
3. **$(p_0, p_1, p_2, p_3) = (0, 1, 0, 1)$:** Port conditions give $d+e \ge 1$, $a+e \le 1$, and $s_0 = d+e+1$, $s_2 = a+b+1$, $s_4 = b+1$, $s_7 = d+1$. Edge $24$ forces $a = 1$; then $a+e \le 1$ forces $e = 0$, and $d+e \ge 1$ forces $d = 1$. Hence $s_0 = 2 = s_7$, violating edge $07$.

For sufficiency, explicit port-valid colorings $(p_0, p_1, p_2, p_3, a, b, d, e)$ for three representatives are:
- $(0,0,0,0,0,1,0,1)$: sums $(s_0,\dots,s_7) = (2,2,2,2,1,0,1,0)$, ports $\ne (1,1,1,1)$, all $10$ edges valid.
- $(0,0,1,1,0,0,1,1)$: sums $(s_0,\dots,s_7) = (3,2,0,1,2,1,1,2)$, ports $\ne (1,1,2,2)$, all $10$ edges valid.
- $(0,1,1,0,0,0,1,1)$: sums $(s_0,\dots,s_7) = (3,1,0,2,1,2,2,1)$, ports $\ne (1,2,2,1)$, all $10$ edges valid.

The remaining three tuples $(1,1,1,1)$, $(1,1,0,0)$, and $(1,0,0,1)$ follow by global complement $c \mapsto 1 - c$ (which replaces each $s_v$ by $3 - s_v$). All $2^8 = 256$ assignments are also checked exhaustively in `verify.py`. $\square$

---

## 3. Clause and Component-Bridge Gadgets

### Lemma 6 (2-in-4 clause gadget $C_c$)
Start with $T_{139}$ on ports $(p_0, p_1, p_2, p_3)$ and attach NOT-modules $N(p_0, q_0)$ and $N(p_2, q_2)$ (Lemma 3(3)) to ports $p_0$ and $p_2$. Set $q_1 := p_1$ and $q_3 := p_3$.
1. $C_c$ has $8 + 24 + 24 = 56$ vertices, is simple and planar with the four degree-$2$ ports $(q_0, q_1, q_2, q_3)$ lying on the outer face in cyclic order $(q_0, q_3, q_2, q_1)$, and all $52$ internal vertices have degree $3$.
2. A port assignment $(w_0, w_1, w_2, w_3) \in \{0, 1\}^4$ extends to a port-valid $2$-coloring of $C_c$ if and only if
   $$w_0 + w_1 + w_2 + w_3 = 2.$$

*Proof.* (1) Immediate from Lemmas 3(3) and 5(1), since attaching $N(p_0, q_0)$ and $N(p_2, q_2)$ into the outer face at $p_0$ and $p_2$ preserves planarity and the cyclic order of the four ports.
(2) By Lemma 3(3), $N(p_0, q_0)$ and $N(p_2, q_2)$ impose $c(p_0) = 1 - w_0$ and $c(p_2) = 1 - w_2$ (with valid boundary sums at $p_0, p_2, q_0, q_2$), while $c(p_1) = w_1$ and $c(p_3) = w_3$. By Lemma 5(2), $T_{139}$ admits a port-valid extension iff
$$(1 - w_0) + (1 - w_2) = w_1 + w_3 \iff w_0 + w_1 + w_2 + w_3 = 2.$$
Notice this constraint is completely symmetric in $(w_0, w_1, w_2, w_3)$, so the cyclic ordering of the four incident variable edges around a clause vertex does not affect the constraint! $\square$

### Lemma 7 (Component bridge gadget $B$)
Suppose $G_1$ and $G_2$ are disjoint simple, connected, planar $3$-regular graphs, each containing a D-wire on its outer face: $D(u_1, v_1)$ in $G_1$ and $D(u_2, v_2)$ in $G_2$. Subdivide each D-wire by replacing its $4$ diamond vertices with a $3$-way splitter $s_i$ connected via $D(u_i, s_i)$, $D(s_i, v_i)$, and $D(s_i, r_i)$ (drawn in the outer face), where $r_1, r_2$ are fresh $3$-way splitters. Place a fresh copy of $T_{139}$ in the outer face and connect $r_1$ to adjacent ports $p_0, p_1$ via two D-wires $D(r_1, p_0), D(r_1, p_1)$, and $r_2$ to adjacent ports $p_2, p_3$ via two D-wires $D(r_2, p_2), D(r_2, p_3)$.
1. The resulting graph $G'$ is simple, connected, planar, and $3$-regular (and still contains triangles).
2. $\sigma(G') = 2 \iff \sigma(G_1) = 2$ and $\sigma(G_2) = 2$.

*Proof.* (1) Each added vertex has degree $3$, no parallel edges are created (each connection uses a distinct $4$-vertex diamond), and placing $r_1$ adjacent to the boundary arc $p_0\text{-}6\text{-}p_1$ and $r_2$ adjacent to $p_2\text{-}4\text{-}p_3$ of the outer face of $T_{139}$ embeds the bridge without crossings between the outer faces of $G_1$ and $G_2$.
(2) By Lemmas 2 and 3(1), $c(p_0) = c(p_1) = c(r_1) = c(s_1) = c(u_1) = c(v_1)$ and $c(p_2) = c(p_3) = c(r_2) = c(s_2) = c(u_2) = c(v_2)$. For *every* pair $(c(u_1), c(u_2)) \in \{0, 1\}^2$, we have
$$c(p_0) + c(p_2) = c(u_1) + c(u_2) = c(p_1) + c(p_3),$$
so by Lemma 5(2) the bridge $T_{139}$ admits a port-valid extension for all $4$ pairs $(c(u_1), c(u_2))$! Moreover, the original D-wire constraints on $u_i, v_i$ ($c(u_i) = c(v_i)$, $s_c(u_i) \ne 1 + c(u_i)$, $s_c(v_i) \ne 1 + c(v_i)$) are unchanged. Thus valid $2$-colorings of $G'$ restrict to valid $2$-colorings of $G_1$ and $G_2$, and any pair of valid $2$-colorings of $G_1$ and $G_2$ extends to a valid $2$-coloring of $G'$. $\square$

---

## 4. Polynomial-Time Reduction and Proof of Theorem 1

We reduce from **Monotone Planar 2-in-4-SAT**, proved $\mathbf{NP}$-complete by Kára, Kratochvíl, and Wood (*Discrete Math. Theor. Comput. Sci.* **9**(1):193–202, 2007, `doi:10.46298/dmtcs.383`, Lemma 3; open-access PDF verified at `hal-00966505`):
- **Instance:** A monotone CNF formula $\Phi = (X, C)$ in which every clause $c \in C$ contains exactly $4$ distinct unnegated variables, and the bipartite incidence graph $H_\Phi$ (vertex set $X \cup C$, edge $\{x, c\}$ iff $x \in c$) is planar.
- **Question:** Does there exist $\tau : X \to \{0, 1\}$ such that $\sum_{x \in c} \tau(x) = 2$ for every $c \in C$?

*(We may assume without loss of generality that $C \ne \emptyset$ and every variable $x \in X$ occurs in at least one clause, since isolated variables do not affect satisfiability and $C = \emptyset$ is trivially satisfiable — map it to the fixed $14$-vertex graph $G_\emptyset$ formed by joining two $K_4^-$ caps (Lemma 4) via a D-wire $D(4, 9)$ (Lemma 2), which is simple, connected, planar, $3$-regular, triangle-containing, and satisfies $\sigma(G_\emptyset) = 2$ (by taking $c(4) = c(9) = 0$ in Lemma 4) and $\chi(G_\emptyset) = 3$ (by Brooks' theorem, since $G_\emptyset \ne K_4$ contains triangles), ensuring Parts (1)–(3) hold uniformly for $C = \emptyset$ as well.)*

**Construction.** Compute a planar embedding of $H_\Phi$ in linear time (e.g., Hopcroft–Tarjan / Boyer–Myrvold). Build a graph $G_\Phi^0$ from this embedding as follows:
1. **Clauses:** Replace each clause vertex $c \in C$ by a copy of the $56$-vertex clause gadget $C_c$ (Lemma 6), aligning its four outer ports $(q_0, q_1, q_2, q_3)$ with the four incident edges of $c$ in the planar embedding (in matching cyclic order).
2. **Variables:** For each variable $x \in X$ of degree $d = \deg_{H_\Phi}(x) \ge 1$, let $q^{(1)}, \dots, q^{(d)}$ be the clause ports corresponding to the edges incident to $x$ in their cyclic order around $x$:
   - If $d = 1$: attach a free $1$-port cap $K_4^-$ (Lemma 4) to $q^{(1)}$ via one D-wire.
   - If $d = 2$: connect $q^{(1)}$ and $q^{(2)}$ directly by one D-wire $D(q^{(1)}, q^{(2)})$.
   - If $d = 3$: replace $x$ by a single fresh $3$-way splitter vertex $x_1$ and attach $q^{(1)}, q^{(2)}, q^{(3)}$ by D-wires in cyclic order.
   - If $d \ge 4$: replace $x$ by a path (comb) of $d - 2$ fresh $3$-way splitter vertices $x_1, \dots, x_{d-2}$ joined by D-wires $D(x_i, x_{i+1})$ ($1 \le i \le d - 3$), and attach the $d$ clause ports by D-wires in cyclic order: $D(x_1, q^{(1)})$, $D(x_1, q^{(2)})$, $D(x_i, q^{(i+1)})$ for $2 \le i \le d - 3$, and $D(x_{d-2}, q^{(d-1)})$, $D(x_{d-2}, q^{(d)})$.
3. **Connectivity:** Each connected component of $G_\Phi^0$ is simple, planar, $3$-regular, and contains at least one clause gadget $C_c$ (hence D-wires — and triangles! — on the boundary of its faces; by stereographic projection on $S^2$, choose an embedding of each component placing one such D-wire on its outer face). If $G_\Phi^0$ has $r \ge 2$ connected components, repeatedly join two components along their outer faces using $r - 1$ bridge gadgets $B$ (Lemma 7), producing a single connected graph $G_\Phi$.

*(Note on size and time: each clause uses $56$ vertices, each incidence edge uses $4$ vertices, each variable uses at most $\max(5, d-2)$ vertices, and each bridge adds $-8 + 2 + 2 + 40 + 8 = 44$ net vertices. Total size is $O(|X| + |C|)$ and construction runs in polynomial time.)*

**Properties of $G_\Phi$.**
- **Simple:** No loops or parallel edges are introduced in any gadget or connection (each incidence edge is a $4$-vertex diamond, each parallel pair of D-wires in $N(p, t)$ or $B$ uses vertex-disjoint diamonds, and $H_\Phi$ is simple).
- **Connected & $3$-regular:** Every internal vertex of every gadget and every splitter has degree $3$; every clause port $q_i$ (degree $2$ in $C_c$) and every $K_4^-$ port (degree $2$ in $K_4^-$) receives exactly one D-wire; bridging produces a single connected component.
- **Planar:** Every gadget embeds inside a small disk around its vertex of $H_\Phi$ with ports in the exact cyclic order of the planar embedding of $H_\Phi$; each edge of $H_\Phi$ becomes a planar D-wire; and bridges are drawn strictly inside the outer face uniting the components.
- **Triangle present ($\chi(G_\Phi) = 3$):** Every D-wire contains a triangle $abc$. Since $G_\Phi$ is connected, $3$-regular, and $|V(G_\Phi)| \ge 56 > 4$, Brooks' theorem gives $\chi(G_\Phi) = 3$.

**Correctness ($\Phi$ is $2$-in-$4$ satisfiable $\iff \sigma(G_\Phi) = 2$).**
- **($\Rightarrow$)** Suppose $\tau : X \to \{0, 1\}$ satisfies $\sum_{x \in c} \tau(x) = 2$ for every $c \in C$. For each variable $x \in X$, color every splitter vertex $x_i$ of $x$ with $\tau(x)$ (and for $d(x) = 1$, choose the port-valid coloring of $K_4^-$ with port color $\tau(x)$ from Lemma 4). Color every incidence D-wire carrying variable $x$ by Lemma 2 so both endpoints receive $\tau(x)$. For each clause $c = (x_0, x_1, x_2, x_3)$, we have $\tau(x_0) + \tau(x_1) + \tau(x_2) + \tau(x_3) = 2$, so by Lemma 6(2), $C_c$ admits a port-valid $2$-coloring agreeing with $(\tau(x_0), \tau(x_1), \tau(x_2), \tau(x_3))$ on its four ports. By Lemma 7(2), every bridge gadget $B$ extends validly for the assigned colors of its two attached D-wires. All edges of $G_\Phi$ are distinguished, so by Lemma 1(2), $\sigma(G_\Phi) = 2$.
- **($\Leftarrow$)** Suppose $\sigma(G_\Phi) = 2$. By Lemma 1(2), $G_\Phi$ admits a valid $2$-coloring $c : V(G_\Phi) \to \{0, 1\}$. By Lemma 7(2), $c$ restricts to a valid $2$-coloring of every component of $G_\Phi^0$. For each variable $x \in X$, by Lemmas 2 and 3(1) all D-wires and splitters of $x$ share a single common color; define $\tau(x) \in \{0, 1\}$ to be that common color (when $d(x)=1$, $\tau(x)$ is the color of the single clause port attached to $x$'s $K_4^-$ cap). For every clause $c = (x_0, x_1, x_2, x_3)$, the restriction of $c$ to $C_c$ is port-valid (since each port is attached to a D-wire) and takes values $(\tau(x_0), \tau(x_1), \tau(x_2), \tau(x_3))$ on its ports. By Lemma 6(2), $\tau(x_0) + \tau(x_1) + \tau(x_2) + \tau(x_3) = 2$. Thus $\tau$ is a $2$-in-$4$ satisfying assignment for $\Phi$.

**Deduction of Parts (1)–(3) of Theorem 1.**
1. Deciding $\sigma(G) = 2$ is in $\mathbf{NP}$ (Lemma 1(2)) and $\mathbf{NP}$-hard by the above reduction, hence $\mathbf{NP}$-complete; by Lemma 1(2), deciding $\eta(G) = 2$ is likewise $\mathbf{NP}$-complete.
2. Computing $\sigma(G)$ on simple, connected, planar $3$-regular graphs immediately decides $\sigma(G) = 2$, so it is $\mathbf{NP}$-hard. Conversely, given an oracle for deciding $\sigma(G) = 2$, we compute $\sigma(G)$ by checking whether $G \cong K_4$ (returning $4$) and otherwise querying $\sigma(G) = 2$ (returning $2$ or $3$ by Lemma 1(4)), so computing $\sigma(G)$ is $\mathbf{NP}$-equivalent.
3. For any simple, connected, planar $3$-regular graph $G$, we determine $\chi(G) \in \{2, 3, 4\}$ in polynomial time ($4$ iff $G \cong K_4$, $2$ iff $G$ is bipartite, else $3$ by Brooks' theorem). If $\chi(G) = 2$ then $\sigma(G) = 2 = \chi(G)$ always; if $\chi(G) = 4$ then $\sigma(G) = 4 = \chi(G)$ always; if $\chi(G) = 3$ then $\sigma(G) = \chi(G) \iff \sigma(G) \ne 2$, which lies in $\mathbf{coNP}$ by part (1). For our reduced graph $G_\Phi$, $\chi(G_\Phi) = 3$ (it contains triangles and $G_\Phi \ne K_4$), so $\sigma(G_\Phi) = \chi(G_\Phi) \iff \sigma(G_\Phi) = 3 \iff \Phi$ is *not* $2$-in-$4$ satisfiable. Hence deciding $\sigma(G) = \chi(G)$ is $\mathbf{coNP}$-complete. $\square$

---

## 5. Verification

`verify.py` (exact integer arithmetic only; zero floats, zero division, zero powers, zero unused imports) checks:
1. Exhaustive truth tables and explicit planar rotation systems ($V - E + F = 2$) for $D(u, v)$, $3$-way splitter, NOT-core, full $24$-vertex NOT-module $N(p, t)$, free $1$-port cap $K_4^-$, $8$-vertex core $T_{139}$, and $56$-vertex $2$-in-$4$ clause gadget $C_c$ (bridge gadget $B$ is verified end-to-end in Suite 3).
2. Exhaustive verification of Kára–Kratochvíl–Wood (2007) Lemma 3's crossing and negation gadgets.
3. End-to-end compilation of concrete planar monotone $2$-in-$4$-SAT instances (covering $d(x)=1, 2, 3$, both satisfiable and unsatisfiable, and a multi-component formula joined by bridge $B$) into simple, connected, planar, $3$-regular, triangle-containing graphs $G_\Phi$ with verified combinatorial rotation systems ($V - E + F = 2$ on the full graph!), solved directly via `PySAT` (`Glucose3`) and independently checked edge-by-edge on witness colorings.
4. Boundary cases ($K_4$: $\sigma = 4$; cube $Q_3$: $\sigma = 2$; triangular prism $K_3 \square K_2$: $\sigma = 3$; $14$-vertex $G_\emptyset$: two $K_4^-$ caps joined by a D-wire, triangle-containing with $\sigma = 2, \chi = 3$).

## Scope and Non-Claims

- **Settled:** For simple, connected, planar, $3$-regular graphs (allowing triangles and cut-vertices/bridges): deciding $\sigma(G) = 2$ (equivalently $\eta(G) = 2$) is $\mathbf{NP}$-complete; computing $\sigma(G)$ is $\mathbf{NP}$-hard (and $\mathbf{NP}$-equivalent); deciding $\sigma(G) = \chi(G)$ is $\mathbf{coNP}$-complete.
- **Not claimed:** Our constructed graphs contain triangles and (when multi-component or $d(x)=1$) bridges; we do not assert hardness for $2$-connected, $3$-connected, triangle-free, or bipartite planar $3$-regular graphs. This is an internally audited written proof with finite exact computational checks in `verify.py`, not external peer review and not formalized in Lean 4.

## References

1. A. Dehghan, M.-R. Sadeghi, and A. Ahadi, *Sigma Partitioning: Complexity and Random Graphs*, *Discrete Mathematics & Theoretical Computer Science* **20**(2):19 (2018), `doi:10.23638/dmtcs-20-2-19`, `arXiv:1403.6288v7`.
2. J. Kára, J. Kratochvíl, and D. R. Wood, *On the complexity of the balanced vertex ordering problem*, *Discrete Mathematics & Theoretical Computer Science* **9**(1):193–202 (2007), `doi:10.46298/dmtcs.383`, `hal-00966505`.
3. G. Chartrand, F. Okamoto, and P. Zhang, *The sigma chromatic number of a graph*, *Graphs and Combinatorics* **26**(6):755–773 (2010).
4. R. L. Brooks, *On colouring the nodes of a network*, *Proc. Cambridge Philos. Soc.* **37**(2):194–197 (1941).

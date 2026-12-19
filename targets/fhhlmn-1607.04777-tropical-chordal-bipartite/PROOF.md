# Disproof of Question `conj:nocycle` (`arXiv:1607.04777v2` / *DAM* 229, 2017)

**Theorem.** There exists an explicit **31-vertex connected, simple, loopless, chordal bipartite, $G_1$-free graph $H$** and an explicit **14-colouring $c_H : V(H) \to [14]$** such that `(H, c_H)-Colouring` — and therefore `H-Tropical-Colouring` — is **$\mathsf{NP}$-complete**. Consequently, Question `conj:nocycle` of Foucaud–Harutyunyan–Hell–Legay–Manoussakis–Naserasr (*Discrete Applied Mathematics* 229 (2017) 64–81, `arXiv:1607.04777v2`, Section 7) has a **negative** answer (assuming $\mathsf{P} \neq \mathsf{NP}$).

The proof is completely self-contained (reducing directly from `3-SAT`, with zero external dichotomy theorems).

---

## 1. Construction of the 31-Vertex Tropical Graph $(H, c_H)$

First let $G_2 = (X \cup Y, E_2)$ be the 10-vertex Trotter–Moore bipartite graph (`1607.04777v2`, Table 1, L854), with bipartition $X = \{0, 1, 2, 3, 4, 5\}$ and $Y = \{6, 7, 8, 9\}$, and edge set determined by the neighborhoods of vertices in $Y$:
$$N_{G_2}(6) = \{0\}, \quad N_{G_2}(7) = \{0, 1, 2, 3\}, \quad N_{G_2}(8) = \{1, 3, 4\}, \quad N_{G_2}(9) = \{1, 2, 5\}.$$
(Equivalently, $N_{G_2}(0) = \{6,7\}$, $N_{G_2}(1) = \{7,8,9\}$, $N_{G_2}(2) = \{7,9\}$, $N_{G_2}(3) = \{7,8\}$, $N_{G_2}(4) = \{8\}$, $N_{G_2}(5) = \{9\}$.)

Define **14 nonempty subsets** (7 subsets of $X$ and 7 subsets of $Y$):

| Colour | Subset of $V(G_2)$ | Side | Size | Role |
|---|---|---|---|---|
| $X_0$ | $\{0, 1\}$ | $X$ | 2 | internal |
| $X_1$ | $\{0, 4\}$ | $X$ | 2 | internal |
| $X_2$ | $\{0, 5\}$ | $X$ | 2 | internal |
| $X_3$ | $\{2, 3\}$ | $X$ | 2 | internal |
| $X_4$ | $\{2, 4\}$ | $X$ | 2 | internal |
| $X_5$ | $\{3, 5\}$ | $X$ | 2 | internal |
| $X_6$ | $\{0, 4, 5\}$ | $X$ | 3 | internal |
| $Y_0$ | $\{7, 8\}$ | $Y$ | 2 | variable domain ($8 = \text{False}$, $7 = \text{True}$) |
| $Y_1$ | $\{7, 8, 9\}$ | $Y$ | 3 | clause center |
| $Y_2$ | $\{6, 8\}$ | $Y$ | 2 | internal |
| $Y_3$ | $\{6, 9\}$ | $Y$ | 2 | internal |
| $Y_4$ | $\{6, 8, 9\}$ | $Y$ | 3 | internal |
| $Y_5$ | $\{7, 9\}$ | $Y$ | 2 | internal |
| $Y_6$ | $\{8, 9\}$ | $Y$ | 2 | internal |

Denote this family of 14 subsets by $\mathcal{L} = \{S_c : c \in C\}$, where $C = \{X_0,\dots,X_6, Y_0,\dots,Y_6\}$.
Define the **false-twin blow-up** $(H, c_H)$ of $G_2$ with respect to $\mathcal{L}$ by:
- $V(H) := \{(c, v) : c \in C,\; v \in S_c\}$ (total size $6 \cdot 2 + 3 + 5 \cdot 2 + 2 \cdot 3 = 15 + 16 = 31$ vertices);
- $c_H(c, v) := c$;
- $(c, v)$ and $(c', v')$ are adjacent in $H$ if and only if $vv' \in E_2$.

Let $\pi : V(H) \to V(G_2)$ be the projection $\pi(c, v) = v$. Notice that $\pi$ is surjective, since every $v \in V(G_2)$ appears in at least one $S_c$:
$$0\in S_{X_0},\; 1\in S_{X_0},\; 2\in S_{X_3},\; 3\in S_{X_3},\; 4\in S_{X_1},\; 5\in S_{X_2},\; 6\in S_{Y_2},\; 7\in S_{Y_0},\; 8\in S_{Y_0},\; 9\in S_{Y_1}.$$
Moreover, for any two vertices $a, b \in V(H)$, $ab \in E(H) \iff \pi(a)\pi(b) \in E_2$. In particular, $H$ is simple and loopless (since $G_2$ is simple and loopless), bipartite with bipartition $A = \pi^{-1}(X)$ ($15$ vertices) and $B = \pi^{-1}(Y)$ ($16$ vertices), and connected (since $G_2$ is connected, $\pi$ is surjective, and any two vertices in the same fiber $\pi^{-1}(v)$ share the nonempty neighborhood $\pi^{-1}(N_{G_2}(v))$).

---

## 2. Proof that $H$ is Chordal Bipartite and $G_1$-Free

**Lemma 1 (Base graph $G_2$).** The 10-vertex graph $G_2$ is chordal bipartite (contains no induced cycle $C_{2k}$ with $k \ge 3$) and contains no induced copy of $G_1$ (the 10-vertex tree obtained by subdividing each edge of $K_{1,3}$ twice).

*Proof.*
- *Chordal bipartite:* Vertex $6$ has degree $1$, vertex $4$ has degree $1$, and vertex $5$ has degree $1$, so no cycle can contain any of $4, 5, 6$. Deleting $\{4, 5, 6\}$ leaves only $7$ vertices $\{0, 1, 2, 3, 7, 8, 9\}$, so any induced cycle of length $\ge 6$ must be a $C_6$ with $3$ vertices in $\{0, 1, 2, 3\}$ and $3$ vertices in $\{7, 8, 9\}$. Since vertex $1$ is adjacent to all three of $\{7, 8, 9\}$, it cannot lie on an induced $C_6$. Deleting $1$ leaves $\{0, 2, 3, 7, 8, 9\}$, in which vertex $0$ has degree $1$ (adjacent only to $7$ among $\{7, 8, 9\}$), so $0$ cannot lie on any cycle either. Only $5$ vertices remain, making an induced $C_6$ impossible.
- *$G_1$-free:* $G_1$ has $10$ vertices and is a tree, so an induced copy of $G_1$ in the 10-vertex graph $G_2$ would have to be all of $G_2$ itself; this is impossible because $G_2$ contains the $4$-cycle $(1, 7, 2, 9)$ (and $G_1$ is acyclic). $\square$

**Lemma 2 (False-twin blow-up preservation).** For any graph $K$ in which no two distinct vertices have the same open neighborhood (i.e., $K$ is false-twin-free), $H$ contains an induced copy of $K$ if and only if $G_2$ contains an induced copy of $K$.

*Proof.* Since $\pi$ is surjective, choosing one representative per fiber embeds $G_2$ as an induced subgraph of $H$, giving the "if" direction. Conversely, suppose $W \subseteq V(H)$ induces a copy of $K$ in $H$. If there existed distinct $a, b \in W$ with $\pi(a) = \pi(b)$, then $ab \notin E(H)$ (since $G_2$ is loopless) and for every $w \in W \setminus \{a, b\}$,
$$aw \in E(H) \iff \pi(a)\pi(w) \in E_2 \iff \pi(b)\pi(w) \in E_2 \iff bw \in E(H),$$
so $a$ and $b$ would have identical open neighborhoods in $H[W] \cong K$, contradicting that $K$ is false-twin-free. Hence $\pi|_W$ is injective, and because $ab \in E(H) \iff \pi(a)\pi(b) \in E_2$, $\pi|_W$ is an isomorphism from $H[W]$ onto the induced subgraph $G_2[\pi(W)]$. $\square$

**Corollary.** $H$ is chordal bipartite and $G_1$-free.

*Proof.* Every even cycle $C_{2k}$ with $k \ge 3$ is false-twin-free (two vertices at distance $2$ on $C_{2k}$ share only one neighbor since $2k \ge 6$; vertices at distance $\ge 4$ share none). The tree $G_1$ is also false-twin-free: its unique vertex of degree $3$ is the center $r$; the three distance-$1$ vertices each have unique neighbor $r$ among neighbors of $r$ plus a distinct distance-$2$ neighbor; the three distance-$2$ vertices each have a distinct distance-$1$ and distance-$3$ neighbor; and the three leaves each have a distinct distance-$2$ neighbor. Applying Lemmas 1 and 2, $H$ contains no induced $C_{2k}$ ($k \ge 3$) and no induced $G_1$. $\square$

---

## 3. Exact Path-Gadgets in $(H, c_H)$

First note the exact equivalence with list homomorphisms into $G_2$: for any tropical graph $(G, c_1)$ with $c_1 : V(G) \to C$, a mapping $h : V(G) \to V(H)$ is a colour-preserving homomorphism $(G, c_1) \to (H, c_H)$ if and only if $f := \pi \circ h : V(G) \to V(G_2)$ is a homomorphism $G \to G_2$ satisfying $f(u) \in S_{c_1(u)}$ for every $u \in V(G)$. (Indeed, $h(u) = (c_1(u), f(u)) \in V(H) \iff f(u) \in S_{c_1(u)}$, and $h(u)h(v) \in E(H) \iff f(u)f(v) \in E_2$.)

Given a sequence of colours $(C_0, C_1, \dots, C_r)$ from $C$, a *list path* of colours $(C_0, \dots, C_r)$ between vertices $u$ and $w$ means a path $u = p_0 - p_1 - \dots - p_r = w$ with $c_1(p_i) = C_i$ (and internal vertices $p_1, \dots, p_{r-1}$ fresh). Its induced binary relation on $S_{C_0} \times S_{C_r}$ is the set of pairs $(a, b)$ for which there exists a walk $(w_0, w_1, \dots, w_r)$ in $G_2$ with $w_0 = a$, $w_r = b$, and $w_i \in S_{C_i}$ for all $i$.

We define **four** list paths, each starting at colour $Y_0$ ($S_{Y_0} = \{7, 8\}$):

1. **$\mathrm{NEQ}$ path** (length 10) from $u$ ($Y_0$) to $w$ ($Y_0$) with colour sequence
   $$(Y_0,\; X_1,\; Y_2,\; X_0,\; Y_3,\; X_2,\; Y_5,\; X_5,\; Y_6,\; X_4,\; Y_0),$$
   i.e. lists $(\{7,8\}, \{0,4\}, \{6,8\}, \{0,1\}, \{6,9\}, \{0,5\}, \{7,9\}, \{3,5\}, \{8,9\}, \{2,4\}, \{7,8\})$.
   Computing the forward reachable sets step by step from $7$ and from $8$:
   - From $7$: $\{7\} \to \{0\} \to \{6\} \to \{0\} \to \{6\} \to \{0\} \to \{7\} \to \{3\} \to \{8\} \to \{4\} \to \{8\}$.
   - From $8$: $\{8\} \to \{4\} \to \{8\} \to \{1\} \to \{9\} \to \{5\} \to \{9\} \to \{5\} \to \{9\} \to \{2\} \to \{7\}$.
   *(Check each edge transition against $G_2$! E.g. from $7$: $N(7)\cap\{0,4\}=\{0\}$, $N(0)\cap\{6,8\}=\{6\}$, $N(6)\cap\{0,1\}=\{0\}$, $N(0)\cap\{6,9\}=\{6\}$, $N(6)\cap\{0,5\}=\{0\}$, $N(0)\cap\{7,9\}=\{7\}$, $N(7)\cap\{3,5\}=\{3\}$, $N(3)\cap\{8,9\}=\{8\}$, $N(8)\cap\{2,4\}=\{4\}$, $N(4)\cap\{7,8\}=\{8\}$. From $8$: $N(8)\cap\{0,4\}=\{4\}$, $N(4)\cap\{6,8\}=\{8\}$, $N(8)\cap\{0,1\}=\{1\}$, $N(1)\cap\{6,9\}=\{9\}$, $N(9)\cap\{0,5\}=\{5\}$, $N(5)\cap\{7,9\}=\{9\}$, $N(9)\cap\{3,5\}=\{5\}$, $N(5)\cap\{8,9\}=\{9\}$, $N(9)\cap\{2,4\}=\{2\}$, $N(2)\cap\{7,8\}=\{7\}$.)*
   Therefore the exact relation enforced by $\mathrm{NEQ}$ is
   $$R_{\mathrm{NEQ}} = \{(7, 8),\; (8, 7)\}.$$

2. **$R_8$ path** (length 6) from $u$ ($Y_0$) to $y$ ($Y_1$) with colour sequence
   $$(Y_0,\; X_0,\; Y_3,\; X_2,\; Y_5,\; X_3,\; Y_1),$$
   i.e. lists $(\{7,8\}, \{0,1\}, \{6,9\}, \{0,5\}, \{7,9\}, \{2,3\}, \{7,8,9\})$.
   - From $8$: $\{8\} \to \{1\} \to \{9\} \to \{5\} \to \{9\} \to \{2\} \to \{7, 9\}$.
   - From $7$: $\{7\} \to \{0,1\} \to \{6,9\} \to \{0,5\} \to \{7,9\} \to \{2,3\} \to \{7, 8, 9\}$.
   Exact relation: $R_8 = (\{7,8\} \times \{7,8,9\}) \setminus \{(8, 8)\}$.

3. **$R_7$ path** (length 4) from $u$ ($Y_0$) to $y$ ($Y_1$) with colour sequence
   $$(Y_0,\; X_0,\; Y_4,\; X_6,\; Y_1),$$
   i.e. lists $(\{7,8\}, \{0,1\}, \{6,8,9\}, \{0,4,5\}, \{7,8,9\})$.
   - From $8$: $\{8\} \to \{1\} \to \{8,9\} \to \{4,5\} \to \{8, 9\}$.
   - From $7$: $\{7\} \to \{0,1\} \to \{6,8,9\} \to \{0,4,5\} \to \{7, 8, 9\}$.
   Exact relation: $R_7 = (\{7,8\} \times \{7,8,9\}) \setminus \{(8, 7)\}$.

4. **$R_9$ path** (length 2) from $u$ ($Y_0$) to $y$ ($Y_1$) with colour sequence
   $$(Y_0,\; X_3,\; Y_1),$$
   i.e. lists $(\{7,8\}, \{2,3\}, \{7,8,9\})$.
   - From $8$: $\{8\} \to \{3\} \to \{7, 8\}$.
   - From $7$: $\{7\} \to \{2,3\} \to \{7, 8, 9\}$.
   Exact relation: $R_9 = (\{7,8\} \times \{7,8,9\}) \setminus \{(8, 9)\}$.

---

## 4. Polynomial-Time Reduction from `3-SAT` to `(H, c_H)-Colouring`

Clearly `(H, c_H)-Colouring` $\in \mathsf{NP}$ (a homomorphism $h : V(G) \to V(H)$ is a polynomial-size certificate checkable in linear time).

Given a `3-SAT` formula $\Phi$ with Boolean variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$, where each clause is a disjunction $(\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ of $3$ literals over $\{x_i, \neg x_i : 1 \le i \le n\}$ (repeated literals allowed), construct a tropical graph $(G_\Phi, c_1)$ as follows:
1. For each variable $x_i$ ($1 \le i \le n$), create two vertices $u_i, \bar{u}_i$ of colour $Y_0$, and join $u_i$ to $\bar{u}_i$ by a fresh copy of the $\mathrm{NEQ}$ path (adding $9$ fresh internal vertices).
2. For each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ ($1 \le j \le m$), identify each literal $\ell_{j,k}$ with vertex $u_i$ (if $\ell_{j,k} = x_i$) or $\bar{u}_i$ (if $\ell_{j,k} = \neg x_i$). Create a fresh vertex $y_j$ of colour $Y_1$, and connect:
   - $\ell_{j,1}$ to $y_j$ by a fresh copy of the $R_8$ path ($5$ fresh internal vertices),
   - $\ell_{j,2}$ to $y_j$ by a fresh copy of the $R_7$ path ($3$ fresh internal vertices),
   - $\ell_{j,3}$ to $y_j$ by a fresh copy of the $R_9$ path ($1$ fresh internal vertex).

(Every graph $G_\Phi$ is simple and loopless because each gadget path has length $\ge 2$ with distinct fresh internal vertices, and no two endpoints of a path are the same vertex since $u_i \neq \bar{u}_i$ and $y_j$ is fresh for every clause.)

**Size.** $|V(G_\Phi)| = 11n + 10m$ and $|E(G_\Phi)| = 10n + 12m$; the reduction runs in $O(n + m)$ time.

**Correctness.** Map Boolean values via $\mathrm{False} \leftrightarrow 8$ and $\mathrm{True} \leftrightarrow 7$.
- *($\Rightarrow$)* Suppose $\alpha : \{x_1,\dots,x_n\} \to \{\mathrm{False}, \mathrm{True}\}$ satisfies $\Phi$. Set $f(u_i) = 7$ if $\alpha(x_i) = \mathrm{True}$ and $f(u_i) = 8$ otherwise, and set $f(\bar{u}_i) = 15 - f(u_i) \in \{7, 8\}$. Since $(f(u_i), f(\bar{u}_i)) \in \{(7,8), (8,7)\} = R_{\mathrm{NEQ}}$, each $\mathrm{NEQ}$ path extends to a valid list homomorphism into $G_2$. For each clause $C_j$, since $\alpha$ satisfies at least one literal $\ell_{j,k}$ ($k \in \{1, 2, 3\}$), we have $f(\ell_{j,k}) = 7$ for some $k$. Set $f(y_j) := 8$ if $k = 1$, $f(y_j) := 7$ if $k = 2$, or $f(y_j) := 9$ if $k = 3$ (if several hold, pick any). Let $t = f(y_j)$. Then $(f(\ell_{j,1}), t) \in R_8$, $(f(\ell_{j,2}), t) \in R_7$, and $(f(\ell_{j,3}), t) \in R_9$ (because the unique forbidden pair $(8, 8)$, $(8, 7)$, or $(8, 9)$ is avoided at the chosen $k$ where $f(\ell_{j,k}) = 7$, and at the other two positions $t$ does not match their forbidden value!). Thus all three clause paths extend to valid list homomorphisms into $G_2$. Setting $h(v) = (c_1(v), f(v))$ yields a colour-preserving homomorphism $(G_\Phi, c_1) \to (H, c_H)$.
- *($\Leftarrow$)* Suppose $h : (G_\Phi, c_1) \to (H, c_H)$ is a colour-preserving homomorphism, and set $f = \pi \circ h$. For every $i$, $f(u_i), f(\bar{u}_i) \in S_{Y_0} = \{7, 8\}$, and the $\mathrm{NEQ}$ path forces $(f(u_i), f(\bar{u}_i)) \in \{(7,8), (8,7)\}$, so defining $\alpha(x_i) := \mathrm{True} \iff f(u_i) = 7$ satisfies $f(\bar{u}_i) = 7 \iff \alpha(\neg x_i) = \mathrm{True}$. For each clause $C_j$, if all three literals were assigned $\mathrm{False}$ by $\alpha$, then $f(\ell_{j,1}) = f(\ell_{j,2}) = f(\ell_{j,3}) = 8$. Then the $R_8$ path forces $f(y_j) \neq 8$, the $R_7$ path forces $f(y_j) \neq 7$, and the $R_9$ path forces $f(y_j) \neq 9$, contradicting $f(y_j) \in S_{Y_1} = \{7, 8, 9\}$. Hence $\alpha$ satisfies $\Phi$.

Therefore `(H, c_H)-Colouring` is $\mathsf{NP}$-complete. Since $(c_H, (G, c_1)) \mapsto (G, c_1)$ is a trivial reduction from `(H, c_H)-Colouring` to `H-Tropical-Colouring` (and `H-Tropical-Colouring` $\in \mathsf{NP}$), `H-Tropical-Colouring` is also $\mathsf{NP}$-complete, answering Question `conj:nocycle` in the **negative**. $\blacksquare$

---

## Remark

In fact, the same false-twin blow-up construction shows that *any* bipartite graph $F$ with no false twins whose list-homomorphism problem `F-List-Colouring` is $\mathsf{NP}$-complete admits a finite false-twin blow-up $H'$ that remains in the same $\{C_{2k} (k\ge 3), G_1\}$-free class yet has $\mathsf{NP}$-complete `H'-Tropical-Colouring`. For $F = G_2$, taking the 14 lists in Section 1 gives an explicit 31-vertex graph $H$ with a completely self-contained `3-SAT` proof.

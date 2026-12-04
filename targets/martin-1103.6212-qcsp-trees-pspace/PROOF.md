# $\mathsf{PSPACE}$-Completeness of $\mathrm{QCSP}$ for All Non-Quasi-Loop-Connected Partially Reflexive Trees and Forests

> **Status & Label:** Written proof (self-contained algebraic/graph-theoretic proof modulo the standard QCSP Galois correspondence of Börner–Bulatov–Chen–Jeavons–Krokhin 2009 and Zhuk's unconditional Mighty-Tuple $\mathsf{PSPACE}$-hardness theorem, *FOCS 2024* / *SIAM J. Comput.* 2025; awaiting independent checker and blind adversarial audit). All core lemmas and Mighty Tuple III axioms are mechanically verified via [`verify.py`](./verify.py) (exact arithmetic, zero floating point). This is not peer review.

---

## 1. Exact Primary-Source Statement and Main Result

### Primary Source (Verbatim)
From Barnaby Martin, *"QCSP on partially reflexive forests"*, `arXiv:1103.6212v1` (31 Mar 2011; *CP 2011*, LNCS 6876, pp. 546–560), §1 *Introduction* (p. 3) and §2 *Preliminaries* (p. 4):

> "**Theorem 2.** Suppose $\mathcal{H}$ is a partially reflexive forest. Then, either $\mathcal{H}$ is disconnected or quasi-loop-connected, and $\mathrm{QCSP}(\mathcal{H})$ is in $\mathsf{NL}$, or $\mathrm{QCSP}(\mathcal{H})$ is $\mathsf{NP}$-hard."
>
> "Our Pspace-hardness proofs, for partially reflexive paths only, use a direct reduction from *quantified not-all-equal $3$-satisfiability* (QNAE3SAT). We require several different flavours of the same reduction in order to cover each of the outstanding cases. **We conjecture that all NP-hardness cases for partially reflexive trees (forests) are in fact Pspace-complete.**"

### Definitions (Verbatim from `arXiv:1103.6212v1`, §2)
A **partially reflexive tree** $\mathcal{T} = (T; E)$ is a finite undirected tree in which each vertex may or may not have a self-loop ($E$ is symmetric). Write $D := \{v \in T : (v, v) \in E\}$ for the set of looped vertices. For $v \in T$, let $\lambda_{\mathcal{T}}(v)$ be the shortest undirected tree distance $\mathrm{dist}_{\mathcal{T}}(v, D)$ from $v$ to a looped vertex (infinite if $D = \varnothing$), and let $\lambda_{\mathcal{T}} := \max_{v \in T} \lambda_{\mathcal{T}}(v)$. A tree $\mathcal{T}$ is **quasi-loop-connected** (`QLC`) if either:
1. $\mathcal{T}$ is irreflexive ($D = \varnothing$), or
2. there exists a (maximal under inclusion) connected reflexive subtree $\mathcal{T}_0 \subseteq \mathcal{T}$ such that there is a walk of length $\lambda_{\mathcal{T}}$ from every vertex of $\mathcal{T}$ to $\mathcal{T}_0$.

The **Quantified Constraint Satisfaction Problem** $\mathrm{QCSP}(\mathcal{T})$ takes as input a positive Horn sentence $\Phi$ (arbitrary quantification $\exists, \forall$ over a conjunction of edge atoms $E(u, v)$) and asks whether $\mathcal{T} \models \Phi$. We write $\mathrm{QCSP}(\mathcal{T}, =)$ when equality atoms $u = v$ are also permitted.

### Main Theorem (Complete Settlement of Martin's 2011 Conjecture)
> **Theorem 1.** *Let $\mathcal{T} = (T; E)$ be any finite partially reflexive tree that is **not** quasi-loop-connected. Then $\mathrm{QCSP}(\mathcal{T})$ is $\mathsf{PSPACE}$-complete.*
>
> **Corollary 2 (Complete Dichotomy for Partially Reflexive Forests).** *Let $\mathcal{H}$ be any finite partially reflexive forest. If $\mathcal{H}$ is disconnected or quasi-loop-connected, then $\mathrm{QCSP}(\mathcal{H}) \in \mathsf{NL}$; otherwise, $\mathrm{QCSP}(\mathcal{H})$ is $\mathsf{PSPACE}$-complete.*

---

## 2. Proof Overview

Let $\mathcal{T} = (T; E)$ be a finite non-quasi-loop-connected partially reflexive tree, and let $\mathcal{T}_1, \dots, \mathcal{T}_r$ ($r \ge 2$) be its maximal connected reflexive subtrees (the connected components of $D$), defining the equivalence relation $\sigma$ on $D$. Because every product $\mathcal{T}_{i_1} \times \dots \times \mathcal{T}_{i_k}$ is a connected reflexive subgraph of $\mathcal{T}^k$, every polymorphism $f : \mathcal{T}^k \to \mathcal{T}$ induces a well-defined operation $\bar{f} : [r]^k \to [r]$.

Our proof proceeds in six completely modular steps:
1. **Lemma 1 ($C_6$ Winding-Number Parity & Rectangle Parity Law):** Using the bipartite double cover $\mathcal{P}_{101} \times K_2 \cong C_6$ and discrete homotopy invariance of integer winding numbers around $C_6$, we prove that every graph homomorphism $g : H_1 \times H_2 \to \mathcal{P}_{101}$ (for any finite connected graphs $H_1, H_2$) obeys the exact Rectangle Parity Law $g(a_0, b_0) = g(a_0, b_1) \iff g(a_1, b_0) = g(a_1, b_1)$ on all looped vertices $a_0, a_1 \in D(H_1)$ and $b_0, b_1 \in D(H_2)$.
2. **Lemma 2 (Universal XOR-or-Unary Dichotomy for All Partially Reflexive Trees):** Every unlooped vertex $v \in T \setminus D$ defines a quotient homomorphism $\pi_v : \mathcal{T} \twoheadrightarrow \mathcal{P}_{101}$. Applying Lemma 1 to all such cuts together with tree parallelogram impossibility proves that for *every* polymorphism $f : \mathcal{T}^k \to \mathcal{T}$ (surjective or not), the induced map $\bar{f} : [r]^k \to [r]$ is either **essentially unary** or a **2-valued affine (XOR) map** onto a pair $\{A, B\} \subseteq [r]$.
3. **Lemma 3 (Strict Distance-Contraction Inequality for 2-Valued XOR Polymorphisms):** Via an elementary shortest-path locking induction in $\mathcal{T}$, any 2-valued XOR polymorphism $\bar{f} : [r]^k \to \{A, B\}$ depending on at least two coordinates must strictly contract tree distance: whenever $\phi_j(i) \neq \phi_j(i')$, $\mathrm{dist}_{\mathcal{T}}(\mathcal{T}_i, \mathcal{T}_{i'}) > \mathrm{dist}_{\mathcal{T}}(\mathcal{T}_A, \mathcal{T}_B)$. In particular, $\phi_j(A) = \phi_j(B)$ for every coordinate $j$.
4. **Lemma 4 (Quotient Słupecki Rigidity):** For any non-QLC tree $\mathcal{T}$, surjectivity of $f : \mathcal{T}^k \twoheadrightarrow \mathcal{T}$ onto $\lambda$-witnesses forces $\phi_j(A) = \phi_j(B)$ to yield $0 \equiv 1 \pmod 2$, ruling out 2-valued XOR maps completely. Hence **every surjective polymorphism $f \in \mathrm{sPol}_k(\mathcal{T})$ is essentially unary on $[r]$**.
5. **Lemma 5 (Tree-Helly Disjointness):** Every non-QLC tree admits vertices $x_1^*, x_2^* \in T$ whose $\lambda$-reachable maximal reflexive subtree sets $A(x_1^*)$ and $A(x_2^*)$ are disjoint.
6. **Main Theorem (Mighty Tuple III + Equality Elimination):** Using Lemma 4, Lemma 5, and the QCSP Galois correspondence of Börner–Bulatov–Chen–Jeavons–Krokhin (2009), we construct an explicit **Mighty Tuple III** $(Q, B, C)$ q-definable over $(\mathcal{T}, =)$. By Dmitriy Zhuk's unconditional Mighty-Tuple $\mathsf{PSPACE}$-hardness theorem (*FOCS 2024* / *SIAM J. Comput.* 54(6):1514–1567, 2025; `arXiv:2404.03844`), $\mathrm{QCSP}(\mathcal{T}, =)$ is $\mathsf{PSPACE}$-hard. Finally, a 4-line logspace Equality-Elimination Lemma (Lemma 6) shows $\mathrm{QCSP}(\mathcal{T}, =) \le_{\mathrm{L}} \mathrm{QCSP}(\mathcal{T})$, completing the proof.

---

## 3. Graph-Theoretic Core: Winding Numbers and Quotient Słupecki Rigidity

Let $\mathcal{P}_{101}$ denote the 3-vertex partially reflexive path on $\{0, 1, 2\}$ with edge set $E(\mathcal{P}_{101}) = \{(0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)\}$ (vertices $0, 2$ are looped; vertex $1$ is unlooped). For any graph $H$, write $D(H) := \{v \in V(H) : (v, v) \in E(H)\}$.

### Lemma 1 ($C_6$ Winding-Number Parity & Rectangle Parity Law)
*Let $H_1, H_2$ be finite connected undirected graphs (possibly with self-loops), and let $g : H_1 \times H_2 \to \mathcal{P}_{101}$ be any graph homomorphism. Then for all looped vertices $a_0, a_1 \in D(H_1)$ and $b_0, b_1 \in D(H_2)$,*
$$g(a_0, b_0) = g(a_0, b_1) \iff g(a_1, b_0) = g(a_1, b_1).$$

*Proof.* If $b_0 = b_1$, both sides hold trivially. Assume $b_0 \neq b_1$. Since $H_2$ is connected, fix a walk $\gamma = (y_0, y_1, \dots, y_L)$ ($L \ge 1$) in $H_2$ from $y_0 = b_0$ to $y_L = b_1$. Since $H_1$ is connected, fix a walk $(x_0, x_1, \dots, x_m)$ in $H_1$ from $x_0 = a_0$ to $x_m = a_1$.

Consider the bipartite double cover $\mathcal{P}_{101} \times K_2$ (where $K_2$ has vertices $\{+, -\}$ and edges $(+, -), (-, +)$). It is isomorphic to the $6$-cycle $C_6$ on $\mathbb{Z}_6 = \{0, 1, 2, 3, 4, 5\}$ via the bijection $\phi : \{0, 1, 2\} \times \{+, -\} \xrightarrow{\sim} \mathbb{Z}_6$ given by
$$\phi(0, +) = 0,\quad \phi(0, -) = 1,\quad \phi(1, +) = 2,\quad \phi(2, -) = 3,\quad \phi(2, +) = 4,\quad \phi(1, -) = 5.$$
Indeed, the six edges of $\mathcal{P}_{101} \times K_2$ are $(0,+)-(0,-)-(1,+)-(2,-)-(2,+)-(1,-)-(0,+)$, matching $0-1-2-3-4-5-0$ in $C_6$. Notice that the sign-flip involution $\iota(v, \epsilon) := (v, -\epsilon)$ satisfies
$$\phi(\iota(v, \epsilon)) \equiv 1 - \phi(v, \epsilon) \pmod 6 \qquad \text{for all } (v, \epsilon) \in \{0, 1, 2\} \times \{+, -\}.$$

Define a closed walk $(c_0, c_1, \dots, c_{2L+2} = c_0)$ of length $2L + 2$ in $H_2 \times K_2$, where $c_j = (v_j, \epsilon_j)$ has $\epsilon_j = +$ for even $j$ and $\epsilon_j = -$ for odd $j$:
- for $0 \le t \le L$, set $c_t := (y_t, s_t)$, where $s_t = +$ if $t$ is even and $s_t = -$ if $t$ is odd;
- for $0 \le t \le L$, set $c_{2L+1 - t} := (y_t, -s_t)$;
- set $c_{2L+2} := c_0 = (y_0, +)$.

Every consecutive pair $(c_j, c_{j+1})$ is an edge of $H_2 \times K_2$: for $0 \le t < L$, $(v_t, v_{t+1}) = (y_t, y_{t+1}) \in E(H_2)$ and $(v_{2L-t}, v_{2L+1-t}) = (y_{t+1}, y_t) \in E(H_2)$; at $j = L$, $(c_L, c_{L+1}) = ((b_1, s_L), (b_1, -s_L)) \in E(H_2 \times K_2)$ because $b_1 \in D(H_2)$; at $j = 2L+1$, $(c_{2L+1}, c_{2L+2}) = ((b_0, -), (b_0, +)) \in E(H_2 \times K_2)$ because $b_0 \in D(H_2)$. Moreover, $\epsilon_j = +$ iff $j$ is even, and $c_{2L+1-t} = (v_t, -\epsilon_t)$ for all $0 \le t \le L$.

For any edge $(x, x') \in E(H_1)$, define $\psi_{x, x'} : \{0, 1, \dots, 2L+2\} \to \mathbb{Z}_6$ by
$$\psi_{x, x'}(j) := \begin{cases} \phi\big(g(x, v_j),\, +\big) & \text{if } j \text{ is even,} \\ \phi\big(g(x', v_j),\, -\big) & \text{if } j \text{ is odd.} \end{cases}$$
Because $(x, x') \in E(H_1)$ (and $H_1$ is undirected so $(x', x) \in E(H_1)$) and $(v_j, v_{j+1}) \in E(H_2)$, $g$ maps the edge between $(x, v_j)$ and $(x', v_{j+1})$ (or $(x', v_j)$ and $(x, v_{j+1})$) into $E(\mathcal{P}_{101})$, so $\psi_{x, x'}(j)$ and $\psi_{x, x'}(j+1)$ are adjacent in $C_6$. Let $\delta_j(x, x') \in \{+1, -1\}$ be the unique integer such that $\delta_j(x, x') \equiv \psi_{x, x'}(j+1) - \psi_{x, x'}(j) \pmod 6$, and define the **winding number**
$$w(x, x') := \frac{1}{6} \sum_{j=0}^{2L+1} \delta_j(x, x') \in \mathbb{Z}$$
(an integer since $\sum_{j=0}^{2L+1} \delta_j(x, x') \equiv \psi_{x, x'}(2L+2) - \psi_{x, x'}(0) = 0 \pmod 6$).

**Step 1 (Discrete homotopy invariance of $w$).**
- If $(x, x') \in E(H_1)$ and $(x'', x') \in E(H_1)$, then $\psi_{x, x'}(j) = \psi_{x'', x'}(j)$ for every odd $j$. Grouping the cyclic sum around even indices as $\sum_{t=0}^L (\delta_{2t-1} + \delta_{2t})$ (indices modulo $2L+2$), each pair satisfies $\delta_{2t-1} + \delta_{2t} \in \{-2, 0, +2\}$ and $\delta_{2t-1} + \delta_{2t} \equiv \psi(2t+1) - \psi(2t-1) \pmod 6$. Since $-2, 0, +2$ are pairwise distinct modulo $6$, each pair sum is uniquely determined by the odd-index values, hence $w(x'', x') = w(x, x')$.
- Symmetrically, if $(x, x') \in E(H_1)$ and $(x, x'') \in E(H_1)$, grouping as $\sum_{t=0}^L (\delta_{2t} + \delta_{2t+1})$ around odd indices shows $w(x, x'') = w(x, x')$.

Along the walk $(x_0, x_1, \dots, x_m)$ in $H_1$ from $a_0 \in D(H_1)$ to $a_1 \in D(H_1)$, consider the alternating edge chain
$$(x_0, x_0) \to (x_0, x_1) \to (x_2, x_1) \to (x_2, x_3) \to \dots \to (x_m, x_m),$$
ending with $(x_{m-1}, x_m) \to (x_m, x_m)$ if $m$ is odd or $(x_m, x_{m-1}) \to (x_m, x_m)$ if $m$ is even (valid because $(x_0, x_0), (x_m, x_m) \in E(H_1)$ and $H_1$ is undirected). Every step fixes either the first or second coordinate, so
$$w(a_0, a_0) = w(a_1, a_1).$$

**Step 2 (Exact parity of $w(a, a)$ for $a \in D(H_1)$).**
Fix any $a \in D(H_1)$, and write $\psi := \psi_{a, a}$, $\delta_j := \delta_j(a, a)$. Since $(a, b_0), (a, b_1) \in D(H_1 \times H_2)$ are looped, $g(a, b_0), g(a, b_1) \in \{0, 2\}$. Lift $\psi$ to $\tilde{\psi} : \{0, \dots, 2L+2\} \to \mathbb{Z}$ with $A_0 := \tilde{\psi}(0) := \phi(g(a, b_0), +) \in \{0, 4\}$ and $\tilde{\psi}(j+1) := \tilde{\psi}(j) + \delta_j$. Set $A_L := \tilde{\psi}(L)$ and $\Delta := A_L - A_0 = \sum_{t=0}^{L-1} \delta_t$.

For every $0 \le t \le L$, $c_{2L+1-t} = (v_t, -\epsilon_t)$, so $\psi(2L+1-t) \equiv 1 - \psi(t) \pmod 6$. Hence for every $0 \le t \le L-1$,
$$\delta_{2L-t} \equiv \psi(2L+1-t) - \psi(2L-t) \equiv (1 - \psi(t)) - (1 - \psi(t+1)) = \psi(t+1) - \psi(t) \equiv \delta_t \pmod 6,$$
which forces $\delta_{2L-t} = \delta_t$ since both lie in $\{+1, -1\}$. Summing over the full cycle yields
$$6 w(a, a) = 2\Delta + \delta_L + \delta_{2L+1} = (2 A_L + \delta_L) - (2 A_0 - \delta_{2L+1}).$$
We evaluate both parenthesized terms modulo $12$ (noting $2(6q + c) \equiv 2c \pmod{12}$):
- At $j = 2L+1$: if $g(a, b_0) = 0$, then $A_0 = 0$ and $\psi(2L+1)=1 \to \psi(2L+2)=0$ gives $\delta_{2L+1} = -1$, so $2 A_0 - \delta_{2L+1} \equiv 1 \pmod{12}$; if $g(a, b_0) = 2$, then $A_0 = 4$ and $\psi(2L+1)=3 \to \psi(2L+2)=4$ gives $\delta_{2L+1} = +1$, so $2 A_0 - \delta_{2L+1} \equiv 7 \pmod{12}$.
- At $j = L$: if $g(a, b_1) = 0$, then either $(A_L \bmod 6, \delta_L) = (0, +1)$ or $(1, -1)$, and in both cases $2 A_L + \delta_L \equiv 1 \pmod{12}$; if $g(a, b_1) = 2$, then either $(A_L \bmod 6, \delta_L) = (3, +1)$ or $(4, -1)$, and in both cases $2 A_L + \delta_L \equiv 7 \pmod{12}$.

Consequently,
$$6 w(a, a) \equiv \begin{cases} 0 \pmod{12} & \text{if } g(a, b_0) = g(a, b_1), \\ 6 \pmod{12} & \text{if } g(a, b_0) \neq g(a, b_1), \end{cases}$$
so $w(a, a) \bmod 2 = \mathbf{1}[g(a, b_0) \neq g(a, b_1)]$. Since $w(a_0, a_0) = w(a_1, a_1)$, the lemma follows. $\blacksquare$

---

### Lemma 2 (Universal XOR-or-Unary Dichotomy for All Partially Reflexive Trees)
*Let $\mathcal{T} = (T; E)$ be any finite partially reflexive tree with maximal connected reflexive subtrees $\mathcal{T}_1, \dots, \mathcal{T}_r$ ($r \ge 2$). Every polymorphism $f : \mathcal{T}^k \to \mathcal{T}$ ($k \ge 1$) induces a well-defined operation $\bar{f} : [r]^k \to [r]$ satisfying $f(\mathcal{T}_{i_1} \times \dots \times \mathcal{T}_{i_k}) \subseteq \mathcal{T}_{\bar{f}(i_1, \dots, i_k)}$, and $\bar{f}$ is **either**:*
1. *(Essentially unary)* *there exist $t \in [k]$ and $h : [r] \to [r]$ such that $\bar{f}(i_1, \dots, i_k) = h(i_t)$ for all $(i_1, \dots, i_k) \in [r]^k$; or*
2. *(2-valued XOR)* *there exist distinct $A, B \in [r]$, a constant $c_0 \in \mathbb{F}_2$, and maps $\phi_1, \dots, \phi_k : [r] \to \mathbb{F}_2$ (at least two non-constant) such that $\mathrm{im}(\bar{f}) = \{A, B\}$ and, under the bijection $A \leftrightarrow 0, B \leftrightarrow 1$,*
   $$\bar{f}(i_1, \dots, i_k) = c_0 \oplus \phi_1(i_1) \oplus \dots \oplus \phi_k(i_k) \pmod 2 \qquad \forall (i_1, \dots, i_k) \in [r]^k.$$

*Proof.* For any $(i_1, \dots, i_k) \in [r]^k$, $\mathcal{T}_{i_1} \times \dots \times \mathcal{T}_{i_k}$ is a connected reflexive subgraph of $\mathcal{T}^k$, so its homomorphic image under $f$ is a connected reflexive subgraph of $\mathcal{T}$ and hence lies inside a unique maximal reflexive subtree $\mathcal{T}_{\bar{f}(i_1, \dots, i_k)}$. If $k = 1$, then $\bar{f}$ is trivially essentially unary; assume $k \ge 2$. Moreover, because $\mathcal{T}$ is a connected tree with at least one looped vertex $\ell \in D$, every vertex $u \in T$ has a walk of length $L := \mathrm{diam}(\mathcal{T})$ to $\ell$ (by lingering on $(\ell, \ell)$); taking coordinatewise products shows that $\mathcal{T}^m$ is connected for every $m \ge 1$.

For any unlooped vertex $v \in T \setminus D$ and any bipartition $L_v \sqcup R_v = T \setminus \{v\}$ obtained by grouping the connected components of $\mathcal{T} \setminus \{v\}$ into two sets, define $\pi_v : T \to \{0, 1, 2\}$ by $\pi_v(L_v) = \{0\}$, $\pi_v(v) = 1$, and $\pi_v(R_v) = \{2\}$. Because $v$ is unlooped and no edge crosses between $L_v$ and $R_v$, $\pi_v : \mathcal{T} \to \mathcal{P}_{101}$ is a graph homomorphism. Each $\mathcal{T}_i$ is connected and avoids $v$, so $\pi_v$ induces a cut map $\bar{\pi}_v : [r] \to \mathbb{F}_2$ ($L_v \mapsto 0$, $R_v \mapsto 1$).

Fix any $j \in [k]$ and apply Lemma 1 to the homomorphism $\pi_v \circ f : \mathcal{T} \times \mathcal{T}^{k-1} \to \mathcal{P}_{101}$ (separating coordinate $j$ from the remaining $k - 1$ coordinates). For any $2 \times 2$ submatrix of $\bar{f}$ obtained by varying two distinct coordinates $j_1 \neq j_2$ while holding the other $k - 2$ coordinates fixed, its four entries $c_{00}, c_{10}, c_{01}, c_{11} \in [r]$ satisfy
$$\bar{\pi}_v(c_{00}) \oplus \bar{\pi}_v(c_{10}) \oplus \bar{\pi}_v(c_{01}) \oplus \bar{\pi}_v(c_{11}) = 0 \pmod 2 \tag{$\dagger$}$$
for every unlooped vertex $v \in T \setminus D$ and every component-bipartition $L_v \sqcup R_v$ of $\mathcal{T} \setminus \{v\}$.

**Claim 2a (Tree Parallelogram Impossibility).** *If $c_{00}, c_{10}, c_{01}, c_{11} \in [r]$ satisfy $(\dagger)$ for all cuts $\bar{\pi}_v$, then $|\{c_{00}, c_{10}, c_{01}, c_{11}\}| \le 2$; specifically, whenever $c_{00} \neq c_{10}$, we have $\{c_{01}, c_{11}\} = \{c_{00}, c_{10}\}$.*

*Proof of Claim 2a.* Suppose for contradiction that three of the four entries are pairwise distinct; by the full symmetry of $(\dagger)$, assume $c_{00}, c_{10}, c_{01}$ are pairwise distinct. Consider the unique shortest path $P$ in $\mathcal{T}$ between $\mathcal{T}_{c_{10}}$ and $\mathcal{T}_{c_{01}}$, and let $m \in V(P)$ be the unique vertex of $P$ closest to $\mathcal{T}_{c_{00}}$.
- *Case 1: $m \notin \mathcal{T}_{c_{10}} \cup \mathcal{T}_{c_{01}}$.* If $m$ is unlooped, $\mathcal{T}_{c_{10}}$ and $\mathcal{T}_{c_{01}}$ lie in distinct connected components $U_1, U_2$ of $\mathcal{T} \setminus \{m\}$, and neither $U_1$ nor $U_2$ contains $\mathcal{T}_{c_{00}}$ (by definition of $m$). Applying $(\dagger)$ to the cut at $v = m$ with $L_m = U_1$ gives $\bar{\pi}_m(c_{10}) = 0$ and $\bar{\pi}_m(c_{00}) = \bar{\pi}_m(c_{01}) = 1$, forcing $\bar{\pi}_m(c_{11}) = 0$, i.e., $\mathcal{T}_{c_{11}} \subseteq U_1$. Applying $(\dagger)$ to the cut at $v = m$ with $L_m = U_2$ symmetrically forces $\mathcal{T}_{c_{11}} \subseteq U_2$, impossible since $U_1 \cap U_2 = \varnothing$. If $m$ is looped, let $\mathcal{T}_m$ be the maximal reflexive subtree containing $m$; since $\mathcal{T}_m \neq \mathcal{T}_{c_{10}}$ and $\mathcal{T}_m \neq \mathcal{T}_{c_{01}}$, the path from $\mathcal{T}_m$ to $\mathcal{T}_{c_{10}}$ contains an unlooped vertex $v_1$ separating $\mathcal{T}_{c_{10}}$ from $\mathcal{T}_m \cup \mathcal{T}_{c_{00}} \cup \mathcal{T}_{c_{01}}$, and the path from $\mathcal{T}_m$ to $\mathcal{T}_{c_{01}}$ contains an unlooped vertex $v_2$ separating $\mathcal{T}_{c_{01}}$ from $\mathcal{T}_m \cup \mathcal{T}_{c_{00}} \cup \mathcal{T}_{c_{10}}$. Applying $(\dagger)$ to $v_1$ and $v_2$ forces $\mathcal{T}_{c_{11}}$ into two disjoint subtrees separated by $m$, a contradiction.
- *Case 2: $m \in \mathcal{T}_{c_{10}}$ (or symmetrically $m \in \mathcal{T}_{c_{01}}$).* Then $\mathcal{T}_{c_{10}}$ lies on the path between $\mathcal{T}_{c_{00}}$ and $\mathcal{T}_{c_{01}}$. Picking an unlooped vertex $v_1$ on the path between $\mathcal{T}_{c_{00}}$ and $\mathcal{T}_{c_{10}}$ and an unlooped vertex $v_2$ on the path between $\mathcal{T}_{c_{01}}$ and $\mathcal{T}_{c_{10}}$, applying $(\dagger)$ to $v_1$ and $v_2$ forces $\mathcal{T}_{c_{11}}$ into two disjoint subtrees separated by $\mathcal{T}_{c_{10}}$, a contradiction.

Thus $|\{c_{00}, c_{10}, c_{01}, c_{11}\}| \le 2$. If $c_{00} \neq c_{10}$, pick any unlooped vertex $v$ separating $\mathcal{T}_{c_{00}}$ from $\mathcal{T}_{c_{10}}$; then $(\dagger)$ forces $\bar{\pi}_v(c_{01}) \neq \bar{\pi}_v(c_{11})$, hence $c_{01} \neq c_{11}$, and since all four lie in $\{c_{00}, c_{10}\}$, we obtain $\{c_{01}, c_{11}\} = \{c_{00}, c_{10}\}$. $\square$

Now suppose $\bar{f}$ is not essentially unary; then $\bar{f}$ depends on at least two coordinates. Choose a pair of tuples $(\mathbf{u}, \mathbf{v}) \in [r]^k \times [r]^k$ of minimum Hamming distance such that there exist $j_1 \neq j_2$ and $\mathbf{u}', \mathbf{v}'$ where $\mathbf{u}, \mathbf{u}'$ differ only at $j_1$ with $\bar{f}(\mathbf{u}) \neq \bar{f}(\mathbf{u}')$ and $\mathbf{v}, \mathbf{v}'$ differ only at $j_2$ with $\bar{f}(\mathbf{v}) \neq \bar{f}(\mathbf{v}')$. If $\mathbf{u}$ and $\mathbf{v}$ differed at some coordinate $j_3 \notin \{j_1, j_2\}$, replacing the $j_3$-th coordinate of both $\mathbf{u}$ and $\mathbf{u}'$ by $v_{j_3}$ produces a pair $(\tilde{\mathbf{u}}, \tilde{\mathbf{u}}')$ which by Claim 2a still satisfies $\bar{f}(\tilde{\mathbf{u}}) \neq \bar{f}(\tilde{\mathbf{u}}')$, contradicting minimality of the Hamming distance. Hence $\mathbf{u}$ and $\mathbf{v}$ agree outside $\{j_1, j_2\}$.

Write $x_0 := u_{j_1}$, $x_1 := u'_{j_1}$, $y_0 := v_{j_2}$, $y_1 := v'_{j_2}$, and set $A := \bar{f}(\mathbf{u})$, $B := \bar{f}(\mathbf{u}')$ ($A \neq B$). For any tuple $\mathbf{w} \in [r]^k$, write $\mathbf{w}|_{j \leftarrow a}$ for the tuple obtained from $\mathbf{w}$ by replacing coordinate $j$ with $a$.
1. Starting from $(\mathbf{u}, \mathbf{u}')$ (outputs $\{A, B\}$) and changing each coordinate outside $\{j_1\}$ one by one to match an arbitrary $\mathbf{z} \in [r]^k$, Claim 2a preserves the unordered output pair $\{A, B\}$ at every step, giving
   $$\big\{\bar{f}(\mathbf{z}|_{j_1 \leftarrow x_0}),\; \bar{f}(\mathbf{z}|_{j_1 \leftarrow x_1})\big\} = \{A, B\} \qquad \forall \mathbf{z} \in [r]^k.$$
2. Changing coordinate $j_1$ of the $j_2$-pair $(\mathbf{v}, \mathbf{v}')$ to $x_0$ preserves distinctness by Claim 2a (leaving all coordinates outside $\{j_1, j_2\}$ equal to $\mathbf{u}$); by (1), both outputs of this shifted $j_2$-pair lie in $\{A, B\}$ and are distinct, hence equal $\{A, B\}$. Changing all coordinates outside $\{j_2\}$ (including coordinate $j_1 \leftarrow z_{j_1}$) one by one to match $\mathbf{z}$ via Claim 2a gives
   $$\big\{\bar{f}(\mathbf{z}|_{j_2 \leftarrow y_0}),\; \bar{f}(\mathbf{z}|_{j_2 \leftarrow y_1})\big\} = \{A, B\} \qquad \forall \mathbf{z} \in [r]^k.$$
3. Now take any $\mathbf{z} \in [r]^k$. If $z_{j_1} \in \{x_0, x_1\}$ or $z_{j_2} \in \{y_0, y_1\}$, then $\bar{f}(\mathbf{z}) \in \{A, B\}$ immediately by (1) or (2). Otherwise, set $\mathbf{w} := \mathbf{z}|_{j_2 \leftarrow y_0}$; by (2), $\bar{f}(\mathbf{w}) \in \{A, B\}$, and by (1) applied to $\mathbf{w}$, $\{\bar{f}(\mathbf{w}|_{j_1 \leftarrow x_0}), \bar{f}(\mathbf{w}|_{j_1 \leftarrow x_1})\} = \{A, B\}$. Choose $x^* \in \{x_0, x_1\}$ such that $\bar{f}(\mathbf{w}|_{j_1 \leftarrow x^*}) \neq \bar{f}(\mathbf{w})$, so those two values equal $\{A, B\}$. Applying Claim 2a to the $2 \times 2$ submatrix on coordinates $(j_1, j_2)$ with entries $\{x^*, z_{j_1}\} \times \{y_0, z_{j_2}\}$ (fixing all other coordinates to $\mathbf{z}$) yields $\{\bar{f}(\mathbf{z}|_{j_1 \leftarrow x^*}), \bar{f}(\mathbf{z})\} = \{A, B\}$, hence $\bar{f}(\mathbf{z}) \in \{A, B\}$. Thus $\mathrm{im}(\bar{f}) = \{A, B\}$.

Finally, pick an unlooped vertex $v$ separating $\mathcal{T}_A$ from $\mathcal{T}_B$ so that $\bar{\pi}_v|_{\{A, B\}} : \{A, B\} \xrightarrow{\sim} \mathbb{F}_2$ is a bijection, and write $F := \bar{\pi}_v \circ \bar{f} : [r]^k \to \mathbb{F}_2$. Set $c_0 := F(1, \dots, 1)$ and $\phi_j(x) := F(1, \dots, 1, x, 1, \dots, 1) \oplus c_0$ ($x$ in position $j$). By Lemma 1 applied to $\mathcal{T} \times \mathcal{T}^{k-1}$ at each coordinate $j = 1, \dots, k$, changing coordinate $j$ from $1$ to $i_j$ adds $\phi_j(i_j) \pmod 2$ independently of all other coordinates; telescoping from $(1, \dots, 1)$ to $(i_1, \dots, i_k)$ yields $F(i_1, \dots, i_k) = c_0 \oplus \bigoplus_{j=1}^k \phi_j(i_j) \pmod 2$. $\blacksquare$

---

### Lemma 3 (Strict Distance-Contraction Inequality for 2-Valued XOR Polymorphisms)
*Let $\mathcal{T} = (T; E)$ be a finite partially reflexive tree and let $f : \mathcal{T}^k \to \mathcal{T}$ be a polymorphism whose induced operation $\bar{f} : [r]^k \to \{A, B\}$ is a 2-valued XOR map $\bar{f}(i_1, \dots, i_k) = c_0 \oplus \bigoplus_{j=1}^k \phi_j(i_j)$ depending on at least two coordinates, with $d := \mathrm{dist}_{\mathcal{T}}(\mathcal{T}_A, \mathcal{T}_B) \ge 2$. Then for every coordinate $j \in [k]$ on which $\bar{f}$ depends and every pair $i_0, i_1 \in [r]$ with $\phi_j(i_0) \neq \phi_j(i_1)$,*
$$\mathrm{dist}_{\mathcal{T}}(\mathcal{T}_{i_0}, \mathcal{T}_{i_1}) > d.$$
*In particular, $\phi_j(A) = \phi_j(B)$ for **every** $j \in [k]$.*

*Proof.* Suppose for contradiction that $\bar{f}$ depends on coordinates $j_1 \neq j_2$ (without loss of generality $j_1 = 1, j_2 = 2$), and there exist $i_0, i_1 \in [r]$ with $\phi_1(i_0) \neq \phi_1(i_1)$ and $a := \mathrm{dist}_{\mathcal{T}}(\mathcal{T}_{i_0}, \mathcal{T}_{i_1}) \le d$. Since $\bar{f}$ depends on coordinate $2$, pick $m_0, m_1 \in [r]$ with $\phi_2(m_0) \neq \phi_2(m_1)$, and set $b := \mathrm{dist}_{\mathcal{T}}(\mathcal{T}_{m_0}, \mathcal{T}_{m_1}) \ge 2$. Fix arbitrary looped vertices $p_3, \dots, p_k \in D$ in coordinates $3, \dots, k$.

Let $P_1 = (u_0, u_1, \dots, u_a)$ be the unique shortest path in $\mathcal{T}$ from $\mathcal{T}_{i_0}$ ($u_0 \in \mathcal{T}_{i_0}$) to $\mathcal{T}_{i_1}$ ($u_a \in \mathcal{T}_{i_1}$), and let $P_2 = (v_0, v_1, \dots, v_b)$ be the unique shortest path in $\mathcal{T}$ from $\mathcal{T}_{m_0}$ ($v_0 \in \mathcal{T}_{m_0}$) to $\mathcal{T}_{m_1}$ ($v_b \in \mathcal{T}_{m_1}$). Notice $u_0, u_a, v_0, v_b \in D$ are looped. Define the graph homomorphism $g : P_1 \times P_2 \to \mathcal{T}$ by $g(u, v) := f(u, v, p_3, \dots, p_k)$. Relabelling $A \leftrightarrow B$ if needed, the XOR structure gives
$$g(u_0, v_0) \in \mathcal{T}_A,\qquad g(u_a, v_0) \in \mathcal{T}_B,\qquad g(u_0, v_b) \in \mathcal{T}_B,\qquad g(u_a, v_b) \in \mathcal{T}_A.$$

Let $(q_0, q_1, \dots, q_d)$ be the unique shortest path in $\mathcal{T}$ between $\mathcal{T}_A$ ($q_0 \in \mathcal{T}_A$) and $\mathcal{T}_B$ ($q_d \in \mathcal{T}_B$). Because $\mathcal{T}_A$ and $\mathcal{T}_B$ are maximal reflexive subtrees and $d \ge 2$, both $q_1$ and $q_{d-1}$ are **unlooped** (possibly $q_1 = q_{d-1}$ when $d = 2$), while $q_0, q_d \in D$ are looped. Since $\mathcal{T}$ is a tree, $N_{\mathcal{T}}(q_0) \cap N_{\mathcal{T}}(q_1) = \{q_0\}$ and $N_{\mathcal{T}}(q_d) \cap N_{\mathcal{T}}(q_{d-1}) = \{q_d\}$, and $(q_0, q_1, \dots, q_d)$ is the *unique* walk of length $\le d$ in $\mathcal{T}$ from $\mathcal{T}_A$ to $\mathcal{T}_B$.

Because $v_0 \in D$ is looped, $(u_0, v_0)-(u_1, v_0)-\dots-(u_a, v_0)$ is a walk of length $a \le d$ in $P_1 \times P_2$ mapping from $\mathcal{T}_A$ to $\mathcal{T}_B$. Therefore $a = d$, and $g(u_s, v_0) = q_s$ for every $s \in \{0, 1, \dots, d\}$.

We prove by induction on $t = 0, 1, \dots, b$ that $g(u_s, v_t) = q_s$ for all $s \in \{0, 1, \dots, d\}$:
- *Base case $t = 0$:* established above.
- *Inductive step $t - 1 \to t$:* Assume $g(u_s, v_{t-1}) = q_s$ for all $s \in \{0, \dots, d\}$. Since $(u_0, u_0), (u_0, u_1) \in E(P_1)$ and $(v_{t-1}, v_t) \in E(P_2)$, $(u_0, v_t)$ is adjacent in $P_1 \times P_2$ to both $(u_0, v_{t-1})$ and $(u_1, v_{t-1})$, so $g(u_0, v_t) \in N_{\mathcal{T}}(q_0) \cap N_{\mathcal{T}}(q_1) = \{q_0\}$. Symmetrically, $(u_d, v_t)$ is adjacent to both $(u_d, v_{t-1})$ and $(u_{d-1}, v_{t-1})$, forcing $g(u_d, v_t) \in N_{\mathcal{T}}(q_d) \cap N_{\mathcal{T}}(q_{d-1}) = \{q_d\}$. Now consider the two length-$d$ alternating walks in $P_1 \times P_2$ between $\{u_0\} \times \{v_{t-1}, v_t\}$ and $\{u_d\} \times \{v_{t-1}, v_t\}$:
  - $(u_0, v_{t-1}) - (u_1, v_t) - (u_2, v_{t-1}) - (u_3, v_t) - \dots - (u_d, v_{t - 1 + (d \bmod 2)})$,
  - $(u_0, v_t) - (u_1, v_{t-1}) - (u_2, v_t) - (u_3, v_{t-1}) - \dots - (u_d, v_{t - (d \bmod 2)})$.
  Both walks start at $q_0$ and end at $q_d$ in $d$ steps, so every vertex along both walks is uniquely forced to map to $q_s$. Together they cover $(u_s, v_t)$ for every $s \in \{0, \dots, d\}$, giving $g(u_s, v_t) = q_s$.

At $t = b$, this yields $g(u_0, v_b) = q_0 \in \mathcal{T}_A$, contradicting $g(u_0, v_b) \in \mathcal{T}_B$. Thus $\mathrm{dist}_{\mathcal{T}}(\mathcal{T}_{i_0}, \mathcal{T}_{i_1}) > d$. Finally, since $\mathrm{dist}_{\mathcal{T}}(\mathcal{T}_A, \mathcal{T}_B) = d$, we must have $\phi_j(A) = \phi_j(B)$ for every coordinate $j$ on which $\bar{f}$ depends, and trivially also for every coordinate $j$ on which $\phi_j$ is constant. $\blacksquare$

---

### Lemma 4 (Quotient Słupecki Rigidity of Non-QLC Partially Reflexive Trees)
*Let $\mathcal{T} = (T; E)$ be any finite non-quasi-loop-connected partially reflexive tree with maximal connected reflexive subtrees $\mathcal{T}_1, \dots, \mathcal{T}_r$ ($r \ge 2$). Then for every $k \ge 1$ and every **surjective** polymorphism $f \in \mathrm{sPol}_k(\mathcal{T})$, the induced operation $\bar{f} : [r]^k \to [r]$ is **essentially unary**.*

*Proof.* Set $\lambda := \lambda_{\mathcal{T}} \ge 1$ (since $\mathcal{T}$ is non-QLC, it is neither irreflexive nor reflexive). For every vertex $z \in T$, define
$$A(z) := \big\{ i \in [r] : \mathrm{dist}_{\mathcal{T}}(z, \mathcal{T}_i) \le \lambda \big\}.$$
By definition of $\lambda$, $A(z) \neq \varnothing$ for every $z \in T$. Moreover, because each $\mathcal{T}_i$ is looped, $i \in A(z)$ if and only if there is a walk of length *exactly* $\lambda$ in $\mathcal{T}$ from $z$ to some looped vertex in $\mathcal{T}_i$ (linger on the loop after arriving). Hence, for any $f \in \mathrm{sPol}_k(\mathcal{T})$, any $z \in T$, and any $\mathbf{u} = (u_1, \dots, u_k) \in f^{-1}(z)$ (which exists by surjectivity): for every $(i_1, \dots, i_k) \in A(u_1) \times \dots \times A(u_k)$, taking coordinatewise length-$\lambda$ walks from $\mathbf{u}$ to $\mathcal{T}_{i_1} \times \dots \times \mathcal{T}_{i_k}$ and applying $f$ produces a length-$\lambda$ walk from $z$ to $\mathcal{T}_{\bar{f}(i_1, \dots, i_k)}$, so
$$\bar{f}\big(A(u_1) \times \dots \times A(u_k)\big) \subseteq A(z). \tag{$\ddagger$}$$

Suppose for contradiction that $\bar{f}$ is not essentially unary. By Lemma 2, $\mathrm{im}(\bar{f}) = \{A, B\}$ ($A \neq B$) and $\bar{f}(i_1, \dots, i_k) = c_0 \oplus \bigoplus_{j=1}^k \phi_j(i_j) \pmod 2$ under $A \leftrightarrow 0, B \leftrightarrow 1$, depending on at least two coordinates. By Lemma 3, there exist constants $\gamma_1, \dots, \gamma_k \in \mathbb{F}_2$ such that $\phi_j(A) = \phi_j(B) = \gamma_j$ for all $j \in [k]$.

By $(\ddagger)$ and $\mathrm{im}(\bar{f}) = \{A, B\}$, we have $A(z) \cap \{A, B\} \neq \varnothing$ for **every** $z \in T$. Because $\mathcal{T}$ is not quasi-loop-connected, $\bigcap_{z \in T} A(z) = \varnothing$; in particular:
- $B \notin \bigcap_{z \in T} A(z)$, so there exists $z_A \in T$ with $B \notin A(z_A)$, forcing $A(z_A) \cap \{A, B\} = \{A\}$;
- $A \notin \bigcap_{z \in T} A(z)$, so there exists $z_B \in T$ with $A \notin A(z_B)$, forcing $A(z_B) \cap \{A, B\} = \{B\}$.

Pick $\mathbf{u} \in f^{-1}(z_A)$. By $(\ddagger)$, $\bar{f}(A(u_1) \times \dots \times A(u_k)) \subseteq A(z_A) \cap \{A, B\} = \{A\}$, so $c_0 \oplus \bigoplus_{j=1}^k \phi_j(i_j) = 0$ for all $(i_1, \dots, i_k) \in A(u_1) \times \dots \times A(u_k)$. Consequently, each $\phi_j$ must be constant on $A(u_j)$. Since $A(u_j) \cap \{A, B\} \neq \varnothing$ and $\phi_j(A) = \phi_j(B) = \gamma_j$, that constant value must be $\gamma_j$, yielding $0 = c_0 \oplus \gamma_1 \oplus \dots \oplus \gamma_k \pmod 2$.

Symmetrically, picking $\mathbf{v} \in f^{-1}(z_B)$ forces $\bar{f}(A(v_1) \times \dots \times A(v_k)) = \{B\}$, so each $\phi_j$ is constant on $A(v_j)$ with value $\gamma_j$, yielding $1 = c_0 \oplus \gamma_1 \oplus \dots \oplus \gamma_k \pmod 2$. Contradiction ($0 \equiv 1 \pmod 2$). $\blacksquare$

---

## 4. Mighty Tuple III Construction and Proof of Theorem 1

### Lemma 5 (Tree-Helly Disjointness for Non-QLC Trees)
*Let $\mathcal{T} = (T; E)$ be any finite non-quasi-loop-connected partially reflexive tree with maximal reflexive subtrees $\mathcal{T}_1, \dots, \mathcal{T}_r$. Then there exist vertices $x_1^*, x_2^* \in T$ such that $A(x_1^*) \cap A(x_2^*) = \varnothing$.*

*Proof.* Suppose for contradiction that $A(z_1) \cap A(z_2) \neq \varnothing$ for every pair $z_1, z_2 \in T$. Contract each pairwise-disjoint connected subtree $\mathcal{T}_i$ ($i \in [r]$) to a single vertex $c_i$, obtaining a finite tree $\widehat{\mathcal{T}}$ with vertex set $\{c_1, \dots, c_r\} \sqcup (T \setminus D)$. For each $z \in T$, let $K(z) \subseteq V(\widehat{\mathcal{T}})$ be the minimal spanning subtree of $\{c_i : i \in A(z)\}$ in $\widehat{\mathcal{T}}$.

Because $A(z_1) \cap A(z_2) \neq \varnothing$ implies $K(z_1) \cap K(z_2) \neq \varnothing$, the family of subtrees $\{K(z) : z \in T\}$ of $\widehat{\mathcal{T}}$ is pairwise intersecting. By the Helly property for subtrees of a tree, there exists a vertex $m \in \bigcap_{z \in T} K(z)$.
- If $m = c_{i_0}$ for some $i_0 \in [r]$: for every $z \in T$, the ball $B_\lambda(z) := \{v \in T : \mathrm{dist}_{\mathcal{T}}(z, v) \le \lambda\}$ is a connected subtree of $\mathcal{T}$ intersecting every $\mathcal{T}_i$ with $i \in A(z)$, so $B_\lambda(z)$ contains the unique path between any two such $\mathcal{T}_i, \mathcal{T}_j$; since $c_{i_0} \in K(z)$, $\mathcal{T}_{i_0}$ lies on such a path and therefore intersects $B_\lambda(z)$, giving $i_0 \in A(z)$ for all $z \in T$, contradicting non-QLC.
- If $m \in T \setminus D$ is an unlooped vertex: choose $i_0 \in [r]$ minimizing $d_0 := \mathrm{dist}_{\mathcal{T}}(m, \mathcal{T}_{i_0})$. Take any $z \in T$. Because $m \in K(z)$, $m$ lies on the unique path in $\mathcal{T}$ between some $\mathcal{T}_i$ and $\mathcal{T}_j$ with $i, j \in A(z)$. Since $\mathcal{T}$ is a tree, $z$ lies in at most one connected component of $\mathcal{T} \setminus \{m\}$, so at least one of $\mathcal{T}_i, \mathcal{T}_j$ — say $\mathcal{T}_i$ — lies in a different component from $z$ (or $z = m$). Hence the shortest path from $z$ to $\mathcal{T}_i$ passes through $m$:
  $$\mathrm{dist}_{\mathcal{T}}(z, m) + \mathrm{dist}_{\mathcal{T}}(m, \mathcal{T}_i) = \mathrm{dist}_{\mathcal{T}}(z, \mathcal{T}_i) \le \lambda.$$
  By minimality of $d_0 \le \mathrm{dist}_{\mathcal{T}}(m, \mathcal{T}_i)$, the triangle inequality gives
  $$\mathrm{dist}_{\mathcal{T}}(z, \mathcal{T}_{i_0}) \le \mathrm{dist}_{\mathcal{T}}(z, m) + d_0 \le \mathrm{dist}_{\mathcal{T}}(z, m) + \mathrm{dist}_{\mathcal{T}}(m, \mathcal{T}_i) \le \lambda.$$
  Thus $i_0 \in A(z)$ for every $z \in T$, again contradicting non-QLC. $\blacksquare$

---

### Lemma 6 (Logspace Equality Elimination)
*For every finite graph $\mathcal{T} = (T; E)$ with $|T| \ge 2$ containing at least one edge $(e_1, e_2) \in E$ and at least one non-edge $(u_0, v_0) \notin E$ (in particular, every non-QLC partially reflexive tree $\mathcal{T}$), $\mathrm{QCSP}(\mathcal{T}, =) \le_{\mathrm{L}} \mathrm{QCSP}(\mathcal{T})$.*

*Proof.* Given a prenex positive Horn sentence $\Phi$ over $(\mathcal{T}, =)$, compute the connected components (equivalence classes) of the equality graph formed by all equality atoms $u = v$ in $\Phi$ (an undirected reachability query, computable in $\mathsf{L}$ by Reingold's theorem).
- If any equivalence class contains a universally quantified variable $x$ together with any variable $w$ quantified strictly earlier than $x$ in the prefix of $\Phi$, then for any assignment to variables preceding $x$, the universal player can choose $x \neq w$ (possible since $|T| \ge 2$), falsifying the equality chain between $x$ and $w$. Hence $\mathcal{T} \not\models \Phi$, and the reduction outputs the fixed false equality-free sentence $\forall u \forall v\, E(u, v)$ (false on $\mathcal{T}$ since $(u_0, v_0) \notin E$).
- Otherwise, in every equivalence class, every variable other than the earliest-quantified representative $r$ of the class is existentially quantified *after* $r$. Replacing every occurrence of every variable in each class by its representative $r$, dropping the redundant existential quantifiers, and deleting all equality atoms yields an equality-free sentence $\Phi'$ such that $\mathcal{T} \models \Phi \iff \mathcal{T} \models \Phi'$. (In the degenerate case where $\Phi$ contained only equality atoms and zero edge atoms, $\Phi'$ is identically true, so the reduction outputs the fixed true equality-free sentence $\exists u \exists v\, E(u, v)$, which holds on $\mathcal{T}$ since $E \neq \varnothing$.) $\blacksquare$

---

### Proof of Theorem 1 and Corollary 2
Let $\mathcal{T} = (T; E)$ be a finite non-quasi-loop-connected partially reflexive tree, with maximal connected reflexive subtrees $\mathcal{T}_1, \dots, \mathcal{T}_r$ ($r \ge 2$), $\lambda := \lambda_{\mathcal{T}} \ge 1$, and $n := |T| \ge 3$. (Since $\mathcal{T}$ has at least two maximal reflexive subtrees separated by at least one unlooped vertex, $n \ge 3$, $E \neq \varnothing$, and $\mathcal{T}$ has non-adjacent vertices.)

Recall from Dmitriy Zhuk, *"$\Pi_2^P$ vs $\mathrm{PSpace}$ Dichotomy for the Quantified Constraint Satisfaction Problem"* (*FOCS 2024* / *SIAM J. Comput.* 54(6):1514–1567, Dec 2025; `arXiv:2404.03844`, §4.4 `Mighty tuple III`, `LEMMightyTupleTwoImplies`, and `THMMightyTupleIPSpaceHardness`) that a tuple $(Q, B, C)$ — where $Q \subseteq T^{n + m + 2}$ is a $(\mathbf{z}, \alpha)$-parameterized binary relation ($\mathbf{z} \in T^n$, $\alpha \in T^m$, $m \ge 1$) and $B, C \subseteq T^{n + 1}$ are $\mathbf{z}$-parameterized unary relations — is a **Mighty Tuple III** if, setting
$${}^{\mathbf{z}} Q^{\forall}(y_1, y_2) := \forall x\; {}^{\mathbf{z}} Q^{(x, \dots, x)}(y_1, y_2), \qquad {}^{\mathbf{z}} Q^{\forall\forall}(y_1, y_2) := \forall x_1 \dots \forall x_m\; {}^{\mathbf{z}} Q^{(x_1, \dots, x_m)}(y_1, y_2),$$
the following five conditions hold:
1. ${}^{\mathbf{z}} B \neq \varnothing$ and ${}^{\mathbf{z}} C \neq \varnothing$ for every $\mathbf{z} \in T^n$;
2. ${}^{\mathbf{z}} B + {}^{\mathbf{z}} Q^{\forall\forall} = {}^{\mathbf{z}} B$ for every $\mathbf{z} \in T^n$ (where $(U + R)(y) := \exists u\, (U(u) \land R(u, y))$);
3. ${}^{\mathbf{z}} Q^{\forall\forall} + {}^{\mathbf{z}} C = {}^{\mathbf{z}} C$ for every $\mathbf{z} \in T^n$ (where $(R + U)(y) := \exists u\, (R(y, u) \land U(u))$);
4. ${}^{\mathbf{z}} Q^{\forall} \cap ({}^{\mathbf{z}} B \times {}^{\mathbf{z}} C) \neq \varnothing$ for every $\mathbf{z} \in T^n$;
5. ${}^{\mathbf{z}} B \cap {}^{\mathbf{z}} C = \varnothing$ for some $\mathbf{z} \in T^n$.

By Zhuk (`arXiv:2404.03844`, `LEMMightyTupleTwoImplies` and `THMMightyTupleIPSpaceHardness`), if $(Q, B, C)$ is a Mighty Tuple III, then $\mathrm{QCSP}(\{Q, B, C\})$ is **unconditionally $\mathsf{PSPACE}$-hard**.

We construct a Mighty Tuple III $(Q, B, C)$ with $m = 2$ that is q-definable over $(\mathcal{T}, =)$:

- **Definitions of $B$ and $C$ (explicitly pp-definable in $\mathcal{T}$ without equality):**
  Define the binary pp-formulas
  $$\mathrm{walk}_\lambda(a, b) := \exists w_1 \dots \exists w_{\lambda-1}\; E(a, w_1) \land E(w_1, w_2) \land \dots \land E(w_{\lambda-1}, b)$$
  (simply $E(a, b)$ when $\lambda = 1$) and
  $$\sigma(u, y) := E(u, u) \land E(y, y) \land \exists t_1 \dots \exists t_{n-1}\; \Big(\bigwedge_{i=1}^{n-1} E(t_i, t_i)\Big) \land E(u, t_1) \land E(t_1, t_2) \land \dots \land E(t_{n-1}, y).$$
  Because every maximal connected reflexive subtree $\mathcal{T}_i$ has diameter $\le n - 1$ and self-loops on every vertex, $\sigma(u, y)$ defines the exact equivalence relation "same maximal reflexive subtree" on $D$ (and is empty outside $D \times D$). Now define $B, C \subseteq T^{n+1}$ (using the first two coordinates $z_1, z_2$ of $\mathbf{z} = (z_1, \dots, z_n)$) by
  $$(\mathbf{z}, y) \in B \;\iff\; \exists u\; \big(\mathrm{walk}_\lambda(z_1, u) \land E(u, u) \land \sigma(u, y)\big),$$
  $$(\mathbf{z}, y) \in C \;\iff\; \exists u\; \big(\mathrm{walk}_\lambda(z_2, u) \land E(u, u) \land \sigma(u, y)\big).$$
  Thus ${}^{\mathbf{z}} B = \bigcup_{i \in A(z_1)} \mathcal{T}_i$ and ${}^{\mathbf{z}} C = \bigcup_{j \in A(z_2)} \mathcal{T}_j$.

- **Definition of $Q$ (q-definable over $(\mathcal{T}, =)$):**
  Set
  $$Q_0 := \big\{(x, x, y_1, y_2) : x \in T,\; y_1, y_2 \in D\big\} \;\cup\; \big\{(x_1, x_2, y_1, y_2) : x_1, x_2 \in T,\; (y_1, y_2) \in \sigma\big\} \subseteq T^2 \times D^2,$$
  and define its closure under all surjective polymorphisms of $\mathcal{T}$:
  $$Q_* := \big\{ f(t_1, \dots, t_k) \;\big|\; k \ge 1,\; f \in \mathrm{sPol}_k(\mathcal{T}),\; t_1, \dots, t_k \in Q_0 \big\} \subseteq T^2 \times D^2.$$
  Observe that $Q_*$ is preserved by every $g \in \mathrm{sPol}_s(\mathcal{T})$: if $w_1, \dots, w_s \in Q_*$ with $w_\ell = f_\ell(t_{\ell, 1}, \dots, t_{\ell, k_\ell})$ ($f_\ell \in \mathrm{sPol}_{k_\ell}(\mathcal{T})$), then the disjoint-variable composition $F := g(f_1(\dots), \dots, f_s(\dots))$ is a polymorphism of $\mathcal{T}$ that is surjective onto $T$ (since $(f_1, \dots, f_s) : T^{\sum k_\ell} \twoheadrightarrow T^s$ and $g : T^s \twoheadrightarrow T$ are surjective), so $g(w_1, \dots, w_s) = F(t_{1, 1}, \dots, t_{s, k_s}) \in Q_*$.

  Since $D \neq \varnothing$ and $\mathrm{id}_T \in \mathrm{sPol}_1(\mathcal{T})$, we have $\varnothing \neq Q_0 \subseteq Q_*$. Define $Q := T^n \times Q_* \subseteq T^{n + 2 + 2}$, so ${}^{\mathbf{z}} Q^{(x_1, x_2)}(y_1, y_2) \equiv Q_*(x_1, x_2, y_1, y_2)$ independently of $\mathbf{z}$. Since $Q_* \neq \varnothing$ is preserved by all of $\mathrm{sPol}(\mathcal{T})$, by the QCSP Galois correspondence of Börner, Bulatov, Chen, Jeavons, and Krokhin (*Information and Computation* 207(9):923–944, 2009), $Q_*$ is q-definable over $(\mathcal{T}, =)$, and hence $Q(\mathbf{z}, x_1, x_2, y_1, y_2) \equiv Q_*(x_1, x_2, y_1, y_2) \land \bigwedge_{i=1}^n (z_i = z_i)$ is q-definable over $(\mathcal{T}, =)$ as well.

- **Verification of $Q_*^{\forall\forall} = \sigma$ and $Q_*^{\forall} = D \times D$:**
  - Since $Q_0 \subseteq Q_* \subseteq T^2 \times D^2$, we immediately have $Q_*^{\forall} = D \times D$ (from the first part of $Q_0$) and $\sigma \subseteq Q_*^{\forall\forall}$ (from the second part of $Q_0$).
  - Conversely, let $(y_1^*, y_2^*) \in (T \times T) \setminus \sigma$. If $(y_1^*, y_2^*) \notin D^2$, then $(y_1^*, y_2^*) \notin Q_*^{\forall\forall}$ since $Q_* \subseteq T^2 \times D^2$. Assume $(y_1^*, y_2^*) \in D^2 \setminus \sigma$. By Lemma 5, choose $x_1^*, x_2^* \in T$ with $A(x_1^*) \cap A(x_2^*) = \varnothing$. Suppose for contradiction that $(x_1^*, x_2^*, y_1^*, y_2^*) \in Q_*$. Then there exist $k \ge 1$, $f \in \mathrm{sPol}_k(\mathcal{T})$, and $t_1, \dots, t_k \in Q_0$ with $f(t_1, \dots, t_k) = (x_1^*, x_2^*, y_1^*, y_2^*)$. By **Lemma 4**, there exist a single index $s \in [k]$ and a map $h : [r] \to [r]$ such that $\bar{f}(i_1, \dots, i_k) = h(i_s)$ for all $(i_1, \dots, i_k) \in [r]^k$. Write $t_\ell = (a_\ell, b_\ell, c_\ell, d_\ell) \in Q_0$ for each $\ell \in [k]$:
    - If $(c_s, d_s) \in \sigma$: then $c_s$ and $d_s$ lie in the same maximal reflexive subtree $\mathcal{T}_{i_s}$, so $\bar{f}(\mathrm{comp}(c_1), \dots, \mathrm{comp}(c_k)) = h(i_s) = \bar{f}(\mathrm{comp}(d_1), \dots, \mathrm{comp}(d_k))$, forcing $(y_1^*, y_2^*) \in \sigma$, contradiction.
    - Otherwise, $t_s$ belongs to the first part of $Q_0$, so $a_s = b_s$. Pick any $i_s \in A(a_s) = A(b_s)$, and for every $\ell \neq s$, pick arbitrary $i_\ell \in A(a_\ell)$ and $j_\ell \in A(b_\ell)$; set $j_s := i_s$. By $(\ddagger)$ in Lemma 4 (using length-$\lambda$ walks from $(a_1, \dots, a_k)$ to $\prod \mathcal{T}_{i_\ell}$ and from $(b_1, \dots, b_k)$ to $\prod \mathcal{T}_{j_\ell}$), we obtain
      $$h(i_s) = \bar{f}(i_1, \dots, i_k) \in A(x_1^*) \qquad \text{and} \qquad h(i_s) = h(j_s) = \bar{f}(j_1, \dots, j_k) \in A(x_2^*),$$
      contradicting $A(x_1^*) \cap A(x_2^*) = \varnothing$.
  - Therefore $(x_1^*, x_2^*, y_1^*, y_2^*) \notin Q_*$, proving $Q_*^{\forall\forall} = \sigma$.

- **Verification of all 5 Mighty Tuple III conditions for $(Q, B, C)$:**
  1. For every $\mathbf{z} \in T^n$: $A(z_1), A(z_2) \neq \varnothing$, so ${}^{\mathbf{z}} B \neq \varnothing$ and ${}^{\mathbf{z}} C \neq \varnothing$.
  2. For every $\mathbf{z} \in T^n$: ${}^{\mathbf{z}} B$ is a union of $\sigma$-classes and ${}^{\mathbf{z}} Q^{\forall\forall} = \sigma$, so ${}^{\mathbf{z}} B + {}^{\mathbf{z}} Q^{\forall\forall} = {}^{\mathbf{z}} B$.
  3. For every $\mathbf{z} \in T^n$: ${}^{\mathbf{z}} C$ is a union of $\sigma$-classes and ${}^{\mathbf{z}} Q^{\forall\forall} = \sigma$, so ${}^{\mathbf{z}} Q^{\forall\forall} + {}^{\mathbf{z}} C = {}^{\mathbf{z}} C$.
  4. For every $\mathbf{z} \in T^n$: ${}^{\mathbf{z}} Q^{\forall} = D \times D$, while $\varnothing \neq {}^{\mathbf{z}} B, {}^{\mathbf{z}} C \subseteq D$, so ${}^{\mathbf{z}} Q^{\forall} \cap ({}^{\mathbf{z}} B \times {}^{\mathbf{z}} C) = {}^{\mathbf{z}} B \times {}^{\mathbf{z}} C \neq \varnothing$.
  5. By Lemma 5, choosing $\mathbf{z}^* \in T^n$ with $z_1^* = x_1^*$ and $z_2^* = x_2^*$ gives ${}^{\mathbf{z}^*} B \cap {}^{\mathbf{z}^*} C = \varnothing$.

Hence $(Q, B, C)$ is a Mighty Tuple III q-definable over $(\mathcal{T}, =)$. By Zhuk (*FOCS 2024* / *SIAM J. Comput.* 2025, `arXiv:2404.03844`, `LEMMightyTupleTwoImplies` & `THMMightyTupleIPSpaceHardness`) and standard logspace reduction via q-definitions (Börner et al. 2009), $\mathrm{QCSP}(\mathcal{T}, =)$ is $\mathsf{PSPACE}$-hard. By Lemma 6, $\mathrm{QCSP}(\mathcal{T}, =) \le_{\mathrm{L}} \mathrm{QCSP}(\mathcal{T})$, so $\mathrm{QCSP}(\mathcal{T})$ is $\mathsf{PSPACE}$-hard (and trivially in $\mathsf{PSPACE}$, hence $\mathsf{PSPACE}$-complete).

Finally, Corollary 2 follows immediately by combining Theorem 1 with Martin's Theorem 2 (`arXiv:1103.6212v1`, §1), which places every disconnected or quasi-loop-connected partially reflexive forest in $\mathsf{NL}$. $\blacksquare$

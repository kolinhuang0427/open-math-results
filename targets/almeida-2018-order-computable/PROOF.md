# Disproof of Order Computability for General Decidable Locally Finite Pseudovarieties

## Problem Statement

In Jorge Almeida and Alfredo Costa, *"Profinite topologies"* ([`arXiv:1804.08004v1`](https://arxiv.org/abs/1804.08004), Section 2.6, `L1846–1854`), extending Almeida and Steinberg (*Proc. Lond. Math. Soc.* **80**(1):50–74, 2000) to general finite algebras:

> A decidable locally finite pseudovariety $\mathbf{V}$ is said to be **order computable** if the function $n \mapsto |\overline{\Omega}_n \mathbf{V}|$ is computable. It is asked whether every decidable locally finite pseudovariety is order computable.

**Result (Negative for General Finite Algebras).** There exists a decidable, locally finite pseudovariety $\mathbf{V}$ of finite algebras over the finite signature $\Sigma = (*, m, 0)$ (binary multiplication $*$, ternary majority operation $m$, nullary constant $0$) that is **not** order computable.

> *Scope Note:* This construction uses a non-associative binary operation $*$ together with a ternary majority operation $m$. It refutes the verbatim general-algebra statement in `arXiv:1804.08004v1` Section 2.6 (`L1846–1854`); the specialization to associative **finite semigroups** (from Almeida–Steinberg, *PLMS* 2000, paywalled VoR not accessed) remains open.

---

## Construction

Fix a standard effective enumeration $(M_e)_{e \ge 2}$ of deterministic Turing machines. Let $K = \{e \ge 2 : M_e(\varepsilon)\downarrow\}$, and for $e \in K$, let $T(e) := \mathrm{steps}(M_e) + 2 \ge 2$ (where $\mathrm{steps}(M_e) \ge 0$ is the exact halting step count of $M_e(\varepsilon)$).

### 1. The Cyclic Halting Algebra $A_{e, p}$ ($e \ge 2, p \ge 2$)

Define a finite $\Sigma$-algebra $A_{e, p}$ with underlying set of cardinality $e p + 2e - 1$ (for $e \ge 3$, or $2p + 3$ for $e = 2$):
- Zero element $0$.
- Generators $a_1, \dots, a_e$.
- Entry chain $g_2, \dots, g_{e-1}$ (empty if $e = 2$).
- Cycle states $(s_k, j)$ for $k \in \mathbb{Z}/p\mathbb{Z}$ and $j \in \{0, \dots, e-1\}$, writing $s_k := (s_k, 0)$.

Define the binary operation $*$ on $A_{e, p}$ by:
1. $a_i * a_i = a_i$ for all $1 \le i \le e$; and $s_0 * s_0 = s_0$.
2. Entry chain: $a_1 * a_2 = s_0$ if $e = 2$; otherwise $a_1 * a_2 = g_2$, $g_r * a_{r+1} = g_{r+1}$ ($2 \le r \le e-2$), and $g_{e-1} * a_e = s_0$.
3. Cycle transitions: $(s_k, j-1) * a_j = (s_k, j)$ ($1 \le j \le e-1$) and $(s_k, e-1) * a_e = s_{k+1 \bmod p}$ for all $k \in \mathbb{Z}/p\mathbb{Z}$.
4. All other products $x * y = 0$.

Define the ternary operation $m$ on $A_{e, p}$ by
$$m(x, y, z) = \begin{cases} x & \text{if } x = y \text{ or } x = z, \\ y & \text{if } y = z, \\ 0 & \text{if } x, y, z \text{ are pairwise distinct.} \end{cases}$$

### 2. The Acyclic Template $A^{\mathrm{acyc}}_e$ ($e \ge 2$)

Define $A^{\mathrm{acyc}}_e$ identically on $\{0, a_1, \dots, a_e, g_2, \dots, g_{e-1}\}$ together with three acyclic stages $k \in \{-1, 0, 1\}$, $(s_k, j)$ ($0 \le j \le e-1$), where:
- $(s_k, j-1) * a_j = (s_k, j)$ ($1 \le j \le e-1$),
- $(s_{-1}, e-1) * a_e = s_0$, $(s_0, e-1) * a_e = s_1$, and $(s_1, e-1) * a_e = 0$,
- $a_i * a_i = a_i$ ($1 \le i \le e$) and $s_0 * s_0 = s_0$, and all other products are $0$, with the same $m$.

### 3. The Pseudovariety $\mathbf{V}$

Let $\mathcal{K} = \{A_{e, T(e)} : e \in K\} \cup \{A^{\mathrm{acyc}}_e : e \ge 2\}$, and define
$$\mathbf{V} = \mathsf{HSP}_{\mathrm{fin}}(\mathcal{K})$$
(closure of $\mathcal{K}$ under homomorphic images, subalgebras, and finite direct products).

---

## Proofs of All Required Properties

### Lemma 1 (Congruence Distributivity & Jónsson's Lemma)
Every algebra in $\mathcal{K}$ satisfies the axioms $0 * x = x * 0 = 0$ and the majority identities
$$m(x, x, y) = m(x, y, x) = m(y, x, x) = x.$$
Hence $\mathbf{V}$ lies in a congruence-distributive variety. For any finite $B \in \mathsf{HSP}_{\mathrm{fin}}(\mathcal{K})$, $B \in \mathsf{HSP}(K_1, \dots, K_r)$ for finitely many $K_i \in \mathcal{K}$; since any ultraproduct of a finite set of finite algebras belongs to that set, **Jónsson's Lemma** implies that every subdirectly irreducible (SI) algebra $Q \in \mathbf{V}$ belongs to $\mathsf{HS}(\mathcal{K})$. By Birkhoff's Subdirect Representation Theorem, for any finite $\Sigma$-algebra $B$:
$$B \in \mathbf{V} \iff B \models \{0*x = x*0 = 0,\, m\text{-majority}\} \text{ and every SI quotient } Q \text{ of } B \text{ lies in } \mathsf{HS}(\mathcal{K}).$$

### Lemma 2 (Ideal Congruences & Structure of $\mathsf{HS}(A_{e, p})$)
Let $S$ be any subalgebra of $A_{e, p}$ or $A^{\mathrm{acyc}}_e$. Suppose $\theta \in \mathrm{Con}(S)$ merges two distinct elements $u \neq v$. If $u \not\equiv_\theta 0$, then $v \neq 0$ (otherwise $u \equiv_\theta v = 0$), so $u, v, 0$ are pairwise distinct and $u = m(u, u, 0) \equiv_\theta m(v, u, 0) = 0$, a contradiction. Thus every non-zero $\theta$-class is a singleton (covering every quotient size $|S / \theta| \ge 1$, including $|S / \theta| = 2$), so $[0]_\theta$ is an ideal of $(S, *)$ and $S / \theta$ collapses $[0]_\theta$ to $0$. Conversely, for every ideal $I \ni 0$ of $(S, *)$, the equivalence $\theta_I$ collapsing $I$ to $0$ preserves $*$ and $0$, and also preserves $m$: if $x_i \equiv_{\theta_I} y_i$ ($i=1,2,3$), then any repeated value among $(x_1, x_2, x_3)$ outside $I$ matches the identical repeated value among $(y_1, y_2, y_3)$, yielding the same output, whereas if the repeated value lies in $I$ or $(x_1, x_2, x_3)$ are pairwise distinct outside $I$ (or differ only within $I$), both $m(x_1, x_2, x_3)$ and $m(y_1, y_2, y_3)$ lie in $I$. Thus $\mathrm{Con}(S)$ is isomorphic to the lattice of ideals of $(S, *)$.

Consequently:
1. **Proper quotients of $A_{e, p}$:** Every non-trivial congruence $\theta \neq \Delta$ on $A_{e, p}$ collapses at least one pair $u \neq v$ to $0$. Because the cycle $(s_k, j)$ is strongly connected under right-multiplication by $a_1, \dots, a_e$, collapsing any $(s_k, j)$ to $0$ collapses the entire cycle $\{(s_{k'}, j')\}$ to $0$. Collapsing any $a_i$ or $g_r$ to $0$ reaches $s_0 \equiv_\theta 0$ and likewise collapses the entire cycle to $0$. Thus **every proper quotient of $A_{e, p}$ is acyclic** and embeds in $A^{\mathrm{acyc}}_e / I \in \mathsf{HS}(A^{\mathrm{acyc}}_e)$ (size $\le 2e$). On the other hand, $A_{e, p}$ is SI with monolith collapsing the ideal $I_{\mathrm{cyc}} := \{0\} \cup \{(s_k, j) : k \in \mathbb{Z}/p\mathbb{Z},\, 0 \le j \le e-1\}$ to $0$ (witnessed by $(0, s_0)$), leaving $g_2, \dots, g_{e-1}$ uncollapsed and yielding the acyclic quotient $A_{e, p} / I_{\mathrm{cyc}} \cong A^{\mathrm{acyc}}_e / I_{\mathrm{cyc}}^{\mathrm{acyc}}$ of size $2e - 1$.
2. **Proper subalgebras of $A_{e, p}$:** Let $S \subsetneq A_{e, p}$. Since no generator $a_i$ is a non-trivial product $x * y$ ($x \neq y$) or output of $m(x, y, z)$ outside $\{0, x, y, z\}$, if $\{a_1, \dots, a_e\} \subseteq S$, then $a_1, \dots, a_e$ generate $g_2, \dots, g_{e-1}, s_0$ and the entire cycle, forcing $S = A_{e, p}$. Hence $S \subsetneq A_{e, p}$ omits at least one generator $a_{j^*}$. Because $a_{j^*}$ is missing, the non-zero multiplication graph on $S \setminus \{0\}$ is **acyclic** (longest path length $\le e - 1$), and its connected components (modulo $\{a_i\}$) yield pairwise disjoint ideals whose congruences intersect to $\Delta$ unless at most one chain segment survives. Since any single acyclic segment of length $\le e - 1$ (even wrapping once from $s_{p-1}$ through $s_0$ to $s_1$) embeds isomorphically into the $3$-stage template $A^{\mathrm{acyc}}_e$, **every proper SI algebra in $\mathsf{HS}(A_{e, p})$ lies in $\mathsf{HS}(A^{\mathrm{acyc}}_e)$**.

### Lemma 3 (Decidability of $\mathbf{V}$)
Let $Q$ be any finite SI $\Sigma$-algebra of size $q = |Q|$ satisfying the base axioms.
- **If $Q \in \mathsf{HS}(A^{\mathrm{acyc}}_e)$ for some $e \ge 2$:** Write $Q = S / I$ for $S \le A^{\mathrm{acyc}}_e$ and an ideal $I \trianglelefteq S$. We show $Q \in \bigcup_{2 \le e' \le 2q} \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$:
  1. If all $e$ generators $a_1, \dots, a_e$ survive in $Q \setminus \{0\}$, then $q = |Q| \ge e + 1$, so already $2 \le e < q \le 2q$.
  2. Otherwise $Q \setminus \{0\}$ omits at least one generator. Collect the set $J \subseteq \{1, \dots, e\}$ of indices $j$ such that $a_j \in Q \setminus \{0\}$, $g_j \in Q \setminus \{0\}$, or $(s_k, j) \in Q \setminus \{0\}$ ($j \ge 1$). Since each element of $Q \setminus \{0\}$ contributes at most one index to $J$, we have $|J| \le q - 1$. Order $J = \{j_1 < \dots < j_r\}$, insert a single dummy separator index before $j_1$ if $j_1 > 1$, one between $j_t$ and $j_{t+1}$ whenever $j_{t+1} - j_t \ge 2$, and one after $j_r$ if $j_r < e$, and set $e' := \max(2, \text{total indices})$. Since there are at most $|J| \le q - 1$ runs/separators, $e' \le \max(2, 2(q-1)) \le 2q$. The order-preserving map $j_t \mapsto j'_t$ preserves adjacency (`j_{t+1} - j_t = 1` iff `j'_{t+1} - j'_t = 1`, with `e' \in J'` iff `e \in J` and `1 \in J'` iff `1 \in J`), inducing an injection $\phi : Q \setminus \{0\} \hookrightarrow A^{\mathrm{acyc}}_{e'} \setminus \{0\}$ that preserves all non-zero products in $Q \setminus \{0\}$ and sends every zero product in $A^{\mathrm{acyc}}_e$ to $0$. Letting $S' = \langle \phi(Q \setminus \{0\}) \rangle \le A^{\mathrm{acyc}}_{e'}$ and $I' = S' \setminus \phi(Q \setminus \{0\})$, any product $x' * y'$ of surviving elements whose preimage $x * y$ lay in $I \setminus \{0\}$ generates forward products corresponding strictly inside the ideal $I$, never re-entering $\phi(Q \setminus \{0\})$; thus $I'$ is an ideal of $(S', *, m, 0)$ and $S' / I' \cong Q$, so $Q \in \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$.
  Hence checking $Q \in \bigcup_{2 \le e' \le 2q} \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$ takes finite computable time depending only on $q$, independently of $K$.
- **If $Q \notin \bigcup_{2 \le e' \le 2q} \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$:** By Lemma 2, $Q \in \mathsf{HS}(\mathcal{K})$ if and only if $Q \cong A_{e, T(e)}$ for some $e \in K$. From $Q$ itself we uniquely read off $e$ (the count of generators $a_i$ satisfying $a_i * a_i = a_i$ that are not products of distinct elements, $2 \le e \le q$) and $p \le q$ (from $|Q| = ep + 2e - 1$ for $e \ge 3$ or $2p + 3$ for $e = 2$), check $Q \cong A_{e, p}$, and simulate $M_e(\varepsilon)$ for $p - 2$ steps to decide whether $\mathrm{steps}(M_e) = p - 2$, i.e. $T(e) = p$.

By Lemma 1, $B \in \mathbf{V}$ is decided by listing all SI quotients $Q$ of $B$ and running this total decision procedure on each $Q$.

### Lemma 4 (Local Finiteness of $\mathbf{V}$)
Fix $n \ge 1$. Let $B \in \mathbf{V}$ be generated by $n$ elements. By Lemma 1, $B$ is a subdirect product of $n$-generated SI algebras $Q \in \mathsf{HS}(\mathcal{K})$.
1. Any factor $Q \cong A_{e, T(e)}$ generated by $n$ elements must satisfy $e \le n$ (since $a_1, \dots, a_e$ cannot be generated without themselves). Hence at most finitely many cyclic factors $A_{e, T(e)}$ ($2 \le e \le n$, $e \in K$) can occur, each of finite size.
2. For all acyclic factors $Q \in \mathsf{HS}(A^{\mathrm{acyc}}_e)$ ($e \ge 2$): for $e \le n$ there are finitely many finite algebras; for $e > n$, any $n$ elements $c_1, \dots, c_n \in A^{\mathrm{acyc}}_e$ contain at most $n$ generators $a_i$, while $m$ never generates elements outside $\{0, x, y, z\}$. Thus every non-zero $*$-path from $c_i$ has length at most $n - 1$, bounding $|\langle c_1, \dots, c_n \rangle| \le n^2 + 2$ and allowing only finitely many marked $n$-generated isomorphism types across all $e > n$ and all quotients $Q \in \mathsf{HS}(A^{\mathrm{acyc}}_e)$.

Therefore only finitely many non-isomorphic marked $n$-generated SI algebras exist in $\mathbf{V}$, so $\overline{\Omega}_n \mathbf{V}$ (a subdirect product of those finitely many isomorphism types) is **finite** for every $n \ge 1$. Since every $n$-generated algebra $B$ in the variety $\mathcal{V}(\mathbf{V}) = \mathsf{HSP}(\mathbf{V})$ is a homomorphic image of the $n$-generated free algebra $F_n \mathcal{V}(\mathbf{V}) \cong \overline{\Omega}_n \mathbf{V}$, every finitely generated algebra in $\mathcal{V}(\mathbf{V})$ is finite. Thus $\mathbf{V}$ is locally finite (`arXiv:1804.08004v1` `L1836–1840`).

### Theorem (Non-Order-Computability)
For every $e \in K$, $A_{e, T(e)} \in \mathbf{V}$ is generated by $e$ elements and has cardinality $|A_{e, T(e)}| \ge e \cdot T(e)$. Since $A_{e, T(e)}$ is a homomorphic image of $\overline{\Omega}_e \mathbf{V}$, we have
$$|\overline{\Omega}_e \mathbf{V}| \ge e \cdot T(e) \quad \text{for all } e \in K.$$
If $n \mapsto |\overline{\Omega}_n \mathbf{V}|$ were computable, one could decide $e \in K$ by computing $B := |\overline{\Omega}_e \mathbf{V}|$ and simulating $M_e(\varepsilon)$ for $B$ steps, contradicting the undecidability of the Halting Problem. $\blacksquare$

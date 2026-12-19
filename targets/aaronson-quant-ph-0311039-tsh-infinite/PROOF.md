# Unconditional Infiniteness of Aaronson's Tensor-Sum Hierarchy

**Target:** Scott Aaronson, *"Multilinear Formulas and Skepticism of Quantum Computing"*, `arXiv:quant-ph/0311039v4` (*STOC 2004*, pp. 118–127), Section 3 (`ll. 559–578`) and Section 6 Open Problem (5) (`ll. 2335–2337`).

**Result.** We prove unconditionally that the tensor-sum hierarchy $\mathrm{TSH} = \bigcup_{k \ge 1} \Sigma_k = \bigcup_{k \ge 1} \otimes_k$ is **infinite**: for every integer $d \ge 1$,
$$\otimes_{2d} \not\subseteq \Sigma_{2d}, \qquad \Sigma_{2d+1} \not\subseteq \otimes_{2d}, \qquad \Sigma_{2d} \subsetneq \Sigma_{2d+1}, \qquad \otimes_{2d-1} \subsetneq \otimes_{2d} \subsetneq \otimes_{2d+1},$$
with $\exp(n^{\Omega(1/d)})$ size separation (hence $\otimes_k \subsetneq \otimes_{k+1}$ for **every** $k \ge 1$, and $\Sigma_k \subsetneq \mathrm{TSH}$ for **every** $k \ge 1$). *(Note the exact scope boundary in §4: the odd-to-even steps $\Sigma_{2d+1} \stackrel{?}{\subsetneq} \Sigma_{2d+2}$ for $d \ge 1$ and $\Sigma_{2d} \stackrel{?}{\subseteq} \otimes_{2d}$ for $d \ge 2$ remain open.)*

---

## 1. Definitions and External Theorem Cited

Following `quant-ph/0311039v4` §3, a pure $n$-qubit state $|\psi\rangle = \sum_{x \in \{0,1\}^n} f_\psi(x)|x\rangle$ is represented by a normalized rooted tree $T$ with unbounded-fan-in $+$ and $\otimes$ gates and single-qubit leaves $\alpha|0\rangle_j + \beta|1\rangle_j$, where $\otimes$ gates partition their qubit set $S(v)$ into pairwise disjoint nonempty subsets $S(w_1), \dots, S(w_r)$, $+$ gates preserve $S(w) = S(v)$ and weight outgoing edges by scalars in $\mathbb{C}$, and every vertex represents a normalized state. The **size** $|T|$ is the number of leaves.

The levels of the tensor-sum hierarchy (families $\{|\psi_n\rangle\}_{n \ge 1}$ with polynomial-size trees of the prescribed alternating form, permitting arbitrary qubit permutations and allowing any qubit to sit in a trivial $1$-block) are defined inductively:
- **$\Sigma_0 = \otimes_0 = \mathsf{Basis}$:** computational basis states $|x\rangle$ ($x \in \{0,1\}^n$).
- **$\otimes_1$:** tensor products of single-qubit states $\bigotimes_{j=1}^n (\alpha_j|0\rangle_j + \beta_j|1\rangle_j)$.
- **$\Sigma_1$:** normalized linear combinations of at most $p(n)$ basis states in $\mathsf{Basis}$, for some polynomial $p$.
- For every $k \ge 2$:
  - **$\otimes_k$:** normalized tensor products $\bigotimes_{j=1}^r |\phi_j\rangle$ over a partition $B_1 \sqcup \dots \sqcup B_r = \{1, \dots, n\}$ (with $B_j \neq \emptyset$), where each $|\phi_j\rangle$ lies in $\Sigma_{k-1}$ with total tree size $\sum_{j=1}^r |T_j| \le p(n)$ for a polynomial $p$ (in particular, each $|\phi_j\rangle$ has a uniform polynomial bound $p(n)$ on its tree size).
  - **$\Sigma_k$:** normalized linear combinations $\sum_{s=1}^q c_s |\phi_s\rangle$ ($q \le p(n)$), where each $|\phi_s\rangle$ lies in $\otimes_{k-1}$ with total tree size $\sum_{s=1}^q |T_s| \le p(n)$ for a polynomial $p$.

*(Note that $\Sigma_k \subseteq \otimes_{k+1}$ via the trivial $1$-block partition $B_1 = \{1, \dots, n\}$, $\otimes_k \subseteq \Sigma_{k+1}$ via the $1$-term sum $q = 1$, and $\Sigma_{k-1} \subseteq \Sigma_k$, $\otimes_{k-1} \subseteq \otimes_k$ follow by induction from $\Sigma_0 \subseteq \Sigma_1$ and $\otimes_0 \subseteq \otimes_1$.)*

We also verify the exact relation with `CELS18`:
An unbounded-fan-in arithmetic circuit $C$ over $\mathbb{C}$ and variables $X = \{x_1, \dots, x_n\}$ has leaves labeled by variables or constants in $\mathbb{C}$ and internal gates labeled by $+$ or $\times$. Its **size** $|C|$ is the number of wires/edges (or nodes; in a formula they agree up to $1$), its **product-depth** is the maximum number of $\times$ gates on any leaf-to-root path, and $C$ is **multilinear** if every gate computes a multilinear polynomial.

**External Theorem (`CELS18`, `arXiv:1804.02520v1`, `Theorem~\ref{thm:PDeltalbd}` & `Proposition~\ref{prop:poly}`):**
For integers $m, d \ge 1$, define $n_0 := 8$ and $n_d := 2m\,n_{d-1} = 8(2m)^d$. Define the explicit multilinear polynomials $P^{(d)} \in \mathbb{C}[X^{(d)}]$ on $|X^{(d)}| = n_d$ variables inductively:
- $P^{(0)}(X^{(0)}) := (x^{(0)}_{1,1} x^{(0)}_{1,2} + x^{(0)}_{2,1} x^{(0)}_{2,2})(x^{(0)}_{3,1} x^{(0)}_{3,2} + x^{(0)}_{4,1} x^{(0)}_{4,2}) = \sum_{i_1 \in \{1,2\},\, i_2 \in \{3,4\}} x^{(0)}_{i_1,1} x^{(0)}_{i_1,2} x^{(0)}_{i_2,1} x^{(0)}_{i_2,2}$,
- $P^{(d)}(X^{(d)}) := \prod_{i=1}^m \bigl(P^{(d-1)}(X^{(d)}_{i,1}) + P^{(d-1)}(X^{(d)}_{i,2})\bigr)$, where $\{X^{(d)}_{i,j} : i \in [m],\, j \in [2]\}$ is a partition of $X^{(d)}$ into $2m$ disjoint copies of $X^{(d-1)}$.

Then there exist universal constants $c > 0$ and $m_0 \in \mathbb{N}$ such that for every fixed $d \ge 1$ and every $m \ge m_0(d)$ (in fact for all $d = m^{o(1)}$), every multilinear arithmetic circuit $C$ over $\mathbb{C}$ of product-depth at most $d$ computing $P^{(d)}$ has size at least $\exp(m^c) = \exp(n_d^{\Omega(1/d)})$.

*(Note: `CELS18` states its preliminaries `L610` over an arbitrary field $\mathbb{F}$, in particular $\mathbb{C}$. Recall also that `Raz–Yehudayoff` 2009 gives a weaker quasipolynomial separation between product-depth $d$ and $d+1$.)*

---

## 2. Four Self-Contained Bridge Lemmas

### Lemma 1 (Product-Depth Bound for $\Sigma_{2d}$ and $\otimes_{2d-1}$)
Let $T$ be a quantum state tree over $n$ qubits with $|T|$ leaves, and let $\alpha \in \mathbb{C}$ be any scalar. Define the **$\otimes$-depth** of a vertex $v$ in $T$ as the maximum number of $\otimes$ gates on any path from a leaf to $v$ (inclusive). If $T$ has $\otimes$-depth $p$, then $\alpha f_T$ is computed by a syntactic multilinear unbounded-fan-in arithmetic formula $\Phi$ over $\mathbb{C}$ of product-depth at most $p$ and at most $4|T|$ edges (in particular, $\le 4|T| + 1$ nodes).

**Proof.** We work with the standard algebraic-circuit convention (as in `CELS18`, `L162`, where $(\Sigma\Pi)^{\Delta}\Sigma$ has arbitrary $\mathbb{C}$-linear forms at product-depth $0$, equivalently weighted wires entering $+$ gates). We prove by structural induction on $T$ that $\alpha f_T$ is computed by a syntactic multilinear formula $\Phi$ over $\mathbb{C}$ of product-depth at most $p$ and at most $4|T| - 2$ edges (merging adjacent $+$ gates and adjacent $\otimes$ gates, and omitting unary gates):
- **Leaf ($p = 0$):** $T$ computes $a|0\rangle_j + b|1\rangle_j$, so $\alpha f_T(x) = \alpha a + \alpha(b - a)x_j$, which is a single weighted $+$ gate over $\{1, x_j\}$ (product-depth $0$, $2 = 4(1) - 2$ edges).
- **$\otimes$ gate ($v = w_1 \otimes \dots \otimes w_r$, $r \ge 2$, $\otimes$-depth $p$):** Each child $w_j$ has $\otimes$-depth $\le p - 1$. Apply the induction hypothesis to $w_1$ with scalar $\alpha$ and to $w_2, \dots, w_r$ with scalar $1$, and connect their outputs to a single $\times$ gate. Since $S(w_1), \dots, S(w_r)$ are pairwise disjoint, $\Phi$ is syntactically multilinear, has product-depth $\le (p - 1) + 1 = p$, and has at most $r + \sum_{j=1}^r (4|T_j| - 2) = 4|T| - r \le 4|T| - 2$ edges.
- **$+$ gate ($v = \sum_{j=1}^q c_j w_j$, $q \ge 2$, $\otimes$-depth $p$):** Each child $w_j$ has $\otimes$-depth $\le p$. Apply the induction hypothesis to each $w_j$ with scalar $\alpha c_j$, and connect their outputs to a single $+$ gate. This gives a syntactically multilinear formula of product-depth $\le p$ with at most $q + \sum_{j=1}^q (4|T_j| - 2) = 4|T| - q \le 4|T| - 2$ edges. (For a unary gate $r = 1$ or $q = 1$, simply pass the child's formula directly with scalar $\alpha$ or $\alpha c_1$.)

*(Remark: Even if one forbids weighted wires on inputs and requires explicit $\times$ gates for constant-times-variable products, note that for every $\Sigma_1$ / $\otimes_1$ leaf feeding into a $\times$ gate, `CELS18`'s `Theorem~\ref{thm:PDeltalbd}` still applies to $(\Sigma\Pi)^{\Delta}\Sigma$ circuits with arbitrary affine linear forms at the bottom layer, as explicitly stated in `CELS18` `L162`.)*

**Consequence (Exact $\otimes$-Depth Table):**
Since any single-qubit state has $\otimes$-depth $0$ and any computational basis state $|x\rangle = \bigotimes_{j=1}^n |x_j\rangle$ has $\otimes$-depth $1$:
- $\otimes_1$ and $\Sigma_1$ have $\otimes$-depth $\le 1$; $\Sigma_2$ has $\otimes$-depth $\le 1$.
- For every integer $d \ge 1$: $\otimes_{2d-1}$ and $\Sigma_{2d}$ have $\otimes$-depth $\le d$, while $\otimes_{2d}, \Sigma_{2d+1}, \otimes_{2d+1}, \Sigma_{2d+2}$ have $\otimes$-depth $\le d + 1$.
  *(Inductive step $d \to d+1$: $\otimes_{2d} = \otimes(\Sigma_{2d-1})$ adds $1$ $\otimes$-layer to $d$; $\Sigma_{2d+1} = +(\otimes_{2d})$ adds $0$; $\otimes_{2d+1} = \otimes(\Sigma_{2d})$ adds $1$ $\otimes$-layer to $d$; $\Sigma_{2d+2} = +(\otimes_{2d+1})$ adds $0$.)*

Therefore, **for every $d \ge 1$, every state $|\psi\rangle \in \Sigma_{2d} \cup \otimes_{2d-1}$ has $f_\psi$ computed by a syntactic multilinear formula over $\mathbb{C}$ of product-depth at most $d$ and size at most $4 p(n) = \mathrm{poly}(n)$.** $\blacksquare$

---

### Lemma 2 (Explicit Normalized States $|\psi^{(d)}\rangle \in \otimes_{2d}$ for $P^{(d)}$)
For every integer $m \ge 1$ and every integer $d \ge 1$, there exists a normalized $n_d$-qubit pure state $|\psi^{(d)}\rangle$ (where $n_d = 8(2m)^d$) and a strictly positive constant $c_d > 0$ such that:
1. $\langle x | \psi^{(d)} \rangle = c_d \cdot P^{(d)}(x)$ for every $x \in \{0, 1\}^{n_d}$;
2. $|\psi^{(d)}\rangle$ is represented by a normalized $\otimes_{2d}$-tree $T^{(d)}$ (with strictly nonnegative amplitudes at every node and nonzero norm at every node — zero cancellation!) of leaf count at most $(2^{16} + d - 1) n_d$.

**Proof.** View $P^{(d)} : \{0, 1\}^{n_d} \to \mathbb{Z}_{\ge 0}$. Since $P^{(0)}(x) \in \mathbb{Z}_{\ge 0}$ and $P^{(0)}(1^8) = 4 > 0$, immediate induction gives $P^{(d)}(x) \in \mathbb{Z}_{\ge 0}$ for all $x \in \{0, 1\}^{n_d}$ and $P^{(d)}(1^{n_d}) > 0$. Hence $Z_d := \sum_{x \in \{0, 1\}^{n_d}} P^{(d)}(x)^2 > 0$, so $|\psi^{(d)}\rangle := Z_d^{-1/2} \sum_{x \in \{0,1\}^{n_d}} P^{(d)}(x)|x\rangle$ is normalized with $c_d := Z_d^{-1/2} > 0$, giving (1).

We prove (2) by induction on $d \ge 1$:
- **Base case ($d = 1$):** $P^{(1)}(X^{(1)}) = \prod_{i=1}^m \bigl(P^{(0)}(X^{(1)}_{i,1}) + P^{(0)}(X^{(1)}_{i,2})\bigr)$ factors across $m$ disjoint blocks $X^{(1)}_i = X^{(1)}_{i,1} \sqcup X^{(1)}_{i,2}$ of size $2n_0 = 16$. For each $i \in [m]$, define the normalized $16$-qubit state
  $$|\xi_i^{(1)}\rangle \;:=\; W_1^{-1/2} \sum_{x \in \{0,1\}^{16}} \bigl(P^{(0)}(x_{i,1}) + P^{(0)}(x_{i,2})\bigr)\,|x\rangle,$$
  where $W_1 := \sum_{x \in \{0,1\}^{16}} (P^{(0)}(x_{i,1}) + P^{(0)}(x_{i,2}))^2 > 0$. Since $|\xi_i^{(1)}\rangle$ is a positive linear combination of at most $2^{16}$ basis states (in fact exactly $256^2 - (256 - 49)^2 = 22{,}687$), it lies in $\Sigma_1$ with leaf count $\le 16 \cdot 2^{16}$. Setting $T^{(1)} := \bigotimes_{i=1}^m |\xi_i^{(1)}\rangle$ gives a normalized $\otimes_2$-tree for $|\psi^{(1)}\rangle$ (since $Z_1 = W_1^m$) of leaf count $\le m \cdot 16 \cdot 2^{16} = 2^{16} n_1$.
- **Inductive step ($d - 1 \to d$, $d \ge 2$):** Assume $T^{(d-1)}$ is a normalized $\otimes_{2d-2}$-tree for $|\psi^{(d-1)}\rangle$ with $\langle x | \psi^{(d-1)} \rangle = c_{d-1} P^{(d-1)}(x)$ ($c_{d-1} > 0$) and leaf count $|T^{(d-1)}| \le (2^{16} + d - 2) n_{d-1}$. For each $i \in [m]$, define on $X^{(d)}_i = X^{(d)}_{i,1} \sqcup X^{(d)}_{i,2}$ (size $2 n_{d-1}$):
  $$|\alpha_i\rangle \;:=\; |\psi^{(d-1)}\rangle_{X^{(d)}_{i,1}} \otimes |+\rangle^{\otimes X^{(d)}_{i,2}}, \qquad |\beta_i\rangle \;:=\; |+\rangle^{\otimes X^{(d)}_{i,1}} \otimes |\psi^{(d-1)}\rangle_{X^{(d)}_{i,2}},$$
  where $|+\rangle := (|0\rangle + |1\rangle)/\sqrt{2}$. Because $|+\rangle \in \Sigma_1 \subseteq \Sigma_{2d-3}$ ($d \ge 2$) and $T^{(d-1)}$ has a $\otimes$ gate at its root whose children lie in $\Sigma_{2d-3}$, merging the $n_{d-1}$ leaves $|+\rangle$ into that root $\otimes$ gate yields a normalized $\otimes_{2d-2}$-tree for $|\alpha_i\rangle$ (and symmetrically $|\beta_i\rangle$) of leaf count $|T^{(d-1)}| + n_{d-1}$. For every $x = (x_1, x_2) \in \{0, 1\}^{n_{d-1}} \times \{0, 1\}^{n_{d-1}}$,
  $$\langle x | (|\alpha_i\rangle + |\beta_i\rangle) \;=\; 2^{-n_{d-1}/2}\,c_{d-1}\,\bigl(P^{(d-1)}(x_1) + P^{(d-1)}(x_2)\bigr) \;\ge\; 0,$$
  and strictly positive at $x = 1^{2n_{d-1}}$. Hence $|\xi_i^{(d)}\rangle := \||\alpha_i\rangle + |\beta_i\rangle\|^{-1}(|\alpha_i\rangle + |\beta_i\rangle)$ is a normalized $\Sigma_{2d-1}$-state of leaf count $2|T^{(d-1)}| + 2n_{d-1}$. Setting $T^{(d)} := \bigotimes_{i=1}^m |\xi_i^{(d)}\rangle$ gives a normalized $\otimes_{2d}$-tree representing $|\psi^{(d)}\rangle$ with leaf count
  $$|T^{(d)}| \;=\; m(2|T^{(d-1)}| + 2n_{d-1}) \;=\; 2m|T^{(d-1)}| + n_d \;\le\; (2^{16} + d - 2) n_d + n_d \;=\; (2^{16} + d - 1) n_d. \qquad\blacksquare$$

---

### Lemma 3 (No Nontrivial Disjoint Factorization of $P^{(d)}(X_1) + P^{(d)}(X_2)$)
Let $d \ge 1$, $m \ge 1$, and let $X_1, X_2$ be disjoint copies of $X^{(d)}$. Define $Q(X_1, X_2) := P^{(d)}(X_1) + P^{(d)}(X_2) \in \mathbb{C}[X_1 \cup X_2]$. If $Q = A(U) \cdot B(V)$ for polynomials $A \in \mathbb{C}[U]$, $B \in \mathbb{C}[V]$ on disjoint subsets $U, V \subseteq X_1 \cup X_2$, then either $A$ or $B$ is a constant in $\mathbb{C}$.

**Proof.** Note that $P^{(0)}(0) = 0$ and $P^{(0)}(1^8) = 4$, so by induction $P^{(d)}(0) = 0$ and $P^{(d)}(1^{n_d}) > 0$; in particular, $P^{(d)}$ is nonconstant (and depends on every variable in $X^{(d)}$). Suppose for contradiction that both $A$ and $B$ are nonconstant, so there exist $u \in U$ with $\frac{\partial A}{\partial u} \not\equiv 0$ and $v \in V$ with $\frac{\partial B}{\partial v} \not\equiv 0$. Since $U \cap V = \emptyset$, $u \neq v$.
- **Case 1 ($u, v$ lie in opposite halves, w.l.o.g. $u \in X_1, v \in X_2$):** Then $\frac{\partial^2 Q}{\partial u \partial v} \equiv 0$, whereas $\frac{\partial^2(AB)}{\partial u \partial v} = \frac{\partial A}{\partial u}\frac{\partial B}{\partial v} \not\equiv 0$ because $\mathbb{C}[X_1 \cup X_2]$ is an integral domain and $v \notin U, u \notin V$. Contradiction.
- **Case 2 (all essential variables of $A$ and $B$ lie in the same half, w.l.o.g. $X_1$):** Then $Q = AB$ does not depend on any variable in $X_2$, contradicting that $P^{(d)}(X_2)$ is nonconstant.

Since either some essential variable of $A$ and some of $B$ lie in opposite halves or all essential variables of both lie in the same half, we reach a contradiction in all cases. $\blacksquare$

---

## 3. Main Theorem

### Theorem 1 (Infinite Tensor-Sum Hierarchy)
For every constant integer $d \ge 1$, there exist explicit families of normalized $n$-qubit pure states $\{|\Psi^{(d)}_n\rangle\}_{n \ge 8 \cdot 2^d}$ and $\{|\Xi^{(d)}_n\rangle\}_{n \ge 16 \cdot 2^d}$ such that:
1. $|\Psi^{(d)}_n\rangle \in \otimes_{2d}$ (tree size $O_d(n)$), while $|\Psi^{(d)}_n\rangle \notin \Sigma_{2d}$ (and hence $|\Psi^{(d)}_n\rangle \notin \otimes_{2d-1}$; any such representation requires size $\exp(n^{\Omega(1/d)})$).
2. $|\Xi^{(d)}_n\rangle \in \Sigma_{2d+1}$ (tree size $O_d(n)$), while $|\Xi^{(d)}_n\rangle \notin \otimes_{2d}$ (any such representation requires size $\exp(n^{\Omega(1/d)})$).

Consequently:
- $\otimes_{2d} \not\subseteq \Sigma_{2d}$ and $\Sigma_{2d+1} \not\subseteq \otimes_{2d}$ for every $d \ge 1$ (and $\Sigma_2 \perp \otimes_2$ via $|H_n\rangle := (|0^n\rangle + |+^n\rangle)/\|\cdot\| \in \Sigma_2 \setminus \otimes_2$);
- $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$ for every $d \ge 1$;
- $\otimes_k \subsetneq \otimes_{k+1}$ for **every** integer $k \ge 1$;
- the tensor-sum hierarchy $\mathrm{TSH} = \bigcup_{k \ge 1} \Sigma_k = \bigcup_{k \ge 1} \otimes_k$ is **infinite** ($\Sigma_k \subsetneq \mathrm{TSH}$ and $\otimes_k \subsetneq \mathrm{TSH}$ for all $k \ge 1$).

**Proof.** Fix any constant $d \ge 1$.

**Part 1 ($|\Psi^{(d)}_n\rangle \in \otimes_{2d} \setminus \Sigma_{2d}$).**
For each $n \ge 8 \cdot 2^d$, choose the largest integer $m \ge 1$ with $n_d := 8(2m)^d \le n$. Then $8(2(m+1))^d > n$, so $m = \Theta_d(n^{1/d})$ and $n_d = \Theta_d(n)$. Define
$$|\Psi^{(d)}_n\rangle \;:=\; |\psi^{(d)}\rangle_{1, \dots, n_d} \otimes |0\rangle^{\otimes (n - n_d)},$$
where $|\psi^{(d)}\rangle$ is the normalized $n_d$-qubit $\otimes_{2d}$-state of Lemma 2. Merging $|0\rangle^{\otimes(n-n_d)}$ into the root $\otimes$ gate of $T^{(d)}$ gives a normalized $\otimes_{2d}$-tree of size $\le (2^{16}+d-1)n_d + n = O_d(n)$, so $\{|\Psi^{(d)}_n\rangle\} \in \otimes_{2d}$.

Suppose $\{|\Psi^{(d)}_n\rangle\} \in \Sigma_{2d}$ (note $\otimes_{2d-1} \subseteq \Sigma_{2d}$) with polynomial tree size $p(n)$. By Lemma 1, $f_{\Psi^{(d)}_n}$ is computed by a multilinear formula over $\mathbb{C}$ of product-depth at most $d$ and size at most $4 p(n)$. Setting the last $n - n_d$ variables to $0$ (turning each $(1 - x_j)$ into $1$) and multiplying the output by $c_d^{-1} > 0$ gives a multilinear formula (hence circuit) of product-depth at most $d$ and size at most $4 p(n) = \mathrm{poly}_d(n_d)$ computing $P^{(d)}$ on $X^{(d)}$, contradicting `CELS18` `Theorem~\ref{thm:PDeltalbd}` (lower bound $\exp(m^c) = \exp(n_d^{\Omega(1/d)})$) for all sufficiently large $n$.

**Part 2 ($|\Xi^{(d)}_n\rangle \in \Sigma_{2d+1} \setminus \otimes_{2d}$).**
For each $n \ge 16 \cdot 2^d$, choose the largest integer $m \ge 1$ with $2 n_d = 16(2m)^d \le n$, so $m = \Theta_d(n^{1/d})$ and $n_d = \Theta_d(n)$. Partition the first $2 n_d$ qubits into $X_1 \sqcup X_2$ ($|X_1| = |X_2| = n_d$), let $R$ be the remaining $n - 2 n_d$ qubits, and set
$$|\alpha\rangle \;:=\; |\psi^{(d)}\rangle_{X_1} \otimes |+\rangle^{\otimes X_2} \otimes |0\rangle^{\otimes R}, \qquad |\beta\rangle \;:=\; |+\rangle^{\otimes X_1} \otimes |\psi^{(d)}\rangle_{X_2} \otimes |0\rangle^{\otimes R}.$$
Merging $|+\rangle^{\otimes X_2} \otimes |0\rangle^{\otimes R}$ (resp. $|+\rangle^{\otimes X_1} \otimes |0\rangle^{\otimes R}$) into the root $\otimes$ gate of $T^{(d)}$ places both $|\alpha\rangle, |\beta\rangle \in \otimes_{2d}$ with tree size $|T^{(d)}| + n - n_d = O_d(n)$. Since $\langle x_1, x_2, x_R | (|\alpha\rangle + |\beta\rangle) = \mathbf{1}[x_R = 0]\cdot 2^{-n_d/2} c_d (P^{(d)}(x_1) + P^{(d)}(x_2)) \ge 0$ and is strictly positive at $(1^{n_d}, 1^{n_d}, 0^{|R|})$, the normalized state $|\Xi^{(d)}_n\rangle := \||\alpha\rangle + |\beta\rangle\|^{-1}(|\alpha\rangle + |\beta\rangle)$ lies in $\Sigma_{2d+1}$ with tree size $O_d(n)$.

Suppose $\{|\Xi^{(d)}_n\rangle\} \in \otimes_{2d}$ with polynomial tree size $p(n)$, so $|\Xi^{(d)}_n\rangle = \bigotimes_{j=1}^r |\phi_j\rangle$ over a partition $B_1 \sqcup \dots \sqcup B_r = [n]$ with each $|\phi_j\rangle \in \Sigma_{2d-1}$ and total tree size $\le p(n)$. Setting all variables in $R$ to $0$ and rescaling by a positive constant expresses $Q(X_1, X_2) = P^{(d)}(X_1) + P^{(d)}(X_2) = \prod_{j=1}^r h_j(B_j \cap (X_1 \cup X_2))$, where each $h_j$ has a syntactic multilinear formula of product-depth at most $d$ (Lemma 1, as $\Sigma_{2d-1} \subseteq \Sigma_{2d}$) and total size $\le 4 p(n)$. By Lemma 3, **at most one** factor $h_{j^*}$ is nonconstant; absorbing the nonzero constant product $\prod_{j \neq j^*} h_j$ into $h_{j^*}$ and setting $X_2 = 0$ (using $P^{(d)}(0) = 0$) gives a multilinear circuit of product-depth at most $d$ and size at most $4 p(n) = \mathrm{poly}_d(n_d)$ computing $P^{(d)}(X_1)$, contradicting `CELS18` `Theorem~\ref{thm:PDeltalbd}` for all sufficiently large $n$.

**Hierarchy consequences:**
- $\otimes_{2d} \not\subseteq \Sigma_{2d}$ and $\Sigma_{2d+1} \not\subseteq \otimes_{2d}$ follow directly from Parts 1 and 2. For $d = 1$, $|H_n\rangle := (|0^n\rangle + |+^n\rangle)/\|\cdot\| \in \Sigma_2 \setminus \otimes_2$ (if $\mathbf{1}[x=0^n] + 2^{-n/2} = A(U)B(V)$ with $U, V \neq \emptyset$ disjoint, evaluating on $\{0^U, 1^U\} \times \{0^V, 1^V\}$ yields a rank-$2$ matrix $\begin{pmatrix} 1+2^{-n/2} & 2^{-n/2} \\ 2^{-n/2} & 2^{-n/2} \end{pmatrix}$ of determinant $2^{-n/2} \neq 0$, impossible; thus any $\otimes_2$-factorization has $r = 1$ nontrivial block, forcing $|H_n\rangle \in \Sigma_1$, contradicting $|\operatorname{supp}(|H_n\rangle)| = 2^n$), giving $\Sigma_2 \perp \otimes_2$.
- $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$: $\Sigma_{2d} \subseteq \Sigma_{2d+1}$ trivially, and $|\Psi^{(d)}_n\rangle \in \otimes_{2d} \subseteq \Sigma_{2d+1}$ while $|\Psi^{(d)}_n\rangle \notin \Sigma_{2d}$.
- $\otimes_k \subsetneq \otimes_{k+1}$ for all $k \ge 1$: for odd $k = 2d - 1$, $|\Psi^{(d)}_n\rangle \in \otimes_{2d} \setminus \otimes_{2d-1}$; for even $k = 2d$, $|\Xi^{(d)}_n\rangle \in \Sigma_{2d+1} \subseteq \otimes_{2d+1}$ while $|\Xi^{(d)}_n\rangle \notin \otimes_{2d}$.
- $\Sigma_k \subsetneq \mathrm{TSH}$ and $\otimes_k \subsetneq \mathrm{TSH}$ for every $k \ge 1$ follow immediately. $\blacksquare$

---

## 4. Explicit Scope Boundaries

1. **Resolves:** The first question of Aaronson's Open Problem (5) (*"Is the tensor-sum hierarchy infinite?"*) unconditionally (given `CELS18` `Theorem~\ref{thm:PDeltalbd}`), separating $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$ for all $d \ge 1$ and $\otimes_k \subsetneq \otimes_{k+1}$ for all $k \ge 1$ with $\exp(n^{\Omega(1/d)})$ size separation (and extending to $d = o(\log n / \log\log n)$).
2. **Not claimed:** The odd-to-even inclusions $\Sigma_{2d+1} \stackrel{?}{\subsetneq} \Sigma_{2d+2}$ for $d \ge 1$ (both sides map to product-depth $d+1$, differing only in $\Sigma_1$ vs. $\Sigma_2$ at the bottom layer), and $\Sigma_{2d} \stackrel{?}{\subseteq} \otimes_{2d}$ for $d \ge 2$.
3. **External theorem used:** Chillara–Engels–Limaye–Srinivasan (`arXiv:1804.02520v1`, `Theorem~\ref{thm:PDeltalbd}` — verified verbatim over any field $\mathbb{F}$, in particular $\mathbb{C}$).
4. **Scalar-weight convention:** As in `quant-ph/0311039v4` (where $+$ gates carry edge weights in $\mathbb{C}$), Lemma 1 translates quantum-state $+$ gates to weighted $+$ gates over $\mathbb{C}$ (equivalently, affine linear forms at product-depth $0$), matching `CELS18`'s $(\Sigma\Pi)^{\Delta}\Sigma$ convention.

---

## 5. Verification Summary

`verify.py` (zero-float, zero-`ast.Div`, exact `int`/`Fraction`) checks:
1. Exact support & values of $P^{(0)}$ ($49/256$ nonzeros, $P^{(0)}(0)=0$, $P^{(0)}(1^8)=4$, $P^{(0)}(1^8|_{x_e=0})=2$) and $P^{(0)}(X_{i,1}) + P^{(0)}(X_{i,2})$ ($22{,}687/65{,}536$ nonzeros, exact $W_1$ norm).
2. Exact tree-size recurrence $|T^{(d)}| \le (2^{16} + d - 1) n_d$ for $d = 1..10, m = 1..5$, and exact amplitude identity $\langle x | \psi^{(d)} \rangle = c_d P^{(d)}(x)$ with strict positivity at every internal gate for $(d, m) = (1, 1), (1, 2)$ and exact structure checks for $(2, 1)$.
3. Exact Lemma 1 scalar-pushdown & product-depth preservation on constructed trees across $\Sigma_1, \otimes_1, \Sigma_2, \otimes_2, \Sigma_3, \otimes_3, \Sigma_4, \otimes_4$.
4. Exact Lemma 3 irreducibility check (`|H_n⟩` $2\times 2$ determinant witness for $\Sigma_2 \not\subseteq \otimes_2$, plus $\frac{\partial^2 Q}{\partial u \partial v}$ separation check on $P^{(0)}(X_1) + P^{(0)}(X_2)$ and $P^{(1)}(X_1) + P^{(1)}(X_2)$).
5. Exact `n_d = 8(2m)^d` padding checks for Theorem 1 Parts 1 and 2.

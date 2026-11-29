# Strongly Exponential Non-Boolean Lower Bounds for the Radical of Monotone Arithmetic Circuits from Depth-3 Circuits

**Target:** Bruno Cavalar, Théo Borém Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, and Amir Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds*, `arXiv:2611.23109v1` (`ECCC TR26-220`), Section 1.3, **Question 3** (`writeup.tex` L719–740).

**Quoted Open Problem (`Question 3`):**
> *Can we improve our lower bounds for the radical of monotone arithmetic circuits? In particular, is there a technique for proving such bounds that does not rely on monotone Boolean lower bounds?*

---

## Executive Summary

We resolve **Question 3** of Cavalar et al. (`arXiv:2611.23109v1`) in the affirmative in full strength, answering **both** parts of the question simultaneously:

1. **Optimal Strongly Exponential Depth-3 vs. Monotone Radical Separation (Theorem 1):** We prove that an explicit, uniform family of $N$-variate ($N = 2n$) monotone multilinear polynomials $P_n$ — namely the graph-edge-avoidance polynomials $P_{G_n}$ of [CFMSY25] instantiated on explicit bounded-degree balanced edge-expanders $G_n$ — is computable by uniform depth-3 ($\Sigma\Pi\Sigma$) arithmetic circuits of size $O(N^3)$ using only a **single negation gate**, yet for **every** positive integer $k \ge 1$ (with no upper bound on $k$), every monotone arithmetic circuit computing $P_n^k$ has size at least $2^{\Omega(N)}$ (explicitly $\ge \frac{1}{2}\exp\!\bigl(\frac{1}{1792}\lfloor n/7168\rfloor\bigr)$ for every $n \ge 400$). This achieves the optimal radical analogue of the depth-3 separation of [CFMSY25] explicitly requested in `2611.23109v1` (L731–735), improving the $\exp(m^{\Omega(1)})$ bound for $\mathbf{VP}$ (Theorem 1.2) and the $M^{\Omega((\log M)^k)}$ bound for depth-$O(k)$ circuits (Corollary 1.3) of `2611.23109v1` all the way to $2^{\Omega(N)}$ at depth $3$.
2. **Constant-Degree Depth-3 vs. Monotone Radical Separation (Theorem 2):** By bundling blocks into $d$ groups via the substitution of [CFMSY25], for every constant integer $d \ge d_0 := 25{,}690{,}112$, there is an explicit uniform family of $m$-variate degree-$d$ monotone polynomials $Q_{d,m}$ computed by depth-3 ($\Sigma\Pi\Sigma$) circuits of size $O(d^2 m (\log(m/d))^2)$ such that for **every** $k \ge 1$, every monotone arithmetic circuit computing $Q_{d,m}^k$ has size at least $(m/d)^{\Omega(d)}$.
3. **Genuinely Non-Boolean (and Beyond-Polytope) Lower-Bound Technique (Propositions 1–2):** Our proof does **not** pass through monotone Boolean circuit lower bounds. In fact:
   - **Proposition 1:** The associated monotone Boolean support function $f_{P_n}(x) = [P_n(x) > 0]$ has an explicit **linear-size** monotone Boolean circuit of size at most $2n + 6|E(G_n)| \le 26n = 13N$. Thus the Boolean-support reduction $S^+(P^k) \ge \mathrm{mSIZE}(f_P)$ of [HY21, CFMSY25, `2611.23109v1`] cannot yield even a superlinear lower bound for $P_n^k$.
   - **Proposition 2:** Even the linear programming extension complexity of the Newton polytope $\mathrm{Newt}(P_n)$ is only $O(|E(G_n)|^2 + n|E(G_n)|) = O(N^2)$ (via an explicit compact extended formulation). Hence our **Balanced Block-Support Decomposition + Power-Diagonal Unique-Disjointness Projection** method strictly transcends both monotone Boolean circuit bounds and Newton-polytope extension complexity bounds.
4. **Complementary Polyhedral Radical Criterion (Theorem 3):** As a second, independent non-Boolean technique applicable to arbitrary (non-set-multilinear) monotone polynomials $P \in \mathbb{R}_{\ge 0}[x_1,\dots,x_n]$, we prove via exact LP duality of the tropicalized circuit that $S^+(P^k) \ge \frac{1}{2}\mathrm{xc}(\mathrm{Newt}(P))$ for every $k \ge 1$ (exploiting the scale invariance $\mathrm{Newt}(P^k) = k \cdot \mathrm{Newt}(P)$). This immediately yields $2^{\Omega(n)}$ radical lower bounds in $\mathbf{VNP}$ (e.g., for homogenized independent-set polynomials of bounded-degree graphs with exponential stable-set extension complexity, whose Boolean support also has linear monotone Boolean circuit size $O(n)$), bypassing the $2^{\Omega(\sqrt{n})}$ monotone Boolean barrier for $\mathbf{NP}$.

**Scope Note on Question 1:** Section 1.3 of `2611.23109v1` also poses Question 1 (tight $t$-wise independent robust sunflower bounds); Question 1 remains open and is not claimed in this document.

---

## 1. Preliminaries, Circuit Models, and the Polynomial $P_G$

### 1.1 Monotone Arithmetic Circuits and Radicals

Let $X = \{x_1, \dots, x_N\}$ be a set of formal variables. A polynomial $P \in \mathbb{R}[X]$ is **monotone** if every monomial in $P$ has a nonnegative real coefficient; we write $\mathbb{R}_{\ge 0}[X]$ for the semiring of monotone polynomials and $\mathrm{supp}(P) \subseteq \mathbb{N}^N$ for the set of exponent vectors of monomials with strictly positive coefficient in $P$.

A **monotone arithmetic circuit** $C$ over $\mathbb{R}_{\ge 0}$ is a finite directed acyclic graph (DAG) whose source vertices (leaves) are labeled by variables $x_i \in X$ or nonnegative real constants $c \in \mathbb{R}_{\ge 0}$, whose internal vertices (gates) have fan-in $2$ and are labeled by $+$ or $\times$, and which has a designated output vertex $\mathrm{out}$. Each vertex $v \in V(C)$ inductively computes a polynomial $Q_v \in \mathbb{R}_{\ge 0}[X]$, and $C$ computes $Q_{\mathrm{out}}$. The **size** $|C|$ of $C$ is its number of vertices $|V(C)|$, and $S^+(P)$ denotes the minimum size of a monotone arithmetic circuit computing $P$.

> *Remark on unbounded fan-in:* If a monotone circuit allows unbounded fan-in $+$ and $\times$ gates and size is measured by the number of wires $W$, then replacing each $\times$-gate of fan-in $r \ge 2$ by a binary tree of $r-1$ fan-in-$2$ $\times$-gates (while keeping unbounded fan-in $+$-gates directly in Lemma 3) yields $|\mathcal{B}| \le W$, so every lower bound proved below holds verbatim for wire-size of unbounded fan-in monotone circuits.

The **radical** $\sqrt{\mathcal{C}}$ of a class $\mathcal{C}$ of monotone polynomials consists of all monotone polynomials $P$ for which there exists a positive integer $k \ge 1$ such that $P^k \in \mathcal{C}$. Proving a lower bound $L$ against the radical of monotone arithmetic circuits means showing $S^+(P^k) \ge L$ simultaneously for **all** $k \ge 1$.

A **depth-3 ($\Sigma\Pi\Sigma$) arithmetic circuit** computes a polynomial of the form
$$\sum_{j=1}^s \prod_{\ell=1}^{d_j} L_{j,\ell}(X),$$
where each $L_{j,\ell}$ is a linear form in $X$ over $\mathbb{R}$; its size is the total number of gates and wires in the circuit.

### 1.2 The Graph Polynomial $P_G$ and Its Depth-3 Upper Bound

Let $G = ([n], E)$ be a simple undirected graph on vertex set $[n] = \{1, \dots, n\}$. Introduce $N = 2n$ variables partitioned into $n$ blocks of size $2$:
$$X := \bigsqcup_{i=1}^n X_i, \qquad X_i := \{x_{i,0}, x_{i,1}\}.$$
For $a = (a_1, \dots, a_n) \in \{0,1\}^n$, let $\mathrm{supp}(a) := \{i \in [n] : a_i = 1\}$, and let
$$e(G[a]) := \bigl|\{\{u, v\} \in E : a_u = a_v = 1\}\bigr| = \sum_{\{u,v\} \in E} a_u a_v$$
be the number of edges in the subgraph of $G$ induced by $\mathrm{supp}(a)$. Following [CFMSY25], define the $2n$-variate set-multilinear polynomial
$$P_G(X) \;:=\; \sum_{a \in \{0,1\}^n} \bigl(e(G[a]) - 1\bigr)^2 \prod_{i=1}^n x_{i, a_i}. \tag{1}$$
Clearly $P_G \in \mathbb{Z}_{\ge 0}[X]$ is monotone and multilinear of degree $n$, and for each $a \in \{0,1\}^n$,
$$\prod_{i=1}^n x_{i, a_i} \in \mathrm{supp}(P_G) \iff e(G[a]) \ne 1. \tag{2}$$
In particular, $a = (0, \dots, 0)$ has $e(G[a]) = 0 \ne 1$, so $P_G \not\equiv 0$. Define the Boolean function $f_G : \{0,1\}^n \to \{0,1\}$ by $f_G(a) = 1 \iff e(G[a]) \ne 1$.

**Lemma 1 (Uniform $\Sigma\Pi\Sigma$ Upper Bound for $P_G$ and $Q_{d,G}$; cf. [CFMSY25]).**
*Let $G = ([n], E)$ be a simple graph.*
1. *$P_G$ is computed by a $\Sigma\Pi\Sigma$ arithmetic circuit of size $O\bigl((|E|^2 + 1)n\bigr)$ expressible as the difference of two monotone $\Sigma\Pi\Sigma$ circuits (using a single negation gate). Given $G$, the circuit is constructed deterministically in time $O\bigl((|E|^2 + 1)n\bigr)$.*
2. *More generally, if $n = d n'$ for integers $d, n' \ge 1$, define the $m$-variate ($m = d 2^{n'}$) degree-$d$ monotone polynomial*
   $$Q_{d, G}(Y) \;:=\; \sum_{a \in \{0,1\}^{d n'}} \bigl(e(G[a]) - 1\bigr)^2 \prod_{i=1}^d y_{i,\,(a_{(i-1)n'+1},\,\dots,\,a_{i n'})}. \tag{3}$$
   *Then $Q_{d, G}$ is computed by a $\Sigma\Pi\Sigma$ circuit of size $O\bigl((|E|^2 + 1) m\bigr)$ using a single negation gate, constructible deterministically from $G$ in time $O\bigl((|E|^2 + 1) m\bigr)$.*

*Proof.* We prove (2); part (1) is the special case $d = n, n' = 1$ (so $m = 2n$). Write $a^{(i)} := (a_{(i-1)n'+1}, \dots, a_{in'}) \in \{0,1\}^{n'}$ for $i \in [d]$. Expanding $(e(G[a]) - 1)^2 = e(G[a])^2 - 2 e(G[a]) + 1$ gives $Q_{d,G} = (Q_2 + Q_0) - 2 Q_1$, where:
- $Q_0 := \sum_{a \in \{0,1\}^{dn'}} \prod_{i=1}^d y_{i, a^{(i)}} = \prod_{i=1}^d \bigl(\sum_{b \in \{0,1\}^{n'}} y_{i, b}\bigr)$, a single $\Pi\Sigma$ monotone term of size $O(m)$.
- For any subset $W \subseteq [d n']$, partitioning $W = \bigsqcup_{i=1}^d W_i$ across the $d$ buckets $I_i = \{(i-1)n'+1, \dots, in'\}$ gives
  $$Q_W(Y) := \sum_{a \in \{0,1\}^{dn'}} \left(\prod_{w \in W} a_w\right) \prod_{i=1}^d y_{i, a^{(i)}} = \prod_{i=1}^d \left(\sum_{\substack{b \in \{0,1\}^{n'} \\ \forall w \in W_i:\, b_{w - (i-1)n'} = 1}} y_{i, b}\right),$$
  which is a single monotone $\Pi\Sigma$ term of size at most $m + d + 1 = O(m)$.
- Hence $Q_1 = \sum_{e \in E} Q_e$ is a monotone $\Sigma\Pi\Sigma$ circuit of $|E|$ product terms (size $O(|E| m)$), and $Q_2 = \sum_{(e_1, e_2) \in E^2} Q_{e_1 \cup e_2}$ is a monotone $\Sigma\Pi\Sigma$ circuit of $|E|^2$ product terms (size $O(|E|^2 m)$).

Combining $Q_2 + Q_0$ and $-2 Q_1$ yields a $\Sigma\Pi\Sigma$ circuit of size $O((|E|^2 + 1) m)$ with a single negation gate (or a single top sum gate with coefficients $+1$ and $-2$). $\square$

---

## 2. Block Multi-Homogeneity and Balanced Block-Support Decomposition of $P_G^k$

Why did the standard Raz–Yehudayoff [RY11] balanced-product decomposition break down for powers $P_G^k$ ($k \ge 2$)? When balancing by *total degree*, a monotone circuit for $P_G^k$ can compute $P_G^{\lfloor k/2 \rfloor} \cdot P_G^{\lceil k/2 \rceil}$, whose factors have total degree $\approx kn/2$ yet both depend on *all* $n$ variable blocks $X_1, \dots, X_n$ — destroying any bipartition of $[n]$.

The key structural insight is to balance instead by the **block support size** $|A(v)|$, i.e., the number of variable blocks $X_i$ on which a gate $v$ has positive degree. Even though the complementary factor $R_v$ may still depend on blocks inside $A(v)$ (with residual degree $k - d_i(v)$), the gate $Q_v$ depends **exclusively** on $A(v)$, and $R_v$ carries **full degree $k$** on every block in $B = [n] \setminus A(v)$. As we show in Section 3, this asymmetric decomposition suffices to extract an exact, zero-error $1$-rectangle for $\mathrm{UDISJ}^{\ne 1}$.

### 2.1 Pruning and Exact Block Multi-Homogeneity

For any monomial $m = \prod_{i=1}^n x_{i,0}^{\alpha_i} x_{i,1}^{\beta_i}$ over $X$ and any block $i \in [n]$, define its **block-$i$ degree** $\deg_i(m) := \alpha_i + \beta_i \in \mathbb{N}$. A nonzero polynomial $Q \in \mathbb{R}_{\ge 0}[X]$ is **block multi-homogeneous** of multi-degree $\mathbf{d} = (d_1, \dots, d_n) \in \mathbb{N}^n$ if $\deg_i(m) = d_i$ for every $m \in \mathrm{supp}(Q)$ and every $i \in [n]$. Clearly $P_G^k$ is block multi-homogeneous of multi-degree $\mathbf{k} := (k, k, \dots, k)$.

**Lemma 2 (Pruning and Exact Block Multi-Homogeneity).**
*Let $G = ([n], E)$ be a graph, $k \ge 1$ an integer, and $C$ a monotone arithmetic circuit of size $s$ computing $P_G^k$. Then there exists a monotone arithmetic circuit $C'$ of size $|V(C')| \le s$ computing $P_G^k$ such that:*
1. *Every vertex $v \in V(C')$ computes a nonzero monotone polynomial $Q_v \in \mathbb{R}_{\ge 0}[X]$ and has a directed path to the output gate $\mathrm{out}$.*
2. *Every vertex $v \in V(C')$ is block multi-homogeneous of some multi-degree $\mathbf{d}(v) = (d_1(v), \dots, d_n(v)) \in \{0, 1, \dots, k\}^n$.*
3. *For every $+$-gate $v = u_1 + u_2$ in $C'$, $\mathbf{d}(v) = \mathbf{d}(u_1) = \mathbf{d}(u_2)$; for every $\times$-gate $v = u_1 \times u_2$ in $C'$, $\mathbf{d}(v) = \mathbf{d}(u_1) + \mathbf{d}(u_2)$.*

*Proof.* First, since $P_G^k \not\equiv 0$, iteratively eliminate in topological order every vertex $v$ computing the identically zero polynomial: replace $v + u$ or $u + v$ by $u$, and replace $v \times u$ or $u \times v$ by the zero constant (deleting $v$). Next, delete every vertex that has no directed path to $\mathrm{out}$. Call the resulting circuit $C'$; clearly $|V(C')| \le |V(C)| = s$, $C'$ computes $P_G^k$, and condition (1) holds.

For any nonzero $Q \in \mathbb{R}_{\ge 0}[X]$ and $i \in [n]$, define
$$\deg_i^+(Q) := \max_{m \in \mathrm{supp}(Q)} \deg_i(m), \qquad \deg_i^-(Q) := \min_{m \in \mathrm{supp}(Q)} \deg_i(m), \qquad \mathrm{span}_i(Q) := \deg_i^+(Q) - \deg_i^-(Q) \ge 0.$$
Because every gate in $C'$ computes a nonzero polynomial with nonnegative coefficients, there is no cancellation: for any nonzero $Q_1, Q_2 \in \mathbb{R}_{\ge 0}[X]$, $\mathrm{supp}(Q_1 + Q_2) = \mathrm{supp}(Q_1) \cup \mathrm{supp}(Q_2)$ and $\mathrm{supp}(Q_1 Q_2) = \mathrm{supp}(Q_1) + \mathrm{supp}(Q_2)$. Consequently:
- If $v = u_1 + u_2$, then $\deg_i^+(Q_v) = \max(\deg_i^+(Q_{u_1}), \deg_i^+(Q_{u_2}))$ and $\deg_i^-(Q_v) = \min(\deg_i^-(Q_{u_1}), \deg_i^-(Q_{u_2}))$, whence $\mathrm{span}_i(Q_v) \ge \max(\mathrm{span}_i(Q_{u_1}), \mathrm{span}_i(Q_{u_2}))$.
- If $v = u_1 \times u_2$ (including squaring gates where $u_1 = u_2$), then $\deg_i^+(Q_v) = \deg_i^+(Q_{u_1}) + \deg_i^+(Q_{u_2})$ and $\deg_i^-(Q_v) = \deg_i^-(Q_{u_1}) + \deg_i^-(Q_{u_2})$, whence $\mathrm{span}_i(Q_v) = \mathrm{span}_i(Q_{u_1}) + \mathrm{span}_i(Q_{u_2}) \ge \max(\mathrm{span}_i(Q_{u_1}), \mathrm{span}_i(Q_{u_2}))$.

Thus $\mathrm{span}_i(Q_v)$ is nondecreasing along every directed edge of $C'$. Since every $v \in V(C')$ has a directed path to $\mathrm{out}$ and $\mathrm{span}_i(Q_{\mathrm{out}}) = \mathrm{span}_i(P_G^k) = 0$, we obtain $\mathrm{span}_i(Q_v) = 0$ for all $v \in V(C')$ and $i \in [n]$. Therefore each $Q_v$ is block multi-homogeneous with unique multi-degree $\mathbf{d}(v) \in \mathbb{N}^n$.

For a $+$-gate $v = u_1 + u_2$, $\deg_i^-(Q_v) = \deg_i^+(Q_v) = d_i(v)$ forces $d_i(u_1) = d_i(u_2) = d_i(v)$. For a $\times$-gate $v = u_1 \times u_2$, $d_i(v) = d_i(u_1) + d_i(u_2)$. Hence $d_i(v)$ is nondecreasing along directed edges of $C'$, giving $0 \le d_i(v) \le d_i(\mathrm{out}) = k$ for every $v \in V(C')$ and $i \in [n]$. $\square$

### 2.2 Balanced Block-Support Decomposition

For every vertex $v \in V(C')$, define its **block support**
$$A(v) \;:=\; \bigl\{i \in [n] : d_i(v) > 0\bigr\} \subseteq [n].$$
By Lemma 2(3):
- For every leaf $v$, $|A(v)| \le 1$ (specifically $0$ for a positive constant, $1$ for a variable $x_{i,b}$).
- For $\mathrm{out}$, $A(\mathrm{out}) = [n]$, so $|A(\mathrm{out})| = n$.
- For every $+$-gate $v = u_1 + u_2$, $A(v) = A(u_1) = A(u_2)$.
- For every $\times$-gate $v = u_1 \times u_2$, $A(v) = A(u_1) \cup A(u_2)$, hence $|A(v)| \le |A(u_1)| + |A(u_2)|$.

**Lemma 3 (Balanced Block-Support Decomposition).**
*Assume $n \ge 4$ and let $C'$ be as in Lemma 2. Define the set of balanced gates*
$$\mathcal{B} \;:=\; \Bigl\{v \in V(C') : \frac{n}{3} \le |A(v)| \le \frac{2n}{3}\Bigr\}.$$
*Then $|\mathcal{B}| \le |V(C')| \le s$, and for each $v \in \mathcal{B}$ there exists a monotone polynomial $R_v \in \mathbb{R}_{\ge 0}[X]$ such that:*
1. *$P_G(X)^k = \sum_{v \in \mathcal{B}} Q_v(X) \cdot R_v(X)$.*
2. *For every $v \in \mathcal{B}$ with $R_v \not\equiv 0$, $R_v$ is block multi-homogeneous of multi-degree $\mathbf{k} - \mathbf{d}(v)$, and $\mathrm{supp}(Q_v R_v) \subseteq \mathrm{supp}(P_G^k)$.*

*Proof.* Let $\mathcal{L} := \{w \in V(C') : |A(w)| > 2n/3\}$. Since $n \ge 4$, every leaf satisfies $|A(v)| \le 1 < n/3$, so no leaf lies in $\mathcal{B} \cup \mathcal{L}$, while $\mathrm{out} \in \mathcal{L}$ since $|A(\mathrm{out})| = n > 2n/3$.

We prove by induction in topological order over all $w \in \mathcal{L}$ that there exist monotone polynomials $\{R_{w, v}\}_{v \in \mathcal{B}} \subseteq \mathbb{R}_{\ge 0}[X]$ such that
$$Q_w = \sum_{v \in \mathcal{B}} Q_v \cdot R_{w, v}. \tag{4}$$
Fix $w \in \mathcal{L}$ (necessarily an internal gate) and assume (4) holds for every strict ancestor of $w$ in $\mathcal{L}$.
- **Case 1 ($w = u_1 + u_2$):** Since $A(u_1) = A(u_2) = A(w)$, both $u_1, u_2 \in \mathcal{L}$. By the induction hypothesis, setting $R_{w, v} := R_{u_1, v} + R_{u_2, v} \in \mathbb{R}_{\ge 0}[X]$ yields $Q_w = Q_{u_1} + Q_{u_2} = \sum_{v \in \mathcal{B}} Q_v R_{w, v}$.
- **Case 2 ($w = u_1 \times u_2$):** Since $|A(u_1)| + |A(u_2)| \ge |A(u_1) \cup A(u_2)| = |A(w)| > 2n/3$, at least one child $u \in \{u_1, u_2\}$ satisfies $|A(u)| > n/3$; let $u'$ be the other child (breaking ties arbitrarily if both qualify).
  - *Subcase 2a ($|A(u)| \le 2n/3$):* Then $u \in \mathcal{B}$. Set $R_{w, u} := Q_{u'} \in \mathbb{R}_{\ge 0}[X]$ and $R_{w, v} := 0$ for all $v \in \mathcal{B} \setminus \{u\}$. Then $Q_w = Q_u Q_{u'} = \sum_{v \in \mathcal{B}} Q_v R_{w, v}$.
  - *Subcase 2b ($|A(u)| > 2n/3$):* Then $u \in \mathcal{L}$. By the induction hypothesis on $u$, $Q_u = \sum_{v \in \mathcal{B}} Q_v R_{u, v}$. Setting $R_{w, v} := R_{u, v} \cdot Q_{u'} \in \mathbb{R}_{\ge 0}[X]$ gives $Q_w = Q_u Q_{u'} = \sum_{v \in \mathcal{B}} Q_v R_{w, v}$.

Evaluating (4) at $w = \mathrm{out}$ and putting $R_v := R_{\mathrm{out}, v}$ establishes (1). For (2), if $v \in \mathcal{B}$ has $R_v \not\equiv 0$, then since every summand $Q_{v'} R_{v'}$ has nonnegative coefficients, $\mathrm{supp}(Q_v R_v) \subseteq \mathrm{supp}(P_G^k)$. Because $Q_v$ is nonzero of multi-degree $\mathbf{d}(v)$ and $P_G^k$ has multi-degree $\mathbf{k}$, every $m \in \mathrm{supp}(R_v)$ must satisfy $\deg_i(m) + d_i(v) = k$ for every $i \in [n]$, i.e., $R_v$ is block multi-homogeneous of multi-degree $\mathbf{k} - \mathbf{d}(v)$. $\square$

---

## 3. Power-Diagonal Unique-Disjointness Projection and Corruption Bound

For every string $a \in \{0,1\}^n$, define its **$k$-th power diagonal monomial**
$$m_a^{(k)} \;:=\; \prod_{i=1}^n x_{i, a_i}^k.$$
Observe that in $P_G(X)^k = \sum_{a^{(1)}, \dots, a^{(k)} \in \{0,1\}^n} \prod_{t=1}^k \bigl(e(G[a^{(t)}]) - 1\bigr)^2 \prod_{i=1}^n x_{i, a^{(t)}_i}$, a $k$-tuple $(a^{(1)}, \dots, a^{(k)})$ produces the diagonal monomial $m_a^{(k)}$ **if and only if** $a^{(1)} = a^{(2)} = \cdots = a^{(k)} = a$. Hence the coefficient of $m_a^{(k)}$ in $P_G^k$ is exactly $(e(G[a]) - 1)^{2k}$, so
$$m_a^{(k)} \in \mathrm{supp}(P_G^k) \iff e(G[a]) \ne 1 \iff a \in f_G^{-1}(1). \tag{5}$$

For each $v \in \mathcal{B}$, define the set of diagonal strings covered by $Q_v R_v$:
$$T_v \;:=\; \bigl\{a \in \{0,1\}^n : m_a^{(k)} \in \mathrm{supp}(Q_v R_v)\bigr\}. \tag{6}$$
By Lemma 3(1) and (5) (and nonnegativity of all coefficients),
$$f_G^{-1}(1) \;=\; \bigcup_{v \in \mathcal{B}} T_v. \tag{7}$$

Now fix a balanced gate $v \in \mathcal{B}$ with $R_v \not\equiv 0$, and let $A := A(v)$ and $B := [n] \setminus A$. Crucially, $d_i(v) \ge 1$ for every $i \in A$, while $d_j(v) = 0$ (and hence $d_j(R_v) = k$) for every $j \in B$.

Recall that a subset of edges $M \subseteq E$ is an **induced matching** in $G$ if the induced subgraph $G[V(M)]$ has edge set exactly $M$ (i.e., the edges of $M$ are vertex-disjoint and no edge of $G \setminus M$ has both endpoints in $V(M)$).

**Lemma 4 (Power-Diagonal Unique-Disjointness Projection).**
*Fix $v \in \mathcal{B}$ with $R_v \not\equiv 0$, and let $A := A(v)$, $B := [n] \setminus A$. Let $M \subseteq E$ be any induced matching in $G$, partitioned into:*
- *$E_{AB} := M \cap E_G(A, B) = \bigl\{\{u_1, v_1\}, \dots, \{u_s, v_s\}\bigr\}$ with $u_\ell \in A$ and $v_\ell \in B$ for $\ell \in [s]$,*
- *$M_A := M \cap E(G[A])$ and $M_B := M \cap E(G[B])$.*

*Fix any assignments $z_A \in \{0,1\}^{V(M_A)}$ and $z_B \in \{0,1\}^{V(M_B)}$ such that $e(G[z_A]) = 0$ and $e(G[z_B]) = 0$. For $(x, y) \in \{0,1\}^s \times \{0,1\}^s$, define $a(x, y) \in \{0,1\}^n$ by*
$$a(x, y)_w \;:=\; \begin{cases} x_\ell & \text{if } w = u_\ell \text{ for } \ell \in [s], \\ y_\ell & \text{if } w = v_\ell \text{ for } \ell \in [s], \\ (z_A)_w & \text{if } w \in V(M_A), \\ (z_B)_w & \text{if } w \in V(M_B), \\ 0 & \text{if } w \in [n] \setminus V(M). \end{cases}$$
*Define the set of covered disjoint pairs*
$$T^{(0)} \;:=\; \bigl\{(x, y) \in \{0,1\}^s \times \{0,1\}^s : \langle x, y \rangle = 0 \;\text{ and }\; a(x, y) \in T_v\bigr\},$$
*where $\langle x, y \rangle := \sum_{\ell=1}^s x_\ell y_\ell$, and form its coordinate projections*
$$\mathcal{X} := \{x \in \{0,1\}^s : \exists y,\, (x, y) \in T^{(0)}\}, \qquad \mathcal{Y} := \{y' \in \{0,1\}^s : \exists x',\, (x', y') \in T^{(0)}\}.$$
*Then $T^{(0)} \subseteq \mathcal{X} \times \mathcal{Y}$, and **every** pair $(x, y') \in \mathcal{X} \times \mathcal{Y}$ satisfies $\langle x, y' \rangle \ne 1$.*

*Proof.* The inclusion $T^{(0)} \subseteq \mathcal{X} \times \mathcal{Y}$ is immediate. Suppose for the sake of contradiction that there exists $(x, y') \in \mathcal{X} \times \mathcal{Y}$ with $\langle x, y' \rangle = 1$. Let $\ell^* \in [s]$ be the unique index with $x_{\ell^*} = y'_{\ell^*} = 1$, so $x_\ell y'_\ell = 0$ for every $\ell \in [s] \setminus \{\ell^*\}$.

1. Since $x \in \mathcal{X}$, there exists $y \in \{0,1\}^s$ such that $(x, y) \in T^{(0)}$; let $a := a(x, y) \in T_v$. Because $m_a^{(k)} = \prod_{i \in A} x_{i, a_i}^k \prod_{j \in B} x_{j, a_j}^k \in \mathrm{supp}(Q_v R_v)$ and $Q_v$ is block multi-homogeneous of multi-degree $\mathbf{d}(v)$ with $d_j(v) = 0$ for all $j \in B$, the unique monomial in $\mathrm{supp}(Q_v)$ that can divide $m_a^{(k)}$ is
   $$p_1 \;:=\; \prod_{i \in A} x_{i, a_i}^{d_i(v)} \in \mathrm{supp}(Q_v).$$
2. Since $y' \in \mathcal{Y}$, there exists $x' \in \{0,1\}^s$ such that $(x', y') \in T^{(0)}$, so $\langle x', y' \rangle = 0$ and $a' := a(x', y') \in T_v$. Because $R_v$ has multi-degree $\mathbf{k} - \mathbf{d}(v)$ with $k - d_j(v) = k$ for all $j \in B$, the unique monomial in $\mathrm{supp}(R_v)$ that can divide $m_{a'}^{(k)}$ is
   $$p_2 \;:=\; \left(\prod_{i \in A} x_{i, a'_i}^{k - d_i(v)}\right) \left(\prod_{j \in B} x_{j, a'_j}^k\right) \in \mathrm{supp}(R_v).$$
3. By Lemma 3(2), the product monomial $M^* := p_1 \cdot p_2$ belongs to $\mathrm{supp}(Q_v R_v) \subseteq \mathrm{supp}(P_G^k)$:
   $$M^* \;=\; \left(\prod_{i \in A} x_{i, a_i}^{d_i(v)} x_{i, a'_i}^{k - d_i(v)}\right) \left(\prod_{j \in B} x_{j, a'_j}^k\right) \in \mathrm{supp}(P_G^k).$$
4. Because $M^* \in \mathrm{supp}(P_G^k)$ and $P_G$ is monotone, there exist $k$ strings $c^{(1)}, \dots, c^{(k)} \in \{0,1\}^n$ such that:
   - $c^{(t)} \in \mathrm{supp}(P_G)$, i.e., $e(G[c^{(t)}]) \ne 1$, for **every** $t \in [k]$; and
   - $\prod_{t=1}^k \prod_{r=1}^n x_{r, c^{(t)}_r} = M^*$.

Comparing exponents in every block $r \in [n]$ yields the following exact constraints:
- **Outside $V(M)$:** For every $w \in [n] \setminus V(M)$, $a_w = a'_w = 0$, so block $w$ in $M^*$ is $x_{w, 0}^k$; hence $c^{(t)}_w = 0$ for all $t \in [k]$.
- **On $V(M_A) \subseteq A$:** For every $w \in V(M_A)$, $a_w = a'_w = (z_A)_w$, so block $w$ in $M^*$ is $x_{w, (z_A)_w}^k$; hence $c^{(t)}_w = (z_A)_w$ for all $t \in [k]$.
- **On $V(M_B) \subseteq B$:** For every $w \in V(M_B)$, $a'_w = (z_B)_w$ and $w \in B$, so block $w$ in $M^*$ is $x_{w, (z_B)_w}^k$; hence $c^{(t)}_w = (z_B)_w$ for all $t \in [k]$.
- **On $B$-endpoints of $E_{AB}$:** For every $\ell \in [s]$, $v_\ell \in B$ has $a'_{v_\ell} = y'_\ell$, so block $v_\ell$ in $M^*$ is $x_{v_\ell, y'_\ell}^k$; hence $c^{(t)}_{v_\ell} = y'_\ell$ for all $t \in [k]$.
- **On $u_{\ell^*} \in A$:** We have $a_{u_{\ell^*}} = x_{\ell^*} = 1$ and $d_{u_{\ell^*}}(v) \ge 1$ (since $u_{\ell^*} \in A = A(v)$). Hence the exponent of $x_{u_{\ell^*}, 1}$ in $M^*$ is at least $d_{u_{\ell^*}}(v) \ge 1$. Therefore there exists at least one index $t^* \in [k]$ such that
  $$c^{(t^*)}_{u_{\ell^*}} = 1.$$
- **On $u_\ell \in A$ for $\ell \in [s] \setminus \{\ell^*\}$:** Block $u_\ell$ in $M^*$ is $x_{u_\ell, x_\ell}^{d_{u_\ell}(v)} x_{u_\ell, x'_\ell}^{k - d_{u_\ell}(v)}$, which forces $c^{(t^*)}_{u_\ell} \in \{x_\ell, x'_\ell\}$. Now check the product $c^{(t^*)}_{u_\ell} \cdot c^{(t^*)}_{v_\ell} = c^{(t^*)}_{u_\ell} \cdot y'_\ell$:
  - If $y'_\ell = 0$, the product is $0$.
  - If $y'_\ell = 1$, then $x_\ell = 0$ (since $\langle x, y' \rangle = 1$ with unique overlap at $\ell^*$) **and** $x'_\ell = 0$ (since $\langle x', y' \rangle = 0$). Hence $c^{(t^*)}_{u_\ell} \in \{0\}$, so $c^{(t^*)}_{u_\ell} \cdot c^{(t^*)}_{v_\ell} = 0$.

Now count the edges in $G[\mathrm{supp}(c^{(t^*)})]$. Since $\mathrm{supp}(c^{(t^*)}) \subseteq V(M)$ and $M = M_A \sqcup M_B \sqcup E_{AB}$ is an **induced matching** in $G$, the edges of $G[\mathrm{supp}(c^{(t^*)})]$ are precisely those edges of $M_A$, $M_B$, and $E_{AB}$ whose endpoints both have bit $1$ in $c^{(t^*)}$:
- On $M_A$: $c^{(t^*)}|_{V(M_A)} = z_A$ induces $e(G[z_A]) = 0$ edges.
- On $M_B$: $c^{(t^*)}|_{V(M_B)} = z_B$ induces $e(G[z_B]) = 0$ edges.
- On $E_{AB}$: for $\ell = \ell^*$, $c^{(t^*)}_{u_{\ell^*}} = 1$ and $c^{(t^*)}_{v_{\ell^*}} = y'_{\ell^*} = 1$, contributing $1$ edge; for every $\ell \ne \ell^*$, $c^{(t^*)}_{u_\ell} c^{(t^*)}_{v_\ell} = 0$, contributing $0$ edges.

Therefore $e(G[c^{(t^*)}]) = 0 + 0 + 1 = 1$, contradicting $c^{(t^*)} \in \mathrm{supp}(P_G)$. Thus $\langle x, y' \rangle \ne 1$ for every $(x, y') \in \mathcal{X} \times \mathcal{Y}$. $\square$

Next we include a self-contained 10-line proof of the Kaibel–Weltge [KW15] corruption bound for $\mathrm{UDISJ}^{\ne 1}_s$.

**Lemma 5 (Kaibel–Weltge Corruption Bound for $\mathrm{UDISJ}^{\ne 1}_s$).**
*For every integer $s \ge 0$ and all subsets $\mathcal{X}, \mathcal{Y} \subseteq \{0,1\}^s$ such that $\langle x, y \rangle \ne 1$ for every $(x, y) \in \mathcal{X} \times \mathcal{Y}$, the number of disjoint pairs in $\mathcal{X} \times \mathcal{Y}$ satisfies*
$$N(\mathcal{X} \times \mathcal{Y}) \;:=\; \bigl|\{(x, y) \in \mathcal{X} \times \mathcal{Y} : \langle x, y \rangle = 0\}\bigr| \;\le\; 2^s.$$
*Consequently, if $(x, y)$ is sampled by drawing each coordinate pair $(x_\ell, y_\ell)$ independently and uniformly from $\{(0,0), (1,0), (0,1)\}$, then $\Pr_{(x, y)}[(x, y) \in \mathcal{X} \times \mathcal{Y}] \le (2/3)^s$.*

*Proof.* We induct on $s \ge 0$. For $s = 0$, $\{0,1\}^0$ has cardinality $1$, so $N(\mathcal{X} \times \mathcal{Y}) \le 1 = 2^0$.

For $s \ge 1$, split $\mathcal{X}$ and $\mathcal{Y}$ on their last coordinate: for $b \in \{0,1\}$, let $\mathcal{X}_b := \{u \in \{0,1\}^{s-1} : (u, b) \in \mathcal{X}\}$ and $\mathcal{Y}_b := \{v \in \{0,1\}^{s-1} : (v, b) \in \mathcal{Y}\}$. Two pairs $(u, b)$ and $(v, c)$ are disjoint iff $\langle u, v \rangle = 0$ and $bc = 0$, so
$$N(\mathcal{X} \times \mathcal{Y}) \;=\; N(\mathcal{X}_0 \times \mathcal{Y}_0) + N(\mathcal{X}_1 \times \mathcal{Y}_0) + N(\mathcal{X}_0 \times \mathcal{Y}_1).$$
Observe three properties inherited from the hypothesis $\langle x, y \rangle \ne 1$ on $\mathcal{X} \times \mathcal{Y}$:
1. For all $u \in \mathcal{X}_1$ and $v \in \mathcal{Y}_1$, $\langle (u, 1), (v, 1) \rangle = \langle u, v \rangle + 1 \ne 1$, so $\langle u, v \rangle \ne 0$; i.e., **no disjoint pair $(u, v)$ can belong to $\mathcal{X}_1 \times \mathcal{Y}_1$**.
2. Every $(u, v) \in (\mathcal{X}_0 \cup \mathcal{X}_1) \times \mathcal{Y}_0$ satisfies $\langle u, v \rangle = \langle (u, b), (v, 0) \rangle \ne 1$ (for whichever $b \in \{0,1\}$ puts $u \in \mathcal{X}_b$).
3. Similarly, every $(u, v) \in \mathcal{X}_0 \times (\mathcal{Y}_0 \cup \mathcal{Y}_1)$ satisfies $\langle u, v \rangle \ne 1$.

Now compare the indicator contribution of any disjoint pair $(u, v) \in \{0,1\}^{s-1} \times \{0,1\}^{s-1}$ ($\langle u, v \rangle = 0$) to
$$\mathrm{LHS}(u, v) := \mathbf{1}[(u, v) \in \mathcal{X}_0 \times \mathcal{Y}_0] + \mathbf{1}[(u, v) \in \mathcal{X}_1 \times \mathcal{Y}_0] + \mathbf{1}[(u, v) \in \mathcal{X}_0 \times \mathcal{Y}_1]$$
and
$$\mathrm{RHS}(u, v) := \mathbf{1}[(u, v) \in (\mathcal{X}_0 \cup \mathcal{X}_1) \times \mathcal{Y}_0] + \mathbf{1}[(u, v) \in \mathcal{X}_0 \times (\mathcal{Y}_0 \cup \mathcal{Y}_1)].$$
Let $\alpha_b := \mathbf{1}[u \in \mathcal{X}_b]$ and $\beta_b := \mathbf{1}[v \in \mathcal{Y}_b]$. By property (1), $\alpha_1 \beta_1 = 0$. Checking every case:
- If $\alpha_0 = \beta_0 = 1$, then $\mathrm{RHS}(u, v) = 1 + 1 = 2$, while $\mathrm{LHS}(u, v) = 1 + \alpha_1 + \beta_1 \le 2$ (since $\alpha_1 \beta_1 = 0$ forbids $\alpha_1 = \beta_1 = 1$).
- If $\alpha_0 = 0$ and $\beta_0 = 1$, then $\mathrm{LHS}(u, v) = \alpha_1 = \mathrm{RHS}(u, v)$.
- If $\alpha_0 = 1$ and $\beta_0 = 0$, then $\mathrm{LHS}(u, v) = \beta_1 = \mathrm{RHS}(u, v)$.
- If $\alpha_0 = \beta_0 = 0$, then $\mathrm{LHS}(u, v) = 0 = \mathrm{RHS}(u, v)$.

Summing over all disjoint $(u, v)$ and applying the induction hypothesis to the two valid $(s-1)$-dimensional rectangles from properties (2) and (3) yields
$$N(\mathcal{X} \times \mathcal{Y}) \;\le\; N\bigl((\mathcal{X}_0 \cup \mathcal{X}_1) \times \mathcal{Y}_0\bigr) + N\bigl(\mathcal{X}_0 \times (\mathcal{Y}_0 \cup \mathcal{Y}_1)\bigr) \;\le\; 2^{s-1} + 2^{s-1} \;=\; 2^s.$$
Dividing by $3^s = |\{(0,0), (1,0), (0,1)\}^s|$ gives the probability bound. $\square$

---

## 4. Greedy Induced Matching on Balanced Edge-Expanders and Main Radical Separations

We say that a simple graph $G = ([n], E)$ is a **$(d, \delta)$-balanced-edge-expander** (with $d \ge 1$, $\delta > 0$) if:
1. its maximum degree satisfies $\Delta(G) \le d$; and
2. for every partition $\{A, B\}$ of $[n]$ with $\frac{n}{3} \le |A|, |B| \le \frac{2n}{3}$, we have $|E_G(A, B)| \ge \delta n$.

**Lemma 6 (General Radical Lower Bound on Balanced Edge-Expanders).**
*Let $n \ge 4$, and let $G = ([n], E)$ be a $(d, \delta)$-balanced-edge-expander. Set*
$$m \;:=\; \left\lfloor \frac{\delta n}{4 d^2} \right\rfloor \qquad \text{and} \qquad p \;:=\; \frac{\delta}{d}.$$
*Then for **every** positive integer $k \ge 1$, every monotone arithmetic circuit computing $P_G(X)^k$ has size at least*
$$S^+\bigl(P_G^k\bigr) \;\ge\; \frac{1}{2} \exp\!\left(\frac{p m}{8}\right) \;=\; \frac{1}{2} \exp\!\left(\frac{\delta}{8 d} \left\lfloor \frac{\delta n}{4 d^2} \right\rfloor\right). \tag{8}$$

*Proof.* If $m = 0$, the right-hand side of (8) is $\frac{1}{2}$, which holds trivially since $P_G^k$ is nonconstant and hence $S^+(P_G^k) \ge 1$. Assume therefore that $m \ge 1$.

Consider the following randomized greedy algorithm (adapted from [Sri19, CFMSY25], streamlined to delete only the closed distance-$1$ neighborhood) to sample an induced matching $M$ of size $m$ in $G$:
1. Initialize $M_0 := \emptyset$.
2. For $t = 1, 2, \dots, m$:
   - Let $R_t := \bigcup_{e \in M_{t-1}} N_G[e]$, where $N_G[\{u, v\}] := \{u, v\} \cup N_G(u) \cup N_G(v)$ is the closed neighborhood of $e$.
   - Let $G_{t-1} := G - R_t$ be the induced subgraph of $G$ on $[n] \setminus R_t$.
   - Sample an edge $e_t$ uniformly at random from $E(G_{t-1})$, and set $M_t := M_{t-1} \cup \{e_t\}$.
3. Output $M := M_m$.

First we verify well-definedness and the induced-matching property. For any edge $e = \{u, v\} \in E$, since $u \in N_G(v)$ and $v \in N_G(u)$ and $\Delta(G) \le d$,
$$|N_G[e]| \;\le\; (d + 1) + (d + 1) - 2 \;=\; 2d.$$
Hence at every step $t \in [m]$, $|R_t| \le 2d(t - 1) < 2d m \le \frac{\delta n}{2d}$. Since each vertex in $R_t$ is incident to at most $d$ edges, deleting $R_t$ destroys at most $d |R_t| < 2 d^2 m \le \frac{\delta}{2} n$ edges of $G$. Therefore, for **every** balanced partition $\{A, B\}$ of $[n]$ ($\frac{n}{3} \le |A|, |B| \le \frac{2n}{3}$) and every step $t \in [m]$, regardless of the prior history $M_{t-1}$:
$$|E(G_{t-1}) \cap E_G(A, B)| \;\ge\; |E_G(A, B)| - d |R_t| \;>\; \delta n - \frac{\delta}{2} n \;=\; \frac{\delta}{2} n \;>\; 0. \tag{9}$$
In particular (taking $A = \{1, \dots, \lfloor n/2 \rfloor\}$), $E(G_{t-1})$ is always nonempty, so the algorithm succeeds with probability $1$. Furthermore, since both endpoints of $e_t$ lie outside $N_G[V(M_{t-1})]$, neither endpoint of $e_t$ is adjacent to any vertex of $V(M_{t-1})$; by induction on $t$, $M = M_m$ is **always** an induced matching of size $m$.

Now define the hard distribution over $a \in \{0,1\}^n$ as follows:
1. Sample the induced matching $M$ of size $m$ using the greedy algorithm above.
2. Set $a_w := 0$ for all $w \in [n] \setminus V(M)$, and independently for each edge $\{u, v\} \in M$, sample $(a_u, a_v)$ uniformly from $\{(0,0), (1,0), (0,1)\}$.

Because $M$ is an induced matching and no edge of $M$ has both endpoints set to $1$, we have $e(G[a]) = 0 \ne 1$ deterministically, so $\Pr_{M, a}[a \in f_G^{-1}(1)] = 1$.

Now let $C$ be a monotone arithmetic circuit of size $s$ computing $P_G^k$, and apply Lemmas 2 and 3 to obtain the balanced gate set $\mathcal{B}$ ($|\mathcal{B}| \le s$) and covering $f_G^{-1}(1) = \bigcup_{v \in \mathcal{B}} T_v$. Fix any $v \in \mathcal{B}$ with $R_v \not\equiv 0$, and let $A := A(v)$, $B := [n] \setminus A$. Since $|A|, |B| \in [n/3, 2n/3]$, inequality (9) holds at every step $t \in [m]$. Together with $|E(G_{t-1})| \le |E(G)| \le \frac{d}{2} n$, we get
$$\Pr\bigl[e_t \in E_G(A, B) \;\big|\; M_{t-1}\bigr] \;=\; \frac{|E(G_{t-1}) \cap E_G(A, B)|}{|E(G_{t-1})|} \;\ge\; \frac{\delta n / 2}{d n / 2} \;=\; \frac{\delta}{d} \;=\; p.$$
Let $I_t := \mathbf{1}[e_t \in E_G(A, B)]$ and $S := \sum_{t=1}^m I_t = |M \cap E_G(A, B)|$. For $\theta := \ln 2$ (so $e^{-\theta} = \frac{1}{2}$), at every step $t \in [m]$,
$$\mathbb{E}\bigl[e^{-\theta I_t} \mid M_{t-1}\bigr] \;=\; 1 - \Pr[I_t = 1 \mid M_{t-1}](1 - e^{-\theta}) \;\le\; 1 - \frac{p}{2} \;\le\; \exp\!\left(-\frac{p}{2}\right).$$
Iterating conditional expectations over $t = m, m-1, \dots, 1$ yields $\mathbb{E}[e^{-\theta S}] \le \exp(-p m / 2)$. By Markov's inequality,
$$\Pr_M\!\left[S \le \frac{p m}{2}\right] \;=\; \Pr_M\!\left[e^{-\theta S} \ge e^{-\theta p m / 2}\right] \;\le\; \exp\!\left(\frac{\ln 2}{2} p m - \frac{1}{2} p m\right) \;=\; \exp\!\left(-\frac{1 - \ln 2}{2} p m\right).$$
Using the elementary Taylor lower bound $e^{3/4} > 1 + \frac{3}{4} + \frac{1}{2}\bigl(\frac{3}{4}\bigr)^2 = \frac{65}{32} > 2$, we have $\ln 2 < \frac{3}{4}$ and hence $\frac{1 - \ln 2}{2} > \frac{1}{8}$. Thus
$$\Pr_M\!\left[|M \cap E_G(A, B)| \le \frac{p m}{2}\right] \;\le\; \exp\!\left(-\frac{p m}{8}\right). \tag{10}$$

On the other hand, condition on **any** outcome of $M$ with $s_M := |M \cap E_G(A, B)| > \frac{p m}{2}$, and further condition on the mutually independent random assignments $z_A := a|_{V(M_A)}$ and $z_B := a|_{V(M_B)}$ (which deterministically satisfy $e(G[z_A]) = e(G[z_B]) = 0$). Conditioned on $(M, z_A, z_B)$, the pairs $(x_\ell, y_\ell) = (a_{u_\ell}, a_{v_\ell})$ on $E_{AB} = M \cap E_G(A, B)$ are i.i.d. uniform on $\{(0,0), (1,0), (0,1)\}$. By Lemmas 4 and 5,
$$\Pr_a\bigl[a \in T_v \;\big|\; M, z_A, z_B\bigr] \;=\; \Pr_{(x, y)}\bigl[(x, y) \in T^{(0)}\bigr] \;\le\; \Pr_{(x, y)}\bigl[(x, y) \in \mathcal{X} \times \mathcal{Y}\bigr] \;\le\; \left(\frac{2}{3}\right)^{s_M}.$$
Averaging over $(z_A, z_B)$ and using $\frac{2}{3} = 1 - \frac{1}{3} \le e^{-1/3}$ and $s_M > \frac{p m}{2}$, we obtain
$$\Pr_{M, a}\!\left[a \in T_v \;\Big|\; |M \cap E_G(A, B)| > \frac{p m}{2}\right] \;\le\; \left(\frac{2}{3}\right)^{p m / 2} \;\le\; \exp\!\left(-\frac{p m}{6}\right) \;\le\; \exp\!\left(-\frac{p m}{8}\right). \tag{11}$$
Combining (10) and (11) gives $\Pr_{M, a}[a \in T_v] \le 2 \exp(-p m / 8)$ for every $v \in \mathcal{B}$. Finally, by (7) and the union bound,
$$1 \;=\; \Pr_{M, a}\bigl[a \in f_G^{-1}(1)\bigr] \;\le\; \sum_{v \in \mathcal{B}} \Pr_{M, a}[a \in T_v] \;\le\; 2 |\mathcal{B}| \exp\!\left(-\frac{p m}{8}\right) \;\le\; 2 s \exp\!\left(-\frac{p m}{8}\right),$$
which rearranges to (8). $\square$

### 4.1 Explicit Uniform Balanced Edge-Expanders for Every $n \ge 400$

To make our polynomial family completely explicit and deterministic-polytime constructible for **all** integers $n \ge 400$ with concrete numerical constants, we use the canonical $8$-regular Margulis–Gabber–Galil multigraph.

**Lemma 7 (Explicit $(8, \frac{1}{28})$-Balanced-Edge-Expander for All $n \ge 400$).**
*For every integer $r \ge 1$, let $H_r$ be the $8$-regular undirected multigraph on vertex set $\mathbb{Z}_r \times \mathbb{Z}_r$ where each vertex $(x, y) \in \mathbb{Z}_r^2$ has $8$ incident edges connecting it to*
$$(x \pm 2y,\, y),\quad (x \pm (2y + 1),\, y),\quad (x,\, y \pm 2x),\quad (x,\, y \pm (2x + 1)) \pmod r.$$
*Let $G_r$ be the underlying simple graph of $H_r$ (deleting self-loops and coalescing parallel edges). For every integer $n \ge 400$, let $r := \lfloor \sqrt{n} \rfloor \ge 20$, and define $G_n$ on $[n]$ as the disjoint union of $G_r$ on the first $r^2$ vertices and $n - r^2$ isolated vertices. Then:*
1. *$G_n$ is deterministically constructible in time $O(n)$, is simple, and has maximum degree $\Delta(G_n) \le 8$ (hence $|E(G_n)| \le 4n$).*
2. *$G_n$ is an $(8, \frac{1}{28})$-balanced-edge-expander: for every partition $\{A, B\}$ of $[n]$ with $\frac{n}{3} \le |A|, |B| \le \frac{2n}{3}$, we have $|E_{G_n}(A, B)| \ge \frac{1}{28} n$.*

*Proof.* Part (1) is immediate because each of the $r^2 \le n$ vertices has at most $8$ neighbors computable in $O(1)$ arithmetic operations.

For part (2), let $A_{H_r}$ be the symmetric $r^2 \times r^2$ adjacency matrix of the $8$-regular multigraph $H_r$. By the theorem of Gabber–Galil [GG81] and Jimbo–Maruoka [JM87] (see also Hoory–Linial–Wigderson [HLW06, Section 8.1, Theorem 8.1]), every eigenvalue $\lambda$ of $A_{H_r}$ on the orthogonal complement $\mathbf{1}^\perp \subset \mathbb{R}^{r^2}$ satisfies $|\lambda| \le 5\sqrt{2}$ for every integer $r \ge 1$.

For any partition $\{A_0, B_0\}$ of $\mathbb{Z}_r^2$, set $f := |B_0| \mathbf{1}_{A_0} - |A_0| \mathbf{1}_{B_0} \in \mathbf{1}^\perp$. Then $\|f\|_2^2 = |A_0| |B_0| (|A_0| + |B_0|) = r^2 |A_0| |B_0|$, while
$$\langle f, (8I - A_{H_r}) f \rangle \;=\; \frac{1}{2} \sum_{u, v \in \mathbb{Z}_r^2} (A_{H_r})_{u, v} (f_u - f_v)^2 \;=\; r^4 \, e_{H_r}(A_0, B_0),$$
where $e_{H_r}(A_0, B_0) := \sum_{u \in A_0, v \in B_0} (A_{H_r})_{u, v}$ counts multigraph edges crossing $(A_0, B_0)$ with multiplicity (self-loops contribute $0$). Since $f \perp \mathbf{1}$ and $8I - A_{H_r} \succeq (8 - 5\sqrt{2})I$ on $\mathbf{1}^\perp$,
$$e_{H_r}(A_0, B_0) \;\ge\; (8 - 5\sqrt{2}) \frac{|A_0| |B_0|}{r^2}.$$

Next, observe that any two **distinct** vertices $u = (x, y) \ne v = (x', y')$ in $\mathbb{Z}_r^2$ are connected by **at most $4$** parallel edges in $H_r$: the first four generators preserve the second coordinate ($y' = y$) while the last four preserve the first coordinate ($x' = x$), and since $u \ne v$, at most one of the equalities $x' = x$ and $y' = y$ can hold. Hence $(A_{H_r})_{u, v} \le 4$ for every $u \ne v$, so the underlying simple graph $G_r$ satisfies
$$|E_{G_r}(A_0, B_0)| \;\ge\; \frac{1}{4}\, e_{H_r}(A_0, B_0) \;\ge\; \frac{8 - 5\sqrt{2}}{4} \cdot \frac{|A_0| |B_0|}{r^2} \;>\; \frac{23}{100} \cdot \frac{|A_0| |B_0|}{r^2},$$
where we used the exact inequality $\bigl(8 - \frac{92}{100}\bigr)^2 = \bigl(\frac{708}{100}\bigr)^2 = \frac{501{,}264}{10{,}000} > 50 = (5\sqrt{2})^2$, so $\frac{8 - 5\sqrt{2}}{4} > \frac{92}{400} = \frac{23}{100}$.

Finally, for any $n \ge 400$ and $r = \lfloor \sqrt{n} \rfloor \ge 20$, we have $n - r^2 \le (r+1)^2 - 1 - r^2 = 2r \le \frac{2r^2}{20} \le \frac{n}{10}$, so $r^2 \ge \frac{9}{10} n$. Given any balanced partition $\{A, B\}$ of $[n]$ with $|A|, |B| \in [n/3, 2n/3]$, let $A_0 := A \cap [r^2]$ and $B_0 := B \cap [r^2]$. Then
$$|A_0| \;\ge\; |A| - (n - r^2) \;\ge\; \frac{n}{3} - \frac{n}{10} \;=\; \frac{7}{30} n \;\ge\; \frac{7}{30} r^2,$$
and symmetrically $|B_0| \ge \frac{7}{30} r^2$. Since $|A_0| + |B_0| = r^2$, the product $|A_0| |B_0|$ is minimized at $|A_0| = \frac{7}{30} r^2$, giving $|A_0| |B_0| \ge \frac{7}{30} \cdot \frac{23}{30} r^4 = \frac{161}{900} r^4$. Therefore
$$|E_{G_n}(A, B)| \;=\; |E_{G_r}(A_0, B_0)| \;\ge\; \frac{23}{100} \cdot \frac{161}{900} r^2 \;\ge\; \frac{23 \cdot 161 \cdot 9}{100 \cdot 900 \cdot 10} n \;=\; \frac{33{,}327}{900{,}000} n \;>\; \frac{1}{28} n,$$
since $33{,}327 \times 28 = 933{,}156 > 900{,}000$. $\square$

### 4.2 Proofs of Main Theorems 1 and 2

**Theorem 1 (Optimal Strongly Exponential Depth-3 vs. Monotone Radical Separation).**
*For every integer $n \ge 400$, let $P_n := P_{G_n}(X)$ be the $N$-variate ($N = 2n$) monotone multilinear polynomial defined in (1) from the explicit graph $G_n$ of Lemma 7. Then:*
1. *(Uniform Depth-3 Upper Bound with One Negation):* $P_n$ is computed by a $\Sigma\Pi\Sigma$ arithmetic circuit of size $O(N^3)$, expressible as the difference of two monotone $\Sigma\Pi\Sigma$ circuits and deterministically constructible in time $O(N^3)$.
2. *(Strongly Exponential Radical Lower Bound):* For **every** positive integer $k \ge 1$, every monotone arithmetic circuit computing $P_n^k$ has size at least
   $$S^+\bigl(P_n^k\bigr) \;\ge\; \frac{1}{2} \exp\!\left(\frac{1}{1792} \left\lfloor \frac{n}{7168} \right\rfloor\right) \;=\; 2^{\Omega(N)}.$$

*Proof.* By Lemma 7, $G_n$ is deterministically constructible in time $O(n)$, has $|E(G_n)| \le 4n$, and is an $(8, \frac{1}{28})$-balanced-edge-expander. Part (1) follows immediately from Lemma 1(1) since $(|E(G_n)|^2 + 1) n = O(n^3) = O(N^3)$. Part (2) follows immediately from Lemma 6 with $d = 8$ and $\delta = \frac{1}{28}$, giving $4 d^2 / \delta = 4 \cdot 64 \cdot 28 = 7168$ and $8 d / \delta = 8 \cdot 8 \cdot 28 = 1792$. $\square$

**Theorem 2 (Constant-Degree Depth-3 vs. Monotone Radical Separation).**
*Let $d_0 := 25{,}690{,}112$. For every constant integer $d \ge d_0$ and every integer $n' \ge \lceil 1 + \ln(16d) \rceil$, let $m := d \cdot 2^{n'}$ and let $Q_{d, m} := Q_{d, G_{d n'}}(Y)$ be the $m$-variate degree-$d$ monotone polynomial defined in (3). Then:*
1. *(Uniform Depth-3 Upper Bound):* $Q_{d, m}$ is computed by a uniform $\Sigma\Pi\Sigma$ circuit of size $O\bigl(d^2 m (\log_2(m/d))^2\bigr)$ using a single negation gate.
2. *(Radical Lower Bound):* For **every** positive integer $k \ge 1$, every monotone arithmetic circuit computing $Q_{d, m}^k$ has size at least
   $$S^+\bigl(Q_{d, m}^k\bigr) \;\ge\; \frac{1}{4} \left(\frac{m}{d}\right)^{\!c_0 d} \;=\; \left(\frac{m}{d}\right)^{\!\Omega(d)}, \qquad c_0 := \frac{1}{12{,}845{,}056 \ln 2} > \frac{1}{9{,}633{,}792} > 10^{-7}.$$

*Proof.* Set $n := d n'$. Since $d \ge d_0 > 400$ and $n' \ge 1$, Lemma 7 applies to $G_n$ with $|E(G_n)| \le 4 d n' = 4 d \log_2(m/d)$, so Lemma 1(2) immediately gives (1).

For (2), observe that under the monomial substitution
$$y_{i, b} \;\longleftarrow\; \prod_{j=1}^{n'} x_{(i-1)n' + j,\, b_j} \qquad \bigl(i \in [d],\; b = (b_1, \dots, b_{n'}) \in \{0,1\}^{n'}\bigr),$$
the polynomial $Q_{d, m}(Y)$ becomes $P_{G_n}(X)$, and hence $Q_{d, m}(Y)^k$ becomes $P_{G_n}(X)^k$. In each bucket $i \in [d]$, all $2^{n'}$ target monomials can be generated simultaneously from the $2n'$ input leaves by building prefix products of lengths $\ell = 2, 3, \dots, n'$, using $\sum_{\ell=2}^{n'} 2^\ell = 2^{n'+1} - 4$ monotone $\times$-gates per bucket. Moreover, for each bucket $I_i$ ($|I_i| = n'$), the graph $G_n$ has at least $\frac{d}{28}n'$ edges and at most $8n'$ edges incident to $I_i$, leaving at least $\frac{d}{28}n' - 8n' \ge 2$ edges in $G_n[[n] \setminus I_i]$; thus setting $a_w = 1$ on all $w \in [n] \setminus I_i$ makes $e(G_n[a]) \ge 2 \ne 1$ for every choice of $b = a|_{I_i} \in \{0,1\}^{n'}$, showing that every variable $y_{i, b}$ appears in $\mathrm{supp}(Q_{d, m}^k)$. Consequently, any monotone circuit $C$ of size $s = |V(C)|$ computing $Q_{d, m}^k$ has at least $m = d \cdot 2^{n'}$ leaves labeled by $Y$-variables; replacing all $Y$-variable leaves of $C$ by the $2 d n'$ $X$-variable leaves and $d(2^{n'+1} - 4)$ preprocessing $\times$-gates yields a monotone circuit $C_{\mathrm{comp}}$ computing $P_{G_n}^k$ with $|V(C_{\mathrm{comp}})| \le s - m + 2 d n' + d(2^{n'+1} - 4) = s + d(2^{n'} + 2 n' - 4) < s + 2m$ vertices (as $2n' - 4 < 2^{n'}$ for all $n' \ge 1$). Setting $K := 1792 \cdot 7168 = 12{,}845{,}056$ (so $d_0 = 2K$) and applying Theorem 1(2) together with $\lfloor x \rfloor > x - 1$,
$$s + 2m \;>\; S^+\bigl(P_{G_n}^k\bigr) \;\ge\; \frac{1}{2}\exp\!\left(\frac{1}{1792}\left\lfloor \frac{d n'}{7168} \right\rfloor\right) \;>\; \frac{1}{2}\, e^{-1/1792} \exp\!\left(\frac{d n'}{K}\right).$$
Since $d \ge 2K$, $\ln 2 < \frac{3}{4}$, and $n' \ge 1 + \ln(16d)$, we have
$$\frac{d n'}{K} - \frac{3}{4} n' - \frac{1}{1792} - \ln(16d) \;\ge\; \frac{5}{4} n' - \frac{1}{1792} - \ln(16d) \;>\; n' - 1 - \ln(16d) \;\ge\; 0,$$
whence
$$2m \;=\; 2d \cdot 2^{n'} \;<\; 2d\, e^{3 n'/4} \;<\; \frac{1}{8}\, e^{-1/1792} \exp\!\left(\frac{d n'}{K}\right).$$
Subtracting this bound from the lower bound on $s + 2m$ and using $e^{-1/1792} > 1 - \frac{1}{1792} = \frac{1791}{1792} > \frac{2}{3}$ (since $3 \cdot 1791 = 5373 > 3584 = 2 \cdot 1792$) yields
$$s \;>\; \left(\frac{1}{2} - \frac{1}{8}\right) e^{-1/1792} \exp\!\left(\frac{d n'}{K}\right) \;=\; \frac{3}{8}\, e^{-1/1792} \exp\!\left(\frac{d n'}{K}\right) \;>\; \frac{1}{4}\exp\!\left(\frac{d n'}{K}\right) \;=\; \frac{1}{4}\left(\frac{m}{d}\right)^{\!c_0 d}.$$
Finally, $\ln 2 < \frac{3}{4}$ gives $c_0 = \frac{1}{K \ln 2} > \frac{4}{3K} = \frac{1}{9{,}633{,}792} > 10^{-7}$. $\square$

---

## 5. Impossibility of Boolean-Support and Newton-Polytope Proofs for $P_G$, plus a General Polyhedral Radical Criterion

We now prove that our lower bound in Theorem 1 **cannot** be obtained from the Boolean-support reduction (Remark 3.4, `obs:radicaltomonotone`, of `2611.23109v1`), nor even from the LP extension complexity of the Newton polytope of $P_G$. We then establish the LP extension complexity radical criterion (Theorem 3) as a second, independent non-Boolean technique.

### 5.1 Linear-Size Monotone Boolean Circuit for $f_{P_G}$

Recall that for any monotone polynomial $P \in \mathbb{R}_{\ge 0}[X]$, its associated monotone Boolean function $f_P : \{0,1\}^{2n} \to \{0,1\}$ is defined by $f_P(x) = 1 \iff P(x) > 0$.

**Proposition 1 (Linear Monotone Boolean Complexity of $f_{P_G}$).**
*For every simple graph $G = ([n], E)$, the monotone Boolean function $f_{P_G} : \{0,1\}^{2n} \to \{0,1\}$ is computed by a fan-in-$2$ monotone Boolean circuit with at most $2n + 6|E|$ gates (specifically $2n + 6|E| - 5$ gates when $|E| \ge 2$, $2n + 1$ gates when $|E| = 1$, and $2n - 1$ gates when $|E| = 0$). In particular, for the explicit graph $G_n$ of Theorem 1 ($|E(G_n)| \le 4n$), $f_{P_n}$ has a monotone Boolean circuit of linear size at most $26n = 13N$.*

*Proof.* Order the edges of $G$ as $e_1, \dots, e_M$ ($M := |E|$). Define the following monotone Boolean subcircuits on $x = (x_{1,0}, x_{1,1}, \dots, x_{n,0}, x_{n,1}) \in \{0,1\}^{2n}$:
1. $\Phi_{\mathrm{valid}}(x) := \bigwedge_{i=1}^n (x_{i,0} \lor x_{i,1})$: uses $n$ OR gates and $n - 1$ AND gates ($2n - 1$ gates).
2. If $M = 0$, $e(G[a]) = 0 \ne 1$ for every $a \in \{0,1\}^n$, so $f_{P_G}(x) = \Phi_{\mathrm{valid}}(x)$ uses $2n - 1$ gates.
3. If $M \ge 1$, define $\Phi_0(x) := \bigwedge_{\{u, v\} \in E} (x_{u,0} \lor x_{v,0})$, using $M$ OR gates and $M - 1$ AND gates ($2M - 1$ gates).
   - If $M = 1$, no assignment induces $\ge 2$ edges, so $f_{P_G}(x) = \Phi_{\mathrm{valid}}(x) \land \Phi_0(x)$ uses $(2n - 1) + 1 + 1 = 2n + 1$ gates.
   - If $M \ge 2$, compute edge indicators $y_r := x_{u_r, 1} \land x_{v_r, 1}$ for $e_r = \{u_r, v_r\} \in E$ ($M$ AND gates), prefix ORs $p_1 := y_1$ and $p_r := p_{r-1} \lor y_r$ for $2 \le r \le M - 1$ ($M - 2$ OR gates), pair indicators $q_r := p_{r-1} \land y_r$ for $2 \le r \le M$ ($M - 1$ AND gates), and $\Phi_{\ge 2}(x) := \bigvee_{r=2}^M q_r$ ($M - 2$ OR gates), totaling $4M - 5$ gates for $\Phi_{\ge 2}$. Combining $\Phi_{\mathrm{valid}} \land (\Phi_0 \lor \Phi_{\ge 2})$ adds $2$ gates, for a grand total of $(2n - 1) + (2M - 1) + (4M - 5) + 2 = 2n + 6M - 5$ gates.

Now verify the exact Boolean identity
$$f_{P_G}(x) \;=\; \Phi_{\mathrm{valid}}(x) \land \bigl(\Phi_0(x) \lor \Phi_{\ge 2}(x)\bigr) \qquad \forall x \in \{0,1\}^{2n}.$$
Since $P_G(x) > 0 \iff \exists a \in \{0,1\}^n$ with ($\forall i,\, x_{i, a_i} = 1$) and $e(G[a]) \ne 1$:
- If $\Phi_{\mathrm{valid}}(x) = 0$, some block $i$ has $x_{i,0} = x_{i,1} = 0$, so no $a$ satisfies $\forall i,\, x_{i,a_i} = 1$, and both sides equal $0$.
- Assume $\Phi_{\mathrm{valid}}(x) = 1$.
  - ($\Rightarrow$) Suppose $a \in \{0,1\}^n$ witnesses $P_G(x) > 0$. If $e(G[a]) = 0$, then for every $\{u, v\} \in E$ at least one of $a_u, a_v$ is $0$, so at least one of $x_{u,0}, x_{v,0}$ is $1$, giving $\Phi_0(x) = 1$. If $e(G[a]) \ge 2$, there exist two distinct edges $e_{r_1}, e_{r_2} \in E$ with all endpoints in $\mathrm{supp}(a)$, so $y_{r_1} = y_{r_2} = 1$, giving $\Phi_{\ge 2}(x) = 1$.
  - ($\Leftarrow$) If $\Phi_0(x) = 1$, define $a \in \{0,1\}^n$ by $a_i := 0$ whenever $x_{i,0} = 1$, and $a_i := 1$ otherwise (in which case $\Phi_{\mathrm{valid}}(x) = 1$ forces $x_{i,1} = 1$). Then $x_{i, a_i} = 1$ for all $i$. No edge $\{u, v\} \in E$ has $a_u = a_v = 1$ (else $x_{u,0} = x_{v,0} = 0$, contradicting $\Phi_0(x) = 1$), so $e(G[a]) = 0 \ne 1$ and $P_G(x) > 0$. If $\Phi_{\ge 2}(x) = 1$, define $a \in \{0,1\}^n$ by $a_i := 1$ whenever $x_{i,1} = 1$, and $a_i := 0$ otherwise (so $x_{i,0} = 1$). Then $x_{i, a_i} = 1$ for all $i$, and at least two edges of $G$ lie in $\mathrm{supp}(a)$, so $e(G[a]) \ge 2 \ne 1$ and $P_G(x) > 0$. $\square$

### 5.2 Compact Extended Formulation for $\mathrm{Newt}(P_G)$

Recall that the **Newton polytope** of $P \in \mathbb{R}_{\ge 0}[x_1,\dots,x_N]$ is $\mathrm{Newt}(P) := \mathrm{conv}(\mathrm{supp}(P)) \subset \mathbb{R}^N$, and its **LP extension complexity** $\mathrm{xc}(K)$ is the minimum number of linear inequalities defining a polyhedron $Q \subset \mathbb{R}^D$ that projects linearly onto $K$.

For $P_G(X)$, every exponent vector satisfies $\alpha_{i,0} + \alpha_{i,1} = 1$ for all $i \in [n]$, so the coordinate projection $(\alpha_{i,0}, \alpha_{i,1})_{i=1}^n \mapsto (\alpha_{i,1})_{i=1}^n$ is an affine isomorphism from $\mathrm{Newt}(P_G)$ onto the $0/1$-polytope
$$K_G \;:=\; \mathrm{conv}\bigl\{a \in \{0,1\}^n : e(G[a]) \ne 1\bigr\} \;\subset\; [0,1]^n.$$

**Proposition 2 (Quadratic Extension Complexity of $\mathrm{Newt}(P_G)$).**
*For every simple graph $G = ([n], E)$, the Newton polytope $\mathrm{Newt}(P_G)$ has LP extension complexity at most $2n + |E|^2 + n|E| + |E| = O(|E|^2 + n|E|)$. In particular, for $G_n$ of Theorem 1 ($|E(G_n)| \le 4n$), $\mathrm{xc}(\mathrm{Newt}(P_n)) \le 20 n^2 + 6n = O(N^2)$.*

*Proof.* Since $K_G$ is affinely isomorphic to $\mathrm{Newt}(P_G)$, it suffices to give an explicit extended formulation for $K_G$. For each edge $e = \{u, v\} \in E$, let $N_G(e) := (N_G(u) \cup N_G(v)) \setminus \{u, v\}$, $N_G[e] := \{u, v\} \cup N_G(e)$, $V'_e := [n] \setminus N_G[e]$, and $G'_e := G[V'_e]$ (with edge set $E'_e := E(G'_e)$).

Define the polytope $\mathcal{Q}_G$ in variables $x \in \mathbb{R}^n$ and $\{\lambda_{e, e'}\}_{e \in E,\, e' \in E'_e}$ by the following linear inequalities:
1. $0 \le x_i \le 1$ for all $i \in [n]$ ($2n$ inequalities);
2. $\lambda_{e, e'} \ge 0$ for all $e \in E$ and $e' \in E'_e$ (at most $|E|^2$ inequalities);
3. $\sum_{e' \in E'_e:\, z \in e'} \lambda_{e, e'} \le x_z$ for all $e \in E$ and $z \in V'_e$ (at most $n |E|$ inequalities);
4. $\sum_{e' \in E'_e} \lambda_{e, e'} \ge x_u + x_v - 1 - \sum_{w \in N_G(e)} x_w$ for all $e = \{u, v\} \in E$ ($|E|$ inequalities).

Let $\pi(\mathcal{Q}_G) := \{x \in \mathbb{R}^n : \exists \lambda,\; (x, \lambda) \in \mathcal{Q}_G\}$. We prove $\pi(\mathcal{Q}_G) = K_G$.

By strong LP duality applied for each fixed $e = \{u, v\} \in E$ and $x \in [0,1]^n$, the maximum of $\sum_{e' \in E'_e} \lambda_{e, e'}$ subject to (2)–(3) equals the minimum fractional vertex-cover weight
$$\tau^*(G'_e; x) \;:=\; \min\Bigl\{\sum_{z \in V'_e} c_z x_z \;\Big|\; c \in \mathbb{R}_{\ge 0}^{V'_e},\; c_{z_1} + c_{z_2} \ge 1 \text{ for all } \{z_1, z_2\} \in E'_e\Bigr\}$$
(when $E'_e = \emptyset$, the maximum is $0$ and the minimum is $0$ achieved at $c \equiv 0$). Therefore, $x \in \pi(\mathcal{Q}_G)$ if and only if $x \in [0,1]^n$ and, for every $e = \{u, v\} \in E$ and every fractional vertex cover $c \in \mathbb{R}_{\ge 0}^{V'_e}$ of $G'_e$,
$$(1 - x_u) + (1 - x_v) + \sum_{w \in N_G(e)} x_w + \sum_{z \in V'_e} c_z x_z \;\ge\; 1. \tag{12}$$

- **($K_G \subseteq \pi(\mathcal{Q}_G)$):** Let $a \in \{0,1\}^n$ satisfy $e(G[a]) \ne 1$, and test (12) for any $e = \{u, v\} \in E$ and any fractional vertex cover $c$ of $G'_e$. If $a_u = 0$ or $a_v = 0$, then $(1 - a_u) + (1 - a_v) \ge 1$. If $a_u = a_v = 1$ and $a_w = 1$ for some $w \in N_G(e)$, then $\sum_{w \in N_G(e)} a_w \ge 1$. Otherwise $a_u = a_v = 1$ and $a_w = 0$ for all $w \in N_G(e)$, so $e$ is an edge of $G[a]$; since $e(G[a]) \ne 1$, $G[a]$ must contain a second edge $e' = \{z_1, z_2\}$, which cannot touch $N_G[e]$ and hence lies in $E'_e$. Then $\sum_{z \in V'_e} c_z a_z \ge c_{z_1} + c_{z_2} \ge 1$. Thus every vertex $a$ of $K_G$ satisfies (12), and by convexity $K_G \subseteq \pi(\mathcal{Q}_G)$.

- **($\pi(\mathcal{Q}_G) \subseteq K_G$):** Suppose $x \in [0,1]^n \setminus K_G$. By hyperplane separation, there exists $w \in \mathbb{R}^n$ such that $\langle w, x \rangle > \max_{a \in K_G} \langle w, a \rangle$. Let $a^* \in \{0,1\}^n$ maximize $\langle w, a \rangle$ over $\{0,1\}^n$ (so $w_i \ge 0$ if $a^*_i = 1$, and $w_i \le 0$ if $a^*_i = 0$). Since $\langle w, a^* \rangle \ge \langle w, x \rangle > \max_{a \in K_G} \langle w, a \rangle$, we must have $a^* \notin K_G$, i.e., $e(G[a^*]) = 1$. Let $e = \{u, v\}$ be the unique edge of $G[a^*]$, and define $\Delta := \langle w, a^* \rangle - \max_{a \in K_G} \langle w, a \rangle > 0$. Rescaling $w$ so that $\Delta = 1$, we have $\langle w, a^* - x \rangle < 1$ and $\langle w, a^* - a \rangle \ge 1$ for every $a \in \{0,1\}^n$ with $e(G[a]) \ne 1$.

  Let $I := \mathrm{supp}(a^*) \setminus \{u, v\} \subseteq V'_e$ (note $I$ is an independent set in $G'_e$, and $a^*_w = 0$ for all $w \in N_G(e)$). Write $c_z := -w_z \ge 0$ for $z \notin \mathrm{supp}(a^*)$, and set $c_z := 0$ for $z \in I$. Testing specific points $a \in K_G$ in $\langle w, a^* - a \rangle \ge 1$ yields:
  - $a = a^* - e_u$ and $a = a^* - e_v$ have $0$ edges, so $w_u \ge 1$ and $w_v \ge 1$;
  - for each $w \in N_G(e)$, $a^* + e_w$ has $\ge 2$ edges, so $c_w \ge 1$;
  - for each edge $\{z_1, z_2\} \in E'_e$: if $z_1 \in I$ and $z_2 \notin I$, then $a^* + e_{z_2}$ has $\ge 2$ edges, so $c_{z_1} + c_{z_2} = c_{z_2} \ge 1$; if $z_1, z_2 \notin I$, then $a^* + e_{z_1} + e_{z_2}$ has $\ge 2$ edges, so $c_{z_1} + c_{z_2} \ge 1$ (and no edge has both endpoints in the independent set $I$).

  Thus $c|_{V'_e}$ is a fractional vertex cover of $G'_e$. Since $x \in [0,1]^n$, $w_i \ge 0$ on $I$, $w_u, w_v \ge 1$, and $c_w \ge 1$ on $N_G(e)$, we obtain
  $$(1 - x_u) + (1 - x_v) + \sum_{w \in N_G(e)} x_w + \sum_{z \in V'_e} c_z x_z \;\le\; \sum_{i \in \mathrm{supp}(a^*)} w_i (1 - x_i) + \sum_{z \notin \mathrm{supp}(a^*)} (-w_z) x_z \;=\; \langle w, a^* - x \rangle \;<\; 1,$$
  violating (12). Therefore $x \notin \pi(\mathcal{Q}_G)$.

Hence $\pi(\mathcal{Q}_G) = K_G$, completing the proof. $\square$

### 5.3 General Polyhedral Radical Lower Bound via Extension Complexity

For completeness, we also record a second, completely general non-Boolean lower-bound criterion for the radical of monotone arithmetic circuits based on the scale invariance of LP extension complexity.

**Theorem 3 (Extension Complexity Lower Bound for Monotone Radicals).**
*Let $P \in \mathbb{R}_{\ge 0}[x_1, \dots, x_n]$ be any nonzero monotone polynomial, and let $k \ge 1$ be any positive integer. Then every monotone arithmetic circuit computing $P^k$ satisfies*
$$S^+\bigl(P^k\bigr) \;\ge\; \frac{1}{2}\, \mathrm{xc}\bigl(\mathrm{Newt}(P)\bigr).$$
*More precisely, if a pruned fan-in-$2$ monotone circuit computing $P^k$ has $s_+$ addition gates and $s_\times$ multiplication gates, then $\mathrm{xc}(\mathrm{Newt}(P)) \le 2 s_+ + s_\times$.*

*Proof.* Let $C$ be a monotone arithmetic circuit computing $P^k$. Eliminate identically-zero gates and vertices without a directed path to $\mathrm{out}$ as in Lemma 2; every remaining vertex $g \in V(C)$ computes a nonzero monotone polynomial $Q_g \in \mathbb{R}_{\ge 0}[x_1, \dots, x_n]$. Let $V_+$, $V_\times$, $V_{\mathrm{var}}$, $V_{\mathrm{const}}$ partition $V(C)$ into $+$-gates, $\times$-gates, variable leaves, and positive constant leaves, with $s_+ = |V_+|$ and $s_\times = |V_\times|$. (If $\mathrm{out}$ is a leaf, then $P^k$ is a single monomial and $\mathrm{Newt}(P)$ is a single point with $\mathrm{xc} = 0$, so the inequality is trivial; assume $\mathrm{out} \in V_+ \cup V_\times$.)

For each $g \in V(C)$ and any $v \in \mathbb{R}^n$, define the support function $h_g(v) := \max_{\alpha \in \mathrm{Newt}(Q_g)} \langle \alpha, v \rangle$. Because all coefficients are nonnegative (no cancellation), $\mathrm{Newt}(Q_a + Q_b) = \mathrm{conv}(\mathrm{Newt}(Q_a) \cup \mathrm{Newt}(Q_b))$ and $\mathrm{Newt}(Q_a Q_b) = \mathrm{Newt}(Q_a) + \mathrm{Newt}(Q_b)$, so:
- $h_g(v) = v_i$ if $g$ is labeled $x_i$; $h_g(v) = 0$ if $g \in V_{\mathrm{const}}$;
- $h_g(v) = \max(h_{g_1}(v), h_{g_2}(v))$ if $g = g_1 + g_2 \in V_+$;
- $h_g(v) = h_{g_1}(v) + h_{g_2}(v)$ if $g = g_1 \times g_2 \in V_\times$;
- $h_{\mathrm{out}}(v) = h_{\mathrm{Newt}(P^k)}(v) = h_{k \cdot \mathrm{Newt}(P)}(v) = k \cdot h_{\mathrm{Newt}(P)}(v)$.

For fixed $v \in \mathbb{R}^n$, consider the primal linear program over $y \in \mathbb{R}^{V(C)}$:
$$\min \; y_{\mathrm{out}} \quad \text{subject to} \quad \begin{cases} y_g = v_i & (g \in V_{\mathrm{var}} \text{ labeled } x_i), \\ y_g = 0 & (g \in V_{\mathrm{const}}), \\ y_g - y_{g_1} \ge 0,\;\; y_g - y_{g_2} \ge 0 & (g = g_1 + g_2 \in V_+), \\ y_g - y_{g_1} - y_{g_2} \ge 0 & (g = g_1 \times g_2 \in V_\times). \end{cases}$$
By topological induction on the DAG and monotonicity of $\max$ and $+$, every feasible $y$ satisfies $y_g \ge h_g(v)$ for all $g \in V(C)$, while $y_g := h_g(v)$ is feasible and achieves $y_{\mathrm{out}} = h_{\mathrm{out}}(v) = k \cdot h_{\mathrm{Newt}(P)}(v)$.

Now form the LP dual with nonnegative flow variables $u_{g, 1}, u_{g, 2} \ge 0$ ($g \in V_+$) and $w_g \ge 0$ ($g \in V_\times$), and free variables $\alpha_i$ (for each variable $x_i$) and $\gamma_c$ (for each $c \in V_{\mathrm{const}}$). Writing $\mathrm{inflow}(g)$ for the sum of flows entering $g$ from its parents ($u_{p, r}$ for each wire $(g \to p)$ into $p \in V_+$, and $m(g, p) w_p$ for each $p = a \times b \in V_\times$ where $m(g, p) \in \{0, 1, 2\}$ counts occurrences of $g$ as an input of $p$) and $\mathrm{outflow}(g) := u_{g,1} + u_{g,2}$ ($g \in V_+$) or $w_g$ ($g \in V_\times$), the dual LP maximizes $\sum_{i=1}^n \alpha_i v_i$ over the feasible region $\mathcal{Q}$ defined by:
- $u_{g,1}, u_{g,2} \ge 0$ ($g \in V_+$) and $w_g \ge 0$ ($g \in V_\times$) — exactly **$2 s_+ + s_\times$ inequalities**;
- flow-conservation equalities: $\mathrm{outflow}(\mathrm{out}) = 1$ (since $C$ is a DAG and every vertex was pruned to have a directed path to $\mathrm{out}$, $\mathrm{out}$ has out-degree $0$ and $\mathrm{inflow}(\mathrm{out}) = 0$), $\mathrm{outflow}(g) = \mathrm{inflow}(g)$ for every internal gate $g \in (V_+ \cup V_\times) \setminus \{\mathrm{out}\}$, and $\alpha_i = \sum_{g \in V_{\mathrm{var}}:\,\mathrm{label}(g)=x_i} \mathrm{inflow}(g)$ for $i \in [n]$ (with $\gamma_c = \mathrm{inflow}(c)$ eliminated as unconstrained slack).

Because all variables $u, w$ are nonnegative and the circuit is a DAG with $\mathrm{outflow}(\mathrm{out}) = 1$, reverse topological induction from $\mathrm{out}$ immediately shows that every coordinate of $(u, w) \in \mathcal{Q}$ is bounded; hence $\mathcal{Q}$ is a compact polytope with at most $2 s_+ + s_\times$ inequalities. By LP strong duality, letting $\pi(u, w) := (\alpha_1, \dots, \alpha_n)$, for **every** $v \in \mathbb{R}^n$,
$$\max_{z \in \frac{1}{k}\mathcal{Q}} \langle \pi(z), v \rangle \;=\; \frac{1}{k} \max_{z \in \mathcal{Q}} \langle \pi(z), v \rangle \;=\; \frac{1}{k} \cdot k \, h_{\mathrm{Newt}(P)}(v) \;=\; \max_{\alpha \in \mathrm{Newt}(P)} \langle \alpha, v \rangle.$$
Since two compact convex sets in $\mathbb{R}^n$ with identical support functions are equal, $\pi\bigl(\frac{1}{k}\mathcal{Q}\bigr) = \mathrm{Newt}(P)$. Thus $\mathrm{xc}(\mathrm{Newt}(P)) \le 2 s_+ + s_\times \le 2 S^+(P^k)$. $\square$

> *Consequence for $\mathbf{VNP}$:* Applying Theorem 3 to the homogenized independent-set polynomial $I_G^{\mathrm{hom}}(X) := \sum_{S \in \mathcal{I}(G)} \prod_{i \in S} x_{i,1} \prod_{i \notin S} x_{i,0} \in \mathbf{VNP}$ of an explicit bounded-degree graph $G$ whose stable-set polytope satisfies $\mathrm{xc}(\mathrm{STAB}(G)) = 2^{\Omega(n)}$ [FMPTW15, GJW18] immediately yields $S^+((I_G^{\mathrm{hom}})^k) \ge 2^{\Omega(n)}$ for all $k \ge 1$, even though its Boolean support $f_{I_G^{\mathrm{hom}}}(x) = \bigwedge_i (x_{i,0} \lor x_{i,1}) \land \bigwedge_{\{u,v\} \in E} (x_{u,0} \lor x_{v,0})$ has linear monotone Boolean circuit size $O(n)$.

---

## 6. Verification

The accompanying exact-arithmetic script `verify.py` (strictly zero floating-point operations, zero `/` operators, using only exact Python integers and `fractions.Fraction`) independently verifies every key claim, algebraic identity, finite specialization, and numerical constant in this proof:
1. Exact symbolic $\Sigma\Pi\Sigma$ identity $P_G = Q_2 - 2Q_1 + Q_0$ and constant-degree $Q_{d, G}$ substitution identity.
2. Exhaustive verification of the linear-size monotone Boolean circuit for $f_{P_G}$ (Proposition 1) across all $2^{2n}$ inputs for multiple graphs.
3. End-to-end execution of Lemmas 2, 3, and 4 on concrete monotone circuits for $P_G^k$ ($k = 2, 3, 4$) with squaring gates, fan-out, and split multi-degrees, verifying exact polynomial identity $P_G^k = \sum_{v \in \mathcal{B}} Q_v R_v$ and zero-error $\mathrm{UDISJ}^{\ne 1}_s$ projection on every induced matching and $(z_A, z_B)$.
4. Exhaustive verification of the Kaibel–Weltge inductive step and $N(\mathcal{X} \times \mathcal{Y}) \le 2^s$ bound (Lemma 5) for $s = 0, 1, 2, 3$ and structured/maximal families for $s = 4, 5$.
5. Exact rational LDL$^T$ certification that $50 I - (A_{H_r}|_{\mathbf{1}^\perp})^2 \succ 0$ for the Margulis–Gabber–Galil graphs $H_r$ ($r = 3, 4, 5$), exact 8-regularity, symmetry, and max non-loop multiplicity $\le 4$ for $r = 3, \dots, 10$, exact exhaustive cut verification on $G_3$, greedy induced-matching simulation on $G_5$, and exact integer verification of all numerical constants in Lemmas 6–7 and Theorems 1–2.
6. Exact rational LP verification of Proposition 2 (the compact extended formulation $\mathcal{Q}_G$ of $K_G$) and Theorem 3 (the scaled DAG flow polytope $\frac{1}{k}\mathcal{Q}$ projecting onto $\mathrm{Newt}(P)$).

---

## References

- **[CFMSY25]** B. Cavalar, T. B. Fabris, P. Mukhopadhyay, S. Srinivasan, and A. Yehudayoff, *Negations are powerful even in small depth*, `arXiv:2512.19515`, STOC 2026.
- **[CFMSY26]** B. Cavalar, T. B. Fabris, P. Mukhopadhyay, S. Srinivasan, and A. Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds*, `arXiv:2611.23109v1` / `ECCC TR26-220`, FOCS 2026.
- **[FMPTW15]** S. Fiorini, S. Massar, S. Pokutta, H. R. Tiwary, and R. de Wolf, *Exponential lower bounds for polytopes in combinatorial optimization*, J. ACM 62(2), 2015.
- **[GG81]** O. Gabber and Z. Galil, *Explicit constructions of linear-sized superconcentrators*, J. Comput. System Sci. 22(3):407–420, 1981.
- **[GJW18]** M. Göös, R. Jain, and T. Watson, *Extension complexity of independent set polytopes*, SIAM J. Comput. 47(1):241–269, 2018.
- **[HLW06]** S. Hoory, N. Linial, and A. Wigderson, *Expander graphs and their applications*, Bull. Amer. Math. Soc. 43(4):439–561, 2006.
- **[HY21]** P. Hrubeš and A. Yehudayoff, *Shadows of Newton polytopes*, CCC 2021 / Israel J. Math. 2023.
- **[JM87]** S. Jimbo and A. Maruoka, *Expanders obtained from affine transformations*, Combinatorica 7(4):343–354, 1987.
- **[KW15]** V. Kaibel and S. Weltge, *A short proof that the extension complexity of the correlation polytope grows exponentially*, Discrete Comput. Geom. 53(2):397–401, 2015.
- **[RY11]** R. Raz and A. Yehudayoff, *Multilinear formulas, maximal-partition discrepancy and mixed-sources extractors*, J. Comput. System Sci. 77(1):167–190, 2011.
- **[Sri19]** S. Srinivasan, *Strongly exponential separation between monotone VP and monotone VNP*, FOCS 2019 / ACM Trans. Comput. Theory 2020.

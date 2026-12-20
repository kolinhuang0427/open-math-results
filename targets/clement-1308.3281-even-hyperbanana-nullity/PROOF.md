# Proof of the Even-Hyperbanana Nullity Conjecture (`arXiv:1308.3281v1`)

**Theorem.** Let $b \ge 2$ be an integer and let $d = 2b$. For any generic embedding $\mathbf{p}: V \to \mathbb{R}^d$ of the even hyperbanana graph $H^+_{d,b} = (V, F)$, the rigidity matrix $M_F(\mathbf{p}) \in \mathbb{R}^{|F| \times d|V|}$ satisfies
$$\operatorname{nullity}\bigl(M_F(\mathbf{p})\bigr) = \binom{d+1}{2} + \binom{b}{2},$$
equivalently $\operatorname{rank}\bigl(M_F(\mathbf{p})\bigr) = d|V| - \binom{d+1}{2} - \binom{b}{2} = |F| - \binom{b}{2}$.

---

## Preliminaries and Notation

Write $V = V_1 \sqcup U \sqcup V_2$ with $|V_1| = |V_2| = d = 2b$ and $|U| = b$, so $|V| = 5b$. The edge set is
$$F = E\bigl(B_{d,b}(1)\bigr) \cup E\bigl(B_{d,b}(2)\bigr) \cup E^+,$$
where each banana bunch $B_{d,b}(s)$ ($s \in \{1, 2\}$) has vertex set $V_s \cup U$ and edge set $E(K_{V_s}) \cup E(K_{V_s, U})$ (no edges inside $U$), and $E^+ = \bigl\{\{x_k, y_k\} : 1 \le k \le b\bigr\}$ is a matching of size $b = d/2$ with distinct endpoints $x_1, \dots, x_b \in V_1$ and distinct endpoints $y_1, \dots, y_b \in V_2$. Counting edges gives
$$|F| = 2\binom{d}{2} + 2db + b = d(d-1) + d^2 + \frac{d}{2} = 2d^2 - \frac{d}{2} = d|V| - \binom{d+1}{2}.$$

For any graph $G = (V_G, E_G)$ and embedding $\mathbf{p}: V_G \to \mathbb{R}^d$, the rigidity matrix $M_G(\mathbf{p})$ has one row $R_{uv}$ per edge $\{u, v\} \in E_G$ with entry $\mathbf{p}_u - \mathbf{p}_v$ in the $d$-coordinate block of $u$, entry $\mathbf{p}_v - \mathbf{p}_u$ in the $d$-coordinate block of $v$, and zeros elsewhere. Thus $\mathbf{v} = (\mathbf{v}(z))_{z \in V_G} \in (\mathbb{R}^d)^{|V_G|}$ lies in $\ker M_G(\mathbf{p})$ if and only if
$$\langle \mathbf{p}_u - \mathbf{p}_v,\; \mathbf{v}(u) - \mathbf{v}(v) \rangle = 0 \qquad \text{for all } \{u, v\} \in E_G.$$

Let $\mathfrak{so}(d) = \{A \in \mathbb{R}^{d \times d} : A^T = -A\}$ (dimension $\binom{d}{2}$) and $\mathfrak{se}(d) = \mathfrak{so}(d) \times \mathbb{R}^d$ (dimension $\binom{d}{2} + d = \binom{d+1}{2}$). Each $(A, \mathbf{t}) \in \mathfrak{se}(d)$ induces a trivial infinitesimal rigid motion $T(\mathbf{x}) = A\mathbf{x} + \mathbf{t}$.

---

## Lemma 1 (Infinitesimal Motions of $K_d$ in $\mathbb{R}^d$)

Let $d \ge 2$ and let $\mathbf{p}_1, \dots, \mathbf{p}_d \in \mathbb{R}^d$ be affinely independent. Then the map
$$\Phi: \mathfrak{se}(d) \to \ker M_{K_d}(\mathbf{p}), \qquad \Phi(A, \mathbf{t}) = (A\mathbf{p}_i + \mathbf{t})_{i=1}^d,$$
is a linear isomorphism. In particular, $\dim \ker M_{K_d}(\mathbf{p}) = \binom{d+1}{2}$.

**Proof.**
1. *Well-defined:* For any $i < j$ and $(A, \mathbf{t}) \in \mathfrak{se}(d)$, skew-symmetry of $A$ gives
   $$\langle \mathbf{p}_i - \mathbf{p}_j,\; (A\mathbf{p}_i + \mathbf{t}) - (A\mathbf{p}_j + \mathbf{t}) \rangle = \langle \mathbf{p}_i - \mathbf{p}_j,\; A(\mathbf{p}_i - \mathbf{p}_j) \rangle = 0,$$
   so $\Phi(A, \mathbf{t}) \in \ker M_{K_d}(\mathbf{p})$.
2. *Injective:* Suppose $A\mathbf{p}_i + \mathbf{t} = \mathbf{0}$ for all $i = 1, \dots, d$. Then $A(\mathbf{p}_i - \mathbf{p}_1) = \mathbf{0}$ for all $2 \le i \le d$, so $A$ vanishes on $W = \operatorname{span}\{\mathbf{p}_i - \mathbf{p}_1 : 2 \le i \le d\}$. By affine independence, $\dim W = d - 1$, so $\dim W^\perp = 1$. Pick a nonzero $\mathbf{n} \in W^\perp$. For every $\mathbf{w} \in W$, $\langle \mathbf{w}, A\mathbf{n} \rangle = -\langle A\mathbf{w}, \mathbf{n} \rangle = 0$, so $A\mathbf{n} \in W^\perp = \operatorname{span}(\mathbf{n})$. Since $\langle \mathbf{n}, A\mathbf{n} \rangle = 0$ and $\mathbf{n} \ne \mathbf{0}$, we get $A\mathbf{n} = \mathbf{0}$. Thus $A = 0$, and hence $\mathbf{t} = -A\mathbf{p}_1 = \mathbf{0}$.
3. *Surjective:* We show the $\binom{d}{2}$ rows of $M_{K_d}(\mathbf{p})$ are linearly independent. Suppose $\sum_{1 \le i < j \le d} \omega_{ij} R_{ij} = \mathbf{0}$, and extend symmetrically by setting $\omega_{ji} = \omega_{ij}$ for $i < j$. Reading the $d$-coordinate block of any vertex $i \in \{1, \dots, d\}$ gives
   $$\sum_{j \ne i} \omega_{ij}(\mathbf{p}_i - \mathbf{p}_j) = \mathbf{0}.$$
   By affine independence of $\mathbf{p}_1, \dots, \mathbf{p}_d$, the $d - 1$ vectors $\{\mathbf{p}_i - \mathbf{p}_j : j \ne i\}$ are linearly independent, so $\omega_{ij} = 0$ for all $j \ne i$. Therefore $\operatorname{rank} M_{K_d}(\mathbf{p}) = \binom{d}{2}$, whence
   $$\dim \ker M_{K_d}(\mathbf{p}) = d^2 - \binom{d}{2} = \binom{d+1}{2} = \dim \mathfrak{se}(d) = \dim \operatorname{im}\Phi.$$
   Hence $\Phi$ is an isomorphism. $\square$

---

## Lemma 2 (Infinitesimal Motions of a Banana Bunch $B_{d,b}$)

Let $s \in \{1, 2\}$ and suppose $\mathbf{p}: V_s \cup U \to \mathbb{R}^d$ satisfies: (i) $\mathbf{p}_{V_s}$ is affinely independent, and (ii) $\mathbf{p}_u \notin \operatorname{aff}(\mathbf{p}_{V_s})$ for every $u \in U$. Then the map
$$\Phi_s: \mathfrak{se}(d) \to \ker M_{B_{d,b}(s)}(\mathbf{p}), \qquad \Phi_s(A, \mathbf{t}) = (A\mathbf{p}_z + \mathbf{t})_{z \in V_s \cup U},$$
is a linear isomorphism.

**Proof.** Every $(A, \mathbf{t}) \in \mathfrak{se}(d)$ lies in $\ker M_{B_{d,b}(s)}(\mathbf{p})$, and $\Phi_s$ is injective because its restriction to $V_s$ is already injective by Lemma 1. Conversely, let $\mathbf{v} \in \ker M_{B_{d,b}(s)}(\mathbf{p})$. Since $K_{V_s} \subseteq B_{d,b}(s)$, Lemma 1 yields a unique $(A, \mathbf{t}) \in \mathfrak{se}(d)$ with $\mathbf{v}|_{V_s} = \Phi_s(A, \mathbf{t})|_{V_s}$. Let $\tilde{\mathbf{v}} = \mathbf{v} - \Phi_s(A, \mathbf{t}) \in \ker M_{B_{d,b}(s)}(\mathbf{p})$, so $\tilde{\mathbf{v}}(v) = \mathbf{0}$ for all $v \in V_s$. For any $u \in U$, the edges $\{u, v\}$ ($v \in V_s$) imply
$$\langle \mathbf{p}_u - \mathbf{p}_v,\; \tilde{\mathbf{v}}(u) \rangle = 0 \qquad \text{for all } v \in V_s.$$
We claim the $d$ vectors $\{\mathbf{p}_u - \mathbf{p}_v : v \in V_s\}$ span $\mathbb{R}^d$: if $\sum_{v \in V_s} \lambda_v (\mathbf{p}_u - \mathbf{p}_v) = \mathbf{0}$, then letting $\Lambda = \sum_{v \in V_s} \lambda_v$, we cannot have $\Lambda \ne 0$ (else $\mathbf{p}_u = \sum_{v \in V_s} (\lambda_v/\Lambda)\mathbf{p}_v \in \operatorname{aff}(\mathbf{p}_{V_s})$, contradicting (ii)), so $\Lambda = 0$ and $\sum_{v \in V_s} \lambda_v \mathbf{p}_v = \mathbf{0}$, which forces all $\lambda_v = 0$ by (i). Hence these $d$ vectors form a basis of $\mathbb{R}^d$, so $\tilde{\mathbf{v}}(u) = \mathbf{0}$ for all $u \in U$. Thus $\mathbf{v} = \Phi_s(A, \mathbf{t})$. $\square$

---

## Proof of the Theorem

Recall that a generic embedding minimizes $\operatorname{nullity}(M_F(\mathbf{p}))$ (equivalently maximizes $\operatorname{rank}(M_F(\mathbf{p}))$) over all $\mathbf{p} \in (\mathbb{R}^d)^{5b}$. We prove matching lower and upper bounds on this minimum nullity.

### Step 1: Lower Bound $\operatorname{nullity}(M_F(\mathbf{p})) \ge \binom{d+1}{2} + \binom{b}{2}$ for All $\mathbf{p} \in (\mathbb{R}^d)^{5b}$

Enumerate $U = \{u_0, u_1, \dots, u_{b-1}\}$, and let $\mathcal{O} \subseteq (\mathbb{R}^d)^{5b}$ be the set of embeddings $\mathbf{p}$ such that both $\mathbf{p}_{V_1}$ ($d$ points in $\mathbb{R}^d$) and $\mathbf{p}_U$ ($b$ points in $\mathbb{R}^d$, with $b < d$) are affinely independent. Then $\mathcal{O}$ is dense in $(\mathbb{R}^d)^{5b}$ (it is the complement of the zero locus of a product of two nonzero polynomials: the sum of squared $(d-1)\times(d-1)$ minors of $[\mathbf{p}_{v_2}-\mathbf{p}_{v_1},\dots,\mathbf{p}_{v_d}-\mathbf{p}_{v_1}]$ is nonzero on $\mathbf{p}_{v_1}=\mathbf{0},\,\mathbf{p}_{v_j}=\mathbf{e}_{j-1}$, and the sum of squared $(b-1)\times(b-1)$ minors of $[\mathbf{p}_{u_1}-\mathbf{p}_{u_0},\dots,\mathbf{p}_{u_{b-1}}-\mathbf{p}_{u_0}]$ is nonzero on $\mathbf{p}_{u_0}=\mathbf{0},\,\mathbf{p}_{u_j}=\mathbf{e}_j$).

Fix $\mathbf{p} \in \mathcal{O}$ and let $W = \operatorname{span}\{\mathbf{p}_{u_j} - \mathbf{p}_{u_0} : 1 \le j \le b - 1\} \subseteq \mathbb{R}^d$. Since $\mathbf{p}_U$ is affinely independent, $\dim W = b - 1$ and $\dim W^\perp = d - (b - 1) = b + 1$. Let
$$\mathfrak{so}_W(d) = \{A \in \mathfrak{so}(d) : A\mathbf{w} = \mathbf{0} \text{ for all } \mathbf{w} \in W\}.$$
For any $A \in \mathfrak{so}_W(d)$, $\mathbf{w} \in W$, and $\mathbf{y} \in W^\perp$, we have $\langle \mathbf{w}, A\mathbf{y} \rangle = -\langle A\mathbf{w}, \mathbf{y} \rangle = 0$, so $A(W^\perp) \subseteq W^\perp$. Hence restriction $A \mapsto A|_{W^\perp}$ is a linear isomorphism $\mathfrak{so}_W(d) \cong \mathfrak{so}(W^\perp) \cong \mathfrak{so}(b + 1)$, so $\dim \mathfrak{so}_W(d) = \binom{b+1}{2}$.

For each $A \in \mathfrak{so}_W(d)$, define $\Psi(A) \in (\mathbb{R}^d)^{5b}$ by
$$\Psi(A)(z) = \begin{cases} \mathbf{0} & \text{if } z \in V_1 \cup U, \\ A(\mathbf{p}_z - \mathbf{p}_{u_0}) & \text{if } z \in V_2. \end{cases}$$
Note that $A(\mathbf{p}_u - \mathbf{p}_{u_0}) = \mathbf{0}$ for every $u \in U$ (since $\mathbf{p}_u - \mathbf{p}_{u_0} \in W$), so $\Psi(A)$ preserves every edge of $B_{d,b}(1)$ (trivially) and every edge of $B_{d,b}(2)$ (since it agrees on $V_2 \cup U$ with the rigid motion $\mathbf{x} \mapsto A(\mathbf{x} - \mathbf{p}_{u_0})$).

For $\Psi(A)$ to lie in $\ker M_F(\mathbf{p})$, it must satisfy the $b$ homogeneous linear equations corresponding to $E^+ = \{\{x_k, y_k\} : 1 \le k \le b\}$:
$$L_k(A) := \langle \mathbf{p}_{y_k} - \mathbf{p}_{x_k},\; A(\mathbf{p}_{y_k} - \mathbf{p}_{u_0}) \rangle = 0 \qquad (k = 1, \dots, b).$$
By rank-nullity on the linear map $A \mapsto (L_1(A), \dots, L_b(A))$ from $\mathfrak{so}_W(d)$ to $\mathbb{R}^b$, the solution subspace $\mathcal{S}(\mathbf{p}) = \{A \in \mathfrak{so}_W(d) : L_1(A) = \dots = L_b(A) = 0\}$ satisfies
$$\dim \mathcal{S}(\mathbf{p}) \ge \binom{b+1}{2} - b = \frac{b(b+1)}{2} - b = \binom{b}{2}.$$

Now consider the linear map
$$\Xi: \mathfrak{se}(d) \times \mathcal{S}(\mathbf{p}) \to \ker M_F(\mathbf{p}), \qquad \Xi(T, A) = T + \Psi(A),$$
where $T(z) = B\mathbf{p}_z + \mathbf{t}$ is the trivial rigid motion associated to $T = (B, \mathbf{t}) \in \mathfrak{se}(d)$. If $\Xi(T, A) = \mathbf{0}$, then restricting to $V_1$ gives $T|_{V_1} = \mathbf{0}$, so $T = 0$ by Lemma 1 (since $\mathbf{p}_{V_1}$ is affinely independent); then $\Psi(A) = \mathbf{0}$, so $A(\mathbf{p}_z - \mathbf{p}_{u_0}) = \mathbf{0}$ for all $z \in V_2$. Restricting to the dense open subset $\mathcal{O}' \subseteq \mathcal{O}$ where $\mathbf{p}_{V_2}$ is also affinely independent (again imposing the nonzero sum of squared $(d-1)\times(d-1)$ minors on $V_2$), Lemma 1 applied to $V_2$ forces $A = 0$ as well. (Explicitly, if $A(\mathbf{p}_z - \mathbf{p}_{u_0}) = \mathbf{0}$ for all $z \in V_2$, then the rigid motion $\mathbf{x} \mapsto A\mathbf{x} - A\mathbf{p}_{u_0}$ vanishes on the affinely independent set $V_2$, so $A = 0$.) Thus $\Xi$ is injective on $\mathcal{O}'$, giving
$$\operatorname{nullity}\bigl(M_F(\mathbf{p})\bigr) \ge \binom{d+1}{2} + \binom{b}{2} \iff \operatorname{rank}\bigl(M_F(\mathbf{p})\bigr) \le r := d|V| - \binom{d+1}{2} - \binom{b}{2}$$
for all $\mathbf{p} \in \mathcal{O}'$. Since $\{\mathbf{p} : \operatorname{rank} M_F(\mathbf{p}) \le r\}$ is closed in $(\mathbb{R}^d)^{5b}$ (defined by the vanishing of all $(r+1)\times(r+1)$ minors, which are polynomials in $\mathbf{p}$) and $\mathcal{O}'$ is dense, the same inequality holds for **every** $\mathbf{p} \in (\mathbb{R}^d)^{5b}$.

*(Note: this also immediately shows the minimum nullity is attained on a nonempty Zariski-open set of embeddings once we exhibit a single embedding achieving equality.)*

### Step 2: Matching Upper Bound via an Explicit $\{0, 1, 2\}$-Coordinate Embedding $\mathbf{p}^*$

Let $\mathbf{e}_1, \dots, \mathbf{e}_{2b}$ denote the standard basis of $\mathbb{R}^{2b}$ ($d = 2b$). Label the vertices of $V_1$ as $\{x_1, \dots, x_b, z_1, \dots, z_b\}$ and the vertices of $V_2$ as $\{y_1, \dots, y_b, w_1, \dots, w_b\}$ so that $E^+ = \{\{x_k, y_k\} : 1 \le k \le b\}$. (Since $E^+$ is a matching of $b$ edges connecting distinct vertices of $V_1$ and $V_2$, such a labeling always exists.) Define $\mathbf{p}^*: V \to \mathbb{R}^{2b}$ by:
- **Banana vertices $U = \{u_0, u_1, \dots, u_{b-1}\}$:**
  $$\mathbf{p}^*_{u_0} = \mathbf{0}, \qquad \mathbf{p}^*_{u_j} = \mathbf{e}_j \quad (1 \le j \le b - 1).$$
- **First clique $V_1 = \{x_1, \dots, x_b, z_1, \dots, z_b\}$:**
  $$\mathbf{p}^*_{x_k} = \mathbf{e}_b + \mathbf{e}_k \quad (1 \le k \le b - 1), \qquad \mathbf{p}^*_{x_b} = \mathbf{e}_b, \qquad \mathbf{p}^*_{z_j} = \mathbf{e}_{b+j} \quad (1 \le j \le b).$$
- **Second clique $V_2 = \{y_1, \dots, y_b, w_1, \dots, w_b\}$:**
  $$\mathbf{p}^*_{y_k} = 2\mathbf{e}_{b+k} \quad (1 \le k \le b), \qquad \mathbf{p}^*_{w_j} = 2\mathbf{e}_b + 2\mathbf{e}_j \quad (1 \le j \le b - 1), \qquad \mathbf{p}^*_{w_b} = 2\mathbf{e}_b.$$

We verify all hypotheses of Lemmas 1 and 2 (and distinctness of all $5b$ points):
1. *Distinctness and $\mathbf{p}^*_u \notin \operatorname{aff}(\mathbf{p}^*_{V_s})$:* Consider the linear functional $\sigma(\mathbf{x}) = \sum_{r=b}^{2b} x_r$. Every point of $U$ satisfies $\sigma = 0$, every point of $V_1$ satisfies $\sigma = 1$, and every point of $V_2$ satisfies $\sigma = 2$. Hence $U, V_1, V_2$ are mapped to three disjoint parallel hyperplanes, and every affine combination of points in $V_s$ ($s \in \{1, 2\}$) has $\sigma = s \ne 0$, so $\mathbf{p}^*_u \notin \operatorname{aff}(\mathbf{p}^*_{V_s})$ for all $u \in U$ and $s \in \{1, 2\}$.
2. *Affine independence of $U$:* The vectors $\mathbf{p}^*_{u_j} - \mathbf{p}^*_{u_0} = \mathbf{e}_j$ ($1 \le j \le b - 1$) are distinct standard basis vectors, hence linearly independent.
3. *Affine independence of $V_1$:* Arranging the $2b$ vectors $(\mathbf{p}^*_{x_1}, \dots, \mathbf{p}^*_{x_{b-1}}, \mathbf{p}^*_{x_b}, \mathbf{p}^*_{z_1}, \dots, \mathbf{p}^*_{z_b})$ as columns of a $2b \times 2b$ matrix yields a lower-triangular matrix with all diagonal entries equal to $1$ (determinant $1$). Hence they are linearly independent, and a fortiori affinely independent and pairwise distinct.
4. *Affine independence of $V_2$:* Subtracting $\mathbf{p}^*_{w_b} = 2\mathbf{e}_b$ from the remaining $2b - 1$ points yields
   $$2\mathbf{e}_1, \dots, 2\mathbf{e}_{b-1},\; 2\mathbf{e}_{b+1} - 2\mathbf{e}_b, \dots, 2\mathbf{e}_{2b} - 2\mathbf{e}_b.$$
   These $2b - 1$ vectors are linearly independent because each index $r \in \{1, \dots, b-1, b+1, \dots, 2b\}$ appears as a nonzero coordinate in exactly one vector. Hence $V_2$ is affinely independent and pairwise distinct.

Now compute $\ker M_F(\mathbf{p}^*)$ directly. Let $\mathbf{v} \in \ker M_F(\mathbf{p}^*)$. Restricting $\mathbf{v}$ to $B_{d,b}(1)$ and $B_{d,b}(2)$ and applying Lemma 2 yields unique rigid motions $T_1, T_2 \in \mathfrak{se}(d)$ such that $\mathbf{v}|_{B_1} = T_1|_{B_1}$ and $\mathbf{v}|_{B_2} = T_2|_{B_2}$. Set $\tilde{\mathbf{v}} = \mathbf{v} - T_1 \in \ker M_F(\mathbf{p}^*)$ and write $T = T_2 - T_1 \in \mathfrak{se}(d)$ as $T(\mathbf{x}) = A\mathbf{x} + \mathbf{t}$ with $A \in \mathfrak{so}(2b)$ and $\mathbf{t} \in \mathbb{R}^{2b}$. Then $\tilde{\mathbf{v}}|_{V_1 \cup U} = \mathbf{0}$ and $\tilde{\mathbf{v}}(z) = A\mathbf{p}^*_z + \mathbf{t}$ for all $z \in V_2$.

Since $T_1$ and $T_2$ agree with $\mathbf{v}$ on $U \subseteq B_{d,b}(1) \cap B_{d,b}(2)$, we have $T(\mathbf{p}^*_u) = T_2(\mathbf{p}^*_u) - T_1(\mathbf{p}^*_u) = \mathbf{v}(u) - \mathbf{v}(u) = \mathbf{0}$ for all $u \in U$.

- Since $T(\mathbf{p}^*_{u_0}) = T(\mathbf{0}) = \mathbf{0}$, we have $\mathbf{t} = \mathbf{0}$.
- Since $T(\mathbf{p}^*_{u_j}) = A\mathbf{e}_j = \mathbf{0}$ for all $1 \le j \le b - 1$, columns $1, \dots, b - 1$ of $A$ vanish. By skew-symmetry ($A^T = -A$), rows $1, \dots, b - 1$ of $A$ also vanish:
  $$A_{r, s} = 0 \qquad \text{whenever } r \le b - 1 \text{ or } s \le b - 1.$$
- For each edge $\{x_k, y_k\} \in E^+$ ($k = 1, \dots, b$), the rigidity equation $\langle \mathbf{p}^*_{y_k} - \mathbf{p}^*_{x_k}, \tilde{\mathbf{v}}(y_k) - \tilde{\mathbf{v}}(x_k) \rangle = 0$ becomes
  $$0 = \langle \mathbf{p}^*_{y_k} - \mathbf{p}^*_{x_k},\; A\mathbf{p}^*_{y_k} \rangle = -\langle \mathbf{p}^*_{x_k},\; A\mathbf{p}^*_{y_k} \rangle,$$
  using $\langle \mathbf{p}^*_{y_k}, A\mathbf{p}^*_{y_k} \rangle = 0$ by skew-symmetry of $A$. Since $A$ vanishes in rows $1, \dots, b - 1$, the possible $\mathbf{e}_k$ component of $\mathbf{p}^*_{x_k}$ (for $k \le b - 1$) contributes $0$; only the $\mathbf{e}_b$ component survives. Substituting $\mathbf{p}^*_{y_k} = 2\mathbf{e}_{b+k}$ yields
  $$0 = -\langle \mathbf{e}_b,\; A(2\mathbf{e}_{b+k}) \rangle = -2\,A_{b, b+k} \qquad \text{for all } k = 1, \dots, b.$$
  Thus $A_{b, b+k} = 0$, and by skew-symmetry $A_{b+k, b} = 0$, for all $1 \le k \le b$ (and $A_{b, b} = 0$ by skew-symmetry).

Consequently, $A_{r, s} = 0$ whenever $r \le b$ or $s \le b$; the matrix $A$ is supported solely on the trailing $b \times b$ skew-symmetric block $(A_{b+i, b+j})_{1 \le i, j \le b} \in \mathfrak{so}(b)$. Therefore the map $(T_1, A) \mapsto T_1 + \Psi(A)$ restricts to a linear isomorphism $\mathfrak{se}(2b) \times \mathfrak{so}(b) \xrightarrow{\;\sim\;} \ker M_F(\mathbf{p}^*)$, so
$$\operatorname{nullity}\bigl(M_F(\mathbf{p}^*)\bigr) = \dim \mathfrak{se}(2b) + \dim \mathfrak{so}(b) = \binom{2b+1}{2} + \binom{b}{2} = \binom{d+1}{2} + \binom{b}{2}.$$

Combining Steps 1 and 2, for any generic embedding $\mathbf{p}$ of $H^+_{d,b}$ in $\mathbb{R}^d$ ($d = 2b, b \ge 2$):
$$\binom{d+1}{2} + \binom{b}{2} \le \operatorname{nullity}\bigl(M_F(\mathbf{p})\bigr) \le \operatorname{nullity}\bigl(M_F(\mathbf{p}^*)\bigr) = \binom{d+1}{2} + \binom{b}{2},$$
hence $\operatorname{nullity}\bigl(M_F(\mathbf{p})\bigr) = \binom{d+1}{2} + \binom{b}{2}$. $\blacksquare$

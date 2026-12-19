# Counterexample to Uniqueness of Sum Negativity Among Wigner-Negativity Magic Monotones (`arXiv:1307.7171` / *NJP* 2014)

## 1. Setup and Problem Statement

Let $d$ be an odd prime, let $\omega := e^{2\pi i / d}$, and write $2^{-1} := (d+1)/2 \in \mathbb{F}_d$. On $(\mathbb{C}^d)^{\otimes n}$, define single-qudit shift and clock operators $X|x\rangle = |x + 1 \bmod d\rangle$, $Z|x\rangle = \omega^x |x\rangle$, the Weyl–Heisenberg displacement operators
$$D(q, p) := \omega^{2^{-1} q \cdot p} X^q Z^p \qquad (q, p \in \mathbb{F}_d^n),$$
the symplectic form $[u, u'] := q \cdot p' - p \cdot q' \in \mathbb{F}_d$ for $u = (q, p), u' = (q', p') \in \mathbb{F}_d^{2n}$, the Gross phase-point operators
$$A(0) := \frac{1}{d^n} \sum_{u \in \mathbb{F}_d^{2n}} D(u), \qquad A(u) := D(u) A(0) D(u)^\dagger,$$
and the discrete Wigner function $W_\rho(u) := \frac{1}{d^n} \mathrm{Tr}(A(u)\rho)$ of any $n$-qudit density operator $\rho$.

We verify the standard identities (and check them exactly over $\mathbb{Z}[\omega]$ for $n = 2, d = 3$ in [`verify.py`](verify.py)):
- $D(u) D(u') = \omega^{2^{-1}[u', u]} D(u + u')$ and $D(u) D(u') = \omega^{[u', u]} D(u') D(u)$ (since $Z^p X^{q'} = \omega^{p \cdot q'} X^{q'} Z^p$).
- $A(0)|x\rangle = |-x \bmod d\rangle$, so each $A(u)$ is a Hermitian unitary involution ($A(u)^\dagger = A(u)$, $A(u)^2 = I_{d^n}$, $\|A(u)\|_\infty = 1$) with $\mathrm{Tr}(A(u)) = 1$, $\mathrm{Tr}(A(u) A(v)) = d^n \delta_{u, v}$, $\sum_{u \in \mathbb{F}_d^{2n}} A(u) = d^n I_{d^n}$, and $\rho = \sum_{u \in \mathbb{F}_d^{2n}} W_\rho(u) A(u)$.
- Let $\mathrm{STAB}_n$ denote the finite set of pure $n$-qudit stabilizer states. For every $\sigma \in \mathrm{STAB}_n$, $W_\sigma(u) = d^{-n} \mathbf{1}_{u \in \mathcal{L}}$ for a unique affine Lagrangian subspace $\mathcal{L} = u_0 + L \subseteq \mathbb{F}_d^{2n}$ ($\dim_{\mathbb{F}_d} L = n$, $[L, L] = 0$), and conversely every affine Lagrangian $\mathcal{L} = u_0 + L$ corresponds to the pure stabilizer state $\sigma_{\mathcal{L}} := \frac{1}{d^n} \sum_{a \in L} \omega^{[a, u_0]} D(a) \in \mathrm{STAB}_n$ with $W_{\sigma_{\mathcal{L}}} = d^{-n} \mathbf{1}_{\mathcal{L}}$. *(Proof: $\mathrm{Tr}(A(u) D(a)) = \mathrm{Tr}(A(0) D(-u) D(a) D(u)) = \omega^{[u, a]} \mathrm{Tr}(A(0) D(a)) = \omega^{[u, a]}$, so $W_{\sigma_{\mathcal{L}}}(u) = d^{-2n} \sum_{a \in L} \omega^{[u - u_0, a]} = d^{-n} \mathbf{1}_{u \in u_0 + L}$; also $\sigma_{\mathcal{L}}$ is Hermitian since $D(a)^\dagger = D(-a)$, trace $1$, and $\sigma_{\mathcal{L}}^2 = \sigma_{\mathcal{L}}$ since $[L, L] = 0$.)*

In *The resource theory of stabilizer quantum computation* (`arXiv:1307.7171` / *New J. Phys.* **16**, 013009, 2014, §4.2), Veitch, Mousavian, Gottesman, and Emerson prove that any magic monotone determined solely by the negative entries of $W_\rho$ and invariant under *arbitrary* permutations of $\mathbb{F}_d^{2n}$ is a function of sum negativity $\mathrm{sn}(\rho) := \sum_{u : W_\rho(u) < 0} |W_\rho(u)|$ alone, and ask:

> *"It remains an interesting open problem to either prove uniqueness without this assumption or else give a counterexample in the form of a magic monotone that is determined by just the negative entries of the Wigner representation and does depend on their position."*

---

## 2. The Counterexample Monotone: Lagrangian Negativity Cover $\mathcal{M}_{\mathrm{Lagr}}$

For any $n$-qudit state $\rho$ (with odd prime $d$), set $W^-_\rho(u) := \max(0, -W_\rho(u)) \ge 0$, and define
$$\mathcal{M}_{\mathrm{Lagr}}(\rho) := \min \Bigl\{ \sum_{\mathcal{L} \in \mathfrak{L}_n} \lambda_{\mathcal{L}} \;:\; W^-_\rho(u) \le \sum_{\mathcal{L} \in \mathfrak{L}_n} \frac{\lambda_{\mathcal{L}}}{d^n} \mathbf{1}_{u \in \mathcal{L}} \;\;\forall u \in \mathbb{F}_d^{2n}, \quad \lambda_{\mathcal{L}} \ge 0 \Bigr\},$$
where $\mathfrak{L}_n$ is the finite set of all affine Lagrangian subspaces of $\mathbb{F}_d^{2n}$. Equivalently, since $\mathrm{conv}(\mathrm{STAB}_n)$ is the convex hull of $\{W_{\sigma_{\mathcal{L}}} = d^{-n} \mathbf{1}_{\mathcal{L}} : \mathcal{L} \in \mathfrak{L}_n\}$,
$$\mathcal{M}_{\mathrm{Lagr}}(\rho) = \min \Bigl\{ \sum_i \lambda_i \;:\; W^-_\rho(u) \le \sum_i \lambda_i W_{\sigma_i}(u) \;\;\forall u \in \mathbb{F}_d^{2n}, \quad \lambda_i \ge 0,\;\; \sigma_i \in \mathrm{STAB}_n \Bigr\}.$$
*(Existence of the minimum: $\mathfrak{L}_n$ is finite, every $u \in \mathbb{F}_d^{2n}$ lies in some $\mathcal{L} \in \mathfrak{L}_n$ so the feasible polyhedron is nonempty, and the objective $\sum \lambda_{\mathcal{L}}$ is bounded below by $0$; moreover, summing the constraint over $u \in \mathbb{F}_d^{2n}$ gives $\sum \lambda_{\mathcal{L}} \ge \sum_u W^-_\rho(u) = \mathrm{sn}(\rho)$.)*

Note the obvious elementary helper properties for any $w, w', w_r : \mathbb{F}_d^{2n} \to \mathbb{R}_{\ge 0}$ (extending $\mathcal{M}_{\mathrm{Lagr}}(w)$ verbatim to any nonnegative vector $w$):
- **Pointwise monotonicity:** $0 \le w \le w' \implies \mathcal{M}_{\mathrm{Lagr}}(w) \le \mathcal{M}_{\mathrm{Lagr}}(w')$.
- **Positive homogeneity:** $\mathcal{M}_{\mathrm{Lagr}}(\alpha w) = \alpha \mathcal{M}_{\mathrm{Lagr}}(w)$ for all $\alpha \ge 0$.
- **Subadditivity:** $\mathcal{M}_{\mathrm{Lagr}}(\sum_r w_r) \le \sum_r \mathcal{M}_{\mathrm{Lagr}}(w_r)$.
- **Stabilizer-convexity bound:** If $w \le \sum_i \mu_i W_{\tau_i}$ with $\mu_i \ge 0$ and $\tau_i \in \mathrm{conv}(\mathrm{STAB}_n)$, then $\mathcal{M}_{\mathrm{Lagr}}(w) \le \sum_i \mu_i$ (expand each $\tau_i$ as a convex combination of pure stabilizer states in $\mathrm{STAB}_n$).
- **Continuity:** For each $u \in \mathbb{F}_d^{2n}$, pick any affine Lagrangian $\mathcal{L}_u \ni u$; then $\mathbf{1}_{\{u\}} \le d^n W_{\sigma_{\mathcal{L}_u}}$, so $\mathcal{M}_{\mathrm{Lagr}}(\delta) \le d^n \sum_u \delta(u)$ for any $\delta \ge 0$, hence $|\mathcal{M}_{\mathrm{Lagr}}(w) - \mathcal{M}_{\mathrm{Lagr}}(w')| \le d^n \|w - w'\|_1$.

---

## 3. Theorem 1: $\mathcal{M}_{\mathrm{Lagr}}$ Is a Strong, Faithful, Position-Dependent Magic Monotone

**Theorem 1.** *For every odd prime $d$ and all $n \ge 1$, $\mathcal{M}_{\mathrm{Lagr}}$ satisfies:*
1. *(Depends only on $W^-_\rho$)* $\mathcal{M}_{\mathrm{Lagr}}(\rho)$ is a function solely of the vector $W^-_\rho : \mathbb{F}_d^{2n} \to \mathbb{R}_{\ge 0}$.
2. *(Nonnegativity & faithfulness)* $\mathcal{M}_{\mathrm{Lagr}}(\rho) \ge \mathrm{sn}(\rho) \ge 0$, with $\mathcal{M}_{\mathrm{Lagr}}(\rho) = 0 \iff W^-_\rho \equiv 0$; in particular $\mathcal{M}_{\mathrm{Lagr}}(\sigma) = 0$ for every $\sigma \in \mathrm{conv}(\mathrm{STAB}_n)$.
3. *(Clifford invariance)* $\mathcal{M}_{\mathrm{Lagr}}(U \rho U^\dagger) = \mathcal{M}_{\mathrm{Lagr}}(\rho)$ for every Clifford unitary $U$.
4. *(Partial trace monotonicity)* $\mathcal{M}_{\mathrm{Lagr}}(\mathrm{Tr}_B(\rho)) \le \mathcal{M}_{\mathrm{Lagr}}(\rho)$ for every bipartite state $\rho_{AB}$.
5. *(Exact invariance under stabilizer ancillas)* $\mathcal{M}_{\mathrm{Lagr}}(\rho \otimes \sigma) = \mathcal{M}_{\mathrm{Lagr}}(\rho)$ for every $\sigma \in \mathrm{conv}(\mathrm{STAB}_m)$.
6. *(Strong monotonicity under Pauli measurements & classical feedforward)* For any projective measurement of an $n$-qudit Pauli observable with outcome projectors $\{\Pi_k\}_{k=0}^{d-1}$, outcome probabilities $p_k := \mathrm{Tr}(\Pi_k \rho)$, and post-measurement states $\rho_k := \Pi_k \rho \Pi_k / p_k$ (when $p_k > 0$),
   $$\sum_{k : p_k > 0} p_k \mathcal{M}_{\mathrm{Lagr}}(\rho_k) \le \mathcal{M}_{\mathrm{Lagr}}(\rho).$$
7. *(Convexity)* For any ensemble $\rho = \sum_r q_r \rho_r$ ($q_r \ge 0, \sum_r q_r = 1$), $\mathcal{M}_{\mathrm{Lagr}}(\rho) \le \sum_r q_r \mathcal{M}_{\mathrm{Lagr}}(\rho_r)$.
8. *(Strict position dependence — same negative multiset!)* For $d = 3, n = 2$ (two qutrits), there exist explicit strictly positive-definite density matrices $\rho_1, \rho_2 \succ 0$ whose Wigner functions share the **exact same multiset** of negative entries $\{-e, -e, -e\}$ (where $e = \frac{1}{1000}$) and equal sum negativity $\mathrm{sn}(\rho_1) = \mathrm{sn}(\rho_2) = 3e$, yet
   $$\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = 9e = \frac{9}{1000} \;\neq\; \frac{27}{2000} = \frac{27}{2} e = \mathcal{M}_{\mathrm{Lagr}}(\rho_2).$$

*Proof.*
**(1)** Immediate from the definition.

**(2)** Summing $W^-_\rho(u) \le \sum_{\mathcal{L}} \lambda_{\mathcal{L}} d^{-n} \mathbf{1}_{u \in \mathcal{L}}$ over all $u \in \mathbb{F}_d^{2n}$ yields $\mathrm{sn}(\rho) \le \sum_{\mathcal{L}} \lambda_{\mathcal{L}}$ (as $|\mathcal{L}| = d^n$), so $\mathcal{M}_{\mathrm{Lagr}}(\rho) \ge \mathrm{sn}(\rho) \ge 0$. If $W^-_\rho \equiv 0$, taking all $\lambda_{\mathcal{L}} = 0$ gives $\mathcal{M}_{\mathrm{Lagr}}(\rho) = 0$; conversely $\mathcal{M}_{\mathrm{Lagr}}(\rho) = 0 \implies \mathrm{sn}(\rho) = 0 \implies W^-_\rho \equiv 0$.

**(3)** By covariance of the discrete Wigner function (Gross 2006), every Clifford unitary $U$ induces an affine symplectomorphism $g_U : \mathbb{F}_d^{2n} \to \mathbb{F}_d^{2n}$ such that $W_{U \rho U^\dagger}(u) = W_\rho(g_U^{-1}(u))$, and $U \mathrm{STAB}_n U^\dagger = \mathrm{STAB}_n$. Thus $W^-_{U\rho U^\dagger} \le \sum \lambda_i W_{\sigma_i} \iff W^-_\rho \le \sum \lambda_i W_{U^\dagger \sigma_i U}$, giving equality.

**(4)** Let $\rho = \rho_{AB}$ on $n + m$ qudits, with optimal cover $W^-_\rho(u, v) \le \sum_i \lambda_i W_{\sigma_i}(u, v)$ ($\sigma_i \in \mathrm{STAB}_{n+m}$). Since $W_{\mathrm{Tr}_B(\rho)}(u) = \sum_{v \in \mathbb{F}_d^{2m}} W_\rho(u, v)$ and $t \mapsto \max(0, -t)$ is subadditive,
$$W^-_{\mathrm{Tr}_B(\rho)}(u) \le \sum_{v \in \mathbb{F}_d^{2m}} W^-_\rho(u, v) \le \sum_i \lambda_i \sum_{v \in \mathbb{F}_d^{2m}} W_{\sigma_i}(u, v) = \sum_i \lambda_i W_{\mathrm{Tr}_B(\sigma_i)}(u).$$
It remains to note that $\mathrm{Tr}_B(\sigma_i) \in \mathrm{conv}(\mathrm{STAB}_n)$: write $\sigma_i = d^{-(n+m)} \sum_{a \in L} \omega^{[a, u_0]} D(a)$ for an affine Lagrangian $\mathcal{L} = u_0 + L \subseteq \mathbb{F}_d^{2(n+m)}$. Since $\mathrm{Tr}_B(D_B(a_B)) = d^m \delta_{a_B, 0}$, setting $L_A := \{a_A \in \mathbb{F}_d^{2n} : (a_A, 0) \in L\}$ (an isotropic subspace of $\mathbb{F}_d^{2n}$ of dimension $t \le n$) and writing $u_0 = (u_{0,A}, u_{0,B})$ gives
$$\mathrm{Tr}_B(\sigma_i) = \frac{1}{d^n} \sum_{a_A \in L_A} \omega^{[a_A, u_{0,A}]} D_A(a_A).$$
Extend $L_A$ to any Lagrangian $K \subseteq \mathbb{F}_d^{2n}$ (note $L_A \subseteq K \subseteq L_A^\perp$). As $z$ ranges over a set $R$ of $d^{n - t}$ coset representatives of $L_A^\perp / K$, we have $\sum_{z \in R} \omega^{[a, z]} = d^{n-t}$ for $a \in L_A$ and $0$ for $a \in K \setminus L_A$ (since $a \in K \setminus L_A$ defines a nontrivial linear functional on $L_A^\perp / K$!). Hence
$$\mathrm{Tr}_B(\sigma_i) = \frac{1}{d^{n-t}} \sum_{z \in R} \Bigl(\frac{1}{d^n} \sum_{a \in K} \omega^{[a, u_{0,A} + z]} D_A(a)\Bigr) = \frac{1}{d^{n-t}} \sum_{z \in R} \sigma_{u_{0,A} + z + K} \in \mathrm{conv}(\mathrm{STAB}_n).$$
By the stabilizer-convexity bound, $\mathcal{M}_{\mathrm{Lagr}}(\mathrm{Tr}_B(\rho)) \le \sum_i \lambda_i = \mathcal{M}_{\mathrm{Lagr}}(\rho)$.

**(5)** For any $\sigma \in \mathrm{conv}(\mathrm{STAB}_m)$, since $W_\sigma \ge 0$, if $W^-_\rho \le \sum_i \lambda_i W_{\sigma_i}$ then $W^-_{\rho \otimes \sigma}(u, v) = W^-_\rho(u) W_\sigma(v) \le \sum_i \lambda_i W_{\sigma_i \otimes \sigma}(u, v)$ with $\sigma_i \otimes \sigma \in \mathrm{conv}(\mathrm{STAB}_{n+m})$, giving $\mathcal{M}_{\mathrm{Lagr}}(\rho \otimes \sigma) \le \mathcal{M}_{\mathrm{Lagr}}(\rho)$. Conversely, applying (4) yields $\mathcal{M}_{\mathrm{Lagr}}(\rho) = \mathcal{M}_{\mathrm{Lagr}}(\mathrm{Tr}_B(\rho \otimes \sigma)) \le \mathcal{M}_{\mathrm{Lagr}}(\rho \otimes \sigma)$.

**(6)** By Clifford invariance (3), since measuring $I$ is trivial and $\mathrm{Sp}(2n, \mathbb{F}_d)$ acts transitively on $\mathbb{F}_d^{2n} \setminus \{0\}$, assume without loss of generality that the measured observable is $Z_1$, so $\Pi_k = |k\rangle\langle k| \otimes I_{n-1}$ for $k \in \mathbb{F}_d$. On a single qudit, direct computation yields
$$D(q, p) A(0) D(q, p)^\dagger |x\rangle = X^q Z^p A(0) Z^{-p} X^{-q}|x\rangle = \omega^{2 p (q - x)} |2q - x\rangle,$$
so $\langle k | A(q, p) | k \rangle = \delta_{q, k}$ (since $2k - 2q \equiv 0 \pmod d \iff q = k$ for odd prime $d$). Moreover, $\frac{1}{d} \sum_{p' \in \mathbb{F}_d} A(k, p')|x\rangle = \delta_{x, k}|k\rangle = |k\rangle\langle k|\,|x\rangle$. Hence $\Pi_k A(q, p; u') \Pi_k = \frac{1}{d} \delta_{q, k} \sum_{p' \in \mathbb{F}_d} A(k, p'; u')$, and therefore for any $n$-qudit Hermitian operator $\tau$,
$$W_{\Pi_k \tau \Pi_k}(q, p; u') = \frac{1}{d} \delta_{q, k} \sum_{p' \in \mathbb{F}_d} W_\tau(k, p'; u').$$
Because every coefficient in this linear map is nonnegative, taking an optimal cover $W^-_\rho \le \sum_i \lambda_i W_{\sigma_i}$ ($\sigma_i \in \mathrm{STAB}_n$) and applying subadditivity of $t \mapsto \max(0, -t)$ gives
$$p_k W^-_{\rho_k}(u) = \bigl(W_{\Pi_k \rho \Pi_k}(u)\bigr)^- \le \sum_i \lambda_i W_{\Pi_k \sigma_i \Pi_k}(u) = \sum_{i : p_{k|i} > 0} (\lambda_i p_{k|i}) W_{\sigma_{i,k}}(u),$$
where $p_{k|i} := \mathrm{Tr}(\Pi_k \sigma_i) \ge 0$ and $\sigma_{i,k} := \Pi_k \sigma_i \Pi_k / p_{k|i}$ (for $p_{k|i} > 0$). By the stabilizer-Gottesman–Knill update rule, each $\sigma_{i,k}$ is a pure stabilizer state in $\mathrm{STAB}_n$ (if $Z_1$ commutes with the stabilizer group $L_i$ of $\sigma_i$, then $\Pi_k \sigma_i \Pi_k$ is either $0$ or $\sigma_i$; otherwise $Z_1$ replaces one non-commuting generator of $L_i$, yielding a stabilizer state with eigenvalue $\omega^k$ under $Z_1$). Therefore, by positive homogeneity, $p_k \mathcal{M}_{\mathrm{Lagr}}(\rho_k) \le \sum_i \lambda_i p_{k|i}$ for each $k$ with $p_k > 0$. Summing over $k$ and using $\sum_{k=0}^{d-1} p_{k|i} = \mathrm{Tr}(\sigma_i) = 1$ gives
$$\sum_{k : p_k > 0} p_k \mathcal{M}_{\mathrm{Lagr}}(\rho_k) \le \sum_i \lambda_i \sum_{k=0}^{d-1} p_{k|i} = \sum_i \lambda_i = \mathcal{M}_{\mathrm{Lagr}}(\rho).$$

**(7)** Since $W^-_{\sum_r q_r \rho_r} \le \sum_r q_r W^-_{\rho_r}$, pointwise monotonicity, subadditivity, and positive homogeneity give $\mathcal{M}_{\mathrm{Lagr}}(\sum_r q_r \rho_r) \le \sum_r q_r \mathcal{M}_{\mathrm{Lagr}}(\rho_r)$. *(Note: Combining (3)–(7), every stabilizer operation — including adaptive sequences with classical feedforward and mixing — cannot increase $\mathcal{M}_{\mathrm{Lagr}}$, even on average over measurement outcomes.)*

**(8)** Take $d = 3$ and $n = 2$ ($d^n = 9$, $d^{2n} = 81$). Set $e := \frac{1}{1000}$ and $c := \frac{1 + 3e}{78} = \frac{1003}{78000}$. Define two 3-element subsets of $\mathbb{F}_3^4$ (coordinates $(q_1, p_1, q_2, p_2)$):
$$S_1 := \bigl\{(0,0,0,0),\; (1,0,0,0),\; (0,0,1,0)\bigr\}, \qquad S_2 := \bigl\{(0,0,0,0),\; (1,0,0,0),\; (0,1,0,0)\bigr\}.$$
For $j \in \{1, 2\}$, define $w_j : \mathbb{F}_3^4 \to \mathbb{R}$ by $w_j(u) := -e$ for $u \in S_j$ and $w_j(u) := c$ for $u \notin S_j$, and set
$$\rho_j := \sum_{u \in \mathbb{F}_3^4} w_j(u) A(u) = 9c\, I_9 - (c + e) \sum_{u \in S_j} A(u).$$
- **Valid strictly positive-definite density matrices:** Each $A(u)$ is Hermitian and unitary ($\|A(u)\|_\infty = 1$) with $\mathrm{Tr}(A(u)) = 1$ and $\sum_u A(u) = 9 I_9$. Thus $\rho_j^\dagger = \rho_j$, $\mathrm{Tr}(\rho_j) = 81c - 3(c+e) = 78c - 3e = 1$, and by Weyl's inequality,
  $$\lambda_{\min}(\rho_j) \ge 9c - 3(c + e) = 6c - 3e = \frac{6018 - 234}{78000} = \frac{5784}{78000} > 0,$$
  so $\rho_1 \succ 0$ and $\rho_2 \succ 0$ are genuine full-rank 2-qutrit quantum states.
- **Identical negative multiset:** By $\mathrm{Tr}(A(u) A(v)) = 9 \delta_{u, v}$, we have $W_{\rho_j}(u) = w_j(u)$. Thus both $W^-_{\rho_1}$ and $W^-_{\rho_2}$ have the exact same multiset of nonzero entries $\{e, e, e\}$ (negative Wigner entries $\{-e, -e, -e\}$) and equal sum negativity $\mathrm{sn}(\rho_1) = \mathrm{sn}(\rho_2) = 3e = \frac{3}{1000}$.
- **Exact value $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = 9e$:** The subspace $\mathcal{L}_0 := \{(q_1, 0, q_2, 0) : q_1, q_2 \in \mathbb{F}_3\}$ is an affine Lagrangian containing all of $S_1$. Setting $\lambda_{\mathcal{L}_0} = 9e$ (and $0$ elsewhere) covers $W^-_{\rho_1}$, so $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) \le 9e$. Conversely, evaluating any feasible cover at $u = (0,0,0,0) \in S_1$ yields $e \le \sum_{\mathcal{L}} \lambda_{\mathcal{L}} / 9$, so $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) \ge 9e$. Thus $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = 9e = \frac{9}{1000}$.
- **Exact value $\mathcal{M}_{\mathrm{Lagr}}(\rho_2) = \frac{27}{2} e$:** For any affine Lagrangian $\mathcal{L} = u_0 + L \in \mathfrak{L}_2$, $\mathcal{L}$ cannot contain all three points of $S_2$: otherwise $(1,0,0,0) - (0,0,0,0) = (1,0,0,0) \in L$ and $(0,1,0,0) - (0,0,0,0) = (0,1,0,0) \in L$, contradicting $[(1,0,0,0), (0,1,0,0)] = 1 \not\equiv 0 \pmod{3}$. Hence $|\mathcal{L} \cap S_2| \le 2$ for every $\mathcal{L} \in \mathfrak{L}_2$. Summing any feasible cover over the three points of $S_2$ yields
  $$3e = \sum_{u \in S_2} W^-_{\rho_2}(u) \le \sum_{\mathcal{L} \in \mathfrak{L}_2} \frac{\lambda_{\mathcal{L}}}{9} |\mathcal{L} \cap S_2| \le \frac{2}{9} \sum_{\mathcal{L} \in \mathfrak{L}_2} \lambda_{\mathcal{L}},$$
  so $\mathcal{M}_{\mathrm{Lagr}}(\rho_2) \ge \frac{27}{2} e$. Equality is achieved by placing weight $\frac{9}{2} e$ on each of the three affine Lagrangians $\mathcal{L}_{12} := \{(q_1, 0, q_2, 0)\}$ (covering $(0,0,0,0),(1,0,0,0)$), $\mathcal{L}_{13} := \{(0, p_1, q_2, 0)\}$ (covering $(0,0,0,0),(0,1,0,0)$), and $\mathcal{L}_{23} := \{(1-t, t, q_2, 0) : t, q_2 \in \mathbb{F}_3\}$ (covering $(1,0,0,0),(0,1,0,0)$), giving total weight $3 \cdot \frac{9}{2} e = \frac{27}{2} e = \frac{27}{2000}$.

Since $\frac{9}{1000} \neq \frac{27}{2000}$, $\mathcal{M}_{\mathrm{Lagr}}$ is a faithful, strong magic monotone determined solely by the negative entries of the discrete Wigner function that strictly depends on their phase-space positions, resolving the open problem of Veitch–Mousavian–Gottesman–Emerson (`arXiv:1307.7171`, §4.2) in the negative for uniqueness. $\square$

*(Remark: Even on a single qutrit, $\mathcal{M}_{\mathrm{Lagr}}$ separates the strange state $|\mathbb{S}\rangle = (|1\rangle - |2\rangle)/\sqrt{2}$ from `1307.7171` §4.4's Norrell state $|\mathbb{N}\rangle = (-|0\rangle + 2|1\rangle - |2\rangle)/\sqrt{6}$, which share exact sum negativity $\mathrm{sn} = \frac{1}{3}$ (different negative multisets $\{-1/3\}$ vs $\{-1/6, -1/6\}$): $W^-_{|\mathbb{S}\rangle}$ is $\frac{1}{3}$ at $(0,0)$ so $\mathcal{M}_{\mathrm{Lagr}}(|\mathbb{S}\rangle\langle\mathbb{S}|) = 1 = 3\,\mathrm{sn}$, whereas $W^-_{|\mathbb{N}\rangle}$ is $\frac{1}{6}$ at $(0,0)$ and $(2,0)$ — both covered by the single Lagrangian $\{(q, 0) : q \in \mathbb{F}_3\}$ — so $\mathcal{M}_{\mathrm{Lagr}}(|\mathbb{N}\rangle\langle\mathbb{N}|) = \frac{1}{2} = \frac{3}{2}\,\mathrm{sn}$. The 2-qutrit states $\rho_1, \rho_2$ above go further by achieving separation on the exact same multiset of negative entries.)*

## 4. Exact Verification

The pure-stdlib zero-float script [`verify.py`](verify.py) (zero `float`, `complex`, `ast.Div`, or `pow`) verifies over exact $\mathbb{Z}[\omega]$ (as pairs $(a, b)$ representing $a + b\omega$, $\omega^2 = -1 - \omega$):
1. All 81 two-qutrit phase-point operators $A(u)$ satisfy $A(u)^\dagger = A(u)$, $A(u)^2 = I_9$, $\mathrm{Tr}(A(u)) = 1$, $\mathrm{Tr}(A(u) A(v)) = 9 \delta_{u, v}$, and $\sum_u A(u) = 9 I_9$.
2. Exact Pauli-measurement kernel identity $\Pi_k A(q_1, p_1, q_2, p_2) \Pi_k = \frac{1}{3} \delta_{q_1, k} \sum_{p'_1 \in \mathbb{F}_3} A(k, p'_1, q_2, p_2)$ across all $3 \times 81 = 243$ pairs $(k, u)$.
3. Complete enumeration of all $360$ affine Lagrangian subspaces $\mathfrak{L}_2$ of $\mathbb{F}_3^4$ ($40$ linear $\times 9$ cosets), checking $80$ representative projectors ($40$ linear + $40$ shifted cosets) as valid pure stabilizer projectors $\sigma_{\mathcal{L}}$ ($\sigma_{\mathcal{L}}^\dagger = \sigma_{\mathcal{L}}$, $\sigma_{\mathcal{L}}^2 = \sigma_{\mathcal{L}}$, $\mathrm{Tr}(\sigma_{\mathcal{L}}) = 1$) with $W_{\sigma_{\mathcal{L}}} = \frac{1}{9}\mathbf{1}_{\mathcal{L}}$, verifying $\mathcal{L}_0 \in \mathfrak{L}_2$ with $\mathcal{L}_0 \supseteq S_1$, verifying $\max_{\mathcal{L} \in \mathfrak{L}_2} |\mathcal{L} \cap S_2| = 2$, and verifying $\mathcal{L}_{12}, \mathcal{L}_{13}, \mathcal{L}_{23} \in \mathfrak{L}_2$ each cover $S_2$ with exact multiplicity $2$ for $\mathcal{M}_{\mathrm{Lagr}}(\rho_2) = \frac{27}{2} e$.
4. Exact rational verification of $\rho_1, \rho_2$ (Hermiticity, $\mathrm{Tr} = 1$, exact $W_{\rho_j}(u)$, exact Weyl lower bound $\lambda_{\min}(\rho_j) \ge \frac{5784}{78000} > 0$, $\mathrm{sn}(\rho_1) = \mathrm{sn}(\rho_2) = \frac{3}{1000}$, and $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = \frac{9}{1000} \neq \frac{27}{2000} = \mathcal{M}_{\mathrm{Lagr}}(\rho_2)$).
5. Exact verification of the partial-trace stabilizer-convexity decomposition on all $80$ checked projectors in $\mathfrak{L}_2$.

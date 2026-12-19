# Proof: Negative Answer to Buczyńska–Buczyński (2013/2015), Section 2.3 Question

**Theorem.** Let $k$ be any algebraically closed field of characteristic $0$, and let $m \ge 1$ be any integer. There exist a smooth, irreducible, nondegenerate projective curve $X \subset \mathbb{P}^{3m+2}$ over $k$ (isomorphic to $\mathbb{P}^1$) and a point $p \in \sigma_3(X)$ such that
$$m + 1 \le cr_X(p) = sr_X(p) \le 3m + 3.$$
Moreover, for every $m \ge 2$, $p \notin \sigma_2(X)$, so $\underline{r}_X(p) = 3$. In particular, there is no universal integer $r$ such that $sr_X(p) \le r$ for all $N$, all projective varieties $X \subset \mathbb{P}^N$, and all $p \in \sigma_3(X)$ (not even when $X$ is restricted to smooth, irreducible, nondegenerate projective curves).

---

## 1. Construction

Set $D := 4m + 2$, and let $U := H^0(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(D)) = k[S, T]_D$ be the $(4m+3)$-dimensional space of homogeneous polynomials of degree $D$ in $S, T$.

For each integer $j \in \{0, 1, \dots, D\}$, define a linear functional $\Phi_j \in U^*$ by
$$\Phi_j(F) := [u^j]\bigl(F(u, 1) + F(1 + u, 1) + F(-1 + u, 1)\bigr),$$
where $[u^j] g(u)$ denotes the coefficient of $u^j$ in the polynomial $g(u) \in k[u]$.

*(Note: since $\operatorname{char} k = 0$, the three elements $0, 1, -1 \in k$ are pairwise distinct.)*

Define the linear subspace
$$W := \bigcap_{j=0}^{m-1} \ker(\Phi_j) \subseteq U,$$
and let $\pi : \mathbb{P}^1 \dashrightarrow \mathbb{P}(W^*)$ be the rational map induced by the linear system $W$, sending $[s : t] \in \mathbb{P}^1$ to the class of the evaluation functional $\mathrm{ev}_{(s, t)}|_W : F \mapsto F(s, t)$.

We will show in Steps 1–4 that:
1. $\Phi_0, \dots, \Phi_m$ are linearly independent in $U^*$, so $\dim W = 3m + 3$ (hence $\mathbb{P}(W^*) \cong \mathbb{P}^{3m+2}$) and $p := [\Phi_m|_W] \in \mathbb{P}(W^*)$ is well-defined.
2. The map $\pi : \mathbb{P}^1 \to \mathbb{P}(W^*)$ is a closed immersion onto a smooth, irreducible, nondegenerate projective curve $X := \pi(\mathbb{P}^1) \subset \mathbb{P}(W^*)$ of degree $D = 4m + 2$.
3. $p \in \sigma_3(X)$.
4. For every closed subscheme $R \subset X$ of length $r \le m$, we have $p \notin \langle R \rangle$; hence $sr_X(p) \ge cr_X(p) \ge m + 1$.

*(Finally, Step 5 verifies $cr_X(p) = sr_X(p) \le 3m + 3$ and $\underline{r}_X(p) = 3$ for $m \ge 2$.)*

---

## 2. Proof of Steps 1–5

### Step 1: Linear independence of $\Phi_0, \dots, \Phi_m$

For each $i \in \{0, 1, \dots, m\}$, consider
$$F_i(S, T) := S^i (S^2 - T^2)^{m+1} T^{2m - i} \in U.$$
All exponents are nonnegative (as $i \le m < 2m$) and the total degree is $i + 2(m+1) + (2m - i) = 4m + 2 = D$.

Evaluating at $(a + u, 1)$ for $a \in \{0, 1, -1\}$:
- For $a = 1$: $F_i(1 + u, 1) = (1 + u)^i u^{m+1} (2 + u)^{m+1}$, which is divisible by $u^{m+1}$, so $[u^j] F_i(1 + u, 1) = 0$ for all $0 \le j \le m$.
- For $a = -1$: $F_i(-1 + u, 1) = (-1 + u)^i (-2 + u)^{m+1} u^{m+1}$, which is divisible by $u^{m+1}$, so $[u^j] F_i(-1 + u, 1) = 0$ for all $0 \le j \le m$.
- For $a = 0$: $F_i(u, 1) = u^i (u^2 - 1)^{m+1}$. Hence $[u^j] F_i(u, 1) = 0$ for all $0 \le j < i$, and $[u^i] F_i(u, 1) = (-1)^{m+1} \neq 0$.

Therefore $\Phi_j(F_i) = 0$ for $0 \le j < i$ and $\Phi_i(F_i) = (-1)^{m+1} \neq 0$. The $(m+1) \times (m+1)$ matrix $(\Phi_j(F_i))_{0 \le j, i \le m}$ is lower-triangular with nonzero diagonal entries, so $\Phi_0, \dots, \Phi_m$ are linearly independent in $U^*$.

Consequently, $\dim W = \dim U - m = (4m + 3) - m = 3m + 3$, so $\mathbb{P}(W^*) \cong \mathbb{P}^{3m+2}$, and $\Phi_m \notin \operatorname{span}(\Phi_0, \dots, \Phi_{m-1})$, meaning $\Phi_m|_W \neq 0$. Thus $p := [\Phi_m|_W] \in \mathbb{P}(W^*)$ is a well-defined point.

---

### Step 2: $\pi : \mathbb{P}^1 \hookrightarrow \mathbb{P}(W^*)$ is a closed immersion onto a smooth, irreducible, nondegenerate curve $X$

Recall that a linear system $W \subseteq H^0(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(D))$ defines a closed immersion $\pi : \mathbb{P}^1 \hookrightarrow \mathbb{P}(W^*)$ if and only if $W$ is base-point free and separates points and tangent vectors (e.g., Hartshorne, *Algebraic Geometry*, Ch. II, Prop. 7.3). Both conditions follow immediately if the restriction map
$$\rho_Z : W \longrightarrow H^0(Z, \mathcal{O}_Z(D))$$
is surjective for every closed subscheme $Z \subset \mathbb{P}^1$ of length $2$. (Indeed, for any $x \in \mathbb{P}^1$, picking any $y \neq x$ and taking $Z = \{x, y\}$ shows $W \to H^0(\{x, y\}, \mathcal{O}(D)) \cong k^2$ is surjective, proving base-point freeness and point separation; taking $Z = 2[x]$ proves separation of tangent vectors.)

Fix any closed subscheme $Z \subset \mathbb{P}^1$ of length $2$. Since $\mathbb{P}^1$ is a smooth curve, $Z$ is an effective Cartier divisor of degree $2$ defined by a nonzero homogeneous polynomial $Q_Z(S, T) \in k[S, T]_2$, and the kernel of the restriction map $r_Z : U \to H^0(Z, \mathcal{O}_Z(D))$ is precisely $Q_Z \cdot k[S, T]_{D-2}$. Moreover, $r_Z$ is surjective: from the short exact sequence $0 \to \mathcal{O}_{\mathbb{P}^1}(D-2) \xrightarrow{\cdot Q_Z} \mathcal{O}_{\mathbb{P}^1}(D) \to \mathcal{O}_Z(D) \to 0$ and $H^1(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(D-2)) = 0$ (since $D - 2 = 4m > -2$).

Consider the linear map
$$\Theta : U \longrightarrow H^0(Z, \mathcal{O}_Z(D)) \oplus k^m, \qquad F \longmapsto \bigl(r_Z(F), \Phi_0(F), \dots, \Phi_{m-1}(F)\bigr).$$
To show $\rho_Z$ is surjective, it suffices to show $\Theta$ is surjective (as any $\sigma \in H^0(Z, \mathcal{O}_Z(D))$ then has a preimage $F$ with $\Theta(F) = (\sigma, 0, \dots, 0)$, so $F \in W$ and $\rho_Z(F) = \sigma$).

Let $(\mu, c_0, \dots, c_{m-1}) \in H^0(Z, \mathcal{O}_Z(D))^* \oplus k^m$ vanish identically on $\operatorname{im}(\Theta)$, so
$$\mu(r_Z(F)) + L(F) = 0 \quad \text{for all } F \in U, \qquad \text{where } L := \sum_{j=0}^{m-1} c_j \Phi_j.$$
Suppose for contradiction that $L \neq 0$, and let $r := \max\{j \in \{0, \dots, m-1\} : c_j \neq 0\}$. Since $|\operatorname{supp}(Z)| \le 2 < 3$, choose $a \in \{0, 1, -1\}$ such that $[a : 1] \notin \operatorname{supp}(Z)$, and let $b, c$ be the remaining two elements of $\{0, 1, -1\}$. In particular, $Q_Z(a, 1) \neq 0$ and $a - b \neq 0$, $a - c \neq 0$. Define
$$F(S, T) := Q_Z(S, T) (S - bT)^m (S - cT)^m (S - aT)^r T^{2m - r}.$$
Since $0 \le r \le m - 1$, we have $2m - r \ge m + 1 > 0$, and $\deg F = 2 + m + m + r + (2m - r) = 4m + 2 = D$, so $F \in Q_Z \cdot k[S, T]_{D-2} = \ker(r_Z)$. Evaluating $F$ at $(x + u, 1)$ for $x \in \{a, b, c\}$:
- For $x \in \{b, c\}$, $F(x + u, 1)$ is divisible by $u^m$, so $[u^j] F(x + u, 1) = 0$ for all $0 \le j \le m - 1$.
- For $x = a$, $F(a + u, 1) = u^r Q_Z(a + u, 1) (a - b + u)^m (a - c + u)^m$, so $[u^j] F(a + u, 1) = 0$ for $0 \le j < r$, and $[u^r] F(a + u, 1) = Q_Z(a, 1)(a - b)^m(a - c)^m \neq 0$.

Hence $\Phi_j(F) = 0$ for $0 \le j < r$ and $\Phi_r(F) = Q_Z(a, 1)(a - b)^m(a - c)^m \neq 0$, so
$$0 = \mu(r_Z(F)) + L(F) = L(F) = c_r \Phi_r(F) \neq 0,$$
a contradiction. Thus $L = 0$, i.e., $c_0 = \dots = c_{m-1} = 0$. Then $\mu(r_Z(F)) = 0$ for all $F \in U$, and surjectivity of $r_Z$ forces $\mu = 0$. Therefore $\Theta$ is surjective, so $\rho_Z$ is surjective for every length-$2$ closed subscheme $Z \subset \mathbb{P}^1$.

Hence $\pi : \mathbb{P}^1 \xrightarrow{\sim} X \subset \mathbb{P}(W^*)$ is a closed immersion. Since $\mathbb{P}^1$ is smooth and irreducible, so is $X$. Because $W \hookrightarrow H^0(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(D))$ is injective, no nonzero linear form on $\mathbb{P}(W^*)$ vanishes identically on $X$, so $X$ is nondegenerate in $\mathbb{P}(W^*) \cong \mathbb{P}^{3m+2}$.

---

### Step 3: $p \in \sigma_3(X)$

For every $F \in U$, viewing $F(u, 1) + F(1+u, 1) + F(-1+u, 1) \in k[u]$ as a polynomial of degree at most $D$, the definition of $\Phi_j$ gives the exact polynomial identity
$$F(s, 1) + F(1 + s, 1) + F(-1 + s, 1) = \sum_{j=0}^{D} \Phi_j(F) s^j$$
in $k[s]$. Restricting to $F \in W$ (where $\Phi_0(F) = \dots = \Phi_{m-1}(F) = 0$) and defining the polynomial map $\gamma : \mathbb{A}^1_k \to W^*$ by
$$\gamma(s) := \sum_{j=m}^{D} s^{j-m} \Phi_j|_W,$$
we have $\gamma(0) = \Phi_m|_W \neq 0$, and for every $s \in k \setminus \{0\}$,
$$\gamma(s) = s^{-m}\bigl(\mathrm{ev}_{(s, 1)}|_W + \mathrm{ev}_{(1+s, 1)}|_W + \mathrm{ev}_{(-1+s, 1)}|_W\bigr).$$

Let $B := \{0\} \cup \{s \in k : \gamma(s) = 0\}$. Since $\gamma(0) \neq 0$, the set $B$ is a finite (proper Zariski-closed) subset of $\mathbb{A}^1_k$. On the nonempty Zariski-open subset $\mathbb{A}^1_k \setminus B$, the map $s \mapsto [\gamma(s)]$ is a regular morphism into $\mathbb{P}(W^*)$, and for every $s \in k \setminus B$, the three points $x_1(s) = \pi([s : 1])$, $x_2(s) = \pi([1+s : 1])$, $x_3(s) = \pi([-1+s : 1])$ lie in $X$ (and are pairwise distinct since $\operatorname{char} k = 0$ and $\pi$ is injective), with
$$[\gamma(s)] \in \langle x_1(s), x_2(s), x_3(s) \rangle \subseteq \sigma_3(X).$$
On the larger open set $U_0 := \mathbb{A}^1_k \setminus (B \setminus \{0\}) = (\mathbb{A}^1_k \setminus B) \cup \{0\}$, $\gamma$ is nowhere vanishing, so $\bar{\gamma} : U_0 \to \mathbb{P}(W^*)$, $s \mapsto [\gamma(s)]$, is a regular morphism. Since $\sigma_3(X)$ is Zariski-closed in $\mathbb{P}(W^*)$, the closed subset $\bar{\gamma}^{-1}(\sigma_3(X)) \subseteq U_0$ contains the dense open set $\mathbb{A}^1_k \setminus B$, hence equals $U_0$. In particular,
$$p = [\Phi_m|_W] = \bar{\gamma}(0) \in \sigma_3(X).$$

---

### Step 4: $cr_X(p) \ge m + 1$ (and hence $sr_X(p) \ge m + 1$)

Let $R \subset X$ be any finite closed subscheme of length $r \le m$. If $r = 0$, then $R = \emptyset$ and $\langle R \rangle = \emptyset$, so $p \notin \langle R \rangle$. Assume $1 \le r \le m$.

Since $\pi : \mathbb{P}^1 \xrightarrow{\sim} X$ is an isomorphism of projective schemes satisfying $\pi^* \mathcal{O}_{\mathbb{P}(W^*)}(1) \cong \mathcal{O}_{\mathbb{P}^1}(D)$ with $\pi^* : W \hookrightarrow U$ the inclusion, $R = \pi(\widetilde{R})$ for a closed subscheme $\widetilde{R} \subset \mathbb{P}^1$ of length $r$. Because $\mathbb{P}^1$ is a smooth curve, $\widetilde{R}$ is an effective Cartier divisor of degree $r$, cut out by a nonzero homogeneous polynomial $Q(S, T) \in k[S, T]_r$, and a linear form $F \in W$ vanishes on the scheme $R$ (i.e., maps to $0$ in $H^0(R, \mathcal{O}_R(1)) \cong H^0(\widetilde{R}, \mathcal{O}_{\widetilde{R}}(D))$) if and only if $Q(S, T)$ divides $F(S, T)$ in $k[S, T]$.

Let $k_0 := \max\{i \ge 0 : S^i \mid Q(S, T)\}$. Then $0 \le k_0 \le \deg Q = r \le m$, and we may write $Q(S, T) = S^{k_0} \widetilde{Q}(S, T)$ where $\widetilde{Q} \in k[S, T]_{r - k_0}$ is not divisible by $S$. By homogeneity, $\widetilde{Q}(0, 1) \neq 0$.

Define the homogeneous polynomial
$$F(S, T) := Q(S, T) \cdot S^{m - k_0} \cdot (S^2 - T^2)^{m+1} \cdot T^{m - r + k_0}.$$
All exponents are nonnegative because $m - k_0 \ge 0$ (as $k_0 \le m$) and $m - r + k_0 \ge 0$ (as $r \le m$ and $k_0 \ge 0$). The total degree is
$$r + (m - k_0) + 2(m + 1) + (m - r + k_0) = 4m + 2 = D,$$
so $F \in U$, and manifestly $Q \mid F$.

Now evaluate $F(x + u, 1)$ for $x \in \{0, 1, -1\}$:
- Note $F(t, 1) = t^{k_0} \widetilde{Q}(t, 1) \cdot t^{m - k_0} (t - 1)^{m+1} (t + 1)^{m+1} = t^m \widetilde{Q}(t, 1) (t - 1)^{m+1} (t + 1)^{m+1}$.
- For $x = 1$: $F(1 + u, 1)$ is divisible by $u^{m+1}$, so $[u^j] F(1 + u, 1) = 0$ for all $0 \le j \le m$.
- For $x = -1$: $F(-1 + u, 1)$ is divisible by $u^{m+1}$, so $[u^j] F(-1 + u, 1) = 0$ for all $0 \le j \le m$.
- For $x = 0$: $F(u, 1) = u^m \widetilde{Q}(u, 1) (u^2 - 1)^{m+1}$, so $[u^j] F(u, 1) = 0$ for all $0 \le j \le m - 1$, and $[u^m] F(u, 1) = (-1)^{m+1} \widetilde{Q}(0, 1) \neq 0$.

Therefore:
- $\Phi_j(F) = 0$ for all $0 \le j \le m - 1$, so $F \in W$.
- Since $F \in W$ and $Q \mid F$, the hyperplane $H_F := \{F = 0\} \subset \mathbb{P}(W^*)$ contains the scheme $R$, and hence contains its linear span $\langle R \rangle$.
- $\Phi_m(F) = (-1)^{m+1} \widetilde{Q}(0, 1) \neq 0$, so $p = [\Phi_m|_W] \notin H_F$.

Consequently $p \notin \langle R \rangle$. Since $R \subset X$ was an arbitrary finite closed subscheme of length at most $m$, we conclude $cr_X(p) \ge m + 1$, and therefore $sr_X(p) \ge cr_X(p) \ge m + 1$.

---

### Step 5: Exact comparison ($cr_X(p) = sr_X(p) \le 3m + 3$ and $\underline{r}_X(p) = 3$ for $m \ge 2$)

- Because $X \cong \mathbb{P}^1$ is a smooth curve, every effective divisor of degree $r$ on $\mathbb{P}^1$ lies in $\operatorname{Sym}^r(\mathbb{P}^1) \cong \mathbb{P}^r$ and is therefore smoothable in $X$ (its linear series deforms it to $r$ distinct points). Hence $sr_X(p) = cr_X(p)$.
- Let $R_0 := \pi(\widetilde{R}_0)$ where $\widetilde{R}_0$ is the effective divisor $(m+1)[0] + (m+1)[1] + (m+1)[-1]$ of length $3m + 3$, defined by $Q_0(S, T) = S^{m+1}(S^2 - T^2)^{m+1}$. Every $F \in W$ vanishing on $R_0$ satisfies $Q_0 \mid F$, so $F(a + u, 1)$ is divisible by $u^{m+1}$ for each $a \in \{0, 1, -1\}$, hence $\Phi_m(F) = 0$. Therefore $p \in \langle R_0 \rangle$, giving $cr_X(p) = sr_X(p) \le 3m + 3$.
- For $m \ge 2$, since $X$ is smooth, every point $q \in \sigma_2(X)$ satisfies $sr_X(q) \le 2$ (as any point of $\sigma_2(X)$ lies either on $X$, on a secant line $\langle x_1, x_2 \rangle$, or on a projective tangent line $\mathbb{P}\widehat{T}_x X = \langle 2[x] \rangle$; see Buczyńska–Buczyński §2.2). Since $sr_X(p) \ge m + 1 \ge 3$, we have $p \notin \sigma_2(X)$ and thus $\underline{r}_X(p) = 3$.

Taking $m = \max(r, 2)$ refutes any proposed universal bound $r$. $\blacksquare$

*(Remark: the exact same proof works verbatim over any algebraically closed field of characteristic $\neq 2$, and over characteristic $2$ upon replacing $\{0, 1, -1\}$ by any three distinct elements $a_1, a_2, a_3 \in k$.)*

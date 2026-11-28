# Proof: Constructive Finite-Field Implicit Function Algorithm (`arXiv:2611.26273v1`, §1.4)

## Problem Statement

From `arXiv:2611.26273v1` (`intro.tex`, Section 1.4 *Open Problems*, line 444, citing `Lemma 2.19` / `lem:keep-all-but-one` in `prelim.tex`, Section 2.5, lines 341–353):

> Given $K = \mathbb{F}_Q$ ($Q = p^e$), $n \ge 2$, nonconstant polynomials $f_1, \dots, f_n \in K[X_1, \dots, X_n]$ with $\Delta = \prod_{i=1}^{n-1} \deg f_i$, and $\xi \in K^n$ such that $f_1(\xi) = \dots = f_n(\xi) = 0$ and $\det J(f_1, \dots, f_n)(\xi) \ne 0$, assuming $Q > 9\Delta^5$ and $Q > 9\Delta \deg f_n$, give an efficient algorithm that finds a point $x \in K^n$ with $f_1(x) = \dots = f_{n-1}(x) = 0$ and $f_n(x) \ne 0$.

---

## Main Result

Let $S$ denote the arithmetic evaluation cost (straight-line program / circuit size) of $(f_1, \dots, f_n)$ and their first partial derivatives (note by Baur–Strassen, gradient evaluation has cost $O(S)$), and set $n_{\mathrm{orig}} := n$ with composed circuit size $S' := S + O(n_{\mathrm{orig}}^2)$ after Step 1 linear elimination.

**Theorem (Constructive `lem:keep-all-but-one`).** *There is an explicit, zero-error constructive algorithm finding $x \in K^n$ with $f_1(x) = \dots = f_{n-1}(x) = 0$ and $f_n(x) \ne 0$ in:*

1. **Randomized (Las Vegas `ZPP`) Polynomial Time:** expected time
   $$\mathrm{poly}\bigl(n, \Delta, \deg f_n, S, \log Q\bigr)$$
   over **every** finite field $K = \mathbb{F}_{p^e}$ (including characteristic $p = 2$, exponentially large $Q$, and arbitrary circuits even when $V(f_1, \dots, f_{n-1})$ has higher-dimensional spurious components away from $\xi$).
2. **Deterministic `FPT` / Polynomial-in-$Q$ Time (Making `2611.26273`'s `Lemma 2.19` Witness-Finding Step Constructive in `SVP`/`MDP`):**
   - Over fixed-characteristic extension fields $K = \mathbb{F}_{p^e}$ (`MDP` in `mdp.tex`): deterministic time
     $$O\bigl(Q \cdot \mathrm{poly}(n, \Delta, p, \log Q) + Q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n + \mathrm{poly}(n, \Delta, \deg f_n, S, \log Q)\bigr) = f'(k)\, m^{2+o(1)},$$
     (where $S_{1..n-1}, S_n \le S$ are the circuit sizes of $(f_1, \dots, f_{n-1})$ and $f_n$, bounded above by $+ O(Q \Delta S)$; since $\deg f_n, S = \Theta_k(m)$ in `mdp.tex`, this gives deterministic `FPT` time $f'(k)\, m^{2+o(1)}$, beating naive $Q^n = m^{\Theta(k)}$ `XP`) using Berlekamp's deterministic univariate factoring per $t \in K$.
   - Over arbitrary prime fields $K = \mathbb{F}_q$ (`SVP` in `svp.tex`): deterministic time
     $$O\bigl(q^{3/2} \cdot \mathrm{poly}(n, \Delta, \log q) + q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n + \mathrm{poly}(n, \Delta, \deg f_n, S, \log q)\bigr) = f'(k)\, m^{O(1)},$$
     using Shoup's deterministic $O(\Delta^{O(1)} q^{1/2} \log^2 q)$ root finder (or $O(q^2 n \Delta + q n^2 \Delta^4 + q \Delta S)$ via elementary bivariate grid evaluation across $P_1, \dots, P_{n-1}$ plus moment filtering), improving naive $Q^n = m^k$ (`XP`) to deterministic `FPT`.
3. **Exact Number-Theoretic Barrier for Deterministic $\mathrm{poly}(\log Q)$:** Removing both randomness and the $\mathrm{poly}(Q)$ factor over arbitrary prime fields $K = \mathbb{F}_p$ with $p \equiv 1 \pmod 4$ and $a \in \mathbb{F}_p^\times$ already requires deterministically finding a non-$2$-torsion point $(x, y) \in \mathbb{F}_p^2$ with $y \ne 0$ on the elliptic curve $Y^2 = X^3 + a X$ in $\mathrm{poly}(\log p)$ time ($f_1 = Y^2 - X^3 - a X$, $f_2 = Y$, $\xi = (0, 0)$, $n = 2$, $\Delta = 3$, $\deg f_2 = 1$, $p > 2187$; note $2$-torsion points $(c, 0)$ satisfy $f_2 = 0$ and are trivial when $a = -c^2$, whereas $p \equiv 3 \pmod 4$ admits deterministic $O(\log p)$ roots via $u^{(p+1)/4}$), a classical open problem in computational number theory.

---

## Proof

### Step 1: Single-Pass Linear Elimination, Coordinate Normalization, and Uniformizer Selection
Let $n_{\mathrm{orig}} := n$. Suppose $r \ge 0$ of the input equations $f_1, \dots, f_{n-1}$ have total degree $1$ (given directly by their degree specification, with no PIT required). Since $f_i(\xi) = 0$ and $\deg f_i = 1$, each such linear equation equals its exact tangent affine form $f_i(X) = \nabla f_i(\xi) \cdot (X - \xi)$, read directly from $J(\xi)$ in $O(n_{\mathrm{orig}} S)$ field operations. Because $\operatorname{rank} J_{1..n-1}(\xi) = n_{\mathrm{orig}} - 1$, Gaussian elimination on these $r$ linear rows ($O(n_{\mathrm{orig}}^3)$ operations) parametrizes their common zero subspace as $X = \xi + B X'$ with $B \in K^{n_{\mathrm{orig}} \times n'}$ of full column rank $n' := n_{\mathrm{orig}} - r \ge 1$. Composing the remaining $n' - 1$ equations and $f_n$ **once** with $X = \xi + B X'$ produces arithmetic circuits $\tilde{f}_1, \dots, \tilde{f}_{n'}$ of size $S' = S + O(n_{\mathrm{orig}}^2)$ in $n'$ variables with $\tilde{f}_k(0) = 0$, invertible restricted Jacobian $J(\tilde{f}_1, \dots, \tilde{f}_{n'})(0)$ (since the $r$ linear gradients vanish on $\operatorname{im} B = \ker J_{\mathrm{lin}}(\xi)$ while $J(\xi)$ has full rank), nonconstant $\tilde{f}_k$, and $\tilde{\Delta} := \prod_{k=1}^{n'-1} \deg \tilde{f}_k \le \Delta$ (so $Q > 9\Delta^5 \ge 9\tilde{\Delta}^5$ and $Q > 9\Delta \deg f_n \ge 9\tilde{\Delta} \deg \tilde{f}_{n'}$ automatically hold).
- If $n' = 1$ ($r = n_{\mathrm{orig}} - 1$ linear equations), $V(f_1, \dots, f_{n-1}) = \{\xi + t v : t \in K\}$ for $0 \ne v = B \in K^{n_{\mathrm{orig}}}$. Because $J(\xi)$ is invertible, $\nabla f_n(\xi) \cdot v \ne 0$, so $t \mapsto f_n(\xi + t v)$ is a nonzero univariate polynomial of degree $\le \deg f_n < Q/9$, and testing $t \in K$ across $\deg f_n + 1$ distinct field elements deterministically finds $x$ with $f_n(x) \ne 0$ in $O(n_{\mathrm{orig}}^3 + n_{\mathrm{orig}} S + (\deg f_n + 1) S)$ field operations.
- Otherwise $n' \ge 2$, and we relabel $n \gets n' \ge 2$ and work with the shifted circuits $\tilde{f}_1, \dots, \tilde{f}_n$ (size $S' = S + O(n_{\mathrm{orig}}^2)$, origin $0$). Because every remaining equation $\tilde{f}_1, \dots, \tilde{f}_{n-1}$ came from an original equation $f_i$ of degree $\ge 2$, the original parameter $\Delta$ still satisfies
  $$\Delta \ge 2^{n' - 1} \implies n' \le \log_2 \Delta + 1.$$

Compute $J(\tilde{f}_1, \dots, \tilde{f}_n)(0) \in K^{n' \times n'}$ via automatic differentiation in $O(n' S')$ field operations. Since its first $n' - 1$ rows have rank $n' - 1$, Gaussian elimination finds a column `free_idx` whose deletion leaves an invertible $(n' - 1) \times (n' - 1)$ submatrix $A_0$. Permute `free_idx` to the last coordinate $Y = (Y_1, \dots, Y_{n'})$ with $T := Y_{n'}$, keeping $\tilde{f}_1, \dots, \tilde{f}_{n'}$ in these permuted shifted coordinates.

**Lemma 1 (Smooth Uniformizer).** *Let $C \subseteq V(\tilde{f}_1, \dots, \tilde{f}_{n'-1})$ be the unique irreducible curve through $Y = 0$ (`Fact 2.17`, `fact:jacobian`), defined over $K$ (`Lemma 2.16`, `lem:frobenius`) with degree $\delta := \deg C \le \tilde{\Delta} \le \Delta$ (`Fact 2.15`, `fact:degree`). Then $T = Y_{n'}$ is nonconstant on $C$ and is a local uniformizer at the smooth point $0 \in C$.*

*Proof.* The tangent space $T_0 C = \ker J_{1..n'-1}(0)$ is $1$-dimensional. Any nonzero $v = (v_1, \dots, v_{n'}) \in \ker J_{1..n'-1}(0)$ cannot have $v_{n'} = 0$, as otherwise $(v_1, \dots, v_{n'-1}) \in \ker A_0 = \{0\}$. Hence $dT|_0 \ne 0$, so $T$ is nonconstant on $C$ and generates the maximal ideal of the discrete valuation ring $\mathcal{O}_{C, 0}$. $\square$

---

### Step 2: Characteristic-Free Hensel Lifting to Precision $M = \Delta^2 + 1$
We compute the unique formal power series branch $Y_1(T), \dots, Y_{n'-1}(T) \in K[[T]] / (T^M)$ with $Y_i(0) = 0$ and $M := \Delta^2 + 1$.

**Lemma 2 (Char-Free Hensel Lifting).** *Over any finite field $K = \mathbb{F}_{p^e}$ (including $p = 2$), starting from $Y^{(0)} = 0 \in (K[T])^{n'-1}$, the linear Hensel step for $d = 1, \dots, M - 1$:*
$$Y^{(d)} := Y^{(d-1)} - \bigl(A_0^{-1} \, \tilde{f}_{1..n'-1}(Y^{(d-1)}, T)\bigr)_{[T^d]} \, T^d$$
*computes the unique truncation $(Y_1(T), \dots, Y_{n'-1}(T)) \bmod T^M$ of the curve $C$ at $0$ in $O(M^3 S' + (n')^2 M)$ field operations, where $S' = S + O(n_{\mathrm{orig}}^2)$.*

*Proof.* For any polynomial $h(Y, T) \in K[Y, T]$ over any commutative ring, writing $Y = Y^{(d-1)} + \delta T^d$ expands each monomial $(Y_i + \delta_i T^d)^m \equiv Y_i^m + m Y_i^{m-1} \delta_i T^d \pmod{T^{d+1}}$ because every higher binomial term contains $\delta_i^2 T^{2d}$ and $2d \ge d + 1$ for all $d \ge 1$ — no division by $d!$ or $2$ is ever used. Since $Y^{(d-1)} \equiv 0 \pmod T$, evaluating $\nabla_Y \tilde{f}(Y^{(d-1)}, T) \equiv \nabla_Y \tilde{f}(0, 0) = A_0 \pmod T$ yields
$$\tilde{f}_{1..n'-1}(Y^{(d-1)} + \delta T^d, T) \equiv \tilde{f}_{1..n'-1}(Y^{(d-1)}, T) + A_0 \delta T^d \pmod{T^{d+1}}.$$
Inductively $\tilde{f}_{1..n'-1}(Y^{(d-1)}, T) \equiv 0 \pmod{T^d}$, so setting $\delta = -A_0^{-1} [T^d] \tilde{f}_{1..n'-1}(Y^{(d-1)}, T)$ uniquely kills the $T^d$ coefficient. Because $\mathcal{O}_{C, 0} \hookrightarrow K[[T]]$ maps $Y_i$ to a formal solution with $Y_i(0) = 0$, this unique solution is the exact power-series expansion of $Y_i|_C$. $\square$

---

### Step 3: Exact Bivariate Minimal Models via Intersection Multiplicity
For any $K$-linear form $\ell(Y) = \sum_{j=1}^{n'-1} c_j Y_j$, let $\ell(T) := \sum_{j=1}^{n'-1} c_j Y_j(T) \bmod T^M$, and consider the projection $\pi_\ell : C \to \overline{K}^2$, $Y \mapsto (T, \ell(Y))$.

**Lemma 3 (Minimal Bivariate Curve Equation).** *Let $\overline{\pi_\ell(C)} \subseteq \overline{K}^2$ be the Zariski closure. Then:*
1. *$\overline{\pi_\ell(C)}$ is an irreducible curve defined over $K$ of degree $d_\ell \le \delta \le \Delta$, cut out by a unique (up to scalar) irreducible polynomial $P_\ell(T, Z) \in K[T, Z]$ of total degree $d_\ell \le \Delta$.*
2. *For every $t \in K$, the univariate polynomial $P_\ell(t, Z) \in K[Z]$ is not identically zero.*
3. *Sorting bivariate monomials $T^a Z^b$ ($a + b \le \Delta$) by increasing total degree $a + b$ and running incremental Gaussian elimination on the $M = \Delta^2 + 1$ power-series rows of $T^a \ell(T)^b \bmod T^M$ yields $P_\ell(T, Z)$ in $O(\Delta^6)$ field operations.*

*Proof.*
1. Since $C$ is irreducible and $T$ is nonconstant on $C$, $\overline{\pi_\ell(C)}$ is irreducible of dimension $1$, and since $C$ is defined over $K$, $\sigma(\overline{\pi_\ell(C)}) = \overline{\pi_\ell(C)}$, so `Lemma 2.16` (`lem:frobenius`) gives a defining irreducible $P_\ell \in K[T, Z]$. Any generic affine line $\alpha T + \beta Z + \gamma = 0$ pulls back to a hyperplane in $\overline{K}^{n'}$ not containing $C$, which meets $C$ in at most $\deg C = \delta \le \Delta$ points, so $\deg P_\ell = d_\ell \le \delta \le \Delta$.
2. If $T - t$ divided $P_\ell(T, Z)$, irreducibility of $P_\ell$ would force $P_\ell = c(T - t)$, contradicting that $T$ is nonconstant on $C$.
3. Let $\overline{C} \subseteq \mathbb{P}^{n'}$ be the projective closure of $C$ (`[X_0 : Y_1 : ... : Y_{n'}]`) and $\nu : \widetilde{C} \to \overline{C}$ its smooth normalization. Any $Q(T, Z) \in K[T, Z]$ of total degree $e \le \Delta$ not vanishing identically on $\overline{\pi_\ell(C)}$ homogenizes to a degree-$e$ form $X_0^e Q(Y_{n'}/X_0, \ell(Y)/X_0)$ on $\overline{C}$ whose zero divisor on $\widetilde{C}$ has degree at most $e \cdot \delta \le \Delta^2$. Because $0 \in C$ is smooth with local parameter $T$, the vanishing order $\mathrm{ord}_{T=0} Q(T, \ell(T))$ is at most $\Delta^2 < M$. Thus $Q(T, \ell(T)) \equiv 0 \pmod{T^M}$ holds **if and only if** $Q$ vanishes identically on $\overline{\pi_\ell(C)}$, i.e., $P_\ell \mid Q$. Since $P_\ell$ has strictly smaller total degree than any proper multiple $H \cdot P_\ell$, the first linear dependency in increasing total-degree order is a nonzero scalar multiple of $P_\ell$. $\square$

---

### Step 4: Moment-Curve Fiber Reconstruction
Let $\Gamma \subseteq K$ be any fixed subset of size $N_\Gamma := 3 \Delta n' + 1$. Since $n' \le \log_2 \Delta + 1$ (Step 1) and $\Delta \ge 2$ (the $\Delta = 1$ case gave $n' = 1$ and was solved in Step 1), $3\Delta n' + 1 \le 3\Delta(\log_2 \Delta + 1) + 1 < 9\Delta^5 < Q$, so $\Gamma$ exists and can be picked deterministically in $O(\Delta n')$ steps.
Precompute once via Lemma 3:
- $P_i(T, Z) := P_{Y_i}(T, Z)$ for $1 \le i \le n' - 1$, and
- $P_{i, \gamma}(T, Z) := P_{L_{i, \gamma}}(T, Z)$ for $2 \le i \le n' - 1$ and $\gamma \in \Gamma$, where $L_{i, \gamma}(Y) := \sum_{j=1}^i \gamma^{j-1} Y_j$.

**Lemma 4 (Exact Fiber Recovery).** *Given any $t \in K$ and all $K$-roots of the univariate polynomials $P_i(t, Z)$ ($1 \le i \le n' - 1$), define $S_0 = \{()\}$ and iteratively for $i = 1, \dots, n' - 1$ (using only evaluations of $P_{i, \gamma}$):*
- *if $i = 1$, $S_1 := \{(z) : z \in K,\ P_1(t, z) = 0\}$;*
- *if $i \ge 2$, $S_i := \{(\vec{y}, z) \in S_{i-1} \times K : P_i(t, z) = 0 \text{ and } \forall \gamma \in \Gamma,\ P_{i, \gamma}(t, L_{i, \gamma}(\vec{y}, z)) = 0\}$.*

*Then at every step, $|S_i| \le 2\Delta$, and $S_{n'-1}$ contains every point $(y_1, \dots, y_{n'-1})$ such that $(y_1, \dots, y_{n'-1}, t) \in C(K)$.*

*Proof.* On the smooth projective curve $\widetilde{C}$, let $P_t \subseteq \widetilde{C}$ be the set of places $p$ where either $Y_{n'}(p) - t X_0(p) = 0$ (which holds at most $\deg \operatorname{div}_0(Y_{n'} - t X_0) = \delta \le \Delta$ places, counting all branches at any singular point of $C \cap \{T = t\}$, since $T = Y_{n'}/X_0$ is nonconstant on $C$), OR $X_0(p) = 0$ (at most $\deg \operatorname{div}_0(X_0) = \delta \le \Delta$ places at infinity). Hence $|P_t| \le 2\delta \le 2\Delta$.

For each $i \in \{1, \dots, n'-1\}$, let $B_i(t) \subseteq \overline{K}^i$ be the set of all tuples $(y_1, \dots, y_i) \in \overline{K}^i$ equal to the finite limits $(Y_1/X_0, \dots, Y_i/X_0)(p)$ at some place $p \in P_t$ where $(Y_{n'}/X_0)(p) = t$ and $Y_1/X_0, \dots, Y_i/X_0$ are all finite at $p$. Clearly $|B_i(t)| \le |P_t| \le 2\Delta$, and $(C(K) \cap \{T = t\}) \subseteq B_{n'-1}(t) \cap K^{n'-1}$.

We verify by induction on $i$ that $S_i = B_i(t) \cap K^i$:
- Base $i = 1$: If $z = (Y_1/X_0)(p) \in K$ for $p \in P_t$ with $(Y_{n'}/X_0)(p) = t$, continuity gives $P_1(t, z) = 0$, so $B_1(t) \cap K \subseteq S_1$. Conversely, for any $z \in S_1$ ($z \in K$ with $P_1(t, z) = 0$), $(t, z) \in \overline{\pi_{Y_1}(C)}(K)$, and surjectivity of the proper projective morphism $\widetilde{C} \to \overline{\pi_{Y_1}(C)}^{\mathrm{proj}} \subseteq \mathbb{P}^2$ ($p \mapsto [X_0(p) : Y_{n'}(p) : Y_1(p)]$) lifts $(1 : t : z)$ to a place $p \in \widetilde{C}$ with $(Y_{n'}/X_0)(p) = t$ and $(Y_1/X_0)(p) = z$ finite — hence $p \in P_t$ (whether $X_0(p) \ne 0$ or $X_0(p) = 0$) and $z \in B_1(t) \cap K$, giving $S_1 = B_1(t) \cap K$ (with $|S_1| \le |B_1(t)| \le 2\Delta$, and also $|S_1| \le \deg_Z P_1 \le \Delta$).
- Step $i \ge 2$: Every $(\vec{y}, z) \in B_i(t) \cap K^i$ has $\vec{y} \in B_{i-1}(t) \cap K^{i-1} = S_{i-1}$ and satisfies $P_i(t, z) = 0$ and $P_{i, \gamma}(t, L_{i, \gamma}(\vec{y}, z)) = 0$ for all $\gamma \in \Gamma$. Conversely, suppose a candidate $w = (\vec{y}, z) \in S_{i-1} \times K$ is NOT in $B_i(t)$. What finite values can $z' \in \overline{K}$ satisfy $P_{i, \gamma}(t, z') = 0$? By properness of the projective closure $\widetilde{C} \to \overline{\pi_{L_{i,\gamma}}(C)}^{\mathrm{proj}} \subseteq \mathbb{P}^2$, every $(t, z') \in \overline{\pi_{L_{i,\gamma}}(C)}$ lifts to a place $p \in \widetilde{C}$ with $(Y_{n'}/X_0)(p) = t$ (so $p \in P_t$) and finite limit $(L_{i, \gamma}/X_0)(p) = z'$ — so either $Y_1/X_0, \dots, Y_i/X_0$ are all finite at $p$ (so $b := (Y_1/X_0, \dots, Y_i/X_0)(p) \in B_i(t)$, giving $z' = L_{i,\gamma}(b)$), OR $p \in \widetilde{C} \cap \{X_0 = 0\}$ has a pole in at least one $Y_j/X_0$ ($j \le i$) that cancels inside $\sum_{j=1}^i \gamma^{j-1} (Y_j/X_0)(p)$. For each of the $\le \delta$ places $p \in \widetilde{C} \cap \{X_0 = 0\}$, the lowest-valuation terms of $(Y_1/X_0, \dots, Y_i/X_0)$ at $p$ give a nonzero polynomial in $\gamma$ of degree $\le i - 1$, cancelling for at most $i - 1$ values of $\gamma$. And for each $b \in B_i(t)$, since $w \ne b$, $L_{i, \gamma}(w) = L_{i, \gamma}(b)$ holds for at most $i - 1$ values of $\gamma$. In total, at most $(|B_i(t)| + \delta)(i - 1) \le 3\Delta (n' - 2) < |\Gamma|$ values of $\gamma \in \Gamma$ can satisfy $P_{i, \gamma}(t, L_{i, \gamma}(w)) = 0$. Thus $w$ is rejected by at least one $\gamma \in \Gamma$, yielding $S_i = B_i(t) \cap K^i$ with $|S_i| \le 2\Delta$. $\square$

---

### Step 5: Selecting $t \in K$ Across Both Complexity Regimes
Recall from `prelim.tex` lines 380–384 that $|C(K)| > Q/9$ while $|C(K) \cap V(\tilde{f}_{n'})| \le \Delta \deg \tilde{f}_{n'} \le \Delta \deg f_n$.

- **Case A ($Q \le 10 \Delta \deg f_n$):** Iterate deterministically over all $t \in K$ (at most $10 \Delta \deg f_n$ choices).
- **Case B ($Q > 10 \Delta \deg f_n$):** The number of valid points is $|C(K) \setminus V(\tilde{f}_{n'})| > Q/9 - Q/10 = Q/90$. Since each $t \in K$ has at most $\delta \le \Delta$ points in $C(K)$, at least $Q / (90 \Delta)$ values of $t \in K$ lift via Lemma 4 to at least one $y \in C(K) \setminus V(\tilde{f}_{n'})$.
  - *Randomized (`ZPP`):* Sampling uniformly random $t \in K$ succeeds with probability $\ge 1/(90\Delta)$ per trial; finding all $K$-roots of $P_i(t, Z)$ via Cantor–Zassenhaus takes $\mathrm{poly}(\Delta, \log Q)$ per trial and evaluating $(f_1, \dots, f_n)$ on $S_{n'-1}$ takes $O(\Delta S)$ per trial, giving total expected time $\mathrm{poly}(n_{\mathrm{orig}}, \Delta, \deg f_n, S, \log Q)$.
  - *Deterministic (`FPT`):* Testing $t \in K$ with Berlekamp (for bounded $p = \mathrm{char}(K)$) takes $O(Q \cdot \mathrm{poly}(n', \Delta, p, \log Q) + Q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n)$ total time, and with Shoup (1990) for prime $Q = q$ takes $O(q^{3/2} \cdot \mathrm{poly}(n', \Delta, \log q) + q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n)$ total time (or $O(q^2 n' \Delta + q (n')^2 \Delta^4 + q \Delta S)$ elementary grid evaluation), plus $\mathrm{poly}(n_{\mathrm{orig}}, \Delta, \deg f_n, S, \log Q)$ precomputation. Here $S_{1..n-1}$ tests $f_1(x) = \dots = f_{n-1}(x) = 0$ on up to $|S_{n'-1}| \le 2\Delta$ lifted candidates per $t \in K$, while $f_n(x) \ne 0$ need only be evaluated on candidates already confirmed in $V(f_1, \dots, f_{n-1}) \cap C(K)$ (which must succeed within the first $\Delta \deg f_n + 1$ points of $C(K)$ by $|C(K) \cap V(f_n)| \le \Delta \deg f_n$, or else all $x \in S_{n'-1}$ can be tested in $O(Q \Delta S)$ overall).

In both cases, directly testing $f_1(x) = \dots = f_{n-1}(x) = 0$ and $f_n(x) \ne 0$ on $x = \xi + B y$ guarantees zero error. $\square$

---

## Verification

Exact finite-field verification script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/hirahara-2611.26273-keep-all-but-one/verify.py) (zero float literals, zero `float(...)`, zero `/` division) runs the full pipeline (single-pass linear elimination, Jacobian pivot, Hensel lifting, minimal bivariate curve polynomials, moment-curve projection fiber reconstruction, and Cantor–Zassenhaus over both $\mathbb{F}_p$ and $\mathbb{F}_{2^{12}}$) and passes all 8 suites (`PASS`, including partial Step 1 linear elimination $n = 3 \to n' = 2$ and finite-$T$ pole cancellation at infinity).

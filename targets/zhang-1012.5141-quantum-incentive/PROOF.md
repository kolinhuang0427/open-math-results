# Asymptotic Quantum Incentive Bounds (Item 2 of `zhang-1012.5141-quantum-incentive`)

- **Target:** `zhang-1012.5141-quantum-incentive` (Shengyu Zhang, *"Quantum Strategic Game Theory"*, `arXiv:1012.5141v2`, *ITCS 2012*, pp. 39–59, `doi:10.1145/2090236.2090241`, §Concluding remarks, Item 1, `QSGT.tex` L995).
- **Exact Scope:** This proof **completely settles the multiplicative asymptotic order** $m^*(n) = \Theta(n)$ (closing Zhang's gap $[n^{\log_2(3)-1}, n]$ to a constant factor $4$) and **exponentially improves the additive lower bound** from $1 - O((\log\log n)^2/\log n)$ to $1 - O(n^{-1/2})$ (ruling out any $1 - \omega(n^{-1/2})$ upper bound), both achieved at $A = I_n$ (and Theorem A even for the symmetric game $(I_n, I_n)$).
- **Non-Claims / Remaining Open Sub-Questions:** Sub-questions (1) optimality of $(I_n, J_n)$, (3) complexity of fixed $(A, B)$, and (4) exact values for $n = 3, 4, 5$ remain **open**, as do the multiplicative constant in $[1/4, 1]$ and additive gap in $[1/n, 3/\sqrt{n}]$ (along $n = q^2$).
- **Prior-Work Check:** A full `71/71` OpenAlex citation sweep (recorded in the target's 2026-12-31 novelty receipts) found no prior resolution; `10.1007/s11128-026-05436-2` / `arXiv:2608.04973` and `10.21248/gups.100810` were verified disjoint. Note paywalled PDFs (*ITCS 2012* VoR, Stogiannos 2026, Wei–Zhang 2017, SSRN 5080146) remain flagged as standard unread residuals.

---

## Definitions (`QSGT.tex` §3.3, L515–534)

For a $[0, 1]$-normalized $n \times n$ bimatrix game $(A, B)$ with $A = [a_{ij}]$, a distribution $p = [p_{ij}]$ ($p_{ij} \ge 0$, $\sum_{i,j} p_{ij} = 1$) is a classical correlated equilibrium (CE) if for all $i, i' \in [n]$, $\sum_j a_{ij} p_{ij} \ge \sum_j a_{i'j} p_{ij}$ (and symmetrically for Player 2 with $B$; vacuous when $B = J_n$). Writing $|\sqrt{p_j}\rangle := \sum_i \sqrt{p_{ij}}|i\rangle$, Player 1's classical payoff is $u_1(p) = \sum_{i,j} a_{ij} p_{ij}$, and under a local CPTP deviation / POVM $\{E_i \succeq 0 : \sum_i E_i = I_n\}$ on $|\psi(p)\rangle = \sum_{i,j} \sqrt{p_{ij}}|i, j\rangle$, Player 1's quantum payoff is $u_1(\Phi(|\psi(p)\rangle)) = \sum_{i,j} a_{ij} \langle \sqrt{p_j}|E_i|\sqrt{p_j}\rangle$. Denote by $a^*(n)$ and $m^*(n)$ the suprema over all $(A, B, p, \{E_i\})$ of $u_1(\Phi(|\psi(p)\rangle)) - u_1(p)$ and $u_1(\Phi(|\psi(p)\rangle)) / u_1(p)$ respectively. By Zhang (`QSGT.tex` Theorem 1.1(2), L235–242; Theorems 3.6–3.7, L730–737), $a^*(n) \le 1 - 1/n$ and $m^*(n) \le n$.

---

## Theorem A (Tight Order $m^*(n) = \Theta(n)$, Even for Symmetric $(I_n, I_n)$)

For every integer $m \ge 2$, let $n = 2^{2m} - 1$ and $s = 2^{2m-1} - 1$. There exist a classical CE $p$ of the symmetric $[0, 1]$-normalized game $(I_n, I_n)$ (hence also of $(I_n, J_n)$) and an exact rational orthogonal matrix $W \in O(n, \mathbb{Q})$ (projective measurement $E_u = |w_u\rangle\langle w_u|$) such that
$$u_1(p) = \frac{1}{s}, \qquad u_1(W|\psi(p)\rangle) = \frac{s}{(2^m - 1)^2}, \qquad \frac{u_1(W|\psi(p)\rangle)}{u_1(p)} = \frac{s^2}{(2^m - 1)^2} > \frac{n}{4}.$$
For every integer $n \ge 15$, $m^*(n) > (n - 3)/16$ (even for symmetric $(I_n, I_n)$); for $(I_n, J_n)$ and every $n \ge 7$, $m^*(n) > (n - 3)/8$.

**Proof.** Index rows and columns by $\mathbb{F}_2^{2m} \setminus \{0\}$ ($n = 2^{2m} - 1$). Equip $\mathbb{F}_2^{2m}$ with the non-degenerate alternating bilinear form $\omega(u, v) = \sum_{r=1}^m (u_{2r-1} v_{2r} + u_{2r} v_{2r-1}) \bmod 2$, and set $H_{u, v} := \mathbf{1}_{\omega(u, v) = 0}$.

1. **Incidence matrix identities:** Since $\omega(u, v) = \omega(v, u)$ and $\omega(u, u) = 0$ over $\mathbb{F}_2$, we have $H = H^{\mathsf{T}}$ and $H_{u, u} = 1$ for all $u$. For each $u \neq 0$, the linear functional $\omega(u, \cdot)$ is nonzero, so $\{v \neq 0 : \omega(u, v) = 0\}$ has size $s = 2^{2m-1} - 1$ (every row and column sum equals $s$). For distinct $u, u' \neq 0$, non-degeneracy implies $\omega(u, \cdot)$ and $\omega(u', \cdot)$ are linearly independent over $\mathbb{F}_2$ (as $\omega(u + u', \cdot) \neq 0$), so their common kernel has dimension $2m - 2$ and contains $\lambda = 2^{2m-2} - 1$ nonzero vectors. Therefore
   $$H^2 = (s - \lambda) I_n + \lambda J_n, \qquad s - \lambda = 2^{2m-2}.$$
2. **CE validity and classical payoff:** Set $p_{u, v} := H_{u, v}/(ns) \ge 0$. Then $\sum_{u,v} p_{u,v} = ns/(ns) = 1$. For $A = I_n$, Player 1's CE inequality $\sum_v \delta_{uv} p_{uv} \ge \sum_v \delta_{u'v} p_{uv}$ is $p_{u, u} \ge p_{u, u'}$, which holds because $p_{u, u} = 1/(ns)$ and $p_{u, u'} \in \{0, 1/(ns)\}$. Since $H = H^{\mathsf{T}}$, Player 2's CE inequalities for $B = I_n$ hold identically. Moreover $u_1(p) = \sum_u p_{u,u} = n/(ns) = 1/s$.
3. **Exact rational orthogonal matrix $W \in O(n, \mathbb{Q})$:** Put $a := 2^{-(m-1)}$ and $b := (1 - as)/n \in \mathbb{Q}$, and define $W := a H + b J_n$. Then $W = W^{\mathsf{T}}$, $W \mathbf{1} = (as + bn)\mathbf{1} = \mathbf{1}$, and on the invariant subspace $\mathbf{1}^\perp$ we have $J_n|_{\mathbf{1}^\perp} = 0$, hence $W|_{\mathbf{1}^\perp} = a H|_{\mathbf{1}^\perp}$ and
   $$W^2|_{\mathbf{1}^\perp} = a^2 (s - \lambda) I_{\mathbf{1}^\perp} = 2^{-2(m-1)} \cdot 2^{2m-2} I_{\mathbf{1}^\perp} = I_{\mathbf{1}^\perp}.$$
   Since $\mathbb{R}^n = \mathrm{span}(\mathbf{1}) \oplus \mathbf{1}^\perp$ orthogonally, $W W^{\mathsf{T}} = W^2 = I_n$. Thus $\{E_u = |w_u\rangle\langle w_u|\}$ (where $|w_u\rangle$ is the $u$-th row of $W$) is a valid projective POVM.
4. **Quantum payoff and ratio:** Because $H_{v, u} \in \{0, 1\}$, we have $\sqrt{p_{v, u}} = H_{v, u}/\sqrt{ns}$. Thus for every $u$,
   $$(W \sqrt{p_u})_u = \frac{1}{\sqrt{ns}} \sum_v (a H_{u, v} + b) H_{v, u} = \frac{s(a + b)}{\sqrt{ns}},$$
   using $(H^2)_{u,u} = s$ and $(J_n H)_{u,u} = s$. Simplifying $a + b$:
   $$a + b = \frac{a(n - s) + 1}{n} = \frac{2^{-(m-1)} \cdot 2^{2m-1} + 1}{2^{2m} - 1} = \frac{2^m + 1}{(2^m + 1)(2^m - 1)} = \frac{1}{2^m - 1}.$$
   Hence
   $$u_1(W|\psi(p)\rangle) = \sum_u (W\sqrt{p_u})_u^2 = n \cdot \frac{s^2}{ns(2^m - 1)^2} = \frac{s}{(2^m - 1)^2},$$
   so the multiplicative incentive is $s^2 / (2^m - 1)^2$. Since $2s = 2^{2m} - 2$,
   $$4s^2 - n(2^m - 1)^2 = (2^{2m} - 2)^2 - (2^{2m} - 1)(2^{2m} - 2^{m+1} + 1) = 2^{m+1}(2^{2m} - 2^{m+1} - 1) + 5 > 0$$
   for all $m \ge 2$ (as $2^{2m} - 2^{m+1} - 1 = 2^{m+1}(2^{m-1} - 1) - 1 \ge 7$), giving $s^2/(2^m - 1)^2 > n/4$.
5. **General $n \ge 15$:** Let $m = \lfloor \frac{1}{2}\log_2(n+1)\rfloor \ge 2$ and $n_0 = 2^{2m} - 1 \le n$. Zero-pad $p^{(0)}$ into the top-left $n_0 \times n_0$ block of $p$ (zeros elsewhere), set $E_u = \mathrm{diag}(E_u^{(0)}, 0)$ for $u < n_0$, $E_{n_0} = \mathrm{diag}(E_{n_0}^{(0)}, I_{n - n_0})$, and $E_u = 0$ for $u > n_0$. CE constraints hold ($0 \ge 0$ for padded rows/cols, and $p_{u,u}^{(0)} \ge 0$ for $u \le n_0$), $\{E_u\}$ is a valid POVM, and both payoffs are unchanged. Since $n_0 + 1 > (n + 1)/4$, we get $m^*(n) > n_0/4 > (n - 3)/16$.
6. **Remark on $(I_n, J_n)$ for all $n \ge 7$:** For any $k \ge 3$, let $H_0$ be the point–hyperplane incidence matrix of $\mathrm{PG}(k-1, 2)$ ($n_0 = 2^k - 1$, $s = 2^{k-1} - 1$, $\lambda = 2^{k-2} - 1$). Because $H_0$ is $s$-regular, Hall's marriage theorem yields a column permutation $H$ with $H_{ii} = 1$ for all $i$ and $H H^{\mathsf{T}} = H_0 H_0^{\mathsf{T}} = 2^{k-2} I_{n_0} + (2^{k-2}-1) J_{n_0}$. Setting $G = \frac{1}{s} H H^{\mathsf{T}} = s P_0 + \frac{n_0 - s}{n_0 - 1} P_\perp$ and $E_i = G^{-1/2}|v_i\rangle\langle v_i|G^{-1/2}$ (with $|v_i\rangle = H_{\cdot,i}/\sqrt{s}$) yields $u_1(\Phi) = \frac{s}{(2^{k/2}-1)^2} > \frac{1}{2}$ (as $2s - (2^{k/2}-1)^2 = 2^{k/2+1} - 3 > 0$ for all $k \ge 2$), hence $m^*(n_0) > s/2 = (n_0 - 1)/4$. Zero-padding from $n_0 = 2^{\lfloor \log_2(n+1)\rfloor} - 1 > (n-1)/2$ yields $m^*(n) > (n - 3)/8$ for all $n \ge 7$. $\square$

---

## Theorem B (Additive Bound $a^*(n) > 1 - 6/\sqrt{n}$ for All $n \ge 4$)

For every prime $q$, let $n = q^2$. There exist a classical CE $p$ of $(I_n, J_n)$ and a valid POVM $\{E_i\}_{i=1}^n$ such that
$$u_1(p) = \frac{1}{q}, \qquad u_1(\Phi(|\psi(p)\rangle)) = \left(1 - \frac{1}{q} + \frac{1}{q^{3/2}}\right)^2, \qquad u_1(\Phi(|\psi(p)\rangle)) - u_1(p) > 1 - \frac{3}{\sqrt{n}}.$$
Consequently, for every integer $n \ge 4$, $a^*(n) > 1 - 6/\sqrt{n}$ (which is strictly positive for $n \ge 37$ and vacuous for $n = 4..36$, where $a^*(n) \ge 0$ holds trivially).

**Proof.** Index rows by $(x, y) \in \mathbb{F}_q^2$ and columns by $(a, c) \in \mathbb{F}_q^2$, and set $H_{(x, y), (a, c)} := \mathbf{1}_{y - c \equiv a(x - a) \pmod q}$.

1. **Combinatorial identities:** On the diagonal $(x, y) = (a, c)$, both sides equal $0$, so $H_{(a, c), (a, c)} = 1$. For fixed $(a, c)$ and each $x \in \mathbb{F}_q$, there is a unique $y = c + a(x - a) \bmod q$ (column weight $q$); for fixed $(x, y)$ and each $a \in \mathbb{F}_q$, there is a unique $c = y - a(x - a) \bmod q$ (row weight $q$). For distinct $(x, y), (x', y') \in \mathbb{F}_q^2$, a column $(a, c)$ satisfies both equations iff $c \equiv y - a(x - a) \pmod q$ and $a(x' - x) \equiv y' - y \pmod q$; since $q$ is prime, this has exactly $1$ solution $a$ if $x \neq x'$ and $0$ solutions if $x = x'$ (as $y' \neq y$). Thus
   $$H H^{\mathsf{T}} = q I_{q^2} - I_q \otimes J_q + J_{q^2}.$$
2. **CE validity:** Set $p := H/q^3$. Then $p_{ij} \ge 0$, $\sum_{i,j} p_{ij} = 1$, $p_{ii} = 1/q^3 \ge p_{i,i'} \in \{0, 1/q^3\}$ (valid CE for $(I_n, J_n)$), and $u_1(p) = q^2/q^3 = 1/q$.
3. **Explicit POVM:** Define $|v_j\rangle := H_{\cdot, j}/\sqrt{q}$ so $|\sqrt{p_j}\rangle = |v_j\rangle/q$, and let
   $$G := \sum_{j=1}^{q^2} |v_j\rangle\langle v_j| = \frac{1}{q} H H^{\mathsf{T}} = q P_0 + 0 \cdot P_1 + 1 \cdot P_2,$$
   where $P_0 := \frac{1}{q^2} J_{q^2}$, $P_1 := \frac{1}{q}(I_q \otimes J_q) - P_0$, and $P_2 := I_{q^2} - \frac{1}{q}(I_q \otimes J_q)$ are mutually orthogonal projections summing to $I_{q^2}$. Because each column $(a, c)$ has exactly $1$ entry in each block $\{x\} \times \mathbb{F}_q$, we have $(I_q \otimes J_q) H = J_{q^2}$, hence $P_1 H = 0$ and $P_1 |v_j\rangle = 0$ for all $j$. Setting $G^{+1/2} := q^{-1/2} P_0 + P_2$ and
   $$E_i := G^{+1/2} |v_i\rangle\langle v_i| G^{+1/2} + \frac{1}{q^2} P_1,$$
   we have $E_i \succeq 0$ and $\sum_{i=1}^{q^2} E_i = G^{+1/2} G G^{+1/2} + P_1 = P_0 + P_2 + P_1 = I_{q^2}$.
4. **Payoff calculation:** Since $P_1 |v_i\rangle = 0$, $\langle v_i | P_0 | v_i \rangle = \frac{1}{q^2}(\sqrt{q})^2 = \frac{1}{q}$, and $\langle v_i | P_2 | v_i \rangle = \|v_i\|^2 - \frac{1}{q} = 1 - \frac{1}{q}$, we obtain
   $$\langle v_i | G^{+1/2} | v_i \rangle = \frac{1}{q^{3/2}} + 1 - \frac{1}{q},$$
   and hence (using $P_1 |v_i\rangle = 0$):
   $$u_1(\Phi(|\psi(p)\rangle)) = \frac{1}{q^2} \sum_{i=1}^{q^2} \langle v_i | G^{+1/2} | v_i \rangle^2 = \left(1 - \frac{1}{q} + \frac{1}{q^{3/2}}\right)^2 = 1 - \frac{2}{q} + \frac{2(q - 1)}{q^{5/2}} + \frac{1}{q^2} + \frac{1}{q^3} > 1 - \frac{2}{q}.$$
   Subtracting $u_1(p) = 1/q$ yields $a^*(q^2) > 1 - 3/q = 1 - 3/\sqrt{n}$.
5. **General $n \ge 4$:** Set $r = \lfloor \sqrt{n} \rfloor \ge 2$. Taking $q = 2$ for $r = 2$, $q = 3$ for $r = 3$, and for $r \ge 4$ a prime $q$ with $\lfloor r/2 \rfloor < q < 2\lfloor r/2 \rfloor \le r$ (Bertrand's postulate), we have $q^2 \le r^2 \le n$ and $q \ge \lfloor r/2 \rfloor + 1 \ge (r + 1)/2 > \sqrt{n}/2$ (for $r = 2$, $n \le 8$ so $q = 2 > \sqrt{8}/2$). Zero-padding from $q^2$ to $n$ gives $a^*(n) \ge a^*(q^2) > 1 - 3/q > 1 - 6/\sqrt{n}$. $\square$

---

## Independent Zero-Float Verification

Script: target-local [verify.py](verify.py) (`PYTHONHASHSEED=1 .venv/bin/python -B -W error -u verify.py`, `RC=0`, inline AST audit confirming zero float/complex/`ast.Div`, pure `Fraction` and exact $\mathbb{Q}(\sqrt{q})$ arithmetic):
- **Theorem A:** directly verified $H = H^{\mathsf{T}}$, $\mathrm{diag}(H) = \mathbf{1}$, $H^2 = (s-\lambda)I + \lambda J$, CE conditions, $W W^{\mathsf{T}} = I_n$, $u_1(p)$, $u_1(W|\psi(p)\rangle)$, and $\mathrm{mul} > n/4$ at $m = 2$ ($n=15, \mathrm{mul}=49/9$) and $m = 3$ ($n=63, \mathrm{mul}=961/49$), plus the explicit $\mathrm{PG}(k-1, 2)$ matrices ($k = 3, 4, 5$) and the rational/general-$n$ bounds for all $m = 2..50$ ($n = 15..5000$ symmetric, $n = 7..5000$ $\mathrm{PG}$, $n = 4..5000$ AG).
- **Theorem B:** directly verified $\mathrm{diag}(H) = \mathbf{1}$, row/col sums $q$, CE conditions, $H H^{\mathsf{T}} = q I_{q^2} - I_q \otimes J_q + J_{q^2}$, $P_1 H = 0$, $\sum_i E_i = I_{q^2}$, exact $\mathbb{Q}(\sqrt{q})$ payoff, and $\mathrm{add} > 1 - 3/q$ at $q \in \{2, 3, 5, 7\}$.
- Output: `ALL_EXACT_CHECKS_PASS`.

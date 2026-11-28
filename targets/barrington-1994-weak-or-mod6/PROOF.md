# Polynomial Upper Bounds on the Weak Degree-$d$ Representation of $\mathrm{OR}_n$ Modulo Any Composite $m$

## Primary Source & Scope

- **Primary Source:** Holden Lee, *"Quadratic polynomials of small modulus cannot represent OR"*, `arXiv:1509.08896v2` (`or_poly.tex`, lines 65–74 and Section 6), advancing the classical problem of Barrington–Beigel–Rudich (STOC 1992 / *Comput. Complexity* 4, 1994) and Tardos–Barrington (ISTCS 1995 / *Comput. Complexity* 7, 1998).
- **Verbatim Theorem 1.2 (`thm:main`) & Conjecture (`arXiv:1509.08896v2`, `or_poly.tex`, lines 65–74):**
  > **Theorem 1.2.** There exists a constant $C$ such that the following holds. If $m$ has $d$ prime factors, counted with multiplicity, and the quadratic polynomial $f \in \mathbb{Z}_m[x_1,\ldots,x_n]$ weakly represents $\mathrm{OR}_n$ modulo $m$, then
  > $$n \le m^{Cd} \le m^{C\lg m}.$$
  > We conjecture that the correct upper bound is $n = O(m)$, or at the very least, we have $n = O(m^C)$.
- **Exact Definition (`arXiv:1509.08896v2`, Definition 1.1 `df:1`):** Let $B = \{0, 1\}$. A polynomial $f \in \mathbb{Z}_m[x_1, \ldots, x_n]$ *weakly represents* $\mathrm{OR}_n : B^n \to B$ modulo $m$ if there exists a partition $\mathbb{Z}_m = A \cup A^c$ such that for all $x \in B^n$, $f(x) \in A \iff x = \mathbf{0}$. Denote by $n_{\max}(d, m)$ the largest integer $n$ admitting a polynomial $f \in \mathbb{Z}_m[x_1, \dots, x_n]$ of degree at most $d$ that weakly represents $\mathrm{OR}_n$ modulo $m$.

### Summary of What Is Proved vs. What Remains Open

**What is established here (unconditionally for all integers $m \ge 2$):**
1. **Settlement of Holden Lee's polynomial conjecture $n_{\max}(2, m) = O(m^C)$** (`arXiv:1509.08896v2`, line 74), improving Lee's quasipolynomial $m^{C\lg m}$ bound to nearly quadratic in $m$:
   - **Theorem 1 (Elementary Universal Cubic-Log Bound):** $n_{\max}(2, m) \le \sum_{k=1}^{m-1} D(\mathbb{Z}_m^k) \le m(m-1) + \frac{1}{2}m(m-1)(m-2)\ln m = O(m^3 \log m)$ for every $m \ge 2$, via a 10-line greedy block-orthogonalization proof requiring no prime factorization or exponential sums.
   - **Theorem 2 (Sharpened Nearly Quadratic Bound):** For every integer $m \ge 2$ with maximal coprime prime-power factorization $m = q_1 q_2 \cdots q_r$ ($q_1 > q_2 > \dots > q_r \ge 2$):
     - If $r = 1$ ($m = q_1$ is a prime power): $n_{\max}(2, m) = 2(m - 1)$ (tight; self-contained Lucas proof).
     - If $r = 2$ ($m = q_1 q_2$, $q_1 > q_2 \ge 2$): $n_{\max}(2, m) \le (q_1 - 1)(2q_2 - 1)(q_2 + 1) + 2q_2 - 2 < 2(q_2 + 1)m < 3m^{3/2}$; in particular, for $m = 2q_1$ ($q_1$ odd prime power), $n_{\max}(2, m) \le 4m - 5$ (linear in $m$, settling even the strong $O(m)$ bound on this infinite family).
     - For **all** integers $m \ge 2$ (including $r \ge 3$):
       $$n_{\max}(2, m) \;\le\; 6 m^2 (\ln m + 1)^2 \;=\; O\big(m^2 (\log m)^2\big).$$
2. **Theorem 3 (Polynomial Bound for Every Fixed Degree $d \ge 1$):** Answering the open direction of Holden Lee (`arXiv:1509.08896v2`, Section 6), for every fixed degree $d \ge 1$ and every integer $m \ge 2$,
   $$n_{\max}(d, m) \;<\; \big(m(1 + \ln m)\big)^{\alpha_d} \;=\; m^{O_d(1)},$$
   where $\alpha_1 = 1$ and $\alpha_d = d\alpha_{d-1} + 1 < (e - 1)\,d!$. Previously, for $d \ge 3$ and composite $m$, only the Tardos–Barrington bound $n_{\max}(d, m) \le 2^{O(q\, d^{r-1})}$ (exponential in $m^{\Omega(1/\log\log m)}$ and super-polynomial in $m$) was known.

**What is NOT established:**
- Holden Lee's stronger linear conjecture $n_{\max}(2, m) = O(m)$ (and the sharp constant $n_{\max}(2, m) = 2(m-1)$) for general composite $m$ with $r \ge 2$ and $\min(q_1, q_2) \to \infty$ remains open (we establish linear $O(m)$ only for prime powers and $m = 2q_1$, and $O(m^2 (\log m)^2)$ universally).
- The original Barrington–Beigel–Rudich (1994) / Tardos–Barrington (1998) fixed-$m$, growing-$d$ gap $\Omega_m((\log n)^{1/(r-1)}) \le \Delta(\mathrm{OR}_n, m) \le O(n^{1/r})$ remains open (since the exponent $\alpha_d$ in Theorem 3 grows as $\Theta(d!)$ with $d$).

---

## 1. Preliminaries & Reduction to 1-Sided Multilinear Polynomials

**Lemma 1 (1-Sided Multilinear Reduction).**
*If a polynomial $f \in \mathbb{Z}_m[x_1, \dots, x_n]$ of degree $\le d$ weakly represents $\mathrm{OR}_n$ modulo $m$, then there exists a multilinear polynomial $\tilde{f}(x) = \sum_{1 \le |I| \le d} c_I \prod_{i \in I} x_i \in \mathbb{Z}_m[x_1, \dots, x_n]$ with $\tilde{f}(\mathbf{0}) = 0$ such that $\tilde{f}(x) \not\equiv 0 \pmod m$ for every $x \in B^n \setminus \{\mathbf{0}\}$.*

*Proof.* By Definition 1.1, $f(\mathbf{0}) \in A$ and $f(x) \in A^c$ for all $x \in B^n \setminus \{\mathbf{0}\}$, so in particular $f(x) \not\equiv f(\mathbf{0}) \pmod m$ for all $x \in B^n \setminus \{\mathbf{0}\}$. Let $g(x) := f(x) - f(\mathbf{0})$, which has degree $\le d$, satisfies $g(\mathbf{0}) = 0$, and is nonzero mod $m$ on $B^n \setminus \{\mathbf{0}\}$. Replacing every positive power $x_i^k$ ($k \ge 1$) in $g$ by $x_i$ does not change the value of $g$ at any $x \in B^n$ (since $0^k = 0$ and $1^k = 1$), does not increase the degree, and produces the desired multilinear polynomial $\tilde{f}$. $\square$

For a multilinear quadratic polynomial $f(x) = \sum_{i=1}^n a_i x_i + \sum_{1 \le i < j \le n} c_{ij} x_i x_j \in \mathbb{Z}_m[x_1, \dots, x_n]$, extend $c$ symmetrically by setting $c_{ji} := c_{ij}$ for $i < j$ and $c_{ii} := 0$. For any subset $S \subseteq [n] := \{1, \dots, n\}$, denote by $\mathbf{1}_S \in B^n$ its indicator vector, so
$$f(\mathbf{1}_S) = \sum_{i \in S} a_i + \sum_{\substack{\{i,j\} \subseteq S \\ i < j}} c_{ij} \pmod m.$$
For any two disjoint subsets $A, B \subseteq [n]$, define their **bilinear cross-sum**
$$C(A, B) \;:=\; \sum_{i \in A} \sum_{j \in B} c_{ij} \in \mathbb{Z}_m.$$

**Lemma 2 (Block Decomposition Identity for Quadratics).**
*For any pairwise disjoint subsets $B_1, \dots, B_K \subseteq [n]$ and any subset $T \subseteq [K]$,*
$$f\!\left(\mathbf{1}_{\bigsqcup_{u \in T} B_u}\right) \;\equiv\; \sum_{u \in T} f(\mathbf{1}_{B_u}) \;+\; \sum_{\substack{u, v \in T \\ u < v}} C(B_u, B_v) \pmod m.$$
*Moreover, for any $A \subseteq [n]$ disjoint from $\bigsqcup_{u \in T} B_u$, $C\!\left(A, \bigsqcup_{u \in T} B_u\right) = \sum_{u \in T} C(A, B_u)$.*

*Proof.* Every vertex $i \in \bigsqcup_{u \in T} B_u$ lies in a unique block $B_u$, and every unordered pair $\{i, j\} \subseteq \bigsqcup_{u \in T} B_u$ either lies inside a single block $B_u$ (contributing to $f(\mathbf{1}_{B_u})$) or has endpoints in two distinct blocks $B_u, B_v$ with $u < v$ (contributing to $C(B_u, B_v)$). Additivity of $C(A, \cdot)$ on disjoint unions is immediate from the definition. Note that no division by $2$ is used; the identity holds identically over $\mathbb{Z}_m$ for every $m \ge 2$. $\square$

### External Classical Result Used (Davenport Constant Upper Bound)

For a finite abelian group $G$ (written additively), its **Davenport constant** $D(G)$ is the smallest positive integer $D$ such that every sequence $(g_1, \dots, g_D)$ of length $D$ in $G$ contains a **nonempty** subsequence with sum $0$ (i.e., $\exists \emptyset \neq I \subseteq [D]$ with $\sum_{i \in I} g_i = 0$). Note that:
1. $D(\mathbb{Z}_m) = m$ (elementary: the $m+1$ prefix sums $s_0 = 0, s_1, \dots, s_m \in \mathbb{Z}_m$ must repeat by pigeonhole, $s_a = s_b$ for some $0 \le a < b \le m$, giving $\sum_{i=a+1}^b g_i = 0$).
2. Monotonicity: if $H \le G$ is a subgroup, then $D(H) \le D(G)$ (every sequence in $H$ is a sequence in $G$).
3. **Theorem (van Emde Boas–Kruyswijk 1969; Meshulam 1990; Alford–Granville–Pomerance 1994, Theorem 1.1; Gao–Geroldinger 2006, Theorem 3.6; also cited as Theorem 3.5 `thm:davenport` in Holden Lee `arXiv:1509.08896v2`):** For every nontrivial finite abelian group $G$ with exponent $\exp(G)$ (the maximal order of an element in $G$),
   $$D(G) \;\le\; \exp(G)\!\left(1 + \ln\frac{|G|}{\exp(G)}\right). \tag{$\star$}$$
   *(Equivalently, in Holden Lee's notation $d(G) = D(G) - 1$, $d(G) \le (\exp(G) - 1) + \exp(G)\ln(|G|/\exp(G))$.)*

---

## 2. Theorem 1: Ten-Line Universal $O(m^3 \log m)$ Upper Bound

**Theorem 1.** *For every integer $m \ge 2$,*
$$n_{\max}(2, m) \;\le\; \sum_{k=1}^{m-1} D(\mathbb{Z}_m^k) \;\le\; m(m - 1) + \frac{m(m - 1)(m - 2)}{2}\ln m \;=\; O(m^3 \log m).$$

*Proof.* Let $f \in \mathbb{Z}_m[x_1, \dots, x_n]$ be a multilinear quadratic polynomial with $f(\mathbf{0}) = 0$ (Lemma 1), and suppose
$$n \;\ge\; 1 + \sum_{k=1}^{m-1} D(\mathbb{Z}_m^k).$$
We greedily construct $m$ pairwise disjoint nonempty subsets $B_1, B_2, \dots, B_m \subseteq [n]$ such that
$$|B_1| = 1, \qquad |B_v| \le D(\mathbb{Z}_m^{v-1}) \quad (2 \le v \le m), \qquad\text{and}\qquad C(B_u, B_v) \equiv 0 \pmod m \quad (1 \le u < v \le m).$$
Set $B_1 := \{1\}$. Suppose $B_1, \dots, B_{v-1}$ ($2 \le v \le m$) have been constructed, and let $U_v := [n] \setminus (B_1 \cup \dots \cup B_{v-1})$. By the size bounds on $B_1, \dots, B_{v-1}$,
$$|U_v| \;=\; n - \sum_{u=1}^{v-1} |B_u| \;\ge\; n - \left(1 + \sum_{k=1}^{v-2} D(\mathbb{Z}_m^k)\right) \;\ge\; \sum_{k=v-1}^{m-1} D(\mathbb{Z}_m^k) \;\ge\; D(\mathbb{Z}_m^{v-1}).$$
Choose any subset $W_v \subseteq U_v$ of size $D(\mathbb{Z}_m^{v-1})$. To each $j \in W_v$, assign the vector
$$w_j \;:=\; \big(C(B_1, \{j\}),\; C(B_2, \{j\}),\; \dots,\; C(B_{v-1}, \{j\})\big) \;\in\; \mathbb{Z}_m^{v-1}.$$
By definition of $D(\mathbb{Z}_m^{v-1})$, there exists a nonempty subset $B_v \subseteq W_v \subseteq U_v$ such that $\sum_{j \in B_v} w_j = \mathbf{0} \in \mathbb{Z}_m^{v-1}$. Thus $|B_v| \le |W_v| = D(\mathbb{Z}_m^{v-1})$, $B_v$ is disjoint from $B_1, \dots, B_{v-1}$, and for every $1 \le u < v$,
$$C(B_u, B_v) = \sum_{j \in B_v} C(B_u, \{j\}) \equiv 0 \pmod m.$$

After constructing $B_1, \dots, B_m$, consider the $m$-element sequence $\big(f(\mathbf{1}_{B_1}), \dots, f(\mathbf{1}_{B_m})\big)$ in $\mathbb{Z}_m$. Since $D(\mathbb{Z}_m) = m$, there exists a nonempty subset $T \subseteq [m]$ with $\sum_{u \in T} f(\mathbf{1}_{B_u}) \equiv 0 \pmod m$. Let $S := \bigsqcup_{u \in T} B_u \subseteq [n]$. Because $T \ne \emptyset$ and every $B_u \ne \emptyset$, we have $S \ne \emptyset$ (so $\mathbf{1}_S \in B^n \setminus \{\mathbf{0}\}$), and by Lemma 2,
$$f(\mathbf{1}_S) \;\equiv\; \sum_{u \in T} f(\mathbf{1}_{B_u}) + \sum_{\substack{u, v \in T \\ u < v}} C(B_u, B_v) \;\equiv\; 0 + 0 \;=\; 0 \pmod m.$$
Hence $f$ cannot weakly represent $\mathrm{OR}_n \pmod m$, proving $n_{\max}(2, m) \le \sum_{k=1}^{m-1} D(\mathbb{Z}_m^k)$. Finally, applying $(\star)$ to $G = \mathbb{Z}_m^k$ (which has $\exp(G) = m$ and $|G| = m^k$) gives $D(\mathbb{Z}_m^k) \le m(1 + (k - 1)\ln m)$, and summing over $k = 1, \dots, m - 1$ yields
$$n_{\max}(2, m) \;\le\; \sum_{k=1}^{m-1} m\big(1 + (k - 1)\ln m\big) \;=\; m(m - 1) + \frac{m(m - 1)(m - 2)}{2}\ln m. \qquad \square$$

*(Remark: For $m = 2$, Theorem 1 gives $n_{\max}(2, 2) \le D(\mathbb{Z}_2) = 2$, which is exact.)*

---

## 3. Self-Contained Prime-Power Simultaneous Zero Lemma

To tighten Theorem 1 from $O(m^3 \log m)$ to $O(m^2 (\log m)^2)$ (and $O(m^{3/2})$ for products of two prime powers), we first give a completely self-contained proof of the prime-power simultaneous zero theorem over $B^N$ (originally due to Schanuel 1974 / Brink 2011; folklore for $s = 1$).

**Lemma 3 (Prime-Power Simultaneous Zero Lemma).**
*Let $q = p^a$ be a prime power ($p$ prime, $a \ge 1$), and let $P_1, \dots, P_s \in \mathbb{Z}_q[x_1, \dots, x_N]$ be polynomials of degree at most $d_1, \dots, d_s$ (with integers $d_1, \dots, d_s \ge 1$; any $P_\ell$ may be identically zero) satisfying $P_1(\mathbf{0}) \equiv \dots \equiv P_s(\mathbf{0}) \equiv 0 \pmod q$. If*
$$N \;>\; (q - 1)\sum_{\ell=1}^s d_\ell,$$
*then there exists $x \in B^N \setminus \{\mathbf{0}\}$ such that $P_1(x) \equiv \dots \equiv P_s(x) \equiv 0 \pmod q$.*

*Proof.* Reducing each $P_\ell$ modulo $x_i^2 - x_i$ and lifting each coefficient into $\{0, 1, \dots, q - 1\} \subset \mathbb{Z}_{\ge 0}$, we obtain multilinear polynomials $\widetilde{P}_\ell(x) = \sum_{t=1}^{L_\ell} c_{\ell, t} M_{\ell, t}(x) \in \mathbb{Z}_{\ge 0}[x_1, \dots, x_N]$ agreeing with $P_\ell$ mod $q$ on $B^N$, with zero constant term ($1 \le \deg(M_{\ell, t}) \le d_\ell$) and $c_{\ell, t} \in \{0, \dots, q - 1\}$ (if $P_\ell \equiv 0 \pmod q$ on $B^N$, then $L_\ell = 0$ and $\widetilde{P}_\ell \equiv 0$). For every $x \in B^N$, $\widetilde{P}_\ell(x)$ is a non-negative integer.

Write any integer $M \ge 0$ in base $p$ as $M = \sum_{j \ge 0} b_j p^j$ ($b_j \in \{0, \dots, p - 1\}$). By Lucas's Theorem, $\binom{M}{p^j} \equiv \binom{b_j}{1} = b_j \pmod p$ for all $j \ge 0$. Hence
$$p^a \mid M \iff b_0 = b_1 = \dots = b_{a-1} = 0 \iff \binom{M}{p^j} \equiv 0 \pmod p \quad \text{for all } 0 \le j \le a - 1.$$
For each $\ell \in [s]$ and $0 \le j \le a - 1$, if $L_\ell = 0$ then $\binom{0}{p^j} = 0$ identically (since $p^j \ge 1$), so set $Q_{\ell, j} := 0$. Otherwise, apply Vandermonde's convolution identity $\binom{\sum_{t=1}^{L_\ell} u_t}{k} = \sum_{k_1 + \dots + k_{L_\ell} = k} \prod_{t=1}^{L_\ell} \binom{u_t}{k_t}$ to $u_t = c_{\ell, t} M_{\ell, t}(x)$. Because $M_{\ell, t}(x) \in \{0, 1\}$ on $B^N$, for every integer $k_t \ge 1$ we have $\binom{c_{\ell, t} M_{\ell, t}(x)}{k_t} = \binom{c_{\ell, t}}{k_t} M_{\ell, t}(x)$ identically on $B^N$, while for $k_t = 0$ the factor is $1$. Therefore, for all $x \in B^N$,
$$\binom{\widetilde{P}_\ell(x)}{p^j} \;=\; \sum_{\substack{k_1 + \dots + k_{L_\ell} = p^j \\ k_t \ge 0}} \prod_{t : k_t \ge 1} \binom{c_{\ell, t}}{k_t} M_{\ell, t}(x).$$
Reducing the right-hand side modulo $p$ defines a polynomial $Q_{\ell, j} \in \mathbb{F}_p[x_1, \dots, x_N]$. In each summand, at most $\sum_t k_t = p^j$ indices have $k_t \ge 1$, and each monomial $M_{\ell, t}$ has degree $\le d_\ell$, so $\deg(Q_{\ell, j}) \le d_\ell p^j$.

Define $F \in \mathbb{F}_p[x_1, \dots, x_N]$ by
$$F(x) \;:=\; \prod_{\ell=1}^s \prod_{j=0}^{a-1} \Big(1 - Q_{\ell, j}(x)^{p-1}\Big).$$
By Fermat's Little Theorem and the Lucas divisibility criterion above, for every $x \in B^N$, $F(x) = 1 \in \mathbb{F}_p$ if $P_\ell(x) \equiv 0 \pmod q$ for all $\ell \in [s]$, and $F(x) = 0 \in \mathbb{F}_p$ otherwise. Its degree satisfies
$$\deg(F) \;\le\; \sum_{\ell=1}^s \sum_{j=0}^{a-1} (p - 1) d_\ell p^j \;=\; (p^a - 1)\sum_{\ell=1}^s d_\ell \;=\; (q - 1)\sum_{\ell=1}^s d_\ell \;<\; N.$$
Suppose for contradiction that $\mathbf{0}$ is the unique common zero of $P_1, \dots, P_s$ in $B^N$. Then $F(x) = \prod_{i=1}^N (1 - x_i)$ for all $x \in B^N$. Let $\overline{F} \in \mathbb{F}_p[x_1, \dots, x_N]$ be the multilinear polynomial obtained by reducing $F$ modulo $x_i^2 - x_i$; then $\deg(\overline{F}) \le \deg(F) < N$, and $h(x) := \overline{F}(x) - \prod_{i=1}^N (1 - x_i)$ is a multilinear polynomial over $\mathbb{F}_p$ vanishing on all of $B^N$. However, any nonzero multilinear polynomial $h$ has an inclusion-minimal nonempty support $I \subseteq [N]$ (or $I = \emptyset$) with nonzero coefficient $c_I \neq 0$, and then $h(\mathbf{1}_I) = c_I \neq 0$, a contradiction. Thus $h \equiv 0$, forcing $\overline{F}(x) = \prod_{i=1}^N (1 - x_i)$, which has coefficient $(-1)^N \neq 0$ on $x_1 \cdots x_N$ of degree $N$, contradicting $\deg(\overline{F}) < N$. $\square$

**Corollary 3.1 (Prime Powers).** *For every prime power $q = p^a$ and every degree $d \ge 1$, $n_{\max}(d, q) \le d(q - 1)$. In particular, $n_{\max}(2, q) = 2(q - 1)$ (attained by $\sum_{k=1}^{q-1} (x_{2k-1} + x_{2k} - x_{2k-1} x_{2k}) \bmod q$, which takes values in $\{1, \dots, q-1\}$ on $B^{2(q-1)} \setminus \{\mathbf{0}\}$).* $\square$

---

## 4. Theorem 2: Sharpened $O(m^2 (\log m)^2)$ Bound (and $O(m^{3/2})$ for $r = 2$)

Write the maximal pairwise-coprime prime-power factorization of $m \ge 2$ in decreasing order:
$$m \;=\; q_1 q_2 \cdots q_r, \qquad q_1 > q_2 > \dots > q_r \ge 2, \qquad \gcd(q_i, q_j) = 1 \text{ for } i \ne j.$$

**Theorem 2.** *For every integer $m \ge 2$ with prime-power factorization $m = q_1 \cdots q_r$ ($q_1 > \dots > q_r \ge 2$):*
1. *($r = 1$) $n_{\max}(2, m) = 2(m - 1)$.*
2. *($r = 2$) $n_{\max}(2, q_1 q_2) \le (q_1 - 1)(2q_2 - 1)(q_2 + 1) + 2q_2 - 2 < 2(q_2 + 1)m \le 3m^{3/2}$. In particular, if $m = 2q_1$ ($q_1 \ge 3$ an odd prime power), this yields $n_{\max}(2, m) \le 9q_1 - 7 = \frac{9}{2} m - 7$ (and even $4m - 5$ via parity pairing; see Remark below).*
3. *($r \ge 3$) Let $M' := m / q_2 = q_1 q_3 \cdots q_r$, factor $q_3 \cdots q_r = p_1 p_2 \cdots p_t$ into primes (with multiplicity), set $M_\ell := q_1 p_1 \cdots p_\ell$ ($1 \le \ell \le t$), and let $G^* := \mathbb{Z}_{M'}^{2q_2 - 2} \times \prod_{\ell=1}^t \mathbb{Z}_{M_\ell}^{p_\ell - 1}$. Then*
   $$n_{\max}(2, m) \;\le\; (2q_2 - 1)(2q_1 - 1)\frac{m}{q_1 q_2} D(G^*) - 1 \;<\; 4m \cdot D(G^*) \;<\; 6 m^2 (\ln m + 1)^2.$$
*Consequently, for **every** integer $m \ge 2$,*
$$n_{\max}(2, m) \;\le\; 6 m^2 (\ln m + 1)^2 \;=\; O\!\left(m^2 (\log m)^2\right).$$

*Proof.* Let $f \in \mathbb{Z}_m[x_1, \dots, x_n]$ be a multilinear quadratic polynomial with $f(\mathbf{0}) = 0$ (Lemma 1).

**Case 1 ($r = 1$).** Immediate from Corollary 3.1: $n_{\max}(2, m) = 2(m - 1) < 6m^2(\ln m + 1)^2$.

**Case 2 ($r = 2$, $m = q_1 q_2$ with $q_1 > q_2 \ge 2$).**
Let $K := 2q_2 - 1$, and suppose
$$n \;\ge\; \sum_{v=1}^{K} \big((v + 1)(q_1 - 1) + 1\big) \;=\; (q_1 - 1)(2q_2 - 1)(q_2 + 1) + 2q_2 - 1.$$
We greedily construct pairwise disjoint nonempty subsets $S_1, \dots, S_K \subseteq [n]$ with $|S_v| \le (v + 1)(q_1 - 1) + 1$ such that
$$f(\mathbf{1}_{S_v}) \equiv 0 \pmod{q_1} \quad (1 \le v \le K) \qquad\text{and}\qquad C(S_u, S_v) \equiv 0 \pmod{q_1} \quad (1 \le u < v \le K).$$
At step $v \in \{1, \dots, K\}$, the remaining unused set $U_v := [n] \setminus (S_1 \cup \dots \cup S_{v-1})$ satisfies $|U_v| \ge (v + 1)(q_1 - 1) + 1$. Take any subset $W_v \subseteq U_v$ of size $N_v := (v + 1)(q_1 - 1) + 1$, and apply Lemma 3 modulo $q_1$ on $B^{W_v}$ to the $v$ polynomials:
- $P_0(z) := f|_{W_v}(z) \bmod q_1$ (degree $\le 2$, constant term $0$), and
- $P_u(z) := \sum_{j \in W_v} C(S_u, \{j\}) z_j \bmod q_1$ for $1 \le u \le v - 1$ (each degree $\le 1$, constant term $0$).

The sum of degrees is at most $2 + (v - 1) = v + 1$, so $(q_1 - 1)(v + 1) < N_v$. By Lemma 3, there exists a nonempty subset $S_v \subseteq W_v \subseteq U_v$ with $f(\mathbf{1}_{S_v}) \equiv 0 \pmod{q_1}$ and $C(S_u, S_v) \equiv 0 \pmod{q_1}$ for all $1 \le u < v$.

Now define the degree-$\le 2$ polynomial $g(y_1, \dots, y_K) := \sum_{v=1}^K f(\mathbf{1}_{S_v}) y_v + \sum_{1 \le u < v \le K} C(S_u, S_v) y_u y_v \in \mathbb{Z}_m[y_1, \dots, y_K]$. By Lemma 2, $g(\mathbf{1}_T) = f(\mathbf{1}_{\bigsqcup_{v \in T} S_v})$ for every $T \subseteq [K]$, and hence
$$g(\mathbf{1}_T) \;\equiv\; \sum_{v \in T} f(\mathbf{1}_{S_v}) + \sum_{\substack{u, v \in T \\ u < v}} C(S_u, S_v) \;\equiv\; 0 \pmod{q_1}.$$
On the other hand, $g \bmod q_2$ is a degree-$\le 2$ polynomial in $K = 2q_2 - 1 > 2(q_2 - 1)$ variables with $g(\mathbf{0}) = 0$. By Lemma 3 modulo $q_2$, there exists a nonempty $T \subseteq [K]$ with $g(\mathbf{1}_T) \equiv 0 \pmod{q_2}$. Since $\gcd(q_1, q_2) = 1$, CRT yields $f(\mathbf{1}_{\bigsqcup_{v \in T} S_v}) = g(\mathbf{1}_T) \equiv 0 \pmod m$, contradicting weak representation. Thus
$$n_{\max}(2, q_1 q_2) \;\le\; (q_1 - 1)(2q_2 - 1)(q_2 + 1) + 2q_2 - 2.$$
Moreover, expanding gives $(q_1 - 1)(2q_2^2 + q_2 - 1) + 2q_2 - 2 = 2 q_1 q_2^2 + q_1 q_2 - q_1 - 2q_2^2 + q_2 - 1 < 2q_1 q_2(q_2 + 1) = 2(q_2 + 1)m$. Since $q_2 < q_1$ implies $q_2 < \sqrt{m}$ and $q_2 \ge 2$ implies $q_2 + 1 \le \frac{3}{2} q_2 < \frac{3}{2}\sqrt{m}$, we get $2(q_2 + 1)m < 3 m^{3/2}$. Also $q_1 \ge 3$ and $q_2 \ge 2$ imply $m = q_1 q_2 \ge 3q_2 \ge q_2 + 4 > q_2 + 1$, so $2(q_2 + 1)m < 2m^2 < 6m^2(\ln m + 1)^2$.

*(Remark on $m = 2q_1$, $q_1 \ge 3$: Notice for $q_2 = 2$ the $r = 2$ bound already gives $n_{\max}(2, 2q_1) \le 9q_1 - 7 = \frac{9}{2}m - 7 = O(m)$. Even tighter, suppose $n \ge (2q_1 - 1) + (6q_1 - 3) = 8q_1 - 4 = 4m - 4$. By Lemma 3 mod $q_1$, the first $2q_1 - 1$ vertices contain a nonempty $S_1$ with $f(\mathbf{1}_{S_1}) \equiv 0 \pmod{q_1}$. If $f(\mathbf{1}_{S_1}) \equiv 0 \pmod 2$ we are done; otherwise partition $U := [n] \setminus S_1$ ($|U| \ge 6q_1 - 3$) into $U_0 = \{u \in U : C(S_1, \{u\}) \equiv 0 \pmod 2\}$ and $U_1 = U \setminus U_0$. Taking each singleton in $U_0$ together with $\lfloor |U_1|/2 \rfloor$ disjoint pairs from $U_1$ yields $|U_0| + \lfloor |U_1|/2 \rfloor \ge (|U_0| + |U_1| - 1)/2 \ge 3q_1 - 2$ disjoint nonempty blocks $W_1, \dots, W_{3q_1 - 2}$ each satisfying $C(S_1, W_r) \equiv 0 \pmod 2$. Applying Lemma 3 mod $q_1$ on these $3q_1 - 2 > (q_1 - 1)(2 + 1)$ blocks to the degree-$\le 2$ polynomial $h(z) = \sum_r f(\mathbf{1}_{W_r}) z_r + \sum_{r<r'} C(W_r, W_{r'}) z_r z_{r'}$ and linear form $\sum_r C(S_1, W_r) z_r$ yields a nonempty union $S_2$ with $f(\mathbf{1}_{S_2}) \equiv 0 \pmod{q_1}$ and $C(S_1, S_2) \equiv 0 \pmod{2q_1}$. Then either $f(\mathbf{1}_{S_2}) \equiv 0 \pmod 2$ (so $S_2$ vanishes mod $m$) or $f(\mathbf{1}_{S_1}) \equiv f(\mathbf{1}_{S_2}) \equiv 1 \pmod 2$ (so $S_1 \cup S_2$ vanishes mod $m$ by Lemma 2). Thus $n_{\max}(2, 2q_1) \le 4m - 5$.)*

**Case 3 ($r \ge 3$, $m = q_1 q_2 \cdots q_r$ with $q_1 > q_2 > q_3 \ge 2$).**
Notice that since $q_1, q_2, q_3$ are pairwise coprime prime powers in strictly decreasing order, we necessarily have $q_3 \ge 2$, $q_2 \ge 3$, and $q_1 \ge 4$ (hence $q_1 q_2 \ge 12$ and $m \ge 30$). Let $M' := m / q_2 = q_1 q_3 \cdots q_r$, so $\gcd(M', q_2) = 1$. Factor $q_3 \cdots q_r = p_1 p_2 \cdots p_t$ ($t \ge 1$) into primes (with multiplicity), noting that every $p_\ell$ divides some $q_i$ ($i \ge 3$) and therefore satisfies $2 \le p_\ell \le q_3 < q_2$. Define the nested chain of moduli dividing $M'$:
$$M_0 := q_1, \qquad M_\ell := q_1 p_1 \cdots p_\ell \quad (1 \le \ell \le t), \qquad\text{so } M_t = M'.$$

**Claim (Recursive Block Lemma).** *Fix $j \in \{0, 1, \dots, t\}$. Let $\mathcal{A}$ be any finite collection of pairwise disjoint nonempty subsets of $[n]$, each $A \in \mathcal{A}$ equipped with a modulus $d_A \mid M'$, and let $U \subseteq [n] \setminus \bigcup_{A \in \mathcal{A}} A$. Define the finite abelian group*
$$G_j(\mathcal{A}) \;:=\; \left(\prod_{A \in \mathcal{A}} \mathbb{Z}_{d_A}\right) \times \prod_{\ell=1}^{j} \mathbb{Z}_{M_\ell}^{p_\ell - 1}$$
*(with empty product equal to the trivial group for $j = 0$, and $D(\{0\}) = 1$). Set $L_j(\mathcal{A}) := \left(\prod_{\ell=1}^j p_\ell\right)(2q_1 - 1) D(G_j(\mathcal{A}))$. If $|U| \ge L_j(\mathcal{A})$, then there exists a nonempty subset $B \subseteq U$ with $|B| \le L_j(\mathcal{A})$ such that:*
1. *$f(\mathbf{1}_B) \equiv 0 \pmod{M_j}$, and*
2. *$C(A, B) \equiv 0 \pmod{d_A}$ for every $A \in \mathcal{A}$.*

*Proof of Claim (by induction on $j = 0, 1, \dots, t$).*
- **Base case $j = 0$ ($M_0 = q_1$):** Here $L_0(\mathcal{A}) = (2q_1 - 1) D(G_0(\mathcal{A}))$. We greedily extract $2q_1 - 1$ pairwise disjoint nonempty subsets $W_1, \dots, W_{2q_1 - 1} \subseteq U$ of sizes $|W_r| \le D(G_0(\mathcal{A}))$ such that $C(A, W_r) \equiv 0 \pmod{d_A}$ for every $A \in \mathcal{A}$: at step $r \in \{1, \dots, 2q_1 - 1\}$, at least $|U| - (r - 1)D(G_0(\mathcal{A})) \ge D(G_0(\mathcal{A}))$ elements remain, so assigning each remaining $i$ the vector $(C(A, \{i\}) \bmod d_A)_{A \in \mathcal{A}} \in G_0(\mathcal{A})$ produces a nonempty zero-sum subset $W_r$ of size $\le D(G_0(\mathcal{A}))$. Now consider the degree-$\le 2$ polynomial $h(z_1, \dots, z_{2q_1 - 1}) := \sum_{r=1}^{2q_1 - 1} f(\mathbf{1}_{W_r}) z_r + \sum_{1 \le r < r' \le 2q_1 - 1} C(W_r, W_{r'}) z_r z_{r'} \bmod q_1$ (by Lemma 2, $h(\mathbf{1}_T) \equiv f(\mathbf{1}_{\bigsqcup_{r \in T} W_r}) \pmod{q_1}$ for all $T \subseteq [2q_1 - 1]$). Since $h(\mathbf{0}) = 0$ and $2q_1 - 1 > 2(q_1 - 1)$, Lemma 3 modulo $q_1$ gives a nonempty $T \subseteq [2q_1 - 1]$ with $h(\mathbf{1}_T) \equiv 0 \pmod{q_1}$. Setting $B := \bigsqcup_{r \in T} W_r \subseteq U$, we have $B \ne \emptyset$, $|B| \le \sum_{r=1}^{2q_1 - 1} |W_r| \le (2q_1 - 1)D(G_0(\mathcal{A})) = L_0(\mathcal{A})$, $f(\mathbf{1}_B) = h(\mathbf{1}_T) \equiv 0 \pmod{q_1}$, and $C(A, B) = \sum_{r \in T} C(A, W_r) \equiv 0 \pmod{d_A}$ for all $A \in \mathcal{A}$ (Lemma 2).
- **Inductive step ($j - 1 \to j$, $1 \le j \le t$):** Suppose $|U| \ge L_j(\mathcal{A}) = p_j \cdot \left(\prod_{\ell=1}^{j-1} p_\ell\right)(2q_1 - 1) D(G_j(\mathcal{A}))$. We sequentially construct $p_j$ pairwise disjoint nonempty subsets $B_1, \dots, B_{p_j} \subseteq U$ as follows. At step $s \in \{1, \dots, p_j\}$, let $\mathcal{A}_s := \mathcal{A} \cup \{(B_1, M_j), \dots, (B_{s-1}, M_j)\}$ and $U_s := U \setminus (B_1 \cup \dots \cup B_{s-1})$. Since $s - 1 \le p_j - 1$, $G_{j-1}(\mathcal{A}_s)$ is isomorphic to a subgroup of $G_j(\mathcal{A})$, so $D(G_{j-1}(\mathcal{A}_s)) \le D(G_j(\mathcal{A}))$, and hence $L_{j-1}(\mathcal{A}_s) \le \left(\prod_{\ell=1}^{j-1} p_\ell\right)(2q_1 - 1) D(G_j(\mathcal{A})) = L_j(\mathcal{A}) / p_j$. By induction on the sizes of $B_1, \dots, B_{s-1}$, we have $|U_s| \ge |U| - (s - 1)(L_j(\mathcal{A})/p_j) \ge L_j(\mathcal{A})/p_j \ge L_{j-1}(\mathcal{A}_s)$. Applying the induction hypothesis at level $j - 1$ to $(\mathcal{A}_s, U_s)$ yields a nonempty $B_s \subseteq U_s$ with $|B_s| \le L_j(\mathcal{A})/p_j$ such that:
  - $f(\mathbf{1}_{B_s}) \equiv 0 \pmod{M_{j-1}}$,
  - $C(A, B_s) \equiv 0 \pmod{d_A}$ for all $A \in \mathcal{A}$, and
  - $C(B_i, B_s) \equiv 0 \pmod{M_j}$ for all $1 \le i < s$.

  After constructing $B_1, \dots, B_{p_j}$, every $f(\mathbf{1}_{B_s}) \bmod M_j$ lies in the subgroup $M_{j-1}\mathbb{Z}_{M_j} \cong \mathbb{Z}_{p_j}$ of order $p_j$. Since $D(\mathbb{Z}_{p_j}) = p_j$, there exists a nonempty $T \subseteq [p_j]$ with $\sum_{s \in T} f(\mathbf{1}_{B_s}) \equiv 0 \pmod{M_j}$. Set $B := \bigsqcup_{s \in T} B_s \subseteq U$. Then $B \ne \emptyset$, $|B| \le \sum_{s=1}^{p_j} |B_s| \le p_j (L_j(\mathcal{A})/p_j) = L_j(\mathcal{A})$, $C(A, B) = \sum_{s \in T} C(A, B_s) \equiv 0 \pmod{d_A}$ for every $A \in \mathcal{A}$, and by Lemma 2,
  $$f(\mathbf{1}_B) \;\equiv\; \sum_{s \in T} f(\mathbf{1}_{B_s}) + \sum_{\substack{i, s \in T \\ i < s}} C(B_i, B_s) \;\equiv\; 0 + 0 \;=\; 0 \pmod{M_j}.$$
This completes the induction and proves the Claim. $\square$

Now finish Case 3. Set $K := 2q_2 - 1$, $G^* := \mathbb{Z}_{M'}^{2q_2 - 2} \times \prod_{\ell=1}^t \mathbb{Z}_{M_\ell}^{p_\ell - 1}$, and
$$L^* \;:=\; \left(\prod_{\ell=1}^t p_\ell\right)(2q_1 - 1) D(G^*) \;=\; \frac{m}{q_1 q_2}(2q_1 - 1) D(G^*).$$
Suppose $n \ge K L^*$. We sequentially apply the Claim at level $j = t$ ($M_t = M'$) for $u = 1, 2, \dots, K$ with active constraints $\mathcal{A}^{(u)} := \{(S_1, M'), \dots, (S_{u-1}, M')\}$. For each $u \in [K]$, since $u - 1 \le 2q_2 - 2$, $G_t(\mathcal{A}^{(u)})$ embeds as a subgroup of $G^*$, so $L_t(\mathcal{A}^{(u)}) \le L^*$. Because $n - (u - 1)L^* \ge L^*$, the Claim produces pairwise disjoint nonempty subsets $S_1, \dots, S_K \subseteq [n]$ with $f(\mathbf{1}_{S_u}) \equiv 0 \pmod{M'}$ ($1 \le u \le K$) and $C(S_u, S_v) \equiv 0 \pmod{M'}$ ($1 \le u < v \le K$). Defining the degree-$\le 2$ polynomial $g(y_1, \dots, y_K) := \sum_{u=1}^K f(\mathbf{1}_{S_u}) y_u + \sum_{1 \le u < v \le K} C(S_u, S_v) y_u y_v \in \mathbb{Z}_m[y_1, \dots, y_K]$, Lemma 2 gives $g(\mathbf{1}_T) \equiv f(\mathbf{1}_{\bigsqcup_{u \in T} S_u}) \equiv 0 \pmod{M'}$ for every $T \subseteq [K]$, while Lemma 3 modulo $q_2$ (since $K = 2q_2 - 1 > 2(q_2 - 1)$) gives a nonempty $T \subseteq [K]$ with $g(\mathbf{1}_T) \equiv 0 \pmod{q_2}$. Since $\gcd(M', q_2) = 1$, CRT yields $f(\mathbf{1}_{\bigsqcup_{u \in T} S_u}) = g(\mathbf{1}_T) \equiv 0 \pmod m$, a contradiction. Therefore
$$n_{\max}(2, m) \;\le\; K L^* - 1 \;=\; (2q_2 - 1)(2q_1 - 1)\frac{m}{q_1 q_2} D(G^*) - 1 \;<\; 4m \cdot D(G^*).$$

Finally, we bound $D(G^*)$ cleanly via $(\star)$. Since $2q_2 - 2 \ge 4$ and $M_\ell \mid M'$ for every $\ell \in [t]$, we have $\exp(G^*) = M'$ and
$$\frac{|G^*|}{\exp(G^*)} \;=\; (M')^{2q_2 - 3} \prod_{\ell=1}^t M_\ell^{p_\ell - 1} \;\le\; (M')^{2q_2 - 3 + \sum_{\ell=1}^t (p_\ell - 1)}.$$
By $(\star)$,
$$D(G^*) \;\le\; M'\!\left(1 + \left(2q_2 - 3 + \sum_{\ell=1}^t (p_\ell - 1)\right)\ln M'\right).$$
Recall $M' = m / q_2$, $q_2 \ge 3$, $2 \le p_\ell < q_2$ for all $\ell \in [t]$, and $2^t \le \prod_{\ell=1}^t p_\ell = \frac{m}{q_1 q_2} < m$, whence $t < \log_2 m = \frac{\ln m}{\ln 2}$. Using $\ln M' < \ln m$ and $M'(p_\ell - 1) < M' q_2 = m$:
$$M'\!\left(2q_2 - 3 + \sum_{\ell=1}^t (p_\ell - 1)\right) \;<\; 2m + t m \;<\; m\!\left(2 + \frac{\ln m}{\ln 2}\right),$$
and $M' = m/q_2 \le m/3$, so
$$D(G^*) \;<\; m\!\left(\frac{1}{3} + 2\ln m + \frac{(\ln m)^2}{\ln 2}\right).$$
Now observe that $e = \sum_{k=0}^\infty \frac{1}{k!} < 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24}\sum_{j=0}^\infty 5^{-j} = \frac{8}{3} + \frac{5}{96} = \frac{261}{96} = \frac{87}{32}$, so $e^2 < \frac{7569}{1024} < 8 = 2^3$, which gives $\ln 2 > \frac{2}{3}$ and $\frac{4}{\ln 2} < 6$. Multiplying by $4m$:
$$n_{\max}(2, m) \;<\; 4m \cdot D(G^*) \;<\; 6m^2(\ln m)^2 + 8m^2 \ln m + \frac{4}{3}m^2 \;<\; 6m^2(\ln m + 1)^2. \qquad \square$$

---

## 5. Theorem 3: Polynomial Bound $n_{\max}(d, m) = m^{O_d(1)}$ for Every Fixed Degree $d \ge 1$

For integers $d \ge 1$, $r \ge 1$, and $m \ge 2$, define the finite positive integer sequence $M_d(r; m)$ recursively by
$$M_1(r; m) \;:=\; D(\mathbb{Z}_m^r), \qquad M_d(r; m) \;:=\; 1 + \sum_{v=2}^{D(\mathbb{Z}_m^r)} M_{d-1}\!\left(r \sum_{s=1}^{d-1} \binom{v - 1}{s};\; m\right) \quad (d \ge 2).$$

**Theorem 3.** *Define $\alpha_1 := 1$ and $\alpha_d := d\alpha_{d-1} + 1$ for $d \ge 2$ (so $\alpha_2 = 3$, $\alpha_3 = 10$, $\alpha_4 = 41$, and $\alpha_d = d!\sum_{k=1}^d \frac{1}{k!} < (e - 1)\,d!$). For every $d \ge 1$, $r \ge 1$, and $m \ge 2$:*
1. *Every system of $r$ polynomials $f_1, \dots, f_r \in \mathbb{Z}_m[x_1, \dots, x_N]$ of degree $\le d$ with $f_1(\mathbf{0}) = \dots = f_r(\mathbf{0}) = 0$ and $N \ge M_d(r; m)$ admits a common nonzero root $x \in B^N \setminus \{\mathbf{0}\}$ with $f_1(x) \equiv \dots \equiv f_r(x) \equiv 0 \pmod m$.*
2. *$M_d(r; m) \le \big(r \cdot m(1 + \ln m)\big)^{\alpha_d}$.*

*In particular, setting $r = 1$, for every fixed degree $d \ge 1$ and every integer $m \ge 2$,*
$$n_{\max}(d, m) \;\le\; M_d(1; m) - 1 \;<\; \big(m(1 + \ln m)\big)^{\alpha_d} \;=\; m^{O_d(1)}.$$

*Proof.* Put $L_m := m(1 + \ln m) > 3$ (for all $m \ge 2$). We prove (1) and (2) simultaneously by induction on $d \ge 1$.

**Base case $d = 1$.** Reducing modulo $x_i^2 - x_i$ as in Lemma 1, each $f_\ell(x)$ agrees on $B^N$ with a linear form $\sum_{i=1}^N a_{\ell, i} x_i \pmod m$. Finding $x = \mathbf{1}_S \in B^N \setminus \{\mathbf{0}\}$ with $f_\ell(\mathbf{1}_S) \equiv 0 \pmod m$ for all $\ell \in [r]$ is precisely finding a nonempty zero-sum subsequence of the $N$ vectors $(a_{1,i}, \dots, a_{r,i}) \in \mathbb{Z}_m^r$, which exists whenever $N \ge D(\mathbb{Z}_m^r) = M_1(r; m)$. By $(\star)$,
$$M_1(r; m) \;=\; D(\mathbb{Z}_m^r) \;\le\; m\big(1 + (r - 1)\ln m\big) \;\le\; r \cdot m(1 + \ln m) \;=\; (r L_m)^{\alpha_1}.$$

**Inductive step ($d - 1 \to d$, $d \ge 2$).** Assume (1) and (2) hold for $d - 1$ and all $R \ge 1$. Let $f_1, \dots, f_r \in \mathbb{Z}_m[x_1, \dots, x_N]$ be multilinear polynomials of degree $\le d$ with $f_\ell(\mathbf{0}) = 0$, written $f_\ell(x) = \sum_{1 \le |I| \le d} c_{\ell, I} \prod_{i \in I} x_i$. Set $K := D(\mathbb{Z}_m^r) \le r L_m$ and $R(v) := r \sum_{s=1}^{d-1} \binom{v - 1}{s}$ for $v \ge 2$.
Suppose $N \ge M_d(r; m) = 1 + \sum_{v=2}^{K} M_{d-1}(R(v); m)$. We greedily construct pairwise disjoint nonempty blocks $B_1, B_2, \dots, B_K \subseteq [N]$ with $|B_1| = 1$ and $|B_v| \le M_{d-1}(R(v); m)$ ($2 \le v \le K$) as follows.

Set $B_1 := \{1\}$. Given $B_1, \dots, B_{v-1}$ ($2 \le v \le K$), let $U_v := [N] \setminus (B_1 \cup \dots \cup B_{v-1})$; then $|U_v| \ge M_{d-1}(R(v); m)$. For each $\ell \in [r]$ and each nonempty subset $J' \subseteq \{1, \dots, v - 1\}$ with $1 \le |J'| \le d - 1$, define the cross-polynomial $h_{\ell, J'}$ in the variables $\{z_j : j \in U_v\}$ by
$$h_{\ell, J'}(z) \;:=\; \sum_{\substack{I \subseteq (\bigcup_{u \in J'} B_u) \cup U_v \\ 2 \le |I| \le d \\ \{u < v : I \cap B_u \ne \emptyset\} = J' \\ I \cap U_v \ne \emptyset}} c_{\ell, I} \prod_{j \in I \cap U_v} z_j \;\in\; \mathbb{Z}_m[z_{U_v}].$$
In every term of $h_{\ell, J'}$, the set $I$ intersects each of the $|J'|$ disjoint blocks $B_u$ ($u \in J'$), so $|I \cap \bigcup_{u \in J'} B_u| \ge |J'| \ge 1$ and therefore
$$1 \;\le\; |I \cap U_v| \;=\; |I| - \Big|I \cap \bigcup_{u \in J'} B_u\Big| \;\le\; d - |J'| \;\le\; d - 1.$$
Thus each of the $R(v)$ polynomials $h_{\ell, J'}$ has degree at most $d - 1$ and satisfies $h_{\ell, J'}(\mathbf{0}) = 0$. Choosing any $W_v \subseteq U_v$ of size $M_{d-1}(R(v); m)$, the induction hypothesis (1) guarantees a nonempty subset $B_v \subseteq W_v \subseteq U_v$ (hence $|B_v| \le M_{d-1}(R(v); m)$) such that
$$h_{\ell, J'}(\mathbf{1}_{B_v}) \;\equiv\; 0 \pmod m \qquad \forall \ell \in [r],\; \forall J' \subseteq [v - 1] \text{ with } 1 \le |J'| \le d - 1.$$

Now let $T \subseteq [K]$ be any nonempty subset and put $S := \bigsqcup_{u \in T} B_u$. Grouping the monomials $I \subseteq S$ ($1 \le |I| \le d$) of $f_\ell$ according to their block support $J := \{u \in T : I \cap B_u \ne \emptyset\}$ (which has $1 \le |J| \le d$):
- The terms with $|J| = 1$, $J = \{u\}$, sum to $f_\ell(\mathbf{1}_{B_u})$.
- The terms with $2 \le |J| \le d$ have a unique maximum block index $v := \max J \in T$ and nonempty $J' := J \setminus \{v\} \subseteq [v - 1]$ with $1 \le |J'| \le d - 1$. For any monomial $I \subseteq (\bigcup_{u \in J'} B_u) \cup U_v$ with $\{u < v : I \cap B_u \ne \emptyset\} = J'$ and $I \cap U_v \ne \emptyset$, we have $I \subseteq (\bigcup_{u \in J'} B_u) \cup B_v \iff I \cap U_v \subseteq B_v \iff \prod_{j \in I \cap U_v} (\mathbf{1}_{B_v})_j = 1$; thus these terms sum identically to $h_{\ell, J'}(\mathbf{1}_{B_v}) \equiv 0 \pmod m$.

Therefore, for every $\ell \in [r]$ and every nonempty $T \subseteq [K]$,
$$f_\ell\!\left(\mathbf{1}_{\bigsqcup_{u \in T} B_u}\right) \;\equiv\; \sum_{u \in T} f_\ell(\mathbf{1}_{B_u}) \pmod m.$$
Since $K = D(\mathbb{Z}_m^r)$, the $K$ vectors $\big(f_1(\mathbf{1}_{B_u}), \dots, f_r(\mathbf{1}_{B_u})\big) \in \mathbb{Z}_m^r$ admit a nonempty zero-sum subset $T \subseteq [K]$, yielding $S = \bigsqcup_{u \in T} B_u \ne \emptyset$ with $f_1(\mathbf{1}_S) \equiv \dots \equiv f_r(\mathbf{1}_S) \equiv 0 \pmod m$. This proves (1).

For (2), observe that for every integer $k \ge 1$ and $d \ge 2$, since $\binom{k}{s} \le k^s \le \binom{d-1}{s} k^s$ for all $1 \le s \le d - 1$ (including when $s > k$, where $\binom{k}{s} = 0$), the binomial theorem gives
$$\sum_{s=1}^{d-1} \binom{k}{s} \;\le\; \sum_{s=1}^{d-1} \binom{d - 1}{s} k^s \;=\; (k + 1)^{d - 1} - 1 \;<\; (k + 1)^{d - 1}.$$
Taking $k = v - 1$ gives $R(v) < r v^{d - 1}$. Using $1 < (r L_m)^{\alpha_{d-1}}$ to absorb the leading $1$ as the $v = 1$ term, and $K \le r L_m$:
$$M_d(r; m) \;\le\; 1 + \sum_{v=2}^{K} (r v^{d-1} L_m)^{\alpha_{d-1}} \;\le\; (r L_m)^{\alpha_{d-1}} \sum_{v=1}^{K} v^{(d-1)\alpha_{d-1}}$$
$$\le\; (r L_m)^{\alpha_{d-1}} \cdot K \cdot K^{(d-1)\alpha_{d-1}} \;\le\; (r L_m)^{\alpha_{d-1} + (d-1)\alpha_{d-1} + 1} \;=\; (r L_m)^{d\alpha_{d-1} + 1} \;=\; (r L_m)^{\alpha_d}.$$
For $r = 1$, Lemma 1 implies $n_{\max}(d, m) \le M_d(1; m) - 1 < (m(1 + \ln m))^{\alpha_d}$. Finally, dividing $\alpha_d = d\alpha_{d-1} + 1$ by $d!$ yields $\frac{\alpha_d}{d!} = \frac{\alpha_{d-1}}{(d-1)!} + \frac{1}{d!} = \sum_{k=1}^d \frac{1}{k!} < e - 1$, so $\alpha_d < (e - 1)\,d!$. $\square$

---

## 6. Verification Receipt

Run the standalone exact zero-float verification script:
```bash
.venv/bin/python targets/barrington-1994-weak-or-mod6/verify.py
```
It checks (using pure integer / `fractions.Fraction` arithmetic with an automated AST check enforcing zero floating-point literals or `float`/`math` calls):
1. All algebraic and combinatorial inequalities in Lemma 3, Theorem 1, Theorem 2 (for all $2 \le m \le 2000$, including exact rational proof of $e < \frac{87}{32} \implies \frac{4}{\ln 2} < 6$), and Theorem 3 ($\sum_{s=1}^{d-1}\binom{k}{s} \le (k+1)^{d-1}-1$ and $\alpha_d < \frac{55}{32} d!$).
2. Exhaustive verification of the Lucas + Vandermonde identity and indicator polynomial degree bound of Lemma 3 on prime powers $q \in \{2, 3, 4, 5, 8, 9\}$, plus exact weak-OR lower-bound witnesses at $n = 2(m-1)$ for $m = 2, \dots, 9$.
3. Exact verification of the block decomposition identity (Lemma 2 and degree-3 cross-polynomial decomposition of Theorem 3) over all $2^K$ block subsets and the Case 3 structural divisibility chain on composite moduli $m \in \{6, 10, 12, 15, 30\}$.
4. Constructive end-to-end execution of the block-orthogonalization zero-finders on random and adversarial quadratic polynomials over $\mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_4$ (Theorem 1) and $\mathbb{Z}_6, \mathbb{Z}_{10}$ (Theorem 2 Case 2 and the $4m - 5$ parity-pairing remark), verifying explicit nonzero solutions $f(x) \equiv 0 \pmod m$ in every test.
5. Exact verification of $D(G) \le \exp(G)(1 + \ln(|G|/\exp(G)))$ on small finite abelian groups via exact DP.

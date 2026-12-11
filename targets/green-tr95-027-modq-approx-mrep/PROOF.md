# Resolution of Green's `exact-of-ACC(p)` Conjecture and Approximate $m$-Representation Lower Bounds for Modular Functions (`ECCC TR95-027` / `CC 2000`)

## Summary of Results

We resolve Frederic Green's main circuit complexity conjecture from *ECCC TR95-027* (§1, §7 p. 17) and its journal version (*Comput. Complexity* **9**(1):16–38, 2000, §1, §7 pp. 32–34; preprint pp. 15–16), together with the corresponding random oracle separations and strong approximate $m$-representation lower bounds for both prime-power and composite moduli:

1. **Sharp Weak $\mathrm{Mod}_m$-Degree Lower Bound on $B_r$ (Lemma 1):** For all integers $n \ge 1$, $q \ge 2$, $m \ge 1$ with $\gcd(m, q) = 1$, and any residue $r \in \{0, \dots, q-1\}$, every integer polynomial $F \in \mathbb{Z}[x_1, \dots, x_n]$ of degree $< n/2$ that vanishes modulo $m$ on $B_r = \{x \in \{0,1\}^n : \sum_{i=1}^n x_i \not\equiv r \pmod q\}$ vanishes modulo $m$ on all of $\{0,1\}^n$. This $q$-independent sharp threshold $\lceil n/2 \rceil$ (achieved when $2q \mid n$ and $r = 0$, sharpening Green's $\lfloor n/(2(q-1)) \rfloor$ bound) was first established by Chris Beck and Yuan Li (*"Represent MOD function by low degree polynomial with unbounded one-sided error"*, `arXiv:1304.0713v1`, 2013); we include a short self-contained cyclotomic-ring proof directly over $\mathbb{Z}[\zeta]/m\mathbb{Z}[\zeta]$ as Lemma 1 below, and then build our new results (Theorems 1–4) on top of it.
2. **Approximate $m$-Representation of $\neg\mathrm{Mod}_{q,r}$ and Parity for Arbitrary Coprime $m$ (Theorem 1):** For all $n \ge 1$, $q \ge 2$, $r \in \{0, \dots, q-1\}$, any integer $m \ge 2$ with $\gcd(m, q) = 1$ having $s = \omega(m)$ distinct prime factors (with arbitrary varying primes and arbitrarily large prime-power exponents $k_j = k_j(n)$), and any integer polynomial $t \in \mathbb{Z}[x_1, \dots, x_n]$ of degree $d < \lceil n/2 \rceil$,
   $$\Pr_{x \sim \{0,1\}^n}\!\left[\, t(x) \equiv 0 \pmod m \iff \sum_{i=1}^n x_i \not\equiv r \pmod q \,\right] \;\le\; 1 - \frac{1}{sq} + \frac{d + 1}{\sqrt{n}} + \frac{q-1}{sq}\cos^n\!\left(\frac{\pi}{q}\right).$$
   - For **prime powers** $m = p^k$ ($s = 1$, any prime $p \nmid q$ including $p = 2$, arbitrary $k = k(n)$), this gives the optimal leading agreement bound $1 - \frac{1}{q} + O(d/\sqrt{n})$, generalizing Green's Theorem 12 from $q = 2$ (odd $p$) to all $q \ge 2$ and all primes $p \nmid q$.
   - For **Parity** ($q = 2$, where $\mathrm{Mod}_{2,0} = \neg\mathrm{Mod}_{2,1}$) modulo **any odd composite** $m = \prod_{j=1}^s p_j^{k_j}$ (arbitrary $k_j(n)$), agreement is at most $1 - \frac{1}{2s} + \frac{d+1}{\sqrt{n}}$ for all degrees $d = o(\sqrt{n}/s)$ — well beyond the fixed-$m$, $d \le \varepsilon_m \log n$ regime of Alon–Beigel (2001), Bourgain (2005), Green–Roy–Straubing (2005), and Chattopadhyay (2006–2007).
3. **Exponential Lower Bounds for `exact-of-ACC(p)` Computing or Approximating $\mathrm{Mod}_{q,r}$ and $\neg\mathrm{Mod}_{q,r}$ (Theorem 2):** For any prime $p$ (including $p = 2$), any integer $q \ge 2$ with $p \nmid q$, any $r \in \{0, \dots, q-1\}$, and any fixed depth $d_0 \ge 1$, any depth-$(d_0 + 1)$ `exact-of-ACC(p)` circuit $C_n$ whose total size (number of distinct $\mathrm{ACC}(p)$ subcircuits, size of each subcircuit, and exact-gate weight $W = \sum_i |w_i|$) is bounded by $2^{o(n^{1/(2(d_0+1))})}$ agrees with $\mathrm{Mod}_{q,r}$ on at most $1 - \frac{1}{q} + o(1)$ fraction of $\{0,1\}^n$, and agrees with $\neg\mathrm{Mod}_{q,r}$ on at most $1 - \frac{1}{q(q-1)} + o(1)$ fraction of $\{0,1\}^n$. This settles Green's main circuit conjecture for all distinct primes $q, p$ (and all coprime $q, p$) and improves the size exponent of Green's Theorem 14 from $n^{1/(4d_0)}$ to $n^{1/(2(d_0+1))}$ for every $d_0 \ge 2$.
4. **Approximate $p^k$-Representation of $\mathrm{Mod}_{q,r}$ for General Polynomials (Theorem 3):** For $q \ge 3$, any prime $p \nmid q$ (with no dependence on $p$), and any $k \ge 1$, a degree-$d$ integer polynomial agrees with $\mathrm{Mod}_{q,r}$ modulo $p^k$ on at most $1 - \frac{1}{6(2k-1)} + O(d/\sqrt{n}) + O(1/n)$ of $\{0,1\}^n$ when $q = 3$ (nontrivial even for growing $k = o(\sqrt{n}/d)$), and at most $1 - \frac{1}{q(q^{(q-2)(k-1)+1}-1)} + O(qd/\sqrt{n}) + O(1/n)$ for general $q \ge 3$.
5. **Random Oracle Separations for All Coprime $(q, p)$ (Theorem 4):** For every prime $p$ (including $p = 2$) and every integer $q \ge 2$ with $p \nmid q$, relative to a random oracle $A$ (with probability $1$),
   $$\mathrm{Mod}_q \mathrm{P}^A \not\subseteq \mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}^A}, \qquad \mathrm{Mod}_q \mathrm{P}^A \not\subseteq \mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A}, \qquad \mathrm{coMod}_q \mathrm{P}^A \not\subseteq \mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A},$$
   generalizing `TR95-027` Theorems 23–24 (`CC 2000` Theorems 17–18) from $q = 2$, odd $p$ to all pairs of distinct primes (and all coprime $(q, p)$).

### Honest Scope Boundaries

- For **general** degree-$o(\sqrt{n})$ polynomials $t$ (not coming from an `exact-of-ACC(p)` circuit) approximately $p^k$-representing $\mathrm{Mod}_{q,r}$ ($q \ge 3$, where $t \equiv 0 \pmod{p^k}$ on the smaller slice $S_r$), Theorem 3 retains a dependence on $k$ (polynomial $1/(6(2k-1))$ for $q = 3$, exponential in $(q-2)k$ for $q \ge 4$, with zero dependence on $p$). Obtaining a $k$-independent constant-fraction bound for general polynomials approximating $\mathrm{Mod}_{q,r}$ ($q \ge 3$) remains open.
- For composite $m = \prod_{j=1}^s p_j^{k_j}$, Theorem 1 loses a factor of $s = \omega(m)$ in the disagreement density ($\frac{1}{sq} - O(d/\sqrt{n})$). Eliminating the dependence on $s = \omega(m)$ when $s \to \infty$ quickly, or proving agreement $\le \frac{1}{2} + o(1)$ for parity modulo composite $m$ at degree $d = \omega(\log n)$, remains open.

---

## 1. Preliminaries and Notation

Fix integers $n \ge 1$ and $q \ge 2$. For $x = (x_1, \dots, x_n) \in \{0,1\}^n$, write $|x| := \sum_{i=1}^n x_i$. For each residue $r \in \{0, 1, \dots, q-1\}$, define the Boolean functions (matching `TR95-027` §1, p. 2)
$$\mathrm{Mod}_{q,r}(x) := \begin{cases} 0 & \text{if } |x| \equiv r \pmod q, \\ 1 & \text{if } |x| \not\equiv r \pmod q, \end{cases} \qquad \neg\mathrm{Mod}_{q,r}(x) := 1 - \mathrm{Mod}_{q,r}(x) = \begin{cases} 1 & \text{if } |x| \equiv r \pmod q, \\ 0 & \text{if } |x| \not\equiv r \pmod q, \end{cases}$$
and partition $\{0,1\}^n$ into
$$S_r := \{x \in \{0,1\}^n : |x| \equiv r \pmod q\}, \qquad B_r := \{0,1\}^n \setminus S_r = \{x \in \{0,1\}^n : |x| \not\equiv r \pmod q\}.$$
For an integer $m \ge 2$ and an integer polynomial $t \in \mathbb{Z}[x_1, \dots, x_n]$, we say $t$ **$m$-represents** a Boolean function $f : \{0,1\}^n \to \{0,1\}$ on an input $x \in \{0,1\}^n$ if
$$f(x) = 0 \iff t(x) \equiv 0 \pmod m.$$
In particular:
- $t$ agrees with $\neg\mathrm{Mod}_{q,r}$ modulo $m$ on $x$ iff $\big(t(x) \equiv 0 \pmod m \iff x \in B_r\big)$;
- $t$ agrees with $\mathrm{Mod}_{q,r}$ modulo $m$ on $x$ iff $\big(t(x) \equiv 0 \pmod m \iff x \in S_r\big)$.

For any commutative ring $R$ with $1$ and integer $\ell \ge 0$, let $R[x_1, \dots, x_n]_{\le \ell}$ denote the $R$-module of multilinear polynomials over $R$ of total degree at most $\ell$, with $R$-basis $\{x_A : A \subseteq [n],\, |A| \le \ell\}$ where $x_A := \prod_{i \in A} x_i$ (and $x_\emptyset := 1$). Reducing any polynomial $F \in R[x_1, \dots, x_n]$ modulo the ideal $(x_1^2 - x_1, \dots, x_n^2 - x_n)$ produces a multilinear polynomial with the same evaluation on $\{0,1\}^n$ and degree at most $\deg(F)$. For any $U \subseteq \{0,1\}^n$, let $\mathrm{Res}_U : R[x_1, \dots, x_n]_{\le \ell} \to R^U$ be the evaluation (restriction) map $f \mapsto (f(x))_{x \in U}$.

For a prime $p$ and nonzero integer $z \in \mathbb{Z}$, let $v_p(z) := \max\{j \ge 0 : p^j \mid z\}$ be the $p$-adic valuation, with $v_p(0) := +\infty$. Let $\omega(m)$ denote the number of distinct prime divisors of $m \ge 1$.

---

## 2. Core Algebraic and Combinatorial Lemmas

### Lemma 1 (Sharp Weak $\mathrm{Mod}_m$-Degree on $B_r$; cf. Beck–Li 2013)

Let $n \ge 1$, $q \ge 2$, and $m \ge 1$ be integers with $\gcd(m, q) = 1$, and let $r \in \{0, 1, \dots, q-1\}$. Let $F \in \mathbb{Z}[x_1, \dots, x_n]$ be a polynomial of degree $d < n/2$ (equivalently, $d \le \lceil n/2 \rceil - 1$). If
$$F(x) \equiv 0 \pmod m \qquad \text{for all } x \in B_r,$$
then $F(x) \equiv 0 \pmod m$ for all $x \in \{0,1\}^n$. *(First proved via prime-modulus reduction by C. Beck and Y. Li, `arXiv:1304.0713v1`, 2013; we give a direct self-contained proof over $\mathbb{Z}[\zeta]/m\mathbb{Z}[\zeta]$.)*

#### Proof

If $m = 1$, the conclusion holds vacuously; assume $m \ge 2$. Replacing $F$ by its multilinear reduction modulo $(x_1^2 - x_1, \dots, x_n^2 - x_n)$ does not change its values on $\{0,1\}^n$ and does not increase its degree, so assume $F$ is multilinear of degree at most $d \le \lceil n/2 \rceil - 1$.

Let $\zeta := e^{2\pi i / q} \in \mathbb{C}$, let $\mathcal{O} := \mathbb{Z}[\zeta] \subset \mathbb{C}$, and let $R := \mathcal{O} / m \mathcal{O}$. We establish three elementary properties of $R$:

1. **$\zeta - 1$ is a unit in $R$.** In $\mathbb{C}[X]$,
   $$1 + X + X^2 + \dots + X^{q-1} = \frac{X^q - 1}{X - 1} = \prod_{a=1}^{q-1}(X - \zeta^a).$$
   Evaluating at $X = 1$ yields
   $$q = \prod_{a=1}^{q-1} (1 - \zeta^a) = (1 - \zeta) \cdot \alpha, \qquad \alpha := \prod_{a=2}^{q-1}(1 - \zeta^a) \in \mathcal{O}$$
   (with the empty product $\alpha = 1$ when $q = 2$). Since $\gcd(m, q) = 1$, there exists $u \in \mathbb{Z}$ with $u q \equiv 1 \pmod m$. Then in $R$,
   $$(\zeta - 1) \cdot (-u \alpha) = u q \equiv 1 \pmod{m \mathcal{O}},$$
   so $\zeta - 1 \in R^\times$. Likewise $\zeta \in R^\times$ since $\zeta \cdot \zeta^{q-1} = 1$.

2. **$\mathbb{Z}/m\mathbb{Z}$ embeds in $R$ ($m\mathcal{O} \cap \mathbb{Z} = m\mathbb{Z}$).** Every element of $\mathcal{O} = \mathbb{Z}[\zeta]$ is an algebraic integer (since $\zeta$ satisfies the monic integer polynomial $X^q - 1 = 0$). If $a \in m \mathcal{O} \cap \mathbb{Z}$, then $a/m \in \mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$, so $m \mid a$.

3. **Uniqueness of multilinear representations on $\{1, \zeta\}^n$ over $R$ ($m \ge 2$).** Under the affine map $y_i = 1 + (\zeta - 1) x_i$ with inverse $x_i = (\zeta - 1)^{-1}(y_i - 1)$ over $R$, the cube $\{0,1\}^n$ corresponds bijectively to $\{1, \zeta\}^n \subset R^n$ via $x_i \mapsto y_i = \zeta^{x_i}$ (since $\zeta - 1 \in R^\times$ and $m \ge 2$ imply $\zeta \ne 1$ in $R$). Suppose a multilinear polynomial $P(y) = \sum_{S \subseteq [n]} a_S y_S \in R[y_1, \dots, y_n]$ satisfies $P(y) = 0$ in $R$ for all $y \in \{1, \zeta\}^n$. Substituting $y_i = 1 + (\zeta - 1) x_i$ yields a multilinear polynomial $Q(x) = \sum_{T \subseteq [n]} b_T x_T \in R[x_1, \dots, x_n]$ vanishing on all of $\{0,1\}^n$. By Möbius inversion on $\{0,1\}^n$,
   $$b_T = \sum_{U \subseteq T} (-1)^{|T| - |U|} Q(1_U) = 0 \quad \text{in } R \quad \text{for all } T \subseteq [n]$$
   (where $1_U \in \{0,1\}^n$ is the characteristic vector of $U$). Hence $Q(x)$ is the zero polynomial in $R[x_1, \dots, x_n]$. Substituting the inverse $x_i = (\zeta - 1)^{-1}(y_i - 1)$ back into $Q(x) = 0$ recovers $P(y) = 0$ as a formal polynomial in $R[y_1, \dots, y_n]$ (since $1 + (\zeta - 1)((\zeta - 1)^{-1}(y_i - 1)) = y_i$ formally in $R[y_1, \dots, y_n]$). Therefore $a_S = 0$ in $R$ for all $S \subseteq [n]$.

Now view $F(x_1, \dots, x_n)$ in $R[x_1, \dots, x_n]$ and substitute $x_i = (\zeta - 1)^{-1}(y_i - 1)$ to obtain a multilinear polynomial
$$\widetilde{F}(y_1, \dots, y_n) = \sum_{|A| \le d} c_A y_A \in R[y_1, \dots, y_n]$$
of degree at most $d$ such that $\widetilde{F}(\zeta^{x_1}, \dots, \zeta^{x_n}) = F(x_1, \dots, x_n)$ in $R$ for all $x \in \{0,1\}^n$.

For any $x \in \{0,1\}^n$ and $y = (\zeta^{x_1}, \dots, \zeta^{x_n}) \in \{1, \zeta\}^n$:
- If $x \in S_r$, then $\sum_{i=1}^n x_i \equiv r \pmod q$, so $\prod_{i=1}^n y_i = \zeta^{|x|} = \zeta^r$ in $\mathcal{O}$ and hence in $R$, giving $\prod_{i=1}^n y_i - \zeta^r = 0$ in $R$.
- If $x \in B_r$, then by hypothesis $F(x) \equiv 0 \pmod m$, so $\widetilde{F}(y) = 0$ in $R$.

Consequently, for **every** $y \in \{1, \zeta\}^n$,
$$\left(\prod_{i=1}^n y_i\right) \widetilde{F}(y) \;=\; \zeta^r \widetilde{F}(y) \qquad \text{in } R. \tag{1}$$
For every $y_i \in \{1, \zeta\}$, we have $(y_i - 1)(y_i - \zeta) = 0$, i.e., $y_i^2 = (1 + \zeta) y_i - \zeta$ in $R$. Therefore, for each $A \subseteq [n]$ and every $y \in \{1, \zeta\}^n$,
$$\left(\prod_{i=1}^n y_i\right) y_A = \left(\prod_{i \in A} y_i^2\right)\!\left(\prod_{j \notin A} y_j\right) = \left(\prod_{i \in A} \big((1 + \zeta) y_i - \zeta\big)\right)\!\left(\prod_{j \notin A} y_j\right) = \sum_{T \subseteq A} (1 + \zeta)^{|T|} (-\zeta)^{|A| - |T|} \, y_{T \cup ([n] \setminus A)}.$$
Define the multilinear polynomial $P \in R[y_1, \dots, y_n]$ by
$$P(y) := \sum_{|A| \le d} c_A \sum_{T \subseteq A} (1 + \zeta)^{|T|} (-\zeta)^{|A| - |T|} \, y_{T \cup ([n] \setminus A)} \;-\; \sum_{|A| \le d} \zeta^r c_A y_A.$$
By (1), $P(y) = 0$ in $R$ for all $y \in \{1, \zeta\}^n$. By Property 3, every coefficient of $P(y)$ is zero in $R$.

For every $A$ with $|A| \le d$ and every $T \subseteq A$, since $T$ and $[n] \setminus A$ are disjoint,
$$|T \cup ([n] \setminus A)| = |T| + (n - |A|) \ge n - d.$$
Because $d < n/2$, we have $n - d > d$. Hence no monomial $y_{T \cup ([n] \setminus A)}$ in the first sum of $P(y)$ has degree $\le d$. Extracting the coefficient of $y_A$ in $P(y)$ for each $|A| \le d$ therefore gives
$$-\zeta^r c_A = 0 \qquad \text{in } R.$$
Multiplying by $-\zeta^{q-r} \in R$ yields $c_A = 0$ in $R$ for every $|A| \le d$. Thus $\widetilde{F}(y) = 0$ in $R$ for all $y \in \{1, \zeta\}^n$, so $F(x) \in m \mathcal{O} \cap \mathbb{Z} = m \mathbb{Z}$ (by Property 2), i.e., $F(x) \equiv 0 \pmod m$ for all $x \in \{0,1\}^n$. $\square$

---

### Lemma 2 (Surjectivity and Rank Bound for Low-Degree Polynomials on Subsets of $S_r$)

Let $n \ge 1$, $q \ge 2$, let $p$ be a prime with $p \nmid q$, let $r \in \{0, 1, \dots, q-1\}$, and let $U \subseteq S_r$ be any subset. For every integer $\ell$ with $0 \le \ell \le \lfloor n/2 \rfloor$,
$$\dim_{\mathbb{F}_p}\!\Big(\mathrm{Res}_U\big(\mathbb{F}_p[x_1, \dots, x_n]_{\le \ell}\big)\Big) \;\ge\; |U| - \sum_{i = \ell + 1}^{\lfloor n/2 \rfloor} \binom{n}{i}.$$

#### Proof

Let $D := \lfloor n/2 \rfloor$. Since $p \nmid q$, the derivative of $X^q - 1$ over $\mathbb{F}_p$ is $q X^{q-1}$, which shares no roots with $X^q - 1$ in an algebraic closure $\overline{\mathbb{F}}_p$. Thus $X^q - 1$ splits into $q$ distinct roots in its splitting field $\mathbb{K} / \mathbb{F}_p$; these roots form a cyclic subgroup of $\mathbb{K}^\times$ of order $q$, so $\mathbb{K}$ contains a primitive $q$-th root of unity $\zeta$ with $\zeta^q = 1$ and $\zeta \neq 1$ (hence $\zeta - 1 \in \mathbb{K}^\times$).

Because tensoring an $\mathbb{F}_p$-linear map with $\mathbb{K}$ preserves rank,
$$\dim_{\mathbb{F}_p}\!\Big(\mathrm{Res}_U\big(\mathbb{F}_p[x_1, \dots, x_n]_{\le \ell}\big)\Big) = \dim_{\mathbb{K}}\!\Big(\mathrm{Res}_U\big(\mathbb{K}[x_1, \dots, x_n]_{\le \ell}\big)\Big).$$

We first show that $\mathrm{Res}_{S_r}\big(\mathbb{K}[x_1, \dots, x_n]_{\le D}\big) = \mathbb{K}^{S_r}$. Using the invertible affine change of variables $y_i = 1 + (\zeta - 1) x_i \in \{1, \zeta\} \subset \mathbb{K}$ (which preserves polynomial degree), we have $\mathbb{K}[x_1, \dots, x_n]_{\le D} = \mathbb{K}[y_1, \dots, y_n]_{\le D}$ as subspaces of $\mathbb{K}^{\{0,1\}^n}$. Every function $f : S_r \to \mathbb{K}$ extends to $\{0,1\}^n$ and is therefore a $\mathbb{K}$-linear combination of the $2^n$ multilinear monomials $\{y_A : A \subseteq [n]\}$.

For each $y_j \in \{1, \zeta\}$, verify directly that
$$y_j^{-1} = 1 + \zeta^{-1} - \zeta^{-1} y_j$$
(at $y_j = 1$, the RHS is $1 + \zeta^{-1} - \zeta^{-1} = 1 = 1^{-1}$; at $y_j = \zeta$, the RHS is $1 + \zeta^{-1} - 1 = \zeta^{-1}$). Now let $A \subseteq [n]$ satisfy $|A| > D = \lfloor n/2 \rfloor$. Then $n - |A| \le \lfloor n/2 \rfloor = D$ (for $n = 2h$, $|A| \ge h + 1 \implies n - |A| \le h - 1 < h$; for $n = 2h + 1$, $|A| \ge h + 1 \implies n - |A| \le h$). On $S_r$, we have $\prod_{i=1}^n y_i = \zeta^{|x|} = \zeta^r$, and hence
$$y_A = \left(\prod_{i=1}^n y_i\right) \prod_{j \notin A} y_j^{-1} = \zeta^r \prod_{j \notin A} \big(1 + \zeta^{-1} - \zeta^{-1} y_j\big),$$
which is a polynomial in $y_1, \dots, y_n$ of degree $n - |A| \le D$. Thus every $y_A$ restricts on $S_r$ to an element of $\mathrm{Res}_{S_r}(\mathbb{K}[y_1, \dots, y_n]_{\le D})$, proving $\mathrm{Res}_{S_r}(\mathbb{K}[x_1, \dots, x_n]_{\le D}) = \mathbb{K}^{S_r}$.

Composing with the surjective restriction $\mathbb{K}^{S_r} \twoheadrightarrow \mathbb{K}^U$ yields $\mathrm{Res}_U(\mathbb{K}[x_1, \dots, x_n]_{\le D}) = \mathbb{K}^U$, which has dimension $|U|$. Finally, decomposing
$$\mathbb{K}[x_1, \dots, x_n]_{\le D} = \mathbb{K}[x_1, \dots, x_n]_{\le \ell} \;\oplus\; \mathrm{span}_{\mathbb{K}}\{ x_A : \ell + 1 \le |A| \le D \}$$
and applying subadditivity of dimension under $\mathrm{Res}_U$ gives
$$|U| = \dim_{\mathbb{K}}\!\Big(\mathrm{Res}_U\big(\mathbb{K}[x_1, \dots, x_n]_{\le D}\big)\Big) \le \dim_{\mathbb{K}}\!\Big(\mathrm{Res}_U\big(\mathbb{K}[x_1, \dots, x_n]_{\le \ell}\big)\Big) + \sum_{i = \ell + 1}^{D} \binom{n}{i}.$$
Rearranging gives the lemma. $\square$

---

### Lemma 3 (Elementary Quantitative Estimates)

1. For every integer $n \ge 1$, $\binom{n}{\lfloor n/2 \rfloor} \le \frac{2^n}{\sqrt{n}}$. Consequently, for every $0 \le d < \lceil n/2 \rceil$,
   $$\sum_{i = \lceil n/2 \rceil - d}^{\lfloor n/2 \rfloor} \binom{n}{i} \;\le\; \frac{d + 1}{\sqrt{n}} \, 2^n$$
   (and $\le \frac{d}{\sqrt{n}} 2^n$ when $n$ is odd).
2. For all integers $n \ge 1$, $q \ge 2$, and $r \in \{0, \dots, q-1\}$,
   $$\left| \frac{|S_r|}{2^n} - \frac{1}{q} \right| \;\le\; \frac{q - 1}{q} \cos^n\!\left(\frac{\pi}{q}\right).$$
3. For every integer $q \ge 3$, $\cos(\pi / q) \le e^{-2/q^2}$.

#### Proof

1. For even $n = 2h$ ($h \ge 1$), squaring $\frac{1}{2^{2h}}\binom{2h}{h} = \prod_{j=1}^h \frac{2j-1}{2j}$ gives
   $$\left(\frac{1}{2^{2h}} \binom{2h}{h}\right)^2 = \frac{1}{2h + 1} \prod_{j=1}^h \frac{(2j-1)(2j+1)}{(2j)^2} = \frac{1}{2h + 1} \prod_{j=1}^h \left(1 - \frac{1}{4j^2}\right) < \frac{1}{2h + 1} < \frac{1}{2h},$$
   so $\binom{2h}{h} < 2^{2h}/\sqrt{2h}$. For odd $n = 2h + 1$: if $h = 0$, $\binom{1}{0} = 1 \le 2/\sqrt{1}$; if $h \ge 1$, $\frac{1}{2^{2h+1}}\binom{2h+1}{h} = \frac{2h+1}{2h+2} \cdot \frac{1}{2^{2h}}\binom{2h}{h} < 1 \cdot \frac{1}{\sqrt{2h+1}}$. In $\sum_{i = \lceil n/2 \rceil - d}^{\lfloor n/2 \rfloor} \binom{n}{i}$, there are $d + 1$ terms if $n$ is even and $d$ terms if $n$ is odd, and each term is at most $\binom{n}{\lfloor n/2 \rfloor} \le 2^n / \sqrt{n}$.

2. With $\zeta = e^{2\pi i / q}$, orthogonality of characters gives $\mathbf{1}_{|x| \equiv r \pmod q} = \frac{1}{q}\sum_{a=0}^{q-1} \zeta^{a(|x| - r)}$, hence
   $$|S_r| = \frac{1}{q}\sum_{a=0}^{q-1} \zeta^{-ar} \sum_{x \in \{0,1\}^n} \zeta^{a|x|} = \frac{1}{q} \sum_{a=0}^{q-1} \zeta^{-ar} (1 + \zeta^a)^n = \frac{2^n}{q} + \frac{1}{q}\sum_{a=1}^{q-1} \zeta^{-ar}(1 + \zeta^a)^n.$$
   For each $1 \le a \le q - 1$, $|1 + \zeta^a| = |e^{-\pi i a / q} + e^{\pi i a / q}| = 2|\cos(\pi a / q)| \le 2\cos(\pi / q)$ since $\pi/q \le \pi a/q \le \pi - \pi/q$. Applying the triangle inequality gives $\big||S_r|/2^n - 1/q\big| \le \frac{q-1}{q}\cos^n(\pi/q)$.

3. Since $\sin \theta \ge \frac{2}{\pi}\theta$ for $\theta \in [0, \pi/2]$ and $\frac{\pi}{2q} \in (0, \pi/6]$ for $q \ge 3$,
   $$\cos\!\left(\frac{\pi}{q}\right) = 1 - 2\sin^2\!\left(\frac{\pi}{2q}\right) \le 1 - 2\left(\frac{1}{q}\right)^2 = 1 - \frac{2}{q^2} \le e^{-2/q^2}. \qquad \square$$

---

## 3. Main Polynomial Lower Bound: Approximate $m$-Representation of $\neg\mathrm{Mod}_{q,r}$ and Parity

### Theorem 1

Let $n \ge 1$, $q \ge 2$, and $m \ge 2$ be integers with $\gcd(m, q) = 1$, and let $s = \omega(m)$ be the number of distinct prime divisors of $m$. Let $r \in \{0, 1, \dots, q-1\}$, and let $t \in \mathbb{Z}[x_1, \dots, x_n]$ be any integer polynomial of degree $d < \lceil n/2 \rceil$. Define the disagreement sets between $t \pmod m$ and $\neg\mathrm{Mod}_{q,r}$:
$$\Delta_B := \{x \in B_r : t(x) \not\equiv 0 \pmod m\}, \qquad \Delta_r := \{x \in S_r : t(x) \equiv 0 \pmod m\}, \qquad \Delta := \Delta_B \sqcup \Delta_r.$$
Then:
$$s |\Delta_B| + |\Delta_r| \;\ge\; |S_r| - s \sum_{i = \lceil n/2 \rceil - d}^{\lfloor n/2 \rfloor} \binom{n}{i}, \tag{2}$$
and in particular
$$|\Delta| \;\ge\; \frac{|S_r|}{s} - \sum_{i = \lceil n/2 \rceil - d}^{\lfloor n/2 \rfloor} \binom{n}{i}. \tag{3}$$
Consequently,
$$\Pr_{x \sim \{0,1\}^n}\!\left[\, t(x) \equiv 0 \pmod m \iff |x| \not\equiv r \pmod q \,\right] \;\le\; 1 - \frac{1}{sq} + \frac{d + 1}{\sqrt{n}} + \frac{q - 1}{sq}\cos^n\!\left(\frac{\pi}{q}\right). \tag{4}$$

#### Proof

Write the prime-power factorization $m = \prod_{j=1}^s p_j^{k_j}$ with distinct primes $p_1, \dots, p_s$ and integers $k_1, \dots, k_s \ge 1$. For each $j \in \{1, \dots, s\}$, define
$$U_j := \{ x \in S_r \setminus \Delta_r : t(x) \not\equiv 0 \pmod{p_j^{k_j}} \}.$$
For any $x \in S_r \setminus \Delta_r$, we have $t(x) \not\equiv 0 \pmod m$. Since $\mathrm{lcm}(p_1^{k_1}, \dots, p_s^{k_s}) = m$, there must exist at least one index $j \in \{1, \dots, s\}$ such that $p_j^{k_j} \nmid t(x)$, i.e., $x \in U_j$. Thus $S_r \setminus \Delta_r = \bigcup_{j=1}^s U_j$. By averaging, choose $j^* \in \{1, \dots, s\}$ such that
$$|U_{j^*}| \;\ge\; \frac{|S_r \setminus \Delta_r|}{s} = \frac{|S_r| - |\Delta_r|}{s}.$$
Set $p := p_{j^*}$, $k := k_{j^*}$, and $U := U_{j^*} \subseteq S_r$. Since $p \mid m$ and $\gcd(m, q) = 1$, we have $p \nmid q$.

Let $\ell := \lceil n/2 \rceil - d - 1$. Since $0 \le d < \lceil n/2 \rceil$, we have $0 \le \ell \le \lceil n/2 \rceil - 1 \le \lfloor n/2 \rfloor$ and $d + \ell = \lceil n/2 \rceil - 1 < n/2$. Let $M_{\le \ell} := \{A \subseteq [n] : |A| \le \ell\}$, so $|M_{\le \ell}| = \binom{n}{\le \ell}$. Consider the $\mathbb{Z}$-module of multilinear integer polynomials of degree $\le \ell$ vanishing identically on $\Delta_B$:
$$V := \big\{ w \in \mathbb{Z}[x_1, \dots, x_n]_{\le \ell} : w(x) = 0 \text{ in } \mathbb{Z} \text{ for all } x \in \Delta_B \big\}.$$
Identifying $\mathbb{Z}[x_1, \dots, x_n]_{\le \ell} \cong \mathbb{Z}^{M_{\le \ell}}$, the module $V$ is the kernel of the integer evaluation map $\mathrm{ev}_{\Delta_B} : \mathbb{Z}^{M_{\le \ell}} \to \mathbb{Z}^{\Delta_B}$. Being a subgroup of the finitely generated free abelian group $\mathbb{Z}^{M_{\le \ell}}$, $V$ is free abelian of rank
$$\mathrm{rank}_{\mathbb{Z}}(V) = \dim_{\mathbb{Q}}(V \otimes_{\mathbb{Z}} \mathbb{Q}) = \binom{n}{\le \ell} - \dim_{\mathbb{Q}}\big(\mathrm{im}(\mathrm{ev}_{\Delta_B}) \otimes_{\mathbb{Z}} \mathbb{Q}\big) \ge \binom{n}{\le \ell} - |\Delta_B|.$$

Let $\pi_p : \mathbb{Z}[x_1, \dots, x_n]_{\le \ell} \to \mathbb{F}_p[x_1, \dots, x_n]_{\le \ell}$ be coefficient-wise reduction modulo $p$, and let $\overline{V} := \pi_p(V)$. We claim $\ker(\pi_p|_V) = pV$. Clearly $pV \subseteq \ker(\pi_p|_V)$. Conversely, if $w \in V$ satisfies $\pi_p(w) = 0$, then $w = p w'$ for some $w' \in \mathbb{Z}[x_1, \dots, x_n]_{\le \ell}$; for every $x \in \Delta_B$, $0 = w(x) = p w'(x)$ in $\mathbb{Z}$, so $w'(x) = 0$ in $\mathbb{Z}$, hence $w' \in V$ and $w = p w' \in pV$. Thus $\overline{V} \cong V / pV \cong \mathbb{F}_p^{\mathrm{rank}_{\mathbb{Z}}(V)}$, and therefore
$$\dim_{\mathbb{F}_p}(\overline{V}) = \mathrm{rank}_{\mathbb{Z}}(V) \;\ge\; \binom{n}{\le \ell} - |\Delta_B|. \tag{5}$$

Next, fix any $w \in V$ and consider $F(x) := t(x) w(x) \in \mathbb{Z}[x_1, \dots, x_n]$. Its degree satisfies $\deg(F) \le d + \ell = \lceil n/2 \rceil - 1 < n/2$. For every $x \in B_r$:
- If $x \in \Delta_B$, then $w(x) = 0$, so $F(x) = 0 \equiv 0 \pmod{p^k}$.
- If $x \in B_r \setminus \Delta_B$, then $t(x) \equiv 0 \pmod m$, and since $p^k \mid m$, $t(x) \equiv 0 \pmod{p^k}$, so $F(x) \equiv 0 \pmod{p^k}$.

Thus $F(x) \equiv 0 \pmod{p^k}$ for all $x \in B_r$. Since $\gcd(p^k, q) = 1$ and $\deg(F) < n/2$, **Lemma 1** implies that
$$t(x) w(x) \equiv 0 \pmod{p^k} \qquad \text{for all } x \in \{0,1\}^n.$$
Now let $x \in U$. By definition of $U$, $t(x) \not\equiv 0 \pmod{p^k}$, so $v_p(t(x)) \le k - 1$. Since $p^k \mid t(x) w(x)$, we have $v_p(t(x)) + v_p(w(x)) \ge k$, hence $v_p(w(x)) \ge k - v_p(t(x)) \ge 1$, i.e., $\pi_p(w)(x) = 0$ in $\mathbb{F}_p$.

Since $w \in V$ was arbitrary, we have proved $\overline{V} \subseteq \ker\big(\mathrm{Res}_U : \mathbb{F}_p[x_1, \dots, x_n]_{\le \ell} \to \mathbb{F}_p^U\big)$. By (5), rank-nullity, and **Lemma 2** (applicable since $0 \le \ell \le \lfloor n/2 \rfloor$ and $U \subseteq S_r$):
$$\binom{n}{\le \ell} - |\Delta_B| \;\le\; \dim_{\mathbb{F}_p}(\overline{V}) \;\le\; \dim_{\mathbb{F}_p}(\ker(\mathrm{Res}_U)) \;=\; \binom{n}{\le \ell} - \dim_{\mathbb{F}_p}\!\Big(\mathrm{Res}_U\big(\mathbb{F}_p[x_1, \dots, x_n]_{\le \ell}\big)\Big).$$
Canceling $\binom{n}{\le \ell}$ from both sides and applying Lemma 2 gives
$$|\Delta_B| \;\ge\; \dim_{\mathbb{F}_p}\!\Big(\mathrm{Res}_U\big(\mathbb{F}_p[x_1, \dots, x_n]_{\le \ell}\big)\Big) \;\ge\; |U| - \sum_{i = \ell + 1}^{\lfloor n/2 \rfloor} \binom{n}{i} \;\ge\; \frac{|S_r| - |\Delta_r|}{s} - \sum_{i = \lceil n/2 \rceil - d}^{\lfloor n/2 \rfloor} \binom{n}{i}.$$
Multiplying by $s$ and rearranging yields (2). Since $s \ge 1$, $s|\Delta| = s|\Delta_B| + s|\Delta_r| \ge s|\Delta_B| + |\Delta_r|$, giving (3). Dividing (3) by $2^n$ and applying Lemma 3(1)–(2) gives (4). $\square$

### Immediate Corollaries of Theorem 1

- **Corollary 1.1 (Prime-Power Modulus $m = p^k$, Arbitrary $k(n)$, Any Prime $p \nmid q$):** Setting $s = 1$ in Theorem 1 yields, for every $q \ge 2$, every prime $p \nmid q$ (including $p = 2$), every $k \ge 1$, every $r \in \{0, \dots, q-1\}$, and every degree-$d$ integer polynomial $t$ ($d < \lceil n/2 \rceil$),
  $$\Pr_{x \sim \{0,1\}^n}\!\left[\, t(x) \equiv 0 \pmod{p^k} \iff |x| \not\equiv r \pmod q \,\right] \;\le\; 1 - \frac{1}{q} + \frac{d + 1}{\sqrt{n}} + \frac{q-1}{q}\cos^n\!\left(\frac{\pi}{q}\right).$$
  The constant $1 - 1/q$ is optimal (attained by $t \equiv 0$). For $q = 2$, this recovers Green's Theorem 12 ($\frac{1}{2} + O(d/\sqrt{n})$).
- **Corollary 1.2 (Parity Modulo Arbitrary Odd Composite $m$):** Setting $q = 2$, $r = 1$ in Theorem 1 (noting $\mathrm{Mod}_{2,0} = \neg\mathrm{Mod}_{2,1}$ and $\cos(\pi/2) = 0$) yields, for every odd integer $m \ge 3$ with $s = \omega(m)$ distinct prime factors (arbitrary varying primes and prime-power exponents) and every integer polynomial $t$ of degree $d < \lceil n/2 \rceil$,
  $$\Pr_{x \sim \{0,1\}^n}\!\left[\, t(x) \equiv 0 \pmod m \iff |x| \equiv 0 \pmod 2 \,\right] \;\le\; 1 - \frac{1}{2s} + \frac{d + 1}{\sqrt{n}}.$$
  For any fixed $s$ (or any $s = o(\sqrt{n}/d)$) and degree $d = o(\sqrt{n}/s)$, no degree-$d$ polynomial $m$-represents Parity on more than $1 - \frac{1}{2s} + o(1)$ of $\{0,1\}^n$.

---

## 4. Exponential Lower Bounds for `exact-of-ACC(p)` Circuits

Recall (`TR95-027` §2, p. 4): an **exact gate** over $M$ Boolean inputs $z_1, \dots, z_M \in \{0,1\}$ with integer weights $w_1, \dots, w_M \in \mathbb{Z}$ and threshold $\theta \in \mathbb{Z}$ outputs $1$ iff $\sum_{i=1}^M w_i z_i = \theta$; its weight (termed "size" in `TR95-027`) is $W := \sum_{i=1}^M |w_i|$. An **`exact-of-ACC(p)` circuit** of depth $d_0 + 1$ consists of a single exact gate fed by $M$ distinct $\mathrm{ACC}(p)$ subcircuits $c_1, \dots, c_M$ (each of depth at most $d_0$ in AND, OR, $\mathrm{Mod}_p$ gates with free NOT gates, and containing at most $S$ gates).

For completeness, we include brief self-contained proofs of the two standard circuit-to-polynomial lemmas used below.

### Lemma 4 (Beigel–Tarui Modulus-Amplifying Polynomial)

For every integer $K \ge 1$, the integer polynomial
$$Q_K(z) := 1 - (1 - z)^K \sum_{j=0}^{K-1} \binom{K + j - 1}{j} z^j \;\in\; \mathbb{Z}[z]$$
has degree $2K - 1$ and satisfies, for every integer $m \ge 2$ and every $z \in \mathbb{Z}$:
$$z \equiv 0 \pmod m \implies Q_K(z) \equiv 0 \pmod{m^K}, \qquad z \equiv 1 \pmod m \implies Q_K(z) \equiv 1 \pmod{m^K}.$$

#### Proof

Clearly $Q_K \in \mathbb{Z}[z]$ has degree at most $2K - 1$ (in fact exactly $2K - 1$ since the leading coefficient is $(-1)^{K+1}\binom{2K-2}{K-1} \neq 0$), and $(1 - z)^K$ divides $1 - Q_K(z)$ in $\mathbb{Z}[z]$, giving the second implication immediately. For the first implication, in the formal power series ring $\mathbb{Z}[[z]]$,
$$(1 - z)^{-K} = \sum_{j=0}^\infty \binom{K + j - 1}{j} z^j,$$
so $(1 - z)^K \sum_{j=0}^{K-1} \binom{K + j - 1}{j} z^j = 1 - (1 - z)^K \sum_{j=K}^\infty \binom{K+j-1}{j} z^j \equiv 1 \pmod{z^K \mathbb{Z}[[z]]}$. Since $Q_K(z)$ is a polynomial in $\mathbb{Z}[z]$, all coefficients of $z^0, z^1, \dots, z^{K-1}$ in $Q_K(z)$ vanish, so $z^K \mid Q_K(z)$ in $\mathbb{Z}[z]$. Hence $m \mid z \implies m^K \mid z^K \mid Q_K(z)$. $\square$

---

### Lemma 5 (Razborov–Smolensky Polynomial Approximation for $\mathrm{ACC}(p)$)

Let $p \ge 2$ be any prime, and let $c_1, \dots, c_M : \{0,1\}^n \to \{0,1\}$ be $\mathrm{ACC}(p)$ circuits, each of depth at most $d_0 \ge 1$ and gate count at most $S \ge 1$. For any integer $\ell \ge 1$, there exist integer polynomials $t_1, \dots, t_M \in \mathbb{Z}[x_1, \dots, x_n]$ of degree at most $((p - 1)\ell)^{d_0}$ and a set $G_0 \subseteq \{0,1\}^n$ of size $|G_0| \ge (1 - M S p^{-\ell}) 2^n$ such that
$$t_i(x) \equiv c_i(x) \pmod p \qquad \text{for all } x \in G_0 \text{ and all } i \in \{1, \dots, M\}.$$

#### Proof

Construct a randomized polynomial $\widetilde{c}_i \in \mathbb{Z}[x_1, \dots, x_n]$ for each $c_i$ bottom-up by induction on gate depth:
- Input $x_j$ (or constant): exact polynomial of degree $\le 1$, error $0$.
- NOT gate $\neg g$: replace by $1 - \tilde{g}$ (preserves degree and error).
- $\mathrm{Mod}_p$ gate on inputs $g_1, \dots, g_u$: replace by $\big(\sum_{j=1}^u \tilde{g}_j\big)^{p-1}$ (multiplies degree by $p - 1$; by Fermat's Little Theorem, $a^{p-1} \equiv \mathbf{1}_{a \not\equiv 0 \pmod p} \pmod p$, adding $0$ error).
- OR gate $\bigvee_{j=1}^u g_j$: pick independent uniform $r^{(1)}, \dots, r^{(\ell)} \in \{0, \dots, p-1\}^u$ and set
  $$\widetilde{\mathrm{OR}}(\tilde{g}_1, \dots, \tilde{g}_u) := 1 - \prod_{a=1}^\ell \left(1 - \left(\sum_{j=1}^u r^{(a)}_j \tilde{g}_j\right)^{p-1}\right).$$
  This multiplies degree by at most $(p - 1)\ell$. If all $\tilde{g}_j \equiv 0 \pmod p$, then $\widetilde{\mathrm{OR}} \equiv 0 \pmod p$ always; if some $\tilde{g}_{j^*} \equiv 1 \pmod p$, then conditioning on $(r^{(a)}_j)_{j \neq j^*}$ leaves a unique choice of $r^{(a)}_{j^*} \in \{0, \dots, p-1\}$ making the sum $\equiv 0 \pmod p$, so each factor vanishes mod $p$ independently with probability $1 - 1/p$, giving $\widetilde{\mathrm{OR}} \equiv 1 \pmod p$ with probability $1 - p^{-\ell}$.
- AND gate $\bigwedge_{j=1}^u g_j = \neg \bigvee_{j=1}^u \neg g_j$: apply $1 - \widetilde{\mathrm{OR}}(1 - \tilde{g}_1, \dots, 1 - \tilde{g}_u)$ (same degree multiplier $(p-1)\ell$ and error at most $p^{-\ell}$).

Over $d_0$ layers, each $\widetilde{c}_i$ has degree at most $((p-1)\ell)^{d_0}$. For any fixed $x \in \{0,1\}^n$, a union bound over all $\le M S$ gates across $c_1, \dots, c_M$ shows $\Pr[\exists i \in [M],\, \widetilde{c}_i(x) \not\equiv c_i(x) \pmod p] \le M S p^{-\ell}$. Averaging over uniform $x \in \{0,1\}^n$ yields a deterministic choice of $(t_1, \dots, t_M)$ agreeing with $(c_1, \dots, c_M)$ modulo $p$ simultaneously on at least $(1 - M S p^{-\ell}) 2^n$ inputs. $\square$

---

### Theorem 2 (Exponential Lower Bounds for `exact-of-ACC(p)` Approximating $\mathrm{Mod}_{q,r}$ and $\neg\mathrm{Mod}_{q,r}$)

Let $p \ge 2$ be any prime (including $p = 2$), let $q \ge 2$ be any integer with $p \nmid q$, let $r \in \{0, 1, \dots, q-1\}$, and let $d_0 \ge 1$ be an integer. Let $C_n$ be an `exact-of-ACC(p)` circuit on $n$ variables of depth $d_0 + 1$, having $M \ge 1$ distinct depth-$d_0$ $\mathrm{ACC}(p)$ subcircuits of gate count at most $S \ge 1$, and exact-gate weight $W = \sum_{i=1}^M |w_i| \ge 1$.

**(a) Approximating $\mathrm{Mod}_{q,r}$.** Let $\eta \in (0, 1)$, $\ell := \lceil \log_p(M S / \eta) \rceil$, $K := \lceil \log_p(2W + 1) \rceil$, and
$$D_a := (2K - 1) \big((p - 1)\ell\big)^{d_0}.$$
If $D_a < \lceil n/2 \rceil$, then
$$\Pr_{x \sim \{0,1\}^n}\big[ C_n(x) = \mathrm{Mod}_{q,r}(x) \big] \;\le\; 1 - \frac{1}{q} + \eta + \frac{D_a + 1}{\sqrt{n}} + \frac{q-1}{q}\cos^n\!\left(\frac{\pi}{q}\right). \tag{6}$$

**(b) Approximating $\neg\mathrm{Mod}_{q,r}$.** Assume $q \ge 3$ (for $q = 2$, $\neg\mathrm{Mod}_{2,r} = \mathrm{Mod}_{2, 1-r}$ is already covered by part (a)). Let $m \in \{1, \dots, n - 1\}$ be such that $\varepsilon_m := q \cos^m(\pi/q) < 1$, and set $n' := n - m$. Let $\eta \in (0, 1)$, $\ell := \lceil \log_p(M S / \eta) \rceil$, $K := \lceil \log_p(2W + 1) \rceil$, $K' := (q - 1) K$, and
$$D_b := (q - 1)(2K' - 1) \big((p - 1)\ell\big)^{d_0}.$$
If $D_b < \lceil n'/2 \rceil$, then
$$\Pr_{x \sim \{0,1\}^n}\big[ C_n(x) = \neg\mathrm{Mod}_{q,r}(x) \big] \;\le\; 1 - \frac{1 - \varepsilon_m}{q(q - 1)} + \eta + \frac{D_b + 1}{(q - 1)\sqrt{n'}}. \tag{7}$$

**(c) Asymptotic Corollary (Green's Conjecture).** Fix any prime $p \ge 2$, any integer $q \ge 2$ with $p \nmid q$, any $r \in \{0, \dots, q-1\}$, and any constant depth $d_0 \ge 1$. For any family $\{C_n\}$ of depth-$(d_0 + 1)$ `exact-of-ACC(p)` circuits with $\max(M, S, W) \le 2^{r(n)}$ where $r(n) = o\big(n^{\frac{1}{2(d_0 + 1)}}\big)$:
$$\Pr_{x \sim \{0,1\}^n}\big[ C_n(x) = \mathrm{Mod}_{q,r}(x) \big] \le 1 - \frac{1}{q} + o(1), \qquad \Pr_{x \sim \{0,1\}^n}\big[ C_n(x) = \neg\mathrm{Mod}_{q,r}(x) \big] \le 1 - \frac{1}{q(q-1)} + o(1).$$
In particular, computing $\mathrm{Mod}_{q,r}$ or $\neg\mathrm{Mod}_{q,r}$ with a depth-$(d_0 + 1)$ `exact-of-ACC(p)` circuit requires total size (or exact-gate weight) $2^{\Omega(n^{1/(2(d_0 + 1))})}$.

#### Proof

Let $c_1, \dots, c_M$ be the $\mathrm{ACC}(p)$ subcircuits of $C_n$, with integer weights $w_1, \dots, w_M$ and threshold $\theta$, and write $L(x) := \sum_{i=1}^M w_i c_i(x) - \theta \in \mathbb{Z}$, so $C_n(x) = 1 \iff L(x) = 0$.

If $|\theta| > W$, then $|L(x)| \ge |\theta| - \sum_{i=1}^M |w_i| c_i(x) \ge |\theta| - W > 0$ for all $x \in \{0,1\}^n$, so $C_n \equiv 0$ identically. In that case:
- $\Pr[C_n(x) = \mathrm{Mod}_{q,r}(x)] = |S_r|/2^n \le \frac{1}{q} + \frac{q-1}{q}\cos^n(\pi/q) \le 1 - \frac{1}{q} + \frac{q-1}{q}\cos^n(\pi/q)$ (since $q \ge 2 \implies 1/q \le 1 - 1/q$), verifying (6);
- $\Pr[C_n(x) = \neg\mathrm{Mod}_{q,r}(x)] = 1 - |S_r|/2^n \le 1 - \frac{1}{q} + \frac{q-1}{q}\cos^n(\pi/q)$. Since $q \ge 3$, $n > m$, and $\varepsilon_m = q\cos^m(\pi/q) < 1$, we have $\frac{q-1}{q}\cos^n(\pi/q) < \frac{q-1}{q^2}\varepsilon_m$, while $\frac{1}{q} - \frac{1-\varepsilon_m}{q(q-1)} - \frac{q-1}{q^2}\varepsilon_m = \frac{q(q-2) - (q^2 - 3q + 1)\varepsilon_m}{q^2(q-1)} > \frac{q(q-2) - (q^2 - 3q + 1)}{q^2(q-1)} = \frac{q - 1}{q^2(q-1)} > 0$. Thus $\Pr[C_n(x) = \neg\mathrm{Mod}_{q,r}(x)] < 1 - \frac{1-\varepsilon_m}{q(q-1)}$, verifying (7) unconditionally.

Thus assume $|\theta| \le W$. Then for every $x \in \{0,1\}^n$,
$$|L(x)| \;\le\; W + |\theta| \;\le\; 2W \;<\; p^K. \tag{8}$$

**Proof of (a):** By Lemma 5 with parameter $\ell = \lceil \log_p(MS/\eta) \rceil$, we have $MS p^{-\ell} \le \eta$, so there exist integer polynomials $t_1, \dots, t_M$ of degree at most $((p-1)\ell)^{d_0}$ and a set $G_0 \subseteq \{0,1\}^n$ with $|G_0| \ge (1 - \eta)2^n$ such that $t_i(x) \equiv c_i(x) \pmod p$ for all $x \in G_0$ and $i \in [M]$. Define
$$t(x) := \sum_{i=1}^M w_i Q_K(t_i(x)) - \theta \;\in\; \mathbb{Z}[x_1, \dots, x_n].$$
Then $\deg(t) \le (2K - 1)((p-1)\ell)^{d_0} = D_a < \lceil n/2 \rceil$. For every $x \in G_0$, since $c_i(x) \in \{0,1\}$ and $t_i(x) \equiv c_i(x) \pmod p$, Lemma 4 yields $Q_K(t_i(x)) \equiv c_i(x) \pmod{p^K}$, so $t(x) \equiv L(x) \pmod{p^K}$. By (8), $|L(x)| < p^K$, so for all $x \in G_0$:
$$t(x) \equiv 0 \pmod{p^K} \iff L(x) = 0 \iff C_n(x) = 1.$$
Let $E := \{x \in \{0,1\}^n : C_n(x) \neq \mathrm{Mod}_{q,r}(x)\}$ and let $\Delta$ be the disagreement set of $t \pmod{p^K}$ with $\neg\mathrm{Mod}_{q,r}$ (i.e., $t(x) \equiv 0 \pmod{p^K} \iff x \in B_r$). For any $x \in G_0$, $C_n(x) = \mathrm{Mod}_{q,r}(x)$ iff $(C_n(x) = 1 \iff x \in B_r)$ iff $(t(x) \equiv 0 \pmod{p^K} \iff x \in B_r)$, so $\Delta \cap G_0 \subseteq E$. Hence $|\Delta| \le |E| + |\{0,1\}^n \setminus G_0| \le |E| + \eta 2^n$. Applying Theorem 1 (with $s = 1$, modulus $p^K$, degree $D_a$) gives
$$\frac{|E|}{2^n} \ge \frac{|\Delta|}{2^n} - \eta \ge \frac{1}{q} - \eta - \frac{D_a + 1}{\sqrt{n}} - \frac{q-1}{q}\cos^n\!\left(\frac{\pi}{q}\right),$$
which is (6).

**Proof of (b):** Construct $t_1, \dots, t_M$ and $G_0$ as in (a) with $|G_0| \ge (1 - \eta)2^n$, and now define
$$t(x) := \sum_{i=1}^M w_i Q_{K'}(t_i(x)) - \theta \;\in\; \mathbb{Z}[x_1, \dots, x_n],$$
where $K' = (q - 1) K$. By Lemma 4, for every $x \in G_0$, $t(x) \equiv L(x) \pmod{p^{K'}}$.

Let $E := \{x \in \{0,1\}^n : C_n(x) \neq \neg\mathrm{Mod}_{q,r}(x)\}$, set $E^* := E \cup (\{0,1\}^n \setminus G_0)$ (so $|E^*| \le |E| + \eta 2^n$), and partition $E^* = E^*_r \sqcup E^*_B$ where $E^*_r := E^* \cap S_r$ and $E^*_B := E^* \cap B_r$.

Write $x = (x', u) \in \{0,1\}^{n'} \times \{0,1\}^m$. For each $j \in \{0, \dots, q-1\}$, define
$$W_j := \{u \in \{0,1\}^m : |u| \equiv j \pmod q\}, \qquad S'_j := \{x' \in \{0,1\}^{n'} : |x'| \equiv j \pmod q\}.$$
By Lemma 3(2), since $\varepsilon_m = q \cos^m(\pi/q) < 1$, every $W_j$ satisfies
$$|W_j| \ge 2^m \left(\frac{1}{q} - \frac{q-1}{q}\cos^m\!\left(\frac{\pi}{q}\right)\right) > \frac{1 - \varepsilon_m}{q} \, 2^m > 0.$$

Now select uniformly at random a shift $a_0 \in \{0, 1, \dots, q-1\}$ and independent strings $u_s \in W_{(a_0 + s) \bmod q}$ for $s = 1, \dots, q - 1$, and define the polynomial on $\{0,1\}^{n'}$:
$$P_{a_0, \mathbf{u}}(x') := \prod_{s=1}^{q-1} t(x', u_s) \;\in\; \mathbb{Z}[x'_1, \dots, x'_{n'}].$$
Its degree is at most $(q - 1)\deg(t) \le (q - 1)(2K' - 1)((p-1)\ell)^{d_0} = D_b < \lceil n'/2 \rceil$. Let $\Delta(a_0, \mathbf{u}) \subseteq \{0,1\}^{n'}$ be the disagreement set between $P_{a_0, \mathbf{u}} \pmod{p^{K'}}$ and $\neg\mathrm{Mod}_{q, (r - a_0) \bmod q}$ on $\{0,1\}^{n'}$.

We bound $\Delta(a_0, \mathbf{u})$ pointwise on $S'_{(r - a_0) \bmod q}$ and its complement $B'_{(r - a_0) \bmod q} = \{0,1\}^{n'} \setminus S'_{(r - a_0) \bmod q}$:
- **Case 1: $x' \in S'_{(r - a_0) \bmod q}$.** For each $s \in \{1, \dots, q-1\}$, $|x'| + |u_s| \equiv (r - a_0) + (a_0 + s) \equiv r + s \not\equiv r \pmod q$, so $(x', u_s) \in B_r$. If $(x', u_s) \notin E^*$ for all $s \in \{1, \dots, q-1\}$, then for each $s$ we have $(x', u_s) \in G_0$ and $C_n(x', u_s) = \neg\mathrm{Mod}_{q,r}(x', u_s) = 0$, meaning $0 < |L(x', u_s)| < p^K$ (by (8)) and $t(x', u_s) \equiv L(x', u_s) \pmod{p^{K'}}$. Thus $P_{a_0, \mathbf{u}}(x') \equiv \prod_{s=1}^{q-1} L(x', u_s) \pmod{p^{K'}}$, and
  $$0 \;<\; \left|\prod_{s=1}^{q-1} L(x', u_s)\right| \;<\; (p^K)^{q-1} = p^{K'},$$
  so $P_{a_0, \mathbf{u}}(x') \not\equiv 0 \pmod{p^{K'}}$ and $x' \notin \Delta(a_0, \mathbf{u})$. By contraposition,
  $$\mathbf{1}_{x' \in \Delta(a_0, \mathbf{u})} \;\le\; \sum_{s=1}^{q-1} \mathbf{1}_{(x', u_s) \in E^*_B}.$$
- **Case 2: $x' \in B'_{(r - a_0) \bmod q}$.** There is a unique $s_0 \in \{1, \dots, q-1\}$ such that $|x'| \equiv r - a_0 - s_0 \pmod q$. Then $|x'| + |u_{s_0}| \equiv r \pmod q$, so $(x', u_{s_0}) \in S_r$. If $(x', u_{s_0}) \notin E^*$, then $(x', u_{s_0}) \in G_0$ and $C_n(x', u_{s_0}) = \neg\mathrm{Mod}_{q,r}(x', u_{s_0}) = 1$, so $L(x', u_{s_0}) = 0$, hence $t(x', u_{s_0}) \equiv 0 \pmod{p^{K'}}$, and therefore $P_{a_0, \mathbf{u}}(x') \equiv 0 \pmod{p^{K'}}$ and $x' \notin \Delta(a_0, \mathbf{u})$. By contraposition,
  $$\mathbf{1}_{x' \in \Delta(a_0, \mathbf{u})} \;\le\; \mathbf{1}_{(x', u_{s_0}) \in E^*_r}.$$

Now take the expectation of $|\Delta(a_0, \mathbf{u})|$ over uniform $a_0 \in \{0, \dots, q-1\}$ and uniform $u_s \in W_{(a_0+s)\bmod q}$:
- From Case 1:
  $$\mathbb{E}\big[|\Delta(a_0, \mathbf{u}) \cap S'_{r - a_0}|\big] \;\le\; \frac{1}{q} \sum_{a_0=0}^{q-1} \sum_{x' \in S'_{r - a_0}} \sum_{s=1}^{q-1} \frac{|\{u \in W_{a_0 + s} : (x', u) \in E^*_B\}|}{|W_{a_0 + s}|} \;\le\; \frac{1}{(1 - \varepsilon_m) 2^m} \sum_{a_0=0}^{q-1} \sum_{x' \in S'_{r - a_0}} \sum_{s=1}^{q-1} |\{u \in W_{a_0 + s} : (x', u) \in E^*_B\}|.$$
  For every $(x', u) \in E^*_B$, there is a unique $a_0 \equiv r - |x'| \pmod q$ with $x' \in S'_{r - a_0}$, and since $|x'| + |u| \not\equiv r \pmod q$, we have $|u| \equiv a_0 + s \pmod q$ for a unique $s \in \{1, \dots, q-1\}$. Hence every element of $E^*_B$ is counted **exactly once** in the triple sum, giving
  $$\mathbb{E}\big[|\Delta(a_0, \mathbf{u}) \cap S'_{r - a_0}|\big] \;\le\; \frac{|E^*_B|}{(1 - \varepsilon_m) 2^m}.$$
- From Case 2:
  $$\mathbb{E}\big[|\Delta(a_0, \mathbf{u}) \cap B'_{r - a_0}|\big] \;\le\; \frac{1}{q} \sum_{a_0=0}^{q-1} \sum_{s_0=1}^{q-1} \sum_{x' \in S'_{r - a_0 - s_0}} \frac{|\{u \in W_{a_0 + s_0} : (x', u) \in E^*_r\}|}{|W_{a_0 + s_0}|} \;\le\; \frac{1}{(1 - \varepsilon_m) 2^m} \sum_{a_0=0}^{q-1} \sum_{s_0=1}^{q-1} \sum_{x' \in S'_{r - a_0 - s_0}} |\{u \in W_{a_0 + s_0} : (x', u) \in E^*_r\}|.$$
  For every $(x', u) \in E^*_r$, we have $|x'| + |u| \equiv r \pmod q$, so $(x', u)$ is counted whenever $a_0 \in \{0, \dots, q-1\}$ and $s_0 \in \{1, \dots, q-1\}$ satisfy $a_0 + s_0 \equiv |u| \pmod q$ (equivalently $a_0 \not\equiv |u| \pmod q$, with unique $s_0 \equiv |u| - a_0 \pmod q$). There are **exactly $q - 1$** such pairs $(a_0, s_0)$, so every element of $E^*_r$ is counted exactly $q - 1$ times, giving
  $$\mathbb{E}\big[|\Delta(a_0, \mathbf{u}) \cap B'_{r - a_0}|\big] \;\le\; \frac{(q - 1) |E^*_r|}{(1 - \varepsilon_m) 2^m}.$$

Adding the two bounds and dividing by $2^{n'}$ (using $2^{n'} \cdot 2^m = 2^n$):
$$\mathbb{E}\!\left[\frac{|\Delta(a_0, \mathbf{u})|}{2^{n'}}\right] \;\le\; \frac{(q - 1)|E^*_r| + |E^*_B|}{(1 - \varepsilon_m) 2^n} \;\le\; \frac{q - 1}{1 - \varepsilon_m} \cdot \frac{|E^*|}{2^n} \;\le\; \frac{q - 1}{1 - \varepsilon_m}\left(\frac{|E|}{2^n} + \eta\right). \tag{9}$$

On the other hand, for every $(a_0, \mathbf{u})$, Theorem 1 (with $s = 1$, modulus $p^{K'}$, degree $D_b$, residue $(r - a_0) \bmod q$ on $n'$ variables) and Lemma 3(1) yield
$$\frac{|\Delta(a_0, \mathbf{u})|}{2^{n'}} \;\ge\; \frac{|S'_{(r - a_0) \bmod q}|}{2^{n'}} - \frac{D_b + 1}{\sqrt{n'}}.$$
Taking the expectation over uniform $a_0 \in \{0, \dots, q-1\}$ gives $\mathbb{E}_{a_0}\big[|S'_{(r-a_0)\bmod q}| / 2^{n'}\big] = \frac{1}{q} \cdot \frac{2^{n'}}{2^{n'}} = \frac{1}{q}$ **exactly** (since the slices $S'_0, \dots, S'_{q-1}$ partition $\{0,1\}^{n'}$). Combining with (9):
$$\frac{1}{q} - \frac{D_b + 1}{\sqrt{n'}} \;\le\; \frac{q - 1}{1 - \varepsilon_m}\left(\frac{|E|}{2^n} + \eta\right).$$
Multiplying by $\frac{1 - \varepsilon_m}{q - 1}$ and using $1 - \varepsilon_m \le 1$ gives
$$\frac{|E|}{2^n} \;\ge\; \frac{1 - \varepsilon_m}{q(q - 1)} - \eta - \frac{D_b + 1}{(q - 1)\sqrt{n'}},$$
which is (7).

**Proof of (c):** Take $\eta := 1/n$ and (for part (b) with $q \ge 3$) $m := \lceil \frac{q^2}{2}\ln(qn) \rceil$, so by Lemma 3(3), $\varepsilon_m = q \cos^m(\pi/q) \le 1/n$ and $n' = n - m = (1 - o(1))n$. Under $\max(M, S, W) \le 2^{r(n)}$ with $r(n) = o(n^{1/(2(d_0+1))})$ (assuming without loss of generality $r(n) \ge \log_2 n$), we have $\ell = O_p(r(n))$ and $K = O_p(r(n))$, so $D_a, D_b = O_{p, q, d_0}(r(n)^{d_0 + 1}) = o(\sqrt{n})$. Substituting into (6) and (7) gives part (c). $\square$

---

## 5. General Polynomials Approximately $p^k$-Representing $\mathrm{Mod}_{q,r}$

For a general degree-$d$ integer polynomial $t \in \mathbb{Z}[x_1, \dots, x_n]$ approximately $p^k$-representing $\mathrm{Mod}_{q,r}$ ($q \ge 3$, where $t(x) \equiv 0 \pmod{p^k}$ on the smaller slice $S_r$), we cannot apply Toda modulus amplification because $t$ need not come from Boolean subcircuits. Nonetheless, combining the averaged suffix-product reduction with an explicit dual weighting over valuation thresholds $p^{k+a}$ yields an unconditional bound with **zero dependence on the prime $p$** (and only $O(1/k)$ decay for $q = 3$, handling growing $k = o(\sqrt{n}/d)$).

### Theorem 3

Let $n \ge 2$, $q \ge 3$, $k \ge 1$, $r \in \{0, \dots, q-1\}$, and let $p$ be any prime with $p \nmid q$. Let $t \in \mathbb{Z}[x_1, \dots, x_n]$ be any integer polynomial of degree $d \ge 0$, and let
$$E := \{x \in S_r : t(x) \not\equiv 0 \pmod{p^k}\} \;\sqcup\; \{x \in B_r : t(x) \equiv 0 \pmod{p^k}\}$$
be the set of disagreements between $t \pmod{p^k}$ and $\mathrm{Mod}_{q,r}$. Let $m \in \{1, \dots, n - 1\}$ satisfy $\varepsilon_m := q\cos^m(\pi/q) < 1$, set $n' := n - m$, and assume $(q - 1) d < \lceil n'/2 \rceil$. Then:

1. For **$q = 3$**:
   $$\frac{|E|}{2^n} \;\ge\; \frac{1 - \varepsilon_m}{6(2k - 1)} - \frac{2d + 1}{2\sqrt{n'}}.$$
   In particular, taking $m = \lceil \log_2(3n) \rceil$ (so $\varepsilon_m \le 1/n$), if $d \ge 1$ and $k \cdot d = o(\sqrt{n})$ (or trivially if $d = 0$, since any constant disagrees with $\mathrm{Mod}_{3,r}$ on at least $\frac{1}{3} - o(1) > \frac{1}{13k}$), then $t$ cannot agree with $\mathrm{Mod}_{3,r}$ modulo $p^k$ on $1 - \frac{1}{13k}$ of $\{0,1\}^n$ for large $n$.

2. For **every $q \ge 3$**:
   $$\frac{|E|}{2^n} \;\ge\; \frac{1 - \varepsilon_m}{q\big(q^{(q-2)(k-1) + 1} - 1\big)} - \frac{(q - 1) d + 1}{(q - 1)\sqrt{n'}}.$$

#### Proof

Set $E_r := E \cap S_r$, $E_B := E \cap B_r$, and $N := (q - 2)(k - 1)$. Using the notation $W_j, S'_j$ from Theorem 2(b), select uniformly at random $a_0 \in \{0, \dots, q-1\}$ and independent $u_s \in W_{(a_0 + s)\bmod q}$ ($s = 1, \dots, q - 1$), and set $P_{a_0, \mathbf{u}}(x') := \prod_{s=1}^{q-1} t(x', u_s)$ (degree at most $(q - 1) d < \lceil n'/2 \rceil$).

For each integer $a \in \{0, 1, \dots, N\}$, consider $P_{a_0, \mathbf{u}}(x')$ modulo $p^{k + a}$ as an approximation to $\neg\mathrm{Mod}_{q, (r - a_0)\bmod q}$ on $\{0,1\}^{n'}$, and let $\Delta^{(a)}(a_0, \mathbf{u}) \subseteq \{0,1\}^{n'}$ be its disagreement set. Define $\tilde{v}(x) := \min(v_p(t(x)),\, k - 1) \in \{0, 1, \dots, k - 1\}$.

Analyze the two cases for a given $x' \in \{0,1\}^{n'}$:
- **Case 1: $x' \in S'_{r - a_0}$.** Each $(x', u_s) \in B_r$. If $x' \in \Delta^{(a)}(a_0, \mathbf{u})$, then $v_p(P_{a_0, \mathbf{u}}(x')) = \sum_{s=1}^{q-1} v_p(t(x', u_s)) \ge k + a$. Thus either some $(x', u_s) \in E_B$ (meaning $v_p(t(x', u_s)) \ge k$), or else $v_p(t(x', u_s)) = \tilde{v}(x', u_s) \le k - 1$ for all $s$ and $\sum_{s=1}^{q-1} \tilde{v}(x', u_s) \ge k + a$. Hence
  $$\mathbf{1}_{x' \in \Delta^{(a)}(a_0, \mathbf{u})} \;\le\; \sum_{s=1}^{q-1} \mathbf{1}_{(x', u_s) \in E_B} \;+\; \mathbf{1}\!\left(\sum_{s=1}^{q-1} \tilde{v}(x', u_s) \ge k + a\right).$$
- **Case 2: $x' \in S'_{r - a_0 - s_0}$ for the unique $s_0 \in \{1, \dots, q-1\}$.** Here $(x', u_{s_0}) \in S_r$ and $(x', u_s) \in B_r$ for $s \neq s_0$. If $x' \in \Delta^{(a)}(a_0, \mathbf{u})$, then $\sum_{s=1}^{q-1} v_p(t(x', u_s)) < k + a$. Thus either $(x', u_{s_0}) \in E_r$ (meaning $v_p(t(x', u_{s_0})) < k$), or else $v_p(t(x', u_{s_0})) \ge k$ and $\sum_{s \neq s_0} \tilde{v}(x', u_s) \le \sum_{s \neq s_0} v_p(t(x', u_s)) < a$. Hence
  $$\mathbf{1}_{x' \in \Delta^{(a)}(a_0, \mathbf{u})} \;\le\; \mathbf{1}_{(x', u_{s_0}) \in E_r} \;+\; \mathbf{1}\!\left(\sum_{s \neq s_0} \tilde{v}(x', u_s) < a\right).$$

Now fix $x' \in \{0,1\}^{n'}$ and set $b(x') := (r - |x'|) \bmod q$. Define independent random strings $u^{(j)} \sim \mathrm{Unif}(W_{(b(x') + j)\bmod q})$ for $j = 1, \dots, q - 1$, and random variables $\widetilde{X}_j(x') := \tilde{v}(x', u^{(j)}) \in \{0, 1, \dots, k - 1\}$.
- In Case 1, for each fixed $x' \in \{0,1\}^{n'}$, the unique shift $a_0$ with $x' \in S'_{r - a_0}$ is $a_0 = b(x')$, for which $u_s \sim \mathrm{Unif}(W_{(b(x') + s)\bmod q})$ ($s = 1, \dots, q - 1$), so $(\tilde{v}(x', u_1), \dots, \tilde{v}(x', u_{q-1}))$ has the exact joint distribution of $(\widetilde{X}_1(x'), \dots, \widetilde{X}_{q-1}(x'))$.
- In Case 2, for each fixed $x' \in \{0,1\}^{n'}$ and each $s_0 \in \{1, \dots, q-1\}$, the unique shift $a_0$ with $x' \in S'_{r - a_0 - s_0}$ is $a_0 = (b(x') - s_0) \bmod q$. As $s$ ranges over $\{1, \dots, q - 1\} \setminus \{s_0\}$, the residue $(s - s_0) \bmod q$ ranges bijectively over $\{1, \dots, q - 1\} \setminus \{q - s_0\}$, so $(a_0 + s) \bmod q = (b(x') + (s - s_0)) \bmod q$ ranges bijectively over $\{(b(x') + j) \bmod q : j \in \{1, \dots, q - 1\} \setminus \{q - s_0\}\}$. Since the $u_s$ are independent, the sum $\sum_{s \neq s_0} \tilde{v}(x', u_s)$ has the exact distribution of $\sum_{j \neq q - s_0} \widetilde{X}_j(x')$.

Summing over $x' \in \{0,1\}^{n'}$ and averaging over uniform $a_0 \in \{0, \dots, q-1\}$ and $\mathbf{u}$ — using the exact same counting of $E_B$ (each point counted once) and $E_r$ (each point counted $q - 1$ times) as in Theorem 2(b) — yields, for every $a \in \{0, 1, \dots, N\}$,
$$\mathbb{E}_{a_0, \mathbf{u}}\!\left[\frac{|\Delta^{(a)}(a_0, \mathbf{u})|}{2^{n'}}\right] \;\le\; \frac{(q - 1)|E_r| + |E_B|}{(1 - \varepsilon_m) 2^n} + \frac{1}{q} \, \mathbb{E}_{x', \mathbf{u}^{(\cdot)}}\!\big[w(a; \widetilde{X}_1, \dots, \widetilde{X}_{q-1})\big], \tag{10}$$
where for any tuple $X = (X_1, \dots, X_{q-1}) \in \{0, \dots, k - 1\}^{q-1}$,
$$w(a; X) := \sum_{j_0 = 1}^{q-1} \mathbf{1}\!\left(\sum_{j \neq j_0} X_j < a\right) \;+\; \mathbf{1}\!\left(\sum_{j=1}^{q-1} X_j \ge k + a\right).$$

On the other hand, applying Theorem 1 (with $s = 1$, modulus $p^{k+a}$, degree $(q-1)d$, residue $(r - a_0) \bmod q$ on $n'$ variables) and Lemma 3(1) and averaging over $a_0 \in \{0, \dots, q-1\}$ gives, for every $a \in \{0, 1, \dots, N\}$,
$$\frac{1}{q} - \frac{(q - 1)d + 1}{\sqrt{n'}} \;\le\; \mathbb{E}_{a_0, \mathbf{u}}\!\left[\frac{|\Delta^{(a)}(a_0, \mathbf{u})|}{2^{n'}}\right]. \tag{11}$$

We now average (10)–(11) over $a \in \{0, 1, \dots, N\}$ with explicit probability weights $(\lambda_a)_{a=0}^N$:

- **Part 1 ($q = 3$, so $N = k - 1$):** Choose $\lambda_0 := \frac{k}{2k - 1}$ and $\lambda_a := \frac{1}{2k - 1}$ for $1 \le a \le k - 1$ (clearly $\lambda_a \ge 0$ and $\sum_{a=0}^{k-1} \lambda_a = 1$). For any $(X_1, X_2) \in \{0, \dots, k-1\}^2$:
  - $\sum_{a=0}^{k-1} \lambda_a \mathbf{1}(X_1 < a) = \sum_{a = X_1 + 1}^{k-1} \frac{1}{2k - 1} = \frac{k - 1 - X_1}{2k - 1}$, and similarly $\sum_{a=0}^{k-1} \lambda_a \mathbf{1}(X_2 < a) = \frac{k - 1 - X_2}{2k - 1}$.
  - If $X_1 + X_2 < k$, then $\mathbf{1}(X_1 + X_2 \ge k + a) = 0$ for all $a \ge 0$, so
    $$\sum_{a=0}^{k-1} \lambda_a w(a; X_1, X_2) = \frac{2k - 2 - (X_1 + X_2)}{2k - 1} \le \frac{2k - 2}{2k - 1}.$$
  - If $X_1 + X_2 \ge k$, then $a = 0$ contributes $\frac{k}{2k-1}$ and $a \in \{1, \dots, X_1 + X_2 - k\}$ contributes $\frac{X_1 + X_2 - k}{2k - 1}$, totaling $\frac{X_1 + X_2}{2k - 1}$; hence
    $$\sum_{a=0}^{k-1} \lambda_a w(a; X_1, X_2) = \frac{k - 1 - X_1}{2k - 1} + \frac{k - 1 - X_2}{2k - 1} + \frac{X_1 + X_2}{2k - 1} = \frac{2k - 2}{2k - 1}.$$
  Thus $\sum_{a=0}^{k-1} \lambda_a w(a; X_1, X_2) \le 1 - \frac{1}{2k - 1}$ pointwise. Averaging (10)–(11) with $\lambda$ yields
  $$\frac{1}{3} - \frac{2d + 1}{\sqrt{n'}} \;\le\; \frac{2|E_r| + |E_B|}{(1 - \varepsilon_m) 2^n} + \frac{1}{3}\left(1 - \frac{1}{2k - 1}\right) \implies \frac{2|E_r| + |E_B|}{(1 - \varepsilon_m) 2^n} \;\ge\; \frac{1}{3(2k - 1)} - \frac{2d + 1}{\sqrt{n'}}.$$
  Using $2|E| \ge 2|E_r| + |E_B|$ and multiplying by $(1 - \varepsilon_m)/2$ gives Part 1.

- **Part 2 (general $q \ge 3$, $N = (q - 2)(k - 1)$):** Set $W_a := q^{N - a}$ for $a = 0, \dots, N$, $Z := \sum_{a=0}^N W_a = \frac{q^{N+1} - 1}{q - 1}$, and $\lambda_a := W_a / Z$. Fix any $X = (X_1, \dots, X_{q-1}) \in \{0, \dots, k - 1\}^{q-1}$, let $S := \sum_{j=1}^{q-1} X_j$, and set
  $$a^* := S - \max_{1 \le j \le q - 1} X_j = \min_{1 \le j_0 \le q - 1} \sum_{j \neq j_0} X_j \;\in\; \{0, 1, \dots, N\}.$$
  Then:
  - For every $a \le a^*$ and every $j_0$, $\sum_{j \neq j_0} X_j \ge a^* \ge a$, so the first sum in $w(a; X)$ is $0$ (hence $w(a; X) \le 1$ for $a < a^*$);
  - For every $a \ge a^*$, $S = a^* + \max_j X_j \le a + (k - 1) < k + a$, so the second term in $w(a; X)$ is $0$ (hence $w(a^*; X) = 0$, and $w(a; X) \le q - 1$ for $a > a^*$).
  Therefore,
  $$\sum_{a=0}^N W_a \, w(a; X) \;\le\; \sum_{a=0}^{a^* - 1} W_a \;+\; (q - 1) \sum_{a = a^* + 1}^N q^{N - a} \;=\; \sum_{a=0}^{a^* - 1} W_a \;+\; (q^{N - a^*} - 1) \;=\; \sum_{a=0}^{a^*} W_a - 1 \;\le\; Z - 1,$$
  where the middle equality uses $(q - 1)\sum_{i=0}^{N - a^* - 1} q^i = q^{N - a^*} - 1 = W_{a^*} - 1$ (including $a^* = N$, where both sides are $0$). Dividing by $Z$ gives $\sum_{a=0}^N \lambda_a w(a; X) \le 1 - 1/Z$ pointwise. Averaging (10)–(11) with $\lambda$ yields
  $$\frac{(q - 1)|E_r| + |E_B|}{(1 - \varepsilon_m) 2^n} \;\ge\; \frac{1}{q Z} - \frac{(q - 1)d + 1}{\sqrt{n'}} = \frac{q - 1}{q(q^{N+1} - 1)} - \frac{(q - 1)d + 1}{\sqrt{n'}}.$$
  Using $(q - 1)|E| \ge (q - 1)|E_r| + |E_B|$ and multiplying by $(1 - \varepsilon_m)/(q - 1)$ gives Part 2. $\square$

---

## 6. Random Oracle Separations for All Coprime $(q, p)$

Recall the polynomial-time counting classes from `TR95-027` §6 (pp. 15–16):
- For an integer $q \ge 2$ and oracle $A \subseteq \{0,1\}^*$, $L \in \mathrm{Mod}_q \mathrm{P}^A$ iff there is a polynomial-time nondeterministic oracle Turing machine $N^A$ such that $x \in L \iff \#\mathrm{acc}_{N^A}(x) \not\equiv 0 \pmod q$ (and $L \in \mathrm{coMod}_q \mathrm{P}^A$ iff $\overline{L} \in \mathrm{Mod}_q \mathrm{P}^A$).
- For a prime $p$, $L \in \mathrm{M}_=\mathrm{P}_p^A$ iff there exist $f \in \mathrm{GapP}^A$ and a polynomial-time computable function $g : \{0,1\}^* \to \mathbb{N}$ (arbitrary nonnegative integer value, whether represented in unary or binary) such that $x \in L \iff f(x) \equiv 0 \pmod{p^{g(x)}}$.
- $L \in \mathrm{C}_=\mathrm{P}^A$ iff there exists $f \in \mathrm{GapP}^A$ such that $x \in L \iff f(x) = 0$. (Clearly $\mathrm{C}_=\mathrm{P}^B \subseteq \mathrm{M}_=\mathrm{P}_p^B$ for every oracle $B$ and prime $p$, by choosing $g(x)$ larger than the runtime bound of the $\mathrm{GapP}^B$ machine.)
- $\mathrm{Mod}_p \mathrm{PH}^A$ is the closure of $\mathrm{P}^A$ under the operators $\mathcal{C} \mapsto \mathrm{NP}^{\mathcal{C}}$ and $\mathcal{C} \mapsto \mathrm{Mod}_p \mathrm{P}^{\mathcal{C}}$ (finite alternating towers of $\mathrm{NP}$ and $\mathrm{Mod}_p \mathrm{P}$ oracles starting from $A$).

### Theorem 4 (Random Oracle Separations)

Let $p \ge 2$ be any prime (including $p = 2$) and let $q \ge 2$ be any integer with $p \nmid q$ (in particular, any pair of distinct primes $q, p$). Relative to a uniformly random oracle $A \subseteq \{0,1\}^*$ (with probability $1$),
$$\mathrm{Mod}_q \mathrm{P}^A \;\not\subseteq\; \mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}^A}, \qquad \mathrm{Mod}_q \mathrm{P}^A \;\not\subseteq\; \mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A}, \qquad \mathrm{coMod}_q \mathrm{P}^A \;\not\subseteq\; \mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A}.$$

#### Proof

Define the test language
$$L_q(A) := \left\{ 1^n \;\middle|\; |A \cap \{0,1\}^n| \not\equiv 0 \pmod q \right\} \;\in\; \mathrm{Mod}_q \mathrm{P}^A,$$
and its complement $\overline{L_q(A)} \cap \{1\}^* \in \mathrm{coMod}_q \mathrm{P}^A$. Since $\mathrm{C}_=\mathrm{P}^B \subseteq \mathrm{M}_=\mathrm{P}_p^B$ for every oracle $B$, the second separation follows immediately from the first.

**Separation 1 ($\mathrm{Mod}_q \mathrm{P}^A \not\subseteq \mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}^A}$):**
Fix any $\mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}}$ oracle machine $\mathcal{M}$ — specified by a polynomial-time base $\mathrm{GapP}$ machine $N_0$ running in time at most $C_0 n^c$ ($C_0, c \ge 1$), a polynomial-time computable exponent function $g : \{0,1\}^* \to \mathbb{N}$ (which may even be computed with oracle access to $\mathrm{Mod}_p \mathrm{PH}^A$), and a fixed finite tower of $h \ge 0$ polynomial-time oracle machines (each of type $\mathrm{NP}$ or $\mathrm{Mod}_p \mathrm{P}$) whose combined maximum query length to $A$ across both $N_0$ and $g$'s oracle tower on input $1^n$ is bounded by $q_{\max}(n) \le C_1 n^{c_1}$ (for constants $C_1, c_1 \ge 1$ depending only on $\mathcal{M}$).

Fix any input length $n \ge 2$, and condition arbitrarily on all bits $A_{\neq n}$ of the oracle $A$ on strings of length $\neq n$. The remaining $N := 2^n$ bits $x = (x_y)_{y \in \{0,1\}^n} \in \{0,1\}^N$ (where $x_y := \mathbf{1}_{y \in A}$) are uniformly distributed over $\{0,1\}^N$, and $1^n \in L_q(A) \iff \mathrm{Mod}_{q,0}(x) = 1$.

By the standard Furst–Saxe–Sipser translation of polynomial-time oracle towers into bounded-depth circuits:
- Every query made to the $\mathrm{Mod}_p \mathrm{PH}^A$ oracle by $N_0(1^n)$ (or by $g(1^n)$) is computed (for fixed $A_{\neq n}$) by an $\mathrm{ACC}(p)$ circuit on $x \in \{0,1\}^N$ of constant depth $d_0$ (depending only on $h$) and size at most $2^{C_2 n^{c_2}}$ (for constants $C_2, c_2$ depending only on $\mathcal{M}$).
- On input $1^n$, $N_0$ has at most $2^{C_0 n^c}$ nondeterministic computation paths, each making at most $C_0 n^c$ (possibly adaptive) queries to its $\mathrm{Mod}_p \mathrm{PH}^A$ oracle and terminating with weight $+1$, $-1$, or $0$. Enumerating all pairs $(\pi, b)$ of a computation path $\pi$ and a sequence $b \in \{0,1\}^{C_0 n^c}$ of oracle answers fixes the sequence of oracle queries $Q_1, \dots, Q_{C_0 n^c}$ along that path; the indicator that path $\pi$ realizes answers $b$ is an AND of $C_0 n^c$ literals of $\mathrm{ACC}(p)$ circuits, hence itself an $\mathrm{ACC}(p)$ circuit $c_{\pi, b}(x)$ of depth $d_0 + 1$ and size $S_1 \le 2^{O(n^{c_2})}$.
- Thus there are $M_1 \le 2^{2 C_0 n^c}$ such $\mathrm{ACC}(p)$ circuits $c_1, \dots, c_{M_1}$ with weights $w_i \in \{-1, +1\}$ such that $f(1^n) = \sum_{i=1}^{M_1} w_i c_i(x)$, and in particular $|f(1^n)| \le M_1 \le 2^{2 C_0 n^c}$.
- Set $K_{\max} := 2 C_0 n^c + 1$ and $K(x) := \min\big(g(1^n),\, K_{\max}\big) \in \{0, 1, \dots, K_{\max}\}$. Since $|f(1^n)| \le 2^{2 C_0 n^c} < p^{K_{\max}}$ (as $p \ge 2$), we have
  $$f(1^n) \equiv 0 \pmod{p^{g(1^n)}} \iff f(1^n) \equiv 0 \pmod{p^{K(x)}} \iff p^{K_{\max} - K(x)} f(1^n) \equiv 0 \pmod{p^{K_{\max}}}.$$
  For each $j \in \{0, 1, \dots, K_{\max}\}$, the indicator $b_j(x) := \mathbf{1}_{K(x) = j}$ is computed by an $\mathrm{ACC}(p)$ circuit of depth $d_0 + 2$ and size $2^{O(n^{c_2})}$ (constant $0$ or $1$ when $g$ does not query the oracle). Expanding $p^{K_{\max} - K(x)} f(1^n) = \sum_{j=0}^{K_{\max}} \sum_{i=1}^{M_1} (p^{K_{\max} - j} w_i)\,(b_j(x) \wedge c_i(x))$ yields $M := (K_{\max} + 1) M_1 \le 2^{O(n^c)}$ $\mathrm{ACC}(p)$ circuits $c'_{i,j} = b_j \wedge c_i$ of constant depth $d_0 + 3$ and size $S \le 2^{O(n^{c_2})}$ such that $\mathcal{M}^A(1^n)$ accepts iff $\sum_{i,j} (p^{K_{\max} - j} w_i) c'_{i,j}(x) \equiv 0 \pmod{p^{K_{\max}}}$.

Apply Lemma 5 to $\{c'_{i,j}\}$ with $\ell := \lceil \log_p(M S \cdot n) \rceil = O(n^{c_2})$, obtaining polynomials $t_{i,j}$ of degree $\le ((p-1)\ell)^{d_0 + 3} = n^{O(1)}$ agreeing simultaneously with $c'_{i,j}$ mod $p$ on a set $G_0 \subseteq \{0,1\}^N$ of size $\ge (1 - 1/n) 2^N$. Define $t(x) := \sum_{j=0}^{K_{\max}} \sum_{i=1}^{M_1} (p^{K_{\max} - j} w_i) Q_{K_{\max}}(t_{i,j}(x))$; by Lemma 4, $t(x) \equiv p^{K_{\max} - K(x)} f(1^n) \pmod{p^{K_{\max}}}$ on $G_0$, and its degree is
$$D \le (2 K_{\max} - 1)((p - 1)\ell)^{d_0 + 3} = n^{O(1)} = (\log_2 N)^{O(1)} = o(\sqrt{N}).$$
Applying Theorem 1 (with $s = 1$, modulus $p^{K_{\max}}$, $r = 0$, $N$ variables) yields
$$\Pr_{A_{=n}}\!\big[\mathcal{M}^A(1^n) = L_q(A)(1^n) \;\big|\; A_{\neq n}\big] \;\le\; \frac{1}{n} + 1 - \frac{1}{q} + \frac{D + 1}{\sqrt{N}} + \frac{q-1}{q}\cos^N\!\left(\frac{\pi}{q}\right) \;=\; 1 - \frac{1}{q} + o(1),$$
uniformly over all $A_{\neq n}$. Choose $n_0$ large enough that this upper bound is at most $1 - \frac{1}{2q}$ for all $n \ge n_0$, and define a sequence of input lengths inductively by $n_{j+1} := \lceil C_1 n_j^{c_1} \rceil + 1$ for $j \ge 0$. For each $j \ge 0$, the event $E_j := \{\mathcal{M}^A(1^{n_j}) = L_q(A)(1^{n_j})\}$ depends only on oracle queries of length at most $q_{\max}(n_j) \le C_1 n_j^{c_1} < n_{j+1}$. Consequently, $E_0 \cap \dots \cap E_{j-1}$ is measurable with respect to $A_{< n_j}$, hence measurable with respect to $A_{\neq n_j}$ (which is independent of $A_{= n_j}$). By the tower property of conditional expectation,
$$\Pr_A\big[E_j \mid E_0 \cap \dots \cap E_{j-1}\big] = \mathbb{E}\!\Big[\Pr_{A_{=n_j}}\!\big[E_j \mid A_{\neq n_j}\big] \;\Big|\; E_0 \cap \dots \cap E_{j-1}\Big] \;\le\; \sup_{A_{\neq n_j}} \Pr_{A_{=n_j}}\!\big[E_j \mid A_{\neq n_j}\big] \;\le\; 1 - \frac{1}{2q}.$$
By induction on $T \ge 1$,
$$\Pr_A\big[\mathcal{M}^A \text{ decides } L_q(A)\big] \;\le\; \Pr_A\!\left[\bigcap_{j=0}^{T-1} E_j\right] \;\le\; \left(1 - \frac{1}{2q}\right)^T \xrightarrow{\,T \to \infty\,} 0.$$
Since there are only countably many $\mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}}$ oracle machines $\mathcal{M}$, a union bound gives $\Pr_A[L_q(A) \in \mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}^A}] = 0$.

**Separation 2 ($\mathrm{coMod}_q \mathrm{P}^A \not\subseteq \mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A}$):**
For any $\mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}}$ oracle machine $\mathcal{M}$ and any fixed $A_{\neq n}$, the exact same translation (merging any duplicate $(\pi, b)$ subcircuits by summing their integer weights) yields an `exact-of-ACC(p)` circuit $C_N(x)$ on $N = 2^n$ variables of constant depth $d_0 + 2$ with distinct subcircuit count $M$ and total weight $W \le 2^{2 C_0 n^c}$ (since $\mathrm{C}_=\mathrm{P}$ checks $f(1^n) = 0$ over $\mathbb{Z}$, with $M, S, W \le 2^{(\log_2 N)^{O(1)}}$). Applying **Theorem 2(b)** (for $q \ge 3$; for $q = 2$, $\mathrm{coMod}_2\mathrm{P} = \mathrm{Mod}_2\mathrm{P}$ is already covered by Separation 1) gives
$$\Pr_{A_{=n}}\!\big[\mathcal{M}^A(1^n) = \mathbf{1}_{1^n \notin L_q(A)} \;\big|\; A_{\neq n}\big] \;\le\; 1 - \frac{1}{q(q - 1)} + o(1),$$
uniformly over $A_{\neq n}$. Choosing $n_0$ so this is at most $1 - \frac{1}{2q(q-1)}$ and applying the same sparse-length conditioning sequence $n_{j+1} = \lceil C_1 n_j^{c_1} \rceil + 1$ and countable union bound over all $\mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}}$ machines yields $\Pr_A[\overline{L_q(A)} \cap \{1\}^* \in \mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A}] = 0$. $\square$

# Counterexample: Disproof of Mishna–Zabrocki Conjecture 3.3

**Conjecture 3.3 (*STACS 2008*, *LIPIcs* 1:571, §3.4).**
*The shuffle closure of a regular language has a D-finite generating function.*

Recall the definitions in Mishna and Zabrocki (2008) (*STACS 2008*, *LIPIcs* 1:561–572):
- **Disjoint-union shuffle product (Introduction, p. 562; §2, p. 565; §2.2, Eq. (2.2), p. 566; §3.3, p. 570):** $L_1 \mathbin{\sqcup\!\!\!\sqcup} L_2 = \bigcup_{w_1 \in L_1, w_2 \in L_2} (w_1 \mathbin{\sqcup\!\!\!\sqcup} w_2)$ where the alphabets of $L_1$ and $L_2$ are made disjoint by tagging copies (e.g., bars $\overline{a}, \overline{\overline{a}}, \dots$). Thus $|w_1 \mathbin{\sqcup\!\!\!\sqcup} w_2| = \binom{|w_1| + |w_2|}{|w_1|}$, and the exponential generating function (EGF) $\hat{L}(z) = \sum_{m \ge 0} \frac{a_m}{m!} z^m$ satisfies $\widehat{L_1 \mathbin{\sqcup\!\!\!\sqcup} L_2}(z) = \hat{L}_1(z) \hat{L}_2(z)$.
- **Shuffle closure (§3.4, p. 571):** Formed by taking the disjoint union over iterated shuffles $L^{\mathbin{\sqcup\!\!\!\sqcup} n}$, with ordinary generating function (OGF) given by Eq. (3.6):
  $$L_1(z) = \sum_{n \ge n_0} \mathcal{L}\big[(\hat{L}(z))^n\big], \tag{3.6}$$
  where $\mathcal{L}[\sum_{m \ge 0} b_m z^m] = \sum_{m \ge 0} m! b_m z^m$ is the Laplace operator. *(In §3.4, p. 571, the recursive definition writes $L^{\mathbin{\sqcup\!\!\!\sqcup} 1} = L \mathbin{\sqcup\!\!\!\sqcup} L$ corresponding to $n_0 = 2$, while the equivalent grammar $A \to A \mathbin{\sqcup\!\!\!\sqcup} B \mid B$, the single-letter example $a^{\mathbin{\sqcup\!\!\!\sqcup}} = a \oplus \overline{a}a + a\overline{a} \oplus \cdots$, and Eq. (3.6) $\sum_n \mathcal{L} \cdot [(\hat{L}(z))^n]$ correspond to $n_0 = 1$; including the empty shuffle adds $n = 0$. Our counterexample refutes all three conventions $n_0 \in \{0, 1, 2\}$ simultaneously, and also refutes the unordered/set-of-blocks variant $\sum_{n \ge n_0} \frac{1}{n!} \mathcal{L}[(\hat{L}(z))^n]$.)*
- **D-finite (holonomic) series:** A formal power series $f(z) = \sum_{m \ge 0} c_m z^m \in \mathbb{C}[[z]]$ is D-finite iff there exist $d \ge 0$ and polynomials $p_0(z), \dots, p_d(z) \in \mathbb{C}[z]$, not all zero, such that $\sum_{j=0}^d p_j(z) f^{(j)}(z) = 0$.

---

## 1. Counterexample Language and Generating Function

Let $\Sigma := \{a\}$ and let
$$L := a^+ = \{a^k : k \ge 1\}.$$
Then $L$ is a 1-letter, $\varepsilon$-free (hence satisfying the properness / $\varepsilon$-free well-definedness condition of §3.3, p. 570), star-free regular language with
$$L(z) = \sum_{k=1}^\infty z^k = \frac{z}{1 - z}, \qquad \hat{L}(z) = \sum_{k=1}^\infty \frac{z^k}{k!} = e^z - 1.$$

Because $\varepsilon \notin L$, we have $[z^0]\hat{L}(z) = 0$, so $(\hat{L}(z))^n$ has zero coefficient on all $z^m$ with $m < n$. Thus the sum $\sum_{n \ge n_0} (\hat{L}(z))^n$ converges coefficientwise in $\mathbb{C}[[z]]$, and the Laplace operator $\mathcal{L}$ commutes with the sum:
$$\hat{L}_1(z) = \sum_{n=n_0}^{\infty} (e^z - 1)^n = \frac{(e^z - 1)^{n_0}}{1 - (e^z - 1)} = \frac{(e^z - 1)^{n_0}}{2 - e^z}.$$
(Checking the identity: for every $n_0 \ge 0$, $(2 - e^z) \sum_{n=n_0}^{\infty} (e^z - 1)^n = (1 - (e^z - 1)) \sum_{n=n_0}^{\infty} (e^z - 1)^n = (e^z - 1)^{n_0}$ in $\mathbb{C}[[z]]$.)

Explicitly, for $n_0 \in \{0, 1, 2\}$:
$$\hat{L}_1(z) = \frac{1}{2 - e^z} - R_{n_0}(z), \qquad R_0(z) = 0,\quad R_1(z) = 1,\quad R_2(z) = e^z.$$
(Check: $\frac{1}{2 - e^z} - 1 = \frac{e^z - 1}{2 - e^z}$, and $\frac{1}{2 - e^z} - e^z = \frac{1 - 2e^z + e^{2z}}{2 - e^z} = \frac{(e^z - 1)^2}{2 - e^z}$.)

Combinatorially, the coefficient $[z^m] L_1(z) = m! [z^m] \hat{L}_1(z)$ counts ordered tuples $(w_1, \dots, w_n)$ ($n \ge n_0$) of non-empty words in disjoint copies $\{a^{(i)}\}^+$ interleaved to length $m$ — equivalently, surjections $[m] \twoheadrightarrow [n]$, of which there are $n! S(m, n)$ (where $S(m, n)$ is the Stirling number of the second kind). Thus:
- $n_0 = 0$: $[z^m] L_1(z) = F_m$ (ordered Bell / Fubini numbers, OEIS A000670: $1, 1, 3, 13, 75, 541, 4683, \dots$);
- $n_0 = 1$: $[z^0] L_1(z) = 0$ and $[z^m] L_1(z) = F_m$ for $m \ge 1$ ($0, 1, 3, 13, 75, 541, 4683, \dots$);
- $n_0 = 2$: $[z^0] L_1(z) = 0$ and $[z^m] L_1(z) = F_m - 1$ for $m \ge 1$ ($0, 0, 2, 12, 74, 540, 4682, \dots$).

*(Remark on convergence:* $\hat{L}_1(z) = (e^z - 1)^{n_0}/(2 - e^z)$ is meromorphic on all of $\mathbb{C}$ and holomorphic on the open disk $|z| < \ln 2$, so its Maclaurin series has radius of convergence $\ln 2 > 0$; directly, $F_m \le 2^m m!$ by induction from $F_m / m! = \sum_{k=1}^m \frac{1}{k!} \frac{F_{m-k}}{(m-k)!} \le 2^m \sum_{k=1}^m \frac{1}{k!\, 2^k} \le 2^m \sum_{k=1}^m \frac{1}{2^k} < 2^m$.)*

---

## 2. Proof That $L_1(z)$ Is Not D-Finite

**Lemma 1 (OGF $\implies$ EGF preserves D-finiteness).**
*Let $f(z) = \sum_{m \ge 0} a_m z^m \in \mathbb{C}[[z]]$ and $\hat{f}(z) = \sum_{m \ge 0} \frac{a_m}{m!} z^m \in \mathbb{C}[[z]]$. If $f(z)$ is D-finite, then $\hat{f}(z)$ is D-finite.*

*Proof.* *(This also follows directly from $\hat{f} = f \times e^z$ and closure of D-finite series under Hadamard product, cited in §1.1, p. 563 and §2.2, Proposition 2.1, pp. 566–567 [19]; we give the self-contained 10-line proof.)*

Suppose $\sum_{j=0}^d p_j(z) f^{(j)}(z) = 0$ with $p_j(z) = \sum_{s=0}^S c_{j,s} z^s \in \mathbb{C}[z]$ not all zero. For every $m \ge S$, extracting the coefficient of $z^m$ gives
$$\sum_{t=-S}^d Q_t(m)\, a_{m+t} = 0, \qquad Q_t(m) := \sum_{\substack{0 \le j \le d,\; 0 \le s \le S \\ j - s = t}} c_{j,s} \prod_{i=1}^{j} (m - s + i) \in \mathbb{C}[m].$$
To verify that not all $Q_t$ are identically zero, choose $t^*$ with at least one nonzero $c_{j,s}$ having $j - s = t^*$, and among those choose the maximum $j^*$. Then the term for $(j^*, s^*)$ contributes degree $j^*$ with leading coefficient $c_{j^*, s^*} \neq 0$, while every other term has degree strictly less than $j^*$; hence $Q_{t^*}(m) \not\equiv 0$.

Writing $b_u := a_u / u!$ (so $a_{m+t} = (m+t)!\, b_{m+t}$) and dividing by $(m - S)!$ (well-defined since $m \ge S$, and $t + S \ge 0$ for every $t \in [-S, d]$), we obtain
$$\sum_{t=-S}^d \widetilde{Q}_t(m)\, b_{m+t} = 0 \qquad (\forall m \ge S), \qquad \widetilde{Q}_t(m) := Q_t(m) \prod_{i=1}^{t+S} (m - S + i) \in \mathbb{C}[m],$$
with $\widetilde{Q}_{t^*}(m) \not\equiv 0$. Putting $v := m - S \ge 0$, $\ell := t + S$, $r := S + d$, and $R_\ell(v) := \widetilde{Q}_{\ell - S}(v + S) \in \mathbb{C}[v]$, we have
$$\sum_{\ell=0}^r R_\ell(v)\, b_{v + \ell} = 0 \qquad (\forall v \ge 0),$$
not all $R_\ell$ zero. Since the falling factorials $\{(x)_k\}_{k \ge 0}$ (where $(x)_0 = 1$ and $(x)_k = x(x-1)\cdots(x-k+1)$) form a $\mathbb{C}$-basis of $\mathbb{C}[x]$, write $R_\ell(v) = \sum_{k=0}^K \alpha_{\ell, k}\, (v + \ell)_k$ with not all $\alpha_{\ell, k}$ zero. Multiplying by $z^{v + r}$ and summing over all $v \ge 0$ gives
$$\sum_{k=0}^K q_k(z)\, \hat{f}^{(k)}(z) = P(z), \qquad q_k(z) := \sum_{\ell=0}^r \alpha_{\ell, k}\, z^{r - \ell + k} \in \mathbb{C}[z],$$
where $P(z) \in \mathbb{C}[z]$ is a polynomial accounting for the finitely many initial terms $u = v + \ell \in \{k, \dots, \ell - 1\}$ (empty when $\ell \le k$, since $(u)_k = 0$ for all integers $0 \le u < k$): indeed, $\hat{f}^{(k)}(z) = \sum_{u \ge k} (u)_k b_u z^{u-k}$, so multiplying by $z^{r - \ell + k}$ yields $\sum_{u \ge k} (u)_k b_u z^{u + r - \ell}$, where the terms with $u \ge \ell$ correspond to $v = u - \ell \ge 0$ and the missing terms $k \le u < \ell$ have non-negative exponents $u + r - \ell \ge 0$ (since $u \ge 0$ and $\ell \le r$).

Let $k^*$ be the largest $k$ such that some $\alpha_{\ell, k} \neq 0$. Because the exponents $r - \ell + k^*$ are pairwise distinct for $\ell \in \{0, \dots, r\}$, we have $q_{k^*}(z) \not\equiv 0$. Finally, choose $M > \deg(P)$ (or $M = 1$ if $P \equiv 0$) and differentiate both sides $M$ times. The right-hand side vanishes identically, while by the Leibniz rule the left-hand side is a linear combination $\sum_{j=0}^{k^* + M} \tilde{q}_j(z) \hat{f}^{(j)}(z) = 0$ whose coefficient of $\hat{f}^{(k^* + M)}(z)$ is $\tilde{q}_{k^* + M}(z) = q_{k^*}(z) \not\equiv 0$. Hence $\hat{f}(z)$ is D-finite. $\square$

---

**Lemma 2 (Non-D-finiteness of $\hat{L}_1$).**
*For every $n_0 \in \{0, 1, 2\}$, the function $\hat{L}_1(z) = \frac{1}{2 - e^z} - R_{n_0}(z)$ is not D-finite.*

*Proof.* Assume for contradiction that $\hat{L}_1(z)$ satisfies a non-trivial linear ODE $\sum_{j=0}^d p_j(z) \hat{L}_1^{(j)}(z) = 0$ in $\mathbb{C}[[z]]$, with $p_0, \dots, p_d \in \mathbb{C}[z]$ and $p_d(z) \not\equiv 0$.

Define $g(z) := \frac{1}{2 - e^z} = \hat{L}_1(z) + R_{n_0}(z)$. Notice that $R_{n_0}(z) \in \{0, 1, e^z\}$ is entire and satisfies $R'_{n_0}(z) = R_{n_0}(z)$ (for $n_0 = 2$) or $R'_{n_0}(z) = 0$ (for $n_0 \in \{0, 1\}$), so $g(z)$ satisfies the non-trivial homogeneous linear ODE
$$\sum_{j=0}^{d'} \tilde{p}_j(z)\, g^{(j)}(z) = 0, \qquad \tilde{p}_{d'}(z) \not\equiv 0,$$
where explicitly:
- if $n_0 = 0$: $\tilde{p}_j = p_j$, $M = 0$, $d' = d$;
- if $n_0 = 1$: substituting $\hat{L}_1 = g - 1$ gives $\sum_{j=0}^d p_j(z) g^{(j)}(z) = p_0(z)$; setting $M := \deg(p_0) + 1$ (or $M = 0$ if $p_0 \equiv 0$) and applying $D^M$ (where $D = \frac{d}{dz}$) annihilates $p_0(z)$ and yields $\sum_{j=0}^{d+M} \tilde{p}_j(z) g^{(j)}(z) = 0$ with leading coefficient $\tilde{p}_{d+M}(z) = p_d(z) \not\equiv 0$;
- if $n_0 = 2$: substituting $\hat{L}_1 = g - e^z$ gives $\sum_{j=0}^d p_j(z) g^{(j)}(z) = q(z) e^z$ where $q(z) := \sum_{j=0}^d p_j(z) \in \mathbb{C}[z]$. Since $(D - 1)(f(z) e^z) = f'(z) e^z$, induction gives $(D - 1)^M(q(z) e^z) = q^{(M)}(z) e^z$. Setting $M := \deg(q) + 1$ (or $M = 0$ if $q \equiv 0$) and applying $(D - 1)^M$ annihilates $q(z) e^z$ and yields $\sum_{j=0}^{d+M} \tilde{p}_j(z) g^{(j)}(z) = 0$ with leading coefficient $\tilde{p}_{d+M}(z) = p_d(z) \not\equiv 0$ (as each application of $D - 1$ raises the top derivative order by $1$ without changing the coefficient of the top derivative).

*(In fact, notice $g(z)$ satisfies this ODE on the connected open set $U := \mathbb{C} \setminus \{z_k : k \in \mathbb{Z}\}$, where $z_k := \ln 2 + 2\pi i k$, because both sides are holomorphic on $U$ and agree on the open disk $|z| < \ln 2$ around $0$ by the identity theorem!)*

Write $d' := d + M$. Because $p_d(z) \not\equiv 0$ is a nonzero polynomial, it has only finitely many roots in $\mathbb{C}$. Choose an integer $k \in \mathbb{Z}$ such that $p_d(z_k) \neq 0$, where $z_k = \ln 2 + 2\pi i k$.

Near $z_k$, the Taylor expansion of $2 - e^z = 2(1 - e^{z - z_k})$ is
$$2 - e^z = -2(z - z_k) \sum_{m=0}^{\infty} \frac{(z - z_k)^m}{(m+1)!} = -2(z - z_k)\big(1 + \phi(z)\big),$$
where $\phi(z)$ is holomorphic near $z_k$ with $\phi(z_k) = 0$. Therefore, in a punctured neighborhood of $z_k$,
$$g(z) = -\frac{1}{2}(z - z_k)^{-1} + h(z),$$
where $h(z) := \frac{\phi(z)}{2(z - z_k)(1 + \phi(z))}$ is holomorphic in a neighborhood of $z_k$ (since $\phi(z_k) = 0$ cancels the simple zero in the denominator). Differentiating termwise $j$ times gives
$$g^{(j)}(z) = \frac{(-1)^{j+1}\, j!}{2}\, (z - z_k)^{-(j+1)} + h^{(j)}(z) \qquad (\forall j \ge 0).$$
Multiplying $\sum_{j=0}^{d'} \tilde{p}_j(z) g^{(j)}(z) = 0$ by $(z - z_k)^{d' + 1}$ and letting $z \to z_k$:
- for every $0 \le j < d'$, $(z - z_k)^{d' + 1} \tilde{p}_j(z) g^{(j)}(z) = O\big((z - z_k)^{d' - j}\big) \to 0$;
- $(z - z_k)^{d' + 1} \tilde{p}_{d'}(z) h^{(d')}(z) \to 0$ (since $h^{(d')}$ is holomorphic at $z_k$);
- for $j = d'$, $(z - z_k)^{d' + 1} \tilde{p}_{d'}(z) \cdot \frac{(-1)^{d'+1} d'!}{2} (z - z_k)^{-(d'+1)} \to \frac{(-1)^{d'+1} d'!}{2} p_d(z_k)$.

Hence $\frac{(-1)^{d'+1} d'!}{2} p_d(z_k) = 0$, contradicting $p_d(z_k) \neq 0$ and $d'! \neq 0$. $\square$

*(Remark: This also agrees with Singer's theorem [1986], cited by Mishna–Zabrocki in §1.1, p. 563 [23]: $1/f$ is D-finite iff $f = \exp(u) h$ with $u, h$ algebraic; $f(z) = 2 - e^z$ has infinitely many zeros $z_k = \ln 2 + 2\pi i k$, which no function $\exp(u) h$ with $u, h$ algebraic can have.)*

Combining Lemmas 1 and 2, the generating function $L_1(z)$ of $(a^+)^{\mathbin{\sqcup\!\!\!\sqcup}}$ is **not** D-finite, disproving Conjecture 3.3 (for every $n_0 \in \{0, 1, 2\}$). $\square$

---

## 3. Bonus Remark: Unordered Shuffle Variant (Bell Numbers)

Even if one instead took the *unordered* multiset shuffle closure $\hat{L}_1(z) = \sum_{n \ge n_0} \frac{1}{n!}(\hat{L}(z))^n = e^{e^z - 1} - \tilde{R}_{n_0}(z)$ (with $\tilde{R}_0 = 0$, $\tilde{R}_1 = 1$, $\tilde{R}_2 = e^z$; giving Bell numbers $B_m$ for $n_0 = 0$, $B_m$ for $m \ge 1$ and $0$ at $m = 0$ for $n_0 = 1$, and $B_m - 1$ for $m \ge 1$ when $n_0 = 2$), the resulting $L_1(z)$ is **still** not D-finite:
- Eliminating $\tilde{R}_{n_0}(z)$ by the exact same operator ($D^M$ for $n_0 = 1$, $(D - 1)^M$ for $n_0 = 2$) reduces D-finiteness of $\hat{L}_1$ to D-finiteness of $G(z) := e^{e^z}$.
- By induction on $j \ge 0$, $G^{(j)}(z) = T_j(e^z) e^{e^z}$, where $T_0(u) = 1$ and $T_{j+1}(u) = u(T'_j(u) + T_j(u))$ is a monic polynomial of degree $j$ (the $j$-th Touchard polynomial).
- If $\sum_{j=0}^{d'} \tilde{p}_j(z) G^{(j)}(z) = 0$ with $\tilde{p}_{d'}(z) \not\equiv 0$, dividing by $e^{e^z} \neq 0$ yields $\sum_{j=0}^{d'} \tilde{p}_j(z) T_j(e^z) = 0$, a non-trivial polynomial relation over $\mathbb{C}[z]$ satisfied by $e^z$ (the coefficient of $e^{d' z}$ is $\tilde{p}_{d'}(z) \not\equiv 0$; if $d' = 0$ this gives $\tilde{p}_0(z) = 0$ immediately).
- Yet $e^z$ is transcendental over $\mathbb{C}(z)$: choose a relation $\sum_{r=0}^R c_r(z) e^{r z} = 0$ ($c_r \in \mathbb{C}[z]$, $c_R \not\equiv 0$) of minimal $R \ge 1$; we must have $c_0 \not\equiv 0$ (else divide by $e^z$). Applying $D^{\deg(c_0) + 1}$ kills $c_0(z)$ and maps each $c_r(z) e^{r z}$ ($r \ge 1$) to $c_r^*(z) e^{r z}$ with $\deg(c_r^*) = \deg(c_r)$ and leading coefficient $r^{\deg(c_0)+1} \operatorname{lc}(c_r) \neq 0$ — contradicting minimality for $R \ge 2$ after dividing by $e^z$, and for $R = 1$ dividing $c_1^*(z) e^z = 0$ by $e^z$ directly contradicts $c_1^* \not\equiv 0$!

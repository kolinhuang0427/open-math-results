# Negative Resolution of Burckel–Gioan–Thomé (2014), Open Problem 3(1): Bounded-Degree In Situ Programs over $\mathbb{F}_2$ Do Not Always Exist

## 1. Problem Statement and Main Theorem

Source: Serge Burckel, Emeric Gioan, and Emmanuel Thomé, *Computation with No Memory, and Rearrangeable Multicast Networks*, *Discrete Mathematics & Theoretical Computer Science* **16:1** (2014), 121–142 (`doi:10.46298/dmtcs.638`, `hal:lirmm-00959964`, `arXiv:1310.5380`, `zbl:1291.90041`; canonical VoR PDF `391,522` bytes, `22` pp., SHA-256 `7e9d303eae080566fa2acc5ae83c287d0b6cde8e7a1146f9b3dbe5664d34798b`), Open problem 3 (p. 140):

> **Open problem 3** As mentioned in the introduction, natural subsequent questions are the following. Let $S = \{0, 1\}$ be the binary field, and $E : S^n \to S^n$ be a mapping the components of which are polynomials of degree at most $k$.
>
> 1. Does there always exist an in situ program of $E$ the assignments of which are polynomials of degree at most $k$?
> 2. If so, what is the maximum (over all such $E$) of the minimum (over all such in situ programs of $E$) number of assignments in the program?

By Definition 1 (§2, p. 125), an *in situ program* of $E : \mathbb{F}_2^n \to \mathbb{F}_2^n$ is a finite sequence of elementary assignments $(\psi_1, i_1), \dots, (\psi_\ell, i_\ell)$ with $\psi_r : \mathbb{F}_2^n \to \mathbb{F}_2$ and $i_r \in \{1, \dots, n\}$, computing $E = A_\ell \circ \cdots \circ A_1$, where $A_r$ sends $(x_1, \dots, x_n)$ to the tuple obtained by replacing coordinate $x_{i_r}$ with $\psi_r(x_1, \dots, x_n)$. (Our proof requires no restriction on the signature $i_1, \dots, i_\ell$.)

For any polynomial $p \in \mathbb{F}_2[x_1, \dots, x_n]$, repeatedly replacing $x_j^e$ ($e \ge 2$) by $x_j$ yields the unique multilinear polynomial (algebraic normal form, ANF) representing the same function on $\mathbb{F}_2^n$, without increasing total degree. Thus a Boolean function $\psi : \mathbb{F}_2^n \to \mathbb{F}_2$ can be represented by a polynomial of degree at most $k$ if and only if $\deg(\operatorname{ANF}(\psi)) \le k$.

**Theorem 1 (Answer: NO for Every $k \ge 2$).** *For every integer $k \ge 2$, there exist infinitely many integers $n$ and bijective mappings $E : \mathbb{F}_2^n \to \mathbb{F}_2^n$ whose component polynomials have degree at most $k$ (and in fact exact maximum degree $k$), yet which admit **no** in situ program whose assignments are polynomials of degree at most $k$ (even if arbitrary affine bijections from $\operatorname{AGL}(n, \mathbb{F}_2)$ are also permitted as instructions). Consequently, the answer to Open Problem 3(1) is **NO** for every $k \ge 2$, and Open Problem 3(2) is vacuous for every $k \ge 2$.*

*Specifically:*
1. *(Exact-Degree General Family.)* *For every $k \ge 2$ and every integer $m \ge 1$, put $n := 2mk + 1$ (so $n \ge 2k + 1 \ge k + 3$) and $d := 2^k - 1$. Under any $\mathbb{F}_2$-vector-space isomorphism $\mathbb{F}_{2^n} \cong \mathbb{F}_2^n$, the map $E(x) = x^{2^k - 1}$ is a bijection whose component polynomials all have degree $\le k$ (with at least one component of exact degree $k$), yet $E$ is an odd permutation on $\mathbb{F}_2^n$ and therefore admits no degree-$\le k$ in situ program.*
2. *(Quadratic Family for Every Odd $n \ge k + 2$.)* *For every $k \ge 2$ and every odd integer $n \ge k + 2$, the quadratic bijection $E(x) = x^3$ on $\mathbb{F}_{2^n} \cong \mathbb{F}_2^n$ has component degree $2 \le k$ and is an odd permutation, so it admits no degree-$\le k$ in situ program.*
3. *(Explicit Minimal Witness: $k = 2, n = 5$.)* *Identify $\mathbb{F}_{32} = \mathbb{F}_2[t]/(t^5 + t^2 + 1)$ with $\mathbb{F}_2^5$ via the basis $(1, t, t^2, t^3, t^4)$. The map $E(x) = x^3$ is the quadratic bijection $(E_1, E_2, E_3, E_4, E_5)$ given by*
   $$\begin{aligned}
   E_1(x) &= x_1 + x_2 x_3 + x_2 x_4 + x_3 x_4 + x_1 x_5,\\
   E_2(x) &= x_1 x_2 + x_3 + x_4 + x_1 x_4 + x_5 + x_4 x_5,\\
   E_3(x) &= x_1 x_2 + x_1 x_3 + x_2 x_3 + x_5 + x_1 x_5 + x_3 x_5 + x_4 x_5,\\
   E_4(x) &= x_2 + x_3 + x_4 + x_3 x_4 + x_5 + x_1 x_5 + x_3 x_5,\\
   E_5(x) &= x_1 x_3 + x_2 x_3 + x_4 + x_2 x_4 + x_3 x_4 + x_1 x_5 + x_2 x_5 + x_3 x_5 + x_4 x_5.
   \end{aligned}$$
   *It fixes $0$ and $1$ and acts as a single $30$-cycle on $\mathbb{F}_{32} \setminus \{0, 1\}$, so $\operatorname{sgn}(E) = -1$. Every degree-$\le 2$ (in fact, degree-$\le 3$) bijective in situ instruction on $\mathbb{F}_2^5$ is an even permutation, so $E$ has no in situ program using polynomials of degree $\le 2$ (or even $\le 3$).*

---

## 2. Proof

### Lemma 1 (Parity Obstruction for Bounded-Degree Bijective In Situ Programs)

*Let $n \ge 3$ and $0 \le k \le n - 2$. Every bijective elementary assignment $A : \mathbb{F}_2^n \to \mathbb{F}_2^n$ of the form $x_i := \psi(x_1, \dots, x_n)$ with $\deg(\psi) \le k$ is an **even** permutation in $\operatorname{Alt}(\mathbb{F}_2^n)$. Moreover, every affine bijection in $\operatorname{AGL}(n, \mathbb{F}_2)$ is an even permutation. Consequently, if a bijection $E : \mathbb{F}_2^n \to \mathbb{F}_2^n$ has an in situ program using polynomials of degree at most $k$ (even allowing arbitrary instructions from $\operatorname{AGL}(n, \mathbb{F}_2)$), then $\operatorname{sgn}(E) = +1$.*

*Proof.* Let $A : \mathbb{F}_2^n \to \mathbb{F}_2^n$ be a bijection performing $x_i := \psi(x_1, \dots, x_n)$, where $\psi$ is given in ANF with $\deg(\psi) \le k$. Partitioning the monomials of $\psi$ according to whether they contain $x_i$, write
$$\psi(x_1, \dots, x_n) = x_i g(x_{-i}) + h(x_{-i}),$$
where $x_{-i} = (x_1, \dots, \widehat{x_i}, \dots, x_n) \in \mathbb{F}_2^{n-1}$, $g, h$ are multilinear polynomials in $x_{-i}$, $\deg(g) \le k - 1$, and $\deg(h) \le k$.

For each fixed $a \in \mathbb{F}_2^{n-1}$, the map $A$ fixes all coordinates other than $i$ and restricts on the two-element fiber $\{(x_i, a) : x_i \in \mathbb{F}_2\}$ to $x_i \mapsto x_i g(a) + h(a)$. Since $A$ is a bijection on $\mathbb{F}_2^n$, this restriction must be a bijection on $\mathbb{F}_2$ for every $a \in \mathbb{F}_2^{n-1}$, which holds if and only if $g(a) = 1$ (if $g(a) = 0$, both $x_i = 0$ and $x_i = 1$ map to $h(a)$). Thus $g(a) = 1$ for all $a \in \mathbb{F}_2^{n-1}$, so $A$ is the involution
$$x_i \longmapsto x_i + h(x_{-i}).$$
This involution swaps $(0, a)$ with $(1, a)$ whenever $h(a) = 1$, and fixes $(0, a)$ and $(1, a)$ whenever $h(a) = 0$. Therefore $A$ is a product of exactly
$$w(h) := \bigl|\{a \in \mathbb{F}_2^{n-1} : h(a) = 1\}\bigr|$$
disjoint transpositions, so $\operatorname{sgn}(A) = (-1)^{w(h)}$.

Write $h(x_{-i}) = \sum_{S \in \mathcal{S}} \prod_{j \in S} x_j$ in ANF, where every subset $S \subseteq \{1, \dots, n\} \setminus \{i\}$ in $\mathcal{S}$ satisfies $|S| \le \deg(h) \le k \le n - 2$. For any single monomial $m_S(a) = \prod_{j \in S} a_j$, the number of $a \in \mathbb{F}_2^{n-1}$ with $m_S(a) = 1$ is $2^{(n - 1) - |S|}$ (the remaining $(n - 1) - |S|$ coordinates are free). Since $|S| \le n - 2$, we have $(n - 1) - |S| \ge 1$, so $2^{(n - 1) - |S|} \equiv 0 \pmod 2$. Since $h(a) \equiv \sum_{S \in \mathcal{S}} m_S(a) \pmod 2$ for every $a \in \mathbb{F}_2^{n-1}$, summing over all $a \in \mathbb{F}_2^{n-1}$ yields
$$w(h) \equiv \sum_{a \in \mathbb{F}_2^{n-1}} h(a) \equiv \sum_{S \in \mathcal{S}} \sum_{a \in \mathbb{F}_2^{n-1}} m_S(a) \equiv \sum_{S \in \mathcal{S}} 2^{(n - 1) - |S|} \equiv 0 \pmod 2.$$
Hence $\operatorname{sgn}(A) = +1$.

For $\operatorname{AGL}(n, \mathbb{F}_2)$: every invertible linear map over $\mathbb{F}_2$ is a product of elementary row operations (transvections $x_i \mapsto x_i + x_j$ for $i \neq j$), and every translation is a product of $x_i \mapsto x_i + 1$. Since $n \ge 3$, each transvection has $\deg(x_j) = 1 \le n - 2$ and each translation has $\deg(1) = 0 \le n - 2$, so by the preceding paragraph every generator of $\operatorname{AGL}(n, \mathbb{F}_2)$ is an even permutation.

Finally, if $E = A_\ell \circ \cdots \circ A_1$ is any in situ program for a bijection $E : \mathbb{F}_2^n \to \mathbb{F}_2^n$, then because $\mathbb{F}_2^n$ is finite, every $A_r$ must be a bijection (if some $A_r$ were not surjective then the image size could only stay the same or shrink at subsequent steps, so $|E(\mathbb{F}_2^n)| < 2^n$). Therefore $\operatorname{sgn}(A_r) = +1$ for all $r$, and by multiplicativity of permutation sign, $\operatorname{sgn}(E) = \prod_{r=1}^\ell \operatorname{sgn}(A_r) = +1$. $\square$

---

### Lemma 2 (Frobenius–Zolotarev Lemma)

*For every odd integer $M \ge 1$ and every integer $a$ with $\gcd(a, M) = 1$, let $\mu_{a, M} : \mathbb{Z}/M\mathbb{Z} \to \mathbb{Z}/M\mathbb{Z}$ be the permutation $\mu_{a, M}(x) = ax \bmod M$. Then*
$$\operatorname{sgn}(\mu_{a, M}) = \left(\frac{a}{M}\right),$$
*where $\bigl(\frac{a}{M}\bigr)$ denotes the Jacobi symbol.*

*Proof.* First suppose $M = 1$: then $\mu_{a, 1}$ is the identity permutation, so $\operatorname{sgn}(\mu_{a, 1}) = +1 = \bigl(\frac{a}{1}\bigr)$.

Next suppose $M = p$ is an odd prime. Since $(\mathbb{Z}/p\mathbb{Z})^\times$ is cyclic of even order $p - 1$, pick a generator $g$ and write $a \equiv g^r \pmod p$ for some integer $r \ge 0$. If $r = 0$, then $a \equiv 1 \pmod p$, $\mu_{a, p} = \mathrm{id}$, and $\operatorname{sgn}(\mu_{a, p}) = +1 = \bigl(\frac{1}{p}\bigr)$. Otherwise, $\mu_{a, p}$ fixes $0$ and acts on $\{g^0, g^1, \dots, g^{p-2}\}$ as the shift $j \mapsto j + r \pmod{p - 1}$, which decomposes into $e := \gcd(r, p - 1)$ disjoint cycles each of length $(p - 1)/e$. Hence
$$\operatorname{sgn}(\mu_{a, p}) = (-1)^{e \bigl(\frac{p-1}{e} - 1\bigr)} = (-1)^{p - 1 - e} = (-1)^e,$$
because $p - 1$ is even. Moreover, since $p - 1$ is even, $e = \gcd(r, p - 1)$ is even if and only if $r$ is even, so $(-1)^e = (-1)^r$. In the cyclic group $(\mathbb{Z}/p\mathbb{Z})^\times$, $g^r$ is a square if and only if $r$ is even (by Euler's criterion, $g^{r(p-1)/2} = (-1)^r$ since $g^{(p-1)/2} \equiv -1 \pmod p$). Thus $\operatorname{sgn}(\mu_{a, p}) = (-1)^r = \bigl(\frac{a}{p}\bigr)$ (the Legendre symbol).

Finally, we show that $\operatorname{sgn}(\mu_{a, M_1 M_2}) = \operatorname{sgn}(\mu_{a, M_1}) \operatorname{sgn}(\mu_{a, M_2})$ for all odd integers $M_1, M_2 \ge 1$ with $\gcd(a, M_1 M_2) = 1$. Write every element of $\mathbb{Z}/M_1 M_2 \mathbb{Z}$ uniquely as $x + M_1 y$ with $x \in \{0, \dots, M_1 - 1\}$ and $y \in \{0, \dots, M_2 - 1\}$, identifying $\mathbb{Z}/M_1 M_2\mathbb{Z}$ bijectively with $\mathbb{Z}/M_1\mathbb{Z} \times \mathbb{Z}/M_2\mathbb{Z}$. For each $x \in \{0, \dots, M_1 - 1\}$, let $x' \in \{0, \dots, M_1 - 1\}$ be the unique residue with $x' \equiv ax \pmod{M_1}$, and set $c(x) := \frac{ax - x'}{M_1} \bmod M_2 \in \mathbb{Z}/M_2\mathbb{Z}$. Then
$$a(x + M_1 y) = ax + M_1 ay \equiv x' + M_1\bigl(\mu_{a, M_2}(y) + c(x)\bigr) \pmod{M_1 M_2}.$$
Under the bijection, $\mu_{a, M_1 M_2}$ therefore factors as $T_2 \circ T_1$, where
$$T_1(x, y) := \bigl(x,\, \mu_{a, M_2}(y) + c(x)\bigr), \qquad T_2(x, y) := \bigl(\mu_{a, M_1}(x),\, y\bigr).$$
(Indeed, $T_2(T_1(x, y)) = (\mu_{a, M_1}(x), \mu_{a, M_2}(y) + c(x))$.)
- On each fiber $\{x\} \times \mathbb{Z}/M_2\mathbb{Z}$, $T_1$ applies the translation $\tau_{c(x)}(z) = z + c(x)$ composed with $\mu_{a, M_2}$. Every cycle of $\tau_{c(x)}$ has length equal to the additive order of $c(x)$ in $\mathbb{Z}/M_2\mathbb{Z}$, which divides the **odd** integer $M_2$ and is therefore odd; hence $\operatorname{sgn}(\tau_{c(x)}) = +1$. Thus $T_1$ has sign $\operatorname{sgn}(\mu_{a, M_2})$ on each of the $M_1$ fibers, so $\operatorname{sgn}(T_1) = \operatorname{sgn}(\mu_{a, M_2})^{M_1} = \operatorname{sgn}(\mu_{a, M_2})$ because $M_1$ is odd.
- On each slice $\mathbb{Z}/M_1\mathbb{Z} \times \{y\}$, $T_2$ applies $\mu_{a, M_1}$, so $\operatorname{sgn}(T_2) = \operatorname{sgn}(\mu_{a, M_1})^{M_2} = \operatorname{sgn}(\mu_{a, M_1})$ because $M_2$ is odd.

Therefore $\operatorname{sgn}(\mu_{a, M_1 M_2}) = \operatorname{sgn}(T_2)\operatorname{sgn}(T_1) = \operatorname{sgn}(\mu_{a, M_1})\operatorname{sgn}(\mu_{a, M_2})$. Since the Jacobi symbol $\bigl(\frac{a}{M}\bigr)$ is likewise completely multiplicative in odd $M$ and agrees with $\operatorname{sgn}(\mu_{a, M})$ on $M = 1$ and all odd primes, induction on the number of prime factors (with multiplicity) gives $\operatorname{sgn}(\mu_{a, M}) = \bigl(\frac{a}{M}\bigr)$. $\square$

---

### Proof of Theorem 1 (Items 1–3)

Fix any $k \ge 2$ and $n \ge k + 2$, and choose any $\mathbb{F}_2$-basis $(e_1, \dots, e_n)$ of the finite field $\mathbb{F}_{2^n}$, identifying $x = \sum_{i=1}^n x_i e_i \in \mathbb{F}_{2^n}$ with $(x_1, \dots, x_n) \in \mathbb{F}_2^n$.

For any integer $d \ge 1$ of binary weight $s$ (i.e., $d = 2^{j_1} + \cdots + 2^{j_s}$ with $0 \le j_1 < \cdots < j_s$):
- **Degree $\le s$:** Since the Frobenius maps $x \mapsto x^{2^{j_r}}$ are $\mathbb{F}_2$-linear,
  $$x^d = \prod_{r=1}^s x^{2^{j_r}} = \prod_{r=1}^s \left(\sum_{i=1}^n x_i e_i^{2^{j_r}}\right).$$
  Expanding this product expresses $x^d$ as an $\mathbb{F}_{2^n}$-linear combination of monomials of degree $s$ in $x_1, \dots, x_n$ (whose ANF reduction modulo $x_i^2 - x_i$ has degree at most $s$). Taking coordinates in the basis $(e_1, \dots, e_n)$ gives $n$ polynomials $E_1, \dots, E_n \in \mathbb{F}_2[x_1, \dots, x_n]$ each of degree at most $s$.
- **Bijectivity and sign:** Suppose $\gcd(d, M) = 1$, where $M := 2^n - 1$ (note $M$ is odd and $M \equiv 3 \pmod 4$ since $n \ge 4$). Then $E(x) = x^d$ fixes $0$ and acts as a bijection on the cyclic multiplicative group $\mathbb{F}_{2^n}^\times \cong \mathbb{Z}/M\mathbb{Z}$. Choosing a primitive element $\zeta \in \mathbb{F}_{2^n}^\times$ identifies $E|_{\mathbb{F}_{2^n}^\times}$ with $\mu_{d, M}(a) = da \bmod M$. Since $0$ is a fixed point, Lemma 2 yields
  $$\operatorname{sgn}(E) = \operatorname{sgn}(\mu_{d, M}) = \left(\frac{d}{M}\right).$$

Now deduce Items 1–3:

- **Item 1 ($d = 2^k - 1$, $n = 2mk + 1$ for any $k \ge 2$ and $m \ge 1$):**
  Here $d = \sum_{j=0}^{k-1} 2^j$ has binary weight $k$, so every component of $E(x) = x^d$ has degree at most $k$. Moreover, at least one component has exact degree $k$: in the expansion of $\prod_{j=0}^{k-1} (\sum_{i=1}^n x_i e_i^{2^j})$, the multilinear monomial $x_1 x_2 \cdots x_k$ cannot be produced or cancelled by reducing any higher-degree term modulo $x_i^2 - x_i$ (as reduction only yields variables appearing in the original product, so only permutations of $\{1, \dots, k\}$ produce $x_1 \cdots x_k$), and its $\mathbb{F}_{2^n}$-coefficient is the Moore determinant
  $$\sum_{\sigma \in S_k} \prod_{j=0}^{k-1} e_{\sigma(j+1)}^{2^j} = \det\bigl(e_i^{2^j}\bigr)_{\substack{1 \le i \le k \\ 0 \le j \le k-1}}$$
  (using $-1 = 1$ in $\mathbb{F}_2$). This determinant is nonzero: if scalars $\lambda_0, \dots, \lambda_{k-1} \in \mathbb{F}_{2^n}$ not all zero satisfied $\sum_{j=0}^{k-1} \lambda_j e_i^{2^j} = 0$ for all $1 \le i \le k$, then the nonzero polynomial $L(T) = \sum_{j=0}^{k-1} \lambda_j T^{2^j}$ of degree at most $2^{k-1}$ would vanish by $\mathbb{F}_2$-linearity on all $2^k$ elements of $\operatorname{span}_{\mathbb{F}_2}(e_1, \dots, e_k)$, impossible over a field. Hence at least one coordinate of $E(x)$ contains the degree-$k$ monomial $x_1 \cdots x_k$ in its ANF.

  Next, compute $M \bmod d$:
  $$M = 2^{2mk+1} - 1 = 2\bigl((2^k)^{2m} - 1\bigr) + 1 \equiv 1 \pmod{2^k - 1}.$$
  Therefore $\gcd(d, M) = \gcd(d, 1) = 1$, so $E$ is a bijection on $\mathbb{F}_{2^n}$. Furthermore, since $k \ge 2$ and $n \ge 5$, both $d = 2^k - 1 \equiv 3 \pmod 4$ and $M = 2^n - 1 \equiv 3 \pmod 4$. By quadratic reciprocity for the Jacobi symbol,
  $$\operatorname{sgn}(E) = \left(\frac{d}{M}\right) = -\left(\frac{M}{d}\right) = -\left(\frac{1}{d}\right) = -1.$$
  Since $n = 2mk + 1 \ge 2k + 1 > k + 2$, Lemma 1 implies that $E$ has no degree-$\le k$ in situ program (even augmented with $\operatorname{AGL}(n, \mathbb{F}_2)$).

- **Item 2 ($d = 3 = 2^0 + 2^1$, any $k \ge 2$ and any odd $n \ge k + 2$):**
  Here $d = 3$ has binary weight $2 \le k$, so every component of $E(x) = x^3$ has degree at most $2 \le k$. Since $n$ is odd, $2^n \equiv (-1)^n = -1 \equiv 2 \pmod 3$, so $M = 2^n - 1 \equiv 1 \pmod 3$. Thus $\gcd(3, M) = 1$, so $E$ is a bijection. Since $n \ge 4$ (as $n \ge k + 2$ is odd and $k \ge 2$, hence $n \ge 5$), $M \equiv 3 \pmod 4$, and quadratic reciprocity gives
  $$\operatorname{sgn}(E) = \left(\frac{3}{M}\right) = -\left(\frac{M}{3}\right) = -\left(\frac{1}{3}\right) = -1.$$
  Since $k \le n - 2$, Lemma 1 implies that $E$ has no degree-$\le k$ in situ program (even augmented with $\operatorname{AGL}(n, \mathbb{F}_2)$).

- **Item 3 (Concrete witness $k = 2, n = 5$):**
  The polynomial $t^5 + t^2 + 1 \in \mathbb{F}_2[t]$ is irreducible over $\mathbb{F}_2$: it has no roots in $\mathbb{F}_2$ ($0 \mapsto 1$, $1 \mapsto 1$) and is not divisible by $t^2 + t + 1$ (the unique irreducible quadratic over $\mathbb{F}_2$, since $(t^2 + t + 1)(t^3 + t^2) = t^5 + t^2$ leaves remainder $1$). On $\mathbb{F}_{32} = \mathbb{F}_2[t]/(t^5 + t^2 + 1)$, the group $\mathbb{F}_{32}^\times$ has prime order $M = 31$, so $t$ is a primitive element. Direct calculation of $3^r \bmod 31$ shows $3^{15} \equiv 30 \equiv -1 \pmod{31}$ and $3^6 \equiv 16, 3^{10} \equiv 25 \not\equiv 1 \pmod{31}$, so the multiplicative order of $3$ modulo $31$ is $30$. Hence $E(x) = x^3$ fixes $0$ and $1$ and forms a single $30$-cycle on $\mathbb{F}_{32} \setminus \{0, 1\}$, giving $\operatorname{sgn}(E) = (-1)^{30 - 1} = -1$. Expanding $(x_1 + x_2 t + x_3 t^2 + x_4 t^3 + x_5 t^4)^3 \bmod (t^5 + t^2 + 1)$ yields the five degree-$2$ coordinate polynomials $E_1, \dots, E_5$ stated in Theorem 1(3) (independently verified on all $32$ inputs in `verify.py`). Since $2 < 3 = 5 - 2$, Lemma 1 rules out any degree-$\le 2$ (and in fact any degree-$\le 3$) in situ program for $E$. $\square$

---

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- **What is proved:** Open Problem 3(1) of Burckel–Gioan–Thomé (*DMTCS* **16:1**, 2014, p. 140) is answered **NO** unconditionally for every degree bound $k \ge 2$ (with infinitely many counterexample dimensions $n$ for every $k \ge 2$, including exact-degree-$k$ bijections for $n = 2mk + 1$ and quadratic bijections $x \mapsto x^3$ for all odd $n \ge k + 2$). Consequently, Open Problem 3(2) ("If so, ...") is vacuous for every $k \ge 2$. (By contrast, for $k = 1$, §6 of the same paper proves the answer is **YES** for all $n \ge 1$.)
- **What is NOT claimed:**
  1. This disproof does **not** determine which small pairs $(n, k)$ with $n \le k + 1$ (e.g., $(n, k) = (3, 2)$ or $(4, 2)$) admit degree-$\le k$ in situ programs.
  2. It does **not** determine whether every *even* degree-$\le k$ bijection on $\mathbb{F}_2^n$ (or every non-bijective degree-$\le k$ map) admits a degree-$\le k$ in situ program when $k \le n - 2$.
  3. It does **not** address Open Problem 1 (shortest linear in situ programs over arbitrary fields/rings) or Open Problem 2 (dynamic multicast routing) of the same paper.
  4. The finite checks in `verify.py` verify the explicit $(k, n) = (2, 5)$ and $(3, 7)$ witnesses, all $2048$ quadratic bijective instructions on $\mathbb{F}_2^5$, small Zolotarev pairs, and the paper's $(n, k) = (3, 2)$ example only; they do not replace the general proof above.

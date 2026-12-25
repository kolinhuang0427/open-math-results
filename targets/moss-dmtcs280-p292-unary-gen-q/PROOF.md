# Disproof: $f(x) = (1 + x + x^2)^{-1}$ Does Not Generate $\mathbb{Q}$

## Target Question (Moss, *DMTCS* 4 (2001), p. 292)

After noting that adding a $4$-ary symbol $f$ with the equation $f(w,x,y,z)\cdot(1+w^2+x^2+y^2+z^2)=1$ to a commutative-ring specification of $\mathbb{Z}$ yields a one-sorted equational specification of $\langle \mathbb{Q},0,1,+,-,\times\rangle$, Moss writes (p. 292):

> "Perhaps a unary function like $f(x) = (1 + x + x^2)^{-1}$ would work, but the matter is open. (As Ignacio Viglizzo pointed out to me, $f(x) = (1 + x^2)^{-1}$ does not work because the smallest subring of $Q$ closed under this operation does not contain $1/3$.)"

**Answer:** **No.** The unary function $f(x) = (1 + x + x^2)^{-1}$ does **not** work:

1. The smallest unital subring of $\mathbb{Q}$ closed under $f$ is contained in the $2$-adic localization $\mathbb{Z}_{(2)}$ and omits $1/2$ (in fact, it equals $\mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$ and omits $1/q$ for every prime $q \equiv 2 \pmod 3$).
2. Consequently, for **any** set $E$ of equations in the ring signature $\{0,1,+,-,\times\}$ satisfied by $\mathbb{Q}$ (in particular, the laws of commutative rings with $1$, or any equational specification of $\mathbb{Z}$ valid in $\mathbb{Q}$), the initial algebra of $E \cup \{f(x)\cdot(1+x+x^2)=1\}$ over $\Sigma = \{0,1,+,-,\times,f\}$ cannot have $\{0,1,+,-,\times\}$-reduct isomorphic to $\langle \mathbb{Q},0,1,+,-,\times\rangle$.

*(Scope note: This settles the specific open question about $f(x)=(1+x+x^2)^{-1}$ on p. 292. It does not address the broader question on p. 299 of specifying $\langle \mathbb{Q},0,1,+,-,\times\rangle$ with an arbitrary single unary hidden symbol.)*

## Proof

### 1. Totality of $f$ on $\mathbb{Q}$

For any $x = a/b \in \mathbb{Q}$ with $a,b \in \mathbb{Z}$ and $b \neq 0$,
$$
4(b^2 + ab + a^2) = (2a + b)^2 + 3b^2 \ge 3b^2 > 0.
$$
Hence $b^2 + ab + a^2 > 0$, so $1 + x + x^2 = (b^2 + ab + a^2)/b^2 > 0$ for all $x \in \mathbb{Q}$. Therefore $f(x) = (1 + x + x^2)^{-1} = b^2/(b^2 + ab + a^2)$ is a well-defined total function on $\mathbb{Q}$.

### 2. Closure of $\mathbb{Z}_{(2)}$ under $f$ (Immediate Disproof)

Define the localization of $\mathbb{Z}$ away from $2$:
$$
\mathbb{Z}_{(2)} := \{a/b \in \mathbb{Q} : a, b \in \mathbb{Z},\; b \text{ odd}\}.
$$

**Well-definedness and exclusion of $1/2$.** Clearly $1/2 \notin \mathbb{Z}_{(2)}$: if $1/2 = a/b$ with $a,b \in \mathbb{Z}$, then $b = 2a$ is even. (More generally, if $u/v \in \mathbb{Q}$ is in lowest terms with $2 \mid v$ and $u/v = a/b$ with $a,b \in \mathbb{Z}$, then $ub = va$ gives $v \mid ub$, hence $v \mid b$ since $\gcd(u,v)=1$, so $b$ is even; thus $u/v \notin \mathbb{Z}_{(2)}$.)

**Subring property.** We have $0 = 0/1 \in \mathbb{Z}_{(2)}$ and $1 = 1/1 \in \mathbb{Z}_{(2)}$. For any $a/b, c/d \in \mathbb{Z}_{(2)}$ with $b,d$ odd, the product $bd$ is odd, so
$$
\frac{a}{b} + \frac{c}{d} = \frac{ad+bc}{bd} \in \mathbb{Z}_{(2)}, \qquad -\frac{a}{b} = \frac{-a}{b} \in \mathbb{Z}_{(2)}, \qquad \frac{a}{b}\cdot\frac{c}{d} = \frac{ac}{bd} \in \mathbb{Z}_{(2)}.
$$
Thus $\mathbb{Z}_{(2)}$ is a unital subring of $\mathbb{Q}$ (containing $\mathbb{Z}$).

**Closure under $f$.** Let $x = a/b \in \mathbb{Z}_{(2)}$ with $a,b \in \mathbb{Z}$ and $b$ odd. By Section 1, $b^2 + ab + a^2 > 0$ (in particular nonzero) and
$$
f(x) = \frac{b^2}{b^2 + ab + a^2}.
$$
Reducing the denominator modulo $2$, since $b \equiv 1 \pmod 2$ we have $b^2 \equiv 1 \pmod 2$, and since $a(a+1)$ is always even we have $a^2 + a \equiv 0 \pmod 2$. Therefore
$$
b^2 + ab + a^2 \equiv 1 + a + a^2 \equiv 1 \pmod 2,
$$
so $b^2 + ab + a^2$ is odd. Hence $f(x) \in \mathbb{Z}_{(2)}$.

Since $\mathbb{Z}_{(2)}$ is a unital subring of $\mathbb{Q}$ closed under $f$, the smallest unital subring of $\mathbb{Q}$ closed under $f$ is contained in $\mathbb{Z}_{(2)}$ and therefore does not contain $1/2$ (nor any rational with even reduced denominator).

### 3. Impossibility of Initial-Algebra Specification

Let $\Sigma = \{0, 1, +, -, \times, f\}$ with $f$ unary, and let $E$ be any set of equations in $\{0, 1, +, -, \times\}$ satisfied by $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$ (this includes the axioms of commutative rings with $1$, and any equational specification of $\mathbb{Z}$ whose axioms hold in $\mathbb{Q}$). Set
$$
E' := E \cup \{f(x) \cdot (1 + x + x^2) = 1\}.
$$

Since $\mathbb{Z}_{(2)}$ is a $\{0,1,+,-,\times\}$-subalgebra of $\mathbb{Q}$, every equation in $E$ holds in $\mathbb{Z}_{(2)}$ (satisfaction of universally quantified equations is preserved under passing to subalgebras). Moreover, by Sections 1–2, interpreting $f(x) = (1+x+x^2)^{-1}$ makes $\mathbb{Z}_{(2)}$ a total $\Sigma$-algebra satisfying $f(x)\cdot(1+x+x^2) = 1$. Hence $(\mathbb{Z}_{(2)}, f)$ is a model of $E'$.

Suppose for contradiction that the initial $\Sigma$-algebra $I(\Sigma, E')$ has $\{0, 1, +, -, \times\}$-reduct isomorphic to $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$. Transporting the interpretation of $f$ along this isomorphism equips $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$ with a total unary operation $\tilde{f}$ such that $(\mathbb{Q}, \tilde{f})$ is an initial model of $E'$. Because $(\mathbb{Z}_{(2)}, f)$ is a model of $E'$, initiality provides a $\Sigma$-homomorphism
$$
h : (\mathbb{Q}, \tilde{f}) \to (\mathbb{Z}_{(2)}, f).
$$
In particular, $h$ is a unital ring homomorphism from $\mathbb{Q}$ to $\mathbb{Z}_{(2)}$. Then $h(1) = 1$, so $h(2) = h(1+1) = 2$, and therefore
$$
2 \cdot h(1/2) = h(2) \cdot h(1/2) = h(2 \cdot (1/2)) = h(1) = 1
$$
in $\mathbb{Z}_{(2)}$. Writing $h(1/2) = a/b$ with $a,b \in \mathbb{Z}$ and $b$ odd yields $2a = b$, contradicting that $b$ is odd.

*(Note: In fact, $\tilde{f}$ is forced to equal $f(x) = (1+x+x^2)^{-1}$ since $1+x+x^2 > 0$ in the field $\mathbb{Q}$, and the unique homomorphism $I(\Sigma, E') \to (\mathbb{Q}, f)$ has image contained in $\mathbb{Z}_{(2)} \subsetneq \mathbb{Q}$. The contradiction above does not even rely on uniqueness of $\tilde{f}$ or on equating the initial algebra with the subalgebra of $\mathbb{Q}$.)*

Notice also that if one tries to add further hidden symbols or equations to $E'$ without changing the intended interpretation of $f$ on $\mathbb{Q}$, as long as $\mathbb{Z}_{(2)}$ remains closed under those operations (or simply when considering the subring of $\mathbb{Q}$ generated by $\{0,1,+,-,\times,f\}$), $1/2$ remains unreachable.

### 4. Exact Characterization of the Generated Subring

For completeness, we identify the exact smallest unital subring $R \subseteq \mathbb{Q}$ closed under $f(x) = (1+x+x^2)^{-1}$.

**Proposition.** Let $S := \{a/b \in \mathbb{Q} : a,b \in \mathbb{Z},\; b > 0,\; q \nmid b \text{ for every prime } q \equiv 2 \pmod 3\}$. Then $R = S = \mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$.

**Proof.**
- *$R \subseteq S$:* Clearly $0, 1 \in S$, and if $a/b, c/d \in S$ then $bd > 0$ has no prime factor $q \equiv 2 \pmod 3$, so $S$ is a unital subring of $\mathbb{Q}$. For any $x = a/b \in S$, we have $f(x) = b^2/(b^2+ab+a^2)$ with $b^2+ab+a^2 > 0$ (Section 1). Suppose for contradiction that a prime $q \equiv 2 \pmod 3$ divides $b^2+ab+a^2$. Since $x \in S$, $q \nmid b$, so $b$ is invertible in $\mathbb{F}_q$. Put $t := ab^{-1} \in \mathbb{F}_q$. Then $1 + t + t^2 = 0$ in $\mathbb{F}_q$, whence $t^3 - 1 = (t-1)(1+t+t^2) = 0$, so $t^3 = 1$ and $t \neq 0$. Since $q \equiv 2 \pmod 3$, we have $q - 1 \equiv 1 \pmod 3$, so $\gcd(3, q-1) = 1$; writing $1 = 3u + (q-1)v$ with $u,v \in \mathbb{Z}$ and using Fermat's little theorem $t^{q-1} = 1$ in $\mathbb{F}_q^\times$ gives
  $$
  t = (t^3)^u (t^{q-1})^v = 1^u \cdot 1^v = 1.
  $$
  Substituting $t = 1$ back into $1 + t + t^2 = 0$ gives $3 = 0$ in $\mathbb{F}_q$, contradicting $q \equiv 2 \pmod 3$. Thus no prime $q \equiv 2 \pmod 3$ divides $b^2+ab+a^2$, so $f(x) \in S$. By minimality of $R$, $R \subseteq S$.
- *$S \subseteq R$:* Let $p$ be a prime with $p = 3$ or $p \equiv 1 \pmod 3$. We show $1/p \in R$. If $p = 3$, then $f(1) = (1+1+1)^{-1} = 1/3 \in R$. If $p \equiv 1 \pmod 3$, then $3 \mid (p-1)$; since the multiplicative group $\mathbb{F}_p^\times$ is cyclic of order $p-1$, it contains an element $\bar{n}$ of order $3$, so $\bar{n} \neq 1$ and $(\bar{n}-1)(1+\bar{n}+\bar{n}^2) = \bar{n}^3 - 1 = 0$ in $\mathbb{F}_p$, which forces $1+\bar{n}+\bar{n}^2 = 0$ in $\mathbb{F}_p$. Lifting $\bar{n}$ to $n \in \{0,1,\dots,p-1\}$, we have $1+n+n^2 = k p$ for a positive integer $k \in \mathbb{Z}_{>0}$. Since $n \in \mathbb{Z} \subseteq R$ and $R$ is closed under $f$ and multiplication,
  $$
  \frac{1}{p} = k \cdot \frac{1}{kp} = k \cdot f(n) \in R.
  $$
  Now take any $a/b \in S$ with $a,b \in \mathbb{Z}$ and $b > 0$. Every prime factor of $b$ is either $3$ or congruent to $1 \pmod 3$; factoring $b = p_1 p_2 \cdots p_m$ (with $m = 0$ if $b=1$), we obtain $a/b = a \cdot (1/p_1)\cdots(1/p_m) \in R$. Hence $S \subseteq R$, so $R = S$. Finally, the same prime-factorization argument shows $S = \mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$. $\square$

In particular, $R$ omits $1/q$ for every prime $q \equiv 2 \pmod 3$ ($q = 2, 5, 11, 17, 23, \dots$). $\blacksquare$

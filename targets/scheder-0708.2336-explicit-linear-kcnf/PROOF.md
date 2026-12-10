# Explicit Doubly-Exponential Unsatisfiable Strictly Linear $k$-CNFs and Partial-Satisfaction Barrier

**Target:** `targets/scheder-0708.2336-explicit-linear-kcnf`  
**Primary Source:** Dominik Scheder, *"Unsatisfiable Linear $k$-CNFs Exist, for every $k$"*, `arXiv:0708.2336v1` [cs.DM] (`two-disjoint.tex`, Section 7 "Conclusion", L742–758; submitted 2007-08-17); reiterated in Dominik Scheder, *"Unsatisfiable Linear CNF Formulas Are Large and Complex"*, `arXiv:0905.1587v5` / *STACS 2010*, `DOI:10.4230/LIPIcs.STACS.2010.2490`, and *"Satisfiability of Almost Disjoint CNF Formulas"*, `arXiv:0807.1282v2`.  
**Status Label:** Written proof, internally audited (blind Pro audit `audit-117` Pass 1 PASS; independent Gate 1 exact verifier `check-77` PASS; Gate 5 coordinator-verified; not externally peer reviewed).

---

## 1. Exact Problem Statement, Primary-Source Fidelity, and Scope Boundary

### 1.1 Verbatim Problem Statement (`arXiv:0708.2336v1`, `two-disjoint.tex` §7, L742–758)

From Dominik Scheder, `arXiv:0708.2336v1` (`two-disjoint.tex`, Section 7 "Conclusion", L744–758):

> "We showed that the size of a smallest unsatisfiable linear $k$-CNF is in $\Omega\left(k2^k\right) \cap O\left(k^4 4^k\right)$. However, the best constructive upper bound is a tower-like function. It is desirable to find a way to *construct* unsatisfiable $k$-CNFs of reasonable size, since this will give much better insight into the structure of those formulas than a probabilistic proof.
>
> One approach would be to use hypergraph vertex coloring problems: If one translates the $k$-colorability problem of a $d$-uniform linear hypergraph into a CNF in the natural way, one obtains a linear CNF with clauses of size $k$ and $d$. There are linear $d$-uniform hypergraphs with arbitrarily large chromatic number, for any $d$. This follows e.g. from the Hales-Jewett-Theorem on combinatorial lines. However, the bounds obtained from this theorem are tower-like, too."

In the follow-up `arXiv:0905.1587v5` / *STACS 2010* (`DOI:10.4230/LIPIcs.STACS.2010.2490`), Scheder tightens the non-constructive bounds to $\frac{4^k}{8 e^2 (k-1)^2} < f(k) \le 4 k^2 4^k$ and reiterates:

> "The upper bound uses probabilistic means, and we have no explicit construction coming even close to it. ... We have no explicit construction avoiding the tower-like growth in Theorem 1.1."

He also proves in `arXiv:0905.1587v5` that every unsatisfiable linear $k$-CNF has tree-like resolution complexity at least $2^{2^{k/2 - 1}}$, and every strictly tree-like linear $k$-CNF requires tower-height $\approx k$ clauses—explaining why every recursive forcer or augmented-tree construction hits a tower of height $\Omega(k)$.

In addition, Section 4 (Theorem 4.1, `two-disjoint.tex` L395–400) proves probabilistically:

> "For every $k \in \mathbb{N}$ and $\delta > 0$, there is a linear $k$-CNF $F_{k,\delta}$ such that every assignment leaves at least fraction of $(1-\delta)2^{-k}$ of all clauses unsatisfied."

### 1.2 Primary Definitions (`two-disjoint.tex` Abstract L48–60, §1 L69–99)

- A **CNF formula** $F$ over a finite Boolean variable set $V$ is a finite set of **clauses**, where each clause $C \in F$ is a set of literals $x$ or $\bar{x}$ ($x \in V$).
- For a literal $l \in \{x, \bar{x}\}$, $\operatorname{vbl}(l) := x$, and $\operatorname{vbl}(C) := \{\operatorname{vbl}(l) \mid l \in C\}$.
- An **exact $k$-CNF** satisfies $|C| = |\operatorname{vbl}(C)| = k$ for every $C \in F$ (every clause consists of $k$ literals over $k$ pairwise distinct variables; no duplicate literals and no complementary pair $\{x, \bar{x}\}$ inside any clause).
- $F$ is **(strictly) linear** if $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ for all distinct clauses $C, D \in F$.
- An **assignment** $\rho : V \to \{0, 1\}$ **satisfies** a literal $x$ if $\rho(x) = 1$, satisfies $\bar{x}$ if $\rho(x) = 0$, satisfies a clause $C$ if it satisfies at least one $l \in C$, and **falsifies** $C$ otherwise. $F$ is **unsatisfiable** if every $\rho : V \to \{0, 1\}$ falsifies at least one $C \in F$.
- The **size** of $F$ is the number of clauses $|F|$.

### 1.3 Scope Boundary & Summary of Results

We give the first **closed-form explicit, zero-search, zero-randomness, sub-tower** infinite family $\{F_k\}_{k \ge 2}$ of unsatisfiable strictly linear exact-$k$-CNFs (Theorem 1), breaking the tower-of-height-$k$ constructive barrier of Scheder (`0708.2336` Theorem 3.2: $t(0)=1$, $t(k+1)=t(k)2^{t(k)}$) and Porschen–Speckenmeyer–Zhao (*DAM* 2009) all the way down to **tower height $2$ (doubly exponential)**:
$$|F_k| = 2^{2m} < \min\!\left(2^{4 k \cdot 2^k},\; 2^{3(k+2)\cdot 2^k}\right) = 2^{2^{k + \log_2 k + O(1)}},$$
with each clause generated deterministically in $O(k^2 m^2) = O((\log |F_k|)^4)$ bit operations (total time $O(|F_k| \cdot (\log |F_k|)^4)$, near-linear in output size, and strongly explicit in the sense that any individual clause $C_{a, b}$ is computable directly from $(k, a, b)$ in $\operatorname{poly}(\log |F_k|)$ time). Already at $k = 4$, $|F_4| = 2^{108}$ beats Scheder's explicit $t(4) = 2048 \cdot 2^{2048} = 2^{2059}$ by a factor of $2^{1951}$.

Simultaneously, the exact same construction yields a constructive, explicit doubly-exponential realization of Scheder's partial-satisfaction barrier (`0708.2336` Theorem 4.1) for every $k \ge 2$ and every $\delta \in (0, 1)$ (Theorem 2).

**Explicit Open Scope Boundary:** Our Theorems 1–2 unconditionally break the tower-function constructive barrier to doubly exponential $2^{2^{k + \log_2 k + O(1)}}$ (tower height $2$) with a completely elementary, self-contained proof. Constructing an explicit **singly-exponential** $2^{O(k)}$ family of unsatisfiable linear $k$-CNFs matching Scheder's non-constructive upper bound $4 k^2 4^k$ (or closing the $k$-party linear-form correlation barrier beyond $q^{-\Omega(2^{-k})}$) **remains open** and is NOT claimed here.

---

## 2. Explicit Construction

Fix an integer $k \ge 2$.

### 2.1 Explicit Parameters

1. Let $t_0 \ge 0$ be the smallest integer such that
   $$r := 2 \cdot 3^{t_0} \qquad \text{satisfies} \qquad 2^r \ge 2k.$$
2. For **Theorem 1 (Unsatisfiable Linear $k$-CNF)**, let $t \ge t_0$ be the smallest integer such that $m := 2 \cdot 3^t$ satisfies both
   $$m \ge k r \qquad \text{and} \qquad 2^m > (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}. \tag{1}$$
3. More generally, for **Theorem 2 (Partial-Satisfaction Barrier)** with any real $\delta \in (0, 1)$, let $t \ge t_0$ be the smallest integer such that $m := 2 \cdot 3^t$ satisfies both
   $$m \ge k r \qquad \text{and} \qquad \delta^{2^{k - 1}} \cdot 2^m \ge (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}. \tag{2}$$
   (When $\delta = p_1 / p_2 \in (0, 1)$ is rational with integers $0 < p_1 < p_2$, condition (2) is the exact integer inequality $p_1^{2^{k-1}} \cdot 2^m \ge (2^{2k - 1} - 2^k)\big(p_2(2^k - 1)\big)^{2^{k - 1}}$.)

Set $q := 2^m$.

### 2.2 Explicit Serret Cyclotomic Field $\mathbb{F}_q$ and Subfield $K = \mathbb{F}_{2^r}$

Define the trinomial
$$P_t(X) := X^{2 \cdot 3^t} + X^{3^t} + 1 \in \mathbb{F}_2[X].$$
By Lemma 4.1 below, $P_t(X)$ is irreducible over $\mathbb{F}_2$ for every $t \ge 0$. Set
$$\mathbb{F}_q := \mathbb{F}_2[\theta] / \big(P_t(\theta)\big),$$
where $\theta := X + (P_t(X)) \in \mathbb{F}_q$, and set
$$\eta := \theta^{3^{t - t_0}} \in \mathbb{F}_q, \qquad K := \mathbb{F}_2(\eta) \subseteq \mathbb{F}_q.$$
By Lemma 4.1, $K \cong \mathbb{F}_{2^r}$ has $\mathbb{F}_2$-basis $\{1, \eta, \eta^2, \dots, \eta^{r - 1}\}$, and $\{1, \theta, \theta^2, \dots, \theta^{k - 1}\}$ is linearly independent over $K$.

For each integer $j \in \{0, 1, \dots, 2k - 1\}$ with binary expansion $j = \sum_{b = 0}^{r - 1} j_b 2^b$ ($j_b \in \{0, 1\}$, valid since $2k \le 2^r$), define
$$\zeta_j := \sum_{b = 0}^{r - 1} j_b \, \eta^b \in K.$$
For $i \in \{0, 1, \dots, k - 1\}$, set
$$\gamma_i := \zeta_i \in K, \qquad \alpha_i := \zeta_{k + i} \in K, \qquad c_i := \theta^i \in \mathbb{F}_q.$$

### 2.3 The Formula $F_{k, m}$

Let $\operatorname{Tr} := \operatorname{Tr}_{\mathbb{F}_q / \mathbb{F}_2} : \mathbb{F}_q \to \mathbb{F}_2$ denote the absolute field trace $\operatorname{Tr}(u) := \sum_{j = 0}^{m - 1} u^{2^j}$.

- **Variable set:** $V_{k, m} := \{0, 1, \dots, k - 1\} \times \mathbb{F}_q$, of cardinality $|V_{k, m}| = k q = k \cdot 2^m$.
- **Sign functions:** For each $i \in \{0, 1, \dots, k - 1\}$ and $(a, b) \in \mathbb{F}_q^2$, define
  $$\sigma_i(a, b) := \operatorname{Tr}\!\left(c_i \cdot (\alpha_i a + b)^{2^k - 1}\right) \in \mathbb{F}_2.$$
  (Note: $0^{2^k - 1} = 0$ since $2^k - 1 \ge 3 > 0$.)
- **Clauses:** For a variable $v \in V_{k, m}$ and bit $s \in \{0, 1\}$ (identifying $\mathbb{F}_2$ with $\{0, 1\}$), define the literal
  $$\ell(v, 0) := v, \qquad \ell(v, 1) := \bar{v},$$
  so an assignment $\rho : V_{k, m} \to \{0, 1\}$ falsifies $\ell(v, s)$ if and only if $\rho(v) = s$. For each $(a, b) \in \mathbb{F}_q^2$, define the clause
  $$C_{a, b} := \Big\{ \ell\big((i,\, b + \gamma_i a),\, \sigma_i(a, b)\big) \;:\; i = 0, 1, \dots, k - 1 \Big\}.$$
- **Formula:** $F_{k, m} := \{ C_{a, b} : (a, b) \in \mathbb{F}_q^2 \}$.

We denote $F_k := F_{k, m}$ when $m$ is chosen by (1), and $F_{k, \delta} := F_{k, m}$ when $m$ is chosen by (2).

---

## 3. Main Theorems

**Theorem 1 (Explicit Doubly-Exponential Unsatisfiable Strictly Linear $k$-CNFs).**  
*For every integer $k \ge 2$, the formula $F_k$ constructed in Section 2 satisfies:*
1. *(Exact width & strict linearity): $F_k$ is a strictly linear exact-$k$-CNF with $|V_k| = k \cdot 2^m$ variables and $|F_k| = 2^{2m}$ distinct clauses.*
2. *(Unsatisfiability): $F_k$ is unsatisfiable.*
3. *(Doubly-exponential size):*
   $$m < \min\!\left(2 k \cdot 2^k,\; 3(k + 2) 2^{k - 1}\right), \qquad |F_k| = 2^{2m} < \min\!\left(2^{4 k \cdot 2^k},\; 2^{3(k + 2) 2^k}\right).$$
4. *(Strong explicitness): Given $k$, $m$ and the field constants are determined in $O(m^4)$ deterministic bit operations with zero randomness and zero search. Given any $(a, b) \in \mathbb{F}_q^2$, the clause $C_{a, b}$ is computed in $O(k^2 m^2) = O((\log |F_k|)^4)$ deterministic bit operations; hence the entire formula $F_k$ is output in deterministic time $O(|F_k| \cdot (\log |F_k|)^4)$.*

**Theorem 2 (Explicit Partial-Satisfaction Barrier — Constructive Scheder Theorem 4.1).**  
*For every integer $k \ge 2$ and every real $\delta \in (0, 1)$, let $L := \lceil \log_2(1/\delta) \rceil \ge 1$ be the unique positive integer with $2^{-L} \le \delta < 2^{-(L - 1)}$. Then the formula $F_{k, \delta}$ constructed in Section 2 via (2) is a strictly linear exact-$k$-CNF with*
$$|F_{k, \delta}| = 2^{2m} < 2^{3(k + L + 2) 2^k}$$
*clauses, such that **every** truth assignment $\rho : V_{k, m} \to \{0, 1\}$ leaves at least a fraction $(1 - \delta) 2^{-k}$ of all clauses in $F_{k, \delta}$ unsatisfied (equivalently, satisfies at most $(1 - (1 - \delta) 2^{-k}) |F_{k, \delta}|$ clauses). For rational $\delta = p_1/p_2 \in (0, 1)$, $F_{k, \delta}$ is constructed in deterministic time $O(|F_{k, \delta}| \cdot \operatorname{poly}(\log |F_{k, \delta}| + \log p_2))$.*

---

## 4. Self-Contained Proof

We prove Theorems 1 and 2 via eight elementary, self-contained lemmas (Lemmas 4.1–4.8).

### Lemma 4.1 (Explicit Serret Irreducible Tower, Subfield $K$, and $K$-Linear Independence)

*For every integer $t \ge 0$, the trinomial $P_t(X) = X^{2 \cdot 3^t} + X^{3^t} + 1 \in \mathbb{F}_2[X]$ is irreducible over $\mathbb{F}_2$. Consequently, $\mathbb{F}_q = \mathbb{F}_2[\theta]/(P_t(\theta))$ is a field of order $2^m$ ($m = 2 \cdot 3^t$). For any $0 \le t_0 \le t$ with $r = 2 \cdot 3^{t_0}$ and $\eta = \theta^{3^{t - t_0}}$:*
1. *$K = \mathbb{F}_2(\eta) \subseteq \mathbb{F}_q$ is a subfield of order $2^r$ with $\mathbb{F}_2$-basis $\{1, \eta, \dots, \eta^{r - 1}\}$.*
2. *If $2^r \ge 2k$, then $\zeta_0, \dots, \zeta_{2k - 1} \in K$ are pairwise distinct, so $\gamma_0, \dots, \gamma_{k - 1}, \alpha_0, \dots, \alpha_{k - 1}$ are $2k$ pairwise distinct elements of $K$; in particular, $\gamma_i \ne \gamma_j$ for $i \ne j$ and $\alpha_i + \gamma_j \in K \setminus \{0\}$ for all $i, j \in \{0, \dots, k - 1\}$.*
3. *If $m \ge k r$, then $\{c_0, c_1, \dots, c_{k - 1}\} = \{1, \theta, \dots, \theta^{k - 1}\}$ is linearly independent over $K$.*

**Proof.** We first show by induction on $t \ge 0$ that there exists an integer $u_t$ with $3 \nmid u_t$ such that
$$2^{2 \cdot 3^t} = 1 + 3^{t + 1} u_t.$$
- *Base case ($t = 0$):* $2^2 = 4 = 1 + 3^1 \cdot 1$, so $u_0 = 1$ satisfies $3 \nmid u_0$.
- *Induction step ($t \to t + 1$):* Assuming $2^{2 \cdot 3^t} = 1 + 3^{t + 1} u_t$ with $3 \nmid u_t$, cubing both sides gives
  $$2^{2 \cdot 3^{t + 1}} = (1 + 3^{t + 1} u_t)^3 = 1 + 3^{t + 2} u_t + 3^{2t + 3} u_t^2 + 3^{3t + 3} u_t^3 = 1 + 3^{t + 2} u_{t + 1},$$
  where $u_{t + 1} := u_t + 3^{t + 1} u_t^2 + 3^{2t + 1} u_t^3$. Since $t \ge 0$, both $t + 1 \ge 1$ and $2t + 1 \ge 1$, so $u_{t + 1} \equiv u_t \not\equiv 0 \pmod{3}$.

Next, we determine the multiplicative order $d := \operatorname{ord}_{3^{t + 1}}(2)$ of $2$ modulo $3^{t + 1}$. From $2^{2 \cdot 3^t} = 1 + 3^{t + 1} u_t \equiv 1 \pmod{3^{t + 1}}$, we have $d \mid 2 \cdot 3^t$.
- We cannot have $d \mid 3^t$, because $2^{3^t} \equiv (-1)^{3^t} = -1 \not\equiv 1 \pmod{3}$ (as $3^t$ is odd).
- If $t \ge 1$, we cannot have $d \mid 2 \cdot 3^{t - 1}$, because $2^{2 \cdot 3^{t - 1}} = 1 + 3^t u_{t - 1} \not\equiv 1 \pmod{3^{t + 1}}$ as $3 \nmid u_{t - 1}$.

Every proper divisor of $2 \cdot 3^t$ divides either $3^t$ or (when $t \ge 1$) $2 \cdot 3^{t - 1}$; hence $d = 2 \cdot 3^t$.

Now consider $P_t(X) = X^{2 \cdot 3^t} + X^{3^t} + 1 \in \mathbb{F}_2[X]$. Over $\mathbb{F}_2$,
$$(X^{3^t} - 1) P_t(X) = X^{3^{t + 1}} - 1.$$
Since $3^{t + 1}$ is odd, the derivative $(X^{3^{t + 1}} - 1)' = 3^{t + 1} X^{3^{t + 1} - 1} = X^{3^{t + 1} - 1}$ is coprime to $X^{3^{t + 1}} - 1$ in $\mathbb{F}_2[X]$, so $X^{3^{t + 1}} - 1$ has no repeated roots in $\overline{\mathbb{F}}_2$. Let $\xi \in \overline{\mathbb{F}}_2$ be any root of $P_t(X)$. Then $\xi^{3^{t + 1}} = 1$ and $\xi^{3^t} \ne 1$. Because $3$ is prime, every proper divisor of $3^{t + 1}$ divides $3^t$, so $\xi$ has exact multiplicative order $3^{t + 1}$ in $\overline{\mathbb{F}}_2^\times$. The degree of the minimal polynomial of $\xi$ over $\mathbb{F}_2$ equals the cardinality of its Frobenius orbit $\{\xi^{2^j} : j \ge 0\}$, which is the least $e \ge 1$ such that $\xi^{2^e} = \xi$, i.e., $2^e \equiv 1 \pmod{3^{t + 1}}$. Thus $e = \operatorname{ord}_{3^{t + 1}}(2) = 2 \cdot 3^t = \deg P_t$. Therefore $P_t(X)$ is irreducible over $\mathbb{F}_2$.

For (1)–(3):
1. Since $t \ge t_0$, $\eta = \theta^{3^{t - t_0}}$ satisfies
   $$P_{t_0}(\eta) = \eta^{2 \cdot 3^{t_0}} + \eta^{3^{t_0}} + 1 = \theta^{2 \cdot 3^t} + \theta^{3^t} + 1 = P_t(\theta) = 0.$$
   As $P_{t_0}$ is irreducible over $\mathbb{F}_2$ of degree $r = 2 \cdot 3^{t_0}$, it is the minimal polynomial of $\eta$ over $\mathbb{F}_2$, so $K = \mathbb{F}_2(\eta) \subseteq \mathbb{F}_q$ has $[K : \mathbb{F}_2] = r$, order $2^r$, and $\mathbb{F}_2$-basis $\{1, \eta, \dots, \eta^{r - 1}\}$.
2. Because $2k \le 2^r$, distinct integers $j \in \{0, \dots, 2k - 1\}$ have distinct binary vectors $(j_0, \dots, j_{r - 1}) \in \mathbb{F}_2^r$, so $\zeta_0, \dots, \zeta_{2k - 1} \in K$ are pairwise distinct by $\mathbb{F}_2$-linear independence of $\{1, \eta, \dots, \eta^{r - 1}\}$. Since $\operatorname{char}(\mathbb{F}_q) = 2$, $\alpha_i + \gamma_j = 0 \iff \alpha_i = \gamma_j \iff \zeta_{k + i} = \zeta_j$, which is impossible because $k + i \ge k > j$.
3. By the tower law for field extensions,
   $$[\mathbb{F}_q : K] = \frac{[\mathbb{F}_q : \mathbb{F}_2]}{[K : \mathbb{F}_2]} = \frac{m}{r} = 3^{t - t_0}.$$
   Since $\mathbb{F}_q = \mathbb{F}_2(\theta) = K(\theta)$, the minimal polynomial of $\theta$ over $K$ has degree $[\mathbb{F}_q : K] = m / r$. Whenever $m \ge k r$, this degree is at least $k$, so $\{1, \theta, \theta^2, \dots, \theta^{k - 1}\}$ is linearly independent over $K$. $\blacksquare$

---

### Lemma 4.2 (Exact Width and Strict Linearity of $F_{k, m}$)

*For any $k \ge 2$ and any $m = 2 \cdot 3^t$ with $2^r \ge 2k$, $F_{k, m}$ is a strictly linear exact-$k$-CNF with $|V_{k, m}| = k q$ variables and $|F_{k, m}| = q^2$ distinct clauses.*

**Proof.** For each $(a, b) \in \mathbb{F}_q^2$, the variable set of $C_{a, b}$ is
$$\operatorname{vbl}(C_{a, b}) = \big\{ (i,\, b + \gamma_i a) : i \in \{0, 1, \dots, k - 1\} \big\}.$$
Its $k$ elements have pairwise distinct first coordinates $i \in \{0, \dots, k - 1\}$, so $|\operatorname{vbl}(C_{a, b})| = |C_{a, b}| = k$ (no duplicate or complementary literals).

Now suppose $(a, b), (a', b') \in \mathbb{F}_q^2$ satisfy $|\operatorname{vbl}(C_{a, b}) \cap \operatorname{vbl}(C_{a', b'})| \ge 2$, and let $(i, u)$ and $(j, v)$ be two distinct variables in the intersection. Since each $\operatorname{vbl}(C_{a, b})$ contains exactly one variable with a given first coordinate, we must have $i \ne j$. Then
$$b + \gamma_i a = u = b' + \gamma_i a' \qquad \text{and} \qquad b + \gamma_j a = v = b' + \gamma_j a'.$$
Adding these two equations in $\mathbb{F}_q$ (characteristic $2$) yields
$$(\gamma_i + \gamma_j)(a + a') = 0.$$
By Lemma 4.1(2), $\gamma_i \ne \gamma_j$, so $\gamma_i + \gamma_j \ne 0$ in the field $\mathbb{F}_q$, forcing $a = a'$ and consequently $b = u + \gamma_i a = b'$. Thus $(a, b) \ne (a', b')$ implies $|\operatorname{vbl}(C_{a, b}) \cap \operatorname{vbl}(C_{a', b'})| \le 1$. Since $k \ge 2 > 1$, this also forces $\operatorname{vbl}(C_{a, b}) \ne \operatorname{vbl}(C_{a', b'})$, hence $C_{a, b} \ne C_{a', b'}$, so $|F_{k, m}| = q^2$. $\blacksquare$

---

### Lemma 4.3 (Fourier Expansion of the Falsified-Clause Fraction)

*Let $\rho : V_{k, m} \to \{0, 1\}$ be any truth assignment. For each $i \in \{0, \dots, k - 1\}$ and $u \in \mathbb{F}_q$, set $F_i(u) := (-1)^{\rho(i, u)} \in \{-1, +1\}$. Let $\operatorname{unsat}(\rho)$ denote the number of clauses in $F_{k, m}$ falsified by $\rho$. Then*
$$\frac{\operatorname{unsat}(\rho)}{q^2} = 2^{-k} \left(1 + \sum_{\emptyset \ne S \subseteq \{0, \dots, k - 1\}} A_S\right),$$
*where for each nonempty subset $S \subseteq \{0, \dots, k - 1\}$,*
$$A_S := \mathbb{E}_{a, b \in \mathbb{F}_q}\!\left[\left(\prod_{i \in S} F_i(b + \gamma_i a)\right) \Psi_S(a, b)\right], \qquad \Psi_S(a, b) := (-1)^{\sum_{i \in S} \sigma_i(a, b)} \in \{-1, +1\}.$$
*(Here and throughout, $\mathbb{E}_{x \in X}[\cdot] := |X|^{-1} \sum_{x \in X} [\cdot]$ denotes the uniform average over a finite set $X$.)*

**Proof.** By definition of $C_{a, b}$, $\rho$ falsifies $C_{a, b}$ if and only if $\rho(i, b + \gamma_i a) = \sigma_i(a, b)$ for all $i \in \{0, \dots, k - 1\}$, which is equivalent to $F_i(b + \gamma_i a) (-1)^{\sigma_i(a, b)} = 1$ for every $i \in \{0, \dots, k - 1\}$. Since $F_i(b + \gamma_i a)(-1)^{\sigma_i(a, b)} \in \{-1, +1\}$, the indicator of this event is
$$\mathbf{1}[\rho \text{ falsifies } C_{a, b}] = \prod_{i = 0}^{k - 1} \frac{1 + F_i(b + \gamma_i a)(-1)^{\sigma_i(a, b)}}{2} = 2^{-k} \sum_{S \subseteq \{0, \dots, k - 1\}} \left(\prod_{i \in S} F_i(b + \gamma_i a)\right) \Psi_S(a, b).$$
The $S = \emptyset$ term equals $1$. Averaging uniformly over $(a, b) \in \mathbb{F}_q^2$ yields the stated identity. $\blacksquare$

---

### Lemma 4.4 (Directional Cauchy–Schwarz and Weyl Differencing Bound)

*Fix any nonempty subset $S = \{i_1, i_2, \dots, i_s\} \subseteq \{0, 1, \dots, k - 1\}$ with $1 \le s \le k$ (written in any fixed order, e.g. $i_1 < i_2 < \dots < i_s$). For each $i \in S$, define $\lambda_i := \alpha_i + \gamma_{i_s} \in K \setminus \{0\}$ and*
$$\mu_{i, j} := \begin{cases} \alpha_i + \gamma_{i_j} & \text{if } 1 \le j \le s - 1, \\ \lambda_i & \text{if } s \le j \le k - 1. \end{cases}$$
*Then for every choice of $F_i : \mathbb{F}_q \to [-1, 1]$ ($i \in S$),*
$$|A_S|^{2^{k - 1}} \le \mathbb{E}_{\mathbf{z} \in \mathbb{F}_q^{k - 1},\; x \in \mathbb{F}_q} \left| \mathbb{E}_{a \in \mathbb{F}_q} (-1)^{G_{S, \mathbf{z}, x}(a)} \right|, \tag{3}$$
*where for $\mathbf{z} = (z_1, \dots, z_{k - 1}) \in \mathbb{F}_q^{k - 1}$ and $x \in \mathbb{F}_q$,*
$$G_{S, \mathbf{z}, x}(a) := \sum_{i \in S} \operatorname{Tr}\!\left(c_i \sum_{\omega \in \{0, 1\}^{k - 1}} \left(\lambda_i a + x + \sum_{j = 1}^{k - 1} \omega_j \mu_{i, j} z_j\right)^{2^k - 1}\right) \in \mathbb{F}_2.$$

**Proof.** We establish (3) in two elementary steps.

**Step 1 ($s - 1$ directional Cauchy–Schwarz eliminations).**  
Set $v_t := (1, \gamma_{i_t}) \in \mathbb{F}_q^2$ for $1 \le t \le s - 1$. We prove by induction on $m' = 0, 1, \dots, s - 1$ that for any functions $F_{i_1}, \dots, F_{i_s} : \mathbb{F}_q \to [-1, 1]$ and $\Psi : \mathbb{F}_q^2 \to [-1, 1]$,
$$\left|\mathbb{E}_{a, b \in \mathbb{F}_q}\!\left[\left(\prod_{j = 1}^{s} F_{i_j}(b + \gamma_{i_j} a)\right) \Psi(a, b)\right]\right|^{2^{m'}} \le \mathbb{E}_{h_1, \dots, h_{m'} \in \mathbb{F}_q}\!\left|\mathbb{E}_{a, b \in \mathbb{F}_q}\!\left[\left(\prod_{j = m' + 1}^{s} F_{i_j}^{(\mathbf{h})}(b + \gamma_{i_j} a)\right) \Psi^{(\mathbf{h})}(a, b)\right]\right|, \tag{4}$$
where $\mathbf{h} = (h_1, \dots, h_{m'})$ and
$$F_{i_j}^{(\mathbf{h})}(u) := \prod_{\omega \in \{0, 1\}^{m'}} F_{i_j}\!\left(u + \sum_{t = 1}^{m'} \omega_t (\gamma_{i_j} + \gamma_{i_t}) h_t\right), \qquad \Psi^{(\mathbf{h})}(a, b) := \prod_{\omega \in \{0, 1\}^{m'}} \Psi\!\left((a, b) + \sum_{t = 1}^{m'} \omega_t h_t v_t\right).$$
- *Base case ($m' = 0$):* The tuple $\mathbf{h}$ is empty, the sums over $t$ are $0$, and (4) holds with equality.
- *Induction step ($m' \to m' + 1$, where $0 \le m' \le s - 2$):* Squaring both sides of (4) and applying Cauchy–Schwarz $(\mathbb{E}_{\mathbf{h}}[Y])^2 \le \mathbb{E}_{\mathbf{h}}[Y^2]$ over $\mathbf{h} \in \mathbb{F}_q^{m'}$ (trivial equality if $m' = 0$) gives
  $$\left|\mathbb{E}_{a, b \in \mathbb{F}_q}\!\left[\left(\prod_{j = 1}^{s} F_{i_j}(b + \gamma_{i_j} a)\right) \Psi(a, b)\right]\right|^{2^{m' + 1}} \le \mathbb{E}_{\mathbf{h} \in \mathbb{F}_q^{m'}} \left|\mathbb{E}_{a, b \in \mathbb{F}_q}\!\left[\left(\prod_{j = m' + 1}^{s} H_j(b + \gamma_{i_j} a)\right) \Phi(a, b)\right]\right|^2,$$
  where $H_j := F_{i_j}^{(\mathbf{h})}$ and $\Phi := \Psi^{(\mathbf{h})}$ are $[-1, 1]$-valued. Fix $\mathbf{h}$ and make the bijection $(a, b) \mapsto (a, x)$ on $\mathbb{F}_q^2$ given by $x := b + \gamma_{i_{m' + 1}} a$ (inverse $b = x + \gamma_{i_{m' + 1}} a$, since $\operatorname{char}(\mathbb{F}_q) = 2$). Then $b + \gamma_{i_j} a = x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a$. Applying Cauchy–Schwarz over $x \in \mathbb{F}_q$ and using $|H_{m' + 1}(x)| \le 1$,
  \begin{align*}
  &\left|\mathbb{E}_{x \in \mathbb{F}_q}\!\left[H_{m' + 1}(x) \cdot \mathbb{E}_{a \in \mathbb{F}_q}\!\left[\left(\prod_{j = m' + 2}^{s} H_j(x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a)\right) \Phi(a, x + \gamma_{i_{m' + 1}} a)\right]\right]\right|^2 \\
  &\le \mathbb{E}_{x \in \mathbb{F}_q}\!\left[\left(\mathbb{E}_{a \in \mathbb{F}_q}\!\left[\left(\prod_{j = m' + 2}^{s} H_j(x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a)\right) \Phi(a, x + \gamma_{i_{m' + 1}} a)\right]\right)^2\right] \\
  &= \mathbb{E}_{x, a_1, a_2 \in \mathbb{F}_q}\!\left[\left(\prod_{j = m' + 2}^{s} H_j(x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a_1) H_j(x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a_2)\right) \Phi(a_1, x + \gamma_{i_{m' + 1}} a_1) \Phi(a_2, x + \gamma_{i_{m' + 1}} a_2)\right].
  \end{align*}
  Now apply the bijection $(x, a_1, a_2) \mapsto (a, b, h_{m' + 1})$ on $\mathbb{F}_q^3$ defined by $a := a_1$, $h_{m' + 1} := a_2 + a_1$, $b := x + \gamma_{i_{m' + 1}} a_1$ (inverse: $a_1 = a$, $a_2 = a + h_{m' + 1}$, $x = b + \gamma_{i_{m' + 1}} a$). Under this change of variables:
  - $x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a_1 = b + \gamma_{i_j} a$,
  - $x + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) a_2 = b + \gamma_{i_j} a + (\gamma_{i_j} + \gamma_{i_{m' + 1}}) h_{m' + 1}$,
  - $(a_1, x + \gamma_{i_{m' + 1}} a_1) = (a, b)$,
  - $(a_2, x + \gamma_{i_{m' + 1}} a_2) = (a + h_{m' + 1}, b + \gamma_{i_{m' + 1}} h_{m' + 1}) = (a, b) + h_{m' + 1} v_{m' + 1}$.
  
  Hence the expectation equals $\mathbb{E}_{h_{m' + 1}} \mathbb{E}_{a, b} \big[\big(\prod_{j = m' + 2}^s F_{i_j}^{(\mathbf{h}, h_{m'+1})}(b + \gamma_{i_j} a)\big) \Psi^{(\mathbf{h}, h_{m'+1})}(a, b)\big]$. Applying the triangle inequality inside $\mathbb{E}_{h_{m' + 1}}$ completes the induction.

At $m' = s - 1$, applying (4) to $\Psi = \Psi_S$, substituting $x := b + \gamma_{i_s} a$ ($b = x + \gamma_{i_s} a$), and using the triangle inequality with $|F_{i_s}^{(h_1, \dots, h_{s - 1})}(x)| \le 1$, we obtain
$$|A_S|^{2^{s - 1}} \le \mathbb{E}_{h_1, \dots, h_{s - 1}, x \in \mathbb{F}_q} \left| \mathbb{E}_{a \in \mathbb{F}_q} \Psi_S^{(h_1, \dots, h_{s - 1})}(a, x + \gamma_{i_s} a) \right|. \tag{5}$$

**Step 2 ($k - s$ Weyl differencing steps in $a$).**  
For any function $\phi : \mathbb{F}_q \to [-1, 1]$ and any integer $d \ge 0$, we claim
$$\left|\mathbb{E}_{a \in \mathbb{F}_q} \phi(a)\right|^{2^d} \le \mathbb{E}_{w_1, \dots, w_d \in \mathbb{F}_q} \left|\mathbb{E}_{a \in \mathbb{F}_q} \prod_{\tau \in \{0, 1\}^d} \phi\!\left(a + \sum_{u = 1}^{d} \tau_u w_u\right)\right|. \tag{6}$$
Indeed, (6) holds with equality for $d = 0$, and for $d \to d + 1$, squaring (6), applying Cauchy–Schwarz over $(w_1, \dots, w_d)$, expanding $|\mathbb{E}_a \tilde{\phi}(a)|^2 = \mathbb{E}_{a_1, a_2} \tilde{\phi}(a_1) \tilde{\phi}(a_2) = \mathbb{E}_{w_{d + 1}} \mathbb{E}_a \tilde{\phi}(a) \tilde{\phi}(a + w_{d + 1})$ (via the bijection $a = a_1, w_{d + 1} = a_2 + a_1$), and bringing $|\cdot|$ inside $\mathbb{E}_{w_{d + 1}}$ establishes (6).

Raise (5) to the power $2^{k - s}$ using $k - s$ repeated applications of Cauchy–Schwarz $(\mathbb{E}[Y])^2 \le \mathbb{E}[Y^2]$ for nonnegative $Y$, and then apply (6) with $d = k - s$ to $\phi(a) := \Psi_S^{(h_1, \dots, h_{s - 1})}(a, x + \gamma_{i_s} a)$. Writing $\mathbf{z} = (z_1, \dots, z_{k - 1}) := (h_1, \dots, h_{s - 1}, w_1, \dots, w_{k - s}) \in \mathbb{F}_q^{k - 1}$ and setting $v_j := (1, \gamma_{i_s})$ for $s \le j \le k - 1$, shifting $a \mapsto a + \sum_{u = 1}^{k - s} \tau_u w_u$ shifts $(a, x + \gamma_{i_s} a)$ by $\sum_{j = s}^{k - 1} \tau_{j - s + 1} z_j v_j$. Thus
$$|A_S|^{2^{k - 1}} \le \mathbb{E}_{\mathbf{z} \in \mathbb{F}_q^{k - 1},\; x \in \mathbb{F}_q} \left| \mathbb{E}_{a \in \mathbb{F}_q} \prod_{\omega \in \{0, 1\}^{k - 1}} \Psi_S\!\left((a, x + \gamma_{i_s} a) + \sum_{j = 1}^{k - 1} \omega_j z_j v_j\right) \right|.$$
For each $i \in S$ and $\omega \in \{0, 1\}^{k - 1}$, evaluate the affine form $\alpha_i a' + b'$ at $(a', b') = (a, x + \gamma_{i_s} a) + \sum_{j = 1}^{k - 1} \omega_j z_j v_j$:
$$\alpha_i a' + b' = \alpha_i\!\left(a + \sum_{j = 1}^{k - 1} \omega_j z_j\right) + \left(x + \gamma_{i_s} a + \sum_{j = 1}^{s - 1} \omega_j \gamma_{i_j} z_j + \sum_{j = s}^{k - 1} \omega_j \gamma_{i_s} z_j\right) = \lambda_i a + x + \sum_{j = 1}^{k - 1} \omega_j \mu_{i, j} z_j.$$
Since $\Psi_S(a', b') = (-1)^{\sum_{i \in S} \operatorname{Tr}(c_i (\alpha_i a' + b')^{2^k - 1})}$ and $\operatorname{Tr}$ is $\mathbb{F}_2$-linear, the product over $\omega \in \{0, 1\}^{k - 1}$ equals $(-1)^{G_{S, \mathbf{z}, x}(a)}$, proving (3). $\blacksquare$

---

### Lemma 4.5 (Characteristic-$2$ Moore Finite-Difference Identity)

*For every integer $k \ge 2$, the following identity holds in the polynomial ring $\mathbb{F}_2[Z, Y_1, \dots, Y_{k - 1}]$:*
$$\sum_{\omega \in \{0, 1\}^{k - 1}} \left(Z + \sum_{j = 1}^{k - 1} \omega_j Y_j\right)^{2^k - 1} = K_0(Y_1, \dots, Y_{k - 1}) + \sum_{\nu = 0}^{k - 1} Z^{2^\nu} c_\nu(Y_1, \dots, Y_{k - 1}),$$
*where $K_0 \in \mathbb{F}_2[Y_1, \dots, Y_{k - 1}]$ is independent of $Z$, and for each $\nu \in \{0, 1, \dots, k - 1\}$,*
$$c_\nu(Y_1, \dots, Y_{k - 1}) := \det\!\left(Y_j^{2^e}\right)_{\substack{e \in \{0, \dots, k - 1\} \setminus \{\nu\} \\ 1 \le j \le k - 1}} \in \mathbb{F}_2[Y_1, \dots, Y_{k - 1}]$$
*is a homogeneous polynomial of total degree $(2^k - 1) - 2^\nu$. In particular, for $\nu = 0$,*
$$c_0(Y_1, \dots, Y_{k - 1}) = M_0(Y_1, \dots, Y_{k - 1})^2, \qquad M_0(Y_1, \dots, Y_{k - 1}) := \det\!\left(Y_j^{2^{e'}}\right)_{\substack{0 \le e' \le k - 2 \\ 1 \le j \le k - 1}}.$$

**Proof.** Since $2^k - 1 = \sum_{e = 0}^{k - 1} 2^e$ and $(U + V)^{2^e} = U^{2^e} + V^{2^e}$ in characteristic $2$,
$$\left(Z + \sum_{j = 1}^{k - 1} \omega_j Y_j\right)^{2^k - 1} = \prod_{e = 0}^{k - 1} \left(Z^{2^e} + \sum_{j = 1}^{k - 1} \omega_j Y_j^{2^e}\right).$$
Expanding the product over all tuples $\mathbf{a} = (a_0, a_1, \dots, a_{k - 1}) \in \{0, 1, \dots, k - 1\}^k$ (where $a_e = 0$ selects $Z^{2^e}$ and $a_e = j \ge 1$ selects $\omega_j Y_j^{2^e}$ from factor $e$), write $n_j(\mathbf{a}) := |\{e \in \{0, \dots, k - 1\} : a_e = j\}|$ for $0 \le j \le k - 1$. Summing over all $\omega \in \{0, 1\}^{k - 1}$ in $\mathbb{F}_2$, the coefficient attached to tuple $\mathbf{a}$ is
$$\sum_{\omega \in \{0, 1\}^{k - 1}} \prod_{j = 1}^{k - 1} \omega_j^{n_j(\mathbf{a})} = \prod_{j = 1}^{k - 1} \left(\sum_{\omega_j \in \{0, 1\}} \omega_j^{n_j(\mathbf{a})}\right) \in \mathbb{F}_2,$$
where we adopt the convention $0^0 = 1$ (since $\omega_j$ is absent from the product when $n_j(\mathbf{a}) = 0$). For each $j \in \{1, \dots, k - 1\}$:
- if $n_j(\mathbf{a}) = 0$, then $\sum_{\omega_j \in \{0, 1\}} 1 = 1 + 1 = 0 \in \mathbb{F}_2$;
- if $n_j(\mathbf{a}) \ge 1$, then $\sum_{\omega_j \in \{0, 1\}} \omega_j^{n_j(\mathbf{a})} = 0 + 1 = 1 \in \mathbb{F}_2$.

Hence tuple $\mathbf{a}$ survives in the sum if and only if $n_j(\mathbf{a}) \ge 1$ for every $j \in \{1, \dots, k - 1\}$. Because $\sum_{j = 0}^{k - 1} n_j(\mathbf{a}) = k$, this forces $n_0(\mathbf{a}) \in \{0, 1\}$:
- The surviving tuples with $n_0(\mathbf{a}) = 0$ contain no factor $Z^{2^e}$ and sum to a polynomial $K_0(Y_1, \dots, Y_{k - 1})$ independent of $Z$.
- The surviving tuples with $n_0(\mathbf{a}) = 1$ satisfy $n_0(\mathbf{a}) = n_1(\mathbf{a}) = \dots = n_{k - 1}(\mathbf{a}) = 1$, i.e., $\mathbf{a}$ is a bijection $\{0, \dots, k - 1\} \to \{0, \dots, k - 1\}$. Grouping by the unique index $\nu \in \{0, \dots, k - 1\}$ with $a_\nu = 0$, the remaining entries $(a_e)_{e \ne \nu}$ range over all bijections $\{0, \dots, k - 1\} \setminus \{\nu\} \to \{1, \dots, k - 1\}$. Since every permutation sign is $+1$ in $\mathbb{F}_2$, the resulting sum is $\sum_{\nu = 0}^{k - 1} Z^{2^\nu} c_\nu(Y_1, \dots, Y_{k - 1})$.

Every monomial in $c_\nu(Y_1, \dots, Y_{k - 1})$ has total degree $\sum_{e \in \{0, \dots, k - 1\} \setminus \{\nu\}} 2^e = (2^k - 1) - 2^\nu$. Finally, for $\nu = 0$, replacing $e = e' + 1$ ($0 \le e' \le k - 2$) gives $Y_j^{2^e} = (Y_j^{2^{e'}})^2$, and since squaring is a ring endomorphism in characteristic $2$, $c_0(Y_1, \dots, Y_{k - 1}) = M_0(Y_1, \dots, Y_{k - 1})^2$. $\blacksquare$

---

### Lemma 4.6 (Trace-Adjoint Reduction and Non-Vanishing of $\Psi_S^*$)

*Assume $m \ge k r$ and $2^r \ge 2k$. Fix any nonempty subset $S = \{i_1, \dots, i_s\} \subseteq \{0, 1, \dots, k - 1\}$, and let $\lambda_i, \mu_{i, j}$ be as in Lemma 4.4. For $\mathbf{z} = (z_1, \dots, z_{k - 1}) \in \mathbb{F}_q^{k - 1}$, define*
$$\Phi_S(\mathbf{z}) := \sum_{i \in S} \sum_{\nu = 0}^{k - 1} \lambda_i \Big(c_i \cdot c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})\Big)^{2^{m - \nu}} \in \mathbb{F}_q,$$
*and define the formal polynomial $\Psi_S^* \in \mathbb{F}_q[z_1, \dots, z_{k - 1}]$ by*
$$\Psi_S^*(\mathbf{z}) := \sum_{\nu = 0}^{k - 1} \sum_{i \in S} \lambda_i^{2^{k - 1}} \Big(c_i \cdot c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})\Big)^{2^{k - 1 - \nu}}.$$
*Then:*
1. *For every $\mathbf{z} \in \mathbb{F}_q^{k - 1}$ and $x \in \mathbb{F}_q$, there exists $\kappa(\mathbf{z}, x) \in \mathbb{F}_2$ (independent of $a$) such that $G_{S, \mathbf{z}, x}(a) = \kappa(\mathbf{z}, x) + \operatorname{Tr}(a \cdot \Phi_S(\mathbf{z}))$ for all $a \in \mathbb{F}_q$. Consequently, whenever $\Phi_S(\mathbf{z}) \ne 0$,*
   $$\mathbb{E}_{a \in \mathbb{F}_q} (-1)^{G_{S, \mathbf{z}, x}(a)} = 0.$$
2. *For every $\mathbf{z} \in \mathbb{F}_q^{k - 1}$, $\Phi_S(\mathbf{z})^{2^{k - 1}} = \Psi_S^*(\mathbf{z})$; hence $\Phi_S(\mathbf{z}) = 0 \iff \Psi_S^*(\mathbf{z}) = 0$.*
3. *$\Psi_S^*(\mathbf{z})$ is a **nonzero** polynomial in $\mathbb{F}_q[z_1, \dots, z_{k - 1}]$ of exact total degree $D_k := 2^{2k - 1} - 2^k$.*

**Proof.** Note first that since $r = 2 \cdot 3^{t_0} \ge 2$ and $m \ge k r \ge 2k$, we have $m - \nu \ge m - (k - 1) \ge k + 1 \ge 3 > 0$ for every $\nu \in \{0, \dots, k - 1\}$, so all exponents $2^{m - \nu}$ are positive integers.

**Proof of (1).** For any $u \in \mathbb{F}_q$, $u^{2^m} = u$, so $\operatorname{Tr}(u)^2 = \sum_{j = 0}^{m - 1} u^{2^{j + 1}} = \operatorname{Tr}(u)$, which implies $\operatorname{Tr}(u) \in \mathbb{F}_2$ and $\operatorname{Tr}(u^2) = \operatorname{Tr}(u)$; inductively, $\operatorname{Tr}(u^{2^e}) = \operatorname{Tr}(u)$ for every integer $e \ge 0$. Applying Lemma 4.5 with $Z = \lambda_i a + x$ and $Y_j = \mu_{i, j} z_j$, and using $(\lambda_i a + x)^{2^\nu} = \lambda_i^{2^\nu} a^{2^\nu} + x^{2^\nu}$, we obtain
$$G_{S, \mathbf{z}, x}(a) = \kappa(\mathbf{z}, x) + \sum_{i \in S} \sum_{\nu = 0}^{k - 1} \operatorname{Tr}\!\left(c_i \lambda_i^{2^\nu} c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1}) \cdot a^{2^\nu}\right),$$
where $\kappa(\mathbf{z}, x) := \sum_{i \in S} \operatorname{Tr}\!\left(c_i K_0(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1}) + c_i \sum_{\nu = 0}^{k - 1} x^{2^\nu} c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})\right)$ does not depend on $a$. For each $i \in S$ and $0 \le \nu \le k - 1$, raising the trace argument to the power $2^{m - \nu}$ and using $\lambda_i^{2^m} = \lambda_i$, $a^{2^m} = a$ yields
$$\operatorname{Tr}\!\left(c_i \lambda_i^{2^\nu} c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1}) a^{2^\nu}\right) = \operatorname{Tr}\!\left(\lambda_i \big(c_i c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})\big)^{2^{m - \nu}} \cdot a\right).$$
Summing over $i, \nu$ by $\mathbb{F}_2$-linearity of $\operatorname{Tr}$ gives $G_{S, \mathbf{z}, x}(a) = \kappa(\mathbf{z}, x) + \operatorname{Tr}(a \cdot \Phi_S(\mathbf{z}))$.

The map $\operatorname{Tr} : \mathbb{F}_q \to \mathbb{F}_2$ is not identically zero, because the polynomial $X + X^2 + X^4 + \dots + X^{2^{m - 1}} \in \mathbb{F}_q[X]$ has degree $2^{m - 1} < 2^m = |\mathbb{F}_q|$ and thus cannot vanish on all of $\mathbb{F}_q$. Hence whenever $\Phi_S(\mathbf{z}) \ne 0$, there exists $u_0 \in \mathbb{F}_q$ with $\operatorname{Tr}(u_0) = 1$, and setting $a_0 := u_0 \Phi_S(\mathbf{z})^{-1}$ gives $\operatorname{Tr}(a_0 \Phi_S(\mathbf{z})) = 1$. The bijection $a \mapsto a + a_0$ on $\mathbb{F}_q$ maps $(-1)^{G_{S, \mathbf{z}, x}(a)}$ to $-(-1)^{G_{S, \mathbf{z}, x}(a)}$, so $\mathbb{E}_{a \in \mathbb{F}_q} (-1)^{G_{S, \mathbf{z}, x}(a)} = 0$.

**Proof of (2).** Since $\operatorname{char}(\mathbb{F}_q) = 2$, $u \mapsto u^{2^{k - 1}}$ is a field automorphism of $\mathbb{F}_q$. For every $u \in \mathbb{F}_q$ and $0 \le \nu \le k - 1$, $k - 1 - \nu \ge 0$ and $u^{2^m} = u$, so
$$\left(u^{2^{m - \nu}}\right)^{2^{k - 1}} = u^{2^{m + k - 1 - \nu}} = \left(u^{2^m}\right)^{2^{k - 1 - \nu}} = u^{2^{k - 1 - \nu}}.$$
Applying this termwise to $\Phi_S(\mathbf{z})^{2^{k - 1}}$ yields $\Psi_S^*(\mathbf{z})$ for all $\mathbf{z} \in \mathbb{F}_q^{k - 1}$. Because $u \mapsto u^{2^{k - 1}}$ is injective on $\mathbb{F}_q$, $\Phi_S(\mathbf{z}) = 0 \iff \Psi_S^*(\mathbf{z}) = 0$.

**Proof of (3).** Write $\Psi_S^*(\mathbf{z}) = \sum_{\nu = 0}^{k - 1} B_\nu(\mathbf{z})$, where
$$B_\nu(\mathbf{z}) := \sum_{i \in S} \lambda_i^{2^{k - 1}} \Big(c_i \cdot c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})\Big)^{2^{k - 1 - \nu}}.$$
By Lemma 4.5, $c_\nu(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})$ is homogeneous in $\mathbf{z}$ of degree $(2^k - 1) - 2^\nu$, so $B_\nu(\mathbf{z})$ is homogeneous in $\mathbf{z}$ of degree
$$d_\nu := 2^{k - 1 - \nu}\big((2^k - 1) - 2^\nu\big) = 2^{k - 1 - \nu}(2^k - 1) - 2^{k - 1}.$$
For $\nu = 0$, $d_0 = 2^{k - 1}(2^k - 2) = 2^{2k - 1} - 2^k = D_k$. For every $1 \le \nu \le k - 1$, $2^{k - 1 - \nu} \le 2^{k - 2}$, so
$$d_0 - d_\nu \ge \big(2^{2k - 1} - 2^k\big) - \big(2^{k - 2}(2^k - 1) - 2^{k - 1}\big) = 2^{2k - 2} - 2^{k - 2} = 2^{k - 2}(2^k - 1) > 0.$$
Thus $B_0(\mathbf{z})$ is the unique homogeneous component of $\Psi_S^*(\mathbf{z})$ of degree $D_k$, and every $B_\nu(\mathbf{z})$ ($\nu \ge 1$) has strictly smaller total degree. It therefore suffices to prove $B_0(\mathbf{z}) \not\equiv 0$ in $\mathbb{F}_q[z_1, \dots, z_{k - 1}]$.

By Lemma 4.5, $c_0(Y) = M_0(Y)^2$, so in characteristic $2$,
$$B_0(\mathbf{z}) = \sum_{i \in S} \lambda_i^{2^{k - 1}} c_i^{2^{k - 1}} M_0(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})^{2^k} = \big(R_S(\mathbf{z})\big)^{2^{k - 1}},$$
where
$$R_S(\mathbf{z}) := \sum_{i \in S} c_i \lambda_i \, M_0(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})^2 \in \mathbb{F}_q[z_1, \dots, z_{k - 1}].$$
Since $\mathbb{F}_q[z_1, \dots, z_{k - 1}]$ is an integral domain, $B_0(\mathbf{z}) \not\equiv 0 \iff R_S(\mathbf{z}) \not\equiv 0$. Expanding the $(k - 1) \times (k - 1)$ determinant $M_0$ in characteristic $2$ and squaring termwise yields
$$M_0(\mu_{i, 1} z_1, \dots, \mu_{i, k - 1} z_{k - 1})^2 = \left(\sum_{\pi \in S_{k - 1}} \prod_{j = 1}^{k - 1} \mu_{i, j}^{2^{\pi(j) - 1}} z_j^{2^{\pi(j) - 1}}\right)^2 = \sum_{\pi \in S_{k - 1}} \left(\prod_{j = 1}^{k - 1} \mu_{i, j}^{2^{\pi(j)}}\right) \prod_{j = 1}^{k - 1} z_j^{2^{\pi(j)}}.$$
Because $e \mapsto 2^e$ is injective on $\{1, \dots, k - 1\}$, the $(k - 1)!$ monomials $\prod_{j = 1}^{k - 1} z_j^{2^{\pi(j)}}$ are pairwise distinct. In particular, the monomial $z_1^2 z_2^4 \cdots z_{k - 1}^{2^{k - 1}}$ arises solely from the identity permutation $\pi = \mathrm{id}$, so its coefficient in $R_S(\mathbf{z})$ is precisely
$$C_S := \sum_{i \in S} c_i \beta_i, \qquad \beta_i := \lambda_i \prod_{j = 1}^{k - 1} \mu_{i, j}^{2^j}.$$
By Lemma 4.1(2), every $\lambda_i$ and every $\mu_{i, j}$ has the form $\alpha_i + \gamma_{i'} \in K \setminus \{0\}$, so $\beta_i \in K \setminus \{0\}$ for every $i \in S$. Because $S \ne \emptyset$ and $\{c_0, \dots, c_{k - 1}\}$ is linearly independent over $K$ by Lemma 4.1(3), we have $C_S \ne 0$. Hence $R_S(\mathbf{z}) \not\equiv 0$, $B_0(\mathbf{z}) \not\equiv 0$, and $\Psi_S^*(\mathbf{z})$ is a nonzero polynomial of total degree $D_k = 2^{2k - 1} - 2^k$. $\blacksquare$

---

### Lemma 4.7 (Schwartz–Zippel Lemma and Correlation Bound)

*For any field $\mathbb{F}$, any finite subset $E \subseteq \mathbb{F}$, any integer $N \ge 1$, and any nonzero polynomial $P \in \mathbb{F}[z_1, \dots, z_N]$ of total degree $D \ge 0$, the number of zeros of $P$ in $E^N$ is at most $D |E|^{N - 1}$. Consequently, in the setting of Lemma 4.6, for every truth assignment $\rho$ and every nonempty $S \subseteq \{0, \dots, k - 1\}$,*
$$|A_S|^{2^{k - 1}} \le \frac{2^{2k - 1} - 2^k}{2^m}. \tag{7}$$

**Proof.** We prove the zero bound by induction on $N \ge 1$.
- *Base case ($N = 1$):* A nonzero univariate polynomial of degree $D$ over a field $\mathbb{F}$ has at most $D = D |E|^0$ roots in $E$.
- *Induction step ($N - 1 \to N$, $N \ge 2$):* Write $P(z_1, \dots, z_N) = \sum_{j = 0}^{d} P_j(z_1, \dots, z_{N - 1}) z_N^j$, where $d \in \{0, \dots, D\}$ is the degree of $P$ in $z_N$ and $P_d \not\equiv 0$ has total degree at most $D - d$.
  - Tuples $(z_1, \dots, z_{N - 1}) \in E^{N - 1}$ with $P_d(z_1, \dots, z_{N - 1}) = 0$: by the induction hypothesis there are at most $(D - d) |E|^{N - 2}$ such tuples, each extending to at most $|E|$ choices of $z_N$, contributing at most $(D - d)|E|^{N - 1}$ zeros.
  - Tuples $(z_1, \dots, z_{N - 1}) \in E^{N - 1}$ with $P_d(z_1, \dots, z_{N - 1}) \ne 0$: there are at most $|E|^{N - 1}$ such tuples, and for each the univariate polynomial $z_N \mapsto P(z_1, \dots, z_N)$ is nonzero of degree $d$, contributing at most $d |E|^{N - 1}$ zeros.
  Summing gives at most $(D - d)|E|^{N - 1} + d |E|^{N - 1} = D |E|^{N - 1}$ zeros.

Now apply this with $\mathbb{F} = E = \mathbb{F}_q$, $N = k - 1 \ge 1$, $P = \Psi_S^*$, and $D = D_k = 2^{2k - 1} - 2^k$ (Lemma 4.6(3)):
$$\Pr_{\mathbf{z} \in \mathbb{F}_q^{k - 1}}[\Phi_S(\mathbf{z}) = 0] = \Pr_{\mathbf{z} \in \mathbb{F}_q^{k - 1}}[\Psi_S^*(\mathbf{z}) = 0] \le \frac{D_k}{q} = \frac{2^{2k - 1} - 2^k}{2^m}.$$
For every $\mathbf{z} \in \mathbb{F}_q^{k - 1}$ and $x \in \mathbb{F}_q$, we have $|\mathbb{E}_{a \in \mathbb{F}_q} (-1)^{G_{S, \mathbf{z}, x}(a)}| = 0$ if $\Phi_S(\mathbf{z}) \ne 0$ (Lemma 4.6(1)) and $|\mathbb{E}_{a \in \mathbb{F}_q} (-1)^{G_{S, \mathbf{z}, x}(a)}| \le 1$ if $\Phi_S(\mathbf{z}) = 0$. Substituting into Lemma 4.4 gives (7). $\blacksquare$

---

### Lemma 4.8 (Pure-Integer Parameter Bounds Accounting for Serret Rounding)

*Let $k \ge 2$ and let $t_0 \ge 0$ be minimal such that $r = 2 \cdot 3^{t_0}$ satisfies $2^r \ge 2k$. Define $M(k) := k \cdot 2^{k - 1} + 2k - 1$ and, for any integer $L \ge 1$, $M(k, L) := (k + L) 2^{k - 1} + 2k - 1$. Then:*
1. *$2^{M(k)} > (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}$, and for any $\delta \in (0, 1)$ with $L = \lceil \log_2(1/\delta) \rceil \ge 1$, $\delta^{2^{k - 1}} \cdot 2^{M(k, L)} > (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}$.*
2. *$k r \le M(k)$ for all $k \ge 4$, and $k r \le M(k, L)$ for all $k \ge 2$ and all $L \ge 1$.*
3. *The minimal $m = 2 \cdot 3^t$ satisfying (1) obeys $m < \min\!\big(2 k \cdot 2^k,\, 3(k + 2) 2^{k - 1}\big)$ for every $k \ge 2$.*
4. *For every $k \ge 2$ and $\delta \in (0, 1)$ with $L = \lceil \log_2(1/\delta) \rceil \ge 1$, the minimal $m = 2 \cdot 3^t$ satisfying (2) obeys $m < 3(k + L + 2) 2^{k - 1}$.*

**Proof.**
1. Since $0 < 2^{2k - 1} - 2^k < 2^{2k - 1}$ and $0 < 2^k - 1 < 2^k$,
   $$(2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}} < 2^{2k - 1} \cdot (2^k)^{2^{k - 1}} = 2^{k \cdot 2^{k - 1} + 2k - 1} = 2^{M(k)}.$$
   For $\delta \ge 2^{-L}$, $\delta^{2^{k - 1}} \cdot 2^{M(k, L)} \ge 2^{-L \cdot 2^{k - 1}} \cdot 2^{(k + L) 2^{k - 1} + 2k - 1} = 2^{M(k)} > (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}$.
2. We check small $k$ directly:
   - $k = 2$: $t_0 = 0, r = 2$ ($2^2 = 4 \ge 4$), so $k r = 4 \le 9 \le M(2, L)$ for all $L \ge 1$.
   - $k = 3$: $t_0 = 1, r = 6$ ($2^6 = 64 \ge 6$), so $k r = 18 \le 21 \le M(3, L)$ for all $L \ge 1$.
   - $k = 4$: $t_0 = 1, r = 6$, so $k r = 24 \le 39 = M(4) < M(4, L)$.
   - $k \ge 5$: If $t_0 = 1$, then $r = 6 < 16 \le 2^{k - 1}$, so $k r < k \cdot 2^{k - 1} < M(k) < M(k, L)$. If $t_0 \ge 2$, define $s_k := \lfloor 2^{k - 1} / 3 \rfloor$. We show $2^{s_k} \ge 2k$ for all $k \ge 5$ by induction: for $k = 5$, $s_5 = \lfloor 16/3 \rfloor = 5$ and $2^5 = 32 \ge 10$; for $k \ge 5$, $s_k \ge 5$ implies $s_{k + 1} = \lfloor 2^k / 3 \rfloor \ge 2 s_k \ge s_k + 5$, so $2^{s_{k + 1}} \ge 2^5 \cdot 2^{s_k} \ge 64 k > 2(k + 1)$. Now, if $r \ge 2^{k - 1}$, then the integer $r/3 = 2 \cdot 3^{t_0 - 1}$ satisfies $r/3 \ge 2^{k - 1}/3 \ge s_k$, whence $2^{r/3} \ge 2^{s_k} \ge 2k$, contradicting the minimality of $t_0$. Thus $r < 2^{k - 1}$, so $k r < k \cdot 2^{k - 1} < M(k) < M(k, L)$.
3. First observe $2k - 1 < 2^k$ for all $k \ge 2$ (base $k = 2$: $3 < 4$; step: $2(k + 1) - 1 = (2k - 1) + 2 < 2^k + 2^k = 2^{k + 1}$).
   - For $k = 2$: $r = 2$, $k r = 4$, $(2^3 - 2^2)(2^2 - 1)^2 = 4 \cdot 9 = 36 < 64 = 2^6$, so $t = 1$ and $m = 6 < \min(16, 24)$.
   - For $k = 3$: $r = 6$, $k r = 18$, $(2^5 - 2^3)(2^3 - 1)^4 = 24 \cdot 2401 = 57{,}624 < 262{,}144 = 2^{18}$, so $t = 2$ and $m = 18 < \min(48, 60)$.
   - For $k \ge 4$: Since $m \ge k r > r = 2 \cdot 3^{t_0}$, we have $t \ge t_0 + 1$, so $t - 1 \ge t_0$. By minimality of $t$, the integer $m / 3 = 2 \cdot 3^{t - 1}$ fails at least one condition in (1). Since every integer $\ge M(k)$ satisfies both conditions in (1) by Parts (1)–(2), we must have $m / 3 < M(k)$, i.e.,
     $$m < 3 M(k) = 3 k \cdot 2^{k - 1} + 6k - 3.$$
     Since $6k - 3 = 3(2k - 1) < 3 \cdot 2^k = 6 \cdot 2^{k - 1}$, this yields $m < 3(k + 2) 2^{k - 1}$. Also, since $k \ge 4$ implies $2^{k - 1} \ge 8 > 6$,
     $$2 k \cdot 2^k - (3 k \cdot 2^{k - 1} + 6k - 3) = k(2^{k - 1} - 6) + 3 > 0,$$
     giving $m < 2 k \cdot 2^k$.
4. For all $k \ge 2$ and $L \ge 1$, again $m \ge k r > r$ forces $t \ge t_0 + 1$, and by Parts (1)–(2) every integer $\ge M(k, L)$ satisfies both conditions in (2). Minimality of $t$ gives $m / 3 < M(k, L)$, so
   $$m < 3 M(k, L) = 3(k + L) 2^{k - 1} + 6k - 3 < 3(k + L + 2) 2^{k - 1}. \qquad \blacksquare$$

---

### 4.1 Completion of Proofs of Theorems 1 and 2

**Proof of Theorem 1.**
1. Exact width, strict linearity, $|V_k| = k \cdot 2^m$, and $|F_k| = 2^{2m}$ follow from Lemma 4.2.
2. Let $\rho : V_k \to \{0, 1\}$ be any truth assignment. By Lemma 4.3 and Lemma 4.7,
   $$\frac{\operatorname{unsat}(\rho)}{q^2} = 2^{-k}\!\left(1 + \sum_{\emptyset \ne S \subseteq \{0, \dots, k - 1\}} A_S\right) \ge 2^{-k}\!\left(1 - (2^k - 1)\left(\frac{2^{2k - 1} - 2^k}{2^m}\right)^{2^{-(k - 1)}}\right).$$
   By (1), $2^m > (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}$, so $(2^k - 1) \big((2^{2k - 1} - 2^k)/2^m\big)^{2^{-(k - 1)}} < 1$. Hence $\operatorname{unsat}(\rho) > 0$, i.e., $\operatorname{unsat}(\rho) \ge 1$. Thus $F_k$ is unsatisfiable.
3. Lemma 4.8(3) gives $m < \min(2k \cdot 2^k, 3(k+2)2^{k-1})$, so $|F_k| = 2^{2m} < \min(2^{4k \cdot 2^k}, 2^{3(k+2)2^k})$.
4. *Deterministic complexity:* Computing the integer threshold $B_k := (2^{2k - 1} - 2^k)(2^k - 1)^{2^{k - 1}}$ once via $k - 1$ squarings of $2^k - 1$ and one multiplication (all operands $< 2^m$, hence at most $m$ bits) takes $O(k m^2)$ bit ops; finding $t_0, r, t, m$ by comparing $2 \cdot 3^{t'}$ against $k r$ and the bit-length of $B_k$ takes $O(k)$ additional steps. Elements of $\mathbb{F}_q = \mathbb{F}_2[\theta]/(P_t(\theta))$ are represented as $m$-bit vectors; addition is $O(m)$ bit ops, and multiplication modulo the trinomial $P_t(X) = X^m + X^{m/2} + 1$ takes $O(m^2)$ bit ops. Precomputing $\eta = \theta^{3^{t - t_0}}$ ($O(m^2 \log m)$ bit ops), $\gamma_i, \alpha_i, c_i$ ($O(k m^2)$ bit ops), and the linear trace vector $(\operatorname{Tr}(\theta^d))_{0 \le d < m}$ ($O(m^4)$ bit ops) takes $O(m^4)$ deterministic bit ops once. Thereafter, $\operatorname{Tr}(u)$ takes $O(m)$ bit ops, computing $z^{2^k - 1} = \prod_{e = 0}^{k - 1} z^{2^e}$ takes $k - 1$ squarings and $k - 1$ multiplications ($O(k m^2)$ bit ops), and generating all $k$ literals of $C_{a, b}$ takes $O(k^2 m^2)$ deterministic bit ops. Since $k < m = \frac{1}{2} \log_2 |F_k|$, each clause is generated in $O((\log |F_k|)^4)$ bit ops and all $q^2$ clauses in $O(m^4 + |F_k| \cdot k^2 m^2) = O(|F_k| \cdot (\log |F_k|)^4)$ deterministic bit ops. $\blacksquare$

**Proof of Theorem 2.**
Strict linearity and exact width follow from Lemma 4.2, and $|F_{k, \delta}| = 2^{2m} < 2^{3(k + L + 2)2^k}$ follows from Lemma 4.8(4). By (2) and Lemma 4.7, for every nonempty $S \subseteq \{0, \dots, k - 1\}$,
$$|A_S| \le \left(\frac{2^{2k - 1} - 2^k}{2^m}\right)^{2^{-(k - 1)}} \le \frac{\delta}{2^k - 1},$$
so $\sum_{\emptyset \ne S} |A_S| \le \delta$. By Lemma 4.3, for every assignment $\rho : V_{k, m} \to \{0, 1\}$,
$$\frac{\operatorname{unsat}(\rho)}{|F_{k, \delta}|} = 2^{-k}\!\left(1 + \sum_{\emptyset \ne S} A_S\right) \ge (1 - \delta) 2^{-k}.$$
When $\delta = p_1 / p_2$ is rational, checking the pure integer inequality $p_1^{2^{k-1}} \cdot 2^m \ge (2^{2k-1}-2^k)(p_2(2^k-1))^{2^{k-1}}$ takes $\operatorname{poly}(m + \log p_2)$ deterministic bit ops, and outputting all $q^2$ clauses takes $O(|F_{k, \delta}| \cdot \operatorname{poly}(\log |F_{k, \delta}| + \log p_2))$ deterministic bit ops. $\blacksquare$

---

## 5. Exact Computational Verification Summary (`verify.py`)

The pure-stdlib exact verifier `targets/scheder-0708.2336-explicit-linear-kcnf/verify.py` (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero randomness; verified via `.venv/bin/python -B -W error -u`) executes six non-tautological suites:

1. **Suite 1 (Serret Irreducible Tower & $K$-Linear Independence — Lemma 4.1):** Exact verification of $2^{2 \cdot 3^t} = 1 + 3^{t+1} u_t$ ($3 \nmid u_t$) and $\operatorname{ord}_{3^{t+1}}(2) = 2 \cdot 3^t$ for $t = 0 \dots 8$; exact Rabin irreducibility of $P_t(X)$ over $\mathbb{F}_2$ for $t = 0, 1, 2, 3$ ($m = 2, 6, 18, 54$); exact verification of $P_{t_0}(\eta) = 0$, pairwise distinctness of $\zeta_0, \dots, \zeta_{2k-1} \in K$, and exact $\mathbb{F}_2$-matrix rank verification of $K$-linear independence of $\{1, \theta, \dots, \theta^{k-1}\}$ in the actual $F_k$ fields for $k = 2, 3, 4, 5$.
2. **Suite 2 (Full End-to-End $F_2$ Construction, Strict Linearity, Exact UNSAT Witness, & Fourier/Partial-Sat Verification — Lemmas 4.2–4.4 & Theorems 1–2):** Generates all $4096$ clauses of $F_2$ ($k = 2, m = 6, q = 64, n = 128$), exhaustively verifies exact width $2$, strict linearity ($|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ across all $\binom{4096}{2}$ pairs via exact pair-index uniqueness), and **proves UNSAT directly via Tarjan SCC + explicit checked implication cycle** $v \leadsto \bar{v} \leadsto v$ using only clauses of $F_2$. Independently verifies exact Fourier identity (Lemma 4.3), Cauchy–Schwarz/Weyl inequality (Lemma 4.4), and Theorem 2's partial-satisfaction lower bound $\operatorname{unsat}(\rho) \ge 256 = (1 - 3/4) 2^{-2} \cdot 4096$ across $32$ diverse deterministic assignments; also verifies strict linearity of $k$-partite transversal designs for $k = 3, 4, 5$.
3. **Suite 3 (Characteristic-$2$ Moore Finite-Difference Identity — Lemma 4.5):** Exact verification of $\sum_\omega (Z + \sum \omega_j Y_j)^{2^k - 1} = K_0(Y) + \sum_{\nu=0}^{k-1} Z^{2^\nu} c_\nu(Y)$ using exact $\mathbb{F}_{2^m}$ Gaussian-elimination determinants for $k = 2, 3, 4, 5$, plus verification of $c_0 = M_0^2$ and strict degree dominance $d_0 > d_\nu$ ($1 \le \nu \le k - 1$) for $k = 2 \dots 30$.
4. **Suite 4 (Trace-Adjoint, Non-Vanishing $C_S \ne 0$, & Exhaustive Schwartz–Zippel Zero Counts — Lemmas 4.6–4.7):** Exhaustive verification over ALL $2^k - 1$ nonempty subsets $S$ and ALL $\mathbf{z} \in \mathbb{F}_q^{k - 1}$ for $k = 2$ on $\mathbb{F}_{2^6}$ ($3 \times 64$ evaluations) and $k = 3$ on $\mathbb{F}_{2^9}$ ($7 \times 512^2 = 1{,}835{,}008$ evaluations), confirming $\Phi_S^{2^{k-1}} = \Psi_S^*$, exact exponential-sum cancellation $\sum_a (-1)^{G(a)} = 0 \iff \Phi_S(\mathbf{z}) \ne 0$, and exact zero counts $\le D_k q^{k - 2}$. Also checks $C_S \ne 0$ for all $2^k - 1$ subsets $S$ in the actual Serret tower fields $F_k$ for $k = 2, 3, 4, 5$ ($3 + 7 + 15 + 31 = 56$ subsets) and checks $\Phi_S^{2^{k-1}} = \Psi_S^*$ on explicit $\mathbf{z}$ in $\mathbb{F}_{2^{18}}$ ($k = 3$) and $\mathbb{F}_{2^{54}}$ ($k = 4$).
5. **Suite 5 (Exact Parameter Thresholds & Serret Factor-of-3 Bounds — Lemma 4.8 & Theorems 1–2):** Pure-integer verification of $2^{\lfloor 2^{k-1}/3 \rfloor} \ge 2k$, $k r \le M(k)$, $m < \min(2k \cdot 2^k, 3(k+2)2^{k-1})$ for all $k = 2 \dots 60$, exact big-integer check of (1) for $k = 2 \dots 14$, exact pure-integer check of Theorem 2 inequality (2) and $m < 3(k + L + 2)2^{k-1}$ for all $k = 2 \dots 12$ and rational $\delta \in \{3/4, 1/2, 1/3, 1/4, 1/8, 1/10, 1/100, 1/1000\}$, and comparison $|F_4| = 2^{108} \ll 2^{2059} = t(4)$.
6. **Suite 6 (AST Purity Audit):** Confirms `verify.py` uses pure stdlib only, zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, and zero `random`.

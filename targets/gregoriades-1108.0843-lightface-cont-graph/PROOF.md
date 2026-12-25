# Exact Answer to Question 2 of Gregoriades (LMCS 2011)

Reference: Vassilios Gregoriades, *"The descriptive set-theoretic complexity of the set of points of continuity of a multi-valued function"*, *Logical Methods in Computer Science* **7(4:2)**, pp. 1–22 (2011), `arXiv:1108.0843`, `doi:10.2168/LMCS-7(4:2)2011`, p. 21.

## Conventions (Moschovakis, *Descriptive Set Theory*, 1980, Ch. 3E)

Let $\omega = \{0, 1, 2, \dots\}$. Following Remark 3.5 of Gregoriades (2011) and Moschovakis (1980, Ch. 3E), we use the lightface (effective) Borel hierarchy on recursive Polish spaces ($\omega^k$, $\mathbb{R}$, $\mathbb{R}^2$, and their finite products), with $\mathbb{R}$ presented by the rational enumeration $\mathbb{Q}$ and basic open balls $N(\mathbb{R}, s) = (c_s - r_s, c_s + r_s)$ with $c_s \in \mathbb{Q}$, $r_s \in \mathbb{Q}_{>0}$:
- $\Sigma^0_1(X)$: semirecursive (effectively open) sets, i.e., recursive unions of basic open sets.
- $\Pi^0_1(X)$: complements of $\Sigma^0_1(X)$ (effectively closed sets).
- $\Sigma^0_{n+1}(X)$: sets of the form $\{x \in X : \exists k \in \omega\; Q(x, k)\}$ with $Q \in \Pi^0_n(X \times \omega)$.
- $\Pi^0_{n+1}(X)$: complements of $\Sigma^0_{n+1}(X)$.
- $\Delta^0_n(X) := \Sigma^0_n(X) \cap \Pi^0_n(X)$.
- By convention, $\Pi^0_0(\omega^k) := \Delta^0_1(\omega^k)$ (the recursive subsets of $\omega^k$).

We use the standard closure properties (Moschovakis 1980, 3E): for every $n \ge 1$, $\Sigma^0_n$ and $\Pi^0_n$ are closed under finite unions, finite intersections, and preimages under recursive functions; $\Sigma^0_n \cup \Pi^0_n \subseteq \Delta^0_{n+1}$; $\Sigma^0_n$ is closed under existential quantification $\exists k \in \omega$; and $\Pi^0_n$ is closed under universal quantification $\forall k \in \omega$. Moreover, $\Delta^0_n$ is closed under complements, finite unions, finite intersections, and recursive preimages.

## Theorem

For every integer $n \ge 1$, the following are equivalent:
1. There exists a total function $f : \mathbb{R} \to \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ such that $\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$ and $\operatorname{Cont}(f) \notin \Delta^0_n(\mathbb{R})$ (where $\operatorname{Cont}(f)$ is the set of points of continuity of $f$).
2. $n \ge 2$.

In fact, for every $n \ge 2$, the witness $f$ can be taken $\{0, 1\}$-valued (since $1 = \frac{1}{0+1}$), and satisfies $\operatorname{Cont}(f) \in \Pi^0_n(\mathbb{R}) \setminus \Sigma^0_n(\mathbb{R})$ (hence $\operatorname{Cont}(f) \notin \Delta^0_n(\mathbb{R})$).

## Proof

### Part 1: Impossibility for $n = 1$

Suppose $f : \mathbb{R} \to [0, 1]$ is total and $\operatorname{graph}(f) \in \Delta^0_1(\mathbb{R}^2)$. In particular, $\operatorname{graph}(f) \in \Pi^0_1(\mathbb{R}^2)$, so $\operatorname{graph}(f)$ is closed in $\mathbb{R}^2$.

We show $f$ is continuous at every $x \in \mathbb{R}$. Let $(x_j)_{j \in \omega}$ be any sequence in $\mathbb{R}$ with $x_j \to x$. Assume for contradiction that $f(x_j) \not\to f(x)$. Then there exist $\varepsilon > 0$ and a subsequence $(x_{j_i})_{i \in \omega}$ such that $|f(x_{j_i}) - f(x)| \ge \varepsilon$ for all $i$. Since $f(x_{j_i}) \in [0, 1]$ and $[0, 1]$ is compact, there is a further subsequence $(x_{j_{i_\ell}})_{\ell \in \omega}$ such that $f(x_{j_{i_\ell}}) \to y$ for some $y \in [0, 1]$. Then $|y - f(x)| \ge \varepsilon$, so $y \ne f(x)$. On the other hand, $(x_{j_{i_\ell}}, f(x_{j_{i_\ell}})) \in \operatorname{graph}(f)$ converges to $(x, y)$ in $\mathbb{R}^2$. Since $\operatorname{graph}(f)$ is closed, $(x, y) \in \operatorname{graph}(f)$, i.e., $y = f(x)$, a contradiction.

Hence $\operatorname{Cont}(f) = \mathbb{R} \in \Delta^0_1(\mathbb{R})$. Therefore (1) fails for $n = 1$. $\square$

### Part 2: Construction for every $n \ge 2$

Fix any integer $n \ge 2$. By the Arithmetical Hierarchy Theorem (e.g., Moschovakis 1980, Theorem 1G.1), there exists a set $A \subseteq \omega$ with $A \in \Sigma^0_n(\omega) \setminus \Pi^0_n(\omega)$. (Concretely, for $n = 2$ one may take $A = \mathrm{FIN} = \{e \in \omega : \exists k \in \omega\; \forall y \ge k\; \forall t \in \omega\; \neg\mathrm{Halt}(e, y, t)\}$, where $\mathrm{Halt}$ is the primitive recursive bounded halting predicate.)

By definition of $\Sigma^0_n(\omega)$, there exists a relation $R \in \Pi^0_{n-1}(\omega^2)$ such that
$$
e \in A \iff \exists k \in \omega\; R(e, k).
$$
Since $\neg R \in \Sigma^0_{n-1}(\omega^2)$, there exists a relation $Q \in \Pi^0_{n-2}(\omega^3)$ such that
$$
\neg R(e, k) \iff \exists m \in \omega\; Q(e, k, m).
$$
(For $n = 2$, $Q \in \Pi^0_0(\omega^3) = \Delta^0_1(\omega^3)$ is recursive, hence in $\Pi^0_1(\omega^3)$. For $n \ge 3$, $n - 2 \ge 1$ and $\Pi^0_{n-2} \subseteq \Pi^0_{n-1}$.) Thus, in **every** case $n \ge 2$, we have $Q \in \Pi^0_{n-1}(\omega^3)$.

Fix the Cantor pairing bijection $\langle k, s \rangle := \frac{(k+s)(k+s+1)}{2} + s$ from $\omega^2$ onto $\omega$, and define the rational points
$$
x_{e, k, s} := e + \frac{1}{\langle k, s \rangle + 2} \in \Big(e,\; e + \tfrac{1}{2}\Big] \cap \mathbb{Q} \qquad (e, k, s \in \omega).
$$
Note that $(e, k, s) \mapsto x_{e, k, s}$ is injective: $e$ is uniquely determined by $e < x_{e, k, s} \le e + \frac{1}{2}$, and $\langle k, s \rangle + 2 = (x_{e, k, s} - e)^{-1}$ uniquely determines $(k, s)$ since $\langle \cdot, \cdot \rangle$ is a bijection.

Set
$$
X := \{x_{e, k, s} \mid e, k, s \in \omega\}, \qquad T := \{x_{e, k, s} \mid e, k, s \in \omega,\; R(e, k)\},
$$
and define $f : \mathbb{R} \to \{0, 1\} \subseteq \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ by
$$
f(x) := \begin{cases} 1 & \text{if } x \in T, \\ 0 & \text{if } x \notin T. \end{cases}
$$

#### Basic $\Pi^0_1$ building blocks

1. **Equality to a computable rational sequence:** For any recursive sequence $(q_u)_{u \in \omega}$ in $\mathbb{Q}$, the relation $E_q := \{(x, u) \in \mathbb{R} \times \omega : x = q_u\}$ belongs to $\Pi^0_1(\mathbb{R} \times \omega)$. Indeed, its complement is
   $$
   x \ne q_u \iff \exists a, b \in \mathbb{Q}:\; \big(x \in (a, b) \land (b < q_u \lor a > q_u)\big),
   $$
   which is a recursive union of basic open sets in $\mathbb{R} \times \omega$, hence in $\Sigma^0_1(\mathbb{R} \times \omega)$. In particular, $\{(x, e) : x = e\} \in \Pi^0_1(\mathbb{R} \times \omega)$, $\{(x, e, k, s) : x = x_{e, k, s}\} \in \Pi^0_1(\mathbb{R} \times \omega^3)$, and $\{y = 0\}, \{y = 1\} \in \Pi^0_1(\mathbb{R})$.
2. **Rational distance lower bound:** The relation $\{(x, q, e, k, s) \in \mathbb{R} \times \omega^4 : |x - x_{e, k, s}| \ge \frac{1}{q+1}\}$ belongs to $\Pi^0_1(\mathbb{R} \times \omega^4)$, because its complement is $\{(x, q, e, k, s) : x \in (x_{e, k, s} - \frac{1}{q+1},\; x_{e, k, s} + \frac{1}{q+1})\}$, a recursive basic open set uniformly in $(q, e, k, s)$, hence in $\Sigma^0_1(\mathbb{R} \times \omega^4)$.

#### Step 1: $T \in \Delta^0_n(\mathbb{R})$ and $\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$

**$T \in \Sigma^0_n(\mathbb{R})$:** By definition,
$$
x \in T \iff \exists e, k, s \in \omega:\; \big(R(e, k) \land x = x_{e, k, s}\big).
$$
Since $R \in \Pi^0_{n-1}(\omega^2)$ and $\{(x, e, k, s) : x = x_{e, k, s}\} \in \Pi^0_1(\mathbb{R} \times \omega^3) \subseteq \Pi^0_{n-1}(\mathbb{R} \times \omega^3)$ (as $n - 1 \ge 1$), the conjunction belongs to $\Pi^0_{n-1}(\mathbb{R} \times \omega^3)$. Contracting $(e, k, s)$ into a single $\omega$-variable via a recursive bijection $\omega^3 \to \omega$ yields $T \in \Sigma^0_n(\mathbb{R})$.

**$\mathbb{R} \setminus X \in \Sigma^0_2(\mathbb{R})$:** We claim that for every $x \in \mathbb{R}$,
$$
x \notin X \iff \big(\exists e \in \omega:\; x = e\big) \;\lor\; \Big(\exists q \in \omega\; \forall e, k, s \in \omega:\; |x - x_{e, k, s}| \ge \tfrac{1}{q+1}\Big).
$$
- ($\Leftarrow$): If $x = e \in \omega$, then $x \notin X$ because every $x_{e', k, s}$ lies in the open-closed interval $(e', e' + \frac{1}{2}]$ and is therefore not an integer. If $|x - x_{e, k, s}| \ge \frac{1}{q+1} > 0$ for all $e, k, s \in \omega$, then $x \ne x_{e, k, s}$ for all $e, k, s \in \omega$, so $x \notin X$.
- ($\Rightarrow$): Suppose $x \notin X$. If $x \in \omega$, the first disjunct holds. Otherwise $x \notin \omega$, so $\delta_1 := \inf_{e \in \omega} |x - e| > 0$ (as $\omega$ is a closed subset of $\mathbb{R}$). Consider the subset
  $$
  F_x := \Big\{(e, k, s) \in \omega^3 : |x - x_{e, k, s}| < \tfrac{\delta_1}{2}\Big\}.
  $$
  For any $(e, k, s) \in F_x$, the triangle inequality gives
  $$
  \frac{1}{\langle k, s \rangle + 2} = |x_{e, k, s} - e| \ge |x - e| - |x - x_{e, k, s}| > \delta_1 - \frac{\delta_1}{2} = \frac{\delta_1}{2},
  $$
  so $\langle k, s \rangle + 2 < 2/\delta_1$ (leaving only finitely many $(k, s) \in \omega^2$), and $e < x_{e, k, s} < x + \frac{\delta_1}{2}$ (leaving only finitely many $e \in \omega$). Thus $F_x$ is finite. Since $x \notin X$, we have $|x - x_{e, k, s}| > 0$ for every $(e, k, s) \in F_x$. Let
  $$
  \delta_2 := \min\Big(\{\tfrac{\delta_1}{2}\} \cup \{|x - x_{e, k, s}| : (e, k, s) \in F_x\}\Big) > 0,
  $$
  and choose $q \in \omega$ with $\frac{1}{q+1} \le \delta_2$. Then $|x - x_{e, k, s}| \ge \delta_2 \ge \frac{1}{q+1}$ for all $(e, k, s) \in \omega^3$ (directly for $(e, k, s) \in F_x$, and via $|x - x_{e, k, s}| \ge \frac{\delta_1}{2} \ge \delta_2$ for $(e, k, s) \notin F_x$).

Now both disjuncts are in $\Sigma^0_2(\mathbb{R})$:
- $\{(x, e) : x = e\} \in \Pi^0_1(\mathbb{R} \times \omega)$, so $\exists e \in \omega\,(x = e) \in \Sigma^0_2(\mathbb{R})$.
- $\{(x, q, e, k, s) : |x - x_{e, k, s}| \ge \frac{1}{q+1}\} \in \Pi^0_1(\mathbb{R} \times \omega^4)$; closing under $\forall e, k, s \in \omega$ (by contracting $\omega^3 \to \omega$) keeps it in $\Pi^0_1(\mathbb{R} \times \omega)$, and applying $\exists q \in \omega$ puts it in $\Sigma^0_2(\mathbb{R})$.

Hence $\mathbb{R} \setminus X \in \Sigma^0_2(\mathbb{R}) \subseteq \Sigma^0_n(\mathbb{R})$.

**$\mathbb{R} \setminus T \in \Sigma^0_n(\mathbb{R})$:** By injectivity of $(e, k, s) \mapsto x_{e, k, s}$,
$$
x \notin T \iff (x \notin X) \;\lor\; \big(\exists e, k, s \in \omega:\; \neg R(e, k) \land x = x_{e, k, s}\big).
$$
Substituting $\neg R(e, k) \iff \exists m \in \omega\; Q(e, k, m)$, the second disjunct is
$$
\exists e, k, s, m \in \omega:\; \big(Q(e, k, m) \land x = x_{e, k, s}\big).
$$
Since $Q \in \Pi^0_{n-1}(\omega^3)$ and $\{(x, e, k, s) : x = x_{e, k, s}\} \in \Pi^0_1(\mathbb{R} \times \omega^3) \subseteq \Pi^0_{n-1}(\mathbb{R} \times \omega^3)$, the conjunction belongs to $\Pi^0_{n-1}(\mathbb{R} \times \omega^4)$. Contracting $\omega^4 \to \omega$ puts the second disjunct in $\Sigma^0_n(\mathbb{R})$. Since $\mathbb{R} \setminus X \in \Sigma^0_n(\mathbb{R})$ as well, we obtain $\mathbb{R} \setminus T \in \Sigma^0_n(\mathbb{R})$, i.e., $T \in \Pi^0_n(\mathbb{R})$.

Therefore $T \in \Sigma^0_n(\mathbb{R}) \cap \Pi^0_n(\mathbb{R}) = \Delta^0_n(\mathbb{R})$.

**$\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$:** Because $f = \mathbf{1}_T$,
$$
\operatorname{graph}(f) = \big(T \times \{1\}\big) \cup \big((\mathbb{R} \setminus T) \times \{0\}\big).
$$
Since $T, \mathbb{R} \setminus T \in \Delta^0_n(\mathbb{R})$ and $\{0\}, \{1\} \in \Pi^0_1(\mathbb{R}) \subseteq \Delta^0_n(\mathbb{R})$ (as $n \ge 2$), both Cartesian products lie in $\Delta^0_n(\mathbb{R}^2)$ (each being the intersection of two recursive preimages from $\Delta^0_n(\mathbb{R})$), and their union lies in $\Delta^0_n(\mathbb{R}^2)$.

#### Step 2: $\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A) \in \Pi^0_n(\mathbb{R}) \setminus \Sigma^0_n(\mathbb{R})$

We determine the exact continuity set of $f$ at every $x \in \mathbb{R}$:
- **Case 1: $x \in T$.** Write $x = x_{e, k, s}$. Note $x \notin \omega$, so as in Step 1 (with $x$ excluded from the finite set $F_x$), there exists $\delta > 0$ such that $|x - x'| \ge \delta$ for all $x' \in X \setminus \{x\}$. Thus for every $y \in (x - \delta, x + \delta) \setminus \{x\}$, we have $y \notin X \supseteq T$, so $f(y) = 0$ whereas $f(x) = 1$. Hence $x \notin \operatorname{Cont}(f)$.
- **Case 2: $x \in A \subseteq \omega$.** Write $x = e \in A$. Then there exists $k_0 \in \omega$ such that $R(e, k_0)$ holds. For every $s \in \omega$, we have $x_{e, k_0, s} \in T$ (so $f(x_{e, k_0, s}) = 1$), whereas $e \notin X \supseteq T$ (so $f(e) = 0$). Since $\langle k_0, s \rangle \to \infty$ as $s \to \infty$, we have $x_{e, k_0, s} = e + \frac{1}{\langle k_0, s \rangle + 2} \to e$. Hence $x \notin \operatorname{Cont}(f)$.
- **Case 3: $x \in \omega \setminus A$.** Write $x = e \notin A$. Then $\neg R(e, k)$ for all $k \in \omega$, so no point $x_{e, k, s}$ belongs to $T$. For any $e' \in \omega$ with $e' < e$, we have $x_{e', k, s} \le e' + \frac{1}{2} \le e - \frac{1}{2}$; for any $e' > e$, we have $x_{e', k, s} > e' \ge e + 1$. Thus $(e - \frac{1}{2}, e + \frac{1}{2}) \cap T = \emptyset$, so $f \equiv 0$ on $(e - \frac{1}{2}, e + \frac{1}{2})$. Hence $x \in \operatorname{Cont}(f)$.
- **Case 4: $x \notin \omega \cup T$.** If $x \notin X$, Step 1 gives $\delta > 0$ with $(x - \delta, x + \delta) \cap X = \emptyset$; if $x \in X \setminus T$, Case 1's isolation argument gives $\delta > 0$ with $(x - \delta, x + \delta) \cap (X \setminus \{x\}) = \emptyset$. In either subcase, $(x - \delta, x + \delta) \cap T = \emptyset$, so $f \equiv 0$ on $(x - \delta, x + \delta)$. Hence $x \in \operatorname{Cont}(f)$.

Combining all four cases,
$$
\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A).
$$
(Here $A$ is viewed as a subset of $\omega \subset \mathbb{R}$.)

Finally, consider the recursive inclusion $\iota : \omega \to \mathbb{R}$, $\iota(e) = e$ (for any basic open ball $N(\mathbb{R}, s) = (c_s - r_s, c_s + r_s)$ with rational $c_s, r_s$, the relation $|e - c_s| < r_s$ is recursive in $(e, s)$). Since $T \cap \omega = \emptyset$, we have
$$
\iota^{-1}(\operatorname{Cont}(f)) = \omega \setminus A.
$$
If $\operatorname{Cont}(f)$ belonged to $\Sigma^0_n(\mathbb{R})$, then by closure under recursive preimages $\omega \setminus A$ would belong to $\Sigma^0_n(\omega)$, so $A \in \Pi^0_n(\omega)$, contradicting $A \in \Sigma^0_n(\omega) \setminus \Pi^0_n(\omega)$. Hence $\operatorname{Cont}(f) \notin \Sigma^0_n(\mathbb{R})$, and in particular $\operatorname{Cont}(f) \notin \Delta^0_n(\mathbb{R})$.

Moreover, writing $e \in A \iff \exists k \in \omega\; R(e, k)$ gives
$$
x \in A \iff \exists e, k \in \omega:\; \big(R(e, k) \land x = e\big),
$$
whose matrix lies in $\Pi^0_{n-1}(\mathbb{R} \times \omega^2)$ (as $R \in \Pi^0_{n-1}(\omega^2)$ and $\{(x, e) : x = e\} \in \Pi^0_1(\mathbb{R} \times \omega) \subseteq \Pi^0_{n-1}(\mathbb{R} \times \omega)$ for $n \ge 2$), so $A \in \Sigma^0_n(\mathbb{R})$. Together with $T \in \Delta^0_n(\mathbb{R}) \subseteq \Sigma^0_n(\mathbb{R})$, we get $T \cup A \in \Sigma^0_n(\mathbb{R})$, so $\operatorname{Cont}(f) \in \Pi^0_n(\mathbb{R}) \setminus \Sigma^0_n(\mathbb{R})$. $\square$

## Remark

Notice there is no contradiction with the classical fact that $\operatorname{Cont}(f)$ is always a boldface $\mathbf{\Pi}^0_2$ ($G_\delta$) set: in our construction, $A \subseteq \omega$ is closed and discrete (hence boldface clopen), and $T$ is countable, so $\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A)$ is indeed boldface $G_\delta$, while remaining lightface $\Pi^0_n \setminus \Sigma^0_n$ (hence not lightface $\Delta^0_n$).

# Proof: Ordinary Inclusion and Conditional Independence Atoms Are Definable in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$

## Statement

We work in the exact framework of Durand, Hannula, Kontinen, Meier, and Virtema (*Approximation and Dependence via Multiteam Semantics*, `arXiv:1510.09040v1`, Definitions `\ref{laxmulti}` and `\ref{probsem}`):
- $\tau$ is a vocabulary and $\mathcal{A} = ((A, n), (R_i^{\mathcal{A}})_{R_i \in \tau})$ is a finite $\tau$-multistructure with positive support $A^+ := \{a \in A \mid n(a) \ge 1\} \neq \emptyset$. (Consistent with the paper's convention that zero multiplicities are purely notational and relations are defined on $A^+$, multiteams $(X, m)$ over $\mathcal{A}$ map variables into $A^+$.)
- Semantics is the paper's default **lax multiteam semantics** (Definition `\ref{laxmulti}`):
  - $\mathcal{A} \models_{(X, m)} \ell$ (for FO literal $\ell$) iff $\forall s \in X^+ : \mathcal{A} \models_s \ell$, where $X^+ = \{s \in X \mid m(s) \ge 1\}$.
  - $\mathcal{A} \models_{(X, m)} \psi \land \theta$ iff $\mathcal{A} \models_{(X, m)} \psi$ and $\mathcal{A} \models_{(X, m)} \theta$.
  - $\mathcal{A} \models_{(X, m)} \psi \lor \theta$ iff there exist submultisets $(Y, k), (Z, l) \subseteq (X, m)$ with $(X, m) \subseteq (Y, k) \uplus (Z, l)$ such that $\mathcal{A} \models_{(Y, k)} \psi$ and $\mathcal{A} \models_{(Z, l)} \theta$.
  - $\mathcal{A} \models_{(X, m)} \forall x\, \psi$ iff $\mathcal{A} \models_{(X, m)[(A, n)/x]} \psi$.
  - $\mathcal{A} \models_{(X, m)} \exists x\, \psi$ iff there exists $F : \mathrm{cset}(X, m) \to \mathcal{P}^+((A, n))$ with $\mathcal{A} \models_{(X, m)[F/x]} \psi$, where $\mathrm{cset}(X, m) = \{(s, i) \mid s \in X,\ 0 < i \le m(s)\}$.
- Probabilistic atoms (Definition `\ref{probsem}`):
  - $\mathcal{A} \models_{(X, m)} \tuple{x} \leq \tuple{y}$ iff $|(X, m)_{\tuple{x} = s(\tuple{x})}| \le |(X, m)_{\tuple{y} = s(\tuple{x})}|$ for all $s : \mathrm{Var}(\tuple{x}) \to A$.
  - $\mathcal{A} \models_{(X, m)} \tuple{y} \perp\!\!\!\perp_{\tuple{x}} \tuple{z}$ iff for all $s : \mathrm{Var}(\tuple{x}\tuple{y}\tuple{z}) \to A$,
    $$|(X, m)_{\tuple{x}\tuple{y} = s(\tuple{x}\tuple{y})}| \cdot |(X, m)_{\tuple{x}\tuple{z} = s(\tuple{x}\tuple{z})}| = |(X, m)_{\tuple{x}\tuple{y}\tuple{z} = s(\tuple{x}\tuple{y}\tuple{z})}| \cdot |(X, m)_{\tuple{x} = s(\tuple{x})}|.$$
- Ordinary atoms (via support $X^+$):
  - $\mathcal{A} \models_{(X, m)} \tuple{x} \subseteq \tuple{y}$ iff $\forall s \in X^+\, \exists s' \in X^+ : s(\tuple{x}) = s'(\tuple{y})$.
  - $\mathcal{A} \models_{(X, m)} \tuple{y} \perp_{\tuple{x}} \tuple{z}$ iff $\forall s, s' \in X^+ : s(\tuple{x}) = s'(\tuple{x}) \implies \exists s'' \in X^+ : s''(\tuple{x}\tuple{y}) = s(\tuple{x}\tuple{y}) \land s''(\tuple{x}\tuple{z}) = s'(\tuple{x}\tuple{z})$.

**Theorem.** For every finite vocabulary $\tau$ and every choice of variable tuples $\tuple{x}, \tuple{y}$ (with $|\tuple{x}| = |\tuple{y}| \ge 0$) and $\tuple{x}, \tuple{y}, \tuple{z}$ (of arbitrary lengths $\ge 0$, possibly with repeated or overlapping variables), there exist formulas $\varphi_{\mathrm{inc}}(\tuple{x}, \tuple{y})$ and $\varphi_{\mathrm{ci}}(\tuple{x}, \tuple{y}, \tuple{z})$ in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ (using no relation symbols from $\tau$) such that for every finite $\tau$-multistructure $\mathcal{A}$ and every finite multiteam $(X, m)$ over $\mathcal{A}$ containing the listed variables in its domain:
1. $\mathcal{A} \models_{(X, m)} \tuple{x} \subseteq \tuple{y} \iff \mathcal{A} \models_{(X, m)} \varphi_{\mathrm{inc}}(\tuple{x}, \tuple{y})$.
2. $\mathcal{A} \models_{(X, m)} \tuple{y} \perp_{\tuple{x}} \tuple{z} \iff \mathcal{A} \models_{(X, m)} \varphi_{\mathrm{ci}}(\tuple{x}, \tuple{y}, \tuple{z})$.

*(Note: Because multiteam semantics is compositional, substituting these formulas — with bound variables chosen fresh — for inclusion and conditional independence atoms translates all of $\mathrm{FO}(\subseteq, \perp_{\mathrm{c}}, \perp\!\!\!\perp_{\mathrm{c}}, \leq)$ into $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$.)*

---

## Shorthands Inside $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$

1. **Dependence and constancy atoms** (Proposition `\ref{dep}` of `arXiv:1510.09040v1`):
   - $\mathrm{dep}(c) :\equiv c \perp\!\!\!\perp_{\emptyset} c$, meaning $c$ is constant on $X^+$.
   - $\mathrm{dep}(\tuple{w}, d) :\equiv d \perp\!\!\!\perp_{\tuple{w}} d$, meaning $d$ is uniquely determined by $\tuple{w}$ on $X^+$.
2. **Tuple equality and disequality** (for tuples $\tuple{t} = (t_1, \dots, t_L)$ and $\tuple{w} = (w_1, \dots, w_L)$ with $L \ge 1$):
   - $(\tuple{t} = \tuple{w}) :\equiv \bigwedge_{j=1}^{L} (t_j = w_j)$.
   - $(\tuple{t} \neq \tuple{w}) :\equiv \bigvee_{j=1}^{L} (t_j \neq w_j)$.
   In lax multiteam semantics, $\mathcal{A} \models_{(Y, k)} (\tuple{t} \neq \tuple{w})$ iff $\forall s \in Y^+ : s(\tuple{t}) \neq s(\tuple{w})$ (if $s(\tuple{t}) \neq s(\tuple{w})$, assign $s$ to some disjunct $j$ where $s(t_j) \neq s(w_j)$; conversely, any assignment in disjunct $j$ satisfies $s(t_j) \neq s(w_j)$).
3. **Empty-multiteam and trivial-domain handling:**
   Notice every $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ formula holds on the empty multiteam $\emptyset$ (for FO literals vacuously; for $\leq$, $0 \le 0$; for $\perp\!\!\!\perp_{\mathrm{c}}$, $0 \cdot 0 = 0 \cdot 0$; and $\land, \lor, \forall, \exists$ all preserve $\emptyset$ since $\mathrm{cset}(\emptyset) = \emptyset$).

---

## Lemma 1 (Self-Contained Quantitative Rational Approximation of $1/\sqrt{2}$)

**Lemma 1.** For every integer $M \ge 1$, there exist integers $p, q, f, \mathrm{rem}$ such that:
1. $1 \le p \le q - 1$,
2. $7M < q^2 \le 256M$,
3. $1 \le |2p^2 - q^2| \le 2$,
4. $q^2 = f M + \mathrm{rem}$ with $0 \le \mathrm{rem} < M$, $7 \le f \le 256$, and if $\mathrm{rem} \ge 1$ then $f + 1 \le 256$.

*Proof.* Set $N := 16 \lfloor \sqrt{M} \rfloor$. Since $M \ge 1$, we have $\lfloor \sqrt{M} \rfloor \ge 1$, so $N \ge 16$, and $N \le 16\sqrt{M}$, so $N^2 \le 256 M$. Also $\lfloor \sqrt{M} \rfloor \ge \sqrt{M}/2$ for all $M \ge 1$: for $M \in \{1, 2, 3\}$ we have $\lfloor \sqrt{M} \rfloor = 1 > \sqrt{3}/2 \ge \sqrt{M}/2$, and for $M \ge 4$ we have $\lfloor \sqrt{M} \rfloor > \sqrt{M} - 1 \ge \sqrt{M}/2$. Hence $N \ge 8\sqrt{M}$ and $N^2 \ge 64 M$.

Consider the $N + 1$ fractional parts $\{j / \sqrt{2}\} = j/\sqrt{2} - \lfloor j/\sqrt{2} \rfloor \in [0, 1)$ for $j = 0, 1, \dots, N$. Partition $[0, 1)$ into the $N$ half-open intervals $[r/N, (r+1)/N)$ ($0 \le r < N$). By the pigeonhole principle, there exist $0 \le j_1 < j_2 \le N$ whose fractional parts lie in the same interval. Let
$$q := j_2 - j_1 \in \{1, \dots, N\}, \qquad p := \lfloor j_2/\sqrt{2} \rfloor - \lfloor j_1/\sqrt{2} \rfloor \in \mathbb{Z}.$$
Then
$$\left|\frac{q}{\sqrt{2}} - p\right| = \left|\{j_2/\sqrt{2}\} - \{j_1/\sqrt{2}\}\right| < \frac{1}{N} \le \frac{1}{16}.$$
- Since $q \ge 1$ and $1/\sqrt{2} > 1/16$ ($256 > 2$), $p > q/\sqrt{2} - 1/16 > 0$, so $p \ge 1$.
- Since $q \ge 1$ and $1 - 1/\sqrt{2} > 1/16$ (as $1/\sqrt{2} < 15/16 \iff 256 < 450$), $p < q/\sqrt{2} + 1/16 < q$, so $p \le q - 1$.
- Since $\sqrt{2} + 1/16 < 3/2$ (as $\sqrt{2} < 23/16 \iff 512 < 529$), we have
  $$\frac{p}{q} + \frac{1}{\sqrt{2}} < \sqrt{2} + \frac{1}{qN} \le \sqrt{2} + \frac{1}{16} < \frac{3}{2}.$$
Therefore
$$|2p^2 - q^2| = 2q^2 \left|\frac{p}{q} - \frac{1}{\sqrt{2}}\right|\left(\frac{p}{q} + \frac{1}{\sqrt{2}}\right) < 2q^2 \cdot \frac{1}{qN} \cdot \frac{3}{2} = \frac{3q}{N} \le 3.$$
Since $2p^2 - q^2$ is an integer, $|2p^2 - q^2| \le 2$. Moreover, $2p^2 - q^2 \neq 0$: if $2p^2 = q^2$ with $q \ge 1$, the exponent of $2$ in the prime factorization of $2p^2$ is odd whereas the exponent of $2$ in $q^2$ is even, a contradiction. Thus $1 \le |2p^2 - q^2| \le 2$.

Consequently $1 < 3q/N$, so $q > N/3$, giving $q^2 > N^2/9 \ge 64M/9 > 7M$, and $q^2 \le N^2 \le 256M$. Setting $f := \lfloor q^2 / M \rfloor$ and $\mathrm{rem} := q^2 - fM$ yields $0 \le \mathrm{rem} < M$ and $7 \le f \le 256$; if $\mathrm{rem} \ge 1$, then $fM < q^2 \le 256M$ so $f \le 255$ and $f + 1 \le 256$. $\square$

---

## Lemma 2 (Replication Using 8 Existential Quantifiers)

**Lemma 2.** Given distinct constants $\gamma_0, \gamma_1 \in A^+$ (so $n(\gamma_0) \ge 1$ and $n(\gamma_1) \ge 1$), for any multiteam $(Y, k)$ and any assignment of integers $r(s, i) \in \{1, \dots, 256\}$ to each $(s, i) \in \mathrm{cset}(Y, k)$, there exist existential witness functions for $\exists z_1 \cdots \exists z_8$ such that each copy $(s, i) \in \mathrm{cset}(Y, k)$ generates **exactly** $r(s, i)$ copies extending $s$ (each with multiplicity $1$, so total multiplicity contributed by $(s, i)$ is $r(s, i)$).

*Proof.* For $t \ge 0$ existential quantifiers $\exists z_1 \cdots \exists z_t$, we prove by induction on $t$ that each copy can be expanded to any integer $r \in \{1, \dots, 2^t\}$.
- Base case $t = 0$: $r = 1$, no quantifier needed.
- Inductive step $t \ge 1$: Given $r \in \{1, \dots, 2^t\}$,
  - if $r = 1$, map the copy to $\{(\gamma_0, 1)\} \in \mathcal{P}^+((A, n))$ and inductively expand that single copy to $1$;
  - if $r \ge 2$, write $r = r_1 + r_2$ with $r_1 = \lfloor r/2 \rfloor$ and $r_2 = \lceil r/2 \rceil$ (both in $\{1, \dots, 2^{t-1}\}$), map the copy to $\{(\gamma_0, 1), (\gamma_1, 1)\} \in \mathcal{P}^+((A, n))$ (valid since $\gamma_0 \neq \gamma_1$ and $n(\gamma_0), n(\gamma_1) \ge 1$), and inductively expand the $\gamma_0$-copy to $r_1$ and the $\gamma_1$-copy to $r_2$.
Taking $t = 8$ gives $2^8 = 256$. $\square$

---

## Lemma 3 (The Conditional Positivity Formula $\theta_{\tuple{w}, \tuple{t}}$)

Let $\tuple{w} = (w_1, \dots, w_L)$ and $\tuple{t} = (t_1, \dots, t_L)$ be variable tuples of equal length $L \ge 1$, with $w_1, \dots, w_L$ pairwise distinct and disjoint from $\mathrm{Var}(\tuple{t})$. Let $c_0, c_1$ be distinct fresh variables, and let
$$z_1, \dots, z_8,\ u_1,\ u_2,\ v,\ v',\ g,\ b,\ b',\ b_{\mathrm{sub}},\ b'_{\mathrm{sup}}$$
be $17$ pairwise distinct fresh variables (disjoint from $\mathrm{Var}(\tuple{w}\tuple{t}) \cup \{c_0, c_1\}$). Define:
$$\theta(\tuple{w}, \tuple{t}, c_0, c_1) :\equiv \exists z_1 \cdots \exists z_8\, \exists u_1\, \exists u_2\, \exists v\, \exists v'\, \exists g\, \exists b\, \exists b'\, \exists b_{\mathrm{sub}}\, \exists b'_{\mathrm{sup}}\; \chi,$$
where $\chi$ is the conjunction of the following $12$ formulas in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$:
1. $(u_1 = c_0 \lor u_1 = c_1) \land (u_2 = c_0 \lor u_2 = c_1)$
2. $(v = c_0 \lor v = c_1) \land (v' = c_0 \lor v' = c_1) \land v \neq v'$
3. $\tuple{w} u_1 \leq \tuple{w} u_2$
4. $u_1 \perp\!\!\!\perp_{\tuple{w}} u_2$
5. $\tuple{w} v \leq \tuple{w} v'$
6. $(u_1 = c_1 \land u_2 = c_1 \land g = c_1) \lor (u_1 = c_0 \land g = c_0) \lor (u_2 = c_0 \land g = c_0)$
7. $(v = c_1 \land b = c_1) \lor (\tuple{t} = \tuple{w} \land b = c_1) \lor (v = c_0 \land \tuple{t} \neq \tuple{w} \land b = c_0)$
8. $(v = c_1 \land \tuple{t} \neq \tuple{w} \land b' = c_1) \lor (v = c_0 \land b' = c_0) \lor (\tuple{t} = \tuple{w} \land b' = c_0)$
9. $\bigl((b = c_0 \land b_{\mathrm{sub}} = c_0) \lor b = c_1\bigr) \land (b_{\mathrm{sub}} = c_0 \lor b_{\mathrm{sub}} = c_1)$
10. $\bigl((b' = c_1 \land b'_{\mathrm{sup}} = c_1) \lor b' = c_0\bigr) \land (b'_{\mathrm{sup}} = c_0 \lor b'_{\mathrm{sup}} = c_1)$
11. $\tuple{w} g \leq \tuple{w} b_{\mathrm{sub}}$
12. $\tuple{w} b'_{\mathrm{sup}} \leq \tuple{w} g$

**Lemma 3.** Let $(Z, l)$ be a finite multiteam over $\mathcal{A}$ such that $c_0 \equiv \gamma_0$ and $c_1 \equiv \gamma_1$ on $Z^+$ with $\gamma_0 \neq \gamma_1$, and suppose there exists an integer $M \ge 1$ such that for every tuple $\tuple{a} \in (A^+)^L$ with $(Z, l)_{\tuple{w} = \tuple{a}} \neq \emptyset$, the slice $(Z, l)_{\tuple{w} = \tuple{a}}$ has size $M \cdot n_{\tuple{a}}$ for some integer $n_{\tuple{a}} \ge 1$. Then:
- **(Soundness)** If $\mathcal{A} \models_{(Z, l)} \theta(\tuple{w}, \tuple{t}, c_0, c_1)$, then for every $\tuple{a} \in (A^+)^L$ with $(Z, l)_{\tuple{w} = \tuple{a}} \neq \emptyset$, there exists $s \in Z^+$ with $s(\tuple{w}) = \tuple{a}$ and $s(\tuple{t}) = \tuple{a}$.
- **(Completeness)** Conversely, if for every $\tuple{a} \in (A^+)^L$ with $(Z, l)_{\tuple{w} = \tuple{a}} \neq \emptyset$ there exists $s \in Z^+$ with $s(\tuple{w}) = \tuple{a}$, $s(\tuple{t}) = \tuple{a}$, and $|(Z, l)_{\tuple{w} = \tuple{a},\, \tuple{t} = \tuple{a}}| \ge n_{\tuple{a}}$, then $\mathcal{A} \models_{(Z, l)} \theta(\tuple{w}, \tuple{t}, c_0, c_1)$.

*Proof of Soundness.* Let $(W, \mu)$ be the multiteam obtained after the $17$ existential quantifiers such that $\mathcal{A} \models_{(W, \mu)} \chi$. Because every existential quantifier maps each copy to a nonempty submultiset and leaves $\tuple{w}, \tuple{t}, c_0, c_1$ unchanged:
- Every assignment in $W^+$ satisfies $c_0 \mapsto \gamma_0$ and $c_1 \mapsto \gamma_1$ (with $\gamma_0 \neq \gamma_1$).
- Fix any $\tuple{a} \in (A^+)^L$ with $(Z, l)_{\tuple{w} = \tuple{a}} \neq \emptyset$, and write $W_{\tuple{a}} := (W, \mu)_{\tuple{w} = \tuple{a}}$ and $Q := |W_{\tuple{a}}| \ge 1$.
- Suppose for contradiction that no $s \in Z^+$ satisfies $s(\tuple{w}) = \tuple{a} = s(\tuple{t})$. Then every assignment in $W_{\tuple{a}}^+$ satisfies $s(\tuple{t}) \neq \tuple{a} = s(\tuple{w})$.

In any lax disjunction $\alpha_1 \lor \cdots \lor \alpha_r$ satisfied by $(W, \mu)$, every assignment $s \in W^+$ lies in the support of at least one disjunct, so it satisfies at least one $\alpha_j$ as a classical property of $s$. Applying this to conjuncts (1)–(12) restricted to $W_{\tuple{a}}$ (using $\gamma_0 \neq \gamma_1$):
- By (1), every $s \in W_{\tuple{a}}^+$ has $s(u_1), s(u_2) \in \{\gamma_0, \gamma_1\}$.
- By (3), $|(W_{\tuple{a}})_{u_1 = \gamma_0}| \le |(W_{\tuple{a}})_{u_2 = \gamma_0}|$ and $|(W_{\tuple{a}})_{u_1 = \gamma_1}| \le |(W_{\tuple{a}})_{u_2 = \gamma_1}|$. Since both pairs sum to $Q$, both inequalities are equalities. Set $P := |(W_{\tuple{a}})_{u_1 = \gamma_1}| = |(W_{\tuple{a}})_{u_2 = \gamma_1}| \in \mathbb{Z}_{\ge 0}$.
- By (4) at $(\tuple{w}, u_1, u_2) = (\tuple{a}, \gamma_1, \gamma_1)$,
  $$P^2 = R \cdot Q, \qquad R := |(W_{\tuple{a}})_{u_1 = \gamma_1,\, u_2 = \gamma_1}| \in \mathbb{Z}_{\ge 0}.$$
- By (2), every $s \in W_{\tuple{a}}^+$ has $s(v), s(v') \in \{\gamma_0, \gamma_1\}$ and $s(v) \neq s(v')$, so $|(W_{\tuple{a}})_{v' = \gamma_1}| = |(W_{\tuple{a}})_{v = \gamma_0}|$ and $|(W_{\tuple{a}})_{v' = \gamma_0}| = |(W_{\tuple{a}})_{v = \gamma_1}|$. By (5), $|(W_{\tuple{a}})_{v = \gamma_1}| \le |(W_{\tuple{a}})_{v = \gamma_0}|$ and $|(W_{\tuple{a}})_{v = \gamma_0}| \le |(W_{\tuple{a}})_{v = \gamma_1}|$, so $2 |(W_{\tuple{a}})_{v = \gamma_1}| = Q$.
- By (6), every $s \in W_{\tuple{a}}^+$ with $s(u_1) = s(u_2) = \gamma_1$ cannot satisfy disjunct 2 or 3, so $s(g) = \gamma_1$; every other $s \in W_{\tuple{a}}^+$ cannot satisfy disjunct 1, so $s(g) = \gamma_0$. Hence $s(g) \in \{\gamma_0, \gamma_1\}$ and $|(W_{\tuple{a}})_{g = \gamma_1}| = R$.
- By (7), since no $s \in W_{\tuple{a}}^+$ satisfies $\tuple{t} = \tuple{w}$, disjunct 2 holds on no assignment of $W_{\tuple{a}}^+$. Thus $s(v) = \gamma_1 \implies s(b) = \gamma_1$ and $s(v) = \gamma_0 \implies s(b) = \gamma_0$. Hence $s(b) \in \{\gamma_0, \gamma_1\}$ and $|(W_{\tuple{a}})_{b = \gamma_1}| = |(W_{\tuple{a}})_{v = \gamma_1}|$.
- By (8), similarly disjunct 3 holds on no assignment of $W_{\tuple{a}}^+$, so $s(b') \in \{\gamma_0, \gamma_1\}$ and $|(W_{\tuple{a}})_{b' = \gamma_1}| = |(W_{\tuple{a}})_{v = \gamma_1}|$.
- By (9), every $s \in W_{\tuple{a}}^+$ has $s(b_{\mathrm{sub}}) \in \{\gamma_0, \gamma_1\}$, and if $s(b_{\mathrm{sub}}) = \gamma_1$ then $s(b) = \gamma_1$. Hence $|(W_{\tuple{a}})_{b_{\mathrm{sub}} = \gamma_1}| \le |(W_{\tuple{a}})_{b = \gamma_1}|$.
- By (10), every $s \in W_{\tuple{a}}^+$ has $s(b'_{\mathrm{sup}}) \in \{\gamma_0, \gamma_1\}$, and if $s(b') = \gamma_1$ then $s(b'_{\mathrm{sup}}) = \gamma_1$. Hence $|(W_{\tuple{a}})_{b' = \gamma_1}| \le |(W_{\tuple{a}})_{b'_{\mathrm{sup}} = \gamma_1}|$.
- By (11), since $g, b_{\mathrm{sub}} \in \{\gamma_0, \gamma_1\}$ on $W_{\tuple{a}}^+$, the two inequalities sum to $Q = Q$, forcing $|(W_{\tuple{a}})_{g = \gamma_1}| = |(W_{\tuple{a}})_{b_{\mathrm{sub}} = \gamma_1}|$.
- By (12), similarly $|(W_{\tuple{a}})_{b'_{\mathrm{sup}} = \gamma_1}| = |(W_{\tuple{a}})_{g = \gamma_1}|$.

Chaining these yields
$$|(W_{\tuple{a}})_{v = \gamma_1}| = |(W_{\tuple{a}})_{b' = \gamma_1}| \le |(W_{\tuple{a}})_{b'_{\mathrm{sup}} = \gamma_1}| = R = |(W_{\tuple{a}})_{b_{\mathrm{sub}} = \gamma_1}| \le |(W_{\tuple{a}})_{b = \gamma_1}| = |(W_{\tuple{a}})_{v = \gamma_1}|.$$
Hence $R = |(W_{\tuple{a}})_{v = \gamma_1}|$, so $2R = Q$. Substituting into $P^2 = R Q$ gives $2 P^2 = Q^2$ with $P \in \mathbb{Z}_{\ge 0}$ and $Q \in \mathbb{Z}_{\ge 1}$, contradicting the irrationality of $\sqrt{2}$ (odd vs. even $2$-adic valuation). Thus some $s \in Z^+$ has $s(\tuple{w}) = \tuple{a} = s(\tuple{t})$. $\square$

*Proof of Completeness.* Apply Lemma 1 to $M$ to obtain integers $p, q, f, \mathrm{rem}$ with $1 \le p \le q - 1$, $7M < q^2 \le 256M$, $1 \le |2p^2 - q^2| \le 2$, $q^2 = fM + \mathrm{rem}$, $0 \le \mathrm{rem} < M$, $7 \le f \le 256$, and $f + 1 \le 256$ whenever $\mathrm{rem} \ge 1$.
For each active slice $\tuple{a} \in S := \{\tuple{a} \in (A^+)^L \mid (Z, l)_{\tuple{w} = \tuple{a}} \neq \emptyset\}$, we construct the witness functions independently (using only singletons $\{(\gamma_0, 1)\}, \{(\gamma_1, 1)\}$ and $\{(\gamma_0, 1), (\gamma_1, 1)\}$, all in $\mathcal{P}^+((A, n))$):
1. **$\exists z_1 \cdots \exists z_8$:** Slice $(Z, l)_{\tuple{w} = \tuple{a}}$ has $M n_{\tuple{a}}$ copies. Since $q^2 n_{\tuple{a}} = f(M n_{\tuple{a}}) + \mathrm{rem} \cdot n_{\tuple{a}}$ with $0 \le \mathrm{rem} \cdot n_{\tuple{a}} < M n_{\tuple{a}}$, choose $\mathrm{rem} \cdot n_{\tuple{a}}$ copies to receive multiplier $f + 1$ and the remaining $(M - \mathrm{rem}) n_{\tuple{a}}$ copies to receive multiplier $f$. By Lemma 2, this produces a multiteam $(Z', l')$ whose $\tuple{w} = \tuple{a}$ slice has size **exactly** $n_{\tuple{a}} q^2$. Moreover, every copy receives multiplier at least $f \ge 7$, so
   $$K_{\tuple{a}} := |(Z', l')_{\tuple{w} = \tuple{a},\, \tuple{t} = \tuple{a}}| \ge f \cdot |(Z, l)_{\tuple{w} = \tuple{a},\, \tuple{t} = \tuple{a}}| \ge f n_{\tuple{a}} \ge 7 n_{\tuple{a}}.$$
2. **$\exists u_1\, \exists u_2$:** Partition the $n_{\tuple{a}} q^2$ copies of $(Z', l')_{\tuple{w} = \tuple{a}}$ into $q^2$ blocks of $n_{\tuple{a}}$ copies indexed by $(i, j) \in \{0, \dots, q-1\}^2$. On block $(i, j)$, assign $u_1 = \gamma_1$ if $i < p$ (else $\gamma_0$) and $u_2 = \gamma_1$ if $j < p$ (else $\gamma_0$). (Each is a singleton of multiplicity $1$, so counts of $\tuple{w} = \tuple{a}$ and $\tuple{w} = \tuple{a} \land \tuple{t} = \tuple{a}$ are unchanged.)
3. **$\exists v\, \exists v'$:** Map every copy to $\{(\gamma_0, 1), (\gamma_1, 1)\}$ for $v$ (doubling every copy, tagging one copy $v = \gamma_0$ and one copy $v = \gamma_1$). For $v'$, map $v = \gamma_0 \mapsto \{(\gamma_1, 1)\}$ and $v = \gamma_1 \mapsto \{(\gamma_0, 1)\}$.
   Now on the $\tuple{w} = \tuple{a}$ slice:
   - Total size: $Q_{\tuple{a}} = 2 n_{\tuple{a}} q^2$.
   - $|u_1 = \gamma_1| = |u_2 = \gamma_1| = 2 n_{\tuple{a}} p q$; $|u_1 = \gamma_0| = |u_2 = \gamma_0| = 2 n_{\tuple{a}} (q - p) q$.
   - $|u_1 = \gamma_1, u_2 = \gamma_1| = 2 n_{\tuple{a}} p^2$; $|u_1 = \gamma_1, u_2 = \gamma_0| = |u_1 = \gamma_0, u_2 = \gamma_1| = 2 n_{\tuple{a}} p(q - p)$; $|u_1 = \gamma_0, u_2 = \gamma_0| = 2 n_{\tuple{a}} (q - p)^2$.
   - $|v = \gamma_1| = |v = \gamma_0| = |v' = \gamma_1| = |v' = \gamma_0| = n_{\tuple{a}} q^2$.
   - $|v = \gamma_1, \tuple{t} = \tuple{a}| = |v = \gamma_0, \tuple{t} = \tuple{a}| = K_{\tuple{a}}$.
4. **$\exists g\, \exists b\, \exists b'$:** Assign singletons of multiplicity $1$ deterministically:
   - $g = \gamma_1$ iff $u_1 = \gamma_1 \land u_2 = \gamma_1$ (else $\gamma_0$), giving $|W_{\tuple{a}, g = \gamma_1}| = 2 n_{\tuple{a}} p^2 =: R_{\tuple{a}}$.
   - $b = \gamma_1$ iff $v = \gamma_1 \lor \tuple{t} = \tuple{w}$ (else $\gamma_0$), giving $|W_{\tuple{a}, b = \gamma_1}| = n_{\tuple{a}} q^2 + K_{\tuple{a}}$.
   - $b' = \gamma_1$ iff $v = \gamma_1 \land \tuple{t} \neq \tuple{w}$ (else $\gamma_0$), giving $|W_{\tuple{a}, b' = \gamma_1}| = n_{\tuple{a}} q^2 - K_{\tuple{a}}$.
   Because $|2p^2 - q^2| \le 2 < 7 \le K_{\tuple{a}} / n_{\tuple{a}}$, we have $|2 n_{\tuple{a}} p^2 - n_{\tuple{a}} q^2| \le K_{\tuple{a}}$, i.e.,
   $$0 \le n_{\tuple{a}} q^2 - K_{\tuple{a}} \le R_{\tuple{a}} \le n_{\tuple{a}} q^2 + K_{\tuple{a}} \le 2 n_{\tuple{a}} q^2.$$
5. **$\exists b_{\mathrm{sub}}\, \exists b'_{\mathrm{sup}}$:** Assign singletons of multiplicity $1$:
   - On slice $\tuple{w} = \tuple{a}$, pick exactly $R_{\tuple{a}}$ copies with $b = \gamma_1$ (possible since $0 \le R_{\tuple{a}} \le |W_{\tuple{a}, b = \gamma_1}|$) and set $b_{\mathrm{sub}} = \gamma_1$; set $b_{\mathrm{sub}} = \gamma_0$ on all other copies.
   - On slice $\tuple{w} = \tuple{a}$, set $b'_{\mathrm{sup}} = \gamma_1$ on all $n_{\tuple{a}} q^2 - K_{\tuple{a}}$ copies with $b' = \gamma_1$, plus exactly $R_{\tuple{a}} - (n_{\tuple{a}} q^2 - K_{\tuple{a}})$ copies with $b' = \gamma_0$ (possible since $0 \le R_{\tuple{a}} - (n_{\tuple{a}} q^2 - K_{\tuple{a}}) \le 2 n_{\tuple{a}} q^2 - (n_{\tuple{a}} q^2 - K_{\tuple{a}}) = |W_{\tuple{a}, b' = \gamma_0}|$); set $b'_{\mathrm{sup}} = \gamma_0$ on all other copies.

Verify all $12$ conjuncts on $(W, \mu)$ (using disjoint strict partitions for every $\lor$, hence valid lax disjunctions):
- (1), (2), (6), (7), (8), (9), (10): hold by construction on every copy.
- (3), (5), (11), (12): for every $\tuple{a} \in S$, both sides assign value $\gamma_1$ to the same count ($2n_{\tuple{a}}pq$, $n_{\tuple{a}}q^2$, $R_{\tuple{a}}$, $R_{\tuple{a}}$ respectively) and value $\gamma_0$ to the complementary count, and $0$ to all other elements of $A$; for $\tuple{a} \notin S$, both sides give $0 \le 0$.
- (4) ($u_1 \perp\!\!\!\perp_{\tuple{w}} u_2$): for every $\tuple{a} \in S$ and $(d_1, d_2) \in \{\gamma_0, \gamma_1\}^2$, let $p_1 = p$ if $d_1 = \gamma_1$ else $q - p$, and $p_2 = p$ if $d_2 = \gamma_1$ else $q - p$; then $(2n_{\tuple{a}} p_1 q)(2n_{\tuple{a}} p_2 q) = (2n_{\tuple{a}} p_1 p_2)(2n_{\tuple{a}} q^2)$. For any $\tuple{a} \notin S$ or $d_1$ or $d_2 \notin \{\gamma_0, \gamma_1\}$, both sides are $0$. $\square$

---

## Proof of the Theorem

### Part 1: Inclusion Atom $\tuple{x} \subseteq \tuple{y}$

Let $k := |\tuple{x}| = |\tuple{y}|$. If $k = 0$, the atom holds trivially on every multiteam and is defined by $\exists c_0\, (c_0 = c_0)$. Assume $k \ge 1$. Pick fresh pairwise distinct variables $c_0, c_1, e, d, w_1, \dots, w_k$ (and the $17$ fresh variables of $\theta$), set $\tuple{w} := (w_1, \dots, w_k)$, and define:
$$\varphi_{\mathrm{inc}}(\tuple{x}, \tuple{y}) :\equiv \exists c_0\, \exists c_1\, \Bigl(\mathrm{dep}(c_0) \land \mathrm{dep}(c_1) \land \bigl((c_0 = c_1 \land \forall e\, (e = c_0)) \lor (c_0 \neq c_1 \land \psi_{\mathrm{inc}})\bigr)\Bigr),$$
where
$$\psi_{\mathrm{inc}} :\equiv \forall w_1 \cdots \forall w_k\, \exists d\, \Bigl(\mathrm{dep}(\tuple{w}, d) \land \bigl((d = c_0 \land \tuple{x} \neq \tuple{w}) \lor (d = c_1 \land \theta(\tuple{w}, \tuple{y}, c_0, c_1))\bigr)\Bigr).$$

**Correctness.** Fix $\mathcal{A}$ and $(X, m)$.
- If $|(X, m)| = 0$, both sides hold vacuously.
- If $|A^+| = 1$ (say $A^+ = \{a_0\}$), then $\tuple{x} \subseteq \tuple{y}$ holds trivially on every multiteam over $\mathcal{A}$; choosing $c_0 = c_1 = a_0$ (with multiplicity $1$) satisfies $\mathrm{dep}(c_0) \land \mathrm{dep}(c_1) \land c_0 = c_1 \land \forall e\, (e = c_0)$ (routing the empty multiteam to the right disjunct).
- Now assume $M := |(X, m)| \ge 1$ and $|A^+| \ge 2$.
  - **($\Leftarrow$ Soundness):** Suppose $\mathcal{A} \models_{(X, m)} \varphi_{\mathrm{inc}}(\tuple{x}, \tuple{y})$. After $\exists c_0\, \exists c_1$, let $(X_1, m_1)$ be the resulting nonempty multiteam. By $\mathrm{dep}(c_0) \land \mathrm{dep}(c_1)$, $c_0 \equiv \gamma_0$ and $c_1 \equiv \gamma_1$ on $X_1^+$ for fixed $\gamma_0, \gamma_1 \in A^+$. If $\gamma_0 = \gamma_1$, the right disjunct is forced empty (violating $c_0 \neq c_1$), so the left disjunct gets all of $(X_1, m_1) \neq \emptyset$ and demands $\forall e\, (e = c_0)$, contradicting $|A^+| \ge 2$. Hence $\gamma_0 \neq \gamma_1$, forcing the left disjunct empty, so $\mathcal{A} \models_{(X_1, m_1)} \psi_{\mathrm{inc}}$.
    Let $(X_3, m_3)$ be the multiteam after $\forall w_1 \cdots \forall w_k\, \exists d$, and let $(Z_0, l_0), (Z_1, l_1)$ be the lax split satisfying the two disjuncts. For every $s \in X^+$ and every $\tuple{a} = (a_1, \dots, a_k) \in (A^+)^k$, $(X_3, m_3)$ contains at least one copy extending $s$ with $\tuple{w} = \tuple{a}$ (since every $\exists$ produces a nonempty submultiset and $n(a_j) \ge 1$), and its projection to $\mathrm{Dom}(X)$ has support exactly $X^+$.
    Now take any $s \in X^+$ and let $\tuple{a} := s(\tuple{x}) \in (A^+)^k$. By $\mathrm{dep}(\tuple{w}, d)$, $d$ takes a unique value $\delta \in A^+$ on $(X_3, m_3)_{\tuple{w} = \tuple{a}}$.
    - If $\delta = \gamma_0$, since $\gamma_0 \neq \gamma_1$, no copy with $\tuple{w} = \tuple{a}$ can enter $(Z_1, l_1)$, so all such copies enter $(Z_0, l_0)$. In particular, $(Z_0, l_0)$ contains an extension of $s$ with $\tuple{w} = \tuple{a} = s(\tuple{x})$, violating $\tuple{x} \neq \tuple{w}$.
    - Otherwise no copy with $\tuple{w} = \tuple{a}$ can enter $(Z_0, l_0)$, so all copies of $(X_3, m_3)_{\tuple{w} = \tuple{a}}$ enter $(Z_1, l_1)$ (forcing $\delta = \gamma_1$). Note $(Z_1, l_1)_{\tuple{w} = \tuple{a}} = (X_3, m_3)_{\tuple{w} = \tuple{a}} \neq \emptyset$. Although Lemma 3 is stated for slices of uniform size $M n_{\tuple{a}}$, **soundness** of Lemma 3 used only $Q = |W_{\tuple{a}}| \ge 1$ and $\gamma_0 \neq \gamma_1$ (never the exact value of $M$ or $n_{\tuple{a}}$)! Hence by Soundness of Lemma 3 applied to $(Z_1, l_1)$, there exists $s' \in Z_1^+$ with $s'(\tuple{w}) = \tuple{a} = s'(\tuple{y})$. Restricting $s'$ to $\mathrm{Dom}(X)$ yields $s'|_{\mathrm{Dom}(X)} \in X^+$ with $s'(\tuple{y}) = \tuple{a} = s(\tuple{x})$. Thus $\mathcal{A} \models_{(X, m)} \tuple{x} \subseteq \tuple{y}$.
  - **($\Rightarrow$ Completeness):** Suppose $\mathcal{A} \models_{(X, m)} \tuple{x} \subseteq \tuple{y}$. Pick distinct $\gamma_0, \gamma_1 \in A^+$ and assign singletons $c_0 = (\gamma_0, 1)$, $c_1 = (\gamma_1, 1)$ everywhere, giving $(X_1, m_1)$ with exact same size $M$ and support on $\mathrm{Dom}(X)$ as $(X, m)$. Route all of $(X_1, m_1)$ to the right disjunct ($c_0 \neq c_1 \land \psi_{\mathrm{inc}}$).
    After $\forall w_1 \cdots \forall w_k$, for each $\tuple{a} = (a_1, \dots, a_k) \in (A^+)^k$, let $n_{\tuple{a}} := \prod_{j=1}^k n(a_j) \ge 1$; the $\tuple{w} = \tuple{a}$ slice has size **exactly** $M n_{\tuple{a}}$, and for each $s \in X$, the tuple $s(\tuple{a}/\tuple{w})$ has multiplicity $m(s) \cdot n_{\tuple{a}}$.
    For $\exists d$, assign singleton $(\gamma_1, 1)$ to all copies with $\tuple{w} = \tuple{a}$ if $\tuple{a} \in \{s(\tuple{x}) \mid s \in X^+\}$, and $(\gamma_0, 1)$ otherwise. Clearly $\mathrm{dep}(\tuple{w}, d)$ holds. Partition strictly by $d = \gamma_0$ into $(Z_0, l_0)$ and $d = \gamma_1$ into $(Z_1, l_1)$.
    - On $(Z_0, l_0)$, every assignment has $d = \gamma_0$ and $\tuple{x} \neq \tuple{w}$ by choice of $d$.
    - On $(Z_1, l_1)$, every active slice $\tuple{a}$ has size $M n_{\tuple{a}}$ and satisfies $\tuple{a} = s(\tuple{x})$ for some $s \in X^+$. By $\mathcal{A} \models_{(X, m)} \tuple{x} \subseteq \tuple{y}$, there exists $s' \in X^+$ with $s'(\tuple{y}) = \tuple{a}$, so $|(Z_1, l_1)_{\tuple{w} = \tuple{a},\, \tuple{y} = \tuple{a}}| = n_{\tuple{a}} \cdot |(X, m)_{\tuple{y} = \tuple{a}}| \ge n_{\tuple{a}}$. By Completeness of Lemma 3, $\mathcal{A} \models_{(Z_1, l_1)} \theta(\tuple{w}, \tuple{y}, c_0, c_1)$. $\square$

---

### Part 2: Conditional Independence Atom $\tuple{y} \perp_{\tuple{x}} \tuple{z}$

Let $\ell_x := |\tuple{x}|$, $\ell_y := |\tuple{y}|$, $\ell_z := |\tuple{z}|$, and $L := \ell_x + \ell_y + \ell_z$.
- If $\ell_y = 0$ or $\ell_z = 0$, the atom holds trivially on every multiteam (as noted in `arXiv:1510.09040v1`) and is defined by $\exists c_0\, (c_0 = c_0)$.
- Assume $\ell_y \ge 1$ and $\ell_z \ge 1$ (allowing $\ell_x = 0$, i.e., marginal independence, as well as repeated or overlapping variables across $\tuple{x}, \tuple{y}, \tuple{z}$). Let $\tuple{w}_x, \tuple{w}_y, \tuple{w}_z$ be pairwise disjoint tuples of fresh distinct variables of lengths $\ell_x, \ell_y, \ell_z$, and set $\tuple{w} := \tuple{w}_x \tuple{w}_y \tuple{w}_z$ (length $L \ge 2$) and $\tuple{t} := \tuple{x}\tuple{y}\tuple{z}$ (length $L$). Pick fresh distinct variables $c_0, c_1, e, d_1, d_2$ (and the $17$ fresh variables of $\theta$), and define:
$$\varphi_{\mathrm{ci}}(\tuple{x}, \tuple{y}, \tuple{z}) :\equiv \exists c_0\, \exists c_1\, \Bigl(\mathrm{dep}(c_0) \land \mathrm{dep}(c_1) \land \bigl((c_0 = c_1 \land \forall e\, (e = c_0)) \lor (c_0 \neq c_1 \land \psi_{\mathrm{ci}})\bigr)\Bigr),$$
where
$$\psi_{\mathrm{ci}} :\equiv \forall w_1 \cdots \forall w_L\, \exists d_1\, \exists d_2\, \Bigl(\mathrm{dep}(\tuple{w}, d_1) \land \mathrm{dep}(\tuple{w}, d_2) \land \bigl((d_1 = c_0 \land \tuple{x}\tuple{y} \neq \tuple{w}_x\tuple{w}_y) \lor (d_1 = c_1 \land d_2 = c_0 \land \tuple{x}\tuple{z} \neq \tuple{w}_x\tuple{w}_z) \lor (d_1 = c_1 \land d_2 = c_1 \land \theta(\tuple{w}, \tuple{x}\tuple{y}\tuple{z}, c_0, c_1))\bigr)\Bigr).$$

**Correctness.**
- If $|(X, m)| = 0$ or $|A^+| = 1$, both sides hold trivially (for $|A^+| = 1$, $s(\tuple{x}\tuple{y}\tuple{z})$ is constant across all $s \in X^+$, so taking $s'' = s$ witnesses $\tuple{y} \perp_{\tuple{x}} \tuple{z}$, and $c_0 = c_1 \land \forall e\,(e = c_0)$ holds).
- Assume $M := |(X, m)| \ge 1$ and $|A^+| \ge 2$. As in Part 1, $c_0 \equiv \gamma_0 \neq \gamma_1 \equiv c_1$ is forced and $(X_1, m_1) \models \psi_{\mathrm{ci}}$.
  - **($\Leftarrow$ Soundness):** Let $(X_3, m_3)$ be the multiteam after $\forall w_1 \cdots \forall w_L\, \exists d_1\, \exists d_2$, with lax split $(Z_1, l_1), (Z_2, l_2), (Z_3, l_3)$ for the three disjuncts. Take any $s, s' \in X^+$ with $s(\tuple{x}) = s'(\tuple{x})$. Let $\tuple{a} = s(\tuple{x})$, $\tuple{b} = s(\tuple{y})$, $\tuple{c} = s'(\tuple{z})$, and $\tuple{u} = \tuple{a}\tuple{b}\tuple{c} \in (A^+)^L$. By $\mathrm{dep}(\tuple{w}, d_1) \land \mathrm{dep}(\tuple{w}, d_2)$, $(d_1, d_2)$ takes a constant pair $(\delta_1, \delta_2)$ on $(X_3, m_3)_{\tuple{w} = \tuple{u}}$ (which contains extensions of both $s$ and $s'$).
    - If $\delta_1 = \gamma_0$: since $\gamma_0 \neq \gamma_1$, all copies with $\tuple{w} = \tuple{u}$ must enter $(Z_1, l_1)$, including an extension of $s$, which has $s(\tuple{x}\tuple{y}) = \tuple{a}\tuple{b} = \tuple{w}_x\tuple{w}_y$, contradicting $\tuple{x}\tuple{y} \neq \tuple{w}_x\tuple{w}_y$.
    - If $\delta_1 = \gamma_1$ and $\delta_2 = \gamma_0$: all copies with $\tuple{w} = \tuple{u}$ must enter $(Z_2, l_2)$, including an extension of $s'$, which has $s'(\tuple{x}\tuple{z}) = \tuple{a}\tuple{c} = \tuple{w}_x\tuple{w}_z$, contradicting $\tuple{x}\tuple{z} \neq \tuple{w}_x\tuple{w}_z$.
    - Otherwise, no copy with $\tuple{w} = \tuple{u}$ can enter $(Z_1, l_1)$ or $(Z_2, l_2)$, so all copies enter $(Z_3, l_3)$ (forcing $\delta_1 = \delta_2 = \gamma_1$), and $(Z_3, l_3)_{\tuple{w} = \tuple{u}} \neq \emptyset$. By Soundness of Lemma 3 (which requires only $Q \ge 1$ and $\gamma_0 \neq \gamma_1$), there exists $s'' \in Z_3^+$ with $s''(\tuple{w}) = \tuple{u} = s''(\tuple{x}\tuple{y}\tuple{z})$. Its restriction to $\mathrm{Dom}(X)$ lies in $X^+$ and satisfies $s''(\tuple{x}) = \tuple{a} = s(\tuple{x})$, $s''(\tuple{y}) = \tuple{b} = s(\tuple{y})$, and $s''(\tuple{z}) = \tuple{c} = s'(\tuple{z})$ (note this also correctly catches clashes when $\tuple{y}$ and $\tuple{z}$ share variables outside $\tuple{x}$, since no single $s''$ can assign two distinct values to the same variable!). Thus $\mathcal{A} \models_{(X, m)} \tuple{y} \perp_{\tuple{x}} \tuple{z}$.
  - **($\Rightarrow$ Completeness):** Pick distinct $\gamma_0, \gamma_1 \in A^+$ and assign singletons $c_0 = (\gamma_0, 1)$, $c_1 = (\gamma_1, 1)$. After $\forall w_1 \cdots \forall w_L$, each slice $\tuple{u} = \tuple{a}\tuple{b}\tuple{c} \in (A^+)^L$ has size $M n_{\tuple{u}}$ where $n_{\tuple{u}} = \prod_{j=1}^L n(u_j) \ge 1$. Assign singleton $(d_1, d_2)$ on slice $\tuple{w} = \tuple{u}$ as:
    - $(\gamma_0, \gamma_0)$ if $\tuple{a}\tuple{b} \notin \{s(\tuple{x}\tuple{y}) \mid s \in X^+\}$;
    - $(\gamma_1, \gamma_0)$ if $\tuple{a}\tuple{b} \in \{s(\tuple{x}\tuple{y}) \mid s \in X^+\}$ and $\tuple{a}\tuple{c} \notin \{s'(\tuple{x}\tuple{z}) \mid s' \in X^+\}$;
    - $(\gamma_1, \gamma_1)$ otherwise.
    Partition strictly into $(Z_1, l_1), (Z_2, l_2), (Z_3, l_3)$ according to the three cases. Clearly $\mathrm{dep}(\tuple{w}, d_1) \land \mathrm{dep}(\tuple{w}, d_2)$ holds, $(Z_1, l_1) \models \tuple{x}\tuple{y} \neq \tuple{w}_x\tuple{w}_y$, and $(Z_2, l_2) \models \tuple{x}\tuple{z} \neq \tuple{w}_x\tuple{w}_z$. For every active slice $\tuple{u} = \tuple{a}\tuple{b}\tuple{c}$ in $(Z_3, l_3)$, there exist $s, s' \in X^+$ with $s(\tuple{x}\tuple{y}) = \tuple{a}\tuple{b}$ and $s'(\tuple{x}\tuple{z}) = \tuple{a}\tuple{c}$ (in particular $s(\tuple{x}) = \tuple{a} = s'(\tuple{x})$). By $\mathcal{A} \models_{(X, m)} \tuple{y} \perp_{\tuple{x}} \tuple{z}$, there exists $s'' \in X^+$ with $s''(\tuple{x}\tuple{y}\tuple{z}) = \tuple{a}\tuple{b}\tuple{c}$, so $|(Z_3, l_3)_{\tuple{w} = \tuple{u},\, \tuple{x}\tuple{y}\tuple{z} = \tuple{u}}| = n_{\tuple{u}} \cdot |(X, m)_{\tuple{x}\tuple{y}\tuple{z} = \tuple{u}}| \ge n_{\tuple{u}}$. By Completeness of Lemma 3, $\mathcal{A} \models_{(Z_3, l_3)} \theta(\tuple{w}, \tuple{x}\tuple{y}\tuple{z}, c_0, c_1)$. $\square$

---

## Remarks

1. **Independence of the domain multiplicities:** Every step works verbatim for arbitrary positive integer domain multiplicities $n : A^+ \to \mathbb{Z}_{>0}$, because each slice $\tuple{w} = \tuple{a}$ inherits the common factor $n_{\tuple{a}}$ in both its total size $M n_{\tuple{a}}$ and its witness multiplicity $\ge n_{\tuple{a}}$, and Lemma 2 only uses singleton/doubleton submultisets with multiplicity $1$.
2. **Scope vs. strict multiteam semantics:** The proof uses the paper's default **lax** multiteam semantics (Definition `\ref{laxmulti}`), specifically using $\exists z_1 \cdots \exists z_8$ and $\exists v$ to vary total cardinality so that $q^2$ is divisible by a large square. Under **strict** multiteam semantics (Section `\ref{strictsect}`), $\exists$ preserves cardinality, so a different argument would be needed.
3. **Why topological closure does not refute definability:** Over real-valued probabilistic teams (where irrational probabilities are allowed), $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ is closed under limits of probability distributions, whereas $\tuple{x} \subseteq \tuple{y}$ and $\tuple{y} \perp_{\tuple{x}} \tuple{z}$ are not. Over finite integer multiteams, however, $\alpha_{\tuple{a}} \in \mathbb{Q}$ prevents exact realization of $\alpha_{\tuple{a}}^2 = 1/2$ while allowing arbitrarily close rational approximations when $t'_{\tuple{a}} > 0$.

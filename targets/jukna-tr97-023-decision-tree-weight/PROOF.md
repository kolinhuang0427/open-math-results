# Affirmative Resolution of Jukna–Razborov–Savický–Wegener (`ECCC TR97-023` §4) and Jukna (2012, Research Problem 14.33): Decision Tree Size $2^{O(\log^2 N)}$ from Weight $N$

## Primary Sources & Exact Statements

- **Primary Source 1:** Stasys Jukna, Alexander Razborov, Petr Savický, and Ingo Wegener, *"On P versus NP $\cap$ co-NP for Decision Trees and Read-Once Branching Programs"*, `ECCC TR97-023` (June 1997), §2 Theorem 2.1 (p. 3) & §4 *"Open Problems"* (p. 11); journal version *Computational Complexity* **8**(4):357–370 (1999), `DOI:10.1007/s000370050005`; conference version *FCT 1997*, `DOI:10.1007/bfb0029975`.
  - **Theorem 2.1 (`TR97-023` §2):** Let $f$ be a nonconstant Boolean function in $n$ variables, $s = \mathrm{dnf}(f)$, $t = \mathrm{dnf}(\neg f)$, and $r(f) = \lfloor \log_2(s+t)\ln(st) \rfloor + 1$. Then $f$ has a (deterministic) decision tree of size bounded by $\sum_{i=0}^{r(f)} \binom{n}{i} = \exp(O(\log n \log^2 N))$, where $N = s + t$ is the weight of $f$.
  - **Open Problem (`TR97-023` §4, p. 11):**
    > *"Finally, can one get rid of the peculiar $\log n$ factor in the exponent in Theorem 2.1?"*
- **Primary Source 2:** Stasys Jukna, *Boolean Function Complexity: Advances and Frontiers* (Springer, 2012, `DOI:10.1007/978-3-642-24508-4`), Chapter 14, §14.9, Theorem 14.32 & Research Problem 14.33 (p. 421):
  - **14.32 Theorem (Ehrenfeucht and Haussler 1989):** Let $f$ be a boolean function of $n$ variables and $N = \mathrm{dnf}(f) + \mathrm{dnf}(\neg f)$ be its weight. Then $\mathrm{Size}(f) \le n^{O(\log^2 N)}$.
  - **14.33 Research Problem:**
    > *"Is it possible to improve the upper bound $\mathrm{Size}(f) \le n^{O(\log^2 N)}$ in Theorem 14.32 to $\mathrm{Size}(f) \le 2^{O(\log^2 N)}$?"*
- **Secondary Related Question (resolved as Theorem 2):** Yuval Filmus, Edward A. Hirsch, Artur Riazanov, Alexander Smal, and Marc Vinyals, *"Proving Unsatisfiability with Hitting Formulas"*, `arXiv:2302.06241v2` (`hitting-proof.tex`, §4.1 Theorem 4.2 `th:tres-qsim-hit` L1220–1243 & L1265): proved that tree-like resolution (`tl-Res`) simulates `Hitting` of size $m$ in size $O(2^{2\log^3 m})$ and asked whether this can be improved to $m^{O(\log m)}$.

### Summary of Main Results

We answer both `TR97-023` §4 and Jukna (2012, Research Problem 14.33) in the **affirmative**, with an explicit, elementary, completely self-contained proof and constructive algorithm:

1. **Theorem 1 (Asymmetric & Dimension-Free Decision Tree Size Bound):** For every Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ with $s = \mathrm{dnf}(f)$ and $t = \mathrm{dnf}(\neg f)$,
   $$\mathrm{Size}(f) \;\le\; \Psi(s, t) \;:=\; \begin{cases} 1 & \text{if } s = 0 \text{ or } t = 0, \\ 2^{2 \log_2(2s)\log_2(2t)} & \text{if } s \ge 1 \text{ and } t \ge 1. \end{cases}$$
   In particular, for every Boolean function $f$ of weight $N = \mathrm{dnf}(f) + \mathrm{dnf}(\neg f) \ge 1$,
   $$\mathrm{Size}(f) \;\le\; 2^{2 \log_2^2 N} \;=\; N^{2 \log_2 N}.$$
   This completely eliminates the $\log n$ factor in the exponent of `TR97-023` Theorem 2.1 / Jukna Theorem 14.32 and matches the $\mathrm{Size}(f) = 2^{\Omega(\log^2 N)}$ lower bound (`TR97-023` / Jukna Theorem 14.34) up to the constant factor in the exponent.
2. **Corollary 1 (Constructive Decision-Tree Separator & Counterexample Algorithm):** Given any pair of DNFs $D$ (size $s \ge 1$) and $E$ (size $t \ge 1$) of nonempty, satisfiable terms with $D \land E \equiv 0$, the proof yields a deterministic top-down algorithm that **either** halts at a non-terminal node failing $(1)$ and outputs a counterexample $x^* \in \{0, 1\}^n$ with $D(x^*) = E(x^*) = 0$ (certifying $D \lor E \not\equiv 1$), **or** constructs a deterministic decision tree $\mathcal{T}$ of size at most $\Psi(s, t) \le 2^{2\log_2^2(s+t)}$ **separating** $D$ and $E$ (i.e., $D(x) = 1 \implies \mathcal{T}(x) = 1$ and $E(x) = 1 \implies \mathcal{T}(x) = 0$ for all $x \in \{0, 1\}^n$). In particular, whenever $D \lor E \equiv 1$, the procedure never outputs a counterexample and $\mathcal{T}$ computes $D = \neg E$.
3. **Theorem 2 (Optimal Quasi-Polynomial Simulation of `Hitting` by Tree-Like Resolution):** Applying the identical biased product-distribution technique to unsatisfiable hitting formulas resolves the open question of Filmus–Hirsch–Riazanov–Smal–Vinyals (`arXiv:2302.06241v2`, §4.1 L1265): every unsatisfiable hitting formula $H$ with $m \ge 1$ non-tautological clauses has a decision tree solving its falsified-clause search problem with at most
   $$\Phi_H(m) \;:=\; \begin{cases} 1 & \text{if } m = 1, \\ 2^{\log_2^2(2m)} & \text{if } m \ge 2 \end{cases}$$
   leaves, and consequently every `Hitting` refutation of size $m \ge 1$ of an arbitrary CNF $F$ converts into a weakening-free tree-like resolution (`tl-Res`) refutation of $F$ with at most $\Phi_H(m)$ axiom leaves and at most $2 \Phi_H(m) - 1$ total clauses ($= m^{O(\log m)}$ for $m \ge 2$).

---

## 1. Preliminaries & Conventions

Let $n \ge 0$ be an integer and $[n] := \{1, \dots, n\}$.
- A **literal** over variables $x_1, \dots, x_n$ is either $x_i$ (positive) or $\bar{x}_i$ (negative) for some $i \in [n]$.
- A **term** (conjunction, monomial) $T$ is a finite set of literals over $x_1, \dots, x_n$, evaluating on $x \in \{0, 1\}^n$ to $T(x) := \bigwedge_{\ell \in T} \ell(x)$ (with the empty conjunction $\emptyset$ evaluating identically to $1$). A term $T$ is **satisfiable** (non-contradictory) if there is no $i \in [n]$ with $\{x_i, \bar{x}_i\} \subseteq T$. For a satisfiable term $T$, write
  $$T^+ := \{i \in [n] : x_i \in T\}, \qquad T^- := \{i \in [n] : \bar{x}_i \in T\},$$
  so $T^+ \cap T^- = \emptyset$. Two satisfiable terms $T$ and $S$ **conflict** (equivalently, $T \land S \equiv 0$) if and only if $(T^+ \cap S^-) \cup (T^- \cap S^+) \neq \emptyset$.
- A **DNF** $D = (T_1, \dots, T_s)$ is a finite indexed family (list) of $s \ge 0$ terms computing $D(x) := \bigvee_{r=1}^s T_r(x)$ (with the empty DNF computing identically $0$). Its **size** is $|D| := s$.
- For a Boolean function $f : \{0, 1\}^n \to \{0, 1\}$, $\mathrm{dnf}(f)$ is the minimum size of a DNF computing $f$, and $\mathrm{dnf}(\neg f)$ (equal to $\mathrm{cnf}(f)$ by De Morgan's laws) is the minimum size of a DNF computing $\neg f$. The **weight** of $f$ is $N = N(f) := \mathrm{dnf}(f) + \mathrm{dnf}(\neg f)$.
  - Note: For the constant functions $f \equiv 0$ and $f \equiv 1$, $(\mathrm{dnf}(f), \mathrm{dnf}(\neg f))$ equals $(0, 1)$ and $(1, 0)$ respectively, so $N = 1$. For every non-constant Boolean function $f$, $\mathrm{dnf}(f) \ge 1$, $\mathrm{dnf}(\neg f) \ge 1$, and $N \ge 2$.
- A **(deterministic) decision tree** $\mathcal{T}$ over $x_1, \dots, x_n$ is a finite rooted binary tree in which each internal node is labeled by a variable $x_i$ ($i \in [n]$) with two outgoing edges labeled $0$ and $1$, and each leaf is labeled by $0$ or $1$. The **size** $\mathrm{Size}(\mathcal{T})$ is the number of leaves of $\mathcal{T}$, and $\mathrm{Size}(f)$ is the minimum of $\mathrm{Size}(\mathcal{T})$ over all deterministic decision trees $\mathcal{T}$ computing $f$. *(Under the alternative conventions counting internal nodes $\mathrm{Size}(\mathcal{T}) - 1$ or all nodes $2\mathrm{Size}(\mathcal{T}) - 1$, Theorem 1 yields $< 2^{2\log_2^2 N}$ and $< 2 \cdot 2^{2\log_2^2 N}$ respectively, so $2^{O(\log^2 N)}$ holds identically under all conventions.)*
- For a DNF $D = (T_1, \dots, T_s)$, variable $i \in [n]$, and bit $b \in \{0, 1\}$, the **restricted DNF** $D|_{x_i = b}$ is obtained by deleting every term falsified by $x_i = b$ and deleting the satisfied literal (if present) from each surviving term:
  $$D|_{x_i = 0} := \big(T_r \setminus \{\bar{x}_i\} : r \in [s],\; x_i \notin T_r\big), \qquad D|_{x_i = 1} := \big(T_r \setminus \{x_i\} : r \in [s],\; \bar{x}_i \notin T_r\big).$$
  Clearly $D|_{x_i = b}$ computes the restricted Boolean function $f|_{x_i = b}$ whenever $D$ computes $f$.
- Throughout, $\log_2$ denotes the base-$2$ logarithm and $\ln$ denotes the natural logarithm.

---

## 2. Why Savický's Uniform-Distribution Step Loses a $\log n$ Factor—and How a Biased Product Distribution Eliminates It

In the Ehrenfeucht–Haussler / Savický proof (`TR97-023` Theorem 2.1; Jukna 2012 Theorem 14.32), one uses the **uniform** distribution on $\{0, 1\}^n$ to locate a term of width $w \le \log_2 N$ and then queries a literal occurring negated in at least a $1/w \ge 1/\log_2 N$ fraction of the opposite DNF. On the "good" branch, the opposite DNF shrinks by a factor $1 - 1/\log_2 N$, which can happen $r = O(\log^2 N)$ times; on the "bad" branch, only a single term (or single variable) is guaranteed to be eliminated, giving the asymmetric recurrence $L(n, r) \le L(n-1, r) + L(n-1, r-1)$ and hence $\binom{n}{r} = n^{O(\log^2 N)}$ (or $\binom{N}{r} = 2^{O(\log^3 N)}$ when counting terms rather than variables).

To achieve $2^{O(\log^2 N)}$ via a single-variable split, the two branches need not be balanced at $1/\log_2 N$ each; rather, a variable whose literal-elimination fractions $(p_i^+, q_i^+)$ on $x_i = 0$ and $(p_i^-, q_i^-)$ on $x_i = 1$ satisfy the **trade-off**
$$(2s)^{-q_i^+}(2t)^{-p_i^+} + (2s)^{-q_i^-}(2t)^{-p_i^-} \;\le\; 1$$
automatically balances the drop in the quadratic log-potential $\Psi(s, t) = 2^{2\log_2(2s)\log_2(2t)}$ across both branches simultaneously—interpolating smoothly between symmetric $(1/\log N,\; 1/\log N)$ splits and highly asymmetric $(1/N,\; \Omega(1))$ splits. Remarkably, the existence of such a variable follows in a few lines by replacing the uniform distribution on $\{0, 1\}^n$ with an **adaptively biased product distribution** whose coordinate probabilities are coupled directly to the literal frequencies of $(D, E)$.

---

## 3. Core Lemmas & Proof of Theorem 1

### Lemma 1 (Biased Product-Distribution Split Lemma)

*Let $n \ge 1$, $s \ge 1$, $t \ge 1$, and let $D = (T_1, \dots, T_s)$ and $E = (S_1, \dots, S_t)$ be two indexed families of nonempty, satisfiable terms over $x_1, \dots, x_n$ satisfying:*
1. *(**Disjointness**) For every $r \in [s]$ and every $j \in [t]$, $T_r$ and $S_j$ conflict on at least one variable.*
2. *(**Covering**) For every $x \in \{0, 1\}^n$, $D(x) \lor E(x) = 1$.*

*For each variable $i \in [n]$, define the four normalized literal frequencies*
$$p_i^+ := \frac{|\{r \in [s] : x_i \in T_r\}|}{s}, \qquad p_i^- := \frac{|\{r \in [s] : \bar{x}_i \in T_r\}|}{s},$$
$$q_i^+ := \frac{|\{j \in [t] : x_i \in S_j\}|}{t}, \qquad q_i^- := \frac{|\{j \in [t] : \bar{x}_i \in S_j\}|}{t}.$$
*Then there exists a variable $i \in [n]$ such that*
$$(2s)^{-q_i^+}(2t)^{-p_i^+} + (2s)^{-q_i^-}(2t)^{-p_i^-} \;\le\; 1. \tag{1}$$
*Moreover, for any $i \in [n]$ satisfying $(1)$, both $p_i^+ + q_i^+ > 0$ and $p_i^- + q_i^- > 0$.*

**Proof.**
Suppose for the sake of contradiction that for every $i \in [n]$,
$$a_i + b_i > 1,$$
where
$$a_i := (2s)^{-q_i^-}(2t)^{-p_i^-} > 0, \qquad b_i := (2s)^{-q_i^+}(2t)^{-p_i^+} > 0.$$
Define for each $i \in [n]$ the bias
$$\alpha_i := \frac{a_i}{a_i + b_i} \in (0, 1), \qquad\text{so that}\qquad 1 - \alpha_i = \frac{b_i}{a_i + b_i} \in (0, 1).$$
Because $a_i + b_i > 1$ and $a_i, b_i > 0$, we have the strict inequalities
$$\alpha_i < a_i = (2s)^{-q_i^-}(2t)^{-p_i^-} \qquad\text{and}\qquad 1 - \alpha_i < b_i = (2s)^{-q_i^+}(2t)^{-p_i^+} \qquad \text{for all } i \in [n]. \tag{2}$$

Let $X = (X_1, \dots, X_n) \in \{0, 1\}^n$ be a random assignment whose coordinates are mutually independent Bernoulli random variables with $\Pr[X_i = 1] = \alpha_i$ and $\Pr[X_i = 0] = 1 - \alpha_i$.

1. **Upper bound on each $T_r \in D$.** Fix $r \in [s]$. Because $T_r$ is satisfiable and nonempty, $T_r^+ \cap T_r^- = \emptyset$ and $T_r^+ \cup T_r^- \neq \emptyset$. By coordinate independence and $(2)$ (applied to at least one factor, giving a strict inequality),
   $$\Pr[T_r(X) = 1] \;=\; \left(\prod_{i \in T_r^+} \alpha_i\right)\!\left(\prod_{i \in T_r^-} (1 - \alpha_i)\right) \;<\; \left(\prod_{i \in T_r^+} (2s)^{-q_i^-}(2t)^{-p_i^-}\right)\!\left(\prod_{i \in T_r^-} (2s)^{-q_i^+}(2t)^{-p_i^+}\right).$$
   Since $2t \ge 2 > 1$ and $p_i^-, p_i^+ \ge 0$, every factor $(2t)^{-p_i^-}$ and $(2t)^{-p_i^+}$ is at most $1$, so
   $$\Pr[T_r(X) = 1] \;<\; (2s)^{-\left(\sum_{i \in T_r^+} q_i^- + \sum_{i \in T_r^-} q_i^+\right)}.$$
   By definition of $q_i^-$ and $q_i^+$,
   $$\sum_{i \in T_r^+} q_i^- + \sum_{i \in T_r^-} q_i^+ \;=\; \frac{1}{t} \sum_{j=1}^t \Big( |T_r^+ \cap S_j^-| + |T_r^- \cap S_j^+| \Big).$$
   By Disjointness, for every $j \in [t]$ the terms $T_r$ and $S_j$ conflict on at least one variable, meaning $|T_r^+ \cap S_j^-| + |T_r^- \cap S_j^+| \ge 1$. Hence the exponent is at least $t/t = 1$. Since $2s \ge 2 > 1$,
   $$\Pr[T_r(X) = 1] \;<\; (2s)^{-1} \;=\; \frac{1}{2s}. \tag{3}$$

2. **Upper bound on each $S_j \in E$.** Symmetrically, fix $j \in [t]$. Since $S_j$ is satisfiable and nonempty, $S_j^+ \cap S_j^- = \emptyset$ and $S_j^+ \cup S_j^- \neq \emptyset$. Using $(2)$ together with $(2s)^{-q_i^-}, (2s)^{-q_i^+} \le 1$ (as $2s \ge 2 > 1$ and $q_i^-, q_i^+ \ge 0$),
   $$\Pr[S_j(X) = 1] \;=\; \left(\prod_{i \in S_j^+} \alpha_i\right)\!\left(\prod_{i \in S_j^-} (1 - \alpha_i)\right) \;<\; (2t)^{-\left(\sum_{i \in S_j^+} p_i^- + \sum_{i \in S_j^-} p_i^+\right)}.$$
   By Disjointness, every $r \in [s]$ satisfies $|S_j^+ \cap T_r^-| + |S_j^- \cap T_r^+| \ge 1$, so
   $$\sum_{i \in S_j^+} p_i^- + \sum_{i \in S_j^-} p_i^+ \;=\; \frac{1}{s} \sum_{r=1}^s \Big( |S_j^+ \cap T_r^-| + |S_j^- \cap T_r^+| \Big) \;\ge\; 1.$$
   Since $2t \ge 2 > 1$,
   $$\Pr[S_j(X) = 1] \;<\; (2t)^{-1} \;=\; \frac{1}{2t}. \tag{4}$$

3. **Union bound contradiction.** By Covering, $D(X) \lor E(X) = 1$ with probability $1$. Applying the union bound with $(3)$ and $(4)$ gives
   $$1 \;=\; \Pr\!\left[\bigcup_{r=1}^s \{T_r(X) = 1\} \cup \bigcup_{j=1}^t \{S_j(X) = 1\}\right] \;\le\; \sum_{r=1}^s \Pr[T_r(X) = 1] + \sum_{j=1}^t \Pr[S_j(X) = 1] \;<\; s \cdot \frac{1}{2s} + t \cdot \frac{1}{2t} \;=\; 1,$$
   a contradiction. Therefore some $i \in [n]$ satisfies $(1)$.

Finally, for any $i \in [n]$ satisfying $(1)$, if $p_i^+ + q_i^+ = 0$ then $p_i^+ = q_i^+ = 0$ (as frequencies are nonnegative), so $(2s)^{-q_i^+}(2t)^{-p_i^+} = 1$, forcing $(2s)^{-q_i^-}(2t)^{-p_i^-} \le 0$, which is impossible since $2s, 2t > 0$. Symmetrically, $p_i^- + q_i^- > 0$. $\square$

---

### Lemma 2 (Potential-Drop Inequality)

*Define $\Psi : \mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 0} \to [1, \infty)$ by*
$$\Psi(s, t) \;:=\; \begin{cases} 1 & \text{if } s = 0 \text{ or } t = 0, \\ 2^{2 \log_2(2s) \log_2(2t)} & \text{if } s \ge 1 \text{ and } t \ge 1. \end{cases}$$
*Then:*
1. *$\Psi$ is monotone nondecreasing in both coordinates on $\mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 0}$.*
2. *For all integers $s \ge 1$, $t \ge 1$ and reals $p, q \in [0, 1]$ such that $s' := (1 - p)s$ and $t' := (1 - q)t$ are nonnegative integers,*
   $$\frac{\Psi(s', t')}{\Psi(s, t)} \;\le\; (2s)^{-q}(2t)^{-p}. \tag{5}$$

**Proof.**
Part (1) is immediate: for $s, t \ge 1$, both $\log_2(2s) \ge 1$ and $\log_2(2t) \ge 1$ are nondecreasing and positive, so $2\log_2(2s)\log_2(2t) \ge 2 > 0$ and $\Psi(s, t) \ge 4 > 1 = \Psi(0, t) = \Psi(s, 0)$.

For Part (2), set $\alpha := \log_2(2s) \ge 1$ and $\beta := \log_2(2t) \ge 1$. Taking base-$2$ logarithms, $(5)$ is equivalent to
$$\log_2 \Psi(s, t) - \log_2 \Psi(s', t') \;\ge\; q \alpha + p \beta. \tag{6}$$

- **Case 1: $s' = 0$ or $t' = 0$.**
  Then $\log_2 \Psi(s', t') = 0$, so the left-hand side of $(6)$ is $2\alpha\beta$. Since $p, q \in [0, 1]$ and $\alpha, \beta \ge 1$,
  $$q\alpha + p\beta \;\le\; \alpha + \beta \;=\; \alpha\beta\left(\frac{1}{\beta} + \frac{1}{\alpha}\right) \;\le\; \alpha\beta(1 + 1) \;=\; 2\alpha\beta.$$

- **Case 2: $s' \ge 1$ and $t' \ge 1$.**
  Then $p, q \in [0, 1)$. Set $\alpha' := \log_2(2s') \ge 1$ and $\beta' := \log_2(2t') \ge 1$.
  First observe that for every $z \in [0, 1)$,
  $$1 - z \;\le\; e^{-z} \;\le\; 2^{-z},$$
  where the first inequality is the standard bound $e^x \ge 1 + x$ applied at $x = -z$, and the second follows from $e > 2$ and $z \ge 0$ (giving $e^z \ge 2^z$). Taking base-$2$ logarithms yields $-\log_2(1 - z) \ge z$ for all $z \in [0, 1)$. Hence
  $$\alpha - \alpha' \;=\; \log_2(2s) - \log_2\big(2(1-p)s\big) \;=\; -\log_2(1 - p) \;\ge\; p,$$
  $$\beta - \beta' \;=\; \log_2(2t) - \log_2\big(2(1-q)t\big) \;=\; -\log_2(1 - q) \;\ge\; q.$$
  Using the exact algebraic identity
  $$2(\alpha\beta - \alpha'\beta') \;=\; (\alpha - \alpha')(\beta + \beta') + (\beta - \beta')(\alpha + \alpha')$$
  together with $\alpha - \alpha' \ge p \ge 0$, $\beta - \beta' \ge q \ge 0$, and $\alpha', \beta' \ge 1 > 0$, we obtain
  $$\log_2 \Psi(s, t) - \log_2 \Psi(s', t') \;=\; 2(\alpha\beta - \alpha'\beta') \;\ge\; p(\beta + \beta') + q(\alpha + \alpha') \;\ge\; p\beta + q\alpha.$$

Thus $(6)$, and hence $(5)$, holds in both cases. $\square$

---

### Theorem 1 (Affirmative Resolution of `TR97-023` §4 and Jukna Problem 14.33)

*Let $f : \{0, 1\}^n \to \{0, 1\}$ ($n \ge 0$) be any Boolean function with $s = \mathrm{dnf}(f)$, $t = \mathrm{dnf}(\neg f)$, and weight $N = s + t$. Then:*
$$\mathrm{Size}(f) \;\le\; \Psi(s, t) \;=\; \begin{cases} 1 & \text{if } s = 0 \text{ or } t = 0, \\ 2^{2 \log_2(2s)\log_2(2t)} & \text{if } s \ge 1 \text{ and } t \ge 1, \end{cases}$$
*and consequently, for every Boolean function $f$ (including constant functions, where $N = 1$),*
$$\mathrm{Size}(f) \;\le\; 2^{2 \log_2^2 N} \;=\; N^{2 \log_2 N}. \tag{7}$$

**Proof.**
We prove the stronger statement that for every Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ and every pair of DNFs $D$ (of size $s \ge 0$) computing $f$ and $E$ (of size $t \ge 0$) computing $\neg f$, we have $\mathrm{Size}(f) \le \Psi(s, t)$. We proceed by strong induction on $s + t$.

- **Base cases ($s = 0$ or $t = 0$).** If $s = 0$, then $f \equiv 0$; if $t = 0$, then $f \equiv 1$. In either case $f$ is constant and is computed by a single-leaf decision tree, so $\mathrm{Size}(f) = 1 = \Psi(s, t)$.

- **Inductive step ($s \ge 1$ and $t \ge 1$).**
  First delete all unsatisfiable (contradictory) terms from $D$ and $E$, yielding DNFs $D'$ (size $s' \le s$) and $E'$ (size $t' \le t$) computing $f$ and $\neg f$ respectively.
  - If $s' = 0$ or $t' = 0$, then $f$ is constant, so $\mathrm{Size}(f) = 1 \le \Psi(s, t)$.
  - If $s' \ge 1$ and $t' \ge 1$ with $s' + t' < s + t$, then by the induction hypothesis and Lemma 2(1), $\mathrm{Size}(f) \le \Psi(s', t') \le \Psi(s, t)$.
  - Otherwise $s' = s \ge 1$ and $t' = t \ge 1$, so every term in $D \cup E$ is satisfiable. Moreover, no term in $D \cup E$ can be empty: if some $T_r \in D$ were empty, then $f \equiv 1$, whereas $E$ contains at least one satisfiable term $S_1$ whose satisfying assignment $a$ would satisfy $\neg f(a) = 1$, a contradiction (and symmetrically no $S_j \in E$ is empty). Since $T_1$ is nonempty, $n \ge 1$. Because $D$ computes $f$ and $E$ computes $\neg f$, the pair $(D, E)$ satisfies both Disjointness ($T_r \land S_j \equiv 0$ for all $r, j$) and Covering ($D(x) \lor E(x) = 1$ for all $x \in \{0, 1\}^n$).

  Apply Lemma 1 to $(D, E)$ to obtain a variable $i \in [n]$ satisfying $(1)$ with $p_i^+ + q_i^+ > 0$ and $p_i^- + q_i^- > 0$.
  Consider the two restrictions:
  - For $x_i = 0$, the restricted DNFs $D_0 := D|_{x_i = 0}$ and $E_0 := E|_{x_i = 0}$ compute $f|_{x_i = 0}$ and $\neg(f|_{x_i = 0})$, and have sizes
    $$s_0 := |D_0| = (1 - p_i^+)s, \qquad t_0 := |E_0| = (1 - q_i^+)t.$$
    Since $p_i^+ + q_i^+ > 0$, at least one of $p_i^+, q_i^+$ is strictly positive, so $s_0 + t_0 < s + t$. By the induction hypothesis,
    $$\mathrm{Size}(f|_{x_i = 0}) \;\le\; \Psi(s_0, t_0).$$
  - For $x_i = 1$, the restricted DNFs $D_1 := D|_{x_i = 1}$ and $E_1 := E|_{x_i = 1}$ compute $f|_{x_i = 1}$ and $\neg(f|_{x_i = 1})$, and have sizes
    $$s_1 := |D_1| = (1 - p_i^-)s, \qquad t_1 := |E_1| = (1 - q_i^-)t.$$
    Since $p_i^- + q_i^- > 0$, we have $s_1 + t_1 < s + t$. By the induction hypothesis,
    $$\mathrm{Size}(f|_{x_i = 1}) \;\le\; \Psi(s_1, t_1).$$

  Querying $x_i$ at the root and attaching optimal decision trees for $f|_{x_i = 0}$ and $f|_{x_i = 1}$ yields a deterministic decision tree computing $f$, whose leaf count satisfies—by Lemma 2(2) applied twice and $(1)$—
  $$\mathrm{Size}(f) \;\le\; \mathrm{Size}(f|_{x_i = 0}) + \mathrm{Size}(f|_{x_i = 1}) \;\le\; \Psi(s_0, t_0) + \Psi(s_1, t_1)$$
  $$\le\; \Psi(s, t)\Big((2s)^{-q_i^+}(2t)^{-p_i^+} + (2s)^{-q_i^-}(2t)^{-p_i^-}\Big) \;\le\; \Psi(s, t).$$
  This completes the induction and proves $\mathrm{Size}(f) \le \Psi(s, t)$ for minimal DNFs of sizes $s = \mathrm{dnf}(f)$ and $t = \mathrm{dnf}(\neg f)$.

Finally, to derive $(7)$: if $f$ is constant, $N = 1$ and $\mathrm{Size}(f) = 1 = 2^{2 \log_2^2 1}$. If $f$ is non-constant, $s \ge 1$, $t \ge 1$, and $N = s + t \ge 2$. Since $(s - t)^2 \ge 0$, we have $(2s)(2t) = 4st \le (s + t)^2 = N^2$, so taking $\log_2$ gives
$$\log_2(2s) + \log_2(2t) \;=\; \log_2(4st) \;\le\; 2 \log_2 N.$$
Because $\log_2(2s) \ge 1 > 0$ and $\log_2(2t) \ge 1 > 0$, the AM–GM inequality yields
$$\log_2(2s)\log_2(2t) \;\le\; \left(\frac{\log_2(2s) + \log_2(2t)}{2}\right)^{\!2} \;\le\; \log_2^2 N.$$
Hence $\mathrm{Size}(f) \le \Psi(s, t) = 2^{2 \log_2(2s)\log_2(2t)} \le 2^{2 \log_2^2 N} = N^{2 \log_2 N}$. $\square$

---

### Corollary 1 (Constructive Decision-Tree Separator & Counterexample Algorithm)

*Let $D$ (size $s \ge 1$) and $E$ (size $t \ge 1$) be any two DNFs of nonempty, satisfiable terms over $x_1, \dots, x_n$ such that $D \land E \equiv 0$. Consider the recursive top-down procedure that, at each node $(D', E')$:*
- *stops with a constant leaf $1$ if $E'$ is empty or $D'$ contains the empty term $\emptyset$,*
- *otherwise stops with a constant leaf $0$ if $D'$ is empty or $E'$ contains the empty term $\emptyset$,*
- *otherwise scans $i \in [n]$ for a variable satisfying $(1)$ and branches on $x_i$ into $(D'|_{x_i = 0}, E'|_{x_i = 0})$ and $(D'|_{x_i = 1}, E'|_{x_i = 1})$.*

*Then exactly one of the following occurs:*
1. *(Separator output.) Every non-terminal node finds a variable $i \in [n]$ satisfying $(1)$, and the procedure outputs a deterministic decision tree $\mathcal{T}$ of size at most $\Psi(s, t) \le 2^{2\log_2^2(s+t)}$ **separating** $D$ and $E$—that is, $D(x) = 1 \implies \mathcal{T}(x) = 1$ and $E(x) = 1 \implies \mathcal{T}(x) = 0$ for all $x \in \{0, 1\}^n$ (equivalently $D \le \mathcal{T} \le \neg E$). In particular, whenever $D \lor E \equiv 1$, this outcome is guaranteed by Lemma 1 and $\mathcal{T}$ computes $D = \neg E$.*
2. *(Counterexample output.) At some non-terminal node $(D', E')$ no variable satisfies $(1)$. Then for the product distribution $\mu_{\vec{\alpha}}$ of Lemma 1—or any rational approximation $\vec{\tilde{\alpha}} \in \prod_{i=1}^n (1 - b_i, a_i) \subseteq (0, 1)^n$—we have $\Pr[D'(X) \lor E'(X) = 0] > 0$, so the method of conditional expectations deterministically finds (in $O(n(|D'| + |E'|))$ real-RAM or rational operations once the biases are computed, using incremental per-term probability-weight updates) an assignment to the remaining variables (extending the current path restriction) with $D(x^*) = E(x^*) = 0$, certifying $D \lor E \not\equiv 1$.*

**Proof.**
Disjointness ($D' \land E' \equiv 0$) and satisfiability of every surviving term are preserved by every variable restriction. Consequently, at any node $(D', E')$, if $D'$ contains the empty term $\emptyset$ then $E'$ must be empty (and symmetrically, if $E'$ contains $\emptyset$ then $D'$ must be empty). Moreover, after branching at a non-terminal node $(D', E')$ on a variable $i$ satisfying $(1)$, the two empty-DNF stopping conditions $D'_0 = \emptyset$ and $E'_0 = \emptyset$ can never trigger simultaneously: $p_i^+ = q_i^+ = 1$ would force $p_i^- = q_i^- = 0$ (by satisfiability of terms), making $(2s')^{-q_i^-}(2t')^{-p_i^-} = 1$ and the left-hand side of $(1)$ strictly greater than $1$, a contradiction (and symmetrically for $x_i = 1$). Thus every leaf labeled $1$ has $E' \equiv 0$, every leaf labeled $0$ has $D' \equiv 0$, and whenever every non-terminal node finds a split variable $i$ satisfying $(1)$:
- the output tree $\mathcal{T}$ satisfies $D \le \mathcal{T} \le \neg E$ on $\{0, 1\}^n$ (and when $D \lor E \equiv 1$, we have $\neg E \le D$, forcing $\mathcal{T} \equiv D \equiv \neg E$), and
- the exact same strong induction on $s' + t'$ as in Theorem 1 (using $p_i^+ + q_i^+ > 0$, $p_i^- + q_i^- > 0$, Lemma 2(2), and $(1)$, which do not require $D \lor E \equiv 1$) bounds the leaf count of $\mathcal{T}$ by $\Psi(s, t) \le 2^{2\log_2^2(s+t)}$.

Conversely, if at some non-terminal node $(D', E')$ (with $s' = |D'| \ge 1$, $t' = |E'| \ge 1$, nonempty satisfiable terms, and $D' \land E' \equiv 0$) no $i \in [n]$ satisfies $(1)$, then $a_i + b_i > 1$ for every $i \in [n]$. Since $a_i, b_i \in (0, 1]$, we have $0 \le 1 - b_i < a_i \le 1$, so any bias vector $\vec{\tilde{\alpha}}$ with $\tilde{\alpha}_i \in (1 - b_i, a_i)$ (in particular $\alpha_i = \frac{a_i}{a_i + b_i}$, or any rational $\tilde{\alpha}_i$ in that nonempty open interval) lies in $(0, 1)^n$ and satisfies $\tilde{\alpha}_i < a_i$ and $1 - \tilde{\alpha}_i < b_i$. By the proof of Lemma 1,
$$\mathbb{E}_{X \sim \mu_{\vec{\tilde{\alpha}}}}\!\left[\sum_{T \in D'} T(X) + \sum_{S \in E'} S(X)\right] \;<\; s' \cdot \frac{1}{2s'} + t' \cdot \frac{1}{2t'} \;=\; 1.$$
Because $\sum_{T \in D'} T(x) + \sum_{S \in E'} S(x)$ is a nonnegative integer for every $x$, fixing the free variables sequentially to minimize the conditional expectation preserves the strict inequality $< 1$ at every step and terminates at an assignment $x^*$ with $\sum_{T \in D'} T(x^*) + \sum_{S \in E'} S(x^*) = 0$, i.e. $D'(x^*) = E'(x^*) = 0$ (hence $D(x^*) = E(x^*) = 0$ when combined with the path restriction). Maintaining each live term's conditional probability weight incrementally—updating only terms mentioning the variable currently being fixed—evaluates both branches and updates the weights in $O(1)$ operations per literal occurrence, for $O(n(|D'| + |E'|))$ arithmetic operations in total. Finally, if $D \lor E \equiv 1$, then restriction preserves $D' \lor E' \equiv 1$, so Lemma 1 guarantees that the counterexample branch never occurs. $\square$

---

## 4. Bonus Application: $m^{O(\log m)}$ Simulation of `Hitting` by Tree-Like Resolution

Following Filmus–Hirsch–Riazanov–Smal–Vinyals (`arXiv:2302.06241v2`, §2.2 & §4.1), a CNF formula $H = \bigwedge_{r=1}^m C_r$ is a **hitting formula** if every two distinct clauses $C_r, C_{r'}$ contain a complementary literal pair (so their falsifying subcubes $T_r := \neg C_r$ are pairwise disjoint). Assume without loss of generality that no clause $C_r$ is tautological (so each $T_r$ is satisfiable). When $H$ is unsatisfiable, the subcubes $T_1, \dots, T_m$ partition $\{0, 1\}^n$. The **falsified-clause search problem** $\mathrm{Search}(H)$ asks, given $x \in \{0, 1\}^n$, to output an index $r \in [m]$ such that $C_r(x) = 0$ (equivalently, $T_r(x) = 1$). Let $\mathrm{Size}_{\mathrm{search}}(H)$ be the minimum number of leaves in a deterministic decision tree solving $\mathrm{Search}(H)$; as is standard (`arXiv:2302.06241v2` §4.1–4.2), a decision tree with $L$ leaves for $\mathrm{Search}(H)$ directly yields a tree-like resolution (`tl-Res`) refutation of $H$ with at most $L$ axiom leaves (and at most $2L - 1$ total nodes).

### Theorem 2 (Resolving the Open Question of `arXiv:2302.06241v2`, §4.1 L1265)

*Every unsatisfiable hitting formula $H = \bigwedge_{r=1}^m C_r$ of $m \ge 1$ non-tautological clauses satisfies*
$$\mathrm{Size}_{\mathrm{search}}(H) \;\le\; \Phi_H(m) \;:=\; \begin{cases} 1 & \text{if } m = 1, \\ 2^{\log_2^2(2m)} & \text{if } m \ge 2. \end{cases}$$
*Consequently, every `Hitting` refutation of size $m \ge 1$ of an arbitrary CNF $F$ converts into a weakening-free tree-like resolution (`tl-Res`) refutation of $F$ with at most $\Phi_H(m)$ axiom leaves, at most $2 \Phi_H(m) - 1 \le 2 \cdot 2^{\log_2^2(2m)} - 1$ total clauses, and at most $(m - 1)(2\Phi_H(m) - 1)$ total literal occurrences ($= m^{O(\log m)}$ for $m \ge 2$), improving the $O(2^{2\log^3 m})$ simulation of `arXiv:2302.06241v2` Theorem 4.2.*

**Proof.**
We proceed by strong induction on $m \ge 1$.

- **Base case ($m = 1$).** An unsatisfiable 1-clause formula must have $C_1 = \bot$ (empty clause), so a single leaf labeled $1$ solves $\mathrm{Search}(H)$: $\mathrm{Size}_{\mathrm{search}}(H) = 1 = \Phi_H(1)$.

- **Inductive step ($m \ge 2$).** Write $T_r := \neg C_r$ ($r \in [m]$). Each $T_r$ is satisfiable and also nonempty (since $C_r$ must conflict with $C_{r'}$ for $r' \neq r$), so $n \ge 1$. For each $i \in [n]$, set
  $$p_i^+ := \frac{|\{r \in [m] : x_i \in T_r\}|}{m}, \qquad p_i^- := \frac{|\{r \in [m] : \bar{x}_i \in T_r\}|}{m}.$$
  **Claim:** *There exists $i \in [n]$ such that*
  $$(2m)^{-p_i^+} + (2m)^{-p_i^-} \;\le\; 1. \tag{8}$$
  *Proof of Claim.* Suppose $(2m)^{-p_i^+} + (2m)^{-p_i^-} > 1$ for all $i \in [n]$. Set $a_i := (2m)^{-p_i^-}$, $b_i := (2m)^{-p_i^+}$, and $\alpha_i := \frac{a_i}{a_i + b_i} \in (0, 1)$, so $\alpha_i < (2m)^{-p_i^-}$ and $1 - \alpha_i < (2m)^{-p_i^+}$. Under independent $X_i \sim \mathrm{Bernoulli}(\alpha_i)$, for each $r \in [m]$ the term $T_r$ is nonempty and conflicts with all $m - 1$ other terms $T_{r'}$ ($r' \neq r$), so
  $$\sum_{i \in T_r^+} p_i^- + \sum_{i \in T_r^-} p_i^+ \;=\; \frac{1}{m} \sum_{r' \neq r} \big(|T_r^+ \cap T_{r'}^-| + |T_r^- \cap T_{r'}^+|\big) \;\ge\; \frac{m - 1}{m}.$$
  Therefore
  $$\Pr[T_r(X) = 1] \;=\; \left(\prod_{i \in T_r^+} \alpha_i\right)\!\left(\prod_{i \in T_r^-} (1 - \alpha_i)\right) \;<\; (2m)^{-(m-1)/m} \;=\; \frac{(2m)^{1/m}}{2m}.$$
  For every integer $m \ge 2$, we have $2m \le 2^m$ (for $m = 2$: $4 \le 4$; inductively $2(m+1) = 2m + 2 \le 2^m + 2^m = 2^{m+1}$), hence $(2m)^{1/m} \le 2$ and $\Pr[T_r(X) = 1] < \frac{2}{2m} = \frac{1}{m}$. Summing over $r \in [m]$ and using $\bigvee_{r=1}^m T_r \equiv 1$ gives $1 \le \sum_{r=1}^m \Pr[T_r(X) = 1] < m \cdot \frac{1}{m} = 1$, a contradiction. This proves $(8)$.

  Fix $i \in [n]$ satisfying $(8)$. Necessarily $p_i^+ > 0$ and $p_i^- > 0$ (if either were $0$, the other term in $(8)$ would be $\le 0$, impossible). Restricting $H$ to $x_i = 0$ (keeping all clauses whose falsifying term $T_r$ omits $x_i$, with $\bar{x}_i$ deleted from $T_r$) produces an unsatisfiable CNF $H_0$ of $m_0 := (1 - p_i^+)m$ non-tautological clauses, with $1 \le m_0 < m$ (as $H_0$ is unsatisfiable and $p_i^+ > 0$). Moreover, $H_0$ remains a hitting formula: any two distinct surviving terms $T_r, T_{r'}$ both omitted $x_i$, so they could not have conflicted on $x_i$ and therefore still conflict on some variable $j \neq i$ after deleting $\bar{x}_i$. Symmetrically, $H_1 := H|_{x_i = 1}$ is an unsatisfiable hitting formula of $m_1 := (1 - p_i^-)m$ non-tautological clauses with $1 \le m_1 < m$.

  We check $\Phi_H(m_0) \le (2m)^{-p_i^+}\Phi_H(m)$. Set $\alpha := \log_2(2m) \ge 2$.
  - If $m_0 = 1$, then $\log_2 \Phi_H(m) - \log_2 \Phi_H(1) = \alpha^2 \ge \alpha \ge p_i^+ \alpha$ (since $\alpha \ge 2 > 1$ and $p_i^+ \le 1$).
  - If $m_0 \ge 2$, set $\alpha_0 := \log_2(2m_0) \ge 2$. Since $\alpha - \alpha_0 = -\log_2(1 - p_i^+) \ge p_i^+$ (as in Lemma 2) and $\alpha + \alpha_0 > \alpha$, we have $\alpha^2 - \alpha_0^2 = (\alpha - \alpha_0)(\alpha + \alpha_0) \ge p_i^+ \alpha$.

  Hence $\Phi_H(m_0) \le (2m)^{-p_i^+}\Phi_H(m)$, and symmetrically $\Phi_H(m_1) \le (2m)^{-p_i^-}\Phi_H(m)$. Querying $x_i$ at the root and applying the induction hypothesis to $H_0$ and $H_1$ yields
  $$\mathrm{Size}_{\mathrm{search}}(H) \;\le\; \mathrm{Size}_{\mathrm{search}}(H_0) + \mathrm{Size}_{\mathrm{search}}(H_1) \;\le\; \Phi_H(m_0) + \Phi_H(m_1) \;\le\; \big((2m)^{-p_i^+} + (2m)^{-p_i^-}\big)\Phi_H(m) \;\le\; \Phi_H(m).$$
  Finally, let $H$ be any `Hitting` refutation of size $m \ge 1$ of an arbitrary CNF $F$ (Definition 2.3 of `arXiv:2302.06241v2`: $H$ is an unsatisfiable hitting formula such that every clause $C \in H$ has a strengthening $C' \subseteq C$ in $F$). Deleting any tautological clauses from $H$ yields an unsatisfiable hitting formula $H'$ of $1 \le m' \le m$ non-tautological clauses, so the recursion above produces a decision tree $\mathcal{T}$ solving $\mathrm{Search}(H')$ with $L \le \Phi_H(m') \le \Phi_H(m)$ leaves and depth at most $m' - 1 \le m - 1$ (since $m$ decreases strictly at every branch). Replacing each leaf label $C_r \in H'$ by its strengthening $C'_r \subseteq C_r$ in $F$ solves $\mathrm{Search}(F)$ (as $C_r(x) = 0 \implies C'_r(x) = 0$), and every literal of $C'_r$ (and of $C_r$) must be falsified by the root-to-leaf partial assignment $\rho_v$, so $|C'_r| \le |\rho_v| \le m - 1$. Converting this tree bottom-up into a tree-like resolution refutation (at each internal node querying $x_i$, resolving $D_0 \lor x_i$ from the $x_i = 0$ child and $D_1 \lor \bar{x}_i$ from the $x_i = 1$ child when both sub-derivations contain $x_i$ and $\bar{x}_i$ respectively, or reusing whichever sub-derivation already omits the queried variable) yields a weakening-free `tl-Res` refutation of $F$ with at most $L \le \Phi_H(m)$ axiom leaves, at most $2L - 1 \le 2\Phi_H(m) - 1 \le 2 \cdot 2^{\log_2^2(2m)} - 1$ total clauses, and clause width at most $m - 1$ at every node—hence at most $(m - 1)(2\Phi_H(m) - 1)$ total literal occurrences ($= m^{O(\log m)}$ for $m \ge 2$). $\square$

---

## 5. Exact Mechanical Verification

The companion verification script [`verify.py`](verify.py) (pure Python stdlib, strictly zero floats, zero complex numbers, zero `ast.Div` `/` operators, `-W error`-clean) mechanically checks all core lemmas, analytic inequalities, and constructive algorithms using exact integer and `Fraction` arithmetic:
1. **AST self-audit:** confirms zero float/complex literals, zero `ast.Div` (`/`), zero forbidden modules.
2. **Exact rational/integer certification of all analytic inequalities:** $1 - z \le 2^{-z}$ on a fine rational grid, $2m \le 2^m$ for $2 \le m \le 200$, exact AM–GM bound $4st \le (s+t)^2$, and Lemma 2's potential-drop inequality certified via exact binary-integer logarithm intervals over all $(s, t, s', t')$ with $1 \le s, t \le 20$.
3. **Exhaustive $n = 3$ certification:** runs the zero-float constructive decision-tree algorithm (with exact integer certificates $P_0 + P_1 \le Q$ for Lemma 1 at every internal node) on all $256$ Boolean functions on $3$ variables, verifying exact truth-table agreement and exact integer bounds $\mathrm{leaves} \le \Psi(s, t) \le 2^{2\log_2^2 N}$.
4. **Random $n = 4, 5$, symmetric functions, and Kushilevitz ($n = 6$):** exact decision-tree construction, exact Lemma 1 integer certificates, and full truth-table verification.
5. **Classical `TR97-023` lower-bound & hard families:** Iterated $\mathrm{NAND}_2$ ($h = 1, 2, 3, 4$, up to $n = 16$, verified on all $65{,}536$ inputs, plus exact `Fraction` computation of the Fourier $L_1$-norm $\|\widehat{G_h}\|_1$ matching the lower bound), Iterated $\mathrm{Maj}_3$ ($n = 3, 9$), and imbalanced $\mathrm{Tribes}_{m, w}$.
6. **Edge cases, $n$-invariance, & Corollary 1:** constant functions ($n = 0, 1, 3$), contradictory/duplicate/non-minimal DNF inputs, $n = 100$ dummy-variable invariance (verifying identical tree size independent of $n$), and Corollary 1's exact `Fraction` conditional-expectations counterexample finder on disjoint non-covering $k \times k$ row-vs-column DNFs ($k = 3, 4$).
7. **Theorem 2 (`Hitting` $\to$ `tl-Res`) certification:** exact integer certificates for $(8)$, full decision-tree construction, bottom-up tree-like resolution refutation construction and rule-by-rule verification of $\bot$, and exact bound $\text{leaves} \le 2^{\log_2^2(2m)}$ on irreducible subcube partitions (`windmill_3`, twisted $4$-cube and $5$-cube partitions, and composed `windmill_3` $\circ$ $\oplus_2$).

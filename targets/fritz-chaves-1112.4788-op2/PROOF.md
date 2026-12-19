# Counterexample to Fritz–Chaves Open Problem 5 (`arXiv:1112.4788v2`, Section VIII)

## Problem Statement

Primary source: Tobias Fritz and Rafael Chaves, *Entropic Inequalities and Marginal Problems*, `arXiv:1112.4788v2` (`cs.IT`, Sep 2012; *IEEE Trans. Inf. Theory* 59(2):803–817, 2013), `entropic_ineqs_marginal_20120924.tex`, Definitions 2.1–2.2, Definitions 3.2/3.4/3.6, and Section VIII (*Open problems*), Problem 5 (L905).

Given a marginal scenario $\mathcal{M}$ on $[n]$ (a nonempty downward-closed family of subsets of $[n]$) and a fixed finite outcome set $\Omega$ for each variable $A_i$ ($i \in [n]$), a **marginal model** $P_{\mathcal{M}} = (P_S)_{S \in \mathcal{M}}$ specifies a probability distribution $P_S$ on $\Omega^S$ for each $S \in \mathcal{M}$ satisfying compatibility: $P_S|_{S'} = P_{S'}$ whenever $S' \subseteq S \in \mathcal{M}$. These marginal models form a convex polytope $\mathcal{P}(\mathcal{M}, \Omega)$.

A **polymatroid** on $[n]$ is a function $f : 2^{[n]} \to \mathbb{R}$ satisfying $f(\emptyset) = 0$, $f(S) \ge 0$, monotonicity ($f(S) \le f(T)$ for $S \subseteq T$), and submodularity ($f(S \cap T) + f(S \cup T) \le f(S) + f(T)$ for all $S, T \subseteq [n]$). The Shannon-entropy **partial polymatroid** associated to $P_{\mathcal{M}}$ is $f_{\mathcal{M}}(S) := H(A_S)$ ($S \in \mathcal{M}$), where $H(P) := -\sum_x P(x) \log_2 P(x)$ (with $0 \log_2 0 = 0$; any base $b > 1$ merely rescales $f_{\mathcal{M}}$ by $\log_b 2 > 0$). It is **non-contextual** if there exists a polymatroid $f : 2^{[n]} \to \mathbb{R}$ with $f(S) = f_{\mathcal{M}}(S)$ for all $S \in \mathcal{M}$, and **contextual** otherwise.

Fritz and Chaves ask (Section VIII, Problem 5, L905):

> Upon fixing a finite set of possible outcomes for each variable, the marginal models in a given marginal scenario form a convex polytope. All the examples we have found so far~\cite{ent_approach} have the property that taking entropies of an extreme point of this polytope maps it to a non-contextual partial polymatroid. Is this always the case?

---

## Theorem 1 (Disproof)

The answer is **no**. There exist a marginal scenario $\mathcal{M}$ on $n = 4$ variables with common finite outcome set $\Omega = \{0, 1, 2\}$ and an extreme point $P_{\mathcal{M}}$ of the marginal-model polytope $\mathcal{P}(\mathcal{M}, \Omega)$ (in fact with full single-variable marginal support $P_i(a) > 0$ for every $i \in \{0, 1, 2, 3\}$ and every $a \in \{0, 1, 2\}$) whose Shannon-entropy partial polymatroid $f_{\mathcal{M}}$ is **contextual**.

### Construction

Take $n = 4$ variables $A_0, A_1, A_2, A_3$ taking values in $\Omega = \{0, 1, 2\}$, and let $\mathcal{M} := \{S \subseteq \{0, 1, 2, 3\} : |S| \le 2\}$ be the $K_4^{(2)}$ marginal scenario (all subsets of size at most $2$, clearly downward closed).

Define the six pairwise distributions $P_{ij}$ ($0 \le i < j \le 3$) on $\Omega^2$ as follows (all unlisted entries are $0$):

1. **$P_{01}$:** uniform on four pairs,
   $$P_{01}(0, 0) = P_{01}(1, 1) = P_{01}(1, 2) = P_{01}(2, 0) = \frac{1}{4}.$$
2. **$P_{02}$** (deterministic relation $A_2 = A_0$):
   $$P_{02}(0, 0) = \frac{1}{4}, \qquad P_{02}(1, 1) = \frac{1}{2}, \qquad P_{02}(2, 2) = \frac{1}{4}.$$
3. **$P_{12}$** (deterministic relation $A_2 \equiv A_1 + 1 \pmod 3$):
   $$P_{12}(0, 1) = \frac{1}{2}, \qquad P_{12}(1, 2) = \frac{1}{4}, \qquad P_{12}(2, 0) = \frac{1}{4}.$$
4. **$P_{03}$** (deterministic relation $A_3 \equiv 2 - A_0 \pmod 3$):
   $$P_{03}(0, 2) = \frac{1}{4}, \qquad P_{03}(1, 1) = \frac{1}{2}, \qquad P_{03}(2, 0) = \frac{1}{4}.$$
5. **$P_{13}$** (deterministic relation $A_3 \equiv A_1 + 1 \pmod 3$):
   $$P_{13}(0, 1) = \frac{1}{2}, \qquad P_{13}(1, 2) = \frac{1}{4}, \qquad P_{13}(2, 0) = \frac{1}{4}.$$
6. **$P_{23}$** (deterministic relation $A_3 = A_2$):
   $$P_{23}(0, 0) = \frac{1}{4}, \qquad P_{23}(1, 1) = \frac{1}{2}, \qquad P_{23}(2, 2) = \frac{1}{4}.$$

Define $P_{\{i\}}$ ($i \in \{0, 1, 2, 3\}$) to be the single-variable marginals listed below, and $P_\emptyset(\text{empty tuple}) = 1$.

---

## Proof

### Step 1: $P_{\mathcal{M}} \in \mathcal{P}(\mathcal{M}, \Omega)$ with full single-variable support
Each $P_{ij}$ is nonnegative and sums to $1$ ($\frac{1}{4}+\frac{1}{4}+\frac{1}{4}+\frac{1}{4} = 1$ for $P_{01}$, and $\frac{1}{4}+\frac{1}{2}+\frac{1}{4} = 1$ for the other five). Computing the row and column marginals of all six pairs:

- $A_0$: from $P_{01}$: $(0:\frac{1}{4},\; 1:\frac{1}{4}+\frac{1}{4}=\frac{1}{2},\; 2:\frac{1}{4})$; from $P_{02}$: $(\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$; from $P_{03}$: $(\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$.
- $A_1$: from $P_{01}$: $(0:\frac{1}{4}+\frac{1}{4}=\frac{1}{2},\; 1:\frac{1}{4},\; 2:\frac{1}{4})$; from $P_{12}$: $(\frac{1}{2}, \frac{1}{4}, \frac{1}{4})$; from $P_{13}$: $(\frac{1}{2}, \frac{1}{4}, \frac{1}{4})$.
- $A_2$: from $P_{02}$: $(\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$; from $P_{12}$: $(0:\frac{1}{4},\; 1:\frac{1}{2},\; 2:\frac{1}{4})$; from $P_{23}$: $(\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$.
- $A_3$: from $P_{03}$: $(0:\frac{1}{4},\; 1:\frac{1}{2},\; 2:\frac{1}{4})$; from $P_{13}$: $(0:\frac{1}{4},\; 1:\frac{1}{2},\; 2:\frac{1}{4})$; from $P_{23}$: $(\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$.

Every single-variable marginal is consistent across all three pairs containing it, and assigns strictly positive probability ($\frac{1}{4}$ or $\frac{1}{2}$) to every outcome in $\Omega = \{0, 1, 2\}$.

### Step 2: $P_{\mathcal{M}}$ is an extreme point of $\mathcal{P}(\mathcal{M}, \Omega)$
Suppose $P_{\mathcal{M}} = \lambda Q_{\mathcal{M}} + (1 - \lambda) R_{\mathcal{M}}$ for some $Q_{\mathcal{M}}, R_{\mathcal{M}} \in \mathcal{P}(\mathcal{M}, \Omega)$ and $0 < \lambda < 1$. We show that $Q_{\mathcal{M}} = P_{\mathcal{M}}$ (and symmetrically $R_{\mathcal{M}} = P_{\mathcal{M}}$).

Because all entries of $Q_{ij}$ and $R_{ij}$ are nonnegative and $\lambda, 1 - \lambda > 0$, every pair $(a, b) \in \Omega^2$ with $P_{ij}(a, b) = 0$ must satisfy $Q_{ij}(a, b) = 0$. Let
$$x := Q_{01}(0, 0), \qquad y := Q_{01}(1, 1), \qquad z := Q_{01}(1, 2), \qquad w := Q_{01}(2, 0),$$
so $x + y + z + w = 1$, and the single-variable marginals of $Q_{\mathcal{M}}$ satisfy
$$Q_{\{0\}} = (x,\; y + z,\; w), \qquad Q_{\{1\}} = (x + w,\; y,\; z).$$
Because the remaining five pairs of $Q_{\mathcal{M}}$ are supported inside the graphs of the five deterministic bijections defining $P_{02}, P_{12}, P_{03}, P_{13}, P_{23}$, marginal compatibility immediately determines every nonzero entry of those five pairs from $Q_{\{0\}}, Q_{\{1\}}$ and enforces:
1. From $Q_{02}$ ($A_2 = A_0$): $Q_{\{2\}} = Q_{\{0\}} = (x,\; y + z,\; w)$.
2. From $Q_{12}$ ($A_2 \equiv A_1 + 1 \pmod 3$): $Q_{\{2\}}(0) = Q_{\{1\}}(2)$ gives $x = z$, and $Q_{\{2\}}(2) = Q_{\{1\}}(1)$ gives $w = y$.
3. From $Q_{03}$ ($A_3 \equiv 2 - A_0 \pmod 3$): $Q_{\{3\}}(0) = Q_{\{0\}}(2) = w$.
4. From $Q_{23}$ ($A_3 = A_2$): $Q_{\{3\}}(0) = Q_{\{2\}}(0) = x$.

Comparing (3) and (4) yields $w = x$. Together with $x = z$ and $w = y$, we obtain $x = y = z = w$. Normalization $x + y + z + w = 1$ gives $x = y = z = w = \frac{1}{4}$, so $Q_{01} = P_{01}$, and hence $Q_{\{i\}} = P_{\{i\}}$ for all $i \in \{0, 1, 2, 3\}$. Each remaining pair $Q_{ij}$ is supported on a bijection graph, so its nonzero entries are uniquely determined by its marginal $Q_{\{i\}} = P_{\{i\}}$, giving $Q_{ij} = P_{ij}$ for all $0 \le i < j \le 3$. Thus $Q_{\mathcal{M}} = P_{\mathcal{M}}$ (and identically $R_{\mathcal{M}} = P_{\mathcal{M}}$), proving that $P_{\mathcal{M}}$ is an extreme point of $\mathcal{P}(\mathcal{M}, \Omega)$.

### Step 3: The entropy partial polymatroid $f_{\mathcal{M}}$ is contextual
Compute the Shannon entropies (in bits, $\log_2$):
- $f_{\mathcal{M}}(\{2\}) = H\!\left(\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4}\right) = \tfrac{1}{4}\cdot 2 + \tfrac{1}{2}\cdot 1 + \tfrac{1}{4}\cdot 2 = \tfrac{3}{2}$,
- $f_{\mathcal{M}}(\{0, 2\}) = H\!\left(\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4}\right) = \tfrac{3}{2}$,
- $f_{\mathcal{M}}(\{1, 2\}) = H\!\left(\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4}\right) = \tfrac{3}{2}$,
- $f_{\mathcal{M}}(\{0, 1\}) = H\!\left(\tfrac{1}{4}, \tfrac{1}{4}, \tfrac{1}{4}, \tfrac{1}{4}\right) = 4 \cdot \tfrac{1}{4}\cdot 2 = 2$.

Suppose for contradiction that there exists a polymatroid $f : 2^{\{0, 1, 2, 3\}} \to \mathbb{R}$ such that $f(S) = f_{\mathcal{M}}(S)$ for all $S \in \mathcal{M}$. By monotonicity applied to $\{0, 1\} \subseteq \{0, 1, 2\}$ and submodularity applied to $S = \{0, 2\}$ and $T = \{1, 2\}$ (so $S \cap T = \{2\}$ and $S \cup T = \{0, 1, 2\}$),
$$f(\{0, 1\}) \le f(\{0, 1, 2\}) \le f(\{0, 2\}) + f(\{1, 2\}) - f(\{2\}).$$
Substituting the values of $f_{\mathcal{M}}$ yields
$$2 \le \frac{3}{2} + \frac{3}{2} - \frac{3}{2} = \frac{3}{2},$$
a contradiction (violating the $3$-cycle Shannon-type inequality by $\frac{1}{2}$ bit, or $\frac{1}{2}\log_b 2 > 0$ in any logarithm base $b > 1$). Hence $f_{\mathcal{M}}$ is a contextual partial polymatroid. $\square$

*(Remark: This example also shows that even a 4-variable binary-entropy-like cycle violation occurs at a rational extreme point with denominator $4$: in fact, the pairs $\{P_{01}, P_{02}, P_{12}\}$ alone already violate the 3-cycle inequality $H(A_0, A_1) + H(A_2) \le H(A_0, A_2) + H(A_1, A_2)$ by $\frac{1}{2}$ bit, while the fourth variable $A_3$ removes the single degree of freedom $x - w$ to make $P_{\mathcal{M}}$ an extreme point of $\mathcal{P}(K_4^{(2)}, \{0,1,2\})$. Indeed, $A_3$ can even be made binary via $A_3 = \mathbf{1}[A_0 = 2] = \mathbf{1}[A_1 = 1] = \mathbf{1}[A_2 = 0]$, since the same three constraints force $x = z$, $w = y$, and $w = x$.)*

---

## Exact Verification

`verify.py` (pure Python stdlib, exact `Fraction` arithmetic — zero floating point) verifies:
1. All six pairwise distributions $P_{ij}$ are nonnegative, sum to $1$, and agree on all single-variable marginals $P_{\{i\}}$ (each strictly positive on all of $\{0, 1, 2\}$);
2. The homogeneous compatibility + normalization system restricted to the $19$-element support $\operatorname{supp}(P_{\mathcal{M}})$ has exact rank $19/19$ over $\mathbb{Q}$ (Gaussian elimination with `Fraction`), certifying that $P_{\mathcal{M}}$ is the unique element of $\mathcal{P}(\mathcal{M}, \Omega)$ supported in $\operatorname{supp}(P_{\mathcal{M}})$, hence an extreme point;
3. Exact equality of the Shannon entropies $H(A_2) = H(A_0, A_2) = H(A_1, A_2) = \frac{3}{2}$ and $H(A_0, A_1) = 2$ (computing $\log_2$ of exact powers of $2$ via `Fraction` exponents only, zero floats!), verifying the exact $+\frac{1}{2}$-bit violation of $f(\{0, 1\}) + f(\{2\}) \le f(\{0, 2\}) + f(\{1, 2\})$;
4. Direct verification that $f_{\mathcal{M}}$ itself satisfies all partial-polymatroid axioms (nonnegativity, monotonicity, and submodularity for all $S, T \in \mathcal{M}$ with $S \cup T \in \mathcal{M}$, with $H(A_i) = \frac{3}{2}$ for all $i$ and $H(A_i, A_j) = \frac{3}{2}$ except $H(A_0, A_1) = 2$), and that the binary-$A_3$ remark variant also has full column rank $19/19$ over $\mathbb{Q}$,

printing `PASS`.

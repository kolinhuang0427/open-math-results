# Exact $\exists\mathbb{R}$-Completeness of Conditional Upper Probability Logic

> **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4.

This document resolves the **complexity question** posed by Joseph Y. Halpern and Riccardo Pucella in *A Logic for Reasoning about Upper Probabilities*, *Journal of Artificial Intelligence Research* **17** (2002), pp. 57–81 (`doi:10.1613/jair.985`), §6 p. 68: adding primitive conditional upper probability terms $l(\phi \mid \psi)$ to the linear upper probability logic $\mathcal{L}^{\mathrm{QU}}$ increases the complexity of satisfiability from **`NP`-complete** (Theorem 5.2, p. 67; Theorem 5.1 is the polynomial small-model theorem) to **$\exists\mathbb{R}$-complete**.

---

## 1. Definitions, Semantics, and Statement

Fix a countable set $\Phi_0 = \{p_1, p_2, \dots\}$ of primitive propositions and propositional formulas $\Phi$ built from $\Phi_0$ and constants $\top, \bot$ using $\wedge, \neg$. Define the **conditional upper probability logic** $\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}$ as the extension of Halpern–Pucella's $\mathcal{L}^{\mathrm{QU}}$ (§3, p. 62; §5, p. 67) with primitive likelihood terms $l(\phi \mid \psi)$ ($\phi, \psi \in \Phi$):
- **Basic terms:** $\theta_1 l(\phi_1 \mid \psi_1) + \dots + \theta_r l(\phi_r \mid \psi_r)$ with $\theta_i \in \mathbb{Q}$ encoded in binary (unconditional $l(\phi)$ abbreviates $l(\phi \mid \top)$).
- **Basic likelihood formulas:** $t \ge \alpha$ with $\alpha \in \mathbb{Q}$ encoded in binary.
- **Formulas:** Boolean combinations (via $\wedge, \neg$) of basic likelihood formulas, hence supporting $<, >, =, \le, \ge$ as abbreviations.

An **upper probability structure** is a tuple $M = (\Omega, \Sigma, \mathcal{P}, \pi)$ where $(\Omega, \Sigma)$ is a measurable space, $\mathcal{P}$ is a nonempty set of probability measures on $(\Omega, \Sigma)$, and $\pi : \Omega \to (\Phi_0 \to \{0, 1\})$ makes $[[\phi]]_M := \{w \in \Omega : \pi(w) \models \phi\} \in \Sigma$ for every $\phi \in \Phi$. (Because Lemma 1 produces a finite model on a finite power set $2^{\Omega'}$, requiring countable additivity versus finite additivity makes no difference to the theorem.)

For $\phi, \psi \in \Phi$, write $\mathcal{P}^*(E) := \sup_{\mu \in \mathcal{P}} \mu(E)$ and $\mathcal{P}_*(E) := \inf_{\mu \in \mathcal{P}} \mu(E)$. When $\mathcal{P}^*([[\psi]]_M) > 0$, we use the **regular extension** semantics:
$$\mathcal{P}^*(\phi \mid \psi) := \sup_{\substack{\mu \in \mathcal{P} \\ \mu([[\psi]]_M) > 0}} \frac{\mu([[\phi \wedge \psi]]_M)}{\mu([[\psi]]_M)} \in [0, 1].$$
When $\mathcal{P}^*([[\psi]]_M) = 0$ (no $\mu \in \mathcal{P}$ assigns positive mass to $[[\psi]]_M$), our theorem holds under **all three** standard conventions:
- **(C1) `default 1`:** $l(\phi \mid \psi)$ evaluates to $1$;
- **(C0) `default 0`:** $l(\phi \mid \psi)$ evaluates to $0$;
- **(CU) `undefined ⇒ false`:** any atomic inequality containing $l(\phi \mid \psi)$ evaluates to `false`.

*(Remark on Walley's natural extension vs. regular extension.)* Regular extension defines $\mathcal{P}^*(\phi \mid \psi)$ whenever $\mathcal{P}^*(\psi) > 0$, whereas Walley's natural extension assigns $1$ whenever $\mathcal{P}_*(\psi) = 0$ (even if $\mathcal{P}^*(\psi) > 0$). Here we analyze regular extension (the direct supremum analogue of conditional probability over $\mathcal{P}$). Note, however, that on every hard instance constructed in §3, $\mathcal{P}_*(c_m) = \mathcal{P}^*(c_m) \ge \frac{1}{16K} > 0$, so regular extension, the generalized Bayes rule, Walley's natural extension, and all three zero-conditioning conventions (C1), (C0), and (CU) coincide on the hardness reduction.

**Theorem 1.** *Under each of (C1), (C0), and (CU), the satisfiability problem $\mathrm{SAT}(\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}})$ is **$\exists\mathbb{R}$-complete**, whether $\mathcal{P}$ ranges over arbitrary nonempty sets, convex-closed sets, finite sets, or singleton sets $\{\mu\}$ of probability measures. Moreover, $\exists\mathbb{R}$-hardness already holds for conjunctions of non-strict linear equalities and inequalities in which every conditioning event satisfies $\mathcal{P}_*([[\psi]]_M) = \mathcal{P}^*([[\psi]]_M) \ge \frac{1}{16K} > 0$ (so all conventions above agree).*

### Related Work
For **precise** (single-measure) conditional probability logic, Fagin, Halpern, & Megiddo (1990) initiated complexity analysis of linear probability logics; $\exists\mathbb{R}$-completeness results for precise conditional/comparative/polynomial probability logics were established by Mossé, Ibeling, & Icard (*Is Causal Reasoning Harder than Probabilistic Reasoning?*, *The Review of Symbolic Logic*, `arXiv:2111.13936v3`) and van der Zander, Bläser, & Liśkiewicz (*The Hardness of Reasoning about Probabilities and Causality*, *IJCAI 2023*, pp. 5730–5738, `doi:10.24963/ijcai.2023/636`, `arXiv:2305.09508`). Those works treat single probability measures $\mu$ rather than sets $\mathcal{P}$ with primitive conditional upper probability operators $l(\phi \mid \psi)$.

---

## 2. Membership in $\exists\mathbb{R}$ via Unnormalized-LP Attainment

**Lemma 1 (Exact Finite-Measure Attainment & $O(k^2)$ Small-Model Theorem).** *Let $f \in \mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}$ contain $N$ primitive propositions $\{p_1, \dots, p_N\}$ and $k \ge 0$ distinct conditional likelihood terms $t_1 = l(\phi_1 \mid \psi_1), \dots, t_k = l(\phi_k \mid \psi_k)$. Let $\Omega_0 = \{0, 1\}^N$. Then $f$ is satisfiable in some (possibly infinite, possibly non-compact) upper probability structure $M = (\Omega, \Sigma, \mathcal{P}, \pi)$ if and only if there exist:*
1. *a partition $\{1, \dots, k\} = I \sqcup Z$,*
2. *real numbers $y_1, \dots, y_k \in [0, 1]$ such that $f$ evaluates to `true` under $t_i \mapsto y_i$ for $i \in I$ and the chosen zero-conditioning convention ((C1), (C0), or (CU)) for $j \in Z$ (with $y_j = 1$ under (C1), $y_j = 0$ under (C0), or arbitrary $y_j \in [0, 1]$ under (CU)),*
3. *if $I = \emptyset$ (including $k = 0$), at least one assignment $\alpha_0 \in \Omega_0$ such that $\alpha_0 \not\models \psi_j$ for all $j \in Z$,*
4. *if $I \neq \emptyset$, for each $i \in I$ a nonnegative vector $x_i \in \mathbb{R}_{\ge 0}^{\Omega_0}$ with support size $|\mathrm{supp}(x_i)| \le |I| + 1 \le k + 1$ such that:*
   - *(a) $x_i([[\psi_i]]_0) = 1$, where $x([[E]]_0) := \sum_{\alpha \in \Omega_0,\, \alpha \models E} x(\alpha)$,*
   - *(b) $x_i([[\phi_i \wedge \psi_i]]_0) = y_i$,*
   - *(c) $x_i([[\psi_j]]_0) = 0$ for all $j \in Z$,*
   - *(d) $x_i([[\phi_m \wedge \psi_m]]_0) - y_m \, x_i([[\psi_m]]_0) \le 0$ for all $m \in I$.*

*In particular, any satisfiable $f$ has a finite model $(\Omega', 2^{\Omega'}, \mathcal{P}', \pi')$ with $|\mathcal{P}'| \le \max(1, |I|) \le \max(1, k)$ and $|\Omega'| \le \max(1, |I|(|I|+1)) \le \max(1, k(k+1))$.*

*Proof.*
**($\Leftarrow$)** If $I = \emptyset$, take $\alpha_0 \in \Omega_0$ falsifying every $\psi_j$ ($j \in Z$) and set $\Omega' = \{\alpha_0\}$, $\mathcal{P}' = \{\delta_{\alpha_0}\}$, $\pi'(\alpha_0) = \alpha_0$. Then $(\mathcal{P}')^*(\psi_j) = 0$ for all $j \in Z$, and condition (2) gives $M' \models f$.

If $I \neq \emptyset$, for each $i \in I$ put $S_i := \sum_{\alpha \in \Omega_0} x_i(\alpha)$. By (a), $S_i \ge x_i([[\psi_i]]_0) = 1 > 0$, so $\mu_i(\alpha) := x_i(\alpha) / S_i$ is a probability measure on $(\Omega_0, 2^{\Omega_0})$. Set $\Omega' := \bigcup_{i \in I} \mathrm{supp}(x_i)$ (so $|\Omega'| \le |I|(|I|+1) \le k(k+1)$) and $\mathcal{P}' := \{\mu_i : i \in I\}$ (nonempty, $|\mathcal{P}'| \le |I| \le k$, restricting each $\mu_i$ to $\Omega'$).
- For every $j \in Z$ and $i \in I$, $\mu_i([[\psi_j]]') = x_i([[\psi_j]]_0) / S_i = 0$ by (c), so $(\mathcal{P}')^*(\psi_j) = 0$.
- For every $i \in I$, $\mu_i([[\psi_i]]') = 1 / S_i > 0$ by (a), so $(\mathcal{P}')^*(\psi_i) > 0$.
- For every $i, m \in I$ with $\mu_i([[\psi_m]]') > 0$, dividing (d) by $x_i([[\psi_m]]_0) > 0$ yields $\mu_i([[\phi_m \wedge \psi_m]]') / \mu_i([[\psi_m]]') \le y_m$, so $(\mathcal{P}')^*(\phi_m \mid \psi_m) \le y_m$.
- For every $i \in I$, (a)–(b) yield $\mu_i([[\phi_i \wedge \psi_i]]') / \mu_i([[\psi_i]]') = y_i$, so $(\mathcal{P}')^*(\phi_i \mid \psi_i) \ge y_i$.
Hence $(\mathcal{P}')^*(\phi_i \mid \psi_i) = y_i$ for all $i \in I$, and condition (2) gives $M' \models f$.

**($\Rightarrow$)** Suppose $M = (\Omega, \Sigma, \mathcal{P}, \pi) \models f$ with $\mathcal{P} \neq \emptyset$. Push forward every $\mu \in \mathcal{P}$ along $w \mapsto \pi(w)|_{\{p_1,\dots,p_N\}} \in \Omega_0$ to obtain a nonempty set $\mathcal{P}_0$ of probability measures on $(\Omega_0, 2^{\Omega_0})$ preserving $\mu([[\theta]])$ for every propositional formula $\theta$ in $f$. Set $Z := \{j \in \{1,\dots,k\} : \mathcal{P}_0^*(\psi_j) = 0\}$, $I := \{1,\dots,k\} \setminus Z$, and $y_i := \mathcal{P}_0^*(\phi_i \mid \psi_i) \in [0, 1]$ for $i \in I$ (with $y_j = 1$ under (C1), $y_j = 0$ under (C0), or $y_j = 0$ under (CU)). Condition (2) holds since $M \models f$.

If $I = \emptyset$, pick any $\mu \in \mathcal{P}_0$. Since $\mu(\bigcup_{j \in Z} [[\psi_j]]_0) \le \sum_{j \in Z} \mu([[\psi_j]]_0) = 0$, some $\alpha_0 \in \Omega_0$ satisfies $\mu(\{\alpha_0\}) > 0$ and $\alpha_0 \not\models \psi_j$ for all $j \in Z$, proving (3).

Now suppose $I \neq \emptyset$, and fix $i \in I$. We do **not** assume the supremum defining $y_i$ is attained by any $\mu \in \mathcal{P}_0$ (it may be approached only by a sequence $\mu_n \in \mathcal{P}_0$ with $\mu_n(\psi_i) \to 0^+$). Set $D := \{\alpha \in \Omega_0 : \alpha \not\models \psi_j \text{ for all } j \in Z\}$, and consider the **unnormalized linear program** over $x \in \mathbb{R}_{\ge 0}^D$:
$$\text{maximize}\quad c_i^T x := x([[\phi_i \wedge \psi_i]]_0)$$
$$\text{subject to}\quad x([[\psi_i]]_0) = 1, \qquad x([[\phi_m \wedge \psi_m]]_0) - y_m \, x([[\psi_m]]_0) \le 0 \quad (m \in I).$$
*(Crucially, the normalization constraint $\sum_{\alpha \in D} x(\alpha) = 1$ is omitted, so rescaled measures stay feasible even as $\mu_n(\psi_i) \to 0^+$.)*
1. **Feasibility:** Every $\mu \in \mathcal{P}_0$ with $\mu(\psi_i) > 0$ vanishes outside $D$ (since $\mathcal{P}_0^*(\psi_j) = 0$ for $j \in Z$). Setting $x_\mu(\alpha) := \mu(\{\alpha\}) / \mu(\psi_i)$ for $\alpha \in D$ gives $x_\mu \ge 0$, $x_\mu([[\psi_i]]_0) = 1$, and for each $m \in I$: if $\mu(\psi_m) = 0$ then $\mu(\phi_m \wedge \psi_m) = 0$ so the constraint reads $0 \le 0$; if $\mu(\psi_m) > 0$ then $\mu(\phi_m \wedge \psi_m)/\mu(\psi_m) \le y_m$, so again the constraint holds. Since $i \in I$, the feasible polyhedron $F_i$ is nonempty.
2. **Boundedness & exact supremum:** Row $m = i$ together with $x([[\psi_i]]_0) = 1$ gives $c_i^T x \le y_i$ for every $x \in F_i$. Conversely, $\sup_{\mu \in \mathcal{P}_0,\, \mu(\psi_i)>0} c_i^T x_\mu = y_i$, so $\sup_{x \in F_i} c_i^T x = y_i$.
3. **Attainment at a sparse vertex:** Because $F_i \subseteq \mathbb{R}_{\ge 0}^D$ is a nonempty closed polyhedron containing no line, and $c_i^T x$ is bounded above on $F_i$, the Minkowski–Weyl decomposition $F_i = \mathrm{conv}(V_i) + \mathrm{cone}(R_i)$ has $c_i^T r \le 0$ for every extreme ray $r \in R_i$. Therefore the supremum $y_i$ is **attained** at some extreme point (basic feasible solution) $x_i^* \in V_i$. Adding slack variables $s_m \ge 0$ for the $|I|$ inequalities produces a standard-form system with $1 + |I|$ equality rows, so $(x_i^*, s^*)$ has at most $|I| + 1$ positive entries; hence $|\mathrm{supp}(x_i^*)| \le |I| + 1 \le k + 1$. Extending $x_i^*$ by $0$ outside $D$ gives (a)–(d). $\square$

*(Remark on convex-closed, finite, and singleton classes of $\mathcal{P}$.)* In the ($\Leftarrow$) construction, replacing $\mathcal{P}'$ by $\mathrm{conv}(\mathcal{P}')$ yields a convex closed (compact) polytope on $(\Omega', 2^{\Omega'})$ satisfying $(\mathrm{conv}(\mathcal{P}'))^*(\psi_j) = 0$ for all $j \in Z$ and $(\mathrm{conv}(\mathcal{P}'))^*(\phi_m \mid \psi_m) = y_m$ for all $m \in I$, because every convex combination $\mu = \sum_{i \in I} \lambda_i \mu_i$ satisfies $\mu(\phi_m \wedge \psi_m) - y_m \mu(\psi_m) = \sum_{i \in I} \lambda_i (\mu_i(\phi_m \wedge \psi_m) - y_m \mu_i(\psi_m)) \le 0$ (even if some $\mu_i(\psi_m) = 0$). Since ($\Rightarrow$) applies to any nonempty $\mathcal{P}$, Lemma 1 characterizes satisfiability identically over arbitrary nonempty, finite, and convex-closed sets $\mathcal{P}$. (For singleton sets $\mathcal{P} = \{\mu\}$, restricting to $D := \{\alpha \in \Omega_0 : \alpha \not\models \psi_j \text{ for all } j \in Z\}$ gives a single probability vector $\mu^*$ on $D$ of support $|\mathrm{supp}(\mu^*)| \le 2|I| + 1 \le 2k + 1$: if $I = \emptyset$ then any $\delta_{\alpha_0}$ with $\alpha_0 \in D$ has support $1 = 2|I| + 1$; if $I \neq \emptyset$, set $\varepsilon := \min_{i \in I} \mu([[\psi_i]]_0) > 0$ and take an extreme point $(\mu^*, s^*)$ of the nonempty compact polytope $\{(\mu', s) \in \mathbb{R}_{\ge 0}^D \times \mathbb{R}_{\ge 0}^I : \sum_{\alpha \in D} \mu'(\alpha) = 1,\; \mu'([[\phi_i \wedge \psi_i]]_0) - y_i \mu'([[\psi_i]]_0) = 0,\; \mu'([[\psi_i]]_0) - s_i = \varepsilon \; (i \in I)\}$, which has $1 + 2|I|$ equality rows, hence $|\mathrm{supp}(\mu^*)| \le 2|I| + 1 \le 2k + 1$, with $\mu^*([[\psi_j]]_0) = 0$ for $j \in Z$, $\mu^*([[\psi_i]]_0) = \varepsilon + s_i^* \ge \varepsilon > 0$, and $\mu^*([[\phi_i \wedge \psi_i]]_0) = y_i \mu^*([[\psi_i]]_0)$ for $i \in I$. Using $2k + 1$ weighted assignments and the degree-$\le 2$ Tseitin encoding with $a_i = 1 \implies (\sum_r w_{r,i} > 0 \wedge \sum_r u_{r,i} = y_i \sum_r w_{r,i})$ likewise places singleton-$\mathcal{P}$ satisfiability in $\exists\mathbb{R}$.)

**Corollary 2 ($\mathrm{SAT}(\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}) \in \exists\mathbb{R}$).**
Given $f \in \mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}$ with $N$ variables, $k$ distinct conditional terms $l(\phi_i \mid \psi_i)$, and binary-encoded rational coefficients, clear denominators of each atomic inequality $A_q$ by multiplying through by the positive LCM of its denominators (polynomial bit-length). Construct a quantifier-free Boolean combination of polynomial equalities and inequalities of **degree $\le 2$** with integer coefficients over $\mathrm{poly}(|f|)$ real variables:
- $y_1, \dots, y_k$ with $0 \le y_i \le 1$, and indicator bits $a_1, \dots, a_k$ with $a_i(a_i - 1) = 0$ representing $I = \{i : a_i = 1\}$;
- for the $I = \emptyset$ branch: assignment bits $b_{0,1}, \dots, b_{0,N} \in \{0, 1\}$ (via $b(b - 1) = 0$) and Tseitin evaluation variables $v_0(\theta)$ over all subformulas $\theta$ of $\phi_1, \psi_1, \dots, \phi_k, \psi_k$, constrained by the base cases $v_0(\top) = 1$, $v_0(\bot) = 0$, $v_0(p_s) = b_{0,s}$ and recursive clauses $v_0(\neg u) = 1 - v_0(u)$, $v_0(u \wedge u') = v_0(u) \cdot v_0(u')$, together with the disjunction $(\sum_{i=1}^k a_i \ge 1) \vee \bigwedge_{j=1}^k (v_0(\psi_j) = 0)$;
- for each $i \in \{1, \dots, k\}$ and $r \in \{1, \dots, k+1\}$: weight $x_{i,r} \ge 0$, assignment bits $b_{i,r,1}, \dots, b_{i,r,N} \in \{0, 1\}$, Tseitin evaluation variables $v_{i,r}(\theta)$ over all subformulas of $\phi_1, \psi_1, \dots, \phi_k, \psi_k$ (same base and recursive equations), and auxiliary product variables $w_{i,r,m} = x_{i,r} \cdot v_{i,r}(\psi_m)$ and $u_{i,r,m} = w_{i,r,m} \cdot v_{i,r}(\phi_m)$ (keeping total degree $\le 2$).

For every $i \in \{1, \dots, k\}$, assert:
$$a_i = 1 \implies \Big(\sum_{r=1}^{k+1} w_{i,r,i} = 1\Big) \;\wedge\; \Big(\sum_{r=1}^{k+1} u_{i,r,i} = y_i\Big) \;\wedge\; \bigwedge_{j=1}^k \Big((1 - a_j)\sum_{r=1}^{k+1} w_{i,r,j} = 0\Big) \;\wedge\; \bigwedge_{m=1}^k \Big(a_m = 1 \implies \sum_{r=1}^{k+1} u_{i,r,m} - y_m \sum_{r=1}^{k+1} w_{i,r,m} \le 0\Big).$$
Finally, translate $f$ (preserving Boolean connectives $\wedge, \neg$, including strict inequalities obtained via $\neg$):
- under (C1): conjoin $\bigwedge_{j=1}^k ((1 - a_j)(y_j - 1) = 0)$ and replace each atomic inequality $A_q$ by $A_q(y_1, \dots, y_k)$;
- under (C0): conjoin $\bigwedge_{j=1}^k ((1 - a_j) y_j = 0)$ and replace each atomic inequality $A_q$ by $A_q(y_1, \dots, y_k)$;
- under (CU): replace each atomic inequality $A_q$ (mentioning term indices $S_q \subseteq \{1, \dots, k\}$) by $(\bigwedge_{i \in S_q} (a_i = 1)) \wedge A_q(y_1, \dots, y_k)$.

Merging weights $x_{i,r}$ of identical assignments $\alpha \in \Omega_0$ across $r \in \{1, \dots, k+1\}$ gives exact equivalence with Lemma 1. (Every polynomial equality/inequality has degree $\le 2$ and integer coefficients of polynomial bit-length, and the formula is constructed in polynomial time.) Thus $\mathrm{SAT}(\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}) \in \exists\mathbb{R}$. $\square$

---

## 3. $\exists\mathbb{R}$-Hardness via Reduction from `ETR-INV`

We reduce from **`ETR-INV`**, proved $\exists\mathbb{R}$-complete by Abrahamsen, Adamaszek, & Miltzow (*The Art Gallery Problem is $\exists\mathbb{R}$-complete*, *STOC 2018* / *Journal of the ACM*, 2022): given real variables $x_1, \dots, x_n$ constrained to $[1/2, 2]$ ($n \ge 1$) and a conjunction of constraints of the forms
- $x_i = 1$,
- $x_i + x_j = x_k$,
- $x_{i_m} \cdot x_{j_m} = 1$ ($m = 1, \dots, M$, allowing $i_m = j_m$ and $M = 0$),

decide whether a real solution exists. Let $K := n + M \ge 1$.

Introduce $n + 2M$ distinct primitive propositions $e_1, \dots, e_n$, $c_1, \dots, c_M$, $d_1, \dots, d_M$, and let $f_{\mathrm{red}}$ be the conjunction of the following non-strict linear equalities and inequalities (written as pairs of $\ge$-inequalities for equalities; all integer coefficients have magnitude $\le 32K$):
1. **Exactness:** For each $q \in \{e_1,\dots,e_n, c_1,\dots,c_M, d_1,\dots,d_M\}$,
   $$l(q) + l(\neg q) = 1.$$
2. **Pairwise disjointness:** For all distinct $q, q' \in \{e_1,\dots,e_n, c_1,\dots,c_M\}$,
   $$l(q \wedge q') = 0.$$
3. **Containment $d_m \subseteq c_m$:** For each $m = 1, \dots, M$,
   $$l(d_m \wedge \neg c_m) = 0.$$
4. **Domain bounds:** For each $i = 1, \dots, n$,
   $$1 \le 16K \, l(e_i) \le 4.$$
5. **Copying & multiplication:** For each $m = 1, \dots, M$,
   $$l(c_m) = l(e_{j_m}), \qquad l(d_m \mid c_m) = 2K \, l(e_{i_m}).$$
6. **`ETR-INV` constraints:**
   - $x_i = 1 \;\mapsto\; 8K \, l(e_i) = 1$;
   - $x_i + x_j = x_k \;\mapsto\; l(e_i) + l(e_j) = l(e_k)$;
   - $x_{i_m} \cdot x_{j_m} = 1 \;\mapsto\; 32K \, l(d_m) = 1$.

*Proof of correctness.*
**($\Rightarrow$)** Given a solution $(x_1, \dots, x_n) \in [1/2, 2]^n$ of `ETR-INV`, construct a finite space $\Omega$ with $n + 2M + 1$ worlds and a **singleton** set $\mathcal{P} = \{\mu\}$ (which is simultaneously singleton, finite, convex-closed, and arbitrary nonempty):
- $w_{e_i}$ ($1 \le i \le n$): only $e_i$ true, $\mu(w_{e_i}) = x_i / (8K) \in [1/(16K), 1/(4K)]$;
- $w_{cd,m}$ ($1 \le m \le M$): $c_m, d_m$ true (others false), $\mu(w_{cd,m}) = 1/(32K) > 0$;
- $w_{c\neg d,m}$ ($1 \le m \le M$): only $c_m$ true, $\mu(w_{c\neg d,m}) = (4 x_{j_m} - 1)/(32K) \ge 1/(32K) > 0$ (since $x_{j_m} \ge 1/2$);
- $w_{\mathrm{slack}}$: all propositions false, $\mu(w_{\mathrm{slack}}) = 1 - \sum_{i=1}^n \frac{x_i}{8K} - \sum_{m=1}^M \frac{x_{j_m}}{8K} \ge 1 - \frac{2n + 2M}{8K} = \frac{3}{4} > 0$.

Then $\mu(c_m) = \mu(w_{cd,m}) + \mu(w_{c\neg d,m}) = x_{j_m}/(8K) = \mu(e_{j_m}) \ge 1/(16K) > 0$, $\mu(d_m) = \mu(d_m \wedge c_m) = 1/(32K)$, and since $x_{i_m} x_{j_m} = 1$,
$$\mu(d_m \mid c_m) = \frac{1/(32K)}{x_{j_m}/(8K)} = \frac{1}{4 x_{j_m}} = \frac{x_{i_m}}{4} = 2K \cdot \frac{x_{i_m}}{8K} = 2K \, \mu(e_{i_m}).$$
Groups (1)–(6) all hold identically (including when $i_m = j_m$ or $M = 0$).

**($\Leftarrow$)** Suppose $M = (\Omega, \Sigma, \mathcal{P}, \pi) \models f_{\mathrm{red}}$ for any nonempty $\mathcal{P}$ (arbitrary, convex-closed, finite, or singleton). Using only finite additivity, $\mathcal{P}^*(\neg q) = 1 - \inf_{\mu \in \mathcal{P}} \mu(q)$, so (1) gives $\sup_{\mu \in \mathcal{P}} \mu(q) = \inf_{\mu \in \mathcal{P}} \mu(q) =: v(q)$; thus $\mu(q) = v(q)$ for **all** $\mu \in \mathcal{P}$. By (3), $\mu(d_m \wedge \neg c_m) = 0$ for all $\mu \in \mathcal{P}$, hence $\mu(d_m \wedge c_m) = \mu(d_m) = v(d_m)$ for all $\mu \in \mathcal{P}$. (Pairwise disjointness (2) is not even needed for soundness, though satisfied in completeness.)

Set $x_i := 8K \, v(e_i)$. By (4), $x_i \in [1/2, 2]$. By (5), every $\mu \in \mathcal{P}$ satisfies $\mu(c_m) = v(c_m) = v(e_{j_m}) = x_{j_m}/(8K) \ge 1/(16K) > 0$, so $\mathcal{P}_*(c_m) = \mathcal{P}^*(c_m) \ge \frac{1}{16K} > 0$; thus regular extension, the generalized Bayes rule, Walley's natural extension, and (C1), (C0), (CU) all agree and yield
$$\mathcal{P}^*(d_m \mid c_m) = \sup_{\mu \in \mathcal{P}} \frac{v(d_m)}{v(c_m)} = \frac{v(d_m)}{v(c_m)}.$$
Group (5) therefore gives $v(d_m) = 2K \, v(e_{i_m}) \, v(c_m) = 2K \cdot \frac{x_{i_m}}{8K} \cdot \frac{x_{j_m}}{8K} = \frac{x_{i_m} x_{j_m}}{32K}$. Group (6) directly enforces $x_i = 1$, $x_i + x_j = x_k$, and $x_{i_m} x_{j_m} = 32K \, v(d_m) = 1$.

The formula $f_{\mathrm{red}}$ has $O((n+M)^2 + |I|)$ size (where $|I|$ is the number of constraints) and integer coefficients of magnitude $\le 32K$ ($O(\log(n+M))$ bits), computable in polynomial time. $\square$

---

## 4. Scope Limits

Two additional questions raised in Halpern & Pucella (*JAIR* **17**, 2002, §6 p. 68) remain **open** and are **not** claimed here:
1. A sound and complete axiomatization for $\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}$ (the bilinear constraints $x_i(\phi_m \wedge \psi_m) - y_m x_i(\psi_m) \le 0$ in Lemma 1 explain why purely linear Anger–Lembcke-style axioms do not immediately characterize the conditional extension).
2. A unifying theorem explaining why unconditional uncertainty logics (probability, inner measure, belief functions, upper probability) all yield `NP`-complete satisfiability.

---

## 5. Computational Verification (`verify.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/halpern-pucella-jair985-cond-upper-prob/verify.py` (exit `0`; `real 0.02`, `user 0.01`, `sys 0.00`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3080 | JAIR985_VERIFY_OK w_rat=7 w_sqrt2=5 w_self=4 w_m0=4 unsat_ok=1 lp_seq=26 lp_supp=3 conv_pts=21 zconv=9/9 prop22=(4, 4, 4, 6) ALL_VERIFY_CHECKS_PASSED
```
Checks performed (exact integer / $\mathbb{Z}[\sqrt{2}]$ arithmetic, zero floats/division/modulo/pow/bitwise): (1) rational `ETR-INV` witness (`7` worlds), (2) irrational $\sqrt{2}$ `ETR-INV` witness (`5` worlds, plus $2p^2 \neq q^2$ for $1 \le p, q \le 200$), (3) self-inversion ($i_m = j_m$) and $M = 0$ edge cases, (4) unsatisfiable `ETR-INV` instance, (5) Lemma 1 unattained sequence $\mu_n(a \mid b) = n/(n+1) \to 1$ ($n = 4\dots29$) with exact sparse LP vertex $x^* = (1, 0, 2, 1)$ (`supp = 3`), (6) `conv({mu_a, mu_b})` preservation across 21 weights (incl. zero-mass vertex $\mu_b(b) = \mu_b(c) = 0$), (7) `(C1)`/`(C0)`/`(CU)` separation table (`9/9`) on $I = \emptyset, Z = \{1\}$, and (8) Halpern–Pucella Proposition 2.2 (p. 60) scaled by $8$.

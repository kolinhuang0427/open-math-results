# Proof: Elgesem's Modal Logic of Agency Is $\mathsf{PSPACE}$-Complete

**Target:** `schroder-0802.0116-elgesem-pspace`  
**Primary source:** Lutz Schröder and Dirk Pattinson, *"Shallow Models for Non-Iterative Modal Logics"*, `arXiv:0802.0116v3` (*KI 2008*, LNCS 5243:324–331, `doi:10.1007/978-3-540-85845-4_40`), Section 5, lines 1685–1691 (origin year: 2008; 18.8 years old).  
**Answer:** **YES** — the $\mathsf{PSPACE}$ upper bound is tight: both satisfiability and validity for Elgesem's modal logic of agency are $\mathsf{PSPACE}$-complete. Indeed, satisfiability is already $\mathsf{PSPACE}$-hard for the single-agent, $C$-free fragment (hence also for the full single-agent and multi-agent logics with both $E$ and $C$).

---

## 1. Semantics and Statement

Following Schröder and Pattinson (`arXiv:0802.0116v3`, §5, lines 1494–1560), a *selection function model* for single-agent Elgesem modal logic of agency is a triple $\mathcal{M} = (X, f, V)$ consisting of a nonempty set of worlds $X$, a valuation $V : \mathrm{Prop} \to 2^X$, and a function $f : X \to 2^X \to 2^X$ satisfying, for all $x \in X$ and all $S, T \subseteq X$:
- **(E1)** $f(x)(X) = \emptyset$,
- **(E2)** $f(x)(S) \cap f(x)(T) \subseteq f(x)(S \cap T)$,
- **(E3)** $f(x)(S) \subseteq S$.

Truth of formulas at $x \in X$ is defined inductively with standard Boolean clauses and:
$$x \models E\alpha \iff x \in f(x)(\|\alpha\|_{\mathcal{M}}), \qquad x \models C\alpha \iff f(x)(\|\alpha\|_{\mathcal{M}}) \neq \emptyset,$$
where $\|\alpha\|_{\mathcal{M}} = \{y \in X : y \models \alpha\}$. (By Proposition `prop:agency-models` of `arXiv:0802.0116v3`, satisfiability in selection function models coincides with satisfiability over $\mathrm{Ag}$-coalgebras $(X, \tilde f)$ satisfying **(E1$'$)–(E3b$'$)**; in particular, `¬C⊤`, `¬C⊥`, `Ea ∧ Eb → E(a ∧ b)`, `Ea → a`, `Ea → Ca` are sound and complete for this class by Elgesem 1997 and Governatori–Rotolo 2005.)

*(Note: line 1504–1505 of `0802.0116v3` contains the harmless typo `f(w)` for `f(x)`.)*

**Theorem.** Satisfiability (and hence validity, since $\mathsf{PSPACE} = \mathsf{coPSPACE}$) of Elgesem's modal logic of agency is $\mathsf{PSPACE}$-complete. Moreover, $\mathsf{PSPACE}$-hardness holds already for the single-agent $C$-free fragment, and extends directly to the multi-agent version (by restricting to a single agent's modalities).

---

## 2. Polynomial-Time Reduction from $\mathrm{TQBF}$

The $\mathsf{PSPACE}$ upper bound is already established in `arXiv:0802.0116v3` (§5, Corollary `cor:complexity`, lines 1685–1686) for both single-agent and multi-agent versions with $E$ and $C$.

To prove $\mathsf{PSPACE}$-hardness, we reduce from True Quantified Boolean Formulas ($\mathrm{TQBF}$, Stockmeyer–Meyer 1973; Garey–Johnson `LO1`):
$$\Theta = Q_1 x_1 \, Q_2 x_2 \cdots Q_n x_n \, \varphi(x_1, \dots, x_n),$$
where $n \ge 1$, each $Q_r \in \{\forall, \exists\}$, and $\varphi$ is a propositional formula over $\{x_1, \dots, x_n\}$. (The case $n = 0$ is likewise covered directly by $\Psi = \neg d \land p_0 \land \varphi$.)

Introduce pairwise distinct propositional atoms:
- $d$ (a guard atom ensuring **(E1)** $f(x)(X) = \emptyset$),
- $p_0, p_1, \dots, p_n$ (depth markers),
- $x_1, \dots, x_n$ (the Boolean variables of $\Theta$),
- $q_{k, 0}, q_{k, 1}$ for each index $k \in \{0, \dots, n-1\}$ with $Q_{k+1} = \forall$ (auxiliary witness-separating guards).

Write $\ell_{j, 1} := x_j$ and $\ell_{j, 0} := \neg x_j$. Define formulas $\mathrm{Step}_n, \mathrm{Step}_{n-1}, \dots, \mathrm{Step}_0$ inductively from $k = n$ down to $k = 0$:

- **Base case ($k = n$):** $\mathrm{Step}_n := \varphi(x_1, \dots, x_n)$.

- **Universal step ($Q_{k+1} = \forall$):** Define
  $$\begin{aligned}
  B_{k, b} &:= p_k \lor q_{k, b} && (b \in \{0, 1\}), \\
  A^{\mathrm{step}}_k &:= p_k \lor q_{k, 0} \lor q_{k, 1} \lor (p_{k+1} \land \mathrm{Step}_{k+1}), \\
  A^{\mathrm{noq}}_{k, b} &:= p_k \lor q_{k, b} \lor \neg q_{k, 1-b} && (b \in \{0, 1\}), \\
  A^{\mathrm{br}}_{k, b} &:= p_k \lor q_{k, b} \lor (p_{k+1} \land \ell_{k+1, b}) && (b \in \{0, 1\}), \\
  A^{\mathrm{mem}}_{k, j, c} &:= p_k \lor q_{k, 0} \lor q_{k, 1} \lor \ell_{j, c} && (1 \le j \le k,\; c \in \{0, 1\}).
  \end{aligned}$$
  Set
  $$\begin{aligned}
  \mathrm{Step}_k :=\;& E(A^{\mathrm{step}}_k \land \neg d)
    \;\land\; \bigwedge_{b \in \{0, 1\}} \Bigl(
      E(A^{\mathrm{noq}}_{k, b} \land \neg d)
      \land E(A^{\mathrm{br}}_{k, b} \land \neg d)
      \land \neg E(B_{k, b} \land \neg d)
    \Bigr) \\
    &\land \bigwedge_{j=1}^k \Bigl(
      \bigl(x_j \to E(A^{\mathrm{mem}}_{k, j, 1} \land \neg d)\bigr)
      \land \bigl(\neg x_j \to E(A^{\mathrm{mem}}_{k, j, 0} \land \neg d)\bigr)
    \Bigr).
  \end{aligned}$$

- **Existential step ($Q_{k+1} = \exists$):** Define
  $$B_k := p_k, \qquad A^{\mathrm{step}}_k := p_k \lor (p_{k+1} \land \mathrm{Step}_{k+1}), \qquad A^{\mathrm{mem}}_{k, j, c} := p_k \lor \ell_{j, c} \;\;(1 \le j \le k,\; c \in \{0, 1\}).$$
  Set
  $$\mathrm{Step}_k := E(A^{\mathrm{step}}_k \land \neg d) \;\land\; \neg E(B_k \land \neg d) \;\land\; \bigwedge_{j=1}^k \Bigl( \bigl(x_j \to E(A^{\mathrm{mem}}_{k, j, 1} \land \neg d)\bigr) \land \bigl(\neg x_j \to E(A^{\mathrm{mem}}_{k, j, 0} \land \neg d)\bigr) \Bigr).$$

Finally, output the single-agent $C$-free formula
$$\Psi := \neg d \land p_0 \land \mathrm{Step}_0.$$

**Polynomial size and computability.** Crucially, $\mathrm{Step}_{k+1}$ appears **exactly once** inside $\mathrm{Step}_k$ (inside $A^{\mathrm{step}}_k$); every other conjunct at level $k$ has size $O(1)$, and there are $O(k)$ such conjuncts. Therefore $|\Psi| = O(n^2 + |\varphi|)$, and $\Psi$ is constructed in deterministic polynomial time (indeed logspace).

---

## 3. Correctness

For any $0 \le k \le n$ and any bit tuple $\alpha = (\alpha_1, \dots, \alpha_k) \in \{0, 1\}^k$, denote by $\Theta_k(\alpha)$ the truth value of $Q_{k+1} x_{k+1} \cdots Q_n x_n \, \varphi(\alpha_1, \dots, \alpha_k, x_{k+1}, \dots, x_n)$. Thus $\Theta_0(\langle\rangle) = \Theta$ and $\Theta_n(\alpha) = \varphi(\alpha)$.

### 3.1. Soundness ($\Psi$ satisfiable $\implies$ $\Theta$ true)

Suppose $\mathcal{M} = (X, f, V)$ is a (not necessarily finite) selection function model satisfying **(E1)–(E3)** and $t_0 \in X$ satisfies $t_0 \models \Psi$. We prove by downward induction on $k = n, n-1, \dots, 0$ that for every world $t \in X$:
$$t \models \neg d \land p_k \land \mathrm{Step}_k \implies \Theta_k(\alpha(t)) = \mathrm{true},$$
where $\alpha(t) = (\alpha_1, \dots, \alpha_k) \in \{0, 1\}^k$ is defined by $\alpha_j = 1 \iff t \models x_j$.

- **Base case ($k = n$):** If $t \models \neg d \land p_n \land \mathrm{Step}_n$, then $t \models \varphi$, so $\Theta_n(\alpha(t)) = \varphi(\alpha(t)) = \mathrm{true}$.

- **Universal step ($Q_{k+1} = \forall$):** Let $t \models \neg d \land p_k \land \mathrm{Step}_k$, and fix $b \in \{0, 1\}$. Let
  $$\mathcal{R}_b := \bigl\{A^{\mathrm{step}}_k,\, A^{\mathrm{noq}}_{k, b},\, A^{\mathrm{br}}_{k, b}\bigr\} \cup \bigl\{A^{\mathrm{mem}}_{k, j, \alpha_j(t)} : 1 \le j \le k\bigr\}.$$
  By $t \models \mathrm{Step}_k$, we have $t \models E(A \land \neg d)$, i.e., $t \in f(t)(\|A \land \neg d\|_{\mathcal{M}})$, for every $A \in \mathcal{R}_b$. Since $\mathcal{R}_b$ is finite and nonempty, repeated application of **(E2)** gives
  $$t \in f(t)\!\left(\bigcap_{A \in \mathcal{R}_b} \|A \land \neg d\|_{\mathcal{M}}\right).$$
  On the other hand, $t \models \neg E(B_{k, b} \land \neg d)$ means $t \notin f(t)(\|B_{k, b} \land \neg d\|_{\mathcal{M}})$. Hence
  $$\bigcap_{A \in \mathcal{R}_b} \|A \land \neg d\|_{\mathcal{M}} \;\neq\; \|B_{k, b} \land \neg d\|_{\mathcal{M}}.$$
  Every formula $A \in \mathcal{R}_b$ contains $B_{k, b} = p_k \lor q_{k, b}$ as a disjunct, so $B_{k, b} \land \neg d \to A \land \neg d$ is a propositional tautology, and thus $\|B_{k, b} \land \neg d\|_{\mathcal{M}} \subseteq \bigcap_{A \in \mathcal{R}_b} \|A \land \neg d\|_{\mathcal{M}}$. Therefore there exists a world $z_b \in X$ satisfying
  $$z_b \in \bigcap_{A \in \mathcal{R}_b} \|A \land \neg d\|_{\mathcal{M}} \setminus \|B_{k, b} \land \neg d\|_{\mathcal{M}}.$$
  Unpacking the propositional clauses at $z_b$:
  1. $z_b \models \neg d$ (since $z_b \models A^{\mathrm{step}}_k \land \neg d$);
  2. $z_b \models \neg p_k \land \neg q_{k, b}$ (since $z_b \models \neg d$ and $z_b \not\models (p_k \lor q_{k, b}) \land \neg d$);
  3. $z_b \models \neg q_{k, 1-b}$ (since $z_b \models A^{\mathrm{noq}}_{k, b} = p_k \lor q_{k, b} \lor \neg q_{k, 1-b}$);
  4. $z_b \models p_{k+1} \land \ell_{k+1, b}$ (since $z_b \models A^{\mathrm{br}}_{k, b} = p_k \lor q_{k, b} \lor (p_{k+1} \land \ell_{k+1, b})$);
  5. $z_b \models \mathrm{Step}_{k+1}$ (since $z_b \models A^{\mathrm{step}}_k = p_k \lor q_{k, 0} \lor q_{k, 1} \lor (p_{k+1} \land \mathrm{Step}_{k+1})$);
  6. for each $1 \le j \le k$, $z_b \models \ell_{j, \alpha_j(t)}$ (since $z_b \models A^{\mathrm{mem}}_{k, j, \alpha_j(t)} = p_k \lor q_{k, 0} \lor q_{k, 1} \lor \ell_{j, \alpha_j(t)}$).

  Thus $z_b \models \neg d \land p_{k+1} \land \mathrm{Step}_{k+1}$ and $\alpha(z_b) = (\alpha_1(t), \dots, \alpha_k(t), b)$. By the induction hypothesis, $\Theta_{k+1}(\alpha(t), b) = \mathrm{true}$. Since this holds for both $b = 0$ and $b = 1$, $\Theta_k(\alpha(t)) = \mathrm{true}$.

- **Existential step ($Q_{k+1} = \exists$):** Let $t \models \neg d \land p_k \land \mathrm{Step}_k$, and set
  $$\mathcal{R} := \{A^{\mathrm{step}}_k\} \cup \bigl\{A^{\mathrm{mem}}_{k, j, \alpha_j(t)} : 1 \le j \le k\bigr\}.$$
  As above, $\mathcal{R}$ is finite and nonempty, **(E2)** gives $t \in f(t)\bigl(\bigcap_{A \in \mathcal{R}} \|A \land \neg d\|_{\mathcal{M}}\bigr)$, and $t \models \neg E(p_k \land \neg d)$ yields $t \notin f(t)(\|p_k \land \neg d\|_{\mathcal{M}})$. Because every $A \in \mathcal{R}$ contains $p_k$ as a disjunct, there exists $z \in \bigcap_{A \in \mathcal{R}} \|A \land \neg d\|_{\mathcal{M}} \setminus \|p_k \land \neg d\|_{\mathcal{M}}$. Then $z \models \neg d$, $z \models \neg p_k$, hence $z \models p_{k+1} \land \mathrm{Step}_{k+1}$ (from $A^{\mathrm{step}}_k$) and $z \models \ell_{j, \alpha_j(t)}$ for all $1 \le j \le k$ (from $A^{\mathrm{mem}}_{k, j, \alpha_j(t)}$). Letting $b \in \{0, 1\}$ satisfy $z \models \ell_{k+1, b}$, we have $\alpha(z) = (\alpha(t), b)$, so by the induction hypothesis $\Theta_{k+1}(\alpha(t), b) = \mathrm{true}$, hence $\Theta_k(\alpha(t)) = \mathrm{true}$.

Applying the claim at $k = 0$ to $t_0 \models \neg d \land p_0 \land \mathrm{Step}_0$ gives $\Theta = \Theta_0(\langle\rangle) = \mathrm{true}$.

### 3.2. Completeness ($\Theta$ true $\implies$ $\Psi$ satisfiable)

Suppose $\Theta$ is true. Choose a winning strategy tree $T$ for $\Theta$: each node $t \in T$ is labeled by a bit tuple $\alpha(t) \in \{0, 1\}^k$ of length $k = \mathrm{depth}(t) \in \{0, \dots, n\}$ satisfying $\Theta_k(\alpha(t)) = \mathrm{true}$, with root $t_0$ having $\alpha(t_0) = \langle\rangle$, every node at a universal level $k$ ($Q_{k+1} = \forall$) having two children $z_0(t), z_1(t)$ with $\alpha(z_b(t)) = (\alpha(t), b)$, every node at an existential level $k$ ($Q_{k+1} = \exists$) having one child $z(t)$ with $\alpha(z(t)) = (\alpha(t), b_t)$ for some $b_t \in \{0, 1\}$ with $\Theta_{k+1}(\alpha(t), b_t) = \mathrm{true}$, and leaves at depth $n$ satisfying $\varphi(\alpha(t)) = \mathrm{true}$.

Define the finite world set
$$X := T \;\sqcup\; \{w_{\mathrm{out}}\} \;\sqcup\; \{w_{k, b} : 0 \le k < n,\; Q_{k+1} = \forall,\; b \in \{0, 1\}\}.$$
Define the valuation $V$ by specifying the exact set of atoms true at each world:
- at $t \in T$ of depth $k$: $\{p_k\} \cup \{x_j : 1 \le j \le k,\; \alpha_j(t) = 1\}$ (all other atoms, including $d$ and all $q_{k', b}$, are false);
- at $w_{\mathrm{out}}$: $\{d\}$ (all other atoms false);
- at $w_{k, b}$: $\{q_{k, b}\}$ (all other atoms, including $d$, all $p_{k'}$, all $x_j$, and all other $q_{k', b'}$, are false).

Define $f : X \to 2^X \to 2^X$ by downward recursion on $k = n, n-1, \dots, 0$. This recursion is strictly well-founded: for any world $y \in X$, if $\mathrm{depth}(y) \le k$ or $y \in \{w_{\mathrm{out}}\} \cup \{w_{k', b}\}$, then $y \not\models p_{k+1}$, so $y \not\models p_{k+1} \land \mathrm{Step}_{k+1}$ regardless of $f(y)$; and if $y \in T$ has $\mathrm{depth}(y) > k+1$, then again $y \not\models p_{k+1}$. Only worlds $y \in T$ of depth $k+1$ can satisfy $p_{k+1}$, and evaluating $\mathrm{Step}_{k+1}$ at such $y$ invokes $f$ only at $y$ (depth $k+1$) and, recursively inside $p_{k+2} \land \mathrm{Step}_{k+2}$, at worlds of depth $\ge k+2$. Thus $\|p_{k+1} \land \mathrm{Step}_{k+1}\|_{\mathcal{M}}$ depends solely on $V$ and on the values of $f$ at worlds in $T$ of depth $\ge k+1$, which are already defined before step $k$.

- For every $y \in \{w_{\mathrm{out}}\} \cup \{w_{k, b}\}$ and every leaf $y \in T$ (depth $n$), set $f(y)(S) := \emptyset$ for all $S \subseteq X$.
- For each $t \in T$ of depth $k < n$, let $\mathcal{P}(t)$ be the finite nonempty family of formulas required under $E$ at $t$:
  - if $Q_{k+1} = \forall$: $\mathcal{P}(t) := \{A^{\mathrm{step}}_k, A^{\mathrm{noq}}_{k, 0}, A^{\mathrm{noq}}_{k, 1}, A^{\mathrm{br}}_{k, 0}, A^{\mathrm{br}}_{k, 1}\} \cup \{A^{\mathrm{mem}}_{k, j, \alpha_j(t)} : 1 \le j \le k\}$;
  - if $Q_{k+1} = \exists$: $\mathcal{P}(t) := \{A^{\mathrm{step}}_k\} \cup \{A^{\mathrm{mem}}_{k, j, \alpha_j(t)} : 1 \le j \le k\}$.
  Set
  $$f(t)(S) := \begin{cases} \{t\} & \text{if } S = \bigcap_{A \in \mathcal{U}} \|A \land \neg d\|_{\mathcal{M}} \text{ for some nonempty } \mathcal{U} \subseteq \mathcal{P}(t), \\ \emptyset & \text{otherwise.} \end{cases}$$

**Verification of (E1)–(E3).** For $y$ with $f(y) \equiv \emptyset$, (E1)–(E3) are trivial. Fix $t \in T$ of depth $k < n$:
- **(E1):** Since $w_{\mathrm{out}} \models d$, we have $w_{\mathrm{out}} \notin \|A \land \neg d\|_{\mathcal{M}}$ for every $A \in \mathcal{P}(t)$. Hence every nonempty intersection omits $w_{\mathrm{out}}$ and cannot equal $X$, so $f(t)(X) = \emptyset$.
- **(E2):** If $f(t)(S) = \emptyset$ or $f(t)(T') = \emptyset$, then $f(t)(S) \cap f(t)(T') = \emptyset \subseteq f(t)(S \cap T')$. Otherwise $S = \bigcap_{A \in \mathcal{U}_1} \|A \land \neg d\|_{\mathcal{M}}$ and $T' = \bigcap_{A \in \mathcal{U}_2} \|A \land \neg d\|_{\mathcal{M}}$ for nonempty $\mathcal{U}_1, \mathcal{U}_2 \subseteq \mathcal{P}(t)$; then $S \cap T' = \bigcap_{A \in \mathcal{U}_1 \cup \mathcal{U}_2} \|A \land \neg d\|_{\mathcal{M}}$ with $\mathcal{U}_1 \cup \mathcal{U}_2$ nonempty, so $f(t)(S \cap T') = \{t\} = f(t)(S) \cap f(t)(T')$.
- **(E3):** Every $A \in \mathcal{P}(t)$ contains $p_k$ as a disjunct, and $t \models p_k \land \neg d$. Hence $t \in \|A \land \neg d\|_{\mathcal{M}}$ for all $A \in \mathcal{P}(t)$, so $t \in S$ whenever $f(t)(S) = \{t\}$, giving $f(t)(S) \subseteq S$. (In particular, $f(t)(\emptyset) = \emptyset$.)

**Verification of $t \models \mathrm{Step}_k$ for all $t \in T$.** We argue by downward induction on $k = n, n-1, \dots, 0$. For $k = n$, $t \models \varphi$ because $\varphi(\alpha(t)) = \mathrm{true}$. Now fix $t \in T$ of depth $k < n$, and assume every $y \in T$ of depth $k+1$ satisfies $y \models \mathrm{Step}_{k+1}$.
- Every positive conjunct $E(A \land \neg d)$ required at $t$ has $A \in \mathcal{P}(t)$; taking $\mathcal{U} = \{A\}$ gives $t \in f(t)(\|A \land \neg d\|_{\mathcal{M}})$, so $t \models E(A \land \neg d)$. Moreover, for $1 \le j \le k$, $t \models x_j \iff \alpha_j(t) = 1$, so the implication conjuncts hold at $t$.
- For the negative conjuncts, let $\mathcal{U} \subseteq \mathcal{P}(t)$ be any nonempty subset and put $S := \bigcap_{A \in \mathcal{U}} \|A \land \neg d\|_{\mathcal{M}}$.
  - **If $Q_{k+1} = \forall$:** Fix $b \in \{0, 1\}$. We must show $S \neq \|B_{k, b} \land \neg d\|_{\mathcal{M}}$.
    - *Case 1:* $\mathcal{U}$ contains $A^{\mathrm{noq}}_{k, 1-b}$ or $A^{\mathrm{br}}_{k, 1-b}$. Consider $w_{k, b}$, which satisfies $q_{k, b} = 1$, $d = 0$, $p_k = p_{k+1} = q_{k, 1-b} = 0$. Then $w_{k, b} \in \|B_{k, b} \land \neg d\|_{\mathcal{M}}$, whereas $w_{k, b} \not\models A^{\mathrm{noq}}_{k, 1-b} = p_k \lor q_{k, 1-b} \lor \neg q_{k, b}$ and $w_{k, b} \not\models A^{\mathrm{br}}_{k, 1-b} = p_k \lor q_{k, 1-b} \lor (p_{k+1} \land \ell_{k+1, 1-b})$. Hence $w_{k, b} \notin S$, so $S \neq \|B_{k, b} \land \neg d\|_{\mathcal{M}}$.
    - *Case 2:* $\mathcal{U}$ contains neither $A^{\mathrm{noq}}_{k, 1-b}$ nor $A^{\mathrm{br}}_{k, 1-b}$, so $\mathcal{U} \subseteq \{A^{\mathrm{step}}_k, A^{\mathrm{noq}}_{k, b}, A^{\mathrm{br}}_{k, b}\} \cup \{A^{\mathrm{mem}}_{k, j, \alpha_j(t)} : 1 \le j \le k\}$. Consider the child $z_b(t) \in T$, which has $d = p_k = q_{k, 0} = q_{k, 1} = 0$, $p_{k+1} = 1$, $\alpha(z_b(t)) = (\alpha(t), b)$, and $z_b(t) \models \mathrm{Step}_{k+1}$ by the induction hypothesis. Thus $z_b(t) \notin \|B_{k, b} \land \neg d\|_{\mathcal{M}}$, while $z_b(t)$ satisfies $A^{\mathrm{step}}_k$ (via $p_{k+1} \land \mathrm{Step}_{k+1}$), $A^{\mathrm{noq}}_{k, b}$ (via $\neg q_{k, 1-b}$), $A^{\mathrm{br}}_{k, b}$ (via $p_{k+1} \land \ell_{k+1, b}$), and every $A^{\mathrm{mem}}_{k, j, \alpha_j(t)}$ (via $\ell_{j, \alpha_j(t)}$), together with $\neg d$. Hence $z_b(t) \in S \setminus \|B_{k, b} \land \neg d\|_{\mathcal{M}}$, so $S \neq \|B_{k, b} \land \neg d\|_{\mathcal{M}}$.
    Therefore $f(t)(\|B_{k, b} \land \neg d\|_{\mathcal{M}}) = \emptyset$, so $t \models \neg E(B_{k, b} \land \neg d)$.
  - **If $Q_{k+1} = \exists$:** Consider the child $z(t) \in T$, which has $d = p_k = 0$, $p_{k+1} = 1$, $\alpha_j(z(t)) = \alpha_j(t)$ for $1 \le j \le k$, and $z(t) \models \mathrm{Step}_{k+1}$ by the induction hypothesis. Thus $z(t) \notin \|p_k \land \neg d\|_{\mathcal{M}}$, while $z(t) \in \|A \land \neg d\|_{\mathcal{M}}$ for every $A \in \mathcal{P}(t)$, so $z(t) \in S \setminus \|p_k \land \neg d\|_{\mathcal{M}}$. Hence $f(t)(\|p_k \land \neg d\|_{\mathcal{M}}) = \emptyset$, so $t \models \neg E(p_k \land \neg d)$.

At $k = 0$, the root $t_0 \in T$ satisfies $t_0 \models \neg d \land p_0 \land \mathrm{Step}_0 = \Psi$. This completes the proof. $\square$

---

## 4. Verification Summary & Remarks

- **Exact mechanical verification:** `verify.py` (pure stdlib, exact set/Boolean arithmetic, zero floats, zero `ast.Div`/`ast.Pow`) checks:
  1. All $4 \times 2^4 = 64$ depth-2 $\mathrm{TQBF}$ instances ($\forall\forall$, $\forall\exists$, $\exists\forall$, $\exists\exists$ over all 16 truth tables) plus depth-0, depth-1, depth-3, and depth-4 test instances (including both true and false instances).
  2. For every true instance, explicit construction of the finite selection function model $(X, f, V)$ (including an explicit well-foundedness perturbation test overwriting $f(y)$ for $\mathrm{depth}(y) \le k$ and dummy worlds before computing $\|p_{k+1} \land \mathrm{Step}_{k+1}\|$), exhaustive checking of **(E1)–(E3)** and coalgebraic **(E1$'$)–(E3b$'$)** over all pairs of subsets in the support of $f(w)$ (plus $X$ and $\emptyset$), verification of `¬C⊤`, `¬C⊥` and of `Ea → a`, `Ea → Ca` on $d$ and $\neg d$ (with full validity following from **(E1)–(E3)**), and exact modal evaluation confirming $t_0 \models \Psi$ and $\|B_{k,b} \land \neg d\| \notin \mathrm{supp}(f(t))$.
  3. Exhaustive propositional verification of the soundness proof obligations (`B_{k,b} → A` tautologies and exact witness deduction for all prefixes of length $k \le 3$) and exact quadratic size scaling (`2nd diffs` constant for $n = 2, 4, 6, 8, 10$).
- **Remark on `EC` and `ECT`:** Dropping the guard atom $d$ and the dummy world $w_{\mathrm{out}}$ yields an identical $O(n^2 + |\varphi|)$ self-contained $\mathsf{PSPACE}$-hardness proof for the classical modal logics $\mathbf{EC}$ and $\mathbf{ECT}$ (corresponding to intersection-closed neighborhood frames, with and without reflexivity). Note that `arXiv:0802.0116v3` cites Vardi (1989) only for the intuition that agglomeration tends to cause $\mathsf{PSPACE}$-hardness, and the proof above is completely self-contained.

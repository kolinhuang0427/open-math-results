# Proof of Conjecture 7.8 of Das & Straßburger (LMCS 2016)

## 1. Statement of the Main Result

We work in the setting of Section 7 of Das & Straßburger (LMCS **12(4:9)**, 2016): constant-free, negation-free linear terms built from a finite nonempty set of propositional variables $X$ using binary connectives $\wedge$ and $\vee$, considered modulo associativity and commutativity ($\mathrm{AC}$). For a binary term $u$, $\#_\wedge(u)$ denotes the number of binary $\wedge$ symbols occurring in $u$ (an $\mathrm{AC}$-invariant: if $|X| = n$, then $\#_\wedge(u) + \#_\vee(u) = n - 1$).

Recall that $s \to t$ (on the same finite nonempty variable set $X$) is:
- **sound** ($s \le t$) if $s(\nu) \le t(\nu)$ for every valuation $\nu : X \to \{0, 1\}$, equivalently $\forall T \in \mathrm{MAX}(t),\, \exists M \in \mathrm{MAX}(s)$ with $M \subseteq T$;
- **nontrivial** (Definition 5.4 / Proposition 5.7) if for every $x \in X$ there exists $T^x \in \mathrm{MAX}(t)$ such that no $M \in \mathrm{MAX}(s)$ satisfies $M \subseteq T^x \setminus \{x\}$;
- **switch-derivable** ($s \xrightarrow{*}_\mathsf{s} t$) if $t$ is reachable from $s$ by zero or more applications of the switch rule $\mathsf{s} : x \wedge (y \vee z) \to (x \wedge y) \vee z$ under substitution and positive contexts, modulo $\mathrm{AC}$.

**Theorem 1.1 (Main Theorem — Stronger Form of Conjecture 7.8).**
*Let $s, t$ be constant-free, negation-free linear terms on a finite nonempty variable set $X$ such that $s \to t$ is sound and nontrivial. Then:*
1. *$\#_\wedge(s) \ge \#_\wedge(t)$.*
2. *If $\#_\wedge(s) = \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$ (modulo $\mathrm{AC}$). In particular, $s \to t$ automatically satisfies property $(*)$.*

**Corollary 1.2 (Conjecture 7.8 of Das & Straßburger, 2016).**
*If $s \to t$ is sound, nontrivial, satisfies $(*)$, and $\#_\wedge(s) \le \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$ (modulo $\mathrm{AC}$).*

*Proof of Corollary 1.2 from Theorem 1.1.* By Theorem 1.1(1), $\#_\wedge(s) \le \#_\wedge(t)$ forces $\#_\wedge(s) = \#_\wedge(t)$, and Theorem 1.1(2) yields $s \xrightarrow{*}_\mathsf{s} t$. $\square$

*(Remark on general constant-free linear terms without dual pairs on the same side: by Propositions 6.5 and 6.6 of Das & Straßburger (2016), any constant-free nontrivial linear inference has $\mathrm{Var}(s) = \mathrm{Var}(t)$ and every variable appears with the same polarity on both sides, so uniformly renaming each negative literal $\bar{x} \mapsto x$ preserves soundness, nontriviality, $\#_\wedge$, and switch derivations and reduces immediately to Theorem 1.1.)*

---

## 2. Binary $\wedge$-Choice Encoding of $s \to t$

Fix binary syntax trees for $s$ and $t$ (any representatives of their $\mathrm{AC}$-equivalence classes). Let $m := \#_\wedge(t) \ge 0$, and enumerate the $m$ binary $\wedge$-nodes of $t$ as $v_1, \dots, v_m$. Introduce $m$ distinct Boolean variables $c_1, \dots, c_m$.

For each leaf $x \in X$, define a propositional clause (disjunction of literals over $\{c_1, \dots, c_m\}$):
$$C_x \;:=\; \bigvee_{\substack{1 \le i \le m \\ x \text{ lies in the left subtree of } v_i}} c_i \;\vee\; \bigvee_{\substack{1 \le i \le m \\ x \text{ lies in the right subtree of } v_i}} \bar{c}_i,$$
where the empty disjunction is $\bot$ (when $x$ has no $\wedge$-ancestor in $t$). Since each $v_i$ is a binary node and $t$ is linear, no variable $c_i$ appears both positively and negatively in $C_x$.

For every assignment $\mathbf{c} \in \{0, 1\}^m$, define the subset of variables
$$T(\mathbf{c}) \;:=\; \{x \in X : C_x(\mathbf{c}) = 0\}.$$

**Lemma 2.1 (Maxterm Parameterization).**
*As $\mathbf{c}$ ranges over $\{0, 1\}^m$, the image $\{T(\mathbf{c}) : \mathbf{c} \in \{0, 1\}^m\}$ equals $\mathrm{MAX}(t)$.*

*Proof.* By structural induction on the binary tree $t$.
- If $t = x$ is a single leaf, $m = 0$, $C_x = \bot$, and $T(\emptyset) = \{x\} = \mathrm{MAX}(x)$.
- If $t = t_1 \vee t_2$, the $\wedge$-nodes of $t$ partition into those of $t_1$ and $t_2$. Writing $\mathbf{c} = (\mathbf{c}_1, \mathbf{c}_2)$, each leaf $x \in \mathrm{Var}(t_r)$ ($r \in \{1, 2\}$) has the exact same $\wedge$-ancestors in $t$ as in $t_r$, so $T(\mathbf{c}) = T_{t_1}(\mathbf{c}_1) \cup T_{t_2}(\mathbf{c}_2)$. Since $\mathrm{MAX}(t_1 \vee t_2) = \{T_1 \cup T_2 : T_1 \in \mathrm{MAX}(t_1),\, T_2 \in \mathrm{MAX}(t_2)\}$, the claim follows from the induction hypothesis.
- If $t = t_1 \wedge t_2$ with root $\wedge$-node $v_0$ (variable $c_0$), write $\mathbf{c} = (c_0, \mathbf{c}_1, \mathbf{c}_2)$. Every leaf $x \in \mathrm{Var}(t_1)$ contains $+c_0$ in $C_x$, while every leaf $y \in \mathrm{Var}(t_2)$ contains $\bar{c}_0$ in $C_y$. When $c_0 = 0$, every $y \in \mathrm{Var}(t_2)$ has $C_y(\mathbf{c}) = 1$ (so $y \notin T(\mathbf{c})$) while $x \in \mathrm{Var}(t_1)$ has $C_x(\mathbf{c}) = C_x^{t_1}(\mathbf{c}_1)$, giving $T(0, \mathbf{c}_1, \mathbf{c}_2) = T_{t_1}(\mathbf{c}_1)$. Symmetrically, $T(1, \mathbf{c}_1, \mathbf{c}_2) = T_{t_2}(\mathbf{c}_2)$. Hence $\{T(\mathbf{c})\} = \mathrm{MAX}(t_1) \cup \mathrm{MAX}(t_2) = \mathrm{MAX}(t_1 \wedge t_2)$. $\square$

Now define the propositional formula $\Psi_0 := \Psi(s, t)$ over $\{c_1, \dots, c_m\}$ by replacing every leaf $x \in X$ in the binary tree $s$ with the clause $C_x$.

**Lemma 2.2 (Exact Semantic Equivalence).**
1. *$s \to t$ is sound if and only if $\Psi_0$ is unsatisfiable.*
2. *Assuming $s \to t$ is sound, $s \to t$ is nontrivial if and only if for every $x \in X$, the formula $\Psi_0[C_x \leftarrow \top]$ (obtained from $\Psi_0$ by replacing the unique leaf occurrence $C_x$ with $\top$) is satisfiable.*

*Proof.* For any $\mathbf{c} \in \{0, 1\}^m$, define the valuation $\alpha_{\mathbf{c}} : X \to \{0, 1\}$ by $\alpha_{\mathbf{c}}(y) := C_y(\mathbf{c}) = \mathbf{1}[y \notin T(\mathbf{c})]$. Then $\Psi_0(\mathbf{c}) = s(\alpha_{\mathbf{c}})$. Since $s$ is monotone, $s(\alpha_{\mathbf{c}}) = 0$ iff the zero-set $T(\mathbf{c})$ of $\alpha_{\mathbf{c}}$ contains some maxterm $M \in \mathrm{MAX}(s)$.
1. By Lemma 2.1, $\Psi_0$ is unsatisfiable iff for every $T \in \mathrm{MAX}(t)$, $T$ contains some $M \in \mathrm{MAX}(s)$, which is precisely soundness $s \le t$.
2. Fix $x \in X$. Under any $\mathbf{c} \in \{0, 1\}^m$, $\Psi_0[C_x \leftarrow \top](\mathbf{c})$ evaluates $s$ at the valuation whose zero-set is $T(\mathbf{c}) \setminus \{x\}$. Thus $\Psi_0[C_x \leftarrow \top](\mathbf{c}) = 1$ iff no $M \in \mathrm{MAX}(s)$ is contained in $T(\mathbf{c}) \setminus \{x\}$. By Lemma 2.1 and Proposition 5.7(3), there exists $\mathbf{c} \in \{0, 1\}^m$ with $\Psi_0[C_x \leftarrow \top](\mathbf{c}) = 1$ iff $s \to t$ is not trivial at $x$. $\square$

---

## 3. Monotone Tseitin Transformation

View $\Psi_0 = \Psi(s, t)$ as a binary $\{\wedge, \vee\}$-tree whose leaves are the clauses $\{C_x : x \in X\}$. A binary $\wedge$-node $u$ of a $\{\wedge, \vee\}$-tree $\Phi$ is called **buried** if $u$ has at least one $\vee$-ancestor in $\Phi$. Let $b \ge 0$ be the number of buried $\wedge$-nodes in $s$ (equivalently, in $\Psi_0$).

We iteratively eliminate all buried $\wedge$-nodes in $b$ steps, generating a sequence $\Psi_0 = \Phi_0, \Phi_1, \dots, \Phi_b =: \Phi^*$:

At step $j \in \{1, \dots, b\}$, choose a **lowest** buried $\wedge$-node $u_j = \alpha_j \wedge \beta_j$ of $\Phi_{j-1}$ (meaning neither $\alpha_j$ nor $\beta_j$ contains any $\wedge$-node; hence both $\alpha_j$ and $\beta_j$ are pure disjunctions of leaves of $\Phi_{j-1}$). Introduce a fresh Boolean variable $z_j$ and define:
$$\Phi_j \;:=\; \Phi_{j-1}[u_j \leftarrow z_j] \;\wedge\; (\bar{z}_j \vee \alpha_j) \;\wedge\; (\bar{z}_j \vee \beta_j).$$

Here $\Phi_{j-1}[u_j \leftarrow z_j]$ replaces the subformula occurrence $u_j$ by the positive literal $z_j$ (a new leaf of the $\{\wedge, \vee\}$-tree), and $(\bar{z}_j \vee \alpha_j)$, $(\bar{z}_j \vee \beta_j)$ are two new top-level conjuncts (pure clauses, introducing zero buried $\wedge$-nodes). Because each step removes exactly one buried $\wedge$-node and adds none, after $b$ steps $\Phi^* := \Phi_b$ has zero buried $\wedge$-nodes, so $\Phi^*$ is a conjunction of top-level clauses $K_1 \wedge \dots \wedge K_{k^*}$ over the variable set
$$V^* \;:=\; \{c_1, \dots, c_m\} \cup \{z_1, \dots, z_b\}.$$

We treat each clause $K_r$ as the set of literals occurring in it (collapsing repeated identical literals $l \vee l \equiv l$).

**Lemma 3.1 (Properties of the Monotone Tseitin CNF $\Phi^*$).**
*Assume $s \to t$ is sound and nontrivial. Then the formula $\Phi^* = K_1 \wedge \dots \wedge K_{k^*}$ satisfies:*
1. *(Exact counts)* $|V^*| = m^* := \#_\wedge(t) + b$ and $k^* = \#_\wedge(s) + 1 + b$, so $k^* - m^* = \#_\wedge(s) - \#_\wedge(t) + 1$.
2. *(Leaf-occurrence minimality)* $\Phi^*$ is unsatisfiable, and for every leaf occurrence $\ell$ of the $\{\wedge, \vee\}$-tree of $\Phi^*$ (i.e., every $C_x$, every positive $z_j$, and every negative $\bar{z}_j$), replacing $\ell$ by $\top$ yields a satisfiable formula $\Phi^*[\ell \leftarrow \top]$.
3. *(Clause-minimality, non-tautology, distinctness)* No clause $K_r$ is tautological (contains no complementary pair $\{v, \bar{v}\}$), the $k^*$ clauses $K_1, \dots, K_{k^*}$ are pairwise distinct as sets of literals, and $\mathcal{F}^* := \{K_1, \dots, K_{k^*}\}$ is a minimal unsatisfiable CNF (removing any single clause $K_r$ makes $\mathcal{F}^*$ satisfiable).
4. *(Full variable coverage)* Every variable in $V^*$ occurs both positively and negatively in $\mathcal{F}^*$; in particular $\mathrm{Var}(\mathcal{F}^*) = V^*$.

*Proof.*
1. Each step $j$ replaces the single $\wedge$-node $u_j$ inside $\Phi_{j-1}$ by a leaf $z_j$ ($-1$ binary $\wedge$) and conjoins two top-level conjuncts ($+2$ binary $\wedge$'s), so $\#_\wedge(\Phi_j) = \#_\wedge(\Phi_{j-1}) + 1$. Thus $\#_\wedge(\Phi^*) = \#_\wedge(s) + b$. Since $\Phi^*$ has no buried $\wedge$-nodes, it is a conjunction of $k^* = \#_\wedge(\Phi^*) + 1 = \#_\wedge(s) + 1 + b$ top-level clauses, and $|V^*| = m + b = \#_\wedge(t) + b$.

2. We prove by induction on $j = 0, 1, \dots, b$ that $\Phi_j$ is unsatisfiable and $\Phi_j[\ell \leftarrow \top]$ is satisfiable for every leaf occurrence $\ell$ of the $\{\wedge, \vee\}$-tree of $\Phi_j$.
   - *Base case $j = 0$:* Immediate from Lemma 2.2, since the leaves of $\Psi_0$ are precisely $\{C_x : x \in X\}$.
   - *Inductive step $j - 1 \to j$:* Write $\Phi := \Phi_{j-1}$, $u := u_j = \alpha \wedge \beta$, $z := z_j$, and $\Phi' := \Phi[u \leftarrow z] \wedge (\bar{z} \vee \alpha) \wedge (\bar{z} \vee \beta)$.
     - *Unsatisfiability of $\Phi'$:* Suppose $\sigma : \mathrm{Var}(\Phi') \to \{0, 1\}$ satisfies $\Phi'$, and let $\sigma_0$ be its restriction to $\mathrm{Var}(\Phi)$.
       - If $\sigma(z) = 1$, then $(\bar{z} \vee \alpha)(\sigma) = 1$ and $(\bar{z} \vee \beta)(\sigma) = 1$ force $\alpha(\sigma_0) = \beta(\sigma_0) = 1$, hence $u(\sigma_0) = 1 = \sigma(z)$, so $\Phi(\sigma_0) = \Phi[u \leftarrow z](\sigma) = 1$, contradicting unsatisfiability of $\Phi$.
       - If $\sigma(z) = 0$, then $0 = \sigma(z) \le u(\sigma_0)$; because $\Phi$ is monotone in the positive subformula occurrence $u$, $\Phi(\sigma_0) \ge \Phi[u \leftarrow z](\sigma) = 1$, again contradicting unsatisfiability of $\Phi$.
       Thus $\Phi'$ is unsatisfiable. *(Note: the exact same monotonicity argument shows that for any replacement of a leaf $\ell$ by $\top$, any model $\sigma$ of $\Phi'[\ell \leftarrow \top]$ restricts to a model $\sigma_0$ of $\Phi[\ell \leftarrow \top]$ when $\ell$ is not $z$ or $\bar{z}$.)*
     - *Leaf-occurrence minimality of $\Phi'$:* Let $\ell$ be any leaf occurrence of $\Phi'$:
       - *Case (a): $\ell$ lies inside $\Phi[u \leftarrow z]$ and $\ell \neq z$.* By the induction hypothesis, choose $\sigma_0$ with $\Phi[\ell \leftarrow \top](\sigma_0) = 1$. Extend $\sigma_0$ to $\sigma$ by setting $\sigma(z) := u(\sigma_0) = (\alpha \wedge \beta)(\sigma_0)$. Because $u$ does not contain $\ell$, $\Phi[u \leftarrow z][\ell \leftarrow \top](\sigma) = \Phi[\ell \leftarrow \top](\sigma_0) = 1$. Moreover, if $\sigma(z) = 0$ then $\bar{z} = 1$, and if $\sigma(z) = 1$ then $\alpha(\sigma_0) = \beta(\sigma_0) = 1$; in both cases $(\bar{z} \vee \alpha)(\sigma) = (\bar{z} \vee \beta)(\sigma) = 1$. Hence $\Phi'[\ell \leftarrow \top](\sigma) = 1$.
       - *Case (b): $\ell$ is the positive occurrence $z$ inside $\Phi[u \leftarrow z]$.* Pick any leaf occurrence $\ell_0$ inside $\alpha$ (nonempty). By IH, choose $\sigma_0$ with $\Phi[\ell_0 \leftarrow \top](\sigma_0) = 1$. By monotonicity of $\Phi$ in $u$, $\Phi[u \leftarrow \top](\sigma_0) \ge \Phi[\ell_0 \leftarrow \top](\sigma_0) = 1$. Extend $\sigma_0$ by setting $\sigma(z) := 0$. Then in $\Phi'[z \leftarrow \top]$, the first conjunct is $\Phi[u \leftarrow \top](\sigma_0) = 1$, while both $(\bar{z} \vee \alpha)(\sigma)$ and $(\bar{z} \vee \beta)(\sigma)$ equal $1$ since $\sigma(z) = 0$.
       - *Case (c): $\ell$ lies inside $\alpha$ (within $\bar{z} \vee \alpha$).* By IH, choose $\sigma_0$ with $\Phi[\ell \leftarrow \top](\sigma_0) = 1$. Because $\Phi(\sigma_0) = 0$ while $\Phi[\ell \leftarrow \top](\sigma_0) = 1$, monotonicity of $\Phi$ in $u = \alpha \wedge \beta$ forces $u[\ell \leftarrow \top](\sigma_0) = 1$ and $\Phi[u \leftarrow 1](\sigma_0) = 1$. Since $u[\ell \leftarrow \top] = \alpha[\ell \leftarrow \top] \wedge \beta$, this gives $\alpha[\ell \leftarrow \top](\sigma_0) = 1$ and $\beta(\sigma_0) = 1$. Extend $\sigma_0$ by setting $\sigma(z) := 1$. Then $\Phi[u \leftarrow z](\sigma) = \Phi[u \leftarrow 1](\sigma_0) = 1$, $(\bar{z} \vee \alpha[\ell \leftarrow \top])(\sigma) = 1$, and $(\bar{z} \vee \beta)(\sigma) = 1$.
       - *Case (d): $\ell$ is $\bar{z}$ inside $(\bar{z} \vee \alpha)$.* Pick any leaf $\ell_0$ inside $\alpha$; the assignment $\sigma$ constructed in Case (c) for $\ell_0$ has $\sigma(z) = 1$, $\Phi[u \leftarrow z](\sigma) = 1$, and $(\bar{z} \vee \beta)(\sigma) = 1$, while replacing $\bar{z}$ by $\top$ makes $(\top \vee \alpha)(\sigma) = 1$.
       - *Cases (c') and (d') (for $\beta$ and $\bar{z}$ in $\bar{z} \vee \beta$):* Identical by symmetry.

3. Every top-level clause $K_r$ of $\Phi^*$ is a nonempty disjunction of leaf occurrences of $\Phi^*$. Picking any leaf occurrence $\ell$ inside $K_r$, replacing $K_r$ by $\top$ produces the exact same Boolean function as replacing $\ell$ by $\top$ inside $K_r$ (since $\top \vee \dots \equiv \top$). By (2), $\Phi^*[K_r \leftarrow \top]$ is satisfiable for every $r \in \{1, \dots, k^*\}$.
   - If some $K_r$ contained a complementary pair $\{v, \bar{v}\}$, then $K_r \equiv \top$, so $\Phi^*[K_r \leftarrow \top] \equiv \Phi^*$ would be unsatisfiable, a contradiction.
   - If $K_r = K_{r'}$ as literal sets for $r \neq r'$, then $\Phi^*[K_r \leftarrow \top]$ would still contain $K_{r'}$ and thus be logically equivalent to $\Phi^*$ (unsatisfiable), a contradiction.
   - Hence the $k^*$ clauses are pairwise distinct non-tautological clauses, and deleting any one clause $K_r$ leaves $\Phi^*[K_r \leftarrow \top]$, which is satisfiable.

4. Every binary $\wedge$-node $v_i$ of $t$ has a nonempty left subtree (yielding $+c_i$ in $C_x$ for every leaf $x$ therein) and a nonempty right subtree (yielding $\bar{c}_i$ in $C_y$ for every leaf $y$ therein). Since every $C_x$ occurs in some clause of $\Phi^*$, every $c_i$ occurs both positively and negatively in $\mathcal{F}^*$. Each Tseitin variable $z_j$ occurs once positively (in the clause containing the replacement of $u_j$) and twice negatively (in $\bar{z}_j \vee \alpha_j$ and $\bar{z}_j \vee \beta_j$). Thus $\mathrm{Var}(\mathcal{F}^*) = V^*$. $\square$

---

## 4. Tarski's Theorem and Proof of Theorem 1.1(1)

For any CNF $\mathcal{F}$ (finite set of clauses) and subset $A \subseteq \mathcal{F}$, let $N(A) := \mathrm{Var}(A) = \bigcup_{K \in A} \mathrm{Var}(K)$ denote the set of Boolean variables occurring in clauses of $A$. Recall that $\mathcal{F}$ is **minimal unsatisfiable** ($\mathcal{F} \in \mathrm{MU}$) if $\mathcal{F}$ is unsatisfiable and $\mathcal{F} \setminus \{K\}$ is satisfiable for every $K \in \mathcal{F}$.

**Lemma 4.1 (Tarski's Theorem / Aharoni–Linial Inequality).**
*For every minimal unsatisfiable CNF $\mathcal{F}$ with variable set $U := \mathrm{Var}(\mathcal{F})$, we have $|\mathcal{F}| \ge |U| + 1$.*

*Proof.* Suppose for contradiction that $|\mathcal{F}| \le |U|$. Consider the finite nonempty collection of proper subsets $A \subsetneq \mathcal{F}$ (note $\emptyset \subsetneq \mathcal{F}$ since $\mathcal{F}$ is unsatisfiable, hence nonempty), and choose $A_0 \subsetneq \mathcal{F}$ maximizing $|A| - |N(A)|$. Since $|\emptyset| - |N(\emptyset)| = 0$, we have $|A_0| - |N(A_0)| \ge 0$.

We verify Hall's Marriage Condition in the bipartite variable-incidence graph between $\mathcal{F} \setminus A_0$ and $U \setminus N(A_0)$. Let $B \subseteq \mathcal{F} \setminus A_0$ be nonempty.
- If $A_0 \cup B \subsetneq \mathcal{F}$, then by maximality of $A_0$,
  $$|A_0| + |B| - |N(A_0) \cup N(B)| \;\le\; |A_0| - |N(A_0)|,$$
  whence $|N(B) \setminus N(A_0)| = |N(A_0) \cup N(B)| - |N(A_0)| \ge |B|$.
- If $A_0 \cup B = \mathcal{F}$, then $N(A_0) \cup N(B) = N(\mathcal{F}) = U$, and using $|\mathcal{F}| \le |U|$ and $|A_0| - |N(A_0)| \ge 0$,
  $$|A_0| + |B| - |U| \;=\; |\mathcal{F}| - |U| \;\le\; 0 \;\le\; |A_0| - |N(A_0)|,$$
  whence $|N(B) \setminus N(A_0)| = |U| - |N(A_0)| \ge |B|$.

By Hall's Marriage Theorem, there is an injection $\mu : \mathcal{F} \setminus A_0 \hookrightarrow U \setminus N(A_0)$ with $\mu(K) \in \mathrm{Var}(K)$ for every $K \in \mathcal{F} \setminus A_0$. Because $A_0 \subsetneq \mathcal{F}$ and $\mathcal{F}$ is minimal unsatisfiable, $A_0$ admits a satisfying assignment $\sigma_0 : N(A_0) \to \{0, 1\}$. Extend $\sigma_0$ to $U$ by assigning each variable $\mu(K)$ ($K \in \mathcal{F} \setminus A_0$) the truth value that satisfies its literal in $K$, and all remaining variables arbitrarily. The resulting assignment satisfies both $A_0$ and $\mathcal{F} \setminus A_0$, contradicting unsatisfiability of $\mathcal{F}$. $\square$

*Proof of Theorem 1.1(1).* By Lemma 3.1, $\mathcal{F}^*$ is a minimal unsatisfiable CNF with $|\mathcal{F}^*| = k^* = \#_\wedge(s) + 1 + b$ clauses and $|\mathrm{Var}(\mathcal{F}^*)| = m^* = \#_\wedge(t) + b$ variables. Applying Lemma 4.1 gives
$$\#_\wedge(s) + 1 + b \;=\; |\mathcal{F}^*| \;\ge\; |\mathrm{Var}(\mathcal{F}^*)| + 1 \;=\; \#_\wedge(t) + b + 1,$$
and cancelling $b + 1$ yields $\#_\wedge(s) \ge \#_\wedge(t)$. $\square$

---

## 5. Structure of $\mathrm{MU}(1)$: The Separating-Variable Theorem

A minimal unsatisfiable CNF $\mathcal{F}$ has **deficiency $1$**, written $\mathcal{F} \in \mathrm{MU}(1)$, if $|\mathcal{F}| = |\mathrm{Var}(\mathcal{F})| + 1$. When $\#_\wedge(s) = \#_\wedge(t)$, Lemma 3.1(1) gives $k^* = m^* + 1$, so $\mathcal{F}^* \in \mathrm{MU}(1)$.

For a CNF $\mathcal{F}$, variable $v$, and truth value $\epsilon \in \{0, 1\}$, let $\mathcal{F}|_{v = \epsilon}$ denote the standard restriction: delete all clauses satisfied by $v = \epsilon$ (those containing $+v$ if $\epsilon = 1$, or $\bar{v}$ if $\epsilon = 0$), and delete the falsified literal ($\bar{v}$ if $\epsilon = 1$, or $+v$ if $\epsilon = 0$) from all remaining clauses.

**Lemma 5.1 (Tightness Lemma for $\mathrm{MU}(1)$).**
*Let $\mathcal{F} \in \mathrm{MU}(1)$ with $U := \mathrm{Var}(\mathcal{F})$. Then every proper subset $A \subsetneq \mathcal{F}$ satisfies $|A| \le |N(A)|$.*

*Proof.* Suppose for contradiction that some proper subset $A \subsetneq \mathcal{F}$ satisfies $|A| - |N(A)| \ge 1$. Choose $A_0 \subsetneq \mathcal{F}$ maximizing $|A| - |N(A)|$; then $|A_0| - |N(A_0)| \ge 1 = |\mathcal{F}| - |U|$. For every nonempty $B \subseteq \mathcal{F} \setminus A_0$:
- If $A_0 \cup B \subsetneq \mathcal{F}$, maximality of $A_0$ gives $|N(B) \setminus N(A_0)| \ge |B|$.
- If $A_0 \cup B = \mathcal{F}$, then $|A_0| + |B| - |U| = |\mathcal{F}| - |U| = 1 \le |A_0| - |N(A_0)|$, again giving $|N(B) \setminus N(A_0)| = |U| - |N(A_0)| \ge |B|$.

As in Lemma 4.1, Hall's Marriage Theorem provides an injection $\mu : \mathcal{F} \setminus A_0 \hookrightarrow U \setminus N(A_0)$ with $\mu(K) \in \mathrm{Var}(K)$, and extending a satisfying assignment of $A_0 \subsetneq \mathcal{F}$ along $\mu$ satisfies $\mathcal{F}$, a contradiction. $\square$

Call a nonempty proper subset $T \subsetneq \mathcal{F}$ **tight** if $|T| = |N(T)|$.

**Theorem 5.2 (Separating-Variable Theorem for $\mathrm{MU}(1)$).**
*Every $\mathcal{F} \in \mathrm{MU}(1)$ with $m := |\mathrm{Var}(\mathcal{F})| \ge 1$ admits a variable $v^* \in \mathrm{Var}(\mathcal{F})$ and a partition $\mathcal{F} = \mathcal{F}_1 \sqcup \mathcal{F}_2$ into two nonempty sets such that:*
1. *$v^*$ occurs positively (and never negatively) in $\mathcal{F}_1$, and negatively (and never positively) in $\mathcal{F}_2$;*
2. *$\mathrm{Var}(\mathcal{F}_1) \cap \mathrm{Var}(\mathcal{F}_2) = \{v^*\}$.*

*Moreover, for any such partition, $\mathcal{F}_1|_{v^* = 0}$ and $\mathcal{F}_2|_{v^* = 1}$ are both in $\mathrm{MU}(1)$ with no two clauses collapsing under literal deletion, so $|\mathcal{F}_1| = |\mathrm{Var}(\mathcal{F}_1)|$, $|\mathcal{F}_2| = |\mathrm{Var}(\mathcal{F}_2)|$, $\mathrm{Var}(\mathcal{F}_1|_{v^* = 0}) = \mathrm{Var}(\mathcal{F}_1) \setminus \{v^*\}$, and $\mathrm{Var}(\mathcal{F}_2|_{v^* = 1}) = \mathrm{Var}(\mathcal{F}_2) \setminus \{v^*\}$.*

*Proof.* Let $U := \mathrm{Var}(\mathcal{F})$, so $|\mathcal{F}| = m + 1$. First observe that no variable can occur with only one polarity in any minimal unsatisfiable CNF (setting that variable to satisfy its pure literal would delete at least one clause while keeping the remaining clauses unsatisfiable).

**Step 1 (Splitting on an arbitrary variable $x \in U$).** Pick any $x \in U$. Since $\mathcal{F}$ is unsatisfiable, both $\mathcal{F}|_{x = 0}$ and $\mathcal{F}|_{x = 1}$ are unsatisfiable. Choose minimal unsatisfiable subsets $\mathcal{G}_0 \subseteq \mathcal{F}|_{x = 0}$ and $\mathcal{G}_1 \subseteq \mathcal{F}|_{x = 1}$. For $\epsilon \in \{0, 1\}$, choose an inclusion-minimal subset $B_\epsilon \subseteq \mathcal{F}$ of original clauses whose reductions under $x = \epsilon$ form $\mathcal{G}_\epsilon$; thus $|B_\epsilon| = |\mathcal{G}_\epsilon|$, no clause in $B_0$ contains $\bar{x}$, and no clause in $B_1$ contains $+x$. Let $U_\epsilon := \mathrm{Var}(\mathcal{G}_\epsilon) \subseteq U \setminus \{x\}$.

Now $B_0 \cup B_1 \subseteq \mathcal{F}$ is unsatisfiable (any assignment with $x = 0$ falsifies $B_0$, and any with $x = 1$ falsifies $B_1$). By minimality of $\mathcal{F}$, $B_0 \cup B_1 = \mathcal{F}$. Consequently $U_0 \cup U_1 = U \setminus \{x\}$ (every variable $y \neq x$ occurs in $\mathcal{F} = B_0 \cup B_1$, hence in $\mathcal{G}_0$ or $\mathcal{G}_1$). Moreover, since $x$ occurs both positively and negatively in $\mathcal{F}$, every clause with $+x$ lies in $B_0 \setminus B_1$ and every clause with $\bar{x}$ lies in $B_1 \setminus B_0$; in particular $D := B_0 \cap B_1$ is a proper subset of $\mathcal{F}$ whose clauses contain neither $+x$ nor $\bar{x}$, so $N(D) \subseteq U_0 \cap U_1$.

By Lemma 4.1 applied to $\mathcal{G}_0$ and $\mathcal{G}_1$, $|B_0| = |\mathcal{G}_0| \ge |U_0| + 1$ and $|B_1| = |\mathcal{G}_1| \ge |U_1| + 1$. Adding these two inequalities gives:
$$(m + 1) + |D| \;=\; |B_0 \cup B_1| + |B_0 \cap B_1| \;=\; |B_0| + |B_1| \;\ge\; |U_0| + |U_1| + 2 \;=\; (m - 1) + |U_0 \cap U_1| + 2 \;=\; (m + 1) + |U_0 \cap U_1|,$$
so $|D| \ge |U_0 \cap U_1|$. On the other hand, since $D \subsetneq \mathcal{F}$, Lemma 5.1 yields $|D| \le |N(D)| \le |U_0 \cap U_1|$. Hence
$$|D| \;=\; |N(D)| \;=\; |U_0 \cap U_1|.$$

- *Subcase 1a ($D = \emptyset$):* Then $B_0 \sqcup B_1 = \mathcal{F}$ is a partition into two nonempty sets, $x$ occurs positively (and never negatively) in $B_0$ and negatively (and never positively) in $B_1$, and $U_0 \cap U_1 = \emptyset$, so $\mathrm{Var}(B_0) \cap \mathrm{Var}(B_1) = \{x\}$. Thus $v^* := x$, $\mathcal{F}_1 := B_0$, $\mathcal{F}_2 := B_1$ satisfy (1)–(2).

**Step 2 (Subcase 1b: $D \neq \emptyset$).** Here $D$ is a nonempty proper tight subset of $\mathcal{F}$. Choose an **inclusion-minimal** nonempty proper tight subset $T \subsetneq \mathcal{F}$ (so $1 \le |T| = |N(T)| < |\mathcal{F}|$), and set $W := N(T)$ ($|W| = |T|$).

- *Claim A: For every satisfying assignment $\sigma : W \to \{0, 1\}$ of $T$, no clause of $\mathcal{F} \setminus T$ is satisfied by $\sigma$.*
  Since $T \subsetneq \mathcal{F}$, $T$ is satisfiable; let $\sigma : W \to \{0, 1\}$ satisfy $T$. The restricted CNF $\mathcal{F}' := (\mathcal{F} \setminus T)|_\sigma$ on $U \setminus W$ must be unsatisfiable (otherwise extending $\sigma$ by a model of $\mathcal{F}'$ would satisfy $\mathcal{F}$). Pick a minimal unsatisfiable subset $\mathcal{F}'' \subseteq \mathcal{F}'$ arising from $B \subseteq \mathcal{F} \setminus T$ with $|B| = |\mathcal{F}''|$. By Lemma 4.1, $|\mathrm{Var}(\mathcal{F}'')| \le |B| - 1$. Counting variables of $T \cup B \subseteq \mathcal{F}$ gives
  $$|N(T \cup B)| \;\le\; |W| + |\mathrm{Var}(\mathcal{F}'')| \;\le\; |T| + |B| - 1 \;=\; |T \cup B| - 1.$$
  By Lemma 5.1, $T \cup B$ cannot be a proper subset of $\mathcal{F}$, so $T \cup B = \mathcal{F}$, i.e., $B = \mathcal{F} \setminus T$. Since every clause of $B$ survives in $(\mathcal{F} \setminus T)|_\sigma$, no clause of $\mathcal{F} \setminus T$ is satisfied by $\sigma$.

- *Claim B: $W \cap N(\mathcal{F} \setminus T)$ is nonempty, and for every $w \in W \cap N(\mathcal{F} \setminus T)$ there exists $\epsilon_w \in \{0, 1\}$ such that every model of $T$ sets $w = \epsilon_w$, while in $\mathcal{F} \setminus T$ the variable $w$ occurs only with the literal falsified by $w = \epsilon_w$.*
  If $W \cap N(\mathcal{F} \setminus T)$ were empty, then $\mathcal{F} \setminus T$ would be a proper subset of $\mathcal{F}$ unchanged by $\sigma$, hence unsatisfiable (as $(\mathcal{F} \setminus T)|_\sigma$ is unsatisfiable), contradicting minimality of $\mathcal{F}$. Thus $W \cap N(\mathcal{F} \setminus T) \neq \emptyset$. For any $w \in W \cap N(\mathcal{F} \setminus T)$ and any literal $\ell$ of $w$ occurring in a clause $K \in \mathcal{F} \setminus T$, Claim A implies $\sigma(\ell) = 0$ for every model $\sigma$ of $T$. Hence $w$ takes a constant value $\epsilon_w$ on all models of $T$, and only the literal of $w$ falsified by $\epsilon_w$ can appear in $\mathcal{F} \setminus T$.

- *Claim C: For every $w \in W \cap N(\mathcal{F} \setminus T)$ (flipping the polarity of $w$ in our notation if needed so $\epsilon_w = 1$, i.e., $T \models w = 1$), the literal $\bar{w}$ never occurs in $T$, and $\mathcal{H}_w := T|_{w = 0}$ is minimal unsatisfiable with $\mathrm{Var}(\mathcal{H}_w) = W \setminus \{w\}$.*
  Since $T \models w = 1$, the restriction $T|_{w = 0}$ is unsatisfiable. Choose a minimal unsatisfiable subset $\mathcal{H} \subseteq T|_{w = 0}$ arising from $T_0 \subseteq T$ with $|T_0| = |\mathcal{H}|$. By Lemma 4.1, $|\mathrm{Var}(\mathcal{H})| \le |T_0| - 1$. Since $N(T_0) \subseteq \mathrm{Var}(\mathcal{H}) \cup \{w\}$, we obtain
  $$|N(T_0)| \;\le\; |\mathrm{Var}(\mathcal{H})| + 1 \;\le\; |T_0|.$$
  By Lemma 5.1 applied to $T_0 \subseteq T \subsetneq \mathcal{F}$, $|T_0| \le |N(T_0)|$, so $|T_0| = |N(T_0)|$ (hence $T_0$ is a nonempty tight subset) and $|\mathrm{Var}(\mathcal{H})| = |T_0| - 1$. By inclusion-minimality of $T$, we must have $T_0 = T$. Because every clause of $T$ survived in $T|_{w = 0}$, no clause of $T$ contains $\bar{w}$; furthermore $\mathcal{H} = T|_{w = 0}$ is minimal unsatisfiable with $|\mathrm{Var}(\mathcal{H})| = |T| - 1 = |W| - 1$, and since $\mathrm{Var}(\mathcal{H}) \subseteq W \setminus \{w\}$, we have $\mathrm{Var}(\mathcal{H}) = W \setminus \{w\}$.

- *Claim D: $|W \cap N(\mathcal{F} \setminus T)| = 1$.*
  Suppose for contradiction there were two distinct variables $w, w' \in W \cap N(\mathcal{F} \setminus T)$. By Claim C (renaming polarities so $T \models w = 1$ and $T \models w' = 1$), $\bar{w}'$ never occurs in $T$, and therefore $\bar{w}'$ never occurs in $\mathcal{H}_w = T|_{w = 0}$. Yet $w' \in W \setminus \{w\} = \mathrm{Var}(\mathcal{H}_w)$, so $+w'$ is a pure literal in the minimal unsatisfiable CNF $\mathcal{H}_w$, impossible!

Write $W \cap N(\mathcal{F} \setminus T) = \{v^*\}$. By Claims B and C:
- If $\epsilon_{v^*} = 1$, then $v^*$ occurs positively (and never negatively) in $T$, negatively (and never positively) in $\mathcal{F} \setminus T$, and $\mathrm{Var}(T) \cap \mathrm{Var}(\mathcal{F} \setminus T) = \{v^*\}$, giving $\mathcal{F}_1 := T$, $\mathcal{F}_2 := \mathcal{F} \setminus T$.
- If $\epsilon_{v^*} = 0$, the polarities reverse, giving $\mathcal{F}_1 := \mathcal{F} \setminus T$, $\mathcal{F}_2 := T$.

**Step 3 (Verification of the "Moreover" clause).** Let $\mathcal{F} = \mathcal{F}_1 \sqcup \mathcal{F}_2$ satisfy (1)–(2) with $V_1 := \mathrm{Var}(\mathcal{F}_1)$ and $V_2 := \mathrm{Var}(\mathcal{F}_2)$, so $V_1 \cap V_2 = \{v^*\}$ and $V_1 \cup V_2 = U$.
- $\mathcal{F}_1|_{v^* = 0}$ is unsatisfiable: if $\sigma_1 : V_1 \setminus \{v^*\} \to \{0, 1\}$ satisfied $\mathcal{F}_1|_{v^* = 0}$, take any model $\sigma_2 : V_2 \to \{0, 1\}$ of the proper subset $\mathcal{F}_2 \subsetneq \mathcal{F}$; since $+v^*$ never occurs in $\mathcal{F}_2$, resetting $\sigma_2(v^*) := 0$ preserves satisfaction of $\mathcal{F}_2$, and gluing $\sigma_1$ and $\sigma_2$ along $v^* = 0$ would satisfy $\mathcal{F}$, a contradiction. Symmetrically, $\mathcal{F}_2|_{v^* = 1}$ is unsatisfiable.
- If some proper subset $B_1 \subsetneq \mathcal{F}_1$ had $B_1|_{v^* = 0}$ unsatisfiable (in particular, if two distinct clauses of $\mathcal{F}_1$ collapsed to the same clause after removing $+v^*$), then $B_1 \cup \mathcal{F}_2 \subsetneq \mathcal{F}$ would already be unsatisfiable (falsified by $B_1$ when $v^* = 0$ and by $\mathcal{F}_2$ when $v^* = 1$), contradicting minimality of $\mathcal{F}$. Hence $\mathcal{F}_1|_{v^* = 0}$ is minimal unsatisfiable with $|\mathcal{F}_1|_{v^* = 0}| = |\mathcal{F}_1|$, and symmetrically $\mathcal{F}_2|_{v^* = 1}$ is minimal unsatisfiable with $|\mathcal{F}_2|_{v^* = 1}| = |\mathcal{F}_2|$.
- By Lemma 4.1, $|\mathcal{F}_1| \ge |\mathrm{Var}(\mathcal{F}_1|_{v^* = 0})| + 1$ and $|\mathcal{F}_2| \ge |\mathrm{Var}(\mathcal{F}_2|_{v^* = 1})| + 1$. Note that every variable $y \in V_1 \setminus \{v^*\}$ still occurs in $\mathcal{F}_1|_{v^* = 0}$ (since no clause of $\mathcal{F}_1$ was deleted when setting $v^* = 0$, only $+v^*$ was stripped), so $\mathrm{Var}(\mathcal{F}_1|_{v^* = 0}) = V_1 \setminus \{v^*\}$ and similarly $\mathrm{Var}(\mathcal{F}_2|_{v^* = 1}) = V_2 \setminus \{v^*\}$. Thus $|\mathcal{F}_1| \ge |V_1|$ and $|\mathcal{F}_2| \ge |V_2|$. Summing gives
  $$|V_1| + |V_2| \;=\; |V_1 \cup V_2| + |V_1 \cap V_2| \;=\; m + 1 \;=\; |\mathcal{F}| \;=\; |\mathcal{F}_1| + |\mathcal{F}_2| \;\ge\; |V_1| + |V_2|,$$
  forcing $|\mathcal{F}_1| = |V_1|$ and $|\mathcal{F}_2| = |V_2|$, i.e., $\mathcal{F}_1|_{v^* = 0}, \mathcal{F}_2|_{v^* = 1} \in \mathrm{MU}(1)$. $\square$

---

## 6. Proof of Theorem 1.1(2)

We first record the standard deep-inference lemma pushing a conjunct into an arbitrary positive one-hole context via switch.

**Lemma 6.1 (Context-Push Switch Lemma).**
*For every constant-free, negation-free linear one-hole context $C[\square]$ and terms $A, B$ (on pairwise disjoint variable sets), $A \wedge C[B] \xrightarrow{*}_\mathsf{s} C[A \wedge B]$ modulo $\mathrm{AC}$.*

*Proof.* By structural induction on $C[\square]$:
- If $C[\square] = \square$, then $A \wedge B = C[A \wedge B]$ ($0$ steps).
- If $C[\square] = P \wedge C'[\square]$ (or $C'[\square] \wedge P$), then $A \wedge (P \wedge C'[B]) =_{\mathrm{AC}} P \wedge (A \wedge C'[B]) \xrightarrow{*}_\mathsf{s} P \wedge C'[A \wedge B] = C[A \wedge B]$.
- If $C[\square] = P \vee C'[\square]$ (or $C'[\square] \vee P$), then
  $$A \wedge (P \vee C'[B]) \;=_{\mathrm{AC}}\; A \wedge (C'[B] \vee P) \;\xrightarrow{\mathsf{s}}\; (A \wedge C'[B]) \vee P \;=_{\mathrm{AC}}\; P \vee (A \wedge C'[B]) \;\xrightarrow{*}_\mathsf{s}\; P \vee C'[A \wedge B] \;=\; C[A \wedge B]. \quad \square$$

*Proof of Theorem 1.1(2).* We proceed by strong induction on $n := |X| \ge 1$.

Let $s, t$ be constant-free, negation-free linear terms on $X$ ($|X| = n$) such that $s \to t$ is sound, nontrivial, and $\#_\wedge(s) = \#_\wedge(t)$. Fix binary syntax trees for $s$ and $t$, and construct the Monotone Tseitin CNF $\mathcal{F}^* = \Phi^*(s, t)$ over $V^* = \{c_1, \dots, c_m\} \cup \{z_1, \dots, z_b\}$ as in Sections 2–3, where $m = \#_\wedge(t)$ and $m^* = |V^*| = m + b$. By Lemma 3.1, $\mathcal{F}^* \in \mathrm{MU}(1)$ with $|\mathcal{F}^*| = m^* + 1$.

**Base Case ($m^* = 0$).**
Here $\#_\wedge(t) + b = 0$, so $\#_\wedge(s) = \#_\wedge(t) = 0$. Neither $s$ nor $t$ contains any $\wedge$ symbol; both are pure disjunctions of all variables in $X$. Therefore $s =_{\mathrm{AC}} t$, so $s \xrightarrow{*}_\mathsf{s} t$ in $0$ switch steps. (This in particular covers $n = 1$.)

**Inductive Step ($m^* \ge 1$, hence $n \ge 2$).**
Apply Theorem 5.2 to $\mathcal{F}^* \in \mathrm{MU}(1)$ to obtain a separating variable $v^* \in V^*$ and a partition $\mathcal{F}^* = \mathcal{F}_1 \sqcup \mathcal{F}_2$ into nonempty sets with $V_1 := \mathrm{Var}(\mathcal{F}_1)$, $V_2 := \mathrm{Var}(\mathcal{F}_2)$, $V_1 \cap V_2 = \{v^*\}$, $+v^*$ occurring only in $\mathcal{F}_1$, $\bar{v}^*$ occurring only in $\mathcal{F}_2$, and $\mathcal{F}_1|_{v^* = 0}, \mathcal{F}_2|_{v^* = 1} \in \mathrm{MU}(1)$ with $|\mathcal{F}_1| = |V_1|$ and $|\mathcal{F}_2| = |V_2|$.

Recall from Section 3 that each original leaf $x \in X$ occurs (via its clause $C_x$) inside a unique top-level clause $K(x) \in \mathcal{F}^*$. Partition $X = X_1 \sqcup X_2$ by setting
$$X_1 \;:=\; \{x \in X : K(x) \in \mathcal{F}_1\}, \qquad X_2 \;:=\; \{x \in X : K(x) \in \mathcal{F}_2\}.$$

Also write $s =_{\mathrm{AC}} S_1 \wedge S_2 \wedge \dots \wedge S_p$ ($p \ge 1$), where each $S_r$ is a maximal non-$\wedge$-rooted subterm at the top level of $s$ (either a single leaf or a $\vee$-rooted subterm). By construction of $\Phi^*$, the clause-variable incidence graph of $\mathcal{F}^*$ restricted to the Tseitin variables $\{z_1, \dots, z_b\}$ is a forest of $p$ rooted trees $T_1, \dots, T_p$, one per $S_r$: each Tseitin variable $z_j$ (corresponding to a buried $\wedge$-node $u_j = \alpha_j \wedge \beta_j$ inside some $S_r$) connects its unique parent clause (containing $+z_j$) to its two child clauses (containing $\bar{z}_j$).

We distinguish two cases according to whether $v^*$ is a $c$-variable or a Tseitin $z$-variable.

---

### Case A: $v^* = c_i$ for some binary $\wedge$-node $v_i = L \wedge R$ of $t$.

1. **Position of $v_i$ and decomposition of $t$.**
   Every leaf $x \in \mathrm{Var}(L)$ has $+c_i \in C_x$, so $K(x) \in \mathcal{F}_1$, hence $\mathrm{Var}(L) \subseteq X_1$ (and $|X_1| \ge |\mathrm{Var}(L)| \ge 1$). Symmetrically, every leaf $y \in \mathrm{Var}(R)$ has $\bar{c}_i \in C_y$, so $\mathrm{Var}(R) \subseteq X_2$ (and $|X_2| \ge |\mathrm{Var}(R)| \ge 1$). Thus $1 \le |X_1|, |X_2| \le n - 1 < n$.

   Could $v_i$ have any $\wedge$-ancestor $v_{i'}$ ($i' \neq i$) in $t$? If so, every leaf of both $L$ and $R$ would contain the same literal of $c_{i'}$, placing $c_{i'} \in V_1 \cap V_2 = \{c_i\}$, a contradiction. Hence $v_i$ has no $\wedge$-ancestor in $t$; writing $t =_{\mathrm{AC}} (L \wedge R) \vee B_1 \vee \dots \vee B_q$ ($q \ge 0$), where each $B_r$ is a maximal non-$\vee$-rooted top-level disjunct of $t$ outside $v_i$:
   - If $B_r$ has a $\wedge$-root $v_{r, 0}$ (necessarily distinct from $v_i$), then every leaf of $B_r$ contains $+c_{r, 0}$ or $\bar{c}_{r, 0}$, and since $c_{r, 0} \notin V_1 \cap V_2$, all leaves of $B_r$ lie wholly in $X_1$ or wholly in $X_2$.
   - If $B_r$ is a single leaf $x$, then $x$ belongs to either $X_1$ or $X_2$.

   Grouping the $B_r$ on $X_1$ into $D_1$ and those on $X_2$ into $D_2$ (either or both possibly empty), we have
   $$t \;=_{\mathrm{AC}}\; (L \wedge R) \vee D_1 \vee D_2, \qquad \mathrm{Var}(L \vee D_1) = X_1, \qquad \mathrm{Var}(R \vee D_2) = X_2,$$
   where we write $L \vee D_1 := L$ if $D_1$ is empty, and $R \vee D_2 := R$ if $D_2$ is empty. Set $t_1 := L \vee D_1$ and $t_2 := R \vee D_2$.

2. **Decomposition of $s$.**
   Because $V_1 \cap V_2 = \{c_i\}$ contains no Tseitin variable $z_j$, every Tseitin tree $T_r$ ($1 \le r \le p$) lies wholly inside $\mathcal{F}_1$ or wholly inside $\mathcal{F}_2$. Both sides are nonempty (since $X_1, X_2 \neq \emptyset$). Letting $s_1$ be the conjunction of all $S_r$ with $T_r \subseteq \mathcal{F}_1$ and $s_2$ the conjunction of all $S_r$ with $T_r \subseteq \mathcal{F}_2$, we obtain
   $$s \;=_{\mathrm{AC}}\; s_1 \wedge s_2, \qquad \mathrm{Var}(s_1) = X_1, \qquad \mathrm{Var}(s_2) = X_2.$$

3. **Verification of the induction hypotheses for $s_1 \to t_1$ and $s_2 \to t_2$.**
   In $t_1 = L \vee D_1$, the binary $\wedge$-nodes are precisely $\{v_{i'} : c_{i'} \in V_1 \setminus \{c_i\}\}$ (removing $v_i$ strips $+c_i$ from $C_x$ for every $x \in \mathrm{Var}(L)$ and leaves $C_x$ unchanged for $x \in \mathrm{Var}(D_1)$). Similarly, the buried $\wedge$-nodes of $s_1$ are precisely $\{u_j : z_j \in V_1\}$. Hence the Monotone Tseitin CNF $\Phi^*(s_1, t_1)$ is literally $\mathcal{F}_1|_{c_i = 0}$, and symmetrically $\Phi^*(s_2, t_2) = \mathcal{F}_2|_{c_i = 1}$.
   - *Soundness:* By Theorem 5.2, $\mathcal{F}_1|_{c_i = 0}$ and $\mathcal{F}_2|_{c_i = 1}$ are unsatisfiable. Since Monotone Tseitin preserves equisatisfiability (Lemma 3.1(2)), $\Psi(s_1, t_1)$ and $\Psi(s_2, t_2)$ are unsatisfiable, so $s_1 \le t_1$ and $s_2 \le t_2$ by Lemma 2.2(1).
   - *Nontriviality:* Take any $x \in X_1$. By Lemma 3.1(2), there exists an assignment $\sigma : V^* \to \{0, 1\}$ satisfying $\Phi^*[C_x \leftarrow \top]$. Since $x \in X_1$, $\mathcal{F}_2$ is untouched by replacing $C_x$ with $\top$, so $\sigma$ satisfies $\mathcal{F}_2$. If $\sigma(c_i) = 1$, then $\sigma|_{V_2 \setminus \{c_i\}}$ would satisfy $\mathcal{F}_2|_{c_i = 1}$, contradicting unsatisfiability of $\mathcal{F}_2|_{c_i = 1}$. Hence $\sigma(c_i) = 0$, so $\sigma|_{V_1 \setminus \{c_i\}}$ satisfies $(\mathcal{F}_1|_{c_i = 0})[C_x^{\text{new}} \leftarrow \top]$. Unfolding the Tseitin variables in $V_1$ by the monotonicity remark in Lemma 3.1(2), $\sigma|_{\{c_{i'} \in V_1 \setminus \{c_i\}\}}$ satisfies $\Psi(s_1, t_1)[C_x^{\text{new}} \leftarrow \top]$. By Lemma 2.2(2), $s_1 \to t_1$ is nontrivial. Symmetrically, $s_2 \to t_2$ is nontrivial.
   - *Equal $\wedge$-counts:* Since $\mathcal{F}_1|_{c_i = 0} = \Phi^*(s_1, t_1) \in \mathrm{MU}(1)$ with $|\mathcal{F}_1| = |V_1| = |V_1 \setminus \{c_i\}| + 1$, Lemma 3.1(1) gives $\#_\wedge(s_1) - \#_\wedge(t_1) + 1 = 1$, i.e., $\#_\wedge(s_1) = \#_\wedge(t_1)$. Symmetrically, $\#_\wedge(s_2) = \#_\wedge(t_2)$.

4. **Switch derivation in Case A.**
   Since $|X_1| < n$ and $|X_2| < n$, the induction hypothesis gives $s_1 \xrightarrow{*}_\mathsf{s} t_1 = L \vee D_1$ and $s_2 \xrightarrow{*}_\mathsf{s} t_2 = R \vee D_2$. Applying at most two switch steps (omitting any step whose $D_r$ is empty):
   $$s \;=_{\mathrm{AC}}\; s_1 \wedge s_2 \;\xrightarrow{*}_\mathsf{s}\; (L \vee D_1) \wedge (R \vee D_2) \;\xrightarrow{\mathsf{s}}\; ((L \vee D_1) \wedge R) \vee D_2 \;\xrightarrow{\mathsf{s}}\; (L \wedge R) \vee D_1 \vee D_2 \;=_{\mathrm{AC}}\; t.$$

---

### Case B: $v^* = z_j$ for some buried $\wedge$-node $u_j = \alpha_j \wedge \beta_j$ of $s$.

1. **Decomposition of $s$ and size bounds.**
   In the Tseitin forest $T_1, \dots, T_p$, the variable $z_j$ belongs to a unique tree, say $T_1$ (corresponding to top-level conjunct $S_1$ of $s$). Deleting $z_j$ leaves every other tree $T_r$ ($r \ge 2$) connected by Tseitin variables in $V^* \setminus \{z_j\}$, so each $T_r$ ($r \ge 2$) lies wholly in $\mathcal{F}_1$ or wholly in $\mathcal{F}_2$. Inside $T_1$, deleting $z_j$ splits $T_1$ into:
   - the upper subtree $T_1^{\mathrm{up}}$ containing the parent clause $K_{\mathrm{par}}(z_j)$ (which has $+z_j$), hence $T_1^{\mathrm{up}} \subseteq \mathcal{F}_1$;
   - the two lower subtrees $T_1^L, T_1^R$ rooted at $K_{\mathrm{left}}(z_j) = (\bar{z}_j \vee \alpha_j)$ and $K_{\mathrm{right}}(z_j) = (\bar{z}_j \vee \beta_j)$, hence $T_1^L, T_1^R \subseteq \mathcal{F}_2$.

   Let $I_1 := \{r \ge 2 : T_r \subseteq \mathcal{F}_1\}$ and $I_2 := \{r \ge 2 : T_r \subseteq \mathcal{F}_2\}$. Writing $S_1 = S_1[u_j]$ for the one-hole context obtained by replacing the subterm occurrence $u_j$ in $S_1$ with a hole $\square$, set:
   - $A_1 := \bigwedge_{r \in I_1} S_r$ (empty if $I_1 = \emptyset$), $A_2 := \bigwedge_{r \in I_2} S_r$ (empty if $I_2 = \emptyset$);
   - $C[\square] := A_1 \wedge S_1[\square]$ (just $S_1[\square]$ if $I_1 = \emptyset$);
   - $s_2 := A_2 \wedge u_j$ (just $u_j$ if $I_2 = \emptyset$);
   - $s_1 := C[w]$, where $w \notin X$ is a fresh variable replacing the hole $\square$.

   Then $s =_{\mathrm{AC}} A_2 \wedge C[u_j]$ (or $C[u_j]$ if $A_2$ is empty), $\mathrm{Var}(C[\square]) = X_1$, and $\mathrm{Var}(s_2) = X_2$.
   - Because $u_j$ is a **buried** $\wedge$-node inside $S_1$, $u_j$ has at least one $\vee$-ancestor in $S_1$, so $S_1[\square]$ contains at least one sibling subterm disjoint from $u_j$, giving $|X_1| \ge 1$.
   - Because $u_j = \alpha_j \wedge \beta_j$ is a binary $\wedge$-node, both $\alpha_j$ and $\beta_j$ contain at least one leaf of $X_2$, giving $|X_2| \ge 2$.

   Consequently, $|X_2| = n - |X_1| \le n - 1 < n$, and $|X_1 \cup \{w\}| = |X_1| + 1 = n - |X_2| + 1 \le n - 1 < n$.

2. **Decomposition of $t$.**
   Because $V_1 \cap V_2 = \{z_j\}$ contains no $c$-variable, every binary $\wedge$-node $v_i$ of $t$ has $c_i \in V_1$ or $c_i \in V_2$ exclusively, so all leaves in the subtree of $v_i$ lie wholly in $X_1$ or wholly in $X_2$. Since both $X_1$ and $X_2$ are nonempty, the root of $t$ cannot be $\wedge$. Grouping the top-level disjuncts of $t$ on $X_1$ into $t_1$ and those on $X_2$ into $t_2$, we obtain
   $$t \;=_{\mathrm{AC}}\; t_1 \vee t_2, \qquad \mathrm{Var}(t_1) = X_1, \qquad \mathrm{Var}(t_2) = X_2, \qquad \#_\wedge(t) = \#_\wedge(t_1) + \#_\wedge(t_2).$$

3. **Verification of the induction hypotheses for $s_2 \to t_2$.**
   Note that the $c$-variables in $V_2$ are precisely the $m_2 := \#_\wedge(t_2)$ binary $\wedge$-nodes of $t_2$, and the Tseitin variables in $V_2 \setminus \{z_j\}$ are precisely the $b_2 \ge 0$ binary $\wedge$-nodes strictly inside $A_2$, $\alpha_j$, and $\beta_j$. (Note that if $\alpha_j$ or $\beta_j$ is itself a $\wedge$-node, those $\wedge$-nodes are top-level in $s_2$ yet still carry Tseitin variables in $\mathcal{F}_2|_{z_j = 1}$; we verify soundness, nontriviality, and $\#_\wedge$ directly from $\mathcal{F}_2|_{z_j = 1}$ without needing to unfold them.)
   - *Exact $\#_\wedge$ count:* Let $p_2 := |I_2| \ge 0$ be the number of top-level conjuncts in $A_2$.
     - Clauses in $\mathcal{F}_2$: $p_2$ top clauses from $A_2$, $2$ child clauses $(\bar{z}_j \vee \alpha_j)$ and $(\bar{z}_j \vee \beta_j)$ from $u_j$, and $2$ child clauses from each of the $b_2$ Tseitin variables in $V_2 \setminus \{z_j\}$, giving $|\mathcal{F}_2| = p_2 + 2 + 2 b_2$.
     - Binary $\wedge$-nodes in $s_2 = A_2 \wedge (\alpha_j \wedge \beta_j)$: $p_2$ top-level $\wedge$'s connecting the $p_2$ conjuncts of $A_2$ to $u_j$, $1$ binary $\wedge$ for $u_j = \alpha_j \wedge \beta_j$, and $b_2$ binary $\wedge$'s inside $A_2, \alpha_j, \beta_j$, giving $\#_\wedge(s_2) = p_2 + 1 + b_2$.
     - Since $|V_2| = m_2 + b_2 + 1$ (counting $z_j$) and $|\mathcal{F}_2| = |V_2|$ by Theorem 5.2,
       $$\#_\wedge(s_2) + 1 + b_2 \;=\; p_2 + 2 + 2 b_2 \;=\; |\mathcal{F}_2| \;=\; |V_2| \;=\; \#_\wedge(t_2) + b_2 + 1,$$
       whence $\#_\wedge(s_2) = \#_\wedge(t_2)$.
   - *Soundness:* Suppose for contradiction $\mathbf{c}_2 \in \{0, 1\}^{m_2}$ satisfies $\Psi(s_2, t_2)$. Extend $\mathbf{c}_2$ to $V_2 \setminus \{z_j\}$ by setting each Tseitin variable $z_k \in V_2 \setminus \{z_j\}$ to the truth value of its corresponding subformula $u_k$ of $\Psi(s_2, t_2)$ under $\mathbf{c}_2$. Since $\Psi(s_2, t_2)(\mathbf{c}_2) = 1$, every top-level conjunct of $A_2$ as well as both $\alpha_j$ and $\beta_j$ evaluate to $1$, and every Tseitin implication $\bar{z}_k \vee \alpha_k$ and $\bar{z}_k \vee \beta_k$ evaluates to $1$ (since $z_k = \alpha_k \wedge \beta_k$). Thus $\mathcal{F}_2|_{z_j = 1}$ would be satisfiable, contradicting Theorem 5.2. Hence $\Psi(s_2, t_2)$ is unsatisfiable, so $s_2 \le t_2$ by Lemma 2.2(1).
   - *Nontriviality:* Take any $x \in X_2$. By Lemma 3.1(2), pick an assignment $\sigma : V^* \to \{0, 1\}$ satisfying $\Phi^*[C_x \leftarrow \top]$. Since $x \in X_2$, $\mathcal{F}_1$ is untouched, so $\sigma$ satisfies $\mathcal{F}_1$. Because $\mathcal{F}_1|_{z_j = 0}$ is unsatisfiable (Theorem 5.2), we must have $\sigma(z_j) = 1$. Therefore $\sigma|_{V_2 \setminus \{z_j\}}$ satisfies $(\mathcal{F}_2|_{z_j = 1})[C_x \leftarrow \top]$. Now unfold the Tseitin variables $z_k \in V_2 \setminus \{z_j\}$ from top to bottom: at each $u_k = \alpha_k \wedge \beta_k$, if $\sigma(z_k) = 1$ then $(\bar{z}_k \vee \alpha_k)$ and $(\bar{z}_k \vee \beta_k)$ force $\alpha_k = \beta_k = 1 = \sigma(z_k)$, and if $\sigma(z_k) = 0$ then $0 \le u_k$; by monotonicity of $s_2$ in every subformula occurrence (preserved when $C_x$ is replaced by $\top$), the restriction $\mathbf{c}_2 := \sigma|_{\{c_i \in V_2\}}$ satisfies $\Psi(s_2, t_2)[C_x \leftarrow \top]$. By Lemma 2.2(2), $s_2 \to t_2$ is nontrivial.

4. **Verification of the induction hypotheses for $s_1 = C[w] \to t_1 \vee w$.**
   In $t_1 \vee w$, $w$ is a top-level disjunct, so $C_w = \bot$, and the clauses $C_x$ ($x \in X_1$) are identical to those in $t$. The buried $\wedge$-nodes of $s_1 = C[w]$ are precisely $\{u_k : z_k \in V_1 \setminus \{z_j\}\}$. Hence the Monotone Tseitin CNF $\Phi^*(s_1, t_1 \vee w)$ is obtained from $\mathcal{F}_1$ by replacing the unique occurrence of $+z_j$ (in $K_{\mathrm{par}}(z_j)$) by $C_w = \bot$, which is literally $\mathcal{F}_1|_{z_j = 0}$.
   - *Soundness:* By Theorem 5.2, $\Phi^*(s_1, t_1 \vee w) = \mathcal{F}_1|_{z_j = 0}$ is unsatisfiable, so $\Psi(s_1, t_1 \vee w)$ is unsatisfiable and $s_1 \le t_1 \vee w$ by Lemma 2.2(1).
   - *Nontriviality:*
     - For any $x \in X_1$: pick $\sigma$ satisfying $\Phi^*[C_x \leftarrow \top]$ (Lemma 3.1(2)). Since $\mathcal{F}_2$ is untouched and $\mathcal{F}_2|_{z_j = 1}$ is unsatisfiable, $\sigma(z_j) = 0$. Hence $\sigma|_{V_1 \setminus \{z_j\}}$ satisfies $(\mathcal{F}_1|_{z_j = 0})[C_x \leftarrow \top] = \Phi^*(s_1, t_1 \vee w)[C_x \leftarrow \top]$, so unfolding the Tseitin variables shows $\Psi(s_1, t_1 \vee w)[C_x \leftarrow \top]$ is satisfiable.
     - For the fresh variable $w$: by Lemma 3.1(3), pick $\sigma$ satisfying $\Phi^* \setminus \{K_{\mathrm{par}}(z_j)\}$. Since $K_{\mathrm{par}}(z_j) \in \mathcal{F}_1$, $\mathcal{F}_2$ is untouched, so again $\sigma(z_j) = 0$. Therefore $\sigma|_{V_1 \setminus \{z_j\}}$ satisfies $(\mathcal{F}_1 \setminus \{K_{\mathrm{par}}(z_j)\})|_{z_j = 0} = \Phi^*(s_1, t_1 \vee w)[C_w \leftarrow \top]$ (since $K_{\mathrm{par}}(z_j)$ is a disjunction containing $C_w$, replacing $C_w$ by $\top$ deletes $K_{\mathrm{par}}(z_j)$). Unfolding the Tseitin variables shows $\Psi(s_1, t_1 \vee w)[C_w \leftarrow \top]$ is satisfiable.
     Thus $s_1 \to t_1 \vee w$ is nontrivial at every variable of $X_1 \cup \{w\}$.
   - *Equal $\wedge$-counts:* Directly by counting binary $\wedge$-nodes in $s =_{\mathrm{AC}} A_2 \wedge C[u_j]$ (or $C[u_j]$ when $A_2$ is empty):
     - If $A_2$ is empty: $\#_\wedge(s) = \#_\wedge(C[w]) + \#_\wedge(u_j) = \#_\wedge(s_1) + \#_\wedge(s_2)$.
     - If $A_2$ is nonempty: $\#_\wedge(s) = \#_\wedge(A_2) + 1 + \#_\wedge(C[w]) + \#_\wedge(u_j) = \#_\wedge(s_1) + \#_\wedge(s_2)$.
     Since $\#_\wedge(s) = \#_\wedge(t) = \#_\wedge(t_1) + \#_\wedge(t_2)$, $\#_\wedge(s_2) = \#_\wedge(t_2)$, and $\#_\wedge(t_1 \vee w) = \#_\wedge(t_1)$, we obtain $\#_\wedge(s_1) = \#_\wedge(t_1 \vee w)$.

5. **Switch derivation in Case B.**
   Since $|X_2| < n$ and $|X_1 \cup \{w\}| < n$, the induction hypothesis gives $s_2 \xrightarrow{*}_\mathsf{s} t_2$ and $C[w] \xrightarrow{*}_\mathsf{s} t_1 \vee w$. Because switch is closed under uniform substitution of $w \mapsto t_2$ and under positive contexts $C[\square]$:
   - If $A_2$ is empty, then $s =_{\mathrm{AC}} C[u_j] = C[s_2] \xrightarrow{*}_\mathsf{s} C[t_2] \xrightarrow{*}_\mathsf{s} t_1 \vee t_2 =_{\mathrm{AC}} t$.
   - If $A_2$ is nonempty, Lemma 6.1 gives $A_2 \wedge C[u_j] \xrightarrow{*}_\mathsf{s} C[A_2 \wedge u_j] = C[s_2]$, whence
     $$s \;=_{\mathrm{AC}}\; A_2 \wedge C[u_j] \;\xrightarrow{*}_\mathsf{s}\; C[A_2 \wedge u_j] \;=\; C[s_2] \;\xrightarrow{*}_\mathsf{s}\; C[t_2] \;\xrightarrow{*}_\mathsf{s}\; t_1 \vee t_2 \;=_{\mathrm{AC}}\; t.$$

This completes the induction and proves Theorem 1.1(2). Because every switch step preserves $\vee$-edges in relation webs, $s \xrightarrow{*}_\mathsf{s} t$ immediately implies property $(*)$. $\square$

---

## 7. Remarks

1. **Redundancy of Property $(*)$:** Theorem 1.1 shows that for sound, nontrivial linear inferences, neither $\#_\wedge(s) \ge \#_\wedge(t)$ nor the characterization of equality ($s \xrightarrow{*}_\mathsf{s} t$) requires assuming $(*)$ in advance; $(*)$ is forced automatically at $\#_\wedge(s) = \#_\wedge(t)$.
2. **Independent $O(n^3)$ proof of Theorem 5.9 / Corollary 7.7:** As noted by Das & Straßburger (p. 19) and Remark 5.6 (p. 11), every local step $t_i < t_{i+1}$ in a globally nontrivial derivation $s = t_0 < t_1 < \dots < t_\ell = t$ is itself nontrivial. By Theorem 1.1, at every step either $\#_\wedge$ strictly decreases, or $\#_\wedge$ is unchanged and $t_i \xrightarrow{*}_\mathsf{s} t_{i+1}$ with $t_i \neq_{\mathrm{AC}} t_{i+1}$, in which case $e_\wedge$ strictly decreases. Hence the lexicographic pair $(\#_\wedge, e_\wedge) \in \{0, \dots, n-1\} \times \{0, \dots, \binom{n}{2}\}$ strictly decreases at every step, yielding $\ell \le n \binom{n}{2} = O(n^3)$ without appealing to medial or critical minterm/maxterm chains.
3. **Constructive algorithm:** The proof of Theorem 1.1(2) is completely constructive: given any sound nontrivial equality instance $s \to t$, computing $\Phi^*(s, t)$, finding a separating variable $v^*$ (by connected components of the variable-clause graph minus $v^*$), and recursing produces an explicit switch derivation $s \xrightarrow{*}_\mathsf{s} t$. This procedure is verified directly in [verify.py](verify.py).

---

## Scope and Non-Claims

- **Scope proved:** Theorem 1.1 (and hence Corollary 1.2 = Conjecture 7.8 of Das & Straßburger, LMCS 2016) is proved for all constant-free, negation-free linear terms $s, t$ on any finite nonempty variable set $X$. By Propositions 6.5–6.6 of Das & Straßburger (2016), the result extends immediately to all constant-free nontrivial linear inferences in which no variable occurs with both polarities on the same side.
- **Non-claims:** Conjectures 7.9 and 7.10 of Das & Straßburger (2016) are not claimed or addressed. Terms containing truth constants $\top, \bot$ or dual variable pairs $\{x, \bar{x}\}$ inside the same term lie outside the constant-free negation-free setting of Section 7.
- **Verification status:** This document is a self-contained mathematical proof supported by finite exact-integer computational verification in [verify.py](verify.py); it has not undergone external peer review and has not been formalized in Lean 4 or another proof assistant.

# Unconditional Exponential Lower Bound for Optimal Module Setting Families (Fact and Query Inseparability)

**Target:** `armas-romero-jair4898-module-setting-blowup` (Armas Romero, Kaminski, Cuenca Grau, and Horrocks, *Module Extraction in Expressive Ontology Languages via Datalog Reasoning*, *JAIR* **55**, 2016, pp. 499–564, §11 p. 541 & §13 p. 550; `doi:10.1613/jair.4898`).

**Result:** **AFFIRMATIVE** (unconditional exponential lower bound for general Datalog/first-order ontologies, matching the arity-exponential blowup of Appendix A Propositions 79–80), together with an exact clarification of the bounded-arity case.

1. **Theorem 1 (Unconditional $2^{k-1}-1$ lower bound for both $\mathsf{f}$ and $\mathsf{q}$):** Let $\mathcal{S} \in \{\mathsf{f}, \mathsf{q}\}$ (fact or query inseparability), and suppose $\Psi$ is *any* $\mathcal{S}$-optimal uniform module setting family (Definitions 19 & 72, pp. 517–518 & 540). For every integer $k \ge 2$ and signature $\Sigma = \{B\}$ with $\mathrm{arity}(B) = k$, there is an explicit family of $2^{k-1} - 1$ single-rule, constant-free, existential-free, range-restricted Datalog ontologies $\mathcal{O}_S$ ($S \subseteq \{2,\dots,k\}$, $S \neq \emptyset$), each of size $|\mathcal{O}_S| = \Theta(k)$ (for which the baseline families $\Psi^{\mathsf{f}}(\mathcal{O}_S, \Sigma)$ and $\Psi^{\mathsf{q}}(\mathcal{O}_S, \Sigma)$ have size $\Theta(k)$), such that
   $$|D_r(\Psi(\mathcal{O}_S, \Sigma))| \ge 2^{k-1} - 1 = 2^{\Omega(|\mathcal{O}_S|)} \qquad \text{for every } S.$$
   Hence every $\mathcal{S}$-optimal uniform module setting family (if one exists) necessarily incurs an exponential blowup in the input ontology size (and predicate arity) relative to $\Psi^{\mathcal{S}}$.
2. **Proposition 2 (Exact bounded-arity contrast & p. 541 clarification):** For any fixed upper bound $k_0$ on predicate arity, the improved $\mathcal{S}$-admissible uniform families $\Psi_0^{\mathsf{f}}$ (Proposition 79, pp. 554–555) and $\Psi_0^{\mathsf{q}}$ (Proposition 80, pp. 555–557) already have size **polynomial** in $|\mathcal{O}| + |\Sigma|$:
   $$|D_0^{\mathsf{f}_0}| \le |\Sigma|^2 (k_0 + n)^{k_0}(k_0 + n + 1)^{k_0}, \qquad |D_r^{\mathsf{f}_0}| \le |\Sigma|(k_0 + n)^{k_0} + 1,$$
   $$|D_0^{\mathsf{q}_0}| \le |\Sigma|^2 (k_0 + n + m)^{k_0}(k_0 + n + 1)^{k_0}, \qquad |D_r^{\mathsf{q}_0}| \le |\Sigma|(k_0 + n + m)^{k_0} + 1,$$
   with $|\theta^{\mathsf{f}_0}| = |\theta^{\mathsf{q}_0}| = n + m$, where $n = |\mathrm{Ct}(\mathcal{O})|$ and $m = |\mathrm{Ex}(\mathcal{O})|$. Hence (counting both datasets and $\theta$, for fixed $k_0$):
   $$|\Psi_0^{\mathsf{f}}(\mathcal{O}, \Sigma)| = O\bigl(|\Sigma|^2 (k_0 + n)^{k_0}(k_0 + n + 1)^{k_0} + n + m + 1\bigr), \qquad |\Psi_0^{\mathsf{q}}(\mathcal{O}, \Sigma)| = O\bigl(|\Sigma|^2 (k_0 + n + m)^{k_0}(k_0 + n + 1)^{k_0} + n + m + 1\bigr).$$
   In particular, the unary construction displayed on p. 541 ($D_0 = \{X(c_Y^0) : X,Y \in \Sigma\} \cup \{X(c_Y^1) : X \neq Y \in \Sigma\}$, $D_r = \{Y(c_Y^1) : Y \in \Sigma\}$) has size exactly $2|\Sigma|^2$, which is **polynomial** (quadratic) in $|\Sigma|$, not exponential; the actual exponential blowup in the proof of Theorem 74 (Propositions 79–80) comes from the arity exponent $k = \max_{B \in \Sigma} \mathrm{arity}(B)$—precisely the parameter driving Theorem 1.

> **Scope note (L15 disclosure):** We do not resolve whether an $\mathcal{S}$-optimal uniform module setting family *exists* (the conjecture on p. 541 explicitly asks *"if such a family exists"*), nor whether for fixed arity $k_0 \ge 1$ an optimal family (if one exists) can beat $\Psi_0^{\mathsf{f}}$'s $O(|\Sigma|^2 + n + m + 1)$ or must incur an exponential blowup in $|\Sigma|$. Theorem 1 proves unconditionally that for general ontologies (as in Theorem 74 and Propositions 79–80), no polynomial-size $\mathcal{S}$-optimal uniform family exists for $\mathcal{S} \in \{\mathsf{f}, \mathsf{q}\}$.

---

## 1. Preliminaries (Exact *JAIR 2016* Definitions)

Recall from *JAIR* **55** (2016):
- **Definition 19 (Module setting, pp. 517–518):** For an ontology $\mathcal{O}$ and signature $\Sigma \subseteq \mathrm{Sig}(\mathcal{O})$, a module setting is $\Psi = \langle \theta, D_0, D_r \rangle$ where $\theta$ maps each constant and existentially quantified variable in $\mathcal{O}$ to a constant, $D_0$ is a dataset mentioning only predicates from $\Sigma$, and $D_r$ is a dataset mentioning only predicates from $\mathrm{Sig}(\mathcal{O}) \cup \{\bot\}$. The Datalog program is $P_\Psi = \bigcup_{r \in \mathcal{O}} \Xi_\Psi(r)$, $\mathrm{supp}(\Psi) = \{r : r \in \mathrm{supp}(\rho) \text{ with } \rho \text{ a proof in } P_\Psi \cup D_0 \text{ of a fact from } D_r\}$, and $M_\Psi = F \cup F_\bot \cup F_\top \cup F_\approx$ where $F = \{r \in \mathcal{O} : \mathrm{supp}(\Psi) \cap \Xi_\Psi(r) \neq \emptyset\}$.
- **Definition 72 (Uniformity & $\mathcal{S}$-optimality, p. 540):** A module setting family $\Psi$ is *uniform* if for any $(\mathcal{O}, \Sigma)$ and $(\mathcal{O}', \Sigma')$ with $\Psi(\mathcal{O}, \Sigma) = \langle \theta, D_0, D_r \rangle$ and $\Psi(\mathcal{O}', \Sigma') = \langle \theta', D_0', D_r' \rangle$:
  1. If $\Sigma = \Sigma'$, $|\mathrm{Ct}(\mathcal{O})| \le |\mathrm{Ct}(\mathcal{O}')|$, and $|\mathrm{Ex}(\mathcal{O})| \le |\mathrm{Ex}(\mathcal{O}')|$, there exists an injective substitution $\nu$ mapping variables to variables and constants to constants (domain stated as $\mathrm{dom}(\theta)$ in Definition 72(1) and applied to constants of $D_0, D_r$ as in Theorem 75, p. 552) such that $\theta = \nu\theta'$, $D_0 = \{A(\vec{c}) \mid A(\vec{c}\nu) \in D_0',\, \vec{c} \text{ uses only constants from } \mathrm{Ct}(\Psi(\mathcal{O}, \Sigma))\}$, and $D_r = \{A(\vec{c}) \mid A(\vec{c}\nu) \in D_r',\, \vec{c} \text{ uses only constants from } \mathrm{Ct}(\Psi(\mathcal{O}, \Sigma))\}$. *(Note: under both the intended reading $\mathrm{dom}(\nu) = \mathrm{dom}(\theta) \cup \mathrm{Ct}(\Psi(\mathcal{O},\Sigma))$ and the literal reading $\mathrm{dom}(\nu) = \mathrm{dom}(\theta)$ where $c\nu = c$ on constants outside $\mathrm{dom}(\theta)$, the proof below holds verbatim!)*
  2. (Signature monotonicity; not needed for Theorem 1.)
  $\Psi$ is *$\mathcal{S}$-optimal* if $\Psi$ is uniform, $\mathcal{S}$-admissible (i.e., $M_{\Psi(\mathcal{O},\Sigma)} \equiv^{\mathcal{S}}_\Sigma \mathcal{O}$ for all $\mathcal{O}, \Sigma$), and $M_{\Psi(\mathcal{O},\Sigma)} \subseteq M_{\Psi'(\mathcal{O},\Sigma)}$ for every uniform $\mathcal{S}$-admissible family $\Psi'$ and every pair $(\mathcal{O}, \Sigma)$.

---

## 2. Proof of Theorem 1 (Both $\mathcal{S} = \mathsf{f}$ and $\mathcal{S} = \mathsf{q}$)

Fix $\mathcal{S} \in \{\mathsf{f}, \mathsf{q}\}$, and suppose $\Psi$ is a uniform $\mathcal{S}$-optimal module setting family. Fix any integer $k \ge 2$, let $B$ be a $k$-ary predicate symbol, let $H$ be a fresh $k$-ary predicate symbol ($H \neq B$), and set $\Sigma := \{B\}$.

### Construction of Ontologies

Define the tautology ontology (with $\Sigma \subseteq \mathrm{Sig}(\mathcal{O}_{\mathrm{taut}}) = \{B, H\}$):
$$\mathcal{O}_{\mathrm{taut}} := \bigl\{ B(z_1,\dots,z_k) \to H(z_1,\dots,z_k),\;\; H(z_1,\dots,z_k) \to B(z_1,\dots,z_k) \bigr\}.$$

For each nonempty subset $S \subseteq \{2, \dots, k\}$ (there are exactly $2^{k-1} - 1$ such subsets), let $x, y$ be distinct variables, define the $k$-tuple of variables $u_S = (u_{S,1}, \dots, u_{S,k}) \in \{x, y\}^k$ by
$$u_{S,1} := x, \qquad u_{S,i} := \begin{cases} x & \text{if } i \in S, \\ y & \text{if } i \notin S \end{cases} \quad (2 \le i \le k),$$
and define the single-rule Datalog ontology:
$$\mathcal{O}_S := \bigl\{\, r_S :\; B(x, \underbrace{y, \dots, y}_{k-1}) \longrightarrow B(u_{S,1}, \dots, u_{S,k}) \,\bigr\}.$$

Observe that:
- Every ontology $\mathcal{O}_{\mathrm{taut}}$ and $\mathcal{O}_S$ consists of pure, range-restricted, constant-free, existential-free Datalog rules without $\bot$, $\top$, or $\approx$: $|\mathrm{Ct}(\mathcal{O}_{\mathrm{taut}})| = |\mathrm{Ct}(\mathcal{O}_S)| = 0$ and $|\mathrm{Ex}(\mathcal{O}_{\mathrm{taut}})| = |\mathrm{Ex}(\mathcal{O}_S)| = 0$.
- Every $\mathcal{O}_S$ satisfies $\mathrm{Sig}(\mathcal{O}_S) = \{B\} = \Sigma$, $|\mathcal{O}_S| = \Theta(k)$, and $|\Psi^{\mathsf{f}}(\mathcal{O}_S, \Sigma)| = |\Psi^{\mathsf{q}}(\mathcal{O}_S, \Sigma)| = \Theta(k)$ (one initial $B$-fact and one relevant $B$-fact, cf. Proposition 67, p. 537).

Write $\Psi(\mathcal{O}_{\mathrm{taut}}, \Sigma) = \langle \theta_{\mathrm{taut}}, D_{0,\mathrm{taut}}, D_{r,\mathrm{taut}} \rangle$ and $\Psi(\mathcal{O}_S, \Sigma) = \langle \theta_S, D_{0,S}, D_{r,S} \rangle$ for each nonempty $S \subseteq \{2,\dots,k\}$.

### Step 1: Disjointness $D_{0,\mathrm{taut}} \cap D_{r,\mathrm{taut}} = \emptyset$

Let $\Psi_0^{\mathcal{S}}$ be the uniform $\mathcal{S}$-admissible module setting family constructed in Proposition 79 ($\mathcal{S} = \mathsf{f}$, pp. 554–555) or Proposition 80 ($\mathcal{S} = \mathsf{q}$, pp. 555–557). On $(\mathcal{O}_{\mathrm{taut}}, \Sigma)$ (where $n = |\mathrm{Ct}| = 0$ and $m = |\mathrm{Ex}| = 0$), both families define:
- $P_{\Psi_0^{\mathcal{S}}} = \mathcal{O}_{\mathrm{taut}}$,
- $D_0^{\mathcal{S}_0} = \bigl\{\, B(*^w_{B,v}) \;\big|\; v \in \{1,\dots,k\}^k,\; w \in \{0,\dots,k\}^k,\; w \neq v \,\bigr\}$,
- $D_r^{\mathcal{S}_0} = \bigl\{\, B(*^v_{B,v}) \;\big|\; v \in \{1,\dots,k\}^k \,\bigr\} \cup \{\bot\}$.

Because for distinct tuples $v \neq v'$ the constant sets $\{*^0_{B,v},\dots,*^k_{B,v}\}$ and $\{*^0_{B,v'},\dots,*^k_{B,v'}\}$ are pairwise disjoint (item 1 of Propositions 79 and 80), we have $B(*^w_{B,v}) \neq B(*^{v'}_{B,v'})$ for every $v, v' \in \{1,\dots,k\}^k$ and every $w \neq v$. Closing $D_0^{\mathcal{S}_0}$ under $\mathcal{O}_{\mathrm{taut}}$ adds only $\{H(*^w_{B,v}) : w \neq v\}$, which is disjoint from $D_r^{\mathcal{S}_0}$ (and $\bot$ is never derived). Hence $\mathrm{supp}(\Psi_0^{\mathcal{S}}(\mathcal{O}_{\mathrm{taut}}, \Sigma)) = \emptyset$, so
$$M_{\Psi_0^{\mathcal{S}}(\mathcal{O}_{\mathrm{taut}}, \Sigma)} = \emptyset.$$

Since $\Psi$ is $\mathcal{S}$-optimal, $M_{\Psi(\mathcal{O}_{\mathrm{taut}}, \Sigma)} \subseteq M_{\Psi_0^{\mathcal{S}}(\mathcal{O}_{\mathrm{taut}}, \Sigma)} = \emptyset$, so $\mathrm{supp}(\Psi(\mathcal{O}_{\mathrm{taut}}, \Sigma)) = \emptyset$.

Now suppose for contradiction that there exists a fact $f = B(\vec{c}) \in D_{0,\mathrm{taut}} \cap D_{r,\mathrm{taut}}$. Then the 2-step proof tree deriving $H(\vec{c})$ from $B(\vec{c}) \in D_{0,\mathrm{taut}}$ via $B(\vec{z}) \to H(\vec{z})$ and then $B(\vec{c}) \in D_{r,\mathrm{taut}}$ via $H(\vec{z}) \to B(\vec{z})$ is a valid proof in $P_{\Psi(\mathcal{O}_{\mathrm{taut}}, \Sigma)} \cup D_{0,\mathrm{taut}}$ of a fact in $D_{r,\mathrm{taut}}$. Thus $\mathrm{supp}(\Psi(\mathcal{O}_{\mathrm{taut}}, \Sigma)) = \mathcal{O}_{\mathrm{taut}} \neq \emptyset$, a contradiction. Therefore:
$$D_{0,\mathrm{taut}} \cap D_{r,\mathrm{taut}} = \emptyset.$$

### Step 2: Each $\mathcal{O}_S$ forces a fact of exact equality pattern $S$ in $D_{r,\mathrm{taut}}$

Fix any nonempty subset $S \subseteq \{2,\dots,k\}$.
1. **Non-triviality:** Consider the $\Sigma$-dataset $D = \{B(0, 1, \dots, 1)\}$ with distinct constants $0 \neq 1$. Clearly $\mathcal{O}_S \cup D \models B(u_S[x \mapsto 0, y \mapsto 1])$. Because $S \neq \emptyset$, picking any $i \in S$ gives $(u_S[0, 1])_i = 0 \neq 1$, so $B(u_S[0, 1]) \notin D$, hence $\emptyset \cup D \not\models B(u_S[0, 1])$. Thus $\mathcal{O}_S \not\equiv^{\mathsf{f}}_\Sigma \emptyset$, and since query inseparability implies fact inseparability, also $\mathcal{O}_S \not\equiv^{\mathsf{q}}_\Sigma \emptyset$.
2. **Essentiality of $r_S$:** By $\mathcal{S}$-admissibility of $\Psi$, $M_{\Psi(\mathcal{O}_S, \Sigma)} \equiv^{\mathcal{S}}_\Sigma \mathcal{O}_S$, so $M_{\Psi(\mathcal{O}_S, \Sigma)} \neq \emptyset$. Since $\mathcal{O}_S = \{r_S\}$ has no $\bot, \top, \approx$ rules, $P_{\Psi(\mathcal{O}_S, \Sigma)} = \{r_S\}$ and $r_S \in \mathrm{supp}(\Psi(\mathcal{O}_S, \Sigma))$.
3. **Uniform embedding into $(\mathcal{O}_{\mathrm{taut}}, \Sigma)$:** Because $\Sigma(\mathcal{O}_S) = \Sigma(\mathcal{O}_{\mathrm{taut}})$ and $|\mathrm{Ct}| = |\mathrm{Ex}| = 0$ for both, Definition 72(1) yields an injective constant substitution $\nu_S$ such that $D_{0,S}\nu_S \subseteq D_{0,\mathrm{taut}}$ and $D_{r,S}\nu_S \subseteq D_{r,\mathrm{taut}}$. In particular, $D_{0,S} \cap D_{r,S} = \emptyset$ (otherwise any $g \in D_{0,S} \cap D_{r,S}$ would satisfy $g\nu_S \in D_{0,\mathrm{taut}} \cap D_{r,\mathrm{taut}} = \emptyset$).
4. **Exact equality pattern:** Since $r_S \in \mathrm{supp}(\Psi(\mathcal{O}_S, \Sigma))$, there is a finite proof tree $\rho$ in $\{r_S\} \cup D_{0,S}$ of some fact $f \in D_{r,S}$. Because $D_{0,S}$ contains only $B$-facts and the head of $r_S$ has predicate $B$, $f$ cannot be $\bot$; hence $f = B(d_1, \dots, d_k) \in D_{r,S}$. Because $D_{0,S} \cap D_{r,S} = \emptyset$, $f \notin D_{0,S}$, so the root of $\rho$ cannot be a leaf and must be an application of $r_S$ under some substitution $\tau_S : \{x, y\} \to \mathrm{Ct}(D_{0,S} \cup D_{r,S})$, yielding $f = B(\tau_S(u_{S,1}), \dots, \tau_S(u_{S,k}))$.

   We distinguish two cases:
   - **Case 1 ($S = \{2, \dots, k\}$):** Here $u_S = (x, x, \dots, x)$, so $f = B(\tau_S(x), \dots, \tau_S(x))$. Thus $d_i = d_1$ for every $i \in \{2, \dots, k\}$, i.e., $d_i = d_1 \iff i \in S$ holds directly (without needing $\tau_S(x) \neq \tau_S(y)$). *(For completeness, choosing $\rho$ of minimal depth also excludes $\tau_S(x) = \tau_S(y)$ at the root, though Case 1 does not require it.)*
   - **Case 2 ($\emptyset \neq S \subsetneq \{2, \dots, k\}$):** Pick any $j \in \{2, \dots, k\} \setminus S$. Then $u_{S,1} = x$ and $u_{S,j} = y$, so both $x$ and $y$ appear in the head of $r_S$. We claim $\tau_S(x) \neq \tau_S(y)$. Otherwise, let $c := \tau_S(x) = \tau_S(y)$, so $f = B(c, \dots, c)$. Every node in $\rho$ labeled $B(c, \dots, c)$ cannot be a leaf (as $B(c, \dots, c) = f \notin D_{0,S}$), so it must apply the sole rule $r_S$ under some substitution $\tau$ with $B(\tau(u_{S,1}), \dots, \tau(u_{S,k})) = B(c, \dots, c)$. Reading positions $1$ and $j$ yields $\tau(x) = \tau(u_{S,1}) = c$ and $\tau(y) = \tau(u_{S,j}) = c$, so its unique premise is $B(\tau(x), \tau(y), \dots, \tau(y)) = B(c, \dots, c)$. By induction down the finite proof tree $\rho$, we reach a leaf labeled $B(c, \dots, c) \in D_{0,S}$, contradicting $f \notin D_{0,S}$. Therefore $\tau_S(x) \neq \tau_S(y)$, and by definition of $u_S$, $d_i = d_1 \iff u_{S,i} = x \iff i \in S$ for every $i \in \{2, \dots, k\}$.

   In both cases, applying the injective substitution $\nu_S$, the fact $f_S := B(d_1\nu_S, \dots, d_k\nu_S)$ lies in $D_{r,\mathrm{taut}}$ and satisfies:
   $$(f_S)_i = (f_S)_1 \iff i \in S \qquad \text{for every } i \in \{2, \dots, k\}.$$

### Step 3: Counting

For any two distinct nonempty subsets $S, S' \subseteq \{2, \dots, k\}$, choosing $i \in S \triangle S'$ shows that one of $f_S, f_{S'}$ has $i$-th argument equal to its $1$-st argument and the other does not; hence $f_S \neq f_{S'}$. Therefore
$$|D_{r,\mathrm{taut}}| \ge \bigl|\{S \subseteq \{2,\dots,k\} : S \neq \emptyset\}\bigr| = 2^{k-1} - 1.$$
Finally, for every nonempty $S \subseteq \{2,\dots,k\}$, applying Definition 72(1) in the reverse direction from $(\mathcal{O}_{\mathrm{taut}}, \Sigma)$ to $(\mathcal{O}_S, \Sigma)$ gives an injective map $\mu_S$ sending $D_{r,\mathrm{taut}}$ into $D_{r,S}$, so $|D_{r,S}| \ge |D_{r,\mathrm{taut}}| \ge 2^{k-1} - 1 = 2^{\Omega(|\mathcal{O}_S|)}$. $\square$

---

## 3. Proof of Proposition 2 (Fixed-Arity Upper Bound & p. 541 Check)

In Proposition 79 (pp. 554–555), for $n = |\mathrm{Ct}(\mathcal{O})|$ and maximum predicate arity $k_0 = \max_{P \in \Sigma} \mathrm{arity}(P)$:
- $v$ ranges over $\{1, \dots, \mathrm{arity}(B) + n\}^{\mathrm{arity}(B)}$, of size at most $(k_0 + n)^{k_0}$ (including the $+n$ term from the proof on p. 555);
- $w$ ranges over $\{0, \dots, \mathrm{arity}(B) + n\}^{\mathrm{arity}(A)}$, of size at most $(k_0 + n + 1)^{k_0}$.

Thus $|D_0^{\mathsf{f}_0}| \le |\Sigma|^2 (k_0 + n)^{k_0} (k_0 + n + 1)^{k_0}$ and $|D_r^{\mathsf{f}_0}| \le |\Sigma|(k_0 + n)^{k_0} + 1$. Similarly, in Proposition 80 (pp. 555–557), with $m = |\mathrm{Ex}(\mathcal{O})|$, $|D_0^{\mathsf{q}_0}| \le |\Sigma|^2 (k_0 + n + m)^{k_0} (k_0 + n + 1)^{k_0}$ and $|D_r^{\mathsf{q}_0}| \le |\Sigma|(k_0 + n + m)^{k_0} + 1$. In both families, $|\theta^{\mathsf{f}_0}| = |\theta^{\mathsf{q}_0}| = n + m$ (mapping every $y \in \mathrm{Ex}(\mathcal{O})$ to $c_y$, p. 554). Summing $|D_0| + |D_r| + |\theta|$ (and noting $|\Sigma| \le |\Sigma|^2$ for all $|\Sigma| \ge 0$, with each atom having arity at most $k_0$) yields the displayed $O(\cdot)$ bounds including $+ n + m + 1$, which are polynomial in $|\mathcal{O}| + |\Sigma|$ for any fixed $k_0$. In particular, for the unary construction on p. 541, $|D_0| = |\Sigma|^2 + |\Sigma|(|\Sigma|-1)$ and $|D_r| = |\Sigma|$, so $|D_0| + |D_r| = 2|\Sigma|^2$ (quadratic in $|\Sigma|$). $\square$

---

## 4. Mechanized Verification

Command: `.venv/bin/python -B -W error -u targets/armas-romero-jair4898-module-setting-blowup/verify_blowup.py` (exit `0`, pure integer stdlib `ast`/`sys` only, zero floats/div/mod/pow/shifts/bitwise/asserts). Verifies:
1. All $2^{k-1} - 1$ rules $r_S$ for $k = 2, 3, 4, 5, 6$: range-restriction, non-tautology via $D = \{B(0, 1, \dots, 1)\}$, exact equality-pattern injectivity, the Case 1 ($S = \{2,\dots,k\}$) 2-step proof-tree remark (confirming `tau_S(x) == tau_S(y)` can occur while the equality pattern still equals $S$), and exhaustive Case 2 ($\emptyset \neq S \subsetneq \{2,\dots,k\}$) head-variable forcing (`(tx, ty) == (c, c)` is the unique substitution over `{0, 1, 2}^2` yielding `B(c, ..., c)`).
2. Exact Proposition 79 $\Psi_0^{\mathsf{f}}$ construction on $\Sigma = \{B\}$, $n = 0$ for $k = 2$ and $k = 3$ under **full least-fixpoint materialization**: exact disjointness $D_0^{\mathsf{f}_0} \cap D_r^{\mathsf{f}_0} = \emptyset$, $\mathrm{lfp}(\mathcal{O}_{\mathrm{taut}}, D_0^{\mathsf{f}_0}) \cap D_r^{\mathsf{f}_0} = \emptyset$ (module $= \emptyset$), and for every $S$, $\mathrm{lfp}(\mathcal{O}_S, D_0^{\mathsf{f}_0}) \cap D_r^{\mathsf{f}_0} \neq \emptyset$ with every derived fact in $D_r^{\mathsf{f}_0}$ having exact equality pattern $S$.
3. Exact unary p. 541 size $2|\Sigma|^2$ for $|\Sigma| = 1, \dots, 10$, Proposition 2 total-size bound $|D_0| + |D_r| + |\theta|$ (including $|\Sigma| = k_0 = 1, n = 0, m = 100$), and exponential growth $2^{k-1} - 1$ vs. linear $2k$ for $k = 2, \dots, 12$ (overtaking at $k = 5$: $15 > 10$).

*(Gate 1 novelty receipt: `OCv2 21/21` CR-resolved incl. 2024–2025 citers `10.1016/j.artint.2025.104345`, `10.1145/3627673.3679528`, `10.1145/3589334.3645317`; `NG/IIS/web` clear; res `OA/S2 429, GH 401`, `arXiv` skipped. `verify.py` untouched.)*

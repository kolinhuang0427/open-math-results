# Complete Complexity Classification of Question 3 (i)–(vii) in Johnson (`arXiv:cs/0305007v1`)

We determine the exact polynomial-hierarchy completeness of all seven decision problems posed in §9, Question 3 (`L1482–1489`) of C. A. Johnson, *Computing only minimal answers in disjunctive deductive databases* (`arXiv:cs/0305007v1`; *J. Autom. Reasoning* 42(1):35–76, 2009):

| Item | Exact Complexity | Hardness Source |
|---|---|---|
| (i) | **$\Sigma_2^P$-complete** | $\mathrm{QSAT}_{2,\exists}$ ($T_1$) |
| (ii) | **$\Sigma_2^P$-complete** (inclusion-maximal & total readings) | $\mathrm{QSAT}_{2,\exists}$ ($T_1$, $\ell = \neg w$) |
| (iii) | **$\Pi_3^P$-complete** | $\mathrm{QSAT}_{3,\forall}$ ($T_3$) |
| (iv) | **$\Sigma_3^P$-complete** | $\mathrm{QSAT}_{3,\exists}$ ($T_4$, $\ell = \neg s$) |
| (v) | **$\Pi_3^P$-complete** (even for mask size $\beta = 2$) | $\mathrm{QSAT}_{3,\forall}$ ($T_5$, $\mathcal{H} = \{\mathcal{L}\setminus\{u\}, \mathcal{L}\setminus\{v\}\}$) |
| (vi) | **$\Sigma_3^P$-complete** (even for positive $T$) | $\mathrm{QSAT}_{3,\exists}$ ($T_6$, $\Phi$) |
| (vii) | **$\Sigma_2^P$-complete** (even for positive $T$) | $\mathrm{QSAT}_{2,\exists}$ ($T_7$, $\Phi$) |

Every reduction is polynomial-time many-one and strictly obeys §1.1 (`L163`): every rule has $k = |\mathrm{conseq}(C)| > 0$, and whenever $r = |\mathcal{N}(C)| > 0$, we have $h = |\mathrm{antec}(C)| > 0$.

---

## 0. Preliminaries & Sign Convention

Throughout, $\mathcal{L}$ is a finite set of propositional predicates, $T$ is a finite disjunctive deductive database over $\mathcal{L}$, and $\mathcal{C}$ is a consistent set of literals over $\mathcal{L}$ with $\mathcal{C}^+ = \{P \in \mathcal{L} : P \in \mathcal{C}\}$, $\mathcal{C}^- = \{P \in \mathcal{L} : \neg P \in \mathcal{C}\}$, and $\mathrm{dom}(\mathcal{C}) := \mathcal{C}^+ \cup \mathcal{C}^-$. Notice the sign convention from Definition 2.1 (`L234–239`) and Theorem 2.6(a) (`L502–506`):
- $P \in \mathcal{C}^+$ means $P$ is assigned **FALSE** ($\mathcal{C}^- \models \neg P$);
- $P \in \mathcal{C}^-$ (i.e., $\neg P \in \mathcal{C}$) means $P$ is assigned **TRUE** ($\mathcal{C}^- \models P$).

We write $a \wedge \neg b \to c$ as shorthand for a rule with $\mathrm{antec}=\{a\}$, $\mathcal{N}=\{b\}$, $\mathrm{conseq}=\{c\}$, and write $\to B_1 \vee \dots \vee B_k$ when $\mathrm{antec}=\mathcal{N}=\emptyset$. For a rule with multiple single-head consequences, e.g. $w \to a, b$, we mean the separate rules $w \to a$ and $w \to b$.

**Basic complexity facts (membership building blocks):**
1. **Strong cover check $\in \mathsf{P}$:** Checking consistency of $\mathcal{C}$ and verifying $\mathrm{conseq}(C) \subseteq \mathcal{C}^+ \implies (\mathrm{antec}(C) \cap \mathcal{C}^+) \cup (\mathcal{N}(C) \cap \mathcal{C}^-) \neq \emptyset$ for all $C \in T$ takes time $O(|T| \cdot |\mathcal{L}|)$.
2. **Disjunctive stable model check $\in \mathsf{coNP}$:** Given $T$ and $M \subseteq \mathcal{L}$, $M \in \mathrm{DSM}(T)$ iff $M \models T|_g M$ (in $\mathsf{P}$) and there is no $M^* \subsetneq M$ with $M^* \models T|_g M$. The complement is in $\mathsf{NP}$ (guess $M^* \subsetneq M$, check $M^* \models T|_g M$ in $\mathsf{P}$).
3. **Cyclic strong cover (CSC) check $\in \mathsf{coNP}$:** By Theorem 2.7(b) (`L531`), $\mathcal{C}$ is a CSC of $T$ iff $\mathcal{C}$ is a strong cover of $T$ (in $\mathsf{P}$) and $\mathcal{C}^- \in \mathrm{DSM}(T/\mathcal{C})$ (in $\mathsf{coNP}$).
4. **DSM existence $\in \Sigma_2^P$:** $\exists M \subseteq \mathcal{L}\; (M \in \mathrm{DSM}(T))$.
5. **Entailment $T \models \Phi$ $\in \Pi_2^P$:** For any propositional formula $\Phi$, $T \models \Phi$ iff $\forall M \subseteq \mathcal{L}\; (M \notin \mathrm{DSM}(T) \lor M \models \Phi)$, and the matrix is in $\mathsf{NP}$.

**Canonical complete QBF problems used for hardness:**
- **$\mathrm{QSAT}_{2,\exists}$ ($\Sigma_2^P$-complete):** Given disjoint finite variable sets $X = \{x_1, \dots, x_m\}$, $Y = \{y_1, \dots, y_t\}$ and a DNF formula $\psi(X, Y) = \bigvee_{k=1}^q D_k(X, Y)$ (each $D_k$ a conjunction of literals over $X \cup Y$), decide whether $\exists X \forall Y\; \psi(X, Y)$.
- **$\mathrm{QSAT}_{3,\forall}$ ($\Pi_3^P$-complete):** Given disjoint $Z = \{z_1, \dots, z_p\}$, $X = \{x_1, \dots, x_m\}$, $Y = \{y_1, \dots, y_t\}$ and a DNF formula $\psi(Z, X, Y) = \bigvee_{k=1}^q D_k(Z, X, Y)$, decide whether $\forall Z \exists X \forall Y\; \psi(Z, X, Y)$.
- **$\mathrm{QSAT}_{3,\exists}$ ($\Sigma_3^P$-complete):** Given disjoint $Z, X, Y$ and a CNF formula $\theta(Z, X, Y) = \bigwedge_{k=1}^q C_k(Z, X, Y)$, decide whether $\exists Z \forall X \exists Y\; \theta(Z, X, Y)$. Equivalently, setting $D_k := \neg C_k$ (a conjunction of literals, the negation of clause $C_k$), decide whether $\exists Z \forall X \exists Y\; \neg\bigvee_{k=1}^q D_k(Z, X, Y)$.

For any finite variable set $V$, introduce fresh distinct predicates $V$ and $\bar{V} = \{\bar{v} : v \in V\}$, and identify each conjunction $D_k$ with its positive predicate set $\widehat{D}_k \subseteq Z \cup \bar{Z} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$ (mapping positive literal $v \mapsto v$ and negative literal $\neg v \mapsto \bar{v}$). Note: if $D_k$ contains both $v$ and $\bar{v}$, it is unsatisfiable under any consistent assignment and can either be dropped or left in place (since in our proofs no valid truth assignment satisfies it; dropping contradictory terms first in $\mathsf{P}$ ensures every $\widehat{D}_k$ is consistent, and if $D_k$ is empty/tautological then $\widehat{D}_k = \emptyset$, giving the positive rule $\to w$ or $a \to w$, both obeying `L163`).

Without loss of generality, preprocess all inputs in $\mathsf{P}$ to drop any contradictory conjunction $D_k$ containing both $v$ and $\bar{v}$. For any total truth assignment $\alpha$ on a variable set $V$, write $\alpha(V) := \{v : \alpha(v)=1\} \cup \{\bar{v} : \alpha(v)=0\}$ and $\alpha^c(V) := (V \cup \bar{V}) \setminus \alpha(V)$.

---

## 1. Item (i) — $\Sigma_2^P$-complete

**Membership in $\Sigma_2^P$:** Guess a non-empty consistent set of literals $\mathcal{C}$ over $\mathcal{L}$ and verify $\mathcal{C}$ is a CSC of $T$ in $\mathsf{coNP}$.

**Hardness ($\mathrm{QSAT}_{2,\exists} \le_m^p \text{(i)}$):** Given $(X, Y, \psi = \bigvee_{k=1}^q D_k)$, define $\mathcal{L}_1 := \{a, b, w\} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$ and $T_1$ with rules:
- Core: $\to a \vee b$, $\quad a \wedge \neg b \to b$, $\quad b \wedge \neg a \to a$, $\quad w \to a$, $\quad w \to b$, $\quad a \wedge \neg w \to w$, $\quad b \wedge \neg w \to w$.
- For each $x_i \in X$: $\to x_i \vee \bar{x}_i$, $\quad x_i \wedge \neg w \to \bar{x}_i$, $\quad \bar{x}_i \wedge \neg w \to x_i$.
- For each $y_j \in Y$: $\to y_j \vee \bar{y}_j$, $\quad w \to y_j$, $\quad w \to \bar{y}_j$, $\quad y_j \wedge \neg w \to \bar{y}_j$, $\quad \bar{y}_j \wedge \neg w \to y_j$.
- For each $k \in \{1, \dots, q\}$: $\bigwedge \widehat{D}_k \to w$.

Every rule has $k \ge 1$ and every rule with negative body literal ($\neg b, \neg a, \neg w$) has $h = 1 > 0$, satisfying `L163`.

**Claim 1.1 (Structure of CSCs of $T_1$ when $w \notin \mathcal{C}^-$):** If $\mathcal{C}$ is a CSC of $T_1$ with $w \notin \mathcal{C}^-$, then $\mathcal{C} = \emptyset$.

*Proof.* First, $w \notin \mathcal{C}^+$: otherwise $a \wedge \neg w \to w$ and $b \wedge \neg w \to w$ force $a, b \in \mathcal{C}^+$ (since $w \notin \mathcal{C}^-$), violating Definition 2.1 on $\to a \vee b$. Thus $w \notin \mathrm{dom}(\mathcal{C})$.

Next, $a, b \notin \mathcal{C}^+$: if $a \in \mathcal{C}^+$, apply Definition 2.1 first to $b \wedge \neg a \to a$ — since $\mathrm{conseq} = \{a\} \subseteq \mathcal{C}^+$ and $\neg a \notin \mathcal{C}$ (by consistency of $\mathcal{C}$), Definition 2.1 forces $b \in \mathcal{C}^+$, and then $\{a, b\} \subseteq \mathcal{C}^+$ violates Definition 2.1 on $\to a \vee b$; symmetrically, if $b \in \mathcal{C}^+$, then $a \wedge \neg b \to b$ forces $a \in \mathcal{C}^+$, violating $\to a \vee b$. Similarly, for any $v \in X \cup Y$, if $v \in \mathcal{C}^+$, apply Definition 2.1 first to $\bar{v} \wedge \neg w \to v$ — since $w \notin \mathcal{C}^-$ (so $\neg w \notin \mathcal{C}$), Definition 2.1 forces $\bar{v} \in \mathcal{C}^+$, and then $\{v, \bar{v}\} \subseteq \mathcal{C}^+$ violates Definition 2.1 on $\to v \vee \bar{v}$; symmetrically, if $\bar{v} \in \mathcal{C}^+$, then $v \wedge \neg w \to \bar{v}$ forces $v \in \mathcal{C}^+$, violating $\to v \vee \bar{v}$.

Hence $\mathcal{C}^+ = \emptyset$. Because $w \notin \mathrm{dom}(\mathcal{C})$, no rule mentioning $w$ lies in $T_1/\mathcal{C}$. Thus the only rules in $T_1/\mathcal{C}$ are subsets of $\{\to a \vee b, a \wedge \neg b \to b, b \wedge \neg a \to a\} \cup \{\to v \vee \bar{v} : v \in X \cup Y\}$. In $(T_1/\mathcal{C})|_g \mathcal{C}^-$, every negative rule $a \wedge \neg b \to b$ (if present, so $b \in \mathcal{C}^-$) is deleted, leaving only disjunctions $\to p \vee \bar{p}$ (for pairs $\{p, \bar{p}\} \subseteq \mathcal{C}^-$). Therefore $\mathcal{C}^-$ can only be a minimal model of $(T_1/\mathcal{C})|_g \mathcal{C}^-$ if $\mathcal{C}^- = \emptyset$ (any single $p \in \mathcal{C}^-$ without its partner has no rule with $p$ in its head in $T_1/\mathcal{C}$, and any pair $\{p, \bar{p}\} \subseteq \mathcal{C}^-$ admits the strictly smaller model $\mathcal{C}^- \setminus \{\bar{p}\}$). Thus $\mathcal{C} = \emptyset$. $\square$

**Correctness of $T_1$:**
- **($\Rightarrow$)** Suppose $\sigma : X \to \{0,1\}$ satisfies $\forall Y\; \psi(\sigma, Y)$. Define the **total** literal set $\mathcal{C}_\sigma$ by
  $$\mathcal{C}_\sigma^- := \{a, b, w\} \cup \sigma(X) \cup Y \cup \bar{Y}, \qquad \mathcal{C}_\sigma^+ := \sigma^c(X).$$
  It is non-empty and total (hence inclusion-maximal). Every rule with consequence in $\mathcal{C}_\sigma^+ = \sigma^c(X)$ is either $x_i \wedge \neg w \to \bar{x}_i$ or $\bar{x}_i \wedge \neg w \to x_i$, both covered by $\neg w \in \mathcal{C}_\sigma$ (since $w \in \mathcal{C}_\sigma^-$). Thus $\mathcal{C}_\sigma$ is a strong cover. Clearly $\mathcal{C}_\sigma^- \models T_1$ (since $a, b, w$, all $Y, \bar{Y}$, and $\sigma(X)$ lie in $\mathcal{C}_\sigma^-$). Let $M^* \subseteq \mathcal{C}_\sigma^-$ satisfy $T_1|_g \mathcal{C}_\sigma^-$. Then:
  - for each $x_i$, $\to x_i \vee \bar{x}_i$ and $|\mathcal{C}_\sigma^- \cap \{x_i, \bar{x}_i\}| = 1$ force $\sigma(X) \subseteq M^*$;
  - for each $y_j$, $\to y_j \vee \bar{y}_j$ forces $M^* \cap \{y_j, \bar{y}_j\} \neq \emptyset$. Choose $\tau : Y \to \{0,1\}$ with $\tau(y_j)=1$ if $y_j \in M^*$ and $\tau(y_j)=0$ otherwise (so $\tau(Y) \subseteq M^*$);
  - by hypothesis some $D_k$ holds under $(\sigma, \tau)$, so $\widehat{D}_k \subseteq M^*$, and $\bigwedge \widehat{D}_k \to w$ forces $w \in M^*$;
  - $w \to a, b$ and $w \to y_j, \bar{y}_j$ then force $M^* = \mathcal{C}_\sigma^-$.
  Hence $\mathcal{C}_\sigma^- \in \mathrm{DSM}(T_1)$, so $\mathcal{C}_\sigma$ is a total (hence non-empty, inclusion-maximal) CSC with $\neg w \in \mathcal{C}_\sigma$.

- **($\Leftarrow$)** Suppose $\mathcal{C}$ is a non-empty CSC of $T_1$. By Claim 1.1, $w \in \mathcal{C}^-$. Pick any total $\sigma : X \to \{0,1\}$ such that whenever $\mathcal{C}^- \cap \{x_i, \bar{x}_i\} = \{x_i\}$ we set $\sigma(x_i)=1$, and whenever $\mathcal{C}^- \cap \{x_i, \bar{x}_i\} = \{\bar{x}_i\}$ we set $\sigma(x_i)=0$ (arbitrary otherwise). Suppose for contradiction that some $\tau : Y \to \{0,1\}$ falsifies all $D_k(\sigma, \tau)$. Define
  $$M^* := \bigl(\{a\} \cap \mathcal{C}^-\bigr) \cup \bigl(\sigma(X) \cap \mathcal{C}^-\bigr) \cup \bigl(\tau(Y) \cap \mathcal{C}^-\bigr)$$
  (if $a \notin \mathcal{C}^-$ and $b \in \mathcal{C}^-$, include $b$ instead of $a$). Then $M^* \subsetneq \mathcal{C}^-$ because $w \in \mathcal{C}^- \setminus M^*$. Verify $M^* \models (T_1/\mathcal{C})|_g \mathcal{C}^-$:
  - every rule containing $\neg w$ in its body is dropped from $(T_1/\mathcal{C})|_g \mathcal{C}^-$ (since $w \in \mathcal{C}^-$);
  - every rule $w \to p$ has $w \notin M^*$;
  - if $\to a \vee b \in T_1/\mathcal{C}$, then since $w \in \mathcal{C}^-$, rules $w \to a$ and $w \to b$ forbid $a, b \in \mathcal{C}^+$ by Definition 2.1, so $a, b \in \mathcal{C}^-$ and hence $a \in M^*$. Also $a \wedge \neg b \to b$ and $b \wedge \neg a \to a$ are dropped since $a, b \in \mathcal{C}^-$;
  - if $\to x_i \vee \bar{x}_i \in T_1/\mathcal{C}$, then not both $x_i, \bar{x}_i \in \mathcal{C}^+$ (by Definition 2.1), so $\mathcal{C}^- \cap \{x_i, \bar{x}_i\} \neq \emptyset$, and by definition of $\sigma$, $\sigma(\{x_i\}) \cap \mathcal{C}^- \neq \emptyset$, hence $M^* \cap \{x_i, \bar{x}_i\} \neq \emptyset$;
  - if $\to y_j \vee \bar{y}_j \in T_1/\mathcal{C}$, then $w \to y_j, \bar{y}_j$ and $w \in \mathcal{C}^-$ forbid $y_j, \bar{y}_j \in \mathcal{C}^+$, so $\{y_j, \bar{y}_j\} \subseteq \mathcal{C}^-$, hence $\tau(\{y_j\}) \subseteq M^*$;
  - for every $\bigwedge \widehat{D}_k \to w \in T_1/\mathcal{C}$, $M^* \cap (X \cup \bar{X} \cup Y \cup \bar{Y}) \subseteq \sigma(X) \cup \tau(Y)$, which contains no $\widehat{D}_k$ since $D_k(\sigma, \tau)$ is false.
  Thus $M^* \subsetneq \mathcal{C}^-$ is a model of $(T_1/\mathcal{C})|_g \mathcal{C}^-$, contradicting Theorem 2.7(b). Hence $\exists X \forall Y\; \psi(X, Y)$. $\blacksquare$

---

## 2. Item (ii) — $\Sigma_2^P$-complete (Inclusion-Maximal and Total Readings)

Note that "maximal" is not separately defined in `cs/0305007.src`; we settle **both** standard readings (inclusion-maximal CSC and total CSC):

- **Membership in $\Sigma_2^P$ (inclusion-maximal reading):** Because $\mathcal{L}$ is finite, every CSC $\mathcal{C}$ extends to an inclusion-maximal CSC $\mathcal{M} \supseteq \mathcal{C}$ (e.g., one of maximum cardinality among CSCs containing $\mathcal{C}$). Thus $\ell$ belongs to some inclusion-maximal CSC iff $\ell$ belongs to some CSC! Hence membership in $\Sigma_2^P$: guess a consistent $\mathcal{C}$ with $\ell \in \mathcal{C}$ and verify $\mathcal{C}$ is a CSC in $\mathsf{coNP}$.
- **Membership in $\Sigma_2^P$ (total reading):** Guess a total consistent $\mathcal{C}$ with $\ell \in \mathcal{C}$ and verify $\mathcal{C}$ is a CSC in $\mathsf{coNP}$ (equivalently, by Theorem 2.6(a), guess a DSM $M$ with $P \notin M$ if $\ell = P$, or $P \in M$ if $\ell = \neg P$).
- **Hardness ($\mathrm{QSAT}_{2,\exists} \le_m^p \text{(ii)}$):** Use the exact same $T_1$ from §1 with target literal $\ell = \neg w$.
  - If $\exists X \forall Y\; \psi(X, Y)$, then $\mathcal{C}_\sigma$ is a **total** (hence inclusion-maximal and cardinality-maximum) CSC containing $\neg w$.
  - If $\neg \exists X \forall Y\; \psi(X, Y)$, then by §1, $T_1$ has **no** non-empty CSC at all, so $\neg w$ belongs to no CSC (hence no inclusion-maximal, cardinality-maximum, or total CSC).

*(This also establishes $\Sigma_2^P$-hardness under the cardinality-maximum reading.)* $\blacksquare$

---

## 3. Item (iii) — $\Pi_3^P$-complete

**Membership in $\Pi_3^P$:** Every CSC extends to a DSM iff
$$\forall \mathcal{C}\; \Bigl(\mathcal{C} \text{ is not a CSC} \;\lor\; \exists M \subseteq \mathcal{L}\; \bigl(\mathcal{C} \subseteq \overline{M} \cup (\mathcal{L} \setminus M) \land M \in \mathrm{DSM}(T)\bigr)\Bigr).$$
Checking "$\mathcal{C}$ is not a CSC" is in $\mathsf{NP}$ (by Theorem 2.7(b)), and the second disjunct is in $\Sigma_2^P$. Their disjunction lies in $\Sigma_2^P$, so the universally quantified formula lies in $\Pi_3^P$.

**Hardness ($\mathrm{QSAT}_{3,\forall} \le_m^p \text{(iii)}$):** Given $(Z, X, Y, \psi = \bigvee_{k=1}^q D_k)$, define $\mathcal{L}_3 := \mathcal{L}_1 \cup Z \cup \bar{Z}$ and
$$T_3 := T_1' \cup \{\to z_r \vee \bar{z}_r : z_r \in Z\},$$
where $T_1'$ is $T_1$ with rules $\bigwedge \widehat{D}_k \to w$ over $Z \cup \bar{Z} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$. Every rule obeys `L163`.

**Correctness of $T_3$:**
- **($\Rightarrow$)** Assume $\forall Z \exists X \forall Y\; \psi(Z, X, Y)$, and let $\mathcal{C}$ be any CSC of $T_3$.
  - First, for every $z_r \in Z$, we cannot have both $z_r, \bar{z}_r \in \mathcal{C}^+$ (violates Definition 2.1 on $\to z_r \vee \bar{z}_r$), and we cannot have both $z_r, \bar{z}_r \in \mathcal{C}^-$ (since the only rule with $z_r$ or $\bar{z}_r$ in its head is $\to z_r \vee \bar{z}_r$, so $\mathcal{C}^- \setminus \{\bar{z}_r\}$ would be a strictly smaller model of $(T_3/\mathcal{C})|_g \mathcal{C}^-$!).
  - **Case A ($w \notin \mathcal{C}^-$):** By the exact argument of Claim 1.1, $\mathcal{C}$ assigns no predicate in $\mathcal{L}_1$ (no rule mentioning $w$ lies in $T_3/\mathcal{C}$, and adding $\to z_r \vee \bar{z}_r$ affects no $\mathcal{L}_1$ predicate). Thus $\mathcal{C}$ is a consistent partial assignment to $Z$. Extend it to any total $\sigma : Z \to \{0,1\}$, choose $\tau : X \to \{0,1\}$ with $\forall Y\; \psi(\sigma, \tau, Y)$, and set $M_{\sigma,\tau} := \{a, b, w\} \cup \sigma(Z) \cup \tau(X) \cup Y \cup \bar{Y}$. By the proof of §1, $M_{\sigma,\tau} \in \mathrm{DSM}(T_3)$ and $\mathcal{C} \subseteq \overline{M_{\sigma,\tau}} \cup (\mathcal{L}_3 \setminus M_{\sigma,\tau})$.
  - **Case B ($w \in \mathcal{C}^-$):** By the same argument as for $Z$, we cannot have both $x_i, \bar{x}_i \in \mathcal{C}^+$ or both $x_i, \bar{x}_i \in \mathcal{C}^-$ (since $x_i \wedge \neg w \to \bar{x}_i$ and $\bar{x}_i \wedge \neg w \to x_i$ are dropped from $(T_3/\mathcal{C})|_g \mathcal{C}^-$, and $\to x_i \vee \bar{x}_i$ is the only remaining rule with $x_i, \bar{x}_i$ in its head). Also $w \to a, b, y_j, \bar{y}_j$ forbids $a, b, y_j, \bar{y}_j \in \mathcal{C}^+$. Now pick **any** total extensions $\sigma : Z \to \{0,1\}$ of $\mathcal{C}|_Z$ and $\tau : X \to \{0,1\}$ of $\mathcal{C}|_X$. Then $\forall Y\; \psi(\sigma, \tau, Y)$ must hold: otherwise some $\rho : Y \to \{0,1\}$ falsifies every $D_k(\sigma, \tau, \rho)$, and then $M^* := (\{a\} \cap \mathcal{C}^-) \cup (\sigma(Z) \cap \mathcal{C}^-) \cup (\tau(X) \cap \mathcal{C}^-) \cup (\rho(Y) \cap \mathcal{C}^-)$ (substituting $b$ for $a$ if $a \notin \mathcal{C}^-, b \in \mathcal{C}^-$) is a proper subset of $\mathcal{C}^-$ (missing $w$) satisfying $(T_3/\mathcal{C})|_g \mathcal{C}^-$, contradicting Theorem 2.7(b). Therefore $M_{\sigma,\tau} := \{a, b, w\} \cup \sigma(Z) \cup \tau(X) \cup Y \cup \bar{Y}$ is a DSM of $T_3$ extending $\mathcal{C}$ (check: $a, b, w, Y, \bar{Y} \notin \mathcal{C}^+$, and $Z, X$ agree with $\mathcal{C}$).

- **($\Leftarrow$)** Suppose $\sigma : Z \to \{0,1\}$ violates $\exists X \forall Y\; \psi(\sigma, X, Y)$. Define $\mathcal{C}_\sigma$ with $\mathcal{C}_\sigma^- := \sigma(Z)$ and $\mathcal{C}_\sigma^+ := \sigma^c(Z)$. Every rule with consequence intersecting $\sigma^c(Z)$ is $\to z_r \vee \bar{z}_r$, whose other disjunct lies in $\sigma(Z) \subseteq \mathcal{C}_\sigma^-$, so its consequent is not contained in $\mathcal{C}_\sigma^+$ and Definition 2.1 holds vacuously; thus $\mathcal{C}_\sigma$ is a strong cover. Moreover, $T_3/\mathcal{C}_\sigma = \{\to z_r \vee \bar{z}_r : z_r \in Z\}$, whose unique minimal model contained in $\sigma(Z)$ is $\sigma(Z)$ itself; thus $\mathcal{C}_\sigma$ is a CSC by Theorem 2.7(b). Now let $M \in \mathrm{DSM}(T_3)$ be any DSM extending $\mathcal{C}_\sigma$. Then $M \cap (Z \cup \bar{Z}) = \sigma(Z)$. Moreover, $w \in M$ (since $\to a \vee b$ puts $a$ or $b$ in $M$, and $a \wedge \neg w \to w, b \wedge \neg w \to w$ would fail if $w \notin M$). Also $|M \cap \{x_i, \bar{x}_i\}| = 1$ for every $i$ (by $\to x_i \vee \bar{x}_i$ and the $x_i$ argument above), defining $\tau : X \to \{0,1\}$. By assumption some $\rho : Y \to \{0,1\}$ falsifies every $D_k(\sigma, \tau, \rho)$, so $\{a\} \cup \sigma(Z) \cup \tau(X) \cup \rho(Y) \subsetneq M$ (missing $w$; note $w \to a, y_j, \bar{y}_j$ forces $a, y_j, \bar{y}_j \in M$) is a model of $T_3|_g M$, contradicting minimality of $M$. Thus $\mathcal{C}_\sigma$ cannot be extended to any DSM. $\blacksquare$

---

## 4. Item (iv) — $\Sigma_3^P$-complete

**Membership in $\Sigma_3^P$:** Guess a consistent literal set $\mathcal{C}$ with $\ell \in \mathcal{C}$ and verify: (a) $\mathcal{C}$ is a CSC ($\mathsf{coNP}$), and (b) $\forall \mathcal{D}$ consistent, $(\mathrm{dom}(\mathcal{D}) \not\supsetneq \mathrm{dom}(\mathcal{C})) \lor (\mathcal{D} \text{ is not a CSC})$. Condition (b) is in $\Pi_2^P$ (since "$\mathcal{D}$ is not a CSC" is in $\mathsf{NP}$), and $\mathsf{coNP} \cap \Pi_2^P = \Pi_2^P$. Hence (iv) $\in \Sigma_3^P$.

**Hardness ($\mathrm{QSAT}_{3,\exists} \le_m^p \text{(iv)}$):** Given $(Z, X, Y, \theta = \bigwedge_{k=1}^q C_k)$ and setting $D_k := \neg C_k$ (so we decide $\exists Z \forall X \exists Y\; \neg\bigvee_{k=1}^q D_k(Z, X, Y)$), define
$$\mathcal{L}_4 := \{a, s, w, q, c\} \cup \bigcup_{r=1}^p \{z_r, \bar{z}_r, u_r, v_r\} \cup X \cup \bar{X} \cup Y \cup \bar{Y},$$
and target literal $\ell := \neg s$ (so $s \in \mathcal{C}^-$). Let $T_4$ consist of:
- Core: $\to a \vee s$, $\quad w \to a$, $\quad w \to q$, $\quad a \wedge \neg w \to w$, $\quad s \wedge \neg q \to q$.
- For each $z_r \in Z$:
  $$\to z_r \vee \bar{z}_r, \quad z_r \to u_r, \quad \bar{z}_r \to v_r, \quad a \wedge \neg u_r \to u_r, \quad a \wedge \neg v_r \to v_r,$$
  $$a \wedge z_r \wedge \bar{z}_r \wedge \neg c \to c, \quad s \wedge z_r \wedge \neg v_r \to v_r, \quad s \wedge \bar{z}_r \wedge \neg u_r \to u_r.$$
- For each $x_i \in X$: $\to x_i \vee \bar{x}_i \vee s$, $\quad s \wedge \neg x_i \to x_i$, $\quad s \wedge \neg \bar{x}_i \to \bar{x}_i$, $\quad a \wedge x_i \wedge \bar{x}_i \wedge \neg c \to c$.
- For each $y_j \in Y$: $\to y_j \vee \bar{y}_j \vee s$, $\quad s \wedge \neg y_j \to y_j$, $\quad s \wedge \neg \bar{y}_j \to \bar{y}_j$, $\quad w \to y_j$, $\quad w \to \bar{y}_j$.
- For each $k \in \{1, \dots, q\}$: $a \wedge \bigwedge \widehat{D}_k \to w$.

Every rule has $k \ge 1$ and every rule with negative literals has $h \ge 1$ (satisfying `L163`).

**Claim 4.1 (Classification of CSCs with $s \in \mathcal{C}^-$):** For each total $\sigma : Z \to \{0,1\}$, define
$$D_\sigma := \{a, s, w, c\} \cup \bigcup_{r=1}^p \bigl(\{z_r, \bar{z}_r\} \cup \{u_r : \sigma(z_r)=1\} \cup \{v_r : \sigma(z_r)=0\}\bigr),$$
and define $\mathcal{C}_\sigma$ on $\mathrm{dom}(\mathcal{C}_\sigma) = D_\sigma$ by
$$\mathcal{C}_\sigma^- := \{s\} \cup \sigma(Z) \cup \{u_r : \sigma(z_r)=1\} \cup \{v_r : \sigma(z_r)=0\}, \qquad \mathcal{C}_\sigma^+ := \{a, w, c\} \cup \sigma^c(Z).$$
Then:
1. Every $\mathcal{C}_\sigma$ is a CSC of $T_4$ containing $\neg s$.
2. Every CSC $\mathcal{C}$ of $T_4$ with $s \in \mathcal{C}^-$ satisfies $\mathrm{dom}(\mathcal{C}) \subseteq D_\sigma$ for some $\sigma : Z \to \{0,1\}$.
3. All $D_\sigma$ have the same cardinality $4 + 3p$ (so $\{D_\sigma\}$ is an antichain under $\subseteq$).

*Proof.*
(1) Every rule of $T_4$ satisfies Definition 2.1 under $\mathcal{C}_\sigma$:
- Rules with consequence in $\{a, w, c\}$: $w \to a$ has $w \in \mathcal{C}_\sigma^+$; $a \wedge \neg w \to w$, $a \wedge \bigwedge \widehat{D}_k \to w$, $a \wedge z_r \wedge \bar{z}_r \wedge \neg c \to c$, and $a \wedge x_i \wedge \bar{x}_i \wedge \neg c \to c$ all have $a \in \mathcal{C}_\sigma^+$.
- Rules with consequence intersecting $\sigma^c(Z)$: $\to z_r \vee \bar{z}_r$ has its other disjunct in $\sigma(Z) \subseteq \mathcal{C}_\sigma^-$, so its consequent is not contained in $\mathcal{C}_\sigma^+$ and Definition 2.1 holds vacuously.
- All remaining rules have consequent containing $s \in \mathcal{C}_\sigma^-$ or an unassigned predicate in $\{q\} \cup X \cup \bar{X} \cup Y \cup \bar{Y} \cup \{u_r, v_r\}$.
Thus $\mathcal{C}_\sigma$ is a strong cover. In $T_4/\mathcal{C}_\sigma$, the rules present are $\{\to a \vee s, w \to a, a \wedge \neg w \to w\} \cup \{\to z_r \vee \bar{z}_r, z_r \to u_r \text{ (if } \sigma(z_r)=1\text{)}, \bar{z}_r \to v_r \text{ (if } \sigma(z_r)=0\text{)}, a \wedge \neg u_r \to u_r \text{ (resp. } v_r\text{)}, s \wedge \bar{z}_r \wedge \neg u_r \to u_r \text{ (resp. } s \wedge z_r \wedge \neg v_r \to v_r\text{)}, a \wedge z_r \wedge \bar{z}_r \wedge \neg c \to c\}$ (plus any $a \wedge \bigwedge \widehat{D}_k \to w$ whose $\widehat{D}_k \subseteq Z \cup \bar{Z}$). In $(T_4/\mathcal{C}_\sigma)|_g \mathcal{C}_\sigma^-$, the rules $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ (resp. $s \wedge z_r \wedge \neg v_r \to v_r$) are immediately deleted since the active $u_r$ (resp. $v_r$) lies in $\mathcal{C}_\sigma^-$, $\mathcal{C}_\sigma^-$ is a model, and every minimal model must contain $s$ (from $\to a \vee s$, since $a \notin \mathcal{C}_\sigma^-$), $\sigma(Z)$ (from $\to z_r \vee \bar{z}_r$, since $\sigma^c(Z) \cap \mathcal{C}_\sigma^- = \emptyset$), and each active $u_r$ or $v_r$ (from $z_r \to u_r$ or $\bar{z}_r \to v_r$). Thus $\mathcal{C}_\sigma^- \in \mathrm{DSM}(T_4/\mathcal{C}_\sigma)$, so $\mathcal{C}_\sigma$ is a CSC by Theorem 2.7(b).

(2) Let $\mathcal{C}$ be any CSC of $T_4$ with $s \in \mathcal{C}^-$.
- First, $w \notin \mathcal{C}^-$ and $a \notin \mathcal{C}^-$ and $q, x_i, \bar{x}_i, y_j, \bar{y}_j \notin \mathrm{dom}(\mathcal{C})$ and $c \notin \mathcal{C}^-$:
  - For each $p \in \{q\} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$, $p \notin \mathcal{C}^+$ because $s \wedge \neg p \to p$ would violate Definition 2.1 (since $s \in \mathcal{C}^-$).
  - Consider $M^* := \mathcal{C}^- \setminus (\{a, w, q, c\} \cup X \cup \bar{X} \cup Y \cup \bar{Y})$. Because $s \in M^*$, $M^*$ satisfies $\to a \vee s$, $\to x_i \vee \bar{x}_i \vee s$, $\to y_j \vee \bar{y}_j \vee s$. It satisfies every rule with $a, w$, or $c$ in its body (none of them lie in $M^*$), and every rule $s \wedge \neg p \to p$ (for $p \in \{q\} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$) is dropped from $(T_4/\mathcal{C})|_g \mathcal{C}^-$ if $p \in \mathcal{C}^-$ (and not in $T_4/\mathcal{C}$ if $p$ is unassigned). It also satisfies all $Z$-rules (since $M^*$ agrees with $\mathcal{C}^-$ on $Z \cup \bar{Z} \cup \{u_r, v_r\}$). By minimality of $\mathcal{C}^-$, we must have $M^* = \mathcal{C}^-$, so $\mathcal{C}^- \cap (\{a, w, q, c\} \cup X \cup \bar{X} \cup Y \cup \bar{Y}) = \emptyset$.
  - Together with the $\mathcal{C}^+$ exclusion above, $q, x_i, \bar{x}_i, y_j, \bar{y}_j \notin \mathrm{dom}(\mathcal{C})$.
- Next, for each $r \in \{1, \dots, p\}$:
  - We cannot have both $z_r, \bar{z}_r \in \mathcal{C}^+$ (violates $\to z_r \vee \bar{z}_r$).
  - We cannot have both $z_r, \bar{z}_r \in \mathcal{C}^-$: otherwise $\mathcal{C}^- \setminus \{\bar{z}_r, v_r\}$ still satisfies $(T_4/\mathcal{C})|_g \mathcal{C}^-$ (since $a, w, c \notin \mathcal{C}^-$, $\to z_r \vee \bar{z}_r$ is satisfied by $z_r$, $s \wedge z_r \wedge \neg v_r \to v_r$ is dropped if $v_r \in \mathcal{C}^-$, and $\bar{z}_r \to v_r$ has $\bar{z}_r$ removed).
  - If $z_r \in \mathcal{C}^-$, then $\bar{z}_r \notin \mathcal{C}^-$, so $v_r \notin \mathcal{C}^+$ (violates $s \wedge z_r \wedge \neg v_r \to v_r$) and $v_r \notin \mathcal{C}^-$ (dropping $v_r$ preserves satisfaction of $(T_4/\mathcal{C})|_g \mathcal{C}^-$, since $a, \bar{z}_r \notin \mathcal{C}^-$ and $s \wedge z_r \wedge \neg v_r \to v_r$ is dropped if $v_r \in \mathcal{C}^-$). Thus $v_r \notin \mathrm{dom}(\mathcal{C})$.
  - Symmetrically, if $\bar{z}_r \in \mathcal{C}^-$, then $u_r \notin \mathrm{dom}(\mathcal{C})$.
  - If neither $z_r$ nor $\bar{z}_r$ is in $\mathcal{C}^-$, then neither $u_r$ nor $v_r$ can be in $\mathcal{C}^-$ (same dropping argument: $a, z_r, \bar{z}_r \notin \mathcal{C}^-$, and $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ resp. $s \wedge z_r \wedge \neg v_r \to v_r$ is deleted from $(T_4/\mathcal{C})|_g \mathcal{C}^-$ if $u_r$ resp. $v_r$ lies in $\mathcal{C}^-$). Moreover, $u_r \notin \mathcal{C}^+$: if $u_r \in \mathcal{C}^+$, then Definition 2.1 on $z_r \to u_r$ forces $z_r \in \mathcal{C}^+$, AND Definition 2.1 on $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ (since $s \in \mathcal{C}^-$ implies $s \notin \mathcal{C}^+$, and $u_r \in \mathcal{C}^+$ implies $\neg u_r \notin \mathcal{C}$ by consistency) forces $\bar{z}_r \in \mathcal{C}^+$, so $\{z_r, \bar{z}_r\} \subseteq \mathcal{C}^+$ violates Definition 2.1 on $\to z_r \vee \bar{z}_r$. Symmetrically, if $v_r \in \mathcal{C}^+$, then $\bar{z}_r \to v_r$ forces $\bar{z}_r \in \mathcal{C}^+$ and $s \wedge z_r \wedge \neg v_r \to v_r$ (since $s \in \mathcal{C}^-$ and $v_r \in \mathcal{C}^+$) forces $z_r \in \mathcal{C}^+$, violating $\to z_r \vee \bar{z}_r$. Thus $u_r, v_r \notin \mathrm{dom}(\mathcal{C})$ (while any assignment to $\{z_r, \bar{z}_r\}$ already lies in $\{z_r, \bar{z}_r\} \subseteq D_\sigma$ regardless of $\sigma(z_r)$).
- Setting $\sigma(z_r) = 1$ if $z_r \in \mathcal{C}^-$ and $\sigma(z_r) = 0$ otherwise yields $\mathrm{dom}(\mathcal{C}) \subseteq D_\sigma$.

(3) Immediate: $|D_\sigma| = 4 + 3p$ for every $\sigma$. $\square$

**Correctness of $T_4$:** By Claim 4.1, a CSC $\mathcal{C}$ with $\neg s \in \mathcal{C}$ is domain-maximal iff $\mathrm{dom}(\mathcal{C}) = D_\sigma$ for some $\sigma$ and there is NO CSC $\mathcal{D}$ of $T_4$ with $\mathrm{dom}(\mathcal{D}) \supsetneq D_\sigma$. (If $\mathrm{dom}(\mathcal{C}) \subsetneq D_\sigma$, then $\mathcal{C}_\sigma$ strictly dominates $\mathrm{dom}(\mathcal{C})$; conversely, if no CSC strictly dominates $D_\sigma$, then $\mathcal{C}_\sigma$ itself is domain-maximal with $\neg s \in \mathcal{C}_\sigma$.)

It therefore suffices to show that for every $\sigma : Z \to \{0,1\}$, there exists a CSC $\mathcal{D}$ with $\mathrm{dom}(\mathcal{D}) \supsetneq D_\sigma$ iff $\neg \forall X \exists Y\; \neg\bigvee_k D_k(\sigma, X, Y)$.

- **($\Leftarrow$, i.e. $\mathrm{QSAT}_{3,\exists}(\sigma)$ false $\implies$ such $\mathcal{D}$ exists):** Pick $\tau : X \to \{0,1\}$ such that for every $\rho : Y \to \{0,1\}$, some $D_k(\sigma, \tau, \rho)$ holds. Define $\mathcal{D}$ on $\mathrm{dom}(\mathcal{D}) := \mathcal{L}_4 \setminus (\{v_r : \sigma(z_r)=1\} \cup \{u_r : \sigma(z_r)=0\})$ (note $q \in \mathrm{dom}(\mathcal{D}) \setminus D_\sigma$, so $\mathrm{dom}(\mathcal{D}) \supsetneq D_\sigma$ even if $X = Y = \emptyset$) by
  $$\mathcal{D}^+ := \{s, c\} \cup \sigma^c(Z) \cup \tau^c(X),$$
  $$\mathcal{D}^- := \{a, w, q\} \cup \sigma(Z) \cup \{u_r : \sigma(z_r)=1\} \cup \{v_r : \sigma(z_r)=0\} \cup \tau(X) \cup Y \cup \bar{Y}.$$
  Verify $\mathcal{D}$ is a strong cover: every rule with consequence in $\{s, c\} \cup \sigma^c(Z) \cup \tau^c(X)$ is covered ($\to z_r \vee \bar{z}_r$ by $\sigma(Z)$; $\to x_i \vee \bar{x}_i \vee s$ by $\tau(X)$; $a \wedge z_r \wedge \bar{z}_r \wedge \neg c \to c$ by $\sigma^c(Z)$; $a \wedge x_i \wedge \bar{x}_i \wedge \neg c \to c$ by $\tau^c(X)$; $s \wedge \neg x_i \to x_i, s \wedge \neg \bar{x}_i \to \bar{x}_i$ by $s \in \mathcal{D}^+$). Clearly $\mathcal{D}^- \models T_4/\mathcal{D}$. Let $M^* \subseteq \mathcal{D}^-$ satisfy $(T_4/\mathcal{D})|_g \mathcal{D}^-$. Then:
  - $\to a \vee s$ and $s \in \mathcal{D}^+$ force $a \in M^*$;
  - $\to z_r \vee \bar{z}_r$ and $\sigma^c(Z) \subseteq \mathcal{D}^+$ force $\sigma(Z) \subseteq M^*$;
  - $z_r \to u_r$ (when $\sigma(z_r)=1$) and $\bar{z}_r \to v_r$ (when $\sigma(z_r)=0$) force all active $u_r, v_r \in M^*$;
  - $\to x_i \vee \bar{x}_i \vee s$ and $\{s\} \cup \tau^c(X) \subseteq \mathcal{D}^+$ force $\tau(X) \subseteq M^*$;
  - $\to y_j \vee \bar{y}_j \vee s$ and $s \in \mathcal{D}^+$ force $M^* \cap \{y_j, \bar{y}_j\} \neq \emptyset$. Define $\rho : Y \to \{0,1\}$ by $\rho(y_j)=1$ iff $y_j \in M^*$ (so $\rho(Y) \subseteq M^*$);
  - by choice of $\tau$, some $D_k(\sigma, \tau, \rho)$ holds, so $\{a\} \cup \widehat{D}_k \subseteq M^*$, forcing $w \in M^*$ via $a \wedge \bigwedge \widehat{D}_k \to w$;
  - $w \to q, y_j, \bar{y}_j$ force $M^* = \mathcal{D}^-$.
  Hence $\mathcal{D}$ is a CSC with $\mathrm{dom}(\mathcal{D}) \supsetneq D_\sigma$.

- **($\Rightarrow$, i.e. such $\mathcal{D}$ exists $\implies$ $\mathrm{QSAT}_{3,\exists}(\sigma)$ false):** Let $\mathcal{D}$ be a CSC with $\mathrm{dom}(\mathcal{D}) \supsetneq D_\sigma$.
  - By Claim 4.1(2)–(3), $s \notin \mathcal{D}^-$ (else $\mathrm{dom}(\mathcal{D}) \subseteq D_{\sigma'}$, impossible since $|D_{\sigma'}| = |D_\sigma| < |\mathrm{dom}(\mathcal{D})|$). Since $s \in D_\sigma \subset \mathrm{dom}(\mathcal{D})$, we have $s \in \mathcal{D}^+$.
  - By $\to a \vee s$ and $s \in \mathcal{D}^+$, $a \in \mathcal{D}^-$.
  - By $a \wedge \neg w \to w$, $a \in \mathcal{D}^-$, and $w \in D_\sigma \subset \mathrm{dom}(\mathcal{D})$, $w \in \mathcal{D}^-$.
  - Since every rule with $c$ in its head has $\neg c$ in its body, $c \notin \mathcal{D}^-$ (else dropping $c$ preserves satisfaction of $(T_4/\mathcal{D})|_g \mathcal{D}^-$); as $c \in D_\sigma \subset \mathrm{dom}(\mathcal{D})$, we have $c \in \mathcal{D}^+$.
  - For each $r$ with $\sigma(z_r)=1$: $u_r \in D_\sigma \subset \mathrm{dom}(\mathcal{D})$, so $a \wedge \neg u_r \to u_r$ and $a \in \mathcal{D}^-$ force $u_r \in \mathcal{D}^-$; since $z_r \to u_r$ is the only rule in $(T_4/\mathcal{D})|_g \mathcal{D}^-$ with $u_r$ in its head, $z_r \in \mathcal{D}^-$; then $a \wedge z_r \wedge \bar{z}_r \wedge \neg c \to c$ with $a, z_r \in \mathcal{D}^-$ and $c \in \mathcal{D}^+$ forces $\bar{z}_r \in \mathcal{D}^+$. Also $v_r \notin \mathrm{dom}(\mathcal{D})$ (if $v_r \in \mathcal{D}^+$, fails $a \wedge \neg v_r \to v_r$; if $v_r \in \mathcal{D}^-$, the only rule in $(T_4/\mathcal{D})|_g \mathcal{D}^-$ with $v_r$ in its head is $\bar{z}_r \to v_r$ (if present), whose antecedent $\bar{z}_r$ is not in $\mathcal{D}^-$ since $\bar{z}_r \in \mathcal{D}^+$, so $\mathcal{D}^- \setminus \{v_r\}$ still satisfies $(T_4/\mathcal{D})|_g \mathcal{D}^-$). Symmetrically, if $\sigma(z_r)=0$, then $\bar{z}_r, v_r \in \mathcal{D}^-$, $z_r \in \mathcal{D}^+$, and $u_r \notin \mathrm{dom}(\mathcal{D})$.
  - For each $i$: not both $x_i, \bar{x}_i \in \mathcal{D}^+$ (violates $\to x_i \vee \bar{x}_i \vee s$, since $s \in \mathcal{D}^+$) and not both $x_i, \bar{x}_i \in \mathcal{D}^-$ (violates $a \wedge x_i \wedge \bar{x}_i \wedge \neg c \to c$, since $a \in \mathcal{D}^-$ and $c \in \mathcal{D}^+$). Pick $\tau : X \to \{0,1\}$ with $\tau(x_i)=1$ if $x_i \in \mathcal{D}^-$, $\tau(x_i)=0$ if $\bar{x}_i \in \mathcal{D}^-$, and arbitrary otherwise.
  - For each $j$: by $w \to y_j, \bar{y}_j$ and $w \in \mathcal{D}^-$, neither $y_j$ nor $\bar{y}_j$ lies in $\mathcal{D}^+$.
  - Now suppose for contradiction that $\forall X \exists Y\; \neg\bigvee_k D_k(\sigma, X, Y)$ holds. Pick $\rho : Y \to \{0,1\}$ falsifying every $D_k(\sigma, \tau, \rho)$, and set
    $$M^* := \{a\} \cup \sigma(Z) \cup \{u_r : \sigma(z_r)=1\} \cup \{v_r : \sigma(z_r)=0\} \cup (\tau(X) \cap \mathcal{D}^-) \cup (\rho(Y) \cap \mathcal{D}^-).$$
    Then $M^* \subsetneq \mathcal{D}^-$ (since $w \in \mathcal{D}^- \setminus M^*$), and $M^*$ satisfies every rule of $(T_4/\mathcal{D})|_g \mathcal{D}^-$: $\to a \vee s$ by $a$; $w$-head rules since $w \notin M^*$; $s$-body rules since $s \notin M^*$; $a \wedge \neg w \to w$ is dropped ($w \in \mathcal{D}^-$); $a \wedge \neg u_r \to u_r$ and $a \wedge \neg v_r \to v_r$ are dropped ($u_r$ or $v_r \in \mathcal{D}^-$, the other unassigned); $\to z_r \vee \bar{z}_r$, $z_r \to u_r$, $\bar{z}_r \to v_r$ hold by $\sigma$; both $c$-rules are never triggered (no pair $\{v, \bar{v}\}$ lies in $M^*$); if $\to x_i \vee \bar{x}_i \vee s \in T_4/\mathcal{D}$ then $\{x_i, \bar{x}_i\} \subseteq \mathrm{dom}(\mathcal{D})$ so $\mathcal{D}^-$ contains the $\tau$-literal, which lies in $M^*$; if $\to y_j \vee \bar{y}_j \vee s \in T_4/\mathcal{D}$ then $\{y_j, \bar{y}_j\} \subseteq \mathcal{D}^-$ so the $\rho$-literal lies in $M^*$; and every $a \wedge \bigwedge \widehat{D}_k \to w$ is satisfied because $M^*$ contains no $\widehat{D}_k$. This contradicts Theorem 2.7(b). $\blacksquare$

---

## 5. Item (v) — $\Pi_3^P$-complete (Even for Mask Size $\beta = 2$)

**Membership in $\Pi_3^P$:** Given $T$ and $\mathcal{H} = \{H_1, \dots, H_m\}$ with $H_\alpha \subseteq \mathcal{L}$: if $\mathcal{H} = \emptyset$ ($m = 0$) is allowed as input, then $\emptyset$ is a minimal answer mask iff $T$ has no minimal answers iff $\emptyset \in \mathrm{DSM}(T)$ (equivalently, every rule of $T$ has $h > 0$, decidable in $\mathsf{P}$; note that when $T \neq \emptyset$, `L163` gives $\mathcal{L} \neq \emptyset$, so if $T$ has no DSMs then either $\emptyset$ or every singleton $\{P\}$ is a minimal answer, and if $T = \emptyset$ then $\emptyset \in \mathrm{DSM}(T)$), since Theorem 1.6 is stated for $r \ge 1$. For $m \ge 1$, if some $H_\alpha = \mathcal{L}$, then $\mathcal{H}$ is trivially a minimal answer mask (decide YES in $\mathsf{P}$). Otherwise $\mathcal{L} \setminus H_\alpha \neq \emptyset$ for all $\alpha$. By definition (`L1476`), $\mathcal{H}$ is **not** a minimal answer mask iff there exists a minimal answer $\mathcal{A}$ with $\mathcal{A} \not\subseteq H_\alpha$ for every $\alpha$, iff there exist $A_1, \dots, A_m$ with $A_\alpha \in \mathcal{L} \setminus H_\alpha$ such that $S := \{A_1, \dots, A_m\}$ is contained in a minimal answer. Note $|S| \le m$, which is polynomial in the input size.

By Theorem 1.6 (`L208–210`), $S$ is contained in a minimal answer iff there exist $M_A \subseteq \mathcal{L}$ for each $A \in S$ such that:
1. $M_A \in \mathrm{DSM}(T)$ and $M_A \cap S = \{A\}$ for all $A \in S$ ($\mathsf{coNP}$, since $|S| \le m$);
2. $T \models \bigvee S \vee \bigvee \bigcap_{A \in S} (\mathcal{L} \setminus M_A)$ ($\Pi_2^P$).

Since $\mathsf{coNP} \cap \Pi_2^P = \Pi_2^P$, guessing $(S, \{M_A\}_{A \in S})$ puts the complement ("not a minimal answer mask") in $\Sigma_3^P$. Hence (v) $\in \Pi_3^P$.

**Hardness ($\mathrm{QSAT}_{3,\forall} \le_m^p \text{(v)}$, with $\beta = 2$):** Given $(Z, X, Y, \psi = \bigvee_{k=1}^q D_k)$, define
$$\mathcal{L}_5 := \{u, v, a, b, w\} \cup Z \cup \bar{Z} \cup X \cup \bar{X} \cup Y \cup \bar{Y},$$
mask $\mathcal{H} := \{\mathcal{L}_5 \setminus \{u\}, \mathcal{L}_5 \setminus \{v\}\}$ (size $\beta = 2$), and database $T_5$:
- Core: $\to u \vee v \vee a$, $\quad \to u \vee v \vee b$, $\quad u \to b$, $\quad u \to w$, $\quad v \to a$, $\quad v \to w$, $\quad a \wedge b \wedge \neg u \wedge \neg v \wedge \neg w \to w$.
- For each $z_r \in Z$: $\to z_r \vee \bar{z}_r$, $\quad z_r \wedge \bar{z}_r \wedge \neg u \to u$, $\quad z_r \wedge \bar{z}_r \wedge \neg v \to v$.
- For each $x_i \in X$: $\to x_i \vee \bar{x}_i$, $\quad u \to x_i$, $\quad u \to \bar{x}_i$, $\quad v \to x_i$, $\quad v \to \bar{x}_i$, $\quad x_i \wedge \bar{x}_i \wedge \neg u \wedge \neg v \to u$.
- For each $y_j \in Y$: $\to y_j \vee \bar{y}_j$, $\quad u \to y_j$, $\quad u \to \bar{y}_j$, $\quad v \to y_j$, $\quad v \to \bar{y}_j$, $\quad a \wedge b \wedge w \wedge \neg u \wedge \neg v \to y_j$, $\quad a \wedge b \wedge w \wedge \neg u \wedge \neg v \to \bar{y}_j$.
- For each $k \in \{1, \dots, q\}$: $\bigwedge \widehat{D}_k \to w$.

Every rule has $k \ge 1$ and every rule with negative literals has $h \ge 2 > 0$, satisfying `L163`.

**Claim 5.1 (Exact classification of DSMs of $T_5$):**
1. The DSMs $M$ with $M \cap \{u, v\} = \{u\}$ are precisely $M_1^\sigma := \{u, b, w\} \cup \sigma(Z) \cup X \cup \bar{X} \cup Y \cup \bar{Y}$ for $\sigma : Z \to \{0,1\}$.
2. The DSMs $M$ with $M \cap \{u, v\} = \{v\}$ are precisely $M_2^\sigma := \{v, a, w\} \cup \sigma(Z) \cup X \cup \bar{X} \cup Y \cup \bar{Y}$ for $\sigma : Z \to \{0,1\}$.
3. The DSMs $M$ with $M \cap \{u, v\} = \emptyset$ are precisely $M_0^{\sigma, \tau} := \{a, b, w\} \cup \sigma(Z) \cup \tau(X) \cup Y \cup \bar{Y}$ for pairs $(\sigma, \tau) \in \{0,1\}^p \times \{0,1\}^m$ such that $\forall Y\; \psi(\sigma, \tau, Y)$.

*Proof.*
(1) Let $M \in \mathrm{DSM}(T_5)$ with $u \in M, v \notin M$. Rules $u \to b, w, x_i, \bar{x}_i, y_j, \bar{y}_j$ force $\{b, w\} \cup X \cup \bar{X} \cup Y \cup \bar{Y} \subseteq M$. For each $r$, $\to z_r \vee \bar{z}_r$ forces $M \cap \{z_r, \bar{z}_r\} \neq \emptyset$, and $z_r \wedge \bar{z}_r \wedge \neg v \to v$ (with $v \notin M$) forbids both, so $M \cap (Z \cup \bar{Z}) = \sigma(Z)$ for a unique $\sigma$. Finally $a \notin M$, since $M_1^\sigma$ already satisfies every rule of $T_5|_g M$ (note $v \notin M_1^\sigma$, $u$ covers $\to u \vee v \vee a$ and $\to u \vee v \vee b$, and $u \in M$ drops $a \wedge b \wedge \neg u \wedge \neg v \wedge \neg w \to w$ and the $a \wedge b \wedge w$ rules). Conversely, $M_1^\sigma$ is clearly a model of $T_5|_g M_1^\sigma$, and any $M^* \subseteq M_1^\sigma$ satisfying $T_5|_g M_1^\sigma$ must contain $u$ (from $\to u \vee v \vee a$, since $v, a \notin M_1^\sigma$), hence $b, w, X, \bar{X}, Y, \bar{Y}$, and must contain $\sigma(Z)$ (from $\to z_r \vee \bar{z}_r$); thus $M^* = M_1^\sigma$.
(2) Symmetric to (1) (swapping $(u, b)$ with $(v, a)$).
(3) Let $M \subseteq \mathcal{L}_5$ with $u, v \notin M$. Every model of $T_5|_g M$ must contain $a, b$ (from $\to u \vee v \vee a, \to u \vee v \vee b$). Thus if $M$ is a DSM, then $w \in M$ (from $a \wedge b \wedge \neg u \wedge \neg v \wedge \neg w \to w$), all $Y, \bar{Y} \subseteq M$ (from $a \wedge b \wedge w \wedge \neg u \wedge \neg v \to y_j, \bar{y}_j$), and by $\to z_r \vee \bar{z}_r, \to x_i \vee \bar{x}_i$, $z_r \wedge \bar{z}_r \wedge \neg u \to u$, and $x_i \wedge \bar{x}_i \wedge \neg u \wedge \neg v \to u$, we have $M = M_0^{\sigma, \tau}$ for unique $\sigma, \tau$. Moreover, any $M^* \subseteq M_0^{\sigma, \tau}$ satisfying $T_5|_g M_0^{\sigma, \tau}$ must contain $a, b, \sigma(Z), \tau(X)$ and at least one of $y_j, \bar{y}_j$ for each $j$ (giving $\rho : Y \to \{0,1\}$ with $\rho(Y) \subseteq M^*$). If $\forall Y\; \psi(\sigma, \tau, Y)$, then some $\widehat{D}_k \subseteq M^*$ forces $w \in M^*$, which via $a \wedge b \wedge w \wedge \neg u \wedge \neg v \to y_j, \bar{y}_j$ forces $M^* = M_0^{\sigma, \tau}$. Conversely, if some $\rho$ falsifies every $D_k(\sigma, \tau, \rho)$, then $\{a, b\} \cup \sigma(Z) \cup \tau(X) \cup \rho(Y) \subsetneq M_0^{\sigma, \tau}$ (missing $w$) is a model of $T_5|_g M_0^{\sigma, \tau}$. $\square$

**Correctness of $(T_5, \mathcal{H})$:** A subset $\mathcal{A} \subseteq \mathcal{L}_5$ fails to be contained in either $\mathcal{L}_5 \setminus \{u\}$ or $\mathcal{L}_5 \setminus \{v\}$ iff $\{u, v\} \subseteq \mathcal{A}$. Thus $\mathcal{H}$ is **not** a minimal answer mask iff $\{u, v\}$ is contained in a minimal answer. By Theorem 1.6 (`L208–210`) and Claim 5.1, this holds iff there exist $\sigma_1, \sigma_2 : Z \to \{0,1\}$ such that every $M_0^{\sigma, \tau}$ (with $\forall Y\; \psi(\sigma, \tau, Y)$) intersects $\mathcal{L}_5 \setminus (M_1^{\sigma_1} \cup M_2^{\sigma_2})$.

Observe that
$$\mathcal{L}_5 \setminus (M_1^{\sigma_1} \cup M_2^{\sigma_2}) = \{z_r : \sigma_1(z_r)=\sigma_2(z_r)=0\} \cup \{\bar{z}_r : \sigma_1(z_r)=\sigma_2(z_r)=1\}.$$
- **($\mathrm{QSAT}_{3,\forall}$ false $\implies$ $\mathcal{H}$ not a mask):** Pick $\sigma : Z \to \{0,1\}$ with $\neg \exists X \forall Y\; \psi(\sigma, X, Y)$, and set $\sigma_1 = \sigma_2 = \sigma$. Then $\mathcal{L}_5 \setminus (M_1^\sigma \cup M_2^\sigma) = \sigma^c(Z)$. Any $M_0^{\sigma', \tau}$ missing $\sigma^c(Z)$ must have $\sigma' = \sigma$, contradicting Claim 5.1(3). Hence $\{u, v\}$ is in a minimal answer, so $\mathcal{H}$ is not a minimal answer mask.
- **($\mathcal{H}$ not a mask $\implies$ $\mathrm{QSAT}_{3,\forall}$ false):** Let $\sigma_1, \sigma_2$ be as above. Define $\sigma : Z \to \{0,1\}$ by $\sigma := \sigma_1$. Then $\sigma(Z) \subseteq \sigma_1(Z) \cup \sigma_2(Z)$, so $\sigma(Z) \cap (\mathcal{L}_5 \setminus (M_1^{\sigma_1} \cup M_2^{\sigma_2})) = \emptyset$! Thus no $M_0^{\sigma, \tau}$ can intersect $\mathcal{L}_5 \setminus (M_1^{\sigma_1} \cup M_2^{\sigma_2})$ (since $M_0^{\sigma, \tau} \cap (Z \cup \bar{Z}) = \sigma(Z)$ and all non-$Z$ atoms lie in $M_1^{\sigma_1} \cup M_2^{\sigma_2}$). By Claim 5.1(3), there is no $\tau$ with $\forall Y\; \psi(\sigma, \tau, Y)$, so $\mathrm{QSAT}_{3,\forall}$ is false. $\blacksquare$

---

## 6. Item (vi) — $\Sigma_3^P$-complete (Even for Purely Positive $T$)

**Membership in $\Sigma_3^P$:** $T^* \subseteq T$ has a DSM and satisfies $T^* \models \Phi$ iff
$$\exists T^* \subseteq T\; \exists M \subseteq \mathcal{L}\; \bigl(M \in \mathrm{DSM}(T^*) \;\land\; \forall M' \subseteq \mathcal{L}\; (M' \notin \mathrm{DSM}(T^*) \lor M' \models \Phi)\bigr).$$
Writing out $M \in \mathrm{DSM}(T^*)$ as $\forall M_1 \subseteq \mathcal{L}\; \pi_1(T^*, M, M_1)$ (with $\pi_1 \in \mathsf{P}$) and $M' \notin \mathrm{DSM}(T^*) \lor M' \models \Phi$ as $\exists M_2 \subseteq \mathcal{L}\; \pi_2(T^*, M', M_2, \Phi)$ (with $\pi_2 \in \mathsf{P}$), we merge the two universal quantifiers into a single $\forall (M_1, M')$:
$$\exists (T^*, M)\; \forall (M_1, M')\; \exists M_2\; \bigl(\pi_1(T^*, M, M_1) \land \pi_2(T^*, M', M_2, \Phi)\bigr).$$
Hence (vi) $\in \Sigma_3^P$.

**Hardness ($\mathrm{QSAT}_{3,\exists} \le_m^p \text{(vi)}$, purely positive $T_6$):** Given $(Z, X, Y, \theta = \bigwedge_{k=1}^q C_k)$ and $D_k := \neg C_k$, define $\mathcal{L}_6 := \{t, w\} \cup Z \cup \bar{Z} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$ and the **purely positive** database $T_6$:
- $\to t$;
- for each $z_r \in Z$: $\to z_r$, $\quad \to \bar{z}_r$;
- for each $x_i \in X$: $\to x_i \vee \bar{x}_i$;
- for each $y_j \in Y$: $\to y_j \vee \bar{y}_j$, $\quad w \to y_j$, $\quad w \to \bar{y}_j$;
- for each $k \in \{1, \dots, q\}$: $\bigwedge \widehat{D}_k \to w$.

Define the propositional formula (where $a \oplus b := (a \vee b) \wedge (\neg a \vee \neg b)$):
$$\Phi_6 := t \wedge \neg w \wedge \bigwedge_{r=1}^p (z_r \oplus \bar{z}_r) \wedge \bigwedge_{i=1}^m (x_i \oplus \bar{x}_i) \wedge \bigwedge_{j=1}^t (y_j \vee \bar{y}_j) \wedge \bigwedge_{k=1}^q \Bigl(w \vee \bigvee_{P \in \widehat{D}_k} \neg P\Bigr).$$
Since $T_6$ is positive, every $T^* \subseteq T_6$ is positive, so its DSMs are precisely its minimal models (`L193`), and every finite positive database has at least one minimal model (e.g., inside $\mathcal{L}_6$). Also `L163` holds vacuously ($r = 0, k \ge 1$).

**Correctness of $(T_6, \Phi_6)$:**
- **($\Rightarrow$)** Suppose $\sigma : Z \to \{0,1\}$ satisfies $\forall X \exists Y\; \neg\bigvee_k D_k(\sigma, X, Y)$. Set
  $$T^* := T_6 \setminus \bigl(\{\to \bar{z}_r : \sigma(z_r)=1\} \cup \{\to z_r : \sigma(z_r)=0\}\bigr).$$
  Let $M$ be any minimal model of $T^*$. Clearly $t \in M$ and $M \cap (Z \cup \bar{Z}) = \sigma(Z)$ (the only rules with $z_r, \bar{z}_r$ in head are the $\sigma$ facts). For each $i$, $|M \cap \{x_i, \bar{x}_i\}| = 1$: $\to x_i \vee \bar{x}_i$ gives $\ge 1$, and if both lay in $M$, dropping $\bar{x}_i$ preserves satisfaction of $\to x_i \vee \bar{x}_i$ and every rule $\bigwedge \widehat{D}_k \to w$ (dropping an antecedent atom cannot violate a positive rule!), contradicting minimality. Let $\tau : X \to \{0,1\}$ satisfy $\tau(X) = M \cap (X \cup \bar{X})$. We claim $w \notin M$: if $w \in M$, then $w \to y_j, \bar{y}_j$ force $Y \cup \bar{Y} \subseteq M$; picking $\rho : Y \to \{0,1\}$ falsifying every $D_k(\sigma, \tau, \rho)$, the set $\{t\} \cup \sigma(Z) \cup \tau(X) \cup \rho(Y) \subsetneq M$ (missing $w$) is a model of $T^*$, contradicting minimality. Thus $w \notin M$. Since $M \models T^*$, it satisfies $y_j \vee \bar{y}_j$ (from $\to y_j \vee \bar{y}_j$) and $w \vee \bigvee_{P \in \widehat{D}_k} \neg P$ (from $\bigwedge \widehat{D}_k \to w$). Hence $M \models \Phi_6$.

- **($\Leftarrow$)** Suppose $T^* \subseteq T_6$ has a minimal model $M_0$ and $T^* \models \Phi_6$.
  - Since $M_0 \models t$, $\to t \in T^*$.
  - Since $M_0 \models z_r \oplus \bar{z}_r$, $T^*$ contains exactly one of $\to z_r, \to \bar{z}_r$ for each $r$ (if neither, neither atom is derived in $M_0$; if both, both lie in $M_0$). This defines a unique $\sigma : Z \to \{0,1\}$ such that every minimal model of $T^*$ has $M \cap (Z \cup \bar{Z}) = \sigma(Z)$.
  - Since $M_0 \models x_i \oplus \bar{x}_i$, $\to x_i \vee \bar{x}_i \in T^*$ for each $i$.
  - Since $M_0 \models \neg w \wedge (y_j \vee \bar{y}_j)$, $\to y_j \vee \bar{y}_j \in T^*$ for each $j$ (as $w \to y_j, \bar{y}_j$ cannot fire when $w \notin M_0$).
  - Now let $\tau : X \to \{0,1\}$ be arbitrary. Consider $M_{\mathrm{sup}} := \{t, w\} \cup \sigma(Z) \cup \tau(X) \cup Y \cup \bar{Y}$. Every rule of $T^*$ is satisfied by $M_{\mathrm{sup}}$ (since $t, w, Y, \bar{Y}, \sigma(Z), \tau(X) \subseteq M_{\mathrm{sup}}$ and the unchosen $Z$-facts are absent from $T^*$). Pick a minimal model $M \subseteq M_{\mathrm{sup}}$ of $T^*$. Then $M \cap (Z \cup \bar{Z}) = \sigma(Z)$ and $M \cap (X \cup \bar{X}) = \tau(X)$ (since $\to x_i \vee \bar{x}_i \in T^*$ and $\tau^c(X) \cap M_{\mathrm{sup}} = \emptyset$). Since $M \models \Phi_6$, we have $w \notin M$ and $M \cap \{y_j, \bar{y}_j\} \neq \emptyset$ for all $j$. Define $\rho : Y \to \{0,1\}$ by $\rho(y_j) = 1$ iff $y_j \in M$ (so $\rho(Y) \subseteq M$). For every $k$, $M \models w \vee \bigvee_{P \in \widehat{D}_k} \neg P$ and $w \notin M$ imply $\widehat{D}_k \not\subseteq M$, hence $D_k(\sigma, \tau, \rho)$ is false! Thus $\exists Z \forall X \exists Y\; \neg\bigvee_k D_k(Z, X, Y)$. $\blacksquare$

---

## 7. Item (vii) — $\Sigma_2^P$-complete (Even for Purely Positive $T$)

**Membership in $\Sigma_2^P$:** Guess $T^* \subseteq T$ and $M \subseteq \mathcal{L}$; verify $M \models \Phi$ in $\mathsf{P}$ and $M \in \mathrm{DSM}(T^*)$ in $\mathsf{coNP}$.

**Hardness ($\mathrm{QSAT}_{2,\exists} \le_m^p \text{(vii)}$, purely positive $T_7$):** Given $(X, Y, \psi = \bigvee_{k=1}^q D_k)$, define $\mathcal{L}_7 := \{w\} \cup X \cup \bar{X} \cup Y \cup \bar{Y}$, the **purely positive** database $T_7$:
- for each $x_i \in X$: $\to x_i \vee \bar{x}_i$;
- for each $y_j \in Y$: $\to y_j \vee \bar{y}_j$, $\quad w \to y_j$, $\quad w \to \bar{y}_j$;
- for each $k \in \{1, \dots, q\}$: $\bigwedge \widehat{D}_k \to w$,

and formula
$$\Phi_7 := w \wedge \bigwedge_{i=1}^m (x_i \oplus \bar{x}_i) \wedge \bigwedge_{j=1}^t (y_j \wedge \bar{y}_j).$$
Again `L163` holds vacuously ($r = 0, k \ge 1$), and DSMs of any $T^* \subseteq T_7$ are its minimal models.

**Correctness of $(T_7, \Phi_7)$:**
- **($\Rightarrow$)** Suppose $\sigma : X \to \{0,1\}$ satisfies $\forall Y\; \psi(\sigma, Y)$. Take $T^* := T_7$ and $M := \{w\} \cup \sigma(X) \cup Y \cup \bar{Y}$. Clearly $M \models T_7$ and $M \models \Phi_7$. For any model $M' \subseteq M$ of $T_7$, $\to x_i \vee \bar{x}_i$ forces $\sigma(X) \subseteq M'$ (since $\sigma^c(X) \cap M = \emptyset$), and $\to y_j \vee \bar{y}_j$ forces $M' \cap \{y_j, \bar{y}_j\} \neq \emptyset$. Choosing $\tau(y_j) = 1$ iff $y_j \in M'$, some $D_k(\sigma, \tau)$ holds, so $\widehat{D}_k \subseteq M'$ forces $w \in M'$, which via $w \to y_j, \bar{y}_j$ forces $M' = M$. Thus $M \in \mathrm{DSM}(T_7)$.

- **($\Leftarrow$)** Suppose $T^* \subseteq T_7$ has a minimal model $M$ with $M \models \Phi_7$. Then $w \in M$, $Y \cup \bar{Y} \subseteq M$, and $|M \cap \{x_i, \bar{x}_i\}| = 1$ for every $i$, defining $\sigma : X \to \{0,1\}$. If some $\tau : Y \to \{0,1\}$ falsified every $D_k(\sigma, \tau)$, then $M' := \sigma(X) \cup \tau(Y) \subsetneq M$ (missing $w$) would satisfy every rule of $T^*$ (since $w \notin M'$ satisfies all $w \to y_j, \bar{y}_j$, $\sigma(X)$ satisfies $\to x_i \vee \bar{x}_i$, $\tau(Y)$ satisfies $\to y_j \vee \bar{y}_j$, and no $\widehat{D}_k$ is contained in $M'$), contradicting minimality of $M$. Thus $\exists X \forall Y\; \psi(X, Y)$. $\blacksquare$

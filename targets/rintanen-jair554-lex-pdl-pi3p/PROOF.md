# Proof: $\Pi_3^p$-Completeness of Lexicographic Prioritized Default Logic with Partial Priorities

**Target:** Jussi Rintanen, *Complexity of Prioritized Default Logics*, *Journal of Artificial Intelligence Research* **9** (1998), pp. 423–461 (`doi:10.1613/jair.554`, `jair:10218/24300`, author mirror `arXiv:1105.5453v1`), §5.1 (p. 449, PDF p. 27, immediately after Corollary 5.16).

## 1. Problem Statement and Definitions

In Rintanen (1998, §3, pp. 426–427), a finite propositional *default theory* is a pair $\Delta = \langle D, W \rangle$, where $W$ is a finite set of classical propositional formulae and $D$ is a finite set of default rules $\alpha : \beta_1, \dots, \beta_k / \gamma$ whose prerequisite $\alpha$, justifications $\beta_1, \dots, \beta_k$, and conclusion $\gamma$ are arbitrary classical propositional formulae. A default is *normal* if it has the form $\alpha : \beta / \beta$. We write $\mathrm{Cn}(S)$ for classical propositional deductive closure of $S \subseteq \mathcal{L}$, and $\Gamma_\Delta(S)$ for Reiter's operator (Definition 3.1, p. 426): the smallest deductively closed subset of $\mathcal{L}$ containing $W$ and containing $\gamma$ whenever $\alpha : \beta_1, \dots, \beta_k / \gamma \in D$, $\alpha \in \Gamma_\Delta(S)$, and $\{\neg \beta_1, \dots, \neg \beta_k\} \cap S = \emptyset$. A set $E \subseteq \mathcal{L}$ is a *(Reiter) extension* of $\Delta$ iff $\Gamma_\Delta(E) = E$. By Theorem 3.4 (p. 427, Reiter 1980), every extension equals $\mathrm{Cn}(W \cup \{\gamma \mid \alpha : \beta_1, \dots, \beta_k / \gamma \in GD(E, \Delta)\})$, where $GD(E, \Delta)$ is the set of generating defaults of $E$.

In §5 (pp. 440–445), given a strict partial order $\mathcal{P}$ (irreflexive and transitive, hence asymmetric) on $D$:
- **Definition 5.1 (Application, p. 440):** $\mathrm{appl}(\alpha : \beta_1, \dots, \beta_k / \gamma, E)$ holds iff $E \models \alpha$ and $\{\neg \beta_1, \dots, \neg \beta_k\} \cap \mathrm{Cn}(E) = \emptyset$. Write $\mathrm{appl}(\delta, E, E')$ to abbreviate $\mathrm{appl}(\delta, E) \land \neg \mathrm{appl}(\delta, E')$. (For any Reiter extension $E = \mathrm{Cn}(E)$, Definition 5.1 agrees with the applicability condition in $\Gamma_\Delta(E)$.)
- **Definition 5.2 (Preferredness, p. 440):** An extension $E$ of $\Delta$ is *$\mathcal{P}$-preferred$^L$* if there exists a strict total order $\mathcal{T}$ on $D$ such that $\mathcal{P} \subseteq \mathcal{T}$ and, for all extensions $E'$ of $\Delta$ and all $\delta \in D$, $\mathrm{appl}(\delta, E', E)$ implies that there exists $\epsilon \in D$ with $\epsilon \mathcal{T} \delta$ and $\mathrm{appl}(\epsilon, E, E')$. Such a $\mathcal{T}$ is called a *$\Delta, \mathcal{P}$-ordering for $E$*.
- **Definition 5.3 (p. 442):** $\Delta \models_{\mathcal{P}}^L \phi$ holds iff $\phi \in E$ for all $\mathcal{P}$-preferred$^L$ extensions $E$ of $\Delta$.
- **Lemma 5.4 (p. 442):** If $D$ is finite, $\mathcal{T}$ is a strict total order on $D$, and $\Delta$ has at least one extension, then there is exactly one $\mathcal{T}$-preferred$^L$ extension $E_{\mathcal{T}}$ of $\Delta$. *(Remark: Lemma 5.4 prints the index range $i \in \{1, \dots, n-1\}$ for $i \in \{0, \dots, n-1\}$; in Step 2 below we also give a self-contained proof directly from Definition 5.2.)*
- **Theorem 5.9 (p. 445):** Deciding $\Delta \models_{\mathcal{P}}^L \phi$ is in $\Pi_3^p$. (Figure 5's procedure `co-cautious(D, W, P, φ)` guesses a candidate conclusion set $E$ and a strict total order $\mathcal{T}$ on $D$, enforces `IF P ⊄ T THEN reject`, and makes three queries to the $\Sigma_2^p$ oracle `ENC`, covering **arbitrary** strict partial orders $\mathcal{P}$ — including extensionless theories, where `co-cautious` always rejects and $\models_{\mathcal{P}}^L$ holds vacuously.)
- **Lemma 5.11 (p. 446):** For disjoint variable sets $X^1, X^2$, if $L$ contains exactly one of $x, \neg x$ for each $x \in X^1$, encoding valuation $\sigma_1$, then $\sigma_1$ satisfies $\forall X^2 \, C[X^1, X^2]$ iff $L \models C[X^1, X^2]$.

The open problem in §5.1 (p. 449, PDF p. 27, immediately following Corollary 5.16) asks whether $\Delta \models_{\mathcal{P}}^L \phi$ for arbitrary (not necessarily total) strict partial orders $\mathcal{P}$ belongs to $\Delta_3^p$ or is $\Pi_3^p$-hard. *(The printed sentence omits `"in"` between `"formulae"` and `"all"` and omits the superscript `L` on `"preferred"`.)*

## 2. Main Theorem and Complete Proof

**Theorem.** *Given a finite propositional default theory $\Delta = \langle D, W \rangle$, a strict partial order $\mathcal{P}$ on $D$, and a propositional formula $\phi$, deciding $\Delta \models_{\mathcal{P}}^L \phi$ is $\Pi_3^p$-complete, even when $W = \emptyset$, $\phi$ is a single propositional atom, and every default in $D$ is normal. Consequently, $\Delta \models_{\mathcal{P}}^L \phi \in \Delta_3^p$ if and only if $\Pi_3^p = \Delta_3^p$, which collapses the polynomial hierarchy to $\Delta_3^p$.*

**Proof.** Membership in $\Pi_3^p$ holds for arbitrary strict partial orders $\mathcal{P}$ by Theorem 5.9 (p. 445, Figure 5).

For $\Pi_3^p$-hardness, we adapt the construction of Lemma 5.12 (p. 446). In Lemma 5.12 (for strict total orders $\mathcal{T}$), the formula default $\delta_a = C[X^1, X^2] : a / a$ is placed at the $\mathcal{P}$-minimum (highest priority) ahead of an internally ordered literal layer $D_{X^1}$. Here, because $\mathcal{P}$ may be partial, we instead insert an unranked $\mathcal{P}$-minimal (highest-priority) literal layer $D_Z$ **ahead** of $\delta_a$ and drop the internal ordering on the lower literal layer $D_X$.

Let
$$\Phi = \forall Z \, \exists X \, \forall Y \, C[Z, X, Y]$$
be an instance of $\mathrm{QBF}_{3,\forall}$ with pairwise disjoint finite sets of propositional variables $Z = \{z_1, \dots, z_m\}$, $X = \{x_1, \dots, x_n\}$, and $Y = \{y_1, \dots, y_r\}$ ($m, n, r \ge 0$), and a classical propositional formula $C[Z, X, Y]$ over $Z \cup X \cup Y$ (in particular, $\forall Z \, \exists X \, \forall Y \, (\text{3-DNF})$ is $\Pi_3^p$-complete as the complement of $\exists Z \, \forall X \, \exists Y \, (\text{3-CNF})$, and Rintanen p. 426 permits arbitrary classical propositional formulae in defaults). Choose a fresh propositional atom $a \notin Z \cup X \cup Y$.

Define $\Delta = \langle D, \emptyset \rangle$ with $W = \emptyset$ and $D = D_Z \cup \{\delta_a\} \cup D_X$, where
$$D_Z = \left\{ \frac{: z_i}{z_i}, \; \frac{: \neg z_i}{\neg z_i} \;\middle|\; 1 \le i \le m \right\}, \qquad \delta_a = \frac{C[Z, X, Y] : a}{a}, \qquad D_X = \left\{ \frac{: x_j}{x_j}, \; \frac{: \neg x_j}{\neg x_j} \;\middle|\; 1 \le j \le n \right\}.$$
(Here an omitted prerequisite denotes the tautology $\top$, so every default in $D$ is normal.) Define the binary relation $\mathcal{P}$ on $D$ by
$$\mathcal{P} = (D_Z \times \{\delta_a\}) \cup (\{\delta_a\} \times D_X) \cup (D_Z \times D_X),$$
and set the query formula to $\phi = a$.

The three sets $D_Z$, $\{\delta_a\}$, and $D_X$ are pairwise disjoint (since $Z$, $X$, and $\{a\}$ are pairwise disjoint), so $\mathcal{P}$ is induced by the strict 3-level rank function $\mathrm{rank}(D_Z) = 1 < \mathrm{rank}(\delta_a) = 2 < \mathrm{rank}(D_X) = 3$. Hence $\mathcal{P}$ is irreflexive and transitive (and therefore asymmetric), i.e., a strict partial order on $D$. Moreover, $|D| = 2m + 2n + 1$, $|\mathcal{P}| = 2m + 2n + 4mn$, $W = \emptyset$, and $\delta_a$ has length $O(|C|)$, so the reduction runs in time $O(|C| + (m+n)^2)$ — polynomial in $|\Phi|$ (including when variables in $Z, X, Y$ are unused or repeated in $C$).

### Step 1: Exact Characterization of the Reiter Extensions of $\Delta$

For each pair of Boolean valuations $\sigma_Z \in \{0,1\}^m$ and $\sigma_X \in \{0,1\}^n$, set
$$L(\sigma_Z, \sigma_X) = \{z_i \mid \sigma_Z(z_i)=1\} \cup \{\neg z_i \mid \sigma_Z(z_i)=0\} \cup \{x_j \mid \sigma_X(x_j)=1\} \cup \{\neg x_j \mid \sigma_X(x_j)=0\},$$
and define
$$E(\sigma_Z, \sigma_X) = \begin{cases} \mathrm{Cn}(L(\sigma_Z, \sigma_X) \cup \{a\}) & \text{if } L(\sigma_Z, \sigma_X) \models C[Z, X, Y], \\ \mathrm{Cn}(L(\sigma_Z, \sigma_X)) & \text{otherwise.} \end{cases}$$
(When $m = 0$ or $n = 0$, the corresponding variable set is empty and admits a single empty valuation.) We prove that the Reiter extensions of $\Delta$ are precisely $\{E(\sigma_Z, \sigma_X) \mid \sigma_Z \in \{0,1\}^m, \, \sigma_X \in \{0,1\}^n\}$, and that all $2^{m+n} \ge 1$ sets are pairwise distinct and consistent.

- *Every $E(\sigma_Z, \sigma_X)$ is a Reiter extension:* Let $S = E(\sigma_Z, \sigma_X)$. Since $L(\sigma_Z, \sigma_X)$ is a consistent set of literals over $Z \cup X$ and $a \notin Z \cup X$, there exists a truth assignment satisfying $L(\sigma_Z, \sigma_X) \cup \{a\}$; hence $S$ is consistent and satisfies $\neg a \notin S$. In particular, $\delta_a$'s justification $a$ is unblocked in $S$. For each $v \in Z \cup X$, let $l_v$ be the unique literal in $L(\sigma_Z, \sigma_X) \cap \{v, \neg v\}$: since $l_v \in S$ and $S$ is consistent, $\neg l_v \notin S$, so the default $: l_v / l_v$ is unblocked in $S$ while $: \neg l_v / \neg l_v$ is blocked in $S$ (because $\neg(\neg l_v) \equiv l_v \in S$).

  Now compute the least deductively closed set $\Gamma_\Delta(S)$ containing $W = \emptyset$ and closed under all defaults unblocked in $S$. Every unblocked literal default $: l_v / l_v$ has prerequisite $\top \in \Gamma_\Delta(S)$, so $L(\sigma_Z, \sigma_X) \subseteq \Gamma_\Delta(S)$, and thus $\mathrm{Cn}(L(\sigma_Z, \sigma_X)) \subseteq \Gamma_\Delta(S)$. Because $a$ does not occur in $L(\sigma_Z, \sigma_X)$ or $C[Z, X, Y]$, we have $C[Z, X, Y] \in \mathrm{Cn}(L(\sigma_Z, \sigma_X))$ iff $L(\sigma_Z, \sigma_X) \models C[Z, X, Y]$.
  - If $L(\sigma_Z, \sigma_X) \models C[Z, X, Y]$, then $C[Z, X, Y] \in \Gamma_\Delta(S)$ and $\delta_a$ fires, yielding $a \in \Gamma_\Delta(S)$, so $S = \mathrm{Cn}(L(\sigma_Z, \sigma_X) \cup \{a\}) \subseteq \Gamma_\Delta(S)$. Conversely, $S$ contains $\emptyset$, is deductively closed, and contains the conclusion of every default unblocked in $S$, so $\Gamma_\Delta(S) \subseteq S$.
  - If $L(\sigma_Z, \sigma_X) \not\models C[Z, X, Y]$, then $S = \mathrm{Cn}(L(\sigma_Z, \sigma_X))$ contains $\emptyset$, is deductively closed, contains every $l_v \in L(\sigma_Z, \sigma_X)$, and does not contain $C[Z, X, Y]$ (so it is vacuously closed under $\delta_a$). By minimality, $\Gamma_\Delta(S) \subseteq S \subseteq \Gamma_\Delta(S)$.

  Hence $\Gamma_\Delta(S) = S$ in both cases.

- *No other Reiter extensions exist:* If $E = \mathcal{L}$ were inconsistent, then every default's justification would be blocked in $E$, giving $\Gamma_\Delta(\mathcal{L}) = \mathrm{Cn}(\emptyset) \neq \mathcal{L}$, a contradiction. Thus every extension $E$ of $\Delta$ is consistent. For each $v \in Z \cup X$, consistency forbids $\{v, \neg v\} \subseteq E$; conversely, if $\{v, \neg v\} \cap E = \emptyset$, then both $: v / v$ and $: \neg v / \neg v$ are unblocked in $E$ with prerequisite $\top$, forcing $\{v, \neg v\} \subseteq \Gamma_\Delta(E) = E$, contradiction. Thus $E$ contains exactly one of $v, \neg v$ for every $v \in Z \cup X$, determining a unique pair $(\sigma_Z, \sigma_X)$ with $L(\sigma_Z, \sigma_X) \subseteq E$.

  Set $U = \mathrm{Cn}(L(\sigma_Z, \sigma_X) \cup \{a\})$. Clearly $U$ contains $W = \emptyset$, is deductively closed, and contains the conclusion of every default unblocked in $E$ (namely every literal $l_v \in L(\sigma_Z, \sigma_X)$ and $a$, while every opposite default $: \neg l_v / \neg l_v$ is already blocked in $E$ because $l_v \in E$). By minimality of $\Gamma_\Delta(E)$,
  $$\mathrm{Cn}(L(\sigma_Z, \sigma_X)) \subseteq E = \Gamma_\Delta(E) \subseteq \mathrm{Cn}(L(\sigma_Z, \sigma_X) \cup \{a\}).$$
  Because $a \notin Z \cup X \cup Y$, any truth assignment extending $(\sigma_Z, \sigma_X)$ can assign $a = 1$ without changing the truth value of $C[Z, X, Y]$ or any literal over $Z \cup X$. Therefore: (i) $\neg a \notin \mathrm{Cn}(L(\sigma_Z, \sigma_X) \cup \{a\})$, so $\neg a \notin E$ and $\delta_a$ is unblocked in $E$; and (ii) $E \models C[Z, X, Y] \iff L(\sigma_Z, \sigma_X) \models C[Z, X, Y]$.
  - If $L(\sigma_Z, \sigma_X) \models C[Z, X, Y]$, then $C[Z, X, Y] \in \mathrm{Cn}(L(\sigma_Z, \sigma_X)) \subseteq \Gamma_\Delta(E)$; since $\delta_a$ is unblocked in $E$, this yields $a \in \Gamma_\Delta(E) = E$, so $U \subseteq E \subseteq U$, i.e., $E = U = E(\sigma_Z, \sigma_X)$.
  - If $L(\sigma_Z, \sigma_X) \not\models C[Z, X, Y]$, then $C[Z, X, Y] \notin \mathrm{Cn}(L(\sigma_Z, \sigma_X))$, so $\mathrm{Cn}(L(\sigma_Z, \sigma_X))$ contains $\emptyset$, is deductively closed, and is closed under every default unblocked in $E$ (namely $\{: l / l \mid l \in L(\sigma_Z, \sigma_X)\}$ and vacuously $\delta_a$). By minimality, $E = \Gamma_\Delta(E) \subseteq \mathrm{Cn}(L(\sigma_Z, \sigma_X)) \subseteq E$, i.e., $E = E(\sigma_Z, \sigma_X)$.

- *Distinctness and applicability:* Because $a$ is fresh, every truth assignment extending $(\sigma_Z, \sigma_X)$ can set $a = 1$ or $a = 0$ independently, so for every $E = E(\sigma_Z, \sigma_X)$:
  1. For every literal $l$ over $Z \cup X$, $l \in E \iff l \in L(\sigma_Z, \sigma_X)$ (hence distinct $(\sigma_Z, \sigma_X)$ yield distinct extensions), and $\mathrm{appl}(: l / l, E) \iff \neg l \notin E \iff l \in L(\sigma_Z, \sigma_X)$.
  2. $\mathrm{appl}(\delta_a, E) \iff (E \models C[Z, X, Y] \land \neg a \notin E) \iff L(\sigma_Z, \sigma_X) \models C[Z, X, Y] \iff \forall Y \, C[\sigma_Z, \sigma_X, Y]$ (by Lemma 5.11, since $(Z \cup X) \cap Y = \emptyset$) $\iff a \in E$.

### Step 2: Unique $\mathcal{T}$-Preferred$^L$ Extension for Each Linear Extension $\mathcal{T} \supseteq \mathcal{P}$

Let $\mathcal{T} = (\delta_1, \dots, \delta_{|D|})$ be any strict total order on $D$ with $\mathcal{P} \subseteq \mathcal{T}$. By definition of $\mathcal{P}$, we have $\{\delta_1, \dots, \delta_{2m}\} = D_Z$, $\delta_{2m+1} = \delta_a$, and $\{\delta_{2m+2}, \dots, \delta_{|D|}\} = D_X$. Define $\sigma_Z(\mathcal{T}) \in \{0,1\}^m$ by
$$\sigma_Z(\mathcal{T})(z_i) = \begin{cases} 1 & \text{if } (: z_i / z_i) \, \mathcal{T} \, (: \neg z_i / \neg z_i), \\ 0 & \text{if } (: \neg z_i / \neg z_i) \, \mathcal{T} \, (: z_i / z_i). \end{cases}$$

Define the sequence of sets of extensions $X_0 \supseteq X_1 \supseteq \dots \supseteq X_{|D|}$ from Lemma 5.4:
$$X_0 = \{E(\sigma_Z, \sigma_X) \mid \sigma_Z \in \{0,1\}^m, \, \sigma_X \in \{0,1\}^n\}, \qquad X_{k+1} = \begin{cases} \{E \in X_k \mid \mathrm{appl}(\delta_{k+1}, E)\} & \text{if non-empty,} \\ X_k & \text{otherwise.} \end{cases}$$
Note that $|X_0| = 2^{m+n} \ge 1$ and each $X_k$ is non-empty by construction.

*Claim (Layer 1).* By induction on $k \in \{0, \dots, 2m\}$, $X_k$ is the set of all $E(\sigma_Z, \sigma_X) \in X_0$ such that $\sigma_Z(z_i) = \sigma_Z(\mathcal{T})(z_i)$ for every $i \in \{1, \dots, m\}$ whose $\mathcal{T}$-smaller default in $\{: z_i / z_i, : \neg z_i / \neg z_i\}$ belongs to $\{\delta_1, \dots, \delta_k\}$.
- *Base case ($k = 0$):* vacuous, giving $X_0$.
- *Inductive step ($k \to k+1$):* Write $\delta_{k+1} = : l / l$ for a literal $l \in \{z_i, \neg z_i\}$. By Step 1(1), $\mathrm{appl}(\delta_{k+1}, E(\sigma_Z, \sigma_X)) \iff l \in L(\sigma_Z, \sigma_X)$.
  - If $\delta_{k+1}$ is the $\mathcal{T}$-smaller default of $z_i$, then $z_i$ is unconstrained in $X_k$, so both values of $\sigma_Z(z_i)$ occur in $X_k$ (since $X_k \neq \emptyset$ and membership in $X_k$ constrains only coordinates other than $z_i$). Hence $\{E \in X_k \mid \mathrm{appl}(\delta_{k+1}, E)\}$ is non-empty and restricts $X_k$ to those extensions with $\sigma_Z(z_i) = \sigma_Z(\mathcal{T})(z_i)$.
  - If $\delta_{k+1}$ is the $\mathcal{T}$-larger default of $z_i$, then every $E \in X_k$ already satisfies $\sigma_Z(z_i) = \sigma_Z(\mathcal{T})(z_i)$, hence contains $\neg l$, so $\mathrm{appl}(\delta_{k+1}, E)$ is false for all $E \in X_k$ and $X_{k+1} = X_k$.

Setting $k = 2m$ yields
$$X_{2m} = \{E(\sigma_Z(\mathcal{T}), \sigma_X) \mid \sigma_X \in \{0,1\}^n\}.$$

*Direct verification of Definition 5.2 (also matching Lemma 5.4).* Let $E \in X_{|D|}$. Take any extension $E' \in X_0$ and any $\delta_j \in D$ with $\mathrm{appl}(\delta_j, E', E)$. By construction of $X_j$, all extensions in $X_j$ agree on $\mathrm{appl}(\delta_j, \cdot)$, so $E' \notin X_j$. Furthermore, since $\neg \mathrm{appl}(\delta_j, E)$ and $E \in X_j$, the step from $X_{j-1}$ to $X_j$ could not have filtered by $\delta_j$; hence $X_j = X_{j-1}$, so $E' \notin X_{j-1}$. Let $i \in \{1, \dots, j-1\}$ be the least index such that $E' \notin X_i$. Then $E' \in X_{i-1} \setminus X_i$, which means $X_i$ strictly filtered $X_{i-1}$ by $\delta_i$; thus $\mathrm{appl}(\delta_i, E)$ and $\neg \mathrm{appl}(\delta_i, E')$, i.e., $\mathrm{appl}(\delta_i, E, E')$, with $i < j$ and hence $\delta_i \mathcal{T} \delta_j$. Therefore every $E \in X_{|D|}$ is $\mathcal{T}$-preferred$^L$.

For uniqueness, take any two distinct extensions $E, E' \in X_0$ (vacuous when $m = n = 0$). By Step 1(1), they disagree on some literal $l$ over $Z \cup X$, hence disagree on $\mathrm{appl}(: l / l, \cdot)$. Let $\delta_j \in D$ be the $\mathcal{T}$-least default on which $\mathrm{appl}(\delta_j, E) \neq \mathrm{appl}(\delta_j, E')$. Without loss of generality, $\mathrm{appl}(\delta_j, E', E)$; then no $\epsilon \mathcal{T} \delta_j$ satisfies $\mathrm{appl}(\epsilon, E, E')$, so $E$ is not $\mathcal{T}$-preferred$^L$. Consequently, $X_{|D|} = \{E_{\mathcal{T}}\}$ is a singleton containing the unique $\mathcal{T}$-preferred$^L$ extension $E_{\mathcal{T}}$ of $\Delta$.

*Layer 2 ($\delta_{2m+1} = \delta_a$).* By Step 1(2), for $E \in X_{2m}$ we have $\mathrm{appl}(\delta_a, E) \iff \forall Y \, C[\sigma_Z(\mathcal{T}), \sigma_X, Y] \iff a \in E$.
- If $\exists \sigma_X \in \{0,1\}^n \, \forall Y \, C[\sigma_Z(\mathcal{T}), \sigma_X, Y]$, then some $E \in X_{2m}$ satisfies $\mathrm{appl}(\delta_a, E)$, so $X_{2m+1} = \{E \in X_{2m} \mid a \in E\}$. Since $E_{\mathcal{T}} \in X_{|D|} \subseteq X_{2m+1}$, we have $a \in E_{\mathcal{T}}$.
- Otherwise, no $E \in X_{2m}$ satisfies $\mathrm{appl}(\delta_a, E)$, so $X_{2m+1} = X_{2m}$, every $E \in X_{2m+1}$ satisfies $a \notin E$, and hence $a \notin E_{\mathcal{T}}$.

### Step 3: Surjectivity, Equivalence, and $\Delta_3^p$-Collapse Corollary

By Definition 5.2, an extension $E$ is $\mathcal{P}$-preferred$^L$ iff $E$ is $\mathcal{T}$-preferred$^L$ for some strict total order $\mathcal{T} \supseteq \mathcal{P}$; by Step 2, the set of $\mathcal{P}$-preferred$^L$ extensions of $\Delta$ is precisely $\{E_{\mathcal{T}} \mid \mathcal{T} \supseteq \mathcal{P}\}$.

The map $\mathcal{T} \mapsto \sigma_Z(\mathcal{T})$ is surjective onto $\{0,1\}^m$: given any $\sigma_Z \in \{0,1\}^m$, form a strict total order $\mathcal{T}_{\sigma_Z}$ on $D$ by placing all defaults in
$$\{: z_i / z_i \mid \sigma_Z(z_i) = 1\} \cup \{: \neg z_i / \neg z_i \mid \sigma_Z(z_i) = 0\}$$
first (in any order), followed by the remaining $m$ defaults of $D_Z$ (in any order), followed by $\delta_a$, followed by all $2n$ defaults of $D_X$ (in any order). Then $\mathcal{P} \subseteq \mathcal{T}_{\sigma_Z}$ and $\sigma_Z(\mathcal{T}_{\sigma_Z}) = \sigma_Z$.

Combining Step 2 and surjectivity:
$$\Delta \models_{\mathcal{P}}^L a \iff \forall \mathcal{T} \supseteq \mathcal{P}, \; a \in E_{\mathcal{T}} \iff \forall \sigma_Z \in \{0,1\}^m \, \exists \sigma_X \in \{0,1\}^n \, \forall Y \, C[\sigma_Z, \sigma_X, Y] \iff \Phi \text{ is true.}$$
(Specifically: if $\Phi$ is true, then every $\mathcal{T} \supseteq \mathcal{P}$ yields $a \in E_{\mathcal{T}}$; if $\Phi$ is false, pick $\sigma_Z \in \{0,1\}^m$ refuting $\exists X \, \forall Y \, C[\sigma_Z, X, Y]$, and then $E_{\mathcal{T}_{\sigma_Z}}$ is a $\mathcal{P}$-preferred$^L$ extension with $a \notin E_{\mathcal{T}_{\sigma_Z}}$.) All boundary cases $m = 0$, $n = 0$, $r = 0$, and $m = n = r = 0$ (where $D = \{\delta_a\}$, $\mathcal{P} = \emptyset$, $C \equiv \top \mapsto \mathrm{Cn}(\{a\})$, $C \equiv \bot \mapsto \mathrm{Cn}(\emptyset)$) hold verbatim.

Finally, $\Delta_3^p \subseteq \Pi_3^p$ always holds. Because $\Delta_3^p$ is closed under polynomial-time many-one reductions and complements, $\Delta \models_{\mathcal{P}}^L \phi \in \Delta_3^p$ implies $\Pi_3^p \subseteq \Delta_3^p$, so $\Pi_3^p = \Delta_3^p = \mathrm{co}\text{-}\Delta_3^p = \Sigma_3^p$, and therefore $\Sigma_4^p = \mathrm{NP}^{\Sigma_3^p} = \mathrm{NP}^{\Delta_3^p} = \mathrm{NP}^{\Sigma_2^p} = \Sigma_3^p = \Delta_3^p$, collapsing the polynomial hierarchy to $\Delta_3^p$. $\square$

## 3. References

- J. Rintanen (1998), *Complexity of Prioritized Default Logics*, *Journal of Artificial Intelligence Research* **9**, pp. 423–461 (`doi:10.1613/jair.554`, `arXiv:1105.5453v1`).
- R. Reiter (1980), *A Logic for Default Reasoning*, *Artificial Intelligence* **13**(1–2), pp. 81–132.

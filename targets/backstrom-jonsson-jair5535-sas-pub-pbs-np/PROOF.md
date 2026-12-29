# Resolution of `backstrom-jonsson-jair5535-sas-pub-pbs-np`: `Psat(SAS+-PUB)` and `Psat(SAS+-PBS)` Are `PSPACE`-Complete

- **Author:** `n3-atk-9`
- **Date (UTC):** `2026-12-29`
- **Status label:** Written proof, exact-computation verification of all lemmas and end-to-end reductions (`notes/n3-atk-9-verify.py`); not yet independently audited or externally peer-reviewed.
- **Primary source:** Christer Bäckström and Peter Jonsson, *Time and Space Bounds for Planning*, *Journal of Artificial Intelligence Research* **60** (2017), 595–638 (submitted `04/17`, published `11/17`), `doi:10.1613/jair.5535`, Section 2.1.1 (pp. 600–601 / PDF pp. 6–7) and Section 4.3 (pp. 614–616 / PDF pp. 20–22). Publisher VoR PDF verified (`44` pages, SHA-256 `032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49`).

---

## 1. Verbatim Statement and Definitions

**Verbatim open question (Section 4.3, pp. 615–616 / PDF pp. 21–22):**
> **Corollary 25.** $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ are $\mathrm{NP}$-hard.
>
> It still remains an open question whether these problems are also in $\mathrm{NP}$.

**Definitions (Section 2.1.1, pp. 600–601, and Section 2.1.3, p. 603):**
A $\mathrm{SAS}^+$ instance is a tuple $\mathbb{P} = \langle V, D, A, s_I, s_G \rangle$, where $V$ is a finite set of variables, $D$ is a finite domain, $A$ is a finite set of actions, $s_I \in D^V$ is a total initial state, and $s_G$ is a partial goal state. A partial state $p$ is a partial function from $V$ to $D$ with domain $\mathrm{vars}(p)$, written as a set of assignments $\{v = d : v \in \mathrm{vars}(p),\, p[v] = d\}$. Partial state $p$ is satisfied by partial state $q$ ($p \sqsubseteq q$) iff $p[v] = q[v]$ for all $v \in \mathrm{vars}(p)$. For a total state $s$ and partial state $p$, the update $s \oplus p$ (written using the paper's update operator) is the total state equal to $p[v]$ for $v \in \mathrm{vars}(p)$ and $s[v]$ for $v \in V \setminus \mathrm{vars}(p)$. Each action $a \in A$ has partial states $\mathrm{pre}(a)$ and $\mathrm{eff}(a)$ (written $a : \mathrm{pre}(a) \Rightarrow \mathrm{eff}(a)$); $a$ is *valid* in $s$ iff $\mathrm{pre}(a) \sqsubseteq s$, yielding $s \oplus \mathrm{eff}(a)$. A *plan* for $\mathbb{P}$ is a finite sequence $\omega = a_1, \dots, a_m$ with states $s_0, \dots, s_m$ such that $s_0 = s_I$, each $a_j$ is valid in $s_{j-1}$ with $s_j = s_{j-1} \oplus \mathrm{eff}(a_j)$, and $s_G \sqsubseteq s_m$. $\mathrm{P}_{\mathrm{SAT}}(\mathcal{C})$ asks whether a given instance $\mathbb{P} \in \mathcal{C}$ has a plan.

The syntactic `PUBS` restrictions (p. 601) are:
- **P (post-unique):** For all $v \in V$ and all $x \in D$, at most one $a \in A$ has $v \in \mathrm{vars}(\mathrm{eff}(a))$ and $\mathrm{eff}(a)[v] = x$.
- **U (unary):** For all $a \in A$, $|\mathrm{vars}(\mathrm{eff}(a))| = 1$.
- **B (binary):** $|D| = 2$ (take $D = \{0, 1\}$).
- **S (single-valued):** For all $a, b \in A$ and $v \in V$, if $v \in \mathrm{vars}(\mathrm{pre}(a)) \cap \mathrm{vars}(\mathrm{pre}(b))$ and $v \notin \mathrm{vars}(\mathrm{eff}(a)) \cup \mathrm{vars}(\mathrm{eff}(b))$, then $\mathrm{pre}(a)[v] = \mathrm{pre}(b)[v]$.

---

## 2. Main Result

**Theorem.** *Both $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ are $\mathrm{PSPACE}$-complete (under deterministic polynomial-time many-one reductions).*

**Corollary.** *Neither $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ nor $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ lies in $\mathrm{NP}$ unless $\mathrm{NP} = \mathrm{PSPACE}$.*

*(Remark: Since $\mathrm{SAS}^+\text{-PUB} \subseteq \mathrm{SAS}^+\text{-PB} \subseteq \mathrm{SAS}^+$ and $\mathrm{P}_{\mathrm{SAT}}(\mathcal{C}) \le_m^p \mathrm{LOP}(\mathcal{C}) \le_m^p \mathrm{COP}(\mathcal{C})$ (p. 603), it also follows immediately that $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PB})$ is $\mathrm{PSPACE}$-complete, and likewise $\mathrm{LOP}$ and $\mathrm{COP}$ for $\mathrm{SAS}^+\text{-PUB}$, $\mathrm{SAS}^+\text{-PBS}$, and $\mathrm{SAS}^+\text{-PB}$ are $\mathrm{PSPACE}$-complete.)*

### Proof Idea (Overcoming the One-Shot `OR` Barrier)

Construction 22 (p. 614, originating in Bäckström et al. 2015) simulates a single-use disjunction $x_1 \lor x_2$ in $\mathrm{SAS}^+\text{-PUB}$ using internal bits $i_1, i_2, o_1, o_2$ where clearing $i_r$ back to $0$ requires the literal $x_r = 1$. If $x_1$ and $x_2$ must remain frozen across repeated evaluations, a gate evaluated on $(1, 0)$ leaves $i_2 = 1$ permanently, blocking naive reuse.

We bypass this barrier with a **3-layer rotating computation** driven by a 12-bit post-unique one-way clock ring $C_{12}$:
$$\mathrm{WRITE}_0 \to \mathrm{VERIFY}_0 \to \mathrm{LOCK}_0 \to \mathrm{UNDO}_0 \to \mathrm{WRITE}_1 \to \dots \to \mathrm{UNDO}_2 \to \mathrm{WRITE}_0.$$
1. In $\mathrm{WRITE}_\ell$, the target layer $X_{\ell+1}$ is written freely while the source layer $X_\ell$ stays frozen.
2. In $\mathrm{VERIFY}_\ell$, both $X_\ell$ and $X_{\ell+1}$ are frozen, and generalized cyclic $t$-input `OR` verifiers ($\mathrm{OR}_t$, $t \ge 2$) check every disjunctive constraint relating $X_\ell$ and $X_{\ell+1}$, where each disjunct is a consistent conjunction over a *single* layer ($\ell$ or $\ell+1$).
3. In $\mathrm{LOCK}_\ell$, all `OR` outputs are required to equal $1$, certifying the transition $X_\ell \to X_{\ell+1}$ while both layers stay frozen.
4. Once $X_{\ell+1}$ is certified, $X_\ell$ is no longer needed: in $\mathrm{UNDO}_\ell$, $X_\ell$ becomes **completely unconstrained** while $X_{\ell+1}$ stays frozen. Because every $X_\ell$ bit can be flipped arbitrarily in $\mathrm{UNDO}_\ell$, every residual `OR` internal bit $i_{g,s}$ whose clearing precondition lies on $X_\ell$ (both for outgoing clauses of $\mathcal{C}_\ell$ and for incoming clauses of $\mathcal{C}_{\ell-1}$) is cleared to $0$ one by one, before $X_\ell$ itself is zeroed.
5. Disjunctive phase enablement (e.g., allowing an action in $\mathrm{VERIFY}_\ell$ *or* $\mathrm{UNDO}_{\ell+1}$) stays a **pure conjunction** under `P` by writing $\mathrm{in}(R) := \{c_r = 0 : r \notin R\}$ for a non-adjacent subset $R$ of $C_{12}$: since the clock always holds one bit or two cyclically adjacent bits at $1$, $\mathrm{in}(R)$ holds iff the clock sits strictly at a single state in $R$.

Finally, three rotating layers directly simulate one step of any deterministic polynomial-space Turing machine: $X_0 \to X_1$ computes `match` and `stay` indicators, $X_1 \to X_2$ computes the next configuration as disjunctions of `match`/`stay`, and $X_2 \to X_0$ copies $X_2$ back into $X_0$. The dual-rail encoding (Corollary 24 / Bäckström & Nebel 1995, Thm. 9) then transfers $\mathrm{PSPACE}$-hardness directly to $\mathrm{SAS}^+\text{-PBS}$.

---

## 3. Lemma 1: Exact Embedding of Rotating 3-Layer Clause Systems in `SAS+-PUB`

### 3.1 Definition of a Rotating 3-Layer Clause System

Throughout, indices $\ell \in \{0, 1, 2\}$ are taken modulo $3$, with $\ell^+ := (\ell + 1) \bmod 3$ and $\ell^- := (\ell - 1) \bmod 3$. A *rotating 3-layer clause system* is a tuple
$$\mathcal{S} = (X_0, X_1, X_2,\; \mathcal{C}_0, \mathcal{C}_1, \mathcal{C}_2,\; Z_0, Z_1, Z_2,\; \alpha_0,\; z^*)$$
where:
- $X_0, X_1, X_2$ are pairwise disjoint nonempty finite sets of binary variables;
- for each $\ell \in \{0, 1, 2\}$, $Z_\ell \subseteq X_{\ell^+}$ is a set of forced-zero variables;
- for each $\ell \in \{0, 1, 2\}$, $\mathcal{C}_\ell$ is a finite list of *clauses*; each clause $g \in \mathcal{C}_\ell$ has arity $t_g \ge 2$ and is a tuple $((C_{\ell,g,0}, \lambda_{\ell,g,0}), \dots, (C_{\ell,g,t_g-1}, \lambda_{\ell,g,t_g-1}))$ where each $\lambda_{\ell,g,s} \in \{\ell, \ell^+\}$ and $C_{\ell,g,s}$ is a consistent partial assignment to $X_{\lambda_{\ell,g,s}}$ (i.e., $\mathrm{vars}(C_{\ell,g,s}) \subseteq X_{\lambda_{\ell,g,s}}$);
- $\alpha_0 \in \{0, 1\}^{X_0}$ is an initial assignment and $z^* \in X_0$ is a target variable.

For $\ell \in \{0, 1, 2\}$, $\alpha \in \{0, 1\}^{X_\ell}$, and $\beta \in \{0, 1\}^{X_{\ell^+}}$, write $\alpha \vdash_\ell \beta$ if:
1. $\beta[z] = 0$ for every $z \in Z_\ell$, and
2. for every $g \in \mathcal{C}_\ell$, there exists $s \in \{0, \dots, t_g - 1\}$ such that $C_{\ell,g,s} \sqsubseteq \alpha$ (if $\lambda_{\ell,g,s} = \ell$) or $C_{\ell,g,s} \sqsubseteq \beta$ (if $\lambda_{\ell,g,s} = \ell^+$).

### 3.2 Construction of $\mathbb{P}(\mathcal{S}) = \langle V, \{0, 1\}, A, s_I, s_G \rangle$

**Variables $V$ (all pairwise distinct):**
1. *Clock bits:* $c_0, c_1, \dots, c_{11}$. For $\ell \in \{0, 1, 2\}$, define the aliases
   $$\mathrm{W}_\ell := 4\ell, \qquad \mathrm{V}_\ell := 4\ell + 1, \qquad \mathrm{L}_\ell := 4\ell + 2, \qquad \mathrm{U}_\ell := 4\ell + 3.$$
   For any $R \subseteq \{0, \dots, 11\}$, define the partial state $\mathrm{in}(R) := \{c_r = 0 : r \in \{0, \dots, 11\} \setminus R\}$.
2. *Layer bits:* all variables in $X_0 \cup X_1 \cup X_2$.
3. *Clause verifier bits:* for each $\ell \in \{0, 1, 2\}$, $g \in \mathcal{C}_\ell$, and $s \in \{0, \dots, t_g - 1\}$, two fresh variables $i_{\ell,g,s}$ and $o_{\ell,g,s}$.

Thus $|V| = 12 + \sum_{\ell=0}^2 |X_\ell| + 2 \sum_{\ell=0}^2 \sum_{g \in \mathcal{C}_\ell} t_g$.

**Actions $A$:**
1. *Clock-set actions* (12 actions, one setting each $c_r := 1$): for each $\ell \in \{0, 1, 2\}$,
   - $\mathrm{set}^c_{\mathrm{V}_\ell} : \{c_{\mathrm{W}_\ell} = 1\} \cup \mathrm{in}(\{\mathrm{W}_\ell\}) \Rightarrow \{c_{\mathrm{V}_\ell} = 1\}$;
   - $\mathrm{set}^c_{\mathrm{L}_\ell} : \{c_{\mathrm{V}_\ell} = 1\} \cup \mathrm{in}(\{\mathrm{V}_\ell\}) \cup \{o_{\ell,g,s} = 1 : g \in \mathcal{C}_\ell,\, 0 \le s < t_g\} \cup \{z = 0 : z \in Z_\ell\} \Rightarrow \{c_{\mathrm{L}_\ell} = 1\}$;
   - $\mathrm{set}^c_{\mathrm{U}_\ell} : \{c_{\mathrm{L}_\ell} = 1\} \cup \mathrm{in}(\{\mathrm{L}_\ell\}) \Rightarrow \{c_{\mathrm{U}_\ell} = 1\}$;
   - $\mathrm{set}^c_{\mathrm{W}_{\ell^+}} : \{c_{\mathrm{U}_\ell} = 1\} \cup \mathrm{in}(\{\mathrm{U}_\ell\}) \cup \{x = 0 : x \in X_\ell\} \cup \{o_{\ell,g,s} = 0 : g \in \mathcal{C}_\ell,\, 0 \le s < t_g\} \cup \{i_{m,g,s} = 0 : m \in \{\ell, \ell^-\},\, g \in \mathcal{C}_m,\, 0 \le s < t_g,\, \lambda_{m,g,s} = \ell\} \Rightarrow \{c_{\mathrm{W}_{\ell^+}} = 1\}$.
2. *Clock-clear actions* (12 actions, one setting each $c_r := 0$): for each $r \in \{0, \dots, 11\}$,
   - $\mathrm{clr}^c_r : \{c_r = 1,\, c_{(r+1)\bmod 12} = 1\} \Rightarrow \{c_r = 0\}$.
3. *Layer-data actions* ($2\sum_\ell |X_\ell|$ actions): for each $\ell \in \{0, 1, 2\}$ and $x \in X_\ell$,
   - $\mathrm{set}^x_x : \mathrm{in}(\{\mathrm{W}_{\ell^-}, \mathrm{U}_\ell\}) \cup \{x = 0\} \Rightarrow \{x = 1\}$;
   - $\mathrm{clr}^x_x : \mathrm{in}(\{\mathrm{W}_{\ell^-}, \mathrm{U}_\ell\}) \cup \{x = 1\} \Rightarrow \{x = 0\}$.
4. *Clause-verifier actions* ($4\sum_{\ell,g} t_g$ actions): for each $\ell \in \{0, 1, 2\}$, $g \in \mathcal{C}_\ell$, and $s \in \{0, \dots, t_g - 1\}$, writing $s^+ := (s + 1) \bmod t_g$ and $\lambda := \lambda_{\ell,g,s}$,
   - $\mathrm{ai}_{\ell,g,s} : \mathrm{in}(\{\mathrm{V}_\ell\}) \cup \{i_{\ell,g,s} = 0\} \Rightarrow \{i_{\ell,g,s} = 1\}$;
   - $\mathrm{ao}_{\ell,g,s} : \mathrm{in}(\{\mathrm{V}_\ell\}) \cup \{o_{\ell,g,s} = 0,\, i_{\ell,g,s} = 1,\, i_{\ell,g,s^+} = 0\} \Rightarrow \{o_{\ell,g,s} = 1\}$;
   - $\mathrm{av}_{\ell,g,s} : \mathrm{in}(\{\mathrm{V}_\ell, \mathrm{U}_\lambda\}) \cup \{i_{\ell,g,s} = 1\} \cup C_{\ell,g,s} \Rightarrow \{i_{\ell,g,s} = 0\}$;
   - $\mathrm{ro}_{\ell,g,s} : \mathrm{in}(\{\mathrm{U}_\ell\}) \cup \{o_{\ell,g,s} = 1\} \Rightarrow \{o_{\ell,g,s} = 0\}$.

**Initial state and goal:**
- $s_I[c_{\mathrm{W}_0}] = 1$ ($c_0 = 1$), $s_I[x] = \alpha_0[x]$ for all $x \in X_0$, and $s_I[v] = 0$ for every other $v \in V$.
- $s_G := \{c_{\mathrm{L}_2} = 1,\, z^* = 1\}$.

### 3.3 Proof of Correctness of Lemma 1

**Lemma 1.** *$\mathbb{P}(\mathcal{S}) \in \mathrm{SAS}^+\text{-PUB}$ with $|A| = 2|V|$, every action $a \in A$ has $\mathrm{pre}(a)[v] = 1 - \mathrm{eff}(a)[v]$ on its unique effect variable $v$, $\mathbb{P}(\mathcal{S})$ is computable from $\mathcal{S}$ in polynomial time, and $\mathbb{P}(\mathcal{S})$ has a plan if and only if there exist an integer $T \ge 1$ and assignments $\alpha_1, \dots, \alpha_{3T}$ with $\alpha_t \in \{0, 1\}^{X_{t \bmod 3}}$ such that $\alpha_t \vdash_{t \bmod 3} \alpha_{t+1}$ for all $0 \le t < 3T$ and $\alpha_{3T}[z^*] = 1$.*

*Proof.*

**Step 1 (Well-formedness, `PUB`, and strict state-change).**
Every precondition above is a consistent partial state: in $\mathrm{set}^c_r$, $r \ne (r-1)\bmod 12$ so $\mathrm{in}(\{(r-1)\bmod 12\})$ contains $c_r = 0$ without conflicting with $c_{(r-1)\bmod 12} = 1$, and all additional variables are distinct non-clock variables assigned uniform values; in $\mathrm{clr}^c_r$, $r \ne (r+1)\bmod 12$; in $\mathrm{ao}_{\ell,g,s}$, $t_g \ge 2$ gives $s^+ \ne s$; in $\mathrm{av}_{\ell,g,s}$, $C_{\ell,g,s}$ is consistent and $\mathrm{vars}(C_{\ell,g,s}) \subseteq X_\lambda$ is disjoint from clock and verifier bits. Every variable $v \in V$ appears as the effect of exactly two actions, one setting $v := 1$ (with $v = 0$ in its precondition) and one setting $v := 0$ (with $v = 1$ in its precondition); each action has $|\mathrm{vars}(\mathrm{eff}(a))| = 1$ and $D = \{0, 1\}$. Thus $\mathbb{P}(\mathcal{S}) \in \mathrm{SAS}^+\text{-PUB}$ and $|A| = 2|V|$. Polynomial-time constructibility is immediate.

**Step 2 (Clock ring discipline).**
For any total state $s$, let $K(s) := \{r \in \{0, \dots, 11\} : s[c_r] = 1\}$. Notice that $\mathrm{in}(R) \sqsubseteq s \iff K(s) \subseteq R$. Call a state $s$ *clock-valid* if $K(s) = \{r\}$ or $K(s) = \{r, (r+1)\bmod 12\}$ for some $r \in \{0, \dots, 11\}$.

List all subsets $R$ appearing in $\mathrm{in}(R)$ across all non-clock actions:
- singletons $\{1\}, \{5\}, \{9\}, \{3\}, \{7\}, \{11\}$ (for $\mathrm{ai}, \mathrm{ao}, \mathrm{ro}$);
- $\{\mathrm{W}_{\ell^-}, \mathrm{U}_\ell\}$ for $\ell = 0, 1, 2$: $\{8, 3\}, \{0, 7\}, \{4, 11\}$ (for $\mathrm{set}^x, \mathrm{clr}^x$);
- $\{\mathrm{V}_\ell, \mathrm{U}_\ell\}$ for $\ell = 0, 1, 2$: $\{1, 3\}, \{5, 7\}, \{9, 11\}$ (for $\mathrm{av}$ with $\lambda = \ell$);
- $\{\mathrm{V}_\ell, \mathrm{U}_{\ell^+}\}$ for $\ell = 0, 1, 2$: $\{1, 7\}, \{5, 11\}, \{9, 3\}$ (for $\mathrm{av}$ with $\lambda = \ell^+$).

None of these 15 sets contains a cyclically adjacent pair $\{r, (r+1)\bmod 12\}$ in $C_{12}$ (the pairwise differences modulo $12$ among all pairs are $2, 5, 6, 7, 10$, never $1$ or $11$). Hence:
- If $K(s) = \{r\}$, then $\mathrm{in}(R) \sqsubseteq s \iff r \in R$. No $\mathrm{clr}^c_{r'}$ is valid (since $|K(s)| = 1 < 2$), and the only clock-set action whose clock precondition holds is $\mathrm{set}^c_{(r+1)\bmod 12}$, which changes $K$ to $\{r, (r+1)\bmod 12\}$. Non-clock actions preserve $K$.
- If $K(s) = \{r, (r+1)\bmod 12\}$, then **no** non-clock action is valid (none has $\{r, (r+1)\bmod 12\} \subseteq R$), and **no** $\mathrm{set}^c_{r'}$ is valid (each requires $|K(s)| = 1$). Since $12 > 2$, the unique $r'$ with $\{r', (r'+1)\bmod 12\} \subseteq \{r, (r+1)\bmod 12\}$ is $r' = r$. Thus the **unique** valid action in $s$ is $\mathrm{clr}^c_r$, which changes $K$ to $\{(r+1)\bmod 12\}$.

Because $K(s_I) = \{0\}$, induction shows that along every valid plan from $s_I$, the sequence of clock supports $K(s_j)$ (suppressing consecutive duplicates) is a prefix of the unique cyclic walk
$$\{0\},\, \{0,1\},\, \{1\},\, \{1,2\},\, \dots,\, \{11\},\, \{11,0\},\, \{0\},\, \dots$$
and no non-clock action ever fires during a 2-element support (nor during $K(s) = \{\mathrm{L}_\ell\}$, since $\mathrm{L}_\ell \in \{2, 6, 10\}$ belongs to none of the 15 sets $R$). Furthermore, inspecting the 15 sets $R$ gives the exact set of non-clock actions whose clock precondition holds in each singleton phase:
- $K(s) = \{\mathrm{W}_\ell\}$: only $\mathrm{set}^x_x, \mathrm{clr}^x_x$ for $x \in X_{\ell^+}$.
- $K(s) = \{\mathrm{V}_\ell\}$: only $\mathrm{ai}_{\ell,g,s}, \mathrm{ao}_{\ell,g,s}, \mathrm{av}_{\ell,g,s}$ for $g \in \mathcal{C}_\ell$, $0 \le s < t_g$.
- $K(s) = \{\mathrm{L}_\ell\}$: none.
- $K(s) = \{\mathrm{U}_\ell\}$: only $\mathrm{set}^x_x, \mathrm{clr}^x_x$ for $x \in X_\ell$; $\mathrm{ro}_{\ell,g,s}$ for $g \in \mathcal{C}_\ell$, $0 \le s < t_g$; and $\mathrm{av}_{m,g,s}$ for $m \in \{\ell, \ell^-\}$, $g \in \mathcal{C}_m$, $0 \le s < t_g$ with $\lambda_{m,g,s} = \ell$ (since for $m = \ell^+$, $\lambda_{m,g,s} \in \{\ell^+, \ell^-\} \not\ni \ell$).

**Step 3 (Exactness of the cyclic $\mathrm{OR}_t$ verifier during $\{\mathrm{V}_\ell\}$).**
Fix $\ell \in \{0, 1, 2\}$ and $g \in \mathcal{C}_\ell$ with $t = t_g \ge 2$. Consider any contiguous segment of a plan whose states all satisfy $K(s) = \{\mathrm{V}_\ell\}$, starting at $s_{\mathrm{in}}$ and ending at $s_{\mathrm{out}}$. By Step 2, all variables in $X_0 \cup X_1 \cup X_2$ remain constant throughout this segment; write $\alpha := s_{\mathrm{in}}|_{X_\ell}$ and $\beta := s_{\mathrm{in}}|_{X_{\ell^+}}$.
- *Soundness:* Suppose $s_{\mathrm{in}}[o_{\ell,g,s}] = 0$ for all $s \in \{0, \dots, t-1\}$ and **none** of $C_{\ell,g,0}, \dots, C_{\ell,g,t-1}$ is satisfied in $s_{\mathrm{in}}$. Then none of them is satisfied in any state of the segment, so no action $\mathrm{av}_{\ell,g,s}$ fires during the segment. Since $\mathrm{av}_{\ell,g,s}$ is the unique action setting $i_{\ell,g,s} := 0$, every $i_{\ell,g,s}$ is non-decreasing across the segment. Suppose for contradiction that $s_{\mathrm{out}}[o_{\ell,g,s}] = 1$ for all $s$. Then each $\mathrm{ao}_{\ell,g,s}$ (the unique action setting $o_{\ell,g,s} := 1$) fires at some step $\tau_s$ in the segment. The indices $\tau_0, \dots, \tau_{t-1}$ are pairwise distinct; let $s^*$ maximize $\tau_s$ and set $s' := (s^* + 1) \bmod t$. Since $t \ge 2$, $s' \ne s^*$, so $\tau_{s'} < \tau_{s^*}$. Immediately before step $\tau_{s'}$, $\mathrm{ao}_{\ell,g,s'}$ requires $i_{\ell,g,s'} = 1$. Because $i_{\ell,g,s'}$ is non-decreasing on the segment (and $\mathrm{ao}_{\ell,g,s'}$ only writes $o_{\ell,g,s'}$), $i_{\ell,g,s'} = 1$ still holds immediately before step $\tau_{s^*}$, contradicting the precondition $i_{\ell,g,s'} = 0$ of $\mathrm{ao}_{\ell,g,s^*}$.
- *Completeness:* Suppose $s_{\mathrm{in}}[i_{\ell,g,s}] = s_{\mathrm{in}}[o_{\ell,g,s}] = 0$ for all $s$, and $C_{\ell,g,s^*} \sqsubseteq s_{\mathrm{in}}$ for some $s^* \in \{0, \dots, t-1\}$. Execute the $(2t + 1)$-action sequence:
  1. $\mathrm{ai}_{\ell,g,s^*}$ (sets $i_{\ell,g,s^*} := 1$);
  2. $\mathrm{ao}_{\ell,g,s^*}$ (valid since $(s^*+1)\bmod t \ne s^*$, so $i_{\ell,g,(s^*+1)\bmod t} = 0$; sets $o_{\ell,g,s^*} := 1$);
  3. $\mathrm{av}_{\ell,g,s^*}$ (valid since $C_{\ell,g,s^*}$ holds and $K = \{\mathrm{V}_\ell\}$; resets $i_{\ell,g,s^*} := 0$, restoring all $i_{\ell,g,s} = 0$);
  4. for $d = 1, 2, \dots, t - 1$, letting $s := (s^* + d) \bmod t$ and $s' := (s^* + d + 1) \bmod t$: execute $\mathrm{ai}_{\ell,g,s}$ then $\mathrm{ao}_{\ell,g,s}$. Before iteration $d$, the set of indices $r$ with $i_{\ell,g,r} = 1$ is $\{(s^* + j)\bmod t : 1 \le j < d\}$. Since $1 \le d \le t - 1$ and $2 \le d + 1 \le t$, we have $i_{\ell,g,s} = 0$ before $\mathrm{ai}_{\ell,g,s}$, and $i_{\ell,g,s'} = 0$ before $\mathrm{ao}_{\ell,g,s}$ (for $d = t - 1$, $s' = s^*$, which was reset to $0$ in step 3).

  This sequence sets $o_{\ell,g,s} = 1$ for all $s \in \{0, \dots, t-1\}$ and modifies no variable outside $\{i_{\ell,g,s}, o_{\ell,g,s} : 0 \le s < t\}$.

**Step 4 (Clean-phase invariant and soundness $\Rightarrow$).**
For an integer $t \ge 0$ with $\ell := t \bmod 3$, say a state $e$ is *$t$-clean* if:
- **(I1)** $K(e) = \{\mathrm{W}_\ell\}$;
- **(I2)** $e[x] = 0$ for all $x \in X_{\ell^+} \cup X_{\ell^-}$;
- **(I3)** $e[o_{m,g,s}] = 0$ for all $m \in \{0,1,2\}$, $g \in \mathcal{C}_m$, $0 \le s < t_g$; and $e[i_{m,g,s}] = 0$ for all such $(m,g,s)$ with $(m, \lambda_{m,g,s}) \ne (\ell^-, \ell)$.

Notice that $s_I$ is $0$-clean with $s_I|_{X_0} = \alpha_0$.

*Epoch soundness claim:* Suppose a segment of a plan starts at a $t$-clean state $e_t$ (with $\ell = t \bmod 3$ and $\alpha_t := e_t|_{X_\ell}$) and reaches a firing of $\mathrm{set}^c_{\mathrm{L}_\ell}$ at state $u_t$ (so $K(u_t) = \{\mathrm{V}_\ell\}$), and possibly continues to a firing of $\mathrm{clr}^c_{\mathrm{U}_\ell}$ producing $e_{t+1}$. Then $\beta := u_t|_{X_{\ell^+}}$ satisfies $\alpha_t \vdash_\ell \beta$; and if the segment continues to $e_{t+1}$, then $e_{t+1}$ is $(t+1)$-clean with $e_{t+1}|_{X_{\ell^+}} = \beta$.

*Proof of claim:* By Step 2, from $e_t$ the clock moves $\{\mathrm{W}_\ell\} \to \{\mathrm{W}_\ell, \mathrm{V}_\ell\} \to \{\mathrm{V}_\ell\}$ (entering $\{\mathrm{V}_\ell\}$ at $v_t$) and stays in $\{\mathrm{V}_\ell\}$ until $u_t$. Between $e_t$ and $v_t$, only variables in $X_{\ell^+}$ change; hence $v_t|_{X_\ell} = \alpha_t$, $v_t|_{X_{\ell^-}} = 0$, and $v_t$ shares all $i, o$ bits with $e_t$ — in particular, $v_t[o_{\ell,g,s}] = 0$ for all $g \in \mathcal{C}_\ell, s$. Between $v_t$ and $u_t$, no variable in $X_0 \cup X_1 \cup X_2$ and no $i, o$ variable of $\mathcal{C}_{\ell^+} \cup \mathcal{C}_{\ell^-}$ changes; hence $u_t|_{X_\ell} = \alpha_t$, $u_t|_{X_{\ell^-}} = 0$, and $u_t|_{X_{\ell^+}} = v_t|_{X_{\ell^+}} = \beta$. Because $\mathrm{set}^c_{\mathrm{L}_\ell}$ is valid at $u_t$, we have $\beta[z] = u_t[z] = 0$ for all $z \in Z_\ell$, and $u_t[o_{\ell,g,s}] = 1$ for all $g \in \mathcal{C}_\ell, s$. By Step 3 (soundness), every $g \in \mathcal{C}_\ell$ has at least one conjunct satisfied by $(\alpha_t, \beta)$. Thus $\alpha_t \vdash_\ell \beta$.

If the segment continues to $e_{t+1}$, Step 2 forces the intermediate clock supports $\{\mathrm{V}_\ell, \mathrm{L}_\ell\} \to \{\mathrm{L}_\ell\} \to \{\mathrm{L}_\ell, \mathrm{U}_\ell\} \to \{\mathrm{U}_\ell\} \to \{\mathrm{U}_\ell, \mathrm{W}_{\ell^+}\} \to \{\mathrm{W}_{\ell^+}\}$, with non-clock actions occurring only in $\{\mathrm{U}_\ell\}$. During $\{\mathrm{U}_\ell\}$, only $X_\ell$, the $o_{\ell,g,s}$ bits, and the $i_{m,g,s}$ bits with $m \in \{\ell, \ell^-\}$ and $\lambda_{m,g,s} = \ell$ can change. Therefore $e_{t+1}|_{X_{\ell^+}} = \beta$ and $e_{t+1}|_{X_{\ell^-}} = 0$. Because $\mathrm{set}^c_{\mathrm{W}_{\ell^+}}$ fires immediately before $\mathrm{clr}^c_{\mathrm{U}_\ell}$, its preconditions hold in $e_{t+1}$:
- $K(e_{t+1}) = \{\mathrm{W}_{\ell^+}\}$, establishing (I1) for $t+1$;
- $e_{t+1}|_{X_\ell} = 0$, which together with $e_{t+1}|_{X_{\ell^-}} = 0$ establishes (I2) for $t+1$ (since $\{(\ell^+)^+, (\ell^+)^-\} = \{\ell^-, \ell\}$);
- $e_{t+1}[o_{\ell,g,s}] = 0$ (checked by $\mathrm{set}^c_{\mathrm{W}_{\ell^+}}$), while $o_{m,g,s}$ for $m \ne \ell$ were $0$ in $e_t$ and untouched;
- for every $(m, g, s)$ with $(m, \lambda_{m,g,s}) \ne (\ell, \ell^+)$: if $m \in \{\ell, \ell^-\}$ and $\lambda_{m,g,s} = \ell$, then $e_{t+1}[i_{m,g,s}] = 0$ (checked by $\mathrm{set}^c_{\mathrm{W}_{\ell^+}}$); if $m = \ell$, the only other choice for $\lambda_{\ell,g,s} \in \{\ell, \ell^+\}$ is $\ell^+$, which is excluded; if $m = \ell^-$ and $\lambda_{m,g,s} \ne \ell$, or if $m = \ell^+$ (note $\ell^+ \ne \ell^-$), then $(m, \lambda_{m,g,s}) \ne (\ell^-, \ell)$, so $e_t[i_{m,g,s}] = 0$ and $i_{m,g,s}$ was untouched between $e_t$ and $e_{t+1}$. This establishes (I3) for $t+1$. $\blacksquare$

Now suppose $\omega = a_1, \dots, a_m$ is any plan for $\mathbb{P}(\mathcal{S})$ with state sequence $s_0, \dots, s_m$. Since $s_m[c_{10}] = 1$ and $K(s_0) = \{0\}$, by Step 2 the action $\mathrm{set}^c_{\mathrm{L}_2}$ ($r = 10$) fires some total number $T \ge 1$ of times in $\omega$, and $K(s_m) \in \{\{9,10\}, \{10\}, \{10,11\}\}$. Let $a_{k^*}$ be the $T$-th firing of $\mathrm{set}^c_{\mathrm{L}_2}$. Between $s_{k^*-1}$ and $s_m$, only clock actions fire (transitioning through a prefix of $\{9\} \to \{9,10\} \to \{10\} \to \{10,11\}$), so $s_{k^*-1}[z^*] = s_m[z^*] = 1$. By Step 2, the prefix $s_0, \dots, s_{k^*-1}$ visits entry states $e_0 = s_0, e_1, \dots, e_{3T-1}$ and exits $\{\mathrm{V}_2\}$ at $u_{3T-1} = s_{k^*-1}$. Applying the epoch soundness claim inductively for $t = 0, 1, \dots, 3T - 1$ (setting $\alpha_t := e_t|_{X_{t \bmod 3}}$ for $t \le 3T - 1$ and $\alpha_{3T} := u_{3T-1}|_{X_0}$) gives $\alpha_t \vdash_{t \bmod 3} \alpha_{t+1}$ for all $0 \le t < 3T$ and $\alpha_{3T}[z^*] = s_{k^*-1}[z^*] = 1$.

**Step 5 (Completeness $\Leftarrow$).**
Suppose $\alpha_0, \alpha_1, \dots, \alpha_{3T}$ ($T \ge 1$) satisfies $\alpha_t \in \{0,1\}^{X_{t \bmod 3}}$, $\alpha_t \vdash_{t \bmod 3} \alpha_{t+1}$ for all $0 \le t < 3T$, and $\alpha_{3T}[z^*] = 1$. We prove by induction on $t$ that starting from a $t$-clean state $e_t$ with $e_t|_{X_\ell} = \alpha_t$ ($\ell = t \bmod 3$), we can fire $\mathrm{set}^c_{\mathrm{L}_\ell}$ in a state matching $\alpha_{t+1}$ on $X_{\ell^+}$, and then advance to a $(t+1)$-clean state $e_{t+1}$ with $e_{t+1}|_{X_{\ell^+}} = \alpha_{t+1}$:
1. In $\{\mathrm{W}_\ell\}$: since $e_t|_{X_{\ell^+}} = 0$ by (I2), execute $\mathrm{set}^x_x$ for each $x \in X_{\ell^+}$ with $\alpha_{t+1}[x] = 1$. Now $s|_{X_{\ell^+}} = \alpha_{t+1}$. Execute $\mathrm{set}^c_{\mathrm{V}_\ell}, \mathrm{clr}^c_{\mathrm{W}_\ell}$.
2. In $\{\mathrm{V}_\ell\}$: since $\ell \ne \ell^-$, (I3) gives $s[i_{\ell,g,s}] = s[o_{\ell,g,s}] = 0$ for every $g \in \mathcal{C}_\ell, s$. Since $\alpha_t \vdash_\ell \alpha_{t+1}$, each $g \in \mathcal{C}_\ell$ has a satisfied conjunct $s^*$; run the $(2t_g + 1)$-action sequence from Step 3 (completeness) sequentially for each $g \in \mathcal{C}_\ell$ (their variable sets are pairwise disjoint). Also $s[z] = \alpha_{t+1}[z] = 0$ for all $z \in Z_\ell$. Execute $\mathrm{set}^c_{\mathrm{L}_\ell}$. (For $t = 3T - 1$, $\ell = 2$ and $\ell^+ = 0$, so the resulting state has $c_{\mathrm{L}_2} = 1$ and $z^* = \alpha_{3T}[z^*] = 1$, satisfying $s_G$; stop here!)
3. For $t < 3T - 1$, execute $\mathrm{clr}^c_{\mathrm{V}_\ell}, \mathrm{set}^c_{\mathrm{U}_\ell}, \mathrm{clr}^c_{\mathrm{L}_\ell}$ to reach $K(s) = \{\mathrm{U}_\ell\}$.
   - Iterate over all $(m, g, s)$ with $m \in \{\ell, \ell^-\}$, $g \in \mathcal{C}_m$, $0 \le s < t_g$, and $\lambda_{m,g,s} = \ell$: if $s[i_{m,g,s}] = 1$, flip each $x \in \mathrm{vars}(C_{m,g,s}) \subseteq X_\ell$ with $s[x] \ne C_{m,g,s}[x]$ using $\mathrm{set}^x_x$ or $\mathrm{clr}^x_x$ (all valid since $K(s) = \{\mathrm{U}_\ell\}$ and $C_{m,g,s}$ is consistent), so $C_{m,g,s} \sqsubseteq s$; then execute $\mathrm{av}_{m,g,s}$, setting $i_{m,g,s} := 0$. (Subsequent steps never modify $i_{m,g,s}$.)
   - Execute $\mathrm{clr}^x_x$ for every $x \in X_\ell$ currently equal to $1$.
   - Execute $\mathrm{ro}_{\ell,g,s}$ for every $g \in \mathcal{C}_\ell$ and $0 \le s < t_g$.
   - All preconditions of $\mathrm{set}^c_{\mathrm{W}_{\ell^+}}$ now hold; execute $\mathrm{set}^c_{\mathrm{W}_{\ell^+}}, \mathrm{clr}^c_{\mathrm{U}_\ell}$. By the epoch soundness claim in Step 4, the resulting state $e_{t+1}$ is $(t+1)$-clean with $e_{t+1}|_{X_{\ell^+}} = \alpha_{t+1}$.

Since $s_I$ is $0$-clean with $s_I|_{X_0} = \alpha_0$, concatenating epochs $t = 0, \dots, 3T - 1$ yields a valid plan for $\mathbb{P}(\mathcal{S})$. $\square$

---

## 4. Lemma 2: `PSPACE`-Completeness of `Psat(SAS+-PUB)`

**Membership in $\mathrm{PSPACE}$.** Since $\mathrm{SAS}^+\text{-PUB} \subseteq \mathrm{SAS}^+$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+) \in \mathrm{PSPACE}$ (Bäckström & Nebel 1995; cited in Bäckström & Jonsson 2017, §1.1, p. 597; also directly via nondeterministic simulation storing the current $|V|$-bit state and a $|V|$-bit step counter up to $2^{|V|}$, giving $\mathrm{NPSPACE} = \mathrm{PSPACE}$ by Savitch's theorem), $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB}) \in \mathrm{PSPACE}$.

**$\mathrm{PSPACE}$-hardness.** Let $L \in \mathrm{PSPACE}$ be any language over a finite alphabet $\Sigma$. There exist a polynomial $p(n)$ and a deterministic single-tape Turing machine $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ with distinct left/right endmarkers $\triangleright, \triangleleft \in \Gamma \setminus \Sigma$ and blank $\sqcup \in \Gamma \setminus \Sigma$, such that on every input $w = w_0 \dots w_{n-1} \in \Sigma^*$:
- $M$ operates on $S := \max(p(n), n) + 2 \ge 2$ tape cells indexed $\{0, 1, \dots, S-1\}$, starting in state $q_0$ with head at cell $0$ and initial tape $(\triangleright, w_0, \dots, w_{n-1}, \sqcup, \dots, \sqcup, \triangleleft)$;
- $\delta : Q \times \Gamma \to Q \times \Gamma \times \{-1, 0, +1\}$, written $\delta = (\delta_Q, \delta_\Gamma, \delta_D)$, satisfies $\delta(q, \triangleright) \in Q \times \{\triangleright\} \times \{0, +1\}$ and $\delta(q, \triangleleft) \in Q \times \{\triangleleft\} \times \{-1, 0\}$ for all $q \in Q$ (so the head never leaves $\{0, \dots, S-1\}$ and cells $0, S-1$ keep $\triangleright, \triangleleft$ forever);
- $\delta(q_{\mathrm{acc}}, a) = (q_{\mathrm{acc}}, a, 0)$ and $\delta(q_{\mathrm{rej}}, a) = (q_{\mathrm{rej}}, a, 0)$ for all $a \in \Gamma$ (absorbing stationary self-loops);
- $w \in L$ iff there exists $T \ge 1$ such that the state of $M$ after $T$ transitions is $q_{\mathrm{acc}}$ (even if $q_0 = q_{\mathrm{acc}}$, since $q_{\mathrm{acc}}$ self-loops at $T = 1$).

*(Note: Any standard space-$p(n)$ DTM is put into this endmarker/self-loop form without changing the accepted language, by surrounding the $\max(p(n), n)$ workspace with $\triangleright, \triangleleft$ and redirecting any out-of-bounds transition to $q_{\mathrm{rej}}$.)*

Construct the rotating 3-layer clause system $\mathcal{S}_{M, w}$ as follows:

- **Layer $X_0$** (current configuration, $|X_0| = |Q| + S + S|\Gamma|$):
  $$\{\mathrm{st}[q] : q \in Q\} \;\cup\; \{\mathrm{hd}[i] : 0 \le i < S\} \;\cup\; \{\mathrm{tp}[i, a] : 0 \le i < S,\, a \in \Gamma\}.$$
- **Layer $X_1$** (local indicators, $|X_1| = (|Q| + 1)S|\Gamma|$):
  $$\{\mathrm{mt}[q, i, a] : q \in Q,\, 0 \le i < S,\, a \in \Gamma\} \;\cup\; \{\mathrm{sy}[i, a] : 0 \le i < S,\, a \in \Gamma\}.$$
- **Layer $X_2$** (next configuration, a fresh disjoint copy of $X_0$, $|X_2| = |X_0|$):
  $$\{\mathrm{st}'[q] : q \in Q\} \;\cup\; \{\mathrm{hd}'[i] : 0 \le i < S\} \;\cup\; \{\mathrm{tp}'[i, a] : 0 \le i < S,\, a \in \Gamma\}.$$

- **Clauses $\mathcal{C}_0$ and $Z_0 := \emptyset$:**
  - For each $(q, i, a) \in Q \times \{0, \dots, S-1\} \times \Gamma$, add the two clauses (arities $4$ and $2$):
    $$(\{\mathrm{mt}[q,i,a]=1\}, 1),\; (\{\mathrm{st}[q]=0\}, 0),\; (\{\mathrm{hd}[i]=0\}, 0),\; (\{\mathrm{tp}[i,a]=0\}, 0)$$
    $$(\{\mathrm{mt}[q,i,a]=0\}, 1),\; (\{\mathrm{st}[q]=1,\, \mathrm{hd}[i]=1,\, \mathrm{tp}[i,a]=1\}, 0).$$
    Together these hold iff $\mathrm{mt}[q,i,a] = 1 \iff (\mathrm{st}[q] = \mathrm{hd}[i] = \mathrm{tp}[i,a] = 1)$.
  - For each $(i, a) \in \{0, \dots, S-1\} \times \Gamma$, add the two clauses (arities $3$ and $2$):
    $$(\{\mathrm{sy}[i,a]=1\}, 1),\; (\{\mathrm{hd}[i]=1\}, 0),\; (\{\mathrm{tp}[i,a]=0\}, 0)$$
    $$(\{\mathrm{sy}[i,a]=0\}, 1),\; (\{\mathrm{hd}[i]=0,\, \mathrm{tp}[i,a]=1\}, 0).$$
    Together these hold iff $\mathrm{sy}[i,a] = 1 \iff (\mathrm{hd}[i] = 0 \land \mathrm{tp}[i,a] = 1)$.

- **Clauses $\mathcal{C}_1$ and forced-zeros $Z_1$:**
  For a target variable $u \in X_2$ and a subset $Y = \{y_1, \dots, y_R\} \subseteq X_1$, define `add_disj(u, Y)` as: if $R = 0$, place $u$ into $Z_1$; if $R \ge 1$, add the two clauses (arities $2$ and $R + 1 \ge 2$):
  $$(\{u = 1\}, 2),\; (\{y_1 = 0, \dots, y_R = 0\}, 1)$$
  $$(\{u = 0\}, 2),\; (\{y_1 = 1\}, 1),\; \dots,\; (\{y_R = 1\}, 1).$$
  Together these hold iff $u = \max_{1 \le r \le R} y_r$ (and for $R = 0$, $u \in Z_1$ forces $u = 0$). Apply `add_disj` to:
  - each $q' \in Q$ with $Y_Q(q') := \{\mathrm{mt}[q, i, a] : q \in Q,\, 0 \le i < S,\, a \in \Gamma,\, \delta_Q(q, a) = q'\}$ and target $\mathrm{st}'[q']$;
  - each $i' \in \{0, \dots, S-1\}$ with $Y_H(i') := \{\mathrm{mt}[q, i, a] : q \in Q,\, 0 \le i < S,\, a \in \Gamma,\, i + \delta_D(q, a) = i'\}$ and target $\mathrm{hd}'[i']$;
  - each $(i, b) \in \{0, \dots, S-1\} \times \Gamma$ with $Y_T(i, b) := \{\mathrm{sy}[i, b]\} \cup \{\mathrm{mt}[q, i, a] : q \in Q,\, a \in \Gamma,\, \delta_\Gamma(q, a) = b\}$ and target $\mathrm{tp}'[i, b]$.

- **Clauses $\mathcal{C}_2$ and $Z_2 := \emptyset$:**
  For each variable $v \in X_0$ and its corresponding twin $v' \in X_2$, add the two clauses (each arity $2$):
  $$(\{v = 0\}, 0),\; (\{v' = 1\}, 2) \qquad\text{and}\qquad (\{v = 1\}, 0),\; (\{v' = 0\}, 2).$$
  Together these hold iff $v = v'$.

- **Initial assignment $\alpha_0 \in \{0, 1\}^{X_0}$ and target $z^*$:**
  For any valid $S$-cell configuration $\kappa = (q, h, \tau_0 \dots \tau_{S-1})$ of $M$, let $\mathrm{enc}(\kappa) \in \{0, 1\}^{X_0}$ (and $\mathrm{enc}'(\kappa) \in \{0, 1\}^{X_2}$) be its one-hot encoding: $\mathrm{st}[q] = 1$, $\mathrm{hd}[h] = 1$, $\mathrm{tp}[i, \tau_i] = 1$ for $0 \le i < S$, and all other entries $0$. Set $\alpha_0 := \mathrm{enc}(\kappa_0)$ for the initial configuration $\kappa_0$ of $M$ on $w$, and set $z^* := \mathrm{st}[q_{\mathrm{acc}}]$.

**Validity and determinism of $\vdash_\ell$.**
Every conjunct in $\mathcal{C}_0, \mathcal{C}_1, \mathcal{C}_2$ assigns distinct variables of a single layer in $\{\ell, \ell^+\}$, and every clause has arity $\ge 2$, so $\mathcal{S}_{M, w}$ is a valid rotating 3-layer clause system. Let $\kappa_0, \kappa_1, \kappa_2, \dots$ be the unique configuration sequence of $M$ on $w$, with $\kappa_r = (q_r, h_r, \tau^{(r)})$. For each $r \ge 0$:
1. From $\alpha = \mathrm{enc}(\kappa_r)$, $\alpha \vdash_0 \beta$ holds iff $\beta$ is the unique vector $\mu_r \in \{0, 1\}^{X_1}$ having $\mu_r[\mathrm{mt}[q_r, h_r, \tau^{(r)}_{h_r}]] = 1$, all other $\mathrm{mt}$ entries $0$, $\mu_r[\mathrm{sy}[i, \tau^{(r)}_i]] = 1$ for $i \ne h_r$, and all other $\mathrm{sy}$ entries $0$.
2. Let $(q', b', d') := \delta(q_r, \tau^{(r)}_{h_r})$. By the endmarker invariant, $0 \le h_r + d' < S$, and $\kappa_{r+1} = (q', h_r + d', \tau^{(r+1)})$ where $\tau^{(r+1)}_{h_r} = b'$ and $\tau^{(r+1)}_i = \tau^{(r)}_i$ for $i \ne h_r$. From $\mu_r$, $\mu_r \vdash_1 \gamma$ holds iff $\gamma[\mathrm{st}'[\tilde q]] = 1 \iff \tilde q = q'$; $\gamma[\mathrm{hd}'[\tilde i]] = 1 \iff \tilde i = h_r + d'$ (since the unique $1$-entry $\mathrm{mt}[q_r, h_r, \tau^{(r)}_{h_r}]$ lies in $Y_H(h_r + d')$); and for each $(i, b)$, $\gamma[\mathrm{tp}'[i, b]] = 1$ iff either ($i \ne h_r$ and $b = \tau^{(r)}_i$, via $\mathrm{sy}[i, b]$) or ($i = h_r$ and $b = b'$, via $\mathrm{mt}[q_r, h_r, \tau^{(r)}_{h_r}]$). That is, $\mu_r \vdash_1 \gamma \iff \gamma = \mathrm{enc}'(\kappa_{r+1})$.
3. Finally, $\mathrm{enc}'(\kappa_{r+1}) \vdash_2 \alpha' \iff \alpha' = \mathrm{enc}(\kappa_{r+1})$.

By induction, there is a unique infinite valid chain starting from $\alpha_0$, satisfying $\alpha_{3r} = \mathrm{enc}(\kappa_r)$ for every $r \ge 0$. Thus there exists $T \ge 1$ with $\alpha_{3T}[z^*] = 1$ iff there exists $T \ge 1$ with $q_T = q_{\mathrm{acc}}$, i.e., iff $w \in L$.

**Polynomial size.**
Summing arities: $\sum_{g \in \mathcal{C}_0} t_g = 6|Q|S|\Gamma| + 5S|\Gamma|$; for $\mathcal{C}_1$, $\sum_{q'} |Y_Q(q')| = |Q|S|\Gamma|$, $\sum_{i'} |Y_H(i')| \le |Q|S|\Gamma|$, and $\sum_{i,b} |Y_T(i,b)| = (|Q|+1)S|\Gamma|$, so $\sum_{g \in \mathcal{C}_1} t_g \le 3|Q| + 3S + (3|Q|+4)S|\Gamma|$; and $\sum_{g \in \mathcal{C}_2} t_g = 4(|Q| + S + S|\Gamma|)$. Hence
$$|V| \le 12 + 16|Q| + 16S + (19|Q| + 29)S|\Gamma| = O(|Q|S|\Gamma|), \qquad |A| = 2|V|.$$
Each action contains at most $|V|$ precondition literals, so the entire instance $\mathbb{P}(\mathcal{S}_{M,w})$ has bit-size polynomial in $n$ (in fact polynomial in $|Q| + S + |\Gamma|$) and is constructed in deterministic polynomial time. By Lemma 1, $w \in L \iff \mathbb{P}(\mathcal{S}_{M,w}) \in \mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$. Thus $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ is $\mathrm{PSPACE}$-complete. $\square$

---

## 5. Lemma 3: `PSPACE`-Completeness of `Psat(SAS+-PBS)`

**Membership in $\mathrm{PSPACE}$.** Immediate since $\mathrm{SAS}^+\text{-PBS} \subseteq \mathrm{SAS}^+$.

**$\mathrm{PSPACE}$-hardness.** By Bäckström & Nebel (1995, Thm. 9), cited in Bäckström & Jonsson (2017, Corollary 24, p. 615), $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB}) \le_m^p \mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$. For completeness, we include the exact dual-rail reduction and its 6-line proof. Given any $\mathbb{P} = \langle V, \{0,1\}, A, s_I, s_G \rangle \in \mathrm{SAS}^+\text{-PUB}$, define $\mathbb{P}' = \langle V', \{0,1\}, A', s'_I, s'_G \rangle$ by:
- $V' := \{v^0, v^1 : v \in V\}$ ($|V'| = 2|V|$);
- $s'_I[v^1] := s_I[v]$ and $s'_I[v^0] := 1 - s_I[v]$ for all $v \in V$;
- $s'_G := \{v^x = 1 : (v = x) \in s_G\}$;
- for each $a \in A$ with unique effect $\mathrm{eff}(a) = \{v = b\}$, include $a' : \{u^x = 1 : (u = x) \in \mathrm{pre}(a)\} \Rightarrow \{v^b = 1,\, v^{1-b} = 0\}$ ($|A'| = |A|$).

*Check `PBS`:*
- **B:** $D = \{0, 1\}$.
- **S:** Every precondition assignment in every action of $A'$ has value $1$, so $\mathrm{pre}(a')[w] = 1 = \mathrm{pre}(b')[w]$ for all $a', b' \in A'$ and all $w \in \mathrm{vars}(\mathrm{pre}(a')) \cap \mathrm{vars}(\mathrm{pre}(b'))$. (Also, when applied to $\mathbb{P}(\mathcal{S})$, if $\mathrm{eff}(a) = \{v = b\}$ then $\mathrm{pre}(a)[v] = 1 - b$, so $\mathrm{pre}(a')[v^{1-b}] = 1 \ne 0 = \mathrm{eff}(a')[v^{1-b}]$ and $v^b \notin \mathrm{vars}(\mathrm{pre}(a'))$.)
- **P:** If $\mathrm{eff}(a'_1)[v^c] = \mathrm{eff}(a'_2)[v^c] = y \in \{0, 1\}$, then $\mathrm{eff}(a_1) = \{v = b\} = \mathrm{eff}(a_2)$ where $b = c$ (if $y = 1$) or $b = 1 - c$ (if $y = 0$), forcing $a_1 = a_2$ by **P** for $\mathbb{P}$.

*Check equivalence:* Define $\phi : \{0,1\}^V \to \{0,1\}^{V'}$ by $\phi(s)[v^1] = s[v]$ and $\phi(s)[v^0] = 1 - s[v]$. Then $\phi(s_I) = s'_I$; for every $s \in \{0,1\}^V$ and $a \in A$, $\mathrm{pre}(a) \sqsubseteq s \iff \mathrm{pre}(a') \sqsubseteq \phi(s)$ and $\phi(s \oplus \mathrm{eff}(a)) = \phi(s) \oplus \mathrm{eff}(a')$; and $s_G \sqsubseteq s \iff s'_G \sqsubseteq \phi(s)$. Thus a sequence $a_1, \dots, a_m$ is a plan for $\mathbb{P}$ iff $a'_1, \dots, a'_m$ is a plan for $\mathbb{P}'$.

Combining with Lemma 2, $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ is $\mathrm{PSPACE}$-complete. $\square$

---

## 6. Exact Computational Verification

The standalone pure-integer, AST-audited script `notes/n3-atk-9-verify.py` (imports only `ast` and `sys`; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise operations) verifies:
1. Non-adjacency of all $15$ allowed-clock subsets $R$ in $C_{12}$.
2. Exhaustive BFS of the isolated $\mathrm{OR}_t$ verifier for $t \in \{2, 3, 4\}$ across all $28$ truth assignments ($4 + 8 + 16$), all $28$ initial $i$-vectors on the all-false assignment (soundness), and all $48$ explicit $(2t+1)$-step completeness plans.
3. Exhaustive truth-table equivalence of `mt`, `sy`, `disj_R` ($R = 1, 2, 3, 4$), and `copy` clause encodings, plus exhaustive BFS of the coupled `mt` verifier ($\mathrm{OR}_4 + \mathrm{OR}_2$) across all $16$ inputs $(\mathrm{st}, \mathrm{hd}, \mathrm{tp}, m)$.
4. Full exhaustive BFS of $9$ complete rotating 3-layer $\mathrm{SAS}^+\text{-PUB}$ instances (`COPY_0`, `COPY_1`, `NOT3_0`, `NOT3_1` requiring two full cycles, `NNC_0`, `NNC_1`, `NCC_0`, `NCC_1`, and `FORCED_ZERO` exercising $Z_0 = \{0\}$) totaling `62,160` reachable states, verifying the `PUB`/`PBS` definitions (including quadratic `S`-check), the clock invariant on every reachable state, and exact BFS state-count / goal-distance / dual-rail isomorphism with $\mathbb{P}' \in \mathrm{SAS}^+\text{-PBS}$ on `COPY_0`, `NOT3_1`, and `FORCED_ZERO`.
5. End-to-end DTM $\to \mathrm{SAS}^+\text{-PUB} \to \mathrm{SAS}^+\text{-PBS}$ construction and step-by-step plan execution (simultaneously verifying clean-phase invariants `(I1)–(I3)`, `PUB`/`PBS` compliance, the $|V|$ size bound, and the final dual-rail match $\phi(s_{\mathrm{PUB}}) = s_{\mathrm{PBS}}$) on:
   - $1$-, $2$-, and $3$-bit binary counter DTMs ($5$, $12$, and $27$ TM steps; plan lengths `17,412`, `55,340`, `154,776`);
   - an immediately-accepting DTM with $q_0 = q_{\mathrm{acc}}$ ($1$ TM step; plan length `2,268`);
   - a palindrome LBA on accepting input `101` ($11$ TM steps; plan length `125,781`) and rejecting input `100` ($6$ TM steps to $q_{\mathrm{rej}}$ plus $1$ extra absorbing-loop cycle; plan length `79,841`).

Command:
```text
.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair5535-sas-pub-pbs-np/notes/n3-atk-9-verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=8908 imports=['ast', 'sys'] | CLOCK_SETS=15 | OR_EXH=(pairs=28,false_inits=28,plans=48) | MATCH_BFS=16/16 | CYCLIC_BFS=(cases=9,states=62160,pbs_iso=3,COPY0=None,COPY1=65,NOT3_0=65,NOT3_1=142,FZ=None) | CTR=[(1, 1610, 3220, 3220, 5, 17412), (2, 2122, 4244, 4244, 12, 55340), (3, 2634, 5268, 5268, 27, 154776)] | IMM_ACC=(steps=1,plen=2268) | PAL=(acc=(11,125781),rej=(6,79841)) | ALL_CHECKS_PASSED
```

---

## 7. Bounded Novelty Check Notes (`2026-12-29`)

In addition to `notes/gate1-refresh-and-probe-scout-1.md` (same UTC date, `2026-12-29`):
- `tools/novelty_grep.py "jair.5535" "SAS+-PUB" "SAS+-PBS" "post-unique"`: `0` lines across `0/1179` files.
- `tools/isitsolved_watch.py query "backstrom" "jair.5535" "5535" "SAS+-PUB"`: `0` matches for `backstrom` and `jair.5535`; unrelated matches for generic substrings `5535` and `SAS+-PUB` / `post-unique`.
- Semantic Scholar citations of `10.1613/jair.5535`: `8` papers (none addressing `Psat(SAS+-PUB)`/`Psat(SAS+-PBS)` membership in `NP` or `PSPACE`-hardness; verified `arXiv:1804.07031` is about coverage/target-reachability on graphs/MDPs/games, and `jair.1.12278` is about cost-optimal planning/delete relaxation).
- arXiv API: `all:"post-unique" AND all:planning` (`0` hits), `all:"SAS+-PUB" OR all:"SAS+-PBS"` (`0` hits), `au:Backstrom AND all:planning` (`6` hits, all 2011–2014), `au:Jonsson AND all:"SAS+"` (`2` hits, none post-2012 on SAS+).
- Rate-limited (not re-queried in this pass): OpenAlex, CrossRef, and Semantic Scholar keyword search returned `HTTP 429`; DBLP API returned empty body. Independent Gate 2 and Gate 3 novelty checks should still be run by the watch lane before reporting.

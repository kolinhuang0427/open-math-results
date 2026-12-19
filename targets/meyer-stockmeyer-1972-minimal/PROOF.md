# $\mathsf{\Pi_2^p}$-Completeness of Boolean Formula Minimality (`MINIMAL`)

## Statement of the Problem and Main Result

We resolve Open Problem **`[*O3]` `MINIMAL`** from M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (October 5, 2008, Section 4, p. 29), originally posed by A. R. Meyer and L. J. Stockmeyer (*SWAT* 1972):

> **`[*O3]` `MINIMAL`**
> - **Given:** A well-formed Boolean formula $\phi$. The size $|\phi|$ of a formula is the number of occurrences of literals in the formula.
> - **Question:** There is no well-formed Boolean formula $\psi$ such that $\psi \equiv \phi$ and $|\psi| < |\phi|$.

### Formal Syntax, Size Conventions, and Scope

Let $\mathrm{PL}[\Psi]$ denote the set of well-formed Boolean formulas over a finite set of propositional variables $\Psi$ built from binary connectives $\land, \lor$ and unary negation $\neg$. The **size** $|\phi|$ of a formula $\phi$ is its number of occurrences of literals (equivalently, occurrences of propositional variables):
$$|p| = 1 \quad (p \in \Psi), \qquad |\neg \alpha| = |\alpha|, \qquad |\alpha \land \beta| = |\alpha \lor \beta| = |\alpha| + |\beta|.$$
The minimum equivalent formula size is $L(\phi) := \min\{|\psi| : \psi \equiv \phi\}$, so $\phi \in \mathrm{MINIMAL} \iff L(\phi) = |\phi|$.

The proof below applies simultaneously under **all** of the following standard conventions:
1. Constant-free formulas over $\{\land, \lor, \neg\}$;
2. Formulas over $\{\land, \lor, \neg, \top, \bot\}$ with $|\top| = |\bot| = 0$ (as in Buchfuhrer–Umans 2011 and Jaakkola 2026) or with $|\top| = |\bot| = 1$;
3. Adding implication $\to$ to any of the above signatures (since replacing every subformula $\alpha \to \beta$ recursively by $(\neg \alpha) \lor \beta$ preserves both semantics and $|\cdot|$ identically).

For constant-free formulas over binary $\{\land, \lor\}$ (with $\neg$ free), every formula has exactly $|\phi| - 1$ binary connectives, so `MINIMAL` under binary-gate count or under (literals + binary connectives) count coincides identically with `MINIMAL` under literal-occurrence count. We do **not** claim this result for size measures that charge individually for unary negation symbols $\neg$ or for bases containing parity/equivalence connectives ($\oplus, \leftrightarrow$).

**Main Theorem.** *`MINIMAL` is $\mathsf{\Pi_2^p}$-complete under polynomial-time many-one reductions ($\le_m^p$).*

Moreover, the reduction outputs constant-free negation normal form (NNF) formulas of alternation depth $6$ (with unbounded-fan-in alternating $\lor/\land$ layers and negations only at leaves), so fixed-depth `MINIMAL`$_d$ is also $\mathsf{\Pi_2^p}$-complete under $\le_m^p$ for every fixed $d \ge 6$.

---

## 1. Membership in $\mathsf{\Pi_2^p}$

Let $\phi$ be a given Boolean formula over variable set $\Psi = \mathrm{Var}(\phi)$. By definition, $\phi \in \mathrm{MINIMAL}$ iff for every well-formed formula $\psi$ with $|\psi| < |\phi|$, there exists an assignment $v$ such that $v(\psi) \ne v(\phi)$.

To ensure that the universally quantified witness $\psi$ has polynomially bounded bit-length, observe that any formula $\psi \equiv \phi$ with $|\psi| < |\phi|$ can be normalized without increasing $|\psi|$ as follows:
1. Replace any $\alpha \to \beta$ by $(\neg \alpha) \lor \beta$ (if $\to$ is allowed), then push all negations to leaves using De Morgan's laws and double-negation elimination, yielding an equivalent NNF formula with the same literal count $|\psi|$.
2. Substitute $0$ for every variable appearing in $\psi$ outside $\mathrm{Var}(\phi)$; since $\psi \equiv \phi$ does not depend on variables outside $\mathrm{Var}(\phi)$, equivalence is preserved and literal count does not increase.
3. Recursively simplify constants ($\alpha \land \top \mapsto \alpha$, $\alpha \land \bot \mapsto \bot$, $\alpha \lor \top \mapsto \top$, $\alpha \lor \bot \mapsto \alpha$, $\neg \top \mapsto \bot$, $\neg \bot \mapsto \top$). This yields either a single constant ($\top$ or $\bot$, possible only if $\phi$ is constant) or a constant-free NNF formula $\psi'$ over $\mathrm{Var}(\phi)$ with $1 \le |\psi'| \le |\psi| < |\phi|$.

A constant-free NNF formula $\psi'$ over $\mathrm{Var}(\phi)$ with $s := |\psi'| < |\phi|$ leaves has exactly $s - 1$ binary connectives and at most $s$ leaf negations, so its encoding size is polynomial in the encoding length of $\phi$. (If $\phi$ is a constant formula of size $0$, it is trivially minimal; if constants are allowed and $|\phi| \ge 1$, the two constant formulas $\top, \bot$ are included among the candidates $\psi'$ of size $< |\phi|$ when their defined size is $< |\phi|$.) Thus:
$$\phi \in \mathrm{MINIMAL} \iff \forall \psi' \text{ (normalized over } \mathrm{Var}(\phi)\text{, } |\psi'| < |\phi|\text{)}\; \exists v : \mathrm{Var}(\phi) \to \{0,1\}\; \bigl(v(\psi') \ne v(\phi)\bigr).$$
Evaluating $v(\psi')$ and $v(\phi)$ takes polynomial time, proving $\mathrm{MINIMAL} \in \mathsf{\Pi_2^p}$.

---

## 2. Weighted Formula Size and Polarity Essentiality

Let $w : \Psi \to \mathbb{Z}_+$ assign a positive integer weight to each variable in $\Psi$. For any formula $\phi \in \mathrm{PL}[\Psi]$, define its **$w$-weighted size** recursively by
$$\mathrm{size}_w(p) = w(p) \quad (p \in \Psi), \qquad \mathrm{size}_w(\neg \alpha) = \mathrm{size}_w(\alpha), \qquad \mathrm{size}_w(\alpha \land \beta) = \mathrm{size}_w(\alpha \lor \beta) = \mathrm{size}_w(\alpha) + \mathrm{size}_w(\beta),$$
with $\mathrm{size}_w(\top) = \mathrm{size}_w(\bot) = 0$ (or $1$ under unit-cost constants), and let $L_w(\phi) := \min\{\mathrm{size}_w(\psi) : \psi \equiv \phi\}$.

Given $\phi \in \mathrm{PL}[\Psi]$ and $w : \Psi \to \mathbb{Z}_+$, let $\Psi^w := \{s^{(j)} : s \in \Psi,\, 1 \le j \le w(s)\}$ be disjoint blocks of fresh variables, and define the **weight-expanded formula** $\phi^w \in \mathrm{PL}[\Psi^w]$ by replacing each positive leaf $s$ in NNF with $\bigwedge_{j=1}^{w(s)} s^{(j)}$ and each negative leaf $\neg s$ with $\bigvee_{j=1}^{w(s)} \neg s^{(j)}$ (equivalently, substituting $s \mapsto \bigwedge_{j=1}^{w(s)} s^{(j)}$ and pushing negations to leaves).

### Lemma 1 (Exact Weight Expansion; Buchfuhrer–Umans 2011, Jaakkola 2026)

*Let $\phi$ be a non-constant, constant-free NNF formula over $\Psi$, and let $w : \Psi \to \mathbb{Z}_+$. Then $\phi^w$ is a non-constant, constant-free NNF formula with $|\phi^w| = \mathrm{size}_w(\phi)$ and*
$$L(\phi^w) = L_w(\phi).$$
*In particular, $\phi^w \in \mathrm{MINIMAL}$ if and only if $L_w(\phi) = \mathrm{size}_w(\phi)$.*

**Proof.** Every occurrence of $s$ or $\neg s$ in $\phi$ expands to $w(s)$ literal occurrences in $\phi^w$, so $|\phi^w| = \mathrm{size}_w(\phi)$. Clearly $\phi^w$ is non-constant (identifying all variables in each block recovers $\phi$).

For $L(\phi^w) \le L_w(\phi)$: let $\psi \equiv \phi$ achieve $\mathrm{size}_w(\psi) = L_w(\phi)$. Normalizing $\psi$ as in Section 1 (eliminating $\to$, converting to NNF, setting variables outside $\Psi$ to $0$, and simplifying constants—which removes all constants since $\phi$ is non-constant) preserves $\psi \equiv \phi$ and does not increase $\mathrm{size}_w(\psi)$. Then $\psi^w$ is constant-free, satisfies $\psi^w \equiv \phi^w$ (for any assignment $\tilde{v}$ on $\Psi^w$, setting $v(s) := \bigwedge_{j=1}^{w(s)} \tilde{v}(s^{(j)})$ yields $\tilde{v}(\psi^w) = v(\psi) = v(\phi) = \tilde{v}(\phi^w)$), and has $|\psi^w| = \mathrm{size}_w(\psi) = L_w(\phi)$.

For $L_w(\phi) \le L(\phi^w)$: let $\chi \equiv \phi^w$ achieve $|\chi| = L(\phi^w)$, normalized to a constant-free NNF formula over $\Psi^w$. For each $s \in \Psi$ and $j \in \{1, \dots, w(s)\}$, let $c(s^{(j)})$ be the total number of occurrences (positive plus negative) of $s^{(j)}$ in $\chi$. Pick $j^*(s) \in \{1, \dots, w(s)\}$ minimizing $c(s^{(j)})$; then
$$w(s) \cdot c\bigl(s^{(j^*(s))}\bigr) \le \sum_{j=1}^{w(s)} c\bigl(s^{(j)}\bigr).$$
Obtain $\psi \in \mathrm{PL}[\Psi]$ from $\chi$ by substituting $\top$ for every $s^{(j)}$ with $j \ne j^*(s)$, renaming $s^{(j^*(s))} \mapsto s$, and recursively simplifying all constants. Since $\phi$ is non-constant, $\psi$ is constant-free and NNF. For any assignment $v : \Psi \to \{0,1\}$, define $\tilde{v} : \Psi^w \to \{0,1\}$ by $\tilde{v}(s^{(j^*(s))}) := v(s)$ and $\tilde{v}(s^{(j)}) := 1$ for $j \ne j^*(s)$; then $\tilde{v}\bigl(\bigwedge_{j=1}^{w(s)} s^{(j)}\bigr) = v(s)$ for all $s \in \Psi$, so $v(\psi) = \tilde{v}(\chi) = \tilde{v}(\phi^w) = v(\phi)$. Hence $\psi \equiv \phi$, and since constant simplification never increases literal occurrences,
$$L_w(\phi) \le \mathrm{size}_w(\psi) \le \sum_{s \in \Psi} w(s) \cdot c\bigl(s^{(j^*(s))}\bigr) \le \sum_{s \in \Psi} \sum_{j=1}^{w(s)} c\bigl(s^{(j)}\bigr) = |\chi| = L(\phi^w). \qquad \square$$

### Lemma 2 (Polarity Essentiality Lower Bound)

*Let $F$ be a Boolean function over a variable set $V$.*
1. *If there exists an assignment $\sigma : V \to \{0,1\}$ such that $F(\sigma[x/0]) = 0$ and $F(\sigma[x/1]) = 1$ (we say $x$ is **positively essential** for $F$), then every NNF formula $\alpha \equiv F$ contains at least one positive occurrence of $x$.*
2. *If there exists an assignment $\sigma : V \to \{0,1\}$ such that $F(\sigma[x/1]) = 0$ and $F(\sigma[x/0]) = 1$ (we say $x$ is **negatively essential** for $F$), then every NNF formula $\alpha \equiv F$ contains at least one negative occurrence of $x$.*
3. *Consequently, if a constant-free NNF formula $F$ over $V$ has every variable $x \in V$ occurring **at most once** positively and **at most once** negatively, and every literal occurring in $F$ is essential in its polarity for $F$, then every NNF formula $\alpha \equiv F$ satisfies $|\alpha| \ge |F|$ (indeed $\mathrm{size}_w(\alpha) \ge \mathrm{size}_w(F)$ for every $w : V \to \mathbb{Z}_+$).*

**Proof.** In an NNF formula $\alpha$, the connectives $\land$ and $\lor$ are monotone. If $\alpha$ contains no positive occurrence of $x$, then $\alpha$ is anti-monotone in $x$, so $\alpha(\sigma[x/0]) \ge \alpha(\sigma[x/1])$, contradicting $0 = F(\sigma[x/0]) < F(\sigma[x/1]) = 1$. Part (2) is symmetric: without a negative occurrence of $x$, $\alpha$ is monotone in $x$, contradicting $1 = F(\sigma[x/0]) > F(\sigma[x/1]) = 0$. Part (3) follows immediately by summing the lower bound over all $x \in V$. $\square$

---

## 3. From `∀∃-3SAT` to Padded DNF Succinct Set Cover

We reduce from the canonical $\mathsf{\Pi_2^p}$-complete problem **`[L1]` `∀∃-3SAT`** (Stockmeyer 1976; Wrathall 1976; Schaefer–Umans `phcom.pdf`, p. 2):
> Given a 3-CNF formula $\varphi_{\mathrm{CNF}}(\vec{y}, \vec{z})$ over disjoint variable sets $\vec{y} = (y_1, \dots, y_k)$ and $\vec{z} = (z_1, \dots, z_m)$, decide whether $\forall \vec{y} \in \{0,1\}^k\; \exists \vec{z} \in \{0,1\}^m\; \varphi_{\mathrm{CNF}}(\vec{y}, \vec{z}) = 1$.

**Degenerate input handling.**
- If $\varphi_{\mathrm{CNF}}$ has $0$ clauses, then $\varphi_{\mathrm{CNF}} \equiv \top$ and the `∀∃-3SAT` instance is `YES`; output the trivially minimal formula $x_1$ (size $1$).
- If $\varphi_{\mathrm{CNF}}$ contains an empty clause ($0$ literals), then $\varphi_{\mathrm{CNF}} \equiv \bot$ and the `∀∃-3SAT` instance is `NO`; output the trivially non-minimal formula $x_1 \land x_1$ (size $2$, equivalent to $x_1$).
- If $k = 0$ (no universal variables), introduce a single dummy universal variable $y_1$ not appearing in $\varphi_{\mathrm{CNF}}$; this does not change truth value and ensures $k \ge 1$.

Henceforth assume $k \ge 1$, and write $\varphi_{\mathrm{DNF}}(\vec{y}, \vec{z}) := \neg \varphi_{\mathrm{CNF}}(\vec{y}, \vec{z}) = \bigvee_{t=1}^{m_0} T_t$ in DNF via De Morgan's laws, where $m_0 \ge 1$ and each term $T_t$ is a conjunction of $1$ to $3$ literals over $\vec{y} \cup \vec{z}$. Thus
$$\forall \vec{y}\, \exists \vec{z}\, \varphi_{\mathrm{CNF}}(\vec{y}, \vec{z}) \text{ is FALSE} \iff \exists \vec{y}\, \forall \vec{z}\, \varphi_{\mathrm{DNF}}(\vec{y}, \vec{z}) = 1.$$

### Step 3.1: Self-Contained Reduction to DNF Succinct Set Cover (`DNF-SSC`)

Introduce $k + 1$ fresh variables $a_1, \dots, a_k, c$ disjoint from $\vec{y} \cup \vec{z}$. Define the **comb partition** of $\{0,1\}^k$ into $k + 1$ pairwise disjoint nonempty cubes (single terms) $E_0, E_1, \dots, E_k$:
$$E_j(\vec{a}) := \Bigl(\bigwedge_{t=1}^{j} \neg a_t\Bigr) \land a_{j+1} \quad (0 \le j \le k - 1), \qquad E_k(\vec{a}) := \bigwedge_{t=1}^{k} \neg a_t.$$
Every assignment to $(a_1, \dots, a_k)$ satisfies a unique $E_j$ (namely the smallest index $j$ with $a_{j+1} = 1$, or $j = k$ if all $a_t = 0$), so $\bigvee_{j=0}^{k} E_j \equiv \top$ and $E_j \land E_{j'} \equiv \bot$ for $j \ne j'$.

Define $n := 2k + 1$ syntactically non-empty DNF formulas over $\Phi_0 := \vec{y} \cup \vec{z} \cup \{a_1, \dots, a_k, c\}$, indexed by $\{1, \dots, n\}$ via the bijection $\{0\} \cup (\{1, \dots, k\} \times \{0, 1\}) \leftrightarrow \{1, \dots, n\}$, together with cover budget $K_{\mathrm{cov}} := k + 1$:
$$\theta_0 := (\neg c \land E_0) \;\lor\; \bigvee_{t=1}^{m_0} (c \land T_t),$$
$$\theta_{j,0} := (\neg c \land E_j) \;\lor\; (c \land y_j), \qquad \theta_{j,1} := (\neg c \land E_j) \;\lor\; (c \land \neg y_j) \qquad (1 \le j \le k).$$
Note $n = 2k + 1 \ge 3$ and $2 \le K_{\mathrm{cov}} = k + 1 < 2k + 1 = n$.

### Lemma 3 (Correctness of `∀∃-3SAT` $\to$ `co-DNF-SSC`)

*There exists a subset $I \subseteq \{1, \dots, n\}$ with $|I| \le K_{\mathrm{cov}} = k + 1$ such that $\bigvee_{\alpha \in I} \theta_\alpha \equiv \top$ if and only if $\exists \vec{y} \in \{0,1\}^k\; \forall \vec{z} \in \{0,1\}^m\; \varphi_{\mathrm{DNF}}(\vec{y}, \vec{z}) = 1$.*

**Proof.**
($\Leftarrow$) Suppose $\vec{y}^* \in \{0,1\}^k$ satisfies $\forall \vec{z},\; \varphi_{\mathrm{DNF}}(\vec{y}^*, \vec{z}) = 1$. Let $I := \{0\} \cup \{(j, y^*_j) : 1 \le j \le k\}$, so $|I| = k + 1 = K_{\mathrm{cov}}$. Under any assignment $v$:
- If $v(c) = 0$: $\bigvee_{\alpha \in I} \theta_\alpha$ reduces to $\bigvee_{j=0}^{k} E_j(\vec{a}) \equiv \top$.
- If $v(c) = 1$: if $v(y_j) \ne y^*_j$ for some $j$, then $(j, y^*_j) \in I$ contributes $y_j$ (when $y^*_j = 0$, $v(y_j) = 1$) or $\neg y_j$ (when $y^*_j = 1$, $v(y_j) = 0$), evaluating to $1$. Otherwise $v(\vec{y}) = \vec{y}^*$, so $v(\varphi_{\mathrm{DNF}}) = 1$ and $\theta_0$ evaluates to $1$.

Hence $\bigvee_{\alpha \in I} \theta_\alpha \equiv \top$.

($\Rightarrow$) Suppose $I$ has $|I| \le k + 1$ and $\bigvee_{\alpha \in I} \theta_\alpha \equiv \top$. Restrict to $c = 0$:
- Setting $\vec{a}$ to the assignment satisfying $E_0 = 1$ kills every $E_j$ for $j \ge 1$, so $0 \in I$.
- For each $j \in \{1, \dots, k\}$, setting $\vec{a}$ to the assignment satisfying $E_j = 1$ kills every $E_{j'}$ for $j' \ne j$, so $I \cap \{(j, 0), (j, 1)\} \ne \emptyset$.

Since these $k + 1$ index blocks $\{0\}, \{(1,0),(1,1)\}, \dots, \{(k,0),(k,1)\}$ are pairwise disjoint and $|I| \le k + 1$, $I$ contains $0$ and **exactly one** of $(j, 0)$ or $(j, 1)$ for every $j \in \{1, \dots, k\}$. Define $y^*_j := 0$ if $(j,0) \in I$ and $y^*_j := 1$ if $(j,1) \in I$. Now fix $c = 1$ and $\vec{y} = \vec{y}^*$: for every $j$, $\theta_{j, y^*_j}$ evaluates to $0$, so $\bigvee_{\alpha \in I} \theta_\alpha \equiv \top$ forces $\varphi_{\mathrm{DNF}}(\vec{y}^*, \vec{z}) = 1$ for every $\vec{z} \in \{0,1\}^m$. $\square$

*(Remark: One may alternatively begin directly from any `SSC` instance $(\theta_1, \dots, \theta_n, K_{\mathrm{cov}})$ of non-empty DNFs with $1 \le K_{\mathrm{cov}} < n$; Step 3.2 and Sections 4–5 apply verbatim without assuming $\bigvee_{i=1}^n \theta_i \equiv \top$ or satisfiability of individual $\theta_i$.)*

### Step 3.2: Degree-$\ge 2$ Normalization, $z$-Guard, and Exact $(k' + 1)$-Cover Padding

Let $\Phi \subseteq \Phi_0$ be the set of variables that actually appear in $\theta_1, \dots, \theta_n$.
1. **Degree-$\ge 2$ normalization:** For each variable $x \in \Phi$ whose total number of literal occurrences across all terms of $\theta_1, \dots, \theta_n$ equals $1$, append one duplicate copy of the unique term containing $x$ to its containing DNF $\theta_i$. Since $T \lor T \equiv T$, every $\theta_i$ is semantically unchanged, the total literal count at most doubles, and every variable $x \in \Phi$ now occurs at least twice across $\theta_1, \dots, \theta_n$.
2. **$z$-guard and comb padding:** Set $k' := K_{\mathrm{cov}} + 1 = k + 2 \ge 3$ (or $k' \ge 2$ for general $K_{\mathrm{cov}} \ge 1$). Introduce fresh variables $z$ and $s_1, \dots, s_{k'}$ disjoint from $\Phi$, and set $\Phi' := \Phi \cup \{z, s_1, \dots, s_{k'}\}$. Define the comb partition $D_1, \dots, D_{k'+1}$ of $\{0,1\}^{k'}$ by
   $$D_j(\vec{s}) := \Bigl(\bigwedge_{t=1}^{j-1} \neg s_t\Bigr) \land s_j \quad (1 \le j \le k'), \qquad D_{k'+1}(\vec{s}) := \bigwedge_{t=1}^{k'} \neg s_t.$$
   Define $n' := n + 1 + (k' + 1) = n + k' + 2$ DNF formulas $\theta'_1, \dots, \theta'_{n'}$ over $\Phi'$ in three groups:
   - **Group 1** ($1 \le i \le n$): write $\theta_i = \bigvee_{m=1}^{m_i} T_{i,m}$ and set
     $$\theta'_i := \bigvee_{m=1}^{m_i} \bigl(z \land T_{i,m}\bigr).$$
   - **Group 2** ($i = n + 1$): $\theta'_{n+1} := \neg z$ (single term of length $1$).
   - **Group 3** ($i = n + 1 + j$ for $1 \le j \le k' + 1$): $\theta'_{n+1+j} := D_j(\vec{s})$ (single term of length $\min(j, k')$).

   Set the explicit cover index set $I_0 := \{n + 2, \dots, n'\}$, so $|I_0| = k' + 1$.

### Lemma 4 (Cover Preservation and Structural Invariants)

*The padded family $(\theta'_1, \dots, \theta'_{n'})$ satisfies:*
1. *$2 \le k' < |I_0| = k' + 1 < n'$ (with $n' - |I_0| = n + 1 \ge 3$), and $\bigvee_{i \in I_0} \theta'_i \equiv \top$.*
2. *There exists $I' \subseteq \{1, \dots, n'\}$ with $|I'| \le k'$ and $\bigvee_{i \in I'} \theta'_i \equiv \top$ if and only if there exists $I \subseteq \{1, \dots, n\}$ with $|I| \le K_{\mathrm{cov}}$ and $\bigvee_{i \in I} \theta_i \equiv \top$.*
3. *Every variable $x \in \Phi'$ has total literal occurrence count $d_x \ge 2$ across $\theta'_1, \dots, \theta'_{n'}$.*
4. *Every $\theta'_i$ has $m_i \ge 1$ terms, every term has $r_{i,m} \ge 1$ literals, every Group-1 term contains the positive literal $z$, and every Group-2 and Group-3 formula has $m_i = 1$.*

**Proof.**
(1) Immediate from $n \ge 2$, $k' = K_{\mathrm{cov}} + 1 \ge 2$, and the partition property $\bigvee_{j=1}^{k'+1} D_j(\vec{s}) \equiv \top$.

(2) If $I \subseteq [n]$ has $|I| \le K_{\mathrm{cov}}$ and $\bigvee_{i \in I} \theta_i \equiv \top$, then $I' := I \cup \{n+1\}$ has $|I'| \le K_{\mathrm{cov}} + 1 = k'$ and $\bigvee_{i \in I'} \theta'_i = \neg z \lor (z \land \bigvee_{i \in I} \theta_i) \equiv \top$. Conversely, suppose $I' \subseteq [n']$ has $|I'| \le k'$ and $\bigvee_{i \in I'} \theta'_i \equiv \top$. Since $|I' \cap I_0| \le |I'| \le k' < |I_0|$, some $n + 1 + j^* \in I_0 \setminus I'$. Fixing $\vec{s}$ to satisfy $D_{j^*}(\vec{s}) = 1$ falsifies $D_j(\vec{s})$ for every $j \ne j^*$, hence falsifies $\theta'_i$ for every $i \in I' \cap I_0$. Thus $\bigvee_{i \in I' \cap [n+1]} \theta'_i \equiv \top$. Setting $z = 0$ falsifies $\theta'_1, \dots, \theta'_n$, forcing $n + 1 \in I'$. Setting $z = 1$ falsifies $\theta'_{n+1} = \neg z$ and reduces $\theta'_i$ to $\theta_i$ for $i \in [n]$, so $I := I' \cap [n]$ satisfies $|I| \le |I'| - 1 \le k' - 1 = K_{\mathrm{cov}}$ and $\bigvee_{i \in I} \theta_i \equiv \top$.

(3) Every $x \in \Phi$ has $d_x \ge 2$ from Step 3.2(1); $z$ appears $\sum_{i=1}^n m_i \ge n \ge 2$ times positively in Group 1 and once negatively in Group 2 ($d_z \ge 3$); each $s_t$ ($1 \le t \le k'$) appears once positively in $D_t$ and once negatively in each of $D_{t+1}, \dots, D_{k'+1}$ ($d_{s_t} = k' + 2 - t \ge 2$).

(4) Immediate by construction. $\square$

---

## 4. The Zero-Slack `(1+, 1-)` Auxiliary Formula $\tilde{\delta}'$

Write each $\theta'_i$ ($1 \le i \le n'$) as $\theta'_i = \bigvee_{m=1}^{m_i} T'_{i,m}$, where $T'_{i,m} = \bigwedge_{t=1}^{r_{i,m}} \ell_{i,m,t}$ and each $\ell_{i,m,t}$ is a literal over $\Phi'$. Let $N_{\mathrm{lit}} := \sum_{i=1}^{n'} \sum_{m=1}^{m_i} r_{i,m}$ be the total number of literal occurrences across $\theta'_1, \dots, \theta'_{n'}$.

Introduce three disjoint families of propositional variables:
- **Selector variables** $p_1, \dots, p_{n'}$;
- **Literal-guard variables** $u_{i,m,t}$ (one for each triple $(i, m, t)$ with $1 \le i \le n'$, $1 \le m \le m_i$, $1 \le t \le r_{i,m}$; total $N_{\mathrm{lit}}$ variables);
- **Cyclic clone variables:** for each $x \in \Phi'$, enumerate its $d_x \ge 2$ literal occurrences across $\theta'_1, \dots, \theta'_{n'}$ in a fixed cyclic order as $(i_1, m_1, t_1), \dots, (i_{d_x}, m_{d_x}, t_{d_x})$, and introduce $d_x$ fresh clone variables $x_1, \dots, x_{d_x}$ (with cyclic indices modulo $d_x$, so $x_{d_x + 1} := x_1$ and $x_0 := x_{d_x}$; total $\sum_{x \in \Phi'} d_x = N_{\mathrm{lit}}$ variables).

For each $x \in \Phi'$ and $a \in \{1, \dots, d_x\}$, let $u^{(x,a)} := u_{i_a, m_a, t_a}$ and $\ell^{(x,a)} := \ell_{i_a, m_a, t_a} \in \{x, \neg x\}$, and define the **cycle-link gadget**
$$\bar{L}_{x,a} := \begin{cases} x_a \land \bigl(\neg x_{a+1} \lor u^{(x,a)}\bigr), & \text{if } \ell^{(x,a)} = x, \\ \neg x_{a+1} \land \bigl(x_a \lor u^{(x,a)}\bigr), & \text{if } \ell^{(x,a)} = \neg x. \end{cases}$$
Now define the constant-free NNF formulas
$$\eta' := \bigvee_{i=1}^{n'} \neg p_i, \qquad \tilde{\tau}' := \Biggl(\bigvee_{i=1}^{n'} \biggl(p_i \land \bigvee_{m=1}^{m_i} \bigwedge_{t=1}^{r_{i,m}} \neg u_{i,m,t}\biggr)\Biggr) \;\lor\; \Biggl(\bigvee_{x \in \Phi'} \bigvee_{a=1}^{d_x} \bar{L}_{x,a}\Biggr), \qquad \tilde{\delta}' := \eta' \land \tilde{\tau}'.$$

**Exact literal counts in $\tilde{\delta}'$.** Set $V_{\delta} := \mathrm{Var}(\tilde{\delta}')$, so $|V_{\delta}| = n' + 2 N_{\mathrm{lit}}$. Inspecting $\tilde{\delta}'$:
- Each $p_i$ ($1 \le i \le n'$) occurs **once negatively** (in $\eta'$) and **once positively** (in $\tilde{\tau}'$);
- Each $u_{i,m,t}$ occurs **once negatively** (in $\bigwedge_t \neg u_{i,m,t}$) and **once positively** (in its unique $\bar{L}_{x,a}$);
- Each $x_a$ ($x \in \Phi'$, $1 \le a \le d_x$; note $x_a \ne x_{a+1}$ since $d_x \ge 2$) occurs **once positively** (in $\bar{L}_{x,a}$) and **once negatively** (in $\bar{L}_{x,a-1}$).

Hence every variable in $V_{\delta}$ occurs **exactly once positively and exactly once negatively** in $\tilde{\delta}'$, and setting $B := 4 N_{\mathrm{lit}}$,
$$|\tilde{\delta}'| = 2n' + 4 N_{\mathrm{lit}} = 2n' + B.$$

### Basic Identities of $\bar{L}_{x,a}$

Direct inspection of both cases of $\bar{L}_{x,a}$ yields two immediate facts for any assignment $v$:
- **(Inconsistency trigger)** If $v(x_a) = 1$ and $v(x_{a+1}) = 0$, then $v(\bar{L}_{x,a}) = 1$ regardless of $v(u^{(x,a)})$.
- **(Consistent evaluation)** If $v(x_a) = v(x_{a+1}) = w(x) \in \{0,1\}$, then
  $$v(\bar{L}_{x,a}) = \ell^{(x,a)}(w) \land v\bigl(u^{(x,a)}\bigr).$$
  Indeed: for $\ell^{(x,a)} = x$, $w(x) \land (\neg w(x) \lor u) = w(x) \land u$; for $\ell^{(x,a)} = \neg x$, $\neg w(x) \land (w(x) \lor u) = \neg w(x) \land u$.

### Lemma 5 (Cover Equivalence of $\tilde{\tau}'$)

*Let $I \subseteq \{1, \dots, n'\}$.*
1. *If $\bigvee_{i \in I} \theta'_i \equiv \top$, then every assignment $v : V_{\delta} \to \{0,1\}$ satisfying $v(p_i) = 1$ for all $i \in I$ satisfies $v(\tilde{\tau}') = 1$. Consequently,*
   $$\tilde{\delta}' \lor \bigvee_{i \in I} \neg p_i \;\equiv\; \eta'.$$
2. *If $\bigvee_{i \in I} \theta'_i \not\equiv \top$, then there exists an assignment $v : V_{\delta} \to \{0,1\}$ such that $v(p_j) = 1$ for all $j \in I$, $v(p_i) = 0$ for all $i \notin I$, and $v(\tilde{\tau}') = 0$ (hence $v(\tilde{\delta}') = 0$).*

**Proof.**
(1) Assume $\bigvee_{i \in I} \theta'_i \equiv \top$ and suppose for contradiction that some assignment $v$ has $v(p_i) = 1$ for all $i \in I$ yet $v(\tilde{\tau}') = 0$. Then $v(\bar{L}_{x,a}) = 0$ for every $x \in \Phi'$ and $a \in \{1, \dots, d_x\}$. By the inconsistency trigger, we never have $v(x_a) = 1$ and $v(x_{a+1}) = 0$, so $v(x_1) \le v(x_2) \le \dots \le v(x_{d_x}) \le v(x_1)$, forcing all clones of $x$ to be equal: $v(x_1) = \dots = v(x_{d_x}) =: w(x) \in \{0,1\}$. By consistent evaluation, for every $(x, a)$ we obtain $0 = v(\bar{L}_{x,a}) = \ell^{(x,a)}(w) \land v(u^{(x,a)})$, i.e., $\ell_{i,m,t}(w) = 1 \implies v(u_{i,m,t}) = 0$. Since $\bigvee_{i \in I} \theta'_i \equiv \top$, there exist $i^* \in I$ and $m^* \in \{1, \dots, m_{i^*}\}$ with $T'_{i^*, m^*}(w) = 1$, meaning $\ell_{i^*, m^*, t}(w) = 1$ for every $t \in \{1, \dots, r_{i^*, m^*}\}$. Thus $v(u_{i^*, m^*, t}) = 0$ for every $t$, so $v\bigl(p_{i^*} \land \bigwedge_t \neg u_{i^*, m^*, t}\bigr) = 1 \land 1 = 1$, contradicting $v(\tilde{\tau}') = 0$.

For the equivalence $\tilde{\delta}' \lor \bigvee_{i \in I} \neg p_i \equiv \eta'$: clearly $\tilde{\delta}' = \eta' \land \tilde{\tau}' \models \eta'$ and $\bigvee_{i \in I} \neg p_i \models \eta'$. Conversely, if $v(\eta') = 1$ and $v\bigl(\bigvee_{i \in I} \neg p_i\bigr) = 0$, then $v(p_i) = 1$ for all $i \in I$, so by the preceding paragraph $v(\tilde{\tau}') = 1$ and hence $v(\tilde{\delta}') = v(\eta' \land \tilde{\tau}') = 1$.

(2) Assume $\bigvee_{i \in I} \theta'_i \not\equiv \top$, and pick $w : \Phi' \to \{0,1\}$ with $\theta'_j(w) = 0$ for every $j \in I$. Define $v : V_{\delta} \to \{0,1\}$ by:
- $v(p_j) := 1$ for $j \in I$, and $v(p_i) := 0$ for $i \notin I$;
- $v(x_a) := w(x)$ for all $x \in \Phi'$ and $a \in \{1, \dots, d_x\}$;
- For each $j \in I$ and each term $m \in \{1, \dots, m_j\}$: since $T'_{j,m}(w) = 0$, select an index $t^* \in \{1, \dots, r_{j,m}\}$ with $\ell_{j,m,t^*}(w) = 0$, set $v(u_{j,m,t^*}) := 1$, and set $v(u_{j,m,t}) := 0$ for all $t \ne t^*$;
- For each $i \notin I$, set $v(u_{i,m,t}) := 0$ for all $m, t$.

Then every $i \notin I$ has $v(p_i) = 0$; every $j \in I$ and term $m$ has $v(\neg u_{j,m,t^*}) = 0$; and every $\bar{L}_{x,a}$ evaluates by consistent evaluation to $\ell^{(x,a)}(w) \land v(u^{(x,a)}) = 0$ because $v(u^{(x,a)}) = 1$ only where $\ell^{(x,a)}(w) = 0$. Therefore $v(\tilde{\tau}') = 0$, and hence $v(\tilde{\delta}') = 0$. $\square$

### Lemma 6 (Zero-Slack Minimality of $\tilde{\delta}'$)

*Every variable in $V_{\delta}$ is both positively essential and negatively essential for $\tilde{\delta}'$. Consequently, every NNF formula $\alpha \equiv \tilde{\delta}'$ satisfies*
$$|\alpha| \ge 2n' + B = |\tilde{\delta}'|.$$

**Proof.** We exhibit explicit critical assignments for all six literal types (recall $n' \ge 6$ and $d_x \ge 2$ for all $x \in \Phi'$ by Lemma 4):

1. **$+p_i$ ($1 \le i \le n'$):** Set all variables in $V_{\delta}$ to $0$, and vary $p_i$. Because $n' \ge 2$, some $j \ne i$ has $p_j = 0$, so $\eta' = 1$. Since all $u = 0$ and all clones are $0$, every $\bar{L}_{x,a} = 0$, every disjunct $j \ne i$ has $p_j = 0$, and disjunct $i$ has $m_i \ge 1$ terms evaluating to $\bigwedge_t \neg 0 = 1$. Thus $\tilde{\delta}' = p_i$.

2. **$\neg p_i$ ($1 \le i \le n'$):** Set $p_j := 1$ for all $j \ne i$, set all $u$-variables and all clone variables to $0$, and vary $p_i$. Every $\bar{L}_{x,a} = 0$, and picking any $j \ne i$ (since $n' \ge 2$) yields $p_j \land \bigvee_m \bigwedge_t \neg 0 = 1$, so $\tilde{\tau}' = 1$ regardless of $p_i$, while $\eta' = \neg p_i$. Thus $\tilde{\delta}' = \neg p_i$.

3. **$\neg u_{i,m,t}$ ($1 \le i \le n'$, $1 \le m \le m_i$, $1 \le t \le r_{i,m}$):** Set $p_i := 1$ and $p_j := 0$ for all $j \ne i$ (so $\eta' = 1$, and all disjuncts $j \ne i$ of $\tilde{\tau}'$ vanish). Let $\ell_{i,m,t} \in \{x^*, \neg x^*\}$ be the literal of $(i,m,t)$. Define $w : \Phi' \to \{0,1\}$ by setting $w(x^*)$ to falsify $\ell_{i,m,t}$ (i.e. $w(x^*) = 0$ if $\ell_{i,m,t} = x^*$, and $w(x^*) = 1$ if $\ell_{i,m,t} = \neg x^*$) and $w(y) := 0$ for all $y \in \Phi' \setminus \{x^*\}$. Set all clones consistently: $y_a := w(y)$ for all $y \in \Phi'$, $a \in \{1, \dots, d_y\}$. Set all $u$-variables other than $u_{i,m,t}$ to $0$, **except** that if $1 \le i \le n$ (Group 1), then for every $m' \in \{1, \dots, m_i\} \setminus \{m\}$, let $t_z(i, m')$ be the position of the literal $+z$ in term $T'_{i, m'} = z \land T_{i, m'}$, and set $u_{i, m', t_z(i, m')} := 1$.
   - Note that in Group 1, we always have $w(z) = 0$: if $x^* \ne z$ then $w(z) = 0$ by definition; if $x^* = z$ then $\ell_{i,m,t} = +z$ (since $z$ occurs only positively in Group 1), so falsifying $\ell_{i,m,t}$ also sets $w(z) = 0$.
   - Every $\bar{L}_{y,a}$ evaluates to $\ell^{(y,a)}(w) \land u^{(y,a)}$: for $u_{i,m,t}$ we have $\ell_{i,m,t}(w) = 0$; for $u_{i, m', t_z(i, m')}$ ($m' \ne m$ in Group 1) we have $\ell = +z$ and $w(z) = 0$; for all other $u$-variables we have $u = 0$. Hence every $\bar{L}_{y,a} = 0$ for both values of $u_{i,m,t}$.
   - In disjunct $i$: for Groups 2 and 3, $m_i = 1$, so there are no other terms $m' \ne m$; for Group 1, every $m' \ne m$ has $u_{i, m', t_z(i, m')} = 1$, making $\bigwedge_{t'} \neg u_{i, m', t'} = 0$. Meanwhile, term $m$ has $u_{i,m,t'} = 0$ for all $t' \ne t$, so term $m$ evaluates to $\neg u_{i,m,t}$.
   - Thus $\tilde{\delta}' = \neg u_{i,m,t}$.

4. **$+u_{i,m,t}$ ($1 \le i \le n'$, $1 \le m \le m_i$, $1 \le t \le r_{i,m}$):** Let $(x, a)$ be the unique cycle link containing $u_{i,m,t}$. Set all $p_j := 0$ (so $\eta' = 1$ and the entire $p$-disjunction in $\tilde{\tau}'$ is $0$), set all $u$-variables other than $u_{i,m,t}$ to $0$, set all clones of all $y \ne x$ to $0$, and set all clones $x_1 = \dots = x_{d_x} := b$, where $b = 1$ if $\ell_{i,m,t} = x$ and $b = 0$ if $\ell_{i,m,t} = \neg x$. By consistent evaluation, $\bar{L}_{y,c} = 0$ for every $(y, c) \ne (x, a)$, while $\bar{L}_{x,a} = \ell_{i,m,t}(b) \land u_{i,m,t} = 1 \land u_{i,m,t} = u_{i,m,t}$. Thus $\tilde{\delta}' = u_{i,m,t}$.

5. **$+x_a$ ($x \in \Phi'$, $1 \le a \le d_x$):** Set all $p_j := 0$ ($\eta' = 1$), all $u$-variables to $0$ (so every $\bar{L}_{y,c}$ reduces to $y_c \land \neg y_{c+1}$), all clones of all $y \ne x$ to $0$, and $x_{a'} := 0$ for all $a' \ne a$, varying $x_a$. Because $d_x \ge 2$, we have $a + 1 \not\equiv a \pmod{d_x}$ and $a - 1 \not\equiv a \pmod{d_x}$. Thus $\bar{L}_{x,a} = x_a \land \neg 0 = x_a$, $\bar{L}_{x, a-1} = 0 \land \neg x_a = 0$, and every other $\bar{L}_{y,c} = 0$. Hence $\tilde{\delta}' = x_a$.

6. **$\neg x_a$ ($x \in \Phi'$, $1 \le a \le d_x$):** Set all $p_j := 0$ ($\eta' = 1$), all $u$-variables to $0$, all clones of all $y \ne x$ to $0$, and $x_{a'} := 1$ for all $a' \ne a$, varying $x_a$. Because $d_x \ge 2$, we have $\bar{L}_{x, a-1} = 1 \land \neg x_a = \neg x_a$, $\bar{L}_{x,a} = x_a \land \neg 1 = 0$, every other $\bar{L}_{x,c} = 1 \land 0 = 0$, and every $\bar{L}_{y,c} = 0$ ($y \ne x$). Hence $\tilde{\delta}' = \neg x_a$.

Applying Lemma 2(3) with all weights $1$ completes the proof. $\square$

---

## 5. Final Reduction and Proof of the Main Theorem

Introduce two fresh variables $q, r \notin V_{\delta}$ and set $\Psi := V_{\delta} \cup \{q, r\}$. Define
$$\Psi_0 := \tilde{\delta}' \;\lor\; \Biggl(r \land \biggl(\neg q \lor \bigvee_{i \in I_0} \neg p_i\biggr)\Biggr).$$
Define weights $w : \Psi \to \mathbb{Z}_+$ by setting
$$M := 2n' + |I_0| + B + 1, \qquad w(q) := M, \qquad w(r) := M, \qquad w(v) := 1 \quad (v \in V_{\delta}).$$
Observe that
$$\mathrm{size}_w(\Psi_0) = |\tilde{\delta}'| + M + M + |I_0| = 2M + 2n' + |I_0| + B = 3M - 1 < 3M.$$
The output of the reduction is the weight-expanded formula $\Psi_0^w \in \mathrm{PL}[\Psi^w]$.

**Polynomial-time computability and depth.** Let $C = m_0$ be the number of clauses in $\varphi_{\mathrm{CNF}}$ and $k = |\vec{y}|$. Then $n = 2k + 1$, $k' = k + 2$, $n' = 3k + 5$, and the total literal count across $\theta'_1, \dots, \theta'_{n'}$ satisfies $N_{\mathrm{lit}} = O(C + k^2)$. Hence $B = 4 N_{\mathrm{lit}} = O(C + k^2)$, $M = O(C + k^2)$, and $|\Psi_0^w| = 3M - 1 = O(C + k^2)$. Since $\Psi_0^w$ is built by direct syntactic expansion, the reduction runs in polynomial time. Moreover, in unbounded-fan-in alternating $\lor/\land$ NNF, $\tilde{\tau}'$ has depth $4$ ($\lor\text{-}\land\text{-}\lor\text{-}\land$), $\tilde{\delta}' = \eta' \land \tilde{\tau}'$ has depth $5$, and $\Psi_0^w$ has depth $6$ (since expanding $r \mapsto \bigwedge_{j=1}^M r^{(j)}$ and $\neg q \mapsto \bigvee_{j=1}^M \neg q^{(j)}$ merges directly into the $\land$-gate of $r \land (\dots)$ and the $\lor$-gate of $\neg q \lor \bigvee_{i \in I_0} \neg p_i$).

### Lemma 7 (Structural Decomposition; adapting Jaakkola 2026)

*Let $\psi \in \mathrm{PL}[\Psi]$ be a constant-free NNF formula over $\Psi$ such that $\psi \equiv \Psi_0$ and $\mathrm{size}_w(\psi) \le 3M - 1$. Then there exist constant-free NNF formulas $\alpha, \beta \in \mathrm{PL}[\Psi \setminus \{r\}]$ such that:*
1. *$\psi \equiv \alpha \lor (r \land \beta)$ and $\mathrm{size}_w(\alpha) + M + \mathrm{size}_w(\beta) = \mathrm{size}_w(\psi)$;*
2. *$\alpha \equiv \tilde{\delta}'$ and $\tilde{\delta}' \lor \beta \equiv \eta' \lor \neg q$;*
3. *$\neg q$ occurs in $\beta$, and $q$ does not occur in $\alpha$.*

**Proof.** Setting $p_1 = \dots = p_{n'} = 1$ (and all other variables in $V_{\delta}$ to $0$) forces $\eta' = 0$, hence $\tilde{\delta}' = 0$, and $\bigvee_{i \in I_0} \neg p_i = 0$, reducing $\Psi_0$ to $r \land \neg q$. Thus $r$ is positively essential and $q$ is negatively essential for $\Psi_0$. By Lemma 2, $\psi$ contains at least one positive occurrence $+r$ and at least one negative occurrence $\neg q$. Because $w(r) = w(q) = M$ and $\mathrm{size}_w(\psi) \le 3M - 1 < 3M$, the combined number of occurrences of $r$ and $q$ in $\psi$ is at most $2$; hence $\psi$ contains **exactly one** occurrence of $r$ (positive) and **exactly one** occurrence of $q$ (negative).

View $\psi$ as a rooted binary syntax tree whose internal nodes are binary $\land$- and $\lor$-gates and whose leaves are literals. Let $g_0, g_1, \dots, g_d$ be the unique path from the unique leaf $g_0 = r$ to the root $g_d$ of $\psi$. For each $t \in \{1, \dots, d\}$, gate $g_t$ has child $g_{t-1}$ on the path and one off-path sibling subtree $S_t$. Partition $\{S_1, \dots, S_d\}$ into the sibling subtrees $\gamma_1, \dots, \gamma_\ell$ at $\lor$-gates along the path and the sibling subtrees $\sigma_1, \dots, \sigma_m$ at $\land$-gates along the path. None of these subtrees contains $r$, and their leaves are pairwise disjoint and partition all leaves of $\psi$ other than $g_0 = r$.

We show $\gamma_i \models \tilde{\delta}'$ for every $i \in \{1, \dots, \ell\}$. Take any assignment $v : \Psi \to \{0,1\}$ with $v(\tilde{\delta}') = 0$, and let $v_0 := v[q/0]$. Because $q$ occurs at most once in $\gamma_i$ and only negatively, $\gamma_i$ is anti-monotone in $q$, so $v(\gamma_i) \le v_0(\gamma_i)$. Because $q \notin V_{\delta}$, $v_0(\tilde{\delta}') = v(\tilde{\delta}') = 0$, whence
$$v_0[r/0](\psi) = v_0[r/0](\Psi_0) = 0, \qquad v_0[r/1](\psi) = v_0[r/1](\Psi_0) = 0 \lor (1 \land (1 \lor \dots)) = 1.$$
Suppose for contradiction that $v_0(\gamma_i) = 1$, and let $g_t$ be the $\lor$-gate on the path whose off-path child is $\gamma_i$. Since $\gamma_i$ does not contain $r$, $v_0[r/0](\gamma_i) = v_0[r/1](\gamma_i) = 1$, so $g_t$ outputs $1$ under both $v_0[r/0]$ and $v_0[r/1]$. Because no subtree off the path $g_t, \dots, g_d$ contains $r$, induction up the path forces $v_0[r/0](\psi) = v_0[r/1](\psi)$, contradicting $0 \ne 1$. Thus $v(\gamma_i) \le v_0(\gamma_i) = 0$, proving $\gamma_i \models \tilde{\delta}'$.

Now set $\alpha := \bigvee_{i=1}^{\ell} \gamma_i$ (taking $\bot$ if $\ell = 0$) and $\beta := \bigwedge_{j=1}^{m} \sigma_j$ (taking $\top$ if $m = 0$). For any assignment $v$:
- If $v(\alpha) = 1$, then some $v(\gamma_i) = 1$, so $v(\tilde{\delta}') = 1$, hence $v(\Psi_0) = 1 = v(\psi)$.
- If $v(\alpha) = 0$, then every $\lor$-sibling $\gamma_i$ evaluates to $0$, so every $\lor$-gate on the path passes through its path child while every $\land$-gate conjoins $\sigma_j$, giving $v(\psi) = v(r \land \beta)$.

Thus $\psi \equiv \alpha \lor (r \land \beta)$. Because $\gamma_1, \dots, \gamma_\ell, \sigma_1, \dots, \sigma_m$ partition all leaves of $\psi$ except $r$, we have $\mathrm{size}_w(\alpha) + M + \mathrm{size}_w(\beta) = \mathrm{size}_w(\psi)$.

Setting $r = 0$ in $\alpha \lor (r \land \beta) \equiv \Psi_0$ gives $\alpha \equiv \tilde{\delta}'$. Since $\tilde{\delta}'$ is satisfiable (e.g., by Lemma 6, Case 1), $\alpha \not\equiv \bot$, so $\ell \ge 1$ and $\alpha$ is constant-free NNF. Setting $r = 1$ gives
$$\tilde{\delta}' \lor \beta \;\equiv\; \alpha \lor \beta \;\equiv\; \tilde{\delta}' \lor \neg q \lor \bigvee_{i \in I_0} \neg p_i \;\equiv\; \eta' \lor \neg q,$$
where the last equivalence is Lemma 5(1) applied to the explicit cover $I_0$ (from Lemma 4(1)). Finally, restricting $\tilde{\delta}' \lor \beta \equiv \eta' \lor \neg q$ to $p_1 = \dots = p_{n'} = 1$ makes $\tilde{\delta}' = 0$ and $\eta' = 0$, leaving $\beta|_{p_1 = \dots = p_{n'} = 1} \equiv \neg q$. Hence $\beta \not\equiv \top$ (so $m \ge 1$ and $\beta$ is constant-free NNF) and $\neg q$ must occur in $\beta$. Because $q$ occurs only once in $\psi$ and the leaves of $\alpha$ and $\beta$ are disjoint, $q$ does not occur in $\alpha$. $\square$

### Proof of the Main Theorem

We show that the given `∀∃-3SAT` instance is `YES` if and only if $\Psi_0^w \in \mathrm{MINIMAL}$. By Lemmas 3 and 4(2), the `∀∃-3SAT` instance is `NO` if and only if there exists a subset $I' \subseteq \{1, \dots, n'\}$ with $|I'| \le k' = |I_0| - 1$ such that $\bigvee_{i \in I'} \theta'_i \equiv \top$.

**Case 1 (`∀∃-3SAT` is `NO` $\implies \Psi_0^w \notin \mathrm{MINIMAL}$).**
Let $I' \subseteq \{1, \dots, n'\}$ satisfy $|I'| \le k' = |I_0| - 1$ and $\bigvee_{i \in I'} \theta'_i \equiv \top$. Define the constant-free NNF formula
$$\Psi_{\mathrm{small}} := \tilde{\delta}' \;\lor\; \Biggl(r \land \biggl(\neg q \lor \bigvee_{i \in I'} \neg p_i\biggr)\Biggr).$$
Applying Lemma 5(1) to both $I'$ and $I_0$ yields
$$\tilde{\delta}' \lor \bigvee_{i \in I'} \neg p_i \;\equiv\; \eta' \;\equiv\; \tilde{\delta}' \lor \bigvee_{i \in I_0} \neg p_i.$$
When $r = 0$, both $\Psi_{\mathrm{small}}$ and $\Psi_0$ equal $\tilde{\delta}'$; when $r = 1$, both equal $\eta' \lor \neg q$. Therefore $\Psi_{\mathrm{small}} \equiv \Psi_0$, and consequently $\Psi_{\mathrm{small}}^w \equiv \Psi_0^w$. Comparing sizes:
$$|\Psi_{\mathrm{small}}^w| = \mathrm{size}_w(\Psi_{\mathrm{small}}) = 2M + 2n' + |I'| + B \le 2M + 2n' + (|I_0| - 1) + B = |\Psi_0^w| - 1 < |\Psi_0^w|.$$
Hence $\Psi_0^w \notin \mathrm{MINIMAL}$. (Note also that $\Psi_{\mathrm{small}}^w$ has alternation depth $6$, just like $\Psi_0^w$.)

**Case 2 (`∀∃-3SAT` is `YES` $\implies \Psi_0^w \in \mathrm{MINIMAL}$).**
In this case, no subset $I' \subseteq \{1, \dots, n'\}$ of size at most $k' = |I_0| - 1$ satisfies $\bigvee_{i \in I'} \theta'_i \equiv \top$. Suppose for contradiction that $\Psi_0^w \notin \mathrm{MINIMAL}$, i.e., $L(\Psi_0^w) < |\Psi_0^w| = 3M - 1$. By Lemma 1, $L_w(\Psi_0) = L(\Psi_0^w) < 3M - 1$, so there exists a formula $\psi \equiv \Psi_0$ with $\mathrm{size}_w(\psi) < 3M - 1$. Normalize $\psi$ (as in Section 1) to a constant-free NNF formula over $\Psi$ without increasing $\mathrm{size}_w(\psi)$.

By Lemma 7, there exist constant-free NNF formulas $\alpha, \beta \in \mathrm{PL}[\Psi \setminus \{r\}]$ such that:
- $\mathrm{size}_w(\alpha) + M + \mathrm{size}_w(\beta) = \mathrm{size}_w(\psi) < 3M - 1 = 2M + 2n' + |I_0| + B$;
- $\alpha \equiv \tilde{\delta}'$ and $\tilde{\delta}' \lor \beta \equiv \eta' \lor \neg q$;
- $\neg q$ occurs in $\beta$, and $q$ does not occur in $\alpha$.

Since neither $r$ nor $q$ occurs in $\alpha$, every variable occurring in $\alpha$ belongs to $V_{\delta}$ and has weight $1$. Because $\alpha$ is NNF and $\alpha \equiv \tilde{\delta}'$, Lemma 6 yields
$$\mathrm{size}_w(\alpha) = |\alpha| \ge 2n' + B.$$
Let $J := \{i \in \{1, \dots, n'\} : p_i \text{ occurs in } \beta\}$ (positively or negatively). Since $\beta$ contains $\neg q$ (weight $M$) and at least one occurrence of $p_i$ (weight $1$) for each $i \in J$,
$$\mathrm{size}_w(\beta) \ge M + |J|.$$
Combining these bounds gives
$$2M + 2n' + |J| + B \le \mathrm{size}_w(\alpha) + M + \mathrm{size}_w(\beta) = \mathrm{size}_w(\psi) < 2M + 2n' + |I_0| + B,$$
so $|J| < |I_0| = k' + 1$, i.e., $|J| \le k'$.

By Lemma 4(1), $|J| \le k' < n'$, and by our hypothesis that no subset of size $\le k'$ covers $\top$, we have $\bigvee_{j \in J} \theta'_j \not\equiv \top$. Apply Lemma 5(2) to $J$: there exists an assignment $v : V_{\delta} \to \{0,1\}$ with $v(p_j) = 1$ for all $j \in J$, $v(p_i) = 0$ for all $i \notin J$, and $v(\tilde{\delta}') = 0$. Extend $v$ to $\Psi \setminus \{r\}$ by setting $v(q) := 1$. Because $|J| < n'$, there exists some $i_0 \notin J$ with $v(p_{i_0}) = 0$, so $v(\eta') = 1$ and $v(\eta' \lor \neg q) = 1$. Since $\tilde{\delta}' \lor \beta \equiv \eta' \lor \neg q$ and $v(\tilde{\delta}') = 0$, we must have $v(\beta) = 1$.

Finally, define $v'$ from $v$ by setting $v'(p_i) := 1$ for all $i \notin J$ while keeping all other variables unchanged. Because no variable $p_i$ with $i \notin J$ occurs in $\beta$, we have $v'(\beta) = v(\beta) = 1$, and therefore $v'(\tilde{\delta}' \lor \beta) = 1$. On the other hand, $v'(p_i) = 1$ for all $i \in \{1, \dots, n'\}$ and $v'(q) = 1$, so $v'(\eta' \lor \neg q) = 0 \lor 0 = 0$, contradicting $\tilde{\delta}' \lor \beta \equiv \eta' \lor \neg q$.

Therefore $L(\Psi_0^w) = |\Psi_0^w|$, so $\Psi_0^w \in \mathrm{MINIMAL}$ (and in particular no smaller equivalent formula of any depth exists, yielding the fixed-depth `MINIMAL`$_d$ corollary for every $d \ge 6$, including degenerate inputs $x_1$ and $x_1 \land x_1$). Together with Section 1, this proves that `MINIMAL` is $\mathsf{\Pi_2^p}$-complete under polynomial-time many-one reductions. $\square$

---

## References

- A. R. Meyer and L. J. Stockmeyer, *"The equivalence problem for regular expressions with squaring requires exponential space,"* Proc. 13th Annual Symposium on Switching and Automata Theory (SWAT), pp. 125–129, 1972.
- L. J. Stockmeyer, *"The polynomial-time hierarchy,"* Theoretical Computer Science 3(1):1–22, 1976.
- C. Wrathall, *"Complete sets and the polynomial-time hierarchy,"* Theoretical Computer Science 3(1):23–33, 1976.
- E. Hemaspaandra and G. Wechsung, *"The minimization problem for Boolean formulas,"* SIAM J. Comput. 31(6):1948–1958, 2002 (FOCS 1997).
- M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium,"* October 5, 2008 (`[*O3]` MINIMAL, p. 29; `[L1]` `∀∃-3SAT`, p. 2; `[*SP1]` `SSC`, p. 16).
- D. Buchfuhrer and C. Umans, *"The complexity of Boolean formula minimization,"* J. Comput. System Sci. 77(1):142–153, 2011 (ICALP 2008).
- R. Jaakkola, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions,"* `arXiv:2610.34516v1`, October 25, 2026.

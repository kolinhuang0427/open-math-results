# Many-One $\Sigma_2^p$-Completeness of Minimum Equivalent Expression over $\{\lor, \land, \neg, \to\}$ (`phcom [*O2]`)

## 1. Exact Problem Statement and Scope

From Schaefer and Umans, *Completeness in the Polynomial-Time Hierarchy: A Compendium* (Oct 5, 2008, `phcom.pdf`), Section 4, Open Problem `[*O2]` (p. 28) and Section 2.1, `[*L22]` (pp. 8–9):

- **Signature:** Well-formed Boolean formulas over $\Sigma_{\to} = \{\lor, \land, \neg, \to\}$, either constant-free (no $\top, \bot$) or with constants $\{\top, \bot\}$.
- **Formula counts:** For any formula $\psi$ over $\Sigma_{\to}$ (or $\Sigma_{\to} \cup \{\top, \bot\}$), viewed as a syntax tree:
  - $L(\psi)$: number of leaf occurrences of propositional variables;
  - $C(\psi)$: number of leaf occurrences of constants $\top, \bot$ ($C(\psi) = 0$ in the constant-free grammar);
  - $U(\psi)$: number of unary $\neg$-nodes;
  - $B(\psi)$: number of binary nodes ($\lor, \land, \to$).
  Note that every syntax tree satisfies $B(\psi) = L(\psi) + C(\psi) - 1$.
- **Size measures covered simultaneously:**
  1. **Uniform linear measure** $\mathrm{size}_{\alpha,\alpha_0,\beta,\gamma}(\psi) := \alpha L(\psi) + \alpha_0 C(\psi) + \beta U(\psi) + \gamma B(\psi)$, for any fixed integers $\alpha, \alpha_0, \beta, \gamma \ge 0$ with $\alpha + \gamma \ge 1$. This includes:
     - literal-occurrence size `phcom.pdf` verbatim: $(1, 0, 0, 0)$;
     - AST node count / Polish prefix / postfix length: $(1, 1, 1, 1)$;
     - connective / gate count: $(0, 0, 1, 1)$;
     - fully parenthesized infix length: $(1, 1, 1, 3)$ (or $(1, 1, 3, 3)$ if negations are parenthesized);
     - fixed-width variable encoding length: $(\ell, \ell_0, 1, 1)$ for any fixed $\ell \ge 1, \ell_0 \ge 0$.
  2. **Minimal-precedence infix length** $\mathrm{size}_{\mathrm{infix}}(\psi) := L(\psi) + C(\psi) + U(\psi) + B(\psi) + P_{\min}(\psi)$, where $P_{\min}(\psi)$ is the minimum number of parentheses needed to serialize $\psi$ under standard precedence $\neg > \land > \lor > \to$ with left-associative binary connectives (equivalently, minimum-length infix string over $\Sigma_{\to}$ using variables, connectives, and parentheses).
- **Decision problem $\mathrm{MEE}_{\to}$:** Given a formula $\phi$ over $\Sigma_{\to}$ (or $\Sigma_{\to} \cup \{\top, \bot\}$) and an integer $k \ge 0$, is there a formula $\psi$ over the same signature such that $\psi \equiv \phi$ and $\mathrm{size}(\psi) \le k$ (or $< k$)?

> **Credit and relation to prior work.** This proof directly adapts the reduction template of Reijo Jaakkola, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"* (`arXiv:2610.34516v1`, Oct 25, 2026), which proved many-one $\Sigma_2^p$-completeness for signature $\{\lor, \land, \neg\}$ under literal-occurrence size $L(\psi)$ (building on Buchfuhrer–Umans, *JCSS* 77(1):142–153, 2011). Under literal-occurrence size $(1,0,0,0)$ alone, replacing each $A \to B$ by $\neg A \lor B$ preserves $L$ identically, so `[*O2]` for $L$ follows immediately from `arXiv:2610.34516v1`. When $\beta > 0$ or $\gamma > 0$ (or parentheses are counted), $A \to B$ is strictly cheaper than $\neg A \lor B$ (by $\beta$ negation cost, or up to $\beta + 2$ with parentheses), so that translation does not preserve size. The proof below handles $\to$, $\beta > 0$, $\gamma > 0$, $P_{\min}$, optional constants $\top, \bot$, and strict `< k` vs `<= k` thresholds uniformly and self-containedly.

---

## 2. Main Theorem

**Theorem 1.** *For every uniform linear measure $\mathrm{size}_{\alpha,\alpha_0,\beta,\gamma}$ (with fixed integers $\alpha, \alpha_0, \beta, \gamma \ge 0$, $\alpha + \gamma \ge 1$) and for minimal-precedence infix length $\mathrm{size}_{\mathrm{infix}}$ — both with and without constants $\{\top, \bot\}$, and for both $\le k$ and $< k$ — the problem $\mathrm{MEE}_{\to}$ is $\Sigma_2^p$-complete under polynomial-time many-one reductions.*

*(Note: For the strict-inequality variant $\mathrm{size}(\psi) < k$, simply replace the output threshold $K$ by $K + 1$, since all size measures are integer-valued. Below we prove the $\le k$ variant.)*

---

## 3. Membership in $\Sigma_2^p$

Let $(\phi, k)$ be an instance of $\mathrm{MEE}_{\to}$ with variable set $V = \mathrm{var}(\phi)$.
- If $\mathrm{size}(\phi) \le k$, accept immediately.
- Otherwise $k < \mathrm{size}(\phi)$. We claim that if there exists a formula $\psi$ (over the allowed signature) with $\psi \equiv \phi$ and $\mathrm{size}(\psi) \le k$, then there exists a witness $\psi'$ of bit-length $\mathrm{poly}(|\phi|)$ with $\psi' \equiv \phi$ and $\mathrm{size}(\psi') \le k$:
  - **First, remove irrelevant variables:** If $V \ne \emptyset$, pick any fixed $x \in V$ and replace every variable $z \notin V$ occurring in $\psi$ by $x$; since $\phi$ does not depend on $z$, for every assignment $v$ to $V$, extending $v$ by $v(z) = v(x)$ gives $v(\psi') = v(\phi)$, with identical syntax tree ($L, C, U, B, P_{\min}$ all unchanged, for both constant-free and constants-allowed grammars). If $V = \emptyset$ (constants-allowed only), $\phi$ evaluates in polynomial time to a constant $c \in \{\top, \bot\}$; collapsing all variables in any witness $\psi \equiv c$ to a single variable $z_0$ preserves size, so decide directly in $O(1)$ time by comparing $k$ to the minimum constant-formula size (for $\mathrm{size}_{\alpha,\alpha_0,\beta,\gamma}$: $s_\top = \min(\alpha_0, 2\alpha + \gamma)$ via $\top$ or $z_0 \to z_0$, and $s_\bot = \min(\alpha_0, 2\alpha + \beta + \gamma)$ via $\bot$ or $z_0 \land \neg z_0$; for $\mathrm{size}_{\mathrm{infix}}$: $s_\top = s_\bot = 1$ via $\top, \bot$).
  - **Second, bound the number of $\neg$-nodes:**
    - If $\beta > 0$ and $\gamma > 0$ (which includes $\mathrm{size}_{\mathrm{infix}}$), then $U(\psi') \le \lfloor k/\beta \rfloor \le k$, $L(\psi') \le \lfloor (k + \gamma)/(\alpha + \gamma) \rfloor \le k + 1$, $C(\psi') \le \lfloor (k + \gamma)/(\alpha_0 + \gamma) \rfloor \le k + 1$, and $B(\psi') = L(\psi') + C(\psi') - 1 \le 2k + 1$.
    - If $\beta > 0$ and $\gamma = 0$ (so $\alpha \ge 1$): then $L(\psi') \le \lfloor k/\alpha \rfloor \le k$. If constants are disallowed ($C = 0$) or $\alpha_0 > 0$, then also $C(\psi') \le k$, $U(\psi') \le k$, and $B(\psi') = L(\psi') + C(\psi') - 1 \le 2k$. If constants are allowed and $\alpha_0 = 0$, eliminate all $\to$ via $\neg A \lor B$, push $\neg$ to leaves (NNF), and eliminate all constants $\top, \bot$ (leaving a single constant of size $0$ if $\phi$ is constant, or a constant-free NNF $\{\lor, \land, \neg\}$-formula $\psi'' \equiv \phi$ with $L(\psi'') \le L(\psi') \le k$ and $U(\psi'') \le L(\psi'')$), and finally replace every negative literal $\neg x$ by $x \to \bot$; this produces a $\Sigma_{\to} \cup \{\top, \bot\}$-formula equivalent to $\phi$ with $U = 0$, $C \le L(\psi'') \le k$, $B = L + C - 1 \le 2k$, and $\mathrm{size}_{\alpha,0,\beta,0} = \alpha L(\psi'') \le k$.
    - If $\beta = 0$ (so $\alpha + \gamma \ge 1$), eliminating every $A \to B$ via $\neg A \lor B$, pushing all $\neg$ to leaves (NNF), and eliminating all constants $\top, \bot$ yields a formula $\psi'' \equiv \phi$ with $U(\psi'') \le L(\psi'') + C(\psi'')$. If $\psi''$ is non-constant, then $C(\psi'') = 0$, $L(\psi'') \le L(\psi') \le k + 1$, $B(\psi'') = L(\psi'') - 1 \le B(\psi')$, and $\mathrm{size}(\psi'') \le \mathrm{size}(\psi') \le k$. If $\psi''$ is a single constant ($\top$ or $\bot$), then either $C(\psi') \ge 1$ (so $\mathrm{size}(\psi'') = \alpha_0 \le \mathrm{size}(\psi') \le k$) or $C(\psi') = 0$ (so $L(\psi') \ge 2$ and $B(\psi') \ge 1$ since no 1-variable formula is constant, hence $x \lor \neg x$ or $x \land \neg x$ for any $x \in V$ has size $2\alpha + \gamma \le \mathrm{size}(\psi') \le k$).
- In every case, the existential witness $\psi'$ has $O(k)$ syntax-tree nodes over $V$, so bit-length $O(k \log(|V| + 2)) = \mathrm{poly}(|\phi|)$.
- Verifying $\mathrm{size}(\psi') \le k$ takes polynomial time, and verifying $\forall v : V \to \{0,1\},\; v(\psi') = v(\phi)$ lies in $\mathsf{coNP}$.
- Hence $\mathrm{MEE}_{\to} \in \Sigma_2^p$.

---

## 4. $\Sigma_2^p$-Hardness under Polynomial-Time Many-One Reductions

We reduce from **Succinct Set Cover (`SSC`)**, proved $\Sigma_2^p$-complete under polynomial-time many-one reductions by Umans (FOCS 1999, `doi:10.1109/SFFCS.1999.814619`):

- **Input:** Satisfiable 3-DNF formulas $\theta_1, \dots, \theta_n$ over variable set $\Phi$ such that $\bigvee_{i=1}^n \theta_i \equiv \top$, and an integer $1 \le k < n$. (Note $n \ge 2$.)
- **Question:** Is there a subset $I \subseteq \{1, \dots, n\}$ with $|I| \le k$ such that $\bigvee_{i \in I} \theta_i \equiv \top$?

### 4.1 Preprocessing

In each 3-DNF $\theta_i$ (over $\{\lor, \land, \neg\}$ in NNF, optionally with $\top, \bot$):
1. Within each conjunctive term, remove $\top$ literals and duplicate literals; delete any term containing $\bot$ or a complementary pair $x, \neg x$.
2. If some $\theta_i$ contains an empty term (i.e., $\theta_i \equiv \top$), then since $k \ge 1$, $I = \{i\}$ is a cover of size $1 \le k$; output the fixed YES instance $(x, \mathrm{size}(x))$ for a single variable $x$.
3. Otherwise (since each $\theta_i$ is satisfiable), every $\theta_i$ is a nonempty disjunction of nonempty conjunctions of $1$ to $3$ literals over $\Phi$, with no constants $\top, \bot$. In particular, $L(\theta_i) \ge 1$ and $U(\theta_i) \le L(\theta_i)$.

Let
$$b := \sum_{i=1}^n L(\theta_i) \ge n \ge 2.$$

### 4.2 Parameters and Reduction

Define the negation/parenthesis overhead bound $E$ as follows:
- For uniform linear measure $\mathrm{size}_{\alpha,\alpha_0,\beta,\gamma}$ (with $\alpha, \alpha_0, \beta, \gamma \ge 0$ and $\alpha + \gamma \ge 1$):
  $$E := \beta(b + 2), \qquad b' := b + \left\lfloor \frac{E}{\alpha + \gamma} \right\rfloor.$$
- For minimal-precedence infix length $\mathrm{size}_{\mathrm{infix}}$ (take $\alpha = \gamma = 1$, $\beta = 1$):
  $$E := (b + 2) + (2n + 6) = b + 2n + 8, \qquad b' := b + \left\lfloor \frac{E}{2} \right\rfloor.$$

Set
$$W := b' + 1, \qquad M := (3n + 1)W,$$
$$K := (\alpha + \gamma)\bigl(2M + (2n + k)W + b\bigr) - \gamma + E.$$

Note that $b' = O(n + b)$, $W = O(n + b)$, $M = O(n(n + b))$, and $K = O(n(n + b))$ (for fixed measure parameters $\alpha, \alpha_0, \beta, \gamma$), all polynomial in the input size.

Introduce fresh pairwise distinct variables:
- for each $i \in \{1, \dots, n\}$, a block $S_{p_i} = \{p_{i,1}, \dots, p_{i,W}\}$ of $W$ variables;
- a block $S_q = \{q_1, \dots, q_M\}$ of $M$ variables;
- a block $S_r = \{r_1, \dots, r_M\}$ of $M$ variables;
- for each $x \in \Phi$, let $S_x = \{x\}$ (weight $w(x) = 1$).

Let $\Psi := \Phi \cup \{p_1, \dots, p_n, q, r\}$, with weight function $w(x) = 1$ ($x \in \Phi$), $w(p_i) = W$, and $w(q) = w(r) = M$. For any variable $s \in \Psi$, write $s^w := \bigwedge_{t \in S_s} t$.

Define the constant-free $\Sigma_{\to}$-formula $\phi^w$ by:
$$\eta^w := \neg\Bigl(\bigwedge_{i=1}^n p_i^w\Bigr), \qquad \tau^w := \bigvee_{i=1}^n (p_i^w \land \theta_i), \qquad \delta^w := \eta^w \land \tau^w,$$
$$\phi^w := \delta^w \lor \bigl(r^w \land (q^w \to \eta^w)\bigr).$$
(Note that $\phi^w$ is equivalent to $\phi^w_{\mathrm{base}}$ where $\phi \in \mathrm{PL}[\Psi]$ is $\phi := \delta \lor (r \land (\neg q \lor \eta))$ with $\eta := \bigvee_{i=1}^n \neg p_i$, $\tau := \bigvee_{i=1}^n (p_i \land \theta_i)$, $\delta := \eta \land \tau$, because $\neg(\bigwedge_{i=1}^n p_i^w) \equiv \bigvee_{i=1}^n \neg p_i^w$ and $q^w \to \eta^w \equiv \neg q^w \lor \eta^w$.)

The reduction outputs $(\phi^w, K)$. Clearly $\phi^w$ is constant-free, lies in $\Sigma_{\to}$, and is constructed in polynomial time.

*(Also define the base parameter $K' := \lfloor (K + \gamma)/(\alpha + \gamma) \rfloor = 2M + (2n + k)W + b'$.)*

---

### 4.3 Helper Lemma (Unweighted-to-Weighted Lower Bound)

**Lemma 1.** *Let $\chi$ be any formula over $\Sigma_{\to} \cup \{\top, \bot\}$ such that $\chi \equiv \phi^w$. Then there exists a constant-free negation-normal-form (NNF) formula $\psi \in \mathrm{PL}[\Psi]$ over $\{\lor, \land, \neg\}$ such that $\psi \equiv \phi$ and $\mathrm{size}_w(\psi) \le L(\chi)$, where $\mathrm{size}_w$ sums $w(s)$ over all leaf occurrences of $s \in \Psi$ (and counts $\neg, \land, \lor$ as $0$).*

*Proof.*
1. For every variable $z \notin \bigcup_{s \in \Psi} S_s$ appearing in $\chi$, substitute $z \mapsto \top$. Since $\phi^w$ does not depend on $z$, equivalence to $\phi^w$ is preserved and $L$ does not increase.
2. Recursively replace every subformula $A \to B$ by $\neg A \lor B$. This preserves logical equivalence and preserves $L$ exactly (each subformula $A$ and $B$ occurs once on both sides).
3. Push all negations to leaves using De Morgan's laws ($\neg(A \land B) \equiv \neg A \lor \neg B$, $\neg(A \lor B) \equiv \neg A \land \neg B$), double-negation elimination ($\neg\neg A \equiv A$), and constant negation ($\neg\top \equiv \bot$, $\neg\bot \equiv \top$). This yields an NNF formula $\chi_1$ over $\{\lor, \land, \neg, \top, \bot\}$ with $\chi_1 \equiv \phi^w$ and $L(\chi_1) \le L(\chi)$.
4. For each $s \in \Psi$, choose a variable $t^*(s) \in S_s$ minimizing the number of leaf occurrences $\mathrm{occ}_{\chi_1}(t)$ among $t \in S_s$. Obtain $\psi_0$ from $\chi_1$ by replacing $t^*(s) \mapsto s$ and every $t \in S_s \setminus \{t^*(s)\} \mapsto \top$.
   - *Equivalence:* Given any assignment $v : \Psi \to \{0,1\}$, define $\hat{v}$ on $\bigcup_{s \in \Psi} S_s$ by $\hat{v}(t^*(s)) = v(s)$ and $\hat{v}(t) = 1$ for $t \in S_s \setminus \{t^*(s)\}$. Then $\hat{v}(s^w) = v(s)$ for every $s \in \Psi$, so $v(\psi_0) = \hat{v}(\chi_1) = \hat{v}(\phi^w) = v(\phi)$. Hence $\psi_0 \equiv \phi$.
   - *Weighted size:* Since $|S_s| = w(s)$ and $\mathrm{occ}_{\chi_1}(t^*(s)) = \min_{t \in S_s} \mathrm{occ}_{\chi_1}(t)$,
     $$\mathrm{size}_w(\psi_0) = \sum_{s \in \Psi} w(s)\,\mathrm{occ}_{\chi_1}(t^*(s)) \le \sum_{s \in \Psi} \sum_{t \in S_s} \mathrm{occ}_{\chi_1}(t) = L(\chi_1) \le L(\chi).$$
5. Eliminate all constants $\top, \bot$ from $\psi_0$ using $\neg\top \equiv \bot$, $\neg\bot \equiv \top$, $\top \land A \equiv A$, $A \land \top \equiv A$, $\bot \land A \equiv \bot$, $A \land \bot \equiv \bot$, $\top \lor A \equiv \top$, $A \lor \top \equiv \top$, $\bot \lor A \equiv A$, $A \lor \bot \equiv A$ (each step strictly reduces node count and cannot increase $\mathrm{size}_w$). Note that $\phi$ is non-constant: any assignment with $p_1 = \dots = p_n = 1, q = 1$ evaluates $\phi$ to $0$, whereas any assignment with $p_1 = \dots = p_n = 1, q = 0, r = 1$ evaluates $\phi$ to $1$. Therefore elimination terminates at a constant-free NNF formula $\psi \in \mathrm{PL}[\Psi]$ over $\{\lor, \land, \neg\}$ with $\psi \equiv \phi$ and $\mathrm{size}_w(\psi) \le \mathrm{size}_w(\psi_0) \le L(\chi)$. $\square$

---

### 4.4 Forward Direction ($\text{YES} \implies \mathrm{size}(\psi_I^w) \le K$)

Suppose $I \subseteq \{1, \dots, n\}$ satisfies $|I| \le k$ and $\bigvee_{i \in I} \theta_i \equiv \top$. (Necessarily $I \ne \emptyset$.) Consider the constant-free $\Sigma_{\to}$-formula (in fact using only $\{\lor, \land, \neg\}$):
$$\psi_I^w := \delta^w \lor \Bigl(r^w \land \neg\Bigl(q^w \land \bigwedge_{i \in I} p_i^w\Bigr)\Bigr).$$

**Equivalence ($\psi_I^w \equiv \phi^w$):** Since $\psi_I^w$ and $\phi^w$ are obtained from $\psi_I := \delta \lor (r \land (\neg q \lor \bigvee_{i \in I} \neg p_i))$ and $\phi := \delta \lor (r \land (\neg q \lor \eta))$ by substituting $s \mapsto s^w$ and applying De Morgan's law / definition of $\to$, it suffices to show $\psi_I \equiv \phi$.
- ($\psi_I \models \phi$): Clearly $\bigvee_{i \in I} \neg p_i \models \bigvee_{i=1}^n \neg p_i = \eta$, so $\psi_I \models \phi$.
- ($\phi \models \psi_I$): Let $v$ satisfy $v(\phi) = 1$. If $v(\delta) = 1$, then $v(\psi_I) = 1$. Otherwise $v(\delta) = 0$, so $v(r) = 1$ and $v(\neg q \lor \eta) = 1$. If $v(q) = 0$, then $v(\psi_I) = 1$. If $v(q) = 1$, then $v(\eta) = 1$; since $v(\delta) = v(\eta \land \tau) = 0$, we get $v(\tau) = 0$, hence $v(p_i \land \theta_i) = 0$ for all $i \in \{1, \dots, n\}$. Because $\bigvee_{i \in I} \theta_i \equiv \top$, some $i \in I$ satisfies $v(\theta_i) = 1$, forcing $v(p_i) = 0$. Together with $v(r) = 1$, this yields $v(\psi_I) = 1$.

**Size bound ($\mathrm{size}(\psi_I^w) \le K$):**
- *Variable occurrences:* $L(\psi_I^w) = \underbrace{nW}_{\eta^w} + \underbrace{(nW + b)}_{\tau^w} + \underbrace{M}_{r^w} + \underbrace{M}_{q^w} + \underbrace{|I|W}_{\bigwedge_{i \in I} p_i^w} = 2M + (2n + |I|)W + b \le 2M + (2n + k)W + b$.
- *Constants:* $C(\psi_I^w) = 0$.
- *Binary connectives:* $B(\psi_I^w) = L(\psi_I^w) - 1$.
- *Negations:* $\eta^w$ has $1$ negation, $\neg(q^w \land \bigwedge_{i \in I} p_i^w)$ has $1$ negation, and $\tau^w$ has $\sum_{i=1}^n U(\theta_i) \le \sum_{i=1}^n L(\theta_i) = b$ negations (all $\theta_i$ are constant-free 3-DNFs in NNF). Hence $U(\psi_I^w) \le b + 2$.
- *Uniform linear measure:*
  $$\mathrm{size}_{\alpha,\alpha_0,\beta,\gamma}(\psi_I^w) = (\alpha + \gamma) L(\psi_I^w) - \gamma + \beta U(\psi_I^w) \le (\alpha + \gamma)\bigl(2M + (2n + k)W + b\bigr) - \gamma + \beta(b + 2) = K.$$
- *Minimal-precedence infix length:* Build all multi-way $\land$ and $\lor$ chains in $\psi_I^w$ as left-associated binary trees (so `a ∧ b ∧ c` parses without inner parentheses) and serialize under precedence $\neg > \land > \lor > \to$ (if binary connectives are right-associative instead, right-associate the chains for the same bound):
  - $\eta^w = \neg(p_{1,1} \land \dots \land p_{n,W})$ uses $2$ parentheses;
  - $\tau^w = \bigvee_{i=1}^n (p_i^w \land \tilde{\theta}_i)$, where $\tilde{\theta}_i$ is $(\theta_i)$ if $\theta_i$ has $\ge 2$ disjuncts ($2$ parentheses) and $\theta_i$ otherwise ($0$ parentheses); inside each $\theta_i$, conjunctions of literals bind tighter than $\lor$, so $0$ inner parentheses are needed. Thus $\tau^w$ uses at most $2n$ parentheses;
  - $\delta^w = \eta^w \land (\tau^w)$ uses $2$ extra parentheses (around $\tau^w$, since $\eta^w$ starts with $\neg$ which binds tighter than $\land$);
  - $\mu_I^w = \neg(q_1 \land \dots \land q_M \land \bigwedge_{i \in I} p_i^w)$ uses $2$ parentheses;
  - $\psi_I^w = \delta^w \lor r_1 \land \dots \land r_M \land \mu_I^w$ uses $0$ extra parentheses (since $\land$ binds tighter than $\lor$).
  Hence $P_{\min}(\psi_I^w) \le 2 + 2n + 2 + 2 = 2n + 6$, so
  $$\mathrm{size}_{\mathrm{infix}}(\psi_I^w) = 2L(\psi_I^w) - 1 + U(\psi_I^w) + P_{\min}(\psi_I^w) \le 2\bigl(2M + (2n + k)W + b\bigr) - 1 + (b + 2) + (2n + 6) = K.$$

---

### 4.5 Reverse Direction ($\mathrm{size}(\chi) \le K \implies \text{YES}$)

Suppose there exists a formula $\chi$ over $\Sigma_{\to}$ (or $\Sigma_{\to} \cup \{\top, \bot\}$) with $\chi \equiv \phi^w$ and $\mathrm{size}(\chi) \le K$.

For both the uniform linear measure and $\mathrm{size}_{\mathrm{infix}}$ (where $\alpha = \gamma = 1$, $\beta = 1$, and $P_{\min}(\chi) \ge 0$), since $B(\chi) = L(\chi) + C(\chi) - 1 \ge L(\chi) - 1$ and $\alpha, \alpha_0, \beta, \gamma \ge 0$, we have:
$$(\alpha + \gamma) L(\chi) - \gamma \le \mathrm{size}(\chi) \le K.$$
Since $\alpha + \gamma \ge 1$, taking integer floors yields:
$$L(\chi) \le \left\lfloor \frac{K + \gamma}{\alpha + \gamma} \right\rfloor = 2M + (2n + k)W + b + \left\lfloor \frac{E}{\alpha + \gamma} \right\rfloor = 2M + (2n + k)W + b' = K'.$$

By Lemma 1, there exists a constant-free NNF formula $\psi \in \mathrm{PL}[\Psi]$ over $\{\lor, \land, \neg\}$ such that $\psi \equiv \phi$ and
$$\mathrm{size}_w(\psi) \le L(\chi) \le K'.$$

Observe the two key arithmetic bounds (using $k \le n - 1$ and $b' = W - 1$):
1. $K' = 2M + (2n + k)W + W - 1 \le 2M + 3nW - 1 < 2M + (3n + 1)W = 3M$, hence **$w(q) = w(r) = M > K'/3$**.
2. $kW + b' = kW + W - 1 < (k + 1)W$, hence **$|J|W \le kW + b' \implies |J| \le k$**.

**Claim (Jaakkola `2610.34516v1`).** *The formula $\psi$ can be rewritten without increasing its $w$-size as $\alpha_{\mathrm{sub}} \lor (r \land \beta_{\mathrm{sub}})$ over $\{\lor, \land, \neg, \top, \bot\}$, where neither $\alpha_{\mathrm{sub}}$ nor $\beta_{\mathrm{sub}}$ contains $r$, $\alpha_{\mathrm{sub}} \equiv \delta$, and $\delta \lor \beta_{\mathrm{sub}} \equiv \eta \lor \neg q$.*

*(To avoid collision with the weight parameter $\alpha$, write $\alpha_{\mathrm{sub}}, \beta_{\mathrm{sub}}$.)*

*Proof of Claim.*
1. Setting $p_1 = \dots = p_n = 1$ reduces $\eta$ to $0$, hence $\delta$ to $0$, hence $\phi$ (and $\psi$) to $r \land \neg q$. Because $\psi$ is in NNF:
   - $q$ must occur **negatively** in $\psi$ (otherwise $\psi|_{p=1}$ would be monotone in $q$, contradicting $1 \to 0$ when $r = 1$ and $q : 0 \to 1$);
   - $r$ must occur **positively** in $\psi$ (otherwise $\psi|_{p=1}$ would be anti-monotone in $r$, contradicting $0 \to 1$ when $q = 0$ and $r : 0 \to 1$).
2. Thus $\psi$ has at least one occurrence of $q$ and at least one occurrence of $r$. If either $q$ or $r$ occurred at least twice, then $\mathrm{size}_w(\psi) \ge 3M > K'$, a contradiction. Therefore $q$ occurs **exactly once** (as literal $\neg q$) and $r$ occurs **exactly once** (as literal $r$).
3. Consider the unique path from the unique leaf $r$ to the root of the syntax tree of $\psi$. Because $\psi$ is in NNF and $r$ occurs positively, every internal node on this path is an $\lor$- or $\land$-node. Let $\gamma_1, \dots, \gamma_\ell$ be the sibling subformulas at the $\lor$-nodes on this path, and let $\sigma_1, \dots, \sigma_m$ be the sibling subformulas at the $\land$-nodes on this path. None of these subformulas contains $r$, and they partition all leaves of $\psi$ other than the unique leaf $r$.
4. **Show $\gamma_i \models \delta$ for every $i \in \{1, \dots, \ell\}$:** Suppose for contradiction that some assignment $v$ satisfies $v(\delta) = 0$ and $v(\gamma_i) = 1$. Let $v_0 := v[q/0]$. Since $q \notin \mathrm{var}(\delta)$, $v_0(\delta) = 0$. Since $q$ occurs only negatively in $\psi$ (hence only negatively in $\gamma_i$), changing $q$ from $1$ to $0$ cannot make $\gamma_i$ false, so $v_0(\gamma_i) = 1$. Because $\gamma_i$ is a sibling of the path at an $\lor$-node, $v_0(\gamma_i) = 1$ forces that $\lor$-node to evaluate to $1$ independently of the value of $r$; since $r$ occurs nowhere else in $\psi$, $v_0[r/0](\psi) = v_0[r/1](\psi)$. Yet $v_0[r/0](\phi) = 0$ and $v_0[r/1](\phi) = 0 \lor (1 \land (1 \lor v_0(\eta))) = 1$, contradicting $\psi \equiv \phi$.
5. Define $\alpha_{\mathrm{sub}} := \bigvee_{i=1}^\ell \gamma_i$ (or $\bot$ if $\ell = 0$) and $\beta_{\mathrm{sub}} := \bigwedge_{j=1}^m \sigma_j$ (or $\top$ if $m = 0$). Then:
   - *Equivalence $\psi \equiv \alpha_{\mathrm{sub}} \lor (r \land \beta_{\mathrm{sub}})$:* For any assignment $v$, if $v(\alpha_{\mathrm{sub}}) = 1$, then $v(\gamma_i) = 1$ for some $i$, so $v(\delta) = 1$ by step 4, hence $v(\psi) = v(\phi) = 1$. If $v(\alpha_{\mathrm{sub}}) = 0$, then every $\gamma_i$ is $0$, so every $\lor$-node on the path passes through its on-path child and every $\land$-node conjoins $\sigma_j$; by induction up the path, $v(\psi) = v(r \land \beta_{\mathrm{sub}})$.
   - *Size:* Since the subformulas $\gamma_1, \dots, \gamma_\ell, \sigma_1, \dots, \sigma_m$ are pairwise disjoint and contain every leaf of $\psi$ except $r$, $\mathrm{size}_w(\alpha_{\mathrm{sub}} \lor (r \land \beta_{\mathrm{sub}})) = \mathrm{size}_w(\psi) \le K'$.
   - *Substitutions:* Neither $\alpha_{\mathrm{sub}}$ nor $\beta_{\mathrm{sub}}$ contains $r$. Setting $r = 0$ yields $\alpha_{\mathrm{sub}} \equiv \phi|_{r=0} = \delta$. Setting $r = 1$ yields $\delta \lor \beta_{\mathrm{sub}} \equiv \alpha_{\mathrm{sub}} \lor \beta_{\mathrm{sub}} \equiv \phi|_{r=1} = \delta \lor \neg q \lor \eta \equiv \eta \lor \neg q$ (using $\delta = \eta \land \tau \models \eta$). $\square$

**Extracting a cover of size $\le k$:**
Let $J := \{i \in \{1, \dots, n\} : p_i \text{ occurs in } \beta_{\mathrm{sub}}\}$.

1. **Cardinality ($|J| \le k$):** Fix any $i \in \{1, \dots, n\}$. We verify that $\alpha_{\mathrm{sub}}$ contains at least two occurrences of $p_i$:
   - Since $\theta_i$ is satisfiable, pick $u : \Phi \to \{0,1\}$ with $u(\theta_i) = 1$, and extend to $v$ with $v(p_i) = 1$ and $v(p_j) = 0$ for all $j \ne i$ (nonempty since $n \ge 2$). Then $v(\delta) = 1$ while $v[p_i/0](\delta) = 0$ (since $\tau = 0$). Thus $\alpha_{\mathrm{sub}} \equiv \delta$ depends positively on $p_i$, so $p_i$ occurs positively in the NNF formula $\alpha_{\mathrm{sub}}$.
   - Pick any $j \ne i$ (using $n \ge 2$). Since $\theta_j$ is satisfiable, pick $u : \Phi \to \{0,1\}$ with $u(\theta_j) = 1$, and extend to $v$ with $v(p_i) = 0$ and $v(p_\ell) = 1$ for all $\ell \ne i$. Then $v(\delta) = 1$ (since $p_i = 0$ makes $\eta = 1$, and $p_j = 1, u(\theta_j) = 1$ makes $\tau = 1$) while $v[p_i/1](\delta) = 0$ (since $\eta = 0$). Thus $\alpha_{\mathrm{sub}} \equiv \delta$ depends negatively on $p_i$, so $p_i$ occurs negatively in the NNF formula $\alpha_{\mathrm{sub}}$.

   Hence $\alpha_{\mathrm{sub}}$ contains at least $2n$ occurrences of variables from $\{p_1, \dots, p_n\}$, and $\beta_{\mathrm{sub}}$ contains at least $|J|$ occurrences of variables from $\{p_1, \dots, p_n\}$. Together with the single occurrence of $r$ and the single occurrence of $q$ (both disjoint from $\{p_1, \dots, p_n\}$),
   $$2M + (2n + |J|)W \le \mathrm{size}_w(\alpha_{\mathrm{sub}} \lor (r \land \beta_{\mathrm{sub}})) \le K' = 2M + (2n + k)W + b'.$$
   Subtracting $2M + 2nW$ gives $|J|W \le kW + b' < (k + 1)W$, so $|J| \le k$.

2. **Coverage ($\bigvee_{j \in J} \theta_j \equiv \top$):** Suppose for contradiction that there exists $u : \Phi \to \{0,1\}$ such that $u(\theta_j) = 0$ for every $j \in J$. Extend $u$ to an assignment $v$ on $\Psi$ by setting $v(p_j) = 1$ for $j \in J$, $v(p_i) = 0$ for $i \notin J$, $v(q) = 1$, and $v(r) = 0$.
   - Since $|J| \le k < n$, there exists at least one $i \notin J$ with $v(p_i) = 0$, so $v(\eta) = 1$ and $v(\eta \lor \neg q) = 1$.
   - For every $j \in J$, $v(\theta_j) = 0$; for every $i \notin J$, $v(p_i) = 0$. Thus $v(p_\ell \land \theta_\ell) = 0$ for all $\ell \in \{1, \dots, n\}$, so $v(\tau) = 0$ and $v(\delta) = 0$.
   - Since $\delta \lor \beta_{\mathrm{sub}} \equiv \eta \lor \neg q$, we obtain $v(\beta_{\mathrm{sub}}) = 1$.
   - Now define $v'$ from $v$ by setting $v'(p_i) = 1$ for all $i \notin J$ (keeping $v'$ equal to $v$ on $\Phi$, $q$, $r$, and $\{p_j : j \in J\}$). No variable $p_i$ with $i \notin J$ occurs in $\beta_{\mathrm{sub}}$, so $v'(\beta_{\mathrm{sub}}) = v(\beta_{\mathrm{sub}}) = 1$, hence $v'(\delta \lor \beta_{\mathrm{sub}}) = 1$.
   - On the other hand, $v'(p_1) = \dots = v'(p_n) = 1$ and $v'(q) = 1$, so $v'(\eta \lor \neg q) = 0$, contradicting $\delta \lor \beta_{\mathrm{sub}} \equiv \eta \lor \neg q$.

Therefore $J \subseteq \{1, \dots, n\}$ is a cover of size at most $k$, so the `SSC` instance is a YES instance. $\blacksquare$

---

## 5. What Is Not Established

- Bounded-depth $\mathrm{MEE}_d$ under many-one reductions (for fixed $d \ge 3$, particularly $d = 3, 4$; note the reduction formula $\phi^w$ here has depth $5$ in $\{\lor, \land, \neg\}$).
- Signatures containing $\leftrightarrow$ (biconditional) or $\oplus$ (XOR), where eliminating the connective can duplicate subformulas.
- Non-uniform connective weights where $\gamma_\to < \min(\gamma_\land, \gamma_\lor)$.
- Lean formalization and independent peer review (this is a written proof verified by exact computation on finite cases via `verify.py`).

# Proof: Combined $\mathrm{CTL}^*$ Model-Checking on OCPs and SOCPs is $\mathrm{EXPSPACE}$-Complete

This resolves the open problem in Steen Vester, *"Model-checking Quantitative Alternating-time Temporal Logic on One-counter Game Models"* (`arXiv:1409.5681v1`, Section 5, Table 1 and L739; *ATVA 2015*, pp. 361–377, `doi:10.1007/978-3-319-24953-7_27`).

## Main Theorem

**Theorem.** The combined complexity of $\mathrm{CTL}^*$ model-checking is $\mathrm{EXPSPACE}$-complete for both non-succinct one-counter processes (OCPs) and succinct one-counter processes (SOCPs) under VASS semantics.

---

## 1. Preliminaries and Conventions

Let $\mathcal{A} = (S, R, \mathcal{P}, L)$ be an SOCP model with finite control states $S$, transitions $R \subseteq S \times \mathbb{Z} \times S$ (weights encoded in binary), atomic propositions $\mathcal{P}$, and labeling $L : S \to 2^{\mathcal{P}}$, together with an initial state $s_0 \in S$, an initial counter value $i_0 \in \mathbb{N}$ (in binary), and a $\mathrm{CTL}^*$ state formula $\Phi$ over $\mathcal{P}$. An OCP is the special case where $R \subseteq S \times \{-1, 0, 1\} \times S$ and $i_0$ is given in unary.

Let $N$ be the total bit-length of the input $(\mathcal{A}, s_0, i_0, \Phi)$, let $m = |\Phi|$ be the number of syntax-tree nodes in $\Phi$, and let $B \ge 1$ be the maximum bit-length of $i_0$ and all weights $|w|$ occurring in $R$ (so $i_0 \le 2^B - 1$ and $|w| \le 2^B - 1$ for every $(s, w, s') \in R$; in particular, $B \le N$, and for OCPs we may take $B = 1$ with $i_0 \le N$).

Recall Vester's semantics (`report.tex` L213, L241–255): a **play** is a maximal (finite if deadlocked, or infinite) sequence of configurations $\rho = (s_0, v_0)(s_1, v_1)\dots$ with $(s_t, v_{t+1}-v_t, s_{t+1}) \in R$ and $v_t \ge 0$ for all $t$. In particular, every play has length at least one configuration ($|\rho| \ge 0$ in edge count). For a play $\rho = c_0 c_1 \dots$:
- $\rho \models \mathrm{X}\,\psi$ iff $|\rho| \ge 1$ and $\rho_{\ge 1} \models \psi$ (false on a length-0 deadlocked play $\rho = c_0$);
- $\rho \models \psi_1\,\mathrm{U}\,\psi_2$ iff there exists $k \ge 0$ (with $k \le |\rho|$ if $\rho$ is finite) such that $\rho_{\ge k} \models \psi_2$ and $\rho_{\ge j} \models \psi_1$ for all $0 \le j < k$.

(Notice that our upper bound handles both finite maximal plays and infinite plays with full exactness, and our lower bound works directly under both Vester's maximal-play semantics and the finite-witness/infinite-path semantics of [GHOW10].)

---

## 2. Upper Bound: $\mathrm{EXPSPACE}$ Membership for SOCPs (and hence OCPs)

Why did [Vester15] only obtain $\mathrm{2EXPSPACE}$ for SOCPs (and cite [EKS01] for $\mathrm{2EXPTIME}$ on OCPs)? In two-player $\mathrm{QATL}^*$, evaluating $\llangle A \rrangle \psi$ requires determinizing an $\mathrm{LTL}$ automaton into a doubly-exponential deterministic parity automaton so that Player I cannot use nondeterminism for lookahead against Player II's moves. In one-player $\mathrm{CTL}^*$, there is **no adversary inside a single path quantifier $\mathrm{E}\psi$**: Player I picks both the path $\rho$ and the accepting run of a *single-exponential* generalized Büchi automaton $\mathcal{B}_\psi$, while Player II can only interrupt to challenge any nested state subformula $\theta$ asserted along $\rho$ (strictly decreasing formula size). Thus the entire model-checking game has size only *single-exponential* in $N$ and uses only $3$ colors $\{0, 1, 2\}$.

### 2.1 Negation Normal Form with Finite-Play Duality

To preserve De Morgan duality on deadlocked plays of length $0$ ($\rho = c_0$), introduce the **strong next** $\mathrm{X}_s$ (meaning $\mathrm{X}$: false on $\rho = c_0$, $\rho_{\ge 1} \models \alpha$ otherwise), **weak next** $\mathrm{X}_w$ ($\mathrm{X}_w \alpha \equiv \neg \mathrm{X}_s \neg \alpha$: true on $\rho = c_0$, $\rho_{\ge 1} \models \alpha$ otherwise), and **release** $\mathrm{R}$ ($\alpha\,\mathrm{R}\,\beta \equiv \neg(\neg\alpha\,\mathrm{U}\,\neg\beta)$). Direct inspection of $\rho = c_0$ and $|\rho| \ge 1$ confirms exact equivalence for every nonempty finite or infinite play $\rho$:
1. $\rho \models \neg(\mathrm{X}_s \alpha) \iff \rho \models \mathrm{X}_w (\neg\alpha)$, and $\rho \models \neg(\mathrm{X}_w \alpha) \iff \rho \models \mathrm{X}_s (\neg\alpha)$;
2. $\rho \models \alpha\,\mathrm{U}\,\beta \iff \rho \models \beta \;\lor\; (|\rho| \ge 1 \land \rho \models \alpha \land \rho_{\ge 1} \models \alpha\,\mathrm{U}\,\beta)$;
3. $\rho \models \alpha\,\mathrm{R}\,\beta \iff \rho \models \beta \;\land\; (|\rho| = 0 \lor \rho \models \alpha \lor \rho_{\ge 1} \models \alpha\,\mathrm{R}\,\beta)$.

Define the negation normal form $\mathrm{nnf}(\varphi)$ using the grammar
$$\text{state: } \varphi ::= p \mid \neg p \mid \varphi_1 \vee \varphi_2 \mid \varphi_1 \wedge \varphi_2 \mid \mathrm{E}\,\chi \mid \mathrm{A}\,\chi,$$
$$\text{path: } \chi ::= \varphi \mid \chi_1 \vee \chi_2 \mid \chi_1 \wedge \chi_2 \mid \mathrm{X}_s \chi \mid \mathrm{X}_w \chi \mid \chi_1\,\mathrm{U}\,\chi_2 \mid \chi_1\,\mathrm{R}\,\chi_2,$$
by pushing $\neg$ inward using De Morgan laws, $\neg\mathrm{E}\chi = \mathrm{A}(\neg\chi)$, $\neg\mathrm{A}\chi = \mathrm{E}(\neg\chi)$, and identities (1)–(3), with $\top := \bigwedge \emptyset$ (true) and $\bot := \bigvee \emptyset$ (false) as constants if desired (or encoded via fixed propositions $\top, \bot$ as in [Vester15]). Define the *operator size* $\|\varphi\|$ of an NNF formula as the count of operators in $\{\vee, \wedge, \mathrm{E}, \mathrm{A}, \mathrm{X}_s, \mathrm{X}_w, \mathrm{U}, \mathrm{R}\}$ (ignoring $\neg$ on atomic propositions). Clearly:
- $\|\mathrm{nnf}(\varphi)\| = \|\mathrm{nnf}(\neg\varphi)\|$, and
- if $\Phi$ uses only $\{\neg, \vee, \mathrm{X}, \mathrm{U}, \mathrm{E}\}$, then $\|\mathrm{nnf}(\Phi)\| \le m = |\Phi|$ (each node maps to at most one operator node).

We identify a finite set $\mathcal{F}$ of NNF state subformulas closed under the rules:
- $\Phi^+ := \mathrm{nnf}(\Phi) \in \mathcal{F}$;
- if $\varphi_1 \vee \varphi_2 \in \mathcal{F}$ or $\varphi_1 \wedge \varphi_2 \in \mathcal{F}$, then $\varphi_1, \varphi_2 \in \mathcal{F}$;
- if $\mathrm{E}\chi \in \mathcal{F}$, let $\Theta_{\mathrm{sub}}(\chi)$ be the set of maximal proper state subformulas occurring in $\chi$ of the form $\mathrm{E}\cdot$ or $\mathrm{A}\cdot$ (reached without passing through another $\mathrm{E}/\mathrm{A}$; Boolean combinations and atomic literals are expanded inside $\mathrm{cl}(\chi)$); then $\Theta_{\mathrm{sub}}(\chi) \subseteq \mathcal{F}$;
- if $\mathrm{A}\chi \in \mathcal{F}$, let $\bar{\chi} := \mathrm{nnf}(\neg\chi)$; then $\{\mathrm{nnf}(\neg\theta) \mid \theta \in \Theta_{\mathrm{sub}}(\bar{\chi})\} \subseteq \mathcal{F}$.

(Each $\theta \in \Theta_{\mathrm{sub}}(\chi)$ is strictly smaller in $\|\cdot\|$ than $\mathrm{E}\chi$, and atomic literals $p, \neg p$ are checked directly against $L(s)$.)

For every subformula $\psi$ of the original formula $\Phi$, at most its two polarities $\mathrm{nnf}(\psi)$ and $\mathrm{nnf}(\neg\psi)$ appear in $\mathcal{F}$, so $|\mathcal{F}| \le 2m$. Moreover, every dependency edge from $\varphi \in \mathcal{F}$ to a child formula $\varphi' \in \mathcal{F}$ strictly decreases $\|\cdot\|$, so the dependency graph on $\mathcal{F}$ is a **DAG**.

### 2.2 Single-Exponential Generalized Büchi Automaton for Finite and Infinite Plays

Fix a path formula $\chi$ in NNF (over atomic literals $\{p, \neg p \mid p \in \mathcal{P}\}$ and maximal state subformulas $\Theta := \Theta_{\mathrm{sub}}(\chi)$ of the form $\mathrm{E}\cdot$ or $\mathrm{A}\cdot$). Note that we do not recurse inside any $\theta \in \Theta$ when forming the closure $\mathrm{cl}(\chi)$:
- $\mathrm{cl}(\chi)$ is the set of all path subformulas of $\chi$ (stopping at $\Theta$ and literals $p, \neg p$ as leaves).

Clearly $|\mathrm{cl}(\chi)| \le 2\|\chi\| + 1 \le 2m + 1$ (each binary operator introduces at most two children; in fact, since $\chi$ is a proper subformula of $\Phi$, $|\mathrm{cl}(\chi)| \le 2m$, and counting syntax nodes of $\chi$ with each $\theta \in \Theta$ counted as $1$ leaf gives $|\mathrm{cl}(\chi)| \le 2m$).

A subset $A \subseteq \mathrm{cl}(\chi)$ is a **locally consistent atom** if:
1. $p$ and $\neg p$ are not both in $A$ (for any $p \in \mathcal{P}$), and $\bot \notin A$;
2. if $\alpha \vee \beta \in A$, then $\alpha \in A$ or $\beta \in A$;
3. if $\alpha \wedge \beta \in A$, then $\alpha \in A$ and $\beta \in A$;
4. if $\alpha\,\mathrm{U}\,\beta \in A$, then $\beta \in A$ or $\alpha \in A$;
5. if $\alpha\,\mathrm{R}\,\beta \in A$, then $\beta \in A$.

Let $\mathcal{Q}_\chi$ be the set of all locally consistent atoms ($|\mathcal{Q}_\chi| \le 2^{|\mathrm{cl}(\chi)|} \le 2^{2m}$).
- An atom $A \in \mathcal{Q}_\chi$ **matches** state $s \in S$ if for every $p \in A \cap \mathcal{P}$ we have $p \in L(s)$, and for every $(\neg p) \in A$ we have $p \notin L(s)$.
- A pair $(A, A') \in \mathcal{Q}_\chi^2$ is a **valid transition** if:
  1. if $\mathrm{X}_s \alpha \in A$ or $\mathrm{X}_w \alpha \in A$, then $\alpha \in A'$;
  2. if $\alpha\,\mathrm{U}\,\beta \in A$ and $\beta \notin A$, then $\alpha\,\mathrm{U}\,\beta \in A'$;
  3. if $\alpha\,\mathrm{R}\,\beta \in A$ and $\alpha \notin A$, then $\alpha\,\mathrm{R}\,\beta \in A'$.
- An atom $A \in \mathcal{Q}_\chi$ is **finite-accepting** ($A \in F_{\mathrm{fin}}$) if:
  1. $A$ contains no formula of the form $\mathrm{X}_s \alpha$;
  2. for every $\alpha\,\mathrm{U}\,\beta \in A$, we have $\beta \in A$.
- Enumerate the until formulas in $\mathrm{cl}(\chi)$ as $\alpha_0\,\mathrm{U}\,\beta_0, \dots, \alpha_{r-1}\,\mathrm{U}\,\beta_{r-1}$ (where $0 \le r \le |\mathrm{cl}(\chi)| \le 2m$), and define acceptance sets
  $$F_j := \{ A \in \mathcal{Q}_\chi \mid \alpha_j\,\mathrm{U}\,\beta_j \notin A \text{ or } \beta_j \in A \} \qquad (0 \le j < r).$$

*(Note: By monotonicity of NNF path formulas in the positive propositions $\Theta$, we never need to assert $\neg\theta$ for any $\theta \in \Theta$: only the positive obligations $\theta \in A \cap \Theta$ must hold!)*

**Lemma 1 (Finite & Infinite Trace Equivalence).** Let $\rho = (s_0, v_0)(s_1, v_1)\dots$ be any nonempty finite ($\ell \ge 0$) or infinite play of $\mathcal{A}$. Then $\rho \models \chi$ if and only if there exists a sequence of atoms $(A_t)$ (for $0 \le t \le \ell$ if finite, $t \ge 0$ if infinite) in $\mathcal{Q}_\chi$ such that:
1. $\chi \in A_0$;
2. for every $t$, $A_t$ matches $s_t$ and $(s_t, v_t) \models \theta$ for all $\theta \in A_t \cap \Theta$;
3. for every $t$ with $t + 1$ in range, $(A_t, A_{t+1})$ is a valid transition;
4. if $\rho$ is finite of length $\ell$, then $A_\ell \in F_{\mathrm{fin}}$; if $\rho$ is infinite, then for every $0 \le j < r$ there are infinitely many $t \ge 0$ with $A_t \in F_j$.

*Proof.* ($\Rightarrow$) Suppose $\rho \models \chi$. For each valid index $t$, set $A_t := \{\alpha \in \mathrm{cl}(\chi) \mid \rho_{\ge t} \models \alpha\}$. Properties (1) and (2) hold immediately, and local consistency plus (3) follow from identities (1)–(3) above and the semantics of $\vee, \wedge$. If $\rho$ is finite of length $\ell$, then $\rho_{\ge \ell}$ has length $0$, so no $\mathrm{X}_s \alpha$ holds and every $\alpha\,\mathrm{U}\,\beta$ holding at $\rho_{\ge \ell}$ must satisfy $\beta$ at $\rho_{\ge \ell}$; thus $A_\ell \in F_{\mathrm{fin}}$. If $\rho$ is infinite, suppose for contradiction that for some $j$, $A_t \notin F_j$ for all $t \ge T$. Then $\alpha_j\,\mathrm{U}\,\beta_j \in A_T$ (so $\rho_{\ge T} \models \alpha_j\,\mathrm{U}\,\beta_j$) while $\beta_j \notin A_t$ (so $\rho_{\ge t} \not\models \beta_j$) for all $t \ge T$, contradicting the definition of $\mathrm{U}$.

($\Leftarrow$) Assume $(A_t)$ satisfies (1)–(4). We prove by induction on the operator size $\|\alpha\|$ (and, for finite $\rho$, inner backwards induction on $t = \ell, \dots, 0$) that $\alpha \in A_t \implies \rho_{\ge t} \models \alpha$.
- Atomic $p, \neg p$ follow from (2) matching $s_t$; $\theta \in \Theta$ follows directly from (2) (since $\theta$ is a state formula, $\rho_{\ge t} \models \theta \iff (s_t, v_t) \models \theta$).
- $\alpha \vee \beta, \alpha \wedge \beta$ follow from local consistency (2)–(3) and the induction hypothesis (IH).
- $\mathrm{X}_s \alpha$: if $\rho$ is finite and $t = \ell$, then $A_\ell \in F_{\mathrm{fin}}$ forbids $\mathrm{X}_s \alpha \in A_\ell$. Otherwise $t + 1$ is in range, valid transition (1) gives $\alpha \in A_{t+1}$, and IH yields $\rho_{\ge t+1} \models \alpha$.
- $\mathrm{X}_w \alpha$: if $\rho$ is finite and $t = \ell$, $\rho_{\ge \ell} \models \mathrm{X}_w \alpha$ holds vacuously; otherwise valid transition (1) gives $\alpha \in A_{t+1}$, so $\rho_{\ge t+1} \models \alpha$.
- $\alpha_j\,\mathrm{U}\,\beta_j \in A_t$: we claim there exists $k \ge t$ (with $k \le \ell$ if finite) such that $\beta_j \in A_k$ and $\alpha_j \in A_i$ for all $t \le i < k$. If no such $k$ existed, then by local consistency (4) and valid transition (2) by induction on $i \ge t$, we would have $\alpha_j\,\mathrm{U}\,\beta_j \in A_i$ and $\beta_j \notin A_i$ for every valid $i \ge t$. If $\rho$ is finite, this contradicts $A_\ell \in F_{\mathrm{fin}}$; if $\rho$ is infinite, this contradicts $A_i \in F_j$ infinitely often. By IH on $\alpha_j$ and $\beta_j$ (both strictly smaller than $\alpha_j\,\mathrm{U}\,\beta_j$), $\rho_{\ge t} \models \alpha_j\,\mathrm{U}\,\beta_j$.
- $\alpha\,\mathrm{R}\,\beta \in A_t$: by local consistency (5) and valid transition (3), either $\beta \in A_k$ for all valid $k \ge t$, or there exists a least valid $k \ge t$ with $\alpha \in A_k$ and $\beta \in A_i$ for all $t \le i \le k$. By IH on $\alpha$ and $\beta$, $\rho_{\ge t} \models \alpha\,\mathrm{R}\,\beta$.

Since $\chi \in A_0$, we conclude $\rho = \rho_{\ge 0} \models \chi$. $\square$

### 2.3 Construction of the Unary, Zero-Test-Free, Deadlock-Free One-Counter Parity Game $\mathcal{G}$

We build a two-player one-counter parity game $\mathcal{G}$ (players $\mathrm{I}$ and $\mathrm{II}$, edge weights in $\{-1, 0, +1\}$, VASS semantics with no zero-tests, colors in $\{0, 1, 2\}$, initial counter $0$; $\mathrm{I}$ wins iff the least color occurring infinitely often is even).

**Global sinks:** Include $\mathrm{win}_{\mathrm{I}}$ (color $0$, self-loop weight $0$) and $\mathrm{win}_{\mathrm{II}}$ (color $1$, self-loop weight $0$).

**Unary chains with safe zero-blocking:**
- For any player $P \in \{\mathrm{I}, \mathrm{II}\}$, weight $w \in \mathbb{Z}$, and target vertex $u$, a **unary execution chain** $\mathrm{chain}(P, w, u)$ executes $|w|$ unary transitions of weight $\mathrm{sgn}(w) \in \{-1, 0, +1\}$ (a single $0$-edge to $u$ if $w = 0$), all owned by $P$ with color $c_0$ ($c_0 = 1$ for $\mathrm{I}$-owned chains in $\mathrm{E}$-components and $c_0 = 2$ for $\mathrm{II}$-owned chains in $\mathrm{A}$-components, so a finite chain never affects the winning color). Whenever $w < 0$, every chain vertex $v$ additionally has a $0$-edge to $\mathrm{win}_{\bar{P}}$ (the losing sink for $P$): thus $P$ never chooses $\mathrm{win}_{\bar{P}}$ when counter $\ge 1$, and is forced to lose if counter hits $0$ before completing $|w|$ decrements.
- For each state $s \in S$, let $R_{\ge 0}(s) = \{(s, w, s') \in R \mid w \ge 0\}$ and $R_{< 0}(s) = \{(s, w, s') \in R \mid w < 0\}$. Clearly $(s, i)$ is deadlocked in $\mathcal{A}$ iff $R_{\ge 0}(s) = \emptyset$ and either (a) $R_{< 0}(s) = \emptyset$, or (b) $i < m_s := \min\{|w| \mid (s, w, s') \in R_{< 0}(s)\}$. Define a **deadlock-check gadget** $\mathrm{deadChk}(P, s)$ (where $P = \mathrm{I}$ claims $(s, i)$ is deadlocked and $\bar{P} = \mathrm{II}$ challenges, or vice versa in $\mathrm{A}$-components): if $R_{<0}(s) = \emptyset$, it goes straight to $\mathrm{win}_P$ (weight $0$); otherwise it is $\mathrm{chain}(\bar{P}, -m_s, \mathrm{win}_{\bar{P}})$ (so $\bar{P}$ wins iff $i \ge m_s$, and $P$ wins iff $i < m_s$).

**Initial counter loading:** Add $\mathrm{init}_0 \xrightarrow{+1} \mathrm{init}_1 \xrightarrow{+1} \dots \xrightarrow{+1} \mathrm{init}_{i_0} \xrightarrow{0} (\Phi^+, s_0)$ (color $0$, owned by $\mathrm{I}$; if $i_0 = 0$, start directly at $(\Phi^+, s_0)$). This uses $i_0 + 1 \le 2^B$ vertices.

**Subformula components (for each $\varphi \in \mathcal{F}$ and $s \in S$):**
1. **Atomic literals:** $(p, s)$ goes with weight $0$ to $\mathrm{win}_{\mathrm{I}}$ if $p \in L(s)$, else to $\mathrm{win}_{\mathrm{II}}$; $(\neg p, s)$ symmetrically.
2. **Disjunction / Conjunction:** $(\varphi_1 \vee \varphi_2, s)$ (owned by $\mathrm{I}$, color $0$) has $0$-edges to $(\varphi_1, s)$ and $(\varphi_2, s)$. $(\varphi_1 \wedge \varphi_2, s)$ (owned by $\mathrm{II}$, color $0$) has $0$-edges to $(\varphi_1, s)$ and $(\varphi_2, s)$.
3. **Existential path formula $\mathrm{E}\chi \in \mathcal{F}$:**
   Let $r \ge 0$ be the number of $\mathrm{U}$-formulas in $\mathrm{cl}(\chi)$, and define the index set $C_\chi = \{0, \dots, r-1\}$ if $r \ge 1$ and $C_\chi = \{0\}$ if $r = 0$. Define the next-counter and color functions on $(A, c) \in \mathcal{Q}_\chi \times C_\chi$:
   - If $r = 0$: $\mathrm{nxt}(A, 0) = 0$ and $\mathrm{col}_{\mathrm{E}}(A, 0) = 0$.
   - If $r \ge 1$: if $A \in F_c$ and $c = r - 1$, then $\mathrm{nxt}(A, c) = 0$ and $\mathrm{col}_{\mathrm{E}}(A, c) = 0$; if $A \in F_c$ and $c < r - 1$, then $\mathrm{nxt}(A, c) = c + 1$ and $\mathrm{col}_{\mathrm{E}}(A, c) = 1$; if $A \notin F_c$, then $\mathrm{nxt}(A, c) = c$ and $\mathrm{col}_{\mathrm{E}}(A, c) = 1$.

   Include vertices:
   - **Entry** $(\mathrm{E}\chi, s)$ (owned by $\mathrm{I}$, color $1$): has $0$-edges to $\mathrm{chal}(\mathrm{E}\chi, s, A, 0)$ for every $A \in \mathcal{Q}_\chi$ with $\chi \in A$ and $A$ matching $s$ (plus a fallback $0$-edge to $\mathrm{win}_{\mathrm{II}}$ so no vertex is deadlocked).
   - **Challenge** $\mathrm{chal}(\mathrm{E}\chi, s, A, c)$ (owned by $\mathrm{II}$, color $\mathrm{col}_{\mathrm{E}}(A, c)$): has $0$-edges to $(\theta, s)$ for every $\theta \in A \cap \Theta_{\mathrm{sub}}(\chi)$, AND a $0$-edge ("proceed") to $\mathrm{step}(\mathrm{E}\chi, s, A, c)$.
   - **Step** $\mathrm{step}(\mathrm{E}\chi, s, A, c)$ (owned by $\mathrm{I}$, color $1$): has a fallback $0$-edge to $\mathrm{win}_{\mathrm{II}}$, plus:
     - *(Transition step)* for every $e = (s, w, s') \in R$ and every $A' \in \mathcal{Q}_\chi$ such that $(A, A')$ is a valid transition and $A'$ matches $s'$, an edge into a shared unary chain $\mathrm{chain}(\mathrm{I}, w, \mathrm{chal}(\mathrm{E}\chi, s', A', \mathrm{nxt}(A, c)))$ (note: the chain depends only on $(\mathrm{E}\chi, e, A', \mathrm{nxt}(A, c))$, NOT on $A$!);
     - *(Finite-stop step)* if $R_{\ge 0}(s) = \emptyset$ and $A \in F_{\mathrm{fin}}$, a $0$-edge to $\mathrm{deadChk}(\mathrm{I}, s)$.
4. **Universal path formula $\mathrm{A}\chi \in \mathcal{F}$:**
   Let $\bar{\chi} := \mathrm{nnf}(\neg\chi)$. Since $(s, i) \models \mathrm{A}\chi \iff (s, i) \not\models \mathrm{E}\bar{\chi}$, construct the exact dual component of case (3) for $\bar{\chi}$:
   - **Swap owners** $\mathrm{I} \leftrightarrow \mathrm{II}$ (so $\mathrm{II}$ chooses atoms $A$, transitions $e$, and finite-stop; $\mathrm{I}$ chooses whether to challenge or proceed, and challenges deadlocks via $\mathrm{deadChk}(\mathrm{II}, s)$);
   - **Shift colors by $+1$** ($\mathrm{col}_{\mathrm{A}}(A, c) = \mathrm{col}_{\mathrm{E}}(A, c) + 1 \in \{1, 2\}$, non-accepting/entry/step/chain vertices get color $2$, fallback edges go to $\mathrm{win}_{\mathrm{I}}$);
   - When $\mathrm{I}$ challenges $\theta \in A \cap \Theta_{\mathrm{sub}}(\bar{\chi})$, the $0$-edge jumps to $(\mathrm{nnf}(\neg\theta), s)$ (note: unswapped polarity, strictly smaller $\|\cdot\|$).

### 2.4 Correctness of $\mathcal{G}$

**Lemma 2.** For every $\varphi \in \mathcal{F}$, $s \in S$, and $i \in \mathbb{N}$:
- if $\mathcal{A}, s, i \models \varphi$, then Player $\mathrm{I}$ has a winning strategy in $\mathcal{G}$ from $((\varphi, s), i)$;
- if $\mathcal{A}, s, i \not\models \varphi$, then Player $\mathrm{II}$ has a winning strategy in $\mathcal{G}$ from $((\varphi, s), i)$.

*Proof.* By strong induction on $\|\varphi\|$. Atomic, $\vee$, and $\wedge$ cases are immediate.

Consider $\varphi = \mathrm{E}\chi$.
- **($\mathcal{A}, s, i \models \mathrm{E}\chi \implies \mathrm{I}$ wins):** Fix a witness play $\rho = (s_0, v_0)(s_1, v_1)\dots$ with $(s_0, v_0) = (s, i)$ and $\rho \models \chi$, and fix an accepting atom sequence $(A_t)$ given by Lemma 1. Define $c_0 = 0$ and $c_{t+1} = \mathrm{nxt}(A_t, c_t)$. Player $\mathrm{I}$ plays to $\mathrm{chal}(\mathrm{E}\chi, s_0, A_0, c_0)$ and, whenever $\mathrm{II}$ chooses "proceed" at step $t$: if $t < |\rho|$ (or $\rho$ is infinite), $\mathrm{I}$ picks the enabled transition $e_t = (s_t, v_{t+1}-v_t, s_{t+1})$ and $A_{t+1}$ and executes $\mathrm{chain}(\mathrm{I}, v_{t+1}-v_t, \dots)$ (never hitting counter $0$ prematurely since $v_{t+1} \ge 0$, so never forced to $\mathrm{win}_{\mathrm{II}}$); if $\rho$ is finite and $t = |\rho|$, then $(s_t, v_t)$ is deadlocked ($R_{\ge 0}(s_t) = \emptyset$ and either $R_{<0}(s_t) = \emptyset$ or $v_t < m_{s_t}$) and $A_t \in F_{\mathrm{fin}}$, so $\mathrm{I}$ moves to $\mathrm{deadChk}(\mathrm{I}, s_t)$ and wins. If $\mathrm{II}$ ever challenges some $\theta \in A_t \cap \Theta_{\mathrm{sub}}(\chi)$ at step $t$, then by Lemma 1(2) we have $\mathcal{A}, s_t, v_t \models \theta$, and since $\|\theta\| < \|\mathrm{E}\chi\|$, $\mathrm{I}$ switches to her winning strategy from $((\theta, s_t), v_t)$ by IH. If $\mathrm{II}$ never challenges and $\rho$ is infinite, then $(A_t)$ visits every $F_j$ infinitely often. If $r = 0$, color $0$ is emitted at every challenge vertex; if $r \ge 1$, the cyclic counter $c_t$ cannot stall forever at any value $c \in \{0, \dots, r-1\}$ (since $F_c$ is visited infinitely often), so it wraps from $r-1$ to $0$ infinitely often, emitting color $0$ infinitely often. Since all colors in the $\mathrm{E}\chi$ component are in $\{0, 1\}$, $\liminf = 0$ (even) and $\mathrm{I}$ wins.

- **($\mathrm{I}$ wins $\implies \mathcal{A}, s, i \models \mathrm{E}\chi$):** Suppose for contradiction that $\mathrm{I}$ has a winning strategy $\sigma_{\mathrm{I}}$ from $((\mathrm{E}\chi, s), i)$ (we prove the contrapositive: if $\mathrm{I}$ wins, then $\mathcal{A}, s, i \models \mathrm{E}\chi$; since parity games are determined by Martin's theorem, or simply noting $\mathrm{II}$ wins whenever $\sigma_{\mathrm{I}}$ doesn't exist, both bullets hold!). Let $\sigma_{\mathrm{II}}^{\mathrm{never}}$ be the strategy of $\mathrm{II}$ that always chooses "proceed" at every challenge vertex (and at any $\mathrm{deadChk}(\mathrm{I}, s')$ runs the $-m_{s'}$ chain if $v \ge m_{s'}$). Let $\Pi$ be the unique play compatible with $(\sigma_{\mathrm{I}}, \sigma_{\mathrm{II}}^{\mathrm{never}})$. Because $\sigma_{\mathrm{I}}$ wins, $\Pi$ never enters $\mathrm{win}_{\mathrm{II}}$ (so $\mathrm{I}$ never chooses a disabled negative transition whose chain hits $0$, and never enters $\mathrm{deadChk}(\mathrm{I}, s')$ when $v \ge m_{s'}$). Thus $\Pi$ induces a genuine maximal play $\rho = (s_0, v_0)(s_1, v_1)\dots$ of $\mathcal{A}$ starting at $(s, i)$ together with a matching sequence $(A_t)$ satisfying Lemma 1(1), (3), (4) (if $\rho$ is infinite, color $0$ occurs infinitely often, so either $r = 0$, or $c_t$ wraps from $r-1$ to $0$ infinitely often and hence visits every $F_j$ infinitely often; if $\rho$ is finite ending at $s_\ell$, $\mathrm{I}$ took the finite-stop branch so $A_\ell \in F_{\mathrm{fin}}$ and $v_\ell$ really is deadlocked). Finally, for any valid step $t$ and any $\theta \in A_t \cap \Theta_{\mathrm{sub}}(\chi)$, consider the strategy $\sigma_{\mathrm{II}}^{t, \theta}$ that plays "proceed" for all steps $t' < t$ and challenges $\theta$ at step $t$. The play prefix $h$ up to $\mathrm{chal}(\mathrm{E}\chi, s_t, A_t, c_t)$ is identical to that of $\Pi$, so the residual strategy $h' \mapsto \sigma_{\mathrm{I}}(h \cdot h')$ is a winning strategy for $\mathrm{I}$ from $((\theta, s_t), v_t)$. By IH, $\mathcal{A}, s_t, v_t \models \theta$! By Lemma 1, $\rho \models \chi$, so $\mathcal{A}, s, i \models \mathrm{E}\chi$.

(To make the second bullet explicit without even invoking determinacy: if $\mathcal{A}, s, i \not\models \mathrm{E}\chi$, then by the exact same argument with roles swapped — since $\sigma_{\mathrm{I}}$ cannot exist and the game is a Borel parity game — Player $\mathrm{II}$ has a winning strategy! Specifically, every finite-state parity game with countable vertices is Borel determined by Martin 1975 [cited in Serre 2006, Ref. 15], so "$\mathrm{I}$ does not win" is identical to "$\mathrm{II}$ wins".)

Consider $\varphi = \mathrm{A}\chi$. By construction, the $\mathrm{A}\chi$-component is the exact player- and parity-dual of the $\mathrm{E}\bar{\chi}$-component ($\bar{\chi} = \mathrm{nnf}(\neg\chi)$), where every challenge jumps to $(\mathrm{nnf}(\neg\theta), s)$ with $\|\mathrm{nnf}(\neg\theta)\| = \|\theta\| < \|\mathrm{A}\chi\|$. Notice the colors inside the $\mathrm{A}\chi$-component are $\{1, 2\}$, where $\liminf = 2$ (even, $\mathrm{I}$ wins) iff color $1$ occurs only finitely often — i.e., iff $\mathrm{II}$ fails the Büchi acceptance condition of $\mathcal{B}_{\bar{\chi}}$. Thus $\mathrm{II}$ wins $((\mathrm{A}\chi, s), i)$ iff $\mathrm{I}$ wins $((\mathrm{E}\bar{\chi}, s), i)$ iff $\mathcal{A}, s, i \models \mathrm{E}\bar{\chi}$ iff $\mathcal{A}, s, i \not\models \mathrm{A}\chi$! By determinacy (Martin 1975), $\mathrm{I}$ wins iff $\mathcal{A}, s, i \models \mathrm{A}\chi$. $\square$

### 2.5 Size Analysis and $\mathrm{EXPSPACE}$ Bound

Count the vertices of $\mathcal{G}$:
- Sinks and initial chain: $2 + (i_0 + 1) \le 2^B + 3$.
- For each $\varphi \in \mathcal{F}$ ($|\mathcal{F}| \le 2m$):
  - atomic / $\vee$ / $\wedge$: $|S|$ vertices;
  - $\mathrm{E}\chi$ or $\mathrm{A}\chi$: $|\mathcal{Q}_\chi| \le 2^{2m}$, $|C_\chi| \le 2m + 1$, so $|\mathcal{Q}_\chi \times C_\chi| \le (2m + 1) 2^{2m}$;
    - entry + challenge + step vertices: $O(|S| \cdot m \cdot 2^{2m})$;
    - shared unary execution chains: at most $|R| \cdot (2m + 1) 2^{2m} \cdot 2^B$;
    - deadlock-check gadgets: at most $|S| \cdot 2^B$.

Hence
$$|V_{\mathcal{G}}| = O\big((|S| + |R|) \cdot m^2 \cdot 2^{2m + B}\big) = 2^{O(N)},$$
and $|E_{\mathcal{G}}| \le |V_{\mathcal{G}}|^2 = 2^{O(N)}$. Note that $\mathcal{G}$ uses only unary weights $\{-1, 0, +1\}$, has no zero-tests, is deadlock-free, starts at counter $0$ (at $\mathrm{init}_0$), and uses only $3$ colors $\{0, 1, 2\}$.

By **Serre (2006), Theorem 2** (*FoSSaCS 2006*, LNCS 3921, pp. 337–351, `doi:10.1007/11690634_23`) — recalled directly as **Proposition 1** in [Vester15] (`report.tex` L217–224) — deciding the winner from a zero-counter configuration in a one-counter parity game (even with zero-tests) is in $\mathrm{PSPACE}$ via reduction to alternating two-way parity word automata. For fixed $d = 3$ colors, this runs in space polynomial in $|V_{\mathcal{G}}| + |E_{\mathcal{G}}| = 2^{O(N)}$, yielding space $\mathrm{poly}(2^{O(N)}) = 2^{O(N)}$, i.e., **$\mathrm{EXPSPACE}$** for both SOCPs and OCPs! $\square$

*(Remark: Even for the quantitative extension $\mathrm{qCTL}^*$ with binary counter constraints $r \bowtie c$ and $r \equiv_k c$, adding Vester's gadgets of size $O(2^B)$ keeps $|V_{\mathcal{G}}| = 2^{O(N)}$, so $\mathrm{qCTL}^*$ on both OCPs and SOCPs is also in $\mathrm{EXPSPACE}$ — in contrast to two-player $\mathrm{QATL}^*$, which is $\mathrm{2EXPSPACE}$-complete [Vester15].)*

---

## 3. Lower Bound: $\mathrm{EXPSPACE}$-Hardness for OCPs (and hence SOCPs)

For **SOCPs**, $\mathrm{EXPSPACE}$-hardness holds already for fixed $\mathrm{CTL}$ formulas by **Göller, Haase, Ouaknine, and Worrell (2010), Theorem 18** (*ICALP 2010*, LNCS 6199, pp. 575–586, `doi:10.1007/978-3-642-14162-1_48`; cited as [GHOW10] in [Vester15]).

For **non-succinct OCPs**, we give a polynomial-time Karp reduction from $\mathrm{CTL}$ model-checking on succinct one-counter automata (SOCAs) [GHOW10] to $\mathrm{CTL}^*$ model-checking on unary, zero-test-free OCPs (with initial counter $0$).

Let $\mathcal{S} = (Q, \{Q_\rho\}, E, \lambda)$ be a SOCA with $\lambda : E \to \mathbb{Z} \cup \{\mathrm{zero}\}$, initial state $q_0 \in Q$, initial counter $i_0 \in \mathbb{N}$ in binary, and a **fixed** $\mathrm{CTL}$ formula $\Phi_0$ (from [GHOW10] Theorem 18 for any fixed $\mathrm{EXPSPACE}$-complete language $L_0$, over [GHOW10]'s grammar $\rho \mid \neg\varphi \mid \varphi_1 \wedge \varphi_2 \mid \mathrm{EX}\varphi \mid \mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2) \mid \mathrm{E}(\varphi_1\,\mathrm{WU}\,\varphi_2)$; note [GHOW10] Lemma 17 even has $i_0 = 0$ and no zero-test edges, and our reduction handles both arbitrary binary $i_0$ and zero-test edges).

Let $B \ge 1$ satisfy $|w| \le 2^B - 1$ for all $w \in \lambda(E) \cap \mathbb{Z}$ and $i_0 \le 2^B - 1$. (So $B$ is linear in the input bit-length of $\mathcal{S}$ and $i_0$.)

### 3.1 Binary-Counter Macro-Edge Gadget (Size $O(B)$)

Introduce $10$ fresh atomic propositions disjoint from those in $\Phi_0$:
$$\mathcal{P}_{\mathrm{aux}} = \{\mathrm{real}, \mathrm{gad}, \mathrm{lsb}, \mathrm{z}, \mathrm{o}, \mathrm{c}, \mathrm{nc}, \mathrm{ok\_end}, \mathrm{ztest}, \mathrm{pos}\}.$$

Construct an OCP $\mathcal{P} = (S', R', \mathcal{P} \cup \mathcal{P}_{\mathrm{aux}}, L')$ with $R' \subseteq S' \times \{-1, 0, +1\} \times S'$ as follows:
1. Include every original state $q \in Q$ labelled $L'(q) = L(q) \cup \{\mathrm{real}\}$, plus a fresh initial state $q_{\mathrm{init}}$ labelled $\{\mathrm{real}\}$, and a single shared sink state $s_{\mathrm{pos}}$ labelled $\{\mathrm{pos}\}$ with self-loop $(s_{\mathrm{pos}}, 0, s_{\mathrm{pos}})$.
2. Treat initialization as a single virtual edge $e_{\mathrm{init}} = (q_{\mathrm{init}}, +i_0, q_0)$ (if $i_0 = 0$, simply add $(q_{\mathrm{init}}, 0, q_0)$).
3. For each edge $e = (q, q') \in E$ (and for $e_{\mathrm{init}}$):
   - **Case $\lambda(e) = 0$:** add $(q, 0, q')$.
   - **Case $\lambda(e) = \mathrm{zero}$:** add a fresh state $z_e$ labelled $\{\mathrm{ztest}\}$ and edges $(q, 0, z_e)$, $(z_e, 0, q')$, $(z_e, -1, s_{\mathrm{pos}})$.
   - **Case $\lambda(e) = \sigma M$ with $\sigma \in \{+1, -1\}$ and $1 \le M \le 2^B - 1$:** Write $M - 1$ in $B$-bit binary (LSB first) as $(m_0, m_1, \dots, m_{B-1}) \in \{0, 1\}^B$. Add $5B$ fresh states (all labelled with $\mathrm{gad}$):
     - **Start chain (round $x = 0$):** $(e, \mathrm{start}, j)$ for $0 \le j < B$, representing bit $v_j = 0$ and carry-in $c_0 = 1$, $c_j = 0$ for $j \ge 1$. Label with $\{\mathrm{gad}, \mathrm{z}\}$, plus $\mathrm{lsb}$ if $j = 0$, $\mathrm{c}$ if $j = 0$ else $\mathrm{nc}$, and $\mathrm{ok\_end}$ iff $m_j = 0$.
     - **Counter rounds (rounds $x \ge 1$):** $(e, j, v, c)$ for $0 \le j < B$ and $(v, c) \in \{0, 1\}^2$ (note $c = 1$ is forced at $j = 0$ since only $(e, 0, 0, 1)$ and $(e, 0, 1, 1)$ have incoming edges, while $c = 1$ propagates to $j \ge 1$ according to $c' = v \wedge c$; we include all $4B$ tuples for uniformity). Label with $\{\mathrm{gad}\}$, $\mathrm{lsb}$ if $j = 0$, $\mathrm{o}$ if $v = 1$ else $\mathrm{z}$, $\mathrm{c}$ if $c = 1$ else $\mathrm{nc}$, and $\mathrm{ok\_end}$ iff $v = m_j$.
     - **Transitions:**
       - $(q, \sigma, (e, \mathrm{start}, 0))$;
       - $((e, \mathrm{start}, j), 0, (e, \mathrm{start}, j+1))$ for $0 \le j < B - 1$;
       - $((e, j, v, c), 0, (e, j+1, v', c'))$ for $0 \le j < B - 1$ whenever $c' = (v \wedge c)$ (for both $v' \in \{0, 1\}$);
       - from both $(e, \mathrm{start}, B - 1)$ and every $(e, B - 1, v, c)$: add a $0$-edge to $q'$ (exiting to $\mathrm{real}$), AND add $\sigma$-edges to $(e, 0, 0, 1)$ and $(e, 0, 1, 1)$ (starting the next round with $c_0 = 1$ and counter update $\sigma$).

Size of $\mathcal{P}$: $|S'| \le |Q| + 2 + (|E| + 1) \cdot 5B = O(|Q| + |E| B)$, $|R'| \le 4|S'|$, edge weights all in $\{-1, 0, +1\}$, no zero-tests, initial counter $0$.

### 3.2 $\mathrm{LTL}$ Macro-Step Guard and Translation $\tau$

Define the following $\mathrm{LTL}$ formulas (writing $\mathrm{X}^j \alpha$ for $j$ nested applications of $\mathrm{X}$, with $\mathrm{X}^0 \alpha := \alpha$):
$$\psi_{\mathrm{inc}} := ((\mathrm{o} \wedge \mathrm{nc}) \to \mathrm{X}^B \mathrm{o}) \;\wedge\; ((\mathrm{o} \wedge \mathrm{c}) \to \mathrm{X}^B \mathrm{z}) \;\wedge\; ((\mathrm{z} \wedge \mathrm{nc}) \to \mathrm{X}^B \mathrm{z}) \;\wedge\; ((\mathrm{z} \wedge \mathrm{c}) \to \mathrm{X}^B \mathrm{o}),$$
$$\psi_{\mathrm{round}} := \Big(\mathrm{X}^B \mathrm{real} \to \bigwedge_{j=0}^{B-1} \mathrm{X}^j \mathrm{ok\_end}\Big) \;\wedge\; \Big(\mathrm{X}^B \mathrm{gad} \to \Big(\bigvee_{j=0}^{B-1} \mathrm{X}^j \neg\mathrm{ok\_end}\Big) \wedge \bigwedge_{j=0}^{B-1} \mathrm{X}^j \psi_{\mathrm{inc}}\Big),$$
$$\psi_{\mathrm{step}} := \mathrm{X}\Big( \big( (\mathrm{lsb} \to \psi_{\mathrm{round}}) \wedge (\mathrm{ztest} \to \neg\mathrm{E}\mathrm{X}\,\mathrm{pos}) \big) \;\mathrm{U}\; \mathrm{real} \Big).$$

Note $|\psi_{\mathrm{inc}}| = O(B)$, $|\psi_{\mathrm{round}}| = O(B^2)$, and $|\psi_{\mathrm{step}}| = O(B^2)$.

**Lemma 3 (Macro-Step Correctness).** Let $q \in Q \cup \{q_{\mathrm{init}}\}$, $i \in \mathbb{N}$, and let $\rho$ be any maximal play in $\mathcal{P}$ starting at $(q, i)$. Then $\rho \models \psi_{\mathrm{step}}$ if and only if there is an index $T \ge 1$ such that $\rho_T = (q', i') \in (Q \cup \{q_{\mathrm{init}}\}) \times \mathbb{N}$ is the *first* configuration after step $0$ satisfying $\mathrm{real}$, and $(q, i) \to (q', i')$ is a valid transition in $T(\mathcal{S})$ (i.e., realized by some edge $e = (q, q') \in E$ — or $e_{\mathrm{init}}$ when $q = q_{\mathrm{init}}$ — with either $\lambda(e) = i' - i \in \mathbb{Z}$, or $\lambda(e) = \mathrm{zero}$ and $i = i' = 0$). Moreover, every valid transition $(q, i) \to (q', i')$ in $T(\mathcal{S})$ admits a unique finite gadget segment $\gamma_e$ from $(q, i)$ to $(q', i')$ whose intermediate states satisfy $\neg\mathrm{real}$ and whose extension by any maximal play from $(q', i')$ satisfies $\psi_{\mathrm{step}}$.

*Proof.* By the strong $\mathrm{U}$ in $\psi_{\mathrm{step}}$, $\rho \models \psi_{\mathrm{step}}$ requires a first index $T \ge 1$ with $\rho_T = (q', i')$ satisfying $\mathrm{real}$. Consider the edge taken at step $0$ from $q$:
- **$\lambda(e) = 0$:** $\rho_1 = (q', i)$ satisfies $\mathrm{real}$, so $T = 1$, $i' = i$, and $\psi_{\mathrm{step}}$ holds trivially.
- **$\lambda(e) = \mathrm{zero}$:** $\rho_1 = (z_e, i)$ satisfies $\mathrm{ztest}$ and $\neg\mathrm{real}$. From $z_e$, the edge $(z_e, -1, s_{\mathrm{pos}})$ is enabled iff $i \ge 1$, so $(z_e, i) \models \neg\mathrm{EX}\,\mathrm{pos} \iff i = 0$. Moreover, $s_{\mathrm{pos}}$ is a $\neg\mathrm{real}$ sink, so $\mathrm{U}\,\mathrm{real}$ forces $\rho_2 = (q', i)$, giving $T = 2$ and $i = i' = 0$.
- **$\lambda(e) = \sigma M$ ($\sigma \in \{+1, -1\}$, $1 \le M \le 2^B - 1$):** Every step in $e$'s gadget stays in $\mathrm{gad}$ ($\neg\mathrm{real}$), and transitions occur in exact blocks (rounds) of length $B$: for $k = 0, 1, \dots, K$, steps $1 + kB, \dots, (k+1)B$ scan bit positions $j = 0, \dots, B - 1$ with $\mathrm{lsb}$ holding precisely at steps $1 + kB$, and at step $1 + (k+1)B$ the play is either in $q'$ ($\mathrm{real}$, ending the segment with $k = K$ and $T = 1 + (K+1)B$) or in $(e, 0, v', 1)$ ($\mathrm{gad}$, entering round $k + 1$). Note the counter update $\sigma$ is applied once on entry to each round $0, 1, \dots, K$ (so $i' = i + (K + 1)\sigma$).
  - Round $0$ is forced by the start chain to encode the integer $x_0 = 0$ (all $B$ bits $0$, carry $c_0 = 1$, $c_j = 0$ for $j \ge 1$).
  - For every round $k$ with $k < K$, step $1 + (k+1)B$ satisfies $\mathrm{gad}$, so $\psi_{\mathrm{round}}$ enforces: (i) $x_k \ne M - 1$ (some bit disagrees with $m_j$), and (ii) $\psi_{\mathrm{inc}}$ holds at every bit $j = 0, \dots, B-1$. Together with the graph-enforced carry rule $c_0 = 1$ and $c_{j+1} = v_j \wedge c_j$, by induction on $j$ we have $c_j = 1 \iff v_0 = \dots = v_{j-1} = 1$, and $\psi_{\mathrm{inc}}$ forces $v'_j = v_j \oplus c_j$, i.e., $x_{k+1} = (x_k + 1) \bmod 2^B$.
  - Since $x_0 = 0$ and $0 \le M - 1 \le 2^B - 1$, by induction $x_k = k$ for all $0 \le k \le K$, and since $x_k \ne M - 1$ for $k < K$ while $\psi_{\mathrm{round}}$ at $k = K$ forces $x_K = M - 1$ (all $B$ bits satisfy $\mathrm{ok\_end}$), we must have $K = M - 1$ and $i' = i + M\sigma$. In particular, if $\sigma = -1$ and $i < M$, then the $\sigma = -1$ transition entering round $i$ (where $i \le M - 1$) is disabled, so no valid play reaches $\mathrm{real}$. Conversely, if $i + M\sigma \ge 0$, the unique choice $v'_j = \mathrm{bit}_j(k + 1)$ at each round $0 \le k < M - 1$ and exiting at $k = M - 1$ yields a valid segment $\gamma_e$ reaching $(q', i + M\sigma)$ satisfying $\psi_{\mathrm{step}}$. $\square$

Now translate the fixed $\mathrm{CTL}$ formula $\Phi_0$ inductively to a $\mathrm{CTL}^*$ formula $\tau(\Phi_0)$:
- $\tau(\rho) = \rho$ for $\rho \in \mathcal{P}$, $\tau(\neg\varphi) = \neg\tau(\varphi)$, $\tau(\varphi_1 \wedge \varphi_2) = \tau(\varphi_1) \wedge \tau(\varphi_2)$;
- $\tau(\mathrm{EX}\,\varphi) = \mathrm{E}\big(\psi_{\mathrm{step}} \wedge \mathrm{X}((\neg\mathrm{real})\,\mathrm{U}\,(\mathrm{real} \wedge \tau(\varphi)))\big)$;
- $\tau(\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)) = \mathrm{E}\big((\mathrm{real} \to (\tau(\varphi_1) \wedge \psi_{\mathrm{step}}))\,\mathrm{U}\,(\mathrm{real} \wedge \tau(\varphi_2))\big)$;
- $\tau(\mathrm{E}(\varphi_1\,\mathrm{WU}\,\varphi_2)) = \tau(\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)) \;\vee\; \mathrm{E}\big(\mathrm{G}(\mathrm{real} \to (\tau(\varphi_1) \wedge \psi_{\mathrm{step}}))\big)$.

Finally, set
$$\Phi' := \mathrm{E}\big(\psi_{\mathrm{step}} \wedge \mathrm{X}((\neg\mathrm{real})\,\mathrm{U}\,(\mathrm{real} \wedge \tau(\Phi_0)))\big).$$

Because $\Phi_0$ is **fixed** ($|\Phi_0| = O(1)$), $|\tau(\Phi_0)| = O(2^{|\Phi_0|} \cdot B^2) = O(B^2)$ and $|\Phi'| = O(B^2)$! (Note: the specific formula $\varphi_L$ in [GHOW10] Lemma 17 doesn't even use $\mathrm{WU}$, so even for non-fixed $\mathrm{WU}$-free $\mathrm{CTL}$ formulas, $|\Phi'| = O(|\Phi_0| \cdot B^2)$.)

**Lemma 4.** For every $q \in Q$, $i \in \mathbb{N}$, and every subformula $\varphi$ of $\Phi_0$:
$$(T(\mathcal{S}), q(i)) \models \varphi \iff \mathcal{P}, q, i \models \tau(\varphi).$$
Consequently, $(T(\mathcal{S}), q_0(i_0)) \models \Phi_0 \iff \mathcal{P}, q_{\mathrm{init}}, 0 \models \Phi'$.

*Proof.* By structural induction on $\varphi$. Boolean cases are trivial.
- $\mathrm{EX}\,\varphi$: by Lemma 3, a maximal play $\rho$ from $(q, i)$ satisfies $\psi_{\mathrm{step}} \wedge \mathrm{X}((\neg\mathrm{real})\,\mathrm{U}\,(\mathrm{real} \wedge \tau(\varphi)))$ iff its first $\mathrm{real}$ state after step $0$ is some $(q', i')$ with $q(i) \to q'(i')$ in $T(\mathcal{S})$ and $\mathcal{P}, q', i' \models \tau(\varphi)$, which by IH is equivalent to $(T(\mathcal{S}), q'(i')) \models \varphi$. (Every finite witness $(q, i) \to (q', i')$ extends to a maximal play in $\mathcal{P}$.)
- $\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)$: if $\rho$ witnesses $\tau(\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2))$ with target index $t_K$ satisfying $\mathrm{real} \wedge \tau(\varphi_2)$, let $0 = t_0 < t_1 < \dots < t_K$ be all indices in $[0, t_K]$ where $\mathrm{real}$ holds. For every $0 \le k < K$, $\rho_{\ge t_k} \models \tau(\varphi_1) \wedge \psi_{\mathrm{step}}$, so by Lemma 3 and IH, $\rho_{t_k} \to \rho_{t_{k+1}}$ is a valid transition in $T(\mathcal{S})$ with $\rho_{t_k} \models \varphi_1$, and $\rho_{t_K} \models \varphi_2$. Conversely, given a witness $q_0(i_0) \to \dots \to q_K(i_K)$ in $T(\mathcal{S})$, concatenating the valid gadget segments $\gamma_{e_k}$ and extending arbitrarily from $q_K(i_K)$ to a maximal play yields a witness in $\mathcal{P}$.
- $\mathrm{E}(\varphi_1\,\mathrm{WU}\,\varphi_2)$: the first disjunct matches $\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)$. This matches [GHOW10] p. 4's exact infinite-path semantics for $\mathrm{E}(\varphi_1\,\mathrm{WU}\,\varphi_2)$ (either $\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)$ or $\exists s_0, s_1, \dots \in S : \forall i \ge 0,\; (T, s_i) \models \varphi_1 \wedge s_i \to s_{i+1}$; note also [GHOW10] Lemma 17's fixed formula $\varphi_L$ already uses only $\mathrm{EF}/\mathrm{EX}/\mathrm{EU}$). For the second disjunct, note $\psi_{\mathrm{step}}$ forces a strictly later $\mathrm{real}$ state (via strong $\mathrm{U}$), so any maximal play $\rho$ satisfying $\mathrm{G}(\mathrm{real} \to (\tau(\varphi_1) \wedge \psi_{\mathrm{step}}))$ must be infinite and visit $\mathrm{real}$ at an infinite sequence of indices $0 = t_0 < t_1 < t_2 < \dots$, yielding an infinite path $q(i) = \rho_{t_0} \to \rho_{t_1} \to \dots$ in $T(\mathcal{S})$ satisfying $\varphi_1$ at every step; conversely, concatenating the segments $\gamma_{e_k}$ of any infinite path in $T(\mathcal{S})$ satisfying $\varphi_1$ forever produces an infinite play in $\mathcal{P}$ satisfying $\mathrm{G}(\mathrm{real} \to (\tau(\varphi_1) \wedge \psi_{\mathrm{step}}))$.

Finally, since $q_{\mathrm{init}}$ has only the single macro-edge $e_{\mathrm{init}} = (q_{\mathrm{init}}, +i_0, q_0)$ (with $\mathrm{real}$ on $q_0$ and $\neg\mathrm{real}$ on all intermediate vertices), Lemma 3 yields $\mathcal{P}, q_{\mathrm{init}}, 0 \models \Phi' \iff \mathcal{P}, q_0, i_0 \models \tau(\Phi_0) \iff (T(\mathcal{S}), q_0(i_0)) \models \Phi_0$. $\square$

Clearly $(\mathcal{P}, q_{\mathrm{init}}, 0, \Phi')$ is computable in polynomial time from $(\mathcal{S}, q_0, i_0, \Phi_0)$. Therefore $\mathrm{CTL}^*$ model-checking on non-succinct OCPs (and hence also on succinct SOCPs) is **$\mathrm{EXPSPACE}$-hard**. Combining Sections 2 and 3 establishes $\mathrm{EXPSPACE}$-completeness for both models. $\blacksquare$

---

## Verification

See [verify.py](verify.py) (pure Python stdlib, exact integer/boolean/set arithmetic, self-contained zero-float AST audit):
- **Suite 0:** Built-in AST audit confirming zero `float`/`complex` constants or names and zero `/`, `//`, `**`, `%` operators.
- **Suite 1a:** Exact finite- and lasso-infinite trace equivalence (Lemma 1) of the NNF $(\mathrm{X}_s, \mathrm{X}_w, \mathrm{U}, \mathrm{R})$ generalized Büchi automaton against direct semantics.
- **Suite 1b:** Full $\mathrm{SOCP}/\mathrm{OCP} + \mathrm{CTL}^*$ reduction to a unary, zero-test-free, deadlock-free 3-color one-counter parity game $\mathcal{G}$ (starting at counter $0$) solved by exact Zielonka against an independent bounded-counter $\mathrm{CTL}^*$ evaluator.
- **Suite 2a/2b:** Exhaustive verification of Lemma 3 ($B \in \{1, 2, 3\}$, all $M \in [1, 2^B - 1]$, signs $\pm 1$, $i \in [0, 2^B + 1]$, and zero-test elimination), plus an **unpruned brute-force raw-path check** for $B = 2$ (all paths length $\le 10$, zero gadget pruning) and a **negative mutation test** (dropping `(z & c) -> X^2 o` from $\psi_{\mathrm{inc}}$ immediately yields cheat endpoints).
- **Suite 2c:** End-to-end Lemma 4 verification directly evaluating the **literal translated $\mathrm{CTL}^*$ ASTs `tau_ctl(phi, psi_step)` and $\Phi'$** on the constructed unary zero-test-free OCP (including a $B = 2$ SOCA with 100% unpruned raw-path `psi_step` evaluation and two $B = 3$ SOCAs covering binary weights, $i_0 = 0$ and $i_0 > 0$, zero-tests, deadlocks, `EX`, `EU`, `EF`, and `EWU`).

---

## References

1. **[Vester15]** Steen Vester, *Model-checking Quantitative Alternating-time Temporal Logic on One-counter Game Models*, `arXiv:1409.5681v1` (2014); published as *On the Complexity of Model-Checking Branching and Alternating-Time Temporal Logics in One-Counter Systems*, ATVA 2015, LNCS 9364, pp. 361–377 (2015), `doi:10.1007/978-3-319-24953-7_27`.
2. **[Serre06]** Olivier Serre, *Parity Games Played on Transition Graphs of One-Counter Processes*, FoSSaCS 2006, LNCS 3921, pp. 337–351 (2006), `doi:10.1007/11690634_23`.
3. **[GHOW10]** Stefan Göller, Christoph Haase, Joël Ouaknine, and James Worrell, *Model Checking Succinct and Parametric One-Counter Automata*, ICALP 2010 (Part II), LNCS 6199, pp. 575–586 (2010), `doi:10.1007/978-3-642-14162-1_48`.
4. **[GL13]** Stefan Göller and Markus Lohrey, *Branching-Time Model Checking of One-Counter Processes and Timed Automata*, SIAM J. Comput. **42**(3):884–923 (2013), `doi:10.1137/120876435`.
5. **[EKS01]** Javier Esparza, Antonín Kučera, and Stefan Schwoon, *Model-Checking LTL with Regular Valuations for Pushdown Systems*, TACS 2001, LNCS 2215, pp. 316–339 (2001), `doi:10.1007/3-540-45500-0_16`; journal version: *Inform. and Comput.* **186**(2):355–376 (2003), `doi:10.1016/S0890-5401(03)00139-1`.

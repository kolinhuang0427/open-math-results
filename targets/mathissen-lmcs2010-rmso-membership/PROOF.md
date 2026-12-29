# Resolution of Membership Decidability in $\mathrm{RMSO}(\mathbb{K})$ (`mathissen-lmcs2010-rmso-membership`)

**Answer:** **NO in general** (for computable commutative semirings $\mathbb{K}$ — **$\Sigma^0_1$-hard / undecidable**), alongside a **sharp positive theorem: YES for $(\mathbb{N}, +, \cdot, 0, 1)$** (both on plain words and on nested words)!

Specifically, we settle Christian Mathissen's open question in *Weighted Logics for Nested Words and Algebraic Formal Power Series*, *Logical Methods in Computer Science* **6**(1:5):1–34, 2010 (`doi:10.2168/LMCS-6(1:5)2010`, §3, p. 7) — *"it is not clear whether membership in $\mathrm{RMSO}(\mathbb{K})$ can be decided"* — via two completely self-contained theorems (noting the exact relation to Droste–Fülöp–Kószó 2023):

- **Theorem 1 (General Negative Answer — Undecidable / $\Sigma^0_1$-hard).** There exists an explicit, fixed, computable, commutative, additively idempotent (hence additively locally finite), past-finite, zero-sum-free, zero-divisor-free semiring $\mathbb{K}_U$ with $0 \neq 1$ such that membership in $\mathrm{RMSO}(\mathbb{K}_U)$ is **undecidable** (indeed $\Sigma^0_1$-hard under many-one reduction from the halting problem $H_U$ of a fixed universal deterministic Turing machine $U$, and $\Sigma^0_1$-complete on the fragment $\{\forall y.\,((y=y)\land\forall x.\,c) : c \in \mathbb{K}_U\}$). The reduction uses the **unary** alphabet $\Delta = \{a\}$, produces quantifier-rank-2 first-order sentences $\Phi_m := \forall y.\,\bigl((y = y) \land \forall x.\,\{(m, 1)\}\bigr)$ containing **no** second-order quantifiers (and whose inner formula lies in $\mathrm{sRMSO}(\mathbb{K}_U)$), and works identically for **both** plain words and nested words, and under every standard Droste–Gastin (2007) / Mathissen (2010) variant of $\mathrm{RMSO}(\mathbb{K})$.
- **Theorem 2 (Positive Answer for the Natural Numbers $\mathbb{N}$).** For the standard natural-number semiring $\mathbb{K} = (\mathbb{N}, +, \cdot, 0, 1)$, membership in $\mathrm{RMSO}(\mathbb{N})$ is **decidable** — both on plain words $\Delta^+$ (or $\Delta^*$) and on nested words $\mathrm{NW}(\Delta)$ — for arbitrary input formulas $\varphi \in \mathrm{MSO}(\mathbb{N})$ (and across all variants of the $\forall X$ and $\land$ restrictions).

*(Prior-art disclosure: Droste, Fülöp, and Kószó, IJFCS **34**(6):633–653, 2023, established undecidability of the finite-image property for deterministic WFAs over a computable idempotent commutative past-finite ordered semiring. Theorem 1 is completely self-contained, requires only a 5-line universal-TM semiring $\mathbb{K}_U$ and a unary-alphabet `FO` sentence $\Phi_m$ with inner formula in `sRMSO`, and directly settles all variants of Mathissen's `RMSO(K)` question; Theorem 2 complements it by proving that the flagship fixed semiring $\mathbb{N}$ is decidable even on nested words.)*

---

## 1. Exact Definitions (Mathissen *LMCS 2010*, §§2–3, pp. 3–8; Droste–Gastin *TCS 2007*)

- A **commutative semiring** is $(K, +, \cdot, 0, 1)$ with $(K, +, 0)$ and $(K, \cdot, 1)$ commutative monoids, multiplication distributing over addition, $0 \cdot k = 0$, and $0 \neq 1$. It is **additively locally finite** if every finitely generated additive submonoid is finite, and **locally finite** if every finitely generated subsemiring is finite.
- A **nested word** over a finite alphabet $\Delta$ is $nw = (w, \nu)$ with $w = a_1 \cdots a_n \in \Delta^+$ ($n \ge 1$) and a well-matched nesting relation $\nu \subseteq [n]^2$ (`i < j`; injective and partial-functional; non-crossing: $i < i'$ with $\nu(i, j), \nu(i', j') \implies j < i' \text{ or } j' < j$). Position $i$ is a *call* if $\exists j.\, \nu(i, j)$, a *return* if $\exists j.\, \nu(j, i)$, and *internal* otherwise. The factor $nw[i, j]$ restricts $nw$ to $\{i, \dots, j\}$. (Plain words correspond to $\nu = \emptyset$.)
- **Weighted MSO logic** $\mathrm{MSO}(K, \Delta, \le, \nu)$:
  $$\varphi ::= k \mid \alpha \mid \neg \alpha \mid \varphi \lor \varphi \mid \varphi \land \varphi \mid \exists x.\,\varphi \mid \exists X.\,\varphi \mid \forall x.\,\varphi \mid \forall X.\,\varphi,$$
  where $k \in K$ and $\alpha \in \{x = y, \mathrm{Lab}_a(x), x \le y, \nu(x, y), x \in X\}$ (negation on atoms only). For any finite variable set $V \supseteq \mathrm{Free}(\varphi)$, $\llbracket \varphi \rrbracket_{K, V}(nw, \gamma) \in K$ interprets $\lor, \exists$ as $+, \sum$ and $\land, \forall$ as $\cdot, \prod$ (empty sum $= 0$, empty product $= 1$), and atoms/negated atoms as $\{0, 1\}$ characteristic functions.
- A series $S : \mathrm{NW}(\Delta)_V \to K$ is a **recognizable step function** if $S = \sum_{j=1}^r k_j \cdot \mathbf{1}_{L_j}$ for some $r \in \mathbb{N}$, $k_j \in K$, and regular nested-word languages $L_j \subseteq \mathrm{NW}(\Delta)_V$. Equivalently, $\mathrm{im}(S) \subseteq K$ is **finite** and every fiber $S^{-1}(c)$ ($c \in \mathrm{im}(S)$) is regular (if $S = \sum_{j=1}^r k_j \mathbf{1}_{L_j}$, every value is a subset sum $\sum_{j \in I} k_j$, so $|\mathrm{im}(S)| \le 2^r$, and $S^{-1}(c) = \bigcup_{I : \sum_{j \in I} k_j = c} (\bigcap_{j \in I} L_j \cap \bigcap_{j \notin I} L_j^c)$ is regular; conversely, $S = \sum_{c \in \mathrm{im}(S)} c \cdot \mathbf{1}_{S^{-1}(c)}$).
- **Restricted MSO logic $\mathrm{RMSO}(K)$** (Droste–Gastin 2007; Mathissen 2010, p. 7): a formula $\varphi \in \mathrm{MSO}(K)$ belongs to $\mathrm{RMSO}(K)$ if:
  1. *(Set quantifier condition)* every subformula $\forall X.\,\psi$ either is forbidden (strict DG07 variant), requires $\psi$ to be **syntactically unambiguous** (generated by the unambiguous grammar $\chi^+$/$\chi^-$ of Mathissen Def. 3.4(1), p. 8 — note that merely forbidding constants $k \in \mathbb{N}$ does *not* suffice under weighted semantics $\lor = +$, since $\psi = (x = x) \lor (x = x)$ evaluates to $2$ and $\llbracket \forall X.\,\psi \rrbracket_{\mathbb{N}}(a^n, \emptyset) = 2^{2^n}$ is non-regular), or requires $\psi$ to be evaluated under classical Boolean semantics $\mathbf{1}_{L(\psi)}$, or requires $\llbracket \psi \rrbracket_{K, V}$ to be a recognizable $\{0, 1\}$-valued function (taking values in $\{0, 1\}$ with regular support);
  2. *(First-order universal condition — the core semantic restriction)* for every subformula $\forall x.\,\psi$, the semantics $\llbracket \psi \rrbracket_{K, V \cup \{x\}}$ is a **recognizable step function**;
  3. *(Optional conjunction condition)* in variants restricting $\psi_1 \land \psi_2$, either both are recognizable step functions or one is recognizable (note: in Theorem 1, the sole conjunction is $(y = y) \land \forall x.\,\{(m, 1)\}$ where $(y = y)$ is Boolean / a recognizable step function and $\forall x.\,\{(m, 1)\}$ is recognizable; in Theorem 2, once (1)–(2) pass, rewriting each step function under $\forall x$ as $\bigvee_{c=0}^B (c \land \chi_c^+)$ and each semantic-Boolean $\psi$ under $\forall X$ as $\chi_1^+$ yields an equivalent formula in $\mathrm{sRMSO}(\mathbb{N})$, so every subformula is automatically recognizable by Mathissen's Theorem 3.6(a), and checking whether a conjunct is a recognizable step function is also decidable via $\mathrm{IsBounded}$).

*(Remark: A **computable** commutative semiring has a canonical decidable encoding of elements with total recursive $+$, $\cdot$, and equality test.)*

---

## 2. Theorem 1 — Undecidability ($\Sigma^0_1$-Hardness) for a Fixed Computable Commutative Semiring $\mathbb{K}_U$

**Proof.** Fix any universal deterministic Turing machine $U$ whose halting set $H_U := \{m \in \mathbb{N} : U \text{ halts on input } m\}$ is undecidable ($\Sigma^0_1$-complete). For each $m \in \mathbb{N}$, let $T_m \in \mathbb{N}_{\ge 1} \cup \{\infty\}$ be the exact halting time of $U$ on input $m$ (counting steps so "$U$ halts on $m$ within $t$ steps" $\iff T_m \le t$; if $U$ never halts on $m$, $T_m = \infty$).

### Step 1: The Commutative Monoid $(M_U, \odot, 1)$
Set $M_U := (\mathbb{N} \times \mathbb{N}_{\ge 1}) \cup \{1, \bot\}$ (where $1, \bot$ are fresh distinct symbols). Define $\odot : M_U \times M_U \to M_U$ by:
- $1 \odot x = x \odot 1 := x$ for all $x \in M_U$;
- $\bot \odot x = x \odot \bot := \bot$ for all $x \in M_U$;
- for $(m_1, t_1), (m_2, t_2) \in \mathbb{N} \times \mathbb{N}_{\ge 1}$:
  $$(m_1, t_1) \odot (m_2, t_2) := \begin{cases} (m_1, t_1 + t_2) & \text{if } m_1 = m_2 \text{ and } U(m_1) \text{ does not halt within } t_1 + t_2 \text{ steps (i.e., } t_1 + t_2 < T_{m_1}\text{)}, \\ \bot & \text{otherwise.} \end{cases}$$

- **Identity & commutativity:** $1$ is the identity by definition, and $x \odot y = y \odot x$ by symmetry of $m_1 = m_2$ and $t_1 + t_2$.
- **Associativity:** Let $x, y, z \in M_U$. If any equals $1$, $(x \odot y) \odot z = x \odot (y \odot z)$ trivially. Else if any equals $\bot$, both sides equal $\bot$. Otherwise $x = (m_1, t_1), y = (m_2, t_2), z = (m_3, t_3)$ with $t_1, t_2, t_3 \ge 1$:
  - If $m_1, m_2, m_3$ are not all equal: if $m_1 \neq m_2$, then $(x \odot y) \odot z = \bot \odot z = \bot$, while $y \odot z$ is either $\bot$ (if $m_2 \neq m_3$ or $t_2 + t_3 \ge T_{m_2}$) or $(m_2, t_2 + t_3)$ with $m_2 \neq m_1$, giving $x \odot (y \odot z) = \bot$ in all cases. The cases $m_2 \neq m_3$ and $m_1 \neq m_3$ follow symmetrically.
  - If $m_1 = m_2 = m_3 =: m$: since $t_1, t_3 \ge 1$, we have
    $$(t_1 + t_2 < T_m \text{ and } t_1 + t_2 + t_3 < T_m) \iff t_1 + t_2 + t_3 < T_m \iff (t_2 + t_3 < T_m \text{ and } t_1 + t_2 + t_3 < T_m).$$
    Hence both sides equal $(m, t_1 + t_2 + t_3)$ if $t_1 + t_2 + t_3 < T_m$, and $\bot$ otherwise.

### Step 2: The Computable Commutative Semiring $\mathbb{K}_U$
Define $\mathbb{K}_U := (\mathcal{P}_{\mathrm{fin}}(M_U),\, \cup,\, \odot,\, \emptyset,\, \{1\})$, where for finite subsets $A, B \subseteq M_U$,
$$A \odot B := \{a \odot b : a \in A,\; b \in B\}.$$
Then:
- $(\mathcal{P}_{\mathrm{fin}}(M_U), \cup, \emptyset)$ is a commutative, **idempotent** (hence additively locally finite) monoid;
- $(\mathcal{P}_{\mathrm{fin}}(M_U), \odot, \{1\})$ is a commutative monoid (inheriting commutativity, associativity, and identity from $M_U$);
- $A \odot (B \cup C) = (A \odot B) \cup (A \odot C)$ and $A \odot \emptyset = \emptyset$;
- $0_{\mathbb{K}_U} = \emptyset \neq \{1\} = 1_{\mathbb{K}_U}$;
- **zero-divisor-free and zero-sum-free:** $A, B \neq \emptyset \implies A \odot B \neq \emptyset$ and $A \cup B \neq \emptyset$;
- **past-finite** under the natural order $A \le B \iff A \cup B = B \iff A \subseteq B$ (every element has at most $2^{|B|}$ predecessors);
- **computable:** representing elements as sorted duplicate-free finite lists over $M_U$, equality and $\cup$ are elementary, and computing $a \odot b$ only requires simulating $U(m)$ for $t_1 + t_2$ steps (always terminating).

### Step 3: Exact Many-One Reduction from $H_U$
Fix the unary alphabet $\Delta := \{a\}$. Given $m \in \mathbb{N}$, construct (computably) the first-order formula $\varphi_m$ (with free variable $y$) and sentence $\Phi_m$:
$$\varphi_m := (y = y) \land \forall x.\, \{(m, 1)\}, \qquad \Phi_m := \forall y.\, \varphi_m.$$
*(Here $\{(m, 1)\} \in \mathbb{K}_U$ is a single semiring constant; $\Phi_m$ has quantifier rank $2$, no $\exists$, no $\forall X$, and even $\varphi_m \in \mathrm{sRMSO}(\mathbb{K}_U)$ since the inner subformula $\{(m, 1)\}$ is a constant and $(y = y)$ is atomic/Boolean.)*

For every nested word $nw = (a^n, \nu) \in \mathrm{NW}(\{a\})$ ($n \ge 1$) and every $j \in [n]$:
$$\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}\bigl(nw, [y \mapsto j]\bigr) = \{1\} \odot \{(m, 1)\}^{\odot n} = \begin{cases} \{(m, n)\} & \text{if } n = 1 \text{ or } n < T_m, \\ \{\bot\} & \text{if } n \ge \max(2, T_m). \end{cases}$$
*(Check by induction on $n \ge 1$: for $n = 1$, $\{(m, 1)\}^{\odot 1} = \{(m, 1)\}$. For $n \ge 2$: if $n - 1 < T_m$ and $n < T_m$, then $\{(m, n-1)\} \odot \{(m, 1)\} = \{(m, n)\}$; otherwise either the inductive factor is $\{\bot\}$ or $n \ge T_m$, giving $\{\bot\}$! Note also that if $\varepsilon$ is included ($n = 0$), $\llbracket \Phi_m \rrbracket_{\mathbb{K}_U}(\varepsilon) = \{1\}$, which does not affect either case below.)*

- **If $m \in H_U$ ($T_m < \infty$):** Let $N_m := \max(2, T_m)$. Then $\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}$ takes only finitely many values:
  $$\mathrm{im}\bigl(\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}\bigr) = \bigl\{\{(m, n)\} : 1 \le n < N_m\bigr\} \cup \{\{\bot\}\}.$$
  Every fiber is a length-defined set $L_n := \{(nw, [y \mapsto j]) : |nw| = n\}$ ($1 \le n < N_m$) or $L_{\ge N_m} := \{(nw, [y \mapsto j]) : |nw| \ge N_m\}$, each manifestly regular on both plain words and nested words (a finite automaton / NWA simply counts length up to $N_m$, ignoring $\nu$). Thus $\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}$ is a recognizable step function! Since the only other $\forall$-subformula of $\Phi_m$ is $\forall x.\, \{(m, 1)\}$ (whose body is a constant, hence a recognizable step function), we obtain $\Phi_m \in \mathrm{RMSO}(\mathbb{K}_U)$ (under every variant of $\mathrm{RMSO}$).
- **If $m \notin H_U$ ($T_m = \infty$):** For every $n \ge 1$, taking $nw_n := (a^n, \emptyset)$ and $j := 1$, we have $\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}(nw_n, [y \mapsto 1]) = \{(m, n)\}$. These elements are pairwise distinct for all $n \ge 1$, so $\mathrm{im}(\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}})$ is **infinite**. Therefore $\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}$ is not a recognizable step function, and $\Phi_m \notin \mathrm{RMSO}(\mathbb{K}_U)$.

Hence $\Phi_m \in \mathrm{RMSO}(\mathbb{K}_U) \iff m \in H_U$. Because $H_U$ is undecidable ($\Sigma^0_1$-complete), membership in $\mathrm{RMSO}(\mathbb{K}_U)$ is undecidable ($\Sigma^0_1$-hard; and in fact $\Sigma^0_1$-complete on the image of the reduction, and $\Sigma^0_1$-hard in general — note: membership in `RMSO(K_U)` is also strictly undecidable for plain words $\Delta^+$ or $\Delta^*$ and even for the fragment of formulas $\forall y.\, \varphi$ with $\varphi \in \mathrm{sRMSO}(\mathbb{K}_U)$). $\square$

*(Check on $\Phi_m$ being $\Sigma^0_1$-complete if restricted to `∀y. ∀x. c`? Yes: checking $\forall x.\, c$ is a step function tests whether the cyclic subsemigroup $\{c^{\odot n} : n \ge 1\}$ is finite, which is $\Sigma^0_1$-complete in $\mathbb{K}_U$ because $c = \{a_1, \dots, a_r\}$ has finite cyclic powers iff for every $a_i = (m_i, t_i)$, $m_i \in H_U$ — and when all $m_i \in H_U$, the finite sequence $\{c^{\odot n} : n \ge 1\}$ is eventually periodic, so all fibers of $\llbracket \forall x.\, c \rrbracket$ are length-defined and hence regular.)*

---

## 3. Theorem 2 — Decidability of Membership in $\mathrm{RMSO}(\mathbb{N})$ (Words and Nested Words)

Let $\mathbb{N} = (\mathbb{N}, +, \cdot, 0, 1)$. We prove that membership in $\mathrm{RMSO}(\mathbb{N})$ is **decidable** for every $\varphi \in \mathrm{MSO}(\mathbb{N}, \Delta, \le, \nu)$ (and every finite $V \supseteq \mathrm{Free}(\varphi)$).

### Lemma 1 (Finite Homomorphic Projections & Deterministic Matrix-Summary NWAs)
For each $B \in \mathbb{N}_{\ge 1}$, define the finite commutative semiring $\mathbb{S}_{B+2} := (\{0, 1, \dots, B, \infty\}, \oplus_B, \odot_B, 0, 1)$ by equipping it with the unique operations making the surjection
$$h_B : \mathbb{N} \to \mathbb{S}_{B+2}, \qquad h_B(n) := \begin{cases} n & \text{if } n \le B, \\ \infty & \text{if } n > B, \end{cases}$$
a semiring homomorphism (explicitly: $a \oplus_B b = h_B(a + b)$ and $a \odot_B b = h_B(a \cdot b)$, interpreting $\infty$ as $B + 1$; check well-definedness: if $a > B$ and $b \ge 0$ then $a + b > B$, and if $a > B$ and $b \ge 1$ then $a b > B$, while $\infty \odot_B 0 = 0$). Then:
1. By structural induction on $\psi \in \mathrm{MSO}(\mathbb{N})$ (writing $h_B(\psi)$ for $\psi$ with each constant $k \in \mathbb{N}$ replaced by $h_B(k)$; since $h_B(0) = 0$, $h_B(1) = 1$, and $h_B$ preserves finite sums and products, including empty ones), for every finite $V \supseteq \mathrm{Free}(\psi)$ and every $(nw, \gamma)$,
   $$\llbracket h_B(\psi) \rrbracket_{\mathbb{S}_{B+2}, V}(nw, \gamma) = h_B\bigl(\llbracket \psi \rrbracket_{\mathbb{N}, V}(nw, \gamma)\bigr).$$
2. Because $\mathbb{S}_{B+2}$ is finite (hence locally finite), by Mathissen's Theorem 3.6(c) (constructive, p. 19, applied over the extended alphabet $\Delta_V := \Delta \times \{0, 1\}^{|V|}$), the series $\llbracket h_B(\psi) \rrbracket_{\mathbb{S}_{B+2}, V}$ is effectively recognizable by a WNWA $\mathcal{B} = (Q, \iota, \delta, \kappa)$ over $\mathbb{S}_{B+2}$.
3. For **every** $c \in \mathbb{S}_{B+2}$, the fiber $L_c(\psi) := \llbracket h_B(\psi) \rrbracket_{\mathbb{S}_{B+2}, V}^{-1}(c)$ (restricted to valid encodings for $V$) is effectively recognized by a **complete deterministic** NWA $\mathcal{D}_c$ over $\Delta_V$: track the finite summary matrix $M \in \mathbb{S}_{B+2}^{Q \times Q}$ of total weights of runs inside the current nesting frame (initialized to the identity matrix $I$ on entry / after each call; updated on internal letter $g$ by $M' = M \cdot \delta_{\mathrm{int}}(\cdot, g, \cdot)$; pushing $(M, g_{\mathrm{call}})$ at a call and resetting to $I$; and popping $(M_{\mathrm{prev}}, g_{\mathrm{call}})$ at the matching return $g_{\mathrm{ret}}$ to set
   $$M_{\mathrm{new}}[p, r] := \bigoplus_{p_0, q_0, q_1 \in Q} M_{\mathrm{prev}}[p, p_0] \odot_B \delta_{\mathrm{call}}(p_0, g_{\mathrm{call}}, q_0) \odot_B M[q_0, q_1] \odot_B \delta_{\mathrm{ret}}(q_1, p_0, g_{\mathrm{ret}}, r),$$
   accepting iff $\bigoplus_{p, q \in Q} \iota(p) \odot_B M[p, q] \odot_B \kappa(q) = c$), intersected with the complete deterministic NWA enforcing singleton support for every first-order variable in $V$ (essential especially for $c = 0$, since invalid encodings receive weight $0$). *(Note on NWA convention: this stack-symbol NWA is immediately equivalent to Mathissen Def. 2.3's state-pushing NWA used in Lemma 3 by storing the current frame's opening call symbol $g_{\mathrm{call}}$ in the state $(M, g_{\mathrm{call}})$, restoring the caller's opening symbol on return.)*

*(In particular, for $B = 1$ we obtain the 3-element semiring $\mathbb{S}_3 = (\{0, 1, \infty\}, \oplus_1, \odot_1, 0, 1)$, yielding effectively computable deterministic NWAs for $L_0(\psi)$, $L_1(\psi)$, $L_{>0}(\psi) := L_1(\psi) \cup L_\infty(\psi)$, and $L_{\ge 2}(\psi) := L_\infty(\psi)$!)*

### Lemma 2 (Boundedness $\iff$ Recognizable Step Function over $\mathbb{N}$)
A formula $\psi \in \mathrm{MSO}(\mathbb{N})$ (with free variables in $V$) defines a recognizable step function $\llbracket \psi \rrbracket_{\mathbb{N}, V}$ **if and only if** $\mathrm{im}(\llbracket \psi \rrbracket_{\mathbb{N}, V})$ is finite (equivalently, $\exists B \in \mathbb{N}$ such that $\llbracket \psi \rrbracket_{\mathbb{N}, V}(nw, \gamma) \le B$ for all $(nw, \gamma)$).

*Proof.* ($\Rightarrow$) Every step function has finite image. ($\Leftarrow$) If $\llbracket \psi \rrbracket_{\mathbb{N}, V} \le B$ everywhere (take $B \ge 1$), then for every $c \in \{0, \dots, B\}$, $\llbracket \psi \rrbracket_{\mathbb{N}, V}^{-1}(c) = (h_B \circ \llbracket \psi \rrbracket_{\mathbb{N}, V})^{-1}(c) = \llbracket h_B(\psi) \rrbracket_{\mathbb{S}_{B+2}, V}^{-1}(c)$, which is regular by Lemma 1(3). $\square$

### Lemma 3 (Deciding Uniform Count-Boundedness via Bottom-Up Tree Automata)
Given a finite variable set $V$, a second-order variable $X \notin V$, and a regular language $R \subseteq \mathrm{NW}(\Delta)_{V \cup \{X\}}$ (given by a complete deterministic NWA $\mathcal{A} = (Q, q_0, \delta_{\mathrm{call}}, \delta_{\mathrm{int}}, \delta_{\mathrm{ret}}, F)$ over $\Gamma \times \{0, 1\}$, where $\Gamma := \Delta_V$), it is **decidable** whether there exists $C \in \mathbb{N}$ such that
$$\forall (nw, \gamma) \in \mathrm{NW}(\Delta)_V,\qquad \bigl|\{T \subseteq \mathrm{dom}(nw) : (nw, \gamma[X \mapsto T]) \in R\}\bigr| \le C.$$
*(The same holds for a first-order variable $x \notin V$, by encoding $x$ as a set variable $X$ and intersecting $\mathcal{A}$ with the deterministic NWA asserting $|X| = 1$.)*

*Proof.* First intersect $\mathcal{A}$ with the complete deterministic NWA checking that every first-order variable in $V$ is assigned to exactly one position in $\mathrm{dom}(nw)$ (and keeping $\mathcal{A}$ complete deterministic). Let $\Sigma_\Gamma := \{\bot\} \cup \{\mathrm{int}_g : g \in \Gamma\} \cup \{\mathrm{match}_{g_1, g_2} : g_1, g_2 \in \Gamma\}$ be the ranked alphabet with $\mathrm{ar}(\bot) = 0$, $\mathrm{ar}(\mathrm{int}_g) = 1$, and $\mathrm{ar}(\mathrm{match}_{g_1, g_2}) = 2$. Define the well-known bijection $\tau$ from well-matched nested words (including $\varepsilon$) over $\Gamma$ to $T_{\Sigma_\Gamma}$ by:
- $\tau(\varepsilon) := \bot$;
- if position $1$ is internal with label $g_1$: $\tau(nw) := \mathrm{int}_{g_1}(\tau(nw[2, n]))$;
- if $\nu(1, j)$ with labels $g_1, g_j$: $\tau(nw) := \mathrm{match}_{g_1, g_j}(\tau(nw[2, j-1]),\, \tau(nw[j+1, n]))$.

Construct the nondeterministic bottom-up finite tree automaton (FTA) $\mathcal{T} = (S, \Sigma_\Gamma, \Delta_{\mathcal{T}}, F_{\mathcal{T}})$ with state set $S := (Q \times Q) \times \{0, 1, \bot\}^2$, final states $F_{\mathcal{T}} := \{((q_0, q_f), t_1, t_2) : q_f \in F\}$, and transitions:
- $\bot \to ((p, p), \bot, \bot)$ for every $p \in Q$;
- $\mathrm{int}_g(((p', q'), \_, \_)) \to ((p, q'), b, \bot)$ for every $p \in Q, b \in \{0, 1\}$ with $\delta_{\mathrm{int}}(p, (g, b)) = p'$;
- $\mathrm{match}_{g_1, g_2}(((p_1, q_1), \_, \_),\, ((p_2, q_2), \_, \_)) \to ((p, q_2), b_1, b_2)$ for every $p \in Q, b_1, b_2 \in \{0, 1\}$ with $\delta_{\mathrm{call}}(p, (g_1, b_1)) = p_1$ and $\delta_{\mathrm{ret}}(q_1, p, (g_2, b_2)) = p_2$.

We claim that for every $(nw, \gamma) \in \mathrm{NW}(\Delta)_V$, there is an **exact bijection** between $\{T \subseteq \mathrm{dom}(nw) : (nw, \gamma[X \mapsto T]) \in R\}$ and the set of accepting runs of $\mathcal{T}$ on $\tau(nw, \gamma)$:
- Given $T$ accepted by $\mathcal{A}$ with unique run $(q_0, \dots, q_n)$ ($q_n \in F$), label each subtree representing $nw[s, e]$ (with $s > e$ for $\bot$, staying at $q_{s-1}$) by $((q_{s-1}, q_e), t_1, t_2)$ where $t_1 = \mathbf{1}[s \in T], t_2 = \bot$ for `int`, $(t_1, t_2) = (\mathbf{1}[s \in T], \mathbf{1}[j \in T])$ for `match` (where $j$ is the unique position with $\nu(s, j)$), and $(\bot, \bot)$ for $\bot$. All rules hold and the root is in $F_{\mathcal{T}}$.
- Conversely, given any accepting run $\rho$ of $\mathcal{T}$ on $\tau(nw, \gamma)$, the tags $(t_1, t_2)$ at every non-leaf node uniquely specify a subset $T(\rho) \subseteq [n]$. Top-down structural induction from the root (where $p = q_0$) shows that for every subtree representing $nw[s, e]$ whose parent invokes $\mathcal{A}$ in state $p$, the state $((p', q'), \_, \_)$ assigned by $\rho$ satisfies $p' = p$ (enforced by the transition rules) and $q'$ is the unique state reached by deterministic $\mathcal{A}$ on $(nw[s, e], \gamma[X \mapsto T(\rho)])$ from $p$. Thus $T(\rho)$ is accepted by $\mathcal{A}$, and $\rho$ is uniquely determined by $T(\rho)$.

Trim $\mathcal{T}$ to retain only states that are both reachable from leaves and co-reachable to $F_{\mathcal{T}}$ (note every remaining accepting tree encodes a valid $(nw, \gamma)$ with singleton FO assignments by our intersection step, and $n = 0$ contributes at most $1$ run). Then the desired uniform count bound exists **iff** $\mathcal{T}$ has **finite degree of ambiguity**, which is decidable in polynomial time by Seidl (*Acta Informatica* **26**(6):527–542, 1989). $\square$

### Lemma 4 (Recursive Decision Procedure $\mathrm{IsBounded}(\psi, V, D)$)
For every $\psi \in \mathrm{MSO}(\mathbb{N})$, finite $V \supseteq \mathrm{Free}(\psi)$, and regular language $D \subseteq \mathrm{NW}(\Delta)_V$ (given by a deterministic NWA), define $\mathrm{IsBounded}(\psi, V, D)$ recursively (alpha-renaming bound variables so they are fresh and disjoint from $V$):
1. **Atomic / negated atomic / constant $k \in \mathbb{N}$:** return `true`.
2. **$\psi_1 \lor \psi_2$:** return $\mathrm{IsBounded}(\psi_1, V, D) \;\land\; \mathrm{IsBounded}(\psi_2, V, D)$.
3. **$\psi_1 \land \psi_2$:** return $\mathrm{IsBounded}(\psi_1, V, D \cap L_{>0}(\psi_2)) \;\land\; \mathrm{IsBounded}(\psi_2, V, D \cap L_{>0}(\psi_1))$.
4. **$\exists x.\,\theta$:** let $D' := \{(nw, \gamma[x \mapsto i]) : (nw, \gamma) \in D,\, i \in \mathrm{dom}(nw)\}$; return
   $$\mathrm{IsBounded}(\theta, V \cup \{x\}, D') \;\land\; \mathrm{IsCountBounded}(D' \cap L_{>0}(\theta),\, x).$$
5. **$\exists X.\,\theta$:** let $D' := \{(nw, \gamma[X \mapsto T]) : (nw, \gamma) \in D,\, T \subseteq \mathrm{dom}(nw)\}$; return
   $$\mathrm{IsBounded}(\theta, V \cup \{X\}, D') \;\land\; \mathrm{IsCountBounded}(D' \cap L_{>0}(\theta),\, X).$$
6. **$\forall x.\,\theta$:** let $D_{\mathrm{pos}} := D \cap L_{>0}(\forall x.\,\theta)$ and $D_{\mathrm{pos}}' := \{(nw, \gamma[x \mapsto i]) : (nw, \gamma) \in D_{\mathrm{pos}},\, i \in \mathrm{dom}(nw)\}$; return
   $$\mathrm{IsBounded}(\theta, V \cup \{x\}, D_{\mathrm{pos}}') \;\land\; \mathrm{IsCountBounded}(D_{\mathrm{pos}}' \cap L_{\ge 2}(\theta),\, x).$$
7. **$\forall X.\,\theta$:** let $D_{\mathrm{pos}} := D \cap L_{>0}(\forall X.\,\theta)$ and $D_{\mathrm{pos}}' := \{(nw, \gamma[X \mapsto T]) : (nw, \gamma) \in D_{\mathrm{pos}},\, T \subseteq \mathrm{dom}(nw)\}$; return
   $$\mathrm{IsBounded}(\theta, V \cup \{X\}, D_{\mathrm{pos}}') \;\land\; \mathrm{IsCountBounded}(D_{\mathrm{pos}}' \cap L_{\ge 2}(\theta),\, X).$$

*(All languages $L_{>0}(\cdot)$ and $L_{\ge 2}(\cdot)$ are effectively computed as deterministic NWAs via Lemma 1 with $\mathbb{S}_3$, and every $\mathrm{IsCountBounded}$ call is decided by Lemma 3. Termination is immediate by structural induction on $\psi$.)*

**Claim:** $\mathrm{IsBounded}(\psi, V, D) = \mathtt{true}$ **if and only if** $\llbracket \psi \rrbracket_{\mathbb{N}, V}$ is uniformly bounded on $D$.

*Proof (structural induction on $\psi$).* All quantities lie in $\mathbb{N}$ (nonnegative, no cancellation!).
- **(1)** Bounded by $1$ or $k$.
- **(2)** $a + b \le B \implies a, b \le B$; conversely $a \le B_1, b \le B_2 \implies a + b \le B_1 + B_2$.
- **(3)** If $a b \le B$ on $D$, then whenever $b \ge 1$ we have $a \le a b \le B$ (and symmetrically for $b$). Conversely, if $a \le B_1$ on $D \cap \{b \ge 1\}$ and $b \le B_2$ on $D \cap \{a \ge 1\}$, then on $D$ either $a b = 0$ or $a b \le B_1 B_2$.
- **(4), (5)** On any $(nw, \gamma) \in D$, if $\sum_{u} \theta(u) \le B$, then $\theta(u) \le B$ for every $u$ AND $|\{u : \theta(u) \ge 1\}| \le \sum_u \theta(u) \le B$. Conversely, if $\theta(u) \le B_1$ on $D'$ and $|\{u : \theta(u) \ge 1\}| \le B_2$ on $D$, then $\sum_u \theta(u) \le B_1 B_2$ on $D$.
- **(6), (7)** Outside $D_{\mathrm{pos}}$, some factor is $0$ so $\prod_u \theta(u) = 0$. If $D_{\mathrm{pos}} = \emptyset$, the product is identically $0$ on $D$ (bounded by $0$, and $D_{\mathrm{pos}}' = \emptyset$ so both recursive checks hold vacuously). Otherwise on $(nw, \gamma) \in D_{\mathrm{pos}}$, every factor satisfies $\theta(u) \ge 1$: if $\prod_u \theta(u) \le B$ (with $B \ge 1$ since $D_{\mathrm{pos}} \neq \emptyset$), then every $\theta(u) \le B$ AND $2^{|\{u : \theta(u) \ge 2\}|} \le \prod_u \theta(u) \le B$, so $|\{u : \theta(u) \ge 2\}| \le \lfloor \log_2 B \rfloor$. Conversely, if $\theta(u) \le B_1$ (take $B_1 \ge 1$) on $D_{\mathrm{pos}}'$ and $|\{u : \theta(u) \ge 2\}| \le B_2$ on $D_{\mathrm{pos}}$, then $\prod_u \theta(u) \le B_1^{B_2}$ on $D_{\mathrm{pos}}$ (and $0$ on $D \setminus D_{\mathrm{pos}}$). $\square$

### Proof of Theorem 2
Given $\varphi \in \mathrm{MSO}(\mathbb{N})$ (and finite $V \supseteq \mathrm{Free}(\varphi)$):
1. For every subformula $\forall x.\,\psi$ (with active variable set $V_\psi$), run $\mathrm{IsBounded}(\psi, V_\psi, \mathrm{True}_{V_\psi})$ (where $\mathrm{True}_{V_\psi}$ is the deterministic NWA accepting all valid $(nw, \gamma)$ for $V_\psi$). By Lemmas 2 and 4, this decides whether $\llbracket \psi \rrbracket_{\mathbb{N}, V_\psi}$ is a recognizable step function.
2. For every subformula $\forall X.\,\psi$ (with active variable set $V_\psi$): in the strict variant, reject if any occurs; in the syntactically unambiguous variant (Mathissen Def. 3.4(1)), check syntactically whether $\psi$ lies in the unambiguous fragment ($\chi^+$ or $\chi^-$); in the classical-Boolean variant, evaluate $\psi$ via $\mathbf{1}_{L(\psi)}$; in the semantic-Boolean variant ($\llbracket \psi \rrbracket \in \{0, 1\}$ with regular support), compute $L_\infty(\psi)$ via Lemma 1 ($\mathbb{S}_3$) and test $L_\infty(\psi) = \emptyset$ (NWA emptiness, decidable in polynomial time; when empty, $L_1(\psi)$ is automatically regular by Lemma 1; on $\Delta^*$, when $\mathrm{Free}(\psi)$ has no FO variables, also check $\llbracket \psi \rrbracket(\varepsilon, [X \mapsto \emptyset]) \in \{0, 1\}$ even if $V_\psi$ contains an enclosing FO variable).
3. In variants restricting conjunctions $\psi_1 \land \psi_2$ to step functions, run $\mathrm{IsBounded}$ on $\psi_1$ and $\psi_2$ (and in variants requiring one conjunct to be recognizable, note that once (1)–(2) pass, rewriting each step function under $\forall x$ into $\bigvee_{c=0}^B (c \land \chi_c^+)$ and each semantic-Boolean $\psi$ under $\forall X$ into $\chi_1^+$ places the equivalent formula in $\mathrm{sRMSO}(\mathbb{N})$, so every subformula is automatically recognizable by Mathissen's Theorem 3.6(a)).

Accept iff every check passes. (The exact same proof works on plain words $\Delta^+$ or $\Delta^*$, replacing NWAs and Seidl 1989 by ordinary DFAs/NFAs and Weber–Seidl 1991.) $\square$

---

## 4. Verification & Explicit Scope

- **Zero-float exact verifier:** `.venv/bin/python -B -W error -u targets/mathissen-lmcs2010-rmso-membership/verify.py` (`PASS`, exit `0`, pure integer/finite-set arithmetic, hardened AST self-audit with import allowlist `{'ast', 'pathlib'}`, zero floats/complex, zero `/`, `//`, `%`, `**`, disallowed calls blocked) checks:
  1. **Theorem 1 ($\mathbb{K}_U$):** Commutative, idempotent, associative, distributive, identity, zero, zero-sum-free, and zero-divisor-free semiring axioms on an 8-element finite sample of $\mathbb{K}_U$ (and all $8^3 = 512$ monoid triples on a sample of $M_U$; past-finiteness is immediate analytically from $|2^B| = 2^{|B|}$) with concrete halting ($T_0 = 3, T_1 = 1$) and looping ($T_2 = \infty$) machines; exact evaluation of $\varphi_m$ for $1 \le n \le 8$, confirming finite image ($3$ elements for $T_0=3$, $2$ elements for $T_1=1$) and strictly distinct elements ($8$ for $T_2=\infty$), plus enumerating all $88$ well-matched nestings for $1 \le n \le 6$ (Motzkin counts $1+2+4+9+21+51=88$, while independence of $\varphi_m$ from $\nu$ holds by formula inspection);
  2. **Theorem 2 ($\mathbb{S}_3, \mathbb{S}_{B+2}$):** All commutative semiring axioms and homomorphism identities for $h_1 : \mathbb{N} \to \mathbb{S}_3$ and $h_3 : \mathbb{N} \to \mathbb{S}_5$ exhaustively on small integers;
  3. **Lemma 1 (summary-matrix deterministic NWA):** Exact equality between the matrix-summary deterministic NWA and brute-force sum-over-all-runs of a 2-state WNWA over $\mathbb{S}_3$ across **all** $858$ well-matched nested words of length $1 \le n \le 5$;
  4. **Lemma 3 (NWA $\to$ bottom-up FTA exact run bijection):** Exact 1-to-1 bijection (matching counts AND exact sets of accepted $X$-subsets $T \subseteq [n]$) between a 3-state deterministic NWA over $\{a, b\} \times \{0, 1\}$ and its bottom-up FTA $\mathcal{T}$ across **all** $186$ well-matched nested words of length $1 \le n \le 4$ (and all $2^n$ subsets $T$);
  5. **Lemma 4 (`IsBounded`):** Direct executable implementation of the recursive 7-case `IsBounded` procedure (`is_bounded_rec`) and exact $\mathrm{MSO}(\mathbb{N})$ evaluator (`eval_mso`) on finite-domain sets $D$ over $\{a, b\}$ (all $14$ words of lengths $1 \le n \le 3$, plus $n = 1..6$ numerical checks on Mathissen Example 3.3(2) and $n = 1..5$ on $2^{|w|_a}$), verifying the `or`/`and` (`D \cap L_{>0}`) recursion, `|{u: theta >= 1}| <= sum theta`, `2^|{u: theta >= 2}| <= prod theta`, `D_pos = empty`, `forall X. (forall x.(x=x) | forall x.(x=x))` yielding $2^{2^n}$, and the syntactically unambiguous Boolean body `forall X. forall x. ((Lab_a(x) & x in X) | (not Lab_a(x) & x notin X))`, plus `s_add(1, 1, 1) == "INF"` and `s_add(1, 0, 1) == 1`.
- **Explicit Scope / Non-Claims:**
  - Settles Mathissen's open question (`lmcs:854`, §3, p. 7) completely as stated for general commutative semirings (Theorem 1: **NO**, undecidable / $\Sigma^0_1$-hard) AND settles the flagship fixed semiring $\mathbb{N}$ (Theorem 2: **YES**, decidable on both plain words and nested words).
  - Does not claim a classification of membership decidability for every individual fixed semiring (e.g., $\mathbb{Z}$ or $\mathbb{Z}_{\min, +}$ or $\mathbb{Q}$).
  - In Theorem 2, invokes Mathissen's constructive Theorem 3.6(c) (finite semirings) and Theorem 3.6(a) (after rewriting into $\mathrm{sRMSO}(\mathbb{N})$) over Alur–Madhusudan's NWA model (Lemma 1(3) builds its deterministic NWA directly via summary matrices without invoking determinization), and Seidl (1989, *Acta Informatica* 26:527–542) finite-ambiguity decidability for reduced bottom-up FTAs (and Weber–Seidl 1991 for the plain-word specialization).
  - Not externally peer-reviewed; not formalized in Lean 4.

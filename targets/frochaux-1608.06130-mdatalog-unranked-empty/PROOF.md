# Complete Complexity Settlement of Monadic Datalog Emptiness on Unranked Labeled Trees with the Descendant-Axis

**Target:** André Frochaux and Nicole Schweikardt, *"Monadic Datalog Containment on Trees Using the Descendant-Axis"*, `arXiv:1608.06130v1` (`cs.LO`, 2016; *Proc. AMW 2016*, CEUR-WS Vol. **1644**, Paper 35), Section 5 (L892–918) and Table 1 (`tbl:results`).

---

## 1. Main Result & Scope

In `arXiv:1608.06130v1` (Section 5, Table 1), Frochaux and Schweikardt established $\mathsf{2EXPTIME}$-completeness for query containment and query equivalence of monadic Datalog ($\mathrm{mDatalog}$) with the descendant-axis on both ranked and unranked finite labeled trees, and for the emptiness problem on **ranked** trees, while leaving open the exact complexity of the **emptiness problem on finite unranked labeled trees** for both remaining descendant-axis schemas in Table 1:

> *"For unranked labeled trees, the emptiness problem for $\mathrm{mDatalog}(\tau_o^{\Child,\Desc})$ is in $\mathsf{2EXPTIME}$, but we currently do not have a matching $\mathsf{2EXPTIME}$-hardness result."* (`arXiv:1608.06130v1`, `main.tex` L892–894)
>
> Table 1 (`tbl:results`, `main.tex` L902–918): Unranked emptiness for both $\tau_u^{N \cup \{\Desc\}}$ ($N \subseteq \{\Root, \Leaf\}$) and $\tau_o^{M \cup \{\Child, \Desc\}}$ ($M \subseteq \{\Root, \Leaf, \Ls, \Child\}$) is listed as **`EXPTIME`-h & in `2EXPTIME`** (corroborated by the verbatim DataCite English/German abstracts of Frochaux's 2017 PhD thesis [3], `doi:10.18452/17719`, stating that a matching $\mathsf{2EXPTIME}$ lower bound is proven *"for virtually all schemas"* / *"für fast alle Schemata"*; the full thesis PDF on `edoc.hu-berlin.de` is gated by Anubis PoW and was not accessed).

We completely resolve **both** open cells of Table 1 via a single unified reduction using only $\tau_u^{\Desc} = \{\Child, \Desc\}$.

### Theorem 1 (Main Theorem — Full Closure of Table 1)
Let $\tau_u = \{\Child\}$ and $\tau_o = \{\Fc, \Ns\}$.
1. **Unordered unranked trees (Table 1, Column 4):** For every subset $N \subseteq \{\Root, \Leaf\}$, both the **Boolean** and the **unary** emptiness problems for $\mathrm{mDatalog}(\tau_u^{N \cup \{\Desc\}})$ on finite unranked unordered $\Sigma$-labeled trees are **$\mathsf{2EXPTIME}$-complete**.
2. **Ordered unranked trees (Table 1, Column 5 & prose L892–894):** For every subset $M \subseteq \{\Root, \Leaf, \Ls, \Child\}$, both the **Boolean** and the **unary** emptiness problems for $\mathrm{mDatalog}(\tau_o^{M \cup \{\Child, \Desc\}})$ on finite unranked ordered $\Sigma$-labeled trees are **$\mathsf{2EXPTIME}$-complete**.
3. **Fixed-alphabet strengthening:** In both (1) and (2), $\mathsf{2EXPTIME}$-hardness holds already for the minimal schema $\tau_u^{\Desc} = \{\Child, \Desc\}$ (without $\Root, \Leaf, \Fc, \Ns, \Ls$) and both when the finite label alphabet $\Sigma$ is part of the input and over a **single fixed finite alphabet $\Sigma_0$** independent of the input instance.

### Scope and Non-Claims
- This settles **every** open entry of Table 1 (`tbl:results`) in `arXiv:1608.06130v1` under standard set semantics on finite labeled trees.
- We make **no** claim regarding $\mathrm{mDatalog}(\tau_o^{\Desc})$ *without* $\Child$ (which does not appear in Table 1), bag semantics, or infinite-alphabet data trees.

---

## 2. Preliminaries and Exact Semantics

We follow the exact definitions of Frochaux and Schweikardt (`arXiv:1608.06130v1`, Section 2):

- **Unordered and ordered $\Sigma$-labeled trees:** For a finite non-empty alphabet $\Sigma$, a finite unranked unordered $\Sigma$-labeled tree $T = (V^T, \lambda^T, E^T)$ has a finite non-empty node set $V^T$, a total labeling function $\lambda^T : V^T \to \Sigma$, and directed parent-to-child edges $E^T \subseteq V^T \times V^T$ forming a rooted tree with unique root $\mathrm{root}(T)$. An ordered $\Sigma$-labeled tree additionally equips the children of each node with a strict linear order.
- **Relational structures $\mathcal{S}_u(T)$ and $\mathcal{S}_o(T)$:** Over domain $V^T$:
  - $\Label_\alpha(x)$ holds iff $\lambda^T(x) = \alpha$ ($\alpha \in \Sigma$);
  - $\Child(x, y)$ holds iff $(x, y) \in E^T$;
  - $\Desc(x, y)$ holds iff $y$ is a **strict** descendant of $x$ (the transitive closure $E^{T+}$ of $\Child$);
  - $\Root(x)$ holds iff $x = \mathrm{root}(T)$; $\Leaf(x)$ holds iff $x$ has no children;
  - in ordered trees, $\Fc(x, y)$ (first child), $\Ns(x, y)$ (immediate right sibling), and $\Ls(x)$ (last sibling) are interpreted via the sibling order.
  - We write $\tau_{\mathrm{GK}} = \tau_o^{\Root, \Leaf, \Ls} = \{\Fc, \Ns, \Root, \Leaf, \Ls\}$. For any schema $\tau$, $\tau_\Sigma = \tau \cup \{\Label_\alpha : \alpha \in \Sigma\}$.
- **Monadic Datalog queries and emptiness:** A monadic Datalog ($\mathrm{mDatalog}$) program $\PP$ of schema $\tau_\Sigma$ is a finite set of Datalog rules whose intensional (IDB) predicates all have arity $1$ and whose extensional (EDB) predicates belong to $\tau_\Sigma$. Its immediate consequence operator $\mathcal{T}_\PP$ yields the least fixed point $\mathcal{T}_\PP^\omega(\atoms(T))$ on any finite tree $T$. For $Q = (\PP, P)$ with $P \in \mathrm{idb}(\PP)$:
  - As a **unary** query, $\llbracket Q \rrbracket(T) \deff \{v \in V^T : P(v) \in \mathcal{T}_\PP^\omega(\atoms(T))\}$; $Q$ is *empty* ($Q = \emptyset$) iff $\llbracket Q \rrbracket(T) = \emptyset$ for every finite $\Sigma$-labeled tree $T$.
  - As a **Boolean** query, $\llbracket Q_{\mathrm{Bool}} \rrbracket(T) = \mathrm{Yes}$ iff $\mathrm{root}(T) \in \llbracket Q \rrbracket(T)$; $Q_{\mathrm{Bool}}$ is *empty* iff $\llbracket Q_{\mathrm{Bool}} \rrbracket(T) = \mathrm{No}$ for every finite $\Sigma$-labeled tree $T$.
- **Normalized exponential-space Alternating Turing Machines (ATMs):** By Chandra, Kozen, and Stockmeyer (*J. ACM* **28**(1):114–133, 1981, `doi:10.1145/322234.322243`, Theorem 3.4 & Corollary 3.6), $\mathrm{ASPACE}(2^{\mathrm{poly}(m)}) = \mathsf{2EXPTIME}$. Specifically, consider a normalized $2^{p(|w|)}$-space-bounded ATM
  $$M = (Q_M, \Sigma_{\mathrm{in}}, \Gamma, \delta, q_0, q_a, q_r)$$
  where $Q_M = Q_\exists \sqcup Q_\forall \sqcup \{q_a, q_r\}$, $\Gamma \supseteq \Sigma_{\mathrm{in}}$ contains the blank symbol $\Blank$, and for every non-halting pair $(q, a) \in (Q_\exists \cup Q_\forall) \times \Gamma$ the transition function specifies two successor instructions $\delta_0(q, a), \delta_1(q, a) \in Q_M \times \Gamma \times \{L, R, S\}$. On input $w = w_0 \cdots w_{m-1} \in \Sigma_{\mathrm{in}}^*$ ($m = |w|$), set
  $$n \;\deff\; \max\big(p(m),\, m,\, 2\big),$$
  so that $n = \mathrm{poly}(m)$, $n \ge 2$, and the tape length $2^n$ satisfies $2^n > \max(m, 1)$ (since $2^k > k$ for all $k \ge 1$ and $2^2 = 4 > 1$). Tape cells are indexed $0, 1, \dots, 2^n - 1$. A valid computation never moves the head left of cell $0$ or right of cell $2^n - 1$; any step attempting to exit $[0, 2^n - 1]$ is disallowed (rejecting). An accepting computation tree of $M$ on $w$ is a finite tree rooted at the initial configuration $C_0$ (head at cell $0$ in state $q_0$, tape $w \Blank^{2^n - m}$), where each $Q_\exists$-node has one child matching $\delta_d$ for some $d \in \{0, 1\}$, each $Q_\forall$-node has two children matching $\delta_0$ and $\delta_1$, and every leaf has state $q_a$.
- **Local 3-cell window transition function:** Let $\Gamma_{\mathrm{cell}} \deff \Gamma \sqcup (Q_M \times \Gamma)$ and introduce a fresh boundary symbol $\# \notin \Gamma_{\mathrm{cell}}$. A configuration $C = \sigma_0 \sigma_1 \cdots \sigma_{2^n - 1} \in \Gamma_{\mathrm{cell}}^{2^n}$ is *well-formed* if it contains exactly one head symbol in $Q_M \times \Gamma$. For $d \in \{0, 1\}$, define the partial function $F_d : (\Gamma_{\mathrm{cell}} \cup \{\#\}) \times \Gamma_{\mathrm{cell}} \times (\Gamma_{\mathrm{cell}} \cup \{\#\}) \rightharpoonup \Gamma_{\mathrm{cell}}$ as follows: $F_d(\tau_L, \tau_C, \tau_R)$ is undefined if more than one of $\tau_L, \tau_C, \tau_R$ lies in $Q_M \times \Gamma$, or if the unique head symbol has state in $\{q_a, q_r\}$, or if $\tau_C = (q, a)$ with $\delta_d(q, a) = (q', b, L)$ and $\tau_L = \#$, or if $\tau_C = (q, a)$ with $\delta_d(q, a) = (q', b, R)$ and $\tau_R = \#$; otherwise:
  $$F_d(\tau_L, \tau_C, \tau_R) \;\deff\; \begin{cases}
    (q', \tau_C) & \text{if } \tau_L = (q, a) \text{ and } \delta_d(q, a) = (q', b, R), \\
    (q', \tau_C) & \text{if } \tau_R = (q, a) \text{ and } \delta_d(q, a) = (q', b, L), \\
    (q', b)      & \text{if } \tau_C = (q, a) \text{ and } \delta_d(q, a) = (q', b, S), \\
    b            & \text{if } \tau_C = (q, a) \text{ and } \delta_d(q, a) = (q', b, D) \text{ with } D \in \{L, R\}, \\
    \tau_C       & \text{otherwise.}
  \end{cases}$$

### Lemma 1 (Exact Local Window Characterization)
Let $C = \sigma_0 \cdots \sigma_{2^n - 1}$ be a well-formed non-halting configuration of $M$, set $\sigma_{-1} = \sigma_{2^n} = \#$, and let $d \in \{0, 1\}$. Then $C$ has a valid $\delta_d$-successor configuration $C' = \sigma'_0 \cdots \sigma'_{2^n - 1}$ (without stepping off $[0, 2^n - 1]$) if and only if $F_d(\sigma_{c-1}, \sigma_c, \sigma_{c+1})$ is defined for every $c \in \{0, \dots, 2^n - 1\}$ and equals $\sigma'_c$; in that case $C'$ is automatically well-formed.

*Proof.* Let $h \in \{0, \dots, 2^n - 1\}$ be the unique head position in $C$, with $\sigma_h = (q, a)$ and $\delta_d(q, a) = (q', b, D)$. Every window $(\sigma_{c-1}, \sigma_c, \sigma_{c+1})$ contains at most one head symbol (since $C$ has only one), and $F_d$ is undefined at some $c$ iff $(h = 0 \land D = L)$ or $(h = 2^n - 1 \land D = R)$ (precisely the out-of-bounds moves). Otherwise: for $D = S$, only cell $h$ changes to $(q', b)$; for $D = R$ (so $h < 2^n - 1$), cell $h$ becomes $b$, cell $h + 1$ becomes $(q', \sigma_{h+1})$, and all other cells are unchanged; symmetrically for $D = L$ ($h > 0$). Thus $C'$ has exactly one head symbol and equals the unique $\delta_d$-successor of $C$. $\square$

---

## 3. Part I — $\mathsf{2EXPTIME}$-Hardness for $\mathrm{mDatalog}(\tau_u^{\Desc})$ on Unranked Unordered (and Ordered) Trees

### 3.1 Key Idea: Overcoming the Unranked-Unordered Barrier

On ranked trees (`arXiv:1608.06130v1`, Theorem 2, building on the navigation gadgets of Björklund, Martens, and Schwentick [9]), a node's fixed arity prevents extra children, allowing each configuration to be stored horizontally as a height-$n$ binary tree below a single node. On **unranked unordered** trees, monotonicity implies that adding arbitrary extra children can never break a derived fact—so a downward binary tree cannot commit to a unique symbol per leaf (every internal node in the universal tree $U_{\infty}$ simultaneously has children of all labels).

We overcome this by inverting the geometry to simulate an alternating pushdown computation with an $n$-bit state counter ($2^n$ control states) directly inside $\mathrm{mDatalog}(\tau_u^{\Desc})$:

1. **Vertical configuration stack along the unique ancestor path:** Every node $v$ in *any* finite tree $T$ has a **unique** root-to-$v$ ancestor path and a **unique** label $\lambda^T(v) \in \Sigma$. We encode a branch of the ATM computation tree vertically along the ancestor stack:
   $$\texttt{top} \;\to\; \texttt{bot} \;\to\; \underbrace{\sigma_0^{(0)} \to \cdots \to \sigma_{2^n - 1}^{(0)}}_{C_0 \; (2^n \text{ nodes})} \;\to\; \texttt{\$}_{d_1} \;\to\; \underbrace{\sigma_0^{(1)} \to \cdots \to \sigma_{2^n - 1}^{(1)}}_{C_1 \; (2^n \text{ nodes})} \;\to\; \texttt{\$}_{d_2} \;\to\; \cdots$$
   At universal configurations $Q_\forall$, the tree branches into both $\texttt{\$}_0$ and $\texttt{\$}_1$ children below cell $2^n - 1$ of $C_t$; crucially, both children share the **exact same** ancestor stack encoding $C_t$.
2. **Exact constant-distance ancestor window:** Between cell $c \in \{0, \dots, 2^n - 1\}$ of $C_{t+1}$ and cell $c$ of $C_t$, there are always $c$ cells of $C_{t+1}$, one delimiter $\texttt{\$}_d$, and $(2^n - 1 - c)$ cells of $C_t$. Hence, **independently of $c$**, the ancestors of cell $c$ of $C_{t+1}$ at exact upward distances:
   - **$2^n$** is cell $c + 1$ of $C_t$ (or $\texttt{\$}_d$ when $c = 2^n - 1$),
   - **$2^n + 1$** is cell $c$ of $C_t$,
   - **$2^n + 2$** is cell $c - 1$ of $C_t$ (or $\texttt{bot}$ / previous $\texttt{\$}_{d'}$ when $c = 0$).
3. **Spoof-proof $n$-bit binary counter paths via `ValidBitPath_n` + 2-atom $\Desc$ sandwich:** Off each stack node $\mathrm{st}$, we navigate 3-step binary counter paths
   $$\mathrm{st} \xrightarrow{\Child} r = s_0 \xrightarrow{\Child} a_1 \xrightarrow{\Child} b_1 \xrightarrow{\Child} s_1 \xrightarrow{\Child} \cdots \xrightarrow{\Child} a_n \xrightarrow{\Child} b_n \xrightarrow{\Child} s_n = x,$$
   where bit $i = 0$ is encoded by $(a_i, b_i) = (\texttt{0}, \texttt{1})$ and bit $i = 1$ by $(a_i, b_i) = (\texttt{1}, \texttt{0})$.
   - A local bottom-up monadic IDB `ValidBitPath_n(x)` enforces that the **unique** upward path of length $3n$ above $x$ has $(a_i, b_i) \in \{(\texttt{0}, \texttt{1}), (\texttt{1}, \texttt{0})\}$ for every $i \in \{1, \dots, n\}$, eliminating any $(\texttt{1}, \texttt{1})$ or $(\texttt{0}, \texttt{0})$ spoofing paths.
   - Then the 2-atom $\Desc$ sandwich $\Desc(s_{i-1}, t_i) \land \Desc(t_i, s_i) \land \Label_{\texttt{1}}(t_i)$ pins $t_i$ **uniquely** to the single $\texttt{1}$-node on the unique path between $s_{i-1}$ and $s_i$, at depth $\mathrm{depth}(\mathrm{st}) + 3i - \mathrm{bit}_i$.
   - Bridging two counter paths via $\Child^{3i}(z_i, t_1^{(i)}) \land \Child^{3i + \Delta}(z_i, t_2^{(i)})$ ($\Delta \in \{-1, 0, +1\}$) forces $\mathrm{bit}_i(x) = \mathrm{bit}_i(x')$ for all preserved bits simultaneously in a single $O(n^2)$-size rule—yielding exact $n$-bit **increment** ($\Delta = 0$), **stack push preserving the counter** ($\Delta = +1$), and **stack pop preserving the counter** ($\Delta = -1$).
4. **Universal verification of every pushed cell:** Whenever cell $c$ of $C_{t+1}$ is pushed with guessed predecessor window $(\tau_L, \tau_C, \tau_R)$ satisfying $\sigma'_c = F_d(\tau_L, \tau_C, \tau_R)$, the rule conjunction simultaneously requires:
   - continuing to push cells $c + 1, \dots, 2^n - 1$ of $C_{t+1}$, **and**
   - `PopVerify_{(\tau_L, \tau_C, \tau_R)}` starting at counter $0^n$ at the exact same stack node $\mathrm{st}$, which alternates `Pop` and `Inc` exactly $2^n - 1$ times (reaching counter $1^n$ at upward offset $2^n - 1$) and then takes 3 explicit upward $\Child$ steps to verify the exact labels at upward offsets $2^n, 2^n + 1, 2^n + 2$.

---

### 3.2 Explicit Construction of $Q_{M, w} = (\PP_{M, w}, P_{\mathrm{ans}}) \in \mathrm{mDatalog}(\tau_{u, \Sigma}^{\Desc})$

Given a normalized $2^{p(|w|)}$-space ATM $M = (Q_M, \Sigma_{\mathrm{in}}, \Gamma, \delta, q_0, q_a, q_r)$ and input $w = w_0 \cdots w_{m-1}$, fix $n = \max(p(m), m, 2)$ so $n \ge 2$ and $m' \deff \max(m, 1) < 2^n$. Define the finite label alphabet:
$$\Sigma \;\deff\; \{\texttt{top}, \texttt{bot}, \texttt{\$}_0, \texttt{\$}_1, r, s, \texttt{0}, \texttt{1}\} \;\sqcup\; \Gamma_{\mathrm{cell}}, \qquad \text{where } \Gamma_{\mathrm{cell}} = \Gamma \sqcup (Q_M \times \Gamma).$$
(The 8 structural labels are disjoint from $\Gamma_{\mathrm{cell}}$.)

#### Syntactic Macros (Expanded Literally into $\tau_{u, \Sigma}^{\Desc}$ Atoms in Each Rule)
For any length $L \ge 1$, $\Child^L(u, v)$ abbreviates $\Child(u, c_1), \Child(c_1, c_2), \dots, \Child(c_{L-1}, v)$ using $L - 1$ fresh variables local to that rule.

- **$\mathrm{Path}(\mathrm{st}, \vec{p}, x)$:** Given anchor variable $\mathrm{st}$ and fresh variable tuple $\vec{p} = (s_0, a_1, b_1, s_1, \dots, a_n, b_n, s_n)$ with $x = s_n$:
  $$\Child(\mathrm{st}, s_0),\, \Label_r(s_0),\, \bigwedge_{i=1}^n \big(\Child(s_{i-1}, a_i),\, \Child(a_i, b_i),\, \Child(b_i, s_i),\, \Label_s(s_i)\big),\, \mathrm{ValidBitPath}_n(s_n).$$
- **$\mathrm{ConstPath}_\beta(\mathrm{st}, x)$** for any bit vector $\beta = (\beta_1, \dots, \beta_n) \in \{0, 1\}^n$ ($\beta_1$ MSB, $\beta_n$ LSB): binds $\mathrm{st} \xrightarrow{\Child} s_0 \to \cdots \to s_n = x$ with $\Label_r(s_0)$ and for each $i \in \{1, \dots, n\}$: $\Label_{\texttt{0}}(a_i), \Label_{\texttt{1}}(b_i), \Label_s(s_i)$ if $\beta_i = 0$, and $\Label_{\texttt{1}}(a_i), \Label_{\texttt{0}}(b_i), \Label_s(s_i)$ if $\beta_i = 1$. Let $\mathrm{ZeroPath} \deff \mathrm{ConstPath}_{0^n}$ and $\mathrm{AllOnesPath} \deff \mathrm{ConstPath}_{1^n}$.
- **$\mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; L_1, L_2)$** for $i \in \{1, \dots, n\}$ and integers $L_1, L_2 \ge 1$: with fresh variables $t_1^{(i)}, t_2^{(i)}, z_i$:
  $$\Desc(s_{1, i-1}, t_1^{(i)}),\, \Desc(t_1^{(i)}, s_{1, i}),\, \Label_{\texttt{1}}(t_1^{(i)}),\, \Desc(s_{2, i-1}, t_2^{(i)}),\, \Desc(t_2^{(i)}, s_{2, i}),\, \Label_{\texttt{1}}(t_2^{(i)}),\, \Child^{L_1}(z_i, t_1^{(i)}),\, \Child^{L_2}(z_i, t_2^{(i)}).$$
- **Macro rule family $\mathrm{IncRules}(A, B)$** (for any pair of monadic IDBs $A, B$): for each carry position $j \in \{1, \dots, n\}$, add the rule:
  $$\begin{aligned}
  A(x) \;\leftarrow\; &\mathrm{Path}(\mathrm{st}, \vec{p}_1, x),\, \mathrm{Path}(\mathrm{st}, \vec{p}_2, x'),\, \bigwedge_{i=1}^{j-1} \mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; 3i, 3i), \\
  &\Label_{\texttt{0}}(a_{1, j}),\, \Label_{\texttt{1}}(b_{1, j}),\, \Label_{\texttt{1}}(a_{2, j}),\, \Label_{\texttt{0}}(b_{2, j}), \\
  &\bigwedge_{i=j+1}^{n} \big(\Label_{\texttt{1}}(a_{1, i}),\, \Label_{\texttt{0}}(b_{1, i}),\, \Label_{\texttt{0}}(a_{2, i}),\, \Label_{\texttt{1}}(b_{2, i})\big),\, B(x').
  \end{aligned}$$
- **Macro rule $\mathrm{PushRule}(A, \sigma, B, k, V)$** (for $\sigma \in \Gamma_{\mathrm{cell}}$, bit position $k \in \{1, \dots, n\}$ forced to $0$, and optional verification IDB $V$):
  $$\begin{aligned}
  A(x) \;\leftarrow\; &\Child(\mathrm{st}, \mathrm{st}'),\, \Label_\sigma(\mathrm{st}'),\, \mathrm{Path}(\mathrm{st}, \vec{p}_1, x),\, \mathrm{Path}(\mathrm{st}', \vec{p}_2, x'), \\
  &\Label_{\texttt{0}}(a_{1, k}),\, \Label_{\texttt{1}}(b_{1, k}),\, \Label_{\texttt{0}}(a_{2, k}),\, \Label_{\texttt{1}}(b_{2, k}),\, \bigwedge_{\substack{i=1 \\ i \neq k}}^{n} \mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; 3i, 3i + 1), \\
  &\big[\,\mathrm{ZeroPath}(\mathrm{st}', x_0),\, V(x_0)\,\big]_{\text{if } V \text{ given}},\, B(x').
  \end{aligned}$$
- **Macro rule $\mathrm{PopRule}(A, B)$:**
  $$A(x) \;\leftarrow\; \Child(\mathrm{st}_p, \mathrm{st}),\, \mathrm{Path}(\mathrm{st}, \vec{p}_1, x),\, \mathrm{Path}(\mathrm{st}_p, \vec{p}_2, x'),\, \bigwedge_{i=1}^{n} \mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; 3i + 1, 3i),\, B(x').$$

#### Complete Rule Groups of $\PP_{M, w}$

1. **Counter path validator (`ValidBitPath_0`, $\dots$, `ValidBitPath_n`):**
   - $\mathrm{ValidBitPath}_0(v) \leftarrow \Label_r(v)$.
   - For each $i \in \{1, \dots, n\}$, two rules:
     $$\begin{aligned}
     \mathrm{ValidBitPath}_i(v) &\leftarrow \mathrm{ValidBitPath}_{i-1}(u),\, \Child(u, d_1),\, \Label_{\texttt{0}}(d_1),\, \Child(d_1, d_2),\, \Label_{\texttt{1}}(d_2),\, \Child(d_2, v),\, \Label_s(v), \\
     \mathrm{ValidBitPath}_i(v) &\leftarrow \mathrm{ValidBitPath}_{i-1}(u),\, \Child(u, d_1),\, \Label_{\texttt{1}}(d_1),\, \Child(d_1, d_2),\, \Label_{\texttt{0}}(d_2),\, \Child(d_2, v),\, \Label_s(v).
     \end{aligned}$$

2. **Answer predicate and initial input prefix ($P_{\mathrm{ans}}$):**
   Let $\iota_0, \dots, \iota_{m'-1} \in \Gamma_{\mathrm{cell}}$ be the first $m'$ cells of $C_0$: namely $\iota_0 = (q_0, w_0)$ and $\iota_r = w_r$ ($1 \le r < m$) if $m \ge 1$, or $\iota_0 = (q_0, \Blank)$ if $m = 0$. Let $\mathrm{bin}_n(m' - 1) \in \{0, 1\}^n$ be the $n$-bit binary representation of $m' - 1$ (note $0 \le m' - 1 \le 2^n - 2$). Add the single rule:
   $$\begin{aligned}
   P_{\mathrm{ans}}(x_{\mathrm{top}}) \;\leftarrow\; &\Label_{\texttt{top}}(x_{\mathrm{top}}),\, \Child(x_{\mathrm{top}}, x_{\mathrm{bot}}),\, \Label_{\texttt{bot}}(x_{\mathrm{bot}}), \\
   &\Child(x_{\mathrm{bot}}, u_0),\, \Label_{\iota_0}(u_0),\, \bigwedge_{r=1}^{m'-1} \big(\Child(u_{r-1}, u_r),\, \Label_{\iota_r}(u_r)\big), \\
   &\mathrm{ConstPath}_{\mathrm{bin}_n(m'-1)}(u_{m'-1}, x_{\mathrm{init}}),\, \mathrm{FillBlanks}(x_{\mathrm{init}}).
   \end{aligned}$$

3. **Blank padding of initial configuration $C_0$ (`FillBlanks`, `FillBlanksReady`):**
   - Add $\mathrm{IncRules}(\mathrm{FillBlanks}, \mathrm{FillBlanksReady})$.
   - For each $k \in \{1, \dots, n\}$, add $\mathrm{PushRule}(\mathrm{FillBlanksReady}, \Blank, \mathrm{FillBlanks}, k, \text{none})$.
   - For the final cell $2^n - 1$, add:
     $$\mathrm{FillBlanksReady}(x) \;\leftarrow\; \mathrm{AllOnesPath}(\mathrm{st}, x),\, \Child(\mathrm{st}, \mathrm{st}'),\, \Label_{\Blank}(\mathrm{st}'),\, \mathrm{AllOnesPath}(\mathrm{st}', x'),\, \mathrm{EndConfig}_{q_0}(x').$$

4. **End-of-configuration branching (`EndConfig_q` for $q \in Q_M$):**
   - Accepting state $q_a$: $\mathrm{EndConfig}_{q_a}(x) \leftarrow \mathrm{AllOnesPath}(\mathrm{st}, x)$.
   - Rejecting state $q_r$: **no rules**.
   - Each existential state $q \in Q_\exists$: two rules $\mathrm{EndConfig}_q(x) \leftarrow \mathrm{Launch}_0(x)$ and $\mathrm{EndConfig}_q(x) \leftarrow \mathrm{Launch}_1(x)$.
   - Each universal state $q \in Q_\forall$: one conjunctive rule $\mathrm{EndConfig}_q(x) \leftarrow \mathrm{Launch}_0(x),\, \mathrm{Launch}_1(x)$.

5. **Launching successor configuration $C_{t+1}$ at cell $0$ (`Launch_d` for $d \in \{0, 1\}$):**
   For every $\tau_C, \tau_R \in \Gamma_{\mathrm{cell}}$ such that $\sigma'_0 \deff F_d(\#, \tau_C, \tau_R)$ is defined, set $h_0 \deff \mathrm{head}(q')$ if $\sigma'_0 = (q', b) \in Q_M \times \Gamma$ and $h_0 \deff \mathrm{nohead}$ otherwise, and add:
   $$\begin{aligned}
   \mathrm{Launch}_d(x) \;\leftarrow\; &\mathrm{AllOnesPath}(\mathrm{st}, x),\, \Child(\mathrm{st}, \mathrm{st}_{\$}),\, \Label_{\texttt{\$}_d}(\mathrm{st}_{\$}),\, \Child(\mathrm{st}_{\$}, \mathrm{st}_0),\, \Label_{\sigma'_0}(\mathrm{st}_0), \\
   &\mathrm{ZeroPath}(\mathrm{st}_0, x_0),\, \mathrm{PopVerify}_{(\#, \tau_C, \tau_R)}(x_0),\, \mathrm{BuildCfg}_{d, h_0}(x_0).
   \end{aligned}$$

6. **Pushing cells $1, \dots, 2^n - 1$ of $C_{t+1}$ (`BuildCfg_{d, h}`, `BuildCfgReady_{d, h}`):**
   Let $\mathcal{H} \deff \{\mathrm{nohead}\} \sqcup \{\mathrm{head}(q) : q \in Q_M\}$. For every $d \in \{0, 1\}$ and $h \in \mathcal{H}$:
   - Add $\mathrm{IncRules}(\mathrm{BuildCfg}_{d, h}, \mathrm{BuildCfgReady}_{d, h})$.
   - **Interior cells ($1 \le c \le 2^n - 2$):** For every $(\tau_L, \tau_C, \tau_R) \in \Gamma_{\mathrm{cell}}^3$ with $\sigma' \deff F_d(\tau_L, \tau_C, \tau_R)$ defined:
     - If $\sigma' = (q', b) \in Q_M \times \Gamma$, require $h = \mathrm{nohead}$ and set $h' \deff \mathrm{head}(q')$; otherwise set $h' \deff h$.
     - For each $k \in \{1, \dots, n\}$, add $\mathrm{PushRule}(\mathrm{BuildCfgReady}_{d, h}, \sigma', \mathrm{BuildCfg}_{d, h'}, k, \mathrm{PopVerify}_{(\tau_L, \tau_C, \tau_R)})$.
   - **Final cell ($c = 2^n - 1$):** For every $(\tau_L, \tau_C) \in \Gamma_{\mathrm{cell}}^2$ with $\sigma' \deff F_d(\tau_L, \tau_C, \#)$ defined:
     - If $\sigma' = (q', b) \in Q_M \times \Gamma$, require $h = \mathrm{nohead}$ and set $q_{\mathrm{fin}} \deff q'$; otherwise require $h = \mathrm{head}(q')$ for some $q' \in Q_M$ and set $q_{\mathrm{fin}} \deff q'$.
     - Add the rule:
       $$\begin{aligned}
       \mathrm{BuildCfgReady}_{d, h}(x) \;\leftarrow\; &\mathrm{AllOnesPath}(\mathrm{st}, x),\, \Child(\mathrm{st}, \mathrm{st}'),\, \Label_{\sigma'}(\mathrm{st}'),\, \mathrm{ZeroPath}(\mathrm{st}', x_0), \\
       &\mathrm{PopVerify}_{(\tau_L, \tau_C, \#)}(x_0),\, \mathrm{AllOnesPath}(\mathrm{st}', x'),\, \mathrm{EndConfig}_{q_{\mathrm{fin}}}(x').
       \end{aligned}$$

7. **$2^n$-offset ancestor window verifier (`PopVerify_T`, `PopVerifyInc_T`):**
   For every valid window triple $T = (\tau_L, \tau_C, \tau_R) \in (\Gamma_{\mathrm{cell}} \cup \{\#\}) \times \Gamma_{\mathrm{cell}} \times (\Gamma_{\mathrm{cell}} \cup \{\#\})$ occurring in Groups 5–6:
   - Add $\mathrm{PopRule}(\mathrm{PopVerify}_T, \mathrm{PopVerifyInc}_T)$ and $\mathrm{IncRules}(\mathrm{PopVerifyInc}_T, \mathrm{PopVerify}_T)$.
   - **Base check at counter $1^n$ (upward offset $2^n - 1$):** Define the allowed label sets $L_R(\tau_R) \deff \{\texttt{\$}_0, \texttt{\$}_1\}$ if $\tau_R = \#$ else $\{\tau_R\}$, and $L_L(\tau_L) \deff \{\texttt{bot}, \texttt{\$}_0, \texttt{\$}_1\}$ if $\tau_L = \#$ else $\{\tau_L\}$. For every $\lambda_R \in L_R(\tau_R)$ and $\lambda_L \in L_L(\tau_L)$, add:
     $$\mathrm{PopVerify}_T(x) \;\leftarrow\; \mathrm{AllOnesPath}(\mathrm{st}, x),\, \Child(s_R, \mathrm{st}),\, \Label_{\lambda_R}(s_R),\, \Child(s_C, s_R),\, \Label_{\tau_C}(s_C),\, \Child(s_L, s_C),\, \Label_{\lambda_L}(s_L).$$

#### Complexity of the Reduction
Every rule uses only predicates in $\tau_{u, \Sigma}^{\Desc} = \{\Child, \Desc\} \cup \{\Label_\alpha : \alpha \in \Sigma\}$ and monadic IDBs. Let $K = |\Gamma_{\mathrm{cell}}| = O(|Q_M||\Gamma|)$. The number of IDBs is $O(n + |Q_M| + K^3)$; the number of rules is $O(n K^3 |Q_M|)$; each rule has $O(n^2 + m)$ variables and atoms (from $\sum_{i=1}^n 6i = 3n(n+1)$ in $\mathrm{SameBit}_i$). Hence the total size of $Q_{M, w} = (\PP_{M, w}, P_{\mathrm{ans}})$ is $O(n^3 K^3 |Q_M| + m) = \mathrm{poly}(|M|, |w|)$, and $Q_{M, w}$ is constructible in polynomial time.

---

### 3.3 Proof of Correctness (Soundness and Completeness)

Let $T = (V^T, \lambda^T, E^T)$ be any finite unranked unordered $\Sigma$-labeled tree. For any node $v \in V^T$, let $\mathrm{depth}(v) \in \mathbb{N}$ be its distance from $\mathrm{root}(T)$, and for $0 \le \ell \le \mathrm{depth}(v)$ let $\mathrm{anc}_\ell(v)$ denote the unique ancestor of $v$ at upward distance $\ell$ (so $\mathrm{anc}_0(v) = v$ and $\mathrm{anc}_1(v) = \mathrm{parent}(v)$).

#### Lemma 2 (Counter-Gadget Exactness and Anti-Spoofing Lock)
Let $T$ be an arbitrary finite unordered $\Sigma$-labeled tree.
1. For any $x \in V^T$, $\mathrm{ValidBitPath}_n(x) \in \mathcal{T}_{\PP_{M, w}}^\omega(T)$ if and only if $\mathrm{depth}(x) \ge 3n$, the unique length-$3n$ upward path above $x$ is
   $$s_0 \to a_1 \to b_1 \to s_1 \to \cdots \to a_n \to b_n \to s_n = x$$
   with $\lambda^T(s_0) = r$, $\lambda^T(s_i) = s$, and $(\lambda^T(a_i), \lambda^T(b_i)) \in \{(\texttt{0}, \texttt{1}), (\texttt{1}, \texttt{0})\}$ for all $i \in \{1, \dots, n\}$. In that case, $x$ determines a **unique** $n$-bit integer $\mathrm{val}(x) = \sum_{i=1}^n \mathrm{bit}_i(x)\, 2^{n - i} \in \{0, \dots, 2^n - 1\}$ (where $\mathrm{bit}_i(x) = 0$ if $(\lambda^T(a_i), \lambda^T(b_i)) = (\texttt{0}, \texttt{1})$ and $\mathrm{bit}_i(x) = 1$ if $(\lambda^T(a_i), \lambda^T(b_i)) = (\texttt{1}, \texttt{0})$). If moreover $\mathrm{depth}(x) \ge 3n + 1$, let $\mathrm{st}(x) \deff \mathrm{anc}_{3n + 1}(x)$ be its unique stack anchor.
2. In any rule body containing $\mathrm{Path}(\mathrm{st}, \vec{p}, x)$ and $\Desc(s_{i-1}, t_i) \land \Desc(t_i, s_i) \land \Label_{\texttt{1}}(t_i)$: every satisfying homomorphism $h$ maps $t_i$ **uniquely** to the single $\texttt{1}$-labeled node in $\{h(a_i), h(b_i)\}$, whose depth in $T$ is **exactly**
   $$\mathrm{depth}(h(t_i)) \;=\; \mathrm{depth}(h(\mathrm{st})) + 3i - \mathrm{bit}_i(h(x)).$$
3. Consequently, for any homomorphism $h$ satisfying:
   - a rule in $\mathrm{IncRules}(A, B)$: $\mathrm{st}(h(x)) = \mathrm{st}(h(x'))$ and $\mathrm{val}(h(x')) = \mathrm{val}(h(x)) + 1$ (in particular $\mathrm{val}(h(x)) < 2^n - 1$);
   - $\mathrm{PushRule}(A, \sigma, B, k, V)$: $h(\mathrm{st}') \in \mathrm{children}(h(\mathrm{st}))$, $\lambda^T(h(\mathrm{st}')) = \sigma$, $\mathrm{bit}_k(h(x)) = 0$ (so $\mathrm{val}(h(x)) < 2^n - 1$), and $\mathrm{val}(h(x')) = \mathrm{val}(h(x))$;
   - $\mathrm{PopRule}(A, B)$: $h(\mathrm{st}_p) = \mathrm{parent}(h(\mathrm{st}))$ and $\mathrm{val}(h(x')) = \mathrm{val}(h(x))$.

*Proof.* (1) follows immediately by induction on $i = 0, \dots, n$ because in any tree $T$ every node has a unique parent and a unique label $\lambda^T(v) \in \Sigma$.

For (2), under any homomorphism $h$, the $\Child$-edges of $\mathrm{Path}(\mathrm{st}, \vec{p}, x)$ force $h(s_0), h(a_1), \dots, h(s_n) = h(x)$ to be the unique path of length $3n$ down from $h(s_0) \in \mathrm{children}(h(\mathrm{st}))$. In any tree, the set of strict descendants of $h(s_{i-1})$ that are strict ancestors of $h(s_i)$ consists exclusively of the strict interior $\{h(a_i), h(b_i)\}$ of the unique simple path $h(s_{i-1}) \to h(a_i) \to h(b_i) \to h(s_i)$. By (1), `ValidBitPath_n(h(x))` guarantees that **exactly one** of $\{h(a_i), h(b_i)\}$ has label $\texttt{1}$: namely $h(b_i)$ (depth $\mathrm{depth}(h(\mathrm{st})) + 3i$) if $\mathrm{bit}_i(h(x)) = 0$, and $h(a_i)$ (depth $\mathrm{depth}(h(\mathrm{st})) + 3i - 1$) if $\mathrm{bit}_i(h(x)) = 1$.

For (3), let $D = \mathrm{depth}(h(\mathrm{st}))$ (or $D = \mathrm{depth}(h(\mathrm{st}_p))$ in $\mathrm{PopRule}$).
- In $\mathrm{IncRules}$, $\mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; 3i, 3i)$ yields $\mathrm{depth}(h(z_i)) + 3i = \mathrm{depth}(h(t_1^{(i)})) = D + 3i - \mathrm{bit}_i(h(x))$ and $\mathrm{depth}(h(z_i)) + 3i = \mathrm{depth}(h(t_2^{(i)})) = D + 3i - \mathrm{bit}_i(h(x'))$, forcing $\mathrm{bit}_i(h(x)) = \mathrm{bit}_i(h(x'))$ for all $1 \le i < j$; meanwhile bit $j$ changes $0 \to 1$ and bits $j+1, \dots, n$ change $1 \to 0$, which is exact binary $+1$.
- In $\mathrm{PushRule}$, $\mathrm{depth}(h(\mathrm{st}')) = D + 1$. For $i \neq k$, $\mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; 3i, 3i + 1)$ yields $\mathrm{depth}(h(z_i)) = D - \mathrm{bit}_i(h(x))$ and $\mathrm{depth}(h(z_i)) + 3i + 1 = (D + 1) + 3i - \mathrm{bit}_i(h(x'))$, forcing $\mathrm{bit}_i(h(x)) = \mathrm{bit}_i(h(x'))$; for $i = k$, both paths explicitly enforce bit $0$.
- In $\mathrm{PopRule}$, $\mathrm{depth}(h(\mathrm{st})) = D + 1$ and $\mathrm{depth}(h(\mathrm{st}_p)) = D$. For all $1 \le i \le n$, $\mathrm{SameBit}_i(\vec{p}_1, \vec{p}_2; 3i + 1, 3i)$ yields $\mathrm{depth}(h(z_i)) + 3i + 1 = (D + 1) + 3i - \mathrm{bit}_i(h(x))$ and $\mathrm{depth}(h(z_i)) + 3i = D + 3i - \mathrm{bit}_i(h(x'))$, forcing $\mathrm{bit}_i(h(x)) = \mathrm{bit}_i(h(x'))$. $\square$

---

#### Lemma 3 (Soundness — Both Boolean and Unary)
Let $T$ be **any** finite unranked unordered $\Sigma$-labeled tree. If there exists **any** node $v \in V^T$ such that $P_{\mathrm{ans}}(v) \in \mathcal{T}_{\PP_{M, w}}^\omega(T)$, then $M$ accepts $w$.

*Proof.* We prove three claims by induction on the finite derivation height (stage $r \ge 0$ of $\mathcal{T}_{\PP_{M, w}}^r(T)$). Note that every `ConstPath` also satisfies `ValidBitPath_n` (with its explicit bit-value $\mathrm{val}(x)$ and unique stack anchor $\mathrm{st}(x) = \mathrm{anc}_{3n+1}(x)$).

**Claim 3.1 (`PopVerify` exactness).** *For every window triple $T_0 = (\tau_L, \tau_C, \tau_R)$ and every node $x \in V^T$:*
- *If $\mathrm{PopVerify}_{T_0}(x) \in \mathcal{T}_{\PP_{M, w}}^\omega(T)$, then $x$ satisfies `ValidBitPath_n`, $k \deff \mathrm{val}(x) \in \{0, \dots, 2^n - 1\}$, $\mathrm{depth}(\mathrm{st}(x)) \ge 2^n - k + 2$, and the unique ancestors of $\mathrm{st}(x)$ at upward distances $2^n - k$, $2^n - k + 1$, $2^n - k + 2$ have labels in $L_R(\tau_R)$, $\{\tau_C\}$, and $L_L(\tau_L)$, respectively.*
- *If $\mathrm{PopVerifyInc}_{T_0}(x) \in \mathcal{T}_{\PP_{M, w}}^\omega(T)$, then $x$ satisfies `ValidBitPath_n`, $k \deff \mathrm{val}(x) \le 2^n - 2$, $\mathrm{depth}(\mathrm{st}(x)) \ge 2^n - k + 1$, and the unique ancestors of $\mathrm{st}(x)$ at upward distances $2^n - k - 1$, $2^n - k$, $2^n - k + 1$ have labels in $L_R(\tau_R)$, $\{\tau_C\}$, and $L_L(\tau_L)$, respectively.*

*Proof of Claim 3.1.* By induction on the derivation stage $r$:
- If $\mathrm{PopVerify}_{T_0}(x)$ is derived by the base rule at stage $r$, then `AllOnesPath` holds so $k = 2^n - 1$, and the 3 explicit upward $\Child$ atoms verify that $\mathrm{anc}_1(\mathrm{st}(x))$, $\mathrm{anc}_2(\mathrm{st}(x))$, $\mathrm{anc}_3(\mathrm{st}(x))$ exist and have labels in $L_R(\tau_R)$, $\{\tau_C\}$, $L_L(\tau_L)$. Since $2^n - (2^n - 1) = 1$, the claim holds.
- If $\mathrm{PopVerify}_{T_0}(x)$ is derived by $\mathrm{PopRule}$ from $\mathrm{PopVerifyInc}_{T_0}(x')$ at an earlier stage, then by Lemma 2(3), $\mathrm{st}(x') = \mathrm{parent}(\mathrm{st}(x))$ and $\mathrm{val}(x') = \mathrm{val}(x) = k \le 2^n - 2$. By the induction hypothesis on $x'$, the ancestors of $\mathrm{parent}(\mathrm{st}(x))$ at distances $2^n - k - 1, 2^n - k, 2^n - k + 1$ match $(L_R(\tau_R), \{\tau_C\}, L_L(\tau_L))$; these are the exact ancestors of $\mathrm{st}(x)$ at distances $2^n - k, 2^n - k + 1, 2^n - k + 2$.
- If $\mathrm{PopVerifyInc}_{T_0}(x)$ is derived by $\mathrm{IncRules}$ from $\mathrm{PopVerify}_{T_0}(x')$ at an earlier stage, then by Lemma 2(3), $\mathrm{st}(x') = \mathrm{st}(x)$ and $\mathrm{val}(x') = k + 1 \le 2^n - 1$ (so $k \le 2^n - 2$). By the induction hypothesis on $x'$, the ancestors of $\mathrm{st}(x)$ at distances $2^n - (k + 1) = 2^n - k - 1$, $2^n - k$, $2^n - k + 1$ match $(L_R(\tau_R), \{\tau_C\}, L_L(\tau_L))$. $\square$

Next, say that a node $u \in V^T$ **validly encodes a configuration $C = \sigma_0 \cdots \sigma_{2^n - 1}$** if $\mathrm{depth}(u) \ge 2^n + 1$, the ancestor $\mathrm{anc}_{2^n}(u)$ has label in $\{\texttt{bot}, \texttt{\$}_0, \texttt{\$}_1\}$, and $\lambda^T(\mathrm{anc}_{2^n - 1 - c}(u)) = \sigma_c$ for every $c \in \{0, \dots, 2^n - 1\}$. Similarly, for $d \in \{0, 1\}$, $c \in \{0, \dots, 2^n - 1\}$, and $h \in \mathcal{H}$, say that $u \in V^T$ **validly encodes a $(c+1)$-cell $\delta_d$-successor prefix above $C$ with head-flag $h$** if:
- $\mathrm{anc}_{c+1}(u)$ has label $\texttt{\$}_d$,
- $\mathrm{anc}_{c+2}(u)$ validly encodes the well-formed non-halting configuration $C = \sigma_0 \cdots \sigma_{2^n - 1}$,
- for every $0 \le i \le c$, $\sigma'_i \deff F_d(\sigma_{i-1}, \sigma_i, \sigma_{i+1})$ is defined (with $\sigma_{-1} = \sigma_{2^n} = \#$) and equals $\lambda^T(\mathrm{anc}_{c-i}(u))$, and
- $h = \mathrm{nohead}$ if none of $\sigma'_0, \dots, \sigma'_c$ lies in $Q_M \times \Gamma$, and $h = \mathrm{head}(q')$ if there is a unique $0 \le i \le c$ with $\sigma'_i = (q', b) \in Q_M \times \Gamma$.

**Claim 3.2 (Configuration construction and acceptance).** *For every derivation stage $r \ge 0$ and every $x \in V^T$:*
1. *If $\mathrm{EndConfig}_q(x) \in \mathcal{T}_{\PP_{M, w}}^r(T)$ and $\mathrm{st}(x)$ validly encodes a well-formed configuration $C$ whose unique head state is $q$, then $M$ has a finite accepting computation tree starting from $C$.*
2. *If $\mathrm{Launch}_d(x) \in \mathcal{T}_{\PP_{M, w}}^r(T)$ and $\mathrm{st}(x)$ validly encodes a well-formed non-halting configuration $C$, then $C' = \mathrm{step}_d(C)$ exists and $M$ has a finite accepting computation tree starting from $C'$.*
3. *If $\mathrm{BuildCfg}_{d, h}(x) \in \mathcal{T}_{\PP_{M, w}}^r(T)$ (with $c = \mathrm{val}(x) \le 2^n - 2$) and $\mathrm{st}(x)$ validly encodes a $(c+1)$-cell $\delta_d$-successor prefix above $C$ with head-flag $h$, then $C' = \mathrm{step}_d(C)$ exists and $M$ has a finite accepting computation tree starting from $C'$.*
4. *If $\mathrm{BuildCfgReady}_{d, h}(x) \in \mathcal{T}_{\PP_{M, w}}^r(T)$ (with $c + 1 = \mathrm{val}(x) \in \{1, \dots, 2^n - 1\}$) and $\mathrm{st}(x)$ validly encodes a $(c+1)$-cell $\delta_d$-successor prefix above $C$ with head-flag $h$, then $C' = \mathrm{step}_d(C)$ exists and $M$ has a finite accepting computation tree starting from $C'$.*

*Proof of Claim 3.2.* By simultaneous induction on the derivation stage $r$:
- **Part (1):** If $q = q_a$, the single leaf $C$ is already an accepting computation tree. $q = q_r$ cannot occur since $\mathrm{EndConfig}_{q_r}$ has no rules. If $q \in Q_\exists$, then $\mathrm{Launch}_d(x) \in \mathcal{T}_{\PP_{M, w}}^{r-1}(T)$ for some $d \in \{0, 1\}$, so by IH (2), $M$ accepts from $\mathrm{step}_d(C)$, hence from $C$. If $q \in Q_\forall$, both $\mathrm{Launch}_0(x)$ and $\mathrm{Launch}_1(x)$ hold at stage $r - 1$ at the **exact same** node $x$ (hence the exact same anchor $\mathrm{st}(x)$ encoding $C$!), so by IH (2), $M$ accepts from both $\mathrm{step}_0(C)$ and $\mathrm{step}_1(C)$, hence from $C$.
- **Part (2):** $\mathrm{Launch}_d(x)$ binds $\mathrm{st}_0$ at distance $2$ below $\mathrm{st}(x)$ via $\mathrm{st}(x) \to \mathrm{st}_{\$} \to \mathrm{st}_0$ with $\lambda^T(\mathrm{st}_{\$}) = \texttt{\$}_d$, $\lambda^T(\mathrm{st}_0) = \sigma'_0 = F_d(\#, \tau_C, \tau_R)$, and derives $\mathrm{PopVerify}_{(\#, \tau_C, \tau_R)}(x_0)$ and $\mathrm{BuildCfg}_{d, h_0}(x_0)$ at $x_0$ with $\mathrm{st}(x_0) = \mathrm{st}_0$ and $\mathrm{val}(x_0) = 0$. Since $\mathrm{st}(x)$ validly encodes $C = \sigma_0 \cdots \sigma_{2^n - 1}$, the ancestors of $\mathrm{st}_0$ at distances $2^n$, $2^n + 1$, $2^n + 2$ are precisely $\mathrm{anc}_{2^n - 2}(\mathrm{st}(x))$ (label $\sigma_1$), $\mathrm{anc}_{2^n - 1}(\mathrm{st}(x))$ (label $\sigma_0$), and $\mathrm{anc}_{2^n}(\mathrm{st}(x))$ (label in $\{\texttt{bot}, \texttt{\$}_0, \texttt{\$}_1\}$). By Claim 3.1 (with $k = 0$), $\tau_R = \sigma_1$ and $\tau_C = \sigma_0$ (because $\Gamma_{\mathrm{cell}}$ is disjoint from $\{\texttt{bot}, \texttt{\$}_0, \texttt{\$}_1\}$). Hence $\sigma'_0 = F_d(\#, \sigma_0, \sigma_1)$, so $\mathrm{st}_0$ validly encodes a $1$-cell $\delta_d$-successor prefix above $C$ with head-flag $h_0$. Since $n \ge 2$ implies $0 \le 2^n - 2$, IH (3) at stage $r - 1$ yields that $C' = \mathrm{step}_d(C)$ exists and admits a finite accepting computation tree.
- **Part (3):** $\mathrm{BuildCfg}_{d, h}(x)$ is derived via $\mathrm{IncRules}$ from $\mathrm{BuildCfgReady}_{d, h}(x')$ at stage $r - 1$. By Lemma 2(3), $\mathrm{st}(x') = \mathrm{st}(x)$ and $\mathrm{val}(x') = c + 1 \in \{1, \dots, 2^n - 1\}$. IH (4) at stage $r - 1$ yields that $C' = \mathrm{step}_d(C)$ exists and admits a finite accepting computation tree.
- **Part (4):** Let $c' \deff c + 1 = \mathrm{val}(x) \in \{1, \dots, 2^n - 1\}$.
  - *Subcase $c' \le 2^n - 2$:* The final-cell rule requires `AllOnesPath` ($\mathrm{val}(x) = 2^n - 1$), so an interior $\mathrm{PushRule}$ fired, producing $\mathrm{st}' \in \mathrm{children}(\mathrm{st}(x))$ with $\lambda^T(\mathrm{st}') = \sigma' = F_d(\tau_L, \tau_C, \tau_R)$, $x'$ with $\mathrm{st}(x') = \mathrm{st}'$ and $\mathrm{val}(x') = c'$ (Lemma 2(3)), and $x_0$ with $\mathrm{st}(x_0) = \mathrm{st}'$ and $\mathrm{val}(x_0) = 0$ satisfying $\mathrm{PopVerify}_{(\tau_L, \tau_C, \tau_R)}(x_0)$ and $\mathrm{BuildCfg}_{d, h'}(x')$. Since $\mathrm{anc}_{c'+1}(\mathrm{st}') = \mathrm{anc}_{c+1}(\mathrm{st}(x))$ is $\texttt{\$}_d$ and $\mathrm{anc}_{c'+2}(\mathrm{st}')$ encodes $C$, the ancestors of $\mathrm{st}'$ at distances $2^n, 2^n + 1, 2^n + 2$ are:
    - $\mathrm{anc}_{2^n}(\mathrm{st}') = \mathrm{anc}_{2^n - 1 - (c' + 1)}(\mathrm{anc}_{c'+2}(\mathrm{st}'))$, labeled $\sigma_{c'+1}$;
    - $\mathrm{anc}_{2^n + 1}(\mathrm{st}') = \mathrm{anc}_{2^n - 1 - c'}(\mathrm{anc}_{c'+2}(\mathrm{st}'))$, labeled $\sigma_{c'}$;
    - $\mathrm{anc}_{2^n + 2}(\mathrm{st}') = \mathrm{anc}_{2^n - 1 - (c' - 1)}(\mathrm{anc}_{c'+2}(\mathrm{st}'))$, labeled $\sigma_{c'-1}$.
    By Claim 3.1 (with $k = 0$), $(\tau_L, \tau_C, \tau_R) = (\sigma_{c'-1}, \sigma_{c'}, \sigma_{c'+1})$, so $\sigma' = F_d(\sigma_{c'-1}, \sigma_{c'}, \sigma_{c'+1})$. The head-flag update preserves the head-flag invariant, so $\mathrm{st}'$ validly encodes a $(c'+1)$-cell $\delta_d$-successor prefix above $C$ with head-flag $h'$, and IH (3) on $x'$ at stage $r - 1$ yields that $C' = \mathrm{step}_d(C)$ exists and admits a finite accepting computation tree.
  - *Subcase $c' = 2^n - 1$:* Every interior $\mathrm{PushRule}$ requires $\mathrm{bit}_k(x) = 0$, so the final-cell rule fired, producing $\mathrm{st}' \in \mathrm{children}(\mathrm{st}(x))$ with $\lambda^T(\mathrm{st}') = \sigma' = F_d(\tau_L, \tau_C, \#)$, $x_0$ with $\mathrm{val}(x_0) = 0$ satisfying $\mathrm{PopVerify}_{(\tau_L, \tau_C, \#)}(x_0)$, and $x'$ with $\mathrm{st}(x') = \mathrm{st}'$ and $\mathrm{val}(x') = 2^n - 1$ satisfying $\mathrm{EndConfig}_{q_{\mathrm{fin}}}(x')$. Here $\mathrm{anc}_{2^n}(\mathrm{st}') = \mathrm{anc}_{c'+1}(\mathrm{st}')$ has label $\texttt{\$}_d \in L_R(\#)$, $\mathrm{anc}_{2^n + 1}(\mathrm{st}')$ has label $\sigma_{2^n - 1}$, and $\mathrm{anc}_{2^n + 2}(\mathrm{st}')$ has label $\sigma_{2^n - 2}$. By Claim 3.1, $(\tau_L, \tau_C) = (\sigma_{2^n - 2}, \sigma_{2^n - 1})$, so $\sigma' = F_d(\sigma_{2^n - 2}, \sigma_{2^n - 1}, \#)$. By Lemma 1, $\mathrm{st}'$ validly encodes the complete well-formed successor configuration $C' = \mathrm{step}_d(C)$, and by the head-flag invariant its unique head state is $q_{\mathrm{fin}}$. IH (1) at stage $r - 1$ yields a finite accepting computation tree from $C'$. $\square$

**Claim 3.3 (Initialization from $P_{\mathrm{ans}}(v)$).** If $P_{\mathrm{ans}}(v) \in \mathcal{T}_{\PP_{M, w}}^\omega(T)$, the unique rule for $P_{\mathrm{ans}}$ produces $v \to x_{\mathrm{bot}} \to u_0 \to \cdots \to u_{m'-1}$ labeled $\texttt{top}, \texttt{bot}, \iota_0, \dots, \iota_{m'-1}$, and $x_{\mathrm{init}}$ with $\mathrm{st}(x_{\mathrm{init}}) = u_{m'-1}$ and $\mathrm{val}(x_{\mathrm{init}}) = m' - 1$ satisfying $\mathrm{FillBlanks}(x_{\mathrm{init}})$. An immediate backward induction on $c = 2^n - 1, \dots, m' - 1$ through `FillBlanks` / `FillBlanksReady` (using Lemma 2(3)) shows that there is a descendant $\mathrm{st}^*$ of $u_{m'-1}$ obtained by pushing $2^n - m'$ nodes labeled $\Blank$—so $\mathrm{st}^*$ validly encodes the exact initial configuration $C_0$ with head state $q_0$—and a node $x^*$ with $\mathrm{st}(x^*) = \mathrm{st}^*$ satisfying $\mathrm{EndConfig}_{q_0}(x^*)$. By Claim 3.2(1), $M$ has a finite accepting computation tree starting from $C_0$, i.e., $M$ accepts $w$. $\square$

---

#### Lemma 4 (Completeness — Finite Witness Tree)
If $M$ accepts $w$, then there exists a finite unranked unordered $\Sigma$-labeled tree $T_{\mathrm{wit}}$ such that $P_{\mathrm{ans}}(\mathrm{root}(T_{\mathrm{wit}})) \in \mathcal{T}_{\PP_{M, w}}^\omega(T_{\mathrm{wit}})$.

*Proof.* Fix a finite accepting computation tree $\mathcal{T}_{\mathrm{acc}}$ of $M$ on $w$. Construct $T_{\mathrm{wit}}$ as follows:
1. Create a root node $v_{\mathrm{top}}$ labeled $\texttt{top}$ and one child $v_{\mathrm{bot}}$ labeled $\texttt{bot}$.
2. Embed $\mathcal{T}_{\mathrm{acc}}$ recursively as a finite tree of **stack nodes** below $v_{\mathrm{bot}}$:
   - Below $v_{\mathrm{bot}}$, append the $2^n$-node chain $\sigma_0^{(0)} \to \cdots \to \sigma_{2^n - 1}^{(0)}$ of the root configuration $C_0$.
   - For each node $\eta \in \mathcal{T}_{\mathrm{acc}}$ whose configuration $C$ ends at stack node $u_\eta$: if $\eta$ is an accepting leaf ($q_a$), stop; if $\eta$ has child(ren) corresponding to transition(s) $d \in D_\eta \subseteq \{0, 1\}$ ($|D_\eta| = 1$ for $Q_\exists$, $D_\eta = \{0, 1\}$ for $Q_\forall$) with successor configuration $C'_d = \sigma'_0 \cdots \sigma'_{2^n - 1}$, attach for each $d \in D_\eta$ a child labeled $\texttt{\$}_d$ to $u_\eta$, followed by the $2^n$-node chain $\sigma'_0 \to \cdots \to \sigma'_{2^n - 1}$ ending at $u_{\eta, d}$, and recurse.
3. For **every** stack node $u$ in $T_{\mathrm{wit}}$ (including $v_{\mathrm{bot}}$, every cell node, and every delimiter node $\texttt{\$}_d$), attach a complete binary 3-step counter tree $B_n(u)$ of height $3n + 1$: root $r_u$ labeled $r$, where each level $i \in \{1, \dots, n\}$ branches into both $\texttt{0} \to \texttt{1} \to s$ (bit $0$) and $\texttt{1} \to \texttt{0} \to s$ (bit $1$). Denote the unique leaf of $B_n(u)$ encoding $k \in \{0, \dots, 2^n - 1\}$ by $\ell(u, k)$.

Since $\mathcal{T}_{\mathrm{acc}}$ is finite, $T_{\mathrm{wit}}$ is finite. Crucially, **every** stack node $u$ has $\mathrm{depth}(u) \ge 1$ (since $\mathrm{depth}(v_{\mathrm{bot}}) = 1$ with $\mathrm{parent}(v_{\mathrm{bot}}) = v_{\mathrm{top}}$), so $\mathrm{parent}(u)$ always exists in $T_{\mathrm{wit}}$. Thus, for any two counter paths in $\mathrm{IncRules}$, $\mathrm{PushRule}$, or $\mathrm{PopRule}$ with matching bit $b \in \{0, 1\}$ at position $i$, the bridge node $z_i$ is explicitly witnessed by $z_i = u$ (when $b = 0$) or $z_i = \mathrm{parent}(u)$ (when $b = 1$), both of which exist in $T_{\mathrm{wit}}$.

Now verify bottom-up derivations in $\mathcal{T}_{\PP_{M, w}}^\omega(T_{\mathrm{wit}})$:
- Every leaf $\ell(u, k)$ derives $\mathrm{ValidBitPath}_n(\ell(u, k))$.
- For every cell node $u_c$ of every non-root configuration $C_{t+1} = \mathrm{step}_d(C_t)$ with predecessor window $T_c = (\sigma_{c-1}^{(t)}, \sigma_c^{(t)}, \sigma_{c+1}^{(t)})$: backward induction on $k = 2^n - 1, 2^n - 2, \dots, 0$ derives $\mathrm{PopVerify}_{T_c}(\ell(\mathrm{anc}_k(u_c), k))$ (base case $k = 2^n - 1$ checks the 3 ancestors at distances $1, 2, 3$ above $\mathrm{anc}_{2^n - 1}(u_c)$, i.e., distances $2^n, 2^n + 1, 2^n + 2$ above $u_c$, which match $T_c$; step $k \to k - 1$ applies `IncRules` then `PopRule`, using $\mathrm{depth}(\mathrm{anc}_k(u_c)) \ge 3$ so $\mathrm{parent}$ always exists). In particular, $\mathrm{PopVerify}_{T_c}(\ell(u_c, 0))$ holds for every $c \in \{0, \dots, 2^n - 1\}$.
- By bottom-up induction on $\mathcal{T}_{\mathrm{acc}}$: every accepting leaf derives $\mathrm{EndConfig}_{q_a}(\ell(u_\eta, 2^n - 1))$; for every internal node $\eta$ and each $d \in D_\eta$, backward induction on $c = 2^n - 1, \dots, 0$ derives $\mathrm{BuildCfgReady}_{d, h_c}$ and $\mathrm{BuildCfg}_{d, h_c}$ along $C'_d$ (using Lemma 1 and the verified $\mathrm{PopVerify}_{T_c}$ facts), hence $\mathrm{Launch}_d(\ell(u_\eta, 2^n - 1))$; hence $\mathrm{EndConfig}_q(\ell(u_\eta, 2^n - 1))$ holds for every $\eta \in \mathcal{T}_{\mathrm{acc}}$, including the root $C_0$.
- Backward induction on $c = 2^n - 1, \dots, m' - 1$ through `FillBlanksReady` / `FillBlanks` derives $\mathrm{FillBlanks}(\ell(u_{m'-1}, m' - 1))$, and the answer rule derives $P_{\mathrm{ans}}(v_{\mathrm{top}}) = P_{\mathrm{ans}}(\mathrm{root}(T_{\mathrm{wit}}))$. $\square$

---

### 3.4 Corollary 5 (Unordered, Ordered, Boolean, Unary, and Fixed-Alphabet $\mathsf{2EXPTIME}$-Hardness)

Combining Lemmas 3 and 4, for every normalized $2^{p(|w|)}$-space ATM $M$ and input $w$:
$$w \in L(M) \iff \exists \text{ finite unordered } T:\, P_{\mathrm{ans}}(\mathrm{root}(T)) \in \mathcal{T}_{\PP_{M, w}}^\omega(T) \iff \exists \text{ finite unordered } T\,\exists v \in V^T:\, P_{\mathrm{ans}}(v) \in \mathcal{T}_{\PP_{M, w}}^\omega(T).$$
- **Complement closure:** Since $\mathsf{2EXPTIME}$ is a deterministic complexity class, $\mathrm{co\text{-}2EXPTIME} = \mathsf{2EXPTIME}$; thus $\mathsf{2EXPTIME}$-hardness of non-emptiness implies $\mathsf{2EXPTIME}$-hardness of emptiness.
- **All unordered schemas $\tau_u^{N \cup \{\Desc\}}$ ($N \subseteq \{\Root, \Leaf\}$):** Because $\PP_{M, w}$ uses only $\tau_u^{\Desc} \subseteq \tau_u^{N \cup \{\Desc\}}$, both Boolean and unary emptiness for $\mathrm{mDatalog}(\tau_u^{N \cup \{\Desc\}})$ are $\mathsf{2EXPTIME}$-hard.
- **All ordered schemas $\tau_o^{M \cup \{\Child, \Desc\}}$ ($M \subseteq \{\Root, \Leaf, \Ls, \Child\}$):** Because $\tau_u^{\Desc} = \{\Child, \Desc\} \subseteq \tau_o^{\Child, \Desc} \subseteq \tau_o^{M \cup \{\Child, \Desc\}}$ and every $\mathrm{mDatalog}(\tau_{u, \Sigma}^{\Desc})$ query is invariant under child ordering (an ordered $\Sigma$-tree $T_o$ satisfies $Q$ iff its underlying unordered $\Sigma$-tree $T_u$ satisfies $Q$, and every unordered tree admits an ordering), the **exact same** reduction proves $\mathsf{2EXPTIME}$-hardness of both Boolean and unary emptiness for $\mathrm{mDatalog}(\tau_o^{M \cup \{\Child, \Desc\}})$ on finite unranked ordered trees.
- **Fixed-alphabet strengthening:** By Chandra–Kozen–Stockmeyer (`doi:10.1145/322234.322243`, Theorem 3.4 & Corollary 3.6, $\mathrm{ASPACE}(S) = \bigcup_{c > 0} \mathrm{DTIME}(c^S)$), standard universal simulation gives a single fixed normalized universal ATM $M_0$ that accepts $\langle M, x, 1^t \rangle$ iff ATM $M$ accepts $x$ in space $2^t$, running in space $O(|M| \cdot 2^t) \le 2^{|\langle M, x, 1^t \rangle| + c_0}$ for an explicit constant $c_0 \in \mathbb{N}$ (so the polynomial bound $p(m) = m + c_0$ holds unconditionally for all input lengths $m$). Thus $L(M_0)$ is $\mathsf{2EXPTIME}$-complete under polynomial-time reductions. Applying the construction above to $M_0$ uses the **single fixed finite alphabet** $\Sigma_0 = \{\texttt{top}, \texttt{bot}, \texttt{\$}_0, \texttt{\$}_1, r, s, \texttt{0}, \texttt{1}\} \sqcup \Gamma_0 \sqcup (Q_{M_0} \times \Gamma_0)$ independent of the input word $w$.

---

## 4. Part II — Self-Contained $\mathsf{2EXPTIME}$ Upper Bound

To ensure complete rigor—and avoid relying on minor typographical errors in `arXiv:1404.0606v1` (`appendix.tex` Lemma 26 L2220, L2229, L2245 writing `$y{=}z$` for `$y{=}x$`, and `Fact 24` L2096–2117 omitting fresh auxiliary IDBs per rule)—we provide a concise, self-contained proof that unary and Boolean emptiness for $\mathrm{mDatalog}(\tau_{\mathrm{GK}}^{\Child, \Desc})$ on finite ordered trees (and hence for all schemas $\tau_u^{N \cup \{\Desc\}}$ and $\tau_o^{M \cup \{\Child, \Desc\}}$) belongs to $\mathsf{2EXPTIME}$. (For query containment, Theorem 5 of Frochaux–Grohe–Schweikardt `arXiv:1404.0606v1` also yields emptiness in $\mathsf{2EXPTIME}$ via $Q = \emptyset \iff Q \subseteq Q_\bot$.)

### Step 1: Unordered to Ordered Reduction
Any $\mathrm{mDatalog}(\tau_{u, \Sigma}^{\Root, \Leaf, \Desc})$ query $Q$ is syntactically a $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma}^{\Child, \Desc})$ query and is invariant under child ordering; hence it is empty on finite unordered $\Sigma$-trees iff it is empty on finite ordered $\Sigma$-trees. It therefore suffices to decide unary and Boolean emptiness for $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma}^{\Child, \Desc})$ on finite ordered $\Sigma$-trees in $\mathsf{2EXPTIME}$.

### Step 2: Canonical LCA+$\Ns$ Acyclicization (Single-Exponential)
Extending the single-exponential conjunctive-query acyclicization of Gottlob, Koch, and Schulz [6] (`doi:10.1145/1131342.1131345`, Theorem 6.6) to include $\Fc$, call a monadic Datalog rule $\rho$ *acyclic* if the undirected multigraph (shadow) of its binary atoms over $\{\Fc, \Ns, \Child, \Desc\}$ has no cycle (including no parallel edges and no self-loops). Note that because pairwise LCA closure gives every skeleton $(W, E_{\mathcal{K}})$ below a unique root $w_{\mathrm{root}}$, every generated acyclic rule $\rho_{\mathcal{K}}$ is automatically a **single connected** rooted directed tree (even if the original rule $\rho$ had disconnected body components).

#### Lemma 6 (Canonical Tree-Skeleton Acyclicization)
Every unary $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma}^{\Child, \Desc})$ query $Q = (\PP, P)$ of size $N$ can be rewritten in $2^{O(N \log N)}$ time into an equivalent acyclic $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma}^{\Child, \Desc})$ query $Q' = (\PP', P)$ of size $2^{O(N \log N)}$.

*Proof.* Consider any rule $\rho : H(x_0) \leftarrow B_\rho(V)$ in $\PP$ with $k = |V| \le N$ variables. Call a triple $\mathcal{K} = (W, E_{\mathcal{K}}, \pi)$ a **canonical acyclic skeleton** for $\rho$ if:
1. $W$ is a finite set of vertices with $|W| \le 2k - 1$ (say $W = \{1, \dots, s\}$ with $1 \le s \le 2k - 1$);
2. $\pi : V \to W$ is a map;
3. $E_{\mathcal{K}}$ is a set of directed edges on $W$ labeled by $\{\Fc, \Ns, \Child, \Desc\}$ such that $(W, E_{\mathcal{K}})$ is a **rooted directed tree** (hence has zero undirected cycles, no parallel edges, and no self-loops) in which:
   - every node has at most one outgoing $\Fc$-edge and at most one outgoing $\Ns$-edge, and
   - no node with an incoming $\Ns$-edge also has an incoming $\Fc$-edge (already implied by in-degree $\le 1$);
4. every binary atom $R(x, y)$ of $B_\rho$ ($R \in \{\Fc, \Ns, \Child, \Desc\}$) is **semantically entailed** on all ordered trees by the conjunction of edges in $E_{\mathcal{K}}$ on $(\pi(x), \pi(y))$:
   - for $R = \Ns$: $(\pi(x), \pi(y))$ is an $\Ns$-edge in $E_{\mathcal{K}}$;
   - for $R = \Fc$: $(\pi(x), \pi(y))$ is an $\Fc$-edge in $E_{\mathcal{K}}$;
   - for $R = \Child$: the unique directed path in $E_{\mathcal{K}}$ from $\pi(x)$ to $\pi(y)$ consists of one $\Fc$- or $\Child$-edge followed by zero or more $\Ns$-edges;
   - for $R = \Desc$: the unique directed path in $E_{\mathcal{K}}$ from $\pi(x)$ to $\pi(y)$ has length $\ge 1$ and its **first** edge is labeled $\Fc$, $\Child$, or $\Desc$ (followed by zero or more edges from $\{\Fc, \Ns, \Child, \Desc\}$).

For each valid skeleton $\mathcal{K}$, form the acyclic rule $\rho_{\mathcal{K}}$ with head $H(\pi(x_0))$, binary body atoms $E_{\mathcal{K}}$, and unary body atoms $\{U(\pi(x)) : U(x) \in B_\rho\}$. Replace $\rho$ in $\PP$ by $\{\rho_{\mathcal{K}}\}$ over all valid skeletons $\mathcal{K}$.

- **Size & time:** There are at most $\sum_{s=1}^{2k-1} s^k \cdot (4s)^{s-1} = 2^{O(k \log k)}$ candidate triples $(W, E_{\mathcal{K}}, \pi)$, and checking conditions (3)–(4) takes $O(k^2)$ time per candidate. Thus $\PP'$ has size $2^{O(N \log N)}$ and is computed in $2^{O(N \log N)}$ time.
- **Soundness ($\rho_{\mathcal{K}} \models \rho$):** Condition (4) guarantees that on every ordered tree $T$, any homomorphism $g : W \to V^T$ satisfying $E_{\mathcal{K}}$ and the unary atoms of $\rho_{\mathcal{K}}$ composes to $h = g \circ \pi : V \to V^T$ satisfying every atom of $B_\rho$: in any ordered tree, $\Fc \circ \Ns^* \subseteq \Child$, $\Child \circ \Ns^* \subseteq \Child$, and by induction on path length, any path starting with an edge in $\{\Fc, \Child, \Desc\}$ followed by arbitrary edges in $\{\Fc, \Ns, \Child, \Desc\}$ stays strictly inside $\Desc$ (since $\Desc \circ \Ns \subseteq \Desc$, because $\Ns$-related nodes share the same parent).
- **Completeness ($\rho \models \bigvee_{\mathcal{K}} \rho_{\mathcal{K}}$):** Let $h : V \to V^T$ satisfy $B_\rho$ in a finite ordered tree $T$. Let $W_0 = h(V)$ and let $W_1 \subseteq V^T$ be the closure of $W_0$ under pairwise least common ancestors in $T$; standard tree combinatorics gives $|W_1| \le 2|W_0| - 1 \le 2k - 1$, and $W_1$ has a unique minimum-depth element $w_{\mathrm{root}}$ that is an ancestor of every node in $W_1$. Partition $W_1$ into maximal contiguous $\Ns$-chains $u_1 \xrightarrow{\Ns} u_2 \xrightarrow{\Ns} \cdots \xrightarrow{\Ns} u_\ell$ present inside $W_1$ (two nodes $u, u' \in W_1$ are linked by $\Ns$ iff $\Ns^T(u, u')$ holds). Build $E_{\mathcal{K}}$ on $W_1$ by:
  - adding $\Ns(u_j, u_{j+1})$ along each chain ($1 \le j < \ell$);
  - for the head $u_1$ of every chain with $u_1 \neq w_{\mathrm{root}}$, let $a \in W_1$ be the unique deepest strict ancestor of $u_1$ in $W_1$ (which exists since $w_{\mathrm{root}} \in W_1$), and add the single edge $\Fc(a, u_1)$ if $\Fc^T(a, u_1)$ holds, else $\Child(a, u_1)$ if $\Child^T(a, u_1)$ holds, else $\Desc(a, u_1)$.
  Then:
  - Every $v \in W_1 \setminus \{w_{\mathrm{root}}\}$ has in-degree exactly $1$ in $E_{\mathcal{K}}$, and every edge in $E_{\mathcal{K}}$ strictly increases the lexicographic pair $(\mathrm{depth}_T(v), \mathrm{sib\_index}_T(v))$, so $(W_1, E_{\mathcal{K}})$ is a rooted directed tree satisfying (3) and faithfully realized by the identity map $W_1 \hookrightarrow V^T$.
  - Every binary atom $R(x, y)$ of $B_\rho$ satisfies (4): if $R = \Ns$, then $(h(x), h(y)) \in E_{\mathcal{K}}$ directly; if $R = \Fc$, then $h(y)$ has no left sibling in $T$, so $h(y)$ is the head of its $\Ns$-chain and its deepest strict ancestor in $W_1$ is $\mathrm{parent}_T(h(y)) = h(x) \in W_0 \subseteq W_1$, giving $\Fc(h(x), h(y)) \in E_{\mathcal{K}}$; if $R = \Child$, then $h(y)$ lies in an $\Ns$-chain whose head $u_1$ has the same parent $h(x) \in W_1$, so either $\Fc(h(x), u_1)$ or $\Child(h(x), u_1)$ lies in $E_{\mathcal{K}}$ followed by $\Ns^*$ to $h(y)$; if $R = \Desc$, then $h(x)$ is a strict ancestor of $h(y)$ in $T$, so walking backward in $E_{\mathcal{K}}$ from $h(y)$ along $\Ns$-edges to a chain-head $u_1$ (which preserves depth and parent, hence keeps $u_1$ strictly below $h(x)$) and then up to its deepest strict ancestor $a \in W_1$ strictly decreases depth; because $a$ and $h(x)$ are both strict ancestors of $u_1$ (hence linearly ordered in $T$) and $h(x) \in W_1$, maximality of $\mathrm{depth}_T(a)$ implies $\mathrm{depth}_T(a) \ge \mathrm{depth}_T(h(x))$, so the walk cannot skip past $h(x)$ and must arrive at $h(x) \in W_1$ via an upward $\{\Fc, \Child, \Desc\}$-step; hence the first edge on the forward path from $h(x)$ to $h(y)$ in $E_{\mathcal{K}}$ lies in $\{\Fc, \Child, \Desc\}$. Thus $\mathcal{K} = (W_1, E_{\mathcal{K}}, h)$ is a valid canonical skeleton and $\rho_{\mathcal{K}}$ fires at $h(x_0)$. $\square$

### Step 3: TMNF Decomposition, $\Desc$/$\Child$-Elimination, and 2ATA $\to$ NBTA Emptiness
Starting from the acyclic $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma}^{\Child, \Desc})$ query $Q'$ of size $M_1 = 2^{O(N \log N)}$:
1. **Linear decomposition into TMNF (with $\Desc$):** Decorate each skeleton vertex $y \in W$ lacking a unary atom in $\rho_{\mathcal{K}}$ with the tautological unary IDB $\mathrm{True}(y)$ (defined by $\mathrm{True}(y) \leftarrow \Label_\alpha(y)$ for all $\alpha \in \Sigma$). Since every rule $\rho_{\mathcal{K}}$ of $Q'$ is a single connected rooted directed tree, Gottlob and Koch (*J. ACM* **51**(1):74–113, 2004, `doi:10.1145/962446.962450`, Lemma 5.8) decomposes $Q'$ in linear time into rules of the exact forms $X(x) \leftarrow R(x, y), Y(y)$, $X(x) \leftarrow R(y, x), Y(y)$, $X(x) \leftarrow Y(x), Z(x)$, and $X(x) \leftarrow U(x)$ (with $U \in \{\Label_\alpha, \Root, \Leaf, \Ls\}$).
2. **Exact $\Desc$- and $\Child$-elimination (via fresh auxiliary IDBs):** Over trees, replace each individual $\Desc$ rule $\rho : X(x) \leftarrow \Desc(x, y), Y(y)$ by three rules using a **fresh** auxiliary IDB $X_\rho$ (preventing unintended upward propagation from other rules with head $X$, unlike `arXiv:1404.0606v1` Fact 24):
   $$X_\rho(x) \leftarrow \Child(x, y), Y(y); \qquad X_\rho(x) \leftarrow \Child(x, y), X_\rho(y); \qquad X(x) \leftarrow X_\rho(x)$$
   (and symmetrically for $\rho : X(x) \leftarrow \Desc(y, x), Y(y)$: $X_\rho(x) \leftarrow \Child(y, x), Y(y)$; $X_\rho(x) \leftarrow \Child(y, x), X_\rho(y)$; $X(x) \leftarrow X_\rho(x)$). Next, eliminate each individual $\Child$ TMNF rule into $\tau_{\mathrm{GK}} = \{\Fc, \Ns, \Root, \Leaf, \Ls\}$ in linear time using a fresh auxiliary IDB $X'_\rho$ per rule via $\Child = \Fc \circ \Ns^*$ (Gottlob–Koch 2004, `doi:10.1145/962446.962450`, Theorem 5.2): replace $\rho : X(x) \leftarrow \Child(x, y), Y(y)$ by $\{X'_\rho(y) \leftarrow Y(y);\; X'_\rho(y) \leftarrow \Ns(y, z), X'_\rho(z);\; X(x) \leftarrow \Fc(x, y), X'_\rho(y)\}$ and $\rho : X(x) \leftarrow \Child(y, x), Y(y)$ by $\{X'_\rho(y) \leftarrow \Fc(z, y), Y(z);\; X'_\rho(x) \leftarrow \Ns(y, x), X'_\rho(y);\; X(x) \leftarrow X'_\rho(x)\}$. This yields an equivalent TMNF $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma})$ query $Q''$ of size $M = O(M_1) = 2^{O(N \log N)}$.
3. **FCNS binary encoding and 2ATA $\to$ NBTA emptiness:** Under the standard bijection between finite ordered unranked $\Sigma$-trees $T$ and finite binary trees $T_{\mathrm{bin}}$ over $\Sigma \times \{\mathrm{root}, \mathrm{left}, \mathrm{right}\}$ (where left-child represents $\Fc$, right-child represents $\Ns$, absence of left/right child represents $\Leaf$/$\Ls$, the binary root represents $\Root$ and has no right child, and the positional tag $\{\mathrm{root}, \mathrm{left}, \mathrm{right}\}$ lets upward moves in $T_{\mathrm{bin}}$ distinguish $\Fc^{-1}$ from $\Ns^{-1}$), the TMNF $\mathrm{mDatalog}(\tau_{\mathrm{GK}, \Sigma})$ query $Q''$ translates in linear time $O(M)$ to a two-way alternating tree automaton (2ATA) $\mathcal{A}$ on binary trees with $O(M)$ states (finite-run reachability acceptance matching least-fixpoint derivation on finite trees) accepting a valid FCNS binary tree $T_{\mathrm{bin}}$ iff $\mathrm{root}(T) \in \llbracket Q'' \rrbracket(T)$ (for Boolean emptiness) or iff $\exists v \in V^T : v \in \llbracket Q'' \rrbracket(T)$ (for unary emptiness, adding an initial nondeterministic downward walk state to guess $v$). By Cosmadakis, Gaifman, Kanellakis, and Vardi (*STOC* 1988, `doi:10.1145/62212.62259`) and Vardi (*ICALP* 1998, `doi:10.1007/bfb0055090`, Theorem 4.2), every $O(M)$-state 2ATA converts in single-exponential time $2^{O(M^2)}$ into an equivalent nondeterministic bottom-up binary tree automaton (NBTA) $\mathcal{B}$ of size $2^{O(M^2)} = 2^{2^{O(N \log N)}}$. Finally, we intersect $\mathcal{B}$ with the fixed $O(1)$-state deterministic FCNS-validity NBTA $\mathcal{B}_{\mathrm{FCNS}}$ enforcing that the binary root is tagged $\mathrm{root}$ and has no right child, every left child is tagged $\mathrm{left}$, and every right child is tagged $\mathrm{right}$; this product NBTA $\mathcal{B} \cap \mathcal{B}_{\mathrm{FCNS}}$ has size $O(|\mathcal{B}|) = 2^{2^{O(N \log N)}}$ and accepts a binary tree iff it encodes a finite ordered $\Sigma$-tree witnessing $Q \neq \emptyset$. Its emptiness is decidable in time polynomial in $|\mathcal{B}|$ by bottom-up reachable-state saturation, placing emptiness in $\mathsf{2EXPTIME}$.

Combining Parts I and II proves Theorem 1. $\blacksquare$

---

## 5. Completed Table 1 (`arXiv:1608.06130v1`, `tbl:results`)

With Theorem 1, every entry of Table 1 in Frochaux & Schweikardt (`arXiv:1608.06130v1`) is completely settled:

| Problem | $\tau_u^N$ | $\tau_o^M$ | $\tau_u^{N \cup \{\Desc\}}$ | $\tau_o^{M \cup \{\Child, \Desc\}}$ | $\tau_{\mathrm{GK}}^{\Child, \Desc}$ | Tree Class |
|---|---|---|---|---|---|---|
| **Emptiness** | $\mathsf{EXPTIME}$-c | $\mathsf{EXPTIME}$-c | **$\mathsf{2EXPTIME}$-c (Thm. 1)** | **$\mathsf{2EXPTIME}$-c (Thm. 1)** | $\mathsf{2EXPTIME}$-c | *unranked* |
| **Emptiness** | $\mathsf{EXPTIME}$-c | $\mathsf{EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | *ranked* |
| **Equivalence** | $\mathsf{EXPTIME}$-c | $\mathsf{EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | *unranked & ranked* |
| **Containment** | $\mathsf{EXPTIME}$-c | $\mathsf{EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | $\mathsf{2EXPTIME}$-c | *unranked & ranked* |

*(Here $N \subseteq \{\Root, \Leaf\}$ and $M \subseteq \{\Root, \Leaf, \Ls, \Child\}$; "c" denotes complete.)*

---

## 6. Exact Machine Verification

The companion zero-float script [verify.py](file:///Users/kolin/Documents/open-math/targets/frochaux-1608.06130-mdatalog-unranked-empty/verify.py) implements a generic exact least-fixpoint evaluator $\mathcal{T}_\PP^\omega(T)$ for $\mathrm{mDatalog}(\tau_{u, \Sigma}^{\Desc})$ and constructs the literal program $\PP_{M, w}$ of Section 3.2, verifying:
- **Suite 1:** Exhaustive bijection and spoof-rejection of `ValidBitPath_n`, `IncRules`, `PushRule`, and `PopRule` for $n = 2$ and $n = 3$ with injected $(\texttt{1}, \texttt{1})$ and $(\texttt{0}, \texttt{0})$ spoof paths.
- **Suite 2:** End-to-end $n = 2$ (tape length $4$) accepting and rejecting branching ATMs, adversarial single-cell cheats at every tape position $c \in \{0, 1, 2, 3\}$ with spoofs and non-root decoy `top` nodes (verifying both Boolean and unary soundness), and boundary edge cases (empty input, immediate halt, off-tape moves).
- **Suite 3:** End-to-end $n = 3$ (tape length $8$) accepting and rejecting branching ATMs exercising full 3-bit carry rollover (`011` $\to$ `100`), universal branching, and cell-0/cell-7 verification.
- **Suite 4:** Negative-control mutations proving that omitting either `ValidBitPath_n` or the $\Desc$ atoms in `PopRule` produces false positives on adversarial trees (confirming both locks are load-bearing).
- **Suite 5:** Schema purity check (every atom lies strictly in $\tau_u^{\Desc} \cup \mathrm{idb}(\PP)$) and child-order invariance confirming transfer to ordered trees ($\tau_o^{M \cup \{\Child, \Desc\}}$).

---

## 7. References (CrossRef / DataCite / CEUR-WS Verified)

1. A. Frochaux and N. Schweikardt, *"Monadic Datalog Containment on Trees Using the Descendant-Axis"*, *Proc. AMW 2016*, CEUR-WS Vol. **1644**, Paper 35, 2016; `arXiv:1608.06130v1`, `doi:10.48550/arXiv.1608.06130`.
2. A. Frochaux, M. Grohe, and N. Schweikardt, *"Monadic Datalog Containment on Trees"*, *Proc. AMW 2014*, CEUR-WS Vol. **1189**, Paper 11, 2014; full version `arXiv:1404.0606v1`, `doi:10.48550/arXiv.1404.0606`.
3. A. Frochaux, *"Static analysis of monadic datalog on finite labeled trees"*, PhD thesis, Humboldt-Universität zu Berlin, 2017, `doi:10.18452/17719`.
4. A. K. Chandra, D. C. Kozen, and L. J. Stockmeyer, *"Alternation"*, *Journal of the ACM*, **28**(1):114–133, 1981, `doi:10.1145/322234.322243`.
5. G. Gottlob and C. Koch, *"Monadic datalog and the expressive power of languages for Web information extraction"*, *Journal of the ACM*, **51**(1):74–113, 2004, `doi:10.1145/962446.962450`.
6. G. Gottlob, C. Koch, and K. U. Schulz, *"Conjunctive queries over trees"*, *Journal of the ACM*, **53**(2):238–272, 2006, `doi:10.1145/1131342.1131345`.
7. S. Cosmadakis, H. Gaifman, P. Kanellakis, and M. Y. Vardi, *"Decidable optimization problems for database logic programs"*, *Proc. STOC '88*, pp. 477–490, 1988, `doi:10.1145/62212.62259`.
8. M. Y. Vardi, *"Reasoning about the past with two-way automata"*, *Proc. ICALP 1998*, Springer LNCS **1443**, pp. 628–641, 1998, `doi:10.1007/bfb0055090`.
9. H. Björklund, W. Martens, and T. Schwentick, *"Optimizing Conjunctive Queries over Trees Using Schema Information"*, *Proc. MFCS 2008*, Springer LNCS **5162**, pp. 132–143, 2008, `doi:10.1007/978-3-540-85238-4_10`.

# Exact Complexity of Deciding Tree Duality: EXPTIME-Completeness

**Target:** `larose-0707.2562-tree-duality-complexity`
**Primary Source:** Benoît Larose, Cynthia Loten, and Claude Tardif, *"A Characterisation of First-Order Constraint Satisfaction Problems"*, *Logical Methods in Computer Science* **3**(4):6 (2007), `arXiv:0707.2562v2` (`FOlmcsrev1.tex`, lines 452–469 and 1743–1748).
**Follow-up Source:** Hubie Chen and Benoît Larose, *"Asking the Metaquestions in Constraint Tractability"*, *ACM Transactions on Computation Theory* **9**(3):11 (2017), `arXiv:1604.00932v2` (Proposition 6.3, Table 1, and Section 8).
**Verdict:** **SETTLED — Deciding tree duality (equivalently, existence of a set polymorphism / width-1 CSP / totally symmetric polymorphisms of all arities) is $\mathsf{EXPTIME}$-complete**, even when restricted to **rigid-core purely binary relational structures**, to **rigid-core structures over the fixed signature $\{E^{(2)}, R^{(3)}\}$**, or to **rigid-core balanced directed graphs of height $7$ (and height $4$)**.

---

## 1. Exact Primary-Source Statement & Prior Art

### 1.1 Verbatim Statement (`arXiv:0707.2562v2`, `FOlmcsrev1.tex`)

From Larose, Loten, and Tardif (`FOlmcsrev1.tex`, lines 453–466):

> Given a structure $\mathbf{A} = \langle A;R_1(\mathbf{A}),\dots,R_m(\mathbf{A})\rangle$, we define the structure $\mathcal{U}(\mathbf{A}) = \langle U;R_1(\mathcal{U}(\mathbf{A})),\dots,R_m(\mathcal{U}(\mathbf{A}))\rangle$, where $U$ is the set of all nonempty subsets of $A$, and for $i = 1, \ldots, m$, $R_i(\mathcal{U}(\mathbf{A}))$ is the set of all $r_i$-tuples $(X_1, \ldots, X_{r_i})$ such that for all $j \in \{1, \ldots, r_i\}$ and $x_j \in X_j$ there exist $x_k \in X_k$, $k \in \{1, \ldots, r_i\}\setminus \{j\}$ such that $(x_1, \ldots, x_{r_i}) \in R_i(\mathbf{A})$.
>
> **Theorem (`tddecidable`, Feder & Vardi 1998, Theorem 21):** A $\sigma$-structure $\mathbf{A}$ has tree duality if and only if there exists a homomorphism from $\mathcal{U}(\mathbf{A})$ to $\mathbf{A}$.

From Section 5 (*Conclusion*, `FOlmcsrev1.tex`, lines 1743–1748):

> Feder and Vardi's Theorem~\ref{tddecidable} shows that the problem of determining whether an input structure $\mathbf{A}$ has tree duality is decidable. In fact the proof of Theorem~\ref{foisnpc} also implies that this problem is NP-hard, but for the moment it is not known to belong to NP or even to P-space. It would be interesting to have these issues resolved.

### 1.2 Prior Bounds and Exact Resolution

Let $\mathrm{TreeDuality}$ be the decision problem: given a finite relational structure $\mathbf{A} = \langle A; R_1(\mathbf{A}), \dots, R_m(\mathbf{A}) \rangle$ (with nonempty universe $A$ and finite list of relations $R_i \subseteq A^{r_i}$ of arities $r_i \ge 1$, encoded explicitly by listing $A$ and all tuples in each $R_i$), decide whether $\mathbf{A}$ has tree duality — equivalently, by Feder & Vardi (*SIAM J. Comput.* 28(1):57–104, 1998, Theorem 21), whether there exists a homomorphism $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ (also called a *set polymorphism* of $\mathbf{A}$; Dalmau & Pearson, *CP'99*, Theorem 5; Chen & Larose 2017, Lemma 6.2).

- **Prior lower bound:** $\mathsf{NP}$-hard, even for directed graphs (Larose, Loten & Tardif 2007, Theorem `foisnpc`).
- **Prior upper bound:** Naive search for $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ lies in $\mathsf{NEXPTIME}$ (Feder & Vardi 1998). **Chen & Larose** (*ACM TOCT* 9(3):11, 2017, `arXiv:1604.00932v2`, Proposition 6.3 / `prop:set-polymorphism-exptime`) improved this upper bound to **$\mathsf{EXPTIME}$** (via computing the core and running $(2,3)$-consistency self-reduction on $\mathcal{U}(\mathbf{B})$). Their Table 1 and Section 8 left open the entire gap between $\mathsf{NP}$-hardness and $\mathsf{EXPTIME}$ (asking specifically even whether general set polymorphism is $\mathsf{coNP}$-hard, and giving no lower bound at all for idempotent set polymorphisms / core tree duality).

### 1.3 Main Results

We close this gap completely:

1. **Theorem 1 (Self-Contained $\mathsf{EXPTIME}$ Upper Bound — recovering Chen & Larose 2017, Prop. 6.3):** $\mathrm{TreeDuality} \in \mathsf{EXPTIME}$ via a direct deterministic arc-consistency self-reduction on $\mathcal{U}(\mathbf{B})$ (requiring no $(2,3)$-consistency black box).
2. **Theorem 2 ($\mathsf{EXPTIME}$-Hardness for Purely Binary Rigid Cores):** $\mathrm{TreeDuality}$ is $\mathsf{EXPTIME}$-hard under polynomial-time many-one reductions, even when restricted to finite **rigid-core** structures (whose unique endomorphism is the identity) in which **every relation is binary** (arity $2$). Consequently, deciding existence of an **idempotent set polymorphism** (equivalently, core tree duality) is also $\mathsf{EXPTIME}$-complete.
3. **Theorem 3 ($\mathsf{EXPTIME}$-Completeness for Fixed Signature and Balanced Rigid-Core Digraphs):** $\mathrm{TreeDuality}$ remains $\mathsf{EXPTIME}$-complete when restricted to:
   - rigid-core structures over the fixed signature $\sigma_2 = \{E^{(2)}, R^{(3)}\}$ (one binary and one ternary relation);
   - rigid-core **balanced directed graphs** (fixed single-binary-relation signature $\sigma_1 = \{E^{(2)}\}$) of height $7$, and (by one further application of the balanced-digraph construction $\mathcal{D}$) of height $4$.

In particular, answering Larose, Loten, and Tardif (2007, lines 1743–1748), $\mathrm{TreeDuality}$ does **not** belong to $\mathsf{NP}$ or $\mathsf{PSPACE}$ unless $\mathsf{PSPACE} = \mathsf{EXPTIME}$ (and answering Chen & Larose 2017, Table 1 Rows 1–2 and Section 8, both general and idempotent/core set polymorphism are $\mathsf{EXPTIME}$-complete, hence in particular $\mathsf{coNP}$-hard and $\mathsf{PSPACE}$-hard).

**Exact Scope Remark (What Remains Open):** Our reduction constructs non-conservative set polymorphisms ($h(X) \notin X$ on full subsets $X \subseteq B$). Thus deciding *conservative* set polymorphisms (Chen & Larose 2017, Table 1 Rows 3–4, where $h(X) \in X$ for every nonempty $X \subseteq A$) remains open between $\mathsf{NL}$-hardness and $\mathsf{EXPTIME}$.

---

## 2. Preliminaries and Notation

For a finite $\sigma$-structure $\mathbf{A} = \langle A; R_1(\mathbf{A}), \dots, R_m(\mathbf{A}) \rangle$ with nonempty universe $A$ and arities $r_i \ge 1$:
- Let $U(\mathbf{A}) := \mathcal{P}(A) \setminus \{\emptyset\}$ be the set of all nonempty subsets of $A$, and let $\mathcal{U}(\mathbf{A})$ be the power structure defined in Section 1.1. Note that if $R_i(\mathbf{A}) = \emptyset$, then $R_i(\mathcal{U}(\mathbf{A})) = \emptyset$ automatically.
- A homomorphism $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ is **idempotent** if $h(\{a\}) = a$ for all $a \in A$.
- A finite structure $\mathbf{A}$ is a **core** if every endomorphism $\varphi : \mathbf{A} \to \mathbf{A}$ is surjective (hence an automorphism), and a **rigid core** if its only endomorphism is $\mathrm{id}_A$. Note that for any rigid core $\mathbf{A}$, every homomorphism $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ is automatically idempotent (since $a \mapsto h(\{a\})$ is an endomorphism of $\mathbf{A}$).
- A directed graph (digraph) $G = (V, E)$ is **balanced** if it admits a height function $\mathrm{ht} : V \to \mathbb{Z}_{\ge 0}$ such that $\mathrm{ht}(v) = \mathrm{ht}(u) + 1$ for every $(u, v) \in E$. The **height** of a nonempty balanced digraph with $\min_{v \in V} \mathrm{ht}(v) = 0$ is $\max_{v \in V} \mathrm{ht}(v)$.

---

## 3. Theorem 1: Self-Contained $\mathsf{EXPTIME}$ Upper Bound

We include a short, completely self-contained proof of $\mathrm{TreeDuality} \in \mathsf{EXPTIME}$. (The $\mathsf{EXPTIME}$ upper bound was first proved by Chen & Larose, *ACM TOCT* 2017, Proposition 6.3, using $(2,3)$-consistency; the proof below replaces $(2,3)$-consistency by plain arc-consistency on $\mathcal{U}(\mathbf{B})$ directly.)

### Lemma 1.1 (Reduction to Idempotent Set Polymorphism on the Core)
Let $\mathbf{A}$ be a finite $\sigma$-structure, and let $\mathbf{B}$ be a minimum-cardinality induced substructure of $\mathbf{A}$ admitting a homomorphism $\rho : \mathbf{A} \to \mathbf{B}$. Then $\mathbf{B}$ is a core, and $\mathcal{U}(\mathbf{A}) \to \mathbf{A}$ if and only if there exists an **idempotent** homomorphism $f : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$.

**Proof.** If $\varphi : \mathbf{B} \to \mathbf{B}$ were a non-surjective endomorphism, then $\varphi \circ \rho : \mathbf{A} \to \mathbf{B}[\varphi(B)]$ would map $\mathbf{A}$ into a strictly smaller induced substructure, contradicting minimality of $|B|$. Hence every endomorphism of $\mathbf{B}$ is a bijection (automorphism), so $\mathbf{B}$ is a core.

($\Rightarrow$) Suppose $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ is a homomorphism. Composing the inclusion $\mathcal{U}(\mathbf{B}) \hookrightarrow \mathcal{U}(\mathbf{A})$ with $h$ and $\rho$ gives a homomorphism $g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$, $g(X) := \rho(h(X))$. Its singleton restriction $\sigma(b) := g(\{b\})$ is an endomorphism of $\mathbf{B}$, hence an automorphism of $\mathbf{B}$. Therefore $f := \sigma^{-1} \circ g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is a homomorphism satisfying $f(\{b\}) = \sigma^{-1}(\sigma(b)) = b$ for all $b \in B$.

($\Leftarrow$) Given a homomorphism $f : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$, define $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ by $h(X) := f(\rho(X))$, where $\rho(X) := \{\rho(x) : x \in X\} \subseteq B$. For any $(X_1, \dots, X_{r_i}) \in R_i(\mathcal{U}(\mathbf{A}))$, any $j \in \{1, \dots, r_i\}$, and any $y_j = \rho(x_j) \in \rho(X_j)$, there exist $x_k \in X_k$ ($k \neq j$) with $(x_1, \dots, x_{r_i}) \in R_i(\mathbf{A})$, whence $(\rho(x_1), \dots, \rho(x_{r_i})) \in R_i(\mathbf{B})$ with $\rho(x_k) \in \rho(X_k)$. Thus $(\rho(X_1), \dots, \rho(X_{r_i})) \in R_i(\mathcal{U}(\mathbf{B}))$, so $(h(X_1), \dots, h(X_{r_i})) \in R_i(\mathbf{B}) \subseteq R_i(\mathbf{A})$. $\square$

### Lemma 1.2 (Arc-Consistency Self-Reduction on $\mathcal{U}(\mathbf{B})$)
For any finite $\sigma$-structure $\mathbf{B}$ of input bit-length $N$, deciding whether $\mathbf{B}$ admits an idempotent homomorphism $f : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is solvable in deterministic time $2^{O(N^2)}$.

**Proof.** Let $U := U(\mathbf{B}) = \{X_1, \dots, X_M\}$ with $M = 2^{|B|} - 1$, ordered so that $X_1, \dots, X_{|B|}$ are the singletons $\{b\}$ ($b \in B$). A *list assignment* $L : U \to \mathcal{P}(B)$ is **arc-consistent** if for every $i \in \{1, \dots, m\}$, every $(Y_1, \dots, Y_{r_i}) \in R_i(\mathcal{U}(\mathbf{B}))$, every $j \in \{1, \dots, r_i\}$, and every $b_j \in L(Y_j)$, there exist $b_k \in L(Y_k)$ ($k \neq j$) such that $(b_1, \dots, b_{r_i}) \in R_i(\mathbf{B})$. Given an initial assignment $L_0 : U \to \mathcal{P}(B)$, the *arc-consistency closure* $\mathrm{AC}(L_0)$ is obtained by repeatedly deleting any $b_j \in L(Y_j)$ violating this condition until reaching a fixed point $L^*$.

Two observations govern $\mathrm{AC}$:
1. *(Soundness of pruning)* If $g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is a homomorphism with $g(X) \in L_0(X)$ for all $X \in U$, then by induction on pruning steps $g(X) \in L^*(X)$ for all $X \in U$; in particular, $L^*(X) \neq \emptyset$ for all $X \in U$.
2. *(Endomorphism property)* If $L^* : U \to \mathcal{P}(B)$ is arc-consistent and satisfies $L^*(X) \neq \emptyset$ for all $X \in U$, then the definition of arc-consistency is **word-for-word identical** to the condition that $L^* : \mathcal{U}(\mathbf{B}) \to \mathcal{U}(\mathbf{B})$ is an endomorphism of $\mathcal{U}(\mathbf{B})$. Consequently, if $\mathbf{B}$ admits an idempotent homomorphism $f : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$, then the composition $g' := f \circ L^* : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is a homomorphism satisfying $g'(X) = f(\{b\}) = b$ for every $X \in U$ with $L^*(X) = \{b\}$.

**Algorithm:** Set $h(\{b\}) := b$ for $1 \le t \le |B|$. For $t = |B| + 1, \dots, M$ sequentially, iterate over $b \in B$: initialize $L_0(X_s) := \{h(X_s)\}$ ($s < t$), $L_0(X_t) := \{b\}$, and $L_0(X_s) := B$ ($s > t$), and compute $L^* := \mathrm{AC}(L_0)$. If some $b \in B$ yields $L^*(X) \neq \emptyset$ for all $X \in U$, fix $h(X_t) := b$ for the first such $b$ and continue to $t + 1$; otherwise reject. After $t = M$, accept iff $h : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is a homomorphism.

**Correctness:** If no idempotent homomorphism exists, the final check rejects. Conversely, suppose an idempotent homomorphism $f : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ exists. We prove by induction on $t \in \{|B|+1, \dots, M+1\}$ the invariant: *there exists a homomorphism $g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ with $g(X_s) = h(X_s)$ for all $1 \le s < t$*. For $t = |B| + 1$, take $g = f$. Given $g$ for step $t$, testing $b = g(X_t)$ gives $g(X) \in L_0(X)$ for all $X$, so Observation 1 guarantees $\mathrm{AC}(L_0)$ has all lists nonempty; hence the loop finds a first valid $b \in B$ with $L^* = \mathrm{AC}(L_0)$ everywhere nonempty. Because $L^*(X_s) \subseteq L_0(X_s)$ is nonempty, $L^*(X_s) = \{h(X_s)\}$ for all $s < t$ and $L^*(X_t) = \{b\}$. By Observation 2, $g' := f \circ L^*$ is a homomorphism agreeing with $h$ on $X_1, \dots, X_t$, maintaining the invariant for $t + 1$. At $t = M + 1$, the invariant yields $h = g$, so $h$ is an idempotent homomorphism and the algorithm accepts.

**Running time:** With input size $N$, we have $|B| \le N$, $m \le N$, $r_i \le N$, $|R_i(\mathbf{B})| \le N$, $|U| < 2^N$, and $|R_i(\mathcal{U}(\mathbf{B}))| \le 2^{|B| r_i} \le 2^{N^2}$. Constructing all $R_i(\mathcal{U}(\mathbf{B}))$ takes time $O(m \cdot 2^{N^2} \cdot r_{\max} |B| N) = 2^{O(N^2)}$. Each call to $\mathrm{AC}$ removes at most $|U||B| \le N 2^N$ elements, and each pass scans at most $m \cdot 2^{N^2}$ tuples against $R_i(\mathbf{B})$ in time $O(N^2)$ per tuple, taking $2^{O(N^2)}$ time. Over $M |B| \le N 2^N$ calls, the total deterministic time is $2^{O(N^2)}$. $\square$

### Proof of Theorem 1
Given $\mathbf{A}$ of bit-length $N$, find a minimum-cardinality induced substructure $\mathbf{B}$ with $\mathbf{A} \to \mathbf{B}$ by testing all maps $\rho : A \to A$ (at most $|A|^{|A|} \le 2^{N \log_2 N}$ maps, each checked in $\mathrm{poly}(N)$ time) and taking one of minimum image size. Then run Lemma 1.2 on $\mathbf{B}$. By Lemma 1.1 and Lemma 1.2, this decides $\mathrm{TreeDuality}$ in deterministic time $2^{O(N^2)} \subseteq \mathsf{EXPTIME}$. $\square$

---

## 4. Theorem 2: $\mathsf{EXPTIME}$-Hardness for Purely Binary Rigid Cores

We reduce the complement of any language in $\mathsf{EXPTIME} = \mathsf{APSPACE}$ (Chandra, Kozen & Stockmeyer, *J. ACM* **28**(1):114–133, 1981, Theorem 3.4) to $\mathrm{TreeDuality}$ on a purely binary rigid-core relational structure.

### 4.1 Step 1: Alternating Reachability on $p$-Bit Configurations

We define a canonical succinct game-reachability problem parametrized by a prime $p \ge 3$.

**Definition (`AltReach` instance):** An instance $\mathcal{I} = (p, x_{\mathrm{start}}, x_{\mathrm{acc}}, \mathcal{E}, \mathcal{U})$ consists of:
- a prime integer $p \ge 3$ (given in unary);
- two distinct target bitstrings $x_{\mathrm{start}}, x_{\mathrm{acc}} \in \{0, 1\}^p$;
- a finite list $\mathcal{E}$ of **existential local rules**, where each rule $r = (I_r, \alpha_r, \beta_r)$ specifies a subset $I_r \subseteq \{0, \dots, p-1\}$ and partial assignments $\alpha_r, \beta_r : I_r \to \{0, 1\}$. A pair $(x, y) \in (\{0, 1\}^p)^2$ *matches* $r$ (written $x \xrightarrow{r} y$) if $x_j = \alpha_r(j)$ and $y_j = \beta_r(j)$ for all $j \in I_r$, and $x_j = y_j$ for all $j \notin I_r$;
- a finite list $\mathcal{U}$ of **universal local rules**, where each rule $r = (I_{r,1}, \alpha_{r,1}, \beta_{r,1};\; I_{r,2}, \alpha_{r,2}, \beta_{r,2})$ specifies two local rules (`left` and `right`), subject to the **unique-target-rule condition**:
  > Every $z \in \{0, 1\}^p$ matches the target side ($\beta_{r,1}$ or $\beta_{r,2}$) of **at most one** universal rule $r \in \mathcal{U}$, and if $z$ matches $r$ then $z_j = \beta_{r,1}(j)$ for all $j \in I_{r,1}$ and $z_j = \beta_{r,2}(j)$ for all $j \in I_{r,2}$ (so $z$ has a unique left child $x$ with $x \xrightarrow{r,1} z$ and a unique right child $y$ with $y \xrightarrow{r,2} z$).

Given $\mathcal{I}$, define the **winning set** $W(\mathcal{I}) \subseteq \{0, 1\}^p$ as the least subset of $\{0, 1\}^p$ satisfying:
1. *(Base)* $x_{\mathrm{acc}} \in W(\mathcal{I})$.
2. *(Existential closure)* If $r \in \mathcal{E}$, $x \xrightarrow{r} y$, and $x \in W(\mathcal{I})$, then $y \in W(\mathcal{I})$.
3. *(Universal closure)* If $r \in \mathcal{U}$, $x \xrightarrow{r,1} z$, $y \xrightarrow{r,2} z$, and both $x \in W(\mathcal{I})$ and $y \in W(\mathcal{I})$, then $z \in W(\mathcal{I})$.

Note the implication orientation: a forward computation step from parent $y$ to existential child $x$ corresponds to $x \xrightarrow{r} y$ ("if $x$ wins, then $y$ wins"); a universal branching step from parent $z$ to children $(x, y)$ corresponds to $(x \xrightarrow{r,1} z,\; y \xrightarrow{r,2} z)$ ("if both $x$ and $y$ win, then $z$ wins").

### Lemma 2.1 ($\mathsf{EXPTIME}$-Hardness of Non-Winning in `AltReach`)
For every language $L \in \mathsf{EXPTIME}$, there is a polynomial-time computable mapping $w \mapsto \mathcal{I}_w$ producing an `AltReach` instance $\mathcal{I}_w = (p, x_{\mathrm{start}}, x_{\mathrm{acc}}, \mathcal{E}, \mathcal{U})$ such that:
$$w \in L \;\Longleftrightarrow\; x_{\mathrm{start}} \notin W(\mathcal{I}_w).$$

**Proof.** Since $\mathsf{EXPTIME} = \mathsf{coEXPTIME} = \mathsf{APSPACE}$, there is a single-tape Alternating Turing Machine $M = (Q, \Gamma, \delta, q_{\mathrm{init}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ deciding the complement $\overline{L}$ in polynomial space $S_0(n)$. Without loss of generality (duplicating single universal transitions, splitting universal transitions of fanout $> 2$ via auxiliary universal states, and clamping head moves to the tape boundaries), $Q = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ where $q_{\mathrm{init}} \in Q_\exists$, $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ are halting states with no outgoing transitions, and every $(q, \gamma) \in Q_\forall \times \Gamma$ has **exact** branching degree $2$, say $\delta(q, \gamma) = \{(q_1, \gamma_1, d_1), (q_2, \gamma_2, d_2)\}$ (possibly equal).

Fix an input $w = w_1 \dots w_n \in \{0, 1\}^n$ (with $\{0, 1, \sqcup\} \subseteq \Gamma$). Let $c := \lceil \log_2 |\Gamma| \rceil \ge 1$ and fix an injection $\mathrm{enc} : \Gamma \hookrightarrow \{0, 1\}^c$. Choose:
- $S := 2^q$ as the least power of $2$ with $S \ge \max(S_0(n), n, 2)$, so head positions $t \in \{0, \dots, S - 1\}$ correspond bijectively to $\{0, 1\}^q$;
- four fresh existential cleanup states $q_{\mathrm{cl}, L}, q_{\mathrm{cl}, R}, q_{\mathrm{cl}, \mathrm{pad}}, q_{\mathrm{done}}$ (with $q_{\mathrm{done}}$ halting), setting $Q' := Q \sqcup \{q_{\mathrm{cl}, L}, q_{\mathrm{cl}, R}, q_{\mathrm{cl}, \mathrm{pad}}, q_{\mathrm{done}}\}$ and $r := \lceil \log_2 |Q'| \rceil$ (a constant depending only on $M$). Assign distinct codes $\mathrm{code} : Q' \hookrightarrow \{0, 1\}^r$ with $\mathrm{code}(q_{\mathrm{init}}) = 0^r$ and $\mathrm{code}(q_{\mathrm{done}}) = 1^r$.
- $m_0 := c S + q + r$, and let $p$ be the least prime with $p \ge \max(3, m_0)$. By Bertrand's postulate, $m_0 \le p \le 2 m_0$, and $p$ is found by trial division in $O(m_0^{3/2}) = \mathrm{poly}(n)$ deterministic time. Let $d := p - m_0 \ge 0$.

A bitstring $z \in \{0, 1\}^p$ encodes a quadruple $(\text{tape}, \text{head}, \text{state}, \text{pad}) \in (\{0, 1\}^c)^S \times \{0, 1\}^q \times \{0, 1\}^r \times \{0, 1\}^d$:
- Set $x_{\mathrm{start}} := (\mathrm{enc}(w_1) \dots \mathrm{enc}(w_n)\,\mathrm{enc}(\sqcup)^{S - n},\; 0^q,\; 0^r,\; 0^d)$ and $x_{\mathrm{acc}} := 1^p$ (which has state $\mathrm{code}(q_{\mathrm{done}}) = 1^r \neq 0^r$, so $x_{\mathrm{start}} \neq x_{\mathrm{acc}}$).

Define the polynomial-size rule sets $\mathcal{E}$ and $\mathcal{U}$ as follows (every rule inspects/updates only the listed coordinates and leaves all other coordinates identical):
1. **Existential machine transitions:** For each $q \in Q_\exists$, $t \in \{0, \dots, S-1\}$, $\gamma \in \Gamma$, and each $(q', \gamma', d_{\mathrm{mv}}) \in \delta(q, \gamma)$ leading to head position $t' = \min(S-1, \max(0, t + d_{\mathrm{mv}}))$, add to $\mathcal{E}$ the rule:
   $$(\text{cell } t = \mathrm{enc}(\gamma'),\;\text{head} = t',\;\text{state} = q') \;\longrightarrow\; (\text{cell } t = \mathrm{enc}(\gamma),\;\text{head} = t,\;\text{state} = q).$$
2. **Universal machine transitions:** For each $q \in Q_\forall$, $t \in \{0, \dots, S-1\}$, $\gamma \in \Gamma$, with $\delta(q, \gamma) = \{(q_1, \gamma_1, d_1), (q_2, \gamma_2, d_2)\}$ and $t_i = \min(S-1, \max(0, t + d_i))$ ($i = 1, 2$), add to $\mathcal{U}$ the rule whose left and right branches are:
   $$(\text{cell } t = \mathrm{enc}(\gamma_i),\;\text{head} = t_i,\;\text{state} = q_i) \;\longrightarrow_i\; (\text{cell } t = \mathrm{enc}(\gamma),\;\text{head} = t,\;\text{state} = q) \qquad (i = 1, 2).$$
   *Unique-target-rule check:* Every $z \in \{0, 1\}^p$ decodes to a unique state code $s \in \{0, 1\}^r$, head position $t \in \{0, \dots, S-1\}$, and $c$-bit block at cell $t$. Thus $z$ matches a target side in $\mathcal{U}$ iff $s = \mathrm{code}(q)$ for some $q \in Q_\forall$ and cell $t$ equals $\mathrm{enc}(\gamma)$ for some $\gamma \in \Gamma$, in which case $(q, t, \gamma)$ uniquely determines **exactly one** rule $r \in \mathcal{U}$, matching both $\beta_{r,1}$ and $\beta_{r,2}$!
3. **Deterministic cleanup phase (all existential rules in $\mathcal{E}$):**
   - *(Enter cleanup)* For every $t \in \{0, \dots, S-1\}$: $(\text{head} = t, \text{state} = q_{\mathrm{cl}, L}) \to (\text{head} = t, \text{state} = q_{\mathrm{acc}})$.
   - *(Sweep left to cell $0$)* For every $t \in \{1, \dots, S-1\}$: $(\text{head} = t - 1, \text{state} = q_{\mathrm{cl}, L}) \to (\text{head} = t, \text{state} = q_{\mathrm{cl}, L})$; and $(\text{head} = 0, \text{state} = q_{\mathrm{cl}, R}) \to (\text{head} = 0, \text{state} = q_{\mathrm{cl}, L})$.
   - *(Sweep right writing raw bit-block $1^c$)* For every $t \in \{0, \dots, S-2\}$ and every $\beta \in \{0, 1\}^c$: $(\text{cell } t = 1^c, \text{head} = t + 1, \text{state} = q_{\mathrm{cl}, R}) \to (\text{cell } t = \beta, \text{head} = t, \text{state} = q_{\mathrm{cl}, R})$; and for every $\beta \in \{0, 1\}^c$: $(\text{cell } (S-1) = 1^c, \text{head} = S - 1, \text{state} = q_{\mathrm{cl}, \mathrm{pad}}) \to (\text{cell } (S-1) = \beta, \text{head} = S - 1, \text{state} = q_{\mathrm{cl}, R})$.
   - *(Set padding bits to $1$)* For every padding coordinate $j \in \{m_0, \dots, p - 1\}$: $(\text{bit } j = 1, \text{state} = q_{\mathrm{cl}, \mathrm{pad}}) \to (\text{bit } j = 0, \text{state} = q_{\mathrm{cl}, \mathrm{pad}})$.
   - *(Enter halting done state)* $(\text{head} = S - 1, \text{state} = q_{\mathrm{done}}) \to (\text{head} = S - 1, \text{state} = q_{\mathrm{cl}, \mathrm{pad}})$.

The total number of rules is $O(|Q| \cdot S \cdot 2^c + d) = O(S) = \mathrm{poly}(n)$.

**Equivalence check:** Starting from $x_{\mathrm{acc}} = (1^{cS}, 1^q, \mathrm{code}(q_{\mathrm{done}}), 1^d) \in W(\mathcal{I}_w)$:
- No rule targets $q_{\mathrm{done}}$, so $x_{\mathrm{acc}}$ is the unique `q_done`-configuration in $W(\mathcal{I}_w)$.
- Backward induction through the `q_{cl, pad}` bit-flipping rules puts $(1^{cS}, 1^q, q_{\mathrm{cl}, \mathrm{pad}}, y) \in W(\mathcal{I}_w)$ for all $y \in \{0, 1\}^d$ (and no other `q_{cl, pad}` configurations).
- Backward induction through the `q_{cl, R}` sweep rules puts $(\text{any tape}, 0, q_{\mathrm{cl}, R}, y) \in W(\mathcal{I}_w)$ for all $y \in \{0, 1\}^d$.
- Backward induction through `q_{cl, L}` and `Enter cleanup` puts **every** configuration $(\text{tape}, \text{head}, q_{\mathrm{acc}}, y)$ into $W(\mathcal{I}_w)$.
- On the remaining states $Q \setminus \{q_{\mathrm{acc}}\}$ (none of which can enter cleanup except via $q_{\mathrm{acc}}$), the rules of $\mathcal{E}$ and $\mathcal{U}$ preserve all padding bits and valid tape encodings and coincide exactly with the alternating acceptance recursion of $M$! Hence a valid configuration $z$ of $M$ lies in $W(\mathcal{I}_w)$ if and only if $M$ accepts from $z$.

Therefore, $x_{\mathrm{start}} \in W(\mathcal{I}_w) \iff M \text{ accepts } w \iff w \in \overline{L}$, i.e., $w \in L \iff x_{\mathrm{start}} \notin W(\mathcal{I}_w)$. $\square$

---

### 4.2 Step 2: Construction of the Purely Binary Rigid Core $\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$

Given an `AltReach` instance $\mathcal{I} = (p, x_{\mathrm{start}}, x_{\mathrm{acc}}, \mathcal{E}, \mathcal{U})$, construct a finite purely binary relational structure $\mathbf{A} = \mathbf{A}_{\mathrm{bin}}(\mathcal{I})$ as follows.

**Universe:** $A := B \sqcup H$ of size $|A| = 2p + 4$, where:
- $B := \{a_0, b_0, a_1, b_1, \dots, a_{p-1}, b_{p-1}\}$ consists of $p$ *layers* $\{a_j, b_j\}$ ($j \in \mathbb{Z}_p$). Write $z_j(0) := a_j$, $z_j(1) := b_j$, and for each bitstring $x = (x_0, \dots, x_{p-1}) \in \{0, 1\}^p$ define the *configuration subset*
  $$X(x) := \{z_0(x_0), z_1(x_1), \dots, z_{p-1}(x_{p-1})\} \subseteq B.$$
  For any nonempty $Y \subseteq B$, define its *layer set* $\mathrm{layers}(Y) := \{j \in \mathbb{Z}_p : Y \cap \{a_j, b_j\} \neq \emptyset\}$.
- $H := \{00, 01, 10, 11\} = \{0, 1\}^2$, equipped with coordinatewise minimum (bitwise AND) $(u_1 u_2) \wedge (v_1 v_2) := (u_1 \wedge v_1)(u_2 \wedge v_2)$, and value map $\mathrm{val}(u_1 u_2) := u_1 \wedge u_2 \in \{0, 1\}$ (so $\mathrm{val}(11) = 1$ and $\mathrm{val}(u) = 0$ for $u \in \{00, 01, 10\}$).

**Binary Relations:** Every relation $R(\mathbf{A}) \subseteq A^2$ is a **disjoint union** $R_B \sqcup R_H \subseteq B^2 \cup H^2$ (having **zero** edges between $B$ and $H$):
1. **$R_{\mathrm{cyc}}$ (Cycle-forcing relation):**
   $$R_{\mathrm{cyc}} := \Bigl(\bigcup_{j \in \mathbb{Z}_p} \{a_j, b_j\} \times \{a_{j+1 \bmod p}, b_{j+1 \bmod p}\}\Bigr) \;\sqcup\; (H \times H).$$
2. **$R_{\mathrm{start}}$ (Start-configuration relation):**
   $$R_{\mathrm{start}} := \{(z_j((x_{\mathrm{start}})_j),\; z_{j+1 \bmod p}((x_{\mathrm{start}})_{j+1 \bmod p})) : j \in \mathbb{Z}_p\} \;\sqcup\; \{(u, u) : u \in \{00, 01, 10\}\}.$$
3. **$R_{\mathrm{acc}}$ (Accepting-configuration relation):**
   $$R_{\mathrm{acc}} := \{(z_j((x_{\mathrm{acc}})_j),\; z_{j+1 \bmod p}((x_{\mathrm{acc}})_{j+1 \bmod p})) : j \in \mathbb{Z}_p\} \;\sqcup\; \{(11, 11)\}.$$
4. **Existential rule relations $E_r$ ($r = (I_r, \alpha_r, \beta_r) \in \mathcal{E}$):**
   $$E_r := F_B(I_r, \alpha_r, \beta_r) \;\sqcup\; H_{\mathrm{exist}},$$
   where for any local rule $(I, \alpha, \beta)$ we define the layer-preserving partial bijection on $B$:
   $$F_B(I, \alpha, \beta) := \{(z_j(\alpha(j)),\, z_j(\beta(j))) : j \in I\} \;\cup\; \{(a_j, a_j),\, (b_j, b_j) : j \in \mathbb{Z}_p \setminus I\},$$
   and on $H$:
   $$H_{\mathrm{exist}} := \{(u, v) \in H^2 : \mathrm{val}(u) \le \mathrm{val}(v)\}.$$
5. **Universal rule relation pairs $(L_r, R_r)$ ($r = (I_{r,1}, \alpha_{r,1}, \beta_{r,1};\; I_{r,2}, \alpha_{r,2}, \beta_{r,2}) \in \mathcal{U}$):**
   $$L_r := F_B(I_{r,1}, \alpha_{r,1}, \beta_{r,1}) \;\sqcup\; H_{\mathrm{left}}, \qquad R_r := F_B(I_{r,2}, \alpha_{r,2}, \beta_{r,2}) \;\sqcup\; H_{\mathrm{right}},$$
   where:
   $$H_{\mathrm{left}} := \{(u, w) \in H^2 : \mathrm{val}(u) \le w_1\}, \qquad H_{\mathrm{right}} := \{(v, w) \in H^2 : \mathrm{val}(v) \le w_2\}.$$
6. **Singleton pinning relations $D_u$ ($u \in A$):**
   $$D_u := \{(u, u)\} \qquad \text{for every } u \in A.$$

Note that the number of binary relations is $n := 3 + |\mathcal{E}| + 2|\mathcal{U}| + (2p + 4) = \mathrm{poly}(p, |\mathcal{E}|, |\mathcal{U}|)$, every relation $R_i$ satisfies $\emptyset \neq R_i \subsetneq A \times A$ (since no relation contains any pair from $B \times H$), and $\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$ is constructed in polynomial time.

---

### 4.3 Correctness of $\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$

#### Lemma 2.2 (Rigidity)
$\mathbf{A} = \mathbf{A}_{\mathrm{bin}}(\mathcal{I})$ is a rigid core.

**Proof.** For any endomorphism $\varphi : \mathbf{A} \to \mathbf{A}$ and any $u \in A$, $(u, u) \in D_u$ implies $(\varphi(u), \varphi(u)) \in D_u = \{(u, u)\}$, so $\varphi(u) = u$. $\square$

#### Lemma 2.3 (Soundness)
If there exists a homomorphism $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$, then $x_{\mathrm{start}} \notin W(\mathcal{I})$.

**Proof.** Let $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ be any homomorphism.
1. *Full configuration subsets map into $H$:* For every $x \in \{0, 1\}^p$ and every $j \in \mathbb{Z}_p$, $(z_j(x_j), z_{j+1 \bmod p}(x_{j+1 \bmod p})) \in R_{\mathrm{cyc}}$; hence every element of $X(x)$ has both an out-neighbor and an in-neighbor in $X(x)$ under $R_{\mathrm{cyc}}$, i.e., $(X(x), X(x)) \in R_{\mathrm{cyc}}(\mathcal{U}(\mathbf{A}))$. Therefore $(h(X(x)), h(X(x))) \in R_{\mathrm{cyc}}$. Because $p \ge 3$ (even $p \ge 2$ suffices), $R_{\mathrm{cyc}}$ has **no self-loops on $B$**; hence $h(X(x)) \in H$ for all $x \in \{0, 1\}^p$.
2. *Base case ($x_{\mathrm{acc}}$):* By the same cycle check on $R_{\mathrm{acc}}$, $(X(x_{\mathrm{acc}}), X(x_{\mathrm{acc}})) \in R_{\mathrm{acc}}(\mathcal{U}(\mathbf{A}))$, so $(h(X(x_{\mathrm{acc}})), h(X(x_{\mathrm{acc}}))) \in R_{\mathrm{acc}}$. Since $R_{\mathrm{acc}}$ has the unique self-loop $(11, 11)$, $h(X(x_{\mathrm{acc}})) = 11$, so $\mathrm{val}(h(X(x_{\mathrm{acc}}))) = 1$.
3. *Inductive step along $W(\mathcal{I})$:* We show $\mathrm{val}(h(X(z))) = 1$ for every $z \in W(\mathcal{I})$:
   - If $r \in \mathcal{E}$ and $x \xrightarrow{r} y$, then for every $j \in \mathbb{Z}_p$, $(z_j(x_j), z_j(y_j)) \in E_r$, so $(X(x), X(y)) \in E_r(\mathcal{U}(\mathbf{A}))$. Since $h(X(x)), h(X(y)) \in H$, $(h(X(x)), h(X(y))) \in H_{\mathrm{exist}}$, giving $\mathrm{val}(h(X(x))) \le \mathrm{val}(h(X(y)))$. Thus $\mathrm{val}(h(X(x))) = 1 \implies \mathrm{val}(h(X(y))) = 1$.
   - If $r \in \mathcal{U}$, $x \xrightarrow{r,1} z$, and $y \xrightarrow{r,2} z$, then $(X(x), X(z)) \in L_r(\mathcal{U}(\mathbf{A}))$ and $(X(y), X(z)) \in R_r(\mathcal{U}(\mathbf{A}))$. Letting $w := h(X(z)) = w_1 w_2 \in H$, we obtain $(h(X(x)), w) \in H_{\mathrm{left}}$ and $(h(X(y)), w) \in H_{\mathrm{right}}$, so $\mathrm{val}(h(X(x))) \le w_1$ and $\mathrm{val}(h(X(y))) \le w_2$. Thus $\mathrm{val}(h(X(x))) = \mathrm{val}(h(X(y))) = 1 \implies w_1 = w_2 = 1 \implies \mathrm{val}(w) = 1$.
4. *Start configuration:* $(X(x_{\mathrm{start}}), X(x_{\mathrm{start}})) \in R_{\mathrm{start}}(\mathcal{U}(\mathbf{A}))$, so $(h(X(x_{\mathrm{start}})), h(X(x_{\mathrm{start}}))) \in R_{\mathrm{start}}$. Every self-loop of $R_{\mathrm{start}}$ lies in $\{00, 01, 10\}$, so $\mathrm{val}(h(X(x_{\mathrm{start}}))) = 0$. Therefore $x_{\mathrm{start}} \notin W(\mathcal{I})$. $\square$

#### Lemma 2.4 (Shift-Equivariant Selector for Prime $p$)
Let $p \ge 2$ be prime, and let $\mathcal{L}_p := \{L \subseteq \mathbb{Z}_p : 1 \le |L| \le p - 1\}$. There exists a map $j^* : \mathcal{L}_p \to \mathbb{Z}_p$ such that for every $L \in \mathcal{L}_p$:
$$j^*(L) \in L \qquad \text{and} \qquad j^*(L + 1) \equiv j^*(L) + 1 \pmod{p},$$
where $L + s := \{x + s \bmod p : x \in L\}$.

**Proof.** The cyclic group $(\mathbb{Z}_p, +)$ acts on $\mathcal{L}_p$ by $L \mapsto L + s$. For any $L \in \mathcal{L}_p$, its stabilizer $G_L := \{s \in \mathbb{Z}_p : L + s = L\}$ is a subgroup of $\mathbb{Z}_p$. Since $p$ is prime, $G_L = \{0\}$ or $G_L = \mathbb{Z}_p$. If $G_L = \mathbb{Z}_p$, then picking any $x_0 \in L$ yields $x_0 + s \in L$ for all $s \in \mathbb{Z}_p$, forcing $L = \mathbb{Z}_p$, impossible since $|L| \le p - 1$. Thus $G_L = \{0\}$, so every orbit $\mathcal{O} \subseteq \mathcal{L}_p$ has size $p$. In each orbit $\mathcal{O}$, fix a canonical representative $L_{\min}(\mathcal{O}) \in \mathcal{O}$ (say, lexicographically smallest as a subset of $\{0, \dots, p-1\}$) and set $r(\mathcal{O}) := \min L_{\min}(\mathcal{O}) \in L_{\min}(\mathcal{O})$. Every $L \in \mathcal{O}$ equals $L_{\min}(\mathcal{O}) + s$ for a **unique** $s \in \mathbb{Z}_p$; setting $j^*(L) := (r(\mathcal{O}) + s) \bmod p$ yields $j^*(L) \in L_{\min}(\mathcal{O}) + s = L$ and $j^*(L + 1) = (r(\mathcal{O}) + s + 1) \bmod p \equiv j^*(L) + 1 \pmod{p}$. $\square$

#### Lemma 2.5 (Completeness)
If $x_{\mathrm{start}} \notin W(\mathcal{I})$, then there exists an idempotent homomorphism $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$.

**Proof.** Assume $x_{\mathrm{start}} \notin W := W(\mathcal{I})$, and fix a shift-equivariant selector $j^* : \mathcal{L}_p \to \mathbb{Z}_p$ from Lemma 2.4. Partition $U(\mathbf{A}) = \mathcal{P}(A) \setminus \{\emptyset\}$ into five disjoint classes and define $h : U(\mathbf{A}) \to A$ as follows (ordering $a_j < b_j$ within each layer):
1. **Pure-$H$ ($Y \subseteq H$):** $h(Y) := \bigwedge_{u \in Y} u \in H$ (coordinatewise minimum).
2. **Mixed ($Y \cap B \neq \emptyset$ and $Y \cap H \neq \emptyset$):** $h(Y) := \bigwedge_{u \in Y \cap H} u \in H$.
3. **Pure-$B$, incomplete ($Y \subseteq B$ and $1 \le |\mathrm{layers}(Y)| \le p - 1$):** Letting $j := j^*(\mathrm{layers}(Y)) \in \mathrm{layers}(Y)$, set
   $$h(Y) := \min\bigl(Y \cap \{a_j, b_j\}\bigr) \in \{a_j, b_j\} \subseteq B.$$
4. **Pure-$B$, single-choice ($Y = X(z)$ for some $z \in \{0, 1\}^p$):**
   - If $z \in W$, set $h(X(z)) := 11$.
   - If $z \notin W$: if $z$ matches no universal rule in $\mathcal{U}$, set $h(X(z)) := 00$; otherwise, by the unique-target-rule condition, $z$ matches a unique universal rule $r \in \mathcal{U}$ with unique left child $x$ ($x \xrightarrow{r,1} z$) and unique right child $y$ ($y \xrightarrow{r,2} z$). Set
     $$h(X(z)) := b_1 b_2 \in H, \qquad \text{where } b_1 := \mathbf{1}[x \in W],\; b_2 := \mathbf{1}[y \in W].$$
     Because $z \notin W$, we cannot have both $x \in W$ and $y \in W$ (otherwise universal closure would put $z \in W$); hence $h(X(z)) \in \{00, 01, 10\}$ and $\mathrm{val}(h(X(z))) = 0$.
5. **Pure-$B$, over-full ($Y \subseteq B$, $|\mathrm{layers}(Y)| = p$, and $|Y| > p$):** Set $h(Y) := 00 \in H$.

*Idempotency:* For $u \in H$, $h(\{u\}) = \bigwedge\{u\} = u$. For $u \in \{a_j, b_j\} \subseteq B$, $\mathrm{layers}(\{u\}) = \{j\}$ has size $1 \le p - 1$, so $j^*(\{j\}) = j$ and $h(\{u\}) = \min\{u\} = u$.

*Preservation of every relation:* First note that because every relation $R$ of $\mathbf{A}$ is a disjoint union $R_B \sqcup R_H$ (no cross edges between $B$ and $H$), for any $(Y, Y') \in R(\mathcal{U}(\mathbf{A}))$:
- $Y \cap H \neq \emptyset \iff Y' \cap H \neq \emptyset$, and when both are nonempty, $(Y \cap H, Y' \cap H) \in R_H(\mathcal{U}(\mathbf{A}))$.
- Every $R_H$ occurring in $\mathbf{A}$ — namely $H \times H$, $\{(u, u) : u \in \{00, 01, 10\}\}$, $\{(11, 11)\}$, $H_{\mathrm{exist}}$, $H_{\mathrm{left}}$, $H_{\mathrm{right}}$, and $\{(u, u)\}$ — is closed under coordinatewise $\wedge$:
  - For $H_{\mathrm{exist}}$: if $\mathrm{val}(u) \le \mathrm{val}(v)$ and $\mathrm{val}(u') \le \mathrm{val}(v')$, then $\mathrm{val}(u \wedge u') = \mathrm{val}(u) \wedge \mathrm{val}(u') \le \mathrm{val}(v) \wedge \mathrm{val}(v') = \mathrm{val}(v \wedge v')$.
  - For $H_{\mathrm{left}}$: if $\mathrm{val}(u) \le w_1$ and $\mathrm{val}(u') \le w'_1$, then $\mathrm{val}(u \wedge u') = \mathrm{val}(u) \wedge \mathrm{val}(u') \le w_1 \wedge w'_1 = (w \wedge w')_1$; symmetrically for $H_{\mathrm{right}}$.
  - For diagonal relations and $H \times H$, closure under $\wedge$ is immediate (since $\{00, 01, 10\}$ is closed under $\wedge$).
- Therefore, for **every** relation $R$ of $\mathbf{A}$ and every pair $(Y, Y') \in R(\mathcal{U}(\mathbf{A}))$ of Pure-$H$ or Mixed subsets, $(Y \cap H, Y' \cap H) \in R_H(\mathcal{U}(\mathbf{A}))$ implies that for every $u \in Y \cap H$ there is $v_u \in Y' \cap H$ with $(u, v_u) \in R_H$ and for every $v \in Y' \cap H$ there is $u_v \in Y \cap H$ with $(u_v, v) \in R_H$; taking the coordinatewise $\wedge$ over all these witness pairs in $R_H$ gives $(\bigwedge (Y \cap H), \bigwedge (Y' \cap H)) = (h(Y), h(Y')) \in R_H \subseteq R$.

It remains only to check **Pure-$B$ pairs** $(Y, Y') \in R(\mathcal{U}(\mathbf{A}))$ ($Y, Y' \subseteq B$) for each relation type:

- **$D_u$ ($u \in A$):** $(Y, Y') \in D_u(\mathcal{U}(\mathbf{A})) \iff Y = Y' = \{u\}$. By idempotency, $(h(\{u\}), h(\{u\})) = (u, u) \in D_u$.

- **$R_{\mathrm{cyc}}$:** Since $R_{\mathrm{cyc}, B}$ connects every vertex of layer $j$ to every vertex of layer $j + 1 \bmod p$, we have $(Y, Y') \in R_{\mathrm{cyc}}(\mathcal{U}(\mathbf{A})) \iff \mathrm{layers}(Y') = \mathrm{layers}(Y) + 1 \pmod p$. In particular $|\mathrm{layers}(Y)| = |\mathrm{layers}(Y')|$.
  - If $|\mathrm{layers}(Y)| = |\mathrm{layers}(Y')| = p$ (both subsets are full, i.e., single-choice or over-full), then $h(Y), h(Y') \in H$, and $H \times H \subseteq R_{\mathrm{cyc}}$.
  - If $1 \le |\mathrm{layers}(Y)| = |\mathrm{layers}(Y')| \le p - 1$ (both incomplete), then by Lemma 2.4, $j^*(\mathrm{layers}(Y')) \equiv j^*(\mathrm{layers}(Y)) + 1 \pmod p$. Writing $j := j^*(\mathrm{layers}(Y))$, we have $h(Y) \in \{a_j, b_j\}$ and $h(Y') \in \{a_{j+1 \bmod p}, b_{j+1 \bmod p}\}$, so $(h(Y), h(Y')) \in R_{\mathrm{cyc}, B} \subseteq R_{\mathrm{cyc}}$.

- **$R_{\mathrm{start}}$ (and $R_{\mathrm{acc}}$):** Since $R_{\mathrm{start}, B}$ is a single directed $p$-cycle on $X(x_{\mathrm{start}})$, $(Y, Y') \in R_{\mathrm{start}}(\mathcal{U}(\mathbf{A}))$ forces $Y, Y' \subseteq X(x_{\mathrm{start}})$ (so neither is over-full, and each occupied layer contains a unique element) with $\mathrm{layers}(Y') = \mathrm{layers}(Y) + 1 \pmod p$.
  - If $|\mathrm{layers}(Y)| = p$, then $Y = Y' = X(x_{\mathrm{start}})$. Since $x_{\mathrm{start}} \notin W$, $h(X(x_{\mathrm{start}})) \in \{00, 01, 10\}$, so $(h(Y), h(Y')) \in R_{\mathrm{start}, H} \subseteq R_{\mathrm{start}}$.
  - If $1 \le |\mathrm{layers}(Y)| \le p - 1$, letting $j := j^*(\mathrm{layers}(Y))$, Lemma 2.4 gives $j^*(\mathrm{layers}(Y')) = j + 1 \bmod p$, so $h(Y) = z_j((x_{\mathrm{start}})_j)$ and $h(Y') = z_{j+1 \bmod p}((x_{\mathrm{start}})_{j+1 \bmod p})$, hence $(h(Y), h(Y')) \in R_{\mathrm{start}, B} \subseteq R_{\mathrm{start}}$.
  - The verification for $R_{\mathrm{acc}}$ is identical, using $x_{\mathrm{acc}} \in W \implies h(X(x_{\mathrm{acc}})) = 11$ and $(11, 11) \in R_{\mathrm{acc}, H}$.

- **Rule relations $F \in \{E_r, L_r, R_r\}$:** Write $F = F_B(I, \alpha, \beta) \sqcup F_H$. Because $F_B(I, \alpha, \beta)$ is a layer-preserving partial bijection on $B$, $(Y, Y') \in F(\mathcal{U}(\mathbf{A}))$ forces $Y \subseteq \mathrm{dom}(F_B)$ and $Y' = F_B(Y)$. Hence $\mathrm{layers}(Y') = \mathrm{layers}(Y)$ and $|Y'| = |Y|$, so $Y$ and $Y'$ fall into the exact same Pure-$B$ subclass:
  - *Incomplete ($1 \le |\mathrm{layers}(Y)| \le p - 1$):* Let $j := j^*(\mathrm{layers}(Y)) = j^*(\mathrm{layers}(Y'))$. If $j \in I$, then $F_B$ has the single edge $(z_j(\alpha(j)), z_j(\beta(j)))$ in layer $j$, so $Y \cap \{a_j, b_j\} = \{z_j(\alpha(j))\}$ and $Y' \cap \{a_j, b_j\} = \{z_j(\beta(j))\}$, giving $(h(Y), h(Y')) = (z_j(\alpha(j)), z_j(\beta(j))) \in F_B$. If $j \notin I$, then $F_B$ is the identity on $\{a_j, b_j\}$, so $Y' \cap \{a_j, b_j\} = Y \cap \{a_j, b_j\}$, giving $h(Y) = h(Y')$ and $(h(Y), h(Y')) \in F_B$.
  - *Over-full ($|\mathrm{layers}(Y)| = p$ and $|Y| > p$):* Then $h(Y) = h(Y') = 00$, and $(00, 00) \in F_H$ for all three of $H_{\mathrm{exist}}, H_{\mathrm{left}}, H_{\mathrm{right}}$.
  - *Single-choice ($Y = X(u)$ and $Y' = X(v)$):*
    - For $F = E_r$: $u \xrightarrow{r} v$. If $u \notin W$, then $\mathrm{val}(h(X(u))) = 0 \le \mathrm{val}(h(X(v)))$. If $u \in W$, then $v \in W$ by existential closure, so $h(X(u)) = h(X(v)) = 11$ and $\mathrm{val}(11) = 1 \le 1 = \mathrm{val}(11)$. In both cases $(h(X(u)), h(X(v))) \in H_{\mathrm{exist}}$.
    - For $F = L_r$: $u \xrightarrow{r,1} v$. If $u \notin W$, then $\mathrm{val}(h(X(u))) = 0 \le (h(X(v)))_1$. If $u \in W$, then either $v \in W$ (so $h(X(v)) = 11$ has first bit $1$) or $v \notin W$ (in which case $r$ is the unique universal rule matched by $v$ and $u$ is its unique left child, so by Class 4 definition $(h(X(v)))_1 = \mathbf{1}[u \in W] = 1$). In both cases $(h(X(u)), h(X(v))) \in H_{\mathrm{left}}$.
    - For $F = R_r$: $u \xrightarrow{r,2} v$. Symmetrically, if $u \in W$ then $(h(X(v)))_2 = 1$, so $(h(X(u)), h(X(v))) \in H_{\mathrm{right}}$.

Hence $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ is an idempotent homomorphism. $\square$

### Proof of Theorem 2
Combine Lemma 2.1, Lemma 2.2, Lemma 2.3, Lemma 2.5, and Theorem 1. Because $\mathbf{A}_{\mathrm{bin}}(\mathcal{I}_w)$ is a rigid core, it admits a set polymorphism if and only if it admits an idempotent set polymorphism, establishing $\mathsf{EXPTIME}$-completeness for both general and idempotent/core binary structures. $\square$

---

## 5. Theorem 3: Fixed Signature and Balanced Rigid-Core Directed Graphs

We now compress the $n = \mathrm{poly}(m)$ binary relations of $\mathbf{A}_{\mathrm{bin}}$ in two completely self-contained polynomial-time steps: first to a rigid core $\mathbf{B}$ over the fixed signature $\sigma_2 = \{E^{(2)}, R^{(3)}\}$, and second to a single rigid-core balanced directed graph $\mathcal{D}(\mathbf{B})$ of height $7$ (and $\mathcal{D}(\mathcal{D}(\mathbf{B}))$ of height $4$).

### 5.1 Step 1: Balanced Height-Minimum Retraction & Zigzag Path Lemma

#### Lemma 3.1 (Balanced Height-Minimum Retraction)
Let $G = (V, E)$ be any balanced directed graph with height function $\mathrm{ht} : V \to \mathbb{Z}_{\ge 0}$. Let $\mathcal{U}_0(G)$ be the substructure of $\mathcal{U}(G)$ induced on **height-homogeneous** (span-$0$) nonempty subsets $X \subseteq V$ (those on which $\mathrm{ht}$ is constant). Then the map $\rho : U(G) \to U_0(G)$ defined by
$$\rho(X) := \bigl\{x \in X : \mathrm{ht}(x) = \min_{u \in X} \mathrm{ht}(u)\bigr\}$$
is a retraction $\mathcal{U}(G) \to \mathcal{U}_0(G)$ (fixing every singleton $\{v\}$). Consequently, $G$ admits a homomorphism (resp. idempotent homomorphism) $\mathcal{U}(G) \to G$ if and only if $\mathcal{U}_0(G) \to G$ (resp. idempotently).

**Proof.** Clearly $\rho(X) \in U_0(G)$ and $\rho(X) = X$ whenever $X \in U_0(G)$. Suppose $(X, Y) \in E(\mathcal{U}(G))$, and set $h_X := \min_{x \in X} \mathrm{ht}(x)$ and $h_Y := \min_{y \in Y} \mathrm{ht}(y)$. Since every edge $(u, v) \in E$ has $\mathrm{ht}(v) = \mathrm{ht}(u) + 1$:
- For every $y \in Y$, there exists $x \in X$ with $(x, y) \in E$, so $\mathrm{ht}(y) = \mathrm{ht}(x) + 1 \ge h_X + 1$; hence $h_Y \ge h_X + 1$.
- For every $x \in \rho(X)$ (so $\mathrm{ht}(x) = h_X$), there exists $y \in Y$ with $(x, y) \in E$, so $\mathrm{ht}(y) = h_X + 1$; hence $h_Y = h_X + 1$ and $y \in \rho(Y)$.
- Conversely, for every $y \in \rho(Y)$ (so $\mathrm{ht}(y) = h_X + 1$), there exists $x \in X$ with $(x, y) \in E$, so $\mathrm{ht}(x) = h_X$, i.e., $x \in \rho(X)$.

Thus $(\rho(X), \rho(Y)) \in E(\mathcal{U}_0(G))$. Composing any (idempotent) homomorphism $f_0 : \mathcal{U}_0(G) \to G$ with $\rho$ yields an (idempotent) homomorphism $f_0 \circ \rho : \mathcal{U}(G) \to G$. $\square$

#### Definition (Zigzag Paths $\mathbb{Q}_{\mathcal{I}}$)
Following Bulín, Delić, Jackson, and Niven (*LMCS* **11**(4):19, 2015, Section 2), for an integer $k \ge 1$ and a subset $\mathcal{I} \subseteq \{1, \dots, k\}$, let $\mathbb{Q}_{\mathcal{I}}$ be the balanced oriented path of height $k + 2$ from start vertex $\iota$ (height $0$) to end vertex $\tau$ (height $k + 2$) built from:
- a leading single edge $\iota \to a_1$ (height $0 \to 1$);
- for each block $l = 1, \dots, k$ between junction $a_l$ (height $l$) and junction $a_{l+1}$ (height $l + 1$):
  - if $l \in \mathcal{I}$, a single edge $a_l \to a_{l+1}$;
  - if $l \notin \mathcal{I}$, a 3-edge *zigzag* $a_l \to p_l \leftarrow q_l \to a_{l+1}$ (with $\mathrm{ht}(p_l) = l + 1$ and $\mathrm{ht}(q_l) = l$);
- a trailing single edge $a_{k+1} \to \tau$ (height $k + 1 \to k + 2$).

#### Lemma 3.2 (Uniqueness of Zigzag Path Homomorphisms)
For any $k \ge 1$ and any $\mathcal{I}, \mathcal{J} \subseteq \{1, \dots, k\}$, there exists a homomorphism $\psi : \mathbb{Q}_{\mathcal{I}} \to \mathbb{Q}_{\mathcal{J}}$ if and only if $\mathcal{I} \subseteq \mathcal{J}$. Whenever $\mathcal{I} \subseteq \mathcal{J}$, $\psi$ is unique and satisfies $\psi(\iota) = \iota$, $\psi(\tau) = \tau$, and $\psi(a_{\mathcal{I}, h}) = a_{\mathcal{J}, h}$ for all $h \in \{1, \dots, k + 1\}$.

**Proof.** ($\Leftarrow$) If $\mathcal{I} \subseteq \mathcal{J}$, map $\iota \mapsto \iota$, $\tau \mapsto \tau$, $a_{\mathcal{I}, h} \mapsto a_{\mathcal{J}, h}$, and for each $l \notin \mathcal{I}$: map $p_{\mathcal{I}, l} \mapsto p_{\mathcal{J}, l}$, $q_{\mathcal{I}, l} \mapsto q_{\mathcal{J}, l}$ if $l \notin \mathcal{J}$, and $p_{\mathcal{I}, l} \mapsto a_{\mathcal{J}, l+1}$, $q_{\mathcal{I}, l} \mapsto a_{\mathcal{J}, l}$ if $l \in \mathcal{J}$ (collapsing the zigzag onto the single edge $a_{\mathcal{J}, l} \to a_{\mathcal{J}, l+1}$).

($\Rightarrow$) Let $\psi : \mathbb{Q}_{\mathcal{I}} \to \mathbb{Q}_{\mathcal{J}}$ be any homomorphism. Because $\mathbb{Q}_{\mathcal{I}}$ and $\mathbb{Q}_{\mathcal{J}}$ are both connected balanced digraphs of height $k + 2$, $\psi$ must preserve heights exactly ($\mathrm{ht}(\psi(v)) = \mathrm{ht}(v)$ for all $v$). Thus $\psi(\iota) = \iota$ (unique height-$0$ vertex) and $\psi(\tau) = \tau$ (unique height-$(k+2)$ vertex). For every $h \in \{1, \dots, k+1\}$, observe that at height $h$ in any $\mathbb{Q}_{\mathcal{K}}$:
- $p_{\mathcal{K}, h-1}$ (if present) has **out-degree $0$**,
- $q_{\mathcal{K}, h}$ (if present) has **in-degree $0$**,
- $a_{\mathcal{K}, h}$ has **both positive in-degree and positive out-degree**.

Hence $a_{\mathcal{J}, h}$ is the unique vertex at height $h$ in $\mathbb{Q}_{\mathcal{J}}$ having both positive in-degree and positive out-degree. Since homomorphisms preserve positive in-degree and out-degree, $\psi(a_{\mathcal{I}, h}) = a_{\mathcal{J}, h}$ is forced for every $h \in \{1, \dots, k + 1\}$. Therefore, for every $l \in \mathcal{I}$, the edge $(a_{\mathcal{I}, l}, a_{\mathcal{I}, l+1})$ maps to $(a_{\mathcal{J}, l}, a_{\mathcal{J}, l+1}) \in E(\mathbb{Q}_{\mathcal{J}})$, which holds iff $l \in \mathcal{J}$, proving $\mathcal{I} \subseteq \mathcal{J}$. Finally, for every $l \notin \mathcal{I}$, $p_{\mathcal{I}, l}$ is mapped to the unique out-neighbor of $a_{\mathcal{J}, l}$ and $q_{\mathcal{I}, l}$ is mapped to the unique in-neighbor of $a_{\mathcal{J}, l+1}$, proving uniqueness. $\square$

---

### 5.2 Step 2: Compression to Fixed Signature $\sigma_2 = \{E^{(2)}, R^{(3)}\}$

Let $\mathbf{A} = \langle A; R_1, \dots, R_n \rangle$ be any finite purely binary rigid-core structure (with $n \ge 1$ and $\emptyset \neq R_i \subsetneq A \times A$ for every $i \in \{1, \dots, n\}$; e.g., $\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$ from Section 4).

Define the balanced **fan digraph** $D_n = (V(D_n), E_D)$ of height $n + 2$ by taking $n + 1$ copies of the zigzag paths $\mathbb{Q}_{\emptyset}, \mathbb{Q}_{\{1\}}, \dots, \mathbb{Q}_{\{n\}}$ (with $k = n$ blocks) and amalgamating all $n + 1$ start vertices $\iota$ into a single root vertex $s$ (height $0$), keeping all vertices at heights $1, \dots, n + 2$ pairwise disjoint across the $n + 1$ branches $i \in \{0, 1, \dots, n\}$ (writing $\mathcal{I}_0 := \emptyset$, $\mathcal{I}_i := \{i\}$ for $1 \le i \le n$, and $c_0, c_1, \dots, c_n$ for the $n + 1$ distinct end vertices at height $n + 2$). Note $|V(D_n)| = 1 + (n + 1)(3n + 2) - 2n = O(n^2)$ and $|E_D| = (n + 1)(3n + 2) - 2n = O(n^2)$.

Now define the $\sigma_2$-structure $\mathbf{B}(\mathbf{A}) := \langle V(D_n) \sqcup A;\; E_D,\; R_{\mathrm{tri}} \rangle$, where $E_D \subseteq V(D_n)^2$ is the edge relation of $D_n$ and the single ternary relation is
$$R_{\mathrm{tri}} := \bigl(\{c_0\} \times A \times A\bigr) \;\cup\; \bigcup_{i=1}^n \bigl(\{c_i\} \times R_i\bigr) \;\subseteq\; V(D_n) \times A \times A.$$

#### Lemma 3.3 (Set Polymorphism of the Fan Digraph $D_n$)
For every $n \ge 1$, $D_n$ admits an idempotent homomorphism $f_D : \mathcal{U}(D_n) \to D_n$ such that $f_D(X) = c_0$ for every subset $X \subseteq \{c_0, c_1, \dots, c_n\}$ of cardinality $|X| \ge 2$.

**Proof.** By Lemma 3.1, it suffices to define an idempotent homomorphism $f_0 : \mathcal{U}_0(D_n) \to D_n$ on height-homogeneous subsets $X \in U_0(D_n)$ with $f_0(X) = c_0$ for all $X \subseteq \{c_0, \dots, c_n\}$ with $|X| \ge 2$.

Classify every vertex at height $h \in \{1, \dots, n + 1\}$ in branch $i \in \{0, \dots, n\}$ by its type: `A` (junction $a_{i, h}$), `P` (zigzag upper-left $p_{i, h-1}$, out-degree $0$), or `Q` (zigzag lower-right $q_{i, h}$, in-degree $0$). Note that branch $0$ ($\mathbb{Q}_{\emptyset}$) contains $p_{0, h-1}$ for every $2 \le h \le n + 1$ and $q_{0, h}$ for every $1 \le h \le n$. Given $X \in U_0(D_n)$ at height $h$:
- If $|X| = 1$, say $X = \{v\}$, set $f_0(X) := v$.
- If $h = n + 2$ and $|X| \ge 2$, set $f_0(X) := c_0$.
- If $1 \le h \le n + 1$ and $|X| \ge 2$, let $b(X) := i$ if all vertices of $X$ lie in a single branch $i$, and $b(X) := 0$ if $X$ meets at least two distinct branches. Set:
  $$f_0(X) := \begin{cases} a_{b(X), h} & \text{if } X \text{ contains both a \texttt{P}-vertex and a \texttt{Q}-vertex}, \\ p_{b(X), h-1} & \text{if } X \text{ contains a \texttt{P}-vertex and no \texttt{Q}-vertex}, \\ q_{b(X), h} & \text{if } X \text{ contains a \texttt{Q}-vertex and no \texttt{P}-vertex}, \\ a_{b(X), h} & \text{if all vertices of } X \text{ are \texttt{A}-vertices}. \end{cases}$$
  *(Well-definedness:* If $X$ contains a `P`-vertex, then $h \ge 2$; if $b(X) = i \ge 1$, then that `P`-vertex belongs to branch $i$, so $p_{i, h-1}$ exists; if $b(X) = 0$, $p_{0, h-1}$ always exists for $h \ge 2$. Symmetrically for `Q`-vertices at $h \le n$.)

Clearly $f_0$ is idempotent and sends every $X \subseteq \{c_0, \dots, c_n\}$ with $|X| \ge 2$ to $c_0$. Let $(X, Y) \in E_D(\mathcal{U}_0(D_n))$ with $X$ at height $h$ and $Y$ at height $h + 1$. Since every vertex of $X$ has an out-neighbor and every vertex of $Y$ has an in-neighbor, $X$ contains **no** `P`-vertex and $Y$ contains **no** `Q`-vertex.
- *Case $h = 0$:* $X = \{s\}$ and $Y \subseteq \{a_{0,1}, \dots, a_{n,1}\}$ (pure `A`). Thus $f_0(X) = s$ and $f_0(Y) = a_{b(Y), 1}$, with $(s, a_{b(Y), 1}) \in E_D$.
- *Case $h = n + 1$:* $X \subseteq \{a_{0, n+1}, \dots, a_{n, n+1}\}$ (pure `A`), and every $a_{i, n+1}$ has unique out-neighbor $c_i$, so $Y = \{c_i : a_{i, n+1} \in X\}$ meets the exact same set of branches as $X$. If $|X| = 1$ ($X = \{a_{i, n+1}\}, Y = \{c_i\}$), $(a_{i, n+1}, c_i) \in E_D$; if $|X| \ge 2$, $f_0(X) = a_{0, n+1}$ and $f_0(Y) = c_0$, with $(a_{0, n+1}, c_0) \in E_D$.
- *Case $1 \le h \le n$:* Every edge between height $h$ and $h + 1$ stays strictly inside a single branch, so $X$ and $Y$ meet the exact same set of branches, giving $b := b(X) = b(Y)$.
  - *Subcase 1 ($X$ lies in a single branch $i$, so $b = i$):* If $|X| = |Y| = 1$, $(f_0(X), f_0(Y)) \in E_D$ by idempotency. Otherwise block $h$ in branch $i$ must be a zigzag (a single-edge block has only $a_{i, h} \to a_{i, h+1}$, forcing $|X| = |Y| = 1$). If $X$ contains $q_{i, h}$, then $f_0(X) = q_{i, h}$, and $f_0(Y) \in \{p_{i, h}, a_{i, h+1}\}$; both $(q_{i, h}, p_{i, h})$ and $(q_{i, h}, a_{i, h+1})$ are in $E_D$. If $X$ has no `Q`-vertex, then $X = \{a_{i, h}\}$, whose unique out-neighbor is $p_{i, h}$, forcing $Y = \{p_{i, h}\}$, contradicting $|X| + |Y| > 2$.
  - *Subcase 2 ($X$ and $Y$ meet $\ge 2$ branches, so $b = 0$):* Block $h$ in branch $0$ is the zigzag $a_{0, h} \to p_{0, h} \leftarrow q_{0, h} \to a_{0, h+1}$. If $X$ contains a `Q`-vertex, then $f_0(X) = q_{0, h}$ and $f_0(Y) \in \{p_{0, h}, a_{0, h+1}\}$, both edges of $E_D$. If $X$ contains no `Q`-vertex, then $X$ is pure `A` across a set $S$ of $|S| \ge 2$ branches, so $f_0(X) = a_{0, h}$. Because $|S| \ge 2$, at least one branch $j \in S$ satisfies $j \neq h$; in branch $j$, block $h$ is a zigzag, so $a_{j, h}$'s unique out-neighbor is the `P`-vertex $p_{j, h}$. Hence $p_{j, h} \in Y$, so $f_0(Y) = p_{0, h}$, and $(a_{0, h}, p_{0, h}) \in E_D$.

Therefore $f_D := f_0 \circ \rho : \mathcal{U}(D_n) \to D_n$ has the required properties. $\square$

#### Lemma 3.4 (Properties of $\mathbf{B}(\mathbf{A})$)
Let $\mathbf{A} = \langle A; R_1, \dots, R_n \rangle$ be a finite purely binary rigid-core structure with $\emptyset \neq R_i \subsetneq A \times A$ for all $i \in \{1, \dots, n\}$. Then $\mathbf{B} := \mathbf{B}(\mathbf{A})$ is a **rigid core** over $\sigma_2 = \{E^{(2)}, R^{(3)}\}$ with $E_D \neq \emptyset$ and $R_{\mathrm{tri}} \neq \emptyset$, and:
$$\mathcal{U}(\mathbf{B}) \to \mathbf{B} \;\Longleftrightarrow\; \mathcal{U}(\mathbf{A}) \to \mathbf{A}.$$

**Proof.**
*Rigidity:* Let $\varphi : \mathbf{B} \to \mathbf{B}$ be any endomorphism. Since every vertex of $V(D_n)$ is incident to an edge of $E_D \subseteq V(D_n)^2$, $\varphi(V(D_n)) \subseteq V(D_n)$, so $\varphi|_{V(D_n)}$ is an endomorphism of $D_n$. Since every $u \in A$ appears in $(c_0, u, u) \in R_{\mathrm{tri}} \subseteq V(D_n) \times A \times A$, $\varphi(A) \subseteq A$. Because $D_n$ is connected and balanced of height $n + 2$, $\varphi|_{V(D_n)}$ preserves heights, so $\varphi(s) = s$. Deleting $s$ disconnects the $n + 1$ branches $\mathbb{Q}_{\mathcal{I}_i} \setminus \{s\}$, so for each $i \in \{1, \dots, n\}$, $\varphi(\mathbb{Q}_{\{i\}})$ lies inside a single branch $\mathbb{Q}_{\mathcal{I}_j}$. By Lemma 3.2, $\{i\} \subseteq \mathcal{I}_j$, forcing $j = i$ and $\varphi|_{\mathbb{Q}_{\{i\}}} = \mathrm{id}$; in particular $\varphi(c_i) = c_i$ for all $i \in \{1, \dots, n\}$. For every $i \in \{1, \dots, n\}$ and $(u, v) \in R_i$, $(c_i, u, v) \in R_{\mathrm{tri}}$ gives $(c_i, \varphi(u), \varphi(v)) \in R_{\mathrm{tri}}$, hence $(\varphi(u), \varphi(v)) \in R_i$. Thus $\varphi|_A$ is an endomorphism of the rigid core $\mathbf{A}$, so $\varphi|_A = \mathrm{id}_A$. Next, $\varphi(c_0) \in \{c_0, \dots, c_n\}$ (height $n + 2$), and for every $(u, v) \in A \times A$ we have $(\varphi(c_0), u, v) = (\varphi(c_0), \varphi(u), \varphi(v)) \in R_{\mathrm{tri}}$; since $R_i \subsetneq A \times A$ for all $i \ge 1$, this forces $\varphi(c_0) = c_0$. Consequently $\varphi(\mathbb{Q}_{\emptyset}) \subseteq \mathbb{Q}_{\emptyset}$, and by Lemma 3.2 $\varphi|_{\mathbb{Q}_{\emptyset}} = \mathrm{id}$. Hence $\varphi = \mathrm{id}_{V(\mathbf{B})}$.

*Soundness ($\Rightarrow$):* Suppose $g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is a homomorphism. Since $\mathbf{B}$ is a rigid core, $g$ is idempotent; in particular $g(\{c_i\}) = c_i$ for all $i \in \{1, \dots, n\}$. For any nonempty $X \subseteq A$, choose any $u_0 \in A$ (so $(\{c_0\}, X, \{u_0\}) \in R_{\mathrm{tri}}(\mathcal{U}(\mathbf{B}))$ because $\{c_0\} \times A \times A \subseteq R_{\mathrm{tri}}$); then $(g(\{c_0\}), g(X), g(\{u_0\})) \in R_{\mathrm{tri}} \subseteq V(D_n) \times A \times A$, so $g(X) \in A$. Moreover, for any $i \in \{1, \dots, n\}$ and any $(X, Y) \in R_i(\mathcal{U}(\mathbf{A}))$, we have $(\{c_i\}, X, Y) \in R_{\mathrm{tri}}(\mathcal{U}(\mathbf{B}))$, whence $(c_i, g(X), g(Y)) = (g(\{c_i\}), g(X), g(Y)) \in R_{\mathrm{tri}}$, so $(g(X), g(Y)) \in R_i$. Thus $g|_{U(\mathbf{A})} : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ is a homomorphism.

*Completeness ($\Leftarrow$):* Given a homomorphism $h : \mathcal{U}(\mathbf{A}) \to \mathbf{A}$ and the idempotent homomorphism $f_D : \mathcal{U}(D_n) \to D_n$ from Lemma 3.3, define $g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ by:
$$g(X) := \begin{cases} f_D(X) & \text{if } X \subseteq V(D_n), \\ h(X) & \text{if } X \subseteq A, \\ s & \text{if } X \cap V(D_n) \neq \emptyset \text{ and } X \cap A \neq \emptyset. \end{cases}$$
Because $E_D \subseteq V(D_n)^2$ and $R_{\mathrm{tri}} \subseteq V(D_n) \times A \times A$ with $V(D_n) \cap A = \emptyset$, no mixed subset can appear in any tuple of $E_D(\mathcal{U}(\mathbf{B}))$ or $R_{\mathrm{tri}}(\mathcal{U}(\mathbf{B}))$.
- If $(X, Y) \in E_D(\mathcal{U}(\mathbf{B}))$, then $X, Y \subseteq V(D_n)$ and $(f_D(X), f_D(Y)) \in E_D$.
- If $(X, Y, Z) \in R_{\mathrm{tri}}(\mathcal{U}(\mathbf{B}))$, then $X \subseteq \{c_0, c_1, \dots, c_n\}$ and $Y, Z \subseteq A$. If $X = \{c_i\}$ for some $i \ge 1$, then $(Y, Z) \in R_i(\mathcal{U}(\mathbf{A}))$, so $(h(Y), h(Z)) \in R_i$ and $(g(X), g(Y), g(Z)) = (c_i, h(Y), h(Z)) \in R_{\mathrm{tri}}$. Otherwise $X = \{c_0\}$ or $|X| \ge 2$, in which case $g(X) = f_D(X) = c_0$ by Lemma 3.3, and since $g(Y), g(Z) \in A$, $(c_0, g(Y), g(Z)) \in \{c_0\} \times A \times A \subseteq R_{\mathrm{tri}}$.

Hence $g : \mathcal{U}(\mathbf{B}) \to \mathbf{B}$ is a homomorphism. $\square$

---

### 5.3 Step 3: Self-Contained Balanced-Digraph Encoding $\mathcal{D}(\mathbf{S})$

We recall the balanced-digraph construction $\mathcal{D}(\mathbf{S})$ of Bulín, Delić, Jackson, and Niven (*LMCS* **11**(4):19, 2015, Section 2) and give a completely self-contained proof that it preserves both rigidity and (general or idempotent) tree duality.

Let $\mathbf{S} = \langle S; R_1, \dots, R_t \rangle$ be any finite relational structure with nonempty relations $R_i \subseteq S^{k_i}$ ($k_i \ge 1$). Set $k := \sum_{i=1}^t k_i$ and $R := R_1 \times \dots \times R_t \subseteq S^k$ (so $|R| = \prod_{i=1}^t |R_i| \ge 1$). Construct the balanced directed graph $\mathcal{D}(\mathbf{S})$ of height $k + 2$ as follows:
- Height-$0$ vertices: $S$.
- Height-$(k + 2)$ vertices: $R$.
- For every pair $e = (a, \mathbf{r}) \in S \times R$ (where $\mathbf{r} = (r_1, \dots, r_k)$), attach a private copy $\mathbb{P}_e$ of the zigzag path $\mathbb{Q}_{\{l \in [k] : a = r_l\}}$ identifying its start vertex $\iota$ with $a$ and its end vertex $\tau$ with $\mathbf{r}$ (keeping all internal vertices at heights $1, \dots, k + 1$ pairwise disjoint across distinct $e \in S \times R$).

Counting directly (every $\mathbf{r} \in R$ and $l \in [k]$ matches exactly one $a \in S$, yielding $k|R|$ single-edge blocks and $(|S| - 1)k|R|$ zigzag blocks):
$$|V(\mathcal{D}(\mathbf{S}))| = (3k + 1)|R||S| + (1 - 2k)|R| + |S|, \qquad |E(\mathcal{D}(\mathbf{S}))| = (3k + 2)|R||S| - 2k|R|.$$
In particular, when $t$ and $k$ are constants, $\mathcal{D}(\mathbf{S})$ has polynomial size in $|S|$ and $\max_i |R_i|$ and is computable in polynomial time.

#### Lemma 3.5 (Rigidity and Tree-Duality Equivalence of $\mathcal{D}(\mathbf{S})$)
For any finite relational structure $\mathbf{S} = \langle S; R_1, \dots, R_t \rangle$ with every $R_i \neq \emptyset$:
1. *(Rigidity)* If $\mathbf{S}$ is a rigid core, then $\mathcal{D}(\mathbf{S})$ is a rigid core.
2. *(Tree duality)* $\mathcal{U}(\mathcal{D}(\mathbf{S})) \to \mathcal{D}(\mathbf{S})$ if and only if $\mathcal{U}(\mathbf{S}) \to \mathbf{S}$ (and an idempotent homomorphism exists on $\mathcal{D}(\mathbf{S})$ iff one exists on $\mathbf{S}$).

**Proof.**
**(1) Rigidity.** Let $\Phi : \mathcal{D}(\mathbf{S}) \to \mathcal{D}(\mathbf{S})$ be an endomorphism. Because $\mathcal{D}(\mathbf{S})$ is connected (every $a \in S$ connects to every $\mathbf{r} \in R$) and balanced of height $k + 2$, $\Phi$ preserves heights, so $\Phi(S) \subseteq S$ and $\Phi(R) \subseteq R$. Set $\varphi := \Phi|_S$. Deleting height $0$ and height $k + 2$ separates the internal vertex sets $\mathbb{P}_e \setminus (S \cup R)$ into pairwise disconnected components; hence for every $e = (a, \mathbf{r}) \in S \times R$, $\Phi$ maps $\mathbb{P}_e$ into $\mathbb{P}_{e'}$ where $e' := (\varphi(a), \Phi(\mathbf{r}))$. By Lemma 3.2, $\{l \in [k] : a = r_l\} \subseteq \{l \in [k] : \varphi(a) = \Phi(\mathbf{r})_l\}$. Applying this to $a := r_l$ for each $l \in [k]$ gives $\Phi(\mathbf{r})_l = \varphi(r_l)$ for all $l \in [k]$, so $(\varphi(r_1), \dots, \varphi(r_k)) = \Phi(\mathbf{r}) \in R = R_1 \times \dots \times R_t$. Since every $R_i \neq \emptyset$, $\varphi$ preserves every $R_i$ and is thus an endomorphism of $\mathbf{S}$. Because $\mathbf{S}$ is a rigid core, $\varphi = \mathrm{id}_S$, hence $\Phi(\mathbf{r}) = \mathbf{r}$ for all $\mathbf{r} \in R$, and by uniqueness in Lemma 3.2 $\Phi|_{\mathbb{P}_e} = \mathrm{id}_{\mathbb{P}_e}$ for every $e \in S \times R$. Thus $\Phi = \mathrm{id}$.

**(2) Tree duality ($\Rightarrow$, Soundness).** Let $g : \mathcal{U}(\mathcal{D}(\mathbf{S})) \to \mathcal{D}(\mathbf{S})$ be any homomorphism.
- *Mapping $U(\mathbf{S})$ into $S$:* Fix any $\mathbf{r}_0 \in R$ and any nonempty $X \subseteq S$. For each $a \in X$, since $\emptyset \subseteq \{l : a = (r_0)_l\}$, Lemma 3.2 gives a homomorphism $\psi_a : \mathbb{Q}_{\emptyset} \to \mathbb{P}_{(a, \mathbf{r}_0)}$ with $\psi_a(\iota) = a$ and $\psi_a(\tau) = \mathbf{r}_0$. Define $\Psi : V(\mathbb{Q}_{\emptyset}) \to U(\mathcal{D}(\mathbf{S}))$ by $\Psi(u) := \{\psi_a(u) : a \in X\}$. For every edge $(u, v) \in E(\mathbb{Q}_{\emptyset})$, each $\psi_a(u) \in \Psi(u)$ has the edge $(\psi_a(u), \psi_a(v)) \in E(\mathcal{D}(\mathbf{S}))$ to $\psi_a(v) \in \Psi(v)$ and vice versa, so $\Psi : \mathbb{Q}_{\emptyset} \to \mathcal{U}(\mathcal{D}(\mathbf{S}))$ is a homomorphism with $\Psi(\iota) = X$ and $\Psi(\tau) = \{\mathbf{r}_0\}$. Composing with $g$ gives a homomorphism $g \circ \Psi : \mathbb{Q}_{\emptyset} \to \mathcal{D}(\mathbf{S})$. Because $\mathbb{Q}_{\emptyset}$ has height $k + 2 = \mathrm{height}(\mathcal{D}(\mathbf{S}))$, $g(X) = g(\Psi(\iota))$ must have height $0$, i.e., $g(X) \in S$.
- *Preserving $R$:* Let $(X_1, \dots, X_k) \in R(\mathcal{U}(\mathbf{S}))$, and set $T := \{\mathbf{r} \in R : r_l \in X_l \text{ for all } l \in [k]\}$. By definition of $R(\mathcal{U}(\mathbf{S}))$, $T \neq \emptyset$, and for every $l \in [k]$ the set $M_l := \{(a, \mathbf{r}) \in X_l \times T : a = r_l\}$ projects surjectively onto both $X_l$ and $T$. For each $(a, \mathbf{r}) \in M_l$, since $a = r_l$, Lemma 3.2 yields a homomorphism $\psi_{(a, \mathbf{r})}^{(l)} : \mathbb{Q}_{\{l\}} \to \mathbb{P}_{(a, \mathbf{r})}$ from $a$ to $\mathbf{r}$. Setting $\Psi_l(u) := \{\psi_{(a, \mathbf{r})}^{(l)}(u) : (a, \mathbf{r}) \in M_l\}$ gives a homomorphism $\Psi_l : \mathbb{Q}_{\{l\}} \to \mathcal{U}(\mathcal{D}(\mathbf{S}))$ with $\Psi_l(\iota) = X_l$ and $\Psi_l(\tau) = T$. Hence $\chi_l := g \circ \Psi_l : \mathbb{Q}_{\{l\}} \to \mathcal{D}(\mathbf{S})$ is a height-preserving homomorphism from $g(X_l) \in S$ to $\mathbf{r}^* := g(T) \in R$ (height $k + 2$). Since $\mathbb{Q}_{\{l\}} \setminus \{\iota, \tau\}$ is connected and lies in heights $\{1, \dots, k + 1\}$, $\chi_l(\mathbb{Q}_{\{l\}}) \subseteq \mathbb{P}_{(g(X_l), \mathbf{r}^*)}$. By Lemma 3.2, $g(X_l) = r^*_l$. As this holds for all $l \in [k]$ with the **same** $\mathbf{r}^* = g(T) \in R$, we obtain $(g(X_1), \dots, g(X_k)) = \mathbf{r}^* \in R$.
- *Preserving each $R_i$:* Fix an arbitrary tuple $\mathbf{b}^{(j)} = (b^{(j)}_1, \dots, b^{(j)}_{k_j}) \in R_j$ for each $j \in \{1, \dots, t\}$. Given $(Y_1, \dots, Y_{k_i}) \in R_i(\mathcal{U}(\mathbf{S}))$, form the $k$-tuple of nonempty subsets of $S$ whose $i$-th block is $(Y_1, \dots, Y_{k_i})$ and whose $j$-th block ($j \neq i$) is the singleton block $(\{b^{(j)}_1\}, \dots, \{b^{(j)}_{k_j}\})$. This $k$-tuple lies in $R(\mathcal{U}(\mathbf{S}))$ (since $(Y_1, \dots, Y_{k_i}) \in R_i(\mathcal{U}(\mathbf{S}))$ and $Y_1 \neq \emptyset$ guarantees at least one witness tuple in $R_i \cap \prod_{\ell=1}^{k_i} Y_\ell$). Applying the previous bullet shows $(g(Y_1), \dots, g(Y_{k_i})) \in R_i$. Thus $g|_{U(\mathbf{S})} : \mathcal{U}(\mathbf{S}) \to \mathbf{S}$ is a homomorphism (idempotent if $g$ is).

**(2) Tree duality ($\Leftarrow$, Completeness).** Suppose $h : \mathcal{U}(\mathbf{S}) \to \mathbf{S}$ is a homomorphism. By Lemma 3.1, it suffices to define a homomorphism $f_0 : \mathcal{U}_0(\mathcal{D}(\mathbf{S})) \to \mathcal{D}(\mathbf{S})$ on height-homogeneous subsets $X \in U_0(\mathcal{D}(\mathbf{S}))$ (which will be idempotent if $h$ is).

First observe that for any nonempty $T \subseteq R$, setting $T_l := \{r_l : \mathbf{r} \in T\} \subseteq S$ for $l = 1, \dots, k$, we automatically have $(T_1, \dots, T_k) \in R(\mathcal{U}(\mathbf{S}))$ (each $x \in T_l$ is the $l$-th coordinate of some $\mathbf{r} \in T \subseteq R$, whose coordinates all lie in $T_1, \dots, T_k$). Since $R = R_1 \times \dots \times R_t$ and $h$ preserves every $R_i$, the tuple
$$h^{(k)}(T) := \bigl(h(T_1), \dots, h(T_k)\bigr)$$
always lies in $R$.

Now define $f_0(X)$ for $X \in U_0(\mathcal{D}(\mathbf{S}))$ at height $h_{\mathrm{ht}} \in \{0, \dots, k + 2\}$:
- If $h_{\mathrm{ht}} = 0$ ($X \subseteq S$): set $f_0(X) := h(X) \in S$.
- If $h_{\mathrm{ht}} = k + 2$ ($X \subseteq R$): set $f_0(X) := h^{(k)}(X) \in R$.
- If $1 \le h_{\mathrm{ht}} \le k + 1$: every vertex $v \in X$ lies in a unique path $\mathbb{P}_{e(v)}$ with $e(v) = (a(v), \mathbf{r}(v)) \in S \times R$ and has type `A` ($a_{e(v), h_{\mathrm{ht}}}$), `P` ($p_{e(v), h_{\mathrm{ht}} - 1}$, out-degree $0$), or `Q` ($q_{e(v), h_{\mathrm{ht}}}$, in-degree $0$). Define the target path
  $$A_X := \{a(v) : v \in X\} \subseteq S, \qquad R_X := \{\mathbf{r}(v) : v \in X\} \subseteq R, \qquad e^*(X) := \bigl(h(A_X),\, h^{(k)}(R_X)\bigr) \in S \times R.$$
  Writing $e^* = e^*(X) = (a^*, \mathbf{r}^*)$, set:
  $$f_0(X) := \begin{cases} a_{e^*, h_{\mathrm{ht}}} & \text{if } X \text{ contains both a \texttt{P}-vertex and a \texttt{Q}-vertex}, \\ p_{e^*, h_{\mathrm{ht}}-1} & \text{if } X \text{ has a \texttt{P}-vertex, no \texttt{Q}-vertex, and } a^* \neq r^*_{h_{\mathrm{ht}}-1}, \\ q_{e^*, h_{\mathrm{ht}}} & \text{if } X \text{ has a \texttt{Q}-vertex, no \texttt{P}-vertex, and } a^* \neq r^*_{h_{\mathrm{ht}}}, \\ a_{e^*, h_{\mathrm{ht}}} & \text{otherwise}. \end{cases}$$

If $h$ is idempotent, then $f_0$ is clearly idempotent (for any singleton $\{v\}$ on $\mathbb{P}_e$, $e^*(\{v\}) = e$ and $f_0(\{v\}) = v$).

Now let $(X, Y) \in E(\mathcal{U}_0(\mathcal{D}(\mathbf{S})))$ with $X$ at height $h_{\mathrm{ht}}$ and $Y$ at height $h_{\mathrm{ht}} + 1$:
- *Boundary $h_{\mathrm{ht}} = 0 \to 1$:* Only `A`-vertices $a_{(a, \mathbf{r}), 1}$ at height $1$ have in-neighbors (namely $a$), so $Y$ is pure `A` with $A_Y = X$. Hence $f_0(X) = h(X) = h(A_Y) = a^*(Y)$ and $f_0(Y) = a_{e^*(Y), 1}$, and $(a^*(Y), a_{e^*(Y), 1}) \in E(\mathcal{D}(\mathbf{S}))$.
- *Boundary $h_{\mathrm{ht}} = k + 1 \to k + 2$:* Only `A`-vertices $a_{(a, \mathbf{r}), k+1}$ at height $k + 1$ have out-neighbors (namely $\mathbf{r}$), so $X$ is pure `A` with $R_X = Y$. Hence $f_0(X) = a_{e^*(X), k+1}$ and $f_0(Y) = h^{(k)}(Y) = \mathbf{r}^*(X)$, and $(a_{e^*(X), k+1}, \mathbf{r}^*(X)) \in E(\mathcal{D}(\mathbf{S}))$.
- *Interior $1 \le h_{\mathrm{ht}} \le k$:* Because every edge between height $h_{\mathrm{ht}}$ and $h_{\mathrm{ht}} + 1$ stays within a single path $\mathbb{P}_e$, every $u \in X$ matches some $v \in Y$ with $e(u) = e(v)$ and vice versa. Hence $\{e(u) : u \in X\} = \{e(v) : v \in Y\}$, giving $A_X = A_Y$, $R_X = R_Y$, and $e^*(X) = e^*(Y) =: e^* = (a^*, \mathbf{r}^*)$. Moreover, $X$ contains no `P`-vertex (out-degree $0$) and $Y$ contains no `Q`-vertex (in-degree $0$).
  - *Subcase A ($a^* = r^*_{h_{\mathrm{ht}}}$, single-edge block $h_{\mathrm{ht}}$ in $\mathbb{P}_{e^*}$):* Neither $q_{e^*, h_{\mathrm{ht}}}$ nor $p_{e^*, h_{\mathrm{ht}}}$ exists, so $f_0(X) = a_{e^*, h_{\mathrm{ht}}}$ and $f_0(Y) = a_{e^*, h_{\mathrm{ht}}+1}$, and $(a_{e^*, h_{\mathrm{ht}}}, a_{e^*, h_{\mathrm{ht}}+1}) \in E(\mathcal{D}(\mathbf{S}))$.
  - *Subcase B ($a^* \neq r^*_{h_{\mathrm{ht}}}$, zigzag block $h_{\mathrm{ht}}$ in $\mathbb{P}_{e^*}$):*
    - If $X$ contains a `Q`-vertex, then $f_0(X) = q_{e^*, h_{\mathrm{ht}}}$ and $f_0(Y) \in \{p_{e^*, h_{\mathrm{ht}}}, a_{e^*, h_{\mathrm{ht}}+1}\}$; both $(q_{e^*, h_{\mathrm{ht}}}, p_{e^*, h_{\mathrm{ht}}})$ and $(q_{e^*, h_{\mathrm{ht}}}, a_{e^*, h_{\mathrm{ht}}+1})$ belong to $E(\mathcal{D}(\mathbf{S}))$.
    - If $X$ contains no `Q`-vertex (so $X$ is pure `A`), then $f_0(X) = a_{e^*, h_{\mathrm{ht}}}$. Could every $u \in X$ satisfy $a(u) = r(u)_{h_{\mathrm{ht}}}$? If so, then $A_X = \{a(u) : u \in X\} = \{r(u)_{h_{\mathrm{ht}}} : u \in X\} = (R_X)_{h_{\mathrm{ht}}}$ as sets, which would force $a^* = h(A_X) = h((R_X)_{h_{\mathrm{ht}}}) = r^*_{h_{\mathrm{ht}}}$, contradicting $a^* \neq r^*_{h_{\mathrm{ht}}}$! Hence there exists $u \in X$ with $a(u) \neq r(u)_{h_{\mathrm{ht}}}$. Since $u = a_{e(u), h_{\mathrm{ht}}}$, its unique out-neighbor is the `P`-vertex $p_{e(u), h_{\mathrm{ht}}}$, which must therefore lie in $Y$. Thus $f_0(Y) = p_{e^*, h_{\mathrm{ht}}}$, and $(a_{e^*, h_{\mathrm{ht}}}, p_{e^*, h_{\mathrm{ht}}}) \in E(\mathcal{D}(\mathbf{S}))$.

Therefore $f_0 \circ \rho : \mathcal{U}(\mathcal{D}(\mathbf{S})) \to \mathcal{D}(\mathbf{S})$ is a homomorphism. $\square$

### Proof of Theorem 3
Given $w \in \{0, 1\}^n$ for a language $L \in \mathsf{EXPTIME}$:
1. By Lemma 2.1 and Section 4.2, compute the purely binary rigid core $\mathbf{A} := \mathbf{A}_{\mathrm{bin}}(\mathcal{I}_w)$ of size $|A| = O(S)$ with $n_{\mathrm{rel}} = O(S)$ binary relations, all satisfying $\emptyset \neq R_i \subsetneq A \times A$.
2. By Lemma 3.4, compute the $\sigma_2 = \{E^{(2)}, R^{(3)}\}$ rigid core $\mathbf{B} := \mathbf{B}(\mathbf{A})$ of size $|V(\mathbf{B})| = O(n_{\mathrm{rel}}^2) = O(S^2)$, $|E_D| = O(S^2)$, and $|R_{\mathrm{tri}}| = O(S^3)$, satisfying $w \in L \iff \mathcal{U}(\mathbf{B}) \to \mathbf{B}$.
3. Apply Lemma 3.5 to $\mathbf{B}$ ($t = 2$, $k = 2 + 3 = 5$, $|R| = |E_D| \cdot |R_{\mathrm{tri}}| = O(S^5)$) to obtain the rigid-core balanced directed graph $G_1 := \mathcal{D}(\mathbf{B})$ of **height $7$**, with $|V(G_1)| = O(S^7)$ and $|E(G_1)| = O(S^7)$, satisfying $w \in L \iff \mathcal{U}(G_1) \to G_1$.
4. Applying Lemma 3.5 once more to $G_1 = \langle V(G_1); E(G_1) \rangle$ ($t = 1$, $k = 2$, $|R'| = |E(G_1)| = O(S^7)$) produces the rigid-core balanced directed graph $G_2 := \mathcal{D}(G_1)$ of **height $4$**, with $|V(G_2)| = O(S^{14})$ and $|E(G_2)| = O(S^{14})$, satisfying $w \in L \iff \mathcal{U}(G_2) \to G_2$.

Every step runs in deterministic polynomial time in $|w|$. Combining with Theorem 1 proves $\mathsf{EXPTIME}$-completeness in all three regimes. $\square$

---

## 6. Computational Verification (`verify.py`)

The accompanying zero-float exact verification script `verify.py` (using exact integers, sets, and the exact SAT solver `CaDiCaL195`) exhaustively checks all ingredients of Theorems 1–3:
1. **Suite 1:** Shift-equivariant selector $j^*$ (Lemma 2.4) verified on all $2^p - 2$ proper nonempty subsets of $\mathbb{Z}_p$ for primes $p \in \{2, 3, 5, 7, 11\}$.
2. **Suite 2:** Coordinatewise-$\wedge$ closure of all $H$-relations ($H^2, R_{\mathrm{start}, H}, R_{\mathrm{acc}, H}, H_{\mathrm{exist}}, H_{\mathrm{left}}, H_{\mathrm{right}}, D_u$).
3. **Suite 3:** Full binary rigid-core construction $\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$ (Theorem 2, Lemmas 2.2, 2.3, 2.5) exhaustively verified across YES and NO `AltReach` instances at $p = 2$ ($255$ subsets) and $p = 3$ ($1023$ subsets) — including non-zero $x_{\mathrm{start}}$, existential chains, universal splits with 0/1/2 winning children, and pad-bit cleanup rules — checking rigidity, explicit $h$ on all tuples of $\mathcal{U}(\mathbf{A}_{\mathrm{bin}})$, and exact SAT equivalence $\mathcal{U}(\mathbf{A}_{\mathrm{bin}}) \to \mathbf{A}_{\mathrm{bin}} \iff x_{\mathrm{start}} \notin W(\mathcal{I})$.
4. **Suite 4:** Fan digraph $D_n$ (Lemma 3.3, $n = 1, 2, 3$), Balanced Height-Minimum Retraction (Lemma 3.1, full $2^9 - 1 = 511$ subsets of $D_1$), and $\sigma_2$-compression $\mathbf{B}(\mathbf{A})$ (Lemma 3.4, rigidity + SAT equivalence on concrete YES and NO binary rigid cores).
5. **Suite 5:** Balanced-digraph encoding $\mathcal{D}(\mathbf{S})$ (Lemma 3.5): exact vertex/edge counts, rigidity preservation, exhaustive verification of explicit $f_0$ on all $5127$ span-$0$ subsets and $5612$ edges of $\mathcal{D}(\mathbf{S}_{\mathrm{yes}})$, and exact SAT unsatisfiability on $\mathcal{U}_0(\mathcal{D}(K_2)) \to \mathcal{D}(K_2)$ (height $4$ NO-instance).
6. **Suite 6:** Direct execution of the deterministic $\mathsf{EXPTIME}$ arc-consistency self-reduction algorithm (Theorem 1, Lemmas 1.1–1.2) on YES and NO structures (including $T_3$, $C_3$, $K_2$, a non-core retracting onto $T_3$, and our $p = 2$ YES/NO instances of $\mathbf{A}_{\mathrm{bin}}$), confirming exact agreement with SAT and valid homomorphism output.
7. **Suite 7:** AST audit guaranteeing zero floating-point literals, zero true-division `/` operators, and zero floating-point imports/calls.

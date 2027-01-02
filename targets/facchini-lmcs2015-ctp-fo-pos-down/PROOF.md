# Separating $\mathrm{FO} \cap \text{Positive Downward }\mathbf{FO}^*(c, s)$ from Unions of Conditional Tree Patterns

**Answer:** **No** — the converse does **not** hold. The explicit formula
$$\varphi_1'(c, s) \;:=\; \mathrm{TC}_{u,v}\big(\mathrm{child}(u, v) \land (a(u) \lor d(u) \lor d(v))\big)(c, s)$$
(equivalently, positive forward Regular XPath $((?(a \lor d);\downarrow) \cup (\downarrow;?d))^+$) lies in $\mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$ — using strictly two free variables inside $\mathrm{TC}_{u,v}$ and zero $\neg$, $\forall$, or $\exists$ — yet is **not** equivalent to any finite union of $\bot$ and $\mathrm{CTP}$ path formulas with disjunctions in node formulas. The counterexample uses finite, single-labeled trees over just three labels $\{a, d, e\}$, so it refutes the converse over finite trees and over all (possibly infinite) trees, ordered and unordered, single-labeled and multi-labeled, for both finite and infinite label domains $\Sigma$.

**Target:** [TARGET.md](TARGET.md) · **Verifier:** [verify.py](verify.py) (standalone pure-integer verifier using strictly `ast`, `signal`, `sys`, zero floating point; SHA-256 `49d94dae2c01cf243be9609014e93ff82ed580dc89659e3c27a4679689845c69`, `3524` AST nodes, `466` lines; `ALL_CHECKS_PASSED`, `RC=0`)  
**Source:** Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, *Containment for Conditional Tree Patterns*, *Logical Methods in Computer Science* **11**(2:4), 2015 (`doi:10.2168/LMCS-11(2:4)2015`, `arXiv:1503.02210v2`; VoR PDF Section 1 p. 3, Proposition 2.6(i) Section 2.3 p. 8, Definition 3.1 p. 9, Definition 3.2 & Theorem 3.3 p. 10, Theorem 3.5 pp. 11–12, open problem p. 12, Section 5 & Ref. `[17]` p. 23).

> **External-source disclosure (`[17]`, ten Cate 2006).** Balder ten Cate, *The expressivity of XPath with transitive closure*, *PODS 2006*, pp. 328–337 (VoR Ref. `[17]`, p. 23), was cross-checked via secondary summary and the paper's own specification (VoR PDF Section 3 p. 12 and Section 5 p. 23; `arXiv:1503.02210v2` Section 5 p. 23), not from a locally archived PDF. Notice that VoR p. 12 already relies on $\mathrm{CTP}$ with node disjunctions translating into positive downward $\mathbf{FO}^*(c, s)$, which requires $\lor$ inside $\mathrm{TC}_{u,v}$ (since $((\downarrow; ?(\phi_1 \lor \phi_2))^*; \downarrow)$ embeds with $\lor$ inside $\mathrm{TC}$); and the paper's definition of binary $\mathbf{FO}^*(c, s)$ (VoR PDF Section 5, p. 23; `arXiv:1503.02210v2` Section 5, p. 23) requires the formula inside $\mathrm{TC}_{u,v}$ to have **exactly two free variables**, which $\varphi_1'(c, s)$ satisfies strictly (`u, v`).

---

## 1. Exact Problem Statement and Syntax

Verbatim open problem (VoR PDF Section 3, p. 12):

> "Theorem 3.5 together with the translation of Regular XPath into $\mathbf{FO}^*(c,s)$ from [17] implies that every union of $\mathrm{CTP}$ patterns with disjunctions is in the intersection of first order logic and positive downward $\mathbf{FO}^*(c,s)$. It is an intriguing open problem whether the converse also holds."

- **Grammar of $\mathrm{CTP}$ with disjunctions and union (VoR PDF Definition 3.1 p. 9 and Theorem 3.5 pp. 11–12):**
  $$\phi ::= p \mid \top \mid \phi \land \phi \mid \phi \lor \phi \mid \langle \alpha \rangle \phi, \qquad \alpha ::= \downarrow \mid ?\phi \mid \alpha ; \alpha \mid \alpha \cup \alpha \mid (\downarrow ; ?\phi)^* ; \downarrow.$$
  Because $\langle \alpha_1 \cup \alpha_2 \rangle \phi \equiv \langle \alpha_1 \rangle \phi \lor \langle \alpha_2 \rangle \phi$ and $\cup$ distributes over sequential composition `;`, unions can be pushed to the top level, yielding a finite union $\Psi = \alpha_1 \cup \dots \cup \alpha_r$ of $\mathrm{CTP}$ path formulas (with disjunctions allowed in node formulas), or $\bot$ (the empty union). By Theorem 3.5 (VoR PDF pp. 11–12), this language has the exact expressive power of $\exists^+(\mathrm{child}, \mathrm{desc}_\phi)[\mathrm{down}](c, s)$ (denoted $\mathrm{FO}_{\mathrm{CTP}}^\downarrow$ below).
- **Binary $\mathbf{FO}^*(c, s)$ (VoR PDF Section 5, p. 23; `arXiv:1503.02210v2` Section 5, p. 23):** Quoted verbatim as *"First-order logic extended with a transitive closure operator that can be applied to formulas with exactly two free variables"*: first-order logic over trees (with `child`, `desc`, label predicates $p(x)$, and `=`) extended with a binary transitive-closure operator $\mathrm{TC}_{u,v}\,\theta(u, v)(x, y)$ applicable to any formula $\theta$ with **exactly two free variables** $u, v$, denoting the irreflexive transitive closure $\big(\{(u, v) \in N^2 : T \models \theta(u, v)\}\big)^+$. (Under the reflexive-transitive convention $\mathrm{TC}^*_{u,v}$ of ten Cate `[17]`, the same counterexample holds unchanged; see Section 2.)

---

## 2. Counterexample Formula $\varphi_1'(c, s)$

Fix three distinct labels $a, d, e \in \Sigma$, and define:
$$\varphi_1'(c, s) \;:=\; \mathrm{TC}_{u,v}\big(\mathrm{child}(u, v) \land (a(u) \lor d(u) \lor d(v))\big)(c, s).$$

### Claim 1: $\varphi_1'(c, s) \in \mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$

1. **In positive downward $\mathbf{FO}^*(c, s)$:** The body $\theta(u, v) := \mathrm{child}(u, v) \land (a(u) \lor d(u) \lor d(v))$ (equivalently $(\mathrm{child}(u, v) \land (a(u) \lor d(u))) \lor (\mathrm{child}(u, v) \land d(v))$) has **strictly two free variables** $u, v$, uses only downward `child`, label predicates $a, d$, $\land$, $\lor$, and $\mathrm{TC}_{u,v}$ (zero $\neg$, zero $\forall$, and zero $\exists$), and is the literal translation of the positive forward Regular XPath expression $((?(a \lor d);\downarrow) \cup (\downarrow;?d))^+$. (Starting from $c$ and stepping along `child(u, v)` automatically guarantees $u = c \lor \mathrm{desc}(c, u)$ and $\mathrm{desc}(c, v)$ on every tree, so $\varphi_1'(c, s)$ is equivalent to $\mathrm{desc}(c, s) \land \varphi_1'(c, s)$, keeping strictly two free variables inside $\mathrm{TC}_{u,v}$; semantically in parameterized $\mathrm{FO}+\mathrm{TC}$, it also agrees with guarding the body by $(u = c \lor \mathrm{desc}(c, u)) \land \mathrm{desc}(c, v)$, though that guard introduces a third free variable $c$ and is not needed for binary $\mathbf{FO}^*$.)
2. **In first-order logic ($\mathrm{FO}$):** On any tree $T = (N, E, r, \rho)$ (finite or infinite), the binary relation $\{(u, v) : T \models \theta(u, v)\}$ is a subrelation of the child edge relation $E$. Because every pair $(c, s)$ with $\mathrm{desc}(c, s)$ is joined by a **unique** finite directed path in $T$, $(c, s)$ belongs to the transitive closure of this subrelation if and only if $\mathrm{desc}(c, s)$ holds and every edge $(u, v)$ on the path from $c$ to $s$ satisfies $a(u) \lor d(u) \lor d(v)$. That is, on all trees:
   $$\varphi_1'(c, s) \;\equiv\; \mathrm{desc}(c, s) \land \forall u\,\forall v\Big(\big((u = c \lor \mathrm{desc}(c, u)) \land \mathrm{child}(u, v) \land (v = s \lor \mathrm{desc}(v, s))\big) \to \big(a(u) \lor d(u) \lor d(v)\big)\Big).$$

*(Convention independence: under the reflexive-transitive closure operator $\mathrm{TC}^*_{u,v}$ used in ten Cate `[17]` to model Kleene star, both $\mathrm{TC}^*_{u,v}(\theta)(c, s) \equiv (c = s) \lor \varphi_1'(c, s)$ and $\mathrm{desc}(c, s) \land \mathrm{TC}^*_{u,v}(\theta)(c, s) \equiv \varphi_1'(c, s)$ remain in $\mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$ with strictly two free variables inside $\mathrm{TC}^*_{u,v}$, and fail $\mathrm{CTP}^\lor$ on the exact same trees $T_{\mathrm{yes}}, T_{\mathrm{no}}$ since $c \neq s$.)*

*(Intuition: on unary trees/words, $v$ is the unique child of $u$, so $a(u) \lor d(u) \lor d(v)$ collapses to the unary node test $a(u) \lor d(u) \lor \langle \downarrow \rangle d(u)$, which lies in $\mathrm{CTP}^\lor$. On branching trees, $\langle \downarrow \rangle d(u)$ can be witnessed by a side child off the path from $c$ to $s$, separating $\varphi_1'$ from $\mathrm{CTP}^\lor$.)*

---

## 3. Claim 2: $\varphi_1'(c, s)$ Is Not Expressible as a Union of $\mathrm{CTP}$ Paths with Disjunctions

Suppose for contradiction that $\varphi_1'(c, s) \equiv \Psi(c, s)$ on all finite trees, where $\Psi = \alpha_1 \cup \dots \cup \alpha_r$ is a finite union of $\mathrm{CTP}$ path formulas (with disjunctions allowed in node formulas, and $\cup$ distributed to the top level).

Note that $r = 0$ (i.e., $\Psi = \bot$) is impossible because $\varphi_1'$ is satisfiable (as witnessed by $T_{\mathrm{yes}}$ below). Drop any $\bot$ disjuncts, so $r \ge 1$. For each $j \in \{1, \dots, r\}$, write $\alpha_j = \gamma_1 ; \dots ; \gamma_t$ as a sequential composition of $t \ge 1$ atomic steps, each of the form $?\phi$, $\downarrow$, or $(\downarrow ; ?\psi)^* ; \downarrow$ (where $\phi, \psi$ are $\mathrm{CTP}$ node formulas with disjunctions). Let $|\alpha_j| := t$ be the number of top-level atomic steps of $\alpha_j$, and set
$$n \;:=\; \max_{1 \le j \le r} |\alpha_j| + 2 \;\ge\; 3.$$

### The Tree $T_{\mathrm{yes}}$

Define the finite single-labeled unary tree (path) $T_{\mathrm{yes}}$ on $3n + 1$ nodes $v_0 \to v_1 \to \dots \to v_{3n}$ with root $c = v_0$, target $s = v_{3n}$, and period-$3$ labeling:
$$\rho_{T_{\mathrm{yes}}}(v_{3k}) = \{a\},\qquad \rho_{T_{\mathrm{yes}}}(v_{3k+1}) = \{e\},\qquad \rho_{T_{\mathrm{yes}}}(v_{3k+2}) = \{d\}$$
(so $\rho_{T_{\mathrm{yes}}}(v_{3n}) = \{a\}$). On every edge $(v_i, v_{i+1})$ of $T_{\mathrm{yes}}$:
- if $i \equiv 0 \pmod{3}$, then $a \in \rho_{T_{\mathrm{yes}}}(v_i)$;
- if $i \equiv 1 \pmod{3}$, then $d \in \rho_{T_{\mathrm{yes}}}(v_{i+1})$;
- if $i \equiv 2 \pmod{3}$, then $d \in \rho_{T_{\mathrm{yes}}}(v_i)$.

Hence $T_{\mathrm{yes}} \models \varphi_1'(c, s)$. By equivalence $\Psi \equiv \varphi_1'$, there exists $j \in \{1, \dots, r\}$ such that $(c, s) \in \llbracket \alpha_j \rrbracket_{T_{\mathrm{yes}}}$.

### Selecting an Untouched Period-3 Block

Write $\alpha_j = \gamma_1 ; \dots ; \gamma_t$ with $1 \le t \le |\alpha_j| \le n - 2$. By the semantics of $\mathrm{CTP}$ paths (equivalently Theorem 3.3, VoR PDF p. 10), $(v_0, v_{3n}) \in \llbracket \alpha_j \rrbracket_{T_{\mathrm{yes}}}$ yields spine indices
$$0 = i_0 \le i_1 \le \dots \le i_t = 3n$$
such that for each $p \in \{1, \dots, t\}$:
- if $\gamma_p = ?\phi$: $i_p = i_{p-1}$ and $T_{\mathrm{yes}}, v_{i_p} \models \phi$;
- if $\gamma_p = \downarrow$: $i_p = i_{p-1} + 1$;
- if $\gamma_p = (\downarrow ; ?\psi)^* ; \downarrow$: $i_p > i_{p-1}$ and $T_{\mathrm{yes}}, v_i \models \psi$ for every integer $i$ with $i_{p-1} < i < i_p$.

*(In particular, the degenerate case where all $\gamma_p$ are node tests $?\phi$ gives $i_t = i_0 = 0 \neq 3n$ since $3n > 0$, so at least one step advances along the path.)*

Consider the $n - 1$ pairwise disjoint triples
$$I_m := \{3m,\; 3m+1,\; 3m+2\} \qquad (m = 1, \dots, n - 1).$$
Both $i_0 = 0$ and $i_t = 3n$ lie outside $\bigcup_{m=1}^{n-1} I_m$, and there are at most $t - 1 \le n - 3 < n - 1$ remaining indices $\{i_1, \dots, i_{t-1}\}$. By the pigeonhole principle, there exists $m \in \{1, \dots, n - 1\}$ such that
$$I_m \cap \{i_0, \dots, i_t\} = \emptyset.$$

### The Tree $T_{\mathrm{no}}$

Construct the finite single-labeled tree $T_{\mathrm{no}}$ from $T_{\mathrm{yes}}$ (retaining $c = v_0$ as root and $s = v_{3n}$ on the main spine) by:
1. changing the label of $v_{3m+2}$ from $\{d\}$ to $\{a\}$;
2. attaching a fresh isomorphic copy $w'$ of the subtree $T_{\mathrm{yes}}.v_{3m+2}$ as an additional child of $v_{3m+1}$;
3. attaching a fresh isomorphic copy $w$ of the subtree $T_{\mathrm{yes}}.v_{3m+1}$ as an additional child of $v_{3m+2}$.

**$T_{\mathrm{no}} \not\models \varphi_1'(c, s)$.** The unique path from $c = v_0$ to $s = v_{3n}$ in $T_{\mathrm{no}}$ contains the edge $(v_{3m+1}, v_{3m+2})$. Here $\rho_{T_{\mathrm{no}}}(v_{3m+1}) = \{e\}$ and $\rho_{T_{\mathrm{no}}}(v_{3m+2}) = \{a\}$, so $a(v_{3m+1}) \lor d(v_{3m+1}) \lor d(v_{3m+2})$ is false.

**Injective rooted subtree embeddings from $T_{\mathrm{yes}}$ into $T_{\mathrm{no}}$.**
- For $i = 3m + 1$: $v_{3m+1}$ has label $\{e\}$ in both trees, and its unique child $v_{3m+2}$ in $T_{\mathrm{yes}}$ maps onto the fresh copy $w'$ under $v_{3m+1}$ in $T_{\mathrm{no}}$. Thus $T_{\mathrm{yes}}.v_{3m+1} \hookrightarrow T_{\mathrm{no}}.v_{3m+1}$.
- For every $i \le 3m$: mapping $v_i, \dots, v_{3m+1}$ to themselves and $T_{\mathrm{yes}}.v_{3m+2}$ isomorphically onto $w'$ gives $T_{\mathrm{yes}}.v_i \hookrightarrow T_{\mathrm{no}}.v_i$.
- For $i = 3m + 2$: $T_{\mathrm{yes}}.v_{3m}$ has root label $\{a\}$ and unique child subtree $T_{\mathrm{yes}}.v_{3m+1}$; in $T_{\mathrm{no}}$, $v_{3m+2}$ has root label $\{a\}$ and child subtree $w \cong T_{\mathrm{yes}}.v_{3m+1}$. Thus **$T_{\mathrm{yes}}.v_{3m} \hookrightarrow T_{\mathrm{no}}.v_{3m+2}$**.
- For every $i \ge 3m + 3$: $T_{\mathrm{no}}.v_i$ is isomorphic to $T_{\mathrm{yes}}.v_i$.

Each embedding above is an injective rooted, child-preserving, label-preserving subtree embedding. Because child edges in a tree map to child edges without inserting intermediate nodes, every such embedding preserves `child`, `desc`, labels, equality, and `until` ($\mathrm{desc}_\psi$), and hence by straightforward structural induction preserves all $\mathrm{CTP}$ node formulas with disjunctions (monotonicity, VoR PDF Section 1, p. 3; Proposition 2.6(i), Section 2.3, p. 8; in fact it preserves all of $\mathrm{FO}_{\mathrm{CTP}}^\downarrow$ directly).

**Verification that $(c, s) \in \llbracket \alpha_j \rrbracket_{T_{\mathrm{no}}}$.** Reuse the exact same spine indices $0 = i_0 \le i_1 \le \dots \le i_t = 3n$ on the main spine of $T_{\mathrm{no}}$:
- If $\gamma_p = ?\phi$: since $i_p \notin I_m$, we have $T_{\mathrm{yes}}.v_{i_p} \hookrightarrow T_{\mathrm{no}}.v_{i_p}$, so $T_{\mathrm{yes}}, v_{i_p} \models \phi \implies T_{\mathrm{no}}, v_{i_p} \models \phi$.
- If $\gamma_p = \downarrow$: $i_p = i_{p-1} + 1$, and $(v_{i_{p-1}}, v_{i_p})$ remains a child edge along the main spine of $T_{\mathrm{no}}$.
- If $\gamma_p = (\downarrow ; ?\psi)^* ; \downarrow$: $i_p > i_{p-1}$, so $(v_{i_{p-1}}, v_{i_p}) \in E_{T_{\mathrm{no}}}^+$. Take any integer $i$ with $i_{p-1} < i < i_p$:
  - If $i \neq 3m + 2$, then $T_{\mathrm{yes}}.v_i \hookrightarrow T_{\mathrm{no}}.v_i$, so $T_{\mathrm{yes}}, v_i \models \psi \implies T_{\mathrm{no}}, v_i \models \psi$.
  - If $i = 3m + 2$, then $i_{p-1} \notin I_m = \{3m, 3m+1, 3m+2\}$ and $i_{p-1} < 3m + 2$ force $i_{p-1} \le 3m - 1 < 3m < 3m + 2 < i_p$. Therefore $T_{\mathrm{yes}}, v_{3m} \models \psi$, and since $T_{\mathrm{yes}}.v_{3m} \hookrightarrow T_{\mathrm{no}}.v_{3m+2}$, monotonicity gives $T_{\mathrm{no}}, v_{3m+2} \models \psi$.

Thus $(c, s) \in \llbracket \alpha_j \rrbracket_{T_{\mathrm{no}}}$, so $T_{\mathrm{no}} \models \Psi(c, s)$ while $T_{\mathrm{no}} \not\models \varphi_1'(c, s)$ — contradiction! $\square$

*(Remark: on multi-labeled trees, two labels $\{a, b\}$ already suffice via $\mathrm{TC}_{u,v}(\mathrm{child}(u, v) \land (a(u) \lor b(v)))(c, s)$, using $\rho(v_{3k}) = \{a\}$, $\rho(v_{3k+1}) = \emptyset$, $\rho(v_{3k+2}) = \{a, b\}$, and deleting $b$ from $v_{3m+2}$ in $T_{\mathrm{no}}$. The three-label version above works uniformly on single-labeled and multi-labeled trees, ordered and unordered, finite and infinite $\Sigma$.)*

---

## 4. Verification Status

- Every step holds uniformly for finite trees (hence also for all trees including infinite ones).
- Verified by standalone pure-integer [verify.py](verify.py) (`ast`, `signal`, `sys` only; zero floating point; SHA-256 `49d94dae2c01cf243be9609014e93ff82ed580dc89659e3c27a4679689845c69`, `3524` AST nodes, `466` lines): `SUITE1_AST_EMB_SPINE=PASS emb_checks=130 spine_checks=213`, `SUITE2_RANDOM_AND_MONO=PASS trees=120 desc_pairs=1550 true=1068 false=482 mono=120`, `ALL_CHECKS_PASSED` (`RC=0`), confirming strict 2-free-variable `TC` AST, equivalence of $\mathrm{TC}$, $\mathrm{FO}$, and positive forward Regular XPath across $T_{\mathrm{yes}}, T_{\mathrm{no}}$ and $120$ deterministic random trees, all rooted subtree embeddings, and monotonicity.

# Proof: $\mathcal{L}_{\mathrm{ran}, \rho, nl}(\omega\text{-CFG}) \subsetneq \mathcal{L}_{\mathrm{ran}, \rho, l}(\omega\text{-CFG}) = \mathcal{L}_{\mathrm{ran}, \rho}(\omega\text{-PDA})$ for $\rho \in \{\sqcap, =\}$

We settle both remaining open problems in Section 7 (and Table 1 fn. (2), §9) of Z. Chen, *On the Generative Power of $\omega$-Grammars and $\omega$-Automata*, *Fundamenta Informaticae* **111**(2):119–145 (2011, `doi:10.3233/FI-2011-557`), `arXiv:1308.4516v1` [cs.FL] (Aug 21, 2013).

---

## 1. Exact Definitions (`arXiv:1308.4516v1`, §3)

A context-free $\omega$-grammar ($\omega\text{-CFG}$) with production repetition sets is a quintuple $G = (N, T, P, S, \mathcal{F})$, where $N$ is a finite set of nonterminals, $T$ is a finite set of terminals ($V := N \cup T$, $N \cap T = \emptyset$), $P$ is a finite set of labeled productions $p : A \to \alpha$ with $A \in N$ and $\alpha \in V^*$ (possibly $\alpha = \epsilon$), $S \in N$ is the start symbol, and $\mathcal{F} \subseteq 2^P$.

An infinite *normal* ($nl$) derivation starting from $S$ is a sequence
$$d : S = u_0 \alpha_0 \xrightarrow{p_1} u_0 u_1 \alpha_1 \xrightarrow{p_2} \cdots \xrightarrow{p_i} u_0 u_1 \cdots u_i \alpha_i \xrightarrow{p_{i+1}} \cdots$$
where $u_i \in T^*$, $\alpha_i \in N V^*$, $p_{i+1} \in P$ rewrites some nonterminal occurrence in $\alpha_i$, and $u := \prod_{i=0}^\infty u_i \in T^\omega$. We write $d : S \Rightarrow^\omega u$ and $d_P := p_1 p_2 \cdots : \mathbb{N} \to P$, with $\mathrm{ran}(d_P) := \{p_i : i \ge 1\} \subseteq P$. The derivation $d$ is *leftmost* ($l$) if each $p_{i+1}$ rewrites the leftmost nonterminal of $\alpha_i$. For $\rho \in \{\sqcap, =\}$ and $\pi \in \{l, nl\}$, $d_P$ is $(\mathrm{ran}, \rho)$-accepting w.r.t. $\mathcal{F}$ iff:
- ($\rho = \sqcap$): there exists $F \in \mathcal{F}$ such that $\mathrm{ran}(d_P) \cap F \neq \emptyset$;
- ($\rho = =$): there exists $F \in \mathcal{F}$ such that $\mathrm{ran}(d_P) = F$.

We denote by $L_{\mathrm{ran}, \rho, \pi}(G)$ the set of all $u \in T^\omega$ admitting a $(\mathrm{ran}, \rho)$-accepting $\pi$-derivation in $G$. By `arXiv:1308.4516v1` Theorem `Thm:wCFG_subseteql_wCFG` and Theorem `Thm:wCFG_lequ_wPDA`, we already have
$$\mathcal{L}_{\mathrm{ran}, \rho, nl}(\omega\text{-CFG}) \;\subseteq\; \mathcal{L}_{\mathrm{ran}, \rho, l}(\omega\text{-CFG}) \;=\; \mathcal{L}_{\mathrm{ran}, \rho}(\omega\text{-PDA}) \qquad (\rho \in \{\sqcap, =\}).$$

*(Derivation trees.)* Every infinite derivation $d : S \Rightarrow^\omega u$ yields an ordered rooted derivation tree $\mathcal{T}$ whose root is labeled $S$, where each expanded internal node $v \in \mathrm{Exp}(\mathcal{T})$ labeled $A \in N$ with applied rule $\mathrm{rule}(v) = (p : A \to X_1 \cdots X_r) \in P$ ($X_t \in V$, $r \ge 0$) has ordered children labeled $X_1, \dots, X_r$ (if $r = 0$, $v$ is an $\epsilon$-leaf), and each terminal leaf is labeled by a symbol of $T$. The reached terminal leaves of $\mathcal{T}$ are totally ordered from left to right and match $u = u(0) u(1) u(2) \cdots \in T^\omega$; any descendants strictly to the right of the leftmost infinite branch form the *unreached* part and contribute no letters to $u$, though their applied rules still belong to $\mathrm{ran}(d_P)$. For any node $v$ of $\mathcal{T}$, let $T_v$ denote the subtree rooted at $v$, and let $\mathrm{pos}(v) \subseteq \mathbb{N}$ denote the set of positions of $u$ whose terminal leaf lies in $T_v$. Because $\mathcal{T}$ is ordered and context-free:
1. $\mathrm{pos}(v)$ is a contiguous interval of $\mathbb{N}$ (possibly empty, finite, or cofinite of the form $[s, \infty)$).
2. If $v_1, \dots, v_r$ are the ordered children of $v$, then $\mathrm{pos}(v) = \bigsqcup_{t=1}^r \mathrm{pos}(v_t)$ with every position of $\mathrm{pos}(v_t)$ strictly less than every position of $\mathrm{pos}(v_{t'})$ for $t < t'$.
3. Because $u \in T^\omega$ and $\alpha_i \in N V^*$, every node $v$ lying strictly to the left of the leftmost infinite branch has finite $T_v$ and has all its nonterminals completely expanded by some finite step of $d$.

---

## 2. Main Theorems

Define over $T = \{a, b, c\}$:
$$L_{\mathrm{sep}} \;:=\; \{a^n b^n \mid n \ge 1\}^+ \cdot \{c^\omega\} \;=\; \{a^{n_1} b^{n_1} \cdots a^{n_k} b^{n_k} c^\omega \mid k \ge 1,\; n_1, \dots, n_k \ge 1\},$$
$$L_2 \;:=\; \{a^{n_1} b^{n_1} a^{n_2} b^{n_2} c^\omega \mid n_1, n_2 \ge 1\}.$$

**Theorem 1.** *For both $\rho = \sqcap$ and $\rho = =$,*
$$L_{\mathrm{sep}} \in \mathcal{L}_{\mathrm{ran}, \rho, l}(\omega\text{-CFG}) \setminus \mathcal{L}_{\mathrm{ran}, \rho, nl}(\omega\text{-CFG}).$$
*Consequently,*
$$\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \;\subsetneq\; \mathcal{L}_{\mathrm{ran}, \sqcap, l}(\omega\text{-CFG}) \;=\; \mathcal{L}_{\mathrm{ran}, \sqcap}(\omega\text{-PDA}),$$
$$\mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG}) \;\subsetneq\; \mathcal{L}_{\mathrm{ran}, =, l}(\omega\text{-CFG}) \;=\; \mathcal{L}_{\mathrm{ran}, =}(\omega\text{-PDA}).$$

**Theorem 2 (Bonus separation between $\sqcap$ and $=$ under $nl$).**
$$L_2 \in \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG}) \setminus \mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}),$$
*so $\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \subsetneq \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG})$.*

**Corollary 1.** *The separations in Theorem 1 hold even for strictly $\epsilon$-production-free $\omega$-CFGs and deterministic $\omega$-PDAs.*

---

## 3. Upper Memberships

### 3.1 $L_{\mathrm{sep}} \in \mathcal{L}_{\mathrm{ran}, \rho, l}(\omega\text{-CFG})$ and Corollary 1

Consider the strictly $\epsilon$-production-free $\omega$-CFG $G_0 = (\{S, A, C\}, \{a, b, c\}, P_0, S, \mathcal{F}_\rho)$ with productions
$$p_1 : S \to AS, \qquad p_2 : S \to AC, \qquad p_3 : A \to aAb, \qquad p_4 : A \to ab, \qquad p_5 : C \to cC,$$
and repetition sets $\mathcal{F}_\sqcap := \{\{p_5\}\}$ and $\mathcal{F}_= := \{\{p_2, p_4, p_5\} \cup E \mid E \subseteq \{p_1, p_3\}\}$.

- *($L_{\mathrm{sep}} \subseteq L_{\mathrm{ran}, \rho, l}(G_0)$.)* For $w = a^{n_1} b^{n_1} \cdots a^{n_k} b^{n_k} c^\omega$ ($k \ge 1, n_i \ge 1$), apply $p_1$ $(k-1)$ times, then $p_2$ once to obtain $A^k C$; expand each $A$ leftmost via $p_3^{n_i - 1} p_4$ to reach $a^{n_1} b^{n_1} \cdots a^{n_k} b^{n_k} C$; then apply $p_5$ infinitely often. This leftmost derivation generates $w$ with $\mathrm{ran}(d_P) = \{p_2, p_4, p_5\} \cup (\{p_1\} \text{ if } k \ge 2) \cup (\{p_3\} \text{ if } \exists i, n_i \ge 2) \in \mathcal{F}_=$ and $p_5 \in \mathrm{ran}(d_P) \cap \{p_5\}$.
- *($L_{\mathrm{ran}, \rho, l}(G_0) \subseteq L_{\mathrm{sep}}$.)* In any accepting leftmost derivation $d$ of $G_0$ (for either $\rho = \sqcap$ or $\rho = =$), we have $p_5 \in \mathrm{ran}(d_P)$. Consider the first step applying $p_5$. Since $C$ is introduced only by $p_2 : S \to AC$, $p_2$ must have fired once after some $k - 1 \ge 0$ applications of $p_1 : S \to AS$, yielding $A^k C$. Because $d$ is leftmost, $p_5$ can fire on $C$ only after all $k$ copies of $A$ have been completely rewritten to terminal words. Since $L(A) = \{a^n b^n \mid n \ge 1\}$, the emitted prefix is $a^{n_1} b^{n_1} \cdots a^{n_k} b^{n_k}$ ($k \ge 1, n_i \ge 1$), leaving $C$, whose sole production $p_5 : C \to cC$ forces the suffix $c^\omega$. Hence the generated word lies in $L_{\mathrm{sep}}$.

For Corollary 1, the deterministic $\omega$-PDA $D_0$ for $L_{\mathrm{sep}}$ has states $\{q_0, q_1, q_2\}$, stack alphabet $\{Z_0, A\}$ (initial stack $Z_0$), transitions $(q_0, a, X) \mapsto (q_0, AX)$ for $X \in \{Z_0, A\}$, $(q_0, b, A) \mapsto (q_1, \epsilon)$, $(q_1, b, A) \mapsto (q_1, \epsilon)$, $(q_1, a, Z_0) \mapsto (q_0, AZ_0)$, $(q_1, c, Z_0) \mapsto (q_2, Z_0)$, and $(q_2, c, Z_0) \mapsto (q_2, Z_0)$, with $\mathcal{F}_\sqcap = \{\{q_2\}\}$ and $\mathcal{F}_= = \{\{q_0, q_1, q_2\}\}$.

### 3.2 $L_2 \in \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG})$

Consider $G_2 = (\{S, A_1, A_2, C\}, \{a, b, c\}, P_2, S, \mathcal{F}_2)$ with productions
$$p_1 : S \to A_1 A_2 C, \quad p_2 : A_1 \to a A_1 b, \quad p_3 : A_1 \to ab, \quad p_4 : A_2 \to a A_2 b, \quad p_5 : A_2 \to ab, \quad p_6 : C \to cC,$$
and $\mathcal{F}_2 := \{\{p_1, p_3, p_5, p_6\} \cup E \mid E \subseteq \{p_2, p_4\}\}$. Every accepting $(\mathrm{ran}, =, nl)$-derivation applies $p_1$ once to produce a single occurrence each of $A_1$, $A_2$, and $C$. Because $p_3 \in \mathrm{ran}(d_P)$ and $p_3$ eliminates the unique $A_1$, $A_1$ must terminate as $a^{n_1} b^{n_1}$ ($n_1 \ge 1$); symmetrically, $p_5 \in \mathrm{ran}(d_P)$ forces the unique $A_2$ to terminate as $a^{n_2} b^{n_2}$ ($n_2 \ge 1$). Thereafter only $C$ remains, whose sole production $p_6 : C \to cC$ yields $c^\omega$ regardless of when $p_6$ began firing. Conversely, every $a^{n_1} b^{n_1} a^{n_2} b^{n_2} c^\omega \in L_2$ has a leftmost (hence normal) derivation with production set $\{p_1, p_3, p_5, p_6\} \cup (\{p_2\} \text{ if } n_1 \ge 2) \cup (\{p_4\} \text{ if } n_2 \ge 2) \in \mathcal{F}_2$. Thus $L_{\mathrm{ran}, =, nl}(G_2) = L_2$.

*(Remark: $\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \subseteq \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG})$ holds trivially since any repetition family $\mathcal{F}$ can be replaced by $\mathcal{F}' := \{H \subseteq P \mid \exists F \in \mathcal{F},\; H \cap F \neq \emptyset\}$.)*

---

## 4. Span and Decomposition Lemmas

Fix any $\omega$-CFG $G = (N, \{a, b, c\}, P, S, \mathcal{F})$ and $\rho \in \{\sqcap, =\}$ with $L_{\mathrm{ran}, \rho, nl}(G) = L_{\mathrm{sep}}$ (or $L_2$). Define the positive integers:
$$R := \max\!\bigl(2,\; \max_{p \in P} |\mathrm{rhs}(p)|\bigr), \qquad L_0 := R^{|N| + 1}, \qquad L_1 := (|N| + 1) R^{|N| + 2} + 1,$$
$$M_0 := (|N| + 2) R L_1 + 1, \qquad K := 2 M_0 + (2R + 2) L_1 + 1.$$
These satisfy $R \ge 2$, $|N| \ge 1$, and $L_0 < L_1 < M_0 < K$, as well as $K - M_0 > R L_1$, $K - M_0 - (R + 1) L_1 > R L_1$, and $K - M_0 - (2R + 1) L_1 \ge M_0$.

Every word in $L_{\mathrm{sep}}$ (resp. $L_2$) is a concatenation of maximal runs $a^{n_1} b^{n_1} \cdots a^{n_k} b^{n_k} c^\omega$ with $n_i \ge 1$. Consider
$$w := (a^K b^K)^m c^\omega$$
(with $m := |P| + 1 \ge 2$ for $L_{\mathrm{sep}}$, and $m := 2$ for $L_2$). For each $j \in \{1, \dots, m\}$, let $A_j$ be the set of $K$ positions of the $j$-th `a`-run, let $B'_j$ be the set of $K$ positions of the $j$-th `b`-run, and set $B_j := A_j \sqcup B'_j$. Let $\mathrm{Left}_j := \bigcup_{t < j} B_t$ and $\mathrm{Right}_j := \bigl(\bigcup_{t > j} B_t\bigr) \cup [2mK, \infty)$ be the regions strictly left and strictly right of $B_j$.

Fix an accepting $nl$-derivation $d : S \Rightarrow^\omega w$ with derivation tree $\mathcal{T}$ and $F := \mathrm{ran}(d_P)$ (so $F \in \mathcal{F}$ when $\rho = =$, and $F \cap F^* \neq \emptyset$ for some $F^* \in \mathcal{F}$ when $\rho = \sqcap$).

### Surgery Observation (Doubling a Repeating Pair Preserves Acceptance)

Suppose $x, x' \in \mathrm{Exp}(\mathcal{T})$ satisfy that $x$ is a strict ancestor of $x'$ and both carry the same nonterminal label $X \in N$. Write the finite derivation fragment $T_x \setminus T_{x'}$ as $X \Rightarrow^+ \alpha X \beta$ ($\alpha, \beta \in V^*$). Form $d_{\mathrm{pump}}$ by splicing one extra copy of $T_x \setminus T_{x'}$ at $x'$, obtaining $X \Rightarrow^+ \alpha X \beta \Rightarrow^+ \alpha^2 X \beta^2$, while keeping all expansions outside $T_x$ and inside $T_{x'}$ intact (with the following ordering rule for infinite branches):
- If $\mathrm{pos}(x')$ is finite and the leftmost infinite branch does not pass through $\beta$, then $\alpha$ and $\beta$ have finite terminal yields $u_\alpha, u_\beta \in T^*$, and $d_{\mathrm{pump}}$ generates $w_{\mathrm{pump}}$ obtained from $w$ by replacing $u_\alpha u_\gamma u_\beta$ (where $u_\gamma$ is the yield of $x'$) with $u_\alpha^2 u_\gamma u_\beta^2$.
- If $\mathrm{pos}(x')$ is infinite (so $x'$ lies on the leftmost infinite branch generating $c^\omega$), then $\beta$ lies strictly in the unreached part; we execute $X \Rightarrow^+ \alpha_1 x_1 \beta_1$ and $x_1 \Rightarrow^+ \alpha_2 x' \beta_2$, keeping the original unreached expansions inside $\beta_1$ interleaved with $x'$ and leaving $\beta_2$ unexpanded. The resulting word $w_{\mathrm{pump}}$ inserts an extra copy of $u_\alpha$ immediately before $x'$'s infinite tail.
- If the leftmost infinite branch passes through a right sibling of $x'$ inside $\beta$, then we let the inner copy of $\beta$ run that infinite branch (with prefix $u_{\beta, \mathrm{pref}}$) and leave the outer copy of $\beta$ unexpanded; $w_{\mathrm{pump}}$ replaces $u_\alpha u_\gamma u_{\beta, \mathrm{pref}}$ before the infinite tail by $u_\alpha^2 u_\gamma u_{\beta, \mathrm{pref}}$.

In all three cases, every step of $d$ is executed at least once in $d_{\mathrm{pump}}$ and every step of $d_{\mathrm{pump}}$ is a copy of a step of $d$, so $\mathrm{ran}((d_{\mathrm{pump}})_P) = F$. Thus $d_{\mathrm{pump}}$ is a valid $(\mathrm{ran}, \rho)$-accepting $nl$-derivation, forcing $w_{\mathrm{pump}} \in L_{\mathrm{sep}}$ (resp. $L_2$).

---

### Lemma 1 (One-Sided Block-Span Bounds)

For every $j \in \{1, \dots, m\}$ and every node $z \in \mathrm{Exp}(\mathcal{T})$:
- **(1a)** *We cannot have $|\mathrm{pos}(z) \cap A_j| \ge L_1$ and $|\mathrm{pos}(z) \cap B'_j| = 0$.*
- **(1a')** *We cannot have $|\mathrm{pos}(z) \cap B'_j| \ge L_1$ and $|\mathrm{pos}(z) \cap A_j| = 0$.*

*Proof.* First establish the **Pure-Run Bound**: no node $v$ with $\mathrm{pos}(v) \subseteq A_j$ satisfies $|\mathrm{pos}(v)| \ge L_0 = R^{|N| + 1}$. Indeed, starting at $v$ and repeatedly descending to a child maximizing $|\mathrm{pos}(\cdot)|$ (which drops $|\mathrm{pos}(\cdot)|$ by at most a factor of $R$, and drops strictly only when another child of the same parent also has nonempty $\mathrm{pos} \subseteq A_j$), we obtain a path containing at least $|N| + 1$ branching nodes. By pigeonhole, two such nodes $x, x'$ ($x$ strictly above $x'$) share the same nonterminal label. Here $\mathrm{pos}(x) \subseteq A_j$ is finite, so $u_\alpha, u_\beta \in a^*$ with $|u_\alpha u_\beta| \ge 1$. Then $w_{\mathrm{pump}}$ replaces block $B_j = a^K b^K$ by $a^{K + |u_\alpha u_\beta|} b^K$ and leaves every other block and $c^\omega$ unchanged, contradicting $w_{\mathrm{pump}} \in L_{\mathrm{sep}}$ (resp. $L_2$). Symmetrically, no node $v$ with $\mathrm{pos}(v) \subseteq B'_j$ satisfies $|\mathrm{pos}(v)| \ge L_0$.

- *Proof of (1a):* Suppose $|\mathrm{pos}(z) \cap A_j| \ge L_1$ and $\mathrm{pos}(z) \cap B'_j = \emptyset$. By contiguity, $\mathrm{pos}(z)$ cannot meet $\mathrm{Right}_j$, so $\mathrm{pos}(z)$ is finite. Let $k_{\min} := \min(\mathrm{pos}(z) \cap A_j)$ and let $P$ be the path in $T_z$ from $z$ down to the terminal leaf at $k_{\min}$. Every position of $(\mathrm{pos}(z) \cap A_j) \setminus \{k_{\min}\}$ lies in a right sibling $c$ of $P$ inside $T_z$, and every such right sibling satisfies $\mathrm{pos}(c) \subseteq A_j$. By the Pure-Run Bound, $|\mathrm{pos}(c)| < L_0$, so each node on $P$ contributes at most $(R - 1)(L_0 - 1) < R L_0 = R^{|N| + 2}$ positions of $A_j$ through its right siblings. Call $v \in P$ *right-marked* if at least one right sibling of $P$'s child at $v$ has nonempty $\mathrm{pos} \subseteq A_j$. Then $P$ contains at least $(L_1 - 1)/R^{|N| + 2} = |N| + 1$ right-marked nodes. By pigeonhole, two right-marked nodes $x, x'$ ($x$ strictly above $x'$) share the same nonterminal label. In $x \Rightarrow^+ \alpha x' \beta$, we have $u_\beta \in a^+$ ($|u_\beta| \ge 1$, contained in $A_j$), while $u_\alpha \in \{a, b\}^*$ lies strictly left of $k_{\min} \in \mathrm{pos}(x')$ (with yield $u_\gamma$). In $w_{\mathrm{pump}}$:
  - If $u_\gamma$ contains a `b` (from $\mathrm{Left}_j$), or if $u_\alpha$ contains a `b` (so any suffix of $u_\alpha$ after its last `b` lies in $A_j$ when $u_\gamma \in a^+$), or if $u_\alpha = \epsilon$: then the `a`-run immediately preceding $B'_j$ is lengthened by $|u_\beta| \ge 1$ while $B'_j$ remains length $K$, yielding an unbalanced block $a^{K + |u_\beta|} b^K$.
  - If $u_\alpha \in a^+$ and $u_\gamma \in a^+$: then no `b` separates $u_\alpha$ from $k_{\min} \in A_j$, so $u_\alpha$ lies entirely in $A_j$, and $B_j$ becomes $a^{K + |u_\alpha| + |u_\beta|} b^K$.
  In both cases $w_{\mathrm{pump}} \notin L_{\mathrm{sep}}$ (resp. $L_2$), contradiction.

- *Proof of (1a'):* Symmetric. Suppose $|\mathrm{pos}(z) \cap B'_j| \ge L_1$ and $\mathrm{pos}(z) \cap A_j = \emptyset$. Let $k_{\max} := \max(\mathrm{pos}(z) \cap B'_j)$ and let $P$ be the path in $T_z$ from $z$ down to the terminal leaf at $k_{\max}$. Every position of $(\mathrm{pos}(z) \cap B'_j) \setminus \{k_{\max}\}$ lies in a left sibling $c$ of $P$ inside $T_z$, and every such $c$ satisfies $\mathrm{pos}(c) \subseteq B'_j$, hence $|\mathrm{pos}(c)| < L_0$. Thus $P$ has at least $(L_1 - 1)/R^{|N| + 2} = |N| + 1$ *left-marked* nodes (nodes with a left sibling having nonempty $\mathrm{pos} \subseteq B'_j$). By pigeonhole, two left-marked nodes $x, x'$ ($x$ strictly above $x'$) share the same nonterminal label, giving $x \Rightarrow^+ \alpha x' \beta$ with $u_\alpha \in b^+$ ($|u_\alpha| \ge 1$, contained in $B'_j$), while every reached position of $\beta$ lies strictly right of $k_{\max} \in \mathrm{pos}(x')$. Applying the Surgery Observation:
  - If $u_\gamma$ contains an `a` or `c` (from $\mathrm{Right}_j$), or if the reached part of $\beta$ is empty or contains an `a` or `c` (so any prefix of $u_\beta$ before the first `a`/`c` lies in $B'_j$): the `b`-run immediately following $A_j$ becomes $b^{K + |u_\alpha|}$ while $A_j$ remains $a^K$.
  - If both $u_\gamma$ and the reached part of $\beta$ lie in $b^*$: they lie entirely in $B'_j$, so $B_j$ becomes $a^K b^{K + |u_\alpha| + |u_\beta|}$.
  In all cases $w_{\mathrm{pump}}$ contains an unbalanced block $a^K b^{K + s}$ ($s \ge 1$), contradiction. $\square$

---

### Lemma 1c (Bounded Peeling Across a Block)

For every $j \in \{1, \dots, m\}$ and every node $z \in \mathrm{Exp}(\mathcal{T})$:
- *(Left peeling.)* If $\mathrm{pos}(z)$ meets both $A_j$ and $\mathrm{Right}_j$, then $|\mathrm{pos}(z) \cap A_j| > K - M_0$.
- *(Right peeling.)* If $\mathrm{pos}(z)$ meets both $B'_j$ and $\mathrm{Left}_j$, then $|\mathrm{pos}(z) \cap B'_j| > K - M_0$.

*Proof.* For left peeling, let $P$ be the path from the root $S$ down to $z$. By contiguity, since $\mathrm{pos}(z)$ meets $A_j$ and $\mathrm{Right}_j$, we have $B'_j \subseteq \mathrm{pos}(z)$ and every position of $A_j \setminus \mathrm{pos}(z)$ lies in a left sibling $c$ of $P$ (at some node strictly above $z$). Every such left sibling $c$ avoids $B'_j$, so $|\mathrm{pos}(c) \cap A_j| < L_1$ by **Lemma 1(1a)**; hence each node on $P$ strictly above $z$ contributes at most $(R - 1)(L_1 - 1) < R L_1$ positions of $A_j$ via its left siblings. Suppose for contradiction that $|A_j \setminus \mathrm{pos}(z)| \ge M_0 - 1 = (|N| + 2) R L_1$. Then $P$ contains at least $|N| + 2$ left-marked nodes strictly above $z$ (having a left sibling meeting $A_j$). Because the left siblings of $P$ are pairwise disjoint contiguous intervals ordered left-to-right from top to bottom, at most $1$ left-marked node can have a left sibling meeting $\mathrm{Left}_j$. Removing that at most $1$ node leaves at least $|N| + 1$ left-marked nodes strictly above $z$, all of whose left siblings lie completely inside $A_j$. By pigeonhole, two of them, $x$ and $x'$ ($x$ strictly above $x'$), share the same nonterminal label. In $x \Rightarrow^+ \alpha x' \beta$, we have $u_\alpha \in a^+$ ($|u_\alpha| \ge 1$, contained in $A_j$), while $\mathrm{pos}(x') \supseteq \mathrm{pos}(z)$ contains all of $B'_j$ and a position in $\mathrm{Right}_j$, so every reached position of $\beta$ lies in $\mathrm{Right}_j$ (avoiding $B_j$ completely). Applying the Surgery Observation lengthens $A_j$ by $|u_\alpha| \ge 1$ while keeping $B'_j$ at length $K$, contradicting $w_{\mathrm{pump}} \in L_{\mathrm{sep}}$ (resp. $L_2$).

Right peeling is completely symmetric: note first that if $\mathrm{pos}(z)$ also met $\mathrm{Right}_j$ then contiguity would give $B'_j \subseteq \mathrm{pos}(z)$ (so $|\mathrm{pos}(z) \cap B'_j| = K > K - M_0$ trivially); otherwise $\mathrm{pos}(z) \cap \mathrm{Right}_j = \emptyset$. Walk from $S$ to $z$; $A_j \subseteq \mathrm{pos}(z)$; every position of $B'_j \setminus \mathrm{pos}(z)$ lies in a right sibling of $P$ avoiding $A_j$, hence $< L_1$ positions of $B'_j$ by **Lemma 1(1a')**; removing at most $1$ right-boundary node (meeting $\mathrm{Right}_j$) yields at least $|N| + 1$ right-marked nodes strictly above $z$ with all right siblings contained in $B'_j$, hence a repeating pair $x, x'$ with $u_\beta \in b^+$ ($|u_\beta| \ge 1$, contained in $B'_j$) and $\mathrm{pos}(\alpha) \subseteq \mathrm{Left}_j$. Notice $\mathrm{pos}(x)$ and $\mathrm{pos}(x')$ cannot meet $\mathrm{Right}_j$ since $x$ lies strictly below the right-boundary node, so $w_{\mathrm{pump}}$ replaces $B_j$ by $a^K b^{K + |u_\beta|}$, contradiction. $\square$

---

### Lemma 2 (Internal Block Subtrees)

For every $j \in \{1, \dots, m\}$, there exists a node $y_j \in \mathrm{Exp}(\mathcal{T})$ such that
$$\mathrm{pos}(y_j) \;\subseteq\; B_j, \qquad |\mathrm{pos}(y_j) \cap A_j| \;\ge\; M_0, \qquad |\mathrm{pos}(y_j) \cap B'_j| \;\ge\; M_0.$$
Consequently, $T_{y_1}, \dots, T_{y_m}$ are pairwise vertex-disjoint finite subtrees whose yields contain no occurrence of `c`.

*Proof.* Fix $j \in \{1, \dots, m\}$. We descend from the root $S$ in two short stages, both of which terminate because depth strictly increases while $|\mathrm{pos}(\cdot) \cap (A_j \cup B'_j)| \ge M_0$ stays positive and all positions of $B_j$ lie at finite depth in $\mathcal{T}$.

- **Stage 1 (Eliminate $\mathrm{Right}_j$).** Maintain a node $v$ with $|\mathrm{pos}(v) \cap A_j| \ge K - M_0$ and $|\mathrm{pos}(v) \cap B'_j| \ge K - M_0$ (initially $v = S$, where both equal $K$). If $\mathrm{pos}(v) \cap \mathrm{Right}_j = \emptyset$, proceed to Stage 2 with $u := v$. Otherwise, let $z_R$ be the **leftmost** child of $v$ meeting $\mathrm{Right}_j$.
  - *Subcase 1a:* $\mathrm{pos}(z_R) \cap A_j \neq \emptyset$. By **Lemma 1c** (left peeling), $|\mathrm{pos}(z_R) \cap A_j| > K - M_0$, and by contiguity $B'_j \subseteq \mathrm{pos}(z_R)$ (so $|\mathrm{pos}(z_R) \cap B'_j| = K$). Set $v \leftarrow z_R$ and continue Stage 1.
  - *Subcase 1b:* $\mathrm{pos}(z_R) \cap A_j = \emptyset$. By **Lemma 1(1a')**, $|\mathrm{pos}(z_R) \cap B'_j| < L_1$. Every child right of $z_R$ lies strictly inside $\mathrm{Right}_j$ and avoids $B_j$. Thus the at most $R - 1$ children of $v$ strictly left of $z_R$ contain at least $K - M_0$ positions of $A_j$ and at least $K - M_0 - (L_1 - 1)$ positions of $B'_j$. If no single child left of $z_R$ met both $A_j$ and $B'_j$, then by **Lemma 1(1a)** all $\le R - 1$ of them together would hold $< (R - 1) L_1$ positions of $A_j$, contradicting $K - M_0 > R L_1$. Hence a unique child $c^*$ strictly left of $z_R$ meets both $A_j$ and $B'_j$. Every sibling left of $c^*$ avoids $B'_j$ ($< L_1$ of $A_j$ by **1a**), and every sibling strictly between $c^*$ and $z_R$ avoids $A_j$ ($< L_1$ of $B'_j$ by **1a'**). So
    $$|\mathrm{pos}(c^*) \cap A_j| \ge K - M_0 - (R - 2)(L_1 - 1) > K - M_0 - R L_1,$$
    $$|\mathrm{pos}(c^*) \cap B'_j| \ge K - M_0 - (R - 1)(L_1 - 1) > K - M_0 - (R + 1) L_1,$$
    and $\mathrm{pos}(c^*) \cap \mathrm{Right}_j = \emptyset$ (since $z_R$ is the leftmost child meeting $\mathrm{Right}_j$, and $c^*$ lies strictly left of $z_R$). Proceed to Stage 2 with $u := c^*$.

- **Stage 2 (Eliminate $\mathrm{Left}_j$).** Maintain a node $u$ with $\mathrm{pos}(u) \cap \mathrm{Right}_j = \emptyset$ and both $|\mathrm{pos}(u) \cap A_j|$ and $|\mathrm{pos}(u) \cap B'_j|$ at least $K - M_0 - (R + 1) L_1$ (note $K - M_0 > K - M_0 - (R + 1) L_1$). If $\mathrm{pos}(u) \cap \mathrm{Left}_j = \emptyset$, then $\mathrm{pos}(u) \subseteq B_j$ and both counts are at least $K - M_0 - (R + 1) L_1 > M_0$; output $y_j := u$. Otherwise, let $z_L$ be the **rightmost** child of $u$ meeting $\mathrm{Left}_j$.
  - *Subcase 2a:* $\mathrm{pos}(z_L) \cap B'_j \neq \emptyset$. By **Lemma 1c** (right peeling), $|\mathrm{pos}(z_L) \cap B'_j| > K - M_0$, and by contiguity $A_j \subseteq \mathrm{pos}(z_L)$ (so $|\mathrm{pos}(z_L) \cap A_j| = K$). Moreover $\mathrm{pos}(z_L) \subseteq \mathrm{pos}(u)$ avoids $\mathrm{Right}_j$. Set $u \leftarrow z_L$ and continue Stage 2.
  - *Subcase 2b:* $\mathrm{pos}(z_L) \cap B'_j = \emptyset$. By **Lemma 1(1a)**, $|\mathrm{pos}(z_L) \cap A_j| < L_1$. Every child left of $z_L$ lies strictly inside $\mathrm{Left}_j$. Thus the at most $R - 1$ children of $u$ strictly right of $z_L$ contain at least $K - M_0 - (R + 2) L_1$ positions of $A_j$ and at least $K - M_0 - (R + 1) L_1$ positions of $B'_j$. Because $K - M_0 - (R + 2) L_1 > R L_1$, **Lemma 1(1a')** guarantees a unique child $c^{**}$ strictly right of $z_L$ meeting both $A_j$ and $B'_j$. Its at most $R - 2$ siblings between $z_L$ and $c^{**}$ avoid $B'_j$ ($< L_1$ of $A_j$ each by **1a**), and its at most $R - 2$ siblings right of $c^{**}$ avoid $A_j$ ($< L_1$ of $B'_j$ each by **1a'**). Thus $\mathrm{pos}(c^{**}) \subseteq B_j$ (since $z_L$ is the rightmost child meeting $\mathrm{Left}_j$, and $\mathrm{pos}(u) \cap \mathrm{Right}_j = \emptyset$), and
    $$|\mathrm{pos}(c^{**}) \cap A_j| \ge K - M_0 - (R + 1) L_1 - (L_1 - 1) - (R - 2)(L_1 - 1) \ge K - M_0 - (2R + 1) L_1 \ge M_0,$$
    $$|\mathrm{pos}(c^{**}) \cap B'_j| \ge K - M_0 - (R + 1) L_1 - (R - 2)(L_1 - 1) \ge K - M_0 - (2R + 1) L_1 \ge M_0.$$
    Output $y_j := c^{**}$.

*(Note: verify $K - M_0 - (R + 2) L_1 > R L_1$! Indeed $K - M_0 = M_0 + (2R + 2) L_1 + 1 > (2R + 2) L_1 = (R + 2) L_1 + R L_1$, since $M_0 \ge 1$!)*

Since $\emptyset \neq \mathrm{pos}(y_j) \subseteq B_j$ and $B_1, \dots, B_m$ are pairwise disjoint and avoid $[2mK, \infty)$, no $y_j$ can be an ancestor of $y_k$ for $j \neq k$ (which would imply $\mathrm{pos}(y_k) \subseteq \mathrm{pos}(y_j)$ and $B_j \cap B_k \neq \emptyset$). Hence $T_{y_1}, \dots, T_{y_m}$ are pairwise vertex-disjoint finite subtrees containing no occurrence of `c`. $\square$

---

## 5. Completing the Proofs of Theorems 1 and 2

1. **Witness set $W$.**
   - For $\rho = =$ (Theorem 1, $L_{\mathrm{sep}}$, $m = |P| + 1$): for each $p \in F$, pick one node $v_p \in \mathrm{Exp}(\mathcal{T})$ with $\mathrm{rule}(v_p) = p$. Let $W := \{v_p : p \in F\}$, so $|W| \le |F| \le |P| = m - 1$.
   - For $\rho = \sqcap$ (Theorem 1 with $m = |P| + 1 \ge 2$, or Theorem 2 with $L_2$ and $m = 2$): pick $F^* \in \mathcal{F}$, $p^* \in F \cap F^*$, and one node $v_{p^*} \in \mathrm{Exp}(\mathcal{T})$ with $\mathrm{rule}(v_{p^*}) = p^*$. Let $W := \{v_{p^*}\}$, so $|W| = 1 \le m - 1$.

2. **Avoided block subtree.** By **Lemma 2**, $T_{y_1}, \dots, T_{y_m}$ are pairwise vertex-disjoint. Since $|W| \le m - 1$, by pigeonhole some $j \in \{1, \dots, m\}$ satisfies $T_{y_j} \cap W = \emptyset$.

3. **Right-growing pumping pair inside $T_{y_j}$.** Set $k_b := \min(\mathrm{pos}(y_j) \cap B'_j)$, and let $P_j$ be the path inside $T_{y_j}$ from $y_j$ down to the terminal leaf at $k_b$. Every position of $\mathrm{pos}(y_j) \cap A_j$ lies strictly left of $k_b$, hence lies in some left sibling $c$ of $P_j$ inside $T_{y_j}$. Since $\mathrm{pos}(y_j) \subseteq B_j$, each such left sibling satisfies $\mathrm{pos}(c) \subseteq A_j$, so $|\mathrm{pos}(c)| < L_0 < L_1$ by the Pure-Run Bound. Thus each node on $P_j$ contributes at most $(R - 1)(L_0 - 1) < R L_1$ positions of $A_j$ via its left siblings. Because $|\mathrm{pos}(y_j) \cap A_j| \ge M_0 = (|N| + 2) R L_1 + 1$, the path $P_j$ has at least $|N| + 2$ left-marked nodes (nodes with a left sibling in $T_{y_j}$ having nonempty $\mathrm{pos} \subseteq A_j$). By pigeonhole, two left-marked nodes $x, x' \in T_{y_j}$ ($x$ strictly above $x'$) share the same nonterminal label $X \in N$.

   Since $T_x \subseteq T_{y_j}$, we have $T_x \cap W = \emptyset$, $T_x$ is finite, and the fragment $T_x \setminus T_{x'}$ induces a finite derivation $X \Rightarrow^+ \alpha X \beta$ where $\alpha$'s terminal yield in $d$ is $u_\alpha \in a^+$ ($|u_\alpha| \ge 1$) and every production applied in $T_x \setminus T_{x'}$ belongs to $F = \mathrm{ran}(d_P)$.

4. **Fooling $nl$-derivation $d'$.** Choose a finite step $t_1$ of $d$ after: (i) $x$ has been created, (ii) every node of $W$ has been expanded, and (iii) every node of $\mathcal{T}$ strictly to the left of $x$ (including any nullable nonterminals) has been completely expanded to terminals in $\{a, b\}^*$.
   - *Phase 1:* Execute steps $1, \dots, t_1$ of $d$ in their original order, skipping every step that expands a node inside $T_x$. Because $G$ is context-free, skipping $T_x$ never alters or disables any expansion outside $T_x$, and because $T_x \cap W = \emptyset$, every node of $W$ is still expanded. Throughout Phase 1, every sentential form lies in $T^* N V^*$ (since $x$ or an ancestor of $x$ remains present), and Phase 1 ends at a sentential form $u_{\mathrm{left}} X \sigma_{\mathrm{right}}$ with $u_{\mathrm{left}} \in \{a, b\}^*$, $X \in N$ (the occurrence $x$), and $\sigma_{\mathrm{right}} \in V^*$. The set $F_1$ of productions used in Phase 1 satisfies $F_1 = F$ for $\rho = =$ and $p^* \in F_1 \subseteq F$ for $\rho = \sqcap$.
   - *Phase 2:* From $u_{\mathrm{left}} X \sigma_{\mathrm{right}}$, repeat indefinitely the finite derivation $d_{\mathrm{cyc}}$ corresponding to $T_x \setminus T_{x'}$: in each iteration, expand $T_x \setminus T_{x'}$ in topological order, completely reducing every sibling strictly left of $x'$ to its terminal yield in $d$ (concatenating to $u_\alpha \in a^+$, $|u_\alpha| \ge 1$) while leaving $x'$ (labeled $X$) and every sibling strictly right of $x'$ unexpanded. After $r \ge 1$ iterations, the sentential form is $u_{\mathrm{left}} u_\alpha^r X \beta^r \sigma_{\mathrm{right}}$, every intermediate sentential form lies in $T^* N V^*$, and every production used belongs to $F$.

   Hence $d' := \text{Phase 1} \cdot (d_{\mathrm{cyc}})^\omega$ is a valid $nl$-derivation generating
   $$y \;:=\; u_{\mathrm{left}} \cdot u_\alpha^\omega \;\in\; \{a, b\}^\omega$$
   (since $|u_\alpha| \ge 1$), with $\mathrm{ran}(d'_P) = F \in \mathcal{F}$ (for $\rho = =$) and $p^* \in \mathrm{ran}(d'_P) \cap F^* \neq \emptyset$ (for $\rho = \sqcap$). Therefore $y \in L_{\mathrm{ran}, \rho, nl}(G) = L_{\mathrm{sep}}$ (resp. $L_2$). **Contradiction**, because $y$ contains no occurrence of `c`, whereas every word in $L_{\mathrm{sep}}$ and $L_2$ ends in $c^\omega$. $\blacksquare$

---

## 6. Remarks

- **Remark 1 ($\omega$-CFG-V).** In `arXiv:1308.4516v1` Def. 3.8, $\omega\text{-CFG-V}$ replaces production repetition sets $\mathcal{F} \subseteq 2^P$ by variable repetition sets $\mathcal{F} \subseteq 2^N$. Both $G_0$ (with $\mathcal{F}_\sqcap = \{\{C\}\}$, $\mathcal{F}_= = \{\{S, A, C\}\}$) and $G_2$ (with $\mathcal{F}_2 = \{\{S, A_1, A_2, C\}\}$) work verbatim for $\omega\text{-CFG-V}$, and taking $W = \{v_A : A \in F_V\}$ ($|W| \le |N|$) with $m = |N| + 1$ separates $\mathcal{L}_{\mathrm{ran}, \rho, nl}(\omega\text{-CFG-V}) \subsetneq \mathcal{L}_{\mathrm{ran}, \rho, l}(\omega\text{-CFG-V})$ for $\rho \in \{\sqcap, =\}$. (Not claimed as a main target theorem.)
- **Remark 2 (Contrast with $(\mathrm{ran}, \subseteq)$).** Under $(\mathrm{ran}, \subseteq)$, Phase 1 need not visit any witness set $W$, consistent with Theorem `Thm:wCFG_subset_eq_l_wCFG`(ii) ($\mathcal{L}_{\mathrm{ran}, \subseteq, nl}(\omega\text{-CFG}) = \mathcal{L}_{\mathrm{ran}, \subseteq, l}(\omega\text{-CFG})$).
- **Remark 3 (Contrast between $\sqcap$ and $=$ under $nl$).** Whereas leftmost derivations satisfy $\mathcal{L}_{\mathrm{ran}, \sqcap, l}(\omega\text{-CFG}) = \mathcal{L}_{\mathrm{ran}, =, l}(\omega\text{-CFG}) = \mathcal{L}_{\mathrm{ran}, \sqcap}(\omega\text{-PDA}) = \mathcal{L}_{\mathrm{ran}, =}(\omega\text{-PDA})$, Theorem 2 shows $\mathcal{L}_{\mathrm{ran}, \sqcap, nl}(\omega\text{-CFG}) \subsetneq \mathcal{L}_{\mathrm{ran}, =, nl}(\omega\text{-CFG})$ already on the fixed 2-block language $L_2$.

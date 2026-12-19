# Proof of Conjecture `con:whdephp`: $\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n$ for all $n \in \mathbb{N}_0$

- **Target:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), §8.3, Conjecture `con:whdephp` (L3095–3097; Definition `def:ephp` L3058–3080).
- **Result:** **TRUE.** For every $n \in \mathbb{N}_0$,
  $$\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n.$$
  In particular, this settles `con:whdephp` for all $n \in \mathbb{N}$ (and also gives a complete self-contained proof of `thm:hdephp`, which was marked `XXX` without proof in `arXiv:1310.7627v2`).
- **Status note:** Written proof, internally audited (`AUDIT.md`, `PASS`), with exact computational verification (`verify.py`); not externally peer-reviewed or Lean-formalized.

---

## 1. Definitions and Setup

Let $n \in \mathbb{N}_0$. We use the exact clause-set definition of $\mathrm{EPHP}_n$ from `def:ephp` and Remark 1 (`arXiv:1310.7627v2`, L3058–3080):

- **Base variables:** $q^{n+1}_{i,j} := p_{i,j}$ for $i \in \{1, \dots, n+1\}$ and $j \in \{1, \dots, n\}$.
- **Extension variables:** distinct fresh variables $q^{l-1}_{i,j}$ for $l \in \{3, \dots, n+1\}$, $i \in \{1, \dots, l-1\}$, and $j \in \{1, \dots, l-2\}$ (so $l - 1$ ranges over $\{2, \dots, n\}$).
- **Base clauses $\mathrm{PHP}^{n+1}_n$:**
  - *Pigeon clauses* $D_i := \{p_{i,1}, \dots, p_{i,n}\}$ for $i \in \{1, \dots, n+1\}$ (each of length $n$).
  - *Hole clauses* $H_{i_1, i_2; j} := \{\neg p_{i_1, j}, \neg p_{i_2, j}\}$ for $j \in \{1, \dots, n\}$ and $1 \le i_1 < i_2 \le n+1$ (each of length $2$).
- **Extension clauses:** For every $l \in \{3, \dots, n+1\}$, $i \in \{1, \dots, l-1\}$, $j \in \{1, \dots, l-2\}$, the four prime-implicate clauses encoding $q^{l-1}_{i,j} \leftrightarrow q^l_{i,j} \lor (q^l_{i,l-1} \land q^l_{l,j})$:
  $$\{q^{l-1}_{i,j}, \neg q^l_{i,j}\},\quad \{q^{l-1}_{i,j}, \neg q^l_{i,l-1}, \neg q^l_{l,j}\},\quad \{\neg q^{l-1}_{i,j}, q^l_{i,j}, q^l_{i,l-1}\},\quad \{\neg q^{l-1}_{i,j}, q^l_{i,j}, q^l_{l,j}\}.$$
  Each extension clause has length $2$ or $3$.

Notice that $\mathrm{EPHP}_n$ is unsatisfiable because $\mathrm{PHP}^{n+1}_n \subseteq \mathrm{EPHP}_n$ is unsatisfiable.

We recall the two hardness measures for $F \in \mathcal{USAT}$ from `1310.7627v2`:
- **Asymmetric width (`def:whd`, L2021–2027):** For a resolution tree $T$ (a finite rooted binary tree whose leaves are labeled by clauses of $F$ and whose internal nodes are labeled by the unique-clash resolvent of their two children), $\mathrm{whd}(T) = 0$ if $|V(T)| = 1$, and otherwise for children $w_1, w_2$ with subtrees $T_1, T_2$,
  $$\mathrm{whd}(T) = \max\bigl(\mathrm{whd}(T_1),\; \mathrm{whd}(T_2),\; \min(|C(w_1)|, |C(w_2)|)\bigr).$$
  Then $\mathrm{whd}(F) = \min\{\mathrm{whd}(T) \mid T : F \vdash \bot\}$.
- **Tree-hardness (`def:hd`, L1989–1991):** The Horton–Strahler number $\mathrm{hts}(T)$ of a binary tree $T$ is $0$ for a single leaf, and for children $T_1, T_2$ is $\mathrm{hts}(T_1) + 1$ if $\mathrm{hts}(T_1) = \mathrm{hts}(T_2)$ and $\max(\mathrm{hts}(T_1), \mathrm{hts}(T_2))$ otherwise. Then $\mathrm{hd}(F) = \min\{\mathrm{hts}(T) \mid T : F \vdash \bot\}$.

*(Remark on the prose gloss in `def:hd` L1990: the Horton–Strahler condition $\mathrm{hts}(T) \le k$ always implies that every node in $T$ has a path to some leaf of length at most $k$, since $\min(\mathrm{hts}(T_1), \mathrm{hts}(T_2)) \le \mathrm{hts}(T) - 1$ at every internal node. In addition, the inequality $\mathrm{whd}(F) \le \mathrm{hd}(F)$ holds for all $F \in \mathcal{USAT}$ by `lem:whdhdg` / Lemma 6.8 in Kullmann 2000; for completeness we prove it in one paragraph below.)*

---

## 2. Upper Bound: $\mathrm{whd}(\mathrm{EPHP}_n) \le \mathrm{hd}(\mathrm{EPHP}_n) \le n$

**Lemma 0 ($\mathrm{whd}(F) \le \mathrm{hd}(F)$).** For every $F \in \mathcal{USAT}$, $\mathrm{whd}(F) \le \mathrm{hd}(F)$.

*Proof.* We prove by induction on $k \in \mathbb{N}_0$, and for fixed $k$ on the number of nodes $|V(T)|$, that every resolution tree $T : F \vdash \bot$ with $\mathrm{hts}(T) \le k$ implies $\mathrm{whd}(F) \le k$.
- If $k = 0$ or $\bot \in F$, then $\mathrm{whd}(F) = 0 \le k$.
- Otherwise $k \ge 1$ and the root of $T$ resolves a left subtree $T_1 : F \vdash \{x\}$ and a right subtree $T_2 : F \vdash \{\bar{x}\}$ on a variable $x$. Since $\mathrm{hts}(T) \le k$, swapping $T_1, T_2$ (and flipping $x \leftrightarrow \bar{x}$) if necessary, we have $\mathrm{hts}(T_1) \le k - 1$ and $\mathrm{hts}(T_2) \le k$.
- Observe that from any resolution tree $S : F \vdash \{\ell\}$ one obtains a resolution refutation $S' : \langle \ell \mapsto 0 \rangle * F \vdash \bot$ with $\mathrm{hts}(S') \le \mathrm{hts}(S)$ and $|V(S')| \le |V(S)|$: inductively from leaves to root, send each leaf $C \in F$ with $\bar{\ell} \notin C$ to $C \setminus \{\ell\} \in \langle \ell \mapsto 0 \rangle * F$ (and mark leaves with $\bar{\ell} \in C$ as pruned). At an internal node resolving $C_1, C_2$ on variable $y$ with resulting subtrees $S'_1, S'_2$: if $S'_1$ is pruned (resp. $S'_2$), return $S'_2$ if $y = \mathrm{var}(\ell)$ and mark the node pruned if $y \neq \mathrm{var}(\ell)$ (since $\bar{\ell}$ remains in the resolvent); if neither is pruned and $y \notin \mathrm{var}(C(S'_1))$ (resp. $y \notin \mathrm{var}(C(S'_2))$), return $S'_1$ (resp. $S'_2$); otherwise resolve $S'_1, S'_2$ on $y$. At every step $C(S') \subseteq C \setminus \{\ell\}$ (when unpruned), $\mathrm{hts}(S') \le \mathrm{hts}(S)$, and $|V(S')| \le |V(S)|$. Since the root has clause $\{\ell\}$ (not containing $\bar{\ell}$), the root is never pruned and derives a subset of $\emptyset$, i.e., $\bot$. Applying this to $T_1$ and $T_2$ yields $T'_1 : \langle x \mapsto 0 \rangle * F \vdash \bot$ with $\mathrm{hts}(T'_1) \le k - 1$ and $T'_2 : \langle x \mapsto 1 \rangle * F \vdash \bot$ with $\mathrm{hts}(T'_2) \le k$ and $|V(T'_2)| \le |V(T_2)| < |V(T)|$.
- By the induction hypothesis on $k - 1$, there is a resolution tree $R_1 : \langle x \mapsto 0 \rangle * F \vdash \bot$ with $\mathrm{whd}(R_1) \le k - 1$. Since $x$ does not appear in $R_1$, restore the literal $x$ to every leaf of $R_1$ originating from a clause $C \in F$ with $x \in C$ and propagate $x$ downward through all resolvents (preserving every unique-clash resolution on $y \neq x$, since $x$ occurs only positively). Each clause length grows by at most $1$, so we obtain a resolution tree $\widetilde{R}_1 : F \vdash C_1$ with $C_1 \subseteq \{x\}$ and $\mathrm{whd}(\widetilde{R}_1) \le (k - 1) + 1 = k$.
- If $C_1 = \bot$, then $\mathrm{whd}(F) \le k$ immediately. Otherwise $C_1 = \{x\}$ (length $1 \le k$).
- By the induction hypothesis on $|V(T)|$, there is a resolution tree $R_2 : \langle x \mapsto 1 \rangle * F \vdash \bot$ with $\mathrm{whd}(R_2) \le k$. Every leaf of $R_2$ comes from a clause $C \in F$ with $x \notin C$: if $\bar{x} \notin C$, it is already a leaf of $F$; if $\bar{x} \in C$, replace that leaf by the single resolution step $\mathrm{res}_x(\widetilde{R}_1, C) = C \setminus \{\bar{x}\}$. Because $|\{x\}| = 1 \le k$ and $\mathrm{whd}(\widetilde{R}_1) \le k$, the resulting tree $R : F \vdash \bot$ satisfies $\mathrm{whd}(R) \le \max(\mathrm{whd}(\widetilde{R}_1), 1, \mathrm{whd}(R_2)) \le k$. $\blacksquare$

**Proposition 1 ($\mathrm{hd}(\mathrm{EPHP}_n) \le n$).** For every $n \in \mathbb{N}_0$, $\mathrm{hd}(\mathrm{EPHP}_n) \le n$.

*Proof.* Since $\mathrm{PHP}^{n+1}_n \subseteq \mathrm{EPHP}_n$, it suffices to construct by induction on $n \in \mathbb{N}_0$ a resolution tree $T_n : \mathrm{PHP}^{n+1}_n \vdash \bot$ with $\mathrm{hts}(T_n) \le n$.
- **$n = 0$:** $\mathrm{PHP}^1_0 = \{\bot\}$. Take the single leaf labeled $\bot$; $\mathrm{hts}(T_0) = 0$.
- **$n = 1$:** $\mathrm{PHP}^2_1 = \{\{p_{1,1}\}, \{p_{2,1}\}, \{\neg p_{1,1}, \neg p_{2,1}\}\}$. Resolve $\{p_{1,1}\}$ (`hts = 0`) with $\{\neg p_{1,1}, \neg p_{2,1}\}$ (`hts = 0`) to get $\{\neg p_{2,1}\}$ (`hts = 1`), then resolve with $\{p_{2,1}\}$ (`hts = 0`) to get $\bot$ (`hts = max(1, 0) = 1`).
- **$n \ge 2$:** By the induction hypothesis, there exists a resolution tree $T_{n-1} : \mathrm{PHP}^n_{n-1} \vdash \bot$ with $\mathrm{hts}(T_{n-1}) \le n - 1$.
  For each hole $j \in \{1, \dots, n\}$, take a copy of $T_{n-1}$ on pigeons $\{1, \dots, n\}$ and holes $\{1, \dots, n\} \setminus \{j\}$. Replace each leaf labeled with the pigeon clause $D'_i = \{p_{i, h} : h \in [n] \setminus \{j\}\}$ ($i \in \{1, \dots, n\}$) by the full pigeon clause $D_i = D'_i \cup \{p_{i, j}\} \in \mathrm{PHP}^{n+1}_n$, and propagate each newly added positive literal $p_{i, j}$ downward through the tree. Since no variable $p_{i, j}$ occurs anywhere in $T_{n-1}$ and every added literal $p_{i, j}$ is positive (so duplicates simply merge in the clause union without clashing), every resolution step remains valid with the exact same tree shape. The root is therefore labeled with a clause $Q_j \subseteq \{p_{1, j}, \dots, p_{n, j}\}$, derived by a resolution tree $S_j$ from $\mathrm{PHP}^{n+1}_n$ with $\mathrm{hts}(S_j) = \mathrm{hts}(T_{n-1}) \le n - 1$.
  Next, for each $p_{i, j} \in Q_j$ sequentially, resolve the current clause with the hole-clause leaf $\{\neg p_{i, j}, \neg p_{n+1, j}\} \in \mathrm{PHP}^{n+1}_n$ (`hts = 0`). Since $n - 1 \ge 1 > 0$, each step has left-child Horton–Strahler number $\le n - 1$ and right-child Horton–Strahler number $0$, so the resulting tree $U_j$ has $\mathrm{hts}(U_j) \le n - 1$ and derives a clause $R_j \subseteq \{\neg p_{n+1, j}\}$.
  *(Note: if $Q_j = \emptyset$, then $R_j = \bot$ and $U_j$ already refutes $\mathrm{PHP}^{n+1}_n$ with $\mathrm{hts}(U_j) \le n - 1 < n$!)*
  Otherwise, for every $j \in \{1, \dots, n\}$, $U_j$ derives $R_j = \{\neg p_{n+1, j}\}$ with $\mathrm{hts}(U_j) \le n - 1$.
  Finally, start from the pigeon-clause leaf $D_{n+1} = \{p_{n+1, 1}, \dots, p_{n+1, n}\}$ (`hts = 0`) and resolve sequentially with $U_1, U_2, \dots, U_n$ (on $p_{n+1, 1}, \dots, p_{n+1, n}$ respectively) to derive $\bot$. Let $h_j$ be the Horton–Strahler number after resolving with $U_j$ ($h_0 = 0$). Then:
  - $h_1 = \max(0, \mathrm{hts}(U_1)) \le n - 1$ (since $\mathrm{hts}(U_1) \ge 1$ for $n \ge 2$, as no unit clause $\{\neg p_{n+1, j}\}$ is in $\mathrm{PHP}^{n+1}_n$);
  - for $j \ge 2$, since $h_{j-1} \le n$ and $\mathrm{hts}(U_j) \le n - 1$, if $h_{j-1} = n$ then $h_j = \max(n, \mathrm{hts}(U_j)) = n$, while if $h_{j-1} \le n - 1$ then $h_j \le \max(h_{j-1}, \mathrm{hts}(U_j)) + 1 \le n$.
  Hence $\mathrm{hts}(T_n) = h_n \le n$. $\blacksquare$

*(Note: By the remark above, every node in $T_n$ also has a path to some leaf of length at most $n$.)*

---

## 3. Lower Bound: $\mathrm{whd}(\mathrm{EPHP}_n) \ge n$

For $n = 0$, $\mathrm{whd}(\mathrm{EPHP}_0) = 0 \ge 0$ is trivial.
For $n \in \{1, 2, 3\}$, we verify $\mathrm{whd}(\mathrm{EPHP}_n) \ge n$ directly (and computationally in `verify.py`):
- **$n = 1$:** $\bot \notin \mathrm{EPHP}_1 = \mathrm{PHP}^2_1$, so $\mathrm{whd}(\mathrm{EPHP}_1) \ge 1$.
- **$n = 2$:** $\mathrm{EPHP}_2$ has no unit clauses, so unit propagation derives no conflict ($r_1(\mathrm{EPHP}_2) \neq \{\bot\}$). Thus $\mathrm{whd}(\mathrm{EPHP}_2) > 1$, i.e., $\mathrm{whd}(\mathrm{EPHP}_2) \ge 2$ (using $\mathcal{WC}_1 = \mathcal{UC}_1$, `1310.7627v2` L2030, and also directly checked by our exact $k$-resolution saturation lemma below).
- **$n = 3$:** Let $F = \mathrm{EPHP}_3$ (20 variables, 54 clauses), split as $F_{\le 2}$ (all clauses of length $\le 2$) and $F_{>2}$ (all clauses of length $\ge 3$). In `verify.py`, we compute an explicit subsumption-free set $S$ of 42 clauses of length $\le 2$ (not containing $\bot$) satisfying:
  1. $F_{\le 2} \subseteq S$;
  2. For every clause $C$ of length $\le 2$ (over $\mathrm{var}(F)$), if either $r_1(\varphi_C * S) = \{\bot\}$ or there exists $D \in F_{>2}$ with $r_1(\varphi_C * (S \cup \{D\})) = \{\bot\}$, then some $C' \in S$ satisfies $C' \subseteq C$.

  *Soundness of this certificate for $\mathrm{whd}(F) > 2$:* Suppose $T : F \vdash \bot$ has $\mathrm{whd}(T) \le 2$. We prove by bottom-up induction on every node $w \in T$ (with clause $C = C(w)$) that:
  - if $|C| \le 2$, then $\exists C' \in S$ with $C' \subseteq C$;
  - if $|C| > 2$, then either $r_1(\varphi_C * S) = \{\bot\}$ or $\exists D \in F_{>2}$ with $r_1(\varphi_C * (S \cup \{D\})) = \{\bot\}$.

  Base case (leaf $C \in F$): if $|C| \le 2$, then $C \in F_{\le 2} \subseteq S$; if $|C| > 2$, take $D = C$ (then $\bot \in \varphi_C * \{D\}$).
  Inductive step ($C = \mathrm{res}_x(C_1, C_2)$ with $x \in C_1$, $\bar{x} \in C_2$): since $\mathrm{whd}(T) \le 2$, WLOG $|C_1| \le 2$. By IH on $C_1$, $\exists C'_1 \in S$ with $C'_1 \subseteq C_1$.
  - If $x \notin C'_1$, then $C'_1 \subseteq C_1 \setminus \{x\} \subseteq C$, so $\bot \in \varphi_C * S$ (hence $r_1(\varphi_C * S) = \{\bot\}$).
  - If $x \in C'_1$, then $C'_1 \setminus \{x\} \subseteq C$, so $r_1(\varphi_C * S)$ either derives $\bot$ or forces $x \mapsto 1$. In the latter case, the assignment $\sigma$ produced by $r_1(\varphi_C * S)$ extends $\varphi_{C_2}$ (since $C_2 \setminus \{\bar{x}\} \subseteq C$ and $\sigma(\bar{x}) = 0$). Applying the IH to $C_2$ (note that if $|C_2| \le 2$ then $\exists C'_2 \in S$ with $C'_2 \subseteq C_2$, giving $r_1(\varphi_{C_2} * S) = \{\bot\}$), either $r_1(\varphi_{C_2} * S) = \{\bot\}$ (so $r_1(\varphi_C * S) = \{\bot\}$) or $\exists D \in F_{>2}$ with $r_1(\varphi_{C_2} * (S \cup \{D\})) = \{\bot\}$ (so $r_1(\varphi_C * (S \cup \{D\})) = \{\bot\}$).

  In either case, if $|C| \le 2$, condition (2) gives $C' \in S$ with $C' \subseteq C$. At the root $C = \bot$, we get $\bot \in S$, contradiction! Hence $\mathrm{whd}(\mathrm{EPHP}_3) \ge 3$. *(The exact same certificate argument with $k = 1$ also gives $\mathrm{whd}(\mathrm{EPHP}_2) \ge 2$.)*

Now assume **$n \ge 4$**. We prove $\mathrm{whd}(\mathrm{EPHP}_n) \ge n$ via a completely elementary, structural **Short-Clause Independence Theorem**.

Partition $\mathrm{EPHP}_n = S_0 \sqcup \{D_1, \dots, D_{n+1}\}$, where:
- $D_i = \{p_{i,1}, \dots, p_{i,n}\}$ ($i \in \{1, \dots, n+1\}$) are the $n+1$ pigeon clauses (length $n$),
- $S_0$ consists of all hole clauses (length $2$) and all extension clauses (length $2$ or $3$).

Note that $S_0$ is satisfiable (setting every variable to $0$ satisfies all hole and extension clauses).

### Lemma 1 (Functional-Graph Characterization of $S_0$)

Models $M$ of $S_0$ (over $\mathrm{var}(\mathrm{EPHP}_n)$) correspond bijectively to partial functions
$$\mathrm{par} : \{2, \dots, n+1\} \to \{1, \dots, n+1\} \cup \{\bot\}$$
via the rule $M(p_{x, y-1}) = 1 \iff \mathrm{par}(y) = x$ for all $x \in \{1, \dots, n+1\}$ and $y \in \{2, \dots, n+1\}$.

For any partial function $\mathrm{par}$, any $l \in \{2, \dots, n+1\}$, and any $y \in \{2, \dots, l\}$, define $\mathrm{prev}^{\mathrm{par}}_l(y) \in \{1, \dots, l\} \cup \{\bot\}$ as follows: form the sequence $y_0 = y$, $y_{t+1} = \mathrm{par}(y_t)$, stopping at the **smallest** $t \ge 1$ such that:
- $y_t = \bot$ (output $\bot$), or
- $y_t \in \{1, \dots, l\}$ (output $y_t$), or
- $y_t \in \{y_1, \dots, y_{t-1}\}$ (a cycle inside $\{l+1, \dots, n+1\}$; output $\bot$).

Then for every $l \in \{2, \dots, n+1\}$, $a \in \{1, \dots, l\}$, and $b \in \{1, \dots, l-1\}$:
$$M(q^l_{a, b}) = 1 \iff \mathrm{prev}^{\mathrm{par}}_l(b + 1) = a.$$

*Proof.* The hole clauses $\{\neg p_{x_1, y-1}, \neg p_{x_2, y-1}\}$ ($x_1 \neq x_2$) assert precisely that each hole $y - 1$ holds at most one pigeon $x$, i.e., $\mathrm{par}(y)$ is well-defined; and the extension clauses uniquely determine all $q^l_{a, b}$ ($l \le n$) downward from $q^{n+1} = p$.

We prove the formula for $M(q^l_{a, b})$ by downward induction on $l = n+1, n, \dots, 2$:
- **Base ($l = n+1$):** For $y = b + 1 \in \{2, \dots, n+1\}$, $y_1 = \mathrm{par}(y)$ lies in $\{1, \dots, n+1\} \cup \{\bot\}$, so the walk stops at $t = 1$ with $\mathrm{prev}^{\mathrm{par}}_{n+1}(y) = \mathrm{par}(y)$. Thus $\mathrm{prev}^{\mathrm{par}}_{n+1}(b+1) = a \iff \mathrm{par}(b+1) = a \iff M(p_{a, b}) = 1$.
- **Step ($l \to l - 1$, where $3 \le l \le n+1$):** Fix $a \in \{1, \dots, l-1\}$, $b \in \{1, \dots, l-2\}$, and $y = b + 1 \in \{2, \dots, l-1\}$. Consider the stopping step $t_1 \ge 1$ in the definition of $\mathrm{prev}^{\mathrm{par}}_l(y)$, where $y_1, \dots, y_{t_1 - 1} \in \{l+1, \dots, n+1\}$ are pairwise distinct.
  - *Case 1: $y_{t_1} \in \{1, \dots, l-1\}$.* Then $t_1$ is also the stopping step for $\mathrm{prev}^{\mathrm{par}}_{l-1}(y)$, so $\mathrm{prev}^{\mathrm{par}}_{l-1}(y) = y_{t_1} = \mathrm{prev}^{\mathrm{par}}_l(y)$. By IH, $M(q^l_{l, b}) = 0$ (since $y_{t_1} \neq l$), so $M(q^{l-1}_{a, b}) = M(q^l_{a, b}) = \mathbf{1}[y_{t_1} = a]$.
  - *Case 2: $y_{t_1} = \bot$ or $y_{t_1} \in \{y_1, \dots, y_{t_1 - 1}\}$.* Then $t_1$ is also the stopping step for $\mathrm{prev}^{\mathrm{par}}_{l-1}(y)$, so $\mathrm{prev}^{\mathrm{par}}_{l-1}(y) = \bot$. By IH, $M(q^l_{a, b}) = 0$ and $M(q^l_{l, b}) = 0$, so $M(q^{l-1}_{a, b}) = 0$.
  - *Case 3: $y_{t_1} = l$.* By IH, $M(q^l_{a, b}) = 0$ (since $a \le l - 1 < l$) and $M(q^l_{l, b}) = 1$ (since $\mathrm{prev}^{\mathrm{par}}_l(y) = l$). Hence $M(q^{l-1}_{a, b}) = M(q^l_{a, l-1}) = \mathbf{1}[\mathrm{prev}^{\mathrm{par}}_l(l) = a]$.
    Now trace the sequence after $y_{t_1} = l$: let $z_s := y_{t_1 + s} = \mathrm{par}^s(l)$ for $s \ge 0$, and let $s_1 \ge 1$ be the stopping step for $\mathrm{prev}^{\mathrm{par}}_l(l)$ (so $z_1, \dots, z_{s_1 - 1} \in \{l+1, \dots, n+1\}$ are pairwise distinct).
    - If some $z_s$ ($1 \le s < s_1$) already appeared in $\{y_1, \dots, y_{t_1 - 1}\}$, then $\mathrm{par}$ is trapped in a cycle contained in $\{l, \dots, n+1\}$ (it returns to $y_{t_1} = l$), so $\mathrm{prev}^{\mathrm{par}}_{l-1}(y) = \bot$ AND $\mathrm{prev}^{\mathrm{par}}_l(l) = l \neq a$ (since $a \le l - 1$).
    - Otherwise, if $z_{s_1} = l$, then $y_{t_1 + s_1} = y_{t_1} = l$ repeats inside $\{l, \dots, n+1\}$, so $\mathrm{prev}^{\mathrm{par}}_{l-1}(y) = \bot$ AND $\mathrm{prev}^{\mathrm{par}}_l(l) = l \neq a$.
    - Otherwise, $z_{s_1} \in \{1, \dots, l-1\} \cup \{\bot\} \cup \{z_1, \dots, z_{s_1 - 1}\}$, and no earlier element of $y_1, \dots, y_{t_1 + s_1 - 1}$ lies in $\{1, \dots, l-1\} \cup \{\bot\}$ or repeats; hence $\mathrm{prev}^{\mathrm{par}}_{l-1}(y) = \mathrm{prev}^{\mathrm{par}}_l(l)$.
    In all subcases, $\mathrm{prev}^{\mathrm{par}}_{l-1}(y) = a \iff \mathrm{prev}^{\mathrm{par}}_l(l) = a \iff M(q^{l-1}_{a, b}) = 1$. $\blacksquare$

*(Note: for every $x \in \{2, \dots, n+1\}$ and $y \in \{1, \dots, n+1\}$, we write $\mathrm{supp}(\mathrm{par}) := \{y \in \{2, \dots, n+1\} : \mathrm{par}(y) \neq \bot\}$, and $\mathrm{par}^t(u)$ for the $t$-fold iterate when all intermediate values lie in $\mathrm{supp}(\mathrm{par})$.)*

---

### Lemma 2 (Sparse Sub-Walk Compression via `splice`)

Let $\mathrm{par} : \{2, \dots, n+1\} \to \{1, \dots, n+1\} \cup \{\bot\}$ be a partial function, and let $V^+ = \{v_1, \dots, v_m\}$ be a finite set of triples $v_r = (l_r, a_r, y_r)$ with $l_r \in \{2, \dots, n+1\}$, $a_r \in \{1, \dots, l_r\}$, $y_r \in \{2, \dots, l_r\}$, such that $\mathrm{prev}^{\mathrm{par}}_{l_r}(y_r) = a_r$ for all $r \in \{1, \dots, m\}$.

Then there exists a partial function $\mathrm{par}' : \{2, \dots, n+1\} \to \{1, \dots, n+1\} \cup \{\bot\}$ such that:
1. $|\mathrm{supp}(\mathrm{par}')| \le |V^+|$;
2. For every $u \in \mathrm{supp}(\mathrm{par}')$, there exists an integer $d'(u) \ge 1$ such that $\mathrm{par}^{d'(u)}(u) = \mathrm{par}'(u)$;
3. For every $(l, a, y) \in V^+$, we have $\mathrm{prev}^{\mathrm{par}'}_l(y) = a$.

*Proof.* Call a pair $(\rho, d)$ **valid** if $\rho : \{2, \dots, n+1\} \to \{1, \dots, n+1\} \cup \{\bot\}$ is a partial function, $d : \mathrm{supp}(\rho) \to \mathbb{Z}_{\ge 1}$, and $\mathrm{par}^{d(u)}(u) = \rho(u)$ for every $u \in \mathrm{supp}(\rho)$ (note this automatically ensures $u \in \{2, \dots, n+1\}$ whenever $\rho(u) \neq \bot$, since $\mathrm{par}^t(1)$ is undefined for $t \ge 1$). For any valid $(\rho, d)$, any $u \in \{1, \dots, n+1\}$, and any integer $t \ge 1$ such that $\mathrm{par}^t(u)$ is defined, say that **$(\rho, d)$ refines $(u, t)$** if there exists a strictly increasing sequence of integers $0 = q_0 < q_1 < \dots < q_s = t$ ($s \ge 1$) such that for every $i \in \{0, \dots, s - 1\}$:
$$\mathrm{par}^{q_i}(u) \in \mathrm{supp}(\rho), \qquad \rho(\mathrm{par}^{q_i}(u)) = \mathrm{par}^{q_{i+1}}(u), \qquad d(\mathrm{par}^{q_i}(u)) = q_{i+1} - q_i.$$
Notice that refinement is **transitive under concatenation**: if $(\rho, d)$ refines $(u, t_1)$ and refines $(\mathrm{par}^{t_1}(u), t_2)$, then it refines $(u, t_1 + t_2)$.

**Sublemma (`splice`).** For every valid $(\rho, d)$, every $u \in \{1, \dots, n+1\}$, and every integer $t \ge 1$ such that $v := \mathrm{par}^t(u)$ is defined, there exists a valid pair $(\rho', d')$ such that:
- (a) $|\mathrm{supp}(\rho')| \le |\mathrm{supp}(\rho)| + 1$;
- (b) $(\rho', d')$ refines $(u, t)$;
- (c) For every $x \in \mathrm{supp}(\rho)$, $(\rho', d')$ refines $(x, d(x))$.

*Proof of Sublemma.* By induction on the lexicographic pair $\bigl(\sum_{x \in \mathrm{supp}(\rho)} d(x),\; t\bigr) \in \mathbb{N}_0 \times \mathbb{N}$.
- *Case 1: $u \notin \mathrm{supp}(\rho)$.* Note $u \in \{2, \dots, n+1\}$ since $\mathrm{par}^t(u)$ ($t \ge 1$) is defined. Define $(\rho', d')$ equal to $(\rho, d)$ except $\rho'(u) := v$ and $d'(u) := t$. Then $(\rho', d')$ is valid, $|\mathrm{supp}(\rho')| = |\mathrm{supp}(\rho)| + 1$, it refines $(u, t)$ via $(0, t)$, and every $x \in \mathrm{supp}(\rho)$ has $x \neq u$ so is unchanged and refined via $(0, d(x))$.
- *Case 2: $u \in \mathrm{supp}(\rho)$ and $t = d(u)$.* Take $(\rho', d') := (\rho, d)$. All of (a), (b), (c) hold immediately (with $(0, t)$ and $(0, d(x))$).
- *Case 3: $u \in \mathrm{supp}(\rho)$ and $t > d(u)$.* Let $d_0 := d(u)$ and $w := \rho(u) = \mathrm{par}^{d_0}(u)$. Then $\mathrm{par}^{t - d_0}(w) = \mathrm{par}^t(u) = v$ is defined with $1 \le t - d_0 < t$. Apply the induction hypothesis to $(\rho, d)$, $w$, and $t - d_0$ (same $\sum d$, strictly smaller $t$) to obtain $(\rho', d')$. Properties (a) and (c) hold directly; for (b), $(\rho', d')$ refines $(u, d_0)$ by (c) applied to $u$, and refines $(w, t - d_0)$ by (b) of the IH, so by concatenation it refines $(u, t)$.
- *Case 4: $u \in \mathrm{supp}(\rho)$ and $t < d(u)$.* Let $d_0 := d(u)$ and $w := \rho(u) = \mathrm{par}^{d_0}(u)$. Then $\mathrm{par}^{d_0 - t}(v) = \mathrm{par}^{d_0}(u) = w$ is defined with $d_0 - t \ge 1$. Define $(\rho_1, d_1)$ equal to $(\rho, d)$ except $\rho_1(u) := v$ and $d_1(u) := t$. Then $(\rho_1, d_1)$ is valid, $\mathrm{supp}(\rho_1) = \mathrm{supp}(\rho)$, and
  $$\sum_{x \in \mathrm{supp}(\rho_1)} d_1(x) = \sum_{x \in \mathrm{supp}(\rho)} d(x) - (d_0 - t) < \sum_{x \in \mathrm{supp}(\rho)} d(x).$$
  Apply the induction hypothesis to $(\rho_1, d_1)$, $v$, and $d_0 - t$ to obtain $(\rho', d')$. Then:
  - (a) $|\mathrm{supp}(\rho')| \le |\mathrm{supp}(\rho_1)| + 1 = |\mathrm{supp}(\rho)| + 1$;
  - (b) $(\rho', d')$ refines $(u, d_1(u)) = (u, t)$ by (c) of the IH applied to $u \in \mathrm{supp}(\rho_1)$;
  - (c) for every $x \in \mathrm{supp}(\rho) \setminus \{u\}$, we have $x \in \mathrm{supp}(\rho_1)$ with $d_1(x) = d(x)$, so $(\rho', d')$ refines $(x, d(x))$ by (c) of the IH; for $x = u$, $(\rho', d')$ refines $(u, t)$ (by (b)) and refines $(v, d_0 - t)$ (by (b) of the IH), so by concatenation it refines $(u, d_0) = (u, d(u))$. $\blacksquare$

Now we construct valid pairs $(\rho_0, d_0), (\rho_1, d_1), \dots, (\rho_m, d_m)$ inductively such that for every $r \in \{0, \dots, m\}$:
- (I1) $|\mathrm{supp}(\rho_r)| \le r$;
- (I2) For every $j \in \{1, \dots, r\}$, letting $T_j \ge 1$ be the stopping step for $\mathrm{prev}^{\mathrm{par}}_{l_j}(y_j) = a_j$, the pair $(\rho_r, d_r)$ refines $(y_j, T_j)$.

Start with $\rho_0 \equiv \bot$ (empty support), satisfying (I1) and (I2) vacuously.
Given $(\rho_r, d_r)$ and $v_{r+1} = (l, a, y)$ with stopping step $T \ge 1$ (so $x_k := \mathrm{par}^k(y)$ satisfies $x_0 = y \in \{2, \dots, l\}$, $x_1, \dots, x_{T-1} \in \{l+1, \dots, n+1\}$ pairwise distinct, and $x_T = a \in \{1, \dots, l\}$):

Start at $p_0 := 0$ and advance greedily while $p_s < T$, $x_{p_s} \in \mathrm{supp}(\rho_r)$, and $p_s + d_r(x_{p_s}) \le T$, setting $p_{s+1} := p_s + d_r(x_{p_s})$. Since each $d_r(x_{p_s}) \ge 1$, this terminates at some $s \ge 0$ with $0 = p_0 < \dots < p_s \le T$. Let $\mathrm{cur} := x_{p_s}$.
- **Subcase A: $p_s = T$.** Set $(\rho_{r+1}, d_{r+1}) := (\rho_r, d_r)$. Clearly (I1) holds and $(\rho_r, d_r)$ refines $(y, T)$ via $0 = p_0 < \dots < p_s = T$.
- **Subcase B: $p_s < T$ and $\mathrm{cur} \notin \mathrm{supp}(\rho_r)$.** Define $(\rho_{r+1}, d_{r+1})$ equal to $(\rho_r, d_r)$ except $\rho_{r+1}(\mathrm{cur}) := a$ and $d_{r+1}(\mathrm{cur}) := T - p_s$. Since $\mathrm{cur} \notin \mathrm{supp}(\rho_r)$ and $\mathrm{par}^{T - p_s}(\mathrm{cur}) = x_T = a$ is defined, $(\rho_{r+1}, d_{r+1})$ is valid with $|\mathrm{supp}(\rho_{r+1})| = |\mathrm{supp}(\rho_r)| + 1 \le r + 1$. All edges of $\rho_r$ are untouched, so (I2) persists for all $j \le r$. For $j = r + 1$, note that $x_{p_0}, \dots, x_{p_{s-1}}$ all belong to $\mathrm{supp}(\rho_r)$, hence are distinct from $\mathrm{cur}$; thus $0 = p_0 < \dots < p_s < T$ witnesses that $(\rho_{r+1}, d_{r+1})$ refines $(y, T)$.
- **Subcase C: $p_s < T$, $\mathrm{cur} \in \mathrm{supp}(\rho_r)$, and $p_s + d_r(\mathrm{cur}) > T$.** Set $d_0 := d_r(\mathrm{cur})$ and $\mathrm{nxt} := \rho_r(\mathrm{cur}) = \mathrm{par}^{d_0}(\mathrm{cur})$. Because $\mathrm{par}^{d_0}(\mathrm{cur}) = \mathrm{par}^{p_s + d_0}(y)$ is defined and $p_s < T < p_s + d_0$, the value $\mathrm{par}^{p_s + d_0 - T}(a) = \mathrm{par}^{p_s + d_0}(y) = \mathrm{nxt}$ is defined with $p_s + d_0 - T \ge 1$. Define $(\tilde{\rho}, \tilde{d})$ equal to $(\rho_r, d_r)$ except $\tilde{\rho}(\mathrm{cur}) := a$ and $\tilde{d}(\mathrm{cur}) := T - p_s$. Then $(\tilde{\rho}, \tilde{d})$ is valid and $\mathrm{supp}(\tilde{\rho}) = \mathrm{supp}(\rho_r)$. Apply the `splice` Sublemma to $(\tilde{\rho}, \tilde{d})$, $a$, and $p_s + d_0 - T$ to obtain $(\rho_{r+1}, d_{r+1})$.
  - (I1): $|\mathrm{supp}(\rho_{r+1})| \le |\mathrm{supp}(\tilde{\rho})| + 1 = |\mathrm{supp}(\rho_r)| + 1 \le r + 1$.
  - Edge refinement for all $x \in \mathrm{supp}(\rho_r)$: if $x \neq \mathrm{cur}$, then $x \in \mathrm{supp}(\tilde{\rho})$ with $\tilde{d}(x) = d_r(x)$, so (c) gives refinement of $(x, d_r(x))$; if $x = \mathrm{cur}$, then (c) applied to $\mathrm{cur} \in \mathrm{supp}(\tilde{\rho})$ gives refinement of $(\mathrm{cur}, T - p_s)$, and (b) gives refinement of $(a, p_s + d_0 - T)$, so concatenation gives refinement of $(\mathrm{cur}, d_0) = (\mathrm{cur}, d_r(\mathrm{cur}))$.
  - (I2) for $j \le r$: follows immediately from edge refinement for all $x \in \mathrm{supp}(\rho_r)$ and transitivity of refinement!
  - (I2) for $j = r + 1$: since $x_0 = y \in \{2, \dots, l\}$ and $x_1, \dots, x_{T-1} \in \{l+1, \dots, n+1\}$ are pairwise distinct, the vertices $x_{p_0}, \dots, x_{p_{s-1}}$ are all distinct from $x_{p_s} = \mathrm{cur}$. Hence for every $0 \le i < s$, $(\tilde{\rho}, \tilde{d})$ agrees with $(\rho_r, d_r)$ at $x_{p_i}$, and at $x_{p_s} = \mathrm{cur}$ we have $\tilde{\rho}(\mathrm{cur}) = a = x_T$, $\tilde{d}(\mathrm{cur}) = T - p_s$. Applying (c) of the Sublemma to each of $x_{p_0}, \dots, x_{p_s} \in \mathrm{supp}(\tilde{\rho})$ and concatenating shows that $(\rho_{r+1}, d_{r+1})$ refines $(y, T)$!

Finally, set $\mathrm{par}' := \rho_m$ and $d' := d_m$. Properties (1) and (2) hold by (I1) and validity. For (3), fix any $(l, a, y) \in V^+$ with stopping step $T \ge 1$ in $\mathrm{par}$, and let $0 = q_0 < q_1 < \dots < q_s = T$ witness that $(\mathrm{par}', d')$ refines $(y, T)$. Then the walk of $y$ in $\mathrm{par}'$ is precisely $x_{q_0}, x_{q_1}, \dots, x_{q_s}$: for every $1 \le i \le s - 1$, $0 < q_i < T$ implies $x_{q_i} \in \{l+1, \dots, n+1\}$ (and these are pairwise distinct since $x_1, \dots, x_{T-1}$ are pairwise distinct), while $x_{q_s} = x_T = a \in \{1, \dots, l\}$. Therefore $\mathrm{prev}^{\mathrm{par}'}_l(y) = a$. $\blacksquare$

---

### Theorem 1 (Short-Clause Independence for $\mathrm{EPHP}_n$)

Let $n \ge 4$. For every partial assignment $\varphi \in \mathcal{PASS}$ with $n(\varphi) \le n - 1$, if $S_0 \cup \varphi$ is satisfiable (equivalently, $\varphi * S_0 \in \mathcal{SAT}$), then for every $i \in \{1, \dots, n+1\}$, $S_0 \cup \varphi \cup \{D_i\}$ is satisfiable.

*Proof.* Let $M$ be a model of $S_0 \cup \varphi$, corresponding by Lemma 1 to $\mathrm{par} : \{2, \dots, n+1\} \to \{1, \dots, n+1\} \cup \{\bot\}$.
*(If $\varphi$ sets any base variable $p_{x, y-1}$, rewrite it as the triple $(n+1, x, y)$ since $q^{n+1}_{x, y-1} = p_{x, y-1}$.)*
Partition the literals set by $\varphi$ (at most $n - 1$ variables in total) into:
- $V_1 := \{(l, a, b+1) : \varphi(q^l_{a, b}) = 1\}$,
- $V_0 := \{(l, a, b+1) : \varphi(q^l_{a, b}) = 0\}$.

Partition $V_0 = V_0^+ \sqcup V_0^\bot$ where
$$V_0^+ := \{(l, a, y) \in V_0 : \mathrm{prev}^{\mathrm{par}}_l(y) \neq \bot\}, \qquad V_0^\bot := \{(l, a, y) \in V_0 : \mathrm{prev}^{\mathrm{par}}_l(y) = \bot\}.$$
Define
$$V^+ := V_1 \cup \bigl\{\bigl(l,\, \mathrm{prev}^{\mathrm{par}}_l(y),\, y\bigr) : (l, a, y) \in V_0^+\bigr\}.$$
Note that $|V^+| \le |V_1| + |V_0^+|$ and every $(l, a, y) \in V^+$ satisfies $\mathrm{prev}^{\mathrm{par}}_l(y) = a$.

Apply Lemma 2 to $(\mathrm{par}, V^+)$ to obtain $\mathrm{par}' : \{2, \dots, n+1\} \to \{1, \dots, n+1\} \cup \{\bot\}$ with:
1. $|\mathrm{supp}(\mathrm{par}')| \le |V^+| \le |V_1| + |V_0^+|$;
2. $\mathrm{prev}^{\mathrm{par}'}_l(y) = a$ for all $(l, a, y) \in V^+$;
3. For every $u \in \mathrm{supp}(\mathrm{par}')$, $\mathrm{par}'(u) = \mathrm{par}^{d'(u)}(u)$ for some $d'(u) \ge 1$.

We check that the model $M_{\mathrm{par}'}$ of $S_0$ satisfies $\varphi$:
- For every $(l, a, y) \in V_1$: since $(l, a, y) \in V^+$, $\mathrm{prev}^{\mathrm{par}'}_l(y) = a$, so $M_{\mathrm{par}'}(q^l_{a, y-1}) = 1$.
- For every $(l, a, y) \in V_0^+$: let $c := \mathrm{prev}^{\mathrm{par}}_l(y)$. Since $M$ satisfies $\varphi$, $c \neq a$. Since $(l, c, y) \in V^+$, $\mathrm{prev}^{\mathrm{par}'}_l(y) = c \neq a$, so $M_{\mathrm{par}'}(q^l_{a, y-1}) = 0$.
- For every $(l, a, y) \in V_0^\bot$: since $\mathrm{prev}^{\mathrm{par}}_l(y) = \bot$, no element of $\{1, \dots, l\}$ is reachable from $y$ by a positive-length forward walk in $\mathrm{par}$. By (3), every element reachable from $y$ by a positive-length forward walk in $\mathrm{par}'$ is also reachable from $y$ by a positive-length forward walk in $\mathrm{par}$. Hence $\mathrm{prev}^{\mathrm{par}'}_l(y) = \bot \neq a$, so $M_{\mathrm{par}'}(q^l_{a, y-1}) = 0$.

Now fix any $i \in \{1, \dots, n+1\}$.
- If there exists $h \in \mathrm{supp}(\mathrm{par}')$ with $\mathrm{par}'(h) = i$, then $M_{\mathrm{par}'}(p_{i, h-1}) = 1$, so $M_{\mathrm{par}'}$ already satisfies $D_i$ and we are done.
- Otherwise, let $F := \{2, \dots, n+1\} \setminus \mathrm{supp}(\mathrm{par}')$ be the set of free holes; then
  $$|F| = n - |\mathrm{supp}(\mathrm{par}')| \ge n - |V_1| - |V_0^+|.$$
  For each $w = (l, a, y) \in V_0^\bot$, consider the walk of $y$ in $\mathrm{par}'$: since $\mathrm{prev}^{\mathrm{par}'}_l(y) = \bot$, it either cycles strictly inside $\{l+1, \dots, n+1\}$ (in which case let $B_w := \emptyset$), or stops at a unique vertex $h_w \in F$ with $\mathrm{par}'(h_w) = \bot$ (in which case let $B_w := \{h_w\}$). In either case $|B_w| \le 1$.
  Set $B := \bigcup_{w \in V_0^\bot} B_w$, so $|B| \le |V_0^\bot|$. Then:
  $$|F \setminus B| \ge |F| - |B| \ge n - |V_1| - |V_0^+| - |V_0^\bot| = n - n(\varphi) \ge n - (n - 1) = 1.$$
  Choose any $h^* \in F \setminus B$, and define $\mathrm{par}''$ equal to $\mathrm{par}'$ except $\mathrm{par}''(h^*) := i$.
  - $M_{\mathrm{par}''}(p_{i, h^* - 1}) = 1$, so $M_{\mathrm{par}''}$ satisfies $D_i$ (and satisfies $S_0$ by Lemma 1).
  - For every $(l, a, y) \in V^+$, the walk of $y$ in $\mathrm{par}'$ ends at $a \in \{1, \dots, l\}$ without ever invoking $\mathrm{par}'$ at any element of $F$ (in particular, not at $h^*$), so $\mathrm{prev}^{\mathrm{par}''}_l(y) = \mathrm{prev}^{\mathrm{par}'}_l(y) = a$. Hence all assignments in $V_1 \cup V_0^+$ remain satisfied.
  - For every $w = (l, a, y) \in V_0^\bot$, the walk of $y$ in $\mathrm{par}'$ never invokes $\mathrm{par}'$ at $h^*$ (since $h^* \notin B_w$: either it cycles inside $\{l+1, \dots, n+1\}$ or stops at $h_w \neq h^*$), so $\mathrm{prev}^{\mathrm{par}''}_l(y) = \bot \neq a$. Hence all assignments in $V_0^\bot$ remain satisfied.

Therefore $M_{\mathrm{par}''}$ satisfies $S_0 \cup \varphi \cup \{D_i\}$. $\blacksquare$

---

### Corollary 1 ($\mathrm{whd}(\mathrm{EPHP}_n) \ge n$ for all $n \ge 4$)

For every $n \ge 4$, $\mathrm{whd}(\mathrm{EPHP}_n) \ge n$.

*Proof.* Suppose for contradiction that there is a resolution tree $T : \mathrm{EPHP}_n \vdash \bot$ with $\mathrm{whd}(T) \le n - 1$. We prove by bottom-up induction on $T$ that for every node $w \in T$ (labeled $C = C(w)$):
- either (i) $S_0 \models C$,
- or (ii) there exists $i \in \{1, \dots, n+1\}$ such that $S_0 \cup \{D_i\} \models C$.

*Observation:* Whenever a clause $C$ satisfies $|C| \le n - 1$ and (ii) holds ($S_0 \cup \{D_i\} \models C$), then $S_0 \cup \varphi_C \cup \{D_i\}$ is unsatisfiable (where $\varphi_C$ sets every literal of $C$ to $0$, so $n(\varphi_C) = |C| \le n - 1$). By the contrapositive of Theorem 1, $S_0 \cup \varphi_C$ is unsatisfiable, i.e., $S_0 \models C$, so (i) holds!

- **Leaves:** Every clause in $\mathrm{EPHP}_n$ either belongs to $S_0$ (giving (i)) or is some $D_i$ (giving (ii)).
- **Internal node $w = \mathrm{res}_x(w_1, w_2)$:** Since $\mathrm{whd}(T) \le n - 1$, WLOG $|C(w_1)| \le n - 1$. By the induction hypothesis and the Observation above, $S_0 \models C(w_1)$. By the induction hypothesis on $w_2$, either $S_0 \models C(w_2)$ (then $S_0 \models \{C(w_1), C(w_2)\} \models C(w)$, giving (i)), or $S_0 \cup \{D_i\} \models C(w_2)$ for some $i$ (then $S_0 \cup \{D_i\} \models \{C(w_1), C(w_2)\} \models C(w)$, giving (ii)).
- **Root:** $C(\mathrm{rt}(T)) = \bot$ has $|\bot| = 0 \le n - 1$. By the induction hypothesis and the Observation, $S_0 \models \bot$, contradicting the satisfiability of $S_0$ (e.g., the all-zero assignment). $\blacksquare$

---

## 4. Conclusion

Combining Corollary 1 (and Section 3 for $n = 0, 1, 2, 3$) with Lemma 0 and Proposition 1, for every $n \in \mathbb{N}_0$:
$$n \le \mathrm{whd}(\mathrm{EPHP}_n) \le \mathrm{hd}(\mathrm{EPHP}_n) \le n.$$
Hence $\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n$ for all $n \in \mathbb{N}_0$, proving Conjecture `con:whdephp` (and Theorem `thm:hdephp`). $\blacksquare$

---

## 5. Exact Verification Coverage

The stdlib-only exact-arithmetic script [`verify.py`](verify.py) (zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) checks:
1. Exact clause-set construction of $\mathrm{PHP}^{n+1}_n$ and $\mathrm{EPHP}_n$ matching `def:ephp` Remark 1 (counts and structure) for $n = 0, \dots, 6$.
2. Explicit syntactic resolution trees $T_n : \mathrm{PHP}^{n+1}_n \vdash \bot$ from Proposition 1 for $n = 0, \dots, 6$, checking every single resolution step (unique clash, exact resolvent, axioms in $\mathrm{PHP}^{n+1}_n \subseteq \mathrm{EPHP}_n$, root = $\bot$), $\mathrm{hts}(T_n) \le n$, and $\min\text{-leaf-depth}(u) \le n$ for every node $u \in T_n$.
3. Base cases $n = 1, 2, 3$: exact $k$-resolution saturation certificates proving $\mathrm{whd}(\mathrm{EPHP}_1) \ge 1$, $\mathrm{whd}(\mathrm{EPHP}_2) \ge 2$, $\mathrm{whd}(\mathrm{EPHP}_3) \ge 3$ (checking closure condition (2) exhaustively over all clauses of length $\le n - 1$).
4. Exhaustive verification of Lemma 1 ($\mathrm{prev}^{\mathrm{par}}_l(b+1) = a \iff M_{\mathrm{par}}(q^l_{a,b}) = 1$) over all partial functions $\mathrm{par}$ for $n = 2$ ($4^2 = 16$), $n = 3$ ($5^3 = 125$), and $n = 4$ ($6^4 = 1296$).
5. Exact verification of Lemma 2 (`splice` Sublemma and `build_par_prime` invariants (a)–(c), (I1)–(I2), $|\mathrm{supp}(\mathrm{par}')| \le |V^+|$, and strict lexicographic decrease of $(\sum d, t)$ at every recursive step) across 55 deterministic runs covering cycles, self-loops, out-degree $\ge 2$, duplicate endpoints, and overshoot cases for $n = 4, 5, 6, 7$, plus 4 extremal Theorem 1 cases with $V_0^\bot$ cycles.
6. Exhaustive verification of Theorem 1 ($S_0 \cup \varphi \in \mathrm{SAT} \implies \forall i, S_0 \cup \varphi \cup \{D_i\} \in \mathrm{SAT}$) via the explicit `par''` construction across ALL satisfiable $\varphi$ with $n(\varphi) \le n - 1$ for $n = 2$ ($17 \times 3$) and $n = 3$ ($750 \times 4$), plus $7{,}740 \times 5$ satisfiable $\varphi$ (sizes $1, 2, 3$) across 9 representative partial functions for $n = 4$.

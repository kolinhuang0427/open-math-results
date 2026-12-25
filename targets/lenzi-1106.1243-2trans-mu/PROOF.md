# Proof: Modal $\mu$-Calculus Non-Collapse and Infinite Hierarchy on $2$-Transitive Graphs

We resolve both open questions posed in Giacomo Lenzi, *"On $P$-transitive graphs and applications"*, *GandALF 2011*, *EPTCS* **54**, `arXiv:1106.1243` (`17_5_final.tex:70-71, 169`), using Lenzi's exact definitions of $k$-transitivity, wellfoundedness, modal logic, $\mu$-calculus, and the fixpoint hierarchy $\Sigma_k, \Pi_k, \Delta_k$ (Sections 2–3).

Recall:
- A directed graph $G = (V, R)$ is **$2$-transitive** if whenever $x$ reaches $y$ in $3$ steps, $x$ reaches $y$ in at most $2$ steps (in particular, if every reachable pair is reachable in $1$ or $2$ steps, then $G$ is $2$-transitive).
- $G$ is **wellfounded** if it contains no infinite directed path.
- For modal formulas, modal depth $md(\alpha)$ is defined in Section 2.1. Two pointed Kripke models $(M, x)$ and $(N, y)$ are **$m$-bisimilar** ($M, x \leftrightarroweq_m N, y$) if:
  - for $m = 0$, $x$ and $y$ satisfy the same atoms;
  - for $m + 1$, $x$ and $y$ satisfy the same atoms, every $R$-successor of $x$ is $m$-bisimilar to some $R$-successor of $y$, and every $R$-successor of $y$ is $m$-bisimilar to some $R$-successor of $x$.
  By standard structural induction on $\alpha$, $M, x \leftrightarroweq_m N, y$ implies $(M, x \models \alpha \iff N, y \models \alpha)$ for every modal formula $\alpha$ with $md(\alpha) \le m$.

---

## Theorem 1 (Failure of de Jongh–Sambin on Wellfounded $2$-Transitive Graphs)

Over the class of finite wellfounded $2$-transitive graphs (with two atoms $P, Q$), the $\mu$-calculus does not collapse to modal logic. Specifically, the formula
$$\phi := \mu X.\ \big(Q \vee (P \wedge \langle\ \rangle X)\big)$$
is not equivalent to any modal formula on finite wellfounded $2$-transitive graphs.

### Proof

For each integer $d \ge 2$, define a finite Kripke model $M_d = (V_d, R_d, \mathrm{val}_d)$ with $|V_d| = 3d + 1$ vertices:
$$V_d := \{u_0, u_1, \dots, u_d\} \cup \{v_0, v_1, \dots, v_d\} \cup \{h_2, \dots, h_d\},$$
atomic valuation
$$\mathrm{val}_d(P) := \{u_1, \dots, u_d, v_1, \dots, v_d\}, \qquad \mathrm{val}_d(Q) := \{u_0\},$$
and edge relation $R_d$ consisting of:
1. $u_i \to u_{i-1}$ and $v_i \to v_{i-1}$ for all $1 \le i \le d$;
2. $u_i \to h_i$ and $v_i \to h_i$ for all $2 \le i \le d$;
3. $h_i \to u_j$ and $h_i \to v_j$ for all $2 \le i \le d$ and $0 \le j \le i - 2$;
4. $h_i \to h_j$ for all $2 \le i \le d$ and $2 \le j \le i - 1$.

**Step 1 (Wellfoundedness).** Define $\mathrm{rk} : V_d \to \mathbb{N}$ by $\mathrm{rk}(u_i) = \mathrm{rk}(v_i) = 2i$ ($0 \le i \le d$) and $\mathrm{rk}(h_i) = 2i - 1$ ($2 \le i \le d$). Every edge strictly decreases $\mathrm{rk}$:
- $u_i \to u_{i-1}$ and $v_i \to v_{i-1}$: $2i > 2i - 2$;
- $u_i \to h_i$ and $v_i \to h_i$: $2i > 2i - 1$;
- $h_i \to u_j, v_j$ ($j \le i - 2$): $2i - 1 > 2i - 4 \ge 2j$;
- $h_i \to h_j$ ($j \le i - 1$): $2i - 1 > 2i - 3 \ge 2j - 1$.

Hence $M_d$ is finite and acyclic, therefore wellfounded.

**Step 2 ($2$-transitivity).** For each $2 \le i \le d$, set
$$S_i := \{u_j, v_j : 0 \le j \le i - 2\} \cup \{h_j : 2 \le j \le i - 1\} = \mathrm{Succ}(h_i).$$
We check that $S_i$ is closed under $R_d$-successors:
- if $u_j \in S_i$ ($0 \le j \le i - 2$), its successors are contained in $\{u_{j-1}, h_j\} \subseteq S_i$ (as $j - 1 \le i - 3 < i - 2$ and $j \le i - 2 \le i - 1$); symmetrically for $v_j \in S_i$;
- if $h_j \in S_i$ ($2 \le j \le i - 1$), its successors are $S_j \subseteq S_i$.

Now check reachability from every $x \in V_d$:
- $x \in \{u_0, v_0\}$: no outgoing edges.
- $x \in \{u_1, v_1\}$: only reachable vertex is $u_0$ resp. $v_0$ ($1$ step).
- $x = h_i$ ($i \ge 2$): since $S_i = \mathrm{Succ}(h_i)$ is forward-closed, every vertex reachable from $h_i$ lies in $S_i$ and is reached in **$1$ step**.
- $x = u_i$ ($i \ge 2$): $\mathrm{Succ}(u_i) = \{u_{i-1}, h_i\}$. Moreover, $\mathrm{Succ}(u_{i-1}) \subseteq S_i$ (for $i = 2$, $\mathrm{Succ}(u_1) = \{u_0\} \subseteq S_2$; for $i \ge 3$, $\mathrm{Succ}(u_{i-1}) = \{u_{i-2}, h_{i-1}\} \subseteq S_i$) and $\mathrm{Succ}(h_i) = S_i$. Since $S_i$ is forward-closed, every vertex reachable from $u_i$ is either in $\{u_{i-1}, h_i\}$ ($1$ step) or in $S_i$ (**$2$ steps**, via $u_i \to h_i \to y$).
- $x = v_i$ ($i \ge 2$): symmetric.

Thus every pair $(x, y)$ with $x$ reaching $y$ in $\ge 1$ steps is connected by a path of length $1$ or $2$. In particular, $M_d$ is $2$-transitive.

**Step 3 (Separation by $\phi$).** Compute the Kleene approximants of $\phi = \mu X.\ (Q \vee (P \wedge \langle\ \rangle X))$: $X_0 = \emptyset$ and $X_{r+1} = \{u_0\} \cup (\mathrm{val}_d(P) \cap \{x : \mathrm{Succ}(x) \cap X_r \neq \emptyset\})$. By induction on $r \ge 1$,
$$X_r = \{u_0, u_1, \dots, u_{\min(r-1, d)}\}.$$
Indeed, $X_1 = \{u_0\}$; for the inductive step, every $h_i$ fails $P$ (so $h_i \notin X_r$), hence $v_i$ ($i \ge 1$) has no successor in $X_r$ (so $v_i \notin X_{r+1}$), while $u_i$ ($i \ge 1$) has a successor in $X_r$ iff $u_{i-1} \in X_r$, i.e., $i \le r$. Thus $\llbracket \phi \rrbracket_{M_d} = \{u_0, \dots, u_d\}$, so $M_d, u_d \models \phi$ and $M_d, v_d \not\models \phi$.

**Step 4 ($(d-1)$-bisimilarity).** We prove $M_d, u_k \leftrightarroweq_{k-1} M_d, v_k$ for all $1 \le k \le d$ by induction on $k$:
- $k = 1$: both $u_1$ and $v_1$ satisfy $P$ and $\neg Q$, so $M_d, u_1 \leftrightarroweq_0 M_d, v_1$.
- $k \ge 2$: both $u_k$ and $v_k$ satisfy $P$ and $\neg Q$; their successor sets are $\{u_{k-1}, h_k\}$ and $\{v_{k-1}, h_k\}$. Matching $h_k$ with $h_k$ (reflexivity of $\leftrightarroweq_{k-2}$) and $u_{k-1}$ with $v_{k-1}$ (inductive hypothesis) gives $M_d, u_k \leftrightarroweq_{k-1} M_d, v_k$.

If a modal formula $\alpha$ satisfied $\alpha =_{W2T} \phi$, choosing $d = \max(2, md(\alpha) + 1)$ yields $M_d, u_d \leftrightarroweq_{md(\alpha)} M_d, v_d$, forcing $M_d, u_d \models \alpha \iff M_d, v_d \models \alpha$, contradicting $M_d, u_d \models \phi$ and $M_d, v_d \not\models \phi$. $\square$

---

## Theorem 2 (Infinite Fixpoint Hierarchy on $2$-Transitive Graphs)

Over the class of $2$-transitive graphs, the $\mu$-calculus fixpoint hierarchy is infinite: for every integer $k \ge 2$, the formula $\neg W_{k+2}^P$ (belonging to $\overline{\mathcal{C}}_{k+2}$, where $\overline{\Sigma}_r := \Pi_r$ and $\overline{\Pi}_r := \Sigma_r$) is not equivalent over $2$-transitive graphs to any formula in $\mathcal{C}_k$ (where $\mathcal{C}_r := \Sigma_r$ for even $r$ and $\mathcal{C}_r := \Pi_r$ for odd $r$). In particular, the fixpoint hierarchy does not collapse to any finite level over $2$-transitive graphs.

### Proof

Fix an integer $k \ge 2$ and let the finite set of atoms be
$$A_k := \big(\{c, d\} \times \{0, \dots, k - 1\}\big) \cup \{P\}.$$
Let $M_k$ be the complete metric space of all complete binary trees $T : \{0, 1\}^* \to \{c, d\} \times \{0, \dots, k - 1\}$ (each vertex $u \in \{0, 1\}^*$ satisfies the unique atom $T(u) \in \{c, d\} \times \{0, \dots, k - 1\}$ **and** the atom $P$, and no other atom in $A_k$), with ultrametric $d(T, T') = 0$ if $T = T'$ and $d(T, T') = 2^{-j}$ where $j \ge 0$ is the minimal depth at which $T$ and $T'$ differ.

For any tree $T \in M_k$, define its **hubbed completion** $T' := (V', R', \mathrm{val}')$ by adding one fresh vertex $h \notin \{0, 1\}^*$:
- $V' := \{0, 1\}^* \cup \{h\}$;
- $R' := \{(u, u0), (u, u1), (u, h), (h, u) : u \in \{0, 1\}^*\}$;
- on $u \in \{0, 1\}^*$, $\mathrm{val}'$ assigns $T(u)$ and $P$; on $h$, $\mathrm{val}'$ assigns **no** atoms (in particular, $h \models \neg P$).

**Claim A ($T'$ is $2$-transitive).** For any $u, v \in \{0, 1\}^*$: $u \to h \to v$ has length $2$; $u \to h$ and $h \to v$ have length $1$; and $h \to \varepsilon \to h$ has length $2$. Thus every ordered pair of vertices in $T'$ is connected by a path of length $1$ or $2$, so $T'$ is $2$-transitive.

Define the relativized Walukiewicz parity-game formula $W_k^P$ over $A_k$:
$$W_k^P := \sigma_{k-1} X_{k-1} \cdots \sigma_1 X_1.\ \nu X_0.\ \bigvee_{i=0}^{k-1} \Big( \mathrm{at}_i \wedge \big( (d \wedge \langle\ \rangle(P \wedge X_i)) \vee (c \wedge [\ ](\neg P \vee X_i)) \big) \Big),$$
where $\sigma_i = \nu$ for even $i$ and $\sigma_i = \mu$ for odd $i$, $\mathrm{at}_i := (c, i) \vee (d, i)$, $d := \bigvee_{i=0}^{k-1} (d, i)$, and $c := \bigvee_{i=0}^{k-1} (c, i)$. Let $\mathcal{C}_k := \Sigma_k$ if $k$ is even (so $k - 1$ is odd and $W_k^P \in \Sigma_k$) and $\mathcal{C}_k := \Pi_k$ if $k$ is odd (so $k - 1$ is even and $W_k^P \in \Pi_k$).

**Claim B (Parity-game equivalence).** For every $T \in M_k$, $T', \varepsilon \models W_k^P$ iff player $d$ has a winning strategy from the root $\varepsilon$ in the parity game $\mathcal{G}(T)$ on the complete binary tree $T$ (with player and priority at $u$ given by $T(u) \in \{c, d\} \times \{0, \dots, k - 1\}$, where player $d$ wins iff the greatest priority seen infinitely often is even).

*Proof.* Every $u \in \{0, 1\}^*$ satisfies $P$ and has $R'$-successors $\{u0, u1, h\}$, while $h \models \neg P$. Hence $\langle\ \rangle(P \wedge X_i)$ forbids player $d$ from moving to $h$ (allowing only $u0, u1$), and $[\ ](\neg P \vee X_i)$ makes any move by player $c$ to $h$ immediately winning for player $d$ (forcing $c$ to pick $u0$ or $u1$). Thus $T', \varepsilon \models W_k^P$ iff $T, \varepsilon \models W_k$, which by Walukiewicz's theorem holds iff player $d$ wins $\mathcal{G}(T)$ from $\varepsilon$. $\square$

**Claim C (Priority assignment for $\mathcal{C}_k$).** By renaming bound variables, assume each bound variable $X$ in a closed formula $\phi \in \mathcal{C}_k$ is bound exactly once as $\sigma_X X.\chi_X$ (with $\sigma_X \in \{\mu, \nu\}$). Define bottom-up along the free-variable dependency DAG:
$$\mathrm{prio}(X) := \max\Big(\{p_0(X)\} \cup \big\{\mathrm{prio}(Z) + \mathbf{1}[\sigma_Z \neq \sigma_X] \mid Z \text{ bound in } \chi_X,\ X \text{ free in } \chi_Z\big\}\Big),$$
where $p_0(\nu) = 0$ and $p_0(\mu) = 1$.

Check by induction on the recursive definition of $\Sigma_r, \Pi_r$ (Lenzi Section 2.3) that for every $r \ge 1$ and every formula $\psi$ (even with free variables) in $\Sigma_r$ (resp. $\Pi_r$):
- For every bound variable $X$ in $\psi$, $\mathrm{prio}(X) \le r$ and $\mathrm{prio}(X) \equiv p_0(X) \pmod 2$.
- Moreover, for any $X$ in $\psi$: if $\psi \in \Sigma_r$ and $r$ is even, then $\mathrm{prio}(X) \le r - 1$; if $\psi \in \Pi_r$ and $r$ is odd, then $\mathrm{prio}(X) \le r - 1$.

*Verification of the induction:*
- Base $r = 0$: no bound variables.
- Composition $\psi(\alpha / Y)$ with $\psi, \alpha$ in the same class $\Sigma_r$ (resp. $\Pi_r$): by renaming bound variables (giving each substituted copy of $\alpha$ distinct fresh bound variables when $Y$ occurs multiple times in $\psi$), assume all bound variables of $\alpha$ are fresh (not occurring in $\psi$) and all bound variables of $\psi$ are distinct from $Y$. By capture-avoidance, no variable free in $\alpha$ is bound at any occurrence of $Y$ in $\psi$. Consequently: (i) for any binder $Z$ of $\psi$ and any binder $W$ of $\alpha$ placed inside $\chi_Z$, we have $Z \notin \mathrm{FV}(\alpha)$ and hence $Z \notin \mathrm{FV}(\chi_W)$; (ii) no binder $W$ of $\alpha$ occurs in $\psi$; and (iii) for any two binders $Z, Z'$ of $\psi$ with $Z'$ inside $\chi_Z$, substituting $\alpha$ for $Y$ cannot add $Z$ to $\mathrm{FV}(\chi_{Z'})$ (again because $Z \notin \mathrm{FV}(\alpha)$ whenever $Y$ occurs in $\chi_{Z'}$). Thus the free-variable dependency DAG of $\psi(\alpha/Y)$ is the disjoint union of those of $\psi$ and $\alpha$, preserving all priority bounds and parities.
- Applying $\mu X.\psi$ to $\psi \in \Sigma_{r-1} \cup \Pi_{r-1}$ (producing $\Sigma_r$): every bound variable $Z$ of $\psi$ already satisfies $\mathrm{prio}(Z) \le r - 1$.
  - If $r$ is odd: $\mathrm{prio}(X) \le (r - 1) + 1 = r$ (odd, matching $p_0(\mu) = 1$).
  - If $r$ is even: any $Z$ in $\psi$ with $\sigma_Z = \mu$ has $\mathrm{prio}(Z) \le r - 1$ (giving $+0 \le r - 1$), and any $Z$ in $\psi$ with $\sigma_Z = \nu$ is even and $\le r - 1$, hence $\le r - 2$ (giving $+1 \le r - 1$).
- Applying $\nu X.\psi$ to $\psi \in \Sigma_{r-1} \cup \Pi_{r-1}$ (producing $\Pi_r$): dual.

In particular, for every closed formula $\phi \in \mathcal{C}_k$ ($k \ge 2$) over any atomic vocabulary (specifically $A_{k+2}$ below), every bound variable $X$ of $\phi$ satisfies $\mathrm{prio}(X) \in \{0, \dots, k - 1\}$, with $\mathrm{prio}(X)$ even iff $\sigma_X = \nu$ and odd iff $\sigma_X = \mu$. Define the **$+2$-shifted priority**
$$\mathrm{prio}'(X) := \mathrm{prio}(X) + 2$$
(equivalently, replace $p_0(\nu) = 0, p_0(\mu) = 1$ with $p_0'(\nu) = 2, p_0'(\mu) = 3$). Then every bound variable $X$ of $\phi \in \mathcal{C}_k$ satisfies
$$\mathrm{prio}'(X) \in \{2, 3, \dots, k + 1\} \subseteq \{0, 1, \dots, k + 1\},$$
with $\mathrm{prio}'(X)$ even iff $\sigma_X = \nu$ and odd iff $\sigma_X = \mu$. Crucially, every fixpoint priority satisfies $\mathrm{prio}'(X) \ge 2 > 1 > 0$, so neither $(c, 0)$-nodes nor $(d, 1)$-hub spines can override any fixpoint priority.

**Remark (Correctness of evaluation game with $\mathrm{prio}'$).** In the evaluation game $E(T', \varepsilon, \phi)$ where each fixpoint position $(w, \sigma_X X.\chi_X)$ receives priority $\mathrm{prio}'(X) \ge 2$ and all other positions receive priority $0$ or $1$ (with a satisfied literal entering a $(d, 0)$-sink and a falsified literal entering a $(c, 1)$-sink), consider any infinite play $\pi$ that does not enter a literal sink. Because $\phi$ is finite and variable bindings are unique, there is a unique outermost variable $X$ (closest to the root of $\phi$'s syntax tree) whose binding $\sigma_X X.\chi_X$ is visited infinitely often. After some finite prefix, $\pi$ visits no binding strictly outside $\sigma_X X.\chi_X$, so it remains inside $\sigma_X X.\chi_X$ and every other variable $Y$ visited infinitely often has $\sigma_Y Y.\chi_Y$ strictly inside $\chi_X$. We prove $\mathrm{prio}(Y) \le \mathrm{prio}(X)$ by induction on the number of enclosing binders strictly between $\sigma_Y Y.\chi_Y$ and $\sigma_X X.\chi_X$. After each visit to $\sigma_Y Y.\chi_Y$ in this tail, $\pi$ must eventually visit $\sigma_X X.\chi_X$, which lies outside $\sigma_Y Y.\chi_Y$; the first step leaving $\sigma_Y Y.\chi_Y$ can only unfold a free variable $W$ occurring in $\chi_Y$ whose unique binding $\sigma_W W.\chi_W$ is a strict ancestor of $\sigma_Y Y.\chi_Y$ and lies at or below $\sigma_X X.\chi_X$. Since $\chi_Y$ has only finitely many free variables and $\sigma_Y Y.\chi_Y$ is visited infinitely often, by pigeonhole some such $W$ is visited infinitely often. Then $Y$ is bound in $\chi_W$ and $W$ is free in $\chi_Y$, so $\mathrm{prio}(W) \ge \mathrm{prio}(Y) + \mathbf{1}[\sigma_Y \neq \sigma_W] \ge \mathrm{prio}(Y)$, and the inductive hypothesis (or $W = X$) gives $\mathrm{prio}(X) \ge \mathrm{prio}(W) \ge \mathrm{prio}(Y)$. Adding $2$ yields $\mathrm{prio}'(Y) \le \mathrm{prio}'(X)$. Since all non-fixpoint positions carry priority $\in \{0, 1\} < 2 \le \mathrm{prio}'(X)$, the maximum priority seen infinitely often in $\pi$ is **exactly** $\mathrm{prio}'(X)$, which is even iff $\sigma_X = \nu$. Hence player $d$ wins $E(T', \varepsilon, \phi)$ iff $T', \varepsilon \models \phi$ (by the standard parity-game characterization of $\mu$-calculus, e.g. Emerson–Jutla / Arnold 1999 / Bradfield–Stirling 2006).

**Claim D (Contraction $G_\phi : M_{k+2} \to M_{k+2}$).** Fix a closed formula $\phi \in \mathcal{C}_k$ over $A_{k+2}$, and replace $\phi$ by $\phi_0 := \phi \wedge (P \vee \neg P)$ (which is equivalent to $\phi$ on all models, still lies in $\mathcal{C}_k$, and has $\wedge$ at the root). Fix an injective map $n : \{0, 1\}^* \to \mathbb{N}$ satisfying $n(v) \ge |v| + 2$ for all $v \in \{0, 1\}^*$ (explicitly, $n(v) := b(v) + 1$, where $b(v) \ge 1$ is the positive integer whose binary representation is $1 \cdot v$, so $b(v) \ge 2^{|v|} \ge |v| + 1$ and $n(v) \ge |v| + 2$; e.g. $n(\varepsilon) = 2, n(0) = 3, n(1) = 4, n(00) = 5, \dots$).

Write $C_{d,0}$ (resp. $C_{c,1}, C_{c,0}, C_{d,1}$) for the complete binary tree constantly labeled $(d, 0)$ (resp. $(c, 1), (c, 0), (d, 1)$). For $T \in M_{k+2}$, $w \in V' = \{0, 1\}^* \cup \{h\}$, and any subformula $\psi$ of $\phi_0$, define the complete binary tree $I(T, w, \psi) \in M_{k+2}$ coinductively (padding any 1-child node with a losing sink: $C_{c,0}$ for a $c$-node, $C_{d,1}$ for a $d$-node):

1. **Literals $\ell \in \{a, \neg a : a \in A_{k+2}\}$:** $C_{d,0}$ if $T', w \models \ell$; else $C_{c,1}$.
2. **Variables $X$ (bound by $\sigma_X X.\chi_X$):** root $(c, 0)$, left child $I(T, w, \sigma_X X.\chi_X)$, right child $C_{c,0}$.
3. **Fixpoints $\sigma_X X.\chi_X$:** root $(c, \mathrm{prio}'(X))$, left child $I(T, w, \chi_X)$, right child $C_{c,0}$. (Here $\mathrm{prio}'(X) \in \{2, \dots, k + 1\} \subseteq \{0, \dots, k + 1\}$, so the label belongs to $\{c, d\} \times \{0, \dots, k + 1\}$.)
4. **Boolean connectives:** $\psi_1 \vee \psi_2$ has root $(d, 0)$ and children $I(T, w, \psi_1), I(T, w, \psi_2)$; $\psi_1 \wedge \psi_2$ has root $(c, 0)$ and children $I(T, w, \psi_1), I(T, w, \psi_2)$.
5. **Modalities at $u \in \{0, 1\}^*$ (3 successors $u0, u1, h$ in $T'$):**
   - For $\langle\ \rangle \chi$: root $(d, 0)$; left child is $(d, 0)$ with children $I(T, u0, \chi), I(T, u1, \chi)$; right child is $(d, 0)$ with children $I(T, h, \chi), C_{d,1}$.
   - For $[\ ] \chi$: root $(c, 0)$; left child is $(c, 0)$ with children $I(T, u0, \chi), I(T, u1, \chi)$; right child is $(c, 0)$ with children $I(T, h, \chi), C_{c,0}$.
   *(Every child $I(T, u0, \chi), I(T, u1, \chi), I(T, h, \chi)$ is attached at exact depth $2$.)*
6. **Modalities at the hub $h$ (successors $\{v : v \in \{0, 1\}^*\}$ in $T'$):**
   - For $\langle\ \rangle \chi$: root $(d, 0)$ with left child $C_{d,1}$ and right child equal to an infinite spine $(z_s)_{s \ge 1}$ of $(d, 1)$-nodes, where for each $s \ge 1$, the right child of $z_s$ is $z_{s+1}$, and the left child of $z_s$ (at depth $s + 1$) is $I(T, v, \chi)$ if $s + 1 = n(v)$ (for the unique $v \in \{0, 1\}^*$), and $C_{d,1}$ otherwise.
   - For $[\ ] \chi$: same construction with $(c, 0)$ root, $(c, 0)$ spine nodes, and $C_{c,0}$ sinks.

Set $G_\phi(T) := I(T, \varepsilon, \phi_0) \in M_{k+2}$. Notice $I$ is productive (every recursive call lies at depth $\ge 1$, and variable-to-fixpoint cycles increase depth by $2$), so $G_\phi(T)$ is a well-defined element of $M_{k+2}$.

**Equivalence of $\mathcal{G}(G_\phi(T))$ and $E(T', \varepsilon, \phi_0)$.** Every play $\pi$ in $\mathcal{G}(G_\phi(T))$ from $\varepsilon$ falls into one of four cases:
- *(i) Literal sink:* entering $C_{d,0}$ (when $T', w \models \ell$) yields max i.o. priority $0$ ($d$ wins); entering $C_{c,1}$ (when $T', w \not\models \ell$) yields max i.o. priority $1$ ($c$ wins).
- *(ii) Padding sink:* entering $C_{c,0}$ (chosen by $c$) yields max i.o. priority $0$ ($d$ wins, $c$ loses); entering $C_{d,1}$ (chosen by $d$) yields max i.o. priority $1$ ($c$ wins, $d$ loses).
- *(iii) Unexited hub spine:* remaining forever on a $(d, 1)$-spine (chosen by $d$ at $\langle\ \rangle\chi$ at $h$) yields max i.o. priority $1$ ($d$ loses); remaining forever on a $(c, 0)$-spine (chosen by $c$ at $[\ ]\chi$ at $h$) yields max i.o. priority $0$ ($c$ loses, $d$ wins).
- *(iv) Exiting every hub spine and avoiding all sinks:* $\pi$ corresponds bijectively to an infinite play $\hat{\pi}$ of $E(T', \varepsilon, \phi_0)$ (traversing $z_1, \dots, z_{n(v)-1}$ to exit left into $I(T, v, \chi)$ simulates picking successor $v \in \{0, 1\}^*$ of $h$, and each depth-$2$ gadget simulates picking a successor in $\{u0, u1, h\}$). Since all non-fixpoint transitions strictly decrease syntax size unless passing through a variable-to-fixpoint unfolding, $\hat{\pi}$ visits at least one fixpoint node infinitely often. By the Remark above, the maximum priority seen infinitely often along $\pi$ is **exactly** $\mathrm{prio}'(X) \ge 2$ for the unique outermost infinitely-visited binder $X$ — the $(d, 1)$-spine nodes (priority $1$) and $(c, 0)$-nodes (priority $0$) visited along $\pi$ are strictly dominated by $\mathrm{prio}'(X) \ge 2$ and never alter the parity!

Consequently, a winning strategy for player $d$ in $E(T', \varepsilon, \phi_0)$ induces a winning strategy for player $d$ in $\mathcal{G}(G_\phi(T))$ (avoiding $C_{d,1}$-sinks and exiting each $(d, 1)$-spine at $z_{n(v)-1}$ for its chosen successor $v$), and symmetrically a winning strategy for player $c$ in $E(T', \varepsilon, \phi_0)$ induces a winning strategy for player $c$ in $\mathcal{G}(G_\phi(T))$ (avoiding $C_{c,0}$-sinks and exiting each $(c, 0)$-spine at $z_{n(v)-1}$). Therefore player $d$ wins $\mathcal{G}(G_\phi(T))$ from $\varepsilon$ iff player $d$ wins $E(T', \varepsilon, \phi_0)$ iff $T', \varepsilon \models \phi_0 \iff T', \varepsilon \models \phi$.

**Contraction proof.** Write $S =_m S'$ if trees $S, S'$ agree on all nodes of depth $\le m$ (inclusive). Define $|u|$ as string length for $u \in \{0, 1\}^*$ and $|h| := 0$. We prove by strong induction on $m \ge 0$:

> For all $K \ge 0$, all $T, T' \in M_{k+2}$ with $T =_K T'$, all $w \in V'$ with $|w| \le K$, and all subformulas $\psi$ of $\phi_0$: if $m \le K - |w| + 1$, then $I(T, w, \psi) =_m I(T', w, \psi)$.

*Proof.*
- Case (1), literal $\ell$: if $w = h$, the label depends only on $\ell$; if $w \in \{0, 1\}^*$, $|w| \le K$ and $T =_K T'$ give $T(w) = T'(w)$. So $I(T, w, \ell) = I(T', w, \ell)$ at all depths.
- Cases (2), (3), (4): root label depends only on $\psi$. If $m = 0$, done. If $m \ge 1$, each non-sink child is $I(T, w, \chi)$ at depth $1$, requiring depth $m' = m - 1 < m$. We have $m' = m - 1 \le K - |w| < K - |w| + 1$ and $|w| \le K$, so IH applies.
- Case (5), modality at $u \in \{0, 1\}^*$: all labels at depths $0$ and $1$ depend only on $\psi$. If $m \le 1$, done. If $m \ge 2$, set $m' = m - 2 \ge 0$.
  - For $v \in \{u0, u1\}$: $|v| = |u| + 1$, so $m' = m - 2 \le K - |u| - 1 = K - |v| < K - |v| + 1$; since $m' \ge 0$, also $|v| \le K$. IH gives $I(T, v, \chi) =_{m'} I(T', v, \chi)$.
  - For $w' = h$: $|h| = 0 \le K$, and $m' = m - 2 \le K - |u| - 1 < K - 0 + 1$. IH gives $I(T, h, \chi) =_{m'} I(T', h, \chi)$.
- Case (6), modality at $h$: root label and all spine/sink labels depend only on $\psi$. For any $v \in \{0, 1\}^*$ attached at depth $n(v)$: if $n(v) > m$, it does not affect depths $\le m$. If $n(v) \le m$, then since $|h| = 0$,
  $$|v| + 2 \le n(v) \le m \le K + 1 \implies |v| \le K - 1 < K,$$
  and $m' := m - n(v)$ satisfies $0 \le m' < m$ (as $n(v) \ge 2$) and
  $$m' \le (K + 1) - (|v| + 2) = K - |v| - 1 < K - |v| + 1.$$
  IH gives $I(T, v, \chi) =_{m'} I(T', v, \chi)$. $\square$

Now take any distinct $T, T' \in M_{k+2}$, and let $j \ge 0$ be the minimal depth at which $T$ and $T'$ differ, so $d(T, T') = 2^{-j}$.
- If $j = 0$: since $\phi_0 = \phi \wedge (P \vee \neg P)$ has root label $(c, 0)$ independent of $T$, $G_\phi(T)$ and $G_\phi(T')$ agree at depth $0$, so $d(G_\phi(T), G_\phi(T')) \le 2^{-1} = \frac{1}{2} d(T, T')$.
- If $j \ge 1$: set $K = j - 1 \ge 0$, so $T =_K T'$. Applying the claim to $w = \varepsilon$ ($|w| = 0 \le K$) and $m = K + 1 = j$ gives $G_\phi(T) =_j G_\phi(T')$. Thus the minimal differing depth is $\ge j + 1$, so $d(G_\phi(T), G_\phi(T')) \le 2^{-(j+1)} = \frac{1}{2} d(T, T')$.

Hence $G_\phi$ is a $\frac{1}{2}$-contraction on the nonempty complete metric space $M_{k+2}$.

**Conclusion of Theorem 2.** Suppose for contradiction that $\neg W_{k+2}^P$ is equivalent over all $2$-transitive graphs to some closed formula $\phi \in \mathcal{C}_k$ (over $A_{k+2}$). By the Banach Fixpoint Theorem, there exists $T_0 \in M_{k+2}$ with $G_\phi(T_0) = T_0$. Since $T_0'$ is $2$-transitive (Claim A),
$$T_0', \varepsilon \models \neg W_{k+2}^P \iff T_0', \varepsilon \models \phi \iff G_\phi(T_0)', \varepsilon \models W_{k+2}^P \iff T_0', \varepsilon \models W_{k+2}^P,$$
a contradiction (using Claim B for $k + 2$ and Claim D). Thus $\neg W_{k+2}^P$ (in NNF via De Morgan duals, which belongs to $\overline{\mathcal{C}}_{k+2}$, i.e. $\Pi_{k+2}$ if $k$ is even and $\Sigma_{k+2}$ if $k$ is odd) is not equivalent over $2$-transitive graphs to any formula in $\mathcal{C}_k$. In particular, for any finite level $m \ge 0$, setting $k := \max(2, m + 1)$ gives $\Sigma_m \cup \Pi_m \subseteq \mathcal{C}_k$, so $\neg W_{k+2}^P \notin \Sigma_m \cup \Pi_m$ over $2$-transitive graphs. Therefore the fixpoint hierarchy does not collapse to any finite level — it is infinite over $2$-transitive graphs (directly answering Lenzi's open question). *(Note: $W_{k+2}^P$ uses $k + 2$ priorities $\{0, \dots, k + 1\}$ and belongs to $\mathcal{C}_{k+2}$ with exact nesting depth $k + 2$, matching the $k + 2$ alternating fixpoints; in `17_5_final.tex:378, 400` Lenzi writes $\{0, \dots, n\}$ for $\Sigma_n$, a harmless off-by-one. Also note that this $+2$-shift argument proves non-collapse to every finite level via $\overline{\mathcal{C}}_{k+2} \setminus \mathcal{C}_k \neq \emptyset$, and does not separately claim single-level $\Sigma_k \neq \Pi_k$.)* $\square$

---

## Bonus Theorem 3 (Polynomial-Time Reduction of Model Checking to $2$-Transitive Graphs)

Let $G = (V, R, \mathrm{val})$ be any nonempty finite graph and $\phi$ any $\mu$-calculus formula over atoms $A$. Introduce a fresh atom $P \notin A$ and a single fresh hub vertex $h \notin V$. Define
$$G' := (V \cup \{h\},\ R \cup \{(v, h), (h, v) : v \in V\},\ \mathrm{val}'),$$
where $\mathrm{val}'(a) = \mathrm{val}(a)$ for $a \in A$ and $\mathrm{val}'(P) = V$ (so $h \models \neg P$). Define $\phi^P$ by replacing every $\langle\ \rangle \psi$ with $\langle\ \rangle(P \wedge \psi)$ and every $[\ ]\psi$ with $[\ ](\neg P \vee \psi)$.

Then:
1. $G'$ and $\phi^P$ are computable in polynomial (in fact linear) time;
2. $G'$ is $2$-transitive (every ordered pair of vertices has a path of length $1$ or $2$ via $h$);
3. by immediate structural induction on $\psi$ (for any variable environment $\rho : \mathrm{Var} \to 2^{V \cup \{h\}}$ with $\rho|_V(X) := \rho(X) \cap V$, noting $\llbracket \psi^P \rrbracket_{G', \rho} \cap V = \llbracket \psi \rrbracket_{G, \rho|_V}$ since modalities only inspect successors in $V$ and fixpoints iterate over subsets of $V \cup \{h\}$ whose intersection with $V$ depends only on $V$), we have $G', v \models \phi^P \iff G, v \models \phi$ for every $v \in V$.

(Contrast with Lenzi Section 9, which notes that an analogous reduction to *transitive* graphs would be a major breakthrough.)

---

## Verification

Run `.venv/bin/python -B -W error -u targets/lenzi-1106.1243-2trans-mu/verify.py` (exact integer/set/string arithmetic, zero floats, zero divisions). It verifies:
1. For every $d = 2, \dots, 12$: $M_d$ has $3d+1$ vertices, is strictly acyclic (wellfounded), is $2$-transitive (every reachable pair has distance $\le 2$ by exact BFS), satisfies $\llbracket \phi \rrbracket_{M_d} = \{u_0, \dots, u_d\}$ (so $u_d \models \phi$, $v_d \not\models \phi$), and satisfies $M_d, u_k \leftrightarroweq_{k-1} M_d, v_k$ for all $1 \le k \le d$ via exact $m$-bisimulation table computation.
2. Exact hubbed-completion $G'$ checks on 8 diverse finite graphs (path, cycle, self-loop, disconnected, DAG, empty-edge, diamond, clique): $G'$ is $2$-transitive and satisfies $G', v \models \phi^P \iff G, v \models \phi$ for all $v \in V$ on multiple $\Sigma_1, \Pi_1, \Sigma_2, \Pi_2, \Sigma_3$ formulas.
3. Exact dependency-DAG `prio(X)` and $+2$-shifted `prio'(X) = prio(X) + 2` checks on representative $\Sigma_1, \Pi_1, \Sigma_2, \Pi_2, \Sigma_3, \Pi_3, \Sigma_4$ formulas (including capture-avoiding compositions and sibling fixpoints), verifying $\mathrm{prio}'(X) \in \{2, \dots, k + 1\}$ for $\mathcal{C}_k$.
4. Exact injectivity and bound $n(v) \ge |v| + 2$ for all binary strings $v \in \{0, 1\}^{\le 8}$ ($511$ nodes).
5. Exact finite-depth contraction check on `I(T, \varepsilon, \phi_0)` (with shifted priorities `prio' = {X: 3, Y: 2}`) for a $\Sigma_2$ formula containing $\mu, \nu, \langle\ \rangle, [\ ], P, \neg P$, confirming $T =_K T' \implies G_\phi(T) =_{K+1} G_\phi(T')$ across pairs differing at depths $0, 1, 2, 3, 4$.
6. Exact Zielonka parity-game semantic regression tests on the exact finite quotient of $G_\phi(T)$ (for constant trees $T$) confirming player $d$'s winner matches $T', \varepsilon \models \phi$ under shifted priorities `prio' = prio + 2` for $\phi_1 = \nu X.\ \langle\ \rangle(\neg P \wedge \langle\ \rangle X)$ (also confirming on `build_contraction_trunc` that `nu X` at `'0'` gets priority `0` vs `2` while $z_1$ at `'001011'` is `('d', 1)`, and that unshifted `shift=0` makes $d$ lose despite $T', \varepsilon \models \phi_1$), its dual $\phi_2 = \mu X.\ [\ ](\neg P \vee [\ ] X)$, $\phi_3 = \mu X.\ \langle\ \rangle(\neg P \wedge \langle\ \rangle X)$, $\phi_4 = \nu X.\ [\ ](\neg P \vee [\ ] X)$, and a $\Pi_2$ formula $\phi_5 = \nu X.\ \mu Y.\ ((P \wedge \langle\ \rangle(\neg P \wedge \langle\ \rangle X)) \vee (\neg P \wedge \langle\ \rangle Y))$ forced through the hub spine.

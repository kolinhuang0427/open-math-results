# Complete Proof: Polynomial-Time Asymmetric Unification Modulo One-Sided Distributivity

## 1. Problem Statement and Definitions

Let $\Sigma = \{+, \times\} \cup F_{\mathrm{free}}$ be a first-order signature where $+, \times$ are binary symbols and $F_{\mathrm{free}}$ is a set of free function symbols of arbitrary arity $k \ge 0$ (constants correspond to $k = 0$; elementary problems have $F_{\mathrm{free}} = \emptyset$). Let $\mathcal{X}$ be a countably infinite set of variables. Consider the theory decomposition $\Delta = R \uplus E$ from Marshall–Meadows–Narendran (`arXiv:1503.06687v2`, *LMCS* **11**(2:11)2015, §`asym_unif_sec`):
$$R = \{\, X \times (Y + Z) \longrightarrow (X \times Y) + (X \times Z) \,\}, \qquad E = \emptyset.$$

An **asymmetric $R, \emptyset$-unification problem** is a finite set of equations
$$S = \{\, s_1 =^{\downarrow} t_1, \dots, s_m =^{\downarrow} t_m \,\}$$
where each $s_i, t_i \in T(\Sigma, \mathcal{X})$ is given as a term tree or DAG of total node count $N$ (with every node labeled by a symbol in $\Sigma \cup \mathcal{X}$ and having pointers to its children). Let $S_{\mathrm{sym}} = \{s_1 =^{?} t_1, \dots, s_m =^{?} t_m\}$ be the underlying symmetric unification problem.

A substitution $\sigma : \mathcal{X} \to T(\Sigma, \mathcal{X})$ is an **asymmetric $R, \emptyset$-unifier** of $S$ iff for every $1 \le i \le m$:
1. $\sigma(s_i) =_R \sigma(t_i)$, and
2. $(t_i \downarrow_R)\sigma$ is $R$-irreducible (contains no subterm of the form $a \times (b + c)$).

A substitution $\sigma$ is **$R$-normalized** if $\sigma(X)$ is $R$-irreducible for every $X \in \mathcal{X}$. For a term $t$, let $\mathrm{root}(t)$ denote its top symbol ($t(\epsilon) \in \Sigma \cup \mathcal{X}$).

---

## 2. Convergence, Rigidity, and Invariants of $R$

**Lemma 1 (Convergence, Top-Symbol Rigidity, and Invariants).**
1. The rewrite system $R$ is terminating and confluent, so every term $t$ has a unique $R$-normal form $t \downarrow_R$. Moreover, $R$ is variable-preserving ($\mathrm{Var}(t \downarrow_R) = \mathrm{Var}(t)$) and $s =_R t \iff s \downarrow_R = t \downarrow_R$.
2. For any terms $u, v$, if $u =_R v$, then $\mathrm{root}(u \downarrow_R) = \mathrm{root}(v \downarrow_R)$. For any term $u$ and any substitution $\tau$:
   $$\mathrm{root}(u \downarrow_R) = + \implies \mathrm{root}((u\tau)\downarrow_R) = +,$$
   and if $u$ is an $R$-irreducible term of the form $u_1 \times u_2$, then $\mathrm{root}((u\tau)\downarrow_R) = + \iff \mathrm{root}((u_2\tau)\downarrow_R) = +$.
3. Define the free-symbol nesting depth $d_{\mathrm{free}} : T(\Sigma, \mathcal{X}) \to \mathbb{N}$ and the $+$-height $h_+ : T(\Sigma, \mathcal{X}) \to \mathbb{N}$ by
   $$\begin{aligned}
   d_{\mathrm{free}}(X) &= 0, & d_{\mathrm{free}}(f(t_1,\dots,t_k)) &= 1 + \max_{1 \le j \le k} d_{\mathrm{free}}(t_j) \;\;(f \in F_{\mathrm{free}},\; \max\emptyset = 0), \\
   d_{\mathrm{free}}(t_1 + t_2) &= \max(d_{\mathrm{free}}(t_1), d_{\mathrm{free}}(t_2)), & d_{\mathrm{free}}(t_1 \times t_2) &= d_{\mathrm{free}}(t_2), \\[4pt]
   h_+(X) &= 0, & h_+(f(t_1,\dots,t_k)) &= 0 \;\;(f \in F_{\mathrm{free}}), \\
   h_+(t_1 + t_2) &= 1 + \max(h_+(t_1), h_+(t_2)), & h_+(t_1 \times t_2) &= h_+(t_2).
   \end{aligned}$$
   Then $s =_R t \implies d_{\mathrm{free}}(s) = d_{\mathrm{free}}(t)$ and $h_+(s) = h_+(t)$.
4. Let $|t| \ge 1$ denote the tree size (number of symbol/variable occurrences) of $t$. For any $R$-normalized terms $u, v, w_1, \dots, w_k$ and any $f \in F_{\mathrm{free}}$ of arity $k$:
   - $|(u + v)\downarrow_R| > \max(|u|, |v|)$,
   - $|(u \times v)\downarrow_R| > \max(|u|, |v|)$,
   - $|f(w_1,\dots,w_k)\downarrow_R| > \max_{1 \le j \le k} |w_j|$ for every $k \ge 1$.

*Proof.*
(1) Define the weight $w : T(\Sigma, \mathcal{X}) \to \mathbb{Z}_{\ge 2}$ by $w(X) = 2$, $w(f(t_1,\dots,t_k)) = 2 + \sum_{j=1}^k w(t_j)$ for $f \in F_{\mathrm{free}}$ (so $w(c) = 2$ for constants), $w(s + t) = w(s) + w(t) + 1$, and $w(s \times t) = w(s) \cdot w(t)$. Clearly $w(t) \ge 2$ for all $t$, and $w$ is strictly monotone in every argument for every symbol in $\Sigma$. For the single rule of $R$,
$$w(X \times (Y + Z)) = w(X)(w(Y) + w(Z) + 1) = w(X)w(Y) + w(X)w(Z) + w(X) > w(X)w(Y) + w(X)w(Z) + 1 = w((X \times Y) + (X \times Z))$$
since $w(X) \ge 2 > 1$. Hence every $R$-step strictly decreases $w$, proving termination. Because the left-hand side $X \times (Y + Z)$ is left-linear and its only non-variable proper subterm $Y + Z$ is $+$-rooted (so it cannot unify with the $\times$-rooted left-hand side), $R$ has no non-trivial critical pairs; by orthogonality (or Newman's lemma on joinable variable-overlaps), $R$ is confluent. The left- and right-hand sides share variable set $\{X, Y, Z\}$, so $R$ is variable-preserving.

(2) The first claim is immediate from (1). If $\mathrm{root}(u \downarrow_R) = +$, write $u \downarrow_R = a + b$. Then $(u\tau) =_R (u \downarrow_R)\tau = a\tau + b\tau$. Because the left-hand side of $R$ is $\times$-rooted, no $R$-step applies at the root of any $+$-rooted term; hence $(a\tau + b\tau)\downarrow_R = (a\tau)\downarrow_R + (b\tau)\downarrow_R$, whose root is $+$. Next, let $u = u_1 \times u_2$ be $R$-irreducible (so $u_1, u_2$ are $R$-irreducible and $\mathrm{root}(u_2) \neq +$). Let $a = (u_1\tau)\downarrow_R$ and $b = (u_2\tau)\downarrow_R$. Write $b$ as a binary $+$-tree whose leaves $b_1, \dots, b_r$ ($r \ge 1$) are $R$-irreducible and not $+$-rooted (if $\mathrm{root}(b) \neq +$, then $r = 1$ and $b_1 = b$). Applying $R$ repeatedly pushes $a \times (-)$ down through every $+$-node of $b$, producing the exact same binary $+$-tree shape with leaves $a \times b_1, \dots, a \times b_r$. Since $a$ and each $b_j$ are $R$-irreducible and $\mathrm{root}(b_j) \neq +$, every leaf $a \times b_j$ is $R$-irreducible and $\times$-rooted; thus the resulting term is $(a \times b)\downarrow_R = ((u_1 \times u_2)\tau)\downarrow_R$. Its root is $+$ iff the $+$-tree is non-trivial ($r \ge 2$), i.e., iff $\mathrm{root}(b) = +$.

(3) It suffices to check that $d_{\mathrm{free}}$ and $h_+$ are invariant under one rewrite step $s \to_R s'$: at the redex itself,
$$d_{\mathrm{free}}(a \times (b + c)) = \max(d_{\mathrm{free}}(b), d_{\mathrm{free}}(c)) = \max(d_{\mathrm{free}}(a \times b), d_{\mathrm{free}}(a \times c)) = d_{\mathrm{free}}((a \times b) + (a \times c)),$$
$$h_+(a \times (b + c)) = h_+(b + c) = 1 + \max(h_+(b), h_+(c)) = 1 + \max(h_+(a \times b), h_+(a \times c)) = h_+((a \times b) + (a \times c)).$$
By congruence of $d_{\mathrm{free}}$ and $h_+$, replacing a subterm with equal values leaves both unchanged at every ancestor position.

(4) For $+$ and $f \in F_{\mathrm{free}}$, $(u + v)\downarrow_R = u + v$ and $f(w_1,\dots,w_k)\downarrow_R = f(w_1,\dots,w_k)$, so the inequalities hold strictly by the root node. For $\times$, decompose $v$ as a binary $+$-tree of $r \ge 1$ non-$+$-rooted $R$-irreducible leaves $v_1, \dots, v_r$ and $r - 1$ internal $+$-nodes, so $|v| = (r - 1) + \sum_{j=1}^r |v_j|$. By the computation in (2), $(u \times v)\downarrow_R$ is a binary $+$-tree of $r - 1$ internal $+$-nodes with leaves $u \times v_1, \dots, u \times v_r$, so
$$|(u \times v)\downarrow_R| = (r - 1) + \sum_{j=1}^r (1 + |u| + |v_j|) = |v| + r(1 + |u|).$$
Since $r \ge 1$, $|u| \ge 1$, and $|v| \ge 1$, this strictly exceeds both $|u|$ and $|v|$. $\square$

---

## 3. Exact Forbidden-Variable Characterization

For any term $t \in T(\Sigma, \mathcal{X})$ (tree or DAG), recursively define two subsets of $\mathrm{Var}(t)$:
- **Top-level $+$-leaves** $P(t)$:
  $$P(X) = \{X\}, \quad P(f(t_1,\dots,t_k)) = \emptyset \;\;(f \in F_{\mathrm{free}}), \quad P(t_1 + t_2) = P(t_1) \cup P(t_2), \quad P(t_1 \times t_2) = \emptyset.$$
- **Forbidden (right-factor) variables** $F(t)$:
  $$F(X) = \emptyset, \quad F(f(t_1,\dots,t_k)) = \bigcup_{j=1}^k F(t_j) \;\;(f \in F_{\mathrm{free}}), \quad F(t_1 + t_2) = F(t_1) \cup F(t_2), \quad F(t_1 \times t_2) = F(t_1) \cup F(t_2) \cup P(t_2).$$

For a problem $S = \{s_1 =^{\downarrow} t_1, \dots, s_m =^{\downarrow} t_m\}$, set $F(S) = \bigcup_{i=1}^m F(t_i)$.

**Lemma 2 (DAG Computation and Exactness of $F(t)$).**
1. For every term $t \in T(\Sigma, \mathcal{X})$, $P(t \downarrow_R) = P(t)$ and $F(t \downarrow_R) = F(t)$.
2. For every $R$-normalized substitution $\sigma$, $(t \downarrow_R)\sigma$ is $R$-irreducible iff $\mathrm{root}(\sigma(X)) \neq +$ for every $X \in F(t)$.
3. Given $S$ as term trees or a DAG of $N$ nodes, $F(S)$ is computable in $O(N)$ time (without computing $t_i \downarrow_R$).

*Proof.*
(1) Structural induction on $t$.
- $t = X$: $t \downarrow_R = X$, trivial.
- $t = f(t_1,\dots,t_k)$ ($f \in F_{\mathrm{free}}$): $t \downarrow_R = f(t_1 \downarrow_R, \dots, t_k \downarrow_R)$, so $P(t \downarrow_R) = \emptyset = P(t)$ and $F(t \downarrow_R) = \bigcup_j F(t_j \downarrow_R) = \bigcup_j F(t_j) = F(t)$.
- $t = t_1 + t_2$: $t \downarrow_R = (t_1 \downarrow_R) + (t_2 \downarrow_R)$, so $P$ and $F$ follow immediately by IH.
- $t = t_1 \times t_2$: write $t_2 \downarrow_R$ as a binary $+$-tree whose $r \ge 1$ leaves are non-$+$-rooted $R$-irreducible terms $u_1, \dots, u_r$. By the proof of Lemma 1(2), $t \downarrow_R$ is the same binary $+$-tree shape with leaves $(t_1 \downarrow_R) \times u_1, \dots, (t_1 \downarrow_R) \times u_r$. Every leaf of this $+$-tree is $\times$-rooted (never a variable), so $P(t \downarrow_R) = \emptyset = P(t)$. Moreover, since no $u_j$ is $+$-rooted, $P(u_j) = \{u_j\}$ if $u_j \in \mathcal{X}$ and $P(u_j) = \emptyset$ otherwise; hence $\bigcup_{j=1}^r P(u_j) = P(t_2 \downarrow_R)$ and $\bigcup_{j=1}^r F(u_j) = F(t_2 \downarrow_R)$. Therefore:
  $$F(t \downarrow_R) = \bigcup_{j=1}^r \big(F(t_1 \downarrow_R) \cup F(u_j) \cup P(u_j)\big) = F(t_1 \downarrow_R) \cup F(t_2 \downarrow_R) \cup P(t_2 \downarrow_R) = F(t_1) \cup F(t_2) \cup P(t_2) = F(t).$$

(2) Let $s = t \downarrow_R$ (an $R$-irreducible term). Because $\sigma$ is $R$-normalized, every $\sigma(X)$ is $R$-irreducible. Hence any $R$-redex in $s\sigma$ must sit at a non-variable position $p \in \mathrm{Pos}_\Sigma(s)$ where $(s\sigma)|_p$ is of the form $a \times (b + c)$. Since $s$ is $R$-irreducible, $s|_p$ must be of the form $s_1 \times s_2$ where $\mathrm{root}(s_2) \neq +$ yet $\mathrm{root}(s_2\sigma) = +$. This occurs iff $s_2$ is a variable $X \in \mathcal{X}$ with $\mathrm{root}(\sigma(X)) = +$. By definition of $F$ and $P$, the set of variables occurring as the right child of a $\times$-node in $s$ is precisely $F(s)$ (since no right child of $\times$ in an $R$-irreducible term is $+$-rooted, $P(s_2) = \{s_2\}$ if $s_2 \in \mathcal{X}$ and $\emptyset$ otherwise). By (1), $F(s) = F(t)$.

(3) On the shared DAG of $S$, compute two Boolean bits per node (`rhs_reachable`, `under_times_right`) by top-down reachability in $O(N)$ time: first mark `rhs_reachable` for every node reachable from any RHS root $t_1, \dots, t_m$; then, restricted to `rhs_reachable`, seed `under_times_right` at the right child $r$ of every $\times$-node in `rhs_reachable`, and propagate `under_times_right` downward across $+$-edges only (stopping at $\times$-, $f$-, and constant nodes, though any $\times$-node inside `rhs_reachable` still seeds its own right child). Finally, return the variable nodes marked `under_times_right`. Each node and edge is visited $O(1)$ times, taking $O(N)$ time even when $t_i \downarrow_R$ would have exponential tree size (and never falsely marks $\times$-nodes occurring only on LHSs). $\square$

---

## 4. Exact Reduction and Unitarity

**Theorem 1 (Reduction to Symmetric MGU + Root-Symbol Test).**
Let $S = \{s_1 =^{\downarrow} t_1, \dots, s_m =^{\downarrow} t_m\}$ be an asymmetric $R, \emptyset$-unification problem.
1. $S$ admits an asymmetric $R, \emptyset$-unifier iff $S_{\mathrm{sym}}$ admits an $R$-normalized most general $R, \emptyset$-unifier $\delta$ such that $\mathrm{root}(\delta(X)) \neq +$ for every $X \in F(S)$.
2. Whenever such a $\delta$ exists, $\{\delta\}$ is a complete singleton set of asymmetric $R, \emptyset$-unifiers of $S$ (i.e., asymmetric unification modulo $R, \emptyset$ is unitary).

*Proof.*
First note that for any asymmetric $R, \emptyset$-unifier $\theta$ of $S$, since $\theta$ leaves each $t_i \downarrow_R$ irreducible and $\mathrm{Var}(t_i \downarrow_R) = \mathrm{Var}(t_i)$ (Lemma 1(1)), $\theta(X)$ is already $R$-irreducible for every $X \in \bigcup_i \mathrm{Var}(t_i)$. Define $\theta'(X) = \theta(X)\downarrow_R$ for all $X \in \mathcal{X}$. Then $\theta'$ is $R$-normalized, $\theta'(s_i) =_R \theta(s_i) =_R \theta(t_i) =_R \theta'(t_i)$, and $\theta'(X) = \theta(X)$ on all $X \in \bigcup_i \mathrm{Var}(t_i)$, so $(t_i \downarrow_R)\theta' = (t_i \downarrow_R)\theta$ remains $R$-irreducible. Hence $\theta'$ is an $R$-normalized asymmetric $R, \emptyset$-unifier of $S$ with $\theta' \equiv_R \theta$.

Now assume $S_{\mathrm{sym}}$ has an $R$-normalized mgu $\delta$ (we prove in Section 5 that every $R, \emptyset$-unifiable $S_{\mathrm{sym}}$ possesses one).
- ($\Leftarrow$) If $\mathrm{root}(\delta(X)) \neq +$ for all $X \in F(S)$, then by Lemma 2(2), $(t_i \downarrow_R)\delta$ is $R$-irreducible for all $i$, so $\delta$ is an asymmetric $R, \emptyset$-unifier of $S$. Moreover, for any asymmetric $R, \emptyset$-unifier $\theta$ of $S$, since $\theta$ is a symmetric unifier of $S_{\mathrm{sym}}$ and $\delta$ is an mgu of $S_{\mathrm{sym}}$, we have $\delta \le_R^{\mathrm{Var}(S)} \theta$; thus $\{\delta\}$ is a complete singleton set of asymmetric unifiers.
- ($\Rightarrow$) Suppose $\theta$ is an asymmetric $R, \emptyset$-unifier of $S$, and replace $\theta$ by the $R$-normalized $\theta'$ above. Since $\delta$ is an mgu of $S_{\mathrm{sym}}$, there exists a substitution $\tau$ such that $\theta'(X) =_R \tau(\delta(X))$ for every $X \in \mathrm{Var}(S)$. Since $\theta'(X)$ is $R$-irreducible, $\theta'(X) = (\tau(\delta(X)))\downarrow_R$. If $\mathrm{root}(\delta(X)) = +$ for some $X \in F(S)$, then by Lemma 1(2), $\mathrm{root}(\theta'(X)) = +$, contradicting Lemma 2(2) applied to $\theta'$ and $S$. Therefore $\mathrm{root}(\delta(X)) \neq +$ for all $X \in F(S)$. $\square$

*(Remark: The same argument works verbatim for mixed problems containing both $=^{?}$ and $=^{\downarrow}$, by defining $F(S)$ over only the right-hand sides of the $=^{\downarrow}$ equations.)*

---

## 5. Self-Contained Polynomial-Time Algorithm

We now give a self-contained polynomial-time algorithm that takes any finite $S = \{s_1 =^{\downarrow} t_1, \dots, s_m =^{\downarrow} t_m\}$ of total DAG/tree size $N$, computes $F(S)$ in $O(N)$ time, decides whether $S_{\mathrm{sym}}$ is $R, \emptyset$-unifiable, and (if so) produces an acyclic $\mathcal{LD}$ graph representing an $R$-normalized mgu $\delta$ from which the predicate $\mathrm{root}(\delta(X)) = +$ is read off in $O(|\mathcal{LD}|)$ time for every $X \in F(S)$.

This builds on the SLP-compressed DAG saturation of Marshall–Meadows–Narendran (`arXiv:1503.06687v2`, Section 7 / Algorithm 2), while explicitly resolving four details needed for a complete self-contained proof for general signatures $\Sigma = \{+, \times\} \cup F_{\mathrm{free}}$: (a) rigid free function symbols $f \in F_{\mathrm{free}}$ (including constants), (b) equal-length lateral edge pairs $|\eta| = |\pi|$ with distinct targets $Y \neq Z$, (c) extending $\mathcal{LP}$ to $\mathcal{LP}^+$ (with `free` edges) and clearing processed-class marks whenever a merge strictly decreases the number of $\mathcal{LP}^+$ classes $M$, and (d) maintaining **height-balanced (AVL) SLPs** so that every concatenation and suffix extraction takes $O(\log L_{\max}) = O(N^2 \log N)$ time and adds $O(N^2 \log N)$ rules regardless of intermediate merges. *(Note: in `OSD_V3.tex:2491`, the CSAU definition writes $\le_E^{\mathrm{Var}(S)}$, a minor typo for $\le_{R \cup E}^{\mathrm{Var}(S)}$; Theorem `A2_CSAU` at L2724 proves $=_\Delta$, i.e., $\le_R^{\mathrm{Var}(S)}$ here since $E = \emptyset$.)*

### 5.1 Flattening and Data Structures

Flatten every equation $s_i =^{?} t_i$ (directly on the input DAG/trees, without normalizing $t_i$) using fresh variables into a set $\mathcal{E}_0$ of standard-form equations $X =^{?} t$, where $t$ is either $f(Y_1, \dots, Y_k)$ ($f \in F_{\mathrm{free}}$, $k \ge 0$), $Y_1 + Y_2$, or $Z \times Y$, plus initial variable equalities $u_i =^{?} v_i$. Let $V_0$ be the set of all variables appearing in $\mathcal{E}_0$ and the initial equalities ($|V_0| \le N$), let $\mathcal{V}_0 = \{Z : (X =^{?} Z \times Y) \in \mathcal{E}_0\}$ be the set of initial **label variables** ($L_0 = |\mathcal{V}_0| \le V_0$), and let $E_0 = |\mathcal{E}_0| \le N$.

Maintain a union-find structure $\rho$ on all variables (initialized by merging all $u_i = v_i$), preferring representatives in $\mathcal{V}_0$ whenever a label variable is merged with a non-label variable, and otherwise preferring variables in $V_0$ over Rule-(viii) fresh variables (and within $V_0$, preferring $\mathrm{Var}(S)$ over flattening-fresh variables), so Outer Loop restarts discard all Rule-(viii) fresh variables cleanly. Let $\mathcal{V} = \{\rho(Z) : Z \in \mathcal{V}_0\}$ be the current label variables.

An **AVL-SLP** store $\mathcal{G}$ maintains a shared persistent set of productions $A \to a$ ($a \in \mathcal{V}$, length $1$, height $0$) and $A \to BC$ (length $\|A\| = \|B\| + \|C\|$, height $h(A) = 1 + \max(h(B), h(C))$ with $|h(B) - h(C)| \le 1$), together with the terminal set $\mathrm{Vars}(A) \subseteq \mathcal{V}$. Each nonterminal $\pi$ generates a unique nonempty string in $\mathcal{V}^+$. We use the standard polynomial-time SLP operations:
- **Concatenation** $\mathrm{cat}(\pi_1, \pi_2)$ and **suffix extraction** $\mathrm{suf}(\pi, k)$ (dropping the first $k$ symbols, $0 < k < \|\pi\|$), implemented by persistent AVL join/split (Rytter, *TCS* 302:211–222, 2003; Mehlhorn–Sundar–Uhrig, *Algorithmica* 17:183–198, 1997): each $\mathrm{cat}$ adds $O(1 + |h(\pi_1) - h(\pi_2)|) = O(\log(\|\pi_1\| + \|\pi_2\|))$ rules, each $\mathrm{suf}$ adds $O(h(\pi)) = O(\log \|\pi\|)$ rules (since the split right-subtrees have strictly increasing heights, so join height-differences telescope to at most $h(\pi)$), and every output nonterminal remains AVL-balanced ($h(A) = O(\log \|A\|)$).
- **Equality** $\pi_1 =^{?} \pi_2$, **prefix test** $\pi_1 \prec^{?} \pi_2$ ($\|\pi_1\| < \|\pi_2\|$), and **first mismatch** $\mathrm{mismatch}(\pi_1, \pi_2)$ returning a pair $(a, b) \in \mathcal{V}^2$ with $a \neq b$ at the smallest index $j < \min(\|\pi_1\|, \|\pi_2\|)$ where the strings generated by $\pi_1$ and $\pi_2$ differ (if one exists). Equality and prefix tests run in $O(|\mathcal{G}|^3)$ deterministic time without decompressing or mutating $\mathcal{G}$ (Plandowski, *ESA 1994*, LNCS 855:460–470; Lifshits, *CPM 2007*, LNCS 4580:228–240; Gascón–Godoy–Schmidt-Schauß, *RTA 2009*, LNCS 5595:365–379); finding the first mismatch by binary search on prefix equality takes $O(|\mathcal{G}|^3 \log L_{\max})$ deterministic time (still strictly $\mathrm{poly}(N)$).

The **$\mathcal{LD}$ graph** has vertex set $\mathcal{N}$ (current representative variables) and stores:
1. For each $u \in \mathcal{N}$, at most one free-symbol binding $\mathrm{free}[u] = (f, (y_1, \dots, y_k))$ ($f \in F_{\mathrm{free}}$, encoding $u =^{?} f(y_1, \dots, y_k)$).
2. For each $u \in \mathcal{N}$, at most one sum binding $\mathrm{plus}[u] = (a, b)$ (encoding $u =^{?} a + b$).
3. For each $u \in \mathcal{N}$, a set $\mathrm{lat}[u]$ of **lateral edges** $(\pi, y)$ where $\pi$ is a nonterminal of $\mathcal{G}$ and $y \in \mathcal{N}$ (encoding $u =^{?} \pi \times y$, shorthand for $u =^{?} Z_1 \times (Z_2 \times \cdots \times (Z_r \times y))$ where $\pi$ expands to $Z_1 \cdots Z_r$).

The **directed dependency graph** of $\mathcal{LD}$ has edges $u \to y_j$ for $\mathrm{free}[u] = (f, (y_1,\dots,y_k))$, $u \to a, u \to b$ for $\mathrm{plus}[u] = (a, b)$, and $u \to y$ plus **relation edges** $u \to z$ for every $z \in \mathrm{Vars}(\pi)$ whenever $(\pi, y) \in \mathrm{lat}[u]$.

The **$\mathcal{LP}^+$ graph** has vertices equal to the equivalence classes $[u]_r$ of $\sim_r$, the reflexive-symmetric-transitive closure of $\{(u, y) : \exists \pi,\, (\pi, y) \in \mathrm{lat}[u]\}$, and directed edges:
- $[u]_r \to [a]_r, [u]_r \to [b]_r$ whenever $\mathrm{plus}[u] = (a, b)$, and
- $[u]_r \to [y_j]_r$ ($1 \le j \le k$) whenever $\mathrm{free}[u] = (f, (y_1, \dots, y_k))$ with $k \ge 1$.
Write $C_1 \gtrdot_r C_2$ if there is a directed edge $C_1 \to C_2$ in $\mathcal{LP}^+$. *(When $F_{\mathrm{free}} = \emptyset$, $\mathcal{LP}^+$ coincides with the $+$-only graph $\mathcal{LP}$.)*

### 5.2 The Algorithm

**Outer Loop (rebuilds only when two distinct elements of $\mathcal{V}$ are equated):**
1. **Build:** Reset $\mathcal{G}$ to singleton productions for each $z \in \mathcal{V} = \{\rho(Z) : Z \in \mathcal{V}_0\}$. Populate $\mathcal{N}$, $\mathrm{free}$, $\mathrm{plus}$, $\mathrm{lat}$ from $\mathcal{E}_0$ modulo $\rho$ (on duplicate $\mathrm{free}[u]$: if symbols differ, return `UNSAT`; if same $f$, enqueue $(y_j, y'_j)$ into `eq_q`. On duplicate $\mathrm{plus}[u]$: enqueue $(a, a'), (b, b')$ into `eq_q`). Set `processed := ∅`.
2. **Step 2 (Cancellation & Variable Merging):** Exhaustively apply:
   - While `eq_q` is nonempty, pop $(u, v)$ and let $u' = \rho(u), v' = \rho(v)$. If $u' = v'$, continue. If **both** $u', v' \in \mathcal{V}$, merge $\rho$ on $(u', v')$ (strictly decreasing $|\mathcal{V}|$) and **restart the Outer Loop** at Step 1. Otherwise merge $v'$ into $u'$ (choosing $u' \in \mathcal{V}$ if either is in $\mathcal{V}$), redirect all references to $v'$ to $u'$, merge $\mathrm{free}$, $\mathrm{plus}$ (decomposing/clashing as in Step 1), and union $\mathrm{lat}[u'] \gets \mathrm{lat}[u'] \cup \mathrm{lat}[v']$.
   - Deduplicate lateral edges: if $(\pi_1, y), (\pi_2, y) \in \mathrm{lat}[u]$ with $\|\pi_1\| = \|\pi_2\|$ and $\pi_1 = \pi_2$ (SLP equality), remove $(\pi_2, y)$.
   - **Rule (iii):** If $(\pi_1, y_1), (\pi_2, y_2) \in \mathrm{lat}[u]$ with $y_1 \neq y_2$, $\|\pi_1\| = \|\pi_2\|$, and $\pi_1 = \pi_2$, enqueue $(y_1, y_2)$ and repeat Step 2.
   - **Rule (ii):** If $(\pi_1, y) \in \mathrm{lat}[u_1]$ and $(\pi_2, y) \in \mathrm{lat}[u_2]$ with $u_1 \neq u_2$, $\|\pi_1\| = \|\pi_2\|$, and $\pi_1 = \pi_2$, enqueue $(u_1, u_2)$ and repeat Step 2.
   - If any merge during Step 2 (or Step 4c below) strictly decreases $M = |\mathcal{LP}^+|$, set `processed := ∅`. *(Equivalently, track `processed` as the set of nodes belonging to processed classes, cleared whenever $M$ strictly decreases.)*
3. **Step 3 (Clash & Cycle Check):**
   - If any $u \in \mathcal{N}$ has $\mathrm{free}[u]$ set together with $\mathrm{plus}[u]$ or $\mathrm{lat}[u] \neq \emptyset$, return `UNSAT`.
   - If the directed dependency graph of $\mathcal{LD}$ (including relation edges) contains a directed cycle, return `UNSAT`.
   - If the $\mathcal{LP}^+$ graph contains a directed cycle, return `UNSAT`.
4. **Step 4 (Process Maximal Unprocessed Class):**
   - Let $C$ be an $\mathcal{LP}^+$ equivalence class not in `processed` such that every $C' \gtrdot_r C$ lies in `processed` (exists since $\mathcal{LP}^+$ is acyclic, unless all classes are in `processed`).
   - **If all classes are in `processed`:** exit the loop and proceed to Step 5.
   - **Step 4a (Rules (v), (vi), and (iv) — Top-down sweep on $C$):** Initialize $D := \emptyset$. While $C \setminus D \neq \emptyset$:
     - Pick $u \in C \setminus D$ with no incoming lateral edge from $C \setminus D$ (exists because $\mathcal{LD}$ is acyclic).
     - Sort $\mathrm{lat}[u] = \{(\pi_1, y_1), \dots, (\pi_r, y_r)\}$ so that $\|\pi_1\| \le \|\pi_2\| \le \cdots \le \|\pi_r\|$.
     - If $r \ge 2$:
       - Repeat while scanning adjacent pairs $(\pi_j, y_j), (\pi_{j+1}, y_{j+1})$ ($j = 1, \dots, r - 1$): if $\|\pi_j\| = \|\pi_{j+1}\|$, run $\mathrm{mismatch}(\pi_j, \pi_{j+1})$; if a mismatch $(a, b)$ exists, enqueue $(a, b)$ and go to Step 2 (triggering an Outer Loop restart); otherwise if $y_j = y_{j+1}$, delete the duplicate edge $(\pi_{j+1}, y_{j+1})$ from $\mathrm{lat}[u]$ **in place** and continue scanning the remaining pairs (without jumping to Step 2); otherwise ($y_j \neq y_{j+1}$) enqueue $(y_j, y_{j+1})$, remove $(\pi_{j+1}, y_{j+1})$, and go to Step 2. If $\|\pi_j\| < \|\pi_{j+1}\|$, run $\mathrm{mismatch}(\pi_j, \pi_{j+1})$; if a mismatch $(a, b)$ exists, enqueue $(a, b)$ and go to Step 2 (Outer Loop restart).
       - Now $\pi_1 \prec \pi_2 \prec \cdots \prec \pi_r$ strictly (by transitivity of $\prec$). Replace $\mathrm{lat}[u]$ by $\{(\pi_1, y_1)\}$, and for each $j = 2, \dots, r$, add $(\mathrm{suf}(\pi_j, \|\pi_1\|), y_j)$ to $\mathrm{lat}[y_1]$. Run the $\mathcal{LD}$ cycle check (if cyclic, return `UNSAT`).
     - Set $D := D \cup \{u\}$.
   - **Step 4b (Rule (x) — Compose to Sink):** Now $\mathcal{LD}$ restricted to lateral edges in $C$ is an acyclic functional graph (every node has out-degree $\le 1$), so every connected component of $C$ has a unique sink (in fact, since $C$ is connected under $\sim_r$, $C$ has a **single unique sink** $s_C$). Compute by bottom-up recursion from $s_C$ the path label $\hat{\pi}_u$ such that $u$ reaches $s_C$ with label $\hat{\pi}_u$ ($\hat{\pi}_u = \mathrm{cat}(\pi, \hat{\pi}_y)$ where $\mathrm{lat}[u] = \{(\pi, y)\}$, or $\hat{\pi}_y = \pi$ if $y = s_C$).
   - **Step 4c (Rules (viii) and (vii) — Push $+$ to Sink):** Let $U_+ = \{u \in C \setminus \{s_C\} : \mathrm{plus}[u] \text{ is defined}\}$. If $U_+ \neq \emptyset$:
     - If $\mathrm{free}[s_C]$ is defined, return `UNSAT`.
     - If $\mathrm{plus}[s_C]$ is not yet defined (**Rule (viii)**), create two fresh variables $w_1, w_2$, add them to $\mathcal{N}$, and set $\mathrm{plus}[s_C] := (w_1, w_2)$.
     - Let $(w_1, w_2) = \mathrm{plus}[s_C]$. For every $u \in U_+$ with $\mathrm{plus}[u] = (a, b)$ (**Rule (vii)**), add $(\hat{\pi}_u, w_1)$ to $\mathrm{lat}[a]$ and $(\hat{\pi}_u, w_2)$ to $\mathrm{lat}[b]$.
   - Set `processed := processed ∪ {C}` (clearing `processed := ∅` if Step 4c strictly decreased $M = |\mathcal{LP}^+|$) and go to Step 2.
5. **Step 5 (Asymmetric Root-Symbol Test):**
   - On the final acyclic $\mathcal{LD}$ graph, define $\mathrm{is\_plus}(u)$ recursively by:
     $$\mathrm{is\_plus}(u) \iff \big(\mathrm{plus}[u] \text{ is defined}\big) \;\lor\; \exists (\pi, y) \in \mathrm{lat}[u] : \mathrm{is\_plus}(y).$$
   - Compute $\mathrm{is\_plus}(u)$ for all $u \in \mathcal{N}$ in $O(|\mathcal{N}| + |\mathcal{E}_{\mathrm{lat}}|)$ time by memoized DFS.
   - If $\mathrm{is\_plus}(\rho(X))$ is true for any $X \in F(S)$, return `UNSAT`; otherwise return `SAT`.

---

## 6. Correctness Proofs

**Lemma 3 (Soundness of Every Rule and Failure Condition).**
1. Every non-failure step transforms the equation system (with existentially quantified fresh variables) into a system with the exact same set of $R, \emptyset$-unifiers (restricted to $\mathrm{Var}(S)$).
2. Whenever the algorithm returns `UNSAT` in Steps 1, 2, 3, or 4, $S_{\mathrm{sym}}$ has no $R, \emptyset$-unifier.

*Proof.*
(1) Variable replacement $\rho$ preserves unifiers by congruence of $=_R$. Decomposition of $f(y_1,\dots,y_k) =_R f(y'_1,\dots,y'_k)$ and $a + b =_R a' + b'$ follows from Lemma 1(1) because no $R$-step can alter the root of a $+$- or $f$-rooted term, so $(s_1 + s_2)\downarrow_R = (t_1 + t_2)\downarrow_R \iff s_1 \downarrow_R = t_1 \downarrow_R \land s_2 \downarrow_R = t_2 \downarrow_R$, and likewise for $f \in F_{\mathrm{free}}$. For left-cancellation of $\times$ (Rules (ii)–(vi)), note that for any $R$-normalized terms $a, b, c, d$, by the $+$-tree structure in Lemma 1(2), $(a \times c)\downarrow_R = (b \times d)\downarrow_R$ implies both have the same top-level $+$-tree shape; picking any leaf yields $(a \times c_1)\downarrow_R = (b \times d_1)\downarrow_R$ with $c_1, d_1$ non-$+$-rooted, i.e., $a \times c_1 = b \times d_1$ syntactically, so $a = b$ and hence $c_j = d_j$ for all leaves, yielding $c = d$. (Right-cancellation: if $a \times c =_R b \times c$, then $(a \times c_1) = (b \times c_1)$ syntactically for any leaf $c_1$ of $c \downarrow_R$, so $a = b$.) Inducting over the string length of $\pi_1, \pi_2$ gives Rules (ii), (iii), (iv), (v), (vi) (every mismatched position $j$ must be equated by any unifier). Finally, for Rules (vii) and (viii), if $u =_R \hat{\pi}_u \times s_C$ and $u =_R a + b$, let $\sigma$ be any $R$-normalized unifier and write $\hat{\pi}_u = Z_1 \cdots Z_\ell$. By repeated application of Lemma 1(2), $\mathrm{root}(\sigma(u)) = +$ implies $\mathrm{root}(\sigma(s_C)) = +$, so $\sigma(s_C) = t_1 + t_2$ for unique $R$-irreducible terms $t_1, t_2$ (fixing fresh variables $w_1 \mapsto t_1, w_2 \mapsto t_2$). Then $\sigma(a) + \sigma(b) = (\sigma(\hat{\pi}_u) \times (t_1 + t_2))\downarrow_R = (\sigma(\hat{\pi}_u) \times t_1)\downarrow_R + (\sigma(\hat{\pi}_u) \times t_2)\downarrow_R$, so by $+$-decomposition $\sigma(a) =_R \sigma(\hat{\pi}_u) \times t_1$ and $\sigma(b) =_R \sigma(\hat{\pi}_u) \times t_2$. The converse is immediate by applying $R$ $\ell$ times.

(2) Free-symbol clashes ($f \neq g$, or $f \in F_{\mathrm{free}}$ against $+ / \times$) contradict Lemma 1(2). Suppose $\theta$ is an $R$-normalized unifier of the current equations. By Lemma 1(4), every directed edge $u \to v$ in the dependency graph of $\mathcal{LD}$ (including relation edges $u \to z$ for $z \in \mathrm{Vars}(\pi)$, by induction along the chain $\pi = Z_1 \cdots Z_\ell$) satisfies $|\theta(u)| > |\theta(v)|$; hence no directed cycle can exist in $\mathcal{LD}$. Similarly, by Lemma 1(3), both $d_{\mathrm{free}}(\theta(u))$ and $h_+(\theta(u))$ are preserved across every lateral edge $(\pi, y) \in \mathrm{lat}[u]$, so the pair $(d_{\mathrm{free}}(\theta(C)), h_+(\theta(C)))$ is constant on each $\mathcal{LP}^+$ equivalence class $C$. Along every directed edge $C_1 \to C_2$ in $\mathcal{LP}^+$:
- if it arises from $\mathrm{free}[u] = (f, (y_1, \dots, y_k))$ ($k \ge 1$) with $u \in C_1, y_j \in C_2$, then $d_{\mathrm{free}}(\theta(C_1)) = 1 + \max_\ell d_{\mathrm{free}}(\theta(y_\ell)) > d_{\mathrm{free}}(\theta(C_2))$;
- if it arises from $\mathrm{plus}[u] = (a, b)$ with $u \in C_1$ and $a$ or $b$ in $C_2$, then $d_{\mathrm{free}}(\theta(C_1)) = \max(d_{\mathrm{free}}(\theta(a)), d_{\mathrm{free}}(\theta(b))) \ge d_{\mathrm{free}}(\theta(C_2))$, and when equality holds we have $h_+(\theta(C_1)) = 1 + \max(h_+(\theta(a)), h_+(\theta(b))) > h_+(\theta(C_2))$.
Thus $(d_{\mathrm{free}}(\theta(C)), h_+(\theta(C)))$ strictly decreases lexicographically along every directed edge of $\mathcal{LP}^+$, so no directed cycle can exist in $\mathcal{LP}^+$. $\square$

**Lemma 4 (Solved Form, MGU Property, and Exact Root Readout).**
Suppose Step 4 terminates and enters Step 5. Define a substitution $\delta$ on $\mathcal{N}$ bottom-up along the acyclic $\mathcal{LD}$ graph:
- if $\mathrm{free}[u] = (f, (y_1,\dots,y_k))$, set $\delta(u) = f(\delta(y_1), \dots, \delta(y_k))$;
- else if $\mathrm{plus}[u] = (a, b)$, set $\delta(u) = \delta(a) + \delta(b)$;
- else if $\mathrm{lat}[u] = \{(\pi, y)\}$ (singleton by Step 4a!), set $\delta(u) = (\delta(\pi) \times \delta(y))\downarrow_R$;
- else set $\delta(u) = u$.
(Extend to all $X \in \mathrm{Var}(S)$ by $\delta(X) = \delta(\rho(X))$.) Then:
1. $\delta$ is well-defined, $R$-normalized, and satisfies every equation of the final $\mathcal{LD}$ graph (hence is an $R, \emptyset$-unifier of $S_{\mathrm{sym}}$).
2. $\delta$ is an mgu of $S_{\mathrm{sym}}$: for every $R, \emptyset$-unifier $\theta$ of $S_{\mathrm{sym}}$, $\delta \le_R^{\mathrm{Var}(S)} \theta$.
3. For every $u \in \mathcal{N}$, $\mathrm{root}(\delta(u)) = + \iff \mathrm{is\_plus}(u)$.

*Proof.*
(1) Acyclicity of $\mathcal{LD}$ (including relation edges) ensures $\delta$ is well-defined and each $\delta(u)$ is $R$-irreducible. By definition, $\delta$ satisfies every $\mathrm{free}[u]$ binding, every $\mathrm{plus}[u]$ binding, and every $\mathrm{lat}[u]$ edge out of nodes with $\mathrm{plus}[u]$ undefined. Notice that `processed` stays upward-closed in $\mathcal{LP}^+$ throughout each phase: adding $C$ preserves upward-closure, any `free`- or `plus`-decomposition equality triggered by a same-class merge inside an unprocessed class $C$ pushes downward strictly below $C$ in $\mathcal{LP}^+$ (hence only into unprocessed classes, or merges two distinct classes and clears `processed`), and if Step 2 Rule (ii) subsequently merges two nodes $u_1, u_2$ inside a just-processed class $C$, both already have out-degree $1$ pointing to the same $(\pi, y)$ with equal path label $\hat{\pi}_{u_1} = \hat{\pi}_{u_2}$, neither has $\mathrm{free}$ (else Step 3 clashes), any $\mathrm{plus}[u_i]$ was already pushed to $s_C$ under $\hat{\pi}_{u_i}$, and the merged node retains out-degree $1$ while any resulting $\mathrm{plus}$-decomposition pushes strictly downward below $C$ in $\mathcal{LP}^+$. Thus when Step 4 exits, every node in every class has $|\mathrm{lat}[u]| \le 1$. It remains to verify $\delta(u) =_R \delta(\pi) \times \delta(y)$ for every lateral edge $(\pi, y) \in \mathrm{lat}[u]$ where $\mathrm{plus}[u] = (a, b)$ is defined. We prove this by bottom-up induction on the acyclic $\mathcal{LP}^+$ DAG (processing classes $C$ in reverse $\gtrdot_r$ order). Let $C$ be a class with unique sink $s_C$ and $\hat{\pi}_v$ the path label from $v \in C$ to $s_C$. Since $C$ is in `processed`, Step 4c already executed on $C$ with no subsequent $M$-decreasing merge: thus $\mathrm{plus}[s_C] = (w_1, w_2)$ is defined, and for every $u \in U_+$ with $\mathrm{plus}[u] = (a, b)$, edges $(\hat{\pi}_u, w_1) \in \mathrm{lat}[a]$ and $(\hat{\pi}_u, w_2) \in \mathrm{lat}[b]$ exist in strictly lower classes $<_{\gtrdot_r} C$. By the induction hypothesis (and by definition for non-$+$ nodes), $\delta(a) =_R \delta(\hat{\pi}_u) \times \delta(w_1)$ and $\delta(b) =_R \delta(\hat{\pi}_u) \times \delta(w_2)$. Therefore, for every $u \in C$ (with $u \in U_+$):
$$\delta(u) = \delta(a) + \delta(b) =_R \delta(\hat{\pi}_u) \times \delta(w_1) + \delta(\hat{\pi}_u) \times \delta(w_2) =_R \delta(\hat{\pi}_u) \times (\delta(w_1) + \delta(w_2)) =_R \delta(\hat{\pi}_u) \times \delta(s_C).$$
For any $v \in C \setminus (U_+ \cup \{s_C\})$, $\delta(v) =_R \delta(\hat{\pi}_v) \times \delta(s_C)$ follows by induction on distance to $s_C$. Hence for any edge $(\pi, y) \in \mathrm{lat}[u]$ ($u \in C$), since $\hat{\pi}_u = \pi \hat{\pi}_y$ (with $\hat{\pi}_{s_C}$ empty), we have $\delta(u) =_R \delta(\pi) \times (\delta(\hat{\pi}_y) \times \delta(s_C)) =_R \delta(\pi) \times \delta(y)$. By Lemma 3(1), $\delta$ unifies $S_{\mathrm{sym}}$ (since Step 4a replaces $(\pi_j, y_j)$ out of $u$ by $(\pi_1^{-1}\pi_j, y_j)$ out of $y_1$ alongside $(\pi_1, y_1)$ out of $u$, which implies $\delta(u) =_R \delta(\pi_1) \times \delta(y_1) =_R \delta(\pi_1) \times (\delta(\pi_1^{-1}\pi_j) \times \delta(y_j)) =_R \delta(\pi_j) \times \delta(y_j)$; similarly, Step 2 deduplication and Rules (ii)–(iii) only remove logically implied edges).

(2) Let $\theta$ be any $R$-normalized unifier of $S_{\mathrm{sym}}$. By Lemma 3(1), $\theta$ extends uniquely to all fresh variables $w_1, w_2$ so as to satisfy every equation of the final $\mathcal{LD}$ graph. Define $\tau(v) = \theta(v)$ for every unconstrained node $v \in \mathcal{N}$ (no $\mathrm{free}$, $\mathrm{plus}$, or $\mathrm{lat}$), and $\tau(v) = v$ otherwise. By bottom-up induction on the acyclic $\mathcal{LD}$ graph, $\tau(\delta(u)) =_R \theta(u)$ for every $u \in \mathcal{N}$ (for the $\mathrm{lat}[u] = \{(\pi, y)\}$ case, $\tau(\delta(u)) =_R \tau(\delta(\pi)) \times \tau(\delta(y)) =_R \theta(\pi) \times \theta(y) =_R \theta(u)$; the $\mathrm{free}$, $\mathrm{plus}$, and unconstrained cases are immediate). Hence $\delta \le_R^{\mathrm{Var}(S)} \theta$.

(3) Bottom-up induction on the acyclic $\mathcal{LD}$ graph: if $\mathrm{free}[u]$ is defined or $u$ is unconstrained, $\mathrm{root}(\delta(u)) \in F_{\mathrm{free}} \cup \{u\}$, so neither holds; if $\mathrm{plus}[u]$ is defined, $\mathrm{root}(\delta(u)) = +$ and $\mathrm{is\_plus}(u)$ is true; otherwise $\mathrm{lat}[u] = \{(\pi, y)\}$ and $\delta(u) = (\delta(\pi) \times \delta(y))\downarrow_R$, so by Lemma 1(2), $\mathrm{root}(\delta(u)) = + \iff \mathrm{root}(\delta(y)) = + \iff \mathrm{is\_plus}(y) \iff \mathrm{is\_plus}(u)$. $\square$

*(Subtlety verified in Step 4b/4c: whenever Step 4a finishes on $C$, could a node $u \in C$ have `plus[u]` set AND $u = s_C$? Yes, in which case $u \notin U_+$ and nothing needs to be pushed out of $s_C$; and $\mathrm{is\_plus}(s_C)$ is true directly because $\mathrm{plus}[s_C]$ is defined.)*

---

## 7. Polynomial-Time Complexity Bound

**Lemma 5 (Polynomial Runtime).**
The algorithm of Section 5.2 runs in time deterministic polynomial in $N$ (the total DAG/tree size of $S$).

*Proof.*
Clearly $V_0 \le N$, $E_0 \le N$, $L_0 \le V_0 \le N$, and the initial number of $\mathcal{LP}^+$ classes satisfies $M_0 \le V_0 \le N$.

1. **Outer restarts:** Every restart of the Outer Loop (from Step 2 or Step 4a) equates two distinct elements of $\mathcal{V}$, strictly decreasing $|\mathcal{V}|$ while discarding all fresh variables and SLPs. Thus there are at most $L_0 + 1 \le N + 1$ executions of the Outer Loop.

2. **Phases within one Outer Loop iteration:** Call the sequence of Steps 2–4 between consecutive merges that strictly decrease $M = |\mathcal{LP}^+|$ a **phase**. Observe that no operation ever increases $M$:
   - Merges in Step 2 either preserve $M$ (same class) or strictly decrease $M$ (distinct classes).
   - Step 4a replaces an edge $(u \to y_j)$ by $(y_1 \to y_j)$ while keeping $(u \to y_1)$, preserving connectivity of $\{u, y_1, y_j\}$ under $\sim_r$.
   - Step 4c attaches each fresh $w_1$ to $a$ via $(\hat{\pi}_u, w_1)$ (so $w_1 \in [a]_r$) and $w_2$ to $b$ via $(\hat{\pi}_u, w_2)$ (so $w_2 \in [b]_r$), creating no new $\mathcal{LP}^+$ class (and if $w_1$ or $w_2$ merges two existing classes, $M$ strictly decreases, ending the phase).
   Hence $M \le M_0 \le N$ always, and there are at most $M_0 \le N$ phases per Outer Loop iteration ($t = 0, 1, \dots, M_0 - 1$).

3. **Vertex and edge bounds:** Within a single phase $t$, `processed` is never cleared and remains upward-closed in $\mathcal{LP}^+$: Step 4c runs at most once per class $C$ (and only adds $w_1, w_2$ to strictly lower classes $<_{\gtrdot_r} C$, never re-enabling any class already in `processed`), and any same-class merge from Step 4a occurs inside the current unprocessed class $C$ and pushes `free`- or `plus`-decomposition equalities strictly downward in $\mathcal{LP}^+$ into unprocessed classes $<_{\gtrdot_r} C$ (unless it merges two distinct classes, strictly decreasing $M$ and ending phase $t$). Hence at most $M_0$ applications of Rule (viii) occur in phase $t$, adding at most $2 M_0$ fresh vertices. Across all $t \le M_0 - 1$,
   $$|\mathcal{N}| \le V_0 + 2 M_0^2 \le 3 N^2.$$
   Moreover, within phase $t$, Step 4c on a class $C$ adds at most $2(|C| - 1)$ lateral edges (one pair per $u \in U_+ \subseteq C \setminus \{s_C\}$) into strictly lower classes; summing over the disjoint classes $C$ in phase $t$ adds at most $2|\mathcal{N}| \le 6N^2$ lateral edges per phase. Steps 2 and 4a never increase the total number of lateral edges (Step 4a removes $r - 1$ edges and adds at most $r - 1$). Across all $M_0$ phases, the total number of lateral edges ever present satisfies
   $$|\mathcal{E}_{\mathrm{lat}}| \le E_0 + 6 M_0 N^2 \le N + 6 N^3 \le 7 N^3.$$
   *(Note: if Step 4c merges two lower classes $[a_1]_r, [a_2]_r$, that strictly decreases $M$ and ends the current phase, starting phase $t + 1$ with fresh-vertex creation still bounded by $2 M_0$ per phase across at most $M_0$ phases, so $|\mathcal{N}| \le V_0 + 2 M_0^2 \le 3N^2$ holds unconditionally.)*

4. **Maximum SLP string length and AVL height:** Let $L_{\max}(t)$ be the maximum uncompressed string length $\|\pi\|$ of any SLP nonterminal at the start of phase $t$, so $L_{\max}(0) = 1$. During phase $t$, Step 4a only takes proper suffixes (strictly shortening lengths). Consider the classes $C_1, \dots, C_M$ processed in topological order in phase $t$, and let $L_j$ be the maximum length of any edge label in $C_j$ just before Step 4b. Step 4b composes a simple path of at most $|C_j| - 1 < |\mathcal{N}|$ edges, producing labels $\hat{\pi}_u$ of length at most $|\mathcal{N}| \cdot L_j$. Step 4c only copies those labels to lower classes, so after all $M \le M_0$ classes in phase $t$,
   $$L_{\max}(t + 1) \le |\mathcal{N}|^{M_0} \cdot L_{\max}(t).$$
   Taking $\log_2$ and summing over $t = 0, \dots, M_0 - 1$ gives
   $$\log_2 L_{\max}(M_0) \le M_0^2 \log_2 |\mathcal{N}| \le N^2 \log_2(3N^2) = O(N^2 \log N).$$
   Because every SLP nonterminal in $\mathcal{G}$ is AVL-balanced, its height is $h(\pi) \le c \log_2 \|\pi\| = O(N^2 \log N)$ (for the standard AVL constant $c < 3/2$; specifically $h \le 2 \log_2 \|\pi\| + 1$ since an AVL tree of height $h$ has at least $F_{h+2} \ge 2^{(h-1)/2}$ leaves).

5. **Operation count and total SLP store size $|\mathcal{G}|$:**
   - Inside a single execution of Step 4a on a class $C$ (with $n_C = |C|$ nodes and $l_C$ lateral edges), if no merge or restart occurs, each node $u \in C$ is moved into $D$ once, and each of the $l_C$ edges can move from a source $u$ to a target $y_1$ at most $n_C - 1$ times (at most $n_C \cdot l_C$ calls to $\mathrm{suf}$, and at most $n_C \cdot l_C$ calls to $\mathrm{mismatch}$ / $\mathcal{LD}$ cycle check; in-place deletion of a duplicate edge with $y_j = y_{j+1}$ strictly reduces $|\mathrm{lat}[u]|$ without jumping to Step 2, so occurs at most $l_C$ times). If a same-class merge occurs ($y_j \neq y_{j+1}$), $|C|$ strictly decreases by at least $1$, so Step 4a retries on $C$ at most $n_C$ times without ending the phase, giving at most $n_C^2 l_C$ calls to $\mathrm{suf}$ on $C$ per phase. Summing over all $C$ in phase $t$ and all $M_0$ phases yields at most $M_0 |\mathcal{N}|^2 |\mathcal{E}_{\mathrm{lat}}| = O(N^8)$ calls to $\mathrm{suf}$.
   - Step 4b executes at most $n_C - 1$ calls to $\mathrm{cat}$ per class per Step 4 execution (at most $M_0 |\mathcal{N}| = O(N^3)$ calls per phase, hence at most $M_0^2 |\mathcal{N}| = O(N^4)$ calls per Outer Loop iteration, still dominated by the $O(N^8)$ `suf` calls).
   - Each AVL-SLP $\mathrm{cat}$ or $\mathrm{suf}$ adds $O(\log L_{\max}) = O(N^2 \log N)$ productions and runs in $O(N^2 \log N)$ time. Thus throughout an entire Outer Loop iteration,
     $$|\mathcal{G}| \le L_0 + O(N^8 \cdot N^2 \log N) = O(N^{10} \log N).$$
   - Each internal iteration of Step 2 executes at most $O(|\mathcal{E}_{\mathrm{lat}}|^2)$ SLP equality checks, and each such iteration either performs a variable merge (decreasing $|\mathcal{N}|$) or finishes Step 2 (after which Step 4 either processes a class or restarts/ends the phase). Hence across an entire phase, Step 2 performs at most $O(|\mathcal{N}| + |\mathcal{E}_{\mathrm{lat}}|)$ merges/deduplications and at most $O((|\mathcal{N}| + |\mathcal{E}_{\mathrm{lat}}|) \cdot |\mathcal{E}_{\mathrm{lat}}|^2)$ SLP equality checks. Each SLP equality or prefix query takes $O(|\mathcal{G}|^3)$ deterministic time and each first-mismatch query takes $O(|\mathcal{G}|^3 \log L_{\max})$ deterministic time (without growing $\mathcal{G}$), and each $\mathcal{LD}/\mathcal{LP}^+$ cycle check takes $O(|\mathcal{N}| \cdot |\mathcal{E}_{\mathrm{lat}}| + |\mathcal{N}| \cdot |\mathcal{G}|)$ time (computing $\mathrm{Vars}(\pi)$ for all nonterminals in $\mathcal{G}$ in $O(|\mathcal{G}| \cdot |\mathcal{V}|)$ time).
   - Step 5 runs in $O(|\mathcal{N}| + |\mathcal{E}_{\mathrm{lat}}|) = O(N^3)$ time.

Multiplying by at most $N + 1$ Outer Loop iterations, the total running time is strictly polynomial in $N$ (with every arithmetic operation on lengths and indices over $O(N^2 \log N)$-bit integers, also polynomial in $N$). $\square$

*(Remark: The exponent $N^{10} \log N$ on $|\mathcal{G}|$ is a deliberately simple worst-case bound; combining `Theorem 1`, `Lemma 4`, and `Lemma 5` directly settles the open question of Marshall–Meadows–Narendran (`arXiv:1503.06687v2`, `OSD_V3.tex` L2762–2778) affirmatively in $\mathsf{P}$.)*

---

## 8. Main Theorem

**Theorem 2.**
Given a finite asymmetric unification problem $S = \{s_1 =^{\downarrow} t_1, \dots, s_m =^{\downarrow} t_m\}$ over $\Sigma = \{+, \times\} \cup F_{\mathrm{free}}$ modulo $R = \{X \times (Y + Z) \to X \times Y + X \times Z\}$, $E = \emptyset$ (represented as term trees or DAGs of total size $N$), deciding whether $S$ has an asymmetric $R, \emptyset$-unifier is in deterministic polynomial time $\mathsf{P}$.

*Proof.*
By Theorem 1, $S$ has an asymmetric $R, \emptyset$-unifier iff $S_{\mathrm{sym}}$ is $R, \emptyset$-unifiable and its mgu $\delta$ satisfies $\mathrm{root}(\delta(X)) \neq +$ for all $X \in F(S)$. By Lemma 2(3), $F(S)$ is computed in $O(N)$ time. By Lemmas 3–5, the algorithm of Section 5.2 decides $S_{\mathrm{sym}}$ unifiability and, when unifiable, tests $\mathrm{root}(\delta(X)) = +$ for all $X \in F(S)$ correctly in deterministic polynomial time in $N$. $\square$

---

## References
- A. M. Marshall, C. Meadows, and P. Narendran, *"On Unification Modulo One-Sided Distributivity: Algorithms, Variants and Asymmetry"*, *LMCS* **11**(2:11), 2015 (`doi:10.2168/LMCS-11(2:11)2015`, `arXiv:1503.06687v2`).
- E. Tidén and S. Arnborg, *"Unification problems with one-sided distributivity"*, *J. Symb. Comput.* **3**(1/2):183–202, 1987.
- W. Plandowski, *"Testing equivalence of morphisms on context-free languages"*, *ESA 1994*, LNCS **855**:460–470, 1994.
- Y. Lifshits, *"Processing compressed texts: A tractability border"*, *CPM 2007*, LNCS **4580**:228–240, 2007.
- A. Gascón, G. Godoy, and M. Schmidt-Schauß, *"Unification with singleton tree grammars"*, *RTA 2009*, LNCS **5595**:365–379, 2009.
- W. Rytter, *"Application of Lempel-Ziv factorization to the approximation of grammar-based compression"*, *Theor. Comput. Sci.* **302**:211–222, 2003.

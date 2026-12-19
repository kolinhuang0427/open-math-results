# Complete Resolution of `GHR95` Problem B.4.1 (`SBDTS` and Indegree-One Strong Bisimilarity)

We resolve **Problem B.4.1** of Greenlaw, Hoover, and Ruzzo (*Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, pp. 227–228) — originally raised in Balcázar, Gabarró, and Sántha (*Formal Aspects of Computing* 4(6A):638–648, 1992) — in all standard interpretations: deterministic transition systems (`SBDTS`, both partial and total, with and without state labels) and general nondeterministic transition systems with indegree at most $1$ (including exact indegree $1$).

Every proof below is completely self-contained, relying only on Immerman–Szelepcsényi ($\mathsf{NL} = \mathsf{coNL}$), standard $\mathsf{NL}$-completeness of directed $s$-$t$ connectivity (`STCON`), $\mathsf{L}$-completeness of `ORD` (Etessami 1997), and $\mathsf{L}$-completeness of disjoint cycle accessibility `DCA` (Cook–McKenzie 1987).

---

## 1. Preliminaries

A finite *labeled transition system* (LTS) is a triple $M = (Q, \Sigma, T)$ with finite nonempty state set $Q$, finite alphabet $\Sigma$, and transition set $T \subseteq Q \times \Sigma \times Q$. Write $s \xrightarrow{a} t$ for $(s, a, t) \in T$. For $s \in Q$, let
$$\mathrm{en}(s) := \{a \in \Sigma : \exists t \in Q,\; (s, a, t) \in T\}$$
be the set of actions enabled at $s$, and let
$$\mathrm{indeg}(s) := |\{(u, a, s) \in T : u \in Q,\, a \in \Sigma\}|$$
be the transition indegree of $s$. (Section 5 separately addresses the multigraph indegree $|\{u \in Q : \exists a \in \Sigma,\, (u, a, s) \in T\}|$.)

A relation $S \subseteq Q \times Q$ is a *strong bisimulation* on $M$ if whenever $(s_1, s_2) \in S$ and $a \in \Sigma$:
1. for every $t_1 \in Q$ with $s_1 \xrightarrow{a} t_1$, there exists $t_2 \in Q$ with $s_2 \xrightarrow{a} t_2$ and $(t_1, t_2) \in S$;
2. for every $t_2 \in Q$ with $s_2 \xrightarrow{a} t_2$, there exists $t_1 \in Q$ with $s_1 \xrightarrow{a} t_1$ and $(t_1, t_2) \in S$.

The union of all strong bisimulations on $M$ is itself a strong bisimulation (and an equivalence relation), denoted $\sim_M$ (or simply $\sim$). The decision problem asks, given $(M, p, q)$, whether $p \sim q$.

We say $M$ is:
- *partial deterministic* if for every $s \in Q$ and $a \in \Sigma$, there is **at most one** $t \in Q$ with $(s, a, t) \in T$; when unique, we write $\delta(s, a) = t$;
- *total deterministic* if for every $s \in Q$ and $a \in \Sigma$, there is a **unique** $t \in Q$ with $(s, a, t) \in T$.

In the *state-labeled* (Moore/Kripke) generalization, $M = (Q, \Sigma, T, \lambda)$ additionally specifies $\lambda : Q \to \Gamma$, and a strong bisimulation must also satisfy $\lambda(s_1) = \lambda(s_2)$ for all $(s_1, s_2) \in S$.

---

## 2. Deterministic Transition Systems (`SBDTS`)

### Remark 1 (Literal total deterministic reading)
If $M = (Q, \Sigma, T)$ is total deterministic (with no state labels), then for every $(s_1, s_2) \in Q \times Q$ and every $a \in \Sigma$, both $\delta(s_1, a)$ and $\delta(s_2, a)$ exist and lie in $Q$. Thus $S := Q \times Q$ is a strong bisimulation, so $p \sim q$ holds for every instance. Hence the literal total deterministic unlabeled problem is trivially in $\mathsf{AC}^0$.

### Theorem 1 (`SBDTS`, partial deterministic reading)
Given a finite partial deterministic LTS $M = (Q, \Sigma, T)$ and states $p, q \in Q$, deciding whether $p \sim q$ is:
1. **$\mathsf{NL}$-complete** (under $\mathsf{AC}^0$ / logspace many-one reductions), and remains $\mathsf{NL}$-complete when restricted to binary alphabet $|\Sigma| = 2$;
2. **$\mathsf{L}$-complete** (under $\mathsf{AC}^0$ many-one reductions) when restricted to unary alphabet $|\Sigma| = 1$.

Moreover, in the state-labeled variant $(Q, \Sigma, T, \lambda)$, deciding whether $p \sim q$ is $\mathsf{NL}$-complete even for **total** deterministic LTSs with $|\Sigma| = |\Gamma| = 2$ (and $\mathsf{L}$-complete for $|\Sigma| = 1, |\Gamma| = 2$).

#### Proof

**Characterization for partial deterministic LTSs.**
For $s \in Q$ and $w \in \Sigma^*$, let $\hat\delta(s, w)$ denote the unique state reached from $s$ by following $w$ (if defined), with $\hat\delta(s, \varepsilon) = s$. Define $R \subseteq Q \times Q$ by:
$$(s_1, s_2) \in R \iff \forall w \in \Sigma^*,\; \bigl(\hat\delta(s_1, w)\text{ is defined} \iff \hat\delta(s_2, w)\text{ is defined}\bigr).$$
We claim $R = {\sim}$.
- *(${\sim} \subseteq R$):* Suppose $s_1 \sim s_2$. By induction on $|w|$, if $\hat\delta(s_1, w)$ is defined, then $\hat\delta(s_2, w)$ is defined and $\hat\delta(s_1, w) \sim \hat\delta(s_2, w)$: the base case $w = \varepsilon$ is immediate; for $w = w' a$, the inductive hypothesis gives $t_1 = \hat\delta(s_1, w') \sim \hat\delta(s_2, w') = t_2$, and condition (1) applied to $t_1 \xrightarrow{a} \delta(t_1, a)$ yields a unique transition $t_2 \xrightarrow{a} \delta(t_2, a)$ with $\delta(t_1, a) \sim \delta(t_2, a)$. By symmetry, $\hat\delta(s_2, w)$ defined implies $\hat\delta(s_1, w)$ defined. Hence $(s_1, s_2) \in R$.
- *($R \subseteq {\sim}$):* We verify that $R$ is a strong bisimulation. Let $(s_1, s_2) \in R$ and $a \in \Sigma$. If $s_1 \xrightarrow{a} t_1$, then $\hat\delta(s_1, a) = t_1$ is defined, so by definition of $R$, $\hat\delta(s_2, a) = t_2$ is defined (i.e., $s_2 \xrightarrow{a} t_2$). Furthermore, for any $u \in \Sigma^*$, $\hat\delta(t_1, u)$ is defined iff $\hat\delta(s_1, a u)$ is defined iff $\hat\delta(s_2, a u)$ is defined iff $\hat\delta(t_2, u)$ is defined, so $(t_1, t_2) \in R$. Condition (2) holds symmetrically. Thus $R \subseteq {\sim}$.

Notice also that $(s_1, s_2) \notin R$ iff there exists a finite word $w \in \Sigma^*$ such that both $t_1 = \hat\delta(s_1, w)$ and $t_2 = \hat\delta(s_2, w)$ are defined and $\mathrm{en}(t_1) \neq \mathrm{en}(t_2)$. (Take a shortest word $w' a$ on which exactly one of $\hat\delta(s_1, \cdot), \hat\delta(s_2, \cdot)$ is defined; then $w = w'$ witnesses $\mathrm{en}(t_1) \neq \mathrm{en}(t_2)$.)

*(For the state-labeled total deterministic variant, the exact same proof gives $(s_1, s_2) \in {\sim} \iff \forall w \in \Sigma^*,\, \lambda(\hat\delta(s_1, w)) = \lambda(\hat\delta(s_2, w))$.)*

**Membership in $\mathsf{NL}$ (general $\Sigma$).**
To decide $p \not\sim q$, a nondeterministic logspace Turing machine maintains a pair of states $(s_1, s_2) \in Q \times Q$ (requiring $2\lceil \log_2 |Q| \rceil$ bits), initialized to $(p, q)$. In each step it nondeterministically either:
- guesses an action $a \in \Sigma$, verifies (by scanning the input) that exactly one of $s_1, s_2$ has an outgoing $a$-transition (or, in the state-labeled variant, checks $\lambda(s_1) \neq \lambda(s_2)$), and accepts; or
- guesses an action $a \in \Sigma$ such that both $t_1 = \delta(s_1, a)$ and $t_2 = \delta(s_2, a)$ exist, updates $(s_1, s_2) \leftarrow (t_1, t_2)$, and repeats.

This accepts iff $p \not\sim q$. Thus non-bisimilarity is in $\mathsf{NL}$. By Immerman–Szelepcsényi ($\mathsf{NL} = \mathsf{coNL}$), deciding $p \sim q$ is in $\mathsf{NL}$.

*(Note: storing $(s_1, s_2)$ and scanning $T$ for a guessed $a \in \Sigma$ takes $O(\log |Q| + \log |\Sigma|)$ bits, which is logarithmic in the input size.)*

**$\mathsf{NL}$-hardness (even for $|\Sigma| = 2$).**
We reduce from `co-STCON` (which is $\mathsf{NL}$-complete under $\mathsf{AC}^0$ / logspace many-one reductions, since $\mathsf{STCON}$ is $\mathsf{NL}$-complete and $\mathsf{NL} = \mathsf{coNL}$). Even better, we reduce from `co-STCON` on directed graphs of **maximum out-degree at most $2$** (still $\mathsf{NL}$-complete: in $\mathsf{AC}^0$/logspace, replace each vertex $v$ of out-degree $d > 2$ with out-neighbors $u_1, \dots, u_d$ by a chain $(v, 1) \to (v, 2) \to \dots \to (v, d)$ where $(v, i)$ has edges to $u_i$ and $(v, i+1)$ — with all incoming edges of $v$ redirected to $(v, 1)$ — which preserves reachability between distinct original vertices; assume also $s \neq t$ and $t$ has out-degree $0$ by adding a fresh sink $t^*$ with edge $t \to t^*$ and redirecting the target to $t^*$).

Given such a digraph $G = (V, E)$ with out-degree $\le 2$, $s \neq t$, and $\mathrm{outdeg}(t) = 0$:
- At each vertex $u \in V \setminus \{t\}$, label its outgoing edges (at most two) distinctly with labels from $\Sigma = \{0, 1\}$.
- Form a partial deterministic LTS $M = (Q, \{0, 1\}, T)$ with $Q := V \uplus \{v' : v \in V\}$ (two disjoint copies of $V$):
  - For every labeled edge $(u, a, v)$ of $G$, add $(u, a, v)$ and $(u', a, v')$ to $T$.
  - Add a single self-loop $(t, 0, t)$ at $t$ (and **no** outgoing transitions at $t'$).
- Output $(M, s, s')$.

*Correctness:*
- $M$ is partial deterministic (each $u \in V \setminus \{t\}$ has at most one $0$-edge and at most one $1$-edge; $t$ has only $(t, 0, t)$; $t'$ has no outgoing edges) and clearly computable in $\mathsf{AC}^0$ / logspace (for each edge $(u, v)$ in the chain encoding, its binary index $0$ or $1$ is determined locally).
- For every $u \in V$, the transitions from $u$ and $u'$ agree identically on $\Sigma = \{0, 1\}$ except at $u = t$, where $\mathrm{en}(t) = \{0\} \neq \emptyset = \mathrm{en}(t')$.
- For any word $w \in \{0, 1\}^*$, if $\hat\delta(s, w)$ is defined and does not visit $t$, then $\hat\delta(s', w) = \hat\delta(s, w)'$ is defined and has the same enabled set. Once a word $w$ reaches $t$ from $s$, it reaches $t'$ from $s'$, and $w 0$ is defined from $s$ (via $(t, 0, t)$) but undefined from $s'$.
- Hence $s \not\sim s'$ iff $t$ is reachable from $s$ in $G$. Equivalently, $s \sim s'$ iff $(G, s, t) \in \mathsf{co}\text{-}\mathsf{STCON}$.

*(For the total deterministic state-labeled variant with $|\Sigma| = |\Gamma| = 2$: add a fresh dead sink $d$ with $(d, 0, d), (d, 1, d)$, direct every missing $(x, a)$-transition to $d$, set $\lambda(t) = 1$, and set $\lambda(x) = 0$ for all $x \in Q \setminus \{t\}$. Then $M$ is total deterministic, and for all $w \in \{0, 1\}^*$, $\lambda(\hat\delta(s, w)) = \lambda(\hat\delta(s', w))$ holds iff no walk from $s$ hits $t$, i.e., $(G, s, t) \in \mathsf{co}\text{-}\mathsf{STCON}$.)*

**Unary alphabet $|\Sigma| = 1$ ($\mathsf{L}$-completeness).**
When $\Sigma = \{a\}$ and $M$ is partial deterministic, every state has out-degree at most $1$. For any state $s \in Q$, let $d(s) \in \{0, 1, \dots, |Q|-1\} \cup \{\infty\}$ be the length of the unique maximal directed walk from $s$ ($\infty$ if the walk enters a cycle). Then $p \sim q \iff d(p) = d(q)$: by our characterization, $\hat\delta(p, a^k)$ is defined iff $k \le d(p)$. Computing $d(p)$ and $d(q)$ (walking at most $|Q|$ steps from $p$ and from $q$ using a step counter of $\lceil \log_2(|Q|+1) \rceil$ bits; if step $|Q|$ is reached, output $\infty$) and checking equality takes $O(\log |Q|)$ space, so the problem is in $\mathsf{L}$.

For $\mathsf{L}$-hardness (under $\mathsf{AC}^0$ many-one reductions), we reduce from `ORD` (Etessami 1997): given a directed path $P = (V, E)$ with unique root $r$ and unique sink $z$, and two vertices $s, t \in V$, decide whether $s$ precedes or equals $t$ along $P$.
- If $s = t$, output a fixed trivial YES-instance ($Q = \{0\}$, $T = \emptyset$, $p = q = 0$).
- If $s = z$ (and $t \neq z$), output a fixed trivial NO-instance ($Q = \{0, 1\}$, $T = \{(0, a, 0)\}$, $p = 0, q = 1$).
- Otherwise ($s \neq t$ and $s \neq z$): form $M = (V \uplus V', \{a\}, T)$ where $V' = \{v' : v \in V\}$, adding $(u, a, v)$ for every $(u, v) \in E$ and adding $(u', a, v')$ for every $(u, v) \in E$ with $u \neq s$. Output $(M, t, t')$.

In $M$, $d(t)$ is the distance from $t$ to $z$ along $P$. If $s$ strictly precedes $t$ on $P$, then $s$ is not visited on the path from $t$ to $z$, so $d(t') = d(t)$ and $t \sim t'$. If $t$ strictly precedes $s$ on $P$, then $t'$ stops at $s'$ strictly before $z'$ (since $s \neq z$), so $d(t') < d(t)$ and $t \not\sim t'$. Thus $t \sim t' \iff (P, s, t) \in \mathsf{ORD}$. Every transition is determined locally from the input, giving an $\mathsf{AC}^0$ reduction (with $\mathrm{indeg}(v) \le 1$ and $\mathrm{outdeg}(v) \le 1$ for every $v \in Q$). *(With state labels $\Gamma = \{0, 1\}$ and total deterministic transitions, add a self-loop at $z$ and $z'$ and set $\lambda(s') = 1$ with all other labels $0$: then $t \sim t' \iff t'$ never visits $s' \iff (P, s, t) \in \mathsf{ORD}$.)* $\square$

---

## 3. Nondeterministic LTSs with Indegree at Most $1$ (`GHR95` B.4.1 Remark)

We now resolve the remark in `GHR95` Problem B.4.1 (p. 228; Balcázar–Gabarró–Sántha 1992): *"The complexity of the problem is also open if states are restricted to have indegree one."* Here the transition system $M = (Q, \Sigma, T)$ may be **arbitrary nondeterministic** (no determinism restriction), subject only to $\mathrm{indeg}(s) = |\{(u, a, s) \in T\}| \le 1$ for every $s \in Q$.

### Lemma 2 (Structure of indegree-$\le 1$ transition systems)
Let $M = (Q, \Sigma, T)$ be a finite LTS with $\mathrm{indeg}(s) \le 1$ for every $s \in Q$. Partition $Q = Q_{\mathrm{cyc}} \uplus Q_{\mathrm{tree}}$, where $Q_{\mathrm{cyc}}$ is the set of states lying on some directed cycle in $M$, and $Q_{\mathrm{tree}} := Q \setminus Q_{\mathrm{cyc}}$. Then:
1. Every state $u \in Q_{\mathrm{cyc}}$ lies on a unique directed cycle $C(u)$, has a unique transition $(u, \alpha(u), \mathrm{next}(u)) \in T$ with $\mathrm{next}(u) \in Q_{\mathrm{cyc}}$ (lying on $C(u)$), and its remaining outgoing transitions all enter $Q_{\mathrm{tree}}$.
2. No transition enters $Q_{\mathrm{cyc}}$ from $Q_{\mathrm{tree}}$; in fact, for every $t \in Q_{\mathrm{tree}}$, the subgraph $T_t$ reachable from $t$ is a finite rooted out-tree (every node has at most one incoming transition, $t$ has none in $T_t$, and $T_t$ is acyclic) contained entirely in $Q_{\mathrm{tree}}$.
3. No state in $Q_{\mathrm{cyc}}$ is strongly bisimilar to any state in $Q_{\mathrm{tree}}$.
4. Membership in $Q_{\mathrm{cyc}}$, the unique cycle successor $\mathrm{next}(u)$, the cycle label $\alpha(u)$, and the cycle length $|C(u)|$ are all computable in deterministic logspace ($O(\log |Q|)$ bits).

#### Proof
1. Suppose $u$ lies on a directed cycle $C$. Every vertex $w \in C$ has $\mathrm{indeg}(w) \ge 1$ from its predecessor on $C$; since $\mathrm{indeg}(w) \le 1$, that cycle transition is the **only** incoming transition to $w$. Therefore no transition from outside $C$ enters $C$ (so $C$ cannot intersect or receive edges from any other cycle or from any vertex outside $C$). In particular, $u$ has a unique outgoing transition whose target lies on $C$ (and cannot reach any other cycle, because doing so would require entering that cycle from outside it). All other outgoing transitions from $u$ enter vertices that cannot lie on any cycle, i.e., $Q_{\mathrm{tree}}$.
2. By (1), no edge goes from $Q_{\mathrm{tree}}$ to $Q_{\mathrm{cyc}}$, so the reachable subgraph $T_t$ from any $t \in Q_{\mathrm{tree}}$ lies entirely in $Q_{\mathrm{tree}}$, contains no directed cycle, and has transition indegree at most $1$ at every vertex. Moreover, $t$ has indegree $0$ in $T_t$ (any edge $(u, a, t)$ with $u \in T_t$ would combine with a path from $t$ to $u$ to form a directed cycle containing $t$, contradicting $t \in Q_{\mathrm{tree}}$). Every vertex $v \in T_t \setminus \{t\}$ is reachable from $t$ along a directed path, so it has indegree at least $1$ — hence exactly $1$ — in $T_t$. Thus $T_t$ is a finite rooted out-tree with no parallel edges (since $\mathrm{indeg}(v) \le 1$ counts transitions).
3. Every $u \in Q_{\mathrm{cyc}}$ admits an infinite transition sequence $u = u_0 \xrightarrow{\alpha(u_0)} u_1 \xrightarrow{\alpha(u_1)} \cdots$. By induction on $k$, if $u \sim t$, then $t$ must also admit a transition sequence of length $k$ for every $k \ge 0$. However, for $t \in Q_{\mathrm{tree}}$, $T_t$ is a finite acyclic graph, so every transition sequence from $t$ has length strictly less than $|T_t| \le |Q|$. Hence $u \not\sim t$.
4. Given $s \in Q$, every vertex has at most one incoming transition whose source $\mathrm{pred}(v)$ is found by scanning $T$. Start at $v := s$ and step $v \leftarrow \mathrm{pred}(v)$ for at most $|Q|$ steps:
   - If $\mathrm{pred}(v)$ does not exist before returning to $s$, then $s \in Q_{\mathrm{tree}}$.
   - If $v$ revisits $s$ at some step $1 \le \ell \le |Q|$, then $s \in Q_{\mathrm{cyc}}$ and $|C(s)| = \ell$ (since reversing the walk gives a simple directed cycle containing $s$, and by (1) that cycle is unique).
   - If $v$ neither stops nor revisits $s$ within $|Q|$ steps, then by the pigeonhole principle the backward walk entered some cycle not containing $s$, so $s \in Q_{\mathrm{tree}}$.
   To find $(\alpha(u), \mathrm{next}(u))$ for $u \in Q_{\mathrm{cyc}}$, scan all outgoing transitions $(u, a, w) \in T$ and output the unique one satisfying $w \in Q_{\mathrm{cyc}}$. Everything uses $O(\log |Q|)$ workspace. $\square$

### Lemma 3 (Cycle bisimilarity characterization)
Let $M = (Q, \Sigma, T)$ have $\mathrm{indeg}(s) \le 1$ for all $s \in Q$, and let $p, q \in Q_{\mathrm{cyc}}$ lie on cycles $C(p)$ of length $\ell_1$ and $C(q)$ of length $\ell_2$. For $k \ge 0$, define $p_k := \mathrm{next}^k(p)$ and $q_k := \mathrm{next}^k(q)$. For $u \in Q_{\mathrm{cyc}}$, let $\mathrm{tree}(u) := \{(a, t) : (u, a, t) \in T,\; t \in Q_{\mathrm{tree}}\}$. Then $p \sim q$ if and only if for all $0 \le k < \ell_1 \ell_2$:
1. $\alpha(p_k) = \alpha(q_k)$;
2. for every $(a, t) \in \mathrm{tree}(p_k)$, there exists $(a, t') \in \mathrm{tree}(q_k)$ such that $t \sim t'$ (in $T_t \uplus T_{t'}$);
3. for every $(a, t') \in \mathrm{tree}(q_k)$, there exists $(a, t) \in \mathrm{tree}(p_k)$ such that $t \sim t'$ (in $T_t \uplus T_{t'}$).

*(For the state-labeled variant with $\lambda : Q \to \Gamma$, add condition (0): $\lambda(p_k) = \lambda(q_k)$.)*

#### Proof
Note that $(p_{k + \ell_1 \ell_2}, q_{k + \ell_1 \ell_2}) = (p_k, q_k)$ for every $k \ge 0$, because $\ell_1 \mid \ell_1 \ell_2$ and $\ell_2 \mid \ell_1 \ell_2$. Thus (1)–(3) hold for all $0 \le k < \ell_1 \ell_2$ iff they hold for all $k \ge 0$.

- *($\Rightarrow$):* Suppose $p \sim q$. We prove by induction on $k \ge 0$ that $p_k \sim q_k$ and (1)–(3) hold at $k$. The base assumption is $p_0 = p \sim q = q_0$. Given $p_k \sim q_k$:
  - Applying bisimulation condition (1) to the cycle transition $p_k \xrightarrow{\alpha(p_k)} p_{k+1}$ gives a transition $q_k \xrightarrow{\alpha(p_k)} w$ with $p_{k+1} \sim w$. Since $p_{k+1} \in Q_{\mathrm{cyc}}$, Lemma 2(3) forces $w \in Q_{\mathrm{cyc}}$. By Lemma 2(1), the unique outgoing transition of $q_k$ into $Q_{\mathrm{cyc}}$ is $(q_k, \alpha(q_k), q_{k+1})$. Hence $\alpha(p_k) = \alpha(q_k)$ and $w = q_{k+1}$, proving both (1) and the inductive step $p_{k+1} \sim q_{k+1}$.
  - For any $(a, t) \in \mathrm{tree}(p_k)$, bisimulation condition (1) applied to $p_k \xrightarrow{a} t$ gives $(q_k, a, w) \in T$ with $t \sim w$. Since $t \in Q_{\mathrm{tree}}$, Lemma 2(3) forces $w \in Q_{\mathrm{tree}}$, so $(a, w) \in \mathrm{tree}(q_k)$. Moreover, since no edge leaves $Q_{\mathrm{tree}}$ into $Q_{\mathrm{cyc}}$, the restriction of $\sim$ to $T_t \uplus T_w$ is a bisimulation witnessing $t \sim w$ in $T_t \uplus T_w$. This proves (2), and (3) holds symmetrically.

- *($\Leftarrow$):* Suppose (1)–(3) hold for all $k \ge 0$. Define
  $$S := \{(p_k, q_k) : 0 \le k < \ell_1 \ell_2\} \;\cup\; \{(t, t') \in Q_{\mathrm{tree}} \times Q_{\mathrm{tree}} : t \sim t'\}.$$
  We check $S$ is a strong bisimulation on $M$:
  - For $(p_k, q_k) \in S$: the cycle transition $p_k \xrightarrow{\alpha(p_k)} p_{k+1}$ is matched by $q_k \xrightarrow{\alpha(q_k)} q_{k+1}$ by (1), with $(p_{k+1}, q_{k+1}) = (p_{(k+1) \bmod \ell_1 \ell_2}, q_{(k+1) \bmod \ell_1 \ell_2}) \in S$. Any tree transition $p_k \xrightarrow{a} t$ with $t \in Q_{\mathrm{tree}}$ is matched by some $q_k \xrightarrow{a} t'$ with $t' \in Q_{\mathrm{tree}}$ and $t \sim t'$ (in $T_t \uplus T_{t'}$, hence also in $M$ since $\sim$ on $T_t \uplus T_{t'}$ is a bisimulation on $M$) by (2), so $(t, t') \in S$. Condition (2) of bisimulation holds symmetrically by (1) and (3).
  - For $(t, t') \in S$ with $t, t' \in Q_{\mathrm{tree}}$: since $t \sim t'$ in $M$ and no edge leaves $Q_{\mathrm{tree}}$ (Lemma 2(2)), every transition $t \xrightarrow{a} u$ has $u \in Q_{\mathrm{tree}}$ and is matched by $t' \xrightarrow{a} u'$ with $u' \in Q_{\mathrm{tree}}$ and $u \sim u'$, so $(u, u') \in S$ (and symmetrically).
  Since $(p, q) = (p_0, q_0) \in S$, we conclude $p \sim q$. $\square$

### Lemma 4 (Self-contained logspace algorithm for bisimilarity of simple edge-labeled trees)
Given a finite LTS $M = (Q, \Sigma, T)$ with $\mathrm{indeg}(s) \le 1$ for all $s \in Q$, and two states $r_1, r_2 \in Q_{\mathrm{tree}}$, deciding whether $r_1 \sim r_2$ (in $T_{r_1} \uplus T_{r_2}$) can be done deterministically in space $O(\log |Q| + \log |\Sigma|)$ — i.e., in $\mathsf{L}$.

*(This reproves the pointer-structure case of Ganardi–Göller–Lohrey, LMCS 2018, Theorem 1, in completely self-contained, explicit stack-register form without storing any auxiliary tables or relying on any external theorem.)*

#### Proof
Fix a total order on $Q$ (the input ordering) and note that for every pair $(u, v)$ with $u \in T_{r_1}$ and $v \in T_{r_2}$ at equal depth from $r_1, r_2$, each child transition $(u, a, u')$ is uniquely determined by $u'$ (since $\mathrm{indeg}(u') = 1$ counts transitions!), so write $\mathrm{lab}(u') := a$ and $\mathrm{parent}(u') := u$ (both computable in $O(\log |Q| + \log |\Sigma|)$ space by scanning $T$).

Define the *bisimulation formula tree* $\mathcal{T}$ with root $(r_1, r_2)$ as follows: the children of a node $(u, v) \in \mathcal{T}$ are all pairs $(u', v') \in Q \times Q$ such that $(u, a, u') \in T$ and $(v, a, v') \in T$ for some (necessarily unique) $a \in \Sigma$, i.e., $\mathrm{lab}(u') = \mathrm{lab}(v')$. Note that:
1. $\mathcal{T}$ is a finite rooted tree: every non-root node $(u', v')$ has unique parent $(\mathrm{parent}(u'), \mathrm{parent}(v'))$ in $\mathcal{T}$, and depths strictly increase up to at most $|Q| - 1$.
2. Let $x_{u, v} \in \{0, 1\}$ be the truth value of $u \sim v$ in $T_{r_1} \uplus T_{r_2}$. Then $x_{u, v}$ satisfies the recursive Boolean equation:
   $$x_{u, v} \;=\; \underbrace{\bigwedge_{u \xrightarrow{a} u'} \bigvee_{v \xrightarrow{a} v'} x_{u', v'}}_{\text{phase } c = 0 \text{ (forth)}} \;\wedge\; \underbrace{\bigwedge_{v \xrightarrow{a} v'} \bigvee_{u \xrightarrow{a} u'} x_{u', v'}}_{\text{phase } c = 1 \text{ (back)}},$$
   where empty conjunctions equal $1$ and empty disjunctions equal $0$. (Because each $u'$ has a unique $\mathrm{lab}(u')$ and each $v'$ has a unique $\mathrm{lab}(v')$, each child $(u', v')$ of $(u, v)$ in $\mathcal{T}$ occurs **exactly once** in phase $c = 0$ and **exactly once** in phase $c = 1$ — width $m = 2$!)
   *(In the state-labeled variant, add the conjunct $[\lambda(u) = \lambda(v)]$.)*
3. For any node $(u, v) \in \mathcal{T}$, let $s(u, v) \ge 1$ be the number of nodes in the subtree of $\mathcal{T}$ rooted at $(u, v)$. Note that $s(u, v) \le |T_{r_1}| \cdot |T_{r_2}| \le |Q|^2$. Since $\mathcal{T}$ admits explicit parent and canonical-next-child navigation in $O(\log |Q| + \log |\Sigma|)$ space, standard pointer-based logspace DFS (storing only the current node $(u', v')$, a single direction bit, and a counter in $\{0, \dots, |Q|^2\}$) computes $s(u, v)$ in space $O(\log |Q| + \log |\Sigma|)$!
4. Define the unique *heavy child* $H(u, v)$ of an internal node $(u, v) \in \mathcal{T}$ to be the child $(u', v')$ maximizing $s(u', v')$, breaking ties lexicographically (first by $u'$, then by $v'$). Every non-heavy child $(u', v') \neq H(u, v)$ is *light* and satisfies
   $$s(u', v') \;\le\; \frac{s(u, v) - 1}{2} \;<\; \frac{s(u, v)}{2}.$$
   Checking whether $(u', v') = H(\mathrm{parent}(u'), \mathrm{parent}(v'))$ takes $O(\log |Q| + \log |\Sigma|)$ space (iterate over all siblings of $(u', v')$ and compare their sizes $s(\cdot)$).

**Exact $O(\log |Q| + \log |\Sigma|)$-space evaluation machine.**
The machine maintains:
- A single current node $(u, v) \in \mathcal{T}$ ($2\lceil \log_2 |Q| \rceil$ bits);
- A single 1-bit register `hv` holding the evaluated value of $H(u, v)$ once the heavy child of $(u, v)$ returns;
- A single 1-bit register `res` holding the return value when ascending from a node;
- A stack $\sigma$ of **2-bit frames** `(c, old_hv) ∈ {0, 1} × {0, 1}`, one frame per light edge on the path from $(r_1, r_2)$ to $(u, v)$;
- $O(\log |Q| + \log |\Sigma|)$ bits of reusable local scratch (for computing `parent`, `lab`, `H`, and scanning transitions).

Execution alternates between three modes (`DESCEND`, `SCAN(phase, outer, inner)`, `ASCEND`):
1. **`DESCEND` at $(u, v)$:**
   - If $(u, v)$ has no children in $\mathcal{T}$, compute the leaf value directly (namely $1$ iff $u$ and $v$ have the exact same set of outgoing labels — which for a childless pair in $\mathcal{T}$ means $\mathrm{en}(u) \cap \mathrm{en}(v) = \emptyset$, so $x_{u, v} = 1$ iff $\mathrm{en}(u) = \mathrm{en}(v) = \emptyset$! — and $\lambda(u) = \lambda(v)$ if state-labeled), set `res` to this value, and go to `ASCEND`.
   - Otherwise, compute the heavy child $(u^*, v^*) = H(u, v)$, set $(u, v) \leftarrow (u^*, v^*)$ **without pushing onto $\sigma$**, and stay in `DESCEND`.
2. **`ASCEND` from $(u, v)$ with return value `res`:**
   - If $(u, v) = (r_1, r_2)$, halt and output `res`.
   - Let $(u_p, v_p) := (\mathrm{parent}(u), \mathrm{parent}(v))$ and determine whether $(u, v) = H(u_p, v_p)$ (using only scratch space).
   - **If $(u, v)$ is heavy:** set `hv := res`, set $(u, v) \leftarrow (u_p, v_p)$, and enter `SCAN` at the very first clause of phase $c = 0$ (no stack pop!).
   - **If $(u, v)$ is light:** pop `(c, old_hv)` from $\sigma$, restore `hv := old_hv`, set $(u, v) \leftarrow (u_p, v_p)$, and resume `SCAN` right after the pair $(u, v)$ in phase $c$:
     - if `res == 1`, the current disjunction succeeds immediately (short-circuit) — advance to the next outer clause of phase $c$ (or switch from $c = 0$ to $c = 1$, or if $c = 1$ finishes, set `res := 1` and go to `ASCEND`);
     - if `res == 0`, advance to the next matching inner child in the current disjunction (if none remains, the conjunction fails — short-circuit, set `res := 0` and go to `ASCEND`).
3. **`SCAN` at $(u, v)$ (with phase $c \in \{0, 1\}$, current outer child `outer`, current inner child `inner`):**
   - For the state-labeled variant, check $\lambda(u) = \lambda(v)$ before starting phase $0$; if false, set `res := 0` and go to `ASCEND`.
   - Scanning outer clauses in phase $c$ (in canonical order of $Q$): for each outer child $w$ with label $a = \mathrm{lab}(w)$, scan matching inner children $w'$ on the opposite side with label $a$ (in canonical order of $Q$). (If no matching $w'$ exists at all for some outer $w$, immediately set `res := 0` and go to `ASCEND`.)
   - For the candidate child pair $(u', v')$ (which is $(w, w')$ if $c = 0$, or $(w', w)$ if $c = 1$):
     - If $(u', v') = H(u, v)$: treat its value as `hv` (already known!) and continue scanning directly (if `hv == 1`, short-circuit the disjunction; if `hv == 0`, advance `inner`).
     - If $(u', v') \neq H(u, v)$ (a **light** child!): push `(c, hv)` onto $\sigma$, set $(u, v) \leftarrow (u', v')$, and go to `DESCEND`.
   - When both phases finish without failing, set `res := 1` and go to `ASCEND`.

*Correctness:* By strong induction on $s(u, v)$, entering `DESCEND` at $(u, v)$ with stack $\sigma$ always eventually reaches `ASCEND` at $(u, v)$ with the exact same stack $\sigma$ and `res` $= x_{u, v}$. Indeed:
- Leaf base case: if $(u, v)$ has no children in $\mathcal{T}$, then $\mathrm{en}(u) \cap \mathrm{en}(v) = \emptyset$. So every outer clause has an empty disjunction ($0$), hence $x_{u, v} = 1$ iff neither $u$ nor $v$ has any outgoing transition (i.e., $\mathrm{en}(u) = \mathrm{en}(v) = \emptyset$). Matches!
- Internal case: `DESCEND` first transitions to $(u^*, v^*) = H(u, v)$ with stack $\sigma$. Since $s(u^*, v^*) < s(u, v)$, by induction it returns to `ASCEND` at $(u^*, v^*)$ with stack $\sigma$ and `res` $= x_{u^*, v^*}$. Because $(u^*, v^*) = H(u, v)$, the machine sets `hv := x_{u^*, v^*}`, sets $(u, v)$ back to its parent, and begins `SCAN` at phase $0$. During `SCAN`, every heavy-child occurrence reads `hv` $= x_{u^*, v^*}$, and every light-child occurrence $(u', v')$ pushes `(c, hv)` (saving `hv`), calls `DESCEND` on $(u', v')$ (which has $s(u', v') < s(u, v)$), and by induction returns to `ASCEND` at $(u', v')$ with stack $\sigma \cdot (c, x_{u^*, v^*})$ and `res` $= x_{u', v'}$. Because $(u', v')$ is light, the machine pops `(c, x_{u^*, v^*})`, restores `hv`, recovers the exact position $(c, \text{outer}, \text{inner})$ uniquely from $(c, u', v')$ (since each $(u', v')$ appears exactly once in each phase $c \in \{0, 1\}$!), and continues evaluating the exact formula for $x_{u, v}$ with short-circuiting. Thus `SCAN` finishes at `ASCEND` for $(u, v)$ with stack $\sigma$ and `res` $= x_{u, v}$.

*Space complexity:* Whenever a 2-bit frame is pushed onto $\sigma$, the subtree size $s(u, v)$ strictly halves: $s(u', v') < s(u, v) / 2$. Since $s(r_1, r_2) \le |Q|^2$, the stack $\sigma$ holds at most $\lfloor \log_2 s(r_1, r_2) \rfloor \le 2 \lfloor \log_2 |Q| \rfloor$ frames, i.e., at most $4 \log_2 |Q|$ bits! All registers and scratch together occupy $O(\log |Q| + \log |\Sigma|)$ bits. (Notice `outer` and `inner` are also $O(\log |Q|)$ bits of reusable scratch while scanning a single node's formula; they are never pushed onto the stack because they are reconstructed from $(c, u', v')$ upon return!) $\square$

### Theorem 2 (`SBTS` with indegree $\le 1$, `GHR95` B.4.1 Remark)
Given a finite (possibly nondeterministic) LTS $M = (Q, \Sigma, T)$ with $\mathrm{indeg}(s) \le 1$ for every $s \in Q$, and two states $p, q \in Q$, deciding whether $p \sim q$ is **$\mathsf{L}$-complete**. It remains $\mathsf{L}$-complete when restricted to $\mathrm{indeg}(s) = \mathrm{outdeg}(s) = 1$ for all $s \in Q$ and $|\Sigma| = 2$ (under many-one $\mathsf{NC}^1$ reductions), and under $\mathsf{AC}^0$ reductions when $\mathrm{indeg}(s) \le 1$, $\mathrm{outdeg}(s) \le 1$, and $|\Sigma| = 1$. The same $\mathsf{L}$-completeness holds for the state-labeled variant.

#### Proof
**Membership in $\mathsf{L}$.**
1. Using Lemma 2(4), test in logspace whether $p \in Q_{\mathrm{cyc}}$ and whether $q \in Q_{\mathrm{cyc}}$.
2. If exactly one of $p, q$ is in $Q_{\mathrm{cyc}}$, reject (by Lemma 2(3)).
3. If both $p, q \in Q_{\mathrm{tree}}$, invoke the $O(\log |Q| + \log |\Sigma|)$-space algorithm of Lemma 4 on $(p, q)$ and output its answer.
4. If both $p, q \in Q_{\mathrm{cyc}}$, compute $\ell_1 = |C(p)|$ and $\ell_2 = |C(q)|$ in logspace (Lemma 2(4)). Maintain the current cycle pair $(u, v) = (p_k, q_k)$ (initialized to $(p, q)$) and a counter $k \in \{0, \dots, \ell_1 \ell_2 - 1\}$ (requiring $2 \lceil \log_2 |Q| \rceil$ bits). For each $k$:
   - Compute $(\alpha(u), u_{\mathrm{next}})$ and $(\alpha(v), v_{\mathrm{next}})$ (Lemma 2(4)). Reject if $\alpha(u) \neq \alpha(v)$ (or if $\lambda(u) \neq \lambda(v)$ in the state-labeled variant).
   - For every transition $(u, a, t) \in T$ with $t \neq u_{\mathrm{next}}$ (i.e., $(a, t) \in \mathrm{tree}(u)$): scan all transitions $(v, a, t') \in T$ with $t' \neq v_{\mathrm{next}}$ (i.e., $(a, t') \in \mathrm{tree}(v)$) and call Lemma 4 on $(t, t')$. If no such $t'$ satisfies $t \sim t'$, reject.
   - Symmetrically, for every transition $(v, a, t') \in T$ with $t' \neq v_{\mathrm{next}}$, verify that some $(u, a, t) \in T$ with $t \neq u_{\mathrm{next}}$ satisfies $t \sim t'$ (via Lemma 4); otherwise reject.
   - Advance $(u, v) \leftarrow (u_{\mathrm{next}}, v_{\mathrm{next}})$ and increment $k$.
   If all $\ell_1 \ell_2$ iterations pass, accept.

Correctness follows verbatim from Lemma 3. Since the outer loop stores only $(u, v, k, t, t')$ plus $O(\log |Q| + \log |\Sigma|)$ bits of scratch and calls Lemma 4 (whose space is reused on each call and bounded by $O(\log |Q| + \log |\Sigma|)$), total workspace is $O(\log |Q| + \log |\Sigma|)$.

**$\mathsf{L}$-hardness (even for $\mathrm{indeg}(s) = \mathrm{outdeg}(s) = 1$ and $|\Sigma| = 2$).**
We reduce from $\mathsf{co}\text{-}\mathsf{DCA}$ (the complement of Disjoint Cycle Accessibility: given a permutation $\pi : [n] \to [n]$ and $s, t \in [n]$, decide whether $s$ and $t$ lie in **distinct** cycles of $\pi$). By Cook and McKenzie (*J. Algorithms* 8(3):385–394, 1987), `DCA` is $\mathsf{L}$-complete under many-one $\mathsf{NC}^1$ reductions; since $\mathsf{NC}^1$ is closed under negation (and $\mathsf{L} = \mathsf{coL}$), $\mathsf{co}\text{-}\mathsf{DCA}$ is also $\mathsf{L}$-complete under many-one $\mathsf{NC}^1$ reductions.

Given $(\pi, s, t)$ with $s \neq t$ (if $s = t$, output a fixed NO-instance with a $1$-cycle labeled $a$ and a $1$-cycle labeled $b$):
Define $M = ([n] \uplus [n]', \{a, b\}, T)$ where $[n]' = \{i' : i \in [n]\}$ and:
- For every $i \in [n] \setminus \{t\}$, add $(i, a, \pi(i))$ to $T$; for $i = t$, add $(t, b, \pi(t))$ to $T$.
- For every $i \in [n]$, add $(i', a, \pi(i)')$ to $T$.
Output $(M, s, s')$.

Since $\pi$ is a bijection, every state in $M$ has $\mathrm{indeg} = 1$ and $\mathrm{outdeg} = 1$ (and $M$ is even total on single-edge transitions, and partial deterministic over $\{a, b\}$). Every state in $[n]'$ emits the unique infinite label sequence $a^\omega$. The state $s \in [n]$ emits $a^\omega$ iff its cycle in $\pi$ does not contain $t$; otherwise it emits $a^k b \cdots$ for some $k \ge 0$ and fails to match $s'$. Thus $s \sim s' \iff (\pi, s, t) \in \mathsf{co}\text{-}\mathsf{DCA}$. The reduction is computable in $\mathsf{AC}^0$ (hence $\mathsf{NC}^1$ and logspace). (For $\mathrm{indeg}(s) \le 1$, $\mathrm{outdeg}(s) \le 1$, and $|\Sigma| = 1$, the $\mathsf{AC}^0$ reduction from `ORD` in Theorem 1 already applies.) $\square$

---

## 4. Parallel-Edge Multigraph Variant

### Proposition 3
If the indegree constraint in Theorem 2 instead counts distinct in-neighbors, $|\{u \in Q : \exists a \in \Sigma,\, (u, a, s) \in T\}| \le 1$ (allowing parallel transitions with distinct labels between the same pair $(u, s)$), then deciding $p \sim q$ is:
- **$\mathsf{L}$-complete** for every fixed alphabet $|\Sigma| = O(1)$;
- **$\mathsf{L}$-hard and in $\mathsf{AC}^1 \cap \mathsf{DSPACE}(\log |Q| \cdot \log(|\Sigma| + 1)) \subseteq \mathsf{NC}^2$** for arbitrary unbounded $\Sigma$.

*(Here $\mathsf{AC}^1$ denotes uniform polynomial-size circuits of depth $O(\log |M|)$ with unbounded fan-in $\wedge, \vee$ gates, which satisfies $\mathsf{AC}^1 \subseteq \mathsf{NC}^2$.)*

#### Proof
Lemma 2(1)–(4) holds verbatim with the single change that a cycle vertex $u \in Q_{\mathrm{cyc}}$ may carry a *set* of cycle labels $L_C(u) := \{a \in \Sigma : (u, a, \mathrm{next}(u)) \in T\}$ (still targeting a unique $\mathrm{next}(u) \in Q_{\mathrm{cyc}}$). Lemma 3 holds verbatim with condition (1) replaced by $L_C(p_k) = L_C(q_k)$ (checkable in $O(\log |Q| + \log |\Sigma|)$ space by looping over $a \in \Sigma$, and in $\mathsf{AC}^0$ in parallel over all $k$ and $a$).

**Space bound $O(\log |Q| \cdot \log(|\Sigma| + 1))$.**
In the tree subroutine (Lemma 4), define $A(u, u') := \{a \in \Sigma : (u, a, u') \in T\}$. Each child pair $(u', v')$ of $(u, v)$ in $\mathcal{T}$ can now occur at most $m := 2|\Sigma|$ times in the formula
$$x_{u, v} \;=\; \bigwedge_{u'} \bigwedge_{a \in A(u, u')} \bigvee_{v' : a \in A(v, v')} x_{u', v'} \;\wedge\; \bigwedge_{v'} \bigwedge_{a \in A(v, v')} \bigvee_{u' : a \in A(u, u')} x_{u', v'}$$
(at most once per label $a \in \Sigma$ in each of the two phases $c \in \{0, 1\}$). Replacing each 2-bit stack frame `(c, old_hv)` with `(c, a, old_hv)` of size $\lceil \log_2(|\Sigma| + 1) \rceil + 2$ bits — so that on return from a light child $(u', v')$, the tuple $(c, a, u', v')$ uniquely determines the exact position in the formula — yields total stack size
$$O\bigl(\log |Q| \cdot \log(|\Sigma| + 1)\bigr).$$
(Equivalently, apply Ganardi–Göller–Lohrey, *LMCS* 2018, Theorem 4, to the tree-shaped circuit of width $m \le 2|\Sigma|$ and size $\mathrm{poly}(|Q|, |\Sigma|)$.) When $|\Sigma| = O(1)$, this is $O(\log |Q|)$, giving $\mathsf{L}$-completeness (with $\mathsf{L}$-hardness from Theorem 2).

**Parallel bound $\mathsf{AC}^1 \subseteq \mathsf{NC}^2$ (unbounded $\Sigma$).**
For any tree pair $(r_1, r_2) \in Q_{\mathrm{tree}} \times Q_{\mathrm{tree}}$, consider the product forest $\mathcal{F}$ on $Q_{\mathrm{tree}} \times Q_{\mathrm{tree}}$ where $(u', v')$ is a child of $(u, v)$ iff $u' \in Q_{\mathrm{tree}}$ is a child of $u$, $v' \in Q_{\mathrm{tree}}$ is a child of $v$, and $A(u, u') \cap A(v, v') \neq \emptyset$. Every pair $(u', v')$ has at most one parent $(\mathrm{parent}(u'), \mathrm{parent}(v'))$ in $\mathcal{F}$, and $\mathcal{F}$ is acyclic of size at most $|Q|^2$, so $\mathcal{F}$ (and each local formula $\varphi_{u, v}$) is computable in $\mathsf{AC}^0$ — with no reachability preprocessing required.

Notice that each node formula $\varphi_{u, v}$ is a **monotone** depth-2 unbounded-fan-in Boolean formula ($\wedge$-$\vee$, plus $[\lambda(u) = \lambda(v)]$ in the state-labeled variant) over the variables $x_{u', v'}$ of its children in $\mathcal{F}$. Hence, once all but at most one child variable of $(u, v)$ have been substituted by constants in $\{0, 1\}$:
- if zero variables remain, $\varphi_{u, v}$ evaluates to a constant in $\{0, 1\}$ in $\mathsf{AC}^0$;
- if one variable $y$ remains, the induced unary function $f(y) := \varphi_{u, v}|_{y}$ is monotone, so $f \in \{\mathbf{0}, \mathbf{1}, \mathrm{id}\}$ (computable in $\mathsf{AC}^0$ by evaluating at $y = 0$ and $y = 1$ in parallel!).

Moreover, the monoid $\{\mathbf{0}, \mathbf{1}, \mathrm{id}\}$ under function composition is associative and has constant size. We run the following synchronous parallel contraction algorithm for $R := \lfloor \log_2(|Q|^2) \rfloor + 1$ rounds on $\mathcal{F}$, maintaining for each node $x \in \mathcal{F}$ either a known constant $b_x \in \{0, 1\}$, or its original $\mathsf{AC}^0$ formula $\varphi_x$ together with a list of slot pointers $(y, g)$ where $y \in \mathcal{F} \cup \{\bot\}$ and $g \in \{\mathbf{0}, \mathbf{1}, \mathrm{id}\}$ (initially $(\,c, \mathrm{id}\,)$ for each child $c$ of $x$ in $\mathcal{F}$). In each round (strictly $\mathsf{AC}^0$, polynomial size):
1. **Classify:** For each non-constant node $x$, count its slots whose target $y$ is not $\bot$ (and $g = \mathrm{id}$). If $0$ remain, evaluate $\varphi_x$ in $\mathsf{AC}^0$ and mark $x$ as **constant** $b_x \in \{0, 1\}$. If $1$ remains (say $y$), evaluate $\varphi_x$ at $y = 0$ and $y = 1$ in parallel; if both agree, mark $x$ as **constant**; otherwise (by monotonicity) mark $x$ as **unary** with target $y$ (inducing $\mathrm{id}$). Otherwise mark $x$ as **branching**.
2. **Shortcut:** For each non-constant node $x$ and each slot $(y, \mathrm{id})$ of $x$: if $y$ is constant $b_y$, replace $(y, \mathrm{id})$ by $(\bot, b_y)$; if $y$ is unary with target $z$, replace $(y, \mathrm{id})$ by $(\bot, b_z)$ if $z$ is constant $b_z$, or by $(z, \mathrm{id})$ otherwise.

*(Note: nodes do not need to test reachability from the root; unreachable nodes simply contract harmlessly in parallel and cannot affect any reachable node.)*

**Exact round bound $\lfloor \log_2 |\mathcal{F}| \rfloor + 1$.** Fix any root $(r_1, r_2)$ of $\mathcal{F}$, and let $V_r$ be the set of non-constant nodes reachable from $(r_1, r_2)$ along current live slots at the start of round $r$ (if $(r_1, r_2)$ is already constant, we are done). Partition $V_r = L \uplus U \uplus B$ into leaves ($0$ live slots), unary nodes ($1$ live slot), and branching nodes ($\ge 2$ live slots). Since $\mathcal{F}$ stays a rooted tree throughout, $|B| \le |L| - 1$, so $2|L| + |U| \ge |V_r| + 1$. After Step 2:
- every node in $L$ is marked constant and eliminated;
- along every maximal directed path $u_1 \to u_2 \to \cdots \to u_k$ of nodes in $U$ (with $u_k$'s child not in $U$ and $u_1$'s parent either absent or in $B$), every odd-indexed node $u_1, u_3, \dots$ is bypassed by its branching parent (eliminating $\lceil k/2 \rceil$ nodes), except that if $u_1 = (r_1, r_2)$ is the root itself, then $u_2, u_4, \dots$ are bypassed by their predecessors (eliminating $\lfloor k/2 \rfloor$ nodes). Thus at least $(|U| - 1)/2$ nodes of $U$ are eliminated from $V_{r+1}$ (noting that if $u_k$'s child is a constant, $u_k$ also gets eliminated).

Hence $|V_{r+1}| \le |V_r| - |L| - (|U| - 1)/2 = |V_r| - (2|L| + |U| - 1)/2 \le |V_r|/2$ (and strictly $|V_{r+1}| \le \lfloor |V_r|/2 \rfloor$). Because $|V_0| \le |\mathcal{F}| \le |Q|^2$, after at most $\lfloor \log_2(|Q|^2) \rfloor + 1$ rounds every root $(r_1, r_2)$ becomes constant, placing multigraph tree bisimilarity in $\mathsf{AC}^1 \subseteq \mathsf{NC}^2$.

Finally, in Lemma 3, all $0 \le k < \ell_1 \ell_2 \le |Q|^2$ cycle-step checks and all pairs $(t, t')$ of tree children are evaluated in parallel ($\mathsf{AC}^0$ over the $\mathsf{AC}^1$ tree calls, with cycle detection and lengths $\ell_1, \ell_2$ computed by pointer jumping on the unique predecessor map $\mathrm{pred}$ in $\mathsf{AC}^1$). Hence the entire problem belongs to $\mathsf{AC}^1 \cap \mathsf{DSPACE}(\log |Q| \cdot \log(|\Sigma| + 1)) \subseteq \mathsf{NC}^2$. $\square$

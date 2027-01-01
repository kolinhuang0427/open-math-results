# Proof: `Bisim(Trees, DAGs)` Is $\mathsf{AC}^1$-Complete

## Theorem & Status

**Theorem 1.** *The bisimulation problem $\mathrm{Bisim}(\mathrm{Unlabelled\text{-}Trees}, \mathrm{Unlabelled\text{-}DAGs})$ is $\mathsf{AC}^1$-complete under deterministic logspace many-one reductions, both when the input tree is given as a pointer structure and when it is given in term representation. Consequently, $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs}) \in \mathsf{LogCFL}$ if and only if $\mathsf{LogCFL} = \mathsf{AC}^1$.*

This resolves the secondary open problem stated in Section 6 (p. 28) of Moses Ganardi, Stefan Göller, and Markus Lohrey, *"The Complexity of Bisimulation and Simulation on Finite Systems"*, *Logical Methods in Computer Science* **14**(4:5):1–29, 2018 (`doi:10.23638/lmcs-14(4:5)2018`, CrossRef verified `2018-10-26`, `update-to: None`, `is-referenced-by-count: 0`; `arXiv:1806.00256v2`, `bis-lmcs.tex:2543–2546`; conference version in *Proc. CSL 2016*, *LIPIcs* **62**:12:1–12:17, `doi:10.4230/LIPIcs.CSL.2016.12`, DataCite verified):

> "Another open problem is the exact complexity of the bisimulation problem for a tree and a dag. Our bounds (in $\mathsf{AC}^1$ and $\mathsf{NL}$-hard) are not matching. In many situations (e.g. for various classes of infinite state systems), simulation is harder than bisimulation. We proved that simulation of a tree by a dag (or vice versa) is $\mathsf{LogCFL}$-complete. Hence, one might conjecture that also the bisimulation problem for a tree and a dag belongs to $\mathsf{LogCFL}$."

*(Relation to the primary open problem: the primary bounded tree-width question of the same paragraph is separately addressed by Stefan Göller and Anna Maiworm, *"Bisimulation Equivalence of Tree-Like Structures"*, Zenodo `10.5281/zenodo.25545435`, `2026-12-22`, whose full `580,197`-byte PDF was scanned and announces an $\mathsf{AC}^1$ algorithm for bounded tree-width — and $\mathsf{SAC}^1$ under bounded outdegree — with `0` hits for `LogCFL`, `tree-dag`, or `AC^1-complete`, making no claim on $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs})$. The VoR PDF of LMCS 14(4:5) is unread; exact definitions and quotes are verified against cached `arXiv:1806.00256v2` `bis-lmcs.tex`.)*

---

## 1. Exact Model and Definitions (`arXiv:1806.00256v2`, `bis-lmcs.tex`)

All conventions follow `bis-lmcs.tex` verbatim:
- **Directed graphs and trees (§2.1, `bis-lmcs.tex:185–215`):** A directed graph is $G = (V, E)$ with $E \subseteq V \times V$ (simple, no parallel arcs). A rooted tree $T$ has a root $r \in V(T)$ with a unique directed path from $r$ to every $v \in V(T)$ (edges directed root-to-leaves). Unlabelled graphs are regarded as labelled over a singleton label set.
- **Tree encodings (§2.4, `bis-lmcs.tex:309–322`):** *Pointer representation* gives the edge list $(u, v)$ explicitly; *term representation* encodes a singleton tree as `()` and a root with direct subtrees $r_1, \dots, r_k$ as `(r_1 ... r_k)`.
- **Bisimulation problem (§2.6, `bis-lmcs.tex:355–384`):** For unlabelled graphs $G_1, G_2$, a binary relation $R \subseteq V(G_1 \uplus G_2)^2$ is a bisimulation if for every $(u, v) \in R$, every $(u, u') \in E$ is matched by some $(v, v') \in E$ with $(u', v') \in R$ and vice versa. $\mathrm{Bisim}(\mathcal{C}_1, \mathcal{C}_2)$ asks, given $G_1 \in \mathcal{C}_1$, $G_2 \in \mathcal{C}_2$, and nodes $v_1 \in V(G_1)$, $v_2 \in V(G_2)$, whether $v_1 \sim_{G_1 \uplus G_2} v_2$. *(No requirement is imposed that every node of $G_2$ be reachable from $v_2$.)*
- **$\mathsf{AC}^1$ and $\mathsf{LogCFL}$ (§2.3, `bis-lmcs.tex:238–290`):** $\mathsf{AC}^1$ is the class of languages decided by **logspace-uniform** Boolean circuit families $(C_n)_{n \ge 1}$ of size $n^{O(1)}$ and depth $O(\log n)$ over input literals $\{x_1, \dots, x_n, \neg x_1, \dots, \neg x_n\}$ and unbounded-fan-in $\wedge$- and $\vee$-gates (our hardness proof also handles internal $\neg$-gates, constants $0/1$, and empty-fan-in gates). Logspace uniformity means a deterministic logspace transducer computes $C_n$ from $1^n$; deterministic logspace functions are closed under composition (`bis-lmcs.tex:249`). $\mathsf{LogCFL}$ equals logspace-uniform $\mathsf{SAC}^1$ (bounded fan-in-$2$ $\wedge$-gates, unbounded $\vee$-gates, depth $O(\log n)$).
- **Upper bound (§3.2, `bis-lmcs.tex:1675–1696`):** Ganardi, Göller, and Lohrey prove $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{Graphs}) \in \mathsf{AC}^1$ (via Lemma `lemma-bound-r`, `bis-lmcs.tex:1660–1673`, and logspace-uniform $\mathsf{AC}^1$ computation of the path-length approximants $\approx_k$ up to $k = \lceil 2 \log_2 |T| + 2 \rceil$). Since $\mathrm{Unlabelled\text{-}Trees} \subseteq \mathrm{Trees}$ and $\mathrm{Unlabelled\text{-}DAGs} \subseteq \mathrm{Graphs}$, membership in $\mathsf{AC}^1$ holds immediately for pointer representation; for term representation, converting between term and ancestor/pointer representations lies in $\mathsf{TC}^0 \subseteq \mathsf{L} \subseteq \mathsf{AC}^1$ (`bis-lmcs.tex` §2.4, `L322, L337`), so membership in $\mathsf{AC}^1$ holds for term representation as well.

---

## 2. Proof of $\mathsf{AC}^1$-Hardness

Fix any language $L \in \mathsf{AC}^1$, witnessed by a logspace-uniform family $(C_n)_{n \ge 1}$ of size $p(n) = n^{O(1)}$ and depth $d(n) \le c \lceil \log_2 n \rceil$ for a fixed integer constant $c \ge 1$ depending only on $L$ (for $n \ge 2$; handle the finitely many inputs with $n \in \{0, 1\}$ directly using fixed constant-size YES/NO instances, e.g., $T_0^1 \sim T_0^1$ and $T_0^1 \not\sim T_0^0$). Given an input $w \in \{0, 1\}^n$ ($n \ge 2$), set
$$H := 2 c \lceil \log_2 n \rceil$$
(even, $H \ge 2$, $H \ge 2 d(n)$, $H = O(\log n)$, computable directly from $1^n$ in deterministic logspace without computing the exact DAG depth $d(n)$). We construct in deterministic logspace an unlabelled rooted tree $(T_H^1, r_T)$ and a simple unlabelled DAG $(G, v_{\mathrm{out}})$ of polynomial size such that $w \in L \iff C_n(w) = 1 \iff r_T \sim v_{\mathrm{out}}$.

### 2.1 Canonical Gadget Trees $T_h^0, T_h^1$

Define unlabelled rooted trees $T_h^0$ and $T_h^1$ inductively for integers $h \ge 0$:
- **Base ($h = 0$):** $T_0^0$ is a single leaf (no successors); $T_0^1$ is a root with a single child $T_0^0$.
- **Odd $h \ge 1$ ($\wedge$-layer):** $T_h^1$ is a root with a single child $T_{h-1}^1$; $T_h^0$ is a root with two children $T_{h-1}^1$ and $T_{h-1}^0$.
- **Even $h \ge 2$ ($\vee$-layer):** $T_h^0$ is a root with a single child $T_{h-1}^0$; $T_h^1$ is a root with two children $T_{h-1}^0$ and $T_{h-1}^1$.

*(Here we abuse notation and identify a tree with its root when stating bisimilarity.)*

**Lemma 1 (Distinctness).** *For every $h \ge 0$, $T_h^0 \not\sim T_h^1$.*

*Proof.* By induction on $h$. For $h = 0$, $T_0^1$ has a successor while $T_0^0$ has none, so $T_0^0 \not\sim T_0^1$. For odd $h \ge 1$, every successor of $T_h^1$ is bisimilar to $T_{h-1}^1$, whereas $T_h^0$ has a successor $T_{h-1}^0$, which is not bisimilar to $T_{h-1}^1$ by the induction hypothesis; hence $T_h^0 \not\sim T_h^1$. For even $h \ge 2$, every successor of $T_h^0$ is bisimilar to $T_{h-1}^0$, whereas $T_h^1$ has a successor $T_{h-1}^1 \not\sim T_{h-1}^0$; hence $T_h^0 \not\sim T_h^1$. $\square$

**Lemma 2 (Polynomial size and true $O(\log n)$-space constructibility).** *Let $F_0 = 0, F_1 = 1, F_{k+2} = F_{k+1} + F_k$ be the Fibonacci numbers. For every $h \ge 0$,*
$$\max\bigl(|V(T_h^0)|, |V(T_h^1)|\bigr) = 2 F_{h+3} - 2 = O(\varphi^h), \qquad \varphi = \frac{1 + \sqrt{5}}{2}.$$
*Hence $|V(T_H^1)| = O(n^{2c \log_2 \varphi}) = \mathrm{poly}(n)$. Moreover, a deterministic logspace transducer outputs $T_H^1$ from $H$ in both pointer and term representations.*

*Proof.* Write $m_h = \min(|V(T_h^0)|, |V(T_h^1)|)$ and $M_h = \max(|V(T_h^0)|, |V(T_h^1)|)$. For $h = 0$, $(|V(T_0^0)|, |V(T_0^1)|) = (1, 2)$, so $m_0 = 1 = 2 F_2 - 1$ and $M_0 = 2 = 2 F_3 - 2$. For $h = 1$, $|V(T_1^1)| = 1 + 2 = 3$ and $|V(T_1^0)| = 1 + 2 + 1 = 4$, so $m_1 = 3 = 2 F_3 - 1$ and $M_1 = 4 = 2 F_4 - 2$. For every $h \ge 1$, the single-child tree at level $h$ takes the larger tree from level $h - 1$ as its unique child (at odd $h$, $T_h^1$ takes $T_{h-1}^1$; at even $h$, $T_h^0$ takes $T_{h-1}^0$), while the two-child tree takes both $T_{h-1}^0$ and $T_{h-1}^1$. Hence $m_h = 1 + M_{h-1}$ and $M_h = 1 + M_{h-1} + m_{h-1}$ for all $h \ge 1$. Thus for all $h \ge 2$,
$$M_h = 1 + M_{h-1} + (1 + M_{h-2}) = (M_{h-1} + 2) + (M_{h-2} + 2) - 2,$$
so $M_h + 2$ satisfies the Fibonacci recurrence with $M_0 + 2 = 4 = 2 F_3$ and $M_1 + 2 = 6 = 2 F_4$, yielding $M_h = 2 F_{h+3} - 2$. Since $F_k \le \varphi^k$, $M_H \le 2 \varphi^{2c \lceil \log_2 n \rceil + 5} = O(n^{2c \log_2 \varphi}) = \mathrm{poly}(n)$.

For logspace constructibility, run a non-recursive DFS over $T_H^1$ assigning each node the binary path-code integer $\mathrm{nid} \in [1, 2^{H+2} - 1]$: root has $\mathrm{nid} = 1$; its $j$-th child ($j \in \{0, 1\}$) has $\mathrm{nid} = 2 \cdot \mathrm{nid} + j$; returning to the parent simply replaces $\mathrm{nid}$ with $\lfloor \mathrm{nid} / 2 \rfloor$. Because $2^{H+2} = O(n^{2c}) = \mathrm{poly}(n)$, $\mathrm{nid}$ occupies a single $O(\log n)$-bit register. The DFS stack has depth at most $H + 2$ and stores only a pair $(b, j) \in \{0, 1\} \times \{0, 1, 2\}$ per frame ($3$ bits per frame, since a $2$-child node advances $j$ through $0 \to 1 \to 2$ before popping; the height $h = H - (\mathrm{stack\_len} - 1)$ is implicit from the stack length; the terminal leaf below $(0, 1)$ sits at $h = -1$ and has no children). Total worktape space is therefore $3(H + 2) + O(H) = O(\log n)$ bits. During the DFS:
- in **term representation**, emit `(` on push and `)` on pop;
- in **pointer representation**, emit the directed edge $(\mathrm{nid}, 2\cdot\mathrm{nid} + j)$ on each push.
*(Note: node IDs lie in $[1, 2^{H+2}-1] = \mathrm{poly}(n)$ and are distinct; composing with a second logspace pass that computes each node's DFS visitation rank by re-running the DFS counter in $O(\log n)$ space relabels them contiguously to $\{0, \dots, |V(T_H^1)| - 1\}$.)* $\square$

### 2.2 Dualized, Monotonically Layered, Simple DAG $G$

Let $V(C_n)$ be the gate set of $C_n$ (size $p(n)$), with distinguished output gate $g_{\mathrm{out}}$. We emit the following simple unlabelled directed graph $G$:

1. **Shared canonical gadget nodes $t_h^b$** for $0 \le h < H$ and $b \in \{0, 1\}$:
   - $t_0^0$ has no successors; $t_0^1$ has the single edge $(t_0^1, t_0^0)$.
   - For odd $h$ ($1 \le h < H$): $t_h^1$ has edge $(t_h^1, t_{h-1}^1)$; $t_h^0$ has edges $(t_h^0, t_{h-1}^1)$ and $(t_h^0, t_{h-1}^0)$.
   - For even $h$ ($2 \le h < H$): $t_h^0$ has edge $(t_h^0, t_{h-1}^0)$; $t_h^1$ has edges $(t_h^1, t_{h-1}^0)$ and $(t_h^1, t_{h-1}^1)$.

2. **Dualized gate-layer nodes $v(g, p, h)$** for every gate $g \in V(C_n)$, polarity $p \in \{0, 1\}$ ($p = 1$ positive, $p = 0$ negated), and layer $0 \le h \le H$:
   - **Layer $h = 0$:** Define the Boolean value $\alpha(g, p, 0) \in \{0, 1\}$ as follows: if $g$ is an input literal ($x_i$ or $\neg x_i$), constant ($0$ or $1$), or empty-fan-in $\wedge$ ($= 1$) / $\vee$ ($= 0$), set $\alpha(g, 1, 0)$ to its value on $w$ and $\alpha(g, 0, 0) = 1 - \alpha(g, 1, 0)$; otherwise set $\alpha(g, p, 0) = 0$. Give $v(g, p, 0)$ the single edge $(v(g, p, 0), t_0^0)$ if $\alpha(g, p, 0) = 1$, and no outgoing edges if $\alpha(g, p, 0) = 0$. *(Keeping $v(g, p, 0)$ distinct from $t_0^0, t_0^1$ guarantees zero parallel arcs automatically at layer $1$.)*
   - **Layer $h \ge 1$:** Let $\mathrm{isAnd}(h)$ hold iff $h$ is odd, and let $\mathrm{dummy}_h = t_{h-1}^1$ if $\mathrm{isAnd}(h)$ else $t_{h-1}^0$. Give $v(g, p, h)$ the edge $(v(g, p, h), \mathrm{dummy}_h)$, together with:
     - if $g = \neg g'$: the edge $(v(g, p, h), v(g', 1 - p, h - 1))$;
     - if $g$ is a non-empty $\wedge$- or $\vee$-gate with input set $S \subseteq V(C_n)$: let the effective gate be $\wedge$ iff $(g \text{ is }\wedge) \Leftrightarrow (p = 1)$ (De Morgan's law). If the effective gate matches $\mathrm{isAnd}(h)$, add edges $(v(g, p, h), v(g', p, h - 1))$ for all $g' \in S$; otherwise add the pass-through edge $(v(g, p, h), v(g, p, h - 1))$;
     - otherwise (input literal, constant, or empty-fan-in gate): add the pass-through edge $(v(g, p, h), v(g, p, h - 1))$.

Set $v_{\mathrm{out}} := v(g_{\mathrm{out}}, 1, H)$.

**Properties of $G$:**
- **Acyclic and simple:** Placing $t_0^0$ at layer $-1$, every $t_h^b$ (except $t_0^0$) at layer $h$, and every $v(g, p, h)$ at layer $h$, every edge strictly decreases the layer index (so $G$ is a DAG with no self-loops). Since $\mathrm{dummy}_h \in \{t_{h-1}^0, t_{h-1}^1\}$ is disjoint from $\{v(g', p', h - 1)\}$ and $C_n$ is a simple graph, $G$ has zero parallel arcs. (If an input circuit description permits repeated wire entries in $S$, emit $(v(g, p, h), v(g', p, h - 1))$ only at the first occurrence of $g'$ in $S$, testable in logspace.)
- **Polynomial size & logspace constructibility:** $|V(G)| = 2H + 2 p(n)(H + 1) = O(p(n) \log n) = \mathrm{poly}(n)$. Because the recurrence never queries gate depths, $G$ is generated directly by iterating over $(h, g, p)$ and querying the logspace transducer for $C_n$ (using closure of logspace functions under composition).
- **Output node:** $v_{\mathrm{out}}$ sits at the top layer $H$ and thus has in-degree $0$.

### 2.3 Correctness

Define $\alpha(g, p, h) \in \{0, 1\}$ for all $g \in V(C_n)$, $p \in \{0, 1\}$, and $0 \le h \le H$ by:
- $h = 0$: as in Section 2.2.
- $h \ge 1$: $\alpha(g, p, h) = \alpha(g', 1 - p, h - 1)$ if $g = \neg g'$; $\bigwedge_{g' \in S} \alpha(g', p, h - 1)$ (resp., $\bigvee_{g' \in S} \alpha(g', p, h - 1)$) if $g$ has non-empty input set $S$ and effective operation matching $\mathrm{isAnd}(h)$; and $\alpha(g, p, h - 1)$ otherwise.

**Lemma 3 (Bisimulation invariant).** *For all $0 \le h < H$ and $b \in \{0, 1\}$, $t_h^b \sim T_h^b$. For all $g \in V(C_n)$, $p \in \{0, 1\}$, and $0 \le h \le H$, $v(g, p, h) \sim T_h^{\alpha(g, p, h)}$.*

*Proof.* First, $t_h^b \sim T_h^b$ is immediate by induction on $h$ because the outgoing edges of $t_h^b$ exactly mirror the children of $T_h^b$.

Next we prove $v(g, p, h) \sim T_h^{\alpha(g, p, h)}$ by induction on $h$. At $h = 0$: if $\alpha(g, p, 0) = 0$, $v(g, p, 0)$ has no successors, matching $T_0^0$; if $\alpha(g, p, 0) = 1$, $v(g, p, 0)$ has sole successor $t_0^0 \sim T_0^0$, matching $T_0^1$.

For $h \ge 1$, assume first that $h$ is odd ($\mathrm{isAnd}(h)$ holds). By the induction hypothesis, every successor of $v(g, p, h)$ is bisimilar to $T_{h-1}^0$ or $T_{h-1}^1$. Moreover, the edge to $\mathrm{dummy}_h = t_{h-1}^1 \sim T_{h-1}^1$ guarantees that the bisimulation class $[T_{h-1}^1]$ always occurs among the successors of $v(g, p, h)$. All remaining successors are precisely those whose $\alpha$-values are combined by conjunction (a single value in the $\neg$ and pass-through cases, or $\{\alpha(g', p, h - 1) : g' \in S\}$ in the effective-$\wedge$ case):
- If $\alpha(g, p, h) = 1$, every remaining successor has $\alpha = 1$ and is therefore bisimilar to $T_{h-1}^1$. Thus the set of bisimulation classes of successors of $v(g, p, h)$ is $\{[T_{h-1}^1]\}$, which matches the unique child $T_{h-1}^1$ of $T_h^1$, so $v(g, p, h) \sim T_h^1$.
- If $\alpha(g, p, h) = 0$, at least one remaining successor has $\alpha = 0$ and is bisimilar to $T_{h-1}^0$, while $\mathrm{dummy}_h$ is bisimilar to $T_{h-1}^1$. Thus the set of bisimulation classes of successors of $v(g, p, h)$ is $\{[T_{h-1}^1], [T_{h-1}^0]\}$, which matches the two children of $T_h^0$, so $v(g, p, h) \sim T_h^0$.

The case of even $h \ge 2$ ($\mathrm{isAnd}(h)$ false) is completely dual, with $\mathrm{dummy}_h = t_{h-1}^0$ guaranteeing $[T_{h-1}^0]$ and disjunction combining the remaining successors: $\{[T_{h-1}^0]\}$ matches $T_h^0$ when $\alpha = 0$, and $\{[T_{h-1}^0], [T_{h-1}^1]\}$ matches $T_h^1$ when $\alpha = 1$. $\square$

**Lemma 4 (Monotone convergence).** *Let $\mathrm{val}(g, 1) = C_n(g)(w)$ and $\mathrm{val}(g, 0) = 1 - C_n(g)(w)$, and let $\mathrm{depth}_{C_n}(g)$ be the length of a longest directed path in $C_n$ from $g$ to an input, constant, or empty-fan-in gate. Then:*
1. *For all $g, p$ and $0 \le h < H$, $\alpha(g, p, h) \le \alpha(g, p, h + 1) \le \mathrm{val}(g, p)$.*
2. *For all $g, p$ and all $h$ with $2\,\mathrm{depth}_{C_n}(g) \le h \le H$, $\alpha(g, p, h) = \mathrm{val}(g, p)$.*

*Proof.* (1) We prove $\alpha(g, p, h) \le \alpha(g, p, h + 1)$ for all $g, p$ and $0 \le h < H$ by strong induction on $h$. At $h = 0$: if $\alpha(g, p, 0) = 0$, the inequality is trivial; if $\alpha(g, p, 0) = 1$, then $g$ is an input literal, constant, or empty-fan-in gate, so layer $1$ applies pass-through and yields $\alpha(g, p, 1) = \alpha(g, p, 0) = 1$. Now let $h \ge 1$ and assume $\alpha(g', p', j) \le \alpha(g', p', j + 1)$ for all $g', p'$ and all $0 \le j < h$:
- If layer $h + 1$ applies pass-through for $(g, p)$, then $\alpha(g, p, h + 1) = \alpha(g, p, h)$.
- If $g = \neg g'$, then both layers $h$ and $h + 1$ apply $\neg$-duality, so by the induction hypothesis at $j = h - 1$, $\alpha(g, p, h) = \alpha(g', 1 - p, h - 1) \le \alpha(g', 1 - p, h) = \alpha(g, p, h + 1)$.
- If $g$ is a non-empty $\wedge$- or $\vee$-gate with input set $S$ whose effective operation $\mathrm{op} \in \{\bigwedge, \bigvee\}$ matches $\mathrm{isAnd}(h + 1)$: when $h = 1$, layer $1$ has opposite parity (pass-through), so $\alpha(g, p, 1) = \alpha(g, p, 0) = 0 \le \alpha(g, p, 2)$; when $h \ge 2$, layer $h$ has opposite parity (pass-through from $h - 1$) while layer $h - 1$ has the same parity as layer $h + 1$ and evaluates the same operation $\mathrm{op}$ on layer $h - 2$, so by monotonicity of $\mathrm{op}$ and two applications of the induction hypothesis ($j = h - 2$ and $j = h - 1$),
  $$\alpha(g, p, h) = \alpha(g, p, h - 1) = \mathop{\mathrm{op}}_{g' \in S} \alpha(g', p, h - 2) \le \mathop{\mathrm{op}}_{g' \in S} \alpha(g', p, h) = \alpha(g, p, h + 1).$$

Similarly, $\alpha(g, p, h) \le \mathrm{val}(g, p)$ follows by induction on $h$: at $h = 0$, either $\alpha(g, p, 0) = \mathrm{val}(g, p)$ (input/constant/empty-fan-in) or $\alpha(g, p, 0) = 0 \le \mathrm{val}(g, p)$. For $h \ge 1$, by induction every $\alpha(g', p', h - 1) \le \mathrm{val}(g', p')$; monotonicity of pass-through, $\neg$-duality ($\mathrm{val}(g', 1 - p) = \mathrm{val}(g, p)$), $\bigwedge$, and $\bigvee$ yields $\alpha(g, p, h) \le \mathrm{val}(g, p)$.

(2) Induction on $r = \mathrm{depth}_{C_n}(g)$. For $r = 0$, $\alpha(g, p, 0) = \mathrm{val}(g, p)$, so (1) forces $\alpha(g, p, h) = \mathrm{val}(g, p)$ for all $h \ge 0$. For $r \ge 1$, every input $g'$ of $g$ satisfies $\mathrm{depth}_{C_n}(g') \le r - 1$, so by the induction hypothesis $\alpha(g', p', h') = \mathrm{val}(g', p')$ for all $p' \in \{0, 1\}$ and all $h' \ge 2r - 2$. At least one of the two consecutive layers $2r - 1$ (odd) and $2r$ (even) evaluates $g$'s effective operation (or $\neg$-duality, which executes at every layer $h \ge 1$). At that layer $h^* \in \{2r - 1, 2r\}$, its predecessor layer satisfies $h^* - 1 \ge 2r - 2$, so $\alpha(g, p, h^*) = \mathrm{val}(g, p)$. By (1), $\mathrm{val}(g, p) = \alpha(g, p, h^*) \le \alpha(g, p, h) \le \mathrm{val}(g, p)$ for all $h \ge 2r$. $\square$

**Completing the proof of Theorem 1.** Since $\mathrm{depth}_{C_n}(g_{\mathrm{out}}) \le d(n)$, we have $H \ge 2 d(n) \ge 2\,\mathrm{depth}_{C_n}(g_{\mathrm{out}})$. Combining Lemmas 1, 3, and 4 gives
$$w \in L \iff \mathrm{val}(g_{\mathrm{out}}, 1) = 1 \iff \alpha(g_{\mathrm{out}}, 1, H) = 1 \iff v_{\mathrm{out}} \sim T_H^1.$$
Finally, $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs}) \in \mathsf{LogCFL}$ would yield $\mathsf{AC}^1 \subseteq \mathsf{LogCFL}$, and since $\mathsf{LogCFL} \subseteq \mathsf{AC}^1$ (`bis-lmcs.tex:242`), $\mathsf{LogCFL} = \mathsf{AC}^1$. $\square$

---

## 3. Remarks & Verification

- **Labelled graphs & general graphs:** The same proof shows $\mathsf{AC}^1$-completeness for $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs})$ and $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{Graphs})$ (labelled or unlabelled), since unlabelled inputs are a special case.
- **No hidden assumptions:** We do not require $C_n$ to be layered, monotone, fan-in-restricted, or free of constants/empty-fan-in gates/duplicate wires; $G$ is guaranteed to be a simple, loopless, zero-parallel-arc, unlabelled DAG with in-degree $0$ at $v_{\mathrm{out}}$; and the transducer outputting $T_H^1$ uses true $O(\log n)$-bit worktape space in both pointer and term representations.
- **Standalone verification:** [`verify.py`](verify.py) (pure stdlib, AST-strict zero-float/zero-`/` division, `ALL_CHECKS_PASSED`):
  1. `AST_ZERO_FLOAT_OK`
  2. `CANONICAL_TREES_OK`: $h = 0..10$, exact $M_h = 2 F_{h+3} - 2$ and $m_h = 1 + M_{h-1}$, rooted-tree validity, and $T_h^0 \not\sim T_h^1$ checked by two independent bisimulation checkers (canonical bottom-up IDs and partition refinement $\sim_k$ from `bis-lmcs.tex` §2.6).
  3. `LOGSPACE_TRANSDUCER_OK`: $H = 0..10$, explicit non-recursive DFS with `3(H+2)`-bit stack (`bb ∈ {0, 1}`, `idx ∈ {0, 1, 2}`) and single register `nid ∈ [1, 2^{H+2}-1]`, emitting both pointer edge list and term bracket string, verified isomorphic to recursive $T_H^1$.
  4. `DAG_STRUCTURAL_OK` & `RANDOM_UNLAYERED_CIRCUITS_OK`: `600` random unlayered circuits (`NOT`, direct negated input literals $\neg x_i$, constants `0/1`, empty-fan-in `AND`/`OR`, skip-layer wires, duplicate wires, $d \le 3$, $H \le 6$), verifying DAG simplicity/layering/source property, $t_h^b \sim T_h^b$ ($h = 0..5$, both checkers), $\alpha$-monotonicity and exact convergence at $h \ge 2\,\mathrm{depth}(g)$, and $100\%$ exact match $C(x) = 1 \iff r_T \sim v_{\mathrm{out}}$ (`60` dual-checked with partition refinement).
  5. `ADVERSARIAL_CASES_OK`: `12` explicit boundary circuits (plus direct negated input literals $\neg x_i$ and oversized even $H > 2d$ up to $d \le 4, H \le 8$) and all `16/16` truth-table rows of $(x_0 \vee x_1) \wedge \neg(x_2 \vee (x_3 \wedge 0))$, all dual-checked.

# Proof: `4-IS` is $\mathsf{PLS}$-Complete

**Target:** `4-IS` (`\isFour`) in Gairing–Savani, *"Computing stable outcomes in symmetric additively-separable hedonic games"*, `AAMAS 2011` / `arXiv:1509.05322v1` (`hedonic_mor.tex` §4 `L1488`, §7 `L2119–2120`) / *Math. Oper. Res.* **44**(3):1101–1121 (2019, `doi:10.1287/moor.2018.0960`).  
**Scope:** Completely settles **`4-IS`** (both "at most $4$ coalitions" and "exactly $4$ coalitions"). Does **not** claim `3-IS` (`\isThree`), which remains open.  
**Result:** **`4-IS` is $\mathsf{PLS}$-complete** (under polynomial-time $\mathsf{PLS}$-reductions, using only nonzero integer edge weights in a simple undirected graph).

---

## Theorem

> Finding an individually stable partition with at most $4$ coalitions (or with exactly $4$ coalitions) in a symmetric additively separable hedonic game $G = (V, E, w)$ with nonzero integer edge weights $w: E \to \mathbb{Z} \setminus \{0\}$ is $\mathsf{PLS}$-complete.

*(Corollary: the same construction with $k$ mutually repelling supernodes shows `k-IS` is $\mathsf{PLS}$-complete for every fixed $k \ge 4$.)*

---

## 1. Membership in $\mathsf{PLS}$

Given an instance $G = (V, E, w)$ with $|V| = n$ and integer edge weights $w: E \to \mathbb{Z} \setminus \{0\}$:
- **Feasible solutions:** partitions $p$ of $V$ into at most $4$ coalitions (labeled by $\{0,1,2,3\}$ up to relabeling; for the "exactly $4$" variant, nonempty partitions into $4$ coalitions, assuming $n \ge 4$; for $n \le 3$ the problem is trivial).
- **Initial solution:** put every vertex in coalition $0$ (or for "exactly $4$", put $4$ distinct vertices in coalitions $0,1,2,3$ and the rest in $0$).
- **Potential function (to maximize):**
  $$\Phi(p) := \sum_{\{u, v\} \in E,\; p(u) = p(v)} w(\{u, v\}).$$
- **Neighborhood:** all partitions $p'$ obtained by moving a single player $i \in V$ from $p(i)$ to another coalition $c \in \{0,1,2,3\} \setminus \{p(i)\}$ such that $i$ has no negative edge to any player in $c$ (respecting nonemptiness of $p(i)$ if "exactly $4$" is required; note that in our hardness reduction, $s_0, s_1, s_2, s_3$ always stay in $4$ distinct coalitions, so both variants coincide!).
- **Strict monotonicity:** moving $i$ from $p(i)$ to $c$ changes $\Phi$ by
  $$\Phi(p') - \Phi(p) = \sum_{\{i,j\}\in E,\; j\in c} w(\{i,j\}) - \sum_{\{i,j\}\in E,\; j\in p(i)} w(\{i,j\}),$$
  which is strictly positive if and only if the move is Nash feasible. Hence local optima of $\Phi$ under this neighborhood are precisely the `4-IS`-stable outcomes.
- All three $\mathsf{PLS}$ polynomial-time procedures (initial solution, evaluating $\Phi(p)$, finding an improving neighbor or certifying local optimality) run in polynomial time in the encoding size of $G$ (at most $3n$ candidate moves). Thus `4-IS` $\in \mathsf{PLS}$.

---

## 2. Hardness: $\mathsf{PLS}$-Reduction from `OneEnemyPartyAffiliation*`

We reduce from **`OneEnemyPartyAffiliation*`** (`\nioepa`), proved $\mathsf{PLS}$-complete in Gairing–Savani (`arXiv:1509.05322v1`, Corollary~\ref{c:oepastar}, `L1468`, and Theorem~\ref{t:main_pls}, `L1459`):

- **Input:** a simple undirected graph $G_0 = (V_0, E_0, w_0)$ with nonzero integer weights $w_0 : E_0 \to \mathbb{Z} \setminus \{0\}$ (if rational weights are given, first clear denominators by multiplying by the LCM of all denominators), partitioned into positive edges $E_0^+$ and negative edges $E_0^-$, such that:
  1. Every node $v \in V_0$ is incident to **at most one** negative edge in $E_0^-$.
  2. In any $2$-coalition partition $\pi : V_0 \to \{0, 1\}$, **no** node $v \in V_0$ is indifferent between coalitions $0$ and $1$:
     $$\sum_{\{v,u\}\in E_0,\;\pi(u)=1} w_0(\{v,u\}) \;\neq\; \sum_{\{v,u\}\in E_0,\;\pi(u)=0} w_0(\{v,u\}).$$
- **Goal:** find a $2$-coalition partition $\pi : V_0 \to \{0, 1\}$ such that no node $v \in V_0$ strictly increases its utility by switching from $\pi(v)$ to $1 - \pi(v)$.

Write $n_0 = |V_0|$, $m_- = |E_0^-|$, and $W_0 = \sum_{e \in E_0} |w_0(e)|$. (If $m_- = 0$, the gadget and circuit sections below are empty and the proof still holds verbatim.)

### 2.1 Auxiliary Positive-Edge Logic Network $G_f$ Using Only $\{0, 1, 2, 3\}$

Whereas Gairing–Savani's Lemma~\ref{l:compute_function} used a $5$-th coalition (`4`) to produce outputs in $\{0,1,2,3\}$, our construction needs **only** the following five binary bias outputs, all buildable with **strictly positive edges** and **only coalitions $\{0, 1, 2, 3\}$**:
- For each negative edge $e = \{a, b\} \in E_0^-$:
  - $q_{a',1}^{(e)} \in \{0, 2\}$ and $q_{a',2}^{(e)} \in \{1, 2\}$, both equal to $2$ if $\mathrm{imp}_a(\pi) = 1$, and equal to $0$ and $1$ respectively if $\mathrm{imp}_a(\pi) = 0$;
  - $q_{b',1}^{(e)} \in \{0, 3\}$ and $q_{b',2}^{(e)} \in \{1, 3\}$, both equal to $3$ if $\mathrm{imp}_b(\pi) = 1$, and equal to $0$ and $1$ respectively if $\mathrm{imp}_b(\pi) = 0$;
  - $q_c^{(e)} \in \{2, 3\}$, equal to $3$ if $\mathrm{imp}_a(\pi) = 1$, and equal to $2$ if $\mathrm{imp}_a(\pi) = 0$.

Here $\mathrm{imp}_v(\pi) \in \{0, 1\}$ equals $1$ iff node $v \in V_0$ can strictly improve its utility in $G_0$ by switching from $\pi(v)$ to $1 - \pi(v)$. This Boolean function $f : \{0, 1\}^{n_0} \to \{0, 1\}^{5 m_-}$ (computing $3$ copies of $\mathrm{imp}_a$ and $2$ copies of $\mathrm{imp}_b$ for each $e = \{a, b\} \in E_0^-$) is computable in polynomial time in the encoding size of $G_0$, so there is a polynomial-size fan-in-$2$ $\mathrm{NOR}$ DAG computing $f$ from $\pi \in \{0, 1\}^{n_0}$ whose $5 m_-$ outputs are distinct sink gates (any constant $0$, if needed, is computed as $\mathrm{NOR}(g_0, \mathrm{NOT}(g_0))$ using a skip-level wire from $g_0$ alongside $\mathrm{NOT}(g_0)$). Expanding high fan-out vertices via binary trees of $\mathrm{NOT}$ copy gates (recall $\mathrm{NOR}(x, x) = \neg x$, so two consecutive $\mathrm{NOT}$ gates copy $x$; if an input $v \in V_0$ has fan-out $d \ge 2$, attach a single $\mathrm{NOT}$-gate binary tree rooted at $v$ with at most $2d - 2$ gates to supply unnegated copies), we obtain a polynomial-size fan-in-$2$ $\mathrm{NOR}$ DAG $C$ in which:
- Each input $v \in V_0$ feeds into **at most one** gate;
- Every non-output gate feeds into **at most two** gates;
- Each of the $5 m_-$ output gates feeds into **no** other gate and into **exactly one** domain shifter.

Assign topological levels to $C$ (allowing skip-level wires from strictly higher levels): set $\mathrm{level}(g) := 1$ for every output gate $g$, and inductively set $\mathrm{level}(g) := 1 + \max\{\mathrm{level}(h) : g \text{ feeds } h\}$ for every non-output gate $g$. Let $L := \max_g \mathrm{level}(g)$ (polynomial in the encoding size of $G_0$), and place all inputs $v \in V_0$ at level $L + 1$. Thus every wire goes from a strictly higher level to a strictly lower level. *(Note: strict adjacent-level wiring without skip-level wires or constants cannot compute $f$, since by induction every strictly-layered pure-$\mathrm{NOR}$ gate satisfies $g(\mathbf{0}) \neq g(\mathbf{1})$ whereas $f(\mathbf{0}) = f(\mathbf{1})$ by $0 \leftrightarrow 1$ symmetry; skip-level topological leveling resolves this completely with no change to Lemma 1.)*

We assume four supernodes $s_0, s_1, s_2, s_3$ occupy four distinct coalitions labeled $0, 1, 2, 3$ (enforced below by $-H$), and every non-supernode vertex $x$ is assigned an allowed subset $S_x \subseteq \{0, 1, 2, 3\}$ of size $|S_x| \ge 2$ via edges $\{x, s_j\}$ of weight $+R$ for every $j \in S_x$ (and no edge to $s_j$ for $j \notin S_x$).

#### Lemma 1 (Base $\mathrm{NOR}$ Gate over $\{0, 1, 2\}$)
For a gate $g$ at level $\ell \in \{1, \dots, L\}$ with inputs $u, v$ (restricted to $\{0, 1\}$ in any stable outcome), set $\sigma_\ell := 3^{4\ell - 1}$. Introduce three vertices:
- $w_g$ with allowed set $\{1, 2\}$,
- $x_g$ with allowed set $\{0, 2\}$,
- $y_g$ with allowed set $\{0, 1\}$,

and positive edges (merging $\{w_g, s_2\}$, $\{x_g, s_0\}$, $\{y_g, s_1\}$ with the corresponding $+R$ restriction edges into single edges of weights $R + 27\sigma_\ell$, $R + 9\sigma_\ell$, $R + 3\sigma_\ell$ so $G'$ remains simple):
$$\{u, w_g\},\; \{v, w_g\} : 81\sigma_\ell, \qquad \{w_g, s_2\},\; \{w_g, x_g\} : 27\sigma_\ell, \qquad \{x_g, s_0\},\; \{x_g, y_g\} : 9\sigma_\ell, \qquad \{y_g, s_1\} : 3\sigma_\ell.$$
(Note: if $u$ and $v$ are the same vertex, i.e., a $\mathrm{NOT}$ gate, omit the second edge and keep a single edge $\{u, w_g\}$ of weight $81\sigma_\ell$; the gadget remains a simple graph, the case analysis below holds identically since $u = 1$ still supplies $81\sigma_\ell > 54\sigma_\ell$ to $w_g$ and $u = 0$ still supplies $0$, and every non-output gate at level $\ell \ge 2$ feeds at most two gates $h$ at levels $\mathrm{level}(h) \le \ell - 1$, contributing external weight at most $2 \cdot 81\sigma_{\ell-1} = 2\sigma_\ell$ to its output.)

Suppose $y_g$ additionally receives arbitrary nonnegative edges to other vertices (outside $\{w_g, x_g, s_0, s_1, s_2, s_3\}$) whose total weight is at most $2\sigma_\ell$ (for $\ell \ge 2$, $y_g$ feeds into at most two gates $h$ with $\mathrm{level}(h) \le \ell - 1$, each of weight $81\sigma_{\mathrm{level}(h)} \le 81\sigma_{\ell-1} = \sigma_\ell$, totaling at most $2\sigma_\ell$; for $\ell = 1$, $\sigma_1 = 27$ and $y_g$ feeds into one domain shifter of weight $27 = \sigma_1 \le 2\sigma_1$). Then in every `4-IS`-stable outcome with $w_g \in \{1, 2\}$, $x_g \in \{0, 2\}$, $y_g \in \{0, 1\}$, and $u, v \in \{0, 1\}$, we have:
$$y_g = \mathrm{NOR}(u, v) = \begin{cases} 1 & \text{if } u = v = 0, \\ 0 & \text{otherwise.} \end{cases}$$

**Proof.** Since $w_g, x_g, y_g$ have no incident negative edges, no move inside their allowed sets can be vetoed; each must maximize its own utility over its allowed set (all $+R$ edges tie within the allowed set).
- **Case $u = v = 0$:** For $w_g$, utility (minus $R$) is $0$ at coalition $1$ and $27\sigma_\ell + 27\sigma_\ell [x_g = 2] \ge 27\sigma_\ell$ at coalition $2$, so $w_g = 2$. Then for $x_g$, utility (minus $R$) is $27\sigma_\ell$ at coalition $2$ and $9\sigma_\ell + 9\sigma_\ell [y_g = 0] \le 18\sigma_\ell$ at coalition $0$, so $x_g = 2$. Then for $y_g$, utility (minus $R$) is at least $3\sigma_\ell$ at coalition $1$ and at most $2\sigma_\ell$ (from external edges) at coalition $0$, so $y_g = 1$.
- **Case $u = 1$ or $v = 1$:** For $w_g$, utility (minus $R$) is at least $81\sigma_\ell$ at coalition $1$ and at most $27\sigma_\ell + 27\sigma_\ell = 54\sigma_\ell$ at coalition $2$, so $w_g = 1$. Then for $x_g$, utility (minus $R$) is at least $9\sigma_\ell$ at coalition $0$ and $0$ at coalition $2$, so $x_g = 0$. Then for $y_g$, utility (minus $R$) is at least $9\sigma_\ell$ at coalition $0$ and at most $3\sigma_\ell + 2\sigma_\ell = 5\sigma_\ell < 9\sigma_\ell$ at coalition $1$, so $y_g = 0$. $\square$

#### Lemma 2 (Domain Shifters over $\{0, 1, 2, 3\}$)
Let $y \in \{0, 1\}$ be the output of a level-$1$ gate ($\sigma_1 = 27$, so $3\sigma_1 = 81$). For each required target pair $(y_0, y_1) \in \{(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)\}$, attach a shifter whose output vertex $q \in \{y_0, y_1\}$ connects to a single gadget vertex with weight $\varepsilon := 1$ (and has no negative edges):
- **If $y_0 = 0$ and $y_1 \in \{2, 3\}$ (1-node shifter):** introduce $q$ with allowed set $\{0, y_1\}$ and positive edges $\{y, q\} : 27$ and $\{q, s_{y_1}\} : 9$ (merged with the $+R$ restriction edge into weight $R + 9$).
  - $y = 0 \implies u_q(0) - R \ge 27 > 9 + 1 \ge u_q(y_1) - R \implies q = 0$.
  - $y = 1 \implies u_q(y_1) - R \ge 9 > 1 \ge u_q(0) - R \implies q = y_1$.
- **If $y_0 \neq 0$, i.e. $(y_0, y_1) \in \{(1, 2), (1, 3), (2, 3)\}$ (2-node shifter):** introduce $p$ with allowed set $\{0, y_1\}$ and $q$ with allowed set $\{y_0, y_1\}$, with positive edges $\{y, p\} : 27$, $\{p, s_{y_1}\} : 9$, $\{p, q\} : 9$, $\{q, s_{y_0}\} : 3$ (merging $\{p, s_{y_1}\}$ and $\{q, s_{y_0}\}$ with the $+R$ restriction edges into weights $R + 9$ and $R + 3$).
  - $y = 0 \implies$ for $p$: $u_p(0) - R \ge 27 > 18 \ge u_p(y_1) - R \implies p = 0$. Since $0 \notin \{y_0, y_1\}$, $u_q(y_0) - R \ge 3 > 1 \ge u_q(y_1) - R \implies q = y_0$.
  - $y = 1 \implies$ for $p$: $u_p(y_1) - R \ge 9 > 0 = u_p(0) - R$ (since $y = 1 \notin \{0, y_1\}$ and $q \in \{y_0, y_1\}$ with $y_0 \neq 0$), so $p = y_1$. Then $u_q(y_1) - R \ge 9 > 3 + 1 = 4 \ge u_q(y_0) - R \implies q = y_1$.

In all five cases, $q$ adds a bias weight of $\varepsilon = 1$ to coalition $y_1$ when $y = 1$ and to coalition $y_0$ when $y = 0$, while its total feedback onto $y$ is $27 < 81 = 3\sigma_1$. Moreover, because every vertex of $G_f$ has zero incident negative edges and $+R$ edges to its allowed set of size $\ge 2$ (with $R$ dominating all non-$R$ weights), every vertex of $G_f$ lies in its allowed set in every `4-IS`-stable outcome. $\square$

For each negative edge $e = \{a, b\} \in E_0^-$, connecting:
- $q_{a',1}^{(e)} \in \{0, 2\}$ and $q_{a',2}^{(e)} \in \{1, 2\}$ to $a'$ (each with weight $\varepsilon = 1$),
- $q_{b',1}^{(e)} \in \{0, 3\}$ and $q_{b',2}^{(e)} \in \{1, 3\}$ to $b'$ (each with weight $\varepsilon = 1$),
- $q_c^{(e)} \in \{2, 3\}$ to $c$ (with weight $\varepsilon = 1$),

produces the exact bias vectors (on $\{0, 1, 2, 3\}$):
$$\beta_{a'} = \begin{cases} (1, 1, 0, 0) & \text{if } \mathrm{imp}_a(\pi)=0, \\ (0, 0, 2, 0) & \text{if } \mathrm{imp}_a(\pi)=1, \end{cases} \quad \beta_{b'} = \begin{cases} (1, 1, 0, 0) & \text{if } \mathrm{imp}_b(\pi)=0, \\ (0, 0, 0, 2) & \text{if } \mathrm{imp}_b(\pi)=1, \end{cases} \quad \beta_c = \begin{cases} (0, 0, 1, 0) & \text{if } \mathrm{imp}_a(\pi)=0, \\ (0, 0, 0, 1) & \text{if } \mathrm{imp}_a(\pi)=1. \end{cases}$$

*(Note: in the bias vector for $a'$, coalition $3$ is never optimal because $a'$ has $+R$ to $\{0,1,2\}$ only; similarly $2$ for $b'$ and $\{0,1\}$ for $c$.)*

---

### 2.2 Global Weight Hierarchy

Set:
$$K := 10 \cdot 81\sigma_L = 10 \cdot 3^{4L + 3},$$
$$W_{\mathrm{sc}} := 2K \cdot W_0 = 2K \sum_{e \in E_0} |w_0(e)|,$$
$$M := 10000 \cdot (W_{\mathrm{sc}} + K),$$
$$R := 100 \cdot (2M + 1000 \cdot W_{\mathrm{sc}} + K),$$
$$H := 100 \cdot (|V'| \cdot R + 1),$$
where $|V'|$ is the total number of vertices in the constructed graph $G'$ (which is $n_0 + 4 + 9m_- + |V(G_f)| = \mathrm{poly}(n_0, \log W_0)$). Clearly $\log H = O(L + \log n_0 + \log W_0)$, polynomial in the encoding size of $G_0$, and every edge weight defined below is a **nonzero integer**.

---

### 2.3 The 9-Node `4-IS` Negative-Edge Gadget (No Coalition `4`)

Keep every original vertex $v \in V_0$ with allowed set $S_v = \{0, 1\}$ (edges $\{v, s_0\}, \{v, s_1\}$ of weight $+R$).
Keep every positive edge $e = \{u, v\} \in E_0^+$ directly with scaled weight $2K \cdot w_0(e)$.

For each negative edge $e = \{a, b\} \in E_0^-$ of weight $-w_0(e)$ ($w_0(e) \ge 1$), set $w := K \cdot w_0(e) \ge K$ (so the scaled original edge weight is $-2w$) and delete $\{a, b\}$. Introduce **9** gadget vertices with allowed sets (enforced by $+R$ edges to $s_j$ for $j \in S_x$):
- $a'$: $S_{a'} = \{0, 1, 2\}$,
- $b'$: $S_{b'} = \{0, 1, 3\}$,
- $c$: $S_c = \{2, 3\}$,
- $d$: $S_d = \{0, 1, 2\}$, $\quad e_{\mathrm{g}}$: $S_{e_{\mathrm{g}}} = \{1, 2\}$, $\quad f_{\mathrm{g}}$: $S_{f_{\mathrm{g}}} = \{0, 2\}$,
- $d'$: $S_{d'} = \{0, 1, 3\}$, $\quad e'_{\mathrm{g}}$: $S_{e'_{\mathrm{g}}} = \{1, 3\}$, $\quad f'_{\mathrm{g}}$: $S_{f'_{\mathrm{g}}} = \{0, 3\}$.

Add the following gadget edges (alongside the $-H$ clique on $\{s_0, s_1, s_2, s_3\}$, the $+R$ restriction edges, and the $\varepsilon = 1$ bias edges from $G_f$ onto $a', b', c$; whenever a detector edge in items 4–5 shares a pair $\{x, s_j\}$ with a $+R$ restriction edge, merge them into a single edge of weight $R + 65w$, $R + 50w$, $R + 10w$, or $R + 8w$ so $G'$ remains simple):

1. **Veto edges (weight $-M$):**
   $$\{a, a'\},\quad \{b, b'\},\quad \{c, a'\},\quad \{c, b'\}.$$
2. **Payoff-mirroring and balancing edges:**
   $$\{a, b'\}: 2w, \quad \{b, a'\}: 2w, \quad \{a', b'\}: 2w, \quad \{a', e_{\mathrm{g}}\}: w, \quad \{a', f_{\mathrm{g}}\}: w, \quad \{b', e'_{\mathrm{g}}\}: w, \quad \{b', f'_{\mathrm{g}}\}: w.$$
3. **Anti-trap detector edge (positive weight $+1000w$, eliminating $c \in \{0, 1\}$ traps):**
   $$\{c, a\}: 1000w.$$
4. **Domain-switch detector subsystem $(d, e_{\mathrm{g}}, f_{\mathrm{g}})$ (all positive):**
   $$\{c, d\}: 100w, \quad \{d, s_2\}: 65w, \quad \{d, s_0\}: 50w, \quad \{d, s_1\}: 50w,$$
   $$\{d, e_{\mathrm{g}}\}: 10w, \quad \{e_{\mathrm{g}}, s_2\}: 8w, \quad \{e_{\mathrm{g}}, s_1\}: 10w, \qquad \{d, f_{\mathrm{g}}\}: 10w, \quad \{f_{\mathrm{g}}, s_2\}: 8w, \quad \{f_{\mathrm{g}}, s_0\}: 10w.$$
5. **Symmetric detector subsystem $(d', e'_{\mathrm{g}}, f'_{\mathrm{g}})$ (replace $2 \leftrightarrow 3$, $a' \leftrightarrow b'$):**
   $$\{c, d'\}: 100w, \quad \{d', s_3\}: 65w, \quad \{d', s_0\}: 50w, \quad \{d', s_1\}: 50w,$$
   $$\{d', e'_{\mathrm{g}}\}: 10w, \quad \{e'_{\mathrm{g}}, s_3\}: 8w, \quad \{e'_{\mathrm{g}}, s_1\}: 10w, \qquad \{d', f'_{\mathrm{g}}\}: 10w, \quad \{f'_{\mathrm{g}}, s_3\}: 8w, \quad \{f'_{\mathrm{g}}, s_0\}: 10w.$$

Notice that the entire graph $G'$ is simple (no parallel edges, no self-loops), every edge has nonzero integer weight, and $a, b$ are connected to no other gadget because each node in $G_0$ is incident to at most one edge in $E_0^-$. (Say $a$ is *locked* if $a' = 1 - a$, and $b$ is *locked* if $b' = 1 - b$.)

---

## 3. Correctness Proof

The polynomial-time $\mathsf{PLS}$ solution-mapping function $g(G_0, p)$ sends any feasible `4-IS` partition $p$ of $G'$ to the bipartition $\pi : V_0 \to \{0, 1\}$ defined by $\pi(v) := 0$ if $p(v) = p(s_0)$ and $\pi(v) := 1$ otherwise (which matches Step 2 on every local optimum). Let $p$ be any `4-IS`-stable partition of $G'$ (into at most $4$ coalitions, or exactly $4$ coalitions).

### Step 1: Supernodes occupy $4$ distinct coalitions
If two supernodes $s_i, s_j$ ($i \neq j$) shared a coalition in $p$, then by pigeonhole at least one of the $4$ coalition slots contains no supernode (for the "at most $4$" variant it may be empty; for the "exactly $4$" variant it is nonempty and contains no supernode, and moving $s_i$ there keeps $s_j$'s coalition nonempty). Moving $s_i$ to that coalition cannot be vetoed and yields utility at least $0$ (since no non-supernode has a negative edge to $s_i$), whereas its current utility is at most $-H + 2|V'| \cdot R < 0$ (since every merged non-supernode edge to $s_i$ has weight at most $R + 65w < 2R$). Contradiction. Thus $s_0, s_1, s_2, s_3$ occupy $4$ distinct coalitions, which we identify with $\{0, 1, 2, 3\}$. In particular, every non-supernode vertex shares its coalition with some $s_j$, so no single-player move of a non-supernode in Steps 2–6 can empty its current coalition (hence both the "at most $4$" and "exactly $4$" feasibility constraints hold automatically for all moves below).

### Step 2: Original nodes lie in $\{0, 1\}$ and all $G_f$ nodes compute $f(\pi)$
Every vertex $v \in V_0$ has $+R$ to $s_0$ and $s_1$, and is incident to at most one negative edge ($\{v, v'\}$ of weight $-M$). Hence at least one $j \in \{0, 1\}$ does not contain $v'$; moving $v$ to $j$ cannot be vetoed and gives utility at least $R$, whereas any coalition in $\{2, 3\}$ gives utility at most $W_{\mathrm{sc}} + 1000 W_{\mathrm{sc}} + 81\sigma_L < R$. Therefore $v \in \{0, 1\}$ for all $v \in V_0$. Define $\pi(v) := p(v) \in \{0, 1\}$.

Every vertex $x \in V(G_f)$ has zero incident negative edges and $+R$ to its allowed set $S_x \subseteq \{0, 1, 2, 3\}$ ($|S_x| \ge 2$). Since all non-$R$ edges incident to $x$ sum to at most $162\sigma_L + 27\sigma_L + 27\sigma_L < K < R$ (for $w_g$), $27\sigma_L + 18\sigma_L < K < R$ (for $x_g$), $9\sigma_L + 5\sigma_L < K < R$ (for $y_g$), and $46 < K < R$ (for shifter nodes), we have $p(x) \in S_x$. By Lemmas 1 and 2 (inducting downward over topological level $\ell = L, L - 1, \dots, 1$, since every gate at level $\ell$ takes inputs exclusively from strictly higher levels in $C$ or from $V_0$ at level $L + 1$, and feeds at most two gates at strictly lower levels with total external weight $\le 2\sigma_\ell$, and then evaluating the shifters), every gadget's bias nodes $q_{a',1}^{(e)}, q_{a',2}^{(e)}, q_{b',1}^{(e)}, q_{b',2}^{(e)}, q_c^{(e)}$ deliver the exact bias vectors $\beta_{a'}, \beta_{b'}, \beta_c$ determined by $\mathrm{imp}_a(\pi)$ and $\mathrm{imp}_b(\pi)$.

### Step 3: Detector subsystems $(d, e_{\mathrm{g}}, f_{\mathrm{g}})$ and $(d', e'_{\mathrm{g}}, f'_{\mathrm{g}})$
Fix any negative edge $e = \{a, b\} \in E_0^-$. None of $d, e_{\mathrm{g}}, f_{\mathrm{g}}$ has any incident negative edge, and all non-$R$ edges incident to each have total weight at most $285w < R$ (for $d$: $100w + 65w + 50w + 50w + 10w + 10w = 285w$; for $e_{\mathrm{g}}, f_{\mathrm{g}}$: $w + 10w + 8w + 10w = 29w$), so $d \in \{0,1,2\}$, $e_{\mathrm{g}} \in \{1,2\}$, $f_{\mathrm{g}} \in \{0,2\}$.
- **If $c \in \{2, 3\}$:** For $d$, utility minus $R$ is $65w + 100w[c=2] + 10w[e_{\mathrm{g}}=2] + 10w[f_{\mathrm{g}}=2] \ge 65w$ at coalition $2$, while at $0$ (resp. $1$) it is at most $50w + 10w = 60w < 65w$. Hence $d = 2$. Then for $e_{\mathrm{g}}$ (resp. $f_{\mathrm{g}}$), utility minus $R$ at $2$ is at least $10w + 8w = 18w$, while at $1$ (resp. $0$) it is at most $10w + w = 11w < 18w$ (even if $a'$ is at $1$ or $0$). Hence $(d, e_{\mathrm{g}}, f_{\mathrm{g}}) = (2, 2, 2)$.
- **If $c \in \{0, 1\}$:** For $d$, utility minus $R$ at $c$ is at least $100w + 50w = 150w$, while at $2$ it is at most $65w + 10w + 10w = 85w$ and at $1 - c$ it is at most $50w + 10w = 60w$. Hence $d = c$. Since $d \in \{0, 1\}$, for $e_{\mathrm{g}}$ (resp. $f_{\mathrm{g}}$), utility minus $R$ at $1$ (resp. $0$) is at least $10w$, while at $2$ it is at most $8w + w = 9w < 10w$ (even if $a' = 2$). Hence $(d, e_{\mathrm{g}}, f_{\mathrm{g}}) = (c, 1, 0)$.

By exact $2 \leftrightarrow 3$, $a' \leftrightarrow b'$ symmetry, $(d', e'_{\mathrm{g}}, f'_{\mathrm{g}}) = (3, 3, 3)$ if $c \in \{2, 3\}$, and $(d', e'_{\mathrm{g}}, f'_{\mathrm{g}}) = (c, 1, 0)$ if $c \in \{0, 1\}$.

### Step 4: Allowed domains and collision-freeness of $(a', b', c)$
Write $u_x(j)$ for the utility of $x$ if placed in coalition $j$ (holding all other players fixed). Recall $a, b \in \{0, 1\}$.
- **Claim 4.1: $a' \in \{0, 1, 2\}$, $b' \in \{0, 1, 3\}$, and $c \in \{2, 3\}$.**
  - Suppose $a' = 3$. Since $a'$ has only two negative edges ($\{a', a\}$ and $\{a', c\}$) and $|S_{a'}| = 3$, some $j \in \{0, 1, 2\}$ contains neither $a$ nor $c$. Moving $a'$ to $j$ is unblocked and gives $u_{a'}(j) \ge R > 6w + 2 \ge u_{a'}(3)$, contradiction. Thus $a' \in \{0, 1, 2\}$. Symmetrically, $b' \in \{0, 1, 3\}$.
  - Suppose for contradiction that $c \in \{0, 1\}$. By Step 3, $(d, e_{\mathrm{g}}, f_{\mathrm{g}}) = (c, 1, 0)$ and $(d', e'_{\mathrm{g}}, f'_{\mathrm{g}}) = (c, 1, 0)$.
    - *Subcase $c = 1 - a$:* First note $b' = 3$: otherwise (since $a' \in \{0, 1, 2\}$ and $b' \in \{0, 1, 3\}$) neither $a'$ nor $b'$ lies in coalition $3$, so $c$ can move unblocked from $1 - a$ to $3$, earning $u_c(3) \ge R > 200w + 1 \ge u_c(1 - a)$, contradiction. In particular, $b' = 3 \neq a$. Moreover $a' \neq a$ (else $2 \notin \{a, c\}$ and $a'$ incurs $-M$ from $a$, so $a'$ moves unblocked from $a$ to $2$, gaining at least $M - 6w - 2 > 0$). Thus coalition $a$ contains neither $a'$ nor $b'$, so $c$ can move unblocked from $1 - a$ to $a$, earning $u_c(a) \ge 1000w > 200w + 1 \ge u_c(1 - a)$, contradiction.
    - *Subcase $c = a$:* Now $1 - a \notin \{a, c\}$, so $a'$ is unblocked from entering $1 - a$. Since $e_{\mathrm{g}} = 1$ and $f_{\mathrm{g}} = 0$, $a'$ receives $w$ from $\{e_{\mathrm{g}}, f_{\mathrm{g}}\}$ at $1 - a$ and $0$ from $\{e_{\mathrm{g}}, f_{\mathrm{g}}\}$ at $2$. Hence $u_{a'}(1 - a) \ge R + w > R + 2 \ge u_{a'}(2)$ (and $a'$ cannot be at $c = a$ either, since $u_{a'}(a) \le R - M + 6w + 2 < R$), forcing $a' = 1 - a$. Therefore coalition $2$ contains neither $a'$ nor $b'$ (since $b' \in \{0, 1, 3\}$)! Moving $c$ unblocked from $a$ to $2$ gives $u_c(2) \ge R > 1200w + 1 \ge u_c(a)$, contradiction.
  - Thus $c \in \{2, 3\}$.
- **Claim 4.2: $a' \neq a$, $a' \neq c$, $b' \neq b$, and $b' \neq c$.**
  - Since $a \in \{0, 1\}$ and $c \in \{2, 3\}$, coalition $1 - a \in \{0, 1\}$ contains neither $a$ nor $c$. If $a' \in \{a, c\}$, then $u_{a'}(a') \le R - M + 6w + 2 < R \le u_{a'}(1 - a)$, so $a'$ improves by moving unblocked to $1 - a$, contradiction. Symmetrically, $b' \notin \{b, c\}$.

### Step 5: Exact tie-breaking and lock behavior of $(a', b', c)$
By Steps 3 and 4, $c \in \{2, 3\}$, $(d, e_{\mathrm{g}}, f_{\mathrm{g}}) = (2, 2, 2)$, $(d', e'_{\mathrm{g}}, f'_{\mathrm{g}}) = (3, 3, 3)$, $a' \in \{1 - a, 2\} \setminus \{c\}$, and $b' \in \{1 - b, 3\} \setminus \{c\}$.
- **If $c = 2$:** Then $a' \neq 2$, so **$a' = 1 - a$** ($a$ is locked!). Moreover, $\{a, a'\} = \{0, 1\}$, so $b'$ receives exactly $2w$ from $\{a, a'\}$ at coalition $0$, exactly $2w$ from $\{a, a'\}$ at coalition $1$, and exactly $2w$ from $\{e'_{\mathrm{g}}, f'_{\mathrm{g}}\} = \{3, 3\}$ at coalition $3$! Thus $b'$'s utility at $1 - b$ and $3$ is $R + 2w + \beta_{b'}(\cdot)$, and both moves are unblocked (since $b \neq 1 - b$, $b \neq 3$, $c = 2 \notin \{1 - b, 3\}$). Therefore:
  - $\mathrm{imp}_b(\pi) = 0 \implies \beta_{b'}(1-b) = 1 > 0 = \beta_{b'}(3) \implies b' = 1 - b$ ($b$ is locked);
  - $\mathrm{imp}_b(\pi) = 1 \implies \beta_{b'}(3) = 2 > 0 = \beta_{b'}(1-b) \implies b' = 3$ ($b$ is unlocked).
- **If $c = 3$:** Symmetrically, **$b' = 1 - b$** ($b$ is locked!), $\{b, b'\} = \{0, 1\}$, $a'$ receives exactly $R + 2w + \beta_{a'}(\cdot)$ at both $1 - a$ and $2$ (both unblocked), so:
  - $\mathrm{imp}_a(\pi) = 0 \implies a' = 1 - a$ ($a$ is locked);
  - $\mathrm{imp}_a(\pi) = 1 \implies a' = 2$ ($a$ is unlocked).

Now check stability of $c \in \{2, 3\}$: since $(d, d') = (2, 3)$, $u_c(j) = R + 100w + \beta_c(j)$ for $j \in \{2, 3\}$.
- **If $(\mathrm{imp}_a, \mathrm{imp}_b) = (1, 0)$:** $\beta_c(3) = 1 > 0 = \beta_c(2)$. If $c = 2$, then $b' = 1 - b \neq 3$ and $a' = 1 - a \neq 3$, so $c$ moves unblocked from $2$ to $3$, contradiction! Hence $c = 3$, so $a$ is unlocked ($a' = 2$) and $b' = 1 - b$.
- **If $(\mathrm{imp}_a, \mathrm{imp}_b) = (0, 1)$:** $\beta_c(2) = 1 > 0 = \beta_c(3)$. If $c = 3$, then $a' = 1 - a \neq 2$ and $b' = 1 - b \neq 2$, so $c$ moves unblocked from $3$ to $2$, contradiction! Hence $c = 2$, so $b$ is unlocked ($b' = 3$) and $a' = 1 - a$.
- **If $(\mathrm{imp}_a, \mathrm{imp}_b) = (1, 1)$:**
  - If $c = 2$, then $a' = 1 - a$ and $b' = 3$ ($b$ is unlocked, $a' = 1 - a$).
  - If $c = 3$, then $b' = 1 - b$ and $a' = 2$ ($a$ is unlocked, $b' = 1 - b$).

In every case where at least one of $a, b$ can improve in $G_0$, **at least one** improving endpoint (say $a$) is unlocked ($a' = 2$) and its partner satisfies $b' = 1 - b$!

### Step 6: $\pi$ is a local optimum of `OneEnemyPartyAffiliation*`
Suppose for contradiction that some vertex $v \in V_0$ can strictly improve its utility in $G_0$ by switching from $\pi(v)$ to $1 - \pi(v)$, i.e., $\mathrm{imp}_v(\pi) = 1$.
- **Case 1 ($v$ has no negative edge in $E_0^-$):** Then $v$ has no incident negative edge in $G'$, so moving $v$ to $1 - \pi(v)$ is unblocked. Its utility from $E_0^+$ changes by at least $2K$ (since $G_0$ is non-indifferent with integer weights), while its edge to $G_f$ has weight at most $81\sigma_L = K/10 < 2K$ (and its $+R$ edges tie). Hence $v$ strictly improves by moving to $1 - \pi(v)$, contradicting stability of $p$.
- **Case 2 ($v$ is incident to a negative edge $e = \{v, u\} \in E_0^-$):** By Step 5 applied to the gadget of $e$ (and renaming so that $v$ is the unlocked endpoint, which is possible since at least one improving endpoint of $e$ is unlocked), we have $v' = 2$ (or $3$, if $v$ plays the role of $b$) and $u' = 1 - \pi(u)$, with $c \in \{2, 3\}$. Since $v$ is incident to no other negative edge in $E_0^-$, $v'$ is the unique negative neighbor of $v$ in $G'$, and $v' \notin \{0, 1\}$, so moving $v$ to $1 - \pi(v)$ is **unblocked**. Moreover, $c \in \{2, 3\}$ contributes $0$ to $v$ in both $0$ and $1$, while $u' = 1 - \pi(u)$ contributes $+2w$ if $v$ sits at $1 - \pi(u)$ and $0$ if $v$ sits at $\pi(u)$ — exactly equal to the scaled original edge $-2w \cdot [p(v) = \pi(u)]$ shifted by the constant $+2w$! Therefore $v$'s utility change from $E_0^+ \cup \{\{v, u'\}\}$ moving from $\pi(v)$ to $1 - \pi(v)$ equals $2K$ times its utility change in $G_0$, which is at least $2K$. Subtracting the at most $81\sigma_L = K/10$ contribution from $G_f$, moving $v$ to $1 - \pi(v)$ strictly increases $v$'s utility by at least $2K - K/10 > 0$, contradicting stability of $p$.

Hence $\pi$ is a stable outcome of $G_0$, completing the $\mathsf{PLS}$-reduction. $\square$

---

## 4. Remarks
- **Companion problem `3-IS` (`\isThree`):** Remains open and is not claimed here.
- **`k-IS` for $k \ge 4$:** Adding $k - 4$ extra supernodes $s_4, \dots, s_{k-1}$ with $-H$ edges to all pairs among $\{s_0, \dots, s_{k-1}\}$ (and no edges to non-supernodes) yields the exact same $\mathsf{PLS}$-completeness proof for every fixed $k \ge 4$. In Claim 4.1, any extra coalition $j \in \{4, \dots, k - 1\}$ is ruled out for $c$ as well: every neighbor of $c$ lies in $\{0, 1, 2, 3\}$ (so $u_c(j) = 0$), and the two vertices $a', b'$ cannot simultaneously occupy all three of $\{2, 3, a\}$; if $2$ or $3$ is unoccupied by $\{a', b'\}$, then $c$ moves there unblocked earning at least $R > 0$, and otherwise $\{a', b'\} = \{2, 3\}$, so $c$ moves unblocked to $a \in \{0, 1\}$ earning at least $1000w > 0$.
- **Exact computation check:** See `verify.py` (pure stdlib, zero-float, zero-division, AST-clean under `.venv/bin/python -B -W error -u`).

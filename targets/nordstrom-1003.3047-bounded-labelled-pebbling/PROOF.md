# Negative Resolution of Nordström's Open Question 2 (Bounded Labelled Pebbling vs. Black-White Pebbling)

**Target:** `nordstrom-1003.3047-bounded-labelled-pebbling`
**Primary Source:** Jakob Nordström, *"On the Relative Strength of Pebbling and Resolution"*, `arXiv:1003.3047v2` (preliminary version *CCC 2010*; journal version *ACM Trans. Comput. Logic* 13(2), Article 16, 2012), §2.1 Definitions 2.2 & 2.4 (p. 8) and §7 Open Question 2 (p. 36); restated verbatim in Jakob Nordström, *"Pebble Games, Proof Complexity, and Time-Space Trade-offs"*, `arXiv:1307.3913v1` (*Logical Methods in Computer Science* 9(3:15), 2013), §5.2 (`LMCSsurvey.tex` L4169–4176).

**Verbatim Open Question (`1003.3047v2` §7, p. 36):**
> **Open Question 2.** *Does it hold that any complete black-white pebbling $\mathcal{P}$ of a single-sink DAG $G$ with bounded vertex indegree can be simulated by a $(\mathrm{O}(\mathrm{space}(\mathcal{P})), \mathrm{O}(1))$-bounded pebbling $\mathcal{L}$?*

**Answer:** **No.**

---

## 1. Main Theorem

**Theorem 1 (Asymptotic Separation of Black-White Pebbling and Bounded Labelled Pebbling).**
*There exists an explicit family $\{G(p)\}_{p \ge 16}$ of single-sink directed acyclic graphs with maximal vertex indegree $3$ such that:*
1. *(Black-white pebbling upper bound)* *For every $p \ge 16$, there exists a complete black-white pebbling $\mathcal{P}_p$ of $G(p)$ with*
   $$\mathrm{space}(\mathcal{P}_p) \le 3p + 1.$$
2. *(Bounded labelled pebbling lower bound)* *For every integer $S \ge 1$ and every integer $p \ge (40(S+1))^4$, every complete $(m, S)$-bounded labelled pebbling $\mathcal{L}$ of $G(p)$ satisfies*
   $$m \ge (\lfloor p^{1/4} \rfloor + 1)\left\lfloor \frac{p}{20(S+1)} \right\rfloor \ge \frac{p^{5/4}}{40(S+1)} = \Omega_S\!\left(\mathrm{space}(\mathcal{P}_p)^{5/4}\right).$$

In particular, no constant white-support bound $S = O(1)$ (indeed, not even any $S = o(p^{1/4})$) suffices to simulate $\mathcal{P}_p$ in $m = O(\mathrm{space}(\mathcal{P}_p))$ subconfigurations, answering Nordström's Open Question 2 in the negative. Notice that the family $\{G(p)\}$ is fixed independently of $S$ and has maximal vertex indegree $3$ (independent of $p$ and $S$), so the refutation holds regardless of whether the $O(1)$ support bound in Open Question 2 is allowed to depend on the fixed indegree bound.

### Proof Overview (Why Modified KS91 Breaks Bounded Labelled Pebbling)
In Kalyanasundaram–Schnitger's $\Lambda(p, q, k)$ family (1991), Nordström (`1003.3047v2` Theorem 5.14) achieves an $(O(p), 3)$-bounded labelled pebbling because each side line $R_i$ receives only a **single** relay vertex from the recursive subgraph $H$, allowing $R_i$'s output to be held across $H$ as a single size-$1$-support subconfiguration $r_i^{\mathrm{end}}\langle r_{i,1}\rangle$. (Even if $k$ relays enter $R_i$ consecutively at the start of $R_i$, one can sweep only the suffix after the relays before $H$ and patch the prefix afterward in $(O(p), 3)$ space; see `verify.py` Suite 6.)

In our construction $G(p)$, each block $N_s$ has $m' = \lfloor p^{3/4} \rfloor$ disjoint side lines $R_1, \dots, R_{m'}$, each consisting of $r = \lfloor p^{3/4} \rfloor$ **interleaved** segments: segment $j$ reads relay $w_j = \mathrm{Out}(H)_j$ from the top of the recursive copy $H$ and then sweeps all $p$ outputs of the bottom spiral mesh $B$.
- A **black-white pebbling** places $r$ shared white pebbles on $w_1, \dots, w_r$, sweeps all $m'$ side lines to retain $m'$ black pebbles on $r_1^{\mathrm{end}}, \dots, r_{m'}^{\mathrm{end}}$, and recurses on $H$. Across $q = \lfloor p^{1/4} \rfloor$ levels this holds $q(r + m') \le 2p$ pebbles, giving total space $\le 3p + 1$.
- Any **$(m, S)$-bounded labelled pebbling** faces a three-way trap at every level $k$:
  1. Holding $\ge \Delta = \lfloor \frac{p}{20(S+1)} \rfloor$ pebbles outside $H$ while $H$ reaches its inductive peak $k\Delta$ immediately hits $(k+1)\Delta$.
  2. Dropping outside-$H$ pebbles below $\Delta$ before $H$'s top mesh is crossed leaves $< \Delta$ subconfigurations to cover $m' r \approx p^{3/2}$ interleaved segments. By our **Column-Support** and **Segment Horizon** lemmas, each subconfiguration covers at most $S + 1$ segments, so some line $R_i$ has an untouched segment $j^*$ whose vertices must be introduced *after* $H$'s peak—forcing all outputs of $B$ and hence an earlier block $N_{s'}$ ($s' < s$) to be recomputed strictly *inside* the active lifetime of $N_s$.
  3. Nesting this forced recomputation across $L = p^3$ chained blocks yields $(k+1)\Delta + 1$ pairwise disjoint blocks simultaneously holding at least one black head, reaching $(k+1)\Delta$.

---

## 2. Preliminaries and Formal Instance Model

We follow `1003.3047v2` Definitions 1.1, 2.1, 2.2, and 2.4 verbatim. Let $G = (V, E)$ be a DAG with unique sink $z$. For $v \in V$, let $\mathrm{pred}_G(v) = \{u \in V : (u, v) \in E\}$ be its immediate predecessors.

- **Black-white pebbling (`1003.3047v2` Def. 1.1; `1307.3913v1` Def. 3.1):** A sequence $\mathcal{P} = \{(B_0, W_0), \dots, (B_\tau, W_\tau)\}$ of disjoint subsets $B_t, W_t \subseteq V$ (at most one pebble per vertex) with $(B_0, W_0) = (\emptyset, \emptyset)$, $(B_\tau, W_\tau) = (\{z\}, \emptyset)$, where each step applies one of: (1) place a black pebble on an empty $v$ if $\mathrm{pred}_G(v) \subseteq B_{t-1} \cup W_{t-1}$; (2) remove a black pebble from any $v \in B_{t-1}$; (3) place a white pebble on any empty $v$; (4) remove a white pebble from $v \in W_{t-1}$ if $\mathrm{pred}_G(v) \subseteq B_{t-1} \cup W_{t-1}$. Its space is $\mathrm{space}(\mathcal{P}) = \max_t |B_t \cup W_t|$.
- **Labelled pebbling (`1003.3047v2` Defs. 2.2 & 2.4):** A pebble subconfiguration is a pair $v\langle W\rangle$ with $v \in V$ and $W \subseteq V$. A complete labelled pebbling is $\mathcal{L} = \{\mathbb{L}_0, \dots, \mathbb{L}_\tau\}$ with $\mathbb{L}_0 = \emptyset$, $\mathbb{L}_\tau = \{z\langle\emptyset\rangle\}$, where each step $t \in \{1, \dots, \tau\}$ is one of:
  - **Introduction:** $\mathbb{L}_t = \mathbb{L}_{t-1} \cup \{v\langle\mathrm{pred}_G(v)\rangle\}$ for some $v \in V$.
  - **Erasure:** $\mathbb{L}_t = \mathbb{L}_{t-1} \setminus \{v\langle V\rangle\}$ for some $v\langle V\rangle \in \mathbb{L}_{t-1}$.
  - **Merger:** $\mathbb{L}_t = \mathbb{L}_{t-1} \cup \{v\langle (V \cup W) \setminus \{w\}\rangle\}$ for $v\langle V\rangle, w\langle W\rangle \in \mathbb{L}_{t-1}$ with $w \in V$.

  $\mathcal{L}$ is **$(m, S)$-bounded** if $|\mathbb{L}_t| \le m$ for all $t$ and $|W| \le S$ for every $v\langle W\rangle \in \mathbb{L}_t$.

### Instance Trace, Ancestor DAG, and Post-$t_a$ Expanded Set
To handle re-derivation of identical subconfigurations cleanly, we associate to $\mathcal{L} = (\mathbb{L}_0, \dots, \mathbb{L}_\tau)$ a trace of **instances**: maintain a bijection $\mathrm{inst}_t$ between $\mathbb{L}_t$ and the set of currently live instances. Whenever step $t$ adds a subconfiguration $c = v\langle W\rangle \notin \mathbb{L}_{t-1}$, create a fresh instance $e$ with $\mathrm{birth}(e) = t$, $\mathrm{head}(e) = v$, $W(e) = W$, and parent set $\emptyset$ (if Introduction) or ordered pair $(e_1, e_2) = (\mathrm{inst}_{t-1}(v\langle V\rangle), \mathrm{inst}_{t-1}(w\langle W'\rangle))$ (if Merger eliminating $w = \mathrm{head}(e_2) \in W(e_1)$); we call $e_1$ the *head-parent* and $e_2$ the *merged child*. (If $c \in \mathbb{L}_{t-1}$ already, step $t$ is a no-op.) Whenever Erasure removes $c \in \mathbb{L}_{t-1}$, the instance $e = \mathrm{inst}_{t-1}(c)$ dies at $\mathrm{death}(e) = t$ (set $\mathrm{death}(e) = \tau + 1$ if never erased).

Every instance $e$ is live on a single contiguous interval $[\mathrm{birth}(e), \mathrm{death}(e))$, and every parent $e'$ of $e$ satisfies $\mathrm{birth}(e') < \mathrm{birth}(e) < \mathrm{death}(e')$. Let $\mathcal{T}(e^*)$ denote the finite acyclic **ancestor DAG** of an instance $e^*$ (all instances reachable from $e^*$ via parent edges, including $e^*$).

For any sub-trace $\mathcal{K} = (\mathcal{K}_0, \dots, \mathcal{K}_\tau)$ (where each $\mathcal{K}_t$ is a subset of the live instances at time $t$) and any vertex set $U \subseteq V$, define:
$$\mathrm{Bl}(\mathcal{K}_t) = \{\mathrm{head}(e) : e \in \mathcal{K}_t\}, \qquad \mathrm{Wh}(\mathcal{K}_t) = \bigcup_{e \in \mathcal{K}_t} W(e), \qquad \beta(\mathcal{K}_t, U) = |\{e \in \mathcal{K}_t : \mathrm{head}(e) \in U\}|.$$
Note that $\beta(\mathcal{K}_t, \cdot)$ is **strictly additive** over pairwise disjoint vertex sets, and for any $e^*$, setting $\mathcal{K}_t = \{e \text{ live at } t : e \in \mathcal{T}(e^*)\}$ yields a valid $(m, S)$-bounded trace with $\mathcal{K}_t \subseteq \mathrm{inst}_t(\mathbb{L}_t)$ at every step $t$.

For any instance $e$, define its **merger-expanded vertex set** $X(e) \subseteq V$ recursively on $\mathcal{T}(e)$:
- $X(e) = \{\mathrm{head}(e)\}$ if $e$ is an Introduction;
- $X(e) = X(e_1) \cup X(e_2)$ if $e = \mathrm{merge}(e_1, e_2)$.

More generally, fix any time $t_a \in \{0, \dots, \tau\}$ and any ancestor-closed sub-trace $\mathcal{K}$ (meaning $\mathcal{K}_t = \mathrm{inst}_t(\mathbb{L}_t) \cap \mathcal{T}(e_{\mathrm{root}})$). For every $e \in \mathcal{T}(e_{\mathrm{root}})$, define the **post-$t_a$ expanded set** $Y_{> t_a}(e) \subseteq X(e)$ recursively:
- If $\mathrm{birth}(e) \le t_a$: $Y_{> t_a}(e) = \emptyset$.
- If $\mathrm{birth}(e) > t_a$ and $e$ is an Introduction: $Y_{> t_a}(e) = \{\mathrm{head}(e)\}$.
- If $\mathrm{birth}(e) > t_a$ and $e = \mathrm{merge}(e_1, e_2)$: $Y_{> t_a}(e) = Y_{> t_a}(e_1) \cup Y_{> t_a}(e_2)$.

(When $t_a = 0$, $\mathcal{K}_0 = \emptyset$ so $Y_{> 0}(e) = X(e)$.) Note that if an instance $e \in \mathcal{T}(e_{\mathrm{root}})$ is used as a parent of some $e'$ with $\mathrm{birth}(e') > t_a$ while $\mathrm{birth}(e) \le t_a$, then since $e$ is alive on $[\mathrm{birth}(e), \mathrm{death}(e))$ containing both $\mathrm{birth}(e) \le t_a$ and $\mathrm{birth}(e') - 1 \ge t_a$, we necessarily have **$e \in \mathcal{K}_{t_a}$**. Call the sub-DAG $\mathcal{T}_{> t_a}(e_{\mathrm{root}})$ obtained by stopping recursion whenever $\mathrm{birth}(e) \le t_a$ the **truncated derivation DAG**; whenever $t_a < \mathrm{birth}(e_{\mathrm{root}})$ (or $e_{\mathrm{root}} \in \mathcal{K}_{t_a}$), every leaf of $\mathcal{T}_{> t_a}(e_{\mathrm{root}})$ is either an element of $\mathcal{K}_{t_a}$ or an Introduction executed strictly after $t_a$.

**Lemma 1 (Fundamental Properties of $X(e)$ and $Y_{> t_a}(e)$).**
*For every instance $e$ in any valid labelled pebbling trace $\mathcal{K}$:*
1. *(Support reachability)* *For every $w \in W(e)$, there is a directed edge $w \to x$ for some $x \in X(e)$, and for every $u \in X(e)$, there is a directed path in $G$ from $u$ to $\mathrm{head}(e)$ whose vertices all lie in $X(e)$. In particular, $\mathrm{head}(e) \in X(e)$, $\mathrm{head}(e) \notin W(e)$, and every $w \in W(e)$ has a non-empty directed path in $G$ to $\mathrm{head}(e)$.*
2. *(Boundary of $X$)* *$\mathrm{pred}_G(X(e)) \setminus X(e) \subseteq W(e)$.*
3. *(Truncated boundary and path invariants for $Y := Y_{> t_a}$)* *Whenever $t_a < \mathrm{birth}(e_{\mathrm{root}})$ (or $e_{\mathrm{root}} \in \mathcal{K}_{t_a}$), for every $e \in \mathcal{T}_{> t_a}(e_{\mathrm{root}})$:*
   - *(3a)* *$\mathrm{pred}_G(Y(e)) \setminus Y(e) \subseteq W(e) \cup \mathrm{Bl}(\mathcal{K}_{t_a})$.*
   - *(3b)* *For every $w \in W(e) \setminus \mathrm{Wh}(\mathcal{K}_{t_a})$, there exists an edge $w \to x$ with $x \in Y(e)$.*
   - *(3c)* *For every $u \in Y(e)$, there is a directed path in $G$ from $u$ whose vertices all lie in $Y(e)$ ending either at $\mathrm{head}(e)$ or at some vertex $w' \in \mathrm{Wh}(\mathcal{K}_{t_a})$.*

*Proof.*
(1)–(2) follow immediately by induction on $\mathcal{T}(e)$:
- For an Introduction $v\langle\mathrm{pred}_G(v)\rangle$, $X(e) = \{v\}$ and $W(e) = \mathrm{pred}_G(v)$; all claims are trivial (since $G$ is a DAG, $v \notin \mathrm{pred}_G(v)$).
- For a Merger $e = \mathrm{merge}(e_1, e_2)$ eliminating $w = \mathrm{head}(e_2) \in W(e_1)$, we have $X(e) = X(e_1) \cup X(e_2)$ and $W(e) = (W(e_1) \cup W(e_2)) \setminus \{w\}$. Every $z \in W(e)$ lies in $W(e_1)$ or $W(e_2)$, hence has an edge into $X(e_1)$ or $X(e_2)$ by IH. For $u \in X(e_1)$, the path to $\mathrm{head}(e_1) = \mathrm{head}(e)$ lies in $X(e_1)$. For $u \in X(e_2)$, the path to $w = \mathrm{head}(e_2)$ lies in $X(e_2)$; since $w \in W(e_1)$, $w$ has an edge to some $x \in X(e_1)$, which has a path inside $X(e_1)$ to $\mathrm{head}(e)$. Since $G$ is acyclic, no $z \in W(e)$ can equal $\mathrm{head}(e)$ (that would yield a non-empty directed cycle). For (2), any $z \in \mathrm{pred}_G(X(e)) \setminus X(e)$ satisfies $z \notin X(e_1)$, $z \notin X(e_2)$, and $z \in \mathrm{pred}_G(X(e_1)) \cup \mathrm{pred}_G(X(e_2))$, so $z \in W(e_1) \cup W(e_2)$ by IH; since $w = \mathrm{head}(e_2) \in X(e_2)$ and $z \notin X(e_2)$, $z \neq w$, so $z \in W(e)$.

(3a)–(3c) follow by induction on $\mathcal{T}_{> t_a}(e_{\mathrm{root}})$:
- Leaf $e \in \mathcal{K}_{t_a}$: $Y(e) = \emptyset$ and $W(e) \subseteq \mathrm{Wh}(\mathcal{K}_{t_a})$, so (3a)–(3c) hold vacuously.
- Leaf Introduction $v\langle\mathrm{pred}_G(v)\rangle$ with $\mathrm{birth}(e) > t_a$: $Y(e) = \{v\}$ and $W(e) = \mathrm{pred}_G(v)$, so (3a)–(3c) hold trivially.
- Merger $e = \mathrm{merge}(e_1, e_2)$ with $\mathrm{birth}(e) > t_a$ eliminating $w = \mathrm{head}(e_2) \in W(e_1)$:
  - For (3a): let $z \in \mathrm{pred}_G(Y(e)) \setminus Y(e)$. By IH, $z \in W(e_1) \cup W(e_2) \cup \mathrm{Bl}(\mathcal{K}_{t_a})$. Since $W(e) = (W(e_1) \cup W(e_2)) \setminus \{w\}$, the only way $z \notin W(e) \cup \mathrm{Bl}(\mathcal{K}_{t_a})$ is if $z = w$ and $w \notin Y(e_2)$. Follow the head-parent chain down from $e_2$ inside $\mathcal{T}_{> t_a}(e_{\mathrm{root}})$ (every node along this chain has head $w$). If it reaches an Introduction leaf born after $t_a$, then $w \in Y(e_2)$, contradiction; hence it must reach a leaf in $\mathcal{K}_{t_a}$, giving $w \in \mathrm{Bl}(\mathcal{K}_{t_a})$.
  - For (3b): any $z \in W(e) \setminus \mathrm{Wh}(\mathcal{K}_{t_a})$ lies in $W(e_1) \setminus \mathrm{Wh}(\mathcal{K}_{t_a})$ or $W(e_2) \setminus \mathrm{Wh}(\mathcal{K}_{t_a})$, so by IH it has an edge into $Y(e_1) \cup Y(e_2) = Y(e)$.
  - For (3c): if $u \in Y(e_1)$, apply IH on $e_1$. If $u \in Y(e_2)$, apply IH on $e_2$ to obtain a path in $Y(e_2)$ from $u$ to either $\mathrm{Wh}(\mathcal{K}_{t_a})$ (done) or $w = \mathrm{head}(e_2)$. If $w \in \mathrm{Wh}(\mathcal{K}_{t_a})$, done. Otherwise $w \in W(e_1) \setminus \mathrm{Wh}(\mathcal{K}_{t_a})$, so by (3b) on $e_1$ there is an edge $w \to x$ with $x \in Y(e_1)$, and by (3c) on $e_1$ there is a path in $Y(e_1)$ from $x$ to $\mathrm{head}(e)$ or $\mathrm{Wh}(\mathcal{K}_{t_a})$; concatenating yields the desired path in $Y(e)$. $\square$

*(Remark: Note that $X(e)$ and $W(e)$ need not be disjoint in general DAGs with diamond subgraphs; none of the arguments below assume $X(e) \cap W(e) = \emptyset$.)*

A vertex subset $U \subseteq V(G)$ is **convex** if every directed path in $G$ whose start and end lie in $U$ lies entirely in $U$.

**Lemma 2 (Convex Locality).**
*Let $U \subseteq V(G)$ be convex, and let $\mathcal{K}_t = \mathcal{L}_t \cap \mathcal{T}(e_{\mathrm{root}})$ for a valid $(m, S)$-bounded trace $\mathcal{L}$ with $\mathrm{head}(e_{\mathrm{root}}) \in U$. For every $e \in \mathcal{T}(e_{\mathrm{root}})$:*
*if $(X(e) \cup W(e)) \cap U \neq \emptyset$, then $\mathrm{head}(e) \in U$. In particular, for every $t$:*
1. *$|\mathrm{Wh}(\mathcal{K}_t) \cap U| \le S\,\beta(\mathcal{K}_t, U)$ and $|(\mathrm{Bl}(\mathcal{K}_t) \cup \mathrm{Wh}(\mathcal{K}_t)) \cap U| \le (S + 1)\,\beta(\mathcal{K}_t, U)$;*
2. *if $\beta(\mathcal{K}_t, U) = 0$ and $t < \mathrm{birth}(e_{\mathrm{root}})$ (or $e_{\mathrm{root}} \in \mathcal{K}_t$), then $(X(e) \cup W(e)) \cap U = \emptyset$ for all $e \in \mathcal{K}_t$, and consequently $Y_{> t}(e') \cap U = X(e') \cap U$ for all $e' \in \mathcal{T}(e_{\mathrm{root}})$.*

*Proof.* By Lemma 1(1), every $u \in X(e) \cup W(e)$ has a directed path to $\mathrm{head}(e)$, and since $e \in \mathcal{T}(e_{\mathrm{root}})$, $\mathrm{head}(e)$ has a directed path to $\mathrm{head}(e_{\mathrm{root}}) \in U$. If $u \in U$, convexity forces $\mathrm{head}(e) \in U$. Claim (1) follows immediately since each $e \in \mathcal{K}_t$ with $\mathrm{head}(e) \in U$ contributes at most $1$ vertex to $\mathrm{Bl}$ and at most $S$ to $\mathrm{Wh}$. For Claim (2), $\beta(\mathcal{K}_t, U) = 0$ implies no $e \in \mathcal{K}_t$ has $\mathrm{head}(e) \in U$, so $(X(e) \cup W(e)) \cap U = \emptyset$ for all $e \in \mathcal{K}_t$. Now consider any $e' \in \mathcal{T}(e_{\mathrm{root}})$:
- If $\mathrm{birth}(e') > t$ or $e' \in \mathcal{K}_t$, then every leaf of $\mathcal{T}_{> t}(e')$ with birth $\le t$ lies in $\mathcal{K}_t$, so $X(e') = Y_{> t}(e') \cup \bigcup_{e \in \mathrm{leaves}(\mathcal{T}_{> t}(e')) \cap \mathcal{K}_t} X(e)$, and intersecting with $U$ gives $X(e') \cap U = Y_{> t}(e') \cap U$.
- If $\mathrm{birth}(e') \le t$ and $e' \notin \mathcal{K}_t$, then $Y_{> t}(e') = \emptyset$ and (since $t < \mathrm{birth}(e_{\mathrm{root}})$) any parent-to-child path in $\mathcal{T}(e_{\mathrm{root}})$ from $e'$ up to $e_{\mathrm{root}}$ crosses a first instance with birth $> t$, whose parent on the path is an instance $e_{\mathrm{mid}} \in \mathcal{K}_t$; hence $X(e') \cap U \subseteq X(e_{\mathrm{mid}}) \cap U = \emptyset = Y_{> t}(e') \cap U$. $\square$

---

## 3. Construction of the DAG Family $G(p)$ and Its Black-White Pebbling

Fix an integer $p \ge 16$ and set:
$$q = \lfloor p^{1/4} \rfloor, \qquad m' = r = \lfloor p^{3/4} \rfloor, \qquad L = p^3, \qquad H_{\mathrm{mesh}} = 2p^2.$$
Note that $2 \le q \le p^{1/4}$, $8 \le m' = r \le p^{3/4}$, and $q(r + m') = 2qr \le 2p$.

### 3.1 Spiral Meshes
An **$(H \times p)$ spiral mesh** $M$ has vertices $\{M[i, c] : 0 \le i \le H - 1,\; 1 \le c \le p\}$ and edges:
- horizontal: $M[i, c-1] \to M[i, c]$ for $0 \le i \le H - 1$ and $2 \le c \le p$;
- wrap-around: $M[i-1, p] \to M[i, 1]$ for $1 \le i \le H - 1$;
- vertical: $M[i-1, c] \to M[i, c]$ for $1 \le i \le H - 1$ and $1 \le c \le p$.

Its bottom row is $M[0] = (M[0, 1], \dots, M[0, p])$ and its top row is $M[H-1] = (M[H-1, 1], \dots, M[H-1, p])$. Notice that the horizontal and wrap-around edges form a Hamiltonian directed path $M[0, 1] \to M[0, 2] \to \dots \to M[H-1, p]$, every non-bottom vertex has indegree $2$, and $M[H-1, p]$ is the unique sink of $M$.

### 3.2 Recursive DAGs $G_k(p)$ ($0 \le k \le q$)
Each $G_k = G_k(p)$ is a DAG with designated $p$-tuples $\mathrm{In}(G_k) = (\mathrm{In}(G_k)_1, \dots, \mathrm{In}(G_k)_p)$ and $\mathrm{Out}(G_k) = (\mathrm{Out}(G_k)_1, \dots, \mathrm{Out}(G_k)_p)$ (which are the bottom row of its bottom spiral mesh and top row of its top spiral mesh $M_{\mathrm{top}}(G_k)$, respectively), and unique sink $\mathrm{Out}(G_k)_p$.

- **Base case $k = 0$:** $G_0$ is a single $(H_{\mathrm{mesh}} \times p)$ spiral mesh $M_0$, with $\mathrm{In}(G_0) = M_0[0]$ and $\mathrm{Out}(G_0) = M_0[H_{\mathrm{mesh}} - 1] = M_{\mathrm{top}}(G_0)[H_{\mathrm{mesh}} - 1]$.
- **Inductive step $k \ge 1$:** $G_k$ consists of $L = p^3$ vertex-disjoint copies of a block $N_1, N_2, \dots, N_L$ chained in series. Each block $N_s$ ($1 \le s \le L$) consists of four vertex-disjoint components:
  1. A bottom $(H_{\mathrm{mesh}} \times p)$ spiral mesh $B^{(s)}$, with outputs $b_c^{(s)} := B^{(s)}[H_{\mathrm{mesh}}-1, c]$ ($1 \le c \le p$).
  2. A recursive copy $H^{(s)} \cong G_{k-1}$, with top spiral mesh $M_H^{(s)} := M_{\mathrm{top}}(H^{(s)})$ and outputs $l_c^{(s)} := \mathrm{Out}(H^{(s)})_c$ ($1 \le c \le p$). Define the **$r$ relays** $w_j^{(s)} := l_j^{(s)}$ for $1 \le j \le r$.
  3. **$m'$ vertex-disjoint interleaved side lines** $R_1^{(s)}, \dots, R_{m'}^{(s)}$. Each line $R_i^{(s)}$ consists of $r$ segments $R_{i,1}^{(s)}, \dots, R_{i,r}^{(s)}$ in series, where segment $R_{i,j}^{(s)}$ has $p + 1$ vertices $u_{i,j,0}^{(s)}, u_{i,j,1}^{(s)}, \dots, u_{i,j,p}^{(s)}$ with edges:
     - $w_j^{(s)} \to u_{i,j,0}^{(s)}$ (for all $1 \le j \le r$), and $u_{i,j-1,p}^{(s)} \to u_{i,j,0}^{(s)}$ (for $2 \le j \le r$);
     - $u_{i,j,c-1}^{(s)} \to u_{i,j,c}^{(s)}$ and $b_c^{(s)} \to u_{i,j,c}^{(s)}$ (for all $1 \le j \le r$ and $1 \le c \le p$).

     Denote the output of line $R_i^{(s)}$ by $r_i^{\mathrm{end},(s)} := u_{i,r,p}^{(s)}$.
  4. A top $(H_{\mathrm{mesh}} \times p)$ spiral mesh $A^{(s)}$. Partition $\{1, \dots, p\}$ left-to-right into $m'$ contiguous column intervals $C_1, \dots, C_{m'}$ of sizes $\lfloor p/m' \rfloor$ or $\lceil p/m' \rceil$, and let $\phi(c) \in \{1, \dots, m'\}$ be the unique index with $c \in C_{\phi(c)}$. Add edges:
     - $b_c^{(s)} \to \mathrm{In}(H^{(s)})_c$ for all $1 \le c \le p$;
     - $l_c^{(s)} \to A^{(s)}[0, c]$ and $r_{\phi(c)}^{\mathrm{end},(s)} \to A^{(s)}[0, c]$ for all $1 \le c \le p$.

  Chain the $L$ blocks via $A^{(s-1)}[H_{\mathrm{mesh}} - 1, c] \to B^{(s)}[0, c]$ for all $2 \le s \le L$ and $1 \le c \le p$. Set $\mathrm{In}(G_k) = B^{(1)}[0]$, $M_{\mathrm{top}}(G_k) = A^{(L)}$, and $\mathrm{Out}(G_k) = A^{(L)}[H_{\mathrm{mesh}} - 1]$.

Finally, define **$G(p) := G_q(p)$** with unique sink $z := \mathrm{Out}(G_q)_p$.

**Proposition 1 (Basic Structural Properties of $G(p)$).**
1. *Each $G_k(p)$ is a finite DAG with unique sink $\mathrm{Out}(G_k)_p$ and maximal vertex indegree $3$.*
2. *There exist $p$ pairwise vertex-disjoint directed column paths $\pi_1, \dots, \pi_p$ in $G_k(p)$ such that $\pi_c$ runs from $\mathrm{In}(G_k)_c$ to $\mathrm{Out}(G_k)_c$ passing exclusively through column $c$ of every spiral mesh $B^{(s)}, H^{(s)}, A^{(s)}$ ($1 \le s \le L$).*
3. *Every $G_k$, every block $N_s$, every component $B^{(s)}, H^{(s)}, R_i^{(s)}, A^{(s)}$, and every spiral mesh in $G(p)$ is a convex induced sub-DAG of $G(p)$.*

*Proof.*
(1) Acyclicity and unique sink follow immediately by induction on $k$: the component graph of $N_s$ is acyclic ($B^{(s)} \to H^{(s)}, R^{(s)} \to A^{(s)}$ and $H^{(s)} \to R^{(s)}$), blocks are ordered $N_1 \to \dots \to N_L$, and every vertex except $A^{(L)}[H_{\mathrm{mesh}}-1, p]$ has at least one outgoing edge. Maximal indegree: internal spiral-mesh vertices have indegree $2$; $B^{(s)}[0, c]$ has indegree $\le 2$ (horizontal predecessor + $A^{(s-1)}$ or outer $B$); $u_{i,j,0}$ has indegree $\le 2$ ($u_{i,j-1,p}$ and $w_j$); $u_{i,j,c}$ ($c \ge 1$) has indegree $2$ ($u_{i,j,c-1}$ and $b_c$); $A^{(s)}[0, c]$ has indegree $\le 3$ ($A^{(s)}[0, c-1]$, $l_c$, and $r_{\phi(c)}^{\mathrm{end}}$).
(2) Immediate by induction on $k$: in $G_0 = M_0$, column $c$ is the vertical path $M_0[0, c] \to \dots \to M_0[H_{\mathrm{mesh}}-1, c]$; for $k \ge 1$, concatenate column $c$ of $B^{(s)}$, the inductive path $\pi_c$ in $H^{(s)}$, and column $c$ of $A^{(s)}$ for $s = 1, \dots, L$.
(3) In the chain $N_1 \to \dots \to N_L$, all inter-block edges go strictly forward, so every $N_s$ is convex in $G_k$. Inside $N_s$, edges between $\{B^{(s)}, H^{(s)}, R_1^{(s)}, \dots, R_{m'}^{(s)}, A^{(s)}\}$ only go $B \to H$, $B \to R_i$, $H \to R_i$, $H \to A$, $R_i \to A$; none of these components has a directed path leaving and re-entering it, so each is convex in $N_s$. Transitivity of convexity yields (3). $\square$

### 3.3 Black-White Pebbling Upper Bound

**Proposition 2 (Black-White Pebbling Space Upper Bound).**
*For every $p \ge 16$, there exists a complete black-white pebbling $\mathcal{P}_p$ of $G(p)$ with $\mathrm{space}(\mathcal{P}_p) \le 3p + 1$.*

*Proof.* We prove by induction on $k \in \{0, \dots, q\}$ that for any $G_k$ embedded in $G(p)$—starting from a configuration holding $p$ black pebbles on the $p$ external inputs $x_1, \dots, x_p$ feeding $\mathrm{In}(G_k)$ (or empty when $G_k$ is at the root with no external inputs), optional pre-existing white pebbles on a subset $W_{\mathrm{out}} \subseteq \mathrm{Out}(G_k)$, and $P_{\mathrm{ext}}$ arbitrary pebbles strictly outside $V(G_k) \cup \{x_1, \dots, x_p\}$—there is a valid BW-pebbling sequence that leaves $P_{\mathrm{ext}}$ untouched, removes all pebbles from $\{x_1, \dots, x_p\}$, removes any white pebbles in $W_{\mathrm{out}}$, ends with $p$ black pebbles on $\mathrm{Out}(G_k)$ (and no other pebbles in $V(G_k)$), and uses at most
$$P_{\mathrm{ext}} + |W_{\mathrm{out}}| + p + 1 + k(r + m')$$
total pebbles at every step (counting $W_{\mathrm{out}}$ at most once).

- **Helper (Spiral Mesh Sweep):** Given $p$ black pebbles on $x_1, \dots, x_p$ feeding row $0$ of an $(H \times p)$ spiral mesh $M$ (or empty if no $x_c$), and optional white pebbles $W_{\mathrm{out}} \subseteq M[H-1]$:
  - Row $0$: for $c = 1, \dots, p$, place black on $M[0, c]$ (using $M[0, c-1]$ if $c \ge 2$ and $x_c$ if present) and immediately remove black from $x_c$ (if present). Peak on $M \cup \{x_1..x_p\}$: $p + 1$ (plus $|W_{\mathrm{out}}|$).
  - Rows $i = 1, \dots, H - 2$: for $c = 1$, place black on $M[i, 1]$ (using $M[i-1, 1]$ and $M[i-1, p]$) and remove black from $M[i-1, 1]$; for $c = 2, \dots, p$, place black on $M[i, c]$ (using $M[i, c-1]$ and $M[i-1, c]$) and remove black from $M[i-1, c]$. Peak: $p + 1 + |W_{\mathrm{out}}|$.
  - Top row $i = H - 1$: for $c = 1, \dots, p$, all predecessors of $M[H-1, c]$ are currently pebbled black. If $M[H-1, c] \in W_{\mathrm{out}}$, first **remove** its white pebble (reducing the total pebble count by $1$) and then **place** a black pebble on $M[H-1, c]$ (restoring the count); otherwise place a black pebble on $M[H-1, c]$ directly. Immediately thereafter remove the black pebble from $M[H-2, c]$ (note that $M[H-2, p]$ is used at $c = 1$ and remains pebbled until it is removed right after $c = p$). At every step of row $H - 1$, the number of pebbles on $M[H-2] \cup M[H-1]$ is at most $p + 1$ plus the remaining pebbles in $W_{\mathrm{out}}$ (each white pebble in $W_{\mathrm{out}}$ is removed right before its vertex becomes black, so the count never exceeds $p + 1 + |W_{\mathrm{out}}|$).
  This proves the **base case $k = 0$** immediately.

- **Inductive step $k \ge 1$:** Process blocks $s = 1, 2, \dots, L$ sequentially. At the start of block $s$, we hold $p$ black pebbles on the inputs feeding $B^{(s)}[0]$ (empty only for $s = 1$ at the root) plus $P_{\mathrm{ext}}$ external pebbles and $W_{\mathrm{out}}$ (which sits on $A^{(L)}[H_{\mathrm{mesh}}-1]$, disjoint from $B^{(s)}, H^{(s)}, R^{(s)}$ and from $A^{(s)}$ for $s < L$).
  1. **Sweep $B^{(s)}$:** Using the Spiral Mesh Sweep (no $W_{\mathrm{out}}$ on $B^{(s)}$), obtain $p$ black pebbles on $b_1^{(s)}, \dots, b_p^{(s)}$ (peak inside $G_k$: $p + 1 + |W_{\mathrm{out}}|$).
  2. **Sweep $R_1^{(s)}, \dots, R_{m'}^{(s)}$ using $r$ shared white pebbles:** Place $r$ white pebbles on $w_1^{(s)}, \dots, w_r^{(s)} \in \mathrm{Out}(H^{(s)})$. For $i = 1, \dots, m'$ in order:
     - Place black on $u_{i,1,0}$ (predecessor $w_1$ has a white pebble).
     - For $c = 1, \dots, p$: place black on $u_{i,1,c}$ (predecessors $u_{i,1,c-1}$ and $b_c$ are pebbled), remove black from $u_{i,1,c-1}$.
     - For $j = 2, \dots, r$: place black on $u_{i,j,0}$ (predecessors $u_{i,j-1,p}$ and $w_j$ are pebbled), remove black from $u_{i,j-1,p}$; then for $c = 1, \dots, p$, place black on $u_{i,j,c}$ and remove black from $u_{i,j,c-1}$.
     - Keep the black pebble on $r_i^{\mathrm{end}} = u_{i,r,p}$.

     During step $i$, $N_s$ holds $p$ black pebbles on $B^{(s)}$, $r$ white pebbles on $W^{(s)}$, $i - 1$ saved black pebbles on $r_1^{\mathrm{end}}, \dots, r_{i-1}^{\mathrm{end}}$, and at most $2$ active pebbles on $R_i^{(s)}$, for a peak inside $N_s$ of $p + r + m' + 1$ (plus $|W_{\mathrm{out}}|$).
  3. **Recurse on $H^{(s)} \cong G_{k-1}$:** We currently hold $p$ black pebbles on $b_1^{(s)}, \dots, b_p^{(s)}$ (feeding $\mathrm{In}(H^{(s)})$), $r$ white pebbles on $W_{\mathrm{out}}' := \{w_1^{(s)}, \dots, w_r^{(s)}\} \subseteq \mathrm{Out}(H^{(s)})$, and $m'$ extra black pebbles on $\{r_1^{\mathrm{end}}, \dots, r_{m'}^{\mathrm{end}}\}$ outside $V(H^{(s)})$. Applying the induction hypothesis to $H^{(s)}$ with external pebble count $P_{\mathrm{ext}}' = P_{\mathrm{ext}} + |W_{\mathrm{out}}| + m'$ and output white set $W_{\mathrm{out}}'$ (size $r$) produces $p$ black pebbles on $l_1^{(s)}, \dots, l_p^{(s)}$ with all $r$ white pebbles removed and peak total space at most:
     $$P_{\mathrm{ext}}' + r + p + 1 + (k - 1)(r + m') = P_{\mathrm{ext}} + |W_{\mathrm{out}}| + p + 1 + k(r + m').$$
  4. **Sweep $A^{(s)}$:** We now hold $p$ black pebbles on $l_1^{(s)}, \dots, l_p^{(s)}$ and $m'$ black pebbles on $r_1^{\mathrm{end}}, \dots, r_{m'}^{\mathrm{end}}$. Sweep row $0$ of $A^{(s)}$ left-to-right ($c = 1, \dots, p$): place black on $A^{(s)}[0, c]$ (predecessors $A^{(s)}[0, c-1]$, $l_c^{(s)}$, $r_{\phi(c)}^{\mathrm{end}}$ are all black-pebbled), immediately remove black from $l_c^{(s)}$, and when $c = \max C_i$, immediately remove black from $r_i^{\mathrm{end}}$. Peak on $N_s$ during row $0$: $p + m' + 1$ (plus $|W_{\mathrm{out}}|$ if $s = L$). Then sweep rows $1, \dots, H_{\mathrm{mesh}} - 1$ of $A^{(s)}$ via the Spiral Mesh Sweep (discharging $W_{\mathrm{out}}$ on row $H_{\mathrm{mesh}} - 1$ if $s = L$), leaving $p$ black pebbles on $A^{(s)}[H_{\mathrm{mesh}} - 1]$ at peak $\le p + 1 + |W_{\mathrm{out}}|$.

Applying this for $k = q$ with $P_{\mathrm{ext}} = 0$ and $W_{\mathrm{out}} = \emptyset$, and finally removing the $p - 1$ black pebbles on $\mathrm{Out}(G_q)_1, \dots, \mathrm{Out}(G_q)_{p-1}$ to leave $(\{z\}, \emptyset)$, gives a complete black-white pebbling $\mathcal{P}_p$ of $G(p)$ with:
$$\mathrm{space}(\mathcal{P}_p) \le p + 1 + q(r + m') = p + 1 + 2\lfloor p^{1/4} \rfloor \lfloor p^{3/4} \rfloor \le 3p + 1. \quad \square$$

---

## 4. Structural Lemmas for $(m, S)$-Bounded Labelled Pebblings

Fix any constant $S \ge 1$ and $p \ge (40(S+1))^4$, and set
$$\Delta := \left\lfloor \frac{p}{20(S+1)} \right\rfloor.$$
Throughout §§4–5, let $\mathcal{L} = (\mathcal{L}_0, \dots, \mathcal{L}_\tau)$ denote any valid $(m, S)$-bounded labelled pebbling instance trace on $G(p)$ (not necessarily complete; every ancestor-closed sub-trace $\mathcal{K}_t = \mathcal{L}_t \cap \mathcal{T}(e_{\mathrm{root}})$ is itself such a trace). For $p \ge (40(S+1))^4$, note that $p^{1/4} \ge 40(S+1) \ge 80$, $q = \lfloor p^{1/4} \rfloor \ge 40(S+1)$, $m' = r = \lfloor p^{3/4} \rfloor \ge \frac{1}{2} p^{3/4}$, and $\Delta \ge \frac{p}{20(S+1)} - 1 \ge \frac{p}{40(S+1)} \ge 1$.

### 4.1 Spiral-Mesh Structural Lemmas

Let $M$ be any $(H_{\mathrm{mesh}} \times p)$ spiral mesh appearing as a convex induced sub-DAG of $G(p)$.

**Lemma 3 (Column-Support Bound).**
*Let $e$ be any instance with $|W(e)| \le S$ such that $X(e) \cap M[0] = \emptyset$. Then $X(e) \cap V(M)$ intersects at most $|W(e)| \le S$ distinct columns of $M$. Moreover, for any subset $J \subseteq \{1, \dots, p\}$ of columns,*
$$|(X(e) \cup W(e)) \cap \{M[H_{\mathrm{mesh}} - 1, c] : c \in J\}| \le |W(e)| \le S.$$

*Proof.* For each column $c \in \{1, \dots, p\}$ such that $(X(e) \cup W(e))$ contains a vertex in column $c$ of $M$:
- If $W(e)$ contains at least one vertex $u$ in column $c$ of $M$ (in particular, if $M[H_{\mathrm{mesh}} - 1, c] \in W(e)$), map $c \mapsto u \in W(e)$.
- Otherwise, $X(e)$ contains at least one vertex in column $c$ of $M$; let $i_c = \min \{i \in \{1, \dots, H_{\mathrm{mesh}} - 1\} : M[i, c] \in X(e)\}$ (well-defined with $i_c \ge 1$ because $X(e) \cap M[0] = \emptyset$). Its vertical predecessor $M[i_c - 1, c]$ lies in $\mathrm{pred}_G(X(e)) \setminus X(e) \subseteq W(e)$ (by Lemma 1(2)) and sits in column $c$; map $c \mapsto M[i_c - 1, c] \in W(e)$.

Since distinct columns $c$ map to vertices in distinct columns of $M$, the map is injective into $W(e)$, proving both bounds. $\square$

**Lemma 4 (Spiral-Mesh Barrier Lemma).**
*Let $A \subseteq V(M)$ satisfy $|(\mathrm{pred}_G(A) \setminus A) \cap V(M)| \le S$. Suppose $A$ contains at least one vertex in every row $r \in [r_1, r_2]$ of $M$, where $r_2 - r_1 \ge 2S + 2$. Then $A$ contains a **full row** $M[r^*]$ for some $r^* \in [r_1, r_2]$.*

*Proof.* Suppose for contradiction that no row $r \in [r_1, r_2]$ is full in $A$. For each integer $r \in [r_1, r_2 - 1]$, both row $r$ and row $r + 1$ are non-empty and non-full in $A$:
- If $M[r, p] \in A$, since row $r$ is not full, let $c \in \{2, \dots, p\}$ be largest with $M[r, c - 1] \notin A$ and $M[r, c] \in A$; then $M[r, c - 1] \in (\mathrm{pred}_G(A) \setminus A) \cap V(M)$.
- If $M[r, p] \notin A$ and $M[r + 1, 1] \in A$, then via the wrap-around edge $M[r, p] \to M[r + 1, 1]$, we have $M[r, p] \in (\mathrm{pred}_G(A) \setminus A) \cap V(M)$.
- If $M[r, p] \notin A$ and $M[r + 1, 1] \notin A$, since row $r + 1$ is non-empty in $A$, let $c \in \{2, \dots, p\}$ be smallest with $M[r + 1, c] \in A$; then $M[r + 1, c - 1] \in (\mathrm{pred}_G(A) \setminus A) \cap V(M)$.

In every case, the row pair $\{r, r + 1\}$ contains at least one vertex of $(\mathrm{pred}_G(A) \setminus A) \cap V(M)$. Since $r_2 - r_1 \ge 2S + 2$, the $\lfloor (r_2 - r_1 + 1)/2 \rfloor \ge S + 1$ disjoint row pairs $\{r_1, r_1 + 1\}, \{r_1 + 2, r_1 + 3\}, \dots$ yield at least $S + 1$ distinct vertices in $(\mathrm{pred}_G(A) \setminus A) \cap V(M)$, a contradiction. $\square$

**Corollary 1 (Row-Depth Bound).**
*If $A \subseteq V(M)$ satisfies $A \cap M[0] = \emptyset$ and $|(\mathrm{pred}_G(A) \setminus A) \cap V(M)| \le S < p$, and $A$ contains a directed path in $M$ from row $r_1$ to row $r_2$, then $r_2 - r_1 \le 2S + 1$.*

*Proof.* By the column-counting argument of Lemma 3 applied directly to $A$, $A$ intersects at most $S < p$ distinct columns of $M$, so no row of $M$ is full in $A$. Since $A$ contains a directed path from row $r_1$ to row $r_2$, $A$ touches every row in $[r_1, r_2]$. By Lemma 4, $r_2 - r_1 \le 2S + 1$. $\square$

**Lemma 5 (Connected Crossing Isolation Lemma).**
*Let $\mathcal{K}_t = \mathcal{L}_t \cap \mathcal{T}(e_{\mathrm{root}})$ for a valid $(m, S)$-bounded trace $\mathcal{L}$, let $t_a < \mathrm{birth}(e_{\mathrm{root}})$, and let $M$ be a convex $(H_{\mathrm{mesh}} \times p)$ spiral mesh in $G(p)$ that is **clean at $t_a$**, meaning*
$$V(M) \cap \bigl(\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a})\bigr) = \emptyset.$$
*Suppose $e \in \mathcal{T}_{> t_a}(e_{\mathrm{root}})$ is such that $Y := Y_{> t_a}(e)$ contains a directed path in $M$ from $M[0]$ to $M[H_{\mathrm{mesh}} - 1]$. Then there exists an instance $e_M \in \mathcal{T}_{> t_a}(e)$ such that:*
1. *$\mathrm{birth}(e_M) \in (t_a, \mathrm{birth}(e)]$ (with strict inequality $\mathrm{birth}(e_M) < \mathrm{birth}(e)$ whenever $\mathrm{head}(e) \notin V(M)$);*
2. *$\mathrm{head}(e_M) \in V(M)$;*
3. *$Y_{> t_a}(e_M)$ contains a directed path in $M$ from $M[0]$ to some row $r \ge H_{\mathrm{mesh}} - 2S - 3$.*

*Proof.* Choose an instance $e_{\min} \in \mathcal{T}_{> t_a}(e)$ of minimal birth time such that $Y_{> t_a}(e_{\min})$ contains a directed path $\rho$ in $M$ from $M[0]$ to $M[H_{\mathrm{mesh}} - 1]$. Since $Y_{> t_a}(e_{\min}) \neq \emptyset$, $\mathrm{birth}(e_{\min}) > t_a$.
- If $\mathrm{head}(e_{\min}) \in V(M)$, take $e_M = e_{\min}$; all three conditions hold (with $\mathrm{birth}(e_{\min}) < \mathrm{birth}(e)$ if $\mathrm{head}(e) \notin V(M)$, since then $e_{\min} \neq e$).
- Otherwise $\mathrm{head}(e_{\min}) \notin V(M)$. Since $|\rho| \ge H_{\mathrm{mesh}} \ge 2$, $e_{\min}$ cannot be an Introduction, so $e_{\min} = \mathrm{merge}(e_1, e_2)$ with $\mathrm{head}(e_1) = \mathrm{head}(e_{\min}) \notin V(M)$ and $Y_{> t_a}(e_{\min}) = Y_{> t_a}(e_1) \cup Y_{> t_a}(e_2)$.

  We claim $Y_{> t_a}(e_1) \cap M[0] = \emptyset$. Indeed, if $u \in Y_{> t_a}(e_1) \cap M[0]$, then by Lemma 1(3c) there is a directed path in $Y_{> t_a}(e_1)$ from $u$ to either $\mathrm{head}(e_1) \notin V(M)$ or $\mathrm{Wh}(\mathcal{K}_{t_a})$ (which is disjoint from $V(M)$). Because $M$ is convex and all outgoing edges from $V(M)$ leave through $M[H_{\mathrm{mesh}} - 1]$, this path must reach $M[H_{\mathrm{mesh}} - 1]$ inside $Y_{> t_a}(e_1) \cap V(M)$, contradicting the minimality of $e_{\min}$.

  Now apply Corollary 1 to $A := Y_{> t_a}(e_1) \cap V(M)$: by Lemma 1(3a) and $V(M) \cap \mathrm{Bl}(\mathcal{K}_{t_a}) = \emptyset$, we have $(\mathrm{pred}_G(A) \setminus A) \cap V(M) \subseteq W(e_1) \cap V(M)$ of size $\le S < p$. Moreover, every vertex $x \in A$ has a directed path inside $A$ reaching $M[H_{\mathrm{mesh}} - 1]$ (again by Lemma 1(3c), since $\mathrm{head}(e_1) \notin V(M)$ and $V(M) \cap \mathrm{Wh}(\mathcal{K}_{t_a}) = \emptyset$). Hence by Corollary 1, **every vertex of $Y_{> t_a}(e_1) \cap V(M)$ lies in rows $\ge H_{\mathrm{mesh}} - 2S - 2$**.

  Now trace the path $\rho$ inside $Y_{> t_a}(e_1) \cup Y_{> t_a}(e_2)$ starting from its initial vertex $v_0 \in M[0]$. Since $Y_{> t_a}(e_1) \cap M[0] = \emptyset$, we have $v_0 \in Y_{> t_a}(e_2)$. By minimality of $e_{\min}$, $\rho$ cannot lie entirely in $Y_{> t_a}(e_2)$, so let $x$ be the first vertex of $\rho$ not in $Y_{> t_a}(e_2)$, and let $y$ be its immediate predecessor on $\rho$. Then $x \in Y_{> t_a}(e_1) \cap V(M)$ lies in some row $\ge H_{\mathrm{mesh}} - 2S - 2$, so $y \in Y_{> t_a}(e_2) \cap V(M)$ lies in some row $\ge H_{\mathrm{mesh}} - 2S - 3$, and the prefix of $\rho$ from $v_0$ to $y$ is a directed path in $Y_{> t_a}(e_2) \cap V(M)$ from $M[0]$ to row $\ge H_{\mathrm{mesh}} - 2S - 3$.

  Finally, we must have $\mathrm{head}(e_2) \in V(M)$: otherwise, applying Lemma 1(3c) to $v_0 \in Y_{> t_a}(e_2) \cap M[0]$ would yield a directed path inside $Y_{> t_a}(e_2) \cap V(M)$ from $M[0]$ to $M[H_{\mathrm{mesh}} - 1]$, contradicting minimality of $e_{\min}$. Since $Y_{> t_a}(e_2) \neq \emptyset$, $\mathrm{birth}(e_2) > t_a$, and since $e_2$ is a proper ancestor of $e_{\min}$, $\mathrm{birth}(e_2) < \mathrm{birth}(e_{\min}) \le \mathrm{birth}(e)$. Setting $e_M := e_2$ completes the proof. $\square$

### 4.2 Segment Horizon Lemma on Interleaved Side Lines

Fix any block $N_s$ at level $k \ge 1$, with recursive subgraph $H^{(s)}$, top spiral mesh $M_H^{(s)}$, relays $w_1, \dots, w_r$, and interleaved side lines $R_1, \dots, R_{m'}$.

**Lemma 6 (Segment Horizon Lemma).**
*Let $e$ be any instance with $|W(e)| \le S$ such that $X(e) \cap M_H^{(s)}[0] = \emptyset$. For every side line $R_i$ ($1 \le i \le m'$):*
1. *If $\mathrm{head}(e) \notin V(R_i)$, then $X(e)$ contains **no** vertex of segments $R_{i,1}, \dots, R_{i, r - S - 1}$.*
2. *If $\mathrm{head}(e) \in V(R_i)$, then $X(e)$ intersects **at most $S + 1$** segments among $R_{i,1}, \dots, R_{i,r}$ (and zero vertices of $R_{i'}$ for all $i' \neq i$).*

*Proof.* By Lemma 3 applied to $M_H^{(s)}$ with $J = \{1, \dots, r\}$,
$$|(X(e) \cup W(e)) \cap \{w_1, \dots, w_r\}| \le |W(e)| \le S.$$
For (1): suppose for contradiction that $X(e)$ contains a vertex $u \in V(R_{i,j})$ for some $j \le r - S - 1$, while $\mathrm{head}(e) \notin V(R_i)$. By Lemma 1(1), $u$ has a directed path inside $X(e)$ to $\mathrm{head}(e)$. Since $R_i$ is a single directed path whose only outgoing edges leave from $u_{i,r,p}$, this path inside $X(e)$ must traverse all subsequent segment starts $u_{i,j+1,0}, u_{i,j+2,0}, \dots, u_{i,r,0}$. Because $w_{j'} \in \mathrm{pred}_G(u_{i,j',0})$ for every $j' \in \{j+1, \dots, r\}$, Lemma 1(2) forces $\{w_{j+1}, \dots, w_r\} \subseteq X(e) \cup W(e)$, giving at least $r - j \ge S + 1$ distinct relays in $(X(e) \cup W(e)) \cap \{w_1, \dots, w_r\}$, a contradiction.

For (2): suppose $\mathrm{head}(e) \in V(R_{i, j_{\max}})$. Since $G(p)$ is a DAG and there is no directed path from any $R_{i'}$ ($i' \neq i$) to $R_i$, Lemma 1(1) gives $X(e) \cap V(R_{i'}) = \emptyset$. If $X(e)$ intersects $R_{i, j_{\min}}$ ($j_{\min} \le j_{\max}$), then the directed path in $X(e)$ from that vertex to $\mathrm{head}(e)$ stays in $R_i$ (by convexity of $R_i$, Proposition 1(3)) and traverses $u_{i, j_{\min}+1, 0}, \dots, u_{i, j_{\max}, 0}$, forcing $\{w_{j_{\min}+1}, \dots, w_{j_{\max}}\} \subseteq X(e) \cup W(e)$. Hence $j_{\max} - j_{\min} \le S$, so $X(e)$ touches at most $S + 1$ segments of $R_i$. $\square$

### 4.3 Local Labelled-to-BW Simulation and Spiral-Mesh Base Bound

**Lemma 7 (Local Labelled-to-BW Conversion; cf. `1003.3047v2` Lemma 2.3).**
*Let $\mathcal{L}$ be any valid $(m, S)$-bounded trace on $G(p)$, let $M$ be a convex induced sub-DAG of $G(p)$, let $e^* \in \mathcal{L}_{t_b}$ have $\mathrm{head}(e^*) \in V(M)$, and let $t_a < t_b$. Let $\mathcal{K}_t := \mathcal{L}_t \cap \mathcal{T}(e^*)$ for $t \in [t_a, t_b]$. Then there exists a valid black-white pebbling sequence $\mathcal{P}$ on $M$ (starting from some configuration $(B_{\mathrm{init}}, W_{\mathrm{init}})$ with $B_{\mathrm{init}} \cup W_{\mathrm{init}} \subseteq (\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a})) \cap V(M)$ and ending with $W_{\mathrm{fin}} \subseteq W(e^*) \cap V(M)$) such that:*
1. *Every vertex $v \in Y_{> t_a}(e^*) \cap V(M)$ holds a black pebble at some step of $\mathcal{P}$ (and receives one whenever $v \notin B_{\mathrm{init}}$).*
2. *Every configuration $(B, W)$ of $\mathcal{P}$ satisfies $|B \cup W| \le (S + 1) \max_{t \in [t_a, t_b]} \beta(\mathcal{L}_t, V(M))$.*

*Proof.* For each instance $e \in \mathcal{T}(e^*) \setminus \{e^*\}$, let $\mathrm{last\_use}(e)$ be the maximum step $t \in (t_a, t_b]$ at which $e$ is used as an input to a Merger creating some instance in $\mathcal{T}(e^*)$ (set $\mathrm{last\_use}(e) = 0$ if $e$ is never used after $t_a$). Set $\mathrm{last\_use}(e^*) = t_b + 1$. Define the pruned sub-trace for $t \in [t_a, t_b]$ by
$$\widetilde{\mathcal{K}}_t^+ := \{e \in \mathcal{K}_t : \mathrm{last\_use}(e) > t\}.$$
Note that $\widetilde{\mathcal{K}}_t^+ \subseteq \mathcal{K}_t$ for all $t \in [t_a, t_b]$, $\widetilde{\mathcal{K}}_{t_b}^+ = \{e^*\}$, and every $e \in \mathcal{T}(e^*)$ born via Introduction at step $t \in (t_a, t_b]$ satisfies $\mathrm{last\_use}(e) > t$ (either $e = e^*$, or $e$ is used in a subsequent Merger in $\mathcal{T}(e^*)$ at some step $> t$), so $e$ enters $\widetilde{\mathcal{K}}_t^+$.

Define the BW configurations on $M$ at each checkpoint $t \in [t_a, t_b]$ by
$$B_t := \mathrm{Bl}(\widetilde{\mathcal{K}}_t^+) \cap V(M), \qquad W_t := (\mathrm{Wh}(\widetilde{\mathcal{K}}_t^+) \setminus \mathrm{Bl}(\widetilde{\mathcal{K}}_t^+)) \cap V(M).$$
We simulate each step $t \in (t_a, t_b]$ of $\mathcal{L}$:
- **Step $t$ is an Introduction of $e = v\langle\mathrm{pred}_G(v)\rangle \in \mathcal{T}(e^*)$:**
  As noted above, $\mathrm{last\_use}(e) > t$, so $\widetilde{\mathcal{K}}_t^+ = \widetilde{\mathcal{K}}_{t-1}^+ \cup \{e\}$.
  - Place white pebbles on all empty vertices in $(\mathrm{pred}_G(v) \cap V(M)) \setminus (B_{t-1} \cup W_{t-1})$ (always valid).
  - If $v \in V(M)$: every $u \in \mathrm{pred}_M(v) = \mathrm{pred}_G(v) \cap V(M)$ is now pebbled. If $v \in W_{t-1}$, remove the white pebble on $v$ (valid since $\mathrm{pred}_M(v)$ is pebbled) and place a black pebble on $v$ (valid). If $v \notin B_{t-1} \cup W_{t-1}$, place a black pebble on $v$ (valid). If $v \in B_{t-1}$, $v$ already carries a black pebble and no move on $v$ is needed.
  - Every intermediate configuration lies inside $(\mathrm{Bl}(\widetilde{\mathcal{K}}_t^+) \cup \mathrm{Wh}(\widetilde{\mathcal{K}}_t^+)) \cap V(M) \subseteq (\mathrm{Bl}(\mathcal{K}_t) \cup \mathrm{Wh}(\mathcal{K}_t)) \cap V(M)$, which by Lemma 2(1) has size $\le (S+1)\beta(\mathcal{K}_t, V(M)) \le (S+1)\beta(\mathcal{L}_t, V(M))$.
- **Step $t$ is a Merger $e_1, e_2 \mapsto e_{\mathrm{new}} \in \mathcal{T}(e^*)$ eliminating $w = \mathrm{head}(e_2) \in W(e_1)$:**
  Both $e_1, e_2$ belong to $\widetilde{\mathcal{K}}_{t-1}^+$ (as $\mathrm{last\_use}(e_1), \mathrm{last\_use}(e_2) \ge t$), and $e_{\mathrm{new}} \in \widetilde{\mathcal{K}}_t^+$ (since either $e_{\mathrm{new}} = e^*$ or $e_{\mathrm{new}}$ is used at some step $> t$). Hence $\mathrm{Bl}(\widetilde{\mathcal{K}}_t^+) \subseteq \mathrm{Bl}(\widetilde{\mathcal{K}}_{t-1}^+)$ and $\mathrm{Wh}(\widetilde{\mathcal{K}}_t^+) \subseteq \mathrm{Wh}(\widetilde{\mathcal{K}}_{t-1}^+)$.
  Crucially, **no vertex $x \in W_{t-1}$ leaves $B_t \cup W_t$**: indeed, $x \in W_{t-1}$ means $x \in \mathrm{Wh}(\widetilde{\mathcal{K}}_{t-1}^+) \setminus \mathrm{Bl}(\widetilde{\mathcal{K}}_{t-1}^+)$, so $x \neq w = \mathrm{head}(e_2) \in \mathrm{Bl}(\widetilde{\mathcal{K}}_{t-1}^+)$; thus whether $x$ belonged to $W(e_1) \cup W(e_2)$ or to some retained instance, $x$ still lies in $W(e_{\mathrm{new}}) = (W(e_1) \cup W(e_2)) \setminus \{w\} \subseteq \mathrm{Wh}(\widetilde{\mathcal{K}}_t^+)$, so $x \in W_t$.
  Therefore the transition $(B_{t-1}, W_{t-1}) \to (B_t, W_t)$ consists purely of: for each $u \in B_{t-1} \setminus B_t$, remove the black pebble on $u$ (always valid), and if $u \in \mathrm{Wh}(\widetilde{\mathcal{K}}_t^+)$, immediately place a white pebble on $u$ (always valid). Every intermediate configuration is a subset of $B_{t-1} \cup W_{t-1}$, of size $\le (S+1)\beta(\mathcal{L}_{t-1}, V(M))$.
- **Step $t$ is an Erasure or outside $\mathcal{T}(e^*)$:** No-op (any $e \in \widetilde{\mathcal{K}}_{t-1}^+$ has $\mathrm{last\_use}(e) \ge t$, so it cannot be erased at step $t$ before its last use).

Finally, every $v \in Y_{> t_a}(e^*) \cap V(M)$ is the head of an Introduction leaf $e_v \in \mathcal{T}_{> t_a}(e^*)$ executed at some step $t_v \in (t_a, t_b]$ with $\mathrm{last\_use}(e_v) > t_v$ (or $e_v = e^*$), so $v$ receives (or already carries) a black pebble at step $t_v$. At the end $t = t_b$, $W_{t_b} \subseteq W(e^*) \cap V(M)$. $\square$

**Lemma 8 (Spiral-Mesh Peak Lemma — Base Case $k = 0$).**
*Let $\mathcal{L}$ be any valid $(m, S)$-bounded trace on $G(p)$, let $M$ be a convex $(H_{\mathrm{mesh}} \times p)$ spiral mesh in $G(p)$, let $t_a < t_b$, and suppose:*
1. *$\beta(\mathcal{L}_{t_a}, V(M)) < \Delta$, and*
2. *there exists $e^* \in \mathcal{L}_{t_b}$ with $\mathrm{head}(e^*) \in V(M)$ such that $Y_{> t_a}(e^*)$ contains a directed path $\gamma$ in $M$ from some row $r_1$ to some row $r_2$ with $r_2 - r_1 \ge p^2$.*

*Then there exists $t^* \in (t_a, t_b]$ such that $\beta(\mathcal{L}_{t^*}, V(M)) \ge \Delta$.*

*Proof.* Set $\mathcal{K}_t = \mathcal{L}_t \cap \mathcal{T}(e^*)$. Divide the row interval $[r_1, r_2]$ into $\lfloor (r_2 - r_1 + 1)/(2p) \rfloor \ge \lfloor p/2 \rfloor$ vertex-disjoint horizontal bands of height $2p$ each. By Lemma 2(1), $|(\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a})) \cap V(M)| \le (S + 1)\beta(\mathcal{K}_{t_a}, V(M)) < (S+1)\Delta \le p/20$. Together with $|W(e^*)| \le S$ and $\{\mathrm{head}(e^*)\}$, at most $p/20 + S + 1 < \lfloor p/2 \rfloor$ bands touch $\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a}) \cup W(e^*) \cup \{\mathrm{head}(e^*)\}$.

Pick one completely clean band $M^{(b)}$ of height $2p$ (say rows $a, a + 1, \dots, a + 2p - 1$ inside $[r_1, r_2]$). Since $\gamma$ runs from row $r_1 \le a$ to row $r_2 \ge a + 2p - 1$, $Y_{> t_a}(e^*)$ contains some vertex $v_{\mathrm{top}}$ in row $a + 2p - 1$ of $M^{(b)}$. By Lemma 1(3a) and cleanliness of $M^{(b)}$, $(\mathrm{pred}_G(Y_{> t_a}(e^*)) \setminus Y_{> t_a}(e^*)) \cap V(M^{(b)}) = \emptyset$. Walking backwards from $v_{\mathrm{top}}$ along the Hamiltonian path of $M$ inside $M^{(b)}$, every vertex of rows $a, a+1, \dots, a + 2p - 2$ belongs to $Y_{> t_a}(e^*)$.

Consider the height-$(p - 2)$ pyramid $\Pi \subseteq M^{(b)}$ ($p - 1$ base vertices, apex $z_\Pi := M[a + 2p - 2, p]$) given by:
$$V(\Pi) := \bigl\{ M[a + 2p - 2 - x,\; p - y] : x, y \ge 0,\; x + y \le p - 2 \bigr\}.$$
Note that $V(\Pi) \subseteq M^{(b)}$ (since $x \le p - 2 \implies a + 2p - 2 - x \ge a + p > a$, and $y \le p - 2 \implies p - y \ge 2$). Because every vertex of $V(\Pi)$ lies in columns $2, \dots, p$, no wrap-around edge touches $V(\Pi)$: $\Pi$ is an induced sub-DAG of $M$, every non-base vertex $M[i, c] \in V(\Pi)$ ($x + y < p - 2$) has exact predecessor set $\{M[i-1, c], M[i, c-1]\} = \mathrm{pred}_\Pi(M[i, c])$ in $M$, and every base vertex ($x + y = p - 2$) has no predecessors inside $V(\Pi)$ (it is a source of $\Pi$).

Apply Lemma 7 to $(\mathcal{L}, M, e^*, t_a, t_b)$ to obtain a BW-pebbling sequence $\mathcal{P}$ on $M$ with peak space $\le (S+1)\max_{t \in [t_a, t_b]} \beta(\mathcal{L}_t, V(M))$. Restrict every configuration $(B, W)$ of $\mathcal{P}$ to $(B \cap V(\Pi), W \cap V(\Pi))$. Because every non-base vertex of $\Pi$ has identical predecessors in $\Pi$ and $M$ while every base vertex is a source of $\Pi$, this restriction is a valid BW-pebbling sequence $\mathcal{P}_\Pi$ on $\Pi$:
- It starts empty: $B_{\mathrm{init}} \cap V(\Pi) = W_{\mathrm{init}} \cap V(\Pi) = \emptyset$ (as $M^{(b)}$ is clean at $t_a$).
- Since $z_\Pi \in Y_{> t_a}(e^*) \cap V(M)$, by Lemma 7(1) there is a first step $t_z$ at which $z_\Pi$ holds a black pebble in $\mathcal{P}_\Pi$.
- After step $t_z$, freeze the black pebble on $z_\Pi$ and ignore all subsequent moves on $z_\Pi$; because $z_\Pi$ is the unique sink of $\Pi$ (no outgoing edges in $\Pi$), every move on $V(\Pi) \setminus \{z_\Pi\}$ remains valid.
- At the final step, $W_{\mathrm{fin}} \cap V(\Pi) \subseteq W(e^*) \cap V(M^{(b)}) = \emptyset$; remove all remaining black pebbles on $V(\Pi) \setminus \{z_\Pi\}$ to reach $(\{z_\Pi\}, \emptyset)$.

This yields a **complete** (non-sliding) black-white pebbling of the pyramid $\Pi$ of height $p - 2$ using space at most $1 + \max_{(B, W) \in \mathcal{P}} |(B \cup W) \cap V(\Pi)|$. By Nordström's exact non-sliding pyramid bound (`arXiv:1003.3047v2` Theorem 3.15, p. 17, building on Klawe 1985, *J. ACM* 32(1):218–228, and Nordström–Håstad 2008: for every pyramid $\Pi_h$ of height $h \ge 1$, $\mathrm{BW\text{-}Peb}(\Pi_{2m+1}) = m + 3$ and $\mathrm{BW\text{-}Peb}(\Pi_{2m}) \ge \mathrm{BW\text{-}Peb}^\emptyset(\Pi_{2m}) = m + 2$, hence $\mathrm{BW\text{-}Peb}(\Pi_h) \ge \lfloor h/2 \rfloor + 2$ for all $h \ge 1$), we have:
$$1 + (S + 1)\max_{t \in [t_a, t_b]} \beta(\mathcal{L}_t, V(M)) \ge \mathrm{BW\text{-}Peb}(\Pi_{p-2}) \ge \left\lfloor \frac{p - 2}{2} \right\rfloor + 2 = \left\lfloor \frac{p}{2} \right\rfloor + 1 \ge \frac{p + 1}{2}.$$
Hence $\max_{t \in [t_a, t_b]} \beta(\mathcal{L}_t, V(M)) \ge \frac{p - 1}{2(S+1)} \ge 9\Delta > \Delta$. Since $\beta(\mathcal{L}_{t_a}, V(M)) < \Delta$, the maximum is attained at some $t^* \in (t_a, t_b]$. $\square$

---

## 5. Inductive Lower Bound and Proof of Theorem 1

**Theorem 2 (Inductive Lower Bound on $G_k(p)$).**
*Fix $S \ge 1$, $p \ge (40(S+1))^4$, and $\Delta = \lfloor \frac{p}{20(S+1)} \rfloor$. For every $k \in \{0, 1, \dots, q\}$, every valid $(m, S)$-bounded labelled pebbling trace $\mathcal{L}$ on $G(p)$, every copy of $G_k = G_k(p)$ embedded in $G(p)$, every $t_a < t_b$, and every instance $e^* \in \mathcal{L}_{t_b}$ with $\mathrm{head}(e^*) \in V(M_{\mathrm{top}}(G_k))$ such that:*
1. *$\beta(\mathcal{L}_{t_a}, V(G_k)) < \Delta$, and*
2. *$Y_{> t_a}(e^*)$ (computed in $\mathcal{K}_t := \mathcal{L}_t \cap \mathcal{T}(e^*)$) contains a directed path in $M_{\mathrm{top}}(G_k)$ from some row $r_1$ to some row $r_2$ with $r_2 - r_1 \ge p^2$,*

*there exists $t^* \in (t_a, t_b]$ such that $\beta(\mathcal{L}_{t^*}, V(G_k)) \ge (k + 1)\Delta$.*

*Proof.* By induction on $k$. The base case $k = 0$ ($G_0 = M_0$) is precisely Lemma 8.

Now let $k \ge 1$ and assume Theorem 2 holds for $k - 1$ (for every valid $(m, S)$-bounded trace on $G(p)$). Suppose for **contradiction** that for some valid $(m, S)$-bounded trace $\mathcal{L}$, some $G_k$ with blocks $N_1, \dots, N_L$ ($L = p^3$), some $t_a < t_b$, and some $e^*$ satisfying (1)–(2), we have:
$$\forall t \in (t_a, t_b], \qquad \beta(\mathcal{L}_t, V(G_k)) < (k + 1)\Delta. \tag{$\star$}$$

Let $\mathcal{K}_t := \mathcal{L}_t \cap \mathcal{T}(e^*)$. Set $D := (k + 1)\Delta$. We construct by recursion on $d = 0, 1, \dots, D$ a strictly decreasing sequence of block indices $L - 1 \ge s_0 > s_1 > \dots > s_D \ge 1$, instances $e_{\mathrm{end}}^{(d)} \in \mathcal{T}(e^*)$ born at times $\theta_d := \mathrm{birth}(e_{\mathrm{end}}^{(d)})$, ancestor-closed sub-traces $\mathcal{L}^{(d)}_t := \mathcal{L}_t \cap \mathcal{T}(e_{\mathrm{end}}^{(d)})$, and times $\tau_d$ satisfying the following **Nesting Invariants** for every $d \in \{0, \dots, D\}$:
- **(I1)** $\mathrm{head}(e_{\mathrm{end}}^{(d)}) \in V(A^{(s_d)})$, and $t_a \le \tau_d < \theta_d \le t_b$; if $d \ge 1$, then $(\tau_d, \theta_d] \subset (\tau_{d-1}, \theta_{d-1}]$.
- **(I2)** $\beta(\mathcal{L}^{(d)}_{\tau_d}, V(N_{s_d})) = 0$, and $\beta(\mathcal{L}^{(d)}_t, V(N_{s_d})) \ge 1$ for all $t \in (\tau_d, \theta_d]$.
- **(I3)** $Y_{> \tau_d}(e_{\mathrm{end}}^{(d)})$ (computed in $\mathcal{L}^{(d)}$) contains a directed path in $A^{(s_d)}$ from $A^{(s_d)}[0]$ to some row $\ge H_{\mathrm{mesh}} - 2S - 3 \ge p^2$.
- **(I4)** $s_0 \ge L - \frac{p}{10}$, and for $d \ge 1$, $s_d \ge s_{d-1} - \frac{p^{5/4}}{10}$.

### Initialization ($d = 0$)
Since $Y_{> t_a}(e^*)$ contains the directed path $\gamma$ of span $r_2 - r_1 \ge p^2$ in $M_{\mathrm{top}}(G_k) = A^{(L)}$, we have $Y_{> t_a}(e^*) \neq \emptyset$ and hence $t_a < \mathrm{birth}(e^*) \le t_b$ (so Lemma 1(3) applies). Just as in Lemma 8, divide $[r_1, r_2]$ into $\lfloor p/2 \rfloor$ disjoint height-$2p$ bands; since $|(\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a})) \cap V(G_k)| \le (S+1)\beta(\mathcal{K}_{t_a}, V(G_k)) < (S+1)\Delta \le p/20$ (by Lemma 2(1) on convex $G_k$) and $|W(e^*)| \le S$, at least one height-$2p$ band $M^{(b)}$ in $[r_1, r_2]$ is disjoint from $\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a}) \cup W(e^*)$. By Lemma 1(3a), walking backwards along the Hamiltonian path of $A^{(L)}$ from $\gamma \cap M^{(b)}[2p-1]$ inside $M^{(b)}$ shows that the entire row $M^{(b)}[2p-2]$ lies in $Y_{> t_a}(e^*)$.

Now trace backwards along the $p$ vertex-disjoint column paths $\pi_1, \dots, \pi_p$ of Proposition 1(2) from $M^{(b)}[2p-2, c]$ down through $G_k$. Since $|(\mathrm{Bl}(\mathcal{K}_{t_a}) \cup W(e^*)) \cap V(G_k)| < \Delta + S < p/10$, at least $p - \Delta - S > \frac{9}{10} p \ge 1$ column paths $\pi_c$ avoid $\mathrm{Bl}(\mathcal{K}_{t_a}) \cup W(e^*)$ inside $V(G_k)$, and therefore by Lemma 1(3a) lie **entirely inside $Y_{> t_a}(e^*)$ across all blocks $N_1, \dots, N_{L-1}$** (as well as in $B^{(L)}$, $H^{(L)}$, and rows $0, \dots, \mathrm{row}(M^{(b)}[2p-2])$ of $A^{(L)}$).

The set $(\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a}) \cup W(e^*)) \cap V(G_k)$ has size at most $(S+1)\Delta + S \le p/20 + S \le p/10 - 1$. Pick the largest index **$s_0 \in \{1, \dots, L - 1\}$** (strictly below $L$) such that $V(N_{s_0})$ is disjoint from $\mathrm{Bl}(\mathcal{K}_{t_a}) \cup \mathrm{Wh}(\mathcal{K}_{t_a}) \cup W(e^*)$; clearly
$$s_0 \ge (L - 1) - \bigl((S+1)\Delta + S\bigr) \ge L - \frac{p}{10}.$$
Because $s_0 \le L - 1$, $Y_{> t_a}(e^*)$ contains at least one full vertical column of $A^{(s_0)}$ from $A^{(s_0)}[0]$ to $A^{(s_0)}[H_{\mathrm{mesh}} - 1]$ (from $\pi_c$), and $A^{(s_0)} \subseteq N_{s_0}$ is clean at $t_a$. Applying **Lemma 5 (Connected Crossing Isolation)** to $e^*$ on $A^{(s_0)}$ at time $t_a$ yields $e_{\mathrm{end}}^{(0)} \in \mathcal{T}_{> t_a}(e^*)$ with $\theta_0 := \mathrm{birth}(e_{\mathrm{end}}^{(0)}) \in (t_a, \mathrm{birth}(e^*)) \subseteq (t_a, t_b]$, $\mathrm{head}(e_{\mathrm{end}}^{(0)}) \in V(A^{(s_0)})$, and a directed path in $Y_{> t_a}(e_{\mathrm{end}}^{(0)}) \cap V(A^{(s_0)})$ from $A^{(s_0)}[0]$ to row $\ge H_{\mathrm{mesh}} - 2S - 3 \ge p^2$.

Define $\mathcal{L}^{(0)}_t := \mathcal{L}_t \cap \mathcal{T}(e_{\mathrm{end}}^{(0)})$. At $t_a$, $\beta(\mathcal{L}^{(0)}_{t_a}, V(N_{s_0})) \le \beta(\mathcal{K}_{t_a}, V(N_{s_0})) = 0$, while at $\theta_0$, $e_{\mathrm{end}}^{(0)} \in \mathcal{L}^{(0)}_{\theta_0}$ has head in $V(A^{(s_0)}) \subseteq V(N_{s_0})$, so $\beta(\mathcal{L}^{(0)}_{\theta_0}, V(N_{s_0})) \ge 1$. Set
$$\tau_0 := \max \bigl\{ t \in [t_a, \theta_0) : \beta(\mathcal{L}^{(0)}_t, V(N_{s_0})) = 0 \bigr\}.$$
Then (I1), (I2), and (I4) hold for $d = 0$. For (I3), since $\beta(\mathcal{L}^{(0)}_{\tau_0}, V(N_{s_0})) = 0$ and $\mathrm{head}(e_{\mathrm{end}}^{(0)}) \in V(N_{s_0})$, Lemma 2(2) on convex $N_{s_0}$ gives $Y_{> \tau_0}(e_{\mathrm{end}}^{(0)}) \cap V(N_{s_0}) = X(e_{\mathrm{end}}^{(0)}) \cap V(N_{s_0}) \supseteq Y_{> t_a}(e_{\mathrm{end}}^{(0)}) \cap V(N_{s_0})$, preserving the directed path from $A^{(s_0)}[0]$ to row $\ge H_{\mathrm{mesh}} - 2S - 3$.

### Recursive Step ($d \to d + 1$, for $0 \le d < D$)
Assume (I1)–(I4) hold for $d$. Let $s := s_d$, $e_{\mathrm{end}} := e_{\mathrm{end}}^{(d)}$, $\theta := \theta_d$, $\tau := \tau_d$, and $\mathcal{L}' := \mathcal{L}^{(d)}$. By (I2) and Lemma 2(2) on convex $N_s$, **every $e \in \mathcal{L}'_\tau$ satisfies $(X(e) \cup W(e)) \cap V(N_s) = \emptyset$**, and hence $Y_{> \tau}(e') \cap V(N_s) = X(e') \cap V(N_s)$ for every $e' \in \mathcal{T}(e_{\mathrm{end}})$. In particular, $M_H^{(s)} \subseteq N_s$ is clean at $\tau$.

**Step 1 (Extracting $H^{(s)}$'s first crossing and peak $t^*$).**
By (I3), $X(e_{\mathrm{end}}) \cap V(A^{(s)})$ contains a directed path from $A^{(s)}[0]$ to row $\ge p^2 \ge 2S + 2$. By Lemma 1(2) and Lemma 4 (Spiral-Mesh Barrier), $X(e_{\mathrm{end}})$ contains a full row $A^{(s)}[r^*]$ ($0 \le r^* \le H_{\mathrm{mesh}} - 1$). Walking straight down the $p$ vertical columns from $A^{(s)}[r^*, c]$ through $A^{(s)}[0, c]$ and $M_H^{(s)}[H_{\mathrm{mesh}}-1, c]$ down to $M_H^{(s)}[0, c]$: since $|W(e_{\mathrm{end}})| \le S$, at least $p - S$ columns avoid $W(e_{\mathrm{end}})$ inside $A^{(s)}$ (yielding **$|X(e_{\mathrm{end}}) \cap A^{(s)}[0]| \ge p - S$**), and at least $p - S$ columns avoid $W(e_{\mathrm{end}})$ across $A^{(s)} \cup M_H^{(s)}$, lying completely inside $X(e_{\mathrm{end}}) \cap V(N_s) = Y_{> \tau}(e_{\mathrm{end}}) \cap V(N_s)$. Hence $Y_{> \tau}(e_{\mathrm{end}})$ contains a directed path in $M_H^{(s)}$ from $M_H^{(s)}[0]$ to $M_H^{(s)}[H_{\mathrm{mesh}}-1]$.

Applying Lemma 5 to $e_{\mathrm{end}}$ on $M_H^{(s)}$ at time $\tau$ produces an instance in $\mathcal{T}_{> \tau}(e_{\mathrm{end}})$ with head in $V(M_H^{(s)})$, birth time in $(\tau, \theta)$, and a directed path in $Y_{> \tau}(\cdot) \cap V(M_H^{(s)})$ of vertical span $\ge H_{\mathrm{mesh}} - 2S - 3 \ge p^2$. Therefore we may define
$$t_{\mathrm{first}} := \min \Bigl\{ t \in (\tau, \theta) : \exists e \in \mathcal{L}'_t \text{ with } \mathrm{head}(e) \in V(M_H^{(s)}) \text{ whose } Y_{> \tau}(e) \text{ has a directed path in } M_H^{(s)} \text{ of vertical span } \ge p^2 \Bigr\},$$
and let $e_{\mathrm{first}} \in \mathcal{L}'_{t_{\mathrm{first}}}$ witness $t_{\mathrm{first}}$.

Notice that $\mathcal{L}'$ is itself a valid $(m, S)$-bounded trace with $\beta(\mathcal{L}'_\tau, V(H^{(s)})) = 0 < \Delta$, and $e_{\mathrm{first}} \in \mathcal{L}'_{t_{\mathrm{first}}}$ satisfies the hypotheses of the induction hypothesis (**Theorem 2 for $k - 1$**) applied to $\mathcal{L}'$ on $H^{(s)} \cong G_{k-1}$ over $[\tau, t_{\mathrm{first}}]$ (note that $Y_{> \tau}(e_{\mathrm{first}})$ computed in $\mathcal{L}' \cap \mathcal{T}(e_{\mathrm{first}})$ is identical to $Y_{> \tau}(e_{\mathrm{first}})$ computed in $\mathcal{L}'$). Hence there exists **$t^* \in (\tau, t_{\mathrm{first}}]$** such that $\beta(\mathcal{L}'_{t^*}, V(H^{(s)})) \ge k\Delta$. Combining with ($\star$) at $t^* \in (\tau, \theta) \subseteq (t_a, t_b]$ gives:
$$\beta(\mathcal{L}'_{t^*}, V(G_k) \setminus V(H^{(s)})) \le \beta(\mathcal{L}_{t^*}, V(G_k)) - \beta(\mathcal{L}'_{t^*}, V(H^{(s)})) < (k + 1)\Delta - k\Delta = \Delta. \tag{1}$$

**Step 2 (Pre-crossing horizon at $t^*$ and forced segment introduction).**
We claim that **every $e \in \mathcal{L}'_{t^*}$ with $\mathrm{head}(e) \notin V(H^{(s)})$ satisfies $X(e) \cap M_H^{(s)}[0] = \emptyset$**. Indeed, suppose $u \in X(e) \cap M_H^{(s)}[0]$ for some such $e$. Since $X(e) \cap V(N_s) = Y_{> \tau}(e) \cap V(N_s)$, we have $u \in Y_{> \tau}(e) \cap M_H^{(s)}[0]$. By Lemma 1(3c) (using $\mathrm{head}(e) \notin V(H^{(s)})$ and $V(N_s) \cap \mathrm{Wh}(\mathcal{L}'_\tau) = \emptyset$), there is a directed path in $Y_{> \tau}(e)$ starting at $u$ that exits $H^{(s)}$, hence traverses $M_H^{(s)}$ from $M_H^{(s)}[0]$ to $M_H^{(s)}[H_{\mathrm{mesh}}-1]$. Applying Lemma 5 to $e$ on $M_H^{(s)}$ at time $\tau$ yields an instance $e' \in \mathcal{T}_{> \tau}(e) \subseteq \mathcal{T}(e_{\mathrm{end}})$ with $\mathrm{head}(e') \in V(M_H^{(s)})$, $\mathrm{birth}(e') \in (\tau, \mathrm{birth}(e)) \subseteq (\tau, t^*) \subseteq (\tau, t_{\mathrm{first}})$ (strictly before $t_{\mathrm{first}}$ since $\mathrm{head}(e) \notin V(M_H^{(s)})$!), and a directed path in $Y_{> \tau}(e') \cap V(M_H^{(s)})$ of vertical span $\ge H_{\mathrm{mesh}} - 2S - 3 \ge p^2$. Since $e' \in \mathcal{L}'_{\mathrm{birth}(e')}$, this contradicts the minimality of $t_{\mathrm{first}}$.

Consequently, **Lemma 6 (Segment Horizon Lemma)** applies to every $e \in \mathcal{L}'_{t^*}$ with $\mathrm{head}(e) \notin V(H^{(s)})$ (while every $e \in \mathcal{L}'_{t^*}$ with $\mathrm{head}(e) \in V(H^{(s)})$ satisfies $X(e) \cap V(R_i^{(s)}) = \emptyset$ by DAG topological order, as no path goes from $R_i^{(s)}$ to $H^{(s)}$).

Now select an uncovered side line $R_i^{(s)}$ ($1 \le i \le m'$):
- Every column interval $C_i$ of $A^{(s)}[0]$ has size $\lfloor p/m' \rfloor \ge \lfloor p^{1/4} \rfloor \ge 40(S+1) > S$. Since $|X(e_{\mathrm{end}}) \cap A^{(s)}[0]| \ge p - S$, **every** $i \in \{1, \dots, m'\}$ has at least one column $c_i \in C_i$ with $A^{(s)}[0, c_i] \in X(e_{\mathrm{end}})$.
- At most $|W(e_{\mathrm{end}})| \le S$ lines intersect $W(e_{\mathrm{end}})$.
- By (1), $\sum_{i=1}^{m'} \beta(\mathcal{L}'_{t^*}, V(R_i^{(s)})) < \Delta$, so the number of lines $i$ with $\beta(\mathcal{L}'_{t^*}, V(R_i^{(s)})) \ge \frac{r - S - 1}{S + 1}$ is at most
  $$\frac{\Delta(S + 1)}{r - S - 1} \le \frac{p / 20}{\frac{1}{2} p^{3/4}} = \frac{p^{1/4}}{10}.$$
- Since $m' - S - \frac{p^{1/4}}{10} \ge \frac{1}{2} p^{3/4} - \frac{p^{1/4}}{40} - \frac{p^{1/4}}{10} \ge 1$, there exists a line $R_i^{(s)}$ satisfying:
  $$(a)\; A^{(s)}[0, c_i] \in X(e_{\mathrm{end}}), \qquad (b)\; V(R_i^{(s)}) \cap W(e_{\mathrm{end}}) = \emptyset, \qquad (c)\; \beta(\mathcal{L}'_{t^*}, V(R_i^{(s)})) < \frac{r - S - 1}{S + 1}.$$

By Lemma 6 and (c), the instances in $\mathcal{L}'_{t^*}$ collectively touch strictly fewer than $(S+1)\cdot \frac{r - S - 1}{S+1} = r - S - 1$ segments among $R_{i,1}^{(s)}, \dots, R_{i, r-S-1}^{(s)}$. Choose an untouched segment $j^* \in \{1, \dots, r - S - 1\}$:
$$\forall e \in \mathcal{L}'_{t^*}, \qquad X(e) \cap V(R_{i, j^*}^{(s)}) = \emptyset. \tag{2}$$
On the other hand, walking backwards from $A^{(s)}[0, c_i] \in X(e_{\mathrm{end}})$ via $r_i^{\mathrm{end}} \to A^{(s)}[0, c_i]$ and down the entire path $R_i^{(s)}$, property (b) and Lemma 1(2) imply $V(R_i^{(s)}) \subseteq X(e_{\mathrm{end}})$. Because $X(e_{\mathrm{end}}) = Y_{> t^*}(e_{\mathrm{end}}) \cup \bigcup_{e \in \mathcal{L}'_{t^*}} X(e)$, equation (2) forces every vertex $u_{i, j^*, c}$ ($1 \le c \le p$) to belong to $Y_{> t^*}(e_{\mathrm{end}})$, and hence to be the head of an **Introduction** leaf $e_{\mathrm{intro}, c} = u_{i, j^*, c}\langle u_{i, j^*, c-1}, b_c^{(s)} \rangle \in \mathcal{T}_{> t^*}(e_{\mathrm{end}})$ executed at some time $t_c \in (t^*, \theta]$.

**Step 3 (Forced post-$t^*$ recomputation of $B^{(s)}$ and downward jump to $N_{s_{d+1}}$).**
Consider any column $c \in \{1, \dots, p\}$ such that $b_c^{(s)} \notin W(e_{\mathrm{end}}) \cup \mathrm{Bl}(\mathcal{L}'_{t^*})$. Since $b_c^{(s)} \in W(e_{\mathrm{intro}, c})$ and $b_c^{(s)} \notin W(e_{\mathrm{end}})$, along any chain of mergers in $\mathcal{T}(e_{\mathrm{end}})$ from $e_{\mathrm{intro}, c}$ up to $e_{\mathrm{end}}$, there must be a merger at some step $t'_c \in (t_c, \theta] \subseteq (t^*, \theta]$ that eliminates $b_c^{(s)}$ by merging with an instance $e_{b_c} \in \mathcal{T}(e_{\mathrm{end}})$ having $\mathrm{head}(e_{b_c}) = b_c^{(s)}$, live at step $t'_c - 1 \ge t_c > t^*$. Because $b_c^{(s)} \notin \mathrm{Bl}(\mathcal{L}'_{t^*})$, $e_{b_c} \notin \mathcal{L}'_{t^*}$, so $\mathrm{birth}(e_{b_c}) \in (t^*, t'_c)$; following its head-parent chain inside $\mathcal{T}_{> t^*}(e_{\mathrm{end}})$ cannot reach $\mathcal{L}'_{t^*}$ (all nodes on this chain have head $b_c^{(s)} \notin \mathrm{Bl}(\mathcal{L}'_{t^*})$), so it reaches an Introduction of $b_c^{(s)}$ born strictly after $t^*$, proving **$b_c^{(s)} \in Y_{> t^*}(e_{b_c}) \subseteq Y_{> t^*}(e_{\mathrm{end}})$**.

Now trace backwards from $b_c^{(s)}$ along the $p$ vertex-disjoint column paths $\pi_1, \dots, \pi_p$ inside $N_1 \cup \dots \cup N_{s-1} \cup B^{(s)}$ (which is disjoint from $V(H^{(s)})$!). By (1), $|\mathrm{Bl}(\mathcal{L}'_{t^*}) \cap V(N_1 \cup \dots \cup N_{s-1} \cup B^{(s)})| < \Delta$, and $|W(e_{\mathrm{end}})| \le S$. Hence at least $p - \Delta - S > \frac{9}{10} p \ge 1$ column paths $\pi_c$ avoid $\mathrm{Bl}(\mathcal{L}'_{t^*}) \cup W(e_{\mathrm{end}})$ across $N_1 \cup \dots \cup N_{s-1} \cup B^{(s)}$; for each such $c$, we have $b_c^{(s)} \in Y_{> t^*}(e_{\mathrm{end}})$ and therefore by Lemma 1(3a) the **entire** path $\pi_c$ inside $N_1 \cup \dots \cup N_{s-1} \cup B^{(s)}$ lies in $Y_{> t^*}(e_{\mathrm{end}})$.

Count how many blocks among $N_1, \dots, N_{s-1}$ intersect $Z := (\mathrm{Bl}(\mathcal{L}'_{t^*}) \cup \mathrm{Wh}(\mathcal{L}'_{t^*}) \cup W(e_{\mathrm{end}})) \cap V(G_k)$:
- $|\mathrm{Bl}(\mathcal{L}'_{t^*}) \cap V(N_1 \cup \dots \cup N_{s-1})| < \Delta$ by (1);
- $|\mathrm{Wh}(\mathcal{L}'_{t^*}) \cap V(G_k)| \le S \cdot \beta(\mathcal{L}'_{t^*}, V(G_k)) < S(k + 1)\Delta$ by Lemma 2(1) on convex $G_k$ (since $\mathrm{head}(e_{\mathrm{end}}) \in V(G_k)$) and ($\star$);
- $|W(e_{\mathrm{end}})| \le S$.

Thus the number of dirty blocks among $\{1, \dots, s - 1\}$ is strictly less than
$$\Delta + S(k + 1)\Delta + S \le (q + 2)\Delta(S + 1) \le (p^{1/4} + 2)\frac{p}{20} \le \frac{p^{5/4}}{10} - 1.$$
By (I4) and $d < D = (k+1)\Delta \le (p^{1/4}+1)\frac{p}{20(S+1)} \le \frac{p^{5/4}}{20}$:
$$s_d \ge L - \frac{p}{10} - d \cdot \frac{p^{5/4}}{10} \ge p^3 - \frac{p}{10} - \frac{p^{5/2}}{200} > \frac{p^{5/4}}{10} + 1.$$
Hence we can choose the largest index $s_{d+1} \in \{1, \dots, s - 1\}$ such that $V(N_{s_{d+1}}) \cap Z = \emptyset$, and it satisfies $s_{d+1} \ge s - \frac{p^{5/4}}{10} \ge 1$ (establishing **(I4)**).

Because $A^{(s_{d+1})} \subseteq N_{s_{d+1}}$ is clean at $t^*$ (disjoint from $\mathrm{Bl}(\mathcal{L}'_{t^*}) \cup \mathrm{Wh}(\mathcal{L}'_{t^*})$) and $Y_{> t^*}(e_{\mathrm{end}})$ contains a full vertical column of $A^{(s_{d+1})}$, **Lemma 5 (Connected Crossing Isolation)** applied to $e_{\mathrm{end}}$ on $A^{(s_{d+1})}$ at time $t^*$ yields $e_{\mathrm{end}}^{(d+1)} \in \mathcal{T}_{> t^*}(e_{\mathrm{end}})$ with:
- $\theta_{d+1} := \mathrm{birth}(e_{\mathrm{end}}^{(d+1)}) \in (t^*, \theta)$ (strictly $< \theta$ since $\mathrm{head}(e_{\mathrm{end}}) \in V(A^{(s)}) \neq V(A^{(s_{d+1})})$),
- $\mathrm{head}(e_{\mathrm{end}}^{(d+1)}) \in V(A^{(s_{d+1})})$, and
- a directed path in $Y_{> t^*}(e_{\mathrm{end}}^{(d+1)}) \cap V(A^{(s_{d+1})})$ from $A^{(s_{d+1})}[0]$ to row $\ge H_{\mathrm{mesh}} - 2S - 3 \ge p^2$.

Set $\mathcal{L}^{(d+1)}_t := \mathcal{L}_t \cap \mathcal{T}(e_{\mathrm{end}}^{(d+1)}) \subseteq \mathcal{L}'_t$. At $t^*$, $\beta(\mathcal{L}^{(d+1)}_{t^*}, V(N_{s_{d+1}})) \le \beta(\mathcal{L}'_{t^*}, V(N_{s_{d+1}})) = 0$, while at $\theta_{d+1}$, $\beta(\mathcal{L}^{(d+1)}_{\theta_{d+1}}, V(N_{s_{d+1}})) \ge 1$. Define
$$\tau_{d+1} := \max \bigl\{ t \in [t^*, \theta_{d+1}) : \beta(\mathcal{L}^{(d+1)}_t, V(N_{s_{d+1}})) = 0 \bigr\}.$$
Then $\tau < t^* \le \tau_{d+1} < \theta_{d+1} < \theta$, so $(\tau_{d+1}, \theta_{d+1}] \subset (\tau, \theta]$, establishing **(I1)** and **(I2)**. Finally, by Lemma 2(2) on convex $N_{s_{d+1}}$, $Y_{> \tau_{d+1}}(e_{\mathrm{end}}^{(d+1)}) \cap V(N_{s_{d+1}}) = X(e_{\mathrm{end}}^{(d+1)}) \cap V(N_{s_{d+1}}) \supseteq Y_{> t^*}(e_{\mathrm{end}}^{(d+1)}) \cap V(N_{s_{d+1}})$, establishing **(I3)**.

### Contradiction at $d = D$
At $d = D = (k + 1)\Delta$, pick $t = \theta_D$. By (I1), $\theta_D \in (\tau_j, \theta_j]$ for every $j \in \{0, 1, \dots, D\}$. By (I2), $\beta(\mathcal{L}_{\theta_D}, V(N_{s_j})) \ge \beta(\mathcal{L}^{(j)}_{\theta_D}, V(N_{s_j})) \ge 1$ for every $j \in \{0, 1, \dots, D\}$. Since $N_{s_0}, N_{s_1}, \dots, N_{s_D}$ are pairwise vertex-disjoint subgraphs of $G_k$:
$$\beta(\mathcal{L}_{\theta_D}, V(G_k)) \ge \sum_{j=0}^{D} \beta(\mathcal{L}_{\theta_D}, V(N_{s_j})) \ge D + 1 = (k + 1)\Delta + 1,$$
contradicting ($\star$). This completes the induction and proves Theorem 2. $\square$

### Proof of Theorem 1
Part (1) is Proposition 2 ($\mathrm{space}(\mathcal{P}_p) \le 3p + 1$, with unique sink $z$ and maximal vertex indegree $3$ by Proposition 1(1)). For Part (2), let $S \ge 1$, $p \ge (40(S+1))^4$, and let $\mathcal{L} = (\mathbb{L}_0, \dots, \mathbb{L}_\tau)$ be any complete $(m, S)$-bounded labelled pebbling of $G(p) = G_q(p)$, with associated instance trace $\mathcal{L}_t = \mathrm{inst}_t(\mathbb{L}_t)$. At $t_a = 0$, $\mathcal{L}_0 = \emptyset$, so $\beta(\mathcal{L}_0, V(G_q)) = 0 < \Delta$. At $t_b = \tau$, the unique instance $e^* = z\langle\emptyset\rangle \in \mathcal{L}_\tau$ has $\mathrm{head}(e^*) = z \in V(M_{\mathrm{top}}(G_q))$ and $W(e^*) = \emptyset$; hence $Y_{> 0}(e^*) = X(e^*)$ contains all ancestors of $z$ in $G(p)$ (by Lemma 1(2)), which includes the entire spiral mesh $M_{\mathrm{top}}(G_q)$ and in particular a directed path from row $0$ to row $H_{\mathrm{mesh}} - 1 = 2p^2 - 1 \ge p^2$. Applying Theorem 2 with $k = q$ yields a step $t^* \in (0, \tau]$ with:
$$m \ge |\mathbb{L}_{t^*}| = |\mathcal{L}_{t^*}| \ge \beta(\mathcal{L}_{t^*}, V(G_q)) \ge (q + 1)\Delta = (\lfloor p^{1/4} \rfloor + 1)\left\lfloor \frac{p}{20(S+1)} \right\rfloor \ge p^{1/4} \cdot \frac{p}{40(S+1)} = \frac{p^{5/4}}{40(S+1)}. \quad \square$$

---

## 6. Verification Artifacts

The accompanying exact-arithmetic, zero-floating-point verification script `verify.py` checks:
1. **Suite 1 (`G(p)` Structural Verification):** Explicitly constructs parameterized instances $G_k(p, m', r, L, H)$ (testing $k \in \{0, 1, 2\}$) and verifies acyclicity, unique sink, maximal vertex indegree $\le 3$, the $p$ pairwise vertex-disjoint column paths $\pi_1, \dots, \pi_p$, and convexity of every $N_s, B^{(s)}, H^{(s)}, R_i^{(s)}, A^{(s)}$.
2. **Suite 2 (Step-by-Step Black-White Pebbling Verification):** Executes the exact Proposition 2 black-white pebbling strategy on concrete $G_k(p, m', r, L, H)$ instances (validating every single move under Nordström Def. 1.1: disjoint $B, W$, predecessor check on black placement and white removal, start $(\emptyset, \emptyset)$, end $(\{z\}, \emptyset)$) and confirms peak space $\le p + 1 + k(r + m')$ (hence $\le 3p + 1$ for $G(p)$).
3. **Suite 3 (Exact Arithmetic Parameter & Threshold Audit):** Uses exact integer arithmetic (integer binary-search fourth roots and `fractions.Fraction`, zero floats) to verify every inequality in §§3–5 across all $S \in \{1, 2, 3, 4, 5, 10, 25, 50, 100\}$ and $p \ge (40(S+1))^4$, plus explicit separation ratios $m / (3p + 1)$.
4. **Suite 4 (Exact Small Pyramid BW-Pebbling Audit):** Exhaustively computes exact non-sliding $\mathrm{BW\text{-}Peb}(\Pi_h)$ for $h = 0, 1, 2, 3$ and verifies the induced embedding of $\Pi_{p-2}$ inside a height-$2p$ spiral-mesh band (every non-base vertex has identical predecessors in $\Pi$ and $M$, and every base vertex has zero predecessors inside $\Pi$).
5. **Suite 5 (Mechanical Verification of Lemmas 1, 3, 4, 6, and 7):** Tests Lemma 1 (explicitly including diamond overlap $X(e) \cap W(e) \neq \emptyset$), exhaustively verifies Lemmas 3 and 4 over all $2^{15}$ subsets of a $(5 \times 3)$ spiral mesh plus structured subsets of $(10 \times 4)$ and $(7 \times 4)$ meshes, checks Lemma 6 on concrete interleaved side lines, and executes Lemma 7's Local Labelled-to-BW Conversion step-by-step on a trace whose ancestor DAG contains a diamond overlap.
6. **Suite 6 (Refutation of Non-Interleaved $G^*$ Variant):** Mechanically verifies that if the $r$ relays enter $R_i$ consecutively rather than interleaved with $B$, there exists a valid complete $(O(p), 3)$-bounded labelled pebbling (explaining why interleaving is essential).

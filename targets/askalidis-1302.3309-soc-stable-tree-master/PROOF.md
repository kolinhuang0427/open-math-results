# Disproof: `Soc-Stable` Is `NP`-Complete on a Connected Spanning Bipartite Tree (with One-Sided Master List)

This note disproves the **connected-tree** polynomial-time tractability conjecture stated in Section "Conclusions and Future Work" (`conclusion.tex` L7) of Askalidis, Immorlica, and Pountourakis, *"Socially Stable Matchings"*, `arXiv:1302.3309v2` (`DOI: 10.48550/arXiv.1302.3309`):

> "We believe that when the graph is a tree as well as when there is a master preference list in at least one side of the market, the problem becomes polynomial-time solvable."

**Prior-art attribution (`Kwanashie 2015` [5]).** The standalone one-sided master-list conjecture in `conclusion.tex` L7 was **already disproved** by Augustine Kwanashie in his 2015 University of Glasgow PhD thesis [5]: `Thm 5.3.3` (pp. 84–85) and `Thm 5.3.4` (pp. 85–86) prove `COM SMISS` is `NP`-complete with one-sided and even **two-sided** strict master preference lists simultaneously (with a social graph $G$ of maximum degree $1$), and `Thm 5.3.1` (pp. 80–83) proves `COM SMISS` is `NP`-complete with preference lists of length at most $3$ and a disconnected max-degree-$1$ matching (forest) $G$. None of `Thms 5.3.1–5.3.4` makes $G$ a connected spanning tree.

Our self-contained reduction below settles the **connected spanning bipartite tree** case: the decision version of `Soc-Stable` is **`NP`-complete** (and hence finding a maximum-cardinality socially stable matching is **`NP`-hard**, so no polynomial-time algorithm exists unless $\mathrm{P} = \mathrm{NP}$) even when $G$ is a **connected spanning bipartite tree** of diameter at most $4$ every edge of which is mutually acceptable (and, simultaneously, all men's preference lists are induced by a single strict master preference list over $W$).

---

## Theorem

**Theorem.** Define the decision problem `Dec-Soc-Stable`: given a set of men $M$, a set of women $W$, strict preference orders $\{\succ_m\}_{m \in M}$ over $W \cup \{m\}$ and $\{\succ_w\}_{w \in W}$ over $M \cup \{w\}$, a bipartite social graph $G = (M \cup W, E)$, and an integer $k \ge 0$, decide whether there exists a socially stable matching $\mu$ with at least $k$ matched pairs (equivalently, at least $2k$ matched agents).

`Dec-Soc-Stable` is `NP`-complete even on instances satisfying all of the following simultaneously:
1. $|M| = |W| = N$ and $k = N$ (asking for a perfect socially stable matching);
2. $G = (M \cup W, E)$ is a **connected spanning bipartite tree** of diameter at most $4$ (exactly $4$ when the input formula has $n \ge 1$ variables and $m \ge 1$ clauses);
3. every edge $\{m, w\} \in E$ is mutually acceptable ($w \succ_m m$ and $m \succ_w w$), and every agent has at least one acceptable partner;
4. there exists a single strict total order $\succ_{\mathrm{master}}$ on $W$ such that for every man $m \in M$, the restriction of $\succ_m$ to $W$ agrees identically with $\succ_{\mathrm{master}}$ on all acceptable women and on all unacceptable women (with $m$ placed between his acceptable prefix and unacceptable suffix).

In particular, unless $\mathrm{P} = \mathrm{NP}$, `Soc-Stable` admits no polynomial-time algorithm when the social graph $G$ is a connected spanning bipartite tree (even with diameter $4$, mutually acceptable edges, and a one-sided strict master preference list simultaneously; the standalone master-list conjecture and disconnected max-degree-$1$ forest case are already settled by Kwanashie [5]).

*(Remark on complete lists: In `arXiv:1302.3309v2`, `prelim.tex` L3 explicitly allows unacceptable agents, and `nphard.tex` L68–L71 uses incomplete acceptable lists in its hardness proof. If preference lists were required to be complete—i.e., $w \succ_m m$ and $m \succ_w w$ for all $m \in M, w \in W$—then every classical stable matching computed by the Gale–Shapley algorithm [1] matches $\min(|M|, |W|)$ pairs, since an unmatched man and an unmatched woman would otherwise block each other. Because every stable matching is socially stable and no matching has more than $\min(|M|, |W|)$ pairs, complete-list `Soc-Stable` is trivially solvable in polynomial time. Thus incomplete acceptable lists are inherent to `Soc-Stable`.)*

---

## Proof

### 1. Membership in `NP`

Given an instance $(M, W, \{\succ_m\}, \{\succ_w\}, G, k)$ and a candidate matching $\mu$ of size at most $\min(|M|, |W|)$, one checks in polynomial time that:
- $\mu$ is an involution ($\mu(m) = w \iff \mu(w) = m$) mapping $M$ to $W \cup M$ and $W$ to $M \cup W$, with $|\{m \in M : \mu(m) \neq m\}| \ge k$;
- $\mu$ is individually rational ($\mu(a) \succ_a a$ for every $a \in M \cup W$ with $\mu(a) \neq a$); and
- for every edge $\{m, w\} \in E$, we do not have both $w \succ_m \mu(m)$ and $m \succ_w \mu(w)$.

Hence `Dec-Soc-Stable` $\in \mathrm{NP}$.

### 2. Polynomial-Time Reduction from `3-SAT`

We reduce from `3-SAT`, which is `NP`-complete (Cook [2]; Karp [3]). Let $\phi$ be a `3-SAT` instance with variables $x_1, \dots, x_n$ ($n \ge 0$) and clauses $C_1, \dots, C_m$ ($m \ge 0$), where each clause is a disjunction $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ with each literal $\ell_{j,t} \in \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$ (repeated variables or repeated literals within a clause are allowed).

Set $N := 3n + 3m + 2$. We construct an instance $I = (M, W, \{\succ_m\}, \{\succ_w\}, G)$ with $k := N$ as follows.

#### Agents
- **Men** $M := M_1 \cup M_2 \cup \{z_M, z_M'\}$ (pairwise disjoint, $|M| = 3n + 3m + 2 = N$):
  - $M_1 := \{m_{x_i}, m_{\bar{x}_i}, d_i : 1 \le i \le n\}$ (size $3n$),
  - $M_2 := \{m_{j,a}, m_{j,b}, q_j : 1 \le j \le m\}$ (size $3m$),
  - two connector men $z_M, z_M'$.
- **Women** $W := W_1 \cup W_2 \cup \{z_W, z_W'\}$ (pairwise disjoint, $|W| = 3n + 3m + 2 = N$):
  - $W_1 := W_1^{\mathrm{top}} \cup W_1^{\mathrm{bot}}$, where $W_1^{\mathrm{top}} := \{w_{x_i} : 1 \le i \le n\}$ (size $n$) and $W_1^{\mathrm{bot}} := \{w_{x_i}^F, w_{\bar{x}_i}^F : 1 \le i \le n\}$ (size $2n$), so $|W_1| = 3n$,
  - $W_2 := \{w_{j,1}, w_{j,2}, w_{j,3} : 1 \le j \le m\}$ (size $3m$),
  - two connector women $z_W, z_W'$.

#### Master Preference List on $W$
Fix the strict total order $\succ_{\mathrm{master}}$ on $W$ given by
$$z_W' \;\succ_{\mathrm{master}}\; w_{x_1} \succ_{\mathrm{master}} \dots \succ_{\mathrm{master}} w_{x_n} \;\succ_{\mathrm{master}}\; w_{1,1} \succ_{\mathrm{master}} w_{1,2} \succ_{\mathrm{master}} w_{1,3} \succ_{\mathrm{master}} \dots \succ_{\mathrm{master}} w_{m,3} \;\succ_{\mathrm{master}}\; w_{x_1}^F \succ_{\mathrm{master}} w_{\bar{x}_1}^F \succ_{\mathrm{master}} \dots \succ_{\mathrm{master}} w_{x_n}^F \succ_{\mathrm{master}} w_{\bar{x}_n}^F \;\succ_{\mathrm{master}}\; z_W.$$

#### Preference Orders
For each agent $a$, we specify the set $A(a)$ of acceptable agents and the strict order $\succ_a$ on $A(a)$. All remaining agents $b \notin A(a) \cup \{a\}$ are unacceptable ($a \succ_a b$).

- **Men** (each man $m \in M$ ranks $A(m)$ in the order induced by $\succ_{\mathrm{master}}$, then $m$, then $W \setminus A(m)$ in the order induced by $\succ_{\mathrm{master}}$):
  1. For each $i \in \{1, \dots, n\}$ and each literal $\ell \in \{x_i, \bar{x}_i\}$:
     $$A(m_\ell) := \{w_{x_i}\} \cup \{w_{j,t} : 1 \le j \le m,\ 1 \le t \le 3,\ \ell_{j,t} = \ell\} \cup \{w_\ell^F, z_W\}.$$
     Under $\succ_{\mathrm{master}}$, this orders $w_{x_i} \succ_{m_\ell} (\text{all } w_{j,t} \text{ with } \ell_{j,t} = \ell,\text{ lex-increasing in } (j,t)) \succ_{m_\ell} w_\ell^F \succ_{m_\ell} z_W \succ_{m_\ell} m_\ell$.
  2. For each $i \in \{1, \dots, n\}$:
     $$A(d_i) := \{w_{x_i}^F, w_{\bar{x}_i}^F, z_W\}, \qquad w_{x_i}^F \succ_{d_i} w_{\bar{x}_i}^F \succ_{d_i} z_W \succ_{d_i} d_i.$$
  3. For each $j \in \{1, \dots, m\}$ and each $u \in \{m_{j,a}, m_{j,b}, q_j\}$:
     $$A(u) := \{w_{j,1}, w_{j,2}, w_{j,3}, z_W\}, \qquad w_{j,1} \succ_u w_{j,2} \succ_u w_{j,3} \succ_u z_W \succ_u u.$$
  4. $A(z_M) := \{z_W'\} \cup W_1 \cup \{z_W\}$, ordered by $\succ_{\mathrm{master}}$:
     $$z_W' \succ_{z_M} w_{x_1} \succ_{z_M} \dots \succ_{z_M} w_{x_n} \succ_{z_M} w_{x_1}^F \succ_{z_M} w_{\bar{x}_1}^F \succ_{z_M} \dots \succ_{z_M} w_{x_n}^F \succ_{z_M} w_{\bar{x}_n}^F \succ_{z_M} z_W \succ_{z_M} z_M.$$
  5. $A(z_M') := \{z_W\}$, ordered $z_W \succ_{z_M'} z_M'$.

- **Women** (each woman $w \in W$ ranks $A(w)$ as specified, then $w$, then $M \setminus A(w)$ in an arbitrary fixed order):
  1. For each $i \in \{1, \dots, n\}$:
     $$A(w_{x_i}) := \{m_{x_i}, m_{\bar{x}_i}, z_M\}, \qquad m_{x_i} \succ_{w_{x_i}} m_{\bar{x}_i} \succ_{w_{x_i}} z_M \succ_{w_{x_i}} w_{x_i}.$$
  2. For each $i \in \{1, \dots, n\}$ and each literal $\ell \in \{x_i, \bar{x}_i\}$:
     $$A(w_\ell^F) := \{m_\ell, d_i, z_M\}, \qquad m_\ell \succ_{w_\ell^F} d_i \succ_{w_\ell^F} z_M \succ_{w_\ell^F} w_\ell^F.$$
  3. For each $j \in \{1, \dots, m\}$ and each $t \in \{1, 2, 3\}$ with $\ell = \ell_{j,t}$:
     $$A(w_{j,t}) := \{m_{j,a}, m_{j,b}, m_\ell, q_j\}, \qquad m_{j,a} \succ_{w_{j,t}} m_{j,b} \succ_{w_{j,t}} m_\ell \succ_{w_{j,t}} q_j \succ_{w_{j,t}} w_{j,t}.$$
     (The four men are distinct since $m_\ell \in M_1$ while $m_{j,a}, m_{j,b}, q_j \in M_2$.)
  4. $A(z_W') := \{z_M\}$, ordered $z_M \succ_{z_W'} z_W'$.
  5. $A(z_W) := M$, ordered $z_M' \succ_{z_W} (M \setminus \{z_M, z_M'\}\text{ in any fixed order}) \succ_{z_W} z_M \succ_{z_W} z_W$.

Direct inspection verifies that mutual acceptability is symmetric ($w \in A(m) \iff m \in A(w)$ for all $(m, w) \in M \times W$) and that every agent has $A(a) \neq \emptyset$.

#### Social Graph $G = (M \cup W, E)$
Define $E := E_1 \cup E_2 \cup E_3 \cup E_4$, where:
- $E_1 := \{\{m_{\ell_{j,t}}, w_{j,t}\} : 1 \le j \le m,\ 1 \le t \le 3\}$ ($|E_1| = 3m$, all distinct since each $w_{j,t}$ appears once);
- $E_2 := \{\{m, z_W\} : m \in M\}$ ($|E_2| = N = 3n + 3m + 2$);
- $E_3 := \{\{z_M, w\} : w \in W_1\}$ ($|E_3| = 3n$);
- $E_4 := \{\{z_M, z_W'\}\}$ ($|E_4| = 1$).

The sets $E_1, E_2, E_3, E_4$ lie in $(M_1 \times W_2)$, $(M \times \{z_W\})$, $(\{z_M\} \times W_1)$, and $(\{z_M\} \times \{z_W'\})$, respectively. Because $W_1, W_2, \{z_W\}, \{z_W'\}$ are pairwise disjoint, $E_1, E_2, E_3, E_4$ are pairwise disjoint. Therefore:
- $G$ is a simple bipartite graph on $(M, W)$ with $|V(G)| = 2N = 6n + 6m + 4$ and
  $$|E| = 3m + (3n + 3m + 2) + 3n + 1 = 6n + 6m + 3 = |V(G)| - 1.$$
- $G$ is connected: every $m \in M$ is adjacent to $z_W$ (via $E_2$, distance $1$); $z_W'$ and every $w \in W_1$ are adjacent to $z_M$ (via $E_4, E_3$, distance $2$ from $z_W$); and every $w_{j,t} \in W_2$ is adjacent to $m_{\ell_{j,t}} \in M_1$ (via $E_1$, distance $2$ from $z_W$).
- Hence $G$ is a **tree** of diameter at most $4$. When $n \ge 1$ and $m \ge 1$, the path $w_{1,1} - m_{\ell_{1,1}} - z_W - z_M - w_{x_1}$ has length $4$, so the diameter is exactly $4$.
- Every edge in $E$ is mutually acceptable:
  - for $\{m_{\ell_{j,t}}, w_{j,t}\} \in E_1$: $w_{j,t} \in A(m_{\ell_{j,t}})$ and $m_{\ell_{j,t}} \in A(w_{j,t})$;
  - for $\{m, z_W\} \in E_2$: $z_W \in A(m)$ for all $m \in M$ and $A(z_W) = M$;
  - for $\{z_M, w\} \in E_3$: $W_1 \subseteq A(z_M)$ and $z_M \in A(w)$ for all $w \in W_1$;
  - for $\{z_M, z_W'\} \in E_4$: $z_W' \in A(z_M)$ and $z_M \in A(z_W')$.

The construction clearly runs in polynomial time: $|M| = |W| = 3n + 3m + 2$, and all preference lists have length $N + 1$.

---

### 3. Correctness

We prove that $\phi$ is satisfiable if and only if $I$ admits a socially stable matching $\mu$ with $N$ matched pairs (equivalently, $2N$ matched agents).

#### Forward Direction ($\phi$ satisfiable $\implies$ socially stable matching of $N$ pairs)
Let $\tau : \{x_1, \dots, x_n\} \to \{0, 1\}$ be a satisfying assignment for $\phi$ (extending to negated literals by $\tau(\bar{x}_i) = 1 - \tau(x_i)$). Define a matching $\mu$ by:
- Connector pairs: $\{z_M, z_W'\}$ and $\{z_M', z_W\}$ ($2$ pairs).
- For each variable $i \in \{1, \dots, n\}$ ($3$ pairs each, $3n$ total):
  - if $\tau(x_i) = 1$: $\{m_{x_i}, w_{x_i}\}$, $\{d_i, w_{x_i}^F\}$, $\{m_{\bar{x}_i}, w_{\bar{x}_i}^F\}$;
  - if $\tau(x_i) = 0$: $\{m_{\bar{x}_i}, w_{x_i}\}$, $\{d_i, w_{\bar{x}_i}^F\}$, $\{m_{x_i}, w_{x_i}^F\}$.
- For each clause $j \in \{1, \dots, m\}$ ($3$ pairs each, $3m$ total): pick $t^* \in \{1, 2, 3\}$ such that $\tau(\ell_{j,t^*}) = 1$, and let $\{t_1, t_2\} = \{1, 2, 3\} \setminus \{t^*\}$. Match $\{q_j, w_{j,t^*}\}$, $\{m_{j,a}, w_{j,t_1}\}$, and $\{m_{j,b}, w_{j,t_2}\}$.

Clearly $\mu$ is a valid matching covering all $N = 3n + 3m + 2$ men and all $N$ women. Every matched pair is mutually acceptable, so $\mu$ is individually rational.

We verify that no edge $e \in E = E_1 \cup E_2 \cup E_3 \cup E_4$ is a social blocking pair for $\mu$:
- $e = \{z_M, z_W'\} \in E_4$: already in $\mu$.
- $e = \{z_M, w\} \in E_3$ ($w \in W_1$): $\mu(z_M) = z_W'$, which is the unique top element of $\succ_{\mathrm{master}}$ and hence satisfies $z_W' \succ_{z_M} w$. So $e$ does not block.
- $e = \{m, z_W\} \in E_2$ ($m \in M$): if $m = z_M'$, then $e \in \mu$; otherwise $\mu(z_W) = z_M' \succ_{z_W} m$ since $z_M'$ is the top element of $\succ_{z_W}$. So $e$ does not block.
- $e = \{m_\ell, w_{j,t}\} \in E_1$ (where $\ell = \ell_{j,t}$ and $\ell \in \{x_i, \bar{x}_i\}$):
  - If $t \neq t^*$ (for clause $C_j$), then $\mu(w_{j,t}) \in \{m_{j,a}, m_{j,b}\}$, and $w_{j,t}$ strictly prefers both $m_{j,a}$ and $m_{j,b}$ to $m_\ell$. So $e$ does not block.
  - If $t = t^*$, then $\tau(\ell) = 1$, so by construction $\mu(m_\ell) = w_{x_i}$. Since $w_{x_i} \succ_{m_\ell} w_{j,t}$, $e$ does not block.

Thus $\mu$ is socially stable and has $N$ matched pairs ($2N$ matched agents).

#### Backward Direction (socially stable matching of $N$ pairs $\implies$ $\phi$ satisfiable)
Let $\mu$ be any socially stable matching of $I$ with $N$ matched pairs. Since $|M| = |W| = N$, $\mu$ is a bijection from $M$ to $W$, and by individual rationality, $\mu(m) \in A(m)$ (equivalently $m \in A(\mu(m))$) for every $m \in M$.

1. **Connector pairs are forced.** Since $A(z_W') = \{z_M\}$ and $z_W'$ is matched, $\mu(z_W') = z_M$. Since $A(z_M') = \{z_W\}$ and $z_M'$ is matched, $\mu(z_M') = z_W$.

2. **Block separation ($M_1 \leftrightarrow W_1$ and $M_2 \leftrightarrow W_2$).** For every woman $w \in W_1$, we have $A(w) \subseteq M_1 \cup \{z_M\}$. Since $\mu(z_M) = z_W' \notin W_1$, every woman $w \in W_1$ must be matched to a man in $M_1$. Because $|W_1| = |M_1| = 3n$ and $\mu$ is a bijection, $\mu$ restricts to a bijection between $M_1$ and $W_1$. In particular, **no literal man $m_\ell \in M_1$ is matched to any clause woman $w_{j,t} \in W_2$**. Consequently, $\mu$ also restricts to a bijection between $M_2$ and $W_2$.

3. **Variable consistency.** Fix $i \in \{1, \dots, n\}$. Since $\mu(w_{x_i}) \in A(w_{x_i}) \cap M_1 = \{m_{x_i}, m_{\bar{x}_i}\}$, exactly one of $m_{x_i}, m_{\bar{x}_i}$ is matched to $w_{x_i}$. Define $\tau(x_i) := 1$ if $\mu(m_{x_i}) = w_{x_i}$, and $\tau(x_i) := 0$ if $\mu(m_{\bar{x}_i}) = w_{x_i}$.
   - For the unique literal $\ell \in \{x_i, \bar{x}_i\}$ with $\tau(\ell) = 0$, we have $\mu(m_\ell) \in A(m_\ell) \cap W_1 = \{w_{x_i}, w_\ell^F\}$ and $\mu(m_\ell) \neq w_{x_i}$, so **$\mu(m_\ell) = w_\ell^F$**.
   - (For completeness, the remaining woman $w_{\bar{\ell}}^F$ must match to $d_i$, since $A(w_{\bar{\ell}}^F) \cap M_1 = \{m_{\bar{\ell}}, d_i\}$ and $\mu(m_{\bar{\ell}}) = w_{x_i}$.)

4. **Every clause is satisfied.** Fix any clause $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ ($1 \le j \le m$). Since $\mu$ restricts to a bijection between $M_2$ and $W_2$, and $A(q_j) \cap W_2 = \{w_{j,1}, w_{j,2}, w_{j,3}\}$, there is a unique index $t^* \in \{1, 2, 3\}$ such that $\mu(q_j) = w_{j,t^*}$. Let $\ell := \ell_{j,t^*}$, and let $i \in \{1, \dots, n\}$ be the variable of $\ell$ (so $\ell \in \{x_i, \bar{x}_i\}$).

   Suppose for contradiction that $\tau(\ell) = 0$. Then by Step 3, $\mu(m_\ell) = w_\ell^F$. Now consider the social edge $e = \{m_\ell, w_{j,t^*}\} \in E_1 \subseteq E$:
   - $m_\ell$ strictly prefers $w_{j,t^*}$ to $\mu(m_\ell) = w_\ell^F$ (since $w_{j,t^*} \succ_{\mathrm{master}} w_\ell^F$ and $\ell_{j,t^*} = \ell$ gives $w_{j,t^*} \in A(m_\ell)$);
   - $w_{j,t^*}$ strictly prefers $m_\ell$ to $\mu(w_{j,t^*}) = q_j$ (by definition of $\succ_{w_{j,t^*}}$).

   Thus $\{m_\ell, w_{j,t^*}\}$ is a social blocking pair for $\mu$, contradicting social stability. Therefore $\tau(\ell_{j,t^*}) = 1$, so $\tau$ satisfies clause $C_j$.

As this holds for every $j \in \{1, \dots, m\}$, $\tau$ satisfies $\phi$. $\square$

---

## References

1. D. Gale and L. S. Shapley, *"College Admissions and the Stability of Marriage"*, *The American Mathematical Monthly* **69**(1):9–15 (1962), `doi:10.1080/00029890.1962.11989827`.
2. S. A. Cook, *"The complexity of theorem-proving procedures"*, *Proceedings of STOC 1971*, pp. 151–158, `doi:10.1145/800157.805047`.
3. R. M. Karp, *"Reducibility among Combinatorial Problems"*, in *Complexity of Computer Computations* (1972), pp. 85–103, `doi:10.1007/978-1-4684-2001-2_9`.
4. G. Askalidis, N. Immorlica, and E. Pountourakis, *"Socially Stable Matchings"*, `arXiv:1302.3309v2` (2013), `doi:10.48550/arXiv.1302.3309`.
5. A. Kwanashie, *"Efficient algorithms for optimal matching problems under preferences"*, PhD Thesis, School of Computing Science, University of Glasgow (2015), `https://theses.gla.ac.uk/6706/` (`S2 CorpusId:123930371`).

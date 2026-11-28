# Proof: `XNLP`-Hardness and `XNLP`-Completeness of $\mathrm{Concave Run Budget}$ Parameterized by Restart Width (`arXiv:2611.31310v1` §10 `Classes`)

We resolve the open problem **Classes** in Section 10 (`sec:open`, `concave-run-tariffs.tex` line 863) of Dehouche (`arXiv:2611.31310v1`), showing that $\mathrm{Concave Run Budget}$ parameterized by restart width $\wr$ (and live width $\wl$) **lies strictly above $\mathrm{W}[1]$** (unless the $\mathrm{W}$-hierarchy collapses):

1. **Theorem 1 ($\mathrm{XNLP}$-hardness / $\mathrm{W}[t]$-hardness for all $t \ge 1$):** For *every* fixed tariff $f$ with $L_f > 0$, $\mathrm{Concave Run Budget}$ parameterized by $\wr$ (and also by $\wl$) is $\mathrm{XNLP}$-hard under parameterized polynomial-time ($\mathrm{FPT}$) reductions — and therefore **$\mathrm{W}[t]$-hard for every $t \ge 1$** — already on simple planar bipartite DAGs of maximum degree $3$ and treewidth at most $2$ in which all source-to-target paths have equal length, with $\wr \le \wl \le 4k + 1$. Since every level $\mathrm{W}[t]$ of the $\mathrm{W}$-hierarchy is closed under $\mathrm{FPT}$ reductions and $\mathrm{pl} \subseteq \mathrm{FPT}$, this rules out membership in $\mathrm{W}[1]$ (or $\mathrm{W}[t]$ for any fixed $t \ge 1$) unless $\mathrm{W}[t] = \mathrm{XNLP}$.
2. **Theorem 2 ($\mathrm{XNLP}$-completeness on logspace-computable polynomial grids):** For every fixed tariff $f$ on a polynomial grid ($D_f(T) \le T^c$ for a constant $c$) with $L_f > 0$ whose marginals $\Delta_j$ and a polynomial common denominator $D(T) \le T^c$ are computable in $O(\log T)$ space, and whose $2$-strict code of Lemma 4.3 (`lem:codes`) has polynomial size $r_z = \poly(z)$ and is computable in $O(\log z)$ space — in particular, for $F$ and every $G_\alpha$ (fixed integer $\alpha \ge 1$) of Proposition 6.1 (`prop:FG`) — $\mathrm{Concave Run Budget}$ parameterized by $\wr$ (and by $\wl$) is **$\mathrm{XNLP}$-complete** under parameterized logspace ($\mathrm{pl}$) reductions.
3. **Consequence for $\mathrm{W}[\mathrm{P}]$:** Because $\mathrm{XNLP}$ contains $\bigcup_{t \ge 1}\mathrm{W}[t]$ and $\mathrm{XNLP}$-complete problems are the canonical linear-width problems conjectured to lie outside $\mathrm{W}[\mathrm{P}]$, membership of $\mathrm{Concave Run Budget}$ (for $F$ or $G_\alpha$, parameterized by $\wr$) in $\mathrm{W}[\mathrm{P}]$ would imply $\mathrm{XNLP} \subseteq \mathrm{W}[\mathrm{P}]$.

---

## 1. Preliminaries: $\mathrm{XNLP}$ and $\mathrm{Chained Multicolored Clique}$

By Bodlaender, Groenland, Jacob, Jaffke, and Lima (*XNLP-completeness for Parameterized Problems on Graphs with a Linear Structure*, STACS 2022 / *Algorithmica* 2024, arXiv:2112.04930), $\mathrm{XNLP}$ is the class of parameterized problems $(x, k)$ decidable by a nondeterministic Turing machine in time $g(k)\poly(|x|)$ and space $g(k)\log|x|$ for some computable function $g$. Under parameterized logspace ($\mathrm{pl}$) reductions (or $\mathrm{FPT}$ reductions for $\mathrm{W}[t]$-hardness), every problem in $\mathrm{W}[t]$ ($t \ge 1$) reduces to any $\mathrm{XNLP}$-complete problem ($\bigcup_{t \ge 1}\mathrm{W}[t] \subseteq \mathrm{XNLP}$).

In particular, $\mathrm{Chained Multicolored Clique}$ (`CMC`), parameterized by the slice width $k \ge 2$, is $\mathrm{XNLP}$-complete:
- **Input:** Integers $m \ge 1$, $k \ge 2$, and a graph $H$ whose vertex set is partitioned into $m$ slices $V^{(1)}, \dots, V^{(m)}$, each partitioned into $k$ color classes $V^{(t)} = V_{t,1} \sqcup \dots \sqcup V_{t,k}$ with $|V_{t,i}| = z_{t,i}$, together with:
  - intra-slice edge sets $E^{(t)}_{i,j} \subseteq V_{t,i} \times V_{t,j}$ ($t \in [m]$, $1 \le i < j \le k$), and
  - inter-slice edge sets $E^{(t, t+1)}_{i,j} \subseteq V_{t,i} \times V_{t+1,j}$ ($t \in [m-1]$, $1 \le i, j \le k$).
- **Question:** Are there vertices $v_{t,i} \in V_{t,i}$ ($t \in [m]$, $i \in [k]$) such that $v_{t,i} v_{t,j} \in E^{(t)}_{i,j}$ for all $t \in [m], i < j$, and $v_{t,i} v_{t+1,j} \in E^{(t,t+1)}_{i,j}$ for all $t \in [m-1], 1 \le i, j \le k$?

---

## 2. Proof of Theorem 1 ($\mathrm{XNLP}$-Hardness for Every Tariff with $L_f > 0$)

Let $f$ be any fixed tariff with $L_f > 0$. Given an instance $(H, m, k)$ of $\mathrm{Chained Multicolored Clique}$, set $z := \max\bigl(\{2\} \cup \{z_{t,i}\}\bigr)$. If any $V_{t,i}$, $E^{(t)}_{i,j}$, or $E^{(t,t+1)}_{i,j}$ is empty, output the single-edge $s$--$t$ graph with budget $0$ (trivially a no-instance since $L_f > 0 \implies f(1) > 0$, with $\wl = \wr = 0$). Otherwise assume all these sets are nonempty.

**Code.** By Lemma 4.3 (`lem:codes`, `L381`), compute in time $\poly(z)$ a $2$-strict code $r_1 < \dots < r_z$ of size $U := r_z \le c(2z)^e$. By `lem:gap` (`L351`) and `(eq:EK)` (`L377`), for all $x, y \in \{1, \dots, z\}$,
$$\gamma(x, y) := 2 f(r_x + r_y) - f(2r_x) - f(2r_y) \ge 0, \qquad \gamma(x, y) = 0 \iff x = y.$$

**Gadget chain ordering.** We build a chain of selection gadgets (`lem:select`, `L410`) ordered slice by slice as:
$$\underbrace{\mathcal{V}_{1,1}, \dots, \mathcal{V}_{1,k}, \mathcal{E}^{(1)}_{1,2}, \dots, \mathcal{E}^{(1)}_{k-1,k}}_{\text{Slice } 1},\ \underbrace{\mathcal{E}^{(1,2)}_{1,1}, \dots, \mathcal{E}^{(1,2)}_{k,k}}_{\text{Bridge }(1,2)},\ \underbrace{\mathcal{V}_{2,1}, \dots, \mathcal{V}_{2,k}, \mathcal{E}^{(2)}_{1,2}, \dots, \mathcal{E}^{(2)}_{k-1,k}}_{\text{Slice } 2},\ \dots,\ \text{Slice } m.$$
Consecutive gadgets are joined by a fresh-labelled bridge edge (`L417`). Each slice-color pair $(t, i)$ ($t \in [m]$, $i \in [k]$) is *involved* in:
- $\mathcal{V}_{t, i}$ ($1$ gadget),
- $\mathcal{E}^{(t)}_{i,j}$ for $j \ne i$ ($k - 1$ intra-slice gadgets),
- $\mathcal{E}^{(t-1, t)}_{j, i}$ for $1 \le j \le k$ if $t > 1$ ($k$ backward inter-slice gadgets), and
- $\mathcal{E}^{(t, t+1)}_{i, j}$ for $1 \le j \le k$ if $t < m$ ($k$ forward inter-slice gadgets).

Let $p_{t,i}$ denote the number of gadgets involving $(t, i)$ ($p_{t,i} = k$ if $m=1$; $p_{t,i} = 2k$ if $m \ge 2$ and $t \in \{1, m\}$; $p_{t,i} = 3k$ if $1 < t < m$), and number those gadgets in chain order as positions $1, \dots, p_{t,i}$.

**Labels, parts, and modules.** For each $(t, i)$ and each check index $s \in \{1, \dots, p_{t,i}-1\}$, create two check labels $a_{t,i,s}, a'_{t,i,s}$. Using normalized blocks $\blk(\cdot)$ (`lem:block`, `L401`), define the part $Q_{t,i,s}(x)$ of length $4U(z+1)$ identically to `thm:hard` (`L466–470`):
$$Q_{t,i,s}(x) := \blk(a_{t,i,s}, r_x, U)\;\blk(a'_{t,i,s}, r_x, U)\;\blk(p_1, \rho_1, 2U)\cdots \blk(p_z, \rho_z, 2U), \qquad \rho_y = \begin{cases} 2r_y & y \ne x,\\ 1 & y = x,\end{cases}$$
where $p_1, \dots, p_z$ and all fresh symbols inside blocks are private to that copy of $Q_{t,i,s}(x)$. By `(eq:part)` (`L473`), its private and fresh labels contribute $A - f(2r_x)$ where $A := \sum_{y=1}^z f(2r_y) + \bigl(2U(z+1)+1\bigr)f(1)$. Define the module at position $s \in \{1, \dots, p_{t,i}\}$ by
$$M_{t,i,s}(x) := Q_{t,i,s-1}(x)\, Q_{t,i,s}(x),$$
with $Q_{t,i,0} = Q_{t,i,p_{t,i}} = \varepsilon$ (empty word). Note the length of $M_{t,i,s}(x)$ depends only on $s$ (and whether $s \in \{1, p_{t,i}\}$). Set the payloads:
- in $\mathcal{V}_{t,i}$ (position $s$ for $(t,i)$): the words $M_{t,i,s}(x)$ for all $x \in \{1, \dots, z_{t,i}\}$;
- in $\mathcal{E}^{(t)}_{i,j}$ (positions $s, s'$ for $(t,i)$ and $(t,j)$): the words $M_{t,i,s}(x)\, M_{t,j,s'}(y)$ for all edges $v_{t,i,x} v_{t,j,y} \in E^{(t)}_{i,j}$;
- in $\mathcal{E}^{(t,t+1)}_{i,j}$ (positions $s, s'$ for $(t,i)$ and $(t+1,j)$): the words $M_{t,i,s}(x)\, M_{t+1,j,s'}(y)$ for all edges $v_{t,i,x} v_{t+1,j,y} \in E^{(t,t+1)}_{i,j}$.

Every $s$--$t$ path traverses the same number $g$ of fresh selector and bridge edges. Set
$$P_{\mathrm{tot}} := \sum_{t=1}^m \sum_{i=1}^k (p_{t,i} - 1), \qquad B_0 := 2 P_{\mathrm{tot}}\, A + g\, f(1).$$

**Correctness.** Every $s$--$t$ path $P$ chooses one word per gadget, inducing an index $x_{t,i,s}$ at position $s$ of slice-color $(t, i)$ ($1 \le s \le p_{t,i}$). No two runs of any check label $a_{t,i,s}$ or $a'_{t,i,s}$ can merge across blocks (every block begins either at $s$ or immediately after a fresh label). Each check pair $\{a_{t,i,s}, a'_{t,i,s}\}$ occurs only in position $s$ (contributing $r_{x_{t,i,s}}$ runs and private cost $A - f(2r_{x_{t,i,s}})$) and position $s+1$ (contributing $r_{x_{t,i,s+1}}$ runs and private cost $A - f(2r_{x_{t,i,s+1}})$). Summing over all $P_{\mathrm{tot}}$ checks yields
$$\Phi(P) = B_0 + \sum_{t=1}^m \sum_{i=1}^k \sum_{s=1}^{p_{t,i}-1} \gamma(x_{t,i,s}, x_{t,i,s+1}) \ge B_0,$$
with $\Phi(P) = B_0$ if and only if $x_{t,i,1} = \dots = x_{t,i,p_{t,i}}$ for every $(t, i)$, i.e., the chosen vertices $\{v_{t,i,x_{t,i,1}}\}_{t,i}$ satisfy every intra-slice edge set $E^{(t)}_{i,j}$ and every inter-slice edge set $E^{(t,t+1)}_{i,j}$.

**Width and graph-class bounds.** Because `lem:select` builds a chain of planar bipartite series-parallel gadgets of maximum degree $3$ and uniform word length inside each gadget, the constructed DAG $G$ is simple, planar, bipartite, of maximum degree $3$, treewidth at most $2$, and uniform path length.

To bound $\wl$ (and hence $\wr \le \wl$), fix any vertex $v$ of $G$:
1. For any fixed $(t, i)$, all gadgets involving $(t, i)$ lie inside `Bridge(t-1, t)`, `Slice t`, and `Bridge(t, t+1)`. Consequently, at any vertex $v$ inside `Slice t`, only slice-$t$ check labels can be live; at any vertex $v$ inside `Bridge(t, t+1)` (or its boundary bridge edges), only slice-$t$ and slice-$(t+1)$ check labels can be live. Thus at most $2k$ slice-color pairs $(t, i)$ have any live check labels at $v$.
2. For each active $(t, i)$, write its involved gadgets in chain order as $\mathcal{G}_{j_1}, \dots, \mathcal{G}_{j_{p_{t,i}}}$. By the exact monotonicity argument of `thm:hard` (`L499–538`):
   - outside any gadget involving $(t, i)$, if $s$ involved gadgets precede $v$, only $\{a_{t,i,s}, a'_{t,i,s}\}$ can be live at $v$ ($\le 2$ labels);
   - inside the $s$-th involved gadget $\mathcal{G}_{j_s}$, all occurrences of $C_{s-1} = \{a_{t,i,s-1}, a'_{t,i,s-1}\}$ precede all occurrences of $C_s = \{a_{t,i,s}, a'_{t,i,s}\}$ on every payload path (via $Q_{t,i,s-1} Q_{t,i,s}$), so at least one of $C_{s-1} \cap \Gamma(v)$ or $C_s \cap \Pi(v)$ is empty ($\le 2$ live check labels).
3. Fresh labels are never live, and private labels have pairwise disjoint interior block intervals, so at most $1$ private label is live at $v$.

Therefore $\wr \le \wl \le 2(2k) + 1 = 4k + 1$, independent of $m$ and $z$.

**Complexity.** Since $z, U = O((N_{\mathrm{in}})^{O(1)})$ and there are $O(m k^2)$ gadgets each of size $O(z^2 U (z + 1))$, the constructed instance has size polynomial in the input size $N_{\mathrm{in}}$ and is constructed in polynomial time. Because $\mathrm{Chained Multicolored Clique}$ parameterized by $k$ is $\mathrm{XNLP}$-complete (under $\mathrm{pl}$-reductions, and $\mathrm{pl} \subseteq \mathrm{FPT}$), Theorem 1 gives an $\mathrm{FPT}$ reduction from every problem in $\mathrm{XNLP}$ (and hence from every problem in $\mathrm{W}[t]$ for all $t \ge 1$). Consequently, $\mathrm{Concave Run Budget}$ parameterized by $\wr$ (and by $\wl$) is $\mathrm{XNLP}$-hard under $\mathrm{FPT}$ reductions and $\mathrm{W}[t]$-hard for every $t \ge 1$, excluding membership in $\mathrm{W}[t]$ unless $\mathrm{W}[t] = \mathrm{XNLP}$. $\square$

---

## 3. Proof of Theorem 2 ($\mathrm{XNLP}$-Completeness on Logspace-Computable Polynomial Grids)

**Theorem 2.** *Let $f$ be a fixed tariff on a polynomial grid with $L_f > 0$ that is logspace-computable in the following sense: there exist a constant $c \ge 1$ and an $O(\log T)$-space algorithm which, given integers $1 \le j \le T$ in binary, outputs a common denominator $D(T) \in \mathbb{Z}_{\ge 1}$ with $D(T) \le T^c$ and $f(0), \dots, f(T) \in \frac{1}{D(T)}\mathbb{Z}$, together with the integer numerator $D(T)\Delta_j$. Then:*
1. *$\mathrm{Concave Run Budget}$ parameterized by $\wr$ (and by $\wl$) belongs to $\mathrm{XNLP}$.*
2. *If in addition $f$ admits a polynomial-size $2$-strict code $r_1 < \dots < r_z$ with $r_z = \poly(z)$ computable in $O(\log z)$ space (in particular, for $F$ with $r_x = x$ and every fixed integer $\alpha \ge 1$ tariff $G_\alpha$ with $r_x = x^\alpha$ from Proposition 6.1, `prop:FG`), then $\mathrm{Concave Run Budget}$ parameterized by $\wr$ (and by $\wl$) is $\mathrm{XNLP}$-complete under parameterized logspace ($\mathrm{pl}$) reductions.*

*Proof.*
**(1) Membership in $\mathrm{XNLP}$.** Let $(G, B)$ be an instance of input size $N$, with $n = |V(G)| \le N$, rational budget $B = p/q$ ($p \in \Z_{\ge 0},\ q \in \Z_{>0}$ in binary), and restart width $\wr$. Since $G$ is a DAG, every $s$--$t$ path has at most $T' := n - 1 \le N$ edges (and every label run has length at most $T'$). Using the deterministic horizon upper bound $T'$ (which requires no shortest/longest-path computation; alternatively, exact maximum $s$--$t$ path length $T$ is computable in $\mathrm{NL} \cap \mathrm{coNL}$ via Immerman–Szelepcsényi), the $O(\log T')$-space evaluator for $f$ computes in $O(\log N)$ space the common denominator $D := D(T') \le (T')^c \le N^c$ and, for any $1 \le j \le T'$, the nonnegative integer rates $\tilde{\lambda}_j := D \Delta_j$, integer values $D f(j) = \sum_{i=1}^j \tilde{\lambda}_i$ (iterated integer addition in $\mathrm{L}$), and plan set-up fees $\tilde{\beta}_j := D f(j) - j \tilde{\lambda}_j \ge 0$, all bounded by $T' D f(1) = T' \tilde{\lambda}_1 = \poly(N)$ (and fitting in $O(\log N)$ bits). Notice that restricting delayed-commitment plans to $j \in \{1, \dots, T'\}$ is exact because no $s$--$t$ path in $G$ has more than $T'$ edges.

Every $s$--$t$ path $P$ has total charge $\Phi(P) \le T' f(1)$ (paying at most $f(1)$ per edge). Because binary integer multiplication and comparison are computable in deterministic logspace $\mathrm{L}$, we can test upfront in $\mathrm{L}$ whether $B \ge T' f(1)$, i.e., whether $D \cdot p \ge q \cdot (T' \tilde{\lambda}_1)$:
- If $D p \ge q (T' \tilde{\lambda}_1)$, every $s$--$t$ path is feasible, so deciding whether a feasible path exists reduces to $s \rightsquigarrow t$ reachability in $\mathrm{NL} \subseteq \mathrm{XNLP}$.
- Otherwise $B < T' f(1)$, so $\tilde{B} := \lfloor D B \rfloor = \lfloor D p / q \rfloor$ is a nonnegative integer strictly smaller than $T' D f(1) = \poly(N)$ (even if $p, q$ themselves have $\Omega(N)$ bits). Since $0 \le \tilde{B} < T' \tilde{\lambda}_1 = \poly(N)$, the unique integer $k \in \{0, \dots, T' \tilde{\lambda}_1 - 1\}$ satisfying $k \cdot q \le D \cdot p < (k + 1) \cdot q$ is found in $O(\log N)$ space (trying candidates $k$ in order and testing $k q \le D p$ in deterministic logspace $\mathrm{L}$). Any edge charge $\Phi(P) \in \frac{1}{D}\Z$ satisfies $\Phi(P) \le B \iff D \Phi(P) \le \tilde{B}$. By Lemma 3.1 (`lem:delayed`) and Theorem 3.2 (`thm:plans`, `L301–312`), a path $P$ satisfies $\Phi(P) \le B$ if and only if some sequence of delayed-commitment plan choices $j \in \{1, \dots, T'\}$ along $P$ achieves total scaled integer payment at most $\tilde{B}$.

A nondeterministic Turing machine guesses a path $P$ from $s$ to $t$ and plan commitments edge-by-edge while storing only:
- the current vertex $v \in V(G)$ and previous edge label $\last \in \lab(G) \cup \{\star\}$ ($O(\log N)$ bits),
- the compressed state map $\sigma \colon \Lr(v) \to \{\bot, 1, \dots, T'\}$ ($O(\wr \log N)$ bits), and
- the running scaled integer payment $S \in \{0, \dots, \tilde{B}\}$ ($O(\log N)$ bits).

At each step out of $v$:
1. By **Lemma 2.3(ii) (`lem:restart`, `L180–196`)**, for any vertex $u \in V(G)$ and label $c \in \lab(G)$, membership $c \in \Lr(u)$ is a Boolean combination of DAG reachability predicates ($A_c(u)$, $c \in \Gamma(u)$, $c \in \Pi(u)$, $Z_c(u)$), each decidable in $\mathrm{NL}$. By the **Immerman–Szelepcsényi Theorem** ($\mathrm{NL} = \mathrm{coNL}$), both $c \in \Lr(u)$ and $c \notin \Lr(u)$ are decidable in $\mathrm{NL} \cap \mathrm{coNL}$ using $O(\log N)$ nondeterministic workspace with zero false guesses.
2. Thus, across each edge $e = (v, u)$ with label $c$, the machine guesses $u$ and performs the projection update of **Lemma 2.4 (`lem:projection`, `L201–211`)**:
   - Let $\bar{\sigma}(d) := \sigma(d)$ if $d \in \Lr(v)$ and $\bar{\sigma}(d) := \bot$ otherwise.
   - Compute the edge payment $\Delta S$ and the **post-edge** state map $\widehat{\sigma}$: if $c = \last$, set $\Delta S := 0$ and $\widehat{\sigma} := \bar{\sigma}$; if $c \ne \last$ and $\bar{\sigma}(c) = \bot$, either remain in $\bot$ setting $\Delta S := D f(1) = \tilde{\lambda}_1$ and $\widehat{\sigma} := \bar{\sigma}$, or nondeterministically commit to a plan $j \in \{1, \dots, T'\}$ setting $\Delta S := \tilde{\beta}_j + \tilde{\lambda}_j$ and $\widehat{\sigma}(c) := j$ (with $\widehat{\sigma}(d) := \bar{\sigma}(d)$ for $d \ne c$); if $c \ne \last$ and $\bar{\sigma}(c) = j \in \{1, \dots, T'\}$, set $\Delta S := \tilde{\lambda}_j$ and $\widehat{\sigma} := \bar{\sigma}$.
   - Update $S \leftarrow S + \Delta S$, $\last \leftarrow c$, $v \leftarrow u$, and project onto $\Lr(u)$ by iterating over $d \in \lab(G)$ and invoking the $\mathrm{NL} \cap \mathrm{coNL}$ oracle for $d \in \Lr(u)$, storing $\widehat{\sigma}|_{\Lr(u)}$ (i.e., retaining $\widehat{\sigma}(d)$ for $d \in \Lr(u) \cap (\Lr(v) \cup \{c\})$, initializing $\bot$ only for $d \in \Lr(u) \setminus (\Lr(v) \cup \{c\})$, and dropping $d \notin \Lr(u)$) within $O(\wr \log N)$ bits.
   - Reject if $S > \tilde{B}$, and accept upon reaching $t$ with $S \le \tilde{B}$.

Total running time is $\poly(N)$ and workspace is $O((\wr + 1)\log N)$, so the problem lies in $\mathrm{XNLP}$.

**(2) $\mathrm{pl}$-Reduction for $F$ and $G_\alpha$.** Suppose $f$ satisfies the logspace-computable polynomial-grid hypothesis and admits a polynomial-size $2$-strict code $r_1 < \dots < r_z$ with $r_z = \poly(z)$ computable in $O(\log z)$ space. Specifically, Proposition 6.1 (`prop:FG`) tariffs $F$ and $G_\alpha$ (for any fixed integer $\alpha \ge 1$) satisfy both hypotheses:
- For $F$: given $T \ge 1$ in binary, $u(T) = 2^{\lfloor \log_2 T \rfloor}$ is determined by the bit-length of $T$ in $O(\log T)$ space, giving $D_F(T) := 2 u(T)^2 \le 2T^2$, integer numerator $D_F(T)\Delta^F_j = (3u(j) - j)\bigl(u(T)/u(j)\bigr)^2 \in \mathbb{Z}$ for $1 \le j \le T$ in $O(\log T)$ space, and iterated sum $D_F(T)F(j)$ in $O(\log T)$ space; its $2$-strict code $r_x = x$ satisfies $r_z = z = \poly(z)$ in $O(\log z)$ space.
- For $G_\alpha$ (fixed integer $\alpha \ge 1$): given $1 \le j \le T$, $s(j) := \lceil j^{1/\alpha} \rceil \in \{1, \dots, j\}$ is the unique integer with $(s-1)^\alpha < j \le s^\alpha$, computable in $O(\log T)$ space via binary search on $\{1, \dots, T\}$; hence $D_{G_\alpha}(T) := 2 u(s(T))^2 \le 8 T^{2/\alpha}$ and $D_{G_\alpha}(T)\Delta^{G_\alpha}_j = D_{G_\alpha}(T)\Delta^F_{s(j)}$ (plus iterated sums $D_{G_\alpha}(T) G_\alpha(j)$) are computable in $O(\log T)$ space, and its $2$-strict code $r_x = x^\alpha$ satisfies $r_z = z^\alpha = \poly(z)$ in $O(\log z)$ space.

With $U = r_z = \poly(z) = \poly(N_{\mathrm{in}})$ and $D(2U) \le (2U)^c = \poly(N_{\mathrm{in}})$, every gadget vertex, edge, label, and $D(2U)$-scaled numerator of $f(r_x)$, $f(2r_x)$, $f(1)$, and $B_0$ fits in $O(\log N_{\mathrm{in}})$ bits and is generated locally via bounded counters and iterated integer addition in $O(\log N_{\mathrm{in}})$ space. This gives a parameterized logspace ($\mathrm{pl}$) reduction from $\mathrm{Chained Multicolored Clique}$ to $\mathrm{Concave Run Budget}$ with width $\wr \le \wl \le 4k + 1$. Combined with part (1), this establishes $\mathrm{XNLP}$-completeness. $\square$

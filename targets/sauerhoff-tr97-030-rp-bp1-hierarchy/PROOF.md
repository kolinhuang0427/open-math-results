# Strict One-Sided-Error Hierarchy for Read-Once Branching Programs

**Resolution of Problem (3) of Martin Sauerhoff, *"On Nondeterminism versus Randomness for Read-Once Branching Programs"*, ECCC Report TR97-030 (25 August 1997), §Conclusion and Open Problems, p. 14.**

---

## 1. Exact Problem Statement and Primary Definitions

We recall verbatim the model, complexity classes, and open problem from Martin Sauerhoff, *ECCC Report TR97-030* (1997, `tools/.arxiv_cache/eccc/tr97-030.pdf`):

- **Branching program (`§1`, p. 2):** A deterministic branching program (BP) on the variable set $X = \{x_1, \dots, x_n\}$ is a directed acyclic graph with one source and two sinks labelled by the constants $0$ and $1$. Each non-sink node $v$ is labelled by a variable $\operatorname{var}(v) \in X$ and has exactly two outgoing edges labelled by $0$ and $1$. On input $a \in \{0,1\}^n$, computation starts at the source and follows the outgoing edge matching the value of each tested variable until a sink is reached; the label of that sink is the output value. The **size** $|G|$ of $G$ is the number of its non-sink nodes.
- **Randomized read-once branching program (`§2`, Definition 2, p. 4):**
  > *"A randomized branching program $G$ syntactically is a branching program with two disjoint sets of variables $x_1, \dots, x_n$ and $z_1, \dots, z_r$. We will call the latter 'stochastic' variables. Let $g$ be the function on $n+r$ variables represented by $G$ as a deterministic branching programm. We say that $G$ as a randomized branching program represents a function $f : \{0,1\}^n \to \{0,1\}$ with one-sided error at most $\varepsilon$, $0 \le \varepsilon < 1$, if for all $x \in \{0,1\}^n$ it holds that*
  > $$\Pr\{g(x,z) = 0\} = 1 \quad \text{if } f(x) = 0, \qquad \Pr\{g(x,z) = 1\} \ge 1 - \varepsilon \quad \text{if } f(x) = 1.$$
  > *In these expressions, $z$ is an assignment to the stochastic variables which is chosen according to the uniform distribution from $\{0,1\}^r$. A randomized read-once BP is a randomized branching program with the restriction that on each path from the source to a sink, each variable $x_i$ and each variable $z_i$ is tested at most once."*
- **Complexity classes (`§2`, p. 5):** For a constant $\varepsilon \in [0, 1)$, $\mathrm{RP}_\varepsilon\text{-BP1}$ is the class of sequences of Boolean functions $(f_n)_{n \ge 1}$ ($f_n : \{0,1\}^n \to \{0,1\}$) computable by polynomial-size randomized read-once branching programs with one-sided error at most $\varepsilon$. *(On p. 5 of `TR97-030`, the sentence defining $\mathrm{RP}_\varepsilon\text{-BP1}$ prints "read-$k$-times" by typographical slip, while the suffix `-BP1`, the preceding Definition 2, and the Main Theorem on p. 14 fix $k=1$, i.e. read-once.)* Note that $\mathrm{RP}_0\text{-BP1} = \mathrm{P}\text{-BP1}$, and $\mathrm{RP}_\varepsilon\text{-BP1} \subseteq \mathrm{RP}_{\varepsilon'}\text{-BP1}$ whenever $0 \le \varepsilon \le \varepsilon' < 1$.
- **Open Problem (3) (`§Conclusion and Open Problems`, p. 14, verbatim):**
  > *"(3) Show that for arbitrary $\varepsilon$ and $\varepsilon'$ with $0 \le \varepsilon < \varepsilon' < 1$ it holds that $\mathrm{RP}_{\varepsilon}\text{-BP1} \subsetneq \mathrm{RP}_{\varepsilon'}\text{-BP1}$."*

In `TR97-030` (Main Theorem, p. 14), Sauerhoff proved $\mathrm{RP}_\varepsilon\text{-BP1} \subsetneq \mathrm{RP}_{1/2}\text{-BP1}$ for $0 \le \varepsilon < 21/256$ using the function $\neg\mathrm{ModSum}$. Here we completely resolve Problem (3) unconditionally for all real constants $0 \le \varepsilon < \varepsilon' < 1$.

---

## 2. Main Theorem

**Theorem 1 (Complete One-Sided-Error Hierarchy for Read-Once BPs).**
*For every pair of real constants $\varepsilon, \varepsilon'$ with $0 \le \varepsilon < \varepsilon' < 1$, there exists an explicit sequence of Boolean functions $(f_n)_{n \ge 1}$, $f_n : \{0,1\}^n \to \{0,1\}$, such that:*
1. *(Linear-size upper bound)* *$(f_n)_{n \ge 1} \in \mathrm{RP}_{\varepsilon'}\text{-BP1}$: for every $n \ge 1$, $f_n$ is computed with one-sided error strictly less than $\varepsilon'$ by a randomized read-once branching program of size $O_{\varepsilon,\varepsilon'}(n)$ using $O_{\varepsilon,\varepsilon'}(1)$ stochastic variables (tested only in a fixed-order binary tree at the root).*
2. *(Exponential lower bound)* *$(f_n)_{n \ge 1} \notin \mathrm{RP}_{\varepsilon}\text{-BP1}$: there exist explicit constants $c_1, c_2 > 0$ and $n_0 \ge 1$ depending only on $(\varepsilon, \varepsilon')$ such that for every $n \ge n_0$, every randomized read-once branching program $G$ computing $f_n$ with one-sided error at most $\varepsilon$ satisfies*
   $$|G| \;\ge\; c_1 \cdot 2^{c_2 \sqrt{n}}.$$

*In particular, $\mathrm{RP}_\varepsilon\text{-BP1} \subsetneq \mathrm{RP}_{\varepsilon'}\text{-BP1}$ for all $0 \le \varepsilon < \varepsilon' < 1$.*

---

## 3. Explicit Construction of the Separating Function Family

### 3.1 Dyadic Rational Threshold Parameters
Given real constants $0 \le \varepsilon < \varepsilon' < 1$, we have $0 < 1 - \varepsilon' < 1 - \varepsilon \le 1$. Let $k \ge 1$ be the smallest positive integer such that $2^{-k} < \varepsilon' - \varepsilon$, and define:
$$b := 2^k \ge 2, \qquad a := \lfloor b(1 - \varepsilon') \rfloor + 1, \qquad \gamma := (1 - \varepsilon) - \frac{a}{b}.$$

**Proposition 1.** *$1 \le a \le b - 1$, $1 - \varepsilon' < \frac{a}{b} < 1 - \varepsilon$, and $\gamma > 0$.*

*Proof.* Since $\varepsilon' < 1$, we have $b(1 - \varepsilon') > 0$, so $\lfloor b(1 - \varepsilon') \rfloor \ge 0$ and $a \ge 1$. Since $\lfloor x \rfloor + 1 > x$, we have $a > b(1 - \varepsilon')$, hence $\frac{a}{b} > 1 - \varepsilon'$. Since $\lfloor x \rfloor \le x$, we have $a \le b(1 - \varepsilon') + 1$, hence
$$\frac{a}{b} \;\le\; 1 - \varepsilon' + 2^{-k} \;<\; 1 - \varepsilon' + (\varepsilon' - \varepsilon) \;=\; 1 - \varepsilon \;\le\; 1.$$
Thus $\gamma = (1 - \varepsilon) - \frac{a}{b} > 0$, and $a < b$ forces $a \le b - 1$. $\blacksquare$

Set the structural constants
$$d := a + 1 \ge 2, \qquad k_1 := \left\lfloor \frac{d}{2} \right\rfloor \ge 1, \qquad k_2 := \left\lceil \frac{d}{2} \right\rceil \ge 1, \qquad K := \binom{b}{d} \ge 1,$$
noting that $k_1 + k_2 = d$ and $k_1 k_2 \ge d/2$ for every $d \ge 2$ (for $d=2$, $1\cdot 1 = 1 = d/2$; for $d=3$, $1\cdot 2 = 2 > 3/2$; for $d \ge 4$, $k_1 \ge 2$ and $k_2 \ge d/2$ give $k_1 k_2 \ge d$).

### 3.2 Periodic Edge-Colored 2D Grids and Multi-Grid Disjunction
For any integer scale parameter $m \ge 1$, let $R := k_2 m$ and $C := k_1 m$, and let $T_{R,C}$ denote the $R \times C$ two-dimensional grid graph on vertex set $\{0, \dots, R-1\} \times \{0, \dots, C-1\}$ of size $M := R C = k_1 k_2 m^2$, with horizontal edges $\{(i,j), (i, j+1)\}$ ($0 \le i \le R-1$, $0 \le j \le C-2$) and vertical edges $\{(i,j), (i+1,j)\}$ ($0 \le i \le R-2$, $0 \le j \le C-1$). Note that $T_{R,C}$ is a simple graph of maximum degree $\Delta(T_{R,C}) \le 4$.

Partition the edge set $E(T_{R,C})$ into $d = k_1 + k_2$ pairwise edge-disjoint **periodic color classes**:
- For $r \in \{0, \dots, k_1 - 1\}$:
  $$H_r \;:=\; \bigl\{\{(i,j), (i, j+1)\} : 0 \le i \le R-1,\; 0 \le j \le C-2,\; j \equiv r \pmod{k_1}\bigr\}.$$
- For $s \in \{0, \dots, k_2 - 1\}$:
  $$V_s \;:=\; \bigl\{\{(i,j), (i+1,j)\} : 0 \le i \le R-2,\; 0 \le j \le C-1,\; i \equiv s \pmod{k_2}\bigr\}.$$

Every horizontal edge has a unique column residue $j \bmod k_1 \in \{0, \dots, k_1 - 1\}$, every vertical edge has a unique row residue $i \bmod k_2 \in \{0, \dots, k_2 - 1\}$, and horizontal and vertical edges are disjoint, so $\{H_0, \dots, H_{k_1-1}, V_0, \dots, V_{k_2-1}\}$ is an exact partition of $E(T_{R,C})$ into $d$ nonempty subgraphs (for $m \ge 2$), each of maximum degree at most $2$.

Let $\mathcal{S} := \binom{[b]}{d}$ be the family of all $K = \binom{b}{d}$ subsets of $[b] := \{1, \dots, b\}$ of size $d$. Take $K$ vertex-disjoint copies $\{T_S\}_{S \in \mathcal{S}}$ of $T_{R,C}$ on disjoint vertex sets $\{V_S\}_{S \in \mathcal{S}}$, giving total active variable set
$$V \;:=\; \bigsqcup_{S \in \mathcal{S}} V_S, \qquad N := |V| = K M = K k_1 k_2 m^2.$$
For each $S = \{r_1 < r_2 < \dots < r_d\} \in \mathcal{S}$, assign the $d$ periodic color classes of $T_S$ bijectively to the $d$ colors in $S$: $E_{S, r_1}, \dots, E_{S, r_{k_1}}$ are the copies of $H_0, \dots, H_{k_1-1}$ on $T_S$, and $E_{S, r_{k_1+1}}, \dots, E_{S, r_d}$ are the copies of $V_0, \dots, V_{k_2-1}$ on $T_S$.

For each color $r \in [b]$, define the edge set $E_r := \bigsqcup_{S \in \mathcal{S} : r \in S} E_{S, r}$ and the $\mathbb{F}_2$-quadratic Boolean function $B_r : \{0,1\}^V \to \{0,1\}$ by
$$B_r(x) \;:=\; \bigoplus_{\{u,v\} \in E_r} x_u x_v \;=\; \bigoplus_{\substack{S \in \mathcal{S} \\ r \in S}} \bigoplus_{\{u,v\} \in E_{S,r}} x_u x_v \pmod{2}.$$
Define $f^{(a,b)}_m : \{0,1\}^V \to \{0,1\}$ as the disjunction
$$f^{(a,b)}_m(x) \;:=\; \bigvee_{r=1}^b B_r(x).$$

### 3.3 Padding to Arbitrary Input Length $n \ge 1$
For every integer $n \ge 1$, set
$$m(n) \;:=\; \left\lfloor \sqrt{\frac{n}{K k_1 k_2}} \right\rfloor.$$
If $m(n) = 0$, define $f_n(x_1, \dots, x_n) := 0$ identically. If $m(n) \ge 1$, then $N(m(n)) = K k_1 k_2 m(n)^2 \le n$, and we define $f_n(x_1, \dots, x_n) := f^{(a,b)}_{m(n)}(x_1, \dots, x_{N(m(n))})$ on the first $N(m(n))$ variables, ignoring the remaining $n - N(m(n))$ dummy variables.

---

## 4. Linear-Size Upper Bound: $(f_n)_{n \ge 1} \in \mathrm{RP}_{\varepsilon'}\text{-BP1}$

**Lemma 1 (Strip Decomposition and Exact OBDD Width).**
*For every $m \ge 1$ and every subset $I \subseteq [b]$ of size $|I| = a$, the disjunction $P_I(x) := \bigvee_{r \in I} B_r(x)$ on $\{0,1\}^V$ is computed by a deterministic OBDD (hence syntactic read-once BP) of width at most $2^{a + k_2}$ and size at most $N \cdot 2^{a + k_2}$.*

*Proof.* Fix $I \subseteq [b]$ with $|I| = a$. Consider any grid $T_S$ ($S \in \mathcal{S}$). Because $|S| = d = a + 1 > |I|$, the set $S \setminus I$ is nonempty; let $r_S := \min(S \setminus I) \in S \setminus I$. Since $r_S \notin I$, the edges of $E_{S, r_S}$ do not appear in $\bigcup_{r \in I \cap S} E_{S, r}$. Thus $\bigcup_{r \in I \cap S} E_{S, r} \subseteq E(T_S) \setminus E_{S, r_S}$.

We construct a variable ordering $\pi_S$ of $V_S$ whose live edge-frontier in $E(T_S) \setminus E_{S, r_S}$ has size at most $k_2 = \lceil d/2 \rceil$:

- **Case 1: $E_{S, r_S}$ is a vertical color class $V_{s^*}$ ($0 \le s^* \le k_2 - 1$).**
  Cut the row index sequence $0, 1, \dots, R - 1$ immediately after every row $i \in \{0, \dots, R-2\}$ with $i \equiv s^* \pmod{k_2}$. This partitions $\{0, \dots, R-1\}$ into contiguous horizontal strips:
  - $R_0 := \{0, \dots, s^*\}$ (height $s^* + 1 \in \{1, \dots, k_2\}$);
  - $R_{\ell+1} := \{s^* + 1 + \ell k_2, \dots, s^* + (\ell+1) k_2\}$ for $0 \le \ell \le m - 2$ (height $k_2$);
  - $R_m := \{s^* + 1 + (m-1)k_2, \dots, k_2 m - 1\}$ if $s^* < k_2 - 1$ (height $k_2 - 1 - s^* \in \{1, \dots, k_2 - 1\}$; empty if $s^* = k_2 - 1$, in particular when $k_2 = 1$, i.e. $d = 2$).

  Every horizontal edge stays inside a single row and hence inside one strip. Any vertical edge between consecutive strips connects $(i, j)$ to $(i+1, j)$ with $i \equiv s^* \pmod{k_2}$, which belongs to the deleted class $V_{s^*}$. Therefore, $E(T_S) \setminus V_{s^*}$ has **zero edges between distinct strips**.

  Order $V_S$ by visiting the nonempty strips sequentially; within a strip $R_\ell = \{i_0, i_0 + 1, \dots, i_0 + h - 1\}$ ($1 \le h \le k_2$), traverse columns $j = 0, 1, \dots, C - 1$ in order, and within column $j$, read rows $i = i_0, i_0 + 1, \dots, i_0 + h - 1$ in order. At the moment just before reading $(i_0 + u, j)$ ($0 \le u \le h - 1$), which already-read vertices in $V_S$ can have an incident edge in $E(T_S) \setminus V_{s^*}$ to a vertex read at or after $(i_0 + u, j)$?
  - Since strips have no cross-edges, only vertices in $R_\ell$ can participate.
  - From column $j - 1$ (when $j \ge 1$), only $(i_0 + u', j - 1)$ with $u \le u' \le h - 1$ still have an unread horizontal neighbor $(i_0 + u', j)$: at most $h - u$ vertices.
  - From column $j$, only $(i_0 + u', j)$ with $0 \le u' \le u - 1$ have been read (waiting for horizontal neighbors in column $j+1$, and for $u' = u - 1$ also the vertical neighbor $(i_0 + u, j)$): exactly $u$ vertices.
  - No vertex in columns $\le j - 2$ has any neighbor in columns $\ge j$.

  Thus at every step, the **live frontier** (set of already-read vertices with an incident kept edge to an unread vertex) has size at most $(h - u) + u = h \le k_2$.

- **Case 2: $E_{S, r_S}$ is a horizontal color class $H_{r^*}$ ($0 \le r^* \le k_1 - 1$).**
  By row/column symmetry, cutting the column index sequence $0, 1, \dots, C - 1$ immediately after every $j \in \{0, \dots, C-2\}$ with $j \equiv r^* \pmod{k_1}$ partitions $\{0, \dots, C-1\}$ into vertical strips of width $w \in \{1, \dots, k_1\}$ with zero edges of $E(T_S) \setminus H_{r^*}$ crossing between distinct strips. *(In particular, when $k_1 = 1$, i.e. $d \in \{2, 3\}$, $r^* = 0$ removes all horizontal edges, leaving $C = m$ disjoint vertical paths of width $1$.)* Visiting the vertical strips sequentially, and within each strip traversing rows $i = 0, \dots, R-1$ and columns left-to-right across the strip, gives a live frontier of size at most $w \le k_1 \le k_2$ at every step.

Concatenate the orderings $\pi_S$ across all $K$ grids $S \in \mathcal{S}$ in lexicographical order to form a global variable ordering $\pi$ of $V$. Because the grids $T_S$ are pairwise vertex-disjoint, the live frontier is empty between grids and has size at most $k_2$ at every layer $t \in \{0, \dots, N-1\}$.

Build a layered deterministic OBDD along $\pi$: at layer $t \in \{0, \dots, N-1\}$ (about to test the $t$-th variable $x_v$), each node stores:
1. the $a$ running parity bits $(p_r)_{r \in I} \in \{0,1\}^a$ accumulating $\bigoplus x_{u'} x_{v'}$ over all edges $\{u', v'\} \in E_r$ whose both endpoints precede layer $t$;
2. the binary values of the at most $k_2$ live frontier vertices at layer $t$.

When $x_v \in \{0,1\}$ is read at layer $t$, for every edge $\{u', v\} \in E_r$ ($r \in I$) with $u'$ preceding $v$ in $\pi$, the vertex $u'$ is by definition in the live frontier at layer $t$, so $p_r$ is updated deterministically to $p_r \oplus (x_{u'} x_v)$, and the frontier tuple is updated to the live frontier at layer $t + 1$. At the final layer $t = N - 1$, transitions go directly to the $1$-sink if the resulting parity vector $(p_r)_{r \in I}$ is nonzero (i.e., $\bigvee_{r \in I} B_r(x) = 1$) and to the $0$-sink if $(p_r)_{r \in I} = 0^a$.

Each of the $N$ layers contains at most $2^{a + k_2}$ non-sink nodes, so the resulting OBDD has size at most $N \cdot 2^{a + k_2}$. $\blacksquare$

**Theorem 2 (Upper Bound).** *For every $n \ge 1$, $f_n$ is computed with one-sided error at most $1 - \frac{a}{b} < \varepsilon'$ by a randomized read-once branching program $G_n$ of size at most $(b - 1) + b \cdot 2^{a + k_2} \cdot n = O_{\varepsilon,\varepsilon'}(n)$. Hence $(f_n)_{n \ge 1} \in \mathrm{RP}_{\varepsilon'}\text{-BP1}$.*

*Proof.* If $m(n) = 0$, $f_n \equiv 0$ is computed with error $0$ by the $0$-node BP whose source is the $0$-sink. Now suppose $m(n) \ge 1$, with $N = N(m(n)) \le n$.

For each $j \in \{0, 1, \dots, b - 1\}$, define the $j$-th cyclic window of size $a$:
$$I_j \;:=\; \bigl\{ ((j + t) \bmod b) + 1 : t \in \{0, 1, \dots, a - 1\} \bigr\} \;\subseteq\; [b].$$
Let $G_n$ use $k = \log_2 b$ stochastic variables $z_1, \dots, z_k$. At the root of $G_n$, place a complete binary tree of depth $k$ in which every node at depth $\ell - 1$ ($\ell \in \{1, \dots, k\}$) is labelled by $z_\ell$; this tree has $1 + 2 + \dots + 2^{k-1} = b - 1$ stochastic nodes and $b = 2^k$ leaves indexed by $j \in \{0, \dots, b-1\}$ according to the binary representation of $j$. Attach the source of the deterministic OBDD for $P_{I_j}$ from Lemma 1 to the $j$-th leaf, sharing the common $0$-sink and $1$-sink across all $j$.

- **Syntactic read-once property:** Every path from the root of $G_n$ to a sink first tests $z_1, \dots, z_k$ once each in order, then enters one deterministic OBDD $P_{I_j}$ which tests each active input variable at most once and tests no stochastic variables. Thus $G_n$ is a syntactic randomized read-once BP in the exact sense of `TR97-030` Definition 2.
- **Size:** $|G_n| \le (b - 1) + \sum_{j=0}^{b-1} |P_{I_j}| \le (b - 1) + b \cdot N \cdot 2^{a + k_2} \le (b - 1) + b \cdot 2^{a + k_2} \cdot n$.
- **One-sided error:** Each $z \in \{0,1\}^k$ selects its unique leaf $j(z) \in \{0, \dots, b-1\}$ with probability $2^{-k} = 1/b$.
  - If $f_n(x) = 0$, then $B_r(x) = 0$ for every $r \in [b]$, so $P_{I_j}(x) = 0$ for every $j \in \{0, \dots, b-1\}$, giving $\Pr_z[g_n(x, z) = 0] = 1$.
  - If $f_n(x) = 1$, there exists at least one $r^* \in [b]$ with $B_{r^*}(x) = 1$. The index $r^*$ belongs to $I_j$ if and only if $j \equiv r^* - 1 - t \pmod b$ for some $t \in \{0, \dots, a-1\}$, which occurs for exactly $a$ values of $j \in \{0, \dots, b-1\}$. For each such $j$, $P_{I_j}(x) = 1$, so
    $$\Pr_z[g_n(x, z) = 1] \;\ge\; \frac{a}{b} \;=\; 1 - \left(1 - \frac{a}{b}\right) \;>\; 1 - \varepsilon'$$
    by Proposition 1. Hence $(f_n)_{n \ge 1} \in \mathrm{RP}_{1 - a/b}\text{-BP1} \subseteq \mathrm{RP}_{\varepsilon'}\text{-BP1}$. $\blacksquare$

---

## 5. Self-Contained Exponential Lower Bound: $(f_n)_{n \ge 1} \notin \mathrm{RP}_{\varepsilon}\text{-BP1}$

We prove every ingredient completely from first principles.

### 5.1 Grid Edge-Isoperimetry and Greedy Induced Matchings

**Lemma 2 (Grid Edge-Isoperimetric Inequality).**
*For any integers $R, C \ge 1$ and any partition $X_1 \sqcup X_2$ of the vertex set of the $R \times C$ grid $T_{R,C}$, the number $e_{\mathrm{cut}}(X_1, X_2)$ of grid edges with one endpoint in $X_1$ and one endpoint in $X_2$ satisfies*
$$e_{\mathrm{cut}}(X_1, X_2) \;\ge\; \min\!\Bigl(R,\; C,\; 2\sqrt{|X_1|},\; 2\sqrt{|X_2|}\Bigr).$$

*Proof.* Partition the $R$ rows into $r_1$ rows wholly contained in $X_1$, $r_2$ rows wholly contained in $X_2$, and $r_{\mathrm{mix}} = R - r_1 - r_2$ mixed rows (intersecting both $X_1$ and $X_2$). Similarly partition the $C$ columns into $c_1$ full-$X_1$ columns, $c_2$ full-$X_2$ columns, and $c_{\mathrm{mix}} = C - c_1 - c_2$ mixed columns. Every mixed row is a path intersecting both $X_1$ and $X_2$, so it contains at least one horizontal cut edge; likewise every mixed column contains at least one vertical cut edge. Hence
$$e_{\mathrm{cut}}(X_1, X_2) \;\ge\; r_{\mathrm{mix}} + c_{\mathrm{mix}}.$$
Consider the exhaustive cases:
1. If $r_1 > 0$ and $r_2 > 0$, then every column meets both a full-$X_1$ row and a full-$X_2$ row, so $c_{\mathrm{mix}} = C$ and $e_{\mathrm{cut}}(X_1, X_2) \ge C$.
2. If $c_1 > 0$ and $c_2 > 0$, then every row meets both a full-$X_1$ column and a full-$X_2$ column, so $r_{\mathrm{mix}} = R$ and $e_{\mathrm{cut}}(X_1, X_2) \ge R$.
3. Otherwise, $\min(r_1, r_2) = 0$ and $\min(c_1, c_2) = 0$. Note that $r_1 > 0$ and $c_2 > 0$ cannot hold simultaneously (a full-$X_1$ row and a full-$X_2$ column intersect in a vertex belonging to both $X_1$ and $X_2$, impossible), and symmetrically $r_2 > 0$ and $c_1 > 0$ cannot hold simultaneously. Therefore either $r_1 = c_1 = 0$ or $r_2 = c_2 = 0$.
   - If $r_1 = c_1 = 0$, every vertex of $X_1$ lies in a mixed row and in a mixed column, so $|X_1| \le r_{\mathrm{mix}} c_{\mathrm{mix}}$. By AM–GM, $e_{\mathrm{cut}}(X_1, X_2) \ge r_{\mathrm{mix}} + c_{\mathrm{mix}} \ge 2\sqrt{r_{\mathrm{mix}} c_{\mathrm{mix}}} \ge 2\sqrt{|X_1|}$.
   - If $r_2 = c_2 = 0$, symmetrically $|X_2| \le r_{\mathrm{mix}} c_{\mathrm{mix}}$, so $e_{\mathrm{cut}}(X_1, X_2) \ge 2\sqrt{|X_2|}$. $\blacksquare$

**Lemma 3 (Greedy Induced Matching in Bounded-Degree Graphs).**
*Let $G = (W, E)$ be a simple graph of maximum degree at most $4$.*
1. *(General graph)* *$G$ contains an induced matching $M_0 = \{\{u_1, v_1\}, \dots, \{u_L, v_L\}\} \subseteq E$ (meaning no edge of $E$ connects any endpoint of $\{u_i, v_i\}$ to any endpoint of $\{u_j, v_j\}$ for $i \ne j$) of size $L \ge |E| / 25$.*
2. *(Bipartite graph)* *If $G = (U_1, U_2, E)$ is bipartite with biadjacency matrix $A \in \mathbb{F}_2^{U_1 \times U_2}$, then $A$ contains an $L \times L$ permutation submatrix (identity matrix $I_L$) with $L \ge |E| / 25$, and hence $\operatorname{rank}_{\mathbb{F}_2}(A) \ge |E| / 25$.*

*Proof.* Repeat while $E \ne \emptyset$: pick an edge $\{u, v\} \in E$, add $\{u, v\}$ to $M_0$, and delete from $G$ all vertices in the closed neighborhood $N_G[u] \cup N_G[v]$ together with all incident edges. Every edge chosen later has both endpoints outside $N_G[u] \cup N_G[v]$, so neither endpoint is adjacent in $G$ to $u$ or $v$; thus $M_0$ is an induced matching in $G$.

How many edges are deleted in one step?
- Edges incident to $u$ or $v$: at most $\deg(u) + \deg(v) - 1 \le 4 + 4 - 1 = 7$ (the edge $\{u,v\}$ is counted once).
- Vertices in $(N_G(u) \cup N_G(v)) \setminus \{u, v\}$: at most $(\deg(u) - 1) + (\deg(v) - 1) \le 3 + 3 = 6$ vertices. Each such vertex already has at least one edge to $\{u, v\}$, so it is incident to at most $4 - 1 = 3$ edges not incident to $\{u, v\}$.
- Total edges deleted in one step: at most $7 + 6 \cdot 3 = 25$.

Hence the greedy process runs for at least $L \ge \lceil |E| / 25 \rceil \ge |E| / 25$ steps, proving (1). For (2), orienting each chosen edge $\{u_i, v_i\}$ with $u_i \in U_1, v_i \in U_2$, the induced-matching property says $A[u_i, v_j] = \delta_{i, j}$ for all $1 \le i, j \le L$, so $A$ has $I_L$ as a submatrix and $\operatorname{rank}_{\mathbb{F}_2}(A) \ge L \ge |E| / 25$. $\blacksquare$

### 5.2 Exponential-Sum Bounds for $\mathbb{F}_2$-Quadratic Forms

For any subset $E_{\text{sub}} \subseteq \binom{V}{2}$ and any $W \subseteq \{0,1\}^V$, define the normalized character sum
$$\Delta(E_{\text{sub}}, W) \;:=\; \frac{1}{2^N} \sum_{x \in W} (-1)^{\bigoplus_{\{u,v\} \in E_{\text{sub}}} x_u x_v}.$$
For any subset $Q \subseteq [b]$, write $E_Q := \bigsqcup_{r \in Q} E_r$ (edge-disjoint union since $\{E_{S,r}\}_{r \in S}$ are pairwise edge-disjoint on each $T_S$), $B_Q(x) := \bigoplus_{r \in Q} B_r(x) = \bigoplus_{\{u,v\} \in E_Q} x_u x_v \pmod 2$, and $\Delta_Q(W) := \Delta(E_Q, W) = 2^{-N} \sum_{x \in W} (-1)^{B_Q(x)}$.

**Lemma 4 (Bilinear Rectangle Discrepancy).**
*Let $V = L \sqcup R$ be any bipartition of $V$, and let $f : \{0,1\}^L \times \{0,1\}^R \to \{0,1\}$ have the form $f(x, y) = q_1(x) + q_2(y) + x^T A y \pmod 2$ for arbitrary functions $q_1 : \{0,1\}^L \to \{0,1\}$, $q_2 : \{0,1\}^R \to \{0,1\}$, and a matrix $A \in \mathbb{F}_2^{L \times R}$ with $\operatorname{rank}_{\mathbb{F}_2}(A) = \rho$. Then for every rectangle $S_1 \times S_2 \subseteq \{0,1\}^L \times \{0,1\}^R$,*
$$\left| \frac{1}{2^{|L|+|R|}} \sum_{x \in S_1} \sum_{y \in S_2} (-1)^{f(x,y)} \right| \;\le\; \frac{\sqrt{|S_1|\,|S_2|}}{2^{(|L|+|R|+\rho)/2}} \;\le\; 2^{-\rho / 2}.$$

*Proof.* Set $\alpha_x := (-1)^{q_1(x)} \mathbf{1}_{x \in S_1}$ and $\beta_y := (-1)^{q_2(y)} \mathbf{1}_{y \in S_2}$. By Cauchy–Schwarz over $y \in \{0,1\}^R$:
$$\left|\sum_{x \in S_1} \sum_{y \in S_2} (-1)^{f(x,y)}\right|^2 \;=\; \left|\sum_{y \in \{0,1\}^R} \beta_y \sum_{x \in \{0,1\}^L} \alpha_x (-1)^{x^T A y}\right|^2 \;\le\; \left(\sum_{y \in \{0,1\}^R} \beta_y^2\right) \sum_{y \in \{0,1\}^R} \left(\sum_{x \in \{0,1\}^L} \alpha_x (-1)^{x^T A y}\right)^2.$$
Note that $\sum_y \beta_y^2 = |S_2|$. Expanding the second factor yields
$$\sum_{x, x' \in \{0,1\}^L} \alpha_x \alpha_{x'} \sum_{y \in \{0,1\}^R} (-1)^{(x - x')^T A y} \;=\; 2^{|R|} \sum_{\substack{x, x' \in \{0,1\}^L \\ A^T (x - x') = 0}} \alpha_x \alpha_{x'},$$
using the character orthogonality identity $\sum_{y \in \{0,1\}^R} (-1)^{w^T y} = 2^{|R|} \mathbf{1}_{w = 0}$ for $w = A^T(x - x') \in \mathbb{F}_2^R$. Since $\operatorname{rank}_{\mathbb{F}_2}(A^T) = \rho$, the kernel $\ker(A^T) \subseteq \mathbb{F}_2^L$ has size $2^{|L| - \rho}$. Hence for each $x \in S_1$ there are at most $2^{|L| - \rho}$ choices of $x' \in S_1$ with $A^T(x - x') = 0$. Since $|\alpha_x \alpha_{x'}| \le 1$, the double sum is bounded by $|S_1| \cdot 2^{|L| - \rho}$. Thus
$$\left|\sum_{x \in S_1} \sum_{y \in S_2} (-1)^{f(x,y)}\right|^2 \;\le\; |S_1|\,|S_2|\, 2^{|L| + |R| - \rho}.$$
Taking square roots, dividing by $2^{|L| + |R|}$, and using $|S_1| \le 2^{|L|}$, $|S_2| \le 2^{|R|}$ gives both inequalities. $\blacksquare$

**Lemma 5 (Free-Subcube Quadratic Bias).**
*Let $W_{\mathrm{free}} \subseteq V$, let $\Phi \subseteq \{0,1\}^{V \setminus W_{\mathrm{free}}}$, and set $U := \Phi \times \{0,1\}^{W_{\mathrm{free}}} \subseteq \{0,1\}^V$. Suppose the induced subgraph of $E_Q$ on $W_{\mathrm{free}}$ contains an induced matching $M_0 = \{\{u_1, v_1\}, \dots, \{u_L, v_L\}\}$ of size $L$. Then*
$$\bigl|\Delta_Q(U)\bigr| \;\le\; \frac{|U|}{2^N} \cdot 2^{-L} \;\le\; 2^{-L}.$$

*Proof.* Partition $V$ into the $2L$-element set $V(M_0) := \{u_1, v_1, \dots, u_L, v_L\} \subseteq W_{\mathrm{free}}$ and its complement $V' := V \setminus V(M_0)$. Fix any assignment $z' \in \{0,1\}^{V'}$ consistent with $U$ (i.e., $z'|_{V \setminus W_{\mathrm{free}}} \in \Phi$). Because $M_0$ is an **induced** matching in $E_Q[W_{\mathrm{free}}]$ (so no edge of $E_Q$ connects any two vertices of $V(M_0)$ except the $L$ matching edges $\{u_t, v_t\}$ themselves), restricting $B_Q$ to $x_{V(M_0)} \in \{0,1\}^{V(M_0)}$ with $x_{V'} = z'$ yields
$$B_Q(z', x_{V(M_0)}) \;=\; c_0(z') \;+\; \sum_{t=1}^L \bigl( x_{u_t} x_{v_t} + \lambda_t(z')\, x_{u_t} + \mu_t(z')\, x_{v_t} \bigr) \pmod{2},$$
where $c_0(z'), \lambda_t(z'), \mu_t(z') \in \{0,1\}$ depend only on $z'$. For every $\lambda, \mu \in \{0,1\}$, substituting $u' = u \oplus \mu$ and $w' = w \oplus \lambda$ gives the identity $u w + \lambda u + \mu w \equiv (u+\mu)(w+\lambda) + \lambda\mu \pmod 2$, whence
$$\frac{1}{4} \sum_{u, w \in \{0,1\}} (-1)^{u w + \lambda u + \mu w} \;=\; (-1)^{\lambda\mu} \cdot \frac{1}{4} \sum_{u', w' \in \{0,1\}} (-1)^{u' w'} \;=\; \frac{1}{2}(-1)^{\lambda\mu}.$$
By independence of the $L$ pairs $(x_{u_t}, x_{v_t})$,
$$\frac{1}{2^{2L}} \sum_{x_{V(M_0)} \in \{0,1\}^{2L}} (-1)^{B_Q(z', x_{V(M_0)})} \;=\; (-1)^{c_0(z')} \prod_{t=1}^L \frac{1}{2}(-1)^{\lambda_t(z')\mu_t(z')} \;\in\; \bigl\{+2^{-L},\, -2^{-L}\bigr\}.$$
Summing over all $|U| / 2^{2L}$ assignments $z'$ consistent with $U$ and applying the triangle inequality gives
$$\bigl|\Delta_Q(U)\bigr| \;\le\; \frac{1}{2^N} \cdot \frac{|U|}{2^{2L}} \cdot 2^{2L} \cdot 2^{-L} \;=\; \frac{|U|}{2^N} \cdot 2^{-L} \;\le\; 2^{-L}. \qquad \blacksquare$$

### 5.3 Grid Cut Parameter and Uniform Bias Constant $\delta$

Assume $m \ge 6$, and define the per-grid cut threshold and uniform bias parameter:
$$t_{\mathrm{cut}} \;:=\; \left\lfloor \frac{M}{4 d} \right\rfloor, \qquad \delta \;:=\; 2^{-m / (100 d)}.$$
Since $M = k_1 k_2 m^2 \ge \frac{d}{2} m^2$ and $m \ge 6$, we have $t_{\mathrm{cut}} \ge \lfloor m^2 / 8 \rfloor \ge 4$ and $t_{\mathrm{cut}} \le M / (4d) \le M / 8 < M / 2$.

**Lemma 6 (Per-Grid Cut Killing and Uncut-Grid Free Randomness).** *Let $m \ge 6$ and $S \in \mathcal{S}$.*
1. *(Cut killing)* *For every partition $(X_1, X_2)$ of $V_S$ with $|X_1| = t_{\mathrm{cut}}$ and $|X_2| = M - t_{\mathrm{cut}}$, there exists a color $r^*(X_1, X_2, S) \in S$ such that for every bipartition $(L, R)$ of $V$ inducing $(X_1, X_2)$ on $V_S$ (i.e., $L \cap V_S = X_1$, $R \cap V_S = X_2$), every rectangle $A \times B \subseteq \{0,1\}^L \times \{0,1\}^R$, and every $Q \subseteq [b]$ with $r^*(X_1, X_2, S) \in Q$,*
   $$\bigl|\Delta_Q(A \times B)\bigr| \;\le\; \delta.$$
2. *(Uncut-grid free randomness)* *Let $W_{\mathrm{free}} \subseteq V$ satisfy $|V_S \setminus W_{\mathrm{free}}| \le t_{\mathrm{cut}}$, and let $U = \Phi \times \{0,1\}^{W_{\mathrm{free}}}$ with $\Phi \subseteq \{0,1\}^{V \setminus W_{\mathrm{free}}}$. Then for every $Q \subseteq [b]$ with $Q \cap S \ne \emptyset$,*
   $$\bigl|\Delta_Q(U)\bigr| \;\le\; 2^{-m^2 / 150} \;\le\; \delta.$$

*Proof.*
1. By Lemma 2 applied to $(X_1, X_2)$ on the $R \times C$ grid $T_S$, we have $R = k_2 m \ge m$, $C = k_1 m \ge m$, and
   $$t_{\mathrm{cut}} \;=\; \left\lfloor \frac{k_1 k_2 m^2}{4d} \right\rfloor \;>\; \frac{m^2}{8} - 1 \;\ge\; \frac{m^2}{16}$$
   (since $m \ge 6 \implies m^2 \ge 36 > 16$). Hence $2\sqrt{|X_2|} > 2\sqrt{|X_1|} = 2\sqrt{t_{\mathrm{cut}}} \ge m/2$, so Lemma 2 yields $e_{\mathrm{cut}}(X_1, X_2) \ge m / 2$. Since $E(T_S) = \bigsqcup_{r \in S} E_{S,r}$ is a partition into $d$ edge-disjoint color classes, by pigeonhole there exists a (canonically smallest) color $r^* = r^*(X_1, X_2, S) \in S$ with at least $m / (2d)$ edges of $E_{S, r^*}$ crossing between $X_1$ and $X_2$.

   Now let $Q \subseteq [b]$ contain $r^*$, and let $(L, R)$ induce $(X_1, X_2)$ on $V_S$. Because the $d$ color classes on $T_S$ are pairwise edge-disjoint, the bipartite graph $G_{\mathrm{cross}} = (X_1, X_2, F_Q)$ of all crossing edges of $E_Q \cap E(T_S)$ contains all crossing edges of $E_{S, r^*}$, so $|F_Q| \ge m / (2d)$, while $\Delta(G_{\mathrm{cross}}) \le \Delta(T_S) \le 4$. By Lemma 3(2), the biadjacency matrix $A_Q^{(S)} \in \mathbb{F}_2^{X_1 \times X_2}$ of $G_{\mathrm{cross}}$ satisfies $\operatorname{rank}_{\mathbb{F}_2}(A_Q^{(S)}) \ge |F_Q| / 25 \ge m / (50 d)$. Since $E_Q$ has no edges between distinct grids $V_{S'}$, the global biadjacency matrix $A_Q \in \mathbb{F}_2^{L \times R}$ of $E_Q$ across $(L, R)$ is block-diagonal across $S' \in \mathcal{S}$ with $S$-block equal to $A_Q^{(S)}$. Hence $\operatorname{rank}_{\mathbb{F}_2}(A_Q) \ge \operatorname{rank}_{\mathbb{F}_2}(A_Q^{(S)}) \ge m / (50 d)$. Writing $B_Q(x_L, x_R) = q_1(x_L) + q_2(x_R) + x_L^T A_Q x_R \pmod 2$, Lemma 4 gives
   $$\bigl|\Delta_Q(A \times B)\bigr| \;\le\; 2^{-\operatorname{rank}_{\mathbb{F}_2}(A_Q) / 2} \;\le\; 2^{-m / (100 d)} \;=\; \delta.$$

2. Pick any $q \in Q \cap S$. First count $|E_{S, q}|$:
   - If $E_{S, q}$ is a horizontal class $H_r$ ($0 \le r \le k_1 - 1$), each of the $R$ rows contains at least $m - 1$ edges of $H_r$ (specifically $m$ edges when $r < k_1 - 1$ and $m - 1$ edges when $r = k_1 - 1$), so $|E_{S,q}| \ge R(m-1) = k_2 m (m - 1) = \frac{M}{k_1}(1 - \frac{1}{m}) \ge \frac{M}{d}(1 - \frac{1}{m})$.
   - If $E_{S, q}$ is a vertical class $V_s$ ($0 \le s \le k_2 - 1$), symmetrically $|E_{S,q}| \ge C(m-1) = k_1 m (m - 1) = \frac{M}{k_2}(1 - \frac{1}{m}) \ge \frac{M}{d}(1 - \frac{1}{m})$.

   Every vertex of $V_S$ has degree at most $2$ in $E_{S, q}$, so removing the at most $t_{\mathrm{cut}} \le \frac{M}{4d}$ vertices of $V_S \setminus W_{\mathrm{free}}$ eliminates at most $2 t_{\mathrm{cut}} \le \frac{M}{2d}$ edges of $E_{S, q}$. Writing $W_S := V_S \cap W_{\mathrm{free}}$, the edge-disjointness of the color classes implies that the induced subgraph $G_{\mathrm{free}} := (W_S, E_Q[W_S])$ contains all edges of $E_{S, q}[W_S]$, so for $m \ge 6$,
   $$\bigl|E_Q[W_S]\bigr| \;\ge\; \frac{M}{d}\left(1 - \frac{1}{m}\right) - \frac{M}{2d} \;=\; \frac{M}{d}\left(\frac{1}{2} - \frac{1}{m}\right) \;\ge\; \frac{M}{3d}.$$
   Since $\Delta(G_{\mathrm{free}}) \le \Delta(T_S) \le 4$ and $E_Q$ has no edges between $V_S$ and $V \setminus V_S$, an induced matching in $G_{\mathrm{free}}$ is also an induced matching in $E_Q[W_{\mathrm{free}}]$. By Lemma 3(1), $E_Q[W_{\mathrm{free}}]$ contains an induced matching of size
   $$L \;\ge\; \frac{|E_Q[W_S]|}{25} \;\ge\; \frac{M}{75 d} \;=\; \frac{k_1 k_2 m^2}{75 d} \;\ge\; \frac{m^2}{150},$$
   using $k_1 k_2 \ge d / 2$. By Lemma 5, $|\Delta_Q(U)| \le 2^{-L} \le 2^{-m^2 / 150}$. Finally, since $d \ge 2$ and $m \ge 1$, we have $\frac{m^2}{150} \ge \frac{m}{100 d}$ (equivalent to $m \ge \frac{3}{2d}$, which holds because $\frac{3}{2d} \le \frac{3}{4} < 1 \le m$), so $2^{-m^2 / 150} \le \delta$. $\blacksquare$

### 5.4 Multi-Grid Stopping-Time Factorization of Syntactic Read-Once BPs

Let $D$ be any deterministic syntactic read-once branching program on variable set $V$ with $|D| \ge 1$. Delete all nodes unreachable from the source $v_0$; this does not alter the function computed by $D$ or increase $|D|$. Now every node $v$ of $D$ is reachable from $v_0$, and since $D$ is a finite DAG in which every non-sink has out-degree $2$, every node $v$ has at least one directed path to a sink.

For each node $v$ of $D$ (including both sinks), define:
- $A_v \subseteq V$: the set of variables tested on **at least one** directed path from $v_0$ to $v$ (excluding $\operatorname{var}(v)$ itself);
- $B_v \subseteq V$: the set of variables tested on **at least one** directed path from $v$ to a sink (including $\operatorname{var}(v)$ if $v$ is a non-sink; $B_{\text{0-sink}} = B_{\text{1-sink}} = \emptyset$).

For every node $v$, **$A_v \cap B_v = \emptyset$**: otherwise concatenating a path $v_0 \leadsto v$ testing $x_i \in A_v$ with a path $v \leadsto \text{sink}$ testing $x_i \in B_v$ would produce a directed path from $v_0$ to a sink testing $x_i$ twice, contradicting the syntactic read-once property. For every directed edge $e = (u, w)$ of $D$, setting $P_e := A_u \cup \{\operatorname{var}(u)\}$ and $Q_e := B_w$, every path $v_0 \leadsto u$ extends via $e$ to a path $v_0 \leadsto w$, so $P_e \subseteq A_w$ and therefore $P_e \cap Q_e \subseteq A_w \cap B_w = \emptyset$.

For each node $v$ and each $S \in \mathcal{S}$, abbreviate $A_v^{(S)} := A_v \cap V_S$ and $B_v^{(S)} := B_v \cap V_S$. For each directed edge $e = (u, w)$ of $D$ and each $S \in \mathcal{S}$ satisfying
$$\bigl|A_u^{(S)}\bigr| \;<\; t_{\mathrm{cut}} \;\le\; \bigl|A_w^{(S)}\bigr|,$$
we have $|P_e \cap V_S| \le |A_u^{(S)}| + 1 \le t_{\mathrm{cut}}$ and $|Q_e \cap V_S| = |B_w^{(S)}| \le M - |A_w^{(S)}| \le M - t_{\mathrm{cut}}$, with $(P_e \cap V_S) \cap (Q_e \cap V_S) = \emptyset$. Therefore, adding the lexicographically first $t_{\mathrm{cut}} - |P_e \cap V_S|$ elements of $V_S \setminus (P_e \cup Q_e)$ to $P_e \cap V_S$ and the rest to $Q_e \cap V_S$ canonically extends $(P_e \cap V_S, Q_e \cap V_S)$ to a partition $(X_1(e, S), X_2(e, S))$ of $V_S$ with $|X_1(e, S)| = t_{\mathrm{cut}}$ and $|X_2(e, S)| = M - t_{\mathrm{cut}}$. Let $r(e, S) := r^*(X_1(e, S), X_2(e, S), S) \in S$ be the killed color given by Lemma 6(1). Define the **static killed-color set** of edge $e = (u, w)$ by
$$K(e) \;:=\; \bigl\{ r(e, S) : S \in \mathcal{S},\; |A_u^{(S)}| < t_{\mathrm{cut}} \le |A_w^{(S)}| \bigr\} \;\subseteq\; [b].$$

Now define a **stopping-time prefix map** $\mathbf{p}(x)$ on $\{0,1\}^V$: for each input $x \in \{0,1\}^V$, follow its unique computation path $\pi(x) = (v_0, v_1, \dots, v_\ell)$ in $D$ from source $v_0$ to sink $v_\ell \in \{\text{0-sink}, \text{1-sink}\}$, maintaining a running killed-color set $H \subseteq [b]$ (initially $H = \emptyset$) and a list of recorded edges (initially empty). Walking sequentially along each edge $e = (v_{i-1}, v_i)$ ($i = 1, \dots, \ell$):
- If $K(e) \not\subseteq H$, append $e$ to the list and update $H \leftarrow H \cup K(e)$.
- As soon as $|H| \ge b - a$, **stop immediately** and output the recorded list $\mathbf{p}(x) = (e_1, \dots, e_s)$ (an **edge-stopped prefix**).
- If $\pi(x)$ reaches the sink $v_\ell$ while $|H| < b - a$, output $\mathbf{p}(x) = (e_1, \dots, e_s, v_\ell)$ (a **sink-stopped prefix**, where $s = 0$ is allowed).

For every possible output $\mathbf{p}$, define the cell $U(\mathbf{p}) := \{x \in \{0,1\}^V : \mathbf{p}(x) = \mathbf{p}\}$ and its accepted part $R(\mathbf{p}) := U(\mathbf{p}) \cap D^{-1}(1)$.

**Lemma 7 (Stopping-Time Partition and Exact Product Factorization).**
1. *(Partition & Count)* *The sets $\{U(\mathbf{p})\}$ form a pairwise disjoint partition of $\{0,1\}^V$. The total number of possible stopped prefixes $\mathbf{p}$ is strictly less than $(3|D|)^b$.*
2. *(Edge-stopped factorization)* *Let $\mathbf{p} = (e_1, \dots, e_s)$ ($1 \le s \le b - a$) be an edge-stopped prefix with $U(\mathbf{p}) \ne \emptyset$, where $e_j = (u_j, w_j)$, $P_j := P_{e_j}$, $Q_j := Q_{e_j}$, $H_0 := \emptyset$, and $H_j := H_{j-1} \cup K(e_j)$ (so $|H_{s-1}| < b - a \le |H_s|$). Define*
   $$Z_0 := P_1, \qquad Z_j := Q_j \cap P_{j+1} \;\;(1 \le j \le s - 1), \qquad Z_s := Q_s, \qquad Z_{\mathrm{unused}} := V \setminus \bigcup_{j=0}^s Z_j.$$
   *Then $Z_0, Z_1, \dots, Z_s, Z_{\mathrm{unused}}$ are pairwise disjoint, and there exist subsets $\Phi_j \subseteq \{0,1\}^{Z_j}$ ($0 \le j \le s - 1$) and $\Psi_s \subseteq \{0,1\}^{Z_s}$ such that*
   $$U(\mathbf{p}) \;=\; \Phi_0 \times \dots \times \Phi_{s-1} \times \{0,1\}^{Z_s \cup Z_{\mathrm{unused}}}, \qquad R(\mathbf{p}) \;=\; \Phi_0 \times \dots \times \Phi_{s-1} \times \Psi_s \times \{0,1\}^{Z_{\mathrm{unused}}}.$$
   *Moreover:*
   - *(a) For every $j \in \{1, \dots, s\}$ and every $S \in \mathcal{S}$ with $|A_{u_j}^{(S)}| < t_{\mathrm{cut}} \le |A_{w_j}^{(S)}|$, there is a bipartition $(L_j, R_j)$ of $V$ inducing $(X_1(e_j, S), X_2(e_j, S))$ on $V_S$ with respect to which both $U(\mathbf{p})$ and $R(\mathbf{p})$ are rectangles.*
   - *(b) For every $S^* \in \mathcal{S}$ with $S^* \cap H_{s-1} = \emptyset$, we have $|P_s \cap V_{S^*}| \le t_{\mathrm{cut}}$, and $V_{S^*} \setminus P_s \subseteq Z_s \cup Z_{\mathrm{unused}}$ is completely free in $U(\mathbf{p})$.*
3. *(1-sink factorization)* *Let $\mathbf{p} = (e_1, \dots, e_s, \text{1-sink})$ ($0 \le s \le b - a - 1$) be a 1-sink-stopped prefix with $U(\mathbf{p}) \ne \emptyset$ and killed set $H_s = \bigcup_{j=1}^s K(e_j)$ ($|H_s| < b - a$). Then $R(\mathbf{p}) = U(\mathbf{p})$, and:*
   - *(a) For every $j \in \{1, \dots, s\}$ and every $S \in \mathcal{S}$ cut at $e_j$, $U(\mathbf{p})$ is a rectangle for a bipartition $(L_j, R_j)$ of $V$ inducing $(X_1(e_j, S), X_2(e_j, S))$ on $V_S$.*
   - *(b) For every $S^* \in \mathcal{S}$ with $S^* \cap H_s = \emptyset$, we have $|A_{\text{1-sink}}^{(S^*)}| < t_{\mathrm{cut}}$, and $U(\mathbf{p}) = \Phi \times \{0,1\}^{V \setminus A_{\text{1-sink}}}$ for some $\Phi \subseteq \{0,1\}^{A_{\text{1-sink}}}$, so $V_{S^*} \setminus A_{\text{1-sink}}$ is completely free in $U(\mathbf{p})$.*

*Proof.*
1. Every $x \in \{0,1\}^V$ has a unique computation path $\pi(x)$ and therefore a unique value $\mathbf{p}(x)$, so $\{U(\mathbf{p})\}$ partitions $\{0,1\}^V$. Since each recorded edge strictly increases $|H|$ by at least $1$, an edge-stopped prefix has length $1 \le s \le q := b - a$ and a sink-stopped prefix has $0 \le s \le q - 1$ edges plus one of $2$ sinks. Let $E := 2|D| \ge 2$ be the number of directed edges in $D$. Since $E - 1 \ge 1$ and $\frac{E}{E-1} \le 2$, the total number of possible stopped prefixes is at most
   $$\sum_{s=1}^q E^s + 2\sum_{s=0}^{q-1} E^s \;=\; E \cdot \frac{E^q - 1}{E - 1} + 2 \cdot \frac{E^q - 1}{E - 1} \;\le\; 4(E^q - 1) \;<\; 4 E^{b - a} \;\le\; 4 (2|D|)^{b - 1} \;\le\; 2 (2|D|)^b \;<\; (3|D|)^b,$$
   where the last inequality uses $(3/2)^b \ge (3/2)^2 = 9/4 > 2$ for all $b \ge 2$.

2. Fix an edge-stopped prefix $\mathbf{p} = (e_1, \dots, e_s)$ with $U(\mathbf{p}) \ne \emptyset$. Because some path $\pi(x)$ traverses $e_1, \dots, e_s$ in order, there exists a directed path $w_j \leadsto u_{j+1}$ for each $1 \le j \le s - 1$. Extending paths backward and forward shows
   $$P_1 \subseteq P_2 \subseteq \dots \subseteq P_s \qquad\text{and}\qquad Q_1 \supseteq Q_2 \supseteq \dots \supseteq Q_s,$$
   while $P_j \cap Q_j = \emptyset$ for all $1 \le j \le s$. For any $0 \le i < j \le s$, we have $Z_i \subseteq P_{i+1} \subseteq P_j$ and $Z_j \subseteq Q_j$, whence $Z_i \cap Z_j \subseteq P_j \cap Q_j = \emptyset$. Thus $Z_0, \dots, Z_s, Z_{\mathrm{unused}}$ are pairwise disjoint.

   For $j = 0$, define $\Phi_0 \subseteq \{0,1\}^{Z_0}$ as the set of assignments to $Z_0 = P_1$ for which there exists a path from $v_0$ to $u_1$ followed by edge $e_1 = (u_1, w_1)$ consistent with that assignment and having $K(e') = \emptyset$ on every edge $e'$ strictly before $e_1$. For each $1 \le j \le s - 1$, define $\Phi_j \subseteq \{0,1\}^{Z_j}$ as the set of assignments to $Z_j = Q_j \cap P_{j+1}$ for which there exists a path from $w_j$ to $u_{j+1}$ followed by edge $e_{j+1}$ consistent with that assignment and having $K(e') \subseteq H_j$ on every edge $e'$ strictly before $e_{j+1}$. Define $\Psi_s \subseteq \{0,1\}^{Z_s}$ as the set of assignments to $Z_s = Q_s$ for which the path from $w_s$ ends at the $1$-sink.

   We verify $x \in U(\mathbf{p}) \iff \forall j \in \{0, \dots, s-1\},\, x|_{Z_j} \in \Phi_j$:
   - ($\Rightarrow$) If $\mathbf{p}(x) = (e_1, \dots, e_s)$, then $\pi(x)$ decomposes into segments $v_0 \leadsto u_1 \xrightarrow{e_1} w_1 \leadsto u_2 \xrightarrow{e_2} \dots \xrightarrow{e_s} w_s$. Every node $v$ on the segment $v_0 \leadsto u_1$ (inclusive) has $\operatorname{var}(v) \in P_1 = Z_0$, and every node $v$ on the segment $w_j \leadsto u_{j+1}$ (inclusive, $1 \le j \le s - 1$) lies both on a path from $w_j$ to a sink (hence $\operatorname{var}(v) \in B_{w_j} = Q_j$) and on a path from $v_0$ to $u_{j+1}$ (hence $\operatorname{var}(v) \in P_{j+1}$), so $\operatorname{var}(v) \in Q_j \cap P_{j+1} = Z_j$. Thus $x|_{Z_j} \in \Phi_j$ for every $0 \le j \le s - 1$.
   - ($\Leftarrow$) Conversely, if $x|_{Z_j} \in \Phi_j$ for all $0 \le j \le s - 1$, induction on $j$ using determinism of $D$ shows that starting from $v_0$ (resp. $w_j$), the path of $D$ on $x$ must follow the witness path for $x|_{Z_j}$ because every variable tested on that witness path lies in $Z_j$; hence $\pi(x)$ traverses $e_1, \dots, e_s$ as its exact recorded edges and stops at $e_s$ when $H$ reaches $H_s$ ($|H_s| \ge b - a$), giving $\mathbf{p}(x) = \mathbf{p}$.
   - Similarly, starting from $w_s$, every variable tested on any path to a sink lies in $B_{w_s} = Q_s = Z_s$, so $x \in R(\mathbf{p}) \iff x \in U(\mathbf{p}) \text{ and } x|_{Z_s} \in \Psi_s$.

   This establishes the exact Cartesian product representations of $U(\mathbf{p})$ and $R(\mathbf{p})$.
   - *Proof of (a):* Fix $j \in \{1, \dots, s\}$ and $S \in \mathcal{S}$ cut at $e_j$. Note that $Z_0 \cup \dots \cup Z_{j-1} \subseteq P_j$ and $Z_j \cup \dots \cup Z_s \subseteq Q_j$. Define $L_j$ to be the union of $Z_0 \cup \dots \cup Z_{j-1}$ and $(Z_{\mathrm{unused}} \cap X_1(e_j, S))$, and set $R_j := V \setminus L_j$ (so $Z_j \cup \dots \cup Z_s \subseteq R_j$). Because $P_j \cap V_S \subseteq X_1(e_j, S)$ and $Q_j \cap V_S \subseteq X_2(e_j, S)$, we have $L_j \cap V_S = X_1(e_j, S)$ and $R_j \cap V_S = X_2(e_j, S)$. Splitting $\{0,1\}^{Z_{\mathrm{unused}}} = \{0,1\}^{Z_{\mathrm{unused}} \cap L_j} \times \{0,1\}^{Z_{\mathrm{unused}} \cap R_j}$ exhibits both $U(\mathbf{p})$ and $R(\mathbf{p})$ as rectangles with respect to $(L_j, R_j)$.
   - *Proof of (b):* Fix $S^* \in \mathcal{S}$ with $S^* \cap H_{s-1} = \emptyset$, and take any $x \in U(\mathbf{p})$. Along the prefix of $\pi(x)$ from $v_0$ to $u_s$, every edge $e'$ satisfies $K(e') \subseteq H_{s-1}$ (if $K(e')$ added a new color before $e_s$, that color entered $H_{s-1}$; otherwise $K(e')$ was already contained in the running set $\subseteq H_{s-1}$). If $|A_{u_s}^{(S^*)}| \ge t_{\mathrm{cut}}$, then since $|A_{v_0}^{(S^*)}| = 0 < t_{\mathrm{cut}}$ and $|A_v^{(S^*)}|$ is nondecreasing along directed edges, some edge $e' = (u', w')$ strictly before $e_s$ on $\pi(x)$ would satisfy $|A_{u'}^{(S^*)}| < t_{\mathrm{cut}} \le |A_{w'}^{(S^*)}|$, forcing $r(e', S^*) \in K(e') \subseteq H_{s-1}$ and contradicting $S^* \cap H_{s-1} = \emptyset$. Therefore $|A_{u_s}^{(S^*)}| \le t_{\mathrm{cut}} - 1$, so $|P_s \cap V_{S^*}| = |(A_{u_s} \cup \{\operatorname{var}(u_s)\}) \cap V_{S^*}| \le t_{\mathrm{cut}}$. Since $Z_0 \cup \dots \cup Z_{s-1} \subseteq P_s$, we obtain $V_{S^*} \setminus P_s \subseteq Z_s \cup Z_{\mathrm{unused}}$.

3. Fix a $1$-sink-stopped prefix $\mathbf{p} = (e_1, \dots, e_s, \text{1-sink})$ with $U(\mathbf{p}) \ne \emptyset$. Every $x \in U(\mathbf{p})$ ends at the $1$-sink, so $R(\mathbf{p}) = U(\mathbf{p})$.
   - If $s = 0$ ($H_0 = \emptyset$), every node $v$ on any path from $v_0$ to the $1$-sink satisfies $\operatorname{var}(v) \in A_{\text{1-sink}}$, so $U(\mathbf{p}) = \Phi \times \{0,1\}^{V \setminus A_{\text{1-sink}}}$ by the same determinism argument, and (a) is vacuous.
   - If $1 \le s \le b - a - 1$, set $Z_0 := P_1$, $Z_j := Q_j \cap P_{j+1}$ ($1 \le j \le s-1$), $Z_s := Q_s \cap A_{\text{1-sink}}$, and $Z_{\mathrm{unused}} := V \setminus \bigcup_{j=0}^s Z_j$. Since every $u_j$ has a path through $e_j$ to the $1$-sink, $P_j \subseteq A_{\text{1-sink}}$ for all $j \le s$; hence $Z_0, \dots, Z_s$ are pairwise disjoint subsets of $A_{\text{1-sink}}$ and $V \setminus A_{\text{1-sink}} \subseteq Z_{\mathrm{unused}}$. Every node $v$ on a path from $w_s$ to the $1$-sink has $\operatorname{var}(v) \in Q_s \cap A_{\text{1-sink}} = Z_s$, yielding the exact product factorization $U(\mathbf{p}) = \Phi_0 \times \dots \times \Phi_s \times \{0,1\}^{Z_{\mathrm{unused}}}$. Statement (a) then follows identically to Part 2(a), and since $Z_0 \cup \dots \cup Z_s \subseteq A_{\text{1-sink}}$, $U(\mathbf{p})$ has the form $\Phi \times \{0,1\}^{V \setminus A_{\text{1-sink}}}$.
   - Finally, for any $S^* \in \mathcal{S}$ with $S^* \cap H_s = \emptyset$, take $x \in U(\mathbf{p})$. Every edge $e'$ on $\pi(x)$ from $v_0$ to the $1$-sink satisfies $K(e') \subseteq H_s$; if $|A_{\text{1-sink}}^{(S^*)}| \ge t_{\mathrm{cut}}$, monotonicity of $|A_v^{(S^*)}|$ from $0$ at $v_0$ to $\ge t_{\mathrm{cut}}$ at the $1$-sink would force some edge $e'$ on $\pi(x)$ to satisfy $r(e', S^*) \in K(e') \subseteq H_s$, contradicting $S^* \cap H_s = \emptyset$. Thus $|A_{\text{1-sink}}^{(S^*)}| < t_{\mathrm{cut}}$, proving (b). $\blacksquare$

### 5.5 Fourier Inversion and Completion of the Lower Bound

For any subset $W \subseteq \{0,1\}^V$ and any vector $y \in \{0,1\}^b$, define the atom measure
$$p_y(W) \;:=\; \frac{\bigl|W \cap \{x \in \{0,1\}^V : (B_1(x), \dots, B_b(x)) = y\}\bigr|}{2^N}.$$
By standard Fourier inversion on $\mathbb{F}_2^b$ (since $\frac{1}{2^b}\sum_{Q \subseteq [b]} (-1)^{Q \cdot (B(x) \oplus y)} = \mathbf{1}_{B(x) = y}$, identifying $Q \subseteq [b]$ with its indicator vector in $\mathbb{F}_2^b$),
$$p_y(W) \;=\; \frac{1}{2^b} \sum_{Q \subseteq [b]} (-1)^{Q \cdot y}\, \Delta_Q(W) \qquad \text{for every } y \in \{0,1\}^b.$$
Let $e_1, \dots, e_b \in \{0,1\}^b$ be the standard basis vectors (Hamming weight $1$), and let $\Omega_1 := \{x \in \{0,1\}^V : \sum_{r=1}^b B_r(x) = 1\} = \bigsqcup_{r=1}^b \{B = e_r\} \subseteq (f^{(a,b)}_m)^{-1}(1)$.

**Theorem 3 (Finite-Scale Exponential Lower Bound).**
*For every $m \ge 100 b d + 1$, every randomized read-once branching program $G$ computing $f^{(a,b)}_m$ with one-sided error at most $\varepsilon$ satisfies*
$$|G| \;\ge\; \frac{1}{6}\left(\frac{\gamma b}{2^{b+1}}\right)^{1/b} \cdot 2^{m / (100 b d)}.$$

*Proof.* First bound $\mu_{\mathrm{unif}}(\Omega_1) = \sum_{r=1}^b p_{e_r}(\{0,1\}^V)$. For every nonempty $Q \subseteq [b]$, pick any $q \in Q$ and any $S^* \in \mathcal{S}$ containing $q$; applying Lemma 6(2) with $W_{\mathrm{free}} = V$ (zero fixed variables, $0 \le t_{\mathrm{cut}}$) gives $|\Delta_Q(\{0,1\}^V)| \le \delta$. Since $\Delta_\emptyset(\{0,1\}^V) = 1$, Fourier inversion gives for every $r \in [b]$:
$$p_{e_r}(\{0,1\}^V) \;=\; 2^{-b} + \frac{1}{2^b} \sum_{\emptyset \ne Q \subseteq [b]} (-1)^{Q \cdot e_r} \Delta_Q(\{0,1\}^V) \;\ge\; 2^{-b} - \frac{2^b - 1}{2^b}\,\delta \;\ge\; 2^{-b} - \delta.$$
Summing over $r = 1, \dots, b$ gives
$$\mu_{\mathrm{unif}}(\Omega_1) \;\ge\; b \cdot 2^{-b} - b\,\delta.$$
Since $m \ge 100 b d + 1$, we have $\delta = 2^{-m/(100 d)} < 2^{-b}$, so $\mu_{\mathrm{unif}}(\Omega_1) > 0$ and $\Omega_1 \ne \emptyset$. Let $\mu$ be the uniform probability distribution on $\Omega_1$.

Let $G$ be any randomized read-once BP on $V \sqcup \{z_1, \dots, z_{r_{\mathrm{st}}}\}$ computing $f^{(a,b)}_m$ with one-sided error at most $\varepsilon$. For each fixed $z \in \{0,1\}^{r_{\mathrm{st}}}$, contracting every stochastic node $v$ labelled by $z_\ell$ to its $z_\ell$-outgoing child (in reverse topological order) produces a deterministic syntactic read-once BP $G_z$ on $V$ of size $|G_z| \le |G|$ computing $x \mapsto g(x, z)$: every directed path in $G_z$ expands to a directed path in $G$ following the $z$-edges, so each $x_v$ is tested at most once on every path of $G_z$. Because $\Pr_z[g(x, z) = 0] = 1$ for all $x \in (f^{(a,b)}_m)^{-1}(0)$ and the uniform distribution on $\{0,1\}^{r_{\mathrm{st}}}$ assigns positive probability $2^{-r_{\mathrm{st}}}$ to every $z$, we have $G_z^{-1}(1) \subseteq (f^{(a,b)}_m)^{-1}(1)$ for **every** $z \in \{0,1\}^{r_{\mathrm{st}}}$. Moreover, since $\Omega_1 \subseteq (f^{(a,b)}_m)^{-1}(1)$,
$$\frac{1}{2^{r_{\mathrm{st}}}} \sum_{z \in \{0,1\}^{r_{\mathrm{st}}}} \mu\bigl(G_z^{-1}(1)\bigr) \;=\; \sum_{x \in \Omega_1} \mu(x)\,\Pr_z[g(x,z) = 1] \;\ge\; 1 - \varepsilon.$$
Thus there exists $z^* \in \{0,1\}^{r_{\mathrm{st}}}$ such that (after deleting unreachable nodes) $D := G_{z^*}$ is a deterministic syntactic read-once BP on $V$ satisfying $|D| \le |G|$, $D^{-1}(1) \subseteq (f^{(a,b)}_m)^{-1}(1)$, and $\mu(D^{-1}(1)) \ge 1 - \varepsilon$. Note that $|D| \ge 1$: the $0$-sink satisfies $\mu(\emptyset) = 0 < 1 - \varepsilon$, while the $1$-sink accepts $0^V \in (f^{(a,b)}_m)^{-1}(0)$ (since every $B_r(0^V) = 0$), contradicting $D^{-1}(1) \subseteq (f^{(a,b)}_m)^{-1}(1)$.

Consequently, using $1 - \varepsilon \le 1$,
$$\mu_{\mathrm{unif}}\bigl(D^{-1}(1) \cap \Omega_1\bigr) \;=\; \mu\bigl(D^{-1}(1)\bigr)\cdot \mu_{\mathrm{unif}}(\Omega_1) \;\ge\; (1 - \varepsilon)\bigl(b \cdot 2^{-b} - b\,\delta\bigr) \;\ge\; (1 - \varepsilon) b \cdot 2^{-b} - b\,\delta. \tag{1}$$

Now apply Lemma 7 to $D$. We claim that **every** stopped prefix $\mathbf{p}$ satisfies
$$\sum_{r=1}^b p_{e_r}\bigl(R(\mathbf{p})\bigr) \;\le\; a \cdot 2^{-b}\,\mu_{\mathrm{unif}}\bigl(U(\mathbf{p})\bigr) + 2^b\,\delta. \tag{2}$$
Indeed, if $U(\mathbf{p}) = \emptyset$ then (2) is $0 \le 2^b\delta$. Otherwise consider the three prefix types:

- **Case I: $\mathbf{p}$ is $0$-sink-stopped.** Then $R(\mathbf{p}) = \emptyset$, so the left-hand side of (2) is $0$ and (2) holds trivially.

- **Case II: $\mathbf{p} = (e_1, \dots, e_s, \text{1-sink})$ is $1$-sink-stopped** ($0 \le s \le b - a - 1$, $|H_s| < b - a$).
  Take any nonempty $Q \subseteq [b]$:
  - If $Q \cap H_s \ne \emptyset$, pick $r \in Q \cap H_s$; then $r = r(e_j, S)$ for some $j \in \{1, \dots, s\}$ and $S \in \mathcal{S}$ cut at $e_j$, so by Lemma 7(3a) and Lemma 6(1), $|\Delta_Q(U(\mathbf{p}))| \le \delta$.
  - If $Q \cap H_s = \emptyset$, then $Q \subseteq [b] \setminus H_s$. Since $|[b] \setminus H_s| = b - |H_s| \ge a + 1 = d$, pick any $q \in Q$ and extend $\{q\}$ to a $d$-subset $S^* \subseteq [b] \setminus H_s$. By Lemma 7(3b), $|A_{\text{1-sink}}^{(S^*)}| < t_{\mathrm{cut}}$ and $V \setminus A_{\text{1-sink}}$ is free in $U(\mathbf{p})$, so Lemma 6(2) gives $|\Delta_Q(U(\mathbf{p}))| \le \delta$.

  Thus $|\Delta_Q(U(\mathbf{p}))| \le \delta$ for **every** nonempty $Q \subseteq [b]$. Because $U(\mathbf{p}) = R(\mathbf{p}) \subseteq D^{-1}(1) \subseteq (f^{(a,b)}_m)^{-1}(1) = \{B \ne 0^b\}$, we have $p_{0^b}(U(\mathbf{p})) = 0$. By Fourier inversion at $y = 0^b$,
  $$0 \;=\; p_{0^b}(U(\mathbf{p})) \;=\; 2^{-b}\,\mu_{\mathrm{unif}}(U(\mathbf{p})) + \frac{1}{2^b} \sum_{\emptyset \ne Q \subseteq [b]} \Delta_Q(U(\mathbf{p})) \;\ge\; 2^{-b}\,\mu_{\mathrm{unif}}(U(\mathbf{p})) - \delta,$$
  so $\mu_{\mathrm{unif}}(U(\mathbf{p})) \le 2^b\,\delta$. Hence $\sum_{r=1}^b p_{e_r}(R(\mathbf{p})) \le \mu_{\mathrm{unif}}(U(\mathbf{p})) \le 2^b\,\delta$, proving (2).

- **Case III: $\mathbf{p} = (e_1, \dots, e_s)$ is edge-stopped** ($1 \le s \le b - a$, $|H_{s-1}| < b - a \le |H_s|$).
  1. *Uniformity of $U(\mathbf{p})$:* Take any nonempty $Q \subseteq [b]$.
     - If $Q \cap H_{s-1} \ne \emptyset$, pick $r \in Q \cap H_{s-1}$; then $r = r(e_j, S)$ for some $1 \le j \le s - 1$, so Lemma 7(2a) and Lemma 6(1) give $|\Delta_Q(U(\mathbf{p}))| \le \delta$.
     - If $Q \cap H_{s-1} = \emptyset$, then $Q \subseteq [b] \setminus H_{s-1}$. Since $|[b] \setminus H_{s-1}| \ge a + 1 = d$, pick any $q \in Q$ and extend $\{q\}$ to a $d$-subset $S^* \subseteq [b] \setminus H_{s-1}$. By Lemma 7(2b), $|P_s \cap V_{S^*}| \le t_{\mathrm{cut}}$ and $V_{S^*} \setminus P_s \subseteq Z_s \cup Z_{\mathrm{unused}}$ is free in $U(\mathbf{p})$, so Lemma 6(2) gives $|\Delta_Q(U(\mathbf{p}))| \le \delta$.

     Thus $|\Delta_Q(U(\mathbf{p}))| \le \delta$ for every nonempty $Q \subseteq [b]$. By Fourier inversion, for every $r \in [b]$,
     $$p_{e_r}\bigl(R(\mathbf{p})\bigr) \;\le\; p_{e_r}\bigl(U(\mathbf{p})\bigr) \;=\; 2^{-b}\,\mu_{\mathrm{unif}}\bigl(U(\mathbf{p})\bigr) + \frac{1}{2^b}\sum_{\emptyset \ne Q \subseteq [b]} (-1)^{Q \cdot e_r} \Delta_Q\bigl(U(\mathbf{p})\bigr) \;\le\; 2^{-b}\,\mu_{\mathrm{unif}}\bigl(U(\mathbf{p})\bigr) + \delta.$$
  2. *Suppression of killed colors in $R(\mathbf{p})$:* Take any $r \in H_s$. Then $r = r(e_j, S)$ for some $j \in \{1, \dots, s\}$ and $S \in \mathcal{S}$ cut at $e_j$. By Lemma 7(2a) and Lemma 6(1), for **every** $Q \subseteq [b]$ with $r \in Q$, we have $|\Delta_Q(R(\mathbf{p}))| \le \delta$. Since $R(\mathbf{p}) \subseteq D^{-1}(1) \subseteq \{B \ne 0^b\}$, we have $p_{0^b}(R(\mathbf{p})) = 0$. Subtracting the Fourier inversion formulas at $y = e_r$ and $y = 0^b$ cancels all terms with $r \notin Q$:
     $$p_{e_r}\bigl(R(\mathbf{p})\bigr) \;=\; p_{e_r}\bigl(R(\mathbf{p})\bigr) - p_{0^b}\bigl(R(\mathbf{p})\bigr) \;=\; \frac{1}{2^b} \sum_{Q \subseteq [b]} \bigl((-1)^{Q \cdot e_r} - 1\bigr)\,\Delta_Q\bigl(R(\mathbf{p})\bigr) \;=\; -\frac{2}{2^b} \sum_{\substack{Q \subseteq [b] \\ r \in Q}} \Delta_Q\bigl(R(\mathbf{p})\bigr).$$
     Since exactly $2^{b-1}$ subsets $Q \subseteq [b]$ contain $r$, the triangle inequality gives
     $$p_{e_r}\bigl(R(\mathbf{p})\bigr) \;\le\; \frac{2}{2^b} \cdot 2^{b - 1} \cdot \delta \;=\; \delta \qquad \text{for every } r \in H_s.$$
  3. *Summing over $r \in [b]$:* Because $|H_s| \ge b - a$, there are at most $b - |H_s| \le a$ indices $r \in [b] \setminus H_s$. Combining items 1 and 2 of Case III above and using $b \le 2^b$ yields
     $$\sum_{r=1}^b p_{e_r}\bigl(R(\mathbf{p})\bigr) \;\le\; a \cdot 2^{-b}\,\mu_{\mathrm{unif}}\bigl(U(\mathbf{p})\bigr) + b\,\delta \;\le\; a \cdot 2^{-b}\,\mu_{\mathrm{unif}}\bigl(U(\mathbf{p})\bigr) + 2^b\,\delta,$$
     proving (2) in Case III as well.

Summing (2) over all possible stopped prefixes $\mathbf{p}$ and invoking Lemma 7(1) ($\sum_{\mathbf{p}} \mu_{\mathrm{unif}}(U(\mathbf{p})) = 1$ and fewer than $(3|D|)^b$ prefixes) yields
$$\mu_{\mathrm{unif}}\bigl(D^{-1}(1) \cap \Omega_1\bigr) \;=\; \sum_{\mathbf{p}} \sum_{r=1}^b p_{e_r}\bigl(R(\mathbf{p})\bigr) \;\le\; a \cdot 2^{-b} + (3|D|)^b \cdot 2^b\,\delta \;=\; a \cdot 2^{-b} + (6|D|)^b\,\delta. \tag{3}$$
Combining (1) and (3) and recalling $(1 - \varepsilon) b - a = \gamma b > 0$ gives
$$\gamma b \cdot 2^{-b} \;\le\; \bigl((6|D|)^b + b\bigr)\,\delta \;\le\; 2\,(6|D|)^b\,\delta,$$
where $b < 6^b \le (6|D|)^b$ for all $b \ge 2$ and $|D| \ge 1$. Substituting $\delta = 2^{-m/(100 d)}$ and using $|G| \ge |D|$ yields
$$(6|G|)^b \;\ge\; \frac{\gamma b}{2^{b + 1}} \cdot 2^{m / (100 d)} \quad\Longrightarrow\quad |G| \;\ge\; \frac{1}{6}\left(\frac{\gamma b}{2^{b+1}}\right)^{1/b} \cdot 2^{m / (100 b d)}. \qquad \blacksquare$$

### 5.6 Proof of Theorem 1

*Proof of Theorem 1.* Fix $0 \le \varepsilon < \varepsilon' < 1$ and choose $b = 2^k, a, d, k_1, k_2, K, \gamma$ as in §3.1 and $(f_n)_{n \ge 1}$ as in §3.3.
1. Theorem 2 gives $(f_n)_{n \ge 1} \in \mathrm{RP}_{1 - a/b}\text{-BP1} \subseteq \mathrm{RP}_{\varepsilon'}\text{-BP1}$ with linear size $O_{\varepsilon,\varepsilon'}(n)$.
2. Set $n_0 := K k_1 k_2 (100 b d + 1)^2$. For every $n \ge n_0$, we have $m(n) = \lfloor \sqrt{n / (K k_1 k_2)} \rfloor \ge 100 b d + 1$, and moreover $m(n) \ge \frac{1}{2}\sqrt{n / (K k_1 k_2)}$ (since $\lfloor x \rfloor \ge x/2$ for all $x \ge 2$). Let $G_n$ be any randomized read-once BP on $x_1, \dots, x_n$ and stochastic variables $z_1, \dots, z_{r_{\mathrm{st}}}$ computing $f_n$ with one-sided error at most $\varepsilon$. Setting the $n - N(m(n))$ dummy variables to $0$ (contracting their nodes in $G_n$, which preserves the syntactic read-once property and cannot increase size) yields a randomized read-once BP $G'_n$ computing $f^{(a,b)}_{m(n)}$ with one-sided error at most $\varepsilon$ and $|G'_n| \le |G_n|$. By Theorem 3,
   $$|G_n| \;\ge\; |G'_n| \;\ge\; c_1 \cdot 2^{c_2 \sqrt{n}}, \qquad c_1 := \frac{1}{6}\left(\frac{\gamma b}{2^{b+1}}\right)^{1/b}, \quad c_2 := \frac{1}{200 b d \sqrt{K k_1 k_2}}.$$
   Since $c_1, c_2 > 0$ depend only on $(\varepsilon, \varepsilon')$, $|G_n|$ grows super-polynomially in $n$, so $(f_n)_{n \ge 1} \notin \mathrm{RP}_\varepsilon\text{-BP1}$. Thus $\mathrm{RP}_\varepsilon\text{-BP1} \subsetneq \mathrm{RP}_{\varepsilon'}\text{-BP1}$. $\blacksquare$

---

## 6. Remarks and Scope Notes

1. **Boundary case $\varepsilon = 0$:** At $\varepsilon = 0$ and arbitrary $\varepsilon' \in (0, 1)$, Proposition 1 selects $k \ge 1$ with $2^{-k} < \varepsilon'$ and $a = b - 1 = 2^k - 1$, so $d = b$ and $K = \binom{b}{b} = 1$: a **single** periodic edge-colored 2D grid already separates $\mathrm{P}\text{-BP1} = \mathrm{RP}_0\text{-BP1}$ from $\mathrm{RP}_{\varepsilon'}\text{-BP1}$ with linear size $O_{\varepsilon'}(n)$ vs. $2^{\Omega_{\varepsilon'}(\sqrt{n})}$.
2. **Exactness of the model:** The upper bound uses only $k = \log_2 b = O_{\varepsilon,\varepsilon'}(1)$ stochastic variables tested at the root in a fixed order, whereas the lower bound holds against **arbitrary** syntactic randomized read-once BPs (allowing arbitrarily many stochastic variables interleaved arbitrarily with input variables and adaptive variable orderings). Hence the strict hierarchy holds simultaneously for both root-randomized and interleaved-randomized read-once BPs.
3. **One-sided vs. two-sided error:** Our lower bound exploits the zero-false-positive property $D^{-1}(1) \subseteq f^{-1}(1)$ (forcing $p_{0^b}(R(\mathbf{p})) = 0$). Extending the strict hierarchy to two-sided error $\mathrm{BPP}_\varepsilon\text{-BP1} \subsetneq \mathrm{BPP}_{\varepsilon'}\text{-BP1}$ for arbitrary $0 \le \varepsilon < \varepsilon' < 1/2$ is a distinct question not addressed by Problem (3) of `TR97-030`.

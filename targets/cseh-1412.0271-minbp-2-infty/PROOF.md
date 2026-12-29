# Refutation of Conjecture `co:2_infty` (`MIN BP SM RESTRICTED` with Women's Lists of Length $\le 2$)

## Main Result

We refute Conjecture `co:2_infty` of Cseh and Manlove (`arXiv:1412.0271v6`, *Discrete Optimization* **20** (2016), 62–89, `doi:10.1016/j.disopt.2016.03.002`) under $\mathrm{P} \neq \mathrm{NP}$ by proving the following stronger hardness theorem.

**Theorem 1.** *The decision problem {\sc min bp sm forbidden dec} (given an {\sc sm} instance $(G, O)$ with strict incomplete preference lists, a set of forbidden edges $P \subseteq E(G)$, $Q = \emptyset$, and an integer $K \ge 0$, decide whether there exists a matching $M \subseteq E(G) \setminus P$ with $|bp(M)| \le K$) is $\mathrm{NP}$-complete even when every woman's preference list has length at most $2$. Moreover:*
1. *Adding $3n + 9m$ isolated men (empty preference lists) ensures $|U| = |W|$ while preserving all preference list lengths on $W$ and all blocking-pair counts.*
2. *Restricting the source formula to {\sc (2,2)-e3-sat} additionally bounds every man's preference list length by at most $5$, so the problem is $\mathrm{NP}$-complete even for $(2, 5)$-instances (women's lists of length $\le 2$, men's lists of length $\le 5$).*

**Corollary 2.** *{\sc min bp sm restricted} is $\mathrm{NP}$-hard (even with $Q = \emptyset$ and every woman's preference list of length at most $2$), so Conjecture `co:2_infty` is false unless $\mathrm{P} = \mathrm{NP}$.*

*(Note on conventions: As in Section 1–2 and Theorems `th:minbp33` and `th:minbp22` of Cseh–Manlove `1412.0271v6`, preference lists are strict and incomplete, a valid matching $M$ satisfies $M \cap P = \emptyset$ and $Q \subseteq M$, and any edge $uw \in E(G) \setminus M$—including edges in $P$—blocks $M$ iff each of $u, w$ is either unmatched in $M$ or strictly prefers the other to its partner in $M$.)*

---

## Proof of Theorem 1

Membership in $\mathrm{NP}$ is immediate: given a matching $M \subseteq E(G)$, checking $M \cap P = \emptyset$, matching feasibility, and $|bp(M)| \le K$ takes $O(|E(G)|)$ time.

For $\mathrm{NP}$-hardness, we reduce from {\sc 3-sat}. Let $\varphi$ be a 3-CNF formula with $n$ variables $X = \{x_1, \dots, x_n\}$ and $m$ clauses $\mathcal{C} = \{C_1, \dots, C_m\}$, where each clause $C_j = (\ell_{j,0} \vee \ell_{j,1} \vee \ell_{j,2})$ is a triple of literals (repetitions allowed; variables with zero occurrences allowed). If $m = 0$, $\varphi$ is trivially satisfiable and we output a trivial yes-instance; assume $m \ge 0$ in general (the construction works even for $m = 0$).

We index the $3m$ literal occurrences by $O_{\varphi} = \{(j, i) : 1 \le j \le m,\, i \in \{0, 1, 2\}\}$. For each variable $x \in X$ and polarity $s \in \{\mathrm{T}, \mathrm{F}\}$, let $O(x, s) \subseteq O_{\varphi}$ be the set of occurrences of the positive literal $x$ (if $s = \mathrm{T}$) or the negative literal $\neg x$ (if $s = \mathrm{F}$). Fix an arbitrary linear ordering of each set $O(x, s)$.

### Construction of $\mathcal{I} = (G, O, P, K)$

Set $Q = \emptyset$ and target bound
$$K = n + 4m.$$
The bipartite graph $G = (U \cup W, E)$ consists of three types of gadgets. Every preference list below is strictly ordered from most preferred (left) to least preferred (right); forbidden edges (elements of $P$) are explicitly listed.

#### 1. Variable gadget (for each $x \in X$)
Create $3$ men $\{u_x, \bar{u}_x, v_x\}$ and $6$ women $\{z_x, \bar{z}_x, f_x, \bar{f}_x, m^v_{x,0}, m^v_{x,1}\}$:
- **Women's lists (all length $\le 2$):**
  - $z_x : u_x, v_x$
  - $\bar{z}_x : \bar{u}_x, v_x$
  - $f_x : u_x$
  - $\bar{f}_x : \bar{u}_x$
  - $m^v_{x,0} : v_x$
  - $m^v_{x,1} : v_x$
- **Men's lists:**
  - $v_x : z_x, \bar{z}_x, m^v_{x,0}, m^v_{x,1}$
  - $u_x : z_x,\; \big(w_{2,o}\big)_{o \in O(x,\mathrm{T})},\; f_x$
  - $\bar{u}_x : \bar{z}_x,\; \big(w_{2,o}\big)_{o \in O(x,\mathrm{F})},\; \bar{f}_x$
- **Forbidden edges:** $v_x m^v_{x,0},\; v_x m^v_{x,1} \in P$.

*(Here the women $w_{2,o}$ come from the occurrence gadgets below; each edge $u_x w_{2,o}$ and $\bar{u}_x w_{2,o}$ is in $P$.)*

#### 2. Occurrence / fanout gadget (for each $o = (j, i) \in O_{\varphi}$)
Let $u_o \in \{u_x, \bar{u}_x\}$ denote the master man corresponding to the literal $\ell_{j,i}$ (namely $u_x$ if $\ell_{j,i} = x$, and $\bar{u}_x$ if $\ell_{j,i} = \neg x$), let $f_o \in \{f_x, \bar{f}_x\}$ and $z_o \in \{z_x, \bar{z}_x\}$ be its corresponding $f$- and $z$-women, and let $a_{j,i}$ be the clause man defined in the clause gadget below. Create $2$ men $\{m_{1,o}, m_{2,o}\}$ and $4$ women $\{x_o, w_{1,o}, w_{2,o}, w_{3,o}\}$:
- **Women's lists (all length $2$):**
  - $x_o : m_{1,o}, a_{j,i}$
  - $w_{1,o} : m_{2,o}, m_{1,o}$
  - $w_{2,o} : m_{2,o}, u_o$
  - $w_{3,o} : m_{1,o}, m_{2,o}$
- **Men's lists:**
  - $m_{1,o} : w_{1,o}, w_{3,o}, x_o$
  - $m_{2,o} : w_{1,o}, w_{2,o}, w_{3,o}$
- **Forbidden edges:** $a_{j,i} x_o,\; u_o w_{2,o},\; m_{1,o} w_{3,o},\; m_{2,o} w_{3,o} \in P$.

#### 3. Clause gadget (for each $j \in \{1, \dots, m\}$)
Create $5$ men $\{a_{j,0}, a_{j,1}, a_{j,2}, p_{j,1}, p_{j,3}\}$ and $8$ women $\{b_{j,0}, b_{j,1}, b_{j,2}, p_{j,2}, p_{j,0a}, p_{j,0b}, r_{j,1a}, r_{j,1b}\}$:
- **Women's lists (all length $\le 2$):**
  - $b_{j,0} : a_{j,0}, p_{j,1}$
  - $b_{j,1} : a_{j,1}, p_{j,1}$
  - $b_{j,2} : a_{j,2}, p_{j,3}$
  - $p_{j,2} : p_{j,1}, p_{j,3}$
  - $p_{j,0a} : p_{j,1}$, $\quad p_{j,0b} : p_{j,1}$
  - $r_{j,1a} : p_{j,3}$, $\quad r_{j,1b} : p_{j,3}$
- **Men's lists:**
  - $p_{j,1} : b_{j,0}, b_{j,1}, p_{j,2}, p_{j,0a}, p_{j,0b}$
  - $p_{j,3} : p_{j,2}, b_{j,2}, r_{j,1a}, r_{j,1b}$
  - $a_{j,i} : b_{j,i}, x_{(j,i)}$ for each $i \in \{0, 1, 2\}$
- **Forbidden edges:** $p_{j,1} p_{j,0a},\; p_{j,1} p_{j,0b},\; p_{j,3} r_{j,1a},\; p_{j,3} r_{j,1b} \in P$. (The edges $a_{j,i} x_{(j,i)}$ are already placed in $P$ by the occurrence gadgets.)

### Basic Properties

- **Simplicity and symmetry:** Each occurrence $o = (j, i)$ introduces distinct vertices $x_o, w_{1,o}, w_{2,o}, w_{3,o}$, so $G$ is a simple bipartite graph with no parallel edges (even if a clause contains repeated literals). Every edge appears consistently in the preference lists of both endpoints.
- **Polynomial size:** $|U| = 3n + 11m$, $|W| = 6n + 20m$, $|E| = 8n + 36m$, $|P| = 2n + 16m$, computable in linear time from $\varphi$. (Adding $3n + 9m$ isolated men with empty preference lists achieves $|U| = |W| = 6n + 20m$ without altering $E$, $P$, any woman's list, or $|bp(M)|$ for any matching $M$.)
- **Degree bounds:** Every woman in $W$ has preference list length at most $2$ (every woman has degree $1$ or $2$). The maximum preference list length of a man is $\max(5,\, 2 + \max_{x, s} |O(x, s)|)$ (from $p_{j,1}$, $v_x$, $u_x$, $\bar{u}_x$, $m_{1,o}$, $m_{2,o}$, $a_{j,i}$, $p_{j,3}$ having lengths $5, 4, 2+|O(x,\mathrm{T})|, 2+|O(x,\mathrm{F})|, 3, 3, 2, 4$ respectively). In particular, when $\varphi$ is an instance of {\sc (2,2)-e3-sat} (which is $\mathrm{NP}$-complete; Berman–Karpinski–Scott 2003, cited as `[BKS03]` in `1412.0271v6`), $|O(x, s)| = 2$ for every $(x, s)$, so every man's list has length at most $5$.

---

### Disjoint Edge Partition

Since every edge of $G$ is incident to a unique woman in $W$, partitioning $W$ partitions $E(G)$ into pairwise disjoint subsets:
1. For each $x \in X$: $E_x$ = all edges incident to $\{z_x, \bar{z}_x, f_x, \bar{f}_x, m^v_{x,0}, m^v_{x,1}\}$ ($8$ edges).
2. For each $o = (j, i) \in O_\varphi$: $E_o = E_o^{\mathrm{int}} \cup \{e_o^{\mathrm{link}}\}$, where $E_o^{\mathrm{int}}$ consists of the $7$ edges incident to $\{w_{1,o}, w_{2,o}, w_{3,o}\}$ together with $m_{1,o} x_o$, and $e_o^{\mathrm{link}} = a_{j,i} x_o$ ($8$ edges total).
3. For each $j \in \{1, \dots, m\}$: $E_j$ = all edges incident to $\{b_{j,0}, b_{j,1}, b_{j,2}, p_{j,2}, p_{j,0a}, p_{j,0b}, r_{j,1a}, r_{j,1b}\}$ ($12$ edges).

Hence for every valid matching $M \subseteq E(G) \setminus P$,
$$|bp(M)| = \sum_{x \in X} |bp(M) \cap E_x| + \sum_{j=1}^{m} |bp(M) \cap E_j| + \sum_{o \in O_\varphi} |bp(M) \cap E_o|. \tag{1}$$

---

### Gadget Lemmas

Throughout, $M$ denotes any matching in $G$ with $M \cap P = \emptyset$.

**Lemma 1 (Variable gadget).** *For every $x \in X$, $|bp(M) \cap E_x| \ge 1$. Moreover, if $|bp(M) \cap E_x| = 1$, then $v_x$ is matched to either $z_x$ or $\bar{z}_x$: if $v_x z_x \in M$ then $u_x f_x \in M$, and if $v_x \bar{z}_x \in M$ then $\bar{u}_x \bar{f}_x \in M$.*

*Proof.* Since $v_x m^v_{x,0}, v_x m^v_{x,1} \in P$, the man $v_x$ is either unmatched or matched to one of $z_x, \bar{z}_x$.
- If $v_x$ is unmatched, then both $m^v_{x,0}$ and $m^v_{x,1}$ are unmatched (each has degree $1$), so both $v_x m^v_{x,0}$ and $v_x m^v_{x,1}$ block $M$, giving $|bp(M) \cap E_x| \ge 2$.
- If $v_x z_x \in M$, then $u_x z_x \notin M$. Since $z_x$ is first on $u_x$'s list and $z_x$ prefers $u_x$ to $v_x$, the edge $u_x z_x$ blocks $M$, so $|bp(M) \cap E_x| \ge 1$. Because $u_x z_x \notin M$ and every edge $u_x w_{2,o}$ lies in $P$, the man $u_x$ is either matched to $f_x$ or unmatched. If $u_x$ is unmatched, then $f_x$ (degree $1$) is also unmatched, so $u_x f_x$ also blocks $M$, giving $|bp(M) \cap E_x| \ge 2$. Thus $|bp(M) \cap E_x| = 1$ forces $u_x f_x \in M$.
- If $v_x \bar{z}_x \in M$, the exact same argument with $(\bar{u}_x, \bar{z}_x, \bar{f}_x)$ shows $|bp(M) \cap E_x| \ge 1$, and equality forces $\bar{u}_x \bar{f}_x \in M$. $\square$

**Lemma 2 (Occurrence gadget).** *For every $o = (j, i) \in O_\varphi$:*
1. *$|bp(M) \cap E_o| \ge |bp(M) \cap E_o^{\mathrm{int}}| \ge 1$.*
2. *If $u_o f_o \in M$ and $a_{j,i}$ is unmatched in $M$, then $|bp(M) \cap E_o| \ge 2$.*

*Proof.* Observe that $w_{3,o}$ is always unmatched (both $m_{1,o} w_{3,o}$ and $m_{2,o} w_{3,o}$ are in $P$), $m_{1,o}$ can only be matched to $w_{1,o}$ or $x_o$ (or unmatched), and $m_{2,o}$ can only be matched to $w_{1,o}$ or $w_{2,o}$ (or unmatched).

1. If $m_{1,o} w_{1,o} \notin M$, then $m_{1,o}$ is matched to $x_o$ or unmatched; in either case $m_{1,o}$ prefers $w_{3,o}$ to its match (or is unmatched), and $w_{3,o}$ is unmatched, so $m_{1,o} w_{3,o} \in bp(M) \cap E_o^{\mathrm{int}}$. If $m_{1,o} w_{1,o} \in M$, then $m_{2,o} w_{1,o} \notin M$, so $m_{2,o}$ is matched to $w_{2,o}$ or unmatched; in either case $m_{2,o}$ prefers $w_{1,o}$ to its match (or is unmatched), and $w_{1,o}$ prefers $m_{2,o}$ to $m_{1,o}$, so $m_{2,o} w_{1,o} \in bp(M) \cap E_o^{\mathrm{int}}$. Hence $|bp(M) \cap E_o^{\mathrm{int}}| \ge 1$.
2. Suppose $u_o f_o \in M$ and $a_{j,i}$ is unmatched.
   - *Case $m_{1,o} w_{1,o} \in M$:* As above, $m_{2,o} w_{1,o} \in bp(M) \cap E_o^{\mathrm{int}}$. Moreover, $m_{1,o} x_o \notin M$ and $a_{j,i} x_o \in P$, so $x_o$ is unmatched; since $a_{j,i}$ is also unmatched, $e_o^{\mathrm{link}} = a_{j,i} x_o \in bp(M) \cap E_o$. These two edges are distinct, so $|bp(M) \cap E_o| \ge 2$.
   - *Case $m_{1,o} w_{1,o} \notin M$:* As above, $m_{1,o} w_{3,o} \in bp(M) \cap E_o^{\mathrm{int}}$.
     - If $m_{2,o} w_{2,o} \in M$, then $w_{1,o}$ is unmatched (neither $m_{1,o}$ nor $m_{2,o}$ matches it), and $m_{2,o}$ prefers $w_{1,o}$ to $w_{2,o}$, so $m_{2,o} w_{1,o} \in bp(M) \cap E_o^{\mathrm{int}}$.
     - If $m_{2,o} w_{2,o} \notin M$, then $w_{2,o}$ is unmatched (as $u_o w_{2,o} \in P$), and $u_o$ prefers $w_{2,o}$ to $f_o$, so $u_o w_{2,o} \in bp(M) \cap E_o^{\mathrm{int}}$.
     In both subcases we have two distinct blocking edges in $E_o^{\mathrm{int}}$, so $|bp(M) \cap E_o| \ge 2$. $\square$

**Lemma 3 (Clause gadget).** *For every $j \in \{1, \dots, m\}$, $|bp(M) \cap E_j| \ge 1$. Moreover, if $|bp(M) \cap E_j| = 1$, then at least one of $a_{j,0}, a_{j,1}, a_{j,2}$ is unmatched in $M$.*

*Proof.* For each $i \in \{0, 1, 2\}$, since $a_{j,i} x_{(j,i)} \in P$, the man $a_{j,i}$ is matched to $b_{j,i}$ if and only if he is matched at all.
- If some $a_{j,i}$ is unmatched, then $a_{j,i} b_{j,i} \notin M$. Since $b_{j,i}$ is first on $a_{j,i}$'s list and $a_{j,i}$ is first on $b_{j,i}$'s list, the edge $a_{j,i} b_{j,i}$ blocks $M$, so $|bp(M) \cap E_j| \ge 1$.
- If all three of $a_{j,0}, a_{j,1}, a_{j,2}$ are matched, then $a_{j,0} b_{j,0}, a_{j,1} b_{j,1}, a_{j,2} b_{j,2} \in M$, so $b_{j,0}, b_{j,1}, b_{j,2}$ are unavailable to $p_{j,1}$ and $p_{j,3}$. Because $p_{j,1} p_{j,0a}, p_{j,1} p_{j,0b}, p_{j,3} r_{j,1a}, p_{j,3} r_{j,1b} \in P$, the only remaining allowed edges incident to $\{p_{j,1}, p_{j,3}\}$ are $p_{j,1} p_{j,2}$ and $p_{j,3} p_{j,2}$, which share the woman $p_{j,2}$. Hence at least one of $p_{j,1}, p_{j,3}$ is unmatched. If $p_{j,1}$ is unmatched, both $p_{j,1} p_{j,0a}$ and $p_{j,1} p_{j,0b}$ block $M$ (both women have degree $1$); if $p_{j,3}$ is unmatched, both $p_{j,3} r_{j,1a}$ and $p_{j,3} r_{j,1b}$ block $M$. In either case $|bp(M) \cap E_j| \ge 2$.

Thus $|bp(M) \cap E_j| \ge 1$ always, and $|bp(M) \cap E_j| = 1$ implies at least one $a_{j,i}$ is unmatched. $\square$

---

### Equivalence: $\varphi$ Is Satisfiable $\iff$ $\exists M \subseteq E(G) \setminus P$ with $|bp(M)| \le n + 4m$

**($\Rightarrow$) Completeness.** Suppose $\tau : X \to \{\mathrm{T}, \mathrm{F}\}$ satisfies $\varphi$. For each clause $C_j$, fix an index $i_j \in \{0, 1, 2\}$ such that $\ell_{j,i_j}$ evaluates to $\mathrm{T}$ under $\tau$. Define the matching $M$ as the union of:
1. For each $x \in X$:
   - if $\tau(x) = \mathrm{T}$, add $\{u_x z_x,\, v_x \bar{z}_x,\, \bar{u}_x \bar{f}_x\}$;
   - if $\tau(x) = \mathrm{F}$, add $\{\bar{u}_x \bar{z}_x,\, v_x z_x,\, u_x f_x\}$.
2. For each clause $j \in \{1, \dots, m\}$:
   - if $i_j = 0$, add $\{p_{j,1} b_{j,0},\, p_{j,3} p_{j,2},\, a_{j,1} b_{j,1},\, a_{j,2} b_{j,2}\}$;
   - if $i_j = 1$, add $\{p_{j,1} b_{j,1},\, p_{j,3} p_{j,2},\, a_{j,0} b_{j,0},\, a_{j,2} b_{j,2}\}$;
   - if $i_j = 2$, add $\{p_{j,1} p_{j,2},\, p_{j,3} b_{j,2},\, a_{j,0} b_{j,0},\, a_{j,1} b_{j,1}\}$.
3. For each occurrence $o = (j, i) \in O_\varphi$:
   - if $\ell_{j,i}$ evaluates to $\mathrm{T}$ under $\tau$ (so $u_o$ is matched to $z_o$), add $\{m_{1,o} x_o,\, m_{2,o} w_{1,o}\}$;
   - if $\ell_{j,i}$ evaluates to $\mathrm{F}$ under $\tau$ (so $u_o$ is matched to $f_o$), add $\{m_{1,o} w_{1,o},\, m_{2,o} w_{2,o}\}$.

Every vertex appears in at most one edge of $M$ (each $u_o, v_x, \bar{u}_x, z_x, \bar{z}_x, f_x, \bar{f}_x$ appears in exactly one edge of (1) and none of (2)–(3); each $a_{j,i}, b_{j,i}, p_{j,1}, p_{j,2}, p_{j,3}$ appears in at most one edge of (2) and none of (1),(3); each $m_{1,o}, m_{2,o}, w_{1,o}, w_{2,o}, x_o$ appears in at most one edge of (3) and none of (1)–(2)), and clearly $M \cap P = \emptyset$.

Now count the blocking edges in each part of (1):
- **Variable part $E_x$:** If $\tau(x) = \mathrm{T}$, then $u_x, z_x, \bar{f}_x$ receive their first choices (so $u_x z_x, v_x z_x, \bar{u}_x \bar{f}_x$ cannot block, and $u_x f_x$ does not block because $u_x$ prefers $z_x$ to $f_x$), $v_x$ prefers $z_x$ to $m^v_{x,0}, m^v_{x,1}$ and prefers $\bar{z}_x$ to $m^v_{x,0}, m^v_{x,1}$ (so $v_x m^v_{x,0}, v_x m^v_{x,1}$ do not block), and only $\bar{u}_x \bar{z}_x$ blocks. Symmetrically, if $\tau(x) = \mathrm{F}$, only $u_x z_x$ blocks. Thus $|bp(M) \cap E_x| = 1$.
- **Clause part $E_j$:** For each $i \neq i_j$, $a_{j,i} b_{j,i} \in M$ gives both endpoints their first choice (blocking neither $a_{j,i} b_{j,i}$ nor $p_{j,1} b_{j,i}$ nor $p_{j,3} b_{j,i}$). Both $p_{j,1}$ and $p_{j,3}$ are matched strictly above their forbidden pendants $p_{j,0a}, p_{j,0b}, r_{j,1a}, r_{j,1b}$.
  - If $i_j = 0$: $p_{j,1}$ gets its first choice $b_{j,0}$ and $p_{j,3}$ gets its first choice $p_{j,2}$, so only $a_{j,0} b_{j,0}$ blocks.
  - If $i_j = 1$: $p_{j,1}$ gets $b_{j,1}$ (beating $p_{j,2}, p_{j,0a}, p_{j,0b}$, while $b_{j,0}$ got $a_{j,0}$) and $p_{j,3}$ gets its first choice $p_{j,2}$, so only $a_{j,1} b_{j,1}$ blocks.
  - If $i_j = 2$: $p_{j,1}$ gets $p_{j,2}$ (beating $p_{j,0a}, p_{j,0b}$, while $b_{j,0}, b_{j,1}$ got $a_{j,0}, a_{j,1}$), $p_{j,2}$ gets its first choice $p_{j,1}$ (so $p_{j,3} p_{j,2}$ does not block), and $p_{j,3}$ gets $b_{j,2}$ (beating $r_{j,1a}, r_{j,1b}$), so only $a_{j,2} b_{j,2}$ blocks.
  Thus $|bp(M) \cap E_j| = 1$.
- **Occurrence part $E_o$ ($o = (j, i)$):**
  - If $\ell_{j,i}$ evaluates to $\mathrm{T}$: $u_o$ is matched to its first choice $z_o$ (so $u_o w_{2,o}$ does not block); $m_{2,o}$ and $w_{1,o}$ receive their first choices in $m_{2,o} w_{1,o}$ (so $m_{1,o} w_{1,o}, m_{2,o} w_{2,o}, m_{2,o} w_{3,o}$ do not block); $x_o$ receives its first choice $m_{1,o}$ (so $e_o^{\mathrm{link}} = a_{j,i} x_o$ does not block); only $m_{1,o} w_{3,o}$ blocks (as $m_{1,o}$ prefers $w_{3,o}$ to $x_o$ and $w_{3,o}$ is unmatched). Thus $|bp(M) \cap E_o| = 1$.
  - If $\ell_{j,i}$ evaluates to $\mathrm{F}$: since $\ell_{j,i_j}$ is true, we have $i \neq i_j$, so $a_{j,i}$ is matched to its first choice $b_{j,i}$ (hence $e_o^{\mathrm{link}} = a_{j,i} x_o$ does not block); $m_{1,o}$ gets its first choice $w_{1,o}$ (so $m_{1,o} w_{3,o}, m_{1,o} x_o$ do not block); $w_{2,o}$ gets its first choice $m_{2,o}$ (so $u_o w_{2,o}$ does not block); $m_{2,o}$ prefers $w_{2,o}$ to $w_{3,o}$ (so $m_{2,o} w_{3,o}$ does not block); only $m_{2,o} w_{1,o}$ blocks (as $m_{2,o}$ prefers $w_{1,o}$ to $w_{2,o}$ and $w_{1,o}$ prefers $m_{2,o}$ to $m_{1,o}$). Thus $|bp(M) \cap E_o| = 1$.

By (1), $|bp(M)| = n + m + 3m = n + 4m = K$.

**($\Leftarrow$) Soundness.** Suppose $M \subseteq E(G) \setminus P$ satisfies $|bp(M)| \le n + 4m$. By (1) and Lemmas 1, 2(1), and 3, each of the $n + m + 3m$ summands in (1) is at least $1$. Therefore every single summand must equal $1$:
- $|bp(M) \cap E_x| = 1$ for all $x \in X$,
- $|bp(M) \cap E_j| = 1$ for all $j \in \{1, \dots, m\}$,
- $|bp(M) \cap E_o| = 1$ for all $o \in O_\varphi$.

By Lemma 1, for each $x \in X$, $v_x$ is matched to exactly one of $z_x, \bar{z}_x$. Define a truth assignment $\tau : X \to \{\mathrm{T}, \mathrm{F}\}$ by
$$\tau(x) = \begin{cases} \mathrm{F} & \text{if } v_x z_x \in M, \\ \mathrm{T} & \text{if } v_x \bar{z}_x \in M. \end{cases}$$
By Lemma 1, if $\tau(x) = \mathrm{F}$ then $u_x f_x \in M$, and if $\tau(x) = \mathrm{T}$ then $\bar{u}_x \bar{f}_x \in M$. In other words, for every occurrence $o = (j, i) \in O_\varphi$, if $\ell_{j,i}$ evaluates to $\mathrm{F}$ under $\tau$, then $u_o f_o \in M$.

Now consider any clause $C_j$. Since $|bp(M) \cap E_j| = 1$, Lemma 3 yields an index $i \in \{0, 1, 2\}$ such that $a_{j,i}$ is unmatched in $M$. Let $o = (j, i)$. If $\ell_{j,i}$ evaluated to $\mathrm{F}$ under $\tau$, we would have $u_o f_o \in M$ and $a_{j,i}$ unmatched, so Lemma 2(2) would give $|bp(M) \cap E_o| \ge 2$, a contradiction. Therefore $\ell_{j,i}$ evaluates to $\mathrm{T}$ under $\tau$, and $\tau$ satisfies $C_j$. Since $j$ was arbitrary, $\tau$ satisfies $\varphi$. $\square$

---

## Verification

Exact zero-float pure-stdlib verification in [verify.py](verify.py) (`.venv/bin/python -B -W error -u targets/cseh-1412.0271-minbp-2-infty/verify.py`):
- **Suite 1 (Variable gadget exhaustion):** Exhaustively enumerates all feasible matchings on a variable gadget (for $0, 1, 2$ occurrences per polarity), verifying Lemma 1 and exact `bp = 1` attainment for both truth values.
- **Suite 2 (Occurrence gadget exhaustion):** Exhaustively enumerates all feasible matchings on an occurrence gadget under all combinations of $u_o \in \{z_o, f_o, \text{unmatched}\}$ and $a_{j,i} \in \{b_{j,i}, \text{unmatched}\}$, verifying Lemma 2(1), Lemma 2(2), and exact `bp = 1` attainment in all three honest states.
- **Suite 3 (Clause gadget exhaustion):** Exhaustively enumerates all feasible matchings on a clause gadget, verifying Lemma 3 and exact `bp = 1` attainment for all three choices $i_j \in \{0, 1, 2\}$.
- **Suite 4 (Full instance reduction + exact solver):** Builds the full instance (with and without `|U| = |W|` isolated-man padding), checks simplicity, preference symmetry, woman list lengths $\le 2$, man list lengths $\le 2 + \max_{x,s}|O(x,s)|$ (and $\le 5$ on `(2,2)-E3-SAT` instances), disjointness of $E(G)$ partition, and verifies the exact equivalence via an exact zero-float block-decomposition solver (enumerating all allowed assignments of shared men `{u_x, \bar{u}_x, a_{j,i}}` and exact minima within every variable, occurrence, and clause block, comparing against brute-force `3-SAT`) on SAT and UNSAT instances including repeated literals, zero-occurrence variables, `(2,2)-E3-SAT`-bounded instances, and 20 random 3-SAT instances, plus explicit forward-matching witness verification on a 6-variable, 8-clause `(2,2)-E3-SAT` formula.

## References

- Á. Cseh and D. F. Manlove, *Stable Marriage and Roommates problems with restricted edges: Complexity and approximability*, *Discrete Optimization* **20** (2016), 62–89 (`doi:10.1016/j.disopt.2016.03.002`; conference version *SAGT 2015*, *LNCS*, pp. 15–26, `doi:10.1007/978-3-662-48433-3_2`; `arXiv:1412.0271v6`).
- P. Berman, M. Karpinski, and A. D. Scott, *Approximation hardness of short symmetric instances of MAX-3SAT*, Electronic Colloquium on Computational Complexity (ECCC) Report TR03-049, 2003 (cited as `[BKS03]` in `arXiv:1412.0271v6`).

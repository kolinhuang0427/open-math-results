# NP-Completeness of Minimum Hitting Set for Diagonal-Touching Rectangles and Unweighted Clique Cover for Max Point-Tolerance (Hook) Graphs

## Theorem 1

The **Minimum Hitting Set (`MHS`)** problem for **diagonal-touching** families of axis-parallel rectangles (Correa–Feuilloley–Pérez-Lantero–Soto, `arXiv:1309.6659v2`, *Discrete & Computational Geometry* **53**(2):344–365, 2015, `doi:10.1007/s00454-014-9661-y`, Definition `def-classes` L140 & Section *Discussion* L980) is **NP-complete** — even in **strict general position**, where every rectangle has non-empty interior, its upper-right corner lies on the diagonal $D = \{(x, -x) : x \in \mathbb{R}\}$ and its other three corners lie strictly below $D$, and all $3|\mathcal{R}|$ defining integer coordinates ($x$-left, $x$-right $= -y$-top, $-y$-bottom) are pairwise distinct. The hardness holds identically whether rectangles are treated as **closed** or **open** and whether hitting points lie in $\mathbb{R}^2$ or $\mathbb{Z}^2$.

## Corollary 1

1. **`MHS` on all rectangle classes of `arXiv:1309.6659v2`:** Since every diagonal-touching family (after rotating so the touching corner is upper-right) belongs to the `diagonal-corner-separated`, `diagonal-splitting`, `diagonal-lower-intersecting`, and `diagonal-intersecting` families (`arXiv:1309.6659v2` L147, L173), `MHS` is **NP-complete** on all five classes. *(Note: the widest `diagonal-intersecting` class was previously shown NP-complete by Mudgal–Pandit, COCOA 2015, `doi:10.1007/978-3-319-26626-8_10`.)*
2. **Unweighted Minimum Clique Cover on Max Point-Tolerance (MPT) / Hook Graphs:** The **unweighted Minimum Clique Cover** problem on **max point-tolerance (MPT) graphs** (equivalently, **hook graphs** / $\mathrm{And}(1)$ graphs; Catanzaro et al., `arXiv:1508.03810v1`, *Discrete Applied Mathematics* **216**:84–97, 2017, `doi:10.1016/j.dam.2015.08.019`, L148 & L1282) is **NP-complete**, both when a geometric (pointed-interval / linear L-system / diagonal-touching) representation is given as part of the input and when only the abstract graph is given.

*(Explicit non-claims: fixed $k$-coloring on MPT graphs, recognition of MPT/hook/diagonal-intersecting classes, and tightening duality gap bounds remain open.)*

---

## Proof of Theorem 1

### 1. Membership in $\mathsf{NP}$

A family $\mathcal{R}$ of $R$ closed axis-parallel rectangles touching $D: y = -x$ at their upper-right corners is specified by $R$ triples $(a_k, c_k, b_k)$ with $a_k \le c_k \le b_k$, where rectangle $r_k = [a_k, c_k] \times [-b_k, -c_k]$ contains $(p, -q) \in \mathbb{R}^2$ iff $a_k \le p \le c_k \le q \le b_k$. By taking maximal coordinates in the canonical cell decomposition induced by the $2R$ vertical lines $x \in \{a_k, c_k\}$ and $2R$ horizontal lines $y \in \{-c_k, -b_k\}$ (with cell midpoints if rectangles are open), any hitting set of size $K$ yields a hitting set of size at most $K$ among $O(R^2)$ rational candidate points of polynomial bit-length. A verifier checks in polynomial time that the certificate contains at most $K$ points and hits every rectangle $r_k \in \mathcal{R}$. Thus `MHS` is in $\mathsf{NP}$.

*(Remark on open/closed equivalence: for our reduced general-position family below, we prove directly that every YES-instance admits a hitting set hitting every rectangle strictly in its open interior $a'_k < p < c'_k < q < b'_k$, while every NO-instance has no hitting set even for closed rectangles in $\mathbb{R}^2$. Hence membership in $\mathsf{NP}$ and $\mathsf{NP}$-hardness hold simultaneously for closed and open rectangles over both $\mathbb{R}^2$ and $\mathbb{Z}^2$.)*

---

### 2. Intermediate Problem: `PERM-BL`

Define the decision problem **`PERM-BL`** as follows:
- **Instance:** A positive integer $N$, a set $\mathcal{B}$ of triples $(a, c, h)$ with $1 \le a \le c \le N$ and $1 \le h \le N$, and a set $\mathcal{L}$ of triples $(a, u, v)$ with $1 \le a \le N$ and $1 \le u \le v \le N$.
- **Question:** Does there exist a permutation $\pi : \{1, \dots, N\} \to \{1, \dots, N\}$ such that:
  - for every $(a, c, h) \in \mathcal{B}$, there exists $i \in \{a, \dots, c\}$ with $\pi(i) \le h$; and
  - for every $(a, u, v) \in \mathcal{L}$, there exists $i \in \{1, \dots, a\}$ with $u \le \pi(i) \le v$?

We reduce `3-SAT` $\le_p$ `(\le 2, 1)-{2, 3}-SAT` $\le_p$ `PERM-BL` $\le_p$ general-position diagonal-touching `MHS`.

---

### 3. Step 1: `3-SAT` $\le_p$ `$(\le 2, 1)$-\{2, 3\}-SAT`

Let $\Phi$ be any `3-SAT` formula (clauses of size at most $3$). Perform the following standard polynomial-time preprocessing:
1. Remove duplicate literals inside each clause and discard any tautological clause containing both $x$ and $\bar{x}$.
2. Repeatedly apply unit propagation (if a clause has size $1$, assign its literal to true, delete satisfied clauses, and delete its negation from remaining clauses) and pure-literal elimination (if a variable appears with only one polarity, assign it to satisfy all clauses containing it and delete those clauses).
3. If an empty clause arises, output a fixed trivial NO-instance (e.g., $N = 2$, $\mathcal{B} = \{(1, 1, 1), (2, 2, 1)\}$, $\mathcal{L} = \emptyset$). If no clauses remain, output a fixed trivial YES-instance (e.g., $N = 1$, $\mathcal{B} = \mathcal{L} = \emptyset$).
4. Otherwise, every remaining clause has size $2$ or $3$ with distinct variables, and every active variable occurs at least once positively and at least once negatively. For each variable $x$ with $d \ge 4$ total occurrences, introduce $d$ fresh variables $y_1, \dots, y_d$, replace the $i$-th occurrence of $x$ (resp. $\bar{x}$) by $y_i$ (resp. $\bar{y}_i$), and append the implication cycle of $d$ clauses $(\bar{y}_1 \lor y_2) \land (\bar{y}_2 \lor y_3) \land \dots \land (\bar{y}_d \lor y_1)$. Since $d \ge 4$, the two variables in each added $2$-clause are distinct; the cycle forces $y_1 = \dots = y_d$, preserving satisfiability; and each $y_i$ has total occurrence count $3$ (one positive and one negative from the cycle, plus one from its original clause).
5. Finally, every variable now has $(\#\text{pos}, \#\text{neg}) \in \{(1, 1), (2, 1), (1, 2)\}$. For each variable of type $(1, 2)$, negate all of its occurrences (swapping $x \leftrightarrow \bar{x}$).

The resulting formula $\Psi = \bigwedge_{r=1}^m C_r$ over variables $x_1, \dots, x_n$ is equisatisfiable with $\Phi$, has polynomial size, every clause $C_r$ has size $|C_r| \in \{2, 3\}$ with distinct variables, and every variable $x_t$ has $(|P_t|, |N_t|) \in \{(1, 1), (2, 1)\}$, where $P_t$ and $N_t$ denote the sets of positive and negative literal occurrences of $x_t$, respectively.

---

### 4. Step 2: `$(\le 2, 1)$-\{2, 3\}-SAT` $\le_p$ `PERM-BL`

Let $M := \sum_{r=1}^m |C_r| = \sum_{t=1}^n d_t$ (where $d_t := |P_t| + |N_t| \in \{2, 3\}$), and set $N := 2M$. We build an instance $(N, \mathcal{B}, \mathcal{L})$ of `PERM-BL` with $O(M)$ constraints as follows.

Partition the value set $\{1, \dots, 2M\}$ into $n$ consecutive variable blocks: variable $x_t$ owns the $2d_t$ values $\{v_t + 1, \dots, v_t + 2d_t\}$ (where $v_1 = 0$ and $v_{t+1} = v_t + 2d_t$), further subdivided into $d_t$ adjacent pairs $\{v_t + 2k + 1, v_t + 2k + 2\}$ ($0 \le k < d_t$), one pair $P_{r,j}$ for each literal occurrence $(r, j)$ of $x_t$. Partition the left half of slots $\{1, \dots, M\}$ into $n$ consecutive variable slot blocks $I_t := \{s_t + 1, \dots, s_t + d_t\}$ (where $s_1 = 0$ and $s_{t+1} = s_t + d_t$), and partition the right half of slots $\{M + 1, \dots, 2M\}$ into $m$ consecutive clause slot blocks $T_r := \{c_r + 1, \dots, c_r + |C_r|\}$ (where $c_1 = M$ and $c_{r+1} = c_r + |C_r|$).

For each variable $x_t$, assign its literal occurrences and distinguished `TRUE`-values $t_{r,j} \in P_{r,j}$ as follows:
- **If $d_t = 3$** (type $(2, 1)$: $P_t = \{o_1, o_2\}$, $N_t = \{o_3\}$):
  $$P_{o_1} = \{v_t + 1, v_t + 2\},\; t_{o_1} = v_t + 1; \qquad P_{o_2} = \{v_t + 3, v_t + 4\},\; t_{o_2} = v_t + 4; \qquad P_{o_3} = \{v_t + 5, v_t + 6\},\; t_{o_3} = v_t + 6.$$
- **If $d_t = 2$** (type $(1, 1)$: $P_t = \{o_1\}$, $N_t = \{o_2\}$):
  $$P_{o_1} = \{v_t + 1, v_t + 2\},\; t_{o_1} = v_t + 1; \qquad P_{o_2} = \{v_t + 3, v_t + 4\},\; t_{o_2} = v_t + 4.$$

For any literal occurrence $e$, write $f_e$ for the other element of $P_e \setminus \{t_e\}$. Add the following constraints:
1. **Variable isolation ($\mathcal{B}$):** For each $t \in \{1, \dots, n\}$ and each $j \in \{1, \dots, d_t\}$, add $(s_t + j,\; s_t + j,\; v_t + 2d_t) \in \mathcal{B}$.
2. **Pair selection ($\mathcal{L}$):** For each of the $M$ literal pairs $\{u, u+1\}$, add $(M,\; u,\; u+1) \in \mathcal{L}$.
3. **Variable consistency ($\mathcal{B}, \mathcal{L}$):**
   - For each $t$ with $d_t = 3$, add:
     $$(s_t + 1, s_t + 2, v_t + 2) \in \mathcal{B}, \quad (s_t + 2, s_t + 3, v_t + 3) \in \mathcal{B}, \quad (s_t + 3, s_t + 3, v_t + 4) \in \mathcal{B}, \quad (s_t + 1, v_t + 2, v_t + 5) \in \mathcal{L}.$$
   - For each $t$ with $d_t = 2$, add:
     $$(s_t + 2, v_t + 2, v_t + 3) \in \mathcal{L}.$$
4. **Clause isolation ($\mathcal{L}$):** For each $r \in \{1, \dots, m\}$, each $j \in \{1, \dots, |C_r|\}$, and both values $w \in P_{r,j}$, add $(c_r + |C_r|,\; w,\; w) \in \mathcal{L}$.
5. **Clause non-emptiness ($\mathcal{L}$):** For each $r \in \{1, \dots, m\}$ and each $j \in \{1, \dots, |C_r|\}$, add $(c_r + |C_r| - 1,\; t_{r,j},\; t_{r,j}) \in \mathcal{L}$.

*(Check validity of all indices: since $|C_r| \ge 2$ and $c_r \ge M$, we have $M + 1 \le c_r + |C_r| - 1 < c_r + |C_r| \le 2M = N$; every variable constraint index lies in $\{1, \dots, M\}$.)*

#### Claim 1: $\Psi$ is satisfiable $\iff$ $(N, \mathcal{B}, \mathcal{L})$ is a YES-instance of `PERM-BL`.

*Proof.* **($\Rightarrow$)** Let $\alpha : \{x_1, \dots, x_n\} \to \{0, 1\}$ satisfy $\Psi$. Construct $\pi$ as follows:
- On each left variable block $I_t$:
  - If $d_t = 3$ and $\alpha(x_t) = 1$: place $(\pi(s_t+1), \pi(s_t+2), \pi(s_t+3)) = (v_t+5,\; v_t+1,\; v_t+4)$ (so $t_{o_1}, t_{o_2}, f_{o_3} \in S := \pi(\{1,\dots,M\})$ and $f_{o_1}, f_{o_2}, t_{o_3} \in S^c := \pi(\{M+1,\dots,2M\})$). All four consistency constraints hold: $\pi(s_t+2) = v_t+1 \le v_t+2$; $\pi(s_t+2) = v_t+1 \le v_t+3$; $\pi(s_t+3) = v_t+4 \le v_t+4$; and $\pi(s_t+1) = v_t+5 \in [v_t+2, v_t+5]$.
  - If $d_t = 3$ and $\alpha(x_t) = 0$: place $(v_t+2,\; v_t+6,\; v_t+3)$ (so $f_{o_1}, f_{o_2}, t_{o_3} \in S$ and $t_{o_1}, t_{o_2}, f_{o_3} \in S^c$). All four consistency constraints hold: $\pi(s_t+1) = v_t+2 \le v_t+2$; $\pi(s_t+3) = v_t+3 \le v_t+3$; $\pi(s_t+3) = v_t+3 \le v_t+4$; and $\pi(s_t+1) = v_t+2 \in [v_t+2, v_t+5]$.
  - If $d_t = 2$ and $\alpha(x_t) = 1$: place $(v_t+1, v_t+3)$ (contains $v_t+3 \in [v_t+2, v_t+3]$).
  - If $d_t = 2$ and $\alpha(x_t) = 0$: place $(v_t+2, v_t+4)$ (contains $v_t+2 \in [v_t+2, v_t+3]$).
- On each right clause block $T_r$: the remaining $|C_r|$ values of $\bigcup_{j=1}^{|C_r|} P_{r,j}$ in $S^c$ contain, for each literal $(r, j)$ of $C_r$, the value $f_{r,j}$ if $\alpha$ satisfies literal $(r, j)$ and $t_{r,j}$ otherwise. Since $\alpha$ satisfies $C_r$, at least one literal $(r, j^*)$ is satisfied, so $f_{r,j^*} \in S^c$. Place $f_{r,j^*}$ in the final slot $c_r + |C_r|$ and the remaining $|C_r| - 1$ values of $C_r$ in $T_r \setminus \{c_r + |C_r|\}$ in arbitrary order.

Clearly $\pi$ is a bijection on $\{1, \dots, 2M\}$: variable isolation (1) holds because $\pi(I_t) \subseteq \{v_t+1, \dots, v_t+2d_t\}$; pair selection (2) holds because $S$ contains exactly one element of each pair $P_{r,j}$; consistency (3) was checked above; clause isolation (4) holds because both elements of $P_{r,j}$ appear in $\{1, \dots, c_r + |C_r|\}$; and clause non-emptiness (5) holds because for every $j$, $t_{r,j} \ne f_{r,j^*} = \pi(c_r + |C_r|)$ and $\pi^{-1}(t_{r,j}) \in \{1, \dots, c_r + |C_r|\}$, so $\pi^{-1}(t_{r,j}) \le c_r + |C_r| - 1$.

**($\Leftarrow$)** Suppose $\pi$ satisfies $(N, \mathcal{B}, \mathcal{L})$. Let $S := \pi(\{1, \dots, M\})$ and $S^c := \pi(\{M+1, \dots, 2M\})$.
- By pair selection (2), $|S \cap P_e| \ge 1$ for each of the $M$ pairwise disjoint pairs $P_e$. Since $|S| = M$, we have $|S \cap P_e| = |S^c \cap P_e| = 1$ for every literal occurrence $e$. Call occurrence $e$ **active** if $t_e \in S$ (equivalently $f_e \in S^c$).
- By induction on $t = 1, \dots, n$, variable isolation (1) forces $\pi(I_t) \subseteq \{v_t + 1, \dots, v_t + 2d_t\}$: all $s_t$ values of $S$ in $\{1, \dots, v_t\}$ are already placed in $I_1 \cup \dots \cup I_{t-1}$ (since each previous block uses all $d_{t'}$ elements of $S$ in its value block), and every slot of $I_t$ requires $\pi(i) \le v_t + 2d_t$. Thus $\pi(I_t)$ consists of the unique element of $S \cap P_e$ for each of the $d_t$ occurrences $e$ of $x_t$.
- **Consistency of $x_t$:** We show that $x_t$ cannot have both an active positive occurrence and an active negative occurrence.
  - If $d_t = 2$: constraint $(s_t+2, v_t+2, v_t+3) \in \mathcal{L}$ requires some slot in $\{1, \dots, s_t+2\}$ to hold a value in $\{v_t+2, v_t+3\}$. Because all slots in $\{1, \dots, s_t\}$ hold values $\le v_t < v_t+2$, this forces $\pi(I_t) \cap \{v_t+2, v_t+3\} \ne \emptyset$, ruling out $\pi(I_t) = \{v_t+1, v_t+4\} = \{t_{o_1}, t_{o_2}\}$.
  - If $d_t = 3$: suppose for contradiction that the negative occurrence $o_3$ is active, i.e., $v_t+6 \in \pi(I_t)$. By $(s_t+3, s_t+3, v_t+4) \in \mathcal{B}$, $\pi(s_t+3) \le v_t+4$, so $\pi(s_t+3) \ne v_t+6$. By $(s_t+1, s_t+2, v_t+2) \in \mathcal{B}$, at least one of $\pi(s_t+1), \pi(s_t+2)$ lies in $P_{o_1} = \{v_t+1, v_t+2\}$; since $|S \cap P_{o_1}| = 1$, that leaves the unique element of $S \cap P_{o_2} \subseteq \{v_t+3, v_t+4\}$ for $\pi(s_t+3)$, and forces $\{\pi(s_t+1), \pi(s_t+2)\} = (S \cap P_{o_1}) \cup \{v_t+6\}$. Now $(s_t+1, v_t+2, v_t+5) \in \mathcal{L}$ requires $\pi(s_t+1) \in \{v_t+2, \dots, v_t+5\}$ (since slots $1, \dots, s_t$ hold values $\le v_t < v_t+2$). Because $\pi(s_t+1) \in (S \cap P_{o_1}) \cup \{v_t+6\}$, this forces $\pi(s_t+1) = v_t+2$ (so $o_1$ is **not** active) and $\pi(s_t+2) = v_t+6$. Finally, $(s_t+2, s_t+3, v_t+3) \in \mathcal{B}$ requires $\pi(s_t+3) \le v_t+3$ (since $\pi(s_t+2) = v_t+6 > v_t+3$), forcing $\pi(s_t+3) = v_t+3$ (so $o_2$ is **not** active). Contradiction!
- Define $\alpha(x_t) := 1$ if some positive occurrence of $x_t$ is active, and $\alpha(x_t) := 0$ otherwise. By consistency, if $\alpha(x_t) = 0$ then no positive occurrence of $x_t$ is active (so every active negative occurrence is satisfied by $\alpha$), and if $\alpha(x_t) = 1$ then no negative occurrence of $x_t$ is active (so every active positive occurrence is satisfied by $\alpha$). Thus $\alpha$ satisfies every active literal occurrence!
- **Every clause $C_r$ contains an active literal:** By induction on $r = 1, \dots, m$, clause isolation (4) forces $\pi(T_r) = \bigcup_{j=1}^{|C_r|} (S^c \cap P_{r,j})$: for every $j$ and both $w \in P_{r,j}$, $(c_r + |C_r|, w, w) \in \mathcal{L}$ forbids $w$ from all slots $> c_r + |C_r|$; hence the unique element of $S^c \cap P_{r,j}$ must lie in $\{M+1, \dots, c_r + |C_r|\}$. Since slots $T_1 \cup \dots \cup T_{r-1}$ are already completely occupied by the `S^c`-elements of earlier clauses (whose literal pairs are disjoint from those of $C_r$), all $|C_r|$ elements of $\bigcup_j (S^c \cap P_{r,j})$ must occupy the $|C_r|$ slots of $T_r$. Now suppose for contradiction that no literal of $C_r$ is active. Then $S^c \cap P_{r,j} = \{t_{r,j}\}$ for all $j$, so $\pi(T_r) = \{t_{r,1}, \dots, t_{r,|C_r|}\}$. In particular $\pi(c_r + |C_r|) = t_{r,j^*}$ for some $j^*$, contradicting constraint $(c_r + |C_r| - 1, t_{r,j^*}, t_{r,j^*}) \in \mathcal{L}$. Hence every clause $C_r$ has an active literal and is satisfied by $\alpha$. $\square$

---

### 5. Step 3: `PERM-BL` $\le_p$ General-Position Diagonal-Touching `MHS`

Given an instance $(N, \mathcal{B}, \mathcal{L})$ of `PERM-BL`, first form the following collection $\mathcal{R}_0$ of $R := 2N + |\mathcal{B}| + |\mathcal{L}|$ integer triples $(a_k, c_k, b_k)$ with $1 \le a_k \le c_k \le b_k \le 2N$:
- **Vertical strips ($N$ triples):** $V_i = (N + 1 - i,\; N + 1 - i,\; 2N)$ for $i = 1, \dots, N$.
- **Horizontal strips ($N$ triples):** $H_y = (1,\; N + y,\; N + y)$ for $y = 1, \dots, N$.
- **$\mathcal{B}$-rectangles:** for each $(a, c, h) \in \mathcal{B}$, add $(N + 1 - c,\; N + 1 - a,\; N + h)$.
- **$\mathcal{L}$-rectangles:** for each $(a, u, v) \in \mathcal{L}$, add $(N + 1 - a,\; N + u,\; N + v)$.

*(Check $a_k \le c_k \le b_k$: for $V_i$, $N+1-i \le N+1-i \le 2N$; for $H_y$, $1 \le N+y \le N+y$; for $\mathcal{B}$, $a \le c \implies N+1-c \le N+1-a \le N < N+h$; for $\mathcal{L}$, $N+1-a \le N < N+u \le N+v$.)*

Now perturb $\mathcal{R}_0$ into **strict general position** $\mathcal{R} = \{r_1, \dots, r_R\}$ by setting, for each $k \in \{1, \dots, R\}$:
$$a'_k := 10R \cdot a_k - k, \qquad c'_k := 10R \cdot c_k + k, \qquad b'_k := 10R \cdot b_k + 2R + k,$$
and letting $r_k := [a'_k, c'_k] \times [-b'_k, -c'_k]$. Every $r_k$ satisfies:
- $a'_k < c'_k < b'_k$ (non-empty interior; upper-right corner $(c'_k, -c'_k) \in D$, and all three other corners satisfy $x + y < 0$, strictly below $D$).
- Modulo $10R$, we have $a'_k \equiv 10R - k \in [9R, 10R-1]$, $c'_k \equiv k \in [1, R]$, and $b'_k \equiv 2R + k \in [2R+1, 3R]$. These three residue intervals are pairwise disjoint and $k \in \{1, \dots, R\}$ is distinct, so all $3R$ coordinates $\{a'_k, c'_k, b'_k : 1 \le k \le R\}$ are **pairwise distinct** integers of size $O(RN)$ (polynomial bit-length).

#### Claim 2: $(N, \mathcal{B}, \mathcal{L})$ is a YES-instance of `PERM-BL` $\iff$ $\mathcal{R}$ has a hitting set of size $\le N$ (equivalently for closed or open rectangles, in $\mathbb{R}^2$ or $\mathbb{Z}^2$).

*Proof.* **($\Rightarrow$)** Let $\pi : \{1, \dots, N\} \to \{1, \dots, N\}$ solve $(N, \mathcal{B}, \mathcal{L})$. For each $i \in \{1, \dots, N\}$, set $p_i := N + 1 - i \in \{1, \dots, N\}$ and $q_i := N + \pi(i) \in \{N + 1, \dots, 2N\}$, and define the $N$ integer points
$$H' := \bigl\{\bigl(10R \cdot p_i,\; -(10R \cdot q_i + 2R)\bigr) : i = 1, \dots, N\bigr\} \subseteq \mathbb{Z}^2.$$
For every $k \in \{1, \dots, R\}$ and $i \in \{1, \dots, N\}$, since $1 \le k \le R < 2R$:
- $a_k \le p_i \le c_k \implies 10R a_k - k < 10R p_i < 10R c_k + k$, i.e., $a'_k < 10R p_i < c'_k$;
- $c_k \le q_i \le b_k \implies 10R c_k + k < 10R q_i + 2R < 10R b_k + 2R + k$, i.e., $c'_k < 10R q_i + 2R < b'_k$.

Thus $(10R p_i, -(10R q_i + 2R))$ lies strictly inside the **open interior** of $r_k$ whenever $a_k \le p_i \le c_k \le q_i \le b_k$. Check all four types of triples in $\mathcal{R}_0$:
- $V_i$ is hit by $(p_i, q_i)$ since $p_i = N+1-i$ and $q_i \le 2N$.
- $H_y$ is hit by $(p_i, q_i)$ for $i = \pi^{-1}(y)$, since $p_i \ge 1$ and $q_i = N + y$.
- $(N+1-c, N+1-a, N+h)$ for $(a, c, h) \in \mathcal{B}$: choose $i \in \{a, \dots, c\}$ with $\pi(i) \le h$. Then $N+1-c \le p_i \le N+1-a < q_i \le N+h$, so $(p_i, q_i)$ hits it.
- $(N+1-a, N+u, N+v)$ for $(a, u, v) \in \mathcal{L}$: choose $i \in \{1, \dots, a\}$ with $u \le \pi(i) \le v$. Then $N+1-a \le p_i \le N < N+u \le q_i \le N+v$, so $(p_i, q_i)$ hits it.

Hence $|H'| = N$ hits every open (and closed) rectangle of $\mathcal{R}$.

**($\Leftarrow$)** Suppose $H' \subseteq \mathbb{R}^2$ has $|H'| \le N$ and hits every closed rectangle $r_k \in \mathcal{R}$. For each point $(p^*, -q^*) \in H'$, define integers
$$p := \left\lfloor \frac{p^* + 5R}{10R} \right\rfloor, \qquad q := \left\lfloor \frac{q^* + 5R}{10R} \right\rfloor.$$
For any $r_k \in \mathcal{R}$ hit by $(p^*, -q^*)$, we have $a'_k \le p^* \le c'_k$ and $c'_k \le q^* \le b'_k$. Because $k \le R$ and $2R + k \le 3R < 5R$:
- $p^* + 5R \ge 10R a_k - k + 5R > 10R a_k \implies p \ge a_k$;
- $p^* + 5R \le 10R c_k + k + 5R < 10R(c_k + 1) \implies p \le c_k$;
- $q^* + 5R \ge 10R c_k + k + 5R > 10R c_k \implies q \ge c_k$;
- $q^* + 5R \le 10R b_k + 2R + k + 5R < 10R(b_k + 1) \implies q \le b_k$.

Thus the rounded set $H := \{(p, q)\}$ satisfies $|H| \le |H'| \le N$, and for every $(a_k, c_k, b_k) \in \mathcal{R}_0$ there exists $(p, q) \in H$ with $a_k \le p \le c_k \le q \le b_k$ (note in particular $p \le q$).

Now normalize $H$ into $\{1, \dots, N\} \times \{N + 1, \dots, 2N\}$:
- If $(p, q) \in H$ has $p \le N$ and $q \le N$: replace it by $(p, N + 1)$. Every $V_i$ or $\mathcal{B}$-triple hit by $(p, q)$ has $b_k \ge N + 1$ and $c_k \le N < N + 1$, so $(p, N + 1)$ still hits it (and $(p, q)$ hit no $H_y$ or $\mathcal{L}$-triple, since those satisfy $c_k \ge N + 1 > q$).
- If $(p, q) \in H$ has $p \ge N + 1$ and $q \ge N + 1$: replace it by $(N, q)$. Every $H_y$ or $\mathcal{L}$-triple hit by $(p, q)$ has $a_k \le N$ and $c_k \ge N + 1 > N$, so $(N, q)$ still hits it (and $(p, q)$ hit no $V_i$ or $\mathcal{B}$-triple, since those satisfy $c_k \le N < p$).
- If $(p, q) \in H$ has $p \le 0$ or $q \ge 2N + 1$: it hits no $V_i$ (which have $1 \le a_k = c_k \le N$ and $b_k = 2N$) and no $H_y$ (which have $a_k = 1$ and $N+1 \le c_k = b_k \le 2N$).

The $N$ vertical strips $V_1, \dots, V_N$ require $H$ to contain at least one point with $p = 1, 2, \dots, N$ respectively, and the $N$ horizontal strips $H_1, \dots, H_N$ require $H$ to contain at least one point with $q = N + 1, \dots, 2N$ respectively. Since $|H| \le N$, the normalized set $H$ must have $|H| = N$ and take the exact form $\{(N + 1 - i,\; N + \pi(i)) : i = 1, \dots, N\}$ for a bijection $\pi : \{1, \dots, N\} \to \{1, \dots, N\}$. Finally, each $\mathcal{B}$-triple $(N+1-c, N+1-a, N+h)$ is hit by some $(N+1-i, N+\pi(i))$ iff $a \le i \le c$ and $\pi(i) \le h$, and each $\mathcal{L}$-triple $(N+1-a, N+u, N+v)$ is hit by some $(N+1-i, N+\pi(i))$ iff $i \le a$ and $u \le \pi(i) \le v$. Thus $\pi$ solves $(N, \mathcal{B}, \mathcal{L})$. $\square$

Combining Claims 1 and 2 with Step 1 yields a polynomial-time reduction from `3-SAT` to general-position diagonal-touching `MHS` (of size $R = O(m)$, total coordinate magnitude $O(m^2)$). This completes the proof of Theorem 1. $\blacksquare$

---

## Proof of Corollary 1

1. Follows immediately from the inclusions in `arXiv:1309.6659v2` L147 and L173 (every diagonal-touching family is simultaneously diagonal-corner-separated, diagonal-splitting, diagonal-lower-intersecting, and diagonal-intersecting).
2. Let $G = \mathcal{I}(\mathcal{R})$ be the intersection graph of any diagonal-touching rectangle family $\mathcal{R}$ (equivalently, an MPT / hook graph; `arXiv:1508.03810v1`, Section 2 & `arXiv:1309.6659v2`, L174–177). By the 2D Helly property for axis-parallel rectangles, a subset $\mathcal{K} \subseteq \mathcal{R}$ forms a clique in $G$ iff $\bigcap_{r \in \mathcal{K}} r \ne \emptyset$. (For open rectangles, note our general-position perturbation $\mathcal{R}$ has identical intersection graph for open and closed rectangles because all $3R$ coordinates are strictly distinct!) Hence $G$ admits a clique cover of size $\le K$ iff $\mathcal{R}$ admits a hitting set of size $\le K$. Since both $\mathcal{R}$ (the linear L-system / pointed-interval representation $([a'_k, b'_k], c'_k)$) and $G$ are constructed in polynomial time, unweighted Minimum Clique Cover on MPT / hook graphs is **NP-complete** both with and without a given representation. $\blacksquare$

---

## Verification

`verify.py` (pure stdlib, exact integer arithmetic, zero floats, AST-audited) verifies:
- **Suite 1:** Exact truth tables of the $(2, 1)$ variable gadget ($8$ states $\times$ $6$ perms) and $(1, 1)$ variable gadget ($4$ states $\times$ $2$ perms).
- **Suite 2:** Exact truth tables of the clause non-emptiness gadget ($|C_r| = 2, 3$) and non-contiguous $2$-clause isolation ($16/16$ states).
- **Suite 3:** End-to-end compilation of $12$ `3-SAT` formulas (6 SAT, 6 UNSAT; covering pure literals, unit clauses, duplicates, tautologies, $(1,1)$, $(2,1)$, $(1,2)$ flipped, and variable splitting at $d = 4, 5$) to `PERM-BL` and strictly general-position diagonal-touching rectangles.
- **Suite 4:** Zero-assumption exact diagonal-touching `MHS` solver (no grid/region restriction) on $8$ plain and general-position instances, perturbation rounding bounds, and 2D Helly check.
- **Suite 5:** General-position geometric invariants ($a' < c' < b'$, all $3R$ coordinates distinct, upper-right corner on $y = -x$, other 3 corners strictly below) and intersection graph $G_{\text{touch}}$ on a compiled UNSAT formula.

---

## References

- J. Correa, L. Feuilloley, P. Pérez-Lantero, J. A. Soto, *Independent and Hitting Sets of Rectangles Intersecting a Diagonal Line: Algorithms and Complexity*, `arXiv:1309.6659v2` (2013–2014); *Discrete & Computational Geometry* **53**(2):344–365 (2015), `doi:10.1007/s00454-014-9661-y`.
- J. R. Correa, L. Feuilloley, J. A. Soto, *Independent and Hitting Sets of Rectangles Intersecting a Diagonal Line*, *LATIN 2014*, *LNCS*, pp. 35–46 (2014), `doi:10.1007/978-3-642-54423-1_4`.
- D. Catanzaro, S. Chaplick, S. Felsner, B. V. Halldórsson, M. M. Halldórsson, T. Hixon, J. Stacho, *Max point-tolerance graphs*, `arXiv:1508.03810v1` (2015); *Discrete Applied Mathematics* **216**:84–97 (2017), `doi:10.1016/j.dam.2015.08.019`.
- A. Mudgal, S. Pandit, *Covering, Hitting, Piercing and Packing Rectangles Intersecting an Inclined Line*, *COCOA 2015*, *LNCS* **9486**, pp. 126–137 (2015), `doi:10.1007/978-3-319-26626-8_10`.
- J. S. B. Mitchell, S. Pandit, *On some geometric optimization problems with segments*, *Theoretical Computer Science* **1049**:115364 (2025), `doi:10.1016/j.tcs.2025.115364`.

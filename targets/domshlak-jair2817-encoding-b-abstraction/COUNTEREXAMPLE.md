# Quadratic Resolution Speedup from Variable Domain Abstraction in Encoding (B)

We disprove the analogue of Theorem 4.2 (and Lemma 4.12) for encoding (B), answer open question (\*) affirmatively, and disprove statement (\*\*) in Carmel Domshlak, Jörg Hoffmann, and Ashish Sabharwal, *Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings*, JAIR **36** (2009), pp. 415–469 (`doi:10.1613/jair.2817`, Section 4.1, pp. 448, 451).

For every integer $k \ge 3$, we construct a STRIPS planning task $P_k$ and a valid sequence $\sigma_k$ of $3(k - 1)$ single-pair variable domain abstractions (Definition 2.2, p. 430) with plan horizon $b = 2 < 3 = n$ (shortest parallel plan length in both $P_k$ and $P_k^{\sigma_k}$) such that:
$$\mathrm{RC}(\phi_B) \ge 3k^2 + 2, \qquad \mathrm{RC}(\phi_D) \ge 3k^2 + 2, \qquad \mathrm{RC}(\phi_B^{\sigma_k}) \le 3k + 18, \qquad \mathrm{RC}(\phi_D^{\sigma_k}) \le 3k + 18,$$
and additionally $\mathrm{RC}(\phi_A^{\sigma_k}) \ge 3k^2 + 2$. In particular, already at $k = 3$, $\mathrm{RC}(\phi_B) \ge 29 > 27 \ge \mathrm{RC}(\phi_B^{\sigma_k})$.

*(The separation holds for general unrestricted resolution as the lower bound, and even tree-like resolution achieves $O(k)$ as the upper bound — verified directly below.)*

---

## 1. Construction of $P_k$ and $\sigma_k$

Fix an integer $k \ge 3$. Define the STRIPS task $P_k = (\mathcal{P}, \mathcal{A}, I, G)$:

- **Facts** ($8 + 6k$ facts):
  $$\mathcal{P} = \{h_1, h_2, g_1, g_2, g_3\} \cup \{q_1, q_2, q_3\} \cup \{p_{u,i}, w_{u,i} : u \in \{1,2,3\},\; 0 \le i < k\}.$$
- **Initial state:** $I = \{h_1, h_2\}$. **Goal:** $G = \{g_1, g_2, g_3\}$.
- **Actions** ($6k + 7$ actions, each written $(\mathrm{pre}, \mathrm{add}, \mathrm{del})$):
  - For each $u \in \{1,2,3\}$ and $0 \le i < k$:
    $$a_{u,i} = (\{h_1\},\; \{p_{u,i}, w_{u,i}\},\; \{h_1\}), \qquad c_{u,i} = (\{p_{u,i}, w_{u,i}\},\; \{g_u\},\; \emptyset).$$
  - For each $u \in \{1,2,3\}$:
    $$b_u = (\{h_2\},\; \{q_u\},\; \{h_2\}), \qquad d_u = (\{q_u\},\; \{g_u\},\; \emptyset).$$
  - Helper action (ensuring $P_k$ is solvable in length $3$):
    $$\mathrm{win} = (\{g_1, g_2\},\; \{g_3\},\; \emptyset).$$

Observe that $\mathrm{add}(a) \cap \mathrm{del}(a) = \emptyset$ for every action $a \in \mathcal{A}$, satisfying the paper's standing assumption (p. 424).

**Abstraction $\sigma_k$.** For each $u \in \{1,2,3\}$ and each $i = 1, 2, \dots, k - 1$ sequentially, apply the single-pair variable domain abstraction $\xi_{u,i}$ (Definition 2.2, p. 430) that replaces $p_{u,i}$ by $p_{u,0}$. All $3(k - 1)$ steps leave every other fact unchanged, so in $P_k^{\sigma_k}$:
- $a_{u,i}^{\sigma} = (\{h_1\},\; \{p_{u,0}, w_{u,i}\},\; \{h_1\})$,
- $c_{u,i}^{\sigma} = (\{p_{u,0}, w_{u,i}\},\; \{g_u\},\; \emptyset)$,
- $b_u$, $d_u$, and $\mathrm{win}$ are unchanged.

Because the facts $w_{u,i}$ are all distinct and untouched by $\sigma_k$:
- **Zero duplicate actions** are created by any $\xi_{u,i}$ (all $6k + 7$ actions remain pairwise distinct).
- **Zero delete lists change**, and no fact $p_{u,i}$ ever appears in $\mathrm{del}(a)$ for any action $a$.
- **Zero direct action interferences** are added or removed by $\sigma_k$.
- The auxiliary facts $w_{u,i}$ are genuine preconditions of $c_{u,i}$ (needed for the achievers $c_{u,i}$ of goal $g_u$), not irrelevant add effects.

---

## 2. Planning Graphs, Validity of Definition 2.2, and Plan Length $n = 3 > b = 2$

### Lemma 1 (Planning Graph Fixpoint and Validity of $\sigma_k$)

Let $P$ be $P_k$ or any intermediate task obtained after applying a prefix of the steps $\xi_{u,i}$. Let $U_1 = \{h_1\} \cup \{\sigma(p_{u,i}), w_{u,i}\}$ and $U_2 = \{h_2, q_1, q_2, q_3\}$ (where $\sigma$ is the mapping induced by the prefix). Then for every layer $t \ge 1$:
1. $F(1) = F(t) \setminus \{g_1, g_2, g_3\} = \{h_1, h_2, q_1, q_2, q_3\} \cup \{\sigma(p_{u,i}), w_{u,i}\}$, and $F(2) = F(t) = \mathcal{P}^\sigma$ for all $t \ge 2$ (with $E_f(3) = E_f(t)$ for all $t \ge 3$ — the fixpoint is reached by layer $3$).
2. Every pair of distinct facts $(\sigma(p_{u,i}), \sigma(p_{v,j}))$ with $\sigma(p_{u,i}) \neq \sigma(p_{v,j})$ is mutex in $F(t)$ for every $t \ge 1$, and every pair $(q_u, q_v)$ with $u \neq v$ is mutex in $F(t)$ for every $t \ge 1$.
3. Every pair consisting of one fact from $U_1$ and one fact from $U_2$ is **non-mutex** in $F(t)$ for every $t \ge 1$; in particular, no pair of goals $(g_u, g_v)$ is mutex in $F(t)$ for any $t \ge 2$.
4. Each step $\xi_{u,i}$ satisfies both requirements of Definition 2.2 (p. 430): $p_{u,0}$ and $p_{u,i}$ are persistently mutex (at the fixpoint layer and all layers $t \ge 1$), and $(\{p_{u,0}, p_{u,i}\} \cap \mathrm{del}(a)) = \emptyset \subseteq \mathrm{pre}(a)$ for all $a$.

**Proof.**
At $t = 0$, $F(0) = \{h_1, h_2\}$ with $E_f(0) = \emptyset$. Thus $A(0) = \{\mathrm{noop}(h_1), \mathrm{noop}(h_2)\} \cup \{a_{u,i}^\sigma\} \cup \{b_u\}$. Every pair in $S_1 = \{\mathrm{noop}(h_1)\} \cup \{a_{u,i}^\sigma\}$ directly interferes via $h_1$ (each deletes or requires $h_1$), every pair in $S_2 = \{\mathrm{noop}(h_2)\} \cup \{b_u\}$ directly interferes via $h_2$, and no pair in $S_1 \times S_2$ interferes or competes. Hence:
- $F(1) = U_1 \cup U_2$;
- for any two facts in $U_1$ that are **not** achieved by a common $a_{u,i}^\sigma$ (in particular, any two distinct $\sigma(p_{u,i}) \neq \sigma(p_{v,j})$, any $h_1$ with any $\sigma(p_{u,i})$ or $w_{u,i}$, and any $(w_{u,i}, w_{v,j})$ with $(u,i) \neq (v,j)$), every pair of achievers lies in $S_1 \times S_1$ and is mutex in $A(0)$, so they are mutex in $F(1)$;
- for any two distinct facts in $U_2$, every pair of achievers lies in $S_2 \times S_2$ and is mutex in $A(0)$, so they are mutex in $F(1)$;
- for any $x \in U_1$ and $y \in U_2$, their achievers lie in $S_1$ and $S_2$ respectively and are non-mutex in $A(0)$, so $(x, y) \notin E_f(1)$.

*(Note that for each glued fact $p_{u,0}$ and $w_{u,i}$ with $a_{u,i}^\sigma$ achieving both, $(p_{u,0}, w_{u,i}) \notin E_f(1)$, so $c_{u,i}^\sigma$ is valid in $A(1)$.)*

By induction on $t \ge 1$, assume the mutexes on $U_1$ and $U_2$ hold as above (with $U_1 \times U_2$ non-mutex). In $A(t)$:
- the only actions adding $x \in U_1$ are $\mathrm{noop}(x)$ and those $a_{u,i}^\sigma$ with $x \in \mathrm{add}(a_{u,i}^\sigma)$;
- any two actions from $S_1 \cup \{\mathrm{noop}(x) : x \in U_1\}$ that do not share a common $a_{u,i}^\sigma$ (or are distinct noops of mutex facts) are mutex in $A(t)$: two actions in $S_1$ interfere directly on $h_1$; $\mathrm{noop}(x)$ and $a_{u,i}^\sigma$ have competing needs whenever $x \neq h_1$ is mutex with $h_1$ (true for all $x \in U_1 \setminus \{h_1\}$), and interfere directly when $x = h_1$; two noops $\mathrm{noop}(x), \mathrm{noop}(y)$ have competing needs whenever $(x, y) \in E_f(t)$.
- symmetrically, the only actions adding $y \in U_2$ are $\mathrm{noop}(y)$ and $b_u$ (if $y = q_u$), and any two distinct such actions are mutex in $A(t)$.
- no action adding a fact in $U_1$ interferes or competes with any action adding a fact in $U_2$.

Therefore, on $U_1 \cup U_2$, the exact same pairs remain mutex (and non-mutex) in $F(t + 1)$ for all $t \ge 1$! Finally, for $t = 1$, $c_{u,i}^\sigma$ and $d_u$ enter $A(1)$ (adding $g_1, g_2, g_3$ to $F(2)$). For any distinct $u, v \in \{1, 2, 3\}$, $c_{u,0}^\sigma$ and $d_v$ are non-mutex in $A(1)$, so $(g_u, g_v) \notin E_f(2)$ (and hence $\mathrm{win}$ enters $A(2)$). Since no action deletes any $g_u$, every pair of goals remains non-mutex for all $t \ge 2$, and the mutex graph stabilizes at the fixpoint layer ($t \le 3$). In particular, $(p_{u,0}, p_{u,i}) \in E_f(t)$ for all $t \ge 1$ whenever $p_{u,i}$ has not yet been merged into $p_{u,0}$. $\square$

*(Remark: we also note in `verify.py` that $P_k^{\sigma_k}$ has the exact same direct action mutex sets $E_a^{\mathrm{dir}}(t)$ as $P_k$ for $t = 0, 1$, since no action deletes any $p_{u,i}$ or $p_{u,0}$.)*

### Lemma 2 (Exact Shortest Plan Length $n = 3 > b = 2$)

Both $P_k$ and $P_k^{\sigma_k}$ have shortest parallel plan length $n = 3$ (and sequential length $5$), so $b = 2 < n$.

**Proof.**
*Upper bound ($n \le 3$):* In both $P_k$ and $P_k^{\sigma_k}$, the 3-step parallel plan
$$\langle \{a_{1,0}^\sigma, b_2\},\; \{c_{1,0}^\sigma, d_2\},\; \{\mathrm{win}\} \rangle$$
is valid: step 1 maps $\{h_1, h_2\} \mapsto \{p_{1,0}^\sigma, w_{1,0}, q_2\}$ (non-interfering since $a_{1,0}^\sigma$ touches $h_1, p_{1,0}^\sigma, w_{1,0}$ and $b_2$ touches $h_2, q_2$); step 2 maps to $\{p_{1,0}^\sigma, w_{1,0}, q_2, g_1, g_2\}$ (no deletes); step 3 applies $\mathrm{win}$ to add $g_3$. (Its sequentialization has length $5$.)

*Lower bound ($n \ge 3$):* In Lemma 4 below, we give an explicit resolution refutation of $\phi_B^{\sigma_k}$ at $b = 2$. Since encoding (B) is sound and complete for $2$-step parallel plans, $P_k^{\sigma_k}$ has no plan of length $\le 2$, and by Proposition 2.3 (p. 431) neither does $P_k$. $\square$

---

## 3. Resolution Complexity Lower Bound on $P_k$ (Encodings (B) and (D))

### Lemma 3 (DAG Counting and Essential Clause Bundles)

Let $\pi$ be any general (unrestricted) resolution refutation of a CNF formula $\phi$. If there exist $S$ pairwise-disjoint subsets $C_1, \dots, C_S \subseteq \phi$ such that for each $r \in \{1, \dots, S\}$ the sub-formula $\phi \setminus C_r$ is satisfiable, then $\pi$ contains at least $S - 1$ resolution steps. Hence $\mathrm{RC}(\phi) \ge S - 1$.

**Proof.** View $\pi$ as a minimal DAG whose sources are the $s$ distinct input clauses of $\phi$ used in $\pi$, whose internal nodes are the $R$ resolution steps (each of in-degree $2$), and whose unique sink is the empty clause $\square$. By minimality, every non-sink node has out-degree at least $1$, so
$$2R = \sum_{v} \mathrm{in}(v) = \sum_{v} \mathrm{out}(v) \ge s + R - 1 \implies R \ge s - 1.$$
Since the source set $U \subseteq \phi$ of $\pi$ is unsatisfiable, it cannot be contained in $\phi \setminus C_r$, so $U \cap C_r \neq \emptyset$ for every $r$. Disjointness of $C_1, \dots, C_S$ implies $s = |U| \ge S$, hence $R \ge S - 1$. $\square$

### Proposition 1 (Lower Bound on $\phi_B$ and $\phi_D$)

For every $k \ge 3$ at horizon $b = 2$:
$$\mathrm{RC}(\phi_B) \ge 3k^2 + 2 \qquad \text{and} \qquad \mathrm{RC}(\phi_D) \ge 3k^2 + 2.$$

**Proof.** Since $\phi_D \subseteq \phi_B$ (same variables and clauses, except $\phi_D$ omits indirect action mutexes), any subset $C_r \subseteq \phi_B$ such that $\phi_B \setminus C_r$ is satisfiable immediately satisfies $\phi_D \setminus (C_r \cap \phi_D)$ as well. We exhibit $S = 3k^2 + 3$ pairwise-disjoint subsets of $\phi_B$:

1. **Goal singletons ($3$ subsets):** For each $u \in \{1, 2, 3\}$, let $C_u^{\mathrm{goal}} = \{\{g_u(2)\}\}$. Pick the remaining two indices $v, w$ ($\{u, v, w\} = \{1, 2, 3\}$) and set TRUE precisely:
   $$h_1(0), h_2(0),\; a_{v,0}(0), b_w(0),\; p_{v,0}(1), w_{v,0}(1), q_w(1),\; c_{v,0}(1), d_w(1),\; g_v(2), g_w(2),$$
   and all other variables FALSE. Every initial, effect, precondition, and mutex clause is satisfied (the only co-active pairs at layers $0$ and $1$ are $(a_{v,0}, b_w)$ and $(c_{v,0}, d_w)$, and at layer $2$ $(g_v, g_w)$, all non-mutex by Lemma 1), and the only falsified clause is $\{g_u(2)\}$.

2. **Pairwise branch bundles ($3k^2$ subsets):** For each pair $1 \le u < v \le 3$ (let $w = 6 - u - v$) and each $i, j \in \{0, \dots, k - 1\}$, define the truth assignment $\alpha_{u,v,i,j}$ setting TRUE precisely:
   $$h_1(0), h_2(0),\; a_{u,i}(0), a_{v,j}(0), b_w(0),\; p_{u,i}(1), w_{u,i}(1), p_{v,j}(1), w_{v,j}(1), q_w(1),\; c_{u,i}(1), c_{v,j}(1), d_w(1),\; g_1(2), g_2(2), g_3(2),$$
   and all other variables FALSE. Check every clause type of $\phi_B$:
   - *Initial state:* $h_1(0), h_2(0)$ are TRUE.
   - *Goals:* $g_1(2), g_2(2), g_3(2)$ are TRUE.
   - *Effects at $t = 2$:* $g_u(2)$ is supported by $c_{u,i}(1)$, $g_v(2)$ by $c_{v,j}(1)$, and $g_w(2)$ by $d_w(1)$; all other facts at $t = 2$ are FALSE.
   - *Preconditions at $t = 1$:* $c_{u,i}$ has $p_{u,i}(1), w_{u,i}(1)$ TRUE; $c_{v,j}$ has $p_{v,j}(1), w_{v,j}(1)$ TRUE; $d_w$ has $q_w(1)$ TRUE; all other actions at $t = 1$ are FALSE.
   - *Effects at $t = 1$:* $p_{u,i}(1), w_{u,i}(1)$ are supported by $a_{u,i}(0)$; $p_{v,j}(1), w_{v,j}(1)$ by $a_{v,j}(0)$; $q_w(1)$ by $b_w(0)$; all other facts at $t = 1$ are FALSE.
   - *Preconditions at $t = 0$:* $a_{u,i}, a_{v,j}$ have $h_1(0)$ TRUE; $b_w$ has $h_2(0)$ TRUE; all other actions at $t = 0$ are FALSE.
   - *Mutexes:* At $t = 0$, $b_w$ is non-mutex with both $a_{u,i}$ and $a_{v,j}$, so only $\{\neg a_{u,i}(0), \neg a_{v,j}(0)\}$ is falsified. At $t = 1$, $q_w$ is non-mutex with $p_{u,i}, w_{u,i}, p_{v,j}, w_{v,j}$ and $d_w$ is non-mutex with $c_{u,i}, c_{v,j}$; also $(p_{u,i}, w_{u,i})$ and $(p_{v,j}, w_{v,j})$ are non-mutex. Thus the only falsified fact mutexes are the $4$ clauses joining $\{p_{u,i}(1), w_{u,i}(1)\}$ to $\{p_{v,j}(1), w_{v,j}(1)\}$, and the only falsified action mutex is $\{\neg c_{u,i}(1), \neg c_{v,j}(1)\}$. At $t = 2$, no pair of goals is mutex by Lemma 1.

   Therefore, the exact set of clauses of $\phi_B$ falsified by $\alpha_{u,v,i,j}$ is the $6$-clause bundle
   $$C_{u,v,i,j} = \bigl\{\{\neg a_{u,i}(0), \neg a_{v,j}(0)\},\; \{\neg c_{u,i}(1), \neg c_{v,j}(1)\}\bigr\} \;\cup\; \bigl\{\{\neg x(1), \neg y(1)\} : x \in \{p_{u,i}, w_{u,i}\},\; y \in \{p_{v,j}, w_{v,j}\}\bigr\}.$$
   (In $\phi_D$, $C_{u,v,i,j} \cap \phi_D$ contains the same $5$ clauses omitting the indirect mutex $\{\neg c_{u,i}(1), \neg c_{v,j}(1)\}$.) Every clause in $C_{u,v,i,j}$ uniquely determines the unordered pair of distinct indices $\{(u, i), (v, j)\}$, so all $3k^2$ bundles are pairwise disjoint and disjoint from the $3$ goal singletons.

By Lemma 3, $\mathrm{RC}(\phi_B) \ge 3k^2 + 3 - 1 = 3k^2 + 2$ and $\mathrm{RC}(\phi_D) \ge 3k^2 + 2$. $\square$

---

## 4. Explicit $(3k + 18)$-Step Resolution Refutation of $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$

### Proposition 2 (Upper Bound on $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$)

For every $k \ge 3$ at horizon $b = 2$:
$$\mathrm{RC}(\phi_B^{\sigma_k}) \le 3k + 18 \qquad \text{and} \qquad \mathrm{RC}(\phi_D^{\sigma_k}) \le 3k + 18.$$

**Proof.** We exhibit an explicit $(3k + 18)$-step resolution refutation using only clauses present in **both** $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$ (in fact, zero action mutex clauses are used).

**Phase 1 ($3(k + 2) = 3k + 6$ steps).** For each $u \in \{1, 2, 3\}$:
1. Resolve the goal unit clause $\{g_u(2)\}$ with the effect clause $\{\neg g_u(2), c_{u,0}(1), \dots, c_{u,k-1}(1), d_u(1)\}$ on $g_u(2)$ to obtain $\{c_{u,0}(1), \dots, c_{u,k-1}(1), d_u(1)\}$ ($1$ step).
2. For each $i = 0, 1, \dots, k - 1$ sequentially, resolve the current clause with the precondition clause $\{\neg c_{u,i}(1), p_{u,0}(1)\}$ on $c_{u,i}(1)$. (All $k$ clauses share the glued literal $p_{u,0}(1)$, so they collapse into a single copy of $p_{u,0}(1)$!) After $k$ steps we obtain $\{p_{u,0}(1), d_u(1)\}$.
3. Resolve $\{p_{u,0}(1), d_u(1)\}$ with $\{\neg d_u(1), q_u(1)\}$ on $d_u(1)$ to obtain $D_u = \{p_{u,0}(1), q_u(1)\}$ ($1$ step).

**Phase 2 ($12$ steps).** Writing $p_u = p_{u,0}(1)$ and $q_u = q_u(1)$, all six fact mutex clauses $\{\neg p_u, \neg p_v\}$ and $\{\neg q_u, \neg q_v\}$ ($1 \le u < v \le 3$) appear in both $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$ by Lemma 1. Derive $\square$ from $D_1 = \{p_1, q_1\}$, $D_2 = \{p_2, q_2\}$, $D_3 = \{p_3, q_3\}$:

| Step | Parents | Pivot | Resolvent |
|---:|:---|:---|:---|
| 1 | $\{p_1, q_1\}$, $\{\neg p_1, \neg p_2\}$ | $p_1$ | $T_1 = \{q_1, \neg p_2\}$ |
| 2 | $\{p_2, q_2\}$, $T_1$ | $p_2$ | $T_2 = \{q_1, q_2\}$ |
| 3 | $T_2$, $\{\neg q_1, \neg q_3\}$ | $q_1$ | $T_3 = \{q_2, \neg q_3\}$ |
| 4 | $\{p_3, q_3\}$, $T_3$ | $q_3$ | $T_4 = \{q_2, p_3\}$ |
| 5 | $T_4$, $\{\neg p_2, \neg p_3\}$ | $p_3$ | $T_5 = \{q_2, \neg p_2\}$ |
| 6 | $\{p_2, q_2\}$, $T_5$ | $p_2$ | $T_6 = \{q_2\}$ |
| 7 | $T_6$, $\{\neg q_2, \neg q_3\}$ | $q_2$ | $T_7 = \{\neg q_3\}$ |
| 8 | $\{p_3, q_3\}$, $T_7$ | $q_3$ | $T_8 = \{p_3\}$ |
| 9 | $T_8$, $\{\neg p_1, \neg p_3\}$ | $p_3$ | $T_9 = \{\neg p_1\}$ |
| 10 | $\{p_1, q_1\}$, $T_9$ | $p_1$ | $T_{10} = \{q_1\}$ |
| 11 | $T_{10}$, $\{\neg q_1, \neg q_2\}$ | $q_1$ | $T_{11} = \{\neg q_2\}$ |
| 12 | $T_6$, $T_{11}$ | $q_2$ | $\square$ |

Total steps: $(3k + 6) + 12 = 3k + 18$. $\square$

*(Tree-like resolution remark: in Phase 2, $D_1$ is used twice [steps 1, 10], $D_2$ twice [steps 2, 6], $D_3$ twice [steps 4, 8], and $T_6$ twice [steps 7, 12]; unfolding into a tree yields a valid tree-like refutation of size $O(k)$ as well.)*

---

## 5. Main Theorem and Corollary Refuting (\*\*)

### Theorem

For every integer $k \ge 3$, the planning task $P_k$ and variable domain abstraction $\sigma_k$ satisfy $b = 2 < 3 = n$ and:
$$\mathrm{RC}(\phi_B) \ge 3k^2 + 2, \qquad \mathrm{RC}(\phi_B^{\sigma_k}) \le 3k + 18,$$
$$\mathrm{RC}(\phi_D) \ge 3k^2 + 2, \qquad \mathrm{RC}(\phi_D^{\sigma_k}) \le 3k + 18.$$
In particular, for every $k \ge 3$, $\mathrm{RC}(\phi_B) > \mathrm{RC}(\phi_B^{\sigma_k})$ (at $k = 3$: $29 > 27$; at $k = 10$: $302 > 48$), refuting the analogue of Theorem 4.2 (and Lemma 4.12) for encoding (B) and any constant-factor bound $\mathrm{RC}(\phi_B) \le c \cdot \mathrm{RC}(\phi_B^{\sigma_k})$, and answering question (\*) (p. 451) affirmatively.

### Corollary (Refutation of Statement (\*\*), p. 451)

For every integer $k \ge 3$, the encoding (A) formula $\phi_A^{\sigma_k}$ of $P_k^{\sigma_k}$ at $b = 2$ satisfies
$$\mathrm{RC}(\phi_A^{\sigma_k}) \ge 3k^2 + 2 > 3k + 18 \ge \mathrm{RC}(\phi_B^{\sigma_k}).$$
Thus encoding (A) cannot simulate encoding (B) with constant or linear proof-size overhead.

**Proof.** In encoding (A) (p. 425), $\phi_A^{\sigma_k}$ uses only action variables $\{a(t) : 0 \le t < 2, a \in A(t)\}$, with goal clauses $\{c_{u,0}(1), \dots, c_{u,k-1}(1), d_u(1)\}$, precondition clauses $\{\neg c_{u,i}(1), a_{u,0}(0), \dots, a_{u,k-1}(0)\}$ (from $p_{u,0}$), $\{\neg c_{u,i}(1), a_{u,i}(0)\}$ (from $w_{u,i}$), $\{\neg d_u(1), b_u(0)\}$ (from $q_u$), and action mutex clauses from $E_a(0)$ and $E_a(1)$. Restricting the $3k^2 + 3$ assignments from Proposition 1 to the action variables falsifies:
- for each $u \in \{1, 2, 3\}$: only the goal clause for $g_u$;
- for each $(u, v, i, j)$ ($1 \le u < v \le 3$, $0 \le i, j < k$): only the $2$-clause bundle $\{\{\neg a_{u,i}(0), \neg a_{v,j}(0)\}, \{\neg c_{u,i}(1), \neg c_{v,j}(1)\}\}$.
These $3k^2 + 3$ bundles are pairwise disjoint, so Lemma 3 gives $\mathrm{RC}(\phi_A^{\sigma_k}) \ge 3k^2 + 2$. $\square$

---

## 6. Scope and Non-Claims

- Refutes the analogue of Theorem 4.2 (and Lemma 4.12) for encoding (B), answers (\*) affirmatively with a quadratic separation ($\Omega(k^2)$ vs. $O(k)$) for both (B) and (D) without turning any indirect mutex into a direct one, and refutes (\*\*) with the same quadratic separation between $\phi_A^{\sigma_k}$ and $\phi_B^{\sigma_k}$.
- Does **not** refute the analogue of Theorem 4.3 for encoding (D) ($\mathrm{RC}(\phi_D) \le \mathrm{RC}(\phi_D^{\sigma_k}) + M$), because in Lemma 4.14 (p. 449), $M$ counts the resolution steps needed to recover *all* indirect action mutexes of $\phi_B$ from $\phi_D$, which is $\Theta(k^2)$ in $P_k$. (It does invalidate the proof route proposed on p. 451 via a Lemma 4.12 analogue for (B).)
- Does **not** settle whether an *exponential* (or super-polynomial) improvement is possible under variable domain abstraction for encodings (B) or (D) (p. 454), nor whether (\*\*) fails exponentially.

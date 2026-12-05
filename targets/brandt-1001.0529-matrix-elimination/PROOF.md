# Matrix Elimination (`ME`) is $\mathsf{NP}$-Complete

- **Target:** [`targets/brandt-1001.0529-matrix-elimination/TARGET.md`](./TARGET.md)
- **Primary Source:** Felix Brandt, Felix Fischer, and Markus Holzer, *"On Iterated Dominance, Matrix Elimination, and Matched Paths"*, `arXiv:1001.0529v2` (*STACS 2010* / `ECCC TR08-077`), Definition 4 (`def:matrix`, lines 236–246) and Section 5 Open Problem (`brandt.tex`, line 377).
- **Answer:** **`ME` is $\mathsf{NP}$-complete** under standard polynomial-time many-one (Karp) reductions ($\le_m^P$), even restricted to $m = n + 1$, i.e., $X \in \mathbb{N}^{(n+1) \times n}$.
- **Corollaries:** By Brandt–Fischer–Holzer Lemmas `lem:me_red` and `lem:iwd_red` (`brandt.tex` lines 299–310), general **`CE` (Eliminability of a Column)** and **stepwise Iterated Weak Dominance Solvability (`IDS`) in 2-action anonymous games** are $\mathsf{NP}$-complete under polynomial-time disjunctive truth-table reductions ($\le_{dtt}^P$, hence under Cook/Turing reductions $\le_T^P$); since `lem:me_red` does not assert $m = n + 1$ preservation, `stepwise IDE` is not claimed as a corollary here.
- **Exact Zero-Float Verification:** [`verify.py`](./verify.py) (pure integer arithmetic + Z3 integer feasibility, AST-audited zero `float` and zero `/`, exit code `0`).

---

## 1. Preliminaries & Exact Reformulation

Let $X \in \mathbb{N}^{m \times n}$ ($m \ge 2, n \ge 1$) be an instance of **Matrix Elimination (`ME`)** as defined in Brandt–Fischer–Holzer (`def:matrix`, lines 236–246):
- A column $c \in [n]$ is *increasing* on $[i, j] \subseteq [m]$ if $x_{i,c} \le x_{i+1,c} \le \dots \le x_{j,c}$ and $x_{i,c} < x_{j,c}$, *decreasing* if $x_{i,c} \ge x_{i+1,c} \ge \dots \ge x_{j,c}$ and $x_{i,c} > x_{j,c}$, and *active* if increasing or decreasing.
- An *elimination sequence* of length $k$ is $(c, r) \in [n]^k \times \{0, 1\}^k$ with pairwise distinct $c_1, \dots, c_k$ such that at step $i \in [k]$, letting $L_i = \#(0, r_{\dots i-1}) + 1$ and $R_i = m - \#(1, r_{\dots i-1})$, column $c_i$ is increasing on $[L_i, R_i]$ if $r_i = 0$ and decreasing on $[L_i, R_i]$ if $r_i = 1$.
- `ME` asks whether $X$ admits an elimination sequence of length $\min(m - 1, n)$.

**Membership in $\mathsf{NP}$:** Given a candidate sequence $(c, r)$ of length $\min(m - 1, n)$, verifying distinctness of $c_i$ and monotonicity/strictness at each step takes $O(m \cdot \min(m, n))$ integer comparisons (as already noted in Brandt–Fischer–Holzer §4, line 322). Likewise, `CE` (guessing an elimination sequence of length $\le \min(m - 1, n)$ eliminating the target column) and stepwise `IDS` in 2-action anonymous games (guessing a sequence of $n$ pairwise-distinct players whose actions become weakly dominated in turn, each checkable in $O(m)$ integer comparisons on the current player-count interval) lie in $\mathsf{NP}$.

**Sign-Difference Representation:** Switching from 1-indexed rows $[1, m]$ and columns $[1, n]$ to 0-indexed rows $\{0, \dots, M\}$ ($M := m - 1$) and columns $\{0, \dots, n - 1\}$ (so $X_{r, c} := x_{r+1, c+1}$), define the sign-difference matrix $S \in \{-1, 0, +1\}^{M \times n}$ by $S_{r, c} = \operatorname{sgn}(X_{r+1, c} - X_{r, c})$ for $r \in \{0, \dots, M - 1\}$ and $c \in \{0, \dots, n - 1\}$. Conversely, every sign matrix $S \in \{-1, 0, +1\}^{M \times n}$ is realized by $X \in \mathbb{N}^{(M+1) \times n}$ via cumulative column sums shifted up by $-\min_r \sum_{j < r} S_{j, c} \ge 0$ (whose entries are bounded by $M$). Under this bijection, the 0-indexed row interval $[L, R] \subseteq \{0, \dots, M\}$ of $X$ corresponds to the 0-indexed difference interval $[L, R - 1] \subseteq \{0, \dots, M - 1\}$:
- `TOP` ($r_i = 0$) increments $L \mapsto L + 1$ using a column $c$ whose slice $S[L..R-1, c]$ lies in $\{0, +1\}$ and contains at least one $+1$;
- `BOT` ($r_i = 1$) decrements $R \mapsto R - 1$ using a column $c$ whose slice $S[L..R-1, c]$ lies in $\{0, -1\}$ and contains at least one $-1$.

We prove $\mathsf{NP}$-hardness for the special case **$m = n + 1$ ($M = n$)**, where every elimination sequence of length $M$ uses **all $M$ columns** and peels **all $M$ difference rows**, ending at some empty difference interval $[A, A - 1]$ determined by a unique integer $A \in \{0, 1, \dots, M\}$ ($A$ `TOP` steps and $B = M - A$ `BOT` steps).

---

## 2. Exact Hall Characterization of Fixed-Endpoint Zero-Slack `ME`

Fix an $M \times M$ sign matrix $S$ and a target endpoint $(A, B)$ with $A + B = M$ ($1 \le A \le M - 1$). An elimination sequence ending at $(A, B)$ traces a monotone staircase path $P$ in the $(A + 1) \times (B + 1)$ grid from $(0, 0)$ to $(A, B)$, where vertex $(x, y)$ corresponds to remaining difference interval $[x, \, M - 1 - y]$:
- South step $x \in \{0, \dots, A - 1\}$ occurs at column $y_x \in \{0, \dots, B\}$ (edge $(x, y_x) \to (x + 1, y_x)$), with $0 \le y_0 \le y_1 \le \dots \le y_{A-1} \le B$.
- East step $y \in \{0, \dots, B - 1\}$ occurs at row $x_y \in \{0, \dots, A\}$ (edge $(x_y, y) \to (x_y, y + 1)$), with $0 \le x_0 \le x_1 \le \dots \le x_{B-1} \le A$.
- Set $t_0 := 0$, $t_k := x_{k-1}$ for $k \in \{1, \dots, B\}$, $t_{B+1} := A$; and $s_0 := 0$, $s_k := y_{k-1}$ for $k \in \{1, \dots, A\}$, $s_{A+1} := B$. By staircase duality, $y_x \ge k \iff x \ge t_k$ and $x_y \ge k \iff y \ge s_k$.

For each column $c \in \{0, \dots, M - 1\}$, partition its $M$ entries into the top zone $\{0, \dots, A - 1\}$ and bottom zone $\{A, \dots, M - 1\}$ and define four integers:
- $x_c^- := \max(\{0\} \cup \{r + 1 : 0 \le r < A, \, S_{r, c} = -1\}) \in [0, A]$,
- $x_c^+ := \max(\{0\} \cup \{r + 1 : 0 \le r < A, \, S_{r, c} = +1\}) \in [0, A]$,
- $y_c^- := \max(\{0\} \cup \{M - r : A \le r < M, \, S_{r, c} = -1\}) \in [0, B]$,
- $y_c^+ := \max(\{0\} \cup \{M - r : A \le r < M, \, S_{r, c} = +1\}) \in [0, B]$.

**Lemma 1 (Exact Active Intervals Along Any Staircase Path).** Along any monotone staircase path $P$ from $(0, 0)$ to $(A, B)$:
1. Column $c$ is `+`-active at South step $x \in \{0, \dots, A - 1\}$ if and only if $x$ lies in the contiguous interval
   $$I_c^+(P) := \big[\max(x_c^-, \, t_{y_c^-}), \;\; \max(x_c^+, \, t_{y_c^+}) - 1\big] \subseteq \{0, \dots, A - 1\}.$$
2. Column $c$ is `-`-active at East step $y \in \{0, \dots, B - 1\}$ if and only if $y$ lies in the contiguous interval
   $$I_c^-(P) := \big[\max(y_c^+, \, s_{x_c^+}), \;\; \max(y_c^-, \, s_{x_c^-}) - 1\big] \subseteq \{0, \dots, B - 1\}.$$
3. $I_c^+(P)$ and $I_c^-(P)$ are never both nonempty.

*Proof.* At South step $x$ (difference interval $[x, M - 1 - y_x]$), column $c$ has no $-1$ in $[x, A - 1]$ iff $x \ge x_c^-$, has no $-1$ in $[A, M - 1 - y_x]$ iff $y_x \ge y_c^- \iff x \ge t_{y_c^-}$, and contains at least one $+1$ in $[x, M - 1 - y_x]$ iff $x < x_c^+$ or $y_x < y_c^+ \iff x < \max(x_c^+, t_{y_c^+})$. This yields (1); (2) holds by exact symmetry. For (3), if $x \in I_c^+(P)$ and $y \in I_c^-(P)$, then $x \ge t_{y_c^-} \implies y_x \ge y_c^-$ and $y \ge s_{x_c^+} \implies x_y \ge x_c^+$; since $(x, y_x)$ and $(x_y, y)$ lie on the same monotone path $P$, either $x \le x_y$ and $y_x \le y$ (contradicting $y_x \ge y_c^- > y$ or $x \ge x_c^-$ vs $x_y < x_c^-$) or $x_y \le x$ and $y \le y_x$ (contradicting $x_c^+ > x \ge x_y \ge x_c^+$ or $y_c^+ > y_x \ge y \ge y_c^+$). $\square$

**Lemma 2 (Zero-Slack Convex Bipartite Hall Criterion).** Let $C^+(P) = \{c : I_c^+(P) \neq \emptyset\}$ and $C^-(P) = \{c : I_c^-(P) \neq \emptyset\}$. A staircase path $P$ from $(0, 0)$ to $(A, B)$ ($A + B = M$) admits a valid elimination matching of all $M$ columns if and only if:
1. $C^+(P) \sqcup C^-(P) = \{0, \dots, M - 1\}$ (no dead columns),
2. For every interval $[p, q] \subseteq \{0, \dots, A - 1\}$, $f_P^+([p, q]) := |\{c \in C^+(P) : I_c^+(P) \subseteq [p, q]\}| \le q - p + 1$, and
3. For every interval $[u, v] \subseteq \{0, \dots, B - 1\}$, $f_P^-([u, v]) := |\{c \in C^-(P) : I_c^-(P) \subseteq [u, v]\}| \le v - u + 1$.

*Proof.* By Lemma 1(3), South and East matchings are independent and $|C^+(P)| + |C^-(P)| \le M = A + B$. Taking $[p, q] = [0, A - 1]$ and $[u, v] = [0, B - 1]$ in (2)–(3) together with (1) forces $|C^+(P)| = A$ and $|C^-(P)| = B$. For any subset $U \subseteq \{0, \dots, A - 1\}$, decompose its complement $\{0, \dots, A - 1\} \setminus U = J_1 \sqcup \dots \sqcup J_r$ into pairwise disjoint maximal contiguous intervals. Because each $I_c^+(P)$ ($c \in C^+(P)$) is nonempty and contiguous, $I_c^+(P) \cap U = \emptyset \iff I_c^+(P) \subseteq J_t$ for a unique $t$. Hence
$$|N^+(U)| = A - \sum_{t=1}^r f_P^+(J_t), \qquad |U| = A - \sum_{t=1}^r |J_t|,$$
so Hall's condition $|N^+(U)| \ge |U|$ holds for all $U \subseteq \{0, \dots, A - 1\}$ iff $\sum_{t=1}^r f_P^+(J_t) \le \sum_{t=1}^r |J_t|$ for all disjoint interval families, which (taking $r = 1$ for necessity and summing for sufficiency) is equivalent to (2). Symmetrically, East matchability is equivalent to (3). $\square$

---

## 3. Stage 3: Exact Endpoint Lock

**Lemma 3 (All-`+1` Endpoint Lock).** Let $S \in \{-1, 0, +1\}^{M \times M}$ and $1 \le A \le M - 1$ ($B = M - A$). Set $L := M + 1$ and $M' := M + L = 2M + 1$. Construct $S' \in \{-1, 0, +1\}^{M' \times M'}$ by:
- inserting $L$ new rows $\{A, A + 1, \dots, A + L - 1\}$ between rows $A - 1$ and $A$ of $S$ (putting $0$ in these $L$ rows for every original column $c \in \{0, \dots, M - 1\}$), and
- appending $L$ identical *lock columns* $q_0, \dots, q_{L-1}$ where each $q_j$ has:
  $$S'_{A - 1, \, q_j} = -1, \qquad S'_{r, \, q_j} = +1 \;\text{ for all } r \in \{A, A + 1, \dots, A + L - 1\}, \qquad S'_{A + L, \, q_j} = -1,$$
  and $0$ in all other rows.

Then $S'$ is `ME`-solvable (ending at *any* endpoint) if and only if $S$ is `ME`-solvable ending at the *exact* endpoint $(A, B)$.

*Proof.*
- **($\Leftarrow$):** Suppose $S$ has a valid elimination sequence $(c_1, r_1), \dots, (c_M, r_M)$ ending at $(A, B)$. Throughout the first $M$ steps on $S'$, the remaining interval is $[L_i, R_i + L]$ with $L_i \le A$ and $R_i \ge A - 1$; because every original column is $0$ on all $L$ lock rows $\{A, \dots, A + L - 1\}$, its sign activity on $[L_i, R_i + L]$ in $S'$ is identical to its activity on $[L_i, R_i]$ in $S$. After $M$ steps, the remaining interval is $[A, A + L - 1]$, on which all $L$ lock columns $q_0, \dots, q_{L-1}$ are purely $+1$ (`TOP`-active). Appending $(q_0, 0), \dots, (q_{L-1}, 0)$ eliminates the remaining $L$ rows in $L$ `TOP` steps.
- **($\Rightarrow$):** Let $\sigma$ be any valid elimination sequence of length $M' = M + L$ on $S'$. Consider the first step $i^*$ at which some lock column $q_j$ is eliminated, on remaining difference interval $[L^*, R^*]$. Because $q_j$ is active on $[L^*, R^*]$, it cannot contain both $+1$ and $-1$ inside $[L^*, R^*]$. Since every lock row $r \in [A, A + L - 1]$ has $S'_{r, q_j} = +1$, while $S'_{A-1, q_j} = S'_{A+L, q_j} = -1$, there are only three possibilities for $[L^*, R^*]$:
  1. $R^* < A$ (all $L$ lock rows were already peeled from the bottom): then prior to step $i^*$, zero lock columns were used, yet only $R^* - L^* + 1 \le A \le M < L$ rows remain, making it impossible to eliminate all $L$ lock columns — contradiction.
  2. $L^* > A + L - 1$ (all $L$ lock rows were already peeled from the top): symmetrically, only $R^* - L^* + 1 \le B \le M < L$ rows remain — contradiction.
  3. $L^* \ge A$ and $R^* \le A + L - 1$: before step $i^*$, only original columns (at most $M$ of them) have been used, yet at least $A$ rows from $\{0, \dots, A - 1\}$ have been peeled from the top and at least $B = M - A$ rows from $\{A + L, \dots, M' - 1\}$ have been peeled from the bottom. Since $A + B = M$, we must have $i^* = M + 1$, $L^* = A$, $R^* = A + L - 1$, and all $M$ original columns were used in the first $M$ steps. Removing the all-zero lock rows $\{A, \dots, A + L - 1\}$ from those first $M$ steps yields a valid elimination sequence for $S$ ending at the exact endpoint $(A, B)$. $\square$

---

## 4. Stage 2: Reduction from 2-Page Laminar Prefix-Sum to Fixed-Endpoint Zero-Slack `ME`

**Definition (2-Page Laminar Prefix-Sum).** An instance is a tuple $(w, \mathcal{F}^+, U, \mathcal{F}^-, L)$ where:
- $w = (w_0, w_1, \dots, w_{N-1}) \in (\mathbb{Z} \setminus \{0\})^N$ is a list of nonzero integer step weights (given in unary, i.e., $|w_t| = O(1)$ in our reduction),
- $\mathcal{F}^+$ and $\mathcal{F}^-$ are **laminar** families of intervals $(a, b)$ ($0 \le a < b \le N$) — i.e., no two intervals $(a, b), (c, d)$ in the same family satisfy $a < c < b < d$,
- $U: \mathcal{F}^+ \to \mathbb{Z}$ and $L: \mathcal{F}^- \to \mathbb{Z}$ are integer bounds with $(0, N) \in \mathcal{F}^+ \cap \mathcal{F}^-$ and $U(0, N) = L(0, N) = 0$.

The problem asks whether there exists $z \in \{0, 1\}^N$ such that, setting $P_0 = 0$ and $P_t = \sum_{j=0}^{t-1} w_j z_j$, we have $P_b - P_a \le U(a, b)$ for all $(a, b) \in \mathcal{F}^+$ and $P_v - P_u \ge L(u, v)$ for all $(u, v) \in \mathcal{F}^-$.

**Lemma 4 (Stage 2 Reduction).** 2-Page Laminar Prefix-Sum reduces in polynomial time (in $N + \sum_t |w_t|$) to Fixed-Endpoint Zero-Slack `ME` with $A = B = \sum_{t=0}^{N-1} |w_t|$ and $M = 2A$.

*Proof.*
**Step 1 (Positivization).** Set $W_t := |w_t| \ge 1$ and substitute $z'_t := z_t$ if $w_t > 0$ and $z'_t := 1 - z_t$ if $w_t < 0$. Define $N_{\text{neg}}(a, b) := \sum_{t \in [a, b), \, w_t < 0} W_t$, $T^* := N_{\text{neg}}(0, N)$, and $A := \sum_{t=0}^{N-1} W_t$. Then $P_b - P_a = \sum_{t=a}^{b-1} W_t z'_t - N_{\text{neg}}(a, b)$, so the constraints become:
$$\forall (a, b) \in \mathcal{F}^+: \quad \sum_{t=a}^{b-1} W_t z'_t \;\le\; U'(a, b) := U(a, b) + N_{\text{neg}}(a, b),$$
$$\forall (u, v) \in \mathcal{F}^-: \quad \sum_{t=u}^{v-1} W_t (1 - z'_t) \;\le\; V'(u, v) := \sum_{t=u}^{v-1} W_t - \big(L(u, v) + N_{\text{neg}}(u, v)\big),$$
with root targets $U'(0, N) = T^*$ and $V'(0, N) = A - T^*$. If any $U'(a, b) < 0$ or $V'(u, v) < 0$, the instance is trivially unsatisfiable and we output the $2A \times 2A$ all-zero sign matrix (which has no active column on any interval, hence no elimination sequence).

**Step 2 (Bottom-Up Laminar Column Counts).** Process the intervals $I = (a, b) \in \mathcal{F}^+$ in order of increasing length $b - a$. Because $\mathcal{F}^+$ is laminar, the maximal strict sub-intervals $I_1, \dots, I_r \in \mathcal{F}^+$ contained in $I$ are pairwise disjoint. Set
$$S^+(I) := \sum_{j=1}^r \mathrm{eff}^+(I_j) + \sum_{t \in [a, b) \setminus \bigcup_j I_j} W_t, \qquad \mathrm{eff}^+(I) := \min(U'(I), S^+(I)), \qquad k^+(I) := S^+(I) - \mathrm{eff}^+(I) \ge 0.$$
By induction on the laminar tree, every $I = (a, b) \in \mathcal{F}^+$ satisfies $\sum_{J \in \mathcal{F}^+, \, J \subseteq I} k^+(J) = \sum_{t=a}^{b-1} W_t - \mathrm{eff}^+(I)$, and every valid $z'$ satisfies $\sum_{t=a}^{b-1} W_t z'_t \le \mathrm{eff}^+(I)$. Compute $\mathrm{eff}^-(J)$ and $k^-(J) \ge 0$ analogously on $\mathcal{F}^-$ with capacities $V'$. If $\mathrm{eff}^+(0, N) < T^*$ or $\mathrm{eff}^-(0, N) < A - T^*$, the instance is trivially unsatisfiable (since $\sum W_t z'_t$ cannot equal $T^*$), and we again output the $2A \times 2A$ all-zero unsolvable sign matrix; otherwise $\mathrm{eff}^+(0, N) = T^*$ and $\mathrm{eff}^-(0, N) = A - T^*$, so $\sum_{I \in \mathcal{F}^+} k^+(I) = A - T^*$ and $\sum_{J \in \mathcal{F}^-} k^-(J) = T^*$.

**Step 3 (Sign Matrix $S \in \{-1, 0, +1\}^{2A \times 2A}$).** Let $X_t := \sum_{j=0}^{t-1} W_j$ for $t = 0, \dots, N$ ($X_0 = 0, X_N = A$) and $M := 2A$. Construct exactly $2A$ columns:
1. **Box-$t$ Switch Columns ($A$ columns total):** For each $t \in \{0, \dots, N - 1\}$, add $W_t$ identical columns $c_{t, 1}, \dots, c_{t, W_t}$ with:
   - $S_{X_t - 1, c} = -1$ (if $X_t > 0$) and $S_{X_{t+1} - 1, c} = +1$ (thus $x_c^- = X_t < X_{t+1} = x_c^+$),
   - $S_{M - X_t, c} = +1$ (if $X_t > 0$) and $S_{M - X_{t+1}, c} = -1$ (thus $y_c^+ = X_t < X_{t+1} = y_c^-$),
   - $0$ elsewhere. (No cell collisions since $X_t < X_{t+1} \le A$.)
2. **Top-Page Case-1 Columns ($A - T^*$ columns total):** For each $I = (a, b) \in \mathcal{F}^+$, add $k^+(I)$ identical columns with $S_{X_a - 1, c} = -1$ (if $X_a > 0$), $S_{X_b - 1, c} = +1$, and $0$ elsewhere ($x_c^- = X_a < X_b = x_c^+$, $y_c^- = y_c^+ = 0$).
3. **Bottom-Page Case-2 Columns ($T^*$ columns total):** For each $J = (u, v) \in \mathcal{F}^-$, add $k^-(J)$ identical columns with $S_{M - X_u, c} = +1$ (if $X_u > 0$), $S_{M - X_v, c} = -1$, and $0$ elsewhere ($x_c^- = x_c^+ = 0$, $y_c^+ = X_u < X_v = y_c^-$).

Total columns: $A + (A - T^*) + T^* = 2A = M$.

**Soundness ($\text{ME at }(A, A) \implies \text{SAT}$):** Let $P$ be a valid staircase path from $(0, 0)$ to $(A, A)$. By Lemma 1:
- Every Case-1 column on $I = (a, b)$ has path-independent intervals $I_c^+(P) = [X_a, X_b - 1]$ and $I_c^-(P) = \emptyset$.
- Every Case-2 column on $J = (u, v)$ has path-independent intervals $I_c^-(P) = [X_u, X_v - 1]$ and $I_c^+(P) = \emptyset$.
- For each box $t$, define $z'_t := \mathbf{1}[t_{X_{t+1}} < X_{t+1}] \in \{0, 1\}$. If $z'_t = 1$, then $t_{X_t} \le t_{X_{t+1}} < X_{t+1}$, so every Box-$t$ switch column $c$ has $\emptyset \neq I_c^+(P) = [\max(X_t, t_{X_{t+1}}), X_{t+1} - 1] \subseteq [X_t, X_{t+1} - 1]$ and $I_c^-(P) = \emptyset$. If $z'_t = 0$, then $t_{X_{t+1}} \ge X_{t+1} \iff s_{X_{t+1}} < X_{t+1}$, so every Box-$t$ switch column has $\emptyset \neq I_c^-(P) = [\max(X_t, s_{X_{t+1}}), X_{t+1} - 1] \subseteq [X_t, X_{t+1} - 1]$ and $I_c^+(P) = \emptyset$.

For every $I = (a, b) \in \mathcal{F}^+$, applying Lemma 2(2) to $[X_a, X_b - 1]$ yields:
$$\sum_{t=a}^{b-1} W_t z'_t + \sum_{\substack{I' \in \mathcal{F}^+ \\ I' \subseteq I}} k^+(I') \;\le\; f_P^+([X_a, X_b - 1]) \;\le\; X_b - X_a = \sum_{t=a}^{b-1} W_t.$$
Substituting $\sum_{I' \subseteq I} k^+(I') = \sum_{t=a}^{b-1} W_t - \mathrm{eff}^+(I)$ gives $\sum_{t=a}^{b-1} W_t z'_t \le \mathrm{eff}^+(I) \le U'(I)$. Symmetrically, Lemma 2(3) on $[X_u, X_v - 1]$ gives $\sum_{t=u}^{v-1} W_t (1 - z'_t) \le \mathrm{eff}^-(J) \le V'(J)$ for every $J = (u, v) \in \mathcal{F}^-$. Recovering $z_t$ from $z'_t$ solves the 2-Page Laminar Prefix-Sum instance.

**Completeness ($\text{SAT} \implies \text{ME at }(A, A)$):** Given a solution $z \in \{0, 1\}^N$, form $z' \in \{0, 1\}^N$ and define the diagonal staircase path $P(z')$ through $(0, 0) = (X_0, X_0) \to (X_1, X_1) \to \dots \to (X_N, X_N) = (A, A)$ by taking, inside each Box $t$, $W_t$ `BOT` steps followed by $W_t$ `TOP` steps if $z'_t = 1$, and $W_t$ `TOP` steps followed by $W_t$ `BOT` steps if $z'_t = 0$. Then:
- No column is dead: every Box-$t$ switch column has $I_c^+(P) = [X_t, X_{t+1} - 1]$ if $z'_t = 1$ and $I_c^-(P) = [X_t, X_{t+1} - 1]$ if $z'_t = 0$.
- For any interval $[p, q] \subseteq \{0, \dots, A - 1\}$, every column in $C^+(P)$ has endpoints in $\{X_0, \dots, X_N\}$. Let $a_0$ be minimal with $X_{a_0} \ge p$ and $b_0$ be maximal with $X_{b_0} \le q + 1$; if $a_0 \ge b_0$ then $f_P^+([p, q]) = 0 \le q - p + 1$. Otherwise, $f_P^+([p, q]) = f_P^+([X_{a_0}, X_{b_0} - 1])$. Because $\mathcal{F}^+$ is laminar, the maximal intervals $I_1, \dots, I_r \in \mathcal{F}^+$ contained in $[a_0, b_0]$ are pairwise disjoint. Each Case-1 column contained in $[X_{a_0}, X_{b_0} - 1]$ lies inside a unique $I_j$, and for each $I_j$ we have $\sum_{t \in I_j} W_t z'_t \le \mathrm{eff}^+(I_j)$, hence
  $$f_P^+(I_j) = \sum_{t \in I_j} W_t z'_t + \Big(\sum_{t \in I_j} W_t - \mathrm{eff}^+(I_j)\Big) \;\le\; \sum_{t \in I_j} W_t.$$
  Uncovered boxes $t \in [a_0, b_0) \setminus \bigcup_j I_j$ contribute only $W_t z'_t \le W_t$ switch columns. Summing over all $I_j$ and uncovered boxes gives $f_P^+([p, q]) \le \sum_{t=a_0}^{b_0-1} W_t = X_{b_0} - X_{a_0} \le q - p + 1$.
- Symmetrically, Lemma 2(3) holds for every $[u, v] \subseteq \{0, \dots, A - 1\}$. By Lemma 2, $P(z')$ admits a full matching (explicitly constructible by Glover's EDF greedy algorithm). $\square$

---

## 5. Stage 1: Reduction from Rectilinear Planar Monotone $(2, 3)$-SAT to 2-Page Laminar Prefix-Sum

We reduce from **Rectilinear Planar Monotone 3-SAT** (de Berg & Khosravi, *COCOON 2010*, LNCS 6196, pp. 216–225 / *Int. J. Comput. Geom. Appl.* 22(3):187–205, 2012, Theorem 1; also covers monotone $(2, 3)$-clauses):
- Variables $v_0, v_1, \dots, v_{n_v - 1}$ are drawn as pairwise disjoint horizontal intervals $I_0 < I_1 < \dots < I_{n_v - 1}$ along $y = 0$.
- Each positive clause (all unnegated literals, size 2 or 3) is drawn in the lower half-plane $y < 0$ as a horizontal bar with vertical legs straight up to its variables; each negative clause (all negated literals, size 2 or 3) is drawn in the upper half-plane $y > 0$ as a horizontal bar with vertical legs straight down to its variables, with zero crossings. (Deduplicating repeated literals within a clause and eliminating any 1-clauses via polynomial-time unit propagation preserves rectilinear planarity, so every remaining clause has size $2$ or $3$ on distinct variables.) After deduplicating identical clauses:

**Observation (Unique Middle-Clause Property).** For each variable $r \in \{0, \dots, n_v - 1\}$, at most one positive 3-clause $(i < r < k)$ and at most one negative 3-clause $(i' < r < k')$ has $r$ as its middle variable.
*Proof.* If two distinct positive 3-clauses $C_1 = (i_1 < r < k_1)$ and $C_2 = (i_2 < r < k_2)$ lie at heights $y_{C_1} < y_{C_2} < 0$, then $C_2$'s horizontal bar covers the entire $x$-interval $I_r$ at height $y_{C_2}$, so $C_1$'s vertical middle leg from $y_{C_1}$ up to $I_r$ must intersect $C_2$'s horizontal bar — contradicting planarity. The negative case is symmetric. $\square$

### 5.1 Four Atomic Spine Gadgets (All Satisfying Non-Positive Drift $P_{\text{end}} - P_{\text{start}} \le 0$)

Every atomic gadget $G$ on local vertices $\{0, \dots, K\}$ with $P_0 = 0$ (using local 1-indexed bits $z_1, \dots, z_K$ corresponding to 0-indexed spine offsets $0, \dots, K - 1$) is verified both algebraically below and exhaustively over all $2^K$ binary vectors in `verify.py`:

1. **Variable Bar $\mathrm{Bar}(x)$ ($K = 7$, $w = (+2, -1, +1, -4, -1, +1, +2)$):**
   - Top arcs (laminar): $(0, 2) \le 1$, $(2, 5) \le -1$, $(5, 7) \le 2$.
   - Bottom arcs (laminar): $(1, 3) \ge 0$, $(4, 6) \ge 0$, $(1, 6) \ge -4$, $(6, 7) \ge 0$.
   - **Proof of $P_7 \le 0$ and exact zero-drift states:**
     - From $(1, 3) \ge 0$: $z_3 \ge z_2$. From $(4, 6) \ge 0$: $z_6 \ge z_5$.
     - From $(0, 2) \le 1$: $2 z_1 - z_2 \le 1$; from $(2, 5) \le -1$: $z_3 - 4 z_4 - z_5 \le -1$; from $(5, 7) \le 2$: $z_6 + 2 z_7 \le 2$.
     - Summing the three top bounds gives $P_7 = (P_2 - P_0) + (P_5 - P_2) + (P_7 - P_5) \le 1 - 1 + 2 = 2$. Could $P_7 \ge 1$? Note $P_7 = 2 z_1 - z_2 + z_3 - 4 z_4 - z_5 + z_6 + 2 z_7$.
       - If $z_4 = 1$: since $P_2 \le 1$, $P_7 - P_2 = z_3 - 4 - z_5 + z_6 + 2 z_7 \le 1 - 4 + 1 + 2 = 0$; equality $P_7 = 1$ would require $P_2 = 1$ ($z_1 = z_2 = 1$), $z_3 = 1$, $z_5 = 0$, $z_6 = 1$, $z_7 = 1$, which gives $P_7 - P_5 = z_6 + 2 z_7 = 3 > 2$, violating $(5, 7) \le 2$! Thus $z_4 = 1 \implies P_7 \le 0$.
       - If $z_4 = 0$: $(2, 5) \le -1$ gives $z_3 - z_5 \le -1$, forcing $z_3 = 0, z_5 = 1$. Then $z_2 \le z_3 = 0 \implies z_2 = 0$ and $z_6 \ge z_5 = 1 \implies z_6 = 1$. Now $(0, 2) \le 1$ gives $2 z_1 \le 1 \implies z_1 = 0$, and $(5, 7) \le 2$ gives $1 + 2 z_7 \le 2 \implies z_7 = 0$. Hence $P_7 = 0 - 0 + 0 - 0 - 1 + 1 + 0 = 0$!
     - Thus **$P_7 \le 0$ for all valid $z \in \{0, 1\}^7$**. Moreover, at $P_7 = 0$:
       - If $z_4 = 0$: the unique solution above is $z = (0, 0, 0, 0, 1, 1, 0)$, giving $P = [0, 0, 0, 0, 0, -1, 0, 0]$ (**$x = 0$**).
       - If $z_4 = 1$: we need $P_2 + z_3 - 4 - z_5 + z_6 + 2 z_7 = 0 \implies P_2 + (z_3 - z_5) + (z_6 + 2 z_7) = 4$. Since $P_2 \le 1$, $z_3 - z_5 \le 1$, and $z_6 + 2 z_7 \le 2$, ALL THREE must achieve equality: $P_2 = 1$ ($z_1 = z_2 = 1$), $z_3 = 1, z_5 = 0$, and $z_6 + 2 z_7 = 2$ ($z_6 = 0, z_7 = 1$). This gives the unique solution $z = (1, 1, 1, 1, 0, 0, 1)$, $P = [0, 2, 1, 2, -2, -2, -2, 0]$ (**$x = 1$**).
     - **Four ports at $P_7 = 0$:** $(\mathrm{rb}_1, \mathrm{rt}_1, \mathrm{rt}_2, \mathrm{rb}_2) = (P_1, P_2, P_5, P_6) = (+2x, \, +x, \, -1 - x, \, -2x)$.

2. **Reversed Variable Bar $\mathrm{Bar}_{\mathrm{rev}}(x)$ ($K = 7$, $w = (-2, -1, +1, +4, -1, +1, -2)$):**
   - Top arcs (laminar): $(0, 2) \le -1$, $(2, 5) \le 3$, $(5, 7) \le 0$.
   - Bottom arcs (laminar): $(1, 3) \ge 0$, $(4, 6) \ge 0$, $(1, 6) \ge 0$, $(6, 7) \ge -2$.
   - **Proof of $P_7 \le 0$ and exact zero-drift states:**
     - From $(1, 3) \ge 0$: $z_3 \ge z_2$; from $(4, 6) \ge 0$: $z_6 \ge z_5$.
     - From $(0, 2) \le -1$: $-2 z_1 - z_2 \le -1$; from $(5, 7) \le 0$: $z_6 - 2 z_7 \le 0$; from $(2, 5) \le 3$: $z_3 + 4 z_4 - z_5 \le 3$.
     - If $z_4 = 0$: $P_7 = (-2 z_1 - z_2) + z_3 - z_5 + (z_6 - 2 z_7)$. Since $z_1 = 1 \implies P_7 = -2 + (z_3 - z_2) + (z_6 - z_5) - 2 z_7 \le 0$ (equality would need $z_3 = 1, z_2 = 0, z_6 = 1, z_5 = 0, z_7 = 0$, violating $z_6 - 2 z_7 \le 0$!), $z_1 = 1 \implies P_7 \le -1$. If $z_1 = 0$, $(0, 2) \le -1$ forces $z_2 = 1 \implies z_3 = 1$; then $P_7 = (z_6 - z_5) - 2 z_7$. If $z_7 = 0$, $(5, 7) \le 0$ forces $z_6 = 0 \implies z_5 = 0 \implies P_7 = 0$ with $z = (0, 1, 1, 0, 0, 0, 0)$, $P = [0, 0, -1, 0, 0, 0, 0, 0]$ (**$x = 0$**). If $z_7 = 1$, $P_7 \le 1 - 2 = -1$.
     - If $z_4 = 1$: $(2, 5) \le 3$ forces $z_3 - z_5 \le -1 \implies z_3 = 0, z_5 = 1$, hence $z_2 = 0$ and $z_6 = 1$. Then $(0, 2) \le -1$ forces $z_1 = 1$, and $(5, 7) \le 0$ forces $z_7 = 1$. Thus $z = (1, 0, 0, 1, 1, 1, 1)$ is unique, giving $P = [0, -2, -2, -2, 2, 1, 2, 0]$ (**$x = 1$**), $P_7 = 0$.
     - **Four ports at $P_7 = 0$:** $(\mathrm{rb}_1, \mathrm{rt}_1, \mathrm{rt}_2, \mathrm{rb}_2) = (P_1, P_2, P_5, P_6) = (-2x, \, -1 - x, \, +x, \, +2x)$.

3. **Positive 3-Clause Gadget $G_C$ ($K = 5$, $w = (-1, +1, -2, +1, -1)$):**
   - Top arc: $(0, 5) \le 0$ (immediately forces $P_5 \le 0$). Bottom arc: $(1, 2) \ge 1$ (forces $z_2 = 1$).
   - Ports: $v = 1$, $m = 3$. Given external bottom constraints $P_1 \ge -2 x_j$, $P_3 \ge -2 x_i$, $P_3 \le 2 x_k$ with $P_5 = 0$:
     - Since $P_1 = -z_1 \in \{-1, 0\}$, $P_3 = -z_1 + 1 - 2 z_3$, and $P_5 = P_3 + z_4 - z_5 = 0$ is satisfiable iff $P_3 \in \{-1, 0, +1\}$.
     - If $(x_i, x_j, x_k) = (0, 0, 0)$: $P_1 \ge 0 \implies z_1 = 0$, so $P_3 = 1 - 2 z_3 \in \{-1, +1\}$, contradicting $0 \le P_3 \le 0$.
     - If $x_j = 1$: $(z_1, z_2, z_3, z_4, z_5) = (1, 1, 0, 0, 0)$ gives $P_1 = -1 \ge -2, P_3 = 0, P_5 = 0$.
     - If $x_i = 1$: $(0, 1, 1, 1, 0)$ gives $P_1 = 0, P_3 = -1 \ge -2, P_5 = 0$.
     - If $x_k = 1$: $(0, 1, 0, 0, 1)$ gives $P_1 = 0, P_3 = +1 \le 2, P_5 = 0$.

4. **Right-Port Positive 3-Clause Gadget $G_{C,\mathrm{right}}$ ($K = 5$, $w = (-1, +1, -1, +2, -1)$):**
   - Top arcs (laminar): $(0, 5) \le 0$ (forces $P_5 \le 0$), $(2, 3) \le -1$ (forces $z_3 = 1$). **Zero bottom arcs.**
   - Ports: $m = 2$, $v = 4$. Given external bottom constraints $P_2 \ge -2 x_i$, $P_2 \le 2 x_k$, $P_4 \le 2 x_j$ with $P_5 = 0$:
     - Since $P_5 = P_4 - z_5 = 0$, we have $P_4 = z_5 \in \{0, 1\}$. Also $P_2 = -z_1 + z_2 \in \{-1, 0, +1\}$ and $P_4 - P_2 = -1 + 2 z_4 \in \{-1, +1\}$.
     - If $(x_i, x_j, x_k) = (0, 0, 0)$: $P_4 \le 0 \implies P_4 = 0$, and $0 \le P_2 \le 0 \implies P_2 = 0$, contradicting $P_4 - P_2 \in \{-1, +1\}$.
     - If $x_j = 1$: $(0, 0, 1, 1, 1)$ gives $P_2 = 0, P_4 = 1 \le 2, P_5 = 0$.
     - If $x_i = 1$: $(1, 0, 1, 1, 0)$ gives $P_2 = -1 \ge -2, P_4 = 0, P_5 = 0$.
     - If $x_k = 1$: $(0, 1, 1, 0, 0)$ gives $P_2 = +1 \le 2, P_4 = 0, P_5 = 0$.

### 5.2 Nested Equality Connectors & Global Lock

We concatenate all atomic blocks along a single spine $[0, N]$, add the global bottom-page lock $(0, N) \ge 0$ to $\mathcal{F}^-$, and include the redundant root top-page bound $(0, N) \le 0$ in $\mathcal{F}^+$ (which preserves laminarity since $(0, N)$ contains every arc and already follows from summing $P_{\text{end}(G)} - P_{\text{start}(G)} \le 0$, matching the Stage 2 interface $(0, N) \in \mathcal{F}^+ \cap \mathcal{F}^-$). Because every atomic block $G$ satisfies $P_{\text{end}(G)} - P_{\text{start}(G)} \le 0$, the global constraint $P_N = \sum_G (P_{\text{end}(G)} - P_{\text{start}(G)}) \ge 0$ forces **$P_{\text{end}(G)} = P_{\text{start}(G)} = 0$ at every block boundary**!

Given any consecutive pair of opposite-orientation bars $(B_L, B_R)$ — either $(\mathrm{Bar}(x), \mathrm{Bar}_{\mathrm{rev}}(y))$ or $(\mathrm{Bar}_{\mathrm{rev}}(x), \mathrm{Bar}(y))$ — even if other zero-drift blocks lie between them:
- **Nested Top-Page Equality** (`link_top_eq(B_L, B_R)`, zero bottom arcs): adds top arcs $(B_L.\mathrm{rt}_2, B_R.\mathrm{rt}_1) \le 0$ and $(B_L.\mathrm{rt}_1, B_R.\mathrm{rt}_2) \le 0$.
  - If $(\mathrm{Bar}(x), \mathrm{Bar}_{\mathrm{rev}}(y))$: $(-1 - y) - (-1 - x) \le 0 \implies x \le y$ and $y - x \le 0 \implies y \le x$;
  - If $(\mathrm{Bar}_{\mathrm{rev}}(x), \mathrm{Bar}(y))$: $y - x \le 0 \implies y \le x$ and $(-1 - y) - (-1 - x) \le 0 \implies x \le y$.
  - Both cases force **$x = y$**, and the two arcs are strictly nested ($B_L.\mathrm{rt}_1 < B_L.\mathrm{rt}_2 < B_R.\mathrm{rt}_1 < B_R.\mathrm{rt}_2$).
- **Nested Bottom-Page Equality** (`link_bot_eq(B_L, B_R)`, zero top arcs): adds bottom arcs $(B_L.\mathrm{rb}_2, B_R.\mathrm{rb}_1) \ge 0$ and $(B_L.\mathrm{rb}_1, B_R.\mathrm{rb}_2) \ge 0$.
  - Both orientations give $2(y - x) \ge 0$ and $2(x - y) \ge 0$, forcing **$x = y$**, with the two arcs strictly nested ($B_L.\mathrm{rb}_1 < B_L.\mathrm{rb}_2 < B_R.\mathrm{rb}_1 < B_R.\mathrm{rb}_2$).

### 5.3 Variable Segments, Clauses, and Exact Laminarity Proof

For each variable $r = 0, 1, \dots, n_v - 1$ in spine order, emit its segment (left-to-right):

1. **Negative (Top-Page) Half of Variable $r$:**
   - If $r$ is **not** the middle variable of any negative 3-clause: emit $B_{\mathrm{neg}}(r) = \mathrm{Bar}(x_r)$, then $M_{\mathrm{top}}(r) = \mathrm{Bar}_{\mathrm{rev}}(x_r)$ linked via `link_bot_eq(B_neg, M_top)`. Set $\mathrm{rt}_R(r) := B_{\mathrm{neg}}.\mathrm{rt}_1$ ($+x_r$) and $\mathrm{rt}_L(r) := B_{\mathrm{neg}}.\mathrm{rt}_2$ ($-1 - x_r$).
   - If $r$ **is** the middle variable of the unique negative 3-clause $D = (\neg x_i \lor \neg x_r \lor \neg x_k)$ ($i < r < k$): emit in order
     $$B_{\mathrm{negL}}(r) \;\longrightarrow\; \underbrace{\big[B_j(y_r), \; B_i(y_i), \; G_C, \; B_k^{\mathrm{rev}}(y_k)\big]}_{G_D} \;\longrightarrow\; M_1(r) \;\longrightarrow\; B_{\mathrm{negR}}(r) \;\longrightarrow\; M_{\mathrm{top}}(r)$$
     where $B_{\mathrm{negL}}, B_j, B_i, B_{\mathrm{negR}}$ are $\mathrm{Bar}$ blocks and $B_k^{\mathrm{rev}}, M_1, M_{\mathrm{top}}$ are $\mathrm{Bar}_{\mathrm{rev}}$ blocks:
     - Link $B_{\mathrm{negL}} = M_1$ via `link_bot_eq(B_negL, M_1)` (strictly wrapping over $G_D$ on the bottom page, zero top arcs!), $M_1 = B_{\mathrm{negR}}$ via `link_top_eq(M_1, B_negR)`, and $B_{\mathrm{negR}} = M_{\mathrm{top}}$ via `link_bot_eq(B_negR, M_top)`.
     - Wire $G_D$'s internal bottom arcs (all strictly nested inside `link_bot_eq(B_negL, M_1)`): $(B_i.\mathrm{rb}_2, G_C.v) \ge 0$, $(B_j.\mathrm{rb}_2, G_C.m) \ge 0$, $(G_C.m, B_k^{\mathrm{rev}}.\mathrm{rb}_2) \ge 0$ — enforcing $(y_i \lor y_r \lor y_k)$!
     - Wire $G_D$'s middle top leg $(B_{\mathrm{negL}}.\mathrm{rt}_2, B_j.\mathrm{rt}_1) \le 2$, enforcing $y_r - (-1 - x_r) \le 2 \iff y_r \le 1 - x_r$.
     - Set $\mathrm{rt}_R(r) := B_{\mathrm{negL}}.\mathrm{rt}_1$ ($+x_r$) and $\mathrm{rt}_L(r) := B_{\mathrm{negR}}.\mathrm{rt}_2$ ($-1 - x_r$).

2. **Positive (Bottom-Page) Half of Variable $r$:**
   - If $r$ is **not** the middle variable of any positive 3-clause: emit $B_{\mathrm{pos}}(r) = \mathrm{Bar}(x_r)$ linked via `link_top_eq(M_top, B_pos)`. Set $\mathrm{rb}_1(r) := B_{\mathrm{pos}}.\mathrm{rb}_1$ ($+2x_r$) and $\mathrm{rb}_2(r) := B_{\mathrm{pos}}.\mathrm{rb}_2$ ($-2x_r$).
   - If $r$ **is** the middle variable of the unique positive 3-clause $C = (x_i \lor x_r \lor x_k)$ ($i < r < k$): emit in order
     $$B_{\mathrm{posL}}(r) \;\longrightarrow\; M_{p1}(r) \;\longrightarrow\; G_{C,\mathrm{right}} \;\longrightarrow\; B_{\mathrm{posR}}(r)$$
     where $B_{\mathrm{posL}}, B_{\mathrm{posR}}$ are $\mathrm{Bar}$ blocks and $M_{p1}$ is $\mathrm{Bar}_{\mathrm{rev}}$:
     - Link $M_{\mathrm{top}} = B_{\mathrm{posL}}$ via `link_top_eq`, $B_{\mathrm{posL}} = M_{p1}$ via `link_bot_eq`, and $M_{p1} = B_{\mathrm{posR}}$ via `link_top_eq(M_p1, B_posR)` (strictly wrapping over $G_{C,\mathrm{right}}$ on the top page, zero bottom arcs!).
     - Wire $G_{C,\mathrm{right}}$'s middle bottom leg $(G_{C,\mathrm{right}}.v, B_{\mathrm{posR}}.\mathrm{rb}_1) \ge 0$, enforcing $P_v \le 2 x_r$.
     - Set $\mathrm{rb}_1(r) := B_{\mathrm{posL}}.\mathrm{rb}_1$ ($+2x_r$) and $\mathrm{rb}_2(r) := B_{\mathrm{posR}}.\mathrm{rb}_2$ ($-2x_r$).

3. **External Clause Legs:**
   - **Positive 3-clause $C = (x_i \lor x_r \lor x_k)$ ($i < r < k$):** bottom arcs $(\mathrm{rb}_2(i), G_{C,\mathrm{right}}.m) \ge 0$ ($P_m \ge -2 x_i$) and $(G_{C,\mathrm{right}}.m, \mathrm{rb}_1(k)) \ge 0$ ($P_m \le 2 x_k$).
   - **Negative 3-clause $D = (\neg x_i \lor \neg x_r \lor \neg x_k)$ ($i < r < k$):** top arcs $(\mathrm{rt}_L(i), B_i.\mathrm{rt}_1) \le 2$ ($y_i \le 1 - x_i$) and $(B_k^{\mathrm{rev}}.\mathrm{rt}_1, \mathrm{rt}_R(k)) \le 2$ ($x_k - (-1 - y_k) \le 2 \iff y_k \le 1 - x_k$).
   - **Positive 2-clause $(x_i \lor x_k)$ ($i < k$):** bottom arc $(\mathrm{rb}_2(i), \mathrm{rb}_1(k)) \ge 2$ ($2(x_i + x_k) \ge 2 \iff x_i + x_k \ge 1$).
   - **Negative 2-clause $(\neg x_i \lor \neg x_k)$ ($i < k$):** top arc $(\mathrm{rt}_L(i), \mathrm{rt}_R(k)) \le 2$ ($1 + x_i + x_k \le 2 \iff x_i + x_k \le 1$).

**Proof of 100% Laminarity on Both Pages:**
- **Internal arcs within every variable segment $r$:** Every internal top/bottom arc of a $\mathrm{Bar}$ or $\mathrm{Bar}_{\mathrm{rev}}$ ends at or stays strictly inside its own ports $(\mathrm{rt}_1, \mathrm{rt}_2)$ or $(\mathrm{rb}_1, \mathrm{rb}_2)$, and every `link_top_eq`/`link_bot_eq` connects consecutive blocks with disjoint port sets (alternating top and bottom along the chain, except wrapping strictly over $G_D$ on bottom and strictly over $G_{C,\mathrm{right}}$ on top). Inside $G_D$: $(B_i.\mathrm{rb}_2, G_C.v) \subset (B_j.\mathrm{rb}_2, G_C.m)$ are strictly nested, $(G_C.m, B_k^{\mathrm{rev}}.\mathrm{rb}_2)$ is disjoint, and all three lie strictly inside `link_bot_eq(B_negL, M_1)`; on the top page, $(B_{\mathrm{negL}}.\mathrm{rt}_2, B_j.\mathrm{rt}_1) \subset (\mathrm{rt}_L(i), B_i.\mathrm{rt}_1)$ are strictly nested and disjoint from $(B_k^{\mathrm{rev}}.\mathrm{rt}_1, \mathrm{rt}_R(k))$. Inside the positive half: $(G_{C,\mathrm{right}}.v, B_{\mathrm{posR}}.\mathrm{rb}_1) \subset (G_{C,\mathrm{right}}.m, \mathrm{rb}_1(k))$ are strictly nested.
- **External clause legs vs. internal arcs:** On the bottom page, every external leg entering variable $r$ from the left ends at $\mathrm{rb}_1(r) = B_{\mathrm{posL}}.\mathrm{rb}_1$ (strictly to the right of the entire negative half of $r$, hence strictly containing all bottom arcs of the negative half of $r$); every external leg leaving $r$ to the right starts at $\mathrm{rb}_2(r) = B_{\mathrm{posR}}.\mathrm{rb}_2$ (strictly to the right of all internal bottom arcs of $r$ except $(s+6, s+7) = (\mathrm{rb}_2(r), \mathrm{rb}_2(r)+1)$, which is strictly nested inside every outgoing external leg $(\mathrm{rb}_2(r), w)$ since $w > \mathrm{rb}_2(r) + 1$). On the top page, every external leg entering $r$ from the left ends at $\mathrm{rt}_R(r) = B_{\mathrm{negL}}.\mathrm{rt}_1$ (strictly to the left of all internal top arcs of $r$ except $(s, s+2) \subset$ the leg); every external leg leaving $r$ to the right starts at $\mathrm{rt}_L(r) = B_{\mathrm{negR}}.\mathrm{rt}_2$ (strictly to the left of `M_top -> B_pos`, hence strictly containing all top arcs of the positive half of $r$).
- **External clause legs vs. each other:** On the bottom page, every clause $C = (i, r, k)$ has its left bay $[i, r]$ mapped to $[\mathrm{rb}_2(i), G_{C,\mathrm{right}}.m]$ (which encloses $\mathrm{rb}_1(r)$ and all variables $i < v < r$) and its right bay $[r, k]$ mapped to $[G_{C,\mathrm{right}}.m, \mathrm{rb}_1(k)]$ (which encloses $\mathrm{rb}_2(r)$ and all variables $r < v < k$). Thus any clause lying in the left bay of $C$ lies strictly inside $[\mathrm{rb}_2(i), G_{C,\mathrm{right}}.m]$, any clause lying in the right bay of $C$ lies strictly inside $[G_{C,\mathrm{right}}.m, \mathrm{rb}_1(k)]$, and disjoint/enclosing clauses remain disjoint/nested. The top page is identical with $[\mathrm{rt}_L(i), B_i.\mathrm{rt}_1]$ (enclosing $\mathrm{rt}_R(r)$) and $[B_k^{\mathrm{rev}}.\mathrm{rt}_1, \mathrm{rt}_R(k)]$ (enclosing $\mathrm{rt}_L(r)$). Therefore both $\mathcal{F}^+$ and $\mathcal{F}^-$ are **100% laminar**.

**Correctness & Polynomial Size:**
- **Equisatisfiability:** Under the global lock $P_N \ge 0$, every block has zero drift, every equality chain forces a unique truth value $x_r \in \{0, 1\}$ across all bars of variable $r$, every positive 2-/3-clause gadget holds iff the clause is satisfied, and every negative 3-clause $G_D$ has valid $(y_i, y_r, y_k) \in \{0, 1\}^3$ with $y_i \le 1 - x_i$, $y_r \le 1 - x_r$, $y_k \le 1 - x_k$ and $(y_i \lor y_r \lor y_k)$ iff $(\neg x_i \lor \neg x_r \lor \neg x_k)$ holds.
- **Polynomial Size:** Each variable uses at most $80$ spine steps with $|w_t| \le 4$, so $N \le 80 n_v$, $A = B \le 320 n_v$, $M = 2A \le 640 n_v$. After the Stage 3 Endpoint Lock ($L = M + 1$), the resulting integer matrix $X \in \mathbb{N}^{(n+1) \times n}$ has $n = 2M + 1 \le 1280 n_v + 1$ columns, $m = n + 1 \le 1280 n_v + 2$ rows, and non-negative integer entries bounded by $n$. Combining Stages 1, 2, and 3 proves:

> **Theorem.** `Matrix Elimination (ME)` is $\mathsf{NP}$-complete under standard polynomial-time many-one (Karp) reductions ($\le_m^P$), even when restricted to $(n + 1) \times n$ integer matrices ($m = n + 1$).
>
> **Corollary.** By Brandt–Fischer–Holzer Lemmas `lem:me_red` and `lem:iwd_red` (`brandt.tex` lines 299–310), general `Eliminability of a Column (CE)` and stepwise Iterated Weak Dominance Solvability (`IDS`) in 2-action anonymous games are $\mathsf{NP}$-complete under polynomial-time disjunctive truth-table reductions ($\le_{dtt}^P$, hence under Cook/Turing reductions $\le_T^P$). $\blacksquare$

---

## 6. Independent Verification Summary

Running `.venv/bin/python targets/brandt-1001.0529-matrix-elimination/verify.py` verifies with exact integer arithmetic (AST-audited zero `float` literals/calls and zero `/` operations):
1. Exhaustive verification of all $2^7 = 128$ states of `Bar`, $128$ states of `Bar_rev`, and $2^5 = 32$ states each of `G_C` and `G_C_right` (`drift <= 0` and exact port/truth tables).
2. Exact laminarity (`0` crossings on both pages) and exhaustive truth-table equivalence for `Pos(0,1,2)` ($8/8$), `Neg(0,1,2)` ($8/8$), a 5-variable nested-both-bays 6-clause formula ($32/32$), and two UNSAT rectilinear planar monotone $(2, 3)$-SAT instances.
3. Adversarial test of the Stage 3 All-`+1` Endpoint Lock (blocking an unlocked matrix solvable at a wrong endpoint $A' \neq A$) plus exact bitmask DFS across all endpoints on locked NO matrices ($25 \times 25$ and $17 \times 17$).
4. Full end-to-end compilation of `Pos(0,1,2)` ($554 \times 553$), `Neg(0,1,2)` ($698 \times 697$), and the 5-variable nested-both-bays formula ($1874 \times 1873$) into non-negative integer matrices $X \in \mathbb{N}^{(n+1) \times n}$ with complete length-$n$ elimination sequences verified directly against Brandt–Fischer–Holzer Definition 4.

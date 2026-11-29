# Proof: $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3 > 2n = \mathrm{XOR}(C_n)$ for Every $n \ge 4$

Let $n \ge 3$, and let $C_n \in \mathbb{F}_2^{n \times n}$ be the cycle incidence matrix over $\mathbb{F}_2$, whose $i$-th row for $i \in \{0, 1, \dots, n - 1\}$ is $y_i := e_i \oplus e_{(i+1) \bmod n}$, so that $(C_n x)_i = x_i \oplus x_{(i+1) \bmod n}$.

Let $\mathrm{Even}_n := \{ v \in \mathbb{F}_2^n : \sum_{j=0}^{n-1} v_j \equiv 0 \pmod 2 \}$ denote the $(n - 1)$-dimensional hyperplane of even-Hamming-weight vectors.

---

## Lemma 1 (Basis and Span Properties of $C_n$)
For every $n \ge 3$, letting $Y := \{ y_0, y_1, \dots, y_{n-1} \} \subset \mathbb{F}_2^n$:
1. All $n$ vectors $y_0, \dots, y_{n-1}$ are pairwise distinct and have Hamming weight $2$.
2. $\bigoplus_{i=0}^{n-1} y_i = 0$ is the unique nontrivial linear dependence among $Y$: every proper subset $Y \setminus \{y_m\}$ ($0 \le m < n$) is linearly independent and spans $\mathrm{Even}_n$.

*Proof.*
(1) Each $y_i$ has support $\{i, (i+1)\bmod n\}$ of size $2$. For $n \ge 3$, two cyclic adjacent pairs $\{i, i+1\}$ and $\{j, j+1\}$ coincide iff $i = j$.
(2) Each $e_k$ appears in exactly two rows ($y_{(k-1)\bmod n}$ and $y_k$), so $\bigoplus_{i=0}^{n-1} y_i = 0$. Conversely, for any $m$, the $n - 1$ vectors $\{y_i : i \neq m\}$ correspond to the edges of the spanning path of the $n$-cycle obtained by deleting edge $(m, m+1)$; in any nonempty subset $I \subseteq \{0,\dots,n-1\} \setminus \{m\}$, taking a degree-1 endpoint vertex $v$ of the induced subgraph of edges $I$ gives coordinate $v$ equal to $1$ in $\bigoplus_{i \in I} y_i$, so $\bigoplus_{i \in I} y_i \neq 0$. Thus $\dim \mathrm{span}(Y \setminus \{y_m\}) = n - 1$. Since every $y_i \in \mathrm{Even}_n$ and $\dim \mathrm{Even}_n = n - 1$, $\mathrm{span}(Y \setminus \{y_m\}) = \mathrm{span}(Y) = \mathrm{Even}_n$. $\square$

---

## Lemma 2 (General XOR Complexity of $C_n$)
For every $n \ge 3$, $\mathrm{XOR}(C_n) = 2n$.

*Proof.*
*Upper bound:* Taking $n$ input nodes $x_0, \dots, x_{n-1}$ and $n$ output nodes $y_0, \dots, y_{n-1}$, and connecting $x_i \to y_i$ and $x_{(i+1)\bmod n} \to y_i$ for each $0 \le i < n$, yields a valid XOR DAG of depth $1$ with zero-fanin inputs, zero-fanout outputs, and $2n$ edges.

*Lower bound:* Every row $y_i$ has Hamming weight $2$, so no output node $v_i$ ($0 \le i < n$) can be an input node $x_j$ (weight $1$). Consider any valid XOR DAG computing $y_0, \dots, y_{n-1}$. From each output node $v_i$, follow single-in-degree ancestors backwards: a path cannot stop at an in-degree-$0$ non-input node (which computes $0 \neq y_i$) nor at an input node (weight $1 \neq 2$), and by acyclicity it must terminate at a non-input node $u_i$ of in-degree at least $2$ computing the same linear form $y_i$. Because $y_0, \dots, y_{n-1}$ are pairwise distinct (Lemma 1(1)), $u_0, \dots, u_{n-1}$ are $n$ distinct non-input nodes each of in-degree at least $2$ (even if zero-fanout outputs were not enforced), giving at least $2n$ edges. $\square$

---

## Theorem 3 (Exact In-Place XOR Complexity of $C_n$)
For every $n \ge 3$, $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$. In particular, for all $n \ge 4$,
$$\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) - \mathrm{XOR}(C_n) = n - 3 \ge 1, \qquad \frac{\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n)}{\mathrm{XOR}(C_n)} = \frac{3}{2} - \frac{3}{2n} \xrightarrow{n \to \infty} \frac{3}{2}.$$

*Proof.*
### Part A: Upper Bound ($\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) \le 3n - 3$)
Initialize $R_i^{(0)} = e_i$ ($0 \le i < n$). Execute the following $n$ steps:
- For $t = 1, \dots, n - 1$: set $R_{t-1} \leftarrow R_{t-1} \oplus R_t$ ($2$ summands each). By induction, at the end of step $n - 1$, $R_i = y_i$ for $0 \le i \le n - 2$ and $R_{n-1} = e_{n-1}$.
- At step $t = n$: set $R_{n-1} \leftarrow R_0 \oplus R_1 \oplus \dots \oplus R_{n-2}$ ($n - 1$ summands). By Lemma 1(2), this computes $\bigoplus_{i=0}^{n-2} y_i = y_{n-1}$.

At termination all $n$ registers hold $(y_0, \dots, y_{n-1})$, and the total edge count is $2(n - 1) + (n - 1) = 3n - 3$.

### Part B: Lower Bound ($\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) \ge 3n - 3$)
Consider a minimum-cost valid $T$-step in-place XOR program for $C_n$ on $n$ registers $R_0, \dots, R_{n-1}$, where $R_j^{(0)} = e_j$, step $t \in \{1,\dots,T\}$ replaces register $R_{i_t}$ with $\bigoplus_{j \in S_t} R_j^{(t-1)}$ at cost $|S_t| \ge 0$ (allowing $|S_t| = 0$ setting $R_{i_t} \leftarrow 0$ and $|S_t| = 1$ copying $R_{i_t} \leftarrow R_j$), and at time $T$ the tuple $(R_0^{(T)}, \dots, R_{n-1}^{(T)})$ is a permutation of $(y_0, \dots, y_{n-1})$. By minimality of total cost (since any identity no-op $S_t = \{i_t\}$ can be deleted without changing register values while strictly decreasing cost by $1$), every step satisfies $S_t \neq \{i_t\}$.

For $0 \le t \le T$, let $W_t := \mathrm{span}_{\mathbb{F}_2}(R_0^{(t)}, \dots, R_{n-1}^{(t)}) \subseteq \mathbb{F}_2^n$. Clearly $\dim W_0 = n$ and, by Lemma 1(2), $W_T = \mathrm{Even}_n$ has $\dim W_T = n - 1$. Moreover, because every register value at time $t$ is a linear combination of registers at time $t - 1$, we have $W_0 \supseteq W_1 \supseteq \dots \supseteq W_T$, and replacing one register can decrease $\dim W_t$ by at most $1$.

Let $t^* \in \{1, \dots, T\}$ be the smallest index such that $\dim W_{t^*} \le n - 1$. By minimality of $t^*$:
1. $\dim W_t = n$ for all $0 \le t \le t^* - 1$, and $\dim W_{t^*} = n - 1$.
2. Since $W_T = \mathrm{Even}_n \subseteq W_{t^*}$ and $\dim W_{t^*} = n - 1 = \dim \mathrm{Even}_n$, we have $W_{t^*} = \mathrm{Even}_n$.
3. Every step $t < t^*$ satisfies $|S_t| \ge 2$: if $|S_t| = 0$ then $R_{i_t}^{(t)} = 0$, and if $|S_t| = 1$ then $S_t = \{j\}$ with $j \neq i_t$ (since $S_t \neq \{i_t\}$) so $R_{i_t}^{(t)} = R_j^{(t-1)}$ duplicates a distinct register from time $t - 1$; in both cases $\dim W_t \le n - 1$, contradicting the minimality of $t^*$.

Let $i^* := i_{t^*}$ be the register overwritten at step $t^*$, and let $J := \{0, \dots, n - 1\} \setminus \{i^*\}$. Because the $n - 1$ registers $\{ R_j^{(t^*-1)} : j \in J \}$ are unchanged at step $t^*$, they all lie in $W_{t^*} = \mathrm{Even}_n$; since $\dim W_{t^*-1} = n$, they are linearly independent and therefore form a basis $B := \{ b_j := R_j^{(t^*-1)} : j \in J \}$ of $\mathrm{Even}_n$, while $R_{i^*}^{(t^*-1)} \notin \mathrm{Even}_n$ has odd Hamming weight.

**Phase 1 ($1 \le t \le t^* - 1$):** At $t = 0$, all $n$ registers have odd Hamming weight ($0$ even-weight registers). At $t = t^* - 1$, the $n - 1$ registers in $J$ have even Hamming weight. Since each step overwrites only $1$ register, the number of even-weight registers can increase by at most $1$ per step, so at least $n - 1$ steps occur before $t^*$. By (3), each step $t < t^*$ has cost $|S_t| \ge 2$. Therefore,
$$\sum_{t=1}^{t^*-1} |S_t| \ge 2(n - 1).$$

**Phase 2 ($t^* \le t \le T$):** At step $t^*$, the new value $R_{i^*}^{(t^*)}$ lies in $W_{t^*} = \mathrm{Even}_n$. Since every $b_j \in \mathrm{Even}_n$ ($j \in J$) has even Hamming weight while $R_{i^*}^{(t^*-1)}$ has odd Hamming weight, we must have $i^* \notin S_{t^*}$, i.e., $S_{t^*} \subseteq J$. Consequently, all steps $t \in \{t^*, \dots, T\}$ depend only on the initial values $B = \{b_j : j \in J\}$ and never read $R_{i^*}^{(t^*-1)}$.

Unroll steps $t = t^*, \dots, T$ into an $\mathbb{F}_2$-linear DAG $G_2$ with $|J| = n - 1$ source nodes $\{u_j : j \in J\}$ representing $b_j$ (plus an optional constant-$0$ node $\mathbf{0}$ if any $|S_t| = 0$ step occurs), maintaining the current node pointer $\mathrm{cur}[j]$ for each register $j$ (initially $\mathrm{cur}[j] = u_j$ for $j \in J$, and $\mathrm{cur}[i^*]$ initialized at $t = t^*$). Each step $t \in \{t^*, \dots, T\}$ creates a new node $w_t$ with $|S_t|$ incoming edges from $\{\mathrm{cur}[j] : j \in S_t\}$ and sets $\mathrm{cur}[i_t] \leftarrow w_t$. Thus $G_2$ has exactly $\sum_{t=t^*}^T |S_t|$ edges, and at termination $T$, each output $y \in Y$ is computed by some node $\mathrm{cur}[p(y)]$.

Now simplify $G_2$ to a DAG $G'_2$ without increasing the edge count while preserving the linear form computed at every remaining node:
- Remove $\mathbf{0}$ and any edges incident from it (removing $0$ from an $\mathbb{F}_2$-sum leaves it unchanged, and no output $y \in Y$ is $0$).
- Iteratively eliminate any non-source node $w$ of in-degree $0$ (by deleting $w$ and its outgoing edges, as it computes $0$) or in-degree $1$ with sole predecessor $v$ (by redirecting every outgoing edge $(w, z)$ to $(v, z)$—cancelling modulo $2$ if $(v, z)$ already exists—redirecting any output pointer at $w$ to $v$, and deleting $w$ and its incoming edge $(v, w)$). Because the DAG is finite and acyclic, this terminates at a DAG $G'_2$ with source set $U = \{u_j : j \in J\}$ and $|E(G'_2)| \le \sum_{t=t^*}^T |S_t|$ computing all $n$ outputs $Y$.

We claim every source node $u_{j_0} \in U$ has out-degree $\mathrm{outdeg}_{G'_2}(u_{j_0}) \ge 1$. Suppose for contradiction that $\mathrm{outdeg}_{G'_2}(u_{j_0}) = 0$ for some $j_0 \in J$. Then every node in $G'_2$ other than $u_{j_0}$ computes a linear combination of $B \setminus \{b_{j_0}\}$. In particular, every output $y \in Y$ whose pointer does not equal $u_{j_0}$ lies in $\mathrm{span}(B \setminus \{b_{j_0}\})$. Since at most one output ($b_{j_0}$ itself, if $b_{j_0} \in Y$) can point to $u_{j_0}$, there exists $m \in \{0, \dots, n - 1\}$ such that $Y \setminus \{y_m\} \subseteq \mathrm{span}(B \setminus \{b_{j_0}\})$. However, by Lemma 1(2), $\dim \mathrm{span}(Y \setminus \{y_m\}) = n - 1 > n - 2 = \dim \mathrm{span}(B \setminus \{b_{j_0}\})$, a contradiction.

Hence every $u_j \in U$ has $\mathrm{outdeg}_{G'_2}(u_j) \ge 1$, so
$$\sum_{t=t^*}^T |S_t| \ge |E(G'_2)| \ge \sum_{j \in J} \mathrm{outdeg}_{G'_2}(u_j) \ge n - 1.$$

Summing Phase 1 and Phase 2 yields $\sum_{t=1}^T |S_t| \ge 2(n - 1) + (n - 1) = 3n - 3$. Combined with Part A, $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$. $\square$

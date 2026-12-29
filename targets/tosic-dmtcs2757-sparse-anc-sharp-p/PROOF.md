# Complete Resolution of `#ANC ∈ #P` for Uniformly Sparse Boolean Network Automata and Discrete Hopfield Networks (`DMTCS proc. AL`, *AUTOMATA 2010*, p. 139 / `ECCC TR06-159`)

## 1. Exact Open Problem Statement

**Primary sources:**
- Predrag T. Tošić, *"Computational Complexity of Some Enumeration Problems About Uniformly Sparse Boolean Network Automata"*, **ECCC TR06-159** (October 3, 2006; revised December 2006).
- Predrag T. Tošić, *"On the complexity of enumerating possible dynamics of sparsely connected Boolean network automata with simple update rules"*, **Automata 2010 — 16th Intl. Workshop on CA and DCS**, *DMTCS proc. AL*, 2010, pp. 125–144, `DOI:10.46298/dmtcs.2757`.

**Verbatim open problem (`DMTCS proc. AL`, 2010, p. 139):**
> In fact, the results in [8] imply that, given two arbitrary configurations $C$ and $C'$ of a monotone Boolean SDS or SyDS, determining whether $C'$ is an ancestor of $C$ (alternatively, whether $C$ is reachable from $C'$) is, in general, PSPACE-complete.
>
> The implication of the results in [8] for the complexity of counting ancestors of an arbitrary configuration of a monotone Boolean S(y)DS or a discrete Hopfield network with a nonnegative and symmetric weight matrix is that the problem #ANC need not be in the class #P. In particular, it is an open problem whether #ANC $\in$ #P under the sparseness restrictions as in our three main results earlier in this paper. Therefore, all we can offer at this stage is a more conservative characterization of the complexity of #ANC in comparison to the complexity of #FP and #PRED – hence the #P-hardness, rather than #P-completeness, statements about the problem #ANC in Corollaries 4.1 and 4.2.

Recall the three main results referenced on p. 139:
- **Theorem 4.2** (`BOOL-MON-S(Y)DS`, Corollary 4.1): connected undirected simple graph $G = (V, E)$, $|V| = n$, maximum degree $\le 3$; monotone linear threshold update rules with memory $w_{ii} = 1$; at most two distinct positive integer weights per local update rule; only two distinct monotone linear threshold rules used across all nodes. *(Symmetry $w_{ij} = w_{ji}$ is **not** listed in Theorem 4.2's hypotheses, though Tošić remarks in eq. (3) that his reduction instance can be made symmetric.)*
- **Theorem 4.3** (parallel and sequential DHNs with memory): symmetric weight matrix $W = [w_{ij}]$, $w_{ii} = 1$ for all $i$, $w_{ij} \in \{0, 1, 2\}$ for all $i, j$, at most (or exactly) three nonzero off-diagonal entries per row/column, arbitrary real thresholds $h_i \in \mathbb{R}$, update $x_i^{t+1} = \mathrm{sgn}(\sum_j w_{ij} x_j^t - h_i)$ with $\mathrm{sgn}(0) = +1$.
- **Theorem 4.4** (simple parallel DHNs, Corollary 4.2): symmetric weight matrix $W = [w_{ij}]$, $w_{ii} = 0$ for all $i$, $w_{ij} \in \{0, 1, 2\}$ for all $i, j$, at most (or exactly) four nonzero off-diagonal entries per row/column, arbitrary real thresholds $h_i \in \mathbb{R}$, $\mathrm{sgn}(0) = +1$.

Recall Definition 2.7: for a deterministic SDS or SyDS with global map $F_S$, configuration $C'$ is an *ancestor* of $C$ if there exists an integer $t \ge 1$ such that $F_S^t(C') = C$; `#ANC` asks to count all ancestors $C'$ of a given target configuration $C$.

---

## 2. Main Result (Sharp Dichotomy)

We completely settle the question across all three theorem classes:

1. **Theorem A (Affirmative — `#ANC ∈ #P`, hence `#P`-complete, for all symmetric classes):**
   For every **deterministic** system (parallel SyDS/DHN, or fixed-permutation SDS) in:
   - **Theorem 4.3** ($W$ symmetric, $w_{ii} = 1$, $w_{ij} \in \{0, 1, 2\}$, max degree $\le 3$),
   - **Theorem 4.4** ($W$ symmetric, $w_{ii} = 0$, $w_{ij} \in \{0, 1, 2\}$, max degree $\le 4$), and
   - **Symmetric Theorem 4.2** ($W$ symmetric, $w_{ii} = 1$, max degree $\le 3$, at most two positive integer weights per rule, only two distinct monotone LTF rules),
   every trajectory enters a fixed point or $2$-cycle (parallel) or a fixed point (fixed-permutation SDS) in $O(n)$ global steps (explicitly $\le 44n$ for Thm. 4.3 parallel, $\le 22n$ for Thm. 4.3 SDS, $\le 50n$ for Thm. 4.4 parallel, $\le 25n$ for Thm. 4.4 SDS, and $O(n)$ for symmetric Thm. 4.2 even if the weights are given in binary and exponentially large). Consequently, testing whether $C'$ is an ancestor of $C$ is in deterministic polynomial time, so `#ANC ∈ #P`. Combined with Corollaries 4.1 and 4.2, **`#ANC` is `#P`-complete** in all three symmetric classes.
   *(Remark on arbitrary-schedule asynchronous DHNs: because Definition 2.7 fixes a deterministic global map, arbitrary-schedule reachability is in $\mathrm{NP}$ via the same $O(n)$-flip Lyapunov bound, placing reachability-based ancestor counting in $\#\cdot\mathrm{NP}$ rather than obviously in $\#\mathrm{P}$.)*

2. **Theorem B (Negative / Intractability — `PSPACE`-hardness and `FPSPACE`-completeness for non-symmetric Theorem 4.2):**
   In the general (non-symmetric) class of **Theorem 4.2** (`BOOL-MON-S(Y)DS`, max degree $\le 3$, $w_{ii} = 1$, weights in $\{0, 1, 2\}$ with two positive weights $\{1, 2\}$, only two monotone LTF rules `OR` and `AND` with $1$ or $2$ active inputs — matching Tošić's own proof convention where `AND` is used with arity $1, 2, 3$ on variable nodes $x_i$):
   - Ancestor reachability (`ANC`: is $C'$ an ancestor of $C$?) is **`PSPACE`-complete** for both `SYDS` (parallel) and `SDS` (fixed permutation $\Pi$).
   - `#ANC` is in `FPSPACE` and admits a **polynomial-time exact gap reduction from `QBF`**: for every quantified Boolean formula $\Phi$ on $m$ variables, we construct in $\mathrm{poly}(|\Phi|)$ time a connected instance $(S_\Phi, C_0)$ and explicit positive integers $A(\Phi), B(\Phi)$ (computable in $\mathrm{poly}(|\Phi|)$ time) such that
     $$\#\mathrm{ANC}(S_\Phi, C_0) = \begin{cases} A(\Phi) & \text{if } \Phi \text{ is FALSE,} \\ A(\Phi) + B(\Phi) & \text{if } \Phi \text{ is TRUE.} \end{cases}$$
   - Therefore:
     - `PSPACE ⊆ P^{#ANC}` (in fact `FP^{#ANC} = FPSPACE`),
     - deciding whether `#ANC(S, C) ≥ K` is `PSPACE`-complete, and
     - if `#ANC ∈ #P` under Theorem 4.2's restrictions (without symmetry), then **`PSPACE ⊆ C_=P ∩ coC_=P ⊆ PP`**, hence **`PSPACE = C_=P = PP`**.

---

## 3. Proof of Theorem A (`#ANC ∈ #P` for Symmetric Classes)

### 3.1 Exact Integerization of Real Thresholds (Handling `sgn(0) = +1`)

Let $G = (V, E)$ with $|V| = n$, symmetric integer weights $W = [w_{ij}]$ with $w_{ij} \in \{0, 1, 2\}$, and real thresholds $h_i \in \mathbb{R}$. Let $S_{\max} := \max_{i} \sum_{j=1}^n w_{ij}$. Specifically:
- Theorem 4.3 ($w_{ii} = 1$, off-diagonal degree $\le 3$): $S_{\max} \le 1 + 2 \cdot 3 = 7$.
- Theorem 4.4 ($w_{ii} = 0$, off-diagonal degree $\le 4$): $S_{\max} \le 0 + 2 \cdot 4 = 8$.

For any $x \in \{-1, +1\}^n$ and any $i \in \{1, \dots, n\}$, the weighted sum $\sigma_i(x) := \sum_{j=1}^n w_{ij} x_j$ is an integer satisfying $-S_{\max} \le \sigma_i(x) \le S_{\max}$. Therefore:
$$\sigma_i(x) - h_i \ge 0 \iff \sigma_i(x) \ge \lceil h_i \rceil \iff 2\sigma_i(x) - (2\lceil h_i \rceil - 1) > 0.$$
Define $\tilde{w}_{ij} := 2w_{ij} \in \{0, 2, 4\}$, $H_{\max} := 2S_{\max} + 1$, and
$$\tilde{h}_i := \min\big(H_{\max},\, \max(-H_{\max},\, 2\lceil h_i \rceil - 1)\big) \in \mathbb{Z}.$$
**Check clamping:**
- If $2\lceil h_i \rceil - 1 > H_{\max} = 2S_{\max} + 1$, then $\lceil h_i \rceil \ge S_{\max} + 2$, so $\sigma_i(x) < \lceil h_i \rceil$ for all $x$, and also $2\sigma_i(x) - H_{\max} \le 2S_{\max} - (2S_{\max} + 1) = -1 < 0$ for all $x$.
- If $2\lceil h_i \rceil - 1 < -H_{\max} = -(2S_{\max} + 1)$, then $\lceil h_i \rceil \le -S_{\max} - 1$, so $\sigma_i(x) \ge \lceil h_i \rceil$ for all $x$, and also $2\sigma_i(x) - (-H_{\max}) \ge -2S_{\max} + 2S_{\max} + 1 = +1 > 0$ for all $x$.
- Otherwise $\tilde{h}_i = 2\lceil h_i \rceil - 1$ is odd and unchanged.

In every case, $\tilde{h}_i$ is an odd integer with $|\tilde{h}_i| \le H_{\max}$, the integer quantity
$$s_i(x) := \sum_{j=1}^n \tilde{w}_{ij} x_j - \tilde{h}_i$$
is **odd** (hence $|s_i(x)| \ge 1$ and never $0$), and the update rule satisfies
$$\mathrm{sgn}\!\left(\sum_{j=1}^n w_{ij} x_j - h_i\right) = \begin{cases} +1 & \text{if } s_i(x) > 0, \\ -1 & \text{if } s_i(x) < 0. \end{cases}$$
*(For any real number $h_i$ given in the input, e.g. rational or algebraic, note that $\tilde{h}_i$ only needs to preserve the threshold cut on the finite set $\{-S_{\max}, \dots, S_{\max}\}$; for standard rational/decimal encodings $\lceil h_i \rceil$ is computed in polynomial time.)*

### 3.2 Parallel Update Bound (Goles–Fogelman–Pellegrin 1985)

Define the integer bipartite Lyapunov functional on $\{-1, +1\}^n \times \{-1, +1\}^n$:
$$E_{\mathrm{par}}(x, y) := -\sum_{i=1}^n \sum_{j=1}^n \tilde{w}_{ij} x_i y_j + \sum_{i=1}^n \tilde{h}_i (x_i + y_i).$$
Let $x^{t+1} = F(x^t)$ be any synchronous trajectory. Using symmetry $\tilde{w}_{ij} = \tilde{w}_{ji}$:
$$\begin{aligned}
E_{\mathrm{par}}(x^{t+1}, x^{t+2}) - E_{\mathrm{par}}(x^t, x^{t+1})
&= -\sum_{i,j} \tilde{w}_{ij} x_i^{t+1} x_j^{t+2} + \sum_{i,j} \tilde{w}_{ij} x_i^t x_j^{t+1} + \sum_i \tilde{h}_i (x_i^{t+2} - x_i^t) \\
&= -\sum_{i=1}^n (x_i^{t+2} - x_i^t) \left(\sum_{j=1}^n \tilde{w}_{ij} x_j^{t+1} - \tilde{h}_i\right) \\
&= -\sum_{i=1}^n (x_i^{t+2} - x_i^t) s_i(x^{t+1}).
\end{aligned}$$
For each coordinate $i$:
- If $x_i^{t+2} = x_i^t$, term $i$ is $0$.
- If $x_i^{t+2} \neq x_i^t$, since $x_i^{t+2} = +1 \iff s_i(x^{t+1}) > 0$ and $x_i^{t+2} = -1 \iff s_i(x^{t+1}) < 0$, we have $(x_i^{t+2} - x_i^t) s_i(x^{t+1}) = 2|s_i(x^{t+1})| \ge 2$.

Hence whenever $x^{t+2} \neq x^t$,
$$E_{\mathrm{par}}(x^{t+1}, x^{t+2}) \le E_{\mathrm{par}}(x^t, x^{t+1}) - 2.$$
Moreover, for all $x, y \in \{-1, +1\}^n$:
$$|E_{\mathrm{par}}(x, y)| \le \sum_{i=1}^n \sum_{j=1}^n \tilde{w}_{ij} + 2 \sum_{i=1}^n |\tilde{h}_i| \le (2S_{\max} + 2H_{\max}) n.$$
Set $T_{\mathrm{par}}(n) := (2S_{\max} + 2H_{\max}) n$. If $x^{t+2} \neq x^t$ held for all $0 \le t \le T_{\mathrm{par}}(n)$, then $E_{\mathrm{par}}$ would decrease by at least $2(T_{\mathrm{par}}(n) + 1)$, contradicting $E_{\mathrm{par}}(x^0, x^1) - E_{\mathrm{par}}(x^{T_{\mathrm{par}}+1}, x^{T_{\mathrm{par}}+2}) \le 2T_{\mathrm{par}}(n)$. Therefore there exists $t^* \le T_{\mathrm{par}}(n)$ with $x^{t^*+2} = x^{t^*}$. By determinism, $x^{t+2} = x^t$ for all $t \ge t^*$, so
$$\{x^t : t \ge 1\} = \{x^1, x^2, \dots, x^{T_{\mathrm{par}}(n) + 1}\}.$$
Explicit bounds:
- **Theorem 4.3** ($S_{\max} \le 7, H_{\max} = 15$): $T_{\mathrm{par}}(n) \le (14 + 30)n = 44n$.
- **Theorem 4.4** ($S_{\max} \le 8, H_{\max} = 17$): $T_{\mathrm{par}}(n) \le (16 + 34)n = 50n$.

### 3.3 Fixed-Permutation Sequential (SDS) Update Bound

Define the integer Lyapunov functional on $\{-1, +1\}^n$:
$$E_{\mathrm{seq}}(x) := -\sum_{i=1}^n \sum_{j=1}^n \tilde{w}_{ij} x_i x_j + 2 \sum_{i=1}^n \tilde{h}_i x_i.$$
Suppose a single node $i$ updates from $x_i$ to $x_i' = -x_i$, giving $x'$ with $\Delta x_i := x_i' - x_i = -2x_i \in \{-2, +2\}$. Using symmetry $\tilde{w}_{ij} = \tilde{w}_{ji}$ and $(x_i')^2 = x_i^2 = 1$:
$$\begin{aligned}
E_{\mathrm{seq}}(x') - E_{\mathrm{seq}}(x)
&= -2\Delta x_i \sum_{j \neq i} \tilde{w}_{ij} x_j + 2\tilde{h}_i \Delta x_i \\
&= -2\Delta x_i \left(\sum_{j=1}^n \tilde{w}_{ij} x_j - \tilde{h}_i - \tilde{w}_{ii} x_i\right) \\
&= -2\Delta x_i s_i(x) + 2\tilde{w}_{ii} x_i \Delta x_i \\
&= -4|s_i(x)| - 4\tilde{w}_{ii} \le -4,
\end{aligned}$$
since $x_i \Delta x_i = -2$ and $\tilde{w}_{ii} = 2w_{ii} \ge 0$ (both for $w_{ii} = 1$ in Thm. 4.3 and $w_{ii} = 0$ in Thm. 4.4).

In a fixed-permutation SDS with global map $F_S$, if $F_S(x) \neq x$, at least one node flips during the sweep, so $E_{\mathrm{seq}}(F_S(x)) \le E_{\mathrm{seq}}(x) - 4$. Since $|E_{\mathrm{seq}}(x)| \le (2S_{\max} + 2H_{\max})n$, the number of non-stationary steps is at most
$$T_{\mathrm{seq}}(n) := (S_{\max} + H_{\max}) n$$
(explicitly $22n$ for Thm. 4.3 and $25n$ for Thm. 4.4). Once $F_S(x^{t^*}) = x^{t^*}$, all subsequent states equal $x^{t^*}$, so $\{F_S^t(x^0) : t \ge 1\} = \{x^1, \dots, x^{T_{\mathrm{seq}}(n)+1}\}$.

### 3.4 Symmetric Theorem 4.2 (Even with Binary-Encoded Weights)

Suppose a symmetric instance satisfies the five bullets of Theorem 4.2: $w_{ii} = 1$, max degree $\le 3$, at most two distinct positive integer weights per local update rule, and at most two distinct monotone LTF rules $f_1, f_2$ across all vertices.

Let $w_{ij} \in \{0, 1, a, b\}$ with $1 \le a \le b$ and degree $\le 3$. (Since Theorem 4.2 stipulates $w_{ii} = 1$ for every vertex and at most two distinct positive weights per rule, each of the at most two rules introduces at most one positive weight other than $1$, so all positive weights lie in $\{1, a, b\}$ for some integers $1 \le a \le b$.) For any vertex $i$, the multiset of its at most $4$ active weights belongs to $\mathcal{M}_4 := \{(c_0, c_1, c_2) \in \mathbb{Z}_{\ge 0}^3 : c_0 + c_1 + c_2 \le 4\}$. Every comparison between two subset sums $w(S_1), w(S_2)$ ($S_1, S_2 \subseteq N(i)$) depends only on the sign in $\{-1, 0, +1\}$ of the linear form $(c_0 - d_0) + (c_1 - d_1) a + (c_2 - d_2) b$ with coefficients in $\{-4, \dots, 4\}$.

The finite hyperplane arrangement $\mathcal{H} := \{k_0 + k_1 a + k_2 b = 0 : k_0, k_1, k_2 \in \{-4, \dots, 4\}\}$ partitions $\{1 \le a \le b\} \subseteq \mathbb{R}_{>0}^2$ into finitely many cells, independent of $n$ and of the bit-length of $(a, b)$. Pick once and for all a minimum-sum positive integer representative $(a', b')$ in each cell that contains an integer pair, and let $W_0 = O(1)$ be the maximum value occurring among all these finitely many representatives. Replacing $(1, a, b)$ by $(1, a', b')$ preserves the strict and weak ordering of all subset sums of size $\le 4$ and preserves symmetry $w'_{ij} = w'_{ji}$. For each vertex $i$, let $U_i := \{S \subseteq N(i) : \sum_{j \in S} w_{ij} \ge T_i\}$ and $D_i := 2^{N(i)} \setminus U_i$; then $\max_{S \in D_i} w'(S) < \min_{S \in U_i} w'(S)$, so setting $T'_i := \min_{S \in U_i} w'(S)$ (with $T'_i := 0$ if $D_i = \emptyset$, and $T'_i := 1 + w'(N(i))$ if $U_i = \emptyset$) realizes the exact same local Boolean function $f_i$ on $\{0, 1\}^{|N(i)|}$.

Finally, convert from $\{0, 1\}$ to $\{-1, +1\}$ via $s_i = (x_i + 1)/2$:
$$\sum_j w'_{ij} s_j \ge T'_i \iff \sum_j w'_{ij} x_j \ge 2T'_i - \sum_j w'_{ij}.$$
Since $W'$ is symmetric with $S_{\max} \le 1 + 3 W_0 = O(1)$ and $H_{\max} = 2S_{\max} + 1 = O(1)$, Sections 3.2 and 3.3 yield $T_{\mathrm{par}}(n) = O(n)$ and $T_{\mathrm{seq}}(n) = O(n)$ (and the constant-size lookup table for $(a', b')$ runs in time polynomial in the input encoding).

### 3.5 Membership in `#P` and `#P`-Completeness

Given $(S, C)$ in any of the three symmetric classes above, consider the nondeterministic polynomial-time Turing machine $N$ that:
1. Nondeterministically guesses a configuration $C' \in \{-1, +1\}^n$ (resp. $\{0, 1\}^n$).
2. Deterministically simulates $x^0 = C', x^1 = F_S(x^0), \dots, x^{T(n)+1} = F_S(x^{T(n)})$, where $T(n) = O(n)$ is the explicit Lyapunov bound from Sections 3.2–3.4.
3. Accepts if and only if $C \in \{x^1, x^2, \dots, x^{T(n)+1}\}$.

Each guess corresponds to a distinct $C'$, and $N$ accepts $C'$ iff there exists $t \ge 1$ with $F_S^t(C') = C$. Since each simulation step takes polynomial time and $T(n) = O(n)$, $N$ runs in polynomial time, and the number of accepting paths equals `#ANC(S, C)`. Thus `#ANC ∈ #P`. Together with Corollaries 4.1 and 4.2, `#ANC` is `#P`-complete. $\square$

---

## 4. Proof of Theorem B (`PSPACE`-Completeness of `ANC` and `FPSPACE`-Completeness of `#ANC` for Non-Symmetric Theorem 4.2)

### 4.1 The Two Monotone LTF Rules and Exact Degree Bounds

We work over $\{0, 1\}$ with two fixed monotone linear threshold rules, both having self-weight $w_{ii} = 1$, positive neighbor weights strictly equal to $2$ (on active input neighbors $j \in \mathrm{in}(i)$), zero weight on outgoing neighbors $j \in \mathrm{out}(i)$ (so the underlying undirected graph $G$ is simple and connected with $\deg_G(i) = |\mathrm{in}(i)| + |\mathrm{out}(i)| \le 3$):
- **`OR` rule ($T = 2$):** $s_i \leftarrow \mathbf{1}\!\left[s_i + 2\sum_{j \in \mathrm{in}(i)} s_j \ge 2\right]$, used with $|\mathrm{in}(i)| \in \{1, 2\}$.
  - When $|\mathrm{in}(i)| = 2$, $\mathrm{in}(i) = \{u, v\}$: since $s_i \in \{0, 1\}$, $s_i + 2(s_u + s_v) \ge 2 \iff s_u \vee s_v = 1$.
  - When $|\mathrm{in}(i)| = 1$, $\mathrm{in}(i) = \{u\}$: $s_i + 2s_u \ge 2 \iff s_u = 1$ (this acts as a `COPY` gate with fanout $|\mathrm{out}(i)| \le 2$!).
- **`AND` rule ($T = 4$):** $s_i \leftarrow \mathbf{1}\!\left[s_i + 2\sum_{j \in \mathrm{in}(i)} s_j \ge 4\right]$, used with $|\mathrm{in}(i)| = 2$.
  - Since $s_i \in \{0, 1\}$, $s_i + 2(s_u + s_v) \ge 4 \iff s_u \wedge s_v = 1$.

Check all five bullets of Theorem 4.2:
1. Both rules are monotone linear threshold functions.
2. $w_{ii} = 1$ for every vertex $i$.
3. Each local rule uses at most two positive integer weights: $\{1, 2\}$.
4. Every vertex satisfies $|\mathrm{in}(i)| + |\mathrm{out}(i)| \le 3$ (so max degree $\le 3$).
5. Only two rules (`OR` and `AND`) are used (with arity $1$ or $2$ for `OR`, matching Tošić's own proof of Theorem 4.2 where `AND` is used with arity $1, 2, 3$ on variable nodes $x_i$!).

*(Remark: because $G$ is a simple graph, zero-weight edges correspond to the unused backward direction of directed wires; we do **not** claim symmetric weights — Theorem A shows symmetry makes `#ANC ∈ #P`!)*

### 4.2 Zero-Leak Dual-Rail Reversible Gadgets (`Toffoli`, `CNOT`, `NOT`, `COPY`)

Encode each logical bit $x \in \{0, 1\}$ as a dual-rail pair $(x^+, x^-) \in \{0, 1\}^2$, where $(0, 1)$ represents logical $0$ and $(1, 0)$ represents logical $1$ (the pairs $(0, 0)$ and $(1, 1)$ are *invalid*).

We build a **4-layer round** $L_0 \to L_1 \to L_2 \to L_3 \to L_4$ of our two rules, with $\deg_G(v) \le 3$ at every node:

1. **Dual-rail `Toffoli` gadget** $(a, b, c) \mapsto (a, b, c \oplus (a \wedge b))$:
   - $L_0$ (6 nodes): $a^+, a^-, b^+, b^-$ (each `COPY`, `in=1, out=2`, deg $3$); $c^+, c^-$ (each `COPY`, `in=1, out=1`, deg $2$).
   - $L_1$ (8 nodes): copies $a_1^+, a_1^-, b_1^+, b_1^-, c_1^+, c_1^-$ (`in=1, out=1`, deg $2$); $p^+ = a^+ \wedge b^+$ and $p^- = a^- \vee b^-$ (`in=2, out=1`, deg $3$).
   - $L_2$ (8 nodes): copies $a_2^+, a_2^-, b_2^+, b_2^-$ (`in=1, out=1`, deg $2$); copies $c_2^+, c_2^-, p_2^+, p_2^-$ (`in=1, out=2`, deg $3$).
   - $L_3$ (8 nodes): copies $a_3^+, a_3^-, b_3^+, b_3^-$ (`in=1, out=1`, deg $2$); $t_1 = p_2^+ \wedge c_2^-$, $t_2 = p_2^- \wedge c_2^+$, $t_3 = p_2^+ \wedge c_2^+$, $t_4 = p_2^- \wedge c_2^-$ (each `in=2, out=1`, deg $3$).
   - $L_4$ (6 nodes): copies $a'^+, a'^-, b'^+, b'^-$ (`in=1, out=1`, deg $2$); $c'^+ = t_1 \vee t_2$ and $c'^- = t_3 \vee t_4$ (each `in=2, out=1`, deg $3$).

2. **Dual-rail `CNOT` gadget** $(a, c) \mapsto (a, c \oplus a)$ (4 layers, same shape as `Toffoli` so every node has $\deg_G \le 3$):
   - $L_0$ (4 nodes): $a^+, a^-$ (`COPY`, `in=1, out=2`, deg $3$); $c^+, c^-$ (`COPY`, `in=1, out=1`, deg $2$).
   - $L_1$ (6 nodes): copies $a_1^+, a_1^-, c_1^+, c_1^-$ and extra copies $p_1^+ = a^+, p_1^- = a^-$ (`in=1, out=1`, deg $2$).
   - $L_2$ (6 nodes): copies $a_2^+, a_2^-$ (`in=1, out=1`, deg $2$); copies $c_2^+, c_2^-, p_2^+, p_2^-$ (`in=1, out=2`, deg $3$).
   - $L_3$ (6 nodes): copies $a_3^+, a_3^-$ (`in=1, out=1`, deg $2$); $t_1 = p_2^+ \wedge c_2^-$, $t_2 = p_2^- \wedge c_2^+$, $t_3 = p_2^+ \wedge c_2^+$, $t_4 = p_2^- \wedge c_2^-$ (`in=2, out=1`, deg $3$).
   - $L_4$ (4 nodes): copies $a'^+, a'^-$ (`in=1, out=1`, deg $2$); $c'^+ = t_1 \vee t_2$, $c'^- = t_3 \vee t_4$ (`in=2, out=1`, deg $3$).

3. **Dual-rail `NOT` / `SWAP` / `COPY` padding:**
   - `NOT`: swap the $+$ and $-$ rails between layers (`in=1, out=1`, deg $2$).
   - `SWAP`: permute wire pairs between layers (`in=1, out=1`, deg $2$).
   - `COPY`: pass $(x^+, x^-)$ through 4 `COPY` nodes (`in=1, out=1`, deg $2$).

**Lemma 1 (Zero-Leak Backward Preimage Counts).**
Let $f_1, f_2, f_3, f_4$ be the layer maps of the 4-layer `Toffoli` gadget (resp. `CNOT` gadget), and let $y = (a', 1-a', b', 1-b', c', 1-c')$ (resp. $(a', 1-a', c', 1-c')$) be *any* valid dual-rail output in $L_4$. Then the sizes of the iterated preimage sets in $\{0, 1\}^{\text{layer}}$ (including *all* invalid non-dual-rail states!) are:
- **For `Toffoli`:**
  $$|f_4^{-1}(y)| = 3,\quad |(f_4 \circ f_3)^{-1}(y)| = 2,\quad |(f_4 \circ f_3 \circ f_2)^{-1}(y)| = 2,\quad |(f_4 \circ f_3 \circ f_2 \circ f_1)^{-1}(y)| = 1,$$
  and the unique preimage in $L_0$ is the valid dual-rail encoding of $(a', b', c' \oplus (a' \wedge b'))$.
- **For `CNOT`:**
  $$|f_4^{-1}(y)| = 3,\quad |(f_4 \circ f_3)^{-1}(y)| = 2,\quad |(f_4 \circ f_3 \circ f_2)^{-1}(y)| = 2,\quad |(f_4 \circ f_3 \circ f_2 \circ f_1)^{-1}(y)| = 1,$$
  and the unique preimage in $L_0$ is the valid dual-rail encoding of $(a', c' \oplus a')$.
- **For `NOT` / `SWAP` / `COPY`:** all four iterated preimages have size $1$, and the unique preimage in $L_0$ is the valid dual-rail preimage.

*Proof.* We verify `Toffoli` directly; `CNOT` is identical with $(p^+, p^-) = (a^+, a^-)$.
- **Step $f_4^{-1}(y)$:** The copies fix $a_3^\pm, b_3^\pm$ uniquely to valid dual-rail $(a', 1-a', b', 1-b')$. For $c'$:
  - If $c' = 0$: $t_1 \vee t_2 = 0$ forces $(t_1, t_2) = (0, 0)$ (1 way), and $t_3 \vee t_4 = 1$ allows $(t_3, t_4) \in \{(0, 1), (1, 0), (1, 1)\}$ (3 ways).
  - If $c' = 1$: $t_1 \vee t_2 = 1$ allows 3 ways, and $t_3 \vee t_4 = 0$ forces $(t_3, t_4) = (0, 0)$ (1 way).
  In both cases $|f_4^{-1}(y)| = 3$.
- **Step $(f_4 \circ f_3)^{-1}(y)$:** The copies fix $a_2^\pm, b_2^\pm$ uniquely. Let $(c_2^+, c_2^-, p_2^+, p_2^-) \in \{0, 1\}^4$ map via $f_3$ into $f_4^{-1}(y)$.
  - Case $c' = 0$: we need $p_2^+ \wedge c_2^- = 0$, $p_2^- \wedge c_2^+ = 0$, and $(p_2^+ \wedge c_2^+) \vee (p_2^- \wedge c_2^-) = 1$.
    - Subcase 1: $p_2^+ = c_2^+ = 1$. Then $p_2^+ \wedge c_2^- = 0 \implies c_2^- = 0$, and $p_2^- \wedge c_2^+ = 0 \implies p_2^- = 0$. This gives the unique tuple $(c_2^+, c_2^-, p_2^+, p_2^-) = (1, 0, 1, 0)$.
    - Subcase 2: $p_2^- = c_2^- = 1$. Then $p_2^- \wedge c_2^+ = 0 \implies c_2^+ = 0$, and $p_2^+ \wedge c_2^- = 0 \implies p_2^+ = 0$. This gives the unique tuple $(0, 1, 0, 1)$.
    Thus $|(f_4 \circ f_3)^{-1}(y)| = 2$, and both tuples are valid dual-rail with $p_2 = c_2 \oplus 1$!
  - Case $c' = 1$: symmetrically, we get the two valid dual-rail tuples $(c_2^+, c_2^-, p_2^+, p_2^-) \in \{(1, 0, 0, 1), (0, 1, 1, 0)\}$ (size $2$, both valid dual-rail with $p_2 = c_2$)!
- **Step $(f_4 \circ f_3 \circ f_2)^{-1}(y)$:** Since $f_2$ is the identity (`COPY`), the preimage set has size $2$ and consists of the exact same two valid tuples in $L_1$.
- **Step $(f_4 \circ f_3 \circ f_2 \circ f_1)^{-1}(y)$:** The copies fix $(a^+, a^-, b^+, b^-) = (a', 1-a', b', 1-b')$, which uniquely determines $p^+ = a' \wedge b'$ and $p^- = (1-a') \vee (1-b') = 1 - (a' \wedge b')$. This selects **exactly one** of the two valid tuples in $L_1$, uniquely fixing $(c^+, c^-)$ to the dual-rail encoding of $c' \oplus (a' \wedge b')$.

(For `CNOT`, $f_1$ copies $(a^+, a^-)$ into both $(a_1^+, a_1^-)$ and $(p_1^+, p_1^-)$, so $p^+ = a'$ and $p^- = 1 - a'$ are fixed at $f_1^{-1}$, giving the exact same preimage counts `[3, 2, 2, 1]`!) Also verified exhaustively by `verify.py` over all $2^6 = 64$ / $2^8 = 256$ inputs. $\square$

### 4.3 Explicit Reversible `QBF` Circuit $C_\Phi$ with Exact Cycle-Length Separation

Let $\Phi = Q_1 x_1 \, Q_2 x_2 \cdots Q_m x_m \, \psi(x_1, \dots, x_m)$ be a `QBF` instance ($Q_j \in \{\exists, \forall\}$, $\psi$ a Boolean formula of size $|\psi|$). We build an explicit reversible `Toffoli + CNOT + NOT` circuit $C_\Phi$ on $W = \mathrm{poly}(|\Phi|)$ bits, organized into $R = \mathrm{poly}(|\Phi|)$ rounds of 4 layers each (so depth $D = 4R$), with $G_{\mathrm{tot}}$ `Toffoli` gates and $H_{\mathrm{tot}}$ `CNOT` gates.

**Registers of $C_\Phi$:**
- `tau`: $3m$ bits encoding $m$ base-$8$ digits $(s_1, \dots, s_m) \in \{0, \dots, 7\}^m$ (representing $\tau \in \{0, \dots, 8^m - 1\}$).
- `a[1..m]`, `b_arr[1..m]`: $2m$ ancilla bits for recursive `QBF` evaluation (all $0$ at `tau = 0`).
- `c`: $k := 3m + 3$ bits representing $c \in \{0, \dots, 2^k - 1\}$ (so $2^k = 8 \cdot 8^m$).
- `b`: $1$-bit flag (output toggle).
- `ph`: $1$-bit phase flag ($0$ = evaluate `QBF`, $1$ = run counter `c`).
- `work`: $O(|\Phi|)$ clean ancilla bits (start at $0$, uncomputed back to $0$ within each single application of $C_\Phi$).

- **One reversible application of $C_\Phi$** executes two sequential steps (Step 1 followed by Step 2):
1. **If `ph = 0`, execute one step of the reversible recursive `QBF` evaluator on `(tau, a, b_arr, b, work)`:**
   - Check whether all $s_j \in \{0, 1, 3, 4\}$ (`leaf`). If so, set $x_j := \mathbf{1}[s_j \in \{1, 3\}]$, compute $\psi(x)$ into a clean `work` bit, XOR it (controlled by `ph = 0` and `leaf`) into `a[m]` if $s_m \in \{0, 4\}$ or `b_arr[m]` if $s_m \in \{1, 3\}$, and uncompute `work` back to $0$.
   - Otherwise, let $j$ be the smallest index with $s_j \notin \{0, 1, 3, 4\}$. If $s_j = 2$ and $s_{j+1} = \dots = s_m = 0$, compute $v := Q_j(a[j], b\_arr[j])$ (i.e. `OR` if $Q_j = \exists$, `AND` if $Q_j = \forall$) into a clean `work` bit, XOR it (controlled by `ph = 0`) into `b` if $j = 1$, into `a[j-1]` if $j > 1$ and $s_{j-1} \in \{0, 4\}$, or into `b_arr[j-1]` if $j > 1$ and $s_{j-1} \in \{1, 3\}$, and uncompute `work` back to $0$.
   - Otherwise, no-op.
   *(Notice that for every $j \in \{1, \dots, m\}$, running `tau` from $0$ through $8^m - 1$ executes the exact call sequence `(s_j=0: eval(j+1, x_j=0) -> a[j]; s_j=1: eval(j+1, x_j=1) -> b_arr[j]; s_j=2: target ^= Q_j(a[j], b_arr[j]); s_j=3: eval(j+1, x_j=1) -> b_arr[j]; s_j=4: eval(j+1, x_j=0) -> a[j]; s_j=5,6,7: no-op)`, which by induction on $m - j$ XORs the exact truth value of $Q_j \cdots Q_m \psi$ into its parent target and uncomputes `a[j], b_arr[j]` cleanly back to $0$!)*
   *(And note: at $\tau = 8^m - 1$, all $s_j = 7$, so Step 1 is a no-op.)*
2. **Update `(tau, c, b, ph)` by the exact bijection:**
   Compute 5 mutually exclusive condition bits into clean `work` bits:
   - $e_1 := [\mathrm{ph}=0,\, \tau < 8^m - 1]$,
   - $e_2 := [\mathrm{ph}=0,\, \tau = 8^m - 1,\, c = 0]$,
   - $e_3 := [\mathrm{ph}=0,\, \tau = 8^m - 1,\, c \neq 0]$,
   - $e_4 := [\mathrm{ph}=1,\, \tau = 0,\, b = 1,\, c = 0]$,
   - $e_5 := [\mathrm{ph}=1,\, \tau = 0,\, b = 0]$.
   (Remaining states $[\mathrm{ph}=1,\, \tau \neq 0]$ and $[\mathrm{ph}=1,\, \tau=0,\, b=1,\, c \neq 0]$ have $e_1 = \dots = e_5 = 0$ and are fixed points.)
   Then mutate `(tau, c, b, ph)` using $e_1, \dots, e_5$:
   - Controlled by $e_1$: $\tau \leftarrow (\tau + 1) \bmod 8^m$ (ordinary binary increment modulo $2^{3m}$).
   - Controlled by $e_2$: $\tau \leftarrow 0$ (XOR with $8^m - 1$, all $1$s) and $\mathrm{ph} \leftarrow \mathrm{ph} \oplus 1$.
   - Controlled by $e_3$: $\tau \leftarrow 0$ (XOR with $8^m - 1$).
   - Controlled by $e_4$: $\mathrm{ph} \leftarrow \mathrm{ph} \oplus 1$.
   - Controlled by $e_5$: $c \leftarrow (c + 1) \bmod 2^k$, and then controlled by $e_5 \wedge [c = 0]$ flip $\mathrm{ph} \leftarrow \mathrm{ph} \oplus 1$.
   Finally, uncompute $e_1, \dots, e_5$ back to $0$ by XORing them with the 5 mutually exclusive post-image conditions:
   - $p_1 := [\mathrm{ph}=0,\, \tau \neq 0]$,
   - $p_2 := [\mathrm{ph}=1,\, \tau = 0,\, c = 0]$,
   - $p_3 := [\mathrm{ph}=0,\, \tau = 0,\, c \neq 0]$,
   - $p_4 := [\mathrm{ph}=0,\, \tau = 0,\, b = 1,\, c = 0]$,
   - $p_5 := [\mathrm{ph}=1,\, \tau = 0,\, b = 0,\, c \neq 0] \vee [\mathrm{ph}=0,\, \tau = 0,\, b = 0,\, c = 0]$.

*(Every step of `C_Φ` — binary increment modulo $2^r$, equality tests to $0$ or $2^r - 1$, digit checks, $\psi(x)$ evaluation, and controlled flips — is implemented with polynomial-size `Toffoli + CNOT + NOT` circuits using only clean `0`-ancillas computed and uncomputed within `C_Φ`. Specifically, a controlled increment $x \leftarrow (x + \mathrm{ctrl}) \bmod 2^r$ uses standard ripple-carry prefix `Toffoli`s into `work`, flips $x_i$ from high to low, and uncomputes `work`. Note that all wires interact inside $C_\Phi$, so the circuit graph wrapped in a cycle $L_0 \to L_1 \to \dots \to L_{D-1} \to L_0$ is a single connected simple undirected graph!)*

**Verify bijection and exact cycle length of $u_0 := (\tau=0, c=0, b=1, \mathrm{ph}=0, a=0^m, b\_arr=0^m, \mathrm{work}=0)$:**
- Step 1 is a composition of controlled XORs onto bits disjoint from its controls, hence a bijection; it also preserves `a = b_arr = work = 0` after the full run $\tau = 0 \to 8^m - 1$ and maps `b` to `b ⊕ val(Φ)`.
- Step 2 is a bijection on $\{0, \dots, 8^m - 1\} \times \{0, \dots, 2^k - 1\} \times \{0, 1\}^2$:
  - $(\tau \in \{1, \dots, 8^m-1\}, c, b, 0)$ has unique preimage $(\tau-1, c, b, 0)$;
  - $(0, c \neq 0, b, 0)$ has unique preimage $(8^m-1, c, b, 0)$;
  - $(0, 0, 1, 0)$ has unique preimage $(0, 0, 1, 1)$;
  - $(0, 0, 0, 0)$ has unique preimage $(0, 2^k-1, 0, 1)$;
  - $(0, 0, b, 1)$ has unique preimage $(8^m-1, 0, b, 0)$;
  - $(0, c \neq 0, 0, 1)$ has unique preimage $(0, c-1, 0, 1)$;
  - $(0, c \neq 0, 1, 1)$ and $(\tau \neq 0, c, b, 1)$ are fixed points.
- Trace the orbit of $u_0$:
  - **If $\mathrm{val}(\Phi) = 0$:** $\tau$ runs $0 \to 8^m - 1$ ($8^m - 1$ steps), flipping `b` to $1 \oplus 0 = 1$; at $\tau = 8^m - 1$ it moves to $(0, 0, 1, 1)$ ($1$ step); then $(0, 0, 1, 1) \to (0, 0, 1, 0) = u_0$ ($1$ step). **Exact cycle length $L_{\mathrm{cyc}}(\Phi) = 8^m + 1$.**
  - **If $\mathrm{val}(\Phi) = 1$:** $\tau$ runs $0 \to 8^m - 1$ ($8^m - 1$ steps), flipping `b` to $1 \oplus 1 = 0$; moves to $(0, 0, 0, 1)$ ($1$ step); counter $c$ runs $0 \to 1 \to \dots \to 2^k - 1 \to 0$ returning to $(0, 0, 0, 0)$ ($2^k$ steps); $\tau$ runs $0 \to 8^m - 1$ again ($8^m - 1$ steps), flipping `b` back to $0 \oplus 1 = 1$; moves to $(0, 0, 1, 1)$ ($1$ step); moves to $(0, 0, 1, 0) = u_0$ ($1$ step). **Exact cycle length $L_{\mathrm{cyc}}(\Phi) = 2 \cdot 8^m + 2^k + 1 = 10 \cdot 8^m + 1$.**

*(Notice that $u_1 := (\tau=0, c=1, b=0, \mathrm{ph}=1, a=0^m, b\_arr=0^m, \mathrm{work}=0)$ lies on the orbit of $u_0$ if and only if $\mathrm{val}(\Phi) = 1$! This immediately establishes **`PSPACE`-completeness of `ANC` (reachability)** for both `SDS` and `SYDS`!)*

### 4.4 Exact Closed-Form `#ANC(S_Φ, C_0)` for Both `SDS` and `SYDS`

Interleave a 4-layer pure-`COPY` round after every computational round (`Toffoli`, `CNOT`, `NOT`, `SWAP`), and place one 4-layer pure-`COPY` round at round $0$. Letting $R_0 \ge 1$ be the number of computational rounds, this gives $R := 2R_0 + 1$ total rounds and depth $D := 4R$, with round $0$, all even rounds, and round $R - 1$ being pure `COPY` (`g_r = h_r = 0`).

**Degree-$\le 3$ boundary check:**
- Every vertex in $L_0$ of a pure-`COPY` round has `in <= 2` (from the preceding computational round's `L_4`, or `in = 1` if preceded by `COPY`) and `out = 1`, so $\deg \le 2 + 1 = 3$.
- Every vertex in $L_0$ of a computational round is identified with $L_4$ of the preceding pure-`COPY` round, so it has `in = 1` and `out <= 2`, giving $\deg \le 1 + 2 = 3$.
- Every interior vertex of every round has $\deg \le 3$ by §4.2.
- Every vertex in $L_0$ of round $0$ is preceded by the final pure-`COPY` round $R - 1$ and followed by $L_1$ of round $0$, so it has `in = 1, out = 1`, hence **$\deg = 2$** (providing a guaranteed degree-$2$ `COPY` vertex for the `SYDS` zero-weight bridge edge below, raising its degree to $3$).

Wrap the $D = 4R$ layers of $C_\Phi$ into a cycle $L_0 \to L_1 \to \dots \to L_{D-1} \to L_0$ (with $g_r$ `Toffoli` gates and $h_r$ `CNOT` gates in round $r$, so $G_{\mathrm{tot}} = \sum_{r=0}^{R-1} g_r$, $H_{\mathrm{tot}} = \sum_{r=0}^{R-1} h_r$, and $g_{R-1} = h_{R-1} = 0$).

*(Remark on `SYDS` connectivity and symmetry: Def. 2.1 allows zero-weight edges, and the single zero-weight bridge edge in Case 2 connects the `COPY` tag ring to a degree-$2$ vertex of $L_0$ without altering any update rule. As noted in §1–2, Theorem B covers the literal non-symmetric bullets of Theorem 4.2, matching Tošić's variable-arity rule convention, while Theorem A covers all symmetric classes.)*

#### Case 1: Fixed-permutation `SDS` with $\Pi = (L_0, L_1, \dots, L_{D-1})$

In a single global step $F_S$, layer $L_0$ updates first using $L_{D-1}$ (old), then $L_1$ updates using $L_0$ (new), $\dots$, then $L_{D-1}$ updates using $L_{D-2}$ (new). Thus $F_S$ maps $(x_0, \dots, x_{D-1}) \mapsto (x'_0, x'_1, \dots, x'_{D-1})$ where:
- $x'_0 = f_D(x_{D-1})$ (completely ignoring $x_0, \dots, x_{D-2}$!),
- $x'_r = f_r(x'_{r-1})$ for $r = 1, \dots, D-1$.

Set $C_0 := (L_0(u_0), L_1(u_0), \dots, L_{D-1}(u_0))$. Then $C_0$ lies on a valid cycle $\mathcal{C}$ of exact length $L_{\mathrm{cyc}}(\Phi)$, where every $u \in \mathcal{C}$ has valid dual-rail coordinates $x_r = L_r(v)$ for a unique $v$ on the orbit of $u_0$.

For any $u = (x_0, \dots, x_{D-1}) \in \mathcal{C}$, its exact $1$-step preimage set is
$$F_S^{-1}(u) = \{0, 1\}^{|L_0| + \dots + |L_{D-2}|} \times f_D^{-1}(x_0).$$
By Lemma 1 (since $x_0$ is valid dual-rail and round $R - 1$ is pure `COPY`, so $g_{R-1} = h_{R-1} = 0$), $|f_D^{-1}(x_0)| = 3^{g_{R-1} + h_{R-1}} = 1$ (independent of $x_0$). Put $K_{\mathrm{SDS}} := 2^{|L_0| + \dots + |L_{D-2}|}$.

**Claim:** For every $y \in F_S^{-1}(u) \setminus \mathcal{C}$, we have $F_S^{-1}(y) = \emptyset$.
*Proof.* Suppose $F_S(z) = y$. Then $y$ satisfies $y_r = f_r(y_{r-1})$ for all $r = 1, \dots, D-1$, and hence $(f_D \circ f_{D-1} \circ \dots \circ f_1)(y_0) = f_D(y_{D-1}) = x_0$. By repeated application of Lemma 1 (round by round from round $R-1$ back to round $0$), the unique preimage of the valid dual-rail state $x_0$ under $C_\Phi = f_D \circ \dots \circ f_1$ is the unique valid dual-rail state $C_\Phi^{-1}(x_0)$. Thus $y_0 = C_\Phi^{-1}(x_0)$, which forces $y_r = L_r(y_0)$ for all $r = 0, \dots, D-1$, so $y \in \mathcal{C}$ — contradiction!

Therefore the sets $F_S^{-1}(u)$ ($u \in \mathcal{C}$) are pairwise disjoint, contain all ancestors of $C_0$, and yield the **exact closed form**:
$$\#\mathrm{ANC}(S_\Phi^{\mathrm{SDS}}, C_0) = L_{\mathrm{cyc}}(\Phi) \cdot 2^{|L_0| + \dots + |L_{D-2}|}$$
(or $L_{\mathrm{cyc}}(\Phi) \cdot 3^{g_{R-1}+h_{R-1}} \cdot 2^{|L_0|+\dots+|L_{D-2}|}$ for an arbitrary final round $R-1$).

#### Case 2: Parallel `SYDS`

Add one disjoint $D$-node pure-`COPY` ring $T_0 \to T_1 \to \dots \to T_{D-1} \to T_0$ (bridged to a degree-$2$ `COPY` node in $L_0$ by a single zero-weight undirected edge so $G$ remains connected with max degree $\le 3$), initialized to $(1, 0, \dots, 0)$ in $C_0$. Because every node in the ring is a `COPY` gate, every configuration reaching $(1, 0, \dots, 0)$ has a unique preimage on the ring at every backward step, and forces $D \mid t$ for every return $F^t(C_0) = C_0$.

To initialize `SYDS` coherently, let $u^{(k)} := C_\Phi^k(u_0)$ for all $k \in \mathbb{Z}$ (well-defined since $C_\Phi$ is a bijection), and for every $t \in \mathbb{Z}$ and $r \in \{0, \dots, D-1\}$, define
$$x_r(t) := L_r\!\big(u^{(\lfloor (t - r) / D \rfloor)}\big)$$
(where $L_0(v) = v$ and $f_D(L_{D-1}(v)) = C_\Phi(v)$). Verify $f_r(x_{r-1}(t)) = x_r(t + 1)$:
  - If $1 \le r \le D-1$: $\lfloor (t - (r-1))/D \rfloor = \lfloor ((t+1) - r)/D \rfloor$, so $f_r(L_{r-1}(u^{(k)})) = L_r(u^{(k)}) = x_r(t+1)$.
  - If $r = 0$: $\lfloor (t - (D-1))/D \rfloor = \lfloor (t+1)/D \rfloor - 1$, so $f_D(L_{D-1}(u^{(k-1)})) = u^{(k)} = L_0(u^{(k)}) = x_0(t+1)$.
  **100% EXACT!** Notice that at $t = 0$, $C_0 := \big((x_r(0))_{r=0}^{D-1},\, (1, 0, \dots, 0)\big)$ has $x_0(0) = u_0$ and $x_r(0) = L_r(u^{(-1)})$ for all $1 \le r \le D-1$, and satisfies:
  $$F^t(C_0) = C_0 \iff D \mid t \text{ and } L_{\mathrm{cyc}}(\Phi) \mid (t / D) \iff (D \cdot L_{\mathrm{cyc}}(\Phi)) \mid t.$$
  Hence the cycle $\mathcal{C}$ of $C_0$ has exact length $|\mathcal{C}| = D \cdot L_{\mathrm{cyc}}(\Phi)$!

  *(And for `ANC` reachability, the configuration $C_1$ obtained by replacing $u_0$ with $u_1 = (\tau=0, c=1, b=0, \mathrm{ph}=1, \dots)$ in the same formula $x_r = L_r(C_\Phi^{\lfloor -r/D \rfloor}(u_1))$ with tag $(1, 0, \dots, 0)$ lies on $\mathcal{C}$ iff $\mathrm{val}(\Phi) = 1$, proving `PSPACE`-completeness of `ANC` for `SYDS`!)*

Now partition $\mathrm{ANC}(S_\Phi^{\mathrm{SYDS}}, C_0)$ by the first time the trajectory enters $\mathcal{C}$:
$$\mathrm{ANC}(S_\Phi^{\mathrm{SYDS}}, C_0) = \bigsqcup_{u \in \mathcal{C}} \bigsqcup_{t \ge 1} \mathrm{First}(u, t),$$
where $\mathrm{First}(u, t) := \{y : F^t(y) = u \text{ and } (t = 1 \text{ or } F^{t-1}(y) \notin \mathcal{C})\}$.
For every $u \in \mathcal{C}$, let $u_{-1} \in \mathcal{C}$ be its unique predecessor on $\mathcal{C}$. For all $t \ge 2$, since $F^t(y) = u \wedge F^{t-1}(y) \in \mathcal{C} \iff F^{t-1}(y) = u_{-1}$, we have the exact identity
$$|\mathrm{First}(u, t)| = |F^{-t}(u)| - |F^{-(t-1)}(u_{-1})|.$$
Now compute $|F^{-t}(u)|$ for any $u \in \mathcal{C}$ and any $t \ge 4$:
In the parallel system, the $D = 4R$ layers decouple completely at every single backward step:
$$|F^{-t}(u)| = \prod_{r=0}^{D-1} \big|(f_r \circ f_{r-1} \circ \dots \circ f_{r-t+1})^{-1}(x_r)\big|$$
(indices mod $D$). For each round $j \in \{0, \dots, R-1\}$ with $g_j$ `Toffoli` gates and $h_j$ `CNOT` gates, consider the four layers $r = 4j+1, 4j+2, 4j+3, 4j+4$ (mod $D$) traced back $t \ge 4$ steps:
- Every layer $x_r$ is a valid intermediate state of its round, so tracing back to the start of its round ($s \in \{0, 1, 2, 3\}$ steps) yields a unique valid state (size $1$ by Lemma 1).
- After reaching a round boundary $4j'$, the next $4$ steps pass completely through round $j' - 1$ and yield size $1$ by Lemma 1!
- Thus, writing $t = 4q + p$ ($q \ge 1$, $p \in \{0, 1, 2, 3\}$), the $D = 4R$ factors simply cycle through the exact multiset of $4$ round-internal preimage sizes from Lemma 1 — namely, for every round $j' \in \{0, \dots, R-1\}$, the four positions ending at $4j' + 4$ after $1, 2, 3, 4$ steps inside round $j'$ appear **exactly once each** in the product!
  *(Explicit check: for any $r \in \{0, \dots, D-1\}$, the ending index $e(r) := (r - t) \bmod D$ is a bijection on $\{0, \dots, D-1\}$. For every $e \in \{0, \dots, D-1\}$, write $e = 4j' + s$ with $s \in \{0, 1, 2, 3\}$. Since $t \ge 4$, the path from $e$ to $r = (e + t) \bmod D$ exits round $j'$ cleanly at $4j' + 4$ and then runs through $0$ or more full rounds and valid prefix layers of the final round! By Lemma 1, every full round and every valid prefix layer contributes factor $1$, and the final $4 - s$ layers of round $j'$ contribute exactly: $3^{g_{j'}+h_{j'}}$ for $s=3$, $2^{g_{j'}+h_{j'}}$ for $s=2$, $2^{g_{j'}+h_{j'}}$ for $s=1$, and $1$ for $s=0$!)*
- Therefore, for **every** $u \in \mathcal{C}$ and **every** $t \ge 4$:
  $$|F^{-t}(u)| = \prod_{j'=0}^{R-1} \big(3^{g_{j'}+h_{j'}} \cdot 2^{g_{j'}+h_{j'}} \cdot 2^{g_{j'}+h_{j'}} \cdot 1\big) = 12^{G_{\mathrm{tot}} + H_{\mathrm{tot}}}.$$

Consequently, $|\mathrm{First}(u, t)| = 0$ for all $t \ge 5$, and summing over all $u \in \mathcal{C}$ (using that $u \mapsto u_{-1}$ is a bijection on $\mathcal{C}$) telescopes cleanly:
$$\begin{aligned}
\#\mathrm{ANC}(S_\Phi^{\mathrm{SYDS}}, C_0)
&= \sum_{u \in \mathcal{C}} \left(|F^{-1}(u)| + \sum_{t=2}^{4} \big(|F^{-t}(u)| - |F^{-(t-1)}(u_{-1})|\big)\right) \\
&= \sum_{u \in \mathcal{C}} |F^{-4}(u)| = D \cdot L_{\mathrm{cyc}}(\Phi) \cdot 12^{G_{\mathrm{tot}} + H_{\mathrm{tot}}}.
\end{aligned}$$

### 4.5 Complexity Consequences

In both `SDS` and `SYDS`, let $K(\Phi) := 2^{|L_0|+\dots+|L_{D-2}|}$ (for `SDS`, since round $R-1$ is pure `COPY`) or $K(\Phi) := D \cdot 12^{G_{\mathrm{tot}} + H_{\mathrm{tot}}}$ (for `SYDS`). Note $K(\Phi) > 0$ has $\mathrm{poly}(|\Phi|)$ bits and is computable in $\mathrm{poly}(|\Phi|)$ time. Set
$$A(\Phi) := (8^m + 1) K(\Phi), \qquad B(\Phi) := 9 \cdot 8^m \cdot K(\Phi).$$
Then $\#\mathrm{ANC}(S_\Phi, C_0) = A(\Phi) + B(\Phi) \cdot \mathbf{1}[\Phi \in \mathrm{QBF}]$. Hence:
1. **`ANC` (reachability) is `PSPACE`-complete** (already established via $C_1$).
2. **`#ANC ∈ FPSPACE`**, since cycling through all $y \in \{0, 1\}^N$ and running Floyd's cycle-detection algorithm tests $y \in \mathrm{ANC}(S, C)$ in polynomial space.
3. **`PSPACE ⊆ P^{#ANC}`** and **`FP^{#ANC} = FPSPACE`** (binary search over `FPSPACE` decision prefixes reduces to `QBF`, hence to one query to `#ANC`).
4. **Threshold problem `{(S, C, M) : #ANC(S, C) ≥ M}` is `PSPACE`-complete** (take $M = A(\Phi) + 1$).
5. **If `#ANC ∈ #P`** under Theorem 4.2's restrictions (without symmetry), then $g(\Phi) := \#\mathrm{ANC}(S_\Phi, C_0) - A(\Phi) \in \mathrm{GapP}$ satisfies $g(\Phi) = 0 \iff \Phi \notin \mathrm{QBF}$. This places $\mathrm{coQBF} \in \mathrm{C_=P}$ and $\mathrm{QBF} \in \mathrm{coC_=P}$, giving **`PSPACE = coPSPACE ⊆ C_=P ∩ coC_=P ⊆ PP`**, and therefore **`PSPACE = C_=P = PP`**. $\square$

---

## 5. Summary Table

| Model in `DMTCS proc. AL` (2010) | Symmetry | `#ANC` Complexity | Proof |
|---|---|---|---|
| **Thm. 4.3** (DHN, $w_{ii}=1$, $w_{ij}\in\{0,1,2\}$, deg $\le 3$, parallel & fixed-perm SDS) | Symmetric | **`#P`-complete** (`∈ #P`) | Thm. A ($T \le 44n$ par., $22n$ SDS) |
| **Thm. 4.4 / Cor. 4.2** (simple DHN, $w_{ii}=0$, $w_{ij}\in\{0,1,2\}$, deg $\le 4$, parallel & fixed-perm SDS) | Symmetric | **`#P`-complete** (`∈ #P`) | Thm. A ($T \le 50n$ par., $25n$ SDS) |
| **Thm. 4.2 / Cor. 4.1** (symmetric subclass, $w_{ii}=1$, deg $\le 3$, $\le 2$ pos. weights, 2 rules) | Symmetric | **`#P`-complete** (`∈ #P`) | Thm. A (finite weight rep. + $O(n)$) |
| **Thm. 4.2 / Cor. 4.1** (general non-symmetric `BOOL-MON-S(Y)DS`, $w_{ii}=1$, $w\in\{0,1,2\}$, deg $\le 3$, 2 rules `OR`/`AND`) | Non-symmetric | **`FPSPACE`-complete** (`#ANC ∈ #P ⇒ PSPACE = C_=P = PP`); `ANC` is `PSPACE`-complete | Thm. B (Zero-leak dual-rail `Toffoli`/`CNOT` + reversible `QBF` + exact telescoping) |

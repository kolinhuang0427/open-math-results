# Counterexample to the $4/3$ Series-Parallel Slowdown Conjecture (`arXiv:0904.4512v1`)

**Theorem (Refutation of `arXiv:0904.4512v1`, Conjecture `factorfourthree`, `L686–690`).**
*For every integer $m \ge 3$, there exists a weakly connected, transitively closed activity network $Z_m = (V_m, E_m)$ on $2m$ vertices and a strictly positive workload $t_m : V_m \to (0, \infty)$ such that*
$$T(Z_m, t_m) = m + 1 \qquad \text{and} \qquad \min_{\substack{H \supseteq Z_m \\ H \text{ is SP}}} T(H, t_m) = 2m.$$
*In particular:*
1. *At $m = 3$ ($6$ vertices, $5$ edges), $\min_{H \text{ SP}} T(H, t_3) / T(Z_3, t_3) = 6/4 = 3/2 > 4/3$, directly refuting Conjecture `factorfourthree` (and the 6-activity programmatic search claim at `bosp.tex` `L867–872`) on the minimum possible number of vertices (since $n \le 5$ satisfies $\le 4/3$ by Theorems `fournode` and `fivenode`).*
2. *As $m \to \infty$, the minimum achievable SP slowdown $\frac{2m}{m+1} \to 2$, showing that no constant strictly smaller than $2$ can bound the worst-case series-parallel slowdown even when the workload is known.*

---

## 1. Construction of the Zig-Zag Activity Network $Z_m$

For any integer $m \ge 1$, define $Z_m = (V_m, E_m)$ on $2m$ vertices arranged in the alternating path order
$$v_1, v_2, \dots, v_{2m} \quad \text{where } v_{2i-1} = a_i,\; v_{2i} = b_i \quad (1 \le i \le m),$$
with vertex partition $V_m = A_m \sqcup B_m$, $A_m = \{a_1, \dots, a_m\}$, $B_m = \{b_1, \dots, b_m\}$, edge set
$$E_m = \{(a_i, b_i) : 1 \le i \le m\} \;\cup\; \{(a_{i+1}, b_i) : 1 \le i \le m - 1\},$$
and positive integer workload $t_m : V_m \to (0, \infty)$ given by
$$t_m(a_i) = m + 1 - i, \qquad t_m(b_i) = i \qquad (1 \le i \le m).$$

**Immediate properties:**
- Every edge in $E_m$ goes from $A_m$ to $B_m$, so $Z_m$ is acyclic, bipartite, and already transitively closed ($E_m^+ = E_m$, depth $2$).
- For $m = 3$ ($6$ vertices): $t_3(a_1, a_2, a_3) = (3, 2, 1)$ and $t_3(b_1, b_2, b_3) = (1, 2, 3)$, with edges $a_1 \to b_1$, $a_2 \to b_1$, $a_2 \to b_2$, $a_3 \to b_2$, $a_3 \to b_3$.
- Its maximal chains are single vertices and single edges:
  - $t_m(a_i) + t_m(b_i) = (m + 1 - i) + i = m + 1$ for $1 \le i \le m$;
  - $t_m(a_{i+1}) + t_m(b_i) = (m - i) + i = m$ for $1 \le i \le m - 1$.
  Hence $T(Z_m, t_m) = m + 1$.
- The series composition $H_0 := A_m \cdot B_m$ (parallel antichain $A_m$ followed by parallel antichain $B_m$) is an SP extension of $Z_m$ with makespan
  $$T(H_0, t_m) = \max_{1 \le i \le m} t_m(a_i) + \max_{1 \le i \le m} t_m(b_i) = m + m = 2m.$$

---

## 2. Exact Lower Bound Proof for All $m \ge 1$

For any non-empty contiguous path-interval $I = \{v_L, v_{L+1}, \dots, v_R\} \subseteq V_m$ ($1 \le L \le R \le 2m$), write $A_I := I \cap A_m$, $B_I := I \cap B_m$, and define
$$M(I) := \max_{a \in A_I} t_m(a) + \max_{b \in B_I} t_m(b)$$
with the convention $\max \emptyset = 0$. Note that $Z_m|_I$ is a weakly connected poset (its underlying undirected graph is a single path of length $|I| - 1$).

**Lemma.** *For every non-empty contiguous interval $I = [L, R]$ and every SP extension $H$ of $Z_m|_I$,*
$$T(H, t_m) \ge M(I).$$

*Proof.* By strong induction on $|I| = R - L + 1$.
- **Base case $|I| = 1$:** $H$ consists of a single vertex $v_L$, so $T(H, t_m) = t_m(v_L) = M(I)$.
- **Inductive step ($|I| \ge 2$):** Since $|I| \ge 2$ and $I$ is contiguous in the alternating path $a_1 - b_1 - a_2 - b_2 - \dots - a_m - b_m$, both $A_I$ and $B_I$ are non-empty, and every vertex in $I$ has degree at least $1$ in $Z_m|_I$. Because $Z_m|_I$ is weakly connected, any SP extension $H$ of $Z_m|_I$ has a top-level series decomposition $H = H_1 \cdot H_2$ (`arXiv:0904.4512v1`, Lemma `connected`), partitioning $I$ into non-empty sets $X \sqcup Y = I$ with no edges of $Z_m|_I$ directed from $Y$ to $X$; equivalently, $X$ is a lower set and $Y$ is an upper set of $Z_m|_I$. Moreover, $H_1$ is an SP extension of $Z_m|_X$, $H_2$ is an SP extension of $Z_m|_Y$, and $T(H, t_m) = T(H_1, t_m) + T(H_2, t_m)$.

  Since $t_m(a_i) = m+1-i$ decreases with $i$ and $t_m(b_j) = j$ increases with $j$, $\max_{a \in A_I} t_m(a)$ is attained at the leftmost $a$-vertex $a_p \in A_I$ ($p = \min\{i : a_i \in I\}$), and $\max_{b \in B_I} t_m(b)$ is attained at the rightmost $b$-vertex $b_q \in B_I$ ($q = \max\{j : b_j \in I\}$). Thus $M(I) = t_m(a_p) + t_m(b_q)$. Consider the four cases for membership of $(a_p, b_q)$ in $(X, Y)$:

  1. **$a_p \in X$ and $b_q \in Y$:** Then $T(H_1, t_m) \ge t_m(a_p)$ and $T(H_2, t_m) \ge t_m(b_q)$, so $T(H, t_m) \ge t_m(a_p) + t_m(b_q) = M(I)$.
  2. **$a_p \in Y$ and $b_q \in X$:** Then $T(H_1, t_m) \ge t_m(b_q)$ and $T(H_2, t_m) \ge t_m(a_p)$, so $T(H, t_m) \ge M(I)$.
  3. **$a_p \in X$ and $b_q \in X$:** Since every $a_i \in I$ has an outgoing edge in $Z_m|_I$ (as $|I| \ge 2$) and $Y$ is a non-empty upper set, $Y \cap B_I$ must be non-empty. Let $r := \max \{ j : b_j \in Y \cap B_I \}$. Since $b_q \in X$, we have $r < q$.
     - If $r < p$ (which can happen only when $L$ starts at $b_{p-1}$, so $r = p - 1$), then no $b_j$ with $p \le j \le q$ lies in $Y$, and hence no $a_i$ with $p \le i \le q$ lies in $Y$ (since $a_i \to b_i \in X$ and $Y$ is an upper set). Thus the entire contiguous interval $I' := [a_p, b_q] \subsetneq I$ lies inside $X$. By the induction hypothesis, $T(H, t_m) > T(H_1, t_m) \ge M(I') = M(I)$.
     - If $p \le r < q$, then $a_{r+1}, b_q \in I$, and by maximality of $r$, every $b_j$ with $r+1 \le j \le q$ lies in $X$; since $Y$ is an upper set and every $a_i$ in $I_R := [a_{r+1}, b_q]$ has an edge to some $b_j \in I_R$, no $a_i \in I_R$ can lie in $Y$. Hence $I_R \subsetneq I$ lies completely in $X$. Because $H_1$ restricted to $I_R$ is an SP extension of $Z_m|_{I_R}$ (every subposet of an SP poset is SP by N-freeness), the induction hypothesis gives
       $$T(H_1, t_m) \ge T(H_1|_{I_R}, t_m) \ge M(I_R) = t_m(a_{r+1}) + t_m(b_q) = (m - r) + t_m(b_q),$$
       while $b_r \in Y$ yields $T(H_2, t_m) \ge t_m(b_r) = r$. Therefore, since $t_m(a_p) = m + 1 - p \le m$,
       $$T(H, t_m) \ge (m - r) + t_m(b_q) + r = m + t_m(b_q) \ge t_m(a_p) + t_m(b_q) = M(I).$$
  4. **$a_p \in Y$ and $b_q \in Y$:** Symmetrically, since every $b_j \in I$ has an incoming edge in $Z_m|_I$ and $X$ is a non-empty lower set, $X \cap A_I \neq \emptyset$. Let $s := \min \{ i : a_i \in X \cap A_I \}$; since $a_p \in Y$, we have $s > p$.
     - If $s > q$ (only possible when $R$ ends at $a_{q+1}$, so $s = q + 1$), then no $a_i$ with $p \le i \le q$ lies in $X$, and hence no $b_j$ with $p \le j \le q$ lies in $X$ (since $a_j \to b_j$ and $X$ is a lower set). Thus $I' := [a_p, b_q] \subsetneq I$ lies inside $Y$, giving $T(H, t_m) > T(H_2, t_m) \ge M(I') = M(I)$.
     - If $p < s \le q$, then by minimality of $s$ and the lower-set property of $X$, the contiguous interval $I_L := [a_p, b_{s-1}] \subsetneq I$ lies completely inside $Y$. Since $H_2|_{I_L}$ is an SP extension of $Z_m|_{I_L}$, the induction hypothesis yields
       $$T(H_2, t_m) \ge M(I_L) = t_m(a_p) + t_m(b_{s-1}) = t_m(a_p) + (s - 1),$$
       while $a_s \in X$ gives $T(H_1, t_m) \ge t_m(a_s) = m + 1 - s$. Because $t_m(b_q) = q \le m$,
       $$T(H, t_m) \ge (m + 1 - s) + t_m(a_p) + (s - 1) = m + t_m(a_p) \ge t_m(a_p) + t_m(b_q) = M(I). \quad \square$$

Applying the Lemma to the full interval $I = [v_1, v_{2m}] = V_m$ gives $T(H, t_m) \ge M(V_m) = t_m(a_1) + t_m(b_m) = 2m$ for every SP extension $H$ of $Z_m$. Combining this with $H_0 = A_m \cdot B_m$ proves $\min_{H \supseteq Z_m \text{ SP}} T(H, t_m) = 2m$ and completes the proof.

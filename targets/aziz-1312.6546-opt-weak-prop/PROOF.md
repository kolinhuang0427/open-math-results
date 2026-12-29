# Proof: `Optimal Weak Proportionality` Is `NP`-Hard for Unbounded $n$

**Theorem.** *For discrete assignment of indivisible objects under ordinal preferences with indifferences (`arXiv:1312.6546v4`, `fair.tex` L1798–1801, L1848), even when every agent has at most $3$ indifference classes ($k_i \in \{2, 3\}$) and every non-trivial prefix has size at most $5$:*
1. *Deciding whether a discrete **$1/2$-weak proportional** assignment exists is **`NP`-complete**.*
2. *If the input `3-SAT` instance is satisfiable then $\beta^* \le 5/3$ (and a $1/2$-weak proportional assignment exists), whereas if it is unsatisfiable then $\beta^* \ge 2$ (and no $1/2$-weak proportional assignment exists). Consequently, computing $\beta^*$, computing any discrete optimal weak proportional assignment, or approximating $\beta^*$ within any factor strictly smaller than $6/5$ is **`NP`-hard**.*

*(Non-claim: we do **not** claim hardness for the fixed $\beta = n$ problem `weak SD proportionality` at `fair.tex` L2013, nor for strict preferences.)*

---

## 1. Exact Criterion for $1/\beta$-Weak Proportionality

Let $(N_{\mathrm{ag}}, O, \succsim)$ be an assignment instance with $|N_{\mathrm{ag}}| = n$ and $|O| = m$, where each agent $i \in N_{\mathrm{ag}}$ partitions $O$ into ordered indifference classes $E_i^1 \succ_i E_i^2 \succ_i \cdots \succ_i E_i^{k_i}$. Write $P_i^\ell := \bigcup_{j=1}^\ell E_i^j$ for $1 \le \ell \le k_i$.

For any $\beta \ge 1$ and any complete discrete assignment $p : N_{\mathrm{ag}} \to 2^O$ (partitioning $O$ among $N_{\mathrm{ag}}$), the uniform fractional allocation $(1/\beta, \dots, 1/\beta)$ strictly stochastically dominates $p(i)$ iff:
- $|p(i) \cap P_i^\ell| \le |P_i^\ell|/\beta$ for all $\ell \in \{1, \dots, k_i\}$, AND
- $|p(i) \cap P_i^\ell| < |P_i^\ell|/\beta$ for at least one $\ell \in \{1, \dots, k_i\}$.

Negating this, $(1/\beta, \dots, 1/\beta) \nsucc_i^{SD} p(i)$ holds iff either:
- **(EQ)** $|p(i) \cap P_i^\ell| = |P_i^\ell|/\beta$ for all $\ell \in \{1, \dots, k_i\}$ (equivalently, $|p(i) \cap E_i^j| = |E_i^j|/\beta$ for all $j$), or
- **(GT)** there exists $\ell \in \{1, \dots, k_i\}$ such that $|p(i) \cap P_i^\ell| > |P_i^\ell|/\beta$.

(Note that if $\beta = 2$ and $|E_i^1|$ is odd, then (EQ) is impossible for agent $i$, so agent $i$ must satisfy (GT) for some $\ell \in \{1, \dots, k_i\}$, i.e., $|p(i) \cap P_i^\ell| \ge \lfloor |P_i^\ell|/2 \rfloor + 1$.)

**Membership in `NP`:** Given a candidate discrete assignment $p : N_{\mathrm{ag}} \to 2^O$, verifying that $p$ partitions $O$ and that every agent satisfies (EQ) or (GT) for $\beta = 2$ takes $O(nm)$ time.

---

## 2. Polynomial-Time Reduction from `3-SAT`

Let $\Phi = C_1 \wedge \cdots \wedge C_M$ be an instance of `3-SAT` with $N \ge 1$ variables $x_1, \dots, x_N$ and $M \ge 1$ clauses, where each clause $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ consists of $3$ literal occurrences. (Repeated variables or tautological clauses are handled without modification.)

For each $i \in \{1, \dots, N\}$, let $p_i$ be the number of positive occurrences of $x_i$ in $\Phi$ and $q_i$ the number of negative occurrences of $\neg x_i$ in $\Phi$. Set
$$d_i := \max(p_i, q_i, 1), \qquad D := \sum_{i=1}^N d_i \ge 1.$$

### Objects $O$ ($m = 4D + 2M$)
- For each variable $i \in \{1, \dots, N\}$ and each index $s \in \{1, \dots, d_i\}$: four distinct objects
  $$a_{i,s}, \quad b_{i,s}, \quad t_{i,s}, \quad f_{i,s}.$$
  (Here and below, the second index of $b_{i,s}$ is read modulo $d_i$, so $b_{i,0} := b_{i,d_i}$.)
- For each clause $j \in \{1, \dots, M\}$: two distinct private dummy objects $z_{j,1}, z_{j,2}$.

Assign the $p_i$ positive occurrences of $x_i$ bijectively to $\{t_{i,1}, \dots, t_{i,p_i}\}$ and the $q_i$ negative occurrences of $\neg x_i$ bijectively to $\{f_{i,1}, \dots, f_{i,q_i}\}$. For each clause $C_j$ and $r \in \{1, 2, 3\}$, let $\hat{\ell}_{j,r}$ denote the distinct literal object assigned to occurrence $\ell_{j,r}$. Thus the $3M$ objects $\{\hat{\ell}_{j,r} : 1 \le j \le M,\, 1 \le r \le 3\}$ are pairwise distinct.

### Agents $N_{\mathrm{ag}}$ ($n = 2D + M$)
- For each variable $i \in \{1, \dots, N\}$ and each $s \in \{1, \dots, d_i\}$, create two agents $u_{i,s}$ and $v_{i,s}$ (each with $k = 3$ indifference classes):
  - $u_{i,s}$: $E^1 = \{a_{i,s}\}$ (size $1$), $E^2 = \{t_{i,s}, b_{i,s}\}$ (size $2$, $|P^2| = 3$), $E^3 = O \setminus \{a_{i,s}, t_{i,s}, b_{i,s}\}$.
  - $v_{i,s}$: $E^1 = \{a_{i,s}\}$ (size $1$), $E^2 = \{f_{i,s}, b_{i,s-1}\}$ (size $2$, $|P^2| = 3$), $E^3 = O \setminus \{a_{i,s}, f_{i,s}, b_{i,s-1}\}$.
- For each clause $j \in \{1, \dots, M\}$, create one agent $c_j$ (with $k = 2$ indifference classes):
  - $c_j$: $E^1 = \{z_{j,1}, z_{j,2}, \hat{\ell}_{j,1}, \hat{\ell}_{j,2}, \hat{\ell}_{j,3}\}$ (size $5$), $E^2 = O \setminus E^1$.

Clearly $n = 2D + M = O(|\Phi|)$, $m = 4D + 2M = O(|\Phi|)$, and the entire instance is constructed in polynomial time. Note that $m = 2n$.

---

## 3. Correctness and Exact Gap

### ($\Rightarrow$) $\Phi$ satisfiable $\implies$ $1/2$-weak proportional and $\beta^* \le 5/3$

Let $\alpha : \{x_1, \dots, x_N\} \to \{\mathrm{T}, \mathrm{F}\}$ be a satisfying assignment of $\Phi$. Define a discrete assignment $p$ as follows:
1. For each variable $i \in \{1, \dots, N\}$ and each $s \in \{1, \dots, d_i\}$:
   - If $\alpha(x_i) = \mathrm{T}$, set $p(u_{i,s}) := \{a_{i,s}\}$ and $p(v_{i,s}) := \{f_{i,s}, b_{i,s-1}\}$. (All $t_{i,s}$ remain unassigned.)
   - If $\alpha(x_i) = \mathrm{F}$, set $p(u_{i,s}) := \{t_{i,s}, b_{i,s}\}$ and $p(v_{i,s}) := \{a_{i,s}\}$. (All $f_{i,s}$ remain unassigned.)
2. For each clause $j \in \{1, \dots, M\}$, pick one literal $\ell_{j, r_j}$ satisfied by $\alpha$. Its object $\hat{\ell}_{j, r_j}$ is unassigned (and distinct across all $j$). Set $p(c_j) := \{z_{j,1}, z_{j,2}, \hat{\ell}_{j, r_j}\}$.
3. Assign all remaining unassigned literal objects (if any) to $c_1$.

Every $a_{i,s}$ goes to exactly one of $\{u_{i,s}, v_{i,s}\}$; as $s$ runs over $\{1, \dots, d_i\}$, $b_{i,s-1}$ and $b_{i,s}$ each visit every $b_{i,1}, \dots, b_{i,d_i}$ exactly once (including when $d_i = 1$, where $b_{i,0} = b_{i,1}$); each $z_{j,1}, z_{j,2}$ goes to $c_j$; each chosen $\hat{\ell}_{j, r_j}$ was unused in step 1 and is unique to $j$; and leftovers go to $c_1$. Thus $p$ is a valid complete partition of $O$.

Now check (GT) for every $\beta > 5/3$ (and in particular for $\beta = 2$):
- Each $u_{i,s}$ or $v_{i,s}$ assigned $\{a_{i,s}\}$ has $|p \cap E^1| = 1 > 1/\beta$ (since $\beta > 1$).
- Each $u_{i,s}$ or $v_{i,s}$ assigned a pair in $E^2$ has $|p \cap (E^1 \cup E^2)| = 2 > 3/\beta$ (since $\beta > 3/2$).
- Each $c_j$ has $|p(c_j) \cap E_{c_j}^1| \ge 3 > 5/\beta$ (since $\beta > 5/3$).

Hence $p$ is $1/\beta$-weak proportional for every $\beta > 5/3$ (in particular $1/2$-weak proportional), so $\beta^* \le 5/3$.

### ($\Leftarrow$) $\exists$ $1/2$-weak proportional assignment $\implies$ $\Phi$ satisfiable (else $\beta^* \ge 2$)

Suppose $p$ is a complete discrete assignment that is $1/2$-weak proportional. Every agent has odd $|E_i^1| \in \{1, 5\}$, so (EQ) is impossible for every agent at $\beta = 2$. Hence every agent $i$ must satisfy (GT) for some prefix $\ell \in \{1, \dots, k_i\}$:
- For $u_{i,s}$: (1) $a_{i,s} \in p(u_{i,s})$, or (2) $|p(u_{i,s}) \cap \{a_{i,s}, t_{i,s}, b_{i,s}\}| \ge 2$, or (3) $|p(u_{i,s})| \ge m/2 + 1 = 2D + M + 1$.
- For $v_{i,s}$: (1) $a_{i,s} \in p(v_{i,s})$, or (2) $|p(v_{i,s}) \cap \{a_{i,s}, f_{i,s}, b_{i,s-1}\}| \ge 2$, or (3) $|p(v_{i,s})| \ge m/2 + 1 = 2D + M + 1$.
- For $c_j$: (1) $|p(c_j) \cap E_{c_j}^1| \ge 3$, or (2) $|p(c_j)| \ge m/2 + 1 = 2D + M + 1$.

**Claim 1 (No agent uses the full prefix $O$).** Let $S \subseteq N_{\mathrm{ag}}$ be the set of agents satisfying their final prefix ($|p(w)| \ge 2D + M + 1$).
- If $|S| \ge 2$, then $\sum_{w \in S} |p(w)| \ge 2(2D + M + 1) = m + 2 > m$, impossible.
- If $|S| = 1$, say $S = \{w\}$: every clause agent $c_j \neq w$ requires $|p(c_j)| \ge 3$, and every pair $\{u_{i,s}, v_{i,s}\}$ disjoint from $S$ requires $|p(u_{i,s})| + |p(v_{i,s})| \ge 3$ (since they cannot both receive the single object $a_{i,s}$, at least one must satisfy condition (2) and receive $\ge 2$ objects, while the other receives $\ge 1$).
  - If $w = c_j$: $\sum_{x \in N_{\mathrm{ag}}} |p(x)| \ge (2D + M + 1) + 3D + 3(M - 1) = 5D + 4M - 2 = m + (D + 2M - 2) > m$, since $D \ge 1, M \ge 1 \implies D + 2M \ge 3 > 2$.
  - If $w \in \{u_{i,s}, v_{i,s}\}$: its partner still needs $\ge 1$ object, so $\sum_{x \in N_{\mathrm{ag}}} |p(x)| \ge (2D + M + 1) + 1 + 3(D - 1) + 3M = 5D + 4M - 1 = m + (D + 2M - 1) > m$.
Thus $S = \emptyset$.

**Claim 2 (Consistent variable assignment).** Fix $i \in \{1, \dots, N\}$. Since $S = \emptyset$, every $u_{i,s}$ satisfies (1) or (2), and every $v_{i,s}$ satisfies (1) or (2).
- **Case A:** There exists $s \in \{1, \dots, d_i\}$ with $a_{i,s} \in p(u_{i,s})$. Then $a_{i,s} \notin p(v_{i,s})$, so $v_{i,s}$ must satisfy (2) without $a_{i,s}$, forcing $\{f_{i,s}, b_{i,s-1}\} \subseteq p(v_{i,s})$. Consequently $b_{i,s-1} \notin p(u_{i,s-1})$, so $u_{i,s-1}$ cannot obtain $\{t_{i,s-1}, b_{i,s-1}\}$; whether $u_{i,s-1}$ satisfies (1) or (2), we must have $a_{i,s-1} \in p(u_{i,s-1})$. Repeating this step around the cycle (modulo $d_i$) gives $f_{i,s} \in p(v_{i,s})$ for **all** $s \in \{1, \dots, d_i\}$ (including when $d_i = 1$). Set $\alpha(x_i) := \mathrm{T}$; no clause agent receives any $f_{i,s}$.
- **Case B:** $a_{i,s} \notin p(u_{i,s})$ for all $s \in \{1, \dots, d_i\}$. (In fact, $a_{i,s} \notin p(u_{i,s})$ for even one $s$ propagates around the cycle: $u_{i,s}$ must satisfy (2) without $a_{i,s}$, forcing $\{t_{i,s}, b_{i,s}\} \subseteq p(u_{i,s})$; then $b_{i,s} \notin p(v_{i,s+1})$ forces $a_{i,s+1} \in p(v_{i,s+1})$, hence $a_{i,s+1} \notin p(u_{i,s+1})$.) Thus $t_{i,s} \in p(u_{i,s})$ for **all** $s \in \{1, \dots, d_i\}$. Set $\alpha(x_i) := \mathrm{F}$; no clause agent receives any $t_{i,s}$.

**Claim 3 (All clauses satisfied).** Since $S = \emptyset$, every clause agent $c_j$ satisfies $|p(c_j) \cap E_{c_j}^1| \ge 3$. Because $E_{c_j}^1 = \{z_{j,1}, z_{j,2}, \hat{\ell}_{j,1}, \hat{\ell}_{j,2}, \hat{\ell}_{j,3}\}$ contains only two dummy objects $z_{j,1}, z_{j,2}$, $p(c_j)$ must contain some literal object $\hat{\ell}_{j, r_j}$. By Claim 2, if $\hat{\ell}_{j, r_j} = t_{i,s}$ then $\alpha(x_i) = \mathrm{T}$, and if $\hat{\ell}_{j, r_j} = f_{i,s}$ then $\alpha(x_i) = \mathrm{F}$. Thus $\alpha$ satisfies $C_j$ for every $j \in \{1, \dots, M\}$, so $\Phi$ is satisfiable.

**Implication for $\beta^*$ and optimal weak proportionality:** If $\Phi$ is unsatisfiable, then no discrete assignment $p$ is $1/2$-weak proportional. For any $p$, some agent $i$ fails both (EQ) and (GT) at $\beta = 2$, so $|p(i) \cap P_i^\ell| \le |P_i^\ell|/2$ for all $\ell \in \{1, \dots, k_i\}$. For every $\beta < 2$, since $|P_i^\ell| > 0$, we have $|p(i) \cap P_i^\ell| \le |P_i^\ell|/2 < |P_i^\ell|/\beta$ for all $\ell$, so $(1/\beta, \dots, 1/\beta) \succ_i^{SD} p(i)$ and $p$ is not $1/\beta$-weak proportional. Hence $\beta^* = \inf\{\beta : \exists\, 1/\beta\text{-weak proportional } p\} \ge 2$. Together with $\beta^* \le 5/3$ for satisfiable $\Phi$, deciding $1/2$-weak proportionality is `NP`-complete, and computing $\beta^*$ (within any factor $< 6/5$) or finding an optimal weak proportional assignment is `NP`-hard: for any $\beta < 2$, $1/\beta$-weak proportionality implies $1/2$-weak proportionality (since $|P_i^\ell|/\beta > |P_i^\ell|/2$ for all $|P_i^\ell| > 0$), so given any assignment $p^*$ attaining $1/(\beta^* + \varepsilon)$-weak proportionality for $\varepsilon < 1/3$ (or $1/\beta^*$ itself if attained), testing $1/2$-weak proportionality of $p^*$ in $O(nm)$ time decides $\Phi$. $\square$

---

## Verification Summary (`verify.py`)

Exact zero-float pure-integer stdlib Python verifier (`.venv/bin/python -B -W error -u targets/aziz-1312.6546-opt-weak-prop/verify.py`):
- **Suite 1 (Cycle Gadget & `d_i = 1, 2, 3` Exhaustive Check):** Exhaustively enumerates assignments on the variable gadget for $d_i \in \{1, 2, 3\}$, verifying exact equivalence with consistent `T`/`F` polarity blocking (zero leakage of mixed $t, f$ objects).
- **Suite 2 (End-to-End `3-SAT` Reduction vs Exact Assignment Solver):** Tests YES and NO `3-SAT` instances (incl. `d_i = 1` single-clause YES/NO, repeated literals in a clause, `p_i = 0`/`q_i = 0`, 2-variable UNSAT `(x1 v x1 v x2) ^ (~x1 v ~x1 v x2) ^ (x1 v x1 v ~x2) ^ (~x1 v ~x1 v ~x2)`), checking:
  - Exact size formulas $n = 2D + M$, $m = 4D + 2M = 2n$, $k_i \in \{2, 3\}$, $|E_i^1| \in \{1, 5\}$ (all odd).
  - Direct exact rational check of $1/\beta$-weak proportionality (EQ or GT) on the constructed YES assignment for $\beta = 5/3 + 1/1000$ and $\beta = 2$ (and failure at $\beta = 5/3$ when tight!).
  - Exact backtracking/pruned exhaustive search over **all** complete discrete assignments (verifying NO-instances have zero $1/2$-weak proportional assignments, AND checking Claim 1's counting inequality $5D + 4M - 2 > m$).
  - Checks tightness of the gap ($\beta = 5/3$ fails, $\beta = 1667/1000$ and $\beta = 2$ pass on `[(1,2,3), (-2,-2,-2), (-3,-3,-3)]`).
  - Also exhaustively checks all $n^m = 3^6 = 729$ complete assignments on a $D = 1, M = 1$ toy core ($u_1, v_1$ plus $c_0$ with $|E_{c_0}^1| = 3$), verifying `yes=6` and `no_O_rejected=219` (no assignment with $|p(w)| \ge 4$ passes).
- **Suite 3 (AST Audit):** Confirms `AST_BAD: []`.

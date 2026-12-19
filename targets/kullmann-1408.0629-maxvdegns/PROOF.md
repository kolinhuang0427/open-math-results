# Exact Value $\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) = 4$ for All $k \ge 2$ (`Question que:maxvdegns`)

**Theorem 1.** For every integer $k \ge 2$,
$$\mathrm{maxvdeg}(\mathcal{MU}'_{\delta = k}) = 4.$$
Consequently, the function $k \mapsto \mathrm{maxvdeg}(\mathcal{MU}'_{\delta = k})$ (defined on $\{k \in \mathbb{N} : k \ge 2\}$, since $\mathcal{MU}'_{\delta=1} = \{\{\bot\}\}$ contains no clause-set with $n > 0$) is **constant** and hence **not** strictly increasing, answering `Question que:maxvdegns` of Kullmann and Zhao (`arXiv:1408.0629v5`, L2083–2085) in the negative.

The proof is completely elementary and self-contained.

---

## Proof of Theorem 1

### Lower bound ($\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) \ge 4$)

Let $F \in \mathcal{MU}'_{\delta=k}$ with $n(F) > 0$. By nonsingularity, every literal $x \in \mathrm{lit}(F)$ satisfies $\mathrm{ld}_F(x) \ge 2$. Pick any variable $v \in \mathrm{var}(F)$; then $\mathrm{vd}_F(v) = \mathrm{ld}_F(v) + \mathrm{ld}_F(-v) \ge 2 + 2 = 4$, so $\mathrm{maxvdeg}(F) \ge 4$. Taking the minimum over $F \in \mathcal{MU}'_{\delta=k}$ yields $\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) \ge 4$.

*(Note also that $\mathcal{MU}'_{\delta=k}$ is non-empty for every $k \ge 2$, witnessed by $F_k$ below.)*

### Upper bound ($\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) \le 4$)

Fix any integer $k \ge 2$ and set $r := k - 1 \ge 1$. On the $2r$ variables $V_k := \{1, 2, \dots, 2r\}$, define the clause-set
$$F_k := \{N_k\} \;\cup\; \bigcup_{i=1}^{r} \{P_i, Q_i, R_i\},$$
where
$$N_k := \{-1, -2, \dots, -2r\},$$
and for each $i \in \{1, \dots, r\}$:
$$P_i := \{2i-1,\; 2i\}, \qquad Q_i := \{-(2i-1),\; 2i\}, \qquad R_i := \{-2i,\; 2i-1\}.$$

*(For $k = 2$, $r = 1$, we obtain $F_2 = \{\{-1, -2\}, \{1, 2\}, \{-1, 2\}, \{-2, 1\}\} = A_2$.)*

We verify every required property directly:

1. **Valid clause-set, sizes, and deficiency:**
   Each clause is non-empty and clash-free (all $2r$ variables in $N_k$ are distinct; $2i-1 \ne 2i$ in $P_i, Q_i, R_i$). All $1 + 3r$ clauses are pairwise distinct:
   - $N_k$ contains only negative literals, whereas each $P_i, Q_i, R_i$ contains at least one positive literal;
   - for $i \ne j$, $\{P_i, Q_i, R_i\}$ and $\{P_j, Q_j, R_j\}$ are on disjoint variable pairs;
   - within each block $i$, $P_i, Q_i, R_i$ have distinct sets of positive literals ($\{2i-1, 2i\}$, $\{2i\}$, $\{2i-1\}$).

   Hence $n(F_k) = |V_k| = 2r = 2k - 2 > 0$, $c(F_k) = |F_k| = 1 + 3r = 3k - 2$, and
   $$\delta(F_k) = c(F_k) - n(F_k) = (1 + 3r) - 2r = 1 + r = k.$$

2. **Nonsingularity and $\mathrm{maxvdeg}(F_k) = 4$:**
   Fix any $i \in \{1, \dots, r\}$:
   - variable $2i-1$ occurs positively in $P_i, R_i$ and negatively in $N_k, Q_i$, so $\mathrm{ld}_{F_k}(2i-1) = \mathrm{ld}_{F_k}(-(2i-1)) = 2$ and $\mathrm{vd}_{F_k}(2i-1) = 4$;
   - variable $2i$ occurs positively in $P_i, Q_i$ and negatively in $N_k, R_i$, so $\mathrm{ld}_{F_k}(2i) = \mathrm{ld}_{F_k}(-2i) = 2$ and $\mathrm{vd}_{F_k}(2i) = 4$.

   Thus every literal occurs exactly twice (so $F_k$ is nonsingular), and $\mathrm{maxvdeg}(F_k) = 4$.

3. **Unsatisfiability:**
   Suppose $\tau : V_k \to \{0, 1\}$ satisfies $F_k$. For each $i \in \{1, \dots, r\}$, the three clauses $P_i, Q_i, R_i$ exclude $(\tau(2i-1), \tau(2i)) \in \{(0, 0), (1, 0), (0, 1)\}$ respectively, forcing $\tau(2i-1) = \tau(2i) = 1$. Hence $\tau(v) = 1$ for all $v \in V_k$, which falsifies $N_k = \{-1, \dots, -2r\}$, a contradiction.

4. **Minimal unsatisfiability ($F_k \in \mathcal{MU}$):**
   We exhibit an explicit satisfying assignment $\tau : V_k \to \{0, 1\}$ for $F_k \setminus \{C\}$ for every $C \in F_k$:
   - *$C = N_k$:* Set $\tau(v) = 1$ for all $v \in V_k$. Every $P_i, Q_i, R_i$ contains a positive literal and is therefore satisfied.
   - *$C = P_i$ ($1 \le i \le r$):* Set $\tau(2i-1) = \tau(2i) = 0$ and $\tau(v) = 1$ for all $v \in V_k \setminus \{2i-1, 2i\}$. Then $N_k$ is satisfied by $-(2i-1)$ (and $-2i$); $Q_i = \{-(2i-1), 2i\}$ is satisfied by $-(2i-1)$; $R_i = \{-2i, 2i-1\}$ is satisfied by $-2i$; and for every $j \ne i$, $P_j, Q_j, R_j$ are satisfied since $\tau(2j-1) = \tau(2j) = 1$.
   - *$C = Q_i$ ($1 \le i \le r$):* Set $\tau(2i-1) = 1$, $\tau(2i) = 0$, and $\tau(v) = 1$ for all $v \in V_k \setminus \{2i-1, 2i\}$. Then $N_k$ is satisfied by $-2i$; $P_i$ is satisfied by $2i-1$; $R_i$ is satisfied by $-2i$ (and $2i-1$); and for every $j \ne i$, $P_j, Q_j, R_j$ are satisfied since $\tau(2j-1) = \tau(2j) = 1$.
   - *$C = R_i$ ($1 \le i \le r$):* Set $\tau(2i-1) = 0$, $\tau(2i) = 1$, and $\tau(v) = 1$ for all $v \in V_k \setminus \{2i-1, 2i\}$. Then $N_k$ is satisfied by $-(2i-1)$; $P_i$ is satisfied by $2i$; $Q_i$ is satisfied by $-(2i-1)$ (and $2i$); and for every $j \ne i$, $P_j, Q_j, R_j$ are satisfied since $\tau(2j-1) = \tau(2j) = 1$.

Therefore $F_k \in \mathcal{MU}'_{\delta=k}$ with $\mathrm{maxvdeg}(F_k) = 4$, giving $\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) \le 4$. Combining both bounds proves $\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) = 4$ for every $k \ge 2$. $\square$

---

## Remarks

1. **Relationship to `lem:charakmarsat` / saturation / hittingness:** For $k = 2$, $F_2 = A_2$ is both saturated and hitting. For $k \ge 3$, $F_k$ is neither hitting ($P_1$ and $P_2$ do not clash) nor saturated (adding $-3$ to $P_1 = \{1, 2\}$ preserves unsatisfiability, since $Q_1, R_1, P_1 \cup \{-3\}$ still force $1 = 2 = 1$ whenever $3 = 1$, while block $2$ already forces $3 = 1$). Whether $k \mapsto \mathrm{maxvdeg}(\mathcal{SMU}'_{\delta=k})$ or $k \mapsto \mathrm{maxvdeg}(\mathcal{UHIT}'_{\delta=k})$ is strictly increasing is a separate question not claimed here.
2. **Additional structure:** $F_k$ is also variable-minimally unsatisfiable ($\mathcal{VMU}$) — removing all clauses containing any single variable $v \in \{2i-1, 2i\}$ leaves $F_k \setminus \{N_k, P_i, Q_i, R_i\}$, which is satisfied by setting all remaining variables to $1$.
3. **Parallel to $\mathcal{MU}$:** `arXiv:1408.0629v5` (L2080–2082) established $\mathrm{maxvdeg}(\mathcal{MU}_{\delta=1}) = 2$ and $\mathrm{maxvdeg}(\mathcal{MU}_{\delta=k}) = 3$ for all $k \ge 2$ using singular variables; Theorem 1 shows the exact same collapse occurs **without** singular variables, with $\mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k}) = 4$ for all $k \ge 2$!
4. **Verification:** `verify.py` (zero floats, zero `ast.Div`) checks $F_k$ for all $k = 2, \dots, 20$ (exact sizes, distinctness, clash-freeness, $\mathrm{ld} = 2$, $\mathrm{vd} = 4$, $\delta = k$, explicit deletion witness assignments for all $3k - 2$ clauses, $\mathcal{VMU}$ witnesses, and exact Glucose4 SAT unsatisfiability for $k = 2, \dots, 12$ plus full deletion SAT check for $k = 2, \dots, 10$).

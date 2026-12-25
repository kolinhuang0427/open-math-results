# IRS Audit Scheduling (IRS Tax Scheduling) is Strongly NP-Complete

## Theorem 1

The **IRS Audit Scheduling** problem (M. Chrobak, *Dagstuhl Seminar Proceedings* 10071, 2010, pp. 5–6; equivalently, the **IRS Tax Scheduling** problem in S. Im and M. Sviridenko, `arXiv:1309.3675v1`, Section 1.2, p. 4) is **strongly NP-complete**.

More precisely, the following decision problem is strongly NP-complete, even when every page is requested **exactly twice** (equivalently, all taxpayers are partitioned into disjoint married couples) and the time horizon satisfies $T = \frac{3}{2} N = \frac{3}{4} n_{\mathrm{taxpayers}}$:

> **Instance:** Positive integers $N$ (number of pages) and $T$ (time horizon), and for each page $p \in \{1, \dots, N\}$, two integer windows $I_p = [l_p, u_p] \subseteq \{1, \dots, T\}$ and $J_p = [l'_p, u'_p] \subseteq \{1, \dots, T\}$ (in the taxpayer formulation: two married taxpayers with half-open availability intervals $[l_p - 1, u_p)$ and $[l'_p - 1, u'_p)$ and unit slots $[a, a+1)$ for $a \in \{0, \dots, T-1\}$).
>
> **Question:** Does there exist a partial schedule $\sigma : \{1, \dots, T\} \rightharpoonup \{1, \dots, N\}$ (i.e., $\sigma : \{1, \dots, T\} \to \{1, \dots, N\} \cup \{\bot\}$, assigning at most one page per time slot) such that for every page $p \in \{1, \dots, N\}$, there exist $t_1 \in I_p$ and $t_2 \in J_p$ with $\sigma(t_1) = \sigma(t_2) = p$? (We allow $t_1 = t_2 \in I_p \cap J_p$, corresponding to scheduling a married couple in the same slot.)

Consequently, unless $\mathsf{P} = \mathsf{NP}$, there is no polynomial-time algorithm to determine whether all taxpayers can be scheduled.

---

## Proof

### 1. Membership in $\mathsf{NP}$

A certificate specifies, for each request $\rho$, a single integer transmission time $t_\rho \in [r_\rho + 1, d_\rho]$ (at most $2N$ integers, each satisfying $|t_\rho| \le \max_\rho \max(|r_\rho| + 1, |d_\rho|)$, hence of polynomial bit-length even if release times and deadlines are encoded in binary). A verifier checks in polynomial time that $t_\rho \in [r_\rho + 1, d_\rho]$ for every request $\rho$, and that for every pair of requests $\rho, \rho'$ asking for distinct pages (i.e., unmarried taxpayers), $t_\rho \neq t_{\rho'}$. Thus the problem lies in $\mathsf{NP}$.

---

### 2. Polynomial-Time Reduction from `3-SAT`

Let $\Phi = \bigwedge_{r=1}^m C_r$ be an instance of `3-SAT` with variables $x_1, \dots, x_n$ and clauses $C_r = (\ell_{r,1} \lor \ell_{r,2} \lor \ell_{r,3})$, where each $\ell_{r,j}$ is a literal ($x_i$ or $\bar{x}_i$). Note that our reduction allows repeated literals inside a clause (e.g., $(x_i \lor x_i \lor x_j)$) without modification. First perform standard polynomial-time preprocessing by iterating pure-literal elimination (while there is a variable appearing only positively or only negatively, assign it the value making all its clauses true and delete those clauses) and unit propagation (simplifying any resulting unit clause) to a fixed point, and drop any unused variables appearing in no remaining clause. If an empty clause arises, output the fixed trivial NO-instance with $N = 2, T = 3$ and windows $I_1 = J_1 = [1, 1]$, $I_2 = J_2 = [1, 1]$ (both pages require slot $1$); if no clauses remain, output the fixed trivial YES-instance with $N = 2, T = 3$ and windows $I_1 = J_1 = [1, 1]$, $I_2 = J_2 = [2, 2]$ (valid schedule $\sigma(1) = 1, \sigma(2) = 2$). Note that both trivial instances satisfy $T = \frac{3}{2} N$ and have exactly two requests per page. Otherwise, every remaining clause has size $2$ or $3$ (if any clause has size $2$, repeat one of its literals to obtain size $3$, preserving satisfiability and variable polarities) and every remaining variable appears at least once positively and at least once negatively. Relabel the remaining variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$ ($n \ge 1$, $m \ge 1$).

Let $E = \{(r, j) : 1 \le r \le m,\; 1 \le j \le 3\}$ be the set of all $3m$ literal occurrences. For each variable $i \in \{1, \dots, n\}$, let $P_i \subseteq E$ be the set of positive occurrences ($\ell_{r,j} = x_i$) and $N_i \subseteq E$ be the set of negative occurrences ($\ell_{r,j} = \bar{x}_i$). By preprocessing, $|P_i| \ge 1$ and $|N_i| \ge 1$ for every $i \in \{1, \dots, n\}$.

We proceed in two transparent steps:
1. Define an intermediate **Two-Track Binary Selection** problem `Q_IRS` with $S = 3m + 2n$ binary bins $B_1, \dots, B_S$, and prove $\Phi$ is satisfiable $\iff$ `Q_IRS` is feasible.
2. Compile `Q_IRS` into an IRS Audit Scheduling instance with $N = 2S$ pages (4S taxpayers) and $T = 3S$ time slots, and prove `Q_IRS` is feasible $\iff$ the IRS Audit Scheduling instance has a valid schedule.

---

### 3. Step 1: Construction of `Q_IRS` and Equivalence with `3-SAT`

Set $K_1 = m + n$ and $K_2 = 3m$. Fix a bijection $q : E \to \{1, \dots, 3m\}$ that orders the occurrences grouped by variable, placing all positive occurrences of $x_i$ consecutively and all negative occurrences of $x_i$ consecutively. For each $i \in \{1, \dots, n\}$, write
$$q(P_i) = [p_i^-, p_i^+] \quad \text{and} \quad q(N_i) = [n_i^-, n_i^+],$$
so these $2n$ integer intervals partition $\{1, \dots, 3m\}$ and satisfy $1 \le p_i^- \le p_i^+ \le 3m$ and $1 \le n_i^- \le n_i^+ \le 3m$.

We create $S = 3m + 2n$ **bins** $B_1, \dots, B_S$, each containing exactly two indexed items $(k, 0)$ and $(k, 1)$ carrying ordered pairs of integers $(a_{k,0}, b_{k,0})$ and $(a_{k,1}, b_{k,1})$ in $\{1, \dots, K_1 + 1\} \times \{1, \dots, K_2 + 1\}$ (distinct bins or items may share the same coordinate pair, so items are formally distinguished by their index $(k, \iota) \in \{1, \dots, S\} \times \{0, 1\}$):

1. **Literal bins** (one for each $e = (r, j) \in E$; $3m$ bins total):
   $$(a_{e,0}, b_{e,0}) = \bigl(r,\; q(e) + 1\bigr), \qquad (a_{e,1}, b_{e,1}) = \bigl(r + 1,\; q(e)\bigr).$$
2. **Variable-polarity blocker bins** (two for each $i \in \{1, \dots, n\}$; $2n$ bins total):
   - Bin $v_i$: $(a_{v_i,0}, b_{v_i,0}) = (m + i,\; p_i^+ + 1)$ and $(a_{v_i,1}, b_{v_i,1}) = (m + i + 1,\; p_i^-)$.
   - Bin $\bar{v}_i$: $(a_{\bar{v}_i,0}, b_{\bar{v}_i,0}) = (m + i,\; n_i^+ + 1)$ and $(a_{\bar{v}_i,1}, b_{\bar{v}_i,1}) = (m + i + 1,\; n_i^-)$.

Observe that every bin $B_k$ ($1 \le k \le S$) satisfies
$$a_{k,0} < a_{k,1} \quad \text{and} \quad b_{k,1} < b_{k,0},$$
and all $a$-coordinates lie in $\{1, \dots, K_1 + 1\}$ while all $b$-coordinates lie in $\{1, \dots, K_2 + 1\}$.

Define the capacity functions $c : \{1, \dots, K_1\} \to \mathbb{Z}_{\ge 0}$ and $d : \{1, \dots, K_2\} \to \mathbb{Z}_{\ge 0}$ by
$$c(t) = \begin{cases} 2 & \text{if } 1 \le t \le m, \\ 1 & \text{if } m + 1 \le t \le m + n, \end{cases} \qquad d(s) = 1 \quad (1 \le s \le 3m).$$
Also set $c(0) = c(K_1 + 1) = 0$ and $d(0) = d(K_2 + 1) = 0$. Define the prefix counts
$$q_t := \bigl|\{k \in [S] : a_{k,0} \le t\}\bigr| - c(t) \quad (0 \le t \le K_1 + 1),$$
$$p_s := \bigl|\{k \in [S] : b_{k,1} \le s\}\bigr| - d(s) \quad (0 \le s \le K_2 + 1).$$

**Claim 1 (Monotonicity and boundary values).**
$0 = q_0 \le q_1 \le \dots \le q_{K_1} = S - 1 < q_{K_1+1} = S$, and $0 = p_0 \le p_1 \le \dots \le p_{K_2} = S - 1 < p_{K_2+1} = S$.

*Proof.* Clearly $q_0 = 0$ and $q_{K_1+1} = S - 0 = S$. For $1 \le t \le K_1 + 1$,
$$q_t - q_{t-1} = \bigl|\{k \in [S] : a_{k,0} = t\}\bigr| - \bigl(c(t) - c(t-1)\bigr).$$
Checking each range:
- $t = 1$: $3 - (2 - 0) = 1 \ge 0$;
- $2 \le t \le m$: $3 - (2 - 2) = 3 \ge 0$;
- $t = m + 1$: $2 - (1 - 2) = 3 \ge 0$;
- $m + 2 \le t \le m + n$: $2 - (1 - 1) = 2 \ge 0$;
- $t = m + n + 1$: $0 - (0 - 1) = 1 \ge 0$ (hence $q_{K_1} = S - 1$).

(Equivalently, $q_t = 3t - 2$ for $1 \le t \le m$, and $q_{m+i} = 3m + 2i - 1$ for $1 \le i \le n$.)

Similarly, $p_0 = 0$ and $p_{K_2+1} = S - 0 = S$. For $1 \le s \le K_2 + 1$,
$$p_s - p_{s-1} = \bigl|\{k \in [S] : b_{k,1} = s\}\bigr| - \bigl(d(s) - d(s-1)\bigr).$$
For every $s \in \{1, \dots, 3m\}$, the unique occurrence $e \in E$ with $q(e) = s$ satisfies $b_{e,1} = s$, so $|\{k : b_{k,1} = s\}| \ge 1$; meanwhile $d(1) - d(0) = 1$ and $d(s) - d(s-1) = 0$ for $2 \le s \le 3m$. Thus $p_s - p_{s-1} \ge 0$ for all $1 \le s \le 3m$. At $s = 3m + 1$, $|\{k : b_{k,1} = 3m + 1\}| = 0$ and $d(3m+1) - d(3m) = -1$, so $p_{3m+1} - p_{3m} = 1$, hence $p_{K_2} = S - 1$. $\square$

**Definition of `Q_IRS` feasibility.** A partition of the $2S$ bin items into $P_1 \sqcup P_2$ is **`Q_IRS`-feasible** if:
1. For every $k \in \{1, \dots, S\}$, $|P_1 \cap B_k| = |P_2 \cap B_k| = 1$.
2. For every $t \in \{1, \dots, K_1\}$, $|\{(a, b) \in P_2 : a \le t\}| \ge q_t$.
3. For every $s \in \{1, \dots, K_2\}$, $|\{(a, b) \in P_2 : b \le s\}| \ge p_s$.

**Claim 2 (`3-SAT` $\iff$ `Q_IRS`).** $\Phi$ is satisfiable if and only if there exists a `Q_IRS`-feasible partition $P_1 \sqcup P_2$.

*Proof.* Any partition satisfying (1) corresponds bijectively to a binary assignment $y \in \{0, 1\}^S$ via
$$y_k = 1 \iff (a_{k,0}, b_{k,0}) \in P_1 \quad (\text{and } (a_{k,1}, b_{k,1}) \in P_2),$$
$$y_k = 0 \iff (a_{k,1}, b_{k,1}) \in P_1 \quad (\text{and } (a_{k,0}, b_{k,0}) \in P_2).$$
Because $a_{k,0} < a_{k,1}$, for each $t \in \{1, \dots, K_1\}$ the item of $B_k$ placed in $P_2$ has $a \le t$ with indicator $1$ if $a_{k,1} \le t$, $1 - y_k$ if $a_{k,0} \le t < a_{k,1}$, and $0$ if $t < a_{k,0}$. Hence
$$\bigl|\{(a, b) \in P_2 : a \le t\}\bigr| = \bigl|\{k : a_{k,1} \le t\}\bigr| + \sum_{k : a_{k,0} \le t < a_{k,1}} (1 - y_k) = \bigl|\{k : a_{k,0} \le t\}\bigr| - \sum_{k : a_{k,0} \le t < a_{k,1}} y_k.$$
Comparing with $q_t = |\{k : a_{k,0} \le t\}| - c(t)$, condition (2) holds if and only if
$$\sum_{k : a_{k,0} \le t < a_{k,1}} y_k \le c(t) \qquad \forall t \in \{1, \dots, K_1\}. \tag{A}$$
By exact symmetry, since $b_{k,1} < b_{k,0}$, bin $B_k$ contributes $1$ to $|\{(a, b) \in P_2 : b \le s\}|$ if $b_{k,0} \le s$, $y_k$ if $b_{k,1} \le s < b_{k,0}$, and $0$ if $s < b_{k,1}$. Thus
$$\bigl|\{(a, b) \in P_2 : b \le s\}\bigr| = \bigl|\{k : b_{k,1} \le s\}\bigr| - \sum_{k : b_{k,1} \le s < b_{k,0}} (1 - y_k).$$
Comparing with $p_s = |\{k : b_{k,1} \le s\}| - d(s)$, condition (3) holds if and only if
$$\sum_{k : b_{k,1} \le s < b_{k,0}} (1 - y_k) \le d(s) \qquad \forall s \in \{1, \dots, K_2\}. \tag{B}$$

Now read off (A) and (B) for our specific bins:
- For $t = r \in \{1, \dots, m\}$, the bins with $a_{k,0} \le r < a_{k,1}$ are precisely the three literal bins $(r, 1), (r, 2), (r, 3)$, so (A) reads
  $$y_{(r,1)} + y_{(r,2)} + y_{(r,3)} \le 2. \tag{A1}$$
- For $t = m + i$ ($i \in \{1, \dots, n\}$), the bins with $a_{k,0} \le m + i < a_{k,1}$ are precisely $v_i$ and $\bar{v}_i$, so (A) reads
  $$y_{v_i} + y_{\bar{v}_i} \le 1. \tag{A2}$$
- For $s = q(e) \in \{1, \dots, 3m\}$, where $e \in E$ is a positive occurrence of $x_i$ ($e \in P_i$), the bins with $b_{k,1} \le s < b_{k,0}$ are precisely $e$ and $v_i$ (since $q(P_i) = [p_i^-, p_i^+]$ is disjoint from all other variable-polarity intervals). Thus (B) reads
  $$(1 - y_e) + (1 - y_{v_i}) \le 1 \;\iff\; y_e + y_{v_i} \ge 1. \tag{B1}$$
  Similarly, if $e \in N_i$, the bins are precisely $e$ and $\bar{v}_i$, so (B) reads
  $$y_e + y_{\bar{v}_i} \ge 1. \tag{B2}$$

- **($\Rightarrow$)** Suppose $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{T}, \mathrm{F}\}$ satisfies $\Phi$. For each $i \in [n]$, set $(y_{v_i}, y_{\bar{v}_i}) = (1, 0)$ if $\alpha(x_i) = \mathrm{T}$, and $(0, 1)$ if $\alpha(x_i) = \mathrm{F}$. For each $e \in E$, set $y_e = 0$ if the literal $\ell_e$ evaluates to $\mathrm{T}$ under $\alpha$, and $y_e = 1$ otherwise.
  - (A1) holds because each clause $C_r$ contains at least one true literal ($y_e = 0$).
  - (A2) holds because $y_{v_i} + y_{\bar{v}_i} = 1$.
  - (B1) holds because if $e \in P_i$ and $\alpha(x_i) = \mathrm{T}$ then $y_{v_i} = 1$, while if $\alpha(x_i) = \mathrm{F}$ then $\ell_e = \mathrm{F}$ so $y_e = 1$.
  - (B2) holds symmetrically for $e \in N_i$.

- **($\Leftarrow$)** Suppose $y \in \{0, 1\}^S$ satisfies (A1), (A2), (B1), (B2). Define $\alpha(x_i) = \mathrm{T}$ if $y_{v_i} = 1$, and $\alpha(x_i) = \mathrm{F}$ if $y_{v_i} = 0$. For any clause $C_r$, by (A1) some occurrence $e = (r, j)$ satisfies $y_e = 0$.
  - If $e \in P_i$ (so $\ell_e = x_i$), then (B1) gives $y_{v_i} \ge 1$, so $y_{v_i} = 1$ and $\alpha(x_i) = \mathrm{T}$, satisfying $C_r$.
  - If $e \in N_i$ (so $\ell_e = \bar{x}_i$), then (B2) gives $y_{\bar{v}_i} \ge 1$, so (A2) forces $y_{v_i} = 0$ and $\alpha(x_i) = \mathrm{F}$, satisfying $C_r$.

Thus $\Phi$ is satisfiable if and only if `Q_IRS` is feasible. $\square$

---

### 4. Step 2: Compilation of `Q_IRS` to IRS Audit Scheduling

Set the time horizon to $T = 3S$ and partition $\{1, \dots, 3S\}$ into three consecutive blocks of size $S$:
$$L = \{1, \dots, S\}, \qquad M = \{S + 1, \dots, 2S\}, \qquad R = \{2S + 1, \dots, 3S\}.$$
For each $a \in \{1, \dots, K_1 + 1\}$ and $b \in \{1, \dots, K_2 + 1\}$, define
$$L_a := q_{a-1} + 1, \qquad R_b := 3S - p_{b-1}.$$
By Claim 1, $1 = L_1 \le L_2 \le \dots \le L_{K_1+1} = S$ and $3S = R_1 \ge R_2 \ge \dots \ge R_{K_2+1} = 2S + 1$.

Create $N = 2S$ pages (equivalently, $4S$ taxpayers forming $2S$ disjoint married couples): for each bin $B_k$ ($1 \le k \le S$) and each indexed item $p = (k, \iota)$ ($\iota \in \{0, 1\}$) with coordinates $(a_p, b_p) = (a_{k,\iota}, b_{k,\iota})$, create a page $p$ with two requests whose windows are
$$I_p = [L_{a_p},\; S + k] \quad (r_1 = L_{a_p} - 1,\; d_1 = S + k), \qquad J_p = [S + k,\; R_{b_p}] \quad (r_2 = S + k - 1,\; d_2 = R_{b_p}).$$
(In Chrobak's half-open taxpayer notation, the couple has availability intervals $[L_{a_p} - 1, S + k)$ and $[S + k - 1, R_{b_p})$.)

Note that $L_{a_p} \le S < S + k \le 2S < R_{b_p}$, so both windows are nonempty integer subintervals of $\{1, \dots, 3S\}$, and their intersection is the exact singleton
$$I_p \cap J_p = \{S + k\}.$$
Clearly the entire construction runs in time polynomial in $n + m$, and all numerical values are bounded by $T = 3S = 9m + 6n$, establishing **strong** NP-hardness once we prove equivalence.

**Claim 3 (`Q_IRS` $\iff$ IRS Audit Scheduling).** There exists a `Q_IRS`-feasible partition $P_1 \sqcup P_2$ if and only if there exists a valid partial schedule $\sigma : \{1, \dots, 3S\} \rightharpoonup \{1, \dots, 2S\}$ satisfying all $2S$ pages.

*Proof.*
- **($\Rightarrow$)** Let $P_1 \sqcup P_2$ be `Q_IRS`-feasible. Construct $\sigma$ on $L, M, R$ separately:
  1. **On $M$:** For each $k \in \{1, \dots, S\}$, let $p_k^*$ be the unique element of $P_1 \cap B_k$, and set $\sigma(S + k) = p_k^*$. Since $S + k \in I_{p_k^*} \cap J_{p_k^*}$, both requests of every page in $P_1$ are satisfied.
  2. **On $L$:** Order the $S$ pages of $P_2$ as $u_1, \dots, u_S$ so that $a_{u_1} \le a_{u_2} \le \dots \le a_{u_S}$, and set $\sigma(j) = u_j$ for each $j \in \{1, \dots, S\}$. We verify $j \in I_{u_j}$: since $j \le S < S + k(u_j)$, it suffices to show $L_{a_{u_j}} \le j$. Let $t = a_{u_j} - 1$. If $t = 0$, then $L_1 = 1 \le j$. If $t \ge 1$, then $t \in \{1, \dots, K_1\}$, so by `Q_IRS` condition (2), at least $q_t$ pages $p \in P_2$ satisfy $a_p \le t < a_{u_j}$. By the non-decreasing ordering, all such pages precede $u_j$, so $j - 1 \ge q_t$, giving $j \ge q_t + 1 = L_{a_{u_j}}$. Thus the first request of every page in $P_2$ is satisfied.
  3. **On $R$:** Order the $S$ pages of $P_2$ as $w_1, \dots, w_S$ so that $b_{w_1} \ge b_{w_2} \ge \dots \ge b_{w_S}$, and set $\sigma(2S + j) = w_j$ for each $j \in \{1, \dots, S\}$. We verify $2S + j \in J_{w_j}$: since $S + k(w_j) \le 2S < 2S + j$, it suffices to show $2S + j \le R_{b_{w_j}} = 3S - p_{b_{w_j}-1}$, i.e., $j \le S - p_{b_{w_j}-1}$. Let $s = b_{w_j} - 1$. If $s = 0$, then $p_0 = 0$ and $j \le S$ holds trivially. If $s \ge 1$, then $s \in \{1, \dots, K_2\}$, so by `Q_IRS` condition (3), at least $p_s$ pages $p \in P_2$ satisfy $b_p \le s$. Hence at most $S - p_s$ pages $p \in P_2$ satisfy $b_p \ge s + 1 = b_{w_j}$. Since $w_1, \dots, w_j$ all satisfy $b_{w_i} \ge b_{w_j}$, we have $j \le S - p_s$. Thus the second request of every page in $P_2$ is satisfied.

- **($\Leftarrow$)** Suppose $\sigma : \{1, \dots, 3S\} \rightharpoonup \{1, \dots, 2S\}$ is a valid partial schedule (leaving any unused slots unassigned). For each page $p$, let $c(p) = |\sigma^{-1}(p)| \ge 1$ be the number of time slots assigned to $p$. Partition the $2S$ pages into
  $$P_1 = \{p : c(p) = 1\} \quad \text{and} \quad P_2 = \{p : c(p) \ge 2\}.$$
  Every page $p \in P_1$ has its unique assigned slot in $I_p \cap J_p = \{S + k\} \subseteq M$ (where $p \in B_k$). Because $\sigma$ assigns at most one page per slot, we obtain:
  - $|P_1 \cap B_k| \le 1$ for every $k \in \{1, \dots, S\}$, and hence $|P_1| \le S$.
  - On the other hand,
    $$3S \ge \sum_{p} c(p) \ge |P_1| + 2|P_2| = 2S + |P_2| \implies |P_2| \le S.$$
  Since $|P_1| + |P_2| = 2S$, equality must hold everywhere: $|P_1| = |P_2| = S$, $|P_1 \cap B_k| = |P_2 \cap B_k| = 1$ for every $k \in \{1, \dots, S\}$ (establishing condition (1)), $P_1$ occupies **every** slot of $M$, and every page $p \in P_2$ is assigned **exactly** two slots: one in $I_p \setminus M = [L_{a_p}, S] \subseteq L$ and one in $J_p \setminus M = [2S + 1, R_{b_p}] \subseteq R$.

  Now verify conditions (2) and (3):
  - For any $t \in \{1, \dots, K_1\}$, every page $p \in P_2$ with $a_p \ge t + 1$ has $L_{a_p} = q_{a_p - 1} + 1 \ge q_t + 1$ (by Claim 1), so its assigned slot in $L$ must lie in $\{q_t + 1, \dots, S\}$, a set of size $S - q_t$. Since these slots are distinct,
    $$\bigl|\{p \in P_2 : a_p \ge t + 1\}\bigr| \le S - q_t \implies \bigl|\{p \in P_2 : a_p \le t\}\bigr| \ge q_t.$$
  - For any $s \in \{1, \dots, K_2\}$, every page $p \in P_2$ with $b_p \ge s + 1$ has $R_{b_p} = 3S - p_{b_p - 1} \le 3S - p_s$ (by Claim 1), so its assigned slot in $R$ must lie in $\{2S + 1, \dots, 3S - p_s\}$, a set of size $S - p_s$. Since these slots are distinct,
    $$\bigl|\{p \in P_2 : b_p \ge s + 1\}\bigr| \le S - p_s \implies \bigl|\{p \in P_2 : b_p \le s\}\bigr| \ge p_s.$$

Hence $P_1 \sqcup P_2$ is `Q_IRS`-feasible. $\square$

---

### 5. Conclusion

Combining Claims 2 and 3, the polynomial-time reduction maps any `3-SAT` formula $\Phi$ to an equivalent instance of IRS Audit Scheduling (IRS Tax Scheduling) with $2S = 6m + 4n$ pages (each requested exactly twice, i.e., $12m + 8n$ taxpayers partitioned into disjoint married couples) and time horizon $T = 3S = 9m + 6n$. Together with membership in $\mathsf{NP}$, this proves that **IRS Audit Scheduling (IRS Tax Scheduling) is strongly $\mathsf{NP}$-complete**. $\blacksquare$

---

## Remark on Special Cases

1. **Relationship to the 2010 Dagstuhl remark:** Chrobak (`DagSemProc.10071.3`, p. 6) noted that if $|r_j - r_i| = D$ for every married couple $i, j$, the problem is solvable in polynomial time via a totally unimodular ILP. In our hardness reduction, the release-time offsets $r_2 - r_1 = S + k - L_a$ vary across couples.
2. **Equal-length availability intervals ($d_j - r_j = K$ for all $j$):** Our reduction uses variable interval lengths $I_p = [L_a, S + k]$ and $J_p = [S + k, R_b]$; the complexity of the equal-length special case asked as a secondary question in `DagSemProc.10071.3` p. 5 remains open.
3. **Consequence for broadcast scheduling:** Our theorem refutes the hope (raised in `arXiv:1309.3675v1`, Section 1.2, p. 4, and `DagSemProc.10071.3`, p. 6) of obtaining a $1.75$-approximation for maximum flow time in broadcast scheduling via an exact polynomial-time algorithm for general IRS Audit / Tax Scheduling (unless $\mathsf{P} = \mathsf{NP}$). (Note that Im and Sviridenko themselves already achieved a PTAS for maximum flow time in `arXiv:1309.3675v1`, Theorem 1.1, p. 2.)

## Scope and Non-Claims

This proof settles the main decision question of Chrobak (`DagSemProc.10071.3`, p. 5) and Im–Sviridenko (`arXiv:1309.3675v1`, Section 1.2, p. 4), restated in [TARGET.md](TARGET.md): general IRS Audit / Tax Scheduling is strongly $\mathsf{NP}$-complete, even with exactly two requests per page and horizon $T = \frac{3}{2} N$. It does **not** settle the equal-length special case ($d_j - r_j = K$ for all $j$, `DagSemProc.10071.3`, p. 5), nor does it modify the known polynomial-time special case $|r_j - r_i| = D$ (`DagSemProc.10071.3`, p. 6). This is an internally audited written proof verified computationally on finite test suites with exact integer arithmetic in [verify.py](verify.py), not external peer review and not formalized in Lean 4.

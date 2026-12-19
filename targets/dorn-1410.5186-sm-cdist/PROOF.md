# Complete Complexity Classification of Unweighted `(SM, A, C_dist)-Bribery` and `(SM, A, C_dist)-negative-Bribery` in CP-Nets

**Target:** The two remaining open entries (`?`) in Table 2 of Dorn & Krüger, *"On the Hardness of Bribery Variants in Voting with CP-Nets"*, `arXiv:1410.5186v3` (*Ann. Math. Artif. Intell.* 77:251–285, 2016; `cp-nets-dorn-krueger3.tex` L138, L143, L1116, Table 2 L1131 & L1141), left open since Mattei, Pini, Rossi, and Venable (*AMAI* 68:135–160, 2013):
- Unweighted `$(SM, A, C_{\mathrm{dist}})\text{-Bribery}$` for `$A \in \{IV, DV, IV+DV\}$`.
- Unweighted `$(SM, A, C_{\mathrm{dist}})\text{-negative-Bribery}$` for `$A \in \{IV, DV, IV+DV\}$`.

---

## 1. Exact Model Definitions and Both Linearization Conventions

We follow `arXiv:1410.5186v3` §2.1–§2.3 verbatim. An instance consists of:
- A common set of $m$ binary issues $\{X_1, \dots, X_m\}$ with domains $\{0, 1\}$, and a strict total order $\mathcal{O}$ over the issues (without loss of generality $\mathcal{O} = (X_1 > X_2 > \dots > X_m)$).
- A profile of $n$ unweighted voters $v_1, \dots, v_n$, each specified by an acyclic, compact CP-net $N_i$ (each issue $X_j$ has a parent set $\mathrm{Pa}_i(X_j) \subseteq \{X_1, \dots, X_{j-1}\}$ of bounded size, making the profile $\mathcal{O}$-legal, and a complete CP-table $T_{i, j} : \{0, 1\}^{|\mathrm{Pa}_i(X_j)|} \to \{0, 1\}$ giving $v_i$'s strictly preferred value for $X_j$ given each assignment to $\mathrm{Pa}_i(X_j)$).
- A voter-specific (or global constant $\pi_i = \mathcal{O}$) strict total order $\pi_i = (X_{\pi_i(1)} > \dots > X_{\pi_i(m)})$ compatible with $N_i$ (each issue depends only on issues preceding it in $\pi_i$).
- A cost multiplier vector $Q \in \mathbb{N}^n$ (all hardness results below hold for $Q = (1, \dots, 1)$ and $\pi_i = \mathcal{O}$ for every $i$; all tractability results hold for arbitrary $Q[i] \in \mathbb{N}$ and arbitrary $\pi_i$).
- A preferred candidate $p = (p_1, \dots, p_m) \in \{0, 1\}^m$, a bribery action $A \in \{IV, DV, IV+DV\}$, and a binary-encoded integer budget $\beta \ge 0$.

For any acyclic CP-net $N$, its unique optimal (top) candidate $t(N) \in \{0, 1\}^m$ is obtained by sweeping along $\mathcal{O}$ and setting $t(N)_j := T_j(t(N)|_{\mathrm{Pa}(X_j)})$. Let $t^*_i := t(N_i)$ be voter $v_i$'s original top candidate.

A **bribery** chooses, for each voter $i \in [n]$, a subset $S_i$ of CP-table entries of $N_i$ to flip (yielding a modified CP-net $N'_i$ with the same dependency graph $\mathrm{Pa}_i$ and new top candidate $t'_i := t(N'_i)$), such that:
- if $A = IV$, only entries of independent issues ($\mathrm{Pa}_i(X_j) = \emptyset$) may be flipped;
- if $A = DV$, only entries of dependent issues ($\mathrm{Pa}_i(X_j) \ne \emptyset$) may be flipped;
- if $A = IV+DV$, any CP-table entry may be flipped.

In **negative bribery**, additionally, no bribed voter ($S_i \ne \emptyset$) may end up with $t'_i = p$.

In **sequential majority ($SM$)** along $\mathcal{O} = (X_1 > \dots > X_m)$, issue $X_j$ is decided by majority vote among $\{T'_{i, j}(p|_{\mathrm{Pa}_i(X_j)})\}_{i=1}^n$ (assuming issues $1, \dots, j-1$ were won by $p_1, \dots, p_{j-1}$). Candidate $p$ is a **winner** (co-winner) iff for every $j \in [m]$, $|\{i : T'_{i, j}(p|_{\mathrm{Pa}_i(X_j)}) = p_j\}| \ge n/2$ (and a **unique winner** iff strictly $> n/2$).

For **`C_dist`** (`cp-nets-dorn-krueger3.tex` L262–264, L298), voter $v_i$'s issue ordering $\pi_i$ induces a strict total order on $\{0, 1\}^m$ by associating each candidate $c \in \{0, 1\}^m$ with an $m$-bit disagreement vector $b^{(i)}(c) \in \{0, 1\}^m$ whose $r$-th bit (for $X_j = X_{\pi_i(r)}$) is $0$ for the preferred value and $1$ for the dispreferred value; the cost of changing $v_i$'s top candidate to $c = t'_i$ is $Q[i] \cdot \sum_{r=1}^m b^{(i)}_r(t'_i)\, 2^{m - r}$.

Because L262 (*"0 if the preferred value of its binary domain is assigned to it, and 1 otherwise"*) can be read in two ways for dependent issues, we state and resolve **both** conventions completely:
- **Convention 1 (top-candidate disagreement):** $b^{(i)}_r(c) := \mathbf{1}\big[c_{\pi_i(r)} \ne (t^*_i)_{\pi_i(r)}\big]$. (Note $b^{(i)}(t^*_i) = 0^m$ and $b^{(i)}$ defines a strict total order on $\{0, 1\}^m$.)
- **Convention 2 (CP-table disagreement):** $b^{(i)}_r(c) := \mathbf{1}\big[c_{\pi_i(r)} \ne T_{i, \pi_i(r)}(c|_{\mathrm{Pa}_i(X_{\pi_i(r)})})\big]$. (Note $b^{(i)}(t^*_i) = 0^m$ and $b^{(i)}$ is a bijection $\{0, 1\}^m \to \{0, 1\}^m$, hence also defines a strict total order on $\{0, 1\}^m$!)

---

## 2. Main Classification Theorem

| `C_dist` Convention | `IV` (pos & neg) | `DV` (pos & neg) | `IV+DV` (pos & neg) |
|---|---|---|---|
| **Convention 1** (top-candidate disagreement) | **`NP`-complete** (Thm. 1) | **`NP`-complete** (Thm. 1) | **`NP`-complete** (Thm. 1) |
| **Convention 2** (CP-table disagreement) | **`P`** (Thm. 3) | **`NP`-complete** (Thm. 2) | **`NP`-complete** (Thm. 2) |

*(Note on Table 2's row convention: in `1410.5186v3`, all hardness results hold with $Q = (1, \dots, 1)$, $\pi_i = \mathcal{O}$ for every voter, in-degree $\le 2$, and only $n = 5$ voters — in both the unique-winner and co-winner models!)*

> **Proposition 0 (`NP` membership for all 12 cases).** Both unweighted `(SM, A, C_dist)-Bribery` and `(SM, A, C_dist)-negative-Bribery` lie in `NP` under both Convention 1 and Convention 2 (for arbitrary $Q[i] \in \mathbb{N}$ and $\pi_i$).

**Proof.** Since every CP-net is compact and explicitly listed, the input size is at least $nm$. A certificate specifies the flipped entries $S_i$ for each voter $i \in [n]$ (size bounded by the input size). In deterministic polynomial time, verify: (i) every entry in $S_i$ obeys action $A$; (ii) compute $t^*_i$ and $t'_i$ by sweeping along $\mathcal{O}$ in $O(nm)$ time; (iii) under negative bribery, verify $t'_i \ne p$ for all $i$ with $S_i \ne \emptyset$; (iv) compute the $m$-bit integer $\sum_{r=1}^m b^{(i)}_r(t'_i)\, 2^{m - r}$, multiply by $Q[i]$, sum over $i \in [n]$, and check $\le \beta$ (all integers have $O(m + \log n + \log \|Q\|_\infty)$ bits, polynomial in input size); and (v) verify that $p$ wins (or co-wins) each issue $X_j$ in $SM$ along $\mathcal{O}$. $\square$

---

## 3. Theorem 1 — `NP`-Completeness under Convention 1 (All 6 Cases)

> **Theorem 1.** Under Convention 1, unweighted `$(SM, A, C_{\mathrm{dist}})\text{-Bribery}$` and `$(SM, A, C_{\mathrm{dist}})\text{-negative-Bribery}$` are **`NP`-complete** for every $A \in \{IV, DV, IV+DV\}$, even when restricted to:
> - $n = 5$ voters (hence unique-winner and co-winner coincide, since $5$ is odd);
> - uniform cost multipliers $Q = (1, 1, 1, 1, 1)$;
> - constant global linearization $\pi_i = \mathcal{O}$ for all $5$ voters;
> - acyclic CP-nets with at most $2$ parents per issue;
> - instances where no voter has $p$ as their top candidate before or after bribery.

*(The hardness proof holds regardless of whether the briber is restricted to flipping at most one CP-table entry per issue or allowed to flip arbitrary subsets of allowed CP-table entries.)*

**Proof.** Membership in `NP` is Proposition 0. We reduce from **Graph 3-Coloring** (Garey–Johnson 1979): given a simple undirected graph $G = (V, E)$ with $V = \{1, \dots, N\}$ and $E = \{e_1, \dots, e_M\}$ ($e_r = \{a_r, b_r\}$), decide whether there is a proper coloring $c : V \to \{1, 2, 3\}$ with $c(a_r) \ne c(b_r)$ for all $r \in [M]$. If $M = 0$, output a fixed trivial yes-instance (corresponding to $G = K_2$); assume hereafter $M \ge 1$ and $N \ge 2$.

**Issues and order.**
- For $A \in \{IV, IV+DV\}$, set $m := 1 + N + M$ with global order
  $$\mathcal{O} = \pi_i := \big(Z > X_1 > \dots > X_N > Y_1 > \dots > Y_M\big).$$
  The bit weights in $C_{\mathrm{dist}}$ are $w(Z) = 2^{N+M}$, $w(X_u) = 2^{N+M-u}$ ($1 \le u \le N$), and $w(Y_r) = 2^{M-r}$ ($1 \le r \le M$).
- For $A = DV$, prepend one root issue $R$ (so $m := 2 + N + M$ and $\mathcal{O} = \pi_i := (R > Z > X_1 > \dots > X_N > Y_1 > \dots > Y_M)$, with $w(R) = 2^{1+N+M}$ and all other weights unchanged).

**Five voters ($v_1, v_2, v_3$ "color" voters and $w_1, w_2$ "anchor" voters), all with $Q[i] = 1$:**
- For $A \in \{IV, IV+DV\}$:
  - Each color voter $v_c$ ($c \in \{1, 2, 3\}$):
    - $Z$: independent, prefers $0 > 1$.
    - $X_u$ ($u \in [N]$): independent, prefers $0 > 1$.
    - $Y_r$ ($r \in [M]$, parents $\{X_{a_r}, X_{b_r}\}$): prefers $1 > 0$ on $(X_{a_r}, X_{b_r}) = (1, 1)$, and prefers $0 > 1$ on $(0, 0), (0, 1), (1, 0)$.
    - Original top candidate: $t^*(v_c) = (0,\; 0^N,\; 0^M)$.
  - Each anchor voter $w_j$ ($j \in \{1, 2\}$):
    - $Z$: independent, prefers $1 > 0$.
    - $X_u$ ($u \in [N]$): independent, prefers $1 > 0$.
    - $Y_r$ ($r \in [M]$): independent, prefers $0 > 1$.
    - Original top candidate: $t^*(w_j) = (1,\; 1^N,\; 0^M)$.
  - Preferred candidate: $p := (0,\; 1^N,\; 1^M)$.
- For $A = DV$: prepend independent issue $R$ with $1 > 0$ in all $5$ voters, make every formerly independent issue ($Z$, $X_u$, and $Y_r$ in $w_1, w_2$) depend solely on $R$ with identical table rows for $R = 0$ and $R = 1$ (leaving $Y_r$ in $v_c$ dependent on $\{X_{a_r}, X_{b_r}\}$ as above), and set $p := (1,\; 0,\; 1^N,\; 1^M)$. Thus every voter still has at most $2$ parents per issue, and $R$ is the unique independent issue (hence unbribable under $DV$).

**Budget:**
$$\beta := \sum_{u=1}^N 2^{N + M - u} = 2^{N + M} - 2^M.$$
Clearly the instance has size $O(N + M)$ and bit-length of $\beta$ equal to $N + M$, hence is constructed in polynomial time. Note also that no voter initially has top candidate $p$ (since every $t^*_i$ has $0$ on all $Y_r$ while $p_{Y_r} = 1$).

**($\Rightarrow$) Suppose $G$ has a proper 3-coloring $c : V \to \{1, 2, 3\}$.**
For each $u \in [N]$, flip the single CP-table entry of $X_u$ in voter $v_{c(u)}$ (at $R = 1$ when $A = DV$) from $0 > 1$ to $1 > 0$. This uses only $IV$ entries when $A \in \{IV, IV+DV\}$ and only $DV$ entries when $A = DV$, and flips at most one entry per issue per voter.
- *$SM$ outcome:* (If $A = DV$, $R = 1$ wins $5$–$0$.) On $Z$, $v_1, v_2, v_3$ vote $0$ and $w_1, w_2$ vote $1$, so $0 = p_Z$ wins $3$–$2$. On each $X_u$, $\{w_1, w_2, v_{c(u)}\}$ vote $1$ and the other two color voters vote $0$, so $1 = p_{X_u}$ wins $3$–$2$. On each $Y_r$ (conditioned on $X_{a_r} = X_{b_r} = 1$), $v_1, v_2, v_3$ vote $1$ and $w_1, w_2$ vote $0$, so $1 = p_{Y_r}$ wins $3$–$2$. Thus $p$ is the unique winner.
- *Cost and negative condition:* Both anchor voters are untouched (cost $0$). For each $c \in \{1, 2, 3\}$, voter $v_c$'s new top candidate has $R = 1$ (if $A = DV$), $Z = 0$, $X_u = \mathbf{1}[c(u) = c]$, and $Y_r = \mathbf{1}[c(a_r) = c(b_r) = c] = 0$ (since $c$ is proper!). Hence $t'(v_c) \ne p$ (since $M \ge 1$ and $Y_1 = 0 \ne 1 = p_{Y_1}$), satisfying negative bribery, and the total cost is
  $$\sum_{c=1}^3 \sum_{u : c(u) = c} 2^{N + M - u} = \sum_{u=1}^N 2^{N + M - u} = \beta.$$

**($\Leftarrow$) Suppose there is a valid bribery of total cost $\le \beta$ making $p$ win $SM$** (under $A \in \{IV, DV, IV+DV\}$, positive or negative, even allowing arbitrary subsets of allowed CP-table entries to be flipped).
Let $t'_i$ be voter $i$'s new top candidate, with coordinates $(r'_i$ if $A = DV$, then $z'_i$, $x'_{i, u}$, $y'_{i, r})$. Under Convention 1, the total cost is:
$$\mathrm{Cost} = \underbrace{\sum_{i} \mathbf{1}[r'_i \ne 1]\, 2^{1+N+M}}_{\text{if } A = DV} + \Big(\sum_{c=1}^3 z'_c + \sum_{j=1}^2 (1 - z'_{w_j})\Big) 2^{N+M} + \sum_{u=1}^N \Big(\sum_{c=1}^3 x'_{c, u} + \sum_{j=1}^2 (1 - x'_{w_j, u})\Big) 2^{N+M-u} + \sum_{r=1}^M \Big(\sum_{c=1}^3 y'_{c, r} + \sum_{j=1}^2 y'_{w_j, r}\Big) 2^{M-r}.$$
1. Since $A = DV$ cannot modify $R$, we have $r'_i = 1$ for all $i$ (vacuously for $A \in \{IV, IV+DV\}$).
2. For each $u \in [N]$, the issue $X_u$'s relevant CP-table entry (independent, or conditioned on $R = 1$) is precisely voter $i$'s top-candidate value $x'_{i, u}$. For $p_{X_u} = 1$ to win (or co-win) among $5$ voters, at least $3$ voters must have $x'_{i, u} = 1$:
   $$\sum_{c=1}^3 x'_{c, u} + \sum_{j=1}^2 x'_{w_j, u} \ge 3 \implies \sum_{c=1}^3 x'_{c, u} \ge 1 + \sum_{j=1}^2 (1 - x'_{w_j, u}) \ge 1.$$
3. Therefore every term in $\mathrm{Cost}$ is nonnegative, and the $X_u$-sum alone is at least $\sum_{u=1}^N 1 \cdot 2^{N+M-u} = \beta$! Since $\mathrm{Cost} \le \beta$, **every** inequality must be an exact equality:
   - $x'_{w_j, u} = 1$ for all $j \in \{1, 2\}$, $u \in [N]$ (since adding $(1 - x'_{w_j, u})$ would increase the $X_u$-coefficient to at least $2$);
   - $\sum_{c=1}^3 x'_{c, u} = 1$ for all $u \in [N]$ — let $c(u) \in \{1, 2, 3\}$ be the unique color with $x'_{c(u), u} = 1$;
   - $y'_{c, r} = 0$ for all $c \in \{1, 2, 3\}$, $r \in [M]$;
   - $y'_{w_j, r} = 0$ for all $j \in \{1, 2\}$, $r \in [M]$.
4. Since $Y_r$ in $w_j$ depends only on $R$ (fixed at $1$) or nothing, $w_1$ and $w_2$ both vote $y'_{w_j, r} = 0$ on $Y_r$ in $SM$.
5. Suppose for contradiction that some edge $e_r = \{a_r, b_r\} \in E$ has $c(a_r) = c(b_r) = c^*$. Then $x'_{c^*, a_r} = x'_{c^*, b_r} = 1$, so by definition of top candidate $t'_{c^*}$, voter $v_{c^*}$'s new CP-table entry for $Y_r$ at $(X_{a_r}, X_{b_r}) = (1, 1)$ must equal $y'_{c^*, r} = 0$. Since $p_{X_{a_r}} = p_{X_{b_r}} = 1$, voter $v_{c^*}$ votes $0$ on $Y_r$ in $SM$. Together with $w_1$ and $w_2$, value $0$ receives at least $3$ votes on $Y_r$, contradicting that $p_{Y_r} = 1$ wins (or co-wins)!

Hence $c : V \to \{1, 2, 3\}$ is a proper 3-coloring of $G$. $\square$

---

## 4. Theorem 2 — `NP`-Completeness under Convention 2 (`DV` and `IV+DV`, 4 Cases)

> **Theorem 2.** Under Convention 2, unweighted `$(SM, A, C_{\mathrm{dist}})\text{-Bribery}$` and `$(SM, A, C_{\mathrm{dist}})\text{-negative-Bribery}$` are **`NP`-complete** for every $A \in \{DV, IV+DV\}$, with the exact same restrictions as Theorem 1 ($n = 5$, $Q = (1,1,1,1,1)$, $\pi_i = \mathcal{O}$, in-degree $\le 2$, unique = co-winner, no voter at $p$ before or after bribery).

**Proof.** Membership in `NP` is Proposition 0. Reduce from **Graph 3-Coloring** ($M \ge 1, N \ge 2$). Use the **exact same** issues, order $\mathcal{O} = \pi_i$, weights, budget $\beta = \sum_{u=1}^N 2^{N+M-u}$, and color voters $v_1, v_2, v_3$ as in Theorem 1, with only **two** changes:
1. Anchor voters $w_1, w_2$ prefer **`1 > 0`** (instead of `0 > 1`) on every $Y_r$ ($r \in [M]$).
2. The preferred candidate is $p := (0,\; 1^N,\; 0^M)$ for $A = IV+DV$ (and $p := (1,\; 0,\; 1^N,\; 0^M)$ for $A = DV$).

Notice no voter initially has top candidate $p$: $t^*(v_c) = (0, 0^N, 0^M) \ne p$ (since $p_{X_1} = 1$) and $t^*(w_j) = (1, 1^N, 1^M) \ne p$ (since $p_Z = 0$), omitting the prepended $R = 1$ coordinate for $IV+DV$.

**($\Rightarrow$) Proper 3-coloring $c : V \to \{1, 2, 3\}$.**
- For each $u \in [N]$, flip $X_u$ (at $R = 1$ if $A = DV$) in $v_{c(u)}$ from $0 > 1$ to $1 > 0$.
- For each $r \in [M]$ and each $c \in \{1, 2, 3\}$, flip $Y_r$ at $(X_{a_r}, X_{b_r}) = (1, 1)$ in $v_c$ from $1 > 0$ to $0 > 1$ (valid since $Y_r$ is dependent, allowed in both `DV` and `IV+DV`!).
- *$SM$ outcome:* ($R = 1$ wins $5$–$0$ if $A = DV$.) $Z = 0$ wins $3$–$2$ ($v_1, v_2, v_3$ vs. $w_1, w_2$). Each $X_u = 1$ wins $3$–$2$ ($w_1, w_2, v_{c(u)}$ vs. other two $v$). Each $Y_r = 0$ wins $3$–$2$ ($v_1, v_2, v_3$ vs. $w_1, w_2$). Thus $p$ is the unique winner.
- *Cost and negative condition:* Anchor voters are untouched (cost $0$). For each $v_c$, its new top candidate $t'_c$ has $R = 1$ (if $A = DV$), $Z = 0$, $x'_{c, u} = \mathbf{1}[c(u) = c]$, and — because $c$ is proper, $(x'_{c, a_r}, x'_{c, b_r}) \ne (1, 1)$ for every $r \in [M]$! — $y'_{c, r} = 0$, which **equals** $v_c$'s original CP-table preference $T_{v_c, Y_r}(x'_{c, a_r}, x'_{c, b_r}) = 0$. So every Convention-2 disagreement bit $b_r(t'_c)$ on $Y_r$ is $0$! Total cost is $\sum_{c=1}^3 \sum_{u : c(u) = c} 2^{N+M-u} = \beta$. Moreover, since $M \ge 1$ and $c(a_1) \ne c(b_1)$, no $v_c$ receives all vertices of $V$, so $t'_c \ne p$ for all $c \in \{1, 2, 3\}$ (negative bribery satisfied!).

**($\Leftarrow$) Valid bribery of cost $\le \beta$ making $p$ win $SM$.**
Let $t'_i$ be voter $i$'s new top candidate. Under Convention 2, the disagreement bit of $t'_i$ with the original CP-table is:
- $0$ on $R$ for all $i$ (if $A = DV$, since $R$ is unbribable under $DV$ and $r'_i = 1$);
- $z'_c$ and $x'_{c, u}$ for $v_c$; $1 - z'_{w_j}$ and $1 - x'_{w_j, u}$ for $w_j$ (since $Z, X_u$ depend on nothing or fixed $R = 1$);
- $1 - y'_{w_j, r}$ for $w_j$ (since $Y_r$ in $w_j$ depends on nothing or fixed $R = 1$);
- $d_{c, r} := \mathbf{1}\big[y'_{c, r} \ne (x'_{c, a_r} \land x'_{c, b_r})\big]$ for $v_c$ (since $T_{v_c, Y_r}(a, b) = a \land b$).

Hence:
$$\mathrm{Cost} = \Big(\sum_{c=1}^3 z'_c + \sum_{j=1}^2 (1 - z'_{w_j})\Big) 2^{N+M} + \sum_{u=1}^N \Big(\sum_{c=1}^3 x'_{c, u} + \sum_{j=1}^2 (1 - x'_{w_j, u})\Big) 2^{N+M-u} + \sum_{r=1}^M \Big(\sum_{c=1}^3 d_{c, r} + \sum_{j=1}^2 (1 - y'_{w_j, r})\Big) 2^{M-r}.$$
By the exact same majority inequality $\sum_{c=1}^3 x'_{c, u} \ge 1 + \sum_{j=1}^2 (1 - x'_{w_j, u}) \ge 1$ on every $X_u$, we have $\mathrm{Cost} \ge \sum_{u=1}^N 2^{N+M-u} = \beta$. Since $\mathrm{Cost} \le \beta$, **every** inequality is an equality:
- $x'_{w_j, u} = 1$ for all $j, u$;
- $\sum_{c=1}^3 x'_{c, u} = 1$ for all $u$ (giving a unique $c(u) \in \{1, 2, 3\}$ with $x'_{c(u), u} = 1$);
- $y'_{w_j, r} = 1$ for all $j, r$ (so $w_1$ and $w_2$ both vote $1$ on $Y_r$ in $SM$);
- $d_{c, r} = 0$ for all $c, r$, i.e., $y'_{c, r} = x'_{c, a_r} \land x'_{c, b_r}$.

If some edge $e_r = \{a_r, b_r\} \in E$ had $c(a_r) = c(b_r) = c^*$, then $x'_{c^*, a_r} = x'_{c^*, b_r} = 1$, forcing $y'_{c^*, r} = 1$. Hence voter $v_{c^*}$'s new CP-table entry for $Y_r$ at $(X_{a_r}, X_{b_r}) = (1, 1)$ equals $1$, so $v_{c^*}$ joins $w_1$ and $w_2$ in voting $1$ on $Y_r$ in $SM$ ($3$ votes for $1$ vs. $2$ for $0$), contradicting that $p_{Y_r} = 0$ wins! Thus $c$ is a proper 3-coloring of $G$. $\square$

---

## 5. Theorem 3 — Polynomial-Time Algorithms under Convention 2 (`IV`, Both Positive and Negative)

> **Theorem 3.** Under Convention 2, unweighted `$(SM, IV, C_{\mathrm{dist}})\text{-Bribery}$` and `$(SM, IV, C_{\mathrm{dist}})\text{-negative-Bribery}$` are in **`P`** (for arbitrary cost multipliers $Q[i] \in \mathbb{N}$, arbitrary compatible voter orderings $\pi_i$, and both unique-winner and co-winner models).

**Proof.** Let $I_i := \{j \in [m] : \mathrm{Pa}_i(X_j) = \emptyset\}$ be the independent issues of voter $v_i$, and $D_i := [m] \setminus I_i$ its dependent issues. Under action $IV$, a bribery chooses a subset $F_i \subseteq I_i$ to flip in each voter $v_i$ (leaving all CP-tables on $D_i$ unchanged).

**Exact additivity of cost.** By topological sweep along $\mathcal{O}$, the new top candidate $t'_i$ satisfies:
- for every $j \in I_i$, $(t'_i)_j = T_{i, j}() \oplus \mathbf{1}[j \in F_i]$, so its Convention-2 disagreement bit is $\mathbf{1}[j \in F_i]$;
- for every $j \in D_i$, $(t'_i)_j = T'_{i, j}(t'_i|_{\mathrm{Pa}_i(X_j)}) = T_{i, j}(t'_i|_{\mathrm{Pa}_i(X_j)})$ (since $T_{i, j}$ was not modified!), so its Convention-2 disagreement bit is $0$.

Hence voter $v_i$'s exact cost is the **additive** function
$$\mathrm{cost}_i(F_i) = \sum_{j \in F_i} c_{i, j}, \qquad \text{where } c_{i, j} := Q[i] \cdot 2^{m - \pi_i^{-1}(j)} \ge 0.$$
Notice $c_{i, j}$ has at most $m + \log_2(\|Q\|_\infty + 1)$ bits, polynomial in the input size.

Let $q := \lfloor n/2 \rfloor + 1$ (unique winner) or $q := \lceil n/2 \rceil$ (co-winner) be the required number of votes for $p_j$ on each issue $X_j$. For each $j \in [m]$, let $U_j := |\{i \in [n] : j \in D_i \text{ and } T_{i, j}(p|_{\mathrm{Pa}_i(X_j)}) = p_j\}|$ be the fixed (unbribable) votes for $p_j$ from dependent voters, and set $\tau_j := \max(0, q - U_j)$. If $\tau_j > |\{i : j \in I_i\}|$ for any $j$, output `NO`.

1. **Positive case (`$(SM, IV, C_{\mathrm{dist}})\text{-Bribery}$`).** For each issue $j \in [m]$, partition $\{i : j \in I_i\}$ into $A_j$ (already preferring $p_j$, cost $0$ to keep) and $B_j$ (preferring $\overline{p_j}$, cost $c_{i, j}$ to flip). If $|A_j| \ge \tau_j$, spend $0$ on issue $j$; otherwise sort $\{c_{i, j} : i \in B_j\}$ in ascending order and flip the $\tau_j - |A_j|$ cheapest voters. Because costs are additive and independent across issues $j$, summing these minima yields the exact optimal cost; compare against $\beta$ in $O(nm \log n + nm^2)$ time.

2. **Negative case (`$(SM, IV, C_{\mathrm{dist}})\text{-negative-Bribery}$`).** Call voter $v_i$ *vulnerable* if every $j \in D_i$ satisfies $T_{i, j}(p|_{\mathrm{Pa}_i(X_j)}) = p_j$. Let $A_i := \{j \in I_i : T_{i, j}() = p_j\}$ and $B_i := I_i \setminus A_i$. Since $T_{i, j}$ is unchanged for all $j \in D_i$, a modified CP-net $N'_i$ has $t'_i = p$ iff voter $v_i$ is vulnerable and prefers $p_j$ on every $j \in I_i$.
   Set binary decision variable $y_{i, j} \in \{0, 1\}$ ($j \in I_i$) to denote whether voter $v_i$ ends up preferring $p_j$ on issue $X_j$ (so $x_{i, j} = y_{i, j}$ for $j \in B_i$, and $x_{i, j} = 1 - y_{i, j}$ for $j \in A_i$). Then:
   - Total cost is $C_0 + \sum_{i=1}^n \sum_{j \in I_i} w_{i, j}\, y_{i, j}$, where $C_0 := \sum_{i=1}^n \sum_{j \in A_i} c_{i, j}$, $w_{i, j} := +c_{i, j}$ if $j \in B_i$, and $w_{i, j} := -c_{i, j}$ if $j \in A_i$.
   - Issue constraints: $\sum_{i : j \in I_i} y_{i, j} \ge \tau_j$ for every $j \in [m]$.
   - Negative-bribery constraints: for every vulnerable voter $v_i$ with $B_i \ne \emptyset$ (note: if $B_i = \emptyset$, then $t^*_i = p$ originally, so leaving $F_i = \emptyset$ is legal and flipping any $j \in A_i$ makes $t'_i \ne p$!), enforce $\sum_{j \in I_i} y_{i, j} \le |I_i| - 1$. (Set upper bound $u_i := |I_i| - 1$ if $v_i$ is vulnerable and $B_i \ne \emptyset$, and $u_i := |I_i|$ otherwise.)

   This is an exact **minimum-cost bipartite $b$-matching** (min-cost flow) problem on vertex set $\{s, t\} \cup \{v_1, \dots, v_n\} \cup \{X_1, \dots, X_m\}$:
   - Edge $(s, v_i)$ with capacity $u_i$ and cost $0$;
   - Edge $(v_i, X_j)$ for each $j \in I_i$ with capacity $1$ and cost $w_{i, j}$;
   - Parallel edges $(X_j, t)$: one mandatory edge of capacity $\tau_j$ and cost $-M_{\mathrm{big}}$, and one optional edge of capacity $|\{i : j \in I_i\}| - \tau_j$ and cost $0$, where $M_{\mathrm{big}} := 1 + 2 \sum_{i, j} c_{i, j}$ (strictly dominating the total range of all edge costs, including negative weights $-c_{i, j}$);
   - Direct bypass edge $(s, t)$ of capacity $\sum_i u_i$ and cost $0$ (so maximum flow always equals $\sum_i u_i$, and minimizing cost simultaneously saturates all mandatory edges whenever feasible!).

   By total unimodularity (integrality of minimum-cost flow), there exists an integral optimal flow, computable in polynomial time via standard strongly polynomial minimum-cost flow (Orlin 1993; since the edge costs $w_{i, j}$ have $O(m + \log(\|Q\|_\infty + 1))$ bits, cost-scaling algorithms also run in time polynomial in the input size). A feasible bribery of cost $\le \beta$ exists iff **all mandatory edges $(X_j, t)$ are saturated** in the optimal flow (which occurs whenever a feasible flow exists, since $M_{\mathrm{big}} = 1 + 2\sum_{i, j} c_{i, j}$ strictly dominates the total possible cost swing of all remaining edges) **and** $C_0 + F^* + M_{\mathrm{big}} \sum_{j=1}^m \tau_j \le \beta$. $\square$

*(Remark on the additive per-issue variant: If one instead interpreted $C_{\mathrm{dist}}$ as charging $\sum_{j \in F_i} Q[i] \cdot 2^{m - \pi_i^{-1}(j)}$ per flipped entry irrespective of $t'_i$, then the exact same Theorem 3 algorithms place all 6 cases — `IV`, `DV`, `IV+DV`, positive and negative — in `P`!)*

---

## 6. Verification Receipt

Ran `.venv/bin/python -B -W error -u targets/dorn-1410.5186-sm-cdist/verify.py` (exit code `0`, ~4s, exact `int` arithmetic, zero `float`):
- `Thms 1 & 2 (10 NP-c cells): 16 full 2^|allowed| BF + 40 graph-cell checks PASS` (exhaustive $2^{|\text{allowed}|}$ brute force on $K_2$ and $P_3$ across all 10 `NP`-complete cells, plus constructive + exact inequality gap verification on $K_2, P_3, K_3, C_4, K_4-e, K_4, C_5, W_4$; negative-bribery condition $t^*_i \ne p$ and $t'_i \ne p$ checked explicitly).
- `Thm 3 (Conv 2 IV, pos & neg, greedy + min-cost flow): 800 exact BF comparisons PASS` (200 random acyclic CP-net profiles $\times$ `{co-winner, unique-winner}` $\times$ `{positive, negative}`, including $Q[i] \in \{1, 2, 3\}$, random compatible $\pi_i$, and vulnerable voters with $B_i = \emptyset$ and $B_i \ne \emptyset$: 0 mismatches).
- `PASS`.

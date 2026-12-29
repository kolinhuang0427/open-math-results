# Proof: Unweighted Maximin `Frugal-bribery` is `NP`-Complete

## Target

From Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (Apr. 2015; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, `introduction.tex:L89`) and `conclusions.tex:L9`:

- **Row `Maximin`, column `Unweighted / Frugal-bribery`: `?`.**

Using the exact definitions from `1504.08248v3/prelims.tex:L25, L48–L61`:

- In an unweighted election $E$ over candidate set $\mathcal{C}$, $N_E(a, b)$ is the number of votes ranking $a \succ b$, $D_E(a, b) = N_E(a, b) - N_E(b, a)$, and the **Maximin score** of $x \in \mathcal{C}$ is
  $$S_E(x) := \min_{y \in \mathcal{C} \setminus \{x\}} D_E(x, y).$$
- A vote $\succ_i$ is **$p$-vulnerable** if $p \succ_i r(E)$, where $r(E)$ is the winner of $E$ (in our constructed truthful election $E$, a single candidate $w$ is the strict unique Maximin winner, so $p$-vulnerability is identically $p \succ_i w$ under every winner/tie-breaking convention, including the variants mentioned in `prelims.tex:L9`).
- Given $(\mathcal{C}, E, p)$, **`Maximin-Frugal-bribery`** asks whether one can replace only $p$-vulnerable votes of $E$ with arbitrary linear orders in $\mathcal{L}(\mathcal{C})$ to obtain a profile $E'$ in which $p$ wins.

---

## Main Theorem

**Theorem 1.** *Unweighted `Maximin-Frugal-bribery` is `NP`-complete. This holds simultaneously under:*
1. *the **unique-winner** convention ($p$ must be the sole candidate maximizing $S_{E'}$),*
2. *the **co-winner** convention ($p$ must be among the candidates maximizing $S_{E'}$), and*
3. ***every** fixed lexicographic tie-breaking rule $\succ_t \in \mathcal{L}(\mathcal{C})$ (whether $p$ is placed last, first, or arbitrarily among the other candidates in $\succ_t$).*

*(In particular, membership in `NP` is immediate: a bribed profile $E'$ differing from $E$ only on $p$-vulnerable votes can be verified in polynomial time since Maximin scores and winners are computable in polynomial time.)*

---

## Proof of `NP`-Hardness

We give a polynomial-time many-one reduction from the **Directed Hamiltonian Cycle (`DHC`)** problem restricted to simple directed graphs $D = (V, A)$ with $\deg_D^-(v) \le 2$ and $\deg_D^+(v) \le 2$ for every $v \in V$, which is `NP`-complete by Plesník (*Information Processing Letters* **8**(4):199–201, Apr. 1979, `doi:10.1016/0020-0190(79)90023-1`).

### Step 1: Vertex splitting

Let $D = (V, A)$ be an instance of `DHC` with $\deg_D^-(v) \le 2$ and $\deg_D^+(v) \le 2$ for all $v \in V$. If $|V| < 7$, decide directly in $O(1)$ time whether $D$ has a directed Hamiltonian cycle and output a fixed YES-instance ($\mathcal{C} = \{p, a\}$, one vote $p \succ a$) or NO-instance ($\mathcal{C} = \{p, a\}$, one vote $a \succ p$).

Assume now that $|V| \ge 7$. Removing any self-loops does not change directed Hamiltonian cycles, so assume $D$ has no self-loops (and no parallel arcs). Define the split digraph $D' = (V', A')$ by
$$V' := \{v_{\mathrm{in}}, v_{\mathrm{out}} : v \in V\}, \qquad A' := \{(v_{\mathrm{in}}, v_{\mathrm{out}}) : v \in V\} \cup \{(u_{\mathrm{out}}, v_{\mathrm{in}}) : (u, v) \in A\}.$$

Let $n := |V'| = 2|V|$. We note four elementary properties:
1. $n$ is **even** and $n \ge 14$.
2. $D'$ has **no self-loops** and **no $2$-cycles** (every arc goes between an `in`-vertex and an `out`-vertex; a $2$-cycle would require both $(v_{\mathrm{in}}, v_{\mathrm{out}})$ and $(v_{\mathrm{out}}, v_{\mathrm{in}})$, hence a self-loop $(v, v) \in A$, impossible).
3. Every vertex of $D'$ has total degree at most $3$: $\deg_{D'}^-(v_{\mathrm{in}}) = \deg_D^-(v) \le 2$, $\deg_{D'}^+(v_{\mathrm{in}}) = 1$, $\deg_{D'}^-(v_{\mathrm{out}}) = 1$, and $\deg_{D'}^+(v_{\mathrm{out}}) = \deg_D^+(v) \le 2$.
4. **$D'$ has a directed Hamiltonian cycle iff $D$ does.** Indeed, $(v_1, \dots, v_k, v_1)$ in $D$ yields $(v_{1,\mathrm{in}}, v_{1,\mathrm{out}}, \dots, v_{k,\mathrm{in}}, v_{k,\mathrm{out}}, v_{1,\mathrm{in}})$ in $D'$. Conversely, in any directed Hamiltonian cycle of $D'$, each $v_{\mathrm{in}}$ has unique out-neighbor $v_{\mathrm{out}}$, so the arcs $(v_{\mathrm{in}}, v_{\mathrm{out}})$ must alternate with arcs $(u_{\mathrm{out}}, v_{\mathrm{in}})$ where $(u, v) \in A$; contracting each $(v_{\mathrm{in}}, v_{\mathrm{out}})$ yields a directed Hamiltonian cycle of $D$.

If any vertex $v \in V'$ has $\deg_{D'}^-(v) = 0$ or $\deg_{D'}^+(v) = 0$, then $D'$ has no directed Hamiltonian cycle; output the fixed NO-instance. Henceforth assume $\deg_{D'}^-(v) \ge 1$ and $\deg_{D'}^+(v) \ge 1$ for all $v \in V'$.

### Step 2: Matching decomposition of $A'$

Because $D'$ has no self-loops and no $2$-cycles, its underlying undirected graph $G(D')$ is simple with maximum degree $\Delta(G(D')) \le 3$. Color the edges of $G(D')$ greedily: when coloring an edge $\{x, y\}$, at most $(\deg(x) - 1) + (\deg(y) - 1) \le 2 + 2 = 4$ incident edges are already colored, so at least one color in $\{1, 2, 3, 4, 5\}$ is available. Thus $A'$ is partitioned in $O(|A'|)$ time into $s \le 5$ pairwise disjoint directed matchings $A_1, \dots, A_s$ (no two arcs in the same $A_j$ share an endpoint).

### Step 3: Candidates, per-arc margins, and vote profile

Define the candidate set
$$\mathcal{C} := V' \cup \{p, w\}, \qquad |\mathcal{C}| = n + 2,$$
with distinguished candidate $p$ and initial winner $w$. Set the vote counts
$$n_0 := 2n + 2, \qquad \ell := n.$$
For each $v \in V'$, define a target margin $\alpha_v \in \{4, 6\}$ depending on the winner convention:
- **Co-winner convention:** $\alpha_v := 4$ for all $v \in V'$.
- **Unique-winner convention:** $\alpha_v := 6$ for all $v \in V'$.
- **Fixed lexicographic tie-breaking rule $\succ_t \in \mathcal{L}(\mathcal{C})$:** $\alpha_v := 4$ if $p \succ_t v$, and $\alpha_v := 6$ if $v \succ_t p$.

*(Equivalently, $\alpha_v = 4$ precisely when a tie $S_{E'}(v) = S_{E'}(p)$ is resolved in favor of $p$, and $\alpha_v = 6$ precisely when a tie $S_{E'}(v) = S_{E'}(p)$ prevents $p$ from winning.)*

**Matching-pair gadget.** Given any directed matching $B = \{(u_1, v_1), \dots, (u_r, v_r)\} \subseteq A'$ (possibly empty), let $Z = (z_1, \dots, z_q)$ list the unmatched vertices $V' \setminus \{u_1, v_1, \dots, u_r, v_r\}$ in any fixed order. Define a pair of votes:
$$\sigma_1(B) : u_1 \succ v_1 \succ u_2 \succ v_2 \succ \cdots \succ u_r \succ v_r \succ z_1 \succ \cdots \succ z_q \succ w \succ p,$$
$$\sigma_2(B) : z_q \succ \cdots \succ z_1 \succ u_r \succ v_r \succ \cdots \succ u_2 \succ v_2 \succ u_1 \succ v_1 \succ w \succ p.$$
Every pair $\{u_t, v_t\}$ keeps the order $u_t \succ v_t$ in both votes, contributing $+2$ to $D(u_t, v_t)$ and $-2$ to $D(v_t, u_t)$. Any two distinct vertices $x, y \in V'$ not paired in $B$ belong to different blocks among $\{u_1, v_1\}, \dots, \{u_r, v_r\}, \{z_1\}, \dots, \{z_q\}$; since $\sigma_2(B)$ reverses the block order of $\sigma_1(B)$, one vote ranks $x \succ y$ and the other ranks $y \succ x$, contributing $0$ to $D(x, y)$.

**Non-vulnerable subprofile $T$ ($|T| = n_0 = 2n + 2$).** Build an initial list $T_0$ of votes as follows:
1. For each matching $A_j$ ($j = 1, \dots, s$), add **two** copies of the pair $(\sigma_1(A_j), \sigma_2(A_j))$ ($4$ votes).
2. Let $A_j^+ := \{(u, v) \in A_j : \alpha_v = 6\}$. If $A_j^+ \ne \emptyset$, add **one** copy of the pair $(\sigma_1(A_j^+), \sigma_2(A_j^+))$ ($2$ votes).
3. Let $t_{\mathrm{used}} := |T_0|$. Then $t_{\mathrm{used}}$ is even and $t_{\mathrm{used}} \le 6s \le 30 \le 2n + 2 = n_0$ (since $n \ge 14$). Add $(n_0 - t_{\mathrm{used}})/2$ canceling pairs $(\sigma_1(\emptyset), \sigma_2(\emptyset))$ so that $|T_0| = n_0 = 2n + 2$.

Finally, obtain $T$ from $T_0$ by moving $w$ to the very top position ($w \succ \cdots \succ p$) in the first $n - 1$ votes of $T_0$, and leaving the remaining $n_0 - (n - 1) = n + 3$ votes unchanged (note $0 < n - 1 < n_0$ since $n \ge 14$).

Moving $w$ to the top does not change the relative order of any pair in $V' \times V'$, nor does it change $x \succ p$ for any $x \in V' \cup \{w\}$. Since $A_1, \dots, A_s$ partition $A'$ and $D'$ has no $2$-cycles, the exact pairwise margins in $T$ are:
- $D_T(u, v) = +\alpha_v$ and $D_T(v, u) = -\alpha_v$ for every $(u, v) \in A'$;
- $D_T(u, v) = 0$ for all distinct $u, v \in V'$ with $(u, v) \notin A'$ and $(v, u) \notin A'$;
- $D_T(w, v) = (n - 1) - (n + 3) = -4$ and $D_T(v, w) = +4$ for every $v \in V'$;
- $D_T(w, p) = D_T(v, p) = n_0 = 2n + 2$ for every $v \in V'$.

**Vulnerable subprofile $M$ ($|M| = \ell = n$).** Fix an arbitrary linear order $\pi$ over $V'$ and let $\pi^{\mathrm{rev}}$ be its reverse. Since $n$ is even, let $M$ consist of $n/2$ copies of $(p \succ w \succ \pi)$ and $n/2$ copies of $(p \succ w \succ \pi^{\mathrm{rev}})$. Then $D_M(p, x) = +n$ for all $x \in V' \cup \{w\}$, $D_M(w, v) = +n$ for all $v \in V'$, and $D_M(u, v) = 0$ for all distinct $u, v \in V'$.

Output the election $E := T \cup M$ (with $n + 2$ candidates and $3n + 2$ votes) and distinguished candidate $p$.

---

### Step 4: Initial winner and exact $p$-vulnerable votes

In $E = T \cup M$:
- $D_E(w, v) = -4 + n = n - 4$ for all $v \in V'$, and $D_E(w, p) = (2n + 2) - n = n + 2$. Hence
  $$S_E(w) = \min(n - 4, n + 2) = n - 4 \ge 10 \qquad (\text{since } n \ge 14).$$
- $S_E(p) \le D_E(p, w) = -(2n + 2) + n = -n - 2 \le -16 < S_E(w)$.
- For every $v \in V'$, since $\deg_{D'}^-(v) \ge 1$, pick $(u, v) \in A'$. Then
  $$S_E(v) \le D_E(v, u) = D_T(v, u) + D_M(v, u) = -\alpha_v + 0 = -\alpha_v \le -4 < 10 \le S_E(w).$$

Thus **$w$ is the strict unique Maximin winner of $E$** under every winner/tie-breaking convention. Every vote in $T$ satisfies $w \succ p$ (not $p$-vulnerable), and every vote in $M$ satisfies $p \succ w$ ($p$-vulnerable). Therefore the valid bribed profiles are precisely $E' = T \cup M'$ where $M'$ ranges over all $n$-tuples of linear orders in $\mathcal{L}(\mathcal{C})$. (Replacing a subset of $M$ is a special case obtained by keeping the unbribed votes unchanged.)

---

### Step 5: Correctness

#### ($\Longrightarrow$) Hamiltonian cycle implies YES-instance

Suppose $D'$ has a directed Hamiltonian cycle $(v_1, v_2, \dots, v_n, v_1)$ (indices taken modulo $n$, so $v_0 = v_n$ and $(v_{i-1}, v_i) \in A'$ for all $i \in [n]$). For each $r \in [n]$, define
$$m'_r := \bigl(p \succ v_r \succ v_{r+1} \succ \cdots \succ v_{r-1} \succ w\bigr),$$
and set $M' := (m'_1, \dots, m'_n)$ and $E' := T \cup M'$.

- **Score of $p$:** Every vote in $M'$ ranks $p$ first, so $D_{M'}(p, x) = +n$ and hence $D_{E'}(p, x) = -(2n + 2) + n = -n - 2$ for every $x \in \mathcal{C} \setminus \{p\}$. Thus $S_{E'}(p) = -n - 2$.
- **Score of $w$:** Every vote in $M'$ ranks $v_1 \succ w$, so $D_{M'}(w, v_1) = -n$, and hence
  $$S_{E'}(w) \le D_{E'}(w, v_1) = -4 - n = -n - 4 < -n - 2 = S_{E'}(p).$$
- **Score of each $v_i \in V'$:** In $m'_r$, we have $v_i \succ v_{i-1}$ if and only if $r = i$ (when $v_i$ appears first among $V'$ and $v_{i-1}$ appears last among $V'$; in all other $n - 1$ votes, $v_{i-1}$ immediately precedes $v_i$). Thus $N_{M'}(v_i, v_{i-1}) = 1$, giving $D_{M'}(v_i, v_{i-1}) = 1 - (n - 1) = 2 - n$. Since $(v_{i-1}, v_i) \in A'$, $D_T(v_i, v_{i-1}) = -\alpha_{v_i}$, so
  $$S_{E'}(v_i) \le D_{E'}(v_i, v_{i-1}) = -\alpha_{v_i} + 2 - n = \begin{cases} -n - 2 = S_{E'}(p) & \text{if } \alpha_{v_i} = 4, \\ -n - 4 < S_{E'}(p) & \text{if } \alpha_{v_i} = 6. \end{cases}$$

By our choice of $\alpha_{v_i}$:
- under the **co-winner** convention ($\alpha_{v_i} = 4$), $S_{E'}(v_i) \le S_{E'}(p)$ for all $v_i$ and $S_{E'}(w) < S_{E'}(p)$, so $p$ is a Maximin winner;
- under the **unique-winner** convention ($\alpha_{v_i} = 6$), $S_{E'}(x) < S_{E'}(p)$ for all $x \in \mathcal{C} \setminus \{p\}$, so $p$ is the strict unique Maximin winner;
- under **fixed lexicographic tie-breaking $\succ_t$**, every $v_i$ either has $S_{E'}(v_i) < S_{E'}(p)$ (when $v_i \succ_t p$) or satisfies $S_{E'}(v_i) \le S_{E'}(p)$ and $p \succ_t v_i$ (when $p \succ_t v_i$), and $S_{E'}(w) < S_{E'}(p)$, so $r(E') = p$.

#### ($\Longleftarrow$) YES-instance implies Hamiltonian cycle

Conversely, suppose there exists an $n$-vote profile $M' \in \mathcal{L}(\mathcal{C})^n$ such that $p$ wins $E' = T \cup M'$.

Since $D_{M'}(p, w) \le n$, we have
$$S_{E'}(p) \le D_{E'}(p, w) = -(2n + 2) + D_{M'}(p, w) \le -n - 2.$$

Fix any $v \in V'$. Because $p$ wins $E'$, we must have $S_{E'}(v) \le S_{E'}(p) \le -n - 2$ when $\alpha_v = 4$, and $S_{E'}(v) < S_{E'}(p) \le -n - 2$ when $\alpha_v = 6$. Thus there exists $u_v \in \mathcal{C} \setminus \{v\}$ such that
$$D_{E'}(v, u_v) \le -n - 2 \;\; (\text{if } \alpha_v = 4), \qquad D_{E'}(v, u_v) < -n - 2 \;\; (\text{if } \alpha_v = 6).$$

We rule out all candidates except in-neighbors of $v$ in $D'$:
- If $u_v = w$: $D_{E'}(v, w) = D_T(v, w) + D_{M'}(v, w) \ge 4 - n > -n - 2$, impossible.
- If $u_v = p$: $D_{E'}(v, p) = D_T(v, p) + D_{M'}(v, p) \ge (2n + 2) - n = n + 2 > -n - 2$, impossible.
- If $u_v \in V' \setminus \{v\}$ and $(u_v, v) \notin A'$: then $D_T(v, u_v) \in \{0, \alpha_{u_v}\}$, so $D_T(v, u_v) \ge 0$, and hence $D_{E'}(v, u_v) \ge 0 - n = -n > -n - 2$, impossible.

Therefore $(u_v, v) \in A'$, so $D_T(v, u_v) = -\alpha_v$. Substituting $D_{M'}(v, u_v) = 2 N_{M'}(v, u_v) - n$:
- If $\alpha_v = 4$: $-4 + 2 N_{M'}(v, u_v) - n \le -n - 2 \implies 2 N_{M'}(v, u_v) \le 2 \implies N_{M'}(v, u_v) \le 1$.
- If $\alpha_v = 6$: $-6 + 2 N_{M'}(v, u_v) - n < -n - 2 \implies 2 N_{M'}(v, u_v) < 4 \implies N_{M'}(v, u_v) \le 1$ (as $N_{M'}(v, u_v)$ is an integer).

Thus in **both** cases, $(u_v, v) \in A'$ and $N_{M'}(v, u_v) \le 1$ for every $v \in V'$.

Consider the spanning subgraph $F := (V', \{(u_v, v) : v \in V'\}) \subseteq D'$. Every vertex of $F$ has in-degree exactly $1$. Starting from an arbitrary vertex $y_0 \in V'$ and stepping backward via $y_{t+1} := u_{y_t}$, finiteness of $V'$ yields a first repetition $y_a = y_b$ with $0 \le a < b$. Setting $q := b - a$ and $x_j := y_{b - j}$ for $j = 1, \dots, q$ produces a simple directed cycle $K = (x_1, x_2, \dots, x_q, x_1)$ in $F \subseteq D'$ with $x_{j-1} = u_{x_j}$ (indices modulo $q$, $x_0 = x_q$). Clearly $3 \le q \le |V'| = n$ (since $D'$ has no self-loops and no $2$-cycles).

Now consider any vote $m' \in M'$. Since $m'$ is a strict linear order on $\mathcal{C}$, it cannot satisfy $x_1 \succ_{m'} x_2 \succ_{m'} \cdots \succ_{m'} x_q \succ_{m'} x_1$ (by transitivity, that would imply $x_1 \succ_{m'} x_1$). Hence every vote $m' \in M'$ satisfies $x_j \succ_{m'} x_{j-1}$ for at least one $j \in [q]$. Double-counting gives
$$n = |M'| \le \sum_{m' \in M'} \bigl|\{j \in [q] : x_j \succ_{m'} x_{j-1}\}\bigr| = \sum_{j=1}^q N_{M'}(x_j, x_{j-1}) = \sum_{j=1}^q N_{M'}(x_j, u_{x_j}) \le \sum_{j=1}^q 1 = q \le n.$$

Hence $q = n$. Since $x_1, \dots, x_n$ are pairwise distinct vertices of $V'$ and $|V'| = n$, $K$ is a directed Hamiltonian cycle of $D'$. By Step 1, $D$ has a directed Hamiltonian cycle.

---

### Step 6: Polynomial time

The graph $D'$ has $n = 2|V|$ vertices and $|A'| = |V| + |A| \le 3|V|$ arcs. Greedy $5$-edge-coloring runs in $O(|V|)$ time. The output election $E$ has $n + 2 = O(|V|)$ candidates and $3n + 2 = O(|V|)$ votes, each of length $n + 2$, constructed in $O(|V|^2)$ time. $\square$

# Proof: 3-Candidate Weighted Borda `CCAV-MF` Is $\Pi_2^p$-Complete

## Target Statement

From Zack Fitzsimmons, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"Control in the Presence of Manipulators: Cooperative and Competitive Cases"*, `arXiv:1308.0544v3` (v1: Aug 2, 2013; v3: Jun 8, 2017; expanded journal version in *Autonomous Agents and Multi-Agent Systems* **34**(2), Art. 52, 2020), Section *"Conclusions and Open Directions"* (lines 2716–2721):

> "For example, regarding 3-candidate weighted Borda elections, we have shown that CCAV-MF is NP-hard and coNP-hard, and although our upper-bound theorem is not explicitly about weighted cases, clearly this problem, for exactly the same reason as in our upper-bound theorem, is in $\mathrm{coNP}^{\mathrm{NP}}$. But precisely where within that range does it fall?"

---

## Theorem

**For 3-candidate weighted Borda elections (with positive binary-encoded integer weights), `CCAV-MF` is $\Pi_2^p$-complete ($\mathrm{coNP}^{\mathrm{NP}}$-complete) under deterministic polynomial-time many-one reductions ($\le_m^p$), in both the nonunique-winner model and the unique-winner model.**

Moreover, hardness already holds when:
- there are only $2$ registered non-manipulative voters,
- all unregistered voters (except optionally one dummy voter if strict $k < |U|$ is desired) have the identical ballot $a > p > b$,
- all voter weights are strictly positive integers encoded in binary, and
- manipulators are registered voters (matching `arXiv:1308.0544v3` line 2681).

---

## Proof

### Part 1: Membership in $\Pi_2^p = \mathrm{coNP}^{\mathrm{NP}}$

An instance $(C, V, W, U, p, k)$ with $C = \{p, a, b\}$ and positive binary-encoded integer weights belongs to `CCAV-MF` if and only if
$$\forall \pi \in \mathfrak{S}(C)^{|W|}\; \exists J \subseteq U:\; |J| \le k \text{ and } p \text{ is a winner of } (C, V \cup \pi(W) \cup J).$$
Since $|C| = 3$, $|\mathfrak{S}(C)| = 6$, each ballot assignment $\pi$ has length $O(|W|)$, each subset $J \subseteq U$ has length $|U|$, and computing the weighted Borda scores (with scoring vector $(2, 1, 0)$) and testing whether $\mathrm{sc}(p) \ge \max(\mathrm{sc}(a), \mathrm{sc}(b))$ (nonunique-winner model) or $\mathrm{sc}(p) > \max(\mathrm{sc}(a), \mathrm{sc}(b))$ (unique-winner model) takes deterministic polynomial time in the input bit-length (binary integer additions and comparisons). Thus `CCAV-MF` $\in \Pi_2^p = \mathrm{coNP}^{\mathrm{NP}}$.

*(Note: even if voter weights were passed as arbitrary nonnegative integers or abstention were permitted, the same $\forall\exists$ predicate decides membership in $\Pi_2^p$.)*

---

### Part 2: Lemma (Dominance of $p$-Last Manipulator Ballots)

For any vote of weight $w > 0$ over $C = \{p, a, b\}$ under Borda scoring $(2, 1, 0)$, record its contribution to the score-difference pair
$$\Delta(v) := \bigl(\mathrm{sc}_v(a) - \mathrm{sc}_v(p),\; \mathrm{sc}_v(b) - \mathrm{sc}_v(p)\bigr).$$
Evaluating all $6$ strict linear orders over $\{p, a, b\}$ yields:

| Ballot | Points $(p, a, b)$ | $\Delta(v) = (a-p,\, b-p)$ | Dominated by |
|---|---|---|---|
| $a > b > p$ | $(0, 2w, w)$ | $(+2w,\; +w)$ | — |
| $b > a > p$ | $(0, w, 2w)$ | $(+w,\; +2w)$ | — |
| $a > p > b$ | $(w, 2w, 0)$ | $(+w,\; -w)$ | $a > b > p$ |
| $b > p > a$ | $(w, 0, 2w)$ | $(-w,\; +w)$ | $b > a > p$ |
| $p > a > b$ | $(2w, w, 0)$ | $(-w,\; -2w)$ | $a > b > p$ |
| $p > b > a$ | $(2w, 0, w)$ | $(-2w,\; -w)$ | $b > a > p$ |

*(If abstention were allowed, it gives $(0, 0) \le (+2w, +w)$ and is likewise dominated by $a > b > p$.)*

**Lemma 1.** *Let $\mathcal{I} = (C, V, W, U, p, k)$ be any 3-candidate weighted Borda `CCAV-MF` instance (in either the nonunique-winner or unique-winner model). Then $\mathcal{I}$ is a YES-instance if and only if for every manipulator vote profile $\pi \in \{a > b > p,\; b > a > p\}^{|W|}$, there exists $J \subseteq U$ with $|J| \le k$ such that $p$ is a winner of $(C, V \cup \pi(W) \cup J)$.*

**Proof of Lemma 1.** The forward direction is immediate since $\{a > b > p, b > a > p\}^{|W|} \subseteq \mathfrak{S}(C)^{|W|}$. Conversely, suppose $\mathcal{I}$ is a NO-instance, so there exists $\pi \in \mathfrak{S}(C)^{|W|}$ such that for every $J \subseteq U$ with $|J| \le k$, $p$ fails to win $(C, V \cup \pi(W) \cup J)$ — i.e., $\max(D_a(\pi, J), D_b(\pi, J)) > 0$ (nonunique-winner) or $\ge 0$ (unique-winner), where $D_c := \mathrm{sc}(c) - \mathrm{sc}(p)$. Form $\pi' \in \{a > b > p, b > a > p\}^{|W|}$ by replacing each manipulator ballot in $\pi$ with the dominating $p$-last ballot from the table above (since $w > 0$, both coordinates of $\Delta(v)$ weakly increase — in fact strictly increase whenever a ballot is replaced). Then for every $J \subseteq U$ with $|J| \le k$, we have $D_a(\pi', J) \ge D_a(\pi, J)$ and $D_b(\pi', J) \ge D_b(\pi, J)$, so $\max(D_a(\pi', J), D_b(\pi', J))$ cannot decrease and $p$ still fails to win. $\square$

---

### Part 3: $\Pi_2^p$-Hardness via $\Pi_2$-3SAT $\le_m^p$ `∀∃`-Subset-Sum $\le_m^p$ 3-Candidate Weighted Borda `CCAV-MF`

Define the intermediate problem **`∀∃`-Subset-Sum**: given positive binary-encoded integers $w_1, \dots, w_m$, positive binary-encoded integers $u_1, \dots, u_r$, and a positive binary-encoded integer $T$, decide whether
$$\forall I \subseteq [m]\; \exists J \subseteq [r]:\; \sum_{i \in I} w_i + \sum_{j \in J} u_j = T.$$

#### Step 1: $\Pi_2$-3SAT $\le_m^p$ `∀∃`-Subset-Sum

Let $\Phi = \forall x_1 \dots x_n\; \exists y_1 \dots y_s\; \psi(x, y)$ be an instance of the standard $\Pi_2^p$-complete problem $\Pi_2$-3SAT (Stockmeyer 1976 / Wrathall 1976), where $\psi$ is a 3-CNF formula with clauses $C_1, \dots, C_C$.

First preprocess $\psi$ in polynomial time:
- Discard any tautological clause containing both a variable and its negation.
- Remove duplicate literals within each clause.
- If any clause is empty, output a fixed NO-instance (e.g., $m=1, r=1, w_1=1, u_1=1, T=3$).
- If no clauses remain, output a fixed YES-instance (e.g., $m=1, r=1, w_1=1, u_1=1, T=1$).
- Ensure $n \ge 1$ and $s \ge 1$ by adding dummy unused variables if needed (an unused variable does not alter the truth value of $\Phi$).

After preprocessing, we have $n \ge 1$, $s \ge 1$, $C \ge 1$, and each clause $C_c$ ($1 \le c \le C$) consists of $d_c \in \{1, 2, 3\}$ literals over $d_c$ **distinct** variables from $\{x_1, \dots, x_n, y_1, \dots, y_s\}$.

Use base $B := 10$ with $D := C + s + n$ digit positions indexed $0, 1, \dots, D - 1$ (place value $10^d$):
- Positions $0, \dots, C - 1$: one position $c - 1$ per clause $C_c$ ($1 \le c \le C$).
- Positions $C, \dots, C + s - 1$: one position $C + j - 1$ per existential variable $y_j$ ($1 \le j \le s$).
- Positions $C + s, \dots, C + s + n - 1$: one position $C + s + i - 1$ per universal variable $x_i$ ($1 \le i \le n$).

Define positive integers as sums of powers of $10$:
1. **Universal weights ($m = n$):** For each $i \in \{1, \dots, n\}$,
   $$w_i := 10^{C + s + i - 1} + \sum_{\substack{1 \le c \le C \\ x_i \in C_c}} 10^{c - 1}.$$
2. **Existential weights ($r = n + 2s + \sum_{c=1}^C (d_c - 1)$):**
   - For each $i \in \{1, \dots, n\}$, one complement element
     $$u_{i, 0} := 10^{C + s + i - 1} + \sum_{\substack{1 \le c \le C \\ \neg x_i \in C_c}} 10^{c - 1}.$$
   - For each $j \in \{1, \dots, s\}$, two truth-assignment elements
     $$u_{j, 1} := 10^{C + j - 1} + \sum_{\substack{1 \le c \le C \\ y_j \in C_c}} 10^{c - 1}, \qquad u_{j, 0} := 10^{C + j - 1} + \sum_{\substack{1 \le c \le C \\ \neg y_j \in C_c}} 10^{c - 1}.$$
   - For each $c \in \{1, \dots, C\}$, $d_c - 1$ slack elements (zero if $d_c = 1$), each equal to
     $$s_{c, t} := 10^{c - 1} \qquad (1 \le t \le d_c - 1).$$
   Let $u_1, \dots, u_r$ list all these elements (as a multiset/indexed family, since multiple slack elements for the same clause share value $10^{c-1}$).
3. **Target:**
   $$T := \sum_{i=1}^{n} 10^{C + s + i - 1} + \sum_{j=1}^{s} 10^{C + j - 1} + \sum_{c=1}^{C} d_c \cdot 10^{c - 1}.$$

Every $w_i$, $u_\ell$, and $T$ is strictly positive, bounded by $10^D$, and computable in deterministic polynomial time (binary encoding length $O(D)$ per number, total instance size $O(D(n + s + C))$).

**No-carry verification:** Consider **any** subsets $I \subseteq [n]$ and $J \subseteq [r]$ (represented as choosing $J_x \subseteq [n]$ among $\{u_{i,0}\}$, choosing $J_{y,1}, J_{y,0} \subseteq [s]$ among $\{u_{j,1}\}, \{u_{j,0}\}$, and choosing $t_c \in \{0, \dots, d_c - 1\}$ slack elements for each clause $c$). The sum of all digits contributed at each position $d$ satisfies:
- At $x_i$-position $C + s + i - 1$: $\mathbf{1}[i \in I] + \mathbf{1}[i \in J_x] \le 1 + 1 = 2 < 10$.
- At $y_j$-position $C + j - 1$: $\mathbf{1}[j \in J_{y,1}] + \mathbf{1}[j \in J_{y,0}] \le 1 + 1 = 2 < 10$.
- At clause position $c - 1$: each variable in $C_c$ appears in exactly one polarity, contributing at most $1$ to this digit (if it is an $x_i$ with $x_i \in C_c$, only $w_i$ contributes; if $\neg x_i \in C_c$, only $u_{i,0}$ contributes; if $y_j \in C_c$, only $u_{j,1}$ contributes; if $\neg y_j \in C_c$, only $u_{j,0}$ contributes), and the slack elements contribute $t_c \le d_c - 1$. Thus the total digit sum is at most $d_c + (d_c - 1) = 2d_c - 1 \le 5 < 10$.

Because every target digit lies in $\{1, 2, 3\} \subset \{0, \dots, 9\}$ and no column sum can reach $10$, **no carry occurs at any digit position** under any $(I, J)$. By uniqueness of base-$10$ expansion, $\sum_{i \in I} w_i + \sum_{\ell \in J} u_\ell = T$ holds if and only if **every** digit matches its target digit:
1. For every $i \in [n]$: $\mathbf{1}[i \in I] + \mathbf{1}[i \in J_x] = 1$, i.e., $i \in J_x \iff i \notin I$. Setting $x_i := \mathbf{1}[i \in I]$ defines a bijection between subsets $I \subseteq [n]$ and assignments $x \in \{0, 1\}^n$, and forces $u_{i, 0}$ to be selected iff $x_i = 0$ (so the pair $(w_i, u_{i,0})$ contributes $+1$ to clause $c$ iff the $x_i$-literal in $C_c$ is satisfied by $x$).
2. For every $j \in [s]$: $\mathbf{1}[j \in J_{y,1}] + \mathbf{1}[j \in J_{y,0}] = 1$, forcing $J$ to pick exactly one of $u_{j,1}$ or $u_{j,0}$. Setting $y_j := \mathbf{1}[j \in J_{y,1}]$ defines a bijection between valid $(J_{y,1}, J_{y,0})$ choices and assignments $y \in \{0, 1\}^s$, contributing $+1$ to clause $c$ iff the $y_j$-literal in $C_c$ is satisfied by $y$.
3. For every $c \in [C]$: $\mathrm{sat}_c(x, y) + t_c = d_c$, where $\mathrm{sat}_c(x, y) \in \{0, \dots, d_c\}$ is the number of literals in $C_c$ satisfied by $(x, y)$ and $t_c \in \{0, \dots, d_c - 1\}$. Such a $t_c$ exists if and only if $d_c - \mathrm{sat}_c(x, y) \in \{0, \dots, d_c - 1\}$, i.e., $\mathrm{sat}_c(x, y) \ge 1$ (clause $C_c$ is satisfied by $(x, y)$).

Therefore, for every $I \subseteq [n]$ (corresponding to $x \in \{0, 1\}^n$), there exists $J \subseteq [r]$ with $\sum_{i \in I} w_i + \sum_{\ell \in J} u_\ell = T$ if and only if there exists $y \in \{0, 1\}^s$ such that $\psi(x, y) = 1$. Hence $\Phi$ is true iff $(w, u, T)$ is a YES-instance of `∀∃`-Subset-Sum.

---

#### Step 2: `∀∃`-Subset-Sum $\le_m^p$ 3-Candidate Weighted Borda `CCAV-MF`

Given any `∀∃`-Subset-Sum instance $(w_1, \dots, w_m;\; u_1, \dots, u_r;\; T)$ with all integers strictly positive, let $W_M := \sum_{i=1}^m w_i > 0$. Construct an election $(C, V, W, U, p, k)$ with $C = \{p, a, b\}$, addition limit $k := r$, and positive binary-encoded weights as follows.

**Case A: Nonunique-winner model (default model of `arXiv:1308.0544v3` line 1269).**
- **Registered non-manipulators ($V$, 2 voters):**
  - $v_1$: weight $2W_M$, ballot $p > a > b$ (scores $(p, a, b) = (4W_M,\, 2W_M,\, 0)$).
  - $v_2$: weight $2T$, ballot $b > p > a$ (scores $(p, a, b) = (2T,\, 0,\, 4T)$).
- **Registered manipulators ($W$, $m$ voters):** weights $2w_1, \dots, 2w_m$.
- **Unregistered voters ($U$, $r$ voters):** weights $2u_1, \dots, 2u_r$, **all** with ballot $a > p > b$.

By Lemma 1, it suffices to consider manipulator profiles $\pi \in \{a > b > p, b > a > p\}^m$. Identify each such $\pi$ with the subset $I = \{i \in [m] : \pi(i) = (a > b > p)\} \subseteq [m]$, and let $X := \sum_{i \in I} w_i$. For any subset $J \subseteq U$ (necessarily satisfying $|J| \le r = k$), let $Y := \sum_{j \in J} u_j$. Computing the exact Borda scores:
- Manipulators contribute:
  - $p$: $0$,
  - $a$: $2 \cdot (2X) + 1 \cdot 2(W_M - X) = 2W_M + 2X$,
  - $b$: $1 \cdot (2X) + 2 \cdot 2(W_M - X) = 4W_M - 2X$.
- Unregistered voters $J$ (all $a > p > b$) contribute:
  - $p$: $1 \cdot (2Y) = 2Y$,
  - $a$: $2 \cdot (2Y) = 4Y$,
  - $b$: $0$.
- **Total scores:**
  $$\mathrm{sc}(p) = 4W_M + 2T + 2Y, \qquad \mathrm{sc}(a) = 4W_M + 2X + 4Y, \qquad \mathrm{sc}(b) = 4W_M + 4T - 2X.$$
- **Score differences:**
  $$\mathrm{sc}(a) - \mathrm{sc}(p) = 2(X + Y - T), \qquad \mathrm{sc}(b) - \mathrm{sc}(p) = 2(T - X - Y).$$

Therefore $p$ is a (nonunique) winner ($\mathrm{sc}(p) \ge \mathrm{sc}(a)$ and $\mathrm{sc}(p) \ge \mathrm{sc}(b)$) if and only if
$$2(X + Y - T) \le 0 \quad \text{and} \quad 2(T - X - Y) \le 0 \iff X + Y = T.$$
Hence by Lemma 1, the constructed election is a YES-instance of nonunique-winner 3-candidate weighted Borda `CCAV-MF` if and only if $\forall I \subseteq [m]\, \exists J \subseteq [r]: \sum_{i \in I} w_i + \sum_{j \in J} u_j = T$.

**Case B: Unique-winner model.**
Scale every weight above by $2$ (i.e., factor $4$ instead of $2$) and add $+1$ to the weight of $v_1$:
- $v_1$: weight $4W_M + 1$, ballot $p > a > b$ (scores $(p, a, b) = (8W_M + 2,\, 4W_M + 1,\, 0)$).
- $v_2$: weight $4T$, ballot $b > p > a$ (scores $(p, a, b) = (4T,\, 0,\, 8T)$).
- Manipulators $W$: weights $4w_1, \dots, 4w_m$.
- Unregistered $U$: weights $4u_1, \dots, 4u_r$, all with ballot $a > p > b$.
- Addition limit: $k = r$.

The exact total scores for $I \subseteq [m]$ ($X = \sum_{i \in I} w_i$) and $J \subseteq U$ ($Y = \sum_{j \in J} u_j$) are:
$$\mathrm{sc}(p) = 8W_M + 4T + 4Y + 2, \qquad \mathrm{sc}(a) = 8W_M + 4X + 8Y + 1, \qquad \mathrm{sc}(b) = 8W_M + 8T - 4X.$$
Hence:
$$\mathrm{sc}(a) - \mathrm{sc}(p) = 4(X + Y - T) - 1, \qquad \mathrm{sc}(b) - \mathrm{sc}(p) = 4(T - X - Y) - 2.$$
Since $X + Y - T \in \mathbb{Z}$, we have $4(X + Y - T) - 1 < 0 \iff X + Y - T \le 0$ and $4(T - X - Y) - 2 < 0 \iff T - X - Y \le 0$. Thus $p$ is the **unique** winner ($\mathrm{sc}(p) > \mathrm{sc}(a)$ and $\mathrm{sc}(p) > \mathrm{sc}(b)$) if and only if $X + Y = T$. Applying Lemma 1 completes the proof for the unique-winner model.

**Remark (strict $k < |U|$).** If a convention requires $k < |U|$, append one dummy unregistered voter $v_{\mathrm{dum}}$ with ballot $a > b > p$ and weight $8\bigl(W_M + \sum_{j=1}^r u_j + T + 1\bigr)$ while keeping $k = r$. Adding $v_{\mathrm{dum}}$ increases $\mathrm{sc}(a) - \mathrm{sc}(p)$ by $16\bigl(W_M + \sum_{j=1}^r u_j + T + 1\bigr)$. By contrast, for **every** manipulator profile $\pi \in \mathfrak{S}(C)^m$ (even non-$p$-last profiles such as all $p > b > a$, where each manipulator contributes $+2w$ to $p - a$) and every $J \subseteq U$ of the original voters, we have $\mathrm{sc}(p) - \mathrm{sc}(a) \le (4W_M + 1) + 4T + 8W_M = 12W_M + 4T + 1$ in Case B (and $\le 6W_M + 2T$ in Case A). Since $16(W_M + \sum u_j + T + 1) > 12W_M + 4T + 1$, adding $v_{\mathrm{dum}}$ always makes $\mathrm{sc}(a) > \mathrm{sc}(p)$, so no winning $J$ ever includes $v_{\mathrm{dum}}$, leaving the YES/NO answer unchanged in both winner models.

Combining Part 1 and Part 3 (Steps 1–2), 3-candidate weighted Borda `CCAV-MF` is $\Pi_2^p$-complete under $\le_m^p$ in both winner models. $\square$

---

## Scope & Caveats

- Completely answers the exact open question in `arXiv:1308.0544v3` lines 2716–2721 (for the paper's exact binary-weighted model, matching Theorem `t:borda-surprise`'s `Partition` reduction).
- Does **not** address the *unweighted* case (where weights are unary / bounded by $\mathrm{poly}(n)$) or the separate open direction in lines 2721–2727 concerning Llull, Copeland, fallback, sincere-preference approval, and Schulze elections.
- Note that the proof is completely self-contained and relies only on the classical $\Pi_2^p$-completeness of $\Pi_2$-3SAT (Stockmeyer 1976 / Wrathall 1976).

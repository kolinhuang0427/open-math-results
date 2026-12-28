# Constructive Microbribery in $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ is $\mathsf{NP}$-Complete for All Rational $0 < \alpha < 1$

## Main Results

Fix a rational parameter $\alpha = s/t \in (0, 1)$ with integers $1 \le s < t$ and $\gcd(s, t) = 1$. In $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ constructive microbribery (Faliszewski, Hemaspaandra, Hemaspaandra, and Rothe, *JAIR* **35** (2009), 275–341, Section 3.2, pp. 296–306), an instance is a tuple $(C, V, p, k)$ consisting of a finite candidate set $C$, a finite collection $V$ of voters represented individually by complete strict antisymmetric preference tables over $C$ (allowing intransitive preferences), a distinguished candidate $p \in C$, and a nonnegative integer budget $k$. A single *microbribe* flips one pairwise preference entry of one voter (from $u > v$ to $v > u$) at unit cost; multiple flips in the same voter's table are charged separately. For each $c \in C$,
$$\mathrm{vs}_E(c, d) = |\{v \in V : v \text{ prefers } c \text{ to } d\}| - |\{v \in V : v \text{ prefers } d \text{ to } c\}|,$$
$$\mathrm{score}^\alpha_E(c) = |\{d \in C \setminus \{c\} : \mathrm{vs}_E(c, d) > 0\}| + \alpha \, |\{d \in C \setminus \{c\} : \mathrm{vs}_E(c, d) = 0\}|.$$

- **Theorem 1 (Nonunique-winner model, all rational $0 < \alpha < 1$).** For every fixed rational $\alpha = s/t \in (0, 1)$, deciding whether at most $k$ microbribes ensure $\mathrm{score}^\alpha_{E'}(p) \ge \mathrm{score}^\alpha_{E'}(c)$ for all $c \in C$ is $\mathsf{NP}$-complete, even when restricted to elections with an even number of voters.
- **Corollary 2 (Unique-winner model, all rational $0 < \alpha \le 1/2$).** For every fixed rational $\alpha = s/t \in (0, 1/2]$, deciding whether at most $k$ microbribes ensure $\mathrm{score}^\alpha_{E'}(p) > \mathrm{score}^\alpha_{E'}(c)$ for all $c \in C \setminus \{p\}$ is $\mathsf{NP}$-complete, even when restricted to elections with an even number of voters.

*(Remark on scope: $\alpha = s/t$ is fixed per system $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$, matching Section 2.1 and Theorems 3.7, 3.10, and 4.1 of JAIR 35. The reduction runs in time polynomial in the input formula size and $t$. The unique-winner case for $1/2 < \alpha < 1$ is not claimed here; see Remark 6. For an odd number of voters, ties cannot occur and Lemma 3.11 [p. 301; written Theorem 3.11 on p. 305] of JAIR 35 gives a polynomial-time algorithm for all rational $0 \le \alpha \le 1$. Closely related prior art: Vaish, Misra, Agarwal, & Blum [*AAMAS 2016* / full version 2018, `doi:10.65109/xwgp7233`, Thms. 10 & 12, Footnote 15] prove `NP`-completeness of `Copeland^α-Manipulation` for all rational $\alpha \in (0, 1)$, implying `NP`-completeness of priced/restricted-voter microbribery with incomplete unbribable non-manipulators, not the unit-cost, all-voters-bribable, complete-table problem of JAIR 35 §3.2 pp. 296–297 & p. 306 settled here.)*

---

## 1. Membership in $\mathsf{NP}$

Given $(C, V, p, k)$, set $k' = \min\!\bigl(k,\, |V| \cdot \binom{|C|}{2}\bigr)$: no optimal microbribery flips the same voter's entry for the same unordered pair twice, so a yes-instance admits a witness consisting of a set of at most $k'$ triples $(v, \{u, w\}) \in V \times \binom{C}{2}$ to flip. This witness has size polynomial in $|(C, V)|$. Applying the flips, recomputing $\mathrm{vs}_{E'}(u, w)$ for every pair, and checking the exact integer-scaled inequality
$$t \cdot \mathrm{score}^\alpha_{E'}(p) = t \cdot |\{d \ne p : \mathrm{vs}_{E'}(p, d) > 0\}| + s \cdot |\{d \ne p : \mathrm{vs}_{E'}(p, d) = 0\}| \ge t \cdot \mathrm{score}^\alpha_{E'}(c)$$
(or strict $>$ in the unique-winner model) for every $c \in C \setminus \{p\}$ takes time polynomial in $|(C, V)|$ (and $\log t$, hence polynomial for fixed $\alpha$).

---

## 2. Preliminary: $(\le 2, \le 2)\text{-}\mathsf{SAT}$ is $\mathsf{NP}$-Complete

Define $(\le 2, \le 2)\text{-}\mathsf{SAT}$ to be the satisfiability problem for CNF formulas $\varphi$ with $n \ge 1$ variables $x_1, \dots, x_n$ and $m \ge 1$ clauses $C_1, \dots, C_m$ such that:
1. every clause contains $2$ or $3$ literals over *distinct* variables, and
2. every variable appears at most $2$ times positively and at most $2$ times negatively.

**Lemma 2.1.** $(\le 2, \le 2)\text{-}\mathsf{SAT}$ is $\mathsf{NP}$-complete.

*Proof.* Membership in $\mathsf{NP}$ is immediate. Reduce from $\mathsf{3\text{-}SAT}$: given a nontrivial $\mathsf{3\text{-}SAT}$ formula $\psi$ with clauses of size $3$ (each clause consisting of $3$ literal occurrences; assume every variable occurs at least once, otherwise delete unused variables), let $d_i \ge 1$ be the total number of literal occurrences of variable $z_i$ in $\psi$.
- If $d_i = 1$, replace that single occurrence by a fresh variable $y_{i,1}$ (it occurs once total, so $\le 2$ positively and $\le 2$ negatively).
- If $d_i \ge 2$, introduce $d_i$ distinct fresh variables $y_{i,1}, \dots, y_{i,d_i}$, replace the $r$-th occurrence of $z_i$ (resp. $\neg z_i$) by $y_{i,r}$ (resp. $\neg y_{i,r}$) for $r = 1, \dots, d_i$, and add the $d_i$ implication $2$-clauses $(\neg y_{i,r} \vee y_{i, r+1})$ for $r = 1, \dots, d_i$ (with $y_{i, d_i+1} := y_{i,1}$).

In the resulting formula $\varphi$:
- Each original $3$-clause becomes a clause of $3$ *distinct* fresh variables (even if $\psi$ had repeated occurrences of the same $z_i$ within one clause, distinct occurrences receive distinct $y_{i,r}$).
- Each added $2$-clause $(\neg y_{i,r} \vee y_{i,r+1})$ has $d_i \ge 2$, so $y_{i,r} \ne y_{i,r+1}$.
- For $d_i \ge 2$, each $y_{i,r}$ appears once positively (in $(\neg y_{i,r-1} \vee y_{i,r})$) and once negatively (in $(\neg y_{i,r} \vee y_{i,r+1})$) in the cycle clauses, plus once (either positively or negatively) in its original clause; hence at most $2$ positive and at most $2$ negative occurrences.
- The cycle clauses hold simultaneously iff $y_{i,1} = y_{i,2} = \dots = y_{i,d_i}$, so $\varphi$ is satisfiable iff $\psi$ is satisfiable.
- Size: $n = \sum_i d_i = 3M$ and $m \le M + \sum_i d_i = 4M$, where $M$ is the number of clauses in $\psi$ (note $n \ge 3$ and $m \ge 1$). $\square$

---

## 3. Graph and Election Realization Lemmas

**Lemma 3.1 (Circulant regular graphs).** Let $D \ge 1$ and $M \ge D + 1$ be integers such that $M D$ is even. Then there exists a simple $D$-regular undirected graph $G(M, D)$ on vertex set $\{0, 1, \dots, M - 1\}$, constructible in time $O(M D)$.

*Proof.* Connect each vertex $\ell \in \{0, \dots, M - 1\}$ to $(\ell \pm h) \bmod M$ for $h = 1, \dots, \lfloor D/2 \rfloor$; if $D$ is odd (so $M$ is even), also connect $\ell$ to $(\ell + M/2) \bmod M$. Because $M \ge D + 1$, we have $\lfloor D/2 \rfloor < M/2$, so all listed offsets in $\{1, \dots, M - 1\}$ are pairwise distinct and the relation is symmetric (since $-(M/2) \equiv M/2 \pmod M$ when $M$ is even). Hence there are no self-loops or parallel edges and every vertex has exact degree $D$. $\square$

**Lemma 3.2 (Realizing even margins with even irrational voter count).** Let $C$ be a finite set, let $K \ge 0$ be an integer, and let $\mu : C \times C \to 2\mathbb{Z}$ satisfy $\mu(u, u) = 0$, $\mu(u, v) = -\mu(v, u)$, and $|\mu(u, v)| \le 2K$ for all $u, v \in C$. Then in time $O(K |C|^2)$ one can construct a collection $V$ of $|V| = 2K$ voters with complete strict antisymmetric preference tables over $C$ such that $\mathrm{vs}_E(u, v) = \mu(u, v)$ for all $u, v \in C$.

*Proof.* Fix an arbitrary linear order on $C$. For each pair $\{u, v\}$ with $u$ preceding $v$, write $\mu(u, v) = 2h$ with $h \in \{-K, \dots, K\}$, and set $K + h \in \{0, \dots, 2K\}$ voters (say voters $1, \dots, K + h$) to prefer $u > v$ and the remaining $K - h$ voters (voters $K + h + 1, \dots, 2K$) to prefer $v > u$. Then $|V| = 2K$ is even, every voter has a complete strict antisymmetric table over $C$, and $\mathrm{vs}_E(u, v) = (K + h) - (K - h) = 2h = \mu(u, v)$. $\square$

Notice the exact microbribery cost of changing a head-to-head contest in $E = (C, V)$ when $\mathrm{vs}_E(u, v) = 2h \ge 0$ ($|V|$ even):
- **If $h = 0$ (initially a tie $u \sim v$):** keeping the tie costs $0$ and gives scores $(\alpha, \alpha)$; changing to $u > v$ costs $1$ and changes scores by $(+(1-\alpha), -\alpha)$; changing to $v > u$ costs $1$ and changes scores by $(-\alpha, +(1-\alpha))$.
- **If $h \ge 1$ (initially $u$ beats $v$ with margin $2h$):** keeping $u > v$ costs $0$ and gives $(1, 0)$; reaching a tie $u \sim v$ requires flipping $h$ voters from $u > v$ to $v > u$, costing $h$ and changing scores by $(-(1-\alpha), +\alpha)$; flipping to $v > u$ requires flipping $h + 1$ voters, costing $h + 1$ and changing scores by $(-1, +1)$.

In particular, if $\mathrm{vs}_E(u, v) = 2(k + 1)$ (a *locked* pair), modifying the outcome to a tie or flip costs at least $k + 1 > k$ and is therefore impossible under budget $k$.

---

## 4. Proof of Theorem 1 (Nonunique-Winner, All Rational $0 < \alpha < 1$)

Let $\varphi$ be an instance of $(\le 2, \le 2)\text{-}\mathsf{SAT}$ with variables $x_1, \dots, x_n$ ($n \ge 1$) and clauses $C_1, \dots, C_m$ ($m \ge 1$). Fix $\alpha = s/t \in (0, 1)$ with $1 \le s < t$ and $\gcd(s, t) = 1$.

### 4.1. Parameters and Core Candidate Set $S$

Define
$$d := 2m + 10, \qquad k := m + n(d + 1).$$
Note that $d > m + 1$ (so $2d > m + d + 1$) and $k \ge m + d + 1 > d$ (since $n \ge 1$).

Let
$$M_0 := \begin{cases} m(t - 1) & \text{if } 0 < \alpha \le 1/2, \\ m(t - 1) + 2n(t - 2) & \text{if } 1/2 < \alpha < 1. \end{cases}$$
(Note that when $1/2 < \alpha < 1$, we have $s/t > 1/2$, hence $t \ge 3$ and $t - 2 \ge 1$.) Choose the smallest integer $r \ge 0$ such that $M := M_0 + r$ satisfies $M \ge t$ and $M(t - 1)$ is even; note $0 \le r \le t$.

The *core candidate set* $S$ consists of the following pairwise disjoint groups:
- One distinguished candidate $p$.
- For each variable $i \in \{1, \dots, n\}$, three candidates $a_i, x_i^+, x_i^-$.
- For each clause $j \in \{1, \dots, m\}$, one candidate $C_j$.
- $r$ auxiliary parity/size candidates $u^*_1, \dots, u^*_r$.
- $M$ port dummy candidates $W = \{w_0, \dots, w_{M-1}\}$.

Set the integer baseline parameter
$$T := 2|S|^2 + 2s|S| + 20$$
(note $T$ is even and $T \ge 20$).

### 4.2. Tie Graph, Gadget Margins, and Target Scores

Define the set of *tie pairs* $E_{\mathrm{tie}}$ (all assigned target margin $\mu(u, v) = 0$):
1. Assign each $C_j$ exactly $t - 1$ incident tie pairs to distinct port dummies in $W$.
2. If $1/2 < \alpha < 1$, assign each $x_i^+$ and each $x_i^-$ exactly $t - 2$ incident tie pairs to distinct port dummies in $W$. (If $0 < \alpha \le 1/2$, $x_i^\pm$ have $0$ tie pairs.)
3. Assign each $u^*_q$ ($q = 1, \dots, r$) exactly $1$ incident tie pair to a distinct port dummy in $W$.
   These assignments use exactly $M_0 + r = M$ distinct port dummies, so **every** $w_\ell \in W$ receives exactly $1$ tie pair with a vertex in $S \setminus W$ (which we call its *external tie*).
4. Inside $W$, place the edges of the $(t - 1)$-regular simple graph $G(M, t - 1)$ from Lemma 3.1 (valid since $M \ge t = (t - 1) + 1$ and $M(t - 1)$ is even). Thus every $w_\ell \in W$ has exact total tie degree $1 + (t - 1) = t$.

Define the set of *gadget non-tie pairs* $E_{\mathrm{gad}}$ (all disjoint from $E_{\mathrm{tie}}$ and pairwise distinct because every clause has distinct variables, $a_i$ has no tie pairs, and all tie pairs touching $C_j$ or $x_i^\pm$ go to $W$):
1. For each $i \in \{1, \dots, n\}$: $\mu(a_i, x_i^+) = 2d$ and $\mu(a_i, x_i^-) = 2d$.
2. For each $j \in \{1, \dots, m\}$ and each literal $\ell \in C_j$:
   - if $\ell = x_i$, set $\mu(C_j, x_i^-) = 2$;
   - if $\ell = \neg x_i$, set $\mu(C_j, x_i^+) = 2$.

Every remaining unordered pair $\{u, v\} \subseteq S$ not in $E_{\mathrm{tie}} \cup E_{\mathrm{gad}}$ is a *locked* pair: fix an arbitrary linear order on $S$ and set $\mu(u, v) = 2(k + 1)$ if $u$ precedes $v$.

We prescribe the following desired initial score $\mathrm{target}(v) = \mathrm{target\_int}(v) + \alpha \cdot \deg_{\mathrm{tie}}(v)$ for each $v \in S$:

| Candidate $v \in S$ | $\deg_{\mathrm{tie}}(v)$ | $\mathrm{target\_int}(v)$ | Exact $\mathrm{target}(v)$ |
|---|---|---|---|
| $p$ | $0$ | $T$ | $T$ |
| $a_i$ | $0$ | $T + 1$ | $T + 1$ |
| $x_i^\pm$ ($0 < \alpha \le 1/2$) | $0$ | $T - 1$ | $T - 1$ |
| $x_i^\pm$ ($1/2 < \alpha < 1$) | $t - 2$ | $T - s$ | $(T - s) + (t - 2)\frac{s}{t} = T - 2\alpha$ |
| $C_j$ | $t - 1$ | $T + 1 - s$ | $(T + 1 - s) + (t - 1)\frac{s}{t} = T + 1 - \alpha$ |
| $u^*_q$ | $1$ | $T - 1$ | $T - 1 + \alpha$ |
| $w_\ell \in W$ | $t$ | $T - s$ | $(T - s) + t\frac{s}{t} = T$ |

### 4.3. Padding Set $F$ and Realizing Exact Scores

For each $v \in S$, let $w_S(v) = |\{u \in S \setminus \{v\} : \mu(v, u) > 0\}|$ be the number of strict wins of $v$ inside $S$. Clearly $0 \le w_S(v) \le |S| - 1$.

Introduce a set $F = \{f_0, f_1, \dots, f_{|F|-1}\}$ of $|F| := T + 2$ padding candidates (all pairs touching $F$ are *locked* with $|\mu| = 2(k + 1)$). For each $v \in S$, define
$$a_v := \mathrm{target\_int}(v) - w_S(v), \qquad b_v := |F| - a_v.$$
Since $\mathrm{target\_int}(v) \in [T - s, T + 1]$ and $0 \le w_S(v) \le |S| - 1$:
- $a_v \ge T - s - |S| + 1 = 2|S|^2 + (2s - 1)|S| - s + 21 > 0$;
- $a_v \le T + 1 < T + 2 = |F|$;
- $b_v = (T + 2) - \mathrm{target\_int}(v) + w_S(v) \le (T + 2) - (T - s) + (|S| - 1) = |S| + s + 1$.

Summing over all $v \in S$ yields (using $|S| \ge 1$ and $s \ge 1$):
$$\sum_{v \in S} b_v \le |S|(|S| + s + 1) = |S|^2 + s|S| + |S| \le 2|S|^2 + s|S| < 2|S|^2 + 2s|S| + 22 = |F|.$$

Therefore we can assign each $v \in S$ a set $L_v \subseteq F$ of size $|L_v| = b_v$ such that the sets $\{L_v : v \in S\}$ are **pairwise disjoint** (simply allocate disjoint contiguous blocks of $F$ of sizes $b_v$):
- For each $f \in L_v$, set $\mu(f, v) = 2(k + 1)$ ($f$ beats $v$).
- For each $f \in F \setminus L_v$, set $\mu(v, f) = 2(k + 1)$ ($v$ beats $f$).

Inside $F$, orient pairs as a circulant near-regular tournament: since $|F| = T + 2$ is even, for each $h \in \{0, \dots, |F| - 1\}$ set $\mu(f_h, f_{(h+g)\bmod |F|}) = 2(k + 1)$ for $g = 1, \dots, |F|/2 - 1$, and for antipodal pairs set $\mu(f_h, f_{h+|F|/2}) = 2(k + 1)$ for $0 \le h < |F|/2$.

Let $C := S \cup F$. Every pair satisfies $|\mu(u, v)| \in \{0, 2, 2d, 2(k + 1)\} \subseteq [0, 2(k + 1)]$ (since $d < k$) and $\mu(u, v) \in 2\mathbb{Z}$. Apply Lemma 3.2 with $K = k + 1$ to obtain an election $E = (C, V)$ with $|V| = 2(k + 1)$ (even!).

Let us check every initial score in $E$:
- For every $v \in S$, its strict wins are $w_S(v) + |F \setminus L_v| = w_S(v) + a_v = \mathrm{target\_int}(v)$, and its tie count is $\deg_{\mathrm{tie}}(v)$, so $\mathrm{score}^\alpha_E(v) = \mathrm{target}(v)$ exactly.
- For every $f \in F$, $f$ has $0$ ties, at most $1$ win against $S$ (since the $L_v$ are pairwise disjoint), and at most $|F|/2 = T/2 + 1$ wins inside $F$. Thus $\mathrm{score}^\alpha_E(f) \le T/2 + 2 < T$ (since $T \ge 20$).

**Polynomial size:** $|S| = 1 + 3n + m + r + M = O(t(n + m))$, $|F| = T + 2 = O(s|S| + |S|^2) = O(t^3(n+m)^2)$, $k = m + n(2m + 11) = O(nm)$, and $|V| = 2(k + 1) = O(nm)$. The entire election $(C, V, p, k)$ is built in time polynomial in $n + m + t$ (hence polynomial in $n + m$ for every fixed $\alpha = s/t$).

### 4.4. Correctness: ($\Rightarrow$)

Suppose $\tau : \{x_1, \dots, x_n\} \to \{\mathrm{True}, \mathrm{False}\}$ satisfies $\varphi$. Perform the following microbribery:
1. For each $i \in \{1, \dots, n\}$:
   - if $\tau(x_i) = \mathrm{True}$, flip the contest $a_i > x_i^+$ to $x_i^+ > a_i$ (cost $d + 1$);
   - if $\tau(x_i) = \mathrm{False}$, flip the contest $a_i > x_i^-$ to $x_i^- > a_i$ (cost $d + 1$).
2. For each $j \in \{1, \dots, m\}$, pick one literal $\ell \in C_j$ satisfied by $\tau$:
   - if $\ell = x_i$ (so $\tau(x_i) = \mathrm{True}$), tie $C_j > x_i^-$ (cost $1$);
   - if $\ell = \neg x_i$ (so $\tau(x_i) = \mathrm{False}$), tie $C_j > x_i^+$ (cost $1$).

Since these pairs are pairwise distinct, the total cost is $n(d + 1) + m = k$. Let $E'$ be the resulting election. Its scores are:
- $\mathrm{score}^\alpha_{E'}(p) = T$.
- $\mathrm{score}^\alpha_{E'}(a_i) = (T + 1) - 1 = T$ for all $i$.
- $\mathrm{score}^\alpha_{E'}(C_j) = (T + 1 - \alpha) - (1 - \alpha) = T$ for all $j$.
- For each $i$ with $\tau(x_i) = \mathrm{True}$:
  - $x_i^+$ receives $+1$ from $a_i$ and $0$ from clause edges (since no clause edge incident to $x_i^+$ corresponds to a satisfied literal):
    - if $0 < \alpha \le 1/2$: $\mathrm{score}^\alpha_{E'}(x_i^+) = (T - 1) + 1 = T$;
    - if $1/2 < \alpha < 1$: $\mathrm{score}^\alpha_{E'}(x_i^+) = (T - 2\alpha) + 1 = T + 1 - 2\alpha < T$.
  - $x_i^-$ receives $0$ from $a_i$ and $c \alpha$ from $c$ clause edges with $c \in \{0, 1, 2\}$ (because $x_i$ appears at most twice positively in $\varphi$):
    - if $0 < \alpha \le 1/2$: $\mathrm{score}^\alpha_{E'}(x_i^-) = (T - 1) + c\alpha \le T - 1 + 2\alpha \le T$;
    - if $1/2 < \alpha < 1$: $\mathrm{score}^\alpha_{E'}(x_i^-) = (T - 2\alpha) + c\alpha \le T$.
- For each $i$ with $\tau(x_i) = \mathrm{False}$: symmetrically, $\mathrm{score}^\alpha_{E'}(x_i^-) \le T$ and $\mathrm{score}^\alpha_{E'}(x_i^+) \le T$ (because $x_i$ appears at most twice negatively in $\varphi$).
- $\mathrm{score}^\alpha_{E'}(w_\ell) = T$ for all $w_\ell \in W$.
- $\mathrm{score}^\alpha_{E'}(u^*_q) = T - 1 + \alpha < T$ for all $q$ (since $\alpha < 1$).
- $\mathrm{score}^\alpha_{E'}(f) \le T/2 + 2 < T$ for all $f \in F$.

Every candidate has score at most $T = \mathrm{score}^\alpha_{E'}(p)$, so $p$ is a winner.

### 4.5. Correctness: ($\Leftarrow$)

Suppose a microbribery of total cost at most $k$ transforms $E$ into $E'$ in which $p$ is a winner.

Since every locked pair has margin $2(k + 1)$, modifying any locked pair costs at least $k + 1 > k$. Therefore no locked pair changes outcome. In particular, $\mathrm{score}^\alpha_{E'}(p) = T$, and hence
$$\mathrm{score}^\alpha_{E'}(v) \le T \qquad \text{for every } v \in C.$$

Consider the following $n + m$ sets of non-locked unordered pairs:
- For each $i \in \{1, \dots, n\}$: $A_i := \bigl\{\{a_i, x_i^+\},\, \{a_i, x_i^-\}\bigr\}$.
- For each $j \in \{1, \dots, m\}$: $B_j := \bigl\{\{C_j, u\} \in E_{\mathrm{gad}} \cup E_{\mathrm{tie}}\bigr\}$ (i.e., $C_j$'s clause edges to $x_i^\pm$ together with $C_j$'s $t - 1$ tie pairs to $W$).

**Disjointness:** Each pair in $A_i$ has $a_i$ as an endpoint and $x_i^\pm$ as the other endpoint; each pair in $B_j$ has $C_j$ as an endpoint and a vertex in $\{x_i^\pm\} \cup W$ as the other endpoint. Therefore $A_1, \dots, A_n, B_1, \dots, B_m$ are pairwise disjoint. Let $R$ be the set of all remaining non-locked pairs (namely, tie pairs between $x_i^\pm$ and $W$, between $u^*_q$ and $W$, and inside $W$). Writing $\mathrm{cost}(Q)$ for the number of microbribes applied to pairs in $Q$, we have
$$\sum_{i=1}^n \mathrm{cost}(A_i) + \sum_{j=1}^m \mathrm{cost}(B_j) + \mathrm{cost}(R) \le k = n(d + 1) + m.$$

**Lower bound on $\mathrm{cost}(A_i)$:** All non-locked pairs incident to $a_i$ lie in $A_i$, and $\mathrm{score}^\alpha_E(a_i) = T + 1$. Thus the edges of $A_i$ must decrease $a_i$'s score by at least $1$. Examining all outcomes on the two margin-$2d$ pairs of $A_i$:
- keeping both drops $a_i$ by $0 < 1$ (invalid);
- tying one and keeping the other (cost $d$) drops $a_i$ by $1 - \alpha < 1$ since $\alpha > 0$ (invalid);
- flipping one and keeping the other (cost $d + 1$) drops $a_i$ by $1$ (valid);
- modifying both pairs costs at least $d + d = 2d$.

Hence $\mathrm{cost}(A_i) \ge d + 1$ for every $i$, and if $A_i$ does not flip exactly one pair while keeping the other, then $\mathrm{cost}(A_i) \ge 2d$.

**Lower bound on $\mathrm{cost}(B_j)$:** All non-locked pairs incident to $C_j$ lie in $B_j$, and $\mathrm{score}^\alpha_E(C_j) = T + 1 - \alpha > T$ (since $\alpha < 1$). Thus at least one pair in $B_j$ must be modified, so $\mathrm{cost}(B_j) \ge 1$ for every $j$.

**Budget squeeze:** Summing yields
$$n(d + 1) + m + \mathrm{cost}(R) \le \sum_{i=1}^n \mathrm{cost}(A_i) + \sum_{j=1}^m \mathrm{cost}(B_j) + \mathrm{cost}(R) \le n(d + 1) + m.$$
Consequently:
1. $\mathrm{cost}(R) = 0$: every tie pair in $R$ remains a tie.
2. $\mathrm{cost}(A_i) = d + 1$ for every $i \in \{1, \dots, n\}$. Since $d + 1 < 2d$ (as $d = 2m + 10 \ge 12$), for each $i$ **exactly one** of $a_i > x_i^+$ and $a_i > x_i^-$ is flipped to a loss for $a_i$ and the other stays a win for $a_i$.
3. $\mathrm{cost}(B_j) = 1$ for every $j \in \{1, \dots, m\}$: **exactly one** pair in $B_j$ is modified, using a single microbribe.

We rule out modifying a tie pair $\{C_j, w\} \in B_j$ ($w \in W$):
- Breaking $\{C_j, w\}$ to $C_j > w$ yields $\mathrm{score}^\alpha_{E'}(C_j) = (T + 1 - \alpha) + (1 - \alpha) = T + 2 - 2\alpha > T$ (since $\alpha < 1$), a contradiction.
- Breaking $\{C_j, w\}$ to $w > C_j$: because $w$ has only one external tie (namely $\{C_j, w\}$) and all ties of $w$ inside $W$ lie in $R$ (so remain untouched since $\mathrm{cost}(R) = 0$), we obtain $\mathrm{score}^\alpha_{E'}(w) = T + (1 - \alpha) > T$ (since $\alpha < 1$), a contradiction.

Hence for each $j \in \{1, \dots, m\}$, the unique modified pair in $B_j$ is a clause pair $\{C_j, u\} \in E_{\mathrm{gad}}$ (of margin $2$), changed from $C_j > u$ to a tie $C_j \sim u$ (cost $1$; flipping to $u > C_j$ would cost $2$).

**Extracting $\tau$:** For each $i \in \{1, \dots, n\}$, set $\tau(x_i) := \mathrm{True}$ if $a_i > x_i^+$ was flipped, and $\tau(x_i) := \mathrm{False}$ if $a_i > x_i^-$ was flipped. Consider any clause $C_j$, and let $\{C_j, u\}$ be the clause pair tied in $E'$. Note that every non-locked pair incident to $u$ either lies in $R$ (unchanged) or is initially a loss for $u$ (from $a_i$ or from clauses $C_{j'}$), so $u$'s score can only increase on non-$R$ pairs.
- If the corresponding literal in $C_j$ is $x_i$, then $u = x_i^-$. Suppose for contradiction that $\tau(x_i) = \mathrm{False}$. Then $a_i > x_i^-$ was flipped ($+1$ to $x_i^-$) and $C_j > x_i^-$ was tied ($+\alpha$ to $x_i^-$), giving:
  - for $0 < \alpha \le 1/2$: $\mathrm{score}^\alpha_{E'}(x_i^-) \ge (T - 1) + 1 + \alpha = T + \alpha > T$;
  - for $1/2 < \alpha < 1$: $\mathrm{score}^\alpha_{E'}(x_i^-) \ge (T - 2\alpha) + 1 + \alpha = T + 1 - \alpha > T$ (since $\alpha < 1$).
  Either way contradicts $\mathrm{score}^\alpha_{E'}(x_i^-) \le T$. Thus $\tau(x_i) = \mathrm{True}$, satisfying $C_j$.
- If the corresponding literal in $C_j$ is $\neg x_i$, then $u = x_i^+$. By the exact same inequality, $\tau(x_i) = \mathrm{True}$ implies $\mathrm{score}^\alpha_{E'}(x_i^+) > T$, a contradiction. Thus $\tau(x_i) = \mathrm{False}$, satisfying $C_j$.

Therefore $\tau$ satisfies $\varphi$. This completes the proof of Theorem 1. $\square$

---

## 5. Proof of Corollary 2 (Unique-Winner, All Rational $0 < \alpha \le 1/2$)

Fix a rational $\alpha = s/t$ with $1 \le s \le t/2$ and $\gcd(s, t) = 1$. Since $\gcd(s, t) = 1$, there exists a unique integer $q \in \{1, \dots, t - 1\}$ with $q s \equiv -1 \pmod t$; set
$$c_q := \frac{q s + 1}{t} \in \mathbb{Z}_{\ge 1}.$$
Note that $q \alpha = c_q - 1/t$, and since $q \le t - 1$ and $s \ge 1$, we have $c_q = \frac{q s + 1}{t} \le \frac{(t - 1)s + 1}{t} = s - \frac{s - 1}{t} \le s$. Set $D := q + t - 1 \ge t \ge 2$.

We modify the construction of Section 4 to shift every non-$p$ candidate's target score down by $1/t$ while keeping $\mathrm{score}^\alpha_E(p) = T$:
- Parameters: $d := 2m + 10$ and $k := m + n(d + 1)$ as before.
- **Disjoint port components $W'_1, \dots, W'_n$ (for $a_1, \dots, a_n$):** For each $i \in \{1, \dots, n\}$, give $a_i$ exactly $q$ tie pairs to distinct vertices of a fresh port set $W'_i$, and pick the smallest integer $r_i \ge 0$ such that $M'_i := q + r_i \ge D + 1$ and $M'_i D$ is even (so $r_i \in \{t, t + 1\}$). Add $r_i$ auxiliary vertices $u^*_{i,1}, \dots, u^*_{i,r_i}$, each with $1$ tie pair to a distinct remaining vertex of $W'_i$, and place $G(M'_i, D)$ (Lemma 3.1) inside $W'_i$. Every vertex in $W'_i$ has exact tie degree $1 + D = q + t$.
- **Port component $W_C$ (for clauses $C_j$ and literals $x_i^\pm$):** Give each $C_j$ exactly $D = q + t - 1$ tie pairs and each $x_i^\pm$ exactly $q$ tie pairs to distinct vertices of a fresh port set $W_C$ (disjoint from all $W'_i$). Let $M_{C,0} := m D + 2nq$, pick the smallest $r_C \ge 0$ such that $M_C := M_{C,0} + r_C \ge D + 1$ and $M_C D$ is even, add $r_C$ auxiliary vertices $u^*_{C,1}, \dots, u^*_{C,r_C}$ each with $1$ tie pair to a distinct remaining vertex of $W_C$, and place $G(M_C, D)$ inside $W_C$. Every vertex in $W_C$ has exact tie degree $1 + D = q + t$.
- **Gadget non-tie pairs $E_{\mathrm{gad}}$:** identical to Section 4.2 ($\mu(a_i, x_i^\pm) = 2d$; $\mu(C_j, x_i^-) = 2$ for $x_i \in C_j$; $\mu(C_j, x_i^+) = 2$ for $\neg x_i \in C_j$). All other pairs in $S$ are locked at margin $2(k + 1)$.
- **Baseline:** Set $T := 2|S|^2 + 4s|S| + 20$ (even) and $|F| := T + 2$.
- **Target scores for $S$:**

| Candidate $v \in S$ | $\deg_{\mathrm{tie}}(v)$ | $\mathrm{target\_int}(v)$ | Exact $\mathrm{target}(v)$ |
|---|---|---|---|
| $p$ | $0$ | $T$ | $T$ |
| $a_i$ | $q$ | $T + 1 - c_q$ | $T + 1 - \frac{1}{t}$ |
| $x_i^\pm$ | $q$ | $T - 1 - c_q$ | $T - 1 - \frac{1}{t}$ |
| $C_j$ | $q + t - 1$ | $T + 1 - c_q - s$ | $T + (1 - \alpha) - \frac{1}{t} = T + \frac{t - s - 1}{t}$ |
| $u^*_{i,h},\, u^*_{C,h}$ | $1$ | $T - 1$ | $T - 1 + \alpha = T - \frac{t - s}{t}$ |
| $w \in W'_i \cup W_C$ | $q + t$ | $T - c_q - s$ | $T - \frac{1}{t}$ |

Since $1 \le c_q \le s$, every $\mathrm{target\_int}(v)$ lies in $[T - 2s, T]$, so $a_v = \mathrm{target\_int}(v) - w_S(v) \in [T - 2s - |S| + 1, T] \subseteq [1, |F| - 1]$ and $b_v = |F| - a_v \le |S| + 2s + 1$, whence $\sum_{v \in S} b_v \le |S|(|S| + 2s + 1) \le 2|S|^2 + 2s|S| < |F|$. Thus the disjoint-block padding $F$ of Section 4.3 realizes all target scores in $S$ exactly while keeping $\mathrm{score}^\alpha_E(f) \le T/2 + 2 < T$ for all $f \in F$.

**($\Rightarrow$)** Given a satisfying assignment $\tau$, apply the exact same $k = n(d + 1) + m$ microbribes as in Section 4.4. Then $\mathrm{score}^\alpha_{E'}(p) = T$, while:
- $\mathrm{score}^\alpha_{E'}(a_i) = T - 1/t < T$;
- $\mathrm{score}^\alpha_{E'}(C_j) = T - 1/t < T$;
- $\mathrm{score}^\alpha_{E'}(x_i^\pm) \le T - 1/t < T$ (for the flipped polarity, $(T - 1 - 1/t) + 1 = T - 1/t < T$; for the unflipped polarity, $(T - 1 - 1/t) + c\alpha \le T - 1/t < T$ since $c \le 2$ and $2\alpha \le 1$);
- $\mathrm{score}^\alpha_{E'}(w) = T - 1/t < T$ for all $w \in W'_i \cup W_C$;
- $\mathrm{score}^\alpha_{E'}(u^*) = T - (t - s)/t \le T - 1/t < T$ (since $s \le t - 1$);
- $\mathrm{score}^\alpha_{E'}(f) \le T/2 + 2 < T$ for all $f \in F$.

Thus $p$ is the **unique** winner.

**($\Leftarrow$)** Suppose a microbribery of cost at most $k$ produces $E'$ in which $p$ is the unique winner. Locked pairs are untouched, so $\mathrm{score}^\alpha_{E'}(p) = T$ and hence $\mathrm{score}^\alpha_{E'}(v) < T$ for all $v \in C \setminus \{p\}$. Because $t \cdot \mathrm{score}^\alpha_{E'}(v) \in \mathbb{Z}$, this is equivalent to $\mathrm{score}^\alpha_{E'}(v) \le T - 1/t$.

Define $A_i := \{\{a_i, x_i^+\}, \{a_i, x_i^-\}\}$ and $B_j := \{\{C_j, u\} \in E_{\mathrm{gad}} \cup E_{\mathrm{tie}}\}$ (pairwise disjoint, disjoint from all pairs touching $W'_i$, $x_i^\pm \sim W_C$, $u^* \sim W$, and inside $W'_i \cup W_C$).

**Claim (No net score drop for $a_i$ via $W'_i$).** For every $i \in \{1, \dots, n\}$, the tie pairs between $a_i$ and $W'_i$ change $\mathrm{score}^\alpha(a_i)$ by at least $0$.

*Proof of Claim.* Let $\rho_i$ be the number of tie pairs $\{a_i, w'\}$ ($w' \in W'_i$) broken to $w' > a_i$, $\rho_{0,i}$ the number broken to $a_i > w'$, $\rho_{u^*,i}$ the number of pairs $\{u^*_{i,h}, w'\}$ broken to $w' > u^*_{i,h}$, $\rho'_{u^*,i}$ the number broken to $u^*_{i,h} > w'$, and $e_i$ the number of tie pairs inside $W'_i$ broken in either direction.
Each $u^*_{i,h}$ has only one non-locked incident pair ($\{u^*_{i,h}, w'\}$); breaking it to $u^*_{i,h} > w'$ gives $\mathrm{score}^\alpha_{E'}(u^*_{i,h}) = (T - 1 + \alpha) + (1 - \alpha) = T$, violating unique victory of $p$. Hence $\rho'_{u^*,i} = 0$.
Every $w' \in W'_i$ starts at $T - 1/t$ and must end at $\le T - 1/t$, so $\sum_{w' \in W'_i} (\mathrm{score}^\alpha_{E'}(w') - \mathrm{score}^\alpha_E(w')) \le 0$. Summing the exact score deltas over $W'_i$ gives
$$(\rho_i + \rho_{u^*,i})(1 - \alpha) - \rho_{0,i} \alpha + e_i (1 - 2\alpha) \le 0.$$
Since $0 < \alpha \le 1/2$, we have $1 - 2\alpha \ge 0$ and $1 - \alpha \ge \alpha > 0$, while $\rho_{u^*,i} \ge 0$ and $e_i \ge 0$. Thus $\rho_i(1 - \alpha) \le \rho_{0,i}\alpha$, whence $\rho_{0,i} \ge \rho_i$. Therefore the contribution of the $a_i$–$W'_i$ ties to $\mathrm{score}^\alpha_{E'}(a_i) - \mathrm{score}^\alpha_E(a_i)$ is
$$\rho_{0,i}(1 - \alpha) - \rho_i \alpha = (\rho_{0,i} - \rho_i)(1 - \alpha) + \rho_i(1 - 2\alpha) \ge 0. \qquad \square$$

By the Claim, $A_i$ must decrease $a_i$'s score from $T + 1 - 1/t$ to at most $T - 1/t$, i.e., by at least $1$. (In particular, tying one edge of $A_i$ drops $a_i$ by $1 - \alpha < 1$, leaving $a_i \ge T + (s - 1)/t \ge T$ since $s \ge 1$, invalid.) Thus $\mathrm{cost}(A_i) \ge d + 1$, and $\mathrm{cost}(A_i) \ge 2d$ unless exactly one edge of $A_i$ is flipped and the other is kept.

For every $j \in \{1, \dots, m\}$, all non-locked pairs incident to $C_j$ lie in $B_j$, and $\mathrm{score}^\alpha_E(C_j) = T + (t - s - 1)/t \ge T$ (since $s \le t - 1$), so $\mathrm{cost}(B_j) \ge 1$.

The exact same budget squeeze as in Section 4.5 yields $\mathrm{cost}(R) = 0$, $\mathrm{cost}(A_i) = d + 1$ (one flip per $A_i$), and $\mathrm{cost}(B_j) = 1$ (one single-bribe change per $B_j$). Breaking $\{C_j, w\} \in B_j$ to $C_j > w$ yields $\mathrm{score}^\alpha_{E'}(C_j) = T + 2 - 2\alpha - 1/t \ge T + 1 - 1/t > T$; breaking it to $w > C_j$ (with $\mathrm{cost}(R) = 0$) yields $\mathrm{score}^\alpha_{E'}(w) = T - 1/t + (1 - \alpha) = T + (t - s - 1)/t \ge T$ (since $s \le t - 1$), violating unique victory. Hence every $B_j$ ties exactly one clause pair $\{C_j, u\} \in E_{\mathrm{gad}}$. Defining $\tau$ identically as in Section 4.5, an unsatisfied clause tie gives $\mathrm{score}^\alpha_{E'}(u) \ge (T - 1 - 1/t) + 1 + \alpha = T + (s - 1)/t \ge T$ (since $s \ge 1$), contradicting unique victory. Therefore $\tau$ satisfies $\varphi$. $\square$

---

## 6. Remarks

- **Why Corollary 2 stops at $\alpha = 1/2$:** For $1/2 < \alpha < 1$, we have $1 - 2\alpha < 0$, so breaking a directed $3$-cycle of ties $w_1 > w_2 > w_3 > w_1$ inside $W'_i$ lowers the score of all three vertices by $2\alpha - 1 > 0$, invalidating the sum-nonnegativity claim (indeed, $w_1 > a_i$ plus a $3$-cycle in $W'_i$ can lower $a_i$ at cost $4 \ll d + 1$; `verify.py` exhibits this explicitly for $\alpha = 2/3$). In Theorem 1 (nonunique-winner), $a_i$ has **zero** ties to $W$, so the budget squeeze leaves $\mathrm{cost}(R) = 0$ and completely forbids any cycle inside $W$ for all $0 < \alpha < 1$.
- **Relation to $\mathrm{SC}(0, \alpha, 1)$:** Our proof bypasses Kern–Paulusma (2001) and $\mathrm{SC}(0, \alpha, 1)$ entirely, directly solving the tie-protection obstacle highlighted on p. 307 of *JAIR* **35**.

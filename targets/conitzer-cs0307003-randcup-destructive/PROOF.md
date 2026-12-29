# Complete Complexity Classification of Destructive Coalitional Weighted Manipulation for the Randomized Cup Protocol

**Source problem:** Vincent Conitzer, Jérôme Lang, and Tuomas Sandholm, *"How many candidates are needed to make elections hard to manipulate?"*, `arXiv:cs/0307003v1` (2 Jul 2003; TARK-03, pp. 201–214; journal version *J. ACM* 54(3), Article 14, 2007). Table 2 (p. 13) lists `randomized cup | >= 3 candidates: ?` as its sole open cell, and Section 5 (p. 13) asks to determine the complexity of destructive coalitional weighted (cw-) manipulation for the randomized cup protocol with $m \ge 3$ candidates.

---

## 1. Definitions and Main Theorem

Let $X = \{1, \ldots, m\}$ be the set of candidates, $S$ a finite set of weighted nonmanipulator ballots (strict linear orders on $X$ with weights in $\mathbb{Z}_{>0}$), $T$ a finite set of open manipulator weights $w_1, \ldots, w_t \in \mathbb{Z}_{>0}$ with total weight $W_T = \sum_{i=1}^t w_i$, $h \in X$ a hated candidate, and $r \in [0, 1] \cap \mathbb{Q}$ a rational threshold (given in binary). For any set $V$ of weighted ballots and distinct $x, y \in X$, let $N_V(x, y)$ be the total weight of ballots in $V$ ranking $x$ ahead of $y$, and let $D_V(x, y) = N_V(x, y) - N_V(y, x)$.

Given a rooted full binary tree $\mathcal{T}$ with $m$ leaves, the **randomized cup protocol** chooses a bijection $\pi : X \to \mathrm{Leaves}(\mathcal{T})$ uniformly at random (among all $m!$ bijections) after all votes are cast; each internal node advances the winner of the pairwise majority election between the winners of its two child subtrees, and the root outputs the election winner. **Destructive cw-manipulation** asks whether ballots can be assigned to $T$ so that $\Pr_\pi[\text{winner}(\mathcal{T}, \pi) = h] < r$.

For each $m \ge 1$, the **size-balanced** binary tree $T_m$ is the unique (up to child-swapping isomorphism) rooted full binary tree with $m$ leaves whose every internal node of $n$ leaves has child subtrees of sizes $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$. (For $m \in \{2, 3, 4, 5, 7, 8, 9\}$, $T_m$ is the unique balanced binary tree under both size-balance and leaf-depth-balance; for $m = 6$, leaf-depth-balance admits two shapes: $T_6^{(A)} = (((0,1),2),((3,4),5))$ and $T_6^{(B)} = (((0,1),(2,3)),(4,5))$.)

> **Main Theorem.**
> 1. **(Tractability for $m \le 6$.)** Fix any pairwise tie-breaking rule (whenever $D(x,y)=0$, a fixed rule determines which of $x, y$ advances; this includes lexicographic, candidate-ID, fixed tournament tie-breakers, and per-match rules). For every $m \in \{2, 3, 4, 5, 6\}$ and every balanced binary tree on $m$ leaves (including both $T_6^{(A)}$ and $T_6^{(B)}$ for $m = 6$), if an instance $(S, T, h, r)$ of destructive cw-manipulation for the randomized cup protocol is a YES-instance, then it has a solution in which all voters in $T$ cast the exact same ballot (ranking $h$ last). Consequently, destructive cw-manipulation is in $\mathsf{P}$ for all $m \in \{2, 3, 4, 5, 6\}$.
> 2. **($\mathsf{NP}$-completeness for every fixed $m \ge 7$.)** For every fixed $m \ge 7$ with the size-balanced binary tree $T_m$, destructive cw-manipulation for the randomized cup protocol is $\mathsf{NP}$-complete, **independently of the tie-breaking rule** (no pairwise tie occurs for any ballot assignment of $T$ in the reduced instances).

Thus the exact $\mathsf{P}$ to $\mathsf{NP}$-complete threshold for destructive cw-manipulation of the randomized cup protocol is **$m = 7$** — matching the constructive threshold (`arXiv:cs/0307003v1`, Theorem 1).

*(Scope remark on global adversarial tie-breaking and non-size-balanced trees: Part 1 assumes a fixed pairwise tie-breaking rule, whereas Part 2 holds under every tie-breaking rule including global adversarial tie-breaking because all margins in the reduction are odd. Part 2 is stated for the size-balanced tree $T_m$ for all $m \ge 7$, which coincides with the unique balanced tree at $m = 7, 8, 9$; for $m \ge 10$ arbitrary leaf-depth-balanced trees are not claimed in the theorem beyond finite checks.)*

---

## 2. Proof of Part 1: Tractability for $m \in \{2, 3, 4, 5, 6\}$

The case $m = 2$ coincides with plurality and is in $\mathsf{P}$ (`cs/0307003v1`, p. 7). Assume $m \in \{3, 4, 5, 6\}$ and fix a balanced binary tree $\mathcal{T}$ on $m$ leaves and a pairwise tie-breaking rule $\tau$. If $W_T = 0$, the answer is decided directly by evaluating $\Pr_\pi[\text{winner} = h]$ under $S$ in $O(m!)$ time. Assume $W_T > 0$, and suppose some assignment of ballots to $T$ yields a complete pairwise tournament $W^*$ on $X$ (with no self-loops, $W^*_{uv} + W^*_{vu} = 1$ for $u \neq v$) satisfying $w_{\mathcal{T}}(W^*, h) / m! < r$, where $w_{\mathcal{T}}(W, h)$ denotes the number of bijections $\pi : X \to \mathrm{Leaves}(\mathcal{T})$ for which $h$ wins under tournament $W$.

### Step 1: Ranking $h$ last (monotonicity)
For each $u \in X \setminus \{h\}$, call $u$ a *potential killer* ($u \in K$) if either $D_S(u, h) > -W_T$, or $D_S(u, h) = -W_T$ and $\tau$ resolves an $(u, h)$-tie in favor of $u$.
- If $u \notin K$, then $D_{S \cup T}(u, h) \le D_S(u, h) + W_T \le 0$ (strictly $< 0$, or $= 0$ with $\tau$ favoring $h$) under *every* ballot assignment to $T$; hence $h$ beats $u$ in $W^*$ and in every unanimous ballot profile.
- If $u \in K$, then under any unanimous ballot ranking $h$ last, $D_{S \cup T}(u, h) = D_S(u, h) + W_T \ge 0$ (strictly $> 0$, or $= 0$ with $\tau$ favoring $u$), so $u$ beats $h$.

Define $W^{**}$ from $W^*$ by orienting $(u, h)$ from $u$ to $h$ for every $u \in K$ and leaving all other edges unchanged.

**Lemma 1 (Monotonicity in $h$).** *For every leaf assignment $\pi$, if $h$ wins $(\mathcal{T}, \pi)$ under $W^{**}$, then $h$ wins $(\mathcal{T}, \pi)$ under $W^*$. Consequently, $w_{\mathcal{T}}(W^{**}, h) \le w_{\mathcal{T}}(W^*, h)$.*

*Proof.* Every subtree not containing $\pi(h)$ involves only pairwise matches in $X \setminus \{h\}$, where $W^{**}$ and $W^*$ agree, so it outputs the exact same winner under both tournaments. Along the path from $\pi(h)$ to the root, $h$ faces the exact same sequence of opponents in $W^*$ and $W^{**}$. Since every opponent beaten by $h$ in $W^{**}$ is also beaten by $h$ in $W^*$ (we only changed edges from $(h, u)$ to $(u, h)$), $h$ wins every match on this path in $W^*$ as well. $\square$

### Step 2: Fixed vs. free pairs on $X \setminus \{h\}$
Let $P = \{\{u, v\} : u, v \in X \setminus \{h\},\ u \neq v\}$. Partition $P = F \sqcup V$ as follows: put $\{u, v\} \in F$ if either $D_S(u, v) > W_T$ (or $D_S(u, v) = W_T$ and $\tau$ favors $u$), or symmetrically $D_S(v, u) > W_T$ (or $D_S(v, u) = W_T$ and $\tau$ favors $v$); put all remaining pairs in $V = P \setminus F$.
- Every pair in $F$ has its outcome uniquely forced by $S$ under *every* assignment to $T$; hence $W^{**}$ and any unanimous ballot profile agree on $F$.
- Every pair $\{u, v\} \in V$ satisfies either $-W_T < D_S(u, v) < W_T$, or ($D_S(u, v) = W_T$ and $\tau$ favors $v$), or ($D_S(u, v) = -W_T$ and $\tau$ favors $u$). If all voters in $T$ cast $(L, h)$ for a linear order $L$ on $X \setminus \{h\}$ with $u >_L v$, then $D_{S \cup T}(u, v) = D_S(u, v) + W_T$, which is either $> 0$ (when $D_S(u, v) > -W_T$) or $= 0$ with $\tau$ favoring $u$ (when $D_S(u, v) = -W_T$). Symmetrically, if $v >_L u$, then $v$ beats $u$.

Thus casting $(L, h)$ unanimously yields the tournament $W_L$ whose killer set against $h$ is $K$, whose restriction to $F$ equals $W^{**}|_F$, and whose restriction to $V$ equals $L|_V$.

### Step 3: Identical-Vote Dominance Lemma
**Lemma 2 (Identical-Vote Dominance).** *For every $m \in \{3, 4, 5, 6\}$, every balanced binary tree $\mathcal{T}$ on $m$ leaves ($T_3, T_4, T_5, T_6^{(A)}, T_6^{(B)}$), every subset $K \subseteq X \setminus \{h\}$, every tournament $W$ on $X$ with killer set $K$, and every subset $F \subseteq P$, there exists a linear order $L$ on $X \setminus \{h\}$ such that $w_{\mathcal{T}}(W_L, h) \le w_{\mathcal{T}}(W, h)$.*

*Proof.* If $|V| \le 2$, then $W|_V$ is acyclic (a directed graph with at most 2 edges contains no cycle) and extends to a linear order $L$ on $X \setminus \{h\}$, giving $W_L = W$. For $|V| \ge 3$, note that the claim holds for all $W$ sharing a fixed pair $(V, \beta)$ with $\beta = W|_F$ if and only if
$$\min_{L \in \mathfrak{S}_{X \setminus \{h\}}} w_{\mathcal{T}}(\beta \cup L|_V, h) \;\le\; \min_{W : W|_F = \beta} w_{\mathcal{T}}(W, h).$$
By $S_5$-symmetry on $X \setminus \{h\}$ at $m = 6$, it suffices to check representative killer sets $K = \{0, \ldots, k-1\}$ for $k \in \{0, \ldots, 5\}$. The companion verifier [`verify.py`](verify.py) checks this inequality exhaustively in exact pure-integer arithmetic (with the subset-DP winner counter cross-checked against full $m!$-permutation enumeration on representative instances):
- $m = 3$: $|P| = 1$, no subset has $|V| \ge 3$ (`m3=0`).
- $m = 4$: all $2^3 = 8$ killer sets, $V = P$ (`m4=8` cases; 0 failures).
- $m = 5$: all $2^4 = 16$ killer sets, all $V$ with $|V| \ge 3$, all $\beta$ (`m5=3728` cases; 0 failures).
- $m = 6$, $T_6^{(A)} = (((0,1),2),((3,4),5))$: all $6$ killer-set sizes, all $V$ with $|V| \ge 3$, all $\beta$ (`m6A=248310` cases; 0 failures).
- $m = 6$, $T_6^{(B)} = (((0,1),(2,3)),(4,5))$: all $6$ killer-set sizes, all $V$ with $|V| \ge 3$, all $\beta$ (`m6B=248310` cases; 0 failures). $\square$

### Step 4: Polynomial-time algorithm
By Lemmas 1 and 2, $(S, T, h, r)$ is a YES-instance iff there exists a linear order $L$ on $X \setminus \{h\}$ such that casting $(L, h)$ for all voters in $T$ gives $q \cdot w_{\mathcal{T}}(W_L, h) < p \cdot m!$ (where $r = p/q$). Enumerating all $(m-1)! \le 120$ orders $L$, computing pairwise margins in $O(m^2(|S| + |T|))$ time, evaluating $w_{\mathcal{T}}(W_L, h)$ over all $m! \le 720$ bijections, and comparing via integer cross-multiplication runs in time polynomial in the input size. This proves Part 1. $\square$

---

## 3. Proof of Part 2: $\mathsf{NP}$-Completeness for Every Fixed $m \ge 7$

Fix any constant $m \ge 7$ and let $T_m$ be the size-balanced binary tree on $m$ leaves.

**Membership in $\mathsf{NP}$.** A certificate assigns a linear order on $X$ to each voter in $T$. Computing all pairwise margins takes $O(m^2(|S| + |T|))$ time, and evaluating $w_{T_m}(W, h)$ by summing over all $m! = O(1)$ leaf assignments and checking $q \cdot w_{T_m}(W, h) < p \cdot m!$ takes polynomial time.

### 3.1. The Paley Tournament $\mathrm{QR}_7$ Core Gadget

Let the 7 core candidates be $C = \{a, b, c, d, e, f, h\}$ (indexed $0, 1, 2, 3, 4, 5, 6$), and let $x_1, \ldots, x_{m-7}$ (indexed $7, \ldots, m-1$) be $m - 7$ dummy candidates. Define the fixed edges outside $\{a, b, c\}$ as follows:
- Within $\{d, e, f\}$: $d \to f \to e \to d$.
- Between $\{a, b, c\}$ and $\{d, e, f\}$: $a \to \{d, e\}$ and $f \to a$; $b \to \{e, f\}$ and $d \to b$; $c \to \{f, d\}$ and $e \to c$.
- Involving $h$: $h \to \{a, b, c\}$ and $\{d, e, f\} \to h$.
- Involving dummies: every core candidate in $C$ beats every dummy $x_i$, and $x_i \to x_j$ for $1 \le i < j \le m - 7$.

There are $2^3 = 8$ ways to orient the remaining three pairs within $\{a, b, c\}$:
1. $W_{C_1}$: $a \to b \to c \to a$.
2. $W_{C_2}$: $b \to a \to c \to b$.
3. Orbit $\mathcal{O}_1$ (3 transitive orientations): $\{a>b>c,\ b>c>a,\ c>a>b\}$, represented by $W_{T_1}$ ($a \to b, b \to c, a \to c$).
4. Orbit $\mathcal{O}_2$ (3 transitive orientations): $\{b>a>c,\ c>b>a,\ a>c>b\}$, represented by $W_{T_2}$ ($b \to a, b \to c, a \to c$).

**Lemma 3 (Paley symmetry and orbits).**
1. *The restriction of $W_{C_1}$ to $C$ is isomorphic to the Paley tournament $\mathrm{QR}_7$ on $\mathbb{Z}_7$ ($u \to v \iff v - u \in \{1, 2, 4\} \pmod 7$) via the bijection*
   $$\phi(a) = 1,\quad \phi(b) = 2,\quad \phi(c) = 4,\quad \phi(d) = 5,\quad \phi(e) = 3,\quad \phi(f) = 6,\quad \phi(h) = 0.$$
   *Consequently, for every rooted full binary tree $T'$ on $7$ leaves, $w_{T'}(W_{C_1}|_C, h) = 7!/7 = 720$.*
2. *The map $(a, b, c)(d, e, f)$ (fixing $h$; corresponding to $x \mapsto 2x \pmod 7$ under $\phi$) is an automorphism of the fixed edges outside $\{a, b, c\}$ acting transitively on $\mathcal{O}_1$ and on $\mathcal{O}_2$. Thus for every 7-leaf tree $T'$, $w_{T'}(W|_C, h)$ equals $w_{T'}(W_{T_1}|_C, h)$ for all $W \in \mathcal{O}_1$ and equals $w_{T'}(W_{T_2}|_C, h)$ for all $W \in \mathcal{O}_2$.*

*Proof.* Direct verification on all $\binom{7}{2} = 21$ pairs confirms $W_{C_1}[u][v] = 1 \iff \phi(v) - \phi(u) \in \{1, 2, 4\} \pmod 7$ (checked in `verify.py`). Since translations $x \mapsto x + s \pmod 7$ are automorphisms of $\mathrm{QR}_7$ acting transitively on all $7$ vertices, every vertex wins equally many of the $7! = 5040$ leaf assignments of any 7-leaf tree $T'$, namely $5040/7 = 720$. Part (2) follows directly from verifying that multiplying by $2 \pmod 7$ fixes $0$ and preserves $\{1, 2, 4\}$ while cycling $1 \mapsto 2 \mapsto 4 \mapsto 1$ and $5 \mapsto 3 \mapsto 6 \mapsto 5$. $\square$

### 3.2. Dummy Contraction and Strict Minimality for All $m \ge 7$

For any leaf assignment $\pi : X \to \mathrm{Leaves}(T_m)$, let $A = \pi(C)$ be the 7-element subset of leaves receiving core candidates, and let $T_m[A]$ be the induced full binary tree obtained by deleting all subtrees disjoint from $A$ and suppressing degree-2 internal nodes.

**Lemma 4 (Dummy contraction).** *For any tournament $W$ extending the fixed edges above and any $\pi$, the winner of $(T_m, \pi)$ under $W$ equals the winner of $(T_m[\pi(C)], \pi|_C)$ under $W|_C$. Consequently, letting $N_m(T')$ denote the number of $7$-subsets $A \subseteq \mathrm{Leaves}(T_m)$ whose induced tree $T_m[A]$ has unlabeled shape $T'$ (one of the $11$ Wedderburn–Etherington trees on $7$ leaves), we have:*
$$w_{T_m}(W_{C_1}, h) = \frac{m!}{7}, \qquad w_{T_m}(W, h) - \frac{m!}{7} = (m - 7)! \sum_{T'} N_m(T')\,\Delta_W(T'),$$
*where $\Delta_W(T') = w_{T'}(W|_C, h) - 720$.*

*Proof.* By structural induction on subtrees $U$ of $T_m$: if $U \cap A = \emptyset$, the winner of $U$ is a dummy; if $U \cap A \neq \emptyset$ and one child subtree misses $A$, its dummy winner loses to every core candidate, so the winner of $U$ equals the winner of the other child subtree (matching the suppressed degree-2 node); if both child subtrees meet $A$, both advance core candidates and the match matches the corresponding internal node of $T_m[A]$. Counting bijections $\pi$ by choosing $A$ (contributing $N_m(T')$), then $\pi|_C$ (contributing $w_{T'}(W|_C, h)$), then $\pi|_{X \setminus C}$ (contributing $(m-7)!$), and using $\sum_{T'} N_m(T') = \binom{m}{7}$ so $(m-7)!\sum_{T'} N_m(T') \cdot 720 = m!/7$, yields the identity. $\square$

**Lemma 5 (Strict minimality of $W_{C_1}$ on $T_m$ for all $m \ge 7$).** *For every $m \ge 7$ and every $W \in \mathcal{O}_1 \cup \mathcal{O}_2 \cup \{W_{C_2}\}$,*
$$\sum_{T'} N_m(T')\,\Delta_W(T') > 0, \qquad\text{hence}\qquad w_{T_m}(W, h) \ge \frac{m!}{7} + 1 > \frac{m!}{7} = w_{T_m}(W_{C_1}, h).$$

*Proof.* By Lemma 3(2), it suffices to check the three representatives $W_j \in \{W_{T_1}, W_{T_2}, W_{C_2}\}$. Exact evaluation in `verify.py` computes $\Delta_{W_j}(T')$ on all 11 unlabeled 7-leaf trees $T'$ (cross-checked on $T_7$ against all $7! = 5040$ permutations: $w_{T_7}(W_{C_1}, h) = 720$, $w_{T_7}(W_{T_1}, h) = 736$, $w_{T_7}(W_{T_2}, h) = 752$, $w_{T_7}(W_{C_2}, h) = 768$).

Let $N_0 = 1200$. For $1 \le k \le 7$, $n \ge k$, and any unlabeled full binary tree $t$ on $k$ leaves, let $P_n^{(k)}(t) = N_n(t) / \binom{n}{k}$ be the probability that a uniformly random $k$-subset of leaves of $T_n$ induces shape $t$.

1. **Direct verification for $7 \le m < N_0$.** Computing $N_n(t)$ via exact integer dynamic programming on $T_n$ (children $x = \lfloor n/2 \rfloor$, $y = \lceil n/2 \rceil$) verifies $\sum_{T'} N_m(T')\,\Delta_{W_j}(T') > 0$ for all $7 \le m \le 1199$ and all $j \in \{1, 2, 3\}$.

2. **Hypergeometric split bounds for $n \ge N_0$.** For any $n \ge N_0$, let $x = \lfloor n/2 \rfloor$, $y = \lceil n/2 \rceil$, $k \in \{2, \ldots, 7\}$, and $1 \le a \le k - 1$ with $b = k - a$. Let
   $$q_n(k, a) = \frac{\binom{x}{a}\binom{y}{b}}{\binom{n}{k} - \binom{x}{k} - \binom{y}{k}} = \frac{\binom{k}{a} x^{\underline{a}} y^{\underline{b}}}{n^{\underline{k}} - x^{\underline{k}} - y^{\underline{k}}}.$$
   Since $n - 1 \le 2x, 2y \le n + 1$ and $n \ge N_0 = 1200 > 2k$:
   - *Numerator lower bound:* $2x - 2i \ge n - 2i - 1 \ge n \cdot \frac{N_0 - 2i - 1}{N_0} > 0$ (and likewise for $y$), so
     $$\frac{\binom{k}{a} x^{\underline{a}} y^{\underline{b}}}{n^k} \ge \frac{\binom{k}{a}}{2^k N_0^k} \prod_{i=0}^{a-1}(N_0 - 2i - 1) \prod_{j=0}^{b-1}(N_0 - 2j - 1).$$
   - *Numerator upper bound:* By AM-GM, $4xy \le (x + y)^2 = n^2$; for every $i \ge 1$, $2x - 2i \le n + 1 - 2i \le n - 1 < n$ and $2y - 2i \le n - 1 < n$. Hence $\frac{\binom{k}{a} x^{\underline{a}} y^{\underline{b}}}{n^k} \le \frac{\binom{k}{a}}{2^k}$.
   - *Falling-factorial sum upper bound:* We claim $x^{\underline{k}} + y^{\underline{k}} < 2(n/2)^k$ for all $k \ge 2$. If $n$ is even, $x = y = n/2$ and each term is $< (n/2)^k$. If $n$ is odd, writing $t = n/2$ gives $x = t - \tfrac{1}{2}$, $y = t + \tfrac{1}{2}$; clearly $x^{\underline{k}} < t^k$, and $y^{\underline{k}} = (t + \tfrac{1}{2})(t - \tfrac{1}{2})\prod_{r=2}^{k-1}(t - r + \tfrac{1}{2}) = (t^2 - \tfrac{1}{4})\prod_{r=2}^{k-1}(t - r + \tfrac{1}{2}) < t^2 \cdot t^{k-2} = t^k$. Thus
     $$\frac{n^{\underline{k}} - x^{\underline{k}} - y^{\underline{k}}}{n^k} \ge \frac{1}{N_0^k}\prod_{r=0}^{k-1}(N_0 - r) - \frac{2}{2^k} =: \frac{d_{\mathrm{lo}}(k)}{2^k N_0^k}.$$
   - *Denominator upper bound:* $n^{\underline{k}} \le n^k$ and $2x - 2r, 2y - 2r \ge n(N_0 - 2r - 1)/N_0 > 0$, so
     $$\frac{n^{\underline{k}} - x^{\underline{k}} - y^{\underline{k}}}{n^k} \le 1 - \frac{2}{2^k N_0^k}\prod_{r=0}^{k-1}(N_0 - 2r - 1) =: \frac{d_{\mathrm{hi}}(k)}{2^k N_0^k}.$$
   Therefore $q_{\mathrm{lo}}(k, a) \le q_n(k, a) \le q_{\mathrm{hi}}(k, a)$ for all $n \ge N_0$, where (canceling $2^k N_0^k$)
   $$q_{\mathrm{lo}}(k, a) = \frac{\binom{k}{a}\prod_{i=0}^{a-1}(N_0 - 2i - 1)\prod_{j=0}^{b-1}(N_0 - 2j - 1)}{d_{\mathrm{hi}}(k)}, \qquad q_{\mathrm{hi}}(k, a) = \frac{\binom{k}{a} N_0^k}{d_{\mathrm{lo}}(k)}.$$

3. **Strong induction for $n \ge N_0$.** Let $S = 10^{12}$. The companion verifier `verify.py` certifies explicit integer vectors $L_{\mathrm{cert}}^{(k)}(t), U_{\mathrm{cert}}^{(k)}(t)$ ($1 \le k \le 7$, with $L_{\mathrm{cert}}^{(1)} = U_{\mathrm{cert}}^{(1)} = S$) satisfying:
   - *(Base)* For all $k \in \{2, \ldots, 7\}$, all $n \in [N_0, 2N_0 - 1]$, and all $t$:
     $L_{\mathrm{cert}}^{(k)}(t)/S \le P_n^{(k)}(t) \le U_{\mathrm{cert}}^{(k)}(t)/S$.
   - *(Closure)* For all $k \in \{2, \ldots, 7\}$ and all $t$:
     $$\frac{L_{\mathrm{cert}}^{(k)}(t)}{S} \le \sum_{a=1}^{k-1} q_{\mathrm{lo}}(k, a) \sum_{(t_a, t_b) \to t} \frac{L_{\mathrm{cert}}^{(a)}(t_a)}{S}\frac{L_{\mathrm{cert}}^{(b)}(t_b)}{S}, \qquad \sum_{a=1}^{k-1} q_{\mathrm{hi}}(k, a) \sum_{(t_a, t_b) \to t} \frac{U_{\mathrm{cert}}^{(a)}(t_a)}{S}\frac{U_{\mathrm{cert}}^{(b)}(t_b)}{S} \le \frac{U_{\mathrm{cert}}^{(k)}(t)}{S},$$
     where $(t_a, t_b) \to t$ sums over all ordered pairs $(t_a, t_b)$ of unlabeled trees of sizes $(a, k - a)$ whose unordered join is $t$.

   We claim $L_{\mathrm{cert}}^{(k)}(t)/S \le P_n^{(k)}(t) \le U_{\mathrm{cert}}^{(k)}(t)/S$ for all $n \ge N_0$ and all $1 \le k \le 7$. The case $k = 1$ is trivial ($P_n^{(1)} = 1$), and $n \in [N_0, 2N_0 - 1]$ holds by *(Base)*. For $n \ge 2N_0$, both children $x = \lfloor n/2 \rfloor$ and $y = \lceil n/2 \rceil$ satisfy $N_0 \le x \le y < n$. Conditioning on whether all $k$ random leaves fall in the left child (prob. $\alpha_n = \binom{x}{k}/\binom{n}{k}$), all in the right child (prob. $\beta_n = \binom{y}{k}/\binom{n}{k}$), or split between both (prob. $1 - \alpha_n - \beta_n$), we obtain the convex combination
   $$P_n^{(k)}(t) = \alpha_n P_x^{(k)}(t) + \beta_n P_y^{(k)}(t) + (1 - \alpha_n - \beta_n) \sum_{a=1}^{k-1} q_n(k, a) \sum_{(t_a, t_b) \to t} P_x^{(a)}(t_a) P_y^{(b)}(t_b).$$
   By the induction hypothesis on $(x, k)$, $(y, k)$, $(x, a)$, $(y, k-a)$, the split bounds $q_{\mathrm{lo}} \le q_n \le q_{\mathrm{hi}}$, and *(Closure)*, each of the three terms lies in $[L_{\mathrm{cert}}^{(k)}(t)/S, U_{\mathrm{cert}}^{(k)}(t)/S]$, and hence so does $P_n^{(k)}(t)$.

4. **Strict positivity for $n \ge N_0$.** Finally, `verify.py` verifies in exact integer arithmetic that for all three representatives $W_j \in \{W_{T_1}, W_{T_2}, W_{C_2}\}$,
   $$\sum_{T':\, \Delta_{W_j}(T') \ge 0} \Delta_{W_j}(T')\, L_{\mathrm{cert}}^{(7)}(T') + \sum_{T':\, \Delta_{W_j}(T') < 0} \Delta_{W_j}(T')\, U_{\mathrm{cert}}^{(7)}(T') > 0$$
   (exact values: $323{,}592{,}971{,}932$, $369{,}091{,}096{,}340$, and $123{,}154{,}456{,}656$, each strictly positive!). Therefore $\mathbb{E}[\Delta_{W_j}(T_m[C])] > 0$, hence $\sum_{T'} N_m(T')\,\Delta_{W_j}(T') > 0$, for every $m \ge N_0$.

Combining (1) and (4), $w_{T_m}(W, h) > m!/7$ (and since both are integers, $w_{T_m}(W, h) \ge m!/7 + 1$) for all $m \ge 7$ and all $W \in \mathcal{O}_1 \cup \mathcal{O}_2 \cup \{W_{C_2}\}$. $\square$

### 3.3. Polynomial-Time Reduction from `PARTITION`

Given an instance of `PARTITION` consisting of positive integers $k_1, \ldots, k_t \in \mathbb{Z}_{>0}$ summing to $2K$ (zeros may be discarded in preprocessing; if $t = 0$ or $K = 0$ it is a trivial YES-instance), construct an instance $(S, T, h, r)$ with $m$ candidates ($C = \{a, b, c, d, e, f, h\}$ and $m - 7$ dummies $x_1, \ldots, x_{m-7}$) and tree $T_m$:
- **Manipulators $T$:** $t$ open votes with even positive integer weights $w_i = 2k_i$ ($i = 1, \ldots, t$), totaling $W_T = 4K$.
- **Target margins for $S$:** set all target margins $d(u, v)$ odd:
  - $d(a, b) = +1$, $d(c, a) = +1$, $d(b, c) = -4K + 1$;
  - for every other pair $(u, v)$ with $u \to v$ in the fixed edges of §3.1, set $d(u, v) = +4K + 1$.
- **McGarvey construction of $S$:** include one baseline ballot of weight $1$ with order $\pi_0 = (0, 1, \ldots, m-1)$ (giving margin $\pm 1$ on every pair). For each pair $u < v$, $d(u, v) - D_{\{\pi_0\}}(u, v) = 2q_{uv}$ is even; let $R$ be any fixed ordering of $X \setminus \{u, v\}$ and $\overline{R}$ its reverse. If $q_{uv} > 0$, add weight-$q_{uv}$ ballots $(u, v, R)$ and $(\overline{R}, u, v)$; if $q_{uv} < 0$, add weight-$|q_{uv}|$ ballots $(v, u, R)$ and $(\overline{R}, v, u)$. Each pair contributes $+2q_{uv}$ to $D_S(u, v)$ and $0$ to every other pair. Thus $|S| \le 1 + m(m-1)$, every weight is a positive integer bounded by $2K + 1$ (polynomial bit-length), and $D_S(u, v) = d(u, v)$ for all $u \neq v$.
- **Threshold:** set $r = \frac{m!/7 + 1}{m!} = \frac{1}{7} + \frac{1}{m!}$ (note $7 \mid m!$ for all $m \ge 7$, so $r$ is a rational with $O(m \log m)$-bit numerator and denominator, clearly in $(0, 1)$).

**No ties ever occur.** Because every $D_S(u, v)$ is odd and every manipulator weight $2k_i$ is even, $D_{S \cup T}(u, v)$ is odd (hence nonzero) for every pair $(u, v)$ and every ballot assignment to $T$. Every fixed edge satisfies $D_{S \cup T}(u, v) \ge (4K + 1) - 4K = +1 > 0$, so the induced tournament always extends the fixed edges of §3.1 regardless of tie-breaking.

**Correctness.**
- *($\Rightarrow$)* Suppose $A \subseteq \{1, \ldots, t\}$ satisfies $\sum_{i \in A} k_i = K$, and let $B = \{1, \ldots, t\} \setminus A$ (so $\sum_{i \in B} k_i = K$). Let every voter $i \in A$ vote $(a, b, c, d, e, f, h, x_1, \ldots, x_{m-7})$ and every voter $i \in B$ vote $(b, c, a, d, e, f, h, x_1, \ldots, x_{m-7})$. Then:
  - $w_T(b > c) = 4K \implies D_{S \cup T}(b, c) = (-4K + 1) + 4K = +1 > 0$ ($b \to c$);
  - $w_T(a > b) = 2K \implies D_{S \cup T}(a, b) = 1 + 2K - 2K = +1 > 0$ ($a \to b$);
  - $w_T(c > a) = 2K \implies D_{S \cup T}(c, a) = 1 + 2K - 2K = +1 > 0$ ($c \to a$).
  Thus the induced tournament is $W_{C_1}$, and by Lemma 4, $\Pr[\text{winner}(T_m) = h] = \frac{1}{7} < \frac{1}{7} + \frac{1}{m!} = r$.
- *($\Leftarrow$)* Suppose some assignment of ballots to $T$ yields induced tournament $W$ with $\Pr[\text{winner}(T_m) = h] < r = \frac{m!/7 + 1}{m!}$, i.e., $w_{T_m}(W, h) < m!/7 + 1$. By Lemma 5, $W$ cannot lie in $\mathcal{O}_1 \cup \mathcal{O}_2 \cup \{W_{C_2}\}$, so $W = W_{C_1}$ (i.e., $a \to b$, $b \to c$, and $c \to a$).
  - Since $b \to c$: $D_{S \cup T}(b, c) = (-4K + 1) + 2w_T(b > c) - 4K > 0 \implies 2w_T(b > c) > 8K - 1 \implies w_T(b > c) = 4K$. Hence *every* voter $i \in T$ ranks $b$ above $c$.
  - Let $A = \{i \in \{1, \ldots, t\} : a >_i b\}$ and $C' = \{i \in \{1, \ldots, t\} : c >_i a\}$. If some $i \in A \cap C'$, then $c >_i a >_i b >_i c$, contradicting that voter $i$'s ballot is a strict linear order. Thus $A \cap C' = \emptyset$.
  - Since $a \to b$: $D_{S \cup T}(a, b) = 1 + 2w_T(A) - 4K > 0 \implies w_T(A) \ge 2K \implies \sum_{i \in A} k_i \ge K$.
  - Since $c \to a$: $D_{S \cup T}(c, a) = 1 + 2w_T(C') - 4K > 0 \implies w_T(C') \ge 2K \implies \sum_{i \in C'} k_i \ge K$.
  - Since $A \cap C' = \emptyset$ and $\sum_{i=1}^t k_i = 2K$, we must have $\sum_{i \in A} k_i = \sum_{i \in C'} k_i = K$. Hence $A$ is a valid partition.

This completes the proof of Part 2 and the Main Theorem. $\square$

---

## 4. Verification Summary

The self-contained, AST-audited script [`verify.py`](verify.py) (imports strictly `{'ast', 'sys'}`, zero floats, zero division, zero modulo, zero bitwise operations) verifies:
1. `M_LE_6_DOMINANCE_OK`: exhaustive identical-vote dominance for $m = 3, 4, 5$ and both balanced tree shapes $T_6^{(A)}, T_6^{(B)}$ at $m = 6$, cross-checked against full $m!$-permutation enumeration on representative tournaments.
2. `QR7_SYMMETRY_AND_TREES_OK`: explicit isomorphism $\phi$ to $\mathrm{QR}_7$, $\mathbb{Z}_3$-orbit equivalence of $\mathcal{O}_1$ and $\mathcal{O}_2$, exact $w_{T'}(W_{C_1}|_C, h) = 720$ on all $11$ unlabeled 7-leaf trees, and full $7! = 5040$ permutation cross-check on $T_7$ ($720, 736, 752, 768$).
3. `M_GE_7_ALL_BALANCED_OK`: exact pure-integer DP positivity for all $7 \le m \le 1199$, base-interval verification for $1200 \le n \le 2399$, closure of the scaled integer certificate $(L_{\mathrm{cert}}, U_{\mathrm{cert}})$ at $S = 10^{12}$, split-bound spot checks at $n \in \{1200, 1201, 2400, 2401\}$, and strict positivity of all three lower-bounded gaps.
4. `MCGARVEY_PARTITION_OK`: exact McGarvey margin construction and zero-tie reduction checks on both a YES-instance (`[3, 1, 1, 2, 2, 1]` at $m = 7, 8$) and all $6^3 = 216$ core ballot profiles of a NO-instance (`[3, 3, 2]` at $m = 7$, minimum $w_{T_7} = 736 \ge 721$).

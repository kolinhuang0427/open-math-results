# Tight Bounds on Krajíček's Real Communication Complexity Problem for $W$-Quadrant Subset Sum and Refutation of Kojevnikov's $MCC^{\mathbf{R}}$ Lemma

## 1. Introduction and Problem Statement

In his 1997 paper introducing real communication complexity (`ECCC TR97-015`; *Math. Logic Quarterly* 44(4):450–458, 1998), Jan Krajíček established exponential lower bounds for tree-like Cutting Planes (and tree-like CP-like proof systems) on Hall's theorem formulas $\mathrm{Hall}_n$ via monotone interpolation by real communication protocols. In Section 5 (*Problems*, p. 11 of `TR97-015`), Krajíček proposed extending this lower bound to tree-like $\mathrm{R}(\mathrm{CP})$-like proof systems operating with disjunctions of at most $W$ CP-inequalities by reducing monotone real communication complexity $MCC_U^{\mathbf{R}}(A)$ to the following decision problem:

> **Krajíček's $W$-Quadrant Subset-Sum Problem (`TR97-015`, §5, p. 11).**
> Fix integers $W \ge 1$ and $n \ge 0$. For $b \in \mathbb{Z}^W$, define the $W$-dimensional orthant
> $$Q(b) := \{x \in \mathbb{Z}^W \mid x_j \le b_j \text{ for all } j \in \{1, \dots, W\}\}.$$
> Player I receives $a, c_1, \dots, c_n \in \mathbb{Z}^W$ and Player II receives $b \in \mathbb{Z}^W$. They wish to compute the Boolean function
> $$F_{W, n}(a, c_1, \dots, c_n;\, b) := \mathbf{1}\!\left[\exists\, I \subseteq \{1, \dots, n\} : a + \sum_{i \in I} c_i \in Q(b)\right].$$
> Let $t(W, n) := CC^{\mathbf{R}}(F_{W, n})$ denote the deterministic real communication complexity of $F_{W, n}$.

Krajíček observed that for any set $A \subseteq \{0, 1\}^N$ defined by a disjunction of $W$ CP-inequalities, $MCC_U^{\mathbf{R}}(A) = O(t(W, n) \log n)$, which via his tree-like protocol lower bound for bipartite perfect matching (`TR97-015`, Theorem 2.5) would yield tree-like $\mathrm{R}(\mathrm{CP})$-like lower bounds of the form
$$\exp\!\left(\Omega\!\left(\frac{n^{1/2}}{t(W, n)^{1/2} \log n}\right)\right).$$
Obtaining any non-trivial lower bound from this reduction requires $t(W, n) = o(n / \log^2 n)$.

In 2007, Arist Kojevnikov (`ECCC TR07-010`, rev. 0 & rev. 1; *SAT 2007*) attempted to bypass $t(W, n)$ altogether by claiming directly (Lemma 2 of `TR07-010`) that every disjunction $X$ of $W$ CP-inequalities satisfies $MCC^{\mathbf{R}}(X) = O(W + \log n)$, asserting an $\exp(\Omega(\sqrt{n / (W \log n + \log^2 n)}))$ lower bound for width-$W$ tree-like $\mathrm{R}(\mathrm{CP})$-like systems (subsequently cited in `Beame et al., ITCS 2018`, `Fleming et al., CCC 2021`, and `Dantchev et al., STACS 2022`).

### Summary of Main Results

In this note we completely determine the asymptotic behavior of $t(W, n)$ for every fixed $W \ge 1$ (including the exact resolution $t(2, n) = \Theta(n)$), establish global upper and lower bounds for all $(W, n)$, and unconditionally refute Kojevnikov's Lemma 2 (`TR07-010`):

1. **Theorem 1 (Sharp Bounds on $t(W, n)$):**
   - For all $n \ge 0$, $t(1, n) = 1$.
   - Exact small values at $W = 2$: $t(2, 0) = 2$ and $t(2, 1) = 3$.
   - **Upper bounds:** For all $W \ge 2$ and $n \ge 0$,
     $$t(W, n) \;\le\; \min\bigl((W - 1)(n + 1) + 1,\; W + 2^n - 1\bigr).$$
     In particular, $t(2, n) \le n + 2$.
   - **Linear lower bound in $n$ (already at $W = 2$):** For all $W \ge 2$ and $n \ge 1$, setting $m := n - \lfloor \log_2 n \rfloor \ge 1$,
     $$t(W, n) \;\ge\; t(2, n) \;\ge\; CC^{\mathbf{R}}(\mathrm{IP}_{2, m}) \;\ge\; \frac{1 - \beta}{2 \log_2\bigl(1 / (1 - 2^{-\beta})\bigr)}\, m \qquad \forall\, \beta \in (0, 1).$$
     Choosing $2^{-\beta} = 3/4$ yields the exact integer inequality $3^m \le 2^{m + 4 t(2, n)}$ and hence
     $$t(W, n) \;\ge\; t(2, n) \;\ge\; \frac{\log_2(3/2)}{4}\bigl(n - \lfloor \log_2 n \rfloor\bigr) \;>\; \frac{n - \lfloor \log_2 n \rfloor}{7} \qquad (\forall\, W \ge 2,\; \forall\, n \ge 1).$$
     (Optimizing $\beta \in (0, 1)$ gives $t(2, n) \ge 0.1469\,(n - \lfloor \log_2 n \rfloor)$.)
   - **Linear lower bound in $W$ (already at $n = 0$):** For all $W \ge 1$ and $n \ge 0$,
     $$t(W, n) \;\ge\; t(W, 0) \;\ge\; CC^{\mathbf{R}}(\mathrm{DISJ}_W) \;\ge\; \frac{1 - \frac{3 + \beta}{2} \log_2(3/2)}{\log_2\bigl(1 / (1 - 2^{-\beta})\bigr)}\, W \qquad \forall\, \beta \in \bigl(0,\; 2/\log_2(3/2) - 3\bigr).$$
     Choosing $\beta = 1/6$ yields $2^{31 W} \le 3^{19 W} \cdot 10^{12 t(W, 0)}$ and hence
     $$t(W, n) \;\ge\; t(W, 0) \;>\; \frac{W}{46} \qquad (\forall\, W \ge 1,\; \forall\, n \ge 0).$$
   - In particular, $t(2, n) = \Theta(n)$, $t(W, n) = \Theta_W(n)$ for every fixed $W \ge 2$, and $\Omega(W + n) \le t(W, n) \le O(W(n + 1))$ uniformly for all $W \ge 2, n \ge 0$ (and $O(W n)$ for $n \ge 1$).

2. **Corollary 2 (Collapse of Krajíček's `TR97-015` §5 Reduction):**
   For every $W \ge 2$, $n^{1/2} / (t(W, n)^{1/2} \log n) = O(1 / \log n) = o(1)$, so Krajíček's `TR97-015` §5 reduction cannot produce any superconstant proof-size lower bound for tree-like $\mathrm{R}(\mathrm{CP})$-like proof systems even at width $W = 2$.

3. **Theorem 3 (Unconditional Refutation of Kojevnikov's Lemma 2, `TR07-010` / *SAT 2007*):**
   - For every $m \ge 1$, there is an explicit disjunction $A_m \subseteq \{0, 1\}^{2m+1}$ of $W = 2$ CP-inequalities on $n = m + 1$ shared variables and $t = m$ private variables ($s = 0$) such that
     $$MCC_U^{\mathbf{R}}(A_m) \;\ge\; CC^{\mathbf{R}}(\mathrm{DISJ}_m) \;>\; \frac{m}{46} \;=\; \Omega(n),$$
     exponentially refuting Kojevnikov's Lemma 2 claim that $MCC^{\mathbf{R}}(X) = O(W + \log n)$.
   - Moreover, for *any* monotone Boolean function $f : \{0, 1\}^m \to \{0, 1\}$ with $U = f^{-1}(1)$ and $V = f^{-1}(0)$, setting $U' := \{0, 1\} \times U$ (upward-closed) and $V' := \{0, 1\} \times V$ (disjoint from $U'$), any real communication protocol solving Task 3 of Krajíček's Definition 3.1 for the same 2-inequality clause $A_m$ even when restricted to $(u, v) \in U' \times V'$ must solve the monotone Karchmer–Wigderson game $R^{\mathrm{mono}}_f$, giving $MCC^{\mathbf{R}}(A_m|_{U' \times V'}) \ge CC^{\mathbf{R}}(R^{\mathrm{mono}}_f)$. For bipartite perfect matching ($f = \mathrm{BPM}$ on $k \times k$ graphs, $m = k^2$), this yields $MCC^{\mathbf{R}}(A_m|_{U' \times V'}) = \Omega(\sqrt{n}/\log n)$, showing Kojevnikov's Lemma 2 cannot be salvaged by restricting to disjoint upward-closed $(U, V)$.
   - We also identify the two concrete gaps in Kojevnikov's proof of Lemma 2 (`TR07-010` rev. 1, pp. 6–7) and provide a strictly minimal $W = 2, n = 2$ counterexample to his inequality (2).

Our lower bounds on $CC^{\mathbf{R}}(\mathrm{IP}_{2, m})$ and $CC^{\mathbf{R}}(\mathrm{DISJ}_W)$ are completely self-contained and require no randomized communication complexity or lifting machinery: both follow from a single elementary **Weighted Half-Mass Contraction Lemma** (Theorem 4.2) proved in half a page.

---

## 2. Preliminaries

### 2.1 Real Communication Protocols

Following Krajíček (`TR97-015`, Definitions 1.1–1.2), let $U, V$ be input sets and $R \subseteq U \times V \times I$ a multifunction (total relation). A **real communication protocol** $P$ of depth $h \ge 0$ is a rooted binary tree of height at most $h$ where:
- Every internal node $q$ is labeled by a pair of functions $\alpha_q : U \to \mathbb{R}$ and $\beta_q : V \to \mathbb{R}$. On input $(u, v) \in U \times V$, the play moves from $q$ to its `0`-child (left) if $\alpha_q(u) > \beta_q(v)$, and to its `1`-child (right) if $\alpha_q(u) \le \beta_q(v)$.
- Every leaf $\ell \in \mathcal{L}(P)$ is labeled by an output $\mathrm{lab}(\ell) \in I$.

For each leaf $\ell \in \mathcal{L}(P)$, let $L_\ell \subseteq U \times V$ be the set of input pairs $(u, v)$ whose root-to-leaf execution reaches $\ell$. Clearly $\{L_\ell\}_{\ell \in \mathcal{L}(P)}$ is a partition of $U \times V$. Protocol $P$ computes $R$ if $(u, v, \mathrm{lab}(\ell)) \in R$ for every $\ell \in \mathcal{L}(P)$ and $(u, v) \in L_\ell$. The **real communication complexity** $CC^{\mathbf{R}}(R)$ is the minimum depth $h$ of a real communication protocol computing $R$. For a Boolean function $f : U \times V \to \{0, 1\}$, $CC^{\mathbf{R}}(f)$ is the minimum depth of a protocol such that $f$ is constant on every leaf set $L_\ell$. Note that negating $f$ (swapping leaf labels $0 \leftrightarrow 1$) preserves $CC^{\mathbf{R}}(f)$, and restricting $f$ to a subset $U' \times V' \subseteq U \times V$ can only decrease $CC^{\mathbf{R}}$.

### 2.2 Standard Boolean Functions

For an integer $m \ge 1$:
- **Inner Product mod 2:** $\mathrm{IP}_{2, m} : \{0, 1\}^m \times \{0, 1\}^m \to \{0, 1\}$ is defined by $\mathrm{IP}_{2, m}(z, y) := \left(\sum_{i=1}^m z_i y_i\right) \bmod 2$. Its $\pm 1$ matrix is $H_{z, y} := (-1)^{\sum_{i=1}^m z_i y_i}$.
- **Set Disjointness:** $\mathrm{DISJ}_W : \{0, 1\}^W \times \{0, 1\}^W \to \{0, 1\}$ is defined by $\mathrm{DISJ}_W(x, y) := \mathbf{1}[\forall j \in [W],\; x_j y_j = 0]$.
- **Universal Index:** $\mathrm{IND}_k : \{0, 1\}^k \times \{0, \dots, k - 1\} \to \{0, 1\}$ is defined by $\mathrm{IND}_k(s, j) := s_j$.

For $x = (x_1, \dots, x_m) \in \{0, 1\}^m$, we write $N(x) := \sum_{i=1}^m x_i 2^{i-1} \in \{0, 1, \dots, 2^m - 1\}$ and $|x| := \sum_{i=1}^m x_i$.

---

## 3. Upper Bounds and Exact Small Values

### Proposition 3.1 ($W = 1$ and General Upper Bounds)
1. For every $n \ge 0$, $t(1, n) = 1$.
2. For every $W \ge 1$ and $n \ge 0$,
   $$t(W, n) \;\le\; \min\bigl((W - 1)(n + 1) + 1,\; W + 2^n - 1\bigr).$$
   In particular, $t(2, n) \le n + 2$ for all $n \ge 0$.

#### Proof
**(1)** For $W = 1$, $a + \sum_{i \in I} c_i \le b$ holds for some $I \subseteq \{1, \dots, n\}$ if and only if
$$a + \sum_{\substack{1 \le i \le n \\ c_i < 0}} c_i \;\le\; b.$$
Player I computes $\alpha := a + \sum_{c_i < 0} c_i$, Player II announces $\beta := b$, and one round decides $\alpha \le \beta$. Thus $t(1, n) \le 1$. Conversely, $F_{1, n}$ is non-constant (for $a = c_1 = \dots = c_n = 0$, $b = 0$ yields $1$ while $b = -1$ yields $0$), so $t(1, n) \ge 1$.

**(2a) Bound $(W - 1)(n + 1) + 1$ by induction on $W$.**
For fixed public parameters $W \ge 1$ and $n \ge 0$, we construct a fixed real communication protocol tree $P_{W, n}$ of depth at most $(W - 1)(n + 1) + 1$ that decides whether $S \cap Q(b) \ne \emptyset$ for any non-empty finite set $S \subseteq \mathbb{Z}^W$ of size $|S| \le 2^n$ held by Player I and any $b \in \mathbb{Z}^W$ held by Player II. Applying $P_{W, n}$ to $S := \{a + \sum_{i \in I} c_i : I \subseteq \{1, \dots, n\}\}$ (which satisfies $1 \le |S| \le 2^n$) yields the bound.

- *Base case $W = 1$:* $P_{1, n}$ consists of a single comparison node: Player I announces $\alpha := \min_{p \in S} p_1 \in \mathbb{Z}$ and Player II announces $\beta := b_1 \in \mathbb{Z}$, outputting `1` on the `1`-child ($\alpha \le \beta$) and `0` on the `0`-child ($\alpha > \beta$). This uses $1 = (1 - 1)(n + 1) + 1$ round.
- *Inductive step $W \ge 2$:* Let $v_1 < v_2 < \dots < v_g$ be the distinct values of the $W$-th coordinate occurring in $S$, where $1 \le g \le |S| \le 2^n$. Player I pads this strictly increasing list to **fixed length $2^n$** by repeating $v_g$:
  $$u_r := v_{\min(r, g)} \in \mathbb{Z} \qquad \text{for } r = 1, \dots, 2^n.$$
  Then $u_1 \le u_2 \le \dots \le u_{2^n}$ is a non-decreasing sequence of genuine integers with $\{u_1, \dots, u_{2^n}\} = \{v_1, \dots, v_g\}$. Define
  $$r^* := \max\bigl(\{0\} \cup \{r \in \{1, \dots, 2^n\} : u_r \le b_W\}\bigr) \in \{0, 1, \dots, 2^n\}.$$
  Starting from the fixed interval $[\mathrm{lo}, \mathrm{hi}] = [0, 2^n]$ (of cardinality $2^n + 1 \le 2^{n+1}$, depending solely on $n$), the two players execute a **fixed** binary search tree over $\{0, 1, \dots, 2^n\}$: while $\mathrm{lo} < \mathrm{hi}$, let $\mathrm{mid} := \lfloor (\mathrm{lo} + \mathrm{hi} + 1) / 2 \rfloor \in \{1, \dots, 2^n\}$; Player I announces $u_{\mathrm{mid}} \in \mathbb{Z}$, Player II announces $b_W \in \mathbb{Z}$, and the players move to the `1`-child and set $\mathrm{lo} \gets \mathrm{mid}$ if $u_{\mathrm{mid}} \le b_W$, or move to the `0`-child and set $\mathrm{hi} \gets \mathrm{mid} - 1$ if $u_{\mathrm{mid}} > b_W$. Since $u$ is non-decreasing, the invariant $r^* \in [\mathrm{lo}, \mathrm{hi}]$ is maintained, and each step replaces an interval of length $L \le 2^k$ by one of length at most $\lceil L / 2 \rceil \le 2^{k-1}$; hence this binary search tree has depth at most $n + 1$, and its structure and leaf index $r^* = \mathrm{lo} = \mathrm{hi}$ depend solely on $n$ and the public transcript.
  - At leaf $r^* = 0$, we have $b_W < u_1 = v_1 \le p_W$ for every $p \in S$, so $S \cap Q(b) = \emptyset$; both players publicly halt at a `0`-leaf and output `0` (using $\le n + 1 \le (W - 1)(n + 1) + 1$ rounds).
  - At any leaf $r^* \ge 1$, both players know $r^* \ge 1$ from the transcript alone, and Player I filters $S$ to the projection
    $$S' := \{(p_1, \dots, p_{W-1}) \in \mathbb{Z}^{W-1} \mid p \in S,\; p_W \le u_{r^*}\}.$$
    Because $v_1 = u_1 \le u_{r^*}$ occurs in $S$, we have $1 \le |S'| \le |S| \le 2^n$. Moreover, for every $p \in S$, $p_W \le b_W \iff p_W \le u_{r^*}$: if $p_W \le u_{r^*}$ then $p_W \le b_W$ since $u_{r^*} \le b_W$, while if $p_W \le b_W$ then $p_W = v_k = u_k$ for some $k \in \{1, \dots, g\} \subseteq \{1, \dots, 2^n\}$, whence $k \le r^*$ and $p_W = u_k \le u_{r^*}$. Hence $S \cap Q(b) \ne \emptyset \iff S' \cap Q(b_1, \dots, b_{W-1}) \ne \emptyset$. Attaching the fixed subtree $P_{W-1, n}$ at every leaf with $r^* \ge 1$, both players move synchronously to coordinate $W - 1$ and complete the decision in at most $(W - 2)(n + 1) + 1$ additional rounds, for a total depth of at most $(n + 1) + (W - 2)(n + 1) + 1 = (W - 1)(n + 1) + 1$.

**(2b) Bound $W + 2^n - 1$ by greedy maximum elimination.**
Without deduplicating, Player I initializes $S_{\mathrm{alive}}$ as the **fixed-size $2^n$-element indexed list** $(p^{(k)})_{k \in A}$ with index set $A = \{0, 1, \dots, 2^n - 1\}$, where $p^{(k)} := a + \sum_{i \in I_k} c_i \in \mathbb{Z}^W$ and $I_0, \dots, I_{2^n - 1}$ is a fixed canonical enumeration of all subsets of $\{1, \dots, n\}$. After any public transcript $w \in \{0, 1\}^*$ (with `1` recording $\alpha \le \beta$ and `0` recording $\alpha > \beta$), let $\#_1(w)$ and $\#_0(w)$ be the numbers of `1`s and `0`s in $w$. Both players track the current coordinate $j := 1 + \#_1(w)$ and the surviving list size $|A| = 2^n - \#_0(w)$, both of which depend **solely on $w$**. The protocol maintains the invariants:
1. every $k \in A$ satisfies $p^{(k)}_1 \le b_1, \dots, p^{(k)}_{j-1} \le b_{j-1}$;
2. no $k \in \{0, \dots, 2^n - 1\} \setminus A$ satisfies $p^{(k)} \in Q(b)$.

While $\#_1(w) < W$ and $\#_0(w) < 2^n$ (so $1 \le j \le W$ and $|A| = 2^n - \#_0(w) \ge 1$), Player I chooses $k^* \in \arg\max_{k \in A} p^{(k)}_j$ (breaking ties by smallest index $k \in A$) and announces $\alpha := p^{(k^*)}_j \in \mathbb{Z}$, while Player II announces $\beta := b_j \in \mathbb{Z}$ (depending solely on $b$ and $w$):
- If $p^{(k^*)}_j \le b_j$ (bit `1`), then $p^{(k)}_j \le p^{(k^*)}_j \le b_j$ for all $k \in A$; $j$ increments by $1$ and $A$ is unchanged.
- If $p^{(k^*)}_j > b_j$ (bit `0`), then $p^{(k^*)} \notin Q(b)$; Player I removes $k^*$ from $A$ (decreasing $|A|$ by $1$) and $j$ is unchanged.

Because $A$ is uniquely determined by $(a, c_1, \dots, c_n)$ and $w$ via deterministic replay of $w$, and halting depends solely on $w$, this defines a valid real communication protocol tree:
- If $\#_1(w) = W$ (and $\#_0(w) \le 2^n - 1$), both players halt publicly at a `1`-leaf and output `1`: then $j = W + 1$ and $|A| = 2^n - \#_0(w) \ge 1$, so invariant (1) gives $p^{(k)} \in Q(b)$ for every $k \in A$.
- If $\#_0(w) = 2^n$ (and $\#_1(w) \le W - 1$), both players halt publicly at a `0`-leaf and output `0`: then $A = \emptyset$, so invariant (2) implies $p^{(k)} \notin Q(b)$ for all $k$.

Every round increments either $\#_1(w)$ or $\#_0(w)$ by $1$. At any `1`-leaf, $|w| = W + \#_0(w) \le W + 2^n - 1$; at any `0`-leaf, $|w| = \#_1(w) + 2^n \le (W - 1) + 2^n = W + 2^n - 1$. Thus the protocol has depth at most $W + 2^n - 1$. $\square$

### Proposition 3.2 (Exact Small Values $t(2, 0) = 2$ and $t(2, 1) = 3$)
1. $t(2, 0) = 2$.
2. $t(2, 1) = 3$.

#### Proof
**(1)** By Proposition 3.1, $t(2, 0) \le 2$. To see $t(2, 0) \ge 2$, restrict $a$ and $b$ to $\{(0, 2), (2, 0)\}$: the $2 \times 2$ truth table of $F_{2, 0}$ is the identity matrix $I_2$. In any $1$-round real protocol with comparison $\alpha(a) \le \beta(b)$, if $\alpha(a_1) \le \alpha(a_2)$, then $\alpha(a_2) \le \beta(b_2)$ implies $\alpha(a_1) \le \beta(b_2)$, so a single comparison cannot produce an induced $I_2$ submatrix (nor its complement). Thus $t(2, 0) = 2$.

**(2)** By Proposition 3.1, $t(2, 1) \le 3$. For the lower bound, we first embed the universal index function $\mathrm{IND}_4 : \{0, 1\}^4 \times \{0, 1, 2, 3\} \to \{0, 1\}$ into $F_{2, 1}$. Map Player II's index $t \in \{0, 1, 2, 3\}$ to the anti-diagonal point $b^{(t)} := (t, 3 - t) \in \mathbb{Z}^2$. Observe that a point $p = (l, 3 - r) \in \mathbb{Z}^2$ (with $0 \le l \le r \le 3$) satisfies $p \le b^{(t)}$ if and only if $l \le t \le r$. Every subset $S \subseteq \{0, 1, 2, 3\}$ is a union of at most $2$ maximal intervals $[l_1, r_1] \cup [l_2, r_2]$ (a 4-element line cannot contain $3$ pairwise non-adjacent elements):
- if $S = \emptyset$, Player I sets $a = (4, 4), c_1 = (0, 0)$;
- if $S = [l_1, r_1]$, Player I sets $a = (l_1, 3 - r_1), c_1 = (0, 0)$;
- if $S = [l_1, r_1] \cup [l_2, r_2]$, Player I sets $a = (l_1, 3 - r_1)$ and $c_1 = (l_2 - l_1, r_1 - r_2)$, so $\{a, a + c_1\} = \{(l_1, 3 - r_1), (l_2, 3 - r_2)\}$.

Hence $F_{2, 1}(a, c_1; b^{(t)}) = \mathbf{1}[t \in S]$, proving $t(2, 1) \ge CC^{\mathbf{R}}(\mathrm{IND}_4)$.

We now show $CC^{\mathbf{R}}(\mathrm{IND}_4) \ge 3$. Suppose for contradiction that a depth-$2$ real communication protocol $P$ computes $\mathrm{IND}_4$ on $\{0, 1\}^4 \times \{0, 1, 2, 3\}$. Since $\mathrm{IND}_4$ is invariant under permuting $\{0, 1, 2, 3\}$, we may relabel the four columns so that Player II's root values satisfy $\beta_{\mathrm{root}}(0) \le \beta_{\mathrm{root}}(1) \le \beta_{\mathrm{root}}(2) \le \beta_{\mathrm{root}}(3)$. Then for every input $s \in \{0, 1\}^4$ held by Player I, there is a cut $r \in \{0, 1, 2, 3, 4\}$ such that all $j < r$ take the `0`-branch ($\alpha_{\mathrm{root}}(s) > \beta_{\mathrm{root}}(j)$, left child $P_0$) and all $j \ge r$ take the `1`-branch ($\alpha_{\mathrm{root}}(s) \le \beta_{\mathrm{root}}(j)$, right child $P_1$).

Consider the depth-$1$ left child $P_0$ restricted to the pair $\{0, 1\}$. Regardless of its leaf labels and ordering of $\beta_{P_0}(0), \beta_{P_0}(1)$, $P_0$ cannot realize both $(1, 0)$ and $(0, 1)$ on $\{0, 1\}$ (for instance, if $\beta_{P_0}(0) \le \beta_{P_0}(1)$ and the `0`/`1` leaves have labels $0/1$, then $\alpha_{P_0} \le \beta_{P_0}(0) \implies \alpha_{P_0} \le \beta_{P_0}(1)$, making $(1, 0)$ impossible; the other labelings and opposite order are symmetric). Fix $(a_0, a_1) \in \{(1, 0), (0, 1)\}$ that $P_0$ cannot realize on $\{0, 1\}$. Symmetrically, fix $(b_2, b_3) \in \{(1, 0), (0, 1)\}$ that $P_1$ cannot realize on $\{2, 3\}$.

Now consider the input $s^* := (a_0, a_1, b_2, b_3) \in \{0, 1\}^4$, and let $r \in \{0, 1, 2, 3, 4\}$ be its root cut:
- If $r \ge 2$, then both $0$ and $1$ enter $P_0$, so $P_0$ must output $(a_0, a_1)$ on $\{0, 1\}$, impossible.
- If $r \le 2$, then both $2$ and $3$ enter $P_1$, so $P_1$ must output $(b_2, b_3)$ on $\{2, 3\}$, impossible.

Since every $r \in \{0, 1, 2, 3, 4\}$ satisfies either $r \ge 2$ or $r \le 2$, no depth-$2$ protocol can compute $\mathrm{IND}_4$. Thus $t(2, 1) \ge 3$, and hence $t(2, 1) = 3$. $\square$

---

## 4. The Weighted Half-Mass Contraction Lemma

We now establish a clean, unified lower-bound engine for deterministic real communication protocols.

### Lemma 4.1 (Total-Order Representation of a Real Comparison)
Let $X$ and $Y$ be finite sets, let $X \sqcup Y := (X \times \{0\}) \cup (Y \times \{1\})$ be their formal disjoint union, and let $\alpha : X \to \mathbb{R}$ and $\beta : Y \to \mathbb{R}$. Then there exists a strict total order $\prec$ on $X \sqcup Y$ such that for all $(x, y) \in X \times Y$:
$$\alpha(x) \le \beta(y) \iff (x, 0) \prec (y, 1) \qquad \text{and} \qquad \alpha(x) > \beta(y) \iff (y, 1) \prec (x, 0).$$

#### Proof
Fix arbitrary strict total orders $<_X$ on $X$ and $<_Y$ on $Y$. Map each $(x, 0) \in X \times \{0\}$ to the triple $(\alpha(x), 0, x)$ and each $(y, 1) \in Y \times \{1\}$ to $(\beta(y), 1, y)$, and define $\prec$ on $X \sqcup Y$ as the lexicographic order on these triples. Because the second coordinates $0 \ne 1$ distinguish $X \times \{0\}$ from $Y \times \{1\}$, the triples are pairwise distinct and $\prec$ is a strict total order. For $x \in X$ and $y \in Y$,
$$(\alpha(x), 0, x) <_{\mathrm{lex}} (\beta(y), 1, y) \iff \bigl(\alpha(x) < \beta(y)\bigr) \lor \bigl(\alpha(x) = \beta(y) \land 0 < 1\bigr) \iff \alpha(x) \le \beta(y),$$
and symmetrically $(y, 1) \prec (x, 0) \iff \alpha(x) > \beta(y)$. $\square$

### Theorem 4.2 (Weighted Half-Mass Contraction Lemma)
Let $X$ and $Y$ be finite sets with formal disjoint union $X \sqcup Y := (X \times \{0\}) \cup (Y \times \{1\})$, and let $\rho_X : X \to (0, \infty)$ and $\rho_Y : Y \to (0, \infty)$ be positive weight ceilings. Let $\mathcal{F}$ be a family of triples $(P, w, v)$ where $P$ is a real communication protocol on $X \times Y$, $w : X \to \mathbb{R}$ satisfies $0 \le w(x) \le \rho_X(x)$, $v : Y \to \mathbb{R}$ satisfies $0 \le v(y) \le \rho_Y(y)$, and the total mass $s(w, v) := \|w\|_1 + \|v\|_1 = \sum_{x \in X} w(x) + \sum_{y \in Y} v(y)$ is strictly positive. For each integer $h \ge 0$, let $\mathcal{F}_h \subseteq \mathcal{F}$ be a family of triples with $\mathrm{depth}(P) \le h$, and let $\Phi_P(w, v) \ge 0$ be a functional on $\mathcal{F}$ (extended by $\Phi_Q(0, 0) := 0$) satisfying:

1. **(Depth filtration):** $\mathcal{F}_h = \{(P, w, v) \in \mathcal{F} : \mathrm{depth}(P) \le h\}$ for every $h \ge 0$ (in particular, $\mathcal{F}_{h - 1} \subseteq \mathcal{F}_h$ for every $h \ge 1$, and $(P, w, v) \in \mathcal{F}_h$ with $\mathrm{depth}(P) = 0$ implies $(P, w, v) \in \mathcal{F}_0$).
2. **(Bilinear envelope):** $\Phi_P(w, v) \le \|w\|_1 \|v\|_1$ for every $(P, w, v) \in \mathcal{F}_h$.
3. **(Root half-mass subadditivity):** For every $h \ge 1$ and every $(P, w, v) \in \mathcal{F}_h$ with $\mathrm{depth}(P) \ge 1$, let $P_0, P_1$ be the `0`- and `1`-subtrees of the root of $P$, and let $\prec$ be the strict total order on $X \sqcup Y$ associated with the root comparison by Lemma 4.1. Whenever $(w, v)$ is decomposed as $w = w_L + w_R$, $v = v_L + v_R$ with $0 \le w_L, w_R \le w$, $0 \le v_L, v_R \le v$, $s(w_L, v_L) = s(w_R, v_R) = s(w, v) / 2$, and
   $$\bigl(w_L(x) v_R(y) > 0 \implies (x, 0) \prec (y, 1)\bigr) \quad \text{and} \quad \bigl(w_R(x) v_L(y) > 0 \implies (y, 1) \prec (x, 0)\bigr),$$
   we have $(P, w_L, v_L), (P, w_R, v_R) \in \mathcal{F}_h$; furthermore $(P_1, w_L, v_R) \in \mathcal{F}_{h-1}$ whenever $s(w_L, v_R) > 0$, $(P_0, w_R, v_L) \in \mathcal{F}_{h-1}$ whenever $s(w_R, v_L) > 0$, and
   $$\Phi_P(w, v) \;\le\; \Phi_P(w_L, v_L) + \Phi_P(w_R, v_R) + \Phi_{P_1}(w_L, v_R) + \Phi_{P_0}(w_R, v_L).$$

Then for every $\beta \in (0, 1)$, setting
$$K_h := \sup_{(P, w, v) \in \mathcal{F}_h} \frac{\Phi_P(w, v)}{s(w, v)^{1 + \beta}}$$
(with the convention $\sup \emptyset := 0$), we have $0 \le K_h < \infty$ and
$$K_h \;\le\; \frac{K_0}{(1 - 2^{-\beta})^h} \qquad \text{for all } h \ge 0.$$

#### Proof
Fix $\beta \in (0, 1)$. First, for every $(P, w, v) \in \mathcal{F}_h$, writing $s := s(w, v) > 0$, we have $s \le S_{\max} := \|\rho_X\|_1 + \|\rho_Y\|_1 < \infty$. By assumption (2) and AM-GM,
$$\frac{\Phi_P(w, v)}{s^{1 + \beta}} \;\le\; \frac{\|w\|_1 \|v\|_1}{s^{1 + \beta}} \;\le\; \frac{s^2 / 4}{s^{1 + \beta}} \;=\; \frac{s^{1 - \beta}}{4} \;\le\; \frac{S_{\max}^{1 - \beta}}{4} \;<\; \infty.$$
Hence $0 \le K_h < \infty$ for all $h \ge 0$ (including when $\mathcal{F}_h = \emptyset$, since $\sup \emptyset = 0$).

Now fix $h \ge 1$. If $\mathcal{F}_h = \emptyset$, then $K_h = 0 \le 2^{-\beta} K_h + K_{h - 1}$ trivially. Otherwise let $(P, w, v) \in \mathcal{F}_h$ with $s := s(w, v) > 0$. If $\mathrm{depth}(P) = 0$, then $(P, w, v) \in \mathcal{F}_0 \subseteq \mathcal{F}_{h-1}$ by (1), so
$$\Phi_P(w, v) \;\le\; K_{h-1}\, s^{1 + \beta} \;\le\; (2^{-\beta} K_h + K_{h-1})\, s^{1 + \beta}.$$

Otherwise $\mathrm{depth}(P) \ge 1$. Let $\prec$ be the strict total order on $X \sqcup Y$ from Lemma 4.1 for the root of $P$, and enumerate $X \sqcup Y$ in $\prec$-order as $e_1 \prec e_2 \prec \dots \prec e_M$ ($M = |X| + |Y|$). Define $\mu(x, 0) := w(x)$ and $\mu(y, 1) := v(y)$, so $\sum_{j=1}^M \mu(e_j) = s > 0$. Let $p \in \{1, \dots, M\}$ be the unique index satisfying
$$\sum_{j < p} \mu(e_j) \;<\; \frac{s}{2} \;\le\; \sum_{j \le p} \mu(e_j).$$
Define $\mu_L(e_j) := \mu(e_j)$ for $j < p$, $\mu_L(e_p) := \frac{s}{2} - \sum_{j < p} \mu(e_j) \in (0, \mu(e_p)]$, $\mu_L(e_j) := 0$ for $j > p$, and $\mu_R(e_j) := \mu(e_j) - \mu_L(e_j)$ for all $j$. Setting $w_L(x) := \mu_L(x, 0)$, $w_R(x) := \mu_R(x, 0)$, $v_L(y) := \mu_L(y, 1)$, $v_R(y) := \mu_R(y, 1)$ gives $0 \le w_L, w_R \le w$, $0 \le v_L, v_R \le v$, $w_L + w_R = w$, $v_L + v_R = v$, and $s(w_L, v_L) = s(w_R, v_R) = s / 2$.

Crucially, because $X \times \{0\}$ and $Y \times \{1\}$ are disjoint, $(x, 0) \ne (y, 1)$ for all $x \in X, y \in Y$:
- If $w_L(x) v_R(y) > 0$, then $(x, 0) = e_i$ with $i \le p$ and $(y, 1) = e_j$ with $j \ge p$; since $(x, 0) \ne (y, 1)$, we have $i \ne j$, hence $i < j$ and $(x, 0) \prec (y, 1)$.
- Symmetrically, if $w_R(x) v_L(y) > 0$, then $(x, 0) = e_i$ with $i \ge p$ and $(y, 1) = e_j$ with $j \le p$; since $i \ne j$, we have $j < i$ and $(y, 1) \prec (x, 0)$.

Thus assumption (3) applies. Let $s_3 := s(w_L, v_R) \ge 0$ and $s_4 := s(w_R, v_L) \ge 0$. Observe that
$$s_3 + s_4 \;=\; (\|w_L\|_1 + \|v_R\|_1) + (\|w_R\|_1 + \|v_L\|_1) \;=\; \|w\|_1 + \|v\|_1 \;=\; s.$$
Because $1 + \beta > 1$ and $s_3 / s,\, s_4 / s \in [0, 1]$, we have
$$s_3^{1 + \beta} + s_4^{1 + \beta} \;=\; s^{1 + \beta}\!\left[\left(\frac{s_3}{s}\right)^{1 + \beta} + \left(\frac{s_4}{s}\right)^{1 + \beta}\right] \;\le\; s^{1 + \beta}\!\left(\frac{s_3}{s} + \frac{s_4}{s}\right) \;=\; s^{1 + \beta}.$$
Applying assumption (3) and the definition of $K_h, K_{h-1}$ (noting that if $s_3 = 0$ then $\Phi_{P_1}(w_L, v_R) = 0 = K_{h-1} s_3^{1+\beta}$, and likewise for $s_4$), we obtain
$$\Phi_P(w, v) \;\le\; K_h\left(\frac{s}{2}\right)^{1 + \beta} + K_h\left(\frac{s}{2}\right)^{1 + \beta} + K_{h-1} s_3^{1 + \beta} + K_{h-1} s_4^{1 + \beta} \;\le\; (2^{-\beta} K_h + K_{h-1})\, s^{1 + \beta}.$$
Dividing by $s^{1 + \beta}$ and taking the supremum over all $(P, w, v) \in \mathcal{F}_h$ yields
$$K_h \;\le\; 2^{-\beta} K_h + K_{h - 1}.$$
Because $K_h < \infty$ and $1 - 2^{-\beta} > 0$, subtracting $2^{-\beta} K_h$ gives $K_h \le (1 - 2^{-\beta})^{-1} K_{h - 1}$. Induction on $h$ completes the proof. $\square$

---

### Corollary 4.3 (Linear Real-CC Lower Bound for Inner Product mod 2)
For every integer $m \ge 1$ and every $\beta \in (0, 1)$,
$$CC^{\mathbf{R}}(\mathrm{IP}_{2, m}) \;\ge\; \frac{1 - \beta}{2 \log_2\bigl(1 / (1 - 2^{-\beta})\bigr)}\, m.$$
In particular, setting $2^{-\beta} = 3/4$ yields $3^m \le 2^{m + 4\, CC^{\mathbf{R}}(\mathrm{IP}_{2, m})}$, and hence for **every** $m \ge 1$,
$$CC^{\mathbf{R}}(\mathrm{IP}_{2, m}) \;\ge\; \frac{\log_2(3/2)}{4}\, m \;>\; \frac{m}{7}.$$

#### Proof
Let $N := 2^m$, $X = Y = \{0, 1\}^m$, $\rho_X \equiv 1$, $\rho_Y \equiv 1$, and $H_{x, y} = (-1)^{\sum_{i=1}^m x_i y_i}$. Let $\mathcal{F}$ consist of all triples $(P, w, v)$ where $P$ is a real communication protocol on $X \times Y$, $w \in [0, 1]^X$, $v \in [0, 1]^Y$, and $s(w, v) > 0$, and set $\mathcal{F}_h := \{(P, w, v) \in \mathcal{F} : \mathrm{depth}(P) \le h\}$ (note $\mathcal{F}_0 \ne \emptyset$). Define
$$\Phi_P(w, v) := \sum_{\ell \in \mathcal{L}(P)} \left|\sum_{(x, y) \in L_\ell} w(x) v(y) H_{x, y}\right|.$$
We verify the hypotheses of Theorem 4.2:
1. Depth filtration holds by definition of $\mathcal{F}_h$.
2. Since $\{L_\ell\}_{\ell \in \mathcal{L}(P)}$ partitions $X \times Y$ and $|H_{x, y}| = 1$, $\Phi_P(w, v) \le \sum_{(x, y) \in X \times Y} w(x) v(y) = \|w\|_1 \|v\|_1$.
3. For $\mathrm{depth}(P) \ge 1$, $\mathcal{L}(P) = \mathcal{L}(P_0) \sqcup \mathcal{L}(P_1)$. For every leaf $\ell \in \mathcal{L}(P_1)$, its leaf set in $P$ is $L_\ell = \{(x, y) : (x, 0) \prec (y, 1)\} \cap L_\ell^{(P_1)}$; since $w_L(x) v_R(y) > 0 \implies (x, 0) \prec (y, 1)$, we have $\Phi_P(w_L, v_R) = \Phi_{P_1}(w_L, v_R)$. Symmetrically, $\Phi_P(w_R, v_L) = \Phi_{P_0}(w_R, v_L)$. Expanding $w(x) v(y) = w_L(x) v_L(y) + w_R(x) v_R(y) + w_L(x) v_R(y) + w_R(x) v_L(y)$ and applying the triangle inequality at each leaf gives assumption (3).

*Base case $K_0$:* For a depth-$0$ protocol, $\mathcal{L}(P)$ has a single leaf $X \times Y$. For any $y, y' \in \{0, 1\}^m$,
$$(H^T H)_{y, y'} \;=\; \sum_{x \in \{0, 1\}^m} (-1)^{\sum_{i=1}^m x_i (y_i + y'_i)} \;=\; \prod_{i=1}^m \bigl(1 + (-1)^{y_i + y'_i}\bigr) \;=\; N \cdot \mathbf{1}[y = y'],$$
so $H^T H = N I_N$ and $\|H v\|_2 = \sqrt{N}\,\|v\|_2$. By Cauchy–Schwarz,
$$\Phi_P(w, v) \;=\; |w^T H v| \;\le\; \|w\|_2 \|H v\|_2 \;=\; \sqrt{N}\,\|w\|_2 \|v\|_2.$$
Since $w(x), v(y) \in [0, 1]$, we have $w(x)^2 \le w(x)$ and $v(y)^2 \le v(y)$, so $\|w\|_2 \|v\|_2 \le \sqrt{\|w\|_1 \|v\|_1} \le s(w, v) / 2$, giving $\Phi_P(w, v) \le \frac{\sqrt{N}}{2}\, s(w, v)$. Combining this with $\Phi_P(w, v) \le \|w\|_1 \|v\|_1 \le s(w, v)^2 / 4$, we obtain for every $\beta \in (0, 1)$:
$$\Phi_P(w, v) \;\le\; \left(\frac{\sqrt{N}}{2}\, s\right)^{1 - \beta} \left(\frac{s^2}{4}\right)^\beta \;=\; \frac{N^{(1 - \beta)/2}}{2^{1 + \beta}}\, s^{1 + \beta}.$$
Hence $K_0 \le N^{(1 - \beta)/2} / 2^{1 + \beta}$.

Now suppose $P$ is a depth-$h$ real protocol computing $\mathrm{IP}_{2, m}$. Then $H_{x, y}$ is constant ($\pm 1$) on each leaf $L_\ell$. Taking $w \equiv 1$ and $v \equiv 1$ (so $s(w, v) = 2 N$), Theorem 4.2 gives
$$N^2 \;=\; \sum_{\ell \in \mathcal{L}(P)} |L_\ell| \;=\; \Phi_P(\mathbf{1}, \mathbf{1}) \;\le\; K_h (2 N)^{1 + \beta} \;\le\; \frac{N^{(1 - \beta)/2}}{2^{1 + \beta} (1 - 2^{-\beta})^h} \cdot 2^{1 + \beta} N^{1 + \beta} \;=\; \frac{N^{(3 + \beta)/2}}{(1 - 2^{-\beta})^h}.$$
Dividing by $N^{(3 + \beta)/2}$ yields $N^{(1 - \beta)/2} \le (1 - 2^{-\beta})^{-h}$, i.e., $h \ge \frac{1 - \beta}{2 \log_2(1 / (1 - 2^{-\beta}))}\, m$.

Finally, taking $\beta = \log_2(4/3) \in (0, 1)$ so that $2^{-\beta} = 3/4$ and $1 - 2^{-\beta} = 1/4$:
$$N^{(1 - \beta)/2} = (2 \cdot 2^{-\beta})^{m/2} = (3/2)^{m/2} \;\le\; 4^h = 2^{2h} \iff 3^m \le 2^{m + 4h}.$$
Since $3^7 = 2187 > 2048 = 2^{11}$, if $h \le m / 7$ then $m + 4h \le 11 m / 7$ and $2^{m + 4h} \le (2^{11})^{m/7} < (3^7)^{m/7} = 3^m$, a contradiction. Therefore $h > m / 7$ for all $m \ge 1$. $\square$

---

### Corollary 4.4 (Linear Real-CC Lower Bound for Set Disjointness)
For every integer $W \ge 1$ and every $\beta \in (0,\, 2 / \log_2(3/2) - 3)$,
$$CC^{\mathbf{R}}(\mathrm{DISJ}_W) \;\ge\; \frac{1 - \frac{3 + \beta}{2}\log_2(3/2)}{\log_2\bigl(1 / (1 - 2^{-\beta})\bigr)}\, W.$$
In particular, setting $\beta = 1/6$ yields $2^{31 W} \le 3^{19 W} \cdot 10^{12\, CC^{\mathbf{R}}(\mathrm{DISJ}_W)}$, and hence for **every** $W \ge 1$,
$$CC^{\mathbf{R}}(\mathrm{DISJ}_W) \;>\; \frac{W}{46}.$$

#### Proof
Let $X = Y = \{0, 1\}^W$, $E := \mathrm{DISJ}_W^{-1}(1) \subseteq X \times Y$, and define the product weight ceilings
$$\rho_X(x) := 2^{-|x|}, \qquad \rho_Y(y) := 2^{-|y|}.$$
Let $\mathcal{F}$ consist of all triples $(P, w, v)$ such that $P$ is a real communication protocol on $X \times Y$ with leaf labels in $\{0, 1\}$, $0 \le w \le \rho_X$, $0 \le v \le \rho_Y$, $s(w, v) > 0$, and $P$ is sound on $1$-leaves over $\mathrm{supp}(w) \times \mathrm{supp}(v)$:
$$\forall\, \ell \in \mathcal{L}_1(P), \qquad \bigl(\mathrm{supp}(w) \times \mathrm{supp}(v)\bigr) \cap L_\ell \;\subseteq\; E,$$
where $\mathcal{L}_1(P) := \{\ell \in \mathcal{L}(P) : \mathrm{lab}(\ell) = 1\}$, and set $\mathcal{F}_h := \{(P, w, v) \in \mathcal{F} : \mathrm{depth}(P) \le h\}$ (note $\mathcal{F}_0 \ne \emptyset$, e.g. with the constant-`0` depth-$0$ protocol). Define
$$\Phi_P(w, v) := \sum_{\ell \in \mathcal{L}_1(P)} \sum_{(x, y) \in L_\ell} w(x) v(y).$$
We verify the hypotheses of Theorem 4.2:
1. Depth filtration holds by definition of $\mathcal{F}_h$.
2. Since $\{L_\ell\}$ partitions $X \times Y$ and $w, v \ge 0$, $\Phi_P(w, v) \le \|w\|_1 \|v\|_1$.
3. For $(P, w, v) \in \mathcal{F}_h$ with $\mathrm{depth}(P) \ge 1$ and any half-mass split $(w, v) = (w_L, v_L) + (w_R, v_R)$, we have $\mathrm{supp}(w_L), \mathrm{supp}(w_R) \subseteq \mathrm{supp}(w)$ and $\mathrm{supp}(v_L), \mathrm{supp}(v_R) \subseteq \mathrm{supp}(v)$, so $(P, w_L, v_L), (P, w_R, v_R) \in \mathcal{F}_h$. Moreover, every $(x, y) \in \mathrm{supp}(w_L) \times \mathrm{supp}(v_R)$ satisfies $(x, 0) \prec (y, 1)$ and therefore reaches leaf $\ell \in \mathcal{L}_1(P_1)$ in $P_1$ if and only if it reaches $\ell$ in $P$; hence $(\mathrm{supp}(w_L) \times \mathrm{supp}(v_R)) \cap L_\ell^{(P_1)} = (\mathrm{supp}(w_L) \times \mathrm{supp}(v_R)) \cap L_\ell \subseteq E$, so $(P_1, w_L, v_R) \in \mathcal{F}_{h-1}$ (when $s(w_L, v_R) > 0$) and $\Phi_P(w_L, v_R) = \Phi_{P_1}(w_L, v_R)$. Symmetrically $(P_0, w_R, v_L) \in \mathcal{F}_{h-1}$ (when $s(w_R, v_L) > 0$) and $\Phi_P(w_R, v_L) = \Phi_{P_0}(w_R, v_L)$. By bilinearity of $\Phi_P(w, v)$, assumption (3) holds with equality.

*Base case $K_0$:* Let $(P, w, v) \in \mathcal{F}_0$. If $P$'s single leaf has label `0`, then $\Phi_P(w, v) = 0$. If it has label `1`, then $A \times B \subseteq E$, where $A := \mathrm{supp}(w)$ and $B := \mathrm{supp}(v)$. Let $S_A := \bigcup_{x \in A} \{j \in [W] : x_j = 1\}$ and $S_B := \bigcup_{y \in B} \{j \in [W] : y_j = 1\}$. Because every $x \in A$ and $y \in B$ are disjoint, $S_A \cap S_B = \emptyset$, so $|S_A| + |S_B| \le W$. Since $0 \le w(x) \le 2^{-|x|}$ and $0 \le v(y) \le 2^{-|y|}$,
$$\|w\|_1 \;\le\; \sum_{x \subseteq S_A} 2^{-|x|} \;=\; \left(\frac{3}{2}\right)^{|S_A|}, \qquad \|v\|_1 \;\le\; \sum_{y \subseteq S_B} 2^{-|y|} \;=\; \left(\frac{3}{2}\right)^{|S_B|},$$
whence $\Phi_P(w, v) = \|w\|_1 \|v\|_1 \le (3/2)^{|S_A| + |S_B|} \le (3/2)^W$. Combining this with $\Phi_P(w, v) \le s(w, v)^2 / 4$ gives, for every $\beta \in (0, 1)$,
$$\Phi_P(w, v) \;\le\; \left(\left(\frac{3}{2}\right)^W\right)^{(1 - \beta)/2} \left(\frac{s^2}{4}\right)^{(1 + \beta)/2} \;=\; \frac{(3/2)^{W(1 - \beta)/2}}{2^{1 + \beta}}\, s^{1 + \beta},$$
so $K_0 \le (3/2)^{W(1 - \beta)/2} / 2^{1 + \beta}$.

Now suppose $P$ is a depth-$h$ real protocol computing $\mathrm{DISJ}_W$. Then $(P, \rho_X, \rho_Y) \in \mathcal{F}_h$, with
$$\|\rho_X\|_1 = \|\rho_Y\|_1 = \sum_{x \in \{0, 1\}^W} 2^{-|x|} = \left(\frac{3}{2}\right)^W, \qquad s(\rho_X, \rho_Y) = 2\left(\frac{3}{2}\right)^W,$$
and
$$\Phi_P(\rho_X, \rho_Y) \;=\; \sum_{(x, y) \in E} 2^{-|x| - |y|} \;=\; \prod_{j=1}^W \left(1 + \frac{1}{2} + \frac{1}{2}\right) \;=\; 2^W.$$
By Theorem 4.2,
$$2^W \;=\; \Phi_P(\rho_X, \rho_Y) \;\le\; K_h \cdot \left(2 \left(\frac{3}{2}\right)^W\right)^{1 + \beta} \;\le\; \frac{(3/2)^{W(3 + \beta)/2}}{(1 - 2^{-\beta})^h}.$$
Taking $\log_2$ yields the first claim for all $\beta \in (0, 2/\log_2(3/2) - 3)$.

Finally, set $\beta = 1/6$. Since $2 \cdot 9^6 = 1{,}062{,}882 > 1{,}000{,}000 = 10^6$, we have $(9/10)^6 > 1/2$, hence $2^{-1/6} < 9/10$ and $(1 - 2^{-1/6})^{-1} < 10$. Substituting into the inequality above gives
$$2^W \;\le\; \left(\frac{3}{2}\right)^{19 W / 12} \cdot 10^h \;\iff\; 2^{31 W} \;\le\; 3^{19 W} \cdot 10^{12 h}.$$
By direct exact integer verification, $2^{31 \cdot 46} > 3^{19 \cdot 46} \cdot 10^{12}$ (as $\log_2(2^{31}/3^{19}) = 31 - 19 \log_2 3 > 0.8857$, while $12 \log_2 10 / 46 < 0.8666$). Thus if $h \le W / 46$, then $12 h \le 12 W / 46$ and $3^{19 W} \cdot 10^{12 h} \le (3^{19 \cdot 46} 10^{12})^{W / 46} < (2^{31 \cdot 46})^{W / 46} = 2^{31 W}$, a contradiction. Hence $h > W / 46$ for all $W \ge 1$. $\square$

---

## 5. Reductions to $F_{W, n}$ and Proof of Theorem 1

### Proposition 5.1 (Exact Reduction of $\mathrm{IP}_{2, m}$ to $F_{2, n}$)
For every integer $n \ge 1$, let $m := n - \lfloor \log_2 n \rfloor \ge 1$. Then
$$t(2, n) \;\ge\; CC^{\mathbf{R}}(\mathrm{IP}_{2, m}).$$

#### Proof
Since $n \ge 2^{\lfloor \log_2 n \rfloor} \ge \lfloor \log_2 n \rfloor + 1$ for every integer $n \ge 1$, we have $1 \le m \le n$. Set $\ell := \lfloor \log_2 m \rfloor \ge 0$; then $\ell \le \lfloor \log_2 n \rfloor$, so $m + \ell \le n$, and by definition of $\ell$, $2^{\ell + 1} > m$, i.e., $m \le 2^{\ell + 1} - 1$. Put $M := 2^{\ell + 1} \ge 2$.

Given an instance $(z, y) \in \{0, 1\}^m \times \{0, 1\}^m$ of $\mathrm{IP}_{2, m}$, the two players construct an instance $(a, c_1, \dots, c_n;\, b)$ of $F_{2, n}$ locally without communication as follows:
- Player I sets $a := (0, 0)$ and defines $n$ vectors in $\mathbb{Z}^2$:
  - for $1 \le i \le m$: $c_i := \bigl(M \cdot 2^{i - 1} + z_i,\; -(M \cdot 2^{i - 1} + z_i)\bigr)$;
  - for $0 \le j \le \ell - 1$: $c_{m + 1 + j} := \bigl(-2^{j + 1},\; 2^{j + 1}\bigr)$;
  - for $m + \ell < r \le n$: $c_r := (0, 0)$.
- Player II sets $T := M \cdot N(y) + 1$ and $b := (T, -T) \in \mathbb{Z}^2$.

Every vector $a + \sum_{r \in I} c_r$ lies on the anti-diagonal $\{(S, -S) : S \in \mathbb{Z}\}$, and $(S, -S) \in Q(T, -T)$ holds if and only if $S \le T$ and $-S \le -T$, i.e., $S = T$. Parametrizing $I \subseteq \{1, \dots, n\}$ by $x \in \{0, 1\}^m$ (indicator of $I \cap \{1, \dots, m\}$) and $k := \sum_{j=0}^{\ell-1} \mathbf{1}[m + 1 + j \in I]\, 2^j \in \{0, 1, \dots, 2^\ell - 1\}$ (with $k = 0$ if $\ell = 0$), the first coordinate of $a + \sum_{r \in I} c_r$ is
$$S(x, k) \;=\; M \cdot N(x) + \Delta(x, k), \qquad \Delta(x, k) := \sum_{i=1}^m z_i x_i - 2k.$$
Thus $F_{2, n}(a, c_1, \dots, c_n;\, b) = 1$ if and only if there exist $x \in \{0, 1\}^m$ and $k \in \{0, \dots, 2^\ell - 1\}$ such that
$$M \cdot \bigl(N(x) - N(y)\bigr) \;=\; 1 - \Delta(x, k).$$
Because $0 \le \sum_{i=1}^m z_i x_i \le m \le M - 1$ and $0 \le 2k \le 2(2^\ell - 1) = M - 2$, we have $2 - M \le \Delta(x, k) \le M - 1$, and therefore
$$2 - M \;\le\; 1 - \Delta(x, k) \;\le\; M - 1.$$
Since $M \ge 2$, the interval $[2 - M, M - 1]$ is contained in $(-M, M)$, whose unique integer multiple of $M$ is $0$. Consequently, $M(N(x) - N(y)) = 1 - \Delta(x, k)$ holds if and only if $N(x) = N(y)$ and $\Delta(x, k) = 1$. By uniqueness of binary representation on $\{0, 1\}^m$, $N(x) = N(y) \iff x = y$. When $x = y$, the equation $\Delta(y, k) = 1$ becomes
$$\sum_{i=1}^m z_i y_i \;=\; 2k + 1.$$
As $k$ ranges over $\{0, 1, \dots, 2^\ell - 1\}$, $2k + 1$ ranges over all odd integers in $\{1, 3, \dots, M - 1\}$. Because $0 \le \sum_{i=1}^m z_i y_i \le m \le M - 1$, such a $k$ exists if and only if $\sum_{i=1}^m z_i y_i \equiv 1 \pmod 2$. Hence $F_{2, n}(a, c_1, \dots, c_n;\, b) = \mathrm{IP}_{2, m}(z, y)$, proving $t(2, n) \ge CC^{\mathbf{R}}(\mathrm{IP}_{2, m})$. $\square$

*Remark 5.2 (Universal Linear Threshold Evaluation).* A variant of Proposition 5.1 with zero auxiliary vectors embeds arbitrary bounded-weight linear threshold evaluation $\mathrm{LTF}_{n, B}(z;\, y, k) := \mathbf{1}[\sum_{i=1}^n z_i y_i \ge k]$ (for $z \in [-B, B]^n$, $y \in \{0, 1\}^n$, $k \in [-nB, nB]$) directly into $F_{2, n}$: set $M := 2 n B + 1$, $a := (0, 0)$, $c_i := (M \cdot 2^{i-1},\; -M \cdot 2^{i-1} - z_i)$, and $b := (M \cdot N(y),\; -M \cdot N(y) - k)$. Any $x$ with $N(x) \le N(y) - 1$ satisfies $M N(x) + \sum z_i x_i \le M N(y) - n B - 1 < M N(y) + k$, forcing $x = y$ and $\sum z_i y_i \ge k$. Taking $B = 1, k = 1$ embeds $\neg\mathrm{DISJ}_n$ directly into $F_{2, n}$ with no $\log n$ loss in $n$.

### Proof of Theorem 1
1. $t(1, n) = 1$ and the upper bounds $t(W, n) \le \min((W-1)(n+1)+1,\, W + 2^n - 1)$ are Proposition 3.1.
2. $t(2, 0) = 2$ and $t(2, 1) = 3$ are Proposition 3.2.
3. For any $W \ge 2$ and $n \ge 1$, any instance of $F_{2, n}$ embeds into $F_{W, n}$ by padding coordinates $3, \dots, W$ of $a, c_1, \dots, c_n, b$ with $0$. Thus $t(W, n) \ge t(2, n) \ge CC^{\mathbf{R}}(\mathrm{IP}_{2, m})$ by Proposition 5.1, and Corollary 4.3 yields the lower bound in $n$.
4. For any $W \ge 1$ and $n \ge 0$, setting $c_1 = \dots = c_n = 0 \in \mathbb{Z}^W$ shows $t(W, n) \ge t(W, 0)$. Restricting $a \in \{0, 1\}^W$ and $b = \bar{y} := (1 - y_1, \dots, 1 - y_W) \in \{0, 1\}^W$ gives $a \in Q(\bar{y}) \iff \forall j \in [W],\; a_j \le 1 - y_j \iff \mathrm{DISJ}_W(a, y) = 1$. Thus $t(W, n) \ge t(W, 0) \ge CC^{\mathbf{R}}(\mathrm{DISJ}_W)$, and Corollary 4.4 yields the lower bound in $W$. $\square$

### Proof of Corollary 2
By Theorem 1, for every fixed $W \ge 2$ and all $n \ge 2$, $t(W, n) \ge t(2, n) > (n - \lfloor \log_2 n \rfloor) / 7 = \Omega(n)$. Substituting into Krajíček's `TR97-015` §5 formula gives
$$\frac{n^{1/2}}{t(W, n)^{1/2} \log n} \;=\; O\!\left(\frac{1}{\log n}\right) \;\xrightarrow{\;n \to \infty\;}\; 0,$$
so $\exp(\Omega(n^{1/2} / (t(W, n)^{1/2} \log n))) = O(1)$. $\square$

---

## 6. Unconditional Refutation of Kojevnikov's Lemma 2 (`ECCC TR07-010` / *SAT 2007*)

Recall Krajíček's Definition 3.1 (`TR97-015`, p. 7; cf. Definition 5 of Kojevnikov `TR07-010`, rev. 1, p. 5): for $N = n + s + t$ and $A \subseteq \{0, 1\}^N$, Player I receives $(u, y) \in \{0, 1\}^n \times \{0, 1\}^s$ and Player II receives $(v, z) \in \{0, 1\}^n \times \{0, 1\}^t$. The **monotone real communication complexity** $MCC_U^{\mathbf{R}}(A)$ is the minimum depth of real communication protocols solving three tasks:
1. Decide whether $(u, y, z) \in A$.
2. Decide whether $(v, y, z) \in A$.
3. **Task 3:** Whenever $(u, y, z) \in A$ and $(v, y, z) \notin A$, either
   - **(Outcome A)** output an index $i \in \{1, \dots, n\}$ such that $u_i = 1 \land v_i = 0$, or
   - **(Outcome B)** output a special symbol certifying that there exists $u' \in \{0, 1\}^n$ with $u' \ge u$ (coordinatewise) and $(u', y, z) \notin A$.
   (Kojevnikov's Definition 5 in `TR07-010`, rev. 1, p. 5 writes Outcome B in the stronger search form *"find some $u'$"* rather than Krajíček's *"learn that there is some $u'$"*, even though Kojevnikov's attempted protocol sends only a single bit for Outcome B. Since finding such a $u'$ is at least as hard as certifying its existence—replacing any $u'$-labeled leaf by the Outcome B symbol preserves protocol depth—Theorem 3 below refutes both versions simultaneously.)

In Lemma 2 of `TR07-010` (rev. 0, p. 7; rev. 1, p. 6; *SAT 2007*), Kojevnikov claimed that for every integer matrix $H : \{0, 1\}^N \to \mathbb{Z}^W$ and every $b \in \mathbb{Z}^W$, letting $X := H^{-1}(\mathbb{Z}^W \setminus Q(b - \mathbf{1}))$ be the set of Boolean assignments satisfying a disjunction of $W$ CP-inequalities $(H \cdot (x, y, z))_j \ge b_j$ (note that Kojevnikov writes $Q_{\mathrm{Koj}}(b) := \{a \in \mathbb{Z}^W : a_j \le b_j - 1\ \forall j\} = Q(b - \mathbf{1})$ in Krajíček's notation), one has
$$MCC^{\mathbf{R}}(X) \;=\; O(W) + O(\log n).$$

### Theorem 3 (Counterexample to Kojevnikov's Lemma 2)
For every integer $m \ge 1$, set $n := m + 1$, $s := 0$, $t := m$, $N := 2m + 1$, and $M := 2^m$. Define the disjunction $A_m \subseteq \{0, 1\}^{2m + 1}$ of $W = 2$ CP-inequalities over variables $x = (x_0, x_1, \dots, x_m) \in \{0, 1\}^{m+1}$ and $z = (z_1, \dots, z_m) \in \{0, 1\}^m$:
$$L_1(x, z):\; -M x_0 + \sum_{i=1}^m 2^{i - 1} x_i - \sum_{i=1}^m 2^{i - 1} z_i \;\ge\; 1 - M,$$
$$L_2(x, z):\; -M x_0 - \sum_{i=1}^m 2^{i - 1} x_i + \sum_{i=1}^m 2^{i - 1} z_i \;\ge\; 1 - M,$$
and let $A_m := \{(x, z) \in \{0, 1\}^{2m + 1} \mid L_1(x, z) \lor L_2(x, z)\}$. Then:
1. *(Unrestricted Def. 3.1 / Kojevnikov Lemma 2)*:
   $$MCC_U^{\mathbf{R}}(A_m) \;\ge\; CC^{\mathbf{R}}(\mathrm{DISJ}_m) \;>\; \frac{m}{46} \;=\; \frac{n - 1}{46} \;=\; \Omega(n).$$
2. *(Restricted to any disjoint upward-closed $(U', V')$)*: For any monotone Boolean function $f : \{0, 1\}^m \to \{0, 1\}$ with $U := f^{-1}(1)$ and $V := f^{-1}(0)$, set $U' := \{0, 1\} \times U \subseteq \{0, 1\}^n$ (upward-closed) and $V' := \{0, 1\} \times V \subseteq \{0, 1\}^n$ (disjoint from $U'$). Any real communication protocol solving Task 3 for $A_m$ even when restricted to $(u, v) \in U' \times V'$ computes the monotone Karchmer–Wigderson relation $R^{\mathrm{mono}}_f$, and therefore
   $$MCC^{\mathbf{R}}\bigl(A_m|_{U' \times V'}\bigr) \;\ge\; CC^{\mathbf{R}}(R^{\mathrm{mono}}_f).$$
   In particular, taking $f = \mathrm{BPM}$ (bipartite perfect matching on $k \times k$ graphs, $m = k^2$), we obtain $MCC^{\mathbf{R}}(A_m|_{U' \times V'}) = \Omega(\sqrt{n} / \log n)$.

#### Proof
Rewrite $L_1$ and $L_2$ as $M(1 - x_0) + N(x_{\ge 1}) - N(z) \ge 1$ and $M(1 - x_0) - N(x_{\ge 1}) + N(z) \ge 1$, where $x_{\ge 1} := (x_1, \dots, x_m)$. We first characterize $\{0, 1\}^{2m+1} \setminus A_m$:
- If $x_0 = 0$, then since $|N(x_{\ge 1}) - N(z)| \le 2^m - 1 = M - 1$, we have $M(1 - x_0) + N(x_{\ge 1}) - N(z) \ge M - (M - 1) = 1$, so $L_1$ holds and $(0, x_{\ge 1}, z) \in A_m$.
- If $x_0 = 1$, then $L_1$ is $N(x_{\ge 1}) > N(z)$ and $L_2$ is $N(x_{\ge 1}) < N(z)$. Both fail if and only if $N(x_{\ge 1}) = N(z)$, i.e., $x_{\ge 1} = z$.

Therefore, for every $(x_0, x_{\ge 1}, z) \in \{0, 1\}^{2m + 1}$,
$$(x_0, x_{\ge 1}, z) \notin A_m \;\iff\; x_0 = 1 \;\land\; x_{\ge 1} = z.$$

**(1)** Let $(w, \eta) \in \{0, 1\}^m \times \{0, 1\}^m$ be an instance of $\mathrm{DISJ}_m$. Player I sets $u := (0, w) \in \{0, 1\}^{m+1}$; Player II sets $\bar{\eta} := (1 - \eta_1, \dots, 1 - \eta_m)$, $v := (1, \bar{\eta}) \in \{0, 1\}^{m+1}$, and $z := \bar{\eta} \in \{0, 1\}^m$. Then:
- $(u, z) = (0, w, \bar{\eta}) \in A_m$ (since $u_0 = 0$);
- $(v, z) = (1, \bar{\eta}, \bar{\eta}) \notin A_m$ (since $v_0 = 1$ and $v_{\ge 1} = z$).

Thus Task 3 applies on every pair $(w, \eta)$:
- Outcome A is valid $\iff \exists j \in \{0, \dots, m\},\; u_j = 1 \land v_j = 0 \iff w \not\le \bar{\eta} \iff \mathrm{DISJ}_m(w, \eta) = 0$ (since $u_0 = 0 < 1 = v_0$).
- Outcome B is valid $\iff \exists u' \ge (0, w)$ with $(u', \bar{\eta}) \notin A_m \iff (1, \bar{\eta}) \ge (0, w) \iff w \le \bar{\eta} \iff \mathrm{DISJ}_m(w, \eta) = 1$.

Hence Outcome A and Outcome B are mutually exclusive and coincide exactly with $\mathrm{DISJ}_m(w, \eta) = 0$ and $\mathrm{DISJ}_m(w, \eta) = 1$, respectively. Any depth-$h$ real protocol solving Task 3 for $A_m$ therefore decides $\mathrm{DISJ}_m$ in $h$ rounds (mapping Outcome B leaves to `1` and Outcome A leaves to `0`), so $MCC_U^{\mathbf{R}}(A_m) \ge CC^{\mathbf{R}}(\mathrm{DISJ}_m) > m / 46$ by Corollary 4.4. (If $s \ge 1$ is desired, simply add $s$ dummy $y$-variables with zero coefficients.)

**(2)** Let $f : \{0, 1\}^m \to \{0, 1\}$ be any monotone Boolean function with $U = f^{-1}(1)$ and $V = f^{-1}(0)$. Clearly $U' = \{0, 1\} \times U$ is upward-closed and disjoint from $V' = \{0, 1\} \times V$. Given $u \in U$ (Player I) and $v \in V$ (Player II), set $\tilde{u} := (0, u) \in U'$, $\tilde{v} := (1, v) \in V'$, and $z := v \in \{0, 1\}^m$. Again $(\tilde{u}, z) \in A_m$ and $(\tilde{v}, z) \notin A_m$. The unique $u' \in \{0, 1\}^{m+1}$ with $(u', z) \notin A_m$ is $u' = (1, v)$. Because $U$ is upward-closed and disjoint from $V$, we cannot have $u \le v$, so $(1, v) \not\ge (0, u)$. Therefore Outcome B is **never** valid on $U' \times V'$, forcing any Task 3 protocol to output an index $i \in \{1, \dots, m\}$ with $u_i = 1 \land v_i = 0$ (as $\tilde{u}_0 = 0 < 1 = \tilde{v}_0$). This directly solves $R^{\mathrm{mono}}_f$.

For $f = \mathrm{BPM}$ on $k \times k$ bipartite graphs ($m = k^2$ variables), Raz–Wigderson (1992, Thm. 4.4) and Raz–Wigderson (1989, Lemma 1.4) yield $C_{1/m}^{\mathrm{pub}}(R^{\mathrm{mono}}_{\mathrm{BPM}}) = \Omega(k)$ (as cited on p. 7 of `TR97-015`). Applying Krajíček's simulation (`TR97-015`, Lemma 1.6, p. 4) with $\epsilon = m^{-1}$ gives $C_{1/m}^{\mathrm{pub}}(R^{\mathrm{mono}}_{\mathrm{BPM}}) \le CC^{\mathbf{R}}(R^{\mathrm{mono}}_{\mathrm{BPM}}) \cdot O(\log m)$, hence $CC^{\mathbf{R}}(R^{\mathrm{mono}}_{\mathrm{BPM}}) = \Omega(k / \log k) = \Omega(\sqrt{n} / \log n)$. $\square$

### Diagnosis of the Two Flaws in Kojevnikov's Proof (`TR07-010`, rev. 1, pp. 6–7)

In Step 3 of his proof of Lemma 2, Kojevnikov assumes $(u, y, z) \in X$ and $(v, y, z) \notin X$, picks a single row $i \in \{1, \dots, W\}$ satisfied by $(u, y, z)$, and writes: *"For all $j$ such that $h_{ij} < 0$ first player assigns $1$ to $u_j$. If for some $u' \ge u$ the triple $(u', y, z) \notin X$, then he communicates one bit of the answer to second player, and they stop if it is equal to $1$. Otherwise, $\sum_{j \in J} h_{ij} u'_j > \sum_{j \in J} h_{ij} v_j$."* Both steps fail:

1. **Private-information gap:** Player I does not know $z$ (held by Player II), so Player I cannot locally determine whether $\exists u' \ge u,\; (u', y, z) \notin X$ and transmit the answer in $1$ bit; that decision problem is precisely Krajíček's $t(W, n)$, which we proved requires $\Omega(n)$ real rounds already at $W = 2$.
2. **Switch-of-satisfied-inequality gap (eq. (2) fails):** Even under the promise that $\forall u' \ge u,\; (u', y, z) \in X$, flipping the negative-coefficient coordinates of row $i$ to $1$ produces a vector $u' \ge u$ that can *falsify* row $i$ while *satisfying* a different row $i' \ne i$, violating $\sum_{j=1}^n h_{ij} u'_j > \sum_{j=1}^n h_{ij} v_j$. Concrete strictly minimal counterexample ($W = 2, n = 2, s = t = 0$):
   $$L_1:\; -2 x_1 + x_2 \ge 1, \qquad L_2:\; x_1 \ge 1, \qquad u = (0, 1),\; v = (0, 0).$$
   Here $(0, 1) \in X$ (satisfied *only* by $L_1$, with value $1 \ge 1$ vs $L_2 = 0 < 1$), $(0, 0) \notin X$ ($L_1 = L_2 = 0$), and *every* $u' \ge u$ lies in $X$: $(0, 1)$ satisfies $L_1$ while $(1, 1)$ satisfies $L_2$ ($1 \ge 1$). Yet flipping the unique negative-coefficient coordinate $x_1$ of $L_1$ yields $u' = (1, 1)$, for which $h_1 \cdot u' = -2 + 1 = -1 < 0 = h_1 \cdot v$, falsifying Kojevnikov's equation (2). (This example is strictly minimal in both $W$ and $n$: at $W = 1$ there is no second row to switch to, while at $n = 1$ flipping $u_1 = 0$ when $h_{i1} < 0$—forced by $h_{i1} u_1 > h_{i1} v_1$—forces $v_1 = 1 = u'_1$, contradicting $(u', y, z) \in X$ since $(v, y, z) \notin X$.)

*Consequence for proof complexity:* Because Theorems 3 and 4 of `TR07-010` rev. 1 (and Theorem 5 of rev. 0) all rely directly on Lemma 2, the claimed $\exp(\Omega(\sqrt{n / (W \log n + \log^2 n)}))$ lower bound for *unbounded-weight* bounded-width $W$ tree-like $\mathrm{R}(\mathrm{CP})$-like systems on $\mathrm{Hall}_n$ is unproved by that argument; obtaining superpolynomial size lower bounds for unbounded-weight bounded-width tree-like $\mathrm{R}(\mathrm{CP})$ (even at width $W = 2$)—as well as for unbounded-weight Stabbing Planes, which by `[BFI+18]` is polynomially equivalent to *unrestricted-width* tree-like $\mathrm{R}(\mathrm{CP})$ (where clause width corresponds to Stabbing Planes depth)—requires methods that bypass Krajíček's $MCC_U^{\mathbf{R}}$ framework. (By contrast, the bounded-weight lower bounds for $\mathrm{SP}^*$ in `[FGI+21]` proceed via simulation by Cutting Planes and are unaffected.)

---

## 7. Open Questions

1. **Simultaneous $(W, n)$ scaling of $t(W, n)$:** We proved $\Omega(W + n) \le t(W, n) \le \min((W - 1)(n + 1) + 1,\, W + 2^n - 1)$ for all $W \ge 2, n \ge 0$. When both $W$ and $n$ grow (e.g., $W = n$), is $t(W, n) = \Theta(W + n)$ or $\Theta(W n)$? (Note that the $1$-set of $F_{W, n}$ is a union of $2^n$ intersections of $W$ Ferrers graphs; since each $1$-monochromatic intersection of $W$ Ferrers graphs for $\mathrm{IP}_{2, M}$ is a single leaf of a depth-$W$ real protocol and hence has size at most $2^{2M} (3/2)^{-M/2} \cdot 4^W$ by Corollary 4.3, no reduction can embed $\mathrm{IP}_{2, M}$ into $F_{W, n}$ with $M = \omega(n + W)$.)
2. **Exact leading constant of $t(2, n)$:** We showed $0.1469\, n - O(\log n) \le t(2, n) \le n + 2$, and exact values $t(2, 0) = 2$, $t(2, 1) = 3$. Is $t(2, n) = n + 2$ for all $n \ge 0$, or does $t(2, n) \le c n$ for some $c < 1$?

---

## References

- **[BFI+18]** P. Beame, N. Fleming, R. Impagliazzo, A. Kolokolova, D. Pankratov, T. Pitassi, and R. Robere. *Stabbing Planes*. Proc. 9th ITCS (2018); ECCC Report TR17-151 (rev. 3, 2023).
- **[DGGM22]** S. Dantchev, N. Galesi, A. Ghani, and B. Martin. *Depth Lower Bounds in Stabbing Planes for Combinatorial Principles*. Proc. STACS 2022, LIPIcs Vol. 219, pp. 24:1–24:18; `arXiv:2102.07622`.
- **[FGI+21]** N. Fleming, M. Göös, R. Impagliazzo, T. Pitassi, R. Robere, L.-Y. Tan, and A. Wigderson. *On the Power and Limitations of Branch and Cut*. Proc. CCC 2021, LIPIcs Vol. 200, pp. 6:1–6:30; ECCC Report TR21-012; `arXiv:2102.05019`.
- **[Koj07]** A. Kojevnikov. *Improved Lower Bounds for tree-like Resolution over Linear Inequalities*. Proc. 10th SAT (2007); ECCC Report TR07-010 (rev. 0 & rev. 1, 2007).
- **[Kra97]** J. Krajíček. *Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic*. Journal of Symbolic Logic, 62(2):457–486, 1997.
- **[Kra98a]** J. Krajíček. *Discretely ordered modules as a first-order extension of the cutting planes proof system*. Journal of Symbolic Logic, 63(4):1582–1596, 1998.
- **[Kra98b]** J. Krajíček. *Interpolation by a game*. Mathematical Logic Quarterly, 44(4):450–458, 1998; ECCC Report TR97-015 (1997).
- **[RW89]** R. Raz and A. Wigderson. *Probabilistic communication complexity of Boolean relations*. Proc. 30th IEEE FOCS (1989), pp. 562–567.
- **[RW92]** R. Raz and A. Wigderson. *Monotone circuits for matching require linear depth*. Journal of the ACM, 39(3):736–744, 1992.


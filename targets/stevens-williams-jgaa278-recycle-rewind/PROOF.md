# Complete Proof of Question 1 and Conjecture 1 (Stevens & Williams 2012, *JGAA* 16(4), p. 806)

> **Disclaimer:** All proofs and computational checks in this document are **not externally peer-reviewed and not formalized in Lean 4**.

- **Target:** Brett Stevens and Aaron Williams, *"Hamilton Cycles in Restricted and Incomplete Rotator Graphs"*, *Journal of Graph Algorithms and Applications* (JGAA) **16**(4):785–810, 2012 (`doi:10.7155/jgaa.00278`, §7.1 *The Recycling Question*, `Question 1` and `Conjecture 1`, pp. 806–807 / PDF pp. 22–23).
- **Results proved:**
  - **Theorem A** gives an exact necessary and sufficient condition answering `Question 1` for every $n \ge 3$ and every Hamilton sequence $S$ of $\mathcal{G}_{n-1}$.
  - **Theorem B** proves by self-contained induction on $k \ge 2$ that the canonical rewind sequence $W_k$ is a Hamilton sequence for $\mathcal{G}_k$ ending in $(k, k)$ and satisfies Theorem A's condition.
  - **Corollary** settles `Conjecture 1` affirmatively for **all** $n \ge 3$ (starting at $W_2 = (2, 2)$).
- **Non-claims:** The additional open problems in §7.2 (items 1–5, pp. 807–808) are not addressed here.

---

## 1. Definitions and Notation

Fix an integer $m \ge 2$. Let $\Pi_m$ denote the set of permutations of $\{1, \dots, m\}$ written as strings $p = p_1 p_2 \cdots p_m$. For $2 \le r \le m$, the prefix-rotation $\sigma_r : \Pi_m \to \Pi_m$ acts on the right by
$$(p_1 p_2 \cdots p_r p_{r+1} \cdots p_m)\,\sigma_r = p_2 \cdots p_r p_1 p_{r+1} \cdots p_m.$$
The **rotator graph** $\mathcal{G}_m$ is the directed Cayley graph on $\Pi_m$ with arcs $p \to p\,\sigma_r$ for $r \in \{2, \dots, m\}$. For $R \subseteq \{2, \dots, n\}$, the **restricted rotator graph** $\mathcal{R}_n(R)$ keeps only arcs with $r \in R$. A **Hamilton sequence** for $\mathcal{G}_m$ (or $\mathcal{R}_n(R)$) is a sequence $S = (r_1, \dots, r_L)$ of rotation lengths (so $L = m!$, or $n!$) such that starting from any vertex $x_0$, the walk $x_0 \xrightarrow{\sigma_{r_1}} x_1 \to \cdots \xrightarrow{\sigma_{r_L}} x_L$ visits all vertices exactly once and closes with $x_L = x_0$. Because both $\mathcal{G}_m$ and $\mathcal{R}_n(R)$ are directed Cayley graphs (vertex-transitive under alphabet relabeling, which commutes with every $\sigma_r$), whether $S$ is a Hamilton sequence is independent of the starting vertex $x_0$.

- For $n \ge 3$ and $r \in \{2, \dots, n-1\}$, define
  $$\mathrm{recycle}_n(r) = (\,n,\, n,\, \underbrace{n-1, \dots, n-1}_{r-1},\, \underbrace{n, \dots, n}_{n-r-1}\,)$$
  of length $2 + (r-1) + (n-r-1) = n$. For a sequence $S = (r_1, \dots, r_L)$ with $r_t \in \{2, \dots, n-1\}$ and $\max(S) = n - 1$, $\mathrm{recycle}_n(S)$ is the concatenation $\mathrm{recycle}_n(r_1) \cdots \mathrm{recycle}_n(r_L)$ of length $nL$, using only rotations in $\{n-1, n\}$.
- For $k \ge 3$ and a sequence $S = (T, k-1, k-1)$ with $\max(S) = k-1$, define (with default parameters $n = m = k$)
  $$\mathrm{rewind}(S) = (\,T, k-1, k,\; \underbrace{T, k,\; \dots,\; T, k}_{k-2\text{ copies}},\; T, k-1, k,\; \underbrace{k, \dots, k}_{k-2\text{ copies}}\,).$$
  The **canonical rewind sequences** are defined recursively by $W_2 = (2, 2)$ and $W_k = \mathrm{rewind}(W_{k-1})$ for $k \ge 3$.

---

## 2. Bijection and Block Decomposition of $\mathrm{recycle}_n(r)$

Fix $n \ge 3$. For any $x \in \Pi_n$, write $x = \alpha \, n \, \beta$ uniquely (with $\alpha, \beta$ strings over $\{1, \dots, n-1\}$), and define
$$\kappa(x) = |\alpha| + 1 \in \{1, \dots, n\}, \qquad u(x) = \beta \alpha \in \Pi_{n-1}.$$

**Fact 1 (Bijection).** The map $x \mapsto (u(x), \kappa(x))$ is a bijection $\Pi_n \xrightarrow{\sim} \Pi_{n-1} \times \{1, \dots, n\}$.

*Proof.* Given $(u, k) \in \Pi_{n-1} \times \{1, \dots, n\}$, splitting $u$ into its first $n - k$ symbols $\beta$ and its last $k - 1$ symbols $\alpha$ yields the unique $x = \alpha \, n \, \beta \in \Pi_n$ with $\kappa(x) = k$ and $u(x) = \beta\alpha = u$. $\square$

**Lemma 1 (Exact trace of one recycle block).** Let $n \ge 3$, $p = p_1 p_2 \cdots p_{n-1} \in \Pi_{n-1}$, and $r \in \{2, \dots, n-1\}$. Let $x^{(0)}, x^{(1)}, \dots, x^{(n)}$ be the sequence of strings obtained by starting at $x^{(0)} = n \cdot p$ and successively applying the $n$ rotations of $\mathrm{recycle}_n(r)$. Then $x^{(n)} = n \cdot (p\,\sigma_r)$, and the $n$ pairs $\{(u(x^{(s)}), \kappa(x^{(s)})) : 0 \le s \le n-1\}$ are given (in exact step order) by:
1. **Head ($s = 0, 1, 2$):** $(p, 1),\; (p, n),\; (p, n-1)$.
2. **Middle ($s = 1 + i$ for $i = 2, \dots, r-1$; empty if $r = 2$):** $(p\,\sigma_i,\; n - i)$.
3. **Tail ($s = r + 1 + \ell$ for $\ell = 0, \dots, n - r - 2$; empty if $r = n-1$):** $(p\,\sigma_r,\; n - r - \ell)$, sweeping $(p\,\sigma_r, k)$ for $k \in \{2, \dots, n - r\}$.

*(Boundary check: when $n = 3$, necessarily $r = 2$, both Middle and Tail are empty, and Head emits the three pairs $(p, 1), (p, 3), (p, 2)$ before landing at $3 \cdot (p\,\sigma_2)$.)*

*Proof.* Compute each step directly:
- $s = 0$: $x^{(0)} = n\, p_1 p_2 \cdots p_{n-1}$, so $(u, \kappa) = (p, 1)$.
- $s = 1$ ($\sigma_n$): $x^{(1)} = p_1 p_2 \cdots p_{n-1}\, n$, so $(u, \kappa) = (p, n)$.
- $s = 2$ ($\sigma_n$): $x^{(2)} = p_2 p_3 \cdots p_{n-1}\, n\, p_1$, so $(u, \kappa) = (p_1 p_2 \cdots p_{n-1}, n-1) = (p, n-1)$.
- $s = 2 + j$ for $j \in \{0, 1, \dots, r-1\}$ (after $j$ applications of $\sigma_{n-1}$ to $x^{(2)}$): we show by induction on $j$ that
  $$x^{(2+j)} = p_{j+2} p_{j+3} \cdots p_{n-1}\, n\, p_2 p_3 \cdots p_{j+1}\, p_1$$
  (where the prefix $p_{j+2} \cdots p_{n-1}$ is empty when $j = n - 2$, and $p_2 \cdots p_{j+1}$ is empty when $j = 0$). The base $j = 0$ is $x^{(2)}$. For $0 \le j \le r - 2$, since $r \le n - 1$ we have $j + 2 \le n - 1$, so the prefix before $n$ is nonempty and starts with $p_{j+2}$, while the $n$-th symbol is $p_1$; applying $\sigma_{n-1}$ keeps $p_1$ in position $n$ and moves $p_{j+2}$ to position $n - 1$ (immediately before $p_1$), giving $x^{(2+j+1)}$.

  For each $j \in \{1, \dots, r-1\}$, setting $i = j + 1 \in \{2, \dots, r\}$, the prefix before $n$ has length $(n - 1) - i$, so $\kappa(x^{(1+i)}) = n - i$, and the suffix after $n$ followed by the prefix before $n$ is
  $$u(x^{(1+i)}) = p_2 \cdots p_i\, p_1\, p_{i+1} \cdots p_{n-1} = p\,\sigma_i.$$
  The values $i = 2, \dots, r - 1$ give the Middle steps $s = 3, \dots, r$, and $i = r$ gives $x^{(r+1)}$ with $(u, \kappa) = (p\,\sigma_r, n - r)$.
- $s = r + 1 + \ell$ for $\ell \in \{0, 1, \dots, n - r - 1\}$ (after $\ell$ applications of $\sigma_n$ to $x^{(r+1)}$): whenever $\kappa(x) \ge 2$, writing $x = c\alpha' n \beta$ gives $x\,\sigma_n = \alpha' n \beta c$, leaving $u(x\,\sigma_n) = (\beta c)\alpha' = \beta(c\alpha') = u(x)$ unchanged and decreasing $\kappa$ by $1$. Since $\kappa(x^{(r+1)}) = n - r$ and $n - r - \ell \ge 2$ for $0 \le \ell \le n - r - 2$, we obtain $(u(x^{(r+1+\ell)}), \kappa(x^{(r+1+\ell)})) = (p\,\sigma_r, n - r - \ell)$ for all $0 \le \ell \le n - r - 1$. In particular, at $\ell = n - r - 1$ (i.e., $s = n$), we get $(u(x^{(n)}), \kappa(x^{(n)})) = (p\,\sigma_r, 1)$, so $x^{(n)} = n \cdot (p\,\sigma_r)$. $\square$

*(Remark: $x^{(n)} = n \cdot (p\,\sigma_r)$ recovers Lemma 2 of Stevens & Williams, p. 797, for strings beginning with $n$.)*

---

## 3. Theorem A: Exact Solution to Question 1

**Theorem A.** Let $n \ge 3$, and let $S = (r_1, \dots, r_L)$ ($L = (n-1)!$, $r_t \in \{2, \dots, n-1\}$) be a Hamilton sequence for $\mathcal{G}_{n-1}$. Fix a Hamilton cycle $p^{(0)} \xrightarrow{\sigma_{r_1}} p^{(1)} \xrightarrow{\sigma_{r_2}} \cdots \xrightarrow{\sigma_{r_L}} p^{(L)} = p^{(0)}$ traced by $S$, and for each $p \in \Pi_{n-1}$ let $\mathrm{out}_S(p)$ and $\mathrm{in}_S(p)$ denote the unique rotation lengths of the arc leaving $p$ and entering $p$ in that cycle. Then $\mathrm{recycle}_n(S)$ is a Hamilton sequence for $\mathcal{R}_n(\{n-1, n\})$ **if and only if**
$$\forall p \in \Pi_{n-1},\; \forall i \in \{2, \dots, \mathrm{out}_S(p) - 1\},\qquad \mathrm{in}_S(p\,\sigma_i) > i. \tag{$\star$}$$

*(Note: When $n \ge 3$, any Hamilton cycle of $\mathcal{G}_{n-1}$ has $\max(S) = n - 1$, or else the cycle uses only rotations in $\{2, \dots, n-2\}$ and fixes position $n - 1$, impossible since $(n-1)! > (n-2)!$. Thus $\mathrm{recycle}_n(S)$ is always defined and uses only rotations in $\{n-1, n\}$.)*

*Proof.* By vertex-transitivity of $\mathcal{R}_n(\{n-1, n\})$, $\mathrm{recycle}_n(S)$ is a Hamilton sequence iff starting from $x_0 = n \cdot p^{(0)}$ yields a cycle visiting all $n!$ distinct vertices of $\Pi_n$. By Lemma 1 and induction on $t = 1, \dots, L$, block $t$ starts at $n \cdot p^{(t-1)}$ and ends at $n \cdot p^{(t)}$, so after all $nL = n!$ steps the walk closes at $n \cdot p^{(L)} = n \cdot p^{(0)} = x_0$. By Fact 1, the walk visits all $n!$ vertices exactly once iff the $n!$ pairs $(u, k)$ emitted across the $L$ blocks are pairwise distinct.

Inspect all pairs among the three types (`Head`, `Middle`, `Tail`) from Lemma 1:
1. **Head vs Head:** Block $t$ emits $(p^{(t-1)}, k)$ for $k \in \{1, n-1, n\}$. Since $n \ge 3$, the three values $1, n-1, n$ are distinct; since $p^{(0)}, \dots, p^{(L-1)}$ are pairwise distinct, all Head pairs are distinct.
2. **Head vs Middle / Head vs Tail:** Head pairs have $k \in \{1, n-1, n\}$. Middle pairs have $k = n - i$ with $2 \le i \le r_t - 1 \le n - 2$, so $k \in \{2, \dots, n - 2\}$. Tail pairs have $k \in \{2, \dots, n - r_t\} \subseteq \{2, \dots, n - 2\}$ (since $r_t \ge 2$). Hence Head is disjoint from both Middle and Tail.
3. **Tail vs Tail:** Block $t$ emits $(p^{(t)}, k)$ for $k \in \{2, \dots, n - r_t\}$. Since $p^{(1)}, \dots, p^{(L)}$ are pairwise distinct, all Tail pairs are distinct.
4. **Middle vs Middle:** If block $t$ (at $p = p^{(t-1)}$ with $i \in \{2, \dots, r_t - 1\}$) and block $t'$ (at $p' = p^{(t'-1)}$ with $i' \in \{2, \dots, r_{t'} - 1\}$) emit the same pair $(y, k)$, then $n - i = k = n - i'$ gives $i = i'$, and $p\,\sigma_i = y = p'\,\sigma_i$ gives $p = p'$ (as $\sigma_i$ is a bijection on $\Pi_{n-1}$), hence $t = t'$ and $i = i'$. All Middle pairs are distinct.
5. **Middle vs Tail:** A Middle pair $(p\,\sigma_i, n - i)$ (with $p \in \Pi_{n-1}$, $2 \le i \le \mathrm{out}_S(p) - 1$) equals a Tail pair $(y, k)$ (with $y \in \Pi_{n-1}$, $2 \le k \le n - \mathrm{in}_S(y)$) iff $y = p\,\sigma_i$ and $2 \le n - i \le n - \mathrm{in}_S(y)$. Since $i \le \mathrm{out}_S(p) - 1 \le n - 2$, the inequality $2 \le n - i$ holds automatically, so a collision occurs iff $\mathrm{in}_S(p\,\sigma_i) \le i$.

Thus the $n!$ pairs are pairwise distinct iff ($\star$) holds. $\square$

*(Remarks: Condition ($\star$) immediately recovers Theorem 12 of Stevens & Williams, p. 806: if $\mathrm{out}_S, \mathrm{in}_S \in \{n-2, n-1\}$, the only possible violation is $i = n - 2$ with $\mathrm{out}_S(p) = n - 1$ and $\mathrm{in}_S(p\,\sigma_{n-2}) = n - 2$, which would force $p$ to have both $\sigma_{n-2}$ and $\sigma_{n-1}$ leaving it, impossible. Condition ($\star$) also reproduces the paper's $\mathcal{G}_4$ counterexample on p. 807, $S = (3,3,2,3,4,2,3,4,2,3,3,4,4,2,3,3,2,3,4,4,4,3,4,4)$: from $p^{(0)} = 4321$, the vertex $p = 3421$ has $\mathrm{out}_S(3421) = 4$, and at $i = 3$ we get $p\,\sigma_3 = 4231$ with $\mathrm{in}_S(4231) = 2 \le 3$ (from $2431 \xrightarrow{\sigma_2} 4231$), predicting the exact colliding node $(4231, 2) = 15423$ printed on p. 807; the remaining two violations in $S$ yield colliding nodes $35412$ and $25431$.)*

---

## 4. Theorem B: Structure and Invariant of $W_k$ (Proving Conjecture 1)

**Theorem B.** For every integer $k \ge 2$, the canonical rewind sequence $W_k$ satisfies:
1. $W_k$ has length $k!$, all entries in $\{2, \dots, k\}$, last two entries $(k, k)$, and is a Hamilton sequence for $\mathcal{G}_k$.
2. Writing $\mathrm{out}_k(p)$ and $\mathrm{in}_k(p)$ for the unique outgoing and incoming rotation lengths at $p \in \Pi_k$ along the Hamilton cycle of $\mathcal{G}_k$ traced by $W_k$ from $e_k = k(k-1)\cdots 1$:
   $$\forall p \in \Pi_k,\; \forall i \in \{2, \dots, \mathrm{out}_k(p) - 1\},\qquad \mathrm{in}_k(p\,\sigma_i) > i. \tag{$\star_k$}$$

*Proof.* By induction on $k \ge 2$.

**Base case ($k = 2$).** $W_2 = (2, 2)$ has length $2! = 2$, entries in $\{2\}$, ends in $(2, 2)$, and traces $21 \xrightarrow{\sigma_2} 12 \xrightarrow{\sigma_2} 21$, a Hamilton cycle of $\mathcal{G}_2$. Since $\mathrm{out}_2(p) = 2$ for every $p \in \Pi_2$, the interval $\{2, \dots, \mathrm{out}_2(p) - 1\}$ is empty, so ($\star_2$) holds vacuously.

**Inductive step ($k - 1 \to k$, for $k \ge 3$).** Assume (1) and (2) hold for $k - 1$. Write $W_{k-1} = (T, k-1, k-1)$, where $m := |T| = (k-1)! - 2 \ge 0$ (note $m = 0$ when $k = 3$). By definition,
$$W_k = (\,T, k-1, k,\; \underbrace{T, k,\; \dots,\; T, k}_{k-2\text{ copies}},\; T, k-1, k,\; \underbrace{k, \dots, k}_{k-2\text{ copies}}\,).$$
Its length is $2(m + 2) + (k - 2)(m + 1) + (k - 2) = k(m + 2) = k(k-1)! = k!$, and all entries lie in $\{2, \dots, k\}$. For $k = 3$, $W_3 = (2, 3, 3, 2, 3, 3)$ ends in $(3, 3)$; for $k \ge 4$, the finishing tail has $k - 2 \ge 2$ copies of $k$, so $W_k$ ends in $(k, k)$.

Let $q^{(0)} \to q^{(1)} \to \cdots \to q^{(m)} \to q^{(m+1)} \to q^{(0)}$ be the Hamilton cycle of $\mathcal{G}_{k-1}$ traced by $W_{k-1}$ starting at $q^{(0)} = e_{k-1} = (k-1, \dots, 1)$, so $T$ traces $q^{(0)} \to \cdots \to q^{(m)}$, $q^{(m)} \xrightarrow{\sigma_{k-1}} q^{(m+1)}$, and $q^{(m+1)} \xrightarrow{\sigma_{k-1}} q^{(0)}$. Since $\sigma_{k-1}$ rotates length $k-1$ left by $1$, its inverse sends $(z_1, \dots, z_{k-1}) \mapsto (z_{k-1}, z_1, \dots, z_{k-2})$. Because $T$ consists purely of prefix-rotations in $\{2, \dots, k-1\}$ and $(T, k-1, k-1)$ fixes $q^{(0)}$, the net action of $T$ on any length-$k$ string $y = (y_1, \dots, y_{k-1}, y_k)$ is $\sigma_{k-1}^{-2}$ on its first $k - 1$ positions (leaving $y_k$ fixed), and the net action of $(T, k-1)$ is $\sigma_{k-1}^{-1}$ on its first $k - 1$ positions (leaving $y_k$ fixed). Consequently, for every $y = (y_1, \dots, y_{k-1}, y_k) \in \Pi_k$:
$$\begin{aligned}
y &\xrightarrow{T, k-1} (y_{k-1},\; y_1, \dots, y_{k-3},\; y_{k-2},\; y_k), \\
y &\xrightarrow{T, k-1, k} (y_1, \dots, y_{k-2},\; y_k,\; y_{k-1}), \\
y &\xrightarrow{T, k} (y_{k-1},\; y_1, \dots, y_{k-3},\; y_k,\; y_{k-2}).
\end{aligned}$$
*(When $k = 3$, $T$ is empty, $y = (y_1, y_2, y_3)$, and these read $(y_2, y_1, y_3)$, $(y_1, y_3, y_2)$, and $(y_2, y_3, y_1)$, all exact.)*

Define $a_0, a_1, \dots, a_{k-1} \in \Pi_k$ and $m_1, \dots, m_{k-2} \in \Pi_k$ by
$$\begin{aligned}
a_0 &= (k, k-1, \dots, 2, 1), \\
a_s &= (s-1, s-2, \dots, 1,\; k, k-1, \dots, s+2,\; s,\; s+1) && (1 \le s \le k - 1), \\
m_s &= (s, s-1, \dots, 1,\; k, k-1, \dots, s+2,\; s+1) && (1 \le s \le k - 2),
\end{aligned}$$
where any descending block whose start is less than its end is empty (namely $(s-1, \dots, 1)$ when $s = 1$, and $(k, \dots, s+2)$ when $s = k - 1$). Note that for every $0 \le s \le k - 1$, $a_s$ is a permutation of $\{1, \dots, k\}$ ending in $s + 1$, and for $1 \le s \le k - 2$, $m_s$ ends in $s + 1$.

Now split $W_k$ into **row $0$** (`T, k-1, k`), **rows $s = 1, \dots, k - 2$** (`T, k`), **row $k - 1$** (`T, k-1, k`), and the **tail** (`k^{k-2}`), starting at $a_0 = e_k$:
- Row $0$ starts at $a_0 = (k, \dots, 3, 2, 1)$ and ends at $(k, \dots, 3, 1, 2) = a_1$.
- For each $s \in \{1, \dots, k - 2\}$, $a_s$ has $y_{k-2} = s + 2$ (as $s + 2 \le k$), $y_{k-1} = s$, and $y_k = s + 1$; thus row $s$ starts at $a_s$, would reach $a_s \xrightarrow{T, k-1} (s, s-1, \dots, 1, k, \dots, s+2, s+1) = m_s$ if one instead applied $\sigma_{k-1}$ after $T$, and actually ends at $(s, s-1, \dots, 1, k, \dots, s+3, s+1, s+2) = a_{s+1}$.
- Row $k - 1$ starts at $a_{k-1} = (k-2, \dots, 1, k-1, k)$ and ends at $(k-2, \dots, 1, k, k-1) = m_{k-2}$.
- In the tail, for each $j = k - 2, \dots, 2$, applying $\sigma_k$ to $m_j$ moves $j$ from position $1$ to position $k$, yielding $m_{j-1}$; the final $\sigma_k$ maps $m_1 = (1, k, k-1, \dots, 2)$ to $(k, k-1, \dots, 2, 1) = a_0$.

For each $s \in \{0, \dots, k - 1\}$, define the bijection $\beta_s : \Pi_{k-1} \to \{x \in \Pi_k : x_k = s + 1\}$ that replaces each symbol $c \in \{1, \dots, k-1\}$ by the $(k - c)$-th symbol of $a_s$ and appends $s + 1$. Then $\beta_s(q^{(0)}) = a_s$ (since $q^{(0)}_j = k - j$), and $\beta_s(q\,\sigma_r) = \beta_s(q)\,\sigma_r$ for every $r \in \{2, \dots, k-1\}$ (because $\sigma_r$ acts only on positions $1, \dots, r$ and fixes position $k$). Hence:
- Row $s$ for $s \in \{0, k-1\}$ visits $\beta_s(q^{(0)}), \dots, \beta_s(q^{(m+1)})$ — all $(k-1)!$ permutations ending in $s + 1$.
- Row $s$ for $s \in \{1, \dots, k-2\}$ visits $\beta_s(q^{(0)}), \dots, \beta_s(q^{(m)})$ — all permutations ending in $s + 1$ except $\beta_s(q^{(m+1)}) = \beta_s(q^{(0)})\,\sigma_{k-1}^{-1} = a_s\,\sigma_{k-1}^{-1} = m_s$.
- The tail visits $m_{k-2}, \dots, m_1$, supplying the unique missing permutation of each row $s \in \{1, \dots, k-2\}$, and then returns to $a_0$.

Since the sets $\{x \in \Pi_k : x_k = s + 1\}$ partition $\Pi_k$, every vertex of $\Pi_k$ is visited exactly once and the walk closes at $a_0 = e_k$. This proves (1) for $k$.

From this exact trace, for every $x = \beta_s(q^{(t)}) \in \Pi_k$ ($s \in \{0, \dots, k-1\}$, $t \in \{0, \dots, m+1\}$):

| Condition on $(s, t)$ | $\mathrm{in}_k(x)$ | $\mathrm{out}_k(x)$ |
|---|---|---|
| $t = 0$ | $k$ | $\mathrm{out}_{k-1}(q^{(0)})$ if $m > 0$; else ($k = 3, t = m$) $k-1$ if $s \in \{0, 2\}$, $k$ if $s = 1$ |
| $1 \le t \le m - 1$ | $\mathrm{in}_{k-1}(q^{(t)})$ | $\mathrm{out}_{k-1}(q^{(t)})$ |
| $t = m$ ($m \ge 1$), $s \in \{0, k-1\}$ | $\mathrm{in}_{k-1}(q^{(m)})$ | $k - 1 = \mathrm{out}_{k-1}(q^{(m)})$ |
| $t = m$ ($m \ge 1$), $s \in \{1, \dots, k-2\}$ | $\mathrm{in}_{k-1}(q^{(m)})$ | $k$ |
| $t = m + 1$, $s \in \{0, k-1\}$ | $k - 1 = \mathrm{in}_{k-1}(q^{(m+1)})$ | $k$ |
| $t = m + 1$, $s \in \{1, \dots, k-2\}$ (tail $m_s$) | $k$ | $k$ |

*(Verify $t = 0$ entry: $a_0$ is entered by $\sigma_k$ from $m_1$, and each $a_s$ ($s \ge 1$) is entered by the $\sigma_k$ ending row $s - 1$. Verify $t = m$ exit: $\mathrm{out}_{k-1}(q^{(m)}) = k - 1$ because $W_{k-1}$ ends in $(k-1, k-1)$; in rows $0$ and $k-1$, $T$ is followed by $k-1$, whereas in rows $1, \dots, k-2$, $T$ is followed by $k$. Verify $t = m + 1$: $\mathrm{in}_{k-1}(q^{(m+1)}) = \mathrm{out}_{k-1}(q^{(m+1)}) = k - 1$; in rows $0$ and $k-1$, $(s, m+1)$ is entered by $k-1$ and exited by $k$; in rows $1, \dots, k-2$, $m_s$ lies in the tail, entered and exited by $k$.)*

Now verify ($\star_k$). Take any $x = \beta_s(q^{(t)}) \in \Pi_k$ and any $i \in \{2, \dots, \mathrm{out}_k(x) - 1\}$. Since $2 \le i \le k - 1$, $\sigma_i$ commutes with $\beta_s$, so $y := x\,\sigma_i = \beta_s(q^{(t)}\,\sigma_i) = \beta_s(q^{(t')})$ for the unique $t' \in \{0, \dots, m+1\}$ with $q^{(t')} = q^{(t)}\,\sigma_i$.

- **Case 1:** $t' = 0$, or ($t' = m + 1$ and $s \in \{1, \dots, k-2\}$).
  From the table, $\mathrm{in}_k(y) = k > k - 1 \ge i$. Done.
- **Case 2:** $1 \le t' \le m$, or ($t' = m + 1$ and $s \in \{0, k-1\}$).
  From the table, $\mathrm{in}_k(y) = \mathrm{in}_{k-1}(q^{(t')}) = \mathrm{in}_{k-1}(q^{(t)}\,\sigma_i)$.
  - Could $i = k - 1$? That requires $\mathrm{out}_k(x) = k$, which by the table occurs only when ($t = m$ and $s \in \{1, \dots, k-2\}$) or ($t = m + 1$, any $s$). In the former case, $q^{(t')} = q^{(m)}\,\sigma_{k-1} = q^{(m+1)}$, so $t' = m + 1$ and $s \in \{1, \dots, k-2\}$, contradicting Case 2. In the latter case, $q^{(t')} = q^{(m+1)}\,\sigma_{k-1} = q^{(0)}$, so $t' = 0$, contradicting Case 2.
  - Therefore $2 \le i \le k - 2$ (which implies $k \ge 4$ and $m \ge 4 > 0$). By the table, either $\mathrm{out}_{k-1}(q^{(t)}) = \mathrm{out}_k(x) > i$ (when $t < m$, or $t = m$ and $s \in \{0, k-1\}$), or $\mathrm{out}_{k-1}(q^{(t)}) = k - 1 > i$ (when $t = m$ and $s \in \{1, \dots, k-2\}$, or $t = m + 1$). In every case, $2 \le i \le \mathrm{out}_{k-1}(q^{(t)}) - 1$, so by the inductive hypothesis ($\star_{k-1}$),
    $$\mathrm{in}_k(y) = \mathrm{in}_{k-1}(q^{(t)}\,\sigma_i) > i.$$

This proves ($\star_k$) and completes the induction. $\square$

---

## 5. Corollary: Conjecture 1

**Corollary (`Conjecture 1`, Stevens & Williams 2012, *JGAA* 16(4), p. 806).** For every integer $n \ge 3$, $\mathrm{recycle}_n(W_{n-1})$ is a Hamilton sequence for the restricted rotator graph $\mathcal{R}_n(\{n-1, n\})$.

*Proof.* Set $k = n - 1 \ge 2$. By Theorem B, $S = W_{n-1}$ is a Hamilton sequence for $\mathcal{G}_{n-1}$ satisfying condition ($\star$) of Theorem A. Hence by Theorem A, $\mathrm{recycle}_n(W_{n-1})$ is a Hamilton sequence for $\mathcal{R}_n(\{n-1, n\})$. $\square$

---

## 6. Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/stevens-williams-jgaa278-recycle-rewind/verify.py` (exit `0`, `real 0.05` / `user 0.04` / `sys 0.00`, pure arbitrary-precision integers, SHA-256 `16ad83d755819f15223d6b9610e7e3d9518f97a7b7b3da5b0b0572d6bf96a5cc`).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Mult'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
SW12_VERIFY_OK lemma1_n=3..6 g3_cycles=3(yes=3,no=0) thmB_k=2..7 conj1_n=3..8 paper_ce_dup=15423 paper_ce_alt=FAIL canon_C_n=3..7 ALL_CHECKS_PASSED
```

Checks performed by `verify.py`:
- `AST_SELF_AUDIT=PASS`: pure integer arithmetic (`imports=['ast', 'sys']`, no `Div`/`FloorDiv`/`Mod`/`Pow`, `fconsts=0`, `cconsts=0`, `open_calls=1`).
- `lemma1_n=3..6`: bijection `encode_u_k`/`decode_u_k` and exact Head/Middle/Tail step-by-step block decomposition for all $p \in \Pi_{n-1}$ and all $r \in \{2, \dots, n-1\}$ ($n = 3..6$).
- `g3_cycles=3(yes=3,no=0)`: enumerates all $3$ Hamilton cycles of $\mathcal{G}_3$ starting at `321` and confirms Theorem A matches direct simulation of $\mathrm{recycle}_4(S)$ on every one.
- `thmB_k=2..7`: verifies length $k!$, trailing $(k, k)$, Hamiltonicity, exact row starts $a_s$, relabelings $\beta_s$, tail nodes $m_{k-2}, \dots, m_1$, exact $(\mathrm{in}_k, \mathrm{out}_k)$ table, and invariant ($\star_k$) for $k = 2..7$.
- `conj1_n=3..8`: directly simulates $\mathrm{recycle}_n(W_{n-1})$ on $\mathcal{R}_n(\{n-1, n\})$ for $n = 3..8$ (up to $8! = 40{,}320$).
- `paper_ce_dup=15423` / `paper_ce_alt=FAIL`: checks the p. 807 counterexample $S$ on $\mathcal{G}_4$ violates ($\star$) at $p = 3421, i = 3$ ($\mathrm{in}_S(4231) = 2 \le 3$), yields all $3$ duplicate vertices including `15423`, and fails to be a Hamilton cycle of $\mathcal{R}_5(\{4, 5\})$ from both `54321` and `12345`.
- `canon_C_n=3..7`: verifies the canonical recycle sequences $C_{n-1}$ satisfy ($\star$) and recycle to Hamilton cycles of $\mathcal{R}_n(\{n-1, n\})$ for $n = 3..7$.

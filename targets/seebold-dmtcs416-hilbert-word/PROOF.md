# Exact Subword Complexity and Square / Super-Critical Exponent Classification of the Infinite Hilbert Word $\mathcal{H}$

This document gives a complete, self-contained proof settling both open questions in §5 (*Further questions*, pp. 225–226 of the *DMTCS* 9:2 VoR) of Patrice Séébold, *Tag-systems for the Hilbert curve*, *Discrete Mathematics and Theoretical Computer Science* **9:2** (2007), pp. 213–226 (`doi:10.46298/dmtcs.416`), with a disclosure on the literal wording of the super-critical exponent definition in the presence of unary cubes $u^3$.

- **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4.

---

## 1. Setup and Notation (Theorem 10, p. 224)

Identify the 8-letter alphabet $\Omega' = \{\omega_1,\dots,\omega_8\}$ with $\{1,\dots,8\}$ and the 4-letter turn/step alphabet with $\Sigma = \{u, U, r, R\}$, where $U = \bar u$ and $R = \bar r$. Define the `4`-uniform morphism $\gamma' : \Omega'^* \to \Omega'^*$, the literal coding $h' : \Omega'^* \to \Sigma^*$, and the composite `4`-uniform morphism $\phi = h' \circ \gamma' : \Omega' \to \Sigma^4$ by:

| $x$ | $\gamma'(x)$ | $h'(x)$ | $\phi(x) = h'(\gamma'(x))$ |
|---:|---|---|---|
| `1` | `3 1 2 7` | `u` | `r u R u` |
| `2` | `3 1 2 8` | `R` | `r u R R` |
| `3` | `1 3 4 5` | `r` | `u r U r` |
| `4` | `1 3 4 6` | `U` | `u r U U` |
| `5` | `8 6 5 3` | `r` | `R U r r` |
| `6` | `8 6 5 4` | `U` | `R U r U` |
| `7` | `6 8 7 1` | `u` | `U R u u` |
| `8` | `6 8 7 2` | `R` | `U R u R` |

By Theorem 10 of Séébold (2007), the infinite Hilbert word is $H = h'(W)$, where $W = (\gamma'^2)^\omega(1) = \lim_{m \to \infty} \gamma'^{2m}(1)$. Equivalently, $H = \phi(\gamma'(W))$ (see Lemma 1 below).

We use `0`-based indexing inside blocks: $\gamma'(x) = \gamma'(x)[0]\,\gamma'(x)[1]\,\gamma'(x)[2]\,\gamma'(x)[3]$. Partition $\Omega'$ into the four `same_pairs` via `pair_id`:
$$\mathrm{pair\_id}(1)=\mathrm{pair\_id}(2)=0,\quad \mathrm{pair\_id}(3)=\mathrm{pair\_id}(4)=1,\quad \mathrm{pair\_id}(5)=\mathrm{pair\_id}(6)=2,\quad \mathrm{pair\_id}(7)=\mathrm{pair\_id}(8)=3.$$
Write $\mathrm{same\_pairs} = \{\{1,2\}, \{3,4\}, \{5,6\}, \{7,8\}\}$. Meanwhile $h'$ partitions $\Omega'$ into the four fibers $\{1,7\}\mapsto u$, $\{4,6\}\mapsto U$, $\{3,5\}\mapsto r$, $\{2,8\}\mapsto R$.

For any infinite word $X$, let $F_n(X)$ denote its set of length-$n$ factors, $F(X) = \bigcup_{n\ge 0} F_n(X)$, $p_X(n) = |F_n(X)|$, and for $u \in F_m(X)$ let $\mathrm{Ext}_X(u) = \{a : ua \in F_{m+1}(X)\}$ and $d^+_X(u) = |\mathrm{Ext}_X(u)|$. For a finite or infinite word $X$ and integer $p \ge 1$, let $L_X(p)$ denote the maximum length $L$ of a factor $x_0 \dots x_{L-1}$ of $X$ with period $p$ (i.e., $x_i = x_{i+p}$ for all $0 \le i < L - p$), with the convention $L_X(p) = \infty$ if unbounded. A factor of length $L$ and period $p$ is an $(L/p)$-power (in particular, a square exists at period $p$ iff $L_X(p) \ge 2p$).

---

## 2. Structural Lemmas

All finite checks in Lemmas 1–4 are verified exhaustively by `verify.py`.

### Lemma 1 (Symmetry and $\gamma'$-invariance)
Define involutions $\sigma = (1\,3)(2\,4)(5\,7)(6\,8)$ on $\Omega'$ and $\rho = (u\,r)(U\,R)$ on $\Sigma$. Then for every $x \in \Omega'$:
1. $\gamma'(\sigma(x)) = \sigma(\gamma'(x))$, $h'(\sigma(x)) = \rho(h'(x))$, and $h'(\gamma'(x)[3]) = h'(x)$.
2. $\gamma'(W) = \sigma(W)$, hence $F(W) = \sigma(F(W)) = F(\gamma'(W))$ and $F(H) = \rho(F(H)) = F(\phi(W))$.

*Proof.* (1) is checked directly on all $8$ letters. For (2), since $\gamma'(W)$ starts with $\gamma'(1)[0] = 3 = \sigma(1)$ and satisfies $\gamma'^2(\gamma'(W)) = \gamma'(\gamma'^2(W)) = \gamma'(W)$, we have $\gamma'(W) = (\gamma'^2)^\omega(3) = \sigma((\gamma'^2)^\omega(1)) = \sigma(W)$. Since $3$ occurs in $W$ (e.g., $\gamma'^2(1) = 1345\dots$ starts with $13$), for every $m \ge 0$ the prefix $\gamma'^{2m}(3)$ of $\sigma(W) = (\gamma'^2)^\omega(3)$ occurs in $\gamma'^{2m+2}(1) \preceq W$, so $F(\sigma(W)) \subseteq F(W)$; applying the involution $\sigma$ yields $F(W) = \sigma(F(\sigma(W))) \subseteq \sigma(F(W)) = F(\sigma(W))$. Hence $F(W) = \sigma(F(W)) = F(\gamma'(W))$, and $H = h'(W) = h'(\sigma(\gamma'(W))) = \rho(h'(\gamma'(W))) = \rho(\phi(W))$, so $F(H) = \rho(F(H)) = F(\phi(W))$. $\square$

### Lemma 2 (Block injectivity and pair preservation)
For all $x, y \in \Omega'$:
1. **Suffix injectivity:** Each of $\gamma'(x)[3]$, $\gamma'(x)[2..3]$, $\gamma'(x)[1..3]$, $\gamma'(x)$, $\phi(x)[2..3]$, $\phi(x)[1..3]$, and $\phi(x)$ takes $8$ pairwise distinct values as $x$ ranges over $\Omega'$.
2. **Prefix coding:** For each $r \in \{0, 1, 2\}$, $h'(\gamma'(x)[r]) = h'(\gamma'(y)[r]) \iff \gamma'(x)[r] = \gamma'(y)[r] \iff \mathrm{pair\_id}(x) = \mathrm{pair\_id}(y)$. For $r = 3$, $h'(\gamma'(x)[3]) = h'(x)$, and for every $t \in \{1,2,3,4\}$, $\gamma'(2t-1)[3]$ and $\gamma'(2t)[3]$ are distinct elements of the same pair in $\mathrm{same\_pairs}$ with distinct $h'$-images.
3. **Pair preservation:** For every $r \in \{0, 1, 2, 3\}$, $\mathrm{pair\_id}(\gamma'(x)[r]) = \mathrm{pair\_id}(\gamma'(y)[r]) \iff \mathrm{pair\_id}(x) = \mathrm{pair\_id}(y)$.
4. **Witness $2$-cycles:** $\gamma'(7)[3] = 1$, $\gamma'(1)[3] = 7$ (with $h'(1) = h'(7) = u$), and $\gamma'(1)[0] = 3$, $\gamma'(3)[0] = 1$ (with $h'(1) = u \ne r = h'(3)$).

*Proof.* Direct finite verification on $\Omega'$ ($|\Omega'| = 8$; $8 \times 8 \times 4 = 256$ triples for (3)). $\square$

### Lemma 3 (Exact $F_2(W)$, $F_3(W)$, and `4`-uniform synchronization)
Let $\mathcal{F}_2 \subseteq \Omega'^2$ be the least set containing $(1, 3)$ that is closed under taking all length-$2$ factors of $\gamma'(ab)$ for $(a, b) \in \mathcal{F}_2$. Then:
1. $F_2(W) = \mathcal{F}_2$ has exact size $24$, is $\sigma$-invariant, and $F_2(\gamma'^5(1)) = \mathcal{F}_2$.
2. $F_3(W)$ is the set of length-$3$ factors of $\{\gamma'(ab) : (a, b) \in \mathcal{F}_2\}$, of exact size $40$, and $F_3(\gamma'^5(1)) = F_3(W)$.
3. **Synchronization of $W$ at length $4$:** $|F_4(W)| = 56$, and every factor $v \in F_4(W)$ occurs in $W$ at a **unique** starting residue $s(v) \in \{0,1,2,3\}$ modulo $4$.
4. **Synchronization of $H$ at length $5$:** $|F_5(H)| = 60$, and every factor $u \in F_5(H)$ occurs in $H$ at a **unique** starting residue $s(u) \in \{0,1,2,3\}$ modulo $4$.
5. **Pair degree bound:** For every $x \in \Omega'$, $|\{\mathrm{pair\_id}(b) : (x, b) \in F_2(W)\}| = 2$.
6. **No forbidden triples:** There is no $(x, x, z) \in F_3(W)$ with $\mathrm{pair\_id}(z) = \mathrm{pair\_id}(x)$.

*Proof.* Since $W = \gamma'^2(W)$ begins with $1$, we have $\gamma'^2(1) = 1345\dots$, which begins with $1$, contains $(1, 3)$, and satisfies $F_2(\gamma'^2(1)) \subseteq \mathcal{F}_2$. By induction on $m$, $F_2(\gamma'^{2m}(1)) \subseteq \mathcal{F}_2$ (as any length-$2$ factor of $\gamma'^2(w)$ lies inside $\gamma'(ab)$ for some length-$2$ factor $ab$ of $\gamma'(w)$, and by induction $F_2(\gamma'(w)) \subseteq \mathcal{F}_2$ whenever $F_2(w) \subseteq \mathcal{F}_2$). Hence $F_2(W) \subseteq \mathcal{F}_2$. Conversely, $(1, 3) \in F_2(\gamma'^2(1)) \subseteq F_2(W)$ and $F_2(W)$ is closed under $\gamma'$ by Lemma 1(2), so $\mathcal{F}_2 \subseteq F_2(W)$. Direct closure computation yields (1).

Since $W = \gamma'(\gamma'(W)) = \gamma'(\sigma(W))$ is a concatenation of `4`-blocks starting at index $0$, every factor of $W$ of length $m \le 5$ lies inside $\gamma'(ab)$ for some $(a, b) \in F_2(W)$ (because $r + m \le 3 + 5 = 8 = |\gamma'(ab)|$), and a factor starting at index $r \in \{0,1,2,3\}$ inside $\gamma'(ab)$ occurs at residue $r \pmod 4$ in $W$. Likewise, since $H = \phi(\sigma(W))$, every factor of $H$ of length $5$ lies inside $\phi(ab)$ for some $(a, b) \in F_2(W)$ at residue $r \pmod 4$. Direct inspection of all $24 \times 4$ windows verifies (2)–(4), and direct inspection of $\mathcal{F}_2$ and $F_3(W)$ verifies (5)–(6). (Moreover, since $F_2(\gamma'^5(1)) = \mathcal{F}_2$ and $\gamma' \circ \sigma = \sigma \circ \gamma'$ with $\sigma(\mathcal{F}_2) = \mathcal{F}_2$, the word $\gamma'^{5+k}(1)$ — which is a prefix of $W$ for even $5 + k$ and a prefix of $\sigma(W) = \gamma'(W)$ for odd $5 + k$, hence a factor of $W$ with identical factor sets and starting-residue distributions mod $4$ by Lemma 1(2) — provably contains every factor of $W$ and, under $h'$, every factor of $H$ of length $\le 4^k + 1$; in particular $\gamma'^8(1)$ and $\gamma'^8(3) = \sigma(\gamma'^8(1))$ of length $65{,}536$ contain all factors of length $\le 65$, and $\gamma'^9(1)$ of length $262{,}144$ contains all factors of length $\le 257$.) $\square$

### Lemma 4 (Exact $F_4$ and $F_5$ prefix-coding collision lemma)
For $v = a_0 a_1 \dots a_{m-1} \in F_m(W)$, write $\pi(v) = (h'(a_0), a_1, \dots, a_{m-1})$ and let $s(v) \in \{0,1,2,3\}$ be its starting residue modulo $4$ in $W$ (unique for $m \ge 4$ by Lemma 3(3)).
1. At $m = 4$, encoding $h'(a_0)$ as `0 = u`, `1 = U` ($\bar u$), `2 = r`, `3 = R` ($\bar r$), there are exactly $12$ keys $\pi(v)$ admitting two distinct pairs $(s(v), a_0)$, of which exactly $4$ admit a non-residue-$3$ occurrence:
   $$(0,2,8,6)\mapsto[(1,1),(2,7)],\quad (1,5,3,1)\mapsto[(1,6),(2,4)],\quad (2,4,6,8)\mapsto[(1,3),(2,5)],\quad (3,7,1,3)\mapsto[(1,8),(2,2)].$$
2. At $m = 5$, there are exactly $12$ keys $\pi(v)$ admitting two distinct pairs $(s(v), a_0)$, and **all $12$ occur exclusively at starting residue $s(v) = 3$**.

Consequently, for every $m \ge 5$ and every $v \in F_m(W)$, the tuple $\pi(v)$ **uniquely determines** $s(v)$; if $s(v) \in \{0,1,2\}$, then $\pi(v)$ **uniquely determines** $v$ itself; and if $s(v) = 3$, then $\pi(v)$ uniquely determines $(h'(a_0), a_1, \dots, a_{m-1})$.

*Proof.* Direct exhaustion over $F_4(W)$ and $F_5(W)$ (both completely contained in $\gamma'^6(1) \preceq W$, and hence also in $\gamma'^8(3) = \sigma(\gamma'^8(1))$). $\square$

*(Remark: the $4$ non-residue-$3$ collisions at $m = 4$ are precisely the $4$ extra merged pairs explaining $q_B(4) = h_B(13) = h_B(49) = 12$ vs. $t_B(4) = 8$ in Theorem 1.)*

---

## 3. Theorem 1 — Exact Subword Complexity $p_H(n)$

**Theorem 1.** *The subword complexity function $p_H(n) = |F_n(H)|$ satisfies*
$$p_H(1) = 4,\quad p_H(2) = 12,\quad p_H(3) = 28,\quad p_H(4) = 44,\quad p_H(5) = 60,$$
*and for every integer $k \ge 1$ and every $4^k + 2 \le n \le 4^{k+1} + 1$,*
$$p_H(n) = \begin{cases}
20n - 4 \cdot 4^k - 24 & \text{if } 4^k + 2 \le n \le 2 \cdot 4^k,\\
16n + 4 \cdot 4^k - 24 & \text{if } 2 \cdot 4^k + 1 \le n \le 3 \cdot 4^k + 2,\\
12n + 16 \cdot 4^k - 16 & \text{if } 3 \cdot 4^k + 3 \le n \le 4^{k+1} + 1.
\end{cases}$$

### Proof

Write $\Delta_H(n) = p_H(n) - p_H(n-1) = \sum_{u \in F_{n-1}(H)} (d^+_H(u) - 1)$. The values $p_H(1..5) = (4, 12, 28, 44, 60)$ are checked directly (all factors of length $\le 5$ lie inside $\phi(ab)$ for $(a,b) \in \mathcal{F}_2$).

For any factor $v = a_0 \dots a_{m-1} \in F_m(W)$ with $m \ge 4$, let $s(v) \in \{0,1,2,3\}$ be its unique starting residue mod $4$ and $e(v) = (s(v) + m - 1) \bmod 4$ its ending residue mod $4$. Inspect the right extension $a_m$ of $v$ in $W$:
- **$e = 0$:** $a_{m-1} = \gamma'(x)[0]$, so $a_m = \gamma'(x)[1]$ is uniquely determined by $\mathrm{pair\_id}(x)$, hence by $a_{m-1}$ (Lemma 2(2)). Thus $|\mathrm{Ext}_W(v)| = 1$.
- **$e = 1$:** $a_{m-1} = \gamma'(x)[1]$, so $a_m = \gamma'(x)[2]$ is uniquely determined by $a_{m-1}$. Thus $|\mathrm{Ext}_W(v)| = 1$.
- **$e = 2$ (Type A):** $a_{m-1} = \gamma'(x)[2]$ determines $\mathrm{pair\_id}(x) = \{2t-1, 2t\}$, so $a_m = \gamma'(x)[3] \in \{\gamma'(2t-1)[3], \gamma'(2t)[3]\}$, a single pair in $\mathrm{same\_pairs}$ with distinct $h'$-images (Lemma 2(2)). Hence $|\mathrm{Ext}_W(v)| \le 2$, and $d^+_W(v) = 2$ iff $\mathrm{Ext}_W(v)$ equals that `same_pair`.
- **$e = 3$ (Type B):** $a_{m-1} = \gamma'(x)[3]$ uniquely determines $x$ (Lemma 2(1)), and $a_m = \gamma'(y)[0]$ for $(x, y) \in F_2(W)$. By Lemma 2(2) and Lemma 3(5), $a_m$ takes at most $2$ values, belonging to **two distinct** `same_pairs` (with distinct $h'$-images). Hence $|\mathrm{Ext}_W(v)| \le 2$, and $d^+_W(v) = 2$ iff $\mathrm{Ext}_W(v)$ meets two distinct `same_pairs`.

Define the following exact counts for $m \ge 1$ (for $m \ge 4$, where starting/ending residues mod $4$ are unique by Lemma 3(3), these agree with the usual Type A/Type B right-special counts in $W$; the recurrences in Steps 1–2 use only the primary `same_pair`/`pair_id` definitions for $m \in \{1, 2, 3\}$):
- $t_A(m)$: the sum over all $v \in F_m(W)$ of the number of `same_pairs` contained in $\mathrm{Ext}_W(v)$ (equivalently, for $m \ge 4$, the number of Type A right-special factors of $W$ of length $m$).
- $t_B(m)$: the number of $v \in F_m(W)$ such that $|\{\mathrm{pair\_id}(a) : a \in \mathrm{Ext}_W(v)\}| \ge 2$ (equivalently, for $m \ge 4$, the number of Type B right-special factors of $W$ of length $m$).
- $q_A(m)$: the sum over all $\tau = \pi(v)$ ($v \in F_m(W)$) of the number of `same_pairs` contained in $\mathrm{Ext}_q(\tau) = \{a : \exists v' \in F_m(W),\,\pi(v') = \tau,\, v'a \in F_{m+1}(W)\}$.
- $q_B(m)$: the number of $\tau = \pi(v)$ ($v \in F_m(W)$) such that $|\{\mathrm{pair\_id}(a) : a \in \mathrm{Ext}_q(\tau)\}| \ge 2$.

For $m \ge 5$, partition $F_m(H)$ by unique starting residue $s(u) \in \{0,1,2,3\}$ (Lemma 3(4)), hence by $e(u) = (s(u) + m - 1) \bmod 4$. Let $h_A(m)$ and $h_B(m)$ be the numbers of right-special factors of $H$ of length $m$ with $e = 2$ and $e = 3$, respectively.

**Step 1 (Structure of $h'$-fibers for $m \ge 5$).**
Write any $v \in F_m(W)$ as $v = \alpha \cdot \gamma'(x_1) \cdots \gamma'(x_q) \cdot \beta$, where $\alpha$ is the length-$(4-s)$ suffix of $\gamma'(x_0)$ (empty if $s = 0$) and $\beta$ is the length-$(e+1)$ prefix of $\gamma'(x_{q+1})$ (empty if $e = 3$). Because $h'(v) = u$ fixes $s$ and $e$:
- Each middle block $\phi(x_1), \dots, \phi(x_q)$ uniquely determines $x_1, \dots, x_q$ (Lemma 2(1)).
- If $s \in \{1, 2\}$, then $h'(\alpha) = \phi(x_0)[s..3]$ uniquely determines $x_0$ (Lemma 2(1)).
- If $s = 3$, then $h'(\alpha) = h'(x_0)$ determines only $h'(x_0)$ (and since $m \ge 5$, $q \ge 1$ so $x_1$ is determined).
- If $e \in \{0, 1, 2\}$, then $h'(\beta) = \phi(x_{q+1})[0..e]$ uniquely determines $\mathrm{pair\_id}(x_{q+1})$ (Lemma 2(2)).

Therefore:
- If $e \in \{0, 1\}$, then the next letter of $H$ is $h'(\gamma'(x_{q+1})[e+1])$, which depends only on $\mathrm{pair\_id}(x_{q+1})$, so $d^+_H(u) = 1$.
- If $e = 2$ and $s \in \{0, 1, 2\}$, then $h'(v)$ determines $v$ uniquely up to the last block's `pair_id`, i.e., $h'(v)$ determines $v$ itself (since $\beta = \gamma'(x_{q+1})[0..2]$ is determined by $\mathrm{pair\_id}(x_{q+1})$). Since $h'$ is injective on the single `same_pair` $\{\gamma'(2t-1)[3], \gamma'(2t)[3]\}$, $d^+_H(u) = d^+_W(v) \in \{1, 2\}$.
- If $e = 2$ and $s = 3$ (so $m = 4j$, $j \ge 2$), then $u = h'(x_0)\,\phi(x_1)\cdots\phi(x_{j-1})\,\phi(x_j)[0..2]$ is in bijection with $(\tau, \mathrm{pair\_id}(x_j))$ where $\tau = (h'(x_0), x_1, \dots, x_{j-1}) = \pi(x_0\dots x_{j-1})$. Its extensions in $H$ are $\{h'(x_j') : x_j' \in \mathrm{Ext}_q(\tau),\,\mathrm{pair\_id}(x_j') = \mathrm{pair\_id}(x_j)\}$, so $d^+_H(u) \in \{1, 2\}$, and $d^+_H(u) = 2$ iff $\mathrm{Ext}_q(\tau)$ contains the `same_pair` of $\mathrm{pair\_id}(x_j)$. Summing over all $u$ with $s = 3, e = 2$ gives exactly $q_A(j)$.
- If $e = 3$ and $s \in \{0, 1, 2\}$, then $h'(v)$ determines $v$ uniquely (no $\beta$), and $h'(\gamma'(x_{q+1})[0])$ uniquely determines $\mathrm{pair\_id}(x_{q+1})$, so $d^+_H(u) = |\{\mathrm{pair\_id}(y) : vy \in F_{m+1}(W)\}| = d^+_W(v) \in \{1, 2\}$.
- If $e = 3$ and $s = 3$ (so $m = 4j + 1$, $j \ge 1$), then $u = h'(x_0)\,\phi(x_1)\cdots\phi(x_j)$ is in bijection with $\tau = (h'(x_0), x_1, \dots, x_j) = \pi(x_0\dots x_j)$ (length $j + 1$), and its next letter $h'(\gamma'(x_{j+1})[0])$ uniquely determines $\mathrm{pair\_id}(x_{j+1})$. Since $x_j$ is fixed, $d^+_H(u) = |\{\mathrm{pair\_id}(x_{j+1}) : x_{j+1} \in \mathrm{Ext}_q(\tau)\}| \le |\{\mathrm{pair\_id}(y) : (x_j, y) \in F_2(W)\}| = 2$ (Lemma 3(5)). Hence $d^+_H(u) \in \{1, 2\}$, and the count of such right-special $u$ is exactly $q_B(j + 1)$.

In particular, **every right-special factor of $H$ of length $m \ge 5$ has $d^+_H(u) = 2$**, and Type A ($e=2$) and Type B ($e=3$) are disjoint by Lemma 3(4), so $\Delta_H(m+1) = h_A(m) + h_B(m)$, where for all $j \ge 1$ (with the relevant $m \ge 5$):
$$h_A(4j) = q_A(j)\;\;(j \ge 2),\qquad h_A(4j+r) = t_A(j)\;\;(r \in \{1,2,3\}),$$
$$h_B(4j+1) = q_B(j+1),\qquad h_B(4j+r) = t_B(j+1)\;\;(r \in \{2,3,4\}).$$

*(Double-checking the shifts: for $m = 4j + r$ with $e = 2$ and $r \in \{1,2,3\}$, $s = (3 - r) \in \{2, 1, 0\}$, so $v = \gamma'(x_0)[s..3]\,\gamma'(x_1)\cdots\gamma'(x_{j-1})\,\gamma'(x_j)[0..2]$ is in bijection with $(x_0, \dots, x_{j-1}, \mathrm{pair\_id}(x_j))$ [length-$j$ prefix $x_0\dots x_{j-1}$], and its next letter is $\gamma'(x_j)[3]$, giving $t_A(j)$. For $m = 4j + r$ with $e = 3$ and $r \in \{2,3,4\}$, $s = (4 - r) \in \{2, 1, 0\}$, so $v = \gamma'(x_0)[s..3]\,\gamma'(x_1)\cdots\gamma'(x_j)$ is in bijection with $(x_0, \dots, x_j)$ [length $j+1$], and its next letter is $\gamma'(x_{j+1})[0]$, giving $t_B(j+1)$.)*

**Step 2 (Exact formulas for $t_A$ and $t_B$).**
The exact same block decomposition inside $W$ (using Lemma 2(1)–(2) with no $s = 3$ loss of information because $\gamma'(x)[3]$ is injective) yields, for all $j \ge 1$:
$$t_A(4j + r) = t_A(j)\;\;(r \in \{0,1,2,3\}),\qquad t_B(4j) = t_B(j),\qquad t_B(4j + r) = t_B(j+1)\;\;(r \in \{1,2,3\}).$$
With base values verified directly from $F_2(W), F_3(W), F_4(W), F_5(W)$ (with $t_B(4) = t_B(1) = 8$ also following from the recurrence $t_B(4j) = t_B(j)$ at $j = 1$):
$$t_A(1) = 8,\quad t_A(2) = t_A(3) = 4,\qquad t_B(1) = 8,\quad t_B(2) = t_B(3) = 12,\quad t_B(4) = 8,$$
an immediate induction on $k \ge 0$ gives:
- $t_A(m) = 8$ for $m \in [4^k, 2\cdot 4^k - 1]$, and $t_A(m) = 4$ for $m \in [2\cdot 4^k, 4^{k+1} - 1]$ (check $k=0$: $t_A(1)=8, t_A(2)=t_A(3)=4$; for $k \ge 1$, $4j+r \in [4^k, 2\cdot 4^k - 1] \iff j \in [4^{k-1}, 2\cdot 4^{k-1}-1]$, and $4j+r \in [2\cdot 4^k, 4^{k+1}-1] \iff j \in [2\cdot 4^{k-1}, 4^k-1]$).
- $t_B(m) = 12$ for $m \in [4^k + 1, 3\cdot 4^k]$ ($k \ge 0$: check $k=0$: $t_B(2)=t_B(3)=12$), and $t_B(m) = 8$ for $m \in [3\cdot 4^{k-1} + 1, 4^k]$ ($k \ge 1$: check $k=1$: $t_B(4)=8$; induction: $4j \in [4^k+1, 3\cdot 4^k] \implies j \in [4^{k-1}+1, 3\cdot 4^{k-1}]$, and $4j+r \in [4^k+1, 3\cdot 4^k]$ with $r \in \{1,2,3\} \implies j+1 \in [4^{k-1}+1, 3\cdot 4^{k-1}]$; $4j \in [3\cdot 4^k+1, 4^{k+1}] \implies j \in [3\cdot 4^{k-1}+1, 4^k]$, and $4j+r \in [3\cdot 4^k+1, 4^{k+1}]$ with $r \in \{1,2,3\} \implies j+1 \in [3\cdot 4^{k-1}+1, 4^k]$).

**Step 3 (Exact formulas for $q_A$ and $q_B$).**
For any $m \ge 5$ and any $\tau = \pi(v)$ ($v \in F_m(W)$), Lemma 4 uniquely determines $s(v) \in \{0,1,2,3\}$ and hence $e(v) = (s(v) + m - 1) \bmod 4$.
- If $s(v) \in \{0,1,2\}$, then $v$ itself is uniquely determined by $\tau$, so $\mathrm{Ext}_q(\tau) = \mathrm{Ext}_W(v)$; thus $\tau$ contributes to $q_A(m)$ iff $e(v) = 2$ and $v$ is Type A right-special in $W$, and contributes to $q_B(m)$ iff $e(v) = 3$ and $v$ is Type B right-special in $W$.
- If $s(v) = 3$, then $e(v) = (m + 2) \bmod 4$:
  - When $m \equiv 2, 3 \pmod 4$ ($e \in \{0, 1\}$), the next letter $a_m = \gamma'(y)[e+1]$ is uniquely determined by $a_{m-1}$, so $\tau$ contributes $0$ to both $q_A(m)$ and $q_B(m)$.
  - When $m = 4j'$ ($e = 2$, $j' \ge 2$), $v = \gamma'(y_0)[3]\,\gamma'(y_1)\cdots\gamma'(y_{j'-1})\,\gamma'(y_{j'})[0..2]$, so $\tau$ is in bijection with $(\tau', \mathrm{pair\_id}(y_{j'}))$ where $\tau' = \pi(y_0\dots y_{j'-1})$ (length $j'$), and $\mathrm{Ext}_q(\tau) = \{\gamma'(y_{j'}')[3] : y_{j'}' \in \mathrm{Ext}_q(\tau'),\,\mathrm{pair\_id}(y_{j'}') = \mathrm{pair\_id}(y_{j'})\}$. By Lemma 2(2), $\gamma'$ maps each `same_pair` to a `same_pair` bijectively, so (summing over all $\mathrm{pair\_id}(y_{j'})$ occurring after $\tau'$) the `same_pairs` in $\mathrm{Ext}_q(\tau)$ correspond bijectively to the `same_pairs` in $\mathrm{Ext}_q(\tau')$, and $\tau$ contributes $0$ to $q_B(m)$ (all elements of $\mathrm{Ext}_q(\tau)$ share the same `pair_id`). Because $e = 2$ forces $s = 3$ whenever $4 \mid m$, this yields **$q_A(4j') = q_A(j')$ ($j' \ge 2$) and $q_A(m) = t_A(m)$ ($m \ge 5, 4 \nmid m$)**.
  - When $m = 4j' + 1$ ($e = 3$, $j' \ge 1$), $v = \gamma'(y_0)[3]\,\gamma'(y_1)\cdots\gamma'(y_{j'})$, so $\tau$ is in bijection with $\tau' = \pi(y_0\dots y_{j'})$ (length $j' + 1$), and $a_m = \gamma'(y_{j'+1})[0]$. By Lemma 2(3) (at $r = 0$) and Lemma 3(5), $\mathrm{Ext}_q(\tau)$ has at most one letter per `pair_id` (contributing $0$ to $q_A(m)$), and $|\{\mathrm{pair\_id}(a) : a \in \mathrm{Ext}_q(\tau)\}| = |\{\mathrm{pair\_id}(y_{j'+1}) : y_{j'+1} \in \mathrm{Ext}_q(\tau')\}|$. Because $e = 3$ forces $s = 3$ whenever $m \equiv 1 \pmod 4$, this yields **$q_B(4j' + 1) = q_B(j' + 1)$ ($j' \ge 1$) and $q_B(m) = t_B(m)$ ($m \ge 5, m \not\equiv 1 \pmod 4$)**.

With base values verified directly in `verify.py`:
$$q_A(1) = q_A(2) = q_A(3) = q_A(4) = 4,\qquad q_B(1) = 4,\quad q_B(2) = q_B(3) = q_B(4) = 12,$$
induction on $k \ge 1$ immediately yields:
- **$q_A(m) = 8$ for $m \in [4^k + 1, 2\cdot 4^k - 1]$, and $q_A(m) = 4$ for $m \in [2\cdot 4^k, 4^{k+1}]$** (check $k = 1$: $m \in \{5,6,7\}$ have $4 \nmid m$ so $q_A = t_A = 8$; $m = 8$ gives $q_A(2) = 4$; $m \in [9,15]$ with $4 \nmid m$ give $t_A = 4$; $m = 12, 16$ give $q_A(3)=q_A(4)=4$. Step $k \ge 2$: for $4j' \in [4^k+4, 2\cdot 4^k - 4]$, $j' \in [4^{k-1}+1, 2\cdot 4^{k-1}-1]$ gives $8$; for $4j' \in [2\cdot 4^k, 4^{k+1}]$, $j' \in [2\cdot 4^{k-1}, 4^k]$ gives $4$; non-multiples of $4$ equal $t_A$).
- **$q_B(m) = 12$ for $m \in [4^k + 1, 3\cdot 4^k + 1]$, and $q_B(m) = 8$ for $m \in [3\cdot 4^k + 2, 4^{k+1}]$** (check $k = 0$: $q_B(2)=q_B(3)=q_B(4)=12$, second interval empty. Step $k \ge 1$: for $m \in [4^k+1, 3\cdot 4^k+1]$, if $m \not\equiv 1 \pmod 4$ then $m \in [4^k+2, 3\cdot 4^k]$ so $q_B(m)=t_B(m)=12$, and if $m = 4j'+1$ then $j'+1 \in [4^{k-1}+1, 3\cdot 4^{k-1}+1]$ so $q_B(m)=q_B(j'+1)=12$; for $m \in [3\cdot 4^k+2, 4^{k+1}]$, if $m \not\equiv 1 \pmod 4$ then $q_B(m)=t_B(m)=8$, and if $m = 4j'+1$ then $j'+1 \in [3\cdot 4^{k-1}+2, 4^k]$ so $q_B(m)=q_B(j'+1)=8$).

**Step 4 (Evaluating $h_A, h_B, \Delta_H$ and telescoping).**
Substituting Steps 2 and 3 into Step 1 gives, for every $k \ge 1$:
- $h_A(m) = 8$ on $[4^k + 1, 2\cdot 4^k - 1]$ and $h_A(m) = 4$ on $[2\cdot 4^k, 4^{k+1}]$:
  - for $m = 4j$, $j \in [4^{k-1}+1, 2\cdot 4^{k-1}-1] \implies q_A(j)=8$ (empty for $k=1$) and $j \in [2\cdot 4^{k-1}, 4^k] \implies q_A(j)=4$ (for $k=1$, $j \in \{2,3,4\}$ gives $4$);
  - for $m = 4j + r$ ($r \in \{1,2,3\}$), $j \in [4^{k-1}, 2\cdot 4^{k-1}-1] \implies t_A(j)=8$ and $j \in [2\cdot 4^{k-1}, 4^k-1] \implies t_A(j)=4$.
- $h_B(m) = 12$ on $[4^k + 1, 3\cdot 4^k + 1]$ and $h_B(m) = 8$ on $[3\cdot 4^k + 2, 4^{k+1}]$:
  - for $m = 4j + 1$, $j+1 \in [4^{k-1}+1, 3\cdot 4^{k-1}+1] \implies q_B(j+1)=12$ and $j+1 \in [3\cdot 4^{k-1}+2, 4^k] \implies q_B(j+1)=8$;
  - for $m = 4j + r$ ($r \in \{2,3,4\}$), $j+1 \in [4^{k-1}+1, 3\cdot 4^{k-1}] \implies t_B(j+1)=12$ and $j+1 \in [3\cdot 4^{k-1}+1, 4^k] \implies t_B(j+1)=8$.

Adding $\Delta_H(n) = h_A(n-1) + h_B(n-1)$ gives, for every $k \ge 1$:
$$\Delta_H(n) = \begin{cases}
8 + 12 = 20 & \text{if } 4^k + 2 \le n \le 2\cdot 4^k,\\
4 + 12 = 16 & \text{if } 2\cdot 4^k + 1 \le n \le 3\cdot 4^k + 2,\\
4 + 8 = 12 & \text{if } 3\cdot 4^k + 3 \le n \le 4^{k+1} + 1.
\end{cases}$$
We prove by induction on $k \ge 1$ that $p_H(4^k + 1) = 16\cdot 4^k - 4$. At $k = 1$, $p_H(5) = 60 = 16\cdot 4 - 4$. Assuming $p_H(4^k + 1) = 16\cdot 4^k - 4$:
- For $4^k + 2 \le n \le 2\cdot 4^k$: $p_H(n) = 16\cdot 4^k - 4 + 20(n - 4^k - 1) = 20n - 4\cdot 4^k - 24$; at $n = 2\cdot 4^k$ this equals $36\cdot 4^k - 24$.
- For $2\cdot 4^k + 1 \le n \le 3\cdot 4^k + 2$: $p_H(n) = 36\cdot 4^k - 24 + 16(n - 2\cdot 4^k) = 16n + 4\cdot 4^k - 24$; at $n = 3\cdot 4^k + 2$ this equals $52\cdot 4^k + 8$.
- For $3\cdot 4^k + 3 \le n \le 4^{k+1} + 1$: $p_H(n) = 52\cdot 4^k + 8 + 12(n - 3\cdot 4^k - 2) = 12n + 16\cdot 4^k - 16$; at $n = 4^{k+1} + 1$ this equals $64\cdot 4^k - 4 = 16\cdot 4^{k+1} - 4$. $\square$

---

## 4. Theorem 2 — Exact Square Classification and Super-Critical Exponent of $H$

**Theorem 2.** *For every integer $p \ge 1$:*
1. *If $p = 4^k$ ($k \ge 0$), then $L_W(4^k) = 2\cdot 4^k$ and **$L_H(4^k) = 2\cdot 4^k + 1$** (maximum exponent $2 + 4^{-k}$, decreasing strictly from $3$ at $p = 1$, through $9/4$ at $p = 4$, to $2^+$ as $k \to \infty$).*
2. *If $p \notin \{4^k : k \ge 0\}$, then $L_W(2) = 3$, $L_W(p) \le 2p - 2$ for all $p \ge 3$, and **$L_H(p) < 2p$** (specifically $L_H(2) = 3$, $L_H(3) = 4$, $L_H(8) = 12$, $L_H(p) \le p + 4$ for $4 \nmid p, p \ge 5$, and $L_H(4p') \le 2p - 4$ for $p' \ge 3, p' \notin \{4^k\}$).*

*In particular, $H$ contains a square of period $p$ **if and only if** $p = 4^k$ for some $k \ge 0$.*

**Corollary (Super-critical exponent).** *In §5 (p. 225), Séébold defines the super-critical exponent $e_s$ of $w$ as the value such that $w$ contains $\alpha$-powers for every rational $\alpha < e_s$ and no $\alpha$-powers for $\alpha > e_s$, while noting that by Theorem 7 $H$ contains unary cubes $u^3$ ($p = 1$, exponent $3$) and no other cubes. Literally, therefore, no real $e_s < 3$ avoids all $\alpha$-powers with $\alpha > e_s$ (because of $u^3$ at $p = 1$). For all **non-unary** periods ($p \ge 2$), the maximum exponent is **$9/4$** (attained uniquely at $p = 4$, e.g., $h'(\gamma'(7,1,1,3))$ of length $9$); and excluding unary cubes (or taking the asymptotic critical exponent $\limsup_{|x|\to\infty} |x|/\mathrm{per}(x)$), $H$ contains $(2 + 4^{-k})$-powers (hence every rational $\alpha \le 2$) for arbitrarily large periods $p = 4^k$, while for every $\varepsilon > 0$ only finitely many periods $p$ achieve exponent $> 2 + \varepsilon$ (and no $p \notin \{4^k\}$ achieves exponent $\ge 2$). Thus the asymptotic / non-unary super-critical exponent of $H$ is **$2$**.*

### Proof of Theorem 2

**Part A (Lower bound $L_H(4^k) \ge 2\cdot 4^k + 1$ and $L_W(4^k) \ge 2\cdot 4^k$).**
The factor $(7, 1, 1, 3)$ belongs to $F_4(\gamma'^4(1)) \subseteq F_4(W)$. For every $k \ge 0$, applying $\gamma'^k$ produces
$$\gamma'^k(7)\,\gamma'^k(1)\,\gamma'^k(1)\,\gamma'^k(3) \in F(W).$$
In particular $\gamma'^k(1)\gamma'^k(1) \in F(W)$, so $L_W(4^k) \ge 2\cdot 4^k$. By Lemma 2(4), $\gamma'(7)[3] = 1$ and $\gamma'(1)[3] = 7$ form a $2$-cycle, so by induction on $k$, the last letter $a_k$ of $\gamma'^k(7)$ and the last letter $b_k$ of $\gamma'^k(1)$ satisfy $\{a_k, b_k\} = \{1, 7\}$ (specifically $(a_k, b_k) = (7, 1)$ for even $k$ and $(1, 7)$ for odd $k$). Since $h'(1) = h'(7) = u$, we have $h'(a_k) = h'(b_k) = u$, so $h'(a_k)\,h'(\gamma'^k(1))\,h'(\gamma'^k(1))$ is a factor of $H$ of length $2\cdot 4^k + 1$ with period $4^k$. (Moreover, by the $2$-cycle $\gamma'(1)[0] = 3, \gamma'(3)[0] = 1$, the next letter $h'(\gamma'^k(3)[0])$ differs from $h'(\gamma'^k(1)[0])$, so this witness has exact maximal length $2\cdot 4^k + 1$.) Thus $L_H(4^k) \ge 2\cdot 4^k + 1$.

**Part B (Exact upper bound $L_W(4^k) = 2\cdot 4^k$ via strengthened induction $P(k)$).**
We prove by induction on $k \ge 0$ the statement:
> **$P(k)$:** *$W$ contains no factor $u_0 u_1 \dots u_{2\cdot 4^k}$ of length $2\cdot 4^k + 1$ satisfying $u_t = u_{t + 4^k}$ for all $0 \le t < 4^k$ and $\mathrm{pair\_id}(u_{2\cdot 4^k}) = \mathrm{pair\_id}(u_0)$.*

- **Base case $k = 0$:** Such a factor is a triple $(x, x, z) \in F_3(W)$ with $\mathrm{pair\_id}(z) = \mathrm{pair\_id}(x)$. By Lemma 3(6), no such triple exists.
- **Inductive step ($k \to k + 1$, $k \ge 0$):** Suppose for contradiction that $u_0 \dots u_{2\cdot 4^{k+1}} \in F(W)$ satisfies $u_t = u_{t + 4^{k+1}}$ ($0 \le t < 4^{k+1}$) and $\mathrm{pair\_id}(u_{2\cdot 4^{k+1}}) = \mathrm{pair\_id}(u_0)$. Since $F(W) = F(\gamma'(W))$ (Lemma 1(2)), $u$ sits inside $\gamma'(v)$ for some factor $v = v_0 \dots v_M \in F(W)$ with $u_0 = \gamma'(v_0)[r]$ for some $r \in \{0, 1, 2, 3\}$, so $u_j = \gamma'(v_{\lfloor (r+j)/4 \rfloor})[(r+j) \bmod 4]$ for all $0 \le j \le 2\cdot 4^{k+1}$.
  - For each $0 \le i < 4^k$, take $j = 4i + (3 - r) \in [0, 4^{k+1} - 1]$ (explicitly: $j = 4i+3$ for $r=0$, $j = 4i+2$ for $r=1$, $j = 4i+1$ for $r=2$, $j = 4i$ for $r=3$). Then $r + j = 4i + 3$ and $r + j + 4^{k+1} = 4(i + 4^k) + 3$, so $u_j = u_{j + 4^{k+1}}$ gives $\gamma'(v_i)[3] = \gamma'(v_{i + 4^k})[3]$, forcing **$v_i = v_{i + 4^k}$** by Lemma 2(1).
  - At $j = 2\cdot 4^{k+1}$, we have $r + j = 4(2\cdot 4^k) + r$, so $\mathrm{pair\_id}(u_{2\cdot 4^{k+1}}) = \mathrm{pair\_id}(u_0)$ gives $\mathrm{pair\_id}(\gamma'(v_{2\cdot 4^k})[r]) = \mathrm{pair\_id}(\gamma'(v_0)[r])$, forcing **$\mathrm{pair\_id}(v_{2\cdot 4^k}) = \mathrm{pair\_id}(v_0)$** by Lemma 2(3) (checked for all $r \in \{0,1,2,3\}$).
  Hence $v_0 \dots v_{2\cdot 4^k} \in F(W)$ violates $P(k)$, contradiction.

Since any period-$4^k$ factor of length $2\cdot 4^k + 1$ satisfies $u_{2\cdot 4^k} = u_{4^k} = u_0$ (hence same `pair_id`), $P(k)$ implies $L_W(4^k) \le 2\cdot 4^k$, so $L_W(4^k) = 2\cdot 4^k$.

**Part C (Exact upper bound $L_H(4^k) = 2\cdot 4^k + 1$).**
For $k = 0$, $L_H(1) = 3 = 2\cdot 4^0 + 1$ (checked directly on $F_4(H)$, since $H$ is $4$-power-free). For $k + 1 \ge 1$ ($k \ge 0$), suppose for contradiction that $y_0 \dots y_{L-1} \in F(H)$ has period $4^{k+1}$ and length $L \ge 2\cdot 4^{k+1} + 2$. By Lemma 1(2) and Lemma 3(4) (since $L \ge 5$), $y$ sits inside $\phi(v)$ for some $v = v_0 \dots v_M \in F(W)$ with $y_0 = \phi(v_0)[r]$ for a unique $r \in \{0, 1, 2, 3\}$. Check all four values of $r$:
- **$r = 0$:** For $0 \le i < 4^k$, the full block $y_{4i..4i+3} = \phi(v_i)$ matches $y_{4(i+4^k)..4(i+4^k)+3} = \phi(v_{i+4^k})$, forcing $v_i = v_{i+4^k}$ (Lemma 2(1)). At $j = 4^{k+1}$ ($j + 4^{k+1} = 2\cdot 4^{k+1} < L$), $\phi(v_{4^k})[0] = y_{4^{k+1}} = y_{2\cdot 4^{k+1}} = \phi(v_{2\cdot 4^k})[0]$, forcing $\mathrm{pair\_id}(v_{2\cdot 4^k}) = \mathrm{pair\_id}(v_{4^k}) = \mathrm{pair\_id}(v_0)$ (Lemma 2(2)). Thus $v_0 \dots v_{2\cdot 4^k}$ violates $P(k)$.
- **$r = 1$:** $y_{0..2} = \phi(v_0)[1..3]$ matches $y_{4^{k+1}..4^{k+1}+2} = \phi(v_{4^k})[1..3]$, forcing $v_0 = v_{4^k}$ (Lemma 2(1)). For $1 \le i < 4^k$, full block $\phi(v_i) = \phi(v_{i+4^k})$ forces $v_i = v_{i+4^k}$. At $j = 4^{k+1} - 1$ ($j + 4^{k+1} = 2\cdot 4^{k+1} - 1 < L$), $\phi(v_{4^k})[0] = y_{4^{k+1}-1} = y_{2\cdot 4^{k+1}-1} = \phi(v_{2\cdot 4^k})[0]$, forcing $\mathrm{pair\_id}(v_{2\cdot 4^k}) = \mathrm{pair\_id}(v_{4^k}) = \mathrm{pair\_id}(v_0)$. Thus $v_0 \dots v_{2\cdot 4^k}$ violates $P(k)$.
- **$r = 2$:** $y_{0..1} = \phi(v_0)[2..3]$ matches $y_{4^{k+1}..4^{k+1}+1} = \phi(v_{4^k})[2..3]$, forcing $v_0 = v_{4^k}$ (Lemma 2(1)). For $1 \le i < 4^k$, full block $\phi(v_i) = \phi(v_{i+4^k})$ forces $v_i = v_{i+4^k}$. At $j = 4^{k+1} - 2$ ($j + 4^{k+1} = 2\cdot 4^{k+1} - 2 < L$), $\phi(v_{4^k})[0] = y_{4^{k+1}-2} = y_{2\cdot 4^{k+1}-2} = \phi(v_{2\cdot 4^k})[0]$, forcing $\mathrm{pair\_id}(v_{2\cdot 4^k}) = \mathrm{pair\_id}(v_{4^k}) = \mathrm{pair\_id}(v_0)$. Thus $v_0 \dots v_{2\cdot 4^k}$ violates $P(k)$.
- **$r = 3$:** Here $y_0 = \phi(v_0)[3]$ is not injective, so shift to $v_1$: for every $1 \le i \le 4^k$, the full block $y_{4i-3..4i} = \phi(v_i)$ matches $y_{4(i+4^k)-3..4(i+4^k)} = \phi(v_{i+4^k})$ (since $4\cdot 4^k + 4^{k+1} = 2\cdot 4^{k+1} < L$), forcing $v_i = v_{i+4^k}$ (Lemma 2(1)). At $j = 4^{k+1} + 1$ ($j + 4^{k+1} = 2\cdot 4^{k+1} + 1 < L$), $\phi(v_{4^k+1})[0] = y_{4^{k+1}+1} = y_{2\cdot 4^{k+1}+1} = \phi(v_{2\cdot 4^k+1})[0]$, forcing $\mathrm{pair\_id}(v_{2\cdot 4^k+1}) = \mathrm{pair\_id}(v_{4^k+1}) = \mathrm{pair\_id}(v_1)$ (Lemma 2(2)). Thus $v_1 \dots v_{2\cdot 4^k+1} \in F(W)$ violates $P(k)$.

In all four cases we obtain a contradiction. Combined with Part A, **$L_H(4^k) = 2\cdot 4^k + 1$ for every $k \ge 0$**.

**Part D (Upper bounds for $p \notin \{4^k\}$).**
Base cases $p \in \{1..8\}$ are verified directly on $W$ and $H$ (all factors of length $\le 13 \le 65$ lie inside $\gamma'^8(3) = \sigma(\gamma'^8(1))$ and $\gamma'^8(1)$):
$$(L_W(1),\dots,L_W(8)) = (2, 3, 4, 8, 8, 7, 8, 12),\qquad (L_H(1),\dots,L_H(8)) = (3, 3, 4, 9, 9, 7, 9, 12).$$
1. **$W$, $p \notin \{4^k\}$, $p \ge 3$:** We prove $L_W(p) \le 2p - 2$ by strong induction on $p$. Base cases $p \in \{3, 5, 6, 7, 8\}$ satisfy $4 \le 4, 8 \le 8, 7 \le 10, 8 \le 12, 12 \le 14$.
   - If $4 \nmid p$ and $p \ge 5$: suppose $u_0 \dots u_{L-1} \in F(W)$ has period $p$ and $L \ge p + 4$. Then $u_0 u_1 u_2 u_3 = u_p u_{p+1} u_{p+2} u_{p+3} \in F_4(W)$ occur at distinct residues mod $4$, contradicting Lemma 3(3). Thus $L_W(p) \le p + 3 \le 2p - 2$.
   - If $p = 4p'$ with $p' \ge 3$ and $p' \notin \{4^k\}$: let $u_0 \dots u_{L-1} \in F(W)$ have period $p$ and sit inside $\gamma'(v)$ with $u_0 = \gamma'(v_0)[r]$ ($r \in \{0,1,2,3\}$). If $L - p < 4$, then $L \le p + 3 \le 2p - 2$. Otherwise, write $L - p = 4q + b$ with $b \in \{0,1,2,3\}$ and $q \ge 1$. For each $0 \le t < q$, the index $j = 4t + (3 - r)$ lies in $[0, 4q - 1] \subseteq [0, L - p - 1]$, so $u_j = u_{j+p}$ gives $\gamma'(v_t)[3] = \gamma'(v_{t+p'})[3]$, forcing $v_t = v_{t+p'}$ (Lemma 2(1)) for all $0 \le t < q$. Thus $v_0 \dots v_{p'+q-1} \in F(W)$ has period $p'$, so $p' + q \le L_W(p')$, i.e., $L = p + 4q + b \le 4 L_W(p') + 3 \le 4(2p' - 2) + 3 = 2p - 5 \le 2p - 2$ by the induction hypothesis.
2. **$H$, $p \notin \{4^k\}$:** Base cases $p \in \{2, 3, 5, 6, 7, 8\}$ satisfy $3 < 4, 4 < 6, 9 < 10, 7 < 12, 9 < 14, 12 < 16$ (with $L_H(3) = 4$ witnessed by $H[1..4] = \texttt{rUrr}$).
   - If $4 \nmid p$ and $p \ge 5$: any period-$p$ factor of length $\ge p + 5$ yields a repeated length-$5$ factor at distinct residues mod $4$, contradicting Lemma 3(4). Thus $L_H(p) \le p + 4 \le 2p - 1 < 2p$.
   - If $p = 4p'$ with $p' \ge 3$ and $p' \notin \{4^k\}$: let $y_0 \dots y_{L-1} \in F(H)$ have period $p$. Since $p \ge 12$, we have $p + 4 \le 2p - 8 < 2p - 4$, so if $L \le p + 4$ then $L \le 2p - 4$ holds immediately. Otherwise $L \ge 5$, so by Lemma 1(2) and Lemma 3(4), $y$ sits inside $\phi(v)$ with $y_0 = \phi(v_0)[r]$ for a unique $r \in \{0,1,2,3\}$. Let $a = 1$ if $r = 3$ and $a = 0$ if $r \in \{0,1,2\}$ (left overhang where $\phi(v_0)[3]$ is not injective). Write $L - p - a = 4q + b$ with $b \in \{0,1,2,3\}$ and $q \ge 1$ (if $L - p - a < 4$, then $L \le p + 4 \le 2p - 4 < 2p$). Let $i_0 = a$. Then for each $0 \le t < q$:
     - if $t = 0$ and $r \in \{1, 2\}$, then $y_{0..3-r} = \phi(v_0)[r..3]$ matches $y_{p..p+3-r} = \phi(v_{p'})[r..3]$ (since $4 - r \le 3 < 4q$), forcing $v_0 = v_{p'}$ by Lemma 2(1);
     - for every other $0 \le t < q$, a full `4`-block of $\phi(v_{i_0+t})$ lies inside $y_{0..L-p-1}$ and matches $\phi(v_{i_0+t+p'})$, forcing $v_{i_0+t} = v_{i_0+t+p'}$ by Lemma 2(1).
     Hence $v_{i_0} \dots v_{i_0 + p' + q - 1} \in F(W)$ has period $p'$, so $p' + q \le L_W(p')$, yielding
     $$L = p + 4q + a + b \le 4 L_W(p') + 1 + 3 = 4 L_W(p') + 4 \le 4(2p' - 2) + 4 = 2p - 4 < 2p.$$

This completes the proof of Theorem 2. For the Corollary, compare $L_H(p)/p$ across all $p \ge 2$: at $p = 4$ we get $9/4$; at $p = 4^k$ ($k \ge 2$) we get $2 + 4^{-k} \le 33/16 < 9/4$; and at $p \notin \{4^k\}$ we get $< 2 < 9/4$. $\square$

---

## 5. Independent Verification (`verify.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/seebold-dmtcs416-hilbert-word/verify.py` (`real 21.30`, `user 21.19`, `sys 0.07`, exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 nodes=4713
DMTCS416_VERIFY_OK f2=24 f3=40 sync_w4=56 sync_h5=60 f4_multi=12(non_res3=4) f5_multi=12(non_res3=0) p_h_1_270=EXACT(p257=4092,p270=4352) rs_5_68=EXACT(d+=2) qA_1_4=[4, 4, 4, 4] qB_1_4=[4, 12, 12, 12] bad_xxz=0 wit_7113_at=94(k0_5=6/6) w_lens=[2, 3, 4, 8, 8, 7, 8, 12] h_lens=[3, 3, 4, 9, 9, 7, 9, 12] sq_pers=[1, 4, 16, 64, 256] pow4_lens=[3, 9, 33, 129, 513] max_nonunary=9/4(p=4)
```

`verify.py` uses pure integer arithmetic (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `cconsts=0`, single `open()` inside `ast_self_audit`). It independently verifies Lemmas 1–4 (including exact `F_2(γ'^2(1)) ⊆ f2`, `F_2(W) = 24`, `F_3(W) = 40`, `sync_w4 = 56`, `sync_h5 = 60`, `F_4` and `F_5` collision tables, `TYPE_B_EXT_PAIRS = 2`, `PAIR_PRESERVED_ALL_R`, `bad_xxz = 0`, and the `γ'` `2`-cycles), all base cases and boundary checks of `t_A, t_B, q_A, q_B, h_A, h_B` (with `d^+_H = 2` for `m = 5..68` on `w64 = γ'^8(3) = σ(γ'^8(1))` of length `4^8`, provably complete for `m ≤ 65` by Lemma 1(2)), exact `p_H(n)` for `n = 1..270` on `γ'^9(1)` of length `4^9 = 262,144` (provably complete for `n ≤ 257`, crossing the `k = 1, 2, 3, 4` transitions), the witness family `(7, 1, 1, 3)` (first occurring at index `94` of `γ'^4(1)`) for `k = 0..5`, exact base values `L_W(1..8)` and `L_H(1..8)`, and exact square periods `{1, 4, 16, 64, 256}` with lengths `[3, 9, 33, 129, 513]` over `p = 1..260` on `w64` (length `4^8 = 65,536`).

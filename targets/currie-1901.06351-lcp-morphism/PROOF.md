# Proof of Conjecture 18: Optimal Longest Common Prefix of Uniform Squarefree Ternary Morphisms

## 1. Problem Statement and Main Results

Let $T = \{0, 1, 2\}$ be the ternary alphabet. A finite or infinite word $w$ over an alphabet $\Sigma$ is *squarefree* if it contains no factor of the form $xx$ with $x \in \Sigma^+$. A morphism $h : T^* \to T^*$ is *squarefree* if $h(w)$ is squarefree whenever $w \in T^*$ is squarefree, and *$n$-uniform* if $|h(a)| = n$ for all $a \in T$. Given a morphism $h : T^* \to T^*$, let $\operatorname{lcp}(h)$ denote the length of the longest common prefix of the three images $\{h(0), h(1), h(2)\}$, and for $n \ge 1$ let $\operatorname{lcp}(n)$ denote the maximum value of $\operatorname{lcp}(h)$ over all $n$-uniform squarefree morphisms $h : T^* \to T^*$.

In *Some further results on squarefree arithmetic progressions in infinite words* (`arXiv:1901.06351`; *Theoret. Comput. Sci.* **799**, pp. 140–148, 2019, `doi:10.1016/j.tcs.2019.10.006`; verified verbatim against `squarefree_0modk_-_v5.tex` in the `arXiv:1901.06351` source, lines 787–790; the paywalled *TCS* PDF was not separately opened), James Currie, Tero Harju, Pascal Ochem, and Narad Rampersad pose **Conjecture 18** (`\label{conj:lcp}`):

> *"For every $n \ge 30$, there exists an $n$-uniform squarefree morphism $h : T^* \to T^*$ such that $\operatorname{lcp}(h) = n - 6$."*

We prove this conjecture in full, using a single unified length-$6$ suffix triple
$$S_1 := (s_0, s_1, s_2) = (\texttt{120102},\; \texttt{120212},\; \texttt{201021})$$
for every $n \ge 30$, via an explicit $14$-word synchronized radix-$6$ morphism $g$ covering every $n \ge 158$ (together with $[74, 85] \cup [102, 119] \cup [130, 153]$) and $74$ explicit verified gap prefixes covering the remaining values in $[30, 157]$.

> **Theorem 1 (Resolution of Conjecture 18).** *For every integer $n \ge 30$, there exists an $n$-uniform squarefree morphism $h : T^* \to T^*$ of the form $h(a) = P_n s_a$ ($a \in T$, $P_n \in T^{n-6}$) such that $\operatorname{lcp}(h) = n - 6$.*

> **Corollary 2 (Exact Maximum Value).** *For every integer $n \ge 13$, every $n$-uniform squarefree morphism $h : T^* \to T^*$ satisfies $\operatorname{lcp}(h) \le n - 6$. Combined with Theorem 1, $\operatorname{lcp}(n) = n - 6$ for every $n \ge 30$.*

---

## 2. Synchronized Morphism Machinery (Self-Contained)

Let $\Sigma = \mathcal{A} \uplus \mathcal{B}$ be a finite alphabet partitioned into a $3$-letter boundary alphabet $\mathcal{A} = \{\alpha_0, \alpha_1, \alpha_2\}$ and a finite body alphabet $\mathcal{B}$ with $|\mathcal{B}| \ge 3$. Define the set of admissible length-$3$ factors
$$\mathcal{L}_3 := \big\{xyz \in \Sigma^3 \;\big|\; x \neq y,\; y \neq z,\; (x, y) \notin \mathcal{A}^2,\; (y, z) \notin \mathcal{A}^2,\; (x, z) \notin \mathcal{A}^2\big\}.$$
Let $g : \Sigma^* \to T^*$ be a morphism satisfying the following four finite verifiable conditions:
- **(C1) Length ratio:** $\max_{x \in \Sigma} |g(x)| < 2 \min_{y \in \Sigma} |g(y)|$.
- **(C2) Unique block synchronization on $\mathcal{L}_3$:** For every $abc \in \mathcal{L}_3$ and every $x \in \Sigma$, if $g(a)g(b)g(c) = p \, g(x) \, q$ for $p, q \in T^*$, then one of the following three aligned cases holds:
  1. $|p| = 0$ and $x = a$;
  2. $|p| = |g(a)|$ and $x = b$;
  3. $|p| = |g(a)| + |g(b)|$ and $x = c$.
- **(C3) Length-$3$ squarefreeness:** For every $abc \in \mathcal{L}_3$, the word $g(abc)$ is squarefree.
- **(C4) No cross-split:** There do not exist $a, b, c \in \Sigma$ with $a \neq b$, $b \neq c$, and nonempty words $p, q \in T^+$ such that $g(b) = pq$, $p$ is a prefix of $g(c)$, and $q$ is a suffix of $g(a)$.

### Lemma 1 (Global Block Synchronization)

*Assume $g : \Sigma^* \to T^*$ satisfies (C1)–(C2). Let $W = a_0 a_1 \cdots a_N \in \Sigma^{N+1}$ ($N \ge 2$) be any word whose every length-$3$ factor belongs to $\mathcal{L}_3$, and let $P_j := \sum_{i=0}^{j-1} |g(a_i)|$ ($0 \le j \le N+1$) be the block start offsets in $g(W)$. Then for every $x \in \Sigma$, every occurrence of $g(x)$ inside $g(W)$ starting at position $s$ satisfies $s = P_j$ and $a_j = x$ for some $j \in \{0, \dots, N\}$.*

*Proof.* Let $j \in \{0, \dots, N\}$ be the unique index with $P_j \le s < P_{j+1}$, and let $j' \in \{j, \dots, N\}$ be the unique index with $P_{j'} < s + |g(x)| \le P_{j'+1}$. If $j' \ge j + 3$, then the occurrence covers at least one character of $g(a_j)$, all of $g(a_{j+1})g(a_{j+2})$, and at least one character of $g(a_{j'})$, so
$$|g(x)| \ge 1 + |g(a_{j+1})| + |g(a_{j+2})| + 1 \ge 2 \min_{y \in \Sigma} |g(y)| + 2,$$
contradicting (C1). Hence $j' \le j + 2$, so the entire occurrence of $g(x)$ lies inside the concatenation of at most three consecutive blocks $g(a_j) \cdots g(a_{j'})$. Since $N \ge 2$, we may choose $r \in \{0, \dots, N - 2\}$ with $r \le j \le j' \le r + 2$. Then $a_r a_{r+1} a_{r+2} \in \mathcal{L}_3$, and the occurrence of $g(x)$ lies inside $g(a_r)g(a_{r+1})g(a_{r+2})$ at relative offset $s - P_r$. By (C2), $s - P_r \in \{0, |g(a_r)|, |g(a_r)| + |g(a_{r+1})|\}$ and $x$ matches the corresponding letter $a_i$ ($i \in \{r, r+1, r+2\}$), giving $s = P_i$ and $a_i = x$. $\square$

### Lemma 2 (Squarefreeness Preservation on $\mathcal{L}_3$-Words)

*Assume $g : \Sigma^* \to T^*$ satisfies (C1)–(C4). For every squarefree word $W \in \Sigma^*$ having no factor in $\mathcal{A}^2$ whose every length-$3$ factor belongs to $\mathcal{L}_3$, the image $g(W)$ is squarefree.*

*Proof.* If $|W| = 0$, then $g(\varepsilon) = \varepsilon$ is squarefree. If $|W| = 1$ ($W = x \in \Sigma$), picking distinct $b, b' \in \mathcal{B} \setminus \{x\}$ (possible since $|\mathcal{B}| \ge 3$) yields $x b b' \in \mathcal{L}_3$. If $|W| = 2$ ($W = xy$ with $x \neq y$ and $(x, y) \notin \mathcal{A}^2$), picking $b \in \mathcal{B} \setminus \{y\}$ yields $x y b \in \mathcal{L}_3$ (since $x \neq y$, $y \neq b$, $(x, y) \notin \mathcal{A}^2$, and $b \in \mathcal{B}$). In all three cases, $g(W)$ is a factor of a squarefree word by (C3) and is therefore squarefree.

Assume for contradiction that $g(W)$ contains a nonempty square. Choose a *shortest* factor $W' = b_0 b_1 \cdots b_m$ of $W$ such that $g(W')$ contains a nonempty square $XX$ ($X \in T^+$). Every length-$3$ factor of $W'$ lies in $\mathcal{L}_3$, so by (C3) we have $m \ge 3$. By minimality of $m$, the square $XX$ begins inside $g(b_0)$ and ends inside $g(b_m)$: write $g(b_0) = u_0 v_0$ ($v_0 \in T^+$) and $g(b_m) = u_m v_m$ ($u_m \in T^+$) so that
$$XX = v_0 \, g(b_1) \, g(b_2) \cdots g(b_{m-1}) \, u_m.$$
Let $P_j := \sum_{i=0}^{j-1} |g(b_i)|$ ($0 \le j \le m+1$) be the block start offsets in $g(W')$, so $XX$ starts at $s_{\mathrm{start}} = P_1 - |v_0| \ge 0$, ends at $s_{\mathrm{end}} = P_m + |u_m| > P_m \ge P_3$, and has midpoint $s_{\mathrm{mid}} := s_{\mathrm{start}} + |X|$. We split according to whether $s_{\mathrm{mid}} < P_2$ or $s_{\mathrm{mid}} \ge P_2$:

- **Case 1 ($s_{\mathrm{mid}} < P_2$):** Since $s_{\mathrm{mid}} < P_2 < P_3 \le P_m < s_{\mathrm{end}}$, the second half $X$ completely contains the block $g(b_2)$ at relative offset $\delta := P_2 - s_{\mathrm{mid}} > 0$ inside $X$. Therefore the first half $X$ contains an identical occurrence of $g(b_2)$ at position $s_{\mathrm{start}} + \delta$ in $g(W')$. Because $0 < s_{\mathrm{start}} + \delta = s_{\mathrm{start}} + P_2 - s_{\mathrm{mid}} = P_2 - |X| < P_2$, Lemma 1 applied to $W'$ forces $s_{\mathrm{start}} + \delta = P_r$ and $b_r = b_2$ for some $r$ with $0 < P_r < P_2$. The only index with $0 < P_r < P_2$ is $r = 1$, forcing $b_1 = b_2$, contradicting that $W'$ is squarefree.

- **Case 2 ($s_{\mathrm{mid}} \ge P_2$):** Since $s_{\mathrm{start}} < P_1 < P_2 \le s_{\mathrm{mid}}$, the first half $X$ completely contains $g(b_1)$ at relative offset $|v_0|$ inside $X$. Hence the second half $X$ contains an identical occurrence of $g(b_1)$ at position $s_{\mathrm{mid}} + |v_0| > P_1$ in $g(W')$. By Lemma 1, there exists $k \ge 1$ such that $s_{\mathrm{mid}} + |v_0| = P_{1+k}$ and $b_{1+k} = b_1$. Note that $k \ge 2$ because $b_1 \neq b_2$, and $|X| = (s_{\mathrm{mid}} + |v_0|) - (s_{\mathrm{start}} + |v_0|) = P_{1+k} - P_1 = \sum_{i=1}^k |g(b_i)|$. Now compare $|v_0| \in [1, |g(b_0)|]$ with $|g(b_k)|$:
  - If $|v_0| > |g(b_k)|$, then the block $g(b_k)$ (which immediately precedes $P_{1+k}$ in $g(W')$, hence sits at the end of the suffix $v_0$ of $g(b_0)$ inside $X$) occurs as a proper suffix of $g(b_0)$ at position $P_1 - |g(b_k)| \in (0, P_1)$, contradicting Lemma 1.
  - If $|v_0| = |g(b_k)|$, then $v_0 = g(b_k)$ occurs at $P_1 - |g(b_k)|$ inside $g(b_0)$; Lemma 1 forces $P_1 - |g(b_k)| = 0$, $v_0 = g(b_0)$, and $b_0 = b_k$. Then $s_{\mathrm{start}} = 0$ and $s_{\mathrm{mid}} = P_{1+k} - |g(b_k)| = P_k$, so the first half is $X = g(b_0) g(b_1) \cdots g(b_{k-1})$. Inductively for $i = 0, 1, \dots, k - 1$, the block $g(b_i)$ starting at $P_i$ in the first half matches an occurrence of $g(b_i)$ starting at $P_k + P_i = P_{k+i}$ in the second half; by Lemma 1, $b_{k+i} = b_i$ for every $0 \le i \le k - 1$, so $(b_0 \cdots b_{k-1})^2$ is a square in $W'$, a contradiction.
  - Therefore $1 \le |v_0| < |g(b_k)|$. Write $g(b_k) = p q$ where $|q| = |v_0| \ge 1$ and $|p| = |g(b_k)| - |v_0| \ge 1$. Since $s_{\mathrm{mid}} = P_{1+k} - |v_0| = P_k + |p|$, the second half $X$ starts with $q$, so $q = v_0$ (a nonempty suffix of $g(b_0)$), and the first half is
    $$X = v_0 \, g(b_1) \cdots g(b_{k-1}) \, p.$$
    Matching the second half against $X$ from $P_{k+1}$ rightward, induction on $i = 1, \dots, k - 1$ using Lemma 1 shows that $g(b_i)$ aligns with $g(b_{k+i})$, forcing $b_{k+i} = b_i$ and $|g(b_{k+i})| = |g(b_i)|$ for all $1 \le i \le k - 1$. The remaining suffix of length $|p| \ge 1$ of the second half starts at $P_{2k}$ (so $2k \le m$) and equals $p$. Comparing $|p|$ with $|g(b_{2k})|$: if $|p| \ge |g(b_{2k})|$, then $g(b_{2k})$ would occur as a prefix of $p$, hence as a proper prefix of $g(b_k)$ (as $|p| < |g(b_k)|$), contradicting Lemma 1. Hence $1 \le |p| < |g(b_{2k})|$, so $p \in T^+$ is a prefix of $g(b_{2k})$. Finally, $b_0 \neq b_k$ (otherwise $(b_0 b_1 \cdots b_{k-1})^2$ is a square in $W'$) and $b_k \neq b_{2k}$ (otherwise $(b_1 \cdots b_{k-1} b_k)^2$ is a square in $W'$). Thus $g(b_k) = pq$ with $b_0 \neq b_k$, $b_k \neq b_{2k}$, $p \in T^+$ a prefix of $g(b_{2k})$, and $q \in T^+$ a suffix of $g(b_0)$, directly contradicting (C4).

Both cases yield a contradiction, so $g(W)$ is squarefree. $\square$

### Lemma 3 (Squarefreeness of Interleaved Boundary–Body Words)

*Let $u \in \mathcal{B}^k$ ($k \ge 2$) be a squarefree word over $\mathcal{B}$, and let $w = w_0 w_1 \cdots w_t \in T^{t+1}$ ($t \ge 0$) be a squarefree ternary word. Then the interleaved word*
$$W(u, w) := \alpha_{w_0} \, u \, \alpha_{w_1} \, u \, \alpha_{w_2} \cdots u \, \alpha_{w_t} \in \Sigma^{t(k+1)+1}$$
*is squarefree, has no factor in $\mathcal{A}^2$, and every length-$3$ factor of $W(u, w)$ belongs to $\mathcal{L}_3$.*

*Proof.* Because $k \ge 2$, any two letters of $\mathcal{A}$ in $W(u, w)$ are separated by at least $k \ge 2$ letters of $\mathcal{B}$, and adjacent letters of $u$ are distinct (since $u$ is squarefree); hence $W(u, w)$ has no factor in $\mathcal{A}^2$ and every length-$3$ factor of $W(u, w)$ belongs to $\mathcal{L}_3$.

Suppose for contradiction that $W(u, w)$ contains a nonempty square $YY$ starting at index $p$ ($0 \le p \le |W(u, w)| - 2|Y|$).
- If $Y$ contains no letter from $\mathcal{A}$, then $YY$ contains no letter from $\mathcal{A}$ and therefore lies entirely inside a single copy of $u$, contradicting that $u$ is squarefree.
- If $Y$ contains at least one letter from $\mathcal{A}$, notice that the positions carrying $\mathcal{A}$-letters in $W(u, w)$ are precisely the multiples of $k + 1$. Matching the first $\mathcal{A}$-letter in the first copy of $Y$ with the corresponding position in the second copy of $Y$ forces $|Y| = m(k + 1)$ for some integer $m \ge 1$. Let $r := \lceil p / (k + 1) \rceil$. Then $p \le r(k + 1) < p + (k + 1)$, so for every $i \in \{0, 1, \dots, m - 1\}$,
  $$p \le (r + i)(k + 1) < p + m(k + 1) = p + |Y|.$$
  Thus all $m$ positions $(r + i)(k + 1)$ ($0 \le i \le m - 1$) lie inside the first $Y$, and shifting by $|Y| = m(k + 1)$ maps them to $(r + m + i)(k + 1)$ in the second $Y$. Equality of the two copies of $Y$ yields $\alpha_{w_{r+i}} = \alpha_{w_{r+m+i}}$ for $0 \le i \le m - 1$, so $(w_r w_{r+1} \cdots w_{r+m-1})^2$ is a square in $w$, a contradiction. $\square$

---

## 3. Explicit 14-Word Synchronized Radix-6 Morphism

Fix the common length-$6$ boundary words and suffix triple
$$B := \texttt{120210}, \qquad A := \texttt{012102}, \qquad S_1 := (s_0, s_1, s_2) = (\texttt{120102},\; \texttt{120212},\; \texttt{201021}).$$
Set $\mathcal{A} := \{\alpha_0, \alpha_1, \alpha_2\}$ and $\mathcal{B} := \{b_0, b_1, \dots, b_{10}\}$, so $|\Sigma| = 14$. Define the morphism $g : \Sigma^* \to T^*$ explicitly by the following table:

| Symbol $x \in \Sigma$ | Length $|g(x)|$ | Role / $\pi(x)$ | Image $g(x) \in T^*$ |
|---|---:|---|---|
| $\alpha_0$ | $18$ | $B s_0 A$ | `120210120102012102` |
| $\alpha_1$ | $18$ | $B s_1 A$ | `120210120212012102` |
| $\alpha_2$ | $18$ | $B s_2 A$ | `120210201021012102` |
| $b_0$ | $28$ | base `$0$` ($+0$) | `1202101210201021201210120102` |
| $b_1$ | $28$ | base `$1$` ($+0$) | `1202102012101202120121020102` |
| $b_2$ | $28$ | base `$2$` ($+0$) | `1202102012021201020121020102` |
| $b_3$ | $34$ | twin `$0$` ($+6$) | `1202101210201210120212010210120102` |
| $b_4$ | $34$ | twin `$1$` ($+6$) | `1202102012021201210212010210120102` |
| $b_5$ | $34$ | twin `$2$` ($+6$) | `1202101210201202102012101202120102` |
| $b_6$ | $29$ | head `$1$` ($+1$) | `12021020121012010201202120102` |
| $b_7$ | $30$ | head `$1$` ($+2$) | `120210201210212012101202120102` |
| $b_8$ | $31$ | head `$1$` ($+3$) | `1202102012021012102010210120102` |
| $b_9$ | $32$ | head `$1$` ($+4$) | `12021020120210120102101202120102` |
| $b_{10}$ | $33$ | head `$1$` ($+5$) | `120210121020120212010201210120102` |

### Lemma 4 (Verification of Conditions (C1)–(C4) and Existence of Base Words)

1. *The $14$-word morphism $g$ above satisfies conditions (C1), (C2), (C3), and (C4).*
2. *Define the $28$-uniform ternary morphism $\phi : T^* \to T^*$ by $\phi(0) := g(b_0)$, $\phi(1) := g(b_1)$, and $\phi(2) := g(b_2)$. Then $\phi$ is squarefree, $\phi(1)$ begins with `1`, and consequently for every integer $k \ge 1$ the length-$k$ prefix $v^{(k)}$ of the fixed point $\phi^\omega(1)$ is a squarefree ternary word in $T^k$ whose first letter is `1`.*

*Proof.*
1. Condition (C1) is immediate: $\max_{x \in \Sigma} |g(x)| = 34 < 36 = 2 \cdot 18 = 2 \min_{y \in \Sigma} |g(y)|$. Conditions (C2) and (C3) are finite properties over the $|\mathcal{L}_3| = 11 \cdot 10 \cdot 10 + 11 \cdot 10 \cdot 3 + 3 \cdot 11 \cdot 10 + 11 \cdot 3 \cdot 11 = 2123$ admissible triples, and condition (C4) is a finite property over all $14 \cdot 13 \cdot 13$ triples $(a, b, c) \in \Sigma^3$ with $a \neq b, b \neq c$ and all nonempty factorizations $g(b) = pq$. All four conditions are exhaustively verified by [verify.py](verify.py).
2. For any squarefree word $w \in T^*$, identifying $0, 1, 2$ with $b_0, b_1, b_2 \in \mathcal{B}$ produces a squarefree word over $\mathcal{B} \subset \Sigma$ (hence having no factor in $\mathcal{A}^2$) whose every length-$3$ factor belongs to $\mathcal{L}_3$; by Part (1) and Lemma 2, $\phi(w)$ is squarefree. Because $\phi(1) = g(b_1) = \texttt{1202102012101202120121020102}$ begins with `1` and has length $28 > 1$, induction on $m \ge 0$ shows that $\phi^m(1)$ is a squarefree word of length $28^m$ starting with `1` and is a proper prefix of $\phi^{m+1}(1)$. Taking the length-$k$ prefix of $\phi^m(1)$ (for any $m$ with $28^m \ge k$) yields the desired squarefree word $v^{(k)} \in T^k$ starting with `1`. $\square$

---

## 4. Proof of Theorem 1 and Corollary 2

### 4.1 Infinite Family Covering Every $n \in \bigcup_{k \ge 2} [28k + 18, 34k + 17] \supseteq [158, \infty)$

Define the letter-to-letter projection morphism $\pi : \mathcal{B}^* \to T^*$ by
$$\pi(b_0) = \pi(b_3) = 0, \qquad \pi(b_1) = \pi(b_4) = \pi(b_6) = \pi(b_7) = \pi(b_8) = \pi(b_9) = \pi(b_{10}) = 1, \qquad \pi(b_2) = \pi(b_5) = 2.$$
Fix any integer $k \ge 2$ and any integer $r \in \{0, 1, \dots, 6k - 1\}$. Write the base-$6$ division $r = 6q + t$ with $q \in \{0, 1, \dots, k - 1\}$ and $t \in \{0, 1, 2, 3, 4, 5\}$. Let $v = v_0 v_1 \cdots v_{k-1} := v^{(k)} \in T^k$ be the squarefree ternary word from Lemma 4(2) (so $v_0 = 1$). Construct $u = u_0 u_1 \cdots u_{k-1} \in \mathcal{B}^k$ letter-by-letter as follows:
- At index $0$ (where $v_0 = 1$): set $u_0 := b_1$ if $t = 0$, and $u_0 := b_{5+t}$ if $t \in \{1, 2, 3, 4, 5\}$ (so $\pi(u_0) = 1 = v_0$ and $|g(u_0)| = 28 + t$).
- At each index $i \in \{1, \dots, q\}$: set $u_i := b_{3 + v_i}$ (so $\pi(u_i) = v_i$ and $|g(u_i)| = 34 = 28 + 6$).
- At each index $i \in \{q + 1, \dots, k - 1\}$: set $u_i := b_{v_i}$ (so $\pi(u_i) = v_i$ and $|g(u_i)| = 28$).

**Step 1 ($u$ is squarefree and $|g(u)| = 28k + r$).** By construction, $\pi(u) = v$. Since $\pi$ is a length-preserving morphism, any nonempty square $YY$ in $u$ would map to a nonempty square $\pi(Y)\pi(Y)$ in $v$, contradicting that $v$ is squarefree; hence $u \in \mathcal{B}^k$ is squarefree. Moreover,
$$|g(u)| = (28 + t) + 34 q + 28(k - 1 - q) = 28 k + 6 q + t = 28 k + r.$$

**Step 2 (Definition of $h_u$, uniformity, and $\operatorname{lcp}(h_u) = n - 6$).** Set
$$P(u) := A \, g(u) \, B, \qquad h_u(a) := P(u) \, s_a \quad (a \in T).$$
Let $n := |P(u)| + 6 = 6 + (28k + r) + 6 + 6 = 28k + r + 18$. Then $|h_u(a)| = n$ for every $a \in T$, so $h_u$ is $n$-uniform. Since $s_0 = \texttt{120102}$ starts with `1` and $s_2 = \texttt{201021}$ starts with `2`, the longest common prefix of $\{s_0, s_1, s_2\}$ is empty, and therefore
$$\operatorname{lcp}(h_u) = |P(u)| = n - 6.$$

**Step 3 ($h_u$ is squarefree).** By Crochemore's characterization of uniform squarefree morphisms (Crochemore, *Theoret. Comput. Sci.* **18**:221–226, 1982, `doi:10.1016/0304-3975(82)90023-8`; cited as Theorem 1(2) of Currie–Harju–Ochem–Rampersad 2019), an $n$-uniform morphism $h_u : T^* \to T^*$ is squarefree if and only if $h_u(w_0 w_1 w_2)$ is squarefree for every squarefree ternary word $w_0 w_1 w_2 \in T^3$.

Fix any squarefree word $w_0 w_1 w_2 \in T^3$ (so $w_0 \neq w_1$ and $w_1 \neq w_2$), and let $w_{-1}$ be the unique letter in $T \setminus \{w_0, w_1\}$. Then $w := w_{-1} w_0 w_1 w_2 \in T^4$ is squarefree: adjacent letters are distinct because $w_{-1} \neq w_0$, $w_0 \neq w_1$, and $w_1 \neq w_2$, and there is no length-$2$ square because $w_{-1} \neq w_1$. Since $k \ge 2$ and both $u \in \mathcal{B}^k$ and $w \in T^4$ are squarefree, Lemma 3 implies that $W(u, w) = \alpha_{w_{-1}} u \alpha_{w_0} u \alpha_{w_1} u \alpha_{w_2}$ is squarefree, has no factor in $\mathcal{A}^2$, and has all length-$3$ factors in $\mathcal{L}_3$. By Lemma 4(1) and Lemma 2, $g(W(u, w))$ is squarefree. Expanding $g(W(u, w))$ using $g(\alpha_a) = B s_a A$ yields
$$g(W(u, w)) = B s_{w_{-1}} \, \underbrace{A g(u) B s_{w_0} \, A g(u) B s_{w_1} \, A g(u) B s_{w_2}}_{h_u(w_0 w_1 w_2)} \, A.$$
Thus $h_u(w_0 w_1 w_2)$ is a factor of the squarefree word $g(W(u, w))$ and is therefore squarefree. By Crochemore's Theorem, $h_u$ is squarefree.

**Step 4 (Interval coverage).** As $r$ ranges over $\{0, 1, \dots, 6k - 1\}$, $n = 28k + r + 18$ sweeps the entire integer interval
$$I_k := [28k + 18,\; 34k + 17].$$
For every $k \ge 5$, the upper endpoint of $I_k$ exceeds the lower endpoint of $I_{k+1}$:
$$(34k + 17) - (28(k + 1) + 18) = 6k - 29 \ge 6 \cdot 5 - 29 = 1 \ge -1,$$
so $I_k \cup I_{k+1}$ is a contiguous interval of integers. By induction on $k \ge 5$,
$$\bigcup_{k \ge 5} I_k = [28 \cdot 5 + 18, \infty) = [158, \infty).$$
In addition, $k = 2, 3, 4$ already cover
$$I_2 = [74, 85], \qquad I_3 = [102, 119], \qquad I_4 = [130, 153].$$

### 4.2 Finite Gap Witnesses Covering $[30, 157] \setminus (I_2 \cup I_3 \cup I_4)$

The remaining $74$ integers in $[30, 157] \setminus (I_2 \cup I_3 \cup I_4)$ are precisely
$$G := [30, 73] \;\cup\; [86, 101] \;\cup\; [120, 129] \;\cup\; [154, 157].$$
For each $n \in G$, define the $n$-uniform morphism $h_n(a) := P_n s_a$ ($a \in T$) with the same suffix triple $S_1 = (\texttt{120102}, \texttt{120212}, \texttt{201021})$ and the explicit prefix $P_n \in T^{n-6}$ listed below. Since $\operatorname{lcp}(S_1) = 0$, every $h_n$ satisfies $\operatorname{lcp}(h_n) = |P_n| = n - 6$, and [verify.py](verify.py) exhaustively verifies Crochemore's criterion ($h_n(w_0 w_1 w_2)$ squarefree for all $12$ squarefree words $w_0 w_1 w_2 \in T^3$) for all $74$ entries.

| $n$ | Prefix $P_n \in T^{n-6}$ (paired with $S_1 = (\texttt{120102}, \texttt{120212}, \texttt{201021})$) |
|---:|---|
| 30 | `012102010212012102120210` |
| 31 | `0121021202101201021201210` |
| 32 | `01210212010210120102120210` |
| 33 | `012102120210121020102120210` |
| 34 | `0121020102120102012102120210` |
| 35 | `01210201021201210120102120210` |
| 36 | `012102120210201210120102120210` |
| 37 | `0121021201020120212012102120210` |
| 38 | `01210212010201202102012102120210` |
| 39 | `012102120102101202102012102120210` |
| 40 | `0121020102120210201202120102120210` |
| 41 | `01210201021202101201021012102120210` |
| 42 | `012102120102101201020121020102120210` |
| 43 | `0121021202102012021201210120102120210` |
| 44 | `01210201021202102012101202120102120210` |
| 45 | `012102010212021012021201021012102120210` |
| 46 | `0121021202101210201202120121020102120210` |
| 47 | `01210201021202102012021201210120102120210` |
| 48 | `012102010212012101202102012021012102120210` |
| 49 | `0121020102120210201021012010212012102120210` |
| 50 | `01210201021201020120212012101202120102120210` |
| 51 | `012102010212021012021201021202102012102120210` |
| 52 | `0121021202102010212021012010210121020102120210` |
| 53 | `01210201021202102010210120212010210120102120210` |
| 54 | `012102120210120212010210120102120121020102120210` |
| 55 | `0121021202101202120102101202102010210120102120210` |
| 56 | `01210201021202101210212021020102120102012102120210` |
| 57 | `012102120102101210201021201210120210121020102120210` |
| 58 | `0121021202102010212012101202102012101202120102120210` |
| 59 | `01210201021202102012021201210120210201202120102120210` |
| 60 | `012102120210121020102101202102012021201210120102120210` |
| 61 | `0121021201020121012021012102120102101202102012102120210` |
| 62 | `01210212010201202101210212021020102101202102012102120210` |
| 63 | `012102010212021012102010210120102012021201021012102120210` |
| 64 | `0121020102120102012021201021202102010210120212012102120210` |
| 65 | `01210212010210120210201202120102012102120210121020102120210` |
| 66 | `012102120102101210201202101210212010201202120121020102120210` |
| 67 | `0121021202102012021201021012021201020120210201210120102120210` |
| 68 | `01210201021201020120212010210121020120212012101202120102120210` |
| 69 | `012102010212021020102101210212021020102120102012021012102120210` |
| 70 | `0121020102120102012021201021202101210212010201202102012102120210` |
| 71 | `01210212021020102120210120212010201202102012102120121020102120210` |
| 72 | `012102120102012021201210120102012021201020121012010212012102120210` |
| 73 | `0121021202102010212021012010212021020120212012102010210120102120210` |
| 86 | `01210201021202102010210120102120210201021201210120210201021012010212012102120210` |
| 87 | `012102010212021020121012021012102010210121021202102012101201021202102012102120210` |
| 88 | `0121021201021012021201021202102010210121021201210201202120102120210121020102120210` |
| 89 | `01210201021202102010210121021201210201021202101210212012101201020120212012102120210` |
| 90 | `012102120210120102120210201202120102101201021201210212021020121021201210120102120210` |
| 91 | `0121021201020121012010201202101201021201210212010210121021201020121012021012102120210` |
| 92 | `01210212021020121021201210201021201210212010210120210201210120212010201210120102120210` |
| 93 | `012102010212021012010210121021202101210201021202101210212021020102101202102012102120210` |
| 94 | `0121021201021012102012101202102010212021020121012010210121020121012010201202120102120210` |
| 95 | `01210201021202102010210120102120121012021201210212010201210120210201210120102012102120210` |
| 96 | `012102010212021012021201210120102012021201210201021012102012021020102101202102012102120210` |
| 97 | `0121021201021012102012021012010210120212010212021012102120210201021202101201021012102120210` |
| 98 | `01210201021201020121012010210120212012102120210120102120210201210120212010210121020102120210` |
| 99 | `012102010212021020102101201020120212012101201020120210120102120210201021012010212012102120210` |
| 100 | `0121021202101210201202120102101210201021012021201210212010210121020120212010201210120102120210` |
| 101 | `01210212021012102012101202120102101201021202102012102120121020102101210201202120121020102120210` |
| 120 | `012102120102101210201202120121021201020120212010212021020102120121020120212012101202102012101202120121020102120210` |
| 121 | `0121021201020121012010210120210201021012102120210201021012010212012101202120121021202102010212012101202120102120210` |
| 122 | `01210201021201020120210201021201210120210121021201021012102010210120102012101201021012021201021012010212012102120210` |
| 123 | `012102010212010201210212021012102010212021012102120102012101202101210201210120102012102120121012021201021012102120210` |
| 124 | `0121021202101202120102012101201020120212010201210201021202102012021201021012010201210212010201202102010210120102120210` |
| 125 | `01210212010210121020102101201020121012010210121021202102010210121021201210201202120102012101201020120210121020102120210` |
| 126 | `012102120102101210201210120102012021201210120212010210121021202101201020121020102120102012101202101210201202120102120210` |
| 127 | `0121021201020121012021020121012010210120212012102120210120102012021201020121012010210120212012101202102010212012102120210` |
| 128 | `01210212021012102010210120102012021201210120212010210120212012102010212021012102012101202102010210120210201210120102120210` |
| 129 | `012102010212010201202120102101201021202101202120121020120210121020121012010210121021202102012021201210201202102012102120210` |
| 154 | `0121020102120102012102120102101202120121021202101210201210120102101202102012102120121020102101210201202102012102120121020120212010210121020102120210` |
| 155 | `01210201021202101201020121012010212021012010210121021202102010212012101202101210212021012010201202120121012021201020121020102101202120102012102120210` |
| 156 | `012102120102012021012102120102101210212021020120212010201210120102012021201021202101210201210120210201202101201020121020102120102012101202120102120210` |
| 157 | `0121020102120102012101202120121020120210201210120210201021012021020120212010210120102012021020102101210212010210121020102101201020121012021012102120210` |

Combining Section 4.1 (which covers $I_2 \cup I_3 \cup I_4 \cup [158, \infty)$) with the $74$ witnesses in Section 4.2 (which cover $G$) proves **Theorem 1** for every integer $n \ge 30$. $\square$

### 4.3 Proof of Corollary 2 (Optimality $\operatorname{lcp}(n) = n - 6$)

Suppose $h : T^* \to T^*$ is an $n$-uniform squarefree morphism with $n \ge 13$ and $\operatorname{lcp}(h) \ge n - 5$. Write $h(a) = P u_a$ where $|P| = n - 5 \ge 8$ and $u_0, u_1, u_2 \in T^5$. Because $h$ is squarefree, $h(0), h(1), h(2)$ must be pairwise distinct (if $h(a) = h(b)$ for $a \neq b$, then $h(ab) = h(a)^2$ is a square), so $u_0, u_1, u_2$ are three pairwise distinct squarefree words of length $5$. Let $p \in T^8$ be the length-$8$ suffix of $P$ and let $s \in T^8$ be the length-$8$ prefix of $P$. For each $a \in T$, pick $b \in T \setminus \{a\}$; then $ab$ is squarefree, so $h(ab) = P u_a P u_b$ is squarefree and therefore its factor $p u_a s$ is squarefree. Thus $p u_0 s$, $p u_1 s$, and $p u_2 s$ are all squarefree. However, exhaustive verification over all $30$ squarefree ternary words of length $5$ and all $78$ squarefree ternary words of length $8$ ([verify.py](verify.py), independently reproducing the computer check noted in Currie–Harju–Ochem–Rampersad 2019, `squarefree_0modk_-_v5.tex`, lines 804–809) shows that for every $(p, s) \in T^8 \times T^8$, at most $2$ distinct words $u \in T^5$ make $p u s$ squarefree. Hence $\operatorname{lcp}(h) \le n - 6$ for all $n \ge 13$, and combined with Theorem 1 we conclude $\operatorname{lcp}(n) = n - 6$ for every $n \ge 30$. $\square$

---

## 5. Independent Machine Verification

The standalone pure-stdlib Python verifier [verify.py](verify.py) (strict zero-float, zero-true-division AST-checked, deterministic across `PYTHONHASHSEED`) independently verifies every finite step of the proof:
1. Parses and bit-for-bit cross-checks all $14$ morphism words of $g$ and all $74$ finite gap prefixes $P_n$ directly against [PROOF.md](PROOF.md);
2. Exhaustively checks (C1), (C2), and (C3) across all $2123$ admissible triples of $\mathcal{L}_3$, and (C4) across all $14 \cdot 13 \cdot 13$ triples $(a, b, c)$ and all nonempty factorizations $g(b) = pq$;
3. Checks Lemma 4(2) ($\phi(1)$ starts with `1`) and the left-extendability of all $12$ squarefree length-$3$ ternary words ($w_{-1} \in T \setminus \{w_0, w_1\}$);
4. Verifies exact integer coverage $[30, 157] = G \cup I_2 \cup I_3 \cup I_4$ and checks Crochemore's `SF3` criterion end-to-end on the concrete $n$-uniform morphisms $h_n$ for **every** integer $n \in [30, 260]$ ($231$ consecutive values, spanning all $74$ gap witnesses and the radix-$6$ construction through $k = 7$);
5. Exhaustively verifies Corollary 2 across all $30$ length-$5$ and $78$ length-$8$ squarefree ternary words ($\max = 2 < 3$).

Running `.venv/bin/python -B -W error -u targets/currie-1901.06351-lcp-morphism/verify.py` exits with code `0`.

---

## 6. Literature & Primary Source Notes

- **Primary source:** J. Currie, T. Harju, P. Ochem, and N. Rampersad, *Some further results on squarefree arithmetic progressions in infinite words*, `arXiv:1901.06351`, *Theoret. Comput. Sci.* **799** (2019), 140–148, `doi:10.1016/j.tcs.2019.10.006`. Statements and definitions were verified directly against the `arXiv:1901.06351` LaTeX source (`squarefree_0modk_-_v5.tex`); the paywalled *TCS* PDF was not separately opened.
- **Crochemore's characterization:** M. Crochemore, *Sharp characterizations of squarefree morphisms*, *Theoret. Comput. Sci.* **18** (1982), 221–226, `doi:10.1016/0304-3975(82)90023-8` (Theorem 1(2) of Currie et al. 2019).
- **Scope:** Theorem 1 and Corollary 2 completely resolve Conjecture 18 (`\label{conj:lcp}`). Other open questions from Section 6 of Currie et al. (2019) — characterizing all coprime pairs $(p, q)$ for Problem 2 and resolving Problem 4 for $p \le 29$ — are not addressed here.

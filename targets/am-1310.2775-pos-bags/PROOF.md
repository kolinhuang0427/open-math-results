# Disproof of Absil–Mélot Conjecture 9 (`arXiv:1310.2775v1`)

**Claim disproved:** Conjecture 9 (`\label{conj:price-trans}`, `pos.tex` lines 405–424) of Romain Absil and Hadrien Mélot, *"On price of symmetrisation"* (`arXiv:1310.2775v1`, 10 October 2013, `cs.DM`/`math.CO`), asserting that for every integer $n \ge 11$ and every strongly connected simple digraph $G \in \mathcal{G}_n$,
$$\mathsf{P}_\sigma^-(G) \le \mathsf{P}_\sigma^-(\mathcal{H}_n(k^*)),$$
with equality if and only if $G \simeq \mathcal{H}_n(k^*)$, where $k^* = \operatorname{argmax}_{k \in \{\lfloor r \rfloor, \lceil r \rceil\}} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ and $r = n(\sqrt{2} - 1) + 8 - \frac{11\sqrt{2}}{2}$.

We refute the stronger inequality
$$\mathsf{P}_\sigma^-(G) \le \max_{3 \le k \le n - 1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$$
(hence also the conjecture under any rounding interpretation of $k^*$, and also against $\mathsf{P}_\sigma^-(\mathcal{C}_n)$):
1. **Explicit infinite family $F_n$ for every $n \ge 20$** (Theorem 1), with leading coefficient $\frac{1}{3} n^3$ strictly exceeding the bag maximum $\frac{2\sqrt{2}-1}{6} n^3 + O(n^2)$ by $\frac{3 - 2\sqrt{2}}{6} n^3 - O(n^2) \approx 0.02860\, n^3$.
2. **Smallest explicit counterexample $G_{13}$ at $n = 13$** (Theorem 2): $\mathsf{P}_\sigma^-(G_{13}) = 484 > 482 = \max_{3 \le k \le 12} \mathsf{P}_\sigma^-(\mathcal{H}_{13}(k))$ (and $> 468 = \mathsf{P}_\sigma^-(\mathcal{C}_{13})$).

---

## 1. Definitions

Let $G = (V, A)$ be a simple digraph of order $n = |V|$ (no self-loops, no parallel arcs). Let $\widehat{G}$ denote its **symmetrisation**, obtained by adding the reverse arc $(v, u)$ whenever $(u, v) \in A$ and $(v, u) \notin A$ (equivalently, the underlying undirected graph). For a strongly connected digraph $G$, let $|x, y|_G$ denote the shortest directed path distance from $x$ to $y$ in $G$ (with $|x, x|_G = 0$), and define:
$$\sigma(G) := \sum_{x \in V} \sum_{y \in V} |x, y|_G, \qquad \mathsf{P}_\sigma^-(G) := |\sigma(G) - \sigma(\widehat{G})| = \sigma(G) - \sigma(\widehat{G}).$$
Since every directed path in $G$ is a path in $\widehat{G}$, we always have $|x, y|_G \ge |x, y|_{\widehat{G}}$ and thus $\sigma(G) \ge \sigma(\widehat{G})$.

Recall from `pos.tex` Definitions 4 and 8:
- For $k \ge 3$, the **backward tournament** $\mathcal{B}_k$ has vertex set $\{0, 1, \dots, k - 1\}$ and arc set
  $$A(\mathcal{B}_k) = \{(i, i + 1) : 0 \le i \le k - 2\} \cup \{(i, j) : 2 \le i \le k - 1,\; 0 \le j \le i - 2\}.$$
- For $n \ge 4$ and $3 \le k \le n - 1$, the **bag** $\mathcal{H}_n(k)$ has vertex set $\{0, 1, \dots, n - 1\}$ and is obtained from $\mathcal{B}_k$ by adding the directed path
  $$k - 1 \to k \to k + 1 \to \dots \to n - 1 \to 0$$
  of length $n - k + 1$ (keeping the arc $(k - 1, 0) \in A(\mathcal{B}_k)$).

Note that every digraph constructed below is **simple**, **asymmetric ($\mathcal{C}_2$-free)**, and **strongly connected** (it contains a spanning directed cycle).

---

## 2. Infinite Counterexample Family $F_n$ (all $n \ge 20$)

For every integer $n \ge 4$, define the **out-star-augmented directed cycle** $F_n = (V_n, A_n)$ with $V_n = \{0, 1, \dots, n - 1\}$ and
$$A_n := \underbrace{\{(i, i + 1) : 0 \le i \le n - 2\} \cup \{(n - 1, 0)\}}_{\text{spanning directed cycle } \mathcal{C}_n} \;\cup\; \{(i, 0) : 2 \le i \le n - 2\}.$$

**Lemma 1 (Validity and exact transmission of $F_n$).** *For every integer $n \ge 4$, $F_n$ is a simple, $\mathcal{C}_2$-free, strongly connected digraph of order $n$ satisfying:*
$$\sigma(F_n) = \frac{n(n - 1)(n + 1)}{3} + 1, \qquad \sigma(\widehat{F_n}) = 2n^2 - 6n + 6,$$
$$\mathsf{P}_\sigma^-(F_n) = \frac{n^3 - 6n^2 + 17n - 15}{3}.$$

*Proof.*
- **Simplicity, asymmetry, strong connectivity:** All arcs $(i, i + 1)$ ($0 \le i \le n - 2$), $(n - 1, 0)$, and $(i, 0)$ ($2 \le i \le n - 2$) are distinct and non-loops. For any arc $(u, v) \in A_n$, its reverse $(v, u)$ is never in $A_n$ (since $n \ge 4$: for $(i, i + 1)$ we have $i + 1 \ge 1$ and $(i + 1) - i = 1 \neq -1$, and $(i + 1, 0)$ with $i + 1 = i$ is impossible; for $(i, 0)$ with $2 \le i \le n - 2$, the only out-neighbor of $0$ is $1 \neq i$; for $(n - 1, 0)$, $1 \neq n - 1$ since $n \ge 4$). Hence $F_n$ is $\mathcal{C}_2$-free. It contains the spanning directed cycle $0 \to 1 \to \dots \to n - 1 \to 0$, so it is strongly connected.

- **Exact directed distances in $F_n$:**
  - *Case 1 ($0 \le u < v \le n - 1$):* Every arc $(a, b) \in A_n$ either satisfies $b = a + 1$ (increasing the vertex index by $1$) or $b = 0$ (resetting to $0$). Any directed path from $u$ to $v$ must traverse indices increasing by $+1$ from $0$ (if reset) or from $u$ (if never reset) up to $v$. Since $u \ge 0$, stepping from $0$ to $v$ takes at least $v \ge v - u$ steps even before the reset. Hence the unique shortest path is $u \to u + 1 \to \dots \to v$, giving $|u, v|_{F_n} = v - u$.
  - *Case 2 ($0 = v < u \le n - 1$):* If $u \ge 2$, then $(u, 0) \in A_n$, so $|u, 0|_{F_n} = 1$. If $u = 1$, the unique out-neighbor of $1$ is $2$ (since $2 \le n - 2$), and $(2, 0) \in A_n$, so $|1, 0|_{F_n} = 2$.
  - *Case 3 ($1 \le v < u \le n - 1$):* Because no arc increases the vertex index by more than $1$ and $u > v$, every directed path from $u$ to $v$ must contain at least one reset arc $(w, 0) \in A_n$. After the last visit to $0$, the path must take at least $v$ steps to reach $v$. Since $u \ge 2$, the path $u \to 0 \to 1 \to \dots \to v$ achieves length $1 + v$, so $|u, v|_{F_n} = 1 + v$.

  Summing over all ordered pairs $(u, v)$:
  - Case 1: $\sum_{0 \le u < v \le n - 1} (v - u) = \sum_{d=1}^{n-1} d(n - d) = \frac{n(n - 1)(n + 1)}{6}$.
  - Case 2: $2 + (n - 2) \cdot 1 = n$.
  - Case 3: $\sum_{v=1}^{n-2} (n - 1 - v)(1 + v) = \sum_{v=1}^{n-2} (n - 1 + (n - 2)v - v^2)$. Using $\sum_{v=1}^{m} 1 = m$, $\sum_{v=1}^{m} v = \frac{m(m+1)}{2}$, $\sum_{v=1}^{m} v^2 = \frac{m(m+1)(2m+1)}{6}$ with $m = n - 2$:
    $$(n - 2)(n - 1) + \frac{(n - 2)^2(n - 1)}{2} - \frac{(n - 2)(n - 1)(2n - 3)}{6} = \frac{(n - 1)(n - 2)(6 + 3n - 6 - 2n + 3)}{6} = \frac{(n - 1)(n - 2)(n + 3)}{6}.$$
  Adding all three cases (note $(n - 1)(n - 2)(n + 3) = (n - 1)(n^2 + n - 6) = n(n - 1)(n + 1) - 6(n - 1)$):
  $$\sigma(F_n) = \frac{n(n - 1)(n + 1)}{6} + n + \frac{n(n - 1)(n + 1) - 6(n - 1)}{6} = \frac{n(n - 1)(n + 1)}{3} + 1.$$

- **Exact undirected distances in $\widehat{F_n}$:** Vertex $0$ is adjacent in $\widehat{F_n}$ to every vertex $v \in \{1, \dots, n - 1\}$ (via $(n-1, 0)$, $(i, 0)$ for $2 \le i \le n - 2$, and $(0, 1)$). Thus $\widehat{F_n}$ is connected of diameter $2$ (a fan graph on $n$ vertices: vertex $0$ joined to the path $1 - 2 - \dots - (n - 1)$). Its number of undirected edges is
  $$|E(\widehat{F_n})| = (n - 1) + (n - 2) = 2n - 3.$$
  There are $2|E(\widehat{F_n})|$ ordered pairs at distance $1$ and $n(n - 1) - 2|E(\widehat{F_n})|$ ordered pairs at distance $2$, so
  $$\sigma(\widehat{F_n}) = 2|E(\widehat{F_n})| + 2\bigl(n(n - 1) - 2|E(\widehat{F_n})|\bigr) = 2n(n - 1) - 2(2n - 3) = 2n^2 - 6n + 6.$$

- **Subtracting:**
  $$\mathsf{P}_\sigma^-(F_n) = \frac{n^3 - n + 3}{3} - (2n^2 - 6n + 6) = \frac{n^3 - 6n^2 + 17n - 15}{3}. \qquad \square$$

---

## 3. Exact Formula for $\mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ (Self-Contained)

**Lemma 2.** *For all integers $n \ge 4$ and $3 \le k \le n - 1$, let*
$$p_{\mathrm{even}}(n, k) := 3n^3 - 12n^2 + 36n - 12 + (3n^2 - 18n - 20)k + (24 - 3n)k^2 - k^3.$$
*Then:*
$$12\,\mathsf{P}_\sigma^-(\mathcal{H}_n(k)) = \begin{cases} p_{\mathrm{even}}(n, k) & \text{if } n - k \text{ is even}, \\ p_{\mathrm{even}}(n, k) + 3(n - 3k + 6) & \text{if } n - k \text{ is odd}. \end{cases}$$

*(This matches Absil–Mélot Lemma `lem:hnk`, `pos.tex` lines 667–682 and Eq. (3) line 773. We verify it completely from first principles below.)*

*Proof.* Write $T = \{0, 1, \dots, k - 1\}$ (inducing $\mathcal{B}_k$) and $\underline{P} = \{k, k + 1, \dots, n - 1\}$ (the $n - k$ internal vertices of the path $k - 1 \to k \to \dots \to n - 1 \to 0$).

- **Directed transmission $\sigma(\mathcal{H}_n(k))$:**
  - *Inside $T$:* Because the arc $(k - 1, 0)$ lies in $\mathcal{B}_k$ and $P$ has length $n - k + 1 \ge 2$, no shortest path between vertices of $T$ uses $\underline{P}$. In $\mathcal{B}_k$, for $0 \le i < j \le k - 1$, every arc increases the index by at most $1$, so $|i, j|_{\mathcal{B}_k} = j - i$, while for $0 \le j < i \le k - 1$, we have $|i, j|_{\mathcal{B}_k} = 1$ if $i - j \ge 2$ and $|i, i - 1|_{\mathcal{B}_k} = 2$ (via $i \to i - 2 \to i - 1$ for $i \ge 2$, or $1 \to 2 \to 0$ for $i = 1$). Summing by induction on $k \ge 3$ (adding vertex $k - 1$ adds $\sum_{t=0}^{k-2}(k - 1 - t) = \binom{k}{2}$ into $k - 1$ and $2 + (k - 2) = k$ out of $k - 1$, total $\binom{k+1}{2}$, with base $\sigma(\mathcal{B}_3) = 9 = \binom{3}{2} + \binom{4}{2}$):
    $$\sigma(\mathcal{B}_k) = \sum_{i=2}^{k} \binom{i+1}{2} = \frac{(k - 1)(k^2 + 4k + 6)}{6}.$$
  - *Between $\underline{P}$ and $T$:* For $w_a = k - 1 + a \in \underline{P}$ ($1 \le a \le n - k$) and $j \in T$, the unique shortest path $w_a \rightsquigarrow j$ runs $w_a \to \dots \to n - 1 \to 0 \to 1 \to \dots \to j$ of length $(n - k + 1 - a) + j$, and the unique shortest path $j \rightsquigarrow w_a$ runs $j \to \dots \to k - 1 \to w_1 \to \dots \to w_a$ of length $(k - 1 - j) + a$. Their sum is identically $n$. Hence $\sigma(T, \underline{P}) + \sigma(\underline{P}, T) = k(n - k)n$.
  - *Inside $\underline{P}$:* For $1 \le a < b \le n - k$, $|w_a, w_b| = b - a$ and $|w_b, w_a| = (n - k + 1 - b) + (k - 1) + a = n - (b - a)$, summing to $n$. Hence $\sigma(\underline{P}) = \binom{n - k}{2} n$.
  - Combining and expanding yields
    $$6\,\sigma(\mathcal{H}_n(k)) = (k - 1)(k^2 + 4k + 6) + 3(n - k)(n - k - 1)n + 6k(n - k)n = 3n^3 - 3n^2 + 3k(1 - k)n + (k - 1)(k^2 + 4k + 6).$$

- **Undirected transmission $\sigma(\widehat{\mathcal{H}_n(k)})$:**
  Let $m := n - k + 2 \ge 3$ be the length of the undirected cycle $C$ formed by the vertices $V(C) = \{0, k - 1, k, k + 1, \dots, n - 1\}$ in cyclic order $0 - (k - 1) - k - (k + 1) - \dots - (n - 1) - 0$, and let $Q = \{1, 2, \dots, k - 2\}$ ($|Q| = k - 2$). In $\widehat{\mathcal{H}_n(k)}$, $T = Q \cup \{0, k - 1\}$ induces a clique $K_k$, while vertices of $\underline{P}$ have no edges to $Q$. Thus:
  - Every shortest path between vertices of $C$ stays in $C$, contributing $\sigma(\widehat{\mathcal{C}_m}) = \frac{m^3}{4}$ if $m$ is even, and $\frac{m(m - 1)(m + 1)}{4}$ if $m$ is odd.
  - Every pair of distinct vertices in $Q$ has distance $1$, contributing $(k - 2)(k - 3)$.
  - For each $q \in Q$ and $x \in V(C)$, $|q, x| = 1$ if $x \in \{0, k - 1\}$, and $|q, x| = 1 + \min(d_C(0, x), d_C(k - 1, x))$ for $x \in \underline{P}$. Summing over $x \in V(C)$:
    - If $m = 2\ell$ is even ($n - k$ even): distances from $q$ to $V(C)$ are $1, 1, 2, 2, \dots, \ell, \ell$, summing to $2\sum_{i=1}^{\ell} i = \ell(\ell + 1) = \frac{m(m + 2)}{4}$.
    - If $m = 2\ell + 1$ is odd ($n - k$ odd): distances from $q$ to $V(C)$ are $1, 1, 2, 2, \dots, \ell, \ell, \ell + 1$, summing to $\ell(\ell + 1) + (\ell + 1) = (\ell + 1)^2 = \frac{(m + 1)^2}{4}$.
    Multiplying by $2(k - 2)$ (both directions) gives $\sigma(Q, C) + \sigma(C, Q)$.
  Expanding both parities (with $m = n - k + 2$):
  - *If $n - k$ is even:* $4\,\sigma(\widehat{\mathcal{H}_n(k)}) = m^3 + 4(k - 2)(k - 3) + 2(k - 2)m(m + 2) = n^3 - (k - 2)n^2 - (k - 2)(k - 6)n + k(k - 2)(k - 4)$.
  - *If $n - k$ is odd:* $4\,\sigma(\widehat{\mathcal{H}_n(k)}) = m(m^2 - 1) + 4(k - 2)(k - 3) + 2(k - 2)(m + 1)^2 = n^3 - (k - 2)n^2 - (k^2 - 8k + 13)n + (k - 1)(k - 2)(k - 3)$.

  Taking $12\,\mathsf{P}_\sigma^-(\mathcal{H}_n(k)) = 2 \cdot 6\,\sigma(\mathcal{H}_n(k)) - 3 \cdot 4\,\sigma(\widehat{\mathcal{H}_n(k)})$ gives:
  - *If $n - k$ is even:* $p_{\mathrm{even}}(n, k)$.
  - *If $n - k$ is odd:* $p_{\mathrm{even}}(n, k) + 3\bigl[\bigl((k^2 - 8k + 13) - (k^2 - 8k + 12)\bigr)n + \bigl(k(k-2)(k-4) - (k-1)(k-2)(k-3)\bigr)\bigr] = p_{\mathrm{even}}(n, k) + 3(n - 3k + 6)$. $\square$

---

## 4. Main Disproof Theorems

**Theorem 1 (Infinite counterexample family, all $n \ge 20$).** *For every integer $n \ge 20$, the simple, $\mathcal{C}_2$-free, strongly connected digraph $F_n$ satisfies*
$$\mathsf{P}_\sigma^-(F_n) > \max_{3 \le k \le n - 1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k)) \qquad \text{and} \qquad \mathsf{P}_\sigma^-(F_n) > \mathsf{P}_\sigma^-(\mathcal{C}_n).$$
*In particular, Conjecture 9 is false for every $n \ge 20$.*

*Proof.*
First note that for every $n \ge 4$ and $3 \le k \le n - 1$, we have $n - 3k + 6 \le n - 3 < n$, so Lemma 2 implies
$$12\,\mathsf{P}_\sigma^-(\mathcal{H}_n(k)) \le p_{\mathrm{even}}(n, k) + 3n.$$
Using Lemma 1 ($12\,\mathsf{P}_\sigma^-(F_n) = 4n^3 - 24n^2 + 68n - 60$), expanding gives the exact polynomial identity
$$12\,\mathsf{P}_\sigma^-(F_n) - p_{\mathrm{even}}(n, k) - 3n = C(n, k) + \bigl(-12n^2 - 24k^2 + 18nk\bigr) + 29n + 20k - 48,$$
where $C(n, k) := k^3 + 3nk^2 - 3n^2k + n^3$.

1. **Lower bound on $C(n, k)$:** For all integers $n \ge 1$ and $k \ge 0$, writing $t = 5k - 2n$, direct expansion gives the exact sum-of-squares identity
   $$76 \cdot 125 \cdot \bigl(3C(n, k) - n^3\bigr) = 1140\,k\,(5k - 2n)^2 + 3n(190k - 79n)^2 + 277n^3 > 0.$$
   (Indeed, $125(3C(n, k) - n^3) = 3t^3 + 63nt^2 - 9n^2t + 4n^3 = 15kt^2 + n(57t^2 - 9nt + 4n^2)$, and multiplying by $76$ gives $76(57t^2 - 9nt + 4n^2) = 3(38t - 3n)^2 + 277n^2$ with $38t - 3n = 190k - 79n$.) Hence $C(n, k) > \frac{1}{3} n^3$.

2. **Lower bound on the remaining terms:** Since $0 \le k \le n$,
   $$-12n^2 - 24k^2 + 18nk = -18n^2 + 6(n - k)(n + 4k) \ge -18n^2,$$
   and $20k \ge 0$.

3. **All $n \ge 53$:** Combining (1) and (2), for every $n \ge 53$ and every $3 \le k \le n - 1$,
   $$12\bigl(\mathsf{P}_\sigma^-(F_n) - \mathsf{P}_\sigma^-(\mathcal{H}_n(k))\bigr) > \frac{n^3 - 54n^2 + 87n - 144}{3} = \frac{(n - 53)(n^2 - n + 34) + 1658}{3} > 0,$$
   since $n^2 - n + 34 = (n - 1)n + 34 > 0$.

4. **All $20 \le n \le 52$:** Exact integer evaluation of Lemma 1 and Lemma 2 across all $33$ orders $20 \le n \le 52$ and all $3 \le k \le n - 1$ (verified in `verify.py`) yields $\mathsf{P}_\sigma^-(F_n) > \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ in every single case. The minimum margin occurs at $n = 20, k = 8$:
   $$\mathsf{P}_\sigma^-(F_{20}) = 1975 > 1971 = \mathsf{P}_\sigma^-(\mathcal{H}_{20}(8)).$$
   (Selected values: $n = 20$: $1975$ vs $1971$; $n = 21$: $2319$ vs $2306$; $n = 22$: $2701$ vs $2676$; $n = 25$: $4095$ vs $4018$; $n = 30$: $7365$ vs $7144$; $n = 53$: $44303$ vs $41898$.)

5. **Comparison against $\mathcal{C}_n$:** For every $n \ge 4$, $\sigma(\mathcal{C}_n) = \frac{n^2(n-1)}{2}$ and $\sigma(\widehat{\mathcal{C}_n}) \ge \frac{n(n^2-1)}{4}$ (since $\frac{n^3}{4} > \frac{n(n^2-1)}{4}$ for even $n$), so
   $$\mathsf{P}_\sigma^-(\mathcal{C}_n) \le \frac{2n^2(n-1) - n(n-1)(n+1)}{4} = \frac{n(n - 1)^2}{4}, \quad\text{while}\quad \mathsf{P}_\sigma^-(F_n) = \frac{n^3 - 6n^2 + 17n - 15}{3}.$$
   Their difference satisfies $12(\mathsf{P}_\sigma^-(F_n) - \mathsf{P}_\sigma^-(\mathcal{C}_n)) \ge 4(n^3 - 6n^2 + 17n - 15) - 3n(n - 1)^2 = n^3 - 18n^2 + 65n - 60 = (n - 20)(n^2 + 2n + 105) + 2040 > 0$ for all $n \ge 20$. Hence $\mathsf{P}_\sigma^-(F_n) > \mathsf{P}_\sigma^-(\mathcal{C}_n)$ for all $n \ge 20$ as well. $\square$

---

**Theorem 2 (Smaller explicit counterexample at $n = 13$).** *Let $G_{13}$ be the digraph on $\{0, 1, \dots, 12\}$ obtained from $\mathcal{H}_{13}(5)$ by adding the single arc $(7, 5)$ (20 arcs total: $\binom{5}{2} = 10$ in $\mathcal{B}_5$, $9$ on the path $4 \to 5 \to \dots \to 12 \to 0$, and $(7, 5)$). Then $G_{13}$ is simple, $\mathcal{C}_2$-free, and strongly connected, and*
$$\sigma(G_{13}) = 888, \qquad \sigma(\widehat{G_{13}}) = 404, \qquad \mathsf{P}_\sigma^-(G_{13}) = 484 > 482 = \max_{3 \le k \le 12} \mathsf{P}_\sigma^-(\mathcal{H}_{13}(k))$$
*(and $> 468 = \mathsf{P}_\sigma^-(\mathcal{C}_{13})$). In fact, single-arc extensions of $\mathcal{H}_n(k)$ also disprove Conjecture 9 for every $13 \le n \le 19$:*
- $n = 13$: $\mathcal{H}_{13}(5) \cup \{(7, 5)\}$ gives $484 > 482$ ($k^* = 6$);
- $n = 14$: $\mathcal{H}_{14}(5) \cup \{(7, 5)\}$ gives $621 > 617$ ($k^* = 6$);
- $n = 15$: $\mathcal{H}_{15}(6) \cup \{(8, 6)\}$ gives $783 > 775$ ($k^* = 6$);
- $n = 16$: $\mathcal{H}_{16}(6) \cup \{(8, 6)\}$ gives $970 > 957$ ($k^* = 7$);
- $n = 17$: $\mathcal{H}_{17}(7) \cup \{(9, 7)\}$ gives $1184 > 1166$ ($k^* = 7$);
- $n = 18$: $\mathcal{H}_{18}(7) \cup \{(10, 7)\}$ gives $1429 > 1403$ ($k^* = 8$);
- $n = 19$: $\mathcal{H}_{19}(7) \cup \{(10, 7)\}$ gives $1707 > 1672$ ($k^* = 8$).

*Proof.* Adding the arc $(7, 5)$ to $\mathcal{H}_{13}(5)$ creates a 3-cycle $5 \to 6 \to 7 \to 5$ along the path $\underline{P}$, so $G_{13}$ remains simple, $\mathcal{C}_2$-free, and strongly connected (it still contains the Hamiltonian cycle $0 \to 1 \to \dots \to 12 \to 0$). Exact all-pairs BFS (computed independently in `verify.py`) yields $\sigma(G_{13}) = 888$, $\sigma(\widehat{G_{13}}) = 404$, $\mathsf{P}_\sigma^-(G_{13}) = 484$, whereas exact evaluation of Lemma 2 (and BFS) over all $k \in \{3, \dots, 12\}$ gives $\max_k \mathsf{P}_\sigma^-(\mathcal{H}_{13}(k)) = \mathsf{P}_\sigma^-(\mathcal{H}_{13}(6)) = 482$ (and $\mathsf{P}_\sigma^-(\mathcal{C}_{13}) = 468$). $\square$

---

## 5. What Is Not Established

- We do not refute Conjecture 9 for $2 \le n \le 10$, nor do we exhibit a counterexample for $n = 11$ or $n = 12$ (a short search found none; in fact `13` is the smallest counterexample found in this work).
- We do not determine the true maximum of $\mathsf{P}_\sigma^-(G)$ over all strongly connected simple digraphs of order $n$ (or even whether $\frac{1}{3} n^3$ is asymptotically optimal; note that $F_n$ already beats $\mathcal{H}_n(k^*)$ by $\frac{3 - 2\sqrt{2}}{6} n^3 - O(n^2)$).
- We do not rely on Absil–Mélot's Theorem `thm:bags` (`pos.tex` Eq. (1)); our disproof compares directly against $\max_{3 \le k \le n - 1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ and $\mathsf{P}_\sigma^-(\mathcal{C}_n)$.

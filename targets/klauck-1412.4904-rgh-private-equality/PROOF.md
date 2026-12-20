# Complete Settlement of `klauck-1412.4904-rgh-private-equality`

**Target:** Hartmut Klauck and Supartha Podder, *"New Bounds for the Garden-Hose Model"*, `arXiv:1412.4904v1` [cs.CC] (Dec 16, 2014) / *FSTTCS 2014*, LIPIcs Vol. 29, pp. 481–492, Section 9 "Open Problems", item 4 (`garden_hose.tex` L578):

> "We have proved $RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)$. Is it true that $RGH^{pri}(Equality) = \Theta(n)$? Is there any problem where $RGH^{pri}(f)$ is smaller than $GH(f)$?"

**Verdict (both questions settled unconditionally):**
1. **NO:** $RGH^{pri}(\mathrm{Equality}_n) = O(n / \log n) = o(n)$ (so $RGH^{pri}(\mathrm{Equality}_n)$ is **not** $\Theta(n)$). In fact, for every constant $\varepsilon \in (0, 1/2)$, there is a time-$3$ private-coin garden-hose protocol with one-sided error strictly less than $\varepsilon$ using $O\!\bigl(\frac{n}{\varepsilon \log n}\bigr)$ pipes, where **only Alice** uses private randomness (an exact number of unbiased coin flips) and **Bob is deterministic**.
2. **YES:** $\mathrm{Equality}_n$ itself separates $RGH^{pri}$ from deterministic $GH$ by an asymptotic $\Omega(\log n)$ factor: $GH(\mathrm{Equality}_n) \ge n + 1$ for every $n \ge 1$ (self-contained proof below), whereas $RGH^{pri}(\mathrm{Equality}_n) = O(n / \log n) = o(GH(\mathrm{Equality}_n))$. Concretely, $RGH^{pri}(\mathrm{Equality}_n) < GH(\mathrm{Equality}_n)$ (with one-sided error $< 1/3$, i.e. success probability strictly exceeding $2/3$) holds for **every** $n \ge 1029$ (with uniform sampling over $[s]$), and with exact unbiased coin flips ($s = 2^r$, zero rejection sampling, error $< 1/4$) for **every** $n \ge 2^{21} + 1 = 2{,}097{,}153$.

---

## 1. Model Definition (Exact Match to `1412.4904v1` and `1109.2563v3`)

Let $n \ge 1$ and $\mathrm{Equality}_n : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ be given by $\mathrm{Equality}_n(x, y) = 1$ iff $x = y$.

- **Graph formulation (`arXiv:1412.4904v1`, Section 2.1, `garden_hose.tex` L214–232):**
  A garden-hose protocol of size $s$ has a set $V$ of $s$ pipe vertices and a tap vertex $t \notin V$. On inputs $x, y \in \{0,1\}^n$, Alice chooses a matching $E_A(x)$ on $V \cup \{t\}$ (no self-loops, maximum degree $\le 1$) and Bob chooses a matching $E_B(y)$ on $V$ (no self-loops, maximum degree $\le 1$). Unmatched vertices represent open pipe ends where water may spill. In the multigraph $G(x, y) = (V \cup \{t\}, E_A(x) \cup E_B(y))$ (maximum degree $\le 2$, $\deg(t) \le 1$), the maximal path starting at $t$ is unique and finite; the output is $0$ if its edge length is even and $1$ if its edge length is odd.
- **Equivalence to the bipartite formulation (`arXiv:1109.2563v3`, Section 2, `gardenhose-arxiv.tex` L424–466):**
  With $A_\circ = \{0\} \cup \{v^A : v \in V\}$, $B = \{v^B : v \in V\}$, pipes $E = \{\{v^A, v^B\} : v \in V\}$, Alice's matching $E_{A_\circ}(x)$ on $A_\circ$, and Bob's matching $E_B(y)$ on $B$, the maximal path from $0$ alternates between matching edges and pipe edges, ending in $A_\circ$ (output $0$) iff the number of matching edges in `1412.4904`'s graph is even, and ending in $B$ (output $1$) iff it is odd. Multiple open ends on both sides are explicitly permitted in both papers (`1412.4904v1` L155–156, L226–227; `1109.2563v3` L400–403, L442–443).
- **Private-coin complexity (`arXiv:1412.4904v1`, Section 8, `garden_hose.tex` L541–544):**
  In a private-coin garden-hose protocol with error parameter $\varepsilon \in (0, 1/2)$, Alice and Bob hold independent private random sources $r_A, r_B$, choose matchings $E_A(x, r_A)$ and $E_B(y, r_B)$ on a fixed set $V$ of $s$ pipes (independent of $r_A, r_B$), and satisfy $\Pr_{r_A, r_B}[G(x, y; r_A, r_B) = f(x, y)] \ge 1 - \varepsilon$ for all $(x, y) \in \{0,1\}^n \times \{0,1\}^n$. The paper defines $RGH^{pri}(f)$ for $\varepsilon = 1/3$ (correct with probability at least $2/3$); we write $RGH^{pri}_{\varepsilon}(f)$ for general $\varepsilon$. The **time** of a run is the number of pipes traversed (equivalently, matching edges in `1412.4904`'s graph).

*(Note: A garden-hose protocol is inherently non-uniform—Alice's and Bob's local maps $E_A, E_B$ are arbitrary functions of their inputs and randomness, just as in Newman's theorem used in Claim `REQn` of `1412.4904v1` L557.)*

---

## 2. Lemma 1 — Existence of Large Low-Agreement Permutation Codes

**Lemma 1.** *Let $s \ge 1$ and $0 \le k \le s - 1$ be integers. Let $S_s$ denote the symmetric group on $[s] = \{1, \dots, s\}$. Then there exists a subset $\mathcal{C} \subseteq S_s$ of size $|\mathcal{C}| \ge (k + 1)!$ such that for all distinct $\pi, \sigma \in \mathcal{C}$,*
$$|\{i \in [s] : \pi(i) = \sigma(i)\}| \le k.$$

**Proof.** Call $\pi, \sigma \in S_s$ *$k$-close* if $|\{i \in [s] : \pi(i) = \sigma(i)\}| \ge k + 1$. This relation is symmetric. For any fixed $\pi \in S_s$, let $B(\pi) = \{\sigma \in S_s : \pi \text{ and } \sigma \text{ are } k\text{-close}\}$.

Every $\sigma \in B(\pi)$ agrees with $\pi$ on at least $k + 1$ elements of $[s]$, so there exists a subset $T \subseteq [s]$ of size $|T| = k + 1$ such that $\sigma(i) = \pi(i)$ for all $i \in T$. Since $\pi$ and $\sigma$ are bijections $[s] \to [s]$, we have $\sigma(T) = \pi(T)$, and the restriction $\tau = \sigma|_{[s]\setminus T}$ is a bijection from $[s] \setminus T$ to $[s] \setminus \pi(T)$. Conversely, each pair $(T, \tau)$ with $T \in \binom{[s]}{k+1}$ and $\tau : [s]\setminus T \to [s]\setminus \pi(T)$ bijective determines a unique permutation $\sigma \in S_s$ agreeing with $\pi$ on $T$. Counting pairs $(T, \tau)$ yields
$$|B(\pi)| \le \binom{s}{k + 1} (s - k - 1)! = \frac{s!}{(k + 1)!}.$$

Construct $\mathcal{C} \subseteq S_s$ greedily: start with $\mathcal{C} = \emptyset$, and while there exists $\sigma \in S_s \setminus \bigcup_{\pi \in \mathcal{C}} B(\pi)$, add $\sigma$ to $\mathcal{C}$. Since $S_s$ is finite, the procedure terminates with $S_s = \bigcup_{\pi \in \mathcal{C}} B(\pi)$. By symmetry of $k$-closeness, no two distinct members of $\mathcal{C}$ are $k$-close, so $|\{i \in [s] : \pi(i) = \sigma(i)\}| \le k$ for all distinct $\pi, \sigma \in \mathcal{C}$. Finally,
$$s! = |S_s| \le \sum_{\pi \in \mathcal{C}} |B(\pi)| \le |\mathcal{C}| \cdot \frac{s!}{(k + 1)!},$$
and dividing by $s!/(k+1)! > 0$ gives $|\mathcal{C}| \ge (k + 1)!$. $\square$

---

## 3. Theorem 1 — Time-$3$ Private-Coin Protocol Using $2s + 1$ Pipes

**Theorem 1.** *Let $n, s \ge 1$ and $0 \le k \le s - 1$ be integers such that $(k + 1)! \ge 2^n$. Then there exists a time-$3$ private-coin garden-hose protocol for $\mathrm{Equality}_n$ of size $2s + 1$ in which only Alice uses randomness (choosing $i \in [s]$ uniformly at random) and Bob is deterministic, such that:*
- *For all $x \in \{0,1\}^n$, the protocol outputs $1$ with probability $1$.*
- *For all distinct $x, y \in \{0,1\}^n$, the protocol outputs $0$ with probability at least $1 - k/s$.*

*In particular, $RGH^{pri}_{k/s}(\mathrm{Equality}_n) \le 2s + 1$.*

**Proof.** By Lemma 1, fix a subset $\mathcal{C} \subseteq S_s$ of size $|\mathcal{C}| \ge (k + 1)! \ge 2^n$ whose distinct elements agree on at most $k$ coordinates. Fix any injection $x \mapsto \pi_x$ from $\{0,1\}^n$ into $\mathcal{C}$ (known to both players).

Define a set of $2s + 1$ pipe vertices as the disjoint union
$$V = S \sqcup S' \sqcup \{z\}, \qquad S = \{1, \dots, s\}, \quad S' = \{1', \dots, s'\},$$
with tap vertex $t \notin V$. The protocol proceeds as follows:

- **Alice (input $x \in \{0,1\}^n$, private uniform sample $i \in [s]$):**
  $$E_A(x, i) = \bigl\{\{t, i\},\; \{\pi_x(i)', z\}\bigr\}.$$
  All other vertices in $V$ are left unmatched (open on Alice's side). Since $t, i, \pi_x(i)', z$ belong to the four pairwise disjoint sets $\{t\}, S, S', \{z\}$, they are four distinct vertices; thus $E_A(x, i)$ is a valid matching on $V \cup \{t\}$ with no self-loops.
- **Bob (input $y \in \{0,1\}^n$, deterministic):**
  $$E_B(y) = \bigl\{\{j, \pi_y(j)'\} : j \in [s]\bigr\}.$$
  The reserve pipe $z$ is left unmatched (open on Bob's side). Since $\pi_y : [s] \to [s]$ is a bijection and $S \cap S' = \emptyset$, $E_B(y)$ is a valid matching on $V$ with no self-loops.

**Path analysis.** Fix any $x, y \in \{0,1\}^n$ and $i \in [s]$, and trace the maximal path in $G = (V \cup \{t\}, E_A(x, i) \cup E_B(y))$ starting at $t$:
1. The unique edge incident to $t$ is $\{t, i\} \in E_A(x, i)$, moving from $t$ to $i \in S$.
2. The unique edge of $E_B(y)$ incident to $i$ is $\{i, \pi_y(i)'\}$, moving from $i$ to $\pi_y(i)' \in S'$.
3. Now inspect the edges of $E_A(x, i)$ incident to $\pi_y(i)' \in S'$. The only vertex of $S'$ covered by $E_A(x, i)$ is $\pi_x(i)'$, matched to $z$.
   - **Case 1 ($\pi_y(i) = \pi_x(i)$):** The path traverses $\{\pi_x(i)', z\} \in E_A(x, i)$ to $z$. Since $z$ is unmatched in $E_B(y)$, the path terminates at $z$. Its path is $(t, i, \pi_x(i)', z)$ of length $3$ (odd), so the output is $1$ (in the bipartite model: $0 - i^A - i^B - \pi_x(i)'^B - \pi_x(i)'^A - z^A - z^B$, spilling at $z^B \in B$).
   - **Case 2 ($\pi_y(i) \neq \pi_x(i)$):** Then $\pi_y(i)'$ is unmatched in $E_A(x, i)$, so the path terminates at $\pi_y(i)'$. Its path is $(t, i, \pi_y(i)')$ of length $2$ (even), so the output is $0$ (in the bipartite model: $0 - i^A - i^B - \pi_y(i)'^B - \pi_y(i)'^A$, spilling at $\pi_y(i)'^A \in A_\circ$).

In both cases the water traverses at most $3$ pipes (time $\le 3$).

**Correctness probabilities.**
- If $x = y$, then $\pi_y(i) = \pi_x(i)$ for every $i \in [s]$, so Case 1 occurs with probability $1$ and the protocol outputs $1$ with probability $1$.
- If $x \neq y$, then $\pi_x, \pi_y$ are distinct members of $\mathcal{C}$, so $|\{i \in [s] : \pi_y(i) = \pi_x(i)\}| \le k$. Thus Case 1 occurs with probability at most $k/s$, and Case 2 (output $0$) occurs with probability at least $1 - k/s$.

(Notice that no assumption on Bob's private randomness $r_B$ is needed: Bob ignores $r_B$, so the probability over $(r_A, r_B)$ equals the probability over $i = r_A$ alone.) $\square$

*Sanity check against Klauck–Podder's $R^{\parallel pri}$ reduction (`1412.4904v1`, L569–570):* Sending Alice's matching $E_A(x, i)$ costs $O(\log s) = O(\log n)$ bits, while sending Bob's matching $E_B(y)$ costs $\lceil \log_2(s!) \rceil = \Theta(s \log s) = \Theta(n)$ bits; the total SMP cost is $\Theta(n) \ge \Omega(\sqrt{n})$, completely consistent with Newman–Szegedy.

*Why permutations instead of Reed–Solomon codes?* A naive large-alphabet error-correcting code $E : \{0,1\}^n \to [s]^s$ fails in the garden-hose model because $j \mapsto E(y)_j$ can collide (creating Y-junctions), whereas using a permutation code $\mathcal{C} \subseteq S_s$ ensures $E_B(y)$ is a valid matching with zero Y-junctions and only one extra reserve pipe $z$.

---

## 4. Corollary 1 — Asymptotic $O(n / \log n)$ Bound Using Exact Fair Coin Flips (Answers Q1: **NO**)

First note a completely elementary pure-integer factorial lower bound.

**Lemma 2.** *For every integer $t \ge 1$, letting $m = 2^t$, we have*
$$m! \ge 2^{(t - 2) 2^t + 2} > 2^{(t - 2) 2^t}.$$

**Proof.** Partition $\{2, \dots, 2^t\}$ into the $t$ dyadic blocks $I_i = \{2^{i-1} + 1, \dots, 2^i\}$ for $i = 1, \dots, t$. Block $I_i$ contains $2^{i-1}$ integers, each strictly greater than $2^{i-1}$, so
$$m! = \prod_{i=1}^t \prod_{j \in I_i} j \ge \prod_{i=1}^t \bigl(2^{i-1}\bigr)^{2^{i-1}} = 2^{\sum_{i=1}^t (i-1)2^{i-1}}.$$
We verify $\sum_{i=1}^t (i-1)2^{i-1} = (t-2)2^t + 2$ by induction on $t$: for $t = 1$, both sides equal $0$; for the step $t \to t + 1$,
$$\bigl((t-2)2^t + 2\bigr) + t \cdot 2^t = (2t - 2)2^t + 2 = (t - 1)2^{t+1} + 2. \qquad \square$$

**Corollary 1.** *For every $\varepsilon \in (0, 1/2)$ and every integer $n \ge 1$, let $c \ge 2$ be the smallest integer with $2^{-c} \le \varepsilon$, and let $t \ge 3$ be the smallest integer with $(t - 2)2^t \ge n$. Setting $m = 2^t$, $k = m - 1$, and $s = 2^{t+c}$, Theorem 1 yields a time-$3$ private-coin garden-hose protocol for $\mathrm{Equality}_n$ of size $2s + 1 = 2^{t+c+1} + 1$ using exactly $t + c$ unbiased coin flips for Alice (and $0$ for Bob), with one-sided error strictly less than $2^{-c} \le \varepsilon$. For all $n \ge 2$,*
$$RGH^{pri}_{\varepsilon}(\mathrm{Equality}_n) \le 2s + 1 < \frac{64 n}{\varepsilon \log_2 n} + 1.$$
*In particular, taking $\varepsilon = 1/3$ ($c = 2$, error $< 1/4 < 1/3$, success probability $> 3/4 > 2/3$),*
$$RGH^{pri}(\mathrm{Equality}_n) \le 2^{t+3} + 1 < \frac{128 n}{\log_2 n} + 1 = O\!\left(\frac{n}{\log n}\right) = o(n).$$
*Thus it is **FALSE** that $RGH^{pri}(\mathrm{Equality}_n) = \Theta(n)$.*

**Proof.** Since $k + 1 = m = 2^t$, Lemma 2 gives $(k + 1)! > 2^{(t-2)2^t} \ge 2^n$. Since $s = 2^{t+c}$ is a power of $2$, choosing $i \in [s]$ uniformly at random uses exactly $t + c$ unbiased fair coin flips (with zero rejection sampling or bias). The error probability on $x \neq y$ is at most $k/s = (2^t - 1)/2^{t+c} < 2^{-c} \le \varepsilon$.

For the explicit upper bound on $2s + 1$ when $n \ge 2$:
- **Case $n \ge 9$:** Since $(3 - 2)2^3 = 8 < n$, minimality of $t$ gives $t \ge 4$ and $(t - 3)2^{t-1} < n$. Because $t \ge 4$ implies $t - 3 \ge t/4$, we obtain $t \cdot 2^{t-3} < n$, hence $2^t < 8n/t$, so $2s = 2^{t+c+1} < 2^{c+4} n / t$. Moreover, $2^t > t - 2$ (as $2^t \ge 16 > 2$ and each step doubles $2^t$ while increasing $t - 2$ by $1$), so $2^{2t} > (t - 2)2^t \ge n$, giving $t > \frac{1}{2}\log_2 n$. Thus $2s + 1 < \frac{2^{c+5} n}{\log_2 n} + 1$.
- **Case $2 \le n \le 8$:** Here $t = 3$, so $2s = 2^{c+4}$. For every $n \in \{2, \dots, 8\}$, we have $n / \log_2 n > 1/2$ (indeed $2^{2n} > n$ for all $n \ge 1$), so $2^{c+4} = \frac{1}{2} \cdot 2^{c+5} < \frac{2^{c+5} n}{\log_2 n}$, and hence $2s + 1 < \frac{2^{c+5} n}{\log_2 n} + 1$.

Finally, by minimality of $c$ and $\varepsilon \in (0, 1/2)$, we have $c \ge 2$ and $2^{c-1} < 1/\varepsilon$, so $2^{c+5} < 64/\varepsilon$, yielding $2s + 1 < \frac{64n}{\varepsilon \log_2 n} + 1$. For $\varepsilon = 1/3$, $c = 2$ gives $2^{c+5} = 128$, so $2s + 1 < \frac{128 n}{\log_2 n} + 1 = o(n)$. $\square$

*(Remark: The leading constant $128$ can be improved to $6 + o(1)$ by choosing $k = \lfloor s/3 \rfloor$ and using $(k+1)! > ((k+1)/e)^{k+1}$; we use Lemma 2 above because it requires zero Stirling approximation or transcendental constants. Note also that our protocol leaves $\Omega(\sqrt{n}/\log n) \le RGH^{pri}(\mathrm{Equality}_n) \le O(n/\log n)$; pinning down the exact exponent between $1/2$ and $1$ is not needed for either question in item 4.)*

---

## 5. Theorem 2 — Deterministic Lower Bound $GH(\mathrm{Equality}_n) \ge n + 1$ (Answers Q2: **YES**)

For completeness, we include a self-contained proof of Pietrzak's linear lower bound (cf. `1109.2563v3` L557–558 and `1412.4904v1` L178, Appendix `thm:ncc` L594–614).

**Theorem 2.** *For every integer $n \ge 1$, $GH(\mathrm{Equality}_n) \ge n + 1$.*

**Proof.** Let $G = (A_\circ \cup B, E \cup E_{A_\circ}(x) \cup E_B(y))$ be a deterministic garden-hose game of size $s$ (in the bipartite formulation of `1109.2563v3`, equivalent to `1412.4904v1`) computing $\mathrm{Equality}_n$. For each $x \in \{0,1\}^n$, let $\pi(x, x)$ be the maximal path starting at the tap $0 \in A_\circ$ in $G(x, x)$, and let $W_x \subseteq [s]$ be the set of pipes (edges of $E$) traversed by $\pi(x, x)$.

Since $\mathrm{Equality}_n(x, x) = 1$, $\pi(x, x)$ starts at $0 \in A_\circ$ and ends at some vertex $b_x \in B$. Because $G(x, x)$ has maximum degree $2$, $\deg(0) = 1$, and edges alternate between $E_{A_\circ}(x)$, $E$, and $E_B(x)$, the path takes the form
$$0 - v_1^A - v_1^B - v_2^B - v_2^A - v_3^A - v_3^B - \cdots - v_m^A - v_m^B = b_x$$
for distinct pipes $v_1, \dots, v_m \in [s]$ (so $W_x = \{v_1, \dots, v_m\}$). In particular:
1. $m = |W_x|$ is **odd** (so $W_x$ is an odd-size subset of $[s]$; in particular $s \ge 1$).
2. On Alice's side, $E_{A_\circ}(x)$ matches $0$ with $v_1^A$ and pairs $v_{2j}^A$ with $v_{2j+1}^A$ for $1 \le j \le (m-1)/2$. Hence every vertex in $\{0\} \cup W_x^A$ is matched in $E_{A_\circ}(x)$ to another vertex in $\{0\} \cup W_x^A$ (no edge of $E_{A_\circ}(x)$ leaves $\{0\} \cup W_x^A$, and no vertex of $\{0\} \cup W_x^A$ is unmatched).
3. On Bob's side, $E_B(x)$ pairs $v_{2j-1}^B$ with $v_{2j}^B$ for $1 \le j \le (m-1)/2$ and leaves $b_x = v_m^B$ unmatched. Hence no edge of $E_B(x)$ leaves $W_x^B$, every vertex in $W_x^B \setminus \{b_x\}$ is matched in $E_B(x)$, and $b_x$ is unmatched in $E_B(x)$.

Now suppose $W_x = W_y = S$ for some $x, y \in \{0,1\}^n$. Consider $U = \{0\} \cup S^A \cup S^B$ in the graph $G(x, y) = (A_\circ \cup B, E \cup E_{A_\circ}(x) \cup E_B(y))$. By properties (2) and (3) (applied to $x$ on Alice's side and $y$ on Bob's side), and since $E$ pairs $S^A$ with $S^B$, no edge of $G(x, y)$ joins a vertex of $U$ to a vertex outside $U$. Moreover, the degrees of vertices in $U$ within $G(x, y)$ are:
- $\deg(0) = 1$ (one edge from $E_{A_\circ}(x)$, none from $E$ or $E_B(y)$),
- $\deg(v^A) = 2$ for every $v \in S$ (one edge from $E$, one from $E_{A_\circ}(x)$),
- $\deg(v^B) = 2$ for every $v \in S \setminus \{b_y\}$ (one edge from $E$, one from $E_B(y)$),
- $\deg(b_y) = 1$ (one edge from $E$, none from $E_B(y)$).

Thus $U$ is a union of connected components of $G(x, y)$ containing **exactly two** vertices of degree $1$, namely $0 \in A_\circ$ and $b_y \in B$. Consequently, the maximal path $\pi(x, y)$ starting at $0$ must terminate at $b_y \in B$, which implies $G(x, y) = 1$. Since $G$ computes $\mathrm{Equality}_n$, we must have $x = y$.

Therefore $x \mapsto W_x$ is an injection from $\{0,1\}^n$ into the family of odd-size subsets of $[s]$. Since $s \ge 1$, there are exactly $2^{s-1}$ odd-size subsets of $[s]$, so $2^n \le 2^{s-1}$, giving $s \ge n + 1$. $\square$

---

## 6. Corollary 2 — Unconditional Strict Separation $RGH^{pri}(\mathrm{Equality}_n) < GH(\mathrm{Equality}_n)$

**Corollary 2.** *The function family $\mathrm{Equality}_n$ satisfies:*
1. *Asymptotically, $RGH^{pri}(\mathrm{Equality}_n) / GH(\mathrm{Equality}_n) = O(1 / \log n) \to 0$ (and the same holds for $RGH^{pri}_{\varepsilon}(\mathrm{Equality}_n)$ for every fixed $\varepsilon \in (0, 1/2)$).*
2. *Strictly, with exact unbiased coin flips ($s = 2^{t+2}$, error $< 1/4 < 1/3$, success probability $> 3/4 > 2/3$), $RGH^{pri}(\mathrm{Equality}_n) < GH(\mathrm{Equality}_n)$ holds for **every** $n \ge 2^{21} + 1 = 2{,}097{,}153$.*
3. *Strictly, with uniform sampling $i \in [s]$ (error $< 1/3$, success probability $> 2/3$), $RGH^{pri}(\mathrm{Equality}_n) < GH(\mathrm{Equality}_n)$ holds for **every** $n \ge 1029$.*

**Proof.**
1. Immediate from Corollary 1 and Theorem 2: $\frac{RGH^{pri}_{\varepsilon}(\mathrm{Equality}_n)}{GH(\mathrm{Equality}_n)} < \frac{64 n / (\varepsilon \log_2 n) + 1}{n + 1} = O(1 / \log n)$.
2. For any $n \ge 2^{21} + 1$, let $t \ge 18$ be the smallest integer with $(t - 2)2^t \ge n$ (note that at $t = 18$, $(18 - 2)2^{18} = 2^{22} \ge 2^{21} + 1$; at $t = 17$, $(17 - 2)2^{17} = 15 \cdot 2^{17} < 2^{21} + 1$). By minimality of $t$ (when $t \ge 19$) and directly (when $t = 18$), we have $n \ge 2^{21} + 1 > 2^{21} = 16 \cdot 2^{17}$ for $t = 18$, and for $t \ge 19$, $n > (t - 3)2^{t-1} \ge 16 \cdot 2^{t-1} = 2^{t+3}$. Thus in all cases $t \ge 18$, we have $2s + 1 = 2^{t+3} + 1 \le n < n + 1 \le GH(\mathrm{Equality}_n)$ by Corollary 1 (with $c = 2$) and Theorem 2.
3. For any $n \ge 1029$, set $s = \lfloor (n - 1)/2 \rfloor$ and $k = \lfloor (s - 1)/3 \rfloor$. Then:
   - $2s + 1 \le (n - 1) + 1 = n < n + 1 \le GH(\mathrm{Equality}_n)$ by Theorem 2;
   - $3k \le s - 1 < s$, so $k/s < 1/3$ (success probability $> 2/3$ strictly);
   - $(k + 1)! \ge 2^n$: verified directly for the six consecutive base cases $n \in \{1029, 1030, 1031, 1032, 1033, 1034\}$ (where $k = 171$ and $172! \ge 2^{1034}$ — checked with exact integer arithmetic in `verify.py`). For the induction step $n \mapsto n + 6$, notice $s$ increases by exactly $3$, so $k$ increases by exactly $1$; hence $(k + 1)!$ multiplies by $k + 2 \ge 173 > 64 = 2^6$, while $2^n$ multiplies by $2^6 = 64$. Thus $(k + 1)! \ge 2^n$ holds for all $n \ge 1029$, and Theorem 1 gives $RGH^{pri}(\mathrm{Equality}_n) \le 2s + 1 \le n < n + 1 \le GH(\mathrm{Equality}_n)$. $\square$

---

## 7. Verification Summary (`verify.py`)

`verify.py` (pure stdlib, exact integer arithmetic, zero floats, zero `ast.Div`) checks all five suites under `.venv/bin/python -B -W error -u`:
1. **Suite 1 — Lemma 1 (greedy bound & explicit codes):** verifies $|B(\pi)| \le s!/(k+1)!$ exhaustively on $S_s$ for $(s, k) \in \{(3,0),(3,1),(4,0),(4,1),(4,2),(5,1),(5,2)\}$, constructs explicit pairwise $\le k$-agreeing permutation codes meeting $|\mathcal{C}| \ge (k+1)!$, and verifies every pair $(x, y)$ directly.
2. **Suite 2 — Theorem 1 (full graph simulation in both models):** explicitly builds $E_A(x, i)$ and $E_B(y)$ for:
   - $n = 2$, $s = 4$, $k = 0$ (4 cyclic shifts, $2s+1 = 9$, error $0$),
   - $n = 3$, $s = 8$, $k = 0$ (8 cyclic shifts, $2s+1 = 17$, error $0$),
   - $n = 4$, $s = 10$, $k = 3$ (explicit greedy code of size $16$ in $S_{10}$, where Lemma 1 literally guarantees $(k+1)! = 24 \ge 16$; $2s+1 = 21$, error $\le 3/10 < 1/3$),
   - $n = 5$, $s = 7$, $k = 2$ (explicit greedy code of size $32$ in $S_7$, $2s+1 = 15$, error $\le 2/7 < 1/3$),
   - $n = 5$, $s = 10$, $k = 2$ (explicit greedy code of size $32$ in $S_{10}$, $2s+1 = 21$, error $\le 2/10 = 1/5 < 1/3$),
   verifying valid matchings (no self-loops, max degree 1), exact path termination, time $\le 3$, equivalence of `1412.4904` parity and `1109.2563` side-of-exit formulations, exact probability $1$ on all $x = y$, and exact probability $\ge 1 - k/s$ on all $x \neq y$.
3. **Suite 3 — Lemma 2 & Corollary 1 (exact integer bounds):** verifies $\sum_{i=1}^t (i-1)2^{i-1} = (t-2)2^t + 2$ for $t = 1..40$, exact $m! \ge 2^{(t-2)2^t + 2}$ for $t = 1..10$, the algebraic step inequalities `4*(t-3) >= t`, `2^t > t-2` ($t = 4..49$), and `2^{2n} > n` ($n = 2..8$), plus the minimal-$c$ inequalities for sample rational $\varepsilon \in \{1/3, 1/4, 1/10, 1/100, 49/100\}$.
4. **Suite 4 — Theorem 2 (deterministic $GH(\mathrm{Equality}_n) \ge n + 1$):** exhaustively checks all deterministic garden-hose games of sizes $s = 1, 2$ for $n = 1$ (none computes $\mathrm{Equality}_1$), exhibits a valid deterministic game of size $s = 3$ for $n = 1$, verifies the odd-size wet-set injection property on the $(2^n+1)$-pipe deterministic protocol from `1109.2563` Proposition `prop:exp` for $n = 1, 2, 3$, and checks the odd-subset count identity $\sum_{r \text{ odd}} \binom{s}{r} = 2^{s-1}$ for $s = 1..12$.
5. **Suite 5 — Corollary 2 (exact crossover & induction):** verifies all 6 base cases $n = 1029..1034$ for $(k+1)! \ge 2^n$, $3k < s$, $2s+1 < n+1$, checks $n = 1029..1100$ and the exact step multiplier $k + 2 \ge 173 > 64$, checks $n = 1028$ fails, and verifies the dyadic $t = 18$ threshold ($n \ge 2^{21} + 1 = 2{,}097{,}153$, $s = 2^{20}$, $2s + 1 = 2^{21} + 1 < 2^{21} + 2$).

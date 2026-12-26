# Positive Resolution of Maňuch's Open Problem 2 (Conjugate Primitive Roots and Bi-Infinite Factorizations)

## Problem Statement and Main Result

We resolve **Open Problem 2** posed by Ján Maňuch in *"Defect Effect of Bi-infinite Words in the Two-element Case"*, *Discrete Mathematics & Theoretical Computer Science* **4**(2):273–290 (2001; received July 18, 2000; accepted September 2000; `doi:10.46298/dmtcs.279`), Section 6, p. 289:

> **Open problem 2.** *"Let $X \subseteq \Sigma^+$ be a finite set satisfying $\mathrm{rc}(X) = \mathrm{card}(X)$. Suppose that primitive roots of all elements of $X$ are conjugates and that a bi-infinite word $w$ has at least two different $X$-factorizations. Are all $X$-factorizations of $w$ of the form $\alpha^\mathbb{Z}$, where $\alpha \in X$?"*

Here $\Sigma$ is a finite alphabet, $\mathrm{rc}(X) := \min\{\mathrm{card}(Y) : X \subseteq Y^+\}$ is the combinatorial rank of $X$, and $\rho(\alpha)$ denotes the primitive root of $\alpha \in \Sigma^+$.

### Main Theorem

**Theorem 1 (Answer to Open Problem 2: YES).** *Let $X \subseteq \Sigma^+$ be a finite set satisfying $\mathrm{rc}(X) = \mathrm{card}(X)$ such that the primitive roots of all elements of $X$ are conjugates. If a bi-infinite word $w \in \Sigma^\mathbb{Z}$ has at least two different $X$-factorizations, then **every** $X$-factorization of $w$ is of the form $\alpha^\mathbb{Z}$ for some $\alpha \in X$.*

**Corollary 2 (Conjugate case of Open Problem 1).** *Under the hypotheses of Theorem 1 with $\mathrm{card}(X) \ge 2$, no bi-infinite word $w \in \Sigma^\mathbb{Z}$ admits two different $X$-factorizations that both contain all elements of $X$.*

---

## 1. Preliminaries and Reduction to Acyclicity of $G(p, s)$

We follow the exact notation of Maňuch (2001, §§2–3, pp. 274–277). For a finite word $p = p[0] p[1] \cdots p[L - 1] \in \Sigma^L$ ($L \ge 1$) and $d \in \mathbb{Z}_L := \{0, 1, \dots, L - 1\}$, write $p^{(d)} \in \Sigma^L$ for the cyclic shift
$$p^{(d)}[j] := p[(d + j) \bmod L] \qquad (0 \le j < L).$$
If $p$ is primitive, its $L$ cyclic shifts $p^{(0)}, \dots, p^{(L - 1)}$ are pairwise distinct (Lemma 2 of Maňuch 2001, p. 276). Recall also from Maňuch (2001, pp. 276–277):
- **Lemma 1 (Fine–Wilf):** If $u^\mathbb{N}$ and $v^\mathbb{N}$ share a prefix of length at least $|u| + |v| - \gcd(|u|, |v|)$, then $u$ and $v$ are powers of a common word.
- **Lemma 5 (Dependency graph $G_X$):** For any finite $X \subseteq \Sigma^+$, $\mathrm{rc}(X)$ is at most the number of connected components of the graph $G_X = (X, E_X)$ with $(x, y) \in E_X$ iff $x X^\mathbb{N} \cap y X^\mathbb{N} \neq \emptyset$. In particular, if $\mathrm{rc}(X) = \mathrm{card}(X)$, then any two different $X$-factorizations $F_1, F_2$ of a bi-infinite word $w$ must be **disjoint** (share no cut-position): otherwise, from a shared cut-position $i_0$, looking either right or left to the first differing pair of factors yields an edge in $G_X$ or $G_{X^R}$, forcing $\mathrm{rc}(X) = \mathrm{rc}(X^R) \le \mathrm{card}(X) - 1$.
- **Theorem 1 (`[KMP2]`, p. 276):** If a bi-infinite word $w$ admits two different $X$-factorizations $F_1, F_2$ and $\mathrm{rc}(X) = \mathrm{card}(X)$, then $w$, $F_1$, and $F_2$ are all periodic.

For a primitive word $p \in \Sigma^L$ ($L \ge 2$) and an integer shift $s \in \{1, \dots, L - 1\}$, define the finite bipartite directed graph $G(p, s)$ on vertex set $\{A(x), B(y) : x, y \in \mathbb{Z}_L\}$ with directed edges:
- $A(x) \to B(y)$ iff $y \not\equiv x + s \pmod L$ and $p[(x + s + j) \bmod L] = p[(y + j) \bmod L]$ for all $0 \le j < L - s$;
- $B(y) \to A(z)$ iff $z \not\equiv y - s \pmod L$ and $p[(y + L - s + j) \bmod L] = p[(z + j) \bmod L]$ for all $0 \le j < s$.

**Proposition 1 (Reduction to Acyclicity of $G(p, s)$).** *Let $X = \{\alpha_1, \dots, \alpha_k\} \subseteq \Sigma^+$ satisfy $\mathrm{rc}(X) = k$ and $\alpha_i = (p^{(d_i)})^{e_i}$ ($e_i \ge 1$) for a primitive word $p \in \Sigma^L$ and offsets $d_i \in \mathbb{Z}_L$. If a bi-infinite word $w \in \Sigma^\mathbb{Z}$ admits two different $X$-factorizations $F_1, F_2$ that are not both of the form $\alpha^\mathbb{Z}$ ($\alpha \in X$), then $L \ge 2$ and there exists $s \in \{1, \dots, L - 1\}$ such that $G(p, s)$ contains a directed cycle.*

*Proof.* If $k = 1$, every $X$-factorization is trivially $\alpha_1^\mathbb{Z}$. Assume $k \ge 2$. If $d_i = d_j$ for some $i \neq j$, then $Y := (X \setminus \{\alpha_i, \alpha_j\}) \cup \{p^{(d_i)}\}$ has $|Y| \le k - 1$ and $X \subseteq Y^+$, contradicting $\mathrm{rc}(X) = k$. Hence $d_1, \dots, d_k \in \mathbb{Z}_L$ are pairwise distinct, which forces $L \ge k \ge 2$. Set $D := \{d_1, \dots, d_k\}$ and $X' := \{p^{(d_1)}, \dots, p^{(d_k)}\}$. Since $p$ is primitive, $|X'| = k$. Because $X \subseteq (X')^+$, any $Y$ with $X' \subseteq Y^+$ satisfies $X \subseteq Y^+$, so $k = \mathrm{rc}(X) \le \mathrm{rc}(X') \le |X'| = k$, giving $\mathrm{rc}(X') = k$.

Refine $F_1$ and $F_2$ into $X'$-factorizations $F'_1$ and $F'_2$ of $w$ by splitting each factor $\alpha_i = (p^{(d_i)})^{e_i}$ into $e_i$ consecutive copies of $p^{(d_i)}$.

**Case 1 ($F'_1 = F'_2$).** By Lemma 5 (since $\mathrm{rc}(X) = k$), $F_1$ and $F_2$ are disjoint. Suppose $F_1$ contains two adjacent distinct factors $\alpha_i, \alpha_j$ ($i \neq j$) meeting at a cut-position $c \in \mathbb{Z}$. Since $F_1$ and $F_2$ are disjoint, $c$ is strictly inside some factor $\alpha_r = (p^{(d_r)})^{e_r}$ of $F_2$. Because $F'_1 = F'_2$ has cuts at $c + L\mathbb{Z}$, $\alpha_r$ covers both length-$L$ blocks $[c - L, c)$ and $[c, c + L)$, forcing $p^{(d_i)} = p^{(d_r)} = p^{(d_j)}$ and hence $d_i = d_j$, contradicting distinctness of $d_1, \dots, d_k$. Thus every pair of adjacent factors in $F_1$ (and symmetrically in $F_2$) is equal, so both $F_1$ and $F_2$ have the form $\alpha^\mathbb{Z}$ ($\alpha \in X$), contrary to hypothesis.

**Case 2 ($F'_1 \neq F'_2$).** Since $\mathrm{rc}(X') = |X'| = k$, Lemma 5 implies $F'_1$ and $F'_2$ are disjoint. As every element of $X'$ has length $L$, choosing a representation of $w$ puts the cut-positions of $F'_1$ at $L\mathbb{Z}$ and those of $F'_2$ at $s + L\mathbb{Z}$ for a unique constant shift $s \in \{1, \dots, L - 1\}$. By Maňuch's Theorem 1 (`[KMP2]`), $F'_1$ and $F'_2$ are periodic, so they admit a common factor-period $m \ge 1$ (word-period $m L$): for each $t \in \mathbb{Z}_m$, the block $[tL, (t+1)L)$ of $F'_1$ is $p^{(a_t)}$ and the block $[tL + s, (t+1)L + s)$ of $F'_2$ is $p^{(b_t)}$, with $a_t, b_t \in D$. Comparing letters on $[tL + s, (t+1)L)$ and $[(t+1)L, (t+1)L + s)$ yields, for all $t \in \mathbb{Z}_m$:
- **(R1):** $p[(a_t + s + j) \bmod L] = p[(b_t + j) \bmod L]$ for all $0 \le j < L - s$;
- **(R2):** $p[(b_t + L - s + j) \bmod L] = p[(a_{t+1} + j) \bmod L]$ for all $0 \le j < s$.

Set $\delta_t := (b_t - a_t - s) \bmod L$ and $\gamma_t := (a_{t+1} - b_t + s) \bmod L$.

*Claim:* For every $t \in \mathbb{Z}_m$, $\delta_t = 0 \implies a_{t+1} = a_t$, and $\gamma_t = 0 \implies b_{t+1} = b_t$.

To prove the first implication, suppose $\delta_t = 0$ (so $b_t \equiv a_t + s \pmod L$) and $a_{t+1} \neq a_t$. Write $p^{(a_t)} = u v$ with $|u| = s$ and $|v| = L - s$; then $p^{(b_t)} = v u$. By (R2), $u$ is the length-$s$ prefix of $p^{(a_{t+1})}$. Define the spliced bi-infinite word $w^* \in \Sigma^\mathbb{Z}$ by placing $p^{(a_t)}$ on $[nL, (n+1)L)$ for all $n < 0$, and placing $p^{(a_{t + 1 + (n \bmod m)})}$ on $[nL, (n+1)L)$ for all $n \ge 0$. Then $w^*$ admits two disjoint (hence different) $X'$-factorizations:
- $G_1$ with cuts at $L\mathbb{Z}$, using $p^{(a_t)}$ for $n < 0$ and $p^{(a_{t+1+(n \bmod m)})}$ for $n \ge 0$;
- $G_2$ with cuts at $s + L\mathbb{Z}$, using $vu = p^{(b_t)}$ on $[nL + s, (n+1)L + s)$ for all $n \le -1$ (at $n = -1$, $[-L + s, 0)$ is $v$ and $[0, s)$ is the length-$s$ prefix $u$ of $p^{(a_{t+1})}$), and using $p^{(b_{t+1+(n \bmod m)})}$ for all $n \ge 0$ by (R1)–(R2).

We show that $w^*$ is **non-periodic**. Suppose for contradiction that $w^*$ has a positive period $P \ge 1$. Consider the right-infinite word $r[j] := w^*[-1 - j]$ ($j \ge 0$). Since $w^*[i] = w^*[i + P]$ for all $i \in \mathbb{Z}$ and $w^*[i] = w^*[i + L]$ for all $i < -L$, the word $r$ has both period $P$ and period $L$. By Lemma 1 (Fine–Wilf), $r$ has period $g := \gcd(P, L)$, so its length-$L$ prefix $(p^{(a_t)})^R$ has period $g \mid L$. Because $p^{(a_t)}$ is primitive, $g = L$, i.e., $P = q L$ for some $q \ge 1$. Then for every $0 \le j < L$, $w^*[j] = w^*[j - q L] = p^{(a_t)}[j]$ (as $j - q L < 0$), so $p^{(a_{t+1})} = w^*[0 \dots L - 1] = p^{(a_t)}$, contradicting $a_{t+1} \neq a_t$ by primitivity of $p$. Thus $w^*$ is non-periodic and $X'$-ambiguous, contradicting Maňuch's Theorem 1 (`[KMP2]`) and $\mathrm{rc}(X') = k$.

The second implication ($\gamma_t = 0 \implies b_{t+1} = b_t$) is completely symmetric, swapping the roles of $F'_1, F'_2$ and replacing $s$ with $L - s$ (splicing $(p^{(b_t)})^{-\mathbb{N}}$ with $p^{(b_{t+1})} p^{(b_{t+2})} \cdots$).

Now observe that $\delta_t = 0 \implies a_{t+1} = a_t \implies \gamma_t = (-\delta_t) \bmod L = 0$, and $\gamma_t = 0 \implies b_{t+1} = b_t \implies \delta_{t+1} = (-\gamma_t) \bmod L = 0$. By induction around $\mathbb{Z}_m$, if any $\delta_t = 0$ or $\gamma_t = 0$, then $a_t = a_0$ and $b_t = (a_0 + s) \bmod L$ for all $t \in \mathbb{Z}_m$. Since $d_1, \dots, d_k$ are pairwise distinct, each $p^{(d_i)}$ is the primitive root of a unique $\alpha_i \in X$, forcing $F_1 = \alpha_i^\mathbb{Z}$ and $F_2 = \alpha_j^\mathbb{Z}$, contrary to hypothesis. Hence $\delta_t \neq 0$ and $\gamma_t \neq 0$ for all $t \in \mathbb{Z}_m$, so $A(a_0) \to B(b_0) \to A(a_1) \to \cdots \to B(b_{m-1}) \to A(a_0)$ is a directed cycle in $G(p, s)$. $\square$

---

## 2. Two-Interval Piecewise Translations on $\mathbb{Z}_L$

Fix integers $L \ge 2$, $1 \le a < L$, and $1 \le k_1, k_2 < L$. Define the two-interval piecewise translation $\phi = \phi_{L, a, k_1, k_2} : \mathbb{Z}_L \to \mathbb{Z}_L$ and its reversed-shift counterpart $\psi = \psi_{L, a, k_1, k_2} : \mathbb{Z}_L \to \mathbb{Z}_L$ by
$$\phi(x) := \begin{cases} (x + k_1) \bmod L & \text{if } 0 \le x < a, \\ (x + k_2) \bmod L & \text{if } a \le x < L, \end{cases} \qquad \psi(x) := \begin{cases} (x - k_1) \bmod L & \text{if } 0 \le x < a, \\ (x - k_2) \bmod L & \text{if } a \le x < L. \end{cases}$$
Notice two immediate identities:
1. **Shift identity:** $\psi_{L, a, k_1, k_2} = \phi_{L, a, L - k_1, L - k_2}$, with $\gcd(L - k_1, L - k_2, L) = \gcd(k_1, k_2, L)$.
2. **Reflection conjugacy:** The involution $\rho(x) := (a - 1 - x) \bmod L$ maps $[0, a)$ onto $[0, a)$ and $[a, L)$ onto $[a, L)$, and satisfies $\rho(\phi(x)) = \psi(\rho(x))$ for all $x \in \mathbb{Z}_L$. Hence $\phi_{L, a, k_1, k_2}$ and $\psi_{L, a, k_1, k_2}$ have the exact same number of directed cycles.

For any subset $C \subseteq \mathbb{Z}_L$ and $t \in \mathbb{Z}$, write $C + t := \{(x + t) \bmod L : x \in C\}$.

**Lemma 2 (No Disjoint $(0, a)$-Cycles in Coprime Piecewise Translations).** *Let $L \ge 2$, $1 \le a < L$, and $1 \le k_1, k_2 < L$ with $\gcd(k_1, k_2, L) = 1$. Then there do **not** exist two distinct (hence disjoint) directed cycles $C_0, C_a$ of $\phi_{L, a, k_1, k_2}$ such that $0 \in C_0$ and $a \in C_a$.*

*Proof.* Assume for contradiction that $C_0 \ni 0$ and $C_a \ni a$ are distinct directed cycles of $\phi := \phi_{L, a, k_1, k_2}$. Since $\phi$ is a function (every vertex has out-degree $1$), distinct directed cycles of $\phi$ are disjoint: $C_0 \cap C_a = \emptyset$.

Observe that if $C \subseteq \mathbb{Z}_L$ is any directed cycle of $\phi$ satisfying $C \cap \{a - 1, L - 1\} = \emptyset$, then for every $x \in C$, $x$ and $(x + 1) \bmod L$ lie in the same interval ($[0, a)$ or $[a, L)$), so $\phi((x + 1) \bmod L) = (\phi(x) + 1) \bmod L$; hence $C + 1$ is also a directed cycle of $\phi$. Symmetrically, if $C \cap \{0, a\} = \emptyset$, then $C - 1$ is a directed cycle of $\phi$.

Since $0 \in C_0$ gives $a - 1 \in C_0 + (a - 1)$, there is a minimal integer $t_0 \ge 0$ such that $(C_0 + t_0) \cap \{a - 1, L - 1\} \neq \emptyset$. Likewise, since $a \in C_a$ gives $L - 1 \in C_a + (L - 1 - a)$, there is a minimal integer $t_a \ge 0$ such that $(C_a + t_a) \cap \{a - 1, L - 1\} \neq \emptyset$. By induction, $C_0 + t$ is a cycle of $\phi$ for all $0 \le t \le t_0$, and $C_a + t$ is a cycle of $\phi$ for all $0 \le t \le t_a$. Set
$$\mathcal{C} := \{C_0, C_0 + 1, \dots, C_0 + t_0,\; C_a, C_a + 1, \dots, C_a + t_a\}.$$

**Step 1 (All $M := (t_0 + 1) + (t_a + 1)$ cycles in $\mathcal{C}$ are pairwise distinct, hence disjoint).**
- If $C_0 + t = C_0 + t'$ with $0 \le t < t' \le t_0$, then setting $r := t' - t > 0$ gives $C_0 + r = C_0$, whence $C_0 + (t_0 - r) = C_0 + t_0$ intersects $\{a - 1, L - 1\}$ with $0 \le t_0 - r < t_0$, contradicting minimality of $t_0$. Symmetrically, $C_a + t \neq C_a + t'$ for $0 \le t < t' \le t_a$.
- Suppose $C_0 + t = C_a + t'$ for some $0 \le t \le t_0$ and $0 \le t' \le t_a$. If $t = t'$, then $C_0 = C_a$, contradiction. If $t > t'$, then $C_a = C_0 + (t - t')$, so $a \in C_0 + (t - t')$ and hence $a - 1 \in C_0 + (t - t' - 1)$ with $0 \le t - t' - 1 < t_0$, contradicting minimality of $t_0$. If $t < t'$, then $C_0 = C_a + (t' - t)$, so $0 \in C_a + (t' - t)$ and hence $L - 1 \in C_a + (t' - t - 1)$ with $0 \le t' - t - 1 < t_a$, contradicting minimality of $t_a$.

In particular, $C_0 + t_0$ and $C_a + t_a$ are disjoint and each intersects $\{a - 1, L - 1\}$, so **each contains exactly one element of $\{a - 1, L - 1\}$**.

**Step 2 ($\mathcal{C}$ is the complete set of directed cycles of $\phi$).** Let $C$ be any directed cycle of $\phi$, and choose the minimal $r \ge 0$ such that $(C - r) \cap \{0, a\} \neq \emptyset$. Then $C - r \in \{C_0, C_a\}$. If $C - r = C_0$, then for every $0 \le i < r$, $(C_0 + i + 1) \cap \{0, a\} = \emptyset$, so $(C_0 + i) \cap \{L - 1, a - 1\} = \emptyset$, whence $r \le t_0$ and $C = C_0 + r \in \mathcal{C}$. Symmetrically, if $C - r = C_a$, then $r \le t_a$ and $C \in \mathcal{C}$.

Let $U := \bigsqcup_{C \in \mathcal{C}} C$ be the union of all cycles of $\phi$. For every $x \in \mathbb{Z}_L$, let $y(x) \in \mathcal{C}$ denote the unique cycle of $\phi$ reached by iterating $\phi$ from $x$, and let $h(x) \ge 0$ be the smallest integer with $\phi^{h(x)}(x) \in U$. Clearly $y(x) = y(\phi(x))$ for all $x \in \mathbb{Z}_L$.

**Step 3 (Shift permutation $\sigma$ on $\mathcal{C}$).** By Step 1, there are two cases:
- **Case I:** $a - 1 \in C_0 + t_0$ (and $L - 1 \notin C_0 + t_0$) and $L - 1 \in C_a + t_a$ (and $a - 1 \notin C_a + t_a$). Define the $M$-cycle permutation $\sigma : \mathcal{C} \to \mathcal{C}$ by $\sigma(C_0 + t) := C_0 + (t + 1)$ ($0 \le t < t_0$), $\sigma(C_0 + t_0) := C_a$, $\sigma(C_a + t) := C_a + (t + 1)$ ($0 \le t < t_a$), and $\sigma(C_a + t_a) := C_0$.
- **Case II:** $L - 1 \in C_0 + t_0$ (and $a - 1 \notin C_0 + t_0$) and $a - 1 \in C_a + t_a$ (and $L - 1 \notin C_a + t_a$). Define $\sigma : \mathcal{C} \to \mathcal{C}$ with two cycles by $\sigma(C_0 + t) := C_0 + (t + 1)$ ($0 \le t < t_0$), $\sigma(C_0 + t_0) := C_0$, $\sigma(C_a + t) := C_a + (t + 1)$ ($0 \le t < t_a$), and $\sigma(C_a + t_a) := C_a$.

We verify that $y((x + 1) \bmod L) = \sigma(y(x))$ for every $x \in U$:
- If $x \in C_0 + t$ ($0 \le t < t_0$), then $(x + 1) \bmod L \in C_0 + (t + 1)$, so $y((x + 1) \bmod L) = C_0 + (t + 1) = \sigma(y(x))$; symmetrically for $x \in C_a + t$ ($0 \le t < t_a$).
- Consider $D := (C_0 + t_0) + 1$. Let $b^* := a$ in Case I and $b^* := 0$ in Case II. Then $b^* \in D$, and for every $z \in D \setminus \{b^*\}$, $(z - 1) \bmod L \in (C_0 + t_0) \setminus \{a - 1, L - 1\}$, so $\phi(z) = (\phi((z - 1) \bmod L) + 1) \bmod L \in D$. Because $C_0 + t_0$ is a single finite cycle of length $|C_0|$, iterating $\phi$ from any $z \in D$ traces the shifted path in $D$ and reaches $b^*$ in at most $|C_0| - 1$ steps. Since $b^* \in \sigma(C_0 + t_0)$, every $z \in D$ satisfies $y(z) = \sigma(C_0 + t_0)$. Thus $y((x + 1) \bmod L) = \sigma(y(x))$ for all $x \in C_0 + t_0$.
- By the exact same argument on $D' := (C_a + t_a) + 1$, $y((x + 1) \bmod L) = \sigma(y(x))$ for all $x \in C_a + t_a$.

**Step 4 (Extension to all of $\mathbb{Z}_L$ by induction on $h(x)$).** We have just proved $y((x + 1) \bmod L) = \sigma(y(x))$ for all $x$ with $h(x) = 0$ ($x \in U$). Now suppose $h(x) \ge 1$, so $x \notin U$. Since $\{a - 1, L - 1\} \subseteq (C_0 + t_0) \cup (C_a + t_a) \subseteq U$, we have $x \notin \{a - 1, L - 1\}$. Hence $x$ and $(x + 1) \bmod L$ lie in the same interval ($[0, a)$ or $[a, L)$), giving $\phi((x + 1) \bmod L) = (\phi(x) + 1) \bmod L$. As $h(\phi(x)) = h(x) - 1$, the induction hypothesis yields
$$y\bigl((x + 1) \bmod L\bigr) = y\bigl(\phi((x + 1) \bmod L)\bigr) = y\bigl((\phi(x) + 1) \bmod L\bigr) = \sigma\bigl(y(\phi(x))\bigr) = \sigma\bigl(y(x)\bigr).$$

**Step 5 (Contradiction).** By induction on $n \ge 0$, $y(n \bmod L) = \sigma^n(y(0)) = \sigma^n(C_0)$ for every integer $n \ge 0$.
- In **Case II**, $\sigma$ preserves $\{C_0, \dots, C_0 + t_0\}$, so $y(a) = \sigma^a(C_0) \in \{C_0, \dots, C_0 + t_0\}$, contradicting $y(a) = C_a$.
- In **Case I**, $\sigma$ is a single cycle of length $M = (t_0 + 1) + (t_a + 1) \ge 2$ on $\mathcal{C}$, so $\sigma^u(C_0) = \sigma^v(C_0) \iff M \mid (u - v)$. Evaluating $y$ at three identities gives:
  1. $\sigma^L(C_0) = y(L \bmod L) = y(0) = C_0 \implies M \mid L$;
  2. since $0 \in [0, a)$, $\sigma^{k_1}(C_0) = y(k_1 \bmod L) = y(\phi(0)) = y(0) = C_0 \implies M \mid k_1$;
  3. since $a \in [a, L)$, $\sigma^{a + k_2}(C_0) = y((a + k_2) \bmod L) = y(\phi(a)) = y(a) = \sigma^a(C_0) \implies M \mid k_2$.

  Hence $M \mid \gcd(k_1, k_2, L)$, contradicting $\gcd(k_1, k_2, L) = 1$ and $M \ge 2$. $\square$

**Corollary 3 (Unique Translate Family and Constant Offset for Coprime $\psi$).** *Let $L \ge 2$, $1 \le a < L$, and $1 \le k_1, k_2 < L$ with $\gcd(k_1, k_2, L) = 1$, and let $\psi := \psi_{L, a, k_1, k_2}$. Then there is a unique directed cycle $C^*$ of $\psi$ intersecting $\{0, a\}$, and every directed cycle $C$ of $\psi$ is of the form $C = C^* + r$ for a minimal $r \ge 0$ such that $(C^* + i) \cap \{a - 1, L - 1\} = \emptyset$ for all $0 \le i < r$. Consequently, for every cycle $C = C^* + r$ of $\psi$:*
$$C \cap [0, a) = (C^* \cap [0, a)) + r \qquad \text{and} \qquad C \cap [a, L) = (C^* \cap [a, L)) + r$$
*(as exact integer additions in $\mathbb{Z}$, without wrapping modulo $L$). In particular, either every cycle of $\psi$ is mixed (intersects both $[0, a)$ and $[a, L)$) and shares the same offset $\Delta(C) := \min(C \cap [a, L)) - \min(C \cap [0, a)) = \Delta(C^*)$, or no cycle of $\psi$ is mixed.*

*Proof.* Since $\psi_{L, a, k_1, k_2} = \phi_{L, a, L - k_1, L - k_2}$ and $\gcd(L - k_1, L - k_2, L) = 1$, Lemma 2 implies that at most one cycle of $\psi$ intersects $\{0, a\}$. On the other hand, shifting any cycle $C$ of $\psi$ leftward ($C \mapsto C - 1$) until the minimal $r \ge 0$ with $(C - r) \cap \{0, a\} \neq \emptyset$ produces a cycle intersecting $\{0, a\}$. Hence there is a unique such cycle $C^*$, and every cycle $C$ satisfies $C = C^* + r$ with $(C^* + i) \cap \{a - 1, L - 1\} = \emptyset$ for all $0 \le i < r$. At each step $i \to i + 1$ ($0 \le i < r$), elements in $[0, a)$ lie in $[0, a - 1)$ and remain in $[0, a)$ under $+1$, while elements in $[a, L)$ lie in $[a, L - 1)$ and remain in $[a, L)$ under $+1$. Induction on $r$ gives the stated exact integer identities, from which the constant-offset property follows immediately. $\square$

---

## 3. Plaquette Bijection, Exact Mismatch-Pair Invariant, and Proof of Theorem 1

Fix a primitive word $w \in \Sigma^L$ ($L \ge 2$), a cut $a \in \{1, \dots, L - 1\}$, and shifts $k_1, k_2 \in \{1, \dots, L - 1\}$ ($k_1 \neq k_2$) such that the mismatch sets
$$A(w) := \{i \in \mathbb{Z}_L : w[i] \neq w[(i + k_1) \bmod L]\}, \qquad B(w) := \{j \in \mathbb{Z}_L : w[j] \neq w[(j + k_2) \bmod L]\}$$
satisfy $A(w) \subseteq [a, L)$ and $B(w) \subseteq [0, a)$. Since $w$ is primitive and $1 \le k_1, k_2 < L$, both $A(w)$ and $B(w)$ are nonempty. Set $p_1 := \min A(w) \in [a, L)$ and $p_2 := \min B(w) \in [0, a)$.

**Lemma 3 (Binary Plaquette Bijection and Sign Flip).** *Let $\tilde{w} : \mathbb{Z}_L \to \{0, 1\}$ be any binary word with $A(\tilde{w}) \subseteq [a, L)$ and $B(\tilde{w}) \subseteq [0, a)$, and set $S := A(\tilde{w}) \sqcup B(\tilde{w})$. Then $\psi := \psi_{L, a, k_1, k_2}$ restricts to a bijection $\psi|_S : S \to S$. Moreover, on every cycle $C$ of $\psi|_S$, there exists $\sigma \in \{0, 1\}$ such that:*
$$\forall u \in C \cap A(\tilde{w}),\; \tilde{w}[u] = \sigma \text{ and } \tilde{w}[(u + k_1) \bmod L] = 1 - \sigma; \qquad \forall v \in C \cap B(\tilde{w}),\; \tilde{w}[v] = 1 - \sigma \text{ and } \tilde{w}[(v + k_2) \bmod L] = \sigma.$$

*Proof.* For every $i \in \mathbb{Z}_L$, consider the plaquette $(i, i + k_1, i + k_2, i + k_1 + k_2) \pmod L$. Modulo $2$, the sum of the four differences $(\tilde{w}[i] + \tilde{w}[i + k_1]) + (\tilde{w}[i + k_2] + \tilde{w}[i + k_1 + k_2]) + (\tilde{w}[i] + \tilde{w}[i + k_2]) + (\tilde{w}[i + k_1] + \tilde{w}[i + k_1 + k_2])$ vanishes, so
$$\mathbf{1}_{A(\tilde{w})}(i) + \mathbf{1}_{A(\tilde{w})}(i + k_2) + \mathbf{1}_{B(\tilde{w})}(i) + \mathbf{1}_{B(\tilde{w})}(i + k_1) \equiv 0 \pmod 2.$$
Because $A(\tilde{w}) \cap B(\tilde{w}) = \emptyset$:
- For every $u \in A(\tilde{w})$, we have $\mathbf{1}_{A(\tilde{w})}(u) = 1$ and $\mathbf{1}_{B(\tilde{w})}(u) = 0$, so **exactly one** of $(u + k_2) \bmod L \in A(\tilde{w})$ or $(u + k_1) \bmod L \in B(\tilde{w})$ holds; define $\Gamma(u) \in S$ to be this unique element. If $\Gamma(u) = (u + k_2) \bmod L \in A(\tilde{w}) \subseteq [a, L)$, then $\psi(\Gamma(u)) = u$ and $\tilde{w}[\Gamma(u)] = \tilde{w}[u]$ (as $u \notin B(\tilde{w})$). If $\Gamma(u) = (u + k_1) \bmod L \in B(\tilde{w}) \subseteq [0, a)$, then $\psi(\Gamma(u)) = u$ and $\tilde{w}[\Gamma(u)] = 1 - \tilde{w}[u]$ (as $u \in A(\tilde{w})$).
- Symmetrically, for every $v \in B(\tilde{w})$, **exactly one** of $(v + k_1) \bmod L \in B(\tilde{w})$ or $(v + k_2) \bmod L \in A(\tilde{w})$ holds; define $\Gamma(v) \in S$ to be this unique element. Then $\psi(\Gamma(v)) = v$, with $\tilde{w}[\Gamma(v)] = \tilde{w}[v]$ when $\Gamma(v) \in B(\tilde{w})$ and $\tilde{w}[\Gamma(v)] = 1 - \tilde{w}[v]$ when $\Gamma(v) \in A(\tilde{w})$.

Thus $\Gamma : S \to S$ satisfies $\psi(\Gamma(x)) = x$ for every $x \in S$. Because $S$ is finite, $\Gamma$ is injective and therefore a bijection on $S$, whence $\psi(S) = S$ and $\psi|_S = \Gamma^{-1}$. Along every cycle $C$ of $\Gamma$ (which is a cycle of $\psi|_S$), $\tilde{w}$ is preserved on $A \to A$ and $B \to B$ transitions and flipped on $A \to B$ and $B \to A$ transitions, yielding a single $\sigma \in \{0, 1\}$ with $\tilde{w}[u] = \sigma$ on $C \cap A(\tilde{w})$ and $\tilde{w}[v] = 1 - \sigma$ on $C \cap B(\tilde{w})$. $\square$

**Lemma 4 (Universal Offset Equality for Primitive Words — Arbitrary $\gcd$).** *Under the standing hypotheses on $(w, a, k_1, k_2)$ above (with $w \in \Sigma^L$ primitive and arbitrary $d := \gcd(k_1, k_2, L) \ge 1$), let $C_1$ and $C_2$ be the directed cycles of $\psi := \psi_{L, a, k_1, k_2}$ containing $p_1 = \min A(w)$ and $p_2 = \min B(w)$, respectively (which exist by Lemma 3 applied to $\mathbf{1}_{w = w[p_1]}$ and $\mathbf{1}_{w = w[p_2]}$). Then both $C_1$ and $C_2$ are mixed and have equal offset:*
$$\Delta(C_1) = \Delta(C_2), \qquad \text{where } \Delta(C) := \min(C \cap [a, L)) - \min(C \cap [0, a)).$$

*Proof.* Set $d_1 := \gcd(k_1, L)$ and $d_2 := \gcd(k_2, L)$, so $d \mid d_1$ and $d \mid d_2$.

**Step 1 ($d_2 \le a$ and $d_1 \le L - a$, hence every cycle of $\psi$ in $A(\tilde{w}) \sqcup B(\tilde{w})$ is mixed).** If $a < d_2$, then $[0, a)$ intersects each coset $r + d_2 \mathbb{Z}_L$ in at most one element. Since $w[j] = w[(j + k_2) \bmod L]$ holds for every $j \in [a, L)$, in every $+k_2$-cycle (coset of $d_2 \mathbb{Z}_L$) at most one step can fail equality; by transitivity around the cycle, $w[j] = w[(j + k_2) \bmod L]$ for all $j \in \mathbb{Z}_L$, contradicting primitivity of $w$. Hence $a \ge d_2 \ge d$. Symmetrically, $L - a \ge d_1 \ge d$.

Now if a cycle $C$ of $\psi$ lay entirely in $[a, L)$, then $\psi(x) = (x - k_2) \bmod L$ on $C$ would force $C$ to be a complete coset $u + d_2 \mathbb{Z}_L \subseteq [a, L)$, whose smallest element $u \bmod d_2 < d_2$ would be $\ge a$, contradicting $a \ge d_2$. Symmetrically, no cycle of $\psi$ lies entirely in $[0, a)$ since $L - a \ge d_1$. Thus **every** cycle of $\psi$ (in particular $C_1$ and $C_2$) is mixed.

**Step 2 (Decomposition into $d$ cosets modulo $d$).** Set $L' := L / d$, $k'_1 := k_1 / d$, $k'_2 := k_2 / d$, so $\gcd(k'_1, k'_2, L') = 1$ and $1 \le k'_1 \neq k'_2 < L'$. Write $a = q d + r_0$ with $0 \le r_0 < d$. Because $d \le a \le L - d = (L' - 1) d$, we have $1 \le q \le L' - 1$, and whenever $r_0 > 0$ we have $q + 1 \le L' - 1$.

Each step of $\psi$ preserves residue classes modulo $d$. Identify each coset $r + d \mathbb{Z}_L$ ($0 \le r < d$) with $\mathbb{Z}_{L'}$ via $x = r + d \cdot t$ ($t \in \mathbb{Z}_{L'}$). Then $r + d \cdot t < a \iff t < a_r$, where $a_r := q + 1$ for $0 \le r < r_0$ and $a_r := q$ for $r_0 \le r < d$. In coordinate $t$, $\psi$ on coset $r$ is precisely the coprime map $\psi_{L', a_r, k'_1, k'_2}$, and for any mixed cycle $C \subseteq r + d \mathbb{Z}_L$ with reduced cycle $\overline{C} \subseteq \mathbb{Z}_{L'}$, the residue $r$ cancels:
$$\Delta(C) = \bigl(r + d \cdot \min(\overline{C} \cap [a_r, L'))\bigr) - \bigl(r + d \cdot \min(\overline{C} \cap [0, a_r))\bigr) = d \cdot \Delta_{L', a_r}(\overline{C}).$$

Let $C_1 \subseteq r_1 + d \mathbb{Z}_L$ and $C_2 \subseteq r_2 + d \mathbb{Z}_L$, with reduced mixed cycles $\overline{C}_1$ of $\psi_{L', a_{r_1}, k'_1, k'_2}$ and $\overline{C}_2$ of $\psi_{L', a_{r_2}, k'_1, k'_2}$.
- If $a_{r_1} = a_{r_2}$, then Corollary 3 applied to the coprime map $\psi_{L', a_{r_1}, k'_1, k'_2}$ immediately gives $\Delta_{L', a_{r_1}}(\overline{C}_1) = \Delta_{L', a_{r_1}}(\overline{C}_2)$, so $\Delta(C_1) = \Delta(C_2)$.
- Otherwise $r_0 > 0$ and $\{a_{r_1}, a_{r_2}\} = \{q, q + 1\}$. Let $r_* \in \{r_1, r_2\}$ be the coset with $a_{r_*} = q$, and let $w_* \in \Sigma^{L'}$ be the restriction $w_*[t] := w[r_* + d \cdot t]$. Since $C_1$ (resp. $C_2$) contains a mismatch of $w$, $w_*$ is **non-constant**. Yet $w_*[t] = w_*[\phi_{L', q, k'_1, k'_2}(t)]$ for every $t \in \mathbb{Z}_{L'}$ (as $A(w) \subseteq [a, L)$ and $B(w) \subseteq [0, a)$), so $w_*$ is constant on each connected component of the functional digraph of $\phi_{L', q, k'_1, k'_2}$. Because $w_*$ is non-constant, $\phi_{L', q, k'_1, k'_2}$ has at least $2$ connected components, hence at least $2$ disjoint directed cycles. By reflection conjugacy ($\rho(t) = (q - 1 - t) \bmod L'$), $\psi_{L', q, k'_1, k'_2}$ also has at least $2$ disjoint directed cycles $\overline{C}', \overline{C}''$.
  Because $\overline{C}' \cap \overline{C}'' = \emptyset$, at least one of them — say $\overline{C}'$ — satisfies $q \notin \overline{C}'$. By Corollary 3 on $\psi_{L', q, k'_1, k'_2}$, $\overline{C}'$ is mixed with $\Delta_{L', q}(\overline{C}') = \Delta_{L', q}(\overline{C}_{r_*})$. Because $\psi_{L', q, k'_1, k'_2}$ and $\psi_{L', q + 1, k'_1, k'_2}$ agree on all of $\mathbb{Z}_{L'} \setminus \{q\}$, $\overline{C}'$ is **also** a directed cycle of $\psi_{L', q + 1, k'_1, k'_2}$; and since $q \notin \overline{C}'$, its intersections with $[0, q + 1)$ and $[q + 1, L')$ coincide with its intersections with $[0, q)$ and $[q, L')$. Hence $\overline{C}'$ is a mixed cycle of $\psi_{L', q + 1, k'_1, k'_2}$ with offset $\Delta_{L', q + 1}(\overline{C}') = \Delta_{L', q}(\overline{C}') = \Delta_{L', q}(\overline{C}_{r_*})$. Applying Corollary 3 to the coprime map $\psi_{L', q + 1, k'_1, k'_2}$ yields $\Delta_{L', q + 1}(\overline{C}_{\text{other}}) = \Delta_{L', q + 1}(\overline{C}') = \Delta_{L', q}(\overline{C}_{r_*})$. Multiplying by $d$ gives $\Delta(C_1) = \Delta(C_2)$. $\square$

**Theorem 2 (Exact Mismatch-Pair Invariant).** *Under the standing hypotheses on $(w, a, k_1, k_2)$ above, the ordered pair of letters at $p_1 = \min A(w)$ equals the ordered pair of letters at $p_2 = \min B(w)$:*
$$\bigl(w[(p_1 + k_1) \bmod L],\; w[p_1]\bigr) = \bigl(w[p_2],\; w[(p_2 + k_2) \bmod L]\bigr).$$

*Proof.* Set $(c_0, c_1) := (w[(p_1 + k_1) \bmod L], w[p_1])$ ($c_0 \neq c_1$) and $(d_0, d_1) := (w[p_2], w[(p_2 + k_2) \bmod L])$ ($d_0 \neq d_1$). Consider the binary projections $\tilde{w}_0 := \mathbf{1}_{w = c_0}$ and $\tilde{w}_1 := \mathbf{1}_{w = c_1}$, both of which satisfy $A(\tilde{w}_r) \subseteq A(w) \subseteq [a, L)$ and $B(\tilde{w}_r) \subseteq B(w) \subseteq [0, a)$ with $p_1 \in A(\tilde{w}_0) \cap A(\tilde{w}_1)$. By Lemma 3, $p_1$ lies on a single cycle $C_1$ of $\psi := \psi_{L, a, k_1, k_2}$ contained in $(A(\tilde{w}_0) \sqcup B(\tilde{w}_0)) \cap (A(\tilde{w}_1) \sqcup B(\tilde{w}_1)) \subseteq A(w) \sqcup B(w)$. Since $p_1 = \min A(w)$ and $C_1 \cap [a, L) \subseteq A(w)$, we have $\min(C_1 \cap [a, L)) = p_1$. By Lemma 4, $C_1$ is mixed; let $q_B := \min(C_1 \cap [0, a))$. Applying Lemma 3 to $\tilde{w}_0$ (where $\tilde{w}_0[p_1] = 0$, so $\sigma = 0$) gives $\tilde{w}_0[q_B] = 1$, i.e., $w[q_B] = c_0$. Applying Lemma 3 to $\tilde{w}_1$ (where $\tilde{w}_1[p_1] = 1$, so $\sigma = 1$) gives $\tilde{w}_1[(q_B + k_2) \bmod L] = 1$, i.e., $w[(q_B + k_2) \bmod L] = c_1$. In particular, $w[q_B] = c_0 \neq c_1 = w[(q_B + k_2) \bmod L]$, so $q_B \in B(w)$ and hence $q_B \ge p_2 = \min B(w)$. Moreover, $\Delta(C_1) = p_1 - q_B$.

Symmetrically, applying Lemma 3 to $\mathbf{1}_{w = d_0}$ and $\mathbf{1}_{w = d_1}$ on the cycle $C_2$ of $\psi$ containing $p_2 = \min B(w)$ shows $\min(C_2 \cap [0, a)) = p_2$, and setting $q_A := \min(C_2 \cap [a, L))$ yields $w[(q_A + k_1) \bmod L] = d_0 \neq d_1 = w[q_A]$, so $q_A \in A(w)$, $q_A \ge p_1$, and $\Delta(C_2) = q_A - p_2$.

By Lemma 4, $\Delta(C_1) = \Delta(C_2)$, i.e., $p_1 - q_B = q_A - p_2$, which rearranges to
$$(p_1 - q_A) + (p_2 - q_B) = 0.$$
Because $p_1 - q_A \le 0$ and $p_2 - q_B \le 0$, both terms must vanish: $q_A = p_1$ and $q_B = p_2$. Therefore
$$(d_0, d_1) = \bigl(w[p_2],\; w[(p_2 + k_2) \bmod L]\bigr) = \bigl(w[q_B],\; w[(q_B + k_2) \bmod L]\bigr) = (c_0, c_1). \quad \square$$

**Theorem 3 (Acyclicity of $G(p, s)$).** *For every primitive word $p \in \Sigma^L$ ($L \ge 2$) and every $s \in \{1, \dots, L - 1\}$, the bipartite directed graph $G(p, s)$ is acyclic.*

*Proof.* Fix an arbitrary total order $<$ on $\Sigma$, and let $<_{\mathrm{lex}}$ denote the induced lexicographic order on $\Sigma^s$ and on $\Sigma^{L - s}$.

Consider any 2-step directed path $A(x) \to B(y) \to A(z)$ in $G(p, s)$. Set $a := L - s \in \{1, \dots, L - 1\}$ and $w := p^{(y)} \in \Sigma^L$, and write $w = v_0 u_1$ with $|v_0| = a$ and $|u_1| = s$. By definition of $A(x) \to B(y)$ and $B(y) \to A(z)$, we have $p^{(x)} = u_0 v_0$ and $p^{(z)} = u_1 v_1$ for words $u_0 \in \Sigma^s$ and $v_1 \in \Sigma^a$. Setting $k_1 := (x + s - y) \bmod L$ and $k_2 := (z + s - y) \bmod L$, the edge conditions $y \not\equiv x + s \pmod L$ and $z \not\equiv y - s \pmod L$ give $1 \le k_1, k_2 < L$, with $w^{(k_1)} = p^{(x + s)} = v_0 u_0$ and $w^{(k_2)} = p^{(z + s)} = v_1 u_1$. Thus $A(w) \subseteq [a, L)$ and $B(w) \subseteq [0, a)$ are nonempty (by primitivity of $w$), which also forces $k_1 \neq k_2$ (as $A(w) \cap B(w) = \emptyset$). The first differing pair of letters between $(u_0, u_1)$ is $(w[(p_1 + k_1) \bmod L], w[p_1])$, and the first differing pair of letters between $(v_0, v_1)$ is $(w[p_2], w[(p_2 + k_2) \bmod L])$. By Theorem 2, these two ordered pairs are identical; hence
$$u_0 <_{\mathrm{lex}} u_1 \iff v_0 <_{\mathrm{lex}} v_1.$$
Symmetrically, any 2-step path $B(y) \to A(z) \to B(y')$ in $G(p, s)$ is a 2-step path $A(y) \to B(z) \to A(y')$ in $G(p, L - s)$, so writing $p^{(y)} = v_0 u_1$, $p^{(z)} = u_1 v_1$, $p^{(y')} = v_1 u_2$ gives
$$v_0 <_{\mathrm{lex}} v_1 \iff u_1 <_{\mathrm{lex}} u_2.$$

Now suppose for contradiction that $G(p, s)$ contains a directed cycle $A(a_0) \to B(b_0) \to A(a_1) \to \cdots \to B(b_{m-1}) \to A(a_0)$ ($m \ge 1$). Write $p^{(a_t)} = u_t v_t$ and $p^{(b_t)} = v_t u_{t+1}$ ($t \in \mathbb{Z}_m$). Since $A(a_0) \to B(b_0)$ implies $b_0 \not\equiv a_0 + s \pmod L$, primitivity of $p$ forces $u_0 \neq u_1$ (this already rules out $m = 1$). Reversing the total order $<$ on $\Sigma$ if necessary, assume $u_0 <_{\mathrm{lex}} u_1$. Chaining the equivalences above around the cycle yields
$$u_0 <_{\mathrm{lex}} u_1 \implies v_0 <_{\mathrm{lex}} v_1 \implies u_1 <_{\mathrm{lex}} u_2 \implies \cdots \implies u_{m - 1} <_{\mathrm{lex}} u_0,$$
contradicting irreflexivity of $<_{\mathrm{lex}}$. Hence $G(p, s)$ is acyclic. $\square$

*Proof of Theorem 1 and Corollary 2.* Let $w \in \Sigma^\mathbb{Z}$ have at least two different $X$-factorizations $F_1, F_2$, and let $F$ be any $X$-factorization of $w$. Then $F$ is different from at least one of $F_1, F_2$ — say $F \neq F_1$. By Proposition 1 and Theorem 3, both $F$ and $F_1$ must be of the form $\alpha^\mathbb{Z}$ for some $\alpha \in X$. Hence every $X$-factorization of $w$ has the form $\alpha^\mathbb{Z}$ ($\alpha \in X$), proving Theorem 1. If $\mathrm{card}(X) \ge 2$, a factorization $\alpha^\mathbb{Z}$ contains only the single element $\alpha \in X$ and cannot contain all elements of $X$, yielding Corollary 2. $\square$

---

## Scope and Non-Claims

- **Exact scope:** Theorem 1 completely resolves **Open Problem 2** of Ján Maňuch (*DMTCS* **4**(2):273–290, 2001, Section 6, p. 289) in the affirmative over any finite alphabet $\Sigma$, and yields a negative answer to **Open Problem 1** in the special case where all primitive roots of $X$ are conjugates (Corollary 2).
- **Open Problem 1 in full generality:** General Open Problem 1 (when primitive roots of elements of $X$ are **not** all conjugates, allowing variable factor lengths and non-constant shifts) is **not** claimed and remains open.
- **Background results cited:** Proposition 1 invokes four standard results stated in Maňuch (2001, pp. 276–277): Lemma 1 (Fine–Wilf), Lemma 2 (distinct cyclic shifts of a primitive word), Lemma 5 (dependency graph $G_X$ bound on $\mathrm{rc}(X)$), and Theorem 1 (`[KMP2]`, Karhumäki–Maňuch–Plandowski, *TCS* 2003, periodicity of $X$-ambiguous words when $\mathrm{rc}(X) = \mathrm{card}(X)$). All remaining lemmas and theorems (Proposition 1, Lemma 2, Corollary 3, Lemma 3, Lemma 4, Theorem 2, Theorem 3, and Theorem 1) are proved self-containedly above.
- **Verification status:** This proof is an internally audited written mathematical proof supported by exact pure-integer computational checks in [verify.py](verify.py); it has not been subjected to external peer review and has not been formalized in Lean 4.

---

## Computational Verification

The standalone pure-integer verification script [verify.py](verify.py) (importing only `ast` and `sys`, enforcing pure `+`/`-`/`*` and unary `-` arithmetic with zero floats, division, modulo, exponentiation, shifts, or bitwise operators via an internal AST self-audit) independently verifies every theorem and boundary mechanism:

1. **Lemma 2 & Corollary 3 (Exhaustive coprime $\phi_{L, a, k_1, k_2}$ and $\psi_{L, a, k_1, k_2}$):** Exhaustively checks all coprime tuples $(L, a, k_1, k_2)$ with $3 \le L \le 24$, confirming zero disjoint $(0, a)$-cycles, unique leftmost cycle $C^*$, exact non-wrapping integer translates $C^* + r$, and constant mixed-cycle offset $\Delta(C^*)$.
2. **Lemma 2 proof mechanism on $\gcd(k_1, k_2, L) \ge 2$:** Exhaustively checks all non-coprime tuples ($4 \le L \le 20$) where $0$ and $a$ lie on disjoint cycles of $\phi$, confirming that Case II never occurs, Case I always satisfies $y((x + 1) \bmod L) = \sigma(y(x))$ for every $x \in \mathbb{Z}_L$, and $M = (t_0 + 1) + (t_a + 1) \ge 2$ always divides $\gcd(k_1, k_2, L)$.
3. **Lemma 3 & Lemma 4 (Plaquette bijection, sign flip, and $\gcd \ge 2$ adjacent-cut offset invariance):** Verifies $\psi \circ \Gamma = \mathrm{id}_S$ and cycle sign-flip on all primitive binary words ($L \le 12$), and verifies the $q$-avoiding cycle construction and exact offset equality $\Delta_{L', q} = \Delta_{L', q + 1}$ across all coprime $(L', q, k'_1, k'_2)$ ($3 \le L' \le 16$) admitting a non-constant mixed word.
4. **Theorem 2 & Theorem 3 (Exact Mismatch-Pair Invariant and Acyclicity of $G(p, s)$):** Exhaustively verifies $(c_0, c_1) = (d_0, d_1)$ on every 2-step path $A(x) \to B(y) \to A(z)$ and topological acyclicity of $G(p, s)$ across all primitive binary necklaces ($L \le 13$), all primitive ternary necklaces ($L \le 8$), and all universal primitive equality-graph words (arbitrary alphabet and arbitrary $\gcd \ge 1$, $L \le 16$).
5. **Maňuch Example 4 & Non-Periodic Splicing (Proposition 1):** Verifies $X = \{baa, aba, aab\}$ ($\mathrm{rc}(X) = 2 < 3$, $L = 3$, $s = 1$) exhibits $\delta_0 = 0, a_1 \neq a_0$, acyclicity of $G(baa, 1)$, and non-periodicity of the spliced bi-infinite word $(baa)^{-\mathbb{N}} (aba\, baa)^\mathbb{N}$.

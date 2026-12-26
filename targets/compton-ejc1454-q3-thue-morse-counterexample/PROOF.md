# Complete Proof: Disproof of Compton (1999), Question 3

We disprove the conjecture in Section 4, Question 3 (p. 8) of Kevin J. Compton, *A van der Waerden Variant*, *Electron. J. Combin.* **6** (1999), `#R22` (`doi:10.37236/1454`).

## 1. Definitions

Throughout, $\mathbb{N} = \{0, 1, 2, \dots\}$. Let $S \subseteq \mathbb{N}$ be a nonempty finite set and $k \ge 1$ an integer.

- A $k$-coloring $\alpha : \mathbb{N} \to \{0, \dots, k-1\}$ *avoids* $S$ (in Compton's variant sense) if there are **no** integers $a \ge 1$ and $b \ge 0$ such that $a(S + b) = \{a(s + b) : s \in S\}$ is monochromatic under $\alpha$.
- The property $\mathrm{VW}(S, k)$ *fails* if the set $\mathcal{A}(S, k)$ of avoiding $k$-colorings $\alpha : \mathbb{N} \to \{0, \dots, k-1\}$ is nonempty.
- Colorings are ordered lexicographically: $\alpha <_{\mathrm{lex}} \beta$ if $\alpha(n_0) < \beta(n_0)$ at the least $n_0 \in \mathbb{N}$ with $\alpha(n_0) \neq \beta(n_0)$.
- Following Section 3 (p. 6) of the paper, a *Thue-Morse sequence* on $\Sigma = \{0, \dots, k-1\}$ is specified by a substitution $T : \Sigma \to \Sigma^*$ (extended as a monoid morphism to $\Sigma^*$ and $\Sigma^{\mathbb{N}}$) such that each $i \in \Sigma$ is the initial symbol of $T(i)$. Its limit word $\sigma = \lim_{n \to \infty} T^n(0)$ satisfies $T(\sigma) = \sigma$ and is the lexicographically least fixed point of $T$ starting with $0$. In particular, for $\sigma$ to be an infinite coloring of $\mathbb{N}$ (an element of $\Sigma^{\mathbb{N}}$), we must have $T(0) \neq 0$, so $L := |T(0)| \ge 2$.

Note that a substitution with $T(0) = 0$ produces only the length-$1$ word $0$ as $\lim_{n \to \infty} T^n(0)$, not a coloring of $\mathbb{N}$. Moreover, our contradiction below uses only that $\sigma \in \Sigma^{\mathbb{N}}$ satisfies $T(\sigma) = \sigma$ with $T(0)$ nonempty and $L = |T(0)| \ge 2$ (it does not even require that $T(1)$ begin with $1$, and $T(0)$ beginning with $0$ follows automatically from $\sigma(0) = 0$ and $T(\sigma) = \sigma$).

## 2. Base Avoiding Word

Let $t : \mathbb{N} \to \{0, 1\}$ be Compton's limit word for $T_0(0) = 001$ and $T_0(1) = 101$.

**Lemma 1.** The infinite word $t = t(0)t(1)t(2)\cdots$ satisfies:
1. $t(0) = 0$, $t(3m + 1) = 0$, $t(3m + 2) = 1$, and $t(3m) = t(m)$ for every $m \ge 0$.
2. For every set $S \subseteq \mathbb{N}$ containing three elements representing all three residue classes modulo $3$, the coloring $t$ avoids $S$ (i.e., $t \in \mathcal{A}(S, 2)$).

*Proof.*
(1) Since $T_0(0) = 001$ and $T_0(1) = 101$ both have length $3$, for every $m \ge 0$ the block $t(3m)t(3m+1)t(3m+2)$ equals $T_0(t(m))$. Hence $t(3m) = t(m)$, $t(3m+1) = 0$, and $t(3m+2) = 1$, while $t(0) = 0$ because $T_0(0)$ starts with $0$.

(2) Let $a \ge 1$ and $b \ge 0$. Write $a = 3^e c$ with $e \ge 0$ and $c \ge 1$ not divisible by $3$. Repeated application of $t(3m) = t(m)$ gives $t(a(s + b)) = t(c(s + b))$ for all $s \in S$. Choose $s_0, s_1, s_2 \in S$ representing the three distinct residues modulo $3$. Then $s_0 + b, s_1 + b, s_2 + b$ represent all three residues modulo $3$. Since $\gcd(c, 3) = 1$, multiplication by $c$ permutes $\mathbb{Z}/3\mathbb{Z}$, so $c(s_0 + b), c(s_1 + b), c(s_2 + b)$ also represent all three residues modulo $3$. In particular, one of them is congruent to $1 \pmod 3$ (colored $0$ by part (1)) and another is congruent to $2 \pmod 3$ (colored $1$ by part (1)). Hence $a(S + b)$ is not monochromatic under $t$. $\square$

*(Remark: Part (2) also follows directly from Theorem 3.1 of the paper with $p = 3$, $k = 2$, $r = 3$; we include the 4-line proof to keep this document completely self-contained.)*

## 3. Existence and Forced Prefix Lemma

**Lemma 2.** Let $S \subseteq \mathbb{N}$ be nonempty and finite, and let $k \ge 1$. If $\mathcal{A}(S, k)$ is nonempty, then $\mathcal{A}(S, k)$ contains a unique lexicographically least element $\sigma$. Moreover, if $\tau \in \mathcal{A}(S, k)$ satisfies $\tau(0) = \dots = \tau(r - 1) = 0$ for some $r \ge 0$, then $\sigma(0) = \dots = \sigma(r - 1) = 0$.

*Proof.* Define $\sigma(n)$ inductively for $n = 0, 1, 2, \dots$: assuming $\sigma(0), \dots, \sigma(n-1)$ have been chosen so that the set
$$\mathcal{A}_n := \{\alpha \in \mathcal{A}(S, k) : \alpha(j) = \sigma(j) \text{ for all } 0 \le j < n\}$$
is nonempty (with $\mathcal{A}_0 = \mathcal{A}(S, k) \neq \emptyset$), set
$$\sigma(n) := \min\{\alpha(n) : \alpha \in \mathcal{A}_n\}.$$
Since $\{0, \dots, k-1\}$ is finite, the minimum is attained, so $\mathcal{A}_{n+1}$ is nonempty and the induction continues for all $n \in \mathbb{N}$.

To verify $\sigma \in \mathcal{A}(S, k)$, take any $a \ge 1$ and $b \ge 0$, and let $M := \max(a(S + b))$. Since $\mathcal{A}_{M+1}$ is nonempty, pick $\alpha \in \mathcal{A}_{M+1}$. Then $\sigma$ agrees with $\alpha$ on all of $a(S + b) \subseteq \{0, \dots, M\}$. Because $\alpha$ avoids $S$, the set $a(S + b)$ is not monochromatic under $\alpha$, and therefore not monochromatic under $\sigma$.

For any $\beta \in \mathcal{A}(S, k)$ with $\beta \neq \sigma$, let $n_0$ be the least index where $\beta(n_0) \neq \sigma(n_0)$. Then $\beta \in \mathcal{A}_{n_0}$, so $\sigma(n_0) \le \beta(n_0)$ and thus $\sigma(n_0) < \beta(n_0)$, giving $\sigma <_{\mathrm{lex}} \beta$. Thus $\sigma$ is the unique lexicographically least element of $\mathcal{A}(S, k)$. Finally, if $\tau \in \mathcal{A}(S, k)$ has $\tau(j) = 0$ for $0 \le j < r$, then $\sigma(j) = 0$ follows inductively for $j = 0, \dots, r - 1$ since $\tau \in \mathcal{A}_j$ and $0$ is the smallest color. $\square$

## 4. Primary Counterexample: $S = \{0, 2, 4\}$ and $k = 2$

Note that $S = \{0, 2, 4\}$ contains $0$ and is explicitly listed as a failing instance in Figure 2 (p. 5) of Compton's paper.

**Lemma 3.** Define $\tau : \mathbb{N} \to \{0, 1\}$ by
$$\tau(n) := \begin{cases} t(n/2) & \text{if } n \text{ is even,} \\ t(n) & \text{if } n \text{ is odd.} \end{cases}$$
Then $\tau \in \mathcal{A}(\{0, 2, 4\}, 2)$ and $(\tau(0), \tau(1), \tau(2), \tau(3), \tau(4), \tau(5)) = (0, 0, 0, 0, 1, 1)$.

*Proof.* First compute the initial values using Lemma 1(1):
- $\tau(0) = t(0) = 0$,
- $\tau(1) = t(1) = 0$,
- $\tau(2) = t(1) = 0$,
- $\tau(3) = t(3) = t(1) = 0$,
- $\tau(4) = t(2) = 1$,
- $\tau(5) = t(5) = t(3 \cdot 1 + 2) = 1$.

Now take arbitrary integers $a \ge 1$ and $b \ge 0$, and consider the triple $U = a(\{0, 2, 4\} + b) = \{ab, a(b+2), a(b+4)\}$. We consider three exhaustive cases:
1. **$a$ is even:** Write $a = 2a'$ with $a' \ge 1$. All three elements of $U$ are even, so their colors under $\tau$ are $t(a'(0 + b)), t(a'(2 + b)), t(a'(4 + b))$. Since $\{0, 2, 4\} \equiv \{0, 2, 1\} \pmod 3$ covers all three residues modulo $3$, Lemma 1(2) implies $U$ is not monochromatic under $\tau$.
2. **$a$ is odd and $b$ is even:** Write $b = 2b'$ with $b' \ge 0$. All three elements of $U = \{2ab', 2a(b'+1), 2a(b'+2)\}$ are even, so their colors under $\tau$ are $t(a(0 + b')), t(a(1 + b')), t(a(2 + b'))$. Since $\{0, 1, 2\}$ covers all three residues modulo $3$, Lemma 1(2) implies $U$ is not monochromatic under $\tau$.
3. **$a$ is odd and $b$ is odd:** All three integers $b, b+2, b+4$ are odd, so all three elements of $U$ are odd. Their colors under $\tau$ are $t(a(0 + b)), t(a(2 + b)), t(a(4 + b))$. Since $\{0, 2, 4\}$ covers all three residues modulo $3$, Lemma 1(2) implies $U$ is not monochromatic under $\tau$.

In every case $U$ is not monochromatic, so $\tau \in \mathcal{A}(\{0, 2, 4\}, 2)$. $\square$

**Theorem 1.** For $S = \{0, 2, 4\}$ and $k = 2$, the property $\mathrm{VW}(S, 2)$ fails, and the lexicographically least avoiding $2$-coloring $\sigma \in \mathcal{A}(S, 2)$ is **not** a Thue-Morse sequence for any substitution $T : \{0, 1\} \to \{0, 1\}^*$.

*Proof.* By Lemma 3, $\tau \in \mathcal{A}(S, 2)$, so $\mathrm{VW}(S, 2)$ fails. By Lemma 2, the lexicographically least coloring $\sigma \in \mathcal{A}(S, 2)$ exists and satisfies $\sigma(0) = \sigma(1) = \sigma(2) = \sigma(3) = 0$. Furthermore:
- $\sigma(4) \neq 0$, because $1(S + 0) = \{0, 2, 4\}$ cannot be monochromatic $0$; hence $\sigma(4) = 1$.
- $\sigma(5) \neq 0$, because $1(S + 1) = \{1, 3, 5\}$ cannot be monochromatic $0$; hence $\sigma(5) = 1$.

Thus $\sigma$ begins with the prefix $000011$.

Suppose for contradiction that $\sigma$ is an infinite Thue-Morse sequence generated by some substitution $T : \{0, 1\} \to \{0, 1\}^*$ with $T(\sigma) = \sigma$ and $\sigma = \lim_{n \to \infty} T^n(0)$. Since $T(0)$ begins with $0$ and $\sigma$ is infinite, we must have $L := |T(0)| \ge 2$. Because $\sigma(0)\sigma(1)\sigma(2)\sigma(3) = 0000$ and $T(\sigma) = \sigma$, the prefix of $\sigma$ of length $4L$ equals $T(0)T(0)T(0)T(0)$. In particular,
$$\sigma(rL + j) = \sigma(j) \qquad \text{for all } r \in \{0, 1, 2, 3\} \text{ and all } 0 \le j < L.$$
We exhaust all integers $L \ge 2$:
- **$L = 2$:** Taking $(r, j) = (2, 0)$ gives $\sigma(4) = \sigma(0) = 0$, contradicting $\sigma(4) = 1$.
- **$L = 3$:** Taking $(r, j) = (1, 1)$ gives $\sigma(4) = \sigma(1) = 0$, contradicting $\sigma(4) = 1$.
- **$L = 4$:** Taking $(r, j) = (1, 0)$ gives $\sigma(4) = \sigma(0) = 0$, contradicting $\sigma(4) = 1$.
- **$L = 5$:** Taking $(r, j) = (1, 0)$ gives $\sigma(5) = \sigma(0) = 0$, contradicting $\sigma(5) = 1$.
- **$L \ge 6$ even:** Write $L = 2a$ with integer $a \ge 3$, and set $b = 0$. Then $a(S + b) = \{0, 2a, 4a\} = \{0, L, 2L\}$. Since $0 < L$, we have $\sigma(0) = 0$, $\sigma(L) = \sigma(1 \cdot L + 0) = \sigma(0) = 0$, and $\sigma(2L) = \sigma(2 \cdot L + 0) = \sigma(0) = 0$. Thus $a(S + b)$ is monochromatic $0$, contradicting $\sigma \in \mathcal{A}(S, 2)$.
- **$L \ge 7$ odd:** Write $L = 2a - 1$ with integer $a \ge 4$, and set $b = 0$. Then $a(S + b) = \{0, 2a, 4a\} = \{0, L + 1, 2L + 2\}$. Since $1, 2 < L$, we have $\sigma(0) = 0$, $\sigma(L + 1) = \sigma(1 \cdot L + 1) = \sigma(1) = 0$, and $\sigma(2L + 2) = \sigma(2 \cdot L + 2) = \sigma(2) = 0$. Thus $a(S + b)$ is monochromatic $0$, contradicting $\sigma \in \mathcal{A}(S, 2)$.

In every case we reach a contradiction. Therefore $\sigma$ is not a Thue-Morse sequence. $\square$

*Remark (finite-prefix version).* For every integer $M \ge 5$, the restriction $\tau|_{\{0, \dots, M\}}$ avoids all $a(S + b) \subseteq \{0, \dots, M\}$, so the lexicographically least avoiding $2$-coloring $\sigma_M$ of $\{0, \dots, M\}$ also begins with $000011$. Hence for any substitution $T : \{0, 1\} \to \{0, 1\}^*$ generating an infinite avoiding Thue-Morse sequence $\omega$ with $L = |T(0)| \ge 2$, the finite coloring $\sigma_M$ cannot be a prefix of $\omega$ once $M \ge 5$ (for $L \le 5$), $M \ge 2L$ (for $L \ge 6$ even), or $M \ge 2L + 2$ (for $L \ge 7$ odd): otherwise $\omega$ would also begin with $000011$ and trigger the same contradiction inside $\{0, \dots, M\}$.

## 5. Secondary Counterexample with $\gcd(S) = 1$: $S = \{1, 2, 3\}$ and $k = 2$

To rule out the possibility that $\gcd(S) = 2$ (or the use of $b = 0$ in the contradiction) is responsible for Theorem 1, we also record a primitive counterexample. Note that $S = \{1, 2, 3\}$ satisfies $\gcd(S) = 1$ and is explicitly listed as a failing instance in Figure 2 (p. 5) of Compton's paper.

**Proposition 2.** For $S = \{1, 2, 3\}$ and $k = 2$, the property $\mathrm{VW}(S, 2)$ fails, and the lexicographically least avoiding $2$-coloring $\sigma' \in \mathcal{A}(S, 2)$ is **not** a Thue-Morse sequence for any substitution $T : \{0, 1\} \to \{0, 1\}^*$.

*Proof.* Define $\tau' : \mathbb{N} \to \{0, 1\}$ by $(\tau'(0), \tau'(1), \tau'(2), \tau'(3)) := (0, 0, 0, 1)$ and $\tau'(n) := t(n)$ for all $n \ge 4$. Note that $\tau'$ differs from $t$ only at $n = 2$ (where $t(2) = 1$ and $\tau'(2) = 0$) and $n = 3$ (where $t(3) = t(1) = 0$ and $\tau'(3) = 1$). Also note from Lemma 1(1) that
$$\tau'(4) = t(4) = 0, \quad \tau'(5) = t(5) = 1, \quad \tau'(6) = t(6) = t(2) = 1, \quad \tau'(9) = t(9) = t(3) = t(1) = 0.$$

Take any $a \ge 1$ and $b \ge 0$, and let $U = a(\{1, 2, 3\} + b) = \{a(b+1), a(b+2), a(b+3)\}$.
- If $U \cap \{2, 3\} = \emptyset$, then $\tau'$ agrees with $t$ on $U$. Since $U = a(\{0, 1, 2\} + (b + 1))$ and $\{0, 1, 2\}$ covers all three residues modulo $3$, Lemma 1(2) implies $U$ is not monochromatic under $\tau'$.
- If $2 \in U$, then $a \mid 2$, so $a \in \{1, 2\}$:
  - $a = 1$: since $b + 3 \ge 3$, either $b + 2 = 2$ ($b = 0$, $U = \{1, 2, 3\}$ with colors $(0, 0, 1)$) or $b + 1 = 2$ ($b = 1$, $U = \{2, 3, 4\}$ with colors $(0, 1, 0)$).
  - $a = 2$: since $b + 2 \ge 2$, we must have $b + 1 = 1$ ($b = 0$, $U = \{2, 4, 6\}$ with colors $(0, 0, 1)$).
- If $3 \in U$, then $a \mid 3$, so $a \in \{1, 3\}$:
  - $a = 1$: $b \in \{0, 1\}$ are checked above, and $b + 1 = 3$ gives $b = 2$, $U = \{3, 4, 5\}$ with colors $(1, 0, 1)$.
  - $a = 3$: since $b + 2 \ge 2$, we must have $b + 1 = 1$ ($b = 0$, $U = \{3, 6, 9\}$ with colors $(1, 1, 0)$).

Thus $\tau' \in \mathcal{A}(\{1, 2, 3\}, 2)$, so $\mathrm{VW}(\{1, 2, 3\}, 2)$ fails. By Lemma 2, the lexicographically least coloring $\sigma' \in \mathcal{A}(\{1, 2, 3\}, 2)$ exists and satisfies $\sigma'(0) = \sigma'(1) = \sigma'(2) = 0$. Since $1(S + 0) = \{1, 2, 3\}$ cannot be monochromatic $0$, we also have $\sigma'(3) = 1$.

Suppose for contradiction that $\sigma'$ is an infinite Thue-Morse sequence with $T(\sigma') = \sigma'$ and $L := |T(0)| \ge 2$. Since $\sigma'(0)\sigma'(1)\sigma'(2) = 000$, the prefix of $\sigma'$ of length $3L$ equals $T(0)T(0)T(0)$, so $\sigma'(L + j) = \sigma'(j)$ for all $0 \le j < L$:
- **$L = 2$:** Taking $j = 1$ gives $\sigma'(3) = \sigma'(1) = 0$, contradicting $\sigma'(3) = 1$.
- **$L = 3$:** Taking $j = 0$ gives $\sigma'(3) = \sigma'(0) = 0$, contradicting $\sigma'(3) = 1$.
- **$L \ge 4$:** Since $0, 1, 2 < L$, we obtain $\sigma'(L) = \sigma'(0) = 0$, $\sigma'(L+1) = \sigma'(1) = 0$, and $\sigma'(L+2) = \sigma'(2) = 0$. Taking $a = 1$ and $b = L - 1 \ge 3$ gives $a(S + b) = \{L, L+1, L+2\}$, which is monochromatic $0$, contradicting $\sigma' \in \mathcal{A}(S, 2)$.

This contradiction completes the proof. $\square$

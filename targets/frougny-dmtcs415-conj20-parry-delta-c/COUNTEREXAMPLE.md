# Counterexample to Conjecture 20 of Frougny–Masáková–Pelantová (*DMTCS* 9:2, 2007)

We disprove **Conjecture 20** (p. 140; also p. 127) of Frougny, Masáková, and Pelantová, *"Infinite special branches in words associated with beta-expansions"*, *DMTCS* vol. 9:2 (2007), pp. 125–144 (see [TARGET.md](TARGET.md)). All algebraic, word-closure, and $\mathbb{Z}_\beta$-gap assertions below are independently verified with exact integer arithmetic in [verify.py](verify.py).

## Theorem

Let $\beta$ be the unique real root of
$$P(x) = x^3 - 4x^2 + 3x - 1.$$
Then:
1. $\beta \in (3, 4)$ is a cubic Pisot unit (hence an algebraic integer and a Parry number).
2. The Rényi $\beta$-expansion of $1$ is the non-simple Parry expansion
   $$d_\beta(1) = 3\,0\,1^\omega,$$
   with minimal preperiod $m = 2$ and minimal period $p = 1$.
3. The infinite word $u_\beta$ coding consecutive distances in $\mathbb{Z}_\beta \cap [0, \infty)$ is the fixed point of the primitive substitution
   $$\varphi(0) = 0001, \qquad \varphi(1) = 2, \qquad \varphi(2) = 02$$
   over the alphabet $A = \{0, 1, 2\}$ (all three letters occur in $u_\beta$, so $\#A = 3$, and the three distances $D_0, D_1, D_2$ are pairwise distinct).
4. The exact factor counts of $u_\beta$ at lengths $2$ and $3$ are $C(2) = 6$ and $C(3) = 10$, so
   $$\Delta C(2) = C(3) - C(2) = 10 - 6 = 4 > 3 = \#A,$$
   contradicting the conjectured upper bound $\Delta C(n) \le \#A$.

---

## Proof

### Step 1: $\beta$ is a unique real root in $(3, 4)$ and a cubic Pisot unit

Consider $P(x) = x^3 - 4x^2 + 3x - 1$ and its derivative $P'(x) = 3x^2 - 8x + 3$. Direct expansion gives the polynomial identity
$$12 P(x) - 4x P'(x) = -16x^2 + 24x - 12 = -(4x - 3)^2 - 3 \le -3 < 0$$
for all $x \in \mathbb{R}$. Hence at every real critical point of $P$ (where $P'(x) = 0$), we have $P(x) < 0$. Since $P(x) \to -\infty$ as $x \to -\infty$, $P(x) \to +\infty$ as $x \to +\infty$, and $P$ has strictly negative values at both critical points (its local maximum and local minimum), $P$ has a **unique real root** $\beta$ and a pair of non-real complex conjugate roots $z, \bar{z}$.

Evaluating at $3$ and $4$ gives $P(3) = 27 - 36 + 9 - 1 = -1 < 0$ and $P(4) = 64 - 64 + 12 - 1 = 11 > 0$, so $\beta \in (3, 4)$.

By Vieta's formulas, $\beta |z|^2 = \beta z \bar{z} = 1$, hence $|z|^2 = \beta^{-1} < 3^{-1} < 1$, so $|z| = |\bar{z}| < 1$. Moreover, $P$ is monic with integer coefficients and $P(1) = -1 \ne 0$, $P(-1) = -9 \ne 0$, so $P$ has no rational roots and is irreducible over $\mathbb{Q}$. Therefore $\beta$ is a cubic Pisot unit.

---

### Step 2: The Rényi expansion $d_\beta(1) = 3\,0\,1^\omega$

Recall the greedy map $T_\beta(x) = \beta x - \lfloor \beta x \rfloor$ on $[0, 1)$ and $d_\beta(1) = t_1 t_2 t_3 \cdots$, where $t_i = \lfloor \beta r_{i-1} \rfloor$ with $r_0 = 1$ and $r_i = T_\beta^i(1) = \beta r_{i-1} - t_i$.

- **$i = 1$:** Since $\beta \in (3, 4)$, we have $\beta r_0 = \beta \in (3, 4)$, so $t_1 = 3$ and $r_1 = \beta - 3$.
- **$i = 2$:** We have $\beta r_1 = \beta^2 - 3\beta$. Since $P(\beta) = 0$,
  $$(\beta - 1)(\beta^2 - 3\beta) = \beta^3 - 4\beta^2 + 3\beta = 1,$$
  so $\beta r_1 = (\beta - 1)^{-1}$. Because $\beta > 3$, we have $\beta - 1 > 2$, hence $0 < \beta r_1 < \frac{1}{2} < 1$. Thus $t_2 = 0$ and $r_2 = \beta^2 - 3\beta = (\beta - 1)^{-1}$.
- **$i = 3$:** Using $P(\beta) = 0$ again,
  $$\beta r_2 = \beta^3 - 3\beta^2 = (\beta^2 - 3\beta) + 1 = 1 + r_2.$$
  Since $0 < r_2 < \frac{1}{2}$, we have $1 < \beta r_2 < \frac{3}{2} < 2$. Thus $t_3 = 1$ and $r_3 = \beta r_2 - 1 = r_2$.
- **$i \ge 3$:** By induction, $r_i = r_2$ and $t_i = 1$ for every $i \ge 3$.

Therefore $d_\beta(1) = 3\,0\,1^\omega$ is an infinite eventually periodic (non-simple) Parry expansion with minimal preperiod $m = 2$, minimal period $p = 1$, $t_2 = 0 \ne 1 = t_3$, and non-zero period digit $t_3 = 1$. (Directly, Parry's lexicographic condition holds: $01^\omega <_{\mathrm{lex}} 301^\omega$ and $1^\omega <_{\mathrm{lex}} 301^\omega$. Note also that $P$ coincides with polynomial (24) on p. 140: $(x - 1)(x^2 - 3x) - 1 = x^3 - 4x^2 + 3x - 1$.)

---

### Step 3: Distances, canonical substitution $\varphi$, and primitivity

By the definition of the distances on p. 129, $D_k = \sum_{i=1}^\infty t_{k+i} \beta^{-i} = r_k$, so:
$$D_0 = 1, \qquad D_1 = \beta - 3, \qquad D_2 = \beta^2 - 3\beta = (\beta - 1)^{-1},$$
and $D_k = D_2$ for all $k \ge 2$. Since $\beta > 3$, we have
$$0 < D_1 = \beta^{-1} D_2 < D_2 = (\beta - 1)^{-1} < \tfrac{1}{2} < 1 = D_0,$$
so $D_0, D_1, D_2$ are pairwise distinct. They satisfy the exact inflation identities in $\mathbb{Z}[\beta]$:
$$\beta D_0 = 3 D_0 + D_1, \qquad \beta D_1 = D_2, \qquad \beta D_2 = D_0 + D_2.$$

Applying eq. (5) (p. 130) with $m = 2$, $p = 1$, $t_1 = 3$, $t_2 = 0$, $t_3 = 1$, the canonical substitution on $A = \{0, 1, 2\}$ is
$$\varphi(0) = 0001, \qquad \varphi(1) = 2, \qquad \varphi(2) = 02,$$
with fixed point $u_\beta = \lim_{n \to \infty} \varphi^n(0)$.

For complete self-containment, we verify directly that the consecutive distances in $\mathbb{Z}_\beta \cap [0, \infty)$ are coded by $\lim_{n \to \infty} \varphi^n(0)$:

- By Parry's criterion (with infinite $d_\beta(1) = 3\,0\,1^\omega$), for any $n \ge 0$, the elements of $\mathbb{Z}_\beta \cap [0, \beta^n)$ are precisely the numbers $\sum_{j=0}^{n-1} x_j \beta^j$ whose digit word $w = x_{n-1}\cdots x_0 \in \{0, 1, 2, 3\}^n$ is *admissible*, meaning every suffix of $w$ followed by $0^\omega$ is strictly lexicographically smaller than $3\,0\,1^\omega$ (for $n = 0$, $w = \varepsilon$ represents $0$).
- Partition admissible words $w$ into three mutually exclusive types $\ell(w) \in \{0, 1, 2\}$:
  - $\ell(w) = 1$ if $w$ ends in $3$;
  - $\ell(w) = 2$ if $w$ ends in $301^s$ for some integer $s \ge 0$;
  - $\ell(w) = 0$ otherwise.
  (These are disjoint because $3$ ends in $3$ whereas $301^s$ ends in $0$ or $1$, and no word can end in both $301^s$ and $301^r$ for $s < r$ since the digit $s+2$ positions from the end cannot be both $3$ and $0$ or $1$.)
- Appending a digit $d \in \{0, 1, 2, 3\}$ to an admissible word $w$ violates admissibility only if some suffix of $w$ is a non-empty prefix of $3\,0\,1^\omega$ (namely $3$ or $301^s$ with $s \ge 0$), since $d0^\omega <_{\mathrm{lex}} 301^\omega$ for all $d \in \{0, 1, 2, 3\}$. Checking the three cases:
  - If $\ell(w) = 0$: all $d \in \{0, 1, 2, 3\}$ are admissible, with $\ell(w0) = \ell(w1) = \ell(w2) = 0$ and $\ell(w3) = 1$. Since $0 < 1 < 2 < 3 < \beta = \beta D_0$, the sub-interval $[\beta x, \beta x + \beta D_0)$ receives internal gaps $1, 1, 1, \beta - 3 = D_0, D_0, D_0, D_1$, matching $\varphi(0) = 0001$.
  - If $\ell(w) = 1$: only $d = 0$ is admissible (since $31 > 30$), with $\ell(w0) = 2$ (ends in $30$). Since $0 < D_2 = \beta D_1$, the interval $[\beta x, \beta x + \beta D_1)$ receives a single gap $D_2$, matching $\varphi(1) = 2$.
  - If $\ell(w) = 2$ ($w$ ends in $301^s$): $d \in \{0, 1\}$ are admissible (since $301^s 2 > 301^{s+1}$), with $\ell(w0) = 0$ and $\ell(w1) = 2$ (ends in $301^{s+1}$). Since $0 < 1 < 1 + D_2 = \beta D_2$, the interval $[\beta x, \beta x + \beta D_2)$ receives gaps $1, \beta D_2 - 1 = D_0, D_2$, matching $\varphi(2) = 02$.
- By induction on $n \ge 0$ (base case $n = 0$: $\mathbb{Z}_\beta \cap [0, 1) = \{0\}$, $w = \varepsilon$, $\ell(\varepsilon) = 0$, gap to $\beta^0 = 1$ is $D_0$, word $0 = \varphi^0(0)$), sorting $\mathbb{Z}_\beta \cap [0, \beta^n)$ in increasing order yields consecutive gaps $D_{\ell(w_i)}$ whose index sequence is $\varphi^n(0)$. (The greedy uniqueness condition guarantees that every element of $\mathbb{Z}_\beta \cap [0, \beta^{n+1})$ has the form $\beta x + d$ with $x \in \mathbb{Z}_\beta \cap [0, \beta^n)$ and $d \in \{0, 1, 2, 3\}$ admissible after $w(x)$, and each $d$ stays strictly below $\beta(x_{\mathrm{next}} - x)$.) Since $\varphi^n(0)$ is a proper prefix of $\varphi^{n+1}(0)$, identifying $D_j$ with $j$ gives $u_\beta = \lim_{n \to \infty} \varphi^n(0)$.

The substitution $\varphi$ is primitive because $\varphi^3$ sends every letter to a word containing all three letters $\{0, 1, 2\}$:
- $\varphi^1(0) = 0001$, $\varphi^2(0) = 0001000100012$, and $\varphi^3(0)$ begins with $\varphi^2(0)$ and contains $\varphi(2) = 02$, hence contains $\{0, 1, 2\}$;
- $\varphi^1(1) = 2$, $\varphi^2(1) = 02$, $\varphi^3(1) = 000102$, which contains $\{0, 1, 2\}$;
- $\varphi^1(2) = 02$, $\varphi^2(2) = 000102$, so $\varphi^3(2)$ contains $\varphi(000102)$, hence contains $\{0, 1, 2\}$.

In particular, all three letters occur in $u_\beta$, and since $\varphi(A^*) \subseteq A^*$, the alphabet of $u_\beta$ is exactly $A = \{0, 1, 2\}$ with $\#A = 3$.

---

### Step 4: Exact computation of $F_2(u_\beta)$ and $F_3(u_\beta)$

Iterating $\varphi$ on $0$ gives:
- $\varphi^0(0) = 0$ (length $1$),
- $\varphi^1(0) = 0001$ (length $4$),
- $\varphi^2(0) = (\varphi^1(0))^3\,\varphi^1(1) = 0001000100012$ (length $13$),
- $\varphi^3(0) = (\varphi^2(0))^3\,\varphi^2(1) = (\varphi^2(0))^3\,02$ (length $3 \times 13 + 2 = 41$),
- $\varphi^4(0) = (\varphi^3(0))^3\,\varphi^3(1) = (\varphi^3(0))^3\,000102$ (length $3 \times 41 + 6 = 129$).

Let $S_2$ and $S_3$ be the sets of all factors of $\varphi^4(0)$ of lengths $2$ and $3$, respectively:
$$S_2 = \{00,\, 01,\, 02,\, 10,\, 12,\, 20\} \qquad (|S_2| = 6),$$
$$S_3 = \{000,\, 001,\, 010,\, 012,\, 020,\, 100,\, 102,\, 120,\, 200,\, 202\} \qquad (|S_3| = 10).$$

**First, every element of $S_2$ and $S_3$ occurs in $u_\beta$** because $\varphi^4(0)$ is a prefix of $u_\beta$. Explicit $0$-indexed starting positions in $\varphi^4(0)$ (verified in [verify.py](verify.py)) are:
- `000` at $0$, `001` at $1$, `010` at $2$, `100` at $3$, `012` at $10$, `120` at $11$, `200` at $12$, `202` at $38$, `020` at $39$, `102` at $126$ (note the suffix of $\varphi^4(0)$ is $\varphi(02) = 000102$, ending at indices $123..128$, so `102` sits at $126..128$).
- These $10$ length-$3$ factors cover all $6$ elements of $S_2$ as prefixes: `00`, `01`, `02`, `10`, `12`, `20`.

**Second, $F_2(u_\beta) \subseteq S_2$ and $F_3(u_\beta) \subseteq S_3$ by closure under $\varphi$.** Because $|\varphi(a)| \ge 1$ for every $a \in A$ and $|\varphi^k(0)| \ge 129 \ge 3$ for all $k \ge 4$:
- Any length-$2$ factor of $\varphi^{k+1}(0) = \varphi(\varphi^k(0))$ is a factor of $\varphi(ab)$ for some length-$2$ factor $ab$ of $\varphi^k(0)$.
- Any length-$3$ factor of $\varphi^{k+1}(0) = \varphi(\varphi^k(0))$ is a factor of $\varphi(abc)$ for some length-$3$ factor $abc$ of $\varphi^k(0)$.

(Even if a factor lies entirely inside $\varphi(a)$ or $\varphi(ab)$, extending $a$ or $ab$ to a length-$3$ factor inside $\varphi^k(0)$ preserves containment because $|\varphi^k(0)| \ge 3$.)

It is straightforward to verify (and checked exhaustively in [verify.py](verify.py)) that:
- For every $ab \in S_2$, every length-$2$ factor of $\varphi(ab)$ belongs to $S_2$:
  - $\varphi(00) = 00010001$ $\to$ $\{00, 01, 10\} \subseteq S_2$,
  - $\varphi(01) = 00012$ $\to$ $\{00, 01, 12\} \subseteq S_2$,
  - $\varphi(02) = 000102$ $\to$ $\{00, 01, 10, 02\} \subseteq S_2$,
  - $\varphi(10) = 20001$ $\to$ $\{20, 00, 01\} \subseteq S_2$,
  - $\varphi(12) = 202$ $\to$ $\{20, 02\} \subseteq S_2$,
  - $\varphi(20) = 020001$ $\to$ $\{02, 20, 00, 01\} \subseteq S_2$.
- For every $abc \in S_3$, every length-$3$ factor of $\varphi(abc)$ belongs to $S_3$:
  - $\varphi(000) = 000100010001$ $\to$ $\{000, 001, 010, 100\} \subseteq S_3$,
  - $\varphi(001) = 000100012$ $\to$ $\{000, 001, 010, 100, 012\} \subseteq S_3$,
  - $\varphi(010) = 000120001$ $\to$ $\{000, 001, 012, 120, 200\} \subseteq S_3$,
  - $\varphi(012) = 0001202$ $\to$ $\{000, 001, 012, 120, 202\} \subseteq S_3$,
  - $\varphi(020) = 0001020001$ $\to$ $\{000, 001, 010, 102, 020, 200\} \subseteq S_3$,
  - $\varphi(100) = 200010001$ $\to$ $\{200, 000, 001, 010, 100\} \subseteq S_3$,
  - $\varphi(102) = 2000102$ $\to$ $\{200, 000, 001, 010, 102\} \subseteq S_3$,
  - $\varphi(120) = 2020001$ $\to$ $\{202, 020, 200, 000, 001\} \subseteq S_3$,
  - $\varphi(200) = 0200010001$ $\to$ $\{020, 200, 000, 001, 010, 100\} \subseteq S_3$,
  - $\varphi(202) = 02000102$ $\to$ $\{020, 200, 000, 001, 010, 102\} \subseteq S_3$.

By induction on $k \ge 4$, every factor of $\varphi^k(0)$ of length $2$ lies in $S_2$ and every factor of length $3$ lies in $S_3$. Since every finite factor of $u_\beta = \lim_{k \to \infty} \varphi^k(0)$ appears in $\varphi^k(0)$ for some $k \ge 4$, we conclude that $F_2(u_\beta) = S_2$ and $F_3(u_\beta) = S_3$.

---

### Step 5: Violation of Conjecture 20

Computing the left extensions $\mathrm{ext}(w) = \{a \in A \mid aw \in S_3\}$ for each $w \in S_2$:
- $\mathrm{ext}(00) = \{0, 1, 2\}$ (contribution $\#\mathrm{ext}(00) - 1 = 2$),
- $\mathrm{ext}(01) = \{0\}$ (contribution $0$),
- $\mathrm{ext}(02) = \{1, 2\}$ (contribution $1$),
- $\mathrm{ext}(10) = \{0\}$ (contribution $0$),
- $\mathrm{ext}(12) = \{0\}$ (contribution $0$),
- $\mathrm{ext}(20) = \{0, 1\}$ (contribution $1$).

Thus, by eq. (1) (p. 128),
$$\Delta C(2) = C(3) - C(2) = 10 - 6 = 4 = 2 + 0 + 1 + 0 + 0 + 1 > 3 = \#A.$$

Since $n = 2 \in \mathbb{N}$ (note p. 128 defines $\mathbb{N}$ as the set of positive integers), this directly refutes Conjecture 20. $\square$

---

## Scope and Non-Claims

- **Statement scope:** Conjecture 20 in Frougny–Masáková–Pelantová (*DMTCS* 9:2, 2007, p. 140 and p. 127) is stated for **all** Parry numbers $\beta$, without requiring the digits $t_i$ of $d_\beta(1)$ to be strictly positive. The paper explicitly notes (p. 127 and Section 8, item 1, p. 140) that vanishing digits $t_i = 0$ are included in its discussion of non-simple Parry numbers (for example, $d_\beta(1) = 2(01)^\omega$). Our counterexample $\beta$ with $d_\beta(1) = 3\,0\,1^\omega$ is a cubic Pisot unit (and therefore a non-simple Parry number) with a single zero digit $t_2 = 0$.
- **Unrefuted subcase:** We do **not** claim to refute the restricted subcase in which $t_i \ge 1$ for all $i \ge 1$ (no violation was encountered in that restricted class during our bounded check of $m \le 6$, $m + p \le 5$).
- **Lower bound:** We do not refute the lower bound $\#A - 1 \le \Delta C(n)$ of Conjecture 20.
- **Standalone verification:** [verify.py](verify.py) checks every polynomial identity, $\mathbb{Z}[\beta]$ relation, Parry admissibility check, $\mathbb{Z}_\beta \cap [0, \beta^4)$ gap sequence against $\varphi^4(0)$, primitivity of $\varphi^3$, witness indices, closure of $S_2$ and $S_3$, and $\Delta C(2) = 4 > 3 = \#A$ using pure exact integer arithmetic only (no floating point, division, modulo, or exponentiation operators).

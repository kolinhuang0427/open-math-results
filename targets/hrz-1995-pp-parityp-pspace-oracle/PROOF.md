# Proof: An Oracle Relative to Which $\mathrm{PP}^{\oplus \mathrm{P}} \subsetneq \mathrm{PSPACE}$

**Result label:** Written proof (self-contained diagonalization + reduction, invoking Theorem 1 (`thm:total-degree`) and Theorem 3.3 (`thm:versatile-agreement`) / Corollary 3.4(1) (`main_cor`) of Chattopadhyay, Hatami, Lee, Lovett, Tal, and Viola, `arXiv:2609.28839v2`, Oct 2026).

## Theorem

There exists an oracle $A \subseteq \{0,1\}^*$ such that $\mathrm{PP}^{\oplus \mathrm{P}^A} \subsetneq \mathrm{PSPACE}^A$.

---

## 1. Universal Containment ($\mathrm{PP}^{\oplus \mathrm{P}^A} \subseteq \mathrm{PSPACE}^A$)

For every oracle $A \subseteq \{0,1\}^*$, $\oplus \mathrm{P}^A \subseteq \mathrm{PSPACE}^A$: given $y$ and a nondeterministic polynomial-time oracle Turing machine $Q^A$ with runtime $q(|y|)$, a $\mathrm{PSPACE}^A$ machine iterates through all computation paths $\rho \in \{0,1\}^{q(|y|)}$ in lexicographic order using $O(q(|y|))$ space, queries $A$ directly, and maintains the parity bit of the number of accepting paths.

Consequently, $\mathrm{PP}^{\oplus \mathrm{P}^A} \subseteq \mathrm{PP}^{\mathrm{PSPACE}^A} \subseteq \mathrm{PSPACE}^A$: a $\mathrm{PP}$ machine $M$ with runtime $p(|x|)$ querying an oracle $B \in \mathrm{PSPACE}^A$ can be simulated by iterating over all random tapes $r \in \{0,1\}^{p(|x|)}$, simulating each $B$-query in polynomial space (reusing space across queries and random tapes), and counting accepting random tapes in a $(p(|x|)+1)$-bit counter to test whether the count exceeds $2^{p(|x|)-1}$.

---

## 2. Candidate Language in $\mathrm{PSPACE}^A$

For each integer $n \ge 2$, define
$$k(n) := 2^{\lfloor n/2 \rfloor} - 1, \qquad \ell(n) := 2^{\lfloor n/2 \rfloor} + 1, \qquad N'(n) := k(n)\ell(n) = 2^{2\lfloor n/2 \rfloor} - 1 < 2^n.$$
Note that $k(n) \ge 1$ and $\ell(n)$ is odd. Identify the first $N'(n)$ strings of $\{0,1\}^n$ in lexicographic order with pairs $(i, j) \in [k(n)] \times [\ell(n)]$. For an oracle $A \subseteq \{0,1\}^*$, let $X^{(n)}(A) \in \{0,1\}^{N'(n)}$ be the bit vector given by $X^{(n)}_{i,j}(A) = A(\text{str}_n(i,j))$.

Define the oracle-dependent unary language:
$$L(A) := \left\{ 1^n : n \ge 2 \text{ and } \mathrm{XMaj}_{k(n),\ell(n)}\!\left(X^{(n)}(A)\right) = 1 \right\},$$
where
$$\mathrm{XMaj}_{k,\ell}(x^{(1)}, \dots, x^{(k)}) := \bigoplus_{i=1}^k \mathrm{Maj}_\ell(x^{(i)}), \qquad \mathrm{Maj}_\ell(z) := \mathbf{1}\!\left[\sum_{j=1}^\ell z_j > \frac{\ell}{2}\right].$$

**Claim 1.** *For every oracle $A$, $L(A) \in \mathrm{PSPACE}^A$.*  
*Proof.* On input $x$ of length $n$, reject immediately if $x \neq 1^n$ or $n < 2$. Otherwise, iterate $i$ from $1$ to $k(n)$ and $j$ from $1$ to $\ell(n)$ using $O(n)$-bit binary counters, compute $\text{str}_n(i,j) \in \{0,1\}^n$ (the $(i-1)\ell(n) + (j-1)$-th $n$-bit string), query $A(\text{str}_n(i,j))$, accumulate the block sum in an $O(n)$-bit counter, compare against $\ell(n)/2$, and XOR the resulting bit into a 1-bit accumulator. Total workspace is $O(n)$ bits. $\square$

---

## 3. Exact $\mathbb{F}_2$-Polynomial Representation of $\mathrm{PP}^{\oplus \mathrm{P}^A}$

Fix any pair $(M, Q)$ where $M$ is a probabilistic polynomial-time oracle Turing machine with explicit standard clock $t_M(n) = n^{c} + c$ and $Q$ is a nondeterministic polynomial-time oracle Turing machine with explicit standard clock $t_Q(m) = m^{c'} + c'$ ($c, c' \in \mathbb{Z}_{\ge 1}$). Setting $C := \max(c, c') + 1 \ge 2$, both clocks are nondecreasing and satisfy $t_M(n) \ge n + 1 \ge 3$ and $t_M(n) \le n^C$ for all $n \ge 2$, as well as $t_Q(m) \ge m$ and $t_Q(m) \le m^C$ for all $m \ge 2$ (since $m^{c'+1} - m^{c'} \ge 2^{c'} \ge c'$). In particular, for all $n \ge 2$, writing $t_M = t_M(n)$ and $t_Q = t_Q(t_M(n))$, we have $t_M \ge 3$, $t_Q(|y|) \le t_Q$ for every query $y$ with $|y| \le t_M$, and $t_Q \le t_M^C \le n^{C^2}$. Without loss of generality, by standard padding:
- Every random tape $r \in \{0,1\}^{t_M(n)}$ of $M(1^n)$ corresponds to an equally probable computation path making at most $t_M(n)$ oracle queries to $L(Q^A)$ (if $M$ flips $c(r) < t_M(n)$ coins, extending by $t_M(n) - c(r)$ ignored coins preserves acceptance probability).
- Every nondeterministic branch of $Q^A(y)$ (for $|y| \le t_M(n)$) is padded from $t_Q(|y|)$ up to uniform length $t_Q = t_Q(t_M(n))$ binary choices, padding both deterministic steps and steps beyond $t_Q(|y|)$ with a single immediately-rejecting dummy branch so the exact number of accepting paths (and hence its parity modulo $2$) is preserved.

Fix an input length $n \ge 2$ and suppose that $A$ is already fixed on all lengths $< n$, is **empty** on all lengths $m$ with $n < m \le T := t_Q(t_M(n))$, and is set to $0$ on all strings of length $n$ beyond the first $N'(n)$ strings. Thus, on input $1^n$, every query to $A$ made by $Q^A(y)$ (for any query $y$ of $M(1^n)$, which has $|y| \le t_M(n)$ and hence runtime $t_Q(|y|) \le T$) either returns a fixed constant in $\{0,1\}$ (when $|z| \neq n$ or $z$ is outside the first $N'(n)$ strings of $\{0,1\}^n$) or returns $X_z \in \{0,1\}$ for $z \in [N'(n)]$.

**Lemma 1 (Exact Threshold-of-Polynomials Simulation).** *Under the above oracle structure at length $n$, let $t_M = t_M(n)$ and $t_Q = t_Q(t_M(n))$. There exist $M_0 \le 2^{2t_M}$ Boolean-valued polynomials $P_1, \dots, P_{M_0} \in \mathbb{F}_2[X_1, \dots, X_{N'(n)}]$, each of total degree at most $t_M t_Q$, such that for all $X \in \{0,1\}^{N'(n)}$:*
$$M^{L(Q^A)}(1^n) \text{ accepts} \iff \sum_{i=1}^{M_0} P_i(X) > 2^{t_M - 1}.$$

*Proof.*
1. **Single $\oplus \mathrm{P}^A$ query as a degree-$t_Q$ $\mathbb{F}_2$-polynomial.** Fix any query string $y$ with $|y| \le t_M$. For each padded nondeterministic tape $\rho \in \{0,1\}^{t_Q}$ of $Q^A(y)$ and each candidate oracle-answer sequence $b = (b_1, \dots, b_{t_Q}) \in \{0,1\}^{t_Q}$ (if $\rho$ makes fewer than $t_Q$ queries, pad with dummy queries to the fixed length-$0$ string $\varepsilon$), simulating $Q$ deterministically along $(\rho, b)$ fixes the sequence of $A$-queries $z_1(\rho,b), \dots, z_{t_Q}(\rho,b)$ and the acceptance bit $\mathrm{qacc}(\rho,b) \in \{0,1\}$. For any $X \in \{0,1\}^{N'}$, along each $\rho$, **exactly one** transcript $b$ agrees with the oracle $A$, and for each $u \in [t_Q]$ the agreement check $[A(z_u(\rho,b)) = b_u]$ is either a constant in $\{0,1\}$ (if $z_u$ is outside $[N']$ of $\{0,1\}^n$) or the linear $\mathbb{F}_2$-polynomial $1 + X_{z_u} + b_u$. Therefore,
   $$P_{Q, y}(X) := \sum_{\substack{\rho, b \in \{0,1\}^{t_Q} \\ \mathrm{qacc}(\rho,b) = 1}} \prod_{u=1}^{t_Q} \ell_{z_u(\rho,b),\, b_u}(X) \pmod 2$$
   equals $[y \in L(Q^A)]$ on every $X \in \{0,1\}^{N'}$, is Boolean-valued on $\{0,1\}^{N'}$, and has total degree at most $t_Q$ over $\mathbb{F}_2$.

2. **Adaptive queries of $M$ as a sum of degree-$t_M t_Q$ polynomials.** Fix each random tape $r \in \{0,1\}^{t_M}$ and candidate $Q$-answer sequence $a = (a_1, \dots, a_{t_M}) \in \{0,1\}^{t_M}$ (padding unused queries with dummy queries to the fixed length-$0$ string $\varepsilon$, whose length satisfies $|\varepsilon| = 0 \le t_M$ and whose answer is ignored by $\mathrm{acc}(r,a)$). Simulating $M(1^n, r)$ deterministically against answers $a$ fixes the queries $y_1(r,a), \dots, y_{t_M}(r,a)$ (each of length $\le t_M$) and the acceptance bit $\mathrm{acc}(r,a) \in \{0,1\}$. Define $S = \{(r,a) : \mathrm{acc}(r,a) = 1\}$; then $|S| \le 2^{2t_M}$. For each $(r,a) \in S$, define over $\mathbb{F}_2$:
   $$P_{r,a}(X) := \prod_{j=1}^{t_M} \big(1 + P_{Q,\, y_j(r,a)}(X) + a_j\big) \pmod 2.$$
   Then $P_{r,a}(X) \in \{0,1\}$ for all $X \in \{0,1\}^{N'}$, $P_{r,a}(X) = 1$ if and only if $a$ is the unique true transcript of $Q^A$-answers for $M(1^n,r)$, and $\deg_{\mathbb{F}_2}(P_{r,a}) \le t_M t_Q$. Hence, for every $r$, $\sum_{a : (r,a)\in S} P_{r,a}(X) = M^{L(Q^A)}(1^n, r) \in \{0,1\}$, and summing over $r \in \{0,1\}^{t_M}$ gives
   $$\sum_{(r,a) \in S} P_{r,a}(X) = \#\{r \in \{0,1\}^{t_M} : M^{L(Q^A)}(1^n, r) = 1\},$$
   so $M^{L(Q^A)}(1^n)$ accepts if and only if $\sum_{(r,a)\in S} P_{r,a}(X) > 2^{t_M - 1}$. $\square$

---

## 4. Lower Bound via Discriminator + `arXiv:2609.28839v2`

**Lemma 2 (Separation at Large $n$).** *Let $(M, Q)$ be as in Section 3 with standard clocks $t_M(n) = n^c + c$ and $t_Q(m) = m^{c'} + c'$ ($c, c' \ge 1$), and set $C := \max(c, c') + 1 \ge 2$ (so $t_M(n) \in [3, n^C]$, $t_Q(t_M(n)) \le n^{C^2}$, and $d := t_M(n) t_Q(t_M(n)) \le n^{C+C^2}$ for all $n \ge 2$). For all sufficiently large $n \ge 2$, there exists $X^* \in \{0,1\}^{N'(n)}$ such that $M^{L(Q^A)}(1^n) \neq \mathrm{XMaj}_{k(n),\ell(n)}(X^*)$.*

*Proof.* Suppose for contradiction that $M^{L(Q^A)}(1^n)$ agrees with $H(X) := \mathrm{XMaj}_{k(n),\ell(n)}(X)$ for all $X \in \{0,1\}^{N'(n)}$.
- If $M_0 = |S| = 0$, then $M^{L(Q^A)}(1^n)$ rejects on all $X$, whereas $H(1^{N'(n)}) = k(n) \bmod 2$ (if $k(n)$ is odd, $H(1^{N'}) = 1$; in general, $\ell$ is odd and $k \ge 1$ so $H$ is balanced and takes value $1$ on half of $\{0,1\}^{N'}$).
- If $M_0 \ge 1$, since $t_M \ge 3$, $K := 2^{t_M - 1}$ is a positive integer. By Lemma 1, $\sum_{i=1}^{M_0} P_i(X) \ge K + 1$ whenever $H(X) = 1$, and $\sum_{i=1}^{M_0} P_i(X) \le K$ whenever $H(X) = 0$.
  Because $\ell(n) = 2^{\lfloor n/2 \rfloor} + 1$ is odd, $\mathrm{Maj}_{\ell(n)}$ is balanced ($\mathrm{Maj}_{\ell(n)}(\bar{z}) = 1 - \mathrm{Maj}_{\ell(n)}(z)$), and since $k(n) \ge 1$, $H$ is balanced over $X \sim \{0,1\}^{N'(n)}$: $\Pr[H=1] = \Pr[H=0] = 1/2$. Therefore, for every $P : \{0,1\}^{N'} \to \{0,1\}$,
  $$\mathbb{E}_X\big[(-1)^{P(X)+H(X)}\big] = \frac{1}{2}\mathbb{E}[1 - 2P \mid H=0] + \frac{1}{2}\mathbb{E}[2P - 1 \mid H=1] = \mathbb{E}[P \mid H=1] - \mathbb{E}[P \mid H=0].$$
  Summing over $i = 1, \dots, M_0$ yields
  $$\sum_{i=1}^{M_0} \mathbb{E}_X\big[(-1)^{P_i(X)+H(X)}\big] = \mathbb{E}\!\left[\sum_{i=1}^{M_0} P_i \;\middle|\; H=1\right] - \mathbb{E}\!\left[\sum_{i=1}^{M_0} P_i \;\middle|\; H=0\right] \ge (K+1) - K = 1.$$
  Hence there exists $i^* \in [M_0]$ such that
  $$\mathrm{corr}(P_{i^*}, H) = \left|\mathbb{E}_X\big[(-1)^{P_{i^*}(X)+H(X)}\big]\right| \ge \frac{1}{M_0} \ge 2^{-2 t_M} \ge 2^{-2 n^C}.$$

On the other hand, as proved in Chattopadhyay, Hatami, Lee, Lovett, Tal, and Viola (`arXiv:2609.28839v2`, Theorem 1 (`thm:total-degree`) and Theorem 3.3 (`thm:versatile-agreement`) / Corollary 3.4(1) (`main_cor`) with $\mathbb{F} = \mathbb{F}_2$ and $h = \mathrm{Maj}_{\ell}$, which is versatile over every field), for every Boolean-valued polynomial $P : \{0,1\}^{k\ell} \to \{0,1\}$ over $\mathbb{F}_2$ of total degree at most $d$,
$$\mathrm{corr}(P, \mathrm{XMaj}_{k,\ell}) \le \left(\sqrt{\frac{2}{\pi}} \cdot \frac{4d}{\sqrt{\ell}}\right)^k \le \left(\frac{4d}{\sqrt{\ell}}\right)^k.$$
Substituting $d \le n^{C + C^2}$, $\ell = 2^{\lfloor n/2 \rfloor} + 1 > 2^{n/2 - 1}$, and $k = 2^{\lfloor n/2 \rfloor} - 1 \ge 2^{n/2 - 1} - 1$:
- For all sufficiently large $n$, $4 d / \sqrt{\ell} < 4 n^{C+C^2} / 2^{(n-2)/4} \le 1/2$,
- So $\mathrm{corr}(P_{i^*}, H) \le 2^{-k} \le 2^{-(2^{n/2 - 1} - 1)} < 2^{-2n^C}$, contradicting $\mathrm{corr}(P_{i^*}, H) \ge 2^{-2n^C}$. $\square$

---

## 5. Stage Construction of the Oracle $A$

Enumerate all pairs $\{(M_e, Q_e)\}_{e=1}^\infty$ where $M_e$ is a probabilistic oracle Turing machine with explicit standard polynomial clock $p_e(n) = n^{c_e} + c_e$ ($c_e \in \mathbb{Z}_{\ge 1}$) and $Q_e$ is a nondeterministic oracle Turing machine with explicit standard polynomial clock $q_e(m) = m^{d_e} + d_e$ ($d_e \in \mathbb{Z}_{\ge 1}$). Note that every language in $\mathrm{PP}^{\oplus\mathrm{P}^A}$ is decided by some $(M_e, Q_e)$ (since any language $B^A \in \oplus\mathrm{P}^A$ is decided by some $Q_e^A$ with a standard polynomial clock $m^{d_e}+d_e$, and any polynomial-time $\mathrm{PP}$ machine querying $B^A$ is some $M_e$ with a standard polynomial clock $n^{c_e}+c_e$).

Construct $A = \bigcup_{e=1}^\infty A_e$ inductively in stages $e = 1, 2, \dots$:
- Maintain a bound $B_{e-1}$ such that all oracle queries made in stages $1, \dots, e-1$ had length $\le B_{e-1}$ ($B_0 = 1$).
- At stage $e$, pick $n_e > B_{e-1}$ (so $n_e \ge 2$) sufficiently large so that Lemma 2 applies to $(M_e, Q_e)$ at length $n_e$.
- Set $B_e := q_e(p_e(n_e)) \ge p_e(n_e) > n_e$, and promise that $A$ contains no strings of length $m \in \{B_{e-1}+1, \dots, B_e\} \setminus \{n_e\}$.
- By Lemma 2, there exists $X^* \in \{0,1\}^{N'(n_e)}$ such that setting $A_{n_e} = \{\text{str}_{n_e}(i,j) : X^*_{i,j} = 1\}$ forces $M_e^{L(Q_e^A)}(1^{n_e}) \neq [1^{n_e} \in L(A)]$. Because all queries of $M_e^{L(Q_e^A)}(1^{n_e})$ and $L(A)(1^{n_e})$ have length $\le B_e$, no later stage $e' > e$ (which only modifies $A$ at lengths $n_{e'} > B_e$) alters this disagreement.

Thus $L(A) \in \mathrm{PSPACE}^A \setminus \mathrm{PP}^{\oplus \mathrm{P}^A}$, so $\mathrm{PP}^{\oplus \mathrm{P}^A} \subsetneq \mathrm{PSPACE}^A$. $\blacksquare$

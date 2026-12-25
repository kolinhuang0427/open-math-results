# Disproof of Karhumäki–Lifshits–Rytter (2010) Section 7, Question 3

## Statement Settled

In Juhani Karhumäki, Yury Lifshits, and Wojciech Rytter, *"Tiling Periodicity"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **12:2** (2010), pp. 237–248 (`doi:10.46298/dmtcs.517`), Section 7 (*Directions for Further Work*, p. 248) asks:

> **Question 3.** *Is it true that all primitive tiling periods are minimal-size tiling periods?*

We prove that the answer is **NO**, even over a binary alphabet $\Sigma = \{a, b\}$, with arbitrarily large ratio between the size of a primitive tiling period and the minimum tiling-period size, and we establish the exact minimum counterexample length $n = 42$ over arbitrary alphabets.

---

## 1. Formal Notation

We follow Section 1 (pp. 237–238) of Karhumäki–Lifshits–Rytter verbatim, indexing positions from $0$.

- A **tiler** (or partial word) $S$ over $\Sigma \cup \{\diamond\}$ (normalized so that its first and last positions are defined, i.e., not $\diamond$) is uniquely determined by its finite nonempty **support** $A = \mathrm{supp}(S) \subseteq \mathbb{Z}_{\ge 0}$ with $\min(A) = 0$ and its letter assignment $S : A \to \Sigma$. Its **size** is $|S| := |A|$.
- A tiler $S$ (support $A$, $\min(A) = 0$) is a **tiling period** of a tiler (or ordinary word) $X$ (support $U$, $\min(U) = 0$) if there exists a shift set $D \subseteq \mathbb{Z}_{\ge 0}$ with $\min(D) = 0$ such that:
  1. $U = A + D$ is a **direct sum** (every $u \in U$ has a unique representation $u = a + \delta$ with $a \in A, \delta \in D$; equivalently $|U| = |A| \cdot |D|$ and the translates $A + \delta$ for $\delta \in D$ partition $U$);
  2. $X[a + \delta] = S[a]$ for all $a \in A$ and $\delta \in D$.
- $S$ is a **proper** tiling period of $X$ if $|D| \ge 2$ (equivalently $|S| < |X|$).
- A tiler $X$ is **primitive** if it has no proper tiling period.
- A tiling period $S$ of a word $w$ is **minimal-size** (or *minimal*) if $|S| \le |S'|$ for every $S' \in \mathit{TILERS}(w)$.

---

## 2. Main Result: Infinite Binary Family with Unbounded Size Ratio

**Theorem 1.** *For every integer $m \ge 3$, define the palindromic binary word of length $n = 2m(2m + 1)$ over $\Sigma = \{a, b\}$:*
$$w_m := u_m^m \, v_m^m, \qquad u_m := a\, b^{m-1}\, a\, b^m, \qquad v_m := b^m\, a\, b^{m-1}\, a = u_m^R.$$
*Then $w_m$ admits two primitive tiling periods $S_1^{(m)}$ and $S_2^{(m)}$ with:*
1. *$|S_1^{(m)}| = 4m + 2$, and $S_1^{(m)}$ is a **minimal-size** tiling period of $w_m$;*
2. *$|S_2^{(m)}| = m(2m + 1)$, and $S_2^{(m)}$ is **primitive** yet **not minimal-size**, with size ratio*
   $$\frac{|S_2^{(m)}|}{|S_1^{(m)}|} = \frac{m}{2} \ge \frac{3}{2}.$$

*In particular, taking $m = 3$ yields the binary word of length $n = 42$,*
$$w_3 = (\texttt{abbabbb})^3 (\texttt{bbbabba})^3 = \texttt{abbabbbabbabbbabbabbbbbbabbabbbabbabbbabba},$$
*which has a minimal-size primitive tiling period $S_1^{(3)}$ of size $14$ and a non-minimal primitive tiling period $S_2^{(3)}$ of size $21$.*

---

### 2.1 Self-Contained Block-Length Lemma

We first record a self-contained proof of Lemma 7 (p. 245 of the paper) for completeness.

**Lemma 1.** *Let $P \subseteq \{0, 1, \dots, n - 1\}$ ($0 \in P$) be the support of a tiling period of an ordinary word of length $n$, with shift set $D \subseteq \{0, \dots, n - 1\}$ ($0 \in D$) satisfying $\{0, \dots, n - 1\} = P + D$ (direct sum). Let $s \ge 1$ be the length of the first maximal contiguous block $\{0, 1, \dots, s - 1\}$ of $P$. Then every maximal contiguous block of $P$ has length exactly $s$. In particular, $s \mid |P|$.*

*Proof.* If $s = n$, then $P = \{0, \dots, n - 1\}$ has a single block of length $s$. Assume $s < n$, so $s \notin P$. Every nonzero shift $\delta \in D \setminus \{0\}$ satisfies $\delta \ge s$ (otherwise $\delta = 0 + \delta \in P \cap (P + \delta)$). Since $s$ is covered by $p + \delta = s$ for some $p \in P$ and $\delta \in D \setminus \{0\}$, we must have $p = 0$ and $\delta = s$, so $s \in D$.

Because $P$ and $P + s$ are disjoint, no maximal contiguous block of $P$ can contain $s + 1$ consecutive integers $\{x, \dots, x + s\}$ (otherwise $x + s \in P \cap (P + s)$). Hence every maximal contiguous block of $P$ has length $\le s$.

Suppose for contradiction that $P$ has a maximal contiguous block of length strictly less than $s$, and let $B = \{x, x + 1, \dots, x + r - 1\}$ ($1 \le r < s$) be the leftmost such block. Thus $x > s$, $x - 1 \notin P$, $x + r \notin P$, and every maximal contiguous block of $P$ strictly to the left of $x$ has length $s$. Since $x \in P$ and $s \in D$, we have $x + s \in P + s \subseteq \{0, \dots, n - 1\}$, so $x + r < x + s < n$ belongs to $\{0, \dots, n - 1\}$ and must be covered by $p + \delta = x + r$ for some $p \in P$ and $\delta \in D$. Because $x + r \notin P$, we have $\delta \neq 0$, hence $\delta \ge s$, so $p = x + r - \delta \le x + r - s < x$. Thus $p$ lies in some maximal contiguous block $B' = \{y, y + 1, \dots, y + s - 1\}$ of $P$ strictly to the left of $x$, which has length $s$ by minimality of $B$.

The translate $B' + \delta = \{y + \delta, \dots, y + \delta + s - 1\} \subseteq P + \delta$ is a contiguous run of $s$ integers containing $x + r$. Because the gap $\{x + r, \dots, x + s - 1\}$ has cardinality only $s - r < s$, either:
- $y + \delta \le x + r - 1$, in which case $x + r - 1 \in (B' + \delta) \cap B \subseteq (P + \delta) \cap P$, contradicting disjointness (since $\delta \neq 0$); or
- $y + \delta \ge x + r$, in which case $y + \delta + s - 1 \ge x + r + s - 1 \ge x + s$, so $x + s \in (B' + \delta) \cap (B + s) \subseteq (P + \delta) \cap (P + s)$. If $\delta \neq s$, this contradicts disjointness of $P + \delta$ and $P + s$; if $\delta = s$, it yields $x \in B'$, contradicting that $B'$ lies strictly to the left of $x$.

Therefore every maximal contiguous block of $P$ has length $s$, and summing block lengths gives $s \mid |P|$. $\square$

---

### 2.2 Proof of Theorem 1

Fix an integer $m \ge 3$ and put $n := 2m(2m + 1)$ and $q := 2m + 1$, so $n = 2mq$. The indices of the letter $a$ in $w_m = u_m^m v_m^m$ are:
- in the first half $[0, mq - 1]$: $j q$ and $j q + m$ for $j = 0, 1, \dots, m - 1$ ($2m$ positions);
- in the second half $[mq, 2mq - 1]$: $mq + j q + m$ and $mq + j q + 2m$ for $j = 0, 1, \dots, m - 1$ ($2m$ positions).

Thus $|w_m|_a = 4m$ and $|w_m|_b = 2mq - 4m = 2m(2m - 1)$.

#### Step 1: Construction, Minimality, and Primitivity of $S_1^{(m)}$

Define the tiler $S_1^{(m)}$ of size $2q = 4m + 2$ with support
$$A_1 := \{0, 1, \dots, q - 1\} \cup \{mq, mq + 1, \dots, mq + q - 1\}$$
and letter assignment $S_1^{(m)} := u_m \, \diamond^{(m-1)q} \, v_m$, together with the shift set
$$D_1 := \{0, q, 2q, \dots, (m - 1)q\} \qquad (|D_1| = m).$$

- **Valid tiling of $w_m$:** As $\delta = jq$ ranges over $D_1$, the translates $\{0, \dots, q - 1\} + jq$ partition $[0, mq - 1]$ (where $w_m$ equals $u_m^m$), and the translates $\{mq, \dots, mq + q - 1\} + jq$ partition $[mq, 2mq - 1]$ (where $w_m$ equals $v_m^m$). Thus $A_1 + D_1 = \{0, \dots, n - 1\}$ is a direct sum and $w_m[a + \delta] = S_1^{(m)}[a]$ for all $a \in A_1, \delta \in D_1$, so $S_1^{(m)} \in \mathit{TILERS}(w_m)$ has size $4m + 2$.
- **Minimal size among all tilers of $w_m$:** Let $S \in \mathit{TILERS}(w_m)$ be arbitrary, tiling $w_m$ with $d = |D| \ge 1$ disjoint copies ($|S| \cdot d = n$). Every copy of $S$ has identical counts of $a$ and $b$, so $d$ divides both $|w_m|_a = 4m$ and $|w_m|_b = 2m(2m - 1)$. Because $\gcd(2, 2m - 1) = 1$, we have $\gcd(4m, 2m(2m - 1)) = 2m$, so $d \mid 2m$.
  - If $d \le m$, then $|S| = n / d \ge n / m = 4m + 2 = |S_1^{(m)}|$.
  - Suppose for contradiction that $d = 2m$. Then $|S| = n / (2m) = q = 2m + 1$. Let $s \ge 1$ be the length of the first maximal contiguous block $\{0, \dots, s - 1\}$ of $\mathrm{supp}(S)$. By Lemma 1, $s \mid |S| = 2m + 1$.
    - If $s = 2m + 1$, then $\mathrm{supp}(S) = \{0, \dots, 2m\}$ and $S = w_m[0..2m] = u_m$; then $D$ must be $\{0, q, 2q, \dots, (2m - 1)q\}$, placing $S[0] = a$ at position $mq$, contradicting $w_m[mq] = v_m[0] = b$.
    - If $s < 2m + 1$, then as in Lemma 1 the smallest nonzero shift in $D$ is $\delta_1 = s$, forcing $w_m[s] = S[0] = w_m[0] = a$. However, in $w_m[1..2m] = b^{m-1} a b^m$, the unique position with letter $a$ is $s = m$. Thus $s = m$, contradicting $s \mid (2m + 1)$ since $m \ge 3$ and $\gcd(m, 2m + 1) = 1$.

  Hence every $S \in \mathit{TILERS}(w_m)$ has $|S| \ge 4m + 2$, proving that $S_1^{(m)}$ is **minimal-size** (and consequently also **primitive**, since any proper tiling period of $S_1^{(m)}$ would yield a tiling period of $w_m$ of strictly smaller size).

#### Step 2: Construction of $S_2^{(m)}$ of Size $m(2m + 1)$

Partition $\{0, \dots, n - 1\}$ into the $q = 2m + 1$ consecutive $2m$-blocks $I_t := [2mt,\, 2mt + 2m - 1]$ ($0 \le t \le 2m$). Define the tiler $S_2^{(m)}$ of size $mq = m(2m + 1)$ with support
$$A_2 := \biguplus_{t=0}^{2m} \bigl(2mt + \{0, 1, \dots, m - 1\}\bigr),$$
letter assignment $S_2^{(m)}[x] := w_m[x]$ for $x \in A_2$, and shift set $D_2 := \{0, m\}$ ($|D_2| = 2$). Clearly $A_2 + D_2 = \{0, \dots, n - 1\}$ is a direct sum. We verify $w_m[x + m] = w_m[x]$ for every $x \in A_2$ by inspecting each $2m$-block $I_t$:

1. **Left blocks ($0 \le t \le m - 1$):** Here $I_t = [2mt, 2mt + 2m - 1] \subseteq [0, mq - 1]$ (since $2m(m - 1) + 2m - 1 = 2m^2 - 1 < 2m^2 + m = mq$), so $I_t$ lies inside $u_m^m$. Look at the positions of $a$ in $u_m^m$, namely $j(2m + 1)$ and $j(2m + 1) + m$ ($0 \le j \le m - 1$):
   - For $j = t$: $t(2m + 1) = 2mt + t \in [2mt, 2mt + m - 1]$ and $t(2m + 1) + m = 2mt + t + m \in [2mt + m, 2mt + 2m - 1]$.
   - For $j \le t - 1$: $j(2m + 1) + m \le (t - 1)(2m + 1) + m = 2mt - m + t - 1 < 2mt$.
   - For $j \ge t + 1$: $j(2m + 1) \ge (t + 1)(2m + 1) = 2mt + 2m + t + 1 > 2mt + 2m - 1$.

   Therefore the $a$-positions inside $I_t$ are **precisely** $\{2mt + t,\, 2mt + t + m\}$. Hence $w_m[I_t] = (b^t a b^{m - 1 - t})^2$, which has full period $m$.

2. **Middle block ($t = m$):** Here $I_m = [2m^2,\, 2m^2 + 2m - 1]$.
   - The first half $[2m^2,\, 2m^2 + m - 1] = [mq - m,\, mq - 1]$ consists of the final $m$ letters of $u_m = a b^{m-1} a b^m$, which is $b^m$.
   - The second half $[2m^2 + m,\, 2m^2 + 2m - 1] = [mq,\, mq + m - 1]$ consists of the first $m$ letters of $v_m = b^m a b^{m-1} a$, which is $b^m$.

   Therefore $w_m[I_m] = b^{2m}$, which has full period $m$.

3. **Right blocks ($m + 1 \le t \le 2m$):** Put $r := t - m - 1 \in \{0, \dots, m - 1\}$. Here $I_t = [mq + (2r + 1)m,\, mq + (2r + 3)m - 1] \subseteq [mq, 2mq - 1]$, lying inside $v_m^m$. Look at the $a$-positions in $v_m^m$, namely $mq + j(2m + 1) + m$ and $mq + j(2m + 1) + 2m$ ($0 \le j \le m - 1$):
   - For $j = r$: $mq + r(2m + 1) + m = 2mt + r \in [2mt, 2mt + m - 1]$ and $mq + r(2m + 1) + 2m = 2mt + r + m \in [2mt + m, 2mt + 2m - 1]$ (since $2mt = 2m(m + 1 + r) = mq + (2r + 1)m$).
   - For $j \le r - 1$: $mq + j(2m + 1) + 2m \le mq + (r - 1)(2m + 1) + 2m = 2mt - m + r - 1 < 2mt$.
   - For $j \ge r + 1$: $mq + j(2m + 1) + m \ge mq + (r + 1)(2m + 1) + m = 2mt + 2m + r + 1 > 2mt + 2m - 1$.

   Therefore the $a$-positions inside $I_t$ are **precisely** $\{2mt + r,\, 2mt + r + m\}$, so $w_m[I_t] = (b^r a b^{m - 1 - r})^2$, which again has full period $m$.

Thus $w_m[x + m] = w_m[x]$ for every $x \in A_2$, so $S_2^{(m)} \in \mathit{TILERS}(w_m)$ with $|S_2^{(m)}| = m(2m + 1)$.

#### Step 3: Primitivity of $S_2^{(m)}$

Suppose for contradiction that $S_2^{(m)}$ admits a proper tiling period $C$ (support $C \subseteq A_2$, $\min(C) = 0$) with shift set $D \subseteq \mathbb{Z}_{\ge 0}$ ($\min(D) = 0$, $d := |D| \ge 2$) such that $A_2 = C + D$ (direct sum) and $S_2^{(m)}[c + \delta] = S_2^{(m)}[c]$ for all $c \in C, \delta \in D$.

1. **Letter-count divisibility:** From Step 2, $S_2^{(m)}$ contains exactly $1$ occurrence of $a$ in each block $t \in \{0, \dots, m - 1\} \cup \{m + 1, \dots, 2m\}$ and $0$ occurrences of $a$ in block $t = m$, so
   $$|S_2^{(m)}|_a = 2m, \qquad |S_2^{(m)}|_b = m(2m + 1) - 2m = m(2m - 1).$$
   Since every copy $C + \delta$ has identical counts of $a$ and $b$, $d$ divides both $2m$ and $m(2m - 1)$. Because $\gcd(2, 2m - 1) = 1$, we obtain
   $$d \mid \gcd\bigl(2m,\, m(2m - 1)\bigr) = m.$$

2. **First-gap dichotomy:** Let $s := \min\{i \ge 1 : i \notin C\}$. Because $C \subseteq A_2$ and $m \notin A_2$, we have $1 \le s \le m$.
   - **Case $1 \le s < m$:** Since $\{0, 1, \dots, s - 1\} \subseteq C$, every nonzero shift $\delta \in D \setminus \{0\}$ satisfies $\delta \ge s$ (otherwise $\delta = 0 + \delta \in C \cap (C + \delta)$). Because $s \in A_2 \setminus C$, covering $s$ as $c + \delta = s$ ($c \in C, \delta \in D \setminus \{0\}$) forces $c = 0$ and $\delta = s \in D$. Therefore
     $$S_2^{(m)}[s] = S_2^{(m)}[0 + s] = S_2^{(m)}[0] = a.$$
     Yet block $0$ of $S_2^{(m)}$ is $b^0 a b^{m-1} = a b^{m-1}$, so $S_2^{(m)}[s] = b$ for every $1 \le s \le m - 1$ — contradiction.
   - **Case $s = m$:** Then $\{0, 1, \dots, m - 1\} \subseteq C$. For every shift $\delta \in D$, the translate $\{0, 1, \dots, m - 1\} + \delta$ is a contiguous run of $m$ integers contained in $A_2 = \biguplus_{t=0}^{2m} (2mt + \{0, \dots, m - 1\})$. Every maximal contiguous run of $A_2$ has length $m$ and starts at a multiple of $2m$, so $\delta \in 2m\mathbb{Z}$ for every $\delta \in D$.
     Consequently, for any $x \in A_2$ with $x \equiv 0 \pmod{2m}$, its unique representation $x = c + \delta$ ($c \in C, \delta \in D$) satisfies $c = x - \delta \equiv 0 \pmod{2m}$. Thus the direct sum $A_2 = C + D$ restricts to a direct sum
     $$\{0, 2m, 4m, \dots, 4m^2\} = (C \cap 2m\mathbb{Z}) + D,$$
     whence $d = |D|$ divides $|\{0, 2m, 4m, \dots, 4m^2\}| = 2m + 1$. Since $d \mid m$ and $\gcd(m, 2m + 1) = 1$, this forces $d = 1$, contradicting $d \ge 2$.

Therefore $S_2^{(m)}$ has no proper tiling period: $S_2^{(m)}$ is **primitive**. Since $|S_1^{(m)}| = 4m + 2 < m(2m + 1) = |S_2^{(m)}|$ for every $m \ge 3$ (with ratio $|S_2^{(m)}| / |S_1^{(m)}| = m / 2$), $S_2^{(m)}$ is not minimal-size. This proves Theorem 1. $\blacksquare$

---

## 3. Exact Length-Minimality: $n = 42$ Over Every Alphabet

**Theorem 2.** *For every integer $1 \le n \le 41$ and every finite word $w$ of length $n$ over any alphabet $\Sigma$, every primitive tiling period of $w$ is a minimal-size tiling period of $w$. Thus $w_3 \in \{a, b\}^{42}$ achieves the exact minimum length $n = 42$ of any counterexample to Question 3 over any alphabet.*

*Proof.* Let $n \ge 1$ and let $w$ be a word of length $n$ over an arbitrary alphabet $\Sigma$. Suppose $w$ admits a minimal-size tiling period $S_1$ (support $A_1$, shift set $B_1$) and a primitive tiling period $S_2$ (support $A_2$, shift set $B_2$) with $|A_1| < |A_2|$.

1. **Exact characterization of valid supports:** A subset $A \subseteq \{0, \dots, n - 1\}$ ($0 \in A$) is the support of a tiling period of $\{0, \dots, n - 1\}$ iff there exists $B \subseteq \{0, \dots, n - 1\}$ ($0 \in B$) with $A + B = \{0, \dots, n - 1\}$ (direct sum), equivalently iff the $\{0, 1\}$-polynomials $P_A(x) = \sum_{a \in A} x^a$ and $P_B(x) = \sum_{b \in B} x^b$ satisfy
   $$P_A(x) P_B(x) = 1 + x + \dots + x^{n - 1} = \prod_{\substack{d \mid n \\ d > 1}} \Phi_d(x)$$
   in $\mathbb{Z}[x]$. Because $\mathbb{Z}[x]$ is a unique factorization domain and the cyclotomic polynomials $\Phi_d(x)$ are irreducible and monic with constant term $\pm 1$ (and $P_A(0) = P_B(0) = 1$), $P_A(x)$ and $P_B(x)$ are uniquely determined complementary products of subsets of $\{\Phi_d(x) : d \mid n,\, d > 1\}$ (agreeing 1-for-1 with the $L(n)$ hierarchical multi-period supports of Theorem 4, p. 245, and Corollary 2, p. 246). Moreover, for any support $A$, every direct-sum factorization $A = C + D$ ($0 \in C, D$) corresponds to a complementary $\{0, 1\}$-factorization $P_C(x) P_D(x) = P_A(x)$ formed by partitioning the cyclotomic factors of $P_A(x)$.
2. **Reduction to the finest compatible word $w^*$:** Given any ordered pair of supports $(A_1, A_2)$ of $\{0, \dots, n - 1\}$ with $|A_1| < |A_2|$ (and unique shift sets $B_1, B_2$), let $\sim$ be the equivalence relation on $\{0, \dots, n - 1\}$ generated by $a_1 \sim a_1 + b_1$ ($a_1 \in A_1, b_1 \in B_1$) and $a_2 \sim a_2 + b_2$ ($a_2 \in A_2, b_2 \in B_2$), and let $w^*$ be the canonical word mapping each position $i$ to its $\sim$-equivalence class. Any word $w$ admitting both $A_1$ and $A_2$ as tiling supports factors through $w^*$ via a letter-identification map $w[i] = \phi(w^*[i])$. If $A_2$ admits a proper tiling period $(C, D)$ on $w^*$ (so $w^*[c + \delta] = w^*[c]$ for all $c \in C, \delta \in D$), then applying $\phi$ yields $w[c + \delta] = w[c]$ for all $c \in C, \delta \in D$, so $(C, D)$ is also a proper tiling period of $A_2$ on $w$. Contrapositively, a counterexample of length $n$ exists over some alphabet iff there exists a pair $(A_1, A_2)$ with $|A_1| < |A_2|$ such that $A_2$ is primitive on $w^*$.
3. **Exhaustive exact check for $1 \le n \le 41$:** [verify.py](verify.py) (Suite 3) enumerates all cyclotomic $\{0, 1\}$-supports of $\{0, \dots, n - 1\}$ (using purely integer monic polynomial multiplication and subtraction, independently cross-checked against all Theorem 4 hierarchical multi-period chains and Corollary 2's $L(n)$) for every $1 \le n \le 42$, constructs $w^*$ for every ordered pair of tiling supports $(A_1, A_2)$ with $|A_1| < |A_2|$, and tests whether $A_2$ has a proper sub-tiler on $w^*$. For every $1 \le n \le 41$ (all $3,881$ ordered pairs $(A_1, A_2)$ with $|A_1| < |A_2|$), every such $A_2$ admits an explicit verified proper sub-tiler $(C, D)$ on $w^*$. The very first length with a primitive non-minimal $A_2$ is $n = 42$ (with $|A_1| = 14, |A_2| = 21$). $\blacksquare$

---

## 4. Verification Summary

[verify.py](verify.py) (pure integer stdlib arithmetic, strict import allowlist `{"ast", "itertools", "pathlib"}`, zero floats/rationals/division/exponentiation) independently verifies:
1. **Suite 1 ($n = 42$ binary witness $w_3$):** Checks exact disjointness and letter-matching of $S_1^{(3)}$ (size $14$, $D_1 = \{0, 7, 14\}$) and $S_2^{(3)}$ (size $21$, $D_2 = \{0, 3\}$); checks all $L(42) = 26$ tiling supports of $\{0, \dots, 41\}$ confirming $\mathit{TILERS}(w_3) = \{w_3, S_1^{(3)}, S_2^{(3)}\}$; and directly checks primitivity of $S_1^{(3)}$ and $S_2^{(3)}$ over all subset decompositions $A = C + D$ (independent of cyclotomic/multi-period theory).
2. **Suite 2 (Infinite family $w_m$, $m = 3, \dots, 12$, lengths $42$ to $600$):** Verifies palindromicity, exact letter counts $|w_m|_a = 4m$, $|w_m|_b = 2m(2m - 1)$, $|S_2^{(m)}|_a = 2m$, $|S_2^{(m)}|_b = m(2m - 1)$, exact tiling validity of $S_1^{(m)}$ and $S_2^{(m)}$, exact minimality of $|S_1^{(m)}| = 4m + 2$ across all embedded multi-period chains in the complete multi-period DAG of $w_m$, and primitivity of both $S_1^{(m)}$ and $S_2^{(m)}$.
3. **Suite 3 (Exact minimality $1 \le n \le 42$):** Computes all monic cyclotomic $\{0, 1\}$-supports of $\{0, \dots, n - 1\}$ using only integer `+`, `-`, `*`, verifies exact set equality with Theorem 4 hierarchical multi-period supports and exact count equality with Corollary 2's $L(n)$ for all $1 \le n \le 42$, and verifies an explicit proper sub-tiler $(C, D)$ of $A_2$ on $w^*$ for every single ordered pair $(A_1, A_2)$ with $|A_1| < |A_2|$ across all $1 \le n \le 41$ (`0` counterexamples for $n \le 41$, first counterexample at $n = 42$).

## Scope and Non-Claims

- Refutes Question 3 of Section 7 (p. 248) of Karhumäki, Lifshits, and Rytter (*DMTCS* **12:2**, 2010), proves unbounded size ratio $|S_{\mathrm{prim}}| / |S_{\mathrm{min}}| \to \infty$ over $\{a, b\}$, and establishes exact minimum length $n = 42$ over any alphabet.
- Does not resolve Questions 1 or 2 of Section 7 or the Section 1 word-equation conjecture.
- Internal proof and exact integer verification in [verify.py](verify.py) are not external peer review or a Lean 4 formalization.

# Exact Optimal Bounds for Proximity Inversion Functions on Finite Intervals and $\mathbb{N}$

**Target:** `targets/lucier-cs0409023-proximity-inversion/`
**Primary Source:** Brendan Lucier, *"Proximity Inversion Functions on the Non-Negative Integers"*, `arXiv:cs/0409023v2` (`cs.DM`, Oct 25, 2004), §1 (p. 2), §5 (p. 18), & §6 (pp. 18–19); originating in D. G. Fon-Der-Flaass, *"Real-valued Frequency Assignment"*, `LSE-CDAM-98-12` (May 1998).
**Verdict:** **PROVED (`TRUE`)** — complete, self-contained proof of (1) the exact Fibonacci staircase $M(N)$ for every positive integer $N$, (2) Lucier's Conjecture 1 (with the standard Fibonacci indexing correction $|T| = F_{2n+2}$), and (3) Lucier's main open problem $M(\infty) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$.

---

## 1. Definitions, Indexing Note, and Main Theorem

Let $\mathbb{N} = \{0, 1, 2, \dots\}$. For a nonempty set $T \subseteq \mathbb{N}$, a function $f : T \to \mathbb{R}_{\ge 0}$ is a **proximity inversion function** (valid on $T$) if
$$|f(a) - f(b)| \;\ge\; \frac{1}{|a - b|} \qquad \text{for all distinct } a, b \in T.$$
For each integer $N \ge 1$ and for $\mathbb{N}$, define
$$M(N) := \inf\left\{\max_{a \in \{0, \dots, N-1\}} f(a) \;:\; f : \{0, \dots, N-1\} \to \mathbb{R}_{\ge 0} \text{ valid}\right\},$$
$$M(\infty) := \inf\left\{\sup_{a \in \mathbb{N}} f(a) \;:\; f : \mathbb{N} \to \mathbb{R}_{\ge 0} \text{ valid}\right\}.$$
By translation invariance of $|a - b|$, replacing $\{0, \dots, N-1\}$ with any $N$ consecutive integers $\{r, \dots, r + N - 1\}$ yields the same infimum $M(N)$. Moreover, $M(N)$ is nondecreasing in $N$, and $M(N) \le M(\infty)$ for all $N \ge 1$.

Let $(F_r)_{r \ge 0}$ be the standard Fibonacci sequence:
$$F_0 = 0, \quad F_1 = 1, \quad F_{r+1} = F_r + F_{r-1} \quad (r \ge 1),$$
so $(F_0, F_1, F_2, F_3, F_4, F_5, F_6, F_7, F_8, \dots) = (0, 1, 1, 2, 3, 5, 8, 13, 21, \dots)$, matching `bl120904.tex` L57 and L122. Put $u_i := F_{2i}$ for $i \ge 1$ ($u_1 = 1, u_2 = 3, u_3 = 8, u_4 = 21, \dots$). For every integer $k \ge 3$, define the rational staircase value $S_k$ by
$$S_{2m+1} := 1 + \sum_{i=1}^{m-1} \frac{1}{F_{2i}} \qquad (m \ge 1), \qquad S_{2m+2} := S_{2m+1} + \frac{1}{F_{2m+1}} \qquad (m \ge 1),$$
with the empty sum $\sum_{i=1}^0 = 0$. The first several values are
$$S_3 = 1, \quad S_4 = \frac{3}{2}, \quad S_5 = 2, \quad S_6 = \frac{11}{5}, \quad S_7 = \frac{7}{3}, \quad S_8 = \frac{94}{39}, \quad S_9 = \frac{59}{24}, \quad S_{10} = \frac{1015}{408}.$$

> **Indexing note on Lucier's Conjecture 1 (`bl120904.tex` L722–728):**
> Lucier states Conjecture 1 for $n > 1$ with target bound $S_{2n+2} = 1 + \left(\sum_{i=1}^{n-1} \frac{1}{F_{2i}}\right) + \frac{1}{F_{2n+1}}$ and writes $T = \{1, 2, \dots, F_{2n}\}$. Under Lucier's own indexing $F_0 = 0, F_1 = 1, F_2 = 1, F_4 = 3, F_6 = 8, F_8 = 21$ (`bl120904.tex` L57), writing $F_{2n}$ is an off-by-2 indexing slip for **$F_{2n+2}$**: for $n = 2$, $S_6 = \frac{11}{5}$ is the exact minimum for $|T| = 8 = F_6$ (whereas $M(F_4) = M(3) = \frac{3}{2}$); for $n = 3$, $S_8 = \frac{94}{39}$ is the exact minimum for $|T| = 21 = F_8$ (whereas $M(F_6) = M(8) = \frac{11}{5}$). Theorem 1.1 below settles both the corrected Conjecture 1 ($|T| = F_{2n+2}$) — in fact, the exact value of $M(N)$ for **every** integer $N \ge 1$ — and Lucier's main optimality problem for $M(\infty)$, which is unaffected by the finite indexing slip.

### Theorem 1.1 (Full Fibonacci Staircase & Exact Optimality)

1. **$M(1) = 0$, and for every integer $k \ge 3$ and every integer $N$ with $F_k \le N \le F_{k+1} - 1$,**
   $$M(N) \;=\; S_k,$$
   with the minimum attained by an explicit rational proximity inversion function. In particular:
   - *(Corrected Conjecture 1)* For every integer $n \ge 2$,
     $$M(F_{2n+2}) \;=\; 1 + \left(\sum_{i=1}^{n-1} \frac{1}{F_{2i}}\right) + \frac{1}{F_{2n+1}}.$$
   - *(Odd Fibonacci exact values)* For every integer $n \ge 1$,
     $$M(F_{2n+1}) \;=\; 1 + \sum_{i=1}^{n-1} \frac{1}{F_{2i}}.$$
2. *(Main Optimality Open Problem)*
   $$M(\infty) \;=\; \inf_{f : \mathbb{N} \to \mathbb{R}_{\ge 0}} \sup_{a \in \mathbb{N}} f(a) \;=\; 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}.$$

### Proof Architecture

The proof is completely self-contained (requiring no external theorems or unverified claims from `arXiv:cs/0409023v2`; in Section 4 we also fix minor gaps/typos in Lucier's original verification of $f_{\mathrm{Lucier}}$, such as Table 1 line 462 where `1 1^p 2 1^q 0 w -> 2 1^p 1 1^q 1 w` produces an invalid representation whenever `w` begins with `1^* 2`).

- **Section 2** collects all Fibonacci identities and two 2-line telescoping reciprocal bounds.
- **Section 3** proves the **lower bound** $M(F_k) \ge S_k$ for all $k \ge 3$ (and hence $M(\infty) \ge 1 + \sum_{n=1}^{\infty} 1/F_{2n}$) by elementary strong induction using an **Intersection-Pinning Lemma** (Lemma 3.1) on the bottom and top value bands, base cases $k \in \{3, 4, 5, 6\}$ (Lemma 3.2), and two uniform inductive steps $k = 2m+1$ (Lemma 3.3) and $k = 2m+2$ (Lemma 3.4) for all $m \ge 3$.
- **Section 4** gives a self-contained proof of the even-Fibonacci numeration system (Lemma 4.1), reverse-lex ordering of $f_{\mathrm{Lucier}}$ (Lemma 4.2), its sharp first and second maxima on $[0, F_{2n+1}-1]$ (Lemma 4.3), a **Unified Cross-Piece Lemma** (Lemma 4.4), and validity of $f_{\mathrm{Lucier}}$ on all of $\mathbb{N}$ (Theorem 4.5).
- **Section 5** proves the **upper bounds** via explicit 2-piece and 3-piece shifted constructions $g_n$ on $\{0, \dots, F_{2n+2}-1\}$ (Theorem 5.1, attaining $S_{2n+2}$ on $F_{2n+2}$ points and $S_{2n+1}$ on $F_{2n+2} - 1$ points) and $G_n$ on $\{1, \dots, F_{2n+3}-1\}$ (Theorem 5.2, attaining $S_{2n+2}$ on $F_{2n+3} - 1$ points), completing Theorem 1.1.

---

## 2. Fibonacci Identities and Telescoping Bounds

### Lemma 2.1 (Basic Fibonacci Identities)

The Fibonacci sequence satisfies:
- **(F0) Even-index recurrence and telescoping sum:** For all $i \ge 1$, $F_{2i+2} = 3 F_{2i} - F_{2i-2}$. For all $1 \le k \le m$,
  $$\sum_{i=k}^{m} F_{2i} = F_{2m+1} - F_{2k-1}.$$
- **(F1) Cassini's identity:** For all $r \ge 1$, $F_r^2 - F_{r-1} F_{r+1} = (-1)^{r-1}$. In particular, for all $n \ge 0$,
  $$F_{2n+1}^2 - F_{2n} F_{2n+2} = 1, \qquad F_{2n}^2 - F_{2n-1} F_{2n+1} = -1 \quad (n \ge 1).$$
- **(F2) Adjacent d'Ocagne identity:** For all $r \ge 0$, $F_r F_{r+3} - F_{r+1} F_{r+2} = (-1)^{r+1}$. In particular, for every odd index $r = 2j - 1 \ge 1$,
  $$F_{2j-1} F_{2j+2} - F_{2j} F_{2j+1} = 1.$$
- **(F3) Catalan's identity (step 2):** For all $i \ge 1$, $F_{2i}^2 - F_{2i-2} F_{2i+2} = 1$.
- **(F4) Step-4 identity:** For all $j \ge 2$, $F_{2j-3} F_{2j+1} - F_{2j-2} F_{2j} = 2$.
- **(F5) Step-5 identity:** For all $n \ge 1$, $F_{2n-1} F_{2n+4} - F_{2n+1} F_{2n+2} = 2$.

*Proof.*
- **(F0):** $F_{2i+2} = F_{2i+1} + F_{2i} = 2 F_{2i} + F_{2i-1} = 2 F_{2i} + (F_{2i} - F_{2i-2}) = 3 F_{2i} - F_{2i-2}$. Summing $F_{2i} = F_{2i+1} - F_{2i-1}$ over $i = k, \dots, m$ telescopes to $F_{2m+1} - F_{2k-1}$.
- **(F1):** Let $Q = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$. By induction on $r \ge 1$, $Q^r = \begin{pmatrix} F_{r+1} & F_r \\ F_r & F_{r-1} \end{pmatrix}$; taking determinants gives $F_{r+1} F_{r-1} - F_r^2 = (-1)^r$.
- **(F2):** $F_r F_{r+3} - F_{r+1} F_{r+2} = F_r(F_{r+2} + F_{r+1}) - F_{r+1}(F_{r+1} + F_r) = F_r F_{r+2} - F_{r+1}^2 = (-1)^{r+1}$ by (F1).
- **(F3):** $F_{2i-2} F_{2i+2} = (F_{2i} - F_{2i-1})(F_{2i} + F_{2i+1}) = F_{2i}^2 + F_{2i}(F_{2i+1} - F_{2i-1}) - F_{2i-1} F_{2i+1} = 2 F_{2i}^2 - F_{2i-1} F_{2i+1} = F_{2i}^2 - (F_{2i-1} F_{2i+1} - F_{2i}^2) = F_{2i}^2 - 1$ by (F1).
- **(F4):** By (F2) (with $r = 2j-3$) and (F1) (with $r = 2j-1$),
  $$F_{2j-3} F_{2j+1} = F_{2j-3}(F_{2j} + F_{2j-1}) = (F_{2j-2} F_{2j-1} + 1) + F_{2j-3} F_{2j-1} = F_{2j-1}^2 + 1 = F_{2j-2} F_{2j} + 2.$$
- **(F5):** By (F2) (with $r = 2n-1$),
  $$F_{2n-1} F_{2n+4} = F_{2n-1}(2 F_{2n+2} + F_{2n+1}) = 2(F_{2n} F_{2n+1} + 1) + F_{2n-1} F_{2n+1} = F_{2n+1}(2 F_{2n} + F_{2n-1}) + 2 = F_{2n+1} F_{2n+2} + 2. \qquad \square$$

### Lemma 2.2 (Telescoping Reciprocal Bounds and Staircase Differences)

1. **(T1) Upper telescoping:** For all integers $1 \le k < m$,
   $$\frac{1}{F_{2k+2}} + \sum_{i=k+1}^{m} \frac{1}{F_{2i}} + \frac{1}{F_{2m}} - \frac{1}{F_{2m+2}} \;<\; \frac{1}{F_{2k}},$$
   and consequently
   $$\frac{1}{F_{2k+2}} + \sum_{i=k+1}^{m} \frac{1}{F_{2i}} + \frac{1}{F_{2m+1}} \;<\; \frac{1}{F_{2k}}.$$
2. **(T2) Lower telescoping:** For all integers $1 \le k \le m$,
   $$\left(\sum_{j=k}^{m} \frac{1}{F_{2j}}\right) + \frac{1}{F_{2m+1}} - \frac{1}{F_{2k-1}} \;=\; \sum_{j=k}^{m} \frac{1}{F_{2j-1} F_{2j} F_{2j+1}} \;>\; 0.$$
3. **(T3) Step differences of $S_k$:** For every $m \ge 1$, $S_{2m+2} - S_{2m+1} = \frac{1}{F_{2m+1}}$. For every $m \ge 2$,
   $$S_{2m+1} - S_{2m} \;=\; \frac{1}{F_{2m-2}} - \frac{1}{F_{2m-1}} \;=\; \frac{F_{2m-3}}{F_{2m-2} F_{2m-1}} \;=\; \frac{1}{F_{2m}} + \frac{1}{F_{2m-2} F_{2m-1} F_{2m}} \;=\; \frac{1}{F_{2m} - \frac{1}{F_{2m-3}}}.$$

*Proof.*
1. For each $i \ge 2$, (F0) and (F3) give
   $$\frac{1}{F_{2i-2}} + \frac{1}{F_{2i+2}} = \frac{F_{2i+2} + F_{2i-2}}{F_{2i-2} F_{2i+2}} = \frac{3 F_{2i}}{F_{2i}^2 - 1} > \frac{3}{F_{2i}},$$
   i.e., $\frac{1}{F_{2i}} < \left(\frac{1}{F_{2i-2}} - \frac{1}{F_{2i}}\right) - \left(\frac{1}{F_{2i}} - \frac{1}{F_{2i+2}}\right)$. Summing from $i = k + 1$ to $m$ telescopes to
   $$\sum_{i=k+1}^{m} \frac{1}{F_{2i}} < \left(\frac{1}{F_{2k}} - \frac{1}{F_{2k+2}}\right) - \left(\frac{1}{F_{2m}} - \frac{1}{F_{2m+2}}\right),$$
   yielding the first inequality. For the second, (F1) gives
   $$\frac{1}{F_{2m}} - \frac{1}{F_{2m+2}} = \frac{F_{2m+1}}{F_{2m} F_{2m+2}} = \frac{F_{2m+1}}{F_{2m+1}^2 - 1} > \frac{1}{F_{2m+1}}.$$
2. For each $j \ge 1$, (F2) yields
   $$\frac{1}{F_{2j}} + \frac{1}{F_{2j+1}} - \frac{1}{F_{2j-1}} = \frac{F_{2j+2}}{F_{2j} F_{2j+1}} - \frac{1}{F_{2j-1}} = \frac{F_{2j-1} F_{2j+2} - F_{2j} F_{2j+1}}{F_{2j-1} F_{2j} F_{2j+1}} = \frac{1}{F_{2j-1} F_{2j} F_{2j+1}}.$$
   Summing from $j = k$ to $m$ telescopes $\sum_{j=k}^m \left(\frac{1}{F_{2j+1}} - \frac{1}{F_{2j-1}}\right) = \frac{1}{F_{2m+1}} - \frac{1}{F_{2k-1}}$.
3. The first equality is immediate from the definition. For $m \ge 2$, $S_{2m+1} - S_{2m} = \left(S_{2m-1} + \frac{1}{F_{2m-2}}\right) - \left(S_{2m-1} + \frac{1}{F_{2m-1}}\right) = \frac{F_{2m-3}}{F_{2m-2} F_{2m-1}}$. By (F2) with $r = 2m - 3$, $F_{2m-2} F_{2m-1} = F_{2m-3} F_{2m} - 1$, so
   $$\frac{F_{2m-3}}{F_{2m-2} F_{2m-1}} = \frac{F_{2m-3} F_{2m}}{F_{2m-2} F_{2m-1} F_{2m}} = \frac{F_{2m-2} F_{2m-1} + 1}{F_{2m-2} F_{2m-1} F_{2m}} = \frac{1}{F_{2m}} + \frac{1}{F_{2m-2} F_{2m-1} F_{2m}},$$
   and dividing numerator and denominator of $\frac{F_{2m-3}}{F_{2m-3} F_{2m} - 1}$ by $F_{2m-3}$ gives $\frac{1}{F_{2m} - 1/F_{2m-3}}$. $\square$

---

## 3. Proof of the Lower Bound: $M(F_k) \ge S_k$ for All $k \ge 3$

### Lemma 3.1 (Intersection-Pinning Lemma)

Let $N \ge 2$ and $\alpha > 0$ satisfy $M(N) \ge \alpha$, let $1 \le K < N$, and let $f : T \to [0, M]$ be a valid proximity inversion function on $T = \{0, 1, \dots, N + K - 1\}$. Define the bottom and top bands
$$L := \{x \in T : f(x) \le M - \alpha\}, \qquad H := \{x \in T : f(x) \ge \alpha\}.$$
Then:
1. Every contiguous $N$-block $B = \{r, r+1, \dots, r+N-1\} \subseteq T$ intersects both $L$ and $H$.
2. **(Strict pinning)** If $M - \alpha < \frac{1}{N}$, then $|L| = |H| = 1$, and writing $L = \{x_L\}, H = \{x_H\}$ we have $x_L, x_H \in \{K, \dots, N - 1\}$.
3. **(Relaxed pinning)** If $M - \alpha < \frac{1}{N - 1}$, then $|L|, |H| \in \{1, 2\}$. Moreover:
   - if $|H| = 1$, then $H = \{x_H\}$ with $x_H \in \{K, \dots, N - 1\}$;
   - if $|H| = 2$, then $H = \{h_1, h_2\}$ with $0 \le h_1 \le K - 1$ and $h_2 = h_1 + N$;
   and the exact same dichotomy holds for $L$.

*Proof.*
1. For any contiguous $N$-block $B \subseteq T$, the shifted function $x \mapsto f(x) - \min_B f$ is valid on $B$ and takes values in $[0, \max_B f - \min_B f]$, so $\max_B f - \min_B f \ge M(N) \ge \alpha$. Since $\min_B f \ge 0$, we get $\max_B f \ge \alpha$, so $B \cap H \neq \emptyset$. Since $\max_B f \le M$, we get $\min_B f \le M - \alpha$, so $B \cap L \neq \emptyset$. Note also $M \ge M(N + K) \ge M(N) \ge \alpha$.
2. Suppose $M - \alpha < \frac{1}{N}$. Any two distinct $x, y \in H$ lie in $[\alpha, M]$, so $|f(x) - f(y)| \le M - \alpha < \frac{1}{N}$, forcing $|x - y| \ge N + 1$. If $|H| \ge 2$ and $x_1 < x_2$ are consecutive elements of $H$, then $x_2 - x_1 \ge N + 1$, so the contiguous $N$-block $\{x_1 + 1, \dots, x_1 + N\} \subseteq T$ is disjoint from $H$, contradicting (1). Hence $|H| = 1$. Since $H$ intersects both $\{0, \dots, N - 1\}$ and $\{K, \dots, N + K - 1\}$, its unique element $x_H$ lies in $\{K, \dots, N - 1\}$. The identical argument applies to $L \subseteq [0, M - \alpha]$ (or via $M - f$).
3. Suppose $M - \alpha < \frac{1}{N - 1}$. Any two distinct $x, y \in H$ satisfy $|f(x) - f(y)| \le M - \alpha < \frac{1}{N - 1}$, forcing $|x - y| \ge N$. As in (2), no two consecutive elements of $H$ can differ by $\ge N + 1$ (else an $N$-block strictly between them avoids $H$). Therefore consecutive elements of $H$ differ by **exactly** $N$. Because $|T| = N + K < 2N$, $T$ cannot contain three elements at spacing $N$ (as $h_1 + 2N \ge 2N > N + K - 1$). Thus $|H| \in \{1, 2\}$. If $|H| = 1$, intersecting $\{0, \dots, N-1\}$ and $\{K, \dots, N+K-1\}$ forces $x_H \in \{K, \dots, N-1\}$. If $|H| = 2$, writing $H = \{h_1, h_2\}$ with $h_1 < h_2$ gives $h_2 = h_1 + N$; since $0 \le h_1$ and $h_1 + N \le N + K - 1$, we have $0 \le h_1 \le K - 1$. The identical argument applies to $L$. $\square$

### Lemma 3.2 (Base Cases $k = 3, 4, 5, 6$)

$$M(F_3) = M(2) \ge 1 = S_3, \qquad M(F_4) = M(3) \ge \frac{3}{2} = S_4, \qquad M(F_5) = M(5) \ge 2 = S_5, \qquad M(F_6) = M(8) \ge \frac{11}{5} = S_6.$$

*Proof.*
- **$k = 3$ ($N = 2$):** For any valid $f : \{0, 1\} \to \mathbb{R}_{\ge 0}$, $\max(f(0), f(1)) \ge |f(1) - f(0)| \ge 1$.
- **$k = 4$ ($N = 3$):** For any valid $f : \{0, 1, 2\} \to \mathbb{R}_{\ge 0}$, order $\{0, 1, 2\} = \{a_0, a_1, a_2\}$ so that $f(a_0) < f(a_1) < f(a_2)$. The distances $|a_1 - a_0|, |a_2 - a_1| \in \{1, 2\}$ cannot both equal $2$ (the only distance-$2$ pair in $\{0, 1, 2\}$ is $\{0, 2\}$), so at least one equals $1$. Hence
  $$f(a_2) \ge (f(a_2) - f(a_1)) + (f(a_1) - f(a_0)) \ge 1 + \frac{1}{2} = \frac{3}{2}.$$
- **$k = 5$ ($N = 5$):** Suppose for contradiction that $f : \{0, 1, 2, 3, 4\} \to [0, M]$ is valid with $M < 2$. Set $A := \{x : f(x) < 1\}$ and $B := \{x : f(x) \ge 1\}$. Both $[0, 1)$ and $[1, M]$ have diameter $< 1$, so no two adjacent integers belong to the same set; hence $\{A, B\} = \{\{1, 3\}, \{0, 2, 4\}\}$. If $A = \{0, 2, 4\}$ and $B = \{1, 3\}$, replace $f$ by the valid function $\tilde{f}(x) := M - f(x) \in [0, M]$: every $x \in B$ satisfies $\tilde{f}(x) \le M - 1 < 1$, so $\{1, 3\} \subseteq \tilde{A} := \{x : \tilde{f}(x) < 1\}$, and since $\tilde{A}$ contains no adjacent integers, we must have $\tilde{A} = \{1, 3\}$ and $\tilde{B} = \{0, 2, 4\}$. Thus, without loss of generality, $A = \{1, 3\}$ and $B = \{0, 2, 4\}$. Since $|3 - 1| = 2$, $\max(f(1), f(3)) \ge \frac{1}{2}$; reversing the domain ($x \mapsto 4 - x$) if necessary, we may assume $f(3) \ge \frac{1}{2}$. Because $f(3) < 1 \le f(2), f(4)$ and $|2 - 3| = |4 - 3| = 1$, we obtain $f(2), f(4) \ge f(3) + 1 \ge \frac{3}{2}$. Since $|4 - 2| = 2$, $\max(f(2), f(4)) \ge \min(f(2), f(4)) + \frac{1}{2} \ge 2 > M$, contradiction.
- **$k = 6$ ($N = 8$):** Suppose for contradiction that $f : \{0, \dots, 7\} \to [0, M]$ is valid with $M < \frac{11}{5}$. Applying Lemma 3.1(2) with $N = 5, K = 3, \alpha = 2$ (as $M - 2 < \frac{1}{5} = \frac{1}{N}$), we obtain $L = \{x_L\}$ and $H = \{x_H\}$ with $x_L, x_H \in \{3, 4\}$. Since $M - 2 < \frac{1}{5} < 2$, $L \cap H = \emptyset$, so $\{x_L, x_H\} = \{3, 4\}$. Reversing the domain ($x \mapsto 7 - x$) if necessary, assume $x_L = 3$ and $x_H = 4$. Then $0, 1, 2 \notin L \cup H$, so $f(3) \le M - 2 < f(x) < 2$ for each $x \in \{0, 1, 2\}$. Now:
  1. $f(2) > f(3) \ge 0$ and $|2 - 3| = 1 \implies f(2) \ge 1$.
  2. $f(1) < 2 \le f(2) + 1$ and $|1 - 2| = 1 \implies f(1) \le f(2) - 1 < 1$.
  3. $f(0) > 0 > f(1) - 1$ and $|0 - 1| = 1 \implies f(0) \ge f(1) + 1$.
  4. $f(1) > f(3) \ge 0$ and $|1 - 3| = 2 \implies f(1) \ge \frac{1}{2}$.
  5. By (2), (3), and (4), both $f(2) \ge f(1) + 1 \ge \frac{3}{2}$ and $f(0) \ge f(1) + 1 \ge \frac{3}{2}$.
  Since $|0 - 2| = 2$, $\max(f(0), f(2)) \ge \min(f(0), f(2)) + \frac{1}{2} \ge 2$, contradicting $0, 2 \notin H$. $\square$

### Lemma 3.3 (Odd Inductive Step: $k = 2m + 1$ for All $m \ge 3$)

Let $m \ge 3$, and assume $M(F_{2m-1}) \ge S_{2m-1}$ and $M(F_{2m}) \ge S_{2m}$. Then $M(F_{2m+1}) \ge S_{2m+1}$.

*Proof.* Suppose for contradiction that $f : T \to [0, M]$ is valid on $T = \{0, \dots, F_{2m+1} - 1\}$ with $M < S_{2m+1}$. Since $m \ge 3$, we have $F_{2m-3} \ge F_3 = 2$. By Lemma 2.2(3),
$$M - S_{2m} \;<\; S_{2m+1} - S_{2m} \;=\; \frac{1}{F_{2m}} + \frac{1}{F_{2m-2} F_{2m-1} F_{2m}} \;=\; \frac{1}{F_{2m} - \frac{1}{F_{2m-3}}} \;<\; \frac{1}{F_{2m} - 1}.$$
Define $L := \{x \in T : f(x) \le M - S_{2m}\}$ and $H := \{x \in T : f(x) \ge S_{2m}\}$. Since $M - S_{2m} < \frac{1}{F_{2m}-1} < 1 < S_{2m}$, we have $L \cap H = \emptyset$. Applying Lemma 3.1(3) with $N = F_{2m}$, $K = F_{2m-1}$, and $\alpha = S_{2m}$ gives $|L|, |H| \in \{1, 2\}$.

**Claim 1:** $|H| \neq 2$.
*Proof of Claim 1.* Suppose $H = \{h_1, h_2\}$ with $0 \le h_1 \le F_{2m-1} - 1$ and $h_2 = h_1 + F_{2m}$. Reversing $T$ ($x \mapsto F_{2m+1} - 1 - x$, which preserves the structure $h_2' = h_1' + F_{2m}$ and exchanges the values at $h_1, h_2$), we may assume $f(h_1) < f(h_2)$. Since $|h_2 - h_1| = F_{2m}$ and $f(h_2) \le M$,
$$S_{2m} \;\le\; f(h_1) \;\le\; M - \frac{1}{F_{2m}} \;<\; S_{2m} + \frac{1}{F_{2m-2} F_{2m-1} F_{2m}}.$$
Consider the contiguous block of length $F_{2m-1}$
$$K_2 := \{h_2 - F_{2m-1}, \dots, h_2 - 1\} = \{h_1 + F_{2m-2}, \dots, h_1 + F_{2m} - 1\}.$$
Because $h_1 < h_1 + F_{2m-2}$ and $h_1 + F_{2m} - 1 = h_2 - 1 < h_2$, we have $K_2 \subseteq T \setminus H$. Let $z_2 \in K_2$ maximize $f$ on $K_2$. By $M(F_{2m-1}) \ge S_{2m-1}$ and $\min_{K_2} f \ge 0$, we have $S_{2m-1} \le f(z_2) < S_{2m}$. Now compare $z_2$ with both $h_1$ and $h_2$:
- Comparing with $h_1$: using $S_{2m} - S_{2m-1} = \frac{1}{F_{2m-1}}$ and $F_{2m-2} F_{2m} > F_{2m-1} - 1$ (since $F_{2m} > F_{2m-1}$ and $F_{2m-2} \ge F_4 = 3$),
  $$0 < f(h_1) - f(z_2) < \frac{1}{F_{2m-1}} + \frac{1}{F_{2m-2} F_{2m-1} F_{2m}} < \frac{1}{F_{2m-1}} + \frac{1}{(F_{2m-1} - 1) F_{2m-1}} = \frac{1}{F_{2m-1} - 1}.$$
  Since $z_2 > h_1$, this forces $z_2 - h_1 \ge F_{2m-1}$, i.e., $z_2 \ge h_1 + F_{2m-1}$.
- Comparing with $h_2$: using $S_{2m+1} - S_{2m-1} = \frac{1}{F_{2m-2}}$,
  $$0 < f(h_2) - f(z_2) \le M - S_{2m-1} < S_{2m+1} - S_{2m-1} = \frac{1}{F_{2m-2}}.$$
  Since $z_2 < h_2$, this forces $h_2 - z_2 \ge F_{2m-2} + 1$, i.e., $z_2 \le h_1 + F_{2m} - F_{2m-2} - 1 = h_1 + F_{2m-1} - 1$.

The two inequalities $h_1 + F_{2m-1} \le z_2 \le h_1 + F_{2m-1} - 1$ contradict each other, proving Claim 1.

**Claim 2:** $|L| \neq 2$.
*Proof of Claim 2.* Apply Claim 1 to the valid function $\tilde{f}(x) := M - f(x) \in [0, M]$, whose top band $\{x \in T : \tilde{f}(x) \ge S_{2m}\}$ equals $L$.

Thus $|L| = |H| = 1$. By Lemma 3.1(3), $L = \{x_L\}$ and $H = \{x_H\}$ with distinct $x_L, x_H \in \{F_{2m-1}, \dots, F_{2m} - 1\}$. Reversing $T$ if necessary, assume $x_L < x_H$. Consider the contiguous block of length $F_{2m-1}$
$$J_L := \{x_L - F_{2m-1}, \dots, x_L - 1\} \subseteq T \setminus (L \cup H).$$
Let $y_L \in J_L$ minimize $f$ on $J_L$ and $z_H \in J_L$ maximize $f$ on $J_L$. Because $J_L \cap H = \emptyset$ and $|J_L| = F_{2m-1}$, we have $f(z_H) < S_{2m}$ and $f(z_H) - f(y_L) \ge S_{2m-1}$, whence
$$f(y_L) \le f(z_H) - S_{2m-1} < S_{2m} - S_{2m-1} = \frac{1}{F_{2m-1}}.$$
Because $y_L \notin L$ and $x_L \in L$, we have $f(y_L) > M - S_{2m} \ge f(x_L) \ge 0$, so
$$0 < f(y_L) - f(x_L) \le f(y_L) < \frac{1}{F_{2m-1}},$$
contradicting $1 \le x_L - y_L \le F_{2m-1}$. $\square$

### Lemma 3.4 (Even Inductive Step: $k = 2m + 2$ for All $m \ge 3$)

Let $m \ge 3$, and assume $M(F_{2m}) \ge S_{2m}$ and $M(F_{2m+1}) \ge S_{2m+1}$. Then $M(F_{2m+2}) \ge S_{2m+2}$.

*Proof.* Suppose for contradiction that $f : T \to [0, M]$ is valid on $T = \{0, \dots, F_{2m+2} - 1\}$ with $M < S_{2m+2} = S_{2m+1} + \frac{1}{F_{2m+1}}$. Applying Lemma 3.1(2) with $N = F_{2m+1}$, $K = F_{2m}$, and $\alpha = S_{2m+1}$ (as $M - S_{2m+1} < \frac{1}{F_{2m+1}} = \frac{1}{N}$), we find $L = \{x_L\}$ and $H = \{x_H\}$ with $x_L, x_H \in \{F_{2m}, \dots, F_{2m+1} - 1\}$; since $M - S_{2m+1} < \frac{1}{F_{2m+1}} < S_{2m+1}$, $x_L \neq x_H$. Reversing $T$ if necessary, assume $x_L < x_H$.

Consider the contiguous block of length $F_{2m}$
$$J_L := \{x_L - F_{2m}, \dots, x_L - 1\} \subseteq T \setminus (L \cup H).$$
Let $y_L \in J_L$ minimize $f$ on $J_L$ and $z_H \in J_L$ maximize $f$ on $J_L$. Because $J_L \cap H = \emptyset$ and $|J_L| = F_{2m}$, we have $f(z_H) < S_{2m+1}$ and $f(z_H) - f(y_L) \ge S_{2m}$. Because $y_L \notin L$ and $x_L \in L$, we have $f(y_L) > M - S_{2m+1} \ge f(x_L) \ge 0$. Using Lemma 2.2(3) and $F_{2m-3} \ge F_3 = 2$ ($m \ge 3$),
$$0 < f(y_L) - f(x_L) \le f(y_L) \le f(z_H) - S_{2m} < S_{2m+1} - S_{2m} = \frac{1}{F_{2m} - \frac{1}{F_{2m-3}}} < \frac{1}{F_{2m} - 1}.$$
Since $1 \le x_L - y_L \le F_{2m}$, this forces $x_L - y_L = F_{2m}$, i.e., $y_L = x_L - F_{2m}$, and therefore
$$f(y_L) \;\ge\; f(x_L) + \frac{1}{F_{2m}} \;\ge\; \frac{1}{F_{2m}}.$$
Hence, by Lemma 2.2(3) ($S_{2m} + \frac{1}{F_{2m}} = S_{2m+1} - \frac{1}{F_{2m-2} F_{2m-1} F_{2m}}$),
$$f(z_H) \;\ge\; f(y_L) + S_{2m} \;\ge\; S_{2m} + \frac{1}{F_{2m}} \;=\; S_{2m+1} - \frac{1}{F_{2m-2} F_{2m-1} F_{2m}}.$$
Since $f(z_H) - f(y_L) \ge S_{2m} > 0$, we have $z_H \neq y_L = x_L - F_{2m}$, so $z_H \ge x_L - F_{2m} + 1 \ge 1$ (as $x_L \ge F_{2m}$). Combined with $z_H < x_L < x_H \le F_{2m+1} - 1$, this yields
$$1 \;\le\; x_H - z_H \;\le\; F_{2m+1} - 2.$$
On the other hand, since $z_H \notin H$ and $x_H \in H$, we have $f(x_H) > f(z_H)$ and $f(x_H) \le M < S_{2m+1} + \frac{1}{F_{2m+1}}$, so
$$0 \;<\; f(x_H) - f(z_H) \;<\; \frac{1}{F_{2m+1}} + \frac{1}{F_{2m-2} F_{2m-1} F_{2m}}.$$
Finally, for all $m \ge 3$ we have $F_{2m+1} = F_{2m} + F_{2m-1} < 2 F_{2m}$, $F_{2m+1} = 2 F_{2m-1} + F_{2m-2} < 3 F_{2m-1}$, and $F_{2m-2} \ge F_4 = 3$, whence
$$F_{2m+1}(F_{2m+1} - 2) \;<\; F_{2m+1}^2 \;<\; 6 F_{2m-1} F_{2m} \;\le\; 2 F_{2m-2} F_{2m-1} F_{2m}.$$
Dividing by $F_{2m+1}(F_{2m+1} - 2) F_{2m-2} F_{2m-1} F_{2m}$ gives
$$\frac{1}{F_{2m-2} F_{2m-1} F_{2m}} \;<\; \frac{2}{F_{2m+1}(F_{2m+1} - 2)} \;=\; \frac{1}{F_{2m+1} - 2} - \frac{1}{F_{2m+1}},$$
so $0 < f(x_H) - f(z_H) < \frac{1}{F_{2m+1} - 2}$, contradicting $1 \le x_H - z_H \le F_{2m+1} - 2$. $\square$

### Theorem 3.5 (Lower Bound for All $N$ and $\mathbb{N}$)

For every integer $k \ge 3$ and every $N \ge F_k$, $M(N) \ge M(F_k) \ge S_k$. Consequently,
$$M(\infty) \;\ge\; 1 + \sum_{i=1}^{\infty} \frac{1}{F_{2i}}.$$

*Proof.* By strong induction on $k \ge 3$: $k = 3, 4, 5, 6$ hold by Lemma 3.2; for $m \ge 3$, $k = 2m + 1$ follows from $2m - 1$ and $2m$ by Lemma 3.3, and $k = 2m + 2$ follows from $2m$ and $2m + 1$ by Lemma 3.4. Monotonicity gives $M(N) \ge M(F_k) \ge S_k$ for all $N \ge F_k$, and $M(\infty) \ge \lim_{m \to \infty} S_{2m+1} = 1 + \sum_{i=1}^{\infty} \frac{1}{F_{2i}}$. $\square$

---

## 4. Self-Contained Theory of $f_{\mathrm{Lucier}}$ and the Unified Cross-Piece Lemma

Recall $u_i = F_{2i}$ for $i \ge 1$. Call an eventually-zero sequence $d = (d_1, d_2, \dots) \in \{0, 1, 2\}^{\mathbb{N}}$ (or a finite prefix $(d_1, \dots, d_m) \in \{0, 1, 2\}^m$) **valid** if it contains no contiguous substring of the form $2 1^t 2$ ($t \ge 0$), i.e., whenever $i < j$ and $d_i = d_j = 2$, there exists $r$ with $i < r < j$ and $d_r = 0$.

### Lemma 4.1 (Even-Fibonacci Numeration System)

1. For every integer $m \ge 1$ and every valid string $(d_1, \dots, d_m) \in \{0, 1, 2\}^m$:
   - **(A)** $\sum_{i=1}^{m} d_i u_i \le F_{2m+2} - 1 = u_{m+1} - 1$;
   - **(B)** if $(d_1, \dots, d_m)$ does not end in a suffix of the form $2 1^*$ (i.e., $d_m \le 1$, and after the last $2$, if any, there is a $0$), then $\sum_{i=1}^{m} d_i u_i \le F_{2m+1} - 1$.
2. The map $d \mapsto \sum_{i=1}^{\infty} d_i u_i$ is a bijection from valid eventually-zero sequences to $\mathbb{N}$, whose inverse is the greedy algorithm (taking $d_i^a = \lfloor r / u_i \rfloor$, $r \leftarrow r \bmod u_i$, from the largest $i$ with $u_i \le a$ downwards).
3. **(Direct lexicographic order)** For distinct $a, b \in \mathbb{N}$, if $l = \max\{i \ge 1 : d_i^a \neq d_i^b\}$, then $a < b \iff d_l^a < d_l^b$.

*Proof.*
1. By induction on $m \ge 1$. For $m = 1$, $u_1 = 1$, $F_3 - 1 = 1$, $F_4 - 1 = 2$, so both (A) and (B) hold trivially. For $m \ge 2$:
   - If $d_m = 0$: by (A) at $m - 1$, the sum is $\le F_{2m} - 1 < F_{2m+1} - 1 < F_{2m+2} - 1$.
   - If $d_m = 1$: by (A) at $m - 1$, the sum is $\le F_{2m} + (F_{2m} - 1) = 2 F_{2m} - 1 < F_{2m+2} - 1$. If $(d_1, \dots, d_{m-1}, 1)$ does not end in $2 1^*$, neither does $(d_1, \dots, d_{m-1})$, so by (B) at $m - 1$ the sum is $\le F_{2m} + (F_{2m-1} - 1) = F_{2m+1} - 1$.
   - If $d_m = 2$: by validity, $(d_1, \dots, d_{m-1})$ cannot end in $2 1^*$, so by (B) at $m - 1$ the sum is $\le 2 F_{2m} + (F_{2m-1} - 1) = F_{2m+2} - 1$ (and (B) is vacuous).
2–3. **(Direct lex order, injectivity, and greedy surjectivity):** If $d^a, d^b$ are valid with $l = \max\{i : d_i^a \neq d_i^b\}$ and $d_l^a < d_l^b$, then by (A) at $l - 1$ (trivial for $l = 1$), $\sum_{i=1}^{l-1} d_i^a u_i \le u_l - 1 < u_l \le (d_l^b - d_l^a) u_l + \sum_{i=1}^{l-1} d_i^b u_i$, so $\sum d_i^a u_i < \sum d_i^b u_i$. This proves (3) and shows that the evaluation map is injective. For surjectivity and the greedy inverse in (2), we show by strong induction on $a \ge 0$ that the greedy digits of $a$ form a valid sequence summing to $a$. For $a = 0$ this is trivial. For $a \ge 1$, let $m \ge 1$ be maximal with $u_m \le a$, so $a < u_{m+1} = 2 u_m + F_{2m-1} \le 3 u_m$. Thus $d_m^a = \lfloor a / u_m \rfloor \in \{1, 2\}$, and $r := a - d_m^a u_m < u_m$ has valid greedy digits $(d_1^r, \dots, d_{m-1}^r)$ by induction. Appending $d_m^a$ could fail validity only if $d_m^a = 2$ and $(d_1^r, \dots, d_{m-1}^r)$ ends in $2 1^*$: say $d_j^r = 2$ and $d_{j+1}^r = \dots = d_{m-1}^r = 1$ for some $1 \le j \le m - 1$. Then by (F0),
   $$r \;\ge\; 2 u_j + \sum_{i=j+1}^{m-1} u_i \;=\; u_j + (F_{2m-1} - F_{2j-1}) \;=\; F_{2m-1} + F_{2j-2} \;\ge\; F_{2m-1},$$
   whence $a = 2 u_m + r \ge 2 F_{2m} + F_{2m-1} = F_{2m+2} = u_{m+1}$, contradicting $a < u_{m+1}$. Hence the greedy representation is valid, establishing the bijection. $\square$

For every $a \in \mathbb{N}$ with greedy digits $(d_i^a)_{i \ge 1}$, define $L(a) := \max(\{0\} \cup \{i \ge 1 : d_i^a > 0\})$ and **Lucier's function**
$$f(a) \;:=\; \sum_{i=1}^{\infty} \frac{d_i^a}{u_i} \;=\; \sum_{i=1}^{L(a)} \frac{d_i^a}{F_{2i}}.$$

### Lemma 4.2 (Reverse-Lex Ordering of $f$)

1. For every integer $l \ge 1$ and every valid eventually-zero sequence $d = (d_1, d_2, \dots)$ with $d_i = 0$ for all $i > m$ ($m > l$),
   $$\sum_{i=l+1}^{m} \frac{d_i}{u_i} \;\le\; \frac{1}{u_{l+1}} + \sum_{i=l+1}^{m} \frac{1}{u_i} \;<\; \frac{1}{u_l}.$$
2. For distinct $a, b \in \mathbb{N}$, if $l = \min\{i \ge 1 : d_i^a \neq d_i^b\}$, then $f(a) < f(b) \iff d_l^a < d_l^b$.

*Proof.*
1. Let $l < r_1 < r_2 < \dots < r_s \le m$ be all indices in $\{l+1, \dots, m\}$ with $d_{r_t} = 2$. If $s = 0$, then $d_i \le 1$ for all $i > l$ and the first inequality is immediate. If $s \ge 1$, then by validity, for each $t \in \{2, \dots, s\}$ there is an index $j_t \in (r_{t-1}, r_t)$ with $d_{j_t} = 0$. The indices $j_2, \dots, j_s$ are pairwise distinct and satisfy $u_{j_t} < u_{r_t}$, so $\frac{0}{u_{j_t}} + \frac{2}{u_{r_t}} < \frac{1}{u_{j_t}} + \frac{1}{u_{r_t}}$. Replacing each such pair $(0, 2)$ by $(1, 1)$ gives
   $$\sum_{i=l+1}^{m} \frac{d_i}{u_i} \;\le\; \frac{1}{u_{r_1}} + \sum_{i=l+1}^{m} \frac{1}{u_i} \;\le\; \frac{1}{u_{l+1}} + \sum_{i=l+1}^{m} \frac{1}{u_i}.$$
   By Lemma 2.2(1) (at $k = l$), the right-hand side is strictly less than $\frac{1}{u_l} - \left(\frac{1}{u_m} - \frac{1}{u_{m+1}}\right) < \frac{1}{u_l}$.
2. If $d_l^a < d_l^b$, then by (1) (taking $m = \max(L(a), l+1)$),
   $$f(a) = \sum_{i=1}^{l-1} \frac{d_i^a}{u_i} + \frac{d_l^a}{u_l} + \sum_{i=l+1}^{m} \frac{d_i^a}{u_i} < \sum_{i=1}^{l-1} \frac{d_i^b}{u_i} + \frac{d_l^a + 1}{u_l} \le \sum_{i=1}^{l} \frac{d_i^b}{u_i} \le f(b).$$
   By symmetry, $d_l^a > d_l^b \implies f(a) > f(b)$. $\square$

### Lemma 4.3 (First and Second Maxima of $f$ on $[0, F_{2n+1}-1]$, and $\sup_{\mathbb{N}} f$)

1. For every integer $n \ge 1$, $\max_{0 \le x < F_{2n+1}} f(x) = f(F_{2n-1}) = S_{2n+1}$.
2. For every integer $n \ge 2$ and every $x \in \{0, \dots, F_{2n+1} - 1\} \setminus \{F_{2n-1}\}$,
   $$f(x) \;\le\; S_{2n+1} - \frac{1}{F_{2n-2}} + \frac{1}{F_{2n}},$$
   and consequently
   $$f(x) + \frac{1}{F_{2n+1}} \;<\; S_{2n+1} \qquad \text{and} \qquad f(x) + \frac{2}{F_{2n+1}} \;<\; S_{2n+2}.$$
3. $\sup_{x \in \mathbb{N}} f(x) = 1 + \sum_{i=1}^{\infty} \frac{1}{F_{2i}}$.

*Proof.*
For $n = 1$, $F_3 = 2$, $f(0) = 0$, $f(1) = 1 = S_3$. Now assume $n \ge 2$. By (F0),
$$F_{2n-1} = 2 u_1 + \sum_{i=2}^{n-1} u_i, \qquad F_{2n+1} = 2 u_1 + \sum_{i=2}^{n} u_i,$$
so $F_{2n-1}$ has valid representation $2 1^{n-2}$ (length $n - 1$, value $f(F_{2n-1}) = \frac{2}{1} + \sum_{i=2}^{n-1} \frac{1}{F_{2i}} = S_{2n+1}$) and $F_{2n+1}$ has valid representation $2 1^{n-1}$ (length $n$).

Let $x \in \{0, \dots, F_{2n+1} - 1\} \setminus \{F_{2n-1}\}$. Since $x < F_{2n+1} < 2 F_{2n} = 2 u_n < u_{n+1}$, we have $d_i^x = 0$ for $i > n$ and $d_n^x \in \{0, 1\}$. Let $l = \min\{i \ge 1 : d_i^x \neq d_i^{F_{2n-1}}\}$. We cannot have $l \ge n$ (else $d_i^x = d_i^{F_{2n-1}}$ for $i \le n - 1$ and $d_n^x \ge 1$, giving $x \ge F_{2n+1}$), nor can we have $d_l^x > d_l^{F_{2n-1}}$ (for $l = 1$, $d_1^{F_{2n-1}} = 2$; for $2 \le l \le n - 1$, $d_l^x = 2$ after $2 1^{l-2}$ violates validity). Thus $1 \le l \le n - 1$ and $d_l^x \le d_l^{F_{2n-1}} - 1$.
- If $l = n - 1$: $d_n^x \le 1$, so $f(x) \le f(F_{2n-1}) - \frac{1}{u_{n-1}} + \frac{1}{u_n} = S_{2n+1} - \frac{1}{F_{2n-2}} + \frac{1}{F_{2n}}$.
- If $l \le n - 2$: by Lemma 4.2(1), $\sum_{i=l+1}^n \frac{d_i^x}{u_i} \le \frac{1}{u_{l+1}} + \sum_{i=l+1}^n \frac{1}{u_i}$, while $\sum_{i=l+1}^{n-1} \frac{d_i^{F_{2n-1}}}{u_i} = \sum_{i=l+1}^{n-1} \frac{1}{u_i}$. Subtracting gives
  $$f(x) - f(F_{2n-1}) \;\le\; -\frac{1}{u_l} + \frac{1}{u_{l+1}} + \frac{1}{u_n}.$$
  Since $\frac{1}{u_l} - \frac{1}{u_{l+1}} = \frac{F_{2l+1}}{F_{2l} F_{2l+2}} > \frac{1}{F_{2l+2}} = \frac{1}{u_{l+1}} \ge \frac{1}{u_{n-1}}$ (using $F_{2l+1} > F_{2l}$ and $l + 1 \le n - 1$), we again get $f(x) \le S_{2n+1} - \frac{1}{F_{2n-2}} + \frac{1}{F_{2n}}$.

This proves (1) and the first bound of (2). Since (F3) gives $F_{2n-2} F_{2n+2} = F_{2n}^2 - 1 < F_{2n} F_{2n+1}$, we have
$$\frac{1}{F_{2n}} + \frac{1}{F_{2n+1}} \;=\; \frac{F_{2n+2}}{F_{2n} F_{2n+1}} \;<\; \frac{1}{F_{2n-2}},$$
whence $f(x) + \frac{1}{F_{2n+1}} < S_{2n+1}$ and $f(x) + \frac{2}{F_{2n+1}} < S_{2n+1} + \frac{1}{F_{2n+1}} = S_{2n+2}$. Finally, (3) follows immediately from (1) as $n \to \infty$ (the series converges since $F_{2i} \ge 2^{i-1}$ for all $i \ge 1$). $\square$

### Lemma 4.4 (Unified Cross-Piece Lemma)

Let $m \ge 1$, and let $X, Y \in \mathbb{N}$ satisfy:
1. $X < u_{m+1} \le Y < 2 u_{m+1}$ (so $d_{m+1}^X = 0$, $d_{m+1}^Y = 1$, and $d_i^X = d_i^Y = 0$ for all $i > m + 1$);
2. $f(X) > f(Y)$;
3. **(No-Between)** There is no $D \in \mathbb{N}$ with $X < D < Y$ and $f(Y) < f(D) < f(X)$.

Let $k := \min\{i \ge 1 : d_i^X \neq d_i^Y\} \in \{1, \dots, m\}$, so $d_k^Y < d_k^X$ by Lemma 4.2(2). Assume further that if $k < m$, then $(d_{k+1}^X, \dots, d_m^X) \neq 0^{m-k}$ (which holds automatically whenever $X \ge u_m$, i.e., $L(X) = m$). Then $(X, Y)$ must fall into one of the following four exact cases:
- **(A1)** ($k = m$, $d_m^X - d_m^Y = 1$): $Y - X = F_{2m+1}$ and $f(X) - f(Y) = \frac{1}{F_{2m}} - \frac{1}{F_{2m+2}}$.
- **(A2)** ($k = m$, $d_m^X = 2, d_m^Y = 0$): $Y - X = F_{2m-1}$ and $f(X) - f(Y) = \frac{2}{F_{2m}} - \frac{1}{F_{2m+2}}$.
- **(B1)** ($k = m - 1$, $d_m^X = 1$): $Y - X = 2 F_{2m-1}$ and $f(X) - f(Y) = \frac{1}{F_{2m-2}} + \frac{1}{F_{2m}} - \frac{1}{F_{2m+2}}$.
- **(B2)** ($1 \le k \le m - 1$, $d_m^X = 2$): $Y - X = F_{2k-1}$ and $f(X) - f(Y) = \left(\sum_{j=k}^{m-1} \frac{1}{F_{2j}}\right) + \frac{2}{F_{2m}} - \frac{1}{F_{2m+2}}$.

*Proof.* Write $(m+1)$-digit representations $x_X = (d_1^X, \dots, d_m^X, 0)$ and $x_Y = (d_1^Y, \dots, d_m^Y, 1)$.

**Case $k = m$:** Then $d_i^X = d_i^Y$ for all $1 \le i < m$, and $d_m^X - d_m^Y \in \{1, 2\}$.
- If $d_m^X - d_m^Y = 1$, then $Y - X = u_{m+1} - u_m = F_{2m+2} - F_{2m} = F_{2m+1}$, giving (A1).
- If $d_m^X = 2, d_m^Y = 0$, then $Y - X = u_{m+1} - 2 u_m = F_{2m+2} - 2 F_{2m} = F_{2m-1}$, giving (A2).

**Case $1 \le k \le m - 1$** (so $m \ge 2$ and $w_X := (d_{k+1}^X, \dots, d_m^X) \neq 0^{m-k}$): Let $y = (d_1^X, \dots, d_{k-1}^X)$ be the common prefix. Whenever we specify a valid $(m+1)$-digit string $x_D$, let $D$ be the integer it represents; by Lemma 4.1(3) and Lemma 4.2(2), $X < D < Y$ and $f(Y) < f(D) < f(X)$ contradict No-Between.

1. **$d_k^X = d_k^Y + 1$:** Suppose instead $d_k^Y = 0$ and $d_k^X = 2$. Because $y 2$ is a valid prefix of $x_X$, $y$ does not end in $2 1^*$, so $x_D := y, 1, 1^{m-k-1}, 2, 0$ is valid. We have $f(Y) < f(D) < f(X)$ (at position $k$: $0 < 1 < 2$) and $D < Y$ (at position $m + 1$: $0 < 1$). To see $X < D$: at position $m$, $d_m^D = 2 \ge d_m^X$; if $d_m^X < 2$ then $X < D$; if $d_m^X = 2$, then $x_X$ has $2$ at both $k$ and $m$, so validity forces at least one $0$ strictly between $k$ and $m$, and at the largest index $j \in \{k+1, \dots, m-1\}$ where $d_j^X \neq 1$, we cannot have $d_j^X = 2$ (else $2 1^{m-j-1} 2$ occurs in $x_X$), so $d_j^X = 0 < 1 = d_j^D$, giving $X < D$. Contradiction.
2. **$x_Y = y, d_k^Y, 0^{m-k}, 1$:** Suppose $x_Y$ has some nonzero digit in $\{k+1, \dots, m\}$. Take $x_D := y, d_k^X, 0^{m-k}, 1$ (valid since $y d_k^X$ is valid and $m - k \ge 1$ places at least one $0$ before the $1$). Then $X < D$ (at $m+1$: $0 < 1$), $D < Y$ (at the largest $j \in \{k+1, \dots, m\}$ with $d_j^Y > 0$, $0 < d_j^Y$), $f(Y) < f(D)$ (at $k$: $d_k^Y < d_k^X$), and $f(D) < f(X)$ (since $w_X \neq 0^{m-k}$, at the smallest $j \in \{k+1, \dots, m\}$ with $d_j^X > 0$, $0 < d_j^X$). Contradiction.
3. **$d_{k+1}^X \ge 1$:** Suppose $d_{k+1}^X = 0$ (so $m - k \ge 2$ since $w_X \neq 0^{m-k}$). Take $x_D := y, d_k^Y, 1, d_{k+2}^X, \dots, d_m^X, 0$. Check validity: if $d_k^Y = 0$, the $0$ at $k$ blocks any $2 1^* 2$ across position $k$ and no new $2$ is introduced; if $d_k^Y = 1$, then $d_k^X = 2$, so $y$ does not end in $2 1^*$, hence $y 1 1$ does not end in $2 1^*$ either, so no $2 1^* 2$ can cross positions $k, k+1$. Moreover, $X < D$ (highest differing digit is $k+1$: $0 < 1$), $D < Y$ (at $m+1$: $0 < 1$), $f(Y) < f(D)$ (lowest differing digit is $k+1$: $0 < 1$), and $f(D) < f(X)$ (lowest differing digit is $k$: $d_k^Y < d_k^X$). Contradiction.
4. **No adjacent pair $(d_j^X, d_{j+1}^X) \in \{(1, 0), (2, 0), (2, 1)\}$ for $k + 1 \le j \le m - 1$:** Suppose such an adjacent pair occurs, and form $x_D$ by replacing $(d_j^X, d_{j+1}^X)$ with $(d_j^X - 1, d_{j+1}^X + 1)$ (leaving all other digits of $x_X$ unchanged). Check validity:
   - $(1, 0) \mapsto (0, 1)$: introduces no $2$ and retains a $0$ at $j$, so valid.
   - $(2, 0) \mapsto (1, 1)$: introduces no $2$; because $d_j^X = 2$ in the valid string $x_X$, the prefix before $j$ cannot end in $2 1^*$, so replacing $(2, 0)$ by $(1, 1)$ cannot link a $2$ left of $j$ to a $2$ right of $j+1$. Thus valid.
   - $(2, 1) \mapsto (1, 2)$: because $d_j^X = 2, d_{j+1}^X = 1$ in the valid string $x_X$, the prefix before $j$ cannot end in $2 1^*$ and the suffix after $j+1$ cannot start with $1^* 2$; hence shifting the $2$ one step right creates no $2 1^* 2$. Thus valid.
   In all three replacements, $X < D$ (highest differing digit is $j+1$: increased), $D < Y$ (at $m+1$: $0 < 1$), $f(Y) < f(D)$ (at $k$: $d_k^Y < d_k^X$), and $f(D) < f(X)$ (lowest differing digit is $j$: decreased). Contradiction.
5. **Final elimination:** Since $d_{k+1}^X \ge 1$ and $w_X$ contains no $(1, 0)$ or $(2, 0)$, $w_X$ contains no $0$'s. Since $w_X$ contains no $(2, 1)$ or $(2, 2)$, any $2$ in $w_X$ must be at position $m$. Thus $w_X \in \{1^{m-k}, 1^{m-k-1} 2\}$. If $w_X = 1^{m-k}$ and $m - k \ge 2$, replacing the last two digits $(d_{m-1}^X, d_m^X) = (1, 1)$ by $(0, 2)$ yields a valid $x_D$ (the new $0$ at $m - 1$ blocks the left, and $d_{m+1}^D = 0$ blocks the right) with $X < D < Y$ and $f(Y) < f(D) < f(X)$, contradiction.

Therefore only two strings survive:
- If $k = m - 1$ and $w_X = 1$: $Y - X = u_{m+1} - u_m - u_{m-1} = (3 F_{2m} - F_{2m-2}) - F_{2m} - F_{2m-2} = 2(F_{2m} - F_{2m-2}) = 2 F_{2m-1}$ by (F0), giving (B1).
- If $1 \le k \le m - 1$ and $w_X = 1^{m-k-1} 2$: by (F0),
  $$Y - X = u_{m+1} - u_m - \sum_{i=k}^{m} u_i = F_{2m+2} - F_{2m} - (F_{2m+1} - F_{2k-1}) = F_{2k-1},$$
  giving (B2). $\square$

### Theorem 4.5 (Validity of $f_{\mathrm{Lucier}}$ on $\mathbb{N}$)

For all distinct $a, b \in \mathbb{N}$, $|f(b) - f(a)| \ge \frac{1}{|b - a|}$.

*Proof.* Suppose for contradiction that there exist distinct $a, b \in \mathbb{N}$ with $f(a) < f(b)$ and $f(b) - f(a) < \frac{1}{|b - a|}$. Choose such a counterexample $(a, b)$ minimizing $|b - a|$, and among those minimizing $\max(a, b)$.

- **(No-Between)** There is no $d \in \mathbb{N}$ strictly between $a$ and $b$ with $f(a) < f(d) < f(b)$: otherwise $|d - a| < |b - a|$ and $|b - d| < |b - a|$, so by minimality of $|b - a|$,
  $$f(b) - f(a) = (f(b) - f(d)) + (f(d) - f(a)) \ge \frac{1}{|b - d|} + \frac{1}{|d - a|} > \frac{1}{|b - a|},$$
  contradiction.
- **(Highest-digit disjointness)** Let $n := \max(L(a), L(b)) \ge 1$. Then $\min(d_n^a, d_n^b) = 0$: if both $d_n^a, d_n^b \ge 1$, then subtracting $u_n$ from both $a$ and $b$ decrements their $n$-th greedy digits by $1$ and leaves all other digits unchanged (since $x = d_n^x u_n + r$ with $r < u_n$ gives $x - u_n = (d_n^x - 1) u_n + r$), producing $(a', b')$ with $|b' - a'| = |b - a|$, $f(b') - f(a') = f(b) - f(a)$, and $\max(a', b') < \max(a, b)$, contradicting minimality.

Let $k := \min\{i \ge 1 : d_i^a \neq d_i^b\} \in \{1, \dots, n\}$; by Lemma 4.2(2), $d_k^a < d_k^b$. Let $y = (d_1^a, \dots, d_{k-1}^a)$ be the common prefix. Note that $y d_k^a$ never ends in $2 1^*$: if $d_k^a = 0$ it ends in $0$, while if $d_k^a = 1$ then $d_k^b = 2$ and validity of $y 2$ implies $y$ does not end in $2 1^*$. We split into two cases according to which of $d_n^a, d_n^b$ is $0$.

#### Case 1: $b < a$ ($d_n^b = 0 < d_n^a \in \{1, 2\}$, so $k \le n - 1$ and $n \ge 2$)

Put $w_b := (d_{k+1}^b, \dots, d_{n-1}^b)$.

- **Subcase 1a ($w_b = 0^{n-1-k}$):**
  - If $k = n - 1$, then $x_b = y d_{n-1}^b 0$ and $x_a = y d_{n-1}^a d_n^a$:
    - $d_{n-1}^b - d_{n-1}^a = 1, d_n^a = 1$: $a - b = F_{2n} - F_{2n-2} = F_{2n-1}$ and $f(b) - f(a) = \frac{1}{F_{2n-2}} - \frac{1}{F_{2n}} = \frac{F_{2n-1}}{F_{2n-1}^2 - 1} > \frac{1}{F_{2n-1}}$ by (F1).
    - $d_{n-1}^b - d_{n-1}^a = 1, d_n^a = 2$: $a - b = 2 F_{2n} - F_{2n-2} = F_{2n+1}$ and $f(b) - f(a) = \frac{1}{F_{2n-2}} - \frac{2}{F_{2n}} = \frac{F_{2n-3}}{F_{2n-2} F_{2n}} > \frac{1}{F_{2n+1}}$ by (F4).
    - $d_{n-1}^b = 2, d_{n-1}^a = 0, d_n^a = 1$: $a - b = F_{2n} - 2 F_{2n-2} = F_{2n-3}$ and $f(b) - f(a) = \frac{2}{F_{2n-2}} - \frac{1}{F_{2n}} = \frac{F_{2n+1}}{F_{2n-2} F_{2n}} > \frac{1}{F_{2n-3}}$ by (F4).
    - $d_{n-1}^b = 2, d_{n-1}^a = 0, d_n^a = 2$: $x_d = y, 1, 1$ is valid (since $y 2$ is valid) with $b < d < a$ and $f(a) < f(d) < f(b)$, contradicting No-Between.
  - If $k \le n - 2$: first $d_k^b = d_k^a + 1$, else $d_k^a = 0, d_k^b = 2$ and $x_d = y, 1, 0^{n-k-2}, 1, 0$ is valid with $b < d < a$ and $f(a) < f(d) < f(b)$. Next let $x^* := y, d_k^a, 2, 1^{n-k-1}$, which is valid because $y d_k^a$ does not end in $2 1^*$. If $x_a \neq x^*$, then $x_a$ cannot match $x^*$ on all of $\{k+1, \dots, n-1\}$ (else $d_n^a = 2$ creates $2 1^{n-k-2} 2$, invalid); let $j \in \{k+1, \dots, n-1\}$ be minimal with $d_j^a \neq d_j^*$. Validity of $x_a$ forces $d_j^a < d_j^*$, and the valid string $x_d$ agreeing with $x^*$ on $\{1, \dots, j\}$ and having $0$'s on $\{j+1, \dots, n\}$ satisfies $b < d < a$ (highest diff with $b$ is $j$: $d_j^* \ge 1 > 0$; with $a$ is $n$: $0 < d_n^a$) and $f(a) < f(d) < f(b)$ (lowest diff with $a$ is $j$: $d_j^a < d_j^*$; with $b$ is $k$: $d_k^a < d_k^b$), contradicting No-Between. Hence $x_a = x^*$, which by (F0) gives
    $$a - b = 2 u_{k+1} + \sum_{i=k+2}^{n} u_i - u_k = F_{2k+1} + (F_{2n+1} - F_{2k+1}) = F_{2n+1},$$
    and by Lemma 2.2(1), $f(b) - f(a) = \frac{1}{u_k} - \frac{1}{u_{k+1}} - \sum_{i=k+1}^n \frac{1}{u_i} > \frac{1}{F_{2n+1}} = \frac{1}{a - b}$.

- **Subcase 1b ($w_b \neq 0^{n-1-k}$, so $k \le n - 2$ and $n \ge 3$):**
  First $d_n^a = 1$: if $d_n^a = 2$, then $x_d = y, d_k^b, 0^{n-k-1}, 1$ is valid (since $n - k - 1 \ge 1$) with $b < d < a$ and $f(a) < f(d) < f(b)$ (at $k$: $d_k^a < d_k^b$; at the smallest $j \in \{k+1, \dots, n-1\}$ with $d_j^b > 0$: $0 < d_j^b$), contradiction. Now apply Lemma 4.4 with $m = n - 1$, $X = b$, $Y = a$ (here $k \le m - 1$ and $w_X = w_b \neq 0^{m-k}$). Only (B1) and (B2) occur:
  - (B1): $a - b = 2 F_{2n-3}$ and $f(b) - f(a) = \frac{1}{F_{2n-4}} + \frac{1}{F_{2n-2}} - \frac{1}{F_{2n}} > \frac{1}{F_{2n-4}} > \frac{1}{2 F_{2n-3}}$.
  - (B2): $a - b = F_{2k-1}$ and by (F1) ($\frac{1}{F_{2n-2}} - \frac{1}{F_{2n}} > \frac{1}{F_{2n-1}}$) and Lemma 2.2(2),
    $$f(b) - f(a) = \sum_{j=k}^{n-1} \frac{1}{F_{2j}} + \frac{1}{F_{2n-2}} - \frac{1}{F_{2n}} > \sum_{j=k}^{n-1} \frac{1}{F_{2j}} + \frac{1}{F_{2n-1}} > \frac{1}{F_{2k-1}} = \frac{1}{a - b}.$$

#### Case 2: $a < b$ ($d_n^a = 0 < d_n^b \in \{1, 2\}$)

- If $k = n$: $b - a = d_n^b u_n$ and $f(b) - f(a) = \frac{d_n^b}{u_n} \ge \frac{1}{d_n^b u_n} = \frac{1}{b - a}$.
- Assume $k \le n - 1$. Then $x_b = y, d_k^b, 0^{n-k-1}, 1$: otherwise $x_d := y, d_k^b, 0^{n-k-1}, 1$ is valid (for $n - k = 1$, reducing $d_n^b$ from $2$ to $1$ preserves validity; for $n - k \ge 2$, a $0$ precedes the trailing $1$) and satisfies $a < d < b$ and $f(a) < f(d) < f(b)$, contradicting No-Between.
- If $k = n - 1$: $d_{n-1}^b = d_{n-1}^a + 1$ (otherwise $d_{n-1}^a = 0, d_{n-1}^b = 2$ and $x_d = y, 1, 1$ contradicts No-Between), giving $b - a = u_n + u_{n-1}$ and $f(b) - f(a) = \frac{1}{u_{n-1}} + \frac{1}{u_n} > \frac{1}{u_n + u_{n-1}} = \frac{1}{b - a}$.
- Assume $k \le n - 2$. Then $d_k^b = d_k^a + 1$ (otherwise $d_k^a = 0, d_k^b = 2$ and $x_d = y, 1, 0^{n-k-1}, 1$ contradicts No-Between).

Write $x_a = y, d_k^a, w_a, 0$ where $w_a = (d_{k+1}^a, \dots, d_{n-1}^a) \in \{0, 1, 2\}^{m}$ has length $m := n - k - 1 \ge 1$. Because $y d_k^a$ does not end in $2 1^*$ and $d_n^a = 0$, any valid $w_d \in \{0, 1, 2\}^m$ yields a valid $x_d = y, d_k^a, w_d, 0$ satisfying $d < b$ (at $n$: $0 < 1$) and $f(d) < f(b)$ (at $k$: $d_k^a < d_k^b$). Thus No-Between forbids any valid $w_d \in \{0, 1, 2\}^m$ whose **leftmost** differing digit from $w_a$ increases ($f(d) > f(a)$) AND whose **rightmost** differing digit from $w_a$ increases ($d > a$).
1. **Single-digit bumps:** No digit of $w_a$ can be incremented by $1$ while remaining valid. In particular:
   - every $0$ in $w_a$ must lie inside a substring $2 1^* 0 1^* 2$ (else bumping that $0 \mapsto 1$ is valid); hence $w_a$ has no leading $0$, no trailing $0$, and no adjacent $00$ (and $w_a \neq 0^m$);
   - every maximal $0$-free block of $w_a$ must contain a $2$ (else bumping any $1$ in that block to $2$ is valid).
   Hence $w_a$ decomposes as $r \ge 1$ blocks separated by single $0$'s:
   $$w_a \;=\; (1^{a_1} 2 1^{b_1}) \,0\, (1^{a_2} 2 1^{b_2}) \,0\, \cdots \,0\, (1^{a_r} 2 1^{b_r}) \qquad (a_t, b_t \ge 0).$$
2. **Block rewrites (each valid, strictly increasing both leftmost and rightmost differing digits):**
   - If $r = 1$ and $a_1 \ge 1, b_1 \ge 1$: replace $1^{a_1} 2 1^{b_1} \mapsto 2 1^{a_1 - 1} 0 1^{b_1 - 1} 2$.
   - If $r \ge 2$ and $a_1 \ge 1$: replace the prefix $1^{a_1} 2 1^{b_1} 0 \mapsto 2 1^{a_1 - 1} 0 1^{b_1 + 1}$ (keeping a $0$ separating the new leading $2$ from the second block's $2$).
   - If $r = 2$, $a_1 = 0$, and $b_2 \ge 1$: replace the suffix $0 1^{a_2} 2 1^{b_2} \mapsto 1^{a_2 + 1} 0 1^{b_2 - 1} 2$ (keeping a $0$ separating the first block's $2$ from the new trailing $2$).
   - If $r \ge 3$ and $a_1 = 0$: replace the middle segment $0 1^{a_2} 2 1^{b_2} 0 \mapsto 1^{a_2 + 1} 0 1^{b_2 + 1}$ (removing the middle $2$ and retaining a $0$ between block $1$ and block $3$).

Only three forms survive: $w_a = 1^{m-1} 2$, $w_a = 2 1^{m-1}$, or $w_a = 2 1^{b_1} 0 1^{a_2} 2$ ($b_1 + a_2 = m - 3$). All three are uniformly written (with $c \equiv y$) as
$$a \;=\; c + d_k^a u_k + \left(\sum_{i=k+1}^{n-1} u_i\right) + u_{k+1} + u_{n-1} - u_j \qquad \text{for some } j \in \{k+1, \dots, n-1\}$$
(taking $j = k + 1$ for $1^{m-1} 2$, $j = n - 1$ for $2 1^{m-1}$, and $j = k + 2 + b_1$ for $2 1^{b_1} 0 1^{a_2} 2$). Since $b = c + (d_k^a + 1) u_k + u_n$, using (F0) ($\sum_{i=k+1}^{n-1} u_i = F_{2n-1} - F_{2k+1}$) gives
$$b - a \;=\; (F_{2n} - F_{2n-1} - F_{2n-2}) + (F_{2k} + F_{2k+1} - F_{2k+2}) + u_j \;=\; u_j.$$
Therefore, by Lemma 2.2(1) with upper index $n - 1$ (valid since $k < n - 1$),
$$f(a) + \frac{1}{b - a} \;=\; f(c) + \frac{d_k^a}{u_k} + \left(\sum_{i=k+1}^{n-1} \frac{1}{u_i}\right) + \frac{1}{u_{k+1}} + \frac{1}{u_{n-1}} \;<\; f(c) + \frac{d_k^a + 1}{u_k} + \frac{1}{u_n} \;=\; f(b),$$
contradicting the assumption that $(a, b)$ violates proximity inversion. $\square$

---

## 5. Upper Bound Constructions: Conjecture 1 and the Full Fibonacci Staircase

First check the small base cases $N \le 4$:
- $N = 1$: $f(0) = 0$ gives $M(1) = 0$.
- $N = 2$ ($k = 3$): $(0, 1)$ on $\{0, 1\}$ gives $M(2) \le 1 = S_3$.
- $N = 3, 4$ ($k = 4$): $(\frac{1}{2}, \frac{3}{2}, 0, 1)$ on $\{0, 1, 2, 3\}$ satisfies all six pairwise bounds ($1 \ge 1$, $\frac{1}{2} \ge \frac{1}{2}$, $\frac{1}{2} \ge \frac{1}{3}$, $\frac{3}{2} \ge 1$, $\frac{1}{2} \ge \frac{1}{2}$, $1 \ge 1$), giving $M(3) \le M(4) \le \frac{3}{2} = S_4$.

### Theorem 5.1 (Exact Construction $g_n$ for Conjecture 1 and Odd Plateaus, All $n \ge 2$)

For each integer $n \ge 2$, define $g_n : \{0, 1, \dots, F_{2n+2} - 1\} \to \mathbb{R}_{\ge 0}$ by
$$g_n(a) \;:=\; \begin{cases} f(a + F_{2n-1}) + \dfrac{1}{F_{2n+1}}, & 0 \le a < F_{2n} \quad (\text{Block 1}), \\[8pt] f(a - F_{2n}), & F_{2n} \le a < F_{2n+2} \quad (\text{Block 2}). \end{cases}$$
Then $g_n$ is a valid proximity inversion function on $\{0, \dots, F_{2n+2} - 1\}$ with
$$\max_{0 \le a < F_{2n+2}} g_n(a) \;=\; g_n(0) \;=\; S_{2n+2}, \qquad \max_{1 \le a < F_{2n+2}} g_n(a) \;=\; g_n(F_{2n+1}) \;=\; S_{2n+1}.$$

*Proof.*
**1. Maxima:**
- At $a = 0 \in \text{Block 1}$, $g_n(0) = f(F_{2n-1}) + \frac{1}{F_{2n+1}} = S_{2n+1} + \frac{1}{F_{2n+1}} = S_{2n+2}$ by Lemma 4.3(1).
- For $1 \le a < F_{2n}$, we have $a + F_{2n-1} \in \{F_{2n-1} + 1, \dots, F_{2n+1} - 1\}$, so Lemma 4.3(2) yields $g_n(a) = f(a + F_{2n-1}) + \frac{1}{F_{2n+1}} < S_{2n+1}$.
- For $F_{2n} \le a < F_{2n+2}$, we have $a - F_{2n} \in \{0, \dots, F_{2n+1} - 1\}$, so Lemma 4.3(1) yields $g_n(a) = f(a - F_{2n}) \le S_{2n+1}$, with equality at $a = F_{2n} + F_{2n-1} = F_{2n+1}$.

**2. Shift identity and order preservation:**
Set $h_n(x) := f(x + F_{2n+1}) - \frac{1}{F_{2n+2}}$ and
$$\delta_n \;:=\; \frac{1}{F_{2n}} - \frac{1}{F_{2n+2}} - \frac{1}{F_{2n+1}} \;=\; \frac{F_{2n+1}}{F_{2n} F_{2n+2}} - \frac{1}{F_{2n+1}} \;=\; \frac{F_{2n+1}^2 - F_{2n} F_{2n+2}}{F_{2n} F_{2n+1} F_{2n+2}} \;=\; \frac{1}{F_{2n} F_{2n+1} F_{2n+2}} \;>\; 0$$
by (F1).
- On Block 1 ($0 \le a < F_{2n}$): put $x = a + F_{2n-1} \in [F_{2n-1}, F_{2n+1} - 1]$. Then $x < F_{2n+1} < 2 u_n$ and $x + u_n = a + F_{2n+1} < F_{2n+2} = u_{n+1}$. Thus the greedy representations of $x$ and $x + u_n$ agree at every index $i \neq n$ while $d_n^{x + u_n} = d_n^x + 1$ (same remainder modulo $u_n$, quotient incremented by $1$). Hence $f(a + F_{2n+1}) = f(x) + \frac{1}{F_{2n}}$, giving $g_n(a) = h_n(a) - \delta_n$.
- On Block 2 ($F_{2n} \le b < F_{2n+2}$): put $y = b - F_{2n} \in [0, F_{2n+1} - 1]$. Then $b + F_{2n+1} = y + F_{2n+2} = y + u_{n+1} \in [u_{n+1}, 2 u_{n+1} - 1]$, so its greedy representation sets $d_{n+1} = 1$ with remainder $y$. Hence $f(b + F_{2n+1}) = f(y) + \frac{1}{F_{2n+2}}$, giving $g_n(b) = h_n(b)$.

For any distinct $x, y \in \{0, \dots, F_{2n+2} - 1\}$, Theorem 4.5 gives
$$|h_n(x) - h_n(y)| \;\ge\; \frac{1}{|x - y|} \;\ge\; \frac{1}{F_{2n+2} - 1} \;>\; \frac{1}{F_{2n} F_{2n+1} F_{2n+2}} \;=\; \delta_n$$
(as $F_{2n} F_{2n+1} \ge F_4 F_5 = 15 > 1$). Since $h_n(z) - g_n(z) \in \{0, \delta_n\}$ for all $z$, it follows that $g_n$ and $h_n$ (hence $f(\cdot + F_{2n+1})$) induce the **exact same strict total order** on $\{0, \dots, F_{2n+2} - 1\}$.

**3. Validity:**
Suppose for contradiction that some pair $(a, b)$ with $0 \le a < b < F_{2n+2}$ violates $|g_n(a) - g_n(b)| \ge \frac{1}{b - a}$, chosen to minimize $b - a$.
- By Theorem 4.5, both Block 1 and Block 2 are individually valid, so $0 \le a < F_{2n} \le b < F_{2n+2}$.
- If $g_n(a) < g_n(b)$, then $h_n(a) < h_n(b)$, so $g_n(b) - g_n(a) = h_n(b) - h_n(a) + \delta_n > h_n(b) - h_n(a) \ge \frac{1}{b - a}$, contradiction. Hence $g_n(a) > g_n(b)$, i.e., $f(A) > f(B)$ where $A := a + F_{2n+1} \in [F_{2n+1}, u_{n+1} - 1]$ and $B := b + F_{2n+1} \in [u_{n+1}, u_{n+1} + F_{2n+1} - 1]$.
- For any $D$ with $A < D < B$, setting $d := D - F_{2n+1} \in (a, b)$ gives $f(B) < f(D) < f(A) \iff g_n(b) < g_n(d) < g_n(a)$, which would contradict minimality of $b - a$ (since $g_n(a) - g_n(b) = (g_n(a) - g_n(d)) + (g_n(d) - g_n(b)) \ge \frac{1}{d - a} + \frac{1}{b - d} > \frac{1}{b - a}$). Thus No-Between holds for $(A, B)$.

Applying Lemma 4.4 with $m = n$, $X = A$ (note $A \ge F_{2n+1} > u_n$, so $L(A) = n$), and $Y = B$, we check all four surviving cases using $g_n(a) - g_n(b) = (f(A) - f(B)) - \delta_n$:
- **(A1):** $b - a = F_{2n+1}$, and $g_n(a) - g_n(b) = \left(\frac{1}{F_{2n}} - \frac{1}{F_{2n+2}}\right) - \delta_n = \frac{1}{F_{2n+1}} = \frac{1}{b - a}$.
- **(A2):** $b - a = F_{2n-1}$, and by Lemma 2.2(2) ($k = m = n$),
  $$g_n(a) - g_n(b) = \left(\frac{2}{F_{2n}} - \frac{1}{F_{2n+2}}\right) - \delta_n = \frac{1}{F_{2n}} + \frac{1}{F_{2n+1}} = \frac{1}{F_{2n-1}} + \frac{1}{F_{2n-1} F_{2n} F_{2n+1}} > \frac{1}{b - a}.$$
- **(B1):** $b - a = 2 F_{2n-1}$, and
  $$g_n(a) - g_n(b) = \left(\frac{1}{F_{2n-2}} + \frac{1}{F_{2n}} - \frac{1}{F_{2n+2}}\right) - \delta_n = \frac{1}{F_{2n-2}} + \frac{1}{F_{2n+1}} > \frac{1}{F_{2n-2}} > \frac{1}{2 F_{2n-1}} = \frac{1}{b - a}.$$
- **(B2):** $b - a = F_{2k-1}$ ($1 \le k \le n - 1$), and by Lemma 2.2(2),
  $$g_n(a) - g_n(b) = \left(\sum_{j=k}^{n-1} \frac{1}{F_{2j}} + \frac{2}{F_{2n}} - \frac{1}{F_{2n+2}}\right) - \delta_n = \left(\sum_{j=k}^{n} \frac{1}{F_{2j}}\right) + \frac{1}{F_{2n+1}} > \frac{1}{F_{2k-1}} = \frac{1}{b - a}.$$

Every case contradicts the violation of $(a, b)$. Thus $g_n$ is valid on $\{0, \dots, F_{2n+2} - 1\}$. $\square$

### Theorem 5.2 (Exact Construction $G_n$ for Even Plateaus, All $n \ge 2$)

For each integer $n \ge 2$, define $G_n : \{1, 2, \dots, F_{2n+3} - 1\} \to \mathbb{R}_{\ge 0}$ by
$$G_n(x) \;:=\; \begin{cases} f(x + F_{2n-1}) + \dfrac{2}{F_{2n+1}}, & 1 \le x < F_{2n} \quad (\text{Piece 1}), \\[8pt] f(x - F_{2n}) + \dfrac{1}{F_{2n+1}}, & F_{2n} \le x < F_{2n+2} \quad (\text{Piece 2}), \\[8pt] f(x - F_{2n+2}), & F_{2n+2} \le x < F_{2n+3} \quad (\text{Piece 3}). \end{cases}$$
Then $G_n$ is a valid proximity inversion function on $\{1, \dots, F_{2n+3} - 1\}$ with $\max_{1 \le x < F_{2n+3}} G_n(x) = G_n(F_{2n+1}) = S_{2n+2}$.

*Proof.*
**1. Maximum:** On Pieces 1 and 2 ($1 \le x < F_{2n+2}$), $G_n(x) = g_n(x) + \frac{1}{F_{2n+1}}$, so Theorem 5.1 gives $G_n(x) \le S_{2n+1} + \frac{1}{F_{2n+1}} = S_{2n+2}$ (with equality at $x = F_{2n+1}$). On Piece 3 ($F_{2n+2} \le x < F_{2n+3}$), $x - F_{2n+2} \in [0, F_{2n+1} - 1]$, so Lemma 4.3(1) gives $G_n(x) \le S_{2n+1} < S_{2n+2}$.

**2. Shift identities and order preservation:**
For $x \in \{1, \dots, F_{2n+3} - 1\}$, put $X := x + F_{2n+3}$, and define the three constants
$$c_1 := \frac{1}{F_{2n+2}} + \frac{1}{F_{2n}} - \frac{2}{F_{2n+1}}, \qquad c_2 := \frac{2}{F_{2n+2}} - \frac{1}{F_{2n+1}}, \qquad c_3 := \frac{1}{F_{2n+4}}.$$
- **Piece 1 ($1 \le x < F_{2n}$):** $X = x + F_{2n+2} + F_{2n+1} = u_{n+1} + r$ with $r := x + F_{2n+1} \in [F_{2n+1} + 1, u_{n+1} - 1]$. Since $u_{n+1} \le X < 2 u_{n+1} < u_{n+2}$, the greedy digits satisfy $d_{n+1}^X = 1$ with remainder $r$; as shown in Theorem 5.1, $f(r) = f(x + F_{2n-1}) + \frac{1}{F_{2n}}$. Hence $f(X) = f(x + F_{2n-1}) + \frac{1}{F_{2n}} + \frac{1}{F_{2n+2}}$, so $G_n(x) = f(X) - c_1$.
- **Piece 2 ($F_{2n} \le x < F_{2n+2}$):** put $r := x - F_{2n} \in [0, F_{2n+1} - 1]$. Using $F_{2n} + F_{2n+3} = F_{2n} + F_{2n+1} + F_{2n+2} = 2 F_{2n+2} = 2 u_{n+1}$, we have $X = 2 u_{n+1} + r \in [2 u_{n+1}, 2 F_{2n+2} + F_{2n+1} - 1] = [2 u_{n+1}, u_{n+2} - 1]$. Hence $d_{n+1}^X = 2$ with remainder $r$, giving $f(X) = f(r) + \frac{2}{F_{2n+2}}$ and $G_n(x) = f(X) - c_2$.
- **Piece 3 ($F_{2n+2} \le x < F_{2n+3}$):** put $r := x - F_{2n+2} \in [0, F_{2n+1} - 1]$. Then $X = r + F_{2n+2} + F_{2n+3} = u_{n+2} + r \in [u_{n+2}, u_{n+2} + F_{2n+1} - 1]$, so $d_{n+2}^X = 1$ with remainder $r$, giving $f(X) = f(r) + \frac{1}{F_{2n+4}}$ and $G_n(x) = f(X) - c_3$.

Note that $c_1 - c_2 = \delta_n = \frac{1}{F_{2n} F_{2n+1} F_{2n+2}} > 0$ by (F1), and by (F5),
$$c_2 - c_3 = \frac{2 F_{2n+1} - F_{2n+2}}{F_{2n+1} F_{2n+2}} - \frac{1}{F_{2n+4}} = \frac{F_{2n-1}}{F_{2n+1} F_{2n+2}} - \frac{1}{F_{2n+4}} = \frac{F_{2n-1} F_{2n+4} - F_{2n+1} F_{2n+2}}{F_{2n+1} F_{2n+2} F_{2n+4}} = \frac{2}{F_{2n+1} F_{2n+2} F_{2n+4}} > 0.$$
Thus $c_1 > c_2 > c_3$. For all $n \ge 2$, $F_{2n} F_{2n+1} \ge 15 > 4$, $F_{2n+1} F_{2n+4} \ge 105 > 8$, and $F_{2n+3} = F_{2n+2} + F_{2n+1} < 2 F_{2n+2}$, so
$$0 \;<\; c_1 - c_3 \;=\; \frac{1}{F_{2n} F_{2n+1} F_{2n+2}} + \frac{2}{F_{2n+1} F_{2n+2} F_{2n+4}} \;<\; \frac{1}{4 F_{2n+2}} + \frac{1}{4 F_{2n+2}} \;=\; \frac{1}{2 F_{2n+2}} \;<\; \frac{1}{F_{2n+3}} \;<\; \frac{1}{F_{2n+3} - 2}.$$
Because $|f(X) - f(Y)| \ge \frac{1}{|x - y|} \ge \frac{1}{F_{2n+3} - 2} > c_1 - c_3$ for all distinct $x, y \in \{1, \dots, F_{2n+3} - 1\}$ (Theorem 4.5), $G_n$ and $f(\cdot + F_{2n+3})$ induce the **exact same strict total order** on $\{1, \dots, F_{2n+3} - 1\}$.

**3. Validity:**
Suppose for contradiction that $(x, y)$ with $1 \le x < y \le F_{2n+3} - 1$ violates $|G_n(x) - G_n(y)| \ge \frac{1}{y - x}$, chosen to minimize $y - x$.
- Pieces $1 \cup 2$ equal $g_n + \frac{1}{F_{2n+1}}$, which is valid by Theorem 5.1; Piece 3 is a translate of $f$, which is valid by Theorem 4.5. Hence $x \in \text{Piece } p$ ($p \in \{1, 2\}$) and $y \in \text{Piece 3}$.
- Because $c_p > c_3$, if $G_n(x) < G_n(y)$ then $G_n(y) - G_n(x) = f(Y) - f(X) + (c_p - c_3) > \frac{1}{y - x}$, contradiction. Hence $G_n(x) > G_n(y)$, i.e., $f(X) > f(Y)$, where $X = x + F_{2n+3}$ and $Y = y + F_{2n+3}$.
- As in Theorem 5.1, minimality of $y - x$ and order preservation imply No-Between for $(X, Y)$ (every integer $D \in (X, Y)$ yields $d = D - F_{2n+3} \in (x, y) \subset \{1, \dots, F_{2n+3} - 1\}$).

Notice that $L(X) = n + 1$ with $d_{n+1}^X = 1$ iff $x \in \text{Piece 1}$ and $d_{n+1}^X = 2$ iff $x \in \text{Piece 2}$, while $Y \in [u_{n+2}, u_{n+2} + F_{2n+1} - 1]$. Applying Lemma 4.4 with $m = n + 1$ yields four cases:
- **(A1):** $y - x = Y - X = F_{2n+3}$, impossible since $1 \le x < y \le F_{2n+3} - 1 \implies y - x \le F_{2n+3} - 2$.
- **(A2):** $d_{n+1}^X = 2 \implies x \in \text{Piece 2}$, $y - x = F_{2n+1}$, and
  $$G_n(x) - G_n(y) = \left(\frac{2}{F_{2n+2}} - \frac{1}{F_{2n+4}}\right) - (c_2 - c_3) = \frac{1}{F_{2n+1}} = \frac{1}{y - x}.$$
- **(B1):** $d_{n+1}^X = 1 \implies x \in \text{Piece 1}$, $y - x = 2 F_{2n+1}$, and
  $$G_n(x) - G_n(y) = \left(\frac{1}{F_{2n}} + \frac{1}{F_{2n+2}} - \frac{1}{F_{2n+4}}\right) - (c_1 - c_3) = \frac{2}{F_{2n+1}} > \frac{1}{2 F_{2n+1}} = \frac{1}{y - x}.$$
- **(B2):** $d_{n+1}^X = 2 \implies x \in \text{Piece 2}$, $y - x = F_{2k-1}$ ($1 \le k \le n$), and by Lemma 2.2(2),
  $$G_n(x) - G_n(y) = \left(\sum_{j=k}^{n} \frac{1}{F_{2j}} + \frac{2}{F_{2n+2}} - \frac{1}{F_{2n+4}}\right) - (c_2 - c_3) = \left(\sum_{j=k}^{n} \frac{1}{F_{2j}}\right) + \frac{1}{F_{2n+1}} > \frac{1}{F_{2k-1}} = \frac{1}{y - x}.$$

Every case contradicts the violation of $(x, y)$. Thus $G_n$ is valid on $\{1, \dots, F_{2n+3} - 1\}$. $\square$

### Completion of Proof of Theorem 1.1

- **$N = 1$:** $M(1) = 0$.
- **$k = 3$ ($N = 2$) and $k = 4$ ($N \in \{3, 4\}$):** Lemma 3.2 gives $M(2) \ge 1 = S_3$ and $M(4) \ge M(3) \ge \frac{3}{2} = S_4$; the explicit constructions at the start of Section 5 give equality.
- **$k = 2n + 1$ ($n \ge 2$, $F_{2n+1} \le N \le F_{2n+2} - 1$):** Theorem 3.5 gives $M(N) \ge M(F_{2n+1}) \ge S_{2n+1}$, while restricting $g_n$ (Theorem 5.1) to $\{1, \dots, F_{2n+2} - 1\}$ gives $M(N) \le M(F_{2n+2} - 1) \le S_{2n+1}$.
- **$k = 2n + 2$ ($n \ge 2$, $F_{2n+2} \le N \le F_{2n+3} - 1$):** Theorem 3.5 gives $M(N) \ge M(F_{2n+2}) \ge S_{2n+2}$, while $G_n$ (Theorem 5.2) on $\{1, \dots, F_{2n+3} - 1\}$ gives $M(N) \le M(F_{2n+3} - 1) \le S_{2n+2}$ (and $g_n$ already gives $M(F_{2n+2}) \le S_{2n+2}$).
- **$N = \infty$:** Theorem 3.5 gives $M(\infty) \ge 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$, while Theorem 4.5 and Lemma 4.3(3) show that $f : \mathbb{N} \to \mathbb{R}_{\ge 0}$ is valid with $\sup_{a \in \mathbb{N}} f(a) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$.

Hence $M(N) = S_k$ for all $k \ge 3$ and $F_k \le N \le F_{k+1} - 1$, and $M(\infty) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$. $\blacksquare$

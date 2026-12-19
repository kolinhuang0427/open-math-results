# Tight Certificate-Complexity Lower Bounds for the $w'(i) = i + 1$ Projective-Plane Weight Scheme

**Target:** Ben-David–Hatami–Tal (`arXiv:1605.07084v2` / *ITCS 2017*, LIPIcs 67:28), §6.3 (`sensitivity.tex` L1324–1328).

## Definitions and Setup

Let $\Pi = (V, E)$ be a projective plane of order $q = k - 1 \ge 2$, so $|V| = |E| = n := k^2 - k + 1$, every line $e \in E$ contains $k$ points, every point $v \in V$ lies on $k$ lines, every two distinct points lie on a unique line, and every two distinct lines intersect in a unique point.

A **Hall labeling** of $\Pi$ is a map $\ell : \{(v, e) \in V \times E : v \in e\} \to [k]$ such that:
- for each point $v \in V$, $e \mapsto \ell(v, e)$ is a bijection onto $[k]$;
- for each line $e \in E$, $v \mapsto \ell(v, e)$ is a bijection onto $[k]$.

Define $f : (\{0\} \cup [k])^n \to \{0, 1\}$ (coordinates indexed by $V$) by $f(x) = 1$ iff there exists a line $e \in E$ such that $x_v = \ell(v, e)$ for all $v \in e$. Fix the weight function $w'(i) := i + 1$ for $i \in [k]$ (so $w'(0) := \max_{i \in [k]} w'(i) = k + 1$) and its normalized multiple $w := \frac{2}{k + 3} w'$. By `def:weight-scheme` (`sensitivity.tex` L1088–1096), for any subset $S_v \subseteq \{0\} \cup [k]$ containing $0$:
$$w'(S_v) = \begin{cases} 0 & \text{if } S_v = \{0\} \cup [k], \\ \max_{i \in [k] \setminus S_v} (i + 1) & \text{otherwise.} \end{cases}$$
The weight of a product certificate $S = \prod_{v \in V} S_v$ containing $0^n$ is $w'(S) = \sum_{v \in V} w'(S_v)$. Every unambiguous simple $1$-certificate (fixing $x_v = \ell(v, e)$ for all $v \in e$) has weight $\sum_{i=1}^k (i + 1) = \frac{k(k+3)}{2}$ under $w'$, and weight $k$ under $w$.

---

## Main Theorem

Let $\Pi = (V, E)$ be any projective plane of order $q = k - 1 \ge 2$ with any Hall labeling $\ell$, and let $w'(i) = i + 1$, $w = \frac{2}{k+3} w'$.

1. **Universal lower bound (all orders $q = k - 1 \ge 2$, self-contained):**
   - For $k = 3$ ($q = 2$): $\mathrm{C}((f, w'), 0^7) = 11 = k^2 + k - 1$.
   - For $k = 4$ ($q = 3$): $\mathrm{C}((f, w'), 0^{13}) = 19 = k^2 + k - 1$.
   - For all $k \ge 5$ ($q \ge 4$):
     $$\mathrm{C}((f, w'), 0^n) \ge k^2 + \lceil \sqrt{k - 1} \rceil + 1, \qquad \mathrm{C}((f, w), 0^n) \ge \frac{2\bigl(k^2 + \lceil \sqrt{k - 1} \rceil + 1\bigr)}{k + 3}.$$
   - Moreover, if a certificate for $f(0^n) = 0$ has active set containing any line $e_0 \in E$, its $w'$-weight is at least $k^2 + k - 1$ (attained with equality by a single line).

2. **Prime-order lower bound (all primes $p = k - 1 \ge 5$, via Blokhuis 1994):**
   For $\mathrm{PG}(2, p)$ with any Hall labeling $\ell$:
   $$\mathrm{C}((f, w'), 0^n) \ge k^2 + \frac{k}{2} + 1, \qquad \mathrm{C}((f, w), 0^n) \ge \frac{2k^2 + k + 2}{k + 3}.$$

3. **Exact tightness (refuting $\mathrm{C}((f, w'), 0^n) \ge k^2 + k - 1$ for general Hall labelings):**
   There exist explicit valid Hall labelings of $\mathrm{PG}(2, 4)$, $\mathrm{PG}(2, 5)$, and $\mathrm{PG}(2, 7)$ achieving exact equality in (1) and (2):
   - $\mathrm{PG}(2, 4)$ ($k = 5$, $n = 21$): $\mathrm{C}((f, w'), 0^{21}) = 28 = k^2 + \lceil\sqrt{k-1}\rceil + 1 < 29 = k^2 + k - 1$ (Baer subplane of size $7$).
   - $\mathrm{PG}(2, 5)$ ($k = 6$, $n = 31$): $\mathrm{C}((f, w'), 0^{31}) = 40 = k^2 + \frac{k}{2} + 1 < 41 = k^2 + k - 1$ (projective triangle of size $9$).
   - $\mathrm{PG}(2, 7)$ ($k = 8$, $n = 57$): $\mathrm{C}((f, w'), 0^{57}) = 69 = k^2 + \frac{k}{2} + 1 < 71 = k^2 + k - 1$ (projective triangle of size $12$).

4. **Exponent comparison against BHT17's $w'(i) = i$ bound ($\frac{\log(38/3)}{\log 8} \approx 1.22099$):**
   For every $k \ge 3$ ($q = k - 1 \ge 2$), the normalized exponent guaranteed by (1)–(2) is strictly less than $\frac{\log(38/3)}{\log 8}$ (peaking at $k = 4$ with $\frac{\log(38/7)}{\log 4} < \frac{\log(38/3)}{\log 8}$, i.e., $38^3 \cdot 9 = 493848 < 495292 = 38^2 \cdot 7^3$), and for every $k \ge 12$ even the line upper bound $k^2 + k - 1$ yields exponent strictly below $\frac{\log(38/3)}{\log 8}$.

*(Remark: For any additive shift $w'_c(i) = i + c$ with $c \ge 0$, the exact same proof gives $\mathrm{C}((f, w'_c), 0^n) \ge c \cdot b(\Pi) + k^2 - k + 1$, where $b(\Pi)$ is the minimum blocking-set size of $\Pi$, strictly improving over $w'(i) = i$ whenever $c \ge 1$. Written proof, internally audited: Gate 2 `PASS`, blind check `PASS`, blind audit `PASS` in `AUDIT.md`, Gate 3 `PASS` in `notes/gate3-receipt.md`; not externally peer-reviewed or Lean-checked.)*

---

## Proof

### Lemma 1 (Reformulation via Threshold Covers and Blocking Sets)

Let $S = \prod_{v \in V} S_v$ be a certificate for $f(0^n) = 0$ (so $0 \in S_v$ for all $v$). For each $v \in V$, define
$$r_v := \begin{cases} 0 & \text{if } S_v = \{0\} \cup [k], \\ \max([k] \setminus S_v) & \text{otherwise.} \end{cases}$$
Let $A := \{v \in V : r_v \ge 1\}$ be the **active set** of $S$. Then:
1. $w'(S) = |A| + \sum_{v \in A} r_v$.
2. Replacing each $S_v$ by $S'_v := \{0\} \cup \{i \in [k] : i > r_v\}$ leaves $r_v$ and $w'(S)$ unchanged and yields a valid certificate $S'$ for $f(0^n) = 0$.
3. $S'$ certifies $f(0^n) = 0$ if and only if every line $e \in E$ contains some vertex $v \in e$ with $\ell(v, e) \le r_v$. In particular, $A$ is a **blocking set** of $\Pi$ (every line meets $A$), and
   $$\sum_{v \in A} r_v \ge |E| = n = k^2 - k + 1.$$

*Proof.* (1) Directly from `def:weight-scheme`, since $w'(i) = i + 1$ is strictly increasing on $[k]$. (2) Every $i \in [k]$ with $i \le r_v$ can be removed from $S_v$ without changing $\max([k] \setminus S_v) = r_v$ (and removing elements preserves $0 \in S_v$ and can only keep $S$ a valid certificate for $f(0^n) = 0$). Setting $S''_v := S_v \cap S'_v \subseteq S_v$ preserves $0 \in S''_v$ and $w'(S''_v) = w'(S_v)$; in fact, if $r$ satisfies (3) then $S'_v$ itself certifies $f(0^n) = 0$, and conversely if $S$ certifies $f(0^n) = 0$ then for every $e \in E$, since $S$ rules out the all-$\ell(\cdot, e)$ assignment on $e$, some $v \in e$ has $\ell(v, e) \notin S_v$, hence $\ell(v, e) \le r_v$ (and in particular $r_v \ge 1$, so $v \in A$). (3) Each vertex $v \in A$ satisfies $\ell(v, e) \le r_v$ for exactly $r_v$ lines $e \ni v$ (as $e \mapsto \ell(v, e)$ is a bijection onto $[k]$). Since every line $e \in E$ is covered by at least one $v \in A$, counting covered incidences gives $\sum_{v \in A} r_v \ge |E| = n = k^2 - k + 1$. $\blacksquare$

*(Note: The proof of Lemma 1 also yields the elementary bound $|A| \ge k$ since $k |A| \ge \sum_{v \in A} r_v \ge k^2 - k + 1 > k(k - 1)$, giving $\mathrm{C}((f, w'), 0^n) \ge k^2 + 1$ with zero further work.)*

### Lemma 2 (Active Sets Containing a Line)

If a threshold cover $r : V \to \{0, \dots, k\}$ has active set $A$ containing some line $e_0 \in E$, then
$$w'(r) = |A| + \sum_{v \in A} r_v \ge k^2 + k - 1.$$
Moreover, for every projective plane $\Pi$ and every Hall labeling $\ell$, there exists a threshold cover with $A = e_0$ and weight exactly $k^2 + k - 1$.

*Proof.* For each $v \in e_0$, write $j_v := \ell(v, e_0) \in [k]$ and let $s_v := k - r_v$ be the number of lines through $v$ not covered by $v$. By the Hall labeling property, $\{j_v : v \in e_0\} = [k]$, so there is a unique vertex $v^* \in e_0$ with $j_{v^*} = k$.

First, setting $r_v := k$ for all $v \in e_0 \setminus \{v^*\}$, $r_{v^*} := k - 1$, and $r_v := 0$ for all $v \notin e_0$ covers $e_0$ (via any $v \in e_0 \setminus \{v^*\}$, since $k \ge 3 > 1$) and every line $e \neq e_0$ (since $e$ meets $e_0$ in a unique vertex $v$, and $\ell(v, e) \le k$ for $v \neq v^*$ while $\ell(v^*, e) \le k - 1$). Its weight is $k + (k - 1)k + (k - 1) = k^2 + k - 1$.

Now consider any threshold cover $r$ whose active set $A$ contains $e_0$, and set $T := A \setminus e_0$ and $t := |T| \ge 0$. For each $v \in e_0$, let $s'_v$ be the number of lines **distinct from $e_0$** through $v$ not covered by $v$, and set $s' := \sum_{v \in e_0} s'_v$.
- Every line $e \neq e_0$ meets $e_0$ in a unique vertex $v$, so the sets of lines $\neq e_0$ missed by distinct vertices of $e_0$ are pairwise disjoint. Each such missed line must be covered by some vertex $u \in T$, so $\sum_{u \in T} r_u \ge s'$.
- Moreover, each vertex $u \in T$ lies on a unique line through any given $v \in e_0$, so $T$ covers at most $t$ lines through $v$; hence $s'_v \le t$ for every $v \in e_0$.
- Notice that $s_v = s'_v + \mathbf{1}[r_v < j_v]$ for every $v \in e_0$. Let $c_0 := |\{v \in e_0 : r_v < j_v\}|$. Whenever $v \in e_0$ satisfies $r_v < j_v$, all lines through $v$ with labels $j_v + 1, \dots, k$ are distinct from $e_0$ and missed by $v$, so $k - j_v \le s'_v \le t$, i.e., $j_v \ge k - t$. Because $\{j_v : v \in e_0\} = [k]$, there are at most $t + 1$ such vertices (namely $j_v \in \{k - t, \dots, k\}$), so $c_0 \le t + 1$.

Therefore $\sum_{v \in e_0} s_v = s' + c_0 \le s' + t + 1$, and hence
$$w'(r) = (k + t) + \sum_{v \in e_0} (k - s_v) + \sum_{u \in T} r_u \ge (k + t) + k^2 - (s' + t + 1) + s' = k^2 + k - 1.$$
(When $t = 0$, this matches the unique tight single-line construction above.) $\blacksquare$

### Lemma 3 (Bruen's Blocking-Set Bound, Self-Contained)

Let $\Pi = (V, E)$ be a projective plane of order $q \ge 2$, and let $A \subseteq V$ be a **nontrivial** blocking set (every line meets $A$, and $A$ contains no line). Then
$$|A| \ge q + \lceil \sqrt{q} \rceil + 1.$$

*Proof.* Write $|A| = q + t$, and let $s_e := |e \cap A|$ for each $e \in E$. Since $A$ is a nontrivial blocking set, $1 \le s_e \le q$ for every $e \in E$. Choose any line $e \in E$ with $s_e \ge 1$. Since $s_e \le q < q + 1 = |e|$, there exists a point $v \in e \setminus A$. The $q$ lines through $v$ other than $e$ are pairwise disjoint outside $v$ and each intersects $A \setminus e$ in at least one point; hence $|A| - s_e = |A \setminus e| \ge q$, so $s_e \le |A| - q = t$ (and in particular $t \ge 1$).

Therefore $1 \le s_e \le t$ for every $e \in E$, which implies $(s_e - 1)(t - s_e) \ge 0$ for every $e \in E$. Double-counting incidences and ordered pairs of distinct points in $A$ gives:
$$\sum_{e \in E} s_e = |A|(q + 1), \qquad \sum_{e \in E} s_e(s_e - 1) = |A|(|A| - 1), \qquad \sum_{e \in E} s_e^2 = |A|(|A| + q).$$
Summing $(s_e - 1)(t - s_e) = (t + 1) s_e - s_e^2 - t$ over all $|E| = q^2 + q + 1$ lines and substituting $|A| = q + t$:
\begin{align*}
0 &\le (t + 1)(q + t)(q + 1) - (q + t)(2q + t) - t(q^2 + q + 1) \\
  &= (q + t)\bigl((t + 1)(q + 1) - (2q + t)\bigr) - t(q^2 + q + 1) \\
  &= (q + t)(qt - q + 1) - (q^2 t + qt + t) \\
  &= q(t^2 - 2t + 1 - q) = q\bigl((t - 1)^2 - q\bigr).
\end{align*}
Since $q > 0$, we obtain $(t - 1)^2 \ge q$. Since $t \ge 1$ is an integer, $t - 1 \ge \lceil \sqrt{q} \rceil$, so $|A| = q + t \ge q + \lceil \sqrt{q} \rceil + 1$. $\blacksquare$

### Proof of Parts (1) and (2) of the Main Theorem

Let $r : V \to \{0, \dots, k\}$ be any threshold cover with active set $A$.
- If $A$ contains a line, Lemma 2 gives $w'(r) \ge k^2 + k - 1$.
- If $A$ contains no line (so $A$ is a nontrivial blocking set of order $q = k - 1$):
  - By Lemma 3, $|A| \ge q + \lceil\sqrt{q}\rceil + 1 = k + \lceil\sqrt{k-1}\rceil$. Combined with Lemma 1(3) ($\sum_{v \in A} r_v \ge k^2 - k + 1$), we obtain
    $$w'(r) = |A| + \sum_{v \in A} r_v \ge k^2 + \lceil\sqrt{k-1}\rceil + 1.$$
    For $k = 3$ ($q = 2$), $\lceil\sqrt{2}\rceil = 2$ gives $12 > 11 = k^2 + k - 1$; for $k = 4$ ($q = 3$), $\lceil\sqrt{3}\rceil = 2$ gives $19 = k^2 + k - 1$. Together with the single-line construction in Lemma 2, this gives exact equality $\mathrm{C}((f, w'), 0^n) = k^2 + k - 1$ for $k \in \{3, 4\}$. For $k \ge 5$, note $\lceil\sqrt{k-1}\rceil + 1 \le k - 1$ (since $k - 2 \ge 3$ and $(k - 2)^2 - (k - 1) = k^2 - 5k + 5 > 0$ for all $k \ge 4$, so $\lceil\sqrt{k-1}\rceil \le k - 2$), hence $\min(k^2 + k - 1,\; k^2 + \lceil\sqrt{k-1}\rceil + 1) = k^2 + \lceil\sqrt{k-1}\rceil + 1$.
  - If $\Pi = \mathrm{PG}(2, p)$ for a prime $p = k - 1 \ge 5$, Blokhuis's theorem (A. Blokhuis, *"On the size of a blocking set in $\mathrm{PG}(2, p)$"*, *Combinatorica* 14(1):111–114, 1994) gives $|A| \ge \frac{3}{2}(p + 1) = \frac{3}{2} k$. Combined with Lemma 1(3), $w'(r) \ge k^2 + \frac{k}{2} + 1$. Since $\frac{k}{2} + 1 \le k - 1$ for $k \ge 4$, we obtain $\mathrm{C}((f, w'), 0^n) \ge k^2 + \frac{k}{2} + 1$.

Dividing by $(k + 3)/2$ gives the stated lower bounds for $w$.

### Proof of Part (3) (Exact Tightness Certificates)

Explicit valid Hall labelings $\ell$ and threshold covers $r$ are stored in [certs.json](file:///home/antigravity/kolinhuang0427/open-math/targets/bht-1605.07084-projplane-weights/certs.json) and verified deterministically by [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/bht-1605.07084-projplane-weights/verify.py):
- **$\mathrm{PG}(2, 4)$ ($k = 5, n = 21$):** Cyclic difference set $D = \{0, 1, 4, 14, 16\} \pmod{21}$ with Baer subplane $B = \{0, 3, 6, 9, 12, 15, 18\}$ ($|B| = 7$: $7$ secants of size $3$, $14$ tangents). Setting $r_v = 3$ for all $v \in B$ (each vertex has $2$ tangents labeled $\{1, 2\}$ and $3$ secants labeled $\{3, 4, 5\}$) covers every line and achieves $w'(r) = 7 \cdot 4 = 28 = k^2 + \lceil\sqrt{k-1}\rceil + 1 < 29$. Combined with Part (1), $\mathrm{C}((f, w'), 0^{21}) = 28$ exactly.
- **$\mathrm{PG}(2, 5)$ ($k = 6, n = 31$):** Projective triangle $S$ of size $9$ ($13$ secants, $18$ tangents, $2$ tangents per point of $S$). Thresholds $r_v = 4$ on $4$ points and $r_v = 3$ on $5$ points give $w'(r) = 4 \cdot 5 + 5 \cdot 4 = 40 = k^2 + \frac{k}{2} + 1 < 41$. Combined with Part (2), $\mathrm{C}((f, w'), 0^{31}) = 40$ exactly.
- **$\mathrm{PG}(2, 7)$ ($k = 8, n = 57$):** Projective triangle $S$ of size $12$ ($21$ secants, $36$ tangents, $3$ tangents per point of $S$). Thresholds $r_v = 5$ on $9$ points and $r_v = 4$ on $3$ points give $w'(r) = 9 \cdot 6 + 3 \cdot 5 = 69 = k^2 + \frac{k}{2} + 1 < 71$. Combined with Part (2), $\mathrm{C}((f, w'), 0^{57}) = 69$ exactly.

### Proof of Part (4) (Exponent Comparison Against $\frac{\log(38/3)}{\log 8} \approx 1.22099$)

Let $\alpha^* := \frac{\log(38/3)}{\log 8}$. For any $k \ge 3$ and normalized bound $v_k := \frac{2 b_k}{k + 3}$, we check $\frac{\log v_k}{\log k} < \alpha^*$ (equivalently $v_k < k^{\alpha^*}$):
- **$k = 3$:** $b_3 = 11$, $v_3 = 11/3$. Note $3^6 = 729$, $8^3 = 512$, and in `verify.py` we verify exact integer inequalities $(2 b_k)^{M} < k^{E} (k + 3)^{M}$ with rational lower bound $E/M = 12209/10000 < \alpha^*$ (since $(38/3)^{10000} > 8^{12209}$, verified in exact integer arithmetic!).
- **$k = 4$:** $b_4 = 19$, $v_4 = 38/7$. Since $4^3 = 8^2$, $\frac{\log(38/7)}{\log 4} < \frac{\log(38/3)}{\log 8} \iff (38/7)^3 < (38/3)^2 \iff 38 \cdot 9 = 342 < 343 = 7^3$. *(Indeed $38 \cdot 9 = 342 < 343 = 7^3$ — a 1-line proof!)*
- **$k = 5, \dots, 11$:** Using $b_k = k^2 + \lceil\sqrt{k-1}\rceil + 1$ (from (1)), `verify.py` checks exact integer inequality $(2 b_k)^{10000} < k^{12209}(k + 3)^{10000}$ for every $k \in \{3, \dots, 11\}$ (and likewise for the prime-order Blokhuis bound $b_k = k^2 + \frac{k}{2} + 1$ at $k = 6, 8$).
- **$k \ge 12$:** Even the larger line bound $b_k = k^2 + k - 1$ satisfies $v_k = \frac{2(k^2 + k - 1)}{k + 3} < 2k$ (since $k^2 + k - 1 < k^2 + 3k$). At $k = 12, \dots, 23$, `verify.py` verifies the exact integer inequality $(2 b_k)^{100} < k^{122} (k + 3)^{100}$. For all $k \ge 24$, we have $2^{100} < 24^{22} \le k^{22}$ (verified in exact integer arithmetic), hence $2k < k^{1.22} < k^{\alpha^*}$, so $v_k < 2k < k^{\alpha^*}$ for all $k \ge 24$. $\blacksquare$

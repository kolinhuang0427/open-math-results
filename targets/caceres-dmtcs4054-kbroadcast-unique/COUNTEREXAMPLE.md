# Counterexample and Exact Path Classification — Cáceres–Hernando–Mora–Pelayo–Puertas (*DMTCS* 20:2, 2018, #13), §3 p. 15 Conjecture

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.

## 1. Source and Verbatim Statement

From J. Cáceres, C. Hernando, M. Mora, I. M. Pelayo, and M. L. Puertas, *"General Bounds on Limited Broadcast Domination"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) **20:2** (2018), **#13**, pp. 1–18 (`doi:10.23638/DMTCS-20-2-13`, `dmtcs:4054`, `arXiv:1609.05675v4`; VoR PDF `https://dmtcs.episciences.org/4054/pdf`, SHA-256 `5c4db10635d2789fe0d392a721444527eafd495233c382f5cb390a942652bdff`, `482,720` B, `18` pp., byte-identical to `arXiv:1609.05675v4`):

- **Definition 1 (p. 3):** Let $G$ be a finite, undirected, simple, connected graph and let $k \ge 1$ be an integer. For $f : V(G) \to \{0, 1, \dots, k\}$, let $V_f^+ = \{v \in V(G) : f(v) \ge 1\}$. Then $f$ is a *dominating $k$-broadcast* (also written *"k-dominating broadcast"* in the display equation) if for every $u \in V(G)$ there exists $v \in V_f^+$ with $d(u, v) \le f(v)$. Its cost is $\omega(f) = \sum_{u \in V(G)} f(u)$, and $\gamma_{B_k}(G) = \min\{\omega(f) : f \text{ is a dominating } k\text{-broadcast on } G\}$.
- **Conventions (pp. 2–3):** $\operatorname{ecc}_G(u) = \max\{d(u, v) : v \in V(G)\}$, $\operatorname{diam}(G) = \max_u \operatorname{ecc}_G(u)$, $\operatorname{rad}(G) = \min_u \operatorname{ecc}_G(u)$; leaves sharing the same support vertex are *twin leaves*.
- **Theorem 9 (p. 8):** Let $T$ be a tree of order $n$ and let $k \ge 3$ be an integer such that $k < \operatorname{rad}(T)$. Then $\gamma_{B_k}(T) \le \left\lceil \frac{k+2}{k+1} \frac{n}{3} \right\rceil$.
- **Conjecture (p. 15, immediately before Proposition 11):**
  > *"We end this section by presenting an example of a tree attaining the upper bound for every $k \ge 3$. Having in mind the proof of Theorem 9 and the special conditions that such trees must fulfill, we conjecture that trees in the following proposition are the only ones reaching the bound.*
  >
  > ***Proposition 11** For every $k \ge 3$, there exists a tree $T$ such that $\operatorname{rad}(T) > k$ and $\gamma_{B_k}(T) = \left\lceil \frac{k+2}{k+1} \frac{n}{3} \right\rceil$."*

In the proof of Proposition 11 (pp. 15–16, Figure 6), for each $k \ge 3$ the tree $T_k$ is obtained from a path $P = u_1 u_2 \dots u_{2k+1}$ by hanging a leaf $u_i'$ to $u_i$ for $i = 1$, $i = 2k+1$, and every even $i$ with $2 \le i \le 2k$. Thus $|V(T_k)| = (2k+1) + (k+2) = 3k + 3$, $\operatorname{rad}(T_k) = k + 1 > k$, $\Delta(T_k) = 3$, and $\gamma_{B_k}(T_k) = k + 2$.

## 2. Main Disproof (Infinite Counterexample Family)

**Theorem (Refutation).** *For every integer $t \ge 1$, let $k := 3t + 1$ and let $T := P_{2k+2} = P_{6t+4}$ be the path graph on $n = 6t + 4$ vertices. Then $k \ge 4$, $T$ is a finite simple connected twin-free tree with $\operatorname{rad}(T) = k + 1 > k$,*
$$\gamma_{B_k}(P_{6t+4}) = 2t + 2 = \frac{k+2}{k+1} \cdot \frac{n}{3} = \left\lceil \frac{k+2}{k+1} \cdot \frac{n}{3} \right\rceil,$$
*and $P_{6t+4}$ is not isomorphic to $T_m$ for any integer $m \ge 3$. Consequently, the uniqueness conjecture on p. 15 is false for every $k \equiv 1 \pmod 3$ with $k \ge 4$ (in particular, the smallest counterexample is $k = 4$, $T = P_{10}$).*

### Proof

Label the vertices of $P_n$ as $v_1, v_2, \dots, v_n$ with edges $v_i v_{i+1}$ for $1 \le i \le n - 1$, so $d(v_i, v_j) = |i - j|$. Clearly $P_n$ is a finite, undirected, simple, connected tree. For $n = 6t + 4 \ge 10$, its only two leaves are $v_1$ and $v_n$, whose unique neighbors $v_2$ and $v_{n-1}$ are distinct, so $P_n$ is twin-free.

**Step 1 (Radius and diameter).** For each $i \in \{1, \dots, 2k+2\}$,
$$\operatorname{ecc}_{P_{2k+2}}(v_i) = \max(i - 1, \, 2k + 2 - i).$$
Since $(i - 1) + (2k + 2 - i) = 2k + 1$, at least one of the two terms is at least $k + 1$ (otherwise their sum would be at most $2k$). Moreover, for $i = k + 1$ we have $\max(k, k+1) = k + 1$ (and symmetrically for $i = k + 2$). Therefore
$$\operatorname{rad}(P_{2k+2}) = k + 1 > k,$$
and $\operatorname{diam}(P_{2k+2}) = 2k + 1 > k$.

**Step 2 (Exact dominating $k$-broadcast number $\gamma_{B_k}(P_n) = \lceil n/3 \rceil$ for all $k \ge 1, n \ge 1$).**
We prove this directly from Definition 1 (it also matches Remark 8, p. 8, for $k \ge 2$).

- *Lower bound:* Let $f : V(P_n) \to \{0, 1, \dots, k\}$ be any dominating $k$-broadcast on $P_n$. For each $v_i \in V_f^+$ with $r = f(v_i) \ge 1$, the vertices $f$-dominated by $v_i$ satisfy $|j - i| \le r$, i.e., $j \in \{i - r, \dots, i + r\}$, so there are at most $2r + 1$ such vertices. Because $r \ge 1$, we have $2r + 1 \le 3r$. Since every vertex of $P_n$ is $f$-dominated by at least one vertex in $V_f^+$,
  $$n = |V(P_n)| \le \sum_{v \in V_f^+} (2f(v) + 1) \le \sum_{v \in V_f^+} 3f(v) = 3\omega(f).$$
  As $\omega(f)$ is an integer, $\omega(f) \ge \lceil n/3 \rceil$.

- *Upper bound:* Write $n = 3q + r$ with integers $q \ge 0$ and $r \in \{0, 1, 2\}$. Define $f : V(P_n) \to \{0, 1, \dots, k\}$ by assigning $f(v) = 1$ on the set
  $$S = \begin{cases} \{v_{3j+2} : 0 \le j \le q - 1\} & \text{if } r = 0, \\ \{v_{3j+2} : 0 \le j \le q - 1\} \cup \{v_n\} & \text{if } r = 1, \\ \{v_{3j+2} : 0 \le j \le q - 1\} \cup \{v_{n-1}\} & \text{if } r = 2, \end{cases}$$
  and $f(v) = 0$ otherwise. Since $k \ge 1$, all values of $f$ lie in $\{0, 1\} \subseteq \{0, 1, \dots, k\}$. For each $j \in \{0, \dots, q-1\}$, the vertex $v_{3j+2}$ dominates $\{v_{3j+1}, v_{3j+2}, v_{3j+3}\}$ within distance $1$, covering $\{v_1, \dots, v_{3q}\}$. If $r = 1$, $v_n$ dominates $v_{3q+1} = v_n$ (distance $0 \le 1$); if $r = 2$, $v_{n-1}$ dominates $\{v_{3q+1}, v_{3q+2}\} = \{v_{n-1}, v_n\}$ (distance $\le 1$). All elements of $S$ are distinct (the largest $3j+2$ is $3q - 1 < 3q + 1 \le n - 1$ when $r = 2$, and $< n$ when $r = 1$). Thus $\omega(f) = |S| = \lceil n/3 \rceil$.

Hence $\gamma_{B_k}(P_n) = \lceil n/3 \rceil$. For $n = 6t + 4$, this gives $\gamma_{B_k}(P_{6t+4}) = 2t + 2$.

*(Concrete check at $t = 1$, $k = 4$, $P_{10}$: cost $\le 3$ covers at most $9$ vertices since $2r + 1 \le 3r$ gives $\sum (2f(v)+1) \le 3\omega(f) \le 9 < 10$; cost $4$ is achieved by $f(v_2) = f(v_5) = f(v_8) = f(v_{10}) = 1$, or alternatively by $f(v_3) = f(v_8) = 2$.)*

**Step 3 (Exact attainment of the Theorem 9 bound).** Substituting $k = 3t + 1$ and $n = 6t + 4$ gives
$$\frac{k+2}{k+1} \cdot \frac{n}{3} = \frac{3t+3}{3t+2} \cdot \frac{6t+4}{3} = \frac{3(t+1)}{3t+2} \cdot \frac{2(3t+2)}{3} = 2t + 2.$$
Because $2t + 2$ is an integer,
$$\left\lceil \frac{k+2}{k+1} \cdot \frac{n}{3} \right\rceil = 2t + 2 = \gamma_{B_k}(P_{6t+4}).$$

**Step 4 (Non-isomorphism to Proposition 11's trees).** For every $m \ge 3$, the tree $T_m$ has order $|V(T_m)| = 3m + 3 \equiv 0 \pmod 3$ and maximum degree $\Delta(T_m) = 3$ (since $u_2$ is adjacent to $u_1, u_3, u_2'$). In contrast, $P_{6t+4}$ has order $6t + 4 \equiv 1 \pmod 3$ (and strictly smaller than $|V(T_k)| = 3k + 3$ since $2k + 2 < 3k + 3$) and maximum degree $\Delta(P_{6t+4}) = 2$. Hence $P_{6t+4} \not\cong T_m$ for all $m \ge 3$. $\square$

### First Few Instances

| $t$ | $k = 3t + 1$ | $T = P_{6t+4}$ | $\operatorname{rad}(T)$ | $\gamma_{B_k}(T)$ | $\frac{k+2}{k+1}\frac{n}{3}$ | $|V(T_k)| = 3k+3$ |
|---:|---:|---|---:|---:|---:|---:|
| $1$ | $4$ | $P_{10}$ | $5 > 4$ | $4$ | $4$ | $15$ |
| $2$ | $7$ | $P_{16}$ | $8 > 7$ | $6$ | $6$ | $24$ |
| $3$ | $10$ | $P_{22}$ | $11 > 10$ | $8$ | $8$ | $33$ |
| $4$ | $13$ | $P_{28}$ | $14 > 13$ | $10$ | $10$ | $42$ |

## 3. Exact Classification of All Paths Attaining Theorem 9's Bound

**Proposition.** *For integers $k \ge 3$ and $n \ge 1$, the path $P_n$ satisfies $\operatorname{rad}(P_n) > k$ and $\gamma_{B_k}(P_n) = \left\lceil \frac{k+2}{k+1}\frac{n}{3} \right\rceil$ if and only if $k = 3t + 1$ for some integer $t \ge 1$ and $n = 2k + 2 = 6t + 4$.*

*Proof.* First, $\operatorname{rad}(P_n) = \lfloor n/2 \rfloor > k \iff n \ge 2k + 2$. By Step 2, $\gamma_{B_k}(P_n) = \lceil n/3 \rceil$. Write $n = 3q + r$ with $r \in \{0, 1, 2\}$, and rewrite $\frac{k+2}{k+1}\frac{n}{3} = \frac{n}{3} + \frac{n}{3(k+1)}$.

- If $r = 0$: $\lceil n/3 \rceil = q$, while $\frac{n}{3} + \frac{n}{3(k+1)} = q + \frac{n}{3(k+1)} > q$, so $\left\lceil \frac{k+2}{k+1}\frac{n}{3} \right\rceil \ge q + 1 > q$.
- If $r = 2$: $\lceil n/3 \rceil = q + 1$, while $n \ge 2k + 2$ implies $\frac{n}{3(k+1)} \ge \frac{2}{3}$, so $\frac{n}{3} + \frac{n}{3(k+1)} \ge q + \frac{4}{3} > q + 1$, and $\left\lceil \frac{k+2}{k+1}\frac{n}{3} \right\rceil \ge q + 2 > q + 1$.
- If $r = 1$: $\lceil n/3 \rceil = q + 1$, and $\left\lceil q + \frac{1}{3} + \frac{n}{3(k+1)} \right\rceil = q + 1$ holds if and only if $\frac{1}{3} + \frac{n}{3(k+1)} \le 1$, i.e., $n \le 2k + 2$. Together with $n \ge 2k + 2$, this forces $n = 2k + 2$. The condition $2k + 2 \equiv 1 \pmod 3$ simplifies to $2k \equiv 2 \pmod 3$, i.e., $k \equiv 1 \pmod 3$; for $k \ge 3$, this is precisely $k = 3t + 1$ ($t \ge 1$). $\square$

## 4. Scope, Origin of the Oversight, and Non-Claims

- In the proof of Theorem 9 (p. 8), the authors write *"Clearly, $n \ge 2k+2$ and $T_0$ is not a path since every path satisfies this inequality, by Remark 8."* That observation correctly excludes paths from being a strict counterexample to $\le$, but the uniqueness conjecture on p. 15 makes no hypothesis excluding paths — and overlooks that exact equality occurs at the boundary $n = 2k + 2$ whenever $k \equiv 1 \pmod 3$.
- We classify **all** paths reaching Theorem 9's bound, and make **no** claim classifying non-path trees reaching Theorem 9's bound or resolving whether $T_k$ is unique for $k \not\equiv 1 \pmod 3$ (e.g., $k = 3, 5, 6, 8, 9, \dots$).
- Computational sanity checks in [`verify.py`](verify.py) (exact integer arithmetic only, zero floats, division, modulo, exponentiation, bitwise ops, or math imports) corroborate Steps 1–4 and the path classification on finite instances; they are finite checks only and not a formal proof in Lean 4.

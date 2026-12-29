# Disproof of Chandran–Mathew (*DMTCS* 15:2, 2013) §4 Open Question for All $m \ge 3$ and $k \ge 6$

*Disclaimer: This counterexample and proof are not externally peer-reviewed and not formalized in Lean 4.*

## Main Theorem

Let $G$ be a simple finite bipartite graph, let $C(G)$ denote the length of a longest induced cycle (hole) in $G$ (with $C(G) = 0$ if $G$ is acyclic), and for any positive integer $m$, let $G^{[m]}$ denote the $m$-th bipartite power of $G$: $V(G^{[m]}) = V(G)$ and $uv \in E(G^{[m]})$ iff $d_G(u, v)$ is odd and $d_G(u, v) \le m$. Note that $G^{[m]} = G^{[m+1]}$ for every odd integer $m \ge 1$.

**Theorem 1.** *For every integer $m \ge 3$ and every integer $k \ge 6$, there exist infinitely many simple, connected, bipartite graphs $G$ such that $G^{[m]}$ is $k$-chordal ($C(G^{[m]}) = 6$) while $G^{[m+2]}$ is not $k$-chordal (in fact $C(G^{[m+2]}) \ge r$ for arbitrarily large even $r \ge 6$).*

Thus the answer to the §4 open question of Chandran and Mathew (*DMTCS* **15:2**, 2013, p. 57, `doi:10.46298/dmtcs.609`) is **NO** for all $m \ge 3$ and $k \ge 6$, with an unbounded chordality gap. (By Theorem 4 of Chandran–Mathew 2013, the answer is **YES** for $m \in \{1, 2\}$ and all $k \ge 4$. The regime $k \in \{4, 5\}$, $m \ge 3$ is not claimed here. Note that Paul and Das, *Advances and Applications in Discrete Mathematics* **43**(2):167–181, Feb. 2026, `doi:10.17654/0974165826012` / `arXiv:2404.17279v2`, conclude with a one-sentence unproved affirmative claim for $k > 4$ referencing a nonexistent "Theorem 5"; Theorem 1 directly refutes that claim for all $m \ge 3$ and $k \ge 6$.)

---

## 1. Construction of $G_{m, r}$

First assume $m \ge 3$ is **odd**. Set $s := m + 2$ (so $s \ge 5$ is odd) and let $r \ge 6$ be any **even** integer. Put $L := sr$ (even) and $q := (s - 1)/2$ (so $q \ge 2$).

Define $G = G_{m, r} = (V, E)$ with $|V| = L + 2q = sr + (s - 1)$ vertices:
- **Ring vertices:** $R := \{0, 1, \dots, L - 1\}$, forming an even cycle $C_L$ with edges $\{v, (v + 1) \bmod L\}$ for all $v \in R$.
- **Hub vertices:** For each $d \in \{1, 2, \dots, q\}$, two hubs $h_{d, 0}$ and $h_{d, 1}$.
- **Hub edges:** For each $d \in \{1, \dots, q\}$ and each $v \in R$ with $(v \bmod s) \in \{d, s - d\}$:
  - if $v$ is odd, add edge $\{h_{d, 0}, v\}$;
  - if $v$ is even, add edge $\{h_{d, 1}, v\}$.

(No edges join two hubs, and no hub is joined to any vertex with $v \bmod s = 0$.)

**Bipartiteness, simplicity, connectedness.** Color each $v \in R$ by $v \bmod 2$, each $h_{d, 0}$ by $0$ (even), and each $h_{d, 1}$ by $1$ (odd). Since $L$ is even, every ring edge joins opposite colors, and by definition every hub edge joins opposite colors. The sets $\{d, s - d\}$ ($1 \le d \le q$) are pairwise disjoint, so every ring vertex has at most one hub neighbor and no parallel edges or loops exist. The spanning ring $C_L$ connects all of $R$, and each hub $h_{d, p}$ has exactly $r$ neighbors in $R$ ($2r$ combined for $h_{d, 0}$ and $h_{d, 1}$, since $s$ is odd so $ts + d$ and $ts + s - d$ have opposite parity), so $G$ is connected.

Write the ring indices modulo $L$, and write each $v \in R$ uniquely as $v = ts + \rho$ with $t \in \{0, \dots, r - 1\}$ (its *block*) and $\rho \in \{0, \dots, s - 1\}$ (its *residue*). Partition the even and odd color classes of $G$ as:
- Even side: $X_0 = \{\rho = 0, t \text{ even}\}$, $A_1 = \{\rho \in \{1, s-1\}, v \text{ even}\}$, $A_2 = \{\rho \in \{2, \dots, s-2\}, v \text{ even}\}$, $h_0 := h_{1, 0}$, and $H_0^{\ge 2} := \{h_{d, 0} : 2 \le d \le q\}$.
- Odd side: $X_1 = \{\rho = 0, t \text{ odd}\}$, $B_1 = \{\rho \in \{1, s-1\}, v \text{ odd}\}$, $B_2 = \{\rho \in \{2, \dots, s-2\}, v \text{ odd}\}$, $h_1 := h_{1, 1}$, and $H_1^{\ge 2} := \{h_{d, 1} : 2 \le d \le q\}$.

For convenience, write $X := X_0 \cup X_1 = \{sj : 0 \le j \le r - 1\}$.

---

## 2. Exact Hub-Distance Potential

For every hub $h = h_{d, p}$ ($1 \le d \le q$, $p \in \{0, 1\}$), define
$$f(h_{d, p}) := \begin{cases} d + 1 & \text{if } d \equiv 1 - p \pmod{2}, \\ s - d + 1 & \text{if } d \equiv p \pmod{2}, \end{cases} \qquad \rho(h) := f(h) - 1 \in \{1, \dots, s - 1\}.$$
Notice that $f(h_{1, 0}) = 2$, $f(h_{1, 1}) = s$, $f(h_{2, 0}) = s - 1$, $f(h_{2, 1}) = 3$, and for every hub $h = h_{d, p}$:
- $\rho(h) \equiv 1 - p \pmod{2}$, and $\{\rho(h), s - \rho(h)\} = \{d, s - d\}$.
- A ring vertex $v = ts + \rho$ is adjacent to $h$ iff either ($t$ is even and $\rho = \rho(h)$) or ($t$ is odd and $\rho = s - \rho(h)$).
  *(Check:* If $t$ is even, $v = ts + \rho(h)$ has parity $\rho(h) \bmod 2 = 1 - p$ and residue in $\{d, s - d\}$. If $t$ is odd, $v = ts + (s - \rho(h))$ has parity $1 + 1 - \rho(h) \equiv \rho(h) \equiv 1 - p \pmod{2}$ since $s$ is odd, and residue in $\{d, s - d\}$. Conversely, for fixed parity $1 - p$ and residue in $\{\rho(h), s - \rho(h)\}$, since $\rho(h)$ and $s - \rho(h)$ have opposite parity, $t$ must be even for $\rho(h)$ and odd for $s - \rho(h)$.*)*

**Lemma 1 (Hub-to-Hub Distance).** *For any two distinct hubs $h', h$,*
$$d_G(h', h) \ge |f(h) - f(h')| + 2.$$

*Proof.* Let $P$ be a shortest path from $h'$ to $h$, and argue by induction on the number $c \ge 0$ of intermediate hubs on $P$.
- If $c \ge 1$, pick an intermediate hub $h'' \notin \{h', h\}$ on $P$. By induction and the triangle inequality,
  $$d_G(h', h) = d_G(h', h'') + d_G(h'', h) \ge \bigl(|f(h'') - f(h')| + 2\bigr) + \bigl(|f(h) - f(h'')| + 2\bigr) \ge |f(h) - f(h')| + 4.$$
- If $c = 0$, then $P = (h', u, \dots, v, h)$ where $u, v \in R$ are joined by a ring arc of length $d_{C_L}(u, v)$. Put $r' := \rho(h')$, $r_0 := \rho(h) \in \{1, \dots, s - 1\}$ (so $|r_0 - r'| = |f(h) - f(h')|$), and write $u = t's + \alpha$, $v = ts + \beta$.
  - If $\alpha = r'$ and $\beta = r_0$, then $t', t$ are both even. If $t' = t$, then $d_{C_L}(u, v) = |r_0 - r'|$ (since $|r_0 - r'| \le s - 2 < L/2$). If $t' \neq t$, the cyclic block gap $g := \min((t - t') \bmod r,\; (t' - t) \bmod r)$ is even and at least $2$, so $d_{C_L}(u, v) \ge gs - |r_0 - r'| \ge 2s - (s - 2) = s + 2 > |r_0 - r'|$.
  - If $\alpha = s - r'$ and $\beta = s - r_0$, then $t', t$ are both odd, and the same bound holds since $|(s - r_0) - (s - r')| = |r_0 - r'|$.
  - If $\alpha = r'$ and $\beta = s - r_0$, then $t'$ is even and $t$ is odd, so $t' \neq t$ and $g := \min((t - t') \bmod r,\; (t' - t) \bmod r)$ is odd:
    - if $t \equiv t' + 1 \pmod{r}$, the forward arc has length $(s - r') + (s - r_0) = 2s - r' - r_0 \ge |r_0 - r'|$ (since $r', r_0 \le s - 1$), and the backward arc has length $(r - 2)s + r' + r_0 > s > |r_0 - r'|$;
    - if $t' \equiv t + 1 \pmod{r}$, the backward arc has length $r' + r_0 \ge |r_0 - r'|$, and the forward arc has length $rs - r' - r_0 = (r - 2)s + 2s - r' - r_0 > s > |r_0 - r'|$;
    - if $g \ge 3$, then since $|\beta - \alpha| = |s - r_0 - r'| \le s - 2$, we have $d_{C_L}(u, v) \ge gs - (s - 2) \ge 2s + 2 > |r_0 - r'|$.
  - The case $\alpha = s - r'$, $\beta = r_0$ is symmetric by swapping $u$ and $v$.
  In every subcase, $d_{C_L}(u, v) \ge |r_0 - r'| = |f(h) - f(h')|$, so $|P| = d_{C_L}(u, v) + 2 \ge |f(h) - f(h')| + 2$. $\square$

*(Remark: Notice why $s \ge 5$ and $r \ge 6$ even make modular wraparound trivial: $t \neq t'$ with equal parity gives $|t - t'| \bmod r \ge 2$, and every residue lies in $[1, s-1]$, so the ring distance across a gap of $g \ge 2$ blocks is at least $(g - 1)s + 2 \ge s + 2 > |r_0 - r'|$. Likewise for opposite-parity $t, t'$, $|t - t'| \bmod r \ge 1$ is odd; if $1$ we get $r_0 + r'$ or $2s - r_0 - r'$, and if $\ge 3$ we get $\ge 2s + 2 > |r_0 - r'|$.)*

**Lemma 2 (Exact Hub Distance from $X_0$ and $X_1$).** *For every hub $h$,*
$$d_G(X_0, h) = f(h) \qquad \text{and} \qquad d_G(X_1, h) = s + 2 - f(h).$$

*Proof.* For $d_G(X_0, h) \le f(h)$: take $0 \in X_0$; vertex $r_0 := \rho(h)$ is adjacent to $h$, giving the path $(0, 1, \dots, r_0, h)$ of length $r_0 + 1 = f(h)$.
For $d_G(X_0, h) \ge f(h)$: let $P$ be a shortest path from $x \in X_0$ to $h$, and let $h'$ be the first hub on $P$. The prefix from $x$ to $h'$ uses only ring vertices before $h'$; writing its ring neighbor of $h'$ as $v = ts + \alpha$, either $t$ is even and $\alpha = \rho(h')$ (so $d_{C_L}(x, v) \ge \rho(h')$, as $x$ is an even multiple of $s$) or $t$ is odd and $\alpha = s - \rho(h')$ (so $d_{C_L}(x, v) \ge \rho(h')$, as the nearest even multiple of $s$ is $(t+1)s$ at distance $\rho(h')$ or $(t-1)s$ at distance $2s - \rho(h')$). Thus $d_G(X_0, h') \ge \rho(h') + 1 = f(h')$. If $h' = h$ we are done; otherwise Lemma 1 gives
$$|P| \ge f(h') + \bigl(|f(h) - f(h')| + 2\bigr) > f(h).$$
For $X_1$, apply the ring shift automorphism $\tau(v) = (v + s) \bmod L$ (which swaps $X_0 \leftrightarrow X_1$ and sends $h_{d, p} \mapsto h_{d, 1 - p}$): note $f(h_{d, 1 - p}) = s + 2 - f(h_{d, p})$, so $d_G(X_1, h_{d, p}) = d_G(X_0, h_{d, 1 - p}) = f(h_{d, 1 - p}) = s + 2 - f(h_{d, p})$. $\square$

---

## 3. Induced $C_r$ in $G_{m, r}^{[m+2]}$

**Proposition 1.** *The ordered tuple $C^* = (0, s, 2s, \dots, (r - 1)s)$ is an induced cycle of length $r$ in $G_{m, r}^{[m+2]}$. Hence $C(G_{m, r}^{[m+2]}) \ge r$.*

*Proof.* Consecutive vertices $sj$ and $s((j + 1) \bmod r)$ have opposite parity (as $s$ is odd) and distance at most $s = m + 2$ along $C_L$, so they are adjacent in $G_{m, r}^{[m+2]}$. Now consider any non-consecutive pair $x_i = si$ and $x_j = sj$ ($j \not\equiv i, i \pm 1 \pmod{r}$). If $i \equiv j \pmod{2}$, they lie in the same color class, so they are non-adjacent in $G_{m, r}^{[m+2]}$. Otherwise, without loss of generality $x_i \in X_0$ and $x_j \in X_1$. Let $P$ be any path from $x_i$ to $x_j$ in $G$:
- If $P$ contains no hub, then $P$ lies on $C_L$, and since $j \not\equiv i \pm 1 \pmod{r}$ and $i \not\equiv j \pmod{2}$, $|j - i| \bmod r \ge 3$, so $|P| \ge 3s > s + 2$.
- If $P$ visits some hub $h$, then by Lemma 2,
  $$|P| \ge d_G(X_0, h) + d_G(h, X_1) = f(h) + \bigl(s + 2 - f(h)\bigr) = s + 2 = m + 4 > m + 2.$$
Hence $d_G(x_i, x_j) \ge m + 4$, so $x_i x_j \notin E(G_{m, r}^{[m+2]})$. $\square$

---

## 4. Proof that $C(G_{m, r}^{[m]}) = 6$

**Lemma 3 (Structure of $G_{m, r}^{[m]}$).** *In $G_{m, r}^{[m]}$:*
1. **Universal hubs:** *Every $h \in H_0^{\ge 2}$ is adjacent to all odd vertices of $G$, and every $h \in H_1^{\ge 2}$ is adjacent to all even vertices of $G$.*
2. **Zero blocks:** *There are no edges between $X_0 \cup \{h_0\}$ and $X_1 \cup \{h_1\}$.*
3. **Complete blocks:** *Each of the nine pairs $(X_0, B_1)$, $(A_1, X_1)$, $(A_1, B_2)$, $(A_1, \{h_1\})$, $(A_2, B_1)$, $(A_2, B_2)$, $(A_2, \{h_1\})$, $(\{h_0\}, B_1)$, $(\{h_0\}, B_2)$ induces a complete bipartite subgraph.*
4. **Matching $A_1$–$B_1$:** *The subgraph induced by $A_1 \cup B_1$ is a perfect matching of size $r$, joining $ts + 1$ and $ts + s - 1$ for each $t \in \{0, \dots, r - 1\}$.*
5. **Structure of $X_0$–$B_2$ (and symmetrically $A_2$–$X_1$):** *Every $v \in B_2$ with $(v \bmod s) \in \{3, \dots, s - 3\}$ (empty when $m = 3$) is adjacent to all of $X_0$; every $v \in B_2$ with $(v \bmod s) \in \{2, s - 2\}$ has degree exactly $1$ in $X_0$ (joining $ts + 2$ [$t$ odd] to $(t+1)s \bmod L$, and $ts + s - 2$ [$t$ even] to $ts$).*

*Proof.* By the ring shift $\tau(v) = (v + s) \bmod L$ (which swaps the two color classes and swaps $X_0 \leftrightarrow X_1$, $A_1 \leftrightarrow B_1$, $A_2 \leftrightarrow B_2$, $h_0 \leftrightarrow h_1$, $H_0^{\ge 2} \leftrightarrow H_1^{\ge 2}$), it suffices to check one side of each symmetric pair. Recall $m = s - 2$ and $s \ge 5$ is odd.

1. Fix $h = h_{d, 0} \in H_0^{\ge 2}$, so $2 \le d \le q = (s - 1)/2$.
   - *Odd ring vertex $v = ts + \rho$:* Since $v$ is odd, $t + \rho \equiv 1 \pmod{2}$.
     - If $\rho \equiv d \pmod{2}$, then $t + d \equiv 1 \pmod{2}$, so $ts + d$ is odd and adjacent to $h$. Thus $d_G(h, v) \le 1 + |\rho - d| \le 1 + \max(d, s - 1 - d) \le s - 2 = m$ (since $2 \le d \le (s - 1)/2$ implies $d \le s - 3$ for $s \ge 5$).
     - If $\rho \equiv 1 - d \pmod{2}$, then $t + s - d \equiv 1 \pmod{2}$, so $ts + s - d$ is odd and adjacent to $h$. Thus $d_G(h, v) \le 1 + |\rho - (s - d)|$. If $\rho \ge 1$, then $|\rho - (s - d)| \le \max(s - d - 1, d - 1) \le s - 3$; if $\rho = 0$, then $d$ is odd so $d \ge 3$, giving $s - d \le s - 3$. In both cases $d_G(h, v) \le s - 2 = m$.
   - *Odd hub $h' = h_{d', 1}$ ($1 \le d' \le q$):*
     - If $d$ and $d'$ have opposite parity, choose even $t$ if $d$ is odd (odd $t$ if $d$ is even): then $ts + d$ is odd (adjacent to $h$) and $ts + d'$ is even (adjacent to $h'$), so $d_G(h, h') \le 2 + |d - d'| \le 2 + (q - 1) = q + 1 \le s - 2 = m$ (since $s \ge 5$).
     - If $d$ and $d'$ have the same parity, then since $d \ge 2$ and $d' \ge 1$, we have $d + d' \ge 4$. Choosing $t$ so $ts + d$ is odd makes $ts + s - d'$ even (adjacent to $h'$), and $d_G(h, h') \le 2 + (s - d - d') \le s - 2 = m$.

2. For $x \in X_0$ and $y \in X_1$: if $y \equiv x \pm s \pmod{L}$, any ring path has length $\ge s = m + 2$, and any path via a hub $h$ has length $\ge f(h) + (s + 2 - f(h)) = s + 2$ by Lemma 2; non-adjacent pairs have $d_G \ge s + 2$ by Proposition 1. By Lemma 2, $d_G(X_0, h_1) = s$ and $d_G(h_0, X_1) = s$. By Lemma 1, $d_G(h_0, h_1) \ge |s - 2| + 2 = s$. All four exceed $m = s - 2$.

3. Every $x \in X_0$ has an odd neighbor $x + 1 \in B_1$ adjacent to $h_0$, so $d_G(x, h_0) = 2$; since $d_G(h_0, v) = 1$ for all $v \in B_1$, we get $(X_0, B_1)$ and $(\{h_0\}, B_1)$ at distance $\le 3 \le m$. By $\tau$, $(A_1, X_1)$ and $(A_1, \{h_1\})$ hold.
   - For $(\{h_0\}, B_2)$: let $v = ts + \rho \in B_2$ (odd, $2 \le \rho \le s - 2$). If $\rho$ is odd, $ts + 1$ is odd and adjacent to $h_0$, giving $d_G(h_0, v) \le 1 + (\rho - 1) = \rho \le s - 2 = m$. If $\rho$ is even, $ts + s - 1$ is odd and adjacent to $h_0$, giving $d_G(h_0, v) \le 1 + (s - 1 - \rho) = s - \rho \le s - 2 = m$. By $\tau$, $(A_2, \{h_1\})$ holds.
   - For $(A_1, B_2)$: let $u \in A_1$ (even) and $v = ts + \rho \in B_2$ (odd, $2 \le \rho \le s - 2$). Put $d := \min(\rho, s - \rho) \in \{2, \dots, q\}$, so $h_{d, 0}$ is adjacent to $v$. Let $u' \in B_2$ be the ring neighbor of $u$ with residue in $\{2, s - 2\}$ (namely $u' = u + 1$ if $u \equiv 1$, or $u' = u - 1$ if $u \equiv s - 1$), in some block $t'$. If $u' = t's + 2$ ($t'$ odd), then $d_G(u', h_{d, 0}) \le d - 1$ (if $d$ is even, via $t's + d$) or $\le s - d - 1$ (if $d$ is odd, via $t's + s - d$); both are $\le s - 4$ (as $2 \le d \le q$ and $s \ge 5$: if $d$ even, $d - 1 \le q - 1 \le s - 4$ since $s \ge 5$; if $d$ odd, $d \ge 3$ so $s - d - 1 \le s - 4$). If $u' = t's + s - 2$ ($t'$ even), the same bound gives $d_G(u', h_{d, 0}) \le s - 4$. Hence $d_G(u, v) \le 1 + (s - 4) + 1 = s - 2 = m$. By $\tau$, $(A_2, B_1)$ holds.
   - For $(A_2, B_2)$: let $u = t's + \rho_u \in A_2$ (even, $2 \le \rho_u \le s - 2$) and $v = ts + \rho_v \in B_2$ (odd, $2 \le \rho_v \le s - 2$). Set $d_v := \min(\rho_v, s - \rho_v) \in \{2, \dots, q\}$, so $v$ is adjacent to $h_{d_v, 0}$. Since $u$ is even, $t' \equiv \rho_u \pmod{2}$. If $\rho_u \not\equiv d_v \pmod{2}$, then $t's + d_v$ is odd and adjacent to $h_{d_v, 0}$, and $|\rho_u - d_v| \le \max(s - 2 - d_v, q - 2) \le s - 4$ (since $d_v \ge 2$ and $s \ge 5$). If $\rho_u \equiv d_v \pmod{2}$, then $t's + s - d_v$ is odd and adjacent to $h_{d_v, 0}$, and $|\rho_u - (s - d_v)| \le \max(s - d_v - 2, (s - 2) - (s - d_v)) = \max(s - d_v - 2, d_v - 2) \le s - 4$. In either case, $d_G(u, v) \le (s - 4) + 1 + 1 = s - 2 = m$.

4. For $u = t's + \rho_u \in A_1$ and $v = ts + \rho_v \in B_1$: each block $t$ contains exactly one vertex of $A_1$ and one of $B_1$ (namely $ts + 1$ and $ts + s - 1$, in order depending on $t \bmod 2$), at distance $s - 2 = m$. For any other pair $(u, v) \in A_1 \times B_1$ ($t' \neq t$), any ring path has length $\ge s = m + 2$ ($\rho_u = \rho_v \implies d_{C_L}(u, v) \ge s$, and $\rho_u \neq \rho_v \implies t' \equiv t \pmod 2$ with $t' \neq t \implies d_{C_L}(u, v) \ge s + 2$), and any path containing a hub $h$ satisfies (since $u$ is adjacent to $h_1$ with $f(h_1) = s$, and $v$ is adjacent to $h_0$ with $f(h_0) = 2$):
   - if $h = h_0$: $d_G(u, h_0) + d_G(h_0, v) \ge (d_G(h_1, h_0) - 1) + 1 \ge s$ by Lemma 1;
   - if $h = h_1$: symmetrically $\ge s$;
   - if $h \notin \{h_0, h_1\}$: by Lemma 1, $d_G(u, h) + d_G(h, v) \ge (d_G(h_1, h) - 1) + (d_G(h_0, h) - 1) \ge (s - f(h) + 1) + (f(h) - 1) = s$.
   Hence $d_G(u, v) \ge s > m$.

5. Let $x \in X_0$ (even) and $v = ts + \rho \in B_2$ (odd, $2 \le \rho \le s - 2$).
   - If $3 \le \rho \le s - 3$ (when $m \ge 5$, so $s \ge 7$):
     - If $\rho$ is odd (so $\rho \le s - 4$, $t$ even): $w := v - 1 = ts + (\rho - 1)$ is even with residue $\rho - 1 \in \{2, \dots, s - 5\}$, so $w$ and $x + (\rho - 1)$ (also even) share a hub $h_{d, 1}$ ($d = \min(\rho - 1, s - \rho + 1) \ge 2$). Thus $d_G(x, v) \le (\rho - 1) + 1 + 1 + 1 = \rho + 2 \le s - 2 = m$.
     - If $\rho$ is even (so $\rho \ge 4$, $t$ odd): $w := v + 1 = ts + (\rho + 1)$ is even with residue $\rho + 1 \in \{5, \dots, s - 2\}$, so $w$ and $(x - (s - \rho - 1)) \bmod L$ (even, residue $\rho + 1$) share a hub $h_{d, 1}$. Thus $d_G(x, v) \le (s - \rho - 1) + 3 = s - \rho + 2 \le s - 2 = m$.
   - If $\rho \in \{2, s - 2\}$: then $v$ is adjacent to $h_{2, 0}$ (which has $f(h_{2, 0}) = s - 1$). Say $v = ts + s - 2$ ($t$ even); the case $v = ts + 2$ ($t$ odd) is symmetric with $(t + 1)s \bmod L$. Then $d_G(ts, v) = s - 2 = m$. For any $x' \in X_0 \setminus \{ts\}$, any ring path has length $\ge s + 2 > m$; any path via $h_{2, 0}$ has length $\ge d_G(X_0, h_{2, 0}) + 1 = (s - 1) + 1 = s > m$ by Lemma 2; and any path via another hub $h \neq h_{2, 0}$ has length $\ge d_G(X_0, h) + (d_G(h, h_{2, 0}) - 1) \ge f(h) + (|s - 1 - f(h)| + 1) \ge s > m$ by Lemmas 1 and 2. $\square$

**Proposition 2.** *$C(G_{m, r}^{[m]}) = 6$ for every odd $m \ge 3$ and every even $r \ge 6$.*

*Proof.* **Lower bound ($C \ge 6$):** Using $L = sr$ with $r \ge 6$ even, consider the $6$-tuple
$$C_6 := (0,\; 1,\; L - 2s,\; L - 2s + m,\; L - 2s + m + 3,\; m)$$
with vertices belonging respectively to $X_0$, $B_1$, $X_0$, $B_2$ (residue $s - 2$), $A_1$ (residue $1$), $B_2$ (residue $s - 2$):
- $0 \in X_0$, $1 \in B_1$, $L - 2s \in X_0$, $L - 2s + m \in B_2$ (since $L - 2s$ is even, $m = s - 2$ is odd, residue $s - 2$), $L - 2s + m + 3 = L - s + 1 \in A_1$ (even, since $r - 1$ and $s$ are odd, residue $1$), $m \in B_2$ (odd, residue $s - 2$). (For $m = 3, s = 5, r = 8, L = 40$, this is $(0, 1, 30, 33, 36, 3)$.)
Check all 9 pairs between the even vertices $\{0, L - 2s, L - s + 1\}$ and odd vertices $\{1, L - 2s + m, m\}$ via Lemma 3:
- Cycle edges (6): $(0, 1) \in X_0 \times B_1$ (edge); $(1, L - 2s) \in B_1 \times X_0$ (edge); $(L - 2s, L - 2s + m)$ (distance $m$, edge); $(L - 2s + m, L - s + 1) \in B_2 \times A_1$ (edge); $(L - s + 1, m) \in A_1 \times B_2$ (edge); $(m, 0)$ (distance $m$, edge).
- Non-edges (3): $(0, L - 2s + m)$ and $(L - 2s, m)$ fail the unique-neighbor rule of Lemma 3(5) (since $0 \neq L - 2s$ as $r \ge 6$); $(L - s + 1, 1)$ fails the matching rule of Lemma 3(4) (since $L - s + 1$ lies in block $r - 1 \neq 0$).
Hence $C_6$ is an induced $6$-cycle in $G_{m, r}^{[m]}$, so $C(G_{m, r}^{[m]}) \ge 6$.

**Upper bound ($C \le 6$):** Suppose for contradiction that $H$ is an induced cycle of length $\ge 8$ in $G_{m, r}^{[m]}$. Write $E_H := V(H) \cap E_G$ and $O_H := V(H) \cap O_G$ for its even and odd parts, so $|E_H| = |O_H| \ge 4$, and every vertex in $H$ has degree exactly $2$ in $H$.
1. By Lemma 3(1), no vertex of $H_0^{\ge 2} \cup H_1^{\ge 2}$ can lie in $H$ (it would have degree $\ge |O_H| \ge 4$ or $|E_H| \ge 4$). Thus $E_H \subseteq X_0 \cup A_1 \cup A_2 \cup \{h_0\}$ and $O_H \subseteq X_1 \cup B_1 \cup B_2 \cup \{h_1\}$.
2. Suppose $E_H \cap A_1 \neq \emptyset$. Set $S_O := X_1 \cup B_2 \cup \{h_1\}$ and $S_E := X_0 \cup A_2 \cup \{h_0\}$. By Lemma 3(3), $A_1$ is complete to $S_O$, so $|O_H \cap S_O| \le 2$; since $|O_H| \ge 4$, we get $|O_H \cap B_1| \ge 2$. By symmetry ($B_1$ is complete to $S_E$), $|E_H \cap S_E| \le 2$ and $|E_H \cap A_1| \ge 2$.
   - If $|E_H \cap A_1| \ge 3$, then $O_H \cap S_O = \emptyset$, so $|O_H \cap B_1| = |O_H| \ge 4 \ge 3$, which by completeness of $B_1$ to $S_E$ forces $E_H \cap S_E = \emptyset$; hence $H \subseteq A_1 \cup B_1$, which is a matching by Lemma 3(4) — impossible for a cycle.
   - Hence $|E_H \cap A_1| = 2$, and symmetrically $|O_H \cap B_1| = 2$. Then $|O_H \cap S_O| = |O_H| - 2 \ge 2$, so pick two distinct vertices $y_1, y_2 \in O_H \cap S_O$ and the two vertices $a_1, a_2 \in E_H \cap A_1$. By completeness of $A_1$ to $S_O$, $(a_1, y_1, a_2, y_2)$ is a $4$-cycle in $H$, contradicting $|H| \ge 8$.
   Thus $E_H \cap A_1 = \emptyset$, and symmetrically $O_H \cap B_1 = \emptyset$.
3. Now $E_H \subseteq X_0 \cup A_2 \cup \{h_0\}$ and $O_H \subseteq X_1 \cup B_2 \cup \{h_1\}$. By Lemma 3(3), $A_2$ is complete to $B_2$; since $H$ is $C_4$-free, either $|E_H \cap A_2| \le 1$ or $|O_H \cap B_2| \le 1$. Without loss of generality (via $\tau$), assume $|E_H \cap A_2| \le 1$. If there were any vertex $y \in O_H \cap (X_1 \cup \{h_1\})$, then by Lemma 3(2) all neighbors of $y$ in $H$ would lie in $E_H \cap A_2$, giving $\deg_H(y) \le |E_H \cap A_2| \le 1 < 2$, a contradiction. Therefore $O_H \cap (X_1 \cup \{h_1\}) = \emptyset$.
4. Therefore $O_H \subseteq B_2$. Since $|O_H| \ge 4$ and $h_0$ is complete to $B_2$ (Lemma 3(3)), we have $h_0 \notin E_H$. Thus $E_H \subseteq X_0 \cup A_2$.
   - Since $|E_H| \ge 4$ and $|E_H \cap A_2| \le 1$, we have $|E_H \cap X_0| \ge 3$.
   - By Lemma 3(5), every vertex $v \in B_2$ with $(v \bmod s) \in \{3, \dots, s - 3\}$ is complete to $X_0$, hence would have degree $\ge |E_H \cap X_0| \ge 3$ in $H$; so no such vertex lies in $O_H$.
   - Hence every $v \in O_H$ has $(v \bmod s) \in \{2, s - 2\}$, and by Lemma 3(5) has degree at most $1$ in $X_0$. To achieve $\deg_H(v) = 2$, $v$ must have a neighbor in $E_H \cap A_2$, so $|E_H \cap A_2| = 1$ (say $E_H \cap A_2 = \{a\}$). Then every $v \in O_H$ is adjacent to $a$, giving $\deg_H(a) \ge |O_H| \ge 4 > 2$, contradiction!

Thus $G_{m, r}^{[m]}$ has no induced cycle of length $\ge 8$, and since it is bipartite, $C(G_{m, r}^{[m]}) = 6$. $\square$

---

## 5. Completion of Theorem 1 (All $m \ge 3$, All $k \ge 6$)

- **Odd $m \ge 3$, any $k \ge 6$:** For any even integer $r > k$ (so $r \ge 8$), Proposition 2 gives $C(G_{m, r}^{[m]}) = 6 \le k$ (so $G_{m, r}^{[m]}$ is $k$-chordal), while Proposition 1 gives $C(G_{m, r}^{[m+2]}) \ge r > k$ (so $G_{m, r}^{[m+2]}$ is not $k$-chordal).
- **Even $m \ge 4$, any $k \ge 6$:** Put $m' := m - 1 \ge 3$ (odd). Since $G^{[m']} = G^{[m'+1]} = G^{[m]}$ and $G^{[m'+2]} = G^{[m'+3]} = G^{[m+2]}$, taking $G_{m', r}$ for any even $r > k$ gives $C(G_{m', r}^{[m]}) = C(G_{m', r}^{[m']}) = 6 \le k$ and $C(G_{m', r}^{[m+2]}) = C(G_{m', r}^{[m'+2]}) \ge r > k$.

*(Smallest explicit counterexample checked by exhaustive DFS: $G_{3, 8}$ has $44$ vertices, $C(G_{3, 8}^{[3]}) = 6$ witnessed by $(0, 1, 30, 33, 36, 3)$, and $C(G_{3, 8}^{[5]}) = 8$ witnessed by $(0, 5, 10, 15, 20, 25, 30, 35)$. As a factual side observation only, the lifted $24$-cycle $(0, 3, 4, 5, 8, 9, \dots, 35, 38, 39)$ in $G_{3, 8}^{[3]}$ also contains the distance-$3$ chord $(0, 9)$ via $(0, 1, h_{1, 0}, 9)$; since $G_{3, 8}^{[3]}$ has chordality $6$ rather than $4$, we make no claim regarding the $k = 4$ case of Paul and Das 2026.)*

---

## 6. Verification

Executed `/usr/bin/time -p .venv/bin/python -B -W error -u targets/chandran-mathew-dmtcs609-bipartite-power-kchordal/verify.py` (SHA-256 `a713328a1a9e51b7a9ce9384d48e7854197c50c77679fc9b8524a7074dba2dbc`, exit `0`, `real 1.21`, `user 1.17`, `sys 0.02`):
```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3833
DMTCS609_VERIFY_OK self_test=C6,C8 (3,6:n=34,C=6,d=7,dfs=1,dfs2=1) (3,8:n=44,C=8,d=7,dfs=1,dfs2=1) (3,10:n=54,C=10,d=7,dfs=1,dfs2=1) (3,12:n=64,C=12,d=7,dfs=0,dfs2=1) (5,8:n=62,C>=8,d=9,dfs=1,dfs2=0) (5,10:n=76,C>=10,d=9,dfs=0,dfs2=0) (7,8:n=80,C>=8,d=11,dfs=0,dfs2=0) (9,8:n=98,C>=8,d=13,dfs=0,dfs2=0) pd_c24=24:chord_0_9_d=3 ALL_CHECKS_PASSED
```
Checks: bipartiteness, simplicity, connectedness, exact $f(h)$ distances from $X_0$ and $X_1$, universal hubs $d \ge 2$, all 4 zero blocks, all 9 complete blocks, exact `A1`–`B1` matching, exact `X0`–`B2` (and `A2`–`X1`) universal and degree-$1$ partition, explicit induced $C_6$ in $G_{m, r}^{[m]}$, explicit induced $C_r$ in $G_{m, r}^{[m+2]}$ with exact minimum non-adjacent odd distance $s + 2$, even-power identities $G^{[m]} = G^{[m+1]}$ and $G^{[m+2]} = G^{[m+3]}$, positive DFS self-tests on literal $C_6$ and $C_8$, exhaustive DFS finding a hole of length $6$ and ruling out any hole of length $\ge 8$ in $G_{m, r}^{[m]}$ on $(3,6), (3,8), (3,10), (5,8)$, exhaustive DFS finding a hole of length $r$ and ruling out any hole of length $\ge r + 2$ in $G_{3, r}^{[5]}$ on $r \in \{6, 8, 10, 12\}$ (verifying exact $C(G_{3, r}^{[5]}) = r$), and the chord $(0, 9)$ at distance $3$ on the lifted $24$-cycle for $G_{3, 8}$.

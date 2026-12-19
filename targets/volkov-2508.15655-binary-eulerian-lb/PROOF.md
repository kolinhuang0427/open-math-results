# Exact Reset Threshold $\frac{n^2 - 5}{2}$ for Binary Eulerian Synchronizing Automata (All Odd $n \ge 5$)

**Primary-source problem:** M. Szykuła and V. Vorel, *"An Extremal Series of Eulerian Synchronizing Automata"*, `arXiv:1604.02879v2` (2016), §1 & §5; M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026), §2 Item **A6** (line `416`):

> *"In the class of Eulerian automata with two letters, Pavel Martyugin (unpublished) proposed a series of $n$-state synchronizing automata (with $n$ odd) conjectured to have a reset threshold of $\frac{n^2 - 5}{2}$. The exhaustive search experiments in [Szykuła&Vorel:2016] confirmed Martyugin's conjecture for $n = 5, 7, 9, 11$; moreover, for each of these values of $n$, Martyugin's automaton turned out to be the only one with reset threshold $\frac{n^2 - 5}{2}$. However, in the general case the conjecture remains unproved and the greatest lower bound for the maximum reset threshold of Eulerian synchronizing automata with two letters and $n$ states (with $n$ odd) currently available in the literature is $\frac{n^2 - 3n + 4}{2}$ from [Gusev:2011]."*

---

## Theorem

*For every integer $k \ge 2$ and $n := 2k + 1$, define the binary complete deterministic finite automaton $\mathcal{M}_n := (Q, \{a, b\}, \delta)$ on $Q := \{0, 1, \dots, 2k\}$ by*
$$\delta(i, a) := \begin{cases} 0 & \text{if } i \in \{0, 1\},\\ 2k + 2 - i & \text{if } 2 \le i \le 2k, \end{cases}
\qquad
\delta(i, b) := \begin{cases} 2k - i & \text{if } 0 \le i \le 2k - 2,\\ 1 & \text{if } i \in \{2k - 1, 2k\}. \end{cases}$$
*Then:*
1. *$\mathcal{M}_n$ is **Eulerian** (every state has in-degree $2$ and out-degree $2$) and **strongly connected**.*
2. *$\mathcal{M}_n$ is synchronizing with **exact** reset threshold*
   $$\mathrm{rt}(\mathcal{M}_n) = \frac{n^2 - 5}{2} = 2k^2 + 2k - 2,$$
   *attained by the word $w_k := \big(bb(ab)^k\big)^{k - 1} bb(ab)^{k - 1}$, which resets $Q$ to $\{1\}$.*

In particular, this improves Gusev (2011)'s lower bound $\frac{n^2 - 3n + 4}{2}$ by $\frac{3n - 9}{2}$ for all odd $n \ge 5$ and matches Szykuła–Vorel (2016)'s conjectured upper bound $\lfloor(n^2 - 5)/2\rfloor$ for binary Eulerian synchronizing automata on every odd $n \ge 5$. *(By Szykuła–Vorel's exhaustive uniqueness result for $n = 5, 7, 9, 11$, $\mathcal{M}_n$ necessarily coincides up to isomorphism with Martyugin's automaton at those sizes; Martyugin's unpublished general-$n$ definition is not reproduced in `1604.02879v2` or `2508.15655v4`.)*

---

## 1. Eulerianness, Strong Connectivity, and Preimage Formulas

For each state $q \in Q$, denote the inverse-image sets by $a^{-1}(q) := \{i \in Q : \delta(i, a) = q\}$ and $b^{-1}(q) := \{i \in Q : \delta(i, b) = q\}$. Directly from the definition:
$$a^{-1}(0) = \{0, 1\},\quad a^{-1}(1) = \emptyset,\quad a^{-1}(q) = \{2k + 2 - q\} \;\; (2 \le q \le 2k),$$
$$b^{-1}(0) = \emptyset,\quad b^{-1}(1) = \{2k - 1, 2k\},\quad b^{-1}(q) = \{2k - q\} \;\; (2 \le q \le 2k).$$

**Eulerianness.** Every state has out-degree $|\{a, b\}| = 2$. Its total in-degree $|a^{-1}(q)| + |b^{-1}(q)|$ equals $2 + 0 = 2$ for $q = 0$, $0 + 2 = 2$ for $q = 1$, and $1 + 1 = 2$ for all $2 \le q \le 2k$. Thus the underlying directed multigraph is balanced and (once shown strongly connected) Eulerian.

**Strong connectivity.** Consider the action of the two-letter word $ba$ (reading $b$ then $a$):
- For $0 \le i \le 2k - 2$, $\delta(i, b) = 2k - i \in [2, 2k]$, so $\delta(i, ba) = 2k + 2 - (2k - i) = i + 2$.
- For $i \in \{2k - 1, 2k\}$, $\delta(i, b) = 1$, so $\delta(i, ba) = \delta(1, a) = 0$.

Thus $0 \xrightarrow{ba} 2 \xrightarrow{ba} \dots \xrightarrow{ba} 2k \xrightarrow{ba} 0$ cycles through all even states, while $1 \xrightarrow{ba} 3 \xrightarrow{ba} \dots \xrightarrow{ba} 2k - 1 \xrightarrow{ba} 0$ maps every odd state into $0$. Conversely, $0 \xrightarrow{b} 2k \xrightarrow{b} 1$ reaches $1$ from $0$, and iterating $ba$ reaches every odd state from $1$. Hence $\mathcal{M}_n$ is strongly connected.

**Preimage operators.** For any subset $S \subseteq Q$, define
$$\alpha(S) := \delta^{-1}(S, a) = \bigcup_{q \in S} a^{-1}(q), \qquad \beta(S) := \delta^{-1}(S, b) = \bigcup_{q \in S} b^{-1}(q).$$
Since preimages commute with complementation, for every $S \subseteq Q$:
$$\alpha(Q \setminus S) = Q \setminus \alpha(S), \qquad \beta(Q \setminus S) = Q \setminus \beta(S). \tag{1}$$
Write $[x, y] := \{i \in Q : x \le i \le y\}$ (empty if $x > y$). From the formulas for $a^{-1}(q)$ and $b^{-1}(q)$, we record six elementary identities used below:
- (P1) For $2 \le x \le y \le 2k$: $\alpha([x, y]) = [2k + 2 - y,\; 2k + 2 - x] \subseteq [2, 2k]$.
- (P2) For $2 \le x \le y \le 2k - 2$: $\beta([x, y]) = [2k - y,\; 2k - x] \subseteq [2, 2k - 2]$.
- (P3) For $1 \le r \le 2k - 2$: $\beta([0, r]) = [2k - r,\; 2k]$ (since $0 \mapsto \emptyset$, $1 \mapsto \{2k-1, 2k\}$, $[2, r] \mapsto [2k-r, 2k-2]$).
- (P4) For $2 \le r \le 2k - 1$: $\beta([2k + 1 - r,\; 2k]) = [0, r - 1]$ (since $2k \mapsto \{0\}$, $2k-1 \mapsto \{1\}$, $[2k+1-r, 2k-2] \mapsto [2, r-1]$; note $2k + 1 - r \ge 2$, and for $r = 2$, $[2k-1, 2k] \mapsto \{0, 1\} = [0, 1]$).
- (P5) For $2 \le r \le 2k - 2$: $\beta([2k - r,\; 2k - 1]) = [1, r]$ (since $2k-1 \mapsto \{1\}$ and $[2k-r, 2k-2] \mapsto [2, r]$).
- (P6) For $2 \le r \le 2k - 2$: $\alpha([1, r]) = [2k + 2 - r,\; 2k]$ (size $r - 1$) and $\beta([1, r]) = [2k - r,\; 2k]$ (size $r + 1$). For $r = 2k$: $\alpha([1, 2k]) = [2, 2k]$ (size $2k - 1$) and $\beta([1, 2k]) = Q$ (size $2k + 1$).

*(Verification of (P6) for $r = 2k$: $1 \mapsto \{2k-1, 2k\}$, $[2, 2k-2] \mapsto [2, 2k-2]$, $2k-1 \mapsto \{1\}$, $2k \mapsto \{0\}$ under $\beta$, whose union is $Q$; under $\alpha$, $1 \mapsto \emptyset$ and $[2, 2k] \mapsto [2, 2k]$.)*

---

## 2. Exact Closed Decomposition of the Backward Graph

For every $m \in \{2, \dots, 2k\}$, define the canonical $m$-element interval
$$U_m := \begin{cases} [0, m - 1] & \text{if } m \text{ is even},\\ [2k + 1 - m,\; 2k] & \text{if } m \text{ is odd.} \end{cases}$$
Also define $U_{2k + 1} := Q$.

**Lemma 1 (Exact even-size component $\mathcal{P}_r$).** *Fix any even integer $r \in \{2, 4, \dots, 2k\}$. Define two finite sequences of $r$-element subsets of $Q$:*
- *(Main arm, $0 \le t \le 2k + 1 - r$):*
  $$I_0 := [0, r - 1], \qquad I_{2s + 1} := [2k + 1 - r - 2s,\; 2k - 2s], \qquad I_{2s} := [2s,\; 2s + r - 1] \;\; (s \ge 1).$$
  *Note $I_0 = U_r$ and $I_{2k + 1 - r} = [1, r]$ (taking $s = k - r/2$ in the odd formula; for $r = 2k$, $I_0 = [0, 2k - 1]$ and $I_1 = [1, 2k]$).*
- *(Dead-end arm, $0 \le t \le r/2 - 1$):*
  $$J_0 := I_0 = [0, r - 1], \qquad J_t := Q \setminus G_t \quad (1 \le t \le r/2 - 1),$$
  *where, setting $g := 2k + 1 - r$ (odd, $1 \le g \le 2k - 1$),*
  $$G_{2s} := [r - 2s,\; 2k - 2s], \qquad G_{2s + 1} := [2s + 2,\; 2k + 2 - r + 2s].$$

*Set $\mathcal{P}_r := \{I_0, I_1, \dots, I_{2k + 1 - r}\} \cup \{J_1, \dots, J_{r/2 - 1}\}$. Then the sets listed are all of cardinality $r$, and every application of $\alpha$ and $\beta$ on $\mathcal{P}_r$ satisfies:*
1. **Main arm interior ($1 \le t \le 2k - r$):**
   - *If $t$ is odd:* $\beta(I_t) = I_{t - 1}$ and $\alpha(I_t) = I_{t + 1}$.
   - *If $t$ is even:* $\alpha(I_t) = I_{t - 1}$ and $\beta(I_t) = I_{t + 1}$.
2. **Main arm root ($I_0$):** $\beta(I_0) = I_1$, and $\alpha(I_0) = J_1$ if $r \ge 4$, while $\alpha(I_0) = I_0$ if $r = 2$.
3. **Dead-end arm ($1 \le t \le r/2 - 1$):**
   - *If $t$ is odd:* $\alpha(J_t) = J_{t - 1}$, and $\beta(J_t) = J_{t + 1}$ if $t < r/2 - 1$, while $\beta(J_t) = J_t$ if $t = r/2 - 1$.
   - *If $t$ is even:* $\beta(J_t) = J_{t - 1}$, and $\alpha(J_t) = J_{t + 1}$ if $t < r/2 - 1$, while $\alpha(J_t) = J_t$ if $t = r/2 - 1$.
4. **Unique exit vertex ($E_r := I_{2k + 1 - r} = [1, r]$):**
   $$\beta(E_r) = U_{r + 1} \quad (\text{size } r + 1), \qquad \alpha(E_r) = \begin{cases} U_{r - 1} & \text{if } r \ge 4,\\ \{2k\} & \text{if } r = 2 \end{cases} \quad (\text{size } r - 1).$$

*Proof.* Every claim is a direct substitution into (1) and (P1)–(P6).

- **Cardinalities:** Each $I_t$ is a contiguous interval of length $r$ inside $[0, 2k]$: for $t = 2s + 1 \le 2k + 1 - r$, we have $0 \le s \le k - r/2$, so $2k + 1 - r - 2s \ge 1$ and $2k - 2s \le 2k$; for $t = 2s \le 2k - r$ with $s \ge 1$, we have $2 \le 2s$ and $2s + r - 1 \le 2k - 1$. Note that $G_0 = [r, 2k] = Q \setminus I_0$, and for every $0 \le t \le r/2 - 1$, $|G_t| = 2k + 1 - r = g$, with $G_t \subseteq [2, 2k]$:
  - for $t = 2s \le r/2 - 1$: $r - 2s \ge r/2 + 1 \ge 2$ and $2k - 2s \le 2k$;
  - for $t = 2s + 1 \le r/2 - 1$ (which only occurs when $r \ge 4$): $2s + 2 \ge 2$ and $2k + 2 - r + 2s = 2k + 1 - r + (2s + 1) \le 2k + 1 - r + (r/2 - 1) = 2k - r/2 \le 2k - 2$.
  Thus $|J_t| = n - g = r$.

- **Proof of (1) and (2) (main arm):**
  - At $I_0 = [0, r - 1]$: if $r = 2$, $I_0 = [0, 1]$, so $\alpha([0, 1]) = \{0, 1\} = I_0$ and $\beta([0, 1]) = [2k - 1, 2k] = I_1$. If $4 \le r \le 2k - 2$, (P3) gives $\beta(I_0) = [2k + 1 - r, 2k] = I_1$; if $r = 2k$, $\beta([0, 2k-1]) = \{2k-1, 2k\} \cup [2, 2k-2] \cup \{1\} = [1, 2k] = I_1$ (since $0 \mapsto \emptyset$, $1 \mapsto \{2k-1, 2k\}$, $[2, 2k-2] \mapsto [2, 2k-2]$, $2k-1 \mapsto \{1\}$). For $\alpha(I_0)$ when $r \ge 4$: $\alpha([0, r-1]) = \{0, 1\} \cup [2k + 3 - r, 2k] = Q \setminus [2, 2k + 2 - r] = Q \setminus G_1 = J_1$.
  - At $I_1 = [2k + 1 - r, 2k]$ (when $1 \le 2k - r$, i.e. $r \le 2k - 2$): (P4) gives $\beta(I_1) = [0, r - 1] = I_0$, and since $2k + 1 - r \ge 3$, (P1) gives $\alpha(I_1) = [2, r + 1] = I_2$.
  - At $I_{2s + 1} = [2k + 1 - r - 2s, 2k - 2s]$ ($1 \le s \le k - r/2 - 1$): here $3 \le 2k + 1 - r - 2s$ and $2k - 2s \le 2k - 2$, so (P2) gives $\beta(I_{2s+1}) = [2s, 2s + r - 1] = I_{2s}$ and (P1) gives $\alpha(I_{2s+1}) = [2s + 2, 2s + r + 1] = I_{2s+2}$.
  - At $I_{2s} = [2s, 2s + r - 1]$ ($1 \le s \le k - r/2$): here $2 \le 2s$ and $2s + r - 1 \le 2k - 1$. By (P1), $\alpha(I_{2s}) = [2k + 3 - r - 2s, 2k + 2 - 2s] = I_{2s - 1}$. For $\beta(I_{2s})$: if $s < k - r/2$, then $2s + r - 1 \le 2k - 3 \le 2k - 2$, so (P2) gives $\beta(I_{2s}) = [2k + 1 - r - 2s, 2k - 2s] = I_{2s+1}$; if $s = k - r/2$, then $I_{2s} = [2k - r, 2k - 1]$ and (P5) gives $\beta(I_{2s}) = [1, r] = I_{2k + 1 - r}$.

- **Proof of (3) (dead-end arm, $r \ge 4$):** By (1), it suffices to verify the corresponding equalities on $G_t = Q \setminus J_t$ ($1 \le t \le r/2 - 1$).
  - For odd $t = 2s + 1 \le r/2 - 1$: $G_{2s+1} = [2s + 2, 2k + 2 - r + 2s] \subseteq [2, 2k - 2]$. By (P1), $\alpha(G_{2s+1}) = [r - 2s, 2k - 2s] = G_{2s}$. By (P2), $\beta(G_{2s+1}) = [r - 2s - 2, 2k - 2s - 2] = G_{2s+2}$ if $t < r/2 - 1$. If $t = r/2 - 1$ (so $r \equiv 0 \pmod 4$ and $2s + 1 = r/2 - 1$), then $r - 2s - 2 = 2s + 2$ and $2k - 2s - 2 = 2k + 2 - r + 2s$, so $\beta(G_t) = G_t$.
  - For even $t = 2s$ with $1 \le t \le r/2 - 1$: $G_{2s} = [r - 2s, 2k - 2s] \subseteq [2, 2k - 2]$ (as $s \ge 1$). By (P2), $\beta(G_{2s}) = [2s, 2k - r + 2s] = G_{2s - 1}$. By (P1), $\alpha(G_{2s}) = [2s + 2, 2k + 2 - r + 2s] = G_{2s + 1}$ if $t < r/2 - 1$. If $t = r/2 - 1$ (so $r \equiv 2 \pmod 4$ and $2s = r/2 - 1$), then $2s + 2 = r - 2s$ and $2k + 2 - r + 2s = 2k - 2s$, so $\alpha(G_t) = G_t$.

- **Proof of (4) (exit vertex):** Directly from (P6) and the definition of $U_{r \pm 1}$. $\square$

*(Distinctness of $\mathcal{P}_r$ — ensuring $\phi$ below is well-defined:
- Every $J_t$ ($1 \le t \le r/2 - 1$) contains $\{0, 1\}$ because $G_t \subseteq [2, 2k]$, whereas among $\{I_0, \dots, I_{2k+1-r}\}$ only $I_0 = [0, r - 1]$ contains $0$ (every $I_t$ with $t \ge 1$ has $\min I_t \ge 1$).
- For $1 \le t < t' \le r/2 - 1$, $J_t \ne J_{t'}$ because the left endpoints $\min G_t$ are pairwise distinct: for odd $t = 2s + 1$, $\min G_t = 2s + 2 \le r/2$; for even $t = 2s$, $\min G_t = r - 2s \ge r/2 + 1$.
- For $1 \le t < t' \le 2k + 1 - r$, $I_t \ne I_{t'}$ because $\min I_t$ is odd and strictly decreasing with $s$ for odd $t = 2s + 1$, and even and strictly increasing with $s$ for even $t = 2s$.
Thus all listed elements of $\mathcal{P}_r$ are pairwise distinct.)*

Now define, for every $m \in \{1, 2, \dots, n\}$:
- $\mathcal{O}_1 := \{\{q\} : q \in Q\}$;
- $\mathcal{O}_m := \mathcal{P}_m$ for even $m \in \{2, 4, \dots, 2k\}$;
- $\mathcal{O}_m := \{Q \setminus S : S \in \mathcal{P}_{n - m}\}$ for odd $m \in \{3, 5, \dots, 2k - 1\}$;
- $\mathcal{O}_n := \{Q\}$.

By (1) and Lemma 1, for every **odd** $m \in \{3, 5, \dots, 2k - 1\}$, writing $r := n - m$ (even, $2 \le r \le 2k - 2$), the component $\mathcal{O}_m$ is closed under $\alpha$ and $\beta$ except at its unique exit vertex $E_m := Q \setminus [1, r] = \{0\} \cup [r + 1, 2k]$, which lies at distance $\ell_m := 2k + 1 - r = m$ from $U_m = Q \setminus [0, r - 1] = [r, 2k]$ along the main arm and satisfies:
$$\alpha(E_m) = Q \setminus [2k + 2 - r, 2k] = [0, 2k + 1 - r] = [0, m] = U_{m + 1} \quad (\text{size } m + 1),$$
$$\beta(E_m) = Q \setminus [2k - r, 2k] = [0, 2k - 1 - r] = [0, m - 2] = U_{m - 1} \quad (\text{size } m - 1).$$

Define the step lengths $\Delta_m$ ($2 \le m \le 2k$) and base potentials $D_m$ ($2 \le m \le n$) by:
$$\Delta_m := \begin{cases} n - m + 1 & \text{if } m \text{ is even},\\ m + 1 & \text{if } m \text{ is odd}, \end{cases}$$
$$D_2 := 1, \qquad D_3 := 2k, \qquad D_{m + 1} := D_m + \Delta_m \quad (3 \le m \le 2k).$$
Notice $\Delta_2 = 2k$, so $D_3 = D_2 + \Delta_2 - 1$, while $D_{m+1} = D_m + \Delta_m$ for all $3 \le m \le 2k$.

Summing gives:
$$D_n = 2k + \sum_{j = 2}^{k} (2k + 2 - 2j) + \sum_{j = 1}^{k - 1} (2j + 2) = 2k + k(k - 1) + (k^2 + k - 2) = 2k^2 + 2k - 2 = \frac{n^2 - 5}{2}.$$
*(Arithmetic check: $\sum_{j=2}^k (2k+2-2j) = 2 + 4 + \dots + (2k-2) = k(k-1)$; $\sum_{j=1}^{k-1} (2j+2) = 4 + 6 + \dots + 2k = k(k+1) - 2 = k^2 + k - 2$; total $2k + k^2 - k + k^2 + k - 2 = 2k^2 + 2k - 2 = \frac{(2k+1)^2 - 5}{2}$.)*

---

## 3. Exact Lower Bound $\mathrm{rt}(\mathcal{M}_n) \ge \frac{n^2 - 5}{2}$ via Potential $\phi$

Let $\mathcal{U} := \bigcup_{m = 1}^{n} \mathcal{O}_m$ (note $\mathcal{O}_m$ consists solely of $m$-element sets, so the union is disjoint). Define $\phi : \mathcal{U} \to \mathbb{Z}_{\ge 0}$ by:
- On $\mathcal{O}_1$: $\phi(\{q\}) := 0$ for all $q \in Q$.
- On $\mathcal{O}_2 = \{I_0, I_1, \dots, I_{2k - 1}\}$ (note $r = 2$, so no dead-end arm $J_t$ for $t \ge 1$):
  $$\phi(I_0) := 1, \qquad \phi(I_t) := t \quad (1 \le t \le 2k - 1).$$
- On $\mathcal{O}_m$ for $3 \le m \le 2k$:
  - $\phi(I_t) := D_m + t$ for $0 \le t \le \Delta_m - 1$ (main arm of $\mathcal{O}_m$; writing $I_t, J_t$ for the complemented sets when $m$ is odd),
  - $\phi(J_t) := D_m$ for $1 \le t \le r/2 - 1$ (dead-end arm, where $r = m$ if $m$ is even and $r = n - m$ if $m$ is odd).
- On $\mathcal{O}_n = \{Q\}$: $\phi(Q) := D_n = \frac{n^2 - 5}{2}$.

**Lemma 2 (Closure and $1$-Lipschitz potential).** *For every $S \in \mathcal{U}$ and every $\gamma \in \{\alpha, \beta\}$, either $\gamma(S) = \emptyset$, or $\gamma(S) \in \mathcal{U}$ and $\phi(\gamma(S)) - \phi(S) \le 1$.*

*Proof.* By Lemma 1 and (1), check every vertex of every $\mathcal{O}_m$:
- **$m = 1$:** $\alpha(\{0\}) = [0, 1] = I_0 \in \mathcal{O}_2$ ($\phi = 1$, gain $+1$); $\beta(\{0\}) = \emptyset$; $\beta(\{1\}) = [2k - 1, 2k] = I_1 \in \mathcal{O}_2$ ($\phi = 1$, gain $+1$); $\alpha(\{1\}) = \emptyset$; for $2 \le q \le 2k$, $\alpha(\{q\}), \beta(\{q\}) \in \mathcal{O}_1$ (gain $0$).
- **$m = 2$:**
  - $I_0$: $\alpha(I_0) = I_0$ (gain $0$), $\beta(I_0) = I_1$ ($\phi: 1 \to 1$, gain $0$).
  - $I_t$ ($1 \le t \le 2k - 2$): transitions go to $I_{t - 1}$ and $I_{t + 1}$ (gain $\le 1$).
  - $E_2 = I_{2k - 1}$: $\beta(E_2) = U_3 \in \mathcal{O}_3$ ($\phi: 2k - 1 \to D_3 = 2k$, gain $+1$); $\alpha(E_2) = \{2k\} \in \mathcal{O}_1$ ($\phi: 2k - 1 \to 0$, gain $\le 0$).
- **$3 \le m \le 2k$:**
  - Dead-end arm $J_t$ ($1 \le t \le r/2 - 1$): transitions stay in $\{J_0 = I_0, J_1, \dots, J_{r/2 - 1}\}$, all having $\phi = D_m$ (gain $0$).
  - Main arm $I_0$: transitions go to $I_1$ ($\phi: D_m \to D_m + 1$, gain $+1$) and $J_1$ (or $I_0$, gain $0$).
  - Main arm interior $I_t$ ($1 \le t \le \Delta_m - 2$): transitions go to $I_{t - 1}$ (gain $-1$) and $I_{t + 1}$ (gain $+1$).
  - Unique exit vertex $E_m = I_{\Delta_m - 1}$: one transition goes to $U_{m + 1} \in \mathcal{O}_{m + 1}$ ($\phi: D_m + \Delta_m - 1 \to D_{m + 1} = D_m + \Delta_m$, gain $+1$); the other goes to $U_{m - 1} \in \mathcal{O}_{m - 1}$ ($\phi: D_m + \Delta_m - 1 \to \phi(U_{m - 1}) \le D_m$, gain $\le 0$; specifically $\phi(U_2) = 1 < 2k = D_3$ for $m = 3$, and $\phi(U_{m - 1}) = D_{m - 1} < D_m$ for $m \ge 4$).
- **$m = n$ ($S = Q$):** $\alpha(Q) = \beta(Q) = Q$ (gain $0$). $\square$

**Proof of lower bound.** Let $w = \sigma_1 \cdots \sigma_L \in \{a, b\}^*$ be any reset word of $\mathcal{M}_n$, mapping $Q$ to $\{q\}$ for some $q \in Q$. Set $S_0 := \{q\} \in \mathcal{O}_1 \subseteq \mathcal{U}$, and inductively $S_t := \sigma_{L + 1 - t}^{-1}(S_{t - 1})$ for $1 \le t \le L$. Since $Q \cdot (\sigma_1 \cdots \sigma_{L - t}) \subseteq S_t$, every $S_t$ is non-empty, and $S_L = Q$. By induction using Lemma 2, $S_t \in \mathcal{U}$ and $\phi(S_t) - \phi(S_{t - 1}) \le 1$ for all $1 \le t \le L$. Summing gives
$$L \ge \sum_{t = 1}^{L} \big(\phi(S_t) - \phi(S_{t - 1})\big) = \phi(Q) - \phi(\{q\}) = \frac{n^2 - 5}{2}. \qquad \square$$

---

## 4. Exact Upper Bound $\mathrm{rt}(\mathcal{M}_n) \le \frac{n^2 - 5}{2}$ via $w_k$

Consider the word $w_k := \big(bb(ab)^k\big)^{k - 1} bb(ab)^{k - 1}$ of length
$$|w_k| = (k - 1)(2k + 2) + 2k = 2k^2 + 2k - 2 = \frac{n^2 - 5}{2}.$$
We verify directly that $\delta^{-1}(\{1\}, w_k) = Q$ (equivalently, $\delta(Q, w_k) = \{1\}$) by applying the operators $\alpha, \beta$ along the reversal $w_k^R$ from left to right (using $\delta^{-1}(S, uv) = \delta^{-1}(\delta^{-1}(S, v), u)$).

Tracing the exact transitions of Lemma 1 starting from $\{1\}$:
- **Stage $m = 1 \to 2 \to 3$:** From $\{1\}$, applying $\beta$ reaches $I_1 \in \mathcal{O}_2$. Along the main arm of $\mathcal{O}_2$ from $I_1$ to $E_2 = I_{2k - 1}$ (length $2k - 2$), Lemma 1(1) applies $\alpha, \beta, \dots, \alpha, \beta = (\alpha\beta)^{k - 1}$. Exiting from $E_2$ to $U_3$ applies $\beta$ (Lemma 1(4)). Thus the backward operator word from $\{1\}$ to $U_3$ is
  $$v_2 := \beta(\alpha\beta)^{k - 1}\beta = (\beta\alpha)^{k - 1}\beta\beta.$$
- **Stage $m = 2j - 1 \to 2j$ ($2 \le j \le k$, so $m \in \{3, 5, \dots, 2k - 1\}$ and $r = n - m = 2k + 2 - 2j$):** Along the complemented main arm of $\mathcal{O}_m$ from $U_m = Q \setminus I_0$ to $E_m = Q \setminus I_{2j - 1}$ (length $2j - 1$), Lemma 1(1)–(2) applies $\beta, \alpha, \dots, \beta = (\beta\alpha)^{j - 1}\beta$, and exiting from $E_m$ to $U_{m + 1}$ applies $\alpha$ (Lemma 1(4) with (1)). Thus the backward operator word from $U_{2j - 1}$ to $U_{2j}$ is
  $$v_{2j - 1} := (\beta\alpha)^j.$$
- **Stage $m = 2j \to 2j + 1$ ($2 \le j \le k$, so $m \in \{4, 6, \dots, 2k\}$ and $r = m = 2j$):** Along the main arm of $\mathcal{O}_{2j}$ from $U_{2j} = I_0$ to $E_{2j} = I_{2k + 1 - 2j}$ (length $2k + 1 - 2j$), Lemma 1(1)–(2) applies $\beta, \alpha, \dots, \beta = (\beta\alpha)^{k - j}\beta$, and exiting from $E_{2j}$ to $U_{2j + 1}$ (with $U_{2k + 1} = Q$) applies $\beta$ (Lemma 1(4)). Thus the backward operator word from $U_{2j}$ to $U_{2j + 1}$ is
  $$v_{2j} := (\beta\alpha)^{k - j}\beta\beta.$$

Concatenating these stages yields the left-to-right backward operator word
$$V_k := v_2 \prod_{j = 2}^{k} (v_{2j - 1} v_{2j}) = \big((\beta\alpha)^{k - 1}\beta\beta\big) \prod_{j = 2}^{k} \Big((\beta\alpha)^j (\beta\alpha)^{k - j} \beta\beta\Big) = \big((\beta\alpha)^{k - 1}\beta\beta\big) \big((\beta\alpha)^k\beta\beta\big)^{k - 1}.$$
Reading $V_k$ in reverse (replacing $\alpha, \beta$ by $a, b$) gives precisely
$$w_k = \big(bb(ab)^k\big)^{k - 1} bb(ab)^{k - 1}.$$

Since applying $V_k$ left-to-right maps $\{1\}$ through $U_3, U_4, \dots, U_{2k}$ to $U_{2k + 1} = Q$, we have $\delta^{-1}(\{1\}, w_k) = Q$, i.e., $\delta(Q, w_k) = \{1\}$. Thus $\mathrm{rt}(\mathcal{M}_n) \le |w_k| = \frac{n^2 - 5}{2}$.

Combining Sections 3 and 4 gives $\mathrm{rt}(\mathcal{M}_n) = \frac{n^2 - 5}{2}$ for every odd $n = 2k + 1 \ge 5$. $\square$

---

## 5. Verification

Run `.venv/bin/python -B -W error -u targets/volkov-2508.15655-binary-eulerian-lb/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats). It checks:
1. Exact Eulerianness ($\deg^- = \deg^+ = 2$), strong connectivity, and action of $ba$ on $\mathcal{M}_{2k+1}$ for $k = 2..15$ ($n = 5..31$).
2. Exact forward reset $\delta(Q, w_k) = \{1\}$ and $|w_k| = \frac{n^2 - 5}{2}$ for $k = 2..20$ ($n = 5..41$).
3. Exact Lemma 1 identities (P1)–(P6), pairwise distinctness of all sets in $\mathcal{P}_r$, exact transitions on every single vertex $I_t, J_t, E_r$ of every $\mathcal{O}_m$ ($1 \le m \le n$), and exact Lemma 2 potential check ($\phi(\gamma(S)) - \phi(S) \le 1$ on every edge) for $k = 2..15$ ($n = 5..31$).
4. Independent full power-automaton BFS confirming exact $\mathrm{rt}(\mathcal{M}_n) = \frac{n^2 - 5}{2}$ on $n = 5, 7, 9, 11$ (matching 10, 22, 38, 58).
5. Exact algebraic check of $D_n = 2k^2 + 2k - 2 = \frac{n^2 - 5}{2}$ and strict improvement $\frac{n^2 - 5}{2} - \frac{n^2 - 3n + 4}{2} = \frac{3n - 9}{2} > 0$ over Gusev (2011) for all odd $n \ge 5$.

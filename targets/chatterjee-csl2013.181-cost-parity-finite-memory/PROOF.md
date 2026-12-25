# Finite-Memory Winning Strategies for Cost-Parity Games over Infinite Arenas

This document proves that Eve always has a uniform finite-memory winning strategy with at most $d/2 + 1$ memory states for cost-parity games over arbitrary countably infinite arenas (and arbitrary arenas of any cardinality via ordinals $< |V|^+$), settling the open problem stated in the Conclusion of Chatterjee and Fijalkow, *"Infinite-state games with finitary conditions"*, *CSL 2013*, *LIPIcs* 23:181–196 (`doi:10.4230/LIPIcs.CSL.2013.181`), p. 194.

---

## 1. Definitions and Setup

Let $\mathcal{A} = (V, (V_E, V_A), E, \mathrm{Cst})$ be a cost arena where $V$ is a countable set (every vertex having at least one outgoing edge), $V = V_E \sqcup V_A$ is partitioned between Eve ($V_E$) and Adam ($V_A$), and $\mathrm{Cst} : E \to \{\varepsilon, i\}$. Write $E_\varepsilon = \mathrm{Cst}^{-1}(\varepsilon)$ and $E_i = \mathrm{Cst}^{-1}(i)$. For a finite path $\rho = v_0 \cdots v_k$ (or infinite path $\rho = v_0 v_1 \cdots$), $\mathrm{Cst}(\rho) \in \mathbb{N} \cup \{\infty\}$ is the number of indices $j$ with $(v_j, v_{j+1}) \in E_i$.

Let $c : V \to [d] = \{0, 1, \dots, d\}$ be a coloring with $d \ge 0$ even (if $c$ uses colors in $\{0, \dots, d'\}$ with $d'$ odd, view it as a coloring in $[d'+1]$; the max-parity convention of Fijalkow–Zimmermann *FSTTCS 2012* is equivalent via $c'(v) = d - c(v)$). Let $\ell = d/2$ be the number of odd colors in $[d]$.

For a play $\pi = v_0, v_1, \dots$ and position $k \ge 0$, define
$$\mathrm{cor}_k(\pi, c) := \inf\bigl\{\mathrm{Cst}(v_k \cdots v_{k'}) \;\big|\; k' \ge k,\; c(v_{k'}) \text{ is even and } c(v_{k'}) \le c(v_k)\bigr\},$$
with $\inf \emptyset = \infty$. A position $k$ is *answered with cost $b$* if $\mathrm{cor}_k(\pi, c) = b < \infty$ (every even position has cost $0$), and *unanswered with cost $b \in \mathbb{N} \cup \{\infty\}$* if no such $k' \ge k$ exists and $\mathrm{Cst}(v_k v_{k+1} \cdots) = b$. Note that $\pi \in \mathrm{Parity}(c)$ ($\min(\mathrm{Inf}(\pi))$ is even) iff $\pi$ has only finitely many unanswered requests.

Define:
- $\mathrm{BndCostParity}(c, N) := \{\pi \in \mathrm{Parity}(c) \mid \text{every request is answered or unanswered with cost} \le N\}$;
- $\mathrm{CostParity}(c, N) := \{\pi \in \mathrm{Parity}(c) \mid \text{all but finitely many requests are answered or unanswered with cost} \le N\}$;
- $\mathrm{CostParity}(c) := \bigcup_{N \in \mathbb{N}} \mathrm{CostParity}(c, N) = \{\pi \in \mathrm{Parity}(c) \mid \limsup_{k \to \infty} \mathrm{cor}_k(\pi, c) < \infty\}$.

All winning conditions considered here are Borel (at most level $3$ of the Borel hierarchy), so all games below are determined by Martin's theorem.

*(Note on memory-structure convention: `CSL 2013` §3.4 p. 189 and `FSTTCS 2012` §2 p. 126 allow an initializer $m_0 : V \to M$ alongside $\mu : M \times E \to M$ and $\nu : V_E \times M \to V$; we adopt this exact convention below, noting that `CSL 2013` §2 p. 184 writes a single fixed $m_0 \in M$.)*

For even $d \ge 2$, fix the memory set and base transition function (identical to *CSL 2013* §3.4, p. 189):
$$M := \{1, 3, \dots, d - 1\} \cup \{d\} \qquad (|M| = d/2 + 1 = \ell + 1),$$
$$m_0(v) := \begin{cases} c(v) & \text{if } c(v) \text{ is odd}, \\ d & \text{if } c(v) \text{ is even}, \end{cases}
\qquad
\mu_0(m, v') := \begin{cases} m & \text{if } c(v') \ge m, \\ c(v') & \text{if } c(v') < m \text{ and } c(v') \text{ is odd}, \\ d & \text{if } c(v') < m \text{ and } c(v') \text{ is even}. \end{cases}$$
Form the product cost arena $\mathcal{A} \times \mathcal{M}_0$ with vertex set $V \times M$, ownership inherited from the first coordinate, edges $((v, m), (v', \mu_0(m, v')))$ for every $(v, v') \in E$ with the same $\mathrm{Cst}(v, v')$, and let
$$F := \{(v, d) : v \in V\}.$$

Call $(v, m) \in V \times M$ **consistent** if $c(v) \ge m$ whenever $m < d$, and $c(v)$ is even whenever $m = d$. Every $(v, m_0(v))$ is consistent, every consistent $(v, m)$ satisfies $m \le m_0(v)$, and $\mu_0$ preserves consistency unconditionally (for $m' = \mu_0(m, v')$: if $c(v') < m$ then $m' = c(v')$ if odd or $m' = d$ if even, both consistent; if $c(v') \ge m$ then $m' = m$, giving $c(v') \ge m'$ if $m < d$, and $c(v') = d$ even if $m = d$). Restrict $\mathcal{A} \times \mathcal{M}_0$ to its consistent vertex set $V_{\mathcal{M}} \subseteq V \times M$.

Define the two product-based winning conditions (for any play $\pi = v_0, v_1, \dots$ and its $\mathcal{M}_0$-run $\tilde{\pi} = u_0, u_1, \dots$ with $u_k = (v_k, m_k)$):
- On $V_{\mathcal{M}}$:
  $$\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N) := \bigl\{\tilde{\pi} \;\big|\; \pi \in \mathrm{Parity}(c) \;\land\; \forall k \ge 0,\; u_k \notin F \implies \mathrm{Cst}(v_k \cdots v_{k'}) \le N\bigr\},$$
  where $k' := \inf\{j > k : u_j \in F\} \in \mathbb{N} \cup \{\infty\}$ (taking $\mathrm{Cst}(v_k \cdots v_\infty) := \mathrm{Cst}(v_k v_{k+1} \cdots)$).
- On $V$ (prefix-independent):
  $$\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N) := \bigl\{\pi \in V^\omega \;\big|\; \exists K \ge 0,\; \text{the } \mathcal{M}_0\text{-run of } \pi_{K..\infty} \text{ from } (v_K, m_0(v_K)) \text{ lies in } \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)\bigr\}.$$

For $X \subseteq V_{\mathcal{M}}$, write $\mathrm{Pre}_{\mathrm{all}}(X) := \{u \in V_E^{\mathcal{M}} \mid \exists (u, u') \in E^{\mathcal{M}},\, u' \in X\} \cup \{u \in V_A^{\mathcal{M}} \mid \forall (u, u') \in E^{\mathcal{M}},\, u' \in X\}$.

> **Main Theorem.** Let $\mathcal{A} = (V, (V_E, V_A), E, \mathrm{Cst})$ be a countably infinite cost arena and $c : V \to [d]$ ($d$ even; if $d = 0$, every play trivially satisfies $\mathrm{CostParity}(c)$ with $|M| = 1$). There exists a uniform winning strategy for Eve for $\mathrm{CostParity}(c)$ from $W_E(\mathrm{CostParity}(c))$ implemented by a memory structure $\mathcal{M} = (M, m_0, \mu)$ with $|M| = d/2 + 1$ (and update $\mu : M \times E \to M$, next-move $\nu : V_E \times M \to V$).
> Moreover, for $\mathrm{CostB\ddot{u}chi}$ (colors $\{0, 1\}$, $d = 1$), Eve has a uniform **memoryless** ($|M| = 1$) winning strategy.

*(Note: The proof relies solely on Martin's Borel determinacy and Emerson–Jutla (1991) / Mostowski (1991) positional determinacy of parity games on arbitrary arenas, and extends verbatim to uncountable arenas by indexing the transfinite fixpoints by ordinals $< |V|^+$.)*

---

## 2. Monotonicity and Equivalence to $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}$

**Lemma 0 ($\mu_0$-monotonicity and upward closure).**
1. For all $m_1, m_2 \in M$ with $m_1 \le m_2$ and every $v' \in V$, $\mu_0(m_1, v') \le \mu_0(m_2, v')$.
2. Consequently, for any play $\pi = v_0, v_1, \dots$ and consistent starting states $(v_0, m_1), (v_0, m_2) \in V_{\mathcal{M}}$ with $m_1 \le m_2$, the induced memory sequences satisfy $m_k^{(1)} \le m_k^{(2)}$ for all $k \ge 0$; hence if the run from $(v_0, m_1)$ lies in $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$, then so does the run from $(v_0, m_2)$.
3. Thus $W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$ is upward-closed in $m$: if $(v, m_1) \in W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$ and $m_1 \le m_2$ with $(v, m_2) \in V_{\mathcal{M}}$, then $(v, m_2) \in W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$. In particular, $(v, m) \in W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)) \implies (v, m_0(v)) \in W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$.
4. $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ is prefix-independent (and Borel).

*Proof.*
(1) Write $c' = c(v')$. If $c' \ge m_2$, then $c' \ge m_1$ and $\mu_0(m_1, v') = m_1 \le m_2 = \mu_0(m_2, v')$. If $m_1 \le c' < m_2$, then $\mu_0(m_1, v') = m_1$ while $\mu_0(m_2, v') \in \{c', d\}$, both $\ge m_1$. If $c' < m_1 \le m_2$, then $\mu_0(m_1, v') = \mu_0(m_2, v')$.

(2) Induction on $k$ using (1). Whenever $m_k^{(1)} = d$, we have $m_k^{(2)} = d$ as well, so the set of $F$-visit times of the $m_1$-run is a subset of that of the $m_2$-run; thus every interval $[k, k')$ avoiding $F$ in the $m_2$-run is contained in an interval avoiding $F$ in the $m_1$-run, so its cost is at most $N$.

(3) If Eve has a winning strategy $\sigma_1$ from $(v, m_1)$, define $\sigma_2$ from $(v, m_2)$ by simulating $\sigma_1$ along the parallel lower memory trajectory starting at $m_1$; every resulting play projects to a play whose $m_1$-run lies in $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$, so by (2) its $m_2$-run does too. The last sentence follows from $m \le m_0(v)$ for all consistent $(v, m)$.

(4) Adding a prefix shifts $K$ up by the prefix length. Removing a prefix of length $1$ preserves the condition: if $K \ge 1$ it shifts to $K - 1$; if $K = 0$, note $m_1 = \mu_0(m_0(v_0), v_1) \le m_0(v_1)$, so (2) implies the run of $\pi_{1..\infty}$ from $(v_1, m_0(v_1))$ also lies in $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. $\square$

**Lemma 1 (Equivalence of $\mathrm{CostParity}(c)$ and $\bigcup_N \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$).** For even $d \ge 2$ ($\ell = d/2$), every $N \in \mathbb{N}$, and every play $\pi = v_0, v_1, \dots$ with $\mathcal{M}_0$-run $\tilde{\pi} = (v_0, m_0), (v_1, m_1), \dots$ starting from $m_0 = m_0(v_0)$:
1. *(Segment telescoping bound)* Suppose $k_0 < k_1$ satisfy $m_{k_0} = c(v_{k_0})$ odd and $m_j < d$ for all $j \in [k_0, k_1)$. Then there exists a position $p \in [k_0, k_1)$ with $c(v_p)$ odd such that $\mathrm{cor}_p(\pi, c) \ge \lceil \mathrm{Cst}(v_{k_0} \cdots v_{k_1}) / \ell \rceil$.
2. $\tilde{\pi} \in \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N) \implies \pi \in \mathrm{BndCostParity}(c, N)$, and $\pi \in \mathrm{BndCostParity}(c, N) \implies \tilde{\pi} \in \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, \ell \cdot N)$.
3. $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N) \subseteq \mathrm{CostParity}(c, N) \subseteq \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, \ell \cdot N)$, and therefore $\mathrm{CostParity}(c) = \bigcup_{N \in \mathbb{N}} \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.

*Proof.*
(1) Construct indices $k_0 = j_0 < j_1 < \cdots$ and $p_0, p_1, \dots$ inductively while strictly before $k_1$. Set $p_0 := k_0 = j_0$ (so $c(v_{p_0}) = m_{j_0}$ is odd). Given $j_s < k_1$ and $p_s \le j_s$ with $c(v_{p_s}) = m_{j_s}$ odd and $m_t = m_{j_s}$ for all $t \in [p_s, j_s]$, let $q_s := \inf\{q > p_s : c(v_q) \text{ is even and } c(v_q) < m_{j_s}\}$.
- If $q_s < k_1$: since $m_t = m_{j_s}$ on $[p_s, j_s]$, by consistency no even color $< m_{j_s}$ occurs in $[p_s, j_s]$, so $q_s > j_s$. Because $m_{q_s} < d$ (as $q_s \in [k_0, k_1)$), memory cannot have jumped to $d$ at $q_s$, so $m_{q_s} < c(v_{q_s}) < m_{j_s}$. Set $j_{s+1} := q_s$, and let $p_{s+1}$ be the unique last index in $(j_s, j_{s+1}]$ where $m$ changed into $m_{j_{s+1}}$ (so $c(v_{p_{s+1}}) = m_{j_{s+1}} < m_{j_s}$ is odd, $m_t = m_{j_{s+1}}$ for all $t \in [p_{s+1}, j_{s+1}]$, and $j_s < p_{s+1} \le j_{s+1} < k_1$).
- If $q_s \ge k_1$: stop with $r := s + 1$ and set $j_r := k_1$.

Because $m_{j_0} > m_{j_1} > \cdots > m_{j_{r-1}}$ are strictly decreasing odd colors in $[d]$, we have $1 \le r \le \ell = d/2$. Since $\sum_{s=0}^{r-1} \mathrm{Cst}(v_{j_s} \cdots v_{j_{s+1}}) = \mathrm{Cst}(v_{k_0} \cdots v_{k_1})$, some $s \in \{0, \dots, r-1\}$ satisfies $\mathrm{Cst}(v_{j_s} \cdots v_{j_{s+1}}) \ge \lceil \mathrm{Cst}(v_{k_0} \cdots v_{k_1}) / \ell \rceil$. As $p_s \in [k_0, j_s] \subseteq [k_0, k_1)$ and no even color $< c(v_{p_s}) = m_{j_s}$ occurs in $(p_s, j_{s+1})$ (even if $j_{s+1} = q_s = k_1$ answers $p_s$ at $k_1$, it still incurs $\mathrm{Cst}(v_{p_s} \cdots v_{k_1}) \ge \mathrm{Cst}(v_{j_s} \cdots v_{k_1})$), we get $\mathrm{cor}_{p_s}(\pi, c) \ge \mathrm{Cst}(v_{p_s} \cdots v_{j_{s+1}}) \ge \mathrm{Cst}(v_{j_s} \cdots v_{j_{s+1}}) \ge \lceil \mathrm{Cst}(v_{k_0} \cdots v_{k_1}) / \ell \rceil$.

(2) *First implication:* Suppose $\tilde{\pi} \in \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. Then $\pi \in \mathrm{Parity}(c)$. For any $k \ge 0$ with $c(v_k)$ odd, consistency gives $m_k \le c(v_k) < d$, so $u_k \notin F$. Let $k' = \inf\{j > k : u_j \in F\}$; by hypothesis $\mathrm{Cst}(v_k \cdots v_{k'}) \le N$. If $k' = \infty$, $k$ is answered or unanswered with cost $\le N$. If $k' < \infty$, $m$ is non-increasing on $[k, k')$ and jumps to $d$ at $k'$, so $c(v_{k'})$ is even and $c(v_{k'}) < m_{k'-1} \le m_k \le c(v_k)$; hence $k'$ answers $k$ with cost $\le N$. Thus $\pi \in \mathrm{BndCostParity}(c, N)$.

*Second implication:* Suppose $\pi \in \mathrm{BndCostParity}(c, N)$, and take any $k \ge 0$ with $u_k \notin F$ (i.e. $m_k < d$). Let $k' = \inf\{j > k : u_j \in F\}$. Let $p_0 \le k$ be the last index where $m$ changed into $m_k$ (so $c(v_{p_0}) = m_k$ is odd and $m_t = m_k$ for all $p_0 \le t \le k$). Run the exact same sequence $k = j_0 < j_1 < \cdots < j_{r-1} < j_r = k'$ with $m_{j_0} > m_{j_1} > \cdots > m_{j_{r-1}}$ ($r \le \ell$), stopping at $s$ if $p_s$ has no answer strictly before $k'$ (in which case either $k' < \infty$ answers $p_s$ with $\mathrm{Cst}(v_{j_s} \cdots v_{k'}) \le \mathrm{Cst}(v_{p_s} \cdots v_{k'}) \le N$, or $k' = \infty$ and $p_s$ is unanswered with cost $\le N$, giving $\mathrm{Cst}(v_{j_s} v_{j_s+1} \cdots) \le N$). For each earlier $s < r - 1$, $j_{s+1}$ answers $p_s$, so $\mathrm{Cst}(v_{j_s} \cdots v_{j_{s+1}}) \le \mathrm{Cst}(v_{p_s} \cdots v_{j_{s+1}}) \le N$. Summing yields $\mathrm{Cst}(v_k \cdots v_{k'}) \le r \cdot N \le \ell \cdot N$. Hence $\tilde{\pi} \in \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, \ell \cdot N)$.

(3) If $\pi \in \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$, then some suffix $\pi_{K..\infty}$ satisfies $\mathrm{BndCostParity}(c, N)$ by (2), so $\pi \in \mathrm{CostParity}(c, N)$. Conversely, if $\pi \in \mathrm{CostParity}(c, N)$, there exists $K \ge 0$ such that every request at $k \ge K$ is answered or unanswered with cost $\le N$ (and $\pi_{K..\infty} \in \mathrm{Parity}(c)$), so $\pi_{K..\infty} \in \mathrm{BndCostParity}(c, N)$; by (2), the $\mathcal{M}_0$-run of $\pi_{K..\infty}$ from $(v_K, m_0(v_K))$ lies in $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, \ell \cdot N)$, so $\pi \in \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, \ell \cdot N)$. Taking the union over $N \in \mathbb{N}$ gives $\mathrm{CostParity}(c) = \bigcup_{N \in \mathbb{N}} \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. $\square$

---

## 3. Step 1: Bounded Uniform Product Cost-Büchi (`BndCostBüchi_M(F, N)`)

Fix even $d \ge 2$ and $N \in \mathbb{N}$. For any subset $Z \subseteq V_{\mathcal{M}}$, define the finite chain $L_0(Z) \subseteq L_1(Z) \subseteq \cdots \subseteq L_N(Z) \subseteq V_{\mathcal{M}}$ by induction on $b \in \{0, 1, \dots, N\}$ via the pure (cost-free) min-parity game $\mathcal{P}_b(Z)$ on $V_{\mathcal{M}} \cup \{\top, \bot\}$ (with $\top, \bot$ absorbing sinks of colors $0$ and $1$, respectively):
- Every $u \in F \cap \mathrm{Pre}_{\mathrm{all}}(Z)$ is redirected to $\top$ with color $0$.
- Every $u \in F \setminus \mathrm{Pre}_{\mathrm{all}}(Z)$ is redirected to $\bot$ with color $1$.
- Every $u = (v, m) \in V_{\mathcal{M}} \setminus F$ (so $m < d$ is odd and $c(v) \ge m$) receives color
  $$c_b(u) := \begin{cases} -1 & \text{if } c(v) = m, \\ c(v) & \text{if } c(v) > m, \end{cases}$$
  keeps every $\varepsilon$-edge $(u, u') \in E_\varepsilon^{\mathcal{M}}$ unchanged, and redirects every $i$-edge $(u, u') \in E_i^{\mathcal{M}}$ to $\top$ if $b \ge 1$ and $u' \in L_{b-1}(Z)$, and to $\bot$ otherwise (in particular, all $i$-edges go to $\bot$ when $b = 0$).

Set $L_b(Z) := W_E(\mathcal{P}_b(Z)) \cap V_{\mathcal{M}}$. Clearly $F \cap \mathrm{Pre}_{\mathrm{all}}(Z) \subseteq L_0(Z)$, $L_b(Z) \cap (F \setminus \mathrm{Pre}_{\mathrm{all}}(Z)) = \emptyset$, and $L_b(Z)$ is monotone in both $b$ and $Z$. Define the decreasing transfinite sequence in $V_{\mathcal{M}}$:
$$Z_0 := V_{\mathcal{M}}, \qquad Z_{\beta+1} := L_N(Z_\beta), \qquad Z_\lambda := \bigcap_{\beta < \lambda} Z_\beta \text{ for limit ordinals } \lambda.$$
Since $V_{\mathcal{M}}$ is countable, this stabilizes at some countable ordinal $\beta_* < \omega_1$, yielding the greatest fixpoint $Z := Z_{\beta_*} = L_N(Z)$.

**Lemma 2 (Exact characterization of `BndCostBüchi_M(F, N)`).**
$$Z = W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)) \quad \text{in } \mathcal{A} \times \mathcal{M}_0.$$
Moreover, Eve has a **positional** winning strategy $\sigma_N$ on $Z \subseteq V_{\mathcal{M}}$ (hence an $M$-memory winning strategy in $\mathcal{A}$ from every $v$ with $(v, m_0(v)) \in Z$).

*Proof.*

**(1) $Z \subseteq W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$ via positional $\sigma_N$.** Since $Z = L_N(Z)$, we have $L_0(Z) \subseteq \cdots \subseteq L_N(Z) = Z$. By positional determinacy of parity games (Emerson–Jutla 1991; Mostowski 1991), let $\sigma^{(b)}$ be Eve's positional winning strategy in $\mathcal{P}_b(Z)$ on $L_b(Z)$. Define positional $\sigma_N$ on $Z$:
- for $u \in F \cap \mathrm{Pre}_{\mathrm{all}}(Z)$, choose any successor $u' \in Z$;
- for $u \in Z \setminus F$, let $b(u) := \min\{b \in \{0, \dots, N\} : u \in L_b(Z)\}$ and play $\sigma_N(u) := \sigma^{(b(u))}(u)$ (interpreting an $i$-edge redirected to $\top$ as the underlying edge in $E_i^{\mathcal{M}}$; $\sigma^{(b(u))}$ never takes an edge to $\bot$).

Every consistent step $(u, u')$ from $u \in Z$ stays in $Z$, and whenever $u \in Z \setminus F$: if $(u, u') \in E_\varepsilon^{\mathcal{M}}$ then $u' \in L_{b(u)}(Z)$ so $b(u') \le b(u)$; if $(u, u') \in E_i^{\mathcal{M}}$ then $b(u) \ge 1$ and $u' \in L_{b(u)-1}(Z)$ so $b(u') \le b(u) - 1 < b(u)$.

Let $\tilde{\pi} = u_0, u_1, \dots$ ($u_k = (v_k, m_k)$) be any play starting in $Z$ consistent with $\sigma_N$.
- *Gap bound $N$:* Take any $k$ with $u_k \notin F$, and let $k' = \inf\{j > k : u_j \in F\}$. For all $j \in [k, k')$, $u_j \in Z \setminus F$, so $b(u_j)$ starts at $b(u_k) \le N$, never increases, and strictly drops by at least $1$ on every $i$-edge. Thus $\mathrm{Cst}(v_k \cdots v_{k'}) \le b(u_k) \le N$.
- *Parity:* If $\tilde{\pi}$ visits $F$ only finitely often (never at or after $K_0$), then $b(u_k)$ stabilizes at some $b^*$ from some $K_1 \ge K_0$ onward with no $i$-edges at or after $K_1$; hence $u_{K_1}, u_{K_1+1}, \dots$ is consistent with $\sigma^{(b^*)}$ in $\mathcal{P}_{b^*}(Z)$, so $\min(\mathrm{Inf}(c_{b^*}(u_{K_1}\cdots)))$ is even and $\ge 0$, implying $\pi \in \mathrm{Parity}(c)$. If $\tilde{\pi}$ visits $F$ infinitely often, let $c^*$ be the least color appearing infinitely often in $\pi$; if $c^*$ were odd, pick a visit to $F$ (where $m = d$) occurring after the last occurrence of any color $< c^*$, and then take a subsequent visit to $c^*$, which sets $m = c^*$. No even color $\le c^*$ occurs afterward to restore $m = d$, so $m = c^* < d$ forever, contradicting infinitely many visits to $F$. Thus $c^*$ is even and $\pi \in \mathrm{Parity}(c)$.

Hence $\tilde{\pi} \in \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.

**(2) $V_{\mathcal{M}} \setminus Z \subseteq W_A(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$.** For each $\beta < \beta_*$ and $b \in \{0, \dots, N\}$, let $\tau_{\beta, b}$ be Adam's positional winning strategy in $\mathcal{P}_b(Z_\beta)$ on $(V_{\mathcal{M}} \setminus L_b(Z_\beta)) \cup \{\bot\}$. For each $u \in V_{\mathcal{M}} \setminus Z$, put $\beta(u) := \min\{\beta < \beta_* : u \notin Z_{\beta+1}\}$ (well-defined since limit steps take intersections), so $u \in Z_{\beta(u)} \setminus L_N(Z_{\beta(u)})$.

Starting from any $u_0 \in V_{\mathcal{M}} \setminus Z$, Adam initializes $\beta := \beta(u_0)$ and $b := N$, and plays as follows:
- If $u \in F \setminus \mathrm{Pre}_{\mathrm{all}}(Z_\beta)$, Adam moves (or Eve is forced to move) to some $u' \in V_{\mathcal{M}} \setminus Z_\beta$ (so $\beta(u') < \beta$); Adam updates $\beta := \beta(u')$ and resets $b := N$.
- Otherwise $u \in (V_{\mathcal{M}} \setminus F) \setminus L_b(Z_\beta)$ (as $F \cap \mathrm{Pre}_{\mathrm{all}}(Z_\beta) \subseteq L_b(Z_\beta)$ is never reached under $\tau_{\beta, b}$). Adam plays $\tau_{\beta, b}(u)$ (interpreting an $i$-edge redirected to $\bot$ as the underlying edge in $E_i^{\mathcal{M}}$):
  - on an $\varepsilon$-edge to $u'$, we have $u' \notin L_b(Z_\beta)$ and $(\beta, b)$ stays unchanged;
  - on an $i$-edge to $u'$, since $\tau_{\beta, b}$ avoids $\top$, either $b \ge 1$ and $u' \notin L_{b-1}(Z_\beta)$ (decrement $b := b - 1$), or $b = 0$ — meaning the current phase has just traversed $N + 1$ increment-edges starting at some $u_{k_0} \notin F$ and ending at $u_{k_1}$ with $u_j \notin F$ for all $j \in [k_0, k_1)$ (allowing $u_{k_1} \in F$). Once that occurs, Adam has already broken $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ and may play arbitrarily thereafter.

For any consistent play $\tilde{\pi}$:
- If some phase reaches $b = 0$ and traverses an $(N+1)$-st $i$-edge at $(u_{k_1-1}, u_{k_1})$, then $u_j \notin F$ for all $j \in [k_0, k_1)$, so $u_{k_0} \notin F$ and $k' = \inf\{j > k_0 : u_j \in F\} \ge k_1$, yielding $\mathrm{Cst}(v_{k_0} \cdots v_{k'}) \ge \mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = N + 1 > N$; hence $\tilde{\pi} \notin \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.
- Otherwise, $\beta$ drops only finitely many times (stabilizing at some $\beta_0$ from some $k_0$), $F$ is never visited at or after $k_0$, and $b$ drops at most $N$ times (stabilizing at some $b_0$ from some $k_1 \ge k_0$) with no $i$-edges at or after $k_1$. Hence $u_{k_1}, u_{k_1+1}, \dots$ is consistent with $\tau_{\beta_0, b_0}$ in $\mathcal{P}_{b_0}(Z_{\beta_0})$, so $\min(\mathrm{Inf}(c_{b_0}(u_{k_1}\cdots)))$ is odd. If this minimum is $\ge 1$, then $\pi \notin \mathrm{Parity}(c)$. If it is $-1$, then $c(v_k) = m_k$ occurs infinitely often for $k \ge k_1$; since $m_k$ is non-increasing and stays $< d$, it stabilizes at some odd $m^* < d$, and no even color $\le m^*$ occurs after $k_1$, so infinitely many visits to $c(v_k) = m^*$ are unanswered, giving $\pi \notin \mathrm{Parity}(c)$. Either way, $\tilde{\pi} \notin \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.

Hence $Z = W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$. $\square$

*(Remark: By Lemma 0(3), $Z$ is upward-closed in $m$: $(v, m) \in Z \implies (v, m_0(v)) \in Z$.)*

---

## 4. Step 2: Uniform Product Cost-Büchi (`CostBüchi_M(F, N)`)

Fix even $d \ge 2$ and $N \in \mathbb{N}$. Write $W_E^{\mathrm{bnd}}(N) := \{v \in V : (v, m_0(v)) \in W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))\}$.

**Lemma 3 (Collapse for fixed $N$).** For any cost arena $\mathcal{A}$:
1. $W_E^{\mathrm{bnd}}(N) \subseteq W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N))$.
2. If $W_E^{\mathrm{bnd}}(N) = \emptyset$, then $W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)) = \emptyset$.

*Proof.* (1) holds immediately by taking $K = 0$. For (2), assume $W_E^{\mathrm{bnd}}(N) = \emptyset$. By Lemma 2, for every $v \in V$ we have $(v, m_0(v)) \notin Z$, so Adam has a winning strategy $\tau_v$ in $\mathcal{A} \times \mathcal{M}_0$ from $(v, m_0(v))$ against $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. Define a global strategy $\tau$ for Adam from any $v_0 \in V$: operate in phases starting at $u_{\mathrm{cur}} := v_0$, running $\tau_{u_{\mathrm{cur}}}$ (tracking memory $\mathcal{M}_0$ reset to $m_0(u_{\mathrm{cur}})$ at the start of the phase) until a finite prefix of the phase contains indices $k_0 < k_1$ with $m_j < d$ for all $j \in [k_0, k_1)$ and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = N + 1$; as soon as this happens, set $u_{\mathrm{cur}} := v_{k_1}$ and start a new phase from $(u_{\mathrm{cur}}, m_0(u_{\mathrm{cur}}))$.

Consider any consistent play $\pi = v_0, v_1, \dots$:
- Suppose infinitely many phases complete, say phase $r$ begins at $s_r$ and ends at $s_{r+1}$ ($s_0 < s_1 < \cdots$) with a half-open subinterval $[k_0^{(r)}, k_1^{(r)}) \subseteq [s_r, s_{r+1})$ (where $k_1^{(r)} = s_{r+1}$) on which the phase's memory (initialized at $m_0(v_{s_r})$) stays $< d$ and $\mathrm{Cst}(v_{k_0^{(r)}} \cdots v_{k_1^{(r)}}) = N + 1$. For **any** $K \ge 0$, pick $r$ with $s_r \ge K$. Let $m_j^{(K)}$ be the memory of $\pi_{K..\infty}$ initialized at $(v_K, m_0(v_K))$, and $m_j^{(r)}$ the memory of phase $r$ initialized at $(v_{s_r}, m_0(v_{s_r}))$. By consistency, $m_{s_r}^{(K)} \le m_0(v_{s_r}) = m_{s_r}^{(r)}$, so by Lemma 0(2), $m_j^{(K)} \le m_j^{(r)} < d$ for all $j \in [k_0^{(r)}, k_1^{(r)})$. Thus the $K$-run has $u_{k_0^{(r)}}^{(K)} \notin F$ and next $F$-visit $k' = \inf\{j > k_0^{(r)} : u_j^{(K)} \in F\} \ge k_1^{(r)}$, incurring cost $\mathrm{Cst}(v_{k_0^{(r)}} \cdots v_{k'}) \ge \mathrm{Cst}(v_{k_0^{(r)}} \cdots v_{k_1^{(r)}}) = N + 1 > N$, failing $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. Since $K$ was arbitrary, $\pi \notin \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.
- Suppose only finitely many phases complete, so some final phase starting at $s$ runs forever consistently with $\tau_{v_s}$ without ever triggering a restart. If its $\mathcal{M}_0$-run had any $k \ge s$ with $m_k < d$ and $k' = \inf\{j > k : m_j = d\} \in \mathbb{N} \cup \{\infty\}$ satisfying $\mathrm{Cst}(v_k \cdots v_{k'}) \ge N + 1$, then letting $k_1 \le k'$ be the earliest index $> k$ with $\mathrm{Cst}(v_k \cdots v_{k_1}) = N + 1$ gives $m_j < d$ for all $j \in [k, k_1)$, triggering a restart — contradiction. Hence the final phase's $\mathcal{M}_0$-run satisfies the gap bound $N$. Since $\tau_{v_s}$ wins against $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$, the tail $\pi_{s..\infty}$ must fail $\mathrm{Parity}(c)$, so $\pi \notin \mathrm{Parity}(c)$, and hence $\pi \notin \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. $\square$

**Lemma 4 ($M$-memory strategies for `CostBüchi_M(F, N)`).** For every even $d \ge 2$, every $N \in \mathbb{N}$, and every countable cost arena $\mathcal{A}$, Eve has a uniform winning strategy for $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ from $W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N))$ using memory structure $(M, m_0, \mu_N)$ with $|M| = d/2 + 1$.

*Proof.* Define an increasing transfinite sequence $(Y_\alpha)_{\alpha < \omega_1}$ in $V$ maintaining the invariant $\mathrm{Attr}_E^{\mathcal{A}}(Y_\alpha) = Y_\alpha$ at **every** ordinal $\alpha$:
- $Y_0 := \emptyset$.
- For a limit ordinal $\lambda$, set $Y_\lambda^{<} := \bigcup_{\alpha < \lambda} Y_\alpha$, $Y_\lambda := \mathrm{Attr}_E^{\mathcal{A}}(Y_\lambda^{<})$, and record the limit attractor layer $A_\lambda^{\lim} := Y_\lambda \setminus Y_\lambda^{<}$ together with its positional attractor strategy toward $Y_\lambda^{<}$.
- Given $Y_\alpha$, form the **subarena restriction** $\mathcal{A} \setminus Y_\alpha$ (deleting $Y_\alpha$ and all incident edges). Because $Y_\alpha = \mathrm{Attr}_E^{\mathcal{A}}(Y_\alpha)$, every $v \in V_E \setminus Y_\alpha$ has all its outgoing edges remaining in $\mathcal{A} \setminus Y_\alpha$, and every $v \in V_A \setminus Y_\alpha$ has at least one outgoing edge in $\mathcal{A} \setminus Y_\alpha$; hence $\mathcal{A} \setminus Y_\alpha$ is a valid dead-end-free cost arena.
- Let $W_\alpha := W_E^{\mathrm{bnd}}(N; \mathcal{A} \setminus Y_\alpha) = \{v \in V \setminus Y_\alpha : (v, m_0(v)) \in Z(\mathcal{A} \setminus Y_\alpha)\}$.
- If $W_\alpha = \emptyset$, halt at $\alpha_* := \alpha$. Otherwise set $Y_{\alpha+1} := \mathrm{Attr}_E^{\mathcal{A}}(W_\alpha \cup Y_\alpha)$ and record $A_\alpha := Y_{\alpha+1} \setminus (W_\alpha \cup Y_\alpha)$ together with its positional attractor strategy toward $W_\alpha \cup Y_\alpha$.

Since $V$ is countable, this halts at some $\alpha_* < \omega_1$. Put $Y := Y_{\alpha_*}$ (which is attractor-closed in $\mathcal{A}$).
- **From $V \setminus Y$:** Since $W_E^{\mathrm{bnd}}(N; \mathcal{A} \setminus Y) = W_{\alpha_*} = \emptyset$ holds literally, Lemma 3(2) applied directly to $\mathcal{A} \setminus Y$ gives Adam a winning strategy against $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ from every $v \in V \setminus Y$ in $\mathcal{A} \setminus Y$. Because $Y$ is attractor-closed, Eve has no edge from $V \setminus Y$ into $Y$, so this strategy is legal and winning in $\mathcal{A}$. Hence $W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)) \subseteq Y$.
- **From $Y$:** Every $v \in Y$ enters $Y$ at a unique least ordinal $\gamma(v) := \min\{\gamma \le \alpha_* : v \in Y_\gamma\} \ge 1$, partitioning $Y$ into
  $$Y \;=\; \bigsqcup_{\alpha < \alpha_*} (W_\alpha \sqcup A_\alpha) \;\sqcup\; \bigsqcup_{\substack{\lambda \le \alpha_* \\ \lambda \text{ limit}}} A_\lambda^{\lim}.$$
  (Here $W_\alpha$ and $A_\alpha$ have $\gamma(v) = \alpha + 1$, and $A_\lambda^{\lim}$ has $\gamma(v) = \lambda$.) Define $(\mu_N, \nu_N)$ by:
  $$\mu_N(m, (v, v')) := \begin{cases} \mu_0(m, v') & \text{if } v, v' \in W_\alpha \text{ for the same } \alpha, \\ m_0(v') & \text{otherwise,} \end{cases}$$
  and for $v \in V_E \cap Y$: if $v \in W_\alpha$, play $\sigma_{N, \alpha}(v, m)$ from Lemma 2 on $Z(\mathcal{A} \setminus Y_\alpha)$; if $v \in A_\alpha$, play the positional attractor strategy toward $W_\alpha \cup Y_\alpha$; if $v \in A_\lambda^{\lim}$, play the positional attractor strategy toward $Y_\lambda^{<}$.

  For monotonicity of $\gamma(v_k)$ along any consistent play $\pi = v_0, v_1, \dots$ from $Y$:
  - If $v_k \in W_\alpha$, then any move $(v_k, v_{k+1})$ either enters $Y_\alpha$ (strictly dropping $\gamma(v_{k+1}) \le \alpha < \alpha + 1 = \gamma(v_k)$) or stays in $\mathcal{A} \setminus Y_\alpha$, in which case $(v_{k+1}, \mu_0(m_k, v_{k+1})) \in Z(\mathcal{A} \setminus Y_\alpha)$ by Lemma 2 and hence $(v_{k+1}, m_0(v_{k+1})) \in Z(\mathcal{A} \setminus Y_\alpha)$ by Lemma 0(3), so $v_{k+1} \in W_\alpha$ ($\gamma(v_{k+1}) = \gamma(v_k)$).
  - If $v_k \in A_\alpha$, the positional attractor move stays in $A_\alpha$ or enters $W_\alpha \cup Y_\alpha$, never increasing $\gamma$.
  - If $v_k \in A_\lambda^{\lim}$, the positional attractor move stays in $A_\lambda^{\lim}$ or enters $Y_\lambda^{<}$, never increasing $\gamma$.

  By well-foundedness of ordinals, $\gamma(v_k)$ stabilizes at some $\gamma_0 \ge 1$. It cannot be a limit ordinal $\lambda$ (the positional attractor strategy on $A_\lambda^{\lim}$ reaches $Y_\lambda^{<}$ in finitely many steps), so $\gamma_0 = \alpha_0 + 1$ is a successor ordinal; similarly, the play exits $A_{\alpha_0}$ in finitely many steps and remains in $W_{\alpha_0}$ forever from some position $K'$ onward. At $K'$ (whether entered from outside $W_{\alpha_0}$ or starting at $K' = 0$), memory equals $m_0(v_{K'})$, and for all $k \ge K'$ it updates faithfully by $\mu_0$ and follows $\sigma_{N, \alpha_0}$ inside $\mathcal{A} \setminus Y_{\alpha_0}$. By Lemma 2, the run of $\pi_{K'..\infty}$ from $(v_{K'}, m_0(v_{K'}))$ lies in $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$, so $\pi \in \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$. $\square$

---

## 5. Step 3: Full Cost-Parity (`CostParity(c)`)

**Lemma 5 (Increasing countable union preserves $M$-memory).** For even $d \ge 2$, let $U_0 := \bigcup_{N \in \mathbb{N}} W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N))$ on any countable cost arena $\mathcal{A}$. Then Eve has a uniform winning strategy for $\mathrm{CostParity}(c)$ from $U_0$ using memory size $|M| = d/2 + 1$.

*Proof.* Put $V_N := W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N))$. Clearly $V_0 \subseteq V_1 \subseteq V_2 \subseteq \cdots$. For each $v \in U_0$, define $N(v) := \min\{N \in \mathbb{N} : v \in V_N\}$. Using the strategies $(\mu_N, \nu_N)$ from Lemma 4, define:
$$\mu_U(m, (v, v')) := \begin{cases} \mu_{N(v)}(m, (v, v')) & \text{if } N(v') = N(v), \\ m_0(v') & \text{otherwise,} \end{cases}
\qquad \nu_U(v, m) := \nu_{N(v)}(v, m).$$
Since every step consistent with $\nu_{N(v)}$ from $v \in V_{N(v)}$ stays in $V_{N(v)}$ (as Adam cannot be given a move outside $V_{N(v)}$), we have $N(v') \le N(v)$. Thus along any consistent play $\pi = v_0, v_1, \dots$ from $U_0$, the sequence $N(v_0) \ge N(v_1) \ge \cdots$ stabilizes at some $N^*$ from some position $K$ onward, where memory equals $m_0(v_K)$ and the play executes $(\mu_{N^*}, \nu_{N^*})$ inside $V_{N^*}$ thereafter. By Lemma 4 and Lemma 1(3), $\pi_{K..\infty} \in \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N^*) \subseteq \mathrm{CostParity}(c, N^*) \subseteq \mathrm{CostParity}(c)$, so $\pi \in \mathrm{CostParity}(c)$. $\square$

**Proof of the Main Theorem.** For $d = 0$, every play satisfies $\mathrm{CostParity}(c)$ trivially with $|M| = 1$.

For even $d \ge 2$ ($\ell = d/2$), build an increasing transfinite sequence $(X_\alpha)_{\alpha < \omega_1}$ in $V$ maintaining $\mathrm{Attr}_E^{\mathcal{A}}(X_\alpha) = X_\alpha$ at every ordinal (matching Lemma 4 uniformly):
- $X_0 := \emptyset$.
- For a limit ordinal $\lambda$, set $X_\lambda^{<} := \bigcup_{\alpha < \lambda} X_\alpha$, $X_\lambda := \mathrm{Attr}_E^{\mathcal{A}}(X_\lambda^{<})$, and record $B_\lambda^{\lim} := X_\lambda \setminus X_\lambda^{<}$ with its positional attractor strategy toward $X_\lambda^{<}$.
- Given $X_\alpha$, form the dead-end-free subarena restriction $\mathcal{A} \setminus X_\alpha$.
- Let $U_\alpha := \bigcup_{N \in \mathbb{N}} W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N) \text{ in } \mathcal{A} \setminus X_\alpha)$.
- If $U_\alpha = \emptyset$, halt at $\alpha_* := \alpha$. Otherwise set $X_{\alpha+1} := \mathrm{Attr}_E^{\mathcal{A}}(U_\alpha \cup X_\alpha)$ and record $B_\alpha := X_{\alpha+1} \setminus (U_\alpha \cup X_\alpha)$ with its positional attractor strategy toward $U_\alpha \cup X_\alpha$.

Since $V$ is countable, the sequence halts at some $\alpha_* < \omega_1$. Put $X := X_{\alpha_*}$ (attractor-closed in $\mathcal{A}$).

1. **Adam wins from $V \setminus X$:** Because $U_{\alpha_*} = \emptyset$, for every $v \in V \setminus X$ and every $n \in \mathbb{N}$, Adam has a winning strategy $\tau_{v, n}$ in $\mathcal{A} \setminus X$ (valid in $\mathcal{A}$ since $X$ is attractor-closed) against $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, n)$. From any $v_0 \in V \setminus X$, Adam plays in phases $n = 0, 1, 2, \dots$: starting phase $n$ at index $s_n$ and vertex $u_n = v_{s_n}$ (resetting simulated memory to $m_0(u_n)$), follow $\tau_{u_n, n}$ until a finite prefix of phase $n$ exhibits indices $s_n \le k_0 < k_1$ with $m_j < d$ for all $j \in [k_0, k_1)$ and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = n + 1$. Take $k_0' \le k_0$ minimal in $[s_n, k_0]$ such that $m_j < d$ for all $j \in [k_0', k_1)$; then either $k_0' = s_n$ (so $m_{k_0'} = m_0(u_n) = c(v_{k_0'})$ is odd) or $m_{k_0'-1} = d$ (again giving $c(v_{k_0'}) = m_{k_0'}$ odd), and $\mathrm{Cst}(v_{k_0'} \cdots v_{k_1}) \ge n + 1$. As soon as $k_1$ is reached, increment $n$ to $n + 1$ and restart phase $n + 1$ at $s_{n+1} := k_1$ and $u_{n+1} := v_{k_1}$.
   - If infinitely many phases complete, then in each phase $n$ (with half-open interval $[k_0'^{(n)}, k_1^{(n)}) \subseteq [s_n, s_{n+1})$), Lemma 1(1) applied to the phase-$n$ suffix $\pi_{s_n..\infty}$ (whose $\mathcal{M}_0$-run starts at $(u_n, m_0(u_n))$) guarantees a position $p_n \in [k_0'^{(n)}, k_1^{(n)})$ with $c(v_{p_n})$ odd and $\mathrm{cor}_{p_n}(\pi, c) = \mathrm{cor}_{p_n - s_n}(\pi_{s_n..\infty}, c) \ge \lceil (n+1)/\ell \rceil$. Since $p_n < k_1^{(n)} = s_{n+1} \le k_0'^{(n+1)} \le p_{n+1}$, the indices satisfy $p_0 < p_1 < \cdots$ strictly and $\limsup_k \mathrm{cor}_k(\pi, c) = \infty$, so $\pi \notin \mathrm{CostParity}(c)$.
   - If some phase $n$ runs forever from $s_n$ without ever triggering a restart, then (exactly as in Lemma 3(2)) the phase-$n$ $\mathcal{M}_0$-run of $\pi_{s_n..\infty}$ from $(u_n, m_0(u_n))$ satisfies the gap bound $n$. Since $\tau_{u_n, n}$ wins against $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, n)$, $\pi_{s_n..\infty}$ must fail $\mathrm{Parity}(c)$, so $\pi \notin \mathrm{Parity}(c)$ and hence $\pi \notin \mathrm{CostParity}(c)$.

   Thus $W_E(\mathrm{CostParity}(c)) \subseteq X$.

2. **Eve wins from $X$ with memory $|M| = d/2 + 1$:** Partition $X$ by $\gamma(v) := \min\{\gamma \le \alpha_* : v \in X_\gamma\}$ into $\bigsqcup_{\alpha < \alpha_*} (U_\alpha \sqcup B_\alpha) \sqcup \bigsqcup_{\lambda \le \alpha_* \text{ limit}} B_\lambda^{\lim}$. Combine $(\mu_{U_\alpha}, \nu_{U_\alpha})$ on $U_\alpha$ (Lemma 5 applied to $\mathcal{A} \setminus X_\alpha$) with the positional attractor strategies on $B_\alpha$ (toward $U_\alpha \cup X_\alpha$) and $B_\lambda^{\lim}$ (toward $X_\lambda^{<}$), setting $\mu(m, (v, v')) := \mu_{U_\alpha}(m, (v, v'))$ when $v, v' \in U_\alpha$ for the same $\alpha$, and $\mu(m, (v, v')) := m_0(v')$ otherwise. Along any consistent play starting in $X$, $\gamma(v_k)$ is non-increasing (any move leaving $U_\alpha$ enters $X_\alpha$, strictly dropping $\gamma$), stabilizes at some successor ordinal $\alpha_0 + 1$ (cannot stay in $B_\lambda^{\lim}$ forever), exits $B_{\alpha_0}$ in finitely many steps, and stays in $U_{\alpha_0}$ forever (with memory reset to $m_0(v_{K'})$ at entry $K'$), hence satisfies $\mathrm{CostParity}(c)$ by Lemma 5.

**Special case: $\mathrm{CostB\ddot{u}chi}$ ($d = 1$, colors $\{0, 1\}$, $F = c^{-1}(0)$).** Since $\mathrm{CostParity}(c) = \mathrm{CostB\ddot{u}chi}(F)$ requires no memory structure $M$ at all ($|M| = 1$), apply the exact same parity-game layer construction $\mathcal{P}_b(Z)$ of §3 directly on $V \cup \{\top, \bot\}$ (without $M$):
- every $v \in F \cap \mathrm{Pre}_{\mathrm{all}}(Z)$ redirects to $\top$ (color $0$);
- every $v \in F \setminus \mathrm{Pre}_{\mathrm{all}}(Z)$ redirects to $\bot$ (color $1$);
- every $v \in V \setminus F$ has color $1$, keeps every $\varepsilon$-edge unchanged, and redirects every $i$-edge $(v, v')$ to $\top$ if $b \ge 1$ and $v' \in L_{b-1}(Z)$, and to $\bot$ otherwise (all $i$-edges go to $\bot$ at $b = 0$).

Set $L_b(Z) := W_E(\mathcal{P}_b(Z)) \cap V$ and $Z := \bigcap_{\beta < \omega_1} Z_\beta$ with $Z_0 = V$, $Z_{\beta+1} = L_N(Z_\beta)$. This handles mixed $\varepsilon$/$i$ Adam vertices exactly, yields a **positional** winning strategy for Eve on $Z = W_E(\mathrm{BndCostB\ddot{u}chi}(F, N))$, and the identical two-level **subarena-restriction** slice decompositions (with limit-ordinal attractor closure) of §§4–5 yield a **positional** ($|M| = 1$) winning strategy for Eve on $W_E(\mathrm{CostB\ddot{u}chi}(F))$. $\square$

---

## 6. Verification (`verify.py`)

`verify.py` (Python 3.9+, pure integer/tuple/frozenset/dict/str arithmetic, AST-audited for zero floats, zero complex, zero `ast.Div`, zero `ast.FloorDiv`) checks:
1. **Exact Zielonka min-parity solver** (supporting priority `-1` for $c(v) = m$).
2. **Exact $\mu_0$-monotonicity check (Lemma 0)** and **exact implementation of Lemmas 1–5 & Main Theorem** (`BndCostBüchi_M(F, N)`, `CostBüchi_M(F, N)`, `CostParity(c)`) compared against the independent *FSTTCS 2012* `PCRR(c)` Algorithm 1 solver.
3. **Regression tests for both Gate 1 catches:**
   - 5-vertex separation `v0(3) -i-> v1(1) -ε-> v2(2) -i-> v3(2) -i-> v4(0)↺` (`N = 2`: `cor = [1,2,0,0,0]`, so in `BndCostParity(c, 2)`, yet `(v0, 3) ∉ Z(N=2)` and `(v0, 3) ∈ Z(N=4)` for `ℓ·N = 4`);
   - Stale-memory separation `v0(1) -ε-> v1(2) -i-> v1(2)↺` (`(v0, 1) ∉ Z` for every `N`, yet `(v1, 4) ∈ Z(N=0)` and `v0 ∈ W_E(CostBüchi_M(F, 0))`);
   - Mixed $\varepsilon$/$i$ Adam `CostBüchi` vertex `v0(1) ∈ V_A` (`v0 -ε-> v1(0)↺`, `v0 -i-> v2(0)↺`): verifies `P_b(Z)` on `V` includes `v0` for `N = 1` and excludes `v0` for `N = 0`.
4. **Audit regression tests (fixed-$N$ and half-open $[k_0, k_1)$):**
   - 3-vertex cycle $v_0(1) \xrightarrow{i} v_1(2) \xrightarrow{i} v_2(0) \xrightarrow{\varepsilon} v_0(1)$ at $N = 1$: verifies $v_0 \notin W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, 1))$, no closed $[k_0, k_1]$ with $m_j < 2$ and $\mathrm{Cst} = 2$ occurs, and half-open $[0, 2)$ triggers immediately;
   - 3-vertex arena $\{y, v, w\}$ ($d = 2, N = 0$ and `CostBüchi` $d = 1, N = 0$): verifies subarena-restriction Lemma 4 returns $\{y, v, w\}$;
   - 60 random `(arena, N)` pairs ($d \in \{2, 4\}$, $N \in \{0, 1, 2\}$) plus 100 random arenas ($d = 2, N = 0$) comparing fixed-$N$ `solve_cost_parity_n_proof` against an independent exact fixed-$N$ parity-game oracle for $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.
5. **Benchmarks & random arenas:** *FSTTCS 2012* Fig. 1, *CSL 2013* Ex. 8 (truncated with `i`-edges before color `0`), $\varepsilon$-loop & $F \setminus \mathrm{Pre}_{\mathrm{all}}(Z)$ traps, multi-slice reset test, **40 random cost-parity arenas** ($d \in \{2, 4\}$), and **15 random `CostBüchi` arenas** ($d = 1$, positional $|M|=1$), all certified by exact SCC/cycle analysis against ALL Adam strategies.

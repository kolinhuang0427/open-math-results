# Proof: `HALT(1, D)` and `DHALT(1, D)` Are $\mathsf{NL}$-Complete for Every Fixed $D \ge 1$

## Model & Notation (matching `ECCC TR15-036` §2.1 verbatim)

Fix finite alphabets $\Sigma \supseteq \{0, 1\}$ and $\Gamma \supseteq \Sigma$, a blank symbol $L \in \Gamma \setminus \Sigma$, and a constant integer $D \in \mathbb{N} = \{0, 1, 2, \dots\}$. A one-tape nondeterministic Turing machine (NTM) is an $8$-tuple $M = (Q, \Sigma, \Gamma, L, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ with $q := |Q|$, pairwise distinct $q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}} \in Q$, and total transition function
$$\delta : (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma \to \mathcal{P}(Q \times \Gamma \times \{-1, +1\}) \setminus \{\emptyset\}.$$
Tape cells are indexed by $\mathbb{Z}$. On input $w = w_0 w_1 \cdots w_{n-1} \in \Sigma^n$ ($n \ge 0$), cell $i$ initially holds $w_i$ for $0 \le i < n$ and $L$ for all other $i \in \mathbb{Z}$; the head starts at cell $0$ in state $q_0$. A computation stops upon entering $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$. Notice that $M$ is deterministic (a DTM) iff $|\delta(s, a)| = 1$ for every $(s, a) \in (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma$.

We have $M \in \mathrm{HALT}(1, D)$ iff for every $n \in \mathbb{N}$, every $w \in \Sigma^n$, and every computation $\zeta$ of $M$ on $w$, $|\zeta| \le n + D$. Equivalently, $M \notin \mathrm{HALT}(1, D)$ iff there exist $n \in \mathbb{N}$, $w \in \Sigma^n$, and a valid computation prefix of $M$ on $w$ of length $n + D + 1$ (where the first $n + D$ configurations lie in $Q_{\mathrm{nh}} := Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$). $\mathrm{DHALT}(1, D)$ is the restriction of $\mathrm{HALT}(1, D)$ to DTMs.

*(When $D = 0$, every $M$ makes at least $1 > 0 = 0 + 0$ step on the empty input $\varepsilon$ since $q_0 \in Q_{\mathrm{nh}}$, so $\mathrm{HALT}(1, 0) = \mathrm{DHALT}(1, 0) = \emptyset$, decidable in $O(1)$ time as noted in `TR15-036` §5.2.)*

---

## Theorem 1

*For every fixed integer $D \ge 1$ and fixed alphabets $\Sigma, \Gamma$ as above:*
1. *Both $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$ are **$\mathsf{NL}$-complete** under logspace many-one reductions (and hence in $\mathsf{P}$).*
2. *In the RAM model (with input size measured by $q = |Q|$ as in `TR15-036` §4.1), $\mathrm{DHALT}(1, D)$ is decidable in deterministic time $O_{D, \Gamma}(q)$, and $\mathrm{HALT}(1, D)$ is decidable in deterministic time $O_{D, \Gamma}(q^2)$.*

*(Note: in the RAM bounds, if $M$ is given as a list of transitions of length $E_M = \sum_{s,a}|\delta(s,a)|$, the deterministic time is $O_{D, \Gamma}(q \cdot E_M)$, which is $O_{D, \Gamma}(q)$ for DTMs since $E_M = O(q)$ and $O_{D, \Gamma}(q^2)$ for NTMs since $E_M \le 2 q^2 |\Gamma|^2$.)*

---

## Part 1: Basic Kinematics & Upper Bound ($\mathsf{NL}$ and $O(q)$/$O(q^2)$ Time)

Fix any computation prefix $\zeta$ of length $T$ starting at cell $0$ in state $q_0$. For each $0 \le t \le T$, let $\mathrm{pos}(t) \in \mathbb{Z}$ be the head position after $t$ transitions, $L_t$ be the number of left ($-1$) moves among the first $t$ transitions, $R_t = t - L_t$ be the number of right ($+1$) moves, $m_t := \max_{0 \le s \le t} \mathrm{pos}(s) \ge 0$ be the rightmost visited cell index, and $d_t := m_t - \mathrm{pos}(t) \ge 0$.

**Kinematic Identities (for every $0 \le t \le T$).**
1. Since $\mathrm{pos}(t) = R_t - L_t = t - 2L_t$, we have
   $$t - m_t \;=\; 2 L_t - d_t.$$
2. Let $s \le t$ satisfy $\mathrm{pos}(s) = m_t$. Between steps $s$ and $t$, the head moves from cell $m_t$ to cell $m_t - d_t$ using $\pm 1$ steps, so it performs at least $d_t$ left moves during $(s, t]$. Hence $d_t \le L_t$, and therefore
   $$0 \;\le\; d_t \;\le\; L_t \;\le\; 2 L_t - d_t \;=\; t - m_t.$$

### Finite Blank-Tail Subgraph $H_{M, D}$

For any state $s_0 \in Q$, any left-tape tuple $\mathbf{u} = (u_0, \dots, u_{D-1}) \in \Gamma^D$, and any integer $B \le D$, define the Boolean predicate $\mathrm{Tail}(s_0, \mathbf{u}, B)$ to be true iff either:
- $B < 0$, or
- $B \ge 0$ and $M$, started in state $s_0$ at cell index $D$ on the finite tape segment $\tau_0 := (u_0, \dots, u_{D-1}, L, L, \dots, L) \in \Gamma^{2D+1}$ (representing cells $[n - D, n + D]$ with cells $< n - D$ and $> n + D$ holding $L$), admits a computation prefix of $B$ transitions whose configurations at steps $0, 1, \dots, B$ all lie in $Q_{\mathrm{nh}}$ (hence extending by at least one further transition to a prefix of length $B + 1$).

*Correctness of truncation:* Starting at index $D$, during the first $B \le D$ transitions the head index stays in $[D - B, D + B] \subseteq [0, 2D]$ at steps $0, \dots, B$ (never reading outside $[0, 2D]$ before step $B + 1$). Thus $\mathrm{Tail}(s_0, \mathbf{u}, B)$ holds iff $M$ started in state $s_0$ at cell $n$ on **any** infinite tape matching $\mathbf{u}$ on $[n - D, n - 1]$ and $L$ on $[n, n + D]$ (regardless of the contents of cells in $(-\infty, n - D - 1] \cup [n + D + 1, +\infty)$) admits a computation of length at least $B + 1$ (if $B \ge 0$).

*Complexity of evaluating $\mathrm{Tail}$:* The configuration set $\mathcal{H} := Q_{\mathrm{nh}} \times \{0, \dots, 2D\} \times \Gamma^{2D+1}$ has size at most $q (2D + 1) |\Gamma|^{2D+1} = O_{D, \Gamma}(q)$.
- In **$\mathsf{NL}$**: guess a sequence of $B$ transitions from $(s_0, D, \tau_0)$ storing only the current $(s, \mathrm{idx}, \tau) \in \mathcal{H}$ and step counter $b \in \{0, \dots, B\}$ — total space $\log_2 q + O_{D, \Gamma}(1) = O(\log q)$ bits!
- In **deterministic time**: compute $T[b][s, \mathrm{idx}, \tau] := \mathbf{1}[M \text{ stays in } Q_{\mathrm{nh}} \text{ for } b \text{ steps from } (s, \mathrm{idx}, \tau)]$ by dynamic programming for $b = 0, 1, \dots, D$: $T[0] \equiv 1$, and $T[b][s, \mathrm{idx}, \tau] = 1$ iff some $(s', a', \mu) \in \delta(s, \tau[\mathrm{idx}])$ has $s' \in Q_{\mathrm{nh}}$ and $T[b - 1][s', \mathrm{idx} + \mu, \tau[\mathrm{idx} \mapsto a']] = 1$. (Out-of-bounds indices cannot occur at $b \le D$ when evaluated only on reachable $|\mathrm{idx} - D| \le D - b$.) Each round scans each transition $(s, \tau[\mathrm{idx}]) \to (s', a', \mu)$ once per $(\mathrm{idx}, \tau)$, taking total time $O_{D, \Gamma}(q)$ for DTMs and $O_{D, \Gamma}(q^2)$ for NTMs (actually $O_{D, \Gamma}(E_M)$).

### Finite Frontier Graph $G_{M, D}$

Define the directed graph $G_{M, D}$ with vertex set
$$V := \bigl\{(s, \mathbf{w}, \ell, d) \in Q_{\mathrm{nh}} \times \Gamma^{D+1} \times \{0, \dots, D\} \times \{0, \dots, D\} : d \le \ell \text{ and } 2\ell - d \le D\bigr\}$$
together with a single target vertex $\mathsf{VIOL}$ (and no edges leaving $\mathsf{VIOL}$).
Start vertices are $S_0 := \bigl\{(q_0, (L, \dots, L, a), 0, 0) : a \in \Sigma\bigr\} \subseteq V$.
(Note: $\mathbf{w} = (w_0, \dots, w_D)$ stores the tape contents of cells $[m - D, m]$, with cell $m - d$ at index $D - d$.)

From each vertex $v = (s, \mathbf{w}, \ell, d) \in V$, let $a := w_{D - d}$. For each transition $(s', a', \mu) \in \delta(s, a)$, let $\mathbf{w}' := \mathbf{w}[D - d \mapsto a']$ and define the outgoing edge(s) as follows:
1. **Left move ($\mu = -1$):** set $\ell' := \ell + 1$, $d' := d + 1$, $\lambda' := 2\ell' - d'$.
   - If ($s' \in Q_{\mathrm{nh}}$ and $\lambda' \ge D + 1$) or ($s' \notin Q_{\mathrm{nh}}$ and $\lambda' \ge D + 2$): add edge $v \to \mathsf{VIOL}$.
   - Otherwise, if $s' \in Q_{\mathrm{nh}}$: we have $d' = d + 1 \le \ell + 1 = \ell' \le 2\ell' - d' = \lambda' \le D$, so $(s', \mathbf{w}', \ell', d') \in V$; add edge $v \to (s', \mathbf{w}', \ell', d')$.
   - (If $s' \notin Q_{\mathrm{nh}}$ and $\lambda' \le D + 1$: computation halted legally; add no edge.)
2. **Right move inside frontier ($\mu = +1$ and $d > 0$):** set $\ell' := \ell$, $d' := d - 1$, $\lambda' := 2\ell' - d'$.
   - If ($s' \in Q_{\mathrm{nh}}$ and $\lambda' \ge D + 1$) or ($s' \notin Q_{\mathrm{nh}}$ and $\lambda' \ge D + 2$): add edge $v \to \mathsf{VIOL}$.
   - Otherwise, if $s' \in Q_{\mathrm{nh}}$: note $d' = d - 1 < d \le \ell = \ell' \le 2\ell' - d' = \lambda' \le D$, so $(s', \mathbf{w}', \ell', d') \in V$; add edge $v \to (s', \mathbf{w}', \ell', d')$.
3. **Right move advancing frontier ($\mu = +1$ and $d = 0$):** let $\mathbf{u} := (w'_1, \dots, w'_D) \in \Gamma^D$.
   - *(Branch A — input ends at $n = m + 1$, cell $m + 1$ holds $L$):* if $\mathrm{Tail}(s', \mathbf{u}, D - 2\ell)$ is true, add edge $v \to \mathsf{VIOL}$. *(Notice that if $2\ell \ge D + 1$, then $D - 2\ell < 0$, so $\mathrm{Tail}(s', \mathbf{u}, D - 2\ell)$ is true even if $s' \notin Q_{\mathrm{nh}}$.)*
   - *(Branch B — input continues, $n \ge m + 2$):* if $s' \in Q_{\mathrm{nh}}$, then since $v \in V$ has $d = 0$ we have $2\ell = 2\ell - 0 \le D$ (and hence $\ell \le D$), so for every $b \in \Sigma$ we have $(s', (u_0, \dots, u_{D-1}, b), \ell, 0) \in V$; add edge $v \to (s', (u_0, \dots, u_{D-1}, b), \ell, 0)$.

### Exact Equivalence Claim

$$M \notin \mathrm{HALT}(1, D) \;\iff\; \mathrm{Tail}(q_0, L^D, D) \;\text{ or }\; \bigl(\mathsf{VIOL} \text{ is reachable from } S_0 \text{ in } G_{M, D}\bigr).$$

**Proof of ($\Leftarrow$, Soundness).**
- If $\mathrm{Tail}(q_0, L^D, D)$ holds, $M$ on the empty input $w = \varepsilon$ ($n = 0$) admits a computation of length $\ge D + 1 > 0 + D$.
- Suppose there is a directed path $v_0 \to v_1 \to \dots \to v_r \to \mathsf{VIOL}$ in $G_{M, D}$ with $v_0 = (q_0, (L, \dots, L, a_0), 0, 0) \in S_0$. Let $a_0, a_1, \dots, a_m \in \Sigma$ be the sequence of symbols guessed initially ($a_0$) and on each Branch B step ($b = a_1, \dots, a_m$), and set $w := a_0 a_1 \cdots a_m \in \Sigma^{m+1}$ (so $n := |w| = m + 1$). By straightforward induction on $k = 0, \dots, r$, the vertices $v_k = (s_k, \mathbf{w}_k, \ell_k, d_k)$ faithfully simulate a valid computation prefix of $M$ on $w$ after $k$ transitions such that:
  - $m_k \le m$ equals the number of Branch B steps taken among the first $k$ transitions (cell $m_k + 1$ has never been read yet, and at step $k$ the head is at cell $m_k - d_k$ in state $s_k$);
  - $\ell_k = L_k$, $d_k = m_k - \mathrm{pos}(k)$, hence $k - m_k = 2\ell_k - d_k$;
  - $\mathbf{w}_k$ equals the exact tape contents of $M$ on cells $[m_k - D, m_k]$ (at $k = 0$, cells $[-D, -1]$ are $L$ and cell $0$ is $a_0$; each transition updates the cell at index $D - d_k$; each Branch B step moves the frontier to a never-visited cell $m_k + 1 \le m$, which still holds its initial symbol $a_{m_k + 1}$).
  Now inspect the final step $v_r \to \mathsf{VIOL}$ (note $m_r = m$, since no further Branch B occurs):
  - *Via rule 1 or rule 2:* after transition $r + 1$ (reading cell $m - d_r \le m$, never touching cell $m + 1$), the machine is in state $s'$ with lag $\lambda' = (r + 1) - m = 2\ell' - d'$. If $s' \notin Q_{\mathrm{nh}}$, then $\lambda' \ge D + 2$, so $r + 1 \ge m + D + 2 = n + D + 1 > n + D$. If $s' \in Q_{\mathrm{nh}}$, then $\lambda' \ge D + 1$, so $r + 1 \ge m + D + 1 = n + D$, and since $\delta$ is total on $Q_{\mathrm{nh}} \times \Gamma$, the computation extends by at least one more step to length $\ge n + D + 1 > n + D$.
  - *Via rule 3 Branch A:* we have $d_r = 0$, so transition $r + 1$ moves the head from cell $m$ to cell $m + 1 = n$ (reading $a_m$, never reading cell $n$ before step $r + 1$), reaching state $s'$ at step $t_0 := r + 1 = m + 1 + 2\ell_r = n + 2\ell_r$. The tape contents on $[n - D, n - 1] = [m + 1 - D, m]$ are exactly $\mathbf{u} = (w'_1, \dots, w'_D)$, and all cells $\ge n$ have never been visited and thus hold $L$ (cells $< n - D$ may have been written earlier when $m_k < n - 1$, but are never read in the next $B \le D$ steps). If $D - 2\ell_r < 0$, then $t_0 = n + 2\ell_r \ge n + D + 1 > n + D$ already. Otherwise $B := D - 2\ell_r \ge 0$, and $\mathrm{Tail}(s', \mathbf{u}, B)$ extends this prefix by $B$ non-halting transitions (hence at least $B + 1$ transitions), giving a computation on $w$ of length $\ge t_0 + B + 1 = n + D + 1 > n + D$.

**Proof of ($\Rightarrow$, Completeness).**
Suppose $M \notin \mathrm{HALT}(1, D)$, witnessed by an input $w = a_0 \cdots a_{n-1} \in \Sigma^n$ and a valid computation prefix $\zeta$ of $M$ on $w$ of length $n + D + 1$ (so $s(t) \in Q_{\mathrm{nh}}$ for all $0 \le t \le n + D$).
- If $n = 0$, the tape initially holds $L$ everywhere, so $\zeta$ witnesses $\mathrm{Tail}(q_0, L^D, D)$.
- Suppose $n \ge 1$. Consider the step indices $t \in \{0, 1, \dots, n + D + 1\}$. Since $\mathrm{pos}(n + D) \le n - 1$ would imply
  $$2 L_{n+D} - d_{n+D} \;=\; (n + D) - m_{n+D} \;\ge\; (n + D) - (n - 1) \;=\; D + 1$$
  with $s(n + D) \in Q_{\mathrm{nh}}$, at least one of the following events occurs at some $t \in \{1, \dots, n + D\}$:
  - (b) $\mathrm{pos}(t) = n$ (the head enters cell $n$ for the first time), or
  - (c) $m_t \le n - 1$, and either ($s(t) \in Q_{\mathrm{nh}}$ and $2 L_t - d_t \ge D + 1$) or ($s(t) \notin Q_{\mathrm{nh}}$ and $2 L_t - d_t \ge D + 2$).
  Let $t^* \in \{1, \dots, n + D\}$ be the **smallest** index where (b) or (c) occurs. For every $0 \le t < t^*$, we have $m_t \le n - 1$, $s(t) \in Q_{\mathrm{nh}}$ (since $t < n + D$), and $2 L_t - d_t \le D$, hence by Kinematic Identity 2 we have $0 \le d_t \le L_t \le D$. Moreover, at $t = 0$, $v_0 := (q_0, (L, \dots, L, a_0), 0, 0) \in S_0$. By induction on $t = 0, \dots, t^* - 1$, the transitions of $\zeta$ produce a valid path $v_0 \to v_1 \to \dots \to v_{t^* - 1}$ in $G_{M, D}$, where $v_t = (s(t), \mathrm{tape}_t[m_t - D .. m_t], L_t, d_t) \in V$ (whenever $m_t = m_{t-1} + 1$, the newly visited cell $m_t \le n - 1$ holds $a_{m_t} \in \Sigma$, matching Branch B).
  At transition $t^*$ from $v_{t^* - 1}$:
  - If (c) occurs: note that $m_{t^*} = m_{t^* - 1} + 1$ cannot happen here, because then $d_{t^* - 1} = 0$ and $2 L_{t^*} - d_{t^*} = 2 L_{t^* - 1} - 0 \le D$ (since $v_{t^* - 1} \in V$). Hence transition $t^*$ executes rule 1 ($\mu = -1$) or rule 2 ($\mu = +1, d_{t^*-1} > 0$), and condition (c) triggers the edge $v_{t^* - 1} \to \mathsf{VIOL}$!
  - If (b) occurs (and (c) did not): then $m_{t^* - 1} = n - 1$, $d_{t^* - 1} = 0$, and transition $t^*$ has $\mu = +1$ (rule 3), entering cell $n$ at step $t^* = n + 2 L_{t^* - 1}$ with tape contents on $[n - D, n - 1]$ equal to $\mathbf{u} = (w'_1, \dots, w'_D)$, and all cells in $[n, +\infty)$ still holding $L$ (since cell $n$ was never visited before $t^*$). If $2 L_{t^* - 1} \ge D + 1$, then $D - 2 L_{t^* - 1} < 0$ so $\mathrm{Tail}$ is trivially true. Otherwise $B := D - 2 L_{t^* - 1} \ge 0$, and since $\zeta$ stays in $Q_{\mathrm{nh}}$ through step $n + D = t^* + B$, the remaining $B$ transitions of $\zeta$ stay inside $[n - B, n + B] \subseteq [n - D, n + D]$ and hence witness $\mathrm{Tail}(s(t^*), \mathbf{u}, B)$. Thus Branch A emits the edge $v_{t^* - 1} \to \mathsf{VIOL}$! $\square$

**Complexity bounds from the claim.**
- **$\mathsf{NL}$:** Non-deterministically check $\mathrm{Tail}(q_0, L^D, D)$, or guess $v_0 \in S_0$ and follow edges of $G_{M, D}$ (nondeterministically checking $\mathrm{Tail}$ on Branch A in $O(\log q)$ space) to reach $\mathsf{VIOL}$. Each vertex of $G_{M, D}$ uses $\log_2 q + O_{D, \Gamma}(1) = O(\log q)$ bits! Hence $\neg\mathrm{HALT}(1, D) \in \mathsf{NL}$ and $\neg\mathrm{DHALT}(1, D) \in \mathsf{NL}$. By Immerman–Szelepcsényi ($\mathsf{NL} = \mathsf{coNL}$), both $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$ lie in $\mathsf{NL} \subseteq \mathsf{P}$.
- **Deterministic time:** Precompute the DP table $T[b][s, \mathrm{idx}, \tau]$ for all $0 \le b \le D$ in time $O_{D, \Gamma}(q)$ (for DTMs) or $O_{D, \Gamma}(q^2)$ (for NTMs; in general $O_{D, \Gamma}(E_M)$). Then build $G_{M, D}$ (having $|V| \le q(D+1)^2|\Gamma|^{D+1} = O_{D, \Gamma}(q)$ vertices and $O_{D, \Gamma}(E_M)$ edges, querying $T[D - 2\ell]$ in $O(1)$ time on Branch A) and run BFS from $S_0$ to $\mathsf{VIOL}$. Total deterministic time is $O_{D, \Gamma}(q)$ for $\mathrm{DHALT}(1, D)$ and $O_{D, \Gamma}(q^2)$ for $\mathrm{HALT}(1, D)$.

---

## Part 2: $\mathsf{NL}$-Hardness of `DHALT(1, D)` and `HALT(1, D)` for Every Fixed $D \ge 1$

We give a single logspace many-one reduction from directed $s$-$t$ connectivity ($\mathrm{STCONN}$, which is $\mathsf{NL}$-complete) to $\neg\mathrm{DHALT}(1, D)$ whose output machine is **deterministic** (hence simultaneously reducing $\mathrm{STCONN}$ to $\neg\mathrm{HALT}(1, D)$). Since $\mathsf{NL} = \mathsf{coNL}$, this proves both $\mathrm{DHALT}(1, D)$ and $\mathrm{HALT}(1, D)$ are $\mathsf{NL}$-complete.

Given a directed graph $G = (V_G, E_G)$ with distinct or equal vertices $s, t \in V_G$ (where each vertex $u \in V_G$ has an indexed adjacency list $(v_{u, 0}, \dots, v_{u, k_u - 1})$ of length $k_u = \deg^+_G(u)$), construct a one-tape DTM $M_G = (Q, \Sigma, \Gamma, L, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ as follows:
1. **Vertex gadgets:** For each $u \in V_G \setminus \{t\}$, let $r_u := \max(1, \lceil \log_2 k_u \rceil)$ if $k_u \ge 1$.
   - If $k_u = 0$: add a single state $\mathrm{root}(u)$ with $\delta(\mathrm{root}(u), a) = \{(q_{\mathrm{rej}}, a, +1)\}$ for all $a \in \Gamma$.
   - If $k_u = 1$: add a single state $\mathrm{root}(u)$ with $\delta(\mathrm{root}(u), a) = \{(\mathrm{root}(v_{u, 0}), a, +1)\}$ for $a \in \{0, 1\}$, and $\{(q_{\mathrm{rej}}, a, +1)\}$ for all $a \in \Gamma \setminus \{0, 1\}$.
   - If $k_u \ge 2$: add a full binary decision tree of height $r_u$ with $2^{r_u} - 1$ internal states $(u, p)$ indexed by binary strings $p \in \{0, 1\}^{< r_u}$, setting $\mathrm{root}(u) := (u, \varepsilon)$. For every $p \in \{0, 1\}^{< r_u}$:
     - On $a \in \Gamma \setminus \{0, 1\}$ (in particular on $L$): move to $(q_{\mathrm{rej}}, a, +1)$.
     - On $a \in \{0, 1\}$: if $|p| < r_u - 1$, move to $((u, pa), a, +1)$; if $|p| = r_u - 1$, let $j := \mathrm{val}(pa) \in \{0, \dots, 2^{r_u} - 1\}$, and move to $(\mathrm{root}(v_{u, j}), a, +1)$ if $j < k_u$, else to $(q_{\mathrm{rej}}, a, +1)$.
2. **Target gadget:** Add $D + 1$ states $t_0, t_1, \dots, t_D$ and set $\mathrm{root}(t) := t_0$. For every $a \in \Gamma$, set $\delta(t_i, a) = \{(t_{i+1}, a, +1)\}$ for $0 \le i < D$ and $\delta(t_D, a) = \{(q_{\mathrm{acc}}, a, +1)\}$.
3. Set $q_0 := \mathrm{root}(s)$. (Add halting states $q_{\mathrm{acc}}, q_{\mathrm{rej}}$.)

Clearly $M_G$ is deterministic, uses strictly $\mu = +1$ transitions, has $|Q| = 2 + (D + 1) + \sum_{u \ne t} \max(1, 2^{\lceil \log_2 \max(2, k_u)\rceil} - 1) \le D + 3 + 2|V_G| + 2|E_G| = O(|V_G| + |E_G|)$ states, and can be emitted by a deterministic logspace transducer (iterating over $u \in V_G$ and $p \in \{0, 1\}^{< r_u}$, indexing $v_{u, \mathrm{val}(pa)}$ directly from the input).

**Correctness of the reduction.**
- *($G$ has a directed path $s \to t$ $\implies$ $M_G \notin \mathrm{DHALT}(1, D)$):* Take a simple path $s = u_0 \to u_1 \to \dots \to u_\ell = t$ ($\ell \ge 0$), where $u_{i+1} = v_{u_i, j_i}$ for each $0 \le i < \ell$. Let $w_i \in \{0, 1\}^{r_{u_i}}$ be the $r_{u_i}$-bit binary encoding of $j_i$ (or $w_i := 0$ when $k_{u_i} = 1$), and set $w := w_0 w_1 \cdots w_{\ell-1} \in \{0, 1\}^n$ (with $w = \varepsilon, n = 0$ if $\ell = 0$, i.e., $s = t$). On input $w$, $M_G$ starts in $\mathrm{root}(u_0)$ at cell $0$, traverses the tree gadgets for $u_0, \dots, u_{\ell-1}$ making exactly $n$ right-moving steps, and arrives at cell $n$ in state $\mathrm{root}(t) = t_0$. It then executes $t_0 \to t_1 \to \dots \to t_D \to q_{\mathrm{acc}}$, taking $D + 1$ additional steps and halting at step $n + D + 1 > n + D$. Hence $M_G \notin \mathrm{DHALT}(1, D)$ (and $M_G \notin \mathrm{HALT}(1, D)$).
- *($G$ has no directed path $s \to t$ $\implies$ $M_G \in \mathrm{DHALT}(1, D) \cap \mathrm{HALT}(1, D)$):* Every vertex reachable from $\mathrm{root}(s)$ lies in the gadget of some $u \in V_G \setminus \{t\}$ (plus $q_{\mathrm{rej}}$). Therefore, on every input $w \in \Sigma^n$ ($n \ge 0$), $M_G$ never enters $t_0$. In each step $1, \dots, n$, it either halts in $q_{\mathrm{rej}}$ or moves right by $+1$ into the next cell. If it has not halted after $n$ steps, it stands at cell $n$, which contains blank $L \in \Gamma \setminus \{0, 1\}$, so on step $n + 1$ it transitions to $q_{\mathrm{rej}}$ and halts. Hence every computation on every $w \in \Sigma^n$ takes at most $n + 1 \le n + D$ steps (since $D \ge 1$). $\blacksquare$

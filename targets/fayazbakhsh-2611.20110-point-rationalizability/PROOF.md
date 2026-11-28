# Proof: Two-Player Point-Rationalizability Membership on the Empty Network Is $\mathsf{PSPACE}$-Complete

We resolve the open problem in Section 8 (`network_rationalizability_v8.tex`, line 461) of Fayaz-Bakhsh and Fazli (`arXiv:2611.20110v1`):

> **Theorem (Main Result).** *Let $\Gamma = (\{1,2\}, (A_1, A_2), (u_1, u_2))$ be a two-player normal-form game with rational payoffs, and let $\sigma = (\sigma_1, \sigma_2) \in \Delta(A_1) \times \Delta(A_2)$ be a rational strategy profile. Deciding whether $\sigma \in \mathcal{R}(\Gamma, \emptyset)$ (equivalently, whether a given pure strategy profile $(\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset)$, or whether $\exists \sigma \in \mathcal{R}(\Gamma, \emptyset)$ with $a^* \in \mathrm{supp}(\sigma_1)$) is $\mathsf{PSPACE}$-complete. In particular, membership is not in $\mathsf{P}$ unless $\mathsf{P} = \mathsf{PSPACE}$.*

---

## 1. Preliminaries and Membership in $\mathsf{PSPACE}$

By Theorem 3.2 (`thm:empty`, Section 3 `network_rationalizability_v8.tex` lines 226–234), for a finite two-player game $\Gamma$ on the empty network $G = \emptyset$, the point-rationalizable set factors as $\mathcal{R}(\Gamma, \emptyset) = P_1 \times P_2$, where
$$P_i = \bigcup_{B_i \in \mathcal{B}_i^{(\infty)}} \Delta(B_i) \qquad (i \in \{1, 2\}),$$
for downward-closed families $\mathcal{B}_i^{(\infty)} \subseteq 2^{A_i} \setminus \{\emptyset\}$ of non-empty supports defined as the largest pair $(\mathcal{B}_1, \mathcal{B}_2)$ satisfying: for every $i \in \{1, 2\}$ and every $B_i \in \mathcal{B}_i$, there exist $B_{3-i} \in \mathcal{B}_{3-i}$ and $\tau \in \Delta(B_{3-i})$ such that $B_i \subseteq \mathrm{BR}_i^{\mathrm{pure}}(\tau)$.

**Lemma 1 ($\mathsf{PSPACE}$ upper bound).** *Given a two-player rational-payoff game $\Gamma$ and $\sigma = (\sigma_1, \sigma_2)$ with rational probabilities, deciding $\sigma \in \mathcal{R}(\Gamma, \emptyset)$ lies in $\mathsf{PSPACE}$.*

*Proof.* First verify in polynomial time that $\sigma_i(a) \ge 0$ and $\sum_{a \in A_i} \sigma_i(a) = 1$, and extract the non-empty supports $B_1 = \mathrm{supp}(\sigma_1)$ and $B_2 = \mathrm{supp}(\sigma_2)$. By Theorem 3.2(ii), $\sigma \in \mathcal{R}(\Gamma, \emptyset)$ iff $B_1 \in \mathcal{B}_1^{(\infty)}$ and $B_2 \in \mathcal{B}_2^{(\infty)}$.

Define a directed bipartite graph $H_\Gamma$ on vertex set $\mathcal{V} = (2^{A_1} \setminus \{\emptyset\}) \sqcup (2^{A_2} \setminus \{\emptyset\})$ by placing a directed edge $S \to S'$ (for $S \subseteq A_i$ and $S' \subseteq A_{3-i}$) iff there exists $\tau \in \Delta(S')$ such that $S \subseteq \mathrm{BR}_i^{\mathrm{pure}}(\tau)$, i.e., iff the linear program in variables $(\tau_b)_{b \in S'}$ and $v \in \mathbb{R}$:
$$\tau_b \ge 0,\quad \sum_{b \in S'} \tau_b = 1,\quad u_i(a, \tau) = v \;\;\forall a \in S,\quad u_i(a', \tau) \le v \;\;\forall a' \in A_i \setminus S$$
(where player $2$ evaluates $u_2(\tau, a)$) is feasible. Each edge test is a rational linear program of polynomial bit-size in $|\Gamma|$, hence decidable in deterministic polynomial time.

We claim that for any $S_0 \in \mathcal{V}$, $S_0 \in \mathcal{B}_1^{(\infty)} \cup \mathcal{B}_2^{(\infty)}$ if and only if $H_\Gamma$ contains a directed walk from $S_0$ to a directed cycle (a *lasso*) of total length at most $L = |\mathcal{V}| = 2^{|A_1|} + 2^{|A_2|} - 2$:
- ($\Rightarrow$) By Theorem 3.2(i), every vertex in $\mathcal{B}_1^{(\infty)} \cup \mathcal{B}_2^{(\infty)}$ has out-degree $\ge 1$ inside $\mathcal{B}_1^{(\infty)} \cup \mathcal{B}_2^{(\infty)}$ in $H_\Gamma$. Starting at $S_0$ and following outgoing edges for $L$ steps must repeat some vertex, forming a lasso $S_0 \to S_1 \to \dots \to S_r \to \dots \to S_t = S_r$ with $0 \le r < t \le L$.
- ($\Leftarrow$) Given any such lasso $S_0 \to \dots \to S_t = S_r$, let $\mathcal{F}_i$ be the downward closure of $\{S_k : 0 \le k < t,\, S_k \subseteq A_i\}$, and set $\mathcal{S} = \bigl(\bigcup_{S \in \mathcal{F}_1} \Delta(S)\bigr) \times \bigl(\bigcup_{S \in \mathcal{F}_2} \Delta(S)\bigr)$. For any $\omega = (\omega_1, \omega_2) \in \mathcal{S}$ and $i \in \{1, 2\}$, choose $k < t$ with $\mathrm{supp}(\omega_i) \subseteq S_k \subseteq A_i$. Since $S_k \to S_{k+1}$ is an edge of $H_\Gamma$ (with $S_t = S_r$), there exists $\tau \in \Delta(S_{k+1})$ with $\mathrm{supp}(\omega_i) \subseteq S_k \subseteq \mathrm{BR}_i^{\mathrm{pure}}(\tau)$. Replacing $\omega_{3-i}$ by $\tau$ yields a profile in $\mathcal{S}$ that justifies player $i$ at $\omega$. Hence $\mathcal{S}$ is self-sustaining under point conjectures, so $\mathcal{S} \subseteq \mathcal{R}(\Gamma, \emptyset)$ and $S_0 \in \mathcal{B}_i^{(\infty)}$.

An $\mathsf{NPSPACE}$ machine decides $B_1 \in \mathcal{B}_1^{(\infty)}$ (and independently $B_2 \in \mathcal{B}_2^{(\infty)}$) by guessing the lasso on the fly: it maintains only the current support $S_{\mathrm{cur}}$, a saved cycle-start support $S_{\mathrm{loop}}$ (nondeterministically latched at step $r$), and a binary step counter $\le L$ (using $O(|A_1| + |A_2|)$ bits of memory), verifying each transition edge in polynomial time and space. By Savitch's theorem ($\mathsf{NPSPACE} = \mathsf{PSPACE}$), membership is in $\mathsf{PSPACE}$. $\square$

---

## 2. Reduction from $\mathsf{PSPACE}$ via Clocked Circuit Iteration

Let $\mathcal{L} \in \mathsf{PSPACE}$ be decided by a deterministic Turing machine $T$ running in space $s(|w|) \ge |w|$ on input $w \in \{0, 1\}^*$, halting within $2^{c \cdot s(|w|)} - 1$ steps on every input. By standard encoding of a tape/head/state configuration together with a binary step clock into $n = \mathrm{poly}(|w|)$ bits and a polynomial-size $3$-CNF representation of the single-step transition relation (plus an accepting sink, padded with dummy `NAND` gates if necessary so $m \ge n$), we obtain in polynomial time an instance $(n, N, x_0, \mathcal{C})$ with $n \ge 1$, $M := N - n = m \ge n$, $N = M + n \ge 2$, initial state $x_0 \in \{0, 1\}^n$, and a $3$-CNF formula $\mathcal{C} = \{C_1, \dots, C_J\}$ over Boolean wires $z_1, \dots, z_N$ (where $z_1, \dots, z_n$ encode the current state $x \in \{0, 1\}^n$, $z_{n+1}, \dots, z_M$ encode internal `NAND` gate wires, and $z_{M+1}, \dots, z_N$ encode the next state $y \in \{0, 1\}^n$) satisfying:
1. *(Accepting sink)* For $x = 1^n$, there is a unique completion $z^* \in \{0, 1\}^N$ with $z^*_{1..n} = 1^n$ satisfying $\mathcal{C}$, and its output satisfies $z^*_{M+1..N} = 1^n$.
2. *(Deterministic clocked progression)* For every $x \in \{0, 1\}^n \setminus \{1^n\}$, either $\mathcal{C}$ has *no* satisfying assignment extending $x$ (rejecting / clock-overflow halt), or it has a unique satisfying assignment extending $x$ whose output $y = z_{M+1..N}$ satisfies $\Phi_{\mathrm{prog}}(y) > \Phi_{\mathrm{prog}}(x)$ for a strict integer potential $\Phi_{\mathrm{prog}} : \{0, 1\}^n \to \{0, \dots, 2^n - 1\}$ (specifically, the binary clock value, or $2^n - 1$ upon transitioning into the accepting state $1^n$).
3. *(Decision equivalence)* $w \in \mathcal{L}$ if and only if the unique deterministic trajectory starting from $x_0$ under $\mathcal{C}$ reaches $1^n$.

### Construction of the Two-Player Game $\Gamma = (\{1, 2\}, (A_1, A_2), (u_1, u_2))$

Set the exact rational parameters:
$$\varepsilon_m := \frac{1}{6N + 2}, \qquad \varepsilon_c := \frac{1}{3N + 1} = 2\varepsilon_m, \qquad K := 20 N^2.$$
Note that for all $N \ge 2$, we have $3 - K < 3 - 3N < 2 < 3 < 3 + \varepsilon_m < 3 + \varepsilon_c < 10$.

Define the action sets:
$$A_1 = P_1^{\mathrm{ch}} \sqcup A_1^{\mathrm{core}}, \qquad A_2 = P_2^{\mathrm{ch}} \sqcup A_2^{\mathrm{core}},$$
where:
- $P_1^{\mathrm{ch}} = \{a^*\} \cup \{d_r^{(1)} : r \in [N]\}$,
- $A_1^{\mathrm{core}} = \{t_r, f_r, m_r : r \in [N]\} \cup \{q_{r,0}, q_{r,1} : r \in [M]\}$,
- $P_2^{\mathrm{ch}} = \{b^*\} \cup \{d_r^{(2)} : r \in [N]\} \cup \{c_j^{(2)} : j \in [J]\}$,
- $A_2^{\mathrm{core}} = \{T_r, F_r, M_r : r \in [N]\} \cup \{Q_{r,0}, Q_{r,1}, Q_{r,M} : r \in [M]\}$.

**Payoffs $u_1(a, b)$ of Player 1** (default value $3$ unless overridden below):
1. For every $b \in P_2^{\mathrm{ch}}$: set $u_1(d_r^{(1)}, b) = 3 + \varepsilon_c$ for all $r \in [N]$, and $u_1(a, b) = 3 - K$ for all $a \in A_1 \setminus \{d_1^{(1)}, \dots, d_N^{(1)}\}$.
2. For $b \in A_2^{\mathrm{core}}$:
   - $u_1(a^*, b) = 3 - K$ if $b \in \{F_i : i \in [n],\, x_{0,i} = 1\} \cup \{T_i : i \in [n],\, x_{0,i} = 0\}$, and $3$ otherwise.
   - For each $r \in [N]$: $u_1(d_r^{(1)}, b) = 3 - 3N$ if $b \in \{T_r, F_r\}$, and $3 + \varepsilon_c$ otherwise.
   - For each output wire $r \in \{M+1, \dots, N\}$, let $i = r - M \in [n]$:
     $$u_1(t_r, F_i) = 3 - K, \qquad u_1(f_r, T_i) = 3 - K, \qquad u_1(m_r, b) = \begin{cases} 2 & \text{if } b \in \{T_i, F_i\}, \\ 3 + \varepsilon_m & \text{if } b \in A_2^{\mathrm{core}} \setminus \{T_i, F_i\}. \end{cases}$$
   - For each non-output wire $r \in \{1, \dots, M\}$:
     $$u_1(t_r, Q_{r,0}) = 3 - K, \qquad u_1(f_r, Q_{r,1}) = 3 - K, \qquad u_1(m_r, b) = \begin{cases} 2 & \text{if } b \in \{Q_{r,0}, Q_{r,1}\}, \\ 3 + \varepsilon_m & \text{if } b \in A_2^{\mathrm{core}} \setminus \{Q_{r,0}, Q_{r,1}\}. \end{cases}$$
   - For each $r \in [M]$ and $s \in \{0, 1\}$: $u_1(q_{r,s}, b) = 3$ for all $b \in A_2^{\mathrm{core}}$.

**Payoffs $u_2(a, b)$ of Player 2** (default value $3$ unless overridden below):
1. For $a = a^*$: $u_2(a^*, b^*) = 10$; $u_2(a^*, b) = 3$ for $b \in P_2^{\mathrm{ch}} \setminus \{b^*\}$; $u_2(a^*, b) = 3 - K$ for $b \in A_2^{\mathrm{core}}$.
2. For $a = d_r^{(1)}$ ($r \in [N]$): $u_2(a, b^*) = 0$; $u_2(a, b) = 3 + \varepsilon_c$ for $b \in P_2^{\mathrm{ch}} \setminus \{b^*\}$; $u_2(a, b) = 3 - K$ for $b \in A_2^{\mathrm{core}}$.
3. For $a \in A_1^{\mathrm{core}}$:
   - $u_2(a, b^*) = 0$.
   - For each $r \in [N]$:
     $$u_2(f_r, T_r) = 3 - K, \qquad u_2(t_r, F_r) = 3 - K, \qquad u_2(a, M_r) = \begin{cases} 2 & \text{if } a \in \{t_r, f_r\}, \\ 3 + \varepsilon_m & \text{if } a \in A_1^{\mathrm{core}} \setminus \{t_r, f_r\}. \end{cases}$$
   - For each $r \in [M]$:
     $$u_2(q_{r,0}, Q_{r,1}) = 3 - K, \qquad u_2(q_{r,1}, Q_{r,0}) = 3 - K, \qquad u_2(a, Q_{r,M}) = \begin{cases} 2 & \text{if } a \in \{q_{r,0}, q_{r,1}\}, \\ 3 + \varepsilon_m & \text{if } a \in A_1^{\mathrm{core}} \setminus \{q_{r,0}, q_{r,1}\}. \end{cases}$$
   - For each $r \in [N]$: $u_2(a, d_r^{(2)}) = 3 - 3N$ if $a \in \{t_r, f_r\}$, and $3 + \varepsilon_c$ otherwise.
   - For each clause $C_j \in \mathcal{C}$ ($j \in [J]$), let $L_j = \{t_r : z_r \in C_j\} \cup \{f_r : \overline{z}_r \in C_j\} \subseteq A_1^{\mathrm{core}}$. Set $u_2(a, c_j^{(2)}) = 3 - K$ if $a \in L_j$, and $3 + \varepsilon_c$ otherwise.

All payoffs have rational bit-length $O(\log N)$ and $|A_1| + |A_2| = O(N + J)$, so $\Gamma$ is constructed in polynomial time. We ask whether $(\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset)$ (equivalently whether $\{a^*\} \in \mathcal{B}_1^{(\infty)}$).

---

## 3. Correctness Proof

**Lemma 2 (Round-1 mutual exclusion).** *In the first elimination round:*
1. *For every $r \in [N]$, $\{t_r, f_r\} \notin \mathcal{B}_1^{(1)}$ and $\{T_r, F_r\} \notin \mathcal{B}_2^{(1)}$.*
2. *For every $r \in [M]$, $\{Q_{r,0}, Q_{r,1}\} \notin \mathcal{B}_2^{(1)}$.*

*Proof.* We prove $\{T_r, F_r\} \notin \mathcal{B}_2^{(1)}$; all three families have the identical payoff structure. Fix $r \in [N]$ and any $\sigma_1 \in \Delta(A_1)$. Let $\alpha = \sigma_1(t_r) \ge 0$, $\beta = \sigma_1(f_r) \ge 0$, $\gamma = \sum_{a \in P_1^{\mathrm{ch}}} \sigma_1(a) \ge 0$, and $\eta = 1 - \alpha - \beta - \gamma \ge 0$ (mass on $A_1^{\mathrm{core}} \setminus \{t_r, f_r\}$). Then:
$$\begin{aligned}
u_2(\sigma_1, T_r) &= 3 - K(\beta + \gamma), \\
u_2(\sigma_1, F_r) &= 3 - K(\alpha + \gamma), \\
u_2(\sigma_1, M_r) &= 2(\alpha + \beta) + (3 - K)\gamma + (3 + \varepsilon_m)\eta = 3 - (\alpha + \beta) - K\gamma + \varepsilon_m \eta.
\end{aligned}$$
If $T_r, F_r \in \mathrm{BR}_2^{\mathrm{pure}}(\sigma_1)$, then $u_2(\sigma_1, T_r) \ge u_2(\sigma_1, M_r)$ and $u_2(\sigma_1, F_r) \ge u_2(\sigma_1, M_r)$ yield
$$\alpha + \beta - K\beta \ge \varepsilon_m \eta, \qquad \alpha + \beta - K\alpha \ge \varepsilon_m \eta.$$
Summing these two inequalities gives $(2 - K)(\alpha + \beta) \ge 2\varepsilon_m \eta$. Since $K = 20N^2 \ge 80 > 2$ and $\alpha, \beta, \eta \ge 0$, this forces $\alpha = \beta = \eta = 0$, hence $\gamma = 1$. But when $\gamma = 1$, $u_2(\sigma_1, T_r) = 3 - K$ whereas $u_2(\sigma_1, b^*) \ge 0$ and $u_2(\sigma_1, d_1^{(2)}) \ge 3 > 3 - K$, contradicting $T_r \in \mathrm{BR}_2^{\mathrm{pure}}(\sigma_1)$.

For $\{Q_{r,0}, Q_{r,1}\}$, replace $(t_r, f_r, T_r, F_r, M_r)$ by $(q_{r,1}, q_{r,0}, Q_{r,1}, Q_{r,0}, Q_{r,M})$ identically. For $\{t_r, f_r\}$ ($r \in [N]$), replace $(t_r, f_r, T_r, F_r, M_r, P_1^{\mathrm{ch}})$ by $(T_i, F_i, t_r, f_r, m_r, P_2^{\mathrm{ch}})$ when $r = M + i > M$, and by $(Q_{r,1}, Q_{r,0}, t_r, f_r, m_r, P_2^{\mathrm{ch}})$ when $r \le M$; on $\gamma = 1$, $u_1(t_r, \sigma_2) = 3 - K < 3 + \varepsilon_c = u_1(d_1^{(1)}, \sigma_2)$, again a contradiction. $\square$

---

**Lemma 3 (Completeness: $w \in \mathcal{L} \implies (\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset)$).**

*Proof.* Suppose $w \in \mathcal{L}$, so the deterministic trajectory $x^{(0)} = x_0, x^{(1)}, \dots, x^{(L)} = 1^n$ under $\mathcal{C}$ reaches the accepting sink $1^n$, with corresponding unique satisfying wire assignments $z^{(0)}, \dots, z^{(L)} \in \{0, 1\}^N$ ($z^{(s)}_{1..n} = x^{(s)}$ and $z^{(s)}_{M+1..N} = x^{(s+1)}$ for $s < L$, and $z^{(L)}_{M+1..N} = 1^n$). Define $z^{(L+1)} := z^{(L)}$.

For each $s \in \{0, \dots, L + 1\}$, let $q^{(s)} := z^{(s-1)}_{1..M}$ for $s \ge 1$ and $q^{(0)} := (0, \dots, 0) \in \{0, 1\}^M$, and define the supports:
$$\begin{aligned}
B_2^{(s)} &= \{T_r : z^{(s)}_r = 1\} \cup \{F_r : z^{(s)}_r = 0\} \cup \{Q_{r, q^{(s)}_r} : r \in [M]\}, \\
B_1^{(s)} &= \{t_r : z^{(s)}_r = 1\} \cup \{f_r : z^{(s)}_r = 0\} \cup \{q_{r, q^{(s)}_r} : r \in [M]\}.
\end{aligned}$$
Observe that $|B_1^{(s)}| = |B_2^{(s)}| = N + M \le 2N$. For any support $S$ of size $N + M$, let $\mu_S \in \Delta(S)$ be the uniform distribution assigning probability $\frac{1}{N + M} \ge \frac{1}{2N}$ to each element of $S$.

We verify the lasso $S_{\mathrm{start}} := \{a^*\} \to B_2^{(0)} \to B_1^{(0)} \to B_2^{(1)} \to \dots \to B_1^{(L)} \to B_2^{(L+1)} \to B_1^{(L+1)} \to B_2^{(L+1)}$ (plus $\{b^*\} \to \{a^*\}$) in $H_\Gamma$:
1. **$\{b^*\} \to \{a^*\}$:** Against $\delta_{a^*}$, $u_2(a^*, b^*) = 10 > 3 \ge u_2(a^*, b)$ for all $b \ne b^*$, so $\mathrm{BR}_2^{\mathrm{pure}}(\delta_{a^*}) = \{b^*\}$.
2. **$\{a^*\} \to B_2^{(0)}$:** Against $\tau = \mu_{B_2^{(0)}}$, since $z^{(0)}_{1..n} = x_0$, every action in $B_2^{(0)}$ gives $a^*$ payoff $3$, so $u_1(a^*, \tau) = 3$. For $a \in A_1^{\mathrm{core}}$: if $a \ne m_r$ ($r \in [N]$) then $u_1(a, b) \le 3$ for all $b \in B_2^{(0)}$; for each $r \in [N]$, $B_2^{(0)}$ contains either $T_i/F_i$ ($i = r - M$ if $r > M$) or $Q_{r,0}$ ($r \le M$), on which $m_r$ gets $2$ and elsewhere $3 + \varepsilon_m$, so
   $$u_1(m_r, \tau) \le \frac{2}{N+M} + \left(1 - \frac{1}{N+M}\right)(3 + \varepsilon_m) \le 3 - \frac{1}{2N} + \varepsilon_m < 3,$$
   since $\varepsilon_m = \frac{1}{6N+2} < \frac{1}{2N}$. For $d_r^{(1)}$ ($r \in [N]$), $B_2^{(0)}$ contains $T_r$ or $F_r$, so
   $$u_1(d_r^{(1)}, \tau) = \frac{3 - 3N}{N+M} + \left(1 - \frac{1}{N+M}\right)(3 + \varepsilon_c) \le 3 - \frac{3N + \varepsilon_c}{2N} + \varepsilon_c = 3 - \frac{3}{2} + \left(1 - \frac{1}{2N}\right)\frac{1}{3N+1} < 3.$$
   Thus $a^* \in \mathrm{BR}_1^{\mathrm{pure}}(\tau)$.
3. **$B_2^{(s)} \to B_1^{(s)}$ ($0 \le s \le L + 1$):** Against $\tau = \mu_{B_1^{(s)}}$, every $b \in B_2^{(s)}$ matches $B_1^{(s)}$ on its own wire ($T_r/F_r$ matches $t_r/f_r$, and $Q_{r,q^{(s)}_r}$ matches $q_{r,q^{(s)}_r}$), so $u_2(\tau, b) = 3$ for all $b \in B_2^{(s)}$. Every opposite core action ($F_r$ when $T_r \in B_2^{(s)}$, etc.) gets $\le 3$. Every $M_r$ and $Q_{r,M}$ gets at most $\frac{2}{N+M} + (1 - \frac{1}{N+M})(3 + \varepsilon_m) < 3$. Every $d_r^{(2)}$ gets $\frac{3 - 3N}{N+M} + (1 - \frac{1}{N+M})(3 + \varepsilon_c) < 3$. Every $c_j^{(2)}$ matches at least one satisfied literal of $C_j$ in $B_1^{(s)}$ (since $z^{(s)}$ satisfies $\mathcal{C}$), so
   $$u_2(\tau, c_j^{(2)}) \le \frac{3 - K}{N+M} + \left(1 - \frac{1}{N+M}\right)(3 + \varepsilon_c) \le 3 - \frac{20N^2}{2N} + \varepsilon_c = 3 - 10N + \frac{1}{3N+1} < 3.$$
   And $u_2(\tau, b^*) = 0 < 3$. Thus $B_2^{(s)} \subseteq \mathrm{BR}_2^{\mathrm{pure}}(\tau)$.
4. **$B_1^{(s)} \to B_2^{(s+1)}$ ($0 \le s \le L$) and $B_1^{(L+1)} \to B_2^{(L+1)}$:** For $0 \le s < L$, we have $z^{(s+1)}_{1..n} = x^{(s+1)} = z^{(s)}_{M+1..N}$ and $q^{(s+1)} = z^{(s)}_{1..M}$; for $s \in \{L, L+1\}$, since $z^{(L+1)} = z^{(L)}$ has $z^{(L)}_{1..n} = 1^n = z^{(L)}_{M+1..N}$ and $q^{(L+1)} = z^{(L)}_{1..M}$, we similarly have $z^{(L+1)}_{1..n} = z^{(s)}_{M+1..N}$ and $q^{(L+1)} = z^{(s)}_{1..M}$. Against $\tau = \mu_{B_2^{(s+1)}}$ (or $\mu_{B_2^{(L+1)}}$ when $s = L + 1$), every $t_r/f_r$ ($r > M$) matches $z^{(s+1)}_{r-M} = z^{(s)}_r$, every $t_r/f_r$ ($r \le M$) matches $Q_{r, q^{(s+1)}_r} = Q_{r, z^{(s)}_r}$, and every $q_{r, q^{(s)}_r}$ has payoff $3$ on all of $A_2^{\mathrm{core}}$. Hence $u_1(a, \tau) = 3$ for all $a \in B_1^{(s)}$. All other actions in $A_1^{\mathrm{core}} \setminus B_1^{(s)}$ get $\le 3$ (with $m_r < 3$ by the same calculation as Step 2), $a^*$ gets $\le 3$, and every $d_r^{(1)}$ gets $< 3$. Thus $B_1^{(s)} \subseteq \mathrm{BR}_1^{\mathrm{pure}}(\tau)$.

By Lemma 1's lasso characterization, $\{a^*\} \in \mathcal{B}_1^{(\infty)}$ and $\{b^*\} \in \mathcal{B}_2^{(\infty)}$, so $(\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset)$. $\square$

---

**Lemma 4 (Transition soundness).** *Let $B_2 \in \mathcal{B}_2^{(\infty)}$ contain, for every $r \in [N]$, a unique literal $b_r \in \{T_r, F_r\}$ encoding $z \in \{0, 1\}^N$ (with $x = z_{1..n}$). Suppose $B_2 \to B_1$ in $H_\Gamma$ with $B_1 \in \mathcal{B}_1^{(\infty)}$. Then:*
1. *For every $r \in [N]$, $B_1$ contains the matching literal $a_r \in \{t_r, f_r\}$ corresponding to $z_r$ (and not its opposite);*
2. *$z$ satisfies every clause $C_j \in \mathcal{C}$ ($j \in [J]$);*
3. *In particular, $x$ cannot be rejecting (no halting state without a satisfying completion $z$), and if $B_1 \to B'_2$ in $H_\Gamma$ with $B'_2 \in \mathcal{B}_2^{(\infty)}$, then $B'_2$ contains, for every $r \in [N]$, a unique literal $b'_r \in \{T_r, F_r\}$ encoding $z' \in \{0, 1\}^N$ with $z'_{1..n} = z_{M+1..N}$.*

*Proof.* Let $\tau \in \Delta(B_1)$ witness $B_2 \subseteq \mathrm{BR}_2^{\mathrm{pure}}(\tau)$. Fix any $r \in [N]$ and let $b_r \in B_2 \cap \{T_r, F_r\}$ (`a_r` its matching literal in $\{t_r, f_r\}$, $\overline{a}_r$ its opposite). By Lemma 2, $b_r \in \mathcal{B}_2^{(1)}$ excludes $\overline{b}_r$ from $B_2$, and $\overline{a}_r$ and $a_r$ cannot both lie in $B_1 \in \mathcal{B}_1^{(\infty)} \subseteq \mathcal{B}_1^{(1)}$.

Compare $b_r$ against $d_r^{(2)}$:
- On $a_r$: $u_2(a_r, b_r) - u_2(a_r, d_r^{(2)}) = 3 - (3 - 3N) = 3N > 0$.
- On $\overline{a}_r$: $u_2(\overline{a}_r, b_r) - u_2(\overline{a}_r, d_r^{(2)}) = (3 - K) - (3 - 3N) = -(K - 3N) < 0$ (since $K = 20N^2 > 3N$).
- On $a^*$: $u_2(a^*, b_r) - u_2(a^*, d_r^{(2)}) = (3 - K) - 3 = -K < 0$.
- On any $d_s^{(1)}$: $u_2(d_s^{(1)}, b_r) - u_2(d_s^{(1)}, d_r^{(2)}) = (3 - K) - (3 + \varepsilon_c) < 0$.
- On any other $a \in A_1^{\mathrm{core}} \setminus \{a_r, \overline{a}_r\}$: $u_2(a, b_r) - u_2(a, d_r^{(2)}) = 3 - (3 + \varepsilon_c) = -\varepsilon_c < 0$.

Since $u_2(\tau, b_r) \ge u_2(\tau, d_r^{(2)})$, we must have $\tau(a_r) > 0$, so $a_r \in B_1$ and $\overline{a}_r \notin B_1$. This proves (1).

Next, for any clause $C_j \in \mathcal{C}$, compare $b_1 \in B_2$ against $c_j^{(2)}$:
- On every $a \in L_j$: $u_2(a, b_1) - u_2(a, c_j^{(2)}) \le 3 - (3 - K) = K$.
- On every $a \in A_1^{\mathrm{core}} \setminus L_j$ and every $a \in P_1^{\mathrm{ch}}$: $u_2(a, b_1) - u_2(a, c_j^{(2)}) \le \max(3 - (3 + \varepsilon_c), (3 - K) - 3) = -\varepsilon_c < 0$.

Since $u_2(\tau, b_1) \ge u_2(\tau, c_j^{(2)})$, $\tau$ must place positive probability on at least one $a \in L_j$. By (1), the only $t_r/f_r$ literals in $B_1$ are $\{a_1, \dots, a_N\}$ encoding $z$, so $z$ satisfies $C_j$. This proves (2).

For (3), let $\tau' \in \Delta(B'_2)$ witness $B_1 \subseteq \mathrm{BR}_1^{\mathrm{pure}}(\tau')$, and fix any $r \in [N]$. Take $a_r \in B_1$ from (1). Comparing $a_r$ against $d_s^{(1)}$ for every $s \in [N]$:
- On any $b \in P_2^{\mathrm{ch}}$: $u_1(a_r, b) - u_1(d_s^{(1)}, b) = (3 - K) - (3 + \varepsilon_c) < 0$.
- On any $b \in A_2^{\mathrm{core}} \setminus \{T_s, F_s\}$: $u_1(a_r, b) - u_1(d_s^{(1)}, b) \le 3 - (3 + \varepsilon_c) = -\varepsilon_c < 0$.

Since $u_1(a_r, \tau') \ge u_1(d_s^{(1)}, \tau')$, $\tau'$ must place positive probability on $\{T_s, F_s\}$ for every $s \in [N]$. By Lemma 2, $|B'_2 \cap \{T_s, F_s\}| = 1$, encoding a unique $z' \in \{0, 1\}^N$. Finally, for each output wire $r = M + i$ ($i \in [n]$), comparing $a_r \in \{t_r, f_r\}$ against $d_i^{(1)}$: on the opposite literal ($F_i$ if $a_r = t_r$, $T_i$ if $a_r = f_r$), $a_r$ gets $3 - K < 3 - 3N = u_1(d_i^{(1)}, \cdot)$, and on every $b \in B'_2 \setminus \{T_i, F_i\}$ (since the matching literal of $T_i/F_i$ is absent), $a_r - d_i^{(1)} \le -\varepsilon_c < 0$. Thus $u_1(a_r, \tau') \ge u_1(d_i^{(1)}, \tau')$ forces $B'_2 \cap \{T_i, F_i\}$ to match $a_r$, i.e., $z'_i = z_{M+i}$. $\square$

---

**Lemma 5 (Soundness: $(\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset) \implies w \in \mathcal{L}$).**

*Proof.* Suppose $(\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset)$, so $\{a^*\} \in \mathcal{B}_1^{(\infty)}$. Then there exist $B_2^{(0)} \in \mathcal{B}_2^{(\infty)}$ and $\tau_0 \in \Delta(B_2^{(0)})$ witnessing $\{a^*\} \to B_2^{(0)}$ in $H_\Gamma$. Comparing $a^*$ against each $d_r^{(1)}$ ($r \in [N]$) exactly as in Lemma 4(3):
- On $P_2^{\mathrm{ch}}$: $u_1(a^*, b) - u_1(d_r^{(1)}, b) = (3 - K) - (3 + \varepsilon_c) < 0$.
- On $A_2^{\mathrm{core}} \setminus \{T_r, F_r\}$: $u_1(a^*, b) - u_1(d_r^{(1)}, b) \le 3 - (3 + \varepsilon_c) = -\varepsilon_c < 0$.
- For $i \in [n]$, on the literal in $\{T_i, F_i\}$ opposite to $x_{0,i}$: $u_1(a^*, b) - u_1(d_i^{(1)}, b) = (3 - K) - (3 - 3N) < 0$.

Hence $u_1(a^*, \tau_0) \ge u_1(d_r^{(1)}, \tau_0)$ forces $|B_2^{(0)} \cap \{T_r, F_r\}| = 1$ for every $r \in [N]$, encoding $z^{(0)} \in \{0, 1\}^N$ with $z^{(0)}_{1..n} = x_0$.

By repeated application of Lemma 4 along an infinite walk $B_2^{(0)} \to B_1^{(0)} \to B_2^{(1)} \to B_1^{(1)} \to \dots$ inside $\mathcal{B}_1^{(\infty)} \sqcup \mathcal{B}_2^{(\infty)}$, we obtain an infinite sequence of state vectors $x^{(0)}, x^{(1)}, x^{(2)}, \dots \in \{0, 1\}^n$ with $x^{(0)} = x_0$ such that at every step $s \ge 0$, $x^{(s)}$ has a satisfying completion in $\mathcal{C}$ whose output is $x^{(s+1)}$. By the clocked progression property (2), if the trajectory never reached $1^n$, then $\Phi_{\mathrm{prog}}(x^{(s+1)}) > \Phi_{\mathrm{prog}}(x^{(s)})$ for all $s \ge 0$, contradicting $\Phi_{\mathrm{prog}}(x) \le 2^n - 1$. Therefore $x^{(s)} = 1^n$ for some $s$, which means $w \in \mathcal{L}$. $\square$

---

Combining Lemmas 1, 3, and 5 yields $\mathsf{PSPACE}$-completeness of membership in $\mathcal{R}(\Gamma, \emptyset)$ for two players on the empty network (both for given profiles $\sigma \in \mathcal{R}(\Gamma, \emptyset)$ and for single-action membership $a^* \in \pi_1(\mathcal{R}(\Gamma, \emptyset))$).

# Resolution of Glaßer–Schmitz–Selivanov (`ECCC TR07-094` Remark 5.6 / `arXiv:0802.2868v1` Remark 4.3)

We resolve both aspects of the open modulus-bound problem for $\Sigma_1^\tau(n)$ (`TR07-094` Theorem 4.6 & Remark 5.6; `arXiv:0802.2868v1` Theorem 3.4 & Remark 4.3):

1. **Theorem 1 (Superpolynomial Lower Bound — Refutation of Polynomial $d(m)$):** For every Boolean-hierarchy level $n \ge 1$ and every $r \ge 1$, there exists a binary-alphabet DFA $M_r$ with $m_r = r + 2 + \sum_{i=1}^r p_i = \Theta(r^2 \ln r)$ states (where $p_i$ is the $i$-th prime) such that $L(M_r) \in \Sigma_1^{\tau_{D_r}}(1) \subseteq \Sigma_1^\tau(n)$, while for every $d \ge 1$,
   $$L(M_r) \in \Sigma_1^{\tau_d}(n) \iff D_r \mid d, \qquad D_r = \prod_{i=1}^r p_i = \exp\big((1+o(1))\sqrt{m_r \ln m_r}\big).$$
   Consequently, any modulus function $d(m, n)$ satisfying Theorem 4.6 for all $m$-state DFAs must grow at least as $\exp\big((1-o(1))\sqrt{m \ln m}\big) = \omega(m^c)$ for every constant $c > 0$, unconditionally ruling out the polynomial-bound hypothesis in Remark 5.6 for every $n \ge 1$.

2. **Theorem 2 (Doubly-Exponentially Improved Upper Bound):** Fix $n \ge 1$ and a DFA $M = (A, Z, \delta, s_0, F)$ with $m = |Z|$ states and $L(M) \subseteq A^+$. Set $K = \min(2^{n+1}-1, m)$, and let
   $$d(M, n) := \operatorname{lcm}\big\{ P(C) : C \text{ is a nontrivial SCC of the } K\text{-fold product DFA } M^K \big\}$$
   (with $\operatorname{lcm}(\emptyset) := 1$), where $P(C) = \gcd\{|v| : v \in A^+,\; \vec{s} \xrightarrow{v} \vec{s}\}$ is the period of $C$. Then:
   $$L(M) \in \Sigma_1^\tau(n) \implies L(M) \in \Sigma_1^{\tau_{d(M,n)}}(n),$$
   and
   $$d(M, n) \le g(m^K) = \exp\big((1+o(1))\sqrt{m^K \ln(m^K)}\big),$$
   where $g$ is Landau's function. In particular, for $n = 1$ ($K \le 3$), this reduces the upper bound from $(m^m)! \approx 2^{m^m \log m}$ down to $\exp\big((1+o(1))\sqrt{3 m^3 \ln m}\big)$.

---

## Proof of Theorem 1 (Superpolynomial Lower Bound)

Fix $r \ge 1$ and let $p_1 < p_2 < \cdots < p_r$ be the first $r$ primes, $D_r = \prod_{i=1}^r p_i$. Over alphabet $A = \{a, b\}$, define
$$L_r := \bigcup_{i=1}^r \big\{ b^i a w \in A^+ : w \in A^*,\; |b^i a w| \not\equiv 0 \pmod{p_i} \big\}.$$

### 1. Construction of $M_r$ and State Count
Define DFA $M_r = (A, Z_r, \delta, b_0, F_r)$ with:
- Prefix states $b_0, b_1, \dots, b_r$ ($r+1$ states) and a sink state $\mathrm{dead}$ ($1$ state);
- For each $i \in \{1, \dots, r\}$, a $p_i$-cycle $C_i = \{(i, 0), (i, 1), \dots, (i, p_i - 1)\}$ ($p_i$ states);
- Transitions:
  - $\delta(b_0, a) = \mathrm{dead}$, $\delta(b_i, b) = b_{i+1}$ for $0 \le i < r$, $\delta(b_r, b) = \mathrm{dead}$;
  - $\delta(b_i, a) = (i, (i+1) \bmod p_i)$ for $1 \le i \le r$;
  - $\delta((i, c), x) = (i, (c+1) \bmod p_i)$ for all $x \in \{a, b\}$, $1 \le i \le r$, $0 \le c < p_i$;
  - $\delta(\mathrm{dead}, x) = \mathrm{dead}$ for $x \in \{a, b\}$;
- Accepting states $F_r = \{(i, c) : 1 \le i \le r,\; 1 \le c < p_i\}$.

By construction, $|Z_r| = r + 2 + \sum_{i=1}^r p_i =: m_r$ and $L(M_r) = L_r \subseteq A^+$.

### 2. Membership in $\Sigma_1^{\tau_d}(n)$ when $D_r \mid d$
First observe that $L_r \in \Sigma_1^{\tau_{D_r}}(1)$ (and hence $L_r \in \Sigma_1^{\tau_d}(1) \subseteq \Sigma_1^{\tau_d}(n)$ for all $n \ge 1$ and all $d$ with $D_r \mid d$). Indeed, in signature $\tau_{D_r} = \{\le, Q_a, Q_b, \bot, \top, p, s, P_{D_r}^0, \dots, P_{D_r}^{D_r - 1}\}$ on $A^+$, a word $u = u_0 \dots u_{\ell-1}$ ($\ell \ge 1$) has $s^t(\bot) = \min(t, \ell-1)$ and $\top = \ell-1$, so $\ell \ge i+1 \iff s^{i-1}(\bot) \neq s^i(\bot)$ ($i \ge 1$) and $P_{D_r}^c(\top) \iff \ell - 1 \equiv c \pmod{D_r}$. Therefore the quantifier-free (hence $\Sigma_1^{\tau_{D_r}}$) sentence
$$\Phi_r \equiv \bigvee_{i=1}^r \left( s^{i-1}(\bot) \neq s^i(\bot) \;\land\; \bigwedge_{t=0}^{i-1} Q_b(s^t(\bot)) \;\land\; Q_a(s^i(\bot)) \;\land\; \bigvee_{\substack{0 \le c < D_r \\ c+1 \not\equiv 0 \pmod{p_i}}} P_{D_r}^c(\top) \right)$$
defines $L_r$ exactly. Thus $L_r \in \Sigma_1^{\tau_{D_r}}(1) \subseteq \Sigma_1^\tau(n)$.

*(Equivalently via Theorem 4.2 of `TR07-094`: for any $w_0 \in B_{M_r}$ with $f_0(w_0) \in L_r$, $f_0(w_0)$ begins with $b^i a$, and the prefix states $b_1, \dots, b_i$ admit no nonempty loop in $M_r$, so all first $i$ letters of $w_0$ have label $\varepsilon$. Any $\preceq_{D_r}$-extension $w_1$ preserves the prefix $b^i a$ and shifts length by a multiple of $D_r \equiv 0 \pmod{p_i}$, so $f_0(w_1) \in L_r \iff f_0(w_0) \in L_r$.)*

### 3. Non-membership in $\Sigma_1^{\tau_d}(n)$ when $D_r \nmid d$
Suppose $D_r \nmid d$. Then $p_i \nmid d$ for some $i \in \{1, \dots, r\}$, so $\gcd(d, p_i) = 1$. Fix $t \in \{1, 2\}$ with $i + t \not\equiv 0 \pmod{p_i}$ (possible since $p_i \ge 2$). Define
$$w_0 := [b, \varepsilon]^i [a, \varepsilon]^{t-1} [a, a^{p_i}].$$
Clearly $w_0 \in B_{M_r}$: after reading $b^i a^t$, $M_r$ is in state $(i, (i+t) \bmod p_i) \in C_i$, on which $a^{p_i}$ is a loop, and $f_0(w_0) = b^i a^t \in L_r$.

Now construct $w_1, \dots, w_n \in B_{M_r}$ inductively so that $w_{s-1} \preceq_d w_s$ and $f_0(w_s) \in L_r \iff s \equiv 0 \pmod 2$:
- For $s = 1, \dots, n$, form $w_s$ by duplicating the final context letter $[a, a^{p_i}]$ of $w_{s-1}$ into $[a, a^{p_i}]\, [a, \varepsilon]^{k_s d - 1}\, [a, a^{p_i}]$, where:
  - if $s$ is odd, since $|f_0(w_{s-1})| \not\equiv 0 \pmod{p_i}$ and $\gcd(d, p_i) = 1$, choose $k_s \in \{1, \dots, p_i - 1\}$ with $|f_0(w_{s-1})| + k_s d \equiv 0 \pmod{p_i}$ (so $f_0(w_s) \notin L_r$);
  - if $s$ is even, set $k_s = 1$, so since $|f_0(w_{s-1})| \equiv 0 \pmod{p_i}$ and $p_i \nmid d$, $|f_0(w_s)| \equiv d \not\equiv 0 \pmod{p_i}$ (so $f_0(w_s) \in L_r$).

Each insertion has unmarked length $k_s d \equiv 0 \pmod d$, every $[a, a^{p_i}]$ lies in $C_i$ (so $w_s \in B_{M_r}$), and $w_{s-1} \preceq_d w_s$. Thus $(w_0, \dots, w_n)$ is a 1-alternating chain of length $n$ in $(B_{M_r}; \preceq_d)$. By Theorem 4.2 of `TR07-094` (`0802.2868` Theorem 3.2), $L_r \notin \Sigma_1^{\tau_d}(n)$.

### 4. Asymptotics
By the Prime Number Theorem, $\sum_{i=1}^r p_i = \frac{1}{2} r^2 \ln r (1 + o(1))$ and $\ln D_r = \sum_{i=1}^r \ln p_i = r \ln r (1 + o(1))$. From $m_r = \frac{1}{2} r^2 \ln r (1 + o(1))$, we have $\ln r = \frac{1}{2}(1+o(1))\ln m_r$ and $r = 2(1+o(1))\sqrt{m_r / \ln m_r}$, whence
$$\ln D_r = r \ln r (1 + o(1)) = (1+o(1))\sqrt{m_r \ln m_r}, \qquad D_r = \exp\big((1+o(1))\sqrt{m_r \ln m_r}\big).$$
Since $D_r \mid d$ is necessary for $L_r \in \Sigma_1^{\tau_d}(n)$, no polynomial bound $d(m) \le m^c$ exists for any $n \ge 1$. $\square$

---

## Proof of Theorem 2 (Improved Upper Bound $d(M, n) \le g(m^K)$)

Fix $n \ge 1$ and DFA $M = (A, Z, \delta, s_0, F)$ with $|Z| = m$ and $L(M) \subseteq A^+$. Set $K := \min(2^{n+1}-1, m)$ and $d := d(M, n)$ as defined above.

### 1. Bounding $d(M, n)$ by Landau's Function
Let $C_1, \dots, C_q$ be the nontrivial SCCs of $M^K$. An SCC $C_i$ of period $P(C_i) \ge 1$ partitions into $P(C_i)$ pairwise disjoint cyclic classes, so $P(C_i) \le |C_i|$. Because distinct SCCs of $M^K$ are disjoint subsets of $Z^K$,
$$\sum_{i=1}^q P(C_i) \le \sum_{i=1}^q |C_i| \le |Z^K| = m^K.$$
Hence $d(M, n) = \operatorname{lcm}(P(C_1), \dots, P(C_q)) \le g(m^K) = \exp\big((1+o(1))\sqrt{m^K \ln(m^K)}\big)$, where $g(N)$ denotes Landau's function.

### 2. Contrapositive Pumping Proof ($L(M) \notin \Sigma_1^{\tau_d}(n) \implies L(M) \notin \Sigma_1^\tau(n)$)
Assume $L(M) \notin \Sigma_1^{\tau_d}(n)$. By Theorem 4.2 of `TR07-094` (`0802.2868` Theorem 3.2), there exists a 1-alternating chain $(w_0, w_1, \dots, w_n)$ of length $n$ in $(B_M; \preceq_d)$. As noted in the proof of Theorem 4.6 of `TR07-094` (via [Sel04]), it suffices to prove that for every non-zero multiple $e$ of $d$, there exists a 1-alternating chain $(y_0, y_1, \dots, y_n)$ in $(B_M; \preceq_e)$ (which shows $L(M) \notin \Sigma_1^{\tau_e}(n)$ for every non-zero multiple $e$ of $d$, hence $L(M) \notin \Sigma_1^\tau(n)$).

Fix any non-zero multiple $e$ of $d$, and fix witnessing decompositions for each $w_i \preceq_d w_{i+1}$ ($0 \le i < n$).

**Step 1 (Tree decomposition and Frobenius/Schur relabeling):**
Each relation $w_i \preceq_d w_{i+1}$ induces a parent-to-child correspondence between letter positions: non-context positions in $w_i$ map to $1$ child in $w_{i+1}$, context positions $b_{i,j}$ map to $2$ children (left copy and right copy) in $w_{i+1}$ carrying the same marked letter, and positions inside insertions $z_{i,j}$ start new trees at level $i+1$. Thus every root $r$ (born at level $i_0 \in \{0, \dots, n\}$) has a tree $T(r)$ of positions across levels $i_0, \dots, n$ of size at most
$$1 + 2 + \cdots + 2^{n - i_0} \le 2^{n+1} - 1.$$
All nodes $p \in T(r)$ share the same marked letter $[a_r, u_r]$. For every $p \in T(r)$ (say in $w_i$ with prefix state $q_p = \delta(s_0, f_0(w_i[1..p]))$), if $u_r \neq \varepsilon$ then $w_i \in B_M$ implies $\delta(q_p, u_r) = q_p$. Let $S_r = \{q_p : p \in T(r)\}$; then $1 \le |S_r| \le \min(2^{n+1}-1, m) = K$. Pad $S_r$ to a $K$-tuple $\vec{s}_r \in Z^K$. Since $\vec{s}_r \xrightarrow{u_r} \vec{s}_r$ in $M^K$, $\vec{s}_r$ lies in a nontrivial SCC $C_r$ of $M^K$ with period $P_r = P(C_r) \mid d$.

By Schur's theorem on the additive semigroup $\{|v| : v \in A^+,\; \vec{s}_r \xrightarrow{v} \vec{s}_r\}$ (whose $\gcd$ is $P_r$), there exists $N_r \in \mathbb{N}$ such that every multiple of $P_r$ at least $N_r$ is realized as $|v|$ for some nonempty loop $v$ at $\vec{s}_r$ in $M^K$. Pick an integer $M_0 \ge 1$ such that $M_0 e + P_r \ge N_r$ for all roots $r$ with $u_r \neq \varepsilon$, and choose a word $v_r^* \in A^+$ of length $|v_r^*| = M_0 e + P_r$ satisfying $\vec{s}_r \xrightarrow{v_r^*} \vec{s}_r$.

Form $\tilde{w}_0, \dots, \tilde{w}_n$ by replacing $u_r$ with $v_r^*$ at every node $p \in T(r)$ ($u_r \neq \varepsilon$). Then:
- $f_0(\tilde{w}_i) = f_0(w_i)$ for all $i$;
- $\tilde{w}_i \in B_M$ (every prefix state $q_p \in S_r$ is unchanged and fixed by $v_r^*$);
- $\tilde{w}_i \preceq_d \tilde{w}_{i+1}$ (each context letter and both its children belong to the same $T(r)$, and unmarked insertion lengths are unchanged).

**Step 2 (Iterative rightmost-descendant pumping):**
Initialize $(w^{(0)}_0, \dots, w^{(0)}_n) := (\tilde{w}_0, \dots, \tilde{w}_n)$ and $y_0 := w^{(0)}_0$. We construct for $t = 0, 1, \dots, n-1$ a tuple $(y_{t+1}, w^{(t+1)}_{t+2}, \dots, w^{(t+1)}_n)$ in $B_M$ satisfying:
1. $y_t \preceq_e y_{t+1}$;
2. $y_{t+1} \preceq_d w^{(t+1)}_{t+2} \preceq_d \cdots \preceq_d w^{(t+1)}_n$;
3. $f_0(w^{(t+1)}_i) \equiv_M f_0(\tilde{w}_i)$ for all $i \ge t+1$, and every original node $p \in T(r)$ in $w^{(t+1)}_i$ has the exact same prefix state $q_p$ as in $\tilde{w}_i$ (with all newly added letters having empty $\varepsilon$-labels).

At step $t$, write the witnessing $\preceq_d$-decomposition of $y_t \preceq_d w^{(t)}_{t+1}$:
$$y_t = x_0 b_1 x_1 \cdots b_m x_m, \qquad w^{(t)}_{t+1} = x_0 b_1 z_1 b_1 x_1 \cdots b_m z_m b_m x_m,$$
where each context position $b_j = [a_{r_j}, v_{r_j}^*]$ ($v_{r_j}^* \neq \varepsilon$) has $|f_0(z_j b_j)| \equiv 0 \pmod d$. Let $Q_j := e / P_{r_j} \in \mathbb{Z}_{\ge 1}$. Since $P_{r_j} \mid d \mid e$, write $|f_0(z_j b_j)| = c_j P_{r_j}$. Since $|v_{r_j}^*| = (M_0 Q_j + 1) P_{r_j}$ and $M_0 Q_j + 1 \equiv 1 \pmod{Q_j}$, setting
$$k_j := Q_j - (c_j \bmod Q_j) \in \{1, \dots, Q_j\}$$
yields $|f_0(z_j b_j)| + k_j |v_{r_j}^*| \equiv (c_j + k_j) P_{r_j} \equiv 0 \pmod{Q_j P_{r_j} = e}$.

Let $s_j := [(v_{r_j}^*)^{k_j}, \varepsilon]$ (all $\varepsilon$-labels). In $w^{(t)}_{t+1}$, let $p_j^{(L)}$ denote the left copy of $b_j$ in $b_j z_j b_j$, and for each $i \in \{t+1, \dots, n\}$, let $\rho_i(p_j^{(L)})$ be the rightmost descendant of $p_j^{(L)}$ in $w^{(t)}_i$. Define $w^{(t+1)}_i$ ($t+1 \le i \le n$) from $w^{(t)}_i$ by inserting $s_j$ immediately after $\rho_i(p_j^{(L)})$ for every $j = 1, \dots, m$, and set $y_{t+1} := w^{(t+1)}_{t+1}$.

Verify all invariants:
- **M-consistency and state invariance:** Every $\rho_i(p_j^{(L)})$ belongs to $T(r_j)$, so its prefix state $q \in S_{r_j}$ satisfies $\delta(q, v_{r_j}^*) = q$. Hence inserting $s_j = [(v_{r_j}^*)^{k_j}, \varepsilon]$ after $\rho_i(p_j^{(L)})$ leaves all subsequent DFA states unchanged, keeping $w^{(t+1)}_i \in B_M$ and $f_0(w^{(t+1)}_i) \equiv_M f_0(w^{(t)}_i) \equiv_M f_0(\tilde{w}_i)$.
- **$\preceq_e$ at step $t$:** In $y_{t+1}$, $\rho_{t+1}(p_j^{(L)}) = p_j^{(L)}$, so $b_j z_j b_j$ becomes $b_j (s_j z_j b_j)$, whose insertion length is $|f_0(z_j b_j)| + k_j |v_{r_j}^*| \equiv 0 \pmod e$. Thus $y_t \preceq_e y_{t+1}$.
- **$\preceq_d$ for $i \ge t+1$:** In $w^{(t)}_i \preceq_d w^{(t)}_{i+1}$, if $\rho_i(p_j^{(L)})$ is not expanded, it maps bijectively to $\rho_{i+1}(p_j^{(L)})$, so $s_j$ stays identically matched in the $x$-segments; if $\rho_i(p_j^{(L)})$ expands to $\hat{b}_L \hat{z} \rho_{i+1}(p_j^{(L)})$, then $\rho_i(p_j^{(L)}) s_j$ in $w^{(t+1)}_i$ becomes $\hat{b}_L \hat{z} \rho_{i+1}(p_j^{(L)}) s_j$ in $w^{(t+1)}_{i+1}$, preserving the exact insertion $\hat{z} \rho_{i+1}(p_j^{(L)})$ of length $\equiv 0 \pmod d$ while keeping $s_j$ unchanged in the trailing $x$-segment. Hence $y_{t+1} \preceq_d w^{(t+1)}_{t+2} \preceq_d \cdots \preceq_d w^{(t+1)}_n$.

After $t = n-1$, $(y_0, y_1, \dots, y_n)$ is a chain in $(B_M; \preceq_e)$ with $f_0(y_i) \equiv_M f_0(\tilde{w}_i) = f_0(w_i)$ for all $0 \le i \le n$, hence a 1-alternating chain for $f_0^{-1}(L(M))$ in $(B_M; \preceq_e)$. By Theorem 4.2 of `TR07-094`, $L(M) \notin \Sigma_1^{\tau_e}(n)$ for every non-zero multiple $e$ of $d$, so $L(M) \notin \Sigma_1^\tau(n)$. $\square$

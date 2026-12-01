# Proof: Asymptotic Deterministic State Complexity of Positional Addition

**Target:** `targets/jiraskova-0907.5072-dfa-positional-addition/` — Open Question of Section 3, Galina Jirásková and Alexander Okhotin, *"Nondeterministic State Complexity of Positional Addition"*, DCFS 2009 (`EPTCS 3:157–167`, `arXiv:0907.5072v1`, `e16_jiraskova.tex`, lines 1192–1202) and *J. Autom. Lang. Comb.* 15(1/2):121–133 (2010).

## Main Theorems

Let $\Sigma_k = \{0, 1, \dots, k-1\}$, and let $g_k(M, N)$ (resp. $g_k^{\mathrm{part}}(m, n)$) denote the worst-case deterministic state complexity $\mathrm{sc}(L(A) \boxplus^R L(B))$ over complete DFAs of sizes $M, N$ (resp. partial DFAs of sizes $m, n$) recognizing subsets of $\Sigma_k^+ \setminus \Sigma_k^* 0$.

- **Theorem 1 (Exact leading exponent for $k \ge 200$):** For every $k \ge 200$ and all $m, n \ge 2$ (partial DFAs) and $M, N \ge 3$ (complete DFAs),
  $$g_k^{\mathrm{part}}(m, n) \ge 2^{2mn}, \qquad g_k(M, N) \ge 2^{2(M-1)(N-1)}.$$
  Combined with Jirásková–Okhotin's upper bound $g_k(M, N) \le 2^{2MN + 2M + 2N + 1}$, for every $k \ge 200$,
  $$\log_2 g_k(M, N) = 2MN + O(M + N) = (2 + o(1))\,MN \quad (M, N \to \infty).$$

- **Theorem 2 (Quadratic-exponent asymptotics for EVERY fixed base $k \ge 2$):** For every fixed integer $k \ge 2$, let $L = \lceil \log_k 650 \rceil \ge 1$ ($L = 1$ for $k \ge 650$; for $k \in \{2, \dots, 199\}$, $L \ge 2$ and $K = k^L \ge 650$). Then for all $r, s \ge 2$ there exist complete DFAs $\widetilde{A}'$ and $\widetilde{B}'$ over $\Sigma_k$ of sizes
  $$M \le 11L r + 2, \qquad N \le 13L s + 2$$
  recognizing subsets of $\Sigma_k^+ \setminus \Sigma_k^* 0$ with $\mathrm{sc}(L(\widetilde{A}') \boxplus^R L(\widetilde{B}')) \ge 2^{2rs}$. Consequently, for **every** fixed base $k \ge 2$ and all sufficiently large $M, N$,
  $$2^{\Omega_k(MN)} \le g_k(M, N) \le 2^{2MN + 2M + 2N + 1},$$
  hence $\log_2 g_k(M, N) = \Theta_k(MN)$.

---

## Part I — Proof of Theorem 1 ($k \ge 200$)

### 1. Construction of Witness DFAs $A_m$ and $B_n$

Fix $k \ge 200$, $m \ge 2$, and $n \ge 2$. Let $P = \{0, 1, \dots, m-1\}$ and $Q = \{0, 1, \dots, n-1\}$. Define five state-transition actions on $\{0, \dots, r-1\}$ ($r \ge 2$):
- **Role `0` ($\mathsf{no1}$):** $1 \mapsto \bot$, and $i \mapsto i$ for all $i \neq 1$.
- **Role `1` ($\mathsf{id}$):** $i \mapsto i$ for all $i$.
- **Role `2` ($\mathsf{sh}$):** $i \mapsto (i + 1) \bmod r$ for all $i$.
- **Role `3` ($\mathsf{one\_two}$):** $1 \mapsto 2 \bmod r$, and $i \mapsto \bot$ for $i \neq 1$.
- **Role `4` ($\mathsf{one\_one}$):** $1 \mapsto 1$, and $i \mapsto \bot$ for $i \neq 1$.

Define partial DFAs $A_m = (P, \Sigma_k, \delta_A, 0, \{1\})$ and $B_n = (Q, \Sigma_k, \delta_B, 0, \{1\})$ on the following strictly distinct active digits (and $\bot$ elsewhere):

- **$D_A$ ($10$ digits $\subseteq [0, 130]$):**
  - Role `0`: $0$.
  - Role `1`: $14, 24, 100$.
  - Role `2`: $20, 108$.
  - Role `3`: $6$.
  - Role `4`: $2, 47, 130$.
- **$D_B$ ($12$ digits $\subset \Sigma_k$, using $k - 99 \ge 101 > 47$):**
  - Role `0`: $0$.
  - Role `1`: $2, 36, k-99, k-87, k-41$.
  - Role `2`: $4, k-83$.
  - Role `3`: $14$.
  - Role `4`: $10, 47, k-70$.

Since $0 \neq 1$ and no transition on digit $0$ enters state $1$, we have $L(A_m), L(B_n) \subseteq \Sigma_k^+ \setminus \Sigma_k^* 0$. Adding a single non-accepting sink state $\bot$ yields complete DFAs $\widetilde{A}_{m+1}$ and $\widetilde{B}_{n+1}$ recognizing the same languages.

### 2. Exact Arithmetic Isolation of Target Digits in the Sum NFA $C$

By Lemma 1 of Jirásková–Okhotin (`arXiv:0907.5072v1`, Section 2), $L(A_m) \boxplus^R L(B_n)$ is recognized by the $(2mn + 2m + 2n + 1)$-state NFA $C = (Q^{AB} \cup Q^A \cup Q^B \cup \{q_{\mathrm{acc}}\}, \Sigma_k, \delta, q_0, F)$ with $Q^{AB} = P \times Q \times \{0, 1\}$, $q_0 = (0, 0, 0)$, and $F = \{(1, 1, 0), (A, 1, 0), (B, 1, 0), q_{\mathrm{acc}}\}$. Transitions out of $Q^A$ remain in $Q^A \cup \{q_{\mathrm{acc}}\}$, transitions out of $Q^B$ remain in $Q^B \cup \{q_{\mathrm{acc}}\}$, and $q_{\mathrm{acc}}$ has no outgoing transitions.

Consider the seven target digits $T = \{22, 18, 16, 2, 60, 12, 95\}$.

#### Lemma 1
For all $k \ge 200$, across all $(a, b) \in D_A \times D_B$ and $c \in \{0, 1\}$, we have $a + b + c = c' k + d$ ($c' \in \{0, 1\}$) for $d \in T$ **if and only if** $(a, b, c, c', d)$ is one of:
1. $d_{\mathrm{shA}} = 22$: $(20, 2, 0, 0)$ [role $(\mathsf{sh}, \mathsf{id})$] or $(108, k-87, 1, 1)$ [role $(\mathsf{sh}, \mathsf{id})$].
2. $d_{\mathrm{shB}} = 18$: $(14, 4, 0, 0)$ [role $(\mathsf{id}, \mathsf{sh})$] or $(100, k-83, 1, 1)$ [role $(\mathsf{id}, \mathsf{sh})$].
3. $d_{\mathrm{br}} = 16$: $(14, 2, 0, 0)$ [$(\mathsf{id}, \mathsf{id})$], $(6, 10, 0, 0)$ [$(\mathsf{one\_two}, \mathsf{one\_one})$], or $(2, 14, 0, 0)$ [$(\mathsf{one\_one}, \mathsf{one\_two})$].
4. $d_{\mathrm{del}} = 2$: $(0, 2, 0, 0)$ [$(\mathsf{no1}, \mathsf{id})$], $(2, 0, 0, 0)$ [$(\mathsf{one\_one}, \mathsf{no1})$], or $(100, k-99, 1, 1)$ [$(\mathsf{id}, \mathsf{id})$].
5. $d_{\mathrm{push}} = 60$: $(24, 36, 0, 0)$ [$(\mathsf{id}, \mathsf{id})$], $(130, k-70, 0, 1)$ [$(\mathsf{one\_one}, \mathsf{one\_one})$], or $(100, k-41, 1, 1)$ [$(\mathsf{id}, \mathsf{id})$].
6. $d_{\mathrm{acc},0} = 12$: $(2, 10, 0, 0)$ [$(\mathsf{one\_one}, \mathsf{one\_one})$] only; $12 \notin (D_A \cup (D_A+1) \cup D_B \cup (D_B+1))$.
7. $d_{\mathrm{acc},1} = 95$: $(47, 47, 1, 0)$ [$(\mathsf{one\_one}, \mathsf{one\_one})$] only; $95 \notin (D_A \cup (D_A+1) \cup D_B \cup (D_B+1))$.

*Proof.* Partition $D_A = D_A^{\mathrm{low}} \sqcup D_A^{\mathrm{high}}$ with $D_A^{\mathrm{low}} \subseteq [0, 47]$, $D_A^{\mathrm{high}} = \{100, 108, 130\}$, and $D_B = D_B^{\mathrm{low}} \sqcup D_B^{\mathrm{high}}$ with $D_B^{\mathrm{low}} \subseteq [0, 47]$, $D_B^{\mathrm{high}} = \{k-99, k-87, k-83, k-70, k-41\}$.
- On $D_A^{\mathrm{low}} \times D_B^{\mathrm{low}}$, $a + b + c \le 95 < 200 \le k$, so $c' = 0$ and the finite $7 \times 7 \times 2$ check is $k$-independent, hitting $T$ only at the listed pairs.
- On $D_A^{\mathrm{high}} \times D_B^{\mathrm{low}}$, $a + b + c \in [100, 178] \subset (95, k)$, disjoint from $T$.
- On $D_A^{\mathrm{low}} \times D_B^{\mathrm{high}}$, if $a \le 24$ then $a + b + c \in [k-99, k-16] \subseteq [101, k-16]$; if $a = 47$, then for $r \in \{99, 87, 83, 70\}$ the sum is in $[k-52, k-22] \subseteq [148, k-22]$, while for $r = 41$ it is $k + 6 + c$, giving $d \in \{6, 7\} \notin T$.
- On $D_A^{\mathrm{high}} \times D_B^{\mathrm{high}}$, $k + 1 \le a + b + c \le k + 90 < 2k$, so $c' = 1$ and $d = a - r + c$ gives only $(100, k-99, 1) \mapsto 2$, $(100, k-83, 1) \mapsto 18$, $(100, k-41, 1) \mapsto 60$, $(108, k-87, 1) \mapsto 22$, $(130, k-70, 0) \mapsto 60$.
- Finally $D_A \cup (D_A+1) \subseteq [0, 48] \setminus \{12\} \cup [100, 131]$ and $D_B \cup (D_B+1) \subseteq [0, 48] \setminus \{12\} \cup [k-99, k-40]$ avoid both $12$ and $95$ since $k - 99 \ge 101 > 95$. $\square$

### 3. Constructive Reachability and State-Isolating Suffixes

For each $(S_0, S_1) \in 2^{P \times Q} \times 2^{P \times Q}$, define $x_{(S_0, S_1)}$ starting from $q_0 = (0, 0, 0)$ (writing $R(w) = \delta(q_0, w) \cap Q^{AB}$):
1. Start with $w_0 = 22 \cdot 18$, reaching $R(w_0) = \{(1, 1, 0)\}$.
2. For $j = 0, \dots, n-1$ and $i = 0, \dots, m-1$ in lexicographic order, append $22^{(m-i)\bmod m} 18^{(n-j)\bmod n} 16\, 22^i 18^j$. By Lemma 1(1–3), each block preserves all existing elements of $P \times Q \times \{0\}$ and inserts $((2+i)\bmod m, (1+j)\bmod n, 0)$ and $((1+i)\bmod m, (2+j)\bmod n, 0)$ from $((1+i)\bmod m, (1+j)\bmod n, 0)$, yielding $R = P \times Q \times \{0\}$.
3. For each $(p, q) \in S_1$, with $d_p = (p-1)\bmod m$, $d_q = (q-1)\bmod n$, append $22^{(m-d_p)\bmod m} 18^{(n-d_q)\bmod n} 60\, 22^{d_p} 18^{d_q}$. By Lemma 1(1, 2, 5), this copies $(p, q, 0)$ into $(p, q, 1)$ while fixing all other states in $Q^{AB}$, yielding $R = (P \times Q \times \{0\}) \cup (S_1 \times \{1\})$.
4. For each $(p, q) \in (P \times Q) \setminus S_0$, ordered so that $(1, 1)$ is processed **last** whenever $(1, 1) \notin S_0$, append $22^{(m-d_p)\bmod m} 18^{(n-d_q)\bmod n} 2\, 22^{d_p} 18^{d_q}$. By Lemma 1(1, 2, 4), digit $2$ deletes only $(1, 1, 0)$ in shifted coordinates while fixing all other states in $P \times Q \times \{0\}$ and all states in $P \times Q \times \{1\}$, yielding
   $$\delta(q_0, x_{(S_0, S_1)}) \cap Q^{AB} = (S_0 \times \{0\}) \cup (S_1 \times \{1\}).$$
   Moreover, when $(S_0, S_1) = (\emptyset, \emptyset)$, processing $(1, 1)$ last (with $d_1 = 0$) makes $x_{(\emptyset, \emptyset)}$ end immediately on digit $2$ from $(1, 1, 0)$, which enters the accepting states $(A, 1, 0), (B, 1, 0) \in F$ via $(2, 0, 0, 0)$ and $(0, 2, 0, 0)$. Hence $x_{(\emptyset, \emptyset)} \in L(A_m) \boxplus^R L(B_n)$, so $\delta_D(q_0, x_{(\emptyset, \emptyset)})$ cannot be the undefined dead sink $\bot$ of a partial DFA $D$ (while still rejecting every nonempty $y_{(p, q, c)}$ by Lemma 1(6–7)).

For each $(p, q, c) \in P \times Q \times \{0, 1\}$, set $y_{(p, q, c)} = 22^{(1-p)\bmod m} 18^{(1-q)\bmod n} d_{\mathrm{acc}, c}$.
- $q_{\mathrm{acc}}$ has no outgoing transitions and $|y_{(p,q,c)}| \ge 1$, so $q_{\mathrm{acc}}$ rejects $y_{(p,q,c)}$.
- Any computation entering $Q^A$ or $Q^B$ remains in $Q^A \cup Q^B$ on $22, 18$ (neither equals $1$) and dies on the final symbol $d_{\mathrm{acc}, c} \in \{12, 95\}$ by Lemma 1(6–7).
- Inside $Q^{AB}$, $22^{(1-p)\bmod m} 18^{(1-q)\bmod n}$ maps $(p', q', c') \mapsto ((p'+1-p)\bmod m, (q'+1-q)\bmod n, c')$, and $d_{\mathrm{acc}, c}$ accepts $(1, 1, 0) \in F$ iff that state is $(1, 1, c)$, i.e., iff $(p', q', c') = (p, q, c)$.

Thus $x_{(S_0, S_1)} y_{(p, q, c)} \in L(A_m) \boxplus^R L(B_n) \iff (p, q, c) \in (S_0 \times \{0\}) \cup (S_1 \times \{1\})$, proving $\mathrm{sc}(L(A_m) \boxplus^R L(B_n)) \ge 2^{2mn}$ (and $\ge 2^{2(M-1)(N-1)}$ for complete DFAs of sizes $M = m+1, N = n+1$). $\square$

---

## Part II — Proof of Theorem 2 (All Bases $k \ge 2$)

Fix $k \in \{2, \dots, 199\}$ (for $k \ge 200$, Theorem 1 applies directly). Choose $L \ge 2$ minimal with $K = k^L \ge 650$ (e.g. $L = 10, K = 1024$ for $k = 2$). Note $K - 440 \ge 210 > 166$ and $K - 220 \ge K/2 \ge k^{L-1}$.

### 1. Modified Base-$K$ Digit Table and Base-$k$ Block DFAs

Define role `5` ($\mathsf{final}$) to map hub state $1 \mapsto \mathsf{acc}$ (a new unique accepting state with no outgoing transitions) and all $i \neq 1$ to $\bot$. Replace role-`4` digit `47` from Part I by two role-`5` digits $\alpha_0 = K - 220$ and $\alpha_1 = K - 210$:
- $D_A^*$: `0` (role `0`), `14, 24, 100` (role `1`), `20, 108` (role `2`), `6` (role `3`), `2, 130` (role `4`), $K-220, K-210$ (role `5`) [$11$ digits].
- $D_B^*$: `0` (role `0`), `2, 36, K-99, K-87, K-41` (role `1`), `4, K-83` (role `2`), `14` (role `3`), `10, K-70` (role `4`), $K-220, K-210$ (role `5`) [$13$ digits].

Set $d_{\mathrm{acc},0}^* = K - 440$ and $d_{\mathrm{acc},1}^* = K - 419$. By the same four-regime range check (using $K \ge 650$, so $d_{\mathrm{acc},0}^*, d_{\mathrm{acc},1}^* \in [210, K-419]$ exceed every $D_A^{\mathrm{low}} + D_B^{\mathrm{low}} \le 66$, every $100..130 + 0..36 \le 166$, and stay strictly below $K - 319$ from role-`5` sums with $K - 99..K - 41$), in $D_A^* \times D_B^*$ the target set $T^* = \{22, 18, 16, 2, 60, d_{\mathrm{acc},0}^*, d_{\mathrm{acc},1}^*\}$ hits **exclusively** the intended roles for $\{22, 18, 16, 2, 60\}$ plus:
- $d_{\mathrm{acc},0}^*$: $(K-220) + (K-220) + 0 = K + d_{\mathrm{acc},0}^*$ ($c=0, c'=1$, role `(5, 5)`);
- $d_{\mathrm{acc},1}^*$: $(K-210) + (K-210) + 1 = K + d_{\mathrm{acc},1}^*$ ($c=1, c'=1$, role `(5, 5)`).
Furthermore, $d_{\mathrm{acc},0}^*, d_{\mathrm{acc},1}^* \notin D_A^* \cup (D_A^*+1) \cup D_B^* \cup (D_B^*+1) \pmod K$.

Now for any $r, s \ge 2$, construct partial DFAs $A'_{r}$ and $B'_{s}$ over $\Sigma_k$:
- **States of $A'_r$:** Hub states $P = \{0, \dots, r-1\}$ (initial $0$, non-accepting), unique accepting state $\mathsf{acc}_A$ (no outgoing transitions), and for each $p \in P$ a depth-$L$ base-$k$ prefix trie encoding the LSB-first $L$-digit base-$k$ expansion of each $a \in D_A^*$ leaving $p$ (whose $L$-th digit enters the target hub state for roles `0..4`, or $\mathsf{acc}_A$ for role `5`). The number of states is $m' \le r + 11(L-1)r + 1 \le 11Lr$.
- **States of $B'_s$:** Symmetrically from $D_B^*$, giving $n' \le 13Ls$ states.
- Since $\alpha_0, \alpha_1 \ge K/k = k^{L-1}$, their most significant base-$k$ digit (the $L$-th digit entering $\mathsf{acc}_A, \mathsf{acc}_B$) is nonzero in $\{1, \dots, k-1\}$, and $\mathsf{acc}_A, \mathsf{acc}_B$ have no outgoing transitions. Also $0 \neq \mathsf{acc}_A, \mathsf{acc}_B$. Hence $L(A'_r), L(B'_s) \subseteq \Sigma_k^+ \setminus \Sigma_k^* 0$. Adding $1$ dead sink state to each gives complete DFAs of sizes $M \le 11Lr + 2$ and $N \le 13Ls + 2$.

### 2. Block-Boundary Simulation and $2^{2rs}$ Lower Bound

Let $\beta(d) \in \Sigma_k^L$ denote the $L$-digit LSB-first base-$k$ expansion of $d \in \{0, \dots, K-1\}$. In the sum NFA $C'$ of $L(A'_r) \boxplus^R L(B'_s)$:
- Every transition out of $Q^{A'B'}$ into $Q^{A'}$ (resp. $Q^{B'}$) requires $B'$ (resp. $A'$) to be in its unique accepting state $\mathsf{acc}_B$ (resp. $\mathsf{acc}_A$). Because $\mathsf{acc}_A, \mathsf{acc}_B$ have no outgoing transitions and are unreachable along any block $\beta(d)$ for $d \in \{22, 18, 16, 2, 60\}$ (as no pair with role `5` produces $d \in \{22, 18, 16, 2, 60\}$), along every sequence of blocks $\beta(d_1)\cdots \beta(d_t)$ ($d_i \in \{22, 18, 16, 2, 60\}$) starting at $(0, 0, 0)$:
  1. $Q^{A'}$ and $Q^{B'}$ remain completely empty,
  2. at every block boundary $iL$, all active states in $C'$ lie in the hub subset $P \times Q \times \{0, 1\}$, and
  3. by base-$k$ carry-addition over length $L$, reading $\beta(d)$ from hub state $(p, q, c)$ reaches precisely the hub states $(p', q', c')$ dictated by $a + b + c = c' K + d$ in $D_A^* \times D_B^*$.
- Therefore, replacing every digit $d$ in $x_{(S_0, S_1)}$ by $\beta(d)$ gives a word $x'_{(S_0, S_1)} \in \Sigma_k^*$ reaching $\delta_{C'}(q_0, x'_{(S_0, S_1)}) = (S_0 \times \{0\}) \cup (S_1 \times \{1\}) \subseteq P \times Q \times \{0, 1\}$ (with $Q^{A'} = Q^{B'} = \emptyset$ and no internal trie states occupied).
- For each $(p, q, c) \in P \times Q \times \{0, 1\}$, define the base-$k$ suffix
  $$y'_{(p, q, c)} = \beta(22)^{(1-p)\bmod r}\, \beta(18)^{(1-q)\bmod s}\, \beta(d_{\mathrm{acc}, c}^*)\, \mathtt{1}.$$
  From any hub state $(p', q', c') \in P \times Q \times \{0, 1\}$:
  - the shifts map $(p', q', c')$ to $((p'+1-p)\bmod r, (q'+1-q)\bmod s, c')$ (still at block boundary with $Q^{A'} = Q^{B'} = \emptyset$);
  - reading $\beta(d_{\mathrm{acc}, c}^*)$ reaches $(\mathsf{acc}_A, \mathsf{acc}_B, 1)$ (plus possibly $Q^{A'}$ or $Q^{B'}$ ONLY if $\mathsf{acc}_A$ or $\mathsf{acc}_B$ was entered, which occurs ONLY at the $L$-th digit when $(p', q', c') = (p, q, c)$!) if and only if $(p', q', c') = (p, q, c)$, and otherwise produces $\emptyset$;
  - finally reading digit $\mathtt{1}$ from $(\mathsf{acc}_A, \mathsf{acc}_B, 1)$ transitions to $q_{\mathrm{acc}} \in F_{C'}$!
  Hence $\delta_{C'}((p', q', c'), y'_{(p, q, c)}) \cap F_{C'} \neq \emptyset \iff (p', q', c') = (p, q, c)$.

Thus the $2^{2rs}$ words $\{x'_{(S_0, S_1)}\}$ are pairwise Myhill–Nerode inequivalent for $L(A'_r) \boxplus^R L(B'_s)$, proving $\mathrm{sc}(L(A'_r) \boxplus^R L(B'_s)) \ge 2^{2rs}$. For all $M \ge 22L + 2$ and $N \ge 26L + 2$, setting $r = \lfloor (M-2)/(11L) \rfloor \ge 2$ and $s = \lfloor (N-2)/(13L) \rfloor \ge 2$ (and padding any remaining unused states via unreachable isolated states) yields $g_k(M, N) \ge 2^{2rs} = 2^{\Omega_k(MN)}$. $\blacksquare$

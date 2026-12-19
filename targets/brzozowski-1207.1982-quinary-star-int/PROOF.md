# Complete Proof of the Brzozowski–Liu Quinary Witness Conjectures for $(K_m \cap L_n)^*$ and $(K_m \setminus L_n)^*$

This document proves both conjectures from Janusz Brzozowski and David Liu, *"Universal Witnesses for State Complexity of Boolean Operations and Concatenation Combined with Star"* (`arXiv:1207.1982v1`, July 2012; *DCFS 2013*, LNCS 8031, pp. 30–41, `doi:10.1007/978-3-642-39310-5_5`), `star7.tex` L933–938 and L955–959, for all integers $m, n \ge 3$.

---

## 1. Setup and Subset Automaton

Fix integers $m, n \ge 3$ and alphabet $\Sigma = \{a, b, c, d, e\}$. Write $\mathbb{Z}_m = \{0, \ldots, m-1\}$ and $\mathbb{Z}_n = \{0, \ldots, n-1\}$, and let $Q = \mathbb{Z}_m \times \mathbb{Z}_n$ be the state set of the product DFA $\mathcal{D}_1 \times \mathcal{D}_2$ recognizing $K_m \cap L_n$, where $\mathcal{D}_1 = \mathcal{U}_m(a,b,c,d,e)$ and $\mathcal{D}_2 = \mathcal{U}_n(e,c,b,a,d)$, with initial state $q_0 = (0, 0)$ and unique accepting state $q_F = (m-1, n-1)$.

Let $\rho_m = (1, 2, \ldots, m-1)$ on $\mathbb{Z}_m$ (fixing $0$) and $\rho_n = (1, 2, \ldots, n-1)$ on $\mathbb{Z}_n$ (fixing $0$). The letter actions $\delta(\cdot, x) : Q \to Q$ are:
- $a(i, j) = (i+1 \bmod m,\; j)$,
- $b(i, j) = ((0,1)(i),\; j')$, where $j' = 0$ if $j = n-1$ and $j' = j$ otherwise,
- $c(i, j) = (i',\; (0,1)(j))$, where $i' = 0$ if $i = m-1$ and $i' = i$ otherwise,
- $d(i, j) = (i,\; \rho_n(j))$,
- $e(i, j) = (\rho_m(i),\; j+1 \bmod n)$.

In particular, $a, d, e$ are bijections on $Q$ satisfying:
- $a(q_0) = (1, 0)$, $a(q_F) = (0, n-1)$;
- $d(q_0) = (0, 0)$, $d(q_F) = (m-1, 1)$;
- $e(q_0) = (0, 1)$, $e(q_F) = (1, 0)$.

Note also that $b$ and $c$ act as involutions on subsets avoiding column $n-1$ and row $m-1$, respectively:
- $b$ acts as $(0, 1) \times \mathrm{id}$ on $\mathbb{Z}_m \times \{0, \ldots, n-2\}$;
- $c$ acts as $\mathrm{id} \times (0, 1)$ on $\{0, \ldots, m-2\} \times \mathbb{Z}_n$.

The standard $\varepsilon$-NFA $\mathcal{N}_{m,n}$ for $(K_m \cap L_n)^*$ adds a fresh initial and accepting state $s_0 \notin Q$ with $\varepsilon$-transitions $s_0 \to q_0$ and $q_F \to q_0$ (and no transitions into $s_0$). Applying the subset construction with $\varepsilon$-closure yields a complete DFA $\mathcal{M}_{m,n}$ with initial state $S_{\mathrm{init}} = \{s_0, q_0\}$, accepting states $\{S : s_0 \in S \text{ or } q_F \in S\}$, and transition function (for $x \in \Sigma$ and $S \subseteq Q \cup \{s_0\}$):
$$\tilde{\delta}(S, x) = \mathrm{cl}\big(\{\delta(q, x) : q \in S \cap Q\}\big), \qquad \mathrm{cl}(T) = \begin{cases} T \cup \{q_0\} & \text{if } q_F \in T, \\ T & \text{otherwise.} \end{cases}$$
The transition function $\tilde{\delta}$ is monotone ($S \subseteq T \implies \tilde{\delta}(S, w) \subseteq \tilde{\delta}(T, w)$ for all $w \in \Sigma^*$), and since $S_{\mathrm{init}} \cap Q = \{q_0\}$, we have $\tilde{\delta}(S_{\mathrm{init}}, x) = \tilde{\delta}(\{q_0\}, x)$ for every $x \in \Sigma$.

Define $\mathcal{F} = \mathcal{F}_0 \cup \mathcal{F}_1 \cup \mathcal{F}_2$, where:
- $\mathcal{F}_0 = \{\{s_0, q_0\}\}$ ($|\mathcal{F}_0| = 1$),
- $\mathcal{F}_1 = \{S \subseteq Q \setminus \{q_F\} : S \ne \emptyset\}$ ($|\mathcal{F}_1| = 2^{mn-1} - 1$),
- $\mathcal{F}_2 = \{S \subseteq Q : q_0 \in S \text{ and } q_F \in S\}$ ($|\mathcal{F}_2| = 2^{mn-2}$).

Thus $|\mathcal{F}| = 1 + (2^{mn-1} - 1) + 2^{mn-2} = 2^{mn-1} + 2^{mn-2}$.

---

## 2. Upper Bound

**Lemma 1.** *Every state reachable from $S_{\mathrm{init}}$ in $\mathcal{M}_{m,n}$ lies in $\mathcal{F}$. Hence the state complexity of $(K_m \cap L_n)^*$ is at most $2^{mn-1} + 2^{mn-2}$.*

*Proof.* Initially $S_{\mathrm{init}} \in \mathcal{F}_0$. For any $S \in \mathcal{F}$ and $x \in \Sigma$, the set $S \cap Q$ is nonempty and $\delta(\cdot, x)$ is total on $Q$, so $T = \{\delta(q, x) : q \in S \cap Q\}$ is a nonempty subset of $Q$ (with $s_0 \notin T$). If $q_F \notin T$ then $\tilde{\delta}(S, x) = T \in \mathcal{F}_1$; if $q_F \in T$ then $\tilde{\delta}(S, x) = T \cup \{q_0\} \in \mathcal{F}_2$. $\square$

---

## 3. Pairwise Distinguishability

**Lemma 2.** *All states in $\mathcal{F}$ are pairwise distinguishable in $\mathcal{M}_{m,n}$.*

*Proof.* Observe that $c^2(i, j) = (i', j)$ (sending $m-1 \mapsto 0$ and fixing $0, \ldots, m-2$ in the first coordinate, identity in the second) and $b^2(i, j) = (i, j')$ (identity in the first coordinate, sending $n-1 \mapsto 0$ and fixing $0, \ldots, n-2$ in the second).

We first construct, for every $q = (i, j) \in Q \setminus \{q_0\}$, a word $z_q \in \Sigma^*$ such that for all $S \subseteq Q$,
$$q_F \in \tilde{\delta}(S, z_q) \iff q \in S.$$
By monotonicity of $\tilde{\delta}$, it suffices to verify $q_F \in \tilde{\delta}(\{q\}, z_q)$ and $q_F \notin \tilde{\delta}(Q \setminus \{q\}, z_q)$. Set $z_q = p_q u_m v_n t$, where:
$$u_m = (c^2 a^{m-1})^{m-3} c^2, \qquad v_n = (b^2 d^{n-2})^{n-3} b^2, \qquad t = a^{m-2} d^{n-2},$$
and
$$p_q = \begin{cases} d^{(n-2-j) \bmod (n-1)}\, a^{(m-2-i) \bmod m} & \text{if } j \ne 0, \\ e\, d^{n-3}\, a^{(m-2-i') \bmod m} & \text{if } j = 0 \text{ (so } i \ne 0\text{)}, \end{cases}$$
with $i' = \rho_m(i) \in \{1, \ldots, m-1\}$. (For $m=3$, $u_3 = c^2$; for $n=3$, $v_3 = b^2$ and $d^{n-3} = \varepsilon$.)

1. **Effect of $p_q$:** We show $(m-2, n-2) \in \tilde{\delta}(S, p_q) \iff q \in S$ for all $S \subseteq Q$. Note that any spawn $q_0 = (0, 0)$ created during $d$ or $a$ remains in column $0$ (both $d$ and $a$ preserve column $0$), and $n - 2 \ge 1$ so column $0$ is disjoint from column $n - 2$.
   - If $j \ne 0$: $d^{(n-2-j) \bmod (n-1)}$ is a bijection mapping $(i, j) \mapsto (i, n-2)$ (if $j = n-1$, $\rho_n^{n-2}(n-1) = n-2$), and $a^{(m-2-i) \bmod m}$ is a bijection mapping $(i, n-2) \mapsto (m-2, n-2)$. Every spawn lands in column $0 \ne n - 2$, so $(m-2, n-2) \in \tilde{\delta}(S, p_q) \iff q \in S$.
   - If $j = 0$ and $i \ne 0$: $e$ is a bijection mapping $(i, 0) \mapsto (i', 1)$, and any spawn lands at $(0, 0) \ne (i', 1)$. Then $d^{n-3} a^{(m-2-i') \bmod m}$ is a bijection mapping $(i', 1) \mapsto (i', n-2) \mapsto (m-2, n-2)$, while column $0$ (including any spawn) stays in column $0 \ne n - 2$. Again $(m-2, n-2) \in \tilde{\delta}(S, p_q) \iff q \in S$.

2. **Effect of $u_m$:** First observe that $c(Q) \subseteq \{0, \ldots, m-2\} \times \mathbb{Z}_n$ misses $q_F = (m-1, n-1)$, so no single letter $c$ ever triggers $\mathrm{cl}$; hence $\tilde{\delta}(X, c^2) = \{c^2(q) : q \in X\}$ for every $X \subseteq Q$ (zero spawns, even on the intermediate letter $c$). Both $c^2$ and $a^{m-1}$ preserve every column, so any spawn $q_0 = (0, 0)$ produced during an $a^{m-1}$ block stays permanently in column $0$, and no spawn ever enters any column $j \in \{1, \ldots, n-1\}$. On $\mathbb{Z}_m$, let $f_r$ denote the deterministic action of $(c^2 a^{m-1})^r c^2$ for $0 \le r \le m-3$. We prove by induction on $r$ that:
   - $f_r(m-2) = m - 2 - r$,
   - $f_r(x) = 0$ for $x \in \{0, m-1\} \cup \{1, \ldots, r\}$,
   - $f_r(x) = x - r$ for $x \in \{r+1, \ldots, m-3\}$.

   For $r = 0$, $c^2$ sends $m-1 \mapsto 0$ and fixes $\{0, \ldots, m-2\}$. For the step $r \to r + 1$ (with $r + 1 \le m-3$, so $m - 3 - r \ge 1$), $a^{m-1}$ shifts each residue down by $1 \bmod m$, sending $0 \mapsto m-1$, $m-2-r \mapsto m-3-r$, and $x-r \mapsto x-(r+1)$ for $x \in \{r+1, \ldots, m-3\}$ (in particular $r+1 \mapsto 0$); the subsequent $c^2$ sends $m-1 \mapsto 0$ and fixes $\{0, \ldots, m-2\}$. Setting $r = m-3$ shows $f_{m-3}(m-2) = 1$ and $f_{m-3}(x) = 0$ for all $x \ne m-2$. Therefore, for every $S \subseteq Q$,
   $$\tilde{\delta}(S, u_m) \subseteq (\mathbb{Z}_m \times \{0\}) \cup (\{0, 1\} \times (\mathbb{Z}_n \setminus \{0\})),$$
   and $(1, n-2) \in \tilde{\delta}(S, u_m) \iff (m-2, n-2) \in S$ (since $n - 2 \ge 1$).

3. **Effect of $v_n$:** Start from any subset $T \subseteq (\mathbb{Z}_m \times \{0\}) \cup (\{0, 1\} \times (\mathbb{Z}_n \setminus \{0\}))$. Observe that $b(Q) \subseteq \mathbb{Z}_m \times \{0, \ldots, n-2\}$ misses $q_F = (m-1, n-1)$, so no single letter $b$ ever triggers $\mathrm{cl}$; hence $\tilde{\delta}(X, b^2) = \{b^2(q) : q \in X\}$ for every $X \subseteq Q$ (zero spawns, even on the intermediate letter $b$). Moreover, both $b^2$ and $d^{n-2}$ preserve every row and preserve column $0$ (and map columns $\{1, \ldots, n-1\}$ into $\{0, \ldots, n-1\}$). Because $m \ge 3$, rows $0$ and $1$ miss row $m-1$, and column $0$ misses column $n-1$; hence no state ever reaches $q_F = (m-1, n-1)$ during $v_n$ (zero spawns occur on any $d$ letter as well). On $\mathbb{Z}_n$, $b^2$ sends $n-1 \mapsto 0$ and fixes $\{0, \ldots, n-2\}$, while $d^{n-2}$ acts as $\rho_n^{n-2} = \rho_n^{-1}$, fixing $0$ and shifting each element of $\{1, \ldots, n-1\}$ down by $1$ (sending $1 \mapsto n-1$). By the exact same induction as in Step 2 (with $r = 0, \ldots, n-3$), $v_n$ maps column $n-2$ to column $1$ and all other columns to column $0$. Thus
   $$\tilde{\delta}(S, u_m v_n) \subseteq (\mathbb{Z}_m \times \{0\}) \cup (\{0, 1\} \times \{1\}),$$
   and $(1, 1) \in \tilde{\delta}(S, u_m v_n) \iff (m-2, n-2) \in S$.

4. **Effect of $t = a^{m-2} d^{n-2}$:** Both $a$ and $d$ preserve column $0$, so elements in $\mathbb{Z}_m \times \{0\}$ stay in column $0$ throughout $t$ (never hitting $q_F$ and never spawning). For $\{0, 1\} \times \{1\}$:
   - $a^{m-2}$ maps $\{0, 1\} \times \{1\}$ into $\{m-2, m-1\} \times \{1\}$; since $n \ge 3$, column $1 \ne n - 1$, so zero spawns occur.
   - Each single letter $d$ applies $\rho_n$, sending $1 \mapsto 2 \mapsto \cdots \mapsto n-1$ over $n-2$ steps while fixing rows. Thus $(m-2, 1)$ stays in row $m-2 < m-1$ (never hitting $q_F$), whereas $(m-1, 1)$ traverses $(m-1, 1), \ldots, (m-1, n-2)$ and reaches $(m-1, n-1) = q_F$ on the final letter.

Therefore $q_F \in \tilde{\delta}(S, z_q) \iff q \in S$ for all $S \subseteq Q$.

Now take any two distinct states $S, T \in \mathcal{F}$:
- If one belongs to $\mathcal{F}_1$ (non-accepting) and the other to $\mathcal{F}_0 \cup \mathcal{F}_2$ (accepting), the empty word $\varepsilon$ distinguishes them.
- If $S, T \in \mathcal{F}_1 \cup \mathcal{F}_2$ with $S \triangle T$ containing some $q \in Q \setminus \{q_0\}$, then $z_q$ distinguishes $S$ and $T$ (since $q_F \in \tilde{\delta}(X, z_q) \iff q \in X$, and $\tilde{\delta}(X, z_q)$ is accepting iff $q_F \in \tilde{\delta}(X, z_q)$ because $s_0$ is unreachable after any nonempty word).
- If $S, T \in \mathcal{F}_1 \cup \mathcal{F}_2$ and $S \triangle T = \{q_0\}$: then $q_F \in S \iff q_F \in T$, so both lie in $\mathcal{F}_1$ (since every state in $\mathcal{F}_2$ contains $q_0$). Without loss of generality $S = T \cup \{q_0\}$ with $q_0 \notin T$. Applying $a$ gives $(1, 0) = a(q_0) \in \tilde{\delta}(S, a)$, whereas $(1, 0) \notin \tilde{\delta}(T, a)$ (since $a$ is a bijection, $q_0 \notin T$, and any spawn lands at $(0, 0) \ne (1, 0)$). As $(1, 0) \ne q_0$, the word $a z_{(1, 0)}$ distinguishes $S$ and $T$.
- If $S = \{s_0, q_0\} \in \mathcal{F}_0$ and $T \in \mathcal{F}_2$: applying $a$ gives $\tilde{\delta}(S, a) = \{(1, 0)\}$, while $a(q_F) = (0, n-1) \in \tilde{\delta}(T, a)$. Since $(0, n-1) \notin \{(0, 0), (1, 0)\}$, the word $a z_{(0, n-1)}$ distinguishes $S$ and $T$.

Hence all states in $\mathcal{F}$ are pairwise distinguishable. $\square$

---

## 4. Reachability

**Lemma 3.** *Every state in $\mathcal{F}$ is reachable from $S_{\mathrm{init}} = \{s_0, q_0\}$ in $\mathcal{M}_{m,n}$.*

We prove this in four steps.

### Step 4.1: Row/column permutations, singletons, and $Q$

- **Rule (R):** If $S \in \mathcal{F}_1$ has column $n-1$ empty, then for every $\sigma \in S_m$, the state $(\sigma \times \mathrm{id})(S)$ is reachable from $S$ via $\{a, b\}^*$. Indeed, on subsets avoiding column $n-1$, $a$ acts as $(0, \ldots, m-1) \times \mathrm{id}$ and $b$ acts as $(0, 1) \times \mathrm{id}$ (never hitting $q_F$), and $(0, \ldots, m-1)$ together with $(0, 1)$ generates $S_m$.
- **Rule (C):** If $S \in \mathcal{F}_1$ has row $m-1$ empty, then for every $\pi \in S_n$, the state $(\mathrm{id} \times \pi)(S)$ is reachable from $S$ via $\{c, d\}^*$. Indeed, on subsets avoiding row $m-1$, $d$ acts as $\mathrm{id} \times (1, \ldots, n-1)$ and $c$ acts as $\mathrm{id} \times (0, 1)$ (never hitting $q_F$), and $(1, \ldots, n-1)$ together with $(0, 1)$ generates $S_n$.

For singletons: $\tilde{\delta}(S_{\mathrm{init}}, a) = \{(1, 0)\}$. For any $\{(i, j)\} \in \mathcal{F}_1$:
- If $j \ne n-1$: apply Rule (C) (since $1 < m-1$, row $m-1$ is empty) to reach $\{(1, j)\}$, then apply $a^{(i-1) \bmod m}$ (column $j \ne n-1$, no spawns) to reach $\{(i, j)\}$.
- If $j = n-1$ (so $i \le m-2$): apply $a^{(i-1) \bmod m}$ in column $0$ to reach $\{(i, 0)\}$, then apply Rule (C) (since $i < m-1$, row $m-1$ is empty) to reach $\{(i, n-1)\}$.

Also, once every state of size $mn - 1$ is reachable, $Q \setminus \{(m-1, 0)\} \in \mathcal{F}_2$ yields $\tilde{\delta}(Q \setminus \{(m-1, 0)\}, a) = Q$ (since $a$ is a bijection with $a(m-1, 0) = (0, 0)$, and since $(m-2, n-1) \ne (m-1, 0)$ we have $a(m-2, n-1) = (m-1, n-1) = q_F$ in the image, so $\mathrm{cl}$ adds $(0, 0)$).

### Step 4.2: Single-row and single-column subsets

- **Single-row $\{i\} \times C$** ($\emptyset \ne C \subseteq \mathbb{Z}_n$, $\{i\} \times C \in \mathcal{F}_1$): We first prove $\{0\} \times C$ is reachable by induction on $|C|$. The base $|C| = 1$ is Step 4.1. For $2 \le |C| \le n$, take a reachable $\{0\} \times C'$ with $|C'| = |C| - 1$. Pick $C'' \subseteq \mathbb{Z}_n$ of size $|C| - 1$ with $n-1 \in C''$ and $0 \notin C''$, and reach $\{0\} \times C''$ by Rule (C) (row $m-1$ empty). Apply $a^{m-1}$: steps $1, \ldots, m-2$ stay in rows $1, \ldots, m-2$ (no spawns), and step $m-1$ lands at $\{m-1\} \times C''$, hitting $q_F$ and spawning $q_0$, giving $(\{m-1\} \times C'') \cup \{(0, 0)\}$. Apply $c$: this gives $\{0\} \times ((0, 1)(C'') \cup \{1\})$. Since $0 \notin C''$, we have $1 \notin (0, 1)(C'')$, so this set has size $|C|$ and avoids row $m-1$. By Rule (C), reach $\{0\} \times C$. Finally, for $i \ge 1$, apply $a^i$ to $\{0\} \times C$: if $i \le m-2$, rows stay in $\{0, \ldots, m-2\}$; if $i = m-1$, then $n-1 \notin C$ (since $\{m-1\} \times C \in \mathcal{F}_1$), so column $n-1$ is empty. No spawns occur in either case, giving $\{i\} \times C$.

- **Single-column $R \times \{j\}$** ($\emptyset \ne R \subseteq \mathbb{Z}_m$, $R \times \{j\} \in \mathcal{F}_1$): We first prove $R \times \{0\}$ is reachable by induction on $|R|$. The base $|R| = 1$ is Step 4.1. For $2 \le |R| \le m$, take a reachable $R' \times \{0\}$ with $|R'| = |R| - 1$. Pick $R'' \subseteq \mathbb{Z}_m$ of size $|R| - 1$ with $m-1 \in R''$ and $0 \notin R''$, and put $R''' = \rho_m^{-(n-1)}(R'')$ (still $|R'''| = |R| - 1$ and $0 \notin R'''$, as $\rho_m$ fixes $0$). By Rule (R) (column $n-1$ empty), reach $R''' \times \{0\}$. Apply $e^{n-1}$: steps $1, \ldots, n-2$ stay in columns $1, \ldots, n-2$ (no spawns), and step $n-1$ lands at $\rho_m^{n-1}(R''') \times \{n-1\} = R'' \times \{n-1\}$, hitting $q_F$ and spawning $q_0$, giving $(R'' \times \{n-1\}) \cup \{(0, 0)\}$. Apply $b$: this gives $((0, 1)(R'') \cup \{1\}) \times \{0\}$. Since $0 \notin R''$, we have $1 \notin (0, 1)(R'')$, so this set has size $|R|$ and avoids column $n-1$. By Rule (R), reach $R \times \{0\}$. Finally, for $j \ge 1$, apply $e^j$ to $\rho_m^{-j}(R) \times \{0\}$: steps $1, \ldots, j-1$ stay in columns $1, \ldots, n-2$, and step $j$ lands at $R \times \{j\} \in \mathcal{F}_1$ (so no spawn occurs on step $j$ either).

### Step 4.3: Induction on $|T|$ — seed families

We prove by induction on $k = |T|$ ($1 \le k \le mn$) that every $T \in \mathcal{F}_1 \cup \mathcal{F}_2$ of size $k$ is reachable. The base case $k = 1$ is Step 4.1, and $k = mn$ ($T = Q$) follows from $k = mn - 1$ by Step 4.1.

Fix $2 \le k \le mn - 1$ and assume every state in $\mathcal{F}_1 \cup \mathcal{F}_2$ of size $k - 1$ is reachable. We exhibit three reachable seed families of size $k$:
- **Seed ($d$):** Any $T \in \mathcal{F}_2$ for which there exists $j \in \{1, \ldots, n-1\}$ with $(m-1, j) \notin T$. Since $(m-1, n-1) \in T$, walking backward along $\rho_n^{-1}$ from $j$ yields $j_1 \in \{1, \ldots, n-1\}$ with $(m-1, j_1) \in T$ and $(m-1, \rho_n(j_1)) \notin T$. Set $r = n - 1 - j_1 \in \{0, \ldots, n-2\}$ and $T_0 = d^r(T)$ (with $d^0 = \mathrm{id}$). Since $d$ fixes $q_0$ and $\rho_n^r(j_1) = n-1$, we have $q_0, q_F \in T_0$ and $(m-1, 1) = d^r(m-1, \rho_n(j_1)) \notin T_0$. Hence $S = d^{-1}(T_0 \setminus \{q_0\})$ has size $k - 1$ and $q_F \notin S$ (since $d(q_F) = (m-1, 1) \notin T_0$), so $S \in \mathcal{F}_1$ is reachable by the inductive hypothesis. Because $q_F \in T_0 \setminus \{q_0\}$, we have $\tilde{\delta}(S, d) = \mathrm{cl}(T_0 \setminus \{q_0\}) = T_0$. Finally, applying $d^{j_1}$ (or $\varepsilon$ if $j_1 = n - 1$, where $T_0 = T$) preserves $q_0$ at every step (as $d(q_0) = q_0$) and yields $\tilde{\delta}(T_0, d^{j_1}) = d^{n-1}(T) = T$.
- **Seed ($e$):** Any $T \in \mathcal{F}_2$ with $(1, 0) \notin T$. Then $S = e^{-1}(T \setminus \{q_0\})$ has size $k - 1$ and $q_F \notin S$ (since $e(q_F) = (1, 0) \notin T$), so $S \in \mathcal{F}_1$ is reachable and $\tilde{\delta}(S, e) = \mathrm{cl}(T \setminus \{q_0\}) = T$.
- **Seed ($a$):** Any $T \in \mathcal{F}_2$ with $(0, n-1) \notin T$. Then $S = a^{-1}(T \setminus \{q_0\})$ has size $k - 1$ and $q_F \notin S$ (since $a(q_F) = (0, n-1) \notin T$), so $S \in \mathcal{F}_1$ is reachable and $\tilde{\delta}(S, a) = \mathrm{cl}(T \setminus \{q_0\}) = T$.

### Step 4.4: Backward-closure contradiction

Let $\mathcal{B}_k$ denote the set of all states in $\mathcal{F}_1 \cup \mathcal{F}_2$ of size $k$ that are **not** reachable from $S_{\mathrm{init}}$. By Step 4.2, every $T \in \mathcal{B}_k$ occupies **at least $2$ rows and at least $2$ columns**. By Step 4.3, $\mathcal{B}_k$ is disjoint from Seeds ($a$), ($d$), and ($e$).

For any $T \in \mathcal{B}_k$ and any bijection $x \in \{a, d, e\}$: if $x^{-1}(T) \in \mathcal{F}_1 \cup \mathcal{F}_2$, then $\tilde{\delta}(x^{-1}(T), x) = T$ (since $q_F \in T \implies q_0 \in T$), so necessarily $x^{-1}(T) \in \mathcal{B}_k$.

**Claim 4.4.1.** $\mathcal{B}_k \cap \mathcal{F}_2 = \emptyset$.

*Proof.* Suppose $T \in \mathcal{B}_k \cap \mathcal{F}_2$. Since $T$ avoids Seeds ($d$), ($e$), and ($a$), we have $(m-1, j) \in T$ for all $j \in \{1, \ldots, n-1\}$, $(1, 0) \in T$, and $(0, n-1) \in T$. Thus $a^{-1}(T)$ contains $a^{-1}(1, 0) = q_0$ and $a^{-1}(0, n-1) = q_F$, so $a^{-1}(T) \in \mathcal{B}_k \cap \mathcal{F}_2$. By induction, $a^{-s}(T) \in \mathcal{B}_k \cap \mathcal{F}_2$ (and hence $a^s(T) \in \mathcal{B}_k \cap \mathcal{F}_2$) for every $s \in \mathbb{Z}_m$. For any $i \in \mathbb{Z}_m$: $(1, 0) \in a^{(1-i) \bmod m}(T)$ gives $(i, 0) \in T$, and $(m-1, j) \in a^{(m-1-i) \bmod m}(T)$ gives $(i, j) \in T$ for all $j \in \{1, \ldots, n-1\}$. Thus $T = Q$, contradicting $k \le mn - 1$. $\square$

**Claim 4.4.2.** $\mathcal{B}_k = \emptyset$.

*Proof.* By Claim 4.4.1, $\mathcal{B}_k \subseteq \mathcal{F}_1$ (so $q_F \notin T$ for all $T \in \mathcal{B}_k$), and for no $T \in \mathcal{B}_k$ and $x \in \{a, d, e\}$ can we have $x^{-1}(T) \in \mathcal{F}_2$. This yields three backward-closure laws for all $T \in \mathcal{B}_k$:
- **(A):** $(0, n-1) \notin T \implies a^{-1}(T) \in \mathcal{B}_k$; never both $(0, n-1) \in T$ and $(1, 0) \in T$.
- **(D):** $(m-1, 1) \notin T \implies d^{-1}(T) \in \mathcal{B}_k$; never both $(m-1, 1) \in T$ and $(0, 0) \in T$.
- **(E):** $(1, 0) \notin T \implies e^{-1}(T) \in \mathcal{B}_k$; never both $(1, 0) \in T$ and $(0, 1) \in T$.

From these follow two immediate consequences for all $T \in \mathcal{B}_k$:
- **($\star$):** If $(0, 0) \in T$, then by (D) repeatedly (as $d^{-1}$ fixes $q_0$), $d^{-s}(T) \in \mathcal{B}_k$ for all $s \in \mathbb{Z}_{n-1}$; since $q_F \notin d^{-s}(T)$, we get $(m-1, j) \notin T$ for all $j \in \{1, \ldots, n-1\}$.
- **($\star\star$):** If $(1, 0) \in T$, then by (A), $(0, n-1) \notin T$ and $a^{-1}(T) \in \mathcal{B}_k$ contains $(0, 0)$. Applying ($\star$) to $a^{-1}(T)$ gives $(0, j) \notin T$ for all $j \in \{1, \ldots, n-1\}$. Contrapositively, whenever $(0, c) \in T$ for some $c \in \{1, \ldots, n-1\}$, we have $(1, 0) \notin T$, so (E) forces $e^{-1}(T) \in \mathcal{B}_k$.

Moreover, Rules (R) and (C) give backward closure on boundary-empty states:
- **(R$'$):** If $T \in \mathcal{B}_k$ has column $n-1$ empty, then $(\sigma \times \mathrm{id})(T) \in \mathcal{B}_k$ for all $\sigma \in S_m$ (since $a^{-1}(T)$ and $((0, 1) \times \mathrm{id})(T)$ lie in $\mathcal{F}_1$ with column $n-1$ empty, map to $T$ under $a$ and $b$ respectively, and $(0, \ldots, m-1)^{-1}, (0, 1)$ generate $S_m$).
- **(C$'$):** If $T \in \mathcal{B}_k$ has row $m-1$ empty, then $(\mathrm{id} \times \pi)(T) \in \mathcal{B}_k$ for all $\pi \in S_n$ (since $d^{-1}(T)$ and $(\mathrm{id} \times (0, 1))(T)$ lie in $\mathcal{F}_1$ with row $m-1$ empty, map to $T$ under $d$ and $c$ respectively, and $(1, \ldots, n-1)^{-1}, (0, 1)$ generate $S_n$).

Assume for contradiction that $\mathcal{B}_k \ne \emptyset$. We proceed in five short steps:

1. **There exists $T \in \mathcal{B}_k$ with $(0, 0) \in T$.**
   Pick any $T_0 \in \mathcal{B}_k$. While column $0$ is empty, apply $e^{-1}$ (legal by (E)); since $e^{-1}$ shifts columns cyclically by $-1 \bmod n$, this reaches $T_1 \in \mathcal{B}_k$ containing some $(i, 0)$. Now apply $a^{-1}$ repeatedly: either we reach a state containing $(0, 0)$ (done), or we stop at some $T_2 \in \mathcal{B}_k$ with $(0, n-1) \in T_2$ and $(0, 0) \notin T_2$. In the latter case, by (A), $(1, 0) \notin T_2$; apply $e^{-1}$ repeatedly (at most $n-1$ steps) while tracking $(0, n-1)$ along $(0, n-1) \mapsto (0, n-2) \mapsto \cdots \mapsto (0, 0)$. Either $(1, 0)$ never appears and we reach $(0, 0)$ (done), or at some first step we reach $T_3 \in \mathcal{B}_k$ with $(1, 0) \in T_3$, and (A) yields $a^{-1}(T_3) \in \mathcal{B}_k$ containing $(0, 0)$ (done).

2. **L-killer: No $T \in \mathcal{B}_k$ contains $\{(0, 0), (0, c), (r, 0)\}$ for any $c \in \{1, \ldots, n-1\}$ and $r \in \{1, \ldots, m-1\}$.**
   Induct strongly on $r$. For $r = 1$, $(1, 0), (0, c) \in T$ directly contradicts ($\star\star$).
   - If $2 \le r \le n-1$: apply $d^{-((c-r) \bmod (n-1))}$ (legal by ($\star$)) to obtain $U \in \mathcal{B}_k$ containing $(0, 0), (0, r), (r, 0)$. Apply $e^{-1}$ exactly $r$ times: before step $t$ ($1 \le t \le r$), the image of $(0, r)$ is $(0, r - t + 1)$ with $r - t + 1 \in \{1, \ldots, r\} \subseteq \{1, \ldots, n-1\}$, so ($\star\star$) forces $e^{-1}$. After $r$ steps, $(0, r) \mapsto (0, 0)$, $(0, 0) \mapsto (0, n-r)$, and $(r, 0) \mapsto (m-1, n-r)$ (steps $1, \ldots, r-1$ move row $r \to r-1 \to \cdots \to 1$, and step $r$ sends row $1 \mapsto m-1$). Since $1 \le n - r \le n - 2$, this contradicts ($\star$).
   - If $r \ge n$: apply $d^{-(c-1)}$ (legal by ($\star$)) to obtain $U \in \mathcal{B}_k$ containing $(0, 0), (0, 1), (r, 0)$. Apply $e^{-1}$ (forced by ($\star\star$) via $(0, 1)$) to get $\{(0, n-1), (0, 0), (r-1, n-1)\} \subseteq U_1 \in \mathcal{B}_k$ (as $r \ge n \ge 3$). Apply $d^{-1}$ (legal by ($\star$)) to get $\{(0, n-2), (0, 0), (r-1, n-2)\} \subseteq U_2 \in \mathcal{B}_k$. Apply $e^{-1}$ exactly $n - 2$ times: before step $t$ ($1 \le t \le n-2$), the image of $(0, n-2)$ is $(0, n - 1 - t) \in \{1, \ldots, n-2\}$, so ($\star\star$) forces $e^{-1}$. For every $1 \le t \le n-2$, the row of $(r-1, n-2)$ before step $t$ is $r - t \ge n - (n - 2) = 2$, so $\rho_m^{-1}$ simply subtracts $1$. After $n - 2$ steps we obtain $\{(0, 0), (0, 2), (r - n + 1, 0)\} \subseteq U_3 \in \mathcal{B}_k$. Since $n \ge 3$, we have $2 \in \{1, \ldots, n-1\}$ and $1 \le r - n + 1 < r$, contradicting the strong inductive hypothesis.

   *Corollary:* No $T \in \mathcal{B}_k$ contains $\{(0, 0), (1, 0), (1, j)\}$ for any $j \in \{1, \ldots, n-1\}$ (otherwise by (A), since $(1, 0) \in T$ implies $(0, n-1) \notin T$, we have $a^{-1}(T) \in \mathcal{B}_k$ containing $\{(m-1, 0), (0, 0), (0, j)\}$, contradicting the L-killer).

3. **No $T \in \mathcal{B}_k$ has row $m-1$ empty.**
   Suppose some $T \in \mathcal{B}_k$ has row $m-1$ empty. While row $0$ is empty, apply $a^{-1}$ (legal by (A) and keeping row $m-1$ empty) until row $0$ is nonempty. Then while row $1$ is empty, apply $e^{-1}$ (legal by (E), keeping row $0$ nonempty since $e^{-1}$ fixes row $0$, and keeping row $m-1$ empty since row $1$ was empty); this terminates because $T$ occupies $\ge 2$ rows and $e^{-1}$ shifts $\{1, \ldots, m-1\}$ cyclically by $-1$. Thus the family $\mathcal{E}$ of states $T \in \mathcal{B}_k$ with row $m-1$ empty, row $0$ nonempty, and row $1$ nonempty is nonempty.

   If some $T \in \mathcal{E}$ contains $(0, j_1)$ and $(1, j_2)$ with $j_1 \ne j_2$, then by (C$'$) with $\pi(j_1) = n-1$ and $\pi(j_2) = 0$, $(\mathrm{id} \times \pi)(T) \in \mathcal{B}_k$ contains $(0, n-1)$ and $(1, 0)$, contradicting (A). Hence for every $T \in \mathcal{E}$, there is a unique $j_0(T) \in \mathbb{Z}_n$ such that row $0$ is $\{(0, j_0(T))\}$ and row $1$ is $\{(1, j_0(T))\}$. Since every $T \in \mathcal{E}$ occupies $\ge 2$ columns and has row $m-1$ empty, we have $m \ge 4$, and
   $$r(T) = \min \{i \in \{2, \ldots, m-2\} : \exists j \ne j_0(T),\; (i, j) \in T\}$$
   is well-defined. Choose $T \in \mathcal{E}$ minimizing $r = r(T)$, and write $j_0 = j_0(T)$.
   - **If row $r-1$ of $T$ is nonempty** (so row $r-1$ is $\{(r-1, j_0)\}$, and rows $0, \ldots, r-2$ lie in column $j_0$):
     - If $(r, j_0) \in T$: pick $(r, j_3) \in T$ with $j_3 \ne j_0$. By (C$'$) take $\pi$ with $\pi(j_0) = 0, \pi(j_3) = 1$, and apply $a^{-(r-1)}$ (legal by (A) since rows $0, \ldots, r-2$ lie in column $0 \ne n-1$). The result lies in $\mathcal{B}_k$ and contains $(0, 0), (1, 0), (1, 1)$, contradicting the L-killer Corollary.
     - If row $r$ of $T$ is the singleton $\{(r, j_3)\}$ ($j_3 \ne j_0$): by (C$'$) take $\pi$ with $\pi(j_0) = 1, \pi(j_3) = 2$ (valid as $n \ge 3$), and apply $a^{-(r-1)}$ (legal as rows $0, \ldots, r-2$ lie in column $1 \ne n-1$). The result lies in $\mathcal{B}_k$, contains $(0, 1)$, and has row $1$ equal to $\{(1, 2)\}$ (so $(1, 0)$ is absent). Applying $e^{-1}$ (forced by ($\star\star$)) yields $(0, 0)$ and $(m-1, 1)$, contradicting ($\star$).
     - If $(r, j_0) \notin T$ and row $r$ contains some $(r, j_3)$ with $j_3 \ne j_0$ (and $|\text{row } r| \ge 2$): by (C$'$) take $\pi$ with $\pi(j_0) = 1, \pi(j_3) = 0$, and apply $a^{-(r-1)}$ (legal as rows $0, \ldots, r-2$ lie in column $1 \ne n-1$). The result lies in $\mathcal{B}_k$ and contains $(0, 1)$ and $(1, 0)$, contradicting (E).
   - **If row $r-1$ of $T$ is empty:** Then $r \ge 3$ (as row $1$ is nonempty). Let $s = \min \{i \in \{2, \ldots, r-1\} : \text{row } i \text{ of } T \text{ is empty}\}$. Then rows $0, \ldots, s-1$ are all singletons $\{(i, j_0)\}$, row $s$ is empty, and row $r$ contains some $(r, j_3)$ with $j_3 \ne j_0$. By (C$'$) take $\pi$ with $\pi(j_0) = 0$ (sending $j_3$ to some $j_3' \in \{1, \ldots, n-1\}$), and apply $a^{-(s-1)}$ (legal as rows $0, \ldots, s-2$ lie in column $0 \ne n-1$) to obtain $S \in \mathcal{B}_k$ with row $0 = \{(0, 0)\}$, row $1$ empty, and $(r - s + 1, j_3') \in S$ ($2 \le r - s + 1 \le r - 1$). Apply $e^{-1}$ (legal by (E) as row $1$ is empty) to obtain $T' \in \mathcal{B}_k$ with row $m-1$ empty, row $0 = \{(0, n-1)\}$, and $(r - s, j_3' - 1) \in T'$ ($1 \le r - s \le r - 2 < r$, with $j_3' - 1 \in \{0, \ldots, n-2\}$ so $j_3' - 1 \ne n-1$). While row $1$ is empty, apply $e^{-1}$ repeatedly (legal by (E), keeping row $m-1$ empty, fixing row $0$ as a singleton, shifting row $0$'s unique column and the column of the tracked element both by $-1 \bmod n$ so they remain distinct, and lowering the tracked element's row by $1$ — valid since before each step row $1$ is empty, so the tracked row is $\ge 2$). This terminates (as the tracked row drops by $1$ per step) at a state $T'' \in \mathcal{E}$ with row $0 = \{(0, c'')\}$ and a tracked element $(i'', j'') \in T''$ satisfying $1 \le i'' \le r - s < r$ and $j'' \ne c''$. If $i'' = 1$ (in particular whenever $s = r - 1$), then $(0, c''), (1, j'') \in T'' \in \mathcal{E}$ with $c'' \ne j''$, directly contradicting the previous paragraph (via (C$'$) and (A)). Otherwise $2 \le i'' \le r - s < r$, so $r(T'') \le i'' \le r - s < r$, contradicting minimality of $r$.

   Hence no $T \in \mathcal{B}_k$ has row $m-1$ empty.

4. **Golden Fact ($\diamond$):** *For every $T \in \mathcal{B}_k$, if $(0, 0) \in T$ then row $m-1$ of $T$ is $\{(m-1, 0)\}$ and row $0$ of $T$ is $\{(0, 0)\}$.*
   Indeed, by ($\star$), row $m-1$ of $T$ contains no element of columns $\{1, \ldots, n-1\}$; by Step 3, row $m-1$ is nonempty, so row $m-1$ is $\{(m-1, 0)\}$. Then by the L-killer (with $(0, 0)$ and $(m-1, 0)$), row $0$ contains no element of columns $\{1, \ldots, n-1\}$, so row $0$ is $\{(0, 0)\}$.

5. **Final contradiction (for all $m, n \ge 3$):**
   By Step 1, pick $T \in \mathcal{B}_k$ with $(0, 0) \in T$. By ($\diamond$), row $0$ is $\{(0, 0)\}$ and row $m-1$ is $\{(m-1, 0)\}$. Since $T$ occupies $\ge 2$ columns, the index
   $$r = \min \{i \in \{1, \ldots, m-2\} : \exists j \in \{1, \ldots, n-1\},\; (i, j) \in T\}$$
   exists. Apply $a^{-r}$ to $T$ (legal by (A) at every step since rows $0, \ldots, r-1$ contain no element of columns $\{1, \ldots, n-1\}$) to obtain $U = a^{-r}(T) \in \mathcal{B}_k$ with $(0, c) \in U$ for some $c \in \{1, \ldots, n-1\}$. Note that row $m-1$ of $U$ is the shift of row $r-1$ of $T$, which has no element in columns $\{1, \ldots, n-1\}$; by Step 3, row $m-1$ of $U$ is $\{(m-1, 0)\}$.
   - **If $r = m - 2$** (which covers all $m = 3$, since then $r = 1 = m - 2$): row $1$ of $U$ is the shift of row $m-1$ of $T$, so $(1, 0) \in U$. Together with $(0, c) \in U$, this contradicts ($\star\star$).
   - **If $r \le m - 3$** (so $m \ge 4$): since row $m-1$ of $U$ is $\{(m-1, 0)\}$, apply $d^{-(c-1)}$ (legal by (D) repeatedly) to obtain $U_1 \in \mathcal{B}_k$ with $(0, 1) \in U_1$. By ($\star\star$), $(1, 0) \notin U_1$, so $W_1 = e^{-1}(U_1) \in \mathcal{B}_k$ contains $e^{-1}(0, 1) = (0, 0)$. By ($\diamond$) applied to $W_1$, row $m-1$ of $W_1$ is $\{(m-1, 0)\}$. Since $e$ sends $(m-1, 0) \mapsto (1, 1)$ and sends $\{(m-1, j) : 1 \le j \le n-1\}$ onto $\{(1, j) : j \ne 1\}$, pulling back by $e$ shows row $1$ of $U_1$ is $\{(1, 1)\}$, and pulling back by $d^{c-1}$ shows row $1$ of $U$ is $\{(1, c)\}$. Also, applying ($\diamond$) to $W_1$ gives row $0$ of $W_1$ equal to $\{(0, 0)\}$, so pulling back by $d^{c-1} \circ e$ shows row $0$ of $U$ is $\{(0, c)\}$.

     Pulling back from $U = a^{-r}(T)$ to $T$ gives:
     - row $r-1$ of $T$ is $\{(r-1, 0)\}$,
     - row $r$ of $T$ is $\{(r, c)\}$,
     - row $r+1$ of $T$ is $\{(r+1, c)\}$ (valid since $r + 1 \le m - 2$).

     Now set $V = a^{-(r-1)}(T) \in \mathcal{B}_k$ (legal by (A) since rows $0, \ldots, r-2$ of $T$ contain no element of columns $\{1, \ldots, n-1\}$; for $r = 1$, $V = T$). Then row $0$ of $V$ is $\{(0, 0)\}$, row $1$ of $V$ is $\{(1, c)\}$, and row $2$ of $V$ is $\{(2, c)\}$. Apply $d^{-(c-1)}$ (legal by ($\star$)) to obtain $V' \in \mathcal{B}_k$ with row $0 = \{(0, 0)\}$, row $1 = \{(1, 1)\}$, and row $2 = \{(2, 1)\}$. Since $(1, 0) \notin V'$, law (E) gives $e^{-1}(V') \in \mathcal{B}_k$, which contains $e^{-1}(0, 0) = (0, n-1)$ and $e^{-1}(2, 1) = (1, 0)$ (since $m \ge 4 \implies \rho_m^{-1}(2) = 1$), contradicting (A).

Hence $\mathcal{B}_k = \emptyset$ for every $2 \le k \le mn - 1$. $\square$

*(Remark: Rule (R$'$) was not even needed in Step 5 — Rules (A), (D), (E), and (C$'$) alone close every $m, n \ge 3$!)*

This completes the induction on $k$ and proves Lemma 3. $\square$

---

## 5. Main Theorems

**Theorem 1 (Conjecture `\ref{con:int}`, `star7.tex` L933–938).** *For all integers $m, n \ge 3$, with $K_m = U_m(a,b,c,d,e)$ and $L_n = U_n(e,c,b,a,d)$, the state complexity of $(K_m \cap L_n)^*$ is exactly $2^{mn-1} + 2^{mn-2}$.*

*Proof.* By Lemmas 1, 2, and 3, the minimal complete DFA for $(K_m \cap L_n)^*$ is $\mathcal{M}_{m,n}$ restricted to $\mathcal{F}$, which has exactly $|\mathcal{F}| = 2^{mn-1} + 2^{mn-2}$ states. $\square$

**Corollary 2 (Conjecture `star7.tex` L955–959).** *For all integers $m, n \ge 3$, with $K_m = U_m(a,b,c,d,e)$ and $L_n = \overline{U_n(e,c,b,a,d)}$, the state complexity of $(K_m \setminus L_n)^*$ is exactly $2^{mn-1} + 2^{mn-2}$.*

*Proof.* Since $K_m \setminus L_n = K_m \setminus \overline{U_n(e,c,b,a,d)} = K_m \cap U_n(e,c,b,a,d)$, we have $(K_m \setminus L_n)^* = (K_m \cap U_n(e,c,b,a,d))^*$, and the result follows immediately from Theorem 1. (Note that `star7.tex` L957 prints $(K_m \cap L_n)^*$ as a literal typo for $(K_m \setminus L_n)^*$, as shown by the conjecture heading `\begin{conj}[$(K_m\setminus L_n)^*$]` on L955 and the preceding sentence L953 referencing L950's identity $(K \setminus \overline{L})^* = (K \cap L)^*$.) $\square$

*(Scope note: This proof does not address the separate open question regarding $(K \oplus L)^*$ on `star7.tex` L962.)*

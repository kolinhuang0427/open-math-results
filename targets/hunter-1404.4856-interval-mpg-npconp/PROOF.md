# Proof: Interval Mean-Payoff Games Are in $\mathsf{NP} \cap \mathsf{coNP}$

**Target:** Paul Hunter & Jean-François Raskin, *"Quantitative games with interval objectives"*, *FSTTCS 2014*, *LIPIcs* **29**:365–377 (`doi:10.4230/LIPIcs.FSTTCS.2014.365`, `CC-BY 3.0`, `arXiv:1404.4856v1`), Section 4, Conjecture 1 (p. 371).

**Theorem.** *Given a finite game graph $G = (V, V_\exists, E, w, q_0)$ with integer weights $w : E \to \mathbb{Z}$ (binary encoded, $W = \max_{e \in E} |w(e)|$) and every vertex having out-degree $\ge 1$, together with a finite union of intervals $I = I_1 \cup \dots \cup I_r \subseteq \mathbb{R}$ with binary-encoded rational endpoints (and possibly $\pm\infty$), deciding whether Eve has a (possibly infinite-memory) strategy ensuring $\underline{MP}(\pi) \in I$ for all consistent plays $\pi$ from $q_0$ is in $\mathsf{NP} \cap \mathsf{coNP}$.*

*(By negating all edge weights and interval endpoints, the same holds for $\overline{MP}(\pi)$.)*

---

## 1. Canonical Representation and Transition Count $c(I)$

Normalize $I$ in polynomial time $O(r \log r)$ into a canonical finite union of pairwise disjoint nonempty intervals (merging adjacent intervals whenever $\sup I_j = \inf I_{j+1}$ and that shared endpoint belongs to $I$). Let $P = \{p_1 < p_2 < \dots < p_d\} \subset \mathbb{Q}$ be the sorted finite endpoints occurring in the canonical form of $I$, with $p_0 = -\infty$ and $p_{d+1} = +\infty$. Define the indicator vector $(s_0, s_1, \dots, s_{2d}) \in \{0, 1\}^{2d+1}$ by:
- $s_{2j} = 1$ iff $(p_j, p_{j+1}) \subseteq I$ ($j = 0, \dots, d$),
- $s_{2j-1} = 1$ iff $p_j \in I$ ($j = 1, \dots, d$).

Define the **transition count**:
$$c(I) := |\{i \in \{0, \dots, 2d - 1\} : s_i \neq s_{i+1}\}|.$$

**Lemma 1 (Properties of $c(I)$).**
1. $c(I) = 0 \iff I = \emptyset \text{ or } I = \mathbb{R}$.
2. $c(\mathbb{R} \setminus I) = c(I)$, and $c(I) \le 2r$.
3. If $c(I) \ge 1$ and $s_0 = 0$, then $a := \inf I = p_1 \in \mathbb{Q}$, and $I' := (-\infty, a] \cup I$ satisfies $c(I') = c(I) - 1$ and $s_0(I') = 1$.
4. If $c(I) \ge 1$ and $s_0 = 1$, let $J := \mathbb{R} \setminus I$; then $b := \inf J = p_1 \in \mathbb{Q}$, and $I_{\mathrm{tail}} := \mathbb{R} \setminus ((-\infty, b] \cup J) = I \setminus (-\infty, b]$ satisfies $c(I_{\mathrm{tail}}) = c(I) - 1$ and $s_0(I_{\mathrm{tail}}) = 0$.

*Proof.* (1) $c(I) = 0$ iff all $s_i$ are equal. (2) Complement flips every $s_i$; each of the $r$ canonical intervals contributes at most $2$ finite endpoints, and each finite endpoint creates at most $2$ transitions (specifically, a singleton $\{p\}$ contributes $2$, a gap $\{p\}$ between two open intervals contributes $2$, and any other endpoint contributes $1$). In general, each finite endpoint $p_j$ is an endpoint of at most two intervals in $I$ and contributes at most $1$ transition per incident interval endpoint (if $p_j$ creates $2$ transitions, then either $s_{2j-2}=s_{2j}=1, s_{2j-1}=0$ so two intervals touch $p_j$, or $s_{2j-2}=s_{2j}=0, s_{2j-1}=1$ so $\{p_j\}$ is a singleton interval counting both its left and right endpoint). Hence $c(I) \le 2r$. (3) Since $s_0 = 0$ and $c(I) \ge 1$, the first transition occurs at $p_1 = \inf I$: if $s_1 = 1$, then $(s_0, s_1) = (0, 1)$ becomes $(1, 1)$ in $I'$, removing the transition at $i = 0$ and preserving all $i \ge 1$; if $s_1 = 0$, then $s_2 = 1$ (by minimality of $p_1$), so $(s_0, s_1, s_2) = (0, 0, 1)$ becomes $(1, 1, 1)$ in $I'$, removing the transition at $i = 1$ and preserving all $i \ge 2$. In both cases $s_0(I') = 1$ and $c(I') = c(I) - 1$. (4) Apply (2) and (3) to $J = \mathbb{R} \setminus I$, noting $\mathbb{R} \setminus ((-\infty, b] \cup (\mathbb{R} \setminus I)) = I \setminus (-\infty, b]$. $\square$

---

## 2. Two-Sink Interval Games and Threshold Building Block

For a game graph $G = (V, V_\exists, E, w)$ (every vertex having out-degree $\ge 1$) and a **partition** $V = U \sqcup T_E \sqcup T_A$ into active vertices $U$, Eve-win sink $T_E$, and Adam-win sink $T_A$, define the **subgame** $(U, I, T_E, T_A)$:
- Play starts at a vertex in $U$ and stops immediately if it enters $T_E$ (win for Eve) or $T_A$ (win for Adam);
- Otherwise the play stays forever in $U$ and Eve wins iff $\underline{MP}(\pi) \in I$.

We write **$(U, I, T_E)$** as shorthand for **$(U, I, T_E, V \setminus (U \cup T_E))$** (so leaving $U \cup T_E$ enters $T_A = V \setminus (U \cup T_E)$ and immediately loses for Eve). Note that a subset $U \subseteq V$ satisfies **$(U, T_E)$-closure** iff for every $u \in U$:
- if $u \in V \setminus V_\exists$ (Adam): every outgoing edge $(u, v) \in E$ satisfies $v \in U \cup T_E$;
- if $u \in V_\exists$ (Eve): at least one outgoing edge $(u, v) \in E$ satisfies $v \in U \cup T_E$.

For a threshold constraint $(\sim, \nu)$ with $\sim \in \{\ge, >, \le, <\}$ and $\nu = p/q \in \mathbb{Q}$ ($p \in \mathbb{Z}$, $q \in \mathbb{Z}_{\ge 1}$), let $I_{\sim \nu} = \{x \in \mathbb{R} : x \sim \nu\}$.

**Lemma 2 (Positional characterization & poly-time verification of threshold subgames).**
*Let $U \subseteq V$ and $T_E \subseteq V \setminus U$ be disjoint, with $n = |U| \ge 1$. Eve wins $(U, I_{\sim \nu}, T_E)$ from every vertex in $U$ if and only if there exists a positional strategy $\sigma : U \cap V_\exists \to U \cup T_E$ such that:*
1. *For every $u \in U \cap V_\exists$, $(u, \sigma(u)) \in E$; for every $u \in U \setminus V_\exists$ and $(u, v) \in E$, $v \in U \cup T_E$.*
2. *In the induced directed graph $H_\sigma = (U, E_\sigma)$ (retaining only edges $(u, v)$ with $u, v \in U$ allowed by $\sigma$), every simple cycle $C$ satisfies $w(C)/|C| \sim \nu$.*

*Condition (2) holds if and only if $H_\sigma$ contains no negative-weight cycle under the integer edge costs:*
$$\mathrm{cost}(u, v) := \begin{cases}
q w(u, v) - p & \text{if } \sim \text{ is } \ge,\\
n (q w(u, v) - p) - 1 & \text{if } \sim \text{ is } >,\\
p - q w(u, v) & \text{if } \sim \text{ is } \le,\\
n (p - q w(u, v)) - 1 & \text{if } \sim \text{ is } <,
\end{cases}$$
*and is therefore decidable in deterministic polynomial time (e.g. Bellman–Ford in $O(|U| \cdot |E(U)|)$ integer operations).*

*Proof.* Standard mean-payoff threshold games are positionally determined (Ehrenfeucht–Mycielski 1979; Zwick–Paterson 1996): contract $T_E$ into a single Eve-win sink $v_E$ and $T_A = V \setminus (U \cup T_E)$ into a single Adam-win sink $v_A$, assigning integer self-loop weights $+(W + |p| + 1)$ to $v_E$ and $-(W + |p| + 1)$ to $v_A$ (for $\ge, >$), or swapped ($-(W + |p| + 1)$ to $v_E$ and $+(W + |p| + 1)$ to $v_A$) for $\le, <$. (Since $q \ge 1$, $|p| \ge |p/q| = |\nu|$, so hitting $v_E$ strictly wins and hitting $v_A$ strictly loses.) Any play consistent with $\sigma$ (which keeps all moves in $U \cup T_E$, avoiding $v_A$) either reaches $T_E$ (winning) or stays in $H_\sigma$ forever. Decomposing any finite walk $v_0, \dots, v_m$ in $H_\sigma$ into simple cycles $C_1, \dots, C_k$ plus a simple path of length $\le n - 1$ shows:
- if every simple cycle has $w(C)/|C| \ge \nu$ (resp. $\ge \nu + \frac{1}{q n}$ for strict $>$), then every walk satisfies $w(v_0 \dots v_m) \ge \nu m - n(W + |\nu|)$ (resp. $(\nu + \frac{1}{q n}) m - n(W + |\nu| + \frac{1}{q n})$), so $\underline{MP}(\pi) \ge \nu$ (resp. $\ge \nu + \frac{1}{q n} > \nu$);
- conversely, if some simple cycle $C$ violates $\sim \nu$, then starting from any vertex on $C$ (which lies in $U$), Adam follows $C$ forever and achieves mean payoff $w(C)/|C| \not\sim \nu$, winning against $\sigma$.

For the cost equivalence on any simple cycle $C$ of length $1 \le \ell = |C| \le n$:
- For $\ge$: $\sum_{e \in C} (q w(e) - p) = q w(C) - p \ell \ge 0 \iff w(C)/\ell \ge p/q$.
- For $>$: $\sum_{e \in C} (n(q w(e) - p) - 1) = n(q w(C) - p \ell) - \ell$. Since $q w(C) - p \ell \in \mathbb{Z}$ and $1 \le \ell \le n$: if $q w(C) - p \ell \ge 1$ then $n(q w(C) - p \ell) - \ell \ge n - \ell \ge 0$; if $q w(C) - p \ell \le 0$ then $n(q w(C) - p \ell) - \ell \le -\ell < 0$.
- Cases $\le$ and $<$ follow identically by negating $q w(e) - p$.

Bellman–Ford detects whether $H_\sigma$ has a negative cycle in $O(|U| \cdot |E(U)|)$ integer additions/comparisons on integers of bit-length $O(\log n + \log W + \log q + \log(|p|+1))$, which is strictly polynomial in the input size. $\square$

*(Remark: A graph has no negative cycle iff there exists an integer potential $\phi : U \to \mathbb{Z}$ with $\mathrm{cost}(u, v) + \phi(v) - \phi(u) \ge 0$ for all $(u, v) \in E_\sigma$; Bellman–Ford avoids even putting $\phi$ in the witness.)*

---

## 3. Switching Lemma (Fixing the $a \notin I$ Case of VoR Lemma 4, p. 371)

**Lemma 3 (Strategy combination with sink $T_E$).** *Let $U \subseteq V$ and $T_E \subseteq V \setminus U$ be disjoint, with $n = |U| \ge 1$. Suppose $c(I) \ge 1$ and $s_0(I) = 0$, so $a = \inf I = p/q \in \mathbb{Q}$ ($q \ge 1$) and $I' = (-\infty, a] \cup I$. Set $\succ_1$ to be $\ge$ if $a \in I$ and $>$ if $a \notin I$. If Eve wins both $(U, I_{\succ_1 a}, T_E)$ and $(U, I', T_E)$ from every vertex in $U$, then Eve wins $(U, I, T_E)$ from every vertex in $U$.*

*Proof.* Let $\sigma_1$ be a positional winning strategy for Eve in $(U, I_{\succ_1 a}, T_E)$ (Lemma 2), and for each $u \in U$, let $\tau_u$ be a winning strategy for Eve in $(U, I', T_E)$ starting from $u$.

Choose a rational switching threshold $t \in \mathbb{Q}$ as follows:
- If $a \in I$, set $t := a$ and $\varepsilon := 0$.
- If $a \notin I$, then since $a = \inf I$ and $I$ is canonical, $b := \inf(\mathbb{R} \setminus I') > a$ (with $b = +\infty$ if $I' = \mathbb{R}$, so $(a, b) \subseteq I$). Set $\varepsilon := \frac{1}{q n} > 0$, and set $t := a + \frac{\varepsilon}{2}$ if $b = +\infty$ and $t := \min\!\left(\frac{a + b}{2},\; a + \frac{\varepsilon}{2}\right)$ otherwise ($t \in \mathbb{Q}$). Then $a < t < b$ and $t < a + \varepsilon$.

Note that in **both** cases: (i) every simple cycle $C$ in $H_{\sigma_1}$ satisfies $w(C)/|C| \ge a + \varepsilon \ge t$ (using Lemma 2 for $a \notin I$: $w(C)/|C| > p/q \implies w(C)/|C| \ge p/q + \frac{1}{qn} = a + \varepsilon$); (ii) $[t, \infty) \cap I' \subseteq I$; and (iii) if $a \notin I$, then $t \in (a, b) \subseteq I$, while if $a \in I$, then $t = a \in I$.

Define Eve's combined strategy $\tau$ starting from $v_0 \in U$:
- Maintain a mode $\in \{\mathtt{LOW}, \mathtt{HIGH}\}$ and a running weight sum $S_k = w(\pi[..k])$ ($S_0 = 0$). Initially set mode to $\mathtt{HIGH}$ and run $\tau_{v_0}$.
- At step $k \ge 1$ (having just arrived at $v_k$): if $v_k \in T_E$, stop (Eve wins). Otherwise $v_k \in U$:
  - If currently in $\mathtt{HIGH}$ and $S_k < t k$, switch to $\mathtt{LOW}$ and follow $\sigma_1$.
  - If currently in $\mathtt{LOW}$ and $S_k \ge t k$, switch to $\mathtt{HIGH}$ and restart a **fresh** copy of $\tau_{v_k}$ from $v_k$.
  - Otherwise keep the current mode and strategy.

Let $\pi = v_0 v_1 \cdots$ be any play consistent with $\tau$. If $\pi$ ever enters $T_E$, Eve wins immediately. Otherwise $\pi$ stays inside $U$ forever. First establish a universal lower bound on $S_k$ for all $k \ge 1$, setting $M := W + |t|$:
- Whenever mode is $\mathtt{HIGH}$ at step $k \ge 1$, by definition $S_k \ge t k$.
- Whenever mode switches from $\mathtt{HIGH}$ to $\mathtt{LOW}$ at step $k_0 \ge 1$, we had $S_{k_0 - 1} \ge t(k_0 - 1)$ (note $S_0 = 0 = t \cdot 0$ when $k_0 = 1$), so $S_{k_0} = S_{k_0 - 1} + w(v_{k_0 - 1}, v_{k_0}) \ge t(k_0 - 1) - W = t k_0 - (W + t) \ge t k_0 - M$.
- For any $k \ge k_0$ while remaining in $\mathtt{LOW}$, $\pi[k_0 .. k]$ follows the positional strategy $\sigma_1$ in $H_{\sigma_1}$. Decomposing $\pi[k_0 .. k]$ into simple cycles (each of mean $\ge a + \varepsilon \ge t$) plus a simple path of length $\ell \le n - 1$ (of weight $\ge -\ell W \ge t \ell - n M$) gives $S_k - S_{k_0} \ge t(k - k_0) - n M$, and hence:
  $$S_k \ge t k - (n + 1) M \implies \frac{S_k}{k} \ge t - \frac{(n + 1) M}{k} \qquad \text{for all } k \ge 1.$$
Therefore $\underline{MP}(\pi) \ge t$ in all cases!

Now consider three exhaustive cases for the mode switches of $\pi$:
1. **Infinitely many switches:** Then $S_k < t k$ holds at infinitely many switch steps $k$, so $\underline{MP}(\pi) \le t$. Together with $\underline{MP}(\pi) \ge t$, we get $\underline{MP}(\pi) = t \in I$.
2. **Finitely many switches, ending in $\mathtt{LOW}$ at step $k_0$:** Then $S_k < t k$ for all $k \ge k_0$, so $\underline{MP}(\pi) \le t$. On the other hand, $\pi[k_0 ..]$ follows $\sigma_1$ in $H_{\sigma_1}$ forever, so $\underline{MP}(\pi) \ge a + \varepsilon$. For $a \notin I$, this gives $a + \varepsilon \le \underline{MP}(\pi) \le t < a + \varepsilon$, a contradiction! For $a \in I$ ($\varepsilon = 0, t = a$), this gives $\underline{MP}(\pi) = a \in I$.
3. **Finitely many switches, ending in $\mathtt{HIGH}$ at step $k_0$:** Then $S_k \ge t k$ for all $k \ge k_0$, and the suffix $\pi[k_0 ..]$ is consistent with the fresh strategy $\tau_{v_{k_0}}$ starting at $v_{k_0} \in U$ and never enters $T_E$. Thus $\underline{MP}(\pi) = \underline{MP}(\pi[k_0 ..]) \in I'$. Since also $\underline{MP}(\pi) \ge t$, we obtain $\underline{MP}(\pi) \in [t, \infty) \cap I' \subseteq I$.

In every case Eve wins. $\square$

---

## 4. Recursive Layered Certificates and Determinacy

Given a game graph $G = (V, V_\exists, E, w)$, a subset $U \subseteq V$, a disjoint sink set $T_E \subseteq V \setminus U$, and a canonical interval union $I$, define a **valid certificate $\mathcal{C}$ for $(U, I, T_E)$** inductively on $c(I)$:

- **Case $c(I) = 0$:**
  - If $I = \mathbb{R}$: the empty certificate $\bot$ is valid for $(U, \mathbb{R}, T_E)$ iff $U$ is $(U, T_E)$-closed.
  - If $I = \emptyset$: the empty certificate $\bot$ is valid iff $U = \emptyset$ (used only at the top level when $T_E = \emptyset$; Theorem 4(2) below is scoped to $I \neq \emptyset$).
- **Case $c(I) \ge 1$ and $s_0(I) = 0$:** let $a = \inf I$, $\succ_1 \in \{\ge, >\}$ as in Lemma 3, and $I' = (-\infty, a] \cup I$ (so $c(I') = c(I) - 1$ and $I' \neq \emptyset$). A valid certificate is a pair $\mathcal{C} = (\sigma_1, \mathcal{C}')$ where:
  1. $\sigma_1$ is a valid positional threshold certificate for $(U, I_{\succ_1 a}, T_E)$ per Lemma 2 (vacuously satisfied if $U = \emptyset$);
  2. $\mathcal{C}'$ is a valid certificate for $(U, I', T_E)$.
- **Case $c(I) \ge 1$ and $s_0(I) = 1$:** let $J = \mathbb{R} \setminus I$, $b = \inf J$, $\prec_2$ be $\le$ if $b \in I$ and $<$ if $b \notin I$, and $I_{\mathrm{tail}} = I \setminus (-\infty, b]$ (so $c(I_{\mathrm{tail}}) = c(I) - 1$). A valid certificate is a sequence of pairs $\mathcal{C} = ((L_1, \mathrm{kind}_1, \mathcal{C}_1), \dots, (L_m, \mathrm{kind}_m, \mathcal{C}_m))$ (with $m = 0$ if $U = \emptyset$) such that:
  1. $L_1, \dots, L_m$ are nonempty pairwise disjoint subsets partitioning $U$ ($\bigsqcup_{t=1}^m L_t = U$). Define $W_{t-1} := T_E \cup L_1 \cup \dots \cup L_{t-1}$ for $t = 1, \dots, m$.
  2. For each $t = 1, \dots, m$, $\mathrm{kind}_t \in \{\mathtt{A}, \mathtt{B}\}$, with **$\mathrm{kind}_t = \mathtt{B}$ permitted only when $I_{\mathrm{tail}} \neq \emptyset$**:
     - if $\mathrm{kind}_t = \mathtt{A}$: $\mathcal{C}_t$ is a valid positional threshold certificate for $(L_t, I_{\prec_2 b}, W_{t-1})$ per Lemma 2;
     - if $\mathrm{kind}_t = \mathtt{B}$ (requiring $I_{\mathrm{tail}} \neq \emptyset$): $\mathcal{C}_t$ is a valid certificate for $(L_t, I_{\mathrm{tail}}, W_{t-1})$.

**Theorem 4 (Soundness, completeness, and determinacy).** *For every finite game graph $G = (V, V_\exists, E, w)$, every partition $V = U \sqcup T_E \sqcup T_A$, and every canonical finite union of intervals $I$:*
1. *(Determinacy)* *The subgame $(U, I, T_E, T_A)$ is determined: $U = \mathrm{Win}_\exists(U, I, T_E, T_A) \sqcup \mathrm{Win}_\forall(U, I, T_E, T_A)$, where Eve wins $(U, I, T_E, T_A)$ from every vertex in $\mathrm{Win}_\exists$ and Adam wins $(U, \mathbb{R} \setminus I, T_A, T_E)$ from every vertex in $\mathrm{Win}_\forall$.*
2. *(Characterization for $I \neq \emptyset$)* *Assuming $I \neq \emptyset$, Eve wins $(U, I, T_E) = (U, I, T_E, V \setminus (U \cup T_E))$ from every vertex in $U$ if and only if there exists a valid certificate $\mathcal{C}$ for $(U, I, T_E)$. (For $I = \emptyset$ and $T_E = \emptyset$, $\mathrm{Win}_\exists = \emptyset$ and $\bot$ is valid iff $U = \emptyset$.)*

*Proof.* We prove (1) and (2) simultaneously by strong induction on $c(I) \ge 0$. Note that for any fixed $c$, (1) for $(U, I, T_E, T_A)$ with $s_0(I) = 1$ is equivalent to (1) for the dual game $(\overline{G}, U, \mathbb{R} \setminus I, T_A, T_E)$ (where $\overline{G}$ swaps $V_\exists$ and $V \setminus V_\exists$), which has $s_0(\mathbb{R} \setminus I) = 0$ and the same transition count $c(\mathbb{R} \setminus I) = c(I)$.

- **Base case $c(I) = 0$:**
  - If $I = \mathbb{R}$: $(U, \mathbb{R}, T_E, T_A)$ is the safety game where Eve must avoid $T_A$ (winning if she reaches $T_E$ or stays forever in $U$), and Adam must reach $T_A$ (avoiding $T_E$). Standard attractor determinacy partitions $U = \mathrm{Win}_\exists \sqcup \mathrm{Win}_\forall$ in linear time. For (2) with $T_A = V \setminus (U \cup T_E)$: Eve wins $(U, \mathbb{R}, T_E, T_A)$ from all of $U$ iff she can avoid $T_A$ from every $u \in U$ iff $U$ is $(U, T_E)$-closed (if $U$ is $(U, T_E)$-closed, Eve picks an edge into $U \cup T_E$ at every $u \in U \cap V_\exists$ and Adam stays in $U \cup T_E$; if some $u \in U$ fails $(U, T_E)$-closure, Adam forces a step into $T_A$ from $u$), i.e., iff $\bot$ is valid.
  - If $I = \emptyset$: symmetrically, $(U, \emptyset, T_E, T_A)$ is the reachability game where Eve must reach $T_E$ (avoiding $T_A$), and Adam wins by avoiding $T_E$, which is partitioned in linear time by attractor determinacy. (Claim (2) is scoped to $I \neq \emptyset$; when $I = \emptyset$ and $T_E = \emptyset$, $\mathrm{Win}_\exists = \emptyset$ and $\bot$ is valid iff $U = \emptyset$.)

- **Inductive step $c(I) \ge 1$ and $s_0(I) = 0$:** Let $a = \inf I$, $\succ_1 \in \{\ge, >\}$, and $I' = (-\infty, a] \cup I$ (with $c(I') = c(I) - 1$ and $I' \neq \emptyset$).
  - *Proof of (1) for $(U, I, T_E, T_A)$:* Run the peeling loop starting with $U_1 := U$ and $B_0 := T_A$ (maintaining the partition $V = U_j \sqcup T_E \sqcup B_{j-1}$). At iteration $j \ge 1$:
    - Let $A_j' := \mathrm{Win}_\forall(U_j, I_{\succ_1 a}, T_E, B_{j-1})$ (by positional determinacy of mean-payoff threshold games with sinks $T_E$ and $B_{j-1}$, every vertex in $A_j'$ is won by Adam for $I_{\not\succ_1 a}$ avoiding $T_E$, or reaches $B_{j-1}$).
    - Let $B_j' := \mathrm{Win}_\forall(U_j, I', T_E, B_{j-1})$ (by IH (1) since $c(I') = c(I) - 1$, every vertex in $B_j'$ is won by Adam for $\mathbb{R} \setminus I'$ avoiding $T_E$, or reaches $B_{j-1}$).
    - If $A_j' \cup B_j' = \emptyset$, stop; otherwise set $B_j := B_{j-1} \cup A_j' \cup B_j'$, $U_{j+1} := U_j \setminus (A_j' \cup B_j')$, and repeat.
    Let $U^*$ and $B^*$ be the final sets.
    - On $B^* \setminus T_A$, by induction on $j$, Adam wins $(U, \mathbb{R} \setminus I, T_A, T_E)$: from $A_j'$ he plays his strategy for $I_{\not\succ_1 a} \subseteq \mathbb{R} \setminus I$ (avoiding $T_E$; if Eve enters $B_{j-1}$, he switches to his winning strategy from $B_{j-1}$); from $B_j'$ he plays his strategy for $\mathbb{R} \setminus I' \subseteq \mathbb{R} \setminus I$ (same switch on entering $B_{j-1}$).
    - On $U^*$, since $A_j' = B_j' = \emptyset$: (a) Eve wins $(U^*, I_{\succ_1 a}, T_E, B^*)$ — and since Eve's winning strategy avoids $B^*$, she actually wins $(U^*, I_{\succ_1 a}, T_E)$; (b) Eve wins $(U^*, I', T_E, B^*)$ — and similarly avoids $B^*$, so she wins $(U^*, I', T_E)$. (Every Adam edge from $U^*$ lands in $U^* \cup T_E$, because if Adam had an edge to $B^*$, that vertex would have been in $A_j'$.) By Lemma 3, Eve wins $(U^*, I, T_E)$ — hence $(U, I, T_E, T_A)$ avoiding $T_A \subseteq B^*$. This proves (1).
  - *Proof of (2) for $(U, I, T_E) = (U, I, T_E, V \setminus (U \cup T_E))$:*
    - ($\Leftarrow$) Given a valid certificate $(\sigma_1, \mathcal{C}')$ for $(U, I, T_E)$: by Lemma 2, Eve wins $(U, I_{\succ_1 a}, T_E)$; by IH (2) on $I'$ ($c(I') = c(I) - 1$, $I' \neq \emptyset$), Eve wins $(U, I', T_E)$. By Lemma 3, Eve wins $(U, I, T_E)$.
    - ($\Rightarrow$) Suppose Eve wins $(U, I, T_E)$ from every vertex in $U$. Then (since $I \subseteq I_{\succ_1 a}$ and $I \subseteq I'$) Eve wins both $(U, I_{\succ_1 a}, T_E)$ and $(U, I', T_E)$ from every vertex in $U$. By Lemma 2, there is a valid positional certificate $\sigma_1$ for $(U, I_{\succ_1 a}, T_E)$. By IH (2) ($I' \neq \emptyset$), there is a valid certificate $\mathcal{C}'$ for $(U, I', T_E)$. Thus $(\sigma_1, \mathcal{C}')$ is a valid certificate for $(U, I, T_E)$.

- **Inductive step $c(I) \ge 1$ and $s_0(I) = 1$:** Let $J = \mathbb{R} \setminus I$, $b = \inf J$, $\prec_2 \in \{\le, <\}$, and $I_{\mathrm{tail}} = I \setminus (-\infty, b]$ (with $c(I_{\mathrm{tail}}) = c(I) - 1$).
  - *Proof of (1):* Apply the $s_0 = 0$ case of (1) to the dual game $(\overline{G}, U, J, T_A, T_E)$.
  - *Proof of (2) for $(U, I, T_E) = (U, I, T_E, T_A)$ where $T_A := V \setminus (U \cup T_E)$:*
    - ($\Leftarrow$) Given a valid certificate $((L_1, \mathrm{kind}_1, \mathcal{C}_1), \dots, (L_m, \mathrm{kind}_m, \mathcal{C}_m))$ for $(U, I, T_E)$, we prove by induction on $t = 0, \dots, m$ that Eve wins $(W_t \setminus T_E, I, T_E, V \setminus W_t)$ (where $W_t = T_E \cup L_1 \cup \dots \cup L_t$). For $t = 0$ this is vacuous. For $t \ge 1$, from any $u \in L_t$: if $\mathrm{kind}_t = \mathtt{A}$, by Lemma 2 Eve plays a strategy winning $(L_t, I_{\prec_2 b}, W_{t-1}, V \setminus W_t)$; if $\mathrm{kind}_t = \mathtt{B}$ (so $I_{\mathrm{tail}} \neq \emptyset$), by IH (2) on $c(I_{\mathrm{tail}}) = c(I) - 1$ Eve plays a strategy winning $(L_t, I_{\mathrm{tail}}, W_{t-1}, V \setminus W_t)$. In both cases, any play staying forever in $L_t$ achieves payoff in $I_{\prec_2 b} \cup I_{\mathrm{tail}} = I$, while any play entering $W_{t-1}$ either hits $T_E$ (immediate win) or enters $W_{t-1} \setminus T_E$ where Eve switches to her winning strategy given by induction on $t$. At $t = m$, $W_m = U \cup T_E$ and $W_m \setminus T_E = U$.
    - ($\Rightarrow$) Suppose Eve wins $(U, I, T_E, T_A)$ from every vertex in $U$. Run the peeling loop of the dual game $(\overline{G}, U, J, T_A, T_E)$ with $U_1 := U$ and $W_0 := T_E$ (maintaining the partition $V = U_j \sqcup W_{j-1} \sqcup T_A$): at iteration $j \ge 1$, let $A_j' := \mathrm{Win}_\exists(G, U_j, I_{\prec_2 b}, W_{j-1}, T_A)$ and $B_j' := \mathrm{Win}_\exists(G, U_j, I_{\mathrm{tail}}, W_{j-1}, T_A)$ (if $I_{\mathrm{tail}} \neq \emptyset$; else $B_j' := \emptyset$).
      - First, if $U_j \neq \emptyset$, then $A_j' \cup B_j' \neq \emptyset$: otherwise in the dual game $(\overline{G}, U_j, J, T_A, W_{j-1})$, both $A_j'$ and $B_j'$ are empty, so by the $s_0 = 0$ peeling construction Adam wins $(G, U_j, J, T_A, W_{j-1})$ (avoiding $W_{j-1} \supseteq T_E$, and either hitting $T_A$ or staying in $U_j$ with payoff in $J = \mathbb{R} \setminus I$), contradicting that Eve wins $(G, U, I, T_E, T_A)$ from every vertex of $U_j$.
      - Second, $A_j'$ is $(A_j', W_{j-1})$-closed (if an Adam vertex $u \in A_j'$ had an edge to $T_A \cup (U_j \setminus A_j')$, or an Eve vertex $u \in A_j'$ had all edges to $T_A \cup (U_j \setminus A_j')$, Adam would win from $u$ in $(G, U_j, I_{\prec_2 b}, W_{j-1}, T_A)$, contradicting $u \in A_j'$) and $B_j'$ is $(B_j', W_{j-1})$-closed (similarly). Therefore, if $A_j' \neq \emptyset$, append layer $(A_j', \mathtt{A}, \sigma_j)$ (valid by Lemma 2), updating the sink to $W_{j-1} \cup A_j'$; and if $B_j' \setminus A_j' \neq \emptyset$, append layer $(B_j' \setminus A_j', \mathtt{B}, \mathcal{C}_{B, j})$ (here $B_j' \setminus A_j'$ is $(B_j' \setminus A_j', W_{j-1} \cup A_j')$-closed, and Eve's winning strategy for $(B_j', I_{\mathrm{tail}}, W_{j-1}, V \setminus (B_j' \cup W_{j-1}))$ restricts directly to a winning strategy for $(B_j' \setminus A_j', I_{\mathrm{tail}}, W_{j-1} \cup A_j', V \setminus (B_j' \cup W_{j-1}))$, so a valid $\mathcal{C}_{B, j}$ exists by IH (2) since $I_{\mathrm{tail}} \neq \emptyset$).
      - Since $A_j' \cup B_j' \neq \emptyset$ whenever $U_j \neq \emptyset$, the loop strictly shrinks $U_j$ and terminates with $U_k = \emptyset$, yielding a valid certificate partitioning $U$. $\square$

*(Remark on $I_{\mathrm{tail}} = \emptyset$: When $I_{\mathrm{tail}} = \emptyset$, we have $I = I_{\prec_2 b}$, so Eve winning $(U, I, T_E, T_A)$ immediately gives $A_1' = U$ in a single $\mathtt{A}$-layer — and in general $\emptyset \subseteq I_{\prec_2 b}$ implies $\mathrm{Win}_\exists(G, U_j, \emptyset, W_{j-1}, T_A) \subseteq A_j'$, so $\mathrm{kind}_t = \mathtt{B}$ is never needed.)*

---

## 5. Certificate Size, Verification Time, and $\mathsf{NP} \cap \mathsf{coNP}$ Membership

Define the **size** $\|\mathcal{C}\|$ of a certificate (number of vertex-entry records: each positional move $\sigma(u)$ counts as $1$, each layer tag $(u, t, \mathrm{kind}_t)$ counts as $1$).

**Lemma 5.** *Every valid certificate $\mathcal{C}$ for $(U, I, T_E)$ satisfies $\|\mathcal{C}\| \le 2 c(I) |U| \le 4 r |U|$ (hence serialized bit-length $O(r |U| \log |V|)$), and can be verified in deterministic polynomial time — specifically $O((c(I) + 1) |U| |E|)$ arithmetic operations on integers of bit-length $O(\log |V| + \log W + B)$, where $B$ is the maximum bit-length of the rational endpoint numerators/denominators.*

*Proof.* Induction on $c = c(I)$, setting $n = |U|$:
- $c = 0$: $\|\bot\| = 0 = 2 \cdot 0 \cdot n$.
- $c \ge 1, s_0 = 0$: $\|\mathcal{C}\| = |U \cap V_\exists| + \|\mathcal{C}'\| \le n + 2(c - 1)n = (2c - 1)n \le 2cn$.
- $c \ge 1, s_0 = 1$: since $\sum_{t=1}^m |L_t| = n$,
  $$\|\mathcal{C}\| = \sum_{t=1}^m (|L_t| + \|\mathcal{C}_t\|) \le n + \sum_{t=1}^m \max(|L_t|,\, 2(c - 1)|L_t|) = n + 2(c - 1)n = (2c - 1)n \le 2cn$$
  (noting for $c = 1$, $\mathrm{kind}_t = \mathtt{B}$ is disallowed, so $\|\mathcal{C}\| \le n + n = 2n = 2 \cdot 1 \cdot n$).

Since $c(I) \le 2r$ (Lemma 1(2)), $\|\mathcal{C}\| \le 4 r |U|$. Moreover, every layer $L_t$ is nonempty, so $m \le |U|$ and the recursive certificate tree has at most $(c(I) + 1)|U|$ nodes (and each entry is a vertex/layer index in $\{1, \dots, |V|\}$ plus a 1-bit kind flag, taking $O(\log |V|)$ bits); hence the total serialized certificate bit-length is $O(r |V| \log |V|)$.

For verification time, let $T(n, c)$ be the number of arithmetic operations to verify a certificate for $(U, I, T_E)$ with $|U| = n$ and $c(I) = c$:
- Checking $(U, T_E)$-closure (including at the $c = 0, I = \mathbb{R}$ base case) and running Bellman–Ford (Lemma 2) on a layer $L_t$ takes $O(|L_t| \cdot |E(L_t)|) \le O(|L_t| \cdot |E|)$ operations (plus $O(|E|)$ to check edge closure into $L_t \cup W_{t-1}$).
- Thus $T(n, c) \le O(n |E|) + T(n, c - 1)$ for $s_0 = 0$, and $T(n, c) \le \sum_t (O(|L_t| |E|) + T(|L_t|, c - 1))$ for $s_0 = 1$ (with $T(n, 0) = O(|E|)$).
- By induction (using additivity of $n \mapsto n |E|$), $T(n, c) \le O((c + 1) \cdot n \cdot |E|)$, with all intermediate Bellman–Ford distances bounded in bit-length by $O(\log |V| + \log W + B)$. Checking the initial canonicalization of $I$ takes $O(r \log r)$. Hence verification is strictly polynomial time. $\square$

**Proof of Theorem.** Given an interval mean-payoff game $(G, I)$ with start vertex $q_0 \in V$ (handle trivial cases $I = \mathbb{R} \implies$ YES, $I = \emptyset \implies$ NO in $O(1)$ time):
- **$\mathsf{NP}$ algorithm:** Nondeterministically guess a subset $U \subseteq V$ containing $q_0$ and a certificate $\mathcal{C}$ for $(U, I, \emptyset)$, and verify $\mathcal{C}$ in deterministic polynomial time (Lemma 5). By Theorem 4(2) (note any winning region $U$ for $(G, I)$ is closed under Adam edges and Eve wins $(U, I, \emptyset)$ from all of $U$, and conversely a valid $\mathcal{C}$ on $U \ni q_0$ gives a winning strategy for Eve from $q_0$ in $G$), an accepting witness exists iff Eve wins $(G, I)$ from $q_0$.
- **$\mathsf{coNP}$ algorithm:** By Theorem 4(1) (with $T_E = T_A = \emptyset$), Eve does **not** win $(G, I)$ from $q_0$ iff Adam wins $(G, \mathbb{R} \setminus I)$ from $q_0$, i.e., iff Eve wins $(\overline{G}, \mathbb{R} \setminus I)$ from $q_0$. Applying the exact same $\mathsf{NP}$ algorithm to $(\overline{G}, \mathbb{R} \setminus I)$ yields a $\mathsf{coNP}$ algorithm.

Therefore deciding whether Eve wins an interval mean-payoff game is in $\mathsf{NP} \cap \mathsf{coNP}$. $\square$

---

## 6. Verification Summary

`verify.py` (pure stdlib, `ast`/`itertools`/`math`/`pathlib`/`random`, pure-integer rational pairs `(p, q)` with zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`eval`/`exec`/`compile`/`__import__`, run via `.venv/bin/python -B -W error -u targets/hunter-1404.4856-interval-mpg-npconp/verify.py`) independently verifies:
- **Suite 1:** Canonical normalization and transition count $c(I)$ (Lemma 1): $c(I) \le 2r$, $c(\mathbb{R} \setminus I) = c(I)$, $c(I') = c(I) - 1$, $c(I_{\mathrm{tail}}) = c(I) - 1$ across open, closed, half-open, unbounded, singleton, and punctured intervals (e.g. $(0,1) \cup (1,2)$).
- **Suite 2:** Exact certificate construction, independent polynomial-time certificate verifier (checking $(U, T_E)$-closure including at $I = \mathbb{R}$, plus Bellman–Ford cost matrices from Lemma 2), and size bound $\|\mathcal{C}\| \le 2 c(I) |U|$ vs exact Algorithm 1 / brute-force positional threshold solver across:
  - Figure 1 (VoR p. 370) with its exact objective $I = \{1\} \cup \{2\}$ as well as $I = (0, 1] \cup [2, \infty)$, open/singleton/punctured/tight-gap variants ($I = [0, 1) \cup [2, 3)$, $(0, 1) \cup (2, 3)$, $[0, 0] \cup [2, 2]$, $(0, 1) \cup (1, 2)$, $(0, 1/10)$);
  - Parity-game reductions (VoR Theorem 7 & Figure 2, pp. 371–372) for $2$-vertex parity games (`pg_2v_mix` with explicit Adam certificate verified, `pg_2v_eve` with Eve certificate verified);
  - 300 randomized interval MPGs (verifying Eve certificates on $W^\exists$, Adam certificates on $W^\forall$, determinacy, and exact $\|\mathcal{C}\| \le 2 c(I) |U|$ bound).
- **Suite 3:** Pure-integer scaled simulation of the Lemma 3 switching strategy (600 steps per adversarial Adam strategy) verifying the exact inequality $S_k/k \ge t - (n + 1) M / k$ on Figure 1 ($a \notin I$, periods `1, 3, 10, 50`) and tight-gap $(0, 1/10)$.
- **Suite 4:** 7 exact adversarial corruption tests on the verifier (tampered threshold edge failing strict `>`, reversed layer order breaking closure, omitted vertex, wrong `kind`, cycle violating strict `<`, duplicate vertex across layers, and non-closed $U$ on $I = \mathbb{R}$).

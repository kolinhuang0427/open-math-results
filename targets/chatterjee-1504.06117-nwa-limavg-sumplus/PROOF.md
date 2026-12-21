# Proof: Emptiness (and Deterministic Universality) of $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-Automata Is $\mathrm{PSPACE}$-Complete

## Main Theorem

**Theorem 1.** Let $\mathcal{A} = \langle \mathcal{A}_{\mathrm{mas}}; \mathrm{LimAvg}; \mathcal{B}_1, \dots, \mathcal{B}_k \rangle$ be a nested weighted automaton with rational transition weights encoded in binary, slave value function $\mathrm{Sum}^+$, and master value function $\mathrm{LimAvg}$ (either $\limsup$ as in *arXiv:1504.06117v1* L599, or $\liminf$ as in *MFCS 2016* p. 24:4 L216), and let $\lambda \in \mathbb{Q}$ be a threshold encoded in binary. Then:

1. The **emptiness problem** ($\exists w \in \Sigma^\omega : \mathcal{L}_{\mathcal{A}}(w) \le \lambda$, and likewise $< \lambda$) for non-deterministic (and deterministic) $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata is **$\mathrm{PSPACE}$-complete**.
2. The **universality problem** ($\forall w \in \Sigma^\omega : \mathcal{L}_{\mathcal{A}}(w) \le \lambda$, and likewise $< \lambda$) for **deterministic** $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata is **$\mathrm{PSPACE}$-complete**.

This closes the $\mathrm{PSPACE}$-hard vs. $\mathrm{EXPSPACE}$ complexity gap in *MFCS 2016* Table 1 (`doi:10.4230/LIPIcs.MFCS.2016.24`, p. 24:3) and part (1) of *LICS 2015* Theorem `thm:limavgsum` (`arXiv:1504.06117v1`, `report.tex` L1586–1592).

*Lower bounds.* $\mathrm{PSPACE}$-hardness holds already for deterministic $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata by Proposition `p:pspacehard` (`report.tex` L892–897, reduction from finite-automata intersection, Kozen 1977).

*Why the prior upper bound was $\mathrm{EXPSPACE}$ (and the two subtle gaps we also repair).* In `report.tex` L2882–2888, Chatterjee–Henzinger–Otop convert $\mathcal{A}^d$ into an equivalent automaton $\mathcal{A}'$ whose slave state space $\Qslv'$ is blown up by a factor $O(M)$ (where $M$ is singly exponential in $|Q_s|$) to verify the remaining sum $\le 4M$ of inactive slave automata, and then build a simulating automaton on $Q_m \times B_0^{\Qslv'}$ of **doubly exponential** size (giving $\mathrm{NLOGSPACE}$ in doubly exponential size $= \mathrm{EXPSPACE}$). Our key observation is that in a simple run, **every inactive verifier currently in state $q \in Q_s'$ faces the exact same suffix and therefore the exact same remaining sum $R(q)$**, so verifying $R(q) \le v_i$ simultaneously for arbitrarily many inactive verifiers at $q$ requires only the **single minimum remaining budget** $b(q) = \min_i v_i \in \{0, \dots, T+W, \infty\}$! Thus the simulating automaton lives on $Q_m \times \{0,\dots,4M+1\}^{Q_s'} \times \{0,\dots,T+W,\infty\}^{Q_s'}$, which has size $2^{\mathrm{poly}(|\mathcal{A}|)}$ (only **singly exponential** in $\mathrm{poly}(|\mathcal{A}|)$), placing emptiness in $\mathrm{NPSPACE} = \mathrm{PSPACE}$ by Savitch's theorem. Along the way, we also repair two subtle omissions in the original `Lemma~\ref{lim-avg-technical}`: (i) tracking both $\phi_t$ and $g_t$ so cycle deletion neither increases $\mu_v(q)$ nor increases inactive-slave weights on $v$, and (ii) using a monotone potential $\Psi_k$ with a 1-to-1 ticket injection back to the original run $uw$ to handle the iterative insertion of $v_1, v_2, \dots$ and binary maximum weight $W$.

---

## Proof of Part 1 (Emptiness in $\mathrm{PSPACE}$)

### Step 0: Normalization (Integer Weights and Prefix-Free Slaves)

If $\lambda < 0$, answer **NO** immediately because $\mathrm{Sum}^+ \ge 0$ everywhere. Otherwise write $\lambda = p/q$ with integers $p \ge 0, q \ge 1$. Replace every transition weight $w_e$ of every slave automaton by $|w_e| \ge 0$. Let $D_{\mathrm{wt}} \ge 1$ be the least common multiple of the denominators of all slave weights; multiply every slave weight and $p$ by $D_{\mathrm{wt}}$. Now all slave weights are integers in $\{0, 1, \dots, W\}$ (let $W := \max(1, \max_e w_e)$), and the bit-lengths of $W, p, q$ are polynomial in the binary encoding length $|\mathcal{A}| + |\lambda|$.

Next, normalize initial states and make every slave automaton accept a **prefix-free** language. For **Part 1** (non-deterministic NWAs):
1. Give $\mathcal{A}_{\mathrm{mas}}$ a single fresh non-accepting initial state $q_{m,0}$ duplicating all outgoing transitions of $Q_{0,m}$ (removing initial status from $Q_{0,m}$).
2. For every master transition labeled $j$ whose slave automaton $\mathcal{B}_j$ has $Q_{0,j} \cap F_j \neq \emptyset$ (accepting $\varepsilon$), add a **silent** copy of that master transition (handling the $\varepsilon$-run returning $\bot$), while keeping the non-silent copy labeled $j$ if $\mathcal{B}_j$ also accepts non-empty words.
3. For each non-silent slave $\mathcal{B}_j$, give it a single fresh non-accepting initial state $q_{0,j}$ duplicating all outgoing transitions of $Q_{0,j}$ (removing initial status from $Q_{0,j}$), and replace accepting status on any state $q \in F_j$ that has outgoing transitions by adding a fresh sink accepting state $q^{\mathrm{acc}}_j$ (with no outgoing transitions) and duplicating every incoming transition $q' \xrightarrow{a,w} q$ as $q' \xrightarrow{a,w} q^{\mathrm{acc}}_j$.

For **Part 2** (where $\mathcal{A}$ is already deterministic, has singleton initial states, and every slave is already prefix-free), simply delete any dead outgoing edges from states in $F_j$, preserving determinism and $L(\mathcal{A})$ (and if $q_{0,j} \in F_j$, mark master transitions labeled $j$ as silent). Let $Q_s' = \bigsqcup_{j=1}^k Q_j'$ be the resulting disjoint union of slave states, with $m := |Q_m|$ (increased by at most $1$) and $s := |Q_s'| \le 2|Q_s| + k$. (In both parts, every non-empty run of $\mathcal{B}_j$ terminates at an accepting sink with no outgoing transitions, and $\varepsilon$-runs are represented exclusively by silent master transitions.)

For any accepting run $\rho = (\Pi, \pi_1, \pi_2, \dots)$ on $w \in \Sigma^\omega$, let $c_t \in \{0, 1\}$ indicate whether step $t$ of $\Pi$ is non-silent, let $D_K := \sum_{t=1}^K c_t$ be the number of non-silent steps in $[1, K]$, and let $\mathrm{val}(\pi_t) \in \mathbb{N}$ be the value of the slave run spawned at non-silent step $t$. Then the partial average at $K$ (for $D_K \ge 1$) is $\frac{1}{D_K} \sum_{1 \le t \le K,\, c_t=1} \mathrm{val}(\pi_t)$.

### Step 1: Reduction to Simple Runs

Call an accepting run $\rho = (\Pi, \pi_1, \pi_2, \dots)$ **simple** if at every position $t \ge 1$ and every state $q \in Q_s'$, all slave runs currently alive in state $q$ at position $t$ take the exact same next transition (same destination state and same weight).

**Lemma 1 (Simple runs are optimal).** *For every accepting run $\rho$ of $\mathcal{A}$ on $w \in \Sigma^\omega$, there exists a simple accepting run $\rho^\infty$ of $\mathcal{A}$ on $w$ with $\mathrm{val}(\pi_i^\infty) \le \mathrm{val}(\pi_i)$ for every non-silent $i \ge 1$ (hence $\mathrm{val}(\rho^\infty) \le \mathrm{val}(\rho)$ for both $\limsup$ and $\liminf$).*

*Proof.* Define $\rho^{(0)} := \rho$. Inductively at step $t = 1, 2, \dots$, consider every state $q \in Q_s'$ occupied at the end of step $t-1$ (including any new slave spawned at step $t$ in its initial state $q_0$: if an already-alive slave also occupies $q_0$ at step $t$, both take their next transition on $w[t]$ together). Among all slave runs occupying $q$ just before reading $w[t]$, pick one, say $\pi^*$, whose remaining suffix from $w[t]$ onward minimizes the pair
$$(\text{remaining sum},\; \text{remaining length}) \in \mathbb{N} \times \mathbb{N}$$
lexicographically, and replace the suffix from $w[t]$ onward of every other slave run at $q$ by that exact suffix of $\pi^*$. (Because weights are non-negative integers, every slave run has finite remaining sum and length; and because $\mathcal{B}_j$ is prefix-free, replacing the suffix of an accepting run at $q$ with another accepting suffix starting at $q$ preserves acceptance.)

For each individual slave run $\pi_i$, track its remaining pair $(S, L) \in \mathbb{N} \times \mathbb{N}$ just before each step $t \ge i$ while it is alive:
- If $\pi_i$ is **redirected** at step $t$, then $(S, L)$ strictly decreases (or stays equal — break ties by keeping the existing run's suffix whenever equal) in the well-ordered set $(\mathbb{N} \times \mathbb{N}, <_{\mathrm{lex}})$.
- If $\pi_i$ is **not redirected** at step $t$, then $S$ does not increase (weights $\ge 0$) and $L$ strictly decreases by $1$, so $(S, L)$ strictly decreases in $(\mathbb{N} \times \mathbb{N}, <_{\mathrm{lex}})$.

Thus every slave run $\pi_i$ terminates in finite time, and its transitions up to step $t$ are never altered after step $t$. Hence the pointwise limit $\rho^\infty$ is a well-defined simple accepting run on $w$ with $\mathrm{val}(\pi_i^\infty) \le \mathrm{val}(\pi_i)$ for every non-silent $i$. $\square$

*(Remark: A simple run on $w$ is equivalently a run of a deterministic automaton over $\Sigma \times \Gamma$, where $\Gamma$ consists of all partial transition maps $h : Q_m \sqcup Q_s' \to Q_m \sqcup Q_s'$ compatible with the transition relation and choosing one weight per edge; we never materialize $\Gamma$, instead guessing the compatible transitions on the fly in $\mathrm{PSPACE}$.)*

### Step 2: Bounded Number of High-Value Active Slaves (Repaired & Potential-Proof Version)

Define the explicit integer constants (all with polynomial bit-length in $|\mathcal{A}|$):
$$C^{**} := m \cdot 2^s \cdot (s + 2)^{2s}, \qquad M := (s + 3) \cdot C^{**}, \qquad T := 4 M W.$$
Note $\log_2 T = O(\log m + s \log s + \log W) = \mathrm{poly}(|\mathcal{A}|)$.

For a simple run $\rho$ and a position $p \ge 0$ (after reading $w[1..p]$), let $q_m(p) \in Q_m$ be the master state, let $\mu_p(q) \in \mathbb{N}$ be the number of alive slave runs in state $q \in Q_s'$ at position $p$, and let $A_p := \{q \in Q_s' : \mu_p(q) > 0\}$. For each alive slave run $\tau$ at position $p$ (in state $q$), let $R_p(\tau) = R_p(q) \in \mathbb{N}$ be its remaining sum on $w[p+1..\infty)$ (which depends only on $q$, since $\rho$ is simple). Call $\tau$ **active** at position $p$ if $R_p(\tau) \ge T$, and **inactive** if $R_p(\tau) < T$.

**Lemma 2 (Shortening lemma).** *Let $\rho$ be a simple accepting run on $uw$ ($|u| = p$), and let $j > p$ be a position such that:*
1. *in $(p, j]$, $\rho$ visits $F_m$ at some position $j_0$, takes a non-silent transition at some position $j_{n+1}$, and terminates every slave state in $A_p$ at positions $j_1, \dots, j_n$ ($n = |A_p| \le s$);*
2. *$q_m(j) = q_m(p)$, $A_j = A_p$, and $\mu_j \restriction_M = \mu_p \restriction_M$ (where $x \restriction_M := \min(x, M)$).*

*Then there exists a finite word $v$ of length $1 \le |v| \le M$ (with a compatible simple run segment from $q_m(p)$ to $q_m(p)$ visiting $F_m$ and containing a non-silent transition) such that replacing $w[1..j-p]$ by $v$ (i.e., running $uvw$ instead of $uw$) satisfies:*
- **(a)** *every slave state $q \in A_p$ terminates inside $v$, with accumulated weight $w_v(q) \le w_{w[1..j-p]}(q) \le R_p(q)$;*
- **(b)** *for every $q \in Q_s'$, the multiplicity $\mu_v(q)$ of slaves born in $v$ and alive at $|uv|$ satisfies $\mu_v(q) \le \mu_p(q)$ (in particular $A_v \subseteq A_p$ and $\sum_{q \in Q_s'} \mu_v(q) \le |v| \le M$).*

*Proof.* Write the segment $w[1..j-p]$ on positions $t \in [p, j]$. For each $t \in [p, j]$, define two partial transition maps along the simple run on $w[1..j-p]$ (with codomain $Q_s' \cup \{\mathrm{acc}, \bot\}$, where $\mathrm{acc}$ is absorbing because slaves are prefix-free and $\bot$ means undefined/rejected):
- $\phi_t : Q_s' \to Q_s' \cup \{\mathrm{acc}, \bot\}$ maps each $q \in A_p$ to its state at position $t$ when started at $q$ at position $p$ (and $\bot$ for $q \notin A_p$);
- $g_t : Q_s' \to Q_s' \cup \{\mathrm{acc}, \bot\}$ maps each $q \in Q_s'$ to its state at position $j$ when started at $q$ at position $t$ (with $g_t(q) = \bot$ whenever no transition is defined/taken from $q$ in the simple run).

Record the tuple $\sigma_t := (q_m(t), A_t, \phi_t, g_t)$, which takes at most $C^{**} = m \cdot 2^s \cdot (s+2)^{2s}$ distinct values. Sort the set $\{j_0, j_1, \dots, j_n, j_{n+1}\}$ into distinct positions $p = t_0 < t_1 < \dots < t_r \le j$ with $r \le s + 2$. Partition $[p, j]$ into the $r + 1 \le s + 3$ intervals $[t_\ell, t_{\ell+1} - 1]$ ($0 \le \ell < r$) and $[t_r, j]$.

Whenever some interval contains two positions $a < b$ with $\sigma_a = \sigma_b$, delete the transitions on $(a, b]$ (identifying position $a$ with position $b$). Because $q_m(a) = q_m(b)$, $A_a = A_b$, $\phi_a = \phi_b$, and $g_a = g_b$:
- Master transitions and the preserved special transitions at $t_1, \dots, t_r$ remain valid (so $v$ still visits $F_m$, has a non-silent transition, and $|v| \ge 1$).
- For every $q \in A_p$, the slave starting at $q$ sits in state $\phi_a(q) = \phi_b(q)$ at both $a$ and $b$. Thus deleting $(a, b]$ keeps it in the exact same state entering the remaining suffix, still terminating at $\mathrm{acc}$ (either already at $a$ if $\phi_a(q) = \mathrm{acc}$, or after $b$), and deletes only a subset of its non-negative-weight transitions! By induction across deletions, **(a)** holds.
- For every slave born in $(p, j]$ that survives to $j$: (i) if born at or before $a$, at $a$ it occupies some state $q' \in A_a$ and after deleting $(a, b]$ enters the suffix at $b$ in the exact same state $q'$, ending at $g_b(q') = g_a(q')$ (identical destination state at $j$!); (ii) if born in $(a, b]$, it is deleted; (iii) if born after $b$, its trajectory is unchanged. Hence deleting $(a, b]$ can only decrease (never increase) the count of surviving slaves arriving at every state $q \in Q_s'$ at position $j$. (In the case $b = j$ in the final interval $[t_r, j]$, note $g_a = g_j = \mathrm{id}$ on non-final states, so every surviving state $q'$ at $a$ ends at $q' = g_a(q')$ at $j$, preserving the exact same count bound!) Thus $\mu_v(q) \le \mu_j(q)$ for all $q \in Q_s'$.

Repeat until no interval contains a repeated $\sigma_t$. Then each of the $\le s + 3$ intervals has length at most $C^{**}$, so $|v| \le (s + 3) C^{**} = M$. For every $q \in Q_s'$:
- if $\mu_p(q) < M$, then $\mu_j \restriction_M = \mu_p \restriction_M$ forces $\mu_j(q) = \mu_p(q)$, so $\mu_v(q) \le \mu_j(q) = \mu_p(q)$;
- if $\mu_p(q) \ge M$, then since every slave alive at $p$ terminates inside $v$, every slave alive at $|uv|$ was born during $v$, so $\mu_v(q) \le |v| \le M \le \mu_p(q)$.
This proves **(b)**. $\square$

**Lemma 3 (Bounded active-slave optimality).** *For every simple accepting run $\rho$ of $\mathcal{A}$ on $w \in \Sigma^\omega$, there exists a simple accepting run $\rho^*$ on some $w^* \in \Sigma^\omega$ and a position $s_0 \ge 0$ such that:*
1. *$\mathrm{val}(\rho^*) \le \mathrm{val}(\rho)$ (for both $\limsup$ and $\liminf$);*
2. *at every position $t \ge s_0$ of $\rho^*$, at most $4M$ slave runs alive at $t$ are active (i.e., accumulate remaining weight $\ge T = 4MW$ strictly after position $t$).*

*Proof.* Since $Q_m \times 2^{Q_s'} \times \{0, \dots, M\}^{Q_s'}$ is finite, choose $s_0 \ge 0$ in $\rho$ past which every triple $(q_m(t), A_t, \mu_t \restriction_M)$ occurring at any $t \ge s_0$ occurs infinitely often in $\rho$.

We construct a sequence of simple accepting runs $\rho_0 := \rho, \rho_1, \rho_2, \dots$ and strictly increasing anchor positions $s_0 \le p_1 < p_2 < \dots$ in $\rho$ by inserting finite words $v_1, v_2, \dots$ (given by Lemma 2 applied to $\rho$ at $p_k$) right after the position in $\rho_{k-1}$ corresponding to $p_k$:
$$w_k = u_1 v_1 u_2 v_2 \cdots u_k v_k \cdot w[p_k+1..\infty),$$
where $u_1 = w[1..p_1]$ and $u_k = w[p_{k-1}+1..p_k]$ for $k \ge 2$. Write $P_k := |u_1 v_1 \cdots u_k v_k|$ and $P_k' := |u_1 v_1 \cdots u_k|$ (so $P_k = P_k' + |v_k|$).

We maintain inductively a partition $L_k \sqcup D_k$ of the set of all slave runs of $\rho$ alive at position $p_k$, together with a state-preserving bijection between the slaves of $\rho_k$ alive at $P_k$ and $L_k$ (so $\mu_{P_k}^{\rho_k}(q) \le \mu_{p_k}^\rho(q)$ for all $q \in Q_s'$, and every slave of $\rho_k$ alive at $P_k$ follows the exact same future run as its paired slave in $L_k$ on $w[p_k+1..\infty)$). Base case $k = 0$: $P_0 = p_0 := s_0$, $L_0 = $ all alive slaves of $\rho$ at $s_0$, $D_0 = \emptyset$.

For $k \ge 1$, scan $\rho_{k-1}$ starting at $P_{k-1}$ (which corresponds to $p_{k-1}$ in $\rho$) for the first position $P_k' \ge P_{k-1}$ (corresponding to some $p_k \ge p_{k-1}$ in $\rho$; note $p_k > p_{k-1}$ whenever $k \ge 2$, because at $P_{k-1}$ there are at most $|v_{k-1}| \le M \le 4M$ alive slaves!) where strictly more than $4M$ alive slaves of $\rho_{k-1}$ are active (i.e., have remaining weight $\ge T = 4MW$). If no such position exists, terminate with $\rho^* := \rho_{k-1}$!

Otherwise, let $L_k' \sqcup D_k'$ be the partition obtained by advancing $L_{k-1} \sqcup D_{k-1}$ along $w[p_{k-1}+1..p_k]$ (dropping slaves that terminate, and adding every slave born in $(p_{k-1}, p_k]$ to $L_k'$). Because $L_k'$ contains more than $4M$ active slaves, $N_k := |\{\tau \in L_k' : R_{p_k}(\tau) \ge T\}| \ge 4M + 1$. Because $p_k \ge s_0$, there exists $j > p_k$ in $\rho$ satisfying conditions (1)–(2) of Lemma 2. Apply Lemma 2 to obtain $v_k$ with $1 \le |v_k| \le M$ and $\mu_{v_k}(q) \le \mu_{p_k}^\rho(q)$ for all $q \in Q_s'$. Insert $v_k$ after $P_k'$ to form $\rho_k$. Since $\mu_{v_k}(q) \le |\{\tau \in L_k' \sqcup D_k' : \mathrm{state}(\tau) = q\}|$ for every $q$, choose a subset $L_k \subseteq L_k' \sqcup D_k'$ matching the multiplicities $\mu_{v_k}$ (so $|L_k| \le |v_k| \le M$) and set $D_k := (L_k' \sqcup D_k') \setminus L_k$.

*Potential invariant.* For any $k$, let $W^{\mathrm{tot}}(\rho_k, P_k)$ denote the sum of full values $\mathrm{val}(\pi_i)$ over all non-silent slave runs of $\rho_k$ started in $[1, P_k]$ (counting $R_{p_k}(\tau)$ as the remaining weight for each $\tau \in L_k$), and let $W^{\mathrm{tot}}(\rho, p_k) := \sum_{1 \le i \le p_k,\, c_i = 1} \mathrm{val}_\rho(\pi_i)$. Define
$$\Psi_k := W^{\mathrm{tot}}(\rho_k, P_k) - W^{\mathrm{tot}}(\rho, p_k) + \sum_{\tau \in D_k} \max\bigl(0,\, R_{p_k}(\tau) - 4MW\bigr).$$
Clearly $\Psi_0 = 0$.
- *Advancing $p_{k-1} \to p_k$:* newly spawned slaves in $(p_{k-1}, p_k]$ have identical runs and weights in $\rho_{k-1}$ and $\rho$; slaves in $L_{k-1}$ evolve identically; for each $\tau \in D_{k-1}$, $R(\tau)$ only decreases (dropping to $0$ upon termination), so $\max(0, R(\tau) - 4MW)$ never increases. Thus $\Psi_k' \le \Psi_{k-1}$.
- *Inserting $v_k$:* partition the change $\Psi_k - \Psi_k'$ over:
  1. $\tau \in L_k' \cap D_k$ (dropped from $L$ to $D$): its old run finishes in $v_k$ with weight $w_{v_k}(\tau)$, its remaining weight $R_{p_k}(\tau)$ leaves $W^{\mathrm{tot}}(\rho_k)$, and $\max(0, R_{p_k}(\tau) - 4MW)$ enters the sum over $D_k$.
     - If $R_{p_k}(\tau) < 4MW$ (inactive): by Lemma 2(a), $w_{v_k}(\tau) \le R_{p_k}(\tau)$, and $\max(0, R_{p_k}(\tau) - 4MW) = 0$, so net contribution $\le 0$.
     - If $R_{p_k}(\tau) \ge 4MW$ (active): $w_{v_k}(\tau) \le |v_k| W \le MW$, so net contribution $\le MW - R_{p_k}(\tau) + (R_{p_k}(\tau) - 4MW) = -3MW$.
     Since $L_k'$ has $N_k \ge 4M + 1$ active slaves and $|L_k| \le M$, at least $N_k - M \ge 3M + 1$ active slaves lie in $L_k' \cap D_k$, contributing $\le -(3M + 1) \cdot 3MW = -9M^2 W - 3MW$.
  2. $\tau \in L_k' \cap L_k$: its old run finishes in $v_k$ (weight $w_{v_k}(\tau) \le |v_k| W \le MW$), its old remaining ticket leaves $L$ ($-R_{p_k}(\tau)$), and its paired surviving birth adds $+R_{p_k}(\tau)$ back into $L$; the $-R_{p_k}(\tau) + R_{p_k}(\tau) = 0$ cancels, giving net contribution $\le +MW$.
  3. $\tau \in D_k' \cap L_k$: its ticket re-enters $L$ (adding $+R_{p_k}(\tau)$) and leaves $D$ (removing $\max(0, R_{p_k}(\tau) - 4MW)$); net contribution $= \min(R_{p_k}(\tau), 4MW) \le +4MW$.
  4. $\tau \in D_k' \cap D_k$: contribution $0$.
  5. Prefix weights accrued inside $v_k$ by **all** births in $v_k$ (both terminating and surviving to $P_k$): at most $|v_k| \le M$ births occur in $v_k$, each incurring weight $\le |v_k| W \le MW$ inside $v_k$, for a total contribution $\le +M^2 W$.

  Because $(L_k' \cap L_k) \sqcup (D_k' \cap L_k) = L_k$ has size $\le M$, terms (2)+(3) contribute $\le 4M^2 W$. Summing (1)–(5):
  $$\Psi_k - \Psi_k' \le (-9M^2 W - 3MW) + 4M^2 W + M^2 W = -4M^2 W - 3MW < 0.$$

Hence $\Psi_k \le 0$ for all $k$. Since every term $\max(0, R_{p_k}(\tau) - 4MW) \ge 0$, we obtain
$$W^{\mathrm{tot}}(\rho_k, P_k) \le W^{\mathrm{tot}}(\rho, p_k) \qquad \text{for every } k.$$

*Properties of the limit run $\rho^*$.* Because $p_1 < p_2 < \dots$, every finite prefix of $w^*$ stabilizes and is identical to $w_k$ for all sufficiently large $k$.
- **Acceptance & non-silent density:** Every $v_k$ visits $F_m$, takes a non-silent transition, and terminates all slaves alive at $P_k'$. (If the procedure stops after finitely many $k$, the tail coincides with $\rho$, which visits $F_m$ and non-silent transitions i.o. and terminates all slaves.) Thus $\rho^*$ is a valid simple accepting run!
- **Active-slave bound (2):** At any position $t \ge s_0$ in $\rho^*$: if $t \in [P_k', P_k]$, every slave alive before $P_k'$ finishes inside $v_k$ with remaining weight $\le |v_k| W \le MW < T$ (hence is inactive), and at most $|v_k| \le M \le 4M$ slaves were born in $[P_k', t]$; if $t \in (P_k, P_{k+1}')$, then $t$ was checked by the scan and had $\le 4M$ active slaves in $\rho_k$. Inserting $v_{k+1}, v_{k+2}, \dots$ only reduces or preserves the remaining weight of every slave that survives to $P_{k+1}'$: an active slave finishes inside $v_{k+1}$ with remaining weight $\le MW < T$, and an inactive slave has weight on $v_{k+1}$ at most its remaining weight in $\rho$ on $w[p_{k+1}+1..\infty)$ by Lemma 2(a), so it can never become active. Thus at most $4M$ active slaves exist at every $t \ge s_0$!
- **Value bound (1):** For every position $t$ in $w^*$ (lying in $[P_k', P_k]$ or $(P_k, P_{k+1}']$):
  - If $t \in [P_k', P_k]$: by non-negativity of weights, the partial sum of $\rho^*$ up to $t$ is $\le W^{\mathrm{tot}}(\rho_k, P_k) \le W^{\mathrm{tot}}(\rho, p_k)$ (note: every slave born in $[1, t]$ has its weight in $\rho^*$ bounded by its weight in $\rho_k$ because any future $v_j$ for $j > k$ only reduces or preserves the weight of every slave reaching $P_j'$ — inactive slaves satisfy Lemma 2(a), active slaves finish in $v_j$ with weight $\le MW < 4MW$!), while the number of non-silent steps up to $t$ in $\rho^*$ is $\ge$ that up to $p_k$ in $\rho$.
  - If $t \in (P_k, P_{k+1}']$ corresponding to $p \in (p_k, p_{k+1}]$: the partial sum up to $t$ in $\rho^*$ is $\le W^{\mathrm{tot}}(\rho_k, P_k) + \sum_{p_k < i \le p,\, c_i = 1} \mathrm{val}_\rho(\pi_i) \le W^{\mathrm{tot}}(\rho, p)$, while the number of non-silent steps up to $t$ in $\rho^*$ is $\ge$ that up to $p$ in $\rho$.
  Thus for every $t$ in $\rho^*$, its partial average is at most the partial average of $\rho$ at some position $p(t)$ with $p(t) \to \infty$ as $t \to \infty$ (proving $\limsup \rho^* \le \limsup \rho$), and conversely for every $p$ in $\rho$ there is $t(p)$ in $\rho^*$ (namely the image of $p$, or $P_k$ if $p = p_k$) whose partial average is $\le$ that of $\rho$ at $p$ (proving $\liminf \rho^* \le \liminf \rho$). $\square$

### Step 3: Singly-Exponential Simulating Automaton $\mathcal{B}$ (The `PSPACE` Collapse)

Construct a finite-state Büchi-like automaton $\mathcal{B}$ with non-negative integer transition weights $S_t \in \mathbb{N}$ and non-silent indicator $c_t \in \{0, 1\}$.

**State space.** Define:
$$H := \{0, 1, \dots, 4M\}, \qquad B_{\mathrm{lim}} := T + W = (4M + 1) W, \qquad V_{\mathcal{B}} := Q_m \times H^{Q_s'} \times \bigl(\{0, \dots, B_{\mathrm{lim}}\} \cup \{\infty\}\bigr)^{Q_s'}.$$
A state $x = (q_m, h, b) \in V_{\mathcal{B}}$ stores:
- $q_m \in Q_m$: current state of the master automaton $\mathcal{A}_{\mathrm{mas}}$;
- $h(q) \in \{0, \dots, 4M\}$: exact multiplicity of currently **active** slave runs at state $q \in Q_s'$ (enforcing the global cap $\sum_{q \in Q_s'} h(q) \le 4M$);
- $b(q) \in \{0, \dots, B_{\mathrm{lim}}, \infty\}$: the **minimum remaining budget** among all currently **inactive** (verifying) slave runs at state $q \in Q_s'$ (with $\infty$ meaning no inactive verifier occupies $q$).

**Size & bit-length.**
$$|V_{\mathcal{B}}| \le m \cdot (4M + 1)^s \cdot (B_{\mathrm{lim}} + 2)^s = 2^{\mathrm{poly}(|\mathcal{A}|)},$$
since $\log_2(4M + 1) = O(\log m + s \log s)$ and $\log_2(B_{\mathrm{lim}} + 2) = O(\log m + s \log s + \log W)$. Storing a single state $x \in V_{\mathcal{B}}$ takes only $O(s \log m + s^2 \log s + s \log W) = \mathrm{poly}(|\mathcal{A}|)$ bits!

**Initial state.** $x_0 = (q_{m,0}, \vec{0}, \vec{\infty})$, where $\vec{0}(q) = 0$ and $\vec{\infty}(q) = \infty$ for all $q \in Q_s'$.

**Transitions.** From $x = (q_m, h, b)$ on a guessed letter $a \in \Sigma$, $\mathcal{B}$ has a transition $(x, a, x', S, c)$ to $x' = (q_m', h', b')$ obtained in two sub-phases:

1. **Prefix-and-drain mode (reachability phase only):** Start in prefix mode tracking $(q_m, P)$ with $P \subseteq Q_s'$ (initially $(q_{m,0}, \emptyset)$). On each step $t \le s_0$, advance $q_m$ along a master transition, add $q_{0,j}$ if non-silent, and advance every state in $P$ along a guessed slave transition (dropping accepting sinks), with weight $S := 0, c := 0$. At a non-deterministically guessed switch step $s_0$, enter **simulation+drain mode** at state $(q_m(s_0), \vec{0}, \vec{\infty}, P_0)$ where $P_0 := P$, and thereafter run the simulation-mode transitions below while concurrently advancing $P$ via the same simple slave transitions (without adding newly spawned states to $P$; any state in $P \cap (\mathrm{supp}(h) \cup \mathrm{supp}(b) \cup \{q_{0,j}\})$ shares the same chosen transition to preserve simplicity!). Simulation mode proper starts once $P = \emptyset$ (requiring only $s$ extra bits during reachability; $V_{\mathcal{B}}$ itself is unchanged for $\gamma_1, \gamma_2$).
2. **Simulation mode:** Guess a master transition $(q_m, a, q_m')$ with label $\ell$ (silent $\bot$ or slave index $j \in \{1, \dots, k\}$), setting $c := 0$ if silent and $c := 1$ if non-silent.
   - *(Optional deactivation)* For each $q \in Q_s'$ with $h(q) > 0$, optionally guess a remaining budget $v_q \in \{0, \dots, T - 1\}$, add $h(q) \cdot v_q$ to an accumulator $S_{\mathrm{flush}}$ (initially $0$), update $\tilde b(q) := \min(b(q), v_q)$ and $\tilde h(q) := 0$ (otherwise keep $\tilde b(q) := b(q)$ and $\tilde h(q) := h(q)$).
   - *(Slave step)* For each $q \in Q_s'$ with $\tilde h(q) > 0$ or $\tilde b(q) < \infty$, guess a single transition $(q, a, q', w_q)$ of the corresponding slave automaton (enforcing simplicity!). Advance:
     - If $q'$ is an accepting sink, drop the slave; if $\tilde b(q) < \infty$, require $\tilde b(q) - w_q \ge 0$. (Add $\tilde h(q) \cdot w_q$ to $S_{\mathrm{step}}$, initially $0$.)
     - Otherwise, add $\tilde h(q)$ to $h'(q')$ and add $\tilde h(q) \cdot w_q$ to $S_{\mathrm{step}}$; if $\tilde b(q) < \infty$, require $\tilde b(q) - w_q \ge 0$ and update $b'(q') := \min(b'(q'), \tilde b(q) - w_q)$.
   - *(New spawn, if $c = 1$)* Let $q_{0,j}$ be the initial state of $\mathcal{B}_j$. Guess either:
     - **Active spawn:** guess a first transition $(q_{0,j}, a, q', w_0)$ of $\mathcal{B}_j$ (consistent with any existing choice at $q_{0,j}$ if $q_{0,j}$ is occupied!), add $w_0$ to $S_{\mathrm{step}}$, and if $q'$ is not accepting, add $1$ to $h'(q')$; OR
     - **Inactive spawn:** guess a budget $v_0 \in \{0, \dots, B_{\mathrm{lim}}\}$, add $v_0$ to $S_{\mathrm{flush}}$, guess a first transition $(q_{0,j}, a, q', w_0)$ (consistent if $q_{0,j}$ is occupied!), require $v_0 - w_0 \ge 0$, and if $q'$ is not accepting, update $b'(q') := \min(b'(q'), v_0 - w_0)$.
   - Enforce the cap $\sum_{q \in Q_s'} h'(q) \le 4M$, and set $S := S_{\mathrm{flush}} + S_{\mathrm{step}}$. Note $0 \le S \le S_{\max} := (4M + 1) W + (4M + 1) B_{\mathrm{lim}}$, whose bit-length is $\mathrm{poly}(|\mathcal{A}|)$.
   - (Note that $b'(q') \le B_{\mathrm{lim}}$ is preserved automatically because every weight $w_q \ge 0$!)

*(Minor check on simplicity when $\tilde h(q_{0,j}) = 0, \tilde b(q_{0,j}) = \infty$: no existing slave occupies $q_{0,j}$, so choosing a transition from $q_{0,j}$ is unconstrained. If $q_{0,j}$ is already occupied, both the existing slaves and the newly spawned slave share the same chosen transition $(q_{0,j}, a, q', w_0)$ — matching Step 1!)*

### Step 4: Exact Characterization by $(x, \gamma_1, \gamma_2)$ and $\mathrm{NPSPACE} = \mathrm{PSPACE}$ Decision Procedure

**Lemma 4 (Cycle-pair characterization).** *Given $\mathcal{A}$ and $\lambda = p/q$ ($p \ge 0, q \ge 1$), we have $\inf_{w \in \Sigma^\omega} \mathcal{L}_{\mathcal{A}}(w) \le \lambda$ (and in fact $\exists w \in \Sigma^\omega : \mathcal{L}_{\mathcal{A}}(w) \le \lambda$) if and only if there exists a state $x = (q_m, h, b) \in V_{\mathcal{B}}$ such that:*
1. **(Reachability)** $x$ *is reachable from $x_0$ in $\mathcal{B}$ (entering simulation mode at some step);*
2. **(Low-average simple cycle $\gamma_1$)** *there is a non-empty simple cycle $x \xrightarrow{\gamma_1} x$ in simulation mode of $\mathcal{B}$ with $c(\gamma_1) := \sum_{t \in \gamma_1} c_t \ge 1$ and $q \cdot S(\gamma_1) \le p \cdot c(\gamma_1)$ (for strict $< \lambda$, replace $\le$ by $<$);*
3. **(Accepting draining return $\gamma_2$)** *there is a path $x \xrightarrow{\gamma_2} x$ in simulation mode of $\mathcal{B}$ that visits some state with master component in $F_m$ and terminates every slave state in $D_0(x) := \{q \in Q_s' : h(q) > 0 \text{ or } b(q) < \infty\}$ (i.e., tracking the subset $D \subseteq Q_s'$ initialized to $D_0(x)$ along the slave transitions of $\gamma_2$, deleting states upon entering an accepting sink, and not adding newly spawned states, the path ends with $D = \emptyset$).*

*Proof.*

**($\Leftarrow$) Sufficiency.** Suppose $(x, \gamma_1, \gamma_2)$ satisfies (1)–(3), with prefix $x_0 \xrightarrow{u} x$ (let $s_{\mathrm{pref}}$ be the step where simulation mode begins). Define the infinite word and simulation run
$$\eta := u \cdot \prod_{r=1}^{\infty} \bigl(\gamma_1^r \, \gamma_2\bigr).$$
Let $w \in \Sigma^\omega$ be its input word, and let $\rho$ be the corresponding run of $\mathcal{A}$, using the master and slave transitions witnessed during prefix mode on $[1, s_0]$ and the simulation+drain phase on $[s_0+1, s_1]$ (where $P$ reaches $\emptyset$ at some $s_1 \ge s_0$, guaranteeing that every slave spawned in $[1, s_0]$ terminates in an accepting sink with finite total weight $C_{\mathrm{pref}}$), and switching to pure simulation transitions on $[s_1+1, \infty)$. Note that slaves spawned during $(s_0, s_1]$ are tracked in simulation mode from their birth onward, so every slave run spawned at $t \ge s_0 + 1$ satisfies the budget and draining guarantees below.

Now verify $\rho$ on $\eta$:
- **Master Büchi acceptance & infinitely many non-silent steps:** every $\gamma_2$ visits $F_m$, and every $\gamma_1$ has $c(\gamma_1) \ge 1$.
- **All slaves terminate and accept:** prefix slaves spawned in $[1, s_0]$ terminate by $s_1$ (when $P$ reaches $\emptyset$); every slave spawned at $t > s_0$ (during $(s_0, s_1]$, during $\gamma_1^r$, or during the preceding $\gamma_2$) is in some state of $D_0(x)$ at the start of the next $\gamma_2$ (if still alive then), and condition (3) guarantees it reaches an accepting sink during that $\gamma_2$.
- **Every inactive slave's actual remaining sum is $\le$ its flushed budget $v$:** when a slave deactivates (or spawns inactive) with budget $v$, its verifier enters $b$ with value $\le v$; every transition subtracts its actual transition weight $w_q$ while maintaining $b \ge 0$, and the slave reaches an accepting sink in finite time. Hence its actual remaining sum is $\le v$.
- **Value bound:** Take any position $K$ in simulation mode, lying inside block $r$ ($\gamma_1^r \gamma_2$). Partition all non-silent slave runs started in $[s_0+1, K]$:
  - those that terminated, deactivated, or spawned inactive by step $K$ have their full actual value $\mathrm{val}(\pi_i)$ bounded above by their contributions to $\sum_{t=s_0+1}^K S_t$;
  - those still **active** at step $K$ (at most $\sum_q h(q) \le 4M$ of them!) have their weights on $[i, K]$ already inside $\sum_{t=s_0+1}^K S_t$. Each such slave terminates by the end of **block $(r + 1)$'s $\gamma_2$** (at most $(r + 1)|\gamma_1| + 2|\gamma_2|$ steps after $K$, covering the case where $K$ lies inside block $r$'s $\gamma_2$ and a slave spawned there finishes in block $(r + 1)$'s $\gamma_2$), either staying active (paying $\le ((r + 1)|\gamma_1| + 2|\gamma_2|) W$ after $K$) or deactivating once with budget $v \le T - 1$ (paying $\le ((r + 1)|\gamma_1| + 2|\gamma_2|) W + T$ after $K$).

  Therefore, letting $C_{\mathrm{pref}}$ be the total actual weight of the finitely many slaves started in $[1, s_0]$:
  $$\sum_{1 \le i \le K,\, c_i = 1} \mathrm{val}(\pi_i) \le C_{\mathrm{pref}} + \sum_{t=s_0+1}^{K} S_t + 4M\bigl(((r + 1)|\gamma_1| + 2|\gamma_2|) W + T\bigr).$$
  Moreover, every completed copy of $\gamma_1$ contributes $S(\gamma_1) \le \lambda c(\gamma_1)$, there are at most $r$ occurrences of $\gamma_2$ and at most one incomplete copy of $\gamma_1$ plus $|u|$ prefix/drain steps, so:
  $$\sum_{t=s_0+1}^{K} S_t \le \lambda D_K + (|u| + r|\gamma_2| + |\gamma_1|) S_{\max}.$$
  Since $K$ lies in block $r$, $D_K \ge \frac{(r-1)r}{2} c(\gamma_1) \ge \frac{(r-1)r}{2}$. Dividing by $D_K$, the numerator of the excess term is $O_{\gamma_1,\gamma_2,M,W}(r)$ while the denominator is $\Omega(r^2)$, so the excess tends to $0$ as $K \to \infty$. Thus $\mathrm{val}(\rho) \le \lambda$ (for both $\limsup$ and $\liminf$); for strict threshold $< \lambda$, applying the same bound with $\lambda' := S(\gamma_1)/c(\gamma_1) < \lambda$ yields $\mathrm{val}(\rho) \le \lambda' < \lambda$.

**($\Rightarrow$) Necessity.** Suppose $\inf_{w \in \Sigma^\omega} \mathcal{L}_{\mathcal{A}}(w) \le \lambda$. First consider any single accepting run $\rho$ of $\mathcal{A}$ with $\mathrm{val}(\rho) \le \mu$ (for any rational $\mu \ge 0$). By Lemma 1 and Lemma 3, there is a simple accepting run $\rho^*$ on $w^*$ and a position $s_0$ past which at most $4M$ alive slaves at every position have remaining weight $\ge T$. Let $s_1 \ge s_0$ be a position by which all slaves started in $[1, s_0]$ have terminated (finite because every slave run is finite!).

Simulate $\rho^*$ in $\mathcal{B}$ using the prefix-and-drain phase of Step 3: run prefix mode on $[1, s_0]$ (tracking $P$ for all slaves born in $[1, s_0]$), switch to simulation+drain mode at $s_0$ at state $(q_m(s_0), \vec{0}, \vec{\infty}, A_{s_0})$, and continue draining $P$ via the same simple slave transitions (without adding new spawns to $P$) until $P = \emptyset$ at $s_1$ (finite because every slave run in $\rho^*$ is finite), keeping pure simulation mode on $[s_1+1, \infty)$.

During simulation mode from $s_0$ onward, whenever a slave run of $\rho^*$ is started at step $t > s_0$ (with first-step weight $w_0$ and post-first-step remaining weight $R_{\mathrm{rem}}$):
- if $R_{\mathrm{rem}} \ge T$, spawn it **active**;
- if $R_{\mathrm{rem}} < T$, spawn it **inactive** with exact budget $v_0 := w_0 + R_{\mathrm{rem}} \le W + T - 1 \le B_{\mathrm{lim}}$.
Whenever an active slave reaches a position where its remaining weight drops below $T$ (say to $R_{\mathrm{rem}} \le T - 1$), **deactivate** it immediately with exact budget $v_q := R_{\mathrm{rem}} \in \{0, \dots, T - 1\}$.

At every step $t > s_0$: (i) every active slave has remaining weight $\ge T$, so by Lemma 3(2), $\sum_q h(q) \le 4M$ holds everywhere; (ii) every inactive slave has exact remaining sum $\le b(q)$, so $b(q) - w_q \ge 0$ holds everywhere; (iii) all weights emitted in $S_t$ belong to slaves spawned in $[s_0+1, t]$, and each slave spawned in $[s_0+1, t]$ contributes at most its exact value $\mathrm{val}_{\rho^*}(\pi_i)$ (equality once it deactivates or terminates; at most $\mathrm{val}_{\rho^*}(\pi_i)$ while active, since weights $\ge 0$). Therefore, for every $K > s_0$:
$$\sum_{t=s_0+1}^{K} S_t \le \sum_{s_0 < i \le K,\, c_i = 1} \mathrm{val}_{\rho^*}(\pi_i).$$
Hence the infinite run $\eta$ of $\mathcal{B}$ satisfies $\mathrm{val}_{\mathcal{B}}(\eta) \le \mathrm{val}(\rho^*) \le \mu$ (for both $\limsup$ and $\liminf$).

Let $R \subseteq V_{\mathcal{B}}$ be the set of states visited infinitely often by $\eta$, and pick $K_0 > s_1$ so that $\eta[K_0..\infty)$ visits only states in $R$ (and has $P = \emptyset$). For every $x \in R$:
- $x$ is reachable from $x_0$ with $P = \emptyset$ (condition (1));
- picking any visit $t_1 \ge K_0$ to $x$, let $t_2 > t_1$ be large enough that $\eta$ visits $F_m$ in $(t_1, t_2]$ and every slave alive at $t_1$ terminates by $t_2$ (finite!), and let $t_3 \ge t_2$ be the next visit to $x$; then $\eta[t_1..t_3]$ satisfies condition (3)!

Now write $\mu = p'/q'$ ($q' \ge 1$) and $w_t := q' S_t - p' c_t \in \mathbb{Z}$. Suppose for contradiction that every simple non-silent cycle $\gamma_1$ in the induced subgraph of $\mathcal{B}$ on $R$ has $w(\gamma_1) \ge 1$. For any $K > K_0$, repeatedly strip simple cycles from $\eta[K_0..K]$; what remains is a simple path of length $< |V_{\mathcal{B}}|$. Every stripped silent cycle has $c = 0$ and $w = q' S \ge 0$; every stripped non-silent cycle has $c \in [1, |V_{\mathcal{B}}|]$ and $w \ge 1$, so $w \ge c / |V_{\mathcal{B}}|$. Summing over all stripped cycles and bounding the residual path by $|V_{\mathcal{B}}| p'$ gives:
$$\sum_{t=K_0+1}^{K} w_t \ge \frac{1}{|V_{\mathcal{B}}|} \bigl(D_K - D_{K_0} - |V_{\mathcal{B}}|\bigr) - |V_{\mathcal{B}}| p'.$$
Dividing by $D_K$ and taking $K \to \infty$ (since $D_K \to \infty$) yields $\liminf_{K \to \infty} \frac{1}{D_K} \sum_{t=1}^K w_t \ge \frac{1}{|V_{\mathcal{B}}|} > 0$, contradicting $\mathrm{val}_{\mathcal{B}}(\eta) \le \mu$ (for both $\limsup$ and $\liminf$)! Hence there exists a simple non-silent cycle $\gamma_1$ inside $R$ with $S(\gamma_1)/c(\gamma_1) \le \mu$; pick $x$ to be any vertex on $\gamma_1$.

Finally, if $\inf_{w} \mathcal{L}_{\mathcal{A}}(w) \le \lambda$, choose accepting runs $\rho^{(n)}$ with $\mathrm{val}(\rho^{(n)}) \le \lambda + 1/n$ for all $n \ge 1$. Each yields a valid triple $(x^{(n)}, \gamma_1^{(n)}, \gamma_2^{(n)})$ in the **same** finite automaton $\mathcal{B}$ with $S(\gamma_1^{(n)})/c(\gamma_1^{(n)}) \le \lambda + 1/n$. Because $\mathcal{B}$ has only finitely many simple cycles $\gamma_1$, some triple satisfies $S(\gamma_1)/c(\gamma_1) \le \lambda + 1/n$ for infinitely many $n$, hence $S(\gamma_1)/c(\gamma_1) \le \lambda$, i.e., $q S(\gamma_1) \le p c(\gamma_1)$. (For strict $< \lambda$, some run already has $\mathrm{val}(\rho) < \lambda$, giving $q S(\gamma_1) < p c(\gamma_1)$ directly.) $\square$

**Algorithm in $\mathrm{NPSPACE} = \mathrm{PSPACE}$.**
1. Guess a state $x = (q_m, h, b) \in V_{\mathcal{B}}$ ($O(\mathrm{poly}(|\mathcal{A}|))$ bits).
2. Verify **(1)** by non-deterministic reachability from $(q_{m,0}, \emptyset)$ (in prefix mode, guessing the step $s_0$ to add $P := A_{s_0}$ and switch to simulation mode) to $(x, \emptyset)$, storing only the current state, $P \subseteq Q_s'$, and a step counter up to $|Q_m| \cdot 2^s + |V_{\mathcal{B}}| \cdot 2^s$.
3. Verify **(2)** by non-deterministically walking from $x$ back to $x$ in simulation mode for $1 \le \ell \le |V_{\mathcal{B}}|$ steps, maintaining only the current state, step counter $\ell$, non-silent counter $c_{\mathrm{sum}} \in \{0, \dots, |V_{\mathcal{B}}|\}$, and exact integer running sum $\Delta := q S_{\mathrm{sum}} - p c_{\mathrm{sum}} \in [-|V_{\mathcal{B}}| p,\, |V_{\mathcal{B}}| q S_{\max}]$; accept this phase iff $c_{\mathrm{sum}} \ge 1$ and $\Delta \le 0$ (or $< 0$ for strict threshold) upon returning to $x$. (Any non-simple walk $x \to x$ with $c_{\mathrm{sum}} \ge 1$ and $\Delta \le 0$ decomposes into simple cycles summing to $\Delta \le 0$; since every all-silent cycle has $\Delta = q S \ge 0$, at least one simple non-silent cycle $\sigma$ in the decomposition satisfies $\Delta(\sigma) \le 0$, or $< 0$ for strict threshold. Picking any vertex $x'$ on $\sigma$, $x'$ is reachable from $x_0$ via $x_0 \to x \to x'$ with $P = \emptyset$ and admits the accepting draining return $\gamma_2' := (x' \to x) \cdot \gamma_2 \cdot (x \to x')$, since every surviving slave from $D_0(x')$ lands in $D_0(x)$ at $x$ and is then cleared by $\gamma_2$.)
4. Verify **(3)** by non-deterministic reachability from $(x, D_0(x), 0)$ to $(x, \emptyset, 1)$ in the product space $V_{\mathcal{B}} \times 2^{Q_s'} \times \{0, 1\}$, updating $D$ via the slave transitions (without adding newly spawned states, dropping accepting sinks) and flipping the bit from $0$ to $1$ whenever a state with $q_m' \in F_m$ is visited.

Every phase stores $O(\log |V_{\mathcal{B}}| + \log(p + q) + \log S_{\max} + s) = \mathrm{poly}(|\mathcal{A}| + |\lambda|)$ bits! By Savitch's theorem, $\mathrm{NPSPACE} = \mathrm{PSPACE}$, completing Part 1. $\square$

---

## Proof of Part 2 (Deterministic Universality in $\mathrm{PSPACE}$)

Let $\mathcal{A}$ be a **deterministic** $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automaton (so every word $w \in \Sigma^\omega$ has at most one run, and every slave recognizes a prefix-free language; normalize weights to $\{0,\dots,W\}$ and $\lambda = p/q$ as in Step 0). Universality ($\forall w \in \Sigma^\omega : \mathcal{L}_{\mathcal{A}}(w) \le \lambda$) fails iff there exists $w \in \Sigma^\omega$ such that at least one of the following holds:

1. **No accepting run on $w$:** either the unique master run gets stuck, never visits $F_m$ again, takes only finitely many non-silent transitions, or spawns a slave run that gets stuck or runs forever without hitting an accepting state. In a deterministic automaton, this is equivalent to reachability/cycle existence in $Q_m \times 2^{Q_s'}$ (size $m \cdot 2^s$): either reaching a deadlocked $(q_m, A)$ (meaning there exists $a \in \Sigma$ with no outgoing transition from $q_m$, from some $q \in A$, or from the initial state $q_{0,j}$ of the slave spawned by the unique master $a$-transition), or reaching a cycle from $(q_m, A)$ that (i) avoids $F_m$, (ii) takes only silent steps, or (iii) contains a cycle of a non-accepting slave state tracked in $Q_s'$ (add one active-token state $q^* \in Q_s'$ to track a single slave that never hits an accepting sink). All checkable in $\mathrm{NPSPACE} = \mathrm{PSPACE}$.
2. **Every slave terminates in $\le m \cdot s \cdot 2^{s-1}$ steps (automatic from Step 1 — works identically for both $\limsup$ and $\liminf$!):** Once Step 1 confirms $L(\mathcal{A}) = \Sigma^\omega$ (and dead outgoing edges from $F_j$ have been deleted in Step 0, preserving determinism and prefix-freeness), let $F_s := \bigsqcup_{j=1}^k F_j$ and $s' := |Q_s' \setminus F_s|$. Because $L(\mathcal{A}) = \Sigma^\omega$, we have $F_s \neq \emptyset$ (assuming at least one non-silent transition exists; otherwise the automaton is trivially constant with no slave runs), so $s' \le s - 1$. No reachable non-accepting triple $(q_m, A, q_\tau)$ with $q_\tau \in A \subseteq Q_s' \setminus F_s$ can repeat along any active slave run $\tau$ before reaching an accepting sink: if $(q_m(a), A_a, q_\tau(a)) = (q_m(b), A_b, q_\tau(b))$ for $a < b$, then pumping the subword $y := w[a+1..b]$ produces the infinite word $w[1..a] y^\omega \in \Sigma^\omega$ whose unique run traps $\tau$ forever in non-accepting states, contradicting $L(\mathcal{A}) = \Sigma^\omega$! There are at most $m \cdot s' \cdot 2^{s'-1}$ distinct non-accepting intermediate positions (or $0$ if $s' = 0$), so including the final transition into an accepting sink, **every** slave run of $\mathcal{A}$ on **every** word $w \in \Sigma^\omega$ terminates in at most
   $$m \cdot s' \cdot 2^{s'-1} + 1 \le m \cdot s \cdot 2^{s-1}$$
   transitions (for $s = 1$, $s' = 0$ gives $1 \le m$; for $s \ge 2$, $s' \le s - 1$ gives $m(s-1)2^{s-2} + 1 \le m s 2^{s-1}$ for all $m \ge 1$). Hence every slave returns a value in $\{0, 1, \dots, B\}$, where $B := W \cdot m \cdot s \cdot 2^{s-1}$ (with $\log_2 B = O(\log W + \log m + s) = \mathrm{poly}(|\mathcal{A}|)$).
3. **$\exists w \in \Sigma^\omega$ with accepting run of value $> \lambda$ (or $\ge \lambda$ for strict universality):** Define the **exact-value automaton** $\mathcal{B}_{\mathrm{exact}}$ on state space
   $$V_{\mathrm{exact}} := Q_m \times \bigl(\{0, \dots, B\} \cup \{\bot\}\bigr)^{Q_s'}$$
   (size $m \cdot (B+2)^s = 2^{\mathrm{poly}(|\mathcal{A}|)}$), where $b(q) \in \{0, \dots, B\}$ stores the **exact** remaining sum of every slave currently in state $q$ (possible because $\mathcal{A}$ is deterministic, so all slaves in $q$ follow the exact same suffix and have identical remaining sums!). On each non-silent transition spawning $\mathcal{B}_j$ at $q_{0,j}$: guess its exact return value $v \in \{0, \dots, B\}$ (if $q_{0,j}$ was already occupied before stepping, enforce agreement $b(q_{0,j}) = v$), emit $S_t := v$ immediately (zero lag!), step every occupied $q$ (including $q_{0,j}$) via the deterministic slave transition $(q, a, q', w_q)$ checking $b(q) - w_q \ge 0$ (and $b(q) - w_q = 0$ if $q' \in F_s$ — in particular, if the newly spawned slave accepts in $1$ step, enforce $v - w_0 = 0$), and enforce agreement whenever two states enter the same non-accepting $q'$. (On silent transitions, emit $S_t := 0, c_t := 0$.)

   Because $S_t = \mathrm{val}(\pi_t)$ holds **step-for-step** with zero lag from step $1$ onward (no prefix skip is needed, since Step 2 bounds every slave run), there is an accepting run of $\mathcal{A}$ with value $> \lambda$ (resp. $\ge \lambda$, negating strict universality $\forall w : \mathcal{L}_{\mathcal{A}}(w) < \lambda$) iff $\mathcal{B}_{\mathrm{exact}}$ has a state $x$ reachable from $(q_{m,0}, \vec{\bot})$, a non-silent cycle $\gamma_1 : x \to x$ with $q S(\gamma_1) - p c(\gamma_1) > 0$ (resp. $\ge 0$; any non-simple walk with $c \ge 1$ and $\Delta > 0$ [resp. $\ge 0$] decomposes into simple cycles where at least one non-silent simple cycle has $\Delta > 0$ [resp. $\ge 0$], since all-silent cycles have $c = 0, \Delta = 0$, and on $u \prod_{r=1}^\infty (\gamma_1^r \gamma_2)$ both $\liminf$ and $\limsup$ equal $S(\gamma_1)/c(\gamma_1)$), and a draining accepting return $\gamma_2 : x \to x$ visiting $F_m$ and clearing $D_0(x) = \{q : b(q) \ne \bot\}$. (For the converse, if $\mathrm{val}(\eta) > \lambda$ [resp. $\ge \lambda$], not every simple non-silent cycle in $R$ can satisfy $q S(\gamma_1) - p c(\gamma_1) \le 0$ [resp. $< 0$], because otherwise stripping cycles leaves a path of length $< |V_{\mathrm{exact}}|$ and $\sum w_t \le |V_{\mathrm{exact}}| q B$ [resp. $\sum w_t \le -D_K/|V_{\mathrm{exact}}| + O(1)$], contradicting $\limsup \sum w_t / D_K > 0$ [resp. $\ge 0$]!) Note also that $\mathrm{PSPACE} = \mathrm{coPSPACE}$, so checking the negation of universality is in $\mathrm{PSPACE}$. $\square$

*(Remark on non-deterministic functional universality, part (2) of `thm:limavgsum` in `1504.06117v1`: Given any functional $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automaton whose unweighted language is $\Sigma^\omega$ and which satisfies condition (1) of `report.tex` L1604, the exact same $\mathcal{B}_{\mathrm{exact}}$ construction decides $\exists w : \mathcal{L}_{\mathcal{A}}(w) > \lambda$ in $\mathrm{PSPACE}$ because simple runs preserve functionality and every accepting run on $w$ shares the same value. We intentionally do **not** claim full non-deterministic functional universality without independently verifying whether unweighted language universality of non-deterministic functional NWAs is in $\mathrm{PSPACE}$, as `report.tex` L1165 asserts without proof.)*

---

## Verification

See [verify.py](verify.py) (zero-float exact integer/`Fraction` stdlib verification, AST-checked):
- **Suite 1:** Exact integer polynomial bit-length bounds for $C^{**}, M, T, B_{\mathrm{lim}}, |V_{\mathcal{B}}|$ and exact step-by-step check of the potential inequality $\Delta\Psi \le (-9M^2 W - 3MW) + 4M^2 W + M^2 W = -4M^2 W - 3MW < 0$ across parameter grids $(m, s, W)$.
- **Suite 2:** Randomized exact execution of Lemma 2's $(q_m, A, \phi_t, g_t)$ cycle-deletion shortening on deterministic $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata with merges, deaths, spawns, silent steps, and binary weights — verifying $|v| \le (s+3) C^{**}$, $w_v(q) \le w_{w[1..j-p]}(q)$, and $\mu_v(q) \le \mu_p(q)$, plus explicit negative tests showing dropping $\phi_t$ breaks $w_v \le w$ and dropping $g_t$ breaks $\mu_v \le \mu_p$.
- **Suite 3:** Full end-to-end exact construction of $\mathcal{B}$ on Chatterjee–Henzinger–Otop's `Example~\ref{e:OptimalUnbounded2}` (`report.tex` L2410–2427) plus a multi-slave merging/silent-transition/binary-weight automaton: finds exact optimal $(x, \gamma_1, \gamma_2)$ with ratio `3/2`, simulates the true $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automaton $\mathcal{A}$ on $u \prod_{r=1}^R (\gamma_1^r \gamma_2)$ and verifies exact convergence to `3/2` against the $O(r)/r^2$ bound (contrasting with `b a^{2^k-1} b` staying at `5/2`), and tests $\mathcal{B}_{\mathrm{exact}}$ step-for-step equality against $\mathcal{A}$ on a deterministic bounded-return instance.
- **Suite 4:** Edge cases (all-silent cycles rejected, $W=0$, strict $<$ vs $\le$, $\liminf$ vs $\limsup$, prefix draining $P \to \emptyset$, and binary-weight scaling via LCM) and zero-float AST audit.

---

## References

1. K. Chatterjee, T. A. Henzinger, and J. Otop, *Nested Weighted Automata*, in *Proc. 30th Annual ACM/IEEE Symposium on Logic in Computer Science (LICS 2015)*, pp. 725–737, IEEE, 2015 (`doi:10.1109/lics.2015.72`, `arXiv:1504.06117v1`).
2. K. Chatterjee, T. A. Henzinger, and J. Otop, *Nested Weighted Automata*, *ACM Trans. Comput. Log.* **18**(4), Art. 31, pp. 31:1–31:44, 2017 (`doi:10.1145/3152769`).
3. K. Chatterjee, T. A. Henzinger, and J. Otop, *Nested Weighted Limit-Average Automata of Bounded Width*, in *Proc. 41st International Symposium on Mathematical Foundations of Computer Science (MFCS 2016)*, *LIPIcs* **58**, pp. 24:1–24:14, 2016 (`doi:10.4230/LIPIcs.MFCS.2016.24`, `arXiv:1606.03598v1`).
4. D. Kozen, *Lower bounds for natural proof systems*, in *Proc. 18th Annual Symposium on Foundations of Computer Science (FOCS 1977)*, pp. 254–266, IEEE, 1977 (`doi:10.1109/SFCS.1977.16`).

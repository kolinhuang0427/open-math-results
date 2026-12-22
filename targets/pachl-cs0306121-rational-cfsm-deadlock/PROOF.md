# Proof: Deadlock-Freedom for CFSM Protocols with the Rational Channel Property Is Undecidable

**Target:** Jan K. Pachl, *Reachability problems for communicating finite state machines* (University of Waterloo CS-82-12, May 1982; `arXiv:cs/0306121v2`), Problem 9.2 (lines 2631–2635).

**Theorem.** There is **no** algorithm that, given an arbitrary CFSM protocol $\mathcal{P}$ satisfying the rational channel property, decides whether $\mathcal{P}$ is deadlock-free. In fact, the problem is $\Pi^0_1$-complete (its complement, reachability of a deadlocked global state under the rational channel property, is $\Sigma^0_1$-complete).

*(We follow Pachl's exact sign convention from Section 3: for an edge $\xi \in E$ with tail $-\xi$ and head $+\xi$, `-b` denotes **sending** $b$ on $\xi$ at node $-\xi$, appending $b$ on the right, and `+b` denotes **receiving** $b$ from $\xi$ at node $+\xi$, removing $b$ from the left. A state $p \in K_j$ is a **receive state** if it has no outgoing send transition $p \xrightarrow{-b}$. A global state $(S, C)$ is **deadlocked** if every state in $S$ is a receive state and $C = C^0 = (\lambda, \dots, \lambda)$.)*

---

## 1. Upper Bound ($\Pi^0_1$)

A CFSM protocol $\mathcal{P}$ is deadlock-free iff no finite sequence of transitions from $(S^0, C^0)$ leads to a global state $(S, C^0)$ where every coordinate of $S$ is a receive state. Since checking whether a finite sequence of transitions is valid and terminates at a deadlocked global state is decidable, deadlock-freedom is $\Pi^0_1$.

---

## 2. Reduction from Binary Post's Correspondence Problem

Let $\Sigma = \{a, b\}$. Recall that **binary Post's Correspondence Problem (PCP)** asks, given a finite nonempty list $\mathcal{I} = \{(u_1, v_1), \dots, (u_k, v_k)\}$ of pairs of nonempty strings $u_i, v_i \in \Sigma^+$, whether there exist $m \ge 1$ and indices $i_1, \dots, i_m \in \{1, \dots, k\}$ such that
$$u_{i_1} u_{i_2} \cdots u_{i_m} = v_{i_1} v_{i_2} \cdots v_{i_m}.$$
Binary PCP with nonempty strings is undecidable ($\Sigma^0_1$-complete): Post (1946) proved undecidability of general PCP over arbitrary finite alphabets, and reducing to $\Sigma = \{a, b\}$ follows by standard prefix-free binary encoding (e.g., mapping the $r$-th alphabet symbol $c_r \mapsto a b^r$).

Given $\mathcal{I}$, we construct a CFSM protocol $\mathcal{P}_{\mathcal{I}}$ as follows.

### 2.1 Communication Graph and Disjoint Alphabets

- Nodes: $N = \{0, 1\}$.
- Edges: $E = \{\alpha, \beta, \delta, \gamma, \eta\}$ with
  $$-\alpha = -\beta = -\delta = 1, \quad +\alpha = +\beta = +\delta = 0,$$
  $$-\gamma = -\eta = 0, \quad +\gamma = +\eta = 1.$$
  *(Note: $G = (N, E)$ is a finite directed graph under Pachl's definition in Section 3, which allows parallel edges as in Example 9.1. See Section 5 for a variant with no parallel edges.)*
- Pairwise disjoint finite channel alphabets:
  $$M_\alpha = \{a_\alpha, b_\alpha, \$_\alpha\}, \quad M_\beta = \{a_\beta, b_\beta, \$_\beta\}, \quad M_\delta = \{g\}, \quad M_\gamma = \{f\}, \quad M_\eta = \{h\}.$$
  Set $\Sigma_\alpha = \{a_\alpha, b_\alpha\}$ and $\Sigma_\beta = \{a_\beta, b_\beta\}$, and define the length-preserving bijections $\iota_\alpha : \Sigma^* \to \Sigma_\alpha^*$ ($a \mapsto a_\alpha, b \mapsto b_\alpha$) and $\iota_\beta : \Sigma^* \to \Sigma_\beta^*$ ($a \mapsto a_\beta, b \mapsto b_\beta$).

We write channel contents in order $(\alpha, \beta, \delta, \gamma, \eta) \in M := M_\alpha^* \times M_\beta^* \times M_\delta^* \times M_\gamma^* \times M_\eta^*$.

### 2.2 Machine $F_1$ (Sender / Flooder)

The input alphabet of $F_1$ is $\Sigma_1 = \{-x : x \in M_\alpha \cup M_\beta \cup M_\delta\} \cup \{+f, +h\}$ (with $F_1$ having no transitions labeled `+h`; since $+\eta = 1$, Pachl Section 3 requires $+h \in \Sigma_1$). The home state is $h_1 = q_0$. Its state set $K_1$ contains the distinguished states $q_0, q_1, q_{\text{end}}, q_{\text{flood}}$, plus the Phase 1 generator states described below.

**Phase 1 (Generator).** All transitions in Phase 1 send on $\alpha, \beta$ (and on $\delta$ only upon entering $q_{\text{end}}$); none touches $\gamma$ or $\eta$. There are three disjoint generator branches leaving $q_0$, each terminating at $q_{\text{end}}$ via a final send `-g` on $\delta$:

1. **PCP branch** (generates $R_{\mathcal{I}} \cdot (\$_\alpha, \$_\beta)$, where $R_{\mathcal{I}} = \{(\iota_\alpha(u_{i_1}\cdots u_{i_m}), \iota_\beta(v_{i_1}\cdots v_{i_m})) : m \ge 1,\; i_1,\dots,i_m \in [k]\}$):
   - Include state $q_1$.
   - For each $i \in \{1, \dots, k\}$, let $w_i = -\iota_\alpha(u_i)\,-\iota_\beta(v_i) \in \Sigma_1^+$ (note $|w_i| = |u_i| + |v_i| \ge 2$). Add a directed path of fresh intermediate states from $q_0$ to $q_1$ labeled $w_i$, and a directed path of fresh intermediate states from $q_1$ to $q_1$ labeled $w_i$.
   - Add fresh states $q_{1,\$}, q_{1,g}$ and transitions $q_1 \xrightarrow{-\$_\alpha} q_{1,\$} \xrightarrow{-\$_\beta} q_{1,g} \xrightarrow{-g} q_{\text{end}}$.

2. **Unequal-string branch** (generates $R_{\neq} \cdot (\$_\alpha, \$_\beta)$, where $R_{\neq} = \{(\iota_\alpha(u), \iota_\beta(v)) : u, v \in \Sigma^*,\; u \neq v\}$):
   - Add fresh states $n_0, n_{0,a}, n_{0,b}, m_{a,b}, m_{b,a}, n_{\text{free}}, n_\alpha, n_\beta, q_{\text{exit},\beta}, q_{\text{exit},g}$.
   - Common prefix: for each $c \in \{a, b\}$, add $q_0 \xrightarrow{-c_\alpha} n_{0,c}$, $n_0 \xrightarrow{-c_\alpha} n_{0,c}$, and $n_{0,c} \xrightarrow{-c_\beta} n_0$.
   - Divergence: from both $s \in \{q_0, n_0\}$, add:
     - $s \xrightarrow{-a_\alpha} m_{a,b} \xrightarrow{-b_\beta} n_{\text{free}}$ and $s \xrightarrow{-b_\alpha} m_{b,a} \xrightarrow{-a_\beta} n_{\text{free}}$ (first mismatch);
     - $s \xrightarrow{-a_\alpha} n_\alpha$ and $s \xrightarrow{-b_\alpha} n_\alpha$ ($\alpha$ strictly longer);
     - $s \xrightarrow{-a_\beta} n_\beta$ and $s \xrightarrow{-b_\beta} n_\beta$ ($\beta$ strictly longer).
   - Tails:
     - at $n_{\text{free}}$: self-loops $-a_\alpha, -b_\alpha, -a_\beta, -b_\beta$, and edge $n_{\text{free}} \xrightarrow{-\$_\alpha} q_{\text{exit},\beta}$;
     - at $n_\alpha$: self-loops $-a_\alpha, -b_\alpha$, and edge $n_\alpha \xrightarrow{-\$_\alpha} q_{\text{exit},\beta}$;
     - at $n_\beta$: self-loops $-a_\beta, -b_\beta$, and edge $n_\beta \xrightarrow{-\$_\alpha} q_{\text{exit},\beta}$.
   - Exit: $q_{\text{exit},\beta} \xrightarrow{-\$_\beta} q_{\text{exit},g} \xrightarrow{-g} q_{\text{end}}$.

3. **Missing-$\$$ branch** (generates $(\Sigma_\alpha^* \times \Sigma_\beta^*) \cup (\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*) \cup (\Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta)$):
   - Add fresh states $n_{\text{no\$}}, n_{1\alpha}, n_{1\beta}$.
   - Direct empty exit: $q_0 \xrightarrow{-g} q_{\text{end}}$.
   - Into $n_{\text{no\$}}$: for each $c \in \{a, b\}$, add $q_0 \xrightarrow{-c_\alpha} n_{\text{no\$}}$ and $q_0 \xrightarrow{-c_\beta} n_{\text{no\$}}$; add self-loops $-a_\alpha, -b_\alpha, -a_\beta, -b_\beta$ on $n_{\text{no\$}}$; add $n_{\text{no\$}} \xrightarrow{-g} q_{\text{end}}$.
   - Into $n_{1\alpha}$: add $q_0 \xrightarrow{-\$_\alpha} n_{1\alpha}$ and $n_{\text{no\$}} \xrightarrow{-\$_\alpha} n_{1\alpha}$; add self-loops $-a_\beta, -b_\beta$ on $n_{1\alpha}$; add $n_{1\alpha} \xrightarrow{-g} q_{\text{end}}$.
   - Into $n_{1\beta}$: add $q_0 \xrightarrow{-\$_\beta} n_{1\beta}$ and $n_{\text{no\$}} \xrightarrow{-\$_\beta} n_{1\beta}$; add self-loops $-a_\alpha, -b_\alpha$ on $n_{1\beta}$; add $n_{1\beta} \xrightarrow{-g} q_{\text{end}}$.

Let $K_1^{\text{ph1}} := K_1 \setminus \{q_{\text{end}}, q_{\text{flood}}\}$. Notice every $q \in K_1^{\text{ph1}}$ has at least one outgoing send transition (so is **not** a receive state), no transition in Phase 1 returns to $q_0$, and every transition into $q_{\text{end}}$ from $K_1^{\text{ph1}}$ has label `-g` (and no other Phase 1 transition sends `-g`).

**Phase 2/3 (Wait and Flood):**
- From $q_{\text{end}}$: the **only** outgoing transition is $q_{\text{end}} \xrightarrow{+f} q_{\text{flood}}$. Thus $q_{\text{end}}$ is a **receive state**.
- From $q_{\text{flood}}$:
  - self-loops $-x$ for every $x \in M_\alpha \cup M_\beta \cup M_\delta$ (so $q_{\text{flood}}$ is **not** a receive state);
  - transitions $q_{\text{flood}} \xrightarrow{+f} q$ for **every** $q \in K_1$ (including $q = q_{\text{end}}$ and $q = q_{\text{flood}}$).

### 2.3 Machine $F_0$ (Checker / Trigger)

The input alphabet of $F_0$ is $\Sigma_0 = \{+x : x \in M_\alpha \cup M_\beta \cup M_\delta\} \cup \{-f, -h\}$. The state set is
$$K_0 = \{r_{\text{wait}}, r_0, r_a, r_b, r_\$, r_{\text{dead}}, r_{\text{win}}\},$$
with home state $h_0 = r_{\text{wait}}$ and transitions:
- $r_{\text{wait}}$: only $r_{\text{wait}} \xrightarrow{+g} r_0$.
- $r_0$: $r_0 \xrightarrow{-h} r_0$, $r_0 \xrightarrow{+a_\alpha} r_a$, $r_0 \xrightarrow{+b_\alpha} r_b$, $r_0 \xrightarrow{+\$_\alpha} r_\$$.
- $r_c$ ($c \in \{a, b\}$): $r_c \xrightarrow{-h} r_c$, $r_c \xrightarrow{+c_\beta} r_0$.
- $r_\$$: $r_\$ \xrightarrow{-h} r_\$$, $r_\$ \xrightarrow{+\$_\beta} r_{\text{dead}}$, $r_\$ \xrightarrow{+\$_\beta} r_{\text{win}}$.
- $r_{\text{dead}}$: only $r_{\text{dead}} \xrightarrow{+\$_\alpha} r_{\text{dead}}$ (no send transitions $\implies$ **receive state**).
- $r_{\text{win}}$: $r_{\text{win}} \xrightarrow{-f} r_{\text{win}}$, $r_{\text{win}} \xrightarrow{-h} r_{\text{win}}$, $r_{\text{win}} \xrightarrow{-f} r_0$.

Notice: the **only** receive state in $K_0 \setminus \{r_{\text{wait}}\}$ is $r_{\text{dead}}$, and the **only** receive state in $K_1$ is $q_{\text{end}}$. Also $r_{\text{wait}}$ has no incoming transitions.

Clearly $\mathcal{P}_{\mathcal{I}}$ is finite and effectively computable from $\mathcal{I}$ in polynomial time.

---

## 3. Exact Characterization of Phase 1 Outputs

Let $R_q \subseteq M_\alpha^* \times M_\beta^*$ be the set of channel-content pairs emitted along directed paths in the Phase 1 subgraph (i.e., using only transitions from $K_1^{\text{ph1}}$ to $K_1^{\text{ph1}}$) from $q_0$ to $q$, and let $R_{\text{end}} \subseteq M_\alpha^* \times M_\beta^*$ be the set of pairs emitted along paths in Phase 1 from $q_0$ to $q_{\text{end}}$.

**Lemma 1.**
1. For every $q \in K_1^{\text{ph1}}$, $R_q$ is a rational relation in $M_\alpha^* \times M_\beta^*$.
2. $$R_{\text{end}} = \big(R_{\mathcal{I}} \cup R_{\neq}\big) \cdot \{(\$_\alpha, \$_\beta)\} \;\cup\; (\Sigma_\alpha^* \times \Sigma_\beta^*) \;\cup\; (\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*) \;\cup\; (\Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta),$$
   which is a rational relation in $M_\alpha^* \times M_\beta^*$.

*Proof.*
1. Interpret the Phase 1 subgraph as a finite automaton over the product monoid $M_\alpha^* \times M_\beta^*$ by relabeling each `-x` ($x \in M_\alpha$) as $(x, \lambda)$ and each `-y` ($y \in M_\beta$) as $(\lambda, y)$. By Kleene's theorem for finite automata over arbitrary monoids (Eilenberg 1974, Vol. A, Ch. VII; Berstel 1979, Ch. III, §2), the set $R_q$ accepted at state $q$ is rational.
2. Check each of the three disjoint branches from $q_0$ to $q_{\text{end}}$:
   - Branch 1 emits precisely $R_{\mathcal{I}} \cdot \{(\$_\alpha, \$_\beta)\}$, because $q_0 \to q_1$ forces at least one tile ($m \ge 1$), $q_1 \to q_1$ appends any finite sequence of tiles, and $q_1 \to q_{1,\$} \to q_{1,g} \to q_{\text{end}}$ appends $(\$_\alpha, \$_\beta)$ and sends `g`. Note $R_{\mathcal{I}} = F^+$ where $F = \{(\iota_\alpha(u_i), \iota_\beta(v_i)) : 1 \le i \le k\}$ is finite, so $R_{\mathcal{I}} \cdot \{(\$_\alpha, \$_\beta)\}$ is rational.
   - Branch 2 emits precisely $R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\}$: given $u, v \in \Sigma^*$ with $u \neq v$, let $p$ be their longest common prefix. Then either $u = p a u', v = p b v'$ or $u = p b u', v = p a v'$ (handled via $m_{a,b}$ / $m_{b,a}$ and $n_{\text{free}}$), or $u = p c u', v = p$ (handled via $n_\alpha$), or $u = p, v = p c v'$ (handled via $n_\beta$), with $p$ emitted along the $q_0 \to n_0 \to \dots \to n_0$ prefix loop (or empty at $q_0$). Conversely, every path through Branch 2 emits a pair in $R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\}$ (since the prefixes match up to a strict mismatch or unequal termination, and no later letter removes that witness). And $R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\}$ is explicitly rational:
     $$R_{\neq} = P^* \cdot \Big(\{(a_\alpha, b_\beta), (b_\alpha, a_\beta)\} \cdot (\Sigma_\alpha^* \times \Sigma_\beta^*) \;\cup\; (\Sigma_\alpha^+ \times \{\lambda\}) \;\cup\; (\{\lambda\} \times \Sigma_\beta^+)\Big)$$
     where $P = \{(a_\alpha, a_\beta), (b_\alpha, b_\beta)\}$.
   - Branch 3 emits: $(\lambda, \lambda)$ via $q_0 \xrightarrow{-g} q_{\text{end}}$; every nonempty $(u, v) \in \Sigma_\alpha^* \times \Sigma_\beta^*$ via $n_{\text{no\$}}$; every $(u \$_\alpha, v) \in \Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*$ via $n_{1\alpha}$ (with $u = \lambda$ directly from $q_0$, and $u \in \Sigma_\alpha^+$ via $n_{\text{no\$}}$); and every $(u, v \$_\beta) \in \Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta$ via $n_{1\beta}$. All three sets are recognizable (hence rational).

A finite union of rational relations is rational. $\square$

**Lemma 2 (Reachability with $F_0$ in $r_{\text{wait}}$).** For every instance $\mathcal{I}$ (whether YES or NO) and every $q \in K_1$, the reachable channel relation $\mathcal{L}(q, r_{\text{wait}}) \subseteq M$ equals:
- $R_q \times \{\lambda\} \times \{\lambda\} \times \{\lambda\}$ if $q \in K_1^{\text{ph1}}$;
- $R_{\text{end}} \times \{g\} \times \{\lambda\} \times \{\lambda\}$ if $q = q_{\text{end}}$;
- $\emptyset$ if $q = q_{\text{flood}}$.

In particular, $\mathcal{L}(q, r_{\text{wait}})$ is rational for every $q \in K_1$.

*Proof.* Since $r_{\text{wait}}$ has no incoming transitions in $F_0$, any run ending in composite state $(q, r_{\text{wait}})$ contains zero transitions of $F_0$. Therefore $\gamma = \lambda$ and $\eta = \lambda$ throughout the run, so $F_1$ can never execute any `+f` transition and remains in $K_1^{\text{ph1}} \cup \{q_{\text{end}}\}$. Furthermore, $F_1$ cannot leave $q_{\text{end}}$ without `+f`, and sends `g` on $\delta$ precisely on the unique final step into $q_{\text{end}}$. Thus the exact reachable channel tuples at $(q, r_{\text{wait}})$ are as stated. Concatenating a rational relation in $M_\alpha^* \times M_\beta^*$ with the singleton $\{(\lambda, \lambda, \lambda)\}$ or $\{(g, \lambda, \lambda)\}$ preserves rationality. $\square$

**Lemma 3 (Entry to $r_{\text{dead}}$ and $r_{\text{win}}$).** For any run from $(S^0, C^0)$ in which $F_0$ has not previously visited $r_{\text{win}}$:
1. $F_0$ stays in $r_{\text{wait}}$ until $F_1$ enters $q_{\text{end}}$ (sending `g` on $\delta$), and after $F_0$ receives `+g` (moving to $r_0$), the channel contents $(\alpha, \beta, \delta, \gamma, \eta)$ before any further $F_0$ reads on $\alpha, \beta$ belong to $R_{\text{end}} \times \{\lambda\} \times \{\lambda\} \times \{h\}^*$.
2. $F_0$ can transition $r_\$ \xrightarrow{+\$_\beta} r_{\text{dead}}$ or $r_\$ \xrightarrow{+\$_\beta} r_{\text{win}}$ if and only if $\mathcal{I}$ has a solution.

*Proof.*
1. Prior to visiting $r_{\text{win}}$, no `-f` is ever sent, so $\gamma = \lambda$ and $F_1$ never leaves $K_1^{\text{ph1}} \cup \{q_{\text{end}}\}$. Since `g` is sent exactly once, on entry to $q_{\text{end}}$, $F_0$ cannot leave $r_{\text{wait}}$ until $F_1$ is at $q_{\text{end}}$ with $(\alpha, \beta) \in R_{\text{end}}$ and $\delta = g$. Once $F_0$ takes `+g`, we have $\delta = \lambda$, $F_1$ remains stuck at $q_{\text{end}}$, and $F_0$ can only consume matching pairs `(c_\alpha, c_\beta)` ($c \in \Sigma$) while interleaving `-h` self-loops on $\eta$, until (if ever) reading `\$_\alpha` and then `\$_\beta`.
2. To execute $r_\$ \xrightarrow{+\$_\beta} r_{\text{dead}}$ or $r_\$ \xrightarrow{+\$_\beta} r_{\text{win}}$ starting from $(x, y) \in R_{\text{end}}$, $F_0$ must read a word of the form $\iota_\alpha(p) \$_\alpha$ from $\alpha$ and $\iota_\beta(p) \$_\beta$ from $\beta$ for some $p \in \Sigma^*$. Since every word in $\alpha$ (resp. $\beta$) produced in $R_{\text{end}}$ contains at most one $\$_\alpha$ (resp. $\$_\beta$), which appears only at the end, this is possible iff $(\iota_\alpha(p) \$_\alpha, \iota_\beta(p) \$_\beta) \in R_{\text{end}}$. Looking at the four summands of $R_{\text{end}}$ in Lemma 1(2), the last three fail to contain both $\$_\alpha$ and $\$_\beta$, and $R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\}$ contains no equal pair $(\iota_\alpha(p) \$_\alpha, \iota_\beta(p) \$_\beta)$. Hence this holds iff $(\iota_\alpha(p), \iota_\beta(p)) \in R_{\mathcal{I}}$, i.e., iff $\mathcal{I}$ has a solution. $\square$

---

## 4. Correctness and Rational Channel Property (Both Cases)

### Case A: $\mathcal{I}$ has a solution

Let $i_1, \dots, i_m \in \{1, \dots, k\}$ ($m \ge 1$) satisfy $u_{i_1}\cdots u_{i_m} = v_{i_1}\cdots v_{i_m} = w \in \Sigma^+$.

1. **Not deadlock-free:** Starting from $((q_0, r_{\text{wait}}), C^0)$, $F_1$ traverses Branch 1 for $i_1, \dots, i_m$ and exits via $-\$_\alpha, -\$_\beta, -g$ to reach $((q_{\text{end}}, r_{\text{wait}}), (\iota_\alpha(w)\$_\alpha, \iota_\beta(w)\$_\beta, g, \lambda, \lambda))$. Next $F_0$ reads `+g` (to $r_0$), reads `+\iota_\alpha(w)_j, +\iota_\beta(w)_j` for $j = 1, \dots, |w|$ (returning to $r_0$), reads `+\$_\alpha` (to $r_\$$), and reads `+\$_\beta` (to $r_{\text{dead}}$), arriving at
   $$((q_{\text{end}}, r_{\text{dead}}),\; (\lambda, \lambda, \lambda, \lambda, \lambda)).$$
   Since both $q_{\text{end}}$ and $r_{\text{dead}}$ are receive states and $C = C^0$, this global state is deadlocked (and in fact globally blocked). Hence $\mathcal{P}_{\mathcal{I}}$ is **not** deadlock-free.

2. **Rational channel property:** For every $q \in K_1$, $\mathcal{L}(q, r_{\text{wait}})$ is rational by Lemma 2. We claim that for every $q \in K_1$ and every $s_0 \in K_0 \setminus \{r_{\text{wait}}\}$,
   $$\mathcal{L}(q, s_0) = M_\alpha^* \times M_\beta^* \times M_\delta^* \times M_\gamma^* \times M_\eta^* = M,$$
   which is recognizable and hence rational. Since $\mathcal{L}(q, s_0) \subseteq M$ trivially, it suffices to show every tuple $(x, y, g^p, f^n, h^t) \in M$ (with $x \in M_\alpha^*, y \in M_\beta^*, p, n, t \ge 0$) is reachable at $(q, s_0)$.
   - As in (1), except taking $r_\$ \xrightarrow{+\$_\beta} r_{\text{win}}$ on the last step, $\mathcal{P}_{\mathcal{I}}$ reaches $((q_{\text{end}}, r_{\text{win}}), C^0)$.
   - For any target $s_0 \in K_0 \setminus \{r_{\text{wait}}\}$ and $(x, y, g^p, f^n, h^t) \in M$:
     - Define prefix pair $(x', y')$ by: $(x', y') = (x, y)$ if $s_0 \in \{r_{\text{win}}, r_0\}$; $(c_\alpha x, y)$ if $s_0 = r_c$ ($c \in \{a, b\}$); $(\$_\alpha x, y)$ if $s_0 = r_\$$; and $(\$_\alpha x, \$_\beta y)$ if $s_0 = r_{\text{dead}}$.
     - If $s_0 = r_{\text{win}}$: $F_0$ sends `-f` exactly $n + 2$ times and `-h` exactly $t$ times (staying in $r_{\text{win}}$); $F_1$ takes $q_{\text{end}} \xrightarrow{+f} q_{\text{flood}}$, sends $x'$ on $\alpha$, $y'$ on $\beta$, $g^p$ on $\delta$, and takes $q_{\text{flood}} \xrightarrow{+f} q$. The resulting state is $((q, r_{\text{win}}), (x, y, g^p, f^n, h^t))$.
     - If $s_0 \neq r_{\text{win}}$: $F_0$ executes the self-loop $r_{\text{win}} \xrightarrow{-f} r_{\text{win}}$ exactly $n + 1$ times and then transitions $r_{\text{win}} \xrightarrow{-f} r_0$ (sending $n + 2$ copies of $f$ in total), then executes $r_0 \xrightarrow{-h} r_0$ exactly $t$ times (putting $h^t$ on $\eta$). Interleaving with $F_1$ taking $q_{\text{end}} \xrightarrow{+f} q_{\text{flood}}$, sending $x'$ on $\alpha$, $y'$ on $\beta$, $g^p$ on $\delta$, and taking $q_{\text{flood}} \xrightarrow{+f} q$ (consuming $2$ copies of $f$ and leaving $f^n$ on $\gamma$), the protocol reaches $((q, r_0), (x', y', g^p, f^n, h^t))$. Finally, $F_0$ reads the added prefix (none for $r_0$; $+c_\alpha$ for $r_c$; $+\$_\alpha$ for $r_\$$; $+\$_\alpha, +\$_\beta$ for $r_{\text{dead}}$), arriving at $((q, s_0), (x, y, g^p, f^n, h^t))$.
   - Therefore $\mathcal{L}(q, s_0) = M$ for every $q \in K_1$ and $s_0 \in K_0 \setminus \{r_{\text{wait}}\}$, which is rational!

### Case B: $\mathcal{I}$ has NO solution

By Lemma 3(2), $r_{\text{dead}}$ and $r_{\text{win}}$ are **unreachable**. Consequently, no `-f` is ever sent, $\gamma = \lambda$ always, and $q_{\text{flood}}$ is **unreachable**.

1. **Deadlock-free:** Suppose $(S, C) = ((q, s_0), C)$ is reachable.
   - If $q \in K_1^{\text{ph1}}$, then $q$ has an outgoing send transition, so $q$ is not a receive state.
   - If $q = q_{\text{end}}$, then $s_0 \in \{r_{\text{wait}}, r_0, r_a, r_b, r_\$\}$ (since $r_{\text{dead}}, r_{\text{win}}$ are unreachable).
     - If $s_0 = r_{\text{wait}}$, then by Lemma 2 channel $\delta$ contains $g$, so $C \neq C^0$ (and $+g$ is enabled).
     - If $s_0 \in \{r_0, r_a, r_b, r_\$\}$, then $s_0$ has the outgoing send transition `-h`, so $s_0$ is not a receive state (and `-h` is enabled).
   Hence **no** reachable global state is deadlocked (and in fact none is even globally blocked). So $\mathcal{P}_{\mathcal{I}}$ is **deadlock-free**.

2. **Rational channel property:** We compute $\mathcal{L}(q, s_0)$ **exactly** for all $(q, s_0) \in K_1 \times K_0$:
   - For $s_0 = r_{\text{wait}}$ and all $q \in K_1$: rational by Lemma 2.
   - For $q = q_{\text{flood}}$ or $s_0 \in \{r_{\text{dead}}, r_{\text{win}}\}$: $\mathcal{L}(q, s_0) = \emptyset$, rational.
   - For $q \in K_1^{\text{ph1}}$ and $s_0 \in \{r_0, r_a, r_b, r_\$\}$: $\mathcal{L}(q, s_0) = \emptyset$ (since `g` is sent only on entry to $q_{\text{end}}$, and $q_{\text{end}}$ cannot be exited without `+f`), rational.
   - For $q = q_{\text{end}}$ and $s_0 \in \{r_0, r_a, r_b, r_\$\}$: since $\mathcal{I}$ has no solution, $R_{\mathcal{I}} \subseteq R_{\neq}$! Thus by Lemma 1(2),
     $$R_{\text{end}} = R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\} \;\cup\; (\Sigma_\alpha^* \times \Sigma_\beta^*) \;\cup\; (\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*) \;\cup\; (\Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta).$$
     Let $T := \{\lambda\} \times \{\lambda\} \times \{h\}^* \subseteq M_\delta^* \times M_\gamma^* \times M_\eta^*$. We claim:
     - $\mathcal{L}(q_{\text{end}}, r_0) = R_{\text{end}} \times T$;
     - $\mathcal{L}(q_{\text{end}}, r_c) = \big(R_c \cup (\Sigma_\alpha^* \times \Sigma_\beta^*) \cup (\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*) \cup (\Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta)\big) \times T$ for $c \in \{a, b\}$, where
       $$R_c := \{(\iota_\alpha(u)\$_\alpha, \iota_\beta(v)\$_\beta) : u, v \in \Sigma^*,\; c u \neq v\} = (\Sigma_\alpha^* \$_\alpha \times \{\$_\beta\}) \cup \big(\Sigma_\alpha^* \$_\alpha \times \iota_\beta(\Sigma \setminus \{c\})\Sigma_\beta^* \$_\beta\big) \cup \{(\lambda, c_\beta)\} \cdot R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\};$$
     - $\mathcal{L}(q_{\text{end}}, r_\$) = \big(\{\lambda\} \times (\Sigma_\beta^* \cup \Sigma_\beta^+ \$_\beta)\big) \times T$.

     *Verification of both inclusions:*
     - **($\supseteq$):** By Lemma 2, every $(u, v) \in R_{\text{end}}$ is reachable at $(q_{\text{end}}, r_{\text{wait}})$ as $(u, v, g, \lambda, \lambda)$. Reading `+g` and taking `-h` $t$ times reaches every $(u, v, \lambda, \lambda, h^t) \in R_{\text{end}} \times T$ at $(q_{\text{end}}, r_0)$. For $c \in \{a, b\}$, notice $(x, y) \in R_c \cup (\Sigma_\alpha^* \times \Sigma_\beta^*) \cup (\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*) \cup (\Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta) \iff (c_\alpha x, y) \in R_{\text{end}}$, so taking $r_0 \xrightarrow{+c_\alpha} r_c$ hits every element of the claimed $\mathcal{L}(q_{\text{end}}, r_c)$. Similarly, $(\$_\alpha x, y) \in R_{\text{end}} \iff (x, y) \in \{\lambda\} \times (\Sigma_\beta^* \cup \Sigma_\beta^+ \$_\beta)$ (for $R_{\neq}\cdot\{(\$_\alpha, \$_\beta)\}$, $\$_\alpha x = \iota_\alpha(u)\$_\alpha$ forces $x = \lambda, u = \lambda$, and $u \neq v \iff v \in \Sigma^+$; for $\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*$, $\$_\alpha x = \iota_\alpha(u)\$_\alpha$ forces $x = \lambda$ with $y \in \Sigma_\beta^*$ arbitrary; the other two summands contain no word starting with $\$_\alpha$), so taking $r_0 \xrightarrow{+\$_\alpha} r_\$$ hits every element of the claimed $\mathcal{L}(q_{\text{end}}, r_\$)$.
     - **($\subseteq$):** We verify the claimed family $\mathcal{R}(S)$ is **consistent** (Pachl Definition 9.3) with all transitions reachable in Case B (and contains $((q_0, r_{\text{wait}}), C^0)$):
       - Transitions inside $K_1^{\text{ph1}}$ and $K_1^{\text{ph1}} \to q_{\text{end}}$: exact by Lemma 2.
       - $r_{\text{wait}} \xrightarrow{+g} r_0$: maps $R_{\text{end}} \times \{(g, \lambda, \lambda)\}$ to $R_{\text{end}} \times \{(\lambda, \lambda, \lambda)\} \subseteq R_{\text{end}} \times T$.
       - `-h` self-loops on $r_0, r_a, r_b, r_\$$: preserve $T = \{\lambda\}\times\{\lambda\}\times\{h\}^*$.
       - $r_0 \xrightarrow{+c_\alpha} r_c$ ($c \in \{a, b\}$) and $r_0 \xrightarrow{+\$_\alpha} r_\$$: exact left-quotients $c_\alpha^{-1} R_{\text{end}}$ and $\$_\alpha^{-1} R_{\text{end}}$ as computed above.
       - $r_c \xrightarrow{+c_\beta} r_0$ ($c \in \{a, b\}$): if $(x, c_\beta y) \in c_\alpha^{-1} R_{\text{end}}$, then $(c_\alpha x, c_\beta y) \in R_{\text{end}}$. Check each summand of $R_{\text{end}}$:
         - $(c_\alpha x, c_\beta y) \in R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\} \implies x = \iota_\alpha(u)\$_\alpha, y = \iota_\beta(v)\$_\beta, c u \neq c v \implies u \neq v \implies (x, y) \in R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\}$;
         - each of $\Sigma_\alpha^* \times \Sigma_\beta^*$, $\Sigma_\alpha^* \$_\alpha \times \Sigma_\beta^*$, $\Sigma_\alpha^* \times \Sigma_\beta^* \$_\beta$ is trivially closed under stripping a leading $(c_\alpha, c_\beta)$ (since $c_\alpha \neq \$_\alpha$, $c_\beta \neq \$_\beta$).
         Thus $(x, y) \in R_{\text{end}}$.
       - $r_\$ \xrightarrow{+\$_\beta} r_{\text{dead}}$ and $r_\$ \xrightarrow{+\$_\beta} r_{\text{win}}$: no word in $\Sigma_\beta^* \cup \Sigma_\beta^+ \$_\beta$ starts with $\$_\beta$, so the image is $\emptyset$.
       - $q_{\text{end}} \xrightarrow{+f} q_{\text{flood}}$: $\gamma = \lambda$ in every $\mathcal{R}(q_{\text{end}}, s_0)$, so the image is $\emptyset$.

     Since $R_{\text{end}}, R_a, R_b$ are rational in $M_\alpha^* \times M_\beta^*$, $\{\lambda\} \times (\Sigma_\beta^* \cup \Sigma_\beta^+ \$_\beta)$ is recognizable (hence rational), and $T = \{(\lambda, \lambda, h)\}^*$ is rational, concatenating with $T$ yields rational relations in $M$ for every composite state $S$.

Thus, in **both** cases, $\mathcal{P}_{\mathcal{I}}$ has the rational channel property, and $\mathcal{P}_{\mathcal{I}}$ is deadlock-free if and only if $\mathcal{I}$ has no solution. Because binary PCP is undecidable ($\Sigma^0_1$-complete), deadlock-freedom for CFSM protocols with the rational channel property is undecidable ($\Pi^0_1$-complete). $\square$

---

## 5. Remark: Simple Directed Graphs (No Parallel Edges)

If one additionally requires the communication graph $G = (N, E)$ to be a **simple** directed graph (no parallel edges), insert for each edge $\xi \in E$ a fresh relay node $w_\xi$ splitting $\xi$ into $\xi_1 : -\xi \to w_\xi$ and $\xi_2 : w_\xi \to +\xi$ with disjoint alphabet copies $M_{\xi_1}, M_{\xi_2}$ isomorphic to $M_\xi$. Give $F_{w_\xi}$ states $\{u_\xi\} \cup \{u_{\xi, x} : x \in M_\xi\}$ with home state $u_\xi$ and transitions $u_\xi \xrightarrow{+x_1} u_{\xi, x} \xrightarrow{-x_2} u_\xi$ for each $x \in M_\xi$.

- **Deadlock equivalence:** $u_\xi$ is a receive state and each $u_{\xi, x}$ is a send state. In Case A, reaching $q_{\text{end}}, r_{\text{dead}}$, and all $u_\xi$ with empty channels deadlocks the split protocol. In Case B, if a reachable global state has $q = q_{\text{end}}$, $s_0 \in \{r_{\text{wait}}, r_0, r_a, r_b, r_\$\}$, and all channels empty: if any relay is in $u_{\xi, x}$ it is not a receive state; if all relays are in $u_\xi$, then either $s_0 = r_{\text{wait}}$ (so $\delta_1$ or $\delta_2$ holds $g$, or $w_\delta$ is in $u_{\delta, g}$, contradiction) or $s_0 \neq r_{\text{wait}}$ (not a receive state because of `-h`). Thus deadlock-freedom is preserved.
- **Rational channel property:** Every run of the split protocol induces a run of $\mathcal{P}_{\mathcal{I}}$ in which the logical content of channel $\xi$ is $x_{\xi_2} \cdot c_\xi \cdot x_{\xi_1}$ (identifying $M_{\xi_1}, M_{\xi_2}$ with $M_\xi$), where $c_\xi = \lambda$ in state $u_\xi$ and $c_\xi = x$ in state $u_{\xi, x}$; conversely, any logical tuple $(x_\xi)_\xi \in \mathcal{L}_{\mathcal{P}_{\mathcal{I}}}(q, s_0)$ realizes every split $(x_{\xi_2}, x_{\xi_1})$ with $x_{\xi_2} c_\xi x_{\xi_1} = x_\xi$ (by having $F_{w_\xi}$ forward the prefix $x_{\xi_2}$, optionally hold $c_\xi$, and leave $x_{\xi_1}$ in $\xi_1$). Since for any rational relation $R \subseteq M_\alpha^* \times M_\beta^*$ and fixed $c_\alpha, c_\beta$, the split relation $\{(x_2, x_1, y_2, y_1) : (x_2 c_\alpha x_1, y_2 c_\beta y_1) \in R\}$ is rational (a finite automaton over $M_\alpha^* \times M_\alpha^* \times M_\beta^* \times M_\beta^*$ simulates a finite automaton for $R$, nondeterministically switching from $\alpha_2$ to $\alpha_1$ while matching $c_\alpha$, and independently from $\beta_2$ to $\beta_1$ while matching $c_\beta$), and the unary channels split as recognizable products ($\{h\}^* \times \{h\}^*$, $\{f\}^* \times \{f\}^*$, and finite splits of $\{\lambda\}$ and $\{g\}$), the split protocol still has the rational channel property on every composite state.

---

## 6. Verification Note

Exact zero-float stdlib verification is provided in `verify.py` (exhaustive BFS and rational-relation checks on representative YES and NO binary PCP instances plus the simple-graph relay split automaton).

---

## 7. References

1. J. K. Pachl, *Reachability problems for communicating finite state machines*, University of Waterloo Research Report CS-82-12, May 1982 (`arXiv:cs/0306121v2`, March 2012, `doi:10.48550/arXiv.cs/0306121`).
2. E. L. Post, *A variant of a recursively unsolvable problem*, Bull. Amer. Math. Soc. **52**:264–268, 1946, `doi:10.1090/S0002-9904-1946-08555-9`.
3. J. Berstel, *Transductions and Context-Free Languages*, B. G. Teubner, Stuttgart, 1979, `doi:10.1007/978-3-663-09367-1` (Ch. III, §2).
4. S. Eilenberg, *Automata, Languages, and Machines*, Vol. A, Academic Press, 1974 (Ch. VII).

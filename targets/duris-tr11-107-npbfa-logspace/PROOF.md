# Proof: $\mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L}$

**Theorem 1.** *For every fixed integer $k \ge 1$, every language recognized by a one-way nondeterministic partially blind $k$-head finite automaton (`k-NPBFA`) belongs to deterministic logarithmic space $\mathsf{L} = \mathsf{DSPACE}(O(\log n))$ (and simultaneous $\mathrm{poly}(n)$ time).*

**Corollary 2.** *For every $k \ge 1$:*
1. *Under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$) or Turing reductions ($\le_T^{\mathsf{L}}$), a `k-NPBFA` accepts a language complete for $\mathsf{NSPACE}(\log n) = \mathsf{NL}$ if and only if $\mathsf{L} = \mathsf{NL}$.*
2. *Under $\le_m^{\mathsf{AC}^0}$, $\le_m^{\mathsf{NC}^1}$, or any reduction notion under which $\mathsf{L}$ is closed downward, no `k-NPBFA` accepts an $\mathsf{NL}$-complete language unless $\mathsf{L} = \mathsf{NL}$.*

*Proof of Corollary 2 from Theorem 1.* If some $L \in \mathcal{L}(k\text{-NPBFA})$ is $\mathsf{NL}$-complete under a reduction notion closing $\mathsf{L}$ downward (in particular $\le_m^{\mathsf{L}}$, $\le_T^{\mathsf{L}}$, $\le_m^{\mathsf{AC}^0}$, or $\le_m^{\mathsf{NC}^1}$, since $\mathsf{L}$ is closed under $\le_T^{\mathsf{L}}$ and $\mathsf{AC}^0, \mathsf{NC}^1 \subseteq \mathsf{L}$), then by Theorem 1, $L \in \mathsf{L}$, so $\mathsf{NL} \subseteq \mathsf{L}$ and hence $\mathsf{L} = \mathsf{NL}$. Conversely, if $\mathsf{L} = \mathsf{NL}$, then the singleton language $\{1\} \in \mathrm{REG} = \mathcal{L}(1\text{-DPBFA}) \subseteq \mathcal{L}(k\text{-NPBFA})$ is $\mathsf{NL}$-complete under $\le_m^{\mathsf{L}}$ (and hence also under $\le_T^{\mathsf{L}}$): for any $A \in \mathsf{NL} = \mathsf{L}$, decide $x \in A$ in logspace and output $1$ if $x \in A$ and $0$ otherwise. $\blacksquare$

*(Remark on relation to prior work: The generating-function / character-sum paradigm originates in Kane (2010), "Unary Subset-Sum is in Logspace", `arXiv:1012.1336`. Here we extend it from a single-state unary sum to arbitrary fixed-head `k-NPBFA` with finite-state control, arbitrary blind-head arrival schedules, `$`-sensitive transitions, and arbitrary stationary ($\varepsilon$) transitions and cycles, using a fully self-contained elementary prime-product bound.)*

---

## 1. Formal Model

Let $k \ge 1$ be fixed, and set $d := k - 1$. If $k = 1$, a `1-NPBFA` is an ordinary one-way NFA, so $L(M) \in \mathrm{REG} \subseteq \mathsf{L}$. Assume therefore $k \ge 2$ ($d \ge 1$).

Following `ECCC TR11-107` §2 (p. 2) and Ibarra–Ravikumar (`TCS` 356:190–199, 2006), a `k-NPBFA` is a tuple $M = (Q, \Sigma, \$, k, \delta, q_0, F)$ where $Q$ is a finite state set, $\Sigma$ is a finite input alphabet with right endmarker $\$ \notin \Sigma$, $q_0 \in Q$ is the start state, $F \subseteq Q$ is the set of accepting states, and
$$\delta \subseteq Q \times (\Sigma \cup \{\$\}) \times \{0, 1\}^d \times Q \times \{0, 1\}^k$$
is the transition relation. On input $w = w_1 w_2 \cdots w_n \in \Sigma^n$, the tape holds $w_1 \cdots w_n w_{n+1}$ with $w_{n+1} = \$$. A configuration is $(p_1, p_2, \dots, p_k, q) \in \{1, \dots, n+1\}^k \times Q$. A transition $(q, a, b_2, \dots, b_k, q', \Delta_1, \dots, \Delta_k) \in \delta$ applies from $(p_1, \dots, p_k, q)$ to $(p_1 + \Delta_1, \dots, p_k + \Delta_k, q')$ iff:
1. $w_{p_1} = a$;
2. $b_j = \mathbf{1}[p_j = n + 1]$ for every $j \in \{2, \dots, k\}$;
3. $p_j + \Delta_j \le n + 1$ for every $j \in \{1, \dots, k\}$ (equivalently, $\Delta_1 = 0$ if $a = \$$, and $\Delta_j = 0$ if $b_j = 1$).

The machine accepts $w$ iff there is a finite sequence of valid transitions from $(1, \dots, 1, q_0)$ to $(n+1, \dots, n+1, f)$ for some $f \in F$.

*(Model variants: If $w$ has no endmarker, restrict $b_j$ to $0$ throughout; if a left endmarker `¢` is placed at position $0$, index positions $0, \dots, n+1$ and add one extra phase for leaving `¢` (same $O(n^k)$ bound); if acceptance allows falling off `$` to position $n + 2$, replace $n + 1$ by $n + 2$.)*

For $n = 0$ ($w = \varepsilon$), $n + 1 = 1$, so $w \in L(M)$ iff $F$ is reachable from $q_0$ in the finite graph of transitions with $a = \$$, $b = (1, \dots, 1)$, and $\Delta = \mathbf{0}$, which takes $O(1)$ space. Henceforth assume **$n \ge 1$**.

---

## 2. Phase Decomposition

Let $B := \{2, \dots, k\}$ index the $d$ blind heads. Because $\Delta_j \in \{0, 1\}$, the indicator $b_j(t) = \mathbf{1}[p_j(t) = n + 1]$ is nondecreasing along every computation. In any accepting computation $\pi$ on $w$ ($n \ge 1$), every head starts at $1 < n + 1$ ($b_j = 0$) and ends at $n + 1$ ($b_j = 1$). Hence the set $T(t) = \{j \in B : b_j(t) = 1\}$ changes strictly finitely many times, tracing a strict chain
$$\emptyset = T_0 \subsetneq T_1 \subsetneq \cdots \subsetneq T_m = B \qquad (1 \le m \le d).$$

For each $\tau \in \{1, \dots, m\}$, set:
- $S_\tau := B \setminus T_{\tau - 1}$ (blind heads strictly before `$` throughout phase $\tau$),
- $U_\tau := T_\tau \setminus T_{\tau - 1}$ (nonempty set of blind heads arriving at `$` simultaneously at the boundary step $\sigma_\tau$ ending phase $\tau$),
- $\tau_j \in \{1, \dots, m\}$ the unique index with $j \in U_{\tau_j}$ (the phase boundary at which blind head $h_j$ reaches `$`).

Define a **boundary tuple** $\mathcal{B} = \bigl((i_\tau, q_\tau, \sigma_\tau)\bigr)_{\tau=1}^m$ where:
- $i_\tau \in \{1, \dots, n+1\}$ and $q_\tau \in Q$;
- $\sigma_\tau = (q_\tau, w_{i_\tau}, \mathbf{1}_{T_{\tau-1}}, q'_\tau, \Delta_{1,\tau}, \dots, \Delta_{k,\tau}) \in \delta$ (here $\mathbf{1}_{T} \in \{0, 1\}^d$ has $j$-th entry $\mathbf{1}[j \in T]$) satisfies:
  - $\Delta_{j,\tau} = 0$ for all $j \in T_{\tau - 1}$ (and $\Delta_{1,\tau} = 0$ if $i_\tau = n + 1$),
  - $\Delta_{j,\tau} = 1$ for all $j \in U_\tau$;
- setting $i'_0 := 1$, $q'_0 := q_0$, and $i'_\tau := i_\tau + \Delta_{1,\tau}$, we have $1 = i'_0 \le i_1 \le i'_1 \le \cdots \le i_m \le i'_m \le n + 1$.

Notice that the number of strict chains is at most $d! \cdot 2^d = O(1)$, and the number of boundary tuples for a fixed chain is at most $\bigl((n + 1) |Q| |\delta|\bigr)^d = O(n^d)$. Each chain and boundary tuple is encoded in $O(d \log n) = O(\log n)$ bits.

**Claim 2.1 (Equivalence to bounded-move phases).** *The automaton $M$ accepts $w$ ($n \ge 1$) if and only if there exist a strict chain $\emptyset = T_0 \subsetneq \cdots \subsetneq T_m = B$ and a valid boundary tuple $\mathcal{B}$ such that:*
1. *(Phases $1, \dots, m$): For each $\tau \in \{1, \dots, m\}$, there is a finite sequence $\pi_\tau$ of transitions of the form $(q, a, \mathbf{1}_{T_{\tau-1}}, q', \Delta)$ (with $\Delta_j = 0$ for all $j \in T_{\tau-1}$, and $\Delta_1 = 0$ when $a = \$$) taking read-head position and state from $(i'_{\tau-1}, q'_{\tau-1})$ to $(i_\tau, q_\tau)$ along the tape symbols $w_{i'_{\tau-1}}, \dots, w_{i_\tau}$;*
2. *(Exact blind-head totals): Writing $c_j(\pi_\tau) \in \mathbb{Z}_{\ge 0}$ for the total sum of $\Delta_j$ across $\pi_\tau$, every blind head $j \in B$ satisfies*
   $$\sum_{\tau = 1}^{\tau_j} c_j(\pi_\tau) \;+\; \sum_{\tau = 1}^{\tau_j - 1} \Delta_{j, \tau} \;=\; n - 1;$$
3. *(Final phase $m + 1$): With all blind heads fixed at `$` ($b = \mathbf{1}_B$, $\Delta_j = 0$ for all $j \in B$), there is a valid sequence $\pi_{m+1}$ of transitions taking $(i'_m, q'_m)$ to $(n + 1, f)$ for some $f \in F$.*

*Proof.* ($\Rightarrow$) Decomposing an accepting run $\pi$ of $M$ on $w$ at the steps $\sigma_1, \dots, \sigma_m$ where $T(t)$ strictly increases yields a strict chain, a valid boundary tuple $\mathcal{B}$, and phase runs $\pi_1, \dots, \pi_{m+1}$ satisfying (1) and (3). For each $j \in B$, head $h_j$ starts at position $1$, advances by $\sum_{\tau=1}^{\tau_j} c_j(\pi_\tau) + \sum_{\tau=1}^{\tau_j - 1} \Delta_{j,\tau}$ prior to $\sigma_{\tau_j}$, advances by $\Delta_{j,\tau_j} = 1$ at $\sigma_{\tau_j}$ to reach position $n + 1$, and never moves thereafter; hence (2) holds.

($\Leftarrow$) Concatenate $\pi_1, \sigma_1, \pi_2, \sigma_2, \dots, \pi_m, \sigma_m, \pi_{m+1}$. For each $j \in B$, since every step has $\Delta_j \in \{0, 1\}$ and the total advance of $h_j$ strictly before $\sigma_{\tau_j}$ is $n - 1$ by (2), the position $p_j$ stays in $\{1, \dots, n\}$ (so $\mathbf{1}[p_j = n+1] = 0 = (\mathbf{1}_{T_{\tau-1}})_j$) throughout phases $1, \dots, \tau_j$ and equals $n$ immediately before $\sigma_{\tau_j}$. Step $\sigma_{\tau_j}$ has $\Delta_{j,\tau_j} = 1$ and moves $h_j$ to $n + 1$. Thereafter $h_j$ never moves (as $\Delta_j = 0$ for all $j \in T_{\tau-1}$ in $\pi_\tau, \sigma_\tau$ for $\tau > \tau_j$ and in $\pi_{m+1}$), so $p_j = n + 1$ ($\mathbf{1}[p_j = n+1] = 1$) until the end. The read head starts at $1$, moves validly through $i_1, i'_1, \dots, i_m, i'_m$, and ends at $n + 1$ in some $f \in F$ by (3). Thus the concatenation is an accepting computation of $M$ on $w$. $\square$

---

## 3. Eliminating All-Stationary Transitions & Generating Polynomial

Fix a strict chain $(T_0, \dots, T_m)$ and valid boundary tuple $\mathcal{B}$. Condition (3) is ordinary finite-state NFA reachability over $w_{i'_m} \cdots w_{n+1}$ (with $b = \mathbf{1}_B$ and $\Delta_2 = \cdots = \Delta_k = 0$), decidable deterministically in $O(|Q| + \log n) = O(\log n)$ space by maintaining the reachable subset of $Q$ as a $|Q|$-bit vector and advancing $i$ from $i'_m$ to $n + 1$ (taking the closure under $\Delta_1 = 0$ moves at each position). Assume condition (3) holds.

To handle conditions (1) and (2) without infinite $\Delta = \mathbf{0}$ cycles, for each $\tau \in \{1, \dots, m\}$ and each symbol $a \in \Sigma \cup \{\$\}$, let $\preceq_{\tau, a}$ be the reflexive-transitive closure on $Q$ of the all-stationary ($\Delta = \mathbf{0}$) phase-$\tau$ transitions:
$$q \to q' \iff (q, a, \mathbf{1}_{T_{\tau-1}}, q', \mathbf{0}) \in \delta.$$
This finite relation is independent of $n$ (size $O(|Q|^2)$). Introduce formal commuting indeterminates $x = (x_2, \dots, x_k)$ (one per blind head). For each $\tau \in \{1, \dots, m\}$ and $a \in \Sigma \cup \{\$\}$, define $|Q| \times |Q|$ matrices $E_{\tau, a}(x)$ and $R_{\tau, a}(x)$ over $\mathbb{Z}_{\ge 0}[x_2, \dots, x_k]$ by:
- **Stationary-read, blind-moving matrix $E_{\tau, a}(x)$:** for $q, q' \in Q$,
  $$\bigl(E_{\tau, a}(x)\bigr)_{q, q'} \;:=\; \sum_{\substack{u \in \{0, 1\}^d \setminus \{\mathbf{0}\} \\ u_j = 0 \;\forall j \in T_{\tau-1}}} \mathbf{1}\!\left[\exists \tilde{q} \in Q:\; q \preceq_{\tau, a} \tilde{q} \text{ and } (\tilde{q}, a, \mathbf{1}_{T_{\tau-1}}, q', 0, u) \in \delta\right] \prod_{j \in S_\tau} x_j^{u_j}.$$
- **Read-moving matrix $R_{\tau, a}(x)$:** for $a \in \Sigma$ and $q, q' \in Q$,
  $$\bigl(R_{\tau, a}(x)\bigr)_{q, q'} \;:=\; \sum_{\substack{u \in \{0, 1\}^d \\ u_j = 0 \;\forall j \in T_{\tau-1}}} \mathbf{1}\!\left[\exists \tilde{q} \in Q:\; q \preceq_{\tau, a} \tilde{q} \text{ and } (\tilde{q}, a, \mathbf{1}_{T_{\tau-1}}, q', 1, u) \in \delta\right] \prod_{j \in S_\tau} x_j^{u_j}.$$
- **End-of-phase closure vector $Z_\tau \in \{0, 1\}^{|Q|}$:** $(Z_\tau)_q := \mathbf{1}[q \preceq_{\tau, w_{i_\tau}} q_\tau]$.
- **Boundary monomial $W_\tau(x)$:** $W_\tau(x) := \prod_{j \in S_\tau \setminus U_\tau} x_j^{\Delta_{j,\tau}}$ (accounting for the blind heads $j \notin U_\tau$ that move during $\sigma_\tau$ and reach `$` at a later boundary $\tau_j > \tau$).

Set the stay-step truncation bound $L := d(n - 1)$ (note $L = 0$ if $n = 1$), and define the truncated geometric series
$$H_{\tau, a}(x) \;:=\; \sum_{r = 0}^{L} E_{\tau, a}(x)^r.$$
For each phase $\tau \in \{1, \dots, m\}$, define the phase matrix product
$$P_\tau(x) \;:=\; \left(\prod_{i = i'_{\tau-1}}^{i_\tau - 1} H_{\tau, w_i}(x)\, R_{\tau, w_i}(x)\right) H_{\tau, w_{i_\tau}}(x)$$
(where the empty product when $i_\tau = i'_{\tau-1}$ is $I$, so $P_\tau(x) = H_{\tau, w_{i_\tau}}(x)$). Finally, define the scalar polynomial
$$F(x_2, \dots, x_k) \;:=\; \prod_{\tau = 1}^{m} \Bigl(e_{q'_{\tau-1}}^\top P_\tau(x)\, Z_\tau \cdot W_\tau(x)\Bigr) \;\in\; \mathbb{Z}_{\ge 0}[x_2, \dots, x_k],$$
where $e_q \in \{0, 1\}^{|Q|}$ is the standard basis vector for state $q$. Let
$$A \;:=\; [x_2^{n-1} \cdots x_k^{n-1}]\, F(x_2, \dots, x_k) \;\in\; \mathbb{Z}_{\ge 0}$$
be the coefficient of $x_2^{n-1} \cdots x_k^{n-1}$ in $F$.

**Lemma 3.1 (Correctness, degree bound, and magnitude bound).**
1. *(Exactness)* $A \ge 1$ if and only if conditions (1) and (2) of Claim 2.1 hold for $(T_0, \dots, T_m)$ and $\mathcal{B}$.
2. *(Per-variable degree bound)* For every $j \in B$, $\deg_{x_j}(F) \le D_{\max} := (n + d + 1) d(n - 1) + n + d$.
3. *(Coefficient magnitude bound)* $0 \le A < C_0^{kn + 1} \le 2^{Kn}$, where $C_0 := |Q| \cdot 2^k$ and $K := (k + 1)\lceil \log_2 C_0 \rceil$.

*Proof.*
(1) Since all coefficients in $E_{\tau, a}, R_{\tau, a}, Z_\tau, W_\tau$ are nonnegative integers, $A \ge 1$ iff some expanded term in $F$ has multidegree $(n-1, \dots, n-1)$. Note that each variable $x_j$ appears only in phases $\tau \le \tau_j$ (since $j \in S_\tau \iff \tau \le \tau_j$) and in boundary monomials $W_\tau$ with $\tau < \tau_j$ (since $j \in S_\tau \setminus U_\tau \iff \tau < \tau_j$).

Each expanded term of $e_{q'_{\tau-1}}^\top P_\tau(x) Z_\tau$ corresponds bijectively to a sequence of alternating blocks of $r_i \in \{0, \dots, L\}$ transitions from $E_{\tau, w_i}$ (staying at $i$, each moving at least one blind head in $S_\tau$) and one transition from $R_{\tau, w_i}$ (advancing from $i$ to $i + 1$) for $i = i'_{\tau-1}, \dots, i_\tau - 1$, followed by $r_{i_\tau} \in \{0, \dots, L\}$ transitions from $E_{\tau, w_{i_\tau}}$ ending at a state $q$ with $q \preceq_{\tau, w_{i_\tau}} q_\tau$. Replacing each $E$- or $R$-edge by its witnessing $\preceq_{\tau, w_i}$-chain of $\Delta = \mathbf{0}$ transitions followed by the moving transition (and appending the $\preceq_{\tau, w_{i_\tau}}$-chain to $q_\tau$) yields a valid phase-$\tau$ run $\pi_\tau$ with the exact same blind-head displacement vector. If the term has multidegree $(n-1, \dots, n-1)$, then (2) holds automatically.

Conversely, given runs $\pi_1, \dots, \pi_m$ satisfying (1) and (2), group each maximal run of $\Delta = \mathbf{0}$ transitions together with the immediately following moving transition (and any trailing $\Delta = \mathbf{0}$ transitions at $i_\tau$ into $Z_\tau$). By transitivity of $\preceq_{\tau, a}$, each grouped step contributes coefficient $1$ (indicator) to the corresponding entry of $E_{\tau, w_i}$ or $R_{\tau, w_i}$ and preserves its blind-head displacement vector. Every $E$-step advances at least one blind head in $B$ by $+1$; since the sum of all blind-head displacements across all $\pi_\tau$ is at most $\sum_{j \in B} (n - 1) = d(n - 1) = L$, every block has length $r_i \le L$ and is therefore included in $H_{\tau, w_i}(x) = \sum_{r=0}^L E_{\tau, w_i}(x)^r$. Thus this run contributes at least $1$ to $A$, so $A \ge 1$.

(2) Across all phases $\tau = 1, \dots, m$, the indices satisfy $1 = i'_0 \le i_1 \le i'_1 \le \cdots \le i_m \le i'_m \le n + 1$, so the total number of $R$-factors is $\sum_{\tau=1}^m (i_\tau - i'_{\tau-1}) \le n$, the total number of $H$-factors is $\sum_{\tau=1}^m (i_\tau - i'_{\tau-1} + 1) \le n + m \le n + d \le n + d + 1$, and there are $m \le d$ factors of $W_\tau$. Each $E_{\tau, a}$ has per-variable degree $\le 1$, so each $H_{\tau, a}$ has per-variable degree $\le L = d(n - 1)$; each $R_{\tau, a}$ and each $W_\tau$ has per-variable degree $\le 1$. Summing gives $\deg_{x_j}(F) \le (n + d + 1) d(n - 1) + n + d = D_{\max}$.

(3) Fix any expanded term contributing to $A$. Every $E$-edge advances at least one blind head, every $R$-edge advances the read head, and there are exactly $m \le d$ phase-endings $Z_\tau$. Since the multidegree is $(n-1, \dots, n-1)$, the total number of $E$-edges is at most $d(n - 1)$, the total number of $R$-edges is at most $n$, and together with the $m \le d$ phase-ending steps the total action count is $\ell \le d(n - 1) + n + m \le d(n - 1) + n + d = (d + 1)n = kn$. Each entry of $E_{\tau, a}$ and $R_{\tau, a}$ has coefficient in $\{0, 1\}$ per monomial $x^u$. Counting all possible next actions from the current state and position inside the current phase—either an $E$-edge to $(q', u)$ (at most $|Q| \cdot 2^d$ choices), or an $R$-edge to $(q', u)$ when $i < i_\tau$ (at most $|Q| \cdot 2^d$ choices), or ending the phase via $Z_\tau \in \{0, 1\}$ when $i = i_\tau$ (at most $1$ choice)—gives at most $C_0 := |Q| \cdot 2^{d+1} = |Q| \cdot 2^k$ choices per step. Each expanded term contributing to $A$ is uniquely determined by its sequence of $\ell \in \{0, \dots, kn\}$ choices, yielding
$$0 \;\le\; A \;\le\; \sum_{\ell = 0}^{kn} C_0^\ell \;=\; \frac{C_0^{kn+1} - 1}{C_0 - 1} \;<\; C_0^{kn + 1} \;\le\; 2^{K n}$$
since $C_0 \ge 2$, $n \ge 1$, and $kn + 1 \le (k + 1)n$. $\square$

---

## 4. Exact Coefficient Testing via Character Sums Modulo Small Primes

**Lemma 4.1 (Character sum isolation).** *Let $p$ be any prime with $p > D_{\max} + 1$. Then*
$$S_p(F) \;:=\; \sum_{x_2, \dots, x_k \in \mathbb{F}_p^\times} \left(\prod_{j = 2}^{k} x_j^{p - n}\right) F(x_2, \dots, x_k) \;\equiv\; (-1)^d A \pmod{p}.$$
*In particular, $S_p(F) \not\equiv 0 \pmod{p} \iff A \not\equiv 0 \pmod{p}$.*

*Proof.* First note that $D_{\max} \ge n + d - 1 \ge n$, so $p > D_{\max} + 1 \ge n + 1$, whence $p - n \ge 2$ and for every $x \in \mathbb{F}_p^\times$, $x^{p - n} = x^{p - 1 - (n - 1)} = x^{-(n - 1)}$ by Fermat's Little Theorem.

Recall that for any integer $t$, $\sum_{x \in \mathbb{F}_p^\times} x^t \equiv -1 \pmod p$ if $(p - 1) \mid t$, and $\equiv 0 \pmod p$ otherwise. (Let $g$ be a generator of the cyclic group $\mathbb{F}_p^\times$ of order $p - 1$. If $(p - 1) \mid t$, every term is $1$, giving $p - 1 \equiv -1 \pmod p$. Otherwise $g^t \neq 1$, so $\sum_{\ell=0}^{p-2} (g^t)^\ell = (g^{t(p-1)} - 1)/(g^t - 1) = 0$.)

Expanding $F(x) = \sum_{\mathbf{e}} c_{\mathbf{e}} \prod_{j=2}^k x_j^{e_j}$ and interchanging sums yields
$$S_p(F) \;\equiv\; \sum_{\mathbf{e}} c_{\mathbf{e}} \prod_{j=2}^k \left(\sum_{x_j \in \mathbb{F}_p^\times} x_j^{e_j - (n - 1)}\right) \pmod p.$$
By Lemma 3.1(2), every monomial appearing in $F$ satisfies $0 \le e_j \le D_{\max} < p - 1$. Since $0 \le n - 1 \le D_{\max} < p - 1$, we have $-(p - 2) \le e_j - (n - 1) \le p - 2$. Thus $(p - 1) \mid (e_j - (n - 1)) \iff e_j = n - 1$. Hence only the single term $\mathbf{e} = (n - 1, \dots, n - 1)$ survives, giving $S_p(F) \equiv (-1)^d c_{(n-1,\dots,n-1)} = (-1)^d A \pmod p$. $\square$

**Lemma 4.2 (Elementary prime-product lower bound).** *For every integer $D \ge 2000$,*
$$\prod_{\substack{p \text{ prime} \\ D < p \le 8D + 1}} p \;>\; 2^D.$$

*Proof.* We use two 4-line classical facts:
1. *($\mathrm{lcm}(1, \dots, 2m+1) > 4^m$ for all $m \ge 1$, Nair 1982):* Let $L_{2m+1} = \mathrm{lcm}(1, \dots, 2m+1)$ and $I_m = \int_0^1 x^m(1-x)^m\,dx$. Expanding $(1-x)^m$ gives $I_m = \sum_{j=0}^m (-1)^j \binom{m}{j} \frac{1}{m+j+1}$, so $L_{2m+1} I_m \in \mathbb{Z}_{\ge 1}$. Since $0 \le x(1-x) \le \frac{1}{4}$ on $[0, 1]$ with strict inequality except at $x = \frac{1}{2}$, we have $0 < I_m < 4^{-m}$, so $L_{2m+1} > 4^m$.
2. *($\prod_{p \le r} p \le 4^r$ for all integers $r \ge 1$, Erdős 1932):* By induction on $r$. For $r = 1, 2$, $\prod_{p \le r} p \le 2 < 4^r$. For even $r = 2s$ ($s \ge 2$), $\prod_{p \le 2s} p = \prod_{p \le 2s-1} p \le 4^{2s-1} < 4^{2s}$. For odd $r = 2s + 1$ ($s \ge 1$), every prime $p \in (s+1, 2s+1]$ divides $\binom{2s+1}{s}$, and $2\binom{2s+1}{s} = \binom{2s+1}{s} + \binom{2s+1}{s+1} \le 2^{2s+1}$, so $\binom{2s+1}{s} \le 4^s$; thus $\prod_{p \le 2s+1} p \le \bigl(\prod_{p \le s+1} p\bigr) \binom{2s+1}{s} \le 4^{s+1} \cdot 4^s = 4^{2s+1}$.

Now let $D \ge 2000$ and set $N := 8D + 1 \ge 16001$ (so $m = 4D$). Split the prime-power factorization of $L_N$ into three ranges:
- For $p \le \sqrt{N}$: $p^{v_p(L_N)} \le N$, and there are at most $\sqrt{N}$ such primes, so $\prod_{p \le \sqrt{N}} p^{v_p(L_N)} \le N^{\sqrt{N}}$.
- For $\sqrt{N} < p \le D$: $p^2 > N$, so $v_p(L_N) = 1$, giving $\prod_{\sqrt{N} < p \le D} p^{v_p(L_N)} \le \prod_{p \le D} p \le 4^D = 2^{2D}$.
- For $D < p \le N$: since $D^2 \ge 2000 D > 8D + 1 = N$, we have $p > \sqrt{N}$, so $v_p(L_N) = 1$.

Combining (1) and this factorization gives
$$\prod_{D < p \le 8D + 1} p \;=\; \frac{L_N}{\prod_{p \le \sqrt{N}} p^{v_p(L_N)} \cdot \prod_{\sqrt{N} < p \le D} p} \;>\; \frac{4^{4D}}{N^{\sqrt{N}} \cdot 4^D} \;=\; \frac{2^{6D}}{N^{\sqrt{N}}}.$$
To conclude $2^{6D} / N^{\sqrt{N}} \ge 2^D$, it suffices to show $\sqrt{N} \log_2 N \le 5D$. Since $N \ge 16001 > 14641 = 11^4$, we have $N^{1/4} > 11$. Using $\ln t < t$ for $t = N^{1/4} > 0$, we obtain $\ln N = 4 \ln(N^{1/4}) < 4 N^{1/4}$. Using $e^2 < 8 = 2^3$ (i.e. $\ln 2 > 2/3$), we get $\log_2 N = \ln N / \ln 2 < 6 N^{1/4}$. Therefore
$$\sqrt{N} \log_2 N \;<\; 6 N^{3/4} \;<\; \frac{6}{11} N,$$
whereas $5D = \frac{5}{8}(N - 1) = \frac{5}{8} N - \frac{5}{8}$. Since $(\frac{5}{8} - \frac{6}{11}) N = \frac{7}{88} N > \frac{7 \cdot 16000}{88} > 1272 > \frac{5}{8}$, we have $\sqrt{N} \log_2 N < 5D$, proving the lemma. $\square$

Set
$$D \;:=\; \max\bigl(2000,\; D_{\max} + 1,\; K n\bigr) \;=\; O(k^2 n^2), \qquad P_{\mathrm{top}} \;:=\; 8D + 1 \;=\; O(k^2 n^2).$$
(Note that $K = (k+1)\lceil \log_2(|Q| 2^k) \rceil$ is a constant depending only on $M$.) By Lemma 3.1(3) and Lemma 4.2, $0 \le A \le 2^{Kn} \le 2^D < \prod_{D < p \le P_{\mathrm{top}}} p$. Therefore:
$$A \ge 1 \;\iff\; \exists \text{ prime } p \in (D, P_{\mathrm{top}}]\; \text{ such that } S_p(F) \not\equiv 0 \pmod p.$$

---

## 5. Deterministic Logspace Algorithm

Given input $w \in \Sigma^n$ (with fixed automaton $M = (Q, \Sigma, \$, k, \delta, q_0, F)$):
1. If $n = 0$, solve finite-state reachability on $\$$ in $O(1)$ space and accept/reject.
2. Compute $D = \max(2000, (n + d + 1) d(n - 1) + n + d + 1, K n)$ and $P_{\mathrm{top}} = 8D + 1$ in binary ($O(\log n)$ bits).
3. Loop over all strict chains $\emptyset = T_0 \subsetneq \cdots \subsetneq T_m = B$ ($O(1)$ choices) and all valid boundary tuples $\mathcal{B} = ((i_\tau, q_\tau, \sigma_\tau))_{\tau=1}^m$ ($O(n^d)$ choices, $O(d \log n)$ bits):
   a. Check condition (3) (phase $m + 1$ NFA reachability from $(i'_m, q'_m)$ to $(n+1, F)$) in $O(|Q| + \log n)$ bits using a $|Q|$-bit state vector and scanning $i$ from $i'_m$ to $n + 1$. If it fails, continue.
   b. Loop over all integers $p \in \{D + 1, \dots, P_{\mathrm{top}}\}$ ($O(\log n)$ bits). Test primality of $p$ by trial division up to $\lfloor \sqrt{p} \rfloor$ in $O(\log p)$ bits; skip composite $p$.
   c. Initialize `acc := 0` (mod $p$). Loop over all tuples $(x_2, \dots, x_k) \in \{1, \dots, p - 1\}^d$ ($d$ counters of $O(\log p)$ bits each):
      - Compute $F(x_2, \dots, x_k) \bmod p$ sequentially across phases $\tau = 1, \dots, m$:
        - Maintain a running scalar `prod := 1` (mod $p$) and, inside phase $\tau$, a running row vector $v \in \mathbb{F}_p^{|Q|}$ initialized to $e_{q'_{\tau-1}}^\top$.
        - For each tape position $i = i'_{\tau-1}, \dots, i_\tau$ (reading $w_i$ directly from the read-only input tape, with $w_{n+1} = \$$):
          1. Form the $|Q| \times |Q|$ matrix $E := E_{\tau, w_i}(x) \bmod p$ (constant size $|Q|^2$, each entry computed from the fixed automaton $M$ and current $(x_2, \dots, x_k) \bmod p$).
          2. Compute $H := \sum_{r=0}^{L} E^r \bmod p$ (where $L = d(n-1)$) as the upper-right $|Q| \times |Q|$ block of the $2|Q| \times 2|Q|$ block matrix power
             $$\begin{pmatrix} E & I_{|Q|} \\ 0 & I_{|Q|} \end{pmatrix}^{L + 1} \bmod p$$
             via binary exponentiation. (Indeed, by induction on $t \ge 1$, $\begin{pmatrix} E & I \\ 0 & I \end{pmatrix}^t = \begin{pmatrix} E^t & \sum_{r=0}^{t-1} E^r \\ 0 & I \end{pmatrix}$.) This uses $O(|Q|^2 \log p + \log L) = O(\log n)$ bits.
          3. Update $v^\top \leftarrow v^\top H \bmod p$.
          4. If $i < i_\tau$, form $R := R_{\tau, w_i}(x) \bmod p$ and update $v^\top \leftarrow v^\top R \bmod p$.
        - Multiply `prod` by $(v^\top Z_\tau) \cdot W_\tau(x) \bmod p$.
      - Compute $y := \prod_{j=2}^k x_j^{p - n} \bmod p$ via binary exponentiation ($O(\log p)$ bits) and update `acc := (acc + y * prod) mod p`.
   d. If `acc != 0`, **ACCEPT**.
4. If no chain, boundary tuple, and prime yield `acc != 0`, **REJECT**.

**Correctness.** Follows immediately from Claim 2.1, Lemma 3.1, Lemma 4.1, Lemma 4.2, and the exact block-matrix identity for $\sum_{r=0}^L E^r$.

**Space and time complexity.** For fixed $M$ ($k, d, |Q|, |\Sigma|, K$ constants), every loop variable, matrix, vector, and arithmetic register stores at most $O(|Q|^2 + d) = O(1)$ numbers of magnitude at most $O(P_{\mathrm{top}}^2) = O(n^4)$, i.e., $O(\log n)$ bits each (all intermediate products modulo $p$ are bounded by $p^2$, using $2 \lceil \log_2 p \rceil$ bits). Thus total worktape space is **$O(\log n)$**, proving $L(M) \in \mathsf{L}$. Total running time is $O\!\left(n^d \cdot P_{\mathrm{top}}^{d+1} \cdot n \cdot \mathrm{polylog}(n)\right) = \tilde{O}(n^{3d + 3}) = \mathrm{poly}(n)$. $\blacksquare$

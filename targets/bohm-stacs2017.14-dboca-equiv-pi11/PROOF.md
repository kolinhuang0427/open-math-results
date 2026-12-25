# `ω`-Language Equivalence for Deterministic Büchi 1-Counter Automata Is `Π_1^1`-Complete

We resolve the first open problem posed in Section 5 (*Conclusion and outlook*, p. 14:12) of Böhm, Göller, Halfon, and Hofman, *"On Büchi One-Counter Automata"* (*STACS 2017*, *LIPIcs* **66**:14:1–14:13, `doi:10.4230/LIPIcs.STACS.2017.14`), by determining the exact analytical-hierarchy complexity of `ω`-language equivalence for deterministic Büchi 1-counter automata (`Equiv(DBOCA)`): it is **`Π_1^1`-complete** under computable (in fact primitive-recursive) many-one reductions.

*(The second problem in §5 — the exact complexity of `ω`-language universality for nondeterministic Büchi 1-counter nets — is not addressed here.)*

---

## 1. Definitions and Statement

Following STACS 2017 Section 2 (pp. 14:3–14:4):

- A **deterministic 1-counter automaton (DBOCA)** is a tuple $A = (Q_A, \Sigma_A, \delta_A, q_0, F_A)$, where $Q_A$ and $\Sigma_A$ are finite sets of control states and input letters, $F_A \subseteq \delta_A$ is the set of accepting transitions, and
  $$\delta_A \subseteq Q_A \times \Sigma_A \times \{0, 1\} \times \{-1, 0, 1\} \times Q_A$$
  satisfies:
  1. if $(q, a, 0, u, q') \in \delta_A$ then $u \in \{0, 1\}$ (the counter cannot become negative; note STACS 2017 §2, p. 14:3 syntactically permits $(q, a, 0, -1, q') \in \delta_A$, which can never fire since configurations lie in $Q_A \times \mathbb{N}$ and is therefore dead/stuck, already handled by $c_t = \bot$ in §2, while our constructed DBOCA $B$ satisfies $\sigma = 0 \implies u \in \{0, 1\}$ and completeness);
  2. for every $(q, a, \sigma) \in Q_A \times \Sigma_A \times \{0, 1\}$, there is **at most one** transition $(q, a, \sigma, u, q') \in \delta_A$.
  We call $A$ **complete** if there is **exactly one** transition for every $(q, a, \sigma) \in Q_A \times \Sigma_A \times \{0, 1\}$.
- Define $\operatorname{sgn} : \mathbb{N} \to \{0, 1\}$ by $\operatorname{sgn}(0) = 0$ and $\operatorname{sgn}(n) = 1$ for $n \ge 1$.
- A configuration is $q(n) \in Q_A \times \mathbb{N}$. A transition $\tau = (q, a, \sigma, u, q') \in \delta_A$ moves $q(n) \xrightarrow{\tau} q'(n+u)$ iff $\operatorname{sgn}(n) = \sigma$.
- For $w = w[1] w[2] \cdots \in \Sigma_A^\omega$ (1-indexed), an **$\omega$-run** $\rho = \rho[1]\rho[2]\cdots \in \delta_A^\omega$ from $c_0 = p(m)$ on $w$ is a sequence of transitions with $c_{j-1} \xrightarrow{\rho[j]} c_j$ and $\operatorname{Read}(\rho[j]) = w[j]$ for all $j \ge 1$. It is **accepting** if $\rho[j] \in F_A$ for infinitely many $j \ge 1$, and **rejecting** otherwise.
- $L^\omega(A, p(m)) = \{w \in \Sigma_A^\omega \mid \text{there is an accepting }\omega\text{-run of }A\text{ from }p(m)\text{ on }w\}$.
- **`Equiv(DBOCA)`:** Given a DBOCA $A$ and two configurations $p(m), q(n)$, decide whether $L^\omega(A, p(m)) = L^\omega(A, q(n))$.

**Theorem 1.** `Equiv(DBOCA)` is **`Π_1^1`-complete** under computable many-one reductions. Moreover, hardness holds already for complete, $\varepsilon$-free DBOCAs with $m = n = 0$ (and equivalently for two separate DBOCAs, and for state-based as well as transition-based Büchi acceptance).

---

## 2. Upper Bound: `Equiv(DBOCA)` $\in \Pi_1^1$

Let $(A, p(m), q(n))$ be an instance of `Equiv(DBOCA)`. Fix a computable bijection $\iota : \{0, \dots, |\Sigma_A| - 1\} \to \Sigma_A$. Any function $f \in \mathbb{N}^\omega$ encodes an infinite word $w_f \in \Sigma_A^\omega$ (when $\forall j \ge 1,\; f(j-1) < |\Sigma_A|$) via $w_f[j] = \iota(f(j-1))$.

Because $A$ is deterministic, for any start configuration $s(k) \in Q_A \times \mathbb{N}$, any $f \in \mathbb{N}^\omega$ with $\forall j,\; f(j) < |\Sigma_A|$, and any $t \ge 1$, the finite prefix of transitions $\rho[1], \dots, \rho[t]$ and configurations $c_0, \dots, c_t$ (or $\bot$ if the unique run gets stuck before step $t$) is a primitive-recursive (indeed, uniformly computable) function of $(A, s, k, f(0), \dots, f(t-1))$.

Let $\operatorname{Acc}(A, s, k, f)$ be the formula
$$\bigl(\forall t \ge 1,\; c_t(A, s, k, f) \neq \bot\bigr) \;\wedge\; \bigl(\forall t \ge 1,\; \exists r \ge t,\; \rho_r(A, s, k, f) \in F_A\bigr).$$
This formula contains only number quantifiers over a recursive matrix, so it is arithmetical (in fact $\Pi_2^0$ relative to $f$). Consequently,
$$L^\omega(A, p(m)) = L^\omega(A, q(n)) \iff \forall f \in \mathbb{N}^\omega,\; \Bigl[\bigl(\forall j \in \mathbb{N},\; f(j) < |\Sigma_A|\bigr) \longrightarrow \bigl(\operatorname{Acc}(A, p, m, f) \leftrightarrow \operatorname{Acc}(A, q, n, f)\bigr)\Bigr].$$
The bracketed matrix is arithmetical, preceded by a single universal function quantifier $\forall f \in \mathbb{N}^\omega$. Thus `Equiv(DBOCA)` $\in \Pi_1^1$.

*(The exact same argument holds for two separate DBOCAs $(A_1, p(m))$ and $(A_2, q(n))$, and for state-based Büchi acceptance where $\rho_r \in F_A$ is replaced by $\operatorname{state}(c_r) \in F_A$.)* $\square$

---

## 3. Canonical `Π_1^1`-Complete Source Problem

By Kleene's normal form theorem for $\Pi_1^1$ predicates (Kleene 1955; Rogers, *Theory of Recursive Functions and Effective Computability*, Ch. 16), the set of indices of **well-founded primitive-recursive trees** on $\mathbb{N}^{<\omega}$ is $\Pi_1^1$-complete under computable many-one reductions.

Concretely, let $R(e, \sigma)$ be a fixed primitive-recursive predicate on $e \in \mathbb{N}$ and finite sequences $\sigma \in \mathbb{N}^{<\omega}$ such that for every $\Pi_1^1$ set $S \subseteq \mathbb{N}$ there is a computable (in fact primitive-recursive) reduction $g$ with
$$x \in S \iff \neg\,\exists f \in \mathbb{N}^\omega,\; \forall n \in \mathbb{N},\; R\bigl(g(x),\, (f(0), \dots, f(n-1))\bigr).$$
*(Such a uniform $R$ exists directly from Kleene's function-oracle $T_1^1$-predicate: fix a primitive-recursive pairing bijection $\langle \cdot, \cdot \rangle$ with projections $\pi_1, \pi_2$, and set $R(e, \sigma) \iff \neg T_1^1(\pi_1(e), \pi_2(e), \bar{\sigma})$. Any $\Pi_1^1$ set $S$ has the form $\{x : \forall f \in \mathbb{N}^\omega,\; \exists n \in \mathbb{N},\; T_1^1(e_0, x, \bar{f}(n))\}$ for a fixed index $e_0$, so the primitive-recursive reduction $g(x) := \langle e_0, x \rangle$ satisfies $R(g(x), \sigma) \iff \neg T_1^1(e_0, x, \bar{\sigma})$ uniformly for all $\Pi_1^1$ sets $S$.)*

For each $e \in \mathbb{N}$, define the **prefix-closed** tree
$$T_e := \{\sigma \in \mathbb{N}^{<\omega} \mid \forall k \in \{0, \dots, |\sigma|\},\; R(e, \sigma[0..k-1])\},$$
where $\sigma[0..-1]$ denotes the empty sequence $\varepsilon$. Clearly:
1. $T_e$ is prefix-closed ($\tau \preceq \sigma \in T_e \implies \tau \in T_e$);
2. Membership in $T_e$ is primitive recursive (uniformly in $e$);
3. $T_e$ is **well-founded** (has no infinite branch $f \in \mathbb{N}^\omega$ with $(f(0), \dots, f(n-1)) \in T_e$ for all $n \ge 0$) if and only if $\neg\,\exists f \in \mathbb{N}^\omega,\; \forall n \in \mathbb{N},\; R(e, (f(0), \dots, f(n-1)))$.

We construct, uniformly and computably from $e$, a complete $\varepsilon$-free DBOCA $B$ with distinguished states $q_0^{(1)}, q_0^{(2)}$ such that
$$T_e \text{ is well-founded} \iff L^\omega(B, q_0^{(1)}(0)) = L^\omega(B, q_0^{(2)}(0)).$$

If $\varepsilon \notin T_e$, then $T_e = \emptyset$ is well-founded; we output the trivial complete 2-state DBOCA with $Q = \{q_0^{(1)}, q_0^{(2)}\}$, $\Sigma = \{\#\}$, self-loops with $u = 0$, and $F = \emptyset$, for which $L^\omega(q_0^{(1)}(0)) = L^\omega(q_0^{(2)}(0)) = \emptyset$.

Henceforth assume **$\varepsilon \in T_e$**.

---

## 4. Explicit Bijection $\operatorname{code} : \mathbb{N}^{<\omega} \to \mathbb{N}_{\ge 1}$

Define $\operatorname{code} : \mathbb{N}^{<\omega} \to \mathbb{N}_{\ge 1}$ recursively by:
$$\operatorname{code}(\varepsilon) := 1, \qquad \operatorname{code}(\sigma \cdot x) := 2^x \cdot \bigl(2 \cdot \operatorname{code}(\sigma) - 1\bigr) + 1 \quad (\sigma \in \mathbb{N}^{<\omega},\; x \in \mathbb{N}).$$

**Lemma 2.** $\operatorname{code}$ is a computable bijection from $\mathbb{N}^{<\omega}$ onto $\mathbb{N}_{\ge 1}$, and $\operatorname{code}(\sigma) < \operatorname{code}(\sigma \cdot x)$ for all $\sigma \in \mathbb{N}^{<\omega}$ and $x \in \mathbb{N}$.

*Proof.* Every integer $m \ge 1$ satisfies either $m = 1$ (uniquely decoded as $\varepsilon$), or $m \ge 2$. In the latter case, $m - 1 \ge 1$ has a unique factorization $m - 1 = 2^x \cdot (2p + 1)$ with $x, p \in \mathbb{N}$ (where $x = v_2(m - 1)$ is the 2-adic valuation of $m - 1$). Setting $m' := p + 1 \ge 1$, we have $2m' - 1 = 2p + 1$, so $m = 2^x(2m' - 1) + 1$, and moreover
$$m' = p + 1 \le 2p + 1 \le 2^x(2p + 1) = m - 1 < m.$$
By strong induction on $m$, $m'$ decodes uniquely to some $\sigma \in \mathbb{N}^{<\omega}$, and $m$ decodes uniquely to $\sigma \cdot x$. Conversely, given $\sigma$ and $x$, $\operatorname{code}(\sigma) \ge 1$ implies $2\operatorname{code}(\sigma) - 1$ is odd and positive, so $\operatorname{code}(\sigma \cdot x) \ge 2$ uniquely recovers $x$ and $\operatorname{code}(\sigma)$, hence $\sigma$. $\square$

Let $\operatorname{decode} : \mathbb{N}_{\ge 1} \to \mathbb{N}^{<\omega}$ denote the inverse bijection. Clearly the predicate $P_e(m) := (m \ge 1 \wedge \operatorname{decode}(m) \in T_e)$ is primitive recursive (uniformly in $e$).

---

## 5. Nondeterministic 2-Counter Machine $M$

We construct a nondeterministic (unlabeled) 2-counter machine $M = (Q_M, \delta_M, q_0, q_f)$ with transitions $\tau = (r, \sigma_1, \sigma_2, u_1, u_2, r') \in \delta_M \subseteq Q_M \times \{0,1\}^2 \times \{-1,0,1\}^2 \times Q_M$ (requiring $\sigma_i = 0 \implies u_i \in \{0, 1\}$), satisfying:
- $q_0 \neq q_f$;
- $q_0$ has **no incoming** transitions in $\delta_M$;
- $q_f$ has **no outgoing** transitions in $\delta_M$;
- every transition with $r' = q_f$ has $\sigma_2 = 0$ and $u_2 = 0$ (so $M$ reaches $q_f$ only with counter 2 equal to $0$).

Write $q_0(m, 0) \xrightarrow{w}_M q_f(m', 0)$ if $w = \tau_1 \cdots \tau_s \in \delta_M^*$ ($s \ge 1$) is a valid run of $M$ from $q_0(m, 0)$ to $q_f(m', 0)$.

**Lemma 3 (Register-to-2-Counter Simulation Preserving Coprime Cofactors).**
Let $p_1 = 2, p_2 = 3, p_3 = 5, p_4 = 7, p_5 = 11$ be the first five primes, and let $N_5 = p_1 p_2 p_3 p_4 p_5 = 2310$.
Every integer $m \ge 1$ factors uniquely as
$$m = p_1^{r_1} p_2^{r_2} p_3^{r_3} p_4^{r_4} p_5^{r_5} \cdot k$$
with $r_1, \dots, r_5 \in \mathbb{N}$ and $k \in \mathbb{N}_{\ge 1}$, $\gcd(k, N_5) = 1$.
For any 5-register machine program with instructions $\operatorname{INC}(j)$ ($r_j \leftarrow r_j + 1$) and $\operatorname{DEC\_OR\_ZERO}(j, L_{\mathrm{dec}}, L_{\mathrm{zero}})$ (if $r_j > 0$ then $r_j \leftarrow r_j - 1$ and jump to $L_{\mathrm{dec}}$; else jump to $L_{\mathrm{zero}}$), each instruction compiles to a finite gadget of 2-counter transitions (using fresh internal states) that, entered at $(m, 0)$ with $m \ge 1$, deterministically exits at $(m', 0)$ with $m' \ge 1$, implementing the exact update on $(r_1, \dots, r_5)$ while leaving the cofactor $k$ **identical**.

*Proof.* We give both macros explicitly (for every step, $\sigma_2$ may be arbitrary unless stated, or we branch on $\sigma_2 \in \{0,1\}$; since the macro starts and ends at $c_2 = 0$, the exact sequence of transitions is unique for a given $m \ge 1$):

1. **`INC(j)`:**
   - Phase A (multiply by $p_j$ into $c_2$): while $c_1 > 0$, decrement $c_1$ by $1$ and increment $c_2$ by $p_j$ (as $p_j$ consecutive transitions with $u_1 = 0, u_2 = +1$). On $c_1 = 0$, we have $(c_1, c_2) = (0, p_j m)$.
   - Phase B (transfer $c_2$ back to $c_1$): while $c_2 > 0$, decrement $c_2$ by $1$ and increment $c_1$ by $1$. On $c_2 = 0$, we have $(c_1, c_2) = (p_j m, 0)$.
   Since $m \ge 1$, $p_j m \ge 2 \ge 1$, $r_j$ increases by $1$, all other $r_{j'}$ and $k$ are unchanged.

2. **`DEC_OR_ZERO(j, L_dec, L_zero)`:**
   - Phase A (divide $c_1$ by $p_j$ tracking remainder $\mathrm{rem} \in \{0, \dots, p_j - 1\}$ in finite control, initialized to $0$): while $c_1 > 0$, decrement $c_1$ by $1$; if $\mathrm{rem} < p_j - 1$, update $\mathrm{rem} \leftarrow \mathrm{rem} + 1$; else reset $\mathrm{rem} \leftarrow 0$ and increment $c_2$ by $1$. When $c_1 = 0$, writing $m = p_j q + \mathrm{rem}$ with $0 \le \mathrm{rem} < p_j$, we have $(c_1, c_2) = (0, q)$ and finite-control remainder $\mathrm{rem}$.
   - Phase B1 (if $\mathrm{rem} = 0$, i.e., $p_j \mid m$, equivalently $r_j > 0$): transfer $c_2$ back to $c_1$. On $c_2 = 0$, $(c_1, c_2) = (m / p_j, 0)$, so $m/p_j \ge 1$, $r_j$ decreases by $1$, and all other $r_{j'}$ and $k$ are unchanged. Jump to $L_{\mathrm{dec}}$.
   - Phase B2 (if $\mathrm{rem} > 0$, i.e., $p_j \nmid m$, equivalently $r_j = 0$): while $c_2 > 0$, decrement $c_2$ by $1$ and increment $c_1$ by $p_j$; then increment $c_1$ by $\mathrm{rem}$. On completion, $(c_1, c_2) = (p_j q + \mathrm{rem}, 0) = (m, 0)$, so $(r_1, \dots, r_5)$ and $k$ are completely unchanged. Jump to $L_{\mathrm{zero}}$.

Note that every transition executes inside the macro's fresh state set and never decrements a zero counter. Since each macro preserves $c_1 \ge 1$, $c_2 = 0$, and $k$, composition preserves them inductively. $\square$

*(Remark: In our transition tuples $(r, \sigma_1, \sigma_2, u_1, u_2, r')$, each step that needs to ignore $\sigma_2$ uses two explicit transitions, one for $\sigma_2 = 0$ and one for $\sigma_2 = 1$; similarly, the loop exit on $c_1 = 0$ checks $\sigma_1 = 0$ and the loop body checks $\sigma_1 = 1$. Thus the macros are finite collections of valid 2-counter transitions with no extra features.)*

**Lemma 4 (Specification of $M$).**
Assume $\varepsilon \in T_e$. From $e$, we can computably construct a nondeterministic 2-counter machine $M$ (with $q_0 \neq q_f$, no incoming edges to $q_0$, no outgoing edges from $q_f$, and all edges into $q_f$ having $\sigma_2 = u_2 = 0$) such that for all $m, m' \in \mathbb{N}$:
1. If $m = 0$, then $q_0(0, 0) \xrightarrow{*}_M q_f(m', 0) \iff m' = 2 = 2^{\operatorname{code}(\varepsilon)}$.
2. If $m \ge 1$, then $q_0(m, 0) \xrightarrow{*}_M q_f(m', 0)$ if and only if:
   - $v_2(m) \ge 1$ and $\sigma := \operatorname{decode}(v_2(m)) \in T_e$; and
   - there exists $x \in \mathbb{N}$ such that $\sigma \cdot x \in T_e$ and $m' = 2^{\operatorname{code}(\sigma \cdot x)} \cdot k_m$, where $k_m \ge 1$ is the unique cofactor of $m$ coprime to $N_5 = 2310$ (in particular, $v_2(m') = \operatorname{code}(\sigma \cdot x) \ge 2$ and $m' \ge 4$).

*Proof.* From the initial state $q_0$ (testing $\sigma_2 = 0$), $M$ branches on $\sigma_1 \in \{0, 1\}$:

- **Branch 0 ($\sigma_1 = 0, \sigma_2 = 0$):** Two deterministic increments on $c_1$ take $q_0(0, 0) \to q_{\mathrm{init}}(1, 0) \to q_f(2, 0)$ (with $\sigma_2 = 0, u_2 = 0$ throughout). Since $\varepsilon \in T_e$ and $\operatorname{code}(\varepsilon) = 1$, this satisfies (1) identically.
- **Branch 1 ($\sigma_1 = 1, \sigma_2 = 0$):** $M$ enters a compiled 5-register program (via Lemma 3, leaving $k = k_m$ untouched throughout):
  1. **Clear $r_2, r_3, r_4, r_5$:** for each $j \in \{2, 3, 4, 5\}$, loop `DEC_OR_ZERO(j, self, next)`. This leaves $r_1 = v_2(m)$ and $r_2 = r_3 = r_4 = r_5 = 0$.
  2. **Require $r_1 \ge 1$:** call `DEC_OR_ZERO(1, L_ok, L_dead)` (where `L_dead` has no outgoing transitions); at `L_ok`, call `INC(1)`. Thus execution proceeds iff $v_2(m) \ge 1$, with $r_1 = v_2(m) = \operatorname{code}(\sigma)$ for a unique $\sigma \in \mathbb{N}^{<\omega}$.
  3. **Save $r_1$ into $r_4$:** while `DEC(1)`: `INC(2); INC(4)`; then while `DEC(2)`: `INC(1)`. Now $r_1 = r_4 = \operatorname{code}(\sigma)$ and $r_2 = r_3 = r_5 = 0$.
  4. **Verify $P_e(r_1)$:** run a fixed deterministic 3-register machine on $(r_1, r_2, r_3)$ (never touching $r_4$ or $r_5$) deciding the total primitive-recursive predicate $P_e(r_1) = (\operatorname{decode}(r_1) \in T_e)$, clearing $r_1, r_2, r_3$ to $0$ and jumping to step 5 if true, or to `L_dead` if false. *(By Minsky 1961, every total computable predicate on $\mathbb{N}$ is decidable by a deterministic 3-register machine — indeed, two registers encode the left and right halves of a Turing machine's binary tape and the third serves as scratch; upon accepting, each register is decremented to $0$.)* On exit, $r_4 = \operatorname{code}(\sigma)$ and $r_1 = r_2 = r_3 = r_5 = 0$, and execution reaches step 5 iff $\sigma \in T_e$.
  5. **Nondeterministically choose $x \in \mathbb{N}$:** repeatedly either execute `INC(5)` and stay in step 5, or exit to step 6. On exit, $r_5 = x$ for an arbitrary $x \in \mathbb{N}$.
  6. **Compute $r_1 := \operatorname{code}(\sigma \cdot x) = 2^{r_5}(2 r_4 - 1) + 1$:**
     - `DEC_OR_ZERO(4, L_a, L_dead)` (succeeds since $r_4 \ge 1$); `INC(1)`;
     - while `DEC(4)`: `INC(1); INC(1)` (now $r_1 = 2\operatorname{code}(\sigma) - 1$, $r_4 = 0$);
     - while `DEC(5)`: (while `DEC(1)`: `INC(2); INC(2)`); (while `DEC(2)`: `INC(1)`) (doubles $r_1$ exactly $x$ times; now $r_1 = 2^x(2\operatorname{code}(\sigma) - 1)$, $r_2 = r_5 = 0$);
     - `INC(1)` (now $r_1 = 2^x(2\operatorname{code}(\sigma) - 1) + 1 = \operatorname{code}(\sigma \cdot x) \ge 2$, and $r_2 = r_3 = r_4 = r_5 = 0$).
  7. **Save $r_1$ into $r_4$:** exact same copy as step 3, giving $r_1 = r_4 = \operatorname{code}(\sigma \cdot x)$, $r_2 = r_3 = r_5 = 0$.
  8. **Verify $P_e(r_1)$:** exact same 3-register decider as step 4 on $(r_1, r_2, r_3)$ (never touching $r_4, r_5$). Proceeds iff $\sigma \cdot x \in T_e$, leaving $r_4 = \operatorname{code}(\sigma \cdot x)$ and $r_1 = r_2 = r_3 = r_5 = 0$.
  9. **Restore $r_1$ and finish:** while `DEC(4)`: `INC(1)`, leaving $r_1 = \operatorname{code}(\sigma \cdot x)$, $r_2 = r_3 = r_4 = r_5 = 0$, hence $(c_1, c_2) = (2^{\operatorname{code}(\sigma \cdot x)} \cdot k_m, 0)$. Finally take a single transition $(\ell_{\mathrm{fin}}, 1, 0, 0, 0, q_f)$ (valid since $c_1 \ge 4 \ge 1$ and $c_2 = 0$).

(All internal states, including `L_dead`, are fresh and distinct from $q_0$ and $q_f$, and `L_dead` has no outgoing transitions.) Claim (2) follows immediately, and since $\gcd(k_m, 2) = 1$, $v_2(m') = \operatorname{code}(\sigma \cdot x) \ge 2$ and $m' \ge 4$. $\square$

---

## 6. Deterministic Büchi 1-Counter Automaton $B$

Given $M = (Q_M, \delta_M, q_0, q_f)$ from Lemma 4, we adapt the two-copy role-swapping construction of STACS 2017 Section 3 (pp. 14:5–14:6). The **single key modification** is that at the block separator $\#$, copy $Q^{(1)}$ restarts from $q_f^{(1)}$ to $q_0^{(1)}$ **without resetting counter 1** (allowing both $\sigma = 0$ and $\sigma = 1$), whereas copy $Q^{(2)}$ still restarts from $q_f^{(2)}$ to $q_0^{(2)}$ **only when counter 2 is $0$** ($\sigma = 0$). This allows $c_1$ to carry the tree node encoding $m_\ell$ across consecutive blocks while forcing $c_2 = 0$ at every block boundary — which still guarantees exact configuration collision if the accepting run ever enters the error state $p^{(1)}$.

Formally, let $Q^{(1)} = \{q^{(1)} \mid q \in Q_M\}$ and $Q^{(2)} = \{q^{(2)} \mid q \in Q_M\}$ be disjoint copies of $Q_M$, and let $p^{(1)}, p^{(2)}$ be two fresh states. Define $B = (Q, \Sigma, \delta, q_0^{(1)}, F)$:
- $Q := Q^{(1)} \uplus Q^{(2)} \uplus \{p^{(1)}, p^{(2)}\}$.
- $\Sigma := \delta_M \uplus \{\#\}$ (with $\#$ a fresh symbol).
- For every $(s, a, \sigma) \in Q \times \Sigma \times \{0, 1\}$, define the unique transition in $\delta$ as follows:
  1. **Simulation ($s = q^{(i)} \in Q^{(i)}$, $a = \tau = (r, \sigma_1, \sigma_2, u_1, u_2, r') \in \delta_M$):**
     - If $q = r$ and $\sigma = \sigma_i$: $(q^{(i)}, \tau, \sigma, u_i, r'^{(i)})$.
     - Otherwise (incompatible mode): $(q^{(i)}, \tau, \sigma, 0, p^{(i)})$.
  2. **Separator ($s = q^{(i)} \in Q^{(i)}$, $a = \#$):**
     - If $i = 1$ and $q = q_f$: $\tau_3^{(\sigma)} := (q_f^{(1)}, \#, \sigma, 0, q_0^{(1)})$ (**for both $\sigma = 0$ and $\sigma = 1$**).
     - If $i = 2$, $q = q_f$, and $\sigma = 0$: $\tau_4 := (q_f^{(2)}, \#, 0, 0, q_0^{(2)})$ (**$\sigma = 0$ only**).
     - Otherwise: $(q^{(i)}, \#, \sigma, 0, p^{(i)})$.
  3. **Error-draining and role-swap ($s = p^{(i)}$, $i \in \{1, 2\}$):**
     - If $\sigma = 1$ (for any $a \in \Sigma$): $(p^{(i)}, a, 1, -1, p^{(i)})$.
     - If $\sigma = 0$ and $a \in \delta_M$: $(p^{(i)}, a, 0, 0, p^{(i)})$.
     - If $\sigma = 0$ and $a = \#$: $\tau_i := (p^{(i)}, \#, 0, 0, q_0^{(3-i)})$.
- **Accepting transitions:**
  $$F := \{\tau_2,\; \tau_3^{(0)},\; \tau_3^{(1)}\} = \{(p^{(2)}, \#, 0, 0, q_0^{(1)}),\; (q_f^{(1)}, \#, 0, 0, q_0^{(1)}),\; (q_f^{(1)}, \#, 1, 0, q_0^{(1)})\}.$$

**Observations.**
- Every $(s, a, \sigma) \in Q \times \Sigma \times \{0, 1\}$ has **exactly one** transition in $\delta$, and whenever $\sigma = 0$ its counter update is $u \in \{0, 1\}$ (since compatible simulation inherits $\sigma_i = 0 \implies u_i \in \{0,1\}$ from $M$, and all other $\sigma = 0$ transitions have $u = 0$). Hence $B$ is **deterministic and complete**, so every $w \in \Sigma^\omega$ has a unique infinite run from every configuration.
- Because $q_0$ has no incoming transitions in $\delta_M$, the transitions in $\delta$ whose target state is $q_0^{(1)}$ are **precisely** the transitions in $F$. Thus transition-based acceptance with $F$ is identical to **state-based** Büchi acceptance with accepting state set $\{q_0^{(1)}\}$.

---

## 7. Proof of Correctness

For $j \in \{1, 2\}$ and $h \ge 1$, say a suffix $\rho[h, \infty]$ of an $\omega$-run $\rho$ is **$j$-pure** if every $\rho[t]$ ($t \ge h$) has both source and target state in $Q^{(j)}$. Say $\rho[h, \infty]$ is **$p^{(1)}$-free** if no $\rho[t]$ ($t \ge h$) has $p^{(1)}$ as source or target state.

**Lemma 5 (Rejecting Runs Are Eventually `2`-Pure).**
Let $\beta$ be an $\omega$-run of $B$ with configuration sequence $c_0, c_1, c_2, \dots$ (so $c_{t-1} \xrightarrow{\beta[t]} c_t$) on a word $w \in \Sigma^\omega$ containing infinitely many $\#$'s. If $\beta$ is rejecting, then there exists $h_0 \ge 1$ such that $\beta[h_0, \infty]$ is `2`-pure. Consequently, for every $t \ge h_0$, if $w[t] = \#$, then $\beta[t] = \tau_4$ and $c_t = q_0^{(2)}(0)$.

*Proof.* Since $\beta$ is rejecting and $F = \{\tau_2, \tau_3^{(0)}, \tau_3^{(1)}\}$, choose $k_0 \ge 1$ such that $\beta[t] \notin F$ for all $t \ge k_0$.

First observe the **draining fact**: if $\operatorname{state}(c_s) = p^{(i)}$ for some $s \ge k_0 - 1$ and $i \in \{1, 2\}$, let $m = \operatorname{counter}(c_s) \in \mathbb{N}$. Since $w[s+1, \infty]$ contains infinitely many $\#$'s, let $L \ge m + 1$ be least such that $w[s + L] = \#$. For $1 \le \ell \le m$, $c_{s+\ell-1} = p^{(i)}(m - \ell + 1)$ has counter $\ge 1$, so $\beta[s+\ell]$ decrements the counter by $1$ and stays in $p^{(i)}$, giving $c_{s+m} = p^{(i)}(0)$. For $m + 1 \le \ell \le L - 1$, $w[s+\ell] \in \delta_M$, so $\beta[s+\ell]$ loops at $p^{(i)}(0)$. At $\ell = L$, $w[s+L] = \#$, so $\beta[s+L] = \tau_i$ (with $s + L \ge s + 1 \ge k_0$) and $c_{s+L} = q_0^{(3-i)}(0)$.

Now analyze $\operatorname{state}(c_{k_0 - 1})$:
- **Case 1: $\operatorname{state}(c_{k_0 - 1}) \in Q^{(2)}$.** We claim $\beta[k_0, \infty]$ is `2`-pure ($h_0 := k_0$). Otherwise let $t \ge k_0$ be minimal with $\operatorname{state}(c_t) \notin Q^{(2)}$. The only transitions leaving $Q^{(2)}$ go to $p^{(2)}$, so $\operatorname{state}(c_t) = p^{(2)}$. By the draining fact (with $s = t \ge k_0$), $\beta$ executes $\tau_2 \in F$ at some step $t + L > k_0$, contradicting the choice of $k_0$.
- **Case 2: $\operatorname{state}(c_{k_0 - 1}) = p^{(2)}$.** By the draining fact (with $s = k_0 - 1$), $\beta$ executes $\tau_2 \in F$ at some step $\ge k_0$, contradiction.
- **Case 3: $\operatorname{state}(c_{k_0 - 1}) = p^{(1)}$.** By the draining fact (with $s = k_0 - 1$), $\beta$ reaches $c_r = q_0^{(2)}(0) \in Q^{(2)} \times \mathbb{N}$ at some $r \ge k_0$. Setting $h_0 := r + 1 > k_0$, Case 1 applies to $h_0 - 1 = r$ to show $\beta[h_0, \infty]$ is `2`-pure.
- **Case 4: $\operatorname{state}(c_{k_0 - 1}) \in Q^{(1)}$.** Since $w[k_0, \infty]$ contains infinitely many $\#$'s, there is a minimal $s \ge k_0$ such that either $\operatorname{state}(c_s) \notin Q^{(1)}$ or $w[s] = \#$. Then $\operatorname{state}(c_{s-1}) \in Q^{(1)}$. Since $s \ge k_0$, $\beta[s] \notin \{\tau_3^{(0)}, \tau_3^{(1)}\}$. By construction of $\delta$, every other transition from $Q^{(1)}$ that either leaves $Q^{(1)}$ or reads $\#$ has target $p^{(1)}$. Thus $\operatorname{state}(c_s) = p^{(1)}$. Applying the draining fact from $s$ yields $r > s \ge k_0$ with $c_r = q_0^{(2)}(0)$, and Case 1 applied with $h_0 := r + 1$ shows $\beta[h_0, \infty]$ is `2`-pure.

For the final sentence, if $t \ge h_0$ and $w[t] = \#$, then $\beta[t]$ reads $\#$ with source and target in $Q^{(2)}$, so by rule 2 of $\delta$ we must have $\beta[t] = \tau_4$ and $c_t = q_0^{(2)}(0)$. $\square$

**Lemma 6 (Distinguishing Words Yield Infinite Runs of $M$).**
If $L^\omega(B, q_0^{(1)}(0)) \neq L^\omega(B, q_0^{(2)}(0))$, then $T_e$ is ill-founded (has an infinite branch).

*Proof.* Let $w \in \Delta\bigl(L^\omega(B, q_0^{(1)}(0)),\, L^\omega(B, q_0^{(2)}(0))\bigr)$. By symmetry of $\Delta$, let $\alpha$ (with configurations $d_0, d_1, \dots$) be the accepting $\omega$-run and $\beta$ (with configurations $c_0, c_1, \dots$) be the rejecting $\omega$-run on $w$ (from $\{q_0^{(1)}(0), q_0^{(2)}(0)\}$ in whichever order).

1. **Infinitely many $\#$'s:** Every transition in $F$ reads $\#$. Since $\alpha$ hits $F$ infinitely often, $w$ contains infinitely many $\#$'s.
2. **$\beta$ is eventually `2`-pure:** By Lemma 5, there exists $h_0 \ge 1$ such that $\beta[h_0, \infty]$ is `2`-pure, and for all $t \ge h_0$, $w[t] = \# \implies c_t = q_0^{(2)}(0)$.
3. **$\alpha[h_0, \infty]$ is $p^{(1)}$-free:** Suppose for contradiction that some $k \ge h_0$ has $p^{(1)}$ as source or target of $\alpha[k]$. Pick $s \in \{k - 1, k\}$ with $\operatorname{state}(d_s) = p^{(1)}$, so $s + 1 \ge h_0$. Let $m_1 = \operatorname{counter}(d_s) \in \mathbb{N}$, and let $L \ge m_1 + 1$ be least such that $w[s + L] = \#$. By the exact same draining fact as in Lemma 5, $\alpha$ reaches $d_{s+L} = q_0^{(2)}(0)$. On the other hand, $s + L \ge s + 1 \ge h_0$ and $w[s + L] = \#$, so by step 2, $c_{s+L} = q_0^{(2)}(0)$. Thus $d_{s+L} = c_{s+L}$. Because $B$ is deterministic, $\alpha[s+L+1, \infty] = \beta[s+L+1, \infty]$, contradicting that $\alpha$ is accepting and $\beta$ is rejecting.
4. **$\alpha$ is eventually `1`-pure:** Since $\alpha$ is accepting, choose $k_1 \ge h_0$ with $\alpha[k_1] \in F$. Every transition in $F$ has target $q_0^{(1)} \in Q^{(1)}$, so $\operatorname{state}(d_{k_1}) = q_0^{(1)} \in Q^{(1)}$. Set $h_1 := k_1 + 1 > h_0$. By induction on $t \ge h_1$: if $\operatorname{state}(d_{t-1}) \in Q^{(1)}$, the only transition in $\delta$ leaving $Q^{(1)}$ goes to $p^{(1)}$, which is forbidden since $t \ge h_1 > h_0$ and $\alpha[h_0, \infty]$ is $p^{(1)}$-free; hence $\operatorname{state}(d_t) \in Q^{(1)}$. Thus $\alpha[h_1, \infty]$ is `1`-pure (and $\beta[h_1, \infty]$ is `2`-pure since $h_1 > h_0$).
5. **Extracting an infinite branch of $T_e$:** Since $w[h_1, \infty]$ contains infinitely many $\#$'s, factor it uniquely as
   $$w[h_1, \infty] = w_0 \# w_1 \# w_2 \# \cdots, \qquad w_\ell \in \delta_M^* \text{ for all } \ell \ge 0.$$
   For each $\ell \ge 1$, let $a_\ell$ be the index of the $\#$ immediately preceding $w_\ell$ (so $a_\ell \ge h_1$ and $w[a_\ell] = \#$), and let $b_\ell = a_\ell + |w_\ell| + 1 = a_{\ell+1}$ be the index of the $\#$ immediately following $w_\ell$.
   - Since $\alpha[h_1, \infty]$ is `1`-pure, $\alpha[a_\ell] \in \{\tau_3^{(0)}, \tau_3^{(1)}\}$, so $d_{a_\ell} = q_0^{(1)}(m_\ell)$ for some $m_\ell \in \mathbb{N}$; similarly $\alpha[b_\ell] \in \{\tau_3^{(0)}, \tau_3^{(1)}\}$ preserves the counter, so $d_{b_\ell - 1} = q_f^{(1)}(m_{\ell+1})$.
   - Since $\beta[h_1, \infty]$ is `2`-pure, $\beta[a_\ell] = \beta[b_\ell] = \tau_4$, so $c_{a_\ell} = q_0^{(2)}(0)$ and $c_{b_\ell - 1} = q_f^{(2)}(0)$.
   - For every intermediate step $t \in \{a_\ell + 1, \dots, b_\ell - 1\}$, $w[t] = \tau = (r, \sigma_1, \sigma_2, u_1, u_2, r') \in \delta_M$, and since $\alpha[t]$ stays in $Q^{(1)}$ and $\beta[t]$ stays in $Q^{(2)}$, both must execute the compatible simulation rule (rule 1 of $\delta$). Thus the underlying state sequence tracks $q_0 \to \cdots \to q_f$ along $w_\ell$, counter 1 matches $\sigma_1, u_1$ from $m_\ell$ to $m_{\ell+1}$, and counter 2 matches $\sigma_2, u_2$ from $0$ to $0$. (Also $|w_\ell| \ge 1$ since $q_0 \neq q_f$.)
   Therefore, for every $\ell \ge 1$,
   $$q_0(m_\ell, 0) \xrightarrow{w_\ell}_M q_f(m_{\ell+1}, 0).$$

   Apply Lemma 4:
   - At $\ell = 1$: whether $m_1 = 0$ (giving $m_2 = 2 = 2^{\operatorname{code}(\varepsilon)}$) or $m_1 \ge 1$ (giving $m_2 = 2^{\operatorname{code}(\sigma_1 \cdot x_1)} \cdot k_{m_1}$ with $\sigma_1 \cdot x_1 \in T_e$), in both cases $m_2 \ge 2$ and $\sigma_2 := \operatorname{decode}(v_2(m_2)) \in T_e$.
   - By induction on $\ell \ge 2$: since $m_\ell \ge 2 \ge 1$ and $q_0(m_\ell, 0) \xrightarrow{*}_M q_f(m_{\ell+1}, 0)$, Lemma 4(2) yields $x_\ell \in \mathbb{N}$ such that $\sigma_{\ell+1} := \operatorname{decode}(v_2(m_{\ell+1})) = \sigma_\ell \cdot x_\ell \in T_e$ (and $m_{\ell+1} \ge 4 \ge 2$).

   Thus $\sigma_2 \subsetneq \sigma_3 \subsetneq \sigma_4 \subsetneq \cdots$ is an infinite strictly extending chain in $T_e$. Since $T_e$ is prefix-closed, every finite prefix of the unique infinite word $f := \bigcup_{\ell \ge 2} \sigma_\ell \in \mathbb{N}^\omega$ belongs to $T_e$. Hence $T_e$ is ill-founded. $\square$

**Lemma 7 (Ill-Founded Trees Yield Distinguishing Words).**
If $T_e$ is ill-founded, then $L^\omega(B, q_0^{(1)}(0)) \neq L^\omega(B, q_0^{(2)}(0))$.

*Proof.* Let $f = (x_0, x_1, x_2, \dots) \in \mathbb{N}^\omega$ be an infinite branch of $T_e$, and write $\sigma_\ell := (x_0, \dots, x_{\ell-1}) \in T_e$ for each $\ell \ge 0$ (so $\sigma_0 = \varepsilon \in T_e$, and $\sigma_{\ell+1} = \sigma_\ell \cdot x_\ell \in T_e$). Set
$$m_0 := 0, \qquad m_\ell := 2^{\operatorname{code}(\sigma_{\ell - 1})} \quad (\ell \ge 1).$$
Note that for $\ell \ge 1$, the cofactor of $m_\ell$ coprime to $N_5 = 2310$ is $k_{m_\ell} = 1$, and $v_2(m_\ell) = \operatorname{code}(\sigma_{\ell - 1}) \ge 1$. By Lemma 4:
- $q_0(0, 0) \xrightarrow{w_0}_M q_f(2, 0) = q_f(m_1, 0)$ for some $w_0 \in \delta_M^*$ (since $\operatorname{code}(\varepsilon) = 1$);
- for every $\ell \ge 1$, since $\sigma_{\ell - 1} \in T_e$ and $\sigma_\ell = \sigma_{\ell - 1} \cdot x_{\ell - 1} \in T_e$, we have $q_0(m_\ell, 0) \xrightarrow{w_\ell}_M q_f(m_{\ell + 1}, 0)$ for some $w_\ell \in \delta_M^*$.

Consider the infinite word $w := w_0 \# w_1 \# w_2 \# \cdots \in \Sigma^\omega$:
- Starting from $q_0^{(1)}(0) = q_0^{(1)}(m_0)$, for each $\ell \ge 0$, reading $w_\ell$ faithfully simulates the counter-1 projection of $M$'s run from $q_0^{(1)}(m_\ell)$ to $q_f^{(1)}(m_{\ell+1})$ inside $Q^{(1)}$, and reading $\#$ executes $\tau_3^{(\operatorname{sgn}(m_{\ell+1}))} \in F$ to reach $q_0^{(1)}(m_{\ell+1})$. Thus $F$ is visited infinitely often, so $w \in L^\omega(B, q_0^{(1)}(0))$.
- Starting from $q_0^{(2)}(0)$, for each $\ell \ge 0$, reading $w_\ell$ faithfully simulates the counter-2 projection of $M$'s run from $q_0^{(2)}(0)$ to $q_f^{(2)}(0)$ inside $Q^{(2)}$, and reading $\#$ executes $\tau_4 \notin F$ to return to $q_0^{(2)}(0)$. Thus no transition in $F$ is ever visited, so $w \notin L^\omega(B, q_0^{(2)}(0))$.

Hence $w \in L^\omega(B, q_0^{(1)}(0)) \setminus L^\omega(B, q_0^{(2)}(0))$, so $L^\omega(B, q_0^{(1)}(0)) \neq L^\omega(B, q_0^{(2)}(0))$. $\square$

---

## 8. Conclusion

Combining Section 2 (`∈ Π_1^1`), Section 3 (`T_e` well-foundedness is `Π_1^1`-complete), Lemma 6, and Lemma 7:
$$T_e \text{ is well-founded} \iff L^\omega(B, q_0^{(1)}(0)) = L^\omega(B, q_0^{(2)}(0)),$$
and the map $e \mapsto (B, q_0^{(1)}(0), q_0^{(2)}(0))$ is computable. Therefore `Equiv(DBOCA)` is **`Π_1^1`-complete** (already for complete, $\varepsilon$-free DBOCAs with zero initial counters, for both transition-based and state-based Büchi acceptance, and for two separate DBOCAs by viewing the two copies $(B, q_0^{(1)}(0))$ and $(B, q_0^{(2)}(0))$ separately). $\square$

---

## 9. Scope and Non-Claims

- This establishes the exact analytical-hierarchy complexity (`Π_1^1`-complete) of Problem 1 from STACS 2017 §5 (`Equiv(DBOCA)`).
- It does **not** determine the exact complexity of Problem 2 from STACS 2017 §5 (`ω`-language universality of nondeterministic Büchi 1-counter nets, known `Σ_2^0`-hard from STACS 2017 §4 and trivially in `Π_2^1`).
- It does **not** claim Lean 4 formalization or external peer review; `verify.py` performs exact zero-float finite validation of the bijection, macros, compiled 2-counter machine $M$, DBOCA $B$ (determinism/completeness/state-based equivalence), concrete well-founded and ill-founded tree simulations, and adversarial runs.

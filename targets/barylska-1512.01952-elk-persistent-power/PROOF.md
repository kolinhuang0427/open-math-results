# Proof — `barylska-1512.01952-elk-persistent-power` (`Question 1`)

**Theorem.** For every fixed $k \in \mathbb{N}$, the class of place/transition Petri nets operating under the *$e/l$-$k$-persistent firing rule* (only $e/l$-$k$-persistent steps/computations are permitted) is **computationally equivalent to Turing machines** — matching the exact Turing-equivalence result for nonviolence nets ($k = 0$, $e/e$-persistent firing) of Barylska–Mikulski–Ochmański (`[BarMikOch]`, *Information and Computation* 223:67–77, 2013).

*(Scope note: this settles `Question 1` verbatim for every fixed $k \in \mathbb{N}$. It does not claim the unbounded variant $k = \infty$, i.e., $e/l$-$\infty$-persistent firing, where the reduction below does not apply.)*

## Definitions (verbatim from `arXiv:1512.01952v2`, `TCS.tex`)

Let $S = (P, T, F, M_0)$ be a p/t-net (`d21`–`d22`, `L104–L145`). We write $Ma$ if ${}^\bullet a \le M$, $MaM'$ if $Ma$ and $M' = (M - {}^\bullet a) + a^\bullet$, and extend this to $w \in T^*$. By Definition `d41` (`L354–L368`), a step $MaM'$ is *$e/l$-$k$-persistent* ($k \in \mathbb{N}$) iff
$$(\forall b \in T,\, b \neq a)\; Mb \implies (\exists w \in T^*)\,[|w| \le k \land Mawb].$$
For $k = 0$ this coincides with *$e/e$-persistence* (`d31`, `L304`): $Ma \land Mb \land a \neq b \implies Mab$.

(Why inclusion is nontrivial: if one runs a nonviolence net $S$ directly under the $e/l$-$k$-persistent firing rule with $k \ge 1$, the rule permits *more* computations than $e/e$-persistent firing, which can violate the guards blocking forbidden transitions — see `verify.py` negative control #1.)

## Proof

### Part 1: Upper Bound (Computable Simulation by Turing Machines)

Fix $k \in \mathbb{N}$ and any finite p/t-net $S = (P, T, F, M_0)$. At any marking $M \in \mathbb{N}^P$ and any transition $a \in T$ with $MaM'$, deciding whether the step $MaM'$ is $e/l$-$k$-persistent inspects only the finite $(k+1)$-component of the reachability tree of $(N, M')$ (Theorem `t45`, `TCS.tex:445–452`). Thus the set of $e/l$-$k$-persistently enabled transitions at every marking $M$ is finite and effectively computable, so a (nondeterministic) Turing machine can directly simulate $S$ under the standard stepwise $e/l$-$k$-persistent firing rule (`d41`). For the *trace-wise* reading, a nondeterministic Turing machine likewise simulates $S$ by tracking pending disabled transitions with a countdown $\le k$ (decremented at each step and cleared once re-enabled, requiring every countdown to clear before expiry). *(For the stronger *recursive* reading, the coinductive greatest fixed point is directly decidable on finite/bounded state spaces, and by König's lemma is $\Pi^0_1$ on general unbounded nets — every step's witness tree is finitely branching since $T$ is finite and $|w| \le k$.)*

### Part 2: Lower Bound (Exact Simulation of Nonviolence Nets for Every $k \in \mathbb{N}$)

For $k = 0$, $e/l$-$0$-persistent firing is literally $e/e$-persistent firing (nonviolence nets), which is computationally equivalent to Turing machines by `[BarMikOch]` (*Inf. Comput.* 223:67–77, 2013), as stated in `TCS.tex:792`.

Now fix any integer $k \ge 1$, and let $S = (P, T, F, M_0)$ be an arbitrary p/t-net. (The construction works verbatim for unit-weight p/t-nets as in `d21`–`d22` and also for weighted p/t-nets by keeping the original arc weights on ${}^\bullet t$ and $t^\bullet$ and assigning weight $1$ to all new arcs.) Define a p/t-net $S_k = (P_k, T_k, F_k, M_{0,k})$ as follows:

- **Places:**
  $$P_k := P \;\sqcup\; \{\mathrm{tok}\} \;\sqcup\; \{r_{t,i} \mid t \in T,\; 1 \le i \le k\},$$
  where $\mathrm{tok}$ and all $r_{t,i}$ are fresh distinct places. Thus $|P_k| = |P| + 1 + k|T|$.
- **Transitions:** For each $t \in T$, introduce $k + 1$ distinct transitions $t^{(0)}, t^{(1)}, \dots, t^{(k)}$ with:
  - ${}^\bullet t^{(0)} = {}^\bullet t \cup \{\mathrm{tok}\}$ and $(t^{(0)})^\bullet = \{r_{t,1}\}$;
  - for $1 \le i \le k - 1$: ${}^\bullet t^{(i)} = \{r_{t,i}\}$ and $(t^{(i)})^\bullet = \{r_{t,i+1}\}$;
  - ${}^\bullet t^{(k)} = \{r_{t,k}\}$ and $(t^{(k)})^\bullet = t^\bullet \cup \{\mathrm{tok}\}$.
  Thus $|T_k| = (k + 1)|T|$. (Notice that even if $S$ has self-loops $p \in {}^\bullet t \cap t^\bullet$, $S_k$ is self-loop-free because $k \ge 1$ separates $t^{(0)}$ and $t^{(k)}$.)
- **Initial marking:** $M_{0,k}(p) = M_0(p)$ for all $p \in P$, $M_{0,k}(\mathrm{tok}) = 1$, and $M_{0,k}(r_{t,i}) = 0$ for all $t \in T$, $1 \le i \le k$.

For any marking $M \in \mathbb{N}^P$, denote by $\iota(M) \in \mathbb{N}^{P_k}$ the *idle* marking agreeing with $M$ on $P$, having $\iota(M)(\mathrm{tok}) = 1$, and $0$ on all $r_{t,i}$. In particular, $M_{0,k} = \iota(M_0)$. For each $a \in T$, let $w_a := a^{(1)} a^{(2)} \cdots a^{(k)} \in T_k^*$ ($|w_a| = k$) and $\varphi(a) := a^{(0)} w_a \in T_k^*$.

#### Lemma 1 (Control-Token Invariant)
Define $I(M') := M'(\mathrm{tok}) + \sum_{t \in T} \sum_{i=1}^k M'(r_{t,i})$. For every marking $M'$ reachable from $M_{0,k}$ in $S_k$ (even without persistence restrictions), $I(M') = 1$.

*Proof.* Initially $I(M_{0,k}) = 1$. Every transition $t^{(j)} \in T_k$ removes exactly one token from $\{\mathrm{tok}\} \cup \{r_{t,i}\}$ and adds exactly one token to $\{\mathrm{tok}\} \cup \{r_{t,i}\}$. Induction on firing-sequence length gives $I(M') = 1$. $\square$

Hence every reachable marking $M'$ of $S_k$ is of exactly one of two types:
- **Type A (idle):** $M'(\mathrm{tok}) = 1$ and all $M'(r_{t,i}) = 0$, so $M' = \iota(M)$ for $M = M'|_P$.
- **Type B (in-flight):** $M'(\mathrm{tok}) = 0$, $M'(r_{a,j}) = 1$ for a unique pair $(a, j) \in T \times \{1, \dots, k\}$, and all other $r_{t,i}$ are $0$.

#### Lemma 2 (Deterministic Chains and Exact Step Equivalence)
1. **Type B:** At any Type B marking $M'$ with $M'(r_{a,j}) = 1$, the **unique** enabled transition in $T_k$ is $a^{(j)}$. Consequently, the step $M' a^{(j)}$ is vacuously $e/e$-persistent (hence $e/l$-$k$-persistent). Executing $a^{(j)}$ yields a marking with $r_{a,j+1} = 1$ (if $j < k$), or $\iota(M'|_P + a^\bullet)$ (if $j = k$).
2. **Type A:** At any Type A marking $\iota(M)$, the set of enabled transitions in $T_k$ is exactly $\{b^{(0)} \mid b \in T,\, Mb\}$. For any $a \in T$ with $Ma$, firing $a^{(0)}$ produces the Type B marking $M_1$ with $M_1|_P = M - {}^\bullet a$ and $M_1(r_{a,1}) = 1$. Then:
   - Every firing sequence $w \in T_k^*$ enabled at $M_1$ with $|w| \le k$ is a prefix of $w_a = a^{(1)} \cdots a^{(k)}$.
   - For every proper prefix $w$ of $w_a$ ($|w| < k$), the marking $M_1 w$ is Type B, so no $b^{(0)}$ is enabled at $M_1 w$.
   - For the full word $w = w_a$ ($|w_a| = k$), $M_1 w_a = \iota((M - {}^\bullet a) + a^\bullet) = \iota(Ma)$, at which $b^{(0)}$ is enabled iff $Mab$ in $S$.
   - Moreover, every step along $w_a$ is a Type B step (hence vacuously $e/e$-persistent and $e/l$-$k$-persistent).

Therefore, for every $M \in \mathbb{N}^P$ and $a \in T$ with $Ma$:
$$\text{the step } \iota(M)\, a^{(0)}\, M_1 \text{ is } e/l\text{-}k\text{-persistent in } S_k \iff \text{the step } M\, a\, Ma \text{ is } e/e\text{-persistent in } S.$$

*Proof.* Immediate from Lemma 1, Definition `d41`, and the characterization above. Note that for every $b \in T$ with $Mb$, $b^{(0)} \neq a^{(0)} \iff b \neq a$. In particular, any $w$ with $|w| \le k$ and $\iota(M) a^{(0)} w b^{(0)}$ must equal $w_a$ (since no $b^{(0)}$ is enabled at any Type B marking), which satisfies $M_1 w_a b^{(0)} \iff \iota(Ma) b^{(0)} \iff Mab$. (This also holds if $S$ has source transitions ${}^\bullet t = \emptyset$, sink transitions $t^\bullet = \emptyset$, self-loops, or $|T| \le 1$.) $\square$

#### Corollary (Exact Simulation Under All Three Readings)
Extending $\varphi$ to a monoid homomorphism $\varphi: T^* \to T_k^*$, for every $u \in T^*$ and $M \in \mathbb{N}^P$:
1. $M_0 u M$ is an $e/e$-persistent computation in $S$ if and only if $\iota(M_0) \varphi(u) \iota(M)$ is an $e/l$-$k$-persistent computation in $S_k$.
2. Every $e/l$-$k$-persistent computation of $S_k$ from $\iota(M_0)$ is a prefix of $\varphi(u)$ for a unique $e/e$-persistent computation $u$ of $S$ from $M_0$ (and any maximal/completed computation ending at a Type A marking equals $\varphi(u)$).
3. In particular, the mapping $\iota$ induces a bijection between the $e/e$-persistently reachable markings of $S$ and the Type A $e/l$-$k$-persistently reachable markings of $S_k$ (preserving target reachability, coverability on $P$, halting/infinite runs, and projected transition languages under $t^{(0)} \mapsto t$, $t^{(i)} \mapsto \varepsilon$ for $i \ge 1$).
4. **Robustness across definitions:** By Lemma 2, every witness $w_a$ consists solely of Type B ($e/e$-persistent) steps, and any continuation of length $\ge k$ after $a^{(0)}$ *must* begin with $w_a$. Thus (1)–(3) hold identically whether "$e/l$-$k$-persistent computation" means:
   - *(stepwise, `d41`)* every step satisfies `d41` in the underlying net $S_k$;
   - *(recursive)* the re-enabling witness $w$ in `d41` itself consists only of $e/l$-$k$-persistent steps; or
   - *(trace-wise)* along the executed computation $\sigma$ (ending at a Type A marking or infinite; a finite prefix stopping at a Type B marking mid-way through $a^{(0)} \cdots a^{(j)}$ with $j < k$ is excluded because the disabled transitions have not yet been re-enabled), every disabled enabled transition is actually re-enabled within at most $k$ subsequent steps of $\sigma$.

By `[BarMikOch]` (nonviolence nets with $e/e$-persistent firing are computationally equivalent to Turing machines — e.g., simulating inhibitor nets / Minsky machines), it follows that for every fixed $k \in \mathbb{N}$, p/t-nets with the $e/l$-$k$-persistent firing rule are computationally equivalent to Turing machines. $\square$

## Exact Verification

Run `.venv/bin/python -B -W error -u targets/barylska-1512.01952-elk-persistent-power/verify.py` (pure Python stdlib, zero floats; prints `ALL_CHECKS_PASSED`, exit code `0`). It exhaustively checks Lemmas 1–2 and the Corollary for $k \in \{0, 1, 2, 3, 4\}$ across corner-case nets (self-loops, source/sink transitions, $|T| = 0, 1$, paper examples `Fig_F`, `Fig_E`, `Fig2`) and $50$ random p/t-nets under all three definitions (stepwise, recursive, trace-wise), plus negative controls showing both that running $S$ directly under $e/l$-$1$ breaks $e/e$-equivalence and that omitting $\mathrm{tok}$ breaks the reduction.

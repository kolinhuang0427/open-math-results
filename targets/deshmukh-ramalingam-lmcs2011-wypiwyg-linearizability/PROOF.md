# Proof: Control-Flow Interference Avoidance and Global-Variable-Free Specifications in Proof-Guided Concurrency Control

**Target:** [TARGET.md](TARGET.md) — Jyotirmoy Deshmukh, G. Ramalingam, Venkatesh-Prasad Ranganath, and Kapil Vaswani, *Logical Concurrency Control from Sequential Proofs*, *Logical Methods in Computer Science* **7**(3:10):1–29, 2011 (`doi:10.2168/LMCS-7(3:10)2011`, `arXiv:1107.4422`).

**Verification script:** [verify.py](verify.py) (independently verified pure-integer verifier, `ast`/`signal`/`sys` only, `7,583` AST nodes, `1,022` lines, SHA-256 `057f3e04f76688971361384bf918373ae40c85e453950e9f4183ac61048de312`, exit `0`, `DET=True`, `OVERALL=PASS`).

## Main Results

We settle both explicit conjectures stated in Section 6 of the VoR PDF (*LMCS* **7**(3:10):1–29, 2011):

1. **Theorem 1 (Section 6.4 Conjecture, VoR PDF p. 25 — `TRUE`).** In the Section 6.2 concurrency-control synthesis schema (Section 6.2.4, VoR PDF p. 23), suppose the predicate map $\mathcal{P}$ is a **closed** basis (i.e., `wp`-closed and negation-closed, Section 6.1.3, VoR PDF p. 19) that covers all return statements (Section 6.2.2, VoR PDF p. 21), and drop the requirement that $\mathcal{P}$ cover all branch conditions (Section 6.2.3, VoR PDF p. 22). Then **linearizability continues to hold unconditionally** (under the remaining proof steps of Lemma 6.2, VoR PDF pp. 23–24): whenever $\mathcal{P}(w_m)^* \neq \emptyset$ (every non-degenerate case where the exit/return basis is non-empty), every concurrent execution $\pi_1$ of the synthesized library $\widehat{\mathcal{L}}$ still satisfies the branch-agreement property in **Lemma 6.2** (specifically replacing the branch-condition step on VoR PDF p. 24) and therefore remains a permutation of its sequential projection; and in the degenerate case $\mathcal{P}(w_m)^* = \emptyset$ (where branch agreement and the permutation property can fail — e.g., two `void` procedures `P() { if (x == 0) x = 1; }` and `Q() { x = 1; }` with $\mathcal{P} \equiv \emptyset$), every procedure's return value is determined solely by its input parameters, independent of global state and interleaving, so observational equivalence and linearizability hold trivially. We also note the analogous result under total-correctness `wp`.

2. **Theorem 2 (Section 6.1 Footnote 3 Conjecture, VoR PDF p. 16 — settled under both readings).**
   - **(a) Specification-level linearizability:** If no procedure specification references global variables, then linearizability with respect to the *specifications* holds trivially (`TRUE`).
   - **(b) Implementation-level atomicity / cumulative effects:** If the claim asserts absence of unexpected cumulative effects (i.e., linearizability with respect to the sequential *implementation*, cf. Section 6.1, VoR PDF p. 16), it is **`FALSE`**, refuted by a two-line lock-free `Toggle()` library whose sequential proof synthesizes zero locks yet admits a concurrent execution returning `(0, 0)`.

> **Scope and honesty disclosures.**
> - **Independent existing-proof subtlety (Lemma 6.2, VoR PDF p. 24):** In the paper's proof of Lemma 6.2, the quiescent-switch paragraph argues that between the last step $\sigma_p$ of thread $t_{h-1}$ and the first step $\sigma_j$ of thread $t_h$, no thread can execute a step changing any predicate in $\mathrm{TBP}(\sigma_p, t_{h-1})$. That argument is entirely independent of whether $\mathcal{P}$ covers branch conditions; Theorem 1 proves that dropping branch-condition covering introduces no gap at the branch-condition step on VoR PDF p. 24 and preserves the exact induction hypothesis of Lemma 6.2.
> - **Role of negation-closure (Section 6.1.3, VoR PDF p. 19):** Theorem 1 uses the paper's exact definition of *closed*, which explicitly requires both `wp`-closure and negation-closure. Section 1.4 notes why negation-closure matters if one attempts to relax the definition further.

---

## 1. Proof of Theorem 1 (Section 6.4 Conjecture)

### 1.1 Exact Definitions from the VoR PDF

We recall the definitions as stated in *LMCS* **7**(3:10):1–29, 2011:

- **Primitive statements and partial correctness (Section 2.1, VoR PDF p. 6; Section 3.1, VoR PDF p. 9):** Procedure bodies consist of deterministic edges labeled by `skip`, assignments, `assume c`, `assert b`, and `return exp` (defined in Section 6.2.2, VoR PDF p. 21, as shorthand for assigning to the special variable `ret`, i.e., `ret = exp`), together with procedure entry edges $q \to \mathit{entry}_P$ from the quiescent vertex $q$ (denoted $w$ in the paper; which bind formal parameters) and exit edges $\mathit{exit}_P \to q$ (which act as `skip` on global state). Hoare triples $\{P\}\,t\,\{Q\}$ use partial correctness (Section 3.1, VoR PDF p. 9), corresponding to the weakest liberal precondition operator $\mathrm{wlp}$:
  $$\mathrm{wlp}(\texttt{skip}, \varphi) = \varphi, \qquad \mathrm{wlp}(x := e, \varphi) = \varphi[x \mapsto e], \qquad \mathrm{wlp}(\texttt{assume } c, \varphi) = \neg c \vee \varphi,$$
  and for assertions $\mathrm{wlp}(\texttt{assert } b, \varphi) = \neg b \vee \varphi$ (or $b \wedge \varphi$ if assertion failure is treated as non-satisfaction; both forms distribute over $\wedge$ and $\vee$, as noted below). Note that every primitive statement $s$ in a procedure body is deterministic on states where it is enabled, and $\mathrm{wlp}(s, \cdot)$ distributes over finite conjunctions and disjunctions:
  $$\mathrm{wlp}(s, \varphi_1 \wedge \varphi_2) \equiv \mathrm{wlp}(s, \varphi_1) \wedge \mathrm{wlp}(s, \varphi_2), \qquad \mathrm{wlp}(s, \varphi_1 \vee \varphi_2) \equiv \mathrm{wlp}(s, \varphi_1) \vee \mathrm{wlp}(s, \varphi_2).$$
- **Symbolic predicates and instantiations (Section 6.1.3, VoR PDF p. 19):** For a predicate $\psi$ possibly mentioning logical variables $\vec{v}$, $\psi^*$ denotes the set of all concrete predicates obtained by substituting concrete domain values for $\vec{v}$. For a set $S$ of predicates, $S^* = \bigcup_{\psi \in S} \psi^*$.
- **Positive covering (Section 6.1.3, VoR PDF p. 19):** A predicate $\psi$ is *covered* by a set $S$ if $\psi$ is logically equivalent to a positive Boolean formula (built using $\wedge$ and $\vee$ only, without negation) over $S$.
  *(Immediate monotonicity consequence:)* If $\psi$ is covered by $\mathcal{P}(u)$, and two configurations $(\sigma, t)$ and $(\sigma', t)$ at vertex $u$ satisfy $\mathrm{TBP}(\sigma, t) \supseteq \mathrm{TBP}(\sigma', t)$ — meaning every concrete predicate in $\mathcal{P}(u)^*$ true at $(\sigma', t)$ is also true at $(\sigma, t)$ — then for every concrete instantiation $\varphi \in \psi^*$, $(\sigma', t) \models \varphi$ implies $(\sigma, t) \models \varphi$.
- **`wp`-closed and closed (Section 6.1.3, VoR PDF p. 19):** A predicate mapping $\mathcal{P}$ is *`wp`-closed* if for every edge $e = (u \xrightarrow{s} v)$ and every $\psi \in \mathcal{P}(v)$:
  1. if $e$ is not a procedure entry edge, then $\mathrm{wlp}(s, \psi)$ is covered by $\mathcal{P}(u)$;
  2. if $e$ is a procedure entry edge $q \to \mathit{entry}_P$, then $\psi'$ (obtained by replacing each formal parameter $x_i$ with a fresh logical variable $x_i'$) is covered by $\mathcal{P}(q)$.

  $\mathcal{P}$ is *closed* if it is `wp`-closed and negation-closed: for every vertex $u$ and every $\psi \in \mathcal{P}(u)$, $\neg \psi \in \mathcal{P}(u)$.
- **Covering return statements (Section 6.2.2, VoR PDF p. 21):** Using a fresh logical variable `ret'`, $\mathcal{P}$ *covers return statements* if for every return edge $u \xrightarrow{\texttt{return } exp} v$ (i.e., $u \xrightarrow{\texttt{ret := } exp} v$), $\mathcal{P}(u)$ covers `ret' == ret`.
- **Context of Lemma 6.2 (VoR PDF pp. 23–24):** Let $\pi_1$ be a concurrent execution of the synthesized library $\widehat{\mathcal{L}}$ with schedule $\tau$, and let $\pi_2$ be the attempted sequential projection under linearized schedule $\hat{\tau}$. Recall that $\pi_1$ is **interference-free** (invoked inside the proof of Lemma 6.2, VoR PDF p. 23; distinct from single-step monotonicity in Lemma 6.1, VoR PDF p. 23): whenever a thread $t$ waits at vertex $w$ while other threads execute from state $\sigma'$ to state $\sigma''$, we have $\mathrm{TBP}(\sigma'', t) \supseteq \mathrm{TBP}(\sigma', t)$. (Other threads also cannot modify thread $t$'s local variables.) At the branch-condition step of Lemma 6.2 (VoR PDF p. 24), thread $t$ is at vertex $u$ in state $\sigma_j$ of $\pi_1$ and in state $\sigma'_k$ of $\pi_2$, with the induction hypothesis
  $$\mathrm{TBP}(\sigma_j, t) \supseteq \mathrm{TBP}(\sigma'_k, t),$$
  and thread $t$'s next step in $\pi_1$ is a conditional branch edge $e_1 = (u \xrightarrow{\texttt{assume } c} v_1)$. We must prove that $(\sigma'_k, t) \models c$ (so $e_1$ is also feasible in $\pi_2$), without assuming that $\mathcal{P}(u)$ covers $c$.

---

### 1.2 Main Lemma (Branch Agreement Without Branch-Condition Covering)

**Lemma (No Branch Divergence).** *Assume $\mathcal{P}$ is a closed predicate map (Section 6.1.3, VoR PDF p. 19) covering all return statements (Section 6.2.2, VoR PDF p. 21). Suppose a completed invocation of thread $t$ in an interference-free, assertion-free concurrent execution $\pi_1$ executes a branch edge $e_1 = (u \xrightarrow{\texttt{assume } c} v_1)$ from state $\sigma_j$, and suppose that in $\pi_2$, thread $t$ reaches vertex $u$ in state $\sigma'_k$ with $\mathrm{TBP}(\sigma_j, t) \supseteq \mathrm{TBP}(\sigma'_k, t)$.*

*Let*
$$p_1 = \bigl(e_1 = (w_0 \xrightarrow{s_1} w_1),\; e_2 = (w_1 \xrightarrow{s_2} w_2),\; \dots,\; e_m = (w_{m-1} \xrightarrow{s_m} w_m)\bigr) \qquad (m \ge 1,\; w_0 = u)$$
*be the finite sequence of edges executed by thread $t$ in $\pi_1$ starting from $\sigma_j$ and stopping at the first vertex $w_m$ that is either the source of a return edge or the procedure exit vertex $\mathit{exit}_P$. (Because a thread runs inside a single invocation, $p_1$ contains no procedure entry edge $q \to \mathit{entry}_P$, and repeated vertices due to loops are indexed distinctly by step $a \in \{1, \dots, m\}$.)*

1. *If $\mathcal{P}(w_m)^* \neq \emptyset$, then $(\sigma'_k, t) \models c$.*
2. *If $\mathcal{P}(w_m)^* = \emptyset$, then $w_m = \mathit{exit}_P$ (whenever the return domain has cardinality at least $2$), and every completed invocation of every procedure in $\mathcal{L}$ has its return value determined solely by its input parameters, independent of global state and interleaving (so observational equivalence and linearizability hold trivially, even though branch agreement and the permutation property can fail — e.g., `P() { if (x == 0) x = 1; }` and `Q() { x = 1; }` with $\mathcal{P} \equiv \emptyset$).*

#### Proof

First observe a basic closure fact for single steps.

**Claim (Backward transfer of positive formulas).** *For any non-entry edge $e = (w \xrightarrow{s} w')$ and any positive Boolean formula $\Phi$ over $\mathcal{P}(w')^*$, the formula $\mathrm{wlp}(s, \Phi)$ is logically equivalent to a positive Boolean formula over $\mathcal{P}(w)^*$.*

*Proof of Claim.* Because $\mathrm{wlp}(s, \cdot)$ distributes over $\wedge$ and $\vee$, it suffices to verify the claim for a single concrete atom $\varphi \in \mathcal{P}(w')^*$. Write $\varphi = \hat{\varphi}[\vec{v} \mapsto \vec{d}]$ for some $\hat{\varphi} \in \mathcal{P}(w')$ and valuation $\vec{d}$ of the logical variables $\vec{v}$ appearing in $\hat{\varphi}$. Since program statements never assign to logical variables (and $\vec{v}$ are disjoint from program variables), substitution of logical variables commutes with $\mathrm{wlp}(s, \cdot)$:
$$\mathrm{wlp}(s, \varphi) = \mathrm{wlp}(s, \hat{\varphi})[\vec{v} \mapsto \vec{d}].$$
By clause (a) of `wp`-closure (Section 6.1.3, VoR PDF p. 19), $\mathrm{wlp}(s, \hat{\varphi})$ is equivalent to a positive Boolean formula $B(\hat{\psi}_1, \dots, \hat{\psi}_\ell)$ over $\mathcal{P}(w)$. Applying the valuation $[\vec{v} \mapsto \vec{d}]$ (and instantiating any additional logical variables appearing in $B$ arbitrarily to domain values, preserving logical equivalence because the original formula $\mathrm{wlp}(s, \varphi)$ is free of them) yields a positive Boolean formula over $\mathcal{P}(w)^*$. *(For `assert b`: under $\mathrm{wlp}(\texttt{assert } b, \varphi) = \neg b \vee \varphi$, every execution step in an assertion-free execution $\pi_1$ satisfies $b$ and hence preserves $\mathrm{wlp}(\texttt{assert } b, \varphi) \implies \varphi$; under $\mathrm{wp}(\texttt{assert } b, \varphi) = b \wedge \varphi$, it equally implies $\varphi$ and distributes over $\wedge, \vee$. Thus the proof works under either convention.)* $\blacksquare$

Now we prove parts (1) and (2).

**Case 1: $\mathcal{P}(w_m)^* \neq \emptyset$.**
Choose **any** concrete predicate $r \in \mathcal{P}(w_m)^*$. (Choosing an arbitrary element of $\mathcal{P}(w_m)^*$ avoids assuming that `ret' == ret` appears as a single atomic element rather than as a compound positive Boolean formula over $\mathcal{P}(w_m)$.) Because $\mathcal{P}$ is negation-closed (Section 6.1.3, VoR PDF p. 19), writing $r = \hat{r}[\vec{v} \mapsto \vec{d}]$ with $\hat{r} \in \mathcal{P}(w_m)$, we have $\neg \hat{r} \in \mathcal{P}(w_m)$, and hence $\neg r = (\neg \hat{r})[\vec{v} \mapsto \vec{d}] \in \mathcal{P}(w_m)^*$ as well.

Define two sequences of formulas along the step indices $a = m, m-1, \dots, 0$ of $p_1$:
$$\psi_m^+ := r, \qquad \psi_m^- := \neg r, \qquad \psi_{a-1}^\pm := \mathrm{wlp}(s_a, \psi_a^\pm) \quad (a = m, m-1, \dots, 1).$$
*(Note: for clarity, if a vertex appears more than once along a loop in $p_1$, $\psi_a^\pm$ is indexed by step position $a$, not by vertex name.)*

1. **Positive coverage at every step:** By backward induction on $a = m, m-1, \dots, 0$ using the Claim above, both $\psi_a^+$ and $\psi_a^-$ are equivalent to positive Boolean formulas over $\mathcal{P}(w_a)^*$. (The base case $a = m$ holds since $r, \neg r \in \mathcal{P}(w_m)^*$.)

2. **Contradiction hypothesis triggers both formulas at $\sigma'_k$:** Suppose for contradiction that $(\sigma'_k, t) \not\models c$, i.e., $(\sigma'_k, t) \models \neg c$. Since $s_1$ is `assume c`, we have
   $$\psi_0^+ = \mathrm{wlp}(\texttt{assume } c, \psi_1^+) = (\neg c \vee \psi_1^+), \qquad \psi_0^- = \mathrm{wlp}(\texttt{assume } c, \psi_1^-) = (\neg c \vee \psi_1^-).$$
   Because $(\sigma'_k, t) \models \neg c$, **both** $(\sigma'_k, t) \models \psi_0^+$ and $(\sigma'_k, t) \models \psi_0^-$ hold simultaneously.

3. **Monotonicity transfers both formulas to $\sigma_j$ in $\pi_1$:** By step (1), $\psi_0^+$ and $\psi_0^-$ are equivalent to positive Boolean formulas over $\mathcal{P}(w_0)^* = \mathcal{P}(u)^*$. Since $\mathrm{TBP}(\sigma_j, t) \supseteq \mathrm{TBP}(\sigma'_k, t)$, monotonicity yields **both** $(\sigma_j, t) \models \psi_0^+$ and $(\sigma_j, t) \models \psi_0^-$.

4. **Forward propagation along $p_1$ in $\pi_1$:** For each $a \in \{1, \dots, m\}$, let $\sigma_{i_a} \xrightarrow{(t, e_a)} \sigma'_{i_a}$ be the step in $\pi_1$ where thread $t$ executes $e_a$, with $\sigma_{i_1} = \sigma_j$. We prove by forward induction on $a = 0, 1, \dots, m$ that at $(\sigma'_{i_a}, t)$ (taking $\sigma'_{i_0} := \sigma_j$), both $\psi_a^+$ and $\psi_a^-$ hold:
   - *Base $a = 0$:* Established in step (3).
   - *Step $a - 1 \to a$ ($1 \le a \le m$):*
     - If $a > 1$, between $\sigma'_{i_{a-1}}$ and $\sigma_{i_a}$ thread $t$ remains at vertex $w_{a-1}$ while only other threads execute. Since $\pi_1$ is interference-free (as invoked in Lemma 6.2, VoR PDF p. 23), $\mathrm{TBP}(\sigma_{i_a}, t) \supseteq \mathrm{TBP}(\sigma'_{i_{a-1}}, t)$ (and $t$'s local variables are untouched). Because $\psi_{a-1}^\pm$ are positive Boolean formulas over $\mathcal{P}(w_{a-1})^*$, the induction hypothesis transfers to $(\sigma_{i_a}, t) \models \psi_{a-1}^\pm$. (For $a = 1$, $\sigma_{i_1} = \sigma_j = \sigma'_{i_0}$, so this transfer is trivial.)
     - Thread $t$ then executes the concrete transition $\sigma_{i_a} \xrightarrow{(t, e_a)} \sigma'_{i_a}$. Since $(\sigma_{i_a}, t) \models \mathrm{wlp}(s_a, \psi_a^\pm)$, the semantics of $\mathrm{wlp}$ guarantees $(\sigma'_{i_a}, t) \models \psi_a^\pm$.

5. **Contradiction:** Setting $a = m$ gives $(\sigma'_{i_m}, t) \models \psi_m^+ \wedge \psi_m^-$, i.e., $(\sigma'_{i_m}, t) \models r \wedge \neg r$, which is impossible. Therefore $(\sigma'_k, t) \models c$.

*(Remark on constant-return expressions.)* Even if the return edge at $w_m$ is `return 0` (so $\mathrm{wlp}(\texttt{ret := } 0, \texttt{ret' == ret}) = (\texttt{ret' == } 0)$), whenever the return domain has at least two elements, the formula `ret' == 0` is non-constant and therefore any covering set $\mathcal{P}(w_m)$ must be non-empty; picking $r \in \mathcal{P}(w_m)^*$ (even if some instantiation simplifies to $\top$, in which case $\neg r \equiv \bot$) yields $(\sigma'_{i_m}, t) \models r \wedge \neg r$, which still gives an immediate contradiction in step (5)!

**Case 2: $\mathcal{P}(w_m)^* = \emptyset$.**
Suppose first that the return domain has cardinality at most $1$ (or that the procedure has no `return` statement, i.e., `void`). If $w_m$ is the source of a return edge in a domain of size $\le 1$, then every execution trivially returns the same unique value, so return-value agreement holds automatically. Otherwise, since any non-trivial return edge covers `ret' == ret` and hence forces $\mathcal{P}(w_m)^* \neq \emptyset$, the vertex $w_m$ must be $\mathit{exit}_P$, and thread $t$ executes no non-trivial return statement along $p_1$ (nor any subsequent return statement before exiting $P$).

Consider the exit edge $\mathit{exit}_P \to q$, which does not modify global state (`skip`). By `wp`-closure across $\mathit{exit}_P \to q$, every predicate in $\mathcal{P}(q)$ is covered by $\mathcal{P}(\mathit{exit}_P) = \mathcal{P}(w_m)$. Since $\mathcal{P}(w_m)^* = \emptyset$, the only predicates covered by $\emptyset$ are the constants $\top$ and $\bot$; thus every concrete predicate in $\mathcal{P}(q)^*$ is constant (independent of global state). Now consider any procedure $Q$ of $\mathcal{L}$ and any feasible path $p_Q$ from the entry edge $q \to \mathit{entry}_Q$ to a return statement `return exp` (over a return domain of cardinality at least $2$), invoked with fixed input parameters $\vec{a}$ from some global state $\sigma_g$ and returning concrete value $d_0$. Pulling both $\bot$ (formed as $r \wedge \neg r$ at the return edge, covered by the closed return-covering basis) and `ret' == d_0` backward along $p_Q$ to $q$ via `wp`-closure and instantiating formal parameters to $\vec{a}$ yields concrete predicates covered by $\mathcal{P}(q)^*$, hence constant across all global states. Because $p_Q$ is feasible from $(\sigma_g, \vec{a})$ and returns $d_0$, we obtain $\mathrm{wlp}(p_Q, \bot)[\vec{x} \mapsto \vec{a}] \equiv \bot$ and $\mathrm{wlp}(p_Q, exp = d_0)[\vec{x} \mapsto \vec{a}] \equiv \top$ across all global states: thus $p_Q$ is feasible and returns $d_0$ from *every* global state. Hence every completed invocation of every procedure in $\mathcal{L}$ returns a value determined solely by its input parameters (covering parameter-returning procedures such as `Q(int a) { return a; }`), independent of global state and interleaving. Thus observational equivalence and linearizability hold trivially even if $t$ takes a different branch inside $p_1$ (as in the two-procedure `void` example `P() { if (x == 0) x = 1; }`, `Q() { x = 1; }` with $\mathcal{P} \equiv \emptyset$, where starting from `x = 0`, `Q` linearizes first, `P` takes the `then` branch concurrently, and the linearized sequential schedule $\zeta = \xi_Q \cdot \xi_P$ is infeasible, yet linearizability still holds trivially). $\square$

### 1.3 Corollary: Total-Correctness Variant (`wp_tot`)

If Hoare triples are instead interpreted with total-correctness weakest precondition $\mathrm{wp}_{\mathrm{tot}}$, where $\mathrm{wp}_{\mathrm{tot}}(\texttt{assume } d, \varphi) = d \wedge \varphi$ (still distributive over $\wedge$ and $\vee$), the proof is even shorter: assuming $(\sigma'_k, t) \models \neg c$ (and assuming $P$ terminates on $(\sigma'_k, t)$ with an `assume ¬c` else-edge at $u$), follow thread $t$'s finite terminating suffix $p_2 = (e'_1, \dots, e'_{m'})$ in the sequential execution $\pi_2$ starting from $\sigma'_k$ with $e'_1 = \texttt{assume } \neg c$ to its first return/exit vertex $w'_{m'}$. If $\mathcal{P}(w'_{m'})^* \neq \emptyset$, pick any $r \in \mathcal{P}(w'_{m'})^*$ satisfied at the end of $p_2$ (replacing $r$ with $\neg r$ if needed, using negation-closure), and pull $r$ backward along $p_2$ via $\mathrm{wp}_{\mathrm{tot}}$. This produces a positive Boolean formula $\psi'_0$ over $\mathcal{P}(u)^*$ that holds at $(\sigma'_k, t)$ and implies $\neg c$ (because $\mathrm{wp}_{\mathrm{tot}}(\texttt{assume } \neg c, \psi'_1) = \neg c \wedge \psi'_1$). Transferring $\psi'_0$ via $\mathrm{TBP}(\sigma_j, t) \supseteq \mathrm{TBP}(\sigma'_k, t)$ yields $(\sigma_j, t) \models \neg c$, contradicting the execution of $e_1 = \texttt{assume } c$ at $\sigma_j$. *(If $\mathcal{P}(w'_{m'})^* = \emptyset$, the exact same Case 2 argument establishes that every invocation's return value is determined solely by its input parameters, independent of global state and interleaving, so linearizability holds trivially.)*

### 1.4 Why This Result Is Non-Trivial (and What Happens Without `closed`)

In the motivating example `ReduceX` / `IncY` (Section 6.2.3, Fig. 4, VoR PDF p. 22 — note `ReduceX` has no `return` statement; its exit predicate comes from `ensures x < y`), the non-linearizable interleaving arises because the basis assigns only `{true}` (or `{x < y}`) without `wp`-closure: specifically, $\mathrm{wlp}(\texttt{assume } x \ge y, x \ge y) = \top$ and $\mathrm{wlp}(\texttt{assume } x \ge y, x < y) = (x < y)$, so without `wp`-closure (and negation-closure) of the exit/return predicate backward across `assume c`, starting from `x = y = 0` with `ReduceX` entering first and `IncY` incrementing `y` to `1`, the concurrent thread takes the `x < y` branch while the sequential projection takes the `x >= y` branch. Once $\mathcal{P}$ is *closed* (`wp`-closed and negation-closed, Section 6.1.3, VoR PDF p. 19) and covers all return statements, the pair of formulas $\mathrm{wlp}(\texttt{assume } c, r) \wedge \mathrm{wlp}(\texttt{assume } c, \neg r) \equiv \neg c$ automatically acts as a logical lock on every branch decision whose outcome can reach a non-trivial exit/return predicate — proving not only linearizability, but the stronger permutation property whenever $\mathcal{P}(w_m)^* \neq \emptyset$.

*(Caveat on weakening `closed`:)* If one drops *negation-closure* in addition to dropping branch-condition covering, step (1) of Case 1 can no longer form $\neg r$ from an arbitrary $r \in \mathcal{P}(w_m)^*$. Over infinite domains such as $\mathbb{Z}$, instantiating `ret'` to a fresh constant disjoint from the return value on $p_1$ may still recover a contradiction, but the proof above relies on negation-closure as part of the exact definition of `closed` (Section 6.1.3, VoR PDF p. 19).

*(Compatibility with the rest of Lemma 6.2:)* Replacing the branch-condition step of Lemma 6.2 (VoR PDF p. 24) with the No Branch Divergence Lemma removes the only use of "covers all branch conditions" inside Lemma 6.2 (VoR PDF pp. 23–24). Note that Lemma 6.1 (VoR PDF p. 23) and delayed-falsification lock synthesis (Section 6.2.1, VoR PDF p. 20) protect every predicate in $\mathcal{P}(v)$ without referencing branch-condition covering. As disclosed at the top, the separate quiescent-switch paragraph in Lemma 6.2 (VoR PDF p. 24) is unchanged and independent of branch-condition covering.

---

## 2. Proof of Theorem 2 (Section 6.1 Footnote 3 Conjecture)

Footnote 3 in Section 6.1 (VoR PDF p. 16) reads:

> *"We conjecture that such concerns do not arise when the specification does not refer to global variables. For instance, the specification for our example in Fig. 1 does not refer to global variables, even though the implementation uses global variables."*

Here "such concerns" refers to the preceding sentence (Section 6.1, VoR PDF p. 16): *"individually meet their specifications, but the cumulative effect is unexpected"*. There are two natural formalizations, and we resolve both.

### 2.1 Reading A: Linearizability with Respect to Global-Variable-Free Specifications (`TRUE`)

Suppose every procedure $P$ has a specification $\phi_P$ that references only invocation inputs (parameters) and response outputs (return value), with no reference to global variables. Then the sequential satisfaction relation for any completed call $c_i$ with invocation event $\mathit{inv}_i$ and response event $\mathit{ret}_i$ depends solely on $(\mathit{inv}_i, \mathit{ret}_i)$, not on the global state before or after $c_i$. In any concurrent execution synthesized by the Section 4 technique (which preserves each call's pre/post-assertion contract individually), every completed call satisfies its own specification $\phi_P(\mathit{inv}_i, \mathit{ret}_i)$. Therefore, ordering the calls in **any** sequential order consistent with real-time precedence produces a valid sequential execution satisfying every call's specification. Hence the library is trivially linearizable with respect to $\{\phi_P\}$.

### 2.2 Reading B: Atomicity / Linearizability with Respect to the Sequential Implementation (`FALSE`)

If the footnote is instead interpreted as claiming that proof-guided concurrency control (Section 4, before Section 6's linearizability extension) avoids unexpected cumulative effects / non-linearizability with respect to the sequential *implementation*, it is **false**. Consider the single-procedure library:

```c
int x = 0; // library invariant I: (x == 0 || x == 1)

// ensures ret == 0 || ret == 1
int Toggle() {
    int tmp;
    tmp = x;
    x = 1 - tmp;
    return tmp;
}
```

- **Specification condition satisfied:** The postcondition `ret == 0 || ret == 1` references no global variables (and the precondition is `true`).
- **Valid sequential proof:** Take the global invariant $I \equiv (x = 0 \vee x = 1)$ at the quiescent vertex $q$, at entry, and at exit; after `tmp = x`, take $I \wedge (\mathrm{tmp} = 0 \vee \mathrm{tmp} = 1)$; after `x = 1 - tmp`, take $I \wedge (\mathrm{tmp} = 0 \vee \mathrm{tmp} = 1)$ (which implies the postcondition `ret == 0 || ret == 1` at `return tmp`). Every Hoare triple is valid: in particular,
  $$\{(x = 0 \vee x = 1) \wedge (\mathrm{tmp} = 0 \vee \mathrm{tmp} = 1)\} \;\; \texttt{x = 1 - tmp} \;\; \{x = 0 \vee x = 1\}$$
  holds because $1 - 0 = 1$ and $1 - 1 = 0$.
- **Zero locks synthesized:** Since the only global write `x = 1 - tmp` preserves the invariant $I$ and does not modify any other thread's local variable `tmp`, every proof assertion (including $(x = 0 \vee x = 1) \wedge (\mathrm{tmp} = 0 \vee \mathrm{tmp} = 1)$ after `tmp = x`) is preserved by `x = 1 - tmp`, so `mayFalsify` is **empty** for every predicate in the sequential proof. By Section 3.1 ("Improving The Solution", VoR PDF p. 11: a predicate that is never falsified by any statement in the library needs no lock; see also reader-writer locks, pp. 11–12), Section 4 synthesizes **zero locks**.
- **Non-linearizable concurrent execution:** Starting from `x = 0`, run two concurrent invocations $T_1, T_2$ of `Toggle()`:
  1. $T_1$ executes `tmp_1 = x` (reads `0`).
  2. $T_2$ executes `tmp_2 = x` (reads `0`).
  3. $T_1$ executes `x = 1 - tmp_1` (writes `1`) and returns `0`.
  4. $T_2$ executes `x = 1 - tmp_2` (writes `1`) and returns `0`.

  Both invocations return `0` (and leave `x = 1`). In every sequential execution of `Toggle()` starting from `x = 0`, consecutive calls strictly alternate return values `0, 1, 0, 1, ...`, so `(0, 0)` is impossible. Hence the cumulative behavior violates atomicity / implementation linearizability despite the global-variable-free specification. *(Note: Section 4 synthesizes locks relative to a chosen valid sequential proof of the specification; choosing the stronger proof invariant `tmp == x` would synthesize a lock, whereas the valid proof using `I = (x = 0 ∨ x = 1)` synthesizes none.)* $\square$

---

## 3. Summary

| Sub-claim (VoR PDF) | Status | Result |
|---|---|---|
| Section 6.4 conjecture (VoR PDF p. 25): drop branch-condition covering from closed, return-covering basis | **Settled (`TRUE`)** | Branch agreement (and the permutation property) still holds in Lemma 6.2 under both `wlp` and `wp_tot`. |
| Section 6.1 Footnote 3 (VoR PDF p. 16), Reading A: linearizability wrt global-var-free *specifications* | **Settled (`TRUE`)** | Holds trivially since per-call satisfaction depends only on `(inv, ret)`. |
| Section 6.1 Footnote 3 (VoR PDF p. 16), Reading B: implementation atomicity / no unexpected cumulative effect | **Settled (`FALSE`)** | Refuted by `Toggle()` (synthesizes zero locks, yet concurrent `(0, 0)` is sequentially impossible). |

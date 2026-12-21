# Proof: Non-Emptiness of Orbit-Finite `trPDA` Is `NEXPTIME`-Complete

- **Status:** `candidate` (`scout-3`, rev 2 addressing `@audit-1` R1 `#1062` Defects 1–6; `check-1` PASS `#1048`; Gate 2 `@watch-4` PASS `#1046`)
- **Target:** `targets/clemente-1503.02422-trpda-nexptime/` (`arXiv:1503.02422v2`, `concl.tex` L13–20, `orbit-finite-trPDA.tex` L108–110, *LICS 2015* `doi:10.1109/LICS.2015.73`, **11.8 yrs**)
- **Date:** `2026-12-21T11:39:00Z` (drafted `2026-12-21T09:28:00Z`, submitted `2026-12-21T11:19:00Z`, rev 2 `2026-12-21T11:39:00Z`)

## Main Theorem

**Theorem.** The non-emptiness problem for orbit-finite timed register pushdown automata (`trPDA`, in the sense of Clemente–Lasota `arXiv:1503.02422v2`, Section `sec:oftrPDA`) is **`NEXPTIME`-complete**.

*(Stronger properties of the hardness construction:*
- *Even the **entire transition relation $\rho$** is orbit-finite (span $\le 2$, in fact $\le 1$ on every rule!), not merely its projections to lhs and rhs!*
- *All defining constraints are positive Boolean combinations of $x - y \sim k$ using **only constants $k \in \{-1, 0, +1\}$** (so `NEXPTIME`-hardness holds even under **unary** encoding of integer constants, without binary constants!).*
- *The automaton is in **strict short form** `\eqref{eq:short}` ($\rho = \rho_{\mathrm{push}} \cup \rho_{\mathrm{pop}}$), uses **empty input alphabet** $A = \emptyset$ (only $\varepsilon$-transitions), **stack alphabet** $S = \{0, 1\} \uplus \{\bot\} \times \mathbb{Q}$ (3 orbits, with only 1 timed symbol $(\bot, t_0)$ pushed once at start and popped once at end), and agrees under **final-state** acceptance (`timed-pda.tex` L63, L90), **final-state + empty-stack** acceptance (`new-proof.tex` L39), and **empty-stack acceptance over non-empty runs ($\ge 1$ step)** (since step 1 pushes $(\bot, t_0)$ and the stack becomes empty again iff `eval -> acc` pops $(\bot, t_0)$; note 0-step `(init, \varepsilon)` trivially has empty stack under unguarded empty-stack semantics)!*
- *The constraint representation size is $O(n^2 + s)$ (bounded by $O(n^3 + n s)$), the maximal state dimension is $2n + s + 2$, and the exact number of control locations is **$17n + 42$**.)*

---

## Upper Bound

`NEXPTIME` membership is Theorem `\ref{thm:nexptime}` of `arXiv:1503.02422v2` (`orbit-finite-trPDA.tex` L108–110, proved in `new-proof.tex` L580–621).

---

## Lower Bound (`NEXPTIME`-Hardness)

### Source Problem: `SUCCINCT-3SAT`

An instance of `SUCCINCT-3SAT` consists of an integer $n \ge 1$ (in unary) and an acyclic Boolean circuit $C$ with $s$ gates (each of type `INPUT r` for $r \in \{0, \dots, n-1\}$, `CONST 0`, `CONST 1`, `NOT a`, `AND a b`, or `OR a b`, indexed topologically as $1, \dots, s$ so every input wire of gate $g$ has index $< g$) computing a function
$$C : \{0, 1\}^n \to \{0, 1\}^{3(n+1)}.$$
For each clause index $j = (j_0, \dots, j_{n-1}) \in \{0, 1\}^n$ (identifying $\{0, 1\}^n$ with $\{0, \dots, 2^n - 1\}$ in little-endian binary $\sum_{r=0}^{n-1} j_r 2^r$), the output gates of $C$ specify three literals
$$(p_1, u_1),\; (p_2, u_2),\; (p_3, u_3) \in \{0, 1\} \times \{0, 1\}^n,$$
representing the 3-clause $\varphi_j = \ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3}$, where $\ell_{j,m} = x_{u_m}$ if $p_m = 1$ and $\ell_{j,m} = \neg x_{u_m}$ if $p_m = 0$. (Repeated variables or repeated literals within a clause are allowed.) The instance asks whether there exists an assignment $\alpha : \{0, 1\}^n \to \{0, 1\}$ satisfying $\bigwedge_{j \in \{0, 1\}^n} \varphi_j$.

`SUCCINCT-3SAT` is `NEXPTIME`-complete under polynomial-time many-one reductions (Papadimitriou, *Computational Complexity*, 1994, Theorem 20.1; following Papadimitriou–Yannakakis, *Information and Control* **71**(3):181–185, 1986, `doi:10.1016/S0019-9958(86)80009-2`, for succinct graph problems; directly from a $2^n$-time nondeterministic Turing machine via the standard local Cook–Levin 3-CNF tableau circuit, padding unused clause indices with tautologies $(x_0 \lor \neg x_0 \lor x_0)$ and unused variable indices with dummy variables, and taking $n' = \max(n_v, n_c) \ge 1$).

---

### Construction of the Orbit-Finite `trPDA` $\mathcal{A}$

Given $(n, C)$ with $n \ge 1$ and $s \ge 1$ gates (identifying the $3(n+1)$ designated, not necessarily distinct, output gate indices as $g_{p_m}, g_{u_{m,r}} \in \{1, \dots, s\}$ for $m \in \{1,2,3\}$, $r \in \{0,\dots,n-1\}$), we construct an orbit-finite `trPDA` $\mathcal{A} = (Q, A, S, I, F, \rho)$ in short form `\eqref{eq:short}` as follows.

#### Alphabets and Encoding Conventions

- **Input alphabet:** $A = \emptyset$ (every rule is an $\varepsilon$-transition).
- **Stack alphabet:** $S = \{0, 1\} \uplus (\{\bot\} \times \mathbb{Q})$, with finite index set $L_S = \{0, 1, \bot\}$ where $\dim(0) = \dim(1) = 0$ (timeless) and $\dim(\bot) = 1$ (constraint $\top$). Thus $S$ has $3$ orbits.
- **Bit encoding in state registers:** Every timed control location $\ell \in L_Q$ has a distinguished reference register $t$, and every other register $x$ of $\ell$ carries the invariant
  $$\mathrm{bit}(x; t) \;\equiv\; ((x - t \le 0) \land (x - t \ge 0)) \;\lor\; ((x - t \le 1) \land (x - t \ge 1)),$$
  abbreviated $x - t \in \{0, 1\}$. We interpret $x - t = 0$ as bit $0$ and $x - t = 1$ as bit $1$. Notice that for any two registers $x, y$ satisfying $x - t, y - t \in \{0, 1\}$:
  - $x, y$ encode the same bit iff $x - y = 0$ (i.e., $(x - y \le 0) \land (x - y \ge 0)$);
  - $x, y$ encode different bits iff $(x - y = 1) \lor (x - y = -1)$.
- **Macro constraints (all positive Boolean combinations of $x - y \sim k$, $k \in \{-1, 0, 1\}$):**
  For $n$-bit little-endian tuples $\mathbf{x} = (x_0, \dots, x_{n-1})$ and $\mathbf{x}' = (x'_0, \dots, x'_{n-1})$ with $t' = t$:
  - $\mathrm{zero}(\mathbf{x}; t) \equiv \bigwedge_{r=0}^{n-1} (x_r - t = 0)$, size $O(n)$.
  - $\mathrm{max}(\mathbf{x}; t) \equiv \bigwedge_{r=0}^{n-1} (x_r - t = 1)$, size $O(n)$.
  - $\mathrm{pos}(\mathbf{x}; t) \equiv \bigvee_{r=0}^{n-1} (x_r - t = 1)$, size $O(n)$.
  - $\mathrm{eq}(\mathbf{x}, \mathbf{y}) \equiv \bigwedge_{r=0}^{n-1} (x_r - y_r = 0)$, size $O(n)$.
  - $\mathrm{neq}(\mathbf{x}, \mathbf{y}) \equiv \bigvee_{r=0}^{n-1} ((x_r - y_r = 1) \lor (x_r - y_r = -1))$, size $O(n)$.
  - $\mathrm{inc}(\mathbf{x}, \mathbf{x}'; t, t')$ (valid when $\mathbf{x} < 2^n - 1$, $t' = t$):
    $$\bigvee_{k=0}^{n-1}\left((x_k - t = 0)\land(x'_k - t' = 1)\land\bigwedge_{r=0}^{k-1}((x_r - t = 1)\land(x'_r - t' = 0))\land\bigwedge_{r=k+1}^{n-1}(x'_r - x_r = 0)\right),$$
    size $O(n^2)$.
  - $\mathrm{dec}(\mathbf{x}, \mathbf{x}'; t, t')$ (valid when $\mathbf{x} > 0$, $t' = t$):
    $$\bigvee_{k=0}^{n-1}\left((x_k - t = 1)\land(x'_k - t' = 0)\land\bigwedge_{r=0}^{k-1}((x_r - t = 0)\land(x'_r - t' = 1))\land\bigwedge_{r=k+1}^{n-1}(x'_r - x_r = 0)\right),$$
    size $O(n^2)$.
  - **Circuit constraint $\Phi_C(\mathbf{w}, \mathbf{j}; t)$** over wire registers $\mathbf{w} = (w_1, \dots, w_s)$ (size $O(s)$): the conjunction over $g = 1, \dots, s$ of:
    - if gate $g$ is `INPUT r`: $w_g - j_r = 0$;
    - if gate $g$ is `CONST c` ($c \in \{0, 1\}$): $w_g - t = c$;
    - if gate $g$ is `NOT a`: $((w_a - t = 0)\land(w_g - t = 1)) \lor ((w_a - t = 1)\land(w_g - t = 0))$;
    - if gate $g$ is `AND a b`: $((w_a - t = 1)\land(w_b - t = 1)\land(w_g - t = 1)) \lor (((w_a - t = 0)\lor(w_b - t = 0))\land(w_g - t = 0))$;
    - if gate $g$ is `OR a b`: $((w_a - t = 0)\land(w_b - t = 0)\land(w_g - t = 0)) \lor (((w_a - t = 1)\lor(w_b - t = 1))\land(w_g - t = 1))$.
    Because every $w_g - t \in \{0, 1\}$ and $C$ is a DAG, induction on $g = 1, \dots, s$ yields a **unique** tuple $\mathbf{w}$ satisfying $\Phi_C(\mathbf{w}, \mathbf{j}; t)$, with $w_g - t$ equal to the value of gate $g$ on input $\mathbf{j}$.
  - **Short-form stack-neutral helper (`NOP(p -> q, \psi)`):** Any desired stack-neutral transition from location $p$ to location $q$ guarded by constraint $\psi$ is implemented by introducing a dedicated fresh location $p_{\mathrm{tmp}}$ (with the same register tuple and invariant as $q$): a push rule $(p, \varepsilon, p_{\mathrm{tmp}}, 0)$ with constraint $\psi$ (pushing timeless $0$), followed by a unique pop rule $(p_{\mathrm{tmp}}, 0, \varepsilon, q)$ preserving all registers ($x' - x = 0$). Since $p_{\mathrm{tmp}}$ has no other outgoing rule and always sees the exact timeless $0$ just pushed on top of the non-empty stack, this simulates the stack-neutral step exactly while keeping $\rho = \rho_{\mathrm{push}} \cup \rho_{\mathrm{pop}}$.

#### Worklist Item Encoding

A worklist item $\mathrm{WORK}(\sigma, \mathbf{d})$ with sign $\sigma \in \{0, 1\}$ (meaning $+1$ if $\sigma = 1$, $-1$ if $\sigma = 0$) and $n$-bit little-endian exponent $\mathbf{d} = (d_0, \dots, d_{n-1}) \in \{0, 1\}^n$ is stored on the timeless stack (with top-of-stack on the **left**, per `timed-pda.tex` L60 $(q, vw) \to (q', v'w)$) as the $(n+1)$-symbol word $\mathrm{enc}(\sigma, \mathbf{d}) = \sigma d_{n-1} \cdots d_1 d_0 \in \{0, 1\}^{n+1}$ (pushed in order $d_0, d_1, \dots, d_{n-1}, \sigma$, so $\sigma$ is on top, followed by $d_{n-1}$, down to $d_0$).

#### Control Locations and Register Layouts

- **Timeless initial and final states:** $I = \{\mathrm{init}\}$, $F = \{\mathrm{acc}\}$ ($\dim = 0$).
- **Phase 1 locations** (register tuple $(t, v, \mathbf{i}, \mathbf{j})$ of dimension $2n + 2$, all non-$t$ registers constrained to $\{t, t+1\}$):
  - `pick_v`, `chk_m`, `push_lit_{m,r}` ($m \in \{1, 2, 3\}$, $r \in \{0, \dots, n\}$), `next_j`;
  - `slack_choose`, `slack_push_{k,r}` ($k \in \{1, 2\}$, $r \in \{0, \dots, n\}$), `tgt_push_{k,r}` ($k \in \{1, 2, 3\}$, $r \in \{0, \dots, n\}$), `next_slack_j`.
  - Plus `chk_m_eval` ($m \in \{1, 2, 3\}$) with extended register tuple $(t, v, \mathbf{i}, \mathbf{j}, \mathbf{w})$ of dimension $2n + s + 2$ (all non-$t$ registers constrained to $\{t, t+1\}$).
- **Phase 2 (`EVAL`) locations** (register tuple $(t, \mathrm{sig}, \mathbf{d})$ of dimension $n + 2$, all non-$t$ registers constrained to $\{t, t+1\}$):
  - `eval`, `pop_{n-1}, ..., pop_0`, `eval_step`, `cp_{c,r}` ($c \in \{0, \dots, 7\}$, $r \in \{0, \dots, n\}$).

*(Plus the $O(1)$ fresh `*_tmp` locations created by the `NOP` helper.)*

#### Transition Rules (all $\varepsilon$-transitions; unspecified non-$t$ registers satisfy $x' - x = 0$ and $t' - t = 0$ unless stated otherwise)

1. **Initialization (push bottom marker):**
   - `init` $\xrightarrow{\mathrm{push}\;(\bot, t_0)}$ `pick_v` with constraint $t_0 - t' = 0 \land v' - t' = 0 \land \mathrm{zero}(\mathbf{i}'; t') \land \mathrm{zero}(\mathbf{j}'; t')$.
   *(Only transition in $\mathcal{A}$ that pushes $(\bot, \cdot)$; the guessed rational $t_0 \in \mathbb{Q}$ is never altered on the stack.)*

2. **Phase 1A — Variable Assignment and Clause Contributions:**
   - `pick_v` $\xrightarrow{\mathrm{NOP}}$ `chk_1`: keeps $t, \mathbf{i}$ unchanged, sets $\mathrm{zero}(\mathbf{j}'; t')$, and **nondeterministically chooses** $v' - t' \in \{0, 1\}$ (guessing $\alpha(\mathbf{i})$).
   - For each $m \in \{1, 2, 3\}$ (writing `after_1 = chk_2`, `after_2 = chk_3`, `after_3 = next_j`):
     - `chk_m` $\xrightarrow{\mathrm{push}\;0}$ `chk_m_eval`: keeps $t, v, \mathbf{i}, \mathbf{j}$ unchanged, and enforces $\Phi_C(\mathbf{w}', \mathbf{j}'; t')$.
     - `chk_m_eval` $\xrightarrow{\mathrm{pop}\;0}$ `push_lit_{m,0}`: keeps $t, v, \mathbf{i}, \mathbf{j}$ unchanged (drops $\mathbf{w}$), guarded by $\mathrm{eq}(\mathbf{w}_{u_m}, \mathbf{i}) \land (w_{p_m} - v = 0)$ (literal $m$ of clause $\mathbf{j}$ is satisfied by variable $\mathbf{i} = v$).
     - `chk_m_eval` $\xrightarrow{\mathrm{pop}\;0}$ `after_m`: keeps $t, v, \mathbf{i}, \mathbf{j}$ unchanged (drops $\mathbf{w}$), guarded by $\mathrm{neq}(\mathbf{w}_{u_m}, \mathbf{i}) \lor (w_{p_m} - v = 1) \lor (w_{p_m} - v = -1)$ (literal $m$ is not matched by $(\mathbf{i}, v)$).
     - `push_lit_{m,r}` ($0 \le r \le n-1$): two push rules — push `0` guarded by $j_r - t = 0$, and push `1` guarded by $j_r - t = 1$ — both keeping all registers unchanged and moving to `push_lit_{m,r+1}`.
     - `push_lit_{m,n}`: push `1` (sign $+1$), keeping all registers unchanged, moving to `after_m`.
     *(Net effect of `push_lit_{m,0..n}`: pushes `WORK(+1, j)` onto the stack!)*
   - `next_j` $\xrightarrow{\mathrm{NOP}}$ `chk_1`: guarded by $\neg\mathrm{max}(\mathbf{j}; t)$ (i.e., $\bigvee_{r=0}^{n-1} (j_r - t = 0)$), keeps $t, v, \mathbf{i}$ unchanged, enforces $\mathrm{inc}(\mathbf{j}, \mathbf{j}'; t, t')$.
   - `next_j` $\xrightarrow{\mathrm{NOP}}$ `pick_v`: guarded by $\mathrm{max}(\mathbf{j}; t) \land \bigvee_{r=0}^{n-1} (i_r - t = 0)$, keeps $t$ unchanged, enforces $\mathrm{inc}(\mathbf{i}, \mathbf{i}'; t, t') \land \mathrm{zero}(\mathbf{j}'; t') \land (v' - t' = 0)$.
   - `next_j` $\xrightarrow{\mathrm{NOP}}$ `slack_choose`: guarded by $\mathrm{max}(\mathbf{j}; t) \land \mathrm{max}(\mathbf{i}; t)$, keeps $t$ unchanged, sets $v' = t'$, $\mathrm{zero}(\mathbf{i}'; t')$, $\mathrm{zero}(\mathbf{j}'; t')$.

3. **Phase 1B — Slack ($\in \{0, 1, 2\}$) and Target ($-3$) per Clause:**
   - `slack_choose` nondeterministically executes one of three `NOP` transitions (preserving $t, \mathbf{j}$):
     - to `slack_push_{2,0}` (pushes $2$ copies of `WORK(+1, j)` via `slack_push_{2,*}` $\to$ `slack_push_{1,*}` $\to$ `tgt_push_{3,0}`);
     - to `slack_push_{1,0}` (pushes $1$ copy of `WORK(+1, j)` via `slack_push_{1,*}` $\to$ `tgt_push_{3,0}`);
     - to `tgt_push_{3,0}` (pushes $0$ copies of `WORK(+1, j)`).
   - `tgt_push_{3,*}` $\to$ `tgt_push_{2,*}` $\to$ `tgt_push_{1,*}` $\to$ `next_slack_j`: pushes $3$ copies of `WORK(-1, j)` (same bit-pushing rules as `push_lit`, except step $r = n$ pushes timeless `0` for sign $-1$).
   - `next_slack_j` $\xrightarrow{\mathrm{NOP}}$ `slack_choose`: guarded by $\bigvee_{r=0}^{n-1} (j_r - t = 0)$, keeps $t$ unchanged, enforces $\mathrm{inc}(\mathbf{j}, \mathbf{j}'; t, t')$.
   - `next_slack_j` $\xrightarrow{\mathrm{NOP}}$ `eval`: guarded by $\mathrm{max}(\mathbf{j}; t)$, keeps $t' = t$, sets $\mathrm{sig}' = t'$ and $\mathrm{zero}(\mathbf{d}'; t')$ (drops $v, \mathbf{i}, \mathbf{j}$).

4. **Phase 2 — Signed Base-8 Evaluation and Zero-Test Against $(\bot, t_0)$:**
   - `eval` $\xrightarrow{\mathrm{pop}\;(\bot, t_0)}$ `acc`: guarded by $t_0 - t = 0$ (accepts!).
   - `eval` $\xrightarrow{\mathrm{pop}\;b}$ `pop_{n-1}` (for each $b \in \{0, 1\}$): keeps $t' = t$, sets $\mathrm{sig}' - t' = b$ and $\mathrm{zero}(\mathbf{d}'; t')$.
   - `pop_r` $\xrightarrow{\mathrm{pop}\;b}$ `pop_{r-1}` (for $r = n-1, \dots, 0$, $b \in \{0, 1\}$, writing `pop_{-1} = eval_step`): keeps $t' = t$, $\mathrm{sig}' = \mathrm{sig}$, $d'_{r'} = d_{r'}$ for $r' \neq r$, sets $d'_r - t' = b$.
   - `eval_step` $\xrightarrow{\mathrm{NOP}}$ `eval` (positive base case): guarded by $\mathrm{zero}(\mathbf{d}; t) \land (\mathrm{sig} - t = 1)$, sets **$t' - t = 1$**, $\mathrm{sig}' = t'$, $\mathrm{zero}(\mathbf{d}'; t')$.
   - `eval_step` $\xrightarrow{\mathrm{NOP}}$ `eval` (negative base case): guarded by $\mathrm{zero}(\mathbf{d}; t) \land (\mathrm{sig} - t = 0)$, sets **$t' - t = -1$**, $\mathrm{sig}' = t'$, $\mathrm{zero}(\mathbf{d}'; t')$.
   - `eval_step` $\xrightarrow{\mathrm{NOP}}$ `cp_{0,0}` (recursive expansion): guarded by $\mathrm{pos}(\mathbf{d}; t)$, keeps $t' = t$, $\mathrm{sig}' = \mathrm{sig}$, enforces $\mathrm{dec}(\mathbf{d}, \mathbf{d}'; t, t')$.
   - For each $c \in \{0, \dots, 7\}$ (writing `cp_{8,0} = eval`):
     - `cp_{c,r}` ($0 \le r \le n-1$): push `0` guarded by $d_r - t = 0$, or push `1` guarded by $d_r - t = 1$; preserve all registers, move to `cp_{c,r+1}`.
     - `cp_{c,n}`: push `0` guarded by $\mathrm{sig} - t = 0$, or push `1` guarded by $\mathrm{sig} - t = 1$; preserve all registers, move to `cp_{c+1,0}`.
     *(Net effect of `cp_{0..7,0..n}`: pushes $8$ copies of `WORK(sig, d - 1)` onto the stack!)*

---

### Proof of Correctness, Orbit-Finiteness, and Polynomial Size

#### 1. Valid Orbit-Finite `trPDA` of Polynomial Size

- **Orbit-finiteness of $Q, S, A, I, F$:** $A = \emptyset$, $I = \{\mathrm{init}\}$, $F = \{\mathrm{acc}\}$ are finite; $S = \{0, 1\} \uplus (\{\bot\} \times \mathbb{Q})$ has $3$ orbits. Every timed location $\ell \in L_Q$ has dimension $d_\ell \le 2n + s + 2$ with every non-$t$ register satisfying $x - t \in \{0, 1\}$. Since translations $z \mapsto z + h$ ($h \in \mathbb{Q}$) act transitively on $\mathbb{Q}$, two tuples in $Q_\ell$ lie in the same orbit whenever they share the same bit vector $(x - t) \in \{0, 1\}^{d_\ell - 1}$. Thus $Q_\ell$ has $2^{d_\ell - 1}$ (finitely many) orbits, and $Q$ is orbit-finite.
- **Orbit-finiteness of $\rho$ (hence of both projections `lhs` and `rhs`):** In every rule $(q, v, \varepsilon, q', v') \in \rho$, we have $|t' - t| \le 1$, every register of $q$ lies in $\{t, t+1\}$, every register of $q'$ lies in $\{t', t'+1\}$, and any timed stack symbol is $(\bot, t_0)$ with $t_0 = t$ or $t_0 = t'$. Hence the span of every tuple in $\rho$ is at most $2$ (in fact at most $1$ on every rule, since the `eval_step` base cases with $t' = t \pm 1$ set all target registers equal to $t'$). In particular, both projections of $\rho$ to lhs's and rhs's are orbit-finite (even $\rho$ itself is orbit-finite!), and $\rho = \rho_{\mathrm{push}} \cup \rho_{\mathrm{pop}}$ is in strict short form `\eqref{eq:short}`.
- **Positive Boolean constraint syntax & constants:** Every constraint above is a positive Boolean combination of atomic inequalities $x - y \sim k$ with $k \in \{-1, 0, +1\}$ (recall $x - y = k$ abbreviates $(x - y \le k) \land (x - y \ge k)$, and $x - t = 0 \lor x - t = 1$ is positive).
- **Polynomial size:** Counting all locations (including the `12` fresh `*_tmp` locations): `push_lit_{m,r}` ($3(n+1)$), `slack_push_{k,r}` ($2(n+1)$), `tgt_push_{k,r}` ($3(n+1)$), `pop_r` ($n$), `cp_{c,r}` ($8(n+1)$), plus $26$ fixed/`*_tmp` locations gives exactly $|L_Q| = 17n + 42$ control locations. There are $|L_S| = 3$ stack index symbols, $|L_A| = 0$, $O(n)$ non-empty transition rules, and each constraint has size $O(n^2 + s)$ (circuit constraint $\Phi_C$ is $O(s)$, `inc`/`dec` are $O(n^2)$, bit checks are $O(n)$). Total constraint representation size is $O(n^2 + s)$ (bounded by $O(n^3 + n s) = \mathrm{poly}(n, s)$). (The reduction runs in polynomial time, even in unary encoding of constants.)

#### 2. Evaluation Lemma (Phase 2)

For any sign $\sigma \in \{0, 1\}$, exponent $d \in \{0, \dots, 2^n - 1\}$, rational $t \in \mathbb{Q}$, and stack suffix $w \in S^*$, let $\mathrm{enc}(\sigma, d) = \sigma d_{n-1} \cdots d_0 \in \{0, 1\}^{n+1}$ (top-of-stack on the left, with $\sigma$ at the top of the stack). We prove by induction on $d$ that from configuration $(\mathrm{eval}, t, \mathrm{enc}(\sigma, d) w)$ (suppressing irrelevant registers $\mathrm{sig}, \mathbf{d}$, which are overwritten on entry to `pop_{n-1}`):
- There is a **unique** run (up to the deterministic `NOP` steps) that first pops a symbol from $w$ (or reaches `eval` with stack $w$ without having popped any symbol from $w$), and it arrives in configuration $(\mathrm{eval}, t + (2\sigma - 1) \cdot 8^d, w)$.

*Proof.*
- **Base case $d = 0$:** `eval` pops $\sigma$, `pop_{n-1..0}` pop $d_{n-1} = \dots = d_0 = 0$ (leaving stack $w$ untouched), and `eval_step` applies the unique matching base-case rule, shifting $t$ by $2\sigma - 1 = (2\sigma - 1) \cdot 8^0$ and entering `eval` with stack $w$.
- **Inductive step $d > 0$:** `eval` and `pop_{n-1..0}` pop $\mathrm{enc}(\sigma, d)$ (leaving stack $w$), and `eval_step` decrements $d$ to $d - 1$ (keeping $t$ and $\sigma$ unchanged) and `cp_{0..7,0..n}` push $8$ copies of $\mathrm{enc}(\sigma, d - 1)$, arriving at $(\mathrm{eval}, t, \mathrm{enc}(\sigma, d - 1)^8 w)$. Applying the inductive hypothesis $8$ times in succession (each call leaves the remaining stack below it untouched) shifts $t$ by $8 \cdot (2\sigma - 1) \cdot 8^{d-1} = (2\sigma - 1) \cdot 8^d$ and arrives at $(\mathrm{eval}, t + (2\sigma - 1) \cdot 8^d, w)$. $\square$

By immediate induction on $K \ge 0$, starting from $(\mathrm{eval}, t_0, \mathrm{enc}(\sigma_1, d_1)\cdots \mathrm{enc}(\sigma_K, d_K)(\bot, t_0))$, the unique maximal run reaches $(\mathrm{eval}, t_{\mathrm{fin}}, (\bot, t_0))$ where
$$t_{\mathrm{fin}} - t_0 = \sum_{u=1}^{K} (2\sigma_u - 1) \cdot 8^{d_u}.$$
Since $(\bot, t_0)$ is pushed once in `init` and never again, and no rule pops $(\bot, t_0)$ except `eval -> acc` (which requires $t_0 = t$), Phase 2 accepts **if and only if** $t_{\mathrm{fin}} = t_0$ (and upon accepting, the stack is empty and the state is $\mathrm{acc} \in F$).

#### 3. Signed Base-8 Uniqueness Lemma

If $c_0, c_1, \dots, c_{2^n - 1} \in \{-7, \dots, 7\}$ satisfy $\sum_{j=0}^{2^n - 1} c_j \cdot 8^j = 0$, then $c_j = 0$ for all $j \in \{0, \dots, 2^n - 1\}$.

*Proof.* By induction on $M$ for $\sum_{j=0}^{M-1} c_j \cdot 8^j = 0$: for $M = 0$ vacuous; for $M \ge 1$, reducing modulo $8$ yields $c_0 \equiv 0 \pmod 8$, and since $|c_0| \le 7$, we get $c_0 = 0$; dividing by $8$ yields $\sum_{j=0}^{M-2} c_{j+1} \cdot 8^j = 0$, so by induction $c_1 = \dots = c_{M-1} = 0$. $\square$

#### 4. Equivalence: $L(\mathcal{A}) \neq \emptyset \iff (n, C) \in \mathrm{SUCCINCT\text{-}3SAT}$

During Phase 1, $t$ remains constant at the initial guessed $t_0 \in \mathbb{Q}$, every dummy `0` pushed in `chk_m` or `NOP` is immediately popped before the next macro step, and `(\bot, t_0)` stays undisturbed at the bottom of the stack.

The runs reaching `eval` are in exact correspondence with choices of:
- a truth assignment $\alpha : \{0, 1\}^n \to \{0, 1\}$ (one bit $v = \alpha(i)$ guessed at `pick_v` for each $i = 0, \dots, 2^n - 1$ in order), and
- a slack function $\eta : \{0, 1\}^n \to \{0, 1, 2\}$ (chosen at `slack_choose` for each $j = 0, \dots, 2^n - 1$ in order).

For each clause $j \in \{0, \dots, 2^n - 1\}$, by uniqueness of the circuit wire assignment $\Phi_C(\mathbf{w}, \mathbf{j}; t)$, Phase 1A pushes `WORK(+1, j)` exactly once for each $(i, m) \in \{0, 1\}^n \times \{1, 2, 3\}$ such that $u_{j,m} = i$ and $p_{j,m} = \alpha(i)$ — i.e., exactly $\mathrm{lit\_count}_\alpha(j) \in \{0, 1, 2, 3\}$ times (counting repeated satisfied literal slots separately). Phase 1B pushes `WORK(+1, j)` exactly $\eta(j) \in \{0, 1, 2\}$ times and `WORK(-1, j)` exactly $3$ times.

By the Evaluation Lemma, the run accepts iff
$$0 = t_{\mathrm{fin}} - t_0 = \sum_{j=0}^{2^n - 1} c_j \cdot 8^j, \qquad c_j := \mathrm{lit\_count}_\alpha(j) + \eta(j) - 3.$$
Since $\mathrm{lit\_count}_\alpha(j) \in \{0, 1, 2, 3\}$ and $\eta(j) \in \{0, 1, 2\}$, we have $c_j \in \{-3, -2, -1, 0, 1, 2\} \subseteq \{-7, \dots, 7\}$ for every $j$. By the Signed Base-8 Uniqueness Lemma,
$$t_{\mathrm{fin}} = t_0 \iff \forall j \in \{0, 1\}^n,\; \mathrm{lit\_count}_\alpha(j) + \eta(j) = 3.$$
- If $\alpha$ satisfies every clause $\varphi_j$, then $\mathrm{lit\_count}_\alpha(j) \in \{1, 2, 3\}$, so choosing $\eta(j) := 3 - \mathrm{lit\_count}_\alpha(j) \in \{0, 1, 2\}$ yields $c_j = 0$ for all $j$, hence an accepting run (for any $t_0 \in \mathbb{Q}$).
- Conversely, if an accepting run exists for some $(\alpha, \eta)$, then for every $j$ we have $\mathrm{lit\_count}_\alpha(j) = 3 - \eta(j) \ge 3 - 2 = 1$, so $\alpha$ satisfies every clause $\varphi_j$.

Hence $L(\mathcal{A}) \neq \emptyset \iff (n, C) \in \mathrm{SUCCINCT\text{-}3SAT}$. $\blacksquare$

---

## Verification & Open Residuals

- **Exact zero-float verification (`verify.py`):** Simulates the actual short-form orbit-finite `trPDA` transition rules (using exact Python `int` and `Fraction` arithmetic plus compiled integer closures, zero floats/`/`/`//`/`**`; runtime ~3.5–4.5 min for exhaustive `16 × 81` `UNSAT` simulation), checks AST/constraint syntax/constants $\in \{-1, 0, 1\}$/variable scoping/strict short form $\rho = \rho_{\mathrm{push}} \cup \rho_{\mathrm{pop}}$, performs a real symbolic interval-propagation span audit over every rule's AST (verifying $0 \le x - t \le 1$, $0 \le x' - t' \le 1$, $-1 \le t' - t \le 1$, `bot_t = ref`, hence span $\le 2$), runs a fast unguided exhaustive DFS on $n = 1$ with non-integer $t_0 = \frac{1}{3}$ (confirming non-choice determinism and 1-to-1 acceptance), tests concrete `n=2` `SAT+rep`, `UNSAT` (`16 × 81 = 1,296` runs), and `UNIQUE` (`15 × 3 = 45` non-sat checks) `SUCCINCT-3SAT` circuits, checks Signed Base-8 Uniqueness exhaustively on $\{-7..7\}^3$, and catches 6/6 mutants.
- **Step-0 / Gate 2 receipts (`lit-batch-14` `#1027`; `@watch-4` Gate 2 `PASS` `#1046`; `@audit-1` blind lit check `#1055`):** **`CLEAR` / `PASS`** — both `CLLM17` (*LICS 2017* `10.1109/LICS.2017.8005083`, Warwick WRAP OA PDF) and `TOCL19` (*ACM TOCL* **20**(3) Art. 14 `10.1145/3326161`, Figshare OA `33782932` WRAP PDF) explicitly confirm orbit-finite `trPDA` is *"in NExpTime and ExpTime-hard [13, Theorem IV.5]"* and *"only a NExpTime upper-bound is known"*; `S2` `31/31` (`LICS15`/`1503.02422`), `14/14` (`CLLM17`), `1/1` (`TOCL19`). Disclosed residuals: `LICS 2015` IEEE VoR (`10.1109/LICS.2015.73`) paywalled, `OA filter=cites:` `429` (`W1524026935[39]`), `DBLP` Anubis.
- **Non-claim:** We do **not** claim `lhs orbit-finite` `trPDA` (`concl.tex` L23–31) or fixed-dimension orbit-finite `trPDA` (which is in `NP`).

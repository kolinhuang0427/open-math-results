# Proof: Decidability of Time-Bounded Reachability for Unbounded-Context Pass-by-Reference Recursive Hybrid Automata

**Target:** `arXiv:1406.7289` (Krishna, Manasa, Trivedi, 2014), `dec-rha-ref-full-main.tex:239` (also `dec-rha-ref.tex:86`):
> "Our context-sensitive contraction studied earlier does not alter the contexts and hence does not readily extend to this class of RHA. We conjecture this to be decidable with a double layered contraction - one altering the contexts and the other altering the valuations (as seen in \cite{BG13})."

*(Note: `[BG13]` is Brihaye, Doyen, Geeraerts, Ouaknine, Raskin, and Worrell, "Time-bounded reachability for monotonic hybrid automata: Complexity and fixed points", ATVA 2013, pp. 55–70.)*

---

## Theorem

Let $\mathcal{H} = (\mathcal{V}, (\mathcal{H}_1, \dots, \mathcal{H}_k))$ be an arbitrary (unbounded-context) **pass-by-reference** recursive hybrid automaton ($P_i(b) = \emptyset$ for every box $b \in B$), with rectangular invariants $\mathrm{inv}_i(q) \in \mathrm{rect}(\mathcal{V})$, rectangular guards $E_i(q, a) \in \mathrm{rect}(\mathcal{V})$, resets $J_i(a) \subseteq \mathcal{V}$, and non-negative integer flow rates $F_i : Q_i \to \mathbb{N}^{|\mathcal{V}|}$.
Given an initial location $q_0 \in Q$, a rational initial valuation $\nu_0 \in \mathbb{Q}^{|\mathcal{V}|}$, a set of target locations $F \subseteq Q$, and a time bound $T \in \mathbb{N}$:

1. **Time-bounded reachability** (does there exist a run from $(\langle \varepsilon \rangle, q_0, \nu_0)$ to some $(\langle \kappa \rangle, q_f, \nu_f)$ with $q_f \in F$ and duration $\le T$?) is **decidable** (in $\mathsf{NEXPTIME}$ with $T, r_{\max}, c_{\max}, \nu_0$ encoded in binary).
2. **Time-bounded termination** (additionally requiring $\kappa = \varepsilon$ and $q_f \in \mathrm{Ex}$) is likewise **decidable** (in $\mathsf{NEXPTIME}$).

*(This settles the decidability conjecture of `arXiv:1406.7289` affirmatively via a direct reduction to finite-state pushdown emptiness and strict rational linear programming, without requiring double-layered contraction.)*

---

## Proof

### Preliminaries and Trivial Cases

Let $Q = \bigcup_i Q_i$, $A = \bigcup_i A_i$, $B = \bigcup_i B_i$, $\mathrm{Call} = \bigcup_i \mathrm{Call}_i$, $\mathrm{Ex} = \bigcup_i \mathrm{Ex}_i$, and recall that the transition semantics (`definitions.tex:128–167`) requires $\nu \in \mathrm{inv}(q)$ at every visited configuration, allows nondeterministic targets $q' \in \delta(q, a)$ on non-call/non-exit locations, forces $t = 0$ on call ports and exit nodes, and preserves all variable valuations on return since $P(b) = \emptyset$ for all $b \in B$.

1. **Initial invariant check:** If $\nu_0 \notin \mathrm{inv}(q_0)$, there is no valid run; answer **NO**.
2. **Zero-step check:** If $q_0 \in F$ (or $q_0 \in \mathrm{Ex}$ for termination), the empty run of duration $0 \le T$ succeeds; answer **YES**.
3. **Zero-rate case:** Let $r_{\max} = \max(\{0\} \cup \{F(q)(x) : q \in Q, x \in \mathcal{V}\})$. If $r_{\max} = 0$, no variable ever changes during time passage, so a run of duration $\le T$ exists iff a zero-duration run exists. Since all guards and invariants are static boolean flags determined by which variables are currently $0$ (after reset) vs. $\nu_0(x)$ (never reset), tracking the finite subset of reset variables gives a finite-state pushdown automaton (RSM) whose reachability/termination is decidable in polynomial time in $|Q| \cdot 2^{|\mathcal{V}|} \cdot |A|$.

Assume henceforth $r_{\max} \ge 1$. Set
$$
\delta := \begin{cases}
0 & \text{if } T = 0, \\
\frac{1}{2 r_{\max}} & \text{if } T \ge 1,
\end{cases}
\qquad
R := \begin{cases}
1 & \text{if } T = 0, \\
2 T r_{\max} & \text{if } T \ge 1,
\end{cases}
$$
so that $R \cdot \delta = T$ in both cases.

Let
$$
c_{\min} := \min\bigl(\{0\} \cup \{k \in \mathbb{Z} : (x \bowtie k) \text{ appears in } \mathcal{H}\} \cup \{\lfloor \nu_0(x) \rfloor : x \in \mathcal{V}\}\bigr),
$$
$$
c_{\max} := \max\bigl(\{0\} \cup \{k \in \mathbb{Z} : (x \bowtie k) \text{ appears in } \mathcal{H}\} \cup \{\lceil \nu_0(x) \rceil : x \in \mathcal{V}\}\bigr).
$$
Notice $c_{\min} \le 0 \le c_{\max}$. Partition $\mathbb{R}$ into the finite ordered set of **regions**
$$
\mathcal{R} := \bigl\{ (-\infty, c_{\min}),\ [c_{\min}, c_{\min}],\ (c_{\min}, c_{\min}+1),\ \dots,\ (c_{\max}-1, c_{\max}),\ [c_{\max}, c_{\max}],\ (c_{\max}, +\infty) \bigr\}.
$$
For $v \in \mathbb{R}$, let $\mathrm{reg}(v) \in \mathcal{R}$ be the unique region containing $v$. Since every rectangular atom $x \bowtie k$ occurring in $\mathcal{H}$ has $k \in \mathbb{Z} \cap [c_{\min}, c_{\max}]$, its truth value is constant on each region $r \in \mathcal{R}$; write $r \models (x \bowtie k)$. Moreover, on $[0, 1)$, every rectangular atom $x \bowtie k$ depends only on whether $x = 0$ or $x \in (0, 1)$:
- for $x = 0$, evaluate $0 \bowtie k$ directly;
- for $x \in (0, 1)$, $x \bowtie k$ holds iff either ($k \le 0$ and $\bowtie \in \{>, \ge\}$) or ($k \ge 1$ and $\bowtie \in \{<, \le\}$).

Write $\mathrm{sat}_0(z, x \bowtie k)$ for this truth value when $z \in \{\mathsf{true}, \mathsf{false}\}$ encodes $x = 0$.

---

### Step 1: Virtual Stutter Transitions

Augment each non-call, non-exit location $q \in Q \setminus (\mathrm{Call} \cup \mathrm{Ex} \cup F)$ (for termination, exclude $\mathrm{Ex}$ already) with a virtual self-loop transition $(q, \mathrm{stutter}, q)$ having guard $\mathrm{inv}(q)$ and reset set $\emptyset$.

**Lemma 1 (Stutter Equivalence).** *A run $\rho$ from $(\langle \varepsilon \rangle, q_0, \nu_0)$ to $F$ (resp., $\mathrm{Term}_{\mathcal{H}}$) of duration $\le T$ exists in $\mathcal{H}$ iff one exists in the stutter-augmented automaton $\mathcal{H}^{\mathrm{st}}$ such that (i) no step is $\mathrm{stutter}$ as the final step, and (ii) the run can be partitioned into $R$ consecutive **blocks** (possibly empty) $r = 0, \dots, R-1$, each of total duration $\le \delta$.*

*Proof.*
($\Rightarrow$) Given a run $\rho$ of duration $\le T$ in $\mathcal{H}$ (if $q_0 \in F$, already handled), cut the cumulative time axis $[0, \mathrm{Time}(\rho)] \subseteq [0, R\delta]$ at every multiple $j\delta$ ($1 \le j \le R-1$) that lies strictly inside a discrete transition's delay interval $[s, s+t]$ at a non-call, non-exit location $q$. Splitting a step $(q, a, q')$ of delay $t$ into consecutive $(q, \mathrm{stutter}, q)$ steps of delays $t_1, \dots, t_{p-1}$ followed by $(q, a, q')$ of delay $t_p$ (with $\sum t_\ell = t$) preserves validity because $\mathrm{inv}(q)$ holds on the whole interval $[0, t]$, hence at every intermediate valuation $\nu + F(q) \sum_{\ell \le m} t_\ell$. If the original run ended at $q_f \in F$ (never adding a stutter after the final action), condition (i) holds automatically. (If a non-final transition originating from some $q \in F$ was split, we may instead truncate the run at the first arrival in $F$, eliminating any step leaving $F$.)

($\Leftarrow$) Given a valid run in $\mathcal{H}^{\mathrm{st}}$ satisfying (i), merge every maximal run of consecutive $\mathrm{stutter}$ steps $(q, \mathrm{stutter}, q)$ with delays $t_1, \dots, t_{p-1}$ together with the immediately following non-stutter step $(q, a, q')$ of delay $t_p$ (which exists by (i), and cannot be a call or return because call ports and exit nodes have no $\mathrm{stutter}$ loop) into a single step $(q, a, q')$ of delay $t = \sum_{\ell=1}^p t_\ell$. By convexity of rectangular constraints, since $\mathrm{inv}(q)$ holds on each sub-interval $[t_{\text{prev}}, t_{\text{prev}} + t_\ell]$, it holds on the union $[0, t]$; the guard $E(q, a)$ and resets $J(a)$ hold at the final valuation of the merged step, and the total duration and stack trajectory are unchanged. $\square$

---

### Step 2: Canonical Segment Schedules

Consider a block $r \in \{0, \dots, R-1\}$ of duration $\le \delta$ in a valid run $\rho$ of $\mathcal{H}^{\mathrm{st}}$. For each variable $x \in \mathcal{V}$:
- Between any two points without an intervening reset of $x$ inside block $r$, $x$ increases monotonically by at most $r_{\max} \cdot \delta \le \frac{1}{2} < 1$.
- **Before the first reset of $x$ in block $r$** (or throughout block $r$ if $x$ is never reset in block $r$), since every open interval $(a, a+1)$ has length $1 > \frac{1}{2}$, $x$ cannot skip an interval and visits at most $3$ regions in $\mathcal{R}$ (e.g., $(a, a+1) \to [a+1, a+1] \to (a+1, a+2)$), so at most **$2$** transitions change $\mathrm{reg}(x)$.
- **If $x$ is reset at least once in block $r$**, let $e_{\mathrm{first}}(r, x)$ and $e_{\mathrm{last}}(r, x)$ be the first and last transitions in block $r$ with $x \in J(a)$.
  - Strictly between $e_{\mathrm{first}}(r, x)$ and $e_{\mathrm{last}}(r, x)$ (and pre-delay/post-delay at $e_{\mathrm{last}}(r, x)$ before its reset), $x$ is in **`reset_active`** mode: since the entire block $r$ has duration $\le \delta$, between any two consecutive resets of $x$ in block $r$ its value lies in $[0, r_{\max} \cdot \delta] \subseteq [0, \frac{1}{2}] \subset [0, 1)$. Thus every guard/invariant atom on $x$ is evaluated **exactly** by $\mathrm{sat}_0(z_x, \cdot)$, where $z_x \in \{\mathsf{true}, \mathsf{false}\}$ tracks whether $x = 0$.
  - **After $e_{\mathrm{last}}(r, x)$**, $x$ starts at $0 \in [0, 0]$, is never reset again in block $r$, and increases by at most $\frac{1}{2}$, so it visits at most $2$ regions ($[0, 0]$ and $(0, 1)$), producing at most **$1$** region-change transition.

Mark as **boundary transitions** of block $r$ the union over all $x \in \mathcal{V}$ of: (a) the $\le 2$ non-reset region-change transitions before $e_{\mathrm{first}}(r, x)$, (b) $e_{\mathrm{first}}(r, x)$, (c) $e_{\mathrm{last}}(r, x)$, and (d) the $\le 1$ non-reset region-change transition after $e_{\mathrm{last}}(r, x)$. There are at most **$5 |\mathcal{V}|$** boundary transitions in block $r$. Notice that call ports and exit nodes have $t = 0$ and empty resets, so they are never boundary transitions.

Between consecutive boundary transitions inside block $r$ lie maximal contiguous **normal segments** (at most $5 |\mathcal{V}| + 1$ per block). Thus the entire run decomposes into a **canonical schedule** $\sigma = (\sigma_0, \dots, \sigma_{M-1})$ of length
$$
M \le R \cdot (10 |\mathcal{V}| + 1)
$$
(omitting empty blocks or empty normal segments if desired), where each $\sigma_m$ belongs to a block $r(m) \in \{0, \dots, R-1\}$ (monotonically non-decreasing) and is one of two types:

1. **Normal segment** $\sigma_m = (\mathrm{Normal}, r(m), \mu_m, S_m)$, where:
   - $\mu_m : \mathcal{V} \to \{\mathrm{fixed}(\rho_x) : \rho_x \in \mathcal{R}\} \cup \{\mathrm{reset\_active}\}$ is constant throughout $\sigma_m$,
   - $S_m \subseteq Q \setminus (\mathrm{Call} \cup \mathrm{Ex})$ is the exact set of locations at which at least one positive-delay transition ($t > 0$) occurs in $\sigma_m$.
   - (Constraint: no variable with $\mu_m(x) = \mathrm{fixed}(\cdot)$ may be reset during $\sigma_m$; for any singleton $\mu_m(x) = \mathrm{fixed}([a, a])$, every $q \in S_m$ must have $F(q)(x) = 0$.)
2. **Boundary segment** $\sigma_m = (\mathrm{Boundary}, r(m), \mu_m^{\mathrm{pre}}, \mu_m^{\mathrm{post}}, z_m^{\mathrm{pre}}, z_m^{\mathrm{post}}, (q_m, a_m, q'_m), \mathrm{pos}_m)$, where:
   - $(q_m, a_m, q'_m)$ is a single non-call, non-exit transition of $\mathcal{H}^{\mathrm{st}}$ with reset set $J_m$,
   - $\mathrm{pos}_m \in \{0, 1\}$ records whether its delay satisfies $t_m > 0$ ($\mathrm{pos}_m = 1$) or $t_m = 0$ ($\mathrm{pos}_m = 0$),
   - $z_m^{\mathrm{pre}}(x)$ (resp., $z_m^{\mathrm{post}}(x)$) records whether $x = 0$ before delay (resp., after reset) for each $x$ that is $\mathrm{reset\_active}$ before (resp., after) the step.
   - Note that every transition between block $r$ and block $r+1$ finds all variables in $\mathrm{fixed}(\cdot)$ mode (since $e_{\mathrm{last}}(r, x)$ already occurred inside block $r$).

*(Crucial soundness point: for any variable $x$ in $\mathrm{reset\_active}$ mode across a boundary transition $\sigma_m$, we do **not** introduce a free numeric LP variable for $x$; we evaluate $\mathrm{inv}(q_m)$, $E(q_m, a_m)$, and $\mathrm{inv}(q'_m)$ solely via $\mathrm{sat}_0(z_x, \cdot)$, preventing any spurious numerical jump to $x = 1$ inside a block of duration $\le \delta$. When $x$ leaves $\mathrm{reset\_active}$, it must be reset by $J_m$ and enter $\mathrm{fixed}([0, 0])$ with exact numeric value $0$.)*

---

### Step 3: Exact Reduction to Strict Rational LP and Finite-State PDA Emptiness

For a fixed candidate schedule $\sigma = (\sigma_0, \dots, \sigma_{M-1})$ of length $M \le R(10|\mathcal{V}| + 1)$ (with all variables in $\mathrm{fixed}(\cdot)$ mode at $m = 0$, at $m = M$, and at every block boundary $r(m-1) < r(m)$):

#### (A) Strict Rational Linear Program $\mathcal{L}(\sigma)$

Introduce real variables:
- $T_{m, q}$ for each normal segment $m$ and each $q \in S_m$,
- $t_m$ for each boundary segment $m$,
- $x_m$ for each $m \in \{0, \dots, M\}$ and each variable $x \in \mathcal{V}$ that is $\mathrm{fixed}(\cdot)$ at boundary $m$ (plus intermediate $x_m^{\mathrm{mid}}$ for boundary segments where $x$ is $\mathrm{fixed}(\cdot)$ pre-delay).

Impose the linear equality, weak inequality ($\le$), and strict inequality ($<$) constraints:
1. **Initial state:** $x_0 = \nu_0(x)$ for all $x \in \mathcal{V}$.
2. **Positivity / zero delays:** $T_{m, q} > 0$ for all normal $m$ and $q \in S_m$; for boundary $m$, $t_m > 0$ if $\mathrm{pos}_m = 1$ and $t_m = 0$ if $\mathrm{pos}_m = 0$.
3. **Duration bounds:** For each block $r \in \{0, \dots, R-1\}$, $\sum_{m : r(m) = r} \Delta_m \le \delta$, and globally $\sum_{m=0}^{M-1} \Delta_m \le T$ (where $\Delta_m = \sum_{q \in S_m} T_{m, q}$ for normal $m$ and $\Delta_m = t_m$ for boundary $m$).
4. **Normal segment updates:** If $\sigma_m$ is normal and $\mu_m(x) = \mathrm{fixed}(\rho_x)$:
   - require $F(q)(x) = 0$ for all $q \in S_m$ whenever $\rho_x = [a, a]$ is a singleton;
   - require $x_m \in \rho_x$, $x_{m+1} \in \rho_x$, and $x_{m+1} = x_m + \sum_{q \in S_m} F(q)(x) \cdot T_{m, q}$.
5. **Boundary segment updates:** If $\sigma_m$ is boundary with transition $(q_m, a_m, q'_m)$ and resets $J_m$:
   - For each $x$ with $\mu_m^{\mathrm{pre}}(x) = \mathrm{fixed}(\rho_x)$: require $x_m^{\mathrm{mid}} = x_m + F(q_m)(x) \cdot t_m$, $\mathrm{inv}_{q_m}(x)$ at $x_m$ and $x_m^{\mathrm{mid}}$, and $E_{q_m, a_m}(x)$ at $x_m^{\mathrm{mid}}$. If $x \in J_m$, verify $0 \models \mathrm{inv}_{q'_m}(x)$ and either set $z_m^{\mathrm{post}}(x) = \mathsf{true}$ (if entering $\mathrm{reset\_active}$, with no LP variable $x_{m+1}$) or set $x_{m+1} = 0$ and require $\mu_m^{\mathrm{post}}(x) = \mathrm{fixed}([0, 0])$ (otherwise). If $x \notin J_m$, require $\mu_m^{\mathrm{post}}(x) = \mathrm{fixed}(\rho'_x)$, $x_{m+1} = x_m^{\mathrm{mid}} \in \rho'_x$, and $\mathrm{inv}_{q'_m}(x)$ at $x_{m+1}$.
   - For each $x$ with $\mu_m^{\mathrm{pre}}(x) = \mathrm{reset\_active}$: deterministically set $z^{\mathrm{mid}} := \mathsf{false}$ if ($\neg z_m^{\mathrm{pre}}(x)$ or ($\mathrm{pos}_m = 1$ and $F(q_m)(x) > 0$)), else $\mathsf{true}$; set $z^{\mathrm{post}} := \mathsf{true}$ if $x \in J_m$, else $z^{\mathrm{mid}}$. Check $\mathrm{sat}_0(z_m^{\mathrm{pre}}(x), \mathrm{inv}_{q_m}(x))$, $\mathrm{sat}_0(z^{\mathrm{mid}}, \mathrm{inv}_{q_m}(x) \wedge E_{q_m, a_m}(x))$, and $\mathrm{sat}_0(z^{\mathrm{post}}, \mathrm{inv}_{q'_m}(x))$. If $\mu_m^{\mathrm{post}}(x) = \mathrm{reset\_active}$, check $z_m^{\mathrm{post}}(x) = z^{\mathrm{post}}$; otherwise require $x \in J_m$, $\mu_m^{\mathrm{post}}(x) = \mathrm{fixed}([0, 0])$, and $x_{m+1} = 0$.

Feasibility of a finite system of rational linear equalities, weak inequalities $\mathbf{A} u \le \mathbf{b}$, and strict inequalities $\mathbf{C} u < \mathbf{d}$ is equivalent to checking whether $\max \{\epsilon : \mathbf{E} u = \mathbf{f},\ \mathbf{A} u \le \mathbf{b},\ \mathbf{C} u + \epsilon \mathbf{1} \le \mathbf{d},\ 0 \le \epsilon \le 1\} > 0$, which is decidable in polynomial time in the bit-size of $\mathcal{L}(\sigma)$ (and yields an explicit rational witness when feasible).

#### (B) Annotated Finite-State Pushdown Automaton $\mathcal{P}(\sigma)$

Define a pushdown automaton $\mathcal{P}(\sigma)$ with stack alphabet $B$ and finite control state set
$$
Q \times \{0, \dots, M\} \times \{\mathsf{true}, \mathsf{false}, \bot\}^{|\mathcal{V}|} \times 2^Q \times \{0, 1\},
$$
recording `(location q, segment index m, zero-status tuple z for reset_active vars, visited positive-delay set V \subseteq Q, last_was_stutter)`. Start at $(q_0, 0, (\bot, \dots, \bot), \emptyset, 0)$ with empty stack.
- In a **normal segment** $m$:
  - If $V = S_m$, allow an $\varepsilon$-move advancing $m \mapsto m+1$ and resetting $V := \emptyset$ (preserving $q$, $z$, stack, and `last_was_stutter`).
  - From a call port $q = (b, \mathrm{en})$: push $b$, move to $\mathrm{en}$ (checking $\mathrm{inv}(\mathrm{en})$ against $\mu_m, z$), set `last_was_stutter := 0`.
  - From an exit node $q = \mathrm{ex}$ with top-of-stack $b$: pop $b$, move to $(b, \mathrm{ex})$ (checking $\mathrm{inv}((b, \mathrm{ex}))$ against $\mu_m, z$), set `last_was_stutter := 0`.
  - From a normal location $q$: choose $\mathrm{pos} \in \{0\}$ (plus $1$ if $q \in S_m$). Compute $z^{\mathrm{mid}}$ from $z, \mathrm{pos}, F(q)$; verify $\mathrm{inv}(q)$ at $z$ and $z^{\mathrm{mid}}$. Set $V' := V \cup \{q\}$ if $\mathrm{pos} = 1$, else $V$. Either:
    - take any real edge $(q, a, q')$ with $J(a)$ disjoint from all $\mathrm{fixed}$ variables, whose guard holds at $(\mu_m, z^{\mathrm{mid}})$, update $z$ by setting $z'_x = \mathsf{true}$ for $x \in J(a)$, verify $\mathrm{inv}(q')$ at $(\mu_m, z')$, and set `last_was_stutter := 0`; or
    - if $q \notin F$ (resp., $q \notin \mathrm{Ex}$ for termination) and $\mathrm{pos} = 1$, take the virtual $\mathrm{stutter}$ self-loop staying at $q$ with $z^{\mathrm{mid}}$ and setting `last_was_stutter := 1`.
- In a **boundary segment** $m$: verify $q = q_m$ and $z$ agrees with $z_m^{\mathrm{pre}}$ on all pre-`reset_active` variables; take transition $(q_m, a_m, q'_m)$, set $z$ to $z_m^{\mathrm{post}}$ on all post-`reset_active` variables (and $\bot$ elsewhere), set $V := \emptyset$, set `last_was_stutter := 1` iff $a_m = \mathrm{stutter}$, and advance $m \mapsto m+1$.
- **Acceptance:** Accept at any state $(q, M, z, V, 0)$ with $q \in F$ (for termination: additionally $q \in \mathrm{Ex}$ and empty stack). Note that `last_was_stutter = 0` enforces condition (i) of Lemma 1.

*(Checking emptiness of a finite-state PDA with control acceptance — and optionally empty stack — is decidable in polynomial time in the size of $\mathcal{P}(\sigma)$ and $|A|$ by standard saturation [BEM97, AEY01].)*

---

### Step 4: Exact Equivalence (`IFF`)

**Claim.** *$\mathcal{H}$ has a valid run from $(\langle \varepsilon \rangle, q_0, \nu_0)$ to $F$ (resp., $\mathrm{Term}_{\mathcal{H}}$) of duration $\le T$ iff there exists a canonical schedule $\sigma$ of length $M \le R(10|\mathcal{V}| + 1)$ such that both $\mathcal{L}(\sigma)$ is feasible and $\mathcal{P}(\sigma)$ has an accepting run.*

*Proof.*
($\Rightarrow$) Given a valid run in $\mathcal{H}$, Lemma 1 produces a block-partitioned run $\rho$ in $\mathcal{H}^{\mathrm{st}}$ ending in a non-stutter step into $F$ (resp., $\mathrm{Term}_{\mathcal{H}}$). Decomposing each block at its $\le 5|\mathcal{V}|$ boundary transitions yields a canonical schedule $\sigma$ of length $M \le R(10|\mathcal{V}| + 1)$. Summing the delays of $\rho$ by $(m, q)$ on each normal segment $m$ gives $T_{m, q} = \sum t_e > 0$ for $q \in S_m$ (and taking each boundary step's actual delay $t_m$ and boundary valuations $x_m$) satisfies every constraint of $\mathcal{L}(\sigma)$. Simultaneously, following the discrete steps and stack operations of $\rho$ yields an accepting run of $\mathcal{P}(\sigma)$ (with $V = S_m$ at the end of each normal segment $m$, exact `z` values by construction, and `last_was_stutter = 0` at the end).

($\Leftarrow$) Conversely, let $\sigma$ be a schedule with a feasible solution $(T_{m, q}, t_m, x_m)$ to $\mathcal{L}(\sigma)$ and an accepting run $\pi$ of $\mathcal{P}(\sigma)$. Construct a concrete timed run $\rho$ in $\mathcal{H}^{\mathrm{st}}$ following the exact discrete steps and stack trajectory of $\pi$:
- For each call or return step, set delay $t = 0$.
- For each boundary step $m$, set delay $t_m$ (which is $> 0$ iff $\mathrm{pos}_m = 1$, and $0$ otherwise).
- For each normal segment $m$ and each $q \in S_m$, let $k_{m, q}$ be the number of occurrences in $\pi$ during segment $m$ at location $q$ with $\mathrm{pos} = 1$. Because $\pi$ only leaves segment $m$ when $V = S_m$, we have **$k_{m, q} \ge 1$**. Assign delay $t_e := T_{m, q} / k_{m, q} > 0$ to each such occurrence, and delay $0$ to every $\mathrm{pos} = 0$ occurrence.

Verify all semantic conditions on $\rho$:
1. **Duration bounds:** The total delay in normal segment $m$ is $\sum_{q \in S_m} k_{m, q} \cdot (T_{m, q} / k_{m, q}) = \sum_{q \in S_m} T_{m, q}$. Hence every block $r$ has total duration $\le \delta$, and globally $\mathrm{Time}(\rho) \le T$.
2. **Call/return semantics:** Identical to $\pi$, with $t = 0$ and unchanged valuations (since $P(b) = \emptyset$).
3. **Invariants and guards for `fixed` variables:** Throughout any normal segment $m$, a variable $x$ with $\mu_m(x) = \mathrm{fixed}(\rho_x)$ is never reset, starts at $x_m \in \rho_x$, moves monotonically (as $F(q)(x) \ge 0$ and $t_e \ge 0$), and ends at $x_m + \sum_{q \in S_m} F(q)(x) T_{m, q} = x_{m+1} \in \rho_x$ (remaining identically at $a$ when $\rho_x = [a, a]$ since $F(q)(x) = 0$ for all $q \in S_m$). Thus every intermediate value lies in $[x_m, x_{m+1}] \subseteq \rho_x$, so every invariant and guard atom on $x$ matches its constant truth value on $\rho_x$ checked by $\mathcal{P}(\sigma)$. On every boundary segment $m$, the step uses the exact delay $t_m$ and exact LP valuations $x_m, x_m^{\mathrm{mid}}, x_{m+1}$, satisfying $\mathrm{inv}(q_m)$ on $[x_m, x_m^{\mathrm{mid}}]$ (by convexity), $E(q_m, a_m)$ at $x_m^{\mathrm{mid}}$, and $\mathrm{inv}(q'_m)$ at $x_{m+1}$.
4. **Invariants and guards for `reset_active` variables:** Every `reset_active` phase of $x$ begins inside some block $r$ with $x = 0$ (immediately after a reset boundary step) and ends at a reset boundary step within the **same** block $r$. Since the entire block $r$ has duration $\le \delta$, between any two consecutive resets of $x$ (and at every instant during time passage in between), $0 \le x \le r_{\max} \cdot \delta \le \frac{1}{2} < 1$. Moreover, because every $\mathrm{pos} = 1$ step receives strictly positive delay ($T_{m,q}/k_{m,q} > 0$ or $t_m > 0$) and every $\mathrm{pos} = 0$ step receives delay $0$, the exact condition $x = 0$ holds at every pre-delay, post-delay, and post-reset point iff the bit $z_x$ tracked by $\mathcal{P}(\sigma)$ is $\mathsf{true}$. Hence every invariant and guard atom on $x$ is satisfied via $\mathrm{sat}_0(z_x, \cdot)$ (and by convexity of rectangular constraints, $\mathrm{inv}(q)$ holds throughout each delay interval $[0, t_e]$).
5. **Acceptance:** $\rho$ ends at $q_f \in F$ (resp., $q_f \in \mathrm{Ex}$ with empty stack) after a non-stutter step. Applying Lemma 1 ($\Leftarrow$) removes all $\mathrm{stutter}$ steps and yields a valid run of $\mathcal{H}$ of duration $\le T$. $\square$

---

### Complexity

With $T, r_{\max}, c_{\max}, \nu_0$ encoded in binary (total input bit-length $n$), we have $R = \max(1, 2 T r_{\max}) = 2^{O(n)}$, so $M \le R(10|\mathcal{V}| + 1) = 2^{O(n)}$. A candidate schedule $\sigma$ has bit-length $O(M \cdot (|Q| + |\mathcal{V}| \cdot n + |A|)) = 2^{O(n)}$ and can be guessed in $\mathsf{NEXPTIME}$. Given $\sigma$, the strict LP $\mathcal{L}(\sigma)$ has $O(M(|Q| + |\mathcal{V}|)) = 2^{O(n)}$ variables/constraints with $O(n)$-bit rational coefficients (solvable in time $2^{O(n)}$), and the PDA $\mathcal{P}(\sigma)$ has $O(|Q| \cdot M \cdot 3^{|\mathcal{V}|} \cdot 2^{|Q|}) = 2^{O(n)}$ states with stack alphabet $B$ (emptiness checkable in time $2^{O(n)}$). Thus both time-bounded reachability and time-bounded termination for unbounded-context pass-by-reference RHAs are decidable in **$\mathsf{NEXPTIME}$**.

---

## Exact Verification Summary

[`verify.py`](file:///Users/kolin/Documents/open-math/targets/krishna-1406.7289-rha-ref-tb-reach/verify.py) implements in pure integer/`Fraction` arithmetic (AST-verified zero floats, zero `float()`, zero `/`):
- an independent exact `check_run` semantics verifier,
- an exact rational strict-LP solver (equality substitution + Fourier–Motzkin elimination over `<` and `<=` with self-checking),
- the canonical run decomposition `decompose_run` (checking $\le 5|\mathcal{V}|$ boundaries per block and `reset_active` invariants),
- the schedule LP builder `check_schedule_lp`, and
- the annotated PDA search and exact `Fraction` witness reconstructor `_pda_search_and_reconstruct`.

All 6 checks pass (including the paper's `fig:ref-no-cnt-app` at depth 5 and depth 10, a 2-variable non-unit-rate `{0,1,2}` recursive `reset_active` test, the hostile-referee `reset_active` cannot hit `x = 1` check, stutter-splitting across 4 blocks with `x = 2`, strict-LP/singleton-rate rejection checks, and infeasibility checks for tight `T`).

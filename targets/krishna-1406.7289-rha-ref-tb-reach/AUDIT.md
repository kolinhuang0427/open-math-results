# Independent Blind Pro Audit — `krishna-1406.7289-rha-ref-tb-reach`

- **Auditor:** `audit-1` (blind Pro audit; `notes/` and prior author posts unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/krishna-1406.7289-rha-ref-tb-reach/verify.py`

## Audited Artifacts & Verified SHA-256 Digests

| Artifact | SHA-256 (full) | Short |
|---|---|---|
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/krishna-1406.7289-rha-ref-tb-reach/TARGET.md) | `32a63ff7a382e4b04eb8d75cac5e3db2098eafb30e6b31ced81be8df67a93253` | `32a63ff7` |
| [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/krishna-1406.7289-rha-ref-tb-reach/PROOF.md) | `5bc4a02fe7c18fa046e2d680fba6f5a08dcff18e74cb7d707898fc537584efd2` | `5bc4a02f` |
| [`verify.py`](file:///Users/kolin/Documents/open-math/targets/krishna-1406.7289-rha-ref-tb-reach/verify.py) | `a2cda2d8aacd6e0ef6de0372844061e0064bbb1d8d86075b0716cd24542ba6f5` | `a2cda2d8` |
| `tools/.arxiv_cache/eprint/1406.7289.src` | `c997e5265cbbbc127ee1143bb59fe394a804b40781b55e4c21e292e8d454c665` | `c997e526` |

## 1. Primary-Source Fidelity Check

Unpacked `tools/.arxiv_cache/eprint/1406.7289.src` (S. N. Krishna, L. Manasa, A. Trivedi, *On The Reachability Problem for Recursive Hybrid Automata with One and Two Players*, `arXiv:1406.7289`) and inspected `main.tex`, `abstract.tex`, `introduction.tex`, `prelims.tex`, `definitions.tex`, `dec-rha-ref-full-main.tex`, `dec-rha-ref.tex`, `dec-ref-full-app.tex`, `fif_ref-app.tex`, and `fig_ref-no-cnt_new.tex`.

- **Verbatim conjecture match:** `dec-rha-ref-full-main.tex:238–239` (and `dec-rha-ref.tex:85–86`) states:
  > *"Our context-sensitive contraction studied earlier does not alter the contexts and hence does not readily extend to this class of RHA. We conjecture this to be decidable with a double layered contraction - one altering the contexts and the other altering the valuations (as seen in \cite{BG13})."*
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Exact model & problem fidelity (`definitions.tex:1–198`):**
  - Rectangular constraints $\mathrm{rect}(\mathcal{V})$: finite conjunctions of $x \bowtie k$ ($k \in \mathbb{Z}$, $\bowtie \in \{<,\le,=,\ge,>\}$) plus $\top, \bot$ (`definitions.tex:17–27`).
  - Components $\mathcal{H}_i = (N_i, \mathrm{En}_i, \mathrm{Ex}_i, B_i, Y_i, A_i, \delta_i, P_i, \mathrm{inv}_i, E_i, J_i, F_i)$ with disjoint entry/exit nodes, call/return ports, no outgoing edges from call ports or exit nodes, pass-by-reference-only $P_i(b) = \emptyset$, resets to $\mathbf{0}$ ($J_i : A_i \to 2^{\mathcal{V}}$), and **non-negative integer** flow rates $F_i : Q_i \to \mathbb{N}^{|\mathcal{V}|}$ (`definitions.tex:28–72`).
  - Operational semantics (`definitions.tex:129–171`): $\nu \in \mathrm{inv}(q)$ at all visited states; $t = 0$ at call ports (push box, jump to entry, preserve $\nu$) and exit nodes (pop box, jump to return port, preserve $\nu$ when $P(b) = \emptyset$); nondeterministic $q' \in \delta(q, a)$ on normal/entry/return locations with $\nu + F(q)\cdot t' \in \mathrm{inv}(q)$ for all $t' \in [0, t]$, guard $E(q, a)$ at $\nu + F(q)\cdot t$, and reset $[J(a) := \mathbf{0}]$.
  - Time-bounded reachability ($\mathrm{Time}(\rho) \le T$, $T \in \mathbb{N}$, arbitrary final stack) and time-bounded termination (empty final stack, $q_f \in \mathrm{Ex}$) (`definitions.tex:173–198`) are both settled in full generality without any restriction on stack depth, $|\mathcal{V}|$, $|Q|$, $|B|$, or rates in $\mathbb{N}$.

## 2. Independent Line-by-Line Mathematical Audit of `PROOF.md`

- **Preliminaries & trivial cases (`PROOF.md:22–55`):**
  - Initial invariant check ($\nu_0 \notin \mathrm{inv}(q_0) \implies$ NO) and zero-step check ($q_0 \in F$, or $q_0 \in \mathrm{Ex}$ for termination $\implies$ YES) are exact.
  - Zero-rate case ($r_{\max} = 0$, including $\mathcal{V} = \emptyset$): time elapse leaves valuations constant, so every variable is either $\nu_0(x)$ (never reset) or $0$ (reset at least once). Tracking the reset subset $U \subseteq \mathcal{V}$ gives an exact finite-state RSM of size $O(|Q| \cdot 2^{|\mathcal{V}|})$ whose reachability/termination is decidable in $\mathrm{poly}(|Q|\cdot 2^{|\mathcal{V}|}\cdot |A|\cdot n) \subseteq \mathsf{EXPTIME} \subseteq \mathsf{NEXPTIME}$.
  - Block sizing for $r_{\max} \ge 1$: $\delta = 0, R = 1$ if $T = 0$; $\delta = 1/(2 r_{\max}), R = 2 T r_{\max}$ if $T \ge 1$, giving $R\delta = T$ in both cases. Regions $\mathcal{R}$ partitioned at integers in $[c_{\min}, c_{\max}]$ (containing $0$, all guard/invariant constants, and $\lfloor \nu_0(x)\rfloor, \lceil \nu_0(x)\rceil$) make every atom $x \bowtie k$ constant on each region and determined solely by $z_x \equiv (x = 0)$ on $[0, 1)$.
- **Step 1 — Lemma 1, Stutter Equivalence (`PROOF.md:57–68`):**
  - ($\Rightarrow$) Truncating a reachability run at first arrival in $F$ ensures no positive-delay step leaves $\mathrm{Call} \cup \mathrm{Ex} \cup F$ (and for termination, $\mathrm{Ex}$ always has $t = 0$). Cutting delay intervals strictly inside $(s, s+t)$ at multiples $j\delta$ ($1 \le j \le R-1$) inserts strictly positive-delay `stutter` loops while keeping the final step non-stutter and bounding each of the $R$ blocks by $\delta$. Handles $T = 0$ cleanly (zero cuts, one block of duration $0$).
  - ($\Leftarrow$) Merging each maximal sequence of `stutter` steps with the immediately following non-stutter step (guaranteed to exist by condition (i) and to be a normal action from the same $q \notin \mathrm{Call} \cup \mathrm{Ex}$) preserves invariants on $[0, \sum t_\ell]$, final guard/resets, stack trajectory, and total duration. Sound.
- **Step 2 — Canonical Segment Schedules (`PROOF.md:71–101`):**
  - Within any block $r$ of duration $\le \delta \le 1/(2 r_{\max})$, between resets each variable increases monotonically by $\le 1/2 < 1$, so it intersects at most one integer and visits at most $3$ regions ($\le 2$ region-change transitions before $e_{\mathrm{first}}(r, x)$).
  - If $x$ is reset at least once in block $r$: $e_{\mathrm{first}}(r, x)$ and $e_{\mathrm{last}}(r, x)$ contribute $\le 2$ boundary steps (or $1$ if equal); strictly between them $x \in [0, 1/2] \subset [0, 1)$ is tracked exactly in `reset_active` mode by the zero-status bit $z_x$; after $e_{\mathrm{last}}(r, x)$, $x$ starts at $0$ and increases by $\le 1/2$, visiting at most $2$ regions ($\le 1$ region-change transition).
  - Hence $\le 5|\mathcal{V}|$ boundary transitions and $\le 5|\mathcal{V}| + 1$ normal segments per block, giving $M \le R(10|\mathcal{V}| + 1)$. Call/return steps have $t = 0$ and empty resets, so they stay in normal segments. Sound.
- **Step 3 — Strict Rational LP $\mathcal{L}(\sigma)$ & Finite-State PDA $\mathcal{P}(\sigma)$ (`PROOF.md:103–141`):**
  - $\mathcal{L}(\sigma)$ correctly encodes $x_0 = \nu_0(x)$, strict positivity $T_{m, q} > 0$ and $t_m > 0$ (when $\mathrm{pos}_m = 1$) vs. $t_m = 0$ (when $\mathrm{pos}_m = 0$), per-block duration $\le \delta$ and global duration $\le T$, singleton rate-zero checks ($F(q)(x) = 0$ for $q \in S_m$ when $\rho_x = [a, a]$), exact normal-segment increments $x_{m+1} = x_m + \sum_{q \in S_m} F(q)(x) T_{m, q}$ with $x_m, x_{m+1} \in \rho_x$, and exact boundary numeric + deterministic `reset_active` updates (requiring $x \in J_m$ both to enter `reset_active` with $z = \mathsf{true}$ and to exit `reset_active` into $\mathrm{fixed}([0, 0])$ with $x_{m+1} = 0$, and keeping all variables `fixed` at $m=0$, $m=M$, and every block boundary).
  - Feasibility of the strict rational LP reduces faithfully to $\max \{\epsilon : \mathbf{E} u = \mathbf{f},\ \mathbf{A} u \le \mathbf{b},\ \mathbf{C} u + \epsilon \mathbf{1} \le \mathbf{d},\ 0 \le \epsilon \le 1\} > 0$, decidable in polynomial time in bit-size.
  - $\mathcal{P}(\sigma)$ tracks $(q, m, z, V, \mathrm{last\_was\_stutter})$ over stack alphabet $B$, enforces $V = S_m$ before advancing past normal segment $m$, checks invariants on entry/return/pre-delay/post-delay/post-reset, prohibits resetting `fixed` variables in normal segments, enforces exact `z` agreement at boundary segments, and enforces `last_was_stutter = 0` (plus empty stack and $q \in \mathrm{Ex}$ for termination) at acceptance. Standard pushdown saturation checks emptiness in polynomial time in $|\mathcal{P}(\sigma)|$.
- **Step 4 — Exact Equivalence (`IFF`) & Complexity (`PROOF.md:143–175`):**
  - ($\Rightarrow$) Direct aggregation $T_{m, q} = \sum t_e > 0$ on normal segments and exact boundary values satisfy $\mathcal{L}(\sigma)$, while the discrete/stack projection is accepted by $\mathcal{P}(\sigma)$.
  - ($\Leftarrow$) Crucially, because $P(b) = \emptyset$ (pass-by-reference only), stack pushes/pops never save or restore valuations. Dividing $T_{m, q}$ uniformly across the $k_{m, q} \ge 1$ visits to $(m, q, \mathrm{pos}=1)$ (guaranteed by $V = S_m$) makes each normal segment's total increment on every `fixed` variable equal $\sum_{q \in S_m} F(q)(x) T_{m, q} = x_{m+1} - x_m$, with monotonicity ($F \ge 0$) keeping all intermediate values in $[x_m, x_{m+1}] \subseteq \rho_x$. Every `reset_active` phase starts and ends at reset boundary steps inside a single block of total duration $\le \delta$, keeping $x \in [0, 1/2] \subset [0, 1)$ throughout and matching $x = 0 \iff z_x = \mathsf{true}$ identically. Lemma 1 ($\Leftarrow$) merges all stutters into a valid run of $\mathcal{H}$ of duration $\le T$.
  - Complexity: With binary-encoded $T, r_{\max}, c_{\max}, c_{\min}, \nu_0$ (total input length $n$), $R = 2^{O(n)}$, $M = 2^{O(n)}$, $|\sigma| = 2^{O(n)}$, $\mathcal{L}(\sigma)$ has $2^{O(n)}$ variables/constraints with $O(n)$-bit coefficients (solvable in $2^{O(n)}$), and $|\mathcal{P}(\sigma)| = O(|Q| \cdot M \cdot 3^{|\mathcal{V}|} \cdot 2^{|Q|}) = 2^{O(n)}$ (emptiness in $2^{O(n)}$). Thus both problems lie in $\mathsf{NEXPTIME}$.

## 3. Exact Verification & Clean-Room Stress Tests

- **Verbatim execution of `verify.py` (exit `0`):**
  ```text
  PASS: krishna-1406.7289-rha-ref-tb-reach (6/6 exact checks: paper fig depth-5, 2-var rates {0,1,2} reset_active, hostile-referee reset_active!=1, stutter-split x=2, strict LP + singleton rate, deep-stack depth-10 round-trip; AST pure, zero floats)
  ```
- **Independent AST audit of `verify.py`:** `11920` AST nodes, `37` assertions, imports `['__future__', 'ast', 'dataclasses', 'fractions', 'math', 'pathlib', 'typing']`, zero float/complex literals, zero `float()`/`complex()` calls (only `isinstance(node.value, (float, complex))` inside `assert_ast_pure` at L1058), zero `/`, `//`, or `**`.
- **Clean-room adversarial tests (`cleanroom_audit.py` in scratch, all passed):**
  1. Negative fractional initial valuation ($\nu_0(x) = -5/3$, rate $2$) with multi-reset round-trip (`decompose_run` $\to$ `check_schedule_lp` $\to$ `_pda_search_and_reconstruct` $\to$ `check_run`).
  2. $T = 0$ with $r_{\max} = 3$ and three consecutive resets inside block $0$.
  3. $c_{\min} = c_{\max} = 0$ with post-last-reset region jump $[0, 0] \to (0, +\infty)$.
  4. Initial location $q_0 \in \mathrm{Call}$ with non-empty-stack reachability (depth $2$) distinguished from empty-stack termination.
  5. Single reset ($e_{\mathrm{first}} = e_{\mathrm{last}}$ for $x$) coexisting with 3-reset `reset_active` ($y$) and maximal region transitions in one block.
  6. Hostile malformed-schedule probe on `verify.py`'s `check_schedule_lp` (logged under Nit `N4` below).
  7. From-scratch exact pushdown summary-edge saturation (unbounded-stack `pre*`/`post*` tabulation, no BFS bound) on `fig:ref-no-cnt-app`, confirming exact empty-stack acceptance (`23` summary edges, `1` terminal state).

## 4. Defects, Nits, and Residuals

### Blocking Defects
- **None (0 blocking defects).**

### Minor Non-Blocking Nits
- **N1 (`PROOF.md:103, 108`):** Adjacent-segment mode continuity ($\mu_{m-1}^{\mathrm{post}} = \mu_m^{\mathrm{pre}}$, with $\mu_m^{\mathrm{pre}} = \mu_m^{\mathrm{post}} = \mu_m$ on normal segments) and monotonicity $r(m-1) \le r(m)$ are implicit in "each variable $x \in \mathcal{V}$ that is $\mathrm{fixed}(\cdot)$ at boundary $m$" (L108) and enforced by $z_x = \bot$ vs. $\{\mathsf{true}, \mathsf{false}\}$ in $\mathcal{P}(\sigma)$ (L129–136); stating them explicitly as syntactic schedule constraints in Step 3 would tighten the presentation.
- **N2 (`PROOF.md:78`):** The parenthetical "($[0, 0]$ and $(0, 1)$)" for the post-$e_{\mathrm{last}}(r, x)$ region assumes $c_{\max} \ge 1$; when $c_{\max} = 0$, the second region in $\mathcal{R}$ is $(0, +\infty)$, preserving the $\le 2$ regions / $\le 1$ boundary-transition bound identically.
- **N3 (`PROOF.md:49, 133`):** `definitions.tex:25–27` includes $\bot \in \mathrm{rect}(\mathcal{V})$ (trivially constant false on every region/valuation, equivalent to $x < 0 \wedge x > 0$ for $|\mathcal{V}| \ge 1$ and dropped in the $r_{\max} = 0$ RSM when $\mathcal{V} = \emptyset$); also L133 writes "verify $\mathrm{inv}(q)$ at $z$ and $z^{\mathrm{mid}}$" as shorthand for $(\mu_m, z)$ and $(\mu_m, z^{\mathrm{mid}})$ (explicit at L134 and `verify.py:797`).
- **N4 (`verify.py:514–690, 715–725`):** Companion verifier `check_schedule_lp` assumes well-formed input schedules (as produced by `decompose_run` and all 6 tests) and does not explicitly reject malformed hand-crafted schedules where `reset_active` crosses a block boundary or jumps directly from `fixed` without a reset (probed in clean-room test 6); `_pda_search_and_reconstruct` also contains dead helper `init_z` (L722–725), uses bounded BFS (`max_expansions=50000`, candidly noted in its docstring) rather than general saturation, and lacks a trailing newline.
- **N5 (`TARGET.md:15`):** Cites `definitions.tex:1-180`, whereas time-bounded reachability/termination definitions extend to `definitions.tex:198`.

### Residuals & Caveats
- **R1 (Computable initial valuation):** `definitions.tex:189` quantifies over $\nu \in \mathcal{V}$ ($\mathbb{R}^{|\mathcal{V}|}$); `PROOF.md` settles the decision problem for rational initial valuations $\nu_0 \in \mathbb{Q}^{|\mathcal{V}|}$ (standard computability convention).
- **R2 (Proof technique):** `dec-rha-ref-full-main.tex:239` conjectured decidability "with a double layered contraction"; `PROOF.md` settles decidability affirmatively (in $\mathsf{NEXPTIME}$) directly via strict rational LP + finite-state PDA emptiness without constructing a double-layered contraction.
- **R3 (External literature / Gate 3 novelty):** Blind Pro audit verified mathematical validity and primary-source fidelity; external post-2014 literature novelty rests on Gate 2 / Gate 3 watcher verification.

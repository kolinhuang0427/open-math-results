# Proof: State Reachability Is Undecidable for 3-Counter Bounded Purely Dense-Choice $k$-DCM

We resolve cell `(3, 2)` (`purely dense-choice`, `3` counters, `bounded k-DCM`) of the classification chart in Bouchy, Finkel, and San Pietro, *Dense-choice Counter Machines revisited*, *EPTCS* **10**, 2009, pp. 3–22 (`doi:10.4204/EPTCS.10.1`, `arXiv:0911.3405v1`, `decid.tex:40–65`).

---

## 1. Exact Definitions from `0911.3405v1`

We quote the exact definitions against which we prove the theorem:

1. **Alphabet and transitions (`defs.tex:122–156`):**
   A DCM with $n > 0$ counters is $\mathcal{M} = \langle S, T \rangle$ with finite control states $S$ (including a final state $s_{\mathrm{fin}} \in S$ and initial valuation $\mathbf{0} \in \mathbb{R}_+^n$ per `defs.tex:23`), transitions $T \subseteq S \times \Sigma \times S$, and
   $$
   \Sigma = (G \times \mathbb{Z} \times A)^n, \qquad A = \{1, \Delta\}.
   $$
   Configurations are $C = S \times \mathbb{R}_+^n$. A transition $(s, (\mathbf{g}, \boldsymbol{\lambda}, \mathbf{a}), s') \in T$ fires from $(s, \mathbf{x})$ to $(s', \mathbf{x}')$ iff there exists $\delta \in \mathbb{R}$ such that
   $$
   0 < \delta < 1 \;\land\; \mathbf{x} \models \mathbf{g} \;\land\; \mathbf{x}' = \mathbf{x} + \boldsymbol{\lambda} \mathbf{u},
   $$
   where $u_i = \delta$ if $a_i = \Delta$ and $u_i = 1$ if $a_i = 1$. Notice that $\boldsymbol{\lambda} \in \mathbb{Z}^n$ allows arbitrary fixed integer factors (explicitly illustrated at `defs.tex:131–132` with `x > 0 ∧ x := x + 3δ`), and a single $\delta \in (0, 1)$ is shared across all counters with $a_i = \Delta$ on a given transition.

2. **$k$-DCM (`defs.tex:276`):**
   With $G'_k = \{(x = i), (x < i), (x > i), \mathit{true}\}_{i \in [0, k]}$, a $k$-DCM has guards in $(G'_k)^n$. For $k = 1$, $G'_1$ contains $(x=0), (x>0), (x=1), (x<1), (x>1), \mathit{true}$.

3. **Purely dense-choice (`defs.tex:394–397`):**
   Counter $x_i$ is *purely dense-choice* iff $a_i = \Delta$ in every transition. $\mathcal{M}$ is a *purely-DCM* iff every counter is purely dense-choice.

4. **$b$-boundedness (`decid.tex:71–78`):**
   Counter $x$ is *$b$-bounded* ($b \ge 0$) if $x \le b$ along every run of $\mathcal{M}$. Moreover, *"if a machine $\mathcal{M}$ has a $b$-bounded $b$-testable dense-choice counter $x$, then one can assume that $\mathcal{M}$ must crash not only when trying to decrement $x$ below $0$, but also when trying to set $x > b$."*

5. **Acceptance (`defs.tex:161–164`):**
   A run is accepting iff it goes from $(s_{\mathrm{init}}, \mathbf{0})$ to $(s_{\mathrm{fin}}, \mathbf{x}')$ for some $\mathbf{x}' \in \mathbb{R}_+^n$.

**Scope remark.** Our construction uses integer factors $\lambda_i \in \{-2, -1, 0, +1, +2\} \subset \mathbb{Z}$ (permitted by `defs.tex:126, 131–132, 149`). It does not claim undecidability if $\boldsymbol{\lambda}$ is restricted to $\{-1, 0, +1\}$, nor does it resolve the other six `?` entries of the chart at `decid.tex:48–61`.

---

## 2. Main Theorem

**Theorem.** *The control-state reachability problem is undecidable for `2`-bounded `1`-testable purely-DCM with `3` counters (and, under the crash-on-$>b$ convention of `decid.tex:76–78`, for `1`-bounded `1`-testable purely-DCM with `3` counters). Consequently, entry `(3, 2)` (`purely dense-choice`, `3` counters, `bounded k-DCM`) of the chart in `decid.tex:40–61` is **`U`** (undecidable).*

### Proof

We reduce the halting (control-state reachability) problem for 2-counter Minsky machines (undecidable by Minsky 1967, cited as `\cite{Minsky67}` in `0911.3405v1`).

Let $\mathcal{N}$ be a 2-counter Minsky machine with finite state set $Q$, initial state $q_0 \in Q$, halting/accepting state $q_{\mathrm{acc}} \in Q$ (with no outgoing transitions), and counters $a, b \in \mathbb{N}$ initialized to $(0, 0)$. Without loss of generality, every state $q \in Q \setminus \{q_{\mathrm{acc}}\}$ has one or more instructions of the following forms:
- `INC(a, q')`: $a \leftarrow a + 1$, move to $q'$;
- `INC(b, q')`: $b \leftarrow b + 1$, move to $q'$;
- `JZDEC(a, q_z, q_p)`: if $a = 0$, move to $q_z$; else $a \leftarrow a - 1$ and move to $q_p$;
- `JZDEC(b, q_z, q_p)`: if $b = 0$, move to $q_z$; else $b \leftarrow b - 1$ and move to $q_p$.

(Equivalently, $\mathcal{N}$ may even be nondeterministic; our reduction preserves reachability verbatim.)

We construct a 3-counter purely-DCM $\mathcal{M}_{\mathcal{N}} = \langle S, T \rangle$ with counters $(x, y, z)$, initial state $s_{\mathrm{init}} \notin Q$, final state $s_{\mathrm{fin}} = q_{\mathrm{acc}}$, and action vector $\mathbf{a} = (\Delta, \Delta, \Delta)$ on **every** transition. Every guard lies in $(G'_1)^3$, and every factor vector lies in $\{-2, -1, 0, +1, +2\}^3$.

#### Encoding

A Minsky configuration $(q, a, b) \in Q \times \mathbb{N}^2$ is encoded by the DCM configuration
$$
\bigl(q,\; (2^{-a},\; 2^{-b},\; 0)\bigr) \in Q \times (0, 1]^2 \times \{0\}.
$$

#### Transitions

All transitions have $\mathbf{a} = (\Delta, \Delta, \Delta)$. We write each transition as $(s, \mathbf{g}, \boldsymbol{\lambda}, s')$.

1. **Initialization** (from $s_{\mathrm{init}}$ to $q_0$):
   - $(s_{\mathrm{init}},\; (x<1,\, y<1,\, z=0),\; (+1, +1, 0),\; s_{\mathrm{init}})$
   - $(s_{\mathrm{init}},\; (x=1,\, y=1,\, z=0),\; (0, 0, 0),\; q_0)$

2. **Increment $a$** — for each transition $\tau = (q, \mathrm{INC}(a, q'))$, introduce fresh states $q_{\tau,1}, q_{\tau,2}$:
   - $(q,\; (\mathit{true},\, \mathit{true},\, \mathit{true}),\; (0, 0, 0),\; q_{\tau,1})$
   - $(q_{\tau,1},\; (x>0,\, \mathit{true},\, \mathit{true}),\; (-2, 0, +1),\; q_{\tau,1})$
   - $(q_{\tau,1},\; (x=0,\, \mathit{true},\, \mathit{true}),\; (0, 0, 0),\; q_{\tau,2})$
   - $(q_{\tau,2},\; (\mathit{true},\, \mathit{true},\, z>0),\; (+1, 0, -1),\; q_{\tau,2})$
   - $(q_{\tau,2},\; (\mathit{true},\, \mathit{true},\, z=0),\; (0, 0, 0),\; q')$

3. **Zero-test / decrement $a$** — for each transition $\tau = (q, \mathrm{JZDEC}(a, q_z, q_p))$, introduce fresh states $q_{\tau,1}, q_{\tau,2}$:
   - Zero branch: $(q,\; (x=1,\, \mathit{true},\, \mathit{true}),\; (0, 0, 0),\; q_z)$
   - Positive branch: $(q,\; (x<1,\, \mathit{true},\, \mathit{true}),\; (0, 0, 0),\; q_{\tau,1})$
   - $(q_{\tau,1},\; (x>0,\, \mathit{true},\, \mathit{true}),\; (-1, 0, +2),\; q_{\tau,1})$
   - $(q_{\tau,1},\; (x=0,\, \mathit{true},\, \mathit{true}),\; (0, 0, 0),\; q_{\tau,2})$
   - $(q_{\tau,2},\; (\mathit{true},\, \mathit{true},\, z>0),\; (+1, 0, -1),\; q_{\tau,2})$
   - $(q_{\tau,2},\; (\mathit{true},\, \mathit{true},\, z=0),\; (0, 0, 0),\; q_p)$

4. **Increment $b$ and zero-test / decrement $b$:** Identical to (2) and (3), swapping the first and second coordinates ($x \leftrightarrow y$).

---

### Verification of All Four Required Properties

#### (A) Purely dense-choice and `1`-testability
By construction, $a_1 = a_2 = a_3 = \Delta$ on every transition, so $\mathcal{M}_{\mathcal{N}}$ is a purely-DCM (`defs.tex:395`). Every guard component belongs to $\{(x=0), (x>0), (x=1), (x<1), \mathit{true}\} \subseteq G'_1$ (`defs.tex:276`), so $\mathcal{M}_{\mathcal{N}}$ is a `1`-DCM.

#### (B) Soundness and `2`-boundedness (in fact `1`-boundedness on all non-`init` states)
We prove by induction on the number of completed macro-steps from $(s_{\mathrm{init}}, (0, 0, 0))$ that:
- Every configuration reached at a state $q \in Q$ has the exact form $(q, (2^{-a}, 2^{-b}, 0))$ for some $(q, a, b)$ reachable in $\mathcal{N}$ from $(q_0, 0, 0)$.
- Every counter value along every run (accepting or not) satisfies $0 \le x, y, z < 2$ (and $0 \le x, y, z \le 1$ outside $s_{\mathrm{init}}$).

**Base case (`init`).** Starting from $(s_{\mathrm{init}}, (0, 0, 0))$, each self-loop transition adds the same $\delta \in (0, 1)$ to both $x$ and $y$ and $0$ to $z$, preserving $x = y$ and $z = 0$. Since the guard enforces $x < 1, y < 1$ and $\delta < 1$, the resulting values satisfy $0 \le x' = y' < 2$ and $z' = 0$. (If $x' \in (1, 2)$, no transition from $s_{\mathrm{init}}$ is enabled, so the run terminates without accepting and without exceeding $2$. Under the crash-on-$>1$ rule of `decid.tex:76–78`, any step with $x' > 1$ crashes immediately, so $x, y, z \le 1$ holds throughout.) Exit to $q_0$ requires $x = y = 1$ and $z = 0$, yielding $(q_0, (2^{-0}, 2^{-0}, 0))$.

**Inductive step.** Assume we are at $(q, (2^{-a}, 2^{-b}, 0))$ where $(q, a, b)$ is reachable in $\mathcal{N}$:

- **Gadget `INC(a, q')`:**
  - At $q_{\tau,1}$, the initial values satisfy $x = 2^{-a}$, $y = 2^{-b}$, $z = 0$. Each self-loop subtracts $2\delta$ from $x$ and adds $\delta$ to $z$ (with $y$ unchanged), preserving the exact linear invariant $x + 2z = 2^{-a}$ and $y = 2^{-b}$. Because configurations lie in $\mathbb{R}_+^3$, we have $x \ge 0$ and $z \ge 0$, hence $0 \le x \le 2^{-a} \le 1$ and $0 \le z \le 2^{-(a+1)} \le 1/2 < 1$ on *every* iteration (regardless of the number of iterations or real values of $\delta$). Exit to $q_{\tau,2}$ requires $x = 0$, which forces $z = 2^{-(a+1)}$ uniquely.
  - At $q_{\tau,2}$, each self-loop adds $\delta$ to $x$ and subtracts $\delta$ from $z$, preserving $x + z = 2^{-(a+1)}$ and $y = 2^{-b}$. Non-negativity forces $0 \le x, z \le 2^{-(a+1)} \le 1/2 < 1$ on every iteration. Exit to $q'$ requires $z = 0$, which forces $(x, y, z) = (2^{-(a+1)}, 2^{-b}, 0)$ uniquely. This matches $(q', a+1, b)$.

- **Gadget `JZDEC(a, q_z, q_p)`:**
  - The zero-branch guard $x = 1$ holds iff $2^{-a} = 1$, i.e., $a = 0$. Taking it leaves $(x, y, z) = (2^{-0}, 2^{-b}, 0)$ and enters $q_z$, matching $(q_z, 0, b)$.
  - The positive-branch guard $x < 1$ holds iff $2^{-a} < 1$, i.e., $a \ge 1$. Hence $2^{-a} \le 1/2$ and $2^{-(a-1)} \le 1$.
  - At $q_{\tau,1}$, each self-loop subtracts $\delta$ from $x$ and adds $2\delta$ to $z$, preserving $2x + z = 2 \cdot 2^{-a} = 2^{-(a-1)} \le 1$ and $y = 2^{-b}$. Non-negativity ($x \ge 0, z \ge 0$) forces $0 \le x \le 2^{-a} \le 1/2$ and $0 \le z \le 2^{-(a-1)} \le 1$ on *every* iteration (so even without crash-on-$>1$, no counter can exceed $1$). Exit to $q_{\tau,2}$ requires $x = 0$, forcing $z = 2^{-(a-1)}$ uniquely.
  - At $q_{\tau,2}$, each self-loop adds $\delta$ to $x$ and subtracts $\delta$ from $z$, preserving $x + z = 2^{-(a-1)} \le 1$ and $y = 2^{-b}$. Non-negativity forces $0 \le x, z \le 1$ on every iteration. Exit to $q_p$ requires $z = 0$, forcing $(x, y, z) = (2^{-(a-1)}, 2^{-b}, 0)$ uniquely. This matches $(q_p, a-1, b)$.

- **Gadgets for $b$:** Identical with $x \leftrightarrow y$.

In particular, if $\mathcal{M}_{\mathcal{N}}$ reaches $s_{\mathrm{fin}} = q_{\mathrm{acc}}$, then $\mathcal{N}$ reaches $q_{\mathrm{acc}}$.

*(Note: even if the guard $x < 1$ were omitted from the positive branch of `JZDEC(a)`, entering $q_{\tau,1}$ with $x = 1$ forces $2x + z = 2$, so exiting at $x = 0$ would require $z = 2 > 1$, which is impossible under $1$-boundedness. Keeping $(x < 1) \in G'_1$ enforces this cleanly at the guard itself and guarantees $0 \le x, y, z \le 1$ outside $s_{\mathrm{init}}$ even without crash-on-$>1$.)*

#### (C) Completeness
Conversely, suppose $\mathcal{N}$ has a finite accepting run $(q_0, 0, 0) \to^* (q_{\mathrm{acc}}, a^*, b^*)$. We simulate it step by step in $\mathcal{M}_{\mathcal{N}}$ using explicit $\delta \in (0, 1)$ values:

1. **Initialization:** Fire the `init` self-loop **twice** with $\delta = 1/2 \in (0, 1)$:
   $(0, 0, 0) \to (1/2, 1/2, 0) \to (1, 1, 0)$, then exit to $(q_0, (1, 1, 0))$.
2. **`INC(a, q')` from $(q, (2^{-a}, 2^{-b}, 0))$ ($a \ge 0$, so $x = 2^{-a} \in (0, 1]$):**
   - Enter $q_{\tau,1}$ (`λ = 0`).
   - Fire the loop **once** with $\delta = x / 2 = 2^{-(a+1)} \in (0, 1/2] \subset (0, 1)$: yields $(0, 2^{-b}, 2^{-(a+1)})$.
   - Exit to $q_{\tau,2}$ (`x = 0`).
   - Fire the loop **once** with $\delta = 2^{-(a+1)} \in (0, 1/2] \subset (0, 1)$: yields $(2^{-(a+1)}, 2^{-b}, 0)$.
   - Exit to $q'$ (`z = 0`).
3. **`JZDEC(a, q_z, q_p)` from $(q, (2^{-a}, 2^{-b}, 0))$:**
   - If $a = 0$: $x = 1$, take the zero branch directly to $(q_z, (1, 2^{-b}, 0))$.
   - If $a \ge 1$: $x = 2^{-a} \in (0, 1/2]$, so $x < 1$. Enter $q_{\tau,1}$.
     - Fire Loop 1 **once** with $\delta = x = 2^{-a} \in (0, 1/2] \subset (0, 1)$: yields $(0, 2^{-b}, 2^{-(a-1)})$.
     - Exit to $q_{\tau,2}$ (`x = 0`).
     - Drain $z$ to $x$: if $a \ge 2$, fire Loop 2 **once** with $\delta = 2^{-(a-1)} \in (0, 1/2] \subset (0, 1)$; if $a = 1$ (so $z = 1$), fire Loop 2 **twice** with $\delta = 1/2 \in (0, 1)$: $(0, 2^{-b}, 1) \to (1/2, 2^{-b}, 1/2) \to (1, 2^{-b}, 0)$. (Note the strict open interval $0 < \delta < 1$ is respected in both cases!)
     - Exit to $q_p$ (`z = 0`).
4. **`INC(b)` and `JZDEC(b)`:** Symmetric with $x \leftrightarrow y$.

Every transition respects $0 < \delta < 1$, all guards in $(G'_1)^3$, and all counters stay in $[0, 1]$ (hence strictly $< 2$). When $\mathcal{N}$ reaches $q_{\mathrm{acc}}$, $\mathcal{M}_{\mathcal{N}}$ reaches $s_{\mathrm{fin}} = q_{\mathrm{acc}}$.

#### (D) Conclusion
The construction $\mathcal{N} \mapsto \mathcal{M}_{\mathcal{N}}$ is effective (linear size: $|S| \le |Q| + 2|\Delta_{\mathcal{N}}| + 1$, $|T| \le 6|\Delta_{\mathcal{N}}| + 2$). Therefore, $s_{\mathrm{fin}}$ is reachable in $\mathcal{M}_{\mathcal{N}}$ from $(s_{\mathrm{init}}, \mathbf{0})$ iff $q_{\mathrm{acc}}$ is reachable in $\mathcal{N}$ from $(q_0, 0, 0)$. Since the latter is undecidable for 2-counter Minsky machines, state reachability is undecidable for 3-counter `2`-bounded `1`-testable purely-DCM (and for `1`-bounded `1`-testable purely-DCM under `decid.tex:76–78`). This resolves entry `(3, 2)` of the chart in `decid.tex:40–61` as **`U`**. $\blacksquare$

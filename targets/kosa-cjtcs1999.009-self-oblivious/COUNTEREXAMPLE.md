# Self-Obliviousness Is Not Necessary to Optimize a Single Operation to Time 0

**Reference:** Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *CJTCS* **1999**, Article 9 (`doi:10.4086/cjtcs.1999.009`), §1.1 (lines 465–468), §3.3 (lines 2093–2102), and §6 Summary (lines 3837–3843).

## Main Theorem

In Kosa's §3 model (perfectly synchronized clocks, constant message delay $d \ge 1$, uncertainty $u = 0$), **self-obliviousness is not necessary** to optimize a single operation to worst-case completion time $0$ in a linearizable implementation.

Specifically, there exists a **4-state, deterministic, total, prefix-closed** abstract data type $T$ with generic operations $\mathrm{FOP}$ and $\mathrm{TOGGLE}$ such that:

1. $\mathrm{FOP}$ commutes with itself (in particular, immediately commutes with itself).
2. $\mathrm{FOP}$ is **not** self-oblivious.
3. For every finite nonempty set of processes $P = \{0, \dots, n-1\}$, every set of objects $\mathcal{O}$ of type $T$ (single or multiple objects), and every integer message delay $d \ge 1$ ($u = 0$, perfect clocks $C_p(t) = t$), there exists a **linearizable** MCS implementation $\Pi_2$ of $\mathcal{O}$ with
   $$|\mathrm{FOP}| = 0 \quad \text{and} \quad |\mathrm{TOGGLE}| = 2d.$$

This settles both formulations of the open question: a single operation that immediately commutes with itself but is not self-oblivious can have smallest worst-case completion time $0$ (matching the bounds $|\SELFOP| = 0$, $|\OP| = 2d$ of `Theorem \ref{selfopthm}`).

---

## 1. The 4-State Deterministic ADT $T$

Define a deterministic sequential state machine $T$ with:
- State set $Q = \{s_0, s_1, s_T, s_{\mathrm{dead}}\}$, initial state $s_0$.
- Two generic operations:
  - $\mathrm{FOP}$: two operation instances $\mathrm{fop}()(0)$ and $\mathrm{fop}()(1)$.
  - $\mathrm{TOGGLE}$: single operation instance $\mathrm{toggle}()()$.
- Complete deterministic transition function $\delta : Q \times \{\mathrm{fop}(), \mathrm{toggle}()\} \to \{0, 1, \mathrm{()}\} \times Q$:

| State | $\mathrm{fop}()$ | $\mathrm{toggle}()$ |
|---|---|---|
| $s_0$ | $(0,\ s_1)$ | $((),\ s_T)$ |
| $s_1$ | $(0,\ s_1)$ | $((),\ s_{\mathrm{dead}})$ |
| $s_T$ | $(0,\ s_T)$ | $((),\ s_T)$ |
| $s_{\mathrm{dead}}$ | $(1,\ s_{\mathrm{dead}})$ | $((),\ s_{\mathrm{dead}})$ |

A (finite or countably infinite, order type $\le \omega$) sequence of operations $\tau$ is **legal** for $T$ iff starting from $q_0 = s_0$, every operation matches the unique transition $\delta(q_{k-1}, \mathrm{call}(\op_k)) = (\mathrm{resp}(\op_k), q_k)$. Thus $T$ is deterministic, total, and prefix-closed.

### Verification of algebraic properties

1. **$\mathrm{FOP}$ commutes with itself (hence immediately commutes with itself):**
   Let $\alpha$ be any legal sequence ending in state $q \in Q$, and let $\op_1, \op_2$ be instances of $\mathrm{FOP}$ such that $\alpha \circ \op_1$ and $\alpha \circ \op_2$ are legal. Because $T$ is deterministic, $\op_1 = \op_2 = \mathrm{fop}()(r)$ where $r = 1$ if $q = s_{\mathrm{dead}}$ and $r = 0$ otherwise. From every $q \in Q$, applying $\mathrm{fop}()(r)$ yields a state $q' \in \{s_1, s_T, s_{\mathrm{dead}}\}$ that is a fixed point of $\mathrm{fop}()(r)$ (i.e., $\delta(q', \mathrm{fop}()) = (r, q')$). Thus $\alpha \circ \op_1 \circ \op_2 = \alpha \circ \op_2 \circ \op_1$ is legal (and trivially equivalent to itself). All four non-commutativity conditions of §3.1 fail.

2. **$\mathrm{FOP}$ is not self-oblivious:**
   Take $\alpha_1 = \varepsilon$, $\alpha_2 = \mathrm{toggle}()()$, $\alpha_k = \varepsilon$ for all $k \ge 3$, and $\fop^k = \mathrm{fop}()(0)$ for all $k \ge 1$. No $\alpha_i$ contains a $\mathrm{FOP}$ instance.
   - $\alpha_1 \circ \fop^1 = \mathrm{fop}()(0)$ is legal ($s_0 \to s_1$).
   - For every $k \ge 2$, $\alpha_1 \circ \cdots \circ \alpha_k \circ \fop^k = \mathrm{toggle}()() \circ \mathrm{fop}()(0)$ is legal ($s_0 \to s_T \to s_T$).
   Since $\mathrm{toggle}()$ has only one possible return value $()$, the unique return-value instantiation is $\alpha_i' = \alpha_i$ for all $i \ge 1$. However, $\alpha_1' \circ \fop^1 \circ \alpha_2' \circ \fop^2 = \mathrm{fop}()(0) \circ \mathrm{toggle}()() \circ \mathrm{fop}()(0)$ drives $s_0 \to s_1 \to s_{\mathrm{dead}}$, where the unique legal response to $\mathrm{fop}()$ is $1 \neq 0$. Thus $\alpha_1' \circ \fop^1 \circ \alpha_2' \circ \fop^2 \circ \cdots$ is not legal, so $\mathrm{FOP}$ is not self-oblivious.

---

## 2. The Linearizable Implementation $\Pi_2$ ($|\mathrm{FOP}| = 0$, $|\mathrm{TOGGLE}| = 2d$)

We work in §3's perfect-clocks model ($u = 0$, constant message delay $d \ge 1$, every clock $C_p(t) = t$).

Each call event receives a unique 4-tuple **key** $(t, \mathit{grp}, p, k) \in \mathbb{R} \times \{0, 1, 2\} \times P \times \mathbb{N}$ ordered lexicographically, where:
- $t$ is the clock time of the call event,
- $\mathit{grp} = 0$ for $\mathrm{fop}()$ calls and $\mathit{grp} = 1$ for $\mathrm{toggle}()$ calls (the value $\mathit{grp} = 2$ is used only in the linearization proof below),
- $p \in P = \{0, \dots, n-1\}$ is the invoking process ID,
- $k = \mathit{seq}_p \ge 1$ is $p$'s local call counter (incremented by $1$ on each call event at $p$).

Each process $p \in P$ maintains:
- A local call counter $\mathit{seq}_p \in \mathbb{N}$, initially $0$.
- For each object $O \in \mathcal{O}$, two sets of received keys:
  - $F_p[O]$ from received $\mathrm{FOP}(O, t_f, 0, q, k)$ messages (initially $\emptyset$).
  - $G_p[O]$ from received $\mathrm{TOGGLE}(O, t_s, 1, q, k)$ messages (initially $\emptyset$).
- A slot $\mathit{pending}_p \in \{\bot\} \cup \mathcal{O}$ for an in-progress $\mathrm{toggle}()$ call (initially $\bot$).

The transition function of process $p$ at clock time $t$ is:

1. **Call $\mathrm{fop}()[O, p]$:**
   - Increment $\mathit{seq}_p := \mathit{seq}_p + 1$, and form key $(t, 0, p, \mathit{seq}_p)$.
   - Send $\mathrm{FOP}(O, t, 0, p, \mathit{seq}_p)$ to every process $q \in P$ (including $p$ itself; if self-messages are disallowed, $p$ equivalently schedules self-delivery at $t + d$ by coalescing all self-deliveries and any pending $\mathrm{toggle}()$ response due at the same clock time into a single timer event per distinct time $T$).
   - Let $G_p^{<}[O] := \{(t_s, 1, q, k) \in G_p[O] : t_s < t - d\}$.
   - If $G_p^{<}[O] \neq \emptyset$, let $K_s^{\min} := \min G_p^{<}[O]$; if there exists $K_f \in F_p[O]$ with $K_f < K_s^{\min}$, emit response $\mathrm{ret}(1)[O, p]$ immediately.
   - Otherwise, emit response $\mathrm{ret}(0)[O, p]$ immediately.

2. **Call $\mathrm{toggle}()[O, p]$:**
   - Increment $\mathit{seq}_p := \mathit{seq}_p + 1$, and form key $(t, 1, p, \mathit{seq}_p)$.
   - Send $\mathrm{TOGGLE}(O, t, 1, p, \mathit{seq}_p)$ to every process $q \in P$ (including $p$ itself; or an equivalent timer for $t + d$).
   - Set $\mathit{pending}_p := O$ and set timer $\mathrm{timerset}(p, t + 2d)$.

3. **Receive $(p, \mathrm{FOP}(O, t_f, 0, q, k), q)$:** Insert $(t_f, 0, q, k)$ into $F_p[O]$.

4. **Receive $(p, \mathrm{TOGGLE}(O, t_s, 1, q, k), q)$:** Insert $(t_s, 1, q, k)$ into $G_p[O]$.

5. **Timer $(p, t)$:** Emit response $\mathrm{ret}()[\mathit{pending}_p, p]$, and set $\mathit{pending}_p := \bot$.

*(Crucial property: the strict filter $t_s < t - d$ ensures that every key in $G_p^{<}[O]$, and every key $K_f \in F_p[O]$ with $K_f < \min G_p^{<}[O]$, satisfies $t_f \le t_s < t - d$ and therefore arrived at clock time $\le t_s + d < t$ — **strictly before** $t$. Hence every $\mathrm{fop}()$ response is independent of the ordering of receive and call events at the same clock time $t$. Also note that in Kosa's §2 history model, non-timer events at time $t$ precede timer events at $t$, so admissibility ensures a process invokes its next call strictly after its pending $\mathrm{toggle}()$'s timer fires at $t_s + 2d$.)*

---

## 3. Proof of Linearizability

Let $\sigma$ be any admissible execution of $\Pi_2$ with constant message delay $d \ge 1$ and perfect clocks $C_p(t) = t$. Every $\mathrm{fop}()$ returns immediately in the same step ($|\mathrm{FOP}| = 0$), and every $\mathrm{toggle}()$ invoked at time $t_s$ returns at time $t_s + 2d$ ($|\mathrm{TOGGLE}| = 2d$).

### Step 1: Exact characterization of $\mathrm{fop}()$ return values

For each object $O \in \mathcal{O}$:
- Let $\mathcal{F}(O)$ be the set of keys $(t_f, 0, p, k)$ of all $\mathrm{fop}()[O, p]$ calls in $\sigma$, and let $K_f^*(O) = (t_f^*(O), 0, p_f^*(O), k_f^*(O)) = \min \mathcal{F}(O)$ if $\mathcal{F}(O) \neq \emptyset$.
- Let $\mathcal{G}(O)$ be the set of keys $(t_s, 1, p, k)$ of all $\mathrm{toggle}()[O, p]$ calls in $\sigma$, and let $K_s^*(O) = (t_s^*(O), 1, p_s^*(O), k_s^*(O)) = \min \mathcal{G}(O)$ if $\mathcal{G}(O) \neq \emptyset$.

*(Existence of minima: each process's history is a sequence of nondecreasing clock times with strictly increasing $\mathit{seq}_p$, and $P$ is finite, so every nonempty subset of $\mathcal{F}(O)$ or $\mathcal{G}(O)$ has a unique lexicographic minimum.)*

Because every message has exact delay $d$, when any process $p$ invokes $\mathrm{fop}()[O, p]$ at clock time $t$:
- $G_p^{<}[O] = \{(t_s, 1, q, k) \in \mathcal{G}(O) : t_s < t - d\}$.
- Thus $G_p^{<}[O] \neq \emptyset$ iff $\mathcal{G}(O) \neq \emptyset$ and $t > t_s^*(O) + d$, and in that case $\min G_p^{<}[O] = K_s^*(O)$.
- Moreover, when $t > t_s^*(O) + d$, every key $(t_f, 0, r, j) \in \mathcal{F}(O)$ with $(t_f, 0, r, j) < K_s^*(O)$ satisfies $t_f \le t_s^*(O) < t - d$, so its message arrived at $p$ at clock time $t_f + d < t$ and lies in $F_p[O]$.
- Note also that because $\mathit{grp} = 0$ for $\mathrm{fop}()$ and $\mathit{grp} = 1$ for $\mathrm{toggle}()$, $K_f^*(O) < K_s^*(O) \iff t_f^*(O) \le t_s^*(O)$, and $K_s^*(O) < K_f^*(O) \iff t_s^*(O) < t_f^*(O)$.

Therefore, every $\mathrm{fop}()[O, p]$ call at time $t$ returns:
- **$1$** iff $\mathcal{F}(O) \neq \emptyset$, $\mathcal{G}(O) \neq \emptyset$, $t_f^*(O) \le t_s^*(O)$, and $t > t_s^*(O) + d$;
- **$0$** otherwise.

### Step 2: Construction of the linearization $\tau$

Assign every operation $\op$ in $\sigma$ a distinct **linearization key** $\ell(\op) \in \mathbb{R} \times \{0, 1, 2\} \times P \times \mathbb{N}$ (ordered lexicographically):
1. Every $\mathrm{fop}()[O, p]$ invoked at time $t_f$ with call counter $k$ gets $\ell(\op) := (t_f, 0, p, k)$.
2. Every $\mathrm{toggle}()[O, p]$ invoked at time $t_s$ with call counter $k$ gets:
   - $\ell(\op) := (t_s, 1, p, k)$ if $\mathcal{F}(O) \neq \emptyset$, $t_s^*(O) < t_f^*(O)$, and $(t_s, 1, p, k) = K_s^*(O)$;
   - $\ell(\op) := (t_s + d, 2, p, k)$ otherwise.

All keys $\ell(\op)$ are pairwise distinct (since $(p, k)$ uniquely identifies each call in $\sigma$). Obtain $\tau$ by ordering all operations of $\sigma$ by increasing $\ell(\op)$.

*(Order type $\le \omega$: by Kosa's §2 definition, $\ops(\sigma)$ is a sequence of call-and-response events in real-time order, so every event sits at a finite index and has only finitely many earlier events. Every operation $\op$ with $\ell(\op) < \ell(\op^*)$ has call time $\le \ell_0(\op) \le \ell_0(\op^*)$. If $\op^*$ is $\mathrm{fop}()$, then $\ell_0(\op^*) = t_{\mathrm{start}}(\op^*)$, so only finitely many operations have call time $\le \ell_0(\op^*)$. If $\op^*$ is $\mathrm{toggle}()$, then $\ell_0(\op^*) \le t_{\mathrm{start}}(\op^*) + d < t_{\mathrm{start}}(\op^*) + 2d = t_{\mathrm{end}}(\op^*)$, so every such $\op$ has its call event strictly before $\op^*$'s response event in $\ops(\sigma)$, hence only finitely many such $\op$ exist. Thus $\tau$ has order type $\le \omega$.)*

### Step 3: Process order and real-time order

For every operation $\op$ with interval $[t_{\mathrm{start}}(\op), t_{\mathrm{end}}(\op)]$, we have $\ell_0(\op) = t_{\mathrm{start}}(\op) = t_{\mathrm{end}}(\op)$ if $\op$ is $\mathrm{fop}()$, and $t_{\mathrm{start}}(\op) \le \ell_0(\op) \le t_{\mathrm{start}}(\op) + d < t_{\mathrm{start}}(\op) + 2d = t_{\mathrm{end}}(\op)$ if $\op$ is $\mathrm{toggle}()$ (using $d \ge 1$).

Suppose the response of $\op_1$ precedes the call of $\op_2$ in $\ops(\sigma)$:
- **Subcase 1 ($t_{\mathrm{end}}(\op_1) < t_{\mathrm{start}}(\op_2)$):** Then $\ell_0(\op_1) \le t_{\mathrm{end}}(\op_1) < t_{\mathrm{start}}(\op_2) \le \ell_0(\op_2)$, so $\ell(\op_1) < \ell(\op_2)$.
- **Subcase 2 ($t_{\mathrm{end}}(\op_1) = t_{\mathrm{start}}(\op_2) = t$):**
  - If $\op_1$ is $\mathrm{toggle}()$, then $\ell_0(\op_1) \le t_s(\op_1) + d < t_s(\op_1) + 2d = t \le \ell_0(\op_2)$, so $\ell(\op_1) < \ell(\op_2)$.
  - If $\op_1$ is $\mathrm{fop}()$ (at $p_1, k_1$), then $\ell(\op_1) = (t, 0, p_1, k_1)$. If $\op_2$ is $\mathrm{toggle}()$, then $\ell(\op_2) \in \{(t, 1, p_2, k_2), (t + d, 2, p_2, k_2)\}$, both strictly greater than $(t, 0, p_1, k_1)$. If $\op_2$ is $\mathrm{fop}()$ (at $p_2, k_2$), then both are in Kosa's group 2 at time $t$, so either $p_1 < p_2$ or ($p_1 = p_2$ and $k_1 < k_2$), giving $(t, 0, p_1, k_1) < (t, 0, p_2, k_2)$.

In particular, since calls and responses alternate at each process, $\tau|p = \ops(\sigma)|p$ for every $p \in P$, and $\tau$ preserves the real-time order of all nonoverlapping operations.

### Step 4: Legality of $\tau|O$ for every $O \in \mathcal{O}$

Fix any object $O \in \mathcal{O}$. Every $\mathrm{toggle}()$ is legal in every state (always returns $()$).

- **No $\mathrm{toggle}()$ on $O$ ($\mathcal{G}(O) = \emptyset$):** By Step 1, every $\mathrm{fop}()$ returns $0$. Thus $\tau|O$ follows $s_0 \to s_1 \to s_1 \to \cdots$. Legal.
- **Case B ($\mathcal{G}(O) \neq \emptyset$, and either $\mathcal{F}(O) = \emptyset$ or $t_s^*(O) < t_f^*(O)$):**
  The minimum toggle $K_s^*(O)$ has key $(t_s^*(O), 1, p_s^*(O), k_s^*(O))$, which is strictly less than every $\mathrm{fop}()$ key $(t_f, 0, p, k)$ (since $t_s^*(O) < t_f^*(O) \le t_f$). Hence $\tau|O$ begins with $\mathrm{toggle}()()$ ($s_0 \to s_T$). By Step 1, every $\mathrm{fop}()$ on $O$ returns $0$, and both $\mathrm{toggle}()()$ and $\mathrm{fop}()(0)$ fix $s_T$. Legal.
- **Case A ($\mathcal{F}(O) \neq \emptyset$, $\mathcal{G}(O) \neq \emptyset$, and $t_f^*(O) \le t_s^*(O)$):**
  The minimum toggle $K_s^*(O)$ has key $(t_s^*(O) + d, 2, p_s^*(O), k_s^*(O))$, and every other toggle on $O$ has key $(t_s + d, 2, p, k) > (t_s^*(O) + d, 2, p_s^*(O), k_s^*(O))$.
  - All operations strictly before $K_s^*(O)$ are $\mathrm{fop}()$ operations invoked at times $t \le t_s^*(O) + d$ (at least one exists, namely $K_f^*(O)$, since $t_f^*(O) \le t_s^*(O) < t_s^*(O) + d$). By Step 1, all return $0$, driving $s_0 \to s_1 \to \cdots \to s_1$.
  - $K_s^*(O)$ drives $s_1 \to s_{\mathrm{dead}}$.
  - All operations strictly after $K_s^*(O)$ are $\mathrm{toggle}()()$ operations and $\mathrm{fop}()$ operations invoked at times $t > t_s^*(O) + d$. By Step 1, all such $\mathrm{fop}()$ operations return $1$, and both $\mathrm{toggle}()()$ and $\mathrm{fop}()(1)$ fix $s_{\mathrm{dead}}$. Legal.

Hence $\tau$ is legal and linearizes $\sigma$. $\square$

---

## 4. Exact Finite Verification

[`verify.py`](verify.py) (pure stdlib, zero float/complex/division, AST-checked) verifies under `.venv/bin/python -B -W error -u`:
1. Exact transition table, determinism, totality, and prefix-closure of $T$.
2. Exhaustive verification that $\mathrm{FOP}$ commutes with itself (all 4 non-commutativity conditions fail across all reachable states) and is NOT self-oblivious (unique return-value instantiation of $\alpha_1 = \varepsilon, \alpha_2 = \mathrm{toggle}()()$ fails).
3. Discrete-time simulation of $\Pi_2$ (exact constant delay $d$, using the 4-tuple `(time, grp, pid, seq)` keys matching Kosa's §2 tie-break) across:
   - 2-process, 1-object schedules for $d = 1, 2$ (full Cartesian exhaustion over $t \in \{0,\dots,3\}$ for $d = 1$; length $\le 1$ plus boundary-offset length-$2$ slice $t_1 \in \{0,1\}, t_2 \in \{1,\dots,4\}$ for $d = 2$, covering Case A, Case B, no-toggle, exact boundary times $t = t_s^*(O) + d$ and $t = t_s^*(O) + d + 1$, and simultaneous `fop`/`toggle` at $t_f = t_s$),
   - exhaustive 2-process, 2-object schedules for $d = 1$ (including simultaneous cross-object `fop`/`toggle` ties in both process-ID orders),
   - 3-process, 2-object stress schedules for $d = 1, 2, 3$ (multiple overlapping toggles, Case A + Case B simultaneously, both receive-before-call and call-before-receive orders at the same clock time $t$).
   Every execution passes `|FOP| = 0`, `|TOGGLE| = 2d`, exact `ops(σ)` real-time precedence (including Kosa's §2 same-time tie-breaks), process order, and legality of $\tau|O$ on every object $O$.

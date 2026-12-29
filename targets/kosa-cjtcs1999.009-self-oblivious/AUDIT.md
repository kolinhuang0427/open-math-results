# Independent R1 Audit Report: `kosa-cjtcs1999.009-self-oblivious`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `3` minor non-blocking nits `N1`–`N3`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/kosa-cjtcs1999.009-self-oblivious/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/kosa-cjtcs1999.009-self-oblivious/TARGET.md` | 31 | 3,881 | `0044e47df99d0fa1bc6602735d2cd1bca46c52888ef3851e57b1f84d3580541a` |
| Counterexample proof | `targets/kosa-cjtcs1999.009-self-oblivious/COUNTEREXAMPLE.md` | 164 | 16,638 | `beb25d1687c6df491a4f333cf4578e508298a2bce67eeffa6eef43b1acbca2ee` |
| Verifier | `targets/kosa-cjtcs1999.009-self-oblivious/verify.py` | 464 | 19,421 | `11936f724d46642c7d5803f90e40f450b07a2d8da926b37d975643964a7e91aa` |
| Primary source (VoR LaTeX) | `https://cjtcs.cs.uchicago.edu/articles/1999/9/cj99-09.tex` (fetched to `/tmp/cj99-09.tex`, 4,149 lines) | 4,149 | 178,601 | `b609beb35b6d61801df879f8ee5691c5879035b0837c6decbc9f4005d82aad08` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against the official published *CJTCS* 1999 Article 9 LaTeX source (`cj99-09.tex`, 4,149 lines):

- **Open Questions (§1.1 `L465–468` & §6 Summary `L3837–3843`):** Exact verbatim match to `TARGET.md` (*"Still unknown is the smallest possible worst-case completion time for a single operation that is not self-oblivious but does immediately commute with itself"*; *"However, we still do not know if we can optimize an operation that is not self-oblivious. The results in [14] support the hypothesis that self-obliviousness is necessary for optimizing a single operation"*).
- **ADT, MCS, histories, clocks, message delay, `ops(\sigma)`, linearizability (§2 `L536–820`, §3 `L822–899`, §3.3 `L2093–2160`):**
  - Real-valued clocks $C_p(t) = t$ (`u = 0`, constant integer delay $d$; nontrivial regime $d \ge 1$).
  - Histories: countable sequences of steps ordered by increasing clock time $T$, with all nontimer events at time $T = t$ ordered before any timer event at $t$, and at most one timer event per clock time (`L690–708`).
  - Broadcast to all processes (including self-messages, `L712` & Figure 9 `opt-fig` `L2172`).
  - Exact `ops(\sigma)` same-time tie-breaking (`L738–754`): group 1 (responses of calls started before $t$, by pid), group 2 (0-duration call+response pairs at $t$, by pid), group 3 (calls at $t$ ending after $t$, by pid).
  - Commutativity (`L860–896`) and self-obliviousness (`L2093–2102`): exact verbatim match.
  - `Theorem \ref{selfopthm}` (`L2153–2159`): $|\mathrm{SELFOP}| = 0$ and $|\mathrm{OP}| = 2d$.
- **Strict L15 completeness:** Completely refutes the necessity of self-obliviousness and establishes smallest worst-case completion time `0` (with $|\mathrm{TOGGLE}| = 2d$) for a 4-state deterministic, total, prefix-closed ADT $T$, across any finite nonempty process set $P$, any set of objects $\mathcal{O}$ of type $T$, any constant delay $d \ge 1$, and all finite and countably infinite admissible executions (and extends trivially to all 4 $\rho$-initialized versions $O_\rho$, see `N3`).

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Section 1 — The 4-state ADT $T$ (`L20–49`):**
  - Deterministic, total, prefix-closed transition table on $\{s_0, s_1, s_T, s_{\mathrm{dead}}\}$.
  - **Self-commutativity of $\mathrm{FOP}$:** From any reachable state $q \in Q$, the unique legal instance $\mathrm{fop}()(r)$ leads to a fixed point $q' \in \{s_1, s_T, s_{\mathrm{dead}}\}$ of $\mathrm{fop}()(r)$ (same response $r$ and same state $q'$). Thus $\alpha \circ \op_1 \circ \op_2 = \alpha \circ \op_2 \circ \op_1$ is legal and equivalent to itself, so $\mathrm{FOP}$ fully commutes (and immediately commutes) with itself. **Sound.**
  - **Non-self-obliviousness of $\mathrm{FOP}$:** $\alpha_1 = \varepsilon$, $\alpha_2 = \mathrm{toggle}()()$, $\alpha_k = \varepsilon$ ($k \ge 3$), $\fop^k = \mathrm{fop}()(0)$ ($k \ge 1$): every prefix $\alpha_1 \circ \cdots \circ \alpha_k \circ \fop^k$ is legal ($s_0 \to s_1$ for $k = 1$, $s_0 \to s_T \to s_T$ for $k \ge 2$). Since $\mathrm{toggle}()$ has only one possible return value $()$, the unique return-value instantiation is $\alpha_i' = \alpha_i$, yet $\alpha_1' \circ \fop^1 \circ \alpha_2' \circ \fop^2 = \mathrm{fop}()(0) \circ \mathrm{toggle}()() \circ \mathrm{fop}()(0)$ drives $s_0 \to s_1 \to s_{\mathrm{dead}}$ where $\mathrm{fop}()$ must return $1 \neq 0$. Thus $\mathrm{FOP}$ is not self-oblivious. **100% airtight.**

- **Section 2 — Protocol $\Pi_2$ (`L53–90`):**
  - $|\mathrm{FOP}| = 0$ (immediate response) and $|\mathrm{TOGGLE}| = 2d$ (timer at $t + 2d$).
  - Because `TOGGLE` responses fire via timer events (ordered after nontimer events at time $t$), admissibility guarantees a process's next call after a `toggle()` at $t_s$ occurs strictly after $t_s + 2d$, so $\mathit{pending}_p$ never collides and at most one timer is pending per process (self-message broadcast matches Kosa's `L712` & Figure 9, and coalesced self-delivery timers also satisfy `L704`).
  - **Race-freedom of $t_s < t - d$:** Every `TOGGLE` key in $G_p^{<}[O]$ and every `FOP` key $K_f < \min G_p^{<}[O]$ has send time $t_f \le t_s < t - d$, hence arrival time $t_f + d \le t_s + d < t$ (strictly before $t$!). Thus return values of `fop()` are completely independent of event ordering at clock time $t$. **100% airtight.**

- **Section 3 — Proof of Linearizability (`L94–159`):**
  - **Step 1 (`L96–113`):** Existence of unique lexicographic minima $K_f^*(O), K_s^*(O)$ follows from finite $P$ and each process's history being a sequence of nondecreasing clock times with strictly increasing $\mathit{seq}_p$. Using $\mathit{grp}(\mathrm{fop}) = 0 < 1 = \mathit{grp}(\mathrm{toggle})$, $K_f^*(O) < K_s^*(O) \iff t_f^*(O) \le t_s^*(O)$. Hence `fop()` at time $t$ returns `1` iff $\mathcal{F}(O), \mathcal{G}(O) \neq \emptyset$, $t_f^*(O) \le t_s^*(O)$, and $t > t_s^*(O) + d$; else `0`. **Exact.**
  - **Step 2 (`L115–125`):** Linearization keys $\ell(\op) \in \mathbb{R} \times \{0, 1, 2\} \times P \times \mathbb{N}$ are pairwise distinct (via unique `(p, k)`), and every $\op$ with $\ell(\op) < \ell(\op^*)$ has $\mathrm{call}(\op)$ strictly before $\mathrm{call}(\op^*)$ (if $\op^*$ is `fop()`) or $\mathrm{resp}(\op^*)$ (if $\op^*$ is `toggle()`) in $\ops(\sigma)$, so $\tau$ has order type $\le \omega$ (see minor phrasing nit `N1`). **Sound.**
  - **Step 3 (`L127–141`):** Exhaustively verified all nonoverlapping cases, including exact same-time tie-breaks ($t_{\mathrm{end}}(\op_1) = t_{\mathrm{start}}(\op_2) = t$):
    - `toggle()` $\to$ anything: $\ell_0(\op_1) \le t_s + d < t_s + 2d = t \le \ell_0(\op_2)$ (using $d \ge 1$).
    - `fop()` (group 2) $\to$ `toggle()` (group 3) at same $t$ (even if $p_2 < p_1$!): $\mathit{grp} = 0 < 1$ (or $t < t + d$), so $\ell(\op_1) < \ell(\op_2)$.
    - `fop()` $\to$ `fop()` at same $t$ (both group 2): ordered by $(p, k)$, matching $\ops(\sigma)$.
    Hence $\tau$ preserves both per-process order and real-time order of $\ops(\sigma)$. **100% airtight.**
  - **Step 4 (`L143–159`):** Verified legality of $\tau|O$ in all three regimes (no toggle: $s_0 \to s_1 \to \cdots$ all `0`; Case B: first toggle precedes all `fop()`s driving $s_0 \to s_T$ and all `fop()`s return `0`, see minor nit `N2` when $\mathcal{F}(O) = \emptyset$; Case A: all `fop()`s at $t \le t_s^*(O) + d$ return `0` before $K_s^*(O)$ at $(t_s^*(O) + d, 2, \dots)$, driving $s_0 \to s_1 \to s_{\mathrm{dead}}$, and all `fop()`s at $t > t_s^*(O) + d$ occur after $K_s^*(O)$ and return `1`). **100% airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/kosa-cjtcs1999.009-self-oblivious/verify.py`: exit `0`, empty stderr, `ALL_CHECKS_PASSED` (ADT properties; `1,700` 2-proc 1-obj schedules $d = 1, 2$; `2,592` 2-proc 2-obj simultaneous-tie schedules $d = 1$; `30` 3-proc 2-obj stress schedules $d = 1, 2, 3$ in both same-time recv/call orders).
   - AST inspection: `3,985` AST nodes, `imports=['__future__', 'itertools']` (stdlib-only), `0` floats/complex, `0` `ast.Div`, `0` `ast.FloorDiv`, `0` `ast.Pow`, `0` `ast.Mod`, `28` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Implemented $\Pi_2$ and Kosa's exact `ops(\sigma)` (groups 1, 2, 3) over **exact rational real timestamps (`fractions.Fraction`)** (testing non-integer real times $t_s + d \pm \varepsilon$, multiple same-time `fop()`s on one process, lower-pid `toggle()` simultaneous with higher-pid `fop()`, and group-1/group-2 boundary at $t_s + 2d$), plus `200` randomized 4-process, 3-object fractional-timestamp schedules for $d \in \{1, 2, 3\}$ under both same-time event orders: **100% PASS**.

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`3`):**
  - **`N1` (`COUNTEREXAMPLE.md:L125` order-type $\le \omega$ phrasing):** For $\op^*$ a `fop()`, the proof writes *"only finitely many operations have call time $\le \ell_0(\op^*)$"*, whereas a slightly sharper wording is *"every $\op$ with $\ell(\op) < \ell(\op^*)$ either has $t_{\mathrm{start}}(\op) < t_{\mathrm{start}}(\op^*)$ or is a `fop()` at $t_{\mathrm{start}}(\op^*)$ with smaller $(p, k)$, so $\mathrm{call}(\op)$ strictly precedes $\mathrm{call}(\op^*)$ in $\ops(\sigma)$"* (handling even an execution with infinitely many `fop()`s at a single final real time $t^*$).
  - **`N2` (`COUNTEREXAMPLE.md:L119–120` vs `L149–150`, Case B when $\mathcal{F}(O) = \emptyset$):** Step 2 (`L119–120`) gives $K_s^*(O)$ key $(t_s^*(O) + d, 2, \dots)$ when $\mathcal{F}(O) = \emptyset$, whereas Step 4 Case B (`L149–150`) bundles $\mathcal{F}(O) = \emptyset$ under the sentence stating key $(t_s^*(O), 1, \dots)$. Harmless because $\mathcal{F}(O) = \emptyset$ means $\tau|O$ contains only `toggle()()` operations, which are trivially legal ($s_0 \to s_T \to \cdots$).
  - **`N3` (Explicit $\rho$-initialization, `cj99-09.tex:L583–595`):** `COUNTEREXAMPLE.md` proves $\Pi_2$ for initial state $s_0$; note that $\Pi_2$ extends trivially with $|\mathrm{FOP}| = 0, |\mathrm{TOGGLE}| \le 2d$ to all 4 $\rho$-initialized versions $O_\rho$ of $T$ ($s_1$: seed $F_p[O]$ with sentinel $(-\infty, 0, 0, 0)$; $s_T$: always return `0`; $s_{\mathrm{dead}}$: always return `1`).

---

## 5. Gate 3 / Downstream Caveats

- Primary source audited (`cj99-09.tex`, `b609beb3`) is the official published *CJTCS* 1999 Article 9 VoR (27.3–27.5 years old).
- `OpenAlex` and `Semantic Scholar` were rate-limited during Gate 1; Gate 3 must sweep all citers of `doi:10.4086/cjtcs.1999.009` and 1999–2026 distributed-computing literature on self-obliviousness / fast linearizable operations with perfect clocks (Kosa, Welch, Attiya, Chaudhuri, Mavronicolas, Roth, Friedman, Herlihy–Wing, etc.) to verify that no prior counterexample to the necessity of self-obliviousness has been published.

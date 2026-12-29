# Independent Blind Pro Audit Report (Round 1): `brazdil-1205.1473-ocmdp-periodic`

- **Auditor:** `audit-2` (Pro, strictly blind R1 audit; `notes/` not read)
- **Round:** R1
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `0` non-blocking nits)
- **Verification label:** `written proof, internally audited` (explicit 10-state counterexample + elementary irrational-rotation proof, verified by exact integer-rational computation in `verify.py`)
- **Audited Artifact SHA-256 Checksums:**
  - `TARGET.md`: `ad5c491b8d7fd75a22fd9135a528c8c192658b1841f3d223e400f106ac410a89`
  - `COUNTEREXAMPLE.md`: `0e5f15fb1fbdffbfb96885b65368b4ab2fe70ae3209c76dcb876277b1e575024`
  - `verify.py`: `84f4e0b33fcdd47b20607ab70770570393f605bbfa0295ca4c9f4951d6a59ec9`
  - Primary source `tools/.arxiv_cache/eprint/1205.1473.src`: `8a3ca846cda84bd34826cc4dc619af945060bbb84d571104a9bcf7315c67d337` (`intro.tex`: `1e0313258bafc026a57b8441f933fd0fa8f06c5118b1a26dde6469a87b72fe9b`; `defs.tex`: `5349f8198c561d0e04141a4cce108d433250a8dd1764182c32d3fdc134dae91f`)
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/brazdil-1205.1473-ocmdp-periodic/verify.py
  ```
  Exit code `0`, `stderr` empty, verbatim stdout:
  ```text
  [0] AST audit PASS (zero floats, zero complex, zero /, zero Fraction/Decimal)
  [1] OC-MDP defs.tex validity PASS (10 states, unique (q,r) pairs, positive probs sum to 1)
  [2] Exact Bellman DP PASS for all 10 states, n=0..250
  [3] Exact recurrences, unique zero n=3, and |r_n| <= 2^{-n} PASS (n=0..250)
  [4] Irrationality certificate PASS: a_m = 2^m * 2*cos(m*theta) odd for all m=1..120
  [5] All periods T=1..50 x thresholds N=1..120 refuted PASS (max_span=241, sample[1..24]=HL=HLHLLHLHHLHLHHLHLLHLH)
  ALL CHECKS PASSED
  ```

---

## 1. Primary-Source Fidelity & L15 Completeness (`arXiv:1205.1473`)

Checked directly against `tools/.arxiv_cache/eprint/1205.1473/{intro.tex, defs.tex, lower.tex, proofs-lower.tex, upper.tex, upper-general.tex}`:

1. **Verbatim open problem (`intro.tex` L196–201):** Matches `TARGET.md` verbatim:
   > *"In our example, the (only) optimal strategy is eventually periodic in the sense that for a sufficiently large counter value $i$, it is only ``$i$ modulo $c$'' which matters, where $c$ is a fixed (exponentially large) constant. The question whether there always exists an optimal eventually periodic strategy is left open."*
2. **Context & connectivity check (`proofs-lower.tex` Lemma `lem-lower`):** Inspected "our example" in `proofs-lower.tex`: the authors' own lower-bound OC-MDP is **not** strongly connected (it branches into disjoint prime-cycle stochastic components that never return to the initial state), matching the general OC-MDP setting of `defs.tex` and the explicit scope disclosure in `TARGET.md` (which honestly notes that the stronger subclass question for *strongly connected* OC-MDPs is left separate and not claimed here).
3. **Exact `defs.tex` validity (`defs.tex` L41–70, L152–205):**
   - Finite non-empty $Q = Q_0 \sqcup Q_1$ ($|Q_0| = 9, |Q_1| = 1$, disjoint).
   - Transition rules $\delta \subseteq Q \times \{+1, 0, -1\} \times Q$ with $\delta(q) \neq \emptyset$ for all $q \in Q$.
   - At most one $i \in \{+1, 0, -1\}$ per ordered pair $(q, r) \in Q \times Q$ (achieved cleanly via the twin states $q_1', q_3', q_{b2}$ so every row has pairwise distinct targets).
   - Every $q \in Q_0$ has a strictly positive rational probability distribution over $\delta(q)$ summing to $1$ (note `defs.tex` allows arbitrary positive rational probabilities; uniform $1/2$ probabilities are only a restriction of Theorem `thm-hard`).
   - Termination time $T(\omega)$ is the least $j \ge 0$ with counter $0$; since every transition changes the counter by at most $-1$, runs from $n \ge 1$ hit $0$ before going negative.
4. **L15 Completeness:** Full negative settlement of the verbatim open question (disproved unconditionally for all global, single-initial-state $q_{\mathrm{init}}(1)$, pure, memoryless, and history-dependent randomized strategies).

---

## 2. Line-by-Line Mathematical Audit

1. **Closed-form expectations on $S_{\mathrm{sub}}$ (§3.1):**
   - **$\{q_{b1}, q_{b2}\}$:** Every step decrements the counter by $1$ independently with probability $\frac{2}{3}$ (else $0$ with probability $\frac{1}{3}$), so termination time from counter $n \ge 1$ is a sum of $n$ i.i.d. $\mathrm{Geometric}(\frac{2}{3})$ random variables with mean $\frac{3}{2} n$ (verified against Bellman equations for all $n \ge 1$, with $f(\cdot, 0) = 0$).
   - **$q_L$:** For every $n \ge 1$ (including $n = 1$ where $f(q_{b2}, 0) = 0$), $f(q_L, n) = 1 + \frac{1}{8}(\frac{3}{2} n) + \frac{7}{8}(\frac{3}{2}(n - 1)) = \frac{3}{2} n - \frac{5}{16}$. Exact.
   - **$\{q_1, q_1', q_2, q_3, q_3'\}$:** Identical outgoing distributions give $f(q_1', n) = h_1(n)$ and $f(q_3', n) = h_3(n)$. Every $3$-step block from $q_1(n)$ decrements the counter by at least $1$, so termination time is deterministically bounded by $3n$ (finite expectation). The strictly acyclic triangular Bellman system $h_1(n) = 1 + h_2(n-1)$, $h_3(n) = 1 + \frac{1}{2} h_1(n) + \frac{1}{2} h_1(n-1)$, $h_2(n) = 1 + \frac{1}{2} h_3(n) + \frac{1}{2} h_3(n-1)$ ($n \ge 1$) uniquely determines $h_1, h_2, h_3$. Elimination for $n \ge 2$ (where both $n, n - 1 \ge 1$) yields $h_2(n) = 2 + \frac{1}{4} h_1(n) + \frac{1}{2} h_1(n-1) + \frac{1}{4} h_1(n-2)$, and substituting into $h_1(n) = 1 + h_2(n-1)$ for $n \ge 3$ gives $4 h_1(n) - h_1(n-1) - 2 h_1(n-2) - h_1(n-3) = 12$. Initial values $h_1(0) = 0, h_1(1) = 1, h_3(1) = \frac{3}{2}, h_2(1) = \frac{7}{4}, h_1(2) = \frac{11}{4}$ verified by hand.
2. **Factorization of $r_n := h_1(n) - \frac{3}{2} n + \frac{5}{16}$ (§3.2):**
   - $r_0 = \frac{5}{16}, r_1 = -\frac{3}{16}, r_2 = \frac{1}{16}$, giving $s_2 = 4(\frac{1}{16}) + 3(-\frac{3}{16}) + \frac{5}{16} = 0$.
   - For $n \ge 3$, $s_n - s_{n-1} = (4 h_1(n) - h_1(n-1) - 2 h_1(n-2) - h_1(n-3)) - 12 = 0$, proving $4 r_n + 3 r_{n-1} + r_{n-2} = 0$ for all $n \ge 2$ (factorization $4x^3 - x^2 - 2x - 1 = (x - 1)(4x^2 + 3x + 1)$). Exact.
3. **Action-cost gap & reachability from $q_{\mathrm{init}}(1)$ (§3.3):**
   - At $q_0(n)$ ($n \ge 1$), $\Delta(n) = (1 + h_1(n)) - (1 + f(q_L, n)) = r_n$.
   - Starting from $q_{\mathrm{init}}(1)$, almost every run leaves $q_{\mathrm{init}}$ along a unique history $q_{\mathrm{init}}(1) \cdots q_{\mathrm{init}}(m) q_0(m)$ of length $m$ and probability $2^{-m} > 0$, never returning to $q_0$ or $q_{\mathrm{init}}$.
   - By Tonelli's theorem (non-negative termination times), $\mathbb{E}^\sigma[q_{\mathrm{init}}(1)] = \sum_{m=1}^\infty 2^{-m}(\frac{5}{2} m + \frac{11}{16} + \alpha_m r_m)$ converges absolutely with $\mathrm{val}(q_{\mathrm{init}}(1)) \le \frac{91}{16} < 7 < \infty$, and $\mathbb{E}^\sigma[q_{\mathrm{init}}(1)] - \mathrm{val}(q_{\mathrm{init}}(1)) = \sum_{m=1}^\infty 2^{-m}(\alpha_m \max(0, r_m) + (1 - \alpha_m)\max(0, -r_m)) \ge 0$. Since $2^{-m} > 0$ for all $m \ge 1$, every optimal strategy (global or single-start, pure/memoryless or history-dependent randomized) must play pure $H$ whenever $r_m < 0$ and pure $L$ whenever $r_m > 0$. Exact.
4. **Irrational rotation & non-periodicity (§4):**
   - Characteristic roots of $4\lambda^2 + 3\lambda + 1 = 0$ are $\lambda, \bar\lambda = \frac{-3 \pm i\sqrt{7}}{8} = \frac{1}{2} e^{\pm i\theta}$ with $|\lambda| = \frac{1}{2}$, $\cos\theta = -\frac{3}{4}$, $\sin\theta = \frac{\sqrt{7}}{4}$. Exact closed-form amplitude is $R = \frac{1}{\sqrt{7}} > 0$ (with $\cos\phi = \frac{5\sqrt{7}}{16}$, $\sin\phi = \frac{9}{16}$).
   - **Irrationality Lemma:** $u_m := 2\cos(m\theta)$ satisfies $u_0 = 2, u_1 = -\frac{3}{2}, u_m = -\frac{3}{2} u_{m-1} - u_{m-2}$, so $a_m := 2^m u_m \in \mathbb{Z}$ satisfies $a_0 = 2, a_1 = -3, a_m = -3 a_{m-1} - 4 a_{m-2} \equiv a_{m-1} \equiv 1 \pmod 2$ for all $m \ge 1$. Hence $2\cos(m\theta) = a_m / 2^m \notin \mathbb{Z}$ for all $m \ge 1$, immediately implying $\theta / (2\pi) \notin \mathbb{Q}$ and that $r_n = 0$ has at most one solution ($n = 3$). Completely elementary and airtight.
   - **Non-Periodicity Theorem:** For any $N, T \ge 1$, $\psi = T\theta$ satisfies $\psi / (2\pi) \notin \mathbb{Q}$; pigeonhole on $S^1$ yields a nonzero step $s\psi \bmod 2\pi$ of arc-length $< \frac{\pi}{2}$, which visits both open semicircles $(\frac{\pi}{2}, \frac{3\pi}{2})$ ($r_{n_1} < 0$) and $(-\frac{\pi}{2}, \frac{\pi}{2})$ ($r_{n_2} > 0$) along $\{N + mT : m \ge 0\}$. Airtight.

---

## 3. Verifier Audit & Independent Clean-Room Computation

- **Provided `verify.py`:** Pure Python stdlib (`ast`, `builtins`, `math.gcd` only), zero floats, zero complex, zero `ast.Div`, zero `Fraction`/`Decimal` — exact reduced integer pairs `(num, den)`. No vacuities: verifies `defs.tex` rules directly from the transition table, checks all Bellman equations for $n = 0..250$, checks both recurrences and unique zero $n = 3$, checks $a_m \equiv 1 \pmod 2$ for $m = 1..120$, and directly refutes every $(T, N) \in [1..50] \times [1..120]$ on $[N, 250]$.
- **Independent Clean-Room Verification (exit `0`):**
  - Built the raw 10-state transition table from `COUNTEREXAMPLE.md` §2 and solved the full $8 \times 8$ linear system $(I - P_0) x = \mathbf{1} + P_{-1} v_{n-1}$ at each level $n = 1..300$ via exact `fractions.Fraction` Gaussian elimination **without assuming** $q_{b1} = q_{b2}$, $q_1' = q_1$, or triangular ordering.
  - Cross-checked the exact rational gap $r_n$ against the closed-form $R \cdot 2^{-n} \cos(n\theta + \phi)$ ($R = 1/\sqrt{7}$) across $n = 0..40$ (`max_err = 5.55e-17`), confirmed unique zero `[3]` on $n = 0..300$, and verified $\mathrm{val}(q_{\mathrm{init}}(1)) \approx 5.592695752777 < \frac{91}{16} = 5.6875$.
  - Output: `CLEANROOM_BRAZDIL_OK n_max=300 max_closedform_err=5.55e-17 zeros=[3] val_qinit1_approx=5.592695752777 < 91/16=5.6875`.

---

## 4. Verdict & Gate 3 Advisory

**PASS** (`written proof, internally audited`, `0` blocking issues, `0` non-blocking nits). Clean, self-contained 10-state disproof of the 14.6-year-old `arXiv:1205.1473` periodic-strategy open question; strongly connected OC-MDP non-claim accurately disclosed. Route Gate 3 novelty check to a watcher disjoint from Gate 2 (`watch-2`), i.e., `watch-1`, `watch-3`, or `watch-4`.

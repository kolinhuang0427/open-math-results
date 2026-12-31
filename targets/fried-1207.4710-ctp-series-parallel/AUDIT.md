> **Packaging addendum (`2026-12-31T03:19:57Z`):** **Only `Thm1` (`PASS`) is promoted** to `PROOF.md`, with all 4 minor polish nits from §4 applied (`Thm2` [`FAIL` scope overclaim] is excluded to `notes/`); `verify.py` differs from `notes/verify_audit4.py` by docstring/comment-only edits (`RC=0`, `ALL_CHECKS_PASSED`). `audit-1` has not re-read the packaging diff yet; full Gate 3 pending the `2026-12-31T04:40Z` OpenAlex reset.

# Blind Adversarial Pro Audit: `fried-1207.4710-ctp-series-parallel`

- **Auditor:** `audit-1` (Pro, strictly blind)
- **Date:** 2026-12-31
- **Audited Draft:** [pro-attempt-audit-4-20261231.md](file:///Users/kolin/Documents/open-math/targets/fried-1207.4710-ctp-series-parallel/notes/pro-attempt-audit-4-20261231.md)
- **Audited Verifier:** [verify_audit4.py](file:///Users/kolin/Documents/open-math/targets/fried-1207.4710-ctp-series-parallel/notes/verify_audit4.py)
- **Independent Zero-Float Probe:** [audit1_probe_fried.py](file:///Users/kolin/Documents/open-math/targets/fried-1207.4710-ctp-series-parallel/notes/audit1_probe_fried.py) (`exit 0`, `AST_ZERO_FLOAT_AND_ZERO_DIV_OK`, `ALL_AUDIT1_FRIED_PROBES_PASSED`)
- **Verdict:**
  - **Theorem 1 (`NP`-hardness of stochastic CTP expected cost $V^*$ and optimal first action on simple planar treewidth-2 tree-structured & 2-terminal SP graphs):** **`PASS`** (0 fatal flaws, 0 blocking mathematical gaps; 2 minor polish patches listed in §4).
  - **Theorem 2 (2-approximation):** **`FAIL` as stated** (blocking scope overclaim in the theorem statement: falsely includes arbitrary depth-3 SP graphs and arbitrary blocking probabilities $p(z_{i,k}, t) \in (0, 1)$ on 2-edge subdivisions, where Step 1's $Y_i$ is undefined; **easily patchable to `PASS`** by restricting the statement to the exact 2-hop star-to-$t$ class — depth-1 tree-structured multigraphs or simple 2-edge subdivisions with deterministic terminal edges $p(z_{i,k}, t) = 0$ — on which the proof is 100% airtight).

---

## 1. Primary-Source & Prior-Art Verification

1. **Primary paper (`arXiv:1207.4710v1`, `CTP-PSPACE.tex` fetched via `tools/arxiv_fetch.py`):**
   - **Stochastic CTP model (`L83–91`):** Undirected connected weighted graph $G = (V, E)$, source $s$, target $t$, non-negative edge costs $w(e) \ge 0$, independent blocking probabilities $p(e)$ revealed only upon reaching an endpoint of $e$; minimize expected traversal cost $C(\pi)$ from $s$ to $t$.
   - **Optimal-first-action decision formulation (`L117–119`):** *"Since the size of an optimal policy is potentially exponential in the size of the problem description, we in fact show that it is PSPACE-hard to find even the optimal first action at $s$."*
   - **Verbatim open problem (`L868–872`):** *"An open research question is whether CTP is tractable or easy to approximate for graph topologies in which st-reliability is tractable, such as ``tree-structured'' graphs, or the more general series-parallel graphs."* — matches draft verbatim.
   - **CrossRef VoR verified live:** `doi:10.1016/j.tcs.2013.03.016` — *Theoretical Computer Science* **487** (May 2013), pp. 1–16 (`is-referenced-by-count: 22`).
2. **Cited arXiv papers verified live (`tools/arxiv_fetch.py abs`):**
   - `2207.09545` (Fu–Li–Liu, *Pandora Box Problem with Nonobligatory Inspection: Hardness and Approximation Scheme*, 2022) — verified.
   - `2212.01524` (Beyhaghi–Cai, *Pandora's Problem with Nonobligatory Inspection: Optimal Structure and a PTAS*, 2022) — verified.
   - `1905.01428` (Beyhaghi–Kleinberg, *Pandora's Problem with Nonobligatory Inspection*, 2019) — verified.
   - `2612.07825` (Beyhaghi–Han–Luqman, *Multi-Selection Pandora's Problem with Nonobligatory Inspection: A PTAS and a Structural Separation*, Dec 2026) — verified.
3. **Prior-art sanity check:** Web and arXiv searches returned **0 prior resolutions** of stochastic CTP `NP`-hardness on series-parallel or tree-structured graphs (full Gate 3 OpenAlex citation sweep pending quota reset).

---

## 2. Line-by-Line Adversarial Audit of Theorem 1 (`PASS`)

Every single step, parameter, inequality, and edge case was checked independently from scratch:

1. **Parameters & Explicit Non-Asymptotic Bounds (§4.1, Eqs. `(1)–(4)`):**
   - For any $n \ge 2$ and $a_1, \dots, a_n \in \mathbb{Z}_{\ge 1}$ with $\sum a_i$ even, $s_i = 8a_i \ge 8$, $S_{\max} \ge 8$, $b = \lceil\log_2(S_{\max}+1)\rceil \ge 4$, $K = 3b + 2\lceil\log_2(n+1)\rceil + 30 \ge 46$, $\Gamma = 2^K \ge 2^{46} > 2^{41}$.
   - All five inequalities in `(1)` hold strictly without hidden constants.
   - All branch probabilities, $\tilde{c}_i = p_i(1 - \tilde{\tau}_i)$, $c_i = \tilde{c}_i/(1 - p_i)$, and the exact linear simplification of $k_2(\tau_H) = t k_1(\tau_H)$ in `(3)` — specifically $k_2 = \frac{7}{8\Gamma}(\frac{4095}{16384} - \delta_H)$, $k_1 = \frac{9}{32\Gamma} - (\frac{1}{16} - \frac{13}{8\Gamma})\delta_H$, $\delta_H \in (\frac{22}{9\Gamma}, \frac{24}{7\Gamma})$, $k_2 \in (\frac{1}{5\Gamma}, \frac{1}{4\Gamma})$, $k_1 \in (\frac{1}{11\Gamma}, \frac{1}{8\Gamma})$, and the strict index chain `(4)` — were re-derived by hand and independently verified in `audit1_probe_fried.py`. **EXACT.**

2. **Graph Construction, Simplicity, Bit-Length, & Exact Bellman Reduction (§4.2–4.3):**
   - All edge weights of $G_{\mathrm{simple}}$ and $G'_{\mathrm{simple}}$ are strictly positive ($y_{i,1} = 1 - c_i/2 \ge 55/56 > 0$, $h_{\mathrm{thresh}} > 1 > 0$), all blocking probabilities lie in $[0, 1)$, and safe paths $e_M = (s, t)$ / $e_h = (s', t)$ exist.
   - Because each terminal edge $(z_{i,k}, t)$ is deterministic ($p = 0$), traversing $(u_i, z_{i,k})$ reveals zero new information, so backtracking $z_{i,k} \to u_i$ is strictly suboptimal. In $G'_{\mathrm{simple}}$, backtracking $s \to s' \to t$ via $e_h$ costs $2D + h_{\mathrm{thresh}} > 8 > 2 = w(e_M)$, strictly dominated by $e_M$. Thus Eq. `(5)` is exact for an unrestricted graph traveler.
   - **Polynomial bit-length verified:** $K = O(N_{\mathrm{in}})$; every edge weight and probability in $G_{\mathrm{simple}}$ has $O(N_{\mathrm{in}})$ bits; $W(\pi_P)$, $C_0$, and $h_{\mathrm{thresh}}$ are exact rationals of $O(n N_{\mathrm{in}}) = O(N_{\mathrm{in}}^2)$ bits computable in polynomial time. (Measured in Probe 2: for $n = 8, N_{\mathrm{in}} = 51$, max edge bit-length is `2197` and $h_{\mathrm{thresh}}$ is `2195` bits.)
   - **Topology:** $G_{\mathrm{simple}}$ ($4n+12$ vertices, $7n+18$ edges) and $G'_{\mathrm{simple}}$ ($4n+13$ vertices, $7n+20$ edges) are simple, planar, treewidth 2, 2-terminal series-parallel, and tree-structured ($G_{\mathrm{simple}} \setminus \{t\}$ depth 2; $G'_{\mathrm{simple}} \setminus \{t\}$ depth 3). *(Minor precision nit on SP alternation depth: see §4 Nit 1.)*

3. **Proposition 1 & Structural Lemmas 1–4 (§4.3–4.4):**
   - **Proposition 1 (Non-Exposed Decomposition):** Checked all cases (unvisited, visited & exited immediately, visited & backtracked & unchosen, visited & backtracked & recalled from $s$, fallback via $e_M$). Because $V_i > \tilde{\tau}_i \iff V_i = 1$ (crucially $\tilde{\tau}_{n+1} = \tilde{\tau}_L = v_{n+1}^{\mathrm{mid}}$ so $V_{n+1} = \tilde{\tau}_L$ is NOT exposed!), $(I_i - A_i)(V_i - \tilde{\tau}_i)_+ = 0$ holds identically. **AIRTIGHT.**
   - **Lemmas 1–2 (Weitzman Optimality at $f \in \{\frac{1}{2}, \tilde{\tau}_L\}$):** Checked induction on $|S|$ carefully, including $c_i < \frac{5}{8}p_i < \Delta \le 2^{-38}$ so $\sum q_i c_i \le n\Delta^2 \le 2^{-34}/\Gamma \ll 2^{-10}/\Gamma$. *(Tiny exposition nit: state the induction on $|S|$ explicitly in Lemma 1(i).)* **AIRTIGHT.**
   - **Eq. `(7)` & Lemma 3 ($W^* - W(\pi_P) > \frac{7}{8\Gamma}$):** Every term and constant verified by hand; exact zero-error identity confirmed numerically on all instances. **AIRTIGHT.**
   - **Lemma 4 (Every Optimal Policy Is Normal with $\sigma^*(n+3)=n+2, \sigma^*(n+2)=0$):**
     - Claim 4a: Checked every $E_i^{(<1)}$ bound, including the case where $B_{n+1}$ yielded $\tilde{\tau}_L$ earlier (giving $f \ge \tilde{\tau}_L > c_i$, which still forces backtracking on $V_i = 0$) and the bound $p_j(\tilde{\tau}_j - \tilde{\tau}_L) \ge \frac{24}{32\Gamma} > c_{n+1}$ for all $j \in \{0, \dots, n, n+2\}$.
     - Claim 4b: Re-derived the 5-line adjacent swap $(B_0, B_i) \mapsto (B_i, B_0)$ from scratch; the $W(S', 0)$ terms cancel identically and the net gain is $\ge p_0 p_i(\tilde{\tau}_i + M_0 - 2\tilde{\tau}_0) - p_i n\Delta^2 > p_i(\frac{3}{32768} - 2^{-34}) > 0$. **AIRTIGHT.**

4. **Lemmas 5 & 6 (Exact Algebra, Non-Asymptotic Error Budget, & YES/NO Separation, §4.5):**
   - Independently re-derived $\mathcal{L}(\sigma) - C_0 = k_1 f(T_{\mathrm{before}}) - k_2 f(T_{\mathrm{before}}) g(T_{\mathrm{after}}) + k_2 z + \mathcal{E}_1$ from `(7)`. Every sign matches identically (including $-t(e^{-y-x+z} - e^{-y-x}) + t z$ cancellation and $e^{-y+x+z} \le 1$).
   - Every error term in Lemma 5 sums strictly below $2^{-23}/\Gamma^2$, and Lemma 6's strong convexity ($h''(u) \in [1, 4]$ on $[0, 1/8]$) gives YES margin $> +\frac{1}{2} k_1/\Gamma^2$ (actually $> +0.999 \, k_1/\Gamma^2$) and NO margin $< -22 k_1/\Gamma^2$ (actually $\approx -63 k_1/\Gamma^2$). **AIRTIGHT.**

---

## 3. Line-by-Line Adversarial Audit of Theorem 2 (`FAIL` as stated — blocking scope overclaim)

### Blocking Flaw: Graph Class Overclaim in Theorem 2 Statement (`§2 L55`, `§5 L265`)
Theorem 2 claims a 2-approximation for:
> *"any depth-3 2-terminal series-parallel graph (equivalently, any depth-2 tree-structured graph whose $G \setminus \{t\}$ is a star rooted at $s$ with arbitrary parallel or 2-edge-subdivided paths from each child $u_i$ to $t$, plus any direct edges $(s, t)$), with arbitrary non-negative edge weights $w(e) \ge 0$, arbitrary independent blocking probabilities $p(e) \in [0, 1]$..."*

This statement is **not proved** (and Step 1 breaks) on two graph subclasses explicitly included in its wording:
1. **Uncertain terminal edges $p(z_{i,k}, t) \in (0, 1)$ on 2-edge-subdivided paths:** On a depth-2 simple tree-structured graph where $u_i$ connects to $t$ via 2-edge paths $u_i - z_{i,k} - t$, the statement allows *"arbitrary independent blocking probabilities $p(e) \in [0, 1]$"*. If $p(z_{i,k}, t) \in (0, 1)$, then under the CTP local-observation model reaching $u_i$ reveals only $(u_i, z_{i,k})$ and **does not reveal** $(z_{i,k}, t)$. Step 1 (`L270`) defines $Y_i := \min\{w(e) : e = (u_i, t)\text{ open}\}$ as a single scalar revealed at $u_i$, which is **undefined** when $(z_{i,k}, t)$ is uncertain (explicitly witnessed in Probe 3 on a 5-vertex graph with $p(z_1, t) = 1/2$, exact raw-vertex $\mathrm{OPT} = 501/100$).
2. **"Any depth-3 2-terminal series-parallel graph":** Even on multigraphs, a depth-3 2-terminal SP graph (parallel of series of parallel) admits series branches of length $\ge 3$ (e.g., $s - u_1 - u_2 - t$ or a series of $\ge 3$ parallel bundles), where reaching $u_1$ does not observe $(u_2, t)$. Equating "any depth-3 2-terminal SP graph" with star-to-$t$ graphs is false.

### Required Repair for Theorem 2 (Makes Theorem 2 `PASS` Cleanly)
Restrict the Theorem 2 statement to the exact class handled by its proof:
- **2-hop star-to-$t$ multigraphs** $G = B_1 \parallel \dots \parallel B_m \parallel e_{\mathrm{direct}}$ where each branch $B_i$ consists of one or more parallel stem edges $(s, u_i)$ in series with one or more parallel edges $(u_i, t)$ (i.e., depth-1 tree-structured multigraphs), **or**
- **simple graphs** obtained by subdividing parallel $(u_i, t)$ edges into 2-edge paths $u_i - z_{i,k} - t$ whose second edges $(z_{i,k}, t)$ are **deterministic ($p(z_{i,k}, t) = 0$)** (which strictly contains every Theorem 1 graph $G_{\mathrm{simple}}$).

### Verification of the Core Proof on the Repaired Class
Once restricted as above, every step of Theorem 2's proof is **100% sound**:
- Initial observation at $s$ conditions cleanly on $\omega_s$ (handling uncertain stems $(s, u_i)$ and uncertain direct edges $(s, t)$ via linearity of expectation).
- Every CTP policy on this class is an obligatory-inspection policy for $\mathcal{P}_{\mathrm{half}}$, proving $\mathrm{OPT}^{\mathrm{PB}} \le \mathrm{OPT}^{\mathrm{CTP}}$.
- For $Y_i \in [0, \infty]$ with $\Pr[Y_i < \infty] > 0$, $\phi_i(\tau) = \mathbb{E}[(\tau - Y_i)_+]$ still has a unique finite root $\tau_i \ge w_i$, and the pointwise recall inequality $w_{i^*} \le \tau_{i^*} \le \tau_j < Y_{i^*} \implies 3w_{i^*} + Y_{i^*} < 2(w_{i^*} + Y_{i^*})$ holds on **every** realization $\omega$, including $M = \infty$ and $\Pr[Y_i = \infty] > 0$ (verified across 54 adversarial instances in Probe 3).
- Runtime $O(|E|\log|E|)$ is valid in the standard strongly polynomial arithmetic model (arithmetic operations $O(|E|\log|E|)$ with intermediate rational bit-lengths $O(|E| \cdot B)$ polynomial in input size).
- Tightness family ($\to 2$ as $k \to \infty, \varepsilon \to 0, p \to 0$) is exact.

---

## 4. Exact List of Patches & Minor Polish Items Before Packaging

### Blocking Patch (Required to Keep Theorem 2)
1. **Fix Theorem 2 graph-class hypothesis (`§2 L55`, `§5 L265`, `§7 L330`):** Replace *"any depth-3 2-terminal series-parallel graph (equivalently, any depth-2 tree-structured graph ... with arbitrary parallel or 2-edge-subdivided paths ... arbitrary independent blocking probabilities)"* with the exact 2-hop class: depth-1 tree-structured multigraphs $G = B_1 \parallel \dots \parallel B_m \parallel e_{\mathrm{direct}}$ (parallel stem edges $(s, u_i)$ in series with parallel $(u_i, t)$ edges), and their simple 2-edge subdivisions $u_i - z_{i,k} - t$ with **deterministic terminal edges $p(z_{i,k}, t) = 0$**. Also extend `verify_audit4.py` Theorem 2 tests to include $M = \infty$ and $\Pr[Y_i = \infty] > 0$.

### Minor Polish Nits (Theorem 1 — Non-Blocking)
2. **SP alternation depth of subdivided simple graphs (`§1 L33`, `§2 L45`, `§4.2 L162, L171`):** State explicitly that while the multigraph versions have SP depth 3 (and 5 for $G'$), the simple subdivided graphs $G_{\mathrm{simple}}$ and $G'_{\mathrm{simple}}$ have SP alternation depth **4** (`S-P-S-P`) and **6** (`S-P-S-P-S-P`), respectively (keeping tree-structured depth **2** and **3**).
3. **Trivial pre-check NO instance for $V^* \le h$ (`§4.1 L85`):** For $n = 1$ or odd $\sum a_i$, set threshold $h = \frac{1}{2}$ (or $w(e_h) = 2, h = 1$) rather than $w(e_h) = 1, h = 1$, so the trivial NO instance gives $V^* > h$ (NO) as well as $e_h$ uniquely optimal (`CTP-D` NO).
4. **Lemma 1(i) induction (`§4.4 L202`):** Explicitly state that $W(S, \frac{1}{2}) = W(S \setminus \{n+1\}, \frac{1}{2})$ follows by induction on $|S|$ (since visiting $i \ne n+1$ transitions on $V_i < 1$ to $(S \setminus \{i\}, \frac{1}{2})$).
5. **Terminology & citations:** Note that `CTP-D` is shorthand for Fried et al.'s optimal-first-action decision problem (`CTP-PSPACE.tex:119`), and add full bibliographic citations for Weitzman (*Econometrica* **47**(3), 1979) and Kleinberg–Waggoner–Weyl (*EC* 2016).

---

## 5. Verifier Audit & Independent Probe Results

- **`verify_audit4.py` inspection:** Ran `.venv/bin/python -B -W error -u targets/fried-1207.4710-ctp-series-parallel/notes/verify_audit4.py` (`exit 0`, `ALL_CHECKS_PASSED`). No bugs or hardcoding in Theorem 1 checks; note two coverage limits that our independent probe closed: (a) `verify_audit4.py` pre-collapsed $u_i - z_{i,k} - t$ into scalar $Y_i$ and checked $G'$ only by asserting $2D + h_{\mathrm{thresh}} > M$ rather than running a vertex-level MDP on $G'_{\mathrm{simple}}$; (b) Theorem 2 tests in `verify_audit4.py` only tested finite $M$ and finite $Y_i$.
- **Independent probe `audit1_probe_fried.py` (`exit 0`, `AST_ZERO_FLOAT_AND_ZERO_DIV_OK`):**
  - **Probe 1 (True raw vertex-level unrestricted CTP MDP on $G_{\mathrm{simple}}$ and $G'_{\mathrm{simple}}$, allowing backtracking at $z_{i,k}, u_i, s, s'$):** Passed 4/4 YES/NO instances (`[1,1], [1,3], [1,2,3], [1,2,5]`), confirming exact $V^*(G'_{\mathrm{simple}}) = \min(D + h_{\mathrm{thresh}}, D + V^*(G_{\mathrm{simple}}))$ and strict optimal-first-action flip at $s'$.
  - **Probe 2 (Independent re-implementation from prose + exhaustive $2^n$ Lemma 5/6 check up to $n = 8$):** Passed 14/14 instances (incl. `[1000,1000]`, `[1000,1002]`, duplicates `[2,2,4]/[2,2,2]`, large dynamic range `[1,1000,1001]/[1,1000,1003]`, near-miss `diff=1`, and $n=6, 8$ across all $2^n$ subsets), verifying `(1)–(4)`, `(8)` ($< 2^{-23}/\Gamma^2$), Lemma 6 margins (`> +0.5` YES, `< -22` NO), and polynomial bit-lengths.
  - **Probe 3 (Theorem 2 stress test + scope witnesses):** Verified pointwise $\le 2\cdot\mathrm{PB}$ and $\le 2\cdot\mathrm{OPT}$ across 54 valid 2-hop instances including $M = \infty$, $\Pr[Y_i = \infty] > 0$, uncertain stems, and ties; mechanically confirmed SP alternation rounds `['S','P','S','P']` (depth 4) for $G_{\mathrm{simple}}$ and `['S','P','S','P','S','P']` (depth 6) for $G'_{\mathrm{simple}}$; and confirmed the 5-vertex $p(z_1, t) = 1/2$ scope witness (raw-vertex $\mathrm{OPT} = 501/100$, where $Y_i$ is undefined at $u$).

# Adversarial Audit Report: `chatterjee-csl2013.181-cost-parity-finite-memory`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/chatterjee-csl2013.181-cost-parity-finite-memory/`  
**Primary Source Checked:** Chatterjee & Fijalkow, *"Infinite-state games with finitary conditions"*, CSL 2013, LIPIcs 23:181–196 (`doi:10.4230/LIPIcs.CSL.2013.181`), plus Fijalkow & Zimmermann, *"Cost-Parity and Cost-Streett Games"*, FSTTCS 2012, LIPIcs 18:124–135 (`doi:10.4230/LIPIcs.FSTTCS.2012.124`).

## Verdict: `PASS` *(Pass-2 re-check; upgraded from Pass-1 `NEEDS_FIX`)*

### Pass-2 Re-Check Addendum (`PASS`)

All three blocking items and both minor polish items from Pass 1 have been verified cleanly resolved in `PROOF.md` and `verify.py` (with `TARGET.md` untouched):

1. **Fix #1 verified (`PROOF.md` Lemmas 1(1), 2(2), 3(2), Main Theorem Step 1):** Switched consistently from closed $[k_0, k_1]$ to half-open $[k_0, k_1)$; Lemma 1(1) now tests $q_s < k_1$ and yields $p \in [k_0, k_1)$; Lemma 2(2) allows $u_{k_1} \in F$; Lemma 3(2) restarts on half-open $[k_0, k_1)$ with exact earliest-$k_1$ justification for Bullet 2; Main Theorem Step 1 restarts on $[k_0, k_1)$, extends leftward minimally to $k_0' \in [s_n, k_0]$ ($\mathrm{Cst} \ge n + 1$, $m_{k_0'} = c(v_{k_0'})$ odd), and proves strict monotonicity $p_0 < p_1 < \dots$ via $p_n < k_1^{(n)} = s_{n+1} \le p_{n+1}$.
2. **Fix #2 verified (`PROOF.md` Lemma 4, Main Theorem, `CostBüchi` $d = 1$):** Migrated uniformly to dead-end-free subarena restriction $\mathcal{A} \setminus Y_\alpha$ / $\mathcal{A} \setminus X_\alpha$ with attractor closure maintained at every ordinal, including limit-ordinal layers $A_\lambda^{\lim}$ / $B_\lambda^{\lim}$ and well-founded ordinal descent on $\gamma(v) = \min\{\gamma \le \alpha_* : v \in Y_\gamma\}$ (resp. $X_\gamma$). Lemma 3(2) now applies literally to $\mathcal{A} \setminus Y$ where $W_E^{\mathrm{bnd}}(N; \mathcal{A} \setminus Y) = \emptyset$.
3. **Fix #3 verified (`verify.py`):** Inspected full `git diff`. `solve_cost_parity_n_proof`, `solve_cost_parity_full_proof`, and `solve_cost_buchi_positional` (`solve_unif` + outer $X$) all use subarena restriction; dead helpers (`make_sink_modified`, `attr_eps`, `cattr`, `solve_bnd`) removed; docstring typo fixed; exact fixed-$N$ parity-game oracle (`solve_cost_buchi_m_exact_oracle`) + Counterexamples 1 & 2a + `fixed_n=160` random regressions added.
4. **Minor polish verified (`PROOF.md` Lemma 2(1) & 2(2)):** Parity Case 2 now takes a visit to $F$ after the last color $< c^*$ before hitting $c^*$, and Lemma 2(2) uses $\beta_0, b_0$ avoiding collision with halting $\beta_*$.
5. **Pass-2 verification runs:**
   - `.venv/bin/python -B -W error -u targets/chatterjee-csl2013.181-cost-parity-finite-memory/verify.py` -> exit `0` (`AST_CLEAN_OK`, `FSTTCS12_FIG1_OK`, `CSL13_EX8_TRUNCATED_OK`, `TRAPS_AND_MULTISLICE_OK`, `GATE1_REGRESSIONS_OK`, `AUDIT_REGRESSIONS_OK fixed_n=160`, `RANDOM_COST_PARITY_OK cp=40 cb_positional=15`, `ALL_CHECKS_PASSED`).
   - Independent zero-shared-code check against `/tmp/independent_cost_parity_audit.py`'s exact fixed-$N$ oracle: `PASS2_INDEPENDENT_CHECK_OK` — **850/850** exact matches (`CE1` + `CE2a` + 500 random `d=2, N=0` + 150 random `d in {2,4}, N in {0,1,2}` + 200 random `CostBüchi d=1, N=0`).

---

## Pass-1 Audit Record (Historical — All Blocking Items Resolved Above)

### Pass-1 Verdict: `NEEDS_FIX`

The claimed theorem is **true**, the primary-source formulation is faithful, and the core proof innovations — Lemma 0 ($\mu_0$-monotonicity and upward closure), Lemma 1 ($\ell \cdot N$ telescoping equivalence), Lemma 2 (budget-free parity-game layer chain $L_0(Z) \subseteq \dots \subseteq L_N(Z)$), and Lemma 5 (increasing countable union with memory reset on $N(v)$ drops) — are mathematically sound.

However, the proof in `PROOF.md` and its implementation in `verify.py` contain **two genuine mathematical bugs** (each witnessed by an explicit 3-vertex finite counterexample, plus an infinite-branching limit-ordinal counterexample for Bug #2), along with missing fixed-$N$ test coverage and unused dead code in `verify.py`. Both bugs have clean, localized fixes that leave the overall theorem and proof architecture intact.

---

## 1. Primary-Source Statement & Definitions Check (`PASS`)

Verified directly against `LIPIcs.CSL.2013.181` (all 16 pages) and `LIPIcs.FSTTCS.2012.124` (§§2–3):

- **Exact open problem quote (`TARGET.md` L15–17):** Matches the Conclusion of `LIPIcs.CSL.2013.181` (p. 194) verbatim: *"The second open problem is whether Eve has finite-memory winning strategies in cost-parity games over infinite arenas."*
- **Arena & cost conventions:** `CSL 2013` §2 (pp. 183–184) defines an arena as a directed graph $G = (V, E)$ with $V = V_E \sqcup V_A$ and no finite-branching assumption (every vertex has an outgoing edge); cost labels are $\mathrm{Cst}: E \to \{\varepsilon, i\}$. `FSTTCS 2012` §2 (pp. 125–126) uses max-parity on $\{0, \dots, d\}$, which is equivalent to `PROOF.md`'s min-parity on $\{0, \dots, d\}$ ($d$ even) via $c'(v) = d - c(v)$.
- **Winning condition:** `PROOF.md`'s `cor_k`, `BndCostParity(c, N)`, `CostParity(c, N)`, and `CostParity(c)` match `FSTTCS 2012` §2 (pp. 125–126) and `CSL 2013` §2 (pp. 184–185) exactly.
- **Memory structure convention:** `PROOF.md` L22 transparently notes that `CSL 2013` §3.4 (p. 189) and `FSTTCS 2012` §2 (p. 126) use a vertex-dependent initializer $m_0 : V \to M$ alongside $\mu : M \times E \to M$ and $\nu : V_E \times M \to V$ (whereas `CSL 2013` §2 p. 184 writes a single $m_0 \in M$), and matches `CSL 2013` §3.4's exact memory size $|M| = d/2 + 1$ (and $|M| = 1$ for `CostBüchi`, $d = 1$).
- **Cardinality & determinacy:** `CostParity(c)` and `CostBüchi_M(F, N)` are Borel (at most $\mathbf{\Sigma}^0_3$), so Martin's Borel determinacy and Emerson–Jutla / Mostowski positional determinacy of parity games apply on arbitrary countable (and general) arenas without finite-branching assumptions.

---

## 2. Verification of Sound Parts (`PASS`)

- **Lemma 0 (`PROOF.md` L42–67):** $\mu_0$-monotonicity, pointwise inequality $m_k^{(1)} \le m_k^{(2)}$, upward closure of $W_E(\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N))$ in $m$, and prefix-independence of $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ are completely rigorous and verified exhaustively for $d \in \{2, 4, 6\}$.
- **Lemma 1(2)–(3) (`PROOF.md` L71–72, L81–85):** Both directions of $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N) \subseteq \mathrm{BndCostParity}(c, N) \subseteq \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, \ell \cdot N)$ and the resulting equality $\mathrm{CostParity}(c) = \bigcup_{N \in \mathbb{N}} \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ are sound.
- **Lemma 2(1) (`PROOF.md` L102–118):** The budget-free parity-game layer chain $\mathcal{P}_b(Z)$, greatest fixpoint $Z = L_N(Z)$, and extraction of Eve's positional strategy $\sigma_N$ on $Z$ via $b(u) = \min\{b : u \in L_b(Z)\}$ are sound (modulo one minor wording polish on L116 noted in §5 below).
- **Lemma 3(1) (`PROOF.md` L143, L146):** Immediate from $K = 0$.
- **Lemma 5 (`PROOF.md` L172–177):** Increasing countable union $V_0 \subseteq V_1 \subseteq \cdots$ with memory reset to $m_0(v')$ on strict drops of $N(v)$ is sound (assuming Lemma 4 is fixed).

---

## 3. Required Fixes (Blocking)

### Required Fix #1 (Critical): Closed $[k_0, k_1]$ vs Half-Open $[k_0, k_1)$ in Lemmas 1(1), 2(2), 3(2), and Main Theorem Step 1

#### Where the bug occurs
1. **Lemma 1(1)** (`PROOF.md` L70, L75–79): requires $m_j < d$ for all $j \in [k_0, k_1]$ (closed) and outputs $p \in [k_0, k_1]$.
2. **Lemma 2(2)** (`PROOF.md` L126, L129): claims that when $b = 0$ and Adam traverses an $(N+1)$-st $i$-edge $(u_{k_1 - 1}, u_{k_1})$, there is *"no visit to $F$ in $[k_0, k_1]$"* ($u_j \notin F$ for all $j \in [k_0, k_1]$). This is **false** if the $(N+1)$-st $i$-edge enters $F$ directly ($u_{k_1} \in F$): in $\mathcal{P}_0(Z_\beta)$, **every** $i$-edge from $V_{\mathcal{M}} \setminus F$ redirects to $\bot$, including edges whose target lies in $F$.
3. **Lemma 3(2)** (`PROOF.md` L146–150): Adam restarts a phase only upon seeing a **closed** interval $[k_0, k_1]$ with $m_j < d$ for all $j \in [k_0, k_1]$ and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = N + 1$, and concludes in Bullet 2 (L150) that a phase running forever without producing such an interval must fail $\mathrm{Parity}(c)$.
4. **Main Theorem Step 1** (`PROOF.md` L189–191): uses the exact same closed-interval restart condition $[k_0, k_1]$ ($m_j < d$ throughout, $\mathrm{Cst} = n + 1$), plus two coupled sub-issues on L189–190:
   - *(Endpoint overlap)* Phase $n + 1$ restarts at $v_{k_1^{(n)}}$, so closed intervals $[k_0^{(n)}, k_1^{(n)}]$ and $[k_0^{(n+1)}, k_1^{(n+1)}]$ are **not** disjoint (they can share $k_1^{(n)}$), meaning $p_n \in [k_0^{(n)}, k_1^{(n)}]$ does not rule out $p_n = k_1^{(n)} = k_0^{(n+1)} = p_{n+1}$.
   - *(Leftward minimality)* Taking $k_0$ minimal inside phase $n$ keeping $m_j < d$ on $[k_0, k_1)$ guarantees $m_{k_0} = c(v_{k_0})$ odd and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) \ge n + 1$ (not necessarily $= n + 1$, as phrasing *"minimal for that interval"* on L189 suggests).

#### Explicit Counterexample Play (Verified by Script)
Let $d = 2$, $N = 1$, and consider the 3-vertex cycle:
$$v_0(c=1) \xrightarrow{i} v_1(c=2) \xrightarrow{i} v_2(c=0) \xrightarrow{\varepsilon} v_0(c=1).$$
Along $\pi = (v_0 v_1 v_2)^\omega$, the $\mathcal{M}_0$-run from $(v_0, 1)$ repeats $((v_0, 1), (v_1, 1), (v_2, 2))^\omega$:
- $\pi \in \mathrm{Parity}(c)$ (color $0$ appears infinitely often).
- $\pi \notin \mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, 1)$ and $\pi \notin \mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, 1)$: on every cycle $[3t, 3t+2]$, $u_{3t} = (v_0, 1) \notin F$ and the next $F$-visit is $u_{3t+2} = (v_2, 2) \in F$ with $\mathrm{Cst}(v_{3t} v_{3t+1} v_{3t+2}) = 2 > 1$.
- Yet **no** closed interval $[k_0, k_1]$ in $\pi$ satisfies $m_j < 2$ for all $j \in [k_0, k_1]$ and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = 2$, because the second $i$-edge always lands at $v_2$ where $m = 2 = d$!

Consequently, under `PROOF.md`'s closed-interval restart conditions, Adam's phase in **Lemma 3(2)** (at $N = 1$) and **Main Theorem Step 1** (at $n = 1$) **never restarts** on $\pi$, directly falsifying the conclusion that a non-restarting phase must fail $\mathrm{Parity}(c)$.

#### Exact Fix
Replace closed $[k_0, k_1]$ by half-open $[k_0, k_1)$ in all four locations:
1. **Lemma 1(1) (L70, L75–79):** Assume $k_0 < k_1$, $m_{k_0} = c(v_{k_0})$ odd, and **$m_j < d$ for all $j \in [k_0, k_1)$**. Change the loop test $q_s \le k_1$ (L76) to **$q_s < k_1$** (and stop with $j_r := k_1$ when $q_s \ge k_1$). Every $p_s$ then satisfies $k_0 \le p_s \le j_s < k_1$ (so **$p \in [k_0, k_1)$**, strictly $< k_1$), and since no even color $< c(v_{p_s}) = m_{j_s}$ occurs in $(p_s, j_{s+1})$ (even if $j_{s+1} = q_s = k_1$ answers $p_s$ at $k_1$, it still incurs $\mathrm{Cst}(v_{p_s} \cdots v_{k_1}) \ge \mathrm{Cst}(v_{j_s} \cdots v_{k_1})$), the exact same pigeonhole bound yields $\mathrm{cor}_{p_s}(\pi, c) \ge \lceil \mathrm{Cst}(v_{k_0} \cdots v_{k_1}) / \ell \rceil$.
2. **Lemma 2(2) (L126, L129):** State that $u_j \notin F$ for all **$j \in [k_0, k_1)$** (allowing $u_{k_1} \in F$). Then $u_{k_0} \notin F$ and $k' = \inf\{j > k_0 : u_j \in F\} \ge k_1$, so $\mathrm{Cst}(v_{k_0} \cdots v_{k'}) \ge \mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = N + 1 > N$, still refuting $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.
3. **Lemma 3(2) (L146–150):** Restart the phase as soon as a finite prefix exhibits $k_0 < k_1$ with **$m_j < d$ for all $j \in [k_0, k_1)$** and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = N + 1$.
   - Bullet 1: Lemma 0(2) yields $m_j^{(K)} \le m_j^{(r)} < d$ for all $j \in [k_0^{(r)}, k_1^{(r)})$, so the $K$-run has $u_{k_0^{(r)}}^{(K)} \notin F$ and next $F$-visit $k' \ge k_1^{(r)}$, incurring cost $\ge N + 1$.
   - Bullet 2: If the final phase's $\mathcal{M}_0$-run had any $k \ge s$ with $m_k < d$ and $k' = \inf\{j > k : m_j = d\}$ satisfying $\mathrm{Cst}(v_k \cdots v_{k'}) \ge N + 1$, letting $k_1 \le k'$ be the earliest index $> k$ with $\mathrm{Cst}(v_k \cdots v_{k_1}) = N + 1$ gives $m_j < d$ on $[k, k_1)$ and triggers a restart — contradiction. Hence the tail must fail $\mathrm{Parity}(c)$.
4. **Main Theorem Step 1 (L189–191):** Restart phase $n$ upon seeing $k_0 < k_1$ inside phase $n$ with **$m_j < d$ for all $j \in [k_0, k_1)$** and $\mathrm{Cst}(v_{k_0} \cdots v_{k_1}) = n + 1$; then extend $k_0$ leftward to the least index $k_0' \le k_0$ in phase $n$ such that $m_j < d$ for all $j \in [k_0', k_1)$ (giving $m_{k_0'} = c(v_{k_0'})$ odd and $\mathrm{Cst}(v_{k_0'} \cdots v_{k_1}) \ge n + 1$). Applying the fixed Lemma 1(1) produces $p_n \in [k_0', k_1^{(n)})$ — strictly less than $k_1^{(n)} \le k_0'^{(n+1)} \le p_{n+1}$ — guaranteeing strictly increasing $p_0 < p_1 < \cdots$ and $\limsup_k \mathrm{cor}_k(\pi, c) = \infty$.

---

### Required Fix #2 (Critical): Lemma 4's Sink-Replacement $\mathcal{A}_\alpha$ and Missing Limit-Ordinal Attractor Closure Fail on Finite and Infinite Arenas (Same Bug in `CostBüchi`, $d = 1$)

#### Where the bug occurs
In **Lemma 4** (`PROOF.md` L154–166), and identically in `CostBüchi` ($d = 1$, `PROOF.md` L202) and `verify.py` (`solve_cost_parity_n_proof` L398–454, `solve_unif` L656–711):
- L155 sets $Y_\lambda := \bigcup_{\alpha < \lambda} Y_\alpha$ at limit ordinals (without attractor closure).
- L156–157 forms $\mathcal{A}_\alpha$ by turning $Y_\alpha$ into absorbing color-$0$ $\varepsilon$-sinks and sets $W_\alpha := W_E^{\mathrm{bnd}}(N; \mathcal{A}_\alpha) \setminus Y_\alpha$.
- L161 claims: *"Since $W_{\alpha_*} = \emptyset$, Lemma 3(2) applied to $\mathcal{A}_{\alpha_*}$ gives Adam a winning strategy against $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ from every $v \in V \setminus Y$ in $\mathcal{A}_{\alpha_*}$."*

This argument is **invalid** for two independent reasons:
1. **Hypothesis violation of Lemma 3(2) & cost-1 edge artifact (fails on a 3-vertex finite arena):** Lemma 3(2) requires $W_E^{\mathrm{bnd}}(N; \mathcal{A}_{\alpha_*}) = \emptyset$, whereas in $\mathcal{A}_{\alpha_*}$ we have $W_E^{\mathrm{bnd}}(N; \mathcal{A}_{\alpha_*}) = Y \neq \emptyset$. Worse, because $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ is **not** prefix-independent, turning $Y_\alpha$ into color-$0$ $\varepsilon$-sinks does **not** remove the $+1$ increment cost of an $i$-edge $(v, y)$ from $v \in V_A \setminus Y_\alpha$ into $y \in Y_\alpha$. Thus Adam can break $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ in $\mathcal{A}_\alpha$ by taking an $i$-edge into $Y_\alpha$, even though entering $Y_\alpha$ wins the prefix-independent objective $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ for Eve!
2. **Failure at limit ordinals on countable infinite-branching arenas:** Without taking $\mathrm{Attr}_E^{\mathcal{A}}(\bigcup_{\alpha < \lambda} Y_\alpha)$ at limit ordinals $\lambda$, an Adam vertex $s \in V_A$ with infinitely many $i$-edges $(s, b_k)$ into $b_k \in Y_{k+1}$ ($k \in \mathbb{N}$) has all its successors inside $Y_\omega = \bigcup_{k < \omega} Y_k$, yet still fails $W_E^{\mathrm{bnd}}(0; \mathcal{A}_\omega)$ (every outgoing edge costs $1 > 0$), causing Lemma 4 to halt at $\alpha_* = \omega$ missing $s$.

#### Explicit Counterexamples (Verified by Script)
- **Counterexample 2a (3-vertex finite arena, $d = 2$ or `CostBüchi` $d = 1$, $N = 0$):**
  $$V = \{y, v, w\},\quad y \in V_E\; (c=0): y \xrightarrow{\varepsilon} y;\quad v \in V_A\; (c=1): v \xrightarrow{i} y,\; v \xrightarrow{\varepsilon} w;\quad w \in V_E\; (c=0): w \xrightarrow{\varepsilon} v.$$
  - **True winning region:** $W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, 0)) = W_E(\mathrm{CostB\ddot{u}chi}(F, 0)) = \{y, v, w\}$. From $v$, if Adam takes $v \xrightarrow{i} y$, the suffix from $K = 1$ stays at $(y, 2) \in F$ with cost $0$; if Adam takes $v \xrightarrow{\varepsilon} w$, the play cycles $v \xrightarrow{\varepsilon} w \xrightarrow{\varepsilon} v$ with cost $0$ and color $0$ infinitely often.
  - **What `PROOF.md` Lemma 4 and `verify.py` produce:**
    - $\alpha = 0$: $Y_0 = \emptyset$, $W_0 = \{y\}$ (from $v$, Adam breaks $\mathrm{BndCostB\ddot{u}chi}_{\mathcal{M}}(F, 0)$ via $v \xrightarrow{i} y$ incurring cost $1 > 0$ on $[0, 1]$), so $Y_1 = \{y\}$.
    - $\alpha = 1$: $\mathcal{A}_1 = \mathcal{A}_0$ (since $y$ was already a color-$0$ $\varepsilon$-sink!), so $W_1 = W_E^{\mathrm{bnd}}(0; \mathcal{A}_1) \setminus \{y\} = \emptyset$. Lemma 4 **halts at $\alpha_* = 1$ with $Y = \{y\} \subsetneq \{y, v, w\}$**!
  - Confirmed directly on `verify.py`: both `verify.solve_cost_parity_n_proof(..., d_even=2, bound_n=0)` and `verify.solve_cost_buchi_positional(..., max_n=0)` return `{'y'}` instead of `{'y', 'v', 'w'}`. Moreover, in a 500-trial random sweep ($d = 2, N = 0$), `verify.solve_cost_parity_n_proof` also failed naturally on a 6-vertex random arena (returning `{2, 3, 5}` instead of `{0, 1, 2, 3, 4, 5}`).
  - *(Why `verify.py`'s existing test suite missed this: `verify.py` only tested `solve_cost_parity_full_proof` and `solve_cost_buchi_positional` with large `max_n`, never comparing `solve_cost_parity_n_proof` / `solve_unif` at fixed $N$ against an exact fixed-$N$ oracle. For a finite arena's union over $N$, the spurious $+1$ cost of an $i$-edge into a color-$0$ sink is masked when $N$ is bumped to $N + 1$.)*

- **Counterexample 2b (Countable infinite-branching arena, limit ordinal $\omega$, $d = 2$, $N = 0$):**
  - $b_0 \in V_E$ ($c = 0$): $b_0 \xrightarrow{\varepsilon} b_0$.
  - For each $k \ge 1$: $d_k \in V_A$ ($c = 1$) with unique edge $d_k \xrightarrow{i} b_{k-1}$; $b_k \in V_A$ ($c = 0$) with edges $b_k \xrightarrow{\varepsilon} b_k$ and $b_k \xrightarrow{\varepsilon} d_k$.
  - $s \in V_A$ ($c = 1$) with $i$-edges $s \xrightarrow{i} b_k$ for all $k \ge 0$.
  - Under `PROOF.md` Lemma 4 at $N = 0$: $Y_k = \{b_0, d_1, \dots, b_{k-1}, d_k\}$ for every finite $k \ge 1$ ($b_k$ cannot enter $W_{k-1}$ before $d_k \in Y_k$ because $b_k \xrightarrow{\varepsilon} d_k \xrightarrow{i} b_{k-1}$ incurs cost $1$ from $d_k$; once $d_k \in Y_k$, $b_k$ enters $W_k$ and pulls in $d_{k+1}$ via $\mathrm{Attr}_E$). At $\lambda = \omega$, $Y_\omega = \bigcup_{k<\omega} Y_k = V \setminus \{s\}$. Because every edge out of $s$ is an $i$-edge into $Y_\omega$, $s \notin W_E^{\mathrm{bnd}}(0; \mathcal{A}_\omega)$, so $W_\omega = \emptyset$ and Lemma 4 halts at $\alpha_* = \omega$ missing $s \in W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, 0))$.

#### Exact Fix (Subarena Restriction + Limit-Ordinal Attractor Closure)
In **Lemma 4** (`PROOF.md` L154–166) and the **$d = 1$ `CostBüchi` specialization** (`PROOF.md` L202):
1. Maintain $\mathrm{Attr}_E^{\mathcal{A}}(Y_\alpha) = Y_\alpha$ at **every** ordinal (including limit ordinals):
   - $Y_0 := \emptyset$.
   - For a limit ordinal $\lambda$: set $Y_\lambda^{<} := \bigcup_{\alpha < \lambda} Y_\alpha$, $Y_\lambda := \mathrm{Attr}_E^{\mathcal{A}}(Y_\lambda^{<})$, and record the limit attractor layer $A_\lambda^{\lim} := Y_\lambda \setminus Y_\lambda^{<}$ with its positional attractor strategy toward $Y_\lambda^{<}$.
2. Replace sink-modification $\mathcal{A}_\alpha$ by **subarena restriction** $\mathcal{A} \setminus Y_\alpha$ (deleting $Y_\alpha$ and all incident edges). Because $Y_\alpha$ is attractor-closed:
   - Every $v \in V_E \setminus Y_\alpha$ has no edge into $Y_\alpha$ (so all its edges remain in $\mathcal{A} \setminus Y_\alpha$).
   - Every $v \in V_A \setminus Y_\alpha$ has at least one edge into $V \setminus Y_\alpha$ (otherwise $v \in \mathrm{Attr}_E^{\mathcal{A}}(Y_\alpha) = Y_\alpha$).
   Thus $\mathcal{A} \setminus Y_\alpha$ is a valid dead-end-free cost arena.
3. Set $W_\alpha := W_E^{\mathrm{bnd}}(N; \mathcal{A} \setminus Y_\alpha)$. If $W_\alpha = \emptyset$, halt at $\alpha_* := \alpha$. Otherwise set $Y_{\alpha+1} := \mathrm{Attr}_E^{\mathcal{A}}(W_\alpha \cup Y_\alpha)$ and $A_\alpha := Y_{\alpha+1} \setminus (W_\alpha \cup Y_\alpha)$.
4. **Correctness on $V \setminus Y$:** At halt, $W_E^{\mathrm{bnd}}(N; \mathcal{A} \setminus Y) = \emptyset$ holds **literally**, so Lemma 3(2) applies directly to $\mathcal{A} \setminus Y$. Since $Y$ is attractor-closed, Eve has no move from $V \setminus Y$ into $Y$, so Adam's winning strategy in $\mathcal{A} \setminus Y$ is legal and winning in $\mathcal{A}$.
5. **Correctness on $Y$:** $Y$ partitions uniquely into $\bigsqcup_{\alpha < \alpha_*} (W_\alpha \sqcup A_\alpha) \sqcup \bigsqcup_{\lambda \le \alpha_* \text{ limit}} A_\lambda^{\lim}$ (indexed by $\gamma(v) = \min\{\gamma \le \alpha_* : v \in Y_\gamma\}$). Play $\sigma_{N,\alpha}$ from Lemma 2 on $Z(\mathcal{A} \setminus Y_\alpha)$ for $v \in W_\alpha$, and the respective positional attractor strategies on $A_\alpha$ (toward $W_\alpha \cup Y_\alpha$) and $A_\lambda^{\lim}$ (toward $Y_\lambda^{<}$), keeping $\mu_0$ only when $v, v' \in W_\alpha$ for the same $\alpha$ and resetting to $m_0(v')$ otherwise. Any Adam edge removed in $\mathcal{A} \setminus Y_\alpha$ enters $Y_\alpha$, strictly dropping $\gamma(v_k)$ and resetting memory to $m_0(v')$. By well-foundedness of ordinals, $\gamma(v_k)$ stabilizes at a successor $\alpha_0 + 1$ (it cannot stay in $A_\lambda^{\lim}$ forever), exits $A_{\alpha_0}$ in finitely many steps, and remains in $W_{\alpha_0}$ forever with memory initialized at $m_0(v_{K'})$.

*(Note on Main Theorem's outer fixpoint $X_\alpha$, `PROOF.md` L181–195: once Lemma 4 is fixed, sink-modification in $X_\alpha$ actually does not fail—even at limit ordinals—because $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ is prefix-independent, so any 1-step entry into $X_\alpha$ wins for $N = 0$. Nevertheless, migrating $X_\alpha$ to subarena restriction $\mathcal{A} \setminus X_\alpha$ with limit attractor closure as well is recommended so §§4–5 use a single uniform construction.)*

---

### Required Fix #3: `verify.py` Updates, Dead Code Cleanup, and Fixed-$N$ Regression Tests

1. Update `solve_cost_parity_n_proof` (`verify.py` L398–454) and `CostBüchi` `solve_unif` (`verify.py` L656–711) — and optionally `solve_cost_parity_full_proof` (L457–525) — to use **subarena restriction** $\mathcal{A} \setminus Y_\alpha$ instead of `make_sink_modified` (L386–395).
2. Fix the docstring typo on `verify.py` L399 (`"Exact Lemma 3 slice decomposition"` $\to$ `"Exact Lemma 4 slice decomposition"`).
3. Remove the three completely unused dead helper functions inside `solve_cost_buchi_positional`: `attr_eps` (L534–554), `cattr` (L556–578), and `solve_bnd` (L580–600).
4. Add regression tests covering both audit catches:
   - Counterexample 2a (`{y, v, w}` at $N = 0$): test `solve_cost_parity_n_proof(..., d_even=2, bound_n=0)` directly AND `solve_cost_buchi_positional(..., max_n=0)`, verifying both return `{'y', 'v', 'w'}`.
   - Compare `solve_cost_parity_n_proof` at fixed $N \in \{0, 1, 2\}$ on random arenas against an independent exact fixed-$N$ parity-game solver for $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$.
   - Counterexample 1 (3-vertex cycle $v_0(1) \xrightarrow{i} v_1(2) \xrightarrow{i} v_2(0) \xrightarrow{\varepsilon} v_0(1)$ at $N = 1$): verify $0 \notin W_E(\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, 1))$ and that the half-open $[0, 2)$ witness triggers while closed $[k_0, k_1]$ never does.

---

## 4. Verification Runs & Independent Zero-Shared-Code Audit

### 4.1 Target Verifier Execution
Command:
```
.venv/bin/python -B -W error -u targets/chatterjee-csl2013.181-cost-parity-finite-memory/verify.py
```
Result: exited with code `0` (`AST_CLEAN_OK`, `FSTTCS12_FIG1_OK`, `CSL13_EX8_TRUNCATED_OK`, `TRAPS_AND_MULTISLICE_OK`, `GATE1_REGRESSIONS_OK`, `RANDOM_COST_PARITY_OK cp=40 cb_positional=15`, `ALL_CHECKS_PASSED`). As explained in §3, the existing suite passed only because it never tested fixed-$N$ `solve_cost_parity_n_proof` or `solve_unif` against a fixed-$N$ oracle.

### 4.2 Independent Zero-Shared-Code Check (`/tmp/independent_cost_parity_audit.py`)
Wrote an independent solver from source definitions (independent Zielonka min-parity solver, independent exact fixed-$N$ parity-game oracle for $\mathrm{CostB\ddot{u}chi}_{\mathcal{M}}(F, N)$ using explicit counter $0 \dots N$ + priority-$1$ overflow reset, and independent subarena-restriction implementation of the fixed Lemma 4).

Command:
```
.venv/bin/python -B -W error -u /tmp/independent_cost_parity_audit.py
```
Observed output (exit code `0`):
- `BUG_1_REPRODUCED`: 3-vertex cycle has **no** closed $[k_0, k_1]$ with $m_j < d$ and $\mathrm{Cst} = 2$, while half-open $[0, 2)$ matches immediately.
- `BUG_2A_REPRODUCED_AND_FIX_VERIFIED`: on `{y, v, w}` ($d = 2, N = 0$), `verify.solve_cost_parity_n_proof` returns `{'y'}`, whereas both the exact fixed-$N$ oracle and the fixed subarena-restriction Lemma 4 return `{'y', 'v', 'w'}`. (Also confirmed `verify.solve_cost_buchi_positional(..., max_n=0)` returns `{'y'}`.)
- `BUG_2B_LIMIT_ORDINAL_VERIFIED`: on the $K = 5$ truncation of Counterexample 2b, $Y_k$ grows as $2k$ ($2, 4, 6, 8, 10$), and at $Y_\omega = V \setminus \{s\}$, sink-modified $W_\omega = \emptyset$ (misses $s$), whereas $\mathrm{Attr}_E(Y_\omega) = V$.
- `FIXED_LEMMA4_EXACT_MATCH_OK`: **100% agreement** between the fixed subarena-restriction Lemma 4 and the independent exact fixed-$N$ parity-game oracle across **150 random `(arena, N)` pairs** ($d \in \{2, 4\}$, $N \in \{0, 1, 2\}$), plus an additional **500/500** exact match on random arenas ($d = 2, N = 0$) during which `verify.solve_cost_parity_n_proof` failed on 1/500.

---

## 5. Minor Non-Blocking Polish Items in `PROOF.md`

1. **`PROOF.md` L116 (Lemma 2(1), Parity Case 2):** *"after the last occurrence of any color $< c^*$, any visit to $c^*$ sets $m = c^*$"* — slightly imprecise if $m$ is still some odd color $< c^*$ left over from before the last color $< c^*$. Refine to: after the last occurrence of any color $< c^*$, pick a subsequent visit to $F$ (where $m = d$); then the next visit to $c^*$ sets $m = c^*$, and no even color $< c^*$ ever appears afterward, so $m = c^* < d$ forever, contradicting infinitely many visits to $F$.
2. **`PROOF.md` L130 (Lemma 2(2)):** Reuses the symbol $\beta_*$ for the stabilized ordinal along a play, colliding with the halting ordinal $\beta_*$ from L100; rename to $\beta_0$.

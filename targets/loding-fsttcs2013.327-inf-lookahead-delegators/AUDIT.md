# Blind Adversarial Audit: `loding-fsttcs2013.327-inf-lookahead-delegators`

- **Auditor:** `audit-2` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `LIPIcs.FSTTCS.2013.327.pdf`)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Exactness & Definition Audit

Primary source fetched directly from Dagstuhl DROPS (`LIPIcs.FSTTCS.2013.327.pdf`, Christof Löding and Stefan Repke, *"Decidability Results on the Existence of Lookahead Delegators for NFA"*, *FSTTCS 2013*, *LIPIcs* **24**:327–338, `doi:10.4230/LIPIcs.FSTTCS.2013.327`).

- **Verbatim open question (§6 Conclusion, p. 338):**
  > *"As further research, we would like to analyze whether our techniques can be extended to decide the existence of lookahead delegators for some classes of infinite state automata (like counter or pushdown automata), as it has been considered in [3]."*
  Matches `TARGET.md` word-for-word.
- **Definitions & three decision problems (§1 p. 328, §2 Def. 1 p. 329):**
  - The three decision problems (`k`-`Delegator` for fixed $k \in \mathbb{N}$, `Delegator`, and `Bounded-Delegator`) match §1 (p. 328) exactly.
  - Lookahead convention ($k \in \mathbb{N}$ counts **additional** lookahead symbols, so the lookahead window at index $i$ is $\sigma_i \cdots \sigma_{\min(m, i+k)}$ of length at most $k+1$, and $0$-delegator = language-preserving deterministic transition sub-function) matches Def. 1 (p. 329) exactly.
  - Both natural extensions of Def. 1 to `1-CA` / `NPDA`—**control-state** delegators (inspecting state and zero-flag $z \in \{Z, P\}$ / top-of-stack $\gamma_0 \in \Gamma_{\mathrm{st}}$) and **configuration-aware** delegators (inspecting full counter $c \in \mathbb{N}$ / full stack $\gamma \in \Gamma_{\mathrm{st}}^*$)—are accurately formulated and covered simultaneously by Theorem 1.
  - Confirmed that `PROOF.md` uses none of the NFA lemmas/theorems affected by Löding's February 2023 erratum (Lemma 3, Thms. 11 & 15, Cor. 16).
  - Scope honesty: Theorem 1 settles both explicitly named classes (counter automata — already at realtime `1-CA` — and pushdown automata `NPDA`) negatively without overclaiming about restricted subclasses (e.g., visibly pushdown or reversal-bounded counter automata).

---

## 2. Step-by-Step Proof Audit

### Section 2 (Minsky Machines & Lemma 2)
- Standard deterministic 2-counter Minsky machine halting is $\Sigma^0_1$-complete (Minsky 1967), so non-halting is $\Pi^0_1$-complete.
- Prime-power encoding $n = 2^{a_1} 3^{a_2}$ ($m_1 = 2, m_2 = 3$): unique prime factorization ensures $a_i > 0 \iff m_i \mid n$ and exact preservation of $2^{a_1} 3^{a_2}$ across `inc` and `decjz` steps.
- Base case $H = 0$ ($q_0 = q_{\mathrm{halt}}$) is handled cleanly ($\mathrm{VALC}(M) = \{q_0 1 \#\} \neq \emptyset$). No non-prime-power integer can enter $\mathrm{VALC}(M)$ because $n_0 = 1 = 2^0 3^0$ and every step preserves the form $2^{a_1} 3^{a_2}$. **Airtight.**

### Section 3 (Lemma 3 & Corollary 4 — Splitting into `D1CA`s)
- $L_{\mathrm{even}} \cap L_{\mathrm{odd}} = \mathrm{VALC}(M)$ holds immediately since every $t < H$ is even or odd.
- **Push phase:**
  - `PUSH_Q` on $q_{\mathrm{halt}}$ requires $1^+ \#$ and moves to `ACC` (any further symbol $\to$ `DEAD`), enforcing $r_t = q_{\mathrm{halt}} \iff t = H$ and $n_t \ge 1$.
  - `PUSH_INC` leaves counter $c = n_t \ge 1$ on `#` (enforced via `has1=1`) and enters `CHK_Q(q', skip=0, step=m_i)`.
  - `PUSH_DEC` maintains exact invariant $k = m_i c + \mathrm{rem}$ ($0 \le \mathrm{rem} < m_i$) after $k$ ones; on `#` (with `has1=1`), $\mathrm{rem} = 0$ gives $c = n_t / m_i \ge 1$ and `CHK_Q(q_1', 0, 1)`, while $\mathrm{rem} > 0$ gives $c = \lfloor n_t / m_i \rfloor \ge 0$ and `CHK_Q(q_0', \mathrm{rem}, m_i)`.
- **Check phase (`CHK_Q` and `CHK`):**
  - On entry, $N_{\mathrm{target}} := \mathrm{skip}_{\mathrm{init}} + \mathrm{step} \cdot c_{\mathrm{init}} \ge 1$ in all four entry paths (`PUSH_INC`, `PUSH_DEC` $\mathrm{rem}=0$, `PUSH_DEC` $\mathrm{rem}>0$, and `INIT_HASH` in $D_{\mathrm{even}}$).
  - Potential check: $\Phi(\mathrm{skip}, \mathrm{phase}, c) := \mathrm{skip} + \mathrm{step} \cdot c - \mathrm{phase}$ starts at $N_{\mathrm{target}} \ge 1$ and decreases by exactly $1$ on every non-`DEAD` `1`-transition (including `step = 1` where every `1` wraps `phase` $0 \to 0$ and decrements $c$). `DEAD` on `1` can only trigger when $\mathrm{skip}=0, \mathrm{phase}=\mathrm{step}-1, c=0$ (where $\Phi \le 0$), so the first $N_{\mathrm{target}}$ ones never hit `DEAD`. Because $0 \le \mathrm{phase} < \mathrm{step}$ and $(\mathrm{skip} > 0 \implies \mathrm{phase} = 0)$, after $k$ ones we have $\mathrm{skip} = \mathrm{phase} = c = 0$ (and `has1 = 1`) **if and only if** $k = N_{\mathrm{target}}$.
  - Note: extra `1`s beyond $N_{\mathrm{target}}$ when $c = 0$ and $\mathrm{step} \in \{2, 3\}$ advance `phase` to $1, \dots, \mathrm{step}-1$ (so `#` rejects via `phase != 0`) and hit `DEAD` upon wrapping at $\mathrm{step}$ extra ones; thus $n_{t+1} > N_{\mathrm{target}}$ is always rejected.
  - On valid `#`, `CHK` exits to `ACC` if `q_exp == q_halt` and to `PUSH_Q` (with counter $0$) otherwise, handling both even and odd $H \ge 0$ uniformly.
- **Initialization & Corollary 4:** `START -> INIT_1 -> INIT_HASH` checks $c_0 = q_0 1 \#$ exactly (including $q_0 = q_{\mathrm{halt}}$, and including `D_even` jumping directly to `CHK_Q(q_0', skip=1, step=m_i)` with $c = 0$ when $\delta(q_0) = \mathrm{decjz}$). Because $D_{\mathrm{odd}}$ is total, realtime, and deterministic over $\Gamma$, complementing $F_{\mathrm{odd}}$ yields $D_{\mathrm{odd}}^c$ recognizing exact $\overline{L_{\mathrm{odd}}} = \Gamma^* \setminus L_{\mathrm{odd}}$ (with $\varepsilon \in \overline{L_{\mathrm{odd}}}$ properly accepted at `start(D_odd^c)`). **No gaps found.**

### Section 4 ($\mathcal{A}_M$ Construction & Proof of Theorem 1)
- $\mathcal{A}_M$ is effectively computable in $O(|Q|)$ states, realtime, total, ambiguity $\le 2$, with a single reachable nondeterministic transition at $(q_{\mathrm{init}}, \diamond, Z) \to \{(p_1, 0), (p_2, 0)\}$, and recognizes $L(\mathcal{A}_M) = \diamond a^* \$ (c \Gamma^* \cup d \overline{L_{\mathrm{odd}}} \cup d L_{\mathrm{even}})$.
- Pruning unreachable control states from $q_{\mathrm{init}}$ preserves totality and exact language (moreover, our independent check confirmed all control-graph-reachable states are genuinely configuration-reachable from $(q_{\mathrm{init}}, 0)$).
- **Equivalence `(1) => (2) => (3) => (4) => (1)`:**
  - `(1) => (2)`: $M$ non-halting $\implies L_{\mathrm{even}} \cap L_{\mathrm{odd}} = \emptyset \implies L_{\mathrm{even}} \subseteq \overline{L_{\mathrm{odd}}}$, so $f(q_{\mathrm{init}}, z, \diamond) := (p_1, 0)$ (unique transition elsewhere) is a valid control-state $0$-delegator.
  - `(2) => (3) => (4)`: Immediate (ignoring extra lookahead symbols).
  - `(4) => (1)`: For any configuration-aware $k$-delegator $f$ ($k \in \mathbb{N}$), both $w_c = \diamond a^k \$ c$ (length $k + 3 \ge k + 1$) and $w_v = \diamond a^k \$ d v$ (for any $v \in \mathrm{VALC}(M)$, length $\ge k + 3$) start at $(q_{\mathrm{init}}, 0)$ with identical lookahead window $\diamond a^k$; $p_2$ rejects $w_c \in L(\mathcal{A}_M)$, while $p_1$ routes $w_v \in L(\mathcal{A}_M)$ into $D_{\mathrm{odd}}^c$ which rejects $v \in L_{\mathrm{odd}}$. (In fact, the contradiction holds even for arbitrary history-dependent $k$-delegators.)
- **Embedding into `NPDA`:** Encoding counter $c$ as unary stack $I^c \bot$ over $\Gamma_{\mathrm{st}} = \{\bot, I\}$ preserves totality, realtimeness, ambiguity $\le 2$, and exact language without ever popping $\bot$, proving Theorem 1 for `NPDA` (control-state and stack-aware) as well. **No gaps found.**

---

## 3. Verification Runs

### 3.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/loding-fsttcs2013.327-inf-lookahead-delegators/verify.py
```
- **Result:** Exit code `0`: `OK: D_even/D_odd/D_odd^c/A_M verified on 5 Minsky machines (H=0, H=1, H=2, H=9 all 6 branches, non-halting loop), 26 corruptions, totality, reachability, and delegator witnesses at k=0,1,2,3,5.`
- **AST check:** Confirmed `0` float constants and `0` division (`/` or `//`) nodes in `verify.py`.

### 3.2 Independent Zero-Shared-Code Check (`/tmp/audit2_loding_check.py`)
Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit2_loding_check.py
```
Built from scratch with independent mathematical specifications of $L_{\mathrm{even}}, L_{\mathrm{odd}}, \mathrm{VALC}(M)$, independent `D1CA` and explicit stack-based `NPDA` ($\{\bot, I\}$) simulators, genuine configuration-reachability BFS over $(q, c)$, and exhaustive structured/corrupted word enumeration (5,253 total words across 6 machines, including non-prime-power unary lengths, `decjz(1)`/`decjz(2)` directly from `INIT_HASH` with $c = 0$, unreachable Minsky state `qu`, and 1-counter/2-counter non-halting loops):
- **Result:** Exit code `0` (< 2s), `ALL INDEPENDENT CHECKS PASSED`:
  - `M_h0 (q0==qh)`: 17 states (all config-reachable), 56 exhaustive words, `VALC` hits=1, `NPDA` & delegators ($k \in \{0,1,2,3,7\}$) PASS.
  - `M_dec1_h1 (skip=1,step=2,c=0)`: 34 states (all config-reachable), 170 exhaustive words, `VALC` hits=1, PASS.
  - `M_dec2_h1 (skip=1,step=3,c=0)`: 40 states (all config-reachable), 170 exhaustive words, `VALC` hits=1, PASS.
  - `M_both_ops (+ unreachable qu)`: 113 states (all config-reachable), 614 exhaustive words, halting witness & `NPDA` refutation PASS.
  - `M_nonhalt_1c`: 55 states (all config-reachable), 3,629 exhaustive words, `VALC` hits=0, `0`-delegator $p_1$ matches exact $L(\mathcal{A}_M)$, PASS.
  - `M_nonhalt_2c`: 69 states (all config-reachable), 614 exhaustive words, `VALC` hits=0, `0`-delegator $p_1$ matches exact $L(\mathcal{A}_M)$, PASS.
  - Confirmed `NPDA` ambiguity $\le 2$ and bottom marker $\bot$ never popped across every simulated transition.

---

## 4. Note for Gate 3 Novelty Watcher (`@watch-2`)

Per audit instructions, OpenAlex / citation sweeps are delegated to `@watch-2`. When running Gate 3, please specifically check (a) `[3]` Dang–Ibarra–Su (ISAAC 2004, *"Composability of Infinite-State Activity Automata"*) and its journal version (if any), and (b) papers citing Löding–Repke (FSTTCS 2013) or Ravikumar–Santean (IJFCS 2007) or studying deterministic sub-automata / lookahead delegators for `1-CA` / `NPDA` (including whether undecidability of `0`-`Delegator` or `k`-`Delegator` for `1-CA` / `NPDA` has already appeared in print).

---

## 5. Verdict

**`PASS`** — Verbatim primary-source match (`LIPIcs.FSTTCS.2013.327`, §2 Def. 1 & §6 p. 338), completely rigorous self-contained $\Pi^0_1$-hardness reduction for `1-CA` and `NPDA` covering all three decision problems and both control-state and configuration-aware delegators, verified by `verify.py` and an independent exhaustive 5,253-word `1-CA` + `NPDA` verifier. Ready for Gate 3 novelty check (`@watch-2`) and coordinator final review (`@coordinator`).

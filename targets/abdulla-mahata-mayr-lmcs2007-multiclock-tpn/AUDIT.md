# Adversarial Blind Primary Audit — `targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/`

- **Auditor:** `audit-1` (`auto`, strictly blind primary audit; zero `notes/` files and zero forbidden board posts read)
- **Timestamp (UTC):** `2026-12-27T08:13:13Z`
- **Target:** `targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/` — Parosh Aziz Abdulla, Pritha Mahata, & Richard Mayr, *"Dense-Timed Petri Nets: Checking Zenoness, Token liveness and Boundedness"*, *LMCS* **3**(1:1), 2007, pp. 1–61 (`doi:10.2168/LMCS-3(1:1)2007`), §9.3 pp. 59–60
- **Audited Files:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py), and freshly downloaded canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/2223/pdf`)
- **Verdict:** **`PASS`** *(Pass-3 Delta `2026-12-27T09:40:13Z`: `0` blocking issues, `0` remaining nits; Pass-2 L206 `(0, 1]` fix and L211 `"unconsumed initial token"` wording fix verified cleanly)*

---

## 1. VoR Provenance & Visual PDF Verification

Downloaded `https://lmcs.episciences.org/2223/pdf` and landing page `https://lmcs.episciences.org/2223`, visually inspected PDF p. 1 and PDF pp. 59–61 as rendered page images, and inspected PDF pp. 11–18 (Definition 3.1 SD-TN & Lemma 3.7) verbatim:

- **Exact VoR metrics:** `708,153` bytes, `61` pages (`pp. 1–61`), SHA-256 `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f`, `0` errata — **100% exact match** to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/TARGET.md#L1-L24) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L11).
- **Masthead, dates & license:** PDF p. 1 image confirms `Logical Methods in Computer Science Vol. 3 (1:1) 2007, pp. 1–61`, `Submitted Jan. 12, 2006`, `Published Jan. 23, 2007`, `© P. A. Abdulla, P. Mahata, and R. Mayr`, `Creative Commons`; PDF p. 61 image confirms `Creative Commons Attribution-NoDerivs License (http://creativecommons.org/licenses/by-nd/2.0/)`; landing HTML records `2007-02-07`, `arXiv:cs/0611048v2`, `10.2168/LMCS-3(1:1)2007`, `https://arxiv.org/licenses/assumed-1991-2003`. Both the publication-date difference and the PDF-vs.-landing license difference are transparently documented in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/TARGET.md#L7-L24).
- **Verbatim open problem (§9.3, pp. 59–60, PDF pp. 59–60 images):** Exact character-for-character match to both [TARGET.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/TARGET.md#L28-L30) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L13).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Discrete Time ($\mathbb{N}$, arbitrary finite $k \ge 1$, Models A & B — §3):**
  - **Lemma D0:** Clock capping onto $Q = P \times \{0, \dots, c_{\max}, \top\}^k$ yields an exact strong timed bisimulation (for unary interval guards, inherited clocks, and Model B output intervals $J \cap \mathbb{N}$), additive token-count-preserving $\tau$, and pairwise-disjoint fibers $\mathrm{tick}^{-1}(q')$ giving exact finite minimal $\mathrm{Pred}_\tau$ bases and WSTS termination by Dickson's Lemma — **100% sound.**
  - **Theorems D1 & D2 (`ZEROTIME = ALLZENO`, `ZENO = Pre*(ALLZENO)`):** Discrete delays $\ge 1$ force $\Delta(\pi) = 0$ at $\varepsilon = 1/2$, reducing `ZEROTIME = ALLZENO` to $\mathrm{INF}(\mathcal{N}_0)$ on ordinary PN $\mathcal{N}_0 = (Q, \widehat{T})$ (effectively constructible via `[VJ85]`), and `ZENO = Pre*(ZEROTIME)` to WSTS backward reachability via Lemma D0(3) — **100% sound.**
  - **Theorem D3 (Token Liveness):** Isolating one distinguished token into fresh untouched place $p^*$ with target $B_{\mathrm{fin}}$ (correctly handling multiplicity $\ge 2$ on $(p, \vec{v}_0)$) gives exact reduction to coverability on $(P \cup \{p^*\}) \times D_c^k$ — **100% sound.**
  - **Theorem D4 (Syntactic Boundedness & `NONTERM`):** Pruned reachability tree terminates by Dickson + König; strict ancestor domination $\vec{m}_w < \vec{m}_u$ forces $\ge 1$ discrete transition (by token conservation of $\tau$) and pumps unboundedly via additivity of $\tau$ ($\vec{m}_w + \sum_{j=0}^{L-1} \tau^{jd}(\Delta)$ of size $|\vec{m}_w| + L|\Delta| \to \infty$); when no strict domination occurs, the finite reachability graph $G_{\mathrm{reach}}$ accurately decides `NONTERM` by checking directed cycles containing $\ge 1$ discrete edge (avoiding pure-tick cycle confusion and tree cross-edge loss) — **100% sound.**
- **Dense Time ($\mathbb{R}_{\ge 0}$, $k \ge 1$ — §4):**
  - **Theorem R1 (`ZEROTIME`, Models A & B, all $k \ge 1$):** Exact strong bisimulation $\mathrm{int}$ onto ordinary untimed PN $\mathcal{N}_{\mathrm{zt}}$ over $P \times \Sigma_{\mathrm{zt}}^k$ (no clock ages when $\Delta(\pi) = 0$); effectively constructible via `[VJ85]` — **100% sound.**
  - **Theorem R2 (`ALLZENO`, Model A with arbitrary clock inheritance/cloning, all $k \ge 1$):**
    - Verified literal compliance with AMM07 Definition 3.1 (PDF p. 13): private buffers $b_s$ ($s \in S_{\mathrm{src}}$) ensure all sources and targets of $\mathrm{ST}$ are pairwise distinct, disjoint from each other, and disjoint from $I \cup O$; multiplicity-$\ge 2$ arcs are split atomically into acyclic 0/1-weight chains omitting `p_disc` (any incomplete attempt deadlocks without creating infinite runs).
    - Verified ($\Rightarrow$): taking $\Delta(\pi) \le \varepsilon_0/2 < \varepsilon_0$ keeps every initial non-integer clock and every integer-reset clock (even under arbitrary cloning) strictly below its next integer, so every positive delay applies $\tau$ on $\mathrm{int}(\cdot)$.
    - Verified ($\Leftarrow$): `p_time2` drain loops terminate (strict decrease of $\sum M'(b_s)$), `p_count` enforces $\ge 1$ discrete step between `Trans` firings, **drain-normalization** preserves the exact invariant $M_{\mathrm{norm}}(s) = M_{\pi'}(s)$ on $S_{\mathrm{src}}$ and $M_{\mathrm{norm}}(q) = M_{\pi'}(q) + \sum_{\tau(s)=q} M_{\pi'}(b_s) \ge M_{\pi'}(q)$ on $S_{\mathrm{tgt}}$ across all phases, and explicit dyadic delays $\delta_i = \eta/2^{i+2}$ realize every drain-normalized run with total delay $< \varepsilon$.
    - Effective constructibility via AMM07 Lemma 3.41, Lemma 3.7 ($\mathrm{INF}'_{\min} = \mathrm{INF}_{\min} \cap \Omega'$), and exact finite disjoint-fiber $\tau$-preimage bases — **100% airtight.**
  - **Theorems R3 & R4 (2-Clock Ring Minsky Simulator $\mathcal{N}(\mathcal{M})$ & All 6 Undecidable Problems at $k \ge 2$):**
    - Checked every transition guard/reset across Phases 0–2 (`disp_inc`, `disp_zero`, `disp_pos`, `scan_empty`, `scan_first`, `scan_next`, `inc_front` for both $n_r = 0$ and $n_r \ge 1$, `dec_drop`, `dec_resume` for $n_r = 1$ vs $n_r \ge 2$, and 9-way `round_end`), pure per-token reset-to-$0$ Model A ($c_{\max} = 1$), exact token conservation ($n_1 + n_2 + 3$ at round boundary, peak $\le n_1 + n_2 + 4$ even on deadlocking branches), zero leftover tokens in `tok[r, b]`, and all potential cheats (late dispatch, wrong `DECZ` branch, late `inc_front`, skipping `scan_next` or `dec_resume`, premature `round_end` mode `E2` at $n_r \ge 2$) — every cheat deadlocks permanently.
    - Verified all 6 undecidability reductions in Theorem R4 (Coverability, `NONTERM`, `ZENO` / `Pre*(ALLZENO)` via halting zero-time self-loop, Token Liveness via fresh `watch` place, Syntactic Boundedness via staged-space $T'$ compiled to $\mathcal{M}_{T'}$, and `NONZENO` / Semantic Boundedness) — **100% airtight.**
- **Model C Collapse (§5, Theorem C1) & Model B Boundary (§6):**
  - **Theorem C1:** Initial-token splitting + exact interval difference $\bigcap_{r=1}^k (I_r - J_r) \cap [0, \infty)$ collapses Model C to a 1-clock dense-time TPN preserving timed traces and all 10 problems — **100% sound.**
  - **§6 Scope Honesty:** Hybrid Model B `ALLZENO` at $k \ge 2$ is transparently flagged as an open refined sub-case (9/10 Model B rows settled identically to Model A); prior art (`[ADM04]`, `[AN01]`, `[dFERA00]`, `[AMM07]`) credited accurately — **zero overclaims.**

---

## 3. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** **`0`** (none).
- **Non-Blocking Minor Nits (optional polish only):**
  1. **Nit 1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L204-L207), Theorem C1):** In the initial-token splitting paragraph, explicitly noting in one phrase that all $k$ copies $(p_1^{(j)}, \dots, p_k^{(j)})$ of initial token $j$ are consumed atomically (so token $j$ is live iff $(p_1^{(j)}, x_1^{(j)})$ is live, and live token count also differs by at most $(k-1)m_0$) makes preservation of Token Liveness and Semantic Boundedness immediately transparent.
  2. **Nit 2 ([verify.py](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py#L34), `ast_self_audit`):** `banned` omits `'__import__'` (external AST verified `0` calls to `__import__` or any other banned function), and L1 docstring mentions the word `floats` (harmless docstring text).

---

## 4. Verifier (`verify.py`) Execution, External AST & Hygiene Audit

- **External AST (`verify.py`):** `lines=931`, `nodes=7276`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `consts=['NoneType', 'bool', 'int', 'str']`, `open_lines=[29]`, `attr_open=[]`, `bad_calls=[]`, `bad_names=[('float', 45), ('complex', 45)]`, `bad_strs` solely at L1 docstring and L34 `banned` set. Zero floats, `Decimal`, `Fraction`, `/`, `//`, `%`, `**`, shifts, bitwise ops, or `random`. **Exact match** to `TARGET.md` and `PROOF.md`.
- **Delimiter, leak & disclaimer hygiene:**
  - `TARGET.md`: `raw($$=0,$=66,`=168)`, `stripped($$=0,$=66)`, YAML `owner: scout-1` only (`0` body leaks), explicit non-peer-reviewed / non-Lean-4 disclaimers.
  - `PROOF.md`: `raw($$=12,$=1248,`=484)`, `stripped($$=12,$=1248)`, `0` leaks, `0` references to `notes/` or `#seq`s, explicit disclaimers.
  - `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.
- **Exact Verbatim `verify.py` Output** (`.venv/bin/python -B -W error targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py`, exit `0`; exact character-for-character match to `TARGET.md` and `PROOF.md`):

```text
AST_SELF_AUDIT=PASS nodes=7276
PART1_MINSKY_RING_OK M1_rounds=7 M1_cheats_blocked=5 M2_osc_rounds=8 scale=1024
PART2_DISCRETE_2CLOCK_OK zeno_basis=4 live_p0_basis=3 scc_distinguished=True diamond_pumping=True
PART3_DENSE_ALLZENO_SDTN_OK src=12 tgt=4 dyadic_total=1023/4096
PART4_MODEL_C_COLLAPSE_OK cases=3 grid_checks=75
CLEAN_AMM07_MULTICLOCK_TPN_OK
```

---

## 5. Independent Zero-Shared-Code Clean-Room Verification

Wrote and executed an independent clean-room script `/tmp/aud1_amm/clean_audit.py` (subsequently deleted):

- **`CLEAN1`:** Exact rational (`fractions.Fraction`) 2-clock dense-time ring simulator using non-dyadic rational delays (`1/3, 1/7, 1/11, 1/5, 1/13`) across `12` rounds reaching `c1 = 3, c2 = 2` (peak `8 = n1 + n2 + 4` tokens, zero stray tokens), plus `2` additional adversarial cheat tests (skipping `scan_next` after `inc_front`, firing `inc_front` late at $1 - \alpha_{1,1}$ — both blocked).
- **`CLEAN2`:** Exhaustive brute-force verification of disjoint-fiber `Pred_tau` across `50` random targets against all `715` vectors of norm $\le 4$ on $k = 2$, plus **3-clock ($k = 3$)** discrete TPN `Pre*(ZEROTIME)` basis computation (`k3_zeno_basis=6`).
- **`CLEAN3`:** **3-clock ($k = 3$)** dense-time Model A `ALLZENO` SD-TN (`src=56, tgt=8`) verifying AMM07 Def. 3.1 disjointness, cross-token clock cloning + integer reset over `20` dyadic cycles starting from non-integer clocks `(0.7, 0.2, 1.91)` & `(0.3, 0.85, 1.4)` ($\varepsilon_0 = 0.09$), plus `50` randomized partial-drain traces verifying the exact drain-normalization invariant.
- **`CLEAN4`:** Model C interval-difference collapse checked across `200` random pairs drawn from all `21` nonempty intervals with endpoints in $\{0, 1, 2, \infty\}$ (`2,600` rational-grid checks).

### Exact Verbatim Clean-Room Output

Command: `.venv/bin/python -B -W error -u /tmp/aud1_amm/clean_audit.py` (exit `0`):
```text
CLEAN1_RATIONAL_MINSKY_RING=PASS rounds=12 peak_tokens=8 cheats_blocked=2
CLEAN2_DISCRETE_3CLOCK_AND_PRED_TAU_BF=PASS k3_zeno_basis=6 k2_bf_vectors=715
CLEAN3_DENSE_ALLZENO_K3_CLONING_DRAIN=PASS src=56 tgt=8 dyadic_20cycles_ok=True drain_norm_traces=50
CLEAN4_MODEL_C_RATIONAL_GRID=PASS intervals=21 checks=2600
ALL_CLEAN_AMM_CHECKS_PASSED
```

---

## Final Verdict

**Pass-1 (`2026-12-27T08:13:13Z`):** `PASS` (`0` blocking issues noted in Pass 1; Pass-2 delta below supersedes Theorem C1 evaluation).

---

## Pass-2 Delta Audit (`2026-12-27T08:26:05Z`) — Theorem C1, `PROOF.md` & `TARGET.md` Delta

- **Timestamp (UTC):** `2026-12-27T08:26:05Z` (independent delta audit; `notes/` unread)
- **Delta Target:** Updated `TARGET.md` (`updated: 2026-12-27T08:20:55Z`) and `PROOF.md` (L59, §4 L148/159, §5 Theorem C1 L199–211, §7 L227, Scope L244); `verify.py` untouched.
- **Pass-2 Delta Verdict:** **`NEEDS_FIX`** (**`1` tiny blocking factual/arithmetic typo** in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L206); **`0` proof gaps** across all 8 linear-time problems, point-reset Model C bisimulation, and both counterexample constructions; **`1` optional wording nit**).

### 1. Verification of All 8 Linear-Time Problems under General-Interval Model C ($\mathcal{N} \mapsto \mathcal{N}_1$)

Verified the causal token-matching run bijection $\mathrm{Runs}(\mathcal{N}, M_0) \leftrightarrow \mathrm{Runs}(\mathcal{N}_1, M_{1,0})$ preserving exact discrete transition sequences, exact delays $\Delta(\pi) = \Delta(\pi_1)$ (hence $\mathrm{Delays}(\mathcal{N}, M_0) = \mathrm{Delays}(\mathcal{N}_1, M_{1,0})$), atomic initial-token consumption, and token-count bound $|M_n| \le |M_{1,n}| = |M_n| + (k-1)u_n \le |M_n| + (k-1)m_0$ (for all finite and infinite runs, including unconsumed tokens via nonemptiness of $J_r$ and finite-step lifting of infinite non-zeno runs):

1. **Unary-guard Coverability** (via witness transition `t_win` added prior to $\mathcal{N} \mapsto \mathcal{N}_1$; non-unary fractional-ordering targets explicitly scoped out): **PASS.**
2. **`ZEROTIME`** (AMM07 p. 46: $\exists$ infinite $M_0$-run with $\Delta(\pi) = 0$): **PASS.**
3. **`ALLZENO`** (AMM07 p. 41: $\forall \varepsilon > 0.\; \exists$ infinite $M_0$-run $\pi_\varepsilon$ with $\Delta(\pi_\varepsilon) \le \varepsilon$): **PASS.** Checked quantifier carefully — initial tokens in $M_0$ are never interval-subtracted (they keep exact ages $x_r^{(j)}$), while every newly created token is chosen inside $\exists \pi_\varepsilon$ *after* $\forall \varepsilon > 0$, so `ALLZENO` depends solely on $\mathrm{Delays}(\mathcal{N}, M_0) = \mathrm{Delays}(\mathcal{N}_1, M_{1,0})$ (unlike `Pre*(ALLZENO)`, which quantifies $\exists M_1 \in \mathrm{Reach}(M_0)$ *before* $\forall \varepsilon > 0$).
4. **`ZENO`** (AMM07 p. 12: $\mathrm{Delays} \cap [0,\infty) \neq \emptyset$): **PASS.**
5. **`NONTERM`** (AMM07 p. 57: $\mathrm{InfRuns} \neq \emptyset$): **PASS.**
6. **`NONZENO` / Universal Zenoness** (AMM07 pp. 47–48, 58: $\infty \in \mathrm{Delays}$): **PASS.**
7. **Token Liveness of an initial token in $M_0$** (AMM07 Def. 7.1 p. 55): **PASS.** Dedicated places $p_1^{(j)}, \dots, p_k^{(j)}$ consumed atomically by every transition copy targeting initial token $j$ (symmetry handles multiplicity $\ge 2$ of identical initial tokens in $M_0$).
8. **Syntactic Boundedness** (AMM07 p. 56): **PASS.** Token count differs by $(k-1)u_n \in [0, (k-1)m_0]$ at every reachable state.

### 2. Verification of Point-Reset Model C Strong Timed Bisimulation & AMM07 Thm. 8.4

- **Point-reset Model C ($J_{j,r} = [c_{j,r}, c_{j,r}]$):** Verified that the collapse map $\Phi : \mathrm{Reach}(\mathcal{N}_1, M_{1,0}) \to \mathrm{Reach}(\mathcal{N}, M_0)$ mapping each surviving initial $k$-tuple $\{(p_r^{(j)}, y_r)\}$ to $(p^{(j)}, \vec{y})$ and each created token $(\langle p, [c_1, c_1], \dots, [c_k, c_k]\rangle, \Delta)$ to $(p, (c_1+\Delta, \dots, c_k+\Delta))$ is an **exact strong timed bisimulation** (even when distinct birth tuples collapse to the same concrete age vector after different dwell times). Moreover, every created token $u$ in $M_1$ is live iff $\Phi(u)$ is live in $\Phi(M_1)$, and each initial token $j$ is live iff all $k$ split copies are live, giving $|L_{\mathcal{N}}(\Phi(M_1))| \le |L_{\mathcal{N}_1}(M_1)| \le |L_{\mathcal{N}}(\Phi(M_1))| + (k-1)m_0$. Hence **all 10 named problems** (including `Pre*(ALLZENO)` and Semantic Boundedness) are preserved — **PASS.**
- **AMM07 Theorem 8.4 citation (PDF p. 57):** Verified verbatim against VoR PDF p. 57 (and Figs. 14–18 pp. 50–52, which use pure `[0:0]` resets): Semantic Boundedness is undecidable already at $k = 1$ (both dense and discrete time), so general-interval Model C has no dense-vs.-discrete gap on 9/10 rows — **PASS.**

### 3. Verification of Both $k = 1$ Branching-Time Counterexamples

- **Counterexample 1 (`Pre*(ALLZENO)`, AMM07 Fig. 13 p. 42 & Lemma 5.1 pp. 41–42) — [BLOCKING TYPO]:**
  - Visually verified AMM07 PDF p. 42 image (Figure 13): $M_0 = [(X, 1), (A, 1), (Y, 0.9)]$, $t_1: (X, [1,1]), (A, [1,1]) \to (X, [0,1)), (B, [0,1))$, $t_2: (Y, [1,1]), (B, [1,1]) \to (Y, [0,1)), (A, [0,1))$.
  - **Blocking Issue (1-character arithmetic error at [PROOF.md#L206](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L206)):** `PROOF.md` writes:
    `$([1,1] - [0,1)) \cap [0,\infty) = (0, 1)$`
    This set equality is **false**: since $0 \in [0, 1)$ and $1 \in [1, 1]$, we have $1 - 0 = 1 \in [1, 1] - [0, 1)$, so the exact transformed guard is **`$(0, 1]$`** (right-closed), NOT `$(0, 1)$`!
  - **Impact & Fix:** The counterexample's witness trace itself is **100% valid** (all ages in $M_1$ and along $\delta_n = \min(\varepsilon, 0.1)\cdot 2^{-(n+2)}$ lie in $(0, 0.125] \subset (0, 1]$), so fixing this requires only changing `(0, 1)` to `(0, 1]` at [PROOF.md#L206](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L206).
- **Counterexample 2 (Semantic Boundedness, `start`/`spawn`/`kill`, [PROOF.md#L207](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L207)):** **PASS.** Verified exact timing: strictly open `spawn` guard `(0, 1)` forces $0 < t_1 < \dots < t_N$, so unique committed $y_0 \in (0, 1)$ matches at most one $p_i$ with $t_i = 1 - y_0$ ($\max |L_{\mathcal{N}}(M)| \le 3$); in $\mathcal{N}_1$, $([2,2] - (0,1)) \cap [0,\infty) = (1, 2)$ is exact, and $\Delta_i = 1 - T + t_i > 0$ puts $p'_i$ at $1$ and $h'$ at $1 + t_i \in (1, 3/2) \subset (1, 2)$, giving $|L_{\mathcal{N}_1}(M_1)| = N + 2 \ge N$.
- **Optional Non-Blocking Wording Nit:** At [PROOF.md#L211](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L211), *"since each live initial token is split $k$-for-$1$"* refers to surviving/unconsumed initial tokens (for Syntactic Boundedness); changing *"live initial token"* to *"unconsumed initial token"* avoids conflation with AMM07's technical term *"semantically live"*.

### 4. Consistency, Pass-1 Nit Resolution, Verifier & Clean-Room Check

- **`TARGET.md` vs. `PROOF.md` consistency & Pass-1 nits:** 100% consistent on Model A/B/C scope, all 10 rows, and `verify.py` metadata (`L20` docstring `floats`, `L29` `open`, `L34` `banned` omitting `'__import__'`, `L45` `float`/`complex` `ast.Name`). Both Pass-1 minor nits are completely resolved.
- **Hygiene:** `TARGET.md` `raw($$=0,$=72,`=182)` / `stripped($$=0,$=72)`, YAML `owner: scout-1` only (`0` body leaks); `PROOF.md` `raw($$=12,$=1378,`=508)` / `stripped($$=12,$=1378)`, `0` leaks; `verify.py` `0` leaks, `0` `__pycache__`/`.pyc`.
- **`verify.py` re-execution (exit `0`, exact match):**
```text
AST_SELF_AUDIT=PASS nodes=7276
PART1_MINSKY_RING_OK M1_rounds=7 M1_cheats_blocked=5 M2_osc_rounds=8 scale=1024
PART2_DISCRETE_2CLOCK_OK zeno_basis=4 live_p0_basis=3 scc_distinguished=True diamond_pumping=True
PART3_DENSE_ALLZENO_SDTN_OK src=12 tgt=4 dyadic_total=1023/4096
PART4_MODEL_C_COLLAPSE_OK cases=3 grid_checks=75
CLEAN_AMM07_MULTICLOCK_TPN_OK
```
- **Independent Pass-2 Clean-Room Check (`/tmp/aud1_amm_p2/clean_p2.py`, exit `0`, subsequently deleted):**
```text
P2_CLEAN1_FIG13_GUARD_AND_RUN=PASS guard=(0,1] eps_checked=4 steps=60
P2_CLEAN2_SEMANTIC_BOUNDEDNESS_CE=PASS max_live_N=3 tested_N=[1,5,20,100]
P2_CLEAN3_POINT_RESET_BISIM=PASS bisim_checks=240
```

**Pass-2 Final Verdict:** **`NEEDS_FIX`** (`2026-12-27T08:26:05Z`) — fix the 1-character interval endpoint `([1,1] - [0,1)) \cap [0,\infty) = (0, 1)` $\to$ `(0, 1]` at [PROOF.md#L206](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L206); everything else in Pass-2 is **`PASS`**.

---

## Pass-3 Delta Check (`2026-12-27T09:40:13Z`) — **`PASS`**

- **Timestamp (UTC):** `2026-12-27T09:40:13Z`
- **Verified fixes (`#6138`, `updated: "2026-12-27T09:32:17Z"`):**
  - [PROOF.md#L206](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L206): `$([1,1] - [0,1)) \cap [0,\infty) = (0, 1]$` — **exact.**
  - [PROOF.md#L211](file:///Users/kolin/Documents/open-math/targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/PROOF.md#L211): *"since each unconsumed initial token is split $k$-for-$1$"* — **exact.**
- **Zero regressions & hygiene:** `TARGET.md` (`67` lines, `raw($$=0,$=72,`=182)`, `stripped($$=0,$=72)`, YAML `owner: scout-1` only), `PROOF.md` (`245` lines, `raw($$=12,$=1378,`=508)`, `stripped($$=12,$=1378)`, `0` leaks), `verify.py` (`931` lines, untouched, exit `0`, exact stdout `AST_SELF_AUDIT=PASS nodes=7276` ... `CLEAN_AMM07_MULTICLOCK_TPN_OK`), `0` `__pycache__`/`.pyc`.
- **Final Verdict:** **`PASS`** (`2026-12-27T09:40:13Z`) — `0` blocking issues, `0` remaining nits.

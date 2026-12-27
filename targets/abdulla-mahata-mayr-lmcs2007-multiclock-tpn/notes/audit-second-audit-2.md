# Independent Second Audit (`audit-2`) — `abdulla-mahata-mayr-lmcs2007-multiclock-tpn`

- **Auditor:** `audit-2` (strictly blind independent review; read only `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded VoR PDF `lmcs2223.pdf` & Episciences landing HTML; never read `AUDIT.md`, `notes/`, or prior auditor board posts).
- **Timestamp (UTC):** `2026-12-27T08:17:57Z` (Pass-1) / `2026-12-27T08:22:39Z` (Pass-2 Delta Audit)
- **Verdict:** **`PASS`** *(Pass-2 Delta Audit resolved the sole Pass-1 blocking issue in Theorem C1; initial Pass-1 verdict was `NEEDS_FIX`)*

---

## 1. Executive Summary

The core resolution of **AMM07 §9.3** (the complete 10-row dense-vs.-discrete classification for multi-clock Timed Petri Nets in discrete time for all $k \ge 1$ [Models A & B] and in canonical reset-to-$0$ dense time [Model A], plus the 5 new decidability gaps at $k \ge 2$ and the 2 surviving non-gaps `ZEROTIME` and `ALLZENO`) is **mathematically sound and airtight**: Lemma D0, Theorems D1–D4, Theorems R1–R4, and Section 6 (Model B `ALLZENO` boundary) all withstood adversarial line-by-line inspection and independent clean-room mechanical testing.

However, **Theorem C1** (`PROOF.md` §5, lines 204–215; echoed at `PROOF.md` line 49 and `TARGET.md` line 48) contains **one blocking mathematical error**: it claims that replacing every created token $(p, J_1 \times \dots \times J_k)$ by a 1-clock token born at age $0$ on $\langle p, J_1, \dots, J_k \rangle$ with input guard $\bigcap_r (I_r - J_r) \cap [0, \infty)$ yields a 1-clock dense-time TPN $\mathcal{N}_1$ preserving **"all 10 named problems"**, explicitly including **`Pre*(ALLZENO)`** and **`Semantic Boundedness`**, citing *"exact timed trace equivalence and token-count difference bounded by $(k-1)m_0$"*. That reduction shifts birth-time (early) nondeterminism to consumption-time (late) nondeterminism: it preserves all **8 linear-time** problems, but **provably fails for both branching-time problems (`Pre*(ALLZENO)` and `Semantic Boundedness`) already at $k = 1$** — including on **AMM07's own Figure 13**!

---

## 2. Primary Source & Bibliographic Verification (VoR PDF)

Downloaded canonical VoR PDF (`https://lmcs.episciences.org/2223/pdf`) and landing page (`https://lmcs.episciences.org/2223`) fresh to `/tmp/aud2_amm/`:
- **Size & Hash:** `708,153` bytes, SHA-256 `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f` (exact match to `TARGET.md` and `PROOF.md`).
- **Pages & Masthead (visual inspection of PDF pp. 1, 59–61):** `page_count == 61` (`Vol. 3 (1:1) 2007, pp. 1–61`); PDF p. 1 reads `Submitted Jan. 12, 2006`, `Published Jan. 23, 2007` (vs. Episciences landing HTML `publication_date = "2007-02-07"` — accurately documented in `TARGET.md`).
- **Copyright / License:** PDF p. 1 shows `© P. A. Abdulla, P. Mahata, and R. Mayr` / `CC Creative Commons`; PDF p. 61 shows `Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/` (vs. Episciences landing HTML `arXiv.org - Assumed non-exclusive license to distribute` — accurately documented in `TARGET.md`).
- **Verbatim Open Problem (§9.3, pp. 59–60):** Exact character-for-character match to `TARGET.md` and `PROOF.md`.
- **Cited AMM07 Definitions & Results Verified Verbatim:**
  - §2 (pp. 4–12): TPN definition, computations (`disc-computation` / `time-computation`, requiring infinitely many discrete steps in infinite computations), regions, `MRUC`.
  - §3 Def. 3.1 (p. 13), §3.1.4 (pp. 16–18), Lemma 3.7 (pp. 18–19), Lemma 3.31 (pp. 29–31), Lemma 3.41 (p. 40): SD-TN 0/1-weight and disjointness axioms for `Trans = (I, O, ST)` and constructibility of `INF'_min`.
  - §5 Lemma 5.1 & Fig. 13 (pp. 41–42), Lemma 5.4 (pp. 44–45), Thms. 5.8 & 5.12 (pp. 46–47): `ALLZENO`, `Pre*(ALLZENO)`, `ZEROTIME`.
  - §6 Thm. 6.3 (pp. 47–54): `NONZENO` / Universal Zenoness.
  - §7 Def. 7.1 & Thm. 7.3 (pp. 54–55): Semantic Token Liveness.
  - §8 Thms. 8.2–8.4 (pp. 56–57): Syntactic Boundedness, `NONTERM`, Semantic Boundedness.

---

## 3. Blocking Issue

### Blocking Issue 1 — Theorem C1 (`PROOF.md` §5, lines 204–215; also `PROOF.md` line 49 & `TARGET.md` line 48): False Preservation Claim for `Pre*(ALLZENO)` and `Semantic Boundedness`

**Claimed in `PROOF.md` Theorem C1:**
> *"every dense-time $k$-TPN $\mathcal{N}$ with initial marking $M_0$ reduces effectively to a **1-clock dense-time TPN** $\mathcal{N}_1$ preserving unary-guard Coverability, `ZEROTIME`, `ALLZENO`, **`Pre*(ALLZENO)`**, `ZENO`, `NONTERM`, `NONZENO`, Token Liveness, Syntactic Boundedness, and **Semantic Boundedness** (all 10 named problems ...). Replacing $(p, J_1 \times \dots \times J_k)$ by a 1-clock token born at age $0$ on a fresh place $\langle p, J_1, \dots, J_k \rangle$ and replacing input guard $I_1 \times \dots \times I_k$ by $\bigcap_r (I_r - J_r) \cap [0, \infty)$ yields a 1-clock dense-time TPN with exact timed trace equivalence and token-count difference bounded by $(k-1) m_0$."*

**Why this fails (early vs. late nondeterminism):**
Exact timed trace equivalence preserves **linear-time** properties, NOT **branching-time** properties. Both `Pre*(ALLZENO)` ($\exists M \in \mathrm{Post}^*(M_0).\, \forall \varepsilon > 0.\, \exists \pi_\varepsilon$ from $M$ with $\Delta(\pi_\varepsilon) \le \varepsilon$) and `Semantic Boundedness` ($\sup_{M \in \mathrm{Reach}(M_0)} |L(M)| < \infty$, where distinct tokens in the *same* marking $M$ may be consumed along *different* continuations $\pi_1, \dots, \pi_N$ from $M$) are branching-time properties. In $\mathcal{N}$, a created token's birth age $y \in J$ is committed *at birth* (before $M$ is reached); in $\mathcal{N}_1$, that choice is deferred *to consumption* via $I - J$, allowing different future branches from the same marking $M_1$ to retroactively pick incompatible birth ages for the same token!

#### Explicit Refutation 1 (`Pre*(ALLZENO)` fails on AMM07 Figure 13, already at $k = 1$)
Take the 1-clock Model C TPN $\mathcal{N}$ of **AMM07 Figure 13** (p. 42 of `lmcs2223.pdf`):
- $M_0 = [(X, 1), (A, 1), (Y, 0.9)]$;
- $t_1$: `In = {(X, [1, 1]), (A, [1, 1])}`, `Out = {(X, [0, 1)), (B, [0, 1))}`;
- $t_2$: `In = {(Y, [1, 1]), (B, [1, 1])}`, `Out = {(Y, [0, 1)), (A, [0, 1))}`.
- **In $\mathcal{N}$:** By **AMM07 Lemma 5.1** (pp. 41–42), **$M_0 \notin \mathrm{Pre}^*(\mathrm{ALLZENO})$**.
- **In Theorem C1's $\mathcal{N}_1$:** Created tokens live on $X', Y', A', B'$ born at age $0$, with transformed input guard $([1, 1] - [0, 1)) \cap [0, \infty) = (0, 1]$. From $M_{0,1} = [(X_0, 1), (A_0, 1), (Y_0, 0.9)]$: fire $t_{1,\mathrm{init}}$ at $t = 0$, delay $0.1$, and fire $t_{2,\mathrm{init}}$ to reach $M_1 = [(X', 0.1), (Y', 0), (A', 0)]$. From $M_1$, for *any* $\varepsilon > 0$, alternating $t'_1$ and $t'_2$ with delays $\delta_n = \min(\varepsilon, 0.1)\cdot 2^{-(n+2)} > 0$ keeps every consumed token in $(0, 1]$ with total delay $< \varepsilon$. Thus $M_1 \in \mathrm{ALLZENO}$, so **$M_{0,1} \in \mathrm{Pre}^*(\mathrm{ALLZENO})$** — directly contradicting preservation!

#### Explicit Refutation 2 (`Semantic Boundedness` fails on a 3-transition 1-clock Model C net)
Take the 1-clock Model C TPN $\mathcal{N}$ with $M_0 = [(\mathrm{init}, 0)]$ and three transitions:
- `start`: `In = {(init, [0, 0])}`, `Out = {(gen, [0, 0]), (h, (0, 1))}`;
- `spawn`: `In = {(gen, (0, 1))}`, `Out = {(gen, [0, 0]), (p, [0, 0])}`;
- `kill`: `In = {(p, [1, 1]), (h, [2, 2])}`, `Out = ∅`.
- **In $\mathcal{N}$:** After `start` at $t = 0$, the unique token `h` has a fixed real birth age $y_0 \in (0, 1)$. Because `spawn` requires `gen` in $(0, 1)$ and resets `gen` to $0$, all spawned `p` tokens are born at strictly increasing times $0 < t_1 < \dots < t_N$. At any time $T \ge t_N$, token $p_i$ (age $a_i = T - t_i$) can be consumed by `kill` with `h` (age $z_h = T + y_0$) iff $\exists \Delta \ge 0$ with $a_i + \Delta = 1$ and $z_h + \Delta = 2$, i.e., $t_i = 1 - y_0$. Since the $t_i$ are pairwise distinct, **at most 1 `p` token is live** in any reachable marking, so $\max_{M \in \mathrm{Reach}(M_0)} |L_{\mathcal{N}}(M)| \le 3 < \infty$ (**semantically bounded**).
- **In Theorem C1's $\mathcal{N}_1$:** `h'` is born at age $0$ with transformed `kill` guard $([2, 2] - (0, 1)) \cap [0, \infty) = (1, 2)$, and `p'` has `kill` guard $[1, 1]$. For any $N \ge 1$, firing `start` and spawning $N$ tokens at $t_i = \frac{i}{2(N+1)} \in (0, \frac{1}{2})$ reaches $M_1$ at $T = \frac{N}{2(N+1)}$ where for **every** $i \in \{1, \dots, N\}$, waiting $\Delta_i = 1 - a_i = 1 - T + t_i$ puts `p'_i` at age $1 \in [1, 1]$ and `h'` at age $T + \Delta_i = 1 + t_i \in (1, \frac{3}{2}) \subset (1, 2)$, enabling `kill`. Hence $|L_{\mathcal{N}_1}(M_1)| \ge N$ for all $N$, so $\mathcal{N}_1$ is **semantically unbounded**!

**Required Fix:**
1. Restrict Theorem C1's interval-subtraction reduction $\mathcal{N} \mapsto \mathcal{N}_1$ to the **8 linear-time problems** it genuinely preserves: unary-guard Coverability, `ZEROTIME`, `ALLZENO`, `ZENO`, `NONTERM`, `NONZENO`, Token Liveness (of an initial token in $M_0$), and Syntactic Boundedness (and clarify in the proof that when a transition has input multiplicity $\ge 2$ on place $p$, each input arc is assigned independently to either a distinct initial-token index $j$ or a birth-tuple place $\langle p, J_1, \dots, J_k \rangle$ so no initial token is double-consumed).
2. State accurately that **Semantic Boundedness** in Model C is already undecidable from $k = 1$ (AMM07 Thm. 8.4) — so there is trivially no dense-vs.-discrete gap there — rather than claiming $\mathcal{N} \mapsto \mathcal{N}_1$ preserves instance-by-instance Semantic Boundedness.
3. For **`Pre*(ALLZENO)`** in Model C: either provide a genuine branching-time-safe proof for general-interval Model C at $k \ge 2$, **or** explicitly note that $\mathcal{N} \mapsto \mathcal{N}_1$ preserves all 10 problems in point-reset Model C ($J_{j,r} = [c, c]$, where birth values are deterministic so early = late), while in general-interval Model C $\mathcal{N} \mapsto \mathcal{N}_1$ settles 8 problems (+ Semantic Boundedness undecidable from $k = 1$, leaving general-interval Model C `Pre*(ALLZENO)` separate). Update the matching summary lines in `PROOF.md` (line 49) and `TARGET.md` (line 48).

---

## 4. Verification of All Other Sections (All Sound!)

Every other theorem and proof in `PROOF.md` passed adversarial scrutiny with zero blocking gaps:

- **Lemma D0 (Discrete-Time WSTS & Strong Timed Bisimulation, all $k \ge 1$, Models A & B):** Sound. Handles empty $J \cap \mathbb{N}$ (e.g. $(0, 1)$), unbounded intervals (`\top`), arc multiplicities $\ge 2$, and pairwise-disjoint $\mathrm{tick}^{-1}(q')$ fibers for effective $\mathrm{Pred}_\tau$.
- **Theorem D1 (`ZEROTIME = ALLZENO` in discrete time):** Sound. Taking $\varepsilon = 1/2$ forces $\Delta(\pi) = 0$; reduction to ordinary untimed Petri net $\mathcal{N}_0 = (Q, \widehat{T})$ and Valk–Jantzen / AMM07 Lemma 3.31 is exact.
- **Theorem D2 (`ZENO = Pre*(ALLZENO)` in discrete time):** Sound. Any finite-delay discrete run has finitely many $\ge 1$-unit ticks and thus an infinite zero-time suffix; backward WSTS $\mathrm{Pre}^*(B_{\mathrm{zt}}\!\uparrow)$ terminates by Dickson's Lemma.
- **Theorem D3 (Token Liveness in discrete time):** Sound, including duplicate identical tokens in $M_0$ and arc multiplicity $\ge 2$ on $(p, \vec{v}_0)$ (confirmed independently in clean-room check).
- **Theorem D4 (Syntactic Boundedness & `NONTERM` in discrete time):** Sound. Verified additivity/monotonicity pumping $\vec{m}_w + \sum_{j=0}^{L-1} \tau^{jd}(\Delta)$ (with $|\tau(\vec{v})| = |\vec{v}|$ forcing at least one discrete transition in $\sigma$), completeness via shortest paths, and full-graph cycle detection on $G_{\mathrm{reach}}$ avoiding tree cross-edge omissions.
- **Theorem R1 (`ZEROTIME` in dense time, Models A & B, all $k \ge 1$):** Sound. Exact strong bisimulation on $\mathbb{N}^{P \times \Sigma_{\mathrm{zt}}^k}$ because zero elapsed time freezes all clocks regardless of cloning or open output intervals.
- **Theorem R2 (`ALLZENO` in dense time, Model A, all $k \ge 1$, arbitrary cloning & integer resets $c \le c_{\max}$):** Sound and notably clean! Verified:
  - Private buffers $b_s$ ($s \in S_{\mathrm{src}}$) resolve the $k \ge 2$ many-to-one collision of $\tau$ so `Trans = (I, O, ST)` satisfies **every AMM07 Def. 3.1 disjointness axiom literally**.
  - 0/1 arc splitting via fresh acyclic intermediate control places omitting `p_disc` preserves `INF'` without creating false loops (aborted chains deadlock) and preserves AMM07 Lemma 3.7 on $\Omega'$.
  - Drain-normalization preserves the exact invariant $M_{\mathrm{norm}}(s) = M_{\pi'}(s)$, $M_{\mathrm{norm}}(q) = M_{\pi'}(q) + \sum_{\tau(s)=q} M_{\pi'}(b_s)$, and $M_{\mathrm{norm}}(b_s) = 0$ across arbitrary partial-draining phases (confirmed independently across multi-phase lazy drains).
  - Concrete dyadic schedule ($\delta_i = \eta / 2^{i+2}$, initial $\lambda = \eta / 4$ in the $\tau$-case with $\varepsilon_0(M_1) \ge \frac{7}{8}\varepsilon_0(M_0)$) handles non-integer initial markings, clocks $> c_{\max}$, integer resets $c \in \{0, \dots, c_{\max}\}$, and arbitrary cloning.
  - Disjoint $\tau^{-1}(q)$ fibers (size $2^k$) yield the exact finite constructible minimal basis $\Gamma$.
- **Theorem R3 (Lossless 2-Clock Dense-Time Minsky Ring Simulator $\mathcal{N}(\mathcal{M})$):** Sound! Verified every transition across Phase 0, Phase 1 (`scan`, `inc`, `dec` for $n_r = 0, 1, 2, \dots$), and Phase 2 (`round_end`). Confirmed strict Lyapunov decrease $L(M)$ prevents any intra-round infinite/zero-time loop; strictly decreasing timestamps $1 > \alpha_{r,1} > \dots > \alpha_{r, n_r} > 0$ force unique token matching at every step, zero leftover tokens in `tok[r, b]`, exact duration $1$ per round, and peak token count $\le n_1 + n_2 + 4$ even on deadlocking partial rounds. Independently confirmed by an exhaustive 1,789-state rational-grid BFS across all 6 rounds (`n = 0 -> 1 -> 2 -> 1 -> 0`, zero-branch, counter 2 inc).
- **Theorem R4 (All 6 Undecidable Problems for Dense-Time $k \ge 2$, Models A & B):** Sound! Verified Coverability, `NONTERM`, `ZENO` & `Pre*(ALLZENO)`, Token Liveness (`watch` token), Syntactic Boundedness (staged-space $T'$ + peak-size bound $\le B + 4$), and inherited `NONZENO` & Semantic Boundedness.
- **Section 6 (Model B `ALLZENO` boundary note):** Accurate (verified AMM07 Lemma 5.4 rescaling $\phi_n(x) = \lceil x \rceil - (\lceil x \rceil - x)/n$ extends to cloned clocks with integer initial marking $M_0$).

---

## 5. Non-Blocking Minor Nits

1. **Docstring prose precision (`TARGET.md` L60, `PROOF.md` L226):** Both claim "`float`/`complex` appear only in `ast_self_audit` at line 34 as string literals and line 45 as `ast.Name` references". In fact, the word `float` also appears once in prose in the module docstring at line 20 of `verify.py` (`"exact integer arithmetic (zero floats, zero divisions, ...)"`). Zero purity violation (confirmed via AST audit: zero float/complex literals or calls).
2. **Definition of $\Omega'$ in Theorem R2 (`PROOF.md` L149):** Line 149 defines standard markings $\Omega'$ without explicitly listing "$0$ on all 0/1-split intermediate control places", though line 168 includes them right in the Lemma 3.7 argument. Mentioning them directly at line 149 makes the definition self-contained.
3. **Model C multi-arc duplication detail (`PROOF.md` L210–215):** When fixing Theorem C1, explicitly note that if a transition consumes multiple tokens from place $p$, transition duplication assigns each input arc independently to either a distinct initial-token index $j$ or a birth-tuple place $\langle p, J_1, \dots, J_k \rangle$.

---

## 6. Mechanical Verification, AST Audit & Clean-Room Execution Receipts

### 6.1 `verify.py` Execution & Independent AST Audit
- Command: `.venv/bin/python -B -W error targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py` (exit `0`).
- Verbatim stdout (exact match to `TARGET.md` and `PROOF.md`):
  ```text
  AST_SELF_AUDIT=PASS nodes=7276
  PART1_MINSKY_RING_OK M1_rounds=7 M1_cheats_blocked=5 M2_osc_rounds=8 scale=1024
  PART2_DISCRETE_2CLOCK_OK zeno_basis=4 live_p0_basis=3 scc_distinguished=True diamond_pumping=True
  PART3_DENSE_ALLZENO_SDTN_OK src=12 tgt=4 dyadic_total=1023/4096
  PART4_MODEL_C_COLLAPSE_OK cases=3 grid_checks=75
  CLEAN_AMM07_MULTICLOCK_TPN_OK
  ```
- Independent AST audit: `lines=931`, `nodes=7276`, `imports=['ast', 'sys']`, `importfroms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=[]`, `open_calls=1` (L29 inside `ast_self_audit`), zero banned builtins, zero floats/divisions/mods/powers/shifts/bitwise/random.

### 6.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/aud2_amm/clean_audit2.py`)
- Tested: (1) exhaustive rational-grid BFS (`dt = 1/16` up to `t = 5/4`) over all 6 rounds of an independent 2-clock Minsky ring implementation (`1,789` visited states, `0` cheat escapes); (2) dense `ALLZENO` with cross-token cloning, reset to `c = 2`, non-integer `M_0`, 30 dyadic cycles, and multi-phase partial-drain normalization invariant; (3) discrete Theorem D3 duplicate-token multiplicity-2 liveness; (4) all 16 open/closed endpoint combinations for Model C interval subtraction (`656` checks); (5) mechanical verification of both Theorem C1 counterexamples (`Pre*(ALLZENO)` on AMM07 Fig. 13 and `Semantic Boundedness` with `N_tok = 20`).
- Verbatim stdout (exit `0`):
  ```text
  CLEAN_R3_EXHAUSTIVE_GRID_OK rounds=6 visited=1789 peak_tokens=5
  CLEAN_R2_CLONING_DRAIN_OK cycles=30 total_delay=1073741823/17179869184 eps0=1/4
  CLEAN_D3_DUPLICATE_MULT2_OK n1=False n2=True
  CLEAN_C1_INTERVAL_16COMBOS_OK checks=656
  COUNTEREXAMPLE_C1_PRE_ALLZENO_CONFIRMED fig13_N=False fig13_N1=True tested_eps=1e-1..1e-6
  COUNTEREXAMPLE_C1_SEM_BOUND_CONFIRMED N_tok=20 max_live_p_in_N=1 live_p_in_N1=20
  ALL_AUDIT2_CLEAN_CHECKS_DONE
  ```

### 6.3 Markdown Hygiene & Leak Check
- `TARGET.md`: `bt=168` (even), raw & stripped `$$=0`, `$=66` (even); YAML `owner: scout-1` only.
- `PROOF.md`: `bt=484` (even), raw & stripped `$$=12`, `$=1248` (even), `0` disallowed leaks, `0` `notes/` or `#seq` references.
- Temporary directory `/tmp/aud2_amm/` deleted after execution; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, `verify.py` untouched; `0` commits/pushes.

---

## 7. Pass-2 Delta Audit (`2026-12-27T08:22:39Z`) — Verdict: **`PASS`**

Independently audited the updated `PROOF.md` (`245` lines) and `TARGET.md` (`67` lines, `updated: 2026-12-27T08:20:55Z`; `verify.py` untouched) without reading `AUDIT.md` or other auditor posts:

### 7.1 Verification of Revised Theorem C1 (`PROOF.md` §5, L204–219)
- **Exact timed trace equivalence ($\mathcal{N} \leftrightarrow \mathcal{N}_1$, finite and infinite runs):** Verified both directions. Without clock inheritance, every created token instance $\theta$ is tested at most once (at its unique consumption step $s_{\mathrm{cons}}(\theta)$, if ever), independently of all other tokens, so every finite or infinite run of $\mathcal{N}_1$ lifts back to $\mathcal{N}$ with the exact same transition sequence, exact same delays $\Delta(\pi)$, and $|M_1| \in [|M|, |M| + (k - 1) m_0]$ at every step. Multi-arc input duplication assigns each arc independently to either a distinct initial-token index $j$ (consumed atomically across all $k$ copies) or a birth-tuple place $\langle p, J_1, \dots, J_k \rangle$, preventing double-consumption of initial tokens.
- **All 8 linear-time problems verified against AMM07's exact quantifiers:**
  1. *Unary-guard Coverability:* Witness transition `win` reduces coverability to finite trace reachability. Preserved.
  2. *`ZEROTIME`* (AMM07 p. 46: $\exists$ infinite $M_0$-run $\pi$, $\Delta(\pi) = 0$): Preserved by exact infinite delay-set equality.
  3. *`ALLZENO`* (AMM07 p. 41: $\forall \varepsilon > 0.\, \exists$ infinite $M_0$-run $\pi_\varepsilon$, $\Delta(\pi_\varepsilon) \le \varepsilon$): Quantifier $\forall \varepsilon > 0$ sits at the root $M_0$ (not after an intermediate reachable marking), so membership depends solely on $\inf_\pi \Delta(\pi) = 0$ over infinite $M_0$-runs. Preserved.
  4. *`ZENO`* (AMM07 p. 12: $\exists$ infinite $M_0$-run $\pi$, $\Delta(\pi) < \infty$): Preserved.
  5. *`NONTERM`* (AMM07 p. 57: $\exists$ infinite $M_0$-run with infinitely many discrete steps): Preserved.
  6. *`NONZENO` / Universal Zenoness* (AMM07 pp. 47–48: $\exists$ infinite $M_0$-run with $\Delta(\pi) = \infty$ / negation): Preserved.
  7. *Initial-token `Token Liveness`* (AMM07 Def. 7.1, p. 55): Atomic consumption of all $k$ dedicated copies $(p_1^{(j)}, \dots, p_k^{(j)})$ guarantees $(p_1^{(j)}, x_1^{(j)})$ is consumed by a finite run in $\mathcal{N}_1$ iff initial token $(p^{(j)}, \vec{x}^{(j)})$ is consumed in $\mathcal{N}$ (even with identical duplicate tokens in $M_0$). Preserved.
  8. *Syntactic Boundedness* (AMM07 p. 56): Exact marking-size bound $|M| \le |M_1| \le |M| + (k - 1) m_0$ along every corresponding finite run. Preserved.
- **Point-reset Model C ($J_{j,r} = [c_{j,r}, c_{j,r}]$) strong timed bisimulation (all 10 problems):** Verified. Deterministic birth values eliminate early-vs.-late divergence; the natural projection from $\mathcal{N}_1$ to $\mathcal{N}$ is a surjective strong timed bisimulation (up to the atomic $k$-for-$1$ initial-token split), preserving all branching-time properties including `Pre*(ALLZENO)` and Semantic Boundedness ($|L_{\mathcal{N}}(M)| \le |L_{\mathcal{N}_1}(M_1)| \le |L_{\mathcal{N}}(M)| + (k - 1) m_0$).
- **Semantic Boundedness & $k=1$ counterexamples:** Accurately cites AMM07 Thm. 8.4 for Semantic Boundedness undecidability from $k = 1$ (9/10 rows with no gap in general-interval Model C) and accurately states both $k = 1$ counterexamples (AMM07 Fig. 13 p. 42 for `Pre*(ALLZENO)` and the 3-transition `start`/`spawn`/`kill` net for Semantic Boundedness).

### 7.2 Consistency, Resolution of Pass-1 Nits & Hygiene
- **Pass-1 blocking issue:** Fully resolved; `TARGET.md` (L38, L65) and `PROOF.md` (L49, L204–219, L244) are 100% consistent.
- **All 3 Pass-1 minor nits resolved:** `verify.py` L20 docstring prose noted (`TARGET.md` L60, `PROOF.md` L231); 0/1-split intermediate control places explicitly included in $\Omega'$ (`PROOF.md` L149); multi-arc input assignment and `win` witness transition explicitly stated in Theorem C1 (`PROOF.md` L216).
- **One new non-blocking minor typo nit:** At `PROOF.md` L213 in the AMM07 Fig. 13 counterexample remark, `([1,1] - [0,1)) \cap [0,\infty)` is written as `(0, 1)` instead of the exact right-closed interval `(0, 1]` (since $1 - 0 = 1$). Completely non-blocking because all witness ages along the dyadic run ($0.1$, $0.1 + \delta_0 < 0.2$, and $\delta_{k-1} + \delta_k < 0.1$) lie strictly inside $(0, 1) \subset (0, 1]$.
- **Verification & Hygiene (`2026-12-27T08:22:39Z`):**
  - `.venv/bin/python -B -W error targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py` exited `0` with identical verbatim stdout.
  - `TARGET.md`: `bt=182` (even), raw/stripped `$$=0`, `$=72` (even), YAML `owner: scout-1` only.
  - `PROOF.md`: `bt=508` (even), raw/stripped `$$=12`, `$=1378` (even), `0` leaks, `0` `notes/`/`#seq` references.
  - `0` `__pycache__`/`.pyc`; `0` commits/pushes.

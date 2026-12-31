# Blind Adversarial Audit: `krishna-1408.5968-rta-2clk-tb-game`

- **Audit Date (UTC):** 2026-12-31T08:17:54Z
- **Verdict:** **PASS**
- **Target:** `targets/krishna-1408.5968-rta-2clk-tb-game/` (`arXiv:1408.5968v1`, GandALF 2014, *EPTCS* **161**:245–259, `doi:10.4204/EPTCS.161.21`)
- **Blindness Attestation:** Strictly blind audit. Read only `TARGET.md`, `PROOF.md`, `verify.py`, and the cached primary TeX source in `tools/.arxiv_cache/eprint/1408.5968/` (`gandalf.tex`, `prelims.tex`, `definitions.tex`, `2countermachine_intro.tex`, `undec-rtg.tex`, and cross-file greps on `*.tex`). Never listed, opened, or read anything inside `targets/krishna-1408.5968-rta-2clk-tb-game/notes/`. Did not edit `PROOF.md`, `verify.py`, `TARGET.md`, or `RESULTS.md`.

---

## 1. Primary-Source and Model Conformance

- **Verbatim open problem:** Verified word-for-word against `tools/.arxiv_cache/eprint/1408.5968/gandalf.tex` (L56–57, `\section{Conclusion}`):
  > *"The decidability of time-bounded reachability game for recursive timed automata with $2$ clocks is an open problem."*
  Matches `TARGET.md` L17 and `PROOF.md` L7 verbatim. `PROOF.md` L5 explicitly discloses that the published EPTCS PDF was not separately opened.
- **RTA syntax & semantics (`definitions.tex`, `prelims.tex`):**
  - $2$ clocks $V = \{x, y\}$ with constant unit flow $F_i \equiv (1, 1)$ everywhere.
  - Rectangular constraints $\mathrm{Rect}(V)$ use only atomic comparisons in $\{<, \le, =, \ge, >\}$ and integer constants in $\{0, 1, 2, 3, 4, 5, 10, 15\}$ (plus $\top$).
  - Unrestricted pass-by-value $P(b) \in \{\emptyset, \{x\}, \{y\}\}$ is explicitly permitted by `definitions.tex` L57–61; the glitch-free decidability remark (`PROOF.md` L18) accurately cites Theorem 2 (`\label{thm:dec}`, `definitions.tex` L246–249), and the hierarchical remark (`PROOF.md` L19) accurately reflects `definitions.tex` L238.
  - Reset map $J_i : A_i \to 2^V$ depends strictly on the action $a \in A_i$ alone (`delay_t_x -> {x}`, `delay_t_y -> {y}`, `guess_fifth -> {y}`, all other actions `-> \emptyset`), actions/nodes/boxes/locations are pairwise disjoint across all $31$ components, every component has disjoint non-empty $\mathrm{En}_i, \mathrm{Ex}_i$, call ports and exit nodes have zero outgoing edges and $\mathrm{Inv} = \top$, and every regular non-exit node and every return port of every box has at least one enabled outgoing transition (non-blocking).
  - Exact LTS semantics (Rules 1–3 of `definitions.tex` L160–179) and reachability / termination game definitions (`definitions.tex` L183–221, `prelims.tex` L1–178) match `PROOF.md` §2.1 and `verify.py` verbatim.
- **2CM conventions (`2countermachine_intro.tex`):** `PROOF.md` §2.2 uses truncated decrement $r := \max(r - 1, 0)$ (agreeing with standard Minsky decrement on normalized machines and keeping the transition relation total).

---

## 2. Mathematical Verification of Construction and Proofs

1. **Structural specification (`PROOF.md` §4 vs `verify.py`):**
   - Verified 1-to-1 correspondence between §4.1–4.4 and `build_2clk_rta`: exact $31$ components ($2$ unit-wait $M_x, M_y$, $12$ `ChkDiv`, $12$ `ChkMul`, $4$ `ChkFifth`, $1$ `Main`), exact node ownership, invariants, guards, resets, and `P(b)`.
   - Checked `dec_{i, mid, \bar{\mu}}` mode wiring across both $\mu \in \{X, Y\}$: nodes `dec_{i, mid, Y}` and `dec_{i, mid, X}` are distinct and correctly alternate modes ($X \to Y \to X$ and $Y \to X \to Y$).
   - Checked action uniqueness at every location $q$: every $(q, a)$ determines a unique target $q'$.
   - Checked invariant satisfaction on every transition: every reachable $q_{\mathrm{src}}$ has $0 \le \mathrm{act}_\mu < 1$ and $\mathrm{zero}_\mu = 0$; `en_step_s` enforces $\mathrm{zero}_\mu < 1$ so $t \in [0, 1)$, guaranteeing both $\alpha < 1$ and $t < 1$ upon return to $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{LE}/\mathrm{GE}})$.

2. **Lemma 1 (Exact Telescoping Identity & Two-Sided Sandwich):**
   - Inductive proof verified line-by-line, including the split $s_1 = s_0 + s_1'$ across caller return port $\mathrm{rp}$ and $\mathrm{en}_{\mathcal{C}}$ (zero resets on intermediate edge/call port), early saturation $S_j = 1 - w_0$ (inside $M_w$, $\delta_j = 0$ remains legal and subsequent invariants $w \le 1$ force $s_{j+1} = \dots = s_r = 0$), non-negativity/monotonicity $u_0 \le u^{(1)} \le \dots \le u^{(r)} \le \mathcal{E}$, and final return port $P(b_{\mathcal{C}, r}) = \emptyset$ leaving $w = 1$ with $\mathrm{Inv} = (w \le 1)$ forcing delay $0$.
   - Independently verified symbolically in Z3 over exact `Real` arithmetic (35/35 queries `UNSAT`; see §3).

3. **Lemma 2 (Step Checks & Equality-to-$\tfrac{1}{5}$):**
   - Stack-top invariant at $q_{\mathrm{tor}, s}$ verified: $\mathrm{en\_step}_s$ has no internal incoming edges and is reachable solely via $(\mathrm{stepbox}_s, \mathrm{en\_step}_s)$, so popping $\mathrm{ex}_{\mathrm{LE}} / \mathrm{ex}_{\mathrm{GE}}$ always returns to the matching step box and restores $\mathrm{act}_\mu = \alpha$.
   - All sign directions for `Div(n)` ($n \in \{5, 10, 15\}$), `Mul(m)` ($m \in \{2, 3, 5\}$), and `ChkFifth` ($r = 5, B = 4$) verified. Crucially, `Mul(m)` overflow ($m\alpha \ge 1$) forces $t < 1 \le m\alpha$, hence $\mathcal{E} = m + (t - m\alpha) < m$, caught unconditionally by `ChkMulGE`.

4. **Lemma 3 (`VerZero` / `VerPos` Prime Stripping):**
   - Every geometric series bound checked over $\mathbb{Q}$: `VerZero_c` $< 3/10 + 1/4 = 11/20$ (loop + check $< 111/20 = 5.55$), `VerZero_d` $< 2/5 + 1/4 = 13/20$ (loop + check $< 113/20 = 5.65$), `VerPosInit_c/d` $< 2/5 + 3/10 + 1/4 = 19/20 < 1$ (loop + check $< 119/20 = 5.95$), with all intermediate values $\le 1/5 < 1$.
   - Unique prime factorization prevents reaching $1/5$ on any false zero/pos claim; infinite honest-`Mul` stalling is impossible because each step multiplies $\alpha > 0$ by $\ge 2$ (or $\ge 3$) until overflow $m\alpha \ge 1$ traps Achilles in `sink` (and never visits $F$ or $\mathrm{Term}$).

5. **Theorem 1 (§6.1 Soundness & §6.2 Completeness) and Corollary 1 (§6.3 Termination Game):**
   - **Soundness:** Simulation prefix time strictly bounded by $1/5 + \sum_{k=1}^{\infty} \frac{6}{5 \cdot 5^k} = 1/5 + 3/10 = 1/2$ across all instruction types (`DEC c` at $c \ge 1$ uses $2\alpha_k \le 5^{-k}$, total $\frac{12}{5}\alpha_k \le \frac{6}{5 \cdot 5^k}$; `DEC d` at $d \ge 1$ uses $3\alpha_k \le 5^{-k}$, total $\frac{18}{5}\alpha_k \le \frac{6}{5 \cdot 5^k}$). Worst-case total elapsed time across all four cases is strictly $< 1/2 + 15 = 31/2 = 15.5 < 16$. Base case $K = 0$ ($\ell_0 = \mathrm{HALT}$) works cleanly.
   - **Completeness:** Tortoise's counter-strategy $\tau^*$ is well-defined at every reachable Tortoise location (including `tor_fifth_\mu`, where $v \neq 1/5$ holds on every entry under $\tau^*$, and `zt`/`dec`, where $\alpha = 2^{-c} 3^{-d} 5^{-k}$ holds prior to first deviation). First-deviation case split (`en_init` incl. $t = 0$, `en_step_s` incl. $t = 0$ and overflow, false `guess_zero`/`guess_pos`) is exhaustive; under $\tau^*$, `HALT` and `SMILE` are unreachable on non-halting $M$ even in unbounded time.
   - **Corollary 1:** Every stack frame while inside `Main` is a `stepbox_s` mapped to `Main`, so `HALT`/`SMILE` unwind via `(stepbox_s, ex_win)` (`Inv = \top`, `unwind -> ex_win`) in exact elapsed time $0$ to $(\langle \varepsilon \rangle, \mathrm{ex}_{\mathrm{win}}, \nu) \in \mathrm{Term}_{\mathcal{H}_M}$ (including $K = 0$ with empty stack). On non-halting $M$ under $\tau^*$, `ex_win` is unreachable, and all other exits (`ex_LE`, `ex_GE`, `ex_win_C`, `ex_{M_w}`) are only reachable with strictly non-empty stack.

---

## 3. Independent Machine Verification Receipts

1. **Repository verifier (`verify.py`):**
   - Command: `.venv/bin/python -B -W error -u targets/krishna-1408.5968-rta-2clk-tb-game/verify.py`
   - Exit code: `0`
   - Output:
     `PASS: 2-clock time-bounded RTA reachability game reduction verified (strict definitions.tex syntax, exact rational LTS semantics, T=16, all halting challenge/delay profiles reach HALT/SMILE < 16 with 0-time stack unwind, and all cheating Achilles strategies on non-halting 2CM land in SINK; zero-float, AST-clean).`
   - Independent AST scan of `verify.py`: `AST_ISSUES: []` (zero float literals, zero `/` true-division operators, zero `float`/`Decimal`/`Fraction`/`eval`/`exec`/`compile` calls).

2. **Independent structural & edge-case LTS checks (run in-memory against `verify.py`):**
   - `PART1_STRUCTURAL_CONFORMANCE: PASS (31 comps, exact constants, all ret ports non-blocking)` — verified exact 31 component names, exact constant set `{0, 1, 2, 3, 4, 5, 10, 15}`, exact `P(b) \in \{\emptyset, \{x\}, \{y\}\}`, and non-blockingness on every return port of every box.
   - `PART2A_K0_MACHINE: PASS ('TERMINATED', 'HALT', (1, 5), 0)` — immediate-`HALT` ($K = 0$) 2CM terminates at `ex_win` with empty stack in exact time $1/5$, and `verify_init` passes `ChkFifthLE`/`ChkFifthGE` across `zero`/`half`/`full` Tortoise delay profiles in time $\le 21/5$.
   - `PART2B_INCD_K1_WORSTCASE: PASS exact time = (1126, 75) < 31/2 < 16` — `INC d` (`Div(15)`) challenged at $k = 1$ completes and unwinds in exact rational time $1126/75 = 15 + 1/75 < 15.5 < 16$.
   - `PART2C_HIGH_COUNTER_VERPOS: PASS ('TERMINATED', 'HALT', (1464838531, 6591796875), 0) ('TERMINATED', 'SMILE', (62890619, 14062500), 0)` — high-counter machine ($c = 4, d = 3$) passes `HALT` in time $< 1/2$ and `VerPos` challenges on both $c$ and $d$ in time $< 129/20 < 16$.

3. **Independent Z3 exact `Real` symbolic verification (step-by-step LTS encoding):**
   - `PART3_Z3_SYMBOLIC_ALL_7_GADGETS: ALL 35 QUERIES UNSAT (PASS)`
   - Verified all 7 gadget families (`Div(5)`, `Div(10)`, `Div(15)`, `Mul(2)`, `Mul(3)`, `Mul(5)`, `ChkFifth`) directly from the step-by-step LTS transition equations (including explicit `s_0 + s_1'` delay split across caller return port `rp` and `en_C`, early `w = 1` saturation, `w_0 = 0`, and overflow `m\alpha \ge 1`):
     1. Closed-form telescoping identity, time bound $\le r(1 - w_0)$, and non-negativity $u^{(j)} \ge 0$ (`UNSAT`).
     2. Honest `LE` cannot fail or exceed time $r(1 - w_0)$ under any legal Tortoise delays (`UNSAT`).
     3. Dishonest `LE` ($\mathcal{E} > B$) caught by $0$ Tortoise delays (`UNSAT`).
     4. Honest `GE` passes at $0$ Achilles delays in exact time $r(1 - w_0)$ (`UNSAT`).
     5. Dishonest `GE` ($\mathcal{E} < B$, including $m\alpha \ge 1$) cannot pass under any legal Achilles delays (`UNSAT`).

4. **Hygiene check:**
   - Verified 0 local-file URI links and 0 internal swarm/worker labels in `PROOF.md` and `verify.py` (`grep` `RC=1`).
   - Verified 0 local-file URI links in `TARGET.md` (`grep` `RC=1`).

---

## 4. Non-Blocking Minor Observation

- **`PROOF.md` L5 section-number typo:** `PROOF.md` L5 cites `\section{Conclusion}` of `gandalf.tex` as *"Section 4"*, whereas `gandalf.tex` has five top-level `\section` headers (`1. Introduction`, `2. Preliminaries`, `3. Recursive Hybrid Automata`, `4. Undecidability Results`, `5. Conclusion`), so `\section{Conclusion}` is **Section 5**. The LaTeX section title, filename, arXiv version, DOI, and verbatim quote are all accurate; this is a cosmetic off-by-one reference and does not affect the proof or verdict.

# Independent Blind Adversarial Audit (Pass 1)

- **Target:** `targets/azar-toc2005.v001a006-combined-accept-reject/`
- **Auditor:** `audit-3` (Pro / `auto`, strictly blind: inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *Theory of Computing* VoR; did NOT read `notes/` or prior board posts; did NOT modify `TARGET.md`, `PROOF.md`, or `verify.py`)
- **Audit Window (UTC):** `2026-12-26T11:36:23Z` – `2026-12-26T11:41:03Z`
- **Verdict:** **`PASS`** (0 blocking defects; 4 minor non-blocking editorial/precision notes)

---

## 1. Primary-Source VoR Verification

Fetched directly from the canonical publisher (*Theory of Computing*, `doi:10.4086/toc.2005.v001a006`):

- **Landing page:** `https://theoryofcomputing.org/articles/v001a006/` — HTTP `200 OK`, **0 errata / corrigenda / addenda** listed.
- **Canonical VoR PDF:** `https://theoryofcomputing.org/articles/v001a006/v001a006.pdf` — HTTP `200 OK`, `141,234` bytes, `13` pages (printed pp. `105–117`), SHA-256 `94f5a23eb79def3aa8420171220f4af9e50b8e360c00674c38cd2f3953854c06` (**exact match** with `TARGET.md:12`).
- **Bibliographic & date accuracy:** Yossi Azar, Avrim Blum, David P. Bunde, and Yishay Mansour, *Combining Online Algorithms for Acceptance and Rejection*, *Theory of Computing*, Vol. 1 (2005), Art. 6, pp. 105–117; received January 21, 2005; published September 14, 2005 (prelim. SPAA 2003 / SPAA 2004). Matches `TARGET.md:4,19` verbatim (age $\approx 21.3$ years).
- **Exact quote & visual check (PDF p. 10 = printed p. 114, §6 "Conclusions and open problems"):** Visually inspected high-resolution page image and extracted text across all 13 pages. `TARGET.md:21` matches §6 p. 114 character-for-character (including the original comma splice *"for cost, produce an online algorithm"*).
- **Model fidelity (§2, printed p. 108):**
  - Request-by-request online arrivals ($t \ge 1$), unit benefit/cost ($\mathrm{BENEFIT} + \mathrm{COST} = t$), preemption permitted, monotonicity as the sole feasibility assumption (every subset of a feasible set is feasible), randomized & preemptive input algorithms $A$ and $R$ permitted. Matches `TARGET.md:23` and `PROOF.md:22–29`.
  - **Randomization permissibility:** Explicitly allowed by Azar et al. (§2 p. 108 defines competitiveness in expectation for randomized algorithms; §5 uses randomized combiners `REJrand` and `ACC`; §6 p. 114 imposes no deterministic restriction). Both `TARGET.md:27,36` and `PROOF.md:5,11,141` prominently disclose that `ALG` is randomized (10 equiprobable choices, $< 4$ random bits) and make no claim for purely deterministic combiners.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Audited line-by-line (`PROOF.md:1–141`) against §2 (p. 108) and §6 (p. 114):

1. **Algorithm definition (`PROOF.md:33–61`):**
   - Global control state (`BOTH_R`, `H_WAIT`, `H_RACE`, `DUAL_R`) depends exclusively on $t$ and $K_t = \mathrm{COST}_R(\sigma_t) = t - |R_t|$, never on $(b, c)$, $c_A$, or $c_R$. Thus `ALG` is genuinely ratio-oblivious and its control trajectory is independent of $(b, c)$.
   - At each step $t \ge 1$, branches within each state are mutually exclusive and exhaustive (first-matching-branch order), executing at most one state transition per step.
2. **Lemma 1 — Online Validity & Feasibility (`PROOF.md:67–78`):**
   - Verified all 9 global transitions (`BOTH_R -> {BOTH_R, H_WAIT}`, `H_WAIT -> {H_WAIT, H_RACE}`, `H_RACE -> {H_WAIT, DUAL_R, H_RACE}`, `DUAL_R -> {H_WAIT, DUAL_R}`):
     - No retroactive acceptance ($H_t(i, j) \subseteq H_{t-1}(i, j) \cup \{t\}$): critically, on `BOTH_R -> H_WAIT`, player $0$ freezes $S = R_{t-1}$, which all 5 sub-copies of player $0$ already held at step $t - 1$; on `DUAL_R -> H_WAIT`, new holder $q$ freezes $S = R_{t-1} \cap [a_q, t - 1]$, which all 5 sub-copies of player $q$ already held at step $t - 1$; on starting `TRACK_R(i, t)` or sub-copy $(i, 4)$ of `HOLDER(i, t, S)`, the new held set is contained in $\{t\}$; continuing `TRACK_R` / `HOLDER` preserves online validity because $R_t \subseteq R_{t-1} \cup \{t\}$ and $A_t \subseteq A_{t-1} \cup \{t\}$.
     - Feasibility: every copy always holds $\emptyset$, a subset of $R_t$, a subset of $A_t$, or a subset of the previously feasible set $R_{t_H - 1}$; under §2 monotonicity, every copy is feasible at every step.
3. **Lemma 2 — State Invariants (I1)–(I4) (`PROOF.md:82–106`):**
   - Base case ($t = 0$, `BOTH_R`, $K_0 = 0$) and all inductive cases verified, including boundary cases:
     - `BOTH_R -> H_WAIT` at $t = 1$: $S = R_0 = \emptyset \implies 4|S| = 0 = t_H - 1$.
     - `BOTH_R -> H_WAIT` at $t \ge 2$: (I1) at $t - 1$ gives $2 K_{t-1} \le t - 1 \implies |S| = (t - 1) - K_{t-1} \ge (t - 1)/2 \implies 4|S| \ge 2(t - 1) \ge t_H - 1$.
     - `DUAL_R -> H_WAIT` at $t$: (I4) at $t - 1$ gives $1 \le a_q \le 4 a_q = a_{p'} \le t - 1$ and $2 K_{t-1} \le t - 1$, so $[a_q, t - 1] \subseteq [1, t - 1]$ has exact cardinality $t - a_q$ and $|S| \ge (t - a_q) - K_{t-1}$, giving $4|S| \ge 4t - (t - 1) - 2(t - 1) = t + 3 > t_H - 1$.
     - `H_WAIT -> H_RACE` at $t$: cannot occur at $t = 1$ (since step $1$ starts in `BOTH_R` and only one transition executes per step; moreover $K_1 = 1 \implies 4 K_1 = 4 > 1$), so $t \ge 2$ and (I2) at $t - 1$ gives $4 K_{t-1} > t - 1 \implies 4 K_{t-1} \ge t = t_R$ by integrality, whence $t_R \le 4 K_t$ by monotonicity of $K_t$ (which holds even under arbitrary preemptions of $R$, since $|R_t| \le |R_{t-1}| + 1$).
     - `H_RACE -> DUAL_R` at $t$: (I3) at $t - 1$ gives $t - 1 < 4 t_R$ and the guard gives $t \ge 4 t_R$, forcing exact integer equality $t = 4 t_R$, so $4 a_q = a_p = t \le t$ and $a_q = t_R \le 4 K_{t-1} \le 4 K_t$.
4. **Main Theorem (`PROOF.md:110–133`):**
   - **Pointwise cost bound ($\le 17 K_t$):** Verified in all 4 states (`BOTH_R`: $K_t$; `H_WAIT`: $\le t < 4 K_t$; `H_RACE`: $\le t < 4 t_R \le 16 K_t$; `DUAL_R`: $\le K_t + a_i - 1 \le K_t + 16 K_t - 1 < 17 K_t$, and $K_t = 0 \implies \mathrm{COST}_{(b,c)}(\sigma_t) = 0$). Holds deterministically for every $(b, c)$ and every realization of $(A, R)$.
   - **Expected benefit bound ($\ge |A_t|/10$):** Verified $\sum_{b=0}^{1} \sum_{c=0}^{4} |H_t(b, c)| \ge |A_t|$ deterministically in all 4 states (`BOTH_R`: $10|R_t| \ge 5t \ge |A_t|$; `DUAL_R`: $4|R_t \cap [a_q, t]| \ge 4((t - a_q + 1) - K_t) \ge t + 4 > |A_t|$ since $1 \le a_q \le t/4$ and $2 K_t \le t$, so 5 copies of $q$ give $> |A_t|$; `H_WAIT`/`H_RACE`: $4|S| + |A_t \cap [t_H, t]| \ge (t_H - 1) + (|A_t| - (t_H - 1)) = |A_t|$). Because $(b, c)$ is uniform on 10 pairs and independent of $(\sigma, A, R)$ against an oblivious adversary, $\mathbb{E}_{b,c}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10}\,\mathrm{BENEFIT}_A(\sigma_t)$ and $\mathbb{E}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10 c_A}\,\mathrm{BENEFIT}_{\mathrm{OPT}}(\sigma_t)$. Tightness at $t = 1, K_1 = 1, A_1 = \{1\}$ (sum $= 1 = |A_1|$) is exact.

---

## 3. Verification Script, AST Audit, and Clean-Room Checks

### 3.1 `verify.py` Execution & External AST Inventory
- **Command:** `.venv/bin/python -B -W error -u targets/azar-toc2005.v001a006-combined-accept-reject/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  OK: all exact pure-integer checks passed
  ```
- **Code fidelity (`verify.py:52–384`):** Matches `PROOF.md`'s 4-state `ALG` faithfully (local `p = self.p` preserved cleanly on `DUAL_R -> H_WAIT` swap at `verify.py:135–148`), checks Lemma 1 (`L163–169`), Lemma 2 (`L171–185`), and Theorem (`L187–196`) over all $2^{12} = 4096$ non-preemptive $T = 6$ trajectories (`L202–234`), 2000 preemptive LCG torture streams (`L237–345`), and explicit tightness / boundary witnesses (`L348–380`).
- **External AST inventory (`verify.py`, `384` lines):**
  - `AST_NODES = 2615`
  - `IMPORTS = []` (**zero imports**)
  - `AST_BINOPS = [('Add', 19), ('Mult', 26), ('Sub', 14)]`
  - `AST_AUGOPS = []`, `AST_UNOPS = []`
  - `AST_CONSTS = ['bool', 'int', 'str']`
  - `AST_BANNED_NAMES = []` (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Mod`, `Pow`, `divmod`, shifts, bitwise ops, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`).

### 3.2 Independent Zero-Shared-Code Clean-Room Checks
Implemented completely from scratch from `PROOF.md` (zero code imported or copied from `verify.py`):
1. **Workspace sibling check:** `CR_SIBLINGS=0_VERIFIED` (`0` sibling targets across all `targets/*/TARGET.md`).
2. **Exhaustive preemptive enumeration ($T = 5$):** Enumerated ALL `720` valid preemptive $R$-trajectories of length $T = 5$ paired with worst-case $A_t = [t]$ and $A_t = \{t\}$:
   - `CR_EXHAUSTIVE_PREEMPT_T5=PASS trajs=720`
3. **Concrete physical problem feasibility (Call Control on a Line Graph, edge capacity 2):** Simulated 200 independent random instances × 60 steps (`12,000` steps) with concrete interval requests and preemptive $A, R$, directly verifying real physical edge-capacity load $\le 2$ for every one of the 10 copies:
   - `CR_LINE_GRAPH_CALL_CONTROL=PASS steps=12000`
4. **Multi-cycle alternating holder swaps + selective `DUAL_R` preemptions ($T = 5000$):** Exercised 4 alternating holder swaps `0 -> 1 -> 0 -> 1` with selective preemptions inside both $[1, a_q - 1]$ and $[a_q, a_p - 1]$, verifying online validity, feasibility, (I1)–(I4), $\sum |H_t| \ge |A_t|$, $\mathrm{cost} \le 17 K_t$, and the tighter bound $\mathrm{cost} \le 16 K_t - 1$ (for $K_t \ge 1$):
   - `CR_MULTICYCLE_T5000=PASS swaps=4 swap_times=[(1, 0), (19, 1), (306, 0), (3026, 1)] max_ratio=3023/189 min_ben_slack=0`
5. **Boundary & sharpness checks ($K_t = 0$, $K_t = t$, $K = 10$ sharp ratio witness $159/10$):**
   - `CR_EDGES=PASS k0_states=['BOTH_R'] kt_states=['H_WAIT'] kt_min_slack=0 sharp_k10=159/10`

### 3.3 Metadata, Hygiene, and Cleanliness
- `tools/gen_index.parse_target_md`: clean (`slug: azar-toc2005.v001a006-combined-accept-reject`, `status: candidate`, `owner: scout-2`, `updated: 2026-12-26T10:31:12Z`, `identifiers: ['10.4086/toc.2005.v001a006', 'ToC v001a006']`, `contested: False`).
- Hygiene & leaks:
  - `TARGET.md` (`47` L, `4,458` B): `$$` count `0` (even), `$` count `96` (even), zero forbidden leaks (`## Literature Check`, `notes/`, `file://`, internal telemetry), `## Scope and Non-Claims` (`TARGET.md:34–38`) includes `"All arguments and verified computations are not externally peer-reviewed and not formalized in Lean 4."` (`TARGET.md:38`).
  - `PROOF.md` (`141` L, `15,622` B): `$$` count `20` (even), `$` count `726` (even), zero leaks.
- Scratch & cache hygiene: `/tmp/azar_*` deleted (`0` remaining); `0` `__pycache__` / `.pyc` files under target directory; `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

---

## 4. Blocking Defects & Minor Non-Blocking Notes

- **Blocking Defects:** **None.**
- **Minor Non-Blocking Notes (purely editorial/precision):**
  1. **License footer nuance (`TARGET.md:13`):** `TARGET.md:13` accurately quotes PDF p. 1 (*"authors retain copyright; use permitted with attribution"*); the *Theory of Computing* landing page footer additionally links Creative Commons `CC BY-ND 2.0`.
  2. **Adaptive-adversary phrasing (`TARGET.md:29`, `PROOF.md:13–15`):** The pointwise inequality $\mathrm{COST}_{\mathrm{ALG}}(\sigma_t) \le 17\,\mathrm{COST}_R(\sigma_t)$ holds pathwise even against an adaptive adversary; deriving $\mathbb{E}[\mathrm{COST}_{\mathrm{ALG}}(\sigma_t)] \le 17 c_R\,\mathrm{COST}_{\mathrm{OPT}}(\sigma_t)$ against an adaptive adversary implicitly requires $R$ itself to be deterministic or adaptive-competitive (against an oblivious adversary — Azar et al. §2's standard model — it holds unconditionally for any randomized $R$).
  3. **Peer-review / Lean-4 disclaimer placement (`TARGET.md:38` vs `PROOF.md:137–141`):** The required disclaimer appears clearly in `TARGET.md:38` (`## Scope and Non-Claims`), though not repeated inside `PROOF.md`'s `## Remarks`.
  4. **Tighter cost constant ($16 K_t - 1$ vs $17 K_t$):** In `DUAL_R`, since $[1, t_R - 1] \subseteq [1, a_p - 1]$ already omits at least $K_{t_R - 1}$ elements of $R_t$ and $t_R \le 4 K_{t_R - 1}$, one actually has $\mathrm{COST}_{(b,c)}(\sigma_t) \le K_t + (4 t_R - 1 - K_{t_R - 1}) \le 16 K_t - 1$ for all $K_t \ge 1$ (attained tightly by `3023/189` and `159/10` above). `PROOF.md`'s simpler bound $\le 17 K_t$ is completely valid.

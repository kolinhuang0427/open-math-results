# Adversarial Audit — `weed-1503.00141-two-player-war`

**Verdict:** `PASS` *(upgraded from `MINOR_NITS` after Pass-2 verification of staged [PROOF.md](PROOF.md) and [verify.py](verify.py))*

**Audited Artifacts:**
- Target specification: [TARGET.md](TARGET.md)
- Staged proof: [PROOF.md](PROOF.md) (diffed against [notes/draft-proof.md](notes/draft-proof.md))
- Staged verification script: [verify.py](verify.py) (diffed against `scratch/probe_weed/verify.py`)
- Primary source: Jonathan Weed, *"Multinational War is Hard"*, `arXiv:1503.00141v3` (`arxiv_copy_3_2_2015.tex`, fetched independently via `tools/arxiv_fetch.py`).

---

## 1. Executive Summary

The mathematical construction and proofs of **Theorem A** ($\mathrm{NP}$-hardness of two-player War) and **Theorem B** ($\mathrm{NP}$-hardness of existential cycling in two-player War, `2P-War-CanCycle`) in [notes/draft-proof.md](notes/draft-proof.md) are **mathematically sound**. Every reduction size bound ($O(n+m)$ cards and $O(n+m)$ nonnegative integer ranks), rank-interval separation, multiplicity-$1$ barrier, unconditional all-strategy UNSAT soundness invariant (Lemma 2), Theorem A post-Destruction zero-tie dominance bound, and Theorem B cooperative FIFO cycle alignment holds without soundness gaps.

The verdict is `MINOR_NITS` rather than `PASS` solely because of **four localized editorial/script nits** that should be corrected before staging to `PROOF.md` and target-local `verify.py`:
1. **Reversed rank inequality and swapped-block pair list in Lemma 1** ([notes/draft-proof.md](notes/draft-proof.md) L102).
2. **Overstated dummy count in Lemma 1 Pass `0.5`** ($4k_{05} + 1$ written instead of $3k_{05}$, [notes/draft-proof.md](notes/draft-proof.md) L104).
3. **Minor Theorem B exposition polish**: forward reference to undefined $j, k$ in §1.2 (L34), explicit tight-budget check on the straddling pot $t_{\mathrm{src}}$ at $[E - 5, E + 4]$ (L165–166), and exact minimal period $2(j + k)$ without an unnecessary divisor caveat (L170).
4. **Verification script cleanup for staging** (`scratch/probe_weed/verify.py`): replace `math.ceil(math.log2(...))` and two display-only floats with exact integer arithmetic, remove dead line L494 and internal process labels (`preaudit`/`pre-audit`), and relocate to target-local `verify.py`.

---

## 2. Primary-Source Fidelity, Scope, and Novelty

- **Verbatim rules & open problems (`arXiv:1503.00141v3`):** Both block quotations in §1.1 match `arxiv_copy_3_2_2015.tex` lines 46–57 (§2.1 *Rules of War*) and lines 347–355 (§4 *Conclusion*) verbatim. The simulated game matches Weed's `MultiWar` rule set specialized to $2$ players: nonnegative integer ranks with arbitrary multiplicities, smaller rank wins, battles place $3$ face-down cards plus a $4$th reveal, the round winner returns captured cards to the bottom of her deck in any chosen order, perfect information, and a player who runs out of cards loses immediately.
- **Source problem:** $(3, B_2)$-SAT (Berman, Karpinski, Scott, ECCC TR03-049, 2003) is genuinely $\mathrm{NP}$-complete, with every clause having $3$ distinct variables and every variable occurring twice positively and twice negatively ($3m = 4n$, $m \ge 4$). The reduction works for all $n \ge 1, m \ge 2$ with at most $2$ positive and $2$ negative occurrences per variable (covering both even and odd $m$).
- **Scope:** Theorem B directly settles the computational hardness ($\mathrm{NP}$-hardness) of Weed's explicit standalone open problem on existential cycling (Conclusion, L353–354: *"deciding whether a certain configuration can cycle given some choice of strategy"*). Theorem A is honestly scoped as partial progress ($\mathrm{NP}$-hardness) toward Weed's $\mathrm{PSPACE}$-hardness question for two-player War. Forced cycling, `MultiWar` complexity above $\mathrm{PSPACE}$, and fixed-return-order deterministic War are explicitly flagged as open/out of scope.
- **Novelty check:** Web literature search (2015–2026) on Weed's *"Multinational War is Hard"* and two-player War complexity/cycling found no prior proof of $\mathrm{NP}$-hardness for either two-player War or two-player War existential cycling (existing literature covers Weed's multiplayer $\mathrm{PSPACE}$-hardness and concrete deterministic cycle constructions on standard/fixed-order decks).

---

## 3. Line-by-Line Mathematical Verification

### 3.1 Base Construction & Multiplicity Table (§2)
- All closed-form parameters ($k_{05}, \ell_{05} \in \{1,3\}, L_{\mathrm{pot05}}, k_{15}, \ell_{15} \in \{1,3\}, L_{\mathrm{pot15}}, L_{\mathrm{pot2}}, \mathrm{pre\_k}, |P_1| = 5n, b_{\mathrm{base}} = 45n + 34m + L_{\mathrm{pot05}} + 1$) were verified symbolically and programmatically across even and odd $m$ ($m = 2, 3, 4, 5, 6, 20, 21$).
- The strict rank-interval chain in §2.1 (L47–50) and the Exhaustive Multiplicity-$\ge 2$ Table (L54–61) match `build_base`, `build_theorem_a`, and `build_theorem_b` exactly: every rank outside the table has global multiplicity $1$.

### 3.2 Lemma 1 — On-Path SAT Completeness Through `pre_k` (§3.1)
- Phases `1–3b`, `3c–3e`, Pass `0.5`, Pass `1`, Pass `1.5`, Pass `2`, and `pre_k` are all valid and deliver $d_1 = [0, 0, \mathrm{VF\_2}, \mathrm{P2\_D}_0, 0]$ with `P2` holding zero copies of $0$ and $p_{2c} = b_{\mathrm{base}} + \mathrm{pre\_k} < |P_2|$.
- Verified carefully for even $m$ ($m = 2, 4$): the swapped final `3e` block `[R_REV, *, *, *, R_REV, *, R_REV, *]` places `P3B_KEEP` in pair $1$ of block $m - 1$ at global index $4k_{05} = 6m - 4$, keeping all $m$ tokens $T_r$ and all $m$ cards $\mathrm{P3B\_KEEP}$ inside $[0, 4k_{05}]$ while leaving only $\ell_{05} = 3$ cards (two `R_REV`s and one `E3C_D`) outside `pot_05`. Meanwhile `P2`'s $k_{05} \ge 2$ copies of `R_REV` replenish `pot_05` to $\ge 3m$ copies of `R_REV` (exact equality $6 = 3m$ at $m = 2$), and `P2`'s $3k_{05}$ dummies `P05_D` satisfy $3k_{05} \ge 6 > m$ for all $m \ge 2$.
- **Minor Nits 1 & 2** affect only the wording at L102 and L104 (see §5 below); the actual construction and strategy are completely valid.

### 3.3 Lemma 2 — Unconditional All-Strategy UNSAT Soundness Through `pre_k` (§3.2)
Checked adversarially across every phase and all possible `(P1, P2)` return-order permutations (including cooperative `P2` and arbitrary `P1` wrap-around):
1. **Phases `1–2`:** Multiplicity-$1$ `P2_CF` prevents `bat >= 2` in Phase 2, forcing exact $10$-card consumption per variable block regardless of `P1`'s permutation of pot $i$. Placing `LIT_i` at offset $0$ captures $\{t_{i,1}, t_{i,2}\}$; offset $5$ captures $\{s_{i,1}, s_{i,2}\}$; any other offset $p \notin \{0, 5\}$ captures zero clause tokens. Hence every `P1` strategy induces an assignment $\alpha$ falsifying some clause $C_{r^*}$, leaving zero copies of $T_{r^*}, K_r, 0, 1$, all cards $\ge T_0$, and not mid-battle.
2. **Phases `3a–3e` & Pass `0.5`:** Every card in `3a–3d` except `KILL = 1` has global multiplicity $1$, and $\min(d_1) \ge T_0 > 1$, so zero ties occur in `3a–3d` even under `P1` wrap-around. In `3e` and Pass `0.5`, the only non-`KILL` rank of multiplicity $\ge 2$ is `R_REV`. Even if `P1` initiates an `R_REV` tie at the swapped even-$m$ offset $6$ (`-2` from Pass `0.5`), the reveal steps by $+4$ to index $+2$ (`P05_D_1`, multiplicity $1$ since $k_{05} \ge 2$ for all $m \ge 2$) and terminates immediately. Because offsets $4k_{05} - \{3, 2, 1\}$ are multiplicity-$1$ `P05_D` cards, no battle can jump over or swallow `VF_05` (even when $\ell_{05} = 1$). Trailing `KILL`s sweep cleanly (`bat = 0`).
3. **Pass `1`:** Descending order $r = m - 1, \dots, 0$ is crucial and airtight: even if `P1` beats $T_{r^*}$ at offset $0$ using a previously captured $K_{r'}$ ($r' > r^*$), we have $K_{r'} > K_{r^*}$, so `P1` still strictly loses $K_{r^*}$ at offset $1$ (`bat = 0`). Multiplicity-$1$ $U$ and $\mathrm{VF}$ cards prevent any further ties.
4. **Pass `1.5`:** Identical barrier argument via multiplicity-$1$ `P15_D` and `VF_15`, followed by $\ell_{15}$ `KILL`s (`bat = 0`).
5. **Pass `2` & `pre_k`:** Single-copy $K_0, \dots, K_{j-1}$ sit face-down in any ongoing Pass 2 battle, keeping remaining $d_1 \ge K_j$. Missing $K_{r^*}$ guarantees `P2` sweeps all three $0$s; multiplicity-$1$ `P2_D` and `VF_2` prevent boundary crossing into `pre_k`; and card conservation yields $|d_1| \le 5n + b_{\mathrm{base}}$.

### 3.4 Theorem A (§4)
- **Completeness:** $z_1 = 4 \cdot 2^S - 1$, $\mathrm{nz}_1 = 2^S + 1$, $|d_2|_0 \le 5n + b_{\mathrm{base}} + \mathrm{pre\_k} - 5 \le 2^S - 5$, giving $z_1 - (|d_2|_0 + \mathrm{nz}_1) \ge 2 \cdot 2^S + 3 > 0$. Since $0 \notin d_2$ and every card in $\mathrm{nz}_1$ has global multiplicity $1$, zero ties occur after Destruction, so `P2` necessarily reaches $|d_2| = 0$ under trivial `ret1(pot) = pot` against every `P2` strategy.
- **Soundness:** Each Destruction block `[0, 0, 0, 0, DEST_D_t]` has `bat = 0` and net $\Delta |d_1| \le -3$; since $3B = 3(2^S - 1) > 5n + b_{\mathrm{base}}$, `P1` runs out strictly before $p_{2c} = |P_{2,A}|$.

### 3.5 Theorem B (§5)
- **Closed-form identities:** Verified $\mathrm{ge}_2 - \mathrm{ones}_2 = 30n + 10m > 0$, $m_1' = (2 + M_{\mathrm{drain}} + 2B_1) + (4k_{\mathrm{mg}} + 1) = 7 + 6M_{\mathrm{drain}} + 7B_1$, $m_1' - j = 4 + 2M_{\mathrm{drain}} + 4B_1 > 0$, $r_{\mathrm{rem}} > 0$, $j - \mathrm{ge}_2 = m_1' - r_{\mathrm{rem}} - \mathrm{ones}_2 \ge 0$, and $j + k = m_1' + \mathrm{ge}_2$.
- **Straddling pot & merge alignment:** Since $4 \mid (M_{\mathrm{drain}} + B_1)$, $E = 5(M_{\mathrm{drain}} + B_1) \equiv 0 \pmod 4$ and $t_{\mathrm{src}} = \frac{M_{\mathrm{drain}} + B_1}{2} - 1 \ge 2M_{\mathrm{drain}} + 1$ writes the straddling slice $[E - 5, E + 4]$. This pot needs $2$ zeros at $\{E-5, E-1\}$ (out of $\ge 5$), $2$ copies of `DEST_D` at $\{E, E+4\}$, and at most $1$ copy of `DEST_D` in $\{E-4, E-3, E-2\}$ (total $\le 3$ out of $\ge 3$ available). Every subsequent pot in $[E + 5, 2E + 4]$ needs at most $3$ copies of `DEST_D` (and the final pot $[2E - 5, 2E + 4]$ needs $2$ copies of `DEST_D` at $\{2E-4, 2E\}$ plus $1$ zero at $2E + 4 = E + 4k_{\mathrm{mg}}$).
- **Minimal period:** Because `VF_2` (and `P2_D_0`, etc.) occurs with global multiplicity $1$ among the $j + k$ cards $\ge 2$ circulating in the tie-free FIFO queue, the minimal period of $(d_1, d_2)$ is **strictly equal** to $2(j + k)$.
- **UNSAT soundness:** Each of the $M_{\mathrm{drain}} = 5n + b_{\mathrm{base}}$ blocks `[0, 0, 0, 0, DEST_U_t]` drains $\Delta |d_1| \le -3$ with `bat = 0` and zero stolen $0$s/$1$s, killing `P1` strictly before $B_1$ starts under every `(P1, P2)` strategy pair (even cooperative `P2`).

---

## 4. Verification & Independent Adversarial Testing

### 4.1 Provided Verification Script (`scratch/probe_weed/verify.py`)
Executed unseeded, with `PYTHONHASHSEED=1`, and with `PYTHONHASHSEED=2` (all three commands exited with `RC=0`):
```text
check1_genuine_b2_unsat_15_20=PASS n=15 m=20
check2_theorem_a_e2e_and_100x2_adv_p2=PASS
check3_preaudit_regressions_and_m4_100_algebra=PASS
check4_theorem_b_verbatim_M_drain_literal_t0_and_coop_unsat=PASS
ALL_CHECKS_PASSED
```

### 4.2 Independent Clean-Room Adversarial Checks
Using an independent clean-room War simulator implemented directly from Weed's §2.1 rules (with multiset permutation assertions on every return, including `M_merge`):
- **Rank-interval & multiplicity checks:** Verified exact strict ordering of all rank intervals in §2.1 (confirming `VF_3E_max < E3C_D_min < E3D_D_min < R_REV`) and the exact multiplicity table on $(3, B_2)$-SAT ($m = 4, n = 3$), odd-$m$ SAT ($m = 5, n = 5$), genuine $(3, B_2)$-UNSAT ($m = 20, n = 15$), and odd-$m$ UNSAT ($m = 21, n = 18$).
- **Exact `3e` won-pair trace:** Confirmed on $m = 4$ (even) that block $0$ wins `{T_0, R_REV}, {E3D_D, R_REV}, {P3B_KEEP, R_REV}` while swapped final block $3$ wins `{T_3, R_REV}, {P3B_KEEP, R_REV}, {E3C_D, R_REV}` (directly confirming Minor Nit 1).
- **Independent literal $t = 0$ Theorem B cycles:** Verified literal $t = 0$ to exact minimal period $2(j + k)$ on both even $m = 4$ (`per = 18376`, straddling pot available `3` `DEST_D`s and `6` zeros) and odd $m = 5$ (`per = 26724`, straddling pot available `3` `DEST_D`s and `5` zeros — hitting the exact tight lower bounds `3` and `5`).
- **128 independent UNSAT trials (`m = 20` even & `m = 21` odd, Theorem A & Theorem B):** Tested all $10$ Phase-1 `LIT_i` offset cheats $p \in \{0..9\}$, cooperative `P2` (largest-first / reversed returns), aggressive `P1` (smallest-first / largest-first), and random permutations: `128/128` ended with `|d1| == 0`, zero stolen `0`s or `1`s, and `p2c < len(p2)` (`max_p2c <= 1946` vs `len(p2) >= 22535`).
- **40 missing-clause adversarial attacks (`m = 4`, $3$ of $4$ clauses satisfied):** For each missing clause $r^* \in \{0, 1, 2, 3\}$ (including $r^* = 0$, testing descending Pass 1 order when `P1` holds $K_1, K_2, K_3$), ran $10$ aggressive-`P1` + cooperative-`P2` trials on Theorem B: `40/40` ended with `|d1| == 0`, zero stolen `0`s or `1`s, and no `P2` wrap-around.

---

## 5. Pass-1 Nits Resolved Before Staging (Closed in Pass 2)

1. **Fix reversed rank inequality and even-$m$ swapped-block pair list in Lemma 1 ([notes/draft-proof.md](notes/draft-proof.md) L102):**
   - Replace `$\mathrm{E3C\_D} < \mathrm{E3D\_D} < \mathrm{VF\_3E} < \mathrm{R\_REV}$` with the actual §2.1 ordering `$T < \mathrm{P3B\_KEEP} < \mathrm{VF\_3E} < \mathrm{E3C\_D} < \mathrm{E3D\_D} < \mathrm{R\_REV}$` (noting explicitly that `P1`'s `E3C_D`/`E3D_D` cards lose to `VF_3E`, while every card beats `R_REV`, yielding the $3m$ won pairs).
   - Note that the $3$ won pairs per block are `$\{T, \mathrm{R\_REV}\}, \{\mathrm{E3D\_D}, \mathrm{R\_REV}\}, \{\mathrm{P3B\_KEEP}, \mathrm{R\_REV}\}$` on standard blocks, and `$\{T, \mathrm{R\_REV}\}, \{\mathrm{P3B\_KEEP}, \mathrm{R\_REV}\}, \{\mathrm{E3C\_D}, \mathrm{R\_REV}\}$` on the swapped final block for even $m$.
2. **Fix Pass `0.5` dummy count in Lemma 1 ([notes/draft-proof.md](notes/draft-proof.md) L104):**
   - Replace `$4k_{05} + 1 > m$ dummies of rank $\ge \mathrm{P05\_D}_0 > U_{3m-1}$` with `$3k_{05} > m$ dummies of rank $\ge \mathrm{P05\_D}_0 > U_{3m-1}$` (valid for all $m \ge 2$, since $k_{05} \ge 2$ at $m = 2$ gives $3k_{05} = 6 > 2$, and $3k_{05} \ge 3(6m-6)/4 > m$).
3. **Polish Theorem B statement & proof ([notes/draft-proof.md](notes/draft-proof.md) L34, L165–166, L170):**
   - At L34 (Theorem B statement), avoid dangling symbols $j, k$ before §5 (e.g., *"of exact period $O(n+m)$ (specifically $2(j + k)$ in §5)"*).
   - At L165–166, add one sentence verifying the straddling pot $t_{\mathrm{src}} = (M_{\mathrm{drain}} + B_1)/2 - 1$ on $[E - 5, E + 4]$ (needs $2$ zeros at $\{E-5, E-1\}$, $2$ copies of $\mathrm{DEST\_D}$ at $\{E, E+4\}$, and at most $1$ copy of $\mathrm{DEST\_D}$ in $\{E-4, E-3, E-2\}$ — totaling $\le 3$ copies of $\mathrm{DEST\_D}$ and $2$ zeros, within the guaranteed $\ge 3$ and $\ge 5$ available) and the final pot $[2E - 5, 2E + 4]$ (needs $2$ copies of $\mathrm{DEST\_D}$ and $1$ zero at $2E + 4 = E + 4k_{\mathrm{mg}}$).
   - At L170, remove the unnecessary parenthetical `"(dividing $2(j + k)$ if ranks repeat)"` and note that global multiplicity $1$ of `VF_2` (and `P2_D_0`) makes the minimal period **strictly** $2(j + k)$.
4. **Clean up and relocate verification script (`scratch/probe_weed/verify.py` -> `verify.py`):**
   - Replace `math.ceil(math.log2(max(4, ...)))` (L248) with exact integer `(max(4, ...) - 1).bit_length()`, and replace the two display-only floats (`0.0` at L683 and `p2c / pil` at L710) with exact integer tracking/formatting (e.g. `max_p2c` vs `pil`).
   - Delete dead line L494 (`build_base([], n) if False else ...`) and rename internal process identifiers/comments (`pre-audit`/`preaudit` at L8, L484–485, L583, L730, and correspondingly update §6 in `PROOF.md`).
   - Move the script to target-local `verify.py` when staging `PROOF.md` and update the script link to `[verify.py](verify.py)`.

---

## 6. Pass-2 Verification Addendum (2026-12-31)

- **Diff `notes/draft-proof.md` vs [PROOF.md](PROOF.md):** Verified all 79 unified diff lines in full — zero unintended mathematical drift. All three proof nits are cleanly resolved: header links updated to `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`, Theorem B §1.2 forward reference fixed, Lemma 1 rank chain (`T < P3B_KEEP < VF_3E < E3C_D < E3D_D < R_REV`) and even-$m$ swapped-block won pairs fixed, Pass `0.5` dummy count fixed to `3k_{05} > m`, Theorem B straddling pot `[E - 5, E + 4]` and final pot `[2E - 5, 2E + 4]` budgets added, strict minimal period `2(j + k)` stated via multiplicity-$1$ `VF_2`, and §6 updated to match staged [verify.py](verify.py) verbatim. Hygiene lint on [PROOF.md](PROOF.md): zero local file-URI links, zero internal process labels, balanced `$`/`$$` (`$$=44`, `$=1440`), and all relative links resolve.
- **Diff `scratch/probe_weed/verify.py` vs [verify.py](verify.py):** Verified full diff and AST — `import math` removed, `S = (max(4, len(p1) + info["bl"] + info["pre_k"]) - 1).bit_length()`, zero float literals, zero float `/` divisions, dead line removed, and `verify_adversarial_regressions` / `check3_adversarial_regressions_and_m4_100_algebra=PASS` renamed cleanly.
- **Staged verifier execution:** Re-ran `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u targets/weed-1503.00141-two-player-war/verify.py` and `PYTHONHASHSEED=2 .venv/bin/python -B -W error -u targets/weed-1503.00141-two-player-war/verify.py`; both exited `RC=0` with verbatim markers:
  ```text
  check1_genuine_b2_unsat_15_20=PASS n=15 m=20
  check2_theorem_a_e2e_and_100x2_adv_p2=PASS
  check3_adversarial_regressions_and_m4_100_algebra=PASS
  check4_theorem_b_verbatim_M_drain_literal_t0_and_coop_unsat=PASS
  ALL_CHECKS_PASSED
  ```
- **Final Verdict:** **`PASS`** — ready for publication/indexing.

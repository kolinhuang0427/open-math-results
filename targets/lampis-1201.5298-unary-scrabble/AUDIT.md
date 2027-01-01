# Blind Mathematical Audit — `lampis-1201.5298-unary-scrabble`

- **Target:** Unary-alphabet Scrabble ($\Sigma = \{a\}$), open question in M. Lampis, V. Mitsou, and K. Sołtys, *"Scrabble is PSPACE-Complete"* (`arXiv:1201.5298v1`, `conclusions.tex:9–12`; *FUN 2012*, *LNCS* 7288, pp. 258–269; *JIP* **23**(3):284–292, May 2015, Section 5, p. 291).
- **Audited artifacts:**
  - [TARGET.md](TARGET.md)
  - [notes/draft-proof.md](notes/draft-proof.md)
  - [verify.py](../../scratch/probe_lampis/verify.py)
  - Primary source `arXiv:1201.5298v1` (`scrabble.tex`, `introduction.tex`, `defs.tex`, `placement.tex`, `formation.tex`, `conclusions.tex`, `karolina.tex`)
  - Independent adversarial audit scripts: [adversarial_check.py](../../scratch/audit_lampis/adversarial_check.py), [deep_attack.py](../../scratch/audit_lampis/deep_attack.py), [deep_attack_2.py](../../scratch/audit_lampis/deep_attack_2.py)
- **Pass-1 Verdict:** `FAIL` (`fatal = 0`, `major = 3`, `minor = 6`)
- **Pass-2 Verdict (2027-01-01):** `FAIL` (`fatal = 0`, `major = 1`, `minor = 2`)
- **Pass-3 Verdict (2027-01-01):** **`PASS`** (`fatal = 0`, `major = 0`, `minor = 0`)

---

## 1. Executive Summary

The core combinatorial-game engineering of this reduction is **extraordinarily strong and independently confirmed to be mathematically sound**:
- The 8-gadget kit (`411` tiles, bit-for-bit identical between Appendix A and [verify.py](../../scratch/probe_lampis/verify.py)), the `W34E` diagonal wire, the 3-quadrant `SUPER_MERGE` macro-gadget, the global checkerboard invariant $\mathrm{coset}(s) = ((r+c) + \mathrm{bit}(\mathrm{phase})) \bmod 2$, the $\mathcal{C}_0^{(8)}$ strong-connectivity automaton (`1024` states), the `(8Z)^2`-spanning basis jogs (`J_sw`, `J_ne`, `J_40`), and the strict-behind passing-invariance argument all hold up under aggressive live simulation.
- Independent live simulation from scratch confirmed **0/512 failures** across all `256` `A_fwd` and `256` `A_rev` adapters (`start -> adapter -> sink`, zero ignored moves, unique forced moves, runs strictly in `{1, 3, 4}`, strict-behind at every step), **41/41 passes** on continuous worst-case/extremal Lemma 5 connectors, **`min_L1 >= 5`** (including all played tiles) across all distinct gadget junctions (`j >= i + 3`), and a new **3,107-tile, 850-step closed cyclic reverse-order `SUPER_MERGE` test** (`in2 -> out -> loop -> revisit in1`) passing exact minimax under all three passing rules (`none`, `2pass`, `3pass`).

However, the submission **cannot pass as currently written** due to **3 major, blocking defects** (two genuine missing cases / false claims in the Section 5 reduction proof, plus a real assembly bug in `verify.py`'s `build_full_connector` that creates 5 spurious legal moves and went undetected because `verify.py` never simulated its connectors):

1. **Major 1 ([notes/draft-proof.md](notes/draft-proof.md), L166, L246–254, L268):** False geometric claim that $D_4$ rotations/reflections of `split`, `SUPER_MERGE`, and the `deg^+(v_0) = 2` chain realize every degree-3 orthogonal port configuration. Symmetric-T ("Type II") vertices—where `out1, out2` of `split`/`v_0` or `in1, in2` of `SUPER_MERGE` lie $180^\circ$ apart—cannot be realized by any $D_4$ motion of these gadgets, and standard orthogonal drawers (Valiant 1981, Biedl–Kant 1998) do not avoid them.
2. **Major 2 ([notes/draft-proof.md](notes/draft-proof.md), L236–242):** Incomplete degree-type preprocessing in Section 5.1 for general max-degree-3 Generalized Geography ($\deg^- + \deg^+ \le 3$): reachable `(3, 0)` sinks and start vertices $v_0$ with `(0, 3)` or `(0, 0)` are unhandled, and L242 contradicts Step 3's `(0, 2)` start vertex.
3. **Major 3 ([verify.py](../../scratch/probe_lampis/verify.py), L693–715):** `build_full_connector` places `"buf"` wires from `wr = 2..bl[1]-2` and starts each subsequent block at `wr0 = 2`, leaving a 4-cell dead gap (`wr = -1, 0, +1`) at every buffer-to-block boundary. This severs the wire into disconnected fragments and creates **5 spurious base moves** (`6` initial legal moves instead of `1` on `wc_pairs[0]` and `wc_pairs[3]`), undetected because `verify.py` never runs `trace_forced` on `build_full_connector` (nor on the `512` adapters).

All three major defects are cleanly and directly repairable without altering the 8-gadget kit. Once the proof and verifier are revised to fix Majors 1–3 (and the 6 minor items in Section 5), this result will be ready for re-audit toward `PASS`.

---

## 2. Primary Source, Semantics, and Charter Scope Check

Checked directly against `arXiv:1201.5298v1` (`scrabble.tex`, `introduction.tex`, `defs.tex`, `placement.tex`, `formation.tex`, `conclusions.tex`, `karolina.tex`) and CrossRef metadata for *FUN 2012* and *JIP* 2015:

- **Verbatim open problem:** Matches `arXiv:1201.5298v1`, `conclusions.tex:9–12` verbatim (`"What is the minimum-size alphabet or dictionary for which the problem is still PSPACE-hard? In particular, does the problem become tractable when the alphabet contains just one letter, or is the complexity of placing the tiles on the board enough to make the problem hard?"`).
- **Model faithfulness:** In `arXiv:1201.5298v1`, `defs.tex:35–120` defines a position with arbitrary initial board $\mathbf{B}_0 \in \mathbf{M}_{n \times n}(\Sigma)$ and initial scores $(s^1, s^2) \in \mathbb{N}^2$, and Lampis–Mitsou–Sołtys's own constant-parameter hardness proof (`formation.tex:213–233`) places disconnected pre-placed walls, isolated single tiles (`S`, `$`, `*`), and a nonzero constant initial score lead (`Player 2 has a lead of 1 point`). Thus the draft's parameters ($\Sigma = \{a\}$, $\Delta = \{a^3, a^4\}$, $k = 1$, empty background, all runs in $\{1, 3, 4\}$, finite bag $a^{n^2}$, initial scores $(0, 3)$) are completely faithful to the primary source and satisfy `CHARTER.md` scope/substance requirements (a full $\mathsf{PSPACE}$-completeness proof settling a 14.9-year-old explicitly posed open problem).
- **Primary-source precision nits:** See Minor 3 (`formation.tex:383–388` passing rule wording), Minor 4 (*FUN 2012* page range), Minor 5 (Caveat 1 isolated tiles in gadgets), and Minor 6 (Caveat 3 `(0, 0)` preamble error). Note also `karolina.tex` is an un-included file in the `arXiv:1201.5298v1` source archive (not `\input`'d by `scrabble.tex`, which the draft accurately labels a "Companion draft remark").

---

## 3. Major Defects (Blocking `PASS`)

### Major 1 — Unhandled Symmetric-T ("Type II") Degree-3 Vertices in Orthogonal Embedding
- **Locations:** [notes/draft-proof.md](notes/draft-proof.md), L166, L246–254, L268.
- **Exact defect:**
  - L166 asserts: *"because `in1, in2, out` occupy three distinct quadrants `NW, SW, NE`, applying $D_4$ rotations and reflections realizes **every** planar cyclic ordering of two inputs and one output around a degree-3 vertex, and similarly for `split` with ports in `NW, NE, SE`."*
  - L254 places each gadget at $\Phi(x_v, y_v)$ *"choosing a $D_4$ rotation/reflection matching the cyclic order of incident grid directions"*, and L268 extends *"each active port of every vertex/bend gadget straight along its assigned direction"*.
  - On an orthogonal grid, any 3 of the 4 compass rays form a "T" with two opposite arms ($180^\circ$) and one perpendicular stem ($90^\circ$ from both).
  - In `SUPER_MERGE`, `in1` (`NW`) and `in2` (`SW`) are **always $90^\circ$ apart** (`in2` and `out` are $180^\circ$ apart). No $D_4$ rotation or reflection can place `in1` and `in2` $180^\circ$ apart!
  - In `split`, `out1` (`NE`) and `out2` (`SE`) are **always $90^\circ$ apart** (`in` and `out2` are $180^\circ$ apart). No $D_4$ rotation or reflection can place `out1` and `out2` $180^\circ$ apart!
  - Likewise, in the `deg^+(v_0) = 2` chain (`START -> parity_5 -> chir_odd -> split(v_0)`), `out1` and `out2` are $90^\circ$ apart and cannot be mapped by $D_4$ to $180^\circ$-opposite outgoing grid rays.
  - Standard planar orthogonal grid drawers (Valiant 1981; Biedl & Kant 1998) do not guarantee asymmetric-T port orientations at directed degree-3 vertices.
- **Required repair:** Explicitly refine the orthogonal grid drawing by a constant factor (e.g., scale integer grid coordinates by $2$ or $3$), and at every symmetric-T ("Type II") vertex where `out1, out2` (for `split` or `v_0`) or `in1, in2` (for `SUPER_MERGE`) lie on opposite compass rays (say `W` and `E`, with the third edge on `N` and unused compass port `S`), locally reroute one of the two opposite rays (`E`) around two $90^\circ$ bends inside the vertex's empty $2 \times 2$ cell neighborhood so it enters/exits via the unused port `S`. This preserves planarity, increases grid size by only $O(1)$, and converts every degree-3 vertex (and `deg^+(v_0) = 2`) into an asymmetric-T ("Type I") configuration realizable by $D_4$.

### Major 2 — Incomplete Degree-Type Preprocessing in Section 5.1
- **Locations:** [notes/draft-proof.md](notes/draft-proof.md), L236–242.
- **Exact defect:**
  - L234 states Planar Bipartite Max-Degree-3 GG with $\deg^-(v) + \deg^+(v) \le 3$ for all $v \in V$.
  - After Steps 1–2 (deleting edges into $v_0$ and unreachable vertices), two valid degree types remain unhandled:
    1. **Reachable `(3, 0)` sinks:** Step 4 (L240) only handles `(2, 0)` vertices, omitting `(3, 0)` sinks (which have $\deg^- + \deg^+ = 3$).
    2. **Start vertex $v_0$ with `(0, 3)` or `(0, 0)`:** Step 3 (L239) only handles $\deg^+(v_0) = 2$; $\deg^+(v_0) = 0$ (trivial P1 loss) and $\deg^+(v_0) = 3$ (valid under $\deg^- + \deg^+ \le 3$) are omitted.
  - Additionally, L242 claims *"Every vertex now has $(\deg^-, \deg^+) \in \{(0, 1) \text{ [unique } v_0\text{]}, (1, 0), (1, 1), (1, 2), (2, 1)\}$"*, omitting `(0, 2)` despite Step 3 leaving $v_0$ with out-degree $2$.
- **Required repair:**
  - Replace Step 4 with: split every sink $v$ having $\deg^+(v) = 0$ and $\deg^-(v) \in \{2, 3\}$ into $\deg^-(v)$ separate `(1, 0)` sinks (preserving planarity, bipartiteness, and game value since play terminates immediately on entering a sink).
  - Handle $\deg^+(v_0) = 0$ directly (constant losing instance `Inst1_START_TURN_SINK`).
  - Handle $\deg^+(v_0) = 3$ by expanding $v_0 \in V_1$ with two adjacent edges into $v_0 \to u_1 \to u_2$ ($u_1 \in V_2$ forced `(1, 1)`, $u_2 \in V_1$ split `(1, 2)` leading to those two neighbors), which preserves planarity, bipartiteness, max degree $3$, and game value while reducing $\deg^+(v_0)$ to $2$.
  - Update L242 to list $\{(0, 1), (0, 2)\}$ for $v_0$.

### Major 3 — Broken Connector Wire Continuity in `verify.py` (`build_full_connector`) & Missing Live Play Verification
- **Locations:** [verify.py](../../scratch/probe_lampis/verify.py), L693–715 (and L510–550, L650–745).
- **Exact defect:**
  - In `build_full_connector`, each `"buf"` entry calls `place_wire(W, co, DIRS[0][bl[2]], 2, bl[1] - 2)` (L696) and updates `co = (co[0] + bl[1], co[1] + bl[1])` (L697). The next block then starts its first wire at `wr0 = 2` (L700, L706).
  - Because no gadget sits at `co`, omitting `wr = -1, 0, +1` around `co` **cuts the `W34E` wire at every buffer-to-block boundary**.
  - Independent check ([adversarial_check.py](../../scratch/audit_lampis/adversarial_check.py)) attached `start` at `(r1, c1)` on `verify.py`'s exact `build_full_connector` board for `wc_pairs[0]` and `wc_pairs[3]`: instead of `1` initial legal move at `(0, 0)`, the board has **6 initial legal moves** (`((0,0),7)` plus **5 spurious score-3 moves** at the broken buffer ends: `(82, 82)`, `(422, 58)`, `(762, 34)`, `(814, 814)`, `(1046, 166)` on `wc_pairs[0]`).
  - `verify.py` never caught this because `build_full_connector` (and `A_fwd`/`A_rev` in Section 3) only checked `check_runs_set(T)` and initial-tile `min_l1`—never running `trace_forced` on the assembled connectors or adapters.
- **Required repair:**
  - Merge every buffer wire seamlessly into the adjacent straight wire segment (producing a single unbroken wire of length `80 + 24 = 104`, or `160 + 8a` when `A_fwd` is empty, with `wr = 2..wl-2`) so zero artificial gaps occur.
  - Run full live forced-play simulation (`trace_forced` with `check_pass=True` and run checks) from `start` to `sink` (with zero ignored moves) on all `256` `A_fwd`, all `256` `A_rev`, and all `25+` worst-case/extremal full connectors, plus verify `check_runs=True` across every step of all E2E instances (`Inst1`–`Inst4d`) and include a closed cyclic reverse-order `SUPER_MERGE` test (`in2 -> out -> loop -> revisit in1`).

---

## 4. Independent Verification Results (What Passed Rigorously)

Using [adversarial_check.py](../../scratch/audit_lampis/adversarial_check.py), [deep_attack.py](../../scratch/audit_lampis/deep_attack.py), and [deep_attack_2.py](../../scratch/audit_lampis/deep_attack_2.py) (plus `PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_lampis/verify.py`, exit `0`):

1. **Appendix A vs. [verify.py](../../scratch/probe_lampis/verify.py):** Exact bit-for-bit coordinate match across all 8 gadgets (`411` tiles total).
2. **`start` and `sink` across all 4 `(turn, phase)` states:** Verified `start` plays two `7`-point moves `((0, 0), (0, 2))` arriving at `w22 = (2, 2)` in identical `(turn, phase)`, pass-safe on all 4 states; verified `sink` (`[8]`, then `{}`) leaves the opponent strictly behind (`d = +5, +3, -4, -6`) with exact minimax agreement across `none`, `2pass`, `3pass` on all 4 states.
3. **Exhaustive live simulation of all 512 adapters:** Built real boards `start -> adapter -> sink` (zero ignored moves) for all `256` `A_fwd` and all `256` `A_rev` states: **`0/256` and `0/256` failures** (unique forced moves, runs in `{1, 3, 4}` at start and end, strict-behind every step, exact target `(phase, chir, turn, dir, r mod 8, c mod 8)`).
4. **Full live simulation of continuous Lemma 5 connectors:** With continuous buffer-to-wire merging, all `25/25` `wc_pairs` plus all `16/16` extremal worst-case pairs (`max/min A_rev` $\times$ `max/min A_fwd` $\times \pm 360 \times \{7832, 8552\}$) passed full live `start -> connector -> sink` play with `0` leaks, `min_a = 334 >= 311`, `max_perp <= 1285`, `rc_under <= 5`, `rc_over <= 7`.
5. **Played-tile $L_1$ clearance:** Checked `min_L1` on `initial ∪ played` tiles across all 512 adapters and `J_sw`, `J_ne`, `J_40`:
   - Across distinct gadget junctions (`j >= i + 3`): `min_L1 = 5 >= 3` on all 512 adapters and `min_L1 = 19` on `J_sw`, `J_ne`, `J_40`.
   - Note that for `j = i + 2` (incoming and outgoing wires of the *same* `turn_r` gadget), initial `L_1 = 3` drops to `L_1 = 2` once played tiles are included (see Minor 2).
6. **Reverse-order closed cyclic `SUPER_MERGE` test:** Independently constructed a `3,107`-tile closed cyclic board with zero open stubs entering `SUPER_MERGE` via `in2`, exiting `out`, looping back to revisit `in1` (`850` forced steps, every move checked for `runs in {1, 3, 4}` and strict-behind, revisit tail `[7, 7, 7, 7, 7, 4]`, `P1` trapped at `d = -2`, `P2` trapped at `d = +1`, exact minimax verified across `none`, `2pass`, `3pass`).
7. **Incremental move updater exactness:** Verified `verify.py`'s radius-6 incremental `update_moves` matches full `legal_moves_sparse` identically at every single step of `J_sw`, `J_ne`, and `J_40`.
8. **`deg^+(v_0) = 2` long-stub clearance:** Verified `START -> parity_5 -> chir_odd -> split` with `100`-step stubs terminated by sinks (`0` leaks, pass-safe every move).
9. **Editorial hygiene on [notes/draft-proof.md](notes/draft-proof.md):** Zero local-filesystem URI links, zero internal workflow identifiers, zero board sequence tags, balanced `$`/`$$` delimiters.

---

## 5. Minor Findings (Non-Blocking, Fix Alongside Majors 1–3)

1. **Minor 1 — Section 5.4 slab & straight-stub offset arithmetic ([notes/draft-proof.md](notes/draft-proof.md), L198, L225, L274, L279–281):**
   - Lemma 5 (L198) bounds $|(r - r_1) - (c - c_1)| \le 1600$ (relative to $r_1 - c_1$), whereas Section 5.4 (L274, L280) cites this directly as $|r - c| \le 1600$ (relative to $\Phi(x, y)$), dropping the port offset $|r_1 - c_1| \le 160$. Because Lemma 5 internally achieves $1285$ (and Block 4 `A_fwd` stays in `[-734, +729]` relative to $r_1 - c_1$, verified directly—note L225 omitted checking Block 4's interior tiles!), the true bound is $|r - c| \le 1285 + 160 = 1445 \le 1600$. State the sharper Lemma 5 bound `<= 1300` (or state `|r - c| <= 1760` in Section 5.4) and include the 1-line check for Block 4's internal excursion.
   - L279 claims straight stubs ($w_r \in [80, 2048]$) satisfy $|c - r| \le 5$ and $|c + r| \le 5$, and L281 cites `r + c <= 5` for a `SW` stub; this ignores the port offset $|r_0 \pm c_0| \le 160$ (e.g., `deg^+(v_0) = 2` has `out1 = (33, 37)` with $r + c = 70$). Replace `5` with `165` (so `SE` connector vs `SW` stub gap is `>= 3886 - 165 = 3721 >> 3`, and adjacent stubs separate cleanly for $w_r \ge 170$ while near-vertex stubs $w_r \in [2, 170]$ are verified directly per vertex gadget).
2. **Minor 2 — Precision of `L_1 >= 3` decoupling across `wire-gadget-wire` triples ([notes/draft-proof.md](notes/draft-proof.md), L197, L282–283):**
   - Lemma 5(2) (L197) claims every non-adjacent pair of pieces has $L_1 \ge 3$ and L283 invokes Lemma 1(3) (which requires $\|p - b\|_1 \ge 3$ for *played* tiles). For `pieces[i]` and `pieces[i+2]` flanking a single `turn_r` gadget, played tiles reach $L_1 = 2$ (verified on `150/256` `A_fwd` and `136/256` `A_rev`). State accurately that local `wire-gadget-wire` junctions are verified directly by live simulation, while every pair separated by at least one gadget (`j >= i + 3`) maintains `initial ∪ played` $L_1 \ge 5 \ge 3$ so Lemma 1(3) applies globally.
3. **Minor 3 — Passing-rule citation precision ([notes/draft-proof.md](notes/draft-proof.md), L34–35, Lemma 2):**
   - `formation.tex:383–388` literally states *"If she chooses to pass, the other player may also pass. Repeating this a second time ends the game"* (i.e., 4 consecutive passes—2 full rounds—while `karolina.tex:125` specifies 6 consecutive passes), whereas L35 describes `formation.tex:383–388` as "passing twice in a row". Lemma 2's backward induction immediately generalizes to any $m \ge 2$ consecutive passes with higher-score termination; generalize Lemma 2(ii) to arbitrary $m \ge 2$ consecutive passes and quote `formation.tex:383–388` accurately.
4. **Minor 4 — *FUN 2012* citation page range ([notes/draft-proof.md](notes/draft-proof.md), L381):**
   - Lists *LNCS* 7288, `pp. 262–273`. CrossRef (`10.1007/978-3-642-30347-0_26`) gives **`pp. 258–269`**. (*JIP* 2015 `23(3):284–292` matches CrossRef `10.2197/ipsjjip.23.284`.)
5. **Minor 5 — Isolated length-$1$ tiles in Caveat 1 ([notes/draft-proof.md](notes/draft-proof.md), L49):**
   - Mentions isolated length-$1$ `a` tiles in *"straight `W34E` wire segments"*, omitting that 7 of the 8 gadgets (`start`: 6, `turn_r`: 7, `parity_5`: 9, `chir_odd`: 16, `chir_even`: 11, `split`: 15, `merge3q`: 33) also contain isolated `1x1` tiles. Note this explicitly (alongside the fact that Lampis–Mitsou–Sołtys's own `formation.tex:213` places isolated single tiles on $\mathbf{B}_0$).
6. **Minor 6 — Incorrect `(0, 0)` initial-score remark in Caveat 3 ([notes/draft-proof.md](notes/draft-proof.md), L51):**
   - Claims *"if $(0, 0)$ were demanded, a single preparatory turn giving Player 2 a $3$-point head start suffices, since `START` is forced on Player 1."* If Player 1 moves first from `(0, 0)`, a single preparatory turn gives points to **Player 1**, not Player 2. Either omit this aside or state accurately that a 2-turn forced preamble (e.g., P1 scores `3` or `4`, P2 scores `6` or `7`) is needed to reach `(s^1, s^2)` with $s^2 - s^1 = 3$ and Player 1 to move.

---

## 6. Pass-2 Re-Audit (2027-01-01) — Verdict: **`FAIL`** (`fatal = 0`, `major = 1`, `minor = 2`)

Re-audited the revised [notes/draft-proof.md](notes/draft-proof.md) (428 lines) and [verify.py](../../scratch/probe_lampis/verify.py) (1219 lines), and re-ran `PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_lampis/verify.py` (`RC=0`, `17s`, `ALL_CHECKS_PASSED`).

### 6.1 Pass-1 Items Confirmed Resolved
- **Pass-1 Major 2 (§5.1 degree preprocessing):** `(3, 0)` sinks, `deg^+(v_0) = 0`, `deg^+(v_0) = 3` (planar bipartite degree-3 expansion $v_0 \to u_1 \to u_2$), and `{(0, 1), (0, 2)}` summary are all rigorously fixed.
- **Pass-1 Major 3 (`verify.py` connector continuity & live simulation):** `build_full_connector` now seamlessly merges every buffer into the adjacent wire (`pending_buf`, zero `wr = -1..1` gaps) and passes live `fast_trace_forced` (`start -> connector -> sink`, zero ignored moves, `check_pass=True`, `check_runs=True`) across `41/41` connectors (`25` worst-case + `16` extremal, `min_a = 334`, `max_perp = 1259 <= 1300`). All `256` `A_fwd` and `256` `A_rev` pass live simulation with `live_j>=i+3 = 5`, `check_runs=True` is enabled on all E2E tests (`Inst1`–`Inst4e`), and `Inst4e` independently verifies closed cyclic reverse-order `SUPER_MERGE` (`in2 -> out -> loop -> revisit in1`, `|T| = 1537`, `372` steps, tail `[7, 7, 7, 7, 7, 4]`, `P1` trapped at `d = -2`, `P2` trapped at `d = +1`, all 3 pass modes).
- **`D_4` Type I `16/16` coverage and `v_0` orientation:** Verified `D_4` covers all `16/16` Type I triples for both `split` and `SUPER_MERGE`, and perpendicular `(0, 2)` start $v_0$ with rays `(W, S)` leaves `N` free to house the `START -> parity_5 -> chir_odd` chain via a $D_4$ motion sending `(NW, NE, SE) -> (NE, NW, SW)`.
- **Pass-1 Minors 1–6:** Slab bound tightened to `1300` (giving `|r - c| <= 1460`), near-vertex stubs `wr in [2..170]` verified, `j >= i + 3` played `L_1 = 5` stated accurately, Lemma 2 generalized to any $m \ge 2$ consecutive passes, *FUN 2012* pages fixed to `258–269`, Caveats 1 and 3 corrected. Draft hygiene passes (`$$ = 26`, `$ = 1896`, `0` odd-`$` lines, zero local-filesystem URI links, zero internal IDs).

### 6.2 Remaining Blocking Major Defect (Introduced in §5.2 Reroute)

- **Pass-2 Major 1 — `3×` Grid Refinement with Distance-2 Reroute Collides Between Adjacent/Diagonal Type II Vertices ([notes/draft-proof.md](notes/draft-proof.md), L252–255; [verify.py](../../scratch/probe_lampis/verify.py), L532–555):**
  - L252 refines the orthogonal grid by a factor of **`3`** (`(x, y) -> (3x, 3y)`) and claims every vertex at `(X, Y)` has an empty `[-2, +2]^2` neighborhood, then replaces the distance-2 segment `(X + 2, Y)---(X, Y)` by `(X + 2, Y)---(X + 2, Y + 1)---(X, Y + 1)---(X, Y)` (L253).
  - Because `2 + 2 = 4 > 3`, the `[-2, +2]^2` neighborhoods of neighboring original grid vertices **overlap**, producing two explicit planar-embedding collisions:
    1. **Adjacent Type II vertices on a shared horizontal edge:** Let original vertices $u = (0, 0)$ (e.g., `(1, 2)` choice in $V_1$) and $v = (1, 0)$ (e.g., `(2, 1)` merge in $V_2$) be connected by `(0, 0)---(1, 0)` (scaled to `(0, 0)---(3, 0)`), both Type II with same-role rays `W, E` and unused `S`. If $u$ reroutes `E` via `(2, 0)---(2, 1)---(0, 1)---(0, 0)` and $v$ reroutes `W` via `(1, 0)---(1, 1)---(3, 1)---(3, 0)`, both delete the shared sub-segment `(1, 0)---(2, 0)` and **collide at grid points `(1, 1)` and `(2, 1)`**.
    2. **Diagonal Type II vertices connected via an orthogonal bend:** Let $u = (0, 0)$ (`W, E` same-role, `N` third, `S` unused) connect via bend `(1, 0)` to $v = (1, 1)$ (`N, S` same-role, `E` third, `W` unused), scaled to `(0, 0) -> (3, 0) -> (3, 3)`. Applying L253 at $u$ (`(2, 0)---(2, 1)---(0, 1)---(0, 0)`) and its $D_4$ copy at $v$ (`(3, 1)---(2, 1)---(2, 3)---(3, 3)`) makes the single rerouted edge **self-intersect at `(2, 1)`**: `(0, 0) -> (0, 1) -> (2, 1) -> (2, 0) -> (3, 0) -> (3, 1) -> (2, 1) -> (2, 3) -> (3, 3)`.
  - `verify.py` L532–555 only checked a single isolated vertex at `(0, 0)` and did not check pairwise collisions between neighboring Type II vertices.
  - **Clean 1-line repair (either option works):**
    - *Option A:* Keep `3×` scaling `(x, y) -> (3x, 3y)` and use the **1-unit** 2-bend reroute inside `[-1, +1]^2`: replace `(X + 1, Y)---(X, Y)` by `(X + 1, Y)---(X + 1, Y + 1)---(X, Y + 1)---(X, Y)`. Since distinct original grid vertices sit at $L_\infty$ distance $\ge 3$, their `[-1, +1]^2` boxes are pairwise disjoint with $L_\infty$ gap $\ge 3 - 1 - 1 = 1$, leaving `(1, 0)---(2, 0)` intact even if both endpoints reroute the same edge.
    - *Option B:* Increase the scaling factor from `3` to **`5`** (`(x, y) -> (5x, 5y)`) while keeping the distance-2 reroute inside `[-2, +2]^2`, giving $L_\infty$ gap $\ge 5 - 2 - 2 = 1$ between distinct vertices' `[-2, +2]^2` boxes.
    - Update `verify.py` L532–555 to exhaustively check pairwise disjointness and grid-distance $\ge 1$ across all adjacent (`(0,0)` & `(s,0)`) and diagonal (`(0,0) -> bend(s,0) -> (s,s)`) Type II pairs under all $D_4$ orientations.

### 6.3 Remaining Minor Nits (Fix Alongside Pass-2 Major 1)

1. **Pass-2 Minor 1 — Block 4 entry vs. exit phrasing ([notes/draft-proof.md](notes/draft-proof.md), L225–226; [verify.py](../../scratch/probe_lampis/verify.py), L768–774):**
   - L226 states *"Block 4 (`A_fwd`) itself stays within internal excursion $\le 377$ relative to its entry (which lies within $360$ of $r_1 - c_1$, so total $|(r - r_1) - (c - c_1)| \le 360 + 377 = 737 \le 1300$)"*. Block 4's **exit** $(r_2, c_2)$ lies within $360$ of $r_1 - c_1$, whereas its **entry** lies within $360 + 377 = 737$ of $r_1 - c_1$ (as L225 correctly notes!). Fix by citing either the exit-relative bound ($\le 374$, giving $\le 360 + 374 = 734 \le 1300$, and measuring exit-relative excursion in `verify.py` L771) or the entry-relative bound ($737 + 377 = 1114 \le 1300$). Also change L225's leftover `1285 \le 1600` to `1285 \le 1300`.
2. **Pass-2 Minor 2 — Leftover Lemma/pass references ([notes/draft-proof.md](notes/draft-proof.md), L53, L301):**
   - L53 refers to `2-pass` and `Lemma 1 below` (should be `$m$-pass` and `Lemma 2 below`); L301 refers to `with 2-pass termination` (should be `with $m$-consecutive-pass termination ($m \ge 2$)`).

**Final Pass-2 Verdict:** **`FAIL`** (`fatal = 0`, `major = 1`, `minor = 2`) — one trivial grid-scaling/reroute-radius fix away from `PASS`.

---

## 7. Pass-3 Re-Audit (2027-01-01) — Verdict: **`PASS`**

Re-audited the revised [notes/draft-proof.md](notes/draft-proof.md) (428 lines) and [verify.py](../../scratch/probe_lampis/verify.py) (1260 lines), and re-ran `PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_lampis/verify.py` (`RC=0`, `16s`, `ALL_CHECKS_PASSED`):

1. **Pass-2 Major 1 resolved completely (§5.2 L252–255; [verify.py](../../scratch/probe_lampis/verify.py) L535–595):**
   - The $3\times$-refined grid `(x, y) -> (3x, 3y)` now places every Type II 2-bend reroute strictly inside `[X-1, X+1] × [Y-1, Y+1]` via `(X+1, Y)---(X+1, Y+1)---(X, Y+1)---(X, Y)`.
   - Distinct original vertices lie at $L_\infty$ distance $\ge 3$, so their closed `[-1, +1]^2` boxes are pairwise disjoint with $L_\infty$ gap $\ge 3 - 1 - 1 = 1$; all non-incident original grid lines and bends lie at distance $\ge 2 \ge 1$; the middle unit segment `(X+1, Y)---(X+2, Y)` stays untouched even when both endpoints reroute a shared edge; and `N` stays free for `(0, 2)` start $v_0$.
   - `verify.py` L535–595 exhaustively tests all `8` $D_4$ orientations (for both degree-3 and `(0, 2)` start), all `64` adjacent Type II pairs on `(0, 0)---(3, 0)`, and all `64` diagonal Type II pairs on `(0, 0) -> bend(3, 0) -> (3, 3)`, asserting disjoint vertices/edges, $L_\infty \ge 1$, and intact middle segments (`PASS D_4 covers all 16/16 Type I triples (merge & split) + [-1,+1]^2 Type II reroute (8 D_4, 64 adj pairs, 64 diag pairs)`).
2. **Pass-2 Minors 1–2 resolved:**
   - `L225–226`, §6 `L317`, and `verify.py` `L993–999`: `1285 <= 1300` updated; Block 4 (`A_fwd`) bound accurately stated via exit within `360` $\implies$ entry within `360 + 377 = 737` $\implies$ interior within `737 + 377 = 1114 <= 1300` (`PASS Block 4 (A_fwd) internal |r-c| excursion <= 377 (entry <= 737, interior <= 1114 <= 1300 relative to r1-c1)`).
   - `L53` and `L301`: updated cleanly to `$m$-pass` / `Lemma 2 below` and `$m$-consecutive-pass termination ($m \ge 2$)`.
3. **Verifier & hygiene:** `PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_lampis/verify.py` exited `0` (`16s`, `ALL_CHECKS_PASSED`). Draft hygiene passed (`$$ = 26`, `$ = 1922`, `0` odd-`$` lines, zero local-filesystem URI links, zero internal IDs). *(Staging note: when copying `notes/draft-proof.md` to `PROOF.md`, optionally refresh the two pasted verifier output lines at §6 L355 & L367 to match the updated print text above.)*

**Final Pass-3 Verdict:** **`PASS`** (`fatal = 0`, `major = 0`, `minor = 0`).

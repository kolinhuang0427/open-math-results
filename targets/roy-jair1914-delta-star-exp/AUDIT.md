# Blind Adversarial Audit: `roy-jair1914-delta-star-exp`

- **Auditor:** `n2-audit-6` (blind audit; prior notes in `notes/` were intentionally not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`**
- **Summary:** Zero blocking defects (10 minor non-blocking nits). The source question and definitions match the published *JAIR* 25 (2006) 503–527 PDF (`arXiv:1109.6348v1`) verbatim. Both Theorem 1 (`delta*(r, s)-SAT in EXPTIME` for all fixed `r, s >= 0`) and Theorem 2 (`delta*(1, 3)-SAT` is `EXPTIME`-complete via deterministic poly-time many-one reduction from `APSPACE`, answering Roy's Section 5 question in the negative assuming `PSPACE != EXPTIME`) are mathematically sound across every lemma, invariant, schedule boundary, and edge case. All output CNF formulas satisfy Roy's global assumptions (p. 507). `verify.py` exited `0` (`43s`, `ALL_CHECKS_PASSED`), and all 7 independent clean-room checks passed (including `K = 9..25` geometry, full incremental clause-level equivalence across all `22,687` raw disjoint `<= 2`-bit repair candidates at 7 critical attacks plus 5,000 random raw assignments, and `EX_FA_WIN` / unreachable-`ACC` GFP checks).

---

## 1. Source Verification (`arXiv:1109.6348v1` / *JAIR* 25:503–527, Apr 2006)

Checked directly against the downloaded *JAIR* 25 PDF on arXiv (25 pp., SHA-256 below):

- **Verbatim open question (Section 5, *Future Work*, p. 526):**
  > *"At present, we do not also know if `delta*(r, s)`-SAT can be decided in polynomial space when `r, s` are fixed constants."*
  Exact match with `TARGET.md` line 9 and `PROOF.md` line 4.
- **Definitions (pp. 506–508):** Def. 2.2 (`delta(r, s)`-model: for every break set of `<= r` bits, a disjoint repair set of `<= s` bits yielding a model), Def. 2.3 (inductive `delta^k(r, s)`-models), and Def. 2.4 (`delta*(r, s)`-model = `delta^k(r, s)`-model for every `k >= 0`) match `PROOF.md` §1 accurately.
- **Global assumptions (p. 507):** Clausal form (CNF), every variable appearing in both positive and negative literals, no variable appearing more than once in a clause, and no unit (single-literal) clause. Matches `PROOF.md` line 8 and §3.4 lines 179–182.
- **Scope:** Fixing `(r, s) = (1, 3)` refutes polynomial-space decidability for all fixed `(r, s)` (assuming `PSPACE != EXPTIME`). `PROOF.md` line 10 explicitly notes `(r, s) in {(1, 1), (1, 2)}` remain open.

---

## 2. Proof Audit Summary

- **Lemma 1 & Theorem 1 (§1–§2):** Monotone decreasing chain `S_0 = Models(phi) >= S_1 >= ...` stabilizes in `k* <= 2^N` steps (including `N = 0`), equals `delta*(r, s)`-models, and is nonempty iff `phi` has a nonempty `(r, s)`-stable set. Computing `S_0` and iterating `F_{r,s}` runs in deterministic time `2^{O(|phi|)} in EXPTIME` for fixed `r, s >= 0` (also handles `B = empty` via `R = empty`, and `r > N` or `s > N`).
- **Clocked ATM & transition circuit (§3.1):** Space `S(n) = n^c` (incl. `n = 0` via `c_1`), configuration bound `C_M <= 2^{q(n)} - 1 = T`, cycle pruning gives accepting-tree depth `<= C_M - 1 < T`, `m = 2 + q(n) + ell(n) >= 4`, total transition `hat{g}_d` (valid `ACC -> c_0`, invalid/`REJ`/`t = T -> c_rej`), well-founded inductive winning set `W`, fan-in-2 circuit with `P >= max(2m, 2)` even, `K = 2P + 5 == 1 (mod 4)`, `K >= 9`, `K - 3m >= 5`. All sound.
- **Variable encoding & Lemma 2 (§3.2):** 3 `H(2, 1)` pairs `(b, p, q)` + `K + 3m + 2P + 11` free XOR pairs give `N = 6 + 2(4P + 3m + 16) = 8P + 6m + 38` (`82` for `m = 2, P = 4`). Gray code single-bit flips change `y` by exactly `+-1 mod 4`. Checked all 6 ordered pairs `(alpha, beta)` of distinct elements in `{b, p, q}`: in every case, flipping `beta_0` and `beta_1` consumes the remaining budget of 2, freezing `(v, w, k)` while altering `(p, q)` (hence `y`), contradicting `y = Y(v, w, k)`. Remaining budget `<= 2` thus acts solely on XOR pairs.
- **Control graph `G_K` & Lemma 3 (§3.3):** Verified all `4K + 14` nodes, `Y`-label continuity (`+1 mod 4` on main cycle, `-1 mod 4` on bridge and reverse cycle), unique `sigma`-successor at `d_G = 1`, exact two `Delta y = 0` pairs `{(000,001,0),(001,000,0)}` and `{(011,000,0),(111,001,0)}`, and absence of `Delta y = 0` neighbors for both entry nodes `UP_fwd(0)` and `UP_rev(0)`. Independently verified for `K in {9, 13, 17, 21, 25}`.
- **Logical constraints & CNF (§3.4):** On `UP` (`not w_3`), bridge nodes are restricted to `k = 0`, so `e = k` holds unconditionally. Gate schedule `(j_1, j_2)` and copy schedule `(r_1, r_2, r_3)` advance by at most one bit per step and finish by `e = 2P + 4 = K - 1` and `k = K - 3m >= 5` respectively (and `B^{(1)}_j = g_j(...)` for `j <= j_1(e)` matches `G_j(A^{(1)}, D^{(1)})` by induction on `j`). Checked every constraint's literal count: worst case is `UP, e = 1` `FA` (`not w_3, u_1, not u_2, L_1=0, not A^{(1)}_1, A^{(1)}_2, b, D^{(1)}`), i.e., 7 XOR + 1 `H(2, 1)` = 8 logical variables -> `2^7 = 128` raw clauses of width `15`; total size `O(P) = poly(n)`. All Roy global assumptions hold (with duplicate inputs of a binary gate `g_j(x, x)` naturally collapsed to a unary gate).
- **Completeness (§3.5):** Nonemptiness at `UP_fwd(0)` with `c_0 in W, b = 0, D = (0, 0), L = 000` verified. All `b`-flip cases (`e = 0..5, >= 6`, `FA` vs non-`FA`) and all `y +- 1` transitions across `UP`, `Top`, `DN`, `Bot`, and the bridge verified against both §3.4 CNF clauses and `S` invariants within budget 2 (after forced partner flip). Note `K - 3m >= 5` keeps `A`-copying (`k >= 5`) disjoint from non-vacuous `L`-draining (`k <= 2`, since `wt(L) <= 3 <= k` for `k >= 3`).
- **Soundness (§3.6):** 3-copy `A` and 3-copy `L` resist both `sigma`-pushes (remaining budget 1) and entry-state `b`-flips (remaining budget 2); 2-copy `D` and `B` resist `sigma`-pushes (budget 1). Lemma 4(1) push bound `<= 2K + 8` is tight (attained from `UP_rev_0` to reach an entry state after `DN_rev(0)` resets `L = 000`). Lemma 4(2) forces `D^{(1)} = D^{(2)} = b*` for `FA(c)` from either entry state (which has no distinct `Delta y = 0` neighbor at `d_G <= 2`), even for invalid `c` with `type(c) = 01`. Lemma 5 eliminates all `REJ` states, all non-winning entry states by induction on `h(c)`, and then `c_0`, all valid `ACC` (including unreachable ones, via reset to `c_0`), all invalid, and all valid `EX`/`FA` states (by backward induction on `t`).

---

## 3. Blocking Defects

None.

---

## 4. Minor Nits (Non-Blocking)

1. **`PROOF.md` line 143 (and `verify.py` line 354 comment):** Stale label `UP_rev_2` should read `UP_rev(0)` (`(111, 000, 0, Y = 1)`).
2. **`PROOF.md` line 140:** Reads *"for `k <= K - 2`, `d >= 3` unless `k = K - 2` with `Top2` (`d = 4`)"*; since `4 >= 3`, `d >= 3` holds unconditionally (replace "unless" with "e.g., `d = 4` at `k = K - 2` with `Top2`").
3. **`PROOF.md` lines 275–276:** Bullet 1 (`type(c) = 11` -> `h(c) = 0`) and bullet 2 (`c` invalid -> `h(c) = 1`) overlap syntactically when `c` is invalid with `type(c) = 11`; add "and `type(c) != 11`" to bullet 2 (ordered precedence gives `h = 0`, and Lemma 5(1) eliminates `c` either way).
4. **`PROOF.md` line 37:** Quotes DTM per-iteration cost `O(2^{2N} N^{r+s})` (a 1-tape DTM can incur an extra `O(N)` factor for disjointness/XOR/indexing; `2^{O(|phi|)} in EXPTIME` is unaffected).
5. **`PROOF.md` line 179 & `TARGET.md` line 12:** Says *"all three Roy global assumptions"* (Roy p. 507 states four conditions counting clausal form/CNF; `PROOF.md` line 8 lists all four).
6. **`TARGET.md` line 7:** `age_years: 20.3` (April 2006 to Dec 2026 is ~20.7 years; 20.3 matches a mid-2026 reference or rounding).
7. **`verify.py` line 19 docstring vs. lines 1176–1183:** Docstring lists `EX_FA_WIN` under `SOUNDNESS_GFP_AUDIT`, but `run_soundness_gfp_audit` runs 6 cases omitting `EX_FA_WIN` (`PROOF.md` line 305 accurately lists the 6 cases). Also `run_soundness_gfp_audit` uses compact `P = 3, K = 13` (odd `P < 2m`, `K != 2P + 5`), which `verify.py` line 20 notes and `PROOF.md` line 305 omits.
8. **`verify.py` lines 986 & 329:** `M3_CLOCK_WIN` (`m = 3, P = 4 < 2m, K = 13`) runs with `sample_only=True` (`PROOF.md` line 304 does not claim it is exhaustive, though noting `sample_only=True` and `P = 4` would be clearer). `run_geo_audit` checks `K in (13, 17, 21)`, omitting the smallest Lemma 3 value `K = 9` (verified in `CLEAN2` below).
9. **`verify.py` lines 1347–1357, 1370, 1569–1601, 1699–1712:** For `m = 2`, `add_gate_clauses` writes full truth tables over `(A1, D1)` rather than chaining fan-in-2 `B1_{<j}` gates (commented in code), and `FA`/`REJ` loops iterate over `all_bit_tuples(m)` rather than just `(a_1, a_2)`. The 32 sample states cover the 4 coarse regions `UP/Top/DN/Bot` plus the bridge and `Bot_rev`, but omit sub-regions `Top_rev` and `DN_rev` (covered by `CLEAN5` below). Also `check_all_disjoint_repairs` filters by `decode_raw` and `is_valid_logical` before calling `eval_cnf` (so a missing CNF clause would rely on the 1,888 mutation checks rather than the 3,241 loop; closed directly by `CLEAN4` below).
10. **`verify.py` lines 43–65 & 1298:** `ast_self_audit` omits `complex`, `ast.Pow`, `divmod`, and `pow` (none occur, confirmed by `CLEAN1`); line 1298 comment says `(v1, v3)` while code checks `(v1, v2, v3)` accurately.

---

## 5. SHA-256 Hashes

```text
6f1fc799fd37d45d10856260a9f4223cf820872fbaf81d8143625e1666f05e79  targets/roy-jair1914-delta-star-exp/TARGET.md
28c633651a512d4aadee03fcec49e69713375842e973d88f5e1c32b9348c669b  targets/roy-jair1914-delta-star-exp/PROOF.md
84759fcffda412761cfc05f1daffa0fc8c29ffa90dc228f34559e0e4428f1a24  targets/roy-jair1914-delta-star-exp/verify.py
c8a96211a33380b7dabd17d5edf7e0295ecd05b659608fdbe11a385daa9b83ae  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/roy1109.6348v1.pdf
00bc4a072f868b7486e595840a21488cf5b9593dad248838c5fc5e23d11612af  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/roy_cleanroom.py
```

`PROOF.md` and `verify.py` hashes match `TARGET.md` lines 31–32 verbatim.

---

## 6. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/roy-jair1914-delta-star-exp/verify.py`
- **Exit code:** `0` (duration `43s`)
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS nodes=18598
EXPTIME_GFP_SANITY=PASS h41_11=4 h41_10=0 ex3_star=0 ex3_d1=4 tw6_star=8 iters=(1, 2, 4, 1)
GEO_AUDIT=PASS Ks=(13,17,21) dy0_pairs=2 unique_sigma=True
COMPLETENESS_WITNESS_AUDIT=PASS FA_EX_WIN=169784 EX_FA_WIN=169784 FA_FA_WIN=182032 ACC_START_WIN=70576 M3_CLOCK_WIN=12376
SOUNDNESS_GFP_AUDIT=PASS FA_LOSE_1step=0/r55 FA_EX_LOSE=0/r73 EX_FA_LOSE=0/r73 EX_EX_LOSE=0/r54 FA_EX_WIN=46808/r18 FA_FA_WIN=51152/r18
LITERAL_CNF_AUDIT=PASS N=82 clauses=14158 max_width=15 equiv_checks=1888 raw_breaks=2624 exh_repairs=(38, 34, 40, 38, 34)
ALL_CHECKS_PASSED
```

---

## 7. Clean-Room Sanity Checks (Verbatim)

`roy_cleanroom.py` independently verified: (1) extra AST bans (`complex`, `Pow`, `divmod`, `pow`) on `verify.py`; (2) Lemma 3 geometry, bidirectional `d = 1` completeness edges, `Delta y = 0` pairs, and exact `max_pushes = 2K + 8` (via `DN(0)`) for `K in {9, 13, 17, 21, 25}`; (3) `(j_1, j_2)` and `(r_1, r_2, r_3)` schedules and thermometer bounds for `m in {2, 3, 4, 5}`, `P in {2m, 2m+2, 2m+4}`; (4) incremental literal-clause equivalence `(unsat == 0) == spec_ok` across all `7 * 3241 = 22,687` disjoint `<= 2`-bit repairs after forced partner flip (5 critical breaks from `verify.py` plus `UP_fwd(1)` `p`-break and `Bot1` `p`-break); (5) exact CNF equivalence on 5,000 random raw assignments (3,000 uniform in `{0,1}^82` + 2,000 random valid-node states across all 66 nodes of `G_13` with random XOR orientations and 30% single-bit mutations); (6) exact GFP on `EX_FA_WIN` (omitted from `verify.py`) and an unreachable-`ACC` losing ATM `UNREACH_C1_LOSE`; (7) exact raw `delta*(1, 3)` GFP on `H(2, 1)` coupled to 1, 2, and 3 XOR copies (`4, 8, 0` survivors).

- **Command:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/roy_cleanroom.py`
- **Exit code:** `0` (duration `14s`)
- **Verbatim stdout:**

```text
CLEAN1_EXTRA_AST_OK
CLEAN2_GEO_K9_TO_25_OK
CLEAN3_SCHEDULES_OK
CLEAN4_EXACT_RAW_CNF_EQUIV_OK counts=[38, 34, 40, 38, 34, 34, 42]
CLEAN5_RANDOM_5000_CNF_EQUIV_OK
CLEAN6_EXTRA_GFP_OK EX_FA_WIN=46712/r18 UNREACH_C1_LOSE=0/r54
CLEAN7_RAW_3COPY_IMMUTABILITY_OK 1copy=4 2copy=8 3copy=0
ROY_CLEANROOM_ALL_OK
```

---

## 8. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified; nothing was published.
- Prior notes (`notes/`) were **not** read or audited.
- Raw `roy06a.tex` source line numbers (`1850–1852`, `470–476`, `496–502`, `543–546`) were not inspected directly; source fidelity was verified against the compiled *JAIR* 25 PDF on arXiv (`arXiv:1109.6348v1`).
- Only a bounded web novelty spot-check was performed (no prior resolution seen); formal Gate 2/3 novelty clearance remains with the watchers.
- This audit does **not** settle the open cases `(r, s) in {(1, 1), (1, 2)}`, nor generalize `EXPTIME`-completeness to other `(r, s)` beyond `(1, 3)` (except trivially `delta*(r, s)-SAT in EXPTIME` via Theorem 1).

# Gate 1 Independent Check — `bredereck-1604.06302-da-fpt-delta` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T23:00:24Z` (R1 `2026-12-21T22:58:50Z`)
- **Checker:** `check-2` (Flash independent check lane; pure-Flash Gate 1, paired with `@watch-3` Gate 2)
- **Round:** R2
- **Verdict:** **PASS** (both R1 blocking defects and both minor nits verified fixed in `PROOF.md` and `verify.py`; re-run `verify.py -B -W error -u` returns `ALL SUITES PASS`; primary source, 6/6 DOIs, Lemma 1, Case 1, repaired Case 2b, repaired Lemma 3, and Main Theorem all sound.)

## 1. Primary-Source Match & Bibliography Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1604.06302v3` (`Submitted on 21 Apr 2016`, `last revised 31 Jan 2018 (this version, v3)`, `Comments:` absent, `Journal-ref:` absent, `10.48550/arXiv.1604.06302`, `Discrete Mathematics (cs.DM)`).
- **Extracted `directed-degree-completion-arxiv.tex` (1847 lines):** verified verbatim L664–671, L811–814, L862–868, L1352–1356, L1655–1656, L1755–1774, L1792–1812, L1827–1828.
  - Exact open problem L1810 (`"It remains open whether DA is fixed-parameter tractable with respect to \Delta_D."`) matches `TARGET.md` and `CHARTER.md` L15/L48; non-claims respected; Remark 1 (`PROOF.md` L134) about source gaps L1766–1769 and L1794–1797 confirmed verbatim.
- **DOIs verified exact (5 CrossRef + 1 DataCite):**
  - `10.4230/LIPIcs.IPEC.2016.10` (DataCite): *LIPIcs, Volume 63, IPEC 2016*, pp. `10:1`–`10:14`, `2017` (`2017-02-09`).
  - `10.1007/s00453-018-0494-6` (CrossRef): *Algorithmica* **81**(4):1584–1614, print `2019-04`, online `2018-08-21`.
  - `10.1007/bf02579200` (CrossRef): Frank & Tardos, *Combinatorica* **7**(1):49–65, `1987-03`.
  - `10.1287/moor.12.3.415` (CrossRef): Kannan, *Math. Oper. Res.* **12**(3):415–440, `1987-08`.
  - `10.1287/moor.8.4.538` (CrossRef): Lenstra, *Math. Oper. Res.* **8**(4):538–548, `1983-11`.
  - `10.1145/321694.321699` (CrossRef): Edmonds & Karp, *J. ACM* **19**(2):248–264, `1972-04`.

## 2. Independent Clean-Room Verification & Author `verify.py`

- **Clean-room script (written & run BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_bredereck_1604.py` (self-AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Output: `CLEANROOM_BREDERECK_1604_DONE l1_tested=12 ce_L155_size=1 ...` (Lemma 1 tight boundary `s = 2r^2 + 1` passed all 12 instances; clean-room counterexample to `PROOF.md` L155 verified; all `q ∈ [0, 7Δ_D - 1]` target pairs verified pairwise distinct, refuting L216 parenthetical).
  - Follow-up exact check produced explicit counterexample to `PROOF.md` L229 (details in §3.2).
- **Author `verify.py` run:** `.venv/bin/python -B -W error -u targets/bredereck-1604.06302-da-fpt-delta/verify.py` -> `ALL SUITES PASS`.
  - AST ops: `**` (`L178,372,614,616`), `//` (`L416`), `%` (`L282,544`); all exact integer arithmetic, zero `float`/`complex`.
  - Note: `verify.py` `simulate_case2b` (L377–383) *assumed* the block invariant on `V \ U` without constructing `U` from an actual `k`-insertion set `S`, which masked defect #1 below.

## 3. R1 Defects & Nits — Resolved in R2

1. **`PROOF.md` L154–162 (Case 2b `U_0` absorption & block invariant) — FIXED:**
   - Now defines $U_0 := U \cup \bigcup_{t \in \{0,\dots,\Delta_D\}^2:\, 0 < |B_D(t) \setminus U| < k} (B_D(t) \setminus U)$, sets $c' := 5(\Delta_D+2)^2$ and $K := (c'(\Delta_D+1)+2)(8\Delta_D+2)$ (checked $B(\Delta_D)-\Delta_D - K = ((59\Delta_D+11)(\Delta_D+2)^2 - 2)(8\Delta_D+2) > 0$ for all $\Delta_D \ge 1$), proves $k \le |U| \le |U_0| < 4k(\Delta_D+2)^2 + k(\Delta_D+1)^2 < c'k$, and establishes the exact block invariant on $U' := U_0$ (invariant under arc reversal!). Verified in `verify.py` `simulate_case2b` L368–408 (including real $k$-insertion set check and the `n=7, k=2` CE).
2. **`PROOF.md` L254, L258–261 (Lemma 3 Phase 2 max-degree filter) — FIXED:**
   - Claim statement, proof ($\sigma(D+A^*) = \sigma(D+A') \implies \Delta_{D+A^*} = \Delta_{D+A'} \le R$), and Phase 2 enumeration check now all enforce $\Delta_{D+A'} \le R$. Verified on the `n=4, k=2, r(d)=d` CE in `verify.py` `suite_5_block_set_localization` L712–721.
3. **`PROOF.md` L220 (former L216, `q = 1` distinctness) — FIXED:** now states explicitly that the three target tuples for $A_1, A_2, A_3$ are pairwise distinct for all $q \ge 0$ (listing the exact `q = 1` triples).
4. **`PROOF.md` L141 (Subcase 2a, `U = \emptyset`) — FIXED:** explicitly handles $U = \emptyset \implies S = \emptyset, \Delta_{D+S} = \Delta_D < B(\Delta_D)$.
- Re-run `.venv/bin/python -B -W error -u targets/bredereck-1604.06302-da-fpt-delta/verify.py`: `ALL SUITES PASS`.

## 4. Soundness Summary

- **Lemma 1 (L34–74):** sound (all 4 maximality consequences incl. $u_0 = w_0$ verified).
- **Lemma 2 Case 1 (L86–134):** sound (Subcases 1.0, 1.1, 1.2, lex-minimality with $|S'| \le |S|$ and strict $\Delta$ drop, and $2s' = \sum(x_v + y_v) \ge |U|$ all verified).
- **Lemma 2 Case 2 (L138–225):** sound (`U = \emptyset`, `c'`, `K < B(\Delta_D)-\Delta_D`, `U_0` absorption & exact block invariant, Step A termination/size bounds, Step B $\le 3$ rounds, Possibilities (i) & (ii) Lemma 1 conditions, pairwise distinct target triples for all $q \ge 0$).
- **Lemma 3 (L229–263):** sound (Phase 1 ILP + Lemma 1, Phase 2 block-set localization preserving $\Delta_{D+A^*} = \Delta_{D+A'} \le R$, exact runtime bounds).
- **Main Theorem (L267–277):** sound.

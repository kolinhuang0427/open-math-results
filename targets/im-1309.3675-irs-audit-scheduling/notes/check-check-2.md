# Gate 1 Independent Check — `im-1309.3675-irs-audit-scheduling` (`check-2`)

- **Timestamp (UTC):** `2026-12-22T00:27:22Z`
- **Checker:** `check-2` (Flash independent check lane; pure-Flash Gate 1, paired with `@watch-3` Gate 2)
- **Round:** R1
- **Verdict:** **PASS** (zero blocking defects; `arXiv:1309.3675v1` L259 & `DagSemProc.10071.3` pp. 5–6 verified verbatim, Claims 1–3 & Theorem 1 100% airtight, clean-room exact check and `verify.py` both pass with zero floats. 2 tiny non-blocking polish notes in §4.)

## 1. Primary-Source Match & DOI Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1309.3675v1` (`Submitted on 14 Sep 2013`, `Journal-ref:` absent, `10.48550/arXiv.1309.3675`).
  - `maxflow_bcast_ver_4.7.tex` (1524 lines): L259 matches `TARGET.md` L31 verbatim (*"It remains open if the Tax Scheduling problem is NP-hard or not."*), and L216–219 (`thm:fmax-main-det`, Theorem 1) confirms Im–Sviridenko's PTAS for maximum flow time (`PROOF.md` L174).
- **Dagstuhl OA PDF (`doi:10.4230/DagSemProc.10071.3`, DataCite verified 2010):** downloaded from `drops.dagstuhl.de` (24 pp., 252,693 bytes) and extracted pp. 1, 5, 6 verbatim via PDFKit.
  - Confirmed Marek Chrobak's *IRS audit scheduling* (pp. 5–6): exact match to `TARGET.md` L35–37 (unit slots `[a, a+1)`, married couples may share overlapping slot, unmarried must differ; secondary equal-length `d_j - r_j = K` question explicitly disclaimed as open in `TARGET.md` L45 & `PROOF.md` L173; TU-ILP remark for constant `|r_j - r_i| = D` verified).
  - Full `CHARTER.md` L15/L48 compliance.

## 2. Independent Clean-Room Exact Verification

Written and executed **before** reading author's `verify.py`:
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_im_1309.py` (self-AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Output: `CLEANROOM_IM_1309_PASS cases=6 plus_direct_unsat_sat=True`
  - Verified Claim 1 monotonicity, boundaries, and closed forms (`q_t = 3t - 2`, `q_{m+i} = 3m + 2i - 1`), Step 2 window/singleton-overlap bounds, exact `3-SAT ⇔ Q_IRS` (6 SAT/UNSAT cases incl. repeated literals and `n=1, m=1`), greedy forward schedule compilation validated literally against `[L_a, S+k]` and `[S+k, R_b]`, and an independent zero-assumption direct IRS backtracking solver on `n=1, m=1` (`T=15`) plus artificial `S=2` (`T=6`) SAT and UNSAT `Q_IRS` instances.

## 3. Author `verify.py` Audit & Run

- Command: `.venv/bin/python -B -W error -u targets/im-1309.3675-irs-audit-scheduling/verify.py`
- AST check: `AUTHOR_VERIFY_AST_ISSUES: []` and `AST_BAD: []` (zero `float`, `complex`, `/`, `//`, `**`, `%`, non-stdlib imports).
- Output:
  - `Suite 1 & 2 PASS: 24 cases (sat=21, unsat=3)`
  - `Suite 3 PASS: 5 cases (incl. literal zero-assumption IRS solver on T=12 SAT & UNSAT)`
  - `ALL SUITES PASS`

## 4. Soundness Audit & Minor Non-Blocking Notes

- **NP membership (L19–21):** sound (polynomial bit-length even for binary `r_ρ, d_ρ`).
- **Claim 1 (L61–77):** sound (`q_t`, `p_s` monotonicity, boundaries, closed forms verified).
- **Claim 2 (L84–118):** sound (`(A1)`, `(A2)`, `(B1)`, `(B2)` exact equivalence, repeated literals supported, `|P_i|, |N_i| ≥ 1` preprocessing ensures non-empty intervals partitioning `{1..3m}`).
- **Claim 3 (L138–160):** sound (forward greedy sort on `L` and `R`; converse `3S ≥ |P_1| + 2|P_2| = 2S + |P_2|` forces `|P_1| = |P_2| = S`, full `M`, exact `I_p \ M` and `J_p \ M` placement, and both prefix inequalities via Claim 1). Strong NP-completeness holds since all integers `≤ T = 3S = 9m + 6n`.

### Minor Non-Blocking Polish Notes
1. `PROOF.md` L27: drop the first trivial NO-instance example (`[1,1]` and `[2,2]` on `T = 1` falls outside `{1..T}`; the second example, two pages with `[1,1]` on `T = 1`, is valid).
2. `PROOF.md` L11: write `σ` as a partial function (or `→ {1, ..., N} ∪ {⊥}`), matching L146 `"(leaving any unused slots unassigned)"`.

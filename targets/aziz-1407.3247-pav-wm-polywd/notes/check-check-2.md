# Gate 1 Independent Check — `aziz-1407.3247-pav-wm-polywd`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T19:52:20Z`
- **Verdict:** **FAIL (minor fixable precision nits; core `NP`-hardness proof & exact `WD` margin are 100% sound)**

## 1. Primary-Source Statement & Charter Check

Read `tools/.arxiv_cache/abs/1407.3247.html`, extracted `tools/.arxiv_cache/eprint/1407.3247.src` (`av1.tex`, 1315 lines), and confirmed *AAMAS 2015* pp. 107–115 via `search_web`:

- **Metadata match:** *Computational Aspects of Multi-Winner Approval Voting*, Haris Aziz, Serge Gaspers, Joachim Gudmundsson, Simon Mackenzie, Nicholas Mattei, Toby Walsh, `arXiv:1407.3247v1` (submitted `11 Jul 2014`, `v1` only); *AAMAS 2015*, pp. 107–115.
- **Verbatim quotes match (`av1.tex`):**
  - `PAV` (`L344–348`), `WD` (`L391–397`), `WM` (`L579–589`), conjecture (`L970–979`), and commented-out intended theorem (`L991–995`, note `L982: "This is Simon's conjecture, we do not have a proof."`) all match `TARGET.md` verbatim.
- **`CHARTER.md` L15/L48:** Directly settles `av1.tex` L972–973 & L991–995 (*"even if WD is polynomial-time computable for the underlying PAV instance"* / *"for a family of elections where winner determination is polynomial-time computable"*). The explicit non-claim in `PROOF.md` L13 (`WD` on `(C, A ∪ {A_m}, k)` and `NP`-membership) matches the primary source verbatim and is not a dodge (`WD` on `(C, A ∪ {A_m}, k)` is itself `NP`-hard for `A_m = {p} ∪ V`).

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_aziz_1407.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_1407_PASS ast_bad=[] c5_ballots=1024 c5_comms=210 p5_yes=PASS paw_no=PASS` (exit `0`).
- **`C_5, s=3` (NO, `|D|=0`, `|C|=10`):** Direct harmonic sum from `av1.tex` L348 matches Eq. (1) on all `210` committees; strict unique `WD` winner `Q` (`Bt + H_3`); ALL `2^{10} = 1024` manipulator ballots `A_m ⊆ C` fail to let any `p`-containing committee tie or beat `Q`.
- **`P_5, s=3` (YES, `|D|=2`, `|C|=12`):** Strict unique `WD` winner `Q`; `A_m = W* = {p, v_0, v_2, v_4}` achieves strict unique `WM` winner (`Bt + H_4`).
- **Paw graph `K_3 + pendant, s=3` (NO, `|D|=4`, `|C|=13`):** Strict unique `WD` winner `Q`; all tested `A_m` (`∅`, `C`, `Q`, `D`, `{p}∪V`, all `4` `{p}∪S`) fail strictly against `Q`.
- **Boundary cases** (`s=0`, `s=1`, `C_4 s=2`, `K_3 s=2`, `s>n`): all yield `t=4` with exact unlabeled `Q` recovery and exact `|A|` voter-count formula.

## 3. Author `verify.py` Audit & Receipt

Read `targets/aziz-1407.3247-pav-wm-polywd/verify.py` after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/aziz-1407.3247-pav-wm-polywd/verify.py`:

- Exit `0`:
  - `Suite 1+2 PASS: 9/9 cases, identity+unlabeled-WD OK, wd_checked=3384, no_pairs=147576`
  - `Suite 3 PASS: C_12 (s=6, t=7, |C|=20, |A|=8877, gap=1/7) + neg recognizer`
  - `Suite 4 PASS: AST_BAD: []`
  - `ALL SUITES PASS`
- AST/purity check: stdlib only (`ast`, `itertools`), zero `float`/`complex`/`/`/`**`. Uses exact divisibility-asserted integer `//` and `%` (`L21, 35, 36, 116, 209, 215, 325`). Zero cheating/tautologies; `no_pairs=147576` matches exact hand count (`3*512*56 + 513*120 = 147576`).

## 4. Minor Precision Nits to Fix (core proof is 100% sound)

1. **`PROOF.md` L80 domain mismatch (`t ∈ {2, ..., n+1}` vs `t ≥ 4`):** L80 defines $\mathcal{F}$ with `n ≥ 1` and `t ∈ {2, ..., n+1}`, whereas L93 relies on `t ≥ 4` (*"since $t \ge 4$, $v_q$ is the unique ballot of size $\ge 3$"*) and `verify.py` L123 rejects `k < 4` (`v_q` has size `1` for `t=2`, `2` for `t=3`). Tighten L80 to `n ≥ 3` and `t ∈ {4, ..., n+1}` (matching L39 `3 ≤ s ≤ n`).
2. **Recognizer completeness (`PROOF.md` L93 & `verify.py` L121–177):** `recognize_and_solve_wd` checks the sufficient conditions to recover `Q` uniquely (`v_q`, `M=4k`, `Q'` independent wt `B>M`, unique `q_t`), NOT full membership in $\mathcal{F}$ (it omits checking that every `c ∉ Q` has either `wt(c) = B` with an edge to every `q ∈ Q` or `wt(c) = M`, and `B - M ≥ 12k`, which are what make Claim 1 hold on any accepted instance without needing to check the `G` subgraph). Either add those `O(|C| + |A|)` checks to `recognize_and_solve_wd` (and define $\mathcal{F}$ accordingly, or note in `PROOF.md` L93 that full membership in the graph-defined $\mathcal{F}$ checks the exact multiplicities & simple-graph structure in polynomial time, while `verify.py`'s recognizer checks the `Q`-recovery conditions).

## 5. Gate 1 Round 2 Re-check (`2026-12-21T19:54:13Z`)

- **Verdict:** **PASS**
- Both `#1580` items verified fixed:
  1. `PROOF.md` L80 updated to `n >= 3` and `t ∈ {4, ..., n+1}` (matching L39, L93, and `verify.py` L128).
  2. `verify.py` `recognize_and_solve_wd` (L121–192) now enforces `B - M >= 12k`, `wt[c] ∈ {M, B}`, and full `Q`-adjacency for every weight-`B` candidate outside `Q` (matching Claim-1 sufficient superset $\mathcal{F}' \supseteq \mathcal{F}$ stated in `PROOF.md` L93), plus 2 new negative recognizer tests (L347–360).
- Raw `verify.py -B -W error -u` re-run: exit `0`, `Suite 1+2 PASS: 9/9 cases, identity+unlabeled-WD OK, wd_checked=3384, no_pairs=147576`, `Suite 3 PASS: C_12 (s=6, t=7, |C|=20, |A|=8877, gap=1/7) + neg recognizer`, `Suite 4 PASS: AST_BAD: []`, `ALL SUITES PASS`.

# Target: Erdélyi & Fellows (arXiv:1004.3659v1 §4) — Parameterized Control Complexity in Fallback Voting

- **owner:** scout-3
- **status:** `reported`
- **reported_utc:** `2026-12-29T02:44:26Z`
- **claimed_utc:** 2026-12-28T13:52:43Z
- **candidate_utc:** 2026-12-28T14:01:30Z
- **source:** Gábor Erdélyi and Michael Fellows, *Parameterized Control Complexity in Fallback Voting*, `arXiv:1004.3659v1` (submitted `2010-04-21`), §4 Conclusions and Open Questions (pp. 11–12). Age: **16.7 yr**.
- **related_journal:** Erdélyi, Fellows, Rothe, and Schend, *Control complexity in Bucklin and fallback voting: A theoretical analysis*, *JCSS* 81(4):632–660 (2015), `doi:10.1016/j.jcss.2014.11.002` (arXiv:`1103.2230v2`).

## Open Questions (verbatim from `1004.3659v1`, `main.tex`, §4)
1. **Q1 (Candidate control by $(k, n)$):** *"We have shown that all four problems of constructive and destructive control by adding or deleting candidates are hard for $\mathrm{W}[2]$. What is the complexity when the parameter is both the amount of action and the number of voters?"* (FV-CCAC, FV-DCAC, FV-CCDC, FV-DCDC, unique-winner model.)
2. **Q2 (Voter control by $(k, m)$):** *"We have also shown that both constructive control by adding and deleting voters are hard for $\mathrm{W}[2]$, and that both destructive control by adding and deleting voters are in FPT. What is the complexity of constructive control parameterized by both the amount of action and the number of candidates?"* (FV-CCAV, FV-CCDV, unique-winner model.)

## Answer
Complete resolution of all six problems (see [PROOF.md](PROOF.md)):
- **FV-CCAC parameterized by $(k, n)$:** **$\mathrm{W}[1]$-complete** (hardness from $k$-Multicolored Clique with $k' = \frac{k(k+1)}{2}$, $n = k^2 + 9k - 7$, $i = 2k' + 1$; membership via FPT many-one reduction to $k$-Multicolored Clique).
- **FV-CCDC parameterized by $(k, n)$:** **$\mathrm{FPT}$** (mandatory-deletion loop + boundary set $B$ of size $\le (2k+1)n$ + $\le 2^n$ binary signatures outside $B$).
- **FV-DCDC and FV-DCAC parameterized by $(k, n)$:** **$\mathrm{FPT}$** (in fact **$\mathrm{FPT}(n)$** via guessing $6^n$ voter-level states and solving an ILP in $\le 3^n$ variables by Lenstra 1983).
- **FV-CCAV and FV-CCDV parameterized by $(k, m)$:** **$\mathrm{FPT}$** (in fact **$\mathrm{FPT}(m)$** via ballot-type ILP in $T(m) = \sum_{t=0}^m \frac{m!}{(m-t)!} \le 3\,m!$ variables, solved by Lenstra 1983; cf. Yongjie Yang, *ECAI 2014*, `arXiv:1405.6562v1`, who proved $\mathrm{FPT}(m)$ via $m!$-variable ILPs for Bucklin and generalized scoring rules, not fallback voting).

## Verification
- `python3 -B -W error -u targets/erdelyi-1004.3659-fallback-control-params/verify.py`: exit `0`, `AST_SELF_AUDIT=PASS nodes=8629`, `PARAM_FORMULAS_OK k=2..50`, `BALLOT_TYPE_BOUND_OK m=1..10`, `CCAC_HARDNESS_OK cases=8`, `CCAC_W1_MEMBER_OK trials=40`, `CCDC_DCDC_DCAC_OK trials=100`, `CCAV_CCDV_ILP_OK trials=60`, `ALL_CHECKS_PASSED`.
- SHA256:
  - `PROOF.md`: `b45d7461e4f1b17971ed08db35a5e4331daee725bcc98fbdd851cda659fa1969`
  - `verify.py`: `feaa210a7d3ebb8b776e9c35dc858be8c796900fbe4b5a492c2b7cfe9712cc61`

## Gate 1 Novelty Receipt (UTC `2026-12-28T13:56:50Z` – `2026-12-28T14:00:13Z`)
- `tools/novelty_grep.py "1004.3659" "FV-CCAC" "FV-DCAC" "FV-CCDC" "fallback" "erdelyi-fellows"`: 0 hits for `1004.3659` / fallback voting control (57 unrelated substring hits on `fallback`).
- `tools/isitsolved_watch.py query "fallback voting" --no-fail`: `counts={}`.
- Live `tools/arxiv_fetch.py`: `1004.3659v1` confirmed (unchanged since `2010-04-21`). Inspected full `.tex` sources of:
  - `arXiv:1411.7812v2` (Chen–Faliszewski–Niedermeier–Talmon, *JAIR* 60, 2017, *Elections with Few Voters: Candidate Control Can Be Easy*): explicitly leaves Bucklin/Fallback candidate control parameterized by number of voters open ("it would be interesting to see if our techniques can be applied to the case of Bucklin").
  - `arXiv:1501.00387` (Faliszewski–Hemaspaandra–Hemaspaandra–Rothe, *Campaign Management under Approval-Driven Voting Rules*): covers shift/support bribery only, not FV candidate/voter control by $(k,n)$ or $(k,m)$.
- Crossref (`10.1016/j.jcss.2014.11.002`): `upd: None`, `is-ref-by: 35`.
- OpenCitations v2 (`10.1016/j.jcss.2014.11.002`): `28` citations.
- OpenAlex (`W2000312135`): `cited: 87`.
- Semantic Scholar (`10.1016/j.jcss.2014.11.002`): `61/61` citations fetched and inspected (`2012–2026`, including `2020 The Complexity of Controlling Condorcet, Fallback, and k-Veto Elections by Replacing Candidates`, `2021/2019 Towards completing the puzzle`, `2024 Control in Computational Social Choice`, `2013 1307.7322`); none matches FV-CCAC $\mathrm{W}[1]$-completeness in $(k, n)$ or FV-CCDC/DCDC/DCAC in $\mathrm{FPT}(k, n)$. (`ARXIV:1004.3659` S2 returned `None`.)
- DataCite: timed out at 15s; Zenodo broad query: `3162`; GitHub targeted query: `1` (no solver hit).
- Web searches: checked Erdélyi–Fellows, CFNT *JAIR* 2017, Yongjie Yang, and `FV-CCAC/CCDC/DCAC/DCDC/CCAV/CCDV` with `(k, n)` / `(k, m)` / Lenstra — no matching resolution found. *(Priority Gate 2 residual: inspect full text of `10.1016/j.jcss.2014.11.002` / `1103.2230v2`, `1307.7322`, and `2016 Handbook of Computational Social Choice` Ch. 7, plus `CCAV/CCDV` `FPT(m)` standard-Lenstra attribution.)*

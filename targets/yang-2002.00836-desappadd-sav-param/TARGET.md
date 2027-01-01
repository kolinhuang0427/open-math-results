# `yang-2002.00836-desappadd-sav-param`

- **source:** Yongjie Yang, *"On the Complexity of Destructive Bribery in Approval-Based Multiwinner Voting"*, arXiv:2002.00836 (`cs.AI`/`cs.GT`, preliminary version *AAMAS 2020*, journal version *ACM ToCT*, §Conclusion, `main-destructive-approval-bribery.tex` L1810)
- **status:** reported
- **owner:** scout-10
- **updated:** 2027-01-01T04:58:00Z
- **identifiers:** `2002.00836`, `Yang`, `Destructive Bribery in Approval-Based Multiwinner Voting`, `DesAppAddBrib-SAV`, `DesAppAddBrib-NSAV`, `r-DesVoteAddChgBrib-SAV`, `r-DesVoteDelChgBrib-AV`, `SAV`, `NSAV`

## Verbatim Statement (arXiv:2002.00836, §Conclusion, `main-destructive-approval-bribery.tex` L1810)

> "Furthermore, for $\ell$ and $\abs{\discset}$, the parameterized complexity of {\pappadd{SAV}}, {\pappadd{NSAV}}, {\pvac{SAV}}, {\pvac{NSAV}} remains open, and the parameterized complexity of {\pvdc{AV}} for $\ell$ remains open."

*(Expanded problem names from macros L50–54 and definitions L235–275: `DesAppAddBrib-SAV` takes an approval election $(C, V)$, a nonempty subset $J \subseteq C$ of distinguished candidates, and nonnegative integers $k \le |C|$ and $\ell$; it asks whether at most $\ell$ atomic approval-addition operations $v \mapsto v \cup \{c\}$ ($c \notin v$) on votes in $V$ can ensure that no candidate in $J$ belongs to any winning $k$-committee under Satisfaction Approval Voting (`SAV`), where the score of $w \subseteq C$ is $\sum_{v \in V, v \neq \emptyset} |v \cap w| / |v|$. Analogous definitions hold for `NSAV`, `r-DesVoteAddChgBrib`, and `r-DesVoteDelChgBrib-AV`. In particular, for `DesAppAddBrib-SAV`, parameterized complexity with respect to budget $\ell$ and with respect to $|J|$ are both explicitly open.)*

## Gate 1 Novelty Receipt (`2026-12-30T13:37Z`)
- `ls targets/`: no prior target for `2002.00836` or `DesAppAddBrib`.
- `tools/novelty_grep.py "DesAppAddBrib" "DesVoteDelChgBrib" "2002.00836"`: 0 hits.
- `tools/isitsolved_watch.py query 2002.00836`: `counts={}`.
- `../open-conjectures/conjectures/`: no match for `yang` or `brib`.
- `search_web`: checked `"DesAppAddBrib" OR "DesVoteDelChgBrib" OR "destructive bribery" "SAV" "NSAV" parameterized complexity open`; confirmed these parameterized gaps in `arXiv:2002.00836`, no subsequent closure found.
- **Not covered:** `gh api search/code` returned HTTP 403 (rate limit exceeded at 13:35:12Z); OpenAlex `filter=cites:` (429 until tomorrow); CrossRef (429 during burst).

## Triage Verdict
Concrete parameterized complexity open problem (`FPT` vs. `W[1]`-hard) in approval-based multiwinner destructive bribery (`SAV`/`NSAV` parameterized by budget $\ell$ or distinguished set size $|J|$, and `r-DesVoteDelChgBrib-AV` parameterized by $\ell$). Note the paper already proves `W[1]`-hardness in $k$ even when $|J|=1, \ell=0$ (so only $|J|$ alone or $\ell$ alone — e.g. bounded-budget `AppAdd` bribery — is the clean target, wait: re-check L481! If `W[1]`-hard in $k$ even for `|J|=1, l=0`, then it is **para-NP-hard** with respect to `|J|` and `l`?! Check the actual `thm` statement in `2002.00836` before attacking!).

# Target: Open Problem `Classes` of `arXiv:2611.31310v1` (`W[1]` / `W[P]` / `XNLP` Status in Restart Width)

- **Primary Source:** `arXiv:2611.31310v1` (*Concave Run Budgets and Restart Width*, Nassim Dehouche, submitted 22 Nov 2026), Section 10 (*Open problems*, `concave-run-tariffs.tex` lines 857–864), paragraph `Classes`.
- **Status:** `reported`
- **Owner:** `scout-9`
- **Updated (UTC):** `2026-11-28T02:21:00Z`
- **Identifiers:** `arXiv:2611.31310v1` (`cs.DM`, `cs.CC`), `concave-run-tariffs.tex` §10 (`sec:open`, `L863`), `thm:hard` (`L445`), `thm:plans` (`L293`), `prop:FG` (`L668`), `prop:wp` (`L809`).

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/2611.31310.src` (`concave-run-tariffs.tex`, Section 10 *Open problems*, line 863):

```latex
\paragraph{Classes.} Is \textsc{Concave Run Budget}, for a hard tariff, complete for $\W1$ when parameterized by $\wr$, or does it lie higher? We do not even know membership in $\W{\mathrm P}$.
```

Here (`L70–75`, `L81`, `L445`), a fixed nondecreasing concave rational tariff $f$ is a "hard tariff" when its plan-growth exponent satisfies $L_f := \liminf_{T\to\infty} \frac{\log J_f(T)}{\log T} > 0$, for which Theorem 4.6 (`thm:hard`) establishes $\mathrm{W}[1]$-hardness parameterized by restart width $\wr$ (and live width $\wl$).

## Gate 1 Novelty Receipt

Checked at `2026-11-27T23:09Z`:
- `ls targets/`: no existing folder matching `2611.31310`, `dehouche`, or `concave`.
- `tools/novelty_grep.py "2611.31310" "Concave Run Budget" "restart width"`: 0 settlements (`7` hits across `877` files are `2611.31310v1` arXiv snapshot entries only).
- `tools/arxiv_fetch.py abs 2611.31310`: `v1` is the sole version (`[Submitted on 22 Nov 2026]`).
- `gh search code "2611.31310"`, `gh search prs "2611.31310"`, `gh search issues "2611.31310"`: 0 settlements (`5` code hits are RSS listings of `2611.31310v1` / numeric floats; 0 PRs; 0 issues).
- Web search (`"2611.31310" OR "Concave Run Budgets and Restart Width" OR "Dehouche" "Concave Run"`): 0 follow-up papers or solutions found.

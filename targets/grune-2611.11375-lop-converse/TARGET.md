---
source: arXiv:2611.11375v1 [cs.CC, cs.DM, math.CO, math.OC] ("Linear Objective Problems: A Complexity Framework for Bilevel Optimization", Christoph Grüne, James B. Orlin, Lasse Wulf, submitted 8 Nov 2026)
section: Section 8 Conclusion (src/conclusion.tex L36-38) and Section 3.2.3 LOP-Completeness (src/framework.tex L639-677)
status: reported
owner: attack-2
created_utc: 2026-11-28T09:44:00Z
updated_utc: 2026-11-28T12:53:28Z
identifiers:
  - arXiv:2611.11375v1
---

# Target: Converse of Lemma `lem:LOP-complete-derived-NPS` for Unrestricted Non-Negative Integral Weights

## Exact Primary-Source Statement

From `src/conclusion.tex` (`Section 8 Conclusion`, L36–38):

> "A second question concerns the converse of `\Cref{lem:LOP-complete-derived-NPS}`: if a problem admits all non-negative integral weight functions, does `\NPS`-completeness of the derived problem imply `\LOP`-completeness? `\Cref{rem:converse-fails}` only rules this out for restricted weight classes."

Context from `src/framework.tex` (`L639–677`, `lem:LOP-complete-derived-NPS`, `rem:converse-fails`, and following paragraph):

> "**Lemma (`lem:LOP-complete-derived-NPS`):** If $\Lambda$ is $\LOP$-complete, then the $\NPS$ problem $\Pi$ derived from $\Lambda$ by `\Cref{lem:lop-to-nps}` is $\NPS$-complete."
>
> "The counterexample relies on restricting the admissible weight functions. We do not know whether the converse holds for $\LOP$ problems that admit all non-negative integral weight functions. However, restricting the weights is not harmful in itself: by `\Cref{lem:weight-monotonicity}`, completeness for a small weight class implies completeness for every larger one, and 1-LOP contains many complete problems (cf. `\Cref{tab:LOP-complete-compendium}`). What fails for $\Lambda_{pow}$ is that its weights separate all solutions, so every tight instance has a unique optimal solution."

Formal definitions verified directly from `src/framework.tex`:
- `def:NP-S` (`L36-45`): $\Pi = (\I, \U, \sol) \in \NPS$ via poly-time verifier $V(I, C) = 1 \iff C \in \sol(I)$.
- `def:lop-opt` / `def:LOP` (`L244-299`): $\Lambda = (\I, \U, \sol, w, t, \sigma)$ based on $\Pi_0 = (\I_0, \U, \sol_0) \in \NPS$ with $I = (I_0, w, t)$, $w: \U(I_0) \to \Z_{\ge 0}$, $t \in \Z$, $\sol_t(I) = \{S \in \sol_0(I_0) : w(S) \le t\}$ (for $\sigma = \min$), and $\sol_{opt}(I) = \arg\min_{S \in \sol_0(I_0)} w(S)$.
- `lem:lop-to-nps` (`L346-360`): the derived $\NPS$ problem $\Pi_\Lambda$ has instances $(I_0, w, t)$, universe $\U(I_0)$, and solution set $\sol_t(I_0, w, t)$.
- `def:tight` & `def:tight-se-reduction` (`L451-498`, `lem:tse-optimal` `L527-539`): $t$ is tight if $\sol_t(I) \neq \emptyset$ and $\sol_{t-1}(I) = \emptyset$ ($\sigma = \min$), yielding $\sol_t(I) = \sol_{opt}(I)$. A TSE reduction maps tight yes-instances to tight yes-instances and preserves $\{f_I(S) : S \in \sol_{opt}(I)\} = \{S' \cap \U'_{emb} : S' \in \sol'_{opt}(g(I))\}$.

## Gate 1 Novelty Receipt (`2026-11-28T09:42Z`)

- `targets/`: no existing `11375` / `grune` / `lop` directory.
- `tools/novelty_grep.py "Linear Objective Problems" "LOP-complete" "tight SE-reduction"`: only `watch/snapshots/arxiv/arxiv_submissions.{json,md}` indexing `2611.11375v1`.
- `.venv/bin/python tools/arxiv_fetch.py abs 2611.11375 --no-cache`: sole version `[v1] Sun, 8 Nov 2026 13:35:17 UTC`, subjects `cs.CC; cs.DM; math.CO; math.OC`, authors Christoph Grüne, James B. Orlin, Lasse Wulf.
- `gh search repos "2611.11375"` (`0`), `gh search code "2611.11375"` (daily arXiv feed JSON/XMLs only), Zenodo API `q=2611.11375` (`total: 0`), `/tmp/lluis_repos.txt` (`0`), `search_web` (only `arXiv:2611.11375` summary).

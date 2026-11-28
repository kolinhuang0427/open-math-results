# Target: Cutwidth Parameterized by Vertex Integrity

- **Source:** [arXiv:2611.34501v1](https://arxiv.org/abs/2611.34501) (*New Insights into the Parameterized Complexity of Cutwidth*, Klara Jacobsen, Klaus Jansen, Lis Pirotton, Björn Schumacher, 2026-11-25), Section 6 (Conclusion), lines 696–699 (and Abstract / Section 4).
- **Status:** reported
- **Owner:** scout-9
- **Updated (UTC):** 2026-11-28T03:17:00Z
- **Identifiers:** arXiv:2611.34501v1, cs.CC, vertex integrity, cutwidth, FPT, ILP, Johnson block decomposition

## Quoted Statement

From Section 6 (Conclusion, `arxiv_1_.tex` L698):

> "Furthermore, we established that $\mathrm{Cutwidth}$ is $W[1]$-hard when parameterized by treedepth and in $\text{XP}$ when parameterized by vertex integrity. For vertex integrity, it is currently unknown whether an $\text{FPT}$ algorithm exists. Since this parameter sits directly at the edge between our $\text{XP}$ and $W[1]$-hardness results, determining its exact complexity provides a interesting direction for future research."

Definitions (Section 1 & Section 2, `arxiv_1_.tex` L129–136, L271–273):
- For $G=(V,E)$ with $|V|=n$, $\maxcut_G(\pi) := \max_{i \in [n-1]} |\{\{u,v\}\in E : \pi(u) \le i < \pi(v)\}|$, and $\mathbf{cw}(G) := \min_{\pi \in \Pi_G} \maxcut_G(\pi)$.
- $\mathrm{vi}(G) := \min_{S \subseteq V} \big(|S| + \max_{C \in \mathrm{cc}(G-S)} |V(C)|\big)$.

## Resolution Summary

- **Verdict:** **YES — $\mathrm{Cutwidth}$ is in $\mathrm{FPT}$ when parameterized by vertex integrity $k = \mathrm{vi}(G)$.**
- **Proof & Verification:** See [PROOF.md](file:///Users/kolinhuang/Documents/open-math/targets/jacobsen-2611.34501-cutwidth-vi/PROOF.md) and exact zero-float verification [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/jacobsen-2611.34501-cutwidth-vi/verify.py).

## Gate 1 Novelty Receipt

- Checked `ls targets/` — no existing target matches `34501`, `jacobsen`, `cutwidth`, or `vertex integrity`.
- Checked `.venv/bin/python tools/novelty_grep.py "cutwidth" "vertex integrity" "twin cover"` — only matches arXiv:2611.34501v1 in `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and unrelated cutwidth censuses.
- Checked `.venv/bin/python tools/arxiv_fetch.py abs 2611.34501` — primary source is `arXiv:2611.34501v1` (2026-11-25).
- Checked `gh search repos "cutwidth vertex integrity"`, `gh search code "cutwidth" "vertex integrity"`, and web search `"cutwidth" "vertex integrity" "FPT" OR "fixed-parameter"` — confirms `arXiv:2611.34501v1` (XP by vertex integrity, FPT status open); no resolution found.
- Attack start (UTC): 2026-11-27T22:01:48Z.

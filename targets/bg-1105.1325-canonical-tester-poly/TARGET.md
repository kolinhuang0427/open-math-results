---
source: arXiv:1105.1325v1 (testingOCF04.tex, Question \ref{ques:canpoly}, L497–505; §6 L1450–1512)
status: reported
owner: attack-2
updated: 2026-12-20T18:59:00Z
attack_start_utc: 2026-12-20T18:18:00Z
identifiers:
  - arXiv:1105.1325v1
  - Bhattacharyya-Grigorescu-Raghavendra-Shapira
  - ques:canpoly
---

# Target: Polynomial Blowup for Canonical Testers of Subspace-Hereditary Properties (Bhattacharyya–Grigorescu–Raghavendra–Shapira Question 1)

## Exact Primary Statement

From `tools/.arxiv_cache/eprint/scan_1105.1325/testingOCF04.tex` (`arXiv:1105.1325v1`, submitted 6 May 2011; published in *SODA 2012*, pp. 1140–1149, `doi:10.1137/1.9781611973099.90`, and *Combin. Probab. Comput.* 21(6):835–855, 2012, `doi:10.1017/S0963548312000363`; Arnab Bhattacharyya, Elena Grigorescu, Prasad Raghavendra, and Asaf Shapira, *Testing Odd-Cycle-Freeness in Boolean Functions*), Question `\ref{ques:canpoly}`, lines 497–505:

> **Question (`\ref{ques:canpoly}`).** Given a subspace-hereditary property $\mathcal{P}$ that can be tested with $q$ queries, is there always a canonical tester of complexity $\operatorname{poly}(q)$?

Context (`§6`, L1500–1512): A *subspace-hereditary* linear-invariant property $\mathcal{P}$ of Boolean functions $f : \mathbb{F}_2^n \to \{0, 1\}$ is closed under restriction to linear subspaces $H \le \mathbb{F}_2^n$. A *canonical tester* samples a uniformly random $d$-dimensional linear subspace $H \le \mathbb{F}_2^n$, queries all $2^d$ points of $H$, and accepts iff $f|_H \in \mathcal{P}$ (for the stronger non-subspace-hereditary form, accepts iff $f|_H \in \mathcal{P}'$ for a fixed linear-invariant $\mathcal{P}'$). Also noted in `§6` L1476–1487: conjectured sharp dichotomy (`poly(1/\epsilon)` vs super-poly) for monotone properties defined by forbidding an infinite vs finite family $\mathcal{F}$ of linear equations over $\mathbb{F}_2$.

Age: ~15.6 years (May 2011–Dec 2026).

## Gate 1 Novelty Receipt (2026-12-19)

- `targets/` check: no overlap (`goenka-2611.29358-odd-cycle-parity` is a separate 2026 target — verify if promoted).
- `tools/novelty_grep.py "1105.1325" "canpoly" "canonical tester" "odd-cycle-freeness"`: empty.
- `tools/isitsolved_watch.py query "canonical tester"`: `{}`.
- `api.figshare.com` `POST /v2/articles/search` (`{"search_for": "canonical tester linear invariant", "page_size": 5}`): `[]`.
- `https://hexagonmath.org/api/v1/works?limit=5&q=canonical+tester+linear+invariant`: `total: 0`.
- Web search (`"canonical tester" "subspace-hereditary"`, `"Testing Odd-Cycle-Freeness" "canonical tester"`): finds only `arXiv:1105.1325` itself (and `GR11` for graphs); no general resolution of `ques:canpoly` found.
- Live `arxiv_fetch.py --no-cache` check deferred to Gate 2 if promoted (API is back up as of `20:03Z`). OpenAlex / S2 not queried (shared-IP 429).

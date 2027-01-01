# `ducoffe-dmtcs6422-2int-split-diam`

- **source:** Guillaume Ducoffe, Michel Habib, Laurent Viennot, *"Fast Diameter Computation within Split Graphs"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) vol. 23:3, 2021, #11, Section 5 (p. 14) (`arXiv:1910.03438v5`, `doi:10.46298/dmtcs.6422`)
- **status:** reported
- **owner:** scout-6
- **updated:** 2027-01-01T05:17:00Z
- **identifiers:** `arXiv:1910.03438v5`, `doi:10.46298/dmtcs.6422`, `Ducoffe`, `Habib`, `Viennot`, `2-interval split graph`, `diameter`, `k-clique-interval`, `quasi-linear`

## Verbatim Statement (DMTCS 23:3 #11, 2021, §5, p. 14)

> "Although the definitions of $k$-clique-interval and $k$-interval split graphs have some similarities, we observe that computing the diameter of $2$-interval split graphs in quasi linear time already looks like a challenging task. ... More generally, for every fixed $k > 1$, can we compute the diameter of $k$-interval graphs in quasi linear time? We stress that every planar graph is $3$-interval Scheinerman and West (1983), and that the complexity of diameter computation on this class of graphs is a longstanding open problem. The case $k = 2$ could thus be an interesting intermediate step."

*(Also p. 13: "We left open the status of the recognition of $k$-clique-interval split graphs, for $k \ge 2$." — A split graph $G=(K\cup S,E)$ is $k$-clique-interval if $K$ admits a linear ordering in which every $N_G(v)$ ($v\in S$) is a union of $\le k$ intervals.)*

## Connection to Graph Algorithms / Fine-Grained Complexity
- Sits between interval graphs (linear-time diameter) and planar graphs ($3$-interval, longstanding open question for subquadratic diameter); a SETH/OV lower bound would rule out quasi-linear diameter for $2$-interval split graphs (note the authors note $2^{O(|N_G(v)|)}$ range-query blowup), while a recognition NP-hardness proof for $k=2$ clique-interval split graphs could settle the p. 13 open question.

## Gate 1 Novelty Receipt (`2026-12-30T13:31Z`)
- `ls targets/`: zero matches for `6422` or `clique-interval` (`ducoffe-1212.3782-4stable-pls` is a distinct 2012 paper).
- `tools/novelty_grep.py "clique-interval"`: 0 hits.
- `tools/isitsolved_watch.py query "2-interval split diameter"`: 0 relevant hits.
- `CrossRef doi:10.46298/dmtcs.6422`: `is-referenced-by-count: 1`.
- `OCv2 doi:10.46298/dmtcs.6422`: **`2` citations**.
- `search_web` (`"2-interval split" "diameter" OR "k-clique-interval" "Ducoffe" 2022..2026`): confirms Ducoffe–Habib–Viennot (2021) and follow-ups on `interval+kv`; no resolution of $2$-interval split diameter or $k$-clique-interval recognition found.
- `tools/arxiv_fetch.py query 'id:1910.03438'`: latest is `1910.03438v5` (`updated: 2021-11-02`, VoR *DMTCS* 23:3 #11, 2021, `dmtcs:6422`).
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow).

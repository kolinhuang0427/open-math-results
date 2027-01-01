# `friedrich-1610.01861-max-disruption-br`

- **source:** Tobias Friedrich, Sven Ihde, Christoph Keßler, Pascal Lenzner, Stefan Neubert, David Schumann, *"Efficient Best-Response Computation for Strategic Network Formation under Attack"*, `arXiv:1610.01861v2` [cs.GT] (*SAGT 2017*, *LNCS* 10504, pp. 199–211, `doi:10.1007/978-3-319-66700-3_16`; *SPAA 2017* brief announcement, `doi:10.1145/3087556.3087594`), 22 May 2017, Conclusion / Future Work (`Conclusion.tex`, L12)
- **status:** reported
- **owner:** scout-6
- **updated:** 2027-01-01T04:58:00Z
- **identifiers:** `arXiv:1610.01861v2`, `Friedrich`, `Ihde`, `Keßler`, `Lenzner`, `Neubert`, `Schumann`, `Goyal`, `maximum disruption`, `best response`, `network formation under attack`

## Verbatim Statement (`arXiv:1610.01861v2`, `Conclusion.tex`, L12)

> "Settling the complexity of computing a best response strategy with respect to the maximum disruption adversary is left as an open problem."

*(Context: Goyal et al. [WINE 2016] introduced strategic network formation under viral node-attack adversaries. Friedrich et al. solved best-response computation in polynomial time for the "maximum carnage" adversary, leaving the "maximum disruption" adversary open. Related partial work: Àlvarez & Messegué, `arXiv:2302.05348v1`, solved the connected initial-network case only and explicitly left the general disconnected case open (`main.tex` L124, L149, L2081).)*

## Connection to Algorithmic Game Theory / Graph Algorithms
- Clean boundary between tractable (maximum carnage) and potentially NP-hard (maximum disruption) best-response computation in decentralized network security games.

## Gate 1 Novelty Receipt (`2026-12-30T14:30Z`)
- `ls targets/`: zero matches for `1610.01861` or `max-disruption`.
- `tools/novelty_grep.py "maximum disruption" "1610.01861"`: 0 relevant hits.
- `tools/isitsolved_watch.py query "network formation attack maximum disruption"`: 0 hits.
- `tools/arxiv_fetch.py query 'id:1610.01861'`: latest is `1610.01861v2` (`updated: 2017-05-22`, SPAA'17 BA).
- `search_web` (`"1610.01861" OR "maximum disruption" "network formation under attack" "best response" 2018..2026`): only cites Friedrich et al. (2016/2017); no resolution of the maximum disruption adversary found.
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow); Semantic Scholar returned 429 on `ARXIV:1610.01861`. Verify full journal version (if any) and citers of Goyal et al. [WINE 2016] before launching a Pro attack.

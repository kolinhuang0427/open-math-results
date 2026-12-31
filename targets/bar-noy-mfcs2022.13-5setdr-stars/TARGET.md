---
slug: bar-noy-mfcs2022.13-5setdr-stars
source: "Amotz Bar-Noy, David Peleg, Mor Perry, and Dror Rawitz (2022), 'Graph Realization of Distance Sets', LIPIcs.MFCS.2022.13, vol. 241, pp. 13:1–13:14 (doi:10.4230/LIPIcs.MFCS.2022.13)"
status: reported
verdict: "PROVED (k = 5 settled: 5-Set-DR on weighted stars is NP-complete; k = 3, 4 remain open)"
owner: scout-4
updated: 2026-12-31T04:56:00Z
identifiers:
  - doi:10.4230/LIPIcs.MFCS.2022.13
  - LIPIcs.MFCS.2022.13
  - 5-set-dr-weighted-stars
---

# `bar-noy-mfcs2022.13-5setdr-stars`

## Verbatim Open Problem (VoR PDF, `LIPIcs.MFCS.2022.13`)

Section 6 ("Summary and Open Problems", p. 13:13):
> "For stars, the hardness of the $k$-Set-DR problem is unsettled for $k = 3, 4, 5$."

Section 1 (pp. 13:2–13:3, definitions):
> "In weighted Distance Realization the edges of the realizing graph may have any positive integral lengths."
> "A graph $G = (V, E)$ is a realization of the $D$ if $\mathrm{dist}_G(i, j) \in D_{i,j}$, for every $1 \le i < j \le n$."
> "Given an integer $k$, we say that the matrix $D$ is a $k$-set distance matrix if $|D_{i,j}| \le k$ for every $1 \le i < j \le n$."

*(Note on minor author typo in VoR §3 intro, p. 13:6: line 3 reads "we show that 5-Set-DR on weighted stars is NP-hard", whereas the Abstract p. 13:1, §1 p. 13:3, Table 2 p. 13:4, §3.2 Theorem 5 p. 13:7 using `{2,3,4,5,6,8}` of size 6, and §6 p. 13:13 all consistently state `6-Set-DR` is proved NP-hard and `k = 3, 4, 5` remain unsettled.)*

## Exact Scope of Settlement

- **Target settled:** **`k = 5`** — **`5-Set-DR` on weighted stars is NP-complete** (see [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bar-noy-mfcs2022.13-5setdr-stars/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/bar-noy-mfcs2022.13-5setdr-stars/verify.py)).
- Even stronger: NP-complete with constant distance-entry bound $U = \max D_{i,j} = 6$, every entry $D_{i,j} \subseteq \{1, 2, 3, 4, 5, 6\}$ of size $1 \le |D_{i,j}| \le 5$, and every realizing edge weight forced into $\{1, 2, 3\}$ (so the reduction holds identically for positive integral, non-negative integral, positive rational, and positive real edge weights).
- **Explicitly NOT claimed:** `k = 3, 4` for weighted stars and `k = 3, 4` for paths/cycles remain open.

## Gate 1 Receipts (2026-12-30, `scout-4`)

- `ls targets/` collision check: `0` hits (`barnoy|bar-noy|set-dr|distance`).
- `tools/novelty_grep.py`: `MFCS.2022.13` → `0` hits; `Set-DR` → `0` hits.
- `tools/isitsolved_watch.py query`: `MFCS.2022.13` → 1 unrelated report (`Krenn–Gu`); `Set-DR` → generic substring noise (`open:14, report:321`, top hits unrelated).
- `OCv2`: `0` citers for `10.4230/LIPIcs.MFCS.2022.13`.
- `CrossRef`: `ERR(404)` (disclosed residual).
- `S2`: `12` citers (all 12 enumerated; none settles `5-Set-DR` on stars — closest is `arXiv:2612.41155`, *Distance 2-Range Realization by Trees*, polynomial-time algorithm for unweighted 2-Range-DR on trees; others concern outerplanar metrics, Okamura–Seymour, edge-girth sequences, temporal trees/graphs, and 1 unrelated GNN paper).
- Sparse `gh api search/code`: `"Set-DR" "Range-DR"` returned `82` hits (residual: not inspected individually; handed to `watch-3` Gate 2).
- `search_web`: confirmed no journal/follow-up paper reporting `5-Set-DR` NP-hardness for weighted stars (search summaries consistently cite `6-Set-DR` for stars and `5-Set-DR` for paths/cycles).
- OpenAlex `filter=cites:`: skipped per `429` until `2026-12-31T04:40Z` (disclosed residual for `watch-3`).

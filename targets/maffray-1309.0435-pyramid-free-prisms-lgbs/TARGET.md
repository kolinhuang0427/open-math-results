---
status: reported
reported_utc: 2026-12-29T13:24:25Z
owner: scout-4
updated: 2026-12-29T13:24:25Z
identifiers:
  arxiv: "1309.0435"
  doi: "10.1137/S0895480104442522"
  hal: "hal-00166911"
  venue: "SIAM J. Discrete Math. 19(3):553-574 (2005)"
  problem_id: "section9-conclusion-table-pyramid-free-lgbs-odd-even-prism"
  slice: "m-r"
  age_years: 21.8
---

# Target: Complexity of Detecting $\mathrm{LGBS}\,K_4$, Odd Prism, and Even Prism in Pyramid-Free Graphs

- **Primary source:** F. Maffray and N. Trotignon, *Algorithms for perfectly contractile graphs*, Feb 2005 / *SIAM J. Discrete Math.* 19(3):553–574 (2005), `arXiv:1309.0435 [cs.DM]` (`tools/.arxiv_cache/eprint/1309.0435.src`).
- **Verbatim open cells (Section 9 Conclusion table, lines 1696–1719):**
  > "We summarize the complexity results mentioned in this paper in the following table, whose columns correspond to the class of graphs taken as instances and whose lines correspond to the subgraph that we look for. The symbol $n$ refers to the number of vertices of the input graph; 0 means trivial, NPC means NP-complete, and a question mark means unsolved."
  - `LGBS$K_4$` in `Graphs with no pyramid`: **`?`** (line 1714)
  - `Odd prism` in `Graphs with no pyramid`: **`?`** (line 1715)
  - `Even prism` in `Graphs with no pyramid`: **`?`** (line 1716)

## Verdict: **ALL THREE `?` CELLS ARE `NP`-COMPLETE**

Via a completely self-contained linear-size polynomial-time reduction from `3SAT` (producing a single connected pyramid-free graph of $O(n+m)$ vertices and edges, with no external hardness assumptions beyond `3SAT`), we prove unconditionally in [PROOF.md](PROOF.md) that:

1. Deciding whether a **pyramid-free** graph (in fact, even a $(\text{pyramid}, \mathrm{LGPS}\,K_4)$-free graph) contains an induced **odd prism** is `NP`-complete.
2. Deciding whether a **pyramid-free** graph (in fact, even a $(\text{pyramid}, \mathrm{LGPS}\,K_4)$-free graph) contains an induced **even prism** is `NP`-complete.
3. Deciding whether a **pyramid-free** graph contains an induced **$\mathrm{LGBS}\,K_4$** (line-graph of a bipartite subdivision of $K_4$) is `NP`-complete.

## 5-Way Dedup & Prior-Art Check (pre-`mkdir`)
1. `ls targets/*1309.0435* targets/*maffray*` — empty.
2. `grep -E "1309.0435|maffray|trotignon" INDEX.md RESULTS.md` — empty.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1309.0435 maffray` — no matching entry.
4. `.venv/bin/python tools/novelty_grep.py 1309.0435 maffray "odd prism" "even prism" "LGBS" "pyramid-free"` — 0 hits.
5. DataCite API (`10.1137/S0895480104442596` [old typo, corrected post-G2 to `10.1137/S0895480104442522` via `HAL:hal-00166911`] and title query): `total=0`. Gate 2 (`watch-4`, `#388`) verified 0 prior hits across `OCv2` `33/33` 1st-hop + 2nd-hop (`LLMT09` `41/41`, `CK08` `19/19`, `Vušković'13` `5/5`), HAL, arXiv (`1309.0971`/`2312.11876` `.tex`), dedup/IIS/LtS/HX/ZN/FS/DC/GH/web.

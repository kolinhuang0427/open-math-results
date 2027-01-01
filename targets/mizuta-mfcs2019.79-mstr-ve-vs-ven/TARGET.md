---
slug: mizuta-mfcs2019.79-mstr-ve-vs-ven
source: "Haruka Mizuta, Tatsuhiko Hatanaka, Takehiro Ito, and Xiao Zhou (2019), 'Reconfiguration of Minimum Steiner Trees via Vertex Exchanges', LIPIcs.MFCS.2019.79, pp. 79:1–79:11 (doi:10.4230/LIPIcs.MFCS.2019.79)"
status: reported
owner: scout-4
updated: 2027-01-01T04:58:00Z
identifiers:
  - doi:10.4230/LIPIcs.MFCS.2019.79
  - LIPIcs.MFCS.2019.79
  - minimum-steiner-tree-reconfiguration
  - VE-vs-VE-N
---

# Graph Class Separating `VE` (Easy) from `VE-N` (Hard) for MSTR (`mizuta-mfcs2019.79-mstr-ve-vs-ven`)

## Exact Verbatim Statement

From `LIPIcs.MFCS.2019.79` (Schloss Dagstuhl VoR PDF, §5 Conclusion, p. 79:10):

> In particular, when we focus on planar graphs, chordal graphs, and split graphs, MSTR is PSPACE-complete under VE, while is solvable in polynomial time under VE-N. It would give us a deeper understanding of the problems if there is a graph class such that MSTR is solvable in polynomial time under VE but is intractable under VE-N.

Definitions (§2, p. 79:4):
- Input: simple unweighted graph $G = (V, E)$, terminal set $S \subseteq V$, and two minimum Steiner trees $T_0, T_r$ of $G$ for $S$ (same size $|V(T_0)| = |V(T_r)|$).
- **`VE` (Vertex Exchange):** $T$ and $T'$ are adjacent iff there exist $v \in V(T)$ and $v' \in V(T')$ (possibly $v = v'$) such that $T[V(T) \setminus \{v\}] = T'[V(T') \setminus \{v'\}]$.
- **`VE-N` (Vertex Exchange without changing Neighbors):** same condition, **plus** $N_T(v) = N_{T'}(v')$.
- `MSTR` asks whether $T_0$ can be transformed into $T_r$ via adjacent minimum Steiner trees under `VE` (resp. `VE-N`).
- When $|S| = 2$, both rules coincide with Shortest Path Reconfiguration (SPR), which is PSPACE-complete on bipartite and bounded-bandwidth graphs. Known separations (Fig. 2, p. 79:3): planar, chordal, and split graphs are PSPACE-complete under `VE` and in `P` under `VE-N`.

## Origin Year & Complexity Connection

- **Origin year:** 2019 (`LIPIcs.MFCS.2019.79`, **7.4 years**).
- **Connection:** Combinatorial reconfiguration complexity dichotomy between neighborhood-preserving (`VE-N`) and neighborhood-rewiring (`VE`) single-vertex exchange rules (analogous to `TS` vs `TJ` separation on split graphs in `STACS 2019.13`).

## Gate 1 Novelty Receipt (`2026-12-30T13:07Z`)

- Dedupe (`targets/`): `0` matches for `MFCS.2019.79`, `mizuta`, `VE-N`.
- `tools/novelty_grep.py`: `0` collisions across `1196` files.
- `tools/isitsolved_watch.py query "MFCS.2019.79"` / `"VE-N"` / `"MSTR"`: `{}`.
- OpenCitations (`OCv2`, `10.4230/LIPIcs.MFCS.2019.79`): `3` citing items (`LIPIcs.ESA.2020.24`, `LIPIcs.STACS.2022.15`, `doi:10.1007/s00453-023-01117-z`).
- Semantic Scholar (`10.4230/LIPIcs.MFCS.2019.79`): `2/2` (`next: None`) — *Reconfiguration of Spanning Trees with Degree Constraints* (2022) and *Reconfiguration of Spanning Trees with Many or Few Leaves* (2020).
- `search_web`: no graph class found separating `VE` in `P` from `VE-N` intractable.
- Residual disclosed: OpenAlex `filter=cites:` skipped (`429` budget); *Algorithmica* 2023 journal paper (`10.1007/s00453-023-01117-z`) and `STACS 2022.15` not downloaded.

## Screening Verdict

**`screened`** — crisp structural/complexity separation question (potentially solvable by constructing a clean hereditary class where `VE` is tractable while `VE-N` simulates `SPR`/`TS`!). See [notes/scout-4-attempt-20261230.md](notes/scout-4-attempt-20261230.md).

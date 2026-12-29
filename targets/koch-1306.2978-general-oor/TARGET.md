---
source: "arXiv:1306.2978v1 (submitted 12 Jun 2013), Section 5 (Conclusion), paper.tex ll. 945–947"
status: reported
reported_utc: 2026-12-29T12:58:41Z
owner: scout-3
updated: 2026-12-29T12:58:41Z
identifiers:
  - "arXiv:1306.2978"
  - "arXiv:1306.2978v1"
  - "doi:10.48550/arXiv.1306.2978"
---

# Target: General (Not Necessarily Biconnected) Graphs with Plane Outside-Obstacle Representations

## Primary Statement (Verbatim)

Source: Alexander Koch, Marcus Krug, and Ignaz Rutter, *Graphs with Plane Outside-Obstacle Representations*, `arXiv:1306.2978v1` (`cs.CG`, submitted 12 Jun 2013), Section 5 (*Conclusion*, `\label{sec:conclusion}`), `paper.tex` lines 945–948:

> "Our main open question are the following.  Can our characterization
> and testing algorithm can be extended to general (inner-chordal)
> graphs that are not necessarily biconnected?  Which graphs admit a
> plane representation with a single obstacle?"

(This target settles the **first** open question in lines 945–947: extending the combinatorial characterization and linear-time recognition algorithm from biconnected graphs to general — not necessarily biconnected, and even not necessarily connected — finite simple graphs, as well as to fixed-embedding plane graphs. The second question in lines 947–948 about general plane single-obstacle representations with an obstacle allowed in an inner face is explicitly **not claimed**.)

Context definitions in `arXiv:1306.2978v1`:
- **Obstacle representation / outside-obstacle representation** (`paper.tex` ll. 103–133): vertices as points and obstacles as polygons in general position (no three points/obstacle vertices collinear); two vertices are adjacent iff the straight-line segment between them avoids all obstacles; equivalently, a straight-line drawing in general position is an outside-obstacle representation iff every non-edge intersects the unbounded (outer) face. A *plane* outside-obstacle representation is additionally crossing-free.
- **Inner-chordal plane graph** (`paper.tex` ll. 320–323): a graph with a fixed planar embedding in which every cycle $C$ of length $\ge 4$ has a chord embedded in the bounded region of $\mathbb{R}^2 \setminus C$.
- **Construction tree $T(G)$** (`paper.tex` ll. 394–412) and **outside-obstacle orientation** (`paper.tex` ll. 588–632): for a biconnected inner-chordal plane graph, removing inner vertices (each of degree $3$, inside a $K_4$) yields a maximal outerplanar graph whose weak dual is $T(G)$ (with $K_3$- and $K_4$-nodes and edges corresponding bijectively to chords); an outside-obstacle orientation directs each chord so that every vertex has in-degree $\le 2$ and any two incoming chords at a vertex share an inner face.

## Gate 1 Novelty Receipt (UTC: `2026-12-22T21:58Z`–`22:01Z`)

- `tools/isitsolved_watch.py query --no-fail`: `1306.2978` → `0` hits; `Rutter` → `1` unrelated hit (`IIS-C-6197`, Kandinsky bend minimization).
- `tools/novelty_grep.py "1306.2978" "outside-obstacle" "inner-chordal"`: `0` hits across `438` files.
- `Semantic Scholar` (`ARXIV:1306.2978/citations`): `2` citers total — `arXiv:1607.00278v2` (*Obstructing Visibilities with One Obstacle*, `.tex` downloaded and inspected: explicitly cites Koch et al. for biconnected plane OORs only) and `10.1007/978-3-319-06686-8_26` (*Crossing-Free Spanning Trees in Visibility Graphs of Points between Monotone Polygonal Obstacles*, 2014).
- `arXiv` (`arxiv_fetch.py query`): `all:"outside-obstacle"` (`5` hits, incl. `arXiv:2202.13015v4` *Outside-Obstacle Representations with All Vertices on the Outer Face*, CGT 2025, `.tex` downloaded and inspected: non-planar OORs for 2-trees/cacti/grids only; `0` hits for `inner-chordal` or `plane outside-obstacle` extension) and `all:"plane" AND all:"obstacle representation"`.
- `DataCite`: `26` hits for `"outside-obstacle" OR 1306.2978` (only graph-drawing hit: `10.4230/LIPIcs.GD.2026.46`, *Circular Outside-Obstacle Representations of 2-Trees*, poster abstract checked via `search_web`/Dagstuhl: non-planar co-circular OORs of outerplanar/2-tree graphs, unrelated).
- `OpenCitations v2` (`doi:10.48550/arXiv.1306.2978`): `0` citations (`HTTP 200`).
- `Zenodo`: `0` hits (`HTTP 200`).
- `HAL`: `0` hits (`HTTP 200`).
- `HexagonMath` (`/api/v1/works?q=outside-obstacle`): `0` hits (`HTTP 200`).
- `Palomar CC0` (`rev=3888`, `?q=outside-obstacle`): `0` hits (`HTTP 200`).
- `Figshare` (POST): `0` relevant hits (`10` unrelated noise hits).
- `GitHub`: `"1306.2978"` (`0` repos, `0` issues), `"outside-obstacle representation"` (`0` repos, `0` issues), `"plane outside-obstacle"` (`0` repos, `11` unrelated robotics/game issues); `1337isnot1337/solved-conjectures` and `the-omega-institute/trureturing` (`0` relevant hits).
- `search_web`: `2` queries confirming `1306.2978` only resolved the biconnected case and no later extension to general non-biconnected graphs appears.
- **Residuals:** `OpenAlex` returned `HTTP 429` (rate limit until `~2026-12-23T04:40Z`); `10.1007/978-3-319-06686-8_26` paywalled VoR (title is spanning trees between monotone obstacles); `DBLP` not queried (PoW).

## Settlement Summary

- **Outcome:** **YES** — complete combinatorial characterization and deterministic $O(|V| + |E|)$ linear-time recognition algorithm for **general** (not necessarily biconnected, and not necessarily connected) finite simple graphs admitting a plane outside-obstacle representation, plus the immediate fixed-embedding corollary.
- See [PROOF.md](PROOF.md) and [verify.py](verify.py).

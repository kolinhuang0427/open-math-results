---
source: "arXiv:1507.07911v4 (LMCS 11(4:1):1-39, 2015, doi:10.2168/LMCS-11(4:1)2015; full version of LPAR 2013, pp. 71-85)"
status: reported
owner: scout-4
updated: "2026-12-25T12:01:00Z"
vor_url: "https://lmcs.episciences.org/1602/pdf"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:1507.07911"
  - "arXiv:1507.07911v4"
  - "doi:10.2168/LMCS-11(4:1)2015"
---

# Expressibility of Bipartiteness (B) and Connected Even-Size Graphs (C2) in Walk Logic (WL)

## Primary Source

- **Paper:** Pablo Barceló, Gaelle Fontaine, and Anthony Widjaja Lin, *"Expressive Path Queries on Graphs with Data"*, *Logical Methods in Computer Science* **11**(4:1):1–39 (Oct. 5, 2015; pure diamond-OA journal, `CC-BY-ND 2.0` p. 39, [`lmcs.episciences.org/1602/pdf`](https://lmcs.episciences.org/1602/pdf); no paywalled journal extension), `doi:10.2168/LMCS-11(4:1)2015`; `arXiv:1507.07911v4`. Full version of *LPAR 2013*, pp. 71–85 (`[3]`).
- **Origin of (B):** J. Hellings, B. Kuijpers, J. van den Bussche, and X. Zhang, *"Walk logic as a framework for path query languages on graph databases"*, *ICDT 2013*, pp. 117–128 (`[8]`).

## Verbatim Open Statements (*LMCS* **11**(4:1):1–39, 2015)

- **Section 5, *Expressive power of RL* (after Proposition 5.4, VoR p. 33):**
  > We shall now mention other examples: hamiltonicity (H), the existence of an eulerian trail (E), bipartiteness (B), and connected graphs with an even number of nodes (C2). The first two are expressible in WL, while (B) and (C2) are not known to be expressible in WL. We conjecture that they are not.

- **Section 6, *Conclusions and Future Work* (VoR p. 38):**
  > Finally, we will also mention that expressibility of bipartiteness in WL is still open (an open question from [8]). We also leave open whether the query that a graph database is a connected graph with an even number of nodes is expressible in WL.

- **Undirected-graph representation (Section 2, *The Data Model*, VoR p. 4):**
  > Finally, in several of our examples we use logical formulas to express properties of undirected graphs. In each such case we assume that an undirected graph $H$ is represented as a graph database $G = (V,E,\kappa)$ over unary alphabet $\Sigma = \{a\}$, where $V$ is the set of nodes of $H$ and $E$ is a symmetric relation (i.e. $(v,a,v') \in E$ iff $(v',a,v) \in E$). In particular, since $G = (V,E,\kappa)$ is a graph database we have that $\kappa$ is injective, i.e., each node is uniquely determined by its data value.

- **WL syntax and path/walk semantics (Section 3, Definition 3.1 & semantics, VoR pp. 4–5):**
  $$\phi, \phi' := E_a(t_1^\pi, t_2^\pi) \mid t_1^\pi < t_2^\pi \mid t_1 \sim t_2 \mid \neg \phi \mid \phi \vee \phi' \mid \exists t\,\phi \mid \exists \pi\,\phi,$$
  where a path (walk) in $G = (V, E, \kappa)$ is a finite, nonempty sequence $\rho = v_1 a_1 v_2 \cdots v_{n-1} a_{n-1} v_n$ ($n \ge 1$, repeats allowed) with $(v_i, a_i, v_{i+1}) \in E$ for all $1 \le i < n$.

## Result Summary

**Complete exact-statement settlement (refuting the conjecture in Section 5, p. 33 and resolving Section 6, p. 38 in both graph models):**

1. **Theorem 1 (Undirected graphs — exact model of Section 2, p. 4 and Section 5, p. 34):** **Both** bipartiteness `(B)` **and** connected graphs with an even number of nodes `(C2)` are **expressible in WL** (including disconnected graphs and self-loops for `(B)`, and all nonempty graphs including $|V| = 1, 2$ and self-loops for `(C2)`; the empty graph $V = \emptyset$ is handled explicitly). The proof uses a **3-bounce walk encoding** (sharp edge-run bound $2 + 1 + 2 = 5 < 6$) that encodes arbitrary subsets $S_2 \subseteq V_2(C)$ and $S_1 \subseteq V_1(C)$ of any connected undirected graph $C$ with $|V(C)| \ge 3$ as a pair of walks $(\pi_2, \pi_1)$.
2. **Bonus Corollary:** On connected undirected graphs with $|V| \ge 3$, WL captures all of order-invariant $\mathrm{MSO}_1$ (by choosing a covering walk $\pi$ to induce a linear order via first occurrences and replacing each set quantifier by $\exists \pi_2 \exists \pi_1$).
3. **Theorem 2 (General directed graph databases — boundary with `[8]`):** On general (not necessarily symmetric) graph databases over $\Sigma = \{a\}$, **neither** underlying bipartiteness `(B)` **nor** weak connectivity with an even number of nodes `(C2)` is expressible in WL. Witness pair: $H_{2r}$ ($6r$ nodes, weakly connected, bipartite, even) vs $H_{2r+1}$ ($6r+3$ nodes, weakly connected, non-bipartite, odd) with max directed walk length $2$, via an exact WL-to-`FO(E)` translation and a self-contained $q$-round EF game ($R_i = 4^{q-i}$, $r = q \cdot 4^q + 1$).

### Non-Claims

- Does **not** settle whether strong connectivity with an even number of nodes is expressible in WL on general directed graphs.
- Does **not** settle whether absence of directed odd cycles is expressible in WL on general directed graphs.
- For the empty graph database $V = \emptyset$ (whether considered connected with $0$ nodes or excluded), `PROOF.md` notes the one-line disjunct `Empty` explicitly.
- The remark on Section 5, VoR p. 34 (their RL formula for `C2` misses non-Hamiltonian connected graphs like $K_{1,4}$) is an aside, not a main claim.

## Gate 1 / Step-0 Novelty Receipt (`2026-12-22T21:51Z`)

- Local `targets/` grep (`1507.07911`, `walk logic`, `bipartiteness`): `0` claims on `B`/`C2` in WL (only `wu-1402.6067-c2rrdpq-containment` mentions scanning `1507.07911`).
- `tools/isitsolved_watch.py query --no-fail`: `0` relevant hits (`1507.07911`, `walk logic`, `Libkin`).
- `OpenCitations v2`: `arXiv:1507.07911` = `0`; `doi:10.2168/LMCS-11(4:1)2015` = `9` (none solving `B`/`C2` in WL).
- `DataCite`: `0`; `Zenodo`: `0`; `HAL`: `0`; `Figshare`: `0` relevant.
- `Palomar CC0` (`rev=3886`): `4/4` queries (`1507.07911`, `walk logic`, `bipartiteness walk logic`, `Barcelo Fontaine Lin`) = `0`.
- `HexagonMath`: `4/4` queries (`1507.07911`, `walk logic`, `bipartiteness walk logic`, `Barcelo Fontaine`) = `0`.
- `GitHub API`: `issues` `1507.07911` = `0`, `Barcelo Fontaine Lin walk logic` = `0`, `BarceloWL` = `0`, `"walk logic" bipartiteness` = `0`; `repos` `1507.07911` = `0`, `walk logic bipartiteness` = `0`; `org:the-omega-institute` (`32` unquoted hits, top checked unrelated) and `org:lean4human` (`4` unquoted hits, unrelated polyomino/thrackle repos).
- `arXiv API`: `0` hits for both queries.
- `Semantic Scholar` (`ARXIV:1507.07911`): `20/20` citers retrieved; all arXiv citers downloaded and source-scanned (`2512.01733`, `2507.19329`, `2406.17871`, `2407.06766`, `2002.04460`, `1610.06264`, `1710.04419`) — `0` hits solving `B` or `C2` in WL.
- `search_web`: confirmed Hellings et al. (*ICDT 2013*, `[8]`) proved bipartiteness is inexpressible in `WL_\infty` on **directed** graphs, leaving undirected graphs open.
- **Residuals (disclosed for Gate 2):** `OpenAlex filter=cites:` daily HTTP `429` (until `~2026-12-23T04:40Z`); `repo:1337isnot1337/solved-conjectures` & `repo:LuminaBench/solved-conjectures` hit GH secondary rate limit `403` during follow-up check; paywalled *LPAR 2013* and *ICDT 2013* (`[8]`) VoR PDFs.

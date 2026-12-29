---
source: "arXiv:cs/9911004v1 (ECCC TR99-047, published 1999-11-10; related journal version TCS 289(1):829-843, doi:10.1016/S0304-3975(01)00179-7)"
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-2
updated: 2026-12-22T19:54:34Z
identifiers: ["cs/9911004", "cs/9911004v1", "ECCC-TR99-047", "10.1016/S0304-3975(01)00179-7", "10.1007/3-540-45579-5_12", "open:geven", "Slany"]
---

# Slany (1999) — Open Problem `open:geven` on Parity Characterization of `G_{Avoid-Ramsey}`

## Primary Source & Exact Statement

- **Paper:** Wolfgang Slany, *Graph Ramsey games*, `arXiv:cs/9911004v1` (1999-11-10, 27.1 yrs old; `Comments: 47 pages; To actually play small but nontrivial game instances, go to http://www.dbai.tuwien.ac.at/proj/ramsey/`).
- **Source file:** `dbai-tr-99-34.tex` (§8, Open Problem 2) inside `tools/.arxiv_cache/eprint/cs_9911004.src`.
- **Macro:** L241 `\newcommand{\gramsey}{\mbox{$G_{\mbox{\rm {\scriptsize Avoid-Ramsey}}}$}}`.
- **Definition `def:precolarr` (`dbai-tr-99-34.tex` L620–L626):**
```latex
\begin{defn}{$(G,E^r,E^g)\rightarrow A$:}\label{def:precolarr}
A\/ {\em partly} edge-colored graph $(G,E^r,E^g)$, where some edges
$E^r$ of $G$ are precolored in red and some other edges $E^g$ of $G$
are precolored in green, arrows a graph $A$ if every\/ {\em
complete} edge-coloring of $(G,E^r,E^g)$ with colors red and green
contains a monochromatic subgraph isomorphic to $A$.
\end{defn}
```
- **Definition `def:gramsey` (`dbai-tr-99-34.tex` L679–L689):**
```latex
\begin{defn}\label{def:gramsey} \ The graph Ramsey\/ {\em avoidance} game 
\gramsey$(G,A,E^r,E^g)$ is played on a graph $G=(V,E)$, another graph
$A$, and two nonintersecting sets $E^r \cup E^g \subseteq E$ that
contain edges initially colored in red and green, respectively. Two
players, Red and Green, take turns in selecting at each move one
so-far uncolored edge from $E$ and color it in red for player Red
respectively in green for player Green. However, both players are
forbidden to choose an edge such that $A$ becomes isomorphic to a
subgraph of the red or the green part of $G$. It is Red's turn. The
first player unable to move loses.
\end{defn}
```
- **Target Open Problem (`open:geven`, `dbai-tr-99-34.tex` L2336–L2352):**
```latex
\begin{open}\label{open:geven}
Consider\/ \gramsey$(G,A,E^r,E^g)$, where
\begin{eqnarray*}
c & \de & \min_{\scriptsize \makebox[14ex]{$\begin{array}{c}(r,g)\in \N^2\\r=g \mbox{~~or~~} 
r=g+1\\ r+g\leq {|E(G)|-|E^r|-|E^g|}\end{array}$}}\{r+g \: | \: (G,E^r,E^g)^{(r,g)}\rightarrow A\}\;,
\end{eqnarray*}
and where $(G,E^r,E^g)^{(r,g)}$ denotes an $(r,g)$
edge-red-green-coloring of the uncolored edges of the precolored graph
$(G,E^r,E^g)$.  Is it always true that the first player has a winning
strategy in this game iff $c$ is even?
\end{open}

\noindent It is, however, rather unlikely that Open
Problem~\ref{open:geven} has a positive answer since together with
Theorem~\ref{theo:piptc} and Theorem~\ref{theo:gramsey}, this would
imply that \pspace = \pipt\ and that the polynomial hierarchy
collapses to its second level, which would be very surprising.
```

## Settlement Summary

**NO — DISPROVED** by explicit finite counterexamples (see `COUNTEREXAMPLE.md` and `verify.py`):
1. **Minimal uncolored connected counterexample (`E^r = E^g = \emptyset`):** $G = \text{paw}$ (`4` vertices, `4` edges), $A = P_3$: $c = 4$ (even), yet Green (second player) wins on Turn 3 against every opening move of Red.
2. **Uncolored $3$-connected, bipartite, $3$-regular counterexample with strict $c < |E(G)|$:** $G = K_{3,3}$ (`6` vertices, `9` edges), $A = P_4$: $c = 8$ (even, $< 9$), yet Green (second player) wins.
3. **Precolored clique-forbidden counterexample ($A = K_3$, opposite parity direction):** $G = H_6$ (`6` vertices, `8` edges), $E^r = \{(0,1)\}$, $E^g = \{(1,3),(2,3),(0,4),(2,4)\}$, $U = \{(1,2),(0,2),(2,5)\}$: $c = 3$ (odd), yet Red (first player) wins on Move 1 (Green has no legal reply on Turn 2).

All three instances also refute the literal `def:precolarr` complete-extension reading ($c_{\text{lit}} = 0$, even, while Green wins Instances 1 and 2). **Explicit non-claim:** `open:even` (L2320–L2324, for $(K_k, K_n, \emptyset, \emptyset)$ with $k = R(n,n)$) and all `PSPACE`-completeness conjectures (L2365–L2431) are **not** claimed here.

## Gate 1 Novelty Receipt (`2026-12-22T19:53Z–19:54Z`)

- `targets/` collision check: `NONE` (no `9911004`/`slany`/avoid-ramsey-parity target).
- `tools/novelty_grep.py "9911004" "Slany" "Avoid-Ramsey" "open:geven"`: `0 lines across 0/428 files`.
- `tools/isitsolved_watch.py query`: `9911004` (`counts={}`), `Slany` (`counts={}`), `Graph Ramsey games` (`2` unrelated reports: `R(k,k) <= floor(3.115^k)`), `Sim-like` (`outclaim` `IIS-C-5566` unrelated: Buss–Johannsen resolution).
- `arXiv` (`au:Slany AND Ramsey`): only `cs/9911004v1` and `cs/0110049v1` (*A Symmetric Strategy in Graph Avoidance Games*, Harary–Slany–Verbitsky; `.src` scanned — no mention of `open:geven` or parity `c`).
- `Semantic Scholar`:
  - `arXiv:cs/9911004`: `14` citations; scanned all `5` arXiv citers (`2204.07971`, `2001.10116`, `2001.06735`, `2001.04024`, `1607.02945`) in `.src` — none address `open:geven` (`1607.02945` studies transitive avoidance games and the `plus` variant).
  - `DOI:10.1016/S0304-3975(01)00179-7` (TCS 2002): `7` citations; scanned `2209.11698` in `.src` — complexity of avoidance games only.
  - `DOI:10.1007/3-540-45579-5_12` (CG 2000): `13` citations; scanned `2411.10093`, `2408.01479` in `.src` — complexity/achievement games only.
- `OpenCitations v2` (`10.1016/s0304-3975(01)00179-7`): `2` citations (`10.1145/3397478` Rahman 2020 Unordered CNF Games; `10.1007/s00493-023-00026-7` Rahman 2023 6-Uniform Maker-Breaker).
- `GitHub`: `issues?q=9911004` (`8` unrelated hashes/PRs), `issues?q=Slany+Ramsey+avoidance` (`0`), `issues?q=open:geven` (`0`), `issues?q=ECCC-TR99-047` (`1` unrelated `j15marti/pnp#3`).
- `DataCite`: `4` results (`cs/9911004`, `cs/0110049`, and `2` unrelated Zenodo overlap records).
- `Zenodo`: `"9911004"` (`1` unrelated overlap record).
- `HAL`: `"Slany" "Ramsey"` (`0`).
- `search_web`: no counterexample or settlement of `open:geven` located.
- **Residuals / not covered:** `OpenAlex` unauthenticated daily quota exhausted (`429`); paywalled full texts of `TCS 2002` (`10.1016/S0304-3975(01)00179-7`), `CG 2000` (`10.1007/3-540-45579-5_12`), *More Games of No Chance* (2011), and non-arXiv citing theses/articles (e.g. `Draw Thresholds in Ramsey Two-Player Games` CorpusId `281516070`); `GH issues` `is always true that the first player Ramsey` returned `54` generic matches (not individually read).

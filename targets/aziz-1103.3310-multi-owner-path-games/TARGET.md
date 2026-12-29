---
source: arXiv:1103.3310v2 (COOPMAS 2011; no Journal-ref on arXiv abs)
authors: Haris Aziz, Troels Bjerre Sørensen
title: Path coalitional games
status: reported
reported_utc: 2026-12-29T06:50:27Z
owner: scout-5
updated: 2026-12-21T20:52:00Z
identifiers:
  - arXiv:1103.3310v2
  - submitted: 2011-03-16 (v1), revised 2011-04-27 (v2)
  - age_years: 15.8
  - comments: "15 pages; To be presented at The Second Workshop on Cooperative Games in Multiagent Systems (COOPMAS 2011)"
  - journal_ref: ""
---

# Target: Multi-Owner Extension of Path Coalitional Games (`arXiv:1103.3310v2`, `intercept.tex` L677)

## Primary Source Metadata

- **arXiv ID:** `arXiv:1103.3310v2` (`https://arxiv.org/abs/1103.3310v2`)
- **Submitted / Revised:** v1 `2011-03-16`, v2 `2011-04-27` (15.8 years old as of Dec 2026)
- **Authors:** Haris Aziz, Troels Bjerre Sørensen
- **Comments (arXiv abs):** `15 pages; To be presented at The Second Workshop on Cooperative Games in Multiagent Systems (COOPMAS 2011)`
- **Journal-ref (arXiv abs):** *(empty)*

## Verbatim Statement (`intercept.tex`, Section 5 "Conclusion", L677)

> For all variants of path coalitional games, we assumed that each edge/vertex is owned by a separate player. It will be interesting to see if our positive results can be extended to the more general scenario where a single player may own more than one edge or vertex.

### Relevant Verbatim Definitions (`intercept.tex`)

- **L139–146 (`\begin{definition}[Path coalitional games]`):**
> For an unweighted directed/undirected graph, $G=(V\cup\{s,t\},E)$,
> - the corresponding \emph{Edge Path Coalitional Game (EPCG)} is a simple coalitional game $(N,v)$ such that $N=E$ and for a $S\subseteq N$, $v(S)=1$ if and only if $S$ admits an $s$-$t$ path.
> - the corresponding \emph{Vertex Path Coalitional Game (VPCG)} is a simple coalitional game $(N,v)$ such that $N=V$ and for a $S\subseteq N$, $v(S)=1$ if and only if $S$ admits an $s$-$t$ path.

- **L149–152 (`\begin{definition}[Dual of a game]`):**
> For a game $G=(N,v)$, the corresponding \emph{dual} game $G^D=(N,v^D)$ can be defined in the following way: $v^D(S)=v(N)-v(N\setminus S)$ for all $S\subseteq N$.

- **L212–229 (`\begin{definition}[Least core]` and Eq. `\ref{LC-LP}`):**
> For $\epsilon>0$, a payoff vector $x$ is in the \emph{$\epsilon$-core} if for all $S\subseteq N$, $e(x,S)\geq-\epsilon$. The payoff vector~$x$ is in the \emph{least core} if it is in the $\epsilon$-core for the smallest~$\epsilon$ for which the $\epsilon$-core is non-empty. We will denote by $-\epsilon_1(v)$, the minimum excess of any least core payoff vector of $(N,v)$.
>
> $$\min \epsilon \quad \text{s.t.} \quad x(S)\geq v(S)-\epsilon\ \forall S\subseteq N,\quad \epsilon\geq 0,\ x_i\geq 0\ \forall i\in N,\quad \sum_{i=1,\ldots,n} x_i = v(N).$$

- **L234–238 (`\begin{definition}[Nucleolus]`):**
> A payoff vector $x$ such that $x_i\geq v(\{i\})$ for all $i\in N$ and $x$ has lexicographically the largest excess vector is called the \emph{nucleolus}.
> The nucleolus is unique and always exists as long as $v(S)=0$ for all singleton coalitions~\citep{Sc69a}.

*(Cost-based generalizations `C-EPCG`, `C-VPCG`, `C-EPCG^D`, `C-VPCG^D` at L158–163 reduce to the unweighted simple games when reward $r=1$ and all costs $c_i=0$.)*

## Exact Resolution Summary (`PROOF.md`)

**Negative answer to L677 (complete settlement for all four variants `EPCG`, `VPCG`, `EPCG^D`, `VPCG^D` and their cost-based generalizations):** When a single player may own multiple edges (resp. vertices), **none** of the least-core or nucleolus positive results of `arXiv:1103.3310v2` extend (unless $\mathsf{P}=\mathsf{NP}$ / $\mathsf{NP}=\mathsf{coNP}$). Specifically, for all four multi-owner variants (both undirected and directed acyclic, and for `EPCG`, `EPCG^D`, `VPCG^D` even on **simple, connected, bipartite, planar, two-terminal series-parallel** graphs; for `VPCG` on simple, connected, bipartite graphs), with $v(\{i\}) = 0$ for all $i \in N$ and no veto player (so the core is empty and $\epsilon^* > 0$, and the least core coincides with the pre-least-core):
1. **Computing the least-core value $\epsilon^*$** is $\mathsf{NP}$-hard; deciding whether $\epsilon^* \ge \tau$ (for rational $\tau$, e.g., $\tau = 1/2$) is $\mathsf{NP}$-complete.
2. **Computing any least-core payoff vector $x^*$** (even without returning $\epsilon^*$) is $\mathsf{NP}$-hard.
3. **Computing the nucleolus** is $\mathsf{NP}$-hard (including multi-edge `EPCG` on undirected series-parallel graphs, directly contrasting Theorem `\ref{th:epcg-nucleolus-sp}` of `1103.3310v2`).
4. **Verifying whether a given payoff vector $x$ lies in the least core** is $\mathsf{NP}$-hard (via an explicit $x_0$ already in the $(1/2)$-core, so $x_0$ lies in the least core iff $\epsilon^* = 1/2$).
5. **Verifying whether a given $(x, \epsilon)$ lies in the $\epsilon$-core** is $\mathsf{coNP}$-complete.
6. All five results immediately carry over to the cost-based generalizations `C-EPCG`, `C-VPCG`, `C-EPCG^D`, `C-VPCG^D` (setting $r = 1$, $c_i = 0$).

### Explicit Non-Claims
- **Core non-emptiness** stays in $\mathsf{P}$ under multi-ownership (a veto player is still testable in polynomial time by deleting all edges/vertices owned by each player $i$ and running BFS/DFS).
- **Purely combinatorial algorithms** for single-owner path coalitional games (L677 sentence 1) are not addressed.
- **Single-owner nucleolus** outside series-parallel graphs (L677 sentence 2) was already settled positively by Fang–Li–Shan–Sun (`arXiv:1503.04575`, *COCOON 2015* / *JOCO 2018* `doi:10.1007/s10878-018-0296-4`).
- **Bounded ownership per player** (e.g., each player owns at most $2$ edges/vertices): our primary reduction allows player $y$ to own $\Theta(m)$ edges/vertices; bounded ownership is not claimed here.

## Gate 1 Novelty Receipt (`2026-12-21T20:48Z`)

- `tools/novelty_grep.py`: `1103.3310` -> `0` hits; `"path coalitional"` -> `0` hits; `"multi-edge"` -> `0` hits.
- `tools/isitsolved_watch.py query "path coalitional games"` -> `{}` (`0` hits).
- `tools/arxiv_fetch.py query`:
  - `all:"path coalitional" OR all:"path cooperative"` -> `8` total (only `1103.3310v2` and `1503.04575v1` relevant; rest unrelated).
  - `all:"Path coalitional games" OR all:"1103.3310"` -> `1` (`1103.3310v2` itself).
  - `(all:"least core" OR all:"nucleolus") AND (all:"labeled" OR all:"colored" OR all:"color" OR all:"multiple edges" OR all:"multi-edge" OR all:"multiple vertices" OR all:"multi-owner") AND all:"path"` -> `0` total.
  - `all:"least core" AND (all:"path" OR all:"connectivity" OR all:"flow game")` -> `8` total (checked `2606.23288v4` Lu–Xiao–Fang 2026 eprint: public arcs, single-edge ownership; `1503.04575v1` Fang–Li–Shan–Sun eprint: single-edge/vertex ownership; `1402.0572v1` Bachrach–Porat–Rosenschein *JAIR* 2013: single-vertex ownership, multiple primary terminals).
- `DataCite`: `1103.3310` -> `0`; `"path coalitional" OR "path cooperative"` -> `24` (inspected all 24 titles: only `1103.3310` and `1503.04575` itself, rest unrelated); `"least core" AND "minimum color"` -> `0`.
- `Zenodo`: `"1103.3310"` -> `0` (HTTP 200 on retry); `"path coalitional" OR "path cooperative"` -> `0`; `"least core" AND "path" AND "color"` -> `0`.
- `GitHub Search Issues` (unquoted & quoted): `1103.3310` -> `0`; `path coalitional games` -> `41` (`"path coalitional games"` quoted -> `1`: `facebookresearch/atlas-lean#49656`, unrelated alternating priority scheduling PR).
- `Figshare`: `"path coalitional games"` -> `8` (inspected all 8 titles, unrelated); `"path cooperative games least core"` -> `0`.
- `HAL`: `1103.3310` -> `13` (unrelated / non-matching); `"least core" "minimum color"` -> `0`; `"path coalitional" OR "path cooperative" OR "minimum color path" "least core"` -> `2` (unrelated).
- `Semantic Scholar`: `arXiv:1103.3310` returned `11` citations (inspected all 11):
  - `Fang–Li–Shan–Sun` (*COCOON 2015* `10.1007/978-3-319-21398-9_6`, *JOCO 2018* `10.1007/s10878-018-0296-4`): single-edge/single-vertex ownership only (verified in `1503.04575` `.tex`).
  - `Baïou–Barahona` (*Algorithmica 2019* `10.1007/s00453-019-00574-9`; *DAM 2022* `10.1016/j.dam.2020.05.008`): single-arc ownership.
  - `Rey–Rothe–Marple` (*MST 2017* `10.1007/s00224-016-9669-1`): path-disruption bribery/probabilistic model.
  - `Cohen–Chechulin–...` (`1606.07111`, `1903.11596`), `Bhagat et al.` (`1409.5200`), `Matsui–T.` (*DSA 2025*), `Wooldridge` (2011): unrelated to multi-owner least core/nucleolus.
- `OpenCitations v2`: `10.1007/978-3-319-21398-9_6` -> `4` citations (`10.1007/s10878-018-0296-4`, `10.1007/s00453-019-00574-9`, `10.1016/j.cor.2019.104764` [Perea–Puerto 2019 nucleolus heuristic], `10.1007/978-3-319-66700-3_5` [SAGT 2017]); `10.1007/s10878-018-0296-4` -> `0`.
- `CrossRef` + `search_web`: `0` prior results for multi-owner (multiple edges/vertices per player) least core or nucleolus of `EPCG`/`VPCG`/`EPCG^D`/`VPCG^D`.
- Related known literature (not solving this problem): Deng–Fang–Sun (*ORL/MOR 2009*, general-capacity flow game nucleolus $\mathsf{NP}$-hard), Bachrach–Porat–Rosenschein (*JAIR 2013*, vertex connectivity games with multiple primary terminals $\epsilon$-core $\mathsf{coNP}$-complete), threshold network flow games (least core $\mathsf{NP}$-hard via weighted voting games). Our problem is unweighted single-pair ($s$-$t$) multi-owner `EPCG`/`VPCG`/`EPCG^D`/`VPCG^D`, even on simple undirected bipartite planar series-parallel graphs.

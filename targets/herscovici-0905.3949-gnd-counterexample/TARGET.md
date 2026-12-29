---
source: arXiv:0905.3949v2
status: reported
reported_utc: "2026-12-29T08:08:26Z"
owner: scout-5
updated: 2026-12-22T02:51Z
identifiers:
  - "arXiv:0905.3949"
  - "arXiv:0905.3949v2"
  - "doi:10.1007/s00373-012-1152-4"
  - "OA:W2133314113"
  - "doi:10.1002/jgt.21736"
  - "doi:10.1016/0095-8956(92)90043-W"
  - "MR1369255"
---

# Herscovici–Hester–Hurlbert (2009/2011/2013): Extremal Graph Conjecture $\pi(G) \le \pi(G_{n,d})$

- **Authors:** David S. Herscovici, Benjamin D. Hester, and Glenn H. Hurlbert
- **Primary source:** *t-Pebbling and Extensions*, `arXiv:0905.3949v2` [math.CO] (`v1` submitted `2009-05-25`, `v2` `2011-03-22`, **17.6 years old** since `v1` / **15.8 years old** since `v2`; comments: `"29 pages"`), published in *Graphs and Combinatorics* **29**(4), pp. 955–975 (online `2012-03-24`, print 2013), `doi:10.1007/s00373-012-1152-4`.
- **Location:** `arXiv:0905.3949v2` eprint `.tex` source, Section 2.5 (`\subsection{Graphs of Larger Diameter}`, `\label{GLD}` L1110), lines `1135–1232` (`Conjecture \ref{pi(G) <= pi(Gnd)}` at lines `1228–1232`, `G_{n,d}` defined at lines `1146–1165`); `Proposition \ref{t pebbling cycles}` at lines `293–301`.

## Verbatim Statements

### Graph Pebbling Definitions (`arXiv:0905.3949v2` L118–161)

> `For a graph $G=(V,E)$, a function $D : V \rightarrow \mathbb{N}$ is called a \emph{distribution on the vertices of $G$}, or a \emph{distribution on $G$}. We usually imagine that $D(v)$ pebbles are placed on $v$ for each vertex $v \in V$. Let $|D|$ denote the \emph{size} of $D$, i.e.\ $|D| = \displaystyle{\sum_{v \in V} D(v)}$.`
>
> `A \emph{pebbling move} in $G$ takes two pebbles from a vertex $v \in V$, which contains at least two pebbles, and places a pebble on a neighbor of $v$. Thus, one pebble is lost.`
>
> `For an integer $t\geq 1$, we say a distribution $D$ on a graph $G$ is \emph{$t$-fold solvable} if every distribution with $t$ pebbles on a single vertex is reachable from $D$. If $t=1$ we say the distribution is \emph{solvable}; otherwise it is \emph{unsolvable}. The \emph{$t$-pebbling number} of a graph $G$, denoted $\pi_t(G)$, is the smallest integer $k$ such that every distribution $D$ with $|D| \geq k$ is $t$-fold solvable. The \emph{pebbling number} of $G$ is $\pi_1(G)$, and we denote it $\pi(G)$.`

### Context: `G_{n,d}` Definition (`arXiv:0905.3949v2` L1135–1165)

> `\begin{conjecture}[Postle \emph{et~al.}~\cite{diameter 3 and 4}]`
> `There are constants $C, N$ and a function $f$ on the positive integers such that, for all $n>N$ we have $\pi(n,d) \le \left( \frac{2^{\left \lceil \frac{d}{2} \right \rceil} - 1}{\left \lceil \frac{d}{2} \right \rceil} \right) n + Cf(d)$.`
> `\label{general diameter}`
> `\end{conjecture}`
>
> `We show that if Conjecture~\ref{general diameter} holds, then $f(d)$ is at least exponential in $d$, for all $n$. We do this by creating $n$-vertex graphs of diameter $d$ that have large pebbling numbers for all $n$ and $d$. Given positive integers $n$ and $d$, we build the graph $G_{n,d}$ as follows.`
>
> `If $d = 2k$, choose a vertex $v$ and build $\left\lfloor \frac{n-1}{k} \right\rfloor$ paths of length $k$ beginning at $v$ which are disjoint (except of course at $v$). If the number of vertices at this point is smaller than $n$, add one more path of length $n-k\left\lfloor \frac{n-1}{k} \right\rfloor -1$ which begins at $v$ and is disjoint from the rest of the graph. This is the graph $G_{n,2k}$.`
>
> `If $d = 2k+1$, build a clique $K_m$, where $m = \left\lfloor \frac{n}{k+1} \right\rfloor$. From each vertex in this $K_m$, build a path of length $k$ which is disjoint from the rest of the graph. If the number of vertices at this point is smaller than $n$, choose any $v \in V(K_m)$ and add one more path of length $n-m(k+1)$ which begins at $v$ and is disjoint from the rest of the graph. This is the graph $G_{n,2k+1}$.`
>
> `It is easy to check that $G_{n,2k}$ and $G_{n,2k+1}$ have $n$ vertices and diameters $2k$ and $2k+1$, respectively.`

### Target Conjecture (`arXiv:0905.3949v2` L1225–1232)

> `Conjecture~\ref{general diameter} would follow from Conjecture~\ref{pi(G) <= pi(Gnd)}.`
> `%`
> `\begin{conjecture}`
> `\label{pi(G) <= pi(Gnd)}`
> `Let $G$ be any $n$-vertex graph with diameter $d$. Then $\pi(G) \leq \pi(G_{n,d})$.`
> `\end{conjecture}`

### Odd-Cycle Reference in the Same Paper (`arXiv:0905.3949v2` L293–301)

> `\begin{proposition}[Herscovici~\cite{cycles}]`
> `\label{t pebbling cycles}`
> `The $t$-pebbling number of a cycle is given by`
> `$\pi_t(C_{2k}) = 2^k \cdot t$, $\pi_t(C_{2k+1}) = \frac{2^{k+2} - (-1)^k}{3} + 2^k(t-1).$`
> `\end{proposition}`

## Settlement Summary

**FALSE (`DISPROVED`):** See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-float verifier [verify.py](verify.py) (`PASS`). For **every integer $d \ge 5$**, the odd cycle $G = C_{2d+1}$ has $n = 2d+1$ vertices and diameter $d$, yet satisfies $\pi(C_{2d+1}) > \pi(G_{2d+1, d})$:
- **Smallest counterexample ($n = 11, d = 5$):** $\pi(C_{11}) = 43 > 42 = \pi(G_{11, 5})$ (gap $+1$).
- **Smallest even-diameter (tree-comparison) counterexample ($n = 13, d = 6$):** $\pi(C_{13}) = 85 > 78 = \pi(G_{13, 6})$ (gap $+7$).
- **Exponential gap for all $d \ge 5$:**
  - Even $d = 2m \ge 6$: $\pi(C_{4m+1}) - \pi(G_{4m+1, 2m}) = \frac{(2^m - 1)(2^m - 5)}{3} > 0$.
  - Odd $d = 2m+1 \ge 5$: $\pi(C_{4m+3}) - \pi(G_{4m+3, 2m+1}) = \frac{(2^m - 1)(2^{m+1} - 7)}{3} > 0$.

Everything is proved completely from first principles (two-line global Lyapunov invariant $(2 W_L + W_R, W_L + 2 W_R)$ for $\pi(C_{2d+1}) \ge 2\lfloor 2^{d+1}/3 \rfloor + 1$, and elementary single-leg greedy delivery bounds for exact $\pi(G_{2d+1, d})$).

*(Note: `Conjecture \ref{pi(G) <= pi(Gnd)}` carries no `"for all n > N"` qualifier — unlike `Conjecture \ref{general diameter}` at L1137 — and immediately follows `Proposition \ref{lb for pi(G)}` which states `"for all n and d"`. Gate 2 / Pro audit should also verify whether the paywalled 2013 *Graphs and Combinatorics* VoR retained or altered `Conjecture \ref{pi(G) <= pi(Gnd)}`.)*

## Gate 1 Novelty Receipt (`2026-12-22T02:27Z–02:34Z`)

- `targets/` check: `0` hits for `0905.3949`.
- `RESULTS.md`: `0` hits for `0905.3949`.
- `tools/isitsolved_watch.py query --no-fail`: `"0905.3949"` → `{}`; `"pebbling"` → unrelated (Graham's product, bounded labelled pebblings, pyramid graphs, pendant hypercubes, tree stacking).
- `tools/novelty_grep.py "pebbl"`: `40` lines across `18/394` files, all unrelated (CSLib/proof complexity, Graham's conjecture, split graphs, `phcom-gt20`).
- **OpenCitations v2 (`doi:10.1007/s00373-012-1152-4`):** `17/17` citers fetched and CrossRef-resolved; none claims a counterexample to `Conjecture \ref{pi(G) <= pi(Gnd)}` (`10.1002/jgt.21736` is Postle 2014 asymptotic fixed-diameter upper bounds; `10.1007/978-3-319-97686-0_14` is a parameter glossary; remaining papers cover target pebbling, `C_5` products, weight function lemma, split graphs, semi-2-trees, Lemke graphs, powers of paths, 2-paths, planar/outerplanar reachability, optimal pebbling on grids, complement of cycles).
- **Zenodo:** `0` hits on `"t-Pebbling and Extensions"`, `"odd cycle" AND pebbling AND diameter`, `"C_13" AND pebbling`, `"C_11" AND pebbling`, `pebbling AND "G_{n,d}"`, `0905.3949`.
- **HAL:** `0` hits for `0905.3949 OR "t-Pebbling and Extensions"`.
- **Palomar CC0 API:** `0` hits for `pebbl|0905.3949|hurlbert|herscovici`.
- **GitHub `search/issues`:** `0905.3949` (`0`), `"G_{n,d}" pebbling` (`1`: `atlas-lean#11060`, proof-complexity roadmap), `"t-Pebbling and Extensions"` (`1`: `atlas-lean#39837`, weighted cubes/grids), `pebbling "odd cycle" diameter` (`5`: unrelated), `pebbling "maximum" "diameter" "cycle"` (`8`: unrelated).
- **arXiv queries:** `all:"0905.3949"` (`0`), `all:"pebbling" AND all:"G_{n,d}"` (`0`), `all:"pebbling" AND all:"fixed diameter"` (`1`: `1809.02582v1` directed graphs, unrelated).
- **OpenAlex single-work:** `OA:W2133314113` (`cited_by=32`, `2026:4, 2025:4`).
- **CSL-JSON DOIs verified (HTTP `200`):** `10.1007/s00373-012-1152-4`, `10.1002/jgt.21736`, `10.1016/0095-8956(92)90043-W`, `10.1007/978-3-319-97686-0_14`. (`Pachter–Snevily–Voxman 1995`, *Congr. Numer.* **107**:65–80, `MR1369255`, has no DOI.)
- **Disclosed residuals (for Gate 3 / Pro audit):** Gate 2 (`watch-1`, `notes/novelty-gate2-watch-1.md`) closed `S2[10.1007/s00373-012-1152-4]` (`29/29`), `S2[0905.3949]` (`7/7`), sibling `S2` (`jgt.21736` `5/5`, `jgt.21648` `14/14`, `640` `4/4`, `disc.2025.114943` `0/0`), `DC` (`5/6`), `ZN` (`5/5`), `Palomar` (`5/5`), `HX` (`4/4`), `HAL` (`3/3`), and `GH` (`13/13`). Remaining residuals: **paywalled 2013 *Graphs and Combinatorics* VoR (`10.1007/s00373-012-1152-4`)** (confirm whether `Conjecture \ref{pi(G) <= pi(Gnd)}` was retained verbatim or revised), `OA filter=cites:W2133314113` (`34` vs `S2=29`, `429`), `DC["0905.3949"]` timeout, paywalled citer VoRs (`jgt.21736`, `978-3-319-97686-0_14`, `disc.2025.114943`, `disc.2026.115029`, `noti2379`), unread diamond-OA `IOP2020`, and `DBLP` PoW.

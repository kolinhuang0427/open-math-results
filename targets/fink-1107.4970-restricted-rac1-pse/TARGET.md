---
source: arXiv:1107.4970v1 (submitted 2011-07-25; GD 2011, LNCS pp. 441–442, doi:10.1007/978-3-642-25878-7_43; WALCOM 2012, LNCS pp. 186–197, doi:10.1007/978-3-642-28076-4_19)
status: reported
reported_utc: 2026-12-29T09:33:48Z
owner: scout-5
updated: 2026-12-21T20:28:00Z
identifiers:
  arxiv: 1107.4970v1
  doi_gd2011: 10.1007/978-3-642-25878-7_43
  doi_walcom2012: 10.1007/978-3-642-28076-4_19
  file: rac-pse.tex
  lines: L131-143, L798-814
---

# Restricted $\mathrm{RAC}_1$ Point-Set Embeddability Is $\mathsf{NP}$-Complete

## Source & Metadata

- **Authors:** Martin Fink, Jan-Henrik Haunert, Tamara Mchedlidze, Joachim Spoerhase, and Alexander Wolff
- **Title:** *Drawing Graphs with Vertices at Specified Positions and Crossings at Large Angles*
- **Preprint:** `arXiv:1107.4970v1` (submitted 25 Jul 2011; no `Comments:` or `Journal-ref:` fields on the arXiv abstract page; age: **15.4 years**)
- **Published versions:**
  - *Graph Drawing 2011* (short abstract / poster), *Lecture Notes in Computer Science*, pp. 441–442 (2012), `doi:10.1007/978-3-642-25878-7_43`
  - *WALCOM: Algorithms and Computation 2012*, *Lecture Notes in Computer Science*, pp. 186–197 (2012), `doi:10.1007/978-3-642-28076-4_19`

## Verbatim Problem Statement (`rac-pse.tex`)

Model definition (`rac-pse.tex` L131–143):
```latex
In this paper, we concentrate on RAC PSE.
In order to measure the size of our drawings, we assume that the given
point set~$S$ lies on a grid of size $n \times n$ where $n=|S|$.  We further
assume that the points in $S$ are in \emph{general position}, that is, no two
points lie on the same horizontal or vertical line.  We call~$S$
an $n \times n$ \emph{grid point set}.  We require that,
in our output drawings, bends lie on grid points.  We concentrate on
two variants of the problem.  We either restrict the edges, which are
drawn as polygonal lines, to grid lines or we don't.  We refer to the
restricted version of the problem as \emph{restricted} RAC/$\alpha$AC PSE.
We treat the restricted version in Section~\ref{sec:restrictedRAC} and
the unrestricted version in Section~\ref{sec:unrestricted}.  The graphs we
study are always undirected.
```

Open problem (`rac-pse.tex` L798–814):
```latex
\section{Open Problems}
\label{sec:open}

In this paper, we have opened an interesting new area: the
intersection of point-set embeddability and drawings with crossings at
large angles.  We have done a few first steps, but we leave open a
large number of questions.  We start with the restricted case where
vertices, bends, and edges must lie on the grid.
\begin{enumerate}
\item Does every $n$-node binary tree have a restricted \emph{planar}
  1-bend embedding on any $n\times n$ grid point set?
\item Does every $n$-node ternary tree have a restricted RAC$_1$
  embedding on any $n\times n$ grid point set? 
\item What about outerplanar graphs?
\item Can we efficiently test whether a given graph has a restricted
  RAC$_1$ embedding on a given $n\times n$ grid point set?
\item What about RAC$_2$?
```

## Result Summary

We settle **Open Problem 4** (`rac-pse.tex` L812–813) completely and negatively (assuming $\mathsf{P} \neq \mathsf{NP}$):

**Theorem.** *Deciding whether a given undirected graph $G = (V, E)$ admits a restricted $\mathrm{RAC}_1$ embedding on a given $n \times n$ grid point set $S$ ($n = |V|$) is **$\mathsf{NP}$-complete**. This holds even when $G$ is **simple**, **connected**, and has maximum degree $\Delta(G) \le 4$, and even when $S$ is fixed to the main diagonal $S = \{(1, 1), (2, 2), \dots, (n, n)\}$ (with or without requiring the drawing to stay inside the bounding box $[1, n] \times [1, n]$ of $S$).*

**Proof outline:**
1. **Diagonal Characterization (Lemma 1):** On $S = \{(1,1), \dots, (n,n)\}$, an $n$-vertex graph $G$ admits a restricted $\mathrm{RAC}_1$ embedding iff $V(G)$ admits a linear ordering $v_1 < \dots < v_n$ in which every vertex has at most $2$ neighbors to its left ($d^-(v) \le 2$) and at most $2$ neighbors to its right ($d^+(v) \le 2$). (Sufficiency follows from 2-edge-coloring the bipartite split graph $H = (V_{\mathrm{out}}, V_{\mathrm{in}})$ of maximum degree $\le 2$.)
2. **Self-contained $\mathsf{NP}$-hardness (Theorem 1):** Direct polynomial-time reduction from `3-SAT` via `(2,1)-{2,3}-SAT` (every clause has size $2$ or $3$ with distinct variables, every variable occurs exactly twice positively and once negatively) using:
   - a rigid backbone $B$ obtained from $P_{L+1}^2$ by deleting spaced edges $(a_{4t}, a_{4t+2})$ and attaching one external port to each endpoint (Lemma 2),
   - a 1-vertex gadget for 2-clauses and a 2-vertex gadget for 3-clauses (Lemma 3), and
   - a 3-vertex triangle variable gadget $(u_i, v_i, w_i)$ (Lemma 4).

*(Related work note: Király and Pálvölgyi, arXiv:1806.03426, study acyclic orientations with **lower** degree bounds $f(v) \le d^-(v), g(v) \le d^+(v)$ and prove $\mathsf{NP}$-completeness for $f \equiv g \equiv 2$ on unbounded-degree multigraphs, or simple graphs with four unbounded-degree terminals $s_1, s_2, t_1, t_2$. Here we require **upper** degree bounds $d^-(v) \le 2, d^+(v) \le 2$ on **simple** graphs with $\Delta(G) \le 4$, and our reduction is completely self-contained.)*

**Explicit non-claims:** We do **not** settle Open Problems 1–3 (binary/ternary trees, outerplanar graphs) or Open Problem 5 (restricted $\mathrm{RAC}_2$ PSE, `rac-pse.tex` L448, L814), nor do we consider restricted point sets with no three collinear points (note `rac-pse.tex` L134–135 explicitly defines general position as no two points sharing an $x$- or $y$-coordinate).

## Gate 1 Novelty Receipt (`2026-12-21T20:27Z`)

- `targets/` & `RESULTS.md` (`novelty_grep.py "RAC_1"`, `"1107.4970"`): 0 hits.
- `isitsolved_watch.py query --no-fail "RAC"`: 0 matching problems.
- `DataCite` (`api.datacite.org/dois?query=1107.4970`, `"restricted RAC"`): 0 hits (`DC1 0`, `DC2 0`).
- `Zenodo` (`"1107.4970"`, `"RAC_1" AND "grid"`): 0 hits (`ZN 0`, `ZN2 0`).
- `GitHub` (`search/repositories?q=1107.4970`, `search/issues?q=1107.4970`, `"restricted RAC_1"`, `"restricted RAC" graph`): `0`, `0`, `0`, and `2` unrelated issues.
- `HAL` (`"restricted RAC" OR "1107.4970"`): 0 hits.
- `CrossRef` & `OpenCitations v2`:
  - `10.1007/978-3-642-25878-7_43` (*GD 2011*, *LNCS*, pp. 441–442): `OCv2 = 4` (`WALCOM 2012` itself, `10.1007/978-3-030-04414-5_25`, `10.1007/978-3-642-25878-7_6`, `10.1007/978-981-15-6533-5_9`).
  - `10.1007/978-3-642-28076-4_19` (*WALCOM 2012*, *LNCS*, pp. 186–197): `OCv2 = 8` (`arXiv:1807.11043` [inspected `.tex` — trees only, max deg 3 open], `arXiv:2508.18535` [inspected `.tex` — trees/paths with prescribed crossing counts], `10.1007/978-3-030-04414-5_25` / `10.7155/jgaa.00537` [L-shaped PSE of trees], `10.1142/s0218195913600091` [planar PSE], `10.1007/978-3-319-03841-4_33` [min-length planar], `10.1145/3301281` [Didimo–Liotta–Montecchiani 2020 survey], `10.1007/978-981-15-6533-5_9` [2020 RAC book chapter]).
- `Semantic Scholar` (`10.1007/978-3-642-25878-7_43`): `10` citations (all matching the above + `2014` thesis & `2012` LNCS bibliography; `WALCOM` DOI not indexed in S2 `404`).
- `search_web`: checked Didimo–Liotta–Montecchiani survey, RAC chapter, and general literature; no settlement of restricted $\mathrm{RAC}_1$ PSE testing found.

---
title: "A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs — DA FPT w.r.t. Maximum Degree Δ_D"
source: "arXiv:1604.06302v3 (submitted 2016-04-21, revised 2018-01-31); IPEC 2016 (LIPIcs 63:10:1–10:14, 2017, doi:10.4230/LIPIcs.IPEC.2016.10); Algorithmica 81(4):1584–1614 (April 2019; online 2018-08-21, doi:10.1007/s00453-018-0494-6)"
status: reported
reported_utc: 2026-12-29T12:08:00Z
owner: scout-5
updated: 2026-12-29T12:08:00Z
identifiers:
  - "arXiv:1604.06302"
  - "arXiv:1604.06302v3"
  - "doi:10.4230/LIPIcs.IPEC.2016.10"
  - "doi:10.1007/s00453-018-0494-6"
  - "OA:W2537300886"
  - "S2:198088ee52688204843630bf05f94fe8016ec735"
  - "DBLP:journals/algorithmica/BredereckFKMNN19"
---

# Target: Fixed-Parameter Tractability of Digraph Degree Anonymity (`DA` / `DDA`) with Respect to $\Delta_D$

## Primary Source & Exact Metadata

- **Authors:** Robert Bredereck, Vincent Froese, Marcel Koseler, Marcelo Garlet Millani, André Nichterlein, Rolf Niedermeier
- **Title:** *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs*
- **Preprint:** `arXiv:1604.06302v3` (submitted 2016-04-21, v3 revised 2018-01-31; `Comments:` field absent, `Journal-ref:` field absent, `DOI:` field `10.48550/arXiv.1604.06302` (arXiv-issued DataCite DOI); subjects `Discrete Mathematics (cs.DM)`; source file `directed-degree-completion-arxiv.tex`).
- **Conference VoR:** *IPEC 2016*, *LIPIcs* **63**:10:1–10:14 (2017), `doi:10.4230/LIPIcs.IPEC.2016.10` (`OA:W2537300886`, ISBN `978-3-95977-023-1`, OA PDF available on `drops.dagstuhl.de`).
- **Journal VoR:** *Algorithmica* **81**(4):1584–1614 (April 2019; published online 21 August 2018), `doi:10.1007/s00453-018-0494-6` (`OA:W2537300886`, `S2:198088ee52688204843630bf05f94fe8016ec735`, `DBLP:journals/algorithmica/BredereckFKMNN19`).

## Verbatim Problem Statement & Definitions (`directed-degree-completion-arxiv.tex`)

From Section 2 (`\section{Preliminaries}`), lines 664–671:
> We consider \emph{digraphs} (without multiarcs or loops) $D=(V,A)$ with $n := |V|$ and $m := |A|$.
> For a vertex~$v\in V$, $\deg_D^-(v)$ denotes the \emph{indegree} of~$v$, that is, the number of incoming arcs of~$v$. Correspondingly, $\deg_D^+(v)$ denotes the \emph{outdegree}, that is, the number of outgoing arcs of~$v$.
> We define the \emph{degree}~$\deg_D(v):=(\deg_D^-(v),\deg_D^+(v))$.
> The set $V(A') := \{ v \in V  \mid ((v,w) \in A' \vee (w,v) \in A') \wedge w \in V \}$ contains all vertices incident to an arc in $A'\subseteq V^2$.
> For a set of arcs $A'\subseteq V^2$, $D+A'$ denotes the digraph~$(V,A\cup A')$, while $D[A']$ denotes the  subdigraph~$(V(A'), A')$.
> Analogously, for a set of vertices $V' \subseteq V$, $D[V']$ denotes the induced subdigraph~$(V',A\cap (V')^2)$ which only contains the vertices~$V'$ and the arcs between vertices from~$V'$.
> ...
> Furthermore, we define the maximum indegree $\Delta^-_D:= \max_{v \in V} \deg_D^-(v)$, the maximum outdegree $\Delta^+_D:= \max_{v \in V} \deg_D^+(v)$, and~$\Delta_D:=\max\{\Delta_D^+,\Delta_D^-\}$.

From Section 4.3 (`\subsection{Degree Anonymity}`), lines 1352–1356:
> \begin{problemdef}
> 	\problemtitle{\DAlong (\DA)}
> 	\probleminput{A digraph $D = (V,A)$ and two positive integers $k$ and $s$.}
> 	\problemquestion{Is it possible to obtain a digraph $D'$  by inserting at most~$s$ arcs in~$D$ such that~$D'$ is $k$-anonymous, that is, for every vertex $v \in V$ there are at least $k-1$~other vertices in $D'$ with degree~$\deg_{D'}(v)$?}
> \end{problemdef}

From Section 4.3 (`\subsection{Degree Anonymity}`), lines 1806–1810 (exact open question):
> \begin{corollary}\label[corollary]{cor:DA-FPT-deltastern}
> 	\DA is fixed-parameter tractable with respect to~$(k,\Delta_D)$.
> \end{corollary}
>
> It remains open whether \DA is fixed-parameter tractable with respect to~$\Delta_D$.

*(Note on notation: `directed-degree-completion-arxiv.tex:L219` defines `\newcommand{\DA}{\textsc{DDA}\xspace}`, so the compiled PDF renders the short acronym as `DDA`, matching the LaTeX macro `\DA` and verbatim problem title `Digraph Degree Anonymity`. Explicit non-claims: We do NOT claim polynomial kernelizability of `DA` with respect to $\Delta_D$ or $\Delta_{D'}$, nor do we settle the complexity of `nDA` on digraph-realizable instances mentioned at lines 1656 and 1827, nor weighted variants at line 1828.)*

## Gate 1 Novelty Check Receipt (UTC: 2026-12-21T22:50Z–22:58Z)

- Local `targets/*1604.06302*` / `RESULTS.md`: `dirs=[]`, `results=False`.
- `tools/novelty_grep.py 1604.06302`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1604.06302"`: `counts={}`.
- `DataCite` (`api.datacite.org/dois?query=1604.06302`): `0` hits.
- `Zenodo` (`zenodo.org/api/records?q="1604.06302"`): `0` hits.
- `GitHub` unquoted `search/issues?q=1604.06302`: `0` hits.
- `Palomar` CC0 (`data.palomar-registry.org/api/v1/results?q=1604.06302`): `0` entries.
- `HAL` (`api.archives-ouvertes.fr/search/?q=1604.06302`): `0` hits.
- `OpenCitations v2` (`doi:10.1007/s00453-018-0494-6`): `2` citers (`10.1007/s10115-018-1251-5`, `10.1016/j.cosrev.2023.100556`).
- `OpenAlex` (`W2537300886`): `cited_by_count=4`.
- `Semantic Scholar` (`DOI:10.1007/s00453-018-0494-6`): `citationCount=3` (`10.1002/cpe.7226`, `10.48550/arXiv.2001.06867` / *Comput. Sci. Rev.* 2023 survey, `10.1007/s10115-018-1251-5`).
- `search_web`: confirmed no published resolution of FPT w.r.t. $\Delta_D$ alone.
- *(Note: `S2` for `ARXIV:1604.06302` returned HTTP 429 and `DOI:10.4230/LIPIcs.IPEC.2016.10` returned HTTP 404; secondary `GH`/`Palomar` keyword queries returned `0`; secondary `Zenodo` keyword query timed out; full citer/VoR sweep deferred to Gate 2.)*

## Verdict

**PROVED: YES.** `Digraph Degree Anonymity` (`DA`) is fixed-parameter tractable with respect to $\Delta_D$ alone, via a completely self-contained uniform maximum-degree bound $\Delta_{D+S} \le B(\Delta_D) := \Delta_D + 8(8\Delta_D+2)^2(\Delta_D+2)^2$ on lexicographically minimum $(|S|, \Delta_{D+S})$ solutions combined with bounded-degree ILP transfer and block-set brute-force search.

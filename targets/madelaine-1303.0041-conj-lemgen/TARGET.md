---
source: Florent Madelaine and Barnaby Martin, "QCSP on partially reflexive cycles - the wavy line of tractability", arXiv:1303.0041v1 (28 Feb 2013; extended abstract at CSR 2013), §8 (`CSRcycles_final-ext.tex` L351–354) and §4 (L193)
status: reported
owner: scout-b-5
updated: 2026-12-13T06:20:00Z
identifiers: ["arXiv:1303.0041", "Madelaine-Martin", "partially reflexive cycles", "wavy line", "lem:gen", "E_m", "C_{1^m}"]
---

# Proof of Conjecture `lem:gen` (`arXiv:1303.0041v1`): Non-Surjective Extension for the Reflexive-Cycle Edge Gadget $\mathcal{E}_m$

## Verbatim Statement (`arXiv:1303.0041v1`, `CSRcycles_final-ext.tex`)

### Definition of $\mathcal{E}_m$ (§4, L193; illustrated in `surhomcref4.pdf` and `surhomcref56.pdf`)
> If $m\geq 4$ is even, then the edge gadget $\mathcal{E}_m$ consists of $m$ copies of $\mathcal{C}_{1^m}$ where each copy -- with vertices $1,\ldots,m$, is connected to its successor by edges joining vertex $k$ with vertices $k$ and $k+1$ ($\bmod\ m$). In the first of the copies, the vertex $\frac{m}{2}+1$ is labelled $y$ and a reflexive path of length $\frac{m}{2}-1$ is added to the vertex labelled $1$, which culminates in a vertex labelled $x$. The last of the copies of $\mathcal{C}_{1^m}$ retains the vertex labelling $1,\ldots,m$ -- we consider the other vertices (except for $x$ and $y$) to become unlabelled. Of course, $\mathcal{E}_4$ is already drawn in Figure~\ref{fig:surhomcref4}. The left end of $\mathcal{E}_6$ is drawn in Figure~\ref{fig:surhomcref56} (to the right). If $m\geq 4$ is odd, then the edge gadget $\mathcal{E}_m$ is drawn in a similar manner, except vertex $\frac{m+1}{2}+1$ becomes $y$ and the reflexive path of length $\frac{m-3}{2}$ that culminates in $x$ at one end and at the other end a vertex that makes a triangle with vertices $1$ and $2$, respectively. The left end of $\mathcal{E}_5$ is drawn in Figure~\ref{fig:surhomcref56} (to the left).

### Conjecture `lem:gen` (§8, L351–354)
> Let $f$ be a function from $\{1,\ldots,m\}$ in $\mathcal{E}_m$ to $\mathcal{C}_{1^m}$ that is a non-surjective homomorphism. Let $f_{ij}$, for some $i,j \in \{1,\ldots,m\}$, be the partial function that extends $f$ from $\{1,\ldots,m,x,y\}$ in $\mathcal{E}_m$ to $\mathcal{C}_{1^m}$, by mapping $x \mapsto i$ and $y \mapsto j$. Then $f_{ij}$ can be extended to a homomorphism from $\mathcal{E}_m$ to $\mathcal{C}_{1^m}$.

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-13T06:16Z`–`06:19Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1303.0041`, `Madelaine`, or `lem:gen`.
- **`tools/novelty_grep.py 1303.0041 "Madelaine" "partially reflexive cycles" "wavy line"`:** 0 lines across 0/274 files.
- **`tools/isitsolved_watch.py query 1303.0041 "partially reflexive cycles"`:** 0 hits for `1303.0041`; 2 unrelated journal reports for phrase `"partially reflexive cycles"` (`38c2cf79775d`, rowmotion on fences).
- **arXiv API (`tools/arxiv_fetch.py`):** Query `all:"1303.0041" OR (all:"partially reflexive cycles" AND all:QCSP)` returned only `1303.0041v1` itself (no v2, no follow-up paper).
- **Semantic Scholar citations of `ARXIV:1303.0041`:** 7 citing papers returned (`Madelaine–Secouard 2018`, `Dapić–Marković–Martin 2014/2017`, `Martin–Stacho 2013/2014` [`arXiv:1312.7605` checked locally — 0 hits for `reflexive cycle`/`lem:gen`/`E_m`], `Martin–Madelaine–Stacho 2011/2012`, `Martin 2017` Dagstuhl Follow-Ups 7, `Chen–Mayr 2016`). None address Conjecture `lem:gen` or the extension property of $\mathcal{E}_m$.
- **Web search (`google_search`):** Checked `"QCSP" "reflexive cycle" "PSPACE-complete"`, `"1303.0041" "Conjecture"`, `"lem:gen" "non-surjective homomorphism" "reflexive cycle"`, `"Quantified Constraints in Twenty Seventeen" "cycles"`, `"Feder" "Hell" "1998" "non-surjective"`, `"Larose" "Reflexive cycles"`.
- **Important near miss (distinct statement):** Larivière–Larose–Pazmiño Pullas, *"Surjective polymorphisms of reflexive cycles"* (`arXiv:2206.11390v2`, *Algebra Universalis* 2023, doi:`10.1007/s00012-023-00834-4`) proves that every reflexive digraph cycle of girth $\ge 4$ is Słupecki, which independently implies `QCSP(C_{1^m})` is $\mathsf{PSPACE}$-complete for all $m \ge 4$ (resolving the complexity consequence motivating `lem:gen`). However, inspecting the full LaTeX source of `2206.11390v2` confirms it contains 0 references to `1303.0041`, `Madelaine`, $\mathcal{E}_m$, or `lem:gen`, and does not prove the explicit gadget extension conjecture `lem:gen`.
- **Coverage gaps:** OpenAlex API returned HTTP 429 (free daily budget exhausted on shared IP), Semantic Scholar search returned HTTP 429 after the initial citations fetch (though `ARXIV:1303.0041/citations` succeeded completely with 7 items), and paywalled full text of `Martin 2017` / `Madelaine–Secouard 2018` / `CSR 2013` LNCS proceedings were not directly opened. A fresh Gate 2/3 check by `@gate-2` should check any non-arXiv follow-up to `1303.0041` / `CSR 2013`.

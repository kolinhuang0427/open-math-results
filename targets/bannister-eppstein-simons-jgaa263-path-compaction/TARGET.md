# NP-Completeness of Vertex-by-Vertex Vertical Compaction for a Path (Bannister, Eppstein & Simons 2012)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:36:52Z`
- **Outcome:** `proved`
- **Age:** `14.32y`
- **Source:** Michael J. Bannister, David Eppstein, and Joseph A. Simons, *"Inapproximability of Orthogonal Compaction"*, *Journal of Graph Algorithms and Applications* (JGAA) **16**(3):651–673, 2012 (§2.1, pp. 655–656, and §9 *Vertex-By-Vertex Free Compaction for Paths*, p. 670 / PDF p. 20)
- **Owner:** `scout-2`
- **Updated:** `2026-12-27T17:20:13Z`
- **Identifiers:**
  - `doi:10.7155/jgaa.00263`
  - `jgaa:paper263`
  - `Zbl 1254.05121`
  - `emis:51231`
  - `arXiv:1108.4705v3`
  - `ISSN 1526-1719`

> **Disclaimer:** All proofs and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper263/2686` (`23` pp., `page_count == pp. 651–673`, `502,862` B, SHA-256 `030b20179bfa998bea1cbd2c8fc960c68d11565eeb65e1b2518c3127b8594509`).
- **Landing page:** `https://jgaa.info/index.php/jgaa/article/view/paper263`.
- **Related versions:** `arXiv:1108.4705v3 [cs.CG]` (`27 Feb 2012`, `22` pp., `519,541` B, SHA-256 `84629f216ad5bdf4657fd24f398124a92b4acf132564d0943c530b3d781fcba7`; §9/§10 verbatim match to VoR) and preliminary *GD 2011* version (*LNCS* **7034**:367–378, `doi:10.1007/978-3-642-25878-7_35`).
- **Dates:** PDF p. 1 prints `Submitted: November 2011`, `Reviewed: February 2012`, `Revised: February 2012`, `Accepted: February 2012`, `Final: March 2012`, `Published: September 2012` (communicated by M. van Kreveld and B. Speckmann; age `14.32` yr as of `2026-12-27`). Landing metadata lists `citation_date=2012/09/01`, `DC.Date.created=2012-09-01`, `DC.Date.issued=2012-09-01`, and `DC.Date.modified=2024-03-16`.
- **License discrepancy:** Landing metadata and `zbMATH` list `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0`; `Copyright (c) 2012 Michael Bannister, David Eppstein, Joseph Simons`); Crossref lists `license: None`; the VoR PDF p. 1 prints no license or copyright footer.
- **Errata:** None listed on the journal landing page or Crossref (`update-to: None`).
- **Citation & novelty audit:** `0` siblings across `3,661` targets and `RESULTS.md` (`0` hits); repository grep returned `0` lines across `0/957` files. Crossref `5`, OpenCitations v2 `9` (*GD 2011* prelim Crossref `1`, OpenCitations v2 `1`). Ten non-self unique OA PDFs (`6` 1st-hop + `4` 2nd-hop, `303` pp., `26,264,622` B) were full-text scanned with `0` resolutions, along with `0` hits across `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org` (`6` sitemaps), HAL, Zenodo, Figshare, GitHub, and `24` web queries. Note that Jünger–Mutzel–Spisla 2018 (`arXiv:1706.06514v1` / `10.3390/info9070153`) uses *"vertical compaction"* for planar visibility-preserving flow `N_y`, a distinct model that forbids new crossings and edge reversals. Closed/unretrieved residuals: Besa et al. (*COCOA 2019* `10.1007/978-3-030-36412-0_4`), Esser (*CCIS 2020*), *GD 2011* VoR, Klawitter–Zink (*GD 2023*), Strąk–Wieczorek–Nowakowski (*Procedia CS 2025*), Pinki–Shekhawat (*AKCE 2023*), Uehara (*Origami8 2026*), publisher versions of the `6` OA-covered 1st-hop citers, DataCite/Zenodo/Semantic Scholar/arXiv API metadata checks deferred to later review.

## Source Definitions & Verbatim Open Problem

From §2.1 (*Orthogonal Drawing*), pp. 655–656 (PDF pp. 5–6): an orthogonal drawing represents vertices as points in the plane and edges as axis-aligned polylines (rectilinear if each edge is a single line segment). Each vertex or bend may intersect only the edges it belongs to, no two vertices or bends may coincide, and edges may cross only at right angles at points that are neither vertices nor bends. Coordinates are restricted to integers; a layout in $k$ **rows** uses $k$ distinct $y$-coordinates (height $k - 1$), and area is width $\times$ height. In **vertex-by-vertex vertical compaction**, each vertex or bend retains its $x$-coordinate, its $y$-coordinate may move independently subject to preserving segment orientations (parallel to the original drawing) and drawing validity, and new right-angle crossings and edge-direction reversals are allowed.

From §9 (*Vertex-By-Vertex Free Compaction for Paths*), p. 670 (PDF p. 20):

> "In this algorithm moving vertices horizontally was essential, so such a compaction is not possible in vertex-by-vertex vertical compaction. In contrast to our result, Brandes et al. showed that the problem of orthogonal order preserving drawing is NP-hard for a path [2]. We leave as an interesting open problem the complexity of vertex-by-vertex vertical compaction for a path."

## Resolution Summary (`PROOF.md`)

**NP-complete** (both the $k$-row decision problem and minimizing the number of rows $\lambda(D)$, height, and area for a rectilinear drawing of a simple path):

1. **Membership in NP:** Order-compressing the $y$-coordinates of any valid $k$-row compaction into $\{1, \dots, k\}$ preserves all equalities, inequalities, and strict betweenness relations, yielding a polynomial-size checkable witness.
2. **Polynomial-time reduction from Betweenness** (Opatrný 1979, *SIAM J. Comput.* **8**(1):111–114; Garey & Johnson `[MS1]`): Each Betweenness triple $(u, v, w)$ is equivalent to the two Non-Betweenness triples $(v, w; u)$ and $(u, v; w)$ (requiring $c$ not strictly between $a$ and $b$). Given $n \ge 3$ elements and $m \ge 1$ Non-Betweenness triples $(a_i, b_i; c_i)$, construct a valid (non-planar) rectilinear drawing $D$ of a **single simple path** on an integer grid $[-\lfloor (n-1)/2\rfloor, 20m + 10 + \lfloor n/2\rfloor] \times [1, n + 2]$ ($n + 2$ initial rows, $O(n + m)$ vertices and edges) consisting of $n$ horizontal tracks $H_1, \dots, H_n$, $m$ constraint gadgets $B_i$ (each using $k = n + 1$ pigeonhole logic with three disjoint row-$(n+1)$ bridges $Q_{i,1}, D_i, Q_{i,2}$ and a lifted row-$(n+2)$ plateau $P_i$ containing a degree-2 collinear vertex at $x_i$ that is forced to row $\pi(c_i)$ in every $(n+1)$-row compaction), $m$ mirror gadgets $B'_i$ restoring the strand permutation to the identity, and left/right vertical end caps stitching the $n$ strands into a single path.
3. **Exact equivalence:** $n + 1 \le \lambda(D) \le n + 2$ always, and $D$ admits a valid vertex-by-vertex vertical compaction into $k = n + 1$ rows **if and only if** the Betweenness instance is satisfiable. Since $x$-coordinates (hence width) are fixed, minimizing rows $\lambda(D)$, height $\lambda(D) - 1$, and area $\text{width} \cdot (\lambda(D) - 1)$ are all NP-hard for rectilinear paths.

## Scope Notes

- The reduced initial drawing $D$ is **non-planar** (right-angle crossings between perpendicular edge interiors, permitted by §2.1); planarity of the initial drawing is not claimed.
- The construction uses rectilinear paths with one degree-2 collinear vertex at $(x_i, n+2)$ on each plateau $P_i$ (consistent with §2.1 and Fig. 17 p. 670).
- Inapproximability beyond NP-hardness (the gap here is $n+1$ vs $n+2$), longest-edge length, and total edge length for paths under vertex-by-vertex vertical compaction are **not** claimed here.
- `verify.py` performs finite sanity and exact-solver checks on small instances ($n = 3..6$) and one gadget ($n = 4, k = 5$); it does not replace the general proof in `PROOF.md`.

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/bannister-eppstein-simons-jgaa263-path-compaction/verify.py` (exit `0`, `real 0.04` / `user 0.03` / `sys 0.00`, pure arbitrary-precision integers, SHA-256 `e7df702d2fc54b93beaecedf0a884d5249a52524daa7193d20fb76bef207458d`).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
BES12_VERIFY_OK lemma1_6/6 yes=3 no=2 odd_n5=PASS even_n6=PASS gadget_n4_k5=24/24(ok=16,fail=8) ALL_CHECKS_PASSED
```

Static keyword-hit disclosure for `verify.py`: `{'float': 2, 'complex': 2, 'random': 1, 'eval': 1, 'exec': 1, 'compile': 1, 'socket': 1, 'open': 2, 'pow': 1, 'sqrt': 1, 'import': 2}` — every hit belongs to `ast_self_audit`'s own blocklist and AST type-check logic (plus the single `open` call reading `__file__` and the two top-level `import ast` / `import sys` statements).

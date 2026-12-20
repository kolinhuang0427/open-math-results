source: Greg Kuperberg, "Kasteleyn cokernels", Electron. J. Combin. 9 (2002), #R29 (doi:10.37236/1645), arXiv:math/0108150v2 (Jun 25, 2002; v1 Aug 22, 2001; math.CO)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:math/0108150v2, doi:10.37236/1645, OA:W3037073178, Conjecture 13

# Target: Kuperberg `Conjecture 13` (`\label{c:q-1}`, Extended $q=-1$ Phenomenon for Kasteleyn Cokernels)

## Verbatim Primary Statement

From `arXiv:math/0108150v2` (`coker.tex`, sole primary `.tex` file in `tools/.arxiv_cache/eprint/math_0108150.src`; `v1` Aug 22, 2001 — **25.3 yrs old**; `v2` Jun 25, 2002 — **24.5 yrs old**; VoR *Electron. J. Combin.* **9** (2002), #R29, `doi:10.37236/1645`; shared `theorem` counter declared at `L17–24`, item #13 = **Conjecture 13** at `L1338–1348`):

- **Conjecture 13 (`coker.tex` L1338–1348, `\label{c:q-1}`):**
  > If $G$ is $\langle 1\rangle$ or $\langle\rho\rangle$ and if $G' = \langle G,\kappa\rangle$, then
  > $$\mathrm{Sm}(A_{G'}(a,b,c)) = \mathrm{Sm}(M_G(a,b,c)_{-1})^2.$$
  > If $G$ is $\langle\tau\rangle$ or $\langle\rho,\tau\rangle$, and if $G'$ is, respectively, $\langle\kappa\tau\rangle$ or $\langle\rho,\kappa\tau\rangle$, then
  > $$\operatorname{coker} A_G(a,b,c)_{-1} \cong {\operatorname{coker} M_{G'}(a,b,c)}^{\oplus 2}.$$
  > If $G$ is $\langle\tau\rangle$ or $\langle\rho,\tau\rangle$ and if $G' = \langle G,\kappa\rangle$, then
  > $$\operatorname{coker} A_{G'}(a,b,c) \cong \operatorname{coker} A'_G(a,b,c)_{-1}.$$
  > \label{c:q-1}

### Relevant Definitions (`coker.tex`)
- **Self-loops (`L166–167`):** graphs may have self-loops and multiple edges, though self-loops cannot participate in matchings (and an alternating matrix has null diagonal, `L183–185`).
- **Smith normal form (`L219–223`, `L1591–1607`, `\label{th:smith}`):** for a matrix $M$ over a PID $R$ (here $\mathbb{Z}$), $\mathrm{Sm}(M) = AMB$ is diagonal with $\mathrm{Sm}(M)_{i,i} \mid \mathrm{Sm}(M)_{i+1,i+1}$, unique up to units (and stabilization by identity blocks). $\operatorname{coker} M \cong \bigoplus_i R/\mathrm{Sm}(M)_{i,i}$.
- **Alternating Smith normal form (`L243–245`, `L1655–1659`, `\label{th:asmith}`):** for an alternating matrix $A$ over a PID, $\mathrm{Sm}_a(A) = B^T A B$ is block-diagonal with $2\times 2$ blocks $\begin{pmatrix}0 & d_i \\ -d_i & 0\end{pmatrix}$ and $d_i \mid d_{i+1}$.
- **Kasteleyn and Kasteleyn-Percus matrices (`L282–369`):** for a planar graph, a Kasteleyn matrix $A$ is the alternating $\pm 1$ adjacency matrix of a Kasteleyn-flat orientation (odd number of clockwise edges on each finite face); $|\operatorname{Pf} A| = \#\mathrm{PM}(G)$. For a planar bipartite graph, a Kasteleyn-Percus matrix $M$ has sign product $(-1)$ on $4k$-gons and $+1$ on $(4k+2)$-gons (so $+1$ on all hexagons of $Z(a,b,c)$).
- **Quotient graph $Z_G(a,b,c)$ (`L1070–1096`):**
  - If $G = \langle\rho\rangle$ or $\langle\rho,\kappa\rangle$, or if $a, b, c$ are all even and $G = \langle\kappa\rangle$, then $Z_G(a,b,c) = Z(a,b,c)/G$.
  - If $G = \langle\kappa\rangle$ and two of $a, b, c$ are even, $Z(a,b,c)$ has a unique central $\kappa$-invariant edge $e$; $Z_\kappa(a,b,c)$ is obtained by deleting $e$ (keeping its endpoints) and quotienting by $\kappa$.
- **Cube $q$-weighting and matrix naming (`L1155–1165`, `L1282–1285`):** $Z_G(a,b,c; q)$ carries weights for cube $q$-enumeration (as in Figure `f:qz223`, `L1107–1139`, where horizontal edges in consecutive rows carry $1, q, q^2, \dots$ and diagonal edges carry $1$, so every hexagon has alternating weight ratio $q^{\pm 1}$). Replacing $Z$ by $M$ gives a Kasteleyn-Percus matrix (bipartite monogamous); replacing $Z$ by $A$ gives a Kasteleyn matrix (otherwise).

## Gate 1 Novelty Receipt (2026-12-20)

- **Workspace dedup:** `ls targets/` (0 matches), `grep -iE 'kuper|kasteleyn|coker|0108150' RESULTS.md` (1 unrelated match: `arXiv:2603.29978v2` van der Waerden simplicial complex WLP).
- **arXiv refresh:** `tools/arxiv_fetch.py abs math/0108150 --no-cache` and `eprint math/0108150 --no-cache` confirm `v2` (Jun 25, 2002) is latest; sole `.tex` file `coker.tex`; exact counter verified over `L1–1660` (`#13`, `L1338–1348`, `\label{c:q-1}`).
- **`tools/novelty_grep.py "Kasteleyn cokernels"`:** 0 matches across 201 files.
- **`tools/isitsolved_watch.py query`:** `"Kuperberg"` (4 hits, none about Kasteleyn cokernels), `"Kasteleyn"` (1 hit: `IIS-C-0327`, FK maps, unrelated).
- **Citation APIs:**
  - **OpenAlex single-work:** `OA:W3037073178` (`doi:10.37236/1645`), `cited_by_count = 24` (`2026: 7`, `2024: 1`, `2023: 1`, `2022: 1`, `2021: 1`, `2018: 1`, `2017: 3`, `2016: 2`). Note `OA filter=cites:` daily IP `HTTP 429` active.
  - **CrossRef:** `10.37236/1645` (`is-referenced-by-count = 9`, issued `2002-06-24`).
  - **OpenCitations v2:** `9` citers (`2302.07966`, `10.1016/j.jcta.2008.06.007`, `10.1016/j.aam.2017.06.003`, `10.1007/s10801-022-01186-3`, `10.1216/jca-2011-3-4-459`, `10.1016/j.ejc.2016.12.008`, `10.22331/q-2024-04-04-1307`, `10.1142/s0218216517410085`, `10.1016/j.jcta.2016.06.013`).
  - **Semantic Scholar:** `ARXIV:math/0108150` `22/22` citers fetched (paginated, complete). Key 10 arXiv citers fetched & scanned (`1808.09927`, `1602.00166`, `1508.04746`, `1703.01572`, `0811.1983`, `1503.05934`, `1911.08102`, `1008.1426`, `2609.10625`, `2608.13013`): **0** hits on Conjecture 13 / `c:q-1` / $A_\kappa$ / $q=-1$ SNF disproof.
  - **Live arXiv API:** `all:"Kasteleyn" AND all:"cokernel"` (3 hits), `all:"Kuperberg" AND all:"Smith normal form"` (1 hit), `all:"plane partition" AND all:"Smith normal form"` (2 hits), `all:"self-complementary" AND all:"cokernel"` (0 hits) — no resolution of Conjecture 13.
  - **GitHub (`repositories` & `issues`):** `"Kasteleyn cokernels"` (`0` repos, `0` issues); `"0108150" Kuperberg` (`0` repos, `6` unrelated issue noise hits).
  - **Figshare (POST JSON):** `"Kasteleyn cokernels"` (`0`).
  - **Zenodo:** `"Kasteleyn cokernels"` (`3` 2026 records: `24705175` *"The Integer Smith Normal Form of Shifted Pascal and Carlitz Matrices"*, `24705957` *"Integral Smith forms for rectangular Carlitz matrices and obstructions for straight partitions"*, `22065601` *"The c=2 q-Carlitz Smith Form and q-Pascal Matrix Structures"*). Metadata descriptions read: `24705957` proves the ordinary-box cases of **Conjectures 11 and 12** (`c:round`, `c:sqfree`) and straight-partition obstructions to SNF; none mentions Conjecture 13 (`c:q-1`), $\kappa$, $A_\kappa$, or $q=-1$.
  - **Web search:** queries for `"Kasteleyn cokernels" "Conjecture 13"`, `"Kuperberg" "Kasteleyn cokernels" counterexample/erratum`, `"Integral Smith forms for rectangular Carlitz matrices"`, and `"Kasteleyn" "self-complementary" "Smith normal form"` returned no disproof or resolution of Conjecture 13.
- **Disclosed Gate 1 residuals:** `OA filter=cites:` daily IP `HTTP 429` (2026 `OA: 7` citers vs `S2: 2` 2026 citers + `ZN: 3` 2026 preprints — 2+ possible unread 2026 citers pending OA reset); Zenodo `24705175`/`24705957`/`22065601` PDFs/archives not read in full; older non-arXiv citers lacking CrossRef JATS abstracts; `EJC` VoR text not re-fetched independently of `arXiv:math/0108150v2` (which matches VoR journal reference and `Conjecture 13` numbering).

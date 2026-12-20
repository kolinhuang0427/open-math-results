---
source: arXiv:0709.2189v2 (v1 2007-09-14; v2 2009-04-01; J. Combin. Theory Ser. A 116(8):1306-1325, 2009)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:0709.2189
  - arXiv:0709.2189v2
  - arXiv:0709.2189v1
  - doi:10.48550/arXiv.0709.2189
  - doi:10.1016/j.jcta.2009.03.010
---

# Target: Disproof of De Loera–Kim–Onn–Santos's Axial Transportation Polytope Diameter Conjecture (`0709.2189`)

## Primary Source Statement (Exact Verbatim Quote)

**Paper:** Jesús A. De Loera, Edward D. Kim, Shmuel Onn, and Francisco Santos, *"Graphs of Transportation Polytopes"*, `arXiv:0709.2189v1` (14 Sep 2007) / `arXiv:0709.2189v2` (1 Apr 2009, byte-identical to `0709.2189.src`; **19.3 yrs v1 / 17.7 yrs v2**; published in *J. Combin. Theory Ser. A* **116**(8):1306–1325, Nov 2009, `doi:10.1016/j.jcta.2009.03.010`).

**Definition of axial $3$-way transportation polytope (`0709.2189v2.src`, §1 L122–131):**
> \item First, consider the \emph{axial} 3-way 
> transportation polytope: Let $x=(x_1,\dots,x_l)$,
> $y=(y_1,\dots,y_m)$, and $z=(z_1,\dots,z_n)$ be three rational vectors
> of lengths $l$, $m$ and $n$, respectively, with non-negative entries.
> Let $T_{x,y,z}$ be the polytope defined by \emph{1-marginals}; that
> is, the following $l+m+n$ equations in the $l\times m\times n$ real
> variables $a_{ijk}$ ($i=1,\dots,l; j=1,\dots, m; k=1,\dots, n$):
> \[ 0\le a_{i,j,k}, \forall i,j,k\qquad \sum_{j,k} a_{i,j,k} = x_{i}, \forall
> i\qquad \sum_{i,k} a_{i,j,k} = y_{j}, \forall j\qquad \sum_{i,j}
> a_{i,j,k} = z_{k}, \forall k.  \label{eq:1marginals} \]

**Definition of non-degenerate (`0709.2189v2.src`, §1 L174–177):**
> be \emph{non-degenerate}.  By this we mean that the polytope is simple (i.e., every vertex is adjacent to dimension many other vertices) and it is of maximal possible dimension (that is, dimension $lmn-l-m-n+2$ for $l \times m \times n$ axial transportation polytopes, and

**Conjecture (`0709.2189v2.src`, §2 L798–803, shared-counter `Conjecture 2.9`):**
> \begin{conjecture}
>   If $P$ is a non-degenerate $l \times m \times n$ axial
>   transportation polytope ($l, m, n \geq 3$), then the diameter of its
>   graph $G(P)$ is equal to $f - d$, where $d = lmn - l - m - n + 2$ is
>   the dimension and $f$ is the number of facets of $P$.
> \end{conjecture}

## Non-Claims
- We do **not** claim anything about the Hamiltonian-cycle conjecture for non-degenerate $m \times n$ transportation polytopes (`L793–796`).
- We do **not** claim a violation of the Hirsch upper bound $\mathrm{diam}(G(P)) \le f - d$ (our counterexample satisfies $\mathrm{diam}(G(P)) = 6 < 7 = f - d$, disproving the conjectured *equality*).
- We do **not** dispute the paper's quadratic diameter upper bound theorem or its counterexamples to Yemelichev–Kovalev–Kravtsov.

## Gate 1 Novelty Receipt (`2026-12-20`)
- **Dedup:** `ls targets/ | grep -iE 'deloera|loera|0709\.2189|axial|transport'` → only `deloera-2610.42038-conj1` (unrelated); `grep` in `RESULTS.md` → only `find-1409.7638` circuit diameter hierarchy (unrelated).
- **Local tools:** `tools/novelty_grep.py` → `0` lines across `0/191` files; `tools/isitsolved_watch.py query "0709.2189"` → `{}`; `"transportation polytope"` → `2` unrelated hits (Alexandersson, Erdős #677).
- **arXiv version check:** `tools/arxiv_fetch.py abs 0709.2189 --no-cache` and `eprint 0709.2189v2 --no-cache` confirm `v2` (2009-04-01) is the latest version and byte-identical to `0709.2189.src`.
- **Citation APIs:**
  - `OpenAlex`: `HTTP 429` (daily IP rate limit active).
  - `Semantic Scholar`: `ARXIV:0709.2189` → `HTTP 429`.
  - `Crossref`: `10.1016/j.jcta.2009.03.010` → `is-referenced-by-count = 30` (*J. Combin. Theory Ser. A* **116**(8):1306–1325, Nov 2009).
  - `OpenCitations`: `HTTP 200`, `31` citations — titles + available Crossref JATS abstracts checked for all `27` DOI-bearing citers (incl. Kim–Santos `2010`, Borgwardt–De Loera–Finhold `2018`, Borgwardt–Finhold–Hemmecke `2017`, Santos `2013`, Hähnle/Bonifas et al. `2014`, Dadush–Huiberts `2020`, `2024` *DCG*/*IMRN*); `0` mention disproving Conjecture 2.9 (`4` undated/no-DOI OC entries left for Gate 2 `S2` check).
  - `Kim–Santos` `arXiv:0907.1186.src` inspected directly: zero mention of `0709.2189` or `diam = f - d`.
- **Code/Data/Preprint archives:**
  - `GitHub`: `search/issues` `"0709.2189"` → `0`, `"axial transportation polytope"` → `0`; `search/repositories` → `0`, `0`.
  - `Figshare` (POST JSON): `"0709.2189"` → `10` fuzzy numeric matches (unrelated); `"axial transportation polytope"` → `0`.
  - `HexagonMath`: `"0709.2189"` → `0`; `"axial transportation polytope"` → `0`.
  - `Zenodo` (quoted): `"0709.2189"` → `0`; `"axial transportation polytope"` → `0`.
- **Web searches:** `search_web` on `0709.2189`, `"Conjecture 2.9" "axial" "transportation"`, `"axial transportation polytopes" diameter "f - d"`, Kim–Santos *Update on the Hirsch Conjecture*, and Borgwardt–De Loera–Finhold *Hierarchy of circuit diameters* — `0` hits reporting a disproof.
- **Disclosed residuals:** `OA 429`, `S2 429`, `4` no-DOI OC entries, paywalled *JCTA* `10.1016/j.jcta.2009.03.010` PDF and `2024` book `10.1017/9781009257794`.

# Gate 2 Independent Novelty Check — `bouchet-ejc1492-linear-tight-2matroid`

- **Verdict:** **`PASS`** (0 direct prior-art hits; **close near miss `arXiv:1811.04728v2` disclosed prominently for Gate 3**; **Gate 3 exclusion:** `watch-3` is excluded from Gate 3 on this target)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T15:46:23Z`
- **Target:** `targets/bouchet-ejc1492-linear-tight-2matroid/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** André Bouchet and Bill Jackson, *"Parity Systems and the Delta-Matroid Intersection Problem"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **7** (2000), **#R14**, pp. 1–23, `doi:10.37236/1492`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r14` (Diamond OA, submitted Feb. 16, 1998, accepted Sep. 3, 1999; §8 p. 17 open converse: whether every linear tight 2-matroid is representable by a skew-symmetric zero-diagonal matrix over the same field $\mathbb{F}$).

## 1. Local Dedup, Citation Graph & Errata (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `targets/` dedup: `['bouchet-ejc1492-linear-tight-2matroid', 'jackson-1512.03127-brandt-inverse-membership', 'jackson-1994-depth3-ac0-mq-uniform']` (unrelated).
- **Crossref (`CR`, `10.37236/1492`):** `HTTP 200`, `refs_in=0`, `update_to=None` (no erratum/corrigendum/retraction).
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1492`):** `HTTP 200`, `count=0`.
- **Semantic Scholar (`S2 DOI:10.37236/1492`):** `HTTP 200`, **`count=9`** (matching author note `notes/novelty-scout-2.md`):
  1. `2026` Wang & Yan, `arXiv:2612.16986` (*Counterexamples to a conjecture of Bouchet on the diameter of even delta-matroids*) — scanned below.
  2. `2024` Ellingham & Ellis-Monaghan, `arXiv:2404.00325` / `10.1016/j.ejc.2025.104133` (*Bi-eulerian embeddings*) — scanned in author note, clean; dup entry #9 `CorpusId:285473171`.
  3. `2010` Brijder & Hoogeboom, `arXiv:1010.4497` / `10.1137/110854692` (*Nullity and Loop Complementation for Delta-Matroids*) — scanned below.
  4. `2006` David G. Wagner, `arXiv:math/0602648` / `10.1007/S00026-008-0348-Z` (*Mason's Conjecture*) — scanned in author note, clean; dup entry #7 `CorpusId:250389196`.
  5. `2006` Feder & Ford, `10.1137/S0895480104445009` (*Bipartite Boolean CSP through Delta-Matroid Intersection*, `CLOSED`) — **G3 residual**.
  6. `2005` Geelen & Iwata, `10.1007/s00493-005-0013-7` (*Matroid Matching Via Mixed Skew-Symmetric Matrices*, `CLOSED`) — **G3 residual**.
  7. `2014` Brijder & Hoogeboom, `CorpusId:211039425` (*The Interlace Polynomial and the Tutte-Martin Polynomial*) — see `arXiv:1010.4678v6` scanned below.
- **`S2 ARXIV:1811.04728`:** `HTTP 429` (stopped immediately without retry; **G3 residual**).

## 2. Independent Full-Text `PDFKit` Scans (`5` OA PDFs / `108` pp. / `309,328` B UTF-8 / `300,019` chars)

| Key | Source | Pages | UTF-8 B (chars) | Findings |
|---|---|---:|---:|---|
| `brijder_1811_04728` | `arXiv:1811.04728v2` (Robert Brijder, Sep. 23, 2019, *Characterizing $(0, \pm 1)$-matrices with only even-rank principal submatrices in terms of skew-symmetry*) | `3` | `8,056` (`7,649`) | **CLOSE NEAR MISS (not a collision):** characterizes *general (not necessarily symmetric)* $(0, \pm 1)$-matrices over any field whose principal submatrices all have even rank (skew-symmetric up to $\pm 1$ row/col scaling), and remarks on p. 3 that dropping $\{0, \pm 1\}$ fails for general non-symmetric matrices. Does **not** restrict to *symmetric* matrices over arbitrary $\mathbb{F}$, does **not** use the bipartite odd-cycle argument, and does **not** cite Bouchet–Jackson (`1492`) or linear tight 2-matroids. |
| `wang_2612_16986` | `arXiv:2612.16986v1` (Wang & Yan, Dec. 10, 2026) | `19` | `36,203` (`35,539`) | Orthogonal Euler circuits / odd-component bound / diameter of even delta-matroids; `0` symmetric-even-to-skew-symmetric converse. |
| `brijder_1010_4497` | `arXiv:1010.4497v5` (Brijder & Hoogeboom, Nov. 30, 2012) | `15` | `52,932` (`50,929`) | Notes zero-diagonal skew-symmetric $\implies$ even delta-matroid (`[4, Thm 4.3.3]`); `0` proof of symmetric-even $\implies$ skew-symmetric converse. |
| `brijder_1010_4678` | `arXiv:1010.4678v6` (Brijder & Hoogeboom, *Interlace Polynomials for Multimatroids and Delta-Matroids*) | `35` | `96,516` (`91,835`) | Recalls equivalence between tight 2-matroids and even delta-matroids; `0` symmetric-even $\implies$ skew-symmetric converse. |
| `hx_2612_04675` | `hexagon:2612.04675v1` (Dec. 2026, *Weighted Linear Delta-Matroid Intersection*) | `36` | `115,621` (`114,067`) | Cites Bouchet 1987 only; `0` hits on `jackson`, `1492`, `2-matroid`, `even rank`, `symmetric matrix`. |

## 3. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `2` unrelated slugs (`readability-fixed-k-bipartite-reduction`, `readability-three-bipartite-np-complete`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1492'=0`, `'v7i1r14'=0`, `'Parity Systems and the Delta-Matroid'=0`; `'Bouchet Jackson'` & `'tight 2-matroid'` matched `IIS-C-4030` (`2612.16986`, scanned clean above).
- **`lefttosolve.com` (`LTS`):** broad unrelated hits (`20`/`1`/`20`/`30`/`30`).
- **`hexagonmath.org` (`HX`):** `0/0/0/0` + `1` on `'delta-matroid intersection'` (`2612.04675v1`, scanned clean above).
- **Figshare (`FS`), Zenodo (`ZN`), HAL, DataCite (`DC`), GitHub (`GH`):** `FS` unrelated/`0`; `ZN` exact `0/0/0/0/0`; `HAL 0/0/0/0/0`; `DC` `0/0/0/0` + `1` (`2612.16986`, scanned above); `GH` exact `0` (`"tight 2-matroid" "Bouchet"=0`, broad `"2-matroid" "skew-symmetric"` / `"tight 2-matroid"` unrelated).
- **`arXiv API` (`4` queries):** `all:"2-matroid" AND all:"tight"` (`2`: `2612.16986v1`, `1010.4678v6`, both scanned above); `all:"linear tight" AND all:"matroid"=0`; `all:"symmetric" AND all:"skew-symmetric" AND all:"even rank" AND all:"bipartite"=0`; `all:"Bouchet" AND all:"Jackson" AND all:"delta-matroid"` (`1`: `2612.16986v1`).
- **`search_web` (`12` queries):** surfaced `arXiv:1811.04728v2` (scanned in full above) and confirmed Bouchet 1988 (`[3]`), Geelen–Iwata–Murota 2003, Geelen–Iwata 2005 — `0` direct statements of the symmetric-even-to-skew-symmetric bipartite sign-flip converse for linear tight 2-matroids found.

## 4. Disclosed Residuals (for Gate 3) & G1 Nits

- **G3 residuals:**
  1. **`arXiv:1811.04728v2` (Brijder 2019) follow-ups/journal version:** `S2 ARXIV:1811.04728` returned `HTTP 429` (stopped) — Gate 3 should check its published journal version and citers (specifically whether any paper extended it to arbitrary-field symmetric matrices or cited Bouchet–Jackson `1492`).
  2. **`OpenAlex`:** NOT called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
  3. **Closed full texts (not bypassed):** `Feder–Ford (2006)` (`10.1137/S0895480104445009`), `Geelen–Iwata (2005)` (`10.1007/s00493-005-0013-7`), `Bouchet (1988)` (*Representability of $\Delta$-matroids*, `[3]`), and `Geelen–Iwata–Murota (2003)` (*JCTB* 88:377–398).
  4. **`DBLP` / `ECCC`:** anti-bot / maintenance (not bypassed).
- **G1 tiny non-blocking nits (`check-check-1.md`):** `PROOF.md:98` (`8/9` pairs omitting `(7,3)`) and `PROOF.md:99` (`3`-matrix sample + `k22`).

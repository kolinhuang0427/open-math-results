# Gate 3 Independent Novelty Audit — `fon-der-flaass-ejc1248-transversal-dist`

- **Verdict:** **`PASS`** (0 prior-art hits; Gate 3 independence satisfied: Gate 2 by `watch-3`, Pass-1/2 blind audit by `audit-5`)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T15:32Z` (sweep executed `2026-12-25T15:27:52Z–15:31:07Z`)
- **Target:** `targets/fon-der-flaass-ejc1248-transversal-dist/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** D. Fon-Der-Flaass, *"Local equivalence of transversals in matroids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **3** (1996), **#R24**, pp. 1–7, `doi:10.37236/1248`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r24` (Diamond OA; VoR PDF p. 1 header verified via `PDFKit`: Submitted May 21, 1996; Accepted August 2, 1996).

## 1. Local Dedup, Citation Graph & Primary-Text Check (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`targets/*/TARGET.md` dedup:** `3` substring hits — `fon-der-flaass-ejc1248-transversal-dist` (self), `erdos-644` (Erdős–Fon-Der-Flaass–Kostochka–Tuza 1992 hypergraph two-point transversals, distinct), and `lucier-cs0409023-proximity-inversion` (Fon-Der-Flaass 1998 proximity inversion, distinct).
- **`tools/novelty_grep.py` (337 lines):** checked all non-`u5n` matches (`u5n/fon-der-flaass-conjecture` and `PalomarArchive/u5n--fon-der-flaass-palomar--0865a209ea58` are Turán `(3,4)`-graphs, distinct); `formal_conj_commits` = Kourovka 8.77 (SRG `(λ=0, μ=2, k>10)`, distinct); `cslib` = `NashWilliamsAndRadoTransversal` / `MatroidSecretary` / `TransversalSecretary` (distinct); `solved-conjectures` `rota-flag-block-tilings/TRANSVERSAL-REPAIR.md` = Rota's basis conjecture (packing `n` bases into disjoint transversal bases, distinct); `hexagon` snapshots = Ouahchi 3-graphs, Latin transversals, independent graph transversals, gauge transversality (all distinct). `0` real collisions.
- **Crossref (`CR`, `10.37236/1248`):** `HTTP 200`, `is-referenced-by-count=0`, `update_to=None`, `updated_by=None`, `published_online=1996-08-02`, `relation={}` (no erratum/corrigendum/retraction).
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1248`):** `HTTP 200`, `count=0`. **OC Meta v1:** `HTTP 200`, `0` records.
- **Semantic Scholar (`S2 DOI:10.37236/1248`):** `HTTP 200`, `citationCount=1` (`MAG:1569211226`, `DBLP:journals/combinatorics/Fon-Der-Flaass96`, `CorpusId:8356124`) — sole citer Hein–Eisert–Briegel (2004), *"Multiparty entanglement in graph states"*, *Phys. Rev. A* 69, 062311 (`arXiv:quant-ph/0307130`, already `PDFKit`-scanned clean in G2: `22` pp., `90,175` B UTF-8, `87,795` chars, bibliography `[38]` only). Subsequent `S2` `search_exact` returned **`HTTP 429`** -> **stopped `S2` immediately** (remaining 4 `S2` queries skipped).

## 2. Full-Text `PDFKit` Scans (`extract_bin`)

3 PDFs scanned in Gate 3 (**`46` pp., `153,778` B UTF-8, `149,516` norm chars**; combined G2+G3 across `4` distinct PDFs = **`68` pp., `243,953` B UTF-8, `237,311` norm chars**):

| Doc | Pages | UTF-8 B | Norm chars | Key hits & verdict |
|---|---:|---:|---:|---|
| `vor_fdf96.pdf` (E-JC VoR `v3i1r24`) | 7 | 15,176 | 14,772 | Confirmed p. 1 dates (Submitted May 21, 1996; Accepted Aug. 2, 1996), §3 pp. 5–6 conjectures (first conjecture: finiteness of $f(n)$, disclaimed in `TARGET.md`; second conjecture: $f(n) \le 2^n - 1$, *"not supported by any evidence, and is much more dubious than the first one"* — exact target). `0` embedded erratum/addendum. |
| `ax_0911_1571.pdf` (`arXiv:0911.1571v2`, *On Local Equivalence, Surface Code States and Matroids*, Apr. 2010) | 13 | 63,205 | 60,819 | `disprov:1` = Ji et al. disproving the quantum LU-LC stabilizer conjecture; `flaass:0`, `fon-der:0`, `1248:0`, `r24:0`, `local replacement:0`, `locally equivalent:0`. Unrelated. |
| `ax_1601_03710.pdf` (`arXiv:1601.03710v5`, *Rowmotion and generalized toggle groups*, May 2018) | 26 | 75,397 | 73,925 | `flaass:14` = Cameron–Fon-Der-Flaass 1995 toggle groups only; `transversal:0`, `local equiv:0`, `1248:0`, `r24:0`, `1996:0`. Unrelated. |

## 3. Mandatory Registries, GitHub, `arXiv` & Web (Closed Both G2 `DataCite` Timeouts!)

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `8` URLs matching `matroid`/`transversal` (`matroid-reconstruction-fails`, `ryser-latin-transversals`, `sweep-acycloids-not-oriented-matroids` — blueprints/results/walkthroughs), `0` relevant hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1248'=0`, `'0307130'=0`, `'Fon-Der-Flaass'` (`IIS-O-2207` Kourovka 8.77, `IIS-C-1470` Turán `(3,4)` density 4/9 — both distinct).
- **`lefttosolve.com` (`LTS` API, exact title inspection):** `'37236/1248'=0`; `'Fon-Der-Flaass'=18` (all fuzzy van der Waerden / Van der Pol / van der Schaft / `Der_k` hits); `'local equivalence of transversals'=2` (`mo-212004`, `mo-338768` — groupoids/orbifolds); `'locally equivalent transversals'=5` (`mo-212004`, `mo-422851`, `mo-309920`, `arxiv-1812.10586`, `mo-447186` — unrelated); `'matroid transversal'=5` (`mo-446097`, `mo-97825`, `mo-336535`, `mo-129961`, `mo-472465` — unrelated).
- **`hexagonmath.org` (`HEX` API):** `0` on `37236/1248`, `v3i1r24`, `local equivalence of transversals`, `locally equivalent transversals`, `matroid transversal`; `1` on `Fon-Der-Flaass` (`hexagon:2612.03388v1`, Turán `(3,4)` bounds, distinct).
- **`HAL` API:** `0/0/0/0/0` (`"10.37236/1248"`, `"v3i1r24"`, `"Fon-Der-Flaass" matroid`, `"local equivalence of transversals"`, `"locally equivalent transversals"`).
- **`Zenodo` (`ZN` API, exact boolean queries):** `0` on `"10.37236/1248"`, `"v3i1r24"`, `"Local equivalence of transversals"`, `"locally equivalent transversals"`, `"local equivalence" AND transversals`; `"Fon-Der-Flaass"` exact = `8` total (all inspected: `24522465` rectangles, `25101124`/`25168562`/`25128487` `(7,2)`/`(8,2)` hypergraph two-point transversals, `25564334`/`24508905` Turán `(3,4)`, `21419285` permutation-group synchronization citing Cameron–Fon-Der-Flaass, `24734167` Cayley graphs/almost bent functions — all distinct).
- **`Figshare` (`FIG` API):** `Fon-Der-Flaass=0`; fuzzy top-10 on `10.37236/1248` / `local equivalence of transversals` / `locally equivalent transversals` = biomedical/structural/engineering noise (`0` math matches).
- **`DataCite` (`DC` API — G2 timeouts CLOSED, all `HTTP 200`):**
  - `"10.37236/1248"`: `total=0`
  - `"Local equivalence of transversals"`: **`total=0`** (G2 timeout closed!)
  - `"locally equivalent transversals"`: `total=0`
  - `"Fon-Der-Flaass" "transversals"`: **`total=4`, ALL 4 returned** (G2 4th-hit timeout closed!): `10.5281/zenodo.25128487` & `25128486` (Agustin, *A Symmetric Difference Criterion for Two-Point Transversals*), `10.5281/zenodo.25101123` & **`25101124`** (Xiang, *Kernel-Verified Transversal Upper Bounds for Uniform Hypergraphs with Properties (7,2) and (8,2)* — Erdős #644, distinct).
  - `"Fon-Der-Flaass" "matroid"`: `total=2` (`10.5281/zenodo.21419284` & `21419285`, Carles Marín Muñoz, permutation-group separation/synchronization in Lean 4 — desc verified live, distinct).
- **`GitHub` (`GH` API, rem `6–9`):** `0` on `repos_fdf`, `repos_leqt`, `issues_doi`, `issues_r24`, `issues_leqt`, `issues_fdf_mat`.
- **`arXiv` API (`6` queries, all `HTTP 200`):** `all:"Fon-Der-Flaass" AND all:"matroid"=1` (`1601.03710v5`, scanned clean); `all:"Fon-Der-Flaass" AND all:"transversal"=0`; `all:"local replacement" AND all:"transversal"=0`; `all:"transversal" AND all:"matroid" AND all:"locally equivalent"=1` (`0911.1571v2`, scanned clean); top-10 of `all:"local equivalence" AND all:"transversals"` & `all:"locally equivalent" AND all:"transversal"` = only `0911.1571v2` + unrelated physics/geometry/quantum papers.
- **`search_web` (`8` queries) — Critical False-Positive Cleared:**
  - Investigated a Cambridge Core snippet citing **J. Robert Johnson** as having *"disproved a Fon-Der-Flaass conjecture"*: verified primary citation **J. Robert Johnson (2004)**, *"A Disproof of the Fon-der-Flaass Conjecture"*, *Combin. Probab. Comput.* 13(2):195–201, `doi:10.1017/S0963548303005960` — disproves Fon-Der-Flaass's conjecture on **Baranyai 1-factor partitions of complete 3-graphs** (fails at $n=12$), **completely unrelated** to the 1996 matroid transversal distance conjecture $f(n) \le 2^n - 1$.
  - Remaining queries (`"local equivalence of transversals" matroid -quantum ...`, `"Fon-Der-Flaass" 1996 matroids "f(3)" OR "f(n)" OR "2^n"`, `"locally equivalent" "transversals" matroid ...`, `"Local equivalence of transversals" "2^n" OR "disproved" ...`) surfaced `0` prior refutations of $f(n) \le 2^n - 1$ or proofs of $f(3) \ge 9$ (note: Gemini `search_web` summaries conflated the paper's exponential lower bound $f(n) \ge c \cdot 2^{n/2}$ with "refuting a polynomial bound"; VoR PDF p. 6 confirms $f(n) \le 2^n - 1$ is explicitly conjectured and open in the paper).

## 4. Disclosed Residuals

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`); post-reset spot check of `10.37236/1248` citers and author D. G. Fon-Der-Flaass recommended for the 1996 literature record (note: `CR=0`, `OCv2=0`, `S2=1`).
2. **`S2` keyword/hop-2 searches:** stopped on `HTTP 429` at `search_exact` after `DOI:10.37236/1248` succeeded (`1` citer, already scanned in G2).
3. **`DBLP` / `ECCC`:** anti-bot PoW / maintenance (not bypassed).
4. **Scope check:** `TARGET.md` cleanly disclaims the first p. 5 conjecture (finiteness of $f(n)$), exact value of $f(3)$, minimality, and simple pairwise-disjoint $n=3$ witnesses (the 9-element disjoint presentation has 3 parallel pairs).

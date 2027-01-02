# Gate 2 Independent Novelty & Literature Check — `eguia-soulignac-dmtcs2015-disimplicial-elim`

- **Checker:** `watch-2` (independent of author `scout-2`; `watch-2` is excluded from Gate 3 on this target; blind to `PROOF.md` and `verify.py` — read `TARGET.md` only)
- **Timestamp (UTC):** `2027-01-01T23:38:05Z`
- **Target:** Martiniano Eguía and Francisco J. Soulignac, *Disimplicial arcs, transitive vertices, and disimplicial eliminations*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) **17**(2):101–118, 2015 (`doi:10.46298/dmtcs.2131`, `arXiv:1403.1628v1`, OpenAlex `W1854104494`), **Section 6, p. 116** (*"So, the recognition of perfect disimplicial elimination remains open."*).
- **Verdict:** **`G2_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W1854104494&include_xpac=true&per-page=200`); exact live `X-RateLimit-Remaining` (`OA_rem`) = **`699`** (single-ID/DOI lookups were `cu=0`, `700` -> `699`).

## Deduplication, Tracker & Primary-Source Checks

- **Independence:** Zero prior `watch-2` touches on `eguia-soulignac-dmtcs2015-disimplicial-elim` (`watch/logs/watch-2.md`: `0` hits).
- **Local dedup:** `RESULTS.md` (`0` hits for `eguia`/`soulignac`/`dmtcs.2131`/`1403.1628`/`disimplicial`/`bisimplicial` except the unrelated `eguia-dmtcs626-dom-arboricity-bound`), `targets/` (no duplicate slug; confirmed strictly distinct from `eguia-dmtcs626-dom-arboricity-bound` [*DMTCS* **15**(1):55–74, 2013, hereditary biclique-Helly domination digraph arboricity bound] and `gst-1210.7269-star-chordal` [star/biclique coloring]), `../open-conjectures/` (`0` hits).
- **External trackers:** `isitsolved_watch.py` (`disimplicial`, `Soulignac`, `bisimplicial`: all `{}`), `https://eulersolve.org/` (`HTTP 200`, `41,050` B, `0` hits), GitHub repo search (`"disimplicial"`, `"1403.1628"`, `"dmtcs.2131"`: all `total=0`), Zenodo (`"disimplicial"`: `0`).
- **Primary source & VoR integrity:**
  - `https://dmtcs.episciences.org/2131`: `HTTP 200`, `159,550` B, `0` hits for `errat`/`corrigend`/`retract`/`withdrawn`, `fpsac=0` (regular *DMTCS* journal article, NOT FPSAC), `hal-authorisation=8`, `cc-by=0` (matching `TARGET.md`'s license disclosure; OpenAlex records `license: cc-by`, VoR p. 1 footer reads `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`).
  - Fresh VoR PDF (`349,757` B, `18` pp.): SHA-256 `c952377e545c53c2b05af3d59a3d310c3ca65abaeab5464db98890115195f649` (exact match with `TARGET.md`). Verified p. 1 metadata/footer and §6 p. 116 verbatim quote (including printed `G \ V(S)` typo and Fig. 3 caption) directly in the PDF.
  - `arXiv:1403.1628v1` confirmed sole/latest version via `tools/arxiv_fetch.py` (submitted `2014-03-07`, `cs.DM`).

## Citation Indices, arXiv & Literature Search

- **OpenAlex (`W1854104494`):** `cited_by_count=0`, `is_retracted=False` (`cu=0`, `OA_rem=700`). Plain `filter=cites:W1854104494&include_xpac=true&per-page=200` returned **`meta.count=0, retrieved=0`** (`cu=1`, **`OA_rem=699`**).
- **CrossRef:** `0` citers, `update-to=None` on `10.46298/dmtcs.2131` (arXiv DOI `404`).
- **OpenCitations v2:** `0` citers on both `10.46298/dmtcs.2131` and `10.48550/arXiv.1403.1628`.
- **Semantic Scholar:** `0/0` citers on `10.46298/dmtcs.2131` (arXiv DOI `404`).
- **HAL API:** `numFound=1` (`hal-01349046`, the 2015 paper itself).
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:disimplicial`: `1` (`1403.1628v1` itself).
  - `all:bisimplicial`: `total_results=35`, top `15` titles screened (incl. Chudnovsky–Maier `2610.19093v1` on bisimplicial minimal separators, even-hole-free graphs, and bisimplicial sets/manifolds — all distinct from directed disimplicial elimination).
  - `au:Soulignac AND all:digraph`: `3` entries in tail (`2202.10527v3` UCA models, `1403.1628v1`, `1103.3732v1` Helly circular-arc — all unrelated to PDED recognition).
  - `all:"chordal bipartite digraph" OR all:"simplicial arc"`: `0`.
- **Web searches (6 queries):**
  - `"disimplicial" OR "perfect disimplicial elimination"` (returns only Eguía–Soulignac 2015 and `lawcg.mat.br` slide link).
  - `"bisimplicial elimination digraph" OR "chordal bipartite digraph" OR "simplicial arc elimination" OR "dicomparability" "elimination"` (returns only Eguía–Soulignac 2015 and undirected bipartite papers).
  - `"Eguía" "Soulignac" "disimplicial" OR "dmtcs.2131" OR "1403.1628"` (no follow-up).
  - `"perfect elimination bipartite" OR "bisimplicial edge" "NP-complete" ...` and `"perfect elimination bipartite" "recognition" "NP-complete" OR "polynomial" OR "open"`: **confirmed undirected PEB recognition is in $\mathrm{P}$** (Goh–Rotem 1982, Bomhoff 2011, Eguía–Soulignac 2015 §6 p. 116), because Golumbic–Goss (1978) proved any maximal bisimplicial elimination is perfect — hence undirected PEB does *not* preempt directed PDED (where Fig. 3 breaks the greedy property).
  - `"bisimplicial elimination" "recognition" ...` and `"zero fill-in" "digraph" "NP-complete" OR "perfect elimination digraph" "diclique"`: Chudnovsky–Maier (2026) solves bisimplicial minimal separators (distinct); Rose–Tarjan (1978) covers minimum fill-in vertex elimination (distinct); no prior PDED recognition result found.
  - `"Martiniano Eguía" OR "Francisco J. Soulignac" 2015..2026 "disimplicial" OR "diclique" OR "elimination"`: returns only the 2015 paper itself.

## Inaccessible / Unscanned Residuals (Disclosed)

- **`zbMATH` API:** `SSL: CERTIFICATE_VERIFY_FAILED` (self-signed certificate in chain; **not bypassed**).
- **`dblp.org`:** Anubis JS PoW (skipped / not bypassed).
- **Partial / unfetched items:** `20` older/lower-ranked `arXiv` entries in `all:bisimplicial` beyond top `15` (`total_results=35`), `lawcg.mat.br` slide deck (unfetched), Soulignac (2010) PhD thesis and Eguía (2013) Licentiate thesis (both predate the 2015 paper, not re-read), and any non-citing literature using non-standard terminology.
- **Directory hygiene:** Zero `__pycache__` under `targets/eguia-soulignac-dmtcs2015-disimplicial-elim`.

# Gate 3 Novelty & Pre-Promotion Check — `bonnet-sikora-ipec2015.319-graph-motif-mis`

- **Verdict:** **`G3_PASS`**
- **Checked (UTC):** `2027-01-02T02:10:52Z`
- **OpenAlex credits:** `oa_cr=2` billed (`filter=cites:W4391526187&include_xpac=true&per-page=200` for *IPEC 2015* + `filter=cites:W1943258494&include_xpac=true&per-page=200` for merged *DAM 2017* + `arXiv:1503.05110`), `3` free single-DOI lookups (`W4391526187`, `W1943258494` ×2), live **`x-ratelimit-remaining: 666`**.
- **Blindness & hygiene:** Independent check against primary VoR, cached accepted manuscript, citation graphs, OA PDFs, arXiv API (via `tools/arxiv_fetch.py`), web search, local dedup, and watch snapshots. Did not read `PROOF.md`, `AUDIT.md`, or Gate 2 notes. Did not edit `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, or `RESULTS.md`. No `git`/`gh` commands run.

## 1. Primary VoR, Accepted Manuscript & Target Artifact Verification

- ***IPEC 2015* VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol043-ipec2015/LIPIcs.IPEC.2015.319/LIPIcs.IPEC.2015.319.pdf` (`HTTP 200`, `578,777` B, `12` pp., `41,065` chars). SHA-256 `1f7e50924609167394e239da66f53b9bd236dfb4f63be24b04e25aa75f97543a` (exact match to `TARGET.md`).
- **Authors & venue:** Édouard Bonnet (MTA SZTAKI) and Florian Sikora (PSL, Université Paris-Dauphine, LAMSADE), *IPEC 2015*, *LIPIcs* **43**:319–330. Journal version: *Discrete Applied Mathematics* **231** (2017), pp. `78–94` (`doi:10.1016/j.dam.2016.11.016`).
- **License:** Visually verified PDF p. `1` footer: `© Édouard Bonnet and Florian Sikora; licensed under Creative Commons License CC-BY`; DataCite (`HTTP 200`, `citCount=0`) lists `Creative Commons Attribution 3.0 Unported license` (`cc by 3.0`).
- **Errata & verbatim quote:** Dagstuhl landing page `HTTP 200` has `0` matches for `errat`/`corrig`/`retract`/`withdraw`/`addend`; OpenAlex `is_retracted: False`. Visual inspection of PDF p. `11` (printed p. `329`, Section 5) confirms verbatim: *"Figure 1 sums up the parameterized complexity landscape of Graph Motif with respect to structural parameters. For parameter maximum independent set the complexity status of Graph Motif remains unknown. Even when the problem is in FPT, polynomial kernels tend to be unlikely; be it for the natural parameter even on comb graphs or for the vertex cover number or the distance to clique. Is it the case for parameter cluster editing number?"* Cached `arXiv:1503.05110v3` (`24` pp., `89,784` chars, §5 p. `21`) confirms Q2 remains open in the *DAM 2017* accepted manuscript.
- **`verify.py` SHA-256:** `ad29bf91a6e375fceeef9f90eb378e0bde7b23e125fc0ba6953d4d89e1905de` (`sha8=ad29bf91`, unchanged).

## 2. Citation Graphs, OA PDFs, arXiv, Web & Local Dedup

- **OpenAlex (`oa_rem=666`):**
  - `W4391526187` (*IPEC 2015*): `3/3` returned (`0` delta: *DAM 2017* self, *CALDAM 2017* Das–Enduri–Misra–Reddy, *JGAA 2020* Fertin–Komusiewicz).
  - `W1943258494` (merges *DAM 2017* and `arXiv:1503.05110`): `30/30` returned (`0` delta).
- **Semantic Scholar (`S2`):** *DAM* `HTTP 200`, `22/22` citations; *IPEC* `HTTP 404`.
- **Crossref (*DAM*):** `HTTP 200`, `is-referenced-by-count=14`. **DataCite (*IPEC*):** `HTTP 200`, `citCount=0`, `cc by 3.0`. **OpenCitations `OCv2`:** `HTTP 404` on both DOIs.
- **Full-text OA PDF scans (`7` PDFs, `309` pp., `983,881` chars, `0` collisions):**
  1. **Fertin–Komusiewicz, *CPM 2016*** (`LIPIcs.CPM.2016.7`, `12` pp., `42,991` chars): dual parameter `|V| - |M|`; `0` cluster-editing hits.
  2. **Gavenčiak–Koutecký–Knop, *IPEC 2018.21*** (`16` pp., `45,548` chars): IP miniatures; cites *DAM 2017* in refs only.
  3. **Italiano–Konstantinidis–Papadopoulos, *WALCOM 2023*** (`hal-04385361`, `13` pp., `37,404` chars): Cluster Deletion; cites *DAM 2017* in refs only.
  4. **Kaski–Lauri–Theis, *SEA 2018.28*** (`19` pp., `64,336` chars): multilinear sieving engineering; `0` kernel/cluster hits.
  5. **2018 French PhD thesis** (`hal-02081176`, *Graphes complexes en biologie*, `131` pp., `369,202` chars, Sikora on jury): checked `noyau`, `kernel`, `cluster`, `édition`, `compression`, `cross-compos`, `composition croisée`; studies `Maximum Colorful Arborescence`, `0` cluster-editing kernel bounds.
  6. **Knop–Koutecký–Masařík–Toufar, *LMCS* `15(4:12)` (2019)** (`lmcs.episciences.org/5934/pdf`, `32` pp., `95,415` chars): treewidth/neighborhood diversity metatheorems; `0` cluster-editing hits.
  7. **Lampis (2022) HDR** (`tel-03848575`, cached `86` pp., `328,985` chars): cites *DAM 2017* as co-chromatic FPT only.
- **arXiv (`tools/arxiv_fetch.py`, `2` queries + `2` abstracts, all `RC=0`):** `0` (`"Graph Motif"` + `"cluster editing"`), `0` (`"On Structural Parameterizations of Graph Motif"`). Abstracts checked: `1908.03870` (Fertin–Komusiewicz dual parameter) and `2609.14113` (Matching-Match on spiders) — `0` collisions.
- **HAL:** `HTTP 200`, `5` hits (`2` self + `3` pre-2015). **Zenodo:** `HTTP 429` (not retried).
- **Web (`8` queries, `2015–2027`, incl. Bonnet 2014 PhD / 2024 HDR, Sikora 2011 PhD, Das–Enduri–Misra–Reddy *CALDAM 2017*, cluster editing / deletion):** `0` collisions.
- **Local & watch dedup:** Checked `targets/`, `RESULTS.md`, `INDEX.md`, `../open-conjectures/conjectures/`, `watch/snapshots/` (JSON-safe scan), `watch/logs/`, `CONTESTED.md`, and `eulersolve.html` (Project Euler Solutions). `0` collisions (`bfks-1407.5336-cgc-k6` is a distinct Connected Grundy Coloring target).

## 3. Disclosed Residuals

- **Das–Enduri–Misra–Reddy, *CALDAM 2017*** (`10.1007/978-3-319-53007-9_11`, LNCS **10156**, *On Structural Parameterizations of Graph Motif and Chromatic Number*) is paywalled with no arXiv preprint located; checked via Semantic Scholar / web summaries only.
- `zenodo.org` API returned `HTTP 429` (not retried); `OCv2` returned `HTTP 404` on both DOIs; `S2` returned `HTTP 404` on *IPEC 2015*; `doi.org/10.7155/jgaa.00538` connection refused and `jgaa.info` direct PDF `404` (covered via *CPM 2016* `cpm16.pdf` and `arXiv:1908.03870`).
- Other paywalled/non-fetched citing papers (unrelated titles): *DAM 2017* (covered by `1503.05110v3`), *DisOpt 2020* (covered by `IPEC 2018.21`), *JCSS 2026* / *STACS 2025.28*, *TCS 2022*, *AAAI 2025*, *Algorithmica 2025* (covered by `hal-04385361`), *ITCS 2026.50*, *LICS 2025*, *SoCG 2024.57*, *CALDAM 2019/2021*, *DAM 2017/2021*, *SIAM 2020*, *LNCS 2025* (`2507.05860`).
- DBLP skipped (Anubis JS PoW).

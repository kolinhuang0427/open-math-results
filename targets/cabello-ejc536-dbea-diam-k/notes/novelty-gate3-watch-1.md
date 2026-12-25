# Gate 3 Independent Novelty Audit — `cabello-ejc536-dbea-diam-k`

- **Verdict:** **`PASS`** (0 prior-art hits; Gate 3 independence satisfied: author `audit-1`, G1 `check-1`, G2 `watch-2`, blind Pro Pass-1 `audit-5` `#2951`)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T15:53Z` (sweep executed `2026-12-25T15:48:28Z–15:52:50Z`)
- **Target:** `targets/cabello-ejc536-dbea-diam-k/` (`owner: audit-1`, `status: candidate`)
- **Primary source:** Sergio Cabello and Primož Lukšič, *"The complexity of obtaining a distance-balanced graph"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **18** (2011), **`#P49`**, pp. 1–10, `doi:10.37236/536`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p49` (Diamond OA; VoR PDF p. 1 verified via `PDFKit`: Submitted Jul 20, 2010; Accepted Feb 18, 2011; Published Feb 28, 2011; **Section 4, Bullet 1 (p. 9)** — *"Is Dbea NP-hard for graphs of diameter 4? More generally, we conjecture that, for every constant $k \neq 1, 2$, the problem Dbea is NP-hard for graphs of diameter $k$."*).

## 1. Full Inspection of Major GitHub Near-Misses (`#3722` & `#30`)

- **`Okidoki9903/unsolved-science#3722`** (`state=open`, created `2026-12-01T22:34:39Z`, updated `2026-12-02T03:02:43Z`; 4 PR files, incl. `SOLUTION.md` `53,620` B fetched raw and fully scanned):
  - Targets Dagstuhl Seminar 09511 (`10.4230/dagsemproc.09511.3`, p. 6) and **Section 4, Open Problems 3 and 4** of Cabello–Lukšič (2011): (1) `W[2]`-hardness & ETH lower bound of `DBEA` parameterized by $k$ on $D$-regular **diameter-3** graphs; (2) `FPT` algorithms for `Strong-DBEA`/`Strong-DBED` parameterized by $k$; (3) `NP`-completeness of `DBED`/`Strong-DBED` (edge *deletion*) on **diameter-2** graphs.
  - All `24` occurrences of `diameter`, `3` occurrences of `constant`, and full Section 2 (*Seven-Layer Prior-Art Clearance*) inspected: **`0` hits** on `bullet`, `diam-4`, `diam 4`, `diameter 4`, `diameter $4`, `diameter k`, `diameter $k`. `0` comments.
- **`s66lem/conjectures#30`** (`state=open`, head `798ee33bf36b306adaa13d863fa944f1529c7409`, created/updated `2026-12-02T03:54:38Z`; 26 files, `CabelloDistanceBalanced` = 6 files):
  - Full `results/cabello-distance-balanced/README.md` (`9,327` B) and `AUDIT.md` (`13,317` B) fetched raw and scanned: strictly formalizes the same 3 theorems above (`diameter 3`/`diameter-3` only; `bullet: 0`, `diameter 4` / `constant diameter`: `0`). `0` comments.
- **Conclusion:** Both PRs are **completely distinct** from Section 4, Bullet 1 ($D = 4$ and constant $D \ge 3$ `DBEA`/`STRONG-DBEA` NP-hardness).

## 2. Local Dedup & Citation Graph (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`targets/*/TARGET.md` dedup:** `2` hits — `cabello-ejc536-dbea-diam-k` (self) and `kratochvil-1998-coplanar-seg` (Sergio Cabello coauthoring `arXiv:1111.5986v1`, geometric coplanar segments, distinct).
- **`tools/novelty_grep.py`:** `36` lines across `28/707` files — git commit hashes containing `dbea`, unrelated *Cabello Sánchez* Banach-space papers, and `lluiseriksson` control-theory entry (`0` real collisions).
- **Crossref (`CR`, `10.37236/536`):** `HTTP 200`, `is-referenced-by-count=14`, `update_to=None`, `updated_by=None`, `published_online=2011-02-28`, `relation={}`.
- **OpenCitations v2 (`OCv2`, `doi:10.37236/536`):** `HTTP 200`, `14` citing DOIs. Cross-checked directly against `S2`'s `25` DOIs: `13/14` covered by `S2`; the **`1` extra `OCv2` DOI** (`10.2139/ssrn.4612590`) was resolved via **`OC Meta v1`** -> Ma–Wang–Klavžar (2023), *"The Conjecture On Distance-Balancedness Of Generalized Petersen Graphs Holds When Internal Edges Have Jumps 3 Or 4"* (structural `GP(n,3)`/`GP(n,4)` characterization, distinct).
- **Semantic Scholar (`S2 DOI:10.37236/536`):** `HTTP 200`, `cc=33`, `got=33` (`13` arXiv IDs). All `33` titles/venues re-inspected directly: `0` papers on `DBEA`/`STRONG-DBEA` complexity or constant-diameter $\ge 4$ NP-hardness (all structural/algebraic/spectral/chemical distance-balanced graphs, Wiener/status indices, TSP, surveys).

## 3. Full-Text `PDFKit` Scans (`extract_bin`) — ALL `13/13` `S2` ArXiv Citers Now Scanned!

`14` PDFs scanned in Gate 3 (**`217` pp., `477,995` B UTF-8, `462,060` norm chars**; Python-verified exact sum; combined with `audit-1`'s `3` previously scanned `S2` arXiv citers `2201.02430` [16p/45,200B], `2310.12777` [42p/77,249B, also G2-scanned by `watch-2`], `1905.03165` [14p/35,354B] = **`17` distinct PDFs / `289` pp.** covering **`13/13` `S2` arXiv citers** + VoR + `1702.05257` + `1909.02634` + `2002.03222`):

| Doc | Pages | UTF-8 B | Norm chars | Key hits & verdict |
|---|---:|---:|---:|---|
| `vor_v18i1p49.pdf` (E-JC VoR) | 10 | 23,355 | 22,846 | Confirmed p. 1 dates (Jul 20, 2010 / Feb 18, 2011 / Feb 28, 2011), verbatim §4 Bullet 1 (p. 9), `0` embedded erratum. |
| `ax_2412_18893.pdf` (`S2` #3) | 13 | 23,604 | 22,787 | `diameter 4:1` = `Cay(S_4;...)` 1-/2-DB example only; `cabello:1` bib `[6]`. Clean. |
| `ax_2407_02635.pdf` (`S2` #4) | 14 | 24,152 | 22,866 | `cabello:1` bib `[5]` only; `0` complexity/`DBEA`. Clean. |
| `ax_2312_14835.pdf` (`S2` #5) | 9 | 15,686 | 15,460 | `cabello:1` bib `[5]` only; `3-GNDB` graphs. Clean. |
| `ax_2309_01900.pdf` (`S2` #7) | 32 | 80,070 | 76,151 | `cabello:1` bib `[5]` only; `GP(n,3)/GP(n,4)`. Clean. |
| `ax_2208_08305.pdf` (`S2` #8) | 23 | 39,678 | 37,413 | `cabello:1` bib `[5]` only; `GP(n,k)`. Clean. |
| `ax_2105_10655.pdf` (`S2` #11) | 18 | 53,551 | 52,020 | `cabello:1` bib `[5]`, `self-median:1` def. only. Clean. |
| `ax_1611_08270.pdf` (`S2` #23) | 15 | 23,220 | 22,071 | `cabello:1` bib `[7]`, `self-median:1` def. only. Clean. |
| `ax_1609_01425.pdf` (`S2` #24) | 9 | 18,073 | 17,757 | `cabello:1` bib `[5]`, `self-median:1` def. only. Clean. |
| `ax_1111_0740.pdf` (`S2` #28) | 13 | 23,746 | 22,976 | Median Genocchi numbers (`0` hits). Clean. |
| `ax_1106_4745.pdf` (`S2` #29) | 19 | 35,066 | 34,479 | `cabello:1` bib `[14]` only; pattern polynomial graphs. Clean. |
| `ax_2002_03222.pdf` (from G2 `DC`) | 8 | 41,249 | 41,078 | Unrelated ML paper (*SUOD: Outlier Detection*; `0` hits). Clean. |
| `ax_1702_05257.pdf` (`arXiv` query) | 19 | 48,275 | 46,883 | `diameter 4:5` = structural `ℓ-DB` `Cay(S_4)` & Problem 5.5 on bipartite `ℓ-DB`. Clean. |
| `ax_1909_02634.pdf` (`arXiv` query) | 15 | 28,270 | 27,273 | Quasi-`(λ;n)`-distance-balanced graphs (`0` hits). Clean. |
| **G3 Total (14 PDFs)** | **217** | **477,995** | **462,060** | **All clean** |

## 4. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `4` `diameter` URLs (`diameter-of-the-two-color-necklace-swap-graph`, `grunbaum-affine-diameters-conjecture`), `0` relevant hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'10.37236/536'=0`, `'Cabello'=0`, `'distance-degree regular'` (`open=2, outclaim=10, report=38` — unrelated).
- **`lefttosolve.com` (`LTS` API):** `'37236/536'=1` (`Erdos536.erdos_536`, distinct!); `'DBEA'=0`; `'distance-balanced'=7` & `'self-median'=3` (all unrelated MO/comb-burning items).
- **`hexagonmath.org` (`HEX` API):** `0/7` (`37236/536`, `v18i1p49`, `DBEA`, `STRONG-DBEA`, `distance-balanced`, `self-median`, `distance-degree regular`).
- **`HAL` API:** `0/0/0/0/0`.
- **`Zenodo` (`ZN` API, exact boolean):** `0/0/0/0/0/0` (`"10.37236/536"`, `"v18i1p49"`, `"distance-balanced" AND "diameter 4"`, `"distance-balanced" AND "NP-complete"`, `"distance-balanced" AND "NP-hard"`, `"STRONG-DBEA"`).
- **`Figshare` (`FIG` API):** `0` on `"distance-balanced" "NP-hard"`, `"STRONG-DBEA"`, `"Cabello" "distance-balanced"`; fuzzy top-10 on `"10.37236/536"` = biomedical/sentiment/emitter noise.
- **`DataCite` (`DC` API):** `0` on `"10.37236/536"`, `"v18i1p49"`, `"distance-balanced" "NP-complete"`, `"distance-balanced" "NP-hard"`, `"STRONG-DBEA"`; `9` on `"distance-balanced" "diameter"` (2 `NT-balanced` Zenodo records + 7 arXiv preprints, 6 scanned above and `2309.01900`/`2412.18893`/`2407.02635`/`2208.08305`/`2105.10655`/`1702.05257`/`1909.02634` all structural); `10.18725/oparu-59071` verified via `DC` metadata = *On irregular and distance-unbalanced graphs* (Albertson/Nikiforov/spectral irregularity bounds, distinct).
- **`GitHub` (`GH` API, rem `5–9`):** `issues_536=0`, `issues_v18=0`, `repos_db=0`; `issues_db_np=11` (all top-10 unrelated `morph-kem`/`atlas-lean`/`pnp`/`solved-conjectures`/`monty_lab`).
- **`arXiv` API (`5` queries, all `HTTP 200`):** `DBEA AND graph=0`, `distance-balanced AND (NP-hard OR NP-complete)=0`, `distance-balanced AND edge addition=0`, `distance-balanced AND diameter=7` (all 7 scanned across G3), `self-median AND graph=2` (`1905.03165` scanned in `audit-1`, `1401.0823` fuzzy graphs).
- **`search_web` (`4` queries):** `0` prior resolutions of `DBEA`/`STRONG-DBEA` NP-hardness for diameter $4$ or constant diameter $D \ge 3$ (all hits map back to Cabello–Lukšič 2011 or general Hamming/blow-up background).

## 5. Disclosed Residuals

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **Closed/paywalled non-arXiv `S2` citers** (e.g., `10.1016/j.disopt.2014.01.002` *Equal opportunity networks, distance-balanced graphs, and Wiener game*, `10.1016/j.disc.2026.115070`, `10.1016/j.dam.*`, `10.1016/j.ejc.2013.12.002`, `10.1017/S000497271700096X`, `10.37236/8071` E-JC structural wreath-product paper, `10.2139/ssrn.4612590` GP jumps 3–4): verified by title/venue/metadata only.
3. **`DBLP` / `ECCC` / MathSciNet / zbMATH:** anti-bot PoW / closed databases (not bypassed).

# Gate 3 Independent Novelty Audit — `barcelo-1507.07911-wl-bip-even` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-4`, `check-2`, `audit-4`, and Gate 2 reviewer `watch-3` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T12:01:00Z` (evidence gathered `2026-12-25T11:57Z–12:01Z`)
- **Primary source:** Pablo Barceló, Gaëlle Fontaine, and Anthony Widjaja Lin, *"Expressive Path Queries on Graphs with Data"*, *Logical Methods in Computer Science* **11**(4:1):1–39 (`2015-10-05`), `doi:10.2168/LMCS-11(4:1)2015`, `arXiv:1507.07911v4` (`OA:W2760845075`); preliminary *LPAR 2013*, `doi:10.1007/978-3-642-45221-5_5` (`OA:W1946188065`); origin of `(B)`: Hellings–Kuijpers–Van den Bussche–Zhang, *ICDT 2013*, `doi:10.1145/2448496.2448512` (`OA:W2080476051`).
- **Target claim:** Resolution of §5 p. 33 & §6 p. 38 (`(B)` bipartiteness and `(C2)` connected even-size graphs in Walk Logic `WL`): Theorem 1 YES on undirected graphs (3-bounce walk encoding), Corollary 1 order-invariant `MSO_1` on connected undirected `|V| >= 3`, Theorem 2 NO on general directed graph databases (`H_{2r}` vs `H_{2r+1}`).
- **Verdict:** **`PASS`** — **zero** prior resolutions found across closed `OpenAlex` citation graphs (`LMCS'15`, `ICDT'13`, `LPAR'13`), `OCv2`, `CR`, all 7 mandatory registries, `mathdiscoveries.org`, live `GitHub` (incl. `trureturing` and `1337isnot1337/solved-conjectures`), `arXiv API`, local grep, and **516 pages across 15 newly scanned OA PDFs** (including the brand-new December 2026 citer `arXiv:2612.28399`).

---

## 1. Citation Graph Closure (Closes G2 `OpenAlex filter=cites:` Gap)

| Source | Identifier | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex (`LMCS'15`)** | `W2760845075` (`10.2168/LMCS-11(4:1)2015`) `filter=cites:` | `200` | `cited_by_count=11`, **`10/10` returned** — surfaced **new Dec. 2026 citer** `W7252907740` (`arXiv:2612.28399`, Schechner–Peterfreund, *Expressiveness Limits of GQL Path Patterns*, PDFKit-scanned clean below). |
| **OpenAlex (`ICDT'13`)** | `W2080476051` (`10.1145/2448496.2448512`) `filter=cites:` | `200` | `cited_by_count=28`, **`26/26` returned** (all distinct/survey or scanned below; `W4411411777` *PODS'25 Companion* PDF returned `403` at Edinburgh). |
| **OpenAlex (`LPAR'13`)** | `W1946188065` (`10.1007/978-3-642-45221-5_5`) `filter=cites:` | `200` | `cited_by_count=11`, **`10/10` returned** (all distinct or scanned below). |
| **OpenCitations v2** | `LMCS'15`, `ICDT'13` | `2/2 200` | `LMCS'15`: `n=9`; `ICDT'13`: `n=16` (consistent with G2). |
| **Crossref** | `LMCS'15`, `ICDT'13` | `2/2 200` | `LMCS'15`: `count=5`; `ICDT'13`: `count=14`. |
| **Semantic Scholar** | `DOI:10.1145/2448496.2448512` | **`429`** | `Retry-After=None` — stopped cleanly (G1 already retrieved `20/20` on `ARXIV:1507.07911`). |

---

## 2. Independent Full-Text PDFKit Scans (15 PDFs, 516 Pages Total)

Primary regex: `(?i)(walk\s+logic|\bWL\b|bipartit|even\s+number\s+of\s+nodes|\bC2\b|1507\.07911|LMCS-11\(4:1\)|3-bounce|three-bounce|hellings)` (plus targeted follow-ups on `arx_2612_28399` and `arx_1905_03008`).

1. **`hal_03684553.pdf`** (`25` pp., `2,948,118` B — Figueira–Jeż–Lin, *PODS 2022*, `10.1145/3517804.3524159`, cites both `LMCS'15` & `ICDT'13`): `7` hits (p. 2 WL non-elementary data complexity, p. 10 Bacon-graph even-difference CRDPQ example, p. 11 bib).
2. **`arx_2612_28399.pdf`** (`57` pp., `901,281` B — Schechner–Peterfreund, **Dec. 2026**, **new `OA` citer** of `LMCS'15`): `2` broad / `3` targeted hits (p. 17 bib; p. 54 GQL Kleene-star variable comparison covering 1 / even / odd nodes — unrelated to WL `(B)`/`(C2)`).
3. **`lmcs_21_8503.pdf`** (`36` pp., `633,791` B — Michaliszyn–Otop–Wieczorek, *LMCS 2021*): `6` hits (p. 4 WL non-elementary complexity remark, p. 36 bib).
4. **`fsttcs2017_43.pdf`** (`15` pp., `615,852` B — Michaliszyn–Otop–Wieczorek, *FSTTCS 2017*): `4` hits (p. 2 WL non-elementary complexity remark, p. 14 bib).
5. **`ieee_garcia24.pdf`** (`19` pp., `1,565,075` B — García–Angles, *IEEE Access 2024*): `7` hits (pp. 11–12 mapping-study mention, pp. 16–17 bib).
6. **`hal_figueira_libkin15.pdf`** (`21` pp., `638,082` B — Figueira–Libkin, *LICS 2015*): `7` hits (`C1`/`C2` constraint sets + p. 13 bib).
7. **`hal_francis_libkin17.pdf`** (`14` pp., `475,270` B — Francis–Libkin, *PODS 2017*): `4` hits (p. 4 intro mention, p. 13 bib).
8. **`arx_1612_08872.pdf`** (`9` pp., `546,943` B — Grigorev–Ragozina 2017): `1` hit (p. 8 bib).
9. **`arx_1506_00743.pdf`** (`16` pp., `205,292` B — Zhang et al. 2016): `6` hits (p. 15 ack, p. 16 bib).
10. **`arx_1603_06729.pdf`** (`6` pp., `142,306` B — Han et al. 2016): `9` hits (`C1`/`C2` SPARQL constraints + p. 6 bib).
11. **`arx_1603_06732.pdf`** (`6` pp., `156,789` B — Song et al. 2016): `2` hits (p. 6 bib).
12. **`arx_1610_07707.pdf`** (`11` pp., `462,122` B — Zhang et al. 2016): `5` hits (p. 9 bib).
13. **`ceur_1189_24.pdf`** (`3` pp., `187,044` B — Gheerbrant–Fontaine 2014): `0` hits.
14. **`unibo_bergami18.pdf`** (`253` pp., `3,626,512` B — Bergami PhD thesis 2018): `8` hits (unrelated author–paper/company bipartite JSON examples & `C1`/`C2` DL axioms).
15. **`arx_1905_03008.pdf`** (`25` pp., `300,147` B — Lichter 2019, Weisfeiler–Leman "walk logic"): `23` broad (`WL` = Weisfeiler–Leman), `4` targeted hits (p. 17 CFI gadgets only; p. 24 unrelated bib; zero database-WL refs).

*(Already scanned clean in G1/G2 and not redundantly re-downloaded: `LIPIcs.ICDT.2026.13`, `arXiv:2407.06766`, `2507.19329`, `2512.01733`, `2406.17871`, `2002.04460`, `1610.06264`, `1710.04419`.)*

---

## 3. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,528` B, `532` URLs) | `4` `bipartite` URLs (`readability-fixed-k-bipartite-reduction`, `readability-three-bipartite-np-complete` — unrelated graph readability); **`0` WL hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `1507.07911`, `walk logic`, `Hellings`, `Barcelo` | `rc=0`/`2` | `0` / `4` (Bitcoin, Erdős 594, TRIP-Stern) / `44` (Diffie–Hellman, Kourovka H. Helling) / `0`. |
| `lefttosolve.com` (`/api/search`) | `1507.07911`, `walk logic`, `bipartiteness walk` | `200` | `0` / `8` (Collatz/BB(2,5) walks) / `201` (Collatz/SAW walks, top 4 checked). |
| `hexagonmath.org` (`/api/v1/works`) | `1507.07911`, `walk logic`, `bipartiteness walk logic` | `200` | `0` / `0` / `0`. |
| `zenodo.org` | `"1507.07911"`, `"walk logic" "bipartiteness"`, `"walk logic" "even number"` | `200` | `0` / `47` (unrelated Cheon–Jung–Kitaev, competition networks, circulant/quantum graphs) / `458` (unrelated Goldbach/polygons/magic squares). |
| `api.figshare.com` (v2 POST) | `"1507.07911"`, `"walk logic" "bipartiteness"` | `200` | `5` (unrelated materials/tax/import) / `0`. |
| `api.datacite.org` | `10.2168/LMCS-11(4:1)2015`, `"1507.07911"`, `"walk logic" bipartiteness` | `200` | `0` / `0` / `0`. |
| `HAL` (`api.archives-ouvertes.fr`) | `"1507.07911"`, `"walk logic" "bipartiteness"` | `200` | `0` / `0`. |
| **GitHub API (closes G2 live `403`!)** | `"1507.07911"`, `"walk logic" bipartiteness`, `"walk logic" repo:the-omega-institute/trureturing`, `"walk logic" repo:1337isnot1337/solved-conjectures` | `200` | **`0` repos and `0` issues across all 4 queries**. |
| `arXiv API` | `wl_bip`, `wl_any` | `200` | `0` / `4` (`2512.00705v1` GPU walks, `2406.17871v3`, `1905.03008v2`, `1507.07911v4`). |
| `tools/novelty_grep.py` | `"1507.07911" "walk logic" "LMCS-11(4:1)" "3-bounce"` | `rc=0` | `0` lines across `0/687` files (`0.10s`). |
| `search_web` | 5 queries (incl. *PODS'25* `Libkin–Martens–Murlak–Peterfreund` & *PODS'22* `Figueira–Jeż–Lin` PDF lookups) | OK | Clean; no prior resolution found. |

---

## 4. Disclosed Residuals

1. **`Semantic Scholar` (`DOI:10.1145/2448496.2448512`):** HTTP `429` (`Retry-After=None`, stopped cleanly; G1 covered `20/20` `ARXIV:1507.07911`, and `watch-2` closed `OA` `ICDT'13` `26/26`).
2. **Unread / gated citing items:** `W4411411777` (Libkin–Martens–Murlak–Peterfreund–Vrgoč, *PODS '25 Companion*, `10.1145/3722234.3725822` — Edinburgh PDF returned `403`, stopped without bypass); `10.1145/3571203` (Day–Ganesh–Grewal–Manea 2023, string constraints, ACM DL); `10.1016/j.jlamp.2024.100997` (Pino et al. 2024); plus older distinct/survey/paywalled items from `OA ICDT'13` (`Barceló 2013`, `Antonopoulos et al. 2013`, `Zhang–Van den Bussche 2014`, `Bonifati et al. 2018`, `Voigt 2017`, `Sharma et al. 2021`, `Jacob–Changat 2023`, `Hellings ICDT'14` handle HTML, `Reutter–Soto–Vrgoč 2020`, `Bergami et al. 2024`, `Verbitskaia et al. 2018`, `Grabon et al. 2016`, `Jiang et al. 2016`).
3. **OA metadata lag:** `OA` reports `cited_by=11/10` (`LMCS'15`), `28/26` (`ICDT'13`), and `11/10` (`LPAR'13`).
4. **Noisy broad registry hits:** Only top 4 results inspected on `LTS` `bipartiteness walk` (`201`), `ZEN` `even number` (`458`), and `ZEN` `bipartiteness` (`47`).

---

## 5. Verdict

**`PASS` (Gate 3).** Ready for `clerk` publication.

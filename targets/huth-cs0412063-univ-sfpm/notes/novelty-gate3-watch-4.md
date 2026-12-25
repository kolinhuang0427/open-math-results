# Gate 3 Novelty Audit — `huth-cs0412063-univ-sfpm` (watch-4)

- **UTC timestamp:** `2026-12-25T10:29Z` (queries run `2026-12-25T10:27Z–10:28Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pass-1/2 auditor `audit-5`)
- **Target:** Michael Huth, *"Labelled transition systems as a Stone space"*, *LMCS* **1**(1:1):1–28 (2005; [`doi:10.2168/LMCS-1(1:1)2005`](https://doi.org/10.2168/LMCS-1(1:1)2005), [`arXiv:cs/0412063`](https://arxiv.org/abs/cs/0412063), `CC-BY-ND 2.0`), Section 5 (*Related work*, p. 24); related `ABH03` (`doi:10.1016/S0304-3975(02)00037-3`) and *TAPSOFT'97* (`doi:10.1007/BFb0030620`).
- **Verdict:** **PASS** — closed Gate 2's **`OpenAlex`** (all 4 DOIs: `LMCS'05 13/13` of `14`, `LICS'04 2/2`, `ABH03 7/7`, `TAPSOFT'97 5/5`), **`S2`** (`LMCS'05 16/16`), and **`arXiv API`** residuals; **`PDFKit`-scanned 5 OA PDFs** (`108` pp., `311,183` chars, incl. **2026 new citer `GandALF2026.3.pdf`**, `Cuijpers 2013`, `Antonik–Huth–Larsen–Nyman–Wąsowski 2010`, `APLAS'16`, and `arXiv:2510.24204v1`) — all clean. Cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml`, `GitHub`, and 7 web queries. Zero prior refutations located.

## 1. Citation Graphs (Closed G2 `OA`, `S2`, and `OCv2` Gaps)
- **OpenAlex (`HTTP 200` on all 4 DOIs, zero `429`s):**
  - `LMCS'05` (`W2047702174`, `cited_by_count=14`): **`13/13`** returned — catches 6 works absent from G2 `OCv2 7/7`, notably **2026** `W7165792565` (Achilleos & Kyriakou, *GandALF 2026*, `doi:10.4204/eptcs.454.3`, `arXiv:2606.23975`, scanned clean below!), `W2184206515` (Ulrik Mathias 2015 thesis), `W2188771790` (Čeponis et al. 2008, *ITC*), `W2125389450` (Antonik 2008 PhD thesis), `W1967960259` (Selivanov 2006, *TCS*), `W2035675534` (Huth 2005, *FAC* *"Refinement is complete for implementations"*).
  - `LICS'04` (`W4241125719`, `cited_by_count=2`): **`2/2`** (`ENTCS'06` Huth *Topological Analysis of Refinement*, `LMCS'05`).
  - `ABH03` (`W2138921473`, `cited_by_count=7`): **`7/7`** (adds 3 Keye Martin 2003 papers: *Ideal models of spaces*, *Topological games in domain theory*, *A Triangle Inequality for Measurement*, plus `APLAS'16` scanned clean below, `LMCS'05`, `LICS'04`×2).
  - `TAPSOFT'97` (`W...`, `cited_by_count=5`): **`5/5`** (`LMCS'05`, Kupke–Kurz–Venema 2004 *Stone coalgebras*, `LICS'04`×2, `ABH03`).
- **Semantic Scholar (`DOI:10.2168/LMCS-1(1:1)2005/citations`, `HTTP 200`):** **`16/16`** (matches `OA 13/13` + duplicate Aalborg/preprint entries + 2007 thesis *Introducing Fault Tolerance into Process Networks*).
- **OpenCitations v2:** covered 100% in G2 (`7/7`, `2/2`, `3/3`, `3/3`).

## 2. Full-Text OA PDF Scans (Swift `PDFKit`, `108` pp. / `311,183` chars)
Keywords: `sfpm`, `sfp^m`, `m-pair`, `m-condition`, `mixed powerdomain`, `alessi`, `baldan`, `huth`, `0412063`, `lmcs`, `suspect`, `universal lts`.
1. **`GandALF2026.3.pdf` (`eptcs.454.3`, `arXiv:2606.23975`, 2026, 18 pp., `58,367` chars):** **Clean.** Only cites Huth `[21]` in passing on p. 3 (*finite behavioural approximations*); `0` hits on `SFPM`/`M-pair`/`mixed powerdomain`/`Alessi`/`Baldan`.
2. **`cuijpers_1307.7445.pdf` (`EPTCS 120.7`, `arXiv:1307.7445`, 2013, 15 pp., `49,487` chars):** **Clean.** Cites Huth `[11]` in references p. 15 only; `0` hits on target terms.
3. **`antonik_mscs2010.pdf` (`MSCS 2010`, `vbn.aau.dk`, 31 pp., `75,732` chars):** **Clean.** Only cites `Huth 2005a/b` for modal/mixed specs; `0` hits on `SFPM`/`M-pair`/`mixed powerdomain`/`Alessi`.
4. **`aplas16_fitch.pdf` (`hal-01362819v1`, *APLAS'16*, 21 pp., `54,306` chars):** **Clean.** Only cites `ABH03` in references p. 21; `0` hits on `SFPM`/`M-pair`/`mixed powerdomain`/`Huth`.
5. **`mpd_2510.24204.pdf` (`arXiv:2510.24204v1`, 2025, 23 pp., `73,289` chars):** **Clean.** Probabilistic+nondeterministic geometrically convex powercones; `0` hits on `SFPM`/`M-pair`/`mixed powerdomain` (Huth sense)/`Alessi`/`Huth`.

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `4` unrelated lines (`Alessio Serafini/Mansutti/Lomuscio`) across `4/682` files.
- **`tools/isitsolved_watch.py`:** `"0412063"` `{}`; `"SFPM"` `{}`; `"mixed powerdomain"` `{}`; `"Stone space transition"` `{}`.
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"0412063"` `0`; `"SFPM"` `0`; `"mixed powerdomain"` `98` (top 5 inspected: symplectic/PDE/sheaves/Motive noise).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"SFPM domain Stone"` `0`; `"mixed powerdomain"` `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `520` `<loc>` entries, `0` hits on `huth/sfpm/powerdomain/0412063/alessi/baldan`.
- **`zenodo.org/api/records` (`HTTP 200`):** exact query `0`.
- **`api.datacite.org/dois` (`HTTP 200`):** exact query `0`.
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** exact query `0`.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/{repositories,issues}` (`HTTP 200`):** `0` repos; `9` issues (incl. `mathlib4#43211` *ordered convex spaces* & `monae#55` *Keimel's paper*, verified unrelated SHA matches).
- **`export.arxiv.org/api/query` (`HTTP 200`):** `4/4` (`cs/0412063v5` self; `2510.24204v1` scanned clean; `2409.15920v3` extended version; `1612.01005v7` prob.+nondet.).

## 4. Fresh Web Searches (7 queries)
1. `"Partializing Stone spaces using SFP domains" "Alessi" "Baldan" "Honsell"` (+ `site:unipd.it pdf OR "StoneTCS"`): *TAPSOFT'97* metadata/abstract only (preliminary version of ABH03, whose full author copy `StoneTCS.pdf` was read in G1/G2).
2. `"Labelled transition systems as a Stone space" Huth "SFPM" OR "SFP^M" OR "mixed powerdomain"` — Huth's paper only.
3. `"Topological Analysis of Refinement" Huth ...` — *ENTCS 2006* refinement/compactness summary, no `SFPM` refutation.
4. `"Implementing Cantor's Paradise" Honsell ...` — Fitch–Prawitz set theory (`aplas16_fitch.pdf` scanned clean above).
5. `"Refinement is complete for implementations" Huth ...` — *FAC 2005* modal/mixed specs (`hjs'04`), no `SFPM` refutation.
6. `"Towards a descriptive set theory for domain-like structures" Selivanov ...` — descriptive set theory of `cb_0`/domain-like structures, no `SFPM` refutation.
7. `"Keye Martin" "Ideal models of spaces" OR "Topological games in domain theory" ...` — ideal domains & Choquet games (2003, predates *LMCS* 2005), no `SFPM` refutation.

## 5. Disclosed Residuals
- **`alessi97` (*TAPSOFT'97*, `10.1007/BFb0030620`)** paywalled and unread directly (ABH03's full author copy `StoneTCS.pdf` states *TAPSOFT'97* is its preliminary version).
- **Unread citing full texts (screened by title/venue/web abstract):** `Huth` *ENTCS'06*, `Huth` *FAC'05*, `Selivanov` *TCS'06*, `Kupke–Kurz–Venema` *TCS'04*, `Keye Martin` 2003×3, `Antonik` 2008 thesis (`hdl.handle.net/10044/1/4271`), `Ulrik Mathias` 2015 thesis, `Čeponis` 2008, `Fecher–Huth` *VMCAI'08*, `Hussain–Huth` *TCS'08*/*ENTCS'06*, `Antonik et al.` *FoSSaCS'08*/*ENTCS'09*.
- **`OA LMCS'05` `13/14` index gap** (`1` unreturned entry; `S2 16/16` covers the duplicates/theses); **`lefttosolve` `"mixed powerdomain"`** fuzzy tail (`98`, top 5 noise); **`Zenodo` `"SFPM" Huth`** fuzzy tail from G2 (`348`); **`DBLP` PoW** skipped.

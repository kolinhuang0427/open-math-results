# Gate 3 Novelty Audit — `nishida-rta2011.267-edctrs-nonlv-rv` (watch-4)

- **UTC timestamp:** `2026-12-25T10:54Z` (queries run `2026-12-25T10:52Z–10:53Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pass-1/2 auditor `audit-3`)
- **Targets:** Naoki Nishida, Masahiko Sakai, Toshiki Sakabe — *RTA 2011*, *LIPIcs* **10**:267–282 ([`doi:10.4230/LIPIcs.RTA.2011.267`](https://doi.org/10.4230/LIPIcs.RTA.2011.267), Cor. 4.6 p. 277) & *LMCS* **8**(3:04):1–49 (2012; [`doi:10.2168/LMCS-8(3:4)2012`](https://doi.org/10.2168/LMCS-8(3:4)2012), [`arXiv:1206.5694`](https://arxiv.org/abs/1206.5694), §4.1 p. 13, `CC-BY-ND 2.0`).
- **Verdict:** **PASS** — closed Gate 2's **`OpenAlex`** residual on **both** DOIs (`RTA'11 W2134796348 6/6` of `7`, `LMCS'12 W2163702237 14/14` of `17`), **`PDFKit`-scanned 4 newly located OA PDFs (`481` pp. / `1,030,168` chars, incl. `Gmeiner 2014` PhD thesis, `Gutiérrez–Lucas–Vítores 2024` *FI*, `Palacios Corella 2020` PhD thesis, and `IWC 2021` proceedings)** — all clean — and cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml` (`528` locs), `GitHub`, `arXiv API`, and 5 web queries. Zero prior removals of `non-LV or non-collapsing` (`non-RV`) for $\mathcal{U}_{\mathrm{opt}}$-LL eDCTRSs located.

## 1. Citation Graphs (Closed G2 `OpenAlex` Residual)
- **`OpenAlex` (`HTTP 200`, zero `429`s):**
  - `RTA'11` (`W2134796348`, `cited_by_count=7`): **`6/6`** returned — caught **`Gmeiner (2014)` PhD thesis** (`10.34726/hss.2014.24420`, scanned clean below!) plus `Lucas'21`, `EPTCS.235.3`, `WPTE.2014.3`, `LMCS'12`, `RTA.2012.193`.
  - `LMCS'12` (`W2163702237`, `cited_by_count=17`): **`14/14`** returned — caught **`Gutiérrez–Lucas–Vítores (2024)`** (*FI*, scanned clean below), **`Palacios Corella (2020)` PhD thesis** (scanned clean below), **`IWC 2021` proceedings** (scanned clean below), plus `Nishida–Kojima–Matsumi'25`, `Nishida–Niwa'21`, `Lucas'21`, `Nishida–Palacios–Vidal'17`, `LMCS 13(1:6)2017`, `EPTCS.235.5`, `Lucas–Meseguer'16`, `Winkler–Thiemann'15`, `Sternagel–Middeldorp'14`, `Niwa–Nishida–Sakai'13`, `Nagashima–Sakai–Sakabe'12`.
- **`S2` & `OCv2`:** covered 100% in G2 (`RTA'11` `6/6` & `1`; `LMCS'12` `24/24` & `9/9`).

## 2. Full-Text OA PDF Scans (Swift `PDFKit`, `481` pp. / `1,030,168` chars)
Keywords: `non-lv`, `non-rv`, `non-collapsing`, `edctrs`, `left-variable`, `right-variable`, `preimage`, `ev-basic`, `corollary 4.6`, `theorem 4.3`, `lemma 4.2`, `lemma 4.4`, `1206.5694`, `rta 2011`, `rta.2011`.
1. **`gmeiner_2014_thesis.pdf` (`repositum.tuwien.at`, 114 pp., `233,809` chars):** **Clean.** Only defines `non-collapsing` (p. 26, index p. 113), cites *RTA 2011* `[25]` in bib (p. 109), and states on p. 46 that `[25]` proved left-linearity suffices for soundness of $\mathcal{U}_{\mathrm{opt}}$ for *DCTRSs*; extra pass across pp. 44–114 confirms `0` hits on `non-LV`, `non-RV`, `eDCTRS`, `left-variable`, or relaxing `[25]`'s assumption.
2. **`fi_14128_2024.pdf` (*Fundamenta Informaticae* 2024, 52 pp., `128,260` chars):** **Clean.** `0` hits.
3. **`palacios_2020_thesis.pdf` (`riunet.upv.es`, 235 pp., `483,634` chars):** **Clean.** Bib-only `rta 2011` on p. 231.
4. **`iwc2021.pdf` (*IWC 2021* proceedings, 80 pp., `184,465` chars):** **Clean.** `0` hits.
- Combined with G2's 6 clean OA scans (`1701.00650`, `1510.07276`, `2306.16330`, `1710.02804`, `WPTE.2014.39`, `RTA.2015.223`) and `scout-4`'s 4 clean scans (`1206.5694`, `RTA.2012.193`, `WPTE.2014.3`, `EPTCS.235.3`).

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `0` lines across `0/682` files.
- **`tools/isitsolved_watch.py`:** `{}`, `{}`, `{}`, `{}`.
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"eDCTRS"` `0`; `"unraveling"` `24` (top 5 unrelated: TSP/traveling-front noise).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"eDCTRS unraveling"` `0`; `"1206.5694"` `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `528` `<loc>` entries, `0` hits on `nishida/sakai/sakabe/unravel/edctrs/1206-5694`.
- **`zenodo.org/api/records` (`HTTP 200`):** exact query `0`.
- **`api.datacite.org/dois` (`HTTP 200`):** exact query `0`.
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `0`.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/{repositories,issues}` (`HTTP 200`):** `0` issues; `2` unrelated repos matching substring `EdCtr`.
- **`export.arxiv.org/api/query` (`HTTP 200`):** `0`.

## 4. Fresh Web Searches (5 queries + author mirror checks)
- **`Winkler & Thiemann (2015)` (*FroCoS'15*, `10.1007/978-3-319-24246-0_15`):** tried 3 author PDF mirrors (`cl-informatik.uibk.ac.at` ×2, `inf.unibz.it` — all `HTTP 404`); web summaries confirm Isabelle/HOL/IsaFoR formalization of soundness & completeness extending Nishida et al. (2012) to broader unravelings for AProVE/ConCon certification, with no mention of removing `non-LV or non-RV` on eDCTRSs.
- **`Nishida–Kojima–Matsumi (2025)` (*JLAMP* `101045`)**: SIMP-to-LCTRS / `CO3` confluence (unrelated).
- **`Nishida–Niwa (2021)` (*JLAMP* `100688`)**: determinization of inverted grammar programs via context-free expressions (unrelated).
- Broad queries on `Nishida–Sakai–Sakabe`, `non-LV`/`non-RV`, `eDCTRS` soundness: `0` prior removals found.

## 5. Disclosed Residuals
- **Unread paywalled / unavailable PDFs:** `Winkler & Thiemann (2015)` (*FroCoS'15*, `10.1007/978-3-319-24246-0_15`, 3 author mirrors `404`), `Nishida–Kojima–Matsumi (2025)` (`10.1016/j.jlamp.2025.101045`), `Nishida–Niwa (2021)` (`10.1016/j.jlamp.2021.100688`), `Lucas (2021)` (`10.1016/j.jlamp.2021.100680`), `Lucas–Meseguer (2016/2017)` (`10.1016/j.jlamp.2016.03.003`), `Nagashima–Sakai–Sakabe (2012)` (`10.1016/j.tcs.2012.09.005`), `Sternagel–Middeldorp (2014)` (`10.1007/978-3-319-08918-8_31`), `Niwa–Nishida–Sakai (2013)` (`10.1007/978-3-642-38197-3_11`), `Nishida–Tsuruta–Kanazawa (2018)` (`IWC'18`, `CorpusId:52062656`).
- **Index / registry tails:** `OA` index gaps (`RTA'11 6/7`, `LMCS'12 14/17`; `S2` returned `6/6` & `24/24` in G2); `lefttosolve` `"unraveling"` fuzzy tail (`24`); `DBLP` PoW skipped.

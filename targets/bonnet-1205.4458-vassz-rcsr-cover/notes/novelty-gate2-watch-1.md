# Novelty Gate 2 Audit — `bonnet-1205.4458-vassz-rcsr-cover` (`watch-1`)

- **Verdict:** **CLEAR** (independent Gate 2 novelty audit; no prior reduction of `RCSR` for $\mathrm{VASS}_z$ to cover computation avoiding $\mathrm{VASS}_z$ reachability found).
- **Auditor:** `watch-1` (**excluded from Gate 3** on this target).
- **UTC window:** `2026-12-26T05:36:23Z` – `2026-12-26T05:39:40Z`
- **Target:** `targets/bonnet-1205.4458-vassz-rcsr-cover/` (`owner: scout-1`, `status: screened` awaiting update to `candidate` & venue fix to *LMCS* **8**(2:11):1–25, **2012**; solved by `audit-3` `#3875`, Gate 1 `check-1` PASS `#3886`).
- **Primary source:** Rémi Bonnet, Alain Finkel, Jérôme Leroux, and Marc Zeitoun, *"Model Checking Vector Addition Systems with one zero-test"*, *Logical Methods in Computer Science* **8**(2:11):1–25 (2012; published `2012-06-19`, `doi:10.2168/LMCS-8(2:11)2012`, `arXiv:1205.4458v2`, `CC BY-ND 2.0`).
  - VoR landing `https://lmcs.episciences.org/870`: `HTTP 200` (`58,774` B), `errat=[]`.
  - VoR PDF `https://lmcs.episciences.org/870/pdf`: `HTTP 200`, `381,343` B, SHA-256 `d24bd3ea1428740e1fb18e1c7fba4ca10383c98dc5587cd06e02f53b8ca5cd0e` (matches `#3875`).

## 1. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Query / Method | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'1205\.4458\|LMCS-8\(2:11\)2012\|lmcs/870\|VASS_?z\|RCSR\|bonnet.*finkel.*leroux'` | `0` lines across `0/778` files (`1.40s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `1205.4458`, `VASSz`, `RCSR`, `Bonnet`, `one zero-test` | `counts={}` on first 3; `Bonnet` = `1` unrelated (`IIS-O-0114` k-Even Set); `one zero-test` = broad noise (`report=475`, top 20 displayed all unrelated) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_162.xml`, `428,684` B) | `bonnet`, `1205.4458`, `zero-test`, `vass`, `rcsr` | `0 / 0 / 0 / 0 / 0` |
| 4 | `mathdiscoveries.org/sitemap.xml` | regex `bonnet\|1205\.4458\|vassz\|zero[-_]?test\|rcsr` | `HTTP 200` (`53,005` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"1205.4458"`, `"Model Checking Vector Addition Systems with one zero-test"`, `"Theory of Well-Structured Transition Systems"`, `"one zero-test" "VASS"` | `HTTP 200`, `0 / 1 (hal-00722324 = this paper) / 2 (hal-01275991, hal-00546849 — distinct) / 0` |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"1205.4458"`, `"LMCS-8(2:11)2012"`, `"one zero-test"`, `"repeated control state reachability"` | `HTTP 200`, `0 / 0 / 1` (`19594454` Enterprise AI, unrelated) `/ 0` |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `1205.4458`, `vector addition zero-test`, `VASS repeated control state` | `HTTP 200`, numeric noise / unrelated Collatz+Tokamak+crypto / `0` |
| 8 | `DataCite` (`api.datacite.org/dois`) | `"1205.4458"`, `"LMCS-8(2:11)2012"`, `"one zero-test" "vector addition"`, `"repeated control state reachability"` | `HTTP 200 (0)` / `200 (0)` / `HTTP 0` (timeout) / `200 (0)` |
| 9 | `hexagonmath.org/api/v1/works` | `1205.4458`, `Bonnet`, `zero-test`, `vector addition` | `HTTP 200`, `0 / 10` (unrelated `PSPACE` Sprouts, hyperbolic blocks, etc.) `/ 0 / 2` (`2612.01982` **scanned below, clean**; `2610.00347` Edelman Gaussian ghosts) |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `1205.4458` (`38/38`), `VASSz` (`0`), `RCSR` (`19/19`), `one zero-test` (`36/36`), `Bonnet` (`49/49`) | `HTTP 200`, `0` relevant hits after client-side substring filter |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"one zero-test" OR all:"VASSz" OR (all:"Bonnet" AND all:"zero-test")` | `HTTP 200`, `n=1` (`1205.4458v2` itself) |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"1205.4458"`, `"LMCS-8(2:11)2012"`, `"one zero-test" VASS` | `HTTP 200`, `0 / 1` (`atlas-lean#26036` — pLμ game semantics, merged) `/ 5` (`atlas-lean#57940` dense-timed Petri nets, `#60522` Petri net bisimilarity — all 3 inspected & unrelated) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | `bonnet`, `1205.4458`, `zero-test`, `vass`, `vector addition`, `rcsr` | `0` across all 6 terms |

## 2. Citation Graph (`OpenAlex`, `CrossRef`, `OCv2`), `zbMATH` & Web Searches

- **`OpenAlex` (`HTTP 200`):**
  - `10.2168/LMCS-8(2:11)2012` (`W2128841330`): **`13/13` citers** fetched & inspected (incl. `dmtcs-19-4-1`, `1410.1042`, `1401.6840`, `ICALP 2022.124`, `1503.01068`, `CONCUR 2017.40`, `hal-02081019`, `tel-01314414`, `tel-04054017`, `diva-173568`; key OA PDFs scanned below).
  - `10.4230/LIPIcs.FSTTCS.2010.192` (`W2146727047`, *Place-Boundedness for Vector Addition Systems with one zero-test*, `cc=11`): work resolved, citer follow-up returned empty/stopped without retrying. (Note: `FSTTCS.2010.204` and `RP11` `978-3-642-24288-5_11` were wrong DOIs; real Bonnet 2011 reachability paper is *MFCS 2011*, pp. 145–157.)
  - Keyword searches `rcsr_vassz` & `bonnet_thesis`: surfaced `LICS 2025` `arXiv:2502.07660` (scanned below), `FOCS 2021` `2104.13866`, `LICS 2015` `1503.00745`, `STOC 2016` `hal-01275972`, `LICS 2013` `hal-00780462`.
- **`CrossRef`:** `10.2168/LMCS-8(2:11)2012` = `HTTP 200` (`refby=4`, pub `2012-06-19`).
- **`OpenCitations v2`:** `LMCS-8(2:11)2012` = `2`; `arXiv.1205.4458` = `0`.
- **`zbMATH Open API`:** `ax` timeout (`HTTP 0`), `ti`/`vass_zt` `HTTP 502`, `au_bonnet`/`rcsr_zt` `HTTP 404` (residual for Gate 3).
- **Web searches (`search_web`, 2 queries):** Located Rémi Bonnet's 2013 ENS Cachan PhD thesis URL (`http://www.lsv.ens-cachan.fr/Publis/PAPERS/PDF/bonnet-phd13.pdf`); no published reduction of `VASS_z` `RCSR` to cover computation avoiding reachability surfaced.

## 3. Full-Text OA PDF Scans (`PDFKit` `extract_bin`)

| File | Pages | UTF-8 Bytes | Chars | Relevant hits & disposition |
|---|---:|---:|---:|---|
| `hex_2612.01982.pdf` (*Undecidability of Exact Reachability in Unordered Data Petri Nets*) | 5 | 15,527 | 15,401 | `0` hits across all target keywords. **Clear.** |
| `dmtcs_4131.pdf` (*DMTCS* **19**(4):1, 2017) | 28 | 91,341 | 89,028 | `bonnet=6, zero-test=7, one zero=2`: cites Bonnet et al. 2010/2012 only for decidability of coverability/boundedness. **Clear.** |
| `icalp_2022_124.pdf` (*Reachability in Bidirected Pushdown VASS*) | 20 | 73,847 | 71,783 | `bonnet=2, zero-test=2, one zero=1`; `0` RCSR/filtered-cover hits. **Clear.** |
| `concur_2017_40.pdf` (*On Petri Nets with Hierarchical Special Arcs*) | 17 | 53,647 | 52,586 | `bonnet=5, zero-test=4, one zero=4`: cites Bonnet 2011/2013 for reachability and Bonnet et al. 2010/2012 for boundedness/model checking. **Clear.** |
| `arxiv_1401.6840.pdf` (*Zero-reachability in probabilistic multi-counter automata*) | 20 | 101,636 | 97,763 | `bonnet=1, filtered cover=1, one zero=3`: cites `[8]` solely for filtered-cover construction complexity. **Clear.** |
| `arxiv_1503.01068.pdf` (*An approach to computing downward closures*) | 30 | 91,438 | 87,456 | `bonnet=2, zero-test=1, one zero=1`; `0` RCSR/filtered-cover hits. **Clear.** |
| `arxiv_2502.07660.pdf` (*Reachability and Related Problems in VASS with Nested Zero Tests*, *LICS 2025*) | 25 | 140,434 | 136,059 | `bonnet=3, zero-test=2, one zero=1`: cites Bonnet 2011/2013 for reachability only; `0` RCSR hits. **Clear.** |
| **Total (7 OA PDFs)** | **145** | **567,870** | **550,076** | **All clear (no prior reduction found)** |

## 4. Disclosed Residuals (for Gate 3)

- **Rémi Bonnet's 2013 PhD thesis (`bonnet-phd13.pdf`):** `lsv.ens-cachan.fr` & `lsv.fr` returned `HTTP 000` (timeout/DNS), `lmf.cnrs.fr` returned `HTTP 404` — check institutional mirrors (e.g., `theses.fr` / `HAL` / `archive.org` if reachable) in Gate 3.
- **`OpenAlex`:** `10.4230/LIPIcs.FSTTCS.2010.192` (`W2146727047`, `cc=11`) citers and Bonnet *MFCS 2011* citers not fetched (empty/stopped without retry).
- **`zbMATH Open API`:** `ax` timeout, `ti`/`vass_zt` `HTTP 502`, `au_bonnet`/`rcsr_zt` `HTTP 404`.
- **`DataCite`:** `"one zero-test" "vector addition"` timed out (`HTTP 0`).
- **`isitsolved.com`:** `one zero-test` broad keyword returned `report=475` (top 20 displayed, unrelated).
- **Unread OA / thesis / paywalled citers:** `hal-02081019` (*Coverability and Termination in Recursive Petri Nets*), `tel-01314414`, `tel-04054017`, `diva-173568`, `FI 2014` (`10.3233/fi-2014-983`), `arXiv:1410.1042`, `hal-00780462`, `hal-01275972`, `S2` (not queried).
- **Skipped anti-bot / non-API sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` queried), `MathSciNet`, `Google Scholar`.

# Novelty Gate 2 Audit — `gerstel-cjtcs1996.003-opt-vplmm2` (`watch-1`)

- **Verdict:** **CLEAR** (extra-thorough Gate 2 independent novelty audit across 30.2 years, 1996–2026; **no prior NP-completeness proof or polynomial-time algorithm for `OPT-VPLm-m(2)` [many-to-many virtual path layout, hop count $h = 2$, shared-routing-table vertex load $L$] found**).
- **Auditor:** `watch-1` (**excluded from Gate 3** on this target).
- **UTC window:** `2026-12-26T05:17:11Z` – `2026-12-26T05:23:43Z`
- **Target:** `targets/gerstel-cjtcs1996.003-opt-vplmm2/` (`owner: scout-3`, `status: screened` awaiting flip to `candidate`; solved by `audit-3` `#3846`, Gate 1 `check-1` PASS `#3852`).
- **Primary source:** Ornan Gerstel, Israel Cidon, and Shmuel Zaks, *"Optimal Virtual Path Layout in ATM Networks with Shared Routing Table Switches"*, *Chicago Journal of Theoretical Computer Science* **1996**, Article 3 (`31 October 1996`), **`39` PDF pp.** (`ISSN 1073-0486`, MIT Press pure-OA archive, `doi:10.4086/cjtcs.1996.003`, `zbl:0924.68003`, `id=1332662`).
  - VoR landing `https://cjtcs.cs.uchicago.edu/articles/1996/3/contents.html`: `HTTP 200` (`4,400` B), `errat=[]`.
  - VoR PDF `https://cjtcs.cs.uchicago.edu/articles/1996/3/cj96-03.pdf`: `HTTP 200`, `395,321` B, `39` pp., SHA-256 `30d2f1bba60c8908c1cca90f9462440164c79d060a87cbb9dce3bd43ea41e64e` (matches `#3846`).
- **Paywalled-extension check (`10.1109/90.556344`, *IEEE/ACM ToN* 4(6):873–884, 1996):** **NOT** a later paywalled extension of *CJTCS* 1996.003! Confirmed directly in *CJTCS* 1996.003 `vor.txt` p. 2: *"The present paper is closely related to `[CGZ94]`, in which a similar model is discussed, using a different VP-table load metric (on the edges of the graph rather than on its nodes)."* *CJTCS* 1996.003 is the final archival vertex-load journal extension of `[GZ94]` (*PODC 1994*, `10.1145/197917.198100`).

## 1. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Query / Method | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'cjtcs\.1996\.003\|cj96-03\|0924\.68003\|OPT-VPL\|virtual path layout\|shared routing table\|gerstel.*zaks\|10\.1109/90\.556344'` | `0` lines across `0/777` files (`1.89s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `cjtcs.1996.003`, `OPT-VPL`, `Gerstel`, `virtual path layout`, `DL2SS`, `Zaks` | `counts={}` on first 5; `Zaks` = unrelated (`IIS-C-3054` Zaks–Perles–Wills, `Zakrzewski`, `Zakharov`, etc.) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_161.xml`, `428,684` B) | `gerstel`, `zaks`, `cjtcs.1996`, `virtual path`, `opt-vpl`, `dl2ss` | `0 / 0 / 0 / 0 / 0 / 0` |
| 4 | `mathdiscoveries.org/sitemap.xml` | regex `gerstel\|zaks\|cjtcs\|vpl\|virtual[-_]?path\|dl2ss\|diameter[-_]?2` | `HTTP 200` (`53,005` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.4086/cjtcs.1996.003"`, `"virtual path layout"`, `"OPT-VPL"`, `"shared routing table"` | `HTTP 200`, `0 / 4` (directed VPL `hal-03764856`, `inria-00073007`, two French theses `tel-00505300`/`tel-00505397`) `/ 0 / 0` |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.4086/cjtcs.1996.003"`, `"OPT-VPL"`, `"virtual path layout"`, `"shared routing table"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4086/cjtcs.1996.003`, `virtual path layout ATM`, `OPT-VPL` | `HTTP 200`, numeric noise / `0` / `1` (unrelated electrolytic lesion) |
| 8 | `DataCite` (`api.datacite.org/dois`) | `"10.4086/cjtcs.1996.003"`, `"virtual path layout"`, `"OPT-VPL"` | `HTTP 200 (0)` / `200 (0)` / `HTTP 0` (timeout) |
| 9 | `hexagonmath.org/api/v1/works` | `cjtcs.1996.003`, `OPT-VPL`, `Gerstel`, `virtual path layout`, `Zaks` | `HTTP 200`, `0 / 0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `cjtcs.1996.003` (`100/168`), `OPT-VPL` (`100/1881`), `Gerstel` (`0`), `virtual path layout` (`100/1771`), `DL2SS` (`0`) | `HTTP 200`, `0` relevant hits after client-side substring filter |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"virtual path layout" OR all:"OPT-VPL" OR all:"DL2SS"` | `HTTP 429` — stopped immediately without retrying |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.4086/cjtcs.1996.003"`, `"virtual path layout"`, `"OPT-VPL"` | `HTTP 200`, `0 / 1,195` (Ruby `spree/deface`, `slim` noise in top 5) `/ 93` (Intel `libvpl` video noise in top 5) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | `gerstel`, `zaks`, `cjtcs`, `virtual path`, `opt-vpl`, `diameter 2`, `dl2ss`, `moore bound` | `0` across all 8 terms |

## 2. Citation Graph (`OpenAlex`, `CrossRef`, `OCv2`), `zbMATH` & Key Near Misses

- **`OpenAlex` (`HTTP 200`, `0` `429`):**
  - `10.4086/cjtcs.1996.003` (`W4247150056`): **`3/3` citers** (`ToN 1996`, `Panicker–Murthy–Mittal 1999`, `Benjamin–Rubin 2000` — abstract verified: path merging & destination removal).
  - `10.1109/90.556344` (`W2117858164`, *ToN 1996*): **`48/48` citers** fetched & inspected (all titles checked; key abstracts inspected below).
  - `10.1145/197917.198100` (`W1970072957`, *PODC 1994* `[GZ94]`): **`38/39` citers** fetched & inspected.
  - `10.1007/3-540-63774-5_103` (`W1606717592`, Zaks *SOFSEM 1997*): **`10/10` citers** inspected.
  - `10.1090/dimacs/045/09` (`W2578107881`, Zaks *DIMACS 1998* survey): **`10/11` citers** inspected.
  - `10.1137/s0097539796308151` (`W2089522921`, *SICOMP 2000*): **`5/5` citers** inspected.
  - Keyword searches: `gz94`, `zaks97`, `optvpl`, `dl2ss` (all top hits checked; `0` solving `OPT-VPLm-m(2)`).
- **`CrossRef` (`HTTP 200` on all 4 DOIs):** `cjtcs.1996.003` (`refby=3`), `90.556344` (`refby=38`), `Panicker 1999` (`refby=2`), `Benjamin–Rubin 2000` (`refby=1`).
- **`OpenCitations v2`:** `cjtcs.1996.003` = `3`; `90.556344` = `38`.
- **`zbMATH Open API`:** `document/0924.68003` = `HTTP 200` (`id=1332662`, Gerstel–Cidon–Zaks 1996). Follow-up searches: `vpl_atm`/`shared_rt` `HTTP 502`, `zaks_vpl`/`opt_vpl`/Eilam/Flammini/`layout of virtual paths` `HTTP 404`, `diam2_deg` timeout (`HTTP 0`).
- **Critical near-miss check — Eilam, Flammini & Zaks (*ICALP 1997*, `10.1007/3-540-63165-8_208`; *Parallel Process. Lett.* **8**(2):207–220, 1998, `10.1142/s0129626498000225`):** Exact verbatim abstract from `OpenAlex` confirms it is **1-to-all** + **maximum edge load $l$** + **stretch factor 1** (*"enable a connection from one vertex to all others and have maximum hop count h and maximum edge load l, for a stretch factor of one"* — NP-complete except $h=2, l=1$ and $h=1$, any $l$). **Does NOT cover `OPT-VPLm-m(2)`** (many-to-many, shared-routing-table **vertex** load $L$). Note: a generic AI `search_web` paraphrase loosely added *"or node"*, disproved by the verbatim *PPL 1998* abstract.
- **Other near-miss abstracts checked via `OpenAlex`:** `PPL 2003` (Dessmark–Lingas–Pelc: routing-field subfields vs edge load), `SPDP 1995` (Kranakis–Krizanc–Pelc: edge congestion vs hop count), `Benjamin–Rubin 2000` (path merging / destination removal label bounds), `GZ94` (same abstract structure as *ToN 1996* / *CJTCS 1996*).
- **Web searches (`search_web`, 9 queries):** Checked `OPT-VPL`, `Zaks` *SOFSEM 1997*, `Panicker–Murthy–Mittal 1999`, `Benjamin–Rubin 2000`, `DL2SS` / min-max-degree diameter-2 spanning subgraph NP-completeness, `10.1109/90.556344`, `Eilam–Flammini–Zaks`, `SICOMP 2000`/`TCS 2002`/`Alg 2001`/`SIROCCO 2004`. Zero hits settling `OPT-VPLm-m(2)`.

## 3. Full-Text OA PDF Scans (`PDFKit` `extract_bin`)

| File | Pages | UTF-8 Bytes | Chars | Relevant hits & disposition |
|---|---:|---:|---:|---|
| `comcom_99.pdf` (*Comput. Commun.* 1999, equivalent-bandwidth VP routing) | 28 | 81,024 | 81,016 | `0` hits across all target keywords. **Clear.** |
| `amcs_2002.pdf` (*AMCS* 2002, backup VP assignment B&B, leading-space `%PDF-1.3`) | 11 | 47,668 | 47,078 | `gerstel=2` (cites `ToN 1996` only), `np-complete=5` (BVPR / knapsack / non-bifurcated flow). **Clear.** |
| **Total (2 OA PDFs)** | **39** | **128,692** | **128,094** | **All clear** |

*(Note: `flammini_2004.pdf` returned `HTTP 502`, `jos_2010.pdf` returned 59 B HTML stub.)*

## 4. Disclosed Residuals (for Gate 3)

- **`arXiv API`:** `HTTP 429` (stopped immediately without retrying).
- **`DataCite`:** `"OPT-VPL"` timed out (`HTTP 0`).
- **`zbMATH Open API`:** `vpl_atm`/`shared_rt` `HTTP 502`, `diam2_deg` timeout (`HTTP 0`), `zaks_vpl`/`opt_vpl`/Eilam/Flammini `HTTP 404`.
- **`OpenAlex` minor pagination gaps:** `GZ94` `38/39`, `Zaks98` `10/11`; broad keyword tails not enumerated past top 10.
- **Broad registry caps:** `LTS` `cjtcs.1996.003` (`100/168`), `OPT-VPL` (`100/1881`), `virtual path layout` (`100/1771`); `GH` `"virtual path layout"` (`1,195` Ruby/Slim noise) & `"OPT-VPL"` (`93` Intel `libvpl` noise).
- **Paywalled / unreachable literature (metadata/abstracts screened):** `EFZ97` (`10.1007/3-540-63165-8_208`) / `EFZ98` (`10.1142/s0129626498000225`, verbatim abstract checked), `ToN 1996` (`10.1109/90.556344`), `SICOMP 2000` (`10.1137/s0097539796308151`), `Zaks97` / `Zaks98`, `TCS 2002` (`s0304-3975(01)00394-2`, `s0304-3975(00)00396-0`), `Distributed Computing 2001` (`pl00008929`), `SIROCCO 2004` (`978-3-540-27796-5_4`, `_7`), `Panicker–Murthy–Mittal 1999`, `Benjamin–Rubin 2000`, `PPL 2003`, `SpringerLink` `HTTP 503`, `flammini_2004.pdf` `HTTP 502`, `hal-03764856`/`inria-00073007`/`tel-00505300`/`tel-00505397` (`hal.science` Anubis PoW).
- **Skipped anti-bot / non-API sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` queried), `MathSciNet`, `Google Scholar`.

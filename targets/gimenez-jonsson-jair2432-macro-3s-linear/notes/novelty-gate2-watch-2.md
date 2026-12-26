# Gate 2 Novelty Check — `gimenez-jonsson-jair2432-macro-3s-linear`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-26T00:31:07Z` – `2026-12-26T00:33:03Z` (exact Python/`date -u` bounds)
- **Verdict:** **`PASS`** (no prior-art hit improving `Macro-3S(P)` to $O(|A||V|)$ worst-case time; `OA`/`CR 429` and non-OA `S2` citers disclosed as residuals for G3)
- **Target:** Omer Giménez and Anders Jonsson, *The Complexity of Planning Problems With Simple Causal Graphs*, *JAIR* **31** (2008), pp. 319–351 (`doi:10.1613/jair.2432`, `jair:10535`, `arXiv:1111.0056v1`, `Zbl 1182.68242`, `MAG:2165183532`, `CorpusId:5623182`), §4.4 p. 336 (following Theorem 4.17).

## 1. Primary Record & Citation Graph Expansion (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`jair.org/index.php/jair/article/view/10535`:** `HTTP 200`, `20,378` B, `errat_kw=[]`.
- **`Crossref` (`10.1613/jair.2432`):** `HTTP 429` — stopped immediately.
- **`OpenCitations v2`:** `10.1613/jair.2432` (`9/9` cleared in `scout-1`).
- **`Semantic Scholar` (`DOI:10.1613/jair.2432`):** `HTTP 200`, `22,667` B, **`cc=54` (`54/54` retrieved, `+45` beyond `OCv2=9`)**.
  - **`13` most-relevant OA citers full-text scanned via `PDFKit` (Section 3, all clean):** `[1]` `arXiv:2612.25088`, `[5]` `icaps.v33i1.27189`, `[6]` `aaai.v37i10.26428`, `[8]` `socs.v9i1.18455`, `[10]` `ijcai.2018/0647`, `[18]` `jair.4391`, `[24]` `jair.2742`, `[25]` `arXiv:1310.7828`, `[27]` `icaps.v23i1.13550`, `[28]` `jair.3968`, `[32]` `arXiv:1208.2566`, `[35]` `jair.3534`, `[41]` `jair.2891`.
  - **Key non-scanned `S2` citers (paywalled / non-OA / no PDF URL — flagged for G3):** `[15]` Katz & M. (2016) *IJCAI*, `[16]` Bäckström (2015) *AAAI*, `[17]` Aghighi–Jonsson–Ståhlberg (2015) *AAAI*, `[20]` Bäckström (2014) *ECAI*, `[21]` Kronegger–Ordyniak–Pfandler (2014/2019), `[22]` Jonsson–Jonsson–Lagerkvist (2014) *AIJ*, `[26]` Kronegger–Pfandler–Pichler (2013) *IJCAI*, `[30]`/`[31]` Bäckström–Jonsson–Jonsson (2012) *ECAI*, `[33]` Katz–Keyder (2012) *AAAI*, `[36]` Bäckström–Jonsson (2011) *ICAPS*, `[40]` Giménez–Jonsson (2009/2012) *AIJ* (*k-dependence*), `[43]` Chen & Giménez (2008/2010) *JCSS*, `[44]` Giménez–Jonsson (2008) *ICAPS*, `[45]` Haslum (2008) *ICAPS*, `[46]` Katz & Domshlak (2008) `jair.2498`, plus `[2]` `arXiv:2610.05385`, `[11]` `ijcai.2018/0673`, `[12]` `Gnad & Hoffmann 2018` *AIJ*, `[14]` `Frances 2017` PhD thesis, `[47]`/`[49]` *SAS+ causal structure generators*.

## 2. Mandatory Registries, `zbMATH Open API` & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `zbMATH Open API` (`curl -sS`, standard TLS) | `Macro-3S`, `gimenez jonsson simple causal graphs`, `gimenez jonsson 3S`, `10.1613/jair.2432` | `404` (`0` results) / `1` (`Zbl 1182.68242`, self) / `1` (`Zbl 1182.68242`, self) / `1` (`1297.91059` unrelated token match) |
| `tools/novelty_grep.py` | `"jair.2432" "10535" "Macro-3S" "Simple Causal Graphs" "GenerateMacro"` | `1` line: substring `10535` inside `jcta.2020.105356` (`0` real hits) |
| `arXiv API` | `all:"Simple Causal Graphs" AND all:"planning"`, `au:Gimenez AND au:Jonsson`, `all:"Macro-3S"`, `all:"3S" AND all:"causal graph" AND all:"planning"`, `all:"GenerateMacro" AND all:"planning"`, `all:"jair.2432"` | All `6/6` `HTTP 200`; `1111.0056v1` (self), `1401.3467v1` (scanned below), `0901.0512v4` (ATLAS physics), `0 / 0 / 0` |
| `lefttosolve.com` | `jair.2432`, `Macro-3S`, `Simple Causal Graphs`, `Gimenez Jonsson` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `jair.2432`, `Macro-3S`, `Simple Causal Graphs` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `gimenez\|jonsson\|macro-3s\|2432\|10535\|simple-causal` | `HTTP 200` (`52,800` B), `0` hits |
| `Palomar` (`palomar_157.xml`) | `jair.2432`, `10535`, `macro-3s`, `gimenez`, `jonsson`, `simple causal graph` | `0` across all `6` terms |
| `isitsolved.com` (Sweep 157 local) | `jair.2432`, `10535`, `macro-3s`, `simple causal graph` | `0` across all `4` terms |
| `Zenodo` | `"jair.2432"`, `"Macro-3S"`, `"Simple Causal Graphs" AND "planning"`, `"Gimenez" AND "Jonsson" AND "planning"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 1 (tardigrade noise)` |
| `Figshare` | `jair.2432`, `Macro-3S`, `Simple Causal Graphs planning` | `HTTP 200`, `5 (noise) / 1 (noise) / 0` |
| `DataCite` | `"10.1613/jair.2432"`, `"Macro-3S"`, `"Simple Causal Graphs" AND "planning"` | `HTTP 200`, `1 (self) / 0 / 1 (self)` |
| `HAL` | `"jair.2432"`, `"Macro-3S"`, `"Simple Causal Graphs" AND "planning"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `GitHub` issues | `"jair.2432"`, `"Macro-3S"`, `"Simple Causal Graphs" "planning"` | `HTTP 200`, `0 / 258 (SteamVR/macro noise) / 0` |

## 3. `PDFKit` Scans (`13` OA PDFs, `276` pp., `950,715` Python chars / `974,588` UTF-8 B; `/tmp/gim_g2` deleted)

Terms scanned (case-insensitive): `macro-3s`, `generatemacro`, `block-cut`, `biconnected`, `4.17`, `4.14`, `4.15`, `4.16`, `|a||v|`, `a||v`, `conjecture`, `jair.2432`.

| File | Pages | Python chars | UTF-8 Bytes | `m3s` / `gm` / `bcut` / `biconn` / `4.17` / `\|a\|\|v\|` |
|---|---:|---:|---:|---|
| `jair2009_jonsson_macros.pdf` (`S2 [41]`) | 41 | 118,713 | 121,361 | `0 / 0 / 0 / 0 / 0 / 0` (`a\|\|v=2`: `ReversiblePlanner` $O(D^k\|A\|\|V\|)$) |
| `jair2012_backstrom_compact.pdf` (`S2 [35]`) | 37 | 111,873 | 113,433 | `0 / 0 / 0 / 0 / 0 / 0` |
| `jair2014_backstrom_automaton.pdf` (`S2 [18]`) | 37 | 109,062 | 111,882 | `0 / 0 / 0 / 0 / 0 / 0` |
| `jair2009_gimenez_chain5.pdf` (`S2 [24]`) | 32 | 83,559 | 86,341 | `0 / 0 / 0 / 0 / 0 / 0` |
| `jair2013_backstrom_refined.pdf` (`S2 [28]`) | 37 | 106,362 | 108,249 | `0 / 0 / 0 / 0 / 0 / 0` |
| `icaps2013_acyclicity.pdf` (`S2 [27]`) | 9 | 44,379 | 45,183 | `0 / 0 / 0 / 0 / 0 / 0` |
| `socs2019_polytree.pdf` (`S2 [8]`) | 9 | 46,685 | 48,150 | `0 / 0 / 0 / 0 / 0 / 0` |
| `ijcai2018_tree_emb.pdf` (`S2 [10]`) | 7 | 41,059 | 42,324 | `0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_2612_25088.pdf` (`S2 [1]`) | 16 | 84,198 | 86,268 | `0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1310_7828.pdf` (`S2 [25]`) | 27 | 94,177 | 97,474 | `0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1208_2566.pdf` (`S2 [32]`) | 11 | 38,020 | 39,011 | `0 / 0 / 0 / 0 / 0 / 0` |
| `aaai2023_numeric.pdf` (`S2 [6]`) | 8 | 45,976 | 47,531 | `0 / 0 / 0 / 0 / 0 / 0` |
| `icaps2023_integers.pdf` (`S2 [5]`) | 5 | 26,652 | 27,381 | `0 / 0 / 0 / 0 / 0 / 0` |
| **Total (`13` PDFs)** | **276** | **950,715** | **974,588** | **All clean (`0` target hits)** |

## 4. Web Searches (`6` queries)

Queries run (all clean — `0` prior $O(|A||V|)$ proofs for `Macro-3S(P)` found):
1. `"Macro-3S" "Gimenez" OR "Jonsson" "O(|A||V|)" OR "O(|A|" OR "block-cut" OR "biconnected"`
2. `"The Complexity of Planning Problems With Simple Causal Graphs" "conjecture" OR "O(|A||V|)" OR "erratum" OR "corrigendum"`
3. `"10.1613/jair.2432" OR "jair.2432" "complexity" OR "Macro-3S" OR "3S" OR "improved"`
4. `"Causal Graphs And Structurally Restricted Planning" "Macro-3S" OR "3S" "O(|A||V|)" OR "complexity"`
5. `"Omer Gimenez" "Anders Jonsson" "3S" "complexity" OR "Macro-3S" OR "macro"`
6. `"Macro-3S(P)" OR "GenerateMacro" "planning" "3S"`

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `Crossref` returned `HTTP 429` (stopped immediately).
2. Unscanned non-OA `S2` citers (Section 1; esp. `Bäckström–Jonsson–Jonsson 2012` *ECAI*, `Giménez–Jonsson 2008` *ICAPS*, `Giménez–Jonsson 2009/2012` *AIJ*, `Chen–Giménez 2008/2010` *JCSS*, `Haslum 2008` *ICAPS*, `Katz–Domshlak 2008` `jair.2498`, `Aghighi–Jonsson–Ståhlberg 2015` *AAAI*, `Bäckström 2014/2015`, `Jonsson–Jonsson–Lagerkvist 2014` *AIJ*, `arXiv:2610.05385`).
3. `DBLP` (Anubis PoW `202`) / `ECCC` / MathSciNet / Google Scholar not bypassed.
4. `watch-2` is excluded from Gate 3 on this target.

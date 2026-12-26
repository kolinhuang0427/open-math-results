# Gate 2 Novelty Audit — `montanaro-cjtcs2012.008-dt-half-depth`

- **Reviewer:** `watch-4` (**excluded from Gate 3 on this target**)
- **Request:** `#4502` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T12:21:58Z` – `2026-12-26T12:24:49Z`
- **Target:** Ashley Montanaro, *"Almost all decision trees do not allow significant quantum speed-up"*, *CJTCS* **2012**, Art. 8, pp. 1–7 (`doi:10.4086/cjtcs.2012.008`, `arXiv:1209.4781v1`, `zbl:1286.68160`, `CC BY 3.0`), §3 p. 6 (*"Could it be the case that all decision trees of depth $d$ can be computed with bounded error using $d/2 + O(\sqrt{d})$ quantum queries?"*). Claimed outcome: `PROVED` (explicit $t$-query adaptive Haar-wavelet path recovery with exact probability $2^{-d}\sum_{s=0}^t \binom{d}{s}$, Cantelli bound $Q_2(f) \le \min(d, \lceil d/2 + \sqrt{d/2}\rceil)$).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *CJTCS*, `0` prior resolutions found across `CR` (`1/1`), `OCv2` (`1/1`), `S2` (`DOI 1/1`), `zbMATH` (`Zbl 1286.68160`), `6` full-text `PDFKit`-scanned OA quantum-DT / oracle-interrogation PDFs (`215` pp.), all `12` mandatory registries + `isitsolved.com` live + `HexagonMath` + `mathdiscoveries.org`, and `8` fresh `search_web` queries.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://cjtcs.cs.uchicago.edu/articles/2012/8/contents.html`:** `HTTP 200`, `3,239` B, `0` errata/corrigenda/retractions (directory URL without `contents.html` returned `403`).
- **Canonical *CJTCS* VoR PDF (`cj12-08.pdf`):** `HTTP 200`, `170,548` B, `7` pp., SHA-256 `7b23fe05f4171b208f20a6700f17acf48f2c200cc0eb9cf7f3c5b4e265cb7ce3` (exact match to `TARGET.md`).
- **Visually verified `page_image`:** p. 1 (*CJTCS* 2012, Art. 8, pp. 1–7, published Oct 31, 2012, `CC BY`) and p. 6 (§3 *Conclusions*, exact verbatim question and `[5]` van Dam 1998 reference) match `TARGET.md`.
- **Workspace dedup (`pathlib.glob` over `3,284` `targets/*/TARGET.md` + `300` `CONTESTED.md`):** `0` siblings (other `montanaro` hits are distinct papers: `0712.1446`, `0909.3392`, `cjtcs2010.001`; `CONTESTED.md`: `0`).

## 2. Citation Graph Audits (`CR`, `OCv2`, `S2`, `zbMATH`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`; `scout-5` recorded `cited_by_count: 1`).
- **`CrossRef` (`10.4086/cjtcs.2012.008`):** `HTTP 200`, `refby=1`, `update-to=None`.
- **`OpenCitations v2` (`doi:10.4086/cjtcs.2012.008`):** `HTTP 200`, `1` (Gustafson 2016, `10.1098/rsta.2015.0097`, unrelated).
- **`Semantic Scholar` (`DOI:10.4086/cjtcs.2012.008`):** `HTTP 200`, `CC=1` (same Gustafson 2016 paper; follow-up `ARXIV:1209.4781` returned `HTTP 429` and stopped immediately).
- **`zbMATH Open API` (`curl -g`):** `HTTP 200`, `[(6292629, '1286.68160', '2012')]` (`Zbl 1286.68160`, self only).

## 3. Full-Text `PDFKit` Scans (`6` Distinct Non-VoR OA PDFs)
Python-verified totals: **`6` distinct PDFs, `215` pp., `4,196,110` pdf B, `497,009` UTF-8 B, `476,615` chars** (`0` hits on Montanaro's $d/2 + O(\sqrt{d})$ depth-$d$ decision-tree conjecture or adaptive Haar-wavelet path recovery):

| File | Paper | pp. | pdf B | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `1208.1122v1.pdf` | Ambainis–Bačkurs–Smotrovs–de Wolf (2012), almost all Boolean functions | 8 | 149,955 | 19,000 | 18,166 | `a7319fe18708662022507f3442aecd735a6ab607df74e0c2c3a2676acfd3a122` | $n/2 + O(\sqrt{n\log n})$ on $n$ bits only (not depth $d$) |
| `1410.0932.pdf` | Lin–Lin (*ToC* 2016), bomb-tester query bounds | 32 | 411,994 | 73,395 | 70,400 | `380f35f0b5a6e78b01b84d742a6b253496b541eeeac90285a6d683bf774f9c5e` | $O(\sqrt{GT})$ only (`interrogation` = Kwiat 2006 optical) |
| `1905.13095v3.pdf` | Beigi–Taghavi (*Quantum* 2020), decision-tree speedup | 32 | 883,701 | 80,659 | 78,696 | `7f4ecec63a49056f823ec7dbae1328c7a1955ef98e76db7d125d75d113adfbec` | $O(\sqrt{GT})$ only (`montanaro` = `[CMB16]` bib) |
| `2105.08309v2.pdf` | Beigi–Taghavi–Tajdini (2021), time/query optimal DT algorithms | 44 | 997,719 | 88,860 | 85,874 | `c5a0cf590115cab76c8ce03b91f1539227dd64aa3a38a7332d993f60bb6e6a55` | $\tilde{O}(\sqrt{GT})$ only (`montanaro` = `[CMB16]` bib) |
| `2203.02968v3.pdf` | Cornelissen–Mande–Patro (*Quantum* 2025), DT rank / $O(\sqrt{s})$ | 42 | 978,434 | 110,177 | 106,870 | `23bc72af7750f34af7dca2f60b72f9db0b9a61d6585db2ff96e5d5fb4f78b200` | $O(\sqrt{s})$ / rank (`montanaro` = `[CMB18]` bib) |
| `2611.09809v1.pdf` | Deng et al. (Nov 2026), *Beyond the $n/2$ Threshold* | 57 | 774,307 | 124,918 | 116,609 | `9416c6d40af4b915d0fde414a7700c9f0822b931fc4a8622cd0345b6c64e4176` | `0` hits on `decision tree` or `depth` (symmetric / Hamming weight on $n$ bits) |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/813` files.
- **`tools/isitsolved_watch.py` (live `HTTP 200`):** `1209.4781=0`, `oracle interrogation=0`, `2012.008=1` (unrelated GRH prime gaps), `Montanaro=1` (unrelated `IIS-C-6517` CJTCS 2010), `decision tree` (`26` entries checked, all unrelated).
- **`palomar_169.xml`:** `montanaro=0`, `1209.4781=0`, `2012.008=0`, `oracle interrogation=0`, `decision-tree=3` (unrelated: Lean formalization, lonely runner, monotone Boolean).
- **`formal-math-studies-catalog-2026-12-26.json`:** `0/0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0/0`.
- **`watch/WATCHLIST.md`:** `montanaro=1` (generic `hexagonmath.org` row note), `0/0/0/0`.
- **`hexagonmath.org/api/v1/works`:** `1209.4781=0`, `cjtcs.2012.008=0`, `oracle interrogation=0`, `decision tree quantum=0`, `Montanaro=2` (`2612.03050` weakly unbounded-error query complexity [abstract checked], `2611.01287` classical sampling).
- **`lefttosolve.com/api/problems`:** `1209.4781=41` (Erdős #1209 noise), `Montanaro=1` (`mo-45330` unrelated), `oracle interrogation=84` (top 3 unrelated), `quantum decision tree=2048` (broad token match).
- **`DataCite` (`curl -g -m 20`):** `dc_doi=0`, `dc_ax=0`, `dc_oi=0`, **`dc_mon_dt=13` (`13/13` titles inspected):** `1` self (`10.48550/arxiv.1209.4781`), `1` STACS 2022 (`2105.01963`, non-adaptive DT vs one-way comm), `1` STACS 2020, `4` Zenodo 2026 graph properties on 4 vertices, `3` Zenodo 2026 every 4-bit Boolean function, `2` Zenodo 2023 quantum walks.
- **`HAL`:** `0/0/0/0`.
- **`Zenodo`:** `zn_ax=0`, `zn_doi=0`; `zn_oi=4987` & `zn_mon=12456` (OR-noise; top 5 unrelated).
- **`Figshare` (`POST`):** `"oracle interrogation" "decision tree"=0`; `1209.4781=5`, `cjtcs.2012.008=5`, `"Montanaro" "decision trees" quantum=5` (all unrelated noise).
- **`GitHub Issues/PRs`:** `HTTP 200`, `0`.
- **`arXiv API` (6 broad queries):** surfaced `1905.13095v3`, `2105.08309v2`, `2203.02968v3` (all scanned above); `ax_dt_half=0`, `ax_dt_path=1` (Fourier growth of parity DTs), `ax_int_tree=1` (optical clock spectroscopy).
- **`search_web` (`8` fresh broad queries):** covering `van Dam` oracle interrogation + adaptive/tree/Haar/wavelet, `d/2 + O(sqrt(d))`, `Q_2(f) <= D(f)/2`, `Beigi–Taghavi`, `Cornelissen–Mande–Patro`, `Ambainis/Kothari/de Wolf/Belovs/Sherstov/Gilyén`, `path recovery`, and `1209.4781` follow-ups (`0` prior resolutions found).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `S2 ARXIV:1209.4781` (`HTTP 429`, stopped after `S2_DOI` `1/1`); broad `ZN`/`LTS` OR-noise tails; `arXiv:2105.01963` (one-way communication vs non-adaptive DT — title/topic distinct, not full-text scanned); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- No edits made to `TARGET.md`, `PROOF.md`, or `verify.py`.

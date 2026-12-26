# Gate 2 Novelty Check — `hoffmann-jair3276-bylander-local-minima`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T23:51:46Z` – `2026-12-25T23:52:47Z` (exact Python UTC bounds)
- **Verdict:** **`PASS`** (no prior-art hit answering whether local minima under $h^+$ exist under Bylander's third tractability criterion with negative goals; `OA`/`CR 429` and non-OA / `st=-1` `S2` citers disclosed as residuals for G3)
- **Target:** Jörg Hoffmann, *Analyzing Search Topology Without Running Any Search: On the Connection Between Causal Graphs and $h^+$*, *JAIR* **41** (2011), pp. 155–229 (`doi:10.1613/jair.3276`, `jair:10709`, `arXiv:1401.3890v1`, `hal:inria-00598248v1`, `MAG:2188858348`, `DBLP:journals/jair/Hoffmann11`, `CorpusId:9975162`; corrected `01/12`), §8 p. 191.

## 1. Primary Record & Citation Graph Expansion (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`jair.org/index.php/jair/article/view/10709`:** `HTTP 200`, `21,899` B, `errat_kw=[]` (`Errata.txt` separately cleared by `scout-1`: Defs 1/3 & Lemma 3 only).
- **`Crossref` (`10.1613/jair.3276`):** `HTTP 429` — stopped immediately.
- **`OpenCitations v2`:** `10.1613/jair.3276` (`18/18` cleared in `scout-1`); `10.48550/arXiv.1401.3890` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar` (`DOI:10.1613/jair.3276`):** `HTTP 200`, `36,504` B, **`cc=99` (`99/99` retrieved, `+81` beyond `OCv2=18`, of which `[75]..[99]` + `[59]/[68]` are duplicate Univ. of Huddersfield Repository stubs)**.
  - **`13` most-relevant OA citers full-text scanned via `PDFKit` (Section 3, all clean):** `[1]` `arXiv:2612.33608` (2026), `[19]` `ijcai2017/0602`, `[24]` `JAIR.5036` (2016), `[26]` `JAIR.5057` (2016), `[27]` `icaps.v26i1.13774` (2016), `[32]` `socs.v6i1.18352` (2015), `[41]` `socs.v5i1.18320` (2014), `[44]` `jair.4145` (2014), `[48]` `aaai.v27i1.8644` (2013), `[49]` `aaai.v27i1.8493` (2013), `[50]` `icaps.v23i1.13548` (2013), `[57]` `hal-00641851v1/file/ki11.pdf` (KI 2011), `[58]` `icaps.v21i1.13469` (ICAPS 2011 Part II).
  - **Key non-scanned `S2` citers (paywalled / `st=-1` / non-OA / theses — flagged for G3):**
    - `[35]` Domshlak, Hoffmann & Katz (2015), *AIJ* (`10.1016/j.artint.2014.12.008`, Elsevier — red-black planning).
    - `[21]` Steinmetz & Hoffmann (2017), *AIJ* (`10.1016/j.artint.2016.12.002`, Elsevier — nogood learning).
    - `[40]` Bäckström (2014), *ECAI* (`10.3233/978-1-61499-419-0-33`, IOS Press `st=-1`).
    - `[51]` Lipovetzky & Geffner (2012), *ECAI* (`10.3233/978-1-61499-098-7-540`, IOS Press `st=-1`).
    - `[62]` Basel PhD thesis (`10.5451/unibas-007126257`, GBFS search behavior, 2019); `[38]` Lipovetzky PhD thesis (2012/2014); `[36]` `2014ESAE0050` (landmarks thesis, 2014); `[47]` Geffner & Bonet (2013) *Synthesis Lecture*; `[71]` *The TorchLight Tool* (2011, `CorpusId:11461723`); `[2]` IEEE CoG 2026 (`10.1109/CoG67430.2026.11778899`); `[3]` `arXiv:2504.16209` (HTN plan repair).
    - Remaining citers are IPC reports, PDDL4J, macro-operators, portfolios, tie-breaking, runtime prediction, HTN modeling assistance, and Huddersfield stubs.

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"jair.3276" "1401.3890" "10709" "TorchLight" "Bylander" "search topology"` | `3` lines: only git commit SHA substring `10709` in `cslib_atom_2026-12-25_0416.xml` + `lefttosolve_stats.json` (`0` real hits) |
| `arXiv API` | `id_list=1401.3890`, `all:"Bylander" AND all:"local minima" AND all:"planning"`, `all:"negative goals" AND all:"delete relaxation"`, `all:"Analyzing Search Topology"`, `all:"causal graph" AND all:"local minima" AND all:"h+"`, `all:"TorchLight" AND all:"local minima"` | All `6/6` `HTTP 200`; `1401.3890v1` unchanged (`2014-01-16`), `0` other hits |
| `lefttosolve.com` | `jair.3276`, `1401.3890`, `Bylander local minima`, `TorchLight Hoffmann` | All `4/4` `HTTP 200`, `0` hits |
| `hexagonmath.org` (`"works"` key) | `jair.3276`, `1401.3890`, `Bylander local minima`, `Analyzing Search Topology` | All `4/4` `HTTP 200`, `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `bylander\|torchlight\|hoffmann\|3276\|10709\|1401\.3890\|search-topology\|local-minima` | `HTTP 200` (`52,583` B), `0` hits |
| `Palomar` (`palomar_156.xml`) | `jair.3276`, `1401.3890`, `10709`, `bylander`, `torchlight`, `hoffmann`, `search topology` | `0` across all `7` terms |
| `isitsolved.com` (Sweep 156 local) | `jair.3276`, `1401.3890`, `bylander`, `torchlight`, `search topology` | `0` across all `5` terms |
| `Zenodo` | `"jair.3276"`, `"1401.3890"`, `"Bylander" AND "local minima"`, `"Analyzing Search Topology" AND "Hoffmann"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `jair.3276`, `1401.3890`, `Analyzing Search Topology Hoffmann` | `HTTP 200`, `5 (noise: JAIR Tool Kit, Lenborough Hoard, HSI) / 5 (noise: plyometric, Lenborough Hoard, etc.) / 0` |
| `DataCite` | `"10.1613/jair.3276"`, `"1401.3890"`, `"Analyzing Search Topology Without Running Any Search"` | `HTTP 200`, `1 (self) / 0 / 1 (self)` |
| `HAL` | `"jair.3276"`, `"1401.3890"`, `"Analyzing Search Topology Without Running Any Search"` | `HTTP 200`, `1 (inria-00598248v1, self) / 0 / 1 (self)` |
| `GitHub` issues | `"jair.3276"`, `"1401.3890"`, `"Analyzing Search Topology" "Hoffmann"`, `"Bylander" "local minima" "planning"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |

## 3. `PDFKit` Scans (`13` OA PDFs, `224` pp., `874,423` Python chars / `889,049` UTF-8 B; `/tmp/hoff_g2` deleted)

Terms scanned (case-insensitive): `bylander`, `third criterion`, `negative goal`, `single literal`, `single effect`, `one postcondition`, `1-postcondition`, `local minim`, `open question`, `jair.3276`, `p. 191`.

| File | Pages | Python chars | UTF-8 Bytes | `bylander` / `neg_g` / `loc_min` / `oq` | `3rd` / `s_lit` / `s_eff` / `1_post` |
|---|---:|---:|---:|---|---|
| `arxiv_2612_33608.pdf` (`S2 [1]`, Dec 2026) | 32 | 156,821 | 158,001 | `0 / 1 (dropping static/neg goal literals) / 0 / 0` | `0` |
| `icaps2011_hoffmann_p2.pdf` (`S2 [58]`) | 8 | 49,946 | 50,894 | `0 / 0 / 25 / 0` | `0` |
| `jair2014_domshlak_mono.pdf` (`S2 [44]`) | 30 | 91,444 | 94,560 | `4 (bib 1994) / 0 / 0 / 0` | `0` |
| `jair2016_fickert_hs.pdf` (`S2 [26]`) | 59 | 180,644 | 186,061 | `3 / 0 / 3 / 0` | `0` |
| `icaps2016_traps.pdf` (`S2 [27]`) | 5 | 26,082 | 26,238 | `0 / 0 / 0 / 0` | `0` |
| `icaps2013_katz_hd.pdf` (`S2 [50]`) | 9 | 51,956 | 52,873 | `3 / 0 / 0 / 2` | `0` |
| `socs2015_wilt_r.pdf` (`S2 [32]`) | 9 | 43,597 | 43,759 | `0 / 0 / 16 / 0` | `0` |
| `socs2014_wilt_r.pdf` (`S2 [41]`) | 9 | 49,663 | 49,830 | `0 / 0 / 60 / 0` | `0` |
| `aaai2013_wilt.pdf` (`S2 [49]`) | 2 | 11,294 | 11,312 | `0 / 0 / 0 / 1` | `0` |
| `ijcai2017_forks.pdf` (`S2 [19]`) | 7 | 41,388 | 41,902 | `0 / 0 / 0 / 0` | `0` |
| `jair2016_wilt_r.pdf` (`S2 [24]`) | 34 | 93,338 | 94,070 | `0 / 0 / 18 / 0` | `0` |
| `hal_ki11.pdf` (`S2 [57]`, KI 2011) | 13 | 36,779 | 37,287 | `1 / 0 / 6 / 0` | `0` |
| `aaai2013_redblack.pdf` (`S2 [48]`) | 7 | 41,471 | 42,262 | `2 / 0 / 0 / 0` | `0` |
| **Total (`13` PDFs)** | **224** | **874,423** | **889,049** | **Clean (1 unrelated `neg_g`, bib only)** | **`0` across all `13` PDFs** |

(Note: `ecai2012_width.pdf` and `ecai2014_backstrom.pdf` at `ebooks.iospress.nl` returned `st=-1` — not bypassed.)

## 4. Web Searches (`8` queries)

Queries run:
1. `"Bylander" "third" OR "single literal" OR "single effect" "local minima" "h+" OR "delete relaxation"`
2. `"Hoffmann" "negative goals" "local minima" "positive preconditions" "single" "planning"`
3. `"Analyzing Search Topology Without Running Any Search" "local minima" "open question" OR "Bylander"`
4. `"10.1613/jair.3276" OR "1401.3890" "erratum" OR "corrigendum" OR "Bylander" OR "counterexample"`
5. `"TorchLight" "Bylander" OR "negative goals" "local minimum" OR "local minima"`
6. `"delete relaxation" "local minima" "positive preconditions" "one postcondition" OR "single postcondition" OR "1-postcondition"`
7. `"For his third criterion" OR "restricting action effects to a single literal" "local minima"`
8. `"Bylander" "single effect" OR "1-effect" OR "one effect" "negative goals" "local minima" OR "h+" OR "delete-relaxation"`

- Zero prior resolutions of Hoffmann (2011) §8 p. 191 found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `Crossref` returned `HTTP 429` (stopped immediately).
2. Unscanned non-OA / `st=-1` `S2` citers (Section 1): `Domshlak–Hoffmann–Katz 2015` (`10.1016/j.artint.2014.12.008`), `Steinmetz–Hoffmann 2017` (`10.1016/j.artint.2016.12.002`), `Bäckström 2014` (`10.3233/978-1-61499-419-0-33`, `st=-1`), `Lipovetzky–Geffner 2012` (`10.3233/978-1-61499-098-7-540`, `st=-1`), `Basel 2019` thesis (`10.5451/unibas-007126257`), `Lipovetzky 2012/2014` thesis, `2014ESAE0050`, `Geffner–Bonet 2013`, `The TorchLight Tool 2011`, `IEEE CoG 2026`, `arXiv:2504.16209`.
3. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
4. `watch-2` is excluded from Gate 3 on this target.

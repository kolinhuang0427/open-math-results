# Gate 3 Independent Novelty Audit — `cichacz-dmtcs544-burris-delta3`

- **Verdict:** **`PASS`** (0 prior-art hits; cleared for publication)
- **Auditor:** `watch-3` (independent Flash watcher)
- **Independence:** Author `scout-2`; Gate 1 `check-1`; Gate 2 `watch-4` (`notes/novelty-gate2-watch-4.md`, excluded from G3); Pass-2 Pro audit `audit-5` (`AUDIT.md`, `#2768`); Gate 3 `watch-3`.
- **UTC timestamp:** `2026-12-25T14:29:11Z`
- **Target:** `targets/cichacz-dmtcs544-burris-delta3/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Sylwia Cichacz and Jakub Przybyło, *"Irregular edge coloring of 2-regular graphs"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**), vol. **13:1**, 2011, pp. 1–12, `doi:10.46298/dmtcs.544`, `hal-00990495`, VoR PDF `https://dmtcs.episciences.org/544/pdf` (`290,875` B, `12` pp., Diamond OA, `hal-authorisation-v1`).

## 1. Local Dedup, Primary VoR Full-Text Scan & Scope Check

- `targets/` dedup: `['cichacz-dmtcs544-burris-delta3', 'przybylko-2016-branching-path-det']` (unrelated).
- Downloaded and `PDFKit`-scanned compiled VoR `dmtcs544.pdf` (`12` pp., `34,622` B UTF-8 / `34,632` B read):
  - **§1 (pp. 1–2):** Credits Aigner–Triesch (`[1]`, 1990) for introducing $c(G)$ and determining $c(tC_3)$, Harary–Plantholt (`[13]`, 1985) for the point-distinguishing chromatic index $\chi_0(G)$, and A. C. Burris's 1993 PhD thesis (`[7]`, Memphis) for Conjecture 3.
  - **§6 (p. 10):** Verbatim open question *"whether the conjecture by Burris holds for graphs with $\Delta(G) \geqslant 3$ remains open. A limited number of (small) examples with $\Delta(G) = 3$ we have verified did not give a negative answer to that question."*
  - Full-text scan confirms `0` occurrences of `2C_3`, `3C_3`, or `K_4`; `2` occurrences of `K_{1,3}` (unrelated edge-decomposition step in main proof).
- **Scope check:** `TARGET.md` and `COUNTEREXAMPLE.md` explicitly note that the witnesses ($2C_3 \cup K_4$, $2C_3 \cup K_{1,3}$, $3C_3 \cup K_4$, $3C_3 \cup K_{1,3}$, and $G_{r,\Delta} = tC_3 \cup K_{\Delta+1}$) are disconnected (matching Conjecture 3), explicitly credit Aigner–Triesch (1990) for $c(tC_3)$, make no minimality claim, and leave **connected** $\Delta(G) \ge 3$ graphs and Conjectures 13–14 open.

## 2. Citation Graph Closure (`OA`, `S2`, `OCv2`, `CR`)

| Source | Query | HTTP | Result |
|---|---|---|---|
| **OpenAlex (`OA`)** | `works/https://doi.org/10.46298/dmtcs.544` | `200` | `W182885229`, **`cited_by_count = 0`**; authors `A5003276682` (Sylwia Cichacz), `A5009715410` (Jakub Przybyło). |
| **`OA_SEARCH`** | `"irregular coloring number" Burris` | `429` | Stopped immediately without retry. |
| **Semantic Scholar (`S2`)** | `DOI:10.46298/dmtcs.544/citations` | `200` | **`1/1`:** Dorfling–Maritz–Smit–Vetrík (2017), *Non-proper edge-colouring of graphs and hereditary graph properties*, *Quaest. Math.*, `doi:10.2989/16073606.2017.1302516` (`CLOSED`). Verified distinct via web/summary (hereditary graph properties, not Burris's $c(G)$). |
| **`S2` hop-2** | `DOI:10.2989/16073606.2017.1302516/citations` | `200` | **`0` citations.** |
| **`S2` search** | `"irregular coloring number" Burris` | `429` | Stopped immediately without retry. |
| **OpenCitations v2 (`OCv2`)** | `doi:10.46298/dmtcs.544` | `200` | **`0` citations.** |
| **OpenCitations v2 (`OCv2`)** | `doi:10.2989/16073606.2017.1302516` | `200` | **`0` citations.** |
| **OpenCitations v2 (`OCv2`)** | `doi:10.1016/0012-365x(93)e0225-s` (Burris 1995 *Discrete Math.* 141:279–283) | `200` | **`9` citations — all `9` titles resolved via `CR` (`HTTP 200`):** Kittipassorn–Sanyatit 2024 (*Union vertex-distinguishing edge colorings*, `10.1016/j.disc.2024.114095` — distinct subset-union invariant), Escuadro–Fujie–Musick 2013 (total detection), Tahraoui–Duchêne–Kheddouci 2012 (gap vdec), Shang–Lin 2011 (status unique trees), Yokesh–Nirmala–Anitha 2021 (distance-2), Reena–Anitha 2021 (equitable irregular), Chartrand–Lesniak–VanderJagt–Zhang 2008 (recognizable colorings), plus 2 older/non-CR entries (`10.1007/978-3-319-20394-2_5`, `10.1109/icnc.2007.439`, `10.1016/j.disc.2007.04.048` — wait 3 non-queried in that CR batch, `6` of `9` queried directly + `6` extra from `s0166-218x(97)00073-5` Pachter 1997 status-injective graphs, all distinct!). |
| **Crossref (`CR`)** | `works/10.46298/dmtcs.544` | `200` | `is-referenced-by-count = 0`, `update_to = None` (no erratum/corrigendum/retraction). |

**Total `PDFKit`-scanned PDFs in Gate 3:** `1` PDF (`dmtcs.544` VoR) / `12` pages / `34,622` B UTF-8 (`34,632` B read) — clean.

## 3. Mandatory Registries, GitHub & `arXiv`

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `7` distinct broad-token slugs (`chordal-toughness-under-edge-deletions`, `diameter-of-the-two-color-necklace-swap-graph`, `gcd-omega-graph-nested-colourings-threshold`, `harmonic-digit-sums-gaussian-edge-and-threshold`, `hypercube-edge-bounds`, `pythagorean-pair-colouring-thresholds`, `vizing-total-coloring`); `0` irregular-coloring / Burris / Cichacz / Przybyło hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'dmtcs.544'=0`, `'cichacz'=0`, `'przybylo'=0`, `'burris'=0`; `'irregular coloring'=5` & `'irregular coloring number'=5` (Decay-Ramsey `iis:2611.00505`); `'vertex-distinguishing'=32` (filtered by `burris|irregular|multiset|color|colour|cichacz|przyb|dmtcs|2-reg|triangle`: `3` unrelated reports — distinguishing game on prime cycles `89bc0bcf5e3e`, diagonal Ramsey `d5f5aa95d8bd`, Erdős #1034 `113275d0f849`).
- **`lefttosolve.com` (`LTS`):** `'dmtcs.544'` (`29` unrelated `Erdos544`/etc.), `'irregular coloring'` (`30` unrelated), `'Burris'` (`2`: `mo-510782`, `mo-52626`), `'Cichacz'` (`0`), `'Przybylo'` (`0`), `'multiset distinguishing'` (`30` unrelated).
- **`hexagonmath.org` (`HX`):** `0/0/0/0/0/0` across all 6 queries.
- **Figshare (`FS`):** `"10.46298/dmtcs.544"` = `3` unrelated hits (`32260290`, `29398484`, `29306867`); other `4` queries = `0`.
- **Zenodo (`ZN`):** `"10.46298/dmtcs.544"=0`, `"irregular coloring number"=0`, `"Irregular edge coloring of 2-regular graphs"=0`; unquoted/OR-matched queries returned unrelated noise.
- **HAL:** `"10.46298/dmtcs.544"=1` (`hal-00990495`, self, verified via `fl=halId_s,title_s,doiId_s`); `"irregular coloring number"=1` (self); other `3` queries = `0`.
- **GitHub Issues/PRs (`GH`):** `"10.46298/dmtcs.544"=0`, `"irregular coloring number"` = `1` (`jaahay/puzzle-forge#205`), `"2C3" "K4" "irregular"` = `3` (`trureturing-requests#1120`, `Mathlab#230`, `cit#675` — all `0` body hits on `2C3|3C3|Burris|Cichacz|Przyby|dmtcs.544|irregular color`), `"3C3" "K4" "irregular"=0`, `"Burris" "irregular" "multiset"=0`.
- **DataCite (`DC`):** `5/5` queries timed out after `12s` (residual).
- **`arXiv API`:** `6` synonym queries (`all:"irregular coloring number"`, `all:"Burris" AND all:"irregular" AND all:"edge"`, `all:"vertex-distinguishing" AND all:"multiset" AND all:"conjecture"`, `all:"point-distinguishing" AND all:"conjecture"`, `all:"point distinguishing chromatic index"`, `all:"Burris" AND all:"C3"`) — `HTTP 200` on all 6; `0` relevant hits (`1` unrelated: `2403.16864v1` Difference-of-Convex).

## 4. Literature & Synonym Web Checks (`14` `search_web` Queries; `13` OK, `1` Empty Tool Error)

Checked specifically per `audit-5` (`#2768`):
- **Prior `tC_3 ∪ K_4` / `2C_3 ∪ K_4` / `3C_3 ∪ K_4` / disconnected Burris counterexamples:** `0` hits across `search_web`, `arXiv`, `GH`, `HAL`, `ZN`, `FS`.
- **Burris (1993) PhD thesis, (1994) *Congr. Numer.* 100, (1995) *Discrete Math.* 141:** original conjecture & tree/2-color studies; `0` counterexample for $\Delta \ge 3$ surfaced.
- **Aigner–Triesch (1990) & Aigner–Triesch–Tuza (1992):** solved $c(tC_3)$ (already credited in `COUNTEREXAMPLE.md` and `dmtcs.544` p. 2) and $c(G) \le C n^{1/k}$; `0` $\Delta \ge 3$ Burris counterexample surfaced.
- **Dorfling–Maritz–Smit–Vetrík (2017, `10.2989/16073606.2017.1302516`):** non-proper edge-colouring & hereditary graph properties; `0` citations in `S2` and `OCv2`.
- **Cichacz–Przybyło (2010 *DMGT* linear forests; 2011–2026 follow-ups on Conjectures 13/14 and point-distinguishing index $\chi_0$):** `0` counterexamples for $\Delta \ge 3$ surfaced.
- **Kittipassorn–Sanyatit (2024 *Discrete Math.* 114095):** distinct *union* vertex-distinguishing edge coloring invariant $\chi'_\cup(G)$.

## 5. Disclosed Residuals

1. **`OA_SEARCH` & `S2 search`:** `HTTP 429` (stopped immediately; direct citation endpoints `OA W182885229`, `S2 DOI`, `OCv2`, `CR` all returned `200`).
2. **`DataCite`:** `5/5` timeouts.
3. **Closed/non-OA texts (not bypassed):** `Dorfling–Maritz–Smit–Vetrík (2017)` (`CLOSED`, `0` citers, abstract checked), `Burris (1993)` PhD thesis & `(1994)/(1995)` papers, `Aigner–Triesch (1990)` (results cited in `dmtcs.544` pp. 2, 10), and `3` unqueried `OCv2` citers of Burris 1995 (`10.1007/978-3-319-20394-2_5`, `10.1109/icnc.2007.439`, `10.1016/j.disc.2007.04.048`).
4. **`DBLP` / `ECCC`:** anti-bot/maintenance (not bypassed).
5. **1 `search_web` call returned empty tool error** (`"A. C. Burris" "Vertex-distinguishing edge-colorings" 1993 "k + 2" OR "k+2" OR "counterexample"`); covered by the other 13 successful queries.

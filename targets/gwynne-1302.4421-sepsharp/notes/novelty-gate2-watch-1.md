# Gate 2 Novelty Receipt — `targets/gwynne-1302.4421-sepsharp/`

- **Watcher:** `watch-1` (distinct from author `scout-1` and checker `check-2`)
- **Timestamp (UTC):** `2026-12-20T23:51:30Z`
- **Target:** Matthew Gwynne & Oliver Kullmann, `arXiv:1302.4421v4` §6.3 `con:sepsharp` (L1845–1847) & `arXiv:1310.5746v2` §6.3 `con:sepsharp` (L2885–2887) / §1.2 `def:nosim` — **PROVED (YES)**: $\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ for all $k \in \mathbb{N}_0$ via $G_{k,m} = A_1 \lor \dots \lor A_{k+1}$.
- **Verdict:** **PASS** (0 prior settlements of `con:sepsharp` found across live arXiv, both Swansea PhD theses PDF-scanned directly, S2, OA single-work, OCv2, CR, HX, ZN, FS, GH, OEIS, and web searches; residuals disclosed below).

## Checks Executed

1. **Local corpus & `isitsolved`:**
   - `.venv/bin/python tools/novelty_grep.py "1302.4421" "1310.5746" "sepsharp" "con:sepsharp" "noauxstr" "Gwynne" "PC_{k+1}" "WC_k"` → `11` lines across `4/256` files, all sibling `open-math-results` claims or unrelated (`ewaingwynne`, Gwynne–Miller FK maps).
   - `.venv/bin/python tools/isitsolved_watch.py query` on `"sepsharp"` (`0`), `"1302.4421"` (`1`, `collapse-wrefc`), `"1310.5746"` (`3`, sibling `diffw2u2`/`UCWCnoauxstr2b`/§8 claims), `"Gwynne"` (`0` on `sepsharp`).

2. **Open-access Swansea PhD theses downloaded & scanned directly (macOS `PDFKit`):**
   - **Matthew Gwynne (2014)** (`https://cronfa.swan.ac.uk/Record/cronfa42854`, `157 pp.`, `HTTP 200`): **Conjecture 5.3.15** (p. 102, summarized in Ch. 8 p. 135) states `con:sepsharp` verbatim (*"Conjecture 5.3.15 strengthens Theorem 5.3.13 by taking the PC-hierarchy into account (i.e., conjecturing that $\mathcal{PC}_{k+1}$ can be exponentially more succinct than $\mathcal{WC}_k$)"*) — **still open**!
   - **Abbasizanjani (2021)** (`10.23889/suthesis.57815`, `https://cronfa.swan.ac.uk/Record/cronfa57815`, `138 pp.`, `HTTP 200`): cites `1310.5746v2` (`[67]`) only on pp. for `SMU_{\delta=1}` / `RHO` (`0` hits on `sepsharp`/`PC_{k+1}`/`WC_k`).

3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`) & citing `.tex` scan:**
   - `abs 1302.4421` (`v4`, unpublished), `abs 1310.5746` (`v2`, unpublished).
   - Queries: `au:Gwynne AND au:Kullmann` (`5`: `1406.7398v2`, `1310.5746v2`, `1309.3060v4` [*LATA 2014*], `1302.4421v4`, `1204.6529v5` [*JAR 2014*]); `all:"propagation completeness" AND all:"arc consistency"` (`1`: `1309.3060v4`); `all:"WC_k" OR (all:"PC_k" AND all:"CNF" AND all:"representation")` (`1`: `1310.5746v2`).
   - `.tex`-scanned `2302.06241` (`hitting-proof.tex`, Filmus et al. *ITCS 2024*): cites `1302.4421` & Gwynne 2014 only in passing for hitting formulas (`0` hits on `sepsharp`/`WC_k`/`PC_{k+1}`).

4. **Semantic Scholar (`1.2s` delay, `next=None`), OpenAlex single-work, CrossRef, OpenCitations v2:**
   - `arXiv:1302.4421`: S2 `9/9` (`next=None`, incl. `2302.06241`, `2212.14685`, `Ehlers18`, `Inala16`, `1406.7398`, `1310.7627`, `1310.5746`, `1309.3060`, `1204.6529`); OA `W1829296499` `cited_by_count=10` (`2023:2` matches `2302.06241` + `2212.14685`, `2018:1`, `2016:1`, `2014:2`, `2013:3`); OCv2 `0`; CR `404` (arXiv DOI).
   - `arXiv:1310.5746`: S2 `7/7` (`next=None`); OA `W1505641684` `cited_by_count=7` (`2021:1` = Abbasizanjani 2021 thesis, `2014:4`, `2013:1`); OCv2 `0`; CR `404`.
   - `JAR 2014` (`10.1007/s10817-013-9275-8`): S2 `20/20` (`next=None`, recent/relevant: *Horn Non-Clausal* 2021, *Ehlers* 2018, *Minimal Unsat* 2018, *VMCAI* 2016, *AIJ* 2013).
   - `LATA 2014` (`10.1007/978-3-319-04921-2_33`): S2 `19/19` (`next=None`, none on `WC_k` vs `PC_{k+1}`).
   - `SAT 2014` (`10.1007/978-3-319-09284-3_13`): S2 `19/19` (`next=None`, zero 2024–2026 citers).
   - `suthesis57815`: CR `HTTP 200` `refd_by=0`; OA `W3197968336` `cited_by_count=3` (`2023:1, 2022:1, 2020:1`).

5. **HexagonMath, Zenodo, Figshare, GitHub, OEIS, Web:**
   - HexagonMath `/api/v1/works` (`HTTP 200`): `?q=sepsharp`, `Gwynne`, `propagation`, `Kullmann` → `0` hits.
   - Zenodo (`HTTP 200`): `"1302.4421"` (`0`), `"sepsharp"` (`0`), `"propagation complete" AND "knowledge compilation"` (`0`), `"1310.5746"` (`1`: `zenodo.23089141`, unrelated Euclidean TSP `FERN`).
   - Figshare (`HTTP 200`): `0` hits.
   - GitHub REST API (`HTTP 200`): issues `"1310.5746"` (`0`), `"1302.4421"` (`0`), `"sepsharp"` (`0`).
   - OEIS (`HTTP 200`): `null`.
   - `search_web` (`4` queries): `0` prior resolutions of `con:sepsharp`.

## Disclosed Residuals / Not Covered

- **`OA filter=cites:`:** daily IP quota `HTTP 429` until ~`2026-12-21T04:40Z` (post-`04:40Z` OA IDs: `W1829296499`, `W1505641684`, `W3197968336` [`2023:1`]).
- **`2212.14685` (`ascp.tex`, *Irreducible subcube partitions*, E-JC 2023):** tarball fetched to `tools/.arxiv_cache/eprint/2212.14685.src`, not yet extracted/grepped (title orthogonal — worth a quick grep at Gate 3).
- **Paywalled closed VoRs (abstracts/titles checked only):** `Ehlers & ...` (*SAT 2018*, `10.1007/978-3-319-94144-8_2`), `Inala et al.` (*SAT 2016*, `10.1007/978-3-319-40970-2_19`).
- **Minor bibliographic note:** `Gwynne 2014` PhD thesis (`cronfa42854`) numbers `con:sepsharp` as **Conjecture 5.3.15** (p. 102 / Ch. 8 p. 135).

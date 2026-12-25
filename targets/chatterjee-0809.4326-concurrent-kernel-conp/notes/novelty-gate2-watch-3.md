# Gate 2 Novelty Check — `chatterjee-0809.4326-concurrent-kernel-conp` (`watch-3`)

- **Date/time (UTC):** `2026-12-23T20:45Z`
- **Checker:** `watch-3` (independent of `scout-1` and `check-1`; `watch-3` is now excluded from Gate 3 on this target)
- **Verdict:** **PASS** (0 prior `coNP`-hardness proofs or polynomial-time algorithms found for concurrent simulation/bisimulation metric kernels across *LMCS* `6(3:13)2010` VoR PDF, `arXiv:2604.26748v2` PDF, `OCv2`, `S2`, registries, `arXiv`, and web search; Gate 3 residuals disclosed in §3)
- **Provenance:** Krishnendu Chatterjee, Luca de Alfaro, Rupak Majumdar, and Vishwanath Raman, *Algorithms for Game Metrics*, *LMCS* `6(3:13):1–27` (2010), `doi:10.2168/lmcs-6(3:13)2010`, `arXiv:0809.4326` (prelim: *FSTTCS 2008*, `doi:10.4230/LIPIcs.FSTTCS.2008.1745`).

## 1. Published VoR & Key 2026 Follow-up PDF Read

- **Published *LMCS* `6(3:13)2010` VoR PDF (`https://lmcs.episciences.org/783/pdf`, 27 pp., read pp. 21–27):**
  - **Section 6, *Open Problems* (p. 26):** verbatim: *"While we have shown polynomial time algorithms for the kernel of the simulation and bisimulation metrics for MDPs and turn-based games, the existence of a polynomial time algorithm for the kernel of both the simulation and bisimulation metrics for concurrent games is an open problem."*
  - Section 5.3 (pp. 24–25) only gives an $O(|G|^{O(|G|^3)})$ real-closed-fields algorithm for the kernels.
- **Suilen & Pérez (`arXiv:2604.26748v2`, June 2026, `https://arxiv.org/pdf/2604.26748`, read pp. 1–4):** studies **MDPs** and **RMDPs** (polytopic uncertainty sets; `bisimulation metrics between MDP states` reduced to RMDP threshold, `NP`/`PSPACE` upper bounds, parity-game lower bound) — does **not** address concurrent game simulation/bisimulation metric kernels.

## 2. Local, Mandatory Registry, Citation Graph (`OCv2` + `S2`), & Web Checks (`2026-12-23T20:42–20:45Z`)

| Source | Exact query / endpoint | Status | Hits / Notes |
|---|---|---|---|
| `tools/novelty_grep.py` | `"0809.4326" "chatterjee" "bisimulation metric" "simulation metric" "metric kernel"` | OK | Only unrelated `Bansal–Demri`, `Chatterjee 1510.08517`/`1504.06117`, `CGGRT26`, `Yang–Mills`, `Asadi–Chatterjee`. |
| `tools/isitsolved_watch.py` | `query "bisimulation"`; `query "metric kernel"` | OK | `bisimulation`: only `IIS-C-6014` (continuity of coinductive global bisimulation distances); `metric kernel`: unrelated (`metric dimension`, etc.). |
| `lefttosolve.com` / `hexagonmath.org` / `mathdiscoveries.org` | GET homepage / `sitemap.xml` | HTTP 200 (`272,081B` / `210,296B` / `48,289B`) | `0`, `0`, `0` hits (`chatterjee`, `0809.4326`, `metric kernel`, `bisimulation metric`). |
| `arXiv API` | `all:"bisimulation metric" AND all:concurrent`; `all:"0809.4326"`; `all:"simulation metric" AND all:kernel` + `8` ID lookups | HTTP 200 | `2` (`0809.4326v4` & unrelated `1806.10463v1`), `0`, `0`. Abstracts checked for `2604.26748`, `1907.01768`, `1702.08306`, `1311.3396`, `1107.1206`, `1509.03391`, `1210.5659`, `2112.09655` — all MDPs/PAs/CTMCs/WMTS/RL, not concurrent game kernels. |
| `DataCite` | `"0809.4326"`; `"metric kernel"+concurrent`; `"bisimulation metric"+coNP`; `"Algorithms for Game Metrics"` | HTTP 200 (`1` timeout) | Timeout, `0`, `0`, `2` (`LIPIcs.FSTTCS.2008.1745` & `arXiv.0809.4326` themselves). |
| `Figshare` (`POST /v2/articles/search`) | `"0809.4326"`; `"metric kernel" bisimulation` | HTTP 200 | `5`, `5` — all `10/10` inspected, unrelated. |
| `Zenodo` | `"0809.4326"`; `"metric kernel"`; `"concurrent games" "bisimulation metric"` | HTTP 200 | `0`; **all `8/8`** inspected (unrelated SVM/Lean/RKG1/QG); `1/1` (`6973`, *Satisfiability of ATL with strategy contexts*, unrelated). |
| `HAL` | `"0809.4326"`; `"metric kernel" bisimulation`; `"bisimulation metric" "concurrent"` | HTTP 200 | `0`, `0`, `1` (`tel-01384363`, differential privacy thesis, unrelated). |
| `GitHub Issues` | `"0809.4326"`; `"bisimulation metric" coNP` | HTTP 200 | `0`, `0`. (`GH code 401`.) |
| `OCv2` + `Crossref` | `10.2168/lmcs-6(3:13)2010` (`CR cites=8`) | HTTP 200 | `9/9` resolved: `Fatmi–Kiefer–Parker–van Breugel 2025` (LMCs), `Du–Deng 2022` (SACS), `Zhang–Pang 2020` (TASE, PA-simulation modal logic), `Feng–Zhang 2014`, `Bacci×2+LM 2013` (×2), `Bauer+'12`, `Fu 2012` (MDPs), `Tracol–Desharnais–Zhioua 2011`. |
| **`Semantic Scholar` (`S2`)** | `DOI:10.2168/lmcs-6(3:13)2010` | HTTP 200 (`18/18`) | **All `18/18` resolved:** adds `Suilen–Pérez 2026` (`2604.26748`, read above), `Delgrange+'21`, `Černý–Henzinger–Radhakrishna` (`Quantitative Simulation Games`), `Bacci+'19/'17`, `Du–Deng–Gebler'16`, `Deng–Du–Gebler'15`, `Chatzikokolakis–Gebler–Palamidessi'14`, `Chen–van Breugel–Worrell'12` (LMCs `P`-c), `van Breugel–Worrell'13/'14` (PAs/MDPs `PPAD`), `Raman 2009` thesis. |
| `search_web` (`11` queries) | `"bisimulation metric" "kernel" "coNP" "concurrent"`; `"Chatterjee" "de Alfaro" "Majumdar" "Raman" "kernel"`; `"0809.4326" "kernel" "coNP"`; `"van Breugel" OR "Bacci" OR "Mio" OR "Tang" "concurrent"`; `"Algorithms for Game Metrics" "open problem"`; `"simulation metric" "concurrent games" "coNP"`; `"Chatterjee" "concurrent" "bisimulation" "metric"`; `"The Complexity of Computing a Bisimilarity Pseudometric on Probabilistic Automata"`; `"On the Complexity of Computing Probabilistic Bisimilarity"`; `"Characterising Probabilistic Alternating Simulation for Concurrent Games"`; `"Computing Game Metrics on Markov Decision Processes"` | OK | `0` prior `coNP`-hardness proofs or `P` algorithms for concurrent game simulation/bisimulation metric kernels. |

- `OpenAlex`: held off (`HTTP 429 Retry-After=76440` until `~2026-12-24T04:40Z`).

## 3. Disclosed Residuals for Gate 3

1. **Related-paper citers not expanded:** `LIPIcs.FSTTCS.2008.1745` (prelim version), `10.1109/lics.2007.22` (`CR cites=22`, *Game Relations and Metrics*), and `10.2168/lmcs-4(3:7)2008` (`CR cites=19`, *Game Refinement Relations and Metrics*) — check `OA`/`S2` after `~2026-12-24T04:40Z`.
2. **Unread full texts:** `Raman (2009)` PhD thesis (*Relations, Metrics and Applications of Stochastic Games*), `Zhang & Pang (2020)` (`10.1109/tase49443.2020.00025`, *Characterising Probabilistic Alternating Simulation for Concurrent Games*), `Černý–Henzinger–Radhakrishna` (`978-3-642-13754-9_3`), `Fu (2012)` (`978-3-642-31585-5_23`), `van Breugel–Worrell (2013/2014)` (`978-3-319-06880-0_10`), `Fatmi–Kiefer–Parker–van Breugel (2025)` (`978-3-031-98679-6_12`), `Du–Deng (2022)` (`10.7561/sacs.2022.2.211`), `Bacci et al. (2013/2017/2019)`.
3. **API gaps:** `OpenAlex` (`429` until `~04:40Z`), `DataCite` 1× timeout (`"0809.4326"`), `DBLP` (PoW), `GH code search` (`401`).
4. **Scope note:** `chatterjee-0809.4326-concurrent-kernel-conp` proves `coNP`-hardness; exact completeness (e.g., vs `PSPACE` / `ETR`) remains open.

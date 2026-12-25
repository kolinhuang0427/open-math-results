# Gate 3 Novelty Audit — `targets/avni-fsttcs2015.365-mcg-pos-limit`

- **Checked UTC:** `2026-12-25T12:42Z` – `2026-12-25T12:45Z`
- **Checker:** `watch-4` (strictly independent of `scout-2`, `check-1`, `watch-2` [G2], and `audit-3` [Pass 1–2]; `watch-2` excluded)
- **Verdict:** **`PASS`** — `0` prior calculations of $\lim_{k \to \infty} \mathrm{PoS}(G_k) = 2 - 1/e \approx 1.63212\ldots$ (and `0` prior linear MCG lower bounds $> 1.807967$) found across all checked citation graphs, the author's 2016 PhD thesis (containing the full version of *FSTTCS 2015*), registries, GitHub, and web searches.

---

## 1. Gate 2 Residual Closure

- **Semantic Scholar (`HTTP 200`, skipped at G2 due to `429`):** `DOI:10.4230/LIPIcs.FSTTCS.2015.365` (`7b81eefda645654adb6df706b4f7ee226bedb083`) returned **`7/7` citations** — **100% union closure** with OpenAlex (`6/6`) and OpenCitations v2 (`0/0`), adding only Guy Avni's 2016 PhD thesis (`phd/il/Avni16`, `CorpusId:254638528`).
- **Full version / Guy Avni's 2016 PhD thesis (timed out at G2):** Located and **`PDFKit`-scanned directly** via `https://research-explorer.ista.ac.at/download/6761/8639` (`172` pp., `423,866` chars; submitted to HUJI, February 2016 — OpenAlex had attached this thesis PDF as the `oa_url` for *SAGT 2016* `W2513940585`). Chapter 4 reproduces the full version of *FSTTCS 2015* and **confirms the exact question remains open verbatim**:
  > *"Using a computerized simulation, we obtain that for the game with 17 players, we have $\mathrm{PoS}(G_{17}) > 1.631$. **We leave open the problem of calculating the exact value the PoS tends to as the number of players increases.** The graph depicted in Figure 3 in the appendix, of $\mathrm{PoS}(G_k)$ as a function of $k$, hints that the answer is only slightly higher than $1.631$."*
  Appendix `Figure 3` plots $\mathrm{PoS}(G_k)$ only for $2 \le k \le 17$ ($\mathrm{PoS}(G_{17}) = 1.6316$), with zero closed-form limit and zero mention of $2 - 1/e$, $1.632$, or $1.807$.
- **`arXiv API` (`HTTP 200`, skipped at G2):**
  - `all:"multisets of resources" AND all:congestion`: `0`.
  - `all:"multiset congestion" OR (all:multiset AND all:"congestion games" AND all:"price of stability")`: `0`.
  - `au:Avni AND au:Kupferman AND all:congestion`: `1` (`1808.04882v1`, *Timed Network Games with Clocks*, distinct).

## 2. Citation Graph Audit (`7/7` S2 + `6/6` OpenAlex + `0/0` OCv2)

| Year | Work | Status / Verification |
| --- | --- | --- |
| 2016 | G. Avni, *Quantitative Formal Methods Meets Algorithmic Game Theory* (HUJI PhD thesis, `phd/il/Avni16`) | **`PDFKit`-scanned** (`172` pp., `423,866` ch) — Ch. 4 leaves exact limit open verbatim; Fig. 3 covers $2 \le k \le 17$ only |
| 2017 | Avni–Henzinger–Chaudhuri, *Infinite-duration Bidding Games* (`CONCUR 2017` / `JACM 2019`, `10.1145/3340295`) | **`PDFKit`-scanned** (`concur17_bidding.pdf`, `18` pp., `61,810` ch) — clean (`multiset:1` bibliography only) |
| 2016/2019 | Avni–Henzinger–Kupferman, *Dynamic Resource Allocation Games* (`SAGT 2016` / `TCS 2019`, `10.1016/j.tcs.2019.06.031`) | Unrelated dynamic resource allocation games (metadata/OA search verified; ScienceDirect VoR closed) |
| 2014/2017 | Avni–Kupferman, *Synthesis from Component Libraries with Costs* (`CONCUR 2014` / `TCS 2017`, `10.1016/j.tcs.2017.11.001`) | Earlier 2014 conference work; ScienceDirect VoR closed (thesis Ch. 5 scanned) |
| 2014/2016 | Avni–Kupferman–Tamir, *Network-formation games with regular objectives* (`FoSSaCS 2014` / `I&C 2016`, `10.1016/j.ic.2016.08.004`) | Earlier 2014 conference work; ScienceDirect VoR closed (thesis Ch. 3 scanned) |
| 2016 | *Synthesizing time-triggered schedules for switched networks with faulty links* (`EMSOFT 2016`, `10.1145/2968478.2968499`) | Switched-network scheduling application, unrelated (ACM VoR unread) |
| 2017 | Kupferman–Tamir, *Hierarchical Network Formation Games* (`TACAS 2017`, `10.1007/978-3-662-54577-5_13`) | Closed; hierarchical network formation, distinct |

- **Self VoR check:** `fsttcs15_self.pdf` (`15` pp., `55,012` ch) downloaded cleanly from DROPS.
- **OpenAlex topic searches (`HTTP 200`):** `"multiset congestion" "price of stability"` (`count=4`, all already listed above); `"Congestion Games with Multisets of Resources"` (`count=5`, all already listed above).
- **Crossref:** `HTTP 429` (stopped cleanly without retry).

## 3. Mandatory Registries, Local Grep, GitHub, and Web Searches

- **`tools/novelty_grep.py`:** `16` lines across `5/692` files (all unrelated: `LoopGT` `arXiv:2612.20956v1` checked in `watch-3/arxiv-recent.md` — symmetric $k$-uniform congestion games *PoA* `1.35188...`, distinct; `Prime-DFA`; `mimaowang/graphic-matroid-congestion` spanning-tree *PoA*; fractional hedonic games *PoS*).
- **`tools/isitsolved_watch.py query`:** `FSTTCS.2015.365` `{}`, `Kupferman` `{}`, `Avni` `1` (`IIS-C-3286` unrelated), `congestion game` `1` (`IIS-C-3212` unrelated), `price of stability` `3` (`IIS-O-7402`, `ccb2c9651115`, `950bf8a04fbe`, all unrelated).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `total=534`, `0` relevant hits (14 substring hits on `pos` for `poset`/`position`/`composite`/`positive`).
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `Avni` `0`, `price of stability` `5` (all unrelated), `multiset congestion` `219` / `FSTTCS.2015.365` `476` fuzzy unrelated (top 5 inspected).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `0` hits across all 4 queries.
- **`Palomar` (`palomar_145.xml`):** `0` relevant hits (`multiset` hit only `PALOMAR-2026-12-25-000074` Erdős–Szekeres polynomials and `PALOMAR-2026-12-24-000294` Ballantine–Beck–Merca partitions).
- **`GitHub REST Search` (`HTTP 200`):** `repos "multiset congestion"` `0`, `repos FSTTCS.2015.365` `0`, `issues "multiset congestion"` `1` (`bedaHovorka/OpenCybele1/pull/80`, unrelated), `issues "Congestion Games with Multisets"` `0`.
- **`Zenodo` / `Figshare` / `HAL` / `DataCite` (`HTTP 200`):**
  - `"multiset congestion"`: `ZN 0`, `FS 0`, `HAL 0`, `DC 8` (top 5 checked: Saxl graphs / ACT-Ω, unrelated).
  - `"Congestion Games with Multisets"`: `ZN 0`, `FS 0`, `HAL 0`, `DC 1` (self: `10.4230/lipics.fsttcs.2015.365`).
  - `FSTTCS.2015.365`: `ZN 13` / `FS 5` (bio/fossil noise), `HAL 0`, `DC 0`.
- **`search_web` (`6` queries):** `Congestion Games with Multisets of Resources`, `multiset congestion game price of stability`, `Guy Avni Quantitative Formal Methods Meets Algorithmic Game Theory`, `site:ista.ac.at`, `site:runi.ac.il`, `"1.632" OR "1.6321" OR "2 - 1/e" OR "1.807" "price of stability" "congestion"` -> `0` prior calculations of $\lim_{k\to\infty}\mathrm{PoS}(G_k) = 2 - 1/e$ or lower bound $> 1.807967$.

## 4. Disclosed Residuals

- Unread closed/paywalled citers: `TCS 2019` (`10.1016/j.tcs.2019.06.031`), `TCS 2017` (`10.1016/j.tcs.2017.11.001`), `I&C 2016` (`10.1016/j.ic.2016.08.004`), `EMSOFT 2016` (`10.1145/2968478.2968499`), `TACAS 2017` (`10.1007/978-3-662-54577-5_13`). *(Note: earlier `CONCUR 2014` and `FoSSaCS 2014` content is covered by Avni's scanned 2016 PhD thesis.)*
- `Crossref` `HTTP 429` (stopped cleanly without retry); `DBLP` PoW; unauthenticated GH code search; fuzzy tails (`LTS` `219`/`476`, `DC` `8`).

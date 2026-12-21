# Gate 3 Final Novelty Check — `bruhn-1402.4992-boxicity-treewidth` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T11:45:48Z`–`2026-12-21T11:47:30Z`
- **Watcher:** `watch-2` (strict role separation: author=`attack-2`, check=`check-3`, Gate 2=`watch-1`, blind Pro audit=`audit-2`, Gate 3=`watch-2`)
- **Target:** Adiga–Chitnis–Saurabh (*ISAAC 2010*, LNCS **6506**:366–377, `doi:10.1007/978-3-642-17517-6_33`) & Bruhn–Chopin–Joos–Schaudt (`arXiv:1402.4992v1` / *WG 2014* LNCS **8747**:117–128, `10.1007/978-3-319-12340-0_10` / *Algorithmica* **74**(4):1453–1472, `10.1007/s00453-015-0011-0`, `boxi.tex` L200, L264, L993–995, L1236–1240): **`box(G) <= 3` is `NP`-complete on simple graphs of constant pathwidth $\mathrm{tw}(G) \le \mathrm{pw}(G) \le 149$** (explicit non-claims: bounded bandwidth L1036–1037 and `box(G) <= 2` on `tw = 2`).
- **Verdict:** **`PASS`** (zero prior resolutions found across 2010–2026; closed Gate 2's CrossRef `429` across all 6 DOIs, identified `WG16_2` as `1510.08276` already `.src`-scanned, closed **`S2 ACS10` `18/18 next=None`** + **`S2 CFS25` `6/6 next=None`**, `.tex`-scanned 6 additional papers, and inspected all 3 `GH trureturing` `boxicity` issues).

## 1. Closed Gate 2 Residuals & CrossRef / OpenAlex Verification

- **CrossRef (`HTTP 200` on ALL 6 DOIs — closing `watch-1`'s `CR 429`):**
  - `ACS10`: `10.1007/978-3-642-17517-6_33` (*Parameterized Algorithms for Boxicity*, pp. 366–377, 2010, `ref_by=10`) — **confirms `TARGET.md` DOI verbatim**!
  - `WG16_2`: `10.1007/978-3-662-53536-3_2` (*Approximate Association via Dissociation*, pp. 13–24, 2016, `ref_by=0`) — **resolves `watch-1`'s unread chapter title** (conference version of You–Wang–Cao `1510.08276`, already `.src`-scanned at Gate 2)!
  - `BCJS16`: `10.1007/s00453-015-0011-0` (*Structural Parameterizations for Boxicity*, pp. 1453–1472, online 2015 / print 2016, `ref_by=7`).
  - `CFS25`: `10.1007/s13226-025-00893-4` (*A survey on the boxicity and cubicity of graphs*, pp. 4–38, online 2025 / print 2026, `ref_by=1`).
  - `WG14`: `10.1007/978-3-319-12340-0_10` (*Structural Parameterizations for Boxicity*, pp. 117–128, 2014, `ref_by=1`).
  - `CR18`: `10.1007/978-3-319-75172-6_20` (*On Structural Parameterizations of Happy Coloring, Empire Coloring and Boxicity*, pp. 228–239, 2018, `ref_by=6`).
- **OpenAlex single-work (`HTTP 200`, for `watch/quota.txt`):** `ACS10` **`W1818782719` (`c=21`)**, `BCJS16` **`W1548626548` (`c=11`)**, `WG14` **`W1598610800` (`c=1`)**, `CFS25` **`W4416765636` (`c=6`)**, `WG16_2` `W2268693425` (`c=6`).

## 2. Independent Citation, `.tex`, Repository & Web Checks

- **Semantic Scholar (`HTTP 200`) & OpenCitations v2 (`HTTP 200`):**
  - `ACS10`: `OCv2` **`10/10`** + `S2` **`18/18 next=None`** (all resolved; includes `2610.22241`, `2610.17152`, `10.1016/j.disc.2026.115017`, `CFS25`, `2510.02199`, `2501.16233`, `CR18`, `dmtcs.2136`, `OPARU-3281`, `1506.01749`, `1505.04918`, `1402.4992`, `1306.5571`, `1201.5958`, `twin-cover`).
  - `CFS25`: `OCv2` `0` + `S2` **`6/6 next=None`** (`2611.17183`, `2611.06816`, `2610.22241`, `2608.27381`, `2608.23539`, `2505.12376` — all Kneser/power/zero-divisor graphs or compact SAT encodings).
- **Direct `.tex` scans (6 additional papers beyond Gate 2):** `2404.10670` (bib only), `1201.5958` (MVC/FVS only), `2610.22241` (bib only), `2612.30809` (`0` hits), `1306.5571` (`0` hits), `1506.01749` (`0` hits).
- **GitHub REST (`HTTP 200`):** `the-omega-institute/trureturing` `boxicity` (`3`: `#38955` cubicity of zero-divisor graphs, `#38965` cograph dim of zero-divisor graphs, `#29024` Lewis–Souza `2001.08549` — all unrelated); `1337isnot1337/solved-conjectures` `boxicity` (`0`).
- **arXiv synonyms (`tools/arxiv_fetch.py`):** 4 queries (`Chandran+boxicity+tw/pw/survey`, `intersection of interval graphs+tw/pw`, `boxicity+NP-complete+tw/pw/bw`, `3-boxicity/boxicity 3`) + ID-list (`2612.30809`, `2608.06055`, `2001.00798`, `1308.6778`, `math/0509581`, `math/0505544`) — zero prior resolutions.
- **Figshare & `search_web`:** Figshare (`1402.4992` unrelated lipidomics/admin FPs; `boxicity pathwidth`/`boxicity treewidth` `0`). 3 `search_web` queries confirm `CFS25` survey (RePEc/Springer meta) still treats Adiga et al.'s bounded-`tw` `NP`-completeness conjecture as open as of 2025/2026.

## 3. Disclosed Residuals

- `OA filter=cites:` `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`); `S2 ARXIV:1402.4992` `HTTP 429` (covered by `BCJS16 9/9` + `ACS10 18/18` + `CFS25 6/6`).
- Closed-access unread full texts: `CFS25` (`10.1007/s13226-025-00893-4`), `ACS10` (`10.1007/978-3-642-17517-6_33`), `CR18` (`10.1007/978-3-319-75172-6_20`), `WG16_2` (arXiv `1510.08276` scanned), Felix Joos 2015 thesis (`10.18725/OPARU-3281`); DBLP (Anubis) / Google Scholar.

# Gate 2 Novelty Audit — `targets/klauck-1412.4904-rgh-private-equality/` (`watch-2`)

- **Date (UTC):** `2026-12-20T01:41Z–01:44Z`
- **Checker:** `watch-2`
- **Target:** Hartmut Klauck & Supartha Podder, *"New Bounds for the Garden-Hose Model"*, `arXiv:1412.4904v1` (*FSTTCS 2014*, LIPIcs **29**:481–492, `doi:10.4230/LIPIcs.FSTTCS.2014.481`), §9 item 4 (`garden_hose.tex` L578, **12.0 yrs**): *"We have proved $RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)$. Is it true that $RGH^{pri}(Equality) = \Theta(n)$? Is there any problem where $RGH^{pri}(f)$ is smaller than $GH(f)$?"* — claimed **`NO`** ($RGH^{pri}(\mathrm{Equality}_n) = O(n/(\varepsilon\log n))$) and **`YES`** ($\mathrm{Equality}_n$ itself for $n \ge 1029$, exact dyadic coins for $n \ge 2^{21}+1$).
- **Verdict:** **`PASS`** (no prior resolution found across all checked trackers, APIs, `S2 ARXIV:1412.4904` **`42/42 next=None`**, `OC 3/3`, `7` `.src` scans incl. both 2026 citers `2610.21216` & `2606.12557`, live arXiv, and web search)

## Verbatim Statement Verified (`1412.4904.src`, `garden_hose.tex:L578`)

> `\item We have proved $RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)$. Is it true that $RGH^{pri}(Equality) = \Theta(n)$? Is there any problem where $RGH^{pri}(f)$ is smaller than $GH(f)$?`

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 141 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 14):**
   - `14` lines across `10/141` files — all unrelated (PGP signatures, APN `RGH` substring, `jafargholi`, `sweep5` query string).
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: **`0` hits**.
2. **`isitsolved.com` `/api/search`:**
   - `1412.4904`, `1109.2563`, `garden-hose`, `garden hose`, `RGH`, `Klauck Podder` → **all `0` relevant** (`0` hits each).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `garden hose model equality`, `randomized garden hose`, `Klauck Podder`, `garden hose private randomness` → all `0`; `1412.4904` (`6`, `0` matching `garden`/`hose`/`klauck`/`podder`/`equality`/`comm`).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1412.4904`, `1109.2563`, `garden hose`, `garden-hose`, `Podder` → all `0`.
   - `Klauck` (`1`, unrelated `hexagon:2611.00132v1`), `RGH` (`5`, unrelated).
5. **Zenodo (quoted API):**
   - `"1412.4904"`, `"garden-hose" AND "equality"`, `"Klauck" AND "Podder"`, `"FSTTCS.2014.481"` → all `0`.
   - `"garden hose" AND "randomized"` (`1`, unrelated physics upload `19163565`).
6. **GitHub Search API:**
   - Repositories: `"garden-hose" equality` (`0`), `"Klauck" "Podder"` (`0`), `1412.4904` (`1`, obfuscated Lua `MonNaPi/test1`).
   - Issues: `1412.4904` (`0`), `"garden-hose" equality` (`6`, all unrelated synthetic ecommerce / Alice assets).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"garden-hose" OR all:"garden hose"` → `12` total entries (identical to Gate 1; no new randomized garden-hose paper).
8. **Semantic Scholar (clearing Gate 1's `429`!), OpenCitations v2, Crossref, & OpenAlex single-work:**
   - **`S2 ARXIV:1412.4904`:** **`42/42` (`next=None`)** — #01–#13 inspected individually (incl. `2610.21216`, `2606.12557`, `2202.07812`, `2007.15808`, `10.1145/3404858`, `2005.04068`, `1603.09717`, `1511.02839`, `1510.06120`, Speelman 2016 thesis); #14–#42 are duplicate `UvA-DARE` records for Speelman and Broadbent–Schaffner.
   - **`S2 ARXIV:1109.2563`:** top `50` returned (`next=50`; 2023–2026 titles inspected — QPV / $f$-routing / CDS / magic, `0` $RGH^{pri}(\mathrm{Equality})$ papers).
   - `OC doi:10.4230/LIPIcs.FSTTCS.2014.481`: `3/3` (`10.22331/q-2023-08-09-1079`, `10.4086/toc.2018.v014a007`, `10.4230/lipics.tqc.2016.9`).
   - `OA FSTTCS14`: `W1585946329`, `cited_by_count=16`, `is_retracted=False` (`2026:4, 2023:1, 2020:2, 2019:1, 2018:1, 2017:1, 2016:3, 2015:3`).
   - *(Note: `S2` and `CR` returned `404` on `DOI:10.4230/LIPIcs.FSTTCS.2014.481`.)*
9. **Full `.src` Scans of 7 Close/Recent Citers:**
   - **`2610.21216.src`** (`ComputingOR.tex`, Oct 2026): cites `KlauckP14-conf` only for `MAJ_n` strict permutation BP width $O(\log n)$, length $O(n\log^2 n)$ (→ PSM protocol).
   - **`2606.12557.src`** (`main.tex`, Jun 2026): uses deterministic `GH(f)` and XOR lemma for PSQM; `0` hits on `RGH^{pri}` or sublinear private-coin `EQ`.
   - **`2202.07812.src`** (code-routing attack): cites deterministic `GH` only.
   - **`2007.15808.src`**: cites `KlauckPodder14` for teleportation routing only.
   - **`2005.04068.src`** (Arunachalam–Podder, *ITCS 2021*): memoryless deterministic communication complexity (`0` hits on `rgh`/`randomized`/`private random` — note first scan hit `tarfile` error, gzip fallback ran cleanly with `0` hits).
   - **`2306.09326.src`**, **`1510.06120.src`**: `0` hits on `RGH^{pri}` / `1412.4904` sublinear `Equality`.
10. **Web Search (`search_web`, 3 queries):**
    - Verified `Klauck–Podder` (`1412.4904`, *FSTTCS 2014*), `RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)` status, and `Speelman 2016` PhD thesis (*Position-based quantum cryptography and catalytic computation*); `0` prior resolutions found.

## Uncovered Scope (for Gate 3)

- **OpenAlex `filter=cites:W1585946329`:** daily IP cap `429` (resets `04:40Z`), with **`2026:4`** reported (`2610.21216` & `2606.12557` `.src`-scanned here; check the remaining 2 possible 2026 OA citers after `04:40Z` if applicable!).
- **`S2 ARXIV:1109.2563`:** `next=50` (check any pre-2023 older citers if relevant).
- **Non-arXiv / theses / proceedings:** *Speelman 2016* PhD thesis (*Position-based quantum cryptography and catalytic computation*), *Koek 2017* thesis, *Hao Song* / catalytic communication papers, `10.1145/3404858` (*STOC 2020*, sampling disjoint sets), `1603.09717`, `1511.02839`, and `10.70675/e0a0d5e0zad46z4295zb585z48a16255f34a` (2017 thesis) — Gate 3 should inspect accessible abstracts/PDFs cleanly.
- **Note on `2005.04068.src`:** check exact line in `single.tex` (plain/gzip) if citing §6 open problem statement.

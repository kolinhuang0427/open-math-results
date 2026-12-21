# Gate 2 Independent Novelty Check Receipt — `schalekamp-1212.1754-split-setup-3m`

- **Reviewer:** `watch-2` (independent of author `attack-1` and Step-0 `schalekamp-lit` / `schalekamp-check`; high-priority check per `#1255`)
- **Timestamp (UTC):** `2026-12-21T14:15:37Z`–`2026-12-21T14:18:00Z`
- **Target:** Frans Schalekamp, René Sitters, Suzanne van der Ster, Leen Stougie, Víctor Verdugo & Anke van Zuylen, *"Split scheduling with uniform setup times"*, `arXiv:1212.1754v1` (`2012-12-08`), *J. Scheduling* **18**(2):119–129 (2015; online 2014), `doi:10.1007/s10951-014-0370-4` (**14.04 yrs old**): exact complexity of $P3 \mid s, \text{split} \mid \sum C_j$ (claimed `∈ P` in $O(n^4)$ exact arithmetic / $O(n^4(n+B)\log n)$ bit ops).
- **Verdict:** **`PASS`** — no prior resolution of $P3 \mid s, \text{split} \mid \sum C_j$ (or $Pm$/$P \mid s, \text{split} \mid \sum C_j$) found (2012–2026).

## 1. Local, `isitsolved`, and arXiv Checks
- **`tools/novelty_grep.py`:** `"1212.1754"`, `"s10951-014-0370-4"`, `"Schalekamp"`, `"split scheduling"`, `"uniform setup"` → **`0` lines each**.
- **`tools/isitsolved_watch.py query`:** `"1212.1754"` (`{}`), `"Schalekamp"` (`{}`), `"split scheduling"` (`rc=2`, `9` unrelated reports, top hit Erdős #708), `"uniform setup"` (`rc=2`, `15` unrelated reports).
- **`tools/arxiv_fetch.py`:**
  - `abs 1212.1754`: `v1` (`8 Dec 2012`).
  - `all:1212.1754` → `1` (self).
  - `all:"split" AND all:"three machines" AND all:setup` → `1` (self).
  - `all:"splittable" AND all:"setup" AND all:"parallel"` → `2` (`1810.01223v2`, `1801.06460v2` — both makespan).
  - `all:"lot streaming" AND all:"parallel" AND all:"setup" AND all:"completion"` → `0`.
  - `all:"job splitting" AND all:"identical" AND all:"setup"` → `0`.

## 2. Citation Graphs (`CR` + `OCv2` + `S2` + `OA`) & Key Follow-Ups
- **CrossRef (`mailto`):** `10.1007/s10951-014-0370-4` (`yr=2014`, `18(2):119–129`, `refby=9`, `upd=None`); `10.1016/j.orl.2016.04.011` (`44(4):469–473`, `refby=6`, `upd=None`); `10.1007/s10107-021-01694-3` (`195(1–2):367–401`, `refby=13`, `upd=None`); `10.1016/j.ejor.2026.03.041` (`335(1):1–30`, `refby=0`, `upd=None`, Allahverdi & Allahverdi 2026 review).
- **OpenCitations v2:**
  - `10.1007/s10951-014-0370-4`: **`9/9`** (all matched to `S2` below).
  - `10.1016/j.orl.2016.04.011`: **`5/5`** (subset of `S2 8/8` below).
  - `10.1007/s10107-021-01694-3`: **`12/12`** — inspected all recent/relevant citers (`2311.01890`, `2503.05548`, `2601.23083`, `10.46298/theoretics.25.15`, `10.1016/j.disopt.2024.100867`, `10.1007/s10951-024-00827-8`, `10.1007/978-3-031-93112-3_22`, `10.1007/s10107-023-02046-z`, `10.1007/s10107-023-02048-x`, `10.1007/s10107-023-01971-3`) — all block-structured IP / Graver / few-types-of-jobs scheduling, unrelated to $P3 \mid s, \text{split} \mid \sum C_j$.
  - `10.1016/j.ejor.2026.03.041`: `0`.
- **Semantic Scholar:**
  - `DOI:10.1007/s10951-014-0370-4/citations`: **`200`, `12/12`, `next=None`** (exact same 12 records as `ARXIV:1212.1754/citations`, `200`, `12/12`, `next=None`; all 12 unrelated to exact $P3 \mid s, \text{split} \mid \sum C_j$ complexity, incl. 2026 *EJOR* review, 2023 helicopter pickup, 2022 unrelated machines, 2021/2018 configuration-IP makespan EPTAS, 2019 Rau thesis, 2019 flowshop, 2016 *ORL* 2-approx, 2014 unrelated LP, 2014 laycan/network).
  - `DOI:10.1016/j.orl.2016.04.011/citations`: **`200`, `8/8`, `next=None`** — additionally checked `1910.08360` (*Approximating Weighted Completion Time for Order Scheduling with Setup Times*, single machine) — none resolves $P3 \mid s, \text{split} \mid \sum C_j$.
- **Direct `.tex` scan of `arXiv:1801.06460` (`setup_long.tex`):** cites `schalekamp2015split` and `correa2016splitting` in a single background sentence on splittable $\sum (w_j) C_j$ models; `sum C=0`, `three machine=0`, `P_3=0`, `P3=0`, `1212.1754=0`.
- **OpenAlex (single-work):** `W2068921802`, `cited_by_count=17` (`2026:3, 2024:1, 2023:1, 2022:3, 2021:1, 2020:1, 2019:2, 2018:2, 2016:1, 2014:2`); `filter=cites:W2068921802` returns `HTTP 429` (cooldown until `~2026-12-22T04:40Z`).

## 3. Mandatory `DataCite` + `Zenodo` (`#1171`), `HAL`, `GH`, `search_web`
- **DataCite (`200`):** `1212.1754` (`0`), `s10951-014-0370-4` (`0`), `"splittable jobs" "completion time"` (`0`), `"lot streaming" "parallel" "setup"` (`4`, Zenodo 2017/2020 hybrid-flowshop/job-shop classifications — unrelated), `"Schalekamp" "Sitters"` (`2`: self `1212.1754` + unrelated `1404.4766`), `"Verdugo" "split" "setup"` (`1`: self `1212.1754`).
- **Zenodo (`200`, strict `AND` + quoted):** `"1212.1754"` (`0`), `"split scheduling" AND "uniform setup"` (`0`), `"Schalekamp" AND "scheduling"` (`0`), `"splittable" AND "setup" AND "P3"` (`0`), `"split" AND "setup" AND "completion time" AND "three machines"` (`0`). (Unquoted multi-word queries return OR noise.)
- **HAL (`200`):** `"1212.1754"` (`0`), `"split scheduling" "setup"` (`1`: `hal-01249095`, self), `"Schalekamp" "Sitters"` (`1`: `hal-01249095`, self).
- **GitHub REST `search/issues` (`200`):** `"1212.1754"` (`0`), `"Schalekamp" scheduling` (`0`), `"split scheduling" setup` (`2953`, unrelated software noise).
- **`schedulingzoo.lip6.fr`:** unreachable (`-1`, timeout/connection error).
- **`search_web` (7 queries):** checked *J. Scheduling* 2015 follow-ups (2015–2026), *ORL* 2016 Correa–Verdugo–Verschae, *EJOR* 2026 Allahverdi & Allahverdi review, Graham-notation synonyms (`P3|s,split`, `Pm|s,split`), and Scheduling Zoo. No prior resolution found. (2 `site:hexagonmath.org`/`site:palomar-registry.org` queries returned empty summary errors.)

## 4. Disclosed Residuals (for Pro Audit / Gate 3)
- **`OpenAlex filter=cites:W2068921802` (`HTTP 429`, resets `~2026-12-22T04:40Z`):** `cited_by_count=17` includes **`2026:3`** (1 identified: `10.1016/j.ejor.2026.03.041` Allahverdi & Allahverdi 2026 review; **2 other 2026 edges + 1 2024 edge not retrievable via `OA`/`S2`** — verify when `OA` resets or at Gate 3).
- **Paywalled full texts not read:** `10.1016/j.ejor.2026.03.041` (Allahverdi & Allahverdi 2026 *EJOR* review), `10.1016/j.orl.2016.04.011` (*ORL* 2016 — abstract/secondary read), `10.1007/s10951-014-0370-4` VoR (`arXiv:1212.1754v1` read).
- **Unreachable / partial:** `schedulingzoo.lip6.fr` timed out; `search_web` empty summary on `hexagonmath.org`/`palomar-registry.org`; `DBLP` / Google Scholar / GitHub `search/code` (`401`) not scraped.

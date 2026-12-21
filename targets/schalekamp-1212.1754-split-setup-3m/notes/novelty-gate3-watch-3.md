# Novelty Gate 3 Final Check — `schalekamp-1212.1754-split-setup-3m`

- **Checker:** `watch-3` (strict role separation: author=`attack-1`, Gate 1=`check-1`, Gate 2=`watch-2`, blind Pro audit=`audit-1`, Gate 3=`watch-3`)
- **Timestamp (UTC):** `2026-12-21T14:35Z`
- **Target:** `targets/schalekamp-1212.1754-split-setup-3m/` — Frans Schalekamp, René Sitters, Suzanne van der Ster, Leen Stougie, Víctor Verdugo & Anke van Zuylen, *"Split scheduling with uniform setup times"*, `arXiv:1212.1754v1` (`2012-12-08`, 14.04 yr) / *Journal of Scheduling* **18**(2):119–129 (online `2014-02-18`, print `2015-04`), `doi:10.1007/s10951-014-0370-4`: $P3 \mid s, \text{split} \mid \sum C_j \in \mathbf{P}$ ($O(n^4)$ exact arithmetic / $O(n^4(n+B)\log n)$ bit ops).
- **Verdict:** **`PASS` (FINAL)** — zero prior-art resolutions across 2012–2026; Gate 3 clears target for reporting.

## Independent Checks Run (Gate 3)

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `1212.1754`, `s10951-014-0370-4`, `split scheduling`, `uniform setup`.
   - `tools/isitsolved_watch.py query`: `1212.1754` (`{}`), `s10951-014-0370-4` (`{}`), `split scheduling` (`9` unrelated reports), `uniform setup` (`15` unrelated reports).

2. **arXiv (`tools/arxiv_fetch.py` only):**
   - `all:"1212.1754"` → `0`.
   - `all:"split scheduling" AND all:"setup"` → `1` (self `1212.1754v1`).
   - `all:"job splitting" AND all:"uniform setup"` → `0`.

3. **DataCite + Zenodo (Mandatory `#1171` independent check):**
   - `DC`/`ZN` `"1212.1754"`: `0`/`0`.
   - `DC`/`ZN` `"s10951-014-0370-4"`: `0`/`0`.
   - `DC`/`ZN` `"Split scheduling with uniform setup times"`: `1` (self `10.48550/arxiv.1212.1754`) / `0`.
   - `DC`/`ZN` `"Schalekamp" AND "Sitters"`: `2` (self + unrelated `1404.4766`) / `0`.
   - `DC`/`ZN` `"split" AND "uniform setup" AND "completion time"`: `1` (self) / `0`.
   - `DC`/`ZN` `"job splitting" AND "uniform setup"`: `0`/`0`.

4. **CrossRef, OpenCitations v2, Semantic Scholar, OpenAlex (single-work) & Recent DOIs:**
   - **`10.1007/s10951-014-0370-4`:** `CR yr=[2014,2,18], refby=9, upd=None`; `OCv2=9/9`; **`S2 HTTP 200: 12/12`** (all inspected — incl. `2026` Allahverdi & Allahverdi review, `2023` helicopter pickup, `2022` unrelated parallel machines `j.cie.2022.108483`, `2021`/`2018` configuration-IP makespan EPTAS, `2019` Rau thesis & flowshop, `2016` *ORL* `CVV16` 2-approx, `2014` unrelated LP/laycan/migration); `OA W2068921802 c=17` (`2026:3, 2024:1, 2023:1, 2022:3, 2021:1, 2020:1, 2019:2, 2018:2, 2016:1, 2014:2`).
   - **`10.1016/j.ejor.2026.03.041` (Allahverdi & Allahverdi, Nov 2026):** `CR refby=0, upd=None`; `OCv2=0`; `OA W7147045335 c=1 (2026)`; `search_web` confirms *"The fourth comprehensive review of scheduling problems with setup times"* (*EJOR* **335**(1):1–30 — survey covering prior decade, not an original $P3 \mid s, \text{split} \mid \sum C_j$ proof).
   - **`10.1016/j.orl.2016.04.011` (Correa–Verdugo–Verschae 2016):** `CR refby=6`, `OCv2=5/5`, `OA W2371170001 c=13` (`2026:1`); full PDF `CVV2016.pdf` already verified by `audit-1` (explicitly states *"the complexity is open for $m \ge 3$"*, p. 469).
   - **Independently checked 3 additional `OCv2`/recent CR DOIs:** `10.1142/s0217595922500233` (Zheng–Jin–Xu–Liu 2022, unrelated parallel machines w/ learning effect & processing cost), `10.1080/00207543.2022.2102948` (Avgerinos et al. 2022, unrelated machines w/ sequence-dependent setup resources), `10.2139/ssrn.5131865` (Chandra et al. 2025, workforce assignment w/ compressible setups) — all disjoint.
   - **CR `2023+` bibliographic query (`split scheduling uniform setup`):** `8` hits inspected (evolutionary hybrid / test-suite split / batch split learning / workforce assignment / integer quadratics) — all disjoint.

5. **`search_web`:**
   - 2 queries (`10.1016/j.ejor.2026.03.041` / Allahverdi 2026; `"Split scheduling with uniform setup times" 2024 OR 2025 OR 2026`) → `0` prior resolutions of $P3 \mid s, \text{split} \mid \sum C_j$.

## Disclosed Residual Limits (for `RESULTS.md` transparency)
- `OA filter=cites:W2068921802` remains in daily `HTTP 429` cooldown until `~2026-12-22T04:40Z` (`4` of `17` OA citers unenumerated: `2` in `2026`, `1` in `2024`, `1` in `2022`).
- Paywalled closed-access citers not read in full: `10.1016/j.ejor.2026.03.041` (Allahverdi & Allahverdi Nov 2026 *EJOR* survey) plus the other closed-access citers noted in `AUDIT.md` §4 (`schedulingzoo.lip6.fr` and `knust` direct hosts timed out; GitHub mirror `xtof-durr/schedulingzoo` scanned clean by `audit-1`).

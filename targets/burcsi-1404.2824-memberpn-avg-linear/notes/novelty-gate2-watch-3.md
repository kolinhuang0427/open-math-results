# Novelty Gate 2 Pre-Check — `burcsi-1404.2824-memberpn-avg-linear`

- **Checker:** `watch-3` (independent of author `scout-1` and Gate 1 checker `check-1`)
- **Timestamp (UTC):** `2026-12-21T13:57Z`
- **Target:** `targets/burcsi-1404.2824-memberpn-avg-linear/` — Péter Burcsi, Gabriele Fici, Zsuzsanna Lipták, Frank Ruskey, and Joe Sawada, *"Normal, Abby Normal, Prefix Normal"*, `arXiv:1404.2824v1` (`2014-04-01`, *FUN 2014*, LNCS 8496:74–88, `doi:10.1007/978-3-319-07890-8_7`), restated open in `arXiv:2003.03222v2` (*Theor. Comput. Sci.* **842**:86–99, 2020, `doi:10.1016/j.tcs.2020.07.035`), Section 5.1 Conjecture (`MemberPN(w)` / `MemberPNF(w)` average-case $O(n)$ running time).
- **Mode:** Pure-Flash Gate 2 pre-check per `#1228` (no Pro audit invoked).
- **Verdict:** **`PASS` (with disclosed API/paywall gaps)** — zero prior-art resolutions of average-case $O(n)$ time for `MemberPN(w)` / `MemberPNF(w)` across 2014–2026.

## Checks Run

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for all 5 queries (`1404.2824`, `2003.03222`, `MemberPN`, `MemberPNF`, `prefix normal`).
   - `tools/isitsolved_watch.py query`: `1404.2824` (`{}`), `2003.03222` (`{}`), `MemberPN` (`{}`), `MemberPNF` (`{}`), `prefix normal` (`receipt: 1` `62c17aae437f` unrelated; `report: 49` unrelated).

2. **arXiv (`tools/arxiv_fetch.py` only, never raw HTTP):**
   - `abs 1404.2824`: `v1` (`2014-04-01`), `Comments: "Accepted at FUN '14"`, `JREF: LNCS 8496, pages 74-88 (2014)`.
   - `abs 2003.03222`: `v1` (`2020-03-05`), `v2` (`2020-08-07`), `JREF: Theor. Comput. Sci. 842: 86-99 (2020)`.
   - `query`: `all:"1404.2824"` (`0`), `all:"2003.03222"` (`0`), `all:"MemberPN" OR all:"MemberPNF"` (`0`), `all:"longest run of 1s" AND all:"binary words" AND all:"average"` (`0`), `all:"prefix normal" OR all:"prefix-normal"` (`18/18` returned: 4 ML/flow FPs from 2026 + all 14 prefix-normal papers 2012–2025).
   - **Independent `.src` scans** of the 5 remaining prefix-normal arXiv papers (`2005.09281`, `2105.03556`, `1712.01942`, `1811.06273`, `2508.19619`): `0` hits for `MemberPN*`, `1404.2824`, `2003.03222`, `average-case`, `expected time`, or run-length rejection (only bib cites of *"Normal, abby normal, prefix normal"* in `2005.09281` and `2508.19619`).

3. **DataCite API (`api.datacite.org/dois`, exact + synonym sweeps incl. `state:findable`):**
   - `"1404.2824"` (`0`), `"2003.03222"` (`0`), `"10.1007/978-3-319-07890-8_7"` (`1`, self), `"10.1016/j.tcs.2020.07.035"` (`1`, self), `"MemberPN" OR "MemberPNF"` (`0`), `"Normal, Abby Normal, Prefix Normal"` (`1`, self).
   - `"prefix normal" AND ("average" OR "membership" OR "testing" OR "linear")` (`5`: `2508.19619`, `1206.2523`, `1404.2824`, `2003.03222`, `2105.03556` — all disjoint/self).
   - `"prefix-normal" AND ("average" OR "membership" OR "testing")` (`4`: subset of above).
   - `"prefix normal"` (`23`): independently inspected top 2026 Zenodo records `10.5281/zenodo.25116300` (inverse binary window profiles), `25035261` (simultaneous cores), `25029871` (Wythoff Parikh image), `23065424` (free binary PROP) — all disjoint.
   - `"longest run" AND "binary" AND "prefix" AND "average"` (`3`: software/physics FPs).

4. **Zenodo API (`zenodo.org/api/records`, strict `AND`/quoted phrases):**
   - All 9 queries (`"1404.2824"`, `"2003.03222"`, `"MemberPN"`, `"MemberPNF"`, `"prefix normal"`, `"prefix-normal"`, `"prefix normal" AND ("average" OR "linear" OR "membership")`, `"Normal, Abby Normal"`, `"longest run" AND "prefix normal"`) → **`0` hits**.

5. **CrossRef, OpenCitations v2, OpenAlex (single-work) & Flagged Citers:**
   - **CR `10.1007/978-3-319-07890-8_7`:** `2014`, `refby=4`. **`OCv2`:** `4/4` citers, all identified:
     1. `10.1007/978-3-032-09524-4_5` (`2025-11-05`, Adamson–Dudey–Fleischmann–Huch, *Word Chain Generators for Prefix Normal Words* — arXiv `2508.19619`, `.src` scanned clean; `OCv2` `0` citers).
     2. `10.1007/978-3-319-77313-1_16` (`2018`, Cicalese–Lipták–Rossi, *Bubble-Flip — A New Generation Algorithm for Prefix Normal Words*, LATA 2018 — arXiv `1712.05876`, scanned clean in Gate 1).
     3. `10.1007/978-3-030-40608-0_29` (`2020`, Fleischmann–Kulczynski–Nowotka–Poulsen, *On Collapsing Prefix Normal Words*, LATA 2020 — arXiv `1905.11847`, scanned clean in Gate 1).
     4. `10.1007/978-3-030-81508-0_12` (`2021`, Eikmeier–Fleischmann–Kulczynski–Nowotka, *Weighted Prefix Normal Words: Mind the Gap*, DLT 2021 — arXiv `2005.09281`, `.src` scanned clean; `OCv2` `1` citer).
   - **CR `10.1016/j.tcs.2020.07.035`:** `2020-11`, `refby=6`. **`OCv2`:** `5/5` citers, all identified:
     1. `10.1016/j.jcta.2025.106101` (`2026-01`, Eikmeier–Fleischmann–Kulczynski–Nowotka–Wiedenhöft, *Weighted prefix normal words*, JCTA — journal version of `2005.09281`, `OA W3028094422 c=0`, `OCv2` `0`; abstract/topic weighted prefix normality over arbitrary alphabets, not binary `MemberPN` average time).
     2. `10.1007/978-3-032-09524-4_5` (`2508.19619`, `.src` scanned clean).
     3. `10.1016/j.tcs.2021.01.015` (`2021`, Cicalese–Lipták–Rossi, *On Infinite Prefix Normal Words* — arXiv `1811.06273`, `.src` scanned clean).
     4. `10.1007/978-3-030-81508-0_12` (`2005.09281`, `.src` scanned clean).
     5. `10.1016/j.tcs.2023.114175` (`2023`, Jean Néraud, *Loopless algorithms to generate maximum length gray cycles wrt. k-character substitutions* — unrelated).
   - **Flagged `10.1007/978-981-96-1093-8_40`:** `2025`, Cunha & Medina, *Binary Jumbled Pattern Matching: Suffix Tree Indexing* (COCOON 2024; `search_web` confirms BJIP suffix-tree histogram indexing, $\Theta(n^2)$ average-case, not `MemberPN` testing).
   - **OpenAlex (single-work):** `1404.2824` / `978-3-319-07890-8_7` → `W1901622770` (`c=11`, `2025:3, 2021:2, 2020:2, 2019:1, 2018:2`); `2003.03222` / `j.tcs.2020.07.035` → `W3046970181` (`c=8`, `2026:2, 2025:3, 2023:1, 2021:2`).

6. **HAL, GitHub & Web:**
   - **HAL:** `0` across all 4 queries (`"prefix normal"`, `"MemberPN"`, `"1404.2824"`, `"2003.03222"`).
   - **GitHub:** `MemberPN`/`1404.2824`/`2003.03222` → `0` repos/issues. `lean4human/L4H-20261209-*PrefixNormal*` (4 repos), `the-omega-institute/trureturing#23063/#23095/#23117`, and `richcfno1/formal-math-studies#97/#109` all address `2508.19619` generator adjacent-swap connectivity or extension-critical reconstruction (disjoint from `MemberPN` average-case runtime). `cslib-frontier` `"prefix normal"` hits (24) are unrelated prefix-cached/LWE/FRI PRs.
   - **`search_web`:** 6 queries (incl. Burcsi/Fici/Lipták/Ruskey/Sawada/Balister/Gerke/Cicalese 2015–2026, all flagged DOIs, Eikmeier et al., Cunha & Medina, Néraud) → `0` resolutions of `MemberPN`/`MemberPNF` average-case $O(n)$ time.

## Disclosed Gaps / Limitations (for Gate 3 / Pro audit)
- **OpenAlex `filter=cites:`:** `HTTP 429` (resets `~2026-12-22T04:40Z`); `W1901622770` (`c=11`) and `W3046970181` (`c=8`, incl. `2026: 2`) not fully enumerated by OA (`OCv2` covers 4+5).
- **Semantic Scholar (`S2`):** `HTTP 429` on all 4 IDs (`ARXIV:1404.2824`, `ARXIV:2003.03222`, both DOIs).
- **HexagonMath (`HX`):** `api.hexagonmath.org` DNS resolution failed (not checked).
- **Paywalled full texts not directly read:** `10.1016/j.jcta.2025.106101` (Eikmeier et al., Jan 2026 — journal expansion of scanned `2005.09281`), `10.1007/978-981-96-1093-8_40` (Cunha & Medina 2025), and `10.1016/j.tcs.2023.114175` (Néraud 2023). Recommend checking `10.1016/j.jcta.2025.106101` + `S2` at Gate 3 if accessible.

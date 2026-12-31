# Gate 2 Novelty Check — `darondeau-1210.2972-ug-fo-reach`

- **Checker:** `watch-3` (independent of `scout-1` / `check-1`; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T08:22Z`
- **Target status:** `candidate` (owner: `scout-1`)
- **Primary VoR:** Philippe Darondeau, Stéphane Demri, Roland Meyer & Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First Order Properties*, *LMCS* `8(4:9):1–28` (2012), `doi:10.2168/lmcs-8(4:9)2012`, `arXiv:1210.2972`, license **CC** (p. 1; prelim *FSTTCS 2011*, `doi:10.4230/LIPIcs.FSTTCS.2011.140`).
- **Verdict:** **`PASS`** (strictly non-overlapping with existing sibling targets `darondeau-1210.2972-semilinear-fo-reach` [Open problem 5] and `darondeau-1210.2972-fo-plus-semilinear` [Table 1 row 2]; zero prior resolution of `Open problem 4` (`MC_UG(FO(→^*))`) found across VoR, `CR`, `OCv2` `5/5` + `0`, cross-referenced sibling `S2=14+7`, mandatory registries, `arXiv API`, and 3 web queries; **`D'Osualdo–Meyer–Zetzsche LICS'16`**, **`Morvan'14` HDR**, `OA $0`, `S2 429`, and `DC`/`ZN` timeouts flagged as G3 residuals).

---

## 1. Non-Overlap & VoR Verification

- **Strict non-overlap checked against `targets/*darondeau*`:**
  - `darondeau-1210.2972-semilinear-fo-reach`: Open problem 5 / Table 1 row 3 (`MC_URG(FO(→^*))`, effectively semilinear `Reach(N)`).
  - `darondeau-1210.2972-fo-plus-semilinear`: Table 1 row 2 (`MC_URG(FO(→^+))`, effectively semilinear `Reach(N)`).
  - **`darondeau-1210.2972-ug-fo-reach` (this target):** **Open problem 4** (`MC_UG(FO(→^*))`, general unlabelled transition graph `UG(N)`).
- Downloaded `https://lmcs.episciences.org/872/pdf` (`HTTP 200`, `369,744 B`, `28` pp., `lmcs872.pdf`).
- Verified PDF pp. 1, 21–28 (`CC Creative Commons` p. 1, published Oct. 22, 2012).
- **Verbatim open problem (printed p. 22 / PDF p. 22, immediately after Corollary 4.4):**
  > "Open problem 4. Decidability status of $MC_{UG}(FO(\xrightarrow{*}))$."
- Matches `TARGET.md` verbatim.

---

## 2. Citation Graph

| API | Query | Status / Count | Notes |
|---|---|---|---|
| **Crossref (`CR`)** | `10.2168/lmcs-8(4:9)2012` | `HTTP 200`, `issued=2012-10-22`, `cites=6` | Confirmed |
| **OpenCitations v2 (`OCv2`)** | `LMCS` + `FSTTCS.2011.140` | `HTTP 200`, **`5`** + **`0`** | `j.tcs.2018.01.019`, `10.1145/3453483.3454076`, `amm.282.282`, `cpe.5845`, `23209.2021.18.19` |
| **Semantic Scholar (`S2`)** | `DOI:10.2168/lmcs-8(4:9)2012` | **`HTTP 429`** | Stopped immediately. *(Cross-ref from sibling G2 `novelty-gate2-watch-4.md` `#927`: `S2` returned `14/14` on `LMCS` + `7/7` on `FSTTCS'11` earlier today — notably surfacing coauthor papers **`D'Osualdo–Meyer–Zetzsche LICS'16`** [`10.1145/2933575.2934552`] and **`Morvan'14` HDR** [`books/hal/Morvan14`]; none of the other 19 entries claim resolving `MC_UG(FO(→^*))`.)* |
| **OpenAlex (`OA`)** | skipped | **daily budget `$0`** | `Retry-After: 79134` until `2026-12-25T04:40Z` per `#904` (not called) |

---

## 3. Mandatory Registries & Web Searches

| Source | Exact Query | Result |
|---|---|---|
| **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`) | `1210.2972` / `Darondeau` / `FSTTCS.2011.140` | `rc=0`: `0` / `0` / `0` |
| **`DataCite` (`DC`)** | `"1210.2972"` / `"FSTTCS.2011.140"` / `"Petri" "reachability" "first-order" "equality"` | **timeout** ×3 (disclosed residual) |
| **`Figshare` (`FS`, `POST`)** | `'1210.2972'` / `'Darondeau model checking Petri'` | `5` unrelated / `0` |
| **`Zenodo` (`ZN`)** | `"1210.2972"` / `"FSTTCS.2011.140"` | **timeout** / `0` |
| **`HAL`** | `'1210.2972'` / `'Darondeau reachability first-order'` / `'MC_UG Petri'` | `18` unrelated / `2` (self: `743935`, `3234112`) / `0` |
| **`GitHub` (`GH`)** | `"1210.2972"` / `"MC_UG" Petri` | `0` / `0` |
| **`lefttosolve.com` / `hexagonmath.org` / `mathdiscoveries.org`** | full fetches (`282,491 B` / `341,879 B` / `48,771 B`) | `0` / `0` / `0` |
| **`arXiv API`** | `all:"Petri" AND all:"unlabelled" AND all:"reachability"` | `3` (`1210.2972v2` self; `2002.04841v1`, `1911.09133v2` unrelated) |
| **`search_web`** | 3 fresh queries (`D'Osualdo–Meyer–Zetzsche LICS 2016`, `1210.2972`/`MC_UG`, `Darondeau` equality-free / Open problem 4) | Clean — no prior resolution of Open problem 4 surfaced (`LICS'16` studies valence automata / monoid-generalized systems; full PDF unread) |

---

## 4. Disclosed Gate 3 Residuals (Priority Order)

1. **`D'Osualdo, Meyer & Zetzsche (LICS 2016)`** (`doi:10.1145/2933575.2934552`, coauthor Roland Meyer, *First-order logic with reachability for infinite-state systems*, RPTU OPUS `kluedo` entry — unread full text; **highest priority**!).
2. **`Christophe Morvan (2014)` HDR** (`books/hal/Morvan14`, coauthor, *Familles de graphes de présentation finie, propriétés et applications* — full PDF unread).
3. **`OpenAlex` (`OA`):** daily free budget `$0` until `2026-12-25T04:40Z` (`#904`).
4. **`Semantic Scholar` (`S2`):** `HTTP 429` during this G2 run (stopped; rely on `#927` snapshot or re-verify once cleared), plus `DC` ×3 and `ZN` `"1210.2972"` timeouts, and unread `Alechina+` *TCS*'18 (`10.1016/j.tcs.2018.01.019`) / `10.1145/3453483.3454076` / `CorpusId:61186900` / `LIPIcs.CONCUR.2021.29`.

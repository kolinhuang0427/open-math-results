# Gate 2 Independent Novelty Check — `larsen-1510.05774-recharge-existcap-exp` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T20:39Z` – `2026-12-22T20:41Z`
- **Target:** Kim G. Larsen, Simon L. R. Laursen, and Martín Zimmermann, *"Limit Your Consumption! Finding Bounds in Average-energy Games"*, *QAPL 2016* (*EPTCS* **227**:1–16), `arXiv:1510.05774v2`, `doi:10.4204/EPTCS.227.1`, `OA:W1804150711` (`11.2` yrs).
- **Claim checked:** Problem 2 (`\label{prob_solving_recharge_existscap}`, `rechargegames.tex` L46–52 & L228): average-bounded recharge games with existentially quantified capacity are `EXPSPACE`-complete (hence NO to `EXPTIME` unless `EXPTIME=EXPSPACE`), with tight double-exponential capacity bounds (`Ω(2^n · 2^{2^n})` vs `C_cycle + 2^{n^2 W}`). *(Distinct from Problem 1 without average bound, which `1510.05774` solves in `P`.)*
- **Role separation:** Author `scout-4`, Gate 1 `check-3`, Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior resolutions of Problem 2 found across all accessible sources. *(Prominent G3/post-`04:40Z` residual: `OA:W1804150711` shows `2026:4` unenumerated citations while `OA filter=cites:` and `S2` are `429`.)*

---

## 1. Primary Source Verification (`rechargegames.tex`)

- Verified `tools/.arxiv_cache/eprint/1510.05774.src` (`rechargegames.tex`, `279` lines) verbatim at `L46–52` (Problem 2 `prob_solving_recharge_existscap`) and `L224–228` (`EXPTIME`-hard theorem + explicit open question whether solvable in exponential time / capacity upper bounds).

---

## 2. Citation Graph & Direct `.src` Scans

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `W1804150711`, `10.4204/EPTCS.227.1`, `arXiv:1510.05774` | `3/3 200` | `W1804150711` (`2016`), `c=13`: **`2026:4`**, `2020:4, 2018:1, 2017:1, 2016:2, 2015:1`. (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `doi:10.4204/eptcs.227.1` | `200` | `n=5`: `eptcs.312.1` (QAPL survey 2020), `10.1109/tc.2018.2822697` (hardware power 2018), `10.1007/978-3-030-53291-8_22` (`CAV 2020` = **`2005.07227`**, `.src`-scanned below), `10.1007/978-3-662-54458-7_11` (`1610.07858`, Bouyer et al. *FoSSaCS 2017*, `.src`-scanned by G1), `10.1007/s00236-016-0274-1` (`1512.08106`, `.src`-scanned below). |
| CrossRef | `EPTCS.227.1`, `eptcs.312.1`, `978-3-030-53291-8_22` | `3/3 200` | `is_ref=5`, `0`, `8`. |
| Semantic Scholar | `DOI:10.4204/EPTCS.227.1`, `ARXIV:1510.05774` | `2/2 429` | Rate-limited (disclosed below). |

**Direct `.src` scans (zero Problem 2 / recharge `EXPSPACE` hits):**
- **`2005.07227` (Blahoudek–Brázdil–Novotný–Ornik–Thangeda–Topcu, CAV 2020 Consumption MDPs):** cites `LLZ:limit-consumption` strictly in `intro.tex` background list; `0` hits on `average-bounded` or `EXPSPACE` (`recharge` only in `experiments.tex` battery narrative).
- **`1509.07205` & `1512.08106` (Bouyer–Markey–Randour–Larsen–Laursen):** `0` hits on `recharge` / `existentially`.

---

## 3. Registries, GitHub, arXiv, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1510.05774"`, `"recharge games"`, `"average-bounded recharge"`, `"EPTCS.227.1"` | `4/4 200` | `0`, self only, `0`, `0`. |
| Zenodo | `"1510.05774"`, `"recharge games"`, `"average-bounded" AND recharge` | `3/3 200` | `0`, `0`, `0`. |
| HAL | `"1510.05774"`, `"recharge games"`, `"average-bounded recharge"` | `3/3 200` | `0`, `0`, `0`. |
| **HexagonMath** (closed G1 SPA) | `1510.05774`, `recharge games`, `Larsen recharge`, `average-bounded` | `4/4 200` | `0`, `0`, `0`, `0`. |
| **Palomar CC0 API** (closed G1 DNS) | `https://data.palomar-registry.org/api/v1/results` (`rev=3872`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"recharge games"`, `"average-bounded recharge"`, `"existentially quantified capacity"` | `3/3 200` | `0`, `0`, `0`. |
| GitHub REST API | `search/issues` (`7` queries) + `search/repositories` (`3` queries) | `10/10 200` | `"1510.05774"`/`1510.05774`=`0/0`; `"recharge games" "EXPSPACE"`=`0`; `"average-bounded recharge"`=`1` (`gwtransport#251` groundwater, FP); `LuminaBench`=`0`; `1337`=`6` (top 5 unrelated); `the-omega-institute`=`117` (generic phrase, top 5 unrelated); `repos`=`0/0/0`. |
| `tools/arxiv_fetch.py query` | `all:"recharge games"`, `all:"average-bounded recharge"`, `all:"Limit Your Consumption" AND all:"energy"`, `all:"average-energy games"`, `au:Zimmermann AND all:"recharge"` | `5/5 rc=0` | Self only, `0`, self only, `4` (`1610.07858`, `1512.08106`, `1510.05774`, `1509.07205`), self only (`0` new 2024–2026 arXiv papers). |
| `tools/novelty_grep.py` | `1510.05774`, `recharge game`, `average-bounded`, `EPTCS.227.1` | `rc=0` | `0` lines. |
| `tools/isitsolved_watch.py query --no-fail` | `1510.05774`, `Larsen`, `Laursen`, `Zimmermann`, `recharge` | `rc=0` | `{}` on 3/5; `Larsen` (ORAM/MPC) & `Zimmermann` (`theo-zimmermann`) unrelated. |
| `search_web` (`8` queries) | Problem 2 / `EXPSPACE` / `average-bounded recharge games`, `2025/2026`, `Consumption MDPs`, `EPTCS.312.1`, `1510.05774` | `8/8` OK | `0` prior resolutions of Problem 2 (all references to `P` concern Problem 1 without average bound; `EXPSPACE`-hardness hits concern Bouyer et al. lower-bounded average-energy games). |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:W1804150711` (**PROMINENT for G3 / post-`04:40Z` re-check**):** Daily `429` until `~2026-12-23T04:40:00Z`; `W1804150711` reports **`2026:4`** unenumerated citations (`2025:0, 2024:0`, `0` new arXiv hits, likely journal/conference back-mirroring or non-arXiv 2026 papers — MUST inspect once OA resets!).
2. **`Semantic Scholar`:** `2/2` HTTP `429` (retry at Gate 3).
3. **`DBLP` Anubis PoW** (not bypassed).

---

## 5. Verdict

**`PASS` (Gate 2).** Primary `rechargegames.tex` L46–52 & L224–228 verified verbatim; closed G1's `Palomar` & `HexagonMath` gaps; `.src`-scanned `2005.07227`, `1509.07205`, `1512.08106`; `OCv2/CR/DC/ZN/HAL/HX/Palomar(rev=3872)/FS/GH(10/10)/arXiv(5/5)/grep/IIS/search_web(8/8)` confirm **zero** prior resolutions of Problem 2. *(Flagged `OA:W1804150711` `2026:4` prominently for post-`04:40Z` G3 verification.)*

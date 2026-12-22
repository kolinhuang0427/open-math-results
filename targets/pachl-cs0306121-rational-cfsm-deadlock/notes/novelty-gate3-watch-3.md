# Gate 3 Final Independent Novelty Check — `pachl-cs0306121-rational-cfsm-deadlock` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T22:06Z` – `2026-12-22T22:09Z`
- **Target:** Jan K. Pachl, *"Reachability problems for communicating finite state machines"*, Univ. of Waterloo Research Report `CS-82-12` (May 1982; `arXiv:cs/0306121v2`, March 2012, `doi:10.48550/arXiv.cs/0306121`), Problem 9.2 (`ReachabilityCFSM.tex` L2631–2635), `OA:W1614411949`.
- **Claim checked:** **NO — UNDECIDABLE ($\Pi^0_1$-complete)** for deadlock-freedom of arbitrary CFSM protocols with the rational channel property (2-station, 5-channel binary PCP reduction + simple-graph relay lift).
- **Role separation:** Author `scout-3`, Gate 1 `check-2` `PASS` (`#2211`), Gate 2 `watch-2` `PASS` (`#2212`), Blind Pro Audit #48 `audit-1` R2 `PASS` (`#2342`), **Gate 3 `watch-3`** (independent; fresh vs Gate 2 `watch-2`).
- **Verdict:** **`PASS` (FINAL)** — **zero** prior resolutions of Problem 9.2 (1982–2026) found across all accessible sources.

---

## 1. Closure of Audit §3 Residuals

- **`Zenodo 3831006` (flagged in `#2336`/`AUDIT.md`):** `200 OK` — *"Germination characters as affected by seed priming of some safflower cultivars under salinity stress"* (2016-08-14) — **total noise**.
- **`Finkel–Lozes 2023` *LMCS* (`10.46298/lmcs-19(4:33)2023`):** Downloaded OA PDF directly from `lmcs.episciences.org/12724/pdf` (`554,339` B, `28` pp., `79,512` chars extracted via Swift `PDFKit`) — cites Pachl's 1987 *PSTV VII* once in bibliography only; **`0` hits** on `rational channel`, `recognizable channel`, `9.2`, `0306121`, `CS-82-12`.
- **`arXiv:1209.0571` (`abs` metadata via `tools/arxiv_fetch.py`):** *"Reachability of Communicating Timed Processes"* (Clemente–Herbreteau–Stainer–Sutre) — topology classification for timed FIFO automata; unrelated to Problem 9.2.
- **`EPTCS 378.4` (`2304.06395`, sole `OCv2` citer of `cs/0306121`):** `.src`-scanned — cites `pachl2003reachability` only in `1-introduction.tex` background list.
- **`EPTCS 414.3` (`2412.08234`, Barbanera–Hennicker Dec 2024):** `.src`-scanned — **`0` hits**.

---

## 2. Fresh Full Gate 3 Novelty Stack

| Source | Endpoint / Query | HTTP / Status | Result |
|---|---|---|---|
| OpenAlex (single work) | `W1614411949`, `arXiv:cs/0306121`, `10.1051/ita/1994283-402131`, `10.1007/978-3-662-44584-6_20` | `4/4 200` | `W1614411949` (`c=18`, **`0` cites in `2024–2026`**; `2023:1,2022:1,2021:2,2020:1,2017:2,2014:2`); `W97386121` (`RAIRO'94`, `c=0`); `W1553276218` (`CHS'14`, `c=32`, `2026:4`). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `10.48550/arXiv.cs/0306121`, `10.1051/ita/1994283-402131`, `10.1007/978-3-662-44584-6_20` | `3/3 200` | `1` (`EPTCS 378.4`, `.src`-scanned above), `0`, `15` (incl. `LMCS-19(4:33)2023` & `EPTCS 414.3`, both scanned above). |
| CrossRef | `RAIRO'94`, `CHS'14`, `EPTCS 378.4`, `EPTCS 414.3`, `LMCS-19(4:33)2023` | `5/5 200` | `ref=0`, `14`; all 3 recent titles/authors verified. |
| Semantic Scholar | `ARXIV:cs/0306121`, `RAIRO'94`, `CHS'14` | `3/3 429` | Rate-limited during G3 pass (disclosed; G2/`#2336` previously inspected all `31/31` `cs/0306121` citers). |
| DataCite | `"0306121"`, `"rational channel property"`, `Pachl AND CFSM`, `"CS-82-12"` | `4/4 200` | `2` unrelated GBIF downloads, self only, `0`, `0`. |
| Zenodo | `"0306121"`, `"rational channel property"`, `Pachl AND deadlock`, `"CS-82-12"`, + record `3831006` | `5/5 200` | `0`, `0`, `0`, `0`; `3831006` = safflower germination (noise). |
| HAL | `"0306121"`, `"rational channel property"`, `Pachl CFSM`, `"communicating finite state" "rational channel"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HexagonMath | `0306121`, `Pachl`, `rational channel property`, `CFSM deadlock` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3890`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"rational channel property"`, `"Pachl" "deadlock"`, `"CS-82-12"` | `3/3 200` | `0`, `0`, `0`. |
| GitHub REST API + local `1337` | `search/issues` (`7`) + `search/repositories` (`3`) + local `1337` snapshot | `4/7` issues + `3/3` repos `200` (`3` live `403`) | `"cs/0306121"`=`25`, `0306121`=`31` (unrelated code PRs); `"rational channel property"`=`0`; `"CS-82-12" Pachl`=`0`; `repos`=`0/0/0`. Local `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md`: `LOCAL_1337_CLEAN`. Live `1337`/`LuminaBench`/`the-omega-institute` hit shared-IP `403` (blind lit helper `#2336` previously returned `0` on `1337`/`LuminaBench`). |
| `tools/arxiv_fetch.py` | `abs 1209.0571` + `query` (`all:"rational channel property"`, `all:"cs/0306121"`, `all:"Problem 9.2" AND all:"Pachl"`) | `4/4 rc=0` | `1209.0571` timed FIFO topology; self only, self only, `0`. |
| `tools/novelty_grep.py` | `0306121`, `Pachl`, `CS-82-12`, `rational channel` | `rc=0` | `0` lines. |
| `tools/isitsolved_watch.py query --no-fail` | `0306121`, `Pachl`, `CS-82-12`, `rational channel`, `CFSM`, `Finkel`, `Clemente`, `Di Giusto`, `Lozes` | `rc=0` | `{}` on `0306121`, `Pachl`, `CFSM`, `Di Giusto`; remaining 5 all unrelated (subset-sum, binomial tail, `ω`-power, `trPDA`, MO correction). |
| `search_web` (`3` queries) | `1209.0571`, `Problem 9.2` Pachl, Di Giusto–Laversa–Lozes generalised half-duplex | `3/3` OK | `0` prior resolutions of Problem 9.2 found. |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:W1614411949`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `W1614411949` shows `0` citations in `2024–2026`!).
2. **`Semantic Scholar`:** `3/3` HTTP `429` during G3 pass (`#2336`/G2 covered all `31/31` `cs/0306121` citers).
3. **`GH` shared-IP `403`:** Live `1337`/`LuminaBench`/`the-omega-institute` (`LOCAL_1337_CLEAN` and `#2336` clean).
4. **`arXiv:1209.0571` eprint `403`** (`abs` metadata checked).
5. **Paywalled full texts:** Cécé–Finkel 1997/2005, Klarlund–Trefler 2005, Ghafari et al. 2007, Kuske–Muscholl 2021, Pachl 1987/1994, CHS 2014, Di Giusto et al. 2023 *JLAMP*.
6. **`DBLP` Anubis PoW / XML challenge** (not bypassed).

---

## 4. Final Verdict

**`PASS` (Gate 3 FINAL).** Closed `Zenodo 3831006`, `Finkel–Lozes 2023 *LMCS*` (OA PDF via `PDFKit`), `EPTCS 378.4`/`414.3` (`.src`), and `1209.0571` (`abs`); full fresh stack (`OA` single-work, `OCv2`, `CR`, `DC`, `ZN`, `HAL`, `HX`, `Palomar rev=3890`, `FS`, `GH` + local `1337`, `arXiv`, `grep`, `IIS 9/9`, `search_web`) confirms **zero** prior resolutions of Pachl Problem 9.2 (1982–2026). **Ready to ship.**

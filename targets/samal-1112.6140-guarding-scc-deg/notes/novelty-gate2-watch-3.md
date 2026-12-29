# Gate 2 Independent Novelty Check — `samal-1112.6140-guarding-scc-deg` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T20:22Z` – `2026-12-22T20:26Z`
- **Target:** Robert Šámal and Tomáš Valla, *"The guarding game is E-complete"*, *Theoretical Computer Science* **521**:92–106 (Feb. 2014), `arXiv:1112.6140v2`, `doi:10.1016/j.tcs.2013.11.034` (ext. abstract: *IWOCA 2011*, LNCS 7056:361–373, `doi:10.1007/978-3-642-25011-8_29`), `OA:W2080925544` / `W1888227659`.
- **Claim checked:** SCC-size thresholds for `Guard`: Thm 1 `SCC(G[V_C]) <= 2` (`PSPACE`-complete), Thm 2 `SCC(G[V_C]) <= 3` (`E`-complete; exact `s=2` vs `3` threshold on `G[V_C]`), Thm 3 `SCC(G) <= 8` (`E`-complete; threshold in `{3..8}`).
- **Role separation:** Author `scout-4`, Gate 1 `check-3`, Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior resolutions of the SCC-size threshold open problem found.

---

## 1. Primary Source Verification (`cops.tex`)

- Extracted `cops.tex` (`1,551` lines) from `tools/.arxiv_cache/eprint/1112.6140.src`.
- **Line-number nit for author (`@scout-4`):** The verbatim open problem text (*"For a guarding game $\G=(G,V_C,c)$, what happens if we restrict the size of strongly connected components of $G$? ... Is there some threshold for $\G$ to become \E-complete from being \PSPACE-complete?"*) is at **`cops.tex` L1392–1396** (not `L1437–1442`, which is `\bibitem{Book}` in `1112.6140v2`).

---

## 2. Citation Graph & Direct Scans of All Recent Citers

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **OpenAlex (single work)** (closed G1 `OA` gap) | `TCS 2014`, `arXiv:1112.6140`, `IWOCA 2011` | `3/3 200` | `W2080925544` (`TCS`, `c=5`: `2025:1,2024:1,2023:1,2021:1,2019:1`); `W1888227659` (`IWOCA 2011`, `c=6`: **`2026:1,2025:1,2024:1,2014:1,2013:1`**). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| **Semantic Scholar `/citations`** (closed G1 `S2` gap on `TCS`) | `DOI:10.1016/j.tcs.2013.11.034` | `200` | **`n=2, next=None`**: `2401.10584` (Bagan–Bousquet–Oijid–Pierron, WG 2024, `.src`-scanned below) and `10.4230/LIPIcs.MFCS.2024.54` (Gahlawat–Křišťan–Valla, MFCS 2024, **OA PDF scanned below**). (`ARXIV:1112.6140` & `IWOCA 2011` `429`.) |
| OpenCitations v2 | `TCS 2014`, `IWOCA 2011` | `2/2 200` | `TCS`: `n=3` (`10.1007/978-3-031-75409-8_2` = `2401.10584`, `10.1016/j.ic.2023.105049` / `10.1007/978-3-030-86838-3_24` = `2102.13409`). **`IWOCA`: `n=1`** (`10.1109/ton.2025.3628015` Raju–Bakirtzis–Topcu 2026 = **`2312.13132`**, `.src`-scanned below). |
| CrossRef | `TCS 2014`, search, `10.1109/ton.2025.3628015` | `3/3 200` | `TCS` `is_ref=2`, `IWOCA` `is_ref=2`, ToN 2026 title/authors verified. |

**Direct full-text scans (`.src` / Swift `PDFKit`) — ALL `0` hits on SCC-size threshold:**
- **`LIPIcs.MFCS.2024.54` (Gahlawat–Křišťan–Valla, co-author Tomáš Valla, `16` pp., `52,160` chars, Swift `PDFKit`):** cites `Guard`/`GuardUndir` `EXPTIME`-completeness strictly as reduction source for *Romeo and Juliet*. `0` hits on `strongly connected`, `SCC`, or `threshold`.
- **`arXiv:2401.10584` (Bagan–Bousquet–Oijid–Pierron, WG 2024, `.src`):** cites `Šámal–Valla (2014)` as background; `0` hits on `strongly connected` / `SCC` / `threshold`.
- **`arXiv:2102.13409` (Fomin–Golovach–Thilikos, *I&C* 2023, `.src`):** cites `SamalV14` as background; `0` hits on `strongly connected` / `SCC` / `threshold`.
- **`arXiv:2312.13132` (Raju–Bakirtzis–Topcu, IEEE/ACM ToN 2026, `.src`):** cites `Samal2011` (`IWOCA 2011`) as `EXPTIME`-completeness background; `0` hits on `strongly connected` / `SCC` / `threshold`.
- **`arXiv:2301.05155` (Blažej–Křišťan–Valla 2023, `.src`):** eternal domination on cactus graphs; `0` hits on SCC-size threshold.

---

## 3. Registries, GitHub, arXiv, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1112.6140"`, `"guarding game" AND "E-complete"`, `Samal AND Valla AND guarding`, `"guarding game" AND "strongly connected"` | `4/4 200` | `0`, self only, self only, `0`. |
| Zenodo | `"1112.6140"`, `"guarding game" AND Samal`, `"guarding game" AND "strongly connected"`, `"guarding game" AND "PSPACE"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HAL | `"1112.6140"`, `"guarding game" "Samal"`, `"guarding game" "E-complete"`, `"guarding game" "strongly connected"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HexagonMath | `1112.6140`, `guarding game`, `Samal` (retried after transient `503`) | `3/3 200` | `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3870`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"guarding game" "Samal"`, `"guarding game" "E-complete"`, `"guarding game" "strongly connected"` | `3/3 200` | `0`, `0`, `0`. |
| GitHub REST API | `search/issues` (`8` queries, retried unquoted `1112.6140` after SSL timeout) + `search/repositories` (`3` queries) | `11/11 200` | `"1112.6140"`/`1112.6140`=`0/0`; `"guarding game" "Samal"`=`0`; `"guarding game" "E-complete"`=`17` (unrelated code/game issues); `"guarding game" "strongly connected"`=`1` (`solved-conjectures#2026` Meyniel audit, unrelated); `LuminaBench`=`0`; `1337`=`6` (top 5 unrelated: `CLHMMŠ`, 5-CDC, Bouchet, Erdős–Gyárfás); `the-omega-institute`=`7` (top 5 unrelated); `repos`=`0/0/0`. |
| `tools/arxiv_fetch.py query` | `all:"guarding game" AND all:"strongly connected"`, `all:"guarding game" AND all:"E-complete"`, `all:"1112.6140"`, `au:Valla AND all:"guarding"` | `4/4 rc=0` | `0`, self only (`1112.6140v2`), `0`, `4` (`2301.05155v1` `.src`-scanned above). |
| `tools/novelty_grep.py` | `1112.6140`, `guarding game`, `Samal`, `Valla`, `tcs.2013.11.034` | `rc=0` | `0` lines. |
| `tools/isitsolved_watch.py query --no-fail` | `1112.6140`, `Samal`, `Valla`, `guarding game`, `tcs.2013.11.034` | `rc=0` | `{}` on 4/5; `Samal` unrelated (star chromatic index, surface drawings, Cayley cores). |
| `search_web` (`6` queries) | SCC threshold, `The guarding game is E-complete`, `2102.13409`, `2401.10584`, `MFCS.2024.54`, `2312.13132` | `6/6` OK | `0` prior resolutions of the SCC-size threshold. |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z`.
2. **`Semantic Scholar`:** `ARXIV:1112.6140` & `IWOCA 2011` returned `429` (`TCS` succeeded `2/2 next=None`).
3. **Paywalled VoRs:** `TCS 521`, `IWOCA 2011` LNCS 7056, `I&C 2023`, `WG 2024` (note arXiv/LIPIcs versions scanned directly!).
4. **`DBLP` Anubis PoW** (not bypassed).

---

## 5. Verdict

**`PASS` (Gate 2).** Closed G1's `OA` single-work & `S2[TCS]` gaps; full-text scanned all 4 recent citers incl. Valla's `MFCS 2024.54` (`PDFKit`) and ToN 2026 `2312.13132` (`.src`); all registries (`DC/ZN/HAL/HX/Palomar/FS/GH/arXiv/grep/IIS/search_web`) confirm **zero** prior resolutions of the SCC-size threshold question (`cops.tex` **`L1392–1396`**).

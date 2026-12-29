# Gate 2 Independent Novelty Check — `slany-cs9911004-avoid-ramsey-parity` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T19:55Z` – `2026-12-22T19:58Z`
- **Target:** Wolfgang Slany, *"Graph Ramsey games"*, `arXiv:cs/9911004v1` (`ECCC TR99-047`, `1999-11-10`, `27.1` yrs; related `CG 2001` `10.1007/3-540-45579-5_12`, `TCS 2002` `10.1016/S0304-3975(01)00179-7`), `OA:W4394652280` / `W60214748` / `W1970539122`.
- **Claim checked:** Disproof of Open Problem `open:geven` (`dbai-tr-99-34.tex` L2336–2346) — *"Is it always true that the first player has a winning strategy in $G_{\text{Avoid-Ramsey}}(G,A,E^r,E^g)$ iff $c$ is even?"* — via 3 finite connected counterexamples (`(paw, P_3, ∅, ∅)` $c=4$ P2 wins; `(K_{3,3}, P_4, ∅, ∅)` $c=8<9$ P2 wins; `(H_6, K_3, E^r, E^g)` $c=3$ P1 wins). Explicitly does **not** claim `open:even` or `PSPACE`-completeness conjectures.
- **Role separation:** Author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior counterexamples or resolutions of `open:geven` found.

---

## 1. Primary Source Verification

- Extracted `dbai-tr-99-34.tex` (`2,515` lines) directly from `tools/.arxiv_cache/eprint/cs_9911004.src` (`218,819` B tarball).
- Verified verbatim:
  - `def:precolarr` (L620–626): complete-extension arrowing definition.
  - `def:gramsey` (L679–689): $G_{\text{Avoid-Ramsey}}(G,A,E^r,E^g)$, Red first, first unable to move loses.
  - `open:even` (L2320–2324, explicitly NOT claimed) and **`open:geven`** (L2336–2346, plus L2348–2352 noting positive answer would imply $\mathrm{PSPACE} = \Pi_2^p$).

---

## 2. Citation Graph & 2025–2026 Citer `.src` Scans

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **OpenAlex (single work)** (closed G1 `OA` gap) | `arXiv:cs/9911004`, `TCS 2002`, `CG 2001`, `arXiv:cs/0110049` | `4/4 200` | `W4394652280` (`1999`, `c=4`, `2015:1,2013:1`); `W1970539122` (`TCS 2002`, `c=9`, `2024:1,2023:2,2022:3,2020:1`); `W60214748` (`CG 2001`, `c=12`, **`2026:1,2025:1,2024:3,2023:2,2022:1,2020:1,2014:1`**); `W2952107808` (`cs/0110049`, `c=0`). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `TCS 2002`, `CG 2001`, `10.48550/arXiv.cs/9911004` | `3/3 200` | `TCS 2002`: `n=2` (`10.1145/3397478` Rahman–Watson 2020, `10.1007/s00493-023-00026-7` Rahman–Watson 2023). **`CG 2001`: `n=5`** (`10.1007/978-3-031-92935-9_8` Oijid CIAC 2025, `10.1007/s00236-025-00516-9` Wang–Huang–Zhou–Klasing–Mao *Acta Inf.* Feb 2026, `TCS 2002` self, `10.1007/978-3-319-13560-1_39` Go k-means 2014, `s00493-023-00026-7`). `9911004`: `n=0`. |
| CrossRef | `TCS 2002`, `CG 2001`, + all `5` `OCv2` citers | `7/7 200` | `TCS 2002` `is_ref=3`, `CG 2001` `is_ref=5`; titles/authors verified for all 5 citers. |
| Semantic Scholar | `ARXIV:cs/9911004`, `TCS 2002`, `CG 2001`, `cs/0110049`, `CorpusId:281516070` | `5/5 429` | Rate-limited during `watch-3` pass (disclosed below; G1 `scout-2` previously retrieved `14/7/13` citers and `.src`-scanned `8` arXiv citers). |

**Direct `.src` scans of the 2025–2026 `CG 2001` citers + `1909.02691`:**
- **`arXiv:2411.10093` (Oijid, CIAC 2025 — `10.1007/978-3-031-92935-9_8`):** `main.tex` cites `Slany2000` strictly as background for graph-structure positional games. `0` mention of `open:geven`, `Avoid-Ramsey`, or parity.
- **`arXiv:2303.04152` (Wang–Huang–Zhou–Klasing–Mao, *Acta Inf.* Feb 2026 — `10.1007/s00236-025-00516-9`):** cites `Slany01` strictly as `PSPACE`-completeness background for achievement games. `0` mention of `open:geven`, `Avoid-Ramsey`, or parity.
- **`arXiv:1909.02691v2` (*Bounds on Ramsey Games via Alterations*):** `0` hits on all keywords.

---

## 3. Registries, GitHub, arXiv, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"9911004"`, `"TR99-047"`, `Slany AND "Ramsey"`, `"Avoid-Ramsey"`, `"S0304-3975(01)00179-7"` | `5/5 200` | `2` unrelated Zenodo hits, `0`, self + `cs/0110049`, `0`, `0`. |
| Zenodo | `"9911004"`, `"TR99-047"`, `Slany AND "Ramsey"`, `"Avoid-Ramsey"` | `4/4 200` | `1` unrelated physics hit, `0`, `0`, `0`. |
| HAL | `"9911004"`, `"Graph Ramsey games"`, `Slany Ramsey`, `"avoidance game" "parity"` | `4/4 200` | `3` unrelated astrobiology hits, `0`, `0`, `0`. |
| HexagonMath | `9911004`, `Slany`, `Avoid-Ramsey`, `Graph Ramsey games` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3866`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"Graph Ramsey games"`, `"Slany" "Ramsey"`, `"avoidance game" "Ramsey"` | `3/3 200` | `0`, `0`, `0`. |
| GitHub REST API | `search/issues` (`9` queries) + `search/repositories` (`3` queries) | `12/12 200` | `"cs/9911004"`/`cs/9911004`=`4`, `"9911004"`=`8` (all unrelated code PRs); `"open:geven"`=`0`; `"Slany" "Ramsey"`=`0`; `"Avoid-Ramsey"`=`2328` (hyphen splits into generic `Avoid`+`Ramsey`, top 5 unrelated); `LuminaBench`=`0`; `1337`=`1` (triangle Ramsey exponent, unrelated); `the-omega-institute`=`8` (top 5 unrelated: Andres–Režan, Erdős 778, squared-norm, double-star); `repos`=`0/0/0`. |
| `tools/arxiv_fetch.py query` | `all:"Graph Ramsey games"`, `all:"avoidance game" AND all:"parity"`, `all:"cs/9911004"`, `au:Slany AND all:"Ramsey"` | `4/4 rc=0` | `3` (`1909.02691v2` `.src`-scanned above), `0`, self only, `cs/0110049v1` (Harary–Slany–Verbitsky). |
| `tools/novelty_grep.py` | `9911004`, `Slany`, `Avoid-Ramsey`, `TR99-047`, `open:geven` | `rc=0` | `0` lines. |
| `tools/isitsolved_watch.py query --no-fail` | `9911004`, `Slany`, `Harary`, `Verbitsky`, `Avoid-Ramsey`, `Ramsey game` | `rc=0` | `{}` on `9911004`/`Slany`; `Harary`/`Verbitsky`/`Avoid-Ramsey`/`Ramsey game` all unrelated (`CIG_g`, Hollenbeck–Verbitsky, Decay-Ramsey, `R(k,k) <= 3.115^k`). |
| `search_web` (`7` queries) | Slany parity/`open:geven`/`c is even`, `paw`/`K_{3,3}`/`P_3`/`P_4` counterexample, `cs/9911004`/`TR99-047`, Harary–Slany–Verbitsky, `Draw Thresholds`, `Oijid`, `Wang–Mao` | `7/7` OK | `0` prior counterexamples or settlements of `open:geven` (`Draw Thresholds` = empirical Monte Carlo simulations). |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `2025:1, 2026:1` on `CG 2001` are accounted for by Oijid CIAC 2025 & Wang et al. *Acta Inf.* 2026, both `.src`-scanned above!).
2. **`Semantic Scholar`:** `5/5` HTTP `429` during `watch-3` pass (retry at Gate 3 if desired; G1 `scout-2` already retrieved `14/7/13` citers + 8 `.src` scans).
3. **Paywalled full texts:** `TCS 2002`, `CG 2001`, *More Games of No Chance* (2002/2011), and non-arXiv `Draw Thresholds in Ramsey Two-Player Games` (`CorpusId:281516070`).
4. **`DBLP` Anubis PoW** (not bypassed).

---

## 5. Verdict

**`PASS` (Gate 2).** Primary `dbai-tr-99-34.tex` verified verbatim; closed G1's `OA` single-work gap (`4/4 200`) and `.src`-scanned both 2025–2026 `CG 2001` citers (`2411.10093`, `2303.04152`); `OCv2`, `CR`, `DC`, `ZN`, `HAL`, `HX`, `Palomar (rev=3866)`, `FS`, `GH (12/12)`, `arXiv`, `grep`, `IIS` (IDs + surnames), and `search_web (7/7)` confirm **zero** prior settlements of `open:geven`.

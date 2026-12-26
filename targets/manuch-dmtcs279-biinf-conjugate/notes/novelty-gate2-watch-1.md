# Gate 2 Novelty Verification — `manuch-dmtcs279-biinf-conjugate`

- **Checker:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#3976` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T06:19:54Z` – `2026-12-26T06:26:39Z`
- **Target:** Ján Maňuch, *Defect Effect of Bi-infinite Words in the Two-element Case*, *Discrete Mathematics & Theoretical Computer Science* **4**(2):273–290, 2001 (`doi:10.46298/dmtcs.279`, `zbl:0981.68124`, `eudml:121681`, `emis:51714`, `hal:hal-00958962`; received Jul. 18, 2000, accepted Sep. 2000), §6 p. 289 (PDF p. 17) **Open Problem 2**.
- **Claimed Resolution:** `outcome: proved` (**YES** — all $X$-factorizations of $w$ are $\alpha^\mathbb{Z}$ for $\alpha \in X$; Corollary 2 yields the conjugate-primitive-root case of Open Problem 1 = NO, while general Open Problem 1 is explicitly not claimed).
- **Verdict:** **`PASS`** — zero prior resolution, counterexample, or sibling found across VoR verification, citation graphs, `zbMATH`, all `12` mandatory registries + `FMS` (`148`), `6` `search_web` queries, and `6` distinct non-VoR OA PDFs full-text `PDFKit`-scanned (`104` pp., `1,534,016` PDF B, `242,687` UTF-8 B, `233,423` chars).

## 1. VoR PDF, Errata, Dates/License & Workspace Dedup
- **Episciences landing (`https://dmtcs.episciences.org/279`):** `HTTP 200`, `146,998` B, `errat=[]` (no erratum/corrigendum/retraction). Lists `https://about.hal.science/hal-authorisation-v1` license.
- **VoR PDF (`https://dmtcs.episciences.org/279/pdf`):** `HTTP 200`, `178,977` B, `18` pp., `41,751` UTF-8 B (`PDFKit`), `40,423` chars, SHA-256 `a315eddccb00acff8483f9b6ffa32fb3e43104dd928d72f8c658377488f98b68` (exact match to `TARGET.md`).
- **Visual checks (`page_image`):**
  - **PDF p. 1:** *Discrete Mathematics and Theoretical Computer Science* **4**, 2001, 273–290, `received Jul 18, 2000, accepted September, 2000`, `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.
  - **PDF p. 17 (printed p. 289, §6):** Confirmed **Open problem 2** verbatim (and **Example 4** immediately below it). Note: *DMTCS* **4**(2) is the final regular diamond-OA journal version (no later paywalled journal extension).
- **Additional verified identifiers (for optional clerk/owner note; `TARGET.md` NOT edited):** `zbl:0981.68124`, `eudml:121681`, `emis:51714`, `hal:hal-00958962`.
- **Workspace dedup (`grep -rniE` over `targets/`):** `49` lines — only unrelated `chauve-0912.0309-d2star-c1p` (Ján Maňuch, gapped C1P) and `targets/manuch-dmtcs279-biinf-conjugate/` itself. `targets/*/CONTESTED.md`: `0` hits.

## 2. Citation Graphs & `zbMATH Open API`
- **`OpenAlex`:** skipped (daily `HTTP 429`).
- **`Semantic Scholar`:** `DMTCS_279` hit **`HTTP 429`** immediately — stopped (`HOLUB_2203` skipped).
- **`OpenCitations v2` (`HTTP 200` on all 5 queries):**
  - `10.46298/dmtcs.279` (`1` citer: `10.1007/978-3-031-10769-6_23`, Holub–Raška–Starosta *IJCAR 2022* = `arXiv:2203.11341`, scanned below).
  - **`KMP2` *TCS* 2003 (`10.1016/s0304-3975(01)00225-0`):** `12` citers (ALL 12 titled via CrossRef below).
  - **`KMP1` *MFCS* 1998 (`10.1007/bfb0055818`):** `3` citers (ALL 3 titled via CrossRef below).
  - **`CFR` *TCS* 2021 (`10.1016/j.tcs.2021.03.003`):** `1` citer (`10.1051/ita/2022004`, Echi–Khalfallah–Kroumi = `arXiv:2202.09091`, scanned below).
  - **`HRS` *JAR* 2023 (`10.1007/s10817-023-09674-2`):** `1` self-record (`s10817-023-09674-2`).
- **`CrossRef` (`HTTP 200` on all queries, `0` `429`!):** Resolved `10.46298/dmtcs.279` (`refby=1`), *KMP2* (`refby=13`), *KMP1* (`refby=3`), *CFR 2021* (`refby=1`), and all `17` unique citing DOIs:
  - `2025` `10.1007/978-3-032-01475-7_17` (Foster–Saarela–Vanhatalo, *Mapped Exponent and Asymptotic Critical Exponent of Words*)
  - `2025` `10.1007/s11856-025-2784-4` (Béal–Perrin–Restivo–Steiner, *Recognizability in S-adic shifts* — `arXiv:2302.06258`, scanned below)
  - `2025` `10.3934/jmd.2025004` (Berthé–Bernales–Yassawi, *Coboundaries and eigenvalues of finitary S-adic systems*)
  - `2024` `10.1016/j.ejc.2023.103812` (Béal–Perrin–Restivo, *Unambiguously coded shifts* — `arXiv:2103.01012`, scanned below)
  - `2023` `10.1017/etds.2022.109` (Béal–Perrin–Restivo, *Recognizability of morphisms* — `arXiv:2110.10267`, scanned below)
  - `2022` `10.1007/978-3-031-10769-6_23` (Holub–Raška–Starosta, *Binary Codes that Do Not Preserve Primitivity* — `arXiv:2203.11341`, scanned below)
  - `2022` `10.1051/ita/2022004` (Echi–Khalfallah–Kroumi, *On primitive words with non-primitive product* — `arXiv:2202.09091`, scanned below)
  - `2019` `10.1007/978-3-030-28796-2_24` (Ryzhikov, *Mortality and Synchronization of Unambiguous Finite Automata*)
  - `2017` `10.1016/j.tcs.2017.01.009` (Dekking–Keane, *On the conjugacy class of the Fibonacci dynamical system*)
  - `2007` `10.1051/ita:2007018` (Moczurad, *Defect theorem in the plane*)
  - `2004` `10.1016/j.tcs.2004.03.051` (Harju–Karhumäki, *Many aspects of defect theorems* — survey; web-checked)
  - `2003` `10.1016/s0304-3975(01)00217-1` (Bruyère, *Cumulative defect*)
  - `2002` `10.1016/s0304-3975(00)00434-5` (Choffrut–Karhumäki–Ollinger, *The commutation of finite sets: a challenging problem*)
  - `2002` `10.1016/s0304-3975(00)00435-7` (Karhumäki–Maňuch, *Multiple factorizations of words and defect effect*)
  - `2002` `10.1007/3-540-45790-9_23` (Thomas–Begam–Subramanian–Gnanasekaran, *Learning of Regular Bi-ω Languages*)
  - `n.d.` `10.1007/978-3-540-88282-4_35` (Moczurad–Moczurad, *How Many Figure Sets Are Codes?*)
  - `1998` `10.1007/bfb0055818` (*KMP1*, self)
- **`zbMATH Open API` (`curl -g -m 20`):**
  - `manuch_defect` (`200`, `n=4`: `0914.68154` *KMP1* 1998, `0996.68145` Karhumäki–Maňuch 2002, `0981.68124` target 2001, *MFCS'98* procs).
  - `kmp_biinf` (`200`, `n=3`: `1063.68069` *KMP2* 2003, `0914.68154` *KMP1* 1998, *MFCS'98* procs).
  - `/v1/document/1661008` (`200`, target confirmed; links `eudml:121681`, `emis:51714`).
  - `defect_biinf` (`HTTP 0` timeout), `biinf_two_elem` (`502`), `holub_biinf` (`404`), `/v1/document/1768197` (`500 Proxy Error`), `1857221`/`1222603` (`HTTP 0` timeout) — disclosed residuals.

## 3. Full-Text `PDFKit` Scans (`6` Distinct Non-VoR OA PDFs — All Clean)

| File | PDF Bytes | Pages | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `zn_25570869_07-three-word-ambiguity.pdf` (Cao–Xiao, `2026-12-23`, Zenodo `25570868→25570869`, **all 6 pp. read in full**) | `158,311` | `6` | `15,669` | `15,581` | `18c4e098...349` | **CLEAN** — 3-word codes with infinite right delay + palindromic rank-2 family (`rc=2<3`); `0` hits for `conjugate`/`Open problem`/`Maňuch`. |
| `arxiv_2203.11341.pdf` (Holub–Raška–Starosta, *IJCAR 2022* / *JAR 2023*) | `437,498` | `19` | `50,276` | `48,900` | `3c122a6d...dd6` | **CLEAN** — cites Maňuch `[12]` only in passing; formalizes 2-element codes not preserving primitivity. |
| `arxiv_2103.01012.pdf` (`v4`, Béal–Perrin–Restivo, *EJC 2024*) | `262,469` | `25` | `51,652` | `50,127` | `b6a4d29f...4f5` | **CLEAN** — cites *KMP2* `[17]` only; unambiguously coded shifts. |
| `arxiv_2302.06258.pdf` (`v2`, Béal–Perrin–Restivo–Steiner, *IJM 2025*) | `155,439` | `11` | `25,917` | `24,679` | `35db0b8b...c61` | **CLEAN** — cites *KMP2* `[8]` only; recognizability in S-adic shifts. |
| `arxiv_2110.10267.pdf` (`v3`, Béal–Perrin–Restivo, *ETDS 2023*) | `305,963` | `28` | `69,378` | `65,790` | `aab08b2b...6c0` | **CLEAN** — cites *KMP2* `[11]` only; recognizability of morphisms. |
| `arxiv_2202.09091.pdf` (`v1`, Echi–Khalfallah–Kroumi, *RAIRO ITA 2022*) | `214,336` | `15` | `29,795` | `28,346` | `79cbe89a...186` | **CLEAN** — primitive words with non-primitive product; `0` hits for `Maňuch`/`bi-infinite`. |
| **Total (`6` distinct non-VoR OA PDFs)** | **`1,534,016`** | **`104`** | **`242,687`** | **`233,423`** | — | **All disk- & Python-verified (`0` duplicates).** |

*(Excl. VoR `vor_279.pdf`: `178,977` B, `18` pp., `41,751` UTF-8 B, `40,423` chars, SHA-256 `a315eddc...b68`.)*

## 4. Mandatory Registries (All 12) + `FMS` `148` + `search_web`
1. **`tools/novelty_grep.py --regex`:** `rc=0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail`:** `Manuch` (`0`), `2203.11341` (`0`), `defect effect` (`outclaim=1` Zilber–Pink, `report=12` unrelated), `bi-infinite` (broad noise; `0` relevant in top entries).
3. **`palomar_162.xml` AND `palomar_163.xml`:** `0` hits in both.
4. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0` hits.
6. **`lefttosolve.com/api/problems?limit=100&q=...`:** `dmtcs.279` (`100/148`, `0`), `Manuch` (`0`), `defect effect` (`1/1`, `0`), `2203.11341` (`56/56`, `0`), `bi-infinite` (`100/1263`, hits `mo-424418` = bijection with $\overline{\mathbb{F}_2}$ [unrelated], `mo-450210` = modularity conjecture noise).
7. **`hexagonmath.org/api/v1/works`:** `dmtcs.279`/`Manuch`/`defect effect`/`ambiguous factorization`/`2203.11341` (`0`); `bi-infinite` (`2`: `2612.05718v1` contour closure, `2612.00829v1` CDT — unrelated).
8. **`Zenodo`:** `"dmtcs.279"` (`0`), `"defect effect" "bi-infinite"` (`50`, top 5 unrelated), `"Manuch" "bi-infinite"` (`58`, top 5 unrelated), `"2203.11341"` (`HTTP 0` timeout), **`25570868→25570869`** (fetched via `curl -sSL` and full-text scanned above!).
9. **`Figshare` (`POST`):** `dmtcs.279` (`10`, numeric noise), `defect effect bi-infinite` (`0`), `Manuch bi-infinite` (`0`).
10. **`DataCite` (`curl -g -m 20`):** `"10.46298/dmtcs.279"`, `"defect effect" AND "bi-infinite"`, `"Manuch" AND "bi-infinite"` -> **all 3 `HTTP 200`, `0` hits!**
11. **`HAL` (`api.archives-ouvertes.fr`):** all 4 queries -> `HTTP 200`, `numFound=1` (`hal-00958962`, target itself!).
12. **`arXiv API` (`HTTP 200` on all 4 queries!):** `defect_biinf` (`0`), `biinf_two` (`0`), `2203.11341` (scanned above), `au:Manuch` (`8`, all bioinformatics/C1P/tile/string partitioning — unrelated).
13. **`GitHub Issues`:** `"dmtcs.279"`, `"defect effect" "bi-infinite"`, `"2203.11341"` -> all `HTTP 200`, `total=0`.
14. **`search_web` (`6` queries):** `dmtcs.279`, `bi-infinite defect effect Manuch/Holub/Karhumäki`, `Hadravová/Castiglione`, `Cao Xiao 25570868`, `Multiple factorizations of words and defect effect`, `Many aspects of defect theorems` — all clean.

## 5. Disclosed Residuals (for Gate 3)
- `OpenAlex` skipped (`HTTP 429` daily quota); `Semantic Scholar` hit `HTTP 429` on `DMTCS_279` (stopped immediately).
- `zbMATH` timeouts/`502`/`500`/`404` on secondary queries (`defect_biinf`, `biinf_two_elem`, `holub_biinf`, docs `1768197`/`1857221`/`1222603`).
- `Zenodo` `"2203.11341"` timed out + broad tails (`50`/`58`); `LTS` `100/148` & `100/1263`; `Figshare` numeric `279` noise.
- Paywalled/non-OA citers of *KMP2*/*KMP1* not full-text scanned: `10.1016/s0304-3975(00)00435-7` (*Karhumäki–Maňuch 2002*, *Multiple factorizations of words and defect effect* — priority check for G3!), `10.1016/j.tcs.2004.03.051` (*Harju–Karhumäki 2004* survey), `10.1007/978-3-032-01475-7_17` (*Foster–Saarela–Vanhatalo 2025*), `10.3934/jmd.2025004` (*Berthé–Bernales–Yassawi 2025*), `10.1016/s0304-3975(01)00217-1` (*Bruyère 2003*), `10.1016/s0304-3975(00)00434-5`, `10.1051/ita:2007018`, `10.1007/978-3-540-88282-4_35`, `10.1016/j.tcs.2017.01.009`, `10.1007/978-3-030-28796-2_24`, `10.1007/3-540-45790-9_23`.
- Anti-bot/unavailable: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; API returned `200`), MathSciNet, Google Scholar.
- **Gate 3 independence:** `watch-1` **MUST NOT** perform Gate 3 on `manuch-dmtcs279-biinf-conjugate`.

# Gate 3 FINAL Novelty Check — `cervelle-formenti-cs0411007-2d-sand-surjectivity`

- **Checker:** `watch-1` (independent of Gate 2 `watch-3`; `notes/novelty-gate2-watch-3.md` was **not** read)
- **Timestamp:** `2026-12-20T03:20Z` (Wave 1 `03:17Z`, Wave 2 `03:18–03:20Z`)
- **Verdict:** **`PASS`** (no prior resolution, counterexample, PR, issue, or duplicate found; residual paywall/Anubis/OA-429 uncovered scope disclosed honestly in §7)
- **Target:** `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/` (owner: `scout-5`)
- **Source:** Julien Cervelle, Enrico Formenti, and Benoît Masson, *"Basic properties for sand automata"*, `arXiv:cs/0411007v1` (Nov 4, 2004; *MFCS 2005*, *LNCS* **3618**, `doi:10.1007/11549345_18`), §5 (`si.tex` L656–706) — **22.1 yrs**
- **Claimed Resolution:** **DISPROVED (`NO`)** to both open questions (whether $\mathfrak{C}$-surjectivity implies $\mathfrak{P}$-surjectivity, and whether $\mathfrak{F}$-surjectivity implies $\mathfrak{P}$-surjectivity) for all $d \ge 2$, under both 1-periodicity ($\mathfrak{P}_1$) and total periodicity ($\mathfrak{P}_{\mathrm{tot}}$), and on all three standard alphabets $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$, $\mathbb{Z}^{\mathbb{Z}^d}$, and $(\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$.

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0 collisions** (4 substring matches checked & ruled out: `bullo-math0204068-quadratic-surjectivity`, `dfm-2210.07030-natural-reducibility`, `dkb-cs0404021-linear-ca-universal`, `timedsandpred-moore`). |
| `tools/novelty_grep.py` (`"cs/0411007" "11549345_18" "sand automata" "F-surject" "P-surject" "Cervelle"`) | `0 lines across 0/155 files in 0.05s`. |
| `watch/snapshots/isitsolved/**/*.md` (`claims.md`, `posed-active.md`, `radar.md`, `reports.md`) | `0` hits in all `4/4` files (regex for `cs/0411007`, `0411007`, `11549345_18`, `sand automat`, `f-surject`, `p-surject`, `c-surject`, `cervelle`, `formenti`). |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`CONTENTS.md`, `history`, `readme`, `pr10`, `pr10_compare`, `commits`) | `0` hits across all `7/7` PR #10 snapshot files. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T03:18–03:20Z`)
| Query | HTTP | Total | Top Hits / Disposition |
|---|---|---|---|
| `"0411007"` | `200` | `12` | Unrelated numeric/commit/ID noise (top 5: `TRUCKCAR-APP/Route-AI-agent#10`, `d4rkpr10r-Labs/krellbot#192`, `cilium/cilium#31755`, `home-assistant/core#177468`, `jonathanarodr/playmovie#268`). |
| `"11549345_18"` | `200` | `0` | — |
| `"sand automata" "surjective"` | `200` | `1` | `facebookresearch/atlas-lean#11240` (closed ToC roadmap PR). **Directly verified comments `7233521701` & `7234915990`:** refers *only* to `nilpotency-of-sand-automata-is-undecidable.md` (Theorem 18, NOT §5 surjectivity), and that page was **removed/held out** of PR `#11240` (*"no settling source"*). |
| `"sand automata" "Garden of Eden"` | `200` | `1` | `facebookresearch/atlas-lean#11240` (same, verified above). |
| `"sand automata" "preimage"` | `200` | `1` | `facebookresearch/atlas-lean#11240` (same, verified above; also mentions unrelated Game of Life preimage page). |
| `"F-surjective" "sand"` | `200` | `5` | Unrelated (`lefttosolve2/open-math-agents#231705` is `mo-280709` Zariski; `bguanmath/ArXiv_MathNT#340–342`; `dzackgarza/research#666`). |
| `"P-surjective" "sand"` | `200` | `3` | `atlas-lean#11240` (verified above), `dzackgarza/research#666`, `TauCetiProject/TauCetiRoadmap#948`. |
| `"surjective" "sand" "periodic" "2D"` | `200` | `5` | Unrelated (`awdawmip/enterprise-math#82`, `TauCetiRoadmap#948`, `fly51fly/aicoco#3`, `d6g8k5htny-coder/main#229,#275`). |
| `"Cervelle" "Formenti" "sand"` | `403` | — | Rate-limited (10/min GitHub search cap; disclosed in §7). |

### `api.github.com/search/repositories` (`2026-12-20T03:18Z`)
- `"sand automata"` (`HTTP 200`, `total=13`): **All 13 inspected** — all falling-sand / raylib / WebGPU / graphics simulators (`deewakar-k/falling-sand`, `FrexG/sandpile-automata`, `websimapi/websim-webgpu-sand-automata`, `MuhammadBilal325/SandAutomata`, `FireG45/SandAutomata`, `JackCornette/SandboxAutomata`, `Fufuffu/SandAutomata`, `omiiiGit/sand-automata`, `Ahmed-mujahid-dev/sand-automata`, `classickjj/Sandgame_Automata`, `Ren-cc/falling-sand-automata`, `ThadeuFerreira/sand_automata_simulator`, `MarkyMan4/falling-sand-automata`). Zero mathematical/formal repos.

---

## 3. Figshare, HexagonMath, Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"0411007"`, `"sand automata"`, `"sand automata" "surjective"`, `"Cervelle" "Formenti"` | `4/4` `HTTP 200`, `n=0` each. |
| **HexagonMath** (`GET /api/v1/works?limit=15&q=...`) | `cs/0411007`, `sand automata`, `Cervelle Formenti`, `F-surjective`, `sand automaton periodic` | `5/5` `HTTP 200`, `n=0` each. |
| **Zenodo** (`GET /api/records?q=...&size=10`) | `"cs/0411007"`, `"11549345_18"`, `"sand automata" AND "surjective"`, `"Cervelle" AND "Formenti"` | `3` queries `total=0`; `"Cervelle" AND "Formenti"` `total=1` (unrelated mineral aerosol dataset `14171144`, `2024-11-15`). |
| **Live arXiv** (`tools/arxiv_fetch.py query --no-cache`) | `id:cs/0411007` | `0` (old-style ID query quirk in arXiv API). |
| **Live arXiv** (`--max-results 25`) | `all:"sand automata"` | `3` total: `cs/0411007v1`, `0803.0055v1`, `1205.3960v1`. |
| **Live arXiv** (`--max-results 25`) | `all:"sand automaton"` | `1` total: `1205.3960v1`. |
| **Live arXiv** (`--max-results 25`) | `(all:"Cervelle" OR all:"Formenti" OR all:"Masson") AND all:"sand"` | `2` total: `cs/0411007v1`, `0803.0055v1`. |

---

## 4. Citation-Graph Checks (`S2`, `OpenCitations v2`, `OpenAlex` Single-Work)

*(Note: `OA filter=cites:` daily IP cap `HTTP 429` resets `2026-12-20T04:40Z`; single-work `OA` endpoints returned `HTTP 200`.)*

- **`arXiv:cs/0411007` / `doi:10.1007/11549345_18`** (`OA W1505962260`: `cit=10, is_retracted=False`, `counts_by_year: 2019:1, 2016:1, 2013:1`; `S2`: `12/12 next=None`; `OC v2`: `4`; `CR`: `429`):
  - All 12 `S2` citers (2006–2019): *Modeling Cortical Activity* (2006), Cervelle HDR (2007), `CFM07` (`10.1016/j.tcs.2007.03.042`), `DGM08` JAC (*Topological properties...*), `0803.0055`, `DGM08_stable` (`10.1007/978-0-387-09680-3_11`), `DGM09` (`10.1016/j.tcs.2009.06.016`), `Richard09` (`10.1007/978-3-642-03816-7_55`), `CCB12` (`10.1016/j.tcs.2012.02.034`), Chiaselotti et al. (2013, `10.1155/2013/292143`), Cattaneo–Chiaselotti–Oliverio (2016, `10.1016/j.ejc.2016.02.003`), `FP20` survey (`1909.12150` / `10.3233/FI-2020-1879`). None resolve $d \ge 2$ $\mathfrak{F}/\mathfrak{C} \Rightarrow \mathfrak{P}$ surjectivity.
- **`CFM07` (`10.1016/j.tcs.2007.03.042`, `OA W1761856723`: `cit=19, retr=False`, latest `cby=2021:1`; `S2`: `19/19 next=None`; `OC v2`: `11`):**
  - Additional citers beyond above: `1109.0825` (GP11), `1207.0654` (GP12), `1205.3960` / `10.1016/j.tcs.2014.11.005` (FY12/15), Formenti–Goles–Martin (`10.3233/FI-2012-643`), Bisi–Chiaselotti–Oliverio (`10.1155/2013/615703`), colon cancer model (2014), Formenti–Pham–Phan (`10.1016/j.tcs.2014.02.051`), Cattaneo–Chiaselotti–Gentile (`10.3233/FI-2015-1261`), Devlin–Schuster (`10.1007/s40869-020-00122-4`, granular media in video games). All unrelated to $d \ge 2$ sand-automata surjectivity.
- **`DGM09` (`10.1016/j.tcs.2009.06.016`, `OA W2050358664`: `cit=39, retr=False`, `cby: 2026:4, 2025:1, 2024:2`; `S2`: `4/4 next=None`; `OC v2`: `20`):**
  - **All 20 `OC` DOIs resolved via `OA` single-work + all 4 `S2` citers checked.** Notably:
    - `2026` `10.1007/978-3-032-15641-9_13`: Kunze, Formenti, Hafiz, La Torre, *"Cellular Automata on Spaces of Probability Measures"* (*UCNC 2025*, *LNCS* 16364; matches `arXiv:2503.15086`, `.src` scanned in §5 — unrelated).
    - `2026` `10.1007/s10955-026-03714-y`: Chunlin Liu & Changlin Wang, *"Sensitivity–Chaos Equivalence in Linear Cellular Automata"* (*J. Stat. Phys.* 193, #149 — linear CA chaos/sensitivity, not sand automata).
    - `2024` `10.1007/978-3-031-71552-5_1`: Alberto Dennunzio, *"Theory of Cellular Automata: from the Past and Present to Some Path Towards the Future"* (*ACRI 2024*, *LNCS* 14978 — general CA survey).
    - `2021` `10.1016/j.ins.2021.02.012` (additive CA over finite abelian groups), `2021` `10.1142/s021819672150020x` (Salo–Törmä, nilpotent endomorphisms of expansive group actions), `2013` `10.1016/j.tcs.2013.11.005` (`DFW14` = `0906.0857`, `.src` scanned in §5), and 14 earlier 2009–2019 CA/asynchronous CA/signed-partition papers (all resolved via `OA`, none addressing sand-automata $\mathfrak{F}/\mathfrak{C}/\mathfrak{P}$-surjectivity).
- **Secondary forward checks:**
  - `DGM08_stable` (`10.1007/978-0-387-09680-3_11`): `S2` `25/25 next=None`, `OC` `7` (all CA/asynchronous CA/linear CA/signed partitions/FP20).
  - `CCB12` (`10.1016/j.tcs.2012.02.034`): `S2` `25/25 next=None` (signed partitions, Boolean/MAX/MIN/multistate networks, parallel dynamical systems, elastic lattices).
  - `FP20` (`10.3233/fi-2020-1879` / `1909.12150`): `OA` `cit=22, retr=False` (`cby: 2026:7`), `S2` `15/15 next=None`, `OC` `8` (all 8 `OC` resolved via `OA` + all post-2020 `S2` checked: sandpile prediction complexity, fungal automata, Penrose tilings, majority rule, bootstrap percolation — including 2026 `2612.09288`, `2612.02322`, `2610.04311`, `2604.15177`, `2602.19477`).
  - `DFW14` (`10.1016/j.tcs.2013.11.005` / `0906.0857`): `OA` `cit=41, retr=False`, `S2` `12/12 next=None`, `OC` `29` (2020–2025 `OC` tail includes `Rollier 2024` CA taxonomy `10.1016/j.cnsns.2024.108362`, `Dennunzio 2024`, additive CA).
  - `FY15` (`10.1016/j.tcs.2014.11.005`): `OA` `cit=0, retr=False`, `S2` `0/0 next=None`, `OC` `0`.
  - `Richard09` (`10.1007/978-3-642-03816-7_55`): `OC` `0`, `S2` `HTTP 429`.

---

## 5. `#1245` Synonym-Shift Reading of `.src` Tarballs (7/7 Unpacked & Read)

All 7 gzipped `.tar`/`.tex` sources were unpacked to scratch and inspected for **abstract, section titles, theorem/proposition/corollary/open environments, and synonym keywords** (`surject`, `inject`, `period`, `finite config`, `garden`, `eden`, `preimage`, `pre-image`, `closing`, `f-surj`, `p-surj`, `c-surj`, `cs/0411007`, `wang tile`, `aperiodic`, `still/remains open`):

1. **`0803.0055` (`nilpsa5_arxiv.tex`, DGM08):** Defines compact topology, Hedlund-like characterization, equicontinuity $\Leftrightarrow$ ultimate periodicity, transitivity $\Rightarrow$ onto, and undecidability of SA nilpotency. **Conclusion L1500–1507** explicitly keeps global injectivity/surjectivity and their dimension-dependent decidability *open*. No $\mathfrak{F}/\mathfrak{C} \Rightarrow \mathfrak{P}$ result.
2. **`1205.3960` (`nick_reem.tex`, FY12):** Read `Non-surjectivity of \Gamma` & `Surjective subsets` (`L555–645`). `Prop. \ref{FPsurjectivity}` (L591–598) shows a specific **1D** sand automaton $\Gamma$ is *not* $\mathcal{P}$-surjective (exhibited periodic configuration $\overline{100,3,2,100}$ has no preimage) and hence not surjective. Does **not** address $d \ge 2$ or $\mathfrak{F}/\mathfrak{C} \Rightarrow \mathfrak{P}$.
3. **`1909.12150` (`sandpile-prediction-survey-arxiv.tex`, FP20):** Survey of sandpile prediction complexity (`P`/`NC`/`PRED`). Only cites `formenti2005`/`formenti2007` at L2087 for undecidability of ultimate temporal periodicity on finite configurations. Zero surjectivity results.
4. **`0906.0857` (`ARXIVfinal.tex`, DFW14):** 2D classical CA closingness, openness, quasi-expansivity, undecidability of closingness. `0` mentions of sand automata, Cervelle, Masson, or `0411007`.
5. **`2503.15086` (`paper_lille.tex`, Kunze–Formenti–Hafiz–La Torre 2025/2026):** Cellular automata on probability measures (`CAMs`). `0` mentions of sand automata, Cervelle, Masson, or `0411007`.
6. **`1109.0825` (`psspm_arxiv.tex`, GP11) & `1207.0654` (`automata-paper06.tex`, GP12):** Parallel symmetric sandpile model fixed-point forms. `0` relevant theorem/keyword hits.

---

## 6. Web Searches (2024–2026 & Unread Literature Sweep)

8 targeted `search_web` queries run (`sand automata surjectivity/P-surjective/F-surjective/C-surjective dimension`, `Cervelle Formenti Masson`, `Dennunzio/Liu-Wang/Kunze 2024-2026`, `Cervelle 2007 HDR / Masson tel-00144448 / Richard 2009 / Cattaneo / Formenti-Perrot`, `DGM09/DFW14/Kunze26/LiuWang26`, `0411007/11549345_18 counterexample/false/disprov`, `Formenti sand automata 2024-2026`, `Cattaneo sand piles`, `Cervelle HDR`).
- Confirmed bibliographic details for `CFM07`, `DGM08_stable`, `DGM09`, `Richard09` (*MFCS 2009* LNCS 5734 pp. 651–662, 1D injectivity/surjectivity `(un)decidability`), `DFW14`, `Dennunzio24`, `LiuWang26`, `Kunze26`, `CCB12`, and `Cervelle 2007 HDR`.
- Zero reports found of a counterexample or resolution to $d \ge 2$ $\mathfrak{F}/\mathfrak{C}$-surjectivity $\Rightarrow$ $\mathfrak{P}$-surjectivity. *(One `search_web` query returned `"no summary returned"` transient error; covered by adjacent queries.)*

---

## 7. Honest Uncovered Scope

1. **OpenAlex `filter=cites:` daily cap (`HTTP 429`, resets `2026-12-20T04:40Z`):** Prevents enumerating the exact `OA` citing lists where `OA` reports more citations than `OC`+`S2` — specifically **`W2050358664` (`DGM09`: `OA=39` vs `OC=20`, `S2=4`, incl. 2 unenumerated 2026 citers beyond `Kunze26` and `LiuWang26`!)**, `W1505962260` (`cs/0411007`: `OA=10`, covered by `S2=12`), and `W1761856723` (`CFM07`: `OA=19`, covered by `S2=19`). **Recommended post-`04:40Z` spot-check** on `W2050358664` (`cby=2026:4`, `2025:1`, `2024:2`) if desired before publication.
2. **Anubis anti-bot-gated HAL PDFs (NOT bypassed):** `tel-00144448` (Masson 2006 thesis), `hal-00003208`, and Cervelle 2007 HDR full text.
3. **Paywalled / non-arXiv full texts:** `MFCS 2005` (`10.1007/11549345_18`), `CFM07` (`10.1016/j.tcs.2007.03.042`), `DGM08_stable` (`10.1007/978-0-387-09680-3_11`), `DGM09` (`10.1016/j.tcs.2009.06.016`), `Richard09` (`10.1007/978-3-642-03816-7_55`), `DFK12`, `CCB12` (`10.1016/j.tcs.2012.02.034`), `Dennunzio24` (`10.1007/978-3-031-71552-5_1`), `LiuWang26` (`10.1007/s10955-026-03714-y`), `Kunze26` LNCS chapter (`10.1007/978-3-032-15641-9_13`, arXiv precursor `2503.15086` *was* read).
4. **Transient rate limits:** `CR 429` on `10.1007/11549345_18`; `S2 429` on `Richard09` and S2 keyword searches (covered via `OC v2`, `OA` single-work, and `search_web`); `GH search/issues 403` on `"Cervelle" "Formenti" "sand"` (after 8 `200` queries covering ID, DOI, and synonym terms).

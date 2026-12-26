# Gate 2 Independent Novelty Audit — `latte-1106.1242-xctl-dcfl-cfl`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#4073` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T07:24:03Z` – `2026-12-26T07:28:21Z`
- **Target:** Markus Latte, *Separation of Test-Free Propositional Dynamic Logics over Context-Free Languages*, *GandALF 2011*, *EPTCS* **54**:207–221 (`2011-06-07`, `doi:10.4204/EPTCS.54.15`, `arXiv:1106.1242v1`, `zbl:1457.03058`), §9 p. 220 (Question 2); also posed in precursor Roland Axelsson, Matthew Hague, Stephan Kreutzer, Martin Lange, and Markus Latte, *Extended Computation Tree Logic* (*LPAR 2010*, *LNCS* 6397:67–81, `doi:10.1007/978-3-642-16242-8_6`, `arXiv:1006.3709v1`, `zbl:1306.68098`), §4 p. 20 & §7 p. 41.
- **Claimed Resolution (`audit-2`, `#4071`):** `outcome: proved` — $\mathrm{EG}[\mathrm{CFL}] \not\le \mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}]$, hence $\mathrm{CTL}[\mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$ ($\mathrm{XCTL}[\mathrm{DCFL}] \prec \mathrm{XCTL}[\mathrm{CFL}]$) on finite proposition-free LTSs via $\mathrm{EG}^{K_0}\bot$ and trees $\mathcal{H}(n, M, K)$ vs $\mathcal{H}^-(n, M, K)$. Question 1 (binary $\mathrm{EU}$/$\mathrm{AR}$-fragment) explicitly remains open and is not claimed.
- **Verdict:** **`PASS`** — zero prior resolution, later paywalled journal extension, or sibling found across VoR verification, citation graphs of both Latte 2011 and Axelsson et al. *LPAR 2010*, `zbMATH` (incl. Latte's full 2010–2021 author bibliography), all `12` mandatory registries + `FMS` (`148`), `5` `search_web` queries, and `5` distinct non-VoR OA PDFs full-text `PDFKit`-scanned (`145` pp., `2,344,936` PDF B, `415,034` UTF-8 B, `399,739` chars).

## 1. VoR Verification, Precursor Check & Workspace Dedup
- **EPTCS landing (`https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?GandALF2011.15`):** `HTTP 200`, `3,193` B, `errat=[]`.
- **`arXiv:1106.1242v1` abs:** `HTTP 200`, `40,813` B, `journal-ref: None`, `licenses/nonexclusive-distrib/1.0/`.
- **VoR PDF (`https://arxiv.org/pdf/1106.1242v1.pdf`):** `HTTP 200`, `316,743` B, `15` pp., `44,129` UTF-8 B (`PDFKit`), `42,081` chars, SHA-256 `99563b2dca34f7680c91b40281176166e4fa0163ab5194c691e58e8072d69a87` (exact match to `audit-2` `#4071`).
- **Visual checks (`page_image`):**
  - **VoR PDF p. 1:** *Proceedings of GandALF 2011*, *EPTCS* `54, 2011, pp. 207–221, doi:10.4204/EPTCS.54.15`, `© Markus Latte`, `Creative Commons Attribution-No Derivative Works License`.
  - **VoR PDF pp. 14–15 (printed pp. 220–221, §9 *Conclusion and Further Work*):** Confirmed verbatim both questions (Q1 unary-to-binary `EU`/`AR`-fragment; Q2 going to the whole logic `CTL[DCFL]` vs `CTL[CFL]` with alternating quantifiers `EG`/`AF`) and refs `[2]` (`10.1007/978-3-642-16242-8_6`) and `[3]` (`arXiv:1006.3709`).
  - **Precursor `ax_1006.3709.pdf` p. 20:** Visually confirmed *"We expect that `CTL[DCFL] ⋦ CTL[CFL]` also holds but have no formal proof at the moment."* (and p. 41 §7 confirms open).
- **Zero later paywalled journal extension:** Confirmed via `arXiv` (`jref=None`), `zbMATH` `au:Latte Markus` (all `9` docs listed below — zero journal extension of *GandALF 2011*), and `search_web`.
- **Additional verified identifier (note only; `TARGET.md` NOT edited):** `zbl:1457.03058`.
- **Workspace dedup (`pathlib.glob` over `3,201` `targets/*/TARGET.md` + `CONTESTED.md`):** `6` `TARGET.md` hits — target itself, unrelated `axelsson-0704.3931-hfl-expr-pspace` (HFL 2007), and `4` unrelated matches on `6397` (`nordh-math0506155`, `forbes-1606.05050`, `miksa-nordstrom-1505.01358`, `proof-complexity-roabp-cancel-rank-r1`). `CONTESTED.md`: `0` hits.

## 2. Citation Graphs of BOTH Latte 2011 & Axelsson et al. *LPAR 2010* + `zbMATH`
- **`OpenAlex`:** skipped (daily `HTTP 429`).
- **`Semantic Scholar`:** `ARXIV:1106.1242` hit **`HTTP 429`** immediately (stopped; `ARXIV:1006.3709` skipped).
- **`CrossRef`:**
  - `10.4204/EPTCS.54.15`: `HTTP 200`, `yr=[[2011,6,4]]`, `refby=0`.
  - `LATTE_BIB`: `HTTP 200`, `refby=0`.
  - `AXELSSON_BIB`: `HTTP 0` timeout (mitigated via `OCv2` below).
  - `10.1017/s0960129521000475` (*Latte 2021 MSCS*, *Branching-time logics and fairness, revisited*): `HTTP 200`, `yr=[2021,10]`, `refby=1` — abstract & `zbMATH 7547345` confirm it studies Emerson–Halpern fairness inexpressiveness for `E L` ($\omega$-languages), NOT `CTL[DCFL]` vs `CTL[CFL]`.
  - `Gutsfeld` bib search: `10.1016/j.ic.2023.105087` (`2023-12`, `refby=1`, journal version of `10.1007/978-3-030-68195-1_14` / `arXiv:1910.11594`, scanned below!).
- **`OpenCitations v2`:**
  - **Latte 2011 (`10.4204/eptcs.54.15`):** `HTTP 200`, `count=0`.
  - **Axelsson et al. *LPAR 2010* (`10.1007/978-3-642-16242-8_6`):** `HTTP 200`, **`count=8`**, ALL `8/8` titled via CrossRef:
    1. `2011` `10.4204/eptcs.54.15` — Latte (target paper).
    2. `2014` `10.1007/978-3-662-44522-8_10` — Bruse, *Alternating Parity Krivine Automata*.
    3. `2013` `10.1007/978-3-642-39992-3_22` — Balbiani & Lorini, *Ockhamist Propositional Dynamic Logic*.
    4. `2021` `10.1007/978-3-030-68195-1_14` — Gutsfeld, Müller-Olm & Dielitz, *Temporal Logics with Language Parameters* (`arXiv:1910.11594`, **`PDFKit`-scanned below!**).
    5. `2021` `10.1017/s0960129521000475` — Latte, *Branching-time logics and fairness, revisited* (abstract + `zbMATH 7547345` checked).
    6. `2017` `10.1007/978-3-319-67089-8_7` — Hundeshagen & Lange, *Model Checking CTL over Restricted Classes of Automatic Structures*.
    7. `2011` `10.1007/978-3-642-22993-0_13` — Blockelet & Schmitz, *Model Checking Coverability Graphs of Vector Addition Systems*.
    8. `2018` `10.1007/s40998-018-0091-3` — Khlifi et al., *Probabilistic Reconfigurable Discrete-Event Systems*.
- **`zbMATH Open API` (`curl -g -m 20`):**
  - `latte_pdl` (`200`, `n=5`: `7317262` `zbl:1457.03058` target, `7547345` `zbl:1498.68163` Latte 2021, *GandALF 2011*/*IJCAR 2010*/*LPAR 2010* procs).
  - `xctl_axelsson` (`200`, `n=4`: `5798888` `zbl:1306.68098` Axelsson et al. 2010 + procs).
  - **`au:Latte Markus` (`200`, `n=9`):** `2010` CTL* tableaux, `2010` Extended CTL, `2010` CTL program abstractions, `2012` *Branching time? Pruning time!* (`6076922`), `2013` *Satisfiability games for branching-time logics* (`6215586` = `arXiv:1308.5165`, scanned below!), `2014` *Branching-time logics with path relativisation* (`6238121`, JCSS 80(2):375–389), `2015` *Weakly deterministic regular expressions with counters* (`6482749`), `2021` *Branching-time logics and fairness, revisited* (`7547345`).
  - `pdl_cfl` (`200`, `n=1`: `7317262` target).

## 3. Full-Text `PDFKit` Scans (`5` Distinct Non-VoR OA PDFs — All Clean)

| File | PDF Bytes | Pages | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `ax_1006.3709.pdf` (`v1`, Axelsson et al., *Extended CTL*, *LPAR 2010* full) | `514,279` | `43` | `113,817` | `108,874` | `0d16dec0...31f` | **PRECURSOR** — confirms `CTL[DCFL] ⋦ CTL[CFL]` explicitly open on p. 20 & p. 41. |
| `arxiv_1910.11594.pdf` (`v1`, Gutsfeld–Müller-Olm–Dielitz, *Temporal Logics w/ Language Parameters*) | `257,389` | `18` | `49,117` | `47,615` | `c27accb6...aba` | **CLEAN** — `CTL[DCFL]=0`, `CTL[CFL]=0`, `EG[=0`, `EF[=0`; studies `CTL*[U]`/`CTL+[U]` & `LTL[DPDA]` undecidability only. |
| `arxiv_1308.5165.pdf` (`v2`, Friedmann–Latte–Lange, *Satisfiability Games for Branching-Time Logics*) | `600,779` | `36` | `117,363` | `113,949` | `99719ca4...edd` | **CLEAN** — `CTL*`/`CTL`/`CTL+` satisfiability games only. |
| `arxiv_2108.10490.pdf` (`v1`, *Separating Expressive Power of PDL and Modal Fixpoint Logics*, 2021) | `211,137` | `17` | `56,241` | `53,986` | `1112bcc0...ec7` | **CLEAN** — standard regular PDL vs $\mu$-calculus (`Latte` hit is word `latter`). |
| `arxiv_1211.5256.pdf` (`v2`, *Model Checking Parse Trees*, 2012) | `761,352` | `31` | `78,496` | `75,315` | `054afb8a...6c5` | **CLEAN** — parse-tree model checking (`Latte` hit is word `latter`). |
| **Total (`5` distinct non-VoR OA PDFs)** | **`2,344,936`** | **`145`** | **`415,034`** | **`399,739`** | — | **All disk- & Python-verified.** |

*(Excl. VoR `vor_1106.1242.pdf`: `316,743` B, `15` pp., `44,129` UTF-8 B, `42,081` chars, SHA-256 `99563b2d...9a87`.)*

## 4. Mandatory Registries (All 12) + `FMS` `148` + `search_web`
1. **`tools/novelty_grep.py --regex`:** `rc=0`, `1` line (`oa-recheck-batchA-2026-12-21.md:1425`, listing *LPAR 2010* `W1482418374` itself).
2. **`tools/isitsolved_watch.py query --no-fail`:** `1106.1242`/`1006.3709`/`XCTL` (`0`); `Latte` (broad noise); `Extended Computation Tree Logic` (`report=2`: unrelated TRIP-Stern & Hecke eigenspace reports).
3. **`palomar_162/163/164.xml`:** `1` hit each (numeric `6397` inside `witnessVolume = 4027 * 6397 * ...` — unrelated).
4. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0` hits.
6. **`lefttosolve.com/api/problems?limit=100&q=...`:** `1106.1242` (`35/35`, `0`), `1006.3709` (`46/46`, `0`), `EPTCS.54.15` (`100/2031`, `0`), `Latte` (`100/213`, `mo-416397` unrelated modularity noise), `XCTL` (`0`), `Extended Computation Tree Logic` (`100/2203`, `0`).
7. **`hexagonmath.org/api/v1/works`:** `1106.1242`/`1006.3709`/`XCTL`/`Extended Computation Tree Logic`/`CTL DCFL` (`0`); `Latte` (`10`, word/author noise).
8. **`Zenodo`:** all `4` queries -> `HTTP 200`, `total=0`.
9. **`Figshare` (`POST`):** `1106.1242` (`10`, numeric noise), `Extended Computation Tree Logic` (`10`, unrelated temporal-logic/Rabin items), `Separation of Test-Free Propositional Dynamic Logics` (`0`).
10. **`DataCite` (`curl -g -m 20`):** `"10.4204/EPTCS.54.15"` (`1`: target `1106.1242`), `"1106.1242"` (`0`), `"1006.3709"` (`0`), `"Extended Computation Tree Logic"` (`2`: `1606.08668` *SCTL* model+proof checking + 1 other).
11. **`HAL` (`api.archives-ouvertes.fr`):** `"1106.1242"` (`0`), `"1006.3709"` (`0`), `"Markus Latte"` (`0`), `"Extended Computation Tree Logic"` (`1`: `hal-01970274`, *SCTL* 2019).
12. **`arXiv API` (`HTTP 200` on all 4 queries!):** `au:Latte` (`4`: `1907.01875`, `1308.5165v2` scanned, `1106.1242v1` target, `1006.3709v1` scanned), `ctl_cfl` (`0`), `pdl_cfl` (`5`: `2108.10490v1` scanned, `1211.5256v2` scanned, target, precursor, `0707.0562v2` pre-target), `xctl` (`1`: `1012.3704v1` pre-target PLTL timeout).
13. **`GitHub Issues`:** `"1106.1242"`, `"1006.3709"`, `"CTL[DCFL]"` -> all `HTTP 200`, `total=0`.
14. **`search_web` (`5` queries):** Latte `1106.1242`/`EPTCS.54.15`, Axelsson–Lange–Latte `1006.3709`/`XCTL`, `CTL[DCFL]` vs `CTL[CFL]`/`EG[CFL]`, Markus Latte thesis/journal, test-free PDL context-free 2011–2026 — all clean.

## 5. Disclosed Residuals (for Gate 3)
- `OpenAlex` skipped (`HTTP 429` daily quota); `Semantic Scholar` hit `HTTP 429` on `ARXIV:1106.1242` (stopped immediately).
- `CrossRef` `AXELSSON_BIB` timed out (`HTTP 0`; mitigated via `OCv2` `8/8`!). `OCv2` returned `301` redirect on `s0960129521000475` and `978-3-030-68195-1_14` (not followed via curl without `-L`).
- Unread paywalled/non-OA papers to spot-check in G3: **`Latte 2021 MSCS` (`10.1017/s0960129521000475`)** (abstract + `zbMATH 7547345` checked; no OA PDF found), **`Gutsfeld–Müller-Olm–Dielitz I&C 2023` (`10.1016/j.ic.2023.105087`)** (arXiv preprint `1910.11594` full-text scanned clean!), `Latte–Lange JCSS 2014` (`6238121`), `Latte–Lange 2012` (`6076922`), `Bruse 2014` (`978-3-662-44522-8_10`), `Balbiani–Lorini 2013` (`978-3-642-39992-3_22`), `Hundeshagen–Lange 2017` (`978-3-319-67089-8_7`), `Blockelet–Schmitz 2011` (`978-3-642-22993-0_13`), `10.48550/arxiv.1606.08668` (*SCTL*).
- `LTS`/`Figshare` pagination caps & numeric noise; `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
- **Gate 3 independence:** `watch-1` **MUST NOT** perform Gate 3 on `latte-1106.1242-xctl-dcfl-cfl`.

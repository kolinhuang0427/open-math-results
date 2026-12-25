# Gate 3 Novelty Audit — `kushik-1504.02444-shortest-homing-mem` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-25T16:09:27Z`
- **Verdict:** **`PASS`** (ready to publish; closed all `5/5` `HAL` API metadata/abstracts without bypassing bot gates, `19/19` `OCv2` hop-2 titles across `5` follow-up papers, `DC` retry, `GH` PR #11 check, and `PDFKit`-scanned `arXiv:2507.14526v3` — no prior disproof of §4 p. 77 polynomial-memory presumption found; closed-access residuals disclosed below)

## Target Checked

- **Primary source:** Natalia Kushik and Nina Yevtushenko, *"Adaptive Homing is in P"*, *EPTCS* **180** (MBT 2015), pp. 73–78, `doi:10.4204/EPTCS.180.5`, `arXiv:1504.02444v1` (still `v1`, `2015-04-09`; EPTCS TOC `2015-04-10`, author-retained copyright; zero paywalled journal extension).
- **Statement:** Section 4 (p. 77) presumption that for an adaptively homing complete observable FSM with polynomially many outputs, a shortest (minimum-height) homing test case requires polynomial memory for storage. Target claims **NO (`DISPROVED`)** ($\mathbf{S}_k$, $n_k = (5k^2+3k)/2+1$, $|I|=4, |O|=2$, exact min height $2k$, every height-$2k$ homing test case has $\ge 2^k$ states and $\ge 2^{k+1}$ transitions).

## Citation Graphs & Hop-2 Resolution

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`10.4204/EPTCS.180.5`, `HTTP 200`):** `is-referenced-by-count = 9`, `update_to = None`, `relation = []`.
- **Semantic Scholar (`HTTP 200`):**
  - `DOI:10.4204/EPTCS.180.5`: `citationCount = 9` (all 9 retrieved live; matches G2).
  - `DOI:10.1007/s11219-021-09548-z` (*SQJ* 2022, Yevtushenko–Kuliamin–Kushik, $S'$-homing/$S'$-sync): `cc = 1`, `abstract = None`.
- **OpenCitations v2 (`HTTP 200`) + OpenCitations Meta v1 (`HTTP 200`):**
  - `10.4204/EPTCS.180.5`: `n = 9` (all 9 resolved; union with `S2` = `12` distinct citers).
  - **Hop-2 `OCv2` (`19/19` resolved via `OC Meta v1`, all unrelated to disproving §4 p. 77):**
    - `10.1007/s11219-021-09548-z` (`SQJ'22`, `n=1`): `10.1093/comjnl/bxac069` (FSMs with timeouts).
    - `10.1007/978-3-030-31280-0_6` (`ICTSS'19`, `n=5`): `CDC'24` detectability, `MCU'22` timeouts, `IEEE TC'22` QBF, `SQJ'22`, `EWDTS'20`.
    - `10.1007/978-3-319-25945-1_15` (`ICTSS'15`, `n=6`): `MCU'22`, `ICSE'18` NuSMV, `EWDTS'19`, `SAC'16` distinguishing test cases, `EWDTS'20`, `ACCS'17` EFSMs.
    - `10.1007/978-3-319-67549-7_14` (`ICTSS'17`, `n=4`): `MCU'22`, `IEEE TC'22`, `RusAutoCon'22` passive testing, `EWDTS'20`.
    - `10.1109/EWDTS50664.2020.9225043` (`EWDTS'20`, `n=3`): `MAIS'20` timed guards, `EWDTS'21` partial weakly-initialized FSMs, `ACCS'21` timed guards.

## `HAL` API Metadata/Abstracts (All `5/5`, No Bot Bypass)

- **`hal-02448916`** (`2019`, `10.1007/978-3-030-31280-0_6`, *ICTSS 2019*): complexity of deriving adaptive HS/SS/DS for noninitialized FSMs.
- **`hal-01262740`** (`2015`, `10.1007/978-3-319-25945-1_15`, *ICTSS 2015*): heuristics for minimizing adaptive DS/HS (notes worst-case *height* is known to be exponential; does not address minimum-height DAG storage memory).
- **`hal-05459404`** (`2025`, `10.1007/978-3-032-05188-2_4`, *ICTSS 2025*): substituting HS for DS in white-box FSM testing.
- **`hal-04321511`** (`2023`, `10.1134/S0005117923060048`, *Automation and Remote Control*): preset homing/synchronizing sequences for observable I/O automata.
- **`hal-01678974`** (`2017`, `10.1007/978-3-319-67549-7_14`, *ICTSS 2017*): QBF encoding for preset homing sequence derivation.

## Full-Text OA PDF Scan (Swift `PDFKit`)

- **`arXiv:2507.14526v3`** (Kushik et al., `2025-10-07`, *Studying homing and synchronizing sequences for Timed Finite State Machines with output delays*): **`36` pp., `75,828` Swift chars (`79,521` B UTF-8)** — `0` hits on `1504.02444`, `EPTCS`, `adaptive homing`, `memory`, `storage`, `2^k`; single `exponential` hit refers to TFSM transformation blowup only. *(Combined with G2's `3` PDFs / `63` pp.: `4` OA PDFs / `99` pp. clean.)*

## Mandatory Registries, arXiv API, GitHub & Web Searches

- **`tools/novelty_grep.py targets/kushik-1504.02444-shortest-homing-mem`:** `0` lines across `0/707` files (`0.04s`).
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'1504.02444'`, `'EPTCS.180.5'`, `'adaptive homing'`, `'Kushik'` — all `{}`.
- **`lefttosolve.com` (`?q=`):** `'1504.02444'` (`24`), `'EPTCS.180.5'` (`2125`), `'adaptive homing'` (`48`), `'Kushik Yevtushenko'` (`0`) — all `hits=0`.
- **`hexagonmath.org` (`/api/v1/works?q=`):** `'1504.02444'`, `'adaptive homing'`, `'Kushik Yevtushenko'` — all `n=0`.
- **Zenodo API (`HTTP 200`):** `"1504.02444"`, `"10.4204/EPTCS.180.5"`, `"adaptive homing"` — all `total=0`.
- **Figshare API (`HTTP 200`):** `'Kushik Yevtushenko homing'` `0`; `'1504.02444'` & `'Adaptive Homing is in P'` each `5` unrelated noise records.
- **DataCite API (`HTTP 200`):** `"1504.02444"` `0`; `"10.4204/EPTCS.180.5"` `1` (self); retry `"adaptive homing"` `2` (`1504.02444` self + `2602.08566` RL homing).
- **GitHub API (`HTTP 200`):** exact `"1504.02444" OR "EPTCS.180.5"` `0`; broad issues `46` (inspected `ymkaddur/computer-science-problems#11`: F4 prior-art dossiers, `CSP-0003` rank-two completion, unrelated); repositories `0`.
- **arXiv API (`HTTP 200`):** `id_list=1504.02444` (still `v1`, `2015-04-09`); `q_adaptive_homing` (`3`: self, `2602.08566v2` RL, `2401.03727v1` primate kiosks); `q_kushik` (`2`: self, `2507.14526v3` scanned clean above); `q_tvardovskii` `0`; `q_gromov_homing` `0`; `q_shortest_homing` (`1`: self).
- **Web searches (`search_web`, `4` queries):** `"Adaptive Homing is in P" / 1504.02444 memory/exponential/test case`, `Kushik Yevtushenko adaptive homing shortest exponential / Tvardovskii / Gromov`, `10.1007/s11219-021-09548-z / EWDTS 9225043`, `shortest adaptive homing test case exponential state FSM` — no prior disproof of §4 p. 77 polynomial-memory presumption found.

## Disclosed Residuals

1. **`OpenAlex` not called:** active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
2. **`hal.science` bot-gated PDFs (NOT bypassed):** `hal-02448916`, `hal-01262740`, `hal-05459404`, `hal-04321511`, `hal-01678974` — all `5/5` API metadata & abstracts verified clean above.
3. **Closed IEEE/Springer/Elsevier full texts not scanned:** `EWDTS'20` (`10.1109/EWDTS50664.2020.9225043`), `SQJ'22` (`10.1007/s11219-021-09548-z`), `EWDTS'19`, `EWDTS'21`, `JLAMP'20`, `MCU'22`, `IEEE TC'22`, `MODELSWARD'16`, `CDC'24`, `RusAutoCon'22`, `SAC'16`, `ACCS'17`, `ICSE'18`, `comjnl/bxac069`.
4. **PoW / closed databases not queried:** MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC (maintenance), and unindexed manuscripts.

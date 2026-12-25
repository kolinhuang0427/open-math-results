# Independent Gate 2 Novelty Check — `pistore-vardi-jair1909-aeltl-2exptime`

- **Checker:** `watch-3` (independent of author `scout-1` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T20:59:23Z`
- **Target:** Marco Pistore and Moshe Y. Vardi, *"The Planning Spectrum — One, Two, Three, Infinity"*, *JAIR* **30** (2007), pp. 101–132 (`doi:10.1613/jair.1909`, `arXiv:1109.6346v1`, `https://www.jair.org/index.php/jair/article/view/10512`; *LICS 2003* precursor pp. 234–243), **Section 5.3 (p. 127)** (`2EXPTIME`-completeness for all 7 canonical path quantifiers $\alpha \neq E$).
- **Verdict:** **`PASS`** (no prior resolution covering all 7 canonical quantifiers $\alpha \neq E$ found; **expanded citers `6 -> 22` via `S2 ARXIV:1109.6346`** and `PDFKit`-scanned `7` OA PDFs / `111` pp. clean, flagging `arXiv:1912.11203` as a close near miss on `A`/`AE`-like fairness planning).

## 1. Local Deduplication, Landing Page & Preprint Resolution

- **`targets/` dedup:** `['pistore-vardi-jair1909-aeltl-2exptime']` (0 duplicates).
- **`Palomar` (`palomar_153.xml`):** `0` hits.
- **`JAIR 10512` HTML landing page:** `HTTP 200`, `22,386` B, `citation_date: ['2007/09/30']`, `errat: False`.
- **`arXiv:1109.6346` HTML abs page (discovered via `DataCite`/`search_web`):** `HTTP 200`, still **`v1`** (`Wed, 28 Sep 2011`, *JAIR* **30**, pp. 101–132, `doi:10.1613/jair.1909`).
- **Gate 1 non-blocking nits noted** (`notes/check-check-1.md`, `#3166`; not modified by `watch-3`): `PROOF.md:237` (`n=0` edge case in `e_col0_ok`), `:107,114` (`4|θ|+1` size convention), minor wording/canonicalization, and `verify.py:1053` pure-int `%`.

## 2. Citation Graph (Expanded `6 -> 22` via `S2 ARXIV:1109.6346`!)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`Zenodo` API:** **NOT called** (`HTTP 403` earlier in session).
- **`Crossref` (`10.1613/jair.1909`):** `HTTP 200`, `refs_in=5, update_to=None`.
- **`OpenCitations v2` (`10.1613/jair.1909`):** `HTTP 200`, **`6/6` resolved via `OC Meta v1`**: `EPTCS.346.4` (2021, scanned), `LPAR'10` (`10.1007/978-3-642-17511-4_21`, Vardi OA PDF scanned), `10.1021/ac800692c` (*Anal. Chem.* 2008 noise!), `PRIMA'15` (`10.1007/978-3-319-25524-8_14`), `ACM TIST` `10.1145/3472715` (2021), `JLC` `10.1093/logcom/exu052` (2014 = journal version of `LPAR'10`).
- **`Semantic Scholar` (`DOI:10.1613/jair.1909` `404`; `ARXIV:1109.6346` `HTTP 200`, `22/22` citers):**
  - Scanned OA PDFs for #1 (`arXiv:2109.08316` = `EPTCS.346.4`), #2 (`arXiv:1912.11203`, **near miss!**), #6 (`ICAPS'13` Domshlak), #9 (`vardi_lpar10.pdf` = `LPAR'10`/`JLC'14`), #10 (`arXiv:1001.4427`), #17 (`LIPIcs.CSL.2012.305`) + `arXiv:2211.14913` (Artale+ AAAI'23).
  - Unscanned non-OA / closed / pre-2007 items: #3 `SETTA'16` (XML schema), #4 `PRIMA'15` (multi-agent path planning), #5/#21 *Bull. EATCS* Concurrency Column, #7 `JACM'12` (Völzer–Varacca fairness), #8 `Mercorio'12` thesis, #11/#22 `LICS'06` (predates JAIR), #12 `LICS'06` Kupferman–Vardi (predates JAIR), #13 `STACS'04` & #14 `LPAR'03` & #20 `Walukiewicz'05` (predate JAIR), #15 `Wright'19` thesis, **#16 `D'Ippolito–Rodríguez–Sardiña 2018`** (*Fully Observable Non-deterministic Planning as Assumption-Based Reactive Synthesis*, check in G3!), #18 `Mogavero'10` thesis, #19 `Grädel'08`.

## 3. Independent Full-Text OA PDF Scans (`PDFKit`)

Combined: **`7` OA PDFs, `111` pages, `447,503` UTF-8 bytes / `433,991` chars** (local `pdf2txt`):

1. **`arXiv:1912.11203` (Aminof–De Giacomo–Rubin, *ICAPS 2020*, *"Stochastic Fairness and Language-Theoretic Fairness in Planning on Nondeterministic Domains"*):** `10` pp., `227,021` B PDF, `54,653` B UTF-8 / `53,616` chars — **NEAR MISS (inspected §6 pp. 7–8 verbatim):** Theorem 6 proves `2EXPTIME`-hardness of `LTL`/`LTLf` planning under **no-fairness**, **stochastic fairness**, and **state-action fairness** (fixed domain, `AEXPSPACE` ATM reduction). Explicitly distinguishes Pistore–Vardi `AE` from state-action fairness and gives **`0`** results for `EA`, `AEA`, `EAE`, `(AE)^ω`, or `(EA)^ω` (and its sink-termination `LTLf` formula $\Phi = \Phi_{\mathrm{Env}} \supset \Phi_{\mathrm{Ag}}$ does not reduce to `EA`). **Clean on the 7-quantifier conjecture.**
2. **`vardi_lpar10.pdf` (Mogavero–Murano–Vardi, *LPAR'10* / *JLC'14*, *"Relentful Strategic Reasoning in ATL"*):** `22` pp., `470,955` B PDF, `81,266` B UTF-8 / `78,078` chars — `2EXPTIME`-completeness for `mpATL*` / `mCTL*` (`0` `ae-ltl`/`canonical`/`aea`/`eae`). **Clean.**
3. **`arXiv:2211.14913` (Artale–Geatti–Gigante–Mazzullo–Montanari, *AAAI 2023*):** `21` pp., `383,308` B PDF, `98,469` B UTF-8 / `94,908` chars — `0` hits on `pistore`, `ae-ltl`, `planning spectrum`, `canonical path`, `jair`, `strong cyclic`, `1109.6346`. **Clean.**
4. **`arXiv:2109.08316` (Raju–Ehlers–Topcu, *EPTCS 346.4*, 2021):** `15` pp., `240,204` B PDF, `50,917` B UTF-8 / `50,011` chars — bib cite `[20]` only (`2exptime=0`, `ae-ltl=0`, `aea|eae=0`). **Clean.**
5. **`icaps13_domshlak.pdf` (Domshlak, *ICAPS 2013*):** `9` pp., `979,908` B PDF, `49,412` B UTF-8 / `47,423` chars — background cite only (`2exptime=1` is probabilistic goal reachability). **Clean.**
6. **`arXiv:1001.4427` (Bourdier–Cirstea–Dougherty, *EPTCS 15.1*, 2010):** `19` pp., `198,513` B PDF, `62,077` B UTF-8 / `60,092` chars — `2exptime=0`, `ae-ltl=0`. **Clean.**
7. **`LIPIcs.CSL.2012.305` (Grädel–Leßenich, *CSL 2012*):** `15` pp., `373,927` B PDF, `50,709` B UTF-8 / `49,863` chars — cites *LICS'03* precursor only (`2exptime=0`, `ae-ltl=0`). **Clean.**

## 4. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `pistore\|vardi\|ltl\|planning\|2exptime\|safety\|quantifier\|1909` | `HTTP 200`, `540` URLs, `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `10.1613/jair.1909`, `Pistore Vardi`, `AE-LTL`, `The Planning Spectrum`, `2211.14913` | `0` hits on 4 queries; generic unrelated hits on `The Planning Spectrum`. |
| `lefttosolve.com` | `AE-LTL planning`, `Pistore Vardi`, `The Planning Spectrum` | `HTTP 200`; `30/3/30` unrelated (`ltl-in-ctl-decidable`, `LatinSquare`, `asser-spectrum-complement`). |
| `hexagonmath.org/api/v1/works` | same 3 queries | `HTTP 200`; `0/0/0`. |
| `Figshare` (`POST`) | `"10.1613/jair.1909"`, `"AE-LTL"`, `"The Planning Spectrum" "Pistore"`, `"canonical path quantifiers"` | `HTTP 200`; `3` unrelated 1909/fungal datasets on DOI, `0/0/0`. |
| `HAL` (`/search/`) | same 4 queries | `HTTP 200`; `0/0/0/0`. |
| `GitHub Issues` | same 4 queries | `HTTP 200`; `0`, `4` (all 4 inspected: `octree-labs`, `sf_express`, `formal-methods-book`, `LTLTutor` — unrelated), `0`, `7` (unrelated top 3). |
| `DataCite` (`/dois`) | same 4 queries | `HTTP 200`: `1` (`arXiv:1109.6346` self!), `0`, `0`; **1 timeout** on `"The Planning Spectrum" "Pistore"`. |
| `arXiv API` | `all:"AE-LTL"`, `all:"The Planning Spectrum" AND all:Pistore`, `all:"canonical path quantifier"` | `HTTP 200` (`3/3`): `0`, `1` (`1109.6346v1` self), `0`. |
| `search_web` (`4` queries) | `10.1613/jair.1909`, `AE-LTL`, `Artale Geatti Gigante 2211.14913`, `Arteche Hermo JLAMP` | All 4 OK; surfaced `arXiv:1109.6346`; `0` prior resolutions of the 7-quantifier conjecture found. |

## 5. Disclosed Residuals (for Gate 3)

- **`arXiv:1912.11203` (Aminof–De Giacomo–Rubin, *ICAPS 2020*):** close near miss (Theorem 6 `2EXPTIME`-hardness for no-fairness / stochastic fairness / state-action fairness; NOT `AE-LTL` `EA`/`AEA`/`EAE`/`(AE)^ω`/`(EA)^ω`).
- **`LICS 2003` precursor citers** (`Pistore & Vardi, LICS 2003, pp. 234–243`, cited by `CSL 2012.305`): not separately queried — **check in Gate 3**.
- **`D'Ippolito–Rodríguez–Sardiña 2018`** (*Fully Observable Non-deterministic Planning as Assumption-Based Reactive Synthesis*, S2 #16), `Mercorio 2012` thesis, `Wright 2019` thesis, `ACM TIST 2021` (`10.1145/3472715`), `PRIMA'15`, `SETTA'16`, `JACM'12` (`Völzer–Varacca`): not PDF-scanned.
- `DataCite` timed out on `"The Planning Spectrum" "Pistore"`; `OpenAlex` skipped (`429`); `Zenodo` REST API skipped (`403`); `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.

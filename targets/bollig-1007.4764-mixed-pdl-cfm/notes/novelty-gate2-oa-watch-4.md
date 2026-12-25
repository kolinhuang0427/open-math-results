# Gate 2 OpenAlex Addendum — `bollig-1007.4764-mixed-pdl-cfm`

- **Reviewer:** `watch-4` (same G2 watcher; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T05:37Z` – `2026-12-24T05:40Z`
- **Verdict:** **PASS unchanged** (major citation undercount from prior `OCv2=4` / `S2 429` **now closed**; no prior transformation or impossibility proof for mixed PDL → CFMs found; `LIPIcs.STACS.2018.17` continues to flag `FO[→, ◁, ≤] → CFM` as a major open problem).

## OpenAlex `filter=cites:` Coverage (`HTTP 200`, `hit_429=False`)
- **`W2762800372`** (`10.2168/lmcs-6(3:16)2010`, *LMCS* 2010): **`26` fetched / `27` reported** (vs. `OCv2=4` — **+22 citers closed!**).
- **`W1974771355`** (`10.1007/978-3-540-77050-3_25`, *FSTTCS* 2007 prelim): **`14` fetched / `14` reported**.
- **`W1967985135`** (`10.2168/lmcs-9(2:12)2013`, Mennicke 2013 *LMCS*): **`9` fetched / `9` reported** (vs. `OCv2=2`).
- **`W1768882467`** (`10.1007/978-3-642-32940-1_37`, Mennicke 2012 *MFCS* prelim): **`2` fetched / `2` reported**.
- All titles inspected (see `scratch/oa-g2-addendum-watch4.json`). Qualitative-reasoning PDL papers (`2009–2013`), `Smyle` (2008), `TSE` learning (2010), `LLM` agent workflows (`2605.20923`), `Logics on data words` (`2016`), `Order-2 pushdown` (`1609.06290`), `Hyper Partial Order Logic` (`FSTTCS.2018.20`), `Communicating Session Automata` (2019), and `Delayed-Choice` (2017) are unrelated by title.

## Newly Scanned OA Full Texts & HAL Abstracts
- **`arXiv:2405.11308`** (`final_LICS_version.tex`, gzipped single `.tex`, `118,283` chars; `10.1145/3661814.3662110`, *LICS* 2024): `23` hits — cites `BolligKuskeMeinecke-LMCS2010`, `Mennicke-LMCS13`, and `BolligFortinGastin-JCSS-21` in intro only; focuses on `LocPastPDL` over Mazurkiewicz traces (`0` hits for mixed PDL / zig-zag / Raz–Spieker). **CLEARED.**
- **`arXiv:1904.06942`** (*Non-Sequential Theory of Distributed Systems*, `225,997` chars `.tex`): `6` hits (defines `LCPDL`/`CPDL` + cites Lohrey–Lutz `JSL 2009`, `0` mixed-PDL→CFM or Raz–Spieker hits). **CLEARED.**
- **`arXiv:1802.08641`** (*Gossiping in Message-Passing Systems*, `81,987` chars `.tex`): `2` hits (`"Conversely"` only). **CLEARED.**
- **`LIPIcs.STACS.2018.17`** (*CFMs and Two-Variable Logic*, `189,907` chars `zlib`-cleaned PDF text): `6` hits; explicitly states *"A major open problem is whether every sentence from `FO[→, ◁, ≤]`, with arbitrarily many variables, is equivalent to some CFM."* **CLEARED.**
- **`LIPIcs.CONCUR.2022.28`** (*PDL and Asynchronous Cascade Decompositions*, `286,818` chars): `7` hits (`PastPDL` over Mazurkiewicz traces; cites `Mennicke 2013` only in bib). **CLEARED.**
- **`LIPIcs.FSTTCS.2025.52`** (`2510.03941`, *Unreliability in Practical Subclasses of Communicating Systems*, `416,388` chars): `3` hits (`"converse"` only; `rsc`/`k-mc` systems, no PDL). **CLEARED.**
- **`HAL API` abstracts checked:**
  - `tel-01242861` (Bollig 2015 HDR, *Automata and Logics for Concurrent Systems: Realizability and Verification*) — surveys pushdown/communicating/data automata; full PDF download timed out at 22s.
  - `tel-03079438` (Fortin 2020 PhD thesis, *Expressivity of FO, star-free PDL and communicating automata*) — star-free PDL / FO / CFMs.
  - `tel-01015561` (Aiswarya 2014 PhD thesis, *Verification of communicating recursive programs via split-width*) — split-width verification.
  - `tel-00926742` (2013 PhD thesis, *Scenario automata*) — MSCs / scenario automata.
  - `tel-01939514` (2016 PhD thesis, *Taming Concurrency using Representatives*) — no abstract returned on HAL API.

## Remaining Residuals (Priority for Gate 3)
- **`W2284219488` — Roy Mennicke (2015) PhD thesis** (`db-thueringen.de`, *Model Checking Concurrent Systems Using Temporal Logics*): redirected to `/rep-pow-challenge` (PoW challenge — **stopped immediately, NOT bypassed**).
- **`W2184634081` — Bollig (2015) HDR PDF** (`hdr-bollig.pdf`): timed out at 22s (abstract verified via HAL API).
- `1` OpenAlex reported citer on `LMCS'10` absent from cursor fetch (`26/27`).
- Full PDFs unread: `tel-03079438`, `tel-01015561`, `tel-00926742`, `tel-01939514`, `10.1016/j.jcss.2020.06.006` (journal version of `1804.10076v2` already read), `10.1016/j.jal.2014.05.001`, `10.1016/j.ic.2017.05.006`, `LIPIcs.FSTTCS.2014.11`, `LIPIcs.FSTTCS.2018.20`, `10.1007/978-3-319-11936-6_1`, `10.1007/978-3-642-15375-4_4`, `10.1007/978-3-642-13182-0_5`, `2605.20923`, `1609.06290`.
- `S2` previously `429` (not re-queried). `zlib` stream extraction used for PDFs (no `pypdf`/`pdftotext`).

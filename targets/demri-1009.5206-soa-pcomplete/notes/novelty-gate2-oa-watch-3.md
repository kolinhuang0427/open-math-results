# Gate 2 OpenAlex Addendum — `demri-1009.5206-soa-pcomplete` (`watch-3`)

- **Checked at:** `2026-12-24T05:40Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#859` (`OpenAlex` live `HTTP 200`, `stopped=False`, zero `429`s)
- **Verdict:** **`PASS` (unchanged — 0 prior `P`-completeness proofs for explicit simple ordinal automata; 0 `CONTESTED.md`)**

## OpenAlex Queries & Coverage

- Resolved `doi:10.2168/lmcs-6(4:9)2010` & `doi:10.48550/arXiv.1009.5206` → **`W2952266239`** (`cited_by_count=8`, `filter=cites:` **`meta=8, fetched=8`**).
- Resolved prelim *LFCS 2007* (`doi:10.1007/978-3-540-75560-9_38`, previously unexpanded G2 residual!) → **`W198954820`** (`cited_by_count=9`, `filter=cites:` **`meta=8, fetched=8`**).
- Total deduplicated unique citers across both IDs: **`16`** (all 16 titled & inspected; prior G2 had `OCv2=4`, `S2=8` on *LMCS* only).

## New OA Full-Text Scans (macOS `PDFKit` full-text extraction + regex scan)

| File | OpenAlex Work / Venue | Pages / Chars | Result |
|---|---|---|---|
| `demri_fsttcs09.pdf` | **`W3104920051` (NEW via *LFCS'07*!)** — Julien Cristau (2009), *Automata and temporal logic over arbitrary linear time* (`LIPIcs.FSTTCS.2009.2313`) | **12 pp.** / 35,363 chars | **Clean.** `3` hits (ref `[7]` to LPAR'07/LFCS'07 + unrelated `LTL` satisfiability open remark on p. 11). |
| `demri_fsttcs18.pdf` | `W2890113545` — Baelde, Lick & Schmitz (2018), *A Hypersequent Calculus with Clusters for Tense Logic over Ordinals* (`LIPIcs.FSTTCS.2018.15`) | **19 pp.** / 60,738 chars | **Clean.** `7` hits (ref `[12]` + `NP`-complete `KtL_{l.3}` + mentioning `PSPACE` on-the-fly automaton non-emptiness on p. 2). |
| `demri_csl22.pdf` | `W4281891509` — Hazard & Kuperberg (2022), *Cyclic Proofs for Transfinite Expressions* (`LIPIcs.CSL.2022.23`) | **18 pp.** / 56,093 chars | **Clean.** `2` hits (ref `[14]` only). |

- **Download blocked / HTML shells (not bypassed):** `demri_lick19` (`hal.science/hal-02165359v1/file/main.pdf` → `200 text/html 12,541B` JS shell), `demri_cristau10` (`theses.hal.science/tel-00554026/document` → `200 text/html 12,541B` JS shell).

## Other *LFCS 2007* / *LMCS 2010* Citers (title-filtered clean)

- `(2026)` `W7214180459` (`LIPIcs.MFCS.2026.19`, ten Cate–Fisman–Ohayon — VoR of `2604.22097`, checked in G2), `(2026)` `W7202212913` (`2608.08426`, Chen–Zhang, checked in G2), `(2022)` `W7151595717` (Hazard PhD thesis, `tel-03969156`), `(2022)` `W7151230042` (Chafik PhD thesis, `2022ARTO0410`, defeasible temporal logics), `(2019)` `W7148971597` (Lick PhD thesis, `tel-02276423v1`), `(2011)` `W2046306944` & `(2010)` `W1528981694` (Rabinovich, *Temporal logics over linear time domains are in PSPACE*, *I&C* / conf.), `(2010)` `W2727138007` (Reynolds, *The complexity of Decision Problems for Linear Temporal Logics*), `(2009)` `W7143282267` / `W2307015206` (Mera PhD thesis, modal memory logics), `(2010)` `W2952266239` (self).

## Remaining Disclosed Residuals (for fresh G3)

- `Cristau (2010)` thesis (`tel-00554026`, JS shell), `Lick (2019)` (`hal-02165359v1`, JS shell, & `tel-02276423v1`), `Hazard (2022)` thesis (`tel-03969156`), `Chafik (2022)` thesis (`2022ARTO0410`), `Rabinovich (2010/2011)` (`10.1016/j.ic.2011.11.002` ScienceDirect), `Reynolds (2010)` (`W2727138007`), `Mera (2009)` theses, plus original G2 items (`Marinković et al. 2014`, `Carton 2002`, `Rabinovich 2012`, `cs/0608120v2`).

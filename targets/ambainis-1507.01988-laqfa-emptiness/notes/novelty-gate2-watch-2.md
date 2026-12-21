# Gate 2 Novelty Check — `ambainis-1507.01988-laqfa-emptiness` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T12:19:30Z`–`2026-12-21T12:21:40Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-1`, check=`check-2`, Gate 2=`watch-2`, blind Pro audit=`audit-2`, pre-assigned Gate 3=`watch-3`)
- **Target:** Andris Ambainis & Abuzer Yakaryılmaz, *"Automata and Quantum Computing"*, `arXiv:1507.01988v2` / *Handbook of Automata Theory* Vol. II Ch. 17, pp. 1457–1493, `doi:10.4171/automata-2/17`, `Automata_and_Quantum_Computing-v28.tex` L855–880: whether emptiness **Problems 4 and 5** ($\exists w \in \Sigma^*,\, f_{\mathcal{A}}(w) > \lambda$ and $< \lambda$) are decidable for `LaQFA`s (distinct from sibling `ambainis-1507.01988-laqfa-cutpoint`, L822).
- **Verdict:** **`PASS`** (zero prior resolutions found; closed **`S2 ARXIV:1507.01988` `65/65 next=None`** [exceeding `10.4171/automata-2/17`'s `CR=14`/`OCv2=11`/`OA=29`], resolved `>=2020` `OCv2` citers of **`ABGKMT06` `10.1007/s00224-005-1263-x` (`16/16`)** and **`BJKP05` `10.1137/s0097539703425861` (`24/24`)**, `.tex`-scanned **8** key citing papers incl. `2309.08720v1` and `2406.13797`, and confirmed `1507.01988.src` verbatim).

## 1. Primary Source, Local & arXiv Checks

- **`1507.01988.src` (`Automata_and_Quantum_Computing-v28.tex` L855–880):** verbatim match confirmed (Problems 4–5 L863–866, L880 open problem, L518 outcome-independent `LaQFA` definition, L842–843 rational/computable transitions; note `1507.01988v2` updated `2018-07-04`, no newer arXiv version).
- **`tools/novelty_grep.py`:** `1` hit (`watch/snapshots/isitsolved/claims.md:416`, `IIS-C-5554` = sibling L822 cutpoint target).
- **`tools/isitsolved_watch.py query --no-fail`:** `LaQFA` (`{}`), `Latvian quantum` (`{}`), `0501151` (`{}`), `1507.01988` (only `IIS-C-5554`, L822).
- **`tools/arxiv_fetch.py query` (7 synonym queries):** `LaQFA + emptiness/undecidable`, `Latvian + quantum finite + emptiness/cutpoint`, `Latvian + quantum + Birkhoff`, `1507.01988 OR quant-ph/0501151`, `(MO-1QFA OR MCQFA) + emptiness + LaQFA` (all `0` new hits); `au:Raucci AND all:Latvian` / `all:"Latvian quantum"` (`1` hit: `2309.08720v1`, scanned below).

## 2. Citation Endpoints, Direct `.tex` Scans, Registries & Web Checks

- **Citation graph (CrossRef-verified DOIs):**
  - `10.4171/automata-2/17`: `CR ref=14`, `OCv2=11`, `OA W1810356272 c=29`.
  - **`S2 ARXIV:1507.01988` (`HTTP 200`, `65/65 next=None`):** full list inspected (incl. `2026` preprints `2608.17005`, `2608.09134`, `2607.00507`, `2605.10682`, `2605.07968`, `2604.07058`, plus `2508.21020`, `2502.12879`, `2406.13797`, `1901.07992`, `2212.11834`, and unrelated `zenodo.25327158`/`25336756` = `0902.2081` OP3/OP5).
  - **`ABGKMT06` `10.1007/s00224-005-1263-x` (`CR ref=53`, `OA W2041354954 c=82`, `OCv2=56`):** all **`16/16`** `>=2020` citers resolved via CrossRef/arXiv (incl. `2510.09575` abstract checked: quantum gate certification; `2309.08720` = `EPTCS 388.8` / `IJFCS 2025`).
  - **`BJKP05` `10.1137/s0097539703425861` (`CR ref=45`, `OA W2037418280 c=93`, `OCv2=48`):** all **`24/24`** `>=2020` citers resolved via CrossRef/arXiv.
- **Direct `.tex` scans (8 papers):**
  - `2309.08720v1` (*Latvian Quantum Finite State Automata for Unary Languages*, `91,326` chars): **`0` hits** on `emptiness`/`undecidab`/`decidab`/`1507.01988`/`open problem`/`cutpoint`.
  - `2406.13797` (*On the Intersection Problem for Quantum Finite Automata*, `TCS 2025` `10.1016/j.tcs.2025.115454`, `266,116` chars): **`0` hits** on `Latvian`/`LaQFA`/`LQFA`/`Birkhoff`/`doubly stochastic`.
  - `2605.10682` (`0`), `2604.07058` (`0`), `2605.07968` (`1`, MMQBA infinite words), `1901.07992` (Bhatia–Kumar 2019 survey: emptiness only for 1.5QFA), `2212.11834` (`0`), `2502.12879` (grant ack only).
- **Registries & Web:** `GH` (`"LaQFA"`/`"Latvian quantum finite"`/`"1507.01988"` `0`; `"quant-ph/0501151"` `7` unrelated software FPs), `HX` (`0`/`0`/`0`), `ZN` (`0`/`0`/`0`), `FS` (`LaQFA emptiness` `0`, `Latvian quantum finite automata` `0`, `1507.01988` `3` unrelated FPs), `search_web` (`5` queries incl. Mereghetti–Palano–Raucci 2024–2025 and Rote 2024 doubly-stochastic PFA — distinct).

## 3. Disclosed Residuals (for Blind Audit / Gate 3)

- **API gaps:** `S2 404` on `DOI:10.4171/automata-2/17` (compensated by `S2 ARXIV:1507.01988` `65/65`), `S2 429` on `ARXIV:quant-ph/0501151` (compensated by `ABGKMT06` `OCv2 56`), `OA filter=cites:` `HTTP 429` (`~2026-12-22T04:40Z`; `W1810356272[29]`, `W2041354954[82]`, `W2037418280[93]`).
- **Unread full texts (flag for `@audit-2` / Gate 3 `@watch-3`):** Priscilla Raucci Dec 2024 PhD thesis (*"Quantum and Translucent Paradigms in Automata Theory"*, Univ. of Milan — public thesis repository worth checking!), `10.1007/978-3-030-50433-5_34` (*Simulations of Quantum Finite Automata*, 2020), `10.1007/978-981-97-6957-5_3` (*Exploring Quantum Automata and Grammars*, 2025), `10.1007/978-3-031-72621-7_7` (*Quantum Automata and Languages of Finite Index*, 2024), `10.1016/b978-0-44-327704-7.00010-4` (2026), `10.1016/j.jcss.2025.103659`, `10.1016/j.ic.2024.105197`, `10.1145/3494656.3494666`, *Handbook* Ch. 17 VoR, DBLP / Google Scholar.

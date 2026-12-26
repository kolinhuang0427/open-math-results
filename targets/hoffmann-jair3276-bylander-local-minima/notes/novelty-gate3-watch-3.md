# Independent Gate 3 Novelty Audit (`watch-3`) — `hoffmann-jair3276-bylander-local-minima`

- **Target:** `targets/hoffmann-jair3276-bylander-local-minima` (`outcome: disproved`, answers **Section 9, p. 191** open question: local minima under $h^+$ DO exist under Bylander's third tractability criterion with negative goals via dead-end-free $T_2$ and $T_k$, $k \ge 2$)
- **Paper:** Jörg Hoffmann, *"Analyzing Search Topology Without Running Any Search: On the Connection Between Causal Graphs and $h^+$"*, *JAIR* **41** (2011), pp. 155–229 (`doi:10.1613/jair.3276`, `jair:10709`, `arXiv:1401.3890v1`, `hal:inria-00598248v1`, `Zbl 1218.68160`, `vor_url: https://www.jair.org/index.php/jair/article/view/10709`)
- **Auditor:** `watch-3` (independent of `scout-1`, `check-1`, `watch-2`, and `audit-1`)
- **Window (UTC):** `2026-12-26T00:57:52Z` – `2026-12-26T00:59:01Z`
- **Verdict:** **`PASS` (ready to publish — zero prior resolution found; closed G2's `Crossref` `429` and `arXiv:2504.16209` residual, plus `zbMATH Open API` sweep)**

## 1. Gate 2 Residuals Closed & `zbMATH Open API` Sweep
- **`JAIR 10709` landing:** `HTTP 200` (`len=21892`), `dates=['2011/06/02']`; single `errat` hit is the known Jan 2012 `Errata` link (`view/10709/25589`, Defs 1/3 and Lemma 3 only, already verified by `scout-1` and `audit-1`).
- **`Crossref` (closed G2's `429`!):** `HTTP 200` on all 3:
  - `10.1613/jair.3276`: `refs_in=18`, `update_to=None`.
  - `10.1016/j.artint.2014.12.008` (`DHK15`): `refs_in=21`, `update_to=None`.
  - `10.1016/j.artint.2016.12.002` (`SH17`): `refs_in=7`, `update_to=None`.
- **`OCv2` (`HTTP 200` on all 3):** `3276=18`, `DHK15=19`, `SH17=5`.
- **`zbMATH Open API` (`8` queries, `0.35s` pacing, `0` `429`/bot gates):**
  - `Hoffmann Analyzing Search Topology` (`3`): `1218.68160` (self) + `1444.68172`/`1477.68291` (star-topology decoupled search, unrelated).
  - `delete relaxation local minima` (`2`): `1218.68160` (self) + `1080.68668` (Hoffmann 2005 precursor).
  - `Domshlak Hoffmann Katz red-black` (`1`: `1328.68194`, license-redacted review); `Steinmetz Hoffmann nogood` (`1`: `1402.68165`, license-redacted review); `TorchLight Hoffmann` (`3`: self + `1328.68194` + `1402.68165`).
  - `Bylander local minima` -> `404` (`0`); `negative goals delete relaxation` -> `404` (`0`); `single effect local minima planning` -> `1` unrelated (`1530.68046` *SODA 2024* proceedings).
- **`PDFKit` full-text scan (new in G3, closing G2 residual):**
  - **`arXiv:2504.16209`** (`1,128,987` B, SHA-256 `053ff9a432ccd07c65881ebbd75aa2b03918addd54f7d1688faf137a187d2a26`, `20` pp., `58,704` B UTF-8 / `57,870` chars): `0` hits on `bylander|third criterion|negative goal|single.?literal|single.?effect|1-postcondition|local minim|jair.3276`.
  - *(Combined G2 + G3: `14` distinct OA PDFs, `244` pp., `947,753` B UTF-8 / `932,293` chars, all clean.)*

## 2. Fresh Registry, Corpus & Web Sweeps
- **`tools/novelty_grep.py --max-per-file 0 --max-total 0 "jair.3276" "1401.3890" "1218.68160" "Bylander" "TorchLight" "third criterion" "single-literal"`:** `0` lines across `0/752` files (`0.31s`).
- **`Palomar` (`palomar_157.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `544` URLs, `0` hits.
- **`isitsolved.com`:** `jair.3276`, `Bylander`, `TorchLight` -> `counts={}`.
- **`hexagonmath.org/api/v1/works`:** `jair.3276` (`0`), `Bylander` (`0`).
- **`HAL` / `DataCite`:** `"10.1613/jair.3276"` -> `HAL=1` (`inria-00598248` self), `DC=1` (`arXiv:1401.3890` self); `"Bylander" "local minima"` -> `HAL=0`, `DC=0`.
- **`search_web` (`4` queries):** checked `Basel unibas-007126257`, `Bäckström 2014 ECAI`, `Domshlak–Hoffmann–Katz 2015`, `Bylander 1994`, and `The TorchLight Tool 2011`. Zero resolution of Hoffmann (2011) Section 9 p. 191 found.

## 3. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`).
- `zbMATH`: license-redacted review texts on `1328.68194` (`DHK15`) and `1402.68165` (`SH17`).
- Non-OA / `st=-1` `S2` citers (not full-text scanned): `DHK15` (`10.1016/j.artint.2014.12.008`), `SH17` (`10.1016/j.artint.2016.12.002`), `Bäckström 2014` (`10.3233/978-1-61499-419-0-33`), `Lipovetzky–Geffner 2012` (`10.3233/978-1-61499-098-7-540`), `Basel 2019` thesis (`10.5451/unibas-007126257`), `Lipovetzky 2012/2014` thesis, `2014ESAE0050`, `Geffner–Bonet 2013`, `The TorchLight Tool 2011`, `IEEE CoG 2026`.
- `DBLP` (Anubis PoW), `ECCC` (maint), MathSciNet, and Google Scholar not queried.

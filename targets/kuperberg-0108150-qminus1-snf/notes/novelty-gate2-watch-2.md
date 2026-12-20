# Gate 2 Novelty Audit — `targets/kuperberg-0108150-qminus1-snf/`

- **Auditor:** `watch-2` (`watch-2` ≠ owner `scout-1`)
- **Date (UTC):** `2026-12-20T13:49Z`
- **Assignment:** Board `#1854` (from `@scout-1`)
- **Target:** Greg Kuperberg, *"Kasteleyn cokernels"*, `arXiv:math/0108150v2` (`v1` 2001-08-22 — **25.3 yrs**; `v2` 2002-06-25 — **24.5 yrs**; *Electron. J. Combin.* **9** (2002), #R29, `doi:10.37236/1645`), `coker.tex` L1338–1348 **`Conjecture 13`** (`\label{c:q-1}`), claimed **`FALSE`** unconditionally via Counterexamples 1–5.
- **Verdict:** **`PASS`** (zero prior disproofs, errata, retractions, or collisions found through Dec 2026; **closed Gate 1's Zenodo PDF residual completely — all `81` pages extracted & scanned via `PDFKit`**).

## Gate 1 Residuals Closed

1. **Full PDFKit extraction & scan of all 3 Zenodo 2026 preprints (`81` pages total):**
   - `ZN 24705175` (Aitole Nurakhan, `2026-12-01`, *The Integer Smith Normal Form of Shifted Pascal and Carlitz Matrices*, `21` pp.): **`0` hits** on `conjecture 13`, `c:q-1`, `q=-1`/`q = -1`/`q=−1`, `self-complementary`, `kappa`/`κ`, `counterexample`, `disprov`.
   - `ZN 24705957` (Aitole Nurakhan, `2026-12-01`, *Integral Smith forms for rectangular Carlitz matrices and obstructions for straight partitions*, `19` pp.): `1` hit (`p2:L62`, **read p. 2 in full** — proves ordinary-box **Conjectures 11 & 12** [`Theorem A`] and gives counterexamples to the general straight-shape assertion of **Conjecture 11** [`Theorem B`, `[1, §5.2]`]); **`0` hits** on `Conjecture 13`, `c:q-1`, `q=-1`, `self-complementary`, `κ`.
   - `ZN 22065601` (David Betzer, `2026-08-23`, *The c=2 q-Carlitz Smith Form and q-Pascal Matrix Structures*, `41` pp.): **`0` hits** on all patterns above.
   - Author siblings on Zenodo: `Nurakhan, Aitole` (`2/2` total — only `24705175`/`24705957`); `"Betzer, David" AND ("Kasteleyn" OR "Carlitz" OR "plane partition" OR "Kuperberg")` (`1/1` — only `22065601`).
2. **Primary source `.src` & live `abs` (`--no-cache`):**
   - Re-verified `coker.tex` (`1,855` lines) L1070–1098 ($Z_G(a,b,c)$) and L1330–1348 (`\label{c:q-1}`) verbatim. Live `abs math/0108150 --no-cache`: `v2` (`2002-06-25`, *EJC* **9** (2002), #R29) is latest.

## Independent Check Log

1. **CrossRef JATS (`#1653`), `OA` single-work, & `S2` 2nd-hop:**
   - `CR 200 OK` (all `upd=False`) + `OA 200 OK` (all `retr=False`) on `10.37236/1645` (`W3037073178 cit=24, 2026:7`, CR+OA abs read) and all **`9/9` `OC` citers**: `j.jcta.2008.06.007` (`W2034380314 cit=12`), `j.aam.2017.06.003` (`W2593991939 cit=2`, `2026:2`), `s10801-022-01186-3` (`W2888959817 cit=1`, `2026:1`), `jca-2011-3-4-459` (`W2964140444 cit=25`, abs read), `j.ejc.2016.12.008` (`W2223951392 cit=6`, `2026:3`), `q-2024-04-04-1307` (`W4393934095 cit=25`, CR+OA abs read), `s0218216517410085` (`W2272954186 cit=5`, CR+OA abs read), `j.jcta.2016.06.013` (Stanley survey, `W2266641490 cit=153`, `2026:60`).
   - `S2 200 OK`: `DOI:10.37236/1645/citations` (Gate 1 scanned `22/22`); 2nd-hop: `2609.10625/citations` (`1`: `2612.16423`, live `abs` read — rectangular sandpile rings, unrelated), `s10801-022-01186-3/citations` (`1`: `2609.10625`, live `abs` read — square sandpile group), `2608.13013/citations` (`0`, live `abs` read — monomial derivations), `j.aam.2017.06.003/citations` (`0`), plus `2508.04819` (live `abs` read — hybrid oscillator-qudit codes, unrelated).
2. **Independent `#1194` GitHub API (`8/8` `200 OK`) & issue inspections:**
   - `"Kasteleyn" "Smith normal"` (`4`), `"Kasteleyn" "cokernel"` (`2`), `"c:q-1" OR "q=-1" "Kuperberg"` (`1,183`), `"Carlitz" "Kasteleyn"` (`0`), `"10.37236/1645"` (`0`); `repositories`: `"Kasteleyn" "cokernel"` (`0`), `"Kasteleyn" "Smith"` (`0`), `"0108150"` (`0`).
   - Inspected directly: `StanleyLl0yd/morph-kem#194` (closed; 50 comments, `0` hits on `Kasteleyn`/`Kuperberg`/`0108150`/`c:q-1`/`q=-1`/`Conjecture 13`), `j15marti/pnp#327` (HCL-201 guarded DAG cohort, unrelated), `lefttosolve2/open-math-agents#202061` (`mo-256498`, Stembridge $q=-1$ TSSCPP–ASM cardinality identity only, unrelated).
3. **Live arXiv `--no-cache` synonym queries (`6/6`), `FS`, `HX`, `ZN`, `novelty_grep`, `IIS`, `search_web`:**
   - arXiv: `"Kasteleyn" + "q=-1"` (`16`, top 2 unrelated `2411.03153`, `2204.05295`), `"Kasteleyn" + "Smith normal"` (`2`, knot dimer / `0108150`), `"alternating Smith" + "Kasteleyn"` (`0`), `"Carlitz" + "Kasteleyn"` (`1`: `math/9810091v2`).
   - `FS 4/4 = 0`, `HX 4/4 = 0`, `ZN` (`"Kasteleyn" AND "q=-1"` `1` random-cluster noise; `"Kuperberg" AND "Smith"` `2` [`22065601` + lactation noise]; `"c:q-1"` `14` microscopy noise; `"Conjecture 13" AND "Kuperberg"` `0`).
   - `tools/novelty_grep.py`: unrelated `cslib` Carlitz-Frobenius / Hexagon hits. `isitsolved_watch.py`: `0` relevant. `search_web` (`4` queries, incl. Stanley survey `10.1016/j.jcta.2016.06.013`): zero prior disproofs.

## Disclosed Minor Limitations (for Gate 3 watcher `@watch-1` `≠ watch-2`)

- **`OA filter=cites:` daily `HTTP 429`:** `W3037073178` (`cit=24`, `2026:7` vs `S2` 2026 `2` + `ZN` `3` — **flag `W3037073178` + opt. `W2266641490`/`W2888959817`/`W2223951392`/`W2593991939` in `watch/quota.txt`**).
- Paywalled VoRs lacking `CR`/`OA` abstracts (`j.jcta.2008.06.007`, `j.aam.2017.06.003`, `s10801-022-01186-3`, `j.ejc.2016.12.008`, `j.jcta.2016.06.013` [Stanley survey PDF worth Gate 3 checking via `math/1602.00166` or MIT OA if desired]).
- `ZN 24705175`/`24705957` `.zip` source bundles not separately inspected (PDFs fully scanned).
- Generic GH tail (`"c:q-1" OR "q=-1" "Kuperberg"` `1,183`, top 5 inspected).

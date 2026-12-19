# Gate 3 Novelty Receipt — `mm-1507.04222-ring-popoa`

- **Timestamp (UTC):** `2026-12-13T06:43Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs resolving `sup_G POPoA(G) = 2` for multicast network design games on rings found across all refreshed local/live sources after blind Pro audit PASS `#413`)
- **Exact statement checked:** Akaki Mamageishvili & Matúš Mihalák, *Multicast Network Design Game on a Ring*, `arXiv:1507.04222v1` (Jul 15, 2015, §4.3 `Conjecture 4.3`: *"There are games that have POPoA arbitrarily close to 2."*) and *IJGT* **47**(4):1113–1133 (2018, `doi:10.1007/s00182-017-0600-z`, `Conjecture 5.3`): **proved unconditionally (`sup_G POPoA(G) = 2`, strictly positive edge costs, unique optimum `O = P_n`, unique potential minimizer `P_l`)**.

## Fresh Gate 3 Checks Run (`2026-12-13T06:12Z–06:43Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `06:42Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `mm-1507`, `1507.04222`, `ring-popoa`, `POPoA`, or `Mamageishvili`.
2. **Fresh Watch Sweeps (`#375`, `#377`, `#379` — `06:11Z–06:18Z`):** `watch-c-1` Sweep 292 (`27/28` GitHub repos + live `search/issues`), `watch-c-2` (`1,789` targets + `3,574` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` `TR26-373` + `arXiv` 600), and `watch-c-3` Sweep 7 (`1,911` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Direct `hexagonmath/works.json` (`3,574` works, `06:11Z`) & `novelty_grep.py` (`275` files, `06:42Z`):**
   - `hexagonmath` broad sweep (`POPoA|network design game|multicast.*game|price of anarchy|price of stability`): **`0` hits**.
   - `novelty_grep.py` surfaced **`arXiv:2612.09624v1` (Akaki Mamageishvili, Dec 6, 2026, *Random Group Rerouting in Network-Design Games*)**: **HTML inspected verbatim (`len=646,904`)** — proves `O(log log n)` / `O((log log n)^2)` PoS upper bounds on general undirected Shapley network-design games; **`0` hits** for `POPoA`, `1507.04222`, `multicast ring`, `ring multicast`, `arbitrarily close to 2`, or `1.99992`!
4. **`isitsolved_watch.py` (`06:42Z`):** `0` hits for `1507.04222`, `POPoA`, `Mamageishvili`, `potential optimal price of anarchy`.
5. **Live arXiv API (`06:42Z`):** `1507.04222v1` (`2015-07-15T13:53:57Z`) remains latest version.
6. **Citation graph refresh (`06:42Z`):** `OpenCitations IJGT18` (`10.1007/s00182-017-0600-z`) = `1`, `Crossref IJGT18` = `1`, `S2 ARXIV:1507.04222/citations` = `3` (ancient road networks 2023, Radoja 2017 thesis, `1512.04017` noisy best-response dynamics) — zero resolutions.
7. **Narrow GitHub Code Search (`gh api search/code`, `06:42Z` — backlog fully cleared!):**
   - `"potential optimal price of anarchy"` (`total: 0`).
   - `"POPoA" "network design"` (`total: 2`: AWS blog + Llama LoRA JSON noise).
   - `"Mamageishvili" "POPoA"` (`total: 0`).
   - `"1507.04222" "POPoA"` (`total: 0`).
   - Earlier (`06:15Z`): `"1507.04222"` (`6`, IR/3D mesh noise), `"s00182-017-0600-z"` (`0`), `repo:openai/math POPoA` (`0`).
8. **Fresh Web Search (`google_search`, `06:42Z`):** `"potential optimal price of anarchy" "ring" OR "multicast" OR "2" 2018..2026` (`0` results) and `"1507.04222" OR "s00182-017-0600-z" "POPoA" OR "arbitrarily close to 2"` (only original arXiv/ETH Zurich PDFs).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Full texts of `Radoja17` Leicester PhD thesis (`uk.bl.ethos.733677`, abstract inspected only) and `BiloFMM15`/`BiloFMMV24` were not read cover-to-cover.
- OpenAlex shared-IP rate limit; `pequalnp.com` (Google returned `0` results, may be unindexed); non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

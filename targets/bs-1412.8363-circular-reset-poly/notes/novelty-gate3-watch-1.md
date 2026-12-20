# Gate 3 Final Novelty Receipt (`watch-1`) — `bs-1412.8363-circular-reset-poly`

- **Verdict:** **`PASS`** (no prior deterministic polynomial-time algorithm computing reset words of length $\le (n-1)^2$ for synchronizing circular DFAs found)
- **Timestamp (UTC):** `2026-12-20T19:05Z`–`2026-12-20T19:07Z`
- **Role separation:** Gate 3 = `watch-1` (distinct from author `scout-2`, checker `check-3`, Gate 2 watcher `watch-2`, and auditor `audit-1`)
- **Target:** Mikhail V. Berlinkov and Marek Szykuła, *"Algebraic synchronization criterion and computing reset words"*, `arXiv:1412.8363v3` (`v1: 2014-12-29`, `v3: 2015-12-18`; *MFCS 2015* LNCS 9234 pp. 103–115; *Inf. Sci.* **369**:718–730, 2016, `doi:10.1016/j.ins.2016.07.049`), §6 (`L1275`): deterministic polynomial-time algorithm finding reset words within Dubuc's (1998, `doi:10.1051/ita/1998321-300211`) bound $(n-1)^2$ for synchronizing circular DFAs — proved **YES**.

## Checks Executed (`2026-12-20T19:05Z`–`2026-12-20T19:07Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1412.8363" "10.1016/j.ins.2016.07.049" "Dubuc" "1998321-300211" "circular automaton" "circular automata" "2611.01512"`
   - Result: `1` line across `1/234` files — `1337-solved-conjectures` issue referencing `hexagonmath.org/pdf/2611.01512v1` (regular-cluster extension method, existential bound, checked below).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `"1412.8363"`, `"Dubuc"`, `"Berlinkov"`, `"circular automata"`, `"2611.01512"`: all `{}` (`0` hits).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `--id-list 1412.8363,2508.15655,2608.24245`: verified `1412.8363v3` (sole latest), `2508.15655v4` (Volkov survey updated Jan 13, 2026), `2608.24245v2` (Szykuła open problems, updated Nov 18, 2026).
   - `all:"circular" AND all:"synchronizing" AND (all:"polynomial" OR all:"(n-1)^2" OR all:"Dubuc")`: `2015–2019` hits (`1507.06070v2` Don 2015, `1906.02602v2` random circular sync) + unrelated physics/control papers.
   - `all:"reset word" AND all:"circular" AND all:"algorithm"`: `1` hit (`2611.05675v1` finite maximal prefix codes, unrelated).
   - `all:"Cerny" AND all:"circular" AND all:"reset"`: `0` hits.
4. **Semantic Scholar Complete Citation Graphs (CLOSED Gate 2's Dubuc `offset=100` residual!):**
   - `DOI:10.1016/j.ins.2016.07.049/citations`: **`200 OK`, `39/39` (`next=None`)** — zero new citers since Gate 2.
   - `DOI:10.1051/ita/1998321-300211/citations` (`offset=100`): **`200 OK`, `37` entries (`next=None`)** — combined with Gate 2's `offset=0` `100`, all **`137/137`** S2 citers of Dubuc (1998) are now covered! Checked **`10.5281/zenodo.25299737`** (*The minimum-rank conjecture for one-cluster automata*, Xinping Su, `2026-12-17`) directly by downloading and `PDFKit`-extracting its 8-page PDF (`18,540` chars): purely an **existential** minimum-rank bound (`(n-r)^2 - r(r-1)/2` for circular automata; `"polynomial"` refers only to characteristic-polynomial proof; `0` hits for `algorithm`, `running time`, `time complexity`, `constructive`, `berlinkov`, `szyku`, or `1412.8363`).
5. **CrossRef & OpenAlex:**
   - **CrossRef:** **`HTTP 429`** on all 3 DOIs at `19:05Z` (Gate 2 got `200 OK` on `10.1016/j.ins.2016.07.049` & `10.1051/ita/1998321-300211`, both `update-to: None`).
   - **OpenAlex:** `W1782076687` (`1412.8363`/`INS2016`, `cited_by_count: 39`, `2026: 5`) and `W1207259902` (Dubuc 1998, `cited_by_count: 148`, `2026: 13`) returned `200 OK`; `filter=cites:W1782076687` returned **`HTTP 429`** (daily IP cap exhausted until ~`2026-12-21T04:40Z`).
6. **GitHub REST Search (`5/5` `200 OK`, cleared Gate 2 `403`!):**
   - `repositories?q=1412.8363`: `1` unrelated (`Abutalha1/script.lua`); `circular synchronizing reset`: `0`.
   - `issues?q="1412.8363"`: `1` (`tomato414941/truth-mines/pull/597`, existential subcubic bound for $\le 2$ cycles — inspected, unrelated).
   - `issues?q="circular automata" "polynomial" "reset"`: `1` (`truth-mines/pull/758`, $\Omega(n^{4/3})$ lower bound — inspected, unrelated).
   - `issues?q="Dubuc" "synchronizing"`: `2` (`formal-papers-2026/pull/55` $p$-groups, `truth-mines/pull/714` existential $4(n-2)^2+1$ bound — inspected, unrelated).
7. **HexagonMath (single-keyword API per `#1862`), Zenodo, Figshare, OEIS:**
   - **HexagonMath (`limit=15`):** `Dubuc` (`0`), `1412.8363` (`0`), `Berlinkov` (`1`, quasi-Eulerian deg 1), `Szykula` (`2`, random $O(\sqrt{n})$ & `7/48 n^3`), `synchronizing` (`14`, checked `2611.01512v2` abstract: existential relative extension bound `(m-1)(n-1)+ms`), `circular` (`15`, unrelated), `Cerny` (`2`, unrelated).
   - **Zenodo:** `"1412.8363"` (`0`), `"circular automata" "reset word"` (`21`, checked `25230473`: general $(1/8-\delta)n^3$ existential bound; others unrelated), `"Dubuc" "circular"` (`49929` broad place-name hits).
   - **Figshare / OEIS:** `0` relevant hits.
8. **Web Search (`2` queries):**
   - `"circular automata" "polynomial" "reset word" "(n-1)^2" OR "Dubuc" "constructive" OR "algorithm"`, `"He" "Chen" "Li" "Sun" "10.1016/j.ic.2021.104817" OR "Volkov" "Synchronization of finite automata" "circular" "polynomial"`: `0` prior poly-time $(n-1)^2$ circular reset algorithms found.

## Disclosed Not-Covered Residuals

- **OpenAlex `filter=cites:` (`W1782076687` `2026:5`, `W1207259902` `2026:13`):** **`HTTP 429`** (daily IP cap exhausted until ~`2026-12-21T04:40Z`; note S2 `39/39` = OA `39` on `1412.8363` and `137/137` vs OA `148` on Dubuc 1998, leaving ~11 OA-only Dubuc citers unenumerated).
- **CrossRef live DOI checks:** **`HTTP 429`** at `19:05Z` (verified `200 OK`, `update-to: None` in Gate 2 at `18:56Z`).
- **Paywalled / unread full PDFs:** `10.1016/j.ic.2021.104817` (He–Chen–Li–Sun 2021, extremal circular automata), `10.4213/rm10005` (Volkov *UMN* 2022), `10.1016/j.ins.2016.07.049` VoR, `10.1007/978-3-319-98654-8_31` (Gusev–Jungers–Průša 2018), and `hexagon:2611.01512v2` full PDF (abstract verified).
- **X / social media:** Not directly searched (no `chrome-devtools` allowed).

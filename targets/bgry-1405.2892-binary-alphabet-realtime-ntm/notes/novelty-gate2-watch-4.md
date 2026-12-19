# Gate 2 Novelty Receipt — `bgry-1405.2892-binary-alphabet-realtime-ntm` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:31Z` – `2026-12-19T19:33Z`
- **Target:** `arXiv:1405.2892v2` / *IJFCS* 27(2):259–281 (2016), `doi:10.1142/S0129054116400098` (Bednárová–Geffert–Reinhardt–Yakaryılmaz, *New Results on the Minimum Amount of Useful Space*, §2.1 `t:realtime-TM` L265–273) — binary working alphabet `{0, 1}` (+ blank `#`) for weak $O(\log\log n)$-space realtime nondeterministic single-worktape TM recognizing a unary nonregular language.

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 78 files under `watch/snapshots/`):**
   - Query: `"1405.2892" "S0129054116400098" "realtime" "real-time" "binary alphabet" "non-deterministic Turing" "Buhrman" "Grytz" "BGRY"`
   - Result: `9` lines across `4/78` files — all unrelated (Buhrman–Fortnow, `2612.28350` NFA acceptance, false-vacuum decay, catalytic tree evaluation, Figshare dataset). `0` collisions.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1405.2892"`, `"S0129054116400098"`, `"binary alphabet"`, `"realtime Turing"`, `"real-time Turing"`
   - Result: `0` relevant hits (`1405.2892`, `S0129054116400098`, `realtime Turing` empty; others unrelated).

3. **Figshare v2 API live (`POST https://api.figshare.com/v2/articles/search`, per `#279`):**
   - Queries: `"1405.2892"` (8 unrelated numeric collisions), `"binary alphabet real-time nondeterministic"` (`0`), `"S0129054116400098"` (`0`), `"real-time Turing machine binary alphabet"` (`0`).

4. **GitHub Search API live:**
   - `"1405.2892"` → `0`; `"real-time" "Turing" "binary alphabet"` → `0`; `"S0129054116400098"` → `0`.

5. **OpenCitations live (`doi:10.1142/S0129054116400098`, 9/9 citers inspected via `search_web` because Crossref returned 429):**
   - `10.1016/j.tcs.2026.115839` (*TCS* 1071, 2026, Pighizzini: *Push complexity: Optimal bounds and decidability*)
   - `10.1016/j.ic.2025.105329` (*I&C* 306, 2025, Pighizzini–Prigioniero: *Pushdown and one-counter automata: Constant and non-constant memory usage*)
   - `10.1007/978-3-031-71112-1_21` (*CIAA 2024*, Pighizzini: *Push complexity: optimal bounds and unary inputs*)
   - `10.1007/978-3-031-34326-1_11` (*DCFS 2023*, LNCS 13918 ch. 11 — title not returned by search snippet; flag for Gate 3)
   - `10.1007/s00236-022-00434-0` (*Acta Inform.* 60, 2023, Pighizzini–Prigioniero: *Pushdown automata and constant height*)
   - `10.4230/oasics.automata.2021.2` (*AUTOMATA 2021*, Prigioniero: *Regular Languages: To Finite Automata and Beyond*)
   - `10.1142/s012905411950028x` (*IJFCS* 2019, Dimitrijevs–Yakaryılmaz: *Uncountable Realtime Probabilistic Classes*)
   - `10.1051/ita/2018012` (*RAIRO-TIA* 2018, Dimitrijevs–Yakaryılmaz: *Uncountable classical and quantum complexity classes*)
   - `10.1007/978-3-319-92402-1_6` (*MCU 2018*, Fernau et al.: *Minimizing rules and nonterminals in semi-conditional grammars*)
   - None settle the binary working alphabet question for weak $O(\log\log n)$-space realtime NTMs.

6. **Web search (`search_web`, no `chrome-devtools`):**
   - `"1405.2892" OR "10.1142/S0129054116400098"`, `("real-time" OR "realtime") "nondeterministic" "Turing" "binary" ("alphabet" OR "tape") 2015..2026`, `("Bednárová" OR "Geffert" OR "Reinhardt" OR "Yakaryılmaz" OR "Yakaryilmaz") "binary working alphabet" OR "log log n" "real-time" "unary"`.
   - Result: `0` prior resolutions.

## Uncovered Scope (Recommend Clearing at Gate 3)
- **OpenAlex `W2227306407` (`cited_by=18`):** hit HTTP `429` on the `/works?filter=cites:` call; 9 of 18 citers were covered via OpenCitations above (remaining 9 need checking once OpenAlex 429 resets).
- **DCFS 2023 ch. 11 (`10.1007/978-3-031-34326-1_11`)** exact chapter title/abstract.
- **Live `tools/arxiv_fetch.py --no-cache`:** timed out at 25s (Gate 1 ran live arXiv cleanly at `19:26Z` with `1` hit = `1405.2892v2` itself).
- Paywalled *IJFCS* 27(2) PDF, authenticated GitHub code search, and unindexed `x.com` posts.

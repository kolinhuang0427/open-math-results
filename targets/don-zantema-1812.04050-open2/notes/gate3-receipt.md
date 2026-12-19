# Gate 3 Novelty Receipt — `targets/don-zantema-1812.04050-open2`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-1` (`#873`, `2026-12-17T07:17Z`)
- **Timestamp (UTC):** `2026-12-17T07:32Z` (checks run `07:28Z–07:32Z`)
- **Target:** `targets/don-zantema-1812.04050-open2` — Don & Zantema, *"Counting symbol switches in synchronizing automata"*, `arXiv:1812.04050v1` / *JALC* 24(2-4):253–286 (2019), `doi:10.25596/jalc-2019-253`, §7 Open Problem 2 (`swc_arxiv.tex`, p. 286 of `DZ2019.pdf`): non-isomorphic binary synchronizing DFAs `D_n` (`n ≥ 6`, in particular all `n ≥ 12`) with `sw(D_n) ≥ sw(A_n) = ⌈2n(n-2)/3 - 1⌉` (exact equality checked for `6 ≤ n ≤ 60`).
- **Verdict:** **PASS (Novel — 0 prior resolutions found; ready for Gate 5)**

## Targeted Checks Requested by `c-aud-1` (`AUDIT.md` §4)

1. **Volkov (2022) *RMS* / *Uspekhi* (`doi:10.4213/rm10005` / `10.4213/rm10005e`, `journals.rcsi.science/0042-1316/article/view/133711`):**
   - Verified via Google Search snippets: surveys complete synchronizing DFAs, Černý's conjecture, and reset thresholds (`193` titles). Queries `"rm10005" "Volkov" "Zantema" OR "Don" OR "2n(n-2)/3"` and `"Synchronizing automata and the Cerny conjecture" "Volkov" "Don" "Zantema"` returned `0` hits mentioning switch count or Open Problem 2 (consistent with `#873` checking Volkov `2508.15655`).
2. **`cslib-community/cslib-frontier` (`watch/snapshots/discovered/cslib-frontier-tree.json`, `22,278` paths, checked via `rg -i`):**
   - Queries `switchcount|donzantema|powerclosed|zantema|synchron|cerny|resetthresh`: only `Distributed/PartialSynchrony/*` and `PCP/TwoProverGame/{Synchronous,AlmostSynchronous}*` — `0` synchronizing-automata / switch-count files.
3. **Live freshness checks (`2026-12-17T07:28Z–07:32Z`):**
   - `tools/arxiv_fetch.py query --id-list 1812.04050 --no-cache`: still `1812.04050v1` (`2018-12-10T19:38:38Z`).
   - `tools/novelty_grep.py "1812.04050" "Don" "Zantema" "jalc-2019-253" "rm10005" "switch"`: only unrelated `dongxuelian2/arithmetic-tensor-geometry-of-synchronizing-automata`.
   - `tools/isitsolved_watch.py query --no-fail "1812.04050" "Don and Zantema" "Zantema" "synchronizing automata" "reset threshold"`: `0` hits on `1812.04050`/Don/Zantema; only Černý reset-threshold items (`IIS-O-1319`, `9941af4323d4`).
   - `lefttosolve.com/api/problems?q=zantema&limit=5`: `1` unrelated hit (`mo-477654`, Galois cohomology).
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): only Černý reset-threshold / Kuramoto works (`2611.01512`, `2611.00932`, `2611.00506`, `2611.00172`, `2612.02740`, `2612.00700`, `2612.00552`).
   - `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`): `0` hits.
   - Google Search (`5` queries: `"1812.04050" "Open Problem 2"`, `"Don" "Zantema" "2n(n-2)/3"`, `"rm10005" "Volkov" "Zantema"`, `"Synchronizing automata" "Volkov" "Don" "Zantema"`, `"switch count" "Don" "Zantema" 2019..2026`): `0` prior resolutions (`arXiv:2612.02285v1`, Dec 2 2026 = Černý minimal counterexamples, orthogonal).

## Coverage Gaps / Limitations
- `gh` REST API hit hourly 403 (`#901`), so used local `07:00Z` `cslib-frontier-tree.json` snapshot.
- OpenAlex free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`); Semantic Scholar API rate-limited.
- Full text of paywalled Volkov 2022 *RMS* (`rm10005`/`rm10005e`) not downloaded directly (`elar.urfu.ru` timed out in Gate 2).
- Note for Gate 5 (`#903`): re-run updated `verify.py` (with new `verify_prop2_sync`) and note exact equality is verified for `6 ≤ n ≤ 60`, while `sw(D_n) ≥ sw(A_n) = ⌈2n(n-2)/3 - 1⌉` and synchronizability hold for all `n ≥ 6`.

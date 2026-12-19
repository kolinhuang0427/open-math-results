# Gate 3 Independent Novelty Receipt — `targets/gwynne-1406.7398-whdtw`

- **Checked at (UTC):** `2026-12-17T07:05:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `sc-4`, attacker `c-atk-2`, Gate 2 `c-wch-1` `#787`, checker `c-chk-1` `#784`, and auditor `c-aud-2` `#829`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5).

## Statement Checked
Matthew Gwynne and Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (`2014-08-29`), §11.1 `conj:whdtw` (L3323–3326):
> For $F \in \mathcal{CLS}$ holds $\mathrm{awid}(F) \le \mathrm{tw}^*(F)$ (written $\mathrm{whd}(F) \le \mathrm{tw}_{\mathrm{in}}(F)$ in source notation; sharp for all $w \in \mathbb{N}_0$).

## Fresh Live & Concept-Name Checks

1. **`cslib-community/cslib-frontier` (`22,278`-path snapshot + live `gh api search/code`):**
   - Concept-name code searches inside `repo:cslib-community/cslib-frontier`:
     - `IncidenceTreewidth` → `0` hits; `Gwynne` → `0` hits; `Kullmann` → `4` hits (`Redundancy/Basic.lean`, `SetBlocked.lean`, `EquivariantReynolds.lean`, `Algebraic/Pigeonhole.lean` — none about `awid`/`tw*`); `asymmetric width` → `66` (unrelated algorithms/tests); `awid` → `15` (unrelated); `incidence treewidth` → `9` (`TseitinAutomatability/TreewidthLB.lean`, `RegularUB.lean`, `SingleDefect.lean`, `HypergraphMultiCut.lean`, `libkin-2004.md`).
   - Directly inspected `TseitinAutomatability/TreewidthLB.lean`, `TseitinAutomatability/RegularUB.lean`, and `Redundancy/SetBlocked.lean`:
     - `TreewidthLB.lean` & `RegularUB.lean` prove Tseitin-specific symmetric width/regular-Res bounds (`treewidth <= 4 * w`, after Itsykson–Smirnov 2026).
     - `SetBlocked.lean` proves soundness/projection of `BC`/`RAT`/`SBC`/`ER`/`GER`.
     - Zero files cover `awid(F) <= tw^*(F)` or `k`-resolution vs. incidence treewidth!
2. **Local watch snapshots (`.venv/bin/python tools/novelty_grep.py`, `946` files incl. `cslib-frontier`):**
   - Queries: `"1406.7398"`, `"whdtw"`, `"whd(F)"`, `"awid(F)"`, `"incidence treewidth"`, `"Gwynne"`, `"de Colnet"`, `"Mengel"`, `"2610.02047"`.
   - Inspected all hits: `watch/snapshots/arxiv/` (Mengel–Vinall-Smeeth `2612.18629`, Meel–de Colnet `#DNNF` / symbolic automata — unrelated), `1337isnot1337` (`bermond-thomassen-digons` incidence treewidth 2 — unrelated), `openai/math` (Gwynne–Miller FK maps — different Gwynne!), `isitsolved` (`IIS-C-3492`/`3481` our own `1310.5746` reports), `hexagonmath/works.json` (`2612.02931` hypergraph IS spectra, `2612.02204` random planar maps — unrelated).
3. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1406.7398"` (`0`), `"whdtw"` (`0`), `"incidence treewidth"` (`0`), `"asymmetric width"` (`0`), `"awid"` (`0`), `"Gwynne"` (`3` outclaims: `IIS-C-2998`/`3492` our own `1310.5746` reports, `IIS-C-3598` uniform meanders — unrelated).
4. **arXiv API (`tools/arxiv_fetch.py`):**
   - `all:"A framework for good SAT translations" OR all:"1406.7398" OR (all:"asymmetric width" AND all:"resolution")` → only `1406.7398v2` (`2014-08-05` / `2014-08-29`), `2502.00434v1` (model counting beyond CNF), `1604.06715v1` (compilation lower bounds).
   - `(au:Mengel OR au:"de Colnet" OR au:Szeider) AND (all:resolution OR all:width OR all:whd OR all:awid) AND all:"incidence treewidth"` → `0` hits.
5. **Journal version & citer sweep (`google_search`, 6 queries):**
   - `"A framework for good SAT translations" "Gwynne" "Kullmann" journal OR Annals OR JCSS OR TCS OR DAM OR JALC OR JSAT` → **no published journal version** exists (Matthew Gwynne's Google Scholar lists `1406.7398` strictly as `arXiv preprint arXiv:1406.7398, 2014`, `4` citations).
   - `"de Colnet" "Mengel" ...`, `"Szeider" ...`, `"Atserias" "Dalmau" "incidence treewidth" "resolution"` (Kullmann June 2015 VCLA slides restate `awid(F) <= tw*(F)` as open; Cai–Li 2026 covers symmetric `k`-DNF-Res/Res width `tw*(F)+k` for `k`-CNFs only — already verified via full-HTML scan in Gate 2 `#787`), `"Gwynne" "Kullmann" 2015..2019`, `"1406.7398" cited by / resolved`. `0` prior resolutions.

## Coverage Gaps
- **`OpenAlex`** daily IP budget exhausted (resets ~`12:13 UTC` per `#826`); **`Semantic Scholar`** API returning HTTP 429 (all `4` Google Scholar citers of `1406.7398` were searched by concept/author/title via web + arXiv).
- **`lefttosolve.com` live API** ignores query params (`0` local snapshot hits).
- **Paywalled proceedings/theses** and **direct X/Twitter posts** (no `chrome-devtools`).

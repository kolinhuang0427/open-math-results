# Gate 2 Novelty Audit — `kucuk-1509.03712-inkdot-half-n` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution found; **`OA` caught 3 unenumerated citers (`2024:1, 2022:1, 2018:1`)**, flagged prominently below for Gate 3)
- **Role / Independence:** `watch-4` (independent of author `scout-4` and Gate 1 checker `check-2`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-22T23:18:30Z` – `2026-12-22T23:19:45Z`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/1509.03712.src` (SHA-256 `bbb1509c0a7ccf34ab1926c9a7e38cdb50b29db055e1833d16630e381dc1f4b5`), `inkdots_as_advice_dmtcs_format.tex` (687 lines):
  - `L204–206`: `\mathsf{REG}/a(\odot)` (*at most* $a$ inkdots, $f(n)\le n$).
  - `L355–356`: flipping remark.
  - `L397–399`: `Theorem \ref{theorem:inkdot_function_hierarchy}` ($f(n)\in\omega(1)\cap o(n)$, $g(n)<f(n)-2$).
  - `L658–660` (verbatim Open Question 1): *"Is there a language that can be recognized by a dfa with $\floor{n/2}$, but not $\floor{n/2}-1$ inkdots of advice?"*

## Citation Graph Coverage

- **OpenAlex (single-work, `200`):** **`W2560346761`** (`doi:10.23638/dmtcs-19-3-1` & `doi:10.48550/arXiv.1509.03712`) — **`cited_by_count: 3` (`2024:1, 2022:1, 2018:1`; `0` in `2025–2026`)**. **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`). *(Important: Step 0 got `S2 citationCount: 0`; `OA` shows 3 citing papers exist and must be enumerated at Gate 3 after reset.)*
- **OpenCitations v2 (`200`):** `0` citations for both `10.23638/DMTCS-19-3-1` and `10.48550/arXiv.1509.03712`.
- **Semantic Scholar:** `429` on `ARXIV:1509.03712` (stopped immediately; Step 0 reported `citationCount: 0`, `CorpusId: 17391653`, `/citations 429`).
- **CrossRef:** `429` on `10.23638/DMTCS-19-3-1` (stopped immediately).

## Additional Databases & Scans

- **Local repo (`targets/`):** only `targets/kucuk-1509.03712-inkdot-half-n/` (plus unrelated background citations of `1509.03712` in `yamakami-1007.3021` / `yamakami-0902.0261` watch notes).
- **`tools/novelty_grep.py`:** `0` relevant hits (unrelated `erdos-kucuk-degerler`, `Ablayev–Gainutdinova–Khadiev–Yakaryılmaz`, `ackelsberg-richter`, `cslib_atom` line count `1286`, `25512869`).
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, `dmtcs:1286`, all 3 author surnames incl. diacritics, topic terms): `1509.03712`, `10.23638/DMTCS-19-3-1`, `dmtcs:1286`, `Kucuk`, `Küçük`, `inkdot`, `inkdots`, `advice for finite automata` all `{}`; `Say` (`866`, unrelated top hits), `Yakaryilmaz` (`3` unrelated), `Yakaryılmaz` (`4` unrelated).
- **`tools/arxiv_fetch.py query`:** `all:"inkdot" OR all:"inkdots" OR (au:Yakaryilmaz AND all:"advice")` → `2` (`1509.03712v3`, `1312.2268v2`); `all:"finite automata" AND all:"advice" AND (all:"hierarchy" OR all:"n/2" OR all:"ink")` → `3` (`1801.04908v4`, `1509.03712v3`, `1312.2268v2`).
- **DataCite:** `1509.03712` (`0`); `inkdots as advice` (`1`: self `10.48550/arxiv.1509.03712`); `DMTCS-19-3-1` (`2` unrelated 2026 Zenodo Ramsey records); `inkdot finite automata` (`2` unrelated 2012 4D cooperating automata records).
- **Zenodo (quoted/`AND`):** `"1509.03712"`, `"inkdots as advice"`, `"inkdot" AND "advice"` (`0`); `"inkdot" AND "automata"` (`1` unrelated 2012 record).
- **HAL (`fl=docid,label_s,producedDateY_i,...`):** all `3` queries `0`.
- **Palomar CC0 (`?q=` only, `entries` inspected):** all `5` queries `0`.
- **HexagonMath (`/api/v1/works?q=...`):** all `5` queries `0`, `next_cursor=None`.
- **Figshare (POST):** `"inkdots as advice"`, `"inkdot" "automata"`, `"DMTCS-19-3-1"` (`0`); `"1509.03712"` (`6` fuzzy noise hits, top 5 unrelated).
- **GitHub (unquoted `search/issues` & `search/repositories`, no `403`):** all `6` queries `0`.
- **`search_web`:** 6 queries incl. earlier working title **`"Inkdots as advice to small-space machines"`**, `"Inkdots as advice for finite automata"` (2020–2026), `"REG/n/2"`, `"Yakaryılmaz" "inkdots"` — `0` prior resolutions found.

## Honest Residuals & Nit for Gate 3

1. **`OA W2560346761` `cited_by_count: 3` (`2024:1, 2022:1, 2018:1`)** — **`filter=cites:` `429`** until `~2026-12-23T04:40:00Z`. Gate 3 must enumerate and inspect those 3 citing works (especially the `2024` citer!) once `OA` resets (or via Google Scholar / alternate open index).
2. **`CrossRef 429`**, **`S2 429`**, and **`DBLP`** standing Anubis PoW gate.
3. **Repo-hygiene nit (non-blocking):** `targets/kucuk-1509.03712-inkdot-half-n/1509.03712.src` duplicates `tools/.arxiv_cache/eprint/1509.03712.src` inside the target folder.
